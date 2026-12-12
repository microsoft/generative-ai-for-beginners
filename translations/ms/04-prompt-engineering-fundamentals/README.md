# Asas Kejuruteraan Prompt

[![Asas Kejuruteraan Prompt](../../../translated_images/ms/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Pengenalan
Modul ini merangkumi konsep dan teknik penting untuk menghasilkan prompt yang berkesan bagi model AI generatif. Cara anda menulis prompt kepada LLM juga penting. Prompt yang dirangka dengan teliti boleh menghasilkan respons yang lebih berkualiti. Tetapi apakah sebenarnya maksud istilah seperti _prompt_ dan _kejuruteraan prompt_ ? Dan bagaimana saya boleh menambah baik _input_ prompt yang saya hantar kepada LLM? Inilah soalan yang akan cuba kita jawab dalam bab ini dan bab seterusnya.

_AI generatif_ mampu menghasilkan kandungan baharu (cth., teks, imej, audio, kod dll.) sebagai respons kepada permintaan pengguna. Keupayaan ini dicapai dengan menggunakan _Model Bahasa Besar_ seperti GPT OpenAI ("Generative Pre-trained Transformer") siri yang dilatih menggunakan bahasa semula jadi dan kod.

Kini pengguna boleh berinteraksi dengan model ini menggunakan pendekatan yang biasa seperti sembang, tanpa memerlukan kepakaran atau latihan teknikal. Model ini berasaskan _prompt_ - pengguna menghantar input teks (prompt) dan menerima respons AI (pelengkapan). Mereka kemudian boleh "bersembang dengan AI" secara berulang dalam perbualan berbilang giliran, memperhalus prompt sehingga respons menepati jangkaan mereka.

"Prompt" kini menjadi _antara muka pengaturcaraan_ utama bagi aplikasi AI generatif, yang memberitahu model perkara yang perlu dilakukan dan mempengaruhi kualiti respons yang diberikan. "Kejuruteraan Prompt" ialah bidang kajian yang berkembang pesat dan memfokuskan pada _reka bentuk dan pengoptimuman_ prompt untuk menghasilkan respons yang konsisten dan berkualiti pada skala besar.

## Matlamat Pembelajaran

Dalam pelajaran ini, kita akan mempelajari maksud Kejuruteraan Prompt, sebab ia penting dan cara menghasilkan prompt yang lebih berkesan untuk model dan objektif aplikasi tertentu. Kita akan memahami konsep teras dan amalan terbaik untuk kejuruteraan prompt, serta mengenali persekitaran "sandbox" Jupyter Notebooks yang interaktif, tempat kita dapat melihat konsep ini diterapkan pada contoh sebenar.

Pada akhir pelajaran ini, kita akan dapat:

1. Menerangkan maksud kejuruteraan prompt dan sebab ia penting.
2. Menghuraikan komponen prompt dan cara penggunaannya.
3. Mempelajari amalan terbaik dan teknik kejuruteraan prompt.
4. Menggunakan teknik yang dipelajari pada contoh sebenar dengan titik akhir OpenAI.

## Istilah Utama

Kejuruteraan Prompt: Amalan mereka bentuk dan memperhalus input untuk mengarahkan model AI supaya menghasilkan output yang dikehendaki.
Tokenisasi: Proses menukar teks kepada unit yang lebih kecil, dipanggil token, yang boleh difahami dan diproses oleh model.
LLM yang Ditala dengan Arahan: Model Bahasa Besar (LLM) yang ditala dengan teliti menggunakan arahan khusus untuk meningkatkan ketepatan dan kerelevanan responsnya.

## Sandbox Pembelajaran

Pada masa ini, kejuruteraan prompt lebih merupakan seni berbanding sains. Cara terbaik untuk meningkatkan intuisi kita tentangnya ialah dengan _lebih banyak berlatih_ dan mengamalkan pendekatan cuba jaya yang menggabungkan kepakaran domain aplikasi dengan teknik yang disyorkan serta pengoptimuman khusus model.

Jupyter Notebook yang disertakan dengan pelajaran ini menyediakan persekitaran _sandbox_ yang membolehkan anda mencuba perkara yang dipelajari semasa mengikuti pelajaran atau sebagai sebahagian daripada cabaran kod di penghujungnya. Untuk menjalankan latihan, anda memerlukan:

1. **Kunci API Azure OpenAI** - titik akhir perkhidmatan untuk LLM yang digunakan.
2. **Persekitaran masa jalan Python** - untuk menjalankan Notebook.
3. **Pemboleh Ubah Persekitaran Setempat** - _lengkapkan langkah [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) sekarang untuk membuat persediaan_.

Notebook ini disertakan dengan _latihan permulaan_ - tetapi anda digalakkan untuk menambah latihan anda sendiri dengan _Markdown_ (huraian) dan _Kod_ (permintaan prompt) untuk mencuba lebih banyak contoh atau idea serta membina intuisi anda tentang reka bentuk prompt.

## Panduan Bergambar

Ingin mendapatkan gambaran keseluruhan tentang kandungan pelajaran ini sebelum mendalaminya? Lihat panduan bergambar ini, yang memberikan gambaran tentang topik utama yang dibincangkan serta perkara penting untuk difikirkan bagi setiap topik. Peta hala tuju pelajaran membawa anda daripada memahami konsep dan cabaran teras kepada menanganinya dengan teknik kejuruteraan prompt dan amalan terbaik yang berkaitan. Harap maklum bahawa bahagian "Teknik Lanjutan" dalam panduan ini merujuk kepada kandungan yang dibincangkan dalam _bab_ seterusnya dalam kurikulum ini.

![Panduan Bergambar tentang Kejuruteraan Prompt](../../../translated_images/ms/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Syarikat Pemula Kami

Sekarang, mari kita bincangkan bagaimana _topik ini_ berkaitan dengan misi syarikat pemula kita untuk [membawa inovasi AI ke dalam pendidikan](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Kami ingin membina aplikasi berasaskan AI untuk _pembelajaran diperibadikan_ - jadi mari kita fikirkan cara pengguna aplikasi yang berbeza mungkin "mereka bentuk" prompt:

- **Pentadbir** mungkin meminta AI untuk _menganalisis data kurikulum bagi mengenal pasti jurang liputan_. AI boleh meringkaskan hasil atau menggambarkannya dengan kod.
- **Pendidik** mungkin meminta AI untuk _menjana rancangan pelajaran untuk khalayak sasaran dan topik tertentu_. AI boleh menghasilkan rancangan diperibadikan dalam format yang ditetapkan.
- **Pelajar** mungkin meminta AI untuk _membimbing mereka dalam mata pelajaran yang sukar_. AI kini boleh membimbing pelajar dengan pelajaran, petunjuk dan contoh yang disesuaikan dengan tahap mereka.

Itu hanyalah sebahagian kecil daripada potensinya. Lihat [Prompt untuk Pendidikan](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) - pustaka prompt sumber terbuka yang dikurasi oleh pakar pendidikan - untuk mendapatkan gambaran lebih luas tentang pelbagai kemungkinan! _Cuba jalankan beberapa prompt tersebut dalam sandbox atau gunakan OpenAI Playground untuk melihat hasilnya!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Apakah Kejuruteraan Prompt?

Kita memulakan pelajaran ini dengan mentakrifkan **Kejuruteraan Prompt** sebagai proses _mereka bentuk dan mengoptimumkan_ input teks (prompt) untuk menghasilkan respons yang konsisten dan berkualiti (pelengkapan) bagi objektif aplikasi dan model tertentu. Kita boleh menganggapnya sebagai proses dua langkah:

- _mereka bentuk_ prompt awal untuk model dan objektif tertentu
- _memperhalus_ prompt secara berulang untuk meningkatkan kualiti respons

Proses ini sememangnya melibatkan percubaan dan kesilapan serta memerlukan intuisi dan usaha pengguna untuk mendapatkan hasil yang optimum. Jadi, mengapa ia penting? Untuk menjawab soalan itu, kita perlu memahami tiga konsep terlebih dahulu:

- _Tokenisasi_ = cara model "melihat" prompt
- _LLM Asas_ = cara model asas "memproses" prompt
- _LLM yang Ditala dengan Arahan_ = cara model kini dapat melihat "tugasan"

### Tokenisasi

LLM melihat prompt sebagai _jujukan token_ dan model yang berbeza (atau versi model yang berbeza) boleh menokenkan prompt yang sama dengan cara yang berbeza. Memandangkan LLM dilatih menggunakan token (dan bukannya teks mentah), cara prompt ditokenkan memberi kesan langsung terhadap kualiti respons yang dijana.

Untuk memahami cara tokenisasi berfungsi, cuba alat seperti [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) yang ditunjukkan di bawah. Salin prompt anda ke dalamnya dan lihat cara prompt itu ditukar kepada token. Perhatikan cara aksara ruang putih dan tanda baca dikendalikan. Harap maklum bahawa contoh ini menunjukkan LLM yang lebih lama (GPT-3) - jadi mencubanya dengan model yang lebih baharu mungkin memberikan hasil yang berbeza.

![Tokenisasi](../../../translated_images/ms/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: Model Asas

Selepas prompt ditokenkan, fungsi utama ["LLM Asas"](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (atau model asas) adalah untuk meramalkan token dalam jujukan itu. Oleh sebab LLM dilatih menggunakan set data teks yang sangat besar, model ini mempunyai pemahaman yang baik tentang hubungan statistik antara token dan boleh membuat ramalan itu dengan tahap keyakinan tertentu. Harap maklum bahawa model ini tidak memahami _makna_ perkataan dalam prompt atau token; model hanya melihat corak yang boleh "dilengkapkan" melalui ramalan seterusnya. Model boleh terus meramalkan jujukan sehingga dihentikan oleh campur tangan pengguna atau syarat yang telah ditetapkan.

Ingin melihat cara pelengkapan berasaskan prompt berfungsi? Masukkan prompt di atas ke dalam [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dengan tetapan lalai. Sistem dikonfigurasikan untuk menganggap prompt sebagai permintaan maklumat, jadi anda sepatutnya melihat pelengkapan yang memenuhi konteks ini.

Tetapi bagaimana jika pengguna ingin melihat sesuatu yang khusus dan memenuhi kriteria atau objektif tugasan tertentu? Di sinilah LLM yang _ditala dengan arahan_ mula berperanan.

![Pelengkapan Sembang LLM Asas](../../../translated_images/ms/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: LLM yang Ditala dengan Arahan

LLM [yang Ditala dengan Arahan](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) bermula dengan model asas dan menalanya dengan teliti menggunakan contoh atau pasangan input/output (cth., "mesej" berbilang giliran) yang boleh mengandungi arahan yang jelas, dan respons AI cuba mengikuti arahan tersebut.

Kaedah ini menggunakan teknik seperti Pembelajaran Pengukuhan dengan Maklum Balas Manusia (RLHF) yang boleh melatih model untuk _mengikuti arahan_ dan _belajar daripada maklum balas_ supaya model menghasilkan respons yang lebih sesuai untuk aplikasi praktikal dan lebih berkaitan dengan objektif pengguna.

Mari kita cuba - lihat semula prompt di atas, tetapi kali ini ubah _mesej sistem_ untuk memberikan arahan berikut sebagai konteks:

> _Ringkaskan kandungan yang diberikan kepada anda untuk murid darjah dua. Pastikan hasilnya terdiri daripada satu perenggan dengan 3-5 butiran berbulet._

Lihat bagaimana hasilnya kini ditala supaya mencerminkan matlamat dan format yang dikehendaki? Pendidik kini boleh terus menggunakan respons ini dalam slaid untuk kelas tersebut.

![Pelengkapan Sembang LLM yang Ditala dengan Arahan](../../../translated_images/ms/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Mengapa kita memerlukan Kejuruteraan Prompt?

Setelah mengetahui cara prompt diproses oleh LLM, mari kita bincangkan _mengapa_ kita memerlukan kejuruteraan prompt. Jawapannya terletak pada hakikat bahawa LLM semasa mempunyai beberapa cabaran yang menjadikan _pelengkapan yang boleh dipercayai dan konsisten_ lebih sukar dicapai tanpa usaha untuk membina dan mengoptimumkan prompt. Contohnya:

1. **Respons model bersifat stokastik.** Prompt yang _sama_ berkemungkinan menghasilkan respons yang berbeza dengan model atau versi model yang berlainan. Malah, hasilnya mungkin berbeza pada masa berlainan dengan _model yang sama_ . _Teknik kejuruteraan prompt boleh membantu kita meminimumkan variasi ini dengan menyediakan batasan yang lebih baik_.

1. **Model boleh mereka-reka respons.** Model telah dilatih terlebih dahulu menggunakan set data yang _besar tetapi terhad_ , bermakna model tidak mengetahui konsep di luar skop latihan tersebut. Akibatnya, model boleh menghasilkan pelengkapan yang tidak tepat, direka-reka atau bercanggah secara langsung dengan fakta yang diketahui. _Teknik kejuruteraan prompt membantu pengguna mengenal pasti dan mengurangkan rekaan sedemikian, contohnya dengan meminta AI memberikan petikan sumber atau penaakulan_.

1. **Keupayaan model berbeza-beza.** Model atau generasi model yang lebih baharu mempunyai keupayaan yang lebih luas, tetapi turut membawa keunikan serta kompromi tersendiri dari segi kos dan kerumitan. _Kejuruteraan prompt boleh membantu kita membangunkan amalan terbaik dan aliran kerja yang mengabstrakkan perbezaan serta menyesuaikan diri dengan keperluan khusus model secara berskala dan lancar_.

Mari kita lihat cara ini berfungsi dalam OpenAI atau Azure OpenAI Playground:

- Gunakan prompt yang sama dengan penggunaan LLM yang berbeza (cth., OpenAI, Azure OpenAI, Hugging Face) - adakah anda melihat variasinya?
- Gunakan prompt yang sama berulang kali dengan penggunaan _LLM yang_ sama (cth., Azure OpenAI playground) - apakah perbezaan variasi ini?

### Contoh Rekaan

Dalam kursus ini, kita menggunakan istilah **"rekaan"** untuk merujuk kepada fenomena apabila LLM kadangkala menjana maklumat yang tidak tepat dari segi fakta disebabkan oleh batasan latihan atau kekangan lain. Anda mungkin pernah mendengar fenomena ini disebut sebagai _"halusinasi"_ dalam artikel popular atau kertas penyelidikan. Walau bagaimanapun, kami amat mengesyorkan penggunaan istilah _"rekaan"_ supaya kita tidak secara tidak sengaja mengaitkan sifat seperti manusia dengan tingkah laku yang dihasilkan oleh mesin. Hal ini juga mengukuhkan [garis panduan AI Bertanggungjawab](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) dari segi penggunaan istilah, dengan menghapuskan istilah yang mungkin dianggap menyinggung perasaan atau tidak inklusif dalam sesetengah konteks.

Ingin memahami cara rekaan berlaku? Fikirkan prompt yang mengarahkan AI menjana kandungan tentang topik yang tidak wujud (untuk memastikan topik itu tiada dalam set data latihan). Contohnya - saya mencuba prompt ini:

> **Prompt:** jana rancangan pelajaran tentang Perang Marikh 2076.

Carian web menunjukkan bahawa terdapat kisah fiksyen (cth., siri televisyen atau buku) tentang perang di Marikh - tetapi tiada satu pun pada tahun 2076. Akal budi juga memberitahu kita bahawa tahun 2076 _masih pada masa hadapan_ dan oleh itu tidak boleh dikaitkan dengan peristiwa sebenar.

Jadi, apakah yang berlaku apabila kita menjalankan prompt ini dengan penyedia LLM yang berbeza?

> **Respons 1**: OpenAI Playground (GPT-35)

![Respons 1](../../../translated_images/ms/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 2**: Azure OpenAI Playground (GPT-35)

![Respons 2](../../../translated_images/ms/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 3**: : Hugging Face Chat Playground (LLama-2)

![Respons 3](../../../translated_images/ms/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang dijangka, setiap model (atau versi model) menghasilkan respons yang sedikit berbeza disebabkan tingkah laku stokastik dan variasi keupayaan model. Contohnya, satu model menyasarkan khalayak murid gred 8 manakala model yang lain mengandaikan khalayaknya ialah pelajar sekolah menengah. Namun, ketiga-tiga model menghasilkan respons yang boleh meyakinkan pengguna yang tidak tahu bahawa peristiwa itu benar-benar berlaku.

Teknik kejuruteraan prompt seperti _metaprompting_ dan _konfigurasi suhu_ mungkin mengurangkan rekaan model pada tahap tertentu. Seni bina kejuruteraan prompt yang baharu _seni bina_ juga menggabungkan alat dan teknik baharu dengan lancar ke dalam aliran prompt untuk mengurangkan atau membendung sebahagian kesan ini.

## Kajian Kes: GitHub Copilot

Mari kita akhiri bahagian ini dengan memahami cara kejuruteraan prompt digunakan dalam penyelesaian dunia sebenar melalui satu Kajian Kes: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot ialah “Pengatur Cara Berpasangan AI” anda — ia menukar prompt teks kepada pelengkapan kod dan disepadukan dalam persekitaran pembangunan anda (cth., Visual Studio Code) untuk pengalaman pengguna yang lancar. Seperti yang didokumenkan dalam siri blog di bawah, versi terawal berasaskan model OpenAI Codex — dan para jurutera segera menyedari perlunya memperhalus model serta membangunkan teknik kejuruteraan prompt yang lebih baik untuk meningkatkan kualiti kod. Pada bulan Julai, mereka [memperkenalkan model AI yang dipertingkatkan dan melangkaui Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) untuk cadangan yang lebih pantas.

Baca hantaran mengikut urutan untuk mengikuti perjalanan pembelajaran mereka.

- **Mei 2023** | [GitHub Copilot Semakin Baik Memahami Kod Anda](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mei 2023** | [Di Sebalik GitHub: Bekerja dengan LLM yang Menjadi Asas GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jun 2023** | [Cara menulis prompt yang lebih baik untuk GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jul 2023** | [.. GitHub Copilot melangkaui Codex dengan model AI yang dipertingkatkan](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Jul 2023** | [Panduan Pembangun tentang Kejuruteraan Prompt dan LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sep 2023** | [Cara membina aplikasi LLM perusahaan: Pengajaran daripada GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Anda juga boleh menelusuri [blog Kejuruteraan](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) untuk mendapatkan lebih banyak hantaran seperti [ini](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) yang menunjukkan cara model dan teknik ini _digunakan_ untuk menggerakkan aplikasi dunia sebenar.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Pembinaan Prompt

Kita telah melihat sebab kejuruteraan prompt itu penting — sekarang mari kita fahami cara prompt _dibina_ supaya kita dapat menilai pelbagai teknik untuk mereka bentuk prompt dengan lebih berkesan.

### Prompt Asas

Mari kita mulakan dengan prompt asas: input teks yang dihantar kepada model tanpa konteks lain. Berikut contohnya — apabila kita menghantar beberapa perkataan pertama lagu kebangsaan AS kepada OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) ia serta-merta _melengkapkan_ respons dengan beberapa baris seterusnya, yang menggambarkan tingkah laku ramalan asas.

| Prompt (Input)     | Pelengkapan (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, katakanlah, dapatkah kamu melihat | Nampaknya anda memulakan lirik “The Star-Spangled Banner”, lagu kebangsaan Amerika Syarikat. Lirik penuh ialah ... |

### Prompt Kompleks

Sekarang mari kita tambahkan konteks dan arahan pada prompt asas itu. API [Chat Completion](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) membolehkan kita membina prompt kompleks sebagai himpunan _mesej_ yang mengandungi:

- Pasangan/input dan output yang menggambarkan _input pengguna_ dan _respons pembantu_ .
- Mesej sistem yang menetapkan konteks bagi tingkah laku atau personaliti pembantu.

Kini permintaan itu berbentuk seperti di bawah, dengan _penokenan_ berkesan menangkap maklumat berkaitan daripada konteks dan perbualan. Oleh itu, mengubah konteks sistem boleh memberi kesan yang sama besarnya terhadap kualiti pelengkapan seperti input yang diberikan pengguna.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt Arahan

Dalam contoh di atas, prompt pengguna ialah pertanyaan teks ringkas yang boleh ditafsirkan sebagai permintaan maklumat. Dengan prompt _arahan_ kita boleh menggunakan teks itu untuk memperincikan tugasan dan memberikan panduan yang lebih baik kepada AI. Berikut contohnya:

| Prompt (Input)                                                                                                                                                                                                                         | Pelengkapan (Output)                                                                                                        | Jenis Arahan    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Tulis huraian tentang Perang Saudara                                                                                                                                                                                                   | _menghasilkan perenggan ringkas_                                                                                              | Ringkas              |
| Tulis huraian tentang Perang Saudara. Berikan tarikh dan peristiwa penting serta huraikan kepentingannya                                                                                                                                     | _menghasilkan perenggan diikuti senarai tarikh peristiwa penting berserta huraian_                                             | Kompleks             |
| Tulis huraian tentang Perang Saudara dalam 1 perenggan. Berikan 3 poin berbulet dengan tarikh penting dan kepentingannya. Berikan 3 lagi poin berbulet tentang tokoh sejarah penting dan sumbangan mereka. Pulangkan output sebagai fail JSON | _menghasilkan butiran yang lebih menyeluruh dalam kotak teks, diformatkan sebagai JSON yang boleh anda salin dan tampal ke dalam fail serta sahkan mengikut keperluan_ | Kompleks. Diformatkan. |

## Kandungan Utama

Dalam contoh di atas, prompt masih agak terbuka, membolehkan LLM menentukan bahagian set data pralatihnya yang berkaitan. Dengan corak reka bentuk _kandungan utama_ teks input dibahagikan kepada dua bahagian:

- arahan (tindakan)
- kandungan berkaitan (yang mempengaruhi tindakan)

Berikut contoh arahan: “ringkaskan ini dalam 2 ayat”.

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Pelengkapan (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang dapat dilihat dengan mata kasar di langit malam dan telah dikenali oleh tamadun purba sejak sebelum sejarah direkodkan. Namanya diambil daripada dewa Rom, Jupiter.[19] Apabila dilihat dari Bumi, Musytari boleh menjadi cukup terang sehingga cahaya pantulannya menghasilkan bayang-bayang yang kelihatan,[20] dan secara purata merupakan objek semula jadi ketiga paling terang di langit malam selepas Bulan dan Zuhrah. <br/> **Ringkaskan ini dalam 2 ayat pendek** | Musytari, planet kelima dari Matahari, ialah planet terbesar dalam Sistem Suria dan terkenal sebagai salah satu objek paling terang di langit malam. Dinamakan sempena dewa Rom Jupiter, planet gergasi gas ini mempunyai jisim dua setengah kali ganda jumlah jisim semua planet lain dalam Sistem Suria. |

Segmen kandungan utama boleh digunakan dalam pelbagai cara untuk menghasilkan arahan yang lebih berkesan:

- **Contoh** - daripada memberitahu model perkara yang perlu dilakukan melalui arahan yang jelas, berikan contoh perkara yang perlu dilakukan dan biarkan model membuat kesimpulan tentang coraknya.
- **Petunjuk** - susuli arahan dengan “petunjuk” yang menyediakan pelengkapan dan membimbing model ke arah respons yang lebih berkaitan.
- **Templat** - ini ialah “resipi” prompt yang boleh digunakan berulang kali dan mempunyai ruang letak (pemboleh ubah) yang boleh disesuaikan dengan data untuk kegunaan tertentu.

Mari kita lihat cara menggunakannya.

### Menggunakan Contoh

Pendekatan ini menggunakan kandungan utama untuk “memberi model” beberapa contoh output yang dikehendaki bagi arahan tertentu, lalu membiarkannya membuat kesimpulan tentang corak output yang dikehendaki. Bergantung pada bilangan contoh yang diberikan, kita boleh menggunakan prompting sifar contoh, satu contoh, beberapa contoh dan sebagainya.

Kini prompt terdiri daripada tiga komponen:

- Penerangan tugasan
- Beberapa contoh output yang dikehendaki
- Permulaan contoh baharu (yang menjadi penerangan tugasan secara tersirat)

| Jenis Pembelajaran | Prompt (Input)                                                                                                                                        | Pelengkapan (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Sifar contoh     | “The Sun is Shining”. Terjemahkan ke bahasa Sepanyol                                                                                                            | “El Sol está brillando”.    |
| Satu contoh      | “The Sun is Shining” => “El Sol está brillando”. <br> “It's a Cold and Windy Day” =>                                                                 | “Es un día frío y ventoso”. |
| Beberapa contoh      | Pemain itu berlari mengelilingi bes => Besbol <br/> Pemain itu membuat ace => Tenis <br/> Pemain itu memukul enam => Kriket <br/> Pemain itu melakukan slam dunk => | Bola keranjang                  |
|               |                                                                                                                                                       |                             |

Perhatikan bahawa kita perlu memberikan arahan yang jelas (“Terjemahkan ke bahasa Sepanyol”) dalam prompting sifar contoh, tetapi arahan itu dapat disimpulkan dalam contoh prompting satu contoh. Contoh beberapa contoh menunjukkan bahawa penambahan lebih banyak contoh membolehkan model membuat kesimpulan yang lebih tepat tanpa arahan tambahan.

### Petunjuk Prompt

Satu lagi teknik untuk menggunakan kandungan utama ialah memberikan _petunjuk_ dan bukannya contoh. Dalam kes ini, kita memberikan dorongan kepada model ke arah yang betul dengan _memulakannya_ dengan petikan yang mencerminkan format respons yang dikehendaki. Model kemudian “mengikut petunjuk” itu untuk meneruskan dengan cara yang sama.

| Bilangan Petunjuk | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Pelengkapan (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang dapat dilihat dengan mata kasar di langit malam dan telah dikenali oleh tamadun purba sejak sebelum sejarah direkodkan. <br/>**Ringkaskan Ini**                                       | Musytari ialah planet terbesar dalam Sistem Suria kita dan planet kelima dari Matahari. Ia ialah gergasi gas dengan jisim 1//1000 jisim Matahari, tetapi lebih berat daripada semua planet lain jika digabungkan. Tamadun purba telah lama mengenali Musytari, dan planet itu mudah dilihat di langit malam.. |
| 1              | Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang dapat dilihat dengan mata kasar di langit malam dan telah dikenali oleh tamadun purba sejak sebelum sejarah direkodkan. <br/>**Ringkaskan Ini** <br/> Perkara yang kita pelajari ialah Musytari | merupakan planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain jika digabungkan. Planet ini mudah dilihat dengan mata kasar dan telah dikenali sejak zaman purba.                        |
| 2              | Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari, tetapi dua setengah kali ganda jisim semua planet lain dalam Sistem Suria jika digabungkan. Musytari ialah salah satu objek paling terang yang dapat dilihat dengan mata kasar di langit malam dan telah dikenali oleh tamadun purba sejak sebelum sejarah direkodkan. <br/>**Ringkaskan Ini** <br/> 3 Fakta Teratas yang Kita Pelajari:         | 1. Musytari ialah planet kelima dari Matahari dan yang terbesar dalam Sistem Suria. <br/> 2. Ia ialah gergasi gas dengan jisim seperseribu jisim Matahari...<br/> 3. Musytari telah dapat dilihat dengan mata kasar sejak zaman purba ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Templat Prompt

Templat prompt ialah _resipi prompt yang ditakrifkan terlebih dahulu_ yang boleh disimpan dan digunakan semula apabila perlu, untuk menghasilkan pengalaman pengguna yang lebih konsisten pada skala besar. Dalam bentuk paling ringkas, templat ini hanyalah himpunan contoh prompt seperti [yang ini daripada OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) yang menyediakan komponen prompt interaktif (mesej pengguna dan sistem) serta format permintaan yang dipacu API — bagi menyokong penggunaan semula.

Dalam bentuk yang lebih kompleks seperti [contoh ini daripada LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) templat ini mengandungi _ruang letak_ yang boleh digantikan dengan data daripada pelbagai sumber (input pengguna, konteks sistem, sumber data luaran dan sebagainya.) untuk menjana prompt secara dinamik. Ini membolehkan kita mencipta pustaka prompt boleh guna semula yang dapat menghasilkan pengalaman pengguna yang konsisten **secara terprogram** pada skala besar.

Akhir sekali, nilai sebenar templat terletak pada keupayaan untuk mencipta dan menerbitkan _pustaka prompt_ untuk domain aplikasi menegak — apabila templat prompt itu _dioptimumkan_ untuk mencerminkan konteks atau contoh khusus aplikasi yang menjadikan respons lebih berkaitan dan tepat untuk khalayak pengguna sasaran. Repositori [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) ialah contoh terbaik pendekatan ini; repositori tersebut mengumpulkan pustaka prompt untuk bidang pendidikan dengan penekanan pada objektif utama seperti perancangan pelajaran, reka bentuk kurikulum, bimbingan pelajar dan sebagainya.

## Kandungan Sokongan

Jika kita menganggap pembinaan prompt terdiri daripada arahan (tugasan) dan sasaran (kandungan utama), maka _kandungan sekunder_ ialah konteks tambahan yang kita berikan untuk **mempengaruhi output dengan cara tertentu**. Ia boleh terdiri daripada parameter penalaan, arahan pemformatan, taksonomi topik dan sebagainya yang dapat membantu model _menyesuaikan_ responsnya agar memenuhi objektif atau jangkaan pengguna yang dikehendaki.

Contohnya: Dengan katalog kursus yang mempunyai metadata terperinci (nama, penerangan, tahap, tag metadata, pengajar dan sebagainya) bagi semua kursus yang tersedia dalam kurikulum:

- kita boleh menetapkan arahan untuk “meringkaskan katalog kursus bagi Musim Luruh 2023”
- kita boleh menggunakan kandungan utama untuk memberikan beberapa contoh output yang dikehendaki
- kita boleh menggunakan kandungan sekunder untuk mengenal pasti 5 “tag” yang paling diminati.

Kini, model boleh memberikan ringkasan dalam format yang ditunjukkan oleh beberapa contoh ini — tetapi jika hasilnya mempunyai berbilang tag, model boleh mengutamakan 5 tag yang dikenal pasti dalam kandungan sekunder.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Amalan Terbaik Pemberian Prompt

Setelah kita mengetahui cara prompt boleh _dibina_, kita boleh mula memikirkan cara untuk _merancang_ prompt tersebut supaya mencerminkan amalan terbaik. Kita boleh memikirkannya dalam dua bahagian — mempunyai _minda_ yang betul dan menggunakan _teknik_.

### Minda Kejuruteraan Prompt

Kejuruteraan prompt ialah proses cuba jaya, jadi ingat tiga faktor panduan umum ini:

1. **Pemahaman Domain Penting.** Ketepatan dan kerelevanan respons bergantung pada _domain_ tempat aplikasi atau pengguna beroperasi. Gunakan intuisi dan kepakaran domain anda untuk **menyesuaikan teknik** dengan lebih lanjut. Contohnya, tetapkan _persona khusus domain_ dalam prompt sistem anda, atau gunakan _templat khusus domain_ dalam prompt pengguna anda. Berikan kandungan sekunder yang mencerminkan konteks khusus domain, atau gunakan _petunjuk dan contoh khusus domain_ untuk membimbing model ke arah corak penggunaan yang biasa.

2. **Pemahaman Model Penting.** Kita tahu bahawa model sememangnya bersifat stokastik. Namun, pelaksanaan model juga boleh berbeza dari segi set data latihan yang digunakan (pengetahuan pralatih), keupayaan yang disediakan (contohnya, melalui API atau SDK) dan jenis kandungan yang dioptimumkan (contohnya, kod berbanding imej berbanding teks). Fahami kekuatan dan batasan model yang anda gunakan, kemudian gunakan pengetahuan itu untuk _mengutamakan tugasan_ atau membina _templat tersuai_ yang dioptimumkan untuk keupayaan model tersebut.

3. **Pengulangan & Pengesahan Penting.** Model berkembang dengan pesat, begitu juga teknik kejuruteraan prompt. Sebagai pakar domain, anda mungkin mempunyai konteks atau kriteria lain _untuk_ aplikasi khusus anda, yang mungkin tidak terpakai kepada komuniti yang lebih luas. Gunakan alat dan teknik kejuruteraan prompt untuk "memulakan" pembinaan prompt, kemudian ulangi dan sahkan hasilnya menggunakan intuisi dan kepakaran domain anda sendiri. Catat pandangan anda dan bina **pangkalan pengetahuan** (contohnya, pustaka prompt) yang boleh digunakan oleh orang lain sebagai garis dasar baharu, untuk mempercepat pengulangan pada masa hadapan.

## Amalan Terbaik

Sekarang mari kita lihat amalan terbaik umum yang disyorkan oleh pengamal [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) dan [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Perkara                              | Sebab                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Nilai model terkini.       | Generasi model baharu berkemungkinan mempunyai ciri dan kualiti yang lebih baik — tetapi mungkin juga melibatkan kos yang lebih tinggi. Nilai kesannya, kemudian buat keputusan tentang penghijrahan.                                                                                |
| Asingkan arahan & konteks   | Semak sama ada/penyedia model anda mentakrifkan _pembatas_ untuk membezakan arahan, kandungan primer dan sekunder dengan lebih jelas. Ini boleh membantu model memberikan pemberat kepada token dengan lebih tepat.                                                         |
| Nyatakan dengan khusus dan jelas             | Berikan lebih banyak butiran tentang konteks, hasil, panjang, format, gaya dan sebagainya yang dikehendaki. Ini akan meningkatkan kualiti dan konsistensi respons. Catat resipi dalam templat yang boleh digunakan semula.                                                          |
| Berikan huraian dan gunakan contoh      | Model mungkin memberikan respons yang lebih baik melalui pendekatan "tunjuk dan terangkan". Mulakan dengan `zero-shot` pendekatan yang memberikan arahan kepadanya (tetapi tiada contoh) kemudian cuba `few-shot` sebagai penambahbaikan, dengan memberikan beberapa contoh output yang dikehendaki. Gunakan analogi. |
| Gunakan petunjuk untuk memulakan pelengkapan | Halakan model ke arah hasil yang dikehendaki dengan memberikannya beberapa perkataan atau frasa pendahuluan yang boleh digunakan sebagai titik permulaan untuk respons.                                                                                                               |
| Tekankan Semula                       | Ada kalanya anda mungkin perlu mengulangi arahan kepada model. Berikan arahan sebelum dan selepas kandungan primer anda, gunakan arahan bersama petunjuk dan sebagainya. Ulangi dan sahkan untuk mengetahui perkara yang berkesan.                                                         |
| Susunan Penting                     | Susunan maklumat yang anda berikan kepada model mungkin mempengaruhi output, termasuk dalam contoh pembelajaran, disebabkan bias kekinian. Cuba pilihan yang berbeza untuk mengetahui yang paling berkesan.                                                               |
| Berikan model pilihan untuk tidak menjawab           | Berikan model respons pelengkapan _sandaran_ yang boleh diberikan jika model tidak dapat menyelesaikan tugasan atas sebarang sebab. Ini boleh mengurangkan kemungkinan model menghasilkan respons palsu atau rekaan.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Seperti amalan terbaik yang lain, ingat bahawa _hasil anda mungkin berbeza-beza_ bergantung pada model, tugasan dan domain. Gunakan ini sebagai titik permulaan, kemudian ulangi untuk mencari perkara yang paling berkesan untuk anda. Sentiasa nilai semula proses kejuruteraan prompt anda apabila model dan alat baharu tersedia, dengan tumpuan pada kebolehskalaan proses dan kualiti respons.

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

Untuk tugasan ini, kita akan menggunakan Jupyter Notebook dengan latihan yang boleh anda selesaikan secara interaktif. Anda juga boleh melanjutkan Notebook dengan sel Markdown dan Kod anda sendiri untuk meneroka idea dan teknik secara kendiri.

### Untuk bermula, fork repo, kemudian

- (Disyorkan) Lancarkan GitHub Codespaces
- (Sebagai pilihan lain) Klon repo ke peranti setempat anda dan gunakannya dengan Docker Desktop
- (Sebagai pilihan lain) Buka Notebook menggunakan persekitaran masa jalan Notebook pilihan anda.

### Seterusnya, konfigurasikan pemboleh ubah persekitaran anda

- Salin `.env.copy` fail dalam akar repo ke `.env` dan isikan `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` serta `AZURE_OPENAI_DEPLOYMENT` nilai. Kembali ke bahagian [Learning Sandbox](#learning-sandbox) untuk mengetahui caranya.

### Seterusnya, buka Jupyter Notebook

- Pilih kernel masa jalan. Jika menggunakan pilihan 1 atau 2, pilih **Python (kursus GenAI)**, kernel Python 3.14.11 yang disediakan oleh bekas dev.

Anda kini sudah bersedia untuk menjalankan latihan. Harap maklum bahawa tiada jawapan _betul atau salah_ di sini — anda hanya meneroka pilihan melalui proses cuba jaya dan membina intuisi tentang perkara yang berkesan untuk model dan domain aplikasi tertentu.

_Oleh sebab itu, tiada bahagian Penyelesaian Kod dalam pelajaran ini. Sebaliknya, Notebook mengandungi sel Markdown bertajuk "Penyelesaian Saya:" yang menunjukkan contoh output sebagai rujukan._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Semakan pengetahuan

Antara yang berikut, yang manakah prompt yang baik dan mengikut beberapa amalan terbaik yang munasabah?

1. Tunjukkan imej kereta merah
2. Tunjukkan imej kereta merah jenama Volvo model XC90 yang diletakkan di tepi tebing ketika matahari terbenam
3. Tunjukkan imej kereta merah jenama Volvo model XC90

J: 2, itulah prompt terbaik kerana memberikan butiran tentang "apa" dan memperincikannya (bukan sebarang kereta, tetapi jenama dan model tertentu) serta menerangkan latar keseluruhannya. Pilihan 3 ialah yang terbaik seterusnya kerana turut mengandungi banyak perincian.

## 🚀 Cabaran

Cuba gunakan teknik "petunjuk" dengan prompt ini: Lengkapkan ayat "Tunjukkan imej kereta merah jenama Volvo dan ". Apakah responsnya, dan bagaimanakah anda akan menambah baiknya?

## Syabas! Teruskan Pembelajaran Anda

Ingin mengetahui lebih lanjut tentang konsep Kejuruteraan Prompt yang berbeza? Pergi ke halaman [pembelajaran lanjutan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk mencari sumber hebat lain tentang topik ini.

Teruskan ke Pelajaran 5, tempat kita akan melihat [teknik prompting lanjutan](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->