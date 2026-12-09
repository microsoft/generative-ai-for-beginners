# Menjelajahi dan membandingkan berbagai LLM

[![Menjelajahi dan membandingkan berbagai LLM](../../../translated_images/id/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klik gambar di atas untuk melihat video pelajaran ini_

Pada pelajaran sebelumnya, kita telah melihat bagaimana AI Generatif mengubah lanskap teknologi, cara kerja Large Language Models (LLM), dan bagaimana sebuah bisnis—seperti startup kita—dapat menerapkannya untuk kasus penggunaan mereka dan berkembang! Dalam bab ini, kita akan membandingkan dan membedakan berbagai jenis large language model (LLM) untuk memahami kelebihan dan kekurangannya.

Langkah berikutnya dalam perjalanan startup kita adalah menjelajahi lanskap LLM saat ini dan memahami mana yang sesuai untuk kasus penggunaan kita.

## Pendahuluan

Pelajaran ini akan membahas:

- Berbagai jenis LLM dalam lanskap saat ini.
- Menguji, mengiterasi, dan membandingkan berbagai model untuk kasus penggunaan Anda di Azure.
- Cara menerapkan LLM.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Memilih model yang tepat untuk kasus penggunaan Anda.
- Memahami cara menguji, mengiterasi, dan meningkatkan kinerja model Anda.
- Mengetahui cara bisnis menerapkan model.

## Memahami berbagai jenis LLM

LLM dapat dikelompokkan ke dalam beberapa kategori berdasarkan arsitektur, data pelatihan, dan kasus penggunaannya. Memahami perbedaan ini akan membantu startup kita memilih model yang tepat untuk skenario tersebut, serta memahami cara menguji, mengiterasi, dan meningkatkan kinerja.

Ada banyak jenis model LLM, pilihan model Anda bergantung pada tujuan penggunaannya, data Anda, berapa banyak biaya yang siap Anda keluarkan, dan banyak hal lainnya.

Bergantung pada apakah Anda ingin menggunakan model untuk teks, audio, video, pembuatan gambar, dan sebagainya, Anda mungkin akan memilih jenis model yang berbeda.

- **Pengenalan audio dan ucapan**. Model bergaya Whisper masih berguna sebagai model pengenalan ucapan serbaguna, tetapi pilihan untuk produksi kini juga mencakup model ucapan-ke-teks yang lebih baru seperti `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, dan varian diarization. Evaluasi cakupan bahasa, diarization, dukungan waktu nyata, latensi, dan biaya untuk skenario Anda. Pelajari lebih lanjut di [dokumentasi ucapan-ke-teks OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Pembuatan gambar**. DALL-E dan Midjourney merupakan pilihan pembuatan gambar yang terkenal, tetapi API gambar OpenAI saat ini berpusat pada model GPT Image seperti `gpt-image-2`, sementara Stable Diffusion, Imagen, Flux, dan keluarga model lainnya juga merupakan pilihan umum. Bandingkan kepatuhan terhadap prompt, dukungan pengeditan, kendali gaya, persyaratan keamanan, dan lisensi. Pelajari lebih lanjut di [panduan pembuatan gambar OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) dan Bab 9 kurikulum ini.

- **Pembuatan teks**. Model teks kini mencakup model mutakhir, model penalaran, model kecil berlatensi rendah, dan model dengan bobot terbuka. Contoh saat ini mencakup model OpenAI GPT-5.x, model Anthropic Claude 4.x, model Google Gemini 3.x, model Meta Llama 4, dan model Mistral. Jangan memilih hanya berdasarkan tanggal rilis atau harga; bandingkan kualitas tugas, latensi, jendela konteks, penggunaan alat, perilaku keamanan, ketersediaan regional, dan total biaya. [Katalog model Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) adalah tempat yang tepat untuk membandingkan model yang tersedia di Azure.

- **Multimodalitas**. Banyak model saat ini dapat memproses lebih dari sekadar teks. Sebagian menerima masukan gambar, audio, atau video; sebagian dapat memanggil alat; dan model khusus dapat menghasilkan gambar, audio, atau video. Misalnya, model OpenAI saat ini mendukung masukan teks dan gambar, model Gemini dapat mendukung masukan teks, kode, gambar, audio, dan video bergantung pada variannya, sedangkan Llama 4 Scout dan Maverick adalah model multimodal bawaan dengan bobot terbuka. Selalu periksa kartu model masing-masing untuk mengetahui modalitas masukan dan keluaran yang didukung sebelum membangun alur kerja yang mengandalkannya.

Memilih model berarti Anda mendapatkan beberapa kemampuan dasar, tetapi kemampuan tersebut mungkin belum cukup. Sering kali, Anda memiliki data khusus perusahaan yang perlu disampaikan kepada LLM dengan cara tertentu. Ada beberapa pilihan untuk menanganinya, yang akan dibahas lebih lanjut di bagian selanjutnya.

### Foundation Model versus LLM

Istilah Foundation Model [dicetuskan oleh para peneliti Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) dan didefinisikan sebagai model AI yang memenuhi beberapa kriteria, seperti:

- **Model ini dilatih menggunakan pembelajaran tanpa pengawasan atau pembelajaran mandiri**, yang berarti model dilatih dengan data multimodal tanpa label, dan tidak memerlukan anotasi atau pelabelan data oleh manusia dalam proses pelatihannya.
- **Model ini berukuran sangat besar**, didasarkan pada jaringan neural yang sangat dalam dan dilatih dengan miliaran parameter.
- **Model ini biasanya dimaksudkan untuk menjadi ‘fondasi’ bagi model lain**, yang berarti dapat digunakan sebagai titik awal untuk membangun model lain di atasnya, melalui fine-tuning.

![Foundation Model versus LLM](../../../translated_images/id/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Sumber gambar: [Panduan Penting tentang Foundation Model dan Large Language Model | oleh Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Untuk memperjelas perbedaan ini, mari kita gunakan ChatGPT sebagai contoh historis. Versi awal ChatGPT menggunakan GPT-3.5 sebagai foundation model. OpenAI kemudian menggunakan data khusus obrolan dan teknik penyelarasan untuk membuat versi yang disetel agar bekerja lebih baik dalam skenario percakapan, seperti chatbot. Layanan AI modern sering mengalihkan permintaan di antara beberapa varian model, sehingga nama layanan dan nama model yang mendasarinya tidak selalu sama.

![Foundation Model](../../../translated_images/id/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Sumber gambar: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Model dengan Bobot Terbuka/Sumber Terbuka versus Model Proprietari

Cara lain untuk mengategorikan LLM adalah berdasarkan apakah model tersebut memiliki bobot terbuka, sumber terbuka, atau bersifat proprietari.

Model sumber terbuka dan model dengan bobot terbuka menyediakan artefak model untuk diperiksa, diunduh, atau disesuaikan, tetapi lisensinya berbeda-beda. Sebagian sepenuhnya bersumber terbuka, sementara yang lain merupakan model dengan bobot terbuka yang memiliki batasan penggunaan. Model-model ini dapat berguna ketika bisnis membutuhkan kendali lebih besar atas penerapan, lokasi data, biaya, atau penyesuaian. Namun, tim tetap perlu meninjau ketentuan lisensi, biaya penyajian, pemeliharaan, pembaruan keamanan, dan kualitas evaluasi sebelum menggunakannya di lingkungan produksi. Contohnya mencakup [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), beberapa [model Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), dan banyak model yang dihosting di [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Model proprietari dimiliki dan dihosting oleh penyedia. Model-model ini sering dioptimalkan untuk penggunaan produksi terkelola dan dapat menawarkan dukungan yang kuat, sistem keamanan, integrasi alat, dan skalabilitas. Namun, pelanggan biasanya tidak dapat memeriksa atau mengubah bobot model, dan harus meninjau ketentuan penyedia terkait privasi, penyimpanan data, kepatuhan, dan penggunaan yang dapat diterima. Contohnya mencakup [model OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), dan [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding versus Pembuatan Gambar versus Pembuatan Teks dan Kode

LLM juga dapat dikategorikan berdasarkan keluaran yang dihasilkannya.

Embedding adalah sekumpulan model yang dapat mengubah teks menjadi bentuk numerik, yang disebut embedding, yaitu representasi numerik dari teks masukan. Embedding memudahkan mesin memahami hubungan antar kata atau kalimat dan dapat digunakan sebagai masukan oleh model lain, seperti model klasifikasi atau model pengelompokan yang berkinerja lebih baik pada data numerik. Model embedding sering digunakan untuk pembelajaran transfer, yaitu ketika model dibuat untuk tugas pengganti yang memiliki banyak data, lalu bobot model (embedding) digunakan kembali untuk tugas lanjutan lainnya. Contoh kategori ini adalah [embedding OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/id/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Model pembuatan gambar adalah model yang menghasilkan gambar. Model-model ini sering digunakan untuk pengeditan gambar, sintesis gambar, dan penerjemahan gambar. Model pembuatan gambar sering dilatih dengan kumpulan data gambar berukuran besar, seperti [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), dan dapat digunakan untuk menghasilkan gambar baru atau mengedit gambar yang sudah ada dengan teknik inpainting, super-resolusi, dan pewarnaan. Contohnya mencakup [model GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [model Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), dan model Imagen.

![Pembuatan gambar](../../../translated_images/id/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Model pembuatan teks dan kode adalah model yang menghasilkan teks atau kode. Model-model ini sering digunakan untuk peringkasan teks, penerjemahan, dan menjawab pertanyaan. Model pembuatan teks sering dilatih dengan kumpulan data teks berukuran besar, seperti [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), dan dapat digunakan untuk menghasilkan teks baru atau menjawab pertanyaan. Model pembuatan kode, seperti [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), sering dilatih dengan kumpulan data kode berukuran besar, seperti GitHub, dan dapat digunakan untuk menghasilkan kode baru atau memperbaiki bug dalam kode yang sudah ada.

![Pembuatan teks dan kode](../../../translated_images/id/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder versus Decoder-only

Untuk membahas berbagai jenis arsitektur LLM, mari gunakan sebuah analogi.

Bayangkan manajer Anda memberi tugas untuk menulis kuis bagi para siswa. Anda memiliki dua kolega; satu bertugas membuat konten dan yang lainnya bertugas meninjaunya.

Pembuat konten ibarat model decoder-only: mereka dapat melihat topik, melihat apa yang sudah Anda tulis, lalu melanjutkan pembuatan konten berdasarkan konteks tersebut. Mereka sangat baik dalam menulis konten yang menarik dan informatif, tetapi tidak selalu menjadi pilihan terbaik ketika tugasnya hanya mengklasifikasikan, mengambil, atau mengodekan informasi. Contoh keluarga model decoder-only mencakup model GPT dan Llama.

Peninjau ibarat model encoder-only; mereka melihat materi kursus yang ditulis dan jawabannya, memperhatikan hubungan di antara keduanya dan memahami konteks, tetapi tidak pandai menghasilkan konten. Contoh model encoder-only adalah BERT.

Bayangkan jika kita juga memiliki seseorang yang dapat membuat sekaligus meninjau kuis; inilah model Encoder-Decoder. Contohnya adalah BART dan T5.

### Layanan versus Model

Sekarang, mari kita bahas perbedaan antara layanan dan model. Layanan adalah produk yang ditawarkan oleh Penyedia Layanan Cloud, dan sering kali merupakan gabungan model, data, dan komponen lainnya. Model adalah komponen inti dari suatu layanan, dan sering kali berupa foundation model, seperti LLM.

Layanan sering dioptimalkan untuk penggunaan produksi dan sering kali lebih mudah digunakan daripada model melalui antarmuka pengguna grafis. Namun, layanan tidak selalu tersedia secara gratis, dan mungkin memerlukan langganan atau pembayaran untuk digunakan sebagai imbalan atas pemanfaatan peralatan dan sumber daya pemilik layanan, pengoptimalan pengeluaran, dan kemudahan penskalaan. Contoh layanan adalah [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), yang menawarkan paket tarif bayar sesuai penggunaan, artinya pengguna dikenai biaya secara proporsional dengan jumlah penggunaan layanan. Azure OpenAI Service juga menawarkan keamanan tingkat perusahaan dan kerangka kerja AI yang bertanggung jawab sebagai pelengkap kemampuan model.

Model adalah artefak jaringan neural: parameter, bobot, arsitektur, tokenizer, dan konfigurasi pendukung. Menjalankan model secara lokal atau di lingkungan privat memerlukan perangkat keras yang sesuai, infrastruktur penyajian, pemantauan, serta lisensi sumber terbuka/bobot terbuka yang kompatibel atau lisensi komersial. Model dengan bobot terbuka seperti Llama 4 atau model Mistral dapat dihosting sendiri, tetapi tetap membutuhkan daya komputasi dan keahlian operasional.

## Cara menguji dan mengiterasi berbagai model untuk memahami kinerja di Azure

Setelah tim kita menjelajahi lanskap LLM saat ini dan mengidentifikasi beberapa kandidat yang sesuai untuk skenario mereka, langkah berikutnya adalah mengujinya dengan data dan beban kerja mereka. Ini adalah proses berulang yang dilakukan melalui eksperimen dan pengukuran.
Sebagian besar model yang disebutkan di paragraf sebelumnya (model OpenAI, model dengan bobot terbuka seperti Llama 4 dan Mistral, serta model Hugging Face) tersedia di [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), sebelumnya Azure AI Studio/Azure AI Foundry, adalah platform Azure terpadu untuk membangun aplikasi dan agen AI. Platform ini membantu pengembang mengelola siklus hidup mulai dari eksperimen dan evaluasi hingga penerapan, pemantauan, dan tata kelola. Katalog model di Microsoft Foundry memungkinkan pengguna untuk:

- Menemukan foundation model yang diminati di katalog, termasuk model yang dijual oleh Azure dan model dari mitra serta penyedia komunitas. Pengguna dapat memfilter berdasarkan tugas, penyedia, lisensi, opsi penerapan, atau nama.

![Katalog model](../../../translated_images/id/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Meninjau kartu model, termasuk uraian terperinci tentang tujuan penggunaan dan data pelatihan, contoh kode, serta hasil evaluasi di pustaka evaluasi internal.

![Kartu model](../../../translated_images/id/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Membandingkan tolok ukur antar model dan kumpulan data yang tersedia di industri untuk menilai model mana yang memenuhi skenario bisnis, melalui panel [Tolok Ukur Model](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Tolok ukur model](../../../translated_images/id/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Melakukan fine-tuning pada model yang didukung dengan data pelatihan khusus untuk meningkatkan kinerja model dalam beban kerja tertentu, dengan memanfaatkan kemampuan eksperimen dan pelacakan Microsoft Foundry.

![Fine-tuning model](../../../translated_images/id/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Menerapkan model pralatih asli atau versi yang telah di-fine-tune ke titik akhir inferensi waktu nyata jarak jauh, menggunakan opsi komputasi terkelola atau penerapan tanpa server, agar dapat digunakan oleh aplikasi.

![Penerapan model](../../../translated_images/id/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Tidak semua model dalam katalog saat ini tersedia untuk fine-tuning dan/atau deployment bayar sesuai penggunaan. Periksa kartu model untuk mengetahui kemampuan dan batasan model.

## Meningkatkan hasil LLM

Bersama tim startup kami, kami telah menjelajahi berbagai jenis LLM dan platform cloud (Microsoft Foundry) yang memungkinkan kami membandingkan berbagai model, mengevaluasinya dengan data pengujian, meningkatkan performa, dan men-deploy-nya pada endpoint inferensi.

Namun, kapan sebaiknya mereka mempertimbangkan fine-tuning model daripada menggunakan model yang telah dilatih sebelumnya? Apakah ada pendekatan lain untuk meningkatkan performa model pada beban kerja tertentu?

Ada beberapa pendekatan yang dapat digunakan bisnis untuk mendapatkan hasil yang dibutuhkan dari LLM. Anda dapat memilih berbagai jenis model dengan tingkat pelatihan yang berbeda-beda saat men-deploy LLM ke produksi, dengan tingkat kompleksitas, biaya, dan kualitas yang berbeda. Berikut beberapa pendekatan yang dapat digunakan:

- **Rekayasa prompt dengan konteks**. Idenya adalah memberikan konteks yang memadai saat membuat prompt untuk memastikan Anda mendapatkan respons yang dibutuhkan.

- **Retrieval Augmented Generation, RAG**. Data Anda mungkin berada di basis data atau endpoint web, misalnya. Untuk memastikan data ini, atau sebagian darinya, disertakan saat membuat prompt, Anda dapat mengambil data yang relevan dan menjadikannya bagian dari prompt pengguna.

- **Model yang disetel dengan fine-tuning**. Di sini, Anda melatih model lebih lanjut dengan data Anda sendiri sehingga model menjadi lebih tepat dan tanggap terhadap kebutuhan Anda, tetapi proses ini mungkin mahal.

![LLMs deployment](../../../translated_images/id/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Sumber gambar: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Rekayasa Prompt dengan Konteks

LLM yang telah dilatih sebelumnya bekerja sangat baik untuk tugas bahasa alami umum, bahkan jika hanya diberi prompt singkat, seperti kalimat untuk dilengkapi atau sebuah pertanyaan — inilah yang disebut pembelajaran “zero-shot”.

Namun, semakin jelas pengguna merumuskan pertanyaannya, dengan permintaan dan contoh yang terperinci — yaitu Konteks — semakin akurat jawaban yang diberikan dan semakin sesuai dengan harapan pengguna. Dalam kasus ini, kita menyebutnya pembelajaran “one-shot” jika prompt hanya menyertakan satu contoh dan “few-shot learning” jika menyertakan beberapa contoh.
Rekayasa prompt dengan konteks adalah pendekatan paling hemat biaya untuk memulai.

### Retrieval Augmented Generation (RAG)

LLM memiliki keterbatasan karena hanya dapat menggunakan data yang digunakan selama pelatihannya untuk menghasilkan jawaban. Artinya, model tidak mengetahui fakta yang terjadi setelah proses pelatihannya dan tidak dapat mengakses informasi nonpublik (seperti data perusahaan).
Hal ini dapat diatasi melalui RAG, sebuah teknik yang menambahkan data eksternal ke prompt dalam bentuk potongan dokumen, dengan mempertimbangkan batas panjang prompt. Ini didukung oleh alat basis data vektor (seperti [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) yang mengambil potongan berguna dari berbagai sumber data yang telah ditentukan sebelumnya dan menambahkannya ke Konteks prompt.

Teknik ini sangat berguna ketika bisnis tidak memiliki cukup data, waktu, atau sumber daya untuk melakukan fine-tuning pada LLM, tetapi tetap ingin meningkatkan performa pada beban kerja tertentu dan mengurangi risiko jawaban yang berhalusinasi, kedaluwarsa, atau tidak didukung.

### Model yang disetel dengan fine-tuning

Fine-tuning adalah proses yang memanfaatkan transfer learning untuk ‘mengadaptasi’ model ke tugas lanjutan atau menyelesaikan masalah tertentu. Berbeda dengan pembelajaran few-shot dan RAG, proses ini menghasilkan model baru dengan bobot dan bias yang diperbarui. Proses ini membutuhkan sekumpulan contoh pelatihan yang terdiri dari satu masukan (prompt) dan keluaran terkaitnya (completion).
Pendekatan ini lebih disarankan jika:

- **Menggunakan model yang lebih kecil dan khusus untuk tugas tertentu**. Bisnis ingin melakukan fine-tuning pada model yang lebih kecil untuk tugas yang spesifik, alih-alih berulang kali membuat prompt untuk model frontier yang lebih besar, sehingga menghasilkan solusi yang lebih hemat biaya dan lebih cepat.

- **Mempertimbangkan latensi**. Latensi penting untuk kasus penggunaan tertentu, sehingga prompt yang sangat panjang tidak dapat digunakan, atau jumlah contoh yang perlu dipelajari model tidak sesuai dengan batas panjang prompt.

- **Mengadaptasi perilaku yang stabil**. Bisnis memiliki banyak contoh berkualitas tinggi dan ingin model secara konsisten mengikuti pola tugas, format keluaran, nada, atau gaya khusus domain. Jika masalah utamanya adalah fakta terbaru atau pengetahuan privat yang sering berubah, gunakan RAG, bukan hanya mengandalkan fine-tuning.

### Model terlatih

Melatih LLM dari awal tanpa diragukan lagi merupakan pendekatan yang paling sulit dan kompleks, serta membutuhkan data dalam jumlah besar, sumber daya yang terampil, dan daya komputasi yang memadai. Opsi ini sebaiknya dipertimbangkan hanya jika bisnis memiliki kasus penggunaan khusus domain dan sejumlah besar data yang berfokus pada domain tersebut.

## Uji pemahaman

Pendekatan apa yang dapat digunakan untuk meningkatkan hasil completion LLM?

1. Rekayasa prompt dengan konteks
1. RAG
1. Model yang disetel dengan fine-tuning

A: Ketiganya dapat membantu. Mulailah dengan rekayasa prompt dan konteks untuk mendapatkan peningkatan dengan cepat, lalu gunakan RAG jika model membutuhkan fakta terkini atau data bisnis privat. Pilih fine-tuning jika Anda memiliki cukup banyak contoh berkualitas tinggi dan ingin model secara konsisten mengikuti pola tugas, format, nada, atau domain.

## 🚀 Tantangan

Pelajari lebih lanjut cara [menggunakan RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) untuk bisnis Anda.

## Kerja Bagus, Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, kunjungi [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kami untuk terus meningkatkan pengetahuan AI Generatif Anda!

Buka Pelajaran 3 untuk mempelajari cara [membangun dengan AI Generatif secara Bertanggung Jawab](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->