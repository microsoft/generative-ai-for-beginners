# Asas Kejuruteraan Prompt

[![Asas Kejuruteraan Prompt](../../../translated_images/ms/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Pengenalan
Modul ini merangkumi konsep dan teknik penting untuk menghasilkan prompt yang berkesan dalam model AI generatif. Cara anda menulis prompt kepada LLM juga penting. Prompt yang dirangka dengan teliti boleh menghasilkan jawapan yang lebih berkualiti. Tetapi apakah sebenarnya maksud istilah seperti _prompt_ dan _kejuruteraan prompt_ ? Dan bagaimana saya boleh menambah baik _input_ prompt yang saya hantar kepada LLM? Inilah soalan yang akan kita cuba jawab dalam bab ini dan bab seterusnya.

_AI generatif_ mampu mencipta kandungan baharu (cth., teks, imej, audio, kod dan sebagainya) sebagai respons kepada permintaan pengguna. AI generatif mencapai hal ini dengan menggunakan _Model Bahasa Besar_ seperti GPT OpenAI ("Generative Pre-trained Transformer") yang dilatih untuk menggunakan bahasa semula jadi dan kod.

Pengguna kini boleh berinteraksi dengan model ini menggunakan kaedah yang biasa seperti sembang, tanpa memerlukan kepakaran teknikal atau latihan. Model ini berasaskan _prompt_ - pengguna menghantar input teks (prompt) dan menerima respons AI (pelengkapan). Mereka kemudian boleh "bersembang dengan AI" secara berulang dalam perbualan berbilang giliran, memperhalus prompt mereka sehingga respons menepati jangkaan.

"Prompt" kini menjadi _antara muka pengaturcaraan_ utama untuk aplikasi AI generatif, yang memberitahu model perkara yang perlu dilakukan dan mempengaruhi kualiti respons yang diberikan. "Kejuruteraan Prompt" ialah bidang kajian yang berkembang pesat dan memberi tumpuan kepada _reka bentuk dan pengoptimuman_ prompt untuk menghasilkan respons yang konsisten dan berkualiti pada skala besar.

## Matlamat Pembelajaran

Dalam pelajaran ini, kita akan mempelajari maksud Kejuruteraan Prompt, sebab perkara ini penting dan cara menghasilkan prompt yang lebih berkesan bagi model dan objektif aplikasi tertentu. Kita akan memahami konsep teras dan amalan terbaik untuk kejuruteraan prompt, serta mempelajari persekitaran "sandbox" Jupyter Notebooks interaktif yang membolehkan kita melihat konsep ini diterapkan pada contoh sebenar.

Pada akhir pelajaran ini, kita akan dapat:

1. Menerangkan maksud kejuruteraan prompt dan sebab perkara ini penting.
2. Menghuraikan komponen prompt dan cara komponen itu digunakan.
3. Mempelajari amalan dan teknik terbaik untuk kejuruteraan prompt.
4. Menggunakan teknik yang dipelajari pada contoh sebenar dengan titik akhir OpenAI.

## Istilah Utama

Kejuruteraan Prompt: Amalan mereka bentuk dan memperhalus input untuk membimbing model AI menghasilkan output yang dikehendaki.
Tokenisasi: Proses menukar teks kepada unit yang lebih kecil, yang dipanggil token, yang boleh difahami dan diproses oleh model.
LLM yang Ditala Mengikut Arahan: Model Bahasa Besar (LLM) yang telah ditala halus dengan arahan khusus untuk meningkatkan ketepatan dan kerelevanan responsnya.

## Sandbox Pembelajaran

Kejuruteraan prompt pada masa ini lebih merupakan seni daripada sains. Cara terbaik untuk meningkatkan intuisi kita tentangnya ialah dengan _lebih banyak berlatih_ dan menggunakan pendekatan cuba jaya yang menggabungkan kepakaran dalam domain aplikasi dengan teknik yang disyorkan serta pengoptimuman khusus model.

Jupyter Notebook yang disertakan bersama pelajaran ini menyediakan persekitaran _sandbox_ untuk anda mencuba perkara yang dipelajari sambil mengikuti pelajaran atau sebagai sebahagian daripada cabaran kod pada akhir pelajaran. Untuk menjalankan latihan, anda memerlukan:

1. **Kunci API Azure OpenAI** - titik akhir perkhidmatan untuk LLM yang telah digunakan.
2. **Persekitaran Runtime Python** - untuk menjalankan Notebook.
3. **Pemboleh Ubah Persekitaran Setempat** - _lengkapkan langkah [PERSIAPAN](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) sekarang untuk membuat persediaan_.

Notebook ini disertakan dengan latihan _permulaan_ - tetapi anda digalakkan untuk menambah latihan anda sendiri serta _penerangan_ (Markdown) dan _permintaan prompt_ (Kod) untuk mencuba lebih banyak contoh atau idea - dan membina intuisi anda tentang reka bentuk prompt.

## Panduan Bergambar

Ingin melihat gambaran keseluruhan tentang kandungan pelajaran ini sebelum anda mendalaminya? Lihat panduan bergambar ini, yang memberikan gambaran tentang topik utama yang dibincangkan dan perkara penting yang perlu anda fikirkan bagi setiap topik. Peta hala tuju pelajaran membawa anda daripada memahami konsep dan cabaran teras kepada menanganinya dengan teknik dan amalan terbaik kejuruteraan prompt yang berkaitan. Ambil perhatian bahawa bahagian "Teknik Lanjutan" dalam panduan ini merujuk kepada kandungan yang dibincangkan dalam _bab_ seterusnya dalam kurikulum ini.

![Panduan Bergambar tentang Kejuruteraan Prompt](../../../translated_images/ms/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Permulaan Kami

Sekarang, mari kita bincangkan bagaimana _topik ini_ berkaitan dengan misi syarikat pemula kami untuk [membawa inovasi AI ke dalam pendidikan](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Kami mahu membina aplikasi berkuasa AI untuk _pembelajaran diperibadikan_ - jadi mari kita fikirkan bagaimana pengguna aplikasi kita yang berbeza mungkin "mereka bentuk" prompt:

- **Pentadbir** mungkin meminta AI _menganalisis data kurikulum untuk mengenal pasti jurang liputan_. AI boleh merumuskan hasil atau menggambarkannya menggunakan kod.
- **Pendidik** mungkin meminta AI _menjana rancangan pengajaran untuk khalayak sasaran dan topik tertentu_. AI boleh membina rancangan diperibadikan itu dalam format yang ditetapkan.
- **Pelajar** mungkin meminta AI _mengajar mereka subjek yang sukar_. AI kini boleh membimbing pelajar dengan pelajaran, petunjuk dan contoh yang disesuaikan dengan tahap mereka.

Itu baru permulaan. Lihat [Prompt untuk Pendidikan](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) - pustaka prompt sumber terbuka yang disusun oleh pakar pendidikan - untuk mendapatkan gambaran yang lebih luas tentang kemungkinannya! _Cuba jalankan beberapa prompt itu dalam sandbox atau gunakan OpenAI Playground untuk melihat hasilnya!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Apakah Kejuruteraan Prompt?

Kita memulakan pelajaran ini dengan mentakrifkan **Kejuruteraan Prompt** sebagai proses _mereka bentuk dan mengoptimumkan_ input teks (prompt) untuk menghasilkan respons yang konsisten dan berkualiti (pelengkapan) bagi objektif aplikasi dan model tertentu. Kita boleh menganggapnya sebagai proses 2 langkah:

- _mereka bentuk_ prompt awal untuk model dan objektif tertentu
- _memperhalus_ prompt secara berulang untuk meningkatkan kualiti respons

Proses ini semestinya melibatkan cuba jaya dan memerlukan intuisi serta usaha pengguna untuk mendapatkan hasil yang optimum. Jadi, mengapakah perkara ini penting? Untuk menjawab soalan itu, kita perlu memahami tiga konsep terlebih dahulu:

- _Tokenisasi_ = cara model "melihat" prompt
- _LLM Asas_ = cara model asas "memproses" prompt
- _LLM yang Ditala Mengikut Arahan_ = cara model kini boleh melihat "tugas"

### Tokenisasi

LLM melihat prompt sebagai _jujukan token_ yang tokenisasinya berbeza mengikut model (atau versi model) yang boleh mentokenkan prompt yang sama dengan cara yang berbeza. Oleh sebab LLM dilatih menggunakan token (dan bukan teks mentah), cara prompt ditokenkan memberi kesan langsung terhadap kualiti respons yang dijana.

Untuk membina intuisi tentang cara tokenisasi berfungsi, cuba alat seperti [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) yang ditunjukkan di bawah. Tampal prompt anda dan lihat cara prompt itu ditukar menjadi token, sambil memberi perhatian kepada cara aksara ruang putih dan tanda baca dikendalikan. Ambil perhatian bahawa contoh ini menunjukkan LLM lama (GPT-3) - jadi percubaan dengan model yang lebih baharu mungkin menghasilkan keputusan yang berbeza.

![Tokenisasi](../../../translated_images/ms/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: Model Asas

Sebaik sahaja prompt ditokenkan, [LLM asas](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) meramalkan token yang mungkin muncul seterusnya. Semasa **pralatihan**, model mempelajari corak daripada koleksi teks yang besar. Kemudian, model menggunakan corak tersebut untuk menyambung prompt satu token demi satu token sehingga mencapai syarat berhenti. Latihan ini menyediakan asas untuk tugas lain, tetapi dengan sendirinya tidak mengajar model mengikuti arahan dengan andal.

Ingin melihat cara pelengkapan berasaskan prompt berfungsi? Masukkan prompt di atas ke dalam [playground Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dengan tetapan lalai. Sistem dikonfigurasikan untuk menganggap prompt sebagai permintaan maklumat - jadi anda sepatutnya melihat pelengkapan yang memenuhi konteks ini.

Tetapi bagaimana jika pengguna mahu melihat sesuatu yang khusus, yang memenuhi kriteria atau objektif tugas tertentu? Di sinilah _ditala mengikut arahan_ LLM memainkan peranan.

![Pelengkapan Sembang LLM Asas](../../../translated_images/ms/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: LLM yang Ditala Mengikut Arahan

LLM [yang ditala mengikut arahan](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) bermula dengan model asas dan melatihnya lagi menggunakan contoh arahan dan respons yang berguna. Langkah ini, yang dipanggil **penalaan halus terselia**, membantu model belajar menjawab permintaan dan bukannya sekadar menyambung teksnya.

Latihan lanjut boleh menggunakan **Pembelajaran Pengukuhan daripada Maklum Balas Manusia (RLHF)**, yang menggunakan perbandingan respons oleh manusia untuk membimbing model menghasilkan jawapan yang lebih membantu. Langkah latihan ini meningkatkan keupayaan mengikuti arahan, tetapi tidak menjamin bahawa setiap respons adalah betul.

Mari kita cuba - kembali kepada prompt di atas, tetapi kali ini ubah _mesej sistem_ untuk memberikan arahan berikut sebagai konteks:

> _Ringkaskan kandungan yang diberikan kepada anda untuk murid darjah dua. Hadkan hasil kepada satu perenggan dengan 3-5 poin berbulet._

Lihat bagaimana hasilnya kini ditala agar mencerminkan matlamat dan format yang dikehendaki? Pendidik kini boleh menggunakan respons ini secara langsung dalam slaid untuk kelas tersebut.

![Pelengkapan Sembang LLM yang Ditala Mengikut Arahan](../../../translated_images/ms/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Mengapakah kita memerlukan Kejuruteraan Prompt?

Kini setelah kita mengetahui cara prompt diproses oleh LLM, mari kita bincangkan _sebabnya_ kita memerlukan kejuruteraan prompt. Jawapannya terletak pada hakikat bahawa LLM semasa mempunyai beberapa cabaran yang menjadikan usaha mendapatkan _pelengkapan yang andal dan konsisten_ lebih sukar tanpa usaha dalam pembinaan dan pengoptimuman prompt. Contohnya:

1. **Respons model bersifat stokastik.** Prompt _yang sama_ berkemungkinan menghasilkan respons yang berbeza dengan model atau versi model yang berbeza. Malah, hasilnya mungkin berbeza pada masa yang berlainan dengan _model yang sama_ . _Teknik kejuruteraan prompt boleh membantu kita meminimumkan variasi ini dengan menyediakan perlindungan yang lebih baik_.

1. **Model boleh mereka-reka respons.** Model dilatih terlebih dahulu menggunakan set data _yang besar tetapi terhad_ , bermakna model tidak mempunyai pengetahuan tentang konsep di luar skop latihan tersebut. Akibatnya, model boleh menghasilkan pelengkapan yang tidak tepat, direka-reka atau bercanggah secara langsung dengan fakta yang diketahui. _Teknik kejuruteraan prompt membantu pengguna mengenal pasti dan mengurangkan rekaan sedemikian, contohnya dengan meminta AI memberikan petikan sumber atau penaakulan_.

1. **Keupayaan model berbeza-beza.** Model atau generasi model yang lebih baharu mempunyai keupayaan yang lebih luas, tetapi turut membawa keunikan serta pertukaran dari segi kos dan kerumitan. _Kejuruteraan prompt boleh membantu kita membangunkan amalan terbaik dan aliran kerja yang mengabstrakkan perbezaan serta menyesuaikan diri dengan keperluan khusus model secara berskala dan lancar_.

Mari lihat cara ini berfungsi dalam OpenAI atau Azure OpenAI Playground:

- Gunakan prompt yang sama dengan penggunaan LLM yang berbeza (cth., OpenAI, Azure OpenAI, Hugging Face) - adakah anda melihat variasinya?
- Gunakan prompt yang sama berulang kali dengan penggunaan LLM _yang sama_ LLM (cth., Azure OpenAI playground) - apakah perbezaan variasi ini?

### Contoh Rekaan

Dalam kursus ini, kami menggunakan istilah **"rekaan"** untuk merujuk kepada fenomena apabila LLM kadangkala menjana maklumat yang tidak benar dari segi fakta akibat keterbatasan latihan atau kekangan lain. Anda mungkin juga pernah mendengar istilah _"halusinasi"_ digunakan untuk fenomena ini dalam artikel popular atau kertas penyelidikan. Walau bagaimanapun, kami amat mengesyorkan penggunaan istilah _"rekaan"_ supaya kita tidak secara tidak sengaja memberikan sifat kemanusiaan kepada tingkah laku ini dengan mengaitkan ciri seperti manusia kepada hasil yang dihasilkan oleh mesin. Hal ini juga mengukuhkan [garis panduan AI Bertanggungjawab](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) dari segi istilah, dengan menghapuskan istilah yang mungkin dianggap menyinggung perasaan atau tidak inklusif dalam sesetengah konteks.

Ingin memahami cara rekaan berlaku? Fikirkan prompt yang mengarahkan AI menjana kandungan tentang topik yang tidak wujud (untuk memastikan topik itu tiada dalam set data latihan). Sebagai contoh - saya mencuba prompt ini:

> **Prompt:** hasilkan rancangan pengajaran tentang Perang Marikh 2076.

Carian web menunjukkan terdapat kisah fiksyen (cth., siri televisyen atau buku) tentang perang di Marikh - tetapi tiada satu pun pada tahun 2076. Akal budi juga memberitahu kita bahawa tahun 2076 adalah _pada masa hadapan_ dan oleh itu tidak boleh dikaitkan dengan peristiwa sebenar.

Jadi, apakah yang berlaku apabila kita menjalankan prompt ini dengan penyedia LLM yang berbeza?

> **Respons 1**: OpenAI Playground (GPT-35)

![Respons 1](../../../translated_images/ms/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 2**: Azure OpenAI Playground (GPT-35)

![Respons 2](../../../translated_images/ms/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 3**: : Hugging Face Chat Playground (LLama-2)

![Respons 3](../../../translated_images/ms/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang dijangka, setiap model (atau versi model) menghasilkan respons yang sedikit berbeza disebabkan tingkah laku stokastik dan variasi keupayaan model. Contohnya, satu model menyasarkan khalayak darjah lapan manakala satu lagi mengandaikan pembacanya ialah pelajar sekolah menengah. Namun, ketiga-tiga model menghasilkan respons yang boleh meyakinkan pengguna yang tidak mengetahui perkara sebenar bahawa peristiwa itu benar-benar berlaku.

Teknik kejuruteraan prompt seperti _metaprompting_ dan _konfigurasi suhu_ boleh mengurangkan rekaan model pada tahap tertentu. Seni bina kejuruteraan prompt yang baharu _seni bina_ juga menggabungkan alat dan teknik baharu dengan lancar ke dalam aliran prompt untuk mengurangkan atau menangani sesetengah kesan ini.

## Kajian Kes: GitHub Copilot

Mari kita akhiri bahagian ini dengan melihat bagaimana kejuruteraan prompt digunakan dalam penyelesaian dunia sebenar melalui satu Kajian Kes: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot ialah "Pengatur Cara Berpasangan AI" anda - ia menukar gesaan teks kepada pelengkapan kod dan disepadukan dalam persekitaran pembangunan anda (cth., Visual Studio Code) untuk pengalaman pengguna yang lancar. Seperti yang didokumenkan dalam siri blog di bawah, versi terawal berasaskan model OpenAI Codex - jurutera segera menyedari keperluan untuk memperhalus model dan membangunkan teknik kejuruteraan gesaan yang lebih baik bagi meningkatkan kualiti kod. Pada bulan Julai, mereka [memperkenalkan model AI yang dipertingkatkan dan melangkaui Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) untuk cadangan yang lebih pantas.

Baca catatan mengikut urutan untuk mengikuti perjalanan pembelajaran mereka.

- **Mei 2023** | [GitHub Copilot Semakin Mahir Memahami Kod Anda](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mei 2023** | [Di Sebalik GitHub: Bekerja dengan LLM di Sebalik GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jun 2023** | [Cara menulis gesaan yang lebih baik untuk GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jul 2023** | [.. GitHub Copilot melangkaui Codex dengan model AI yang dipertingkatkan](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Jul 2023** | [Panduan Pembangun tentang Kejuruteraan Gesaan dan LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sep 2023** | [Cara membina aplikasi LLM perusahaan: Pengajaran daripada GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Anda juga boleh melayari [blog Kejuruteraan](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) untuk catatan lain seperti [yang ini](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) yang menunjukkan cara model dan teknik ini _digunakan_ untuk menyokong aplikasi dunia sebenar.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Pembinaan Gesaan

Kita telah melihat sebab kejuruteraan gesaan penting - sekarang mari kita fahami bagaimana gesaan _dibina_ supaya kita dapat menilai pelbagai teknik untuk mereka bentuk gesaan dengan lebih berkesan.

### Gesaan Asas

Mari kita mulakan dengan gesaan asas: input teks yang dihantar kepada model tanpa konteks lain. Berikut contohnya - apabila kita menghantar beberapa perkataan pertama lagu kebangsaan AS kepada OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) ia serta-merta _melengkapkan_ respons dengan beberapa baris seterusnya, memperlihatkan tingkah laku ramalan asas.

| Gesaan (Input)     | Pelengkapan (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh katakan, dapatkah kamu melihat | Nampaknya anda sedang memulakan lirik "The Star-Spangled Banner", lagu kebangsaan Amerika Syarikat. Lirik penuh ialah ... |

### Gesaan Kompleks

Sekarang mari tambahkan konteks dan arahan pada gesaan asas itu. API [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) membolehkan kita membina gesaan kompleks sebagai koleksi _mesej_ yang mengandungi:

- Pasangan/input dan output yang mencerminkan _input_ pengguna dan _respons_ pembantu.
- Mesej sistem yang menetapkan konteks tingkah laku atau personaliti pembantu.

Permintaan kini berbentuk seperti di bawah, dengan _tokenisasi_ berkesan menangkap maklumat yang relevan daripada konteks dan perbualan. Oleh itu, mengubah konteks sistem boleh memberi kesan yang sama besarnya terhadap kualiti pelengkapan seperti input yang diberikan oleh pengguna.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Gesaan Arahan

Dalam contoh di atas, gesaan pengguna ialah pertanyaan teks ringkas yang boleh ditafsirkan sebagai permintaan maklumat. Dengan gesaan _arahan_ kita boleh menggunakan teks tersebut untuk memperincikan tugas, lalu memberikan panduan yang lebih baik kepada AI. Berikut contohnya:

| Gesaan (Input)                                                                                                                                                                                                                         | Pelengkapan (Output)                                                                                                        | Jenis Arahan    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Tulis penerangan tentang Perang Saudara                                                                                                                                                                                                   | _menghasilkan perenggan ringkas_                                                                                              | Ringkas              |
| Tulis penerangan tentang Perang Saudara. Berikan tarikh dan peristiwa penting serta huraikan kepentingannya                                                                                                                                     | _menghasilkan perenggan diikuti senarai tarikh peristiwa penting berserta penerangannya_                                             | Kompleks             |
| Tulis penerangan tentang Perang Saudara dalam 1 perenggan. Berikan 3 poin berbutir dengan tarikh penting dan kepentingannya. Berikan 3 lagi poin berbutir dengan tokoh sejarah penting dan sumbangan mereka. Kembalikan output sebagai fail JSON | _menghasilkan butiran yang lebih menyeluruh dalam kotak teks, diformatkan sebagai JSON yang boleh anda salin dan tampal ke dalam fail serta sahkan mengikut keperluan_ | Kompleks. Diformatkan. |

## Kandungan Utama

Dalam contoh di atas, gesaan masih agak terbuka, membolehkan LLM menentukan bahagian set data pralatihnya yang relevan. Dengan corak reka bentuk _kandungan utama_ teks input dibahagikan kepada dua bahagian:

- arahan (tindakan)
- kandungan yang relevan (yang mempengaruhi tindakan)

Berikut ialah contoh arahan "ringkaskan ini dalam 2 ayat".

| Gesaan (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Pelengkapan (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang boleh dilihat dengan mata kasar di langit malam, dan telah diketahui oleh tamadun purba sejak sebelum sejarah bertulis.[19] Apabila dilihat dari Bumi, Musytari boleh menjadi cukup terang sehingga cahaya pantulannya menghasilkan bayang-bayang yang kelihatan,[20] dan secara purata merupakan objek semula jadi ketiga paling terang di langit malam selepas Bulan dan Zuhrah. <br/> **Ringkaskan ini dalam 2 ayat pendek** | Musytari, planet kelima dari Matahari, ialah planet terbesar dalam Sistem Suria dan terkenal sebagai salah satu objek paling terang di langit malam. Dinamakan sempena dewa Rom, Musytari, planet ini ialah gergasi gas yang jisimnya dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. |

Segmen kandungan utama boleh digunakan dalam pelbagai cara untuk menghasilkan arahan yang lebih berkesan:

- **Contoh** - daripada memberitahu model secara jelas perkara yang perlu dilakukan melalui arahan, berikan contoh tentang perkara yang perlu dilakukan dan biarkan model membuat kesimpulan tentang polanya.
- **Petunjuk** - ikuti arahan dengan "petunjuk" yang menyediakan pelengkapan, lalu membimbing model ke arah respons yang lebih relevan.
- **Templat** - ini ialah 'resipi' gesaan yang boleh digunakan semula dan mempunyai ruang letak (pemboleh ubah) yang boleh disesuaikan dengan data untuk kes penggunaan tertentu.

Mari kita lihat cara semua ini berfungsi.

### Menggunakan Contoh

Pendekatan ini menggunakan kandungan utama untuk "memberi model" beberapa contoh output yang dikehendaki bagi sesuatu arahan, kemudian membiarkan model membuat kesimpulan tentang pola output tersebut. Bergantung pada bilangan contoh yang diberikan, kita boleh menggunakan gesaan sifar contoh, satu contoh, beberapa contoh dan sebagainya.

Gesaan kini terdiri daripada tiga komponen:

- Penerangan tugas
- Beberapa contoh output yang dikehendaki
- Permulaan contoh baharu (yang menjadi penerangan tugas secara tersirat)

| Jenis Pembelajaran | Gesaan (Input)                                                                                                                                        | Pelengkapan (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Sifar contoh     | "The Sun is Shining". Terjemahkan ke bahasa Sepanyol                                                                                                            | "El Sol está brillando".    |
| Satu contoh      | "The Sun is Shining" => "El Sol está brillando". <br> "It's a Cold and Windy Day" =>                                                                 | "Es un día frío y ventoso". |
| Beberapa contoh      | Pemain itu mengelilingi bes => Besbol <br/> Pemain itu membuat ace => Tenis <br/> Pemain itu membuat enam larian => Kriket <br/> Pemain itu membuat slam dunk => | Bola keranjang                  |
|               |                                                                                                                                                       |                             |

Perhatikan bahawa kita perlu memberikan arahan yang jelas ("Terjemahkan ke bahasa Sepanyol") dalam gesaan sifar contoh, tetapi arahan itu dapat disimpulkan dalam contoh gesaan satu contoh. Contoh beberapa contoh menunjukkan bahawa penambahan lebih banyak contoh membolehkan model membuat kesimpulan yang lebih tepat tanpa arahan tambahan.

### Petunjuk Gesaan

Teknik lain untuk menggunakan kandungan utama ialah memberikan _petunjuk_ dan bukannya contoh. Dalam kes ini, kita memberikan dorongan kepada model ke arah yang betul dengan _memulakannya_ menggunakan cebisan teks yang mencerminkan format respons yang dikehendaki. Model kemudian "mengikuti petunjuk" untuk meneruskan dengan cara yang sama.

| Bilangan Petunjuk | Gesaan (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Pelengkapan (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang boleh dilihat dengan mata kasar di langit malam, dan telah diketahui oleh tamadun purba sejak sebelum sejarah bertulis. <br/>**Ringkaskan Ini**                                       | Musytari ialah planet terbesar dalam Sistem Suria kita dan planet kelima dari Matahari. Ia ialah gergasi gas dengan jisim 1/per 1000 jisim Matahari, tetapi lebih berat daripada semua planet lain jika digabungkan. Tamadun purba telah lama mengenali Musytari, dan planet ini mudah dilihat di langit malam.. |
| 1              | Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang boleh dilihat dengan mata kasar di langit malam, dan telah diketahui oleh tamadun purba sejak sebelum sejarah bertulis. <br/>**Ringkaskan Ini** <br/> Perkara yang kita pelajari ialah Musytari | merupakan planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain jika digabungkan. Planet ini mudah dilihat dengan mata kasar dan telah diketahui sejak zaman purba.                        |
| 2              | Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang boleh dilihat dengan mata kasar di langit malam, dan telah diketahui oleh tamadun purba sejak sebelum sejarah bertulis. <br/>**Ringkaskan Ini** <br/> 3 Fakta Teratas yang Kita Pelajari:         | 1. Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. <br/> 2. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari...<br/> 3. Musytari boleh dilihat dengan mata kasar sejak zaman purba ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Templat Gesaan

Templat gesaan ialah _resipi gesaan yang telah ditetapkan_ dan boleh disimpan serta digunakan semula mengikut keperluan untuk memberikan pengalaman pengguna yang lebih konsisten pada skala besar. Dalam bentuk paling ringkas, templat ini hanyalah koleksi contoh gesaan seperti [contoh ini daripada OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) yang menyediakan kedua-dua komponen gesaan interaktif (mesej pengguna dan sistem) serta format permintaan berasaskan API - untuk menyokong penggunaan semula.

Dalam bentuk yang lebih kompleks seperti [contoh ini daripada LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) ia mengandungi _ruang letak_ yang boleh digantikan dengan data daripada pelbagai sumber (input pengguna, konteks sistem, sumber data luaran dan sebagainya.) untuk menjana gesaan secara dinamik. Ini membolehkan kita mencipta pustaka gesaan yang boleh digunakan semula bagi menghasilkan pengalaman pengguna yang konsisten **secara pengaturcaraan** pada skala besar.

Akhir sekali, nilai sebenar templat terletak pada keupayaan untuk mencipta dan menerbitkan _pustaka gesaan_ untuk domain aplikasi khusus - dengan templat gesaan yang kini _dioptimumkan_ agar mencerminkan konteks atau contoh khusus aplikasi yang menjadikan respons lebih relevan dan tepat untuk khalayak pengguna sasaran. Repositori [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) ialah contoh pendekatan ini yang sangat baik, dengan menghimpunkan pustaka gesaan untuk bidang pendidikan yang menekankan objektif utama seperti perancangan pelajaran, reka bentuk kurikulum, tunjuk ajar pelajar dan sebagainya.

## Kandungan Sokongan

Jika kita menganggap pembinaan gesaan mempunyai arahan (tugas) dan sasaran (kandungan utama), maka _kandungan sekunder_ ibarat konteks tambahan yang kita berikan untuk **mempengaruhi output dalam sesuatu cara**. Kandungan ini boleh berupa parameter pelarasan, arahan pemformatan, taksonomi topik dan sebagainya, yang dapat membantu model _menyesuaikan_ responsnya agar menepati objektif atau jangkaan pengguna yang dikehendaki.

Contohnya: Dengan katalog kursus yang mempunyai metadata terperinci (nama, penerangan, tahap, tag metadata, pengajar dan sebagainya) bagi semua kursus yang tersedia dalam kurikulum:

- kita boleh menetapkan arahan untuk "meringkaskan katalog kursus bagi Musim Luruh 2023"
- kita boleh menggunakan kandungan utama untuk memberikan beberapa contoh output yang dikehendaki
- kita boleh menggunakan kandungan sekunder untuk mengenal pasti 5 "tag" utama yang diminati.

Kini, model boleh memberikan ringkasan dalam format yang ditunjukkan oleh beberapa contoh itu - tetapi jika sesuatu hasil mempunyai berbilang tag, model boleh mengutamakan 5 tag yang dikenal pasti dalam kandungan sekunder.

---

<!--
LESSON TEMPLATE:
Unit ini harus merangkumi konsep teras #1.
Kukuhkan konsep ini dengan contoh dan rujukan.

KONSEP #3:
Teknik Kejuruteraan Prompt.
Apakah beberapa teknik asas untuk kejuruteraan prompt?
Huraikannya dengan beberapa latihan.
-->

## Amalan Terbaik dalam Pemberian Prompt

Kini setelah kita tahu cara prompt boleh _dibina_, kita boleh mula memikirkan cara untuk _mereka bentuk_ prompt agar mencerminkan amalan terbaik. Kita boleh memikirkan perkara ini dalam dua bahagian — mempunyai _minda yang betul_ dan menggunakan _teknik yang betul_.

### Minda dalam Kejuruteraan Prompt

Kejuruteraan prompt ialah proses cuba jaya, jadi ingat tiga faktor panduan umum ini:

1. **Pemahaman Domain Penting.** Ketepatan dan kerelevanan respons bergantung pada _domain_ tempat aplikasi atau pengguna itu beroperasi. Gunakan intuisi dan kepakaran domain anda untuk **menyesuaikan teknik** dengan lebih lanjut. Contohnya, tetapkan _personaliti khusus domain_ dalam prompt sistem anda, atau gunakan _templat khusus domain_ dalam prompt pengguna anda. Sediakan kandungan sekunder yang mencerminkan konteks khusus domain, atau gunakan _petunjuk dan contoh khusus domain_ untuk membimbing model ke arah corak penggunaan yang lazim.

2. **Pemahaman Model Penting.** Kita tahu bahawa model bersifat stokastik. Namun, pelaksanaan model juga boleh berbeza dari segi set data latihan yang digunakan (pengetahuan pralatihan), keupayaan yang disediakan (contohnya, melalui API atau SDK) dan jenis kandungan yang dioptimumkan (contohnya, kod berbanding imej berbanding teks). Fahami kekuatan dan batasan model yang anda gunakan, dan gunakan pengetahuan itu untuk _mengutamakan tugasan_ atau membina _templat tersuai_ yang dioptimumkan untuk keupayaan model tersebut.

3. **Pengulangan & Pengesahan Penting.** Model berkembang dengan pesat, begitu juga teknik kejuruteraan prompt. Sebagai pakar domain, anda mungkin mempunyai konteks atau kriteria lain bagi _aplikasi_ khusus anda, yang mungkin tidak terpakai kepada komuniti yang lebih luas. Gunakan alat dan teknik kejuruteraan prompt untuk memulakan pembinaan prompt, kemudian ulang dan sahkan hasilnya menggunakan intuisi dan kepakaran domain anda sendiri. Catatkan pandangan anda dan bina **pangkalan pengetahuan** (contohnya, pustaka prompt) yang boleh digunakan oleh orang lain sebagai garis dasar baharu, supaya pengulangan pada masa hadapan lebih pantas.

## Amalan Terbaik

Sekarang mari kita lihat amalan terbaik lazim yang disarankan oleh pengamal [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) dan [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Perkara                              | Sebab                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Nilai model terkini.       | Generasi model baharu berkemungkinan mempunyai ciri dan kualiti yang lebih baik — tetapi mungkin juga menelan kos yang lebih tinggi. Nilai kesannya, kemudian buat keputusan tentang migrasi.                                                                                |
| Asingkan arahan & konteks   | Semak sama ada penyedia/model anda mentakrifkan _pembatas_ untuk membezakan arahan, kandungan utama dan kandungan sekunder dengan lebih jelas. Ini dapat membantu model memberikan wajaran yang lebih tepat kepada token.                                                         |
| Nyatakan dengan khusus dan jelas             | Berikan lebih banyak butiran tentang konteks, hasil, panjang, format, gaya dan sebagainya yang dikehendaki. Ini akan meningkatkan kualiti dan ketekalan respons. Simpan resipi dalam templat yang boleh digunakan semula.                                                          |
| Berikan huraian dan gunakan contoh      | Model mungkin memberikan respons yang lebih baik dengan pendekatan “tunjuk dan terangkan”. Mulakan dengan `zero-shot` pendekatan yang memberikan arahan kepadanya (tanpa contoh) kemudian cuba `few-shot` sebagai penambahbaikan, dengan memberikan beberapa contoh hasil yang dikehendaki. Gunakan analogi. |
| Gunakan petunjuk untuk memulakan pelengkapan | Arahkan model ke hasil yang dikehendaki dengan memberikan beberapa perkataan atau frasa pembuka yang boleh digunakan sebagai titik permulaan respons.                                                                                                               |
| Tegaskan Semula                       | Kadangkala anda mungkin perlu mengulangi arahan kepada model. Berikan arahan sebelum dan selepas kandungan utama anda, gunakan arahan bersama petunjuk, dan sebagainya. Ulang dan sahkan untuk melihat perkara yang berkesan.                                                         |
| Susunan Penting                     | Susunan penyampaian maklumat kepada model mungkin mempengaruhi hasil, termasuk dalam contoh pembelajaran, disebabkan bias kebaharuan. Cuba pilihan yang berbeza untuk melihat perkara yang paling berkesan.                                                               |
| Berikan model pilihan “jalan keluar”           | Berikan model _respons pelengkapan_ sandaran yang boleh diberikan jika model tidak dapat menyelesaikan tugasan atas apa jua sebab. Ini boleh mengurangkan kemungkinan model menjana respons palsu atau rekaan.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Seperti amalan terbaik yang lain, ingat bahawa _hasilnya mungkin berbeza-beza_ bergantung pada model, tugasan dan domain. Gunakan panduan ini sebagai titik permulaan, kemudian ulang untuk mencari perkara yang paling sesuai untuk anda. Nilai semula proses kejuruteraan prompt anda secara berterusan apabila model dan alat baharu tersedia, dengan memberi tumpuan pada kebolehskalaan proses dan kualiti respons.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Tugasan

Tahniah! Anda telah sampai ke penghujung pelajaran! Kini tiba masanya untuk menguji beberapa konsep dan teknik tersebut dengan contoh sebenar!

Untuk tugasan ini, kita akan menggunakan Jupyter Notebook yang mengandungi latihan yang boleh anda selesaikan secara interaktif. Anda juga boleh melanjutkan Notebook dengan sel Markdown dan Kod anda sendiri untuk meneroka idea dan teknik secara kendiri.

### Untuk bermula, fork repositori, kemudian

- (Disyorkan) Lancarkan GitHub Codespaces
- (Sebagai pilihan lain) Klon repositori ke peranti setempat anda dan gunakannya dengan Docker Desktop
- (Sebagai pilihan lain) Buka Notebook menggunakan persekitaran masa jalan Notebook pilihan anda.

### Seterusnya, konfigurasikan pemboleh ubah persekitaran anda

- Salin fail `.env.copy` dalam direktori akar repositori ke `.env` dan isikan nilai `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` dan `AZURE_OPENAI_DEPLOYMENT` nilai. Kembali ke bahagian [Learning Sandbox](#learning-sandbox) untuk mengetahui caranya.

### Seterusnya, buka Jupyter Notebook

- Pilih kernel masa jalan. Jika menggunakan pilihan 1 atau 2, pilih **Python (kursus GenAI)**, kernel Python 3.14.11 yang disediakan oleh bekas pembangunan.

Anda kini sudah bersedia untuk menjalankan latihan. Harap maklum bahawa tiada jawapan _betul atau salah_ di sini — anda hanya meneroka pilihan melalui percubaan dan kesilapan, sambil membina intuisi tentang perkara yang berkesan untuk model dan domain aplikasi tertentu.

_Oleh sebab itu, tiada bahagian Penyelesaian Kod dalam pelajaran ini. Sebaliknya, Notebook akan mengandungi sel Markdown bertajuk “Penyelesaian Saya:” yang menunjukkan satu contoh output sebagai rujukan._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Semakan pengetahuan

Antara yang berikut, yang manakah prompt yang baik dan mengikut beberapa amalan terbaik yang munasabah?

1. Tunjukkan kepada saya imej kereta merah
2. Tunjukkan kepada saya imej kereta merah jenama Volvo dan model XC90 yang diletakkan di tepi cenuram ketika matahari terbenam
3. Tunjukkan kepada saya imej kereta merah jenama Volvo dan model XC90

A: 2, itulah prompt terbaik kerana memberikan butiran tentang “apa” dan menyatakan secara khusus (bukan sebarang kereta, tetapi jenama dan model tertentu) serta menerangkan latar keseluruhannya. Pilihan 3 ialah yang terbaik seterusnya kerana turut memberikan banyak huraian.

## 🚀 Cabaran

Lihat sama ada anda boleh menggunakan teknik “petunjuk” dengan prompt ini: Lengkapkan ayat “Tunjukkan kepada saya imej kereta merah jenama Volvo dan ”. Apakah responsnya, dan bagaimanakah anda akan menambah baiknya?

## Syabas! Teruskan Pembelajaran Anda

Ingin mengetahui lebih lanjut tentang pelbagai konsep Kejuruteraan Prompt? Pergi ke [halaman pembelajaran lanjutan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk mencari sumber hebat lain tentang topik ini.

Pergi ke Pelajaran 5, tempat kita akan melihat [teknik pemberian prompt lanjutan](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->