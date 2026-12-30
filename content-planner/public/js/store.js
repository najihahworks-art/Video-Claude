/* Lapisan data, macam app follow up: semua disimpan dalam telefon ini (localStorage) dan boleh dibackup.
   Zernio pula melalui /api/zernio, dengan kata laluan Jiha. */
(() => {
"use strict";
const K = "content-planner-v1", KK = K + "-kata", KINDS = ["jobs", "posts", "refs"];
const rid = () => [...crypto.getRandomValues(new Uint8Array(12))].map(x => (x % 36).toString(36)).join("") + Date.now().toString(36);
const all = () => { const a = JSON.parse(localStorage.getItem(K) || "{}"); KINDS.forEach(k => a[k] = a[k] || {}); return a; };
const subs = {};
const fire = c => { const o = all()[c]; (subs[c] || []).forEach(f => f({ docs: Object.keys(o).map(id => ({ id, exists: true, data: () => o[id] })), metadata: { fromCache: false } })); };
const put = (c, f) => { const a = all(); f(a[c]); localStorage.setItem(K, JSON.stringify(a)); fire(c); };
const doc = path => { const [c, id] = path.split("/"); return { id,
  async set(v) { put(c, o => { o[id] = v; }); },
  async update(v) { put(c, o => { if (!o[id]) throw new Error("not_found"); Object.assign(o[id], v); }); },
  async delete() { put(c, o => { delete o[id]; }); } }; };
const db = { doc, collection: c => ({ doc: () => doc(c + "/" + rid()), async add(v) { const d = doc(c + "/" + rid()); await d.set(v); return d; }, limit() { return this; },
  onSnapshot(f) { (subs[c] = subs[c] || []).push(f); setTimeout(() => fire(c)); } }) };
addEventListener("storage", e => { if (e.key === K) KINDS.forEach(fire); });

/* Video dan gambar bahan: disimpan dalam telefon (IndexedDB), dimuat naik hanya bila arahan dihantar kepada Claude. */
let idb;
const kotak = () => idb = idb || new Promise((ok, no) => { const r = indexedDB.open("content-planner-bahan", 1); r.onupgradeneeded = () => r.result.createObjectStore("f"); r.onsuccess = () => ok(r.result); r.onerror = () => { idb = null; no(r.error); }; });
const bahan = async (mod, f) => { const d = await kotak(); return new Promise((ok, no) => { const t = d.transaction("f", mod), r = f(t.objectStore("f")); t.oncomplete = () => ok(r.result); t.onerror = t.onabort = () => no(t.error || new Error("gagal simpan")); }); };

async function fn(buat, isi = {}) {
  let r, j = {};
  try { r = await fetch("/api/zernio", { method: "POST", headers: { "Content-Type": "application/json", "x-kata-laluan": encodeURIComponent(localStorage.getItem(KK) || "") }, body: JSON.stringify({ buat, ...isi }) }); }
  catch (_) { throw Object.assign(new Error("Tiada sambungan internet."), { code: "sambungan" }); }
  try { j = await r.json(); } catch (_) {}
  if (!r.ok || !("data" in j)) throw Object.assign(new Error(j.mesej || (r.status === 429 ? "Terlalu banyak cubaan. Tunggu seminit." : "Sambungan Zernio belum dipasang di Netlify.")), { code: j.error || "belum_sedia" });
  return j.data;
}

window.STUDIO = {
  db,
  bahan: { async simpan(f) { const id = rid(); await bahan("readwrite", s => s.put(f, id)); return id; }, ambil: id => bahan("readonly", s => s.get(id)), buang: id => bahan("readwrite", s => s.delete(id)) },
  get kata() { return localStorage.getItem(KK) || ""; },
  set kata(v) { v ? localStorage.setItem(KK, v) : localStorage.removeItem(KK); },
  backup: () => JSON.stringify({ app: K, tarikh: new Date().toISOString(), ...all() }),
  // Tambah ke data sedia ada. Item yang sama ID diganti dengan yang dalam backup.
  pulih(teks) {
    const b = JSON.parse(teks); if (!b || b.app !== K) throw new Error("bukan backup");
    const a = all(); let n = 0;
    for (const k of KINDS) for (const id in b[k] || {}) if (/^[\w-]{1,80}$/.test(id) && b[k][id] && typeof b[k][id] === "object") { a[k][id] = b[k][id]; n++; }
    localStorage.setItem(K, JSON.stringify(a)); KINDS.forEach(fire); return n;
  },
  zernio: {
    senarai: (dari, hingga) => fn("senarai", { dari, hingga }), prestasi: (dari, hingga, mula) => fn("prestasi", { dari, hingga, mula }),
    akaun: () => fn("akaun"), jadual: b => fn("jadual", b),
    async video(file, maju) {
      const jenis = file.type || (/\.mov$/i.test(file.name) ? "video/quicktime" : "video/mp4");
      const u = await fn("muatnaik", { nama: file.name, jenis, saiz: file.size });
      await new Promise((ok, no) => { const x = new XMLHttpRequest(); x.open("PUT", u.uploadUrl); x.setRequestHeader("Content-Type", jenis);
        x.upload.onprogress = e => e.lengthComputable && maju(Math.round(e.loaded / e.total * 100));
        x.onload = () => x.status < 300 ? ok() : no(new Error("Muat naik ditolak (" + x.status + ").")); x.onerror = () => no(new Error("Muat naik terputus.")); x.send(file); });
      return (await fn("siapmuat", { id: u.id })).url;
    }
  }
};
if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});
})();
