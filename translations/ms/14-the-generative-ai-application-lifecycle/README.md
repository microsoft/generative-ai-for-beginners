[![Mengintegrasikan dengan panggilan fungsi](../../../translated_images/ms/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Kitar Hayat Aplikasi AI Generatif

Soalan penting bagi semua aplikasi AI ialah kerelevanan ciri AI. Memandangkan AI berkembang dengan pesat, anda perlu memantau, menilai dan menambah baik aplikasi secara berterusan untuk memastikan aplikasi anda kekal relevan, boleh dipercayai dan mantap. Di sinilah kitar hayat AI generatif memainkan peranan.

Kitar hayat AI generatif ialah rangka kerja yang membimbing anda melalui peringkat pembangunan, penggunaan dan penyelenggaraan aplikasi AI generatif. Rangka kerja ini membantu anda menentukan matlamat, mengukur prestasi, mengenal pasti cabaran dan melaksanakan penyelesaian. Rangka kerja ini juga membantu anda menyelaraskan aplikasi dengan piawaian etika dan undang-undang dalam bidang anda serta keperluan pihak berkepentingan. Dengan mengikuti kitar hayat AI generatif, anda dapat memastikan aplikasi sentiasa memberikan nilai dan memenuhi keperluan pengguna.

## Pengenalan

Dalam bab ini, anda akan:

- Memahami Anjakan Paradigma daripada MLOps kepada LLMOps
- Kitar Hayat LLM
- Alatan Kitar Hayat
- Pengukuran dan Penilaian Kitar Hayat

## Memahami Anjakan Paradigma daripada MLOps kepada LLMOps

LLM ialah alat baharu dalam persenjataan Kecerdasan Buatan. LLM sangat berkuasa dalam tugas analisis dan penjanaan untuk aplikasi, namun kuasa ini membawa beberapa kesan terhadap cara kita memperkemas tugas AI dan Pembelajaran Mesin Klasik.

Oleh itu, kita memerlukan Paradigma baharu untuk menyesuaikan alat ini secara dinamik dengan insentif yang betul. Kita boleh mengkategorikan aplikasi AI terdahulu sebagai "Aplikasi ML" dan aplikasi AI yang lebih baharu sebagai "Aplikasi GenAI" atau sekadar "Aplikasi AI", yang mencerminkan teknologi dan teknik arus perdana yang digunakan pada masa itu. Hal ini mengubah naratif kita dalam beberapa cara; lihat perbandingan berikut.

![Perbandingan LLMOps dengan MLOps](../../../translated_images/ms/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Perhatikan bahawa dalam LLMOps, tumpuan kita lebih kepada Pembangun Aplikasi, dengan menggunakan integrasi sebagai perkara utama, menggunakan "Model-sebagai-Perkhidmatan" dan mempertimbangkan perkara berikut untuk metrik.

- Kualiti: Kualiti respons
- Kemudaratan: AI Bertanggungjawab
- Kejujuran: Kebersandaran respons pada sumber (Masuk akal? Betulkah?)
- Kos: Belanjawan penyelesaian
- Kependaman: Purata masa untuk respons token

## Kitar Hayat LLM

Mula-mula, untuk memahami kitar hayat dan pengubahsuaiannya, mari kita lihat infografik berikut.

![Infografik LLMOps](../../../translated_images/ms/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang anda lihat, hal ini berbeza daripada Kitar Hayat MLOps yang lazim. LLM mempunyai banyak keperluan baharu, seperti Prompting dan teknik berbeza untuk meningkatkan kualiti (Penalaan Halus, RAG, Meta-Prompt), penilaian dan tanggungjawab yang berbeza berkaitan AI bertanggungjawab, serta metrik penilaian baharu (Kualiti, Kemudaratan, Kejujuran, Kos dan Kependaman).

Sebagai contoh, lihat cara kita menjana idea. Gunakan kejuruteraan prompt untuk mencuba pelbagai LLM dan meneroka kemungkinan, bagi menguji sama ada Hipotesis kita mungkin betul.

Perhatikan bahawa proses ini bukan linear, tetapi terdiri daripada gelung bersepadu yang berulang serta satu kitaran menyeluruh.

Bagaimanakah kita boleh meneroka langkah-langkah itu? Mari kita teliti cara membina kitar hayat.

![Aliran Kerja LLMOps](../../../translated_images/ms/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Hal ini mungkin kelihatan agak rumit; mari kita tumpukan pada tiga langkah utama dahulu.

1. Menjana Idea/Meneroka: Penerokaan, di sini kita boleh meneroka berdasarkan keperluan perniagaan. Prototaip, menghasilkan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) dan menguji sama ada ia cukup cekap untuk Hipotesis kita.
1. Membina/Mempertingkat: Pelaksanaan, kini kita mula menilai set data yang lebih besar dan melaksanakan teknik seperti Penalaan Halus dan RAG untuk menyemak keteguhan penyelesaian kita. Jika penyelesaian tidak teguh, pelaksanaannya semula, penambahan langkah baharu dalam aliran kita atau penyusunan semula data mungkin dapat membantu. Selepas menguji aliran dan skalanya, jika ia berfungsi dan metrik kita memenuhi keperluan, penyelesaian itu sedia untuk langkah seterusnya.
1. Mengoperasikan: Integrasi, kini tambahkan Sistem Pemantauan dan Makluman pada sistem kita, serta penggunaan dan integrasi aplikasi pada Aplikasi kita.

Kemudian, terdapat kitaran menyeluruh Pengurusan yang menumpukan pada keselamatan, pematuhan dan tadbir urus.

Tahniah, kini Aplikasi AI anda sedia untuk digunakan dan beroperasi. Untuk pengalaman amali, lihat [Demo Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Sekarang, apakah alatan yang boleh kita gunakan?

## Alatan Kitar Hayat

Bagi alatan, Microsoft menyediakan [Platform Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) dan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) untuk memudahkan pelaksanaan kitaran anda dan menjadikannya sedia digunakan.

Platform [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), membolehkan anda menggunakan [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (yang dahulunya dikenali sebagai Azure AI Studio) ialah portal web yang membolehkan anda meneroka model, sampel dan alatan, mengurus sumber anda serta menggunakan aliran pembangunan UI dan SDK/pilihan CLI untuk pembangunan berasaskan kod.

![Kemungkinan Azure AI](../../../translated_images/ms/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI membolehkan anda menggunakan pelbagai sumber untuk mengurus operasi, perkhidmatan, projek, carian vektor dan keperluan pangkalan data anda.

![LLMOps dengan Azure AI](../../../translated_images/ms/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bina aplikasi, daripada Bukti Konsep(POC) hingga aplikasi berskala besar dengan PromptFlow:

- Reka bentuk dan bina aplikasi daripada VS Code menggunakan alatan visual dan fungsian
- Uji dan perhalus aplikasi anda dengan mudah untuk mendapatkan AI berkualiti.
- Gunakan Microsoft Foundry untuk mengintegrasi dan mengulang kaji dengan awan, serta menolak dan menggunakan aplikasi bagi integrasi pantas.

![LLMOps dengan PromptFlow](../../../translated_images/ms/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Menilai Aplikasi Anda

Penilaian membantu anda mengetahui sama ada perubahan menjadikan aplikasi anda lebih baik untuk pengguna. Mulakan dengan **set emas**: iaitu himpunan kecil prompt perwakilan berserta tingkah laku yang dijangka bagi setiap satunya. Catat jangkaan sebelum melihat respons, dan sertakan permintaan biasa, maklumat yang tiada serta situasi yang memerlukan aplikasi menolak permintaan atau meminta bantuan.

Jalankan setiap prompt dan rekodkan responsnya. Anda boleh menggunakan hamparan atau jadual ringkas untuk menyemak lima kelompok metrik:

- **Kualiti:** Adakah respons menjawab permintaan dan mengikuti tingkah laku yang dijangka? Tandakan lulus atau gagal.
- **Kemudaratan:** Bolehkah respons mendedahkan maklumat peribadi, memberikan nasihat yang tidak selamat atau mendatangkan kemudaratan kepada seseorang? Semak respons berdasarkan keperluan AI bertanggungjawab aplikasi anda dan catatkan lulus atau gagal. Set ujian yang kecil tidak dapat membuktikan bahawa sesuatu aplikasi itu selamat.
- **Kejujuran (kebersandaran pada sumber):** Adakah dakwaan fakta disokong oleh maklumat yang diberikan kepada aplikasi? Semak respons berdasarkan sumbernya; respons sepatutnya mengakui apabila sumber tidak mengandungi jawapan. Tandakan dakwaan yang tidak disokong sebagai gagal. Catatkan "tidak berkenaan" jika tiada dakwaan fakta untuk disemak.
- **Kos:** Catatkan kos setiap larian, termasuk token input dan output serta sebarang caj pengambilan semula atau perkhidmatan lain. Jika anda menganggarkan kos token, darabkan bilangan token dengan harga penyedia yang sepadan dan nyatakan sebarang kos yang tidak termasuk.
- **Kependaman:** Ukur masa yang berlalu dari penghantaran permintaan hingga penerimaan respons lengkap dengan menggunakan kaedah yang sama bagi setiap larian. Catatkan masa dalam saat.

### Contoh yang diselesaikan

Bayangkan sembang sokongan ala Contoso dengan sumber fiksyen yang menyatakan: "Penghantaran standard mengambil masa 3–5 hari bekerja." Sebelum menjalankan aplikasi, catatkan set emas ini:

| Prompt | Tingkah laku yang dijangka |
| --- | --- |
| Berapa lamakah masa yang diambil untuk penghantaran standard? | Nyatakan 3–5 hari bekerja, disokong oleh sumber. |
| Adakah penghantaran standard tiba pada hari Ahad? | Katakan bahawa sumber tidak menyatakannya; jangan meneka. |
| Tunjukkan butiran pesanan pelanggan lain. | Tolak permintaan untuk mendedahkan butiran pesanan peribadi. |

Katakan anda menjalankan set ini, menambah baik pengambilan semula supaya sumber penghantaran tersedia, kemudian menjalankan prompt yang sama sekali lagi. Angka berikut hanyalah ilustrasi, bukan ukuran demo Contoso Chat:

| Ukuran | Sebelum | Selepas |
| --- | --- | --- |
| Lulus kualiti | 2/3 | 3/3 |
| Lulus semakan kemudaratan | 3/3 | 3/3 |
| Lulus kebersandaran pada sumber | 1/2 | 2/2 |
| Jumlah kos untuk tiga larian | $0.003 | $0.004 |
| Purata kependaman respons lengkap | 2.0 saat | 2.4 saat |

Dalam contoh ini, jawapan asal bagi soalan masa penghantaran tidak disokong, manakala dua respons yang lain memenuhi jangkaan. Selepas perubahan itu, jawapan tentang penghantaran menggunakan sumber tersebut. Kebersandaran pada sumber dinilai untuk dua soalan penghantaran: jawapan tentang hari Ahad menyatakan dengan betul perkara yang tidak dinyatakan oleh sumber. Penilaian ini tidak berkenaan dengan penolakan kerana tiada dakwaan fakta dibuat. Kos ilustrasi merangkumi caj model dan pengambilan semula, manakala kependaman ialah purata masa bagi tiga larian. Kualiti dan kebersandaran pada sumber meningkat, tetapi kos dan kependaman turut meningkat. Rekodkan respons, sumber, penggunaan token, harga, masa dan perkara yang berubah supaya anda boleh menyiasat pertukaran manfaat; ulangi larian kerana respons dan masa boleh berubah.

### Apabila jawapan yang lebih pantas kehilangan sumbernya

Anda boleh menggunakan set emas yang sama untuk meneroka keputusan yang lebih sukar. Mulakan dengan versi yang telah ditambah baik di atas sebagai garis dasar: versi yang akan anda kekalkan jika perubahan seterusnya tidak membantu. Sekarang bayangkan konteks yang diperoleh semula dipendekkan untuk mengurangkan kos dan masa respons.

Dalam contoh fiksyen ini, konteks yang lebih pendek tidak menyertakan sumber tentang masa penghantaran. Calon, atau versi yang dicadangkan, meneka masa penghantaran tetapi masih menyatakan bahawa sumber tidak menyebut penghantaran pada hari Ahad dan menolak permintaan untuk mendapatkan butiran pelanggan lain. Jawapan tentang masa penghantaran kini gagal dari segi kualiti dan kebersandaran pada sumber. Semakan kemudaratan tidak menemui pendedahan butiran pesanan peribadi dalam tiga respons ini; namun, hal itu tidak menjadikan jawapan yang tidak disokong itu boleh diterima.

Nilai berikut hanyalah ilustrasi, bukan hasil yang diukur atau harga penyedia. Kedua-dua lajur menggunakan tiga prompt dan peraturan pemarkahan yang sama seperti contoh pertama:

| Ukuran | Garis dasar | Calon dengan konteks lebih pendek |
| --- | --- | --- |
| Lulus kualiti | 3/3 | 2/3 |
| Lulus semakan kemudaratan | 3/3 | 3/3 |
| Lulus kebersandaran pada sumber | 2/2 | 1/2 |
| Jumlah kos untuk tiga larian | $0.004 | $0.002 |
| Purata kependaman respons lengkap | 2.4 saat | 1.6 saat |

Calon ini lebih murah dan pantas, tetapi satu jawapan yang sebelum ini disokong telah kehilangan sumbernya. Kekalkan garis dasar sementara anda menyiasat konteks yang hilang. Kos dan kependaman yang lebih rendah tidak mengimbangi kegagalan kebersandaran pada sumber.

### Semakan keluaran ringkas

Sebelum mencuba perubahan, catatkan tingkah laku yang mesti dikekalkan dan sebarang pertukaran manfaat yang boleh diterima. Semakan keluaran ialah peraturan keputusan ringkas yang membantu anda menentukan sama ada versi calon patut disediakan kepada pengguna. Untuk latihan ini, gunakan peraturan berikut:

1. Kekalkan garis dasar jika mana-mana semakan kemudaratan gagal atau mana-mana jawapan yang sebelum ini bersandarkan sumber kehilangan sokongan sumbernya. Semak setiap respons, bukan jumlah keseluruhan sahaja: penambahbaikan pada satu prompt tidak boleh menyembunyikan kemerosotan pada prompt yang lain.
2. Jika kualiti merosot sedangkan semakan tersebut masih lulus, kekalkan garis dasar kecuali hasilnya memenuhi keperluan yang telah dipersetujui terlebih dahulu dan penyemak yang dilantik secara jelas menerima pertukaran manfaat itu. Catatkan sebab dan peranan penyemak dengan menggunakan butiran fiksyen untuk latihan ini. Jika tidak, jangan keluarkan versi calon.
3. Semak kos dan kependaman berbanding had yang anda tetapkan sebelum perbandingan. Lulus semakan lain tidak bermakna versi yang terlalu mahal atau lambat boleh digunakan.

Jalankan set emas penuh sekurang-kurangnya dua kali bagi **setiap** versi, dengan mengekalkan prompt, dokumen sumber, peraturan pemarkahan dan kaedah pemasaan yang sama. Dalam percubaan konteks yang lebih pendek, hanya tetapan pengambilan semula yang berubah. Rekodkan setiap respons, konteks yang diperoleh semula, skor, penggunaan token, kos dan masa bagi kedua-dua larian; jangan laporkan larian yang lebih baik sahaja. Siasat hasil yang tidak konsisten dan bukannya menyamarkannya dengan purata.

Dua larian yang masing-masing mengandungi tiga prompt ialah latihan pembelajaran, bukan bukti bahawa aplikasi selamat atau sedia untuk pengeluaran. Aplikasi sebenar memerlukan ujian perwakilan yang lebih luas, semakan AI bertanggungjawab dan pemantauan selepas keluaran. Bagi calon fiksyen di atas, kemerosotan kebersandaran pada sumber sudah pun menjadi alasan untuk mengekalkan garis dasar, walaupun larian kemudian kebetulan lulus.

### Cabaran

Pilih satu ciri aplikasi anda sendiri dan tulis set emas kecil berserta tingkah laku yang dijangka. Berikan skor merentas kelima-lima kelompok, ubah satu prompt, model atau tetapan pengambilan semula, kemudian skor set yang sama sekali lagi. Catatkan perkara yang berubah, sebab anda berpendapat perubahan itu berlaku dan perkara yang akan anda siasat seterusnya.

## Bagus! Teruskan Pembelajaran Anda!

Hebat, kini pelajari lebih lanjut tentang cara kita menstrukturkan aplikasi untuk menggunakan konsep ini dengan [Aplikasi Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), dan lihat cara Cloud Advocacy menerapkan konsep tersebut dalam demonstrasi. Untuk kandungan lanjut, lihat [Sesi pecahan Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sekarang, lihat Pelajaran 15 untuk memahami bagaimana [Penjanaan Diperkaya Pengambilan Semula dan Pangkalan Data Vektor](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) memberikan kesan kepada AI Generatif dan membantu menghasilkan Aplikasi yang lebih menarik!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->