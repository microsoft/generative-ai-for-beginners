# Berkontribusi

Proyek ini menyambut kontribusi dan saran. Sebagian besar kontribusi mengharuskan Anda
menyetujui Contributor License Agreement (CLA) yang menyatakan bahwa Anda berhak untuk,
dan benar-benar memberikan, hak kepada kami untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi
<https://cla.microsoft.com>.

> Penting: saat menerjemahkan teks di repositori ini, pastikan Anda tidak menggunakan terjemahan mesin. Kami akan memverifikasi terjemahan melalui komunitas, jadi mohon hanya menjadi sukarelawan untuk menerjemahkan ke bahasa yang Anda kuasai.

Saat Anda mengirimkan pull request, bot CLA akan secara otomatis menentukan apakah Anda perlu
memberikan CLA dan menandai PR dengan semestinya (misalnya, label, komentar). Cukup ikuti
instruksi yang diberikan oleh bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

## Kode Etik

Proyek ini telah mengadopsi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Untuk informasi selengkapnya, baca [FAQ Kode Etik](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika ada pertanyaan atau komentar tambahan.

## Pertanyaan atau Masalah?

Mohon jangan membuat issue GitHub untuk pertanyaan dukungan umum karena daftar GitHub sebaiknya digunakan untuk permintaan fitur dan laporan bug. Dengan demikian, kami dapat melacak masalah atau bug yang sebenarnya dalam kode dengan lebih mudah dan memisahkan diskusi umum dari kode itu sendiri.

## Salah Ketik, Masalah, Bug, dan Kontribusi

Setiap kali Anda mengirimkan perubahan ke repositori Generative AI for Beginners, ikuti rekomendasi berikut.

* Selalu fork repositori ke akun Anda sendiri sebelum melakukan perubahan
* Jangan gabungkan beberapa perubahan dalam satu pull request. Misalnya, kirimkan perbaikan bug dan pembaruan dokumentasi melalui PR terpisah
* Jika pull request Anda menunjukkan konflik penggabungan, pastikan untuk memperbarui main lokal Anda agar mencerminkan main di repositori utama sebelum melakukan perubahan
* Jika Anda mengirimkan terjemahan, buat satu PR untuk semua file yang diterjemahkan karena kami tidak menerima terjemahan konten yang tidak lengkap
* Jika Anda mengirimkan perbaikan salah ketik atau dokumentasi, Anda dapat menggabungkan perubahan dalam satu PR jika sesuai

## Cakupan editorial dan produk pihak ketiga

Kurikulum ini berfokus pada teknologi Microsoft dan standar terbuka yang netral terhadap vendor. Kontribusi harus memiliki tujuan edukasi yang jelas dan tidak boleh terutama dimaksudkan untuk memperkenalkan atau mempromosikan produk komersial pihak ketiga, layanan terkelola, perute model, SDK, server MCP, atau penawaran khusus vendor lainnya.

Perangkat lunak sumber terbuka dan dependensi pihak ketiga dapat disebutkan jika diperlukan untuk menjelaskan standar terbuka atau skenario interoperabilitas, disajikan secara netral, dan tidak berpusat pada produk atau endpoint terkelola milik suatu vendor. Jika kontribusi yang Anda usulkan mencakup produk atau layanan khusus vendor, buat issue dan dapatkan persetujuan maintainer sebelum mengirimkan pull request.

Kontributor harus mengungkapkan hubungan pekerjaan, kepemilikan, sponsor, atau afiliasi lain yang relevan dengan produk atau layanan yang disebutkan dalam kontribusinya. Jangan menyertakan klaim harga, kinerja, keamanan, privasi, atau perbandingan yang tidak didukung. Contoh yang dapat dijalankan tidak boleh mengirimkan data pelajar atau melakukan tindakan publik melalui layanan pihak ketiga eksternal secara default.

## Panduan Umum Penulisan

- Pastikan semua URL Anda diapit tanda kurung siku yang diikuti tanda kurung biasa tanpa spasi tambahan di sekeliling atau di dalamnya `[]()`.
- Pastikan setiap tautan relatif (yaitu tautan ke file dan folder lain di repositori) diawali dengan `./` yang merujuk ke file atau folder di direktori kerja saat ini, atau `../` yang merujuk ke file atau folder di direktori kerja induk.
- Pastikan setiap tautan relatif (yaitu tautan ke file dan folder lain di repositori) memiliki ID pelacakan (yaitu `?` atau `&` lalu `wt.mc_id=` atau `WT.mc_id=`) di bagian akhir.
- Pastikan setiap URL dari domain berikut _github.com, microsoft.com, visualstudio.com, aka.ms, dan azure.com_ memiliki ID pelacakan (yaitu `?` atau `&` lalu `wt.mc_id=` atau `WT.mc_id=`) di bagian akhir.
- Pastikan tautan Anda tidak menyertakan lokal khusus negara (yaitu `/en-us/` atau `/en/`).
- Pastikan semua gambar disimpan di folder `./images`.
- Pastikan gambar memiliki nama deskriptif yang menggunakan karakter, angka, dan tanda hubung bahasa Inggris.

## Alur Kerja GitHub

Untuk penyiapan ekspor PDF dan pemeliharaan dependensi TypeScript, lihat
[Peralatan repositori](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Saat Anda mengirimkan pull request, empat alur kerja berbeda akan dipicu untuk memvalidasi aturan sebelumnya.
Cukup ikuti instruksi yang tercantum di sini agar pemeriksaan alur kerja berhasil.

- [Periksa Jalur Relatif yang Rusak](#check-broken-relative-paths)
- [Periksa Apakah Jalur Memiliki Pelacakan](#check-paths-have-tracking)
- [Periksa Apakah URL Memiliki Pelacakan](#check-urls-have-tracking)
- [Periksa Apakah URL Tidak Memiliki Lokal](#check-urls-dont-have-locale)

### Periksa Jalur Relatif yang Rusak

Alur kerja ini memastikan semua jalur relatif dalam file Anda berfungsi.
Repositori ini diterapkan ke GitHub Pages, jadi Anda perlu sangat berhati-hati saat mengetik tautan yang menghubungkan semuanya agar tidak mengarahkan siapa pun ke tempat yang salah.

Untuk memastikan tautan Anda berfungsi dengan baik, cukup gunakan VS Code untuk memeriksanya.

Misalnya, saat Anda mengarahkan kursor ke tautan di file mana pun, Anda akan diminta untuk membuka tautan dengan menekan **ctrl + click**

![Tangkapan layar fitur ikuti tautan di VS Code](../../translated_images/id/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Tangkapan layar perintah VS Code untuk mengikuti tautan saat Anda mengarahkan kursor ke tautan.")

Jika Anda mengeklik tautan dan tautan tersebut tidak berfungsi secara lokal, alur kerja pasti akan terpicu dan tautan itu tidak akan berfungsi di GitHub.

Untuk memperbaiki masalah ini, coba ketik tautan dengan bantuan VS Code.

Saat Anda mengetik `./` atau `../`, VS Code akan meminta Anda memilih dari opsi yang tersedia sesuai dengan yang Anda ketik.

![Tangkapan layar pemilihan jalur relatif di VS Code](../../translated_images/id/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Tangkapan layar perintah VS Code untuk memilih jalur relatif dari daftar pop-up.")

Ikuti jalur dengan mengeklik file atau folder yang diinginkan, dan Anda dapat memastikan bahwa jalur Anda tidak rusak.

Setelah menambahkan jalur relatif yang benar, simpan dan push perubahan Anda; alur kerja akan terpicu lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti Anda siap melanjutkan.

### Periksa Apakah Jalur Memiliki Pelacakan

Alur kerja ini memastikan setiap jalur relatif memiliki pelacakan.
Repositori ini diterapkan ke GitHub Pages, jadi kita perlu melacak perpindahan di antara berbagai file dan folder.

Untuk memastikan jalur relatif Anda memiliki pelacakan, cukup periksa teks berikut `?wt.mc_id=` di bagian akhir jalur.
Jika teks tersebut ditambahkan ke jalur relatif Anda, pemeriksaan ini akan berhasil.

Jika tidak, Anda mungkin mendapatkan kesalahan berikut.

![Tangkapan layar komentar pemeriksaan jalur GitHub yang menunjukkan pelacakan hilang](../../translated_images/id/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Tangkapan layar komentar GitHub yang menunjukkan pelacakan yang hilang dari jalur relatif")

Untuk memperbaiki masalah ini, coba buka jalur file yang ditandai oleh alur kerja dan tambahkan ID pelacakan di bagian akhir jalur relatif.

Setelah menambahkan ID pelacakan, simpan dan push perubahan Anda; alur kerja akan terpicu lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti Anda siap melanjutkan.

### Periksa Apakah URL Memiliki Pelacakan

Alur kerja ini memastikan setiap URL web memiliki pelacakan.
Repositori ini tersedia untuk semua orang, jadi Anda perlu memastikan aksesnya dilacak untuk mengetahui asal lalu lintas.

Untuk memastikan URL Anda memiliki pelacakan, cukup periksa teks berikut `?wt.mc_id=` di bagian akhir URL.
Jika teks tersebut ditambahkan ke URL Anda, pemeriksaan ini akan berhasil.

Jika tidak, Anda mungkin mendapatkan kesalahan berikut.

![Tangkapan layar komentar pemeriksaan URL GitHub yang menunjukkan pelacakan hilang](../../translated_images/id/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Tangkapan layar komentar GitHub yang menunjukkan pelacakan yang hilang dari URL")

Untuk memperbaiki masalah ini, coba buka jalur file yang ditandai oleh alur kerja dan tambahkan ID pelacakan di bagian akhir URL.

Setelah menambahkan ID pelacakan, simpan dan push perubahan Anda; alur kerja akan terpicu lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti Anda siap melanjutkan.

### Periksa Apakah URL Tidak Memiliki Lokal

Alur kerja ini memastikan URL web tidak memiliki lokal khusus negara.
Repositori ini tersedia bagi semua orang di seluruh dunia, jadi pastikan Anda tidak menyertakan lokal negara Anda dalam URL.

Untuk memastikan URL Anda tidak memiliki lokal negara, cukup periksa apakah teks berikut `/en-us/` atau `/en/` atau lokal bahasa lainnya muncul di mana saja dalam URL.
Jika teks tersebut tidak ada dalam URL Anda, pemeriksaan ini akan berhasil.

Jika tidak, Anda mungkin mendapatkan kesalahan berikut.

![Tangkapan layar komentar pemeriksaan lokal negara GitHub](../../translated_images/id/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Tangkapan layar komentar GitHub yang menunjukkan lokal negara telah ditambahkan ke URL")

Untuk memperbaiki masalah ini, coba buka jalur file yang ditandai oleh alur kerja dan hapus lokal negara dari URL.

Setelah menghapus lokal negara, simpan dan push perubahan Anda; alur kerja akan terpicu lagi untuk memverifikasi perubahan tersebut.
Jika pemeriksaan berhasil, berarti Anda siap melanjutkan.

Selamat! Kami akan segera menghubungi Anda dengan masukan tentang kontribusi Anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->