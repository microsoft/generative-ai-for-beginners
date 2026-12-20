# Membina Aplikasi AI Kod Rendah

[![Membina Aplikasi AI Kod Rendah](../../../translated_images/ms/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

## Pengenalan

Kini setelah kita mempelajari cara membina aplikasi yang menjana imej, mari kita bincangkan kod rendah. AI generatif boleh digunakan dalam pelbagai bidang, termasuk kod rendah, tetapi apakah itu kod rendah dan bagaimanakah kita boleh menambahkan AI padanya?

Pembinaan aplikasi dan penyelesaian menjadi lebih mudah untuk pembangun tradisional dan bukan pembangun melalui penggunaan Platform Pembangunan Kod Rendah. Platform Pembangunan Kod Rendah membolehkan anda membina aplikasi dan penyelesaian dengan sedikit atau tanpa kod. Hal ini dicapai dengan menyediakan persekitaran pembangunan visual yang membolehkan anda menyeret dan melepaskan komponen untuk membina aplikasi dan penyelesaian. Dengan ini, anda dapat membina aplikasi dan penyelesaian dengan lebih pantas dan menggunakan sumber yang lebih sedikit. Dalam pelajaran ini, kita akan mendalami cara menggunakan Kod Rendah dan cara meningkatkan pembangunan kod rendah dengan AI menggunakan Power Platform.

Power Platform memberi peluang kepada organisasi untuk memperkasakan pasukan mereka agar membina penyelesaian sendiri melalui persekitaran kod rendah atau tanpa kod yang intuitif. Persekitaran ini membantu memudahkan proses membina penyelesaian. Dengan Power Platform, penyelesaian boleh dibina dalam beberapa hari atau minggu, bukannya beberapa bulan atau tahun. Power Platform terdiri daripada lima produk utama: Power Apps, Power Automate, Power BI, Power Pages dan Copilot Studio.

Pelajaran ini merangkumi:

- Pengenalan kepada AI Generatif dalam Power Platform
- Pengenalan kepada Copilot dan cara menggunakannya
- Menggunakan AI Generatif untuk membina aplikasi dan aliran dalam Power Platform
- Memahami Model AI dalam Power Platform dengan AI Builder
- Membina ejen pintar dengan Microsoft Copilot Studio

## Matlamat Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Memahami cara Copilot berfungsi dalam Power Platform.

- Membina Aplikasi Penjejak Tugasan Pelajar untuk syarikat pemula pendidikan kami.

- Membina Aliran Pemprosesan Invois yang menggunakan AI untuk mengekstrak maklumat daripada invois.

- Menggunakan amalan terbaik apabila menggunakan Model AI Cipta Teks dengan GPT.

- Memahami Microsoft Copilot Studio dan cara membina ejen pintar dengannya.

Alat dan teknologi yang akan anda gunakan dalam pelajaran ini ialah:

- **Power Apps**, untuk aplikasi Penjejak Tugasan Pelajar, yang menyediakan persekitaran pembangunan kod rendah untuk membina aplikasi bagi menjejak, mengurus dan berinteraksi dengan data.

- **Dataverse**, untuk menyimpan data bagi aplikasi Penjejak Tugasan Pelajar, dengan Dataverse menyediakan platform data kod rendah untuk menyimpan data aplikasi itu.

- **Power Automate**, untuk aliran Pemprosesan Invois, yang menyediakan persekitaran pembangunan kod rendah untuk membina aliran kerja bagi mengautomatikkan proses Pemprosesan Invois.

- **AI Builder**, untuk Model AI Pemprosesan Invois, yang menggunakan Model AI prabina untuk memproses invois bagi syarikat pemula kami.

## AI Generatif dalam Power Platform

Meningkatkan pembangunan kod rendah dan aplikasi dengan AI generatif ialah bidang tumpuan utama Power Platform. Matlamatnya adalah untuk membolehkan semua orang membina aplikasi, tapak, papan pemuka berkuasa AI serta mengautomatikkan proses dengan AI, _tanpa memerlukan kepakaran sains data_. Matlamat ini dicapai dengan menyepadukan AI generatif ke dalam pengalaman pembangunan kod rendah dalam Power Platform dalam bentuk Copilot dan AI Builder.

### Bagaimanakah cara ini berfungsi?

Copilot ialah pembantu AI yang membolehkan anda membina penyelesaian Power Platform dengan menerangkan keperluan anda melalui beberapa langkah perbualan menggunakan bahasa semula jadi. Contohnya, anda boleh mengarahkan pembantu AI anda untuk menyatakan medan yang akan digunakan oleh aplikasi anda, lalu pembantu itu akan mencipta kedua-dua aplikasi dan model data asas. Anda juga boleh menentukan cara menyediakan aliran dalam Power Automate.

Anda boleh menggunakan fungsi dipacu Copilot sebagai ciri dalam skrin aplikasi anda untuk membolehkan pengguna menemui cerapan melalui interaksi perbualan.

AI Builder ialah keupayaan AI kod rendah yang tersedia dalam Power Platform dan membolehkan anda menggunakan Model AI untuk membantu mengautomatikkan proses serta meramalkan hasil. Dengan AI Builder, anda boleh membawa AI ke dalam aplikasi dan aliran yang bersambung dengan data anda dalam Dataverse atau dalam pelbagai sumber data awan, seperti SharePoint, OneDrive atau Azure.

Copilot tersedia dalam semua produk Power Platform: Power Apps, Power Automate, Power BI, Power Pages dan Copilot Studio (dahulunya Power Virtual Agents). AI Builder tersedia dalam Power Apps dan Power Automate. Dalam pelajaran ini, kita akan menumpukan pada cara menggunakan Copilot dan AI Builder dalam Power Apps dan Power Automate untuk membina penyelesaian bagi syarikat pemula pendidikan kami.

### Copilot dalam Power Apps

Sebagai sebahagian daripada Power Platform, Power Apps menyediakan persekitaran pembangunan kod rendah untuk membina aplikasi bagi menjejak, mengurus dan berinteraksi dengan data. Ia ialah rangkaian perkhidmatan pembangunan aplikasi dengan platform data yang boleh diskalakan serta keupayaan untuk bersambung dengan perkhidmatan awan dan data di premis. Power Apps membolehkan anda membina aplikasi yang berjalan pada pelayar, tablet dan telefon, serta boleh dikongsi dengan rakan sekerja. Power Apps memudahkan pengguna memulakan pembangunan aplikasi melalui antara muka yang ringkas, agar setiap pengguna perniagaan atau pembangun profesional dapat membina aplikasi tersuai. Pengalaman pembangunan aplikasi turut dipertingkatkan dengan AI Generatif melalui Copilot.

Ciri pembantu AI Copilot dalam Power Apps membolehkan anda menerangkan jenis aplikasi yang diperlukan serta maklumat yang anda mahu aplikasi jejaki, kumpulkan atau paparkan. Copilot kemudian menjana aplikasi Canvas responsif berdasarkan penerangan anda. Anda boleh menyesuaikan aplikasi itu mengikut keperluan anda. Copilot AI juga menjana dan mencadangkan Jadual Dataverse dengan medan yang diperlukan untuk menyimpan data yang mahu dijejaki, berserta beberapa data sampel. Kemudian dalam pelajaran ini, kita akan melihat apakah itu Dataverse dan cara menggunakannya dalam Power Apps. Anda boleh menyesuaikan jadual itu mengikut keperluan dengan menggunakan ciri pembantu Copilot AI melalui langkah perbualan. Ciri ini tersedia terus daripada skrin utama Power Apps.

### Copilot dalam Power Automate

Sebagai sebahagian daripada Power Platform, Power Automate membolehkan pengguna mencipta aliran kerja automatik antara aplikasi dan perkhidmatan. Ia membantu mengautomatikkan proses perniagaan berulang seperti komunikasi, pengumpulan data dan kelulusan keputusan. Antara mukanya yang ringkas membolehkan pengguna dengan pelbagai tahap kecekapan teknikal (daripada pemula hingga pembangun berpengalaman) mengautomatikkan tugasan kerja. Pengalaman pembangunan aliran kerja turut dipertingkatkan dengan AI Generatif melalui Copilot.

Ciri pembantu AI Copilot dalam Power Automate membolehkan anda menerangkan jenis aliran yang diperlukan serta tindakan yang anda mahu aliran itu laksanakan. Copilot kemudian menjana aliran berdasarkan penerangan anda. Anda boleh menyesuaikan aliran itu mengikut keperluan anda. Copilot AI juga menjana dan mencadangkan tindakan yang diperlukan untuk melaksanakan tugasan yang mahu diautomatikkan. Kemudian dalam pelajaran ini, kita akan melihat apakah itu aliran dan cara menggunakannya dalam Power Automate. Anda boleh menyesuaikan tindakan mengikut keperluan dengan menggunakan ciri pembantu Copilot AI melalui langkah perbualan. Ciri ini tersedia terus daripada skrin utama Power Automate.

## Membina Ejen Pintar dengan Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (dahulunya Power Virtual Agents) ialah ahli kod rendah dalam Power Platform untuk membina **ejen AI** — kopilot perbualan yang boleh menjawab soalan, melakukan tindakan dan mengautomatikkan tugasan bagi pihak pengguna anda. Seperti bahagian Power Platform yang lain, anda membina ejen ini dalam pengalaman visual yang mengutamakan bahasa semula jadi: anda menerangkan perkara yang mahu dilakukan oleh ejen itu, dan Copilot Studio membantu menyediakan arahan, pengetahuan dan tindakannya.

Bagi syarikat pemula pendidikan kami, anda boleh membina ejen yang menjawab soalan pelajar tentang kursus, menyemak tarikh akhir tugasan malah menghantar e-mel kepada pengajar — semuanya tanpa menulis kod.

Berikut ialah beberapa keupayaan terkini yang menjadikan Copilot Studio berkuasa:

- **Jawapan generatif daripada pengetahuan anda**. Daripada menulis sendiri setiap perbualan, anda boleh menyambungkan **sumber pengetahuan** — tapak web awam, SharePoint, OneDrive, Dataverse, fail yang dimuat naik atau data perusahaan melalui penyambung — dan ejen itu menjana jawapan berasaskan sumber tersebut.

- **Orkestrasi generatif**. Daripada bergantung pada frasa pencetus yang tegar, ejen menggunakan AI untuk memahami permintaan dan menentukan secara dinamik gabungan pengetahuan, topik dan tindakan yang perlu digunakan untuk memenuhinya, termasuk merangkaikan beberapa langkah.

- **Tindakan dan penyambung**. Ejen boleh *melakukan* perkara, bukan sekadar berbual. Anda boleh memberikan ejen tindakan yang disokong oleh lebih 1,500 penyambung Power Platform prabina, aliran Power Automate, API REST tersuai, gesaan atau **Protokol Konteks Model (MCP)** pelayan.

- **Ejen autonomi**. Ejen tidak terhad kepada respons dalam tetingkap sembang. Anda boleh membina **ejen autonomi** yang dicetuskan oleh peristiwa — seperti e-mel baharu, rekod baharu dalam Dataverse atau fail yang dimuat naik — lalu bertindak di latar belakang untuk menyelesaikan tugasan.

- **Orkestrasi berbilang ejen**. Ejen boleh memanggil ejen lain. Ejen Copilot Studio boleh menyerahkan tugas kepada atau diperluas dengan ejen lain, termasuk ejen yang diterbitkan ke Microsoft 365 Copilot dan ejen yang dibina dalam Microsoft Foundry.

- **Pilihan model**. Selain model terbina dalam, anda boleh menggunakan model daripada katalog model Microsoft Foundry untuk menyesuaikan cara ejen anda menaakul dan memberikan respons.

- **Terbitkan di mana-mana**. Setelah dibina, ejen boleh diterbitkan ke berbilang saluran — Microsoft Teams, Microsoft 365 Copilot, tapak web atau aplikasi tersuai dan banyak lagi — dengan keselamatan, pengesahan dan analitik diurus melalui pengalaman pentadbir Power Platform.

Anda boleh mula membina ejen pertama anda di [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) dan ketahui lebih lanjut dalam [dokumentasi Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Tugasan: Urus tugasan pelajar dan invois untuk syarikat pemula kami menggunakan Copilot

Syarikat pemula kami menyediakan kursus dalam talian kepada pelajar. Syarikat ini berkembang pesat dan kini menghadapi kesukaran untuk memenuhi permintaan terhadap kursusnya. Syarikat pemula itu telah mengambil anda sebagai pembangun Power Platform untuk membantu mereka membina penyelesaian kod rendah bagi mengurus tugasan pelajar dan invois. Penyelesaian itu seharusnya membantu mereka menjejak dan mengurus tugasan pelajar melalui aplikasi serta mengautomatikkan proses pemprosesan invois melalui aliran kerja. Anda diminta menggunakan AI Generatif untuk membangunkan penyelesaian tersebut.

Apabila anda mula menggunakan Copilot, anda boleh menggunakan [Pustaka Gesaan Copilot Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) untuk bermula dengan gesaan. Pustaka ini mengandungi senarai gesaan yang boleh anda gunakan untuk membina aplikasi dan aliran dengan Copilot. Anda juga boleh menggunakan gesaan dalam pustaka itu untuk mendapatkan idea tentang cara menerangkan keperluan anda kepada Copilot.

### Bina Aplikasi Penjejak Tugasan Pelajar untuk Syarikat Pemula Kami

Para pendidik di syarikat pemula kami menghadapi kesukaran untuk menjejak tugasan pelajar. Mereka telah menggunakan hamparan untuk menjejak tugasan, tetapi perkara ini semakin sukar diurus apabila bilangan pelajar bertambah. Mereka meminta anda membina aplikasi yang membantu mereka menjejak dan mengurus tugasan pelajar. Aplikasi itu seharusnya membolehkan mereka menambah tugasan baharu, melihat tugasan, mengemas kini tugasan dan memadam tugasan. Aplikasi itu juga seharusnya membolehkan pendidik dan pelajar melihat tugasan yang telah dinilai dan yang belum dinilai.

Anda akan membina aplikasi itu menggunakan Copilot dalam Power Apps dengan mengikuti langkah-langkah di bawah:

1. Navigasi ke [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) skrin utama.

1. Gunakan kawasan teks pada skrin utama untuk menerangkan aplikasi yang mahu anda bina. Contohnya, **_Saya mahu membina aplikasi untuk menjejak dan mengurus tugasan pelajar_**. Klik butang **Hantar** untuk menghantar gesaan kepada Copilot AI.

![Terangkan aplikasi yang mahu anda bina](../../../translated_images/ms/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI akan mencadangkan Jadual Dataverse dengan medan yang diperlukan untuk menyimpan data yang mahu dijejaki, berserta beberapa data sampel. Anda boleh menyesuaikan jadual itu mengikut keperluan dengan menggunakan ciri pembantu Copilot AI melalui langkah perbualan.

   > **Penting**: Dataverse ialah platform data asas untuk Power Platform. Ia merupakan platform data kod rendah untuk menyimpan data aplikasi. Perkhidmatan ini diurus sepenuhnya, menyimpan data dengan selamat dalam Microsoft Cloud dan disediakan dalam persekitaran Power Platform anda. Perkhidmatan ini dilengkapi keupayaan tadbir urus data terbina dalam, seperti pengelasan data, salasilah data, kawalan capaian terperinci dan banyak lagi. Anda boleh mengetahui lebih lanjut tentang Dataverse [di sini](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Medan yang dicadangkan dalam jadual baharu anda](../../../translated_images/ms/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Para pendidik mahu menghantar e-mel kepada pelajar yang telah menyerahkan tugasan supaya mereka mendapat maklumat terkini tentang kemajuan tugasan. Anda boleh menggunakan Copilot untuk menambah medan baharu pada jadual bagi menyimpan e-mel pelajar. Contohnya, anda boleh menggunakan gesaan berikut untuk menambah medan baharu pada jadual: **_Saya mahu menambah lajur untuk menyimpan e-mel pelajar_**. Klik butang **Hantar** untuk menghantar gesaan kepada Copilot AI.

![Menambah medan baharu](../../../translated_images/ms/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI akan menjana medan baharu dan anda boleh menyesuaikannya mengikut keperluan.

1. Setelah selesai dengan jadual, klik **Cipta aplikasi** untuk mencipta aplikasi.

1. Copilot AI akan menjana aplikasi Canvas responsif berdasarkan penerangan anda. Anda boleh menyesuaikan aplikasi itu mengikut keperluan.

1. Untuk membolehkan pendidik menghantar e-mel kepada pelajar, anda boleh menggunakan Copilot untuk menambah skrin baharu pada aplikasi. Contohnya, anda boleh menggunakan gesaan berikut untuk menambah skrin baharu pada aplikasi: **_Saya mahu menambah skrin untuk menghantar e-mel kepada pelajar_**. Klik butang **Hantar** untuk menghantar gesaan kepada Copilot AI.

![Menambah skrin baharu melalui arahan gesaan](../../../translated_images/ms/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot AI akan menjana skrin baharu dan anda boleh menyesuaikannya mengikut keperluan.

1. Setelah selesai dengan aplikasi, klik **Simpan** untuk menyimpan aplikasi.

1. Untuk berkongsi aplikasi dengan para pendidik, klik **Kongsi** kemudian klik **Kongsi** sekali lagi. Anda kemudian boleh berkongsi aplikasi dengan para pendidik dengan memasukkan alamat e-mel mereka.

> **Kerja rumah anda**: Aplikasi yang baru anda bina ialah permulaan yang baik, tetapi boleh ditambah baik. Dengan ciri e-mel, para pendidik hanya boleh menghantar e-mel kepada pelajar secara manual dengan menaip alamat e-mel mereka. Bolehkah anda menggunakan Copilot untuk membina automasi yang membolehkan para pendidik menghantar e-mel kepada pelajar secara automatik apabila mereka menyerahkan tugasan? Petunjuknya ialah dengan gesaan yang betul, anda boleh menggunakan Copilot dalam Power Automate untuk membina automasi ini.

### Bina Jadual Maklumat Invois untuk Syarikat Pemula Kami

Pasukan kewangan syarikat pemula kami menghadapi kesukaran untuk menjejaki invois. Mereka telah menggunakan hamparan untuk menjejaki invois, tetapi keadaan ini semakin sukar diurus apabila bilangan invois meningkat. Mereka meminta anda membina jadual yang akan membantu mereka menyimpan, menjejaki dan mengurus maklumat invois yang diterima. Jadual ini harus digunakan untuk membina automasi yang akan mengekstrak semua maklumat invois dan menyimpannya dalam jadual. Jadual ini juga harus membolehkan pasukan kewangan melihat invois yang telah dibayar dan yang belum dibayar.

Power Platform mempunyai platform data asas yang dipanggil Dataverse, yang membolehkan anda menyimpan data untuk aplikasi dan penyelesaian anda. Dataverse menyediakan platform data berkod rendah untuk menyimpan data aplikasi. Ini ialah perkhidmatan terurus sepenuhnya yang menyimpan data dengan selamat dalam Microsoft Cloud dan disediakan dalam persekitaran Power Platform anda. Perkhidmatan ini dilengkapi keupayaan tadbir urus data terbina dalam, seperti pengelasan data, garis keturunan data, kawalan akses terperinci dan banyak lagi. Anda boleh mengetahui lebih lanjut [tentang Dataverse di sini](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Mengapakah kita perlu menggunakan Dataverse untuk syarikat pemula kita? Jadual standard dan tersuai dalam Dataverse menyediakan pilihan storan berasaskan awan yang selamat untuk data anda. Jadual membolehkan anda menyimpan pelbagai jenis data, sama seperti cara anda mungkin menggunakan berbilang lembaran kerja dalam satu buku kerja Excel. Anda boleh menggunakan jadual untuk menyimpan data yang khusus kepada keperluan organisasi atau perniagaan anda. Antara manfaat yang akan diperoleh syarikat pemula kita daripada penggunaan Dataverse termasuk, tetapi tidak terhad kepada:

- **Mudah diurus**: Metadata dan data disimpan dalam awan, jadi anda tidak perlu bimbang tentang butiran cara data itu disimpan atau diurus. Anda boleh menumpukan perhatian pada pembinaan aplikasi dan penyelesaian anda.

- **Selamat**: Dataverse menyediakan pilihan storan berasaskan awan yang selamat untuk data anda. Anda boleh mengawal siapa yang mempunyai akses kepada data dalam jadual anda dan cara mereka mengaksesnya menggunakan keselamatan berasaskan peranan.

- **Metadata yang kaya**: Jenis data dan perhubungan digunakan secara langsung dalam Power Apps

- **Logik dan pengesahan**: Anda boleh menggunakan peraturan perniagaan, medan terhitung dan peraturan pengesahan untuk menguatkuasakan logik perniagaan dan mengekalkan ketepatan data.

Sekarang setelah anda mengetahui maksud Dataverse dan sebab anda patut menggunakannya, mari lihat cara menggunakan Copilot untuk mencipta jadual dalam Dataverse bagi memenuhi keperluan pasukan kewangan kita.

> **Nota** : Anda akan menggunakan jadual ini dalam bahagian seterusnya untuk membina automasi yang akan mengekstrak semua maklumat invois dan menyimpannya dalam jadual.

Untuk mencipta jadual dalam Dataverse menggunakan Copilot, ikuti langkah di bawah:

1. Pergi ke skrin utama [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) .

2. Pada bar navigasi sebelah kiri, pilih **Jadual** kemudian klik **Terangkan jadual baharu**.

![Pilih jadual baharu](../../../translated_images/ms/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Pada skrin **Terangkan jadual baharu** , gunakan kawasan teks untuk menerangkan jadual yang ingin anda cipta. Contohnya, **_Saya mahu mencipta jadual untuk menyimpan maklumat invois_**. Klik butang **Hantar** untuk menghantar gesaan kepada AI Copilot.

![Terangkan jadual](../../../translated_images/ms/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot akan mencadangkan Jadual Dataverse dengan medan yang anda perlukan untuk menyimpan data yang ingin dijejaki berserta beberapa data sampel. Anda kemudian boleh menyesuaikan jadual mengikut keperluan anda menggunakan ciri pembantu AI Copilot melalui langkah perbualan.

![Jadual Dataverse yang dicadangkan](../../../translated_images/ms/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Pasukan kewangan ingin menghantar e-mel kepada pembekal untuk memaklumkan status semasa invois mereka. Anda boleh menggunakan Copilot untuk menambah medan baharu pada jadual bagi menyimpan e-mel pembekal. Contohnya, anda boleh menggunakan gesaan berikut untuk menambah medan baharu pada jadual: **_Saya mahu menambah lajur untuk menyimpan e-mel pembekal_**. Klik **Hantar** untuk menghantar gesaan kepada AI Copilot.

1. AI Copilot akan menjana medan baharu dan anda kemudian boleh menyesuaikan medan itu mengikut keperluan anda.

1. Setelah selesai dengan jadual, klik butang **Cipta** untuk mencipta jadual.

## Model AI dalam Power Platform dengan AI Builder

AI Builder ialah keupayaan AI berkod rendah yang tersedia dalam Power Platform, yang membolehkan anda menggunakan Model AI untuk membantu mengautomasikan proses dan meramalkan hasil. Dengan AI Builder, anda boleh membawa AI ke dalam aplikasi dan aliran yang bersambung dengan data anda dalam Dataverse atau dalam pelbagai sumber data awan, seperti SharePoint, OneDrive atau Azure.

## Model AI Prabina berbanding Model AI Tersuai

AI Builder menyediakan dua jenis Model AI: Model AI Prabina dan Model AI Tersuai. Model AI Prabina ialah Model AI sedia digunakan yang dilatih oleh Microsoft dan tersedia dalam Power Platform. Model ini membantu anda menambahkan kecerdasan pada aplikasi dan aliran tanpa perlu mengumpulkan data, kemudian membina, melatih dan menerbitkan model anda sendiri. Anda boleh menggunakan model ini untuk mengautomasikan proses dan meramalkan hasil.

Antara Model AI Prabina yang tersedia dalam Power Platform termasuk:

- **Pengekstrakan Frasa Utama**: Model ini mengekstrak frasa utama daripada teks.
- **Pengesanan Bahasa**: Model ini mengesan bahasa sesuatu teks.
- **Analisis Sentimen**: Model ini mengesan sentimen positif, negatif, neutral atau bercampur dalam teks.
- **Pembaca Kad Perniagaan**: Model ini mengekstrak maklumat daripada kad perniagaan.
- **Pengecaman Teks**: Model ini mengekstrak teks daripada imej.
- **Pengesanan Objek**: Model ini mengesan dan mengekstrak objek daripada imej.
- **Pemprosesan dokumen**: Model ini mengekstrak maklumat daripada borang.
- **Pemprosesan Invois**: Model ini mengekstrak maklumat daripada invois.

Dengan Model AI Tersuai, anda boleh membawa model anda sendiri ke dalam AI Builder supaya model itu berfungsi seperti mana-mana model tersuai AI Builder, sekali gus membolehkan anda melatih model menggunakan data anda sendiri. Anda boleh menggunakan model ini untuk mengautomasikan proses dan meramalkan hasil dalam Power Apps dan Power Automate. Terdapat batasan yang perlu diambil kira apabila menggunakan model sendiri. Baca lebih lanjut tentang [batasan ini](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![model AI Builder](../../../translated_images/ms/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Tugasan #2 - Bina Aliran Pemprosesan Invois untuk Syarikat Pemula Kami

Pasukan kewangan menghadapi kesukaran untuk memproses invois. Mereka telah menggunakan hamparan untuk menjejaki invois, tetapi keadaan ini semakin sukar diurus apabila bilangan invois meningkat. Mereka meminta anda membina aliran kerja yang akan membantu mereka memproses invois menggunakan AI. Aliran kerja ini harus membolehkan mereka mengekstrak maklumat daripada invois dan menyimpan maklumat itu dalam jadual Dataverse. Aliran kerja ini juga harus membolehkan mereka menghantar e-mel kepada pasukan kewangan dengan maklumat yang diekstrak.

Sekarang setelah anda mengetahui maksud AI Builder dan sebab anda patut menggunakannya, mari lihat cara menggunakan Model AI Pemprosesan Invois dalam AI Builder, yang telah kita bincangkan sebelum ini, untuk membina aliran kerja yang akan membantu pasukan kewangan memproses invois.

Untuk membina aliran kerja yang akan membantu pasukan kewangan memproses invois menggunakan Model AI Pemprosesan Invois dalam AI Builder, ikuti langkah di bawah:

1. Pergi ke skrin utama [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) .

2. Gunakan kawasan teks pada skrin utama untuk menerangkan aliran kerja yang ingin anda bina. Contohnya, **_Proses invois apabila invois itu tiba dalam peti mel saya_**. Klik **Hantar** untuk menghantar gesaan kepada AI Copilot.

   ![Copilot Power Automate](../../../translated_images/ms/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. AI Copilot akan mencadangkan tindakan yang perlu anda lakukan untuk melaksanakan tugas yang ingin diautomasikan. Anda boleh klik **Seterusnya** untuk meneruskan ke langkah seterusnya.

4. Pada langkah seterusnya, Power Automate akan meminta anda menyediakan sambungan yang diperlukan untuk aliran tersebut. Setelah selesai, klik **Cipta aliran** untuk mencipta aliran.

5. AI Copilot akan menjana aliran dan anda kemudian boleh menyesuaikannya mengikut keperluan anda.

6. Kemas kini pencetus aliran dan tetapkan **Folder** kepada folder tempat invois akan disimpan. Contohnya, anda boleh menetapkan folder kepada **Peti Masuk**. Klik **Tunjukkan pilihan lanjutan** dan tetapkan **Hanya dengan Lampiran** kepada **Ya**. Ini akan memastikan aliran hanya berjalan apabila e-mel dengan lampiran diterima dalam folder tersebut.

7. Alih keluar tindakan berikut daripada aliran: **HTML kepada teks**, **Gubah**, **Gubah 2**, **Gubah 3** dan **Gubah 4** kerana anda tidak akan menggunakannya.

8. Alih keluar tindakan **Syarat** daripada aliran kerana anda tidak akan menggunakannya. Aliran itu sepatutnya kelihatan seperti tangkapan skrin berikut:

   ![power automate, alih keluar tindakan](../../../translated_images/ms/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Klik butang **Tambah tindakan** dan cari **Dataverse**. Pilih tindakan **Tambah baris baharu** .

10. Pada tindakan **Ekstrak Maklumat daripada invois** , kemas kini **Fail Invois** supaya merujuk kepada **Kandungan Lampiran** daripada e-mel. Ini akan memastikan aliran mengekstrak maklumat daripada lampiran invois.

11. Pilih **Jadual** yang anda cipta sebelum ini. Contohnya, anda boleh memilih jadual **Maklumat Invois** . Pilih kandungan dinamik daripada tindakan sebelumnya untuk mengisi medan berikut:

    - ID
    - Jumlah
    - Tarikh
    - Nama
    - Status - Tetapkan **Status** kepada **Belum Selesai**.
    - E-mel Pembekal - Gunakan kandungan dinamik **Daripada** daripada pencetus **Apabila e-mel baharu tiba** .

    ![power automate tambah baris](../../../translated_images/ms/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Setelah selesai dengan aliran, klik **Simpan** untuk menyimpan aliran. Anda kemudian boleh menguji aliran dengan menghantar e-mel yang mengandungi invois ke folder yang anda nyatakan dalam pencetus.

> **Kerja rumah anda**: Aliran yang baru anda bina ialah permulaan yang baik. Sekarang, fikirkan cara membina automasi yang membolehkan pasukan kewangan kita menghantar e-mel kepada pembekal untuk memaklumkan status semasa invois mereka. Petunjuk: aliran mesti berjalan apabila status invois berubah.

## Gunakan Model AI Penjanaan Teks dalam Power Automate

Model AI Cipta Teks dengan GPT dalam AI Builder membolehkan anda menjana teks berdasarkan gesaan dan dikuasakan oleh Microsoft Azure OpenAI Service. Dengan keupayaan ini, anda boleh menyepadukan GPT (Generative Pre-Trained Transformer) ke dalam aplikasi dan aliran anda untuk membina pelbagai aliran automatik dan aplikasi yang memberikan cerapan.

Model GPT menjalani latihan yang meluas menggunakan sejumlah besar data, membolehkannya menghasilkan teks yang hampir menyerupai bahasa manusia apabila diberikan gesaan. Apabila disepadukan dengan automasi aliran kerja, model AI seperti GPT boleh dimanfaatkan untuk memperkemas dan mengautomasikan pelbagai tugas.

Contohnya, anda boleh membina aliran untuk menjana teks secara automatik bagi pelbagai kegunaan, seperti draf e-mel, perihalan produk dan banyak lagi. Anda juga boleh menggunakan model ini untuk menjana teks bagi pelbagai aplikasi, seperti chatbot dan aplikasi khidmat pelanggan yang membolehkan ejen khidmat pelanggan menjawab pertanyaan pelanggan dengan berkesan dan cekap.

![cipta gesaan](../../../translated_images/ms/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Untuk mengetahui cara menggunakan Model AI ini dalam Power Automate, ikuti [Tambahkan kecerdasan dengan AI Builder dan GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Syabas! Teruskan Pembelajaran Anda

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

Ingin menyesuaikan dan memanfaatkan Copilot dengan lebih baik? Terokai [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — koleksi arahan, ejen, kemahiran dan konfigurasi sumbangan komuniti untuk membantu anda memanfaatkan GitHub Copilot sepenuhnya.

Teruskan ke Pelajaran 11, yang akan membincangkan cara [mengintegrasikan AI Generatif dengan Function Calling](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->