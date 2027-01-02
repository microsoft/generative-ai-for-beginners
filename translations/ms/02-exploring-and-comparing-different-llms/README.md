# Meneroka dan membandingkan pelbagai LLM

[![Meneroka dan membandingkan pelbagai LLM](../../../translated_images/ms/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Klik imej di atas untuk menonton video pelajaran ini_

Dalam pelajaran sebelum ini, kita telah melihat cara AI Generatif mengubah landskap teknologi, cara Model Bahasa Besar (LLM) berfungsi dan cara perniagaan — seperti syarikat pemula kita — boleh menggunakannya untuk kes penggunaan mereka dan berkembang! Dalam bab ini, kita akan membandingkan dan membezakan pelbagai jenis model bahasa besar (LLM) untuk memahami kelebihan dan kekurangannya.

Langkah seterusnya dalam perjalanan syarikat pemula kita ialah meneroka landskap LLM semasa dan memahami model yang sesuai untuk kes penggunaan kita.

## Pengenalan

Pelajaran ini merangkumi:

- Pelbagai jenis LLM dalam landskap semasa.
- Menguji, mengulang dan membandingkan model yang berbeza untuk kes penggunaan anda dalam Azure.
- Cara menggunakan LLM.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan dapat:

- Memilih model yang sesuai untuk kes penggunaan anda.
- Memahami cara menguji, mengulang dan meningkatkan prestasi model anda.
- Mengetahui cara perniagaan menggunakan model.

## Memahami pelbagai jenis LLM

LLM boleh dikategorikan dalam pelbagai cara berdasarkan seni bina, data latihan dan kes penggunaannya. Memahami perbezaan ini akan membantu syarikat pemula kita memilih model yang sesuai untuk senario tersebut, serta memahami cara menguji, mengulang dan meningkatkan prestasi.

Terdapat pelbagai jenis model LLM. Pilihan model anda bergantung pada tujuan penggunaannya, data anda, jumlah yang sanggup anda bayar dan faktor lain.

Bergantung pada sama ada anda ingin menggunakan model untuk teks, audio, video, penjanaan imej dan sebagainya, anda mungkin memilih jenis model yang berbeza.

- **Pengecaman audio dan pertuturan**. Model seakan Whisper masih merupakan model pengecaman pertuturan serba guna yang berguna, tetapi pilihan untuk penggunaan produksi kini turut merangkumi model pertuturan-ke-teks yang lebih baharu seperti `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, dan varian diarisasi. Nilai liputan bahasa, diarisasi, sokongan masa nyata, kependaman dan kos berdasarkan senario anda. Ketahui lebih lanjut dalam [dokumentasi pertuturan-ke-teks OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Penjanaan imej**. DALL-E dan Midjourney ialah pilihan penjanaan imej yang terkenal, tetapi API imej OpenAI semasa berpusat pada model GPT Image seperti `gpt-image-2`, manakala Stable Diffusion, Imagen, Flux dan keluarga model lain juga merupakan pilihan yang lazim. Bandingkan kepatuhan terhadap gesaan, sokongan penyuntingan, kawalan gaya, keperluan keselamatan dan pelesenan. Ketahui lebih lanjut dalam [panduan penjanaan imej OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) dan Bab 9 kurikulum ini.

- **Penjanaan teks**. Model teks kini merangkumi model canggih, model penaakulan, model yang lebih kecil dengan kependaman rendah dan model dengan pemberat terbuka. Contoh semasa termasuk model OpenAI GPT-5.x, model Anthropic Claude 4.x, model Google Gemini 3.x, model Meta Llama 4 dan model Mistral. Jangan memilih hanya berdasarkan tarikh keluaran atau harga; bandingkan kualiti tugasan, kependaman, tetingkap konteks, penggunaan alat, tingkah laku keselamatan, ketersediaan serantau dan jumlah kos. Katalog [model Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) ialah tempat yang sesuai untuk membandingkan model yang tersedia di Azure.

- **Pelbagai mod**. Banyak model semasa boleh memproses lebih daripada teks. Sesetengahnya menerima input imej, audio atau video; sesetengahnya boleh memanggil alat; dan model khusus boleh menjana imej, audio atau video. Contohnya, model OpenAI semasa menyokong input teks dan imej, model Gemini boleh menyokong input teks, kod, imej, audio dan video bergantung pada variannya, manakala Llama 4 Scout dan Maverick ialah model pelbagai mod asli dengan pemberat terbuka. Sentiasa semak kad model untuk mengetahui mod input dan output yang disokong sebelum membina aliran kerja berasaskannya.

Memilih model bermakna anda memperoleh keupayaan asas, tetapi keupayaan itu mungkin tidak mencukupi. Selalunya, anda mempunyai data khusus syarikat yang perlu disampaikan kepada LLM dengan cara tertentu. Terdapat beberapa pilihan untuk melakukannya; kita akan membincangkannya dengan lebih lanjut dalam bahagian seterusnya.

### Model Asas berbanding LLM

Istilah Model Asas telah [diperkenalkan oleh penyelidik Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) dan ditakrifkan sebagai model AI yang memenuhi beberapa kriteria, seperti:

- **Model ini dilatih menggunakan pembelajaran tanpa seliaan atau pembelajaran kendiri**, iaitu dilatih menggunakan data pelbagai mod yang tidak berlabel dan tidak memerlukan anotasi atau pelabelan data oleh manusia semasa proses latihan.
- **Model ini sangat besar**, berasaskan rangkaian neural yang sangat dalam dan dilatih menggunakan berbilion-bilion parameter.
- **Model ini biasanya bertujuan menjadi ‘asas’ bagi model lain**, iaitu boleh digunakan sebagai titik permulaan untuk membina model lain di atasnya, yang boleh dilakukan melalui penalaan halus.

![Model Asas berbanding LLM](../../../translated_images/ms/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Sumber imej: [Essential Guide to Foundation Models and Large Language Models | oleh Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Untuk menjelaskan lagi perbezaan ini, mari kita gunakan ChatGPT sebagai contoh sejarah. Versi awal ChatGPT menggunakan GPT-3.5 sebagai model asas. OpenAI kemudian menggunakan data khusus sembang dan teknik penjajaran untuk menghasilkan versi terlaras yang berprestasi lebih baik dalam senario perbualan, seperti chatbot. Perkhidmatan AI moden sering menghalakan permintaan antara beberapa varian model, jadi nama perkhidmatan dan nama model yang mendasarinya tidak semestinya sama.

![Model Asas](../../../translated_images/ms/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Sumber imej: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Pemberat Terbuka/Model Sumber Terbuka berbanding Model Proprietari

Satu lagi cara untuk mengkategorikan LLM adalah berdasarkan sama ada model itu berpemberat terbuka, sumber terbuka atau proprietari.

Model sumber terbuka dan berpemberat terbuka menyediakan artifak model untuk diperiksa, dimuat turun atau disesuaikan, tetapi lesennya berbeza. Sesetengahnya ialah sumber terbuka sepenuhnya, manakala yang lain ialah model berpemberat terbuka dengan sekatan penggunaan. Model ini boleh berguna apabila perniagaan memerlukan lebih banyak kawalan terhadap penggunaan, lokasi data, kos atau penyesuaian. Walau bagaimanapun, pasukan masih perlu menyemak syarat lesen, kos penyajian, penyelenggaraan, kemas kini keselamatan dan kualiti penilaian sebelum menggunakannya dalam produksi. Contohnya termasuk [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), beberapa [model Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), dan banyak model yang dihoskan pada [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Model proprietari dimiliki dan dihoskan oleh penyedia. Model ini selalunya dioptimumkan untuk penggunaan produksi terurus dan boleh menawarkan sokongan yang kukuh, sistem keselamatan, penyepaduan alat dan kebolehskalaan. Walau bagaimanapun, pelanggan biasanya tidak dapat memeriksa atau mengubah suai pemberat model, dan mereka perlu menyemak syarat penyedia berkaitan privasi, pengekalan data, pematuhan dan penggunaan yang dibenarkan. Contohnya termasuk [model OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), dan [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Pembenaman berbanding Penjanaan imej berbanding Penjanaan teks dan kod

LLM juga boleh dikategorikan berdasarkan output yang dijananya.

Pembenaman ialah sejenis model yang boleh menukar teks kepada bentuk berangka yang dipanggil pembenaman, iaitu perwakilan berangka bagi teks input. Pembenaman memudahkan mesin memahami hubungan antara perkataan atau ayat dan boleh digunakan sebagai input oleh model lain, seperti model pengelasan atau model pengelompokan yang berprestasi lebih baik dengan data berangka. Model pembenaman sering digunakan untuk pembelajaran pindahan, iaitu model dibina untuk tugasan pengganti yang mempunyai banyak data, kemudian pemberat model (pembenaman) digunakan semula untuk tugasan hiliran yang lain. Contoh kategori ini ialah [pembenaman OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Pembenaman](../../../translated_images/ms/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Model penjanaan imej ialah model yang menjana imej. Model ini sering digunakan untuk penyuntingan imej, sintesis imej dan penterjemahan imej. Model penjanaan imej selalunya dilatih menggunakan set data imej yang besar, seperti [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), dan boleh digunakan untuk menjana imej baharu atau menyunting imej sedia ada dengan teknik pengecatan dalam, resolusi super dan pewarnaan. Contohnya termasuk [model GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [model Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), dan model Imagen.

![Penjanaan imej](../../../translated_images/ms/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Model penjanaan teks dan kod ialah model yang menjana teks atau kod. Model ini sering digunakan untuk peringkasan teks, penterjemahan dan menjawab soalan. Model penjanaan teks selalunya dilatih menggunakan set data teks yang besar, seperti [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), dan boleh digunakan untuk menjana teks baharu atau menjawab soalan. Model penjanaan kod seperti [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), selalunya dilatih menggunakan set data kod yang besar seperti GitHub, dan boleh digunakan untuk menjana kod baharu atau membaiki pepijat dalam kod sedia ada.

![Penjanaan teks dan kod](../../../translated_images/ms/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Pengekod-Penyahkod berbanding Penyahkod Sahaja

Untuk membincangkan pelbagai jenis seni bina LLM, mari kita gunakan analogi.

Bayangkan pengurus anda memberi anda tugasan untuk menulis kuiz bagi para pelajar. Anda mempunyai dua orang rakan sekerja; seorang bertanggungjawab menghasilkan kandungan dan seorang lagi menyemaknya.

Pencipta kandungan ibarat model penyahkod sahaja: mereka boleh melihat topik, meneliti apa yang telah anda tulis, kemudian menyambung penjanaan kandungan berdasarkan konteks itu. Mereka sangat mahir menulis kandungan yang menarik dan bermaklumat, tetapi bukan pilihan terbaik apabila tugasan hanya melibatkan pengelasan, pemerolehan atau pengekodan maklumat. Contoh keluarga model penyahkod sahaja termasuk model GPT dan Llama.

Penyemak pula ibarat model pengekod sahaja. Mereka meneliti kursus yang ditulis dan jawapannya, melihat hubungan antara kedua-duanya serta memahami konteks, tetapi tidak mahir menjana kandungan. BERT ialah contoh model pengekod sahaja.

Bayangkan jika kita juga mempunyai seseorang yang boleh mencipta dan menyemak kuiz; inilah model Pengekod-Penyahkod. Contohnya termasuk BART dan T5.

### Perkhidmatan berbanding Model

Sekarang, mari kita bincangkan perbezaan antara perkhidmatan dengan model. Perkhidmatan ialah produk yang ditawarkan oleh Penyedia Perkhidmatan Awan dan selalunya merupakan gabungan model, data dan komponen lain. Model ialah komponen teras sesuatu perkhidmatan dan selalunya merupakan model asas, seperti LLM.

Perkhidmatan selalunya dioptimumkan untuk penggunaan produksi dan lebih mudah digunakan berbanding model, melalui antara muka pengguna grafik. Walau bagaimanapun, perkhidmatan tidak semestinya percuma dan mungkin memerlukan langganan atau bayaran untuk digunakan sebagai balasan bagi penggunaan peralatan dan sumber pemilik perkhidmatan, pengoptimuman perbelanjaan dan penskalaan yang mudah. Contoh perkhidmatan ialah [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), yang menawarkan pelan kadar bayar mengikut penggunaan, iaitu pengguna dikenakan bayaran berkadaran dengan jumlah penggunaan perkhidmatan. Azure OpenAI Service juga menawarkan keselamatan bertaraf perusahaan dan rangka kerja AI yang bertanggungjawab selain keupayaan model.

Model ialah artifak rangkaian neural: parameter, pemberat, seni bina, tokenizer dan konfigurasi sokongan. Untuk menjalankan model secara setempat atau dalam persekitaran persendirian, anda memerlukan perkakasan yang sesuai, infrastruktur penyajian, pemantauan serta lesen sumber terbuka yang serasi/dan berpemberat terbuka atau lesen komersial. Model berpemberat terbuka seperti Llama 4 atau model Mistral boleh dihoskan sendiri, tetapi masih memerlukan kuasa pengkomputeran dan kepakaran operasi.

## Cara menguji dan mengulang penggunaan pelbagai model untuk memahami prestasinya di Azure

Setelah pasukan kita meneroka landskap LLM semasa dan mengenal pasti beberapa calon yang sesuai untuk senario mereka, langkah seterusnya ialah mengujinya menggunakan data dan beban kerja mereka. Proses ini dilakukan secara berulang melalui eksperimen dan pengukuran.
Kebanyakan model yang disebut dalam perenggan sebelumnya (model OpenAI, model berpemberat terbuka seperti Llama 4 dan Mistral, serta model Hugging Face) tersedia dalam [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), yang dahulunya dikenali sebagai Azure AI Studio/Azure AI Foundry ialah platform Azure bersepadu untuk membina aplikasi dan ejen AI. Platform ini membantu pembangun mengurus kitar hayat daripada percubaan dan penilaian hingga penggunaan, pemantauan dan tadbir urus. Katalog model dalam Microsoft Foundry membolehkan pengguna:

- Mencari model asas yang dikehendaki dalam katalog, termasuk model yang dijual oleh Azure serta model daripada rakan kongsi dan penyedia komuniti. Pengguna boleh menapis mengikut tugasan, penyedia, lesen, pilihan penggunaan atau nama.

![Katalog model](../../../translated_images/ms/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Menyemak kad model, termasuk perihalan terperinci tentang tujuan penggunaan dan data latihan, contoh kod serta hasil penilaian dalam pustaka penilaian dalaman.

![Kad model](../../../translated_images/ms/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Membandingkan penanda aras merentas model dan set data yang tersedia dalam industri untuk menilai model yang memenuhi senario perniagaan, melalui anak tetingkap [Penanda Aras Model](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Penanda aras model](../../../translated_images/ms/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Menala halus model yang disokong menggunakan data latihan tersuai untuk meningkatkan prestasi model dalam beban kerja tertentu, dengan memanfaatkan keupayaan percubaan dan penjejakan Microsoft Foundry.

![Penalaan halus model](../../../translated_images/ms/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Menggunakan model pralatih asal atau versi yang ditala halus pada titik akhir inferens masa nyata jauh, menggunakan pilihan pengkomputeran terurus atau penggunaan tanpa pelayan, supaya aplikasi boleh menggunakannya.

![Penggunaan model](../../../translated_images/ms/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Tidak semua model dalam katalog tersedia pada masa ini untuk penalaan halus dan/atau penggunaan bayar mengikut penggunaan. Semak kad model untuk mendapatkan butiran tentang keupayaan dan batasan model.

## Meningkatkan hasil LLM

Kami telah meneroka pelbagai jenis LLM bersama pasukan syarikat pemula kami dan platform awan (Microsoft Foundry) yang membolehkan kami membandingkan model yang berbeza, menilainya menggunakan data ujian, meningkatkan prestasi dan menggunakan model pada titik akhir inferens.

Namun, bilakah mereka patut mempertimbangkan penalaan halus model dan bukannya menggunakan model pralatih? Adakah pendekatan lain untuk meningkatkan prestasi model bagi beban kerja tertentu?

Terdapat beberapa pendekatan yang boleh digunakan oleh perniagaan untuk mendapatkan hasil yang diperlukan daripada LLM. Anda boleh memilih pelbagai jenis model dengan tahap latihan yang berbeza apabila menggunakan LLM dalam persekitaran pengeluaran, dengan tahap kerumitan, kos dan kualiti yang berbeza. Berikut ialah beberapa pendekatan:

- **Kejuruteraan prompt dengan konteks**. Ideanya adalah untuk memberikan konteks yang mencukupi dalam prompt anda bagi memastikan anda mendapat respons yang diperlukan.

- **Penjanaan Terimbuh Carian, RAG**. Data anda mungkin terdapat dalam pangkalan data atau titik akhir web, sebagai contoh. Untuk memastikan data ini, atau sebahagian daripadanya, disertakan semasa memberikan prompt, anda boleh mendapatkan data yang berkaitan dan menjadikannya sebahagian daripada prompt pengguna.

- **Model terlaras halus**. Di sini, anda melatih model dengan lebih lanjut menggunakan data anda sendiri, yang menjadikan model lebih tepat dan responsif terhadap keperluan anda, tetapi mungkin memerlukan kos yang tinggi.

![Penggunaan LLM](../../../translated_images/ms/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Sumber imej: [Empat Cara Perusahaan Menggunakan LLM | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Kejuruteraan Prompt dengan Konteks

LLM pralatih berfungsi dengan sangat baik untuk tugasan bahasa semula jadi umum, walaupun hanya dengan memberikan prompt ringkas, seperti ayat untuk dilengkapkan atau soalan — pembelajaran yang dipanggil “zero-shot”.

Walau bagaimanapun, semakin terperinci pengguna merangka pertanyaan mereka, dengan permintaan dan contoh — iaitu Konteks — semakin tepat jawapan yang diberikan dan semakin hampir jawapan itu dengan jangkaan pengguna. Dalam hal ini, kita menyebutnya pembelajaran “one-shot” jika prompt mengandungi satu contoh sahaja dan pembelajaran “few-shot” jika prompt mengandungi beberapa contoh.
Kejuruteraan prompt dengan konteks ialah pendekatan paling menjimatkan kos untuk memulakan penggunaan.

### Penjanaan Terimbuh Carian (RAG)

LLM mempunyai batasan kerana hanya boleh menggunakan data yang digunakan semasa latihannya untuk menjana jawapan. Ini bermakna model tidak mengetahui fakta yang berlaku selepas proses latihannya dan tidak boleh mengakses maklumat bukan awam (seperti data syarikat).
Hal ini boleh diatasi dengan RAG, iaitu teknik yang menambah data luaran pada prompt dalam bentuk cebisan dokumen, sambil mengambil kira had panjang prompt. Pendekatan ini disokong oleh alat pangkalan data vektor (seperti [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) yang mendapatkan cebisan berguna daripada pelbagai sumber data yang telah ditetapkan dan menambahkannya pada Konteks prompt.

Teknik ini sangat berguna apabila perniagaan tidak mempunyai data, masa atau sumber yang mencukupi untuk melakukan penalaan halus pada LLM, tetapi masih mahu meningkatkan prestasi bagi beban kerja tertentu dan mengurangkan risiko jawapan yang direka-reka, lapuk atau tidak disokong.

### Model terlaras halus

Penalaan halus ialah proses yang memanfaatkan pembelajaran pemindahan untuk ‘menyesuaikan’ model bagi tugasan hiliran atau menyelesaikan masalah tertentu. Berbeza daripada pembelajaran few-shot dan RAG, proses ini menghasilkan model baharu dengan pemberat dan bias yang dikemas kini. Proses ini memerlukan set contoh latihan yang terdiri daripada satu input (prompt) dan output yang berkaitan dengannya (pelengkapan).
Pendekatan ini paling sesuai jika:

- **Menggunakan model lebih kecil yang khusus untuk tugasan**. Perniagaan mahu melakukan penalaan halus pada model yang lebih kecil untuk tugasan khusus dan bukannya berulang kali memberikan prompt kepada model termaju yang lebih besar, sekali gus menghasilkan penyelesaian yang lebih menjimatkan kos dan pantas.

- **Mengambil kira kependaman**. Kependaman penting untuk kes penggunaan tertentu, jadi prompt yang sangat panjang tidak dapat digunakan, atau bilangan contoh yang perlu dipelajari oleh model tidak muat dalam had panjang prompt.

- **Menyesuaikan tingkah laku yang stabil**. Perniagaan mempunyai banyak contoh berkualiti tinggi dan mahu model mengikut corak tugasan, format output, nada atau gaya khusus domain secara konsisten. Jika masalah utamanya ialah fakta terkini atau pengetahuan peribadi yang kerap berubah, gunakan RAG dan bukannya bergantung pada penalaan halus sahaja.

### Model terlatih

Melatih LLM dari awal sememangnya pendekatan yang paling sukar dan rumit untuk dilaksanakan, serta memerlukan data dalam jumlah yang sangat besar, sumber manusia mahir dan kuasa pengkomputeran yang sesuai. Pilihan ini hanya patut dipertimbangkan jika perniagaan mempunyai kes penggunaan khusus domain dan sejumlah besar data yang berpusat pada domain tersebut.

## Uji pengetahuan

Apakah pendekatan yang baik untuk meningkatkan hasil pelengkapan LLM?

1. Kejuruteraan prompt dengan konteks
1. RAG
1. Model terlaras halus

J: Ketiga-tiganya boleh membantu. Mulakan dengan kejuruteraan prompt dan konteks untuk penambahbaikan pantas, dan gunakan RAG apabila model memerlukan fakta terkini atau data perniagaan peribadi. Pilih penalaan halus apabila anda mempunyai cukup contoh berkualiti tinggi dan memerlukan model mengikut tugasan, format, nada atau corak domain secara konsisten.

## 🚀 Cabaran

Ketahui lebih lanjut tentang cara anda boleh [menggunakan RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) untuk perniagaan anda.

## Syabas, Teruskan Pembelajaran Anda

Selepas menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

Pergi ke Pelajaran 3 untuk melihat cara [membangunkan AI Generatif secara bertanggungjawab](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->