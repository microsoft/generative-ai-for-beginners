# Membangun Aplikasi AI Low-Code

[![Membangun Aplikasi AI Low-Code](../../../translated_images/id/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

## Pendahuluan

Setelah mempelajari cara membangun aplikasi pembuat gambar, mari kita bahas low-code. AI generatif dapat digunakan di berbagai bidang, termasuk low-code. Namun, apa itu low-code dan bagaimana kita dapat menambahkan AI ke dalamnya?

Pembuatan aplikasi dan solusi menjadi lebih mudah bagi pengembang tradisional maupun nonpengembang berkat Platform Pengembangan Low-Code. Platform Pengembangan Low-Code memungkinkan Anda membangun aplikasi dan solusi dengan sedikit atau tanpa kode. Hal ini dilakukan dengan menyediakan lingkungan pengembangan visual yang memungkinkan Anda menarik dan melepas komponen untuk membangun aplikasi dan solusi. Dengan demikian, Anda dapat membangun aplikasi dan solusi dengan lebih cepat dan menggunakan lebih sedikit sumber daya. Dalam pelajaran ini, kita akan membahas secara mendalam cara menggunakan low-code dan meningkatkan pengembangan low-code dengan AI menggunakan Power Platform.

Power Platform memberi organisasi kesempatan untuk memberdayakan tim mereka agar dapat membangun solusi sendiri melalui lingkungan low-code atau no-code yang intuitif. Lingkungan ini membantu menyederhanakan proses pembuatan solusi. Dengan Power Platform, solusi dapat dibuat dalam hitungan hari atau minggu, bukan bulan atau tahun. Power Platform terdiri atas lima produk utama: Power Apps, Power Automate, Power BI, Power Pages, dan Copilot Studio.

Pelajaran ini mencakup:

- Pengantar AI Generatif di Power Platform
- Pengantar Copilot dan cara menggunakannya
- Menggunakan AI Generatif untuk membangun aplikasi dan alur di Power Platform
- Memahami Model AI di Power Platform dengan AI Builder
- Membangun agen cerdas dengan Microsoft Copilot Studio

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan dapat:

- Memahami cara kerja Copilot di Power Platform.

- Membangun aplikasi Pelacak Tugas Siswa untuk startup pendidikan kita.

- Membangun alur Pemrosesan Faktur yang menggunakan AI untuk mengekstrak informasi dari faktur.

- Menerapkan praktik terbaik saat menggunakan Model AI Buat Teks dengan GPT.

- Memahami apa itu Microsoft Copilot Studio dan cara membangun agen cerdas dengannya.

Alat dan teknologi yang akan Anda gunakan dalam pelajaran ini adalah:

- **Power Apps**, untuk aplikasi Pelacak Tugas Siswa, yang menyediakan lingkungan pengembangan low-code untuk membangun aplikasi guna melacak, mengelola, dan berinteraksi dengan data.

- **Dataverse**, untuk menyimpan data aplikasi Pelacak Tugas Siswa. Dataverse menyediakan platform data low-code untuk menyimpan data aplikasi.

- **Power Automate**, untuk alur Pemrosesan Faktur, yang menyediakan lingkungan pengembangan low-code untuk membangun alur kerja guna mengotomatiskan proses Pemrosesan Faktur.

- **AI Builder**, untuk Model AI Pemrosesan Faktur, yang akan menggunakan Model AI siap pakai untuk memproses faktur bagi startup kita.

## AI Generatif di Power Platform

Peningkatan pengembangan low-code dan aplikasi dengan AI generatif merupakan fokus utama Power Platform. Tujuannya adalah memungkinkan semua orang membangun aplikasi, situs, dasbor yang didukung AI, serta mengotomatiskan proses dengan AI, _tanpa memerlukan keahlian ilmu data_. Tujuan ini dicapai dengan mengintegrasikan AI generatif ke dalam pengalaman pengembangan low-code di Power Platform dalam bentuk Copilot dan AI Builder.

### Bagaimana cara kerjanya?

Copilot adalah asisten AI yang memungkinkan Anda membangun solusi Power Platform dengan menjelaskan kebutuhan Anda dalam serangkaian langkah percakapan menggunakan bahasa alami. Misalnya, Anda dapat meminta asisten AI menjelaskan kolom apa saja yang akan digunakan aplikasi Anda, lalu asisten tersebut akan membuat aplikasi beserta model data yang mendasarinya. Anda juga dapat menjelaskan cara menyiapkan alur di Power Automate.

Anda dapat menggunakan fungsi berbasis Copilot sebagai fitur di layar aplikasi agar pengguna dapat menemukan wawasan melalui interaksi percakapan.

AI Builder adalah kemampuan AI low-code yang tersedia di Power Platform dan memungkinkan Anda menggunakan Model AI untuk membantu mengotomatiskan proses serta memprediksi hasil. Dengan AI Builder, Anda dapat menghadirkan AI ke aplikasi dan alur yang terhubung ke data di Dataverse atau berbagai sumber data cloud, seperti SharePoint, OneDrive, atau Azure.

Copilot tersedia di semua produk Power Platform: Power Apps, Power Automate, Power BI, Power Pages, dan Copilot Studio (sebelumnya Power Virtual Agents). AI Builder tersedia di Power Apps dan Power Automate. Dalam pelajaran ini, kita akan berfokus pada cara menggunakan Copilot dan AI Builder di Power Apps dan Power Automate untuk membangun solusi bagi startup pendidikan kita.

### Copilot di Power Apps

Sebagai bagian dari Power Platform, Power Apps menyediakan lingkungan pengembangan low-code untuk membangun aplikasi guna melacak, mengelola, dan berinteraksi dengan data. Power Apps adalah rangkaian layanan pengembangan aplikasi dengan platform data yang dapat diskalakan serta kemampuan untuk terhubung ke layanan cloud dan data lokal. Power Apps memungkinkan Anda membangun aplikasi yang berjalan di browser, tablet, dan ponsel, serta dapat dibagikan kepada rekan kerja. Power Apps memudahkan pengguna memulai pengembangan aplikasi melalui antarmuka sederhana, sehingga setiap pengguna bisnis maupun pengembang profesional dapat membangun aplikasi kustom. Pengalaman pengembangan aplikasi juga ditingkatkan dengan AI Generatif melalui Copilot.

Fitur asisten AI Copilot di Power Apps memungkinkan Anda menjelaskan jenis aplikasi yang dibutuhkan dan informasi yang ingin dilacak, dikumpulkan, atau ditampilkan oleh aplikasi. Copilot kemudian membuat aplikasi Canvas responsif berdasarkan deskripsi Anda. Setelah itu, Anda dapat menyesuaikan aplikasi sesuai kebutuhan. Copilot AI juga membuat dan menyarankan Tabel Dataverse dengan kolom yang diperlukan untuk menyimpan data yang ingin dilacak, beserta beberapa contoh data. Nanti dalam pelajaran ini, kita akan membahas Dataverse dan cara menggunakannya di Power Apps. Selanjutnya, Anda dapat menyesuaikan tabel sesuai kebutuhan melalui langkah-langkah percakapan dengan fitur asisten AI Copilot. Fitur ini tersedia langsung dari layar beranda Power Apps.

### Copilot di Power Automate

Sebagai bagian dari Power Platform, Power Automate memungkinkan pengguna membuat alur kerja otomatis di antara aplikasi dan layanan. Power Automate membantu mengotomatiskan proses bisnis berulang, seperti komunikasi, pengumpulan data, dan persetujuan keputusan. Antarmukanya yang sederhana memungkinkan pengguna dengan berbagai tingkat kemampuan teknis (mulai dari pemula hingga pengembang berpengalaman) untuk mengotomatiskan tugas kerja. Pengalaman pengembangan alur kerja juga ditingkatkan dengan AI Generatif melalui Copilot.

Fitur asisten AI Copilot di Power Automate memungkinkan Anda menjelaskan jenis alur yang dibutuhkan dan tindakan yang ingin dilakukan oleh alur tersebut. Copilot kemudian membuat alur berdasarkan deskripsi Anda. Setelah itu, Anda dapat menyesuaikan alur sesuai kebutuhan. Copilot AI juga membuat dan menyarankan tindakan yang diperlukan untuk menjalankan tugas yang ingin Anda otomatiskan. Nanti dalam pelajaran ini, kita akan membahas alur dan cara menggunakannya di Power Automate. Selanjutnya, Anda dapat menyesuaikan tindakan sesuai kebutuhan melalui langkah-langkah percakapan dengan fitur asisten AI Copilot. Fitur ini tersedia langsung dari layar beranda Power Automate.

## Membangun Agen Cerdas dengan Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (sebelumnya Power Virtual Agents) adalah komponen low-code Power Platform untuk membangun **agen AI** — copilot percakapan yang dapat menjawab pertanyaan, melakukan tindakan, dan mengotomatiskan tugas atas nama pengguna Anda. Seperti bagian Power Platform lainnya, agen ini dibuat dalam pengalaman visual yang mengutamakan bahasa alami: Anda menjelaskan tindakan yang diinginkan dari agen, lalu Copilot Studio membantu menyusun kerangka instruksi, pengetahuan, dan tindakannya.

Untuk startup pendidikan kita, Anda dapat membangun agen yang menjawab pertanyaan siswa tentang kursus, memeriksa tenggat tugas, bahkan mengirim email kepada instruktur — semuanya tanpa menulis kode.

Berikut beberapa kemampuan terbaru yang membuat Copilot Studio andal:

- **Jawaban generatif dari sumber pengetahuan Anda**. Alih-alih menulis setiap percakapan secara manual, Anda dapat menghubungkan **sumber pengetahuan** — situs web publik, SharePoint, OneDrive, Dataverse, file yang diunggah, atau data perusahaan melalui konektor — lalu agen akan menghasilkan jawaban yang berlandaskan sumber-sumber tersebut.

- **Orkestrasi generatif**. Alih-alih mengandalkan frasa pemicu yang kaku, agen menggunakan AI untuk memahami permintaan dan secara dinamis menentukan pengetahuan, topik, serta tindakan yang perlu digabungkan untuk memenuhinya, termasuk merangkai beberapa langkah.

- **Tindakan dan konektor**. Agen dapat *melakukan* berbagai hal, bukan sekadar mengobrol. Anda dapat memberi agen tindakan yang didukung oleh lebih dari 1.500 konektor Power Platform siap pakai, alur Power Automate, API REST kustom, prompt, atau **Model Context Protocol (MCP)** server.

- **Agen otonom**. Agen tidak terbatas pada merespons di jendela obrolan. Anda dapat membangun **agen otonom** yang dipicu oleh peristiwa — seperti email baru, rekaman baru di Dataverse, atau file yang diunggah — lalu bertindak di latar belakang untuk menyelesaikan tugas.

- **Orkestrasi multiagen**. Agen dapat memanggil agen lain. Agen Copilot Studio dapat menyerahkan tugas kepada atau diperluas oleh agen lain, termasuk agen yang diterbitkan ke Microsoft 365 Copilot dan agen yang dibangun di Microsoft Foundry.

- **Pilihan model**. Selain model bawaan, Anda dapat menggunakan model dari katalog model Microsoft Foundry untuk menyesuaikan cara agen bernalar dan merespons.

- **Terbitkan di mana saja**. Setelah dibuat, agen dapat diterbitkan ke berbagai saluran — Microsoft Teams, Microsoft 365 Copilot, situs web atau aplikasi kustom, dan lainnya — dengan keamanan, autentikasi, serta analitik yang dikelola melalui pengalaman admin Power Platform.

Anda dapat mulai membangun agen pertama di [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) dan mempelajari lebih lanjut di [dokumentasi Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Tugas: Kelola tugas siswa dan faktur untuk startup kita menggunakan Copilot

Startup kita menyediakan kursus online bagi siswa. Startup ini berkembang pesat dan kini kesulitan memenuhi permintaan kursusnya. Startup tersebut mempekerjakan Anda sebagai pengembang Power Platform untuk membantu mereka membangun solusi low-code guna mengelola tugas siswa dan faktur. Solusi mereka harus dapat membantu melacak dan mengelola tugas siswa melalui aplikasi serta mengotomatiskan proses pemrosesan faktur melalui alur kerja. Anda diminta menggunakan AI Generatif untuk mengembangkan solusi tersebut.

Saat mulai menggunakan Copilot, Anda dapat menggunakan [Pustaka Prompt Copilot Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) untuk memulai dengan prompt. Pustaka ini berisi daftar prompt yang dapat digunakan untuk membangun aplikasi dan alur dengan Copilot. Anda juga dapat menggunakan prompt dalam pustaka tersebut untuk mendapatkan gambaran tentang cara menjelaskan kebutuhan Anda kepada Copilot.

### Membangun Aplikasi Pelacak Tugas Siswa untuk Startup Kita

Para pendidik di startup kita kesulitan melacak tugas siswa. Mereka menggunakan spreadsheet untuk melacak tugas, tetapi hal ini semakin sulit dikelola seiring bertambahnya jumlah siswa. Mereka meminta Anda membangun aplikasi yang dapat membantu melacak dan mengelola tugas siswa. Aplikasi tersebut harus memungkinkan mereka menambahkan tugas baru, melihat tugas, memperbarui tugas, dan menghapus tugas. Aplikasi juga harus memungkinkan pendidik dan siswa melihat tugas yang sudah dinilai maupun yang belum dinilai.

Anda akan membangun aplikasi menggunakan Copilot di Power Apps dengan mengikuti langkah-langkah berikut:

1. Buka [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) layar beranda.

1. Gunakan area teks di layar beranda untuk menjelaskan aplikasi yang ingin Anda bangun. Misalnya, **_Saya ingin membangun aplikasi untuk melacak dan mengelola tugas siswa_**. Klik tombol **Kirim** untuk mengirim prompt ke Copilot AI.

![Jelaskan aplikasi yang ingin Anda bangun](../../../translated_images/id/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI akan menyarankan Tabel Dataverse dengan kolom yang diperlukan untuk menyimpan data yang ingin Anda lacak, beserta beberapa contoh data. Selanjutnya, Anda dapat menyesuaikan tabel sesuai kebutuhan melalui langkah-langkah percakapan dengan fitur asisten AI Copilot.

   > **Penting**: Dataverse adalah platform data yang mendasari Power Platform. Dataverse merupakan platform data low-code untuk menyimpan data aplikasi. Layanan ini dikelola sepenuhnya, menyimpan data dengan aman di Microsoft Cloud, dan disediakan di lingkungan Power Platform Anda. Dataverse dilengkapi kemampuan tata kelola data bawaan, seperti klasifikasi data, silsilah data, kontrol akses terperinci, dan banyak lagi. Anda dapat mempelajari lebih lanjut tentang Dataverse [di sini](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Kolom yang disarankan di tabel baru Anda](../../../translated_images/id/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Para pendidik ingin mengirim email kepada siswa yang telah mengumpulkan tugas agar mereka mendapat kabar tentang perkembangan tugasnya. Anda dapat menggunakan Copilot untuk menambahkan kolom baru ke tabel guna menyimpan email siswa. Misalnya, Anda dapat menggunakan prompt berikut untuk menambahkan kolom baru ke tabel: **_Saya ingin menambahkan kolom untuk menyimpan email siswa_**. Klik tombol **Kirim** untuk mengirim prompt ke Copilot AI.

![Menambahkan kolom baru](../../../translated_images/id/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI akan membuat kolom baru, lalu Anda dapat menyesuaikan kolom tersebut sesuai kebutuhan.

1. Setelah selesai dengan tabel, klik **Buat aplikasi** untuk membuat aplikasi.

1. Copilot AI akan membuat aplikasi Canvas responsif berdasarkan deskripsi Anda. Selanjutnya, Anda dapat menyesuaikan aplikasi sesuai kebutuhan.

1. Agar pendidik dapat mengirim email kepada siswa, Anda dapat menggunakan Copilot untuk menambahkan layar baru ke aplikasi. Misalnya, Anda dapat menggunakan prompt berikut untuk menambahkan layar baru ke aplikasi: **_Saya ingin menambahkan layar untuk mengirim email kepada siswa_**. Klik tombol **Kirim** untuk mengirim prompt ke Copilot AI.

![Menambahkan layar baru melalui instruksi prompt](../../../translated_images/id/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI akan membuat layar baru, lalu Anda dapat menyesuaikan layar tersebut sesuai kebutuhan.

1. Setelah selesai menggunakan aplikasi, klik tombol **Simpan** untuk menyimpan aplikasi.

1. Untuk membagikan aplikasi kepada para pendidik, klik tombol **Bagikan** lalu klik tombol **Bagikan** sekali lagi. Anda kemudian dapat membagikan aplikasi kepada para pendidik dengan memasukkan alamat email mereka.

> **Pekerjaan rumah Anda**: Aplikasi yang baru saja Anda buat merupakan awal yang baik, tetapi masih dapat ditingkatkan. Dengan fitur email, pendidik hanya dapat mengirim email kepada siswa secara manual dengan mengetik alamat email mereka. Dapatkah Anda menggunakan Copilot untuk membuat otomatisasi yang memungkinkan pendidik mengirim email kepada siswa secara otomatis saat mereka mengumpulkan tugas? Petunjuknya: dengan perintah yang tepat, Anda dapat menggunakan Copilot di Power Automate untuk membuatnya.

### Buat Tabel Informasi Faktur untuk Startup Kita

Tim keuangan startup kita kesulitan melacak faktur. Mereka telah menggunakan spreadsheet untuk melacak faktur, tetapi hal ini semakin sulit dikelola seiring bertambahnya jumlah faktur. Mereka meminta Anda membuat tabel yang membantu mereka menyimpan, melacak, dan mengelola informasi faktur yang mereka terima. Tabel ini akan digunakan untuk membuat otomatisasi yang mengekstrak semua informasi faktur dan menyimpannya di tabel. Tabel ini juga harus memungkinkan tim keuangan melihat faktur yang sudah dibayar dan yang belum dibayar.

Power Platform memiliki platform data dasar bernama Dataverse yang memungkinkan Anda menyimpan data untuk aplikasi dan solusi Anda. Dataverse menyediakan platform data low-code untuk menyimpan data aplikasi. Layanan ini dikelola sepenuhnya, menyimpan data dengan aman di Microsoft Cloud, dan disediakan di lingkungan Power Platform Anda. Layanan ini dilengkapi kemampuan tata kelola data bawaan, seperti klasifikasi data, silsilah data, kontrol akses terperinci, dan lainnya. Pelajari lebih lanjut [tentang Dataverse di sini](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Mengapa kita harus menggunakan Dataverse untuk startup kita? Tabel standar dan kustom di Dataverse menyediakan opsi penyimpanan data yang aman dan berbasis cloud. Tabel memungkinkan Anda menyimpan berbagai jenis data, serupa dengan penggunaan beberapa lembar kerja dalam satu buku kerja Excel. Anda dapat menggunakan tabel untuk menyimpan data yang sesuai dengan kebutuhan organisasi atau bisnis Anda. Beberapa manfaat yang akan diperoleh startup kita dari penggunaan Dataverse mencakup, tetapi tidak terbatas pada:

- **Mudah dikelola**: Metadata dan data disimpan di cloud, jadi Anda tidak perlu mengkhawatirkan detail penyimpanan atau pengelolaannya. Anda dapat berfokus pada pembuatan aplikasi dan solusi.

- **Aman**: Dataverse menyediakan opsi penyimpanan data yang aman dan berbasis cloud. Anda dapat mengontrol siapa yang memiliki akses ke data dalam tabel dan cara mereka mengaksesnya menggunakan keamanan berbasis peran.

- **Metadata yang kaya**: Jenis data dan relasi digunakan langsung di Power Apps

- **Logika dan validasi**: Anda dapat menggunakan aturan bisnis, bidang terhitung, dan aturan validasi untuk menerapkan logika bisnis dan menjaga keakuratan data.

Setelah mengetahui apa itu Dataverse dan alasan menggunakannya, mari kita lihat cara menggunakan Copilot untuk membuat tabel di Dataverse yang memenuhi kebutuhan tim keuangan kita.

> **Catatan** : Anda akan menggunakan tabel ini di bagian berikutnya untuk membuat otomatisasi yang mengekstrak semua informasi faktur dan menyimpannya di tabel.

Untuk membuat tabel di Dataverse menggunakan Copilot, ikuti langkah-langkah berikut:

1. Buka layar beranda [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) .

2. Di bilah navigasi sebelah kiri, pilih **Tabel** lalu klik **Jelaskan Tabel Baru**.

![Pilih tabel baru](../../../translated_images/id/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Di layar **Jelaskan Tabel Baru** , gunakan area teks untuk menjelaskan tabel yang ingin Anda buat. Misalnya, **_Saya ingin membuat tabel untuk menyimpan informasi faktur_**. Klik tombol **Kirim** untuk mengirimkan perintah ke Copilot AI.

![Jelaskan tabel](../../../translated_images/id/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI akan menyarankan Tabel Dataverse dengan bidang yang diperlukan untuk menyimpan data yang ingin Anda lacak serta beberapa contoh data. Anda kemudian dapat menyesuaikan tabel sesuai kebutuhan menggunakan fitur asisten Copilot AI melalui langkah-langkah percakapan.

![Tabel Dataverse yang disarankan](../../../translated_images/id/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Tim keuangan ingin mengirim email kepada pemasok untuk memberi tahu mereka tentang status faktur terkini. Anda dapat menggunakan Copilot untuk menambahkan bidang baru ke tabel guna menyimpan email pemasok. Misalnya, Anda dapat menggunakan perintah berikut untuk menambahkan bidang baru ke tabel: **_Saya ingin menambahkan kolom untuk menyimpan email pemasok_**. Klik tombol **Kirim** untuk mengirimkan perintah ke Copilot AI.

1. Copilot AI akan membuat bidang baru, lalu Anda dapat menyesuaikan bidang tersebut sesuai kebutuhan.

1. Setelah selesai membuat tabel, klik tombol **Buat** untuk membuat tabel.

## Model AI di Power Platform dengan AI Builder

AI Builder adalah kemampuan AI low-code yang tersedia di Power Platform dan memungkinkan Anda menggunakan Model AI untuk membantu mengotomatiskan proses dan memprediksi hasil. Dengan AI Builder, Anda dapat menghadirkan AI ke aplikasi dan alur yang terhubung ke data di Dataverse atau berbagai sumber data cloud, seperti SharePoint, OneDrive, atau Azure.

## Model AI Bawaan vs. Model AI Kustom

AI Builder menyediakan dua jenis Model AI: Model AI Bawaan dan Model AI Kustom. Model AI Bawaan adalah Model AI siap pakai yang dilatih oleh Microsoft dan tersedia di Power Platform. Model ini membantu Anda menambahkan kecerdasan ke aplikasi dan alur tanpa perlu mengumpulkan data, lalu membuat, melatih, dan menerbitkan model sendiri. Anda dapat menggunakan model ini untuk mengotomatiskan proses dan memprediksi hasil.

Beberapa Model AI Bawaan yang tersedia di Power Platform meliputi:

- **Ekstraksi Frasa Kunci**: Model ini mengekstrak frasa kunci dari teks.
- **Deteksi Bahasa**: Model ini mendeteksi bahasa teks.
- **Analisis Sentimen**: Model ini mendeteksi sentimen positif, negatif, netral, atau campuran dalam teks.
- **Pembaca Kartu Nama**: Model ini mengekstrak informasi dari kartu nama.
- **Pengenalan Teks**: Model ini mengekstrak teks dari gambar.
- **Deteksi Objek**: Model ini mendeteksi dan mengekstrak objek dari gambar.
- **Pemrosesan dokumen**: Model ini mengekstrak informasi dari formulir.
- **Pemrosesan Faktur**: Model ini mengekstrak informasi dari faktur.

Dengan Model AI Kustom, Anda dapat menghadirkan model sendiri ke AI Builder agar model tersebut berfungsi seperti model kustom AI Builder lainnya, sehingga Anda dapat melatih model menggunakan data sendiri. Anda dapat menggunakan model ini untuk mengotomatiskan proses dan memprediksi hasil di Power Apps maupun Power Automate. Ada batasan yang berlaku saat menggunakan model sendiri. Baca selengkapnya tentang [batasan ini](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![model AI Builder](../../../translated_images/id/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Tugas #2 - Buat Alur Pemrosesan Faktur untuk Startup Kita

Tim keuangan kesulitan memproses faktur. Mereka telah menggunakan spreadsheet untuk melacak faktur, tetapi hal ini semakin sulit dikelola seiring bertambahnya jumlah faktur. Mereka meminta Anda membuat alur kerja yang membantu memproses faktur menggunakan AI. Alur kerja ini harus memungkinkan mereka mengekstrak informasi dari faktur dan menyimpan informasi tersebut dalam tabel Dataverse. Alur kerja ini juga harus memungkinkan mereka mengirim email berisi informasi yang diekstrak kepada tim keuangan.

Setelah mengetahui apa itu AI Builder dan alasan menggunakannya, mari kita lihat cara menggunakan Model AI Pemrosesan Faktur di AI Builder, yang telah dibahas sebelumnya, untuk membuat alur kerja yang membantu tim keuangan memproses faktur.

Untuk membuat alur kerja yang membantu tim keuangan memproses faktur menggunakan Model AI Pemrosesan Faktur di AI Builder, ikuti langkah-langkah berikut:

1. Buka layar beranda [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) .

2. Gunakan area teks di layar beranda untuk menjelaskan alur kerja yang ingin Anda buat. Misalnya, **_Proses faktur saat tiba di kotak surat saya_**. Klik tombol **Kirim** untuk mengirimkan perintah ke Copilot AI.

   ![Copilot Power Automate](../../../translated_images/id/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. Copilot AI akan menyarankan tindakan yang perlu dilakukan untuk menjalankan tugas yang ingin Anda otomatisasi. Anda dapat mengeklik tombol **Berikutnya** untuk melanjutkan ke langkah berikutnya.

4. Pada langkah berikutnya, Power Automate akan meminta Anda menyiapkan koneksi yang diperlukan untuk alur. Setelah selesai, klik tombol **Buat alur** untuk membuat alur.

5. Copilot AI akan membuat alur, lalu Anda dapat menyesuaikannya sesuai kebutuhan.

6. Perbarui pemicu alur dan atur **Folder** ke folder tempat faktur akan disimpan. Misalnya, Anda dapat mengatur folder ke **Kotak Masuk**. Klik **Tampilkan opsi lanjutan** dan atur **Hanya dengan Lampiran** ke **Ya**. Ini akan memastikan bahwa alur hanya berjalan saat email dengan lampiran diterima di folder tersebut.

7. Hapus tindakan berikut dari alur: **HTML ke teks**, **Tulis**, **Tulis 2**, **Tulis 3** dan **Tulis 4** karena Anda tidak akan menggunakannya.

8. Hapus tindakan **Kondisi** dari alur karena Anda tidak akan menggunakannya. Tampilannya seharusnya seperti tangkapan layar berikut:

   ![power automate, hapus tindakan](../../../translated_images/id/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Klik tombol **Tambahkan tindakan** dan cari **Dataverse**. Pilih tindakan **Tambahkan baris baru** .

10. Pada tindakan **Ekstrak Informasi dari faktur** , perbarui **File Faktur** agar mengarah ke **Konten Lampiran** dari email. Dengan demikian, alur akan mengekstrak informasi dari lampiran faktur.

11. Pilih **Tabel** yang Anda buat sebelumnya. Misalnya, Anda dapat memilih tabel **Informasi Faktur** . Pilih konten dinamis dari tindakan sebelumnya untuk mengisi bidang berikut:

    - ID
    - Jumlah
    - Tanggal
    - Nama
    - Status - Atur **Status** ke **Menunggu**.
    - Email Pemasok - Gunakan konten dinamis **Dari** dari pemicu **Saat email baru tiba** .

    ![power automate tambahkan baris](../../../translated_images/id/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Setelah selesai membuat alur, klik tombol **Simpan** untuk menyimpan alur. Anda kemudian dapat menguji alur dengan mengirim email yang berisi faktur ke folder yang ditentukan dalam pemicu.

> **Pekerjaan rumah Anda**: Alur yang baru saja Anda buat merupakan awal yang baik. Sekarang, pikirkan cara membuat otomatisasi yang memungkinkan tim keuangan kita mengirim email kepada pemasok untuk memberi tahu mereka tentang status faktur terkini. Petunjuk: alur harus berjalan saat status faktur berubah.

## Gunakan Model AI Generasi Teks di Power Automate

Model AI Create Text with GPT di AI Builder memungkinkan Anda menghasilkan teks berdasarkan perintah dan didukung oleh Microsoft Azure OpenAI Service. Dengan kemampuan ini, Anda dapat mengintegrasikan teknologi GPT (Generative Pre-Trained Transformer) ke dalam aplikasi dan alur Anda untuk membuat berbagai alur otomatis dan aplikasi informatif.

Model GPT menjalani pelatihan ekstensif menggunakan data dalam jumlah besar, sehingga mampu menghasilkan teks yang sangat menyerupai bahasa manusia saat diberi perintah. Jika diintegrasikan dengan otomatisasi alur kerja, model AI seperti GPT dapat dimanfaatkan untuk menyederhanakan dan mengotomatiskan berbagai tugas.

Misalnya, Anda dapat membuat alur untuk secara otomatis menghasilkan teks untuk berbagai keperluan, seperti draf email, deskripsi produk, dan lainnya. Anda juga dapat menggunakan model ini untuk menghasilkan teks bagi berbagai aplikasi, seperti chatbot dan aplikasi layanan pelanggan yang memungkinkan agen layanan pelanggan merespons pertanyaan pelanggan secara efektif dan efisien.

![buat perintah](../../../translated_images/id/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Untuk mempelajari cara menggunakan Model AI ini di Power Automate, ikuti modul [Tambahkan kecerdasan dengan AI Builder dan GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Ingin menyesuaikan Copilot dan memaksimalkan manfaatnya? Jelajahi [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — koleksi instruksi, agen, keterampilan, dan konfigurasi yang dikontribusikan komunitas untuk membantu Anda memaksimalkan GitHub Copilot.

Lanjutkan ke Pelajaran 11 untuk mempelajari cara [mengintegrasikan AI Generatif dengan Function Calling](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->