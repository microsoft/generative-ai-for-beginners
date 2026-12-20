# Sumbangan

Projek ini mengalu-alukan sumbangan dan cadangan. Kebanyakan sumbangan memerlukan anda
bersetuju dengan Perjanjian Lesen Penyumbang (CLA) yang mengisytiharkan bahawa anda berhak untuk
dan benar-benar memberikan kepada kami hak untuk menggunakan sumbangan anda. Untuk butiran, lawati
<https://cla.microsoft.com>.

> Penting: apabila menterjemah teks dalam repositori ini, pastikan anda tidak menggunakan terjemahan mesin. Kami akan mengesahkan terjemahan melalui komuniti, jadi sila hanya menawarkan diri untuk menterjemah ke dalam bahasa yang anda mahir.

Apabila anda menghantar pull request, bot CLA akan menentukan secara automatik sama ada anda perlu
memberikan CLA dan melabelkan PR dengan sewajarnya (cth., label, komen). Ikuti sahaja
arahan yang diberikan oleh bot. Anda hanya perlu melakukannya sekali sahaja untuk semua repositori yang menggunakan CLA kami.

## Tata Kelakuan

Projek ini telah menerima pakai [Tata Kelakuan Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Untuk mendapatkan maklumat lanjut, baca [Soalan Lazim Tata Kelakuan](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika anda mempunyai soalan atau komen tambahan.

## Soalan atau Masalah?

Jangan buka isu GitHub untuk soalan sokongan umum, kerana senarai GitHub sepatutnya digunakan untuk permintaan ciri dan laporan pepijat. Dengan cara ini, kami dapat menjejak isu atau pepijat sebenar dalam kod dengan lebih mudah dan mengasingkan perbincangan umum daripada kod itu sendiri.

## Kesilapan taip, Isu, Pepijat dan Sumbangan

Setiap kali anda menghantar sebarang perubahan kepada repositori Generative AI for Beginners, sila ikuti cadangan ini.

* Sentiasa fork repositori ke akaun anda sendiri sebelum membuat pengubahsuaian
* Jangan gabungkan beberapa perubahan dalam satu pull request. Contohnya, hantar setiap pembaikan pepijat dan kemas kini dokumentasi melalui PR yang berasingan
* Jika pull request anda menunjukkan konflik cantuman, pastikan anda mengemas kini main setempat supaya sepadan dengan kandungan dalam repositori utama sebelum membuat pengubahsuaian
* Jika anda menghantar terjemahan, sila buat satu PR untuk semua fail yang diterjemahkan kerana kami tidak menerima terjemahan kandungan yang tidak lengkap
* Jika anda menghantar pembetulan kesilapan taip atau dokumentasi, anda boleh menggabungkan pengubahsuaian dalam satu PR jika sesuai

## Skop editorial dan produk pihak ketiga

Kurikulum ini memfokuskan teknologi Microsoft dan standard terbuka yang neutral vendor. Sumbangan harus mempunyai tujuan pendidikan yang jelas dan tidak boleh bertujuan terutamanya untuk memperkenalkan atau mempromosikan produk komersial pihak ketiga, perkhidmatan yang dihoskan, penghala model, SDK, pelayan MCP atau tawaran khusus vendor yang lain.

Perisian sumber terbuka dan kebergantungan pihak ketiga boleh dirujuk apabila diperlukan untuk menerangkan standard terbuka atau senario saling kendali, dibentangkan secara neutral dan tidak tertumpu pada produk atau titik akhir terhos vendor. Jika sumbangan yang anda cadangkan merangkumi produk atau perkhidmatan khusus vendor, buka isu dan dapatkan kelulusan penyelenggara sebelum menghantar pull request.

Penyumbang mesti mendedahkan sebarang pekerjaan, pemilikan, penajaan atau hubungan lain yang berkaitan dengan produk atau perkhidmatan yang dirujuk dalam sumbangan mereka. Jangan sertakan dakwaan tentang harga, prestasi, keselamatan, privasi atau perbandingan yang tidak disokong. Secara lalai, contoh yang boleh dijalankan tidak boleh menghantar data pelajar atau melakukan tindakan awam melalui perkhidmatan pihak ketiga luaran.

## Panduan Umum untuk Penulisan

- Pastikan semua URL anda dibalut dengan kurungan siku yang diikuti kurungan biasa, tanpa ruang tambahan di sekeliling atau di dalamnya `[]()`.
- Pastikan sebarang pautan relatif (iaitu pautan ke fail dan folder lain dalam repositori) bermula dengan `./` yang merujuk kepada fail atau folder dalam direktori kerja semasa atau `../` yang merujuk kepada fail atau folder dalam direktori kerja induk.
- Pastikan sebarang pautan relatif (iaitu pautan ke fail dan folder lain dalam repositori) mempunyai ID penjejakan (iaitu `?` atau `&` kemudian `wt.mc_id=` atau `WT.mc_id=`) pada penghujungnya. Pautan ke dalam direktori `translations/` dikecualikan daripada ID penjejakan, tetapi masih mesti merujuk kepada fail sedia ada.
- Pastikan sebarang URL daripada domain berikut _github.com, microsoft.com, visualstudio.com, aka.ms dan azure.com_ mempunyai ID penjejakan (iaitu `?` atau `&` kemudian `wt.mc_id=` atau `WT.mc_id=`) pada penghujungnya.
- Pastikan pautan anda tidak mengandungi tetapan setempat khusus negara (iaitu `/en-us/` atau `/en/`).
- Pastikan semua imej disimpan dalam folder `./images` .
- Pastikan nama imej bersifat deskriptif dan menggunakan aksara bahasa Inggeris, nombor serta tanda sempang.

## Aliran Kerja GitHub

Untuk persediaan eksport PDF dan penyelenggaraan kebergantungan TypeScript, lihat
[Alatan repositori](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Apabila anda menghantar pull request, empat aliran kerja berbeza akan dicetuskan untuk mengesahkan peraturan di atas.
Ikuti sahaja arahan yang disenaraikan di sini untuk lulus pemeriksaan aliran kerja.

- [Semak Laluan Relatif yang Rosak](#check-broken-relative-paths)
- [Semak Laluan Mempunyai Penjejakan](#check-paths-have-tracking)
- [Semak URL Mempunyai Penjejakan](#check-urls-have-tracking)
- [Semak URL Tidak Mengandungi Tetapan Setempat](#check-urls-dont-have-locale)

### Semak Laluan Relatif yang Rosak

Aliran kerja ini memastikan semua laluan relatif dalam fail anda berfungsi.
Repositori ini diterbitkan di GitHub Pages, jadi anda perlu berhati-hati semasa menaip pautan yang menghubungkan semuanya agar tidak mengarahkan sesiapa ke tempat yang salah.

Untuk memastikan pautan anda berfungsi dengan betul, gunakan VS Code untuk menyemaknya.

Contohnya, apabila anda menghalakan kursor ke mana-mana pautan dalam fail anda, anda akan diminta untuk mengikut pautan itu dengan menekan **ctrl + click**

![Tangkapan skrin pautan ikuti VS Code](../../translated_images/ms/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jika anda mengklik pautan dan pautan itu tidak berfungsi secara setempat, aliran kerja pasti akan dicetuskan dan pautan itu juga tidak akan berfungsi di GitHub.

Untuk membetulkan isu ini, cuba taip pautan dengan bantuan VS Code.

Apabila anda menaip `./` atau `../` VS Code akan meminta anda memilih daripada pilihan yang tersedia berdasarkan teks yang anda taip.

![Tangkapan skrin pemilihan laluan relatif dalam VS Code](../../translated_images/ms/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Ikuti laluan itu dengan mengklik fail atau folder yang dikehendaki dan anda akan pasti bahawa laluan anda tidak rosak.

Selepas menambah laluan relatif yang betul, simpan dan tolak perubahan anda. Aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

### Semak Laluan Mempunyai Penjejakan

Aliran kerja ini memastikan laluan relatif mempunyai ID penjejakan, kecuali pautan ke dalam direktori `translations/` . Semakan laluan rosak tetap mengesahkan sasaran terjemahan tersebut.
Repositori ini diterbitkan di GitHub Pages, jadi kita perlu menjejak pergerakan antara fail dan folder yang berbeza.

Untuk memastikan laluan relatif anda mempunyai penjejakan, semak teks berikut `?wt.mc_id=` pada penghujung laluan.
Jika teks itu ditambah pada laluan relatif anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen semakan GitHub yang menunjukkan laluan tidak mempunyai penjejakan](../../translated_images/ms/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Untuk membetulkan isu ini, cuba buka laluan fail yang diserlahkan oleh aliran kerja dan tambahkan ID penjejakan pada penghujung laluan relatif.

Selepas menambah ID penjejakan, simpan dan tolak perubahan anda. Aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

### Semak URL Mempunyai Penjejakan

Aliran kerja ini memastikan semua URL web mempunyai penjejakan.
Repositori ini tersedia untuk semua orang, jadi anda perlu memastikan akses dijejak agar sumber trafik dapat diketahui.

Untuk memastikan URL anda mempunyai penjejakan, semak teks berikut `?wt.mc_id=` pada penghujung URL.
Jika teks itu ditambah pada URL anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen semakan GitHub yang menunjukkan URL tidak mempunyai penjejakan](../../translated_images/ms/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Untuk membetulkan isu ini, cuba buka laluan fail yang diserlahkan oleh aliran kerja dan tambahkan ID penjejakan pada penghujung URL.

Selepas menambah ID penjejakan, simpan dan tolak perubahan anda. Aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

### Semak URL Tidak Mengandungi Tetapan Setempat

Aliran kerja ini memastikan tiada URL web yang mengandungi tetapan setempat khusus negara.
Repositori ini tersedia untuk semua orang di seluruh dunia, jadi pastikan tetapan setempat negara anda tidak disertakan dalam URL.

Untuk memastikan URL anda tidak mengandungi tetapan setempat negara, semak teks berikut `/en-us/` atau `/en/` atau mana-mana tetapan setempat bahasa yang lain di mana-mana dalam URL.
Jika teks itu tiada dalam URL anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen semakan GitHub yang menunjukkan tetapan setempat negara telah ditambah pada URL](../../translated_images/ms/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Untuk membetulkan isu ini, cuba buka laluan fail yang diserlahkan oleh aliran kerja dan alih keluar tetapan setempat negara daripada URL.

Selepas mengalih keluar tetapan setempat negara, simpan dan tolak perubahan anda. Aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, semuanya sudah sedia.

Tahniah! Kami akan menghubungi anda secepat mungkin dengan maklum balas tentang sumbangan anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->