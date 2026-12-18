# Menjelajahi dan membandingkan berbagai LLM

[![Menjelajahi dan membandingkan berbagai LLM](../../../translated_images/id/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klik gambar di atas untuk melihat video pelajaran ini_

Pada pelajaran sebelumnya, kita telah melihat bagaimana AI Generatif mengubah lanskap teknologi, bagaimana Model Bahasa Besar (LLM) bekerja dan bagaimana bisnis—seperti startup kita—dapat menerapkannya pada kasus penggunaan mereka dan berkembang! Dalam bab ini, kita akan membandingkan berbagai jenis model bahasa besar (LLM) untuk memahami kelebihan dan kekurangannya.

Langkah berikutnya dalam perjalanan startup kita adalah menjelajahi lanskap LLM saat ini dan memahami mana yang sesuai untuk kasus penggunaan kita.

## Pendahuluan

Pelajaran ini akan membahas:

- Berbagai jenis LLM di lanskap saat ini.
- Menguji, mengiterasi, dan membandingkan berbagai model untuk kasus penggunaan Anda di Azure.
- Cara menerapkan LLM.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Memilih model yang tepat untuk kasus penggunaan Anda.
- Memahami cara menguji, mengiterasi, dan meningkatkan kinerja model Anda.
- Mengetahui cara bisnis menerapkan model.

## Memahami berbagai jenis LLM

LLM dapat dikategorikan berdasarkan arsitektur, data pelatihan, dan kasus penggunaannya. Memahami perbedaan ini akan membantu startup kita memilih model yang tepat untuk skenario yang dihadapi, serta memahami cara menguji, mengiterasi, dan meningkatkan kinerjanya.

Ada banyak jenis model LLM yang berbeda. Pilihan model Anda bergantung pada tujuan penggunaannya, data Anda, kesediaan Anda untuk membayar, dan faktor lainnya.

Bergantung pada apakah Anda ingin menggunakan model untuk teks, audio, video, pembuatan gambar, dan sebagainya, Anda mungkin akan memilih jenis model yang berbeda.

- **Pengenalan audio dan ucapan**. Model bergaya Whisper masih berguna sebagai model pengenalan ucapan serbaguna, tetapi pilihan untuk produksi kini juga mencakup model ucapan-ke-teks yang lebih baru seperti `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, serta varian diarization. Evaluasi cakupan bahasa, diarization, dukungan waktu nyata, latensi, dan biaya sesuai skenario Anda. Pelajari lebih lanjut di [dokumentasi ucapan-ke-teks OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Pembuatan gambar**. DALL-E dan Midjourney adalah pilihan pembuatan gambar yang terkenal, tetapi API gambar OpenAI saat ini berpusat pada model GPT Image seperti `gpt-image-2`, sementara Stable Diffusion, Imagen, Flux, dan keluarga model lainnya juga merupakan pilihan umum. Bandingkan kepatuhan terhadap prompt, dukungan penyuntingan, kendali gaya, persyaratan keselamatan, dan lisensi. Pelajari lebih lanjut di [panduan pembuatan gambar OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) dan Bab 9 kurikulum ini.

- **Pembuatan teks**. Model teks kini mencakup model terdepan, model penalaran, model kecil berlatensi rendah, dan model berbobot terbuka. Contoh saat ini mencakup model OpenAI GPT-5.x, model Anthropic Claude 4.x, model Google Gemini 3.x, model Meta Llama 4, dan model Mistral. Jangan memilih hanya berdasarkan tanggal rilis atau harga; bandingkan kualitas untuk tugas, latensi, jendela konteks, penggunaan alat, perilaku keselamatan, ketersediaan regional, dan biaya total. Katalog [model Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) adalah tempat yang tepat untuk membandingkan model yang tersedia di Azure.

- **Multimodalitas**. Banyak model saat ini dapat memproses lebih dari sekadar teks. Beberapa menerima masukan gambar, audio, atau video; beberapa dapat memanggil alat; dan model khusus dapat menghasilkan gambar, audio, atau video. Misalnya, model OpenAI saat ini mendukung masukan teks dan gambar, model Gemini dapat mendukung masukan teks, kode, gambar, audio, dan video bergantung pada variannya, sementara Llama 4 Scout dan Maverick adalah model multimodal bawaan berbobot terbuka. Selalu periksa kartu model untuk mengetahui modalitas masukan dan keluaran yang didukung sebelum membangun alur kerja berdasarkan model tersebut.

Memilih model berarti Anda mendapatkan kapabilitas dasar tertentu, tetapi itu mungkin belum cukup. Sering kali, Anda memiliki data khusus perusahaan yang perlu disampaikan kepada LLM dengan cara tertentu. Ada beberapa pilihan pendekatan untuk melakukannya, yang akan dibahas lebih lanjut di bagian mendatang.

### Model Fondasi versus LLM

Istilah Model Fondasi [dicetuskan oleh peneliti Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) dan didefinisikan sebagai model AI yang memenuhi kriteria tertentu, seperti:

- **Dilatih menggunakan pembelajaran tanpa pengawasan atau pembelajaran dengan pengawasan mandiri**, artinya model dilatih menggunakan data multimodal tanpa label dan tidak memerlukan anotasi atau pelabelan data oleh manusia dalam proses pelatihannya.
- **Modelnya berukuran sangat besar**, berdasarkan jaringan saraf yang sangat dalam dan dilatih dengan miliaran parameter.
- **Biasanya ditujukan untuk menjadi ‘fondasi’ bagi model lain**, artinya model tersebut dapat digunakan sebagai titik awal untuk membangun model lain di atasnya, yang dapat dilakukan melalui penyempurnaan.

![Model Fondasi versus LLM](../../../translated_images/id/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Sumber gambar: [Panduan Penting tentang Model Fondasi dan Model Bahasa Besar | oleh Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Untuk memperjelas perbedaan ini, mari kita gunakan ChatGPT sebagai contoh historis. Versi awal ChatGPT menggunakan GPT-3.5 sebagai model fondasi. OpenAI kemudian menggunakan data khusus percakapan dan teknik penyelarasan untuk membuat versi yang disesuaikan agar berkinerja lebih baik dalam skenario percakapan, seperti chatbot. Layanan AI modern sering mengarahkan permintaan ke beberapa varian model, sehingga nama layanan dan nama model yang mendasarinya tidak selalu sama.

![Model Fondasi](../../../translated_images/id/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Sumber gambar: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Berbobot Terbuka/versus Model Sumber Terbuka dan Proprietari

Cara lain untuk mengategorikan LLM adalah berdasarkan apakah model tersebut berbobot terbuka, sumber terbuka, atau proprietari.

Model sumber terbuka dan berbobot terbuka menyediakan artefak model untuk diperiksa, diunduh, atau disesuaikan, tetapi lisensinya berbeda-beda. Ada yang sepenuhnya bersumber terbuka, sementara yang lain merupakan model berbobot terbuka dengan batasan penggunaan. Model-model ini dapat berguna ketika bisnis membutuhkan kendali lebih besar atas penerapan, lokasi data, biaya, atau penyesuaian. Namun, tim tetap perlu meninjau ketentuan lisensi, biaya penyajian, pemeliharaan, pembaruan keamanan, dan kualitas evaluasi sebelum menggunakannya dalam produksi. Contohnya meliputi [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), beberapa model [Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), dan banyak model yang dihoskan di [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Model proprietari dimiliki dan dihoskan oleh penyedia. Model-model ini sering dioptimalkan untuk penggunaan produksi terkelola dan dapat menawarkan dukungan yang kuat, sistem keselamatan, integrasi alat, dan skalabilitas. Namun, pelanggan biasanya tidak dapat memeriksa atau mengubah bobot model, dan perlu meninjau ketentuan penyedia terkait privasi, penyimpanan data, kepatuhan, dan penggunaan yang dapat diterima. Contohnya meliputi [model OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), dan [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding versus Pembuatan Gambar versus Pembuatan Teks dan Kode

LLM juga dapat dikategorikan berdasarkan keluaran yang dihasilkannya.

Embedding adalah sekumpulan model yang dapat mengubah teks menjadi bentuk numerik, yang disebut embedding, yaitu representasi numerik dari teks masukan. Embedding memudahkan mesin memahami hubungan antara kata atau kalimat dan dapat digunakan sebagai masukan oleh model lain, seperti model klasifikasi atau model pengelompokan yang berkinerja lebih baik pada data numerik. Model embedding sering digunakan untuk pembelajaran transfer, yaitu ketika model dibuat untuk tugas pengganti yang memiliki banyak data, lalu bobot model (embedding) digunakan kembali untuk tugas lanjutan lainnya. Contoh kategori ini adalah [embedding OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/id/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Model pembuatan gambar adalah model yang menghasilkan gambar. Model-model ini sering digunakan untuk penyuntingan gambar, sintesis gambar, dan penerjemahan gambar. Model pembuatan gambar sering dilatih menggunakan kumpulan data gambar yang besar, seperti [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), dan dapat digunakan untuk menghasilkan gambar baru atau menyunting gambar yang sudah ada dengan teknik inpainting, super-resolusi, dan pewarnaan. Contohnya meliputi [model GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [model Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), dan model Imagen.

![Pembuatan gambar](../../../translated_images/id/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Model pembuatan teks dan kode adalah model yang menghasilkan teks atau kode. Model-model ini sering digunakan untuk peringkasan teks, penerjemahan, dan menjawab pertanyaan. Model pembuatan teks sering dilatih menggunakan kumpulan data teks yang besar, seperti [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), dan dapat digunakan untuk menghasilkan teks baru atau menjawab pertanyaan. Model pembuatan kode, seperti [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), sering dilatih menggunakan kumpulan data kode yang besar, seperti GitHub, dan dapat digunakan untuk menghasilkan kode baru atau memperbaiki bug pada kode yang sudah ada.

![Pembuatan teks dan kode](../../../translated_images/id/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder versus Decoder-only

Untuk membahas berbagai jenis arsitektur LLM, mari gunakan sebuah analogi.

Bayangkan manajer Anda memberi tugas untuk menulis kuis bagi para siswa. Anda memiliki dua rekan kerja; satu bertugas membuat konten dan yang lain bertugas meninjaunya.

Pembuat konten ibarat model decoder-only: ia dapat melihat topik, melihat apa yang sudah Anda tulis, lalu melanjutkan pembuatan konten berdasarkan konteks tersebut. Model ini sangat baik dalam menulis konten yang menarik dan informatif, tetapi tidak selalu menjadi pilihan terbaik jika tugasnya hanya mengklasifikasikan, mengambil, atau mengodekan informasi. Contoh keluarga model decoder-only meliputi model GPT dan Llama.

Peninjau ibarat model encoder-only; mereka melihat materi pelajaran yang ditulis dan jawabannya, memperhatikan hubungan di antara keduanya, serta memahami konteks, tetapi tidak pandai menghasilkan konten. Contoh model encoder-only adalah BERT.

Bayangkan jika kita juga dapat memiliki seseorang yang bisa membuat dan meninjau kuis; inilah model Encoder-Decoder. Contohnya adalah BART dan T5.

### Layanan versus Model

Sekarang, mari kita bahas perbedaan antara layanan dan model. Layanan adalah produk yang ditawarkan oleh Penyedia Layanan Cloud, dan sering kali merupakan gabungan model, data, serta komponen lainnya. Model adalah komponen inti dari suatu layanan dan sering kali berupa model fondasi, seperti LLM.

Layanan sering dioptimalkan untuk penggunaan produksi dan umumnya lebih mudah digunakan daripada model melalui antarmuka pengguna grafis. Namun, layanan tidak selalu tersedia secara gratis dan mungkin memerlukan langganan atau pembayaran untuk digunakan, sebagai imbalan atas pemanfaatan peralatan dan sumber daya pemilik layanan, pengoptimalan pengeluaran, dan kemudahan penskalaan. Contoh layanan adalah [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), yang menawarkan paket tarif bayar sesuai penggunaan, artinya pengguna dikenai biaya secara proporsional dengan tingkat penggunaan layanan. Azure OpenAI Service juga menawarkan keamanan tingkat perusahaan dan kerangka kerja AI yang bertanggung jawab di atas kapabilitas model.

Model adalah artefak jaringan saraf: parameter, bobot, arsitektur, tokenizer, dan konfigurasi pendukung. Menjalankan model secara lokal atau di lingkungan privat memerlukan perangkat keras yang sesuai, infrastruktur penyajian, pemantauan, serta lisensi yang kompatibel untuk sumber terbuka/berbobot terbuka atau lisensi komersial. Model berbobot terbuka seperti Llama 4 atau model Mistral dapat dihoskan sendiri, tetapi tetap membutuhkan daya komputasi dan keahlian operasional.

## Cara menguji dan mengiterasi berbagai model untuk memahami kinerjanya di Azure

Setelah tim kita menjelajahi lanskap LLM saat ini dan mengidentifikasi beberapa kandidat yang cocok untuk skenario mereka, langkah berikutnya adalah mengujinya dengan data dan beban kerja mereka. Ini merupakan proses iteratif yang dilakukan melalui eksperimen dan pengukuran.
Sebagian besar model yang disebutkan di paragraf sebelumnya (model OpenAI, model berbobot terbuka seperti Llama 4 dan Mistral, serta model Hugging Face) tersedia di [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), sebelumnya Azure AI Studio/Azure AI Foundry adalah platform Azure terpadu untuk membangun aplikasi dan agen AI. Platform ini membantu pengembang mengelola siklus hidup, mulai dari eksperimen dan evaluasi hingga penerapan, pemantauan, dan tata kelola. Katalog model di Microsoft Foundry memungkinkan pengguna untuk:

- Menemukan model fondasi yang diinginkan di katalog, termasuk model yang dijual oleh Azure dan model dari mitra serta penyedia komunitas. Pengguna dapat memfilter berdasarkan tugas, penyedia, lisensi, opsi penerapan, atau nama.

![Katalog model](../../../translated_images/id/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Meninjau kartu model, termasuk deskripsi terperinci tentang tujuan penggunaan dan data pelatihan, contoh kode, serta hasil evaluasi di pustaka evaluasi internal.

![Kartu model](../../../translated_images/id/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Membandingkan tolok ukur berbagai model dan kumpulan data yang tersedia di industri untuk menilai model mana yang sesuai dengan skenario bisnis, melalui panel [Tolok Ukur Model](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Tolok ukur model](../../../translated_images/id/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Menyempurnakan model yang didukung menggunakan data pelatihan khusus untuk meningkatkan kinerja model dalam beban kerja tertentu, dengan memanfaatkan kapabilitas eksperimen dan pelacakan Microsoft Foundry.

![Penyempurnaan model](../../../translated_images/id/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Menerapkan model pralatih asli atau versi yang telah disempurnakan ke titik akhir inferensi waktu nyata jarak jauh, menggunakan opsi komputasi terkelola atau penerapan tanpa server agar aplikasi dapat menggunakannya.

![Penerapan model](../../../translated_images/id/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Tidak semua model dalam katalog saat ini tersedia untuk fine-tuning dan/atau deployment bayar sesuai pemakaian. Lihat kartu model untuk mengetahui detail kemampuan dan keterbatasan model.

## Meningkatkan hasil LLM

Bersama tim startup kami, kami telah menjajaki berbagai jenis LLM dan platform cloud (Microsoft Foundry) yang memungkinkan kami membandingkan berbagai model, mengevaluasinya dengan data pengujian, meningkatkan kinerja, dan melakukan deployment pada endpoint inferensi.

Namun, kapan sebaiknya mereka mempertimbangkan untuk melakukan fine-tuning pada model alih-alih menggunakan model yang telah dilatih sebelumnya? Adakah pendekatan lain untuk meningkatkan kinerja model pada beban kerja tertentu?

Ada beberapa pendekatan yang dapat digunakan bisnis untuk mendapatkan hasil yang dibutuhkan dari LLM. Saat menerapkan LLM ke produksi, Anda dapat memilih berbagai jenis model dengan tingkat pelatihan yang berbeda-beda, serta tingkat kompleksitas, biaya, dan kualitas yang beragam. Berikut beberapa pendekatan yang dapat digunakan:

- **Rekayasa prompt dengan konteks**. Idenya adalah memberikan konteks yang cukup saat membuat prompt agar Anda mendapatkan respons yang dibutuhkan.

- **Retrieval Augmented Generation, RAG**. Data Anda mungkin tersimpan di basis data atau endpoint web, misalnya. Untuk memastikan data ini, atau sebagian darinya, disertakan saat membuat prompt, Anda dapat mengambil data yang relevan dan menjadikannya bagian dari prompt pengguna.

- **Model yang disempurnakan**. Di sini, Anda melatih model lebih lanjut dengan data Anda sendiri sehingga model menjadi lebih tepat dan responsif terhadap kebutuhan Anda, tetapi proses ini bisa mahal.

![Deployment LLM](../../../translated_images/id/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Sumber gambar: [Empat Cara Perusahaan Menerapkan LLM | Blog Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Rekayasa Prompt dengan Konteks

LLM yang telah dilatih sebelumnya bekerja sangat baik untuk tugas bahasa alami umum, bahkan jika hanya diberi prompt singkat, seperti kalimat untuk dilengkapi atau pertanyaan—yang disebut pembelajaran “zero-shot”.

Namun, semakin terarah pertanyaan pengguna melalui permintaan terperinci dan contoh—yaitu konteks—semakin akurat jawaban yang diberikan dan semakin sesuai dengan harapan pengguna. Dalam hal ini, kita menyebutnya pembelajaran “one-shot” jika prompt hanya menyertakan satu contoh dan pembelajaran “few-shot” jika prompt menyertakan beberapa contoh.
Rekayasa prompt dengan konteks adalah pendekatan paling hemat biaya untuk memulai.

### Retrieval Augmented Generation (RAG)

LLM memiliki keterbatasan karena hanya dapat menggunakan data yang digunakan selama pelatihannya untuk menghasilkan jawaban. Artinya, LLM tidak mengetahui fakta yang terjadi setelah proses pelatihannya dan tidak dapat mengakses informasi nonpublik (seperti data perusahaan).
Hal ini dapat diatasi dengan RAG, teknik yang memperkaya prompt dengan data eksternal dalam bentuk potongan dokumen, dengan mempertimbangkan batas panjang prompt. Pendekatan ini didukung oleh alat basis data vektor (seperti [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) yang mengambil potongan berguna dari berbagai sumber data yang telah ditentukan sebelumnya dan menambahkannya ke konteks prompt.

Teknik ini sangat berguna ketika bisnis tidak memiliki cukup data, waktu, atau sumber daya untuk melakukan fine-tuning pada LLM, tetapi tetap ingin meningkatkan kinerja pada beban kerja tertentu dan mengurangi risiko jawaban yang berhalusinasi, kedaluwarsa, atau tidak didukung bukti.

### Model yang disempurnakan

Fine-tuning adalah proses yang memanfaatkan pembelajaran transfer untuk ‘mengadaptasi’ model ke tugas lanjutan atau menyelesaikan masalah tertentu. Berbeda dengan pembelajaran few-shot dan RAG, proses ini menghasilkan model baru dengan bobot dan bias yang diperbarui. Proses ini memerlukan sekumpulan contoh pelatihan yang terdiri atas satu masukan (prompt) dan keluaran terkaitnya (completion).
Pendekatan ini sebaiknya dipilih jika:

- **Menggunakan model yang lebih kecil dan khusus untuk tugas tertentu**. Bisnis ingin melakukan fine-tuning pada model yang lebih kecil untuk tugas khusus, alih-alih berulang kali memberikan prompt kepada model frontier yang lebih besar, sehingga menghasilkan solusi yang lebih hemat biaya dan lebih cepat.

- **Mempertimbangkan latensi**. Latensi penting untuk kasus penggunaan tertentu, sehingga prompt yang sangat panjang tidak dapat digunakan, atau jumlah contoh yang perlu dipelajari model tidak sesuai dengan batas panjang prompt.

- **Menyesuaikan perilaku yang stabil**. Bisnis memiliki banyak contoh berkualitas tinggi dan ingin model secara konsisten mengikuti pola tugas, format keluaran, nada, atau gaya khusus bidang tertentu. Jika masalah utamanya adalah fakta terbaru atau pengetahuan privat yang sering berubah, gunakan RAG alih-alih hanya mengandalkan fine-tuning.

### Model terlatih

Melatih LLM dari awal sudah pasti merupakan pendekatan yang paling sulit dan kompleks untuk diterapkan, serta memerlukan data dalam jumlah sangat besar, sumber daya ahli, dan daya komputasi yang memadai. Opsi ini sebaiknya dipertimbangkan hanya jika bisnis memiliki kasus penggunaan khusus bidang tertentu dan data khusus bidang tersebut dalam jumlah besar.

## Uji pemahaman

Pendekatan apa yang baik untuk meningkatkan hasil completion LLM?

1. Rekayasa prompt dengan konteks
1. RAG
1. Model yang disempurnakan

A: Ketiganya dapat membantu. Mulailah dengan rekayasa prompt dan konteks untuk mendapatkan peningkatan dengan cepat, lalu gunakan RAG ketika model membutuhkan fakta terkini atau data bisnis privat. Pilih fine-tuning jika Anda memiliki cukup banyak contoh berkualitas tinggi dan membutuhkan model untuk secara konsisten mengikuti tugas, format, nada, atau pola bidang tertentu.

## 🚀 Tantangan

Pelajari lebih lanjut tentang cara [menggunakan RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) untuk bisnis Anda.

## Kerja Bagus, Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Lanjutkan ke Pelajaran 3 untuk mempelajari cara [membangun dengan AI Generatif secara Bertanggung Jawab](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->