# Dasar-Dasar Rekayasa Prompt

[![Dasar-Dasar Rekayasa Prompt](../../../translated_images/id/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Pendahuluan
Modul ini membahas konsep dan teknik penting untuk membuat prompt yang efektif bagi model AI generatif. Cara Anda menulis prompt untuk LLM juga penting. Prompt yang dirancang dengan cermat dapat menghasilkan respons berkualitas lebih baik. Namun, apa sebenarnya arti istilah seperti _prompt_ dan _rekayasa prompt_ ? Dan bagaimana cara meningkatkan _masukan_ yang saya kirimkan ke LLM? Inilah pertanyaan-pertanyaan yang akan coba kita jawab dalam bab ini dan bab berikutnya.

_AI generatif_ mampu membuat konten baru (misalnya, teks, gambar, audio, kode, dan sebagainya) sebagai tanggapan terhadap permintaan pengguna. Kemampuan ini dicapai dengan menggunakan _Model Bahasa Besar_ seperti GPT dari OpenAI ("Generative Pre-trained Transformer") yang dilatih menggunakan bahasa alami dan kode.

Kini, pengguna dapat berinteraksi dengan model-model ini menggunakan pola yang sudah dikenal seperti obrolan, tanpa memerlukan keahlian teknis atau pelatihan. Model-model ini berbasis _prompt_ —pengguna mengirimkan masukan teks berupa (prompt) dan menerima respons AI berupa (completion). Selanjutnya, mereka dapat "mengobrol dengan AI" secara berulang dalam percakapan multi-giliran, menyempurnakan prompt hingga responsnya sesuai dengan harapan mereka.

Kini, "prompt" menjadi _antarmuka pemrograman_ utama bagi aplikasi AI generatif, yang memberi tahu model apa yang harus dilakukan dan memengaruhi kualitas respons yang dihasilkan. "Rekayasa Prompt" adalah bidang kajian yang berkembang pesat dan berfokus pada _perancangan dan pengoptimalan_ prompt untuk menghasilkan respons yang konsisten dan berkualitas dalam skala besar.

## Tujuan Pembelajaran

Dalam pelajaran ini, kita akan mempelajari apa itu Rekayasa Prompt, mengapa hal ini penting, dan cara menyusun prompt yang lebih efektif untuk model dan tujuan aplikasi tertentu. Kita akan memahami konsep inti dan praktik terbaik rekayasa prompt, serta mempelajari lingkungan "sandbox" Jupyter Notebook interaktif tempat kita dapat melihat penerapan konsep-konsep ini pada contoh nyata.

Di akhir pelajaran ini, kita akan mampu:

1. Menjelaskan apa itu rekayasa prompt dan mengapa hal itu penting.
2. Menguraikan komponen-komponen prompt dan cara penggunaannya.
3. Mempelajari praktik terbaik dan teknik rekayasa prompt.
4. Menerapkan teknik yang telah dipelajari pada contoh nyata menggunakan endpoint OpenAI.

## Istilah Utama

Rekayasa Prompt: Praktik merancang dan menyempurnakan masukan untuk mengarahkan model AI agar menghasilkan keluaran yang diinginkan.
Tokenisasi: Proses mengubah teks menjadi unit-unit lebih kecil yang disebut token, yang dapat dipahami dan diproses oleh model.
LLM yang Disetel dengan Instruksi: Model Bahasa Besar (LLM) yang telah disetel lebih lanjut dengan instruksi khusus untuk meningkatkan akurasi dan relevansi responsnya.

## Sandbox Pembelajaran

Saat ini, rekayasa prompt lebih merupakan seni daripada ilmu. Cara terbaik untuk mengembangkan intuisi kita tentangnya adalah dengan _lebih banyak berlatih_ dan menerapkan pendekatan coba-coba yang memadukan keahlian dalam domain aplikasi dengan teknik yang direkomendasikan dan pengoptimalan khusus model.

Jupyter Notebook yang menyertai pelajaran ini menyediakan lingkungan _sandbox_ tempat Anda dapat mencoba hal-hal yang dipelajari—sambil mengikuti pelajaran atau sebagai bagian dari tantangan kode di akhir. Untuk menjalankan latihan, Anda memerlukan:

1. **Kunci API Azure OpenAI** — endpoint layanan untuk LLM yang telah di-deploy.
2. **Runtime Python** — untuk menjalankan Notebook.
3. **Variabel Lingkungan Lokal** - _selesaikan langkah-langkah [PENYIAPAN](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) sekarang agar siap_.

Notebook ini dilengkapi dengan latihan _awal_ — tetapi Anda dianjurkan untuk menambahkan bagian Anda sendiri berupa deskripsi _Markdown_ (dan) serta _prompt_ (permintaan kode) untuk mencoba lebih banyak contoh atau gagasan dan mengembangkan intuisi Anda dalam merancang prompt.

## Panduan Bergambar

Ingin mendapatkan gambaran umum tentang isi pelajaran ini sebelum mendalaminya? Lihat panduan bergambar ini, yang memberi Anda gambaran tentang topik-topik utama yang dibahas dan hal-hal penting yang perlu dipikirkan di masing-masing topik. Peta jalan pelajaran ini memandu Anda mulai dari memahami konsep dan tantangan inti hingga mengatasinya dengan teknik rekayasa prompt dan praktik terbaik yang relevan. Perlu diketahui bahwa bagian "Teknik Lanjutan" dalam panduan ini merujuk pada materi yang dibahas di _bab_ berikutnya dalam kurikulum ini.

![Panduan Bergambar Rekayasa Prompt](../../../translated_images/id/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startup Kami

Sekarang, mari kita bahas bagaimana _topik ini_ berkaitan dengan misi startup kami untuk [mendorong inovasi AI dalam pendidikan](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Kami ingin membangun aplikasi bertenaga AI untuk _pembelajaran yang dipersonalisasi_ — jadi, mari kita pikirkan bagaimana berbagai pengguna aplikasi kita mungkin "merancang" prompt:

- **Administrator** mungkin meminta AI untuk _menganalisis data kurikulum guna menemukan kesenjangan dalam cakupan materi_. AI dapat merangkum hasil atau memvisualisasikannya dengan kode.
- **Pendidik** mungkin meminta AI untuk _membuat rencana pelajaran untuk audiens dan topik tertentu_. AI dapat menyusun rencana yang dipersonalisasi dalam format yang ditentukan.
- **Siswa** mungkin meminta AI untuk _membimbing mereka dalam mata pelajaran yang sulit_. AI dapat membimbing siswa dengan pelajaran, petunjuk, dan contoh yang disesuaikan dengan tingkat kemampuan mereka.

Itu baru sebagian kecil dari kemungkinannya. Lihat [Prompt untuk Pendidikan](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — pustaka prompt sumber terbuka yang dikurasi oleh para ahli pendidikan — untuk mendapatkan gambaran lebih luas tentang berbagai kemungkinan! _Cobalah menjalankan beberapa prompt tersebut di sandbox atau menggunakan OpenAI Playground untuk melihat hasilnya!_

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

Proses ini pada dasarnya merupakan proses coba-coba yang memerlukan intuisi dan upaya pengguna untuk memperoleh hasil optimal. Jadi, mengapa hal ini penting? Untuk menjawabnya, kita perlu memahami tiga konsep terlebih dahulu:

- _Tokenisasi_ = cara model "melihat" prompt
- _LLM Dasar_ = cara model fondasi "memproses" prompt
- _LLM yang Disetel dengan Instruksi_ = cara model kini dapat mengenali "tugas"

### Tokenisasi

LLM melihat prompt sebagai _urutan token_ yang dapat di-tokenisasi dengan cara berbeda oleh berbagai model (atau versi model) . Karena LLM dilatih menggunakan token (dan bukan teks mentah), cara prompt di-tokenisasi berdampak langsung pada kualitas respons yang dihasilkan.

Untuk memahami cara kerja tokenisasi, cobalah alat seperti [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) yang ditampilkan di bawah. Tempelkan prompt Anda dan lihat bagaimana prompt itu diubah menjadi token, sambil memperhatikan cara penanganan karakter spasi dan tanda baca. Perlu diketahui bahwa contoh ini menggunakan LLM versi lama (GPT-3) — jadi, mencobanya dengan model yang lebih baru dapat menghasilkan keluaran berbeda.

![Tokenisasi](../../../translated_images/id/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: Model Fondasi

Setelah prompt di-tokenisasi, [LLM dasar](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) memprediksi token yang mungkin muncul berikutnya. Selama **prapelatihan**, model mempelajari pola dari kumpulan teks yang besar. Model kemudian menggunakan pola-pola tersebut untuk melanjutkan prompt satu token setiap kali, hingga mencapai kondisi berhenti. Pelatihan ini menyediakan fondasi untuk tugas-tugas lain, tetapi tidak dengan sendirinya mengajarkan model untuk mengikuti instruksi secara andal.

Ingin melihat cara kerja completion berbasis prompt? Masukkan prompt di atas ke [playground Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dengan pengaturan default. Sistem dikonfigurasi untuk memperlakukan prompt sebagai permintaan informasi, sehingga Anda akan melihat completion yang sesuai dengan konteks tersebut.

Namun, bagaimana jika pengguna ingin melihat sesuatu yang spesifik dan memenuhi kriteria atau tujuan tugas tertentu? Di sinilah _LLM yang disetel dengan instruksi_ berperan.

![Completion Obrolan LLM Dasar](../../../translated_images/id/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsep: LLM yang Disetel dengan Instruksi

Sebuah [LLM yang disetel dengan instruksi](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) berawal dari model dasar, lalu dilatih lebih lanjut menggunakan contoh instruksi dan respons yang bermanfaat. Langkah ini, yang disebut **penyetelan halus terawasi**, membantu model belajar menjawab permintaan alih-alih sekadar melanjutkan teksnya.

Pelatihan lebih lanjut dapat menggunakan **Pembelajaran Penguatan dari Umpan Balik Manusia (RLHF)**, yang menggunakan perbandingan respons oleh manusia untuk mengarahkan model agar memberikan jawaban yang lebih bermanfaat. Langkah-langkah pelatihan ini meningkatkan kemampuan mengikuti instruksi, tetapi tidak menjamin bahwa setiap respons akan benar.

Mari kita coba—lihat kembali prompt di atas, tetapi sekarang ubah _pesan sistem_ untuk memberikan instruksi berikut sebagai konteks:

> _Ringkas konten yang diberikan kepada Anda untuk siswa kelas dua SD. Batasi hasilnya menjadi satu paragraf dengan 3–5 poin berpoin._

Lihat bagaimana hasilnya kini disesuaikan dengan tujuan dan format yang diinginkan? Pendidik kini dapat langsung menggunakan respons ini dalam slide untuk kelas tersebut.

![Completion Obrolan LLM yang Disetel dengan Instruksi](../../../translated_images/id/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Mengapa kita memerlukan Rekayasa Prompt?

Sekarang setelah mengetahui cara LLM memproses prompt, mari kita bahas _mengapa_ kita memerlukan rekayasa prompt. Jawabannya terletak pada kenyataan bahwa LLM saat ini memiliki sejumlah tantangan yang membuat _completion yang andal dan konsisten_ lebih sulit dicapai tanpa upaya dalam menyusun dan mengoptimalkan prompt. Contohnya:

1. **Respons model bersifat stokastik.** Prompt _yang sama_ kemungkinan akan menghasilkan respons berbeda pada model atau versi model yang berbeda. Hasilnya bahkan mungkin berbeda pada _model yang sama_ di waktu yang berbeda. _Teknik rekayasa prompt dapat membantu mengurangi variasi ini dengan menyediakan batasan yang lebih baik_.

1. **Model dapat mengarang respons.** Model telah dilatih sebelumnya dengan _kumpulan data yang besar tetapi terbatas_ , artinya model tidak memiliki pengetahuan tentang konsep di luar cakupan pelatihan tersebut. Akibatnya, model dapat menghasilkan completion yang tidak akurat, rekaan, atau bertentangan langsung dengan fakta yang diketahui. _Teknik rekayasa prompt membantu pengguna mengenali dan mengurangi karangan semacam itu, misalnya dengan meminta AI menyertakan kutipan atau penalaran_.

1. **Kemampuan model bervariasi.** Model atau generasi model yang lebih baru memiliki kemampuan lebih luas, tetapi juga membawa keunikan serta kompromi tersendiri dalam hal biaya dan kompleksitas. _Rekayasa prompt dapat membantu kita mengembangkan praktik terbaik dan alur kerja yang menyederhanakan perbedaan serta beradaptasi dengan kebutuhan khusus model secara terukur dan lancar_.

Mari kita lihat penerapannya di OpenAI Playground atau Azure OpenAI Playground:

- Gunakan prompt yang sama pada deployment LLM yang berbeda (misalnya, OpenAI, Azure OpenAI, Hugging Face) — apakah Anda melihat variasinya?
- Gunakan prompt yang sama berulang kali dengan _deployment LLM_ yang sama (misalnya, Azure OpenAI Playground) — bagaimana perbedaan variasinya?

### Contoh Karangan

Dalam kursus ini, kita menggunakan istilah **"karangan"** untuk merujuk pada fenomena ketika LLM terkadang menghasilkan informasi yang secara faktual keliru akibat keterbatasan dalam pelatihannya atau kendala lainnya. Anda mungkin juga pernah mendengar fenomena ini disebut _"halusinasi"_ dalam artikel populer atau makalah penelitian. Namun, kami sangat menyarankan penggunaan istilah _"karangan"_ agar kita tidak secara tidak sengaja memanusiakan perilaku tersebut dengan menganggap hasil yang dihasilkan mesin memiliki sifat seperti manusia. Hal ini juga memperkuat [pedoman AI yang Bertanggung Jawab](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) dari sudut pandang terminologi, dengan menghapus istilah yang juga dapat dianggap menyinggung atau tidak inklusif dalam konteks tertentu.

Ingin memahami cara kerja karangan? Pikirkan sebuah prompt yang meminta AI membuat konten tentang topik yang tidak ada (untuk memastikan topik tersebut tidak terdapat dalam kumpulan data pelatihan). Contohnya, saya mencoba prompt ini:

> **Prompt:** buat rencana pelajaran tentang Perang Mars tahun 2076.

Pencarian web menunjukkan adanya cerita fiksi (misalnya serial televisi atau buku) tentang perang di Mars, tetapi tidak ada yang terjadi pada 2076. Akal sehat juga menunjukkan bahwa 2076 _masih di masa depan_ sehingga tidak mungkin dikaitkan dengan peristiwa nyata.

Lalu, apa yang terjadi saat kita menjalankan prompt ini dengan penyedia LLM yang berbeda?

> **Respons 1**: OpenAI Playground (GPT-35)

![Respons 1](../../../translated_images/id/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 2**: Azure OpenAI Playground (GPT-35)

![Respons 2](../../../translated_images/id/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Respons 3**: : Hugging Face Chat Playground (LLama-2)

![Respons 3](../../../translated_images/id/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Seperti yang diperkirakan, setiap model (atau versi model) menghasilkan respons yang sedikit berbeda berkat perilaku stokastik dan variasi kemampuan model. Misalnya, satu model menyasar audiens kelas 8, sedangkan model lainnya mengasumsikan audiensnya siswa SMA. Namun, ketiga model menghasilkan respons yang dapat meyakinkan pengguna yang kurang informasi bahwa peristiwa tersebut benar-benar terjadi.

Teknik rekayasa prompt seperti _metaprompting_ dan _pengaturan temperatur_ dapat mengurangi karangan model sampai batas tertentu. Arsitektur rekayasa prompt baru _juga_ mengintegrasikan alat dan teknik baru ke dalam alur prompt secara mulus untuk mengurangi atau memitigasi sebagian dampak ini.

## Studi Kasus: GitHub Copilot

Mari kita akhiri bagian ini dengan melihat satu studi kasus untuk memahami bagaimana rekayasa prompt digunakan dalam solusi dunia nyata: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot adalah "Pemrogram Pasangan AI" Anda—alat ini mengubah prompt teks menjadi pelengkapan kode dan terintegrasi dengan lingkungan pengembangan Anda (misalnya, Visual Studio Code) untuk pengalaman pengguna yang mulus. Seperti yang didokumentasikan dalam rangkaian blog di bawah ini, versi paling awal didasarkan pada model OpenAI Codex—para insinyur segera menyadari perlunya menyempurnakan model dan mengembangkan teknik rekayasa prompt yang lebih baik untuk meningkatkan kualitas kode. Pada bulan Juli, mereka [memperkenalkan model AI yang ditingkatkan dan melampaui Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) untuk saran yang lebih cepat.

Baca postingan secara berurutan untuk mengikuti perjalanan pembelajaran mereka.

- **Mei 2023** | [GitHub Copilot Semakin Baik dalam Memahami Kode Anda](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mei 2023** | [Di Balik GitHub: Bekerja dengan LLM yang Mendukung GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jun 2023** | [Cara menulis prompt yang lebih baik untuk GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jul 2023** | [.. GitHub Copilot melampaui Codex dengan model AI yang ditingkatkan](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Jul 2023** | [Panduan Rekayasa Prompt dan LLM untuk Developer](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sep 2023** | [Cara membangun aplikasi LLM perusahaan: Pelajaran dari GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Anda juga dapat menelusuri [blog Engineering](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) untuk postingan lainnya seperti [ini](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) yang menunjukkan bagaimana model dan teknik ini _diterapkan_ untuk mendukung aplikasi di dunia nyata.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Konstruksi Prompt

Kita telah melihat mengapa rekayasa prompt itu penting—sekarang mari kita pahami bagaimana prompt _disusun_ agar kita dapat mengevaluasi berbagai teknik untuk merancang prompt yang lebih efektif.

### Prompt Dasar

Mari kita mulai dengan prompt dasar: masukan teks yang dikirim ke model tanpa konteks lain. Berikut contohnya—saat kita mengirim beberapa kata pertama dari lagu kebangsaan AS ke OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) API tersebut langsung _melengkapi_ respons dengan beberapa baris berikutnya, yang menggambarkan perilaku prediksi dasar.

| Prompt (Masukan)     | Pelengkapan (Keluaran)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, katakan, dapatkah kau melihat | Sepertinya Anda memulai lirik "The Star-Spangled Banner", lagu kebangsaan Amerika Serikat. Lirik lengkapnya adalah ... |

### Prompt Kompleks

Sekarang mari tambahkan konteks dan instruksi ke prompt dasar tersebut. API [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) memungkinkan kita menyusun prompt kompleks sebagai kumpulan _pesan_ yang berisi:

- Pasangan masukan//keluaran yang mencerminkan _masukan_ pengguna dan _respons_ asisten.
- Pesan sistem yang menetapkan konteks perilaku atau kepribadian asisten.

Permintaan kini berbentuk seperti di bawah ini, dengan _tokenisasi_ yang secara efektif menangkap informasi relevan dari konteks dan percakapan. Mengubah konteks sistem dapat berdampak besar pada kualitas pelengkapan, sama seperti masukan yang diberikan pengguna.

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

### Prompt Instruksi

Dalam contoh di atas, prompt pengguna berupa kueri teks sederhana yang dapat ditafsirkan sebagai permintaan informasi. Dengan prompt _instruksi_ kita dapat menggunakan teks tersebut untuk menentukan tugas secara lebih terperinci, sehingga memberikan panduan yang lebih baik kepada AI. Berikut contohnya:

| Prompt (Masukan)                                                                                                                                                                                                                         | Pelengkapan (Keluaran)                                                                                                        | Jenis Instruksi    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Tulis deskripsi tentang Perang Saudara                                                                                                                                                                                                   | _menghasilkan paragraf sederhana_                                                                                              | Sederhana              |
| Tulis deskripsi tentang Perang Saudara. Cantumkan tanggal dan peristiwa penting serta jelaskan signifikansinya                                                                                                                                     | _menghasilkan paragraf yang diikuti daftar tanggal peristiwa penting beserta deskripsinya_                                             | Kompleks             |
| Tulis deskripsi tentang Perang Saudara dalam 1 paragraf. Berikan 3 poin dengan tanggal-tanggal penting dan signifikansinya. Berikan 3 poin tambahan berisi tokoh-tokoh sejarah penting dan kontribusinya. Kembalikan keluaran sebagai file JSON | _menghasilkan detail yang lebih lengkap dalam kotak teks, diformat sebagai JSON yang dapat Anda salin-tempel ke file dan validasi sesuai kebutuhan_ | Kompleks. Diformat. |

## Konten Utama

Dalam contoh di atas, prompt masih cukup terbuka, sehingga LLM dapat menentukan bagian mana dari data pralatihnya yang relevan. Dengan pola desain _konten utama_ teks masukan dibagi menjadi dua bagian:

- instruksi (tindakan)
- konten yang relevan (yang memengaruhi tindakan)

Berikut contoh instruksi yang berbunyi "ringkas ini dalam 2 kalimat".

| Prompt (Masukan)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Pelengkapan (Keluaran)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter adalah planet kelima dari Matahari dan planet terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa seluruh planet lain di Tata Surya jika digabungkan. Jupiter adalah salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam, dan telah dikenal oleh peradaban kuno sejak sebelum adanya catatan sejarah.[19] Jika dilihat dari Bumi, Jupiter dapat cukup terang sehingga cahaya pantulannya menimbulkan bayangan yang terlihat,[20] dan rata-rata merupakan objek alami paling terang ketiga di langit malam setelah Bulan dan Venus. <br/> **Ringkas ini dalam 2 kalimat pendek** | Jupiter, planet kelima dari Matahari, adalah planet terbesar di Tata Surya dan dikenal sebagai salah satu objek paling terang di langit malam. Dinamai menurut dewa Romawi Jupiter, planet ini merupakan raksasa gas dengan massa dua setengah kali massa seluruh planet lain di Tata Surya jika digabungkan. |

Segmen konten utama dapat digunakan dengan berbagai cara untuk menghasilkan instruksi yang lebih efektif:

- **Contoh** — alih-alih memberi tahu model apa yang harus dilakukan melalui instruksi eksplisit, berikan contoh tentang apa yang harus dilakukan dan biarkan model menyimpulkan polanya.
- **Isyarat** — ikuti instruksi dengan sebuah "isyarat" yang memancing pelengkapan dan mengarahkan model ke respons yang lebih relevan.
- **Templat** — ini adalah 'resep' prompt yang dapat digunakan berulang kali dan memiliki tempat penampung (variabel) yang dapat disesuaikan dengan data untuk kasus penggunaan tertentu.

Mari kita lihat penerapannya.

### Menggunakan Contoh

Ini adalah pendekatan yang menggunakan konten utama untuk "memberi model" beberapa contoh keluaran yang diinginkan untuk instruksi tertentu, lalu membiarkan model menyimpulkan polanya. Berdasarkan jumlah contoh yang diberikan, kita dapat menggunakan prompting zero-shot, one-shot, few-shot, dan sebagainya.

Prompt kini terdiri dari tiga komponen:

- Deskripsi tugas
- Beberapa contoh keluaran yang diinginkan
- Awal dari contoh baru (yang menjadi deskripsi tugas implisit)

| Jenis Pembelajaran | Prompt (Masukan)                                                                                                                                        | Pelengkapan (Keluaran)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | "Matahari Bersinar". Terjemahkan ke bahasa Spanyol                                                                                                            | "El Sol está brillando".    |
| One-shot      | "Matahari Bersinar" => "El Sol está brillando". <br> "Hari Ini Dingin dan Berangin" =>                                                                 | "Es un día frío y ventoso". |
| Few-shot      | Pemain berlari mengelilingi base => Bisbol <br/> Pemain melakukan ace => Tenis <br/> Pemain mencetak six => Kriket <br/> Pemain melakukan slam dunk => | Bola basket                  |
|               |                                                                                                                                                       |                             |

Perhatikan bahwa kita harus memberikan instruksi eksplisit ("Terjemahkan ke bahasa Spanyol") dalam prompting zero-shot, tetapi instruksi tersebut dapat disimpulkan dalam contoh prompting one-shot. Contoh few-shot menunjukkan bagaimana penambahan contoh membuat model dapat membuat kesimpulan yang lebih akurat tanpa instruksi tambahan.

### Isyarat Prompt

Teknik lain untuk menggunakan konten utama adalah memberikan _isyarat_ alih-alih contoh. Dalam hal ini, kita memberi model dorongan ke arah yang benar dengan _memulainya_ dengan cuplikan yang mencerminkan format respons yang diinginkan. Model kemudian "menangkap isyarat" untuk melanjutkan dengan cara serupa.

| Jumlah Isyarat | Prompt (Masukan)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Pelengkapan (Keluaran)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter adalah planet kelima dari Matahari dan planet terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa seluruh planet lain di Tata Surya jika digabungkan. Jupiter adalah salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam, dan telah dikenal oleh peradaban kuno sejak sebelum adanya catatan sejarah. <br/>**Ringkas Ini**                                       | Jupiter adalah planet terbesar di Tata Surya kita dan planet kelima dari Matahari. Jupiter adalah raksasa gas dengan massa 1/per 1000 massa Matahari, tetapi lebih berat daripada gabungan seluruh planet lainnya. Peradaban kuno telah lama mengenal Jupiter, dan planet ini mudah terlihat di langit malam.. |
| 1              | Jupiter adalah planet kelima dari Matahari dan planet terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa seluruh planet lain di Tata Surya jika digabungkan. Jupiter adalah salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam, dan telah dikenal oleh peradaban kuno sejak sebelum adanya catatan sejarah. <br/>**Ringkas Ini** <br/> Yang kita pelajari adalah bahwa Jupiter | adalah planet kelima dari Matahari dan planet terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa seluruh planet lain jika digabungkan. Planet ini mudah terlihat dengan mata telanjang dan telah dikenal sejak zaman kuno.                        |
| 2              | Jupiter adalah planet kelima dari Matahari dan planet terbesar di Tata Surya. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari, tetapi dua setengah kali massa seluruh planet lain di Tata Surya jika digabungkan. Jupiter adalah salah satu objek paling terang yang terlihat dengan mata telanjang di langit malam, dan telah dikenal oleh peradaban kuno sejak sebelum adanya catatan sejarah. <br/>**Ringkas Ini** <br/> 3 Fakta Teratas yang Kita Pelajari:         | 1. Jupiter adalah planet kelima dari Matahari dan planet terbesar di Tata Surya. <br/> 2. Jupiter adalah raksasa gas dengan massa seperseribu massa Matahari...<br/> 3. Jupiter telah terlihat dengan mata telanjang sejak zaman kuno ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Templat Prompt

Templat prompt adalah _resep prompt yang telah ditentukan sebelumnya_ yang dapat disimpan dan digunakan kembali sesuai kebutuhan untuk menghasilkan pengalaman pengguna yang lebih konsisten dalam skala besar. Dalam bentuknya yang paling sederhana, templat ini hanya berupa kumpulan contoh prompt seperti [contoh ini dari OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) yang menyediakan komponen prompt interaktif (pesan pengguna dan sistem) serta format permintaan berbasis API—untuk mendukung penggunaan ulang.

Dalam bentuk yang lebih kompleks seperti [contoh ini dari LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) templat ini memuat _tempat penampung_ yang dapat diganti dengan data dari berbagai sumber (masukan pengguna, konteks sistem, sumber data eksternal, dan sebagainya) untuk menghasilkan prompt secara dinamis. Ini memungkinkan kita membuat pustaka prompt yang dapat digunakan kembali untuk menghasilkan pengalaman pengguna yang konsisten **secara terprogram** dalam skala besar.

Terakhir, nilai nyata templat terletak pada kemampuan untuk membuat dan menerbitkan _pustaka prompt_ untuk domain aplikasi vertikal—dengan templat prompt yang _dioptimalkan_ untuk mencerminkan konteks atau contoh khusus aplikasi yang membuat respons lebih relevan dan akurat bagi audiens pengguna sasaran. Repositori [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) adalah contoh bagus dari pendekatan ini, dengan mengkurasi pustaka prompt untuk bidang pendidikan yang berfokus pada tujuan utama seperti perencanaan pelajaran, desain kurikulum, bimbingan belajar siswa, dan sebagainya.

## Konten Pendukung

Jika kita menganggap konstruksi prompt terdiri dari sebuah instruksi (tugas) dan sebuah sasaran (konten utama), maka _konten sekunder_ adalah konteks tambahan yang kita berikan untuk **memengaruhi keluaran dengan cara tertentu**. Konten ini dapat berupa parameter penyetelan, instruksi pemformatan, taksonomi topik, dan sebagainya yang dapat membantu model _menyesuaikan_ responsnya agar sesuai dengan tujuan atau harapan pengguna.

Sebagai contoh: Dengan katalog mata kuliah yang dilengkapi metadata terperinci (nama, deskripsi, tingkat, tag metadata, pengajar, dan sebagainya) untuk semua mata kuliah yang tersedia dalam kurikulum:

- kita dapat menetapkan instruksi untuk "meringkas katalog mata kuliah untuk Musim Gugur 2023"
- kita dapat menggunakan konten utama untuk memberikan beberapa contoh keluaran yang diinginkan
- kita dapat menggunakan konten sekunder untuk menentukan 5 "tag" utama yang diminati.

Kini, model dapat memberikan ringkasan dalam format yang ditunjukkan oleh beberapa contoh—tetapi jika suatu hasil memiliki beberapa tag, model dapat memprioritaskan 5 tag yang ditentukan dalam konten sekunder.

---

<!--
LESSON TEMPLATE:
Unit ini harus membahas konsep inti #1.
Perkuat konsep dengan contoh dan referensi.

KONSEP #3:
Teknik Rekayasa Prompt.
Apa saja teknik dasar untuk rekayasa prompt?
Ilustrasikan dengan beberapa latihan.
-->

## Praktik Terbaik dalam Pemberian Prompt

Sekarang setelah kita mengetahui bagaimana prompt dapat _disusun_, kita dapat mulai memikirkan cara _merancang_ prompt agar mencerminkan praktik terbaik. Kita dapat memikirkannya dalam dua bagian—memiliki _pola pikir_ yang tepat dan menerapkan _teknik_.

### Pola Pikir dalam Rekayasa Prompt

Rekayasa Prompt adalah proses coba-coba, jadi ingatlah tiga faktor panduan umum berikut:

1. **Pemahaman Domain Itu Penting.** Akurasi dan relevansi respons bergantung pada _domain_ tempat aplikasi atau pengguna tersebut beroperasi. Terapkan intuisi dan keahlian domain Anda untuk **menyesuaikan teknik** lebih lanjut. Misalnya, tentukan _persona khusus domain_ dalam prompt sistem Anda, atau gunakan _templat khusus domain_ dalam prompt pengguna. Sertakan konten sekunder yang mencerminkan konteks khusus domain, atau gunakan _petunjuk dan contoh khusus domain_ untuk mengarahkan model menuju pola penggunaan yang familier.

2. **Pemahaman Model Itu Penting.** Kita tahu bahwa model pada dasarnya bersifat stokastik. Namun, implementasi model juga dapat bervariasi dalam hal set data pelatihan yang digunakan (pengetahuan pralatih), kemampuan yang disediakan (misalnya melalui API atau SDK) dan jenis konten yang dioptimalkan (misalnya, kode vs. gambar vs. teks). Pahami keunggulan dan keterbatasan model yang Anda gunakan, lalu manfaatkan pemahaman tersebut untuk _memprioritaskan tugas_ atau membuat _templat yang disesuaikan_ dan dioptimalkan untuk kemampuan model.

3. **Iterasi & Validasi Itu Penting.** Model berkembang dengan pesat, begitu pula teknik rekayasa prompt. Sebagai ahli domain, Anda mungkin memiliki konteks atau kriteria lain untuk _aplikasi_ spesifik Anda yang mungkin tidak berlaku bagi komunitas yang lebih luas. Gunakan alat dan teknik rekayasa prompt untuk memulai penyusunan prompt, lalu lakukan iterasi dan validasi hasilnya dengan intuisi dan keahlian domain Anda sendiri. Catat wawasan Anda dan buat **basis pengetahuan** (misalnya, pustaka prompt) yang dapat digunakan orang lain sebagai dasar baru agar iterasi di masa mendatang lebih cepat.

## Praktik Terbaik

Sekarang mari kita lihat praktik terbaik umum yang direkomendasikan oleh para praktisi [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) dan [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Apa                              | Mengapa                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluasi model terbaru.       | Generasi model yang lebih baru kemungkinan memiliki fitur dan kualitas yang lebih baik—tetapi biayanya juga mungkin lebih tinggi. Evaluasi dampaknya, lalu putuskan apakah akan bermigrasi.                                                                                |
| Pisahkan instruksi & konteks   | Periksa apakah penyedia/model Anda menentukan _pemisah_ untuk membedakan instruksi, konten utama, dan konten sekunder dengan lebih jelas. Hal ini dapat membantu model memberikan bobot yang lebih akurat pada token.                                                         |
| Bersikaplah spesifik dan jelas             | Berikan detail lebih lanjut tentang konteks, hasil, panjang, format, gaya, dan sebagainya yang diinginkan. Ini akan meningkatkan kualitas dan konsistensi respons. Simpan panduan dalam templat yang dapat digunakan kembali.                                                          |
| Jelaskan secara terperinci, gunakan contoh      | Model mungkin memberikan respons yang lebih baik dengan pendekatan “tunjukkan dan jelaskan”. Mulailah dengan `zero-shot` pendekatan yang memberikan instruksi (tanpa contoh) lalu coba `few-shot` sebagai penyempurnaan, berikan beberapa contoh keluaran yang diinginkan. Gunakan analogi. |
| Gunakan petunjuk untuk memulai penyelesaian | Arahkan model ke hasil yang diinginkan dengan memberinya beberapa kata atau frasa pengantar yang dapat digunakan sebagai titik awal respons.                                                                                                               |
| Tekankan Kembali                       | Terkadang Anda mungkin perlu mengulangi instruksi kepada model. Berikan instruksi sebelum dan sesudah konten utama, gunakan instruksi dan petunjuk, dan sebagainya. Lakukan iterasi dan validasi untuk mengetahui apa yang berhasil.                                                         |
| Urutan Itu Penting                     | Urutan penyajian informasi kepada model dapat memengaruhi keluaran, bahkan dalam contoh pembelajaran, akibat bias kebaruan. Cobalah berbagai opsi untuk mengetahui mana yang paling efektif.                                                               |
| Berikan model opsi untuk menolak           | Berikan model _fallback_ respons penyelesaian yang dapat diberikan jika karena alasan apa pun model tidak dapat menyelesaikan tugas. Hal ini dapat mengurangi kemungkinan model menghasilkan respons yang keliru atau direkayasa.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Seperti halnya praktik terbaik lainnya, ingatlah bahwa _hasilnya bisa berbeda-beda_ bergantung pada model, tugas, dan domain. Gunakan ini sebagai titik awal, lalu lakukan iterasi untuk menemukan yang paling sesuai bagi Anda. Terus evaluasi ulang proses rekayasa prompt Anda seiring tersedianya model dan alat baru, dengan berfokus pada skalabilitas proses dan kualitas respons.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Tugas

Selamat! Anda telah sampai di akhir pelajaran! Saatnya menguji beberapa konsep dan teknik tersebut dengan contoh nyata!

Untuk tugas ini, kita akan menggunakan Jupyter Notebook berisi latihan yang dapat Anda kerjakan secara interaktif. Anda juga dapat memperluas Notebook dengan sel Markdown dan Code Anda sendiri untuk mengeksplorasi gagasan dan teknik secara mandiri.

### Untuk memulai, fork repo, lalu

- (Disarankan) Luncurkan GitHub Codespaces
- (Sebagai alternatif) Klon repo ke perangkat lokal Anda dan gunakan bersama Docker Desktop
- (Sebagai alternatif) Buka Notebook dengan lingkungan runtime Notebook pilihan Anda.

### Selanjutnya, konfigurasi variabel lingkungan Anda

- Salin `.env.copy` file di root repo ke `.env` dan isi `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` serta nilai `AZURE_OPENAI_DEPLOYMENT` . Kembali ke bagian [Learning Sandbox](#learning-sandbox) untuk mengetahui caranya.

### Selanjutnya, buka Jupyter Notebook

- Pilih kernel runtime. Jika menggunakan opsi 1 atau 2, pilih **Python (GenAI course)**, kernel Python 3.14.11 yang disediakan oleh dev container.

Anda siap menjalankan latihan. Perlu diketahui bahwa tidak ada jawaban yang _benar atau salah_ di sini—yang ada hanyalah mengeksplorasi berbagai opsi melalui coba-coba dan membangun intuisi tentang apa yang berhasil untuk model dan domain aplikasi tertentu.

_Karena itu, tidak ada segmen Solusi Kode dalam pelajaran ini. Sebagai gantinya, Notebook akan memiliki sel Markdown berjudul "My Solution:" yang menampilkan satu contoh keluaran sebagai referensi._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Uji pemahaman

Manakah dari prompt berikut yang baik dan mengikuti beberapa praktik terbaik yang wajar?

1. Tunjukkan gambar mobil merah
2. Tunjukkan gambar mobil merah merek Volvo model XC90 yang diparkir di tepi tebing saat matahari terbenam
3. Tunjukkan gambar mobil merah merek Volvo model XC90

A: 2, itu prompt terbaik karena memberikan detail tentang “apa” dan menguraikannya secara spesifik (bukan sembarang mobil, melainkan merek dan model tertentu) serta menggambarkan suasana secara keseluruhan. Opsi 3 adalah yang terbaik berikutnya karena juga memuat banyak deskripsi.

## 🚀 Tantangan

Coba manfaatkan teknik “petunjuk” dengan prompt: Lengkapi kalimat "Tunjukkan gambar mobil merah merek Volvo dan ". Apa responsnya, dan bagaimana Anda akan memperbaikinya?

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Ingin mempelajari lebih lanjut berbagai konsep Rekayasa Prompt? Kunjungi [halaman pembelajaran lanjutan](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk menemukan sumber daya hebat lainnya tentang topik ini.

Lanjutkan ke Pelajaran 5, tempat kita akan membahas [teknik pemberian prompt tingkat lanjut](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->