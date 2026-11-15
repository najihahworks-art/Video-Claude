# Rekod Perbualan: Logo Bisnes Kek Batik

Fail ini simpan rekod perbualan dan keputusan untuk projek logo, supaya boleh rujuk semula nanti.

## Sesi 1 — 15 Nov 2026

**Permintaan:** Buat logo untuk bisnes kek batik. Simpan rekod perbualan untuk rujukan masa depan.

**Status:** Maklumat asas diterima. 3 konsep pertama siap, tunggu pilihan.

**Soalan yang ditanya:**
1. Nama bisnes (dan tagline, kalau ada)
2. Gaya yang diminati: tradisional (motif batik/songket), moden minimalis, comel/mesra, atau mewah/premium
3. Warna pilihan (contoh: coklat + emas, coklat + krim, warna corak batik)
4. Di mana logo akan digunakan: label kotak/bekas, Instagram/TikTok, banner gerai, kad nama
5. Logo atau contoh yang disukai (kalau ada)

**Jawapan (15 Nov 2026):**
- Nama: **Batik Roll Bites**
- Gaya: moden minimalis, aesthetic
- Warna: coklat + krim
- Platform: TikTok, Instagram, Facebook, Threads
- Inspirasi: pembungkusan @mamibombay (`inspo/inspo-mamibombay.png`): wordmark tebal bulat gaya retro, band coklat beralun macam coklat cair, tulisan kecil huruf besar yang jarang-jarang

## Keputusan reka bentuk

Palet warna:
| Nama | Hex |
|---|---|
| Coklat gelap | `#4A2C1D` |
| Coklat sederhana | `#8A5A3B` |
| Krim | `#F3E6D0` |
| Krim cerah | `#FBF5EA` |

Font (semua percuma, Google Fonts, boleh guna untuk komersial): Bagel Fat One, Fraunces, Outfit, DM Sans.

### Konsep pusingan 1
- **A – Groovy:** huruf tebal bulat "batik / roll bites" dengan band beralun. Paling dekat dengan inspo. Ikon profil: "brb".
- **B – Serif lembut** _(simbol ditukar dalam pusingan 2)_: font serif elegan dengan simbol lingkaran (keratan kek batik gulung). Paling nampak premium. Ikon profil: lingkaran + "BRB".
- **C – Swirl badge** _(simbol ditukar dalam pusingan 2)_: bulatan coklat dengan lingkaran krim, huruf sans-serif yang jarang. Paling minimalis, dan ikonnya paling jelas walaupun saiz kecil.

Setiap konsep ada versi latar krim, latar coklat dan ikon profil (1200×1200).

### Pusingan 2: tukar simbol lingkaran (15 Nov 2026)

**Permintaan:** Logo yang berpusing (lingkaran) ditukar. Ambil inspirasi dari corak potongan kek batik (`inspo/inspo-potongan-kek-batik.jpg`).

**Perubahan:**
- Simbol lingkaran dalam konsep B dan C diganti dengan **potongan kek batik**: segi empat coklat bucu bulat, dengan kepingan biskut krim tersusun ikut lapisan. Setiap kepingan senget sikit, dan sebelah hujungnya macam biskut patah.
- Konsep C ditukar nama kepada **C – Batik Slice Badge** (fail `C-slice-*`).
- Konsep A tak berubah sebab memang tiada simbol lingkaran.

### Pusingan 3: bentuk bulat (15 Nov 2026)

**Permintaan:** Tukar bentuk segi empat jadi bulat, sebab produk ni kek batik **gulung** (roll).

**Perubahan:** Simbol jadi bulatan coklat. Kepingan biskut dipotong ikut bentuk bulat, jadi nampak macam keratan kek batik gulung yang baru dihiris. Ada bingkai coklat di sekeliling.

**Pilihan pemilik (15 Nov 2026):** Minta fail PNG untuk 3 versi ni:
- **C1** = `png/C-slice-brown.png` (konsep C, latar coklat)
- **B2** = `png/B-serif-cream.png` (konsep B, latar krim)
- **B3** = `png/B-serif-icon.png` (ikon profil "BRB")

(Nombor ikut lajur dalam `preview-semua-konsep.png`: 1 = latar coklat, 2 = latar krim, 3 = ikon.)

### Versi latar telus (15 Nov 2026)

**Permintaan:** Versi transparent untuk C1, B2, B3.

Setiap satu ada 2 warna, dalam `png-transparent/` (PNG, dipotong rapat ikut logo) dan `svg/transparent/`:
- `*-coklat.png`: tulisan coklat, untuk letak atas latar **cerah** (gambar produk, video terang)
- `*-krim.png`: tulisan krim, untuk letak atas latar **gelap**

Fail: `C1-slice-*`, `B2-serif-*`, `B3-icon-*`. Contoh rupa atas latar cerah dan gelap: `png-transparent/preview-transparent.png`.

## Tagline

**Permintaan (15 Nov 2026):** Tambah tagline yang cliché sikit, guna "be right back" (BRB = Batik Roll Bites) untuk kaitkan makan kek batik sebagai *sweet escape*.

**Tagline dalam logo sekarang:** "brb, on a sweet escape"

Pilihan lain:
1. Be right back, I'm on a sweet escape.
2. BRB, sweet escape in progress.
3. BRB. One bite, sweet escape.
4. Be right back, lost in a sweet escape.
5. Kejap, BRB. Tengah sweet escape. (versi rojak untuk caption TikTok)
6. Brb, in my sweet escape era.

**Tagline pilihan pemilik:** _(belum)_

## Fail logo

- `preview-semua-konsep.png`: semua konsep dalam satu gambar
- `svg/`: fail vektor (boleh besarkan tanpa pecah, untuk cetak)
- `png/`: 1200×1200, sedia untuk upload ke media sosial
- `source/make_logos.py`: skrip untuk jana semula logo
