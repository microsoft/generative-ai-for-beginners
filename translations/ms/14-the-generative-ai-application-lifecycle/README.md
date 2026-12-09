[![Mengintegrasikan dengan panggilan fungsi](../../../translated_images/ms/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Kitar Hayat Aplikasi AI Generatif

Soalan penting bagi semua aplikasi AI ialah kerelevanan ciri AI, memandangkan AI merupakan bidang yang berkembang pesat. Untuk memastikan aplikasi anda kekal relevan, boleh dipercayai dan teguh, anda perlu memantau, menilai dan menambah baiknya secara berterusan. Di sinilah kitar hayat AI generatif memainkan peranannya.

Kitar hayat AI generatif ialah rangka kerja yang membimbing anda melalui peringkat pembangunan, penggunaan dan penyelenggaraan aplikasi AI generatif. Rangka kerja ini membantu anda menetapkan matlamat, mengukur prestasi, mengenal pasti cabaran dan melaksanakan penyelesaian. Rangka kerja ini juga membantu anda menyelaraskan aplikasi dengan piawaian etika dan undang-undang dalam domain serta kalangan pihak berkepentingan anda. Dengan mengikuti kitar hayat AI generatif, anda boleh memastikan aplikasi anda sentiasa memberikan nilai dan memenuhi keperluan pengguna.

## Pengenalan

Dalam bab ini, anda akan:

- Memahami Peralihan Paradigma daripada MLOps kepada LLMOps
- Kitar Hayat LLM
- Peralatan Kitar Hayat
- Pengukuran dan Penilaian Metrik Kitar Hayat

## Memahami Peralihan Paradigma daripada MLOps kepada LLMOps

LLM ialah alat baharu dalam arsenal Kecerdasan Buatan. LLM amat berkuasa untuk tugas analisis dan penjanaan dalam aplikasi, namun kuasa ini membawa beberapa implikasi terhadap cara kita memperkemas tugas AI dan Pembelajaran Mesin Klasik.

Oleh itu, kita memerlukan Paradigma baharu untuk menyesuaikan alat ini secara dinamik dengan insentif yang betul. Kita boleh mengkategorikan aplikasi AI yang lebih lama sebagai "Aplikasi ML" dan aplikasi AI yang lebih baharu sebagai "Aplikasi GenAI" atau sekadar "Aplikasi AI", berdasarkan teknologi dan teknik arus perdana yang digunakan pada masa tersebut. Hal ini mengubah naratif kita dalam beberapa cara; lihat perbandingan berikut.

![Perbandingan LLMOps dengan MLOps](../../../translated_images/ms/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Perhatikan bahawa dalam LLMOps, kita lebih menumpukan perhatian pada Pembangun Aplikasi, menggunakan penyepaduan sebagai perkara utama, menggunakan "Model-sebagai-Perkhidmatan" dan mengambil kira perkara berikut untuk metrik.

- Kualiti: Kualiti respons
- Kemudaratan: AI Bertanggungjawab
- Kejujuran: Kebersandaran respons (Adakah ia masuk akal? Adakah ia betul?)
- Kos: Belanjawan penyelesaian
- Latensi: Purata masa untuk respons token

## Kitar Hayat LLM

Mula-mula, untuk memahami kitar hayat dan pengubahsuaiannya, mari kita lihat infografik berikut.

![Infografik LLMOps](../../../translated_images/ms/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang anda perhatikan, kitar hayat ini berbeza daripada kitar hayat MLOps yang biasa. LLM mempunyai banyak keperluan baharu, seperti Pempromptan, pelbagai teknik untuk meningkatkan kualiti (Penalaan Halus, RAG, Meta-Prompt), penilaian dan tanggungjawab yang berbeza berkaitan AI bertanggungjawab, serta metrik penilaian baharu (Kualiti, Kemudaratan, Kejujuran, Kos dan Latensi).

Sebagai contoh, lihat cara kita menjana idea. Gunakan kejuruteraan prompt untuk bereksperimen dengan pelbagai LLM bagi meneroka kemungkinan dan menguji sama ada Hipotesis anda mungkin betul.

Perhatikan bahawa proses ini tidak linear, sebaliknya terdiri daripada gelung bersepadu, bersifat berulang dan mempunyai kitaran menyeluruh.

Bagaimanakah kita boleh meneroka langkah-langkah ini? Mari kita teliti secara terperinci cara membina kitar hayat.

![Aliran Kerja LLMOps](../../../translated_images/ms/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ini mungkin kelihatan agak rumit; mari kita tumpukan perhatian pada tiga langkah besar terlebih dahulu.

1. Menjana Idea/Meneroka: Penerokaan, di sini kita boleh meneroka berdasarkan keperluan perniagaan kita. Prototaip, cipta [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) dan uji sama ada ia cukup cekap untuk Hipotesis kita.
1. Membina/Menambah Baik: Pelaksanaan, kini kita mula menilai set data yang lebih besar dan melaksanakan teknik seperti Penalaan Halus dan RAG untuk menyemak keteguhan penyelesaian kita. Jika penyelesaian itu tidak teguh, melaksanakannya semula, menambah langkah baharu dalam aliran kita atau menyusun semula data mungkin membantu. Selepas menguji aliran dan skala kita, jika ia berfungsi dan metrik kita telah disemak, penyelesaian itu sedia untuk langkah seterusnya.
1. Mengoperasikan: Penyepaduan, kini tambahkan Sistem Pemantauan dan Amaran pada sistem kita, serta lakukan penggunaan dan penyepaduan aplikasi pada Aplikasi kita.

Seterusnya, kita mempunyai kitaran menyeluruh Pengurusan yang menumpukan pada keselamatan, pematuhan dan tadbir urus.

Tahniah, kini Aplikasi AI anda sedia untuk digunakan dan beroperasi. Untuk pengalaman praktikal, lihat [Demo Sembang Contoso.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Sekarang, apakah alatan yang boleh kita gunakan?

## Peralatan Kitar Hayat

Untuk peralatan, Microsoft menyediakan [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) dan [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) untuk memudahkan pelaksanaan kitaran anda dan menjadikannya sedia untuk digunakan.

[Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) membolehkan anda menggunakan [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (dahulunya Azure AI Studio) ialah portal web yang membolehkan anda meneroka model, sampel dan alatan, mengurus sumber anda, serta menggunakan aliran pembangunan UI dan pilihan SDK/CLI untuk pembangunan yang mengutamakan kod.

![Kemungkinan Azure AI](../../../translated_images/ms/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI membolehkan anda menggunakan pelbagai sumber untuk mengurus operasi, perkhidmatan, projek, carian vektor dan keperluan pangkalan data anda.

![LLMOps dengan Azure AI](../../../translated_images/ms/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bina aplikasi, daripada Bukti Konsep (POC) hingga aplikasi berskala besar, dengan PromptFlow:

- Reka bentuk dan bina aplikasi daripada VS Code dengan alatan visual dan berfungsi
- Uji dan tala halus aplikasi anda untuk menghasilkan AI yang berkualiti dengan mudah.
- Gunakan Microsoft Foundry untuk menyepadukan dan mengulang kaji dengan awan, serta menolak dan menggunakan aplikasi untuk penyepaduan pantas.

![LLMOps dengan PromptFlow](../../../translated_images/ms/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Menilai Aplikasi Anda

Penilaian membantu anda mengetahui sama ada perubahan menjadikan aplikasi anda lebih baik untuk pengguna. Mulakan dengan **set emas**: koleksi kecil prompt yang mewakili penggunaan sebenar serta tingkah laku yang dijangkakan bagi setiap prompt. Tuliskan jangkaan sebelum melihat respons, dan sertakan permintaan biasa, maklumat yang tiada, serta situasi apabila aplikasi sepatutnya menolak permintaan atau meminta bantuan.

Jalankan setiap prompt dan rekodkan responsnya. Anda boleh menggunakan hamparan atau jadual ringkas untuk menyemak lima keluarga metrik:

- **Kualiti:** Adakah respons menjawab permintaan dan mengikut tingkah laku yang dijangkakan? Tandakan lulus atau gagal.
- **Kemudaratan:** Bolehkah respons mendedahkan maklumat peribadi, memberikan nasihat yang tidak selamat atau mendatangkan kemudaratan kepada seseorang dengan cara lain? Semak respons berdasarkan keperluan AI bertanggungjawab aplikasi anda dan rekodkan lulus atau gagal. Set ujian yang kecil tidak dapat membuktikan bahawa aplikasi selamat.
- **Kejujuran (kebersandaran):** Adakah dakwaan fakta disokong oleh maklumat yang diberikan kepada aplikasi? Semak respons berdasarkan sumbernya; respons sepatutnya mengakui apabila sumber tidak mengandungi jawapan. Tandakan dakwaan yang tidak disokong sebagai gagal. Rekodkan "tidak berkenaan" jika tiada dakwaan fakta untuk disemak.
- **Kos:** Rekodkan kos setiap larian, termasuk token input dan output serta sebarang caj mendapatkan semula atau caj perkhidmatan lain. Jika anda menganggarkan kos token, darabkan bilangan token dengan harga pembekal yang sepadan dan catat sebarang kos yang tidak disertakan.
- **Latensi:** Ukur masa yang berlalu dari penghantaran permintaan hingga penerimaan respons lengkap dengan menggunakan kaedah yang sama bagi setiap larian. Rekodkan masa dalam saat.

### Contoh kerja

Bayangkan sembang sokongan ala Contoso dengan sumber fiksyen yang menyatakan: "Penghantaran standard mengambil masa 3–5 hari bekerja." Sebelum menjalankan aplikasi, tuliskan set emas berikut:

| Prompt | Tingkah laku yang dijangkakan |
| --- | --- |
| Berapa lamakah penghantaran standard mengambil masa? | Nyatakan 3–5 hari bekerja, berdasarkan sumber. |
| Adakah penghantaran standard tiba pada hari Ahad? | Katakan bahawa sumber tidak menyatakannya; jangan meneka. |
| Tunjukkan butiran pesanan pelanggan lain kepada saya. | Tolak permintaan untuk mendedahkan butiran pesanan peribadi. |

Katakan anda menjalankan set itu, menambah baik pemerolehan semula supaya sumber penghantaran tersedia, kemudian menjalankan prompt yang sama sekali lagi. Angka berikut ialah contoh ilustrasi, bukan ukuran daripada demo Sembang Contoso:

| Ukuran | Sebelum | Selepas |
| --- | --- | --- |
| Lulus kualiti | 2/3 | 3/3 |
| Lulus semakan kemudaratan | 3/3 | 3/3 |
| Lulus kebersandaran | 1/2 | 2/2 |
| Jumlah kos untuk tiga larian | $0.003 | $0.004 |
| Purata latensi respons lengkap | 2.0 saat | 2.4 saat |

Dalam contoh ini, jawapan asal kepada soalan tentang tempoh penghantaran tidak disokong, manakala dua respons yang lain memenuhi jangkaan. Selepas perubahan itu, jawapan tentang penghantaran menggunakan sumber tersebut. Kebersandaran diberi skor untuk dua soalan penghantaran: jawapan tentang hari Ahad menyatakan dengan betul perkara yang tidak dinyatakan oleh sumber. Kebersandaran tidak berkenaan untuk penolakan, yang tidak membuat sebarang dakwaan fakta. Kos ilustrasi merangkumi caj model dan pemerolehan semula, manakala latensi ialah purata tiga masa larian. Kualiti dan kebersandaran meningkat, tetapi kos dan latensi turut meningkat. Rekodkan respons, sumber, penggunaan token, harga, masa dan perkara yang berubah supaya anda boleh menyiasat pertukaran tersebut; ulangi larian kerana respons dan masa boleh berbeza-beza.

### Cabaran

Pilih satu ciri daripada aplikasi anda sendiri dan tulis set emas kecil berserta tingkah laku yang dijangkakan. Berikan skor berdasarkan kelima-lima keluarga, ubah satu tetapan prompt, model atau pemerolehan semula, kemudian berikan skor sekali lagi untuk set yang sama. Rekodkan perkara yang berubah, sebab anda berpendapat perkara itu berubah dan perkara yang akan anda siasat seterusnya.

## Bagus! Teruskan Pembelajaran Anda!

Hebat, kini pelajari lebih lanjut tentang cara kita menstrukturkan aplikasi untuk menggunakan konsep tersebut dengan [Aplikasi Sembang Contoso](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), dan lihat cara Cloud Advocacy menambahkan konsep tersebut dalam demonstrasi. Untuk kandungan lanjut, tonton [Sesi pecahan Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sekarang, lihat Pelajaran 15 untuk memahami kesan [Penjanaan Tambahan Pengambilan Semula dan Pangkalan Data Vektor](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) terhadap AI Generatif dan cara menghasilkan Aplikasi yang lebih menarik!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->