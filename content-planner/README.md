# Content Studio

App ringan untuk semak 6 content sehari, simpan idea dan KIV, dan tengok jadual Zernio. Editing dan schedule dibuat dalam chat projek. App statik di Netlify, data disimpan dalam telefon.

## Pasang di Netlify
1. Netlify > **Add new project** > **Import an existing project** > GitHub > repo ini > **Deploy**. Tetapan build diambil dari `netlify.toml`.
2. Zernio > **API Keys** > cipta key baru.
3. Netlify > project ini > **Environment variables**, tambah dua:
   - `ZERNIO_API_KEY`: key dari langkah 2. Tandakan sebagai secret.
   - `KATA_LALUAN`: kata laluan pilihan sendiri, 12 aksara ke atas.
4. **Deploys** > **Trigger deploy**, supaya dua nilai tadi mula digunakan.
5. Buka link app di Safari > Share > **Add to Home Screen**. Dalam app: **Tetapan** > isi kata laluan yang sama.

Tanpa langkah 2 hingga 4, app tetap jalan, cuma jadual Zernio tak kelihatan.

## Nota
- Jangan letak API key dalam fail repo. Key hanya dibaca oleh `netlify/functions/zernio.mjs`.
- Idea ada dalam telefon sahaja. Guna **Tetapan > Simpan backup**.
- App hanya membaca Zernio. Kotak untuk setiap post diteka dari caption (`TEKA` dalam `index.html`), dan boleh ditukar dalam app.
- Idea yang tajuknya ada dalam caption post Zernio ditanda siap sendiri.
- Selepas ubah fail dalam `public/`, tukar nombor `C` dalam `public/sw.js`.
