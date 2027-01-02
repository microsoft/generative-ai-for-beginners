# Alat repositori

## Eksport kurikulum ke PDF

Gunakan Node.js 22 atau lebih baharu. Dari akar repositori, jalankan:

```shell
npm ci
npm run pdf:install
npm run convert
```

Di Linux, Playwright mungkin juga memerlukan kebergantungan sistem penyemak imbas. Pasangkannya
dengan `npx playwright install --with-deps chromium`.

Penukar membaca pautan bab Markdown dalam `docs/_sidebar.md`, mengikut turutan,
dan menulis `pdf/readme.pdf`. Edit `docsifytopdf.js` untuk menukar fail kandungan,
laluan output, jidar cetakan atau mod media. Imej bab relatif diselesaikan berdasarkan
direktori asalnya. HTML sementara sentiasa dialih keluar, termasuk jika berlaku kegagalan.

Eksport ini menggunakan Markdown-it dan Chromium Playwright, bukannya rantaian alat
docsify-to-pdf yang telah dihentikan. JavaScript dalam dokumen yang dipaparkan dilumpuhkan.

## Kebergantungan pelajaran TypeScript

Aplikasi pelajaran TypeScript memerlukan Node.js 20 atau 22 dan versi lebih baharu. Aplikasi ini buat sementara waktu
hanya menggantikan kebergantungan minimatch milik nodemon dengan versi 11 kerana nodemon 3.1.14
masih meminta versi 10. Kekalkan setiap salinan minimatch yang dikunci pada versi 11.0.10 atau lebih baharu,
termasuk kebergantungan transitif glob, yang tidak diliputi oleh penggantian nodemon.
Versi 11.0.6 hingga 11.0.9 terjejas oleh
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Buang penggantian itu apabila nodemon menyokong versi minimatch yang telah ditampal di hulu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->