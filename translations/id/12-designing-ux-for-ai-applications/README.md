# Merancang UX untuk Aplikasi AI

[![Merancang UX untuk Aplikasi AI](../../../translated_images/id/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

Pengalaman pengguna merupakan aspek yang sangat penting dalam membangun aplikasi. Pengguna harus dapat menggunakan aplikasi Anda secara efisien untuk menyelesaikan tugas. Efisiensi itu penting, tetapi Anda juga perlu merancang aplikasi agar dapat digunakan oleh semua orang, sehingga _mudah diakses_. Bab ini akan berfokus pada aspek tersebut agar Anda dapat merancang aplikasi yang bisa dan ingin digunakan orang.

## Pendahuluan

Pengalaman pengguna adalah cara pengguna berinteraksi dengan dan menggunakan produk atau layanan tertentu, baik itu sistem, alat, maupun desain. Saat mengembangkan aplikasi AI, pengembang tidak hanya berfokus untuk memastikan pengalaman pengguna yang efektif, tetapi juga etis. Dalam pelajaran ini, kita akan membahas cara membangun aplikasi Kecerdasan Buatan (AI) yang memenuhi kebutuhan pengguna.

Pelajaran ini akan membahas beberapa hal berikut:

- Pengantar Pengalaman Pengguna dan Memahami Kebutuhan Pengguna
- Merancang Aplikasi AI yang Tepercaya dan Transparan
- Merancang Aplikasi AI untuk Kolaborasi dan Umpan Balik

## Tujuan pembelajaran

Setelah mengikuti pelajaran ini, Anda akan mampu:

- Memahami cara membangun aplikasi AI yang memenuhi kebutuhan pengguna.
- Merancang aplikasi AI yang mendorong kepercayaan dan kolaborasi.

### Prasyarat

Luangkan waktu untuk membaca lebih lanjut tentang [pengalaman pengguna dan pemikiran desain.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Pengantar Pengalaman Pengguna dan Memahami Kebutuhan Pengguna

Dalam perusahaan rintisan pendidikan fiktif kita, ada dua pengguna utama, yaitu guru dan siswa. Keduanya memiliki kebutuhan yang unik. Desain yang berpusat pada pengguna memprioritaskan pengguna dan memastikan produk relevan serta bermanfaat bagi mereka yang menjadi sasarannya.

Aplikasi harus **bermanfaat, andal, mudah diakses, dan menyenangkan** agar memberikan pengalaman pengguna yang baik.

### Kegunaan

Bermanfaat berarti aplikasi memiliki fungsi yang sesuai dengan tujuan penggunaannya, seperti mengotomatiskan proses penilaian atau membuat kartu belajar untuk mengulang materi. Aplikasi yang mengotomatiskan proses penilaian harus dapat memberikan nilai secara akurat dan efisien pada tugas siswa berdasarkan kriteria yang telah ditentukan. Demikian pula, aplikasi yang membuat kartu belajar untuk mengulang materi harus dapat menghasilkan pertanyaan yang relevan dan beragam berdasarkan datanya.

### Keandalan

Andal berarti aplikasi dapat menjalankan tugasnya secara konsisten dan tanpa kesalahan. Namun, AI sama seperti manusia tidaklah sempurna dan dapat melakukan kesalahan. Aplikasi mungkin mengalami kesalahan atau situasi tak terduga yang memerlukan intervensi atau koreksi manusia. Bagaimana Anda menangani kesalahan? Di bagian terakhir pelajaran ini, kita akan membahas bagaimana sistem dan aplikasi AI dirancang untuk mendukung kolaborasi dan umpan balik.

### Aksesibilitas

Mudah diakses berarti pengalaman pengguna dirancang untuk pengguna dengan berbagai kemampuan, termasuk penyandang disabilitas, agar tidak ada yang tertinggal. Dengan mengikuti pedoman dan prinsip aksesibilitas, solusi AI menjadi lebih inklusif, mudah digunakan, dan bermanfaat bagi semua pengguna.

### Menyenangkan

Menyenangkan berarti aplikasi nyaman digunakan. Pengalaman pengguna yang menarik dapat berdampak positif bagi pengguna, mendorong mereka untuk kembali menggunakan aplikasi, sekaligus meningkatkan pendapatan bisnis.

![gambar yang mengilustrasikan pertimbangan UX dalam AI](../../../translated_images/id/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Tidak semua tantangan dapat diselesaikan dengan AI. AI hadir untuk meningkatkan pengalaman pengguna, baik dengan mengotomatiskan tugas manual maupun mempersonalisasi pengalaman pengguna.

## Merancang Aplikasi AI yang Tepercaya dan Transparan

Membangun kepercayaan sangat penting saat merancang aplikasi AI. Kepercayaan membuat pengguna yakin bahwa aplikasi akan menyelesaikan pekerjaan, memberikan hasil secara konsisten, dan menghasilkan sesuatu yang mereka butuhkan. Risiko dalam hal ini adalah kurang percaya dan terlalu percaya. Kurang percaya terjadi ketika pengguna hanya memiliki sedikit atau bahkan tidak memiliki kepercayaan pada sistem AI, sehingga mereka menolak aplikasi Anda. Terlalu percaya terjadi ketika pengguna melebih-lebihkan kemampuan sistem AI, sehingga terlalu memercayainya. Misalnya, dalam kasus terlalu percaya pada sistem penilaian otomatis, guru mungkin tidak memeriksa sebagian tugas untuk memastikan sistem penilaian berfungsi dengan baik. Akibatnya, siswa dapat menerima nilai yang tidak adil atau tidak akurat, atau kehilangan kesempatan untuk mendapatkan umpan balik dan berkembang.

Dua cara untuk memastikan kepercayaan menjadi inti desain adalah keterjelasan dan kendali.

### Keterjelasan

Ketika AI membantu memberikan informasi untuk pengambilan keputusan, misalnya dalam mendidik generasi mendatang, guru dan orang tua perlu memahami cara keputusan AI dibuat. Inilah yang disebut keterjelasan—memahami cara aplikasi AI mengambil keputusan. Merancang sistem agar jelas berarti menambahkan detail yang menunjukkan bagaimana AI menghasilkan keluaran. Pengguna harus mengetahui bahwa keluaran tersebut dihasilkan oleh AI, bukan manusia. Misalnya, alih-alih mengatakan "Mulai mengobrol dengan tutor Anda sekarang", katakan "Gunakan tutor AI yang menyesuaikan diri dengan kebutuhan Anda dan membantu Anda belajar sesuai kecepatan Anda."

![halaman awal aplikasi dengan ilustrasi yang jelas tentang keterjelasan dalam aplikasi AI](../../../translated_images/id/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Contoh lainnya adalah cara AI menggunakan data pengguna dan data pribadi. Misalnya, pengguna dengan persona siswa mungkin memiliki batasan berdasarkan personanya. AI mungkin tidak dapat mengungkapkan jawaban atas pertanyaan, tetapi dapat membantu mengarahkan pengguna untuk memikirkan cara menyelesaikan masalah.

![AI menjawab pertanyaan berdasarkan persona](../../../translated_images/id/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Aspek penting terakhir dari keterjelasan adalah menyederhanakan penjelasan. Siswa dan guru mungkin bukan ahli AI, jadi penjelasan tentang hal yang dapat atau tidak dapat dilakukan aplikasi harus sederhana dan mudah dipahami.

![penjelasan sederhana tentang kemampuan AI](../../../translated_images/id/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Kendali

AI generatif memungkinkan kolaborasi antara AI dan pengguna. Misalnya, pengguna dapat mengubah prompt untuk mendapatkan hasil yang berbeda. Selain itu, setelah keluaran dihasilkan, pengguna harus dapat mengubah hasilnya agar merasa memiliki kendali. Contohnya, saat menggunakan Microsoft Copilot (yang sebelumnya bernama Bing Chat), Anda dapat menyesuaikan prompt berdasarkan format, nada, dan panjangnya. Anda juga dapat mengubah keluaran seperti yang ditunjukkan di bawah ini:

![hasil pencarian Bing dengan opsi untuk mengubah prompt dan keluaran](../../../translated_images/id/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Fitur lain di Microsoft Copilot yang memberi pengguna kendali atas aplikasi adalah kemampuan untuk memilih ikut serta atau tidak ikut serta dalam penggunaan data oleh AI. Untuk aplikasi sekolah, siswa mungkin ingin menggunakan catatan mereka serta sumber belajar dari guru sebagai bahan untuk mengulang pelajaran.

![hasil pencarian Bing dengan opsi untuk mengubah prompt dan keluaran](../../../translated_images/id/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Saat merancang aplikasi AI, kesengajaan sangat penting untuk memastikan pengguna tidak terlalu memercayai AI dan menetapkan harapan yang tidak realistis terhadap kemampuannya. Salah satu caranya adalah dengan menciptakan jeda antara prompt dan hasil. Ingatkan pengguna bahwa ini adalah AI, bukan sesama manusia

## Merancang Aplikasi AI untuk Kolaborasi dan Umpan Balik

Seperti yang telah disebutkan sebelumnya, AI generatif memungkinkan kolaborasi antara pengguna dan AI. Sebagian besar interaksi terjadi saat pengguna memasukkan prompt dan AI menghasilkan keluaran. Bagaimana jika keluarannya salah? Bagaimana aplikasi menangani kesalahan jika terjadi? Apakah AI menyalahkan pengguna atau meluangkan waktu untuk menjelaskan kesalahannya?

Aplikasi AI harus dirancang agar dapat menerima dan memberikan umpan balik. Hal ini tidak hanya membantu meningkatkan sistem AI, tetapi juga membangun kepercayaan pengguna. Desainnya harus menyertakan mekanisme umpan balik, misalnya tombol jempol ke atas atau ke bawah pada keluaran.

Cara lain untuk menanganinya adalah dengan mengomunikasikan kemampuan dan keterbatasan sistem secara jelas. Jika pengguna meminta sesuatu di luar kemampuan AI, aplikasi juga harus menyediakan cara untuk menangani hal tersebut, seperti yang ditunjukkan di bawah ini.

![Memberikan umpan balik dan menangani kesalahan](../../../translated_images/id/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Kesalahan sistem umum terjadi pada aplikasi. Pengguna mungkin memerlukan bantuan terkait informasi di luar cakupan AI, atau aplikasi mungkin membatasi jumlah pertanyaan tentang/mata pelajaran yang dapat digunakan pengguna untuk membuat ringkasan. Misalnya, aplikasi AI yang dilatih dengan data untuk mata pelajaran terbatas, seperti Sejarah dan Matematika, mungkin tidak dapat menangani pertanyaan tentang Geografi. Untuk mengatasinya, sistem AI dapat memberikan respons seperti: "Maaf, produk kami dilatih dengan data dari mata pelajaran berikut: .... Saya tidak dapat menjawab pertanyaan yang Anda ajukan."

Aplikasi AI tidak sempurna, jadi pasti akan melakukan kesalahan. Saat merancang aplikasi, pastikan tersedia ruang bagi pengguna untuk memberikan umpan balik dan mekanisme penanganan kesalahan yang sederhana serta mudah dijelaskan.

## Tugas

Pilih aplikasi AI apa pun yang telah Anda buat sejauh ini, lalu pertimbangkan untuk menerapkan langkah-langkah berikut di aplikasi Anda:

- **Menyenangkan:** Pikirkan cara membuat aplikasi Anda lebih menyenangkan. Apakah Anda menambahkan penjelasan di setiap bagian? Apakah Anda mendorong pengguna untuk menjelajah? Bagaimana Anda merumuskan pesan kesalahan?

- **Kegunaan:** Membangun aplikasi web. Pastikan aplikasi Anda dapat dinavigasi dengan mouse maupun keyboard.

- **Kepercayaan dan transparansi:** Jangan sepenuhnya memercayai AI dan keluarannya; pertimbangkan cara melibatkan manusia dalam proses untuk memverifikasi keluaran. Pertimbangkan juga dan terapkan cara lain untuk membangun kepercayaan dan transparansi.

- **Kendali:** Beri pengguna kendali atas data yang mereka berikan kepada aplikasi. Terapkan cara agar pengguna dapat memilih ikut serta atau tidak ikut serta dalam pengumpulan data di aplikasi AI.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Lanjutkan Pembelajaran Anda!

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Lanjutkan ke Pelajaran 13, tempat kita akan membahas cara [mengamankan aplikasi AI](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->