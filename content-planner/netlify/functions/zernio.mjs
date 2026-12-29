// Jambatan antara app dan Zernio. API key kekal di Netlify, tak pernah sampai ke browser.
// Environment variables: ZERNIO_API_KEY dan KATA_LALUAN (sekurang-kurangnya 12 aksara).
import { createHash, randomUUID, timingSafeEqual } from "node:crypto";

const API = "https://api.zernio.com/v2";
const env = (k) => (globalThis.Netlify?.env.get(k) ?? process.env[k] ?? "").trim();
const balas = (b, status = 200) => Response.json(b, { status, headers: { "Cache-Control": "no-store" } });

class Ralat extends Error {
  constructor(kod, mesej, status = 400) { super(mesej); this.kod = kod; this.status = status; }
}

async function zernio(path, { method = "GET", body, key } = {}) {
  const r = await fetch(API + path, {
    method,
    headers: {
      Authorization: "Bearer " + env("ZERNIO_API_KEY"),
      ...(body ? { "Content-Type": "application/json" } : {}),
      ...(key ? { "Idempotency-Key": key } : {}),
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Ralat(j?.error?.code || "zernio_" + r.status, j?.error?.message || "Zernio tak menjawab.", 502);
  return j;
}

function semakKata(req) {
  const sah = env("KATA_LALUAN");
  if (!env("ZERNIO_API_KEY") || sah.length < 12) throw new Ralat("belum_sedia", "ZERNIO_API_KEY atau KATA_LALUAN (12 aksara ke atas) belum diisi di Netlify.", 503);
  let beri = "";
  try { beri = decodeURIComponent(req.headers.get("x-kata-laluan") || "").trim(); } catch { /* bukan teks yang sah */ }
  const h = (s) => createHash("sha256").update(s).digest();
  if (!timingSafeEqual(h(beri), h(sah))) throw new Ralat("kata_laluan", "Kata laluan tak betul.", 401);
}

async function semua(q) {
  const out = []; let cursor = "";
  for (let i = 0; i < 8; i++) {
    const r = await zernio("/posts?" + new URLSearchParams({ ...q, limit: "100", ...(cursor ? { cursor } : {}) }));
    out.push(...(r.data || []));
    if (!r.pagination?.hasMore || !r.pagination?.nextCursor) break;
    cursor = r.pagination.nextCursor;
  }
  return out;
}

async function akaun() {
  const r = await zernio("/accounts?platform=tiktok,instagram,facebook&limit=100");
  return (r.data || []).filter((a) => a.isActive && a.isEnabled !== false).map((a) => ({ id: a.id, platform: a.platform, username: a.username }));
}

const tarikh = (...t) => { if (!t.every((x) => /^\d{4}-\d\d-\d\d$/.test(x))) throw new Ralat("tarikh", "Tarikh tak sah."); };
const kerja = {
  akaun,
  async senarai({ dari, hingga }) {
    tarikh(dari, hingga);
    const fields = "status,title,content,scheduledFor,platforms";
    // GET /posts mahu tarikh dengan masa. GET /metrics/posts pula mahu YYYY-MM-DD sahaja.
    const masa = (t) => new Date(t + "T00:00:00+08:00").toISOString();
    const dua = await Promise.all([semua({ fromDate: masa(dari), toDate: masa(hingga), fields }), semua({ status: "scheduled", fields })]);
    return [...new Map(dua.flat().map((p) => [p.id, p])).values()].map((p) => ({
      id: p.id, status: p.status, text: p.content || p.title || "", at: p.scheduledFor,
      plats: [...new Set((p.platforms || []).map((x) => x.platform))],
    }));
  },
  async prestasi({ dari, hingga, mula }) {
    tarikh(dari, hingga, mula);
    const [p, h] = await Promise.all([
      zernio("/metrics/posts?" + new URLSearchParams({ syncStatus: "synced", fromDate: dari, toDate: hingga, limit: "100", metrics: "views,likes,saves" })),
      zernio("/metrics/posts?" + new URLSearchParams({ groupBy: "dayOfWeek,hour", fromDate: mula, toDate: hingga, metrics: "engagement" })),
    ]);
    const jum = { views: 0, likes: 0, saves: 0 }, plat = {};
    for (const x of p.data || []) {
      for (const k in jum) jum[k] += x.metrics?.[k] || 0;
      plat[x.platform] = (plat[x.platform] || 0) + (x.metrics?.views || 0);
    }
    return { jum, plat, jam: (h.data || []).map((x) => ({ hour: x.hour, n: x.postCount, e: x.metrics?.engagement || 0 })) };
  },
  muatnaik: ({ nama, jenis, saiz }) => zernio("/media/uploads", { method: "POST", key: randomUUID(), body: { filename: String(nama).slice(0, 180), contentType: jenis, size: saiz } }),
  siapmuat: ({ id }) => zernio(`/media/uploads/${encodeURIComponent(id)}/complete`, { method: "POST", key: randomUUID() }),
  async jadual({ bila, video, kunci, caption, plats }) {
    const t = Date.parse(bila);
    // Zernio terus post kalau masa dah lepas, jadi masa lepas ditolak di sini.
    if (!(t > Date.now() + 5 * 60e3)) throw new Ralat("masa_lepas", "Masa mesti sekurang-kurangnya 5 minit dari sekarang.");
    if (!/^https:\/\//.test(video || "")) throw new Ralat("tiada_video", "Video belum dimuat naik.");
    if (!kunci || !String(caption || "").trim()) throw new Ralat("tak_lengkap", "Caption belum lengkap.");
    const minta = [...new Set(plats || [])], ada = await akaun();
    if (!minta.length) throw new Ralat("tiada_platform", "Pilih platform dulu.");
    const platforms = minta.map((p) => {
      const a = ada.filter((x) => x.platform === p);
      if (a.length !== 1) throw new Ralat("akaun", a.length ? `Ada lebih dari satu akaun ${p} dalam Zernio.` : `Akaun ${p} belum disambung dalam Zernio.`);
      return { platform: p, accountId: a[0].id, ...(p === "tiktok" ? { platformOptions: { privacyLevel: "PUBLIC_TO_EVERYONE", allowComment: true, allowDuet: true, allowStitch: true } } : {}) };
    });
    const r = await zernio("/posts", { method: "POST", key: kunci, body: {
      content: caption, mediaItems: [{ type: "video", url: video }], platforms,
      scheduledFor: new Date(t).toISOString(), timezone: "Asia/Kuala_Lumpur",
    } });
    return { id: r.id, status: r.status, amaran: r.warnings || [] };
  },
};

export default async (req) => {
  try {
    if (req.method !== "POST") throw new Ralat("kaedah", "Guna POST.", 405);
    semakKata(req);
    const b = await req.json().catch(() => ({}));
    if (!Object.hasOwn(kerja, b.buat)) throw new Ralat("tak_kenal", "Arahan tak dikenali.");
    return balas({ data: await kerja[b.buat](b) });
  } catch (e) {
    if (e instanceof Ralat) return balas({ error: e.kod, mesej: e.message }, e.status);
    console.error(e);
    return balas({ error: "dalaman", mesej: "Ada masalah di pelayan." }, 500);
  }
};

export const config = { path: "/api/zernio", rateLimit: { windowLimit: 60, windowSize: 60, aggregateBy: ["ip", "domain"] } };
