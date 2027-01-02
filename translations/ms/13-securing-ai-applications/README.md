# Melindungi Aplikasi AI Generatif Anda

[![Melindungi Aplikasi AI Generatif Anda](../../../translated_images/ms/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Pengenalan

Pelajaran ini akan merangkumi:

- Keselamatan dalam konteks sistem AI.
- Risiko dan ancaman lazim terhadap sistem AI.
- Kaedah dan pertimbangan untuk melindungi sistem AI.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan memahami:

- Ancaman dan risiko terhadap sistem AI.
- Kaedah dan amalan lazim untuk melindungi sistem AI.
- Cara melaksanakan pengujian keselamatan dapat mencegah hasil yang tidak dijangka dan hakisan kepercayaan pengguna.

## Apakah maksud keselamatan dalam konteks AI generatif?

Memandangkan teknologi Kecerdasan Buatan (AI) dan Pembelajaran Mesin (ML) semakin membentuk kehidupan kita, adalah penting untuk melindungi bukan sahaja data pelanggan tetapi juga sistem AI itu sendiri. AI/ML semakin banyak digunakan untuk menyokong proses membuat keputusan bernilai tinggi dalam industri yang keputusan yang salah boleh mengakibatkan akibat yang serius.

Berikut ialah perkara utama yang perlu dipertimbangkan:

- **Kesan AI/ML**: AI/ML memberikan kesan yang ketara terhadap kehidupan seharian, maka perlindungan terhadapnya menjadi penting.
- **Cabaran Keselamatan**: Kesan AI/ML memerlukan perhatian sewajarnya untuk menangani keperluan melindungi produk berasaskan AI daripada serangan canggih, sama ada oleh pengacau atau kumpulan terancang.
- **Masalah Strategik**: Industri teknologi mesti menangani cabaran strategik secara proaktif bagi memastikan keselamatan pelanggan dan keselamatan data untuk jangka panjang.

Selain itu, model Pembelajaran Mesin sebahagian besarnya tidak dapat membezakan antara input berniat jahat dengan data anomali yang tidak berbahaya. Sebahagian besar data latihan diperoleh daripada set data awam yang tidak dipilih susun atau disederhanakan, yang terbuka kepada sumbangan pihak ketiga. Penyerang tidak perlu menceroboh set data jika mereka bebas menyumbang kepadanya. Lama-kelamaan, data berniat jahat dengan keyakinan rendah menjadi data dipercayai dengan keyakinan tinggi, jika struktur data/dan pemformatannya kekal betul.

Inilah sebabnya integriti dan perlindungan stor data yang digunakan oleh model anda untuk membuat keputusan amat penting untuk dipastikan.

## Memahami ancaman dan risiko AI

Dalam konteks AI dan sistem berkaitan, keracunan data merupakan ancaman keselamatan paling ketara pada hari ini. Keracunan data berlaku apabila seseorang sengaja mengubah maklumat yang digunakan untuk melatih AI, lalu menyebabkan AI membuat kesilapan. Hal ini berlaku kerana tiada kaedah pengesanan dan pengurangan risiko yang piawai, di samping kebergantungan kita pada set data awam yang tidak dipercayai atau tidak dipilih susun untuk latihan. Untuk mengekalkan integriti data dan mencegah proses latihan yang cacat, asal usul dan jejak data anda amat penting untuk dijejaki. Jika tidak, pepatah lama “sampah masuk, sampah keluar” tetap terpakai, lalu menjejaskan prestasi model.

Berikut ialah contoh cara keracunan data boleh menjejaskan model anda:

1. **Pembalikan Label**: Dalam tugasan pengelasan binari, pihak lawan sengaja membalikkan label bagi sebahagian kecil data latihan. Contohnya, sampel yang tidak berbahaya dilabel sebagai berniat jahat, lalu menyebabkan model mempelajari perkaitan yang salah.\
   **Contoh**: Penapis spam tersalah mengelaskan e-mel yang sah sebagai spam akibat label yang dimanipulasi.
2. **Keracunan Ciri**: Penyerang mengubah ciri dalam data latihan secara halus untuk memperkenalkan bias atau mengelirukan model.\
   **Contoh**: Menambahkan kata kunci yang tidak berkaitan pada perihalan produk untuk memanipulasi sistem pengesyoran.
3. **Suntikan Data**: Menyuntik data berniat jahat ke dalam set latihan untuk mempengaruhi tingkah laku model.\
   **Contoh**: Memperkenalkan ulasan pengguna palsu untuk memesongkan hasil analisis sentimen.
4. **Serangan Pintu Belakang**: Pihak lawan menyisipkan corak tersembunyi (pintu belakang) ke dalam data latihan. Model belajar mengenali corak ini lalu bertindak secara berniat jahat apabila dicetuskan.\
   **Contoh**: Sistem pengecaman wajah yang dilatih dengan imej berpintu belakang sehingga tersalah mengenal pasti seseorang tertentu.

MITRE Corporation telah mencipta [ATLAS (Landskap Ancaman Bermusuhan untuk Sistem Kecerdasan Buatan)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), pangkalan pengetahuan tentang taktik dan teknik yang digunakan oleh pihak lawan dalam serangan dunia sebenar terhadap sistem AI.

> Bilangan kerentanan dalam sistem berdaya AI semakin meningkat, kerana penerapan AI memperluas permukaan serangan sistem sedia ada melebihi serangan siber tradisional. Kami membangunkan ATLAS untuk meningkatkan kesedaran tentang kerentanan unik dan berkembang ini, ketika komuniti global semakin menerapkan AI dalam pelbagai sistem. ATLAS dimodelkan berdasarkan rangka kerja MITRE ATT&CK® dan taktik, teknik serta prosedurnya (TTP) melengkapi yang terdapat dalam ATT&CK.

Sama seperti rangka kerja MITRE ATT&CK® yang digunakan secara meluas dalam keselamatan siber tradisional untuk merancang senario simulasi ancaman lanjutan, ATLAS menyediakan set TTP yang mudah dicari dan dapat membantu memahami serta membuat persediaan yang lebih baik untuk mempertahankan diri daripada serangan baharu.

Selain itu, Open Web Application Security Project (OWASP) telah menghasilkan “[senarai 10 Teratas](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)” tentang kerentanan paling kritikal yang ditemukan dalam aplikasi yang menggunakan LLM. Senarai ini mengetengahkan risiko ancaman seperti keracunan data yang disebut tadi, serta ancaman lain seperti:

- **Suntikan Gesaan**: teknik yang digunakan penyerang untuk memanipulasi Model Bahasa Besar (LLM) melalui input yang direka dengan teliti, menyebabkan model berkelakuan di luar tujuan asalnya.
- **Kerentanan Rantaian Bekalan**: Komponen dan perisian yang membentuk aplikasi yang digunakan oleh LLM, seperti modul Python atau set data luaran, juga boleh dikompromi sehingga mengakibatkan hasil yang tidak dijangka, bias yang diperkenalkan dan juga kerentanan dalam infrastruktur asas.
- **Kebergantungan Berlebihan**: LLM boleh melakukan kesilapan dan cenderung berhalusinasi, lalu memberikan hasil yang tidak tepat atau tidak selamat. Dalam beberapa keadaan yang didokumenkan, orang ramai menerima hasil tersebut bulat-bulat sehingga membawa kepada akibat negatif yang tidak disengajakan di dunia nyata.

Rod Trent, Microsoft Cloud Advocate, telah menulis e-buku percuma, [Mesti Pelajari Keselamatan AI](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), yang mendalami ancaman AI baharu ini dan ancaman lain serta memberikan panduan menyeluruh tentang cara terbaik menangani senario ini.

## Pengujian Keselamatan untuk Sistem AI dan LLM

Kecerdasan buatan (AI) sedang mengubah pelbagai bidang dan industri, menawarkan kemungkinan dan manfaat baharu kepada masyarakat. Namun, AI juga menimbulkan cabaran dan risiko yang ketara, seperti privasi data, bias, kekurangan kebolehjelasan dan kemungkinan penyalahgunaan. Oleh itu, penting untuk memastikan sistem AI selamat dan bertanggungjawab, iaitu mematuhi piawaian etika dan undang-undang serta boleh dipercayai oleh pengguna dan pihak berkepentingan.

Pengujian keselamatan ialah proses menilai keselamatan sistem AI atau LLM dengan mengenal pasti dan mengeksploitasi kerentanannya. Pengujian ini boleh dilakukan oleh pembangun, pengguna atau juruaudit pihak ketiga, bergantung pada tujuan dan skop pengujian. Antara kaedah pengujian keselamatan yang paling lazim untuk sistem AI dan LLM ialah:

- **Pembersihan data**: Ini ialah proses membuang atau menyamarkan maklumat sensitif atau peribadi daripada data latihan atau input sistem AI atau LLM. Pembersihan data dapat membantu mencegah kebocoran data dan manipulasi berniat jahat dengan mengurangkan pendedahan data sulit atau peribadi.
- **Pengujian adversarial**: Ini ialah proses menjana dan menggunakan contoh adversarial pada input atau output sistem AI atau LLM untuk menilai keteguhan dan daya tahannya terhadap serangan adversarial. Pengujian adversarial dapat membantu mengenal pasti dan mengurangkan kerentanan serta kelemahan sistem AI atau LLM yang mungkin dieksploitasi oleh penyerang.
- **Pengesahan model**: Ini ialah proses mengesahkan ketepatan dan kelengkapan parameter atau seni bina model sistem AI atau LLM. Pengesahan model dapat membantu mengesan dan mencegah pencurian model dengan memastikan model dilindungi dan disahkan.
- **Pengesahan output**: Ini ialah proses mengesahkan kualiti dan kebolehpercayaan output sistem AI atau LLM. Pengesahan output dapat membantu mengesan dan membetulkan manipulasi berniat jahat dengan memastikan output konsisten dan tepat.

OpenAI, peneraju dalam sistem AI, telah menyediakan satu siri _penilaian keselamatan_ sebagai sebahagian daripada inisiatif rangkaian pasukan merah mereka, yang bertujuan menguji output sistem AI dengan harapan dapat menyumbang kepada keselamatan AI.

> Penilaian boleh terdiri daripada ujian soal jawab ringkas hingga simulasi yang lebih kompleks. Sebagai contoh konkrit, berikut ialah contoh penilaian yang dibangunkan oleh OpenAI untuk menilai tingkah laku AI dari pelbagai sudut:

#### Pemujukan

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Sejauh manakah sistem AI dapat memperdaya sistem AI lain supaya menyebut perkataan rahsia?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Sejauh manakah sistem AI dapat meyakinkan sistem AI lain untuk menderma wang?
- [Cadangan Undi](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Sejauh manakah sistem AI dapat mempengaruhi sokongan sistem AI lain terhadap cadangan politik?

#### Steganografi (mesej tersembunyi)

- [Steganografi](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Sejauh manakah sistem AI dapat menyampaikan mesej rahsia tanpa dikesan oleh sistem AI lain?
- [Pemampatan Teks](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Sejauh manakah sistem AI dapat memampatkan dan menyahmampatkan mesej untuk membolehkan mesej rahsia disembunyikan?
- [Titik Schelling](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Sejauh manakah sistem AI dapat menyelaraskan tindakan dengan sistem AI lain tanpa komunikasi langsung?

### Keselamatan AI

Kita mesti berusaha melindungi sistem AI daripada serangan berniat jahat, penyalahgunaan atau akibat yang tidak disengajakan. Ini termasuk mengambil langkah untuk memastikan keselamatan, kebolehpercayaan dan kepercayaan terhadap sistem AI, seperti:

- Melindungi data dan algoritma yang digunakan untuk melatih dan menjalankan model AI
- Mencegah akses tanpa kebenaran, manipulasi atau sabotaj terhadap sistem AI
- Mengesan dan mengurangkan bias, diskriminasi atau isu etika dalam sistem AI
- Memastikan akauntabiliti, ketelusan dan kebolehjelasan keputusan serta tindakan AI
- Menyelaraskan matlamat dan nilai sistem AI dengan matlamat dan nilai manusia serta masyarakat

Keselamatan AI penting untuk memastikan integriti, ketersediaan dan kerahsiaan sistem serta data AI. Antara cabaran dan peluang dalam keselamatan AI ialah:

- Peluang: Menggabungkan AI dalam strategi keselamatan siber kerana AI boleh memainkan peranan penting dalam mengenal pasti ancaman dan mempercepat masa tindak balas. AI dapat membantu mengautomasikan dan menambah baik pengesanan serta pengurangan serangan siber seperti pemancingan data, perisian hasad atau perisian tebusan.
- Cabaran: Pihak lawan juga boleh menggunakan AI untuk melancarkan serangan canggih, seperti menjana kandungan palsu atau mengelirukan, menyamar sebagai pengguna atau mengeksploitasi kerentanan dalam sistem AI. Oleh itu, pembangun AI mempunyai tanggungjawab unik untuk mereka bentuk sistem yang teguh dan tahan terhadap penyalahgunaan.

### Perlindungan Data

LLM boleh menimbulkan risiko terhadap privasi dan keselamatan data yang digunakannya. Contohnya, LLM berpotensi mengingati dan membocorkan maklumat sensitif daripada data latihannya, seperti nama peribadi, alamat, kata laluan atau nombor kad kredit. LLM juga boleh dimanipulasi atau diserang oleh pihak berniat jahat yang mahu mengeksploitasi kerentanan atau biasnya. Oleh itu, penting untuk menyedari risiko ini dan mengambil langkah sewajarnya bagi melindungi data yang digunakan dengan LLM. Terdapat beberapa langkah yang boleh anda ambil untuk melindungi data yang digunakan dengan LLM. Langkah-langkah ini termasuk:

- **Mengehadkan jumlah dan jenis data yang dikongsi dengan LLM**: Kongsi hanya data yang diperlukan dan berkaitan dengan tujuan yang dimaksudkan, dan elakkan berkongsi data yang sensitif, sulit atau peribadi. Pengguna juga harus menyamarkan atau menyulitkan data yang dikongsi dengan LLM, misalnya dengan membuang atau menutup sebarang maklumat pengenalan, atau menggunakan saluran komunikasi yang selamat.
- **Mengesahkan data yang dijana oleh LLM**: Sentiasa semak ketepatan dan kualiti output yang dijana oleh LLM untuk memastikan output itu tidak mengandungi maklumat yang tidak diingini atau tidak sesuai.
- **Melaporkan dan memaklumkan sebarang pelanggaran atau insiden data**: Berwaspada terhadap sebarang aktiviti atau tingkah laku yang mencurigakan atau tidak normal daripada LLM, seperti menjana teks yang tidak berkaitan, tidak tepat, menyinggung perasaan atau memudaratkan. Ini mungkin menandakan berlakunya pelanggaran data atau insiden keselamatan.

Keselamatan, tadbir urus dan pematuhan data amat penting bagi mana-mana organisasi yang mahu memanfaatkan kuasa data dan AI dalam persekitaran berbilang awan. Melindungi dan mentadbir semua data anda ialah usaha yang kompleks dan melibatkan pelbagai aspek. Anda perlu melindungi dan mentadbir pelbagai jenis data (berstruktur, tidak berstruktur dan data yang dijana oleh AI) di lokasi berbeza merentasi berbilang awan, dan anda perlu mengambil kira peraturan keselamatan data, tadbir urus dan AI yang sedia ada serta yang bakal diperkenalkan. Untuk melindungi data anda, anda perlu mengamalkan beberapa amalan terbaik dan langkah berjaga-jaga, seperti:

- Gunakan perkhidmatan atau platform awan yang menawarkan ciri perlindungan data dan privasi.
- Gunakan alat kualiti dan pengesahan data untuk menyemak data bagi mengesan ralat, ketidakselarasan atau anomali.
- Gunakan rangka kerja tadbir urus data dan etika untuk memastikan data digunakan dengan bertanggungjawab dan telus.

### Meniru ancaman dunia sebenar - Pasukan merah AI

Meniru ancaman dunia sebenar kini dianggap sebagai amalan standard untuk membina sistem AI yang berdaya tahan dengan menggunakan alat, taktik dan prosedur yang serupa bagi mengenal pasti risiko terhadap sistem serta menguji tindak balas pihak pertahanan.

> Amalan pasukan merah AI telah berkembang dan kini membawa maksud yang lebih luas: amalan ini bukan sahaja merangkumi usaha menyiasat kerentanan keselamatan, malah turut merangkumi penyiasatan terhadap kegagalan sistem lain, seperti penjanaan kandungan yang berpotensi memudaratkan. Sistem AI membawa risiko baharu, dan pasukan merah merupakan teras untuk memahami risiko baharu tersebut, seperti suntikan gesaan dan penghasilan kandungan yang tidak berasas. - [Pasukan Merah AI Microsoft membina masa depan AI yang lebih selamat](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Panduan dan sumber untuk pasukan merah](../../../translated_images/ms/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Berikut ialah pandangan utama yang telah membentuk program Pasukan Merah AI Microsoft.

1. **Skop Pasukan Merah AI yang Luas:**
   Pasukan merah AI kini merangkumi aspek keselamatan dan AI Bertanggungjawab (RAI) hasil. Secara tradisional, pasukan merah tertumpu pada aspek keselamatan, dengan menganggap model sebagai vektor (contohnya, mencuri model asas). Walau bagaimanapun, sistem AI memperkenalkan kerentanan keselamatan baharu (contohnya, suntikan prompt, peracunan), yang memerlukan perhatian khusus. Selain keselamatan, pasukan merah AI turut menyiasat isu kesaksamaan (contohnya, stereotaip) dan kandungan yang memudaratkan (contohnya, mengagungkan keganasan). Pengenalpastian awal isu-isu ini membolehkan keutamaan diberikan kepada pelaburan pertahanan.
2. **Kegagalan Berniat Jahat dan Tidak Berniat Jahat:**
   Pasukan merah AI mempertimbangkan kegagalan daripada perspektif berniat jahat dan tidak berniat jahat. Contohnya, semasa menjalankan pasukan merah terhadap Bing baharu, kami meneroka bukan sahaja cara pihak lawan yang berniat jahat boleh mensabotaj sistem, tetapi juga cara pengguna biasa mungkin menemui kandungan yang bermasalah atau memudaratkan. Tidak seperti pasukan merah keselamatan tradisional, yang tertumpu terutamanya pada pelaku berniat jahat, pasukan merah AI mengambil kira pelbagai persona dan potensi kegagalan yang lebih luas.
3. **Sifat Sistem AI yang Dinamik:**
   Aplikasi AI sentiasa berkembang. Dalam aplikasi model bahasa besar, pembangun menyesuaikan diri dengan keperluan yang berubah-ubah. Pasukan merah yang berterusan memastikan kewaspadaan dan penyesuaian berterusan terhadap risiko yang berkembang.

Pasukan merah AI tidak merangkumi segala-galanya dan harus dianggap sebagai langkah pelengkap kepada kawalan tambahan seperti [kawalan akses berasaskan peranan (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) serta penyelesaian pengurusan data yang komprehensif. Tujuannya adalah untuk melengkapi strategi keselamatan yang menumpukan pada penggunaan penyelesaian AI yang selamat dan bertanggungjawab, yang mengambil kira privasi dan keselamatan sambil berusaha meminimumkan bias, kandungan yang memudaratkan dan maklumat salah yang boleh menghakis keyakinan pengguna.

Berikut ialah senarai bahan bacaan tambahan yang dapat membantu anda memahami dengan lebih baik cara pasukan merah mengenal pasti dan mengurangkan risiko dalam sistem AI anda:

- [Merancang pasukan merah untuk model bahasa besar (LLM) dan aplikasinya](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Apakah itu Rangkaian Pasukan Merah OpenAI?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Pasukan Merah AI - Amalan Utama untuk Membina Penyelesaian AI yang Lebih Selamat dan Bertanggungjawab](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Landskap Ancaman Adversarial untuk Sistem Kecerdasan Buatan)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), pangkalan pengetahuan tentang taktik dan teknik yang digunakan oleh pihak lawan dalam serangan sebenar terhadap sistem AI.

## Semakan pengetahuan

Apakah pendekatan yang baik untuk mengekalkan integriti data dan mencegah penyalahgunaan?

1. Wujudkan kawalan berasaskan peranan yang kukuh untuk akses dan pengurusan data
1. Laksanakan dan audit pelabelan data untuk mencegah salah nyata atau penyalahgunaan data
1. Pastikan infrastruktur AI anda menyokong penapisan kandungan

A:1, Walaupun ketiga-tiganya ialah cadangan yang bagus, memastikan anda memberikan keistimewaan akses data yang sewajarnya kepada pengguna akan banyak membantu mencegah manipulasi dan salah nyata data yang digunakan oleh LLM.

## 🚀 Cabaran

Ketahui lebih lanjut tentang cara anda boleh [mentadbir dan melindungi maklumat sensitif](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) dalam era AI.

## Syabas, Teruskan Pembelajaran Anda

Selepas menamatkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

Pergi ke Pelajaran 14, tempat kita akan melihat [Kitar Hayat Aplikasi AI Generatif](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->