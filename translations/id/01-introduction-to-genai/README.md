# Pengantar AI Generatif dan Model Bahasa Besar

[![Pengantar AI Generatif dan Model Bahasa Besar](../../../translated_images/id/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Klik gambar di atas untuk menonton video pelajaran ini)_

AI generatif adalah kecerdasan buatan yang mampu menghasilkan teks, gambar, dan jenis konten lainnya. Hal yang menjadikannya teknologi luar biasa adalah kemampuannya mendemokratisasi AI: siapa pun dapat menggunakannya hanya dengan prompt teks, yaitu kalimat yang ditulis dalam bahasa alami. Anda tidak perlu mempelajari bahasa seperti Java atau SQL untuk melakukan sesuatu yang bermanfaat; Anda hanya perlu menggunakan bahasa Anda, menyatakan keinginan, lalu model AI akan memberikan saran. Penerapan dan dampaknya sangat besar: Anda dapat menulis atau memahami laporan, membuat aplikasi, dan banyak lagi, semuanya dalam hitungan detik.

Dalam kurikulum ini, kita akan mempelajari cara startup kita memanfaatkan AI generatif untuk membuka berbagai peluang baru di dunia pendidikan, serta cara kita mengatasi tantangan yang tak terhindarkan terkait implikasi sosial penerapannya dan keterbatasan teknologinya.

## Pendahuluan

Pelajaran ini akan membahas:

- Pengantar skenario bisnis: ide dan misi startup kita.
- AI generatif dan bagaimana kita sampai pada lanskap teknologi saat ini.
- Cara kerja internal model bahasa besar.
- Kemampuan utama dan kasus penggunaan praktis Model Bahasa Besar.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan memahami:

- Apa itu AI generatif dan bagaimana Model Bahasa Besar bekerja.
- Cara memanfaatkan model bahasa besar untuk berbagai kasus penggunaan, dengan fokus pada skenario pendidikan.

## Skenario: startup pendidikan kita

Kecerdasan Buatan Generatif (AI) merupakan puncak teknologi AI, yang mendorong batas-batas dari apa yang dahulu dianggap mustahil. Model AI generatif memiliki beberapa kemampuan dan penerapan, tetapi dalam kurikulum ini kita akan mempelajari bagaimana teknologi ini merevolusi pendidikan melalui sebuah startup fiktif. Kita akan menyebut startup ini sebagai _startup kita_. Startup kita bergerak di bidang pendidikan dengan pernyataan misi yang ambisius:

> _meningkatkan aksesibilitas pembelajaran dalam skala global, memastikan akses yang setara terhadap pendidikan, dan menyediakan pengalaman belajar yang dipersonalisasi bagi setiap pelajar sesuai kebutuhan mereka_.

Tim startup kita menyadari bahwa kita tidak akan mampu mencapai tujuan ini tanpa memanfaatkan salah satu alat paling ampuh di zaman modern – Model Bahasa Besar (LLM).

AI generatif diperkirakan akan merevolusi cara kita belajar dan mengajar saat ini. Siswa akan memiliki guru virtual yang siap membantu 24 jam sehari, menyediakan banyak informasi dan contoh, sementara guru dapat memanfaatkan alat inovatif untuk menilai siswa dan memberikan umpan balik.

![Lima siswa muda sedang melihat monitor - gambar oleh DALLE2](../../../translated_images/id/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Sebagai awal, mari kita definisikan beberapa konsep dan istilah dasar yang akan digunakan di sepanjang kurikulum ini.

## Bagaimana kita sampai pada AI Generatif?

Terlepas dari _kehebohan_ luar biasa yang belakangan muncul akibat pengumuman model AI generatif, teknologi ini telah dikembangkan selama puluhan tahun, dengan upaya penelitian pertama yang dimulai pada tahun 60-an. Kini AI telah mencapai kemampuan kognitif manusia, seperti percakapan, sebagaimana ditunjukkan misalnya oleh [OpenAI ChatGPT](https://openai.com/chatgpt) atau [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), yang juga menggunakan model GPT untuk pengalaman pencarian web percakapannya.

Jika kita mundur sedikit, prototipe AI paling awal berupa chatbot yang beroperasi dengan teks, dengan mengandalkan basis pengetahuan yang dihimpun dari sekelompok pakar dan disimpan di komputer. Jawaban dalam basis pengetahuan dipicu oleh kata kunci yang muncul dalam teks masukan.
Namun, tak lama kemudian, jelas terlihat bahwa pendekatan seperti itu dengan chatbot berbasis teks tidak dapat ditingkatkan skalanya dengan baik.

### Pendekatan statistik terhadap AI: Pembelajaran Mesin

Titik balik terjadi pada tahun 90-an, dengan penerapan pendekatan statistik untuk analisis teks. Hal ini mendorong pengembangan algoritme baru – yang dikenal sebagai pembelajaran mesin – yang mampu mempelajari pola dari data tanpa diprogram secara eksplisit. Pendekatan ini memungkinkan mesin menyimulasikan pemahaman bahasa manusia: model statistik dilatih menggunakan pasangan teks dan label, sehingga model dapat mengklasifikasikan teks masukan yang belum dikenal dengan label yang telah ditentukan sebelumnya dan mewakili maksud pesan tersebut.

### Jaringan saraf dan asisten virtual modern

Dalam beberapa tahun terakhir, perkembangan teknologi perangkat keras yang mampu menangani lebih banyak data dan komputasi yang lebih kompleks mendorong penelitian di bidang AI, sehingga menghasilkan algoritme pembelajaran mesin canggih yang dikenal sebagai jaringan saraf atau algoritme pembelajaran mendalam.

Jaringan saraf (dan khususnya Jaringan Saraf Berulang – RNN) secara signifikan meningkatkan pemrosesan bahasa alami, sehingga makna teks dapat direpresentasikan dengan lebih baik dengan mempertimbangkan konteks sebuah kata dalam kalimat.

Teknologi inilah yang mendukung asisten virtual yang lahir pada dekade pertama abad baru. Asisten ini sangat mahir menafsirkan bahasa manusia, mengenali kebutuhan, dan melakukan tindakan untuk memenuhinya – misalnya, menjawab dengan skrip yang telah ditentukan atau menggunakan layanan pihak ketiga.

### AI Generatif masa kini

Begitulah perjalanan kita hingga AI Generatif saat ini, yang dapat dianggap sebagai bagian dari pembelajaran mendalam.

![AI, ML, DL, dan AI Generatif](../../../translated_images/id/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Setelah penelitian selama puluhan tahun di bidang AI, arsitektur model baru – yang disebut _Transformer_ – berhasil mengatasi keterbatasan RNN, dengan kemampuan menerima urutan teks yang jauh lebih panjang sebagai masukan. Transformer didasarkan pada mekanisme atensi, yang memungkinkan model memberikan bobot berbeda pada masukan yang diterimanya, ‘memberikan lebih banyak perhatian’ pada bagian yang memuat informasi paling relevan, terlepas dari urutannya dalam rangkaian teks.

Sebagian besar model AI generatif terbaru – yang juga dikenal sebagai Model Bahasa Besar (LLM), karena bekerja dengan masukan dan keluaran tekstual – memang didasarkan pada arsitektur ini. Hal yang menarik dari model-model ini – yang dilatih dengan sejumlah besar data tanpa label dari beragam sumber seperti buku, artikel, dan situs web – adalah kemampuannya untuk disesuaikan dengan beragam tugas dan menghasilkan teks yang benar secara tata bahasa dengan kesan kreatif. Jadi, model-model ini bukan hanya meningkatkan kemampuan mesin untuk ‘memahami’ teks masukan secara luar biasa, tetapi juga memungkinkannya menghasilkan respons orisinal dalam bahasa manusia.

## Bagaimana cara kerja model bahasa besar?

Pada bab berikutnya, kita akan menjelajahi berbagai jenis model AI Generatif. Namun, untuk saat ini, mari kita lihat cara kerja model bahasa besar, dengan fokus pada GPT OpenAI (Generative Pre-trained Transformer) .

- **Tokenizer, mengubah teks menjadi angka**: Model Bahasa Besar menerima teks sebagai masukan dan menghasilkan teks sebagai keluaran. Namun, karena merupakan model statistik, model ini bekerja jauh lebih baik dengan angka daripada rangkaian teks. Itulah sebabnya setiap masukan ke model diproses oleh tokenizer sebelum digunakan oleh model inti. Token adalah potongan teks – yang terdiri atas jumlah karakter yang bervariasi, sehingga tugas utama tokenizer adalah membagi masukan menjadi larik token. Kemudian, setiap token dipetakan ke indeks token, yaitu representasi bilangan bulat dari potongan teks aslinya.

![Contoh tokenisasi](../../../translated_images/id/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Memprediksi token keluaran**: Dengan n token sebagai masukan (dengan nilai maksimum n yang berbeda-beda pada setiap model), model dapat memprediksi satu token sebagai keluaran. Token ini kemudian ditambahkan ke masukan untuk iterasi berikutnya, dalam pola jendela yang terus meluas, sehingga pengguna mendapatkan pengalaman yang lebih baik dengan satu (atau beberapa) kalimat sebagai jawaban. Hal ini menjelaskan mengapa, jika Anda pernah mencoba ChatGPT, Anda mungkin menyadari bahwa terkadang ChatGPT tampak berhenti di tengah kalimat.

- **Proses pemilihan, distribusi probabilitas**: Token keluaran dipilih oleh model berdasarkan probabilitas kemunculannya setelah rangkaian teks saat ini. Ini karena model memprediksi distribusi probabilitas atas semua kemungkinan ‘token berikutnya’, yang dihitung berdasarkan pelatihannya. Namun, token dengan probabilitas tertinggi tidak selalu dipilih dari distribusi yang dihasilkan. Pilihan ini diberi tingkat keacakan tertentu sehingga model bertindak secara nondeterministik – kita tidak mendapatkan keluaran yang persis sama untuk masukan yang sama. Tingkat keacakan ini ditambahkan untuk menyimulasikan proses berpikir kreatif dan dapat diatur menggunakan parameter model yang disebut temperature.

## Bagaimana startup kita dapat memanfaatkan Model Bahasa Besar?

Kini setelah kita lebih memahami cara kerja internal model bahasa besar, mari kita lihat beberapa contoh praktis tugas umum yang dapat dilakukannya dengan cukup baik, dengan mempertimbangkan skenario bisnis kita.
Kita telah menyebutkan bahwa kemampuan utama Model Bahasa Besar adalah _menghasilkan teks dari awal berdasarkan masukan tekstual yang ditulis dalam bahasa alami_.

Namun, seperti apa masukan dan keluaran tekstual itu?
Masukan model bahasa besar disebut prompt, sedangkan keluarannya disebut completion, istilah yang merujuk pada mekanisme model untuk menghasilkan token berikutnya guna melengkapi masukan saat ini. Kita akan membahas secara mendalam apa itu prompt dan bagaimana merancangnya agar kita dapat memaksimalkan model. Namun untuk saat ini, cukup kita katakan bahwa prompt dapat mencakup:

- Sebuah **instruksi** yang menentukan jenis keluaran yang kita harapkan dari model. Instruksi ini terkadang dapat memuat beberapa contoh atau data tambahan.

  1. Merangkum artikel, buku, ulasan produk, dan lainnya, serta mengekstrak wawasan dari data tidak terstruktur.
    
    ![Contoh peringkasan](../../../translated_images/id/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Mengembangkan ide kreatif dan merancang artikel, esai, tugas, dan lainnya.
      
     ![Contoh penulisan kreatif](../../../translated_images/id/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- Sebuah **pertanyaan**, yang diajukan dalam bentuk percakapan dengan agen.
  
  ![Contoh percakapan](../../../translated_images/id/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Sebuah potongan **teks untuk dilengkapi**, yang secara tersirat merupakan permintaan bantuan penulisan.
  
  ![Contoh pelengkapan teks](../../../translated_images/id/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Sebuah potongan **kode** beserta permintaan untuk menjelaskan dan mendokumentasikannya, atau komentar yang meminta pembuatan kode untuk menjalankan tugas tertentu.
  
  ![Contoh pemrograman](../../../translated_images/id/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Contoh-contoh di atas cukup sederhana dan tidak dimaksudkan sebagai demonstrasi menyeluruh atas kemampuan Model Bahasa Besar. Contoh tersebut bertujuan menunjukkan potensi penggunaan AI generatif, khususnya namun tidak terbatas pada konteks pendidikan.

Selain itu, keluaran model AI generatif tidak sempurna dan terkadang kreativitas model dapat merugikan, sehingga menghasilkan gabungan kata-kata yang dapat ditafsirkan pengguna manusia sebagai pemutarbalikan kenyataan, atau bahkan bersifat ofensif. AI generatif tidak cerdas – setidaknya menurut definisi kecerdasan yang lebih komprehensif, yang mencakup penalaran kritis dan kreatif atau kecerdasan emosional; AI generatif tidak deterministik dan tidak dapat dipercaya, karena hal-hal yang dibuat-buat seperti referensi, konten, dan pernyataan yang keliru dapat bercampur dengan informasi yang benar, lalu disajikan dengan cara yang meyakinkan dan penuh percaya diri. Dalam pelajaran-pelajaran berikutnya, kita akan membahas semua keterbatasan ini dan melihat cara menguranginya.

## Tugas

Tugas Anda adalah membaca lebih lanjut tentang [AI generatif](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) dan mencoba mengidentifikasi bidang yang saat ini belum menggunakan AI generatif, tetapi menurut Anda sebaiknya menggunakannya. Apa perbedaan dampaknya dibandingkan dengan cara "lama"? Dapatkah Anda melakukan sesuatu yang sebelumnya tidak bisa dilakukan, atau melakukannya dengan lebih cepat? Tulislah ringkasan 300 kata tentang seperti apa startup AI impian Anda, dan sertakan judul seperti "Masalah", "Cara saya akan menggunakan AI", "Dampak", serta, jika diinginkan, rencana bisnis.

Jika Anda menyelesaikan tugas ini, Anda bahkan mungkin siap mendaftar ke inkubator Microsoft, [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) kami menawarkan kredit untuk Azure, OpenAI, pendampingan, dan banyak lagi. Kunjungi situsnya!

## Uji pemahaman

Pernyataan mana tentang model bahasa besar yang benar?

1. Anda selalu mendapatkan respons yang persis sama.
1. Model melakukan segalanya dengan sempurna, sangat baik dalam menjumlahkan angka, menghasilkan kode yang berfungsi, dan sebagainya.
1. Responsnya dapat bervariasi meskipun menggunakan prompt yang sama. Model juga hebat dalam memberikan draf pertama untuk sesuatu, baik berupa teks maupun kode. Namun, Anda perlu menyempurnakan hasilnya.

A: 3, LLM bersifat nondeterministik sehingga responsnya bervariasi. Namun, Anda dapat mengendalikan variasinya melalui pengaturan temperature. Anda juga tidak boleh mengharapkan model melakukan segala sesuatu dengan sempurna. Model hadir untuk membantu Anda menangani pekerjaan berat, yang sering kali berarti Anda mendapatkan upaya pertama yang baik untuk sesuatu yang perlu terus disempurnakan.

## Kerja Bagus! Lanjutkan Perjalanan

Setelah menyelesaikan pelajaran ini, kunjungi [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Lanjutkan ke Pelajaran 2, tempat kita akan mempelajari cara [menjelajahi dan membandingkan berbagai jenis LLM](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->