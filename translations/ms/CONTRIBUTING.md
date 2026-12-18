# Menyumbang

Projek ini mengalu-alukan sumbangan dan cadangan. Kebanyakan sumbangan memerlukan anda
bersetuju dengan Perjanjian Lesen Penyumbang (CLA) yang mengisytiharkan bahawa anda berhak untuk,
dan benar-benar memberikan kepada kami hak untuk menggunakan sumbangan anda. Untuk butiran, lawati
<https://cla.microsoft.com>.

> Penting: semasa menterjemah teks dalam repositori ini, sila pastikan anda tidak menggunakan terjemahan mesin. Kami akan mengesahkan terjemahan melalui komuniti, jadi sila hanya menawarkan diri untuk menterjemah ke dalam bahasa yang anda kuasai.

Apabila anda menghantar permintaan tarik, bot CLA akan menentukan secara automatik sama ada anda perlu
menyediakan CLA dan menghias PR sewajarnya (cth., label, komen). Ikuti sahaja
arahan yang diberikan oleh bot. Anda hanya perlu melakukannya sekali sahaja untuk semua repositori yang menggunakan CLA kami.

## Tata Kelakuan

Projek ini telah menerima pakai [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Untuk maklumat lanjut, baca [Soalan Lazim Tata Kelakuan](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika ada sebarang soalan atau komen tambahan.

## Soalan atau Masalah?

Jangan buka isu GitHub untuk soalan sokongan umum kerana senarai GitHub sepatutnya digunakan untuk permintaan ciri dan laporan pepijat. Dengan cara ini, kita dapat menjejak isu atau pepijat sebenar daripada kod dengan lebih mudah dan mengasingkan perbincangan umum daripada kod itu sendiri.

## Kesilapan ejaan, Isu, Pepijat dan Sumbangan

Setiap kali anda menghantar sebarang perubahan kepada repositori Generative AI for Beginners, sila ikuti saranan ini.

* Sentiasa buat fork repositori ke akaun anda sendiri sebelum membuat pengubahsuaian
* Jangan gabungkan berbilang perubahan dalam satu permintaan tarik. Contohnya, hantar sebarang pembetulan pepijat dan kemas kini dokumentasi menggunakan PR yang berasingan
* Jika permintaan tarik anda menunjukkan konflik cantuman, pastikan anda mengemas kini main tempatan agar sepadan dengan main dalam repositori utama sebelum membuat pengubahsuaian
* Jika anda menghantar terjemahan, sila buat satu PR untuk semua fail yang diterjemahkan kerana kami tidak menerima terjemahan kandungan yang tidak lengkap
* Jika anda menghantar pembetulan kesilapan ejaan atau dokumentasi, anda boleh menggabungkan pengubahsuaian dalam satu PR jika sesuai

## Skop editorial dan produk pihak ketiga

Kurikulum ini menumpukan pada teknologi Microsoft dan piawaian terbuka yang neutral terhadap vendor. Sumbangan harus mempunyai tujuan pendidikan yang jelas dan tidak boleh bertujuan terutamanya untuk memperkenalkan atau mempromosikan produk komersial pihak ketiga, perkhidmatan hos, penghala model, SDK, pelayan MCP atau tawaran khusus vendor yang lain.

Perisian sumber terbuka dan kebergantungan pihak ketiga boleh dirujuk apabila diperlukan untuk menerangkan piawaian terbuka atau senario saling kendali, dibentangkan secara neutral dan tidak tertumpu pada produk atau titik akhir hos vendor. Jika sumbangan yang dicadangkan merangkumi produk atau perkhidmatan khusus vendor, buka isu dan dapatkan kelulusan penyelenggara sebelum menghantar permintaan tarik.

Penyumbang mesti mendedahkan sebarang pekerjaan, pemilikan, tajaan atau hubungan lain yang berkaitan dengan produk atau perkhidmatan yang dirujuk dalam sumbangan mereka. Jangan sertakan dakwaan tentang harga, prestasi, keselamatan, privasi atau perbandingan yang tidak disokong. Contoh yang boleh dijalankan tidak boleh menghantar data pelajar atau melakukan tindakan awam melalui perkhidmatan pihak ketiga luaran secara lalai.

## Panduan Umum untuk Penulisan

- Pastikan semua URL anda diapit oleh kurungan siku diikuti kurungan biasa tanpa ruang tambahan di sekeliling atau di dalamnya `[]()`.
- Pastikan sebarang pautan relatif (iaitu pautan ke fail dan folder lain dalam repositori) bermula dengan `./` yang merujuk kepada fail atau folder dalam direktori kerja semasa atau `../` yang merujuk kepada fail atau folder dalam direktori kerja induk.
- Pastikan sebarang pautan relatif (iaitu pautan ke fail dan folder lain dalam repositori) mempunyai ID penjejakan (iaitu `?` atau `&` kemudian `wt.mc_id=` atau `WT.mc_id=`) pada penghujungnya. Pautan ke direktori `translations/` dikecualikan daripada ID penjejakan, tetapi tetap mesti menuju ke fail yang wujud.
- Pastikan sebarang URL daripada domain berikut _github.com, microsoft.com, visualstudio.com, aka.ms, dan azure.com_ mempunyai ID penjejakan (iaitu `?` atau `&` kemudian `wt.mc_id=` atau `WT.mc_id=`) pada penghujungnya.
- Pastikan pautan anda tidak mengandungi setempat khusus negara (iaitu `/en-us/` atau `/en/`).
- Pastikan semua imej disimpan dalam folder `./images` tersebut.
- Pastikan nama imej bersifat deskriptif dan menggunakan aksara bahasa Inggeris, nombor dan tanda sempang.

## Aliran Kerja GitHub

Untuk persediaan eksport PDF dan penyelenggaraan kebergantungan TypeScript, lihat
[Alat repositori](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Apabila anda menghantar permintaan tarik, empat aliran kerja berbeza akan dicetuskan untuk mengesahkan peraturan di atas.
Ikuti sahaja arahan yang disenaraikan di sini untuk lulus pemeriksaan aliran kerja.

- [Semak Laluan Relatif yang Rosak](#check-broken-relative-paths)
- [Semak Laluan Mempunyai Penjejakan](#check-paths-have-tracking)
- [Semak URL Mempunyai Penjejakan](#check-urls-have-tracking)
- [Semak URL Tidak Mengandungi Setempat](#check-urls-dont-have-locale)

### Semak Laluan Relatif yang Rosak

Aliran kerja ini memastikan setiap laluan relatif dalam fail anda berfungsi.
Repositori ini diterbitkan ke GitHub Pages, jadi anda perlu berhati-hati semasa menaip pautan yang menghubungkan semuanya supaya tidak mengarahkan sesiapa ke tempat yang salah.

Untuk memastikan pautan anda berfungsi dengan betul, gunakan VS Code untuk menyemaknya.

Contohnya, apabila anda mengarahkan kursor ke mana-mana pautan dalam fail anda, anda akan digesa untuk mengikuti pautan itu dengan menekan **ctrl + klik**

![Tangkapan skrin pautan ikut VS Code](../../translated_images/ms/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jika anda mengklik pautan dan pautan itu tidak berfungsi secara setempat, sudah tentu aliran kerja akan dicetuskan dan pautan itu tidak akan berfungsi di GitHub.

Untuk membetulkan isu ini, cuba taip pautan dengan bantuan VS Code.

Apabila anda menaip `./` atau `../` VS Code akan meminta anda memilih daripada pilihan yang tersedia berdasarkan perkara yang anda taip.

![Tangkapan skrin pemilihan laluan relatif dalam VS Code](../../translated_images/ms/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Ikuti laluan itu dengan mengklik fail atau folder yang dikehendaki dan anda boleh memastikan laluan itu tidak rosak.

Selepas menambah laluan relatif yang betul, simpan dan hantar perubahan anda. Aliran kerja akan dicetuskan sekali lagi untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

### Semak Laluan Mempunyai Penjejakan

Aliran kerja ini memastikan laluan relatif mempunyai ID penjejakan, kecuali pautan ke direktori `translations/` . Pemeriksaan laluan rosak masih mengesahkan sasaran terjemahan tersebut.
Repositori ini diterbitkan ke GitHub Pages, jadi kita perlu menjejak pergerakan antara fail dan folder yang berbeza.

Untuk memastikan laluan relatif anda mempunyai penjejakan, semak teks berikut `?wt.mc_id=` pada penghujung laluan.
Jika teks itu ditambahkan pada laluan relatif anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen GitHub tentang laluan yang tiada penjejakan](../../translated_images/ms/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Untuk membetulkan isu ini, cuba buka laluan fail yang ditandakan oleh aliran kerja dan tambahkan ID penjejakan pada penghujung laluan relatif.

Selepas menambah ID penjejakan, simpan dan hantar perubahan anda. Aliran kerja akan dicetuskan sekali lagi untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

### Semak URL Mempunyai Penjejakan

Aliran kerja ini memastikan setiap URL web mempunyai penjejakan.
Repositori ini tersedia kepada semua orang, jadi anda perlu memastikan akses dijejak agar anda mengetahui dari mana trafik datang.

Untuk memastikan URL anda mempunyai penjejakan, semak teks berikut `?wt.mc_id=` pada penghujung URL.
Jika teks itu ditambahkan pada URL anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen GitHub tentang URL yang tiada penjejakan](../../translated_images/ms/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Untuk membetulkan isu ini, cuba buka laluan fail yang ditandakan oleh aliran kerja dan tambahkan ID penjejakan pada penghujung URL.

Selepas menambah ID penjejakan, simpan dan hantar perubahan anda. Aliran kerja akan dicetuskan sekali lagi untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

### Semak URL Tidak Mengandungi Setempat

Aliran kerja ini memastikan URL web tidak mengandungi setempat khusus negara.
Repositori ini tersedia kepada semua orang di seluruh dunia, jadi anda perlu memastikan setempat negara anda tidak disertakan dalam URL.

Untuk memastikan URL anda tidak mengandungi setempat negara, semak teks berikut `/en-us/` atau `/en/` atau setempat bahasa lain di mana-mana dalam URL.
Jika teks itu tiada dalam URL anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen GitHub tentang setempat negara](../../translated_images/ms/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Untuk membetulkan isu ini, cuba buka laluan fail yang ditandakan oleh aliran kerja dan buang setempat negara daripada URL.

Selepas membuang setempat negara, simpan dan hantar perubahan anda. Aliran kerja akan dicetuskan sekali lagi untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

Tahniah! Kami akan menghubungi anda secepat mungkin dengan maklum balas tentang sumbangan anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->