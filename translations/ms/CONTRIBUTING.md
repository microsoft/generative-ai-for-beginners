# Menyumbang

Projek ini mengalu-alukan sumbangan dan cadangan. Kebanyakan sumbangan memerlukan anda
bersetuju dengan Perjanjian Lesen Penyumbang (CLA) yang mengisytiharkan bahawa anda berhak untuk,
dan benar-benar memberikan kepada kami, hak untuk menggunakan sumbangan anda. Untuk mendapatkan butiran, lawati
<https://cla.microsoft.com>.

> Penting: apabila menterjemah teks dalam repo ini, sila pastikan anda tidak menggunakan terjemahan mesin. Kami akan mengesahkan terjemahan melalui komuniti, jadi sila hanya menawarkan diri untuk menterjemah bahasa yang anda kuasai.

Apabila anda menyerahkan permintaan tarik, CLA-bot akan menentukan secara automatik sama ada anda perlu
menyediakan CLA dan menghias PR dengan sewajarnya (cth., label, komen). Ikut sahaja
arahan yang diberikan oleh bot. Anda hanya perlu melakukan ini sekali sahaja merentas semua repositori yang menggunakan CLA kami.

## Tatakelakuan

Projek ini telah menerima pakai [Tatakelakuan Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Untuk maklumat lanjut, baca [Soalan Lazim Tatakelakuan](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika ada soalan atau komen tambahan.

## Soalan atau Masalah?

Sila jangan buka isu GitHub untuk soalan sokongan umum kerana senarai GitHub sepatutnya digunakan untuk permintaan ciri dan laporan pepijat. Dengan cara ini, kami dapat menjejaki isu atau pepijat sebenar daripada kod dengan lebih mudah dan mengasingkan perbincangan umum daripada kod sebenar.

## Kesilapan taip, isu, pepijat dan sumbangan

Setiap kali anda menghantar sebarang perubahan kepada repositori Generative AI for Beginners, sila ikut cadangan berikut.

* Sentiasa fork repositori ke akaun anda sendiri sebelum membuat pengubahsuaian
* Jangan gabungkan berbilang perubahan dalam satu permintaan tarik. Contohnya, hantar sebarang pembaikan pepijat dan kemas kini dokumentasi menggunakan PR yang berasingan
* Jika permintaan tarik anda menunjukkan konflik cantuman, pastikan anda mengemas kini main tempatan anda supaya menjadi cerminan kandungan dalam repositori utama sebelum membuat pengubahsuaian
* Jika anda menghantar terjemahan, sila buat satu PR untuk semua fail yang diterjemahkan kerana kami tidak menerima terjemahan kandungan yang separa
* Jika anda menghantar pembaikan kesilapan taip atau dokumentasi, anda boleh menggabungkan pengubahsuaian dalam satu PR jika sesuai

## Skop editorial dan produk pihak ketiga

Kurikulum ini memfokuskan pada teknologi Microsoft dan piawaian terbuka yang neutral vendor. Sumbangan hendaklah mempunyai tujuan pendidikan yang jelas dan tidak boleh bertujuan terutamanya untuk memperkenalkan atau mempromosikan produk komersial pihak ketiga, perkhidmatan terhos, penghala model, SDK, pelayan MCP atau penawaran khusus vendor yang lain.

Perisian sumber terbuka dan kebergantungan pihak ketiga boleh dirujuk apabila diperlukan untuk menerangkan piawaian terbuka atau senario saling kendali, disampaikan secara neutral dan tidak berpusat pada produk vendor atau titik akhir terhos. Jika sumbangan yang anda cadangkan merangkumi produk atau perkhidmatan khusus vendor, buka isu dan dapatkan kelulusan penyelenggara sebelum menghantar permintaan tarik.

Penyumbang mesti mendedahkan sebarang pekerjaan, pemilikan, penajaan atau hubungan lain yang berkaitan dengan produk atau perkhidmatan yang dirujuk dalam sumbangan mereka. Jangan sertakan dakwaan tentang harga, prestasi, keselamatan, privasi atau perbandingan yang tidak disokong. Contoh yang boleh dijalankan tidak boleh menghantar data pelajar atau melakukan tindakan awam melalui perkhidmatan pihak ketiga luaran secara lalai.

## Panduan Umum untuk penulisan

- Pastikan semua URL anda dibalut dengan kurungan siku diikuti kurungan biasa tanpa ruang tambahan di sekeliling atau di dalamnya `[]()`.
- Pastikan sebarang pautan relatif (iaitu pautan ke fail dan folder lain dalam repositori) bermula dengan `./` yang merujuk kepada fail atau folder yang terletak dalam direktori kerja semasa atau `../` yang merujuk kepada fail atau folder yang terletak dalam direktori kerja induk.
- Pastikan sebarang pautan relatif (iaitu pautan ke fail dan folder lain dalam repositori) mempunyai ID penjejakan (iaitu `?` atau `&` diikuti `wt.mc_id=` atau `WT.mc_id=`) pada penghujungnya.
- Pastikan sebarang URL daripada domain berikut _github.com, microsoft.com, visualstudio.com, aka.ms, dan azure.com_ mempunyai ID penjejakan (iaitu `?` atau `&` diikuti `wt.mc_id=` atau `WT.mc_id=`) pada penghujungnya.
- Pastikan pautan anda tidak mengandungi setempat khusus negara (iaitu `/en-us/` atau `/en/`).
- Pastikan semua imej disimpan dalam folder `./images`.
- Pastikan imej mempunyai nama yang deskriptif menggunakan aksara Inggeris, nombor dan tanda sempang dalam nama imej anda.

## Aliran Kerja GitHub

Untuk persediaan eksport PDF dan penyelenggaraan kebergantungan TypeScript, lihat
[Peralatan repositori](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Apabila anda menghantar permintaan tarik, empat aliran kerja berbeza akan dicetuskan untuk mengesahkan peraturan sebelumnya.
Ikut sahaja arahan yang disenaraikan di sini untuk lulus pemeriksaan aliran kerja.

- [Semak Laluan Relatif yang Rosak](#check-broken-relative-paths)
- [Semak Laluan Mempunyai Penjejakan](#check-paths-have-tracking)
- [Semak URL Mempunyai Penjejakan](#check-urls-have-tracking)
- [Semak URL Tidak Mempunyai Setempat](#check-urls-dont-have-locale)

### Semak Laluan Relatif yang Rosak

Aliran kerja ini memastikan sebarang laluan relatif dalam fail anda berfungsi.
Repositori ini disebarkan ke halaman GitHub, jadi anda perlu berhati-hati semasa menaip pautan yang menghubungkan semuanya supaya tidak mengarahkan sesiapa ke tempat yang salah.

Untuk memastikan pautan anda berfungsi dengan betul, gunakan VS code untuk menyemaknya.

Contohnya, apabila anda menghalakan kursor ke mana-mana pautan dalam fail anda, anda akan digesa untuk mengikuti pautan itu dengan menekan **ctrl + click**

![Tangkapan skrin pautan ikutan VS code](../../translated_images/ms/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Tangkapan skrin gesaan VS code untuk mengikuti pautan apabila anda menghalakan kursor ke pautan.")

Jika anda mengklik pautan dan pautan itu tidak berfungsi secara setempat, maka aliran kerja pasti akan dicetuskan dan pautan itu tidak akan berfungsi di GitHub.

Untuk membetulkan masalah ini, cuba taip pautan dengan bantuan VS code.

Apabila anda menaip `./` atau `../`, VS code akan menggesa anda untuk memilih daripada pilihan yang tersedia berdasarkan perkara yang anda taip.

![Tangkapan skrin pemilihan laluan relatif VS code](../../translated_images/ms/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Tangkapan skrin gesaan VS code untuk memilih laluan relatif daripada senarai pop timbul.")

Ikuti laluan dengan mengklik fail atau folder yang dikehendaki dan anda boleh memastikan bahawa laluan anda tidak rosak.

Setelah anda menambah laluan relatif yang betul, simpan dan hantar perubahan anda; aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, anda sudah boleh meneruskan.

### Semak Laluan Mempunyai Penjejakan

Aliran kerja ini memastikan sebarang laluan relatif mempunyai penjejakan.
Repositori ini disebarkan ke halaman GitHub, jadi kita perlu menjejaki pergerakan antara fail dan folder yang berbeza.

Untuk memastikan laluan relatif anda mempunyai penjejakan, semak sahaja teks berikut `?wt.mc_id=` pada penghujung laluan.
Jika teks itu ditambah pada laluan relatif anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen pemeriksaan GitHub tentang laluan yang tiada penjejakan](../../translated_images/ms/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Tangkapan skrin komen GitHub yang menunjukkan penjejakan tiada daripada laluan relatif")

Untuk membetulkan masalah ini, cuba buka laluan fail yang ditandakan oleh aliran kerja dan tambahkan ID penjejakan pada penghujung laluan relatif.

Setelah anda menambah ID penjejakan, simpan dan hantar perubahan anda; aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, anda sudah boleh meneruskan.

### Semak URL Mempunyai Penjejakan

Aliran kerja ini memastikan sebarang URL web mempunyai penjejakan.
Repositori ini tersedia untuk semua orang, jadi anda perlu memastikan akses dijejaki untuk mengetahui dari mana trafik datang.

Untuk memastikan URL anda mempunyai penjejakan, semak sahaja teks berikut `?wt.mc_id=` pada penghujung URL.
Jika teks itu ditambah pada URL anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen pemeriksaan GitHub tentang URL yang tiada penjejakan](../../translated_images/ms/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Tangkapan skrin komen GitHub yang menunjukkan penjejakan tiada daripada URL")

Untuk membetulkan masalah ini, cuba buka laluan fail yang ditandakan oleh aliran kerja dan tambahkan ID penjejakan pada penghujung URL.

Setelah anda menambah ID penjejakan, simpan dan hantar perubahan anda; aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, anda sudah boleh meneruskan.

### Semak URL Tidak Mempunyai Setempat

Aliran kerja ini memastikan sebarang URL web tidak mengandungi setempat khusus negara.
Repositori ini tersedia kepada semua orang di seluruh dunia, jadi anda perlu memastikan setempat negara anda tidak disertakan dalam URL.

Untuk memastikan URL anda tidak mengandungi setempat negara, semak sahaja teks berikut `/en-us/` atau `/en/` atau mana-mana setempat bahasa lain di mana-mana dalam URL.
Jika teks itu tiada dalam URL anda, anda akan lulus pemeriksaan ini.

Jika tidak, anda mungkin mendapat ralat berikut.

![Tangkapan skrin komen setempat negara pemeriksaan GitHub](../../translated_images/ms/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Tangkapan skrin komen GitHub yang menunjukkan setempat negara ditambahkan pada URL")

Untuk membetulkan masalah ini, cuba buka laluan fail yang ditandakan oleh aliran kerja dan alih keluar setempat negara daripada URL.

Setelah anda mengalih keluar setempat negara, simpan dan hantar perubahan anda; aliran kerja akan dicetuskan semula untuk mengesahkan perubahan anda.
Jika anda lulus pemeriksaan, anda sudah boleh meneruskan.

Tahniah! Kami akan menghubungi anda secepat mungkin dengan maklum balas tentang sumbangan anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->