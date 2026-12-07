# Meneroka dan membandingkan LLM yang berbeza

[![Meneroka dan membandingkan LLM yang berbeza](../../../translated_images/ms/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klik imej di atas untuk melihat video pelajaran ini_

Dalam pelajaran sebelumnya, kita telah melihat bagaimana AI Generatif mengubah landskap teknologi, cara Model Bahasa Besar (LLM) berfungsi dan cara perniagaan - seperti syarikat pemula kita - boleh menggunakannya untuk kes penggunaan mereka dan berkembang! Dalam bab ini, kita akan membandingkan dan membezakan pelbagai jenis model bahasa besar (LLM) untuk memahami kelebihan dan kekurangannya.

Langkah seterusnya dalam perjalanan syarikat pemula kita ialah meneroka landskap LLM semasa dan memahami model yang sesuai untuk kes penggunaan kita.

## Pengenalan

Pelajaran ini akan merangkumi:

- Pelbagai jenis LLM dalam landskap semasa.
- Menguji, mengulang dan membandingkan model yang berbeza untuk kes penggunaan anda di Azure.
- Cara menggunakan LLM.

## Matlamat Pembelajaran

Selepas menyelesaikan pelajaran ini, anda akan dapat:

- Memilih model yang sesuai untuk kes penggunaan anda.
- Memahami cara menguji, mengulang dan meningkatkan prestasi model anda.
- Mengetahui cara perniagaan menggunakan model.

## Memahami pelbagai jenis LLM

LLM boleh dikategorikan dalam pelbagai cara berdasarkan seni bina, data latihan dan kes penggunaannya. Memahami perbezaan ini akan membantu syarikat pemula kita memilih model yang sesuai untuk senario tersebut, serta memahami cara menguji, mengulang dan meningkatkan prestasi.

Terdapat pelbagai jenis model LLM. Pilihan model bergantung pada tujuan penggunaannya, data anda, jumlah yang sanggup anda bayar dan banyak lagi.

Bergantung pada sama ada anda ingin menggunakan model untuk teks, audio, video, penjanaan imej dan sebagainya, anda mungkin memilih jenis model yang berbeza.

- **Pengecaman audio dan pertuturan**. Model gaya Whisper masih merupakan model pengecaman pertuturan tujuan umum yang berguna, tetapi pilihan untuk penggunaan pengeluaran kini turut merangkumi model pertuturan-ke-teks yang lebih baharu seperti `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` dan varian diarization. Nilai liputan bahasa, diarization, sokongan masa nyata, kependaman dan kos untuk senario anda. Ketahui lebih lanjut dalam [dokumentasi pertuturan-ke-teks OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Penjanaan imej**. DALL-E dan Midjourney ialah pilihan penjanaan imej yang terkenal, tetapi API imej OpenAI semasa berpusat pada model GPT Image seperti `gpt-image-2`, manakala Stable Diffusion, Imagen, Flux dan keluarga model lain juga merupakan pilihan yang lazim. Bandingkan pematuhan kepada arahan, sokongan penyuntingan, kawalan gaya, keperluan keselamatan dan pelesenan. Ketahui lebih lanjut dalam [panduan penjanaan imej OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) dan Bab 9 kurikulum ini.

- **Penjanaan teks**. Model teks kini merangkumi model termaju, model penaakulan, model lebih kecil dengan kependaman rendah dan model dengan pemberat terbuka. Contoh semasa termasuk model OpenAI GPT-5.x, model Anthropic Claude 4.x, model Google Gemini 3.x, model Meta Llama 4 dan model Mistral. Jangan memilih berdasarkan tarikh keluaran atau harga sahaja; bandingkan kualiti tugasan, kependaman, tetingkap konteks, penggunaan alat, tingkah laku keselamatan, ketersediaan serantau dan jumlah kos. [Katalog model Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) ialah tempat yang sesuai untuk membandingkan model yang tersedia di Azure.

- **Multimodaliti**. Banyak model semasa boleh memproses lebih daripada teks. Sesetengahnya menerima input imej, audio atau video; sesetengahnya boleh memanggil alat; dan model khusus boleh menjana imej, audio atau video. Contohnya, model OpenAI semasa menyokong input teks dan imej, model Gemini boleh menyokong input teks, kod, imej, audio dan video bergantung pada variannya, manakala Llama 4 Scout dan Maverick ialah model multimodal asli dengan pemberat terbuka. Sentiasa semak kad model bagi setiap model untuk mengetahui modaliti input dan output yang disokong sebelum membina aliran kerja berasaskan model tersebut.

Memilih model bermakna anda mendapat keupayaan asas, tetapi keupayaan ini mungkin tidak mencukupi. Selalunya, anda mempunyai data khusus syarikat yang perlu dimaklumkan kepada LLM. Terdapat beberapa pendekatan yang boleh dipilih; kita akan membincangkannya dengan lebih lanjut dalam bahagian yang akan datang.

### Model Asas berbanding LLM

Istilah Model Asas telah [diperkenalkan oleh penyelidik Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) dan ditakrifkan sebagai model AI yang memenuhi kriteria tertentu, seperti:

- **Model ini dilatih menggunakan pembelajaran tanpa penyeliaan atau pembelajaran swa-penyeliaan**, bermakna model ini dilatih menggunakan data multimodal tanpa label dan tidak memerlukan anotasi atau pelabelan data oleh manusia dalam proses latihan.
- **Model ini sangat besar**, berdasarkan rangkaian neural yang sangat mendalam dan dilatih menggunakan berbilion-bilion parameter.
- **Model ini biasanya bertujuan untuk menjadi ‘asas’ bagi model lain**, bermakna model ini boleh digunakan sebagai titik permulaan untuk membina model lain di atasnya, yang boleh dilakukan dengan penalaan halus.

![Model Asas berbanding LLM](../../../translated_images/ms/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Sumber imej: [Panduan Penting tentang Model Asas dan Model Bahasa Besar | oleh Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Untuk menjelaskan perbezaan ini dengan lebih lanjut, mari kita ambil ChatGPT sebagai contoh sejarah. Versi awal ChatGPT menggunakan GPT-3.5 sebagai model asas. OpenAI kemudian menggunakan data khusus perbualan dan teknik penjajaran untuk mencipta versi yang ditala supaya berprestasi lebih baik dalam senario perbualan, seperti chatbot. Perkhidmatan AI moden sering menghalakan permintaan antara beberapa varian model, jadi nama perkhidmatan dan nama model asas tidak semestinya sama.

![Model Asas](../../../translated_images/ms/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Sumber imej: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Model dengan Pemberat Terbuka/Sumber Terbuka berbanding Model Proprietari

Satu lagi cara untuk mengkategorikan LLM ialah berdasarkan sama ada model tersebut mempunyai pemberat terbuka, bersumber terbuka atau proprietari.

Model sumber terbuka dan model dengan pemberat terbuka menyediakan artifak model untuk diperiksa, dimuat turun atau disesuaikan, tetapi lesen model ini berbeza. Sesetengahnya ialah sumber terbuka sepenuhnya, manakala yang lain mempunyai pemberat terbuka dengan sekatan penggunaan. Model ini boleh berguna apabila perniagaan memerlukan lebih kawalan ke atas penggunaan, lokasi data, kos atau penyesuaian. Walau bagaimanapun, pasukan masih perlu menyemak terma lesen, kos penyediaan, penyelenggaraan, kemas kini keselamatan dan kualiti penilaian sebelum menggunakannya dalam pengeluaran. Contohnya termasuk [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), beberapa [model Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) dan banyak model yang dihoskan di [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Model proprietari dimiliki dan dihoskan oleh penyedia. Model ini selalunya dioptimumkan untuk penggunaan pengeluaran terurus dan boleh menawarkan sokongan, sistem keselamatan, penyepaduan alat dan skala yang mantap. Walau bagaimanapun, pelanggan biasanya tidak dapat memeriksa atau mengubah suai pemberat model, dan perlu menyemak terma penyedia berkaitan privasi, pengekalan data, pematuhan dan penggunaan yang dibenarkan. Contohnya termasuk [model OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) dan [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Pembenaman berbanding Penjanaan imej berbanding Penjanaan teks dan kod

LLM juga boleh dikategorikan berdasarkan output yang dijana.

Pembenaman ialah satu set model yang boleh menukar teks kepada bentuk berangka, yang dipanggil pembenaman, iaitu perwakilan berangka bagi teks input. Pembenaman memudahkan mesin memahami hubungan antara perkataan atau ayat dan boleh digunakan sebagai input oleh model lain, seperti model pengelasan atau model pengelompokan yang berprestasi lebih baik pada data berangka. Model pembenaman sering digunakan untuk pembelajaran pemindahan, iaitu model dibina untuk tugasan pengganti yang mempunyai banyak data, kemudian pemberat model (pembenaman) digunakan semula untuk tugasan hiliran yang lain. Contoh kategori ini ialah [pembenaman OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Pembenaman](../../../translated_images/ms/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Model penjanaan imej ialah model yang menjana imej. Model ini sering digunakan untuk penyuntingan imej, sintesis imej dan penterjemahan imej. Model penjanaan imej selalunya dilatih menggunakan set data imej yang besar, seperti [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), dan boleh digunakan untuk menjana imej baharu atau menyunting imej sedia ada menggunakan teknik inpainting, super-resolusi dan pewarnaan. Contohnya termasuk [model GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [model Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) dan model Imagen.

![Penjanaan imej](../../../translated_images/ms/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Model penjanaan teks dan kod ialah model yang menjana teks atau kod. Model ini sering digunakan untuk peringkasan teks, penterjemahan dan menjawab soalan. Model penjanaan teks selalunya dilatih menggunakan set data teks yang besar, seperti [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), dan boleh digunakan untuk menjana teks baharu atau menjawab soalan. Model penjanaan kod, seperti [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), selalunya dilatih menggunakan set data kod yang besar, seperti GitHub, dan boleh digunakan untuk menjana kod baharu atau membetulkan pepijat dalam kod sedia ada.

![Penjanaan teks dan kod](../../../translated_images/ms/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Pengekod-Penyahkod berbanding Penyahkod Sahaja

Untuk membincangkan pelbagai jenis seni bina LLM, mari gunakan analogi.

Bayangkan pengurus anda memberikan tugasan untuk menulis kuiz bagi para pelajar. Anda mempunyai dua orang rakan sekerja; seorang bertanggungjawab mencipta kandungan dan seorang lagi menyemaknya.

Pencipta kandungan ibarat model penyahkod sahaja: mereka boleh melihat topik, melihat perkara yang telah anda tulis dan kemudian terus menjana kandungan berdasarkan konteks tersebut. Mereka sangat mahir menulis kandungan yang menarik dan bermaklumat, tetapi bukan pilihan terbaik apabila tugasnya hanya untuk mengelaskan, mendapatkan semula atau mengekod maklumat. Contoh keluarga model penyahkod sahaja termasuk model GPT dan Llama.

Penyemak ibarat model pengekod sahaja; mereka melihat bahan kursus yang ditulis dan jawapannya, mengenal pasti hubungan antara kedua-duanya dan memahami konteks, tetapi tidak mahir menjana kandungan. Contoh model pengekod sahaja ialah BERT.

Bayangkan kita juga mempunyai seseorang yang boleh mencipta dan menyemak kuiz; ini ialah model pengekod-penyahkod. Beberapa contohnya ialah BART dan T5.

### Perkhidmatan berbanding Model

Sekarang, mari bincangkan perbezaan antara perkhidmatan dan model. Perkhidmatan ialah produk yang ditawarkan oleh Penyedia Perkhidmatan Awan, dan selalunya merupakan gabungan model, data dan komponen lain. Model ialah komponen teras sesuatu perkhidmatan, dan selalunya merupakan model asas, seperti LLM.

Perkhidmatan selalunya dioptimumkan untuk penggunaan pengeluaran dan lebih mudah digunakan berbanding model, melalui antara muka pengguna grafik. Walau bagaimanapun, perkhidmatan tidak semestinya tersedia secara percuma dan mungkin memerlukan langganan atau bayaran untuk digunakan, sebagai balasan bagi penggunaan peralatan dan sumber pemilik perkhidmatan, pengoptimuman perbelanjaan dan penskalaan yang mudah. Contoh perkhidmatan ialah [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), yang menawarkan pelan kadar bayar mengikut penggunaan, bermakna pengguna dikenakan bayaran berkadar dengan jumlah penggunaan perkhidmatan. Azure OpenAI Service juga menawarkan keselamatan gred perusahaan dan rangka kerja AI yang bertanggungjawab di samping keupayaan model.

Model ialah artifak rangkaian neural: parameter, pemberat, seni bina, tokeniser dan konfigurasi sokongan. Menjalankan model secara setempat atau dalam persekitaran persendirian memerlukan perkakasan yang sesuai, infrastruktur penyediaan, pemantauan serta lesen sumber terbuka/pemberat terbuka yang serasi atau lesen komersial. Model dengan pemberat terbuka seperti Llama 4 atau model Mistral boleh dihoskan sendiri, tetapi masih memerlukan kuasa pengkomputeran dan kepakaran operasi.

## Cara menguji dan mengulang dengan model yang berbeza untuk memahami prestasi di Azure

Setelah pasukan kita meneroka landskap LLM semasa dan mengenal pasti beberapa calon yang sesuai untuk senario mereka, langkah seterusnya ialah mengujinya dengan data dan beban kerja mereka. Ini ialah proses berulang yang dilakukan melalui eksperimen dan pengukuran.
Kebanyakan model yang disebut dalam perenggan sebelumnya (model OpenAI, model dengan pemberat terbuka seperti Llama 4 dan Mistral serta model Hugging Face) tersedia dalam [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), dahulunya Azure AI Studio/Azure AI Foundry, ialah platform Azure bersepadu untuk membina aplikasi dan ejen AI. Platform ini membantu pembangun mengurus kitaran hayat daripada eksperimen dan penilaian hingga penggunaan, pemantauan dan tadbir urus. Katalog model dalam Microsoft Foundry membolehkan pengguna:

- Mencari model asas yang diminati dalam katalog, termasuk model yang dijual oleh Azure dan model daripada rakan kongsi serta penyedia komuniti. Pengguna boleh menapis mengikut tugasan, penyedia, lesen, pilihan penggunaan atau nama.

![Katalog model](../../../translated_images/ms/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Menyemak kad model, termasuk penerangan terperinci tentang kegunaan yang dimaksudkan dan data latihan, sampel kod serta hasil penilaian dalam pustaka penilaian dalaman.

![Kad model](../../../translated_images/ms/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Membandingkan penanda aras merentas model dan set data yang tersedia dalam industri untuk menilai model yang memenuhi senario perniagaan, melalui anak tetingkap [Penanda Aras Model](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Penanda aras model](../../../translated_images/ms/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Melakukan penalaan halus terhadap model yang disokong menggunakan data latihan tersuai untuk meningkatkan prestasi model dalam beban kerja tertentu, dengan memanfaatkan keupayaan eksperimen dan penjejakan Microsoft Foundry.

![Penalaan halus model](../../../translated_images/ms/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Menggunakan model pralatihan asal atau versi yang telah ditala halus ke titik akhir inferens masa nyata jauh, dengan menggunakan pilihan pengiraan terurus atau penggunaan tanpa pelayan, supaya aplikasi boleh menggunakannya.

![Penggunaan model](../../../translated_images/ms/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Tidak semua model dalam katalog tersedia pada masa ini untuk penalaan halus dan/atau penggunaan bayar mengikut penggunaan. Semak kad model untuk mendapatkan butiran tentang keupayaan dan batasan model.

## Meningkatkan hasil LLM

Kami telah meneroka bersama pasukan syarikat pemula kami pelbagai jenis LLM dan platform awan (Microsoft Foundry) yang membolehkan kami membandingkan model yang berbeza, menilainya menggunakan data ujian, meningkatkan prestasi dan menggunakannya pada titik akhir inferens.

Namun, bilakah mereka patut mempertimbangkan untuk melakukan penalaan halus pada model berbanding menggunakan model yang telah dilatih terlebih dahulu? Adakah pendekatan lain untuk meningkatkan prestasi model bagi beban kerja tertentu?

Terdapat beberapa pendekatan yang boleh digunakan oleh perniagaan untuk mendapatkan hasil yang diperlukan daripada LLM. Anda boleh memilih pelbagai jenis model dengan tahap latihan yang berbeza apabila menggunakan LLM dalam pengeluaran, dengan tahap kerumitan, kos dan kualiti yang berbeza. Berikut ialah beberapa pendekatan:

- **Kejuruteraan gesaan dengan konteks**. Ideanya adalah untuk memberikan konteks yang mencukupi dalam gesaan anda bagi memastikan anda memperoleh respons yang diperlukan.

- **Penjanaan Terkembang Pengambilan, RAG**. Contohnya, data anda mungkin terdapat dalam pangkalan data atau titik akhir web. Untuk memastikan data ini, atau sebahagian daripadanya, disertakan semasa gesaan diberikan, anda boleh mendapatkan data yang berkaitan dan menjadikannya sebahagian daripada gesaan pengguna.

- **Model yang ditala halus**. Di sini, anda melatih model dengan lebih lanjut menggunakan data anda sendiri, yang menjadikan model lebih tepat dan responsif terhadap keperluan anda, tetapi mungkin memerlukan kos yang tinggi.

![Penggunaan LLM](../../../translated_images/ms/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Sumber imej: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Kejuruteraan Gesaan dengan Konteks

LLM yang telah dilatih terlebih dahulu berfungsi dengan sangat baik untuk tugasan bahasa semula jadi umum, malah dengan hanya memberikannya gesaan ringkas, seperti ayat untuk dilengkapkan atau soalan – pembelajaran yang dipanggil “zero-shot”.

Walau bagaimanapun, lebih banyak pengguna dapat membingkaikan pertanyaan mereka dengan permintaan terperinci dan contoh – iaitu Konteks – maka jawapan akan lebih tepat dan hampir dengan jangkaan pengguna. Dalam keadaan ini, kita menyebut pembelajaran “one-shot” jika gesaan hanya mengandungi satu contoh dan “few-shot learning” jika gesaan mengandungi berbilang contoh.
Kejuruteraan gesaan dengan konteks ialah pendekatan paling menjimatkan kos untuk dimulakan.

### Penjanaan Terkembang Pengambilan (RAG)

LLM mempunyai batasan kerana ia hanya boleh menggunakan data yang digunakan semasa latihan untuk menjana jawapan. Ini bermakna model tidak mengetahui fakta yang berlaku selepas proses latihannya dan tidak dapat mengakses maklumat bukan awam (seperti data syarikat).
Hal ini boleh diatasi melalui RAG, iaitu teknik yang menambah data luaran dalam bentuk cebisan dokumen pada gesaan, dengan mengambil kira had panjang gesaan. Teknik ini disokong oleh alat pangkalan data vektor (seperti [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) yang mendapatkan cebisan berguna daripada pelbagai sumber data yang telah ditentukan dan menambahkannya pada Konteks gesaan.

Teknik ini sangat berguna apabila perniagaan tidak mempunyai data, masa atau sumber yang mencukupi untuk melakukan penalaan halus pada LLM, tetapi masih mahu meningkatkan prestasi bagi beban kerja tertentu dan mengurangkan risiko jawapan yang direka-reka, lapuk atau tidak disokong.

### Model yang ditala halus

Penalaan halus ialah proses yang memanfaatkan pembelajaran pemindahan untuk ‘menyesuaikan’ model dengan tugasan hiliran atau menyelesaikan masalah tertentu. Berbeza daripada pembelajaran few-shot dan RAG, proses ini menghasilkan model baharu dengan pemberat dan bias yang dikemas kini. Proses ini memerlukan set contoh latihan yang terdiri daripada satu input (gesaan) dan output yang berkaitan dengannya (pelengkapan).
Pendekatan ini lebih sesuai jika:

- **Menggunakan model yang lebih kecil dan khusus untuk tugasan**. Perniagaan mahu melakukan penalaan halus pada model yang lebih kecil untuk tugasan khusus dan bukannya berulang kali memberikan gesaan kepada model sempadan yang lebih besar, lalu menghasilkan penyelesaian yang lebih menjimatkan kos dan pantas.

- **Mengambil kira kependaman**. Kependaman penting bagi kes penggunaan tertentu, jadi penggunaan gesaan yang sangat panjang tidak dapat dilakukan, atau bilangan contoh yang perlu dipelajari oleh model tidak muat dalam had panjang gesaan.

- **Menyesuaikan tingkah laku yang stabil**. Perniagaan mempunyai banyak contoh berkualiti tinggi dan mahu model mengikuti corak tugasan, format output, nada atau gaya khusus domain secara konsisten. Jika masalah utamanya ialah fakta terkini atau pengetahuan persendirian yang kerap berubah, gunakan RAG dan bukannya bergantung pada penalaan halus sahaja.

### Model terlatih

Melatih LLM dari awal sememangnya pendekatan yang paling sukar dan paling rumit untuk dilaksanakan, serta memerlukan data yang sangat banyak, sumber tenaga mahir dan kuasa pengkomputeran yang sesuai. Pilihan ini hanya perlu dipertimbangkan apabila perniagaan mempunyai kes penggunaan khusus domain dan sejumlah besar data yang tertumpu pada domain tersebut.

## Uji pengetahuan

Apakah pendekatan yang baik untuk meningkatkan hasil pelengkapan LLM?

1. Kejuruteraan gesaan dengan konteks
1. RAG
1. Model yang ditala halus

J: Ketiga-tiganya boleh membantu. Mulakan dengan kejuruteraan gesaan dan konteks untuk penambahbaikan pantas, dan gunakan RAG apabila model memerlukan fakta terkini atau data perniagaan persendirian. Pilih penalaan halus apabila anda mempunyai contoh berkualiti tinggi yang mencukupi dan memerlukan model mengikuti tugasan, format, nada atau corak domain secara konsisten.

## 🚀 Cabaran

Ketahui lebih lanjut tentang cara anda boleh [menggunakan RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) untuk perniagaan anda.

## Syabas, Teruskan Pembelajaran Anda

Selepas menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kami untuk terus meningkatkan pengetahuan AI Generatif anda!

Pergi ke Pelajaran 3 untuk melihat cara [membina dengan AI Generatif secara bertanggungjawab](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->