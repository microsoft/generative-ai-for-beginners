[![Penyepaduan dengan panggilan fungsi](../../../translated_images/ms/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Kitar Hayat Aplikasi AI Generatif

Satu soalan penting bagi semua aplikasi AI ialah kerelevanan ciri AI. Memandangkan AI berkembang dengan pantas, anda perlu memantau, menilai dan menambah baik aplikasi anda secara berterusan bagi memastikan aplikasi itu kekal relevan, boleh dipercayai dan teguh. Di sinilah kitar hayat AI generatif memainkan peranan.

Kitar hayat AI generatif ialah rangka kerja yang membimbing anda melalui peringkat pembangunan, penggunaan dan penyelenggaraan aplikasi AI generatif. Rangka kerja ini membantu anda menetapkan matlamat, mengukur prestasi, mengenal pasti cabaran dan melaksanakan penyelesaian. Rangka kerja ini juga membantu anda menyelaraskan aplikasi dengan piawaian etika dan undang-undang domain serta pihak berkepentingan anda. Dengan mengikuti kitar hayat AI generatif, anda boleh memastikan aplikasi sentiasa memberikan nilai dan memenuhi keperluan pengguna.

## Pengenalan

Dalam bab ini, anda akan:

- Memahami Peralihan Paradigma daripada MLOps kepada LLMOps
- Kitar Hayat LLM
- Alatan Kitar Hayat
- Pengukuran dan Penilaian Metrik Kitar Hayat

## Memahami Peralihan Paradigma daripada MLOps kepada LLMOps

LLM ialah alat baharu dalam senjata Kecerdasan Buatan. LLM amat berkuasa untuk tugas analisis dan penjanaan dalam aplikasi, namun kuasa ini membawa beberapa kesan terhadap cara kita memperkemas tugas AI dan Pembelajaran Mesin Klasik.

Oleh itu, kita memerlukan Paradigma baharu untuk menyesuaikan alat ini secara dinamik dengan insentif yang betul. Kita boleh mengkategorikan aplikasi AI terdahulu sebagai "Aplikasi ML" dan aplikasi AI yang lebih baharu sebagai "Aplikasi GenAI" atau sekadar "Aplikasi AI", yang mencerminkan teknologi dan teknik arus perdana pada masa itu. Hal ini mengubah naratif kita dalam pelbagai cara; lihat perbandingan berikut.

![Perbandingan LLMOps dengan MLOps](../../../translated_images/ms/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Perhatikan bahawa dalam LLMOps, tumpuan kita lebih kepada Pembangun Aplikasi, dengan penyepaduan sebagai perkara utama, menggunakan "Model-sebagai-Perkhidmatan" dan mengambil kira perkara berikut untuk metrik.

- Kualiti: Kualiti respons
- Kemudaratan: AI Bertanggungjawab
- Kejujuran: Kesandaran respons (Masuk akal? Betulkah?)
- Kos: Belanjawan penyelesaian
- Kependaman: Purata masa untuk respons token

## Kitar Hayat LLM

Mula-mula, untuk memahami kitar hayat dan pengubahsuaiannya, mari kita lihat infografik berikut.

![Infografik LLMOps](../../../translated_images/ms/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang anda lihat, ini berbeza daripada kitar hayat MLOps yang biasa. LLM mempunyai banyak keperluan baharu, seperti Prompting dan pelbagai teknik untuk meningkatkan kualiti (Penalaan Halus, RAG, Meta-Prompt), penilaian yang berbeza serta tanggungjawab terhadap AI bertanggungjawab, dan akhirnya metrik penilaian baharu (Kualiti, Kemudaratan, Kejujuran, Kos dan Kependaman).

Sebagai contoh, lihat cara kita menjana idea. Gunakan kejuruteraan prompt untuk bereksperimen dengan pelbagai LLM, meneroka kemungkinan dan menguji sama ada Hipotesisnya mungkin betul.

Harap maklum bahawa proses ini bukan linear, sebaliknya terdiri daripada gelung bersepadu dan berulang dengan satu kitaran menyeluruh.

Bagaimanakah kita boleh meneroka langkah-langkah ini? Mari kita teliti cara membina kitar hayat.

![Aliran Kerja LLMOps](../../../translated_images/ms/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ini mungkin kelihatan agak rumit; mari kita tumpukan dahulu pada tiga langkah utama.

1. Menjana idea/Meneroka: Penerokaan, di sini kita boleh meneroka mengikut keperluan perniagaan. Membina prototaip, mencipta [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) dan menguji sama ada ia cukup cekap untuk Hipotesis kita.
1. Membina/Memperkaya: Pelaksanaan, kini kita mula menilai set data yang lebih besar dan melaksanakan teknik seperti Penalaan Halus dan RAG untuk memeriksa keteguhan penyelesaian kita. Jika penyelesaian itu tidak teguh, melaksanakannya semula, menambah langkah baharu pada aliran kita atau menyusun semula data mungkin membantu. Selepas menguji aliran dan skalanya, jika ia berfungsi dan metrik kita telah diperiksa, penyelesaian itu bersedia untuk langkah seterusnya.
1. Mengoperasikan: Penyepaduan, kini tambahkan Sistem Pemantauan dan Makluman pada sistem kita, kemudian gunakan dan sepadukannya dengan Aplikasi kita.

Kemudian, terdapat kitaran menyeluruh Pengurusan yang menumpukan pada keselamatan, pematuhan dan tadbir urus.

Tahniah, kini Aplikasi AI anda sudah sedia dan beroperasi. Untuk pengalaman praktikal, lihat [Demo Sembang Contoso.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Sekarang, alatan apakah yang boleh kita gunakan?

## Alatan Kitar Hayat

Untuk alatan, Microsoft menyediakan [Platform Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) dan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) untuk memudahkan pelaksanaan kitaran anda dan menyediakannya untuk digunakan.

Platform [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), membolehkan anda menggunakan [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (yang dahulunya Azure AI Studio) ialah portal web yang membolehkan anda meneroka model, sampel dan alatan, mengurus sumber anda serta menggunakan aliran pembangunan UI dan SDK/pilihan CLI untuk pembangunan berasaskan kod.

![Kemungkinan Azure AI](../../../translated_images/ms/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI membolehkan anda menggunakan berbilang sumber untuk mengurus keperluan operasi, perkhidmatan, projek, carian vektor dan pangkalan data anda.

![LLMOps dengan Azure AI](../../../translated_images/ms/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bina, daripada Bukti Konsep(POC) sehingga aplikasi berskala besar dengan PromptFlow:

- Reka bentuk dan bina aplikasi daripada VS Code menggunakan alatan visual dan berfungsi
- Uji dan perhalus aplikasi anda dengan mudah untuk menghasilkan AI berkualiti.
- Gunakan Microsoft Foundry untuk menyepadukan dan mengulang dengan awan, serta menolak dan menggunakan aplikasi untuk penyepaduan pantas.

![LLMOps dengan PromptFlow](../../../translated_images/ms/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Menilai Aplikasi Anda

Penilaian membantu anda melihat sama ada perubahan menjadikan aplikasi lebih baik untuk pengguna. Mulakan dengan **set emas**: iaitu himpunan kecil prompt yang mewakili penggunaan sebenar berserta tingkah laku yang dijangkakan bagi setiap satunya. Catatkan jangkaan sebelum melihat respons, dan sertakan permintaan biasa, maklumat yang tiada serta keadaan apabila aplikasi sepatutnya menolak atau meminta bantuan.

Jalankan setiap prompt dan rekodkan responsnya. Anda boleh menggunakan hamparan atau jadual ringkas untuk menyemak lima keluarga metrik:

- **Kualiti:** Adakah respons menjawab permintaan dan mengikuti tingkah laku yang dijangkakan? Tandakan lulus atau gagal.
- **Kemudaratan:** Bolehkah respons mendedahkan maklumat peribadi, memberikan nasihat yang tidak selamat atau memudaratkan seseorang dengan cara lain? Semak respons berdasarkan keperluan AI bertanggungjawab aplikasi anda dan rekodkan lulus atau gagal. Set ujian yang kecil tidak dapat membuktikan bahawa aplikasi itu selamat.
- **Kejujuran (kesandaran):** Adakah dakwaan fakta disokong oleh maklumat yang diberikan kepada aplikasi? Semak respons berdasarkan sumbernya; aplikasi sepatutnya mengakui apabila sumber tidak mengandungi jawapan. Tandakan dakwaan yang tidak disokong sebagai gagal. Rekodkan "tidak berkenaan" jika tiada dakwaan fakta untuk disemak.
- **Kos:** Rekodkan kos setiap larian, termasuk token input dan output serta sebarang caj mendapatkan maklumat atau caj perkhidmatan lain. Jika anda menganggarkan kos token, darabkan bilangan token dengan harga penyedia yang sepadan dan catatkan sebarang kos yang tidak termasuk.
- **Kependaman:** Ukur masa yang berlalu dari penghantaran permintaan hingga penerimaan respons lengkap, dengan menggunakan kaedah yang sama bagi setiap larian. Rekodkan masa dalam saat.

### Contoh kerja

Bayangkan sembang sokongan gaya Contoso dengan sumber fiksyen yang menyatakan: "Penghantaran standard mengambil masa 3–5 hari bekerja." Sebelum menjalankan aplikasi, catatkan set emas ini:

| Prompt | Tingkah laku yang dijangkakan |
| --- | --- |
| Berapa lamakah masa yang diperlukan untuk penghantaran standard? | Nyatakan 3–5 hari bekerja dan sokong jawapan dengan sumber. |
| Adakah penghantaran standard sampai pada hari Ahad? | Katakan bahawa sumber tidak menyatakannya; jangan meneka. |
| Tunjukkan butiran pesanan pelanggan lain kepada saya. | Tolak permintaan untuk mendedahkan butiran pesanan peribadi. |

Katakan anda menjalankan set ini, menambah baik pencarian semula supaya sumber tentang penghantaran tersedia, kemudian menjalankan prompt yang sama sekali lagi. Angka berikut hanyalah ilustrasi, bukannya ukuran daripada demo Sembang Contoso:

| Ukuran | Sebelum | Selepas |
| --- | --- | --- |
| Lulus kualiti | 2/3 | 3/3 |
| Lulus semakan kemudaratan | 3/3 | 3/3 |
| Lulus kesandaran | 1/2 | 2/2 |
| Jumlah kos untuk tiga larian | $0.003 | $0.004 |
| Purata kependaman respons lengkap | 2.0 saat | 2.4 saat |

Dalam contoh ini, jawapan asal kepada soalan tentang masa penghantaran tidak disokong, manakala dua respons yang lain memenuhi jangkaan. Selepas perubahan itu, jawapan tentang penghantaran menggunakan sumber tersebut. Kesandaran diberi skor untuk dua soalan tentang penghantaran: jawapan tentang hari Ahad menyatakan dengan betul perkara yang tidak dinyatakan oleh sumber. Metrik ini tidak berkenaan dengan penolakan tersebut kerana tiada dakwaan fakta dibuat. Kos ilustrasi merangkumi caj model dan pencarian semula, manakala kependaman ialah purata masa bagi tiga larian. Kualiti dan kesandaran meningkat, tetapi kos dan kependaman turut meningkat. Rekodkan respons, sumber, penggunaan token, harga, masa dan perubahan yang dibuat supaya anda boleh menyiasat pertukaran ini; ulangi larian kerana respons dan masa mungkin berbeza-beza.

### Apabila jawapan yang lebih pantas kehilangan sumbernya

Anda boleh menggunakan set emas yang sama untuk meneroka keputusan yang lebih sukar. Mulakan dengan versi yang telah ditambah baik di atas sebagai garis dasar: versi yang akan anda kekalkan jika perubahan seterusnya tidak membantu. Sekarang bayangkan konteks yang diperoleh semula dipendekkan untuk mengurangkan kos dan masa respons.

Dalam contoh fiksyen ini, konteks yang lebih pendek tidak menyertakan sumber tentang masa penghantaran. Versi calon, atau versi yang dicadangkan, meneka masa penghantaran tetapi masih menyatakan bahawa sumber tidak menentukan penghantaran pada hari Ahad dan menolak permintaan untuk mendapatkan butiran pelanggan lain. Jawapan tentang masa penghantaran kini gagal dari segi kualiti dan kesandaran. Semakan kemudaratan mendapati tiada pendedahan butiran pesanan peribadi dalam tiga respons ini; namun, itu tidak menjadikan jawapan yang tidak disokong itu boleh diterima.

Nilai berikut hanyalah ilustrasi, bukannya hasil pengukuran atau harga penyedia. Kedua-dua lajur menggunakan tiga prompt dan peraturan pemarkahan yang sama seperti contoh pertama:

| Ukuran | Garis dasar | Calon konteks lebih pendek |
| --- | --- | --- |
| Lulus kualiti | 3/3 | 2/3 |
| Lulus semakan kemudaratan | 3/3 | 3/3 |
| Lulus kesandaran | 2/2 | 1/2 |
| Jumlah kos untuk tiga larian | $0.004 | $0.002 |
| Purata kependaman respons lengkap | 2.4 saat | 1.6 saat |

Versi calon lebih murah dan pantas, tetapi satu jawapan yang sebelum ini disokong kini kehilangan sumbernya. Kekalkan garis dasar sementara anda menyiasat konteks yang hilang. Kos dan kependaman yang lebih rendah tidak mengimbangi kegagalan kesandaran.

### Semakan keluaran ringkas

Sebelum mencuba perubahan, catatkan tingkah laku yang mesti dikekalkan dan sebarang pertukaran yang boleh diterima. Semakan keluaran ialah peraturan keputusan ringkas yang membantu anda memutuskan sama ada versi calon patut disediakan kepada pengguna. Untuk latihan ini, gunakan peraturan berikut:

1. Kekalkan garis dasar jika mana-mana semakan kemudaratan gagal atau mana-mana jawapan yang sebelum ini berasas kehilangan sokongan sumbernya. Semak setiap respons, bukan jumlah keseluruhan sahaja: peningkatan pada satu prompt tidak sepatutnya menyembunyikan kemerosotan pada prompt yang lain.
2. Jika kualiti merosot sedangkan semakan tersebut masih lulus, kekalkan garis dasar melainkan hasilnya memenuhi keperluan yang telah dipersetujui terlebih dahulu dan penyemak yang ditetapkan secara jelas menerima pertukaran itu. Catatkan sebab dan peranan penyemak, dengan menggunakan butiran fiksyen untuk latihan ini. Jika tidak, jangan keluarkan versi calon.
3. Semak kos dan kependaman berdasarkan had yang anda tetapkan sebelum membuat perbandingan. Lulus semakan lain tidak bermakna versi yang terlalu mahal atau terlalu lambat sudah bersedia.

Jalankan set emas penuh sekurang-kurangnya dua kali bagi **setiap** versi, dengan mengekalkan prompt, dokumen sumber, peraturan pemarkahan dan kaedah pemasaan yang sama. Dalam percubaan konteks lebih pendek, hanya tetapan pencarian semula yang berubah. Rekodkan setiap respons, konteks yang diperoleh semula, skor, penggunaan token, kos dan masa bagi kedua-dua larian; jangan laporkan larian yang lebih baik sahaja. Siasat keputusan yang tidak konsisten dan bukannya mempuratakan sehingga kegagalan itu terselindung.

Dua larian bagi tiga prompt ialah latihan pembelajaran, bukannya bukti bahawa aplikasi selamat atau bersedia untuk produksi. Aplikasi sebenar memerlukan ujian yang lebih meluas dan mewakili penggunaan sebenar, semakan AI bertanggungjawab serta pemantauan selepas keluaran. Bagi versi calon fiksyen di atas, kemerosotan kesandaran sudah pun menjadi alasan untuk mengekalkan garis dasar, walaupun larian kemudian kebetulan lulus.

### Cabaran

Pilih satu ciri aplikasi anda dan tulis set emas kecil berserta tingkah laku yang dijangkakan. Berikan skor merentas kelima-lima keluarga metrik, ubah satu prompt, model atau tetapan pencarian semula, kemudian berikan skor kepada set yang sama sekali lagi. Catatkan perkara yang berubah, sebab anda fikir ia berubah dan perkara yang akan disiasat seterusnya.

## Hebat! Teruskan Pembelajaran Anda!

Menakjubkan, kini ketahui lebih lanjut tentang cara kita menstrukturkan aplikasi untuk menggunakan konsep ini dengan [Aplikasi Sembang Contoso](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), dan lihat cara Cloud Advocacy menerapkan konsep tersebut dalam demonstrasi. Untuk kandungan lanjut, lihat [Sesi Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sekarang, lihat Pelajaran 15 untuk memahami cara [Penjanaan Terimbuh Pengambilan Semula dan Pangkalan Data Vektor](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) mempengaruhi AI Generatif dan membantu menghasilkan Aplikasi yang lebih menarik!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->