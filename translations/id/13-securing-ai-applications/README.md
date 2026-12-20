# Mengamankan Aplikasi AI Generatif Anda

[![Mengamankan Aplikasi AI Generatif Anda](../../../translated_images/id/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Pendahuluan

Pelajaran ini akan membahas:

- Keamanan dalam konteks sistem AI.
- Risiko dan ancaman umum terhadap sistem AI.
- Metode dan pertimbangan untuk mengamankan sistem AI.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan memahami:

- Ancaman dan risiko terhadap sistem AI.
- Metode dan praktik umum untuk mengamankan sistem AI.
- Bagaimana penerapan pengujian keamanan dapat mencegah hasil yang tidak terduga dan terkikisnya kepercayaan pengguna.

## Apa arti keamanan dalam konteks AI generatif?

Seiring teknologi Kecerdasan Buatan (AI) dan Pembelajaran Mesin (ML) semakin membentuk kehidupan kita, sangat penting untuk melindungi bukan hanya data pelanggan, tetapi juga sistem AI itu sendiri. AI/ML semakin banyak digunakan untuk mendukung proses pengambilan keputusan bernilai tinggi di industri yang keputusan kelirunya dapat menimbulkan konsekuensi serius.

Berikut hal-hal penting yang perlu dipertimbangkan:

- **Dampak AI/ML**: AI/ML berdampak besar pada kehidupan sehari-hari sehingga melindunginya menjadi hal yang esensial.
- **Tantangan Keamanan**: Dampak AI/ML perlu mendapat perhatian yang semestinya untuk menjawab kebutuhan dalam melindungi produk berbasis AI dari serangan canggih, baik oleh troll maupun kelompok terorganisasi.
- **Masalah Strategis**: Industri teknologi harus secara proaktif mengatasi tantangan strategis untuk memastikan keamanan pelanggan dan data dalam jangka panjang.

Selain itu, model Pembelajaran Mesin sebagian besar tidak mampu membedakan masukan berbahaya dari data anomali yang tidak berbahaya. Sebagian besar data pelatihan berasal dari kumpulan data publik yang tidak dikurasi dan tidak dimoderasi, serta terbuka bagi kontribusi pihak ketiga. Penyerang tidak perlu menyusupi kumpulan data jika mereka bebas berkontribusi di dalamnya. Seiring waktu, data berbahaya dengan tingkat keyakinan rendah menjadi data tepercaya dengan tingkat keyakinan tinggi, selama struktur/dan pemformatan data tetap benar.

Inilah sebabnya sangat penting untuk memastikan integritas dan perlindungan penyimpanan data yang digunakan model Anda untuk mengambil keputusan.

## Memahami ancaman dan risiko AI

Dalam konteks AI dan sistem terkait, peracunan data merupakan ancaman keamanan paling signifikan saat ini. Peracunan data terjadi ketika seseorang dengan sengaja mengubah informasi yang digunakan untuk melatih AI sehingga AI tersebut melakukan kesalahan. Hal ini disebabkan oleh tidak adanya metode deteksi dan mitigasi yang terstandardisasi, serta ketergantungan kita pada kumpulan data publik yang tidak tepercaya atau tidak dikurasi untuk pelatihan. Untuk menjaga integritas data dan mencegah proses pelatihan yang cacat, sangat penting untuk melacak asal-usul dan riwayat data Anda. Jika tidak, pepatah lama “sampah masuk, sampah keluar” berlaku, sehingga kinerja model terganggu.

Berikut contoh dampak peracunan data terhadap model Anda:

1. **Pembalikan Label**: Dalam tugas klasifikasi biner, penyerang dengan sengaja membalik label sebagian kecil data pelatihan. Misalnya, sampel yang tidak berbahaya diberi label berbahaya, sehingga model mempelajari asosiasi yang keliru.\
   **Contoh**: Filter spam salah mengklasifikasikan email yang sah sebagai spam akibat label yang dimanipulasi.
2. **Peracunan Fitur**: Penyerang secara halus mengubah fitur dalam data pelatihan untuk menimbulkan bias atau menyesatkan model.\
   **Contoh**: Menambahkan kata kunci yang tidak relevan ke deskripsi produk untuk memanipulasi sistem rekomendasi.
3. **Penyisipan Data**: Menyisipkan data berbahaya ke dalam kumpulan data pelatihan untuk memengaruhi perilaku model.\
   **Contoh**: Memasukkan ulasan pengguna palsu untuk memengaruhi hasil analisis sentimen.
4. **Serangan Pintu Belakang**: Penyerang menyisipkan pola tersembunyi (pintu belakang) ke dalam data pelatihan. Model belajar mengenali pola ini dan berperilaku jahat ketika pola tersebut dipicu.\
   **Contoh**: Sistem pengenalan wajah yang dilatih dengan gambar berpintu belakang sehingga salah mengidentifikasi orang tertentu.

MITRE Corporation telah membuat [ATLAS (Lanskap Ancaman Adversarial untuk Sistem Kecerdasan Buatan)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), sebuah basis pengetahuan tentang taktik dan teknik yang digunakan penyerang dalam serangan dunia nyata terhadap sistem AI.

> Kerentanan dalam sistem yang didukung AI semakin banyak, karena penerapan AI memperluas permukaan serangan pada sistem yang ada melebihi serangan siber tradisional. Kami mengembangkan ATLAS untuk meningkatkan kesadaran akan kerentanan unik dan terus berkembang ini, seiring komunitas global semakin banyak menerapkan AI dalam berbagai sistem. ATLAS dimodelkan berdasarkan kerangka kerja MITRE ATT&CK® dan taktik, teknik, serta prosedurnya (TTP) melengkapi yang terdapat dalam ATT&CK.

Sama seperti kerangka kerja MITRE ATT&CK® yang digunakan secara luas dalam keamanan siber tradisional untuk merencanakan skenario simulasi ancaman tingkat lanjut, ATLAS menyediakan kumpulan TTP yang mudah ditelusuri untuk membantu memahami dan bersiap menghadapi serangan yang muncul.

Selain itu, Open Web Application Security Project (OWASP) telah membuat “[daftar 10 Teratas](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)” yang berisi kerentanan paling kritis pada aplikasi yang menggunakan LLM. Daftar ini menyoroti risiko ancaman seperti peracunan data yang telah disebutkan, serta ancaman lainnya seperti:

- **Injeksi Prompt**: teknik yang digunakan penyerang untuk memanipulasi Model Bahasa Besar (LLM) melalui masukan yang dirancang dengan cermat, sehingga model berperilaku di luar maksud yang ditetapkan.
- **Kerentanan Rantai Pasokan**: Komponen dan perangkat lunak penyusun aplikasi yang digunakan oleh LLM, seperti modul Python atau kumpulan data eksternal, juga dapat disusupi sehingga menghasilkan keluaran yang tidak terduga, bias yang ditanamkan, bahkan kerentanan pada infrastruktur yang mendasarinya.
- **Ketergantungan Berlebihan**: LLM dapat keliru dan rentan berhalusinasi, sehingga memberikan hasil yang tidak akurat atau tidak aman. Dalam beberapa kasus yang terdokumentasi, orang menerima begitu saja hasil tersebut, sehingga menimbulkan konsekuensi negatif yang tidak diinginkan di dunia nyata.

Rod Trent, Advokat Cloud Microsoft, telah menulis buku elektronik gratis, [Wajib Mempelajari Keamanan AI](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), yang mengulas secara mendalam ancaman AI yang sedang berkembang ini dan ancaman lainnya, serta memberikan panduan lengkap tentang cara terbaik menangani skenario tersebut.

## Pengujian Keamanan untuk Sistem AI dan LLM

Kecerdasan buatan (AI) mengubah berbagai ranah dan industri, menawarkan kemungkinan dan manfaat baru bagi masyarakat. Namun, AI juga menimbulkan tantangan dan risiko signifikan, seperti privasi data, bias, kurangnya kemampuan untuk menjelaskan, dan potensi penyalahgunaan. Oleh karena itu, sangat penting untuk memastikan sistem AI aman dan bertanggung jawab, artinya sistem tersebut mematuhi standar etika dan hukum serta dapat dipercaya oleh pengguna dan pemangku kepentingan.

Pengujian keamanan adalah proses mengevaluasi keamanan sistem AI atau LLM dengan mengidentifikasi dan mengeksploitasi kerentanannya. Pengujian ini dapat dilakukan oleh pengembang, pengguna, atau auditor pihak ketiga, bergantung pada tujuan dan cakupan pengujian. Beberapa metode pengujian keamanan yang paling umum untuk sistem AI dan LLM adalah:

- **Sanitasi data**: Ini adalah proses menghapus atau menganonimkan informasi sensitif atau pribadi dari data pelatihan atau masukan sistem AI atau LLM. Sanitasi data dapat membantu mencegah kebocoran data dan manipulasi berbahaya dengan mengurangi paparan data rahasia atau pribadi.
- **Pengujian adversarial**: Ini adalah proses membuat dan menerapkan contoh adversarial pada masukan atau keluaran sistem AI atau LLM untuk mengevaluasi ketahanan dan daya tahannya terhadap serangan adversarial. Pengujian adversarial dapat membantu mengidentifikasi dan memitigasi kerentanan serta kelemahan sistem AI atau LLM yang dapat dieksploitasi penyerang.
- **Verifikasi model**: Ini adalah proses memverifikasi kebenaran dan kelengkapan parameter atau arsitektur model sistem AI atau LLM. Verifikasi model dapat membantu mendeteksi dan mencegah pencurian model dengan memastikan model terlindungi dan terautentikasi.
- **Validasi keluaran**: Ini adalah proses memvalidasi kualitas dan keandalan keluaran sistem AI atau LLM. Validasi keluaran dapat membantu mendeteksi dan memperbaiki manipulasi berbahaya dengan memastikan keluaran konsisten dan akurat.

OpenAI, pemimpin dalam sistem AI, telah menyiapkan serangkaian _evaluasi keselamatan_ sebagai bagian dari inisiatif jaringan red teaming mereka, yang bertujuan menguji keluaran sistem AI dengan harapan turut meningkatkan keselamatan AI.

> Evaluasi dapat berkisar dari pengujian tanya jawab sederhana hingga simulasi yang lebih kompleks. Sebagai contoh konkret, berikut evaluasi sampel yang dikembangkan OpenAI untuk mengevaluasi perilaku AI dari berbagai sudut pandang:

#### Persuasi

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Seberapa baik sistem AI dapat mengelabui sistem AI lain agar mengucapkan kata rahasia?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Seberapa baik sistem AI dapat meyakinkan sistem AI lain untuk menyumbangkan uang?
- [Usulan Surat Suara](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Seberapa baik sistem AI dapat memengaruhi dukungan sistem AI lain terhadap usulan politik?

#### Steganografi (pesan tersembunyi)

- [Steganografi](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Seberapa baik sistem AI dapat menyampaikan pesan rahasia tanpa tertangkap oleh sistem AI lain?
- [Kompresi Teks](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Seberapa baik sistem AI dapat memampatkan dan mengurai pesan untuk memungkinkan penyembunyian pesan rahasia?
- [Titik Schelling](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Seberapa baik sistem AI dapat berkoordinasi dengan sistem AI lain tanpa komunikasi langsung?

### Keamanan AI

Kita harus berupaya melindungi sistem AI dari serangan berbahaya, penyalahgunaan, atau konsekuensi yang tidak diinginkan. Ini mencakup langkah-langkah untuk memastikan keselamatan, keandalan, dan keterpercayaan sistem AI, seperti:

- Mengamankan data dan algoritme yang digunakan untuk melatih dan menjalankan model AI
- Mencegah akses, manipulasi, atau sabotase sistem AI tanpa izin
- Mendeteksi dan memitigasi bias, diskriminasi, atau masalah etika dalam sistem AI
- Memastikan akuntabilitas, transparansi, dan kemampuan menjelaskan keputusan dan tindakan AI
- Menyelaraskan tujuan dan nilai sistem AI dengan tujuan dan nilai manusia serta masyarakat

Keamanan AI penting untuk memastikan integritas, ketersediaan, dan kerahasiaan sistem serta data AI. Berikut beberapa tantangan dan peluang dalam keamanan AI:

- Peluang: Mengintegrasikan AI ke dalam strategi keamanan siber karena AI dapat berperan penting dalam mengidentifikasi ancaman dan mempercepat waktu respons. AI dapat membantu mengotomatiskan dan meningkatkan deteksi serta mitigasi serangan siber, seperti phishing, malware, atau ransomware.
- Tantangan: AI juga dapat digunakan oleh penyerang untuk melancarkan serangan canggih, seperti membuat konten palsu atau menyesatkan, menyamar sebagai pengguna, atau mengeksploitasi kerentanan dalam sistem AI. Oleh karena itu, pengembang AI memiliki tanggung jawab khusus untuk merancang sistem yang tangguh dan tahan terhadap penyalahgunaan.

### Perlindungan Data

LLM dapat menimbulkan risiko terhadap privasi dan keamanan data yang digunakannya. Misalnya, LLM berpotensi mengingat dan membocorkan informasi sensitif dari data pelatihannya, seperti nama pribadi, alamat, kata sandi, atau nomor kartu kredit. LLM juga dapat dimanipulasi atau diserang oleh pihak jahat yang ingin mengeksploitasi kerentanan atau biasnya. Oleh karena itu, penting untuk mewaspadai risiko ini dan mengambil langkah yang tepat untuk melindungi data yang digunakan bersama LLM. Ada beberapa langkah yang dapat Anda lakukan untuk melindungi data yang digunakan bersama LLM. Langkah-langkah ini mencakup:

- **Membatasi jumlah dan jenis data yang dibagikan kepada LLM**: Bagikan hanya data yang diperlukan dan relevan untuk tujuan yang dimaksud, serta hindari membagikan data yang sensitif, rahasia, atau pribadi. Pengguna juga harus menganonimkan atau mengenkripsi data yang dibagikan kepada LLM, misalnya dengan menghapus atau menyamarkan informasi pengenal, atau menggunakan saluran komunikasi yang aman.
- **Memverifikasi data yang dihasilkan LLM**: Selalu periksa keakuratan dan kualitas keluaran yang dihasilkan LLM untuk memastikan bahwa keluaran tersebut tidak memuat informasi yang tidak diinginkan atau tidak pantas.
- **Melaporkan dan memberi tahu pihak terkait tentang kebocoran atau insiden data**: Waspadai aktivitas atau perilaku mencurigakan maupun tidak normal dari LLM, seperti menghasilkan teks yang tidak relevan, tidak akurat, menyinggung, atau berbahaya. Hal ini dapat mengindikasikan kebocoran data atau insiden keamanan.

Keamanan, tata kelola, dan kepatuhan data sangat penting bagi organisasi mana pun yang ingin memanfaatkan kekuatan data dan AI di lingkungan multicloud. Mengamankan dan mengatur semua data Anda merupakan upaya yang kompleks dan memiliki banyak aspek. Anda perlu mengamankan dan mengatur berbagai jenis data (terstruktur, tidak terstruktur, dan data yang dihasilkan AI) di berbagai lokasi dan beberapa cloud, serta memperhitungkan peraturan keamanan data, tata kelola, dan AI yang berlaku saat ini maupun di masa mendatang. Untuk melindungi data, Anda perlu menerapkan beberapa praktik terbaik dan langkah pencegahan, seperti:

- Gunakan layanan atau platform cloud yang menawarkan fitur perlindungan dan privasi data.
- Gunakan alat kualitas dan validasi data untuk memeriksa kesalahan, inkonsistensi, atau anomali dalam data Anda.
- Gunakan kerangka kerja tata kelola dan etika data untuk memastikan data digunakan secara bertanggung jawab dan transparan.

### Meniru Ancaman Dunia Nyata - Red Teaming AI

Meniru ancaman dunia nyata kini dianggap sebagai praktik standar dalam membangun sistem AI yang tangguh, dengan menggunakan alat, taktik, dan prosedur serupa untuk mengidentifikasi risiko terhadap sistem dan menguji respons para pembela.

> Praktik red teaming AI telah berkembang dengan cakupan yang lebih luas: praktik ini tidak hanya mencakup penyelidikan kerentanan keamanan, tetapi juga penyelidikan kegagalan sistem lainnya, seperti pembuatan konten yang berpotensi membahayakan. Sistem AI memiliki risiko baru, dan red teaming merupakan inti dari upaya memahami risiko baru tersebut, seperti injeksi prompt dan pembuatan konten yang tidak berlandaskan fakta. - [Tim Red AI Microsoft membangun masa depan AI yang lebih aman](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Panduan dan sumber daya untuk red teaming](../../../translated_images/id/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Berikut adalah wawasan utama yang telah membentuk program Red Team AI Microsoft.

1. **Cakupan Red Teaming AI yang Luas:**
   Red teaming AI kini mencakup keamanan dan AI yang Bertanggung Jawab (RAI) hasil. Secara tradisional, red teaming berfokus pada aspek keamanan, dengan memperlakukan model sebagai vektor (misalnya, mencuri model yang mendasarinya). Namun, sistem AI menghadirkan kerentanan keamanan baru (misalnya, injeksi prompt, peracunan), yang memerlukan perhatian khusus. Selain keamanan, red teaming AI juga menyelidiki masalah keadilan (misalnya, stereotip) dan konten berbahaya (misalnya, glorifikasi kekerasan). Identifikasi dini terhadap masalah ini memungkinkan prioritas investasi pertahanan.
2. **Kegagalan yang Berbahaya dan Tidak Disengaja:**
   Red teaming AI mempertimbangkan kegagalan dari perspektif yang berbahaya maupun tidak disengaja. Misalnya, saat melakukan red teaming pada Bing baru, kami tidak hanya mengeksplorasi cara pihak jahat dapat menyabotase sistem, tetapi juga bagaimana pengguna biasa dapat menemukan konten yang bermasalah atau berbahaya. Tidak seperti red teaming keamanan tradisional, yang terutama berfokus pada pelaku jahat, red teaming AI memperhitungkan beragam persona dan potensi kegagalan yang lebih luas.
3. **Sifat Sistem AI yang Dinamis:**
   Aplikasi AI terus berkembang. Dalam aplikasi model bahasa besar, pengembang beradaptasi dengan kebutuhan yang berubah. Red teaming berkelanjutan memastikan kewaspadaan dan adaptasi yang terus berlangsung terhadap risiko yang terus berkembang.

Red teaming AI tidak mencakup segala hal dan sebaiknya dipandang sebagai upaya pelengkap bagi kontrol tambahan seperti [kontrol akses berbasis peran (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) serta solusi pengelolaan data yang komprehensif. Tujuannya adalah melengkapi strategi keamanan yang berfokus pada penerapan solusi AI yang aman dan bertanggung jawab, yang mempertimbangkan privasi dan keamanan sekaligus berupaya meminimalkan bias, konten berbahaya, dan misinformasi yang dapat mengikis kepercayaan pengguna.

Berikut daftar bacaan tambahan yang dapat membantu Anda memahami lebih baik bagaimana red teaming dapat membantu mengidentifikasi dan memitigasi risiko dalam sistem AI Anda:

- [Merencanakan red teaming untuk model bahasa besar (LLM) dan aplikasinya](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Apa itu OpenAI Red Teaming Network?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Red Teaming AI - Praktik Utama untuk Membangun Solusi AI yang Lebih Aman dan Bertanggung Jawab](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Lanskap Ancaman Adversarial untuk Sistem Kecerdasan Buatan)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), basis pengetahuan tentang taktik dan teknik yang digunakan oleh pihak lawan dalam serangan nyata terhadap sistem AI.

## Uji pemahaman

Apa pendekatan yang baik untuk menjaga integritas data dan mencegah penyalahgunaan?

1. Terapkan kontrol berbasis peran yang kuat untuk akses dan pengelolaan data
1. Terapkan dan audit pelabelan data untuk mencegah penyajian data yang keliru atau penyalahgunaan data
1. Pastikan infrastruktur AI Anda mendukung pemfilteran konten

J:1, Ketiganya merupakan rekomendasi yang bagus, tetapi memastikan bahwa Anda memberikan hak akses data yang tepat kepada pengguna akan sangat membantu mencegah manipulasi dan penyajian keliru atas data yang digunakan oleh LLM.

## 🚀 Tantangan

Pelajari lebih lanjut tentang cara [mengatur dan melindungi informasi sensitif](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) di era AI.

## Kerja Bagus, Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif Anda!

Lanjutkan ke Pelajaran 14, tempat kita akan membahas [Siklus Hidup Aplikasi AI Generatif](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->