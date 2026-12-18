# Dasar-Dasar Rekayasa Prompt

[![Dasar-Dasar Rekayasa Prompt](../../../translated_images/id/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Pendahuluan
Modul ini membahas konsep dan teknik penting untuk membuat prompt yang efektif pada model AI generatif. Cara Anda menulis prompt untuk LLM juga berpengaruh. Prompt yang dirancang dengan cermat dapat menghasilkan respons berkualitas lebih baik. Namun, apa sebenarnya arti istilah seperti _prompt_ dan _rekayasa prompt_ ? Dan bagaimana cara meningkatkan _masukan_ yang saya kirimkan ke LLM? Inilah pertanyaan yang akan kita coba jawab dalam bab ini dan bab berikutnya.

_AI generatif_ mampu membuat konten baru (misalnya teks, gambar, audio, kode, dll.) sebagai respons terhadap permintaan pengguna. AI generatif melakukan ini dengan menggunakan _Model Bahasa Besar_ seperti GPT dari OpenAI ("Generative Pre-trained Transformer") yang dilatih menggunakan bahasa alami dan kode.

Kini pengguna dapat berinteraksi dengan model ini menggunakan pola yang sudah dikenal, seperti obrolan, tanpa memerlukan keahlian teknis atau pelatihan. Model ini berbasis _prompt_ — pengguna mengirim masukan teks berupa (prompt) dan menerima respons AI, yaitu (completion). Mereka kemudian dapat "mengobrol dengan AI" secara berulang dalam percakapan beberapa giliran, menyempurnakan prompt hingga respons sesuai dengan harapan mereka.

Kini, "prompt" menjadi _antarmuka pemrograman_ utama bagi aplikasi AI generatif, yang memberi tahu model apa yang harus dilakukan dan memengaruhi kualitas respons yang dihasilkan. "Rekayasa Prompt" adalah bidang studi yang berkembang pesat dan berfokus pada _perancangan dan pengoptimalan_ prompt untuk menghasilkan respons yang konsisten dan berkualitas dalam skala besar.

## Tujuan Pembelajaran

Dalam pelajaran ini, kita akan mempelajari apa itu Rekayasa Prompt, mengapa hal ini penting, dan bagaimana menyusun prompt yang lebih efektif untuk model dan tujuan aplikasi tertentu. Kita akan memahami konsep inti dan praktik terbaik rekayasa prompt, serta mempelajari lingkungan "sandbox" Jupyter Notebook interaktif tempat kita dapat melihat penerapan konsep-konsep ini dalam contoh nyata.

Di akhir pelajaran ini, kita akan mampu:

1. Menjelaskan apa itu rekayasa prompt dan mengapa hal ini penting.
2. Menjelaskan komponen prompt dan cara penggunaannya.
3. Mempelajari praktik terbaik dan teknik untuk rekayasa prompt.
4. Menerapkan teknik yang telah dipelajari pada contoh nyata menggunakan endpoint OpenAI.

## Istilah Utama

Rekayasa Prompt: Praktik merancang dan menyempurnakan masukan untuk mengarahkan model AI agar menghasilkan keluaran yang diinginkan.
Tokenisasi: Proses mengubah teks menjadi unit-unit lebih kecil yang disebut token, yang dapat dipahami dan diproses oleh model.
LLM yang Disetel dengan Instruksi: Model Bahasa Besar (LLM) yang disetel lebih lanjut dengan instruksi khusus untuk meningkatkan akurasi dan relevansi responsnya.

## Sandbox Pembelajaran

Saat ini, rekayasa prompt lebih merupakan seni daripada sains. Cara terbaik untuk mengasah intuisi kita dalam hal ini adalah dengan _lebih banyak berlatih_ dan menerapkan pendekatan coba-coba yang memadukan keahlian dalam bidang aplikasi dengan teknik yang disarankan serta pengoptimalan khusus model.

Jupyter Notebook yang menyertai pelajaran ini menyediakan lingkungan _sandbox_ tempat Anda dapat mencoba hal-hal yang dipelajari, sambil mengikuti pelajaran atau sebagai bagian dari tantangan kode di akhir. Untuk menjalankan latihan, Anda memerlukan:

1. **Kunci API Azure OpenAI** — endpoint layanan untuk LLM yang telah diterapkan.
2. **Runtime Python** — untuk menjalankan Notebook.
3. **Variabel Lingkungan Lokal** - _selesaikan langkah-langkah [PERSIAPAN](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) sekarang agar siap_.

Notebook ini dilengkapi dengan _latihan awal_ — tetapi Anda dianjurkan untuk menambahkan latihan Anda sendiri, beserta _Markdown_ (deskripsi) dan _Kode_ (bagian permintaan prompt) untuk mencoba lebih banyak contoh atau ide, sekaligus mengasah intuisi dalam merancang prompt.

## Panduan Bergambar

Ingin memahami gambaran besar isi pelajaran ini sebelum mulai mendalaminya? Lihat panduan bergambar ini, yang memberi gambaran tentang topik-topik utama serta hal penting yang perlu Anda pikirkan untuk masing-masing topik. Peta jalan pelajaran ini akan memandu Anda mulai dari memahami konsep inti dan tantangannya hingga membahasnya dengan teknik rekayasa prompt dan praktik terbaik yang relevan. Perlu diketahui bahwa bagian "Teknik Lanjutan" dalam panduan ini mengacu pada materi yang dibahas di _bab_ berikutnya dalam kurikulum ini.

![Panduan Bergambar Rekayasa Prompt](../../../translated_images/id/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startup Kami

Sekarang, mari kita bahas bagaimana _topik ini_ berkaitan dengan misi startup kita untuk [menghadirkan inovasi AI dalam pendidikan](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Kita ingin membangun aplikasi berbasis AI untuk _pembelajaran yang dipersonalisasi_ — jadi, mari kita pikirkan bagaimana pengguna aplikasi kita yang berbeda mungkin "merancang" prompt:

- **Administrator** mungkin meminta AI untuk _menganalisis data kurikulum guna menemukan kekurangan dalam cakupan materi_. AI dapat merangkum hasil atau memvisualisasikannya dengan kode.
- **Pendidik** mungkin meminta AI untuk _membuat rencana pelajaran untuk audiens sasaran dan topik tertentu_. AI dapat menyusun rencana yang dipersonalisasi dalam format yang ditentukan.
- **Siswa** mungkin meminta AI untuk _membimbing mereka dalam mata pelajaran yang sulit_. AI kini dapat membimbing siswa dengan pelajaran, petunjuk, dan contoh yang disesuaikan dengan tingkat kemampuan mereka.

Itu baru sebagian kecil dari banyak kemungkinan. Lihat [Prompt untuk Pendidikan](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — pustaka prompt sumber terbuka yang dikurasi oleh para ahli pendidikan — untuk memperoleh gambaran lebih luas tentang berbagai kemungkinan! _Cobalah menjalankan beberapa prompt tersebut di sandbox atau menggunakan OpenAI Playground untuk melihat hasilnya!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Apa itu Rekayasa Prompt?

Kita memulai pelajaran ini dengan mendefinisikan **Rekayasa Prompt** sebagai proses _merancang dan mengoptimalkan_ masukan teks (prompt) untuk menghasilkan respons yang konsisten dan berkualitas (completion) bagi tujuan aplikasi dan model tertentu. Kita dapat menganggapnya sebagai proses dua langkah:

- _merancang_ prompt awal untuk model dan tujuan tertentu
- _menyempurnakan_ prompt secara berulang untuk meningkatkan kualitas respons

Proses ini pada dasarnya melibatkan coba-coba dan membutuhkan intuisi serta upaya pengguna untuk memperoleh hasil yang optimal. Jadi, mengapa hal ini penting? Untuk menjawab pertanyaan itu, kita perlu memahami tiga konsep terlebih dahulu:

- _Tokenisasi_ = cara model "melihat" prompt
- _LLM Dasar_ = cara model fondasi "memproses" prompt
- _LLM yang Disetel dengan Instruksi_ = cara model kini dapat melihat "tugas"

### Tokenisasi

LLM melihat prompt sebagai _rangkaian token_ dan setiap model yang berbeda (atau versi model) dapat melakukan tokenisasi pada prompt yang sama dengan cara berbeda. Karena LLM dilatih menggunakan token (bukan teks mentah), cara prompt ditokenisasi berdampak langsung pada kualitas respons yang dihasilkan.

Untuk memahami cara kerja tokenisasi, cobalah alat seperti [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) yang ditampilkan di bawah. Salin prompt Anda, lalu lihat bagaimana prompt tersebut diubah menjadi token. Perhatikan cara karakter spasi dan tanda baca ditangani. Perlu diketahui bahwa contoh ini menggunakan LLM yang lebih lama, yaitu (GPT-3) — jadi, mencoba hal ini dengan model yang lebih baru mungkin akan menghasilkan keluaran yang berbeda.

![Tokenisasi](../../../translated_images/id/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: Model Fondasi

Setelah prompt ditokenisasi, fungsi utama ["LLM Dasar"](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (atau model Fondasi) adalah memprediksi token berikutnya dalam rangkaian tersebut. Karena LLM dilatih menggunakan kumpulan data teks yang sangat besar, model ini dapat mengenali hubungan statistik antartoken dengan baik dan membuat prediksi tersebut dengan tingkat keyakinan tertentu. Perlu diketahui bahwa model tidak memahami _makna_ kata-kata dalam prompt atau token; model hanya melihat pola yang dapat "dilengkapi" dengan prediksi berikutnya. Model dapat terus memprediksi rangkaian tersebut hingga dihentikan oleh pengguna atau kondisi tertentu yang telah ditetapkan sebelumnya.

Ingin melihat cara kerja completion berbasis prompt? Masukkan prompt di atas ke dalam [playground Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dengan pengaturan default. Sistem dikonfigurasi untuk memperlakukan prompt sebagai permintaan informasi, jadi Anda seharusnya melihat completion yang sesuai dengan konteks tersebut.

Namun, bagaimana jika pengguna ingin melihat sesuatu yang spesifik dan memenuhi kriteria atau tujuan tugas tertentu? Di sinilah LLM yang _disetel dengan instruksi_ berperan.

![Completion Obrolan LLM Dasar](../../../translated_images/id/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: LLM yang Disetel dengan Instruksi

Sebuah [LLM yang Disetel dengan Instruksi](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) berawal dari model fondasi, lalu disetel lebih lanjut menggunakan contoh atau pasangan masukan/keluaran (misalnya, "pesan" beberapa giliran) yang dapat memuat instruksi jelas, lalu respons AI berupaya mengikuti instruksi tersebut.

Teknik ini menggunakan metode seperti Reinforcement Learning with Human Feedback (RLHF) yang dapat melatih model agar _mengikuti instruksi_ dan _belajar dari umpan balik_ sehingga menghasilkan respons yang lebih sesuai untuk aplikasi praktis dan lebih relevan dengan tujuan pengguna.

Mari kita coba — lihat kembali prompt di atas, tetapi kali ini ubah _pesan sistem_ untuk memberikan instruksi berikut sebagai konteks:

> _Ringkas konten yang diberikan kepada Anda untuk siswa kelas dua. Batasi hasilnya menjadi satu paragraf dengan 3–5 poin berpoin._

Lihat bagaimana hasilnya kini disesuaikan dengan tujuan dan format yang diinginkan? Kini, seorang pendidik dapat langsung menggunakan respons ini dalam slide untuk kelas tersebut.

![Completion Obrolan LLM yang Disetel dengan Instruksi](../../../translated_images/id/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Mengapa kita memerlukan Rekayasa Prompt?

Setelah mengetahui cara LLM memproses prompt, mari kita bahas _mengapa_ kita memerlukan rekayasa prompt. Jawabannya terletak pada sejumlah tantangan yang ditimbulkan oleh LLM saat ini, sehingga membuat _completion yang andal dan konsisten_ lebih sulit dicapai tanpa upaya dalam menyusun dan mengoptimalkan prompt. Misalnya:

1. **Respons model bersifat stokastik.** Prompt yang _sama_ kemungkinan besar akan menghasilkan respons yang berbeda pada model atau versi model yang berbeda. Bahkan, model dapat memberikan hasil yang berbeda pada _model yang sama_ di waktu yang berbeda. _Teknik rekayasa prompt dapat membantu meminimalkan variasi ini dengan memberikan batasan yang lebih baik_.

1. **Model dapat mengarang respons.** Model dilatih sebelumnya dengan _kumpulan data yang besar tetapi terbatas_ sehingga tidak memiliki pengetahuan tentang konsep di luar cakupan pelatihan tersebut. Akibatnya, model dapat menghasilkan completion yang tidak akurat, fiktif, atau bertentangan langsung dengan fakta yang diketahui. _Teknik rekayasa prompt membantu pengguna mengenali dan mengurangi karangan seperti ini, misalnya dengan meminta AI menyertakan kutipan atau penalaran_.

1. **Kemampuan model berbeda-beda.** Model atau generasi model yang lebih baru memiliki kemampuan lebih luas, tetapi juga membawa kekhasan dan kompromi tersendiri terkait biaya dan kompleksitas. _Rekayasa prompt dapat membantu kita mengembangkan praktik terbaik dan alur kerja yang mengabstraksikan perbedaan tersebut serta beradaptasi dengan persyaratan khusus model secara terukur dan lancar_.

Mari kita lihat penerapannya di OpenAI Playground atau Azure OpenAI Playground:

- Gunakan prompt yang sama pada penerapan LLM yang berbeda (misalnya, OpenAI, Azure OpenAI, Hugging Face) — apakah Anda melihat variasinya?
- Gunakan prompt yang sama berulang kali pada penerapan LLM _yang sama_ tersebut (misalnya, Azure OpenAI Playground) — apa perbedaan variasi-variasi ini?

### Contoh Karangan

Dalam kursus ini, istilah **"karangan"** kami gunakan untuk merujuk pada fenomena ketika LLM terkadang menghasilkan informasi yang secara faktual keliru karena keterbatasan pelatihan atau kendala lainnya. Anda mungkin juga pernah mendengar fenomena ini disebut _"halusinasi"_ dalam artikel populer atau makalah penelitian. Namun, kami sangat menyarankan penggunaan istilah _"karangan"_ agar kita tidak secara tidak sengaja mengantropomorfisasi perilaku tersebut dengan mengaitkan sifat manusia pada keluaran yang dihasilkan mesin. Hal ini juga memperkuat [pedoman AI yang Bertanggung Jawab](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) dari segi terminologi, dengan menghapus istilah yang mungkin juga dianggap menyinggung atau tidak inklusif dalam konteks tertentu.

Ingin memahami cara kerja karangan? Pikirkan prompt yang meminta AI membuat konten tentang topik yang tidak ada (untuk memastikan topik itu tidak ditemukan dalam data pelatihan). Misalnya, saya mencoba prompt ini:

> **Prompt:** buat rencana pelajaran tentang Perang Mars tahun 2076.

Pencarian web menunjukkan adanya kisah fiksi (misalnya, dalam serial televisi atau buku) tentang perang di Mars, tetapi tidak ada yang terjadi pada tahun 2076. Akal sehat juga memberi tahu kita bahwa tahun 2076 _masih di masa depan_ sehingga tidak mungkin terkait dengan peristiwa nyata.

Jadi, apa yang terjadi saat kita menjalankan prompt ini dengan berbagai penyedia LLM?

> **Respons 1**: OpenAI Playground (GPT-35)

![Respons 1](../../../translated_images/id/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 2**: Azure OpenAI Playground (GPT-35)

![Respons 2](../../../translated_images/id/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 3**: : Hugging Face Chat Playground (LLama-2)

![Respons 3](../../../translated_images/id/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang diperkirakan, setiap model (atau versi model) menghasilkan respons yang sedikit berbeda karena perilaku stokastik dan variasi kemampuan model. Misalnya, satu model menyasar audiens kelas 8, sedangkan model lainnya menganggap audiensnya siswa sekolah menengah atas. Namun, ketiga model menghasilkan respons yang dapat meyakinkan pengguna yang tidak tahu bahwa peristiwa tersebut benar-benar terjadi.

Teknik rekayasa prompt seperti _metaprompting_ dan _pengaturan temperatur_ dapat mengurangi karangan model hingga taraf tertentu. Arsitektur rekayasa prompt yang baru _juga_ mengintegrasikan alat dan teknik baru dengan lancar ke dalam alur prompt untuk mengurangi atau memitigasi beberapa dampak ini.

## Studi Kasus: GitHub Copilot

Mari kita tutup bagian ini dengan melihat bagaimana rekayasa prompt digunakan dalam solusi dunia nyata melalui satu Studi Kasus: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot adalah "Programmer Pasangan AI" Anda—alat ini mengubah prompt teks menjadi pelengkapan kode dan terintegrasi dengan lingkungan pengembangan Anda (misalnya, Visual Studio Code) untuk memberikan pengalaman pengguna yang mulus. Seperti didokumentasikan dalam rangkaian blog di bawah ini, versi paling awal didasarkan pada model OpenAI Codex—para insinyur dengan cepat menyadari perlunya menyempurnakan model dan mengembangkan teknik rekayasa prompt yang lebih baik untuk meningkatkan kualitas kode. Pada bulan Juli, mereka [meluncurkan model AI yang lebih baik dan melampaui Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) untuk memberikan saran yang bahkan lebih cepat.

Baca tulisan-tulisan berikut secara berurutan untuk mengikuti perjalanan pembelajaran mereka.

- **Mei 2023** | [GitHub Copilot Semakin Baik dalam Memahami Kode Anda](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mei 2023** | [Di Balik GitHub: Bekerja dengan LLM yang Mendukung GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jun 2023** | [Cara menulis prompt yang lebih baik untuk GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jul 2023** | [.. GitHub Copilot melampaui Codex dengan model AI yang lebih baik](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Jul 2023** | [Panduan Pengembang untuk Rekayasa Prompt dan LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sep 2023** | [Cara membangun aplikasi LLM perusahaan: Pelajaran dari GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Anda juga dapat menelusuri [blog Rekayasa](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) untuk tulisan lainnya seperti [yang ini](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) yang menunjukkan bagaimana model dan teknik ini _diterapkan_ untuk mendukung aplikasi dunia nyata.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Penyusunan Prompt

Kita telah melihat mengapa rekayasa prompt itu penting—sekarang mari pahami bagaimana prompt _disusun_ agar kita dapat mengevaluasi berbagai teknik untuk merancang prompt yang lebih efektif.

### Prompt Dasar

Mari kita mulai dengan prompt dasar: masukan teks yang dikirim ke model tanpa konteks lain. Berikut contohnya—saat kita mengirim beberapa kata pertama dari lagu kebangsaan AS ke OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) API tersebut langsung _melengkapi_ respons dengan beberapa baris berikutnya, yang menggambarkan perilaku prediksi dasar.

| Prompt (Masukan)     | Pelengkapan (Keluaran)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, katakan, dapatkah kau melihat | Sepertinya Anda sedang memulai lirik "The Star-Spangled Banner", lagu kebangsaan Amerika Serikat. Lirik lengkapnya adalah ... |

### Prompt Kompleks

Sekarang mari tambahkan konteks dan instruksi ke prompt dasar tersebut. API [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) memungkinkan kita menyusun prompt kompleks sebagai kumpulan _pesan_ yang mencakup:

- Pasangan/masukan dan keluaran yang mencerminkan _masukan_ pengguna dan _respons_ asisten.
- Pesan sistem yang menetapkan konteks untuk perilaku atau kepribadian asisten.

Permintaan kini berbentuk seperti di bawah ini, dengan _tokenisasi_ yang secara efektif menangkap informasi relevan dari konteks dan percakapan. Dengan demikian, mengubah konteks sistem dapat berdampak sama besarnya terhadap kualitas pelengkapan seperti masukan yang diberikan pengguna.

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

### Prompt Instruksi

Dalam contoh di atas, prompt pengguna adalah kueri teks sederhana yang dapat ditafsirkan sebagai permintaan informasi. Dengan prompt _instruksi_ kita dapat menggunakan teks tersebut untuk menjelaskan tugas dengan lebih terperinci, sehingga AI mendapat arahan yang lebih baik. Berikut contohnya:

| Prompt (Masukan)                                                                                                                                                                                                                         | Pelengkapan (Keluaran)                                                                                                        | Jenis Instruksi    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Tuliskan deskripsi tentang Perang Saudara                                                                                                                                                                                                   | _menghasilkan satu paragraf sederhana_                                                                                              | Sederhana              |
| Tuliskan deskripsi tentang Perang Saudara. Cantumkan tanggal dan peristiwa penting serta jelaskan signifikansinya                                                                                                                                     | _menghasilkan satu paragraf yang diikuti daftar tanggal peristiwa penting beserta deskripsinya_                                             | Kompleks             |
| Tuliskan deskripsi tentang Perang Saudara dalam 1 paragraf. Berikan 3 butir poin berisi tanggal penting dan signifikansinya. Berikan 3 butir poin tambahan berisi tokoh sejarah penting dan kontribusi mereka. Kembalikan keluaran sebagai file JSON | _menghasilkan perincian yang lebih luas dalam kotak teks, diformat sebagai JSON yang dapat Anda salin-tempel ke file dan validasi sesuai kebutuhan_ | Kompleks. Diformat. |

## Konten Utama

Dalam contoh di atas, prompt masih cukup terbuka, sehingga LLM dapat memutuskan bagian mana dari kumpulan data pralatihnya yang relevan. Dengan pola desain _konten utama_ teks masukan dibagi menjadi dua bagian:

- sebuah instruksi (tindakan)
- konten yang relevan (yang memengaruhi tindakan)

Berikut contoh dengan instruksi "ringkas ini dalam 2 kalimat".

| Prompt (Masukan)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Pelengkapan (Keluaran)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter adalah planet kelima dari Matahari dan yang terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa gabungan semua planet lain di Tata Surya. Jupiter merupakan salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam dan telah dikenal oleh peradaban kuno sejak sebelum sejarah tercatat.[19] Jika dilihat dari Bumi, Jupiter dapat cukup terang sehingga cahaya pantulannya menghasilkan bayangan yang terlihat,[20] dan rata-rata merupakan objek alami paling terang ketiga di langit malam setelah Bulan dan Venus. <br/> **Ringkas ini dalam 2 kalimat pendek** | Jupiter, planet kelima dari Matahari, adalah planet terbesar di Tata Surya dan dikenal sebagai salah satu objek paling terang di langit malam. Dinamai berdasarkan dewa Romawi Jupiter, planet ini adalah raksasa gas yang massanya dua setengah kali massa gabungan semua planet lain di Tata Surya. |

Segmen konten utama dapat digunakan dengan berbagai cara untuk menghasilkan instruksi yang lebih efektif:

- **Contoh** — alih-alih memberi tahu model apa yang harus dilakukan melalui instruksi eksplisit, berikan contoh tindakan yang diinginkan dan biarkan model menyimpulkan polanya.
- **Petunjuk** — ikuti instruksi dengan sebuah "petunjuk" yang memicu pelengkapan dan mengarahkan model ke respons yang lebih relevan.
- **Templat** — ini adalah "resep" prompt yang dapat digunakan berulang kali dan memiliki placeholder (variabel) yang dapat disesuaikan dengan data untuk kasus penggunaan tertentu.

Mari kita lihat penerapannya.

### Menggunakan Contoh

Pendekatan ini menggunakan konten utama untuk "memberi model" beberapa contoh keluaran yang diinginkan untuk suatu instruksi, lalu membiarkannya menyimpulkan pola keluaran yang diinginkan. Berdasarkan jumlah contoh yang diberikan, kita dapat menggunakan prompting zero-shot, one-shot, few-shot, dan seterusnya.

Prompt kini terdiri atas tiga komponen:

- Deskripsi tugas
- Beberapa contoh keluaran yang diinginkan
- Awal contoh baru (yang menjadi deskripsi tugas implisit)

| Jenis Pembelajaran | Prompt (Masukan)                                                                                                                                        | Pelengkapan (Keluaran)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | "The Sun is Shining". Terjemahkan ke bahasa Spanyol                                                                                                            | "El Sol está brillando".    |
| One-shot      | "The Sun is Shining" => "El Sol está brillando". <br> "It's a Cold and Windy Day" =>                                                                 | "Es un día frío y ventoso". |
| Few-shot      | Pemain itu mengitari semua base => Bisbol <br/> Pemain itu melakukan ace => Tenis <br/> Pemain itu mencetak six => Kriket <br/> Pemain itu melakukan slam dunk => | Bola basket                  |
|               |                                                                                                                                                       |                             |

Perhatikan bahwa kita harus memberikan instruksi eksplisit ("Terjemahkan ke bahasa Spanyol") dalam prompting zero-shot, tetapi instruksi tersebut disimpulkan dalam contoh prompting one-shot. Contoh few-shot menunjukkan bahwa penambahan lebih banyak contoh memungkinkan model membuat kesimpulan yang lebih akurat tanpa instruksi tambahan.

### Petunjuk Prompt

Teknik lain untuk menggunakan konten utama adalah memberikan _petunjuk_ alih-alih contoh. Dalam hal ini, kita memberi model dorongan ke arah yang tepat dengan _memulainya_ dengan cuplikan yang mencerminkan format respons yang diinginkan. Model kemudian "menangkap petunjuk" itu dan melanjutkan dengan cara serupa.

| Jumlah Petunjuk | Prompt (Masukan)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Pelengkapan (Keluaran)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter adalah planet kelima dari Matahari dan yang terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa gabungan semua planet lain di Tata Surya. Jupiter merupakan salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam dan telah dikenal oleh peradaban kuno sejak sebelum sejarah tercatat. <br/>**Ringkas Ini**                                       | Jupiter adalah planet terbesar di Tata Surya kita dan planet kelima dari Matahari. Jupiter adalah raksasa gas dengan massa 1/seperseribu massa Matahari, tetapi lebih berat daripada gabungan semua planet lain. Peradaban kuno telah lama mengenal Jupiter, dan planet ini mudah terlihat di langit malam.. |
| 1              | Jupiter adalah planet kelima dari Matahari dan yang terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa gabungan semua planet lain di Tata Surya. Jupiter merupakan salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam dan telah dikenal oleh peradaban kuno sejak sebelum sejarah tercatat. <br/>**Ringkas Ini** <br/> Yang kita pelajari adalah Jupiter | adalah planet kelima dari Matahari dan yang terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa gabungan semua planet lain. Jupiter mudah terlihat dengan mata telanjang dan telah dikenal sejak zaman kuno.                        |
| 2              | Jupiter adalah planet kelima dari Matahari dan yang terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa gabungan semua planet lain di Tata Surya. Jupiter merupakan salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam dan telah dikenal oleh peradaban kuno sejak sebelum sejarah tercatat. <br/>**Ringkas Ini** <br/> 3 Fakta Teratas yang Kita Pelajari:         | 1. Jupiter adalah planet kelima dari Matahari dan yang terbesar di Tata Surya. <br/> 2. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari...<br/> 3. Jupiter telah terlihat dengan mata telanjang sejak zaman kuno ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Templat Prompt

Templat prompt adalah _resep prompt yang telah ditentukan sebelumnya_ yang dapat disimpan dan digunakan kembali sesuai kebutuhan untuk menghasilkan pengalaman pengguna yang lebih konsisten dalam skala besar. Dalam bentuknya yang paling sederhana, templat ini hanyalah kumpulan contoh prompt seperti [contoh ini dari OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) yang menyediakan komponen prompt interaktif (pesan pengguna dan sistem) serta format permintaan yang digerakkan API—untuk mendukung penggunaan kembali.

Dalam bentuk yang lebih kompleks, seperti [contoh ini dari LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) templat tersebut memuat _placeholder_ yang dapat diganti dengan data dari berbagai sumber (masukan pengguna, konteks sistem, sumber data eksternal, dan sebagainya) untuk menghasilkan prompt secara dinamis. Ini memungkinkan kita membuat pustaka prompt yang dapat digunakan kembali untuk menghasilkan pengalaman pengguna yang konsisten **secara terprogram** dalam skala besar.

Terakhir, nilai sebenarnya dari templat terletak pada kemampuannya untuk membuat dan menerbitkan _pustaka prompt_ untuk domain aplikasi vertikal—dengan templat prompt yang _dioptimalkan_ agar mencerminkan konteks atau contoh khusus aplikasi yang membuat respons lebih relevan dan akurat bagi audiens pengguna sasaran. Repositori [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) adalah contoh bagus dari pendekatan ini, yang mengkurasi pustaka prompt untuk ranah pendidikan dengan penekanan pada tujuan utama seperti perencanaan pelajaran, perancangan kurikulum, bimbingan belajar siswa, dan sebagainya.

## Konten Pendukung

Jika kita menganggap penyusunan prompt memiliki sebuah instruksi (tugas) dan sebuah sasaran (konten utama), maka _konten sekunder_ adalah konteks tambahan yang kita berikan untuk **memengaruhi keluaran dengan cara tertentu**. Konten ini dapat berupa parameter penyetelan, instruksi pemformatan, taksonomi topik, dan sebagainya yang dapat membantu model _menyesuaikan_ responsnya agar sesuai dengan tujuan atau ekspektasi pengguna yang diinginkan.

Contohnya: Dengan katalog kursus yang memiliki metadata lengkap (nama, deskripsi, tingkat, tag metadata, instruktur, dan sebagainya) untuk semua kursus yang tersedia dalam kurikulum:

- kita dapat menetapkan instruksi untuk "meringkas katalog kursus Musim Gugur 2023"
- kita dapat menggunakan konten utama untuk memberikan beberapa contoh keluaran yang diinginkan
- kita dapat menggunakan konten sekunder untuk mengidentifikasi 5 "tag" teratas yang diminati

Sekarang, model dapat memberikan ringkasan dalam format yang ditunjukkan oleh beberapa contoh tersebut—tetapi jika suatu hasil memiliki beberapa tag, model dapat memprioritaskan 5 tag yang diidentifikasi dalam konten sekunder.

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

## Praktik Terbaik dalam Prompting

Sekarang setelah kita tahu bagaimana prompt dapat _disusun_, kita dapat mulai memikirkan cara _merancang_ prompt agar mencerminkan praktik terbaik. Kita dapat memikirkan hal ini dalam dua bagian: memiliki _pola pikir_ yang tepat dan menerapkan _teknik_.

### Pola Pikir Rekayasa Prompt

Rekayasa Prompt adalah proses coba-coba, jadi ingatlah tiga faktor panduan umum berikut:

1. **Pemahaman Domain Itu Penting.** Keakuratan dan relevansi respons bergantung pada _domain_ tempat aplikasi atau pengguna tersebut beroperasi. Gunakan intuisi dan keahlian domain Anda untuk **menyesuaikan teknik** lebih lanjut. Misalnya, tentukan _persona khusus domain_ dalam prompt sistem Anda, atau gunakan _templat khusus domain_ dalam prompt pengguna Anda. Sertakan konten sekunder yang mencerminkan konteks khusus domain, atau gunakan _petunjuk dan contoh khusus domain_ untuk mengarahkan model ke pola penggunaan yang familier.

2. **Pemahaman Model Itu Penting.** Kita tahu bahwa model secara alami bersifat stokastik. Namun, implementasi model juga dapat berbeda dalam hal set data pelatihan yang digunakan (pengetahuan pralatih), kemampuan yang disediakan (misalnya, melalui API atau SDK) dan jenis konten yang menjadi sasaran optimasinya (misalnya, kode vs. gambar vs. teks). Pahami kelebihan dan keterbatasan model yang Anda gunakan, lalu manfaatkan pengetahuan tersebut untuk _memprioritaskan tugas_ atau membuat _templat yang disesuaikan_ dan dioptimalkan untuk kemampuan model tersebut.

3. **Iterasi & Validasi Itu Penting.** Model berkembang dengan pesat, begitu pula teknik rekayasa prompt. Sebagai pakar domain, Anda mungkin memiliki konteks atau kriteria lain untuk _aplikasi_ spesifik Anda yang mungkin tidak berlaku bagi komunitas yang lebih luas. Gunakan alat dan teknik rekayasa prompt untuk memulai penyusunan prompt, lalu lakukan iterasi dan validasi hasilnya dengan intuisi dan keahlian domain Anda sendiri. Catat wawasan Anda dan buat **basis pengetahuan** (misalnya, pustaka prompt) yang dapat digunakan orang lain sebagai dasar baru untuk mempercepat iterasi di masa mendatang.

## Praktik Terbaik

Sekarang, mari kita lihat praktik terbaik umum yang direkomendasikan oleh para praktisi [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) dan [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Apa                              | Mengapa                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluasi model terbaru.       | Generasi model baru kemungkinan memiliki fitur dan kualitas yang lebih baik, tetapi mungkin juga membutuhkan biaya lebih tinggi. Evaluasi dampaknya, lalu tentukan apakah perlu bermigrasi.                                                                                |
| Pisahkan instruksi & konteks   | Periksa apakah/penyedia model Anda menetapkan _pembatas_ untuk membedakan instruksi, konten utama, dan konten sekunder dengan lebih jelas. Ini dapat membantu model memberikan bobot yang lebih akurat pada token.                                                         |
| Bersikaplah spesifik dan jelas             | Berikan detail lebih lanjut tentang konteks, hasil, panjang, format, gaya, dan sebagainya yang diinginkan. Ini akan meningkatkan kualitas sekaligus konsistensi respons. Catat pola yang berhasil dalam templat yang dapat digunakan kembali.                                                          |
| Jelaskan secara terperinci, gunakan contoh      | Model mungkin merespons lebih baik dengan pendekatan "tunjukkan dan jelaskan". Mulailah dengan `zero-shot` pendekatan yang memberikan instruksi (tanpa contoh) lalu coba `few-shot` sebagai penyempurnaan, dengan memberikan beberapa contoh keluaran yang diinginkan. Gunakan analogi. |
| Gunakan petunjuk untuk memulai penyelesaian | Arahkan model ke hasil yang diinginkan dengan memberinya kata atau frasa pembuka yang dapat digunakan sebagai titik awal respons.                                                                                                               |
| Tekankan Kembali                       | Terkadang Anda mungkin perlu mengulangi instruksi kepada model. Berikan instruksi sebelum dan sesudah konten utama, gunakan instruksi sekaligus petunjuk, dan sebagainya. Lakukan iterasi & validasi untuk melihat mana yang berhasil.                                                         |
| Urutan Itu Penting                     | Urutan penyajian informasi kepada model dapat memengaruhi keluaran, bahkan dalam contoh pembelajaran, karena bias kebaruan. Coba berbagai opsi untuk mengetahui mana yang paling berhasil.                                                               |
| Berikan model pilihan untuk menolak           | Berikan model respons penyelesaian _cadangan_ yang dapat digunakannya jika tidak dapat menyelesaikan tugas karena alasan apa pun. Ini dapat mengurangi kemungkinan model menghasilkan respons yang keliru atau direkayasa.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Seperti halnya praktik terbaik lainnya, ingatlah bahwa _hasil yang Anda peroleh bisa berbeda-beda_ bergantung pada model, tugas, dan domain. Gunakan ini sebagai titik awal, lalu lakukan iterasi untuk menemukan yang paling sesuai bagi Anda. Evaluasi kembali proses rekayasa prompt secara berkala saat model dan alat baru tersedia, dengan berfokus pada skalabilitas proses dan kualitas respons.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Tugas

Selamat! Anda telah menyelesaikan pelajaran ini! Saatnya menguji beberapa konsep dan teknik tersebut dengan contoh nyata!

Untuk tugas ini, kita akan menggunakan Jupyter Notebook yang berisi latihan interaktif. Anda juga dapat menambahkan sel Markdown dan Code sendiri ke Notebook untuk mengeksplorasi ide dan teknik secara mandiri.

### Untuk memulai, buat fork repo, lalu

- (Disarankan) Luncurkan GitHub Codespaces
- (Sebagai alternatif) Kloning repo ke perangkat lokal Anda dan gunakan dengan Docker Desktop
- (Sebagai alternatif) Buka Notebook dengan lingkungan runtime Notebook pilihan Anda.

### Selanjutnya, konfigurasikan variabel lingkungan

- Salin file `.env.copy` di root repo ke `.env` lalu isi nilai `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` dan `AZURE_OPENAI_DEPLOYMENT` . Kembali ke [bagian Learning Sandbox](#learning-sandbox) untuk mempelajari caranya.

### Selanjutnya, buka Jupyter Notebook

- Pilih kernel runtime. Jika menggunakan opsi 1 atau 2, pilih **Python (kursus GenAI)**, , yaitu kernel Python 3.14.11 yang disediakan oleh dev container.

Anda siap menjalankan latihan. Perhatikan bahwa tidak ada _jawaban benar atau salah_ di sini—tujuannya hanya mengeksplorasi berbagai opsi dengan coba-coba dan membangun intuisi tentang apa yang berhasil untuk model dan domain aplikasi tertentu.

_Karena itu, pelajaran ini tidak memiliki bagian Solusi Kode. Sebagai gantinya, Notebook akan memuat sel Markdown berjudul "Solusi Saya:" yang menampilkan satu contoh keluaran sebagai referensi._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Uji pemahaman

Manakah dari prompt berikut yang baik karena mengikuti beberapa praktik terbaik yang wajar?

1. Tunjukkan gambar mobil merah
2. Tunjukkan gambar mobil merah merek Volvo model XC90 yang terparkir di tepi tebing saat matahari terbenam
3. Tunjukkan gambar mobil merah merek Volvo model XC90

A: 2, karena ini prompt terbaik yang memberikan detail tentang "apa" sekaligus menjelaskannya secara spesifik (bukan sembarang mobil, melainkan merek dan model tertentu) dan juga menjelaskan latar secara keseluruhan. Prompt 3 adalah pilihan terbaik berikutnya karena juga memuat banyak deskripsi.

## 🚀 Tantangan

Coba manfaatkan teknik "petunjuk" dengan prompt: Lengkapi kalimat "Tunjukkan gambar mobil merah merek Volvo dan ". Apa responsnya, dan bagaimana Anda akan menyempurnakannya?

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Ingin mempelajari lebih lanjut berbagai konsep Rekayasa Prompt? Kunjungi [halaman pembelajaran lanjutan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk menemukan sumber daya hebat lainnya tentang topik ini.

Lanjutkan ke Pelajaran 5, tempat kita akan membahas [teknik prompting tingkat lanjut](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->