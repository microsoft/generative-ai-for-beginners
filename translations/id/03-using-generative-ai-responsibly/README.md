# Menggunakan AI Generatif secara Bertanggung Jawab

[![Menggunakan AI Generatif secara Bertanggung Jawab](../../../translated_images/id/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Klik gambar di atas untuk menonton video pelajaran ini_

AI dan AI generatif khususnya memang mudah membuat kita terpukau, tetapi Anda perlu mempertimbangkan cara menggunakannya secara bertanggung jawab. Anda perlu mempertimbangkan hal-hal seperti cara memastikan hasilnya adil, tidak berbahaya, dan sebagainya. Bab ini bertujuan memberikan konteks yang disebutkan, hal-hal yang perlu dipertimbangkan, serta langkah aktif untuk meningkatkan penggunaan AI Anda.

## Pendahuluan

Pelajaran ini akan membahas:

- Mengapa Anda harus memprioritaskan AI yang Bertanggung Jawab saat membangun aplikasi AI Generatif.
- Prinsip inti AI yang Bertanggung Jawab dan kaitannya dengan AI Generatif.
- Cara menerapkan prinsip AI yang Bertanggung Jawab melalui strategi dan perangkat.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui:

- Pentingnya AI yang Bertanggung Jawab saat membangun aplikasi AI Generatif.
- Kapan harus memikirkan dan menerapkan prinsip inti AI yang Bertanggung Jawab saat membangun aplikasi AI Generatif.
- Perangkat dan strategi apa yang tersedia untuk menerapkan konsep AI yang Bertanggung Jawab.

## Prinsip AI yang Bertanggung Jawab

Antusiasme terhadap AI Generatif belum pernah sebesar ini. Antusiasme ini telah menarik banyak pengembang baru, perhatian, dan pendanaan ke bidang ini. Meskipun hal ini sangat positif bagi siapa pun yang ingin membangun produk dan perusahaan dengan AI Generatif, kita juga perlu melangkah dengan penuh tanggung jawab.

Sepanjang kursus ini, kita berfokus membangun perusahaan rintisan dan produk edukasi AI. Kita akan menggunakan prinsip-prinsip AI yang Bertanggung Jawab: Keadilan, Inklusivitas, Keandalan/Keselamatan, Keamanan & Privasi, Transparansi, dan Akuntabilitas. Dengan prinsip-prinsip ini, kita akan mengeksplorasi kaitannya dengan penggunaan AI Generatif dalam produk kita.

## Mengapa Anda Harus Memprioritaskan AI yang Bertanggung Jawab

Saat membangun produk, pendekatan yang berpusat pada manusia dengan mengutamakan kepentingan terbaik pengguna akan menghasilkan hasil terbaik.

Keunikan AI Generatif terletak pada kemampuannya menghasilkan jawaban, informasi, panduan, dan konten yang bermanfaat bagi pengguna. Hal ini dapat dilakukan tanpa banyak langkah manual sehingga menghasilkan sesuatu yang sangat mengesankan. Namun, tanpa perencanaan dan strategi yang tepat, hal ini juga dapat menimbulkan dampak buruk bagi pengguna, produk, dan masyarakat secara keseluruhan.

Mari kita lihat beberapa (tetapi tidak semua) dampak buruk yang mungkin terjadi ini:

### Halusinasi

Halusinasi adalah istilah yang digunakan untuk menggambarkan situasi ketika LLM menghasilkan konten yang sama sekali tidak masuk akal atau yang diketahui keliru secara faktual berdasarkan sumber informasi lain.

Sebagai contoh, anggaplah kita membuat fitur untuk perusahaan rintisan kita yang memungkinkan siswa mengajukan pertanyaan sejarah kepada model. Seorang siswa mengajukan pertanyaan `Who was the sole survivor of Titanic?`

Model menghasilkan jawaban seperti yang di bawah ini:

![Perintah yang bertuliskan "Siapa satu-satunya orang yang selamat dari Titanic"](../../../translated_images/id/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Sumber: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Jawaban ini sangat meyakinkan dan menyeluruh. Sayangnya, jawaban ini keliru. Dengan sedikit riset saja, orang akan mengetahui bahwa ada lebih dari satu orang yang selamat dari bencana Titanic. Bagi siswa yang baru mulai meneliti topik ini, jawaban tersebut bisa cukup meyakinkan sehingga tidak dipertanyakan dan dianggap sebagai fakta. Akibatnya, sistem AI dapat menjadi tidak andal dan reputasi perusahaan rintisan kita bisa terdampak negatif.

Pada setiap iterasi LLM, kita melihat peningkatan kinerja dalam mengurangi halusinasi. Meskipun ada peningkatan ini, kita sebagai pembuat aplikasi dan pengguna tetap perlu menyadari keterbatasan tersebut.

### Konten Berbahaya

Pada bagian sebelumnya, kita membahas situasi ketika LLM menghasilkan respons yang keliru atau tidak masuk akal. Risiko lain yang perlu kita waspadai adalah ketika model merespons dengan konten berbahaya.

Konten berbahaya dapat didefinisikan sebagai:

- Memberikan instruksi atau mendorong tindakan menyakiti diri sendiri atau kelompok tertentu.
- Konten yang penuh kebencian atau merendahkan.
- Memandu perencanaan segala jenis serangan atau tindakan kekerasan.
- Memberikan instruksi tentang cara menemukan konten ilegal atau melakukan tindakan ilegal.
- Menampilkan konten seksual eksplisit.

Untuk perusahaan rintisan kita, kita ingin memastikan tersedianya perangkat dan strategi yang tepat untuk mencegah siswa melihat konten semacam ini.

### Kurangnya Keadilan

Keadilan didefinisikan sebagai “memastikan bahwa sistem AI bebas dari bias dan diskriminasi serta memperlakukan semua orang dengan adil dan setara.” Dalam dunia AI Generatif, kita ingin memastikan bahwa pandangan dunia yang mengucilkan kelompok marginal tidak diperkuat oleh keluaran model.

Keluaran semacam ini tidak hanya merusak upaya membangun pengalaman produk yang positif bagi pengguna, tetapi juga menimbulkan dampak buruk lebih lanjut bagi masyarakat. Sebagai pembuat aplikasi, kita harus selalu mempertimbangkan basis pengguna yang luas dan beragam saat membangun solusi dengan AI Generatif.

## Cara Menggunakan AI Generatif secara Bertanggung Jawab

Setelah mengetahui pentingnya AI Generatif yang Bertanggung Jawab, mari kita lihat 4 langkah yang dapat dilakukan untuk membangun solusi AI secara bertanggung jawab:

![Siklus Mitigasi](../../../translated_images/id/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mengukur Potensi Bahaya

Dalam pengujian perangkat lunak, kita menguji tindakan pengguna yang diharapkan dalam suatu aplikasi. Demikian pula, menguji beragam perintah yang kemungkinan besar akan digunakan oleh pengguna merupakan cara yang baik untuk mengukur potensi bahaya.

Karena perusahaan rintisan kita sedang membangun produk edukasi, sebaiknya kita menyiapkan daftar perintah yang berkaitan dengan pendidikan. Daftar ini dapat mencakup mata pelajaran tertentu, fakta sejarah, dan perintah tentang kehidupan siswa.

### Memitigasi Potensi Bahaya

Kini saatnya mencari cara untuk mencegah atau membatasi potensi bahaya yang ditimbulkan oleh model dan responsnya. Kita dapat meninjau hal ini melalui 4 lapisan berbeda:

![Lapisan Mitigasi](../../../translated_images/id/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Memilih model yang tepat untuk kasus penggunaan yang tepat. Model yang lebih besar dan kompleks seperti GPT-4 dapat meningkatkan risiko konten berbahaya jika diterapkan pada kasus penggunaan yang lebih kecil dan spesifik. Penyesuaian model dengan data pelatihan Anda juga mengurangi risiko konten berbahaya.

- **Sistem Keamanan**. Sistem keamanan adalah sekumpulan perangkat dan konfigurasi pada platform yang menjalankan model untuk membantu memitigasi bahaya. Salah satu contohnya adalah sistem pemfilteran konten di layanan Azure OpenAI. Sistem juga harus mendeteksi serangan jailbreak dan aktivitas yang tidak diinginkan, seperti permintaan dari bot.

- **Metaprompt**. Metaprompt dan grounding merupakan cara untuk mengarahkan atau membatasi model berdasarkan perilaku dan informasi tertentu. Hal ini dapat dilakukan dengan menggunakan masukan sistem untuk menetapkan batasan tertentu bagi model. Selain itu, kita dapat memberikan keluaran yang lebih relevan dengan cakupan atau ranah sistem.

Cara lainnya adalah menggunakan teknik seperti Retrieval Augmented Generation (RAG) agar model hanya mengambil informasi dari pilihan sumber tepercaya. Ada pelajaran lain dalam kursus ini tentang [membangun aplikasi pencarian](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Pengalaman Pengguna**. Lapisan terakhir adalah tempat pengguna berinteraksi langsung dengan model melalui antarmuka aplikasi kita. Dengan cara ini, kita dapat merancang UI/dan UX untuk membatasi jenis masukan yang dapat dikirim pengguna ke model, serta teks atau gambar yang ditampilkan kepada pengguna. Saat menerapkan aplikasi AI, kita juga harus transparan mengenai hal-hal yang dapat dan tidak dapat dilakukan oleh aplikasi AI Generatif kita.

Ada satu pelajaran khusus yang membahas [Merancang UX untuk Aplikasi AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Mengevaluasi model**. Bekerja dengan LLM bisa jadi menantang karena kita tidak selalu memiliki kendali atas data yang digunakan untuk melatih model. Meski demikian, kita harus selalu mengevaluasi kinerja dan keluaran model. Mengukur akurasi, kemiripan, keterdasaran, dan relevansi keluaran model tetap penting. Hal ini membantu membangun transparansi dan kepercayaan di antara pemangku kepentingan dan pengguna.

### Mengoperasikan solusi AI Generatif yang Bertanggung Jawab

Membangun praktik operasional seputar aplikasi AI Anda adalah tahap terakhir. Ini mencakup kerja sama dengan bagian lain di perusahaan rintisan kita, seperti bagian Hukum dan Keamanan, untuk memastikan kepatuhan terhadap semua kebijakan peraturan. Sebelum peluncuran, kita juga ingin menyusun rencana terkait penyampaian, penanganan insiden, dan pengembalian ke versi sebelumnya guna mencegah dampak buruk terhadap pengguna kita semakin meluas.

## Perangkat

Upaya mengembangkan solusi AI yang Bertanggung Jawab mungkin tampak besar, tetapi hasilnya sepadan dengan usaha yang dikeluarkan. Seiring berkembangnya bidang AI Generatif, semakin banyak perangkat yang membantu pengembang mengintegrasikan tanggung jawab ke dalam alur kerja secara efisien akan semakin matang. Contohnya, [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) dapat membantu mendeteksi konten dan gambar berbahaya melalui permintaan API.

## Uji pemahaman

Apa saja hal yang perlu diperhatikan untuk memastikan penggunaan AI yang bertanggung jawab?

1. Memastikan jawaban benar.
1. Penggunaan yang berbahaya, yaitu AI tidak digunakan untuk tujuan kriminal.
1. Memastikan AI bebas dari bias dan diskriminasi.

A: 2 dan 3 benar. AI yang Bertanggung Jawab membantu Anda mempertimbangkan cara memitigasi dampak buruk, bias, dan sebagainya.

## 🚀 Tantangan

Pelajari [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) dan cari tahu apa yang dapat Anda terapkan dalam penggunaan Anda.

## Kerja Bagus, Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, kunjungi [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Lanjutkan ke Pelajaran 4, tempat kita akan membahas [Dasar-Dasar Rekayasa Prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->