# Perkakas repositori

## Ekspor kurikulum ke PDF

Gunakan Node.js 22 atau yang lebih baru. Dari root repositori, jalankan:

```shell
npm ci
npm run pdf:install
npm run convert
```

Di Linux, Playwright mungkin juga memerlukan dependensi sistem browser. Instal dependensi tersebut
dengan `npx playwright install --with-deps chromium`.

Konverter membaca tautan bab Markdown di `docs/_sidebar.md`, secara berurutan,
dan menulis `pdf/readme.pdf`. Ubah `docsifytopdf.js` untuk mengubah file konten,
jalur keluaran, margin cetak, atau mode media. Gambar bab dengan jalur relatif dimuat dari
direktori aslinya. HTML sementara selalu dihapus, termasuk jika terjadi kegagalan.

Ekspor ini menggunakan Markdown-it dan Chromium milik Playwright, bukan toolchain
docsify-to-pdf yang sudah dihentikan. JavaScript dalam dokumen yang dirender dinonaktifkan.

## Dependensi pelajaran TypeScript

Aplikasi pelajaran TypeScript memerlukan Node.js 20 atau 22 dan yang lebih baru. Aplikasi tersebut untuk sementara
hanya mengganti dependensi minimatch milik nodemon ke versi 11 karena nodemon 3.1.14
masih meminta versi 10. Pertahankan semua salinan minimatch yang dikunci pada versi 11.0.10 atau
yang lebih baru, termasuk dependensi transitif milik glob, yang tidak tercakup oleh penggantian nodemon
tersebut. Versi 11.0.6 hingga 11.0.9 terdampak oleh
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Hapus penggantian tersebut saat nodemon mendukung versi minimatch yang telah ditambal di upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->