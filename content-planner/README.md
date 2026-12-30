# Content Studio

App mingguan untuk rancang, jejak dan jadualkan content. App statik di Netlify, data disimpan dalam telefon.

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
- Idea dan status kerja ada dalam telefon sahaja. Guna **Tetapan > Simpan backup**.
- Video yang dilampirkan pada idea disimpan dalam telefon, dan dimuat naik ke storan media Zernio bila arahan dihantar kepada Claude. Link itu boleh dibuka sesiapa yang ada link, dan tamat selepas 7 hari.
- Selepas ubah fail dalam `public/`, tukar nombor `C` dalam `public/sw.js`.
