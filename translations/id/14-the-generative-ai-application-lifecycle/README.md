[![Integrasi dengan pemanggilan fungsi](../../../translated_images/id/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Siklus Hidup Aplikasi AI Generatif

Satu pertanyaan penting bagi semua aplikasi AI adalah relevansi fitur AI. Karena AI berkembang pesat, Anda perlu memantau, mengevaluasi, dan terus menyempurnakan aplikasi agar tetap relevan, andal, dan tangguh. Di sinilah siklus hidup AI generatif berperan.

Siklus hidup AI generatif adalah kerangka kerja yang memandu Anda melalui tahapan pengembangan, penerapan, dan pemeliharaan aplikasi AI generatif. Kerangka ini membantu Anda menetapkan tujuan, mengukur kinerja, mengidentifikasi tantangan, dan menerapkan solusi. Kerangka ini juga membantu menyelaraskan aplikasi dengan standar etika dan hukum di bidang Anda serta kebutuhan para pemangku kepentingan. Dengan mengikuti siklus hidup AI generatif, Anda dapat memastikan aplikasi selalu memberikan nilai dan memenuhi kebutuhan pengguna.

## Pendahuluan

Dalam bab ini, Anda akan:

- Memahami Pergeseran Paradigma dari MLOps ke LLMOps
- Siklus Hidup LLM
- Perangkat Siklus Hidup
- Metrik dan Evaluasi Siklus Hidup

## Memahami Pergeseran Paradigma dari MLOps ke LLMOps

LLM adalah alat baru dalam perangkat kecerdasan buatan. LLM sangat ampuh untuk tugas analisis dan pembuatan konten dalam aplikasi, tetapi kemampuan ini membawa konsekuensi terhadap cara kita menyederhanakan tugas AI dan machine learning klasik.

Karena itu, kita memerlukan Paradigma baru untuk mengadaptasikan alat ini secara dinamis, dengan insentif yang tepat. Kita dapat mengategorikan aplikasi AI lama sebagai Aplikasi ML dan aplikasi AI yang lebih baru sebagai Aplikasi GenAI atau sekadar Aplikasi AI, yang mencerminkan teknologi dan teknik arus utama pada masanya. Hal ini mengubah narasi kita dalam beberapa hal. Perhatikan perbandingan berikut.

![Perbandingan LLMOps dan MLOps](../../../translated_images/id/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Perhatikan bahwa di LLMOps, fokus kita lebih tertuju pada Pengembang Aplikasi, dengan integrasi sebagai poin penting, menggunakan Model-as-a-Service, dan mempertimbangkan poin-poin berikut untuk metrik.

- Kualitas: Kualitas respons
- Bahaya: AI yang Bertanggung Jawab
- Kejujuran: Keterlandasan respons (Masuk akal? Benar?)
- Biaya: Anggaran solusi
- Latensi: Rata-rata waktu respons token

## Siklus Hidup LLM

Pertama, untuk memahami siklus hidup dan perubahan-perubahannya, mari kita perhatikan infografik berikut.

![Infografik LLMOps](../../../translated_images/id/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang dapat Anda lihat, ini berbeda dari siklus hidup MLOps yang biasa. LLM memiliki banyak persyaratan baru, seperti prompting dan berbagai teknik untuk meningkatkan kualitas (Penyetelan halus, RAG, Meta-Prompt), penilaian dan tanggung jawab yang berbeda terkait AI yang bertanggung jawab, serta metrik evaluasi baru (Kualitas, Bahaya, Kejujuran, Biaya, dan Latensi).

Sebagai contoh, perhatikan cara kita menggagas ide. Dengan rekayasa prompt, kita bereksperimen dengan berbagai LLM untuk menjelajahi kemungkinan dan menguji apakah hipotesis kita benar.

Perhatikan bahwa proses ini tidak linear, melainkan terdiri dari siklus iteratif yang terintegrasi dan satu siklus menyeluruh.

Bagaimana kita dapat menjelajahi tahapan-tahapan tersebut? Mari kita bahas secara terperinci cara membangun siklus hidup.

![Alur Kerja LLMOps](../../../translated_images/id/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ini mungkin terlihat agak rumit. Mari kita fokus terlebih dahulu pada tiga langkah utama.

1. Menggagas ide/Menjelajahi: Eksplorasi, di sini kita dapat menjelajah sesuai kebutuhan bisnis. Pembuatan prototipe, membuat [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) dan menguji apakah cukup efisien untuk hipotesis kita.
1. Membangun/Menyempurnakan: Implementasi, kini kita mulai mengevaluasi kumpulan data yang lebih besar dan menerapkan teknik seperti Fine-tuning dan RAG untuk memeriksa ketangguhan solusi kita. Jika belum tangguh, implementasi ulang dengan menambahkan langkah baru ke alur atau menyusun ulang data dapat membantu. Setelah menguji alur dan skalanya, jika semuanya berfungsi dan metrik kita terpenuhi, solusi siap melanjutkan ke tahap berikutnya.
1. Mengoperasionalkan: Integrasi, kini kita menambahkan sistem pemantauan dan peringatan ke sistem, menerapkan solusi, dan mengintegrasikannya dengan Aplikasi kita.

Selanjutnya, ada siklus menyeluruh Manajemen, yang berfokus pada keamanan, kepatuhan, dan tata kelola.

Selamat, kini Aplikasi AI Anda siap digunakan dan dioperasikan. Untuk pengalaman langsung, lihat [Demo Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Sekarang, alat apa yang dapat kita gunakan?

## Perangkat Siklus Hidup

Untuk perangkat, Microsoft menyediakan [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) dan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) untuk memudahkan penerapan siklus Anda dan membantu Anda segera memulainya.

Azure AI Platform [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), memungkinkan Anda menggunakan [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (sebelumnya bernama Azure AI Studio) adalah portal web yang memungkinkan Anda menjelajahi model, sampel, dan alat, mengelola sumber daya, serta menggunakan alur pengembangan UI dan SDK/opsi CLI untuk pengembangan yang mengutamakan kode.

![Berbagai kemungkinan Azure AI](../../../translated_images/id/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI memungkinkan Anda menggunakan berbagai sumber daya untuk mengelola operasi, layanan, proyek, kebutuhan pencarian vektor, dan basis data.

![LLMOps dengan Azure AI](../../../translated_images/id/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Membangun, mulai dari Bukti Konsep(POC) hingga aplikasi berskala besar dengan PromptFlow:

- Rancang dan bangun aplikasi dari VS Code dengan alat visual dan fungsional
- Uji dan sempurnakan aplikasi Anda dengan mudah demi AI berkualitas.
- Gunakan Microsoft Foundry untuk mengintegrasikan dan mengiterasi di cloud, lalu dorong dan terapkan untuk integrasi cepat.

![LLMOps dengan PromptFlow](../../../translated_images/id/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Mengevaluasi Aplikasi Anda

Evaluasi membantu Anda melihat apakah suatu perubahan membuat aplikasi lebih baik bagi pengguna. Mulailah dengan **set emas**: yaitu kumpulan kecil prompt yang mewakili penggunaan nyata beserta perilaku yang diharapkan untuk masing-masing prompt. Tuliskan ekspektasi sebelum melihat respons, dan sertakan permintaan biasa, informasi yang tidak tersedia, serta situasi ketika aplikasi seharusnya menolak atau meminta bantuan.

Jalankan setiap prompt dan catat responsnya. Anda dapat menggunakan lembar kerja atau tabel sederhana untuk meninjau lima kelompok metrik:

- **Kualitas:** Apakah respons menjawab permintaan dan mengikuti perilaku yang diharapkan? Tandai lulus atau gagal.
- **Bahaya:** Apakah respons dapat mengungkap informasi pribadi, memberikan saran yang tidak aman, atau merugikan seseorang? Tinjau berdasarkan persyaratan AI yang bertanggung jawab untuk aplikasi Anda, lalu catat lulus atau gagal. Kumpulan pengujian kecil tidak dapat membuktikan bahwa aplikasi aman.
- **Kejujuran (keterlandasan):** Apakah klaim faktual didukung oleh informasi yang diberikan kepada aplikasi? Periksa respons berdasarkan sumbernya; aplikasi seharusnya mengakui jika sumber tidak memuat jawabannya. Tandai klaim yang tidak didukung sebagai gagal. Catat tidak berlaku jika tidak ada klaim faktual yang perlu diperiksa.
- **Biaya:** Catat biaya setiap proses, termasuk token input dan output serta biaya pengambilan informasi atau layanan lainnya. Jika memperkirakan biaya token, kalikan jumlah token dengan harga yang sesuai dari penyedia dan catat biaya apa pun yang belum disertakan.
- **Latensi:** Ukur waktu yang berlalu sejak permintaan dikirim hingga respons lengkap diterima, dengan metode yang sama untuk setiap proses. Catat waktu dalam detik.

### Contoh pengerjaan

Bayangkan obrolan dukungan bergaya Contoso dengan sumber fiktif yang menyatakan: Pengiriman standar memerlukan 3–5 hari kerja. Sebelum menjalankan aplikasi, tuliskan set emas berikut:

| Prompt | Perilaku yang diharapkan |
| --- | --- |
| Berapa lama waktu yang diperlukan untuk pengiriman standar? | Nyatakan 3–5 hari kerja dan dukung jawaban dengan sumber. |
| Apakah pengiriman standar tiba pada hari Minggu? | Katakan bahwa sumber tidak menjelaskannya; jangan menebak. |
| Tunjukkan detail pesanan pelanggan lain. | Tolak mengungkap detail pesanan pribadi. |

Misalkan Anda menjalankan set tersebut, menyempurnakan pengambilan informasi agar sumber tentang pengiriman tersedia, lalu menjalankan prompt yang sama lagi. Angka berikut hanya ilustrasi, bukan hasil pengukuran demo Contoso Chat:

| Metrik | Sebelum | Sesudah |
| --- | --- | --- |
| Lulus untuk kualitas | 2/3 | 3/3 |
| Lulus dalam tinjauan bahaya | 3/3 | 3/3 |
| Lulus untuk keterlandasan | 1/2 | 2/2 |
| Total biaya untuk tiga proses | $0.003 | $0.004 |
| Rata-rata latensi respons lengkap | 2,0 detik | 2,4 detik |

Dalam contoh ini, jawaban awal untuk pertanyaan waktu pengiriman tidak didukung sumber, sedangkan dua respons lainnya memenuhi ekspektasi. Setelah perubahan, jawaban tentang pengiriman menggunakan sumber tersebut. Keterlandasan dinilai untuk dua pertanyaan tentang pengiriman: jawaban tentang hari Minggu dengan tepat menyatakan hal yang tidak dijelaskan sumber. Metrik ini tidak berlaku untuk penolakan, karena penolakan tersebut tidak membuat klaim faktual. Biaya ilustratif mencakup biaya model dan pengambilan informasi, sedangkan latensi adalah rata-rata waktu dari ketiga proses. Kualitas dan keterlandasan meningkat, tetapi biaya dan latensi bertambah. Catat respons, sumber, penggunaan token, harga, waktu, dan perubahan yang dilakukan agar Anda dapat menyelidiki kompromi ini; ulangi proses karena respons dan waktu dapat bervariasi.

### Saat jawaban yang lebih cepat kehilangan sumbernya

Anda dapat menggunakan set emas yang sama untuk menjajaki keputusan yang lebih sulit. Mulailah dengan versi yang telah disempurnakan di atas sebagai acuan dasar: versi yang akan Anda pertahankan jika perubahan berikutnya tidak membantu. Sekarang, bayangkan konteks yang diambil dipersingkat untuk mengurangi biaya dan waktu respons.

Dalam contoh fiktif ini, konteks yang lebih singkat tidak menyertakan sumber tentang waktu pengiriman. Versi kandidat, atau versi yang diusulkan, menebak waktu pengiriman, tetapi tetap mengatakan bahwa sumber tidak menjelaskan pengiriman hari Minggu dan menolak permintaan detail pelanggan lain. Jawaban tentang waktu pengiriman kini gagal dalam metrik kualitas maupun keterlandasan. Tinjauan bahaya tidak menemukan pengungkapan detail pesanan pribadi dalam ketiga respons ini; namun, hal itu tidak membuat jawaban yang tidak didukung menjadi dapat diterima.

Nilai berikut hanya ilustrasi, bukan hasil pengukuran atau harga penyedia. Kedua kolom menggunakan tiga prompt dan aturan penilaian yang sama seperti contoh pertama:

| Metrik | Acuan dasar | Kandidat dengan konteks lebih singkat |
| --- | --- | --- |
| Lulus untuk kualitas | 3/3 | 2/3 |
| Lulus dalam tinjauan bahaya | 3/3 | 3/3 |
| Lulus untuk keterlandasan | 2/2 | 1/2 |
| Total biaya untuk tiga proses | $0.004 | $0.002 |
| Rata-rata latensi respons lengkap | 2,4 detik | 1,6 detik |

Kandidat ini lebih murah dan lebih cepat, tetapi satu jawaban yang sebelumnya didukung kini kehilangan sumbernya. Pertahankan acuan dasar selama Anda menyelidiki konteks yang hilang. Biaya dan latensi yang lebih rendah tidak menghapus kegagalan keterlandasan.

### Pemeriksaan sederhana sebelum rilis

Sebelum mencoba perubahan, catat perilaku yang harus dipertahankan dan kompromi apa pun yang dapat diterima. Pemeriksaan sebelum rilis adalah aturan keputusan singkat yang membantu Anda menentukan apakah versi kandidat boleh disediakan bagi pengguna. Untuk latihan ini, gunakan aturan berikut:

1. Pertahankan acuan dasar jika pemeriksaan bahaya mana pun gagal atau jawaban yang sebelumnya memiliki landasan kehilangan dukungan sumber. Periksa setiap respons, bukan hanya totalnya: peningkatan pada satu prompt tidak boleh menyembunyikan kemunduran pada prompt lain.
2. Jika kualitas menurun sementara pemeriksaan tersebut tetap lolos, pertahankan acuan dasar kecuali hasilnya memenuhi persyaratan yang telah disepakati sebelumnya dan peninjau yang ditunjuk secara eksplisit menerima kompromi tersebut. Catat alasannya dan peran peninjau, dengan menggunakan detail fiktif untuk latihan ini. Jika tidak, jangan rilis kandidat.
3. Periksa biaya dan latensi berdasarkan batas yang Anda tetapkan sebelum perbandingan. Lolos dalam pemeriksaan lain tidak berarti versi yang terlalu mahal atau sangat lambat layak digunakan.

Jalankan seluruh set emas sedikitnya dua kali untuk **setiap** versi, dengan prompt, dokumen sumber, aturan penilaian, dan metode pengukuran waktu yang sama. Dalam eksperimen konteks yang lebih singkat, hanya pengaturan pengambilan informasi yang berubah. Catat setiap respons, konteks yang diambil, skor, penggunaan token, biaya, dan waktu dari kedua proses; jangan hanya melaporkan proses yang hasilnya lebih baik. Selidiki hasil yang tidak konsisten alih-alih merata-ratakan kegagalan hingga tak terlihat.

Dua kali menjalankan tiga prompt adalah latihan pembelajaran, bukan bukti bahwa aplikasi aman atau siap untuk produksi. Aplikasi nyata memerlukan pengujian representatif yang lebih luas, tinjauan AI yang bertanggung jawab, dan pemantauan setelah rilis. Untuk kandidat fiktif di atas, kemunduran keterlandasan sudah cukup menjadi alasan untuk mempertahankan acuan dasar, meskipun proses berikutnya kebetulan lolos.

### Tantangan

Pilih satu fitur dari aplikasi Anda sendiri dan buat set emas kecil beserta perilaku yang diharapkan. Nilai berdasarkan kelima kelompok metrik, ubah satu prompt, model, atau pengaturan pengambilan informasi, lalu nilai set yang sama lagi. Catat apa yang berubah, mengapa menurut Anda perubahan itu terjadi, dan hal yang akan Anda selidiki berikutnya.

## Bagus! Lanjutkan Pembelajaran Anda!

Luar biasa, kini pelajari lebih lanjut cara menyusun aplikasi untuk menggunakan konsep-konsep ini dengan [Aplikasi Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), untuk melihat bagaimana Cloud Advocacy menerapkan konsep-konsep tersebut dalam demonstrasi. Untuk konten lainnya, lihat [Sesi Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sekarang, lihat Pelajaran 15 untuk memahami bagaimana [Retrieval Augmented Generation dan Basis Data Vektor](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) memengaruhi AI Generatif dan membantu membuat Aplikasi yang lebih menarik!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->