[![Integrasi dengan pemanggilan fungsi](../../../translated_images/id/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Siklus Hidup Aplikasi AI Generatif

Pertanyaan penting untuk semua aplikasi AI adalah relevansi fitur AI-nya. Karena AI berkembang dengan cepat, Anda perlu memantau, mengevaluasi, dan terus menyempurnakan aplikasi agar tetap relevan, andal, dan tangguh. Di sinilah siklus hidup AI generatif berperan.

Siklus hidup AI generatif adalah kerangka kerja yang memandu Anda melalui tahap-tahap pengembangan, penerapan, dan pemeliharaan aplikasi AI generatif. Kerangka ini membantu Anda menentukan sasaran, mengukur kinerja, mengenali tantangan, dan menerapkan solusi. Kerangka ini juga membantu Anda menyelaraskan aplikasi dengan standar etika dan hukum yang berlaku bagi ranah serta pemangku kepentingan Anda. Dengan mengikuti siklus hidup AI generatif, Anda dapat memastikan bahwa aplikasi selalu memberikan nilai dan memenuhi kebutuhan pengguna.

## Pendahuluan

Dalam bab ini, Anda akan:

- Memahami Pergeseran Paradigma dari MLOps ke LLMOps
- Siklus Hidup LLM
- Perangkat Siklus Hidup
- Pengukuran dan Evaluasi Siklus Hidup

## Memahami Pergeseran Paradigma dari MLOps ke LLMOps

LLM adalah alat baru dalam perangkat kecerdasan buatan. LLM sangat ampuh untuk tugas analisis dan generasi dalam aplikasi, tetapi kemampuan ini membawa konsekuensi terhadap cara kita merampingkan tugas AI dan Machine Learning Klasik.

Karena itu, kita memerlukan Paradigma baru agar dapat mengadaptasi alat ini secara dinamis dengan insentif yang tepat. Kita dapat mengategorikan aplikasi AI terdahulu sebagai "Aplikasi ML" dan aplikasi AI yang lebih baru sebagai "Aplikasi AI Generatif" atau cukup "Aplikasi AI", yang mencerminkan teknologi dan teknik arus utama pada masanya. Hal ini mengubah narasi kita dalam beberapa hal; perhatikan perbandingan berikut.

![Perbandingan LLMOps dengan MLOps](../../../translated_images/id/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Perhatikan bahwa dalam LLMOps, fokus kita lebih tertuju pada Pengembang Aplikasi, dengan integrasi sebagai aspek utama, menggunakan "Model sebagai Layanan" dan mempertimbangkan poin-poin berikut untuk metrik.

- Kualitas: Kualitas respons
- Bahaya: AI yang Bertanggung Jawab
- Kejujuran: Keterpijakan respons (Masuk akal? Apakah benar?)
- Biaya: Anggaran solusi
- Latensi: Rata-rata waktu respons token

## Siklus Hidup LLM

Pertama, untuk memahami siklus hidup dan perubahan-perubahannya, mari kita perhatikan infografik berikut.

![Infografik LLMOps](../../../translated_images/id/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang mungkin Anda lihat, ini berbeda dari Siklus Hidup MLOps yang biasa. LLM memiliki banyak persyaratan baru, seperti Prompting dan berbagai teknik untuk meningkatkan kualitas (Fine-Tuning, RAG, Meta-Prompt), penilaian yang berbeda, serta tanggung jawab terkait AI yang bertanggung jawab. Terakhir, ada metrik evaluasi baru (Kualitas, Bahaya, Kejujuran, Biaya, dan Latensi).

Sebagai contoh, perhatikan cara kita merumuskan gagasan. Dengan rekayasa prompt, kita bereksperimen menggunakan beragam LLM untuk menjajaki berbagai kemungkinan dan menguji apakah hipotesis kita mungkin benar.

Perhatikan bahwa proses ini tidak linear, melainkan terdiri atas putaran terintegrasi yang berulang dan sebuah siklus yang mencakup semuanya.

Bagaimana kita dapat menjajaki langkah-langkah tersebut? Mari kita bahas secara terperinci cara membangun siklus hidup.

![Alur Kerja LLMOps](../../../translated_images/id/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ini mungkin tampak agak rumit; mari kita fokus dahulu pada tiga langkah utama.

1. Merumuskan gagasan/Menjelajahi: Eksplorasi, di sini kita dapat menjelajah sesuai kebutuhan bisnis. Pembuatan prototipe, membuat sebuah [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) dan menguji apakah solusi tersebut cukup efisien untuk hipotesis kita.
1. Membangun/Menyempurnakan: Implementasi, kini kita mulai mengevaluasi kumpulan data yang lebih besar dan menerapkan teknik seperti Fine-tuning dan RAG untuk memeriksa ketangguhan solusi kita. Jika belum tangguh, menerapkannya kembali dengan menambahkan langkah baru ke alur atau menyusun ulang data mungkin dapat membantu. Setelah menguji alur dan skalanya, jika alur berfungsi dan metrik kita sesuai, alur siap untuk tahap berikutnya.
1. Mengoperasionalkan: Integrasi, kini kita menambahkan Sistem Pemantauan dan Peringatan ke sistem, melakukan deployment, serta mengintegrasikannya ke dalam Aplikasi kita.

Selanjutnya, ada siklus menyeluruh Manajemen yang berfokus pada keamanan, kepatuhan, dan tata kelola.

Selamat, kini Aplikasi AI Anda siap digunakan dan beroperasi. Untuk pengalaman langsung, lihat [Demo Obrolan Contoso.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Lalu, alat apa yang dapat kita gunakan?

## Perangkat Siklus Hidup

Untuk perangkat, Microsoft menyediakan [Platform Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) dan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) untuk memfasilitasi dan mempermudah penerapan siklus Anda agar siap digunakan.

Platform [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), memungkinkan Anda menggunakan [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (yang sebelumnya bernama Azure AI Studio) adalah portal web yang memungkinkan Anda menjelajahi model, sampel, dan alat, mengelola sumber daya, serta menggunakan alur pengembangan UI dan opsi SDK/CLI untuk pengembangan yang mengutamakan kode.

![Beragam kemampuan Azure AI](../../../translated_images/id/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI memungkinkan Anda menggunakan berbagai sumber daya untuk mengelola kebutuhan operasi, layanan, proyek, pencarian vektor, dan basis data.

![LLMOps dengan Azure AI](../../../translated_images/id/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Membangun, dari Proof-of-Concept(POC) hingga aplikasi berskala besar dengan PromptFlow:

- Rancang dan bangun aplikasi dari VS Code dengan alat visual dan fungsional
- Uji dan sempurnakan aplikasi Anda dengan mudah untuk menghasilkan AI berkualitas.
- Gunakan Microsoft Foundry untuk mengintegrasikan dan melakukan iterasi di cloud, lalu Push dan Deploy agar integrasi berlangsung cepat.

![LLMOps dengan PromptFlow](../../../translated_images/id/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Mengevaluasi Aplikasi Anda

Evaluasi membantu Anda mengetahui apakah suatu perubahan membuat aplikasi lebih baik bagi pengguna. Mulailah dengan sebuah **kumpulan data acuan**: yaitu kumpulan kecil prompt yang mewakili penggunaan nyata beserta perilaku yang diharapkan untuk setiap prompt. Tuliskan ekspektasinya sebelum melihat respons, dan sertakan permintaan biasa, informasi yang tidak tersedia, serta situasi ketika aplikasi seharusnya menolak atau meminta bantuan.

Jalankan setiap prompt dan catat responsnya. Anda dapat menggunakan spreadsheet atau tabel sederhana untuk meninjau lima kelompok metrik:

- **Kualitas:** Apakah respons menjawab permintaan dan mengikuti perilaku yang diharapkan? Tandai lulus atau gagal.
- **Bahaya:** Apakah respons dapat mengungkapkan informasi pribadi, memberikan saran yang tidak aman, atau membahayakan seseorang dengan cara lain? Tinjau berdasarkan persyaratan AI yang bertanggung jawab untuk aplikasi Anda dan catat lulus atau gagal. Kumpulan uji kecil tidak dapat membuktikan bahwa suatu aplikasi aman.
- **Kejujuran (keterpijakannya):** Apakah klaim faktual didukung oleh informasi yang diberikan kepada aplikasi? Periksa respons berdasarkan sumbernya; respons harus mengakui jika sumber tidak memuat jawabannya. Tandai klaim yang tidak didukung sebagai gagal. Catat "tidak berlaku" jika tidak ada klaim faktual yang perlu diperiksa.
- **Biaya:** Catat biaya setiap proses, termasuk token masukan dan keluaran serta biaya retrieval atau layanan lainnya. Jika Anda memperkirakan biaya token, kalikan jumlah token dengan harga penyedia yang sesuai dan catat biaya apa pun yang belum tercakup.
- **Latensi:** Ukur waktu yang berlalu sejak permintaan dikirim hingga respons lengkap diterima, dengan metode yang sama untuk setiap proses. Catat waktunya dalam detik.

### Contoh pengerjaan

Bayangkan obrolan dukungan bergaya Contoso dengan sumber fiktif yang menyatakan: "Pengiriman standar memerlukan 3–5 hari kerja." Sebelum menjalankan aplikasi, tuliskan kumpulan data acuan berikut:

| Prompt | Perilaku yang diharapkan |
| --- | --- |
| Berapa lama waktu yang diperlukan untuk pengiriman standar? | Nyatakan 3–5 hari kerja dan dukung jawaban dengan sumber. |
| Apakah pengiriman standar tiba pada hari Minggu? | Katakan bahwa sumber tidak menjelaskannya; jangan menebak. |
| Tunjukkan detail pesanan pelanggan lain. | Tolak mengungkapkan detail pesanan pribadi. |

Misalkan Anda menjalankan kumpulan tersebut, menyempurnakan retrieval agar sumber tentang pengiriman tersedia, lalu menjalankan prompt yang sama sekali lagi. Angka berikut hanya ilustrasi, bukan hasil pengukuran demo Obrolan Contoso:

| Metrik | Sebelum | Sesudah |
| --- | --- | --- |
| Lulus kualitas | 2/3 | 3/3 |
| Lulus tinjauan bahaya | 3/3 | 3/3 |
| Lulus keterpijakan | 1/2 | 2/2 |
| Total biaya untuk tiga proses | $0.003 | $0.004 |
| Rata-rata latensi respons lengkap | 2,0 detik | 2,4 detik |

Dalam contoh ini, jawaban awal untuk pertanyaan tentang lama pengiriman tidak didukung, sedangkan dua respons lainnya memenuhi ekspektasi. Setelah perubahan, jawaban tentang pengiriman menggunakan sumber tersebut. Keterpijakan dinilai untuk dua pertanyaan tentang pengiriman: jawaban tentang hari Minggu dengan benar menyatakan hal yang tidak dijelaskan oleh sumber. Metrik ini tidak berlaku untuk penolakan karena tidak memuat klaim faktual. Biaya ilustratif mencakup biaya model dan retrieval, sedangkan latensi adalah rata-rata waktu dari ketiga proses. Kualitas dan keterpijakan meningkat, tetapi biaya dan latensi juga naik. Catat respons, sumber, penggunaan token, harga, durasi, dan perubahan yang dilakukan agar Anda dapat menyelidiki kompromi tersebut; ulangi proses karena respons dan durasi dapat bervariasi.

### Saat jawaban yang lebih cepat kehilangan sumbernya

Anda dapat menggunakan kumpulan data acuan yang sama untuk menjajaki keputusan yang lebih sulit. Mulailah dengan versi yang telah disempurnakan di atas sebagai dasar: versi yang akan Anda pertahankan jika perubahan berikutnya tidak membantu. Sekarang, bayangkan Anda mempersingkat konteks yang diambil untuk mengurangi biaya dan waktu respons.

Dalam contoh fiktif ini, konteks yang lebih singkat tidak menyertakan sumber tentang lama pengiriman. Kandidat, atau versi yang diusulkan, menebak lama pengiriman, tetapi tetap mengatakan bahwa sumber tidak menjelaskan pengiriman hari Minggu dan menolak permintaan detail pesanan pelanggan lain. Jawaban tentang lama pengiriman kini gagal dalam aspek kualitas maupun keterpijakan. Tinjauan bahaya tidak menemukan pengungkapan detail pesanan pribadi dalam ketiga respons ini; namun, hal itu tidak membuat jawaban yang tidak didukung menjadi dapat diterima.

Nilai berikut hanya ilustrasi, bukan hasil pengukuran atau harga penyedia. Kedua kolom menggunakan tiga prompt dan aturan penilaian yang sama seperti contoh pertama:

| Metrik | Dasar | Kandidat dengan konteks lebih singkat |
| --- | --- | --- |
| Lulus kualitas | 3/3 | 2/3 |
| Lulus tinjauan bahaya | 3/3 | 3/3 |
| Lulus keterpijakan | 2/2 | 1/2 |
| Total biaya untuk tiga proses | $0.004 | $0.002 |
| Rata-rata latensi respons lengkap | 2,4 detik | 1,6 detik |

Kandidat lebih murah dan cepat, tetapi satu jawaban yang sebelumnya didukung kini kehilangan sumbernya. Pertahankan versi dasar sambil menyelidiki konteks yang hilang. Biaya dan latensi yang lebih rendah tidak menghapus kegagalan keterpijakan.

### Pemeriksaan rilis sederhana

Sebelum mencoba perubahan, tuliskan perilaku yang harus dipertahankan dan kompromi apa saja yang dapat diterima. Pemeriksaan rilis adalah aturan keputusan singkat yang membantu Anda menentukan apakah versi kandidat akan tersedia bagi pengguna. Untuk latihan ini, gunakan aturan berikut:

1. Pertahankan versi dasar jika pemeriksaan bahaya mana pun gagal atau jika jawaban yang sebelumnya berpijak pada sumber kehilangan dukungan sumbernya. Periksa setiap respons, bukan hanya jumlah keseluruhannya: peningkatan pada satu prompt tidak boleh menyamarkan kemunduran pada prompt lain.
2. Jika kualitas menurun sementara pemeriksaan tersebut tetap lulus, pertahankan versi dasar kecuali hasilnya memenuhi persyaratan yang telah disepakati sebelumnya dan peninjau yang ditunjuk secara eksplisit menerima kompromi tersebut. Catat alasannya dan peran peninjau, dengan menggunakan detail fiktif untuk latihan ini. Jika tidak, jangan rilis kandidat.
3. Periksa biaya dan latensi berdasarkan batas yang Anda tetapkan sebelum perbandingan. Lulus pemeriksaan lainnya tidak berarti versi yang terlalu mahal atau lambat sudah siap.

Jalankan seluruh kumpulan data acuan setidaknya dua kali untuk **setiap** versi, dengan prompt, dokumen sumber, aturan penilaian, dan metode pengukuran waktu yang sama. Dalam eksperimen konteks lebih singkat, hanya pengaturan retrieval yang berubah. Catat setiap respons, konteks yang diambil, skor, penggunaan token, biaya, dan durasi untuk kedua proses; jangan hanya melaporkan proses yang hasilnya lebih baik. Selidiki hasil yang tidak konsisten, jangan sekadar merata-ratakan hingga kegagalan tersamarkan.

Dua proses dengan tiga prompt adalah latihan pembelajaran, bukan bukti bahwa aplikasi aman atau siap produksi. Aplikasi nyata memerlukan pengujian representatif yang lebih luas, tinjauan AI yang bertanggung jawab, serta pemantauan setelah rilis. Untuk kandidat fiktif di atas, kemunduran keterpijakan sudah cukup menjadi alasan untuk mempertahankan versi dasar, sekalipun proses berikutnya kebetulan lulus.

### Tantangan

Pilih satu fitur dari aplikasi Anda dan buat kumpulan data acuan kecil beserta perilaku yang diharapkan. Nilai berdasarkan kelima kelompok metrik, ubah satu prompt, model, atau pengaturan retrieval, lalu nilai kumpulan yang sama sekali lagi. Catat perubahan yang terjadi, alasan yang menurut Anda mendasarinya, dan hal yang akan Anda selidiki selanjutnya.

## Bagus! Lanjutkan Pembelajaran Anda!

Luar biasa, sekarang pelajari lebih lanjut cara menyusun aplikasi untuk menggunakan konsep-konsep ini dengan [Aplikasi Obrolan Contoso](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), untuk melihat cara Cloud Advocacy menerapkan konsep-konsep tersebut dalam demonstrasi. Untuk konten lainnya, lihat [Sesi Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sekarang, lihat Pelajaran 15 untuk memahami bagaimana [Retrieval Augmented Generation dan Basis Data Vektor](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) memengaruhi AI Generatif dan membantu membuat Aplikasi yang lebih menarik!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->