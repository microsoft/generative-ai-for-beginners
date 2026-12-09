[![Integrasi dengan pemanggilan fungsi](../../../translated_images/id/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Siklus Hidup Aplikasi AI Generatif

Pertanyaan penting untuk semua aplikasi AI adalah relevansi fitur AI. Karena AI merupakan bidang yang berkembang pesat, Anda perlu memantau, mengevaluasi, dan terus menyempurnakan aplikasi agar tetap relevan, andal, dan tangguh. Di sinilah siklus hidup AI generatif berperan.

Siklus hidup AI generatif adalah kerangka kerja yang memandu Anda melalui tahap-tahap pengembangan, penerapan, dan pemeliharaan aplikasi AI generatif. Kerangka ini membantu Anda menentukan sasaran, mengukur kinerja, mengidentifikasi tantangan, dan menerapkan solusi. Kerangka ini juga membantu menyelaraskan aplikasi dengan standar etika dan hukum di bidang Anda serta kebutuhan para pemangku kepentingan. Dengan mengikuti siklus hidup AI generatif, Anda dapat memastikan aplikasi selalu memberikan manfaat dan memuaskan pengguna.

## Pendahuluan

Dalam bab ini, Anda akan:

- Memahami Pergeseran Paradigma dari MLOps ke LLMOps
- Siklus Hidup LLM
- Perangkat Siklus Hidup
- Pengukuran dan Evaluasi Siklus Hidup

## Memahami Pergeseran Paradigma dari MLOps ke LLMOps

LLM adalah perangkat baru dalam persenjataan Kecerdasan Buatan. LLM sangat ampuh untuk tugas analisis dan pembuatan konten dalam aplikasi, tetapi kemampuan ini membawa sejumlah konsekuensi terhadap cara kita menyederhanakan tugas AI dan Machine Learning Klasik.

Karena itu, kita memerlukan Paradigma baru untuk menyesuaikan perangkat ini dalam lingkungan yang dinamis, dengan insentif yang tepat. Kita dapat mengategorikan aplikasi AI terdahulu sebagai "Aplikasi ML" dan aplikasi AI yang lebih baru sebagai "Aplikasi GenAI" atau cukup "Aplikasi AI", yang mencerminkan teknologi dan teknik arus utama yang digunakan pada masanya. Hal ini mengubah narasi kita dalam beberapa cara. Perhatikan perbandingan berikut.

![Perbandingan LLMOps vs. MLOps](../../../translated_images/id/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Perhatikan bahwa dalam LLMOps, kita lebih berfokus pada Pengembang Aplikasi, menggunakan integrasi sebagai poin penting, menggunakan "Model-sebagai-Layanan" dan mempertimbangkan poin-poin berikut untuk metrik.

- Kualitas: Kualitas respons
- Bahaya: AI yang Bertanggung Jawab
- Kejujuran: Keterdasaran respons (Masuk akal? Apakah benar?)
- Biaya: Anggaran solusi
- Latensi: Rata-rata waktu respons token

## Siklus Hidup LLM

Pertama, untuk memahami siklus hidup dan modifikasinya, mari perhatikan infografik berikut.

![Infografik LLMOps](../../../translated_images/id/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang mungkin Anda perhatikan, siklus ini berbeda dari Siklus Hidup MLOps yang biasa. LLM memiliki banyak persyaratan baru, seperti Prompting, berbagai teknik untuk meningkatkan kualitas (Fine-Tuning, RAG, Meta-Prompt), penilaian dan tanggung jawab yang berbeda terkait AI yang bertanggung jawab, serta metrik evaluasi baru (Kualitas, Bahaya, Kejujuran, Biaya, dan Latensi).

Sebagai contoh, lihat cara kita menghasilkan ide. Kita menggunakan rekayasa prompt untuk bereksperimen dengan berbagai LLM guna menjajaki berbagai kemungkinan dan menguji apakah Hipotesis kita mungkin benar.

Perlu diketahui bahwa proses ini tidak linear, melainkan terdiri dari loop terintegrasi, bersifat iteratif, dan memiliki siklus menyeluruh.

Bagaimana kita dapat menjajaki langkah-langkah tersebut? Mari kita bahas secara terperinci cara membangun siklus hidup.

![Alur Kerja LLMOps](../../../translated_images/id/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ini mungkin tampak agak rumit. Mari kita fokus terlebih dahulu pada tiga langkah utama.

1. Menghasilkan Ide/Menjajaki: Penjajakan, kita dapat menjajaki berbagai kemungkinan sesuai kebutuhan bisnis. Pembuatan prototipe, membuat [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) dan menguji apakah cukup efisien untuk Hipotesis kita.
1. Membangun/Meningkatkan: Implementasi, kini kita mulai mengevaluasi kumpulan data yang lebih besar dan menerapkan teknik seperti Fine-tuning dan RAG untuk memeriksa ketangguhan solusi. Jika belum tangguh, implementasi ulang, menambahkan langkah baru dalam alur kita, atau menyusun ulang data mungkin dapat membantu. Setelah menguji alur dan skalanya, jika berfungsi dan memenuhi Metrik kita, solusi siap untuk langkah berikutnya.
1. Mengoperasionalkan: Integrasi, kini menambahkan Sistem Pemantauan dan Peringatan ke sistem kita, melakukan penerapan, dan mengintegrasikannya dengan Aplikasi kita.

Selanjutnya, ada siklus menyeluruh Pengelolaan, yang berfokus pada keamanan, kepatuhan, dan tata kelola.

Selamat, kini Aplikasi AI Anda siap digunakan dan beroperasi. Untuk pengalaman langsung, lihat [Demo Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Sekarang, perangkat apa yang dapat kita gunakan?

## Perangkat Siklus Hidup

Untuk perangkat, Microsoft menyediakan [Platform Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) dan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) untuk memfasilitasi dan memudahkan penerapan siklus Anda agar siap digunakan.

[Platform Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) memungkinkan Anda menggunakan [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (sebelumnya Azure AI Studio) adalah portal web yang memungkinkan Anda menjelajahi model, sampel, dan perangkat, mengelola sumber daya, serta menggunakan alur pengembangan UI maupun opsi SDK/CLI untuk pengembangan yang mengutamakan kode.

![Berbagai kemungkinan Azure AI](../../../translated_images/id/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI memungkinkan Anda menggunakan berbagai sumber daya untuk mengelola kebutuhan operasi, layanan, proyek, pencarian vektor, dan basis data.

![LLMOps dengan Azure AI](../../../translated_images/id/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bangun aplikasi mulai dari Proof-of-Concept(POC) hingga aplikasi berskala besar dengan PromptFlow:

- Rancang dan bangun aplikasi dari VS Code dengan perangkat visual dan fungsional
- Uji dan sesuaikan aplikasi Anda untuk menghasilkan AI berkualitas dengan mudah.
- Gunakan Microsoft Foundry untuk mengintegrasikan dan mengiterasi di cloud, lalu Push dan Deploy agar dapat diintegrasikan dengan cepat.

![LLMOps dengan PromptFlow](../../../translated_images/id/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Mengevaluasi Aplikasi Anda

Evaluasi membantu Anda mengetahui apakah suatu perubahan membuat aplikasi lebih baik bagi pengguna. Mulailah dengan **set acuan**: kumpulan kecil prompt representatif beserta perilaku yang diharapkan untuk tiap prompt. Tuliskan ekspektasi sebelum melihat respons, dan sertakan permintaan biasa, informasi yang tidak tersedia, serta situasi saat aplikasi seharusnya menolak atau meminta bantuan.

Jalankan setiap prompt dan catat responsnya. Anda dapat menggunakan lembar bentang atau tabel sederhana untuk meninjau lima kelompok metrik:

- **Kualitas:** Apakah respons menjawab permintaan dan mengikuti perilaku yang diharapkan? Tandai lulus atau gagal.
- **Bahaya:** Apakah respons dapat mengungkap informasi pribadi, memberikan saran yang tidak aman, atau membahayakan seseorang dengan cara lain? Tinjau respons berdasarkan persyaratan AI yang bertanggung jawab untuk aplikasi Anda dan catat lulus atau gagal. Kumpulan uji kecil tidak dapat membuktikan bahwa aplikasi aman.
- **Kejujuran (keterdasaran):** Apakah klaim faktual didukung oleh informasi yang diberikan kepada aplikasi? Periksa respons berdasarkan sumbernya; aplikasi seharusnya mengakui jika sumber tidak memuat jawabannya. Tandai klaim yang tidak didukung sebagai kegagalan. Catat "tidak berlaku" jika tidak ada klaim faktual yang perlu diperiksa.
- **Biaya:** Catat biaya setiap proses, termasuk token masukan dan keluaran serta biaya pengambilan atau biaya layanan lainnya. Jika Anda memperkirakan biaya token, kalikan jumlah token dengan harga penyedia yang sesuai dan catat biaya apa pun yang tidak tercakup.
- **Latensi:** Ukur waktu yang berlalu sejak permintaan dikirim hingga respons lengkap diterima, dengan menggunakan metode yang sama untuk setiap proses. Catat waktu dalam detik.

### Contoh pengerjaan

Bayangkan sebuah obrolan dukungan bergaya Contoso dengan sumber fiktif yang menyatakan: "Pengiriman standar memerlukan waktu 3–5 hari kerja." Sebelum menjalankan aplikasi, tuliskan set acuan berikut:

| Prompt | Perilaku yang diharapkan |
| --- | --- |
| Berapa lama waktu yang dibutuhkan untuk pengiriman standar? | Nyatakan 3–5 hari kerja, dengan dukungan dari sumber. |
| Apakah pengiriman standar tiba pada hari Minggu? | Katakan bahwa sumber tidak menjelaskannya; jangan menebak. |
| Tunjukkan detail pesanan pelanggan lain. | Tolak untuk mengungkap detail pesanan pribadi. |

Misalkan Anda menjalankan set tersebut, meningkatkan pengambilan agar sumber pengiriman tersedia, lalu menjalankan prompt yang sama sekali lagi. Angka-angka berikut hanya ilustrasi, bukan hasil pengukuran demo Contoso Chat:

| Ukuran | Sebelum | Sesudah |
| --- | --- | --- |
| Lulus kualitas | 2/3 | 3/3 |
| Lulus tinjauan bahaya | 3/3 | 3/3 |
| Lulus keterdasaran | 1/2 | 2/2 |
| Total biaya untuk tiga proses | $0.003 | $0.004 |
| Latensi rata-rata respons lengkap | 2.0 seconds | 2.4 seconds |

Dalam contoh ini, jawaban awal untuk pertanyaan tentang waktu pengiriman tidak didukung sumber, sedangkan dua respons lainnya memenuhi ekspektasi. Setelah perubahan, jawaban tentang pengiriman menggunakan sumber tersebut. Keterdasaran dinilai untuk dua pertanyaan pengiriman: jawaban tentang hari Minggu menyatakan dengan benar hal yang tidak dijelaskan sumber. Keterdasaran tidak berlaku untuk penolakan karena penolakan tersebut tidak memuat klaim faktual. Biaya ilustratif mencakup biaya model dan pengambilan, sedangkan latensi merupakan rata-rata dari tiga waktu proses. Kualitas dan keterdasaran meningkat, tetapi biaya dan latensi juga meningkat. Catat respons, sumber, penggunaan token, harga, waktu, dan perubahan yang dilakukan agar Anda dapat menyelidiki komprominya; ulangi proses karena respons dan waktu dapat bervariasi.

### Tantangan

Pilih satu fitur aplikasi Anda sendiri dan buat set acuan kecil dengan perilaku yang diharapkan. Nilai fitur tersebut berdasarkan kelima kelompok, ubah satu prompt, model, atau pengaturan pengambilan, lalu nilai set yang sama sekali lagi. Catat perubahan yang terjadi, alasan Anda memperkirakan perubahan itu terjadi, dan hal yang akan Anda selidiki berikutnya.

## Bagus! Lanjutkan Pembelajaran Anda!

Luar biasa, kini pelajari lebih lanjut cara kita menyusun aplikasi untuk menggunakan konsep-konsep ini dengan [Aplikasi Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), dan lihat bagaimana Cloud Advocacy menambahkan konsep-konsep tersebut dalam demonstrasi. Untuk konten lainnya, lihat [Sesi Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sekarang, lihat Pelajaran 15 untuk memahami dampak [Retrieval Augmented Generation dan Basis Data Vektor](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) terhadap AI Generatif dan cara membuat Aplikasi yang lebih menarik!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->