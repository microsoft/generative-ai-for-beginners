# Berkontribusi

Proyek ini menyambut kontribusi dan saran. Sebagian besar kontribusi mengharuskan Anda
menyetujui Perjanjian Lisensi Kontributor (CLA) yang menyatakan bahwa Anda berhak untuk,
dan benar-benar memberikan kepada kami hak untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi
<https://cla.microsoft.com>.

> Penting: saat menerjemahkan teks di repositori ini, pastikan Anda tidak menggunakan terjemahan mesin. Kami akan memverifikasi terjemahan melalui komunitas, jadi silakan hanya menawarkan diri untuk menerjemahkan ke bahasa yang Anda kuasai.

Saat mengirimkan pull request, bot CLA akan secara otomatis menentukan apakah Anda perlu
memberikan CLA dan menambahkan keterangan yang sesuai pada PR (misalnya label, komentar). Cukup ikuti
petunjuk yang diberikan oleh bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

## Kode Etik

Proyek ini telah mengadopsi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Untuk informasi selengkapnya, baca [FAQ Kode Etik](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika memiliki pertanyaan atau komentar tambahan.

## Pertanyaan atau Masalah?

Jangan membuat issue GitHub untuk pertanyaan dukungan umum karena daftar GitHub sebaiknya digunakan untuk permintaan fitur dan laporan bug. Dengan begitu, kami dapat lebih mudah melacak masalah atau bug yang sebenarnya pada kode dan memisahkan diskusi umum dari kode itu sendiri.

## Salah Ketik, Masalah, Bug, dan Kontribusi

Setiap kali mengirimkan perubahan ke repositori Generative AI for Beginners, ikuti rekomendasi berikut.

* Selalu fork repositori ke akun Anda sendiri sebelum membuat perubahan
* Jangan gabungkan beberapa perubahan dalam satu pull request. Misalnya, kirimkan perbaikan bug dan pembaruan dokumentasi melalui PR terpisah
* Jika pull request Anda menunjukkan konflik penggabungan, pastikan untuk memperbarui main lokal agar mencerminkan isi main di repositori utama sebelum membuat perubahan
* Jika mengirimkan terjemahan, buat satu PR untuk semua file yang diterjemahkan karena kami tidak menerima terjemahan konten yang hanya sebagian
* Jika mengirimkan perbaikan salah ketik atau dokumentasi, Anda dapat menggabungkan perubahan dalam satu PR jika sesuai

## Ruang Lingkup Editorial dan Produk Pihak Ketiga

Kurikulum ini berfokus pada teknologi Microsoft dan standar terbuka yang netral terhadap vendor. Kontribusi harus memiliki tujuan edukasi yang jelas dan tidak boleh terutama dimaksudkan untuk memperkenalkan atau mempromosikan produk komersial pihak ketiga, layanan terhosting, perute model, SDK, server MCP, atau penawaran spesifik vendor lainnya.

Perangkat lunak sumber terbuka dan dependensi pihak ketiga dapat disebutkan jika diperlukan untuk menjelaskan standar terbuka atau skenario interoperabilitas, disajikan secara netral, dan tidak berfokus pada produk atau endpoint terhosting milik vendor. Jika kontribusi yang Anda usulkan mencakup produk atau layanan spesifik vendor, buat issue dan dapatkan persetujuan maintainer sebelum mengirimkan pull request.

Kontributor harus mengungkapkan hubungan kerja, kepemilikan, sponsor, atau afiliasi lain yang relevan dengan produk atau layanan yang disebutkan dalam kontribusinya. Jangan sertakan klaim tentang harga, kinerja, keamanan, privasi, atau perbandingan yang tidak didukung. Contoh yang dapat dijalankan tidak boleh mengirimkan data peserta didik atau melakukan tindakan publik melalui layanan eksternal pihak ketiga secara default.

## Panduan Umum Penulisan

- Pastikan semua URL Anda dibungkus dengan tanda kurung siku, diikuti tanda kurung biasa, tanpa spasi tambahan di sekitar atau di dalamnya `[]()`.
- Pastikan setiap tautan relatif (yaitu tautan ke file dan folder lain di repositori) diawali dengan `./` yang merujuk ke file atau folder di direktori kerja saat ini atau `../` yang merujuk ke file atau folder di direktori kerja induk.
- Pastikan setiap tautan relatif (yaitu tautan ke file dan folder lain di repositori) memiliki ID pelacakan (yaitu `?` atau `&` lalu `wt.mc_id=` atau `WT.mc_id=`) di bagian akhir. Tautan ke direktori yang dihasilkan `translations/` dikecualikan dari penggunaan ID pelacakan, tetapi tetap harus mengarah ke file yang ada.
- Pastikan setiap URL dari domain berikut _github.com, microsoft.com, visualstudio.com, aka.ms, dan azure.com_ memiliki ID pelacakan (yaitu `?` atau `&` lalu `wt.mc_id=` atau `WT.mc_id=`) di bagian akhir.
- Pastikan tautan Anda tidak menyertakan locale khusus negara (yaitu `/en-us/` atau `/en/`).
- Pastikan semua gambar disimpan di folder `./images` .
- Pastikan gambar memiliki nama deskriptif yang menggunakan karakter bahasa Inggris, angka, dan tanda hubung.

## Workflow GitHub

Untuk penyiapan ekspor PDF dan pemeliharaan dependensi TypeScript, lihat
[Perangkat repositori](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Saat Anda mengirimkan pull request, empat workflow berbeda akan dijalankan untuk memvalidasi aturan di atas.
Cukup ikuti petunjuk yang tercantum di sini agar pemeriksaan workflow berhasil.

- [Periksa Jalur Relatif yang Rusak](#check-broken-relative-paths)
- [Periksa Apakah Jalur Memiliki Pelacakan](#check-paths-have-tracking)
- [Periksa Apakah URL Memiliki Pelacakan](#check-urls-have-tracking)
- [Periksa Apakah URL Tidak Memiliki Locale](#check-urls-dont-have-locale)

### Periksa Jalur Relatif yang Rusak

Workflow ini memastikan bahwa setiap jalur relatif dalam file Anda berfungsi.
Repositori ini diterapkan ke GitHub Pages, jadi Anda harus sangat berhati-hati saat mengetik tautan yang menghubungkan semuanya agar tidak mengarahkan siapa pun ke tempat yang salah.

Untuk memastikan tautan Anda berfungsi dengan baik, gunakan VS Code untuk memeriksanya.

Misalnya, saat mengarahkan kursor ke tautan mana pun di file Anda, Anda akan diminta untuk mengikuti tautan dengan menekan **ctrl + klik**

![Tangkapan layar VS Code untuk mengikuti tautan](../../translated_images/id/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jika Anda mengeklik tautan dan tautan itu tidak berfungsi secara lokal, workflow pasti akan terpicu dan tautan tersebut juga tidak akan berfungsi di GitHub.

Untuk memperbaiki masalah ini, coba ketik tautan dengan bantuan VS Code.

Saat Anda mengetik `./` atau `../` VS Code akan meminta Anda memilih dari opsi yang tersedia sesuai dengan teks yang Anda ketik.

![Tangkapan layar VS Code untuk memilih jalur relatif](../../translated_images/id/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Ikuti jalur dengan mengeklik file atau folder yang diinginkan dan Anda akan yakin bahwa jalur tersebut tidak rusak.

Setelah menambahkan jalur relatif yang benar, simpan dan push perubahan Anda. Workflow akan dijalankan lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti semuanya sudah siap.

### Periksa Apakah Jalur Memiliki Pelacakan

Workflow ini memastikan bahwa jalur relatif memiliki ID pelacakan, kecuali tautan ke direktori yang dihasilkan `translations/` . Pemeriksaan jalur rusak tetap memvalidasi target terjemahan tersebut.
Repositori ini diterapkan ke GitHub Pages, jadi kita perlu melacak perpindahan antarfile dan folder yang berbeda.

Untuk memastikan jalur relatif Anda memiliki pelacakan, periksa teks berikut `?wt.mc_id=` di bagian akhir jalur.
Jika teks tersebut ditambahkan ke jalur relatif Anda, pemeriksaan ini akan berhasil.

Jika tidak, Anda mungkin mendapatkan kesalahan berikut.

![Tangkapan layar komentar pemeriksaan GitHub tentang jalur yang tidak memiliki pelacakan](../../translated_images/id/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Untuk memperbaiki masalah ini, coba buka jalur file yang ditandai oleh workflow dan tambahkan ID pelacakan di akhir jalur relatif.

Setelah menambahkan ID pelacakan, simpan dan push perubahan Anda. Workflow akan dijalankan lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti semuanya sudah siap.

### Periksa Apakah URL Memiliki Pelacakan

Workflow ini memastikan bahwa setiap URL web memiliki pelacakan.
Repositori ini tersedia untuk semua orang, jadi Anda perlu memastikan aksesnya dilacak agar sumber lalu lintas dapat diketahui.

Untuk memastikan URL Anda memiliki pelacakan, periksa teks berikut `?wt.mc_id=` di bagian akhir URL.
Jika teks tersebut ditambahkan ke URL Anda, pemeriksaan ini akan berhasil.

Jika tidak, Anda mungkin mendapatkan kesalahan berikut.

![Tangkapan layar komentar pemeriksaan GitHub tentang URL yang tidak memiliki pelacakan](../../translated_images/id/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Untuk memperbaiki masalah ini, coba buka jalur file yang ditandai oleh workflow dan tambahkan ID pelacakan di akhir URL.

Setelah menambahkan ID pelacakan, simpan dan push perubahan Anda. Workflow akan dijalankan lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti semuanya sudah siap.

### Periksa Apakah URL Tidak Memiliki Locale

Workflow ini memastikan bahwa URL web tidak menyertakan locale khusus negara.
Repositori ini tersedia untuk semua orang di seluruh dunia, jadi pastikan untuk tidak menyertakan locale negara Anda dalam URL.

Untuk memastikan URL Anda tidak menyertakan locale negara, periksa teks berikut `/en-us/` atau `/en/` atau locale bahasa lainnya di bagian mana pun dalam URL.
Jika teks tersebut tidak ada dalam URL Anda, pemeriksaan ini akan berhasil.

Jika tidak, Anda mungkin mendapatkan kesalahan berikut.

![Tangkapan layar komentar pemeriksaan GitHub tentang locale negara](../../translated_images/id/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Untuk memperbaiki masalah ini, coba buka jalur file yang ditandai oleh workflow dan hapus locale negara dari URL.

Setelah menghapus locale negara, simpan dan push perubahan Anda. Workflow akan dijalankan lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti semuanya sudah siap.

Selamat! Kami akan segera menghubungi Anda dengan masukan tentang kontribusi Anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->