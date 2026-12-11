# Alat repositori

## Eksport kurikulum ke PDF

Gunakan Node.js 22 atau yang lebih baharu. Dari akar repositori, jalankan:

```shell
npm ci
npm run pdf:install
npm run convert
```

Di Linux, Playwright mungkin juga memerlukan kebergantungan sistem untuk pelayar. Pasangkannya
dengan `npx playwright install --with-deps chromium`.

Penukar membaca pautan bab Markdown dalam `docs/_sidebar.md`, mengikut turutan,
dan menulis `pdf/readme.pdf`. Ubah `docsifytopdf.js` untuk menukar fail kandungan,
laluan output, margin cetakan atau mod media. Imej bab relatif dirujuk dari direktori asalnya. Fail HTML sementara sentiasa dipadamkan, termasuk jika berlaku kegagalan.
direktori asalnya. Fail HTML sementara sentiasa dipadamkan, termasuk jika berlaku kegagalan.

Eksport ini menggunakan Markdown-it dan Chromium Playwright dan bukannya rantaian alat
docsify-to-pdf yang telah dihentikan. JavaScript dalam dokumen yang dipaparkan dinyahdayakan.

## Kebergantungan pelajaran TypeScript

Aplikasi pelajaran TypeScript memerlukan Node.js 20 atau 22 dan yang lebih baharu. Aplikasi tersebut buat sementara waktu
menggunakan override hanya untuk kebergantungan minimatch nodemon kepada versi 11 kerana nodemon 3.1.14
masih meminta versi 10. Pastikan setiap salinan minimatch yang dikunci menggunakan versi 11.0.10 atau
lebih baharu, termasuk kebergantungan transitif glob, yang tidak diliputi oleh override nodemon
tidak liputi. Versi 11.0.6 hingga 11.0.9 terjejas oleh
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Buang override apabila nodemon menyokong versi minimatch yang telah ditampal dalam projek huluan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->