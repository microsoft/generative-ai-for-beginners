# Membina Aplikasi Carian

[![Pengenalan kepada AI Generatif dan Model Bahasa Besar](../../../translated_images/ms/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Klik imej di atas untuk menonton video pelajaran ini_

LLM bukan sekadar chatbot dan penjanaan teks. Anda juga boleh membina aplikasi carian menggunakan Embedding. Embedding ialah perwakilan berangka bagi data, yang juga dikenali sebagai vektor, dan boleh digunakan untuk carian semantik data.

Dalam pelajaran ini, anda akan membina aplikasi carian untuk syarikat pemula pendidikan kami. Syarikat pemula kami ialah organisasi bukan untung yang menyediakan pendidikan percuma kepada pelajar di negara membangun. Syarikat pemula kami mempunyai banyak video YouTube yang boleh digunakan oleh pelajar untuk belajar tentang AI. Syarikat pemula kami ingin membina aplikasi carian yang membolehkan pelajar mencari video YouTube dengan menaip soalan.

Contohnya, pelajar mungkin menaip 'Apakah Jupyter Notebooks?' atau 'Apakah Azure ML' dan aplikasi carian akan memaparkan senarai video YouTube yang berkaitan dengan soalan tersebut. Lebih baik lagi, aplikasi carian akan memaparkan pautan ke bahagian dalam video yang mengandungi jawapan kepada soalan itu.

## Pengenalan

Dalam pelajaran ini, kita akan membincangkan:

- Carian semantik berbanding carian kata kunci.
- Apakah itu Text Embeddings.
- Mencipta indeks Text Embeddings.
- Mencari dalam indeks Text Embeddings.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan dapat:

- Membezakan carian semantik daripada carian kata kunci.
- Menerangkan maksud Text Embeddings.
- Mencipta aplikasi yang menggunakan Embedding untuk mencari data.

## Mengapa membina aplikasi carian?

Mencipta aplikasi carian akan membantu anda memahami cara menggunakan Embedding untuk mencari data. Anda juga akan belajar cara membina aplikasi carian yang boleh digunakan oleh pelajar untuk mencari maklumat dengan cepat.

Pelajaran ini menyertakan indeks Embedding bagi transkrip YouTube daripada saluran [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show ialah saluran YouTube yang mengajar anda tentang AI dan pembelajaran mesin. Indeks Embedding mengandungi Embedding bagi setiap transkrip YouTube sehingga Oktober 2023. Anda akan menggunakan Indeks Embedding untuk membina aplikasi carian bagi syarikat pemula kami. Aplikasi carian ini memaparkan pautan ke bahagian dalam video yang mengandungi jawapan kepada soalan tersebut. Ini cara yang bagus untuk pelajar mencari maklumat yang diperlukan dengan cepat.

Berikut ialah contoh pertanyaan semantik untuk soalan 'bolehkah anda menggunakan rstudio dengan azure ml?'. Lihat URL YouTube itu; anda akan nampak URL tersebut mengandungi cap masa yang membawa anda ke bahagian dalam video yang mengandungi jawapan kepada soalan itu.

![Pertanyaan semantik untuk soalan "bolehkah anda menggunakan rstudio dengan Azure ML"](../../../translated_images/ms/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Apakah itu carian semantik?

Anda mungkin tertanya-tanya, apakah itu carian semantik? Carian semantik ialah teknik carian yang menggunakan semantik, atau maksud, perkataan dalam pertanyaan untuk memaparkan hasil yang berkaitan.

Berikut ialah contoh carian semantik. Katakan anda ingin membeli kereta. Anda mungkin mencari 'kereta idaman saya'; carian semantik memahami bahawa anda bukan `dreaming` mencari mimpi tentang kereta, sebaliknya anda ingin membeli kereta idaman anda `ideal` . Carian semantik memahami niat anda lalu memaparkan hasil yang berkaitan. Alternatifnya ialah `keyword search` yang akan mencari secara literal mimpi tentang kereta dan sering memaparkan hasil yang tidak berkaitan.

## Apakah itu Text Embeddings?

[Text embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) ialah teknik perwakilan teks yang digunakan dalam [pemprosesan bahasa semula jadi](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Text embeddings ialah perwakilan berangka semantik bagi teks. Embedding digunakan untuk mewakili data dengan cara yang mudah difahami oleh mesin. Terdapat banyak model untuk membina text embeddings; dalam pelajaran ini, kita akan menumpukan pada penjanaan embedding menggunakan OpenAI Embedding Model.

Sebagai contoh, bayangkan teks berikut terdapat dalam transkrip salah satu episod di saluran YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Kita akan menghantar teks itu kepada OpenAI Embedding API, yang akan memulangkan embedding berikut yang terdiri daripada 1536 nombor, atau dikenali sebagai vektor. Setiap nombor dalam vektor mewakili aspek teks yang berbeza. Untuk ringkasnya, berikut ialah 10 nombor pertama dalam vektor tersebut.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Bagaimanakah indeks Embedding dicipta?

Indeks Embedding untuk pelajaran ini dicipta menggunakan beberapa skrip Python. Anda akan menemui skrip tersebut bersama arahan dalam [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) dalam folder 'scripts` bagi pelajaran ini. Anda tidak perlu menjalankan skrip ini untuk melengkapkan pelajaran kerana Indeks Embedding telah disediakan untuk anda.

Skrip tersebut menjalankan operasi berikut:

1. Transkrip bagi setiap video YouTube dalam senarai main [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) akan dimuat turun.
2. Dengan menggunakan [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), nama penceramah cuba diekstrak daripada tiga minit pertama transkrip YouTube. Nama penceramah bagi setiap video disimpan dalam Indeks Embedding bernama `embedding_index_3m.json`.
3. Teks transkrip kemudian dibahagikan kepada segmen teks sepanjang **3 minit**. Segmen tersebut merangkumi kira-kira 20 perkataan yang bertindih daripada segmen seterusnya untuk memastikan Embedding bagi segmen itu tidak terpotong dan memberikan konteks carian yang lebih baik.
4. Setiap segmen teks kemudian dihantar kepada OpenAI Chat API untuk diringkaskan menjadi 60 perkataan. Ringkasan itu juga disimpan dalam Indeks Embedding `embedding_index_3m.json`.
5. Akhir sekali, teks segmen dihantar kepada OpenAI Embedding API. Embedding API memulangkan vektor yang mengandungi 1536 nombor yang mewakili maksud semantik segmen tersebut. Segmen itu bersama vektor OpenAI Embedding disimpan dalam Indeks Embedding `embedding_index_3m.json`.

### Pangkalan Data Vektor

Untuk memudahkan pelajaran ini, Indeks Embedding disimpan dalam fail JSON bernama `embedding_index_3m.json` dan dimuatkan ke dalam Pandas DataFrame. Walau bagaimanapun, dalam persekitaran pengeluaran, Indeks Embedding akan disimpan dalam pangkalan data vektor seperti [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), antara beberapa contoh.

## Memahami keserupaan kosinus

Kita telah mempelajari tentang text embeddings. Langkah seterusnya ialah mempelajari cara menggunakan text embeddings untuk mencari data, khususnya mencari embedding yang paling serupa dengan pertanyaan tertentu menggunakan keserupaan kosinus.

### Apakah itu keserupaan kosinus?

Keserupaan kosinus ialah ukuran keserupaan antara dua vektor. Anda juga akan mendengar istilah ini disebut sebagai `nearest neighbor search`. Untuk melakukan carian keserupaan kosinus, anda perlu _menukarkan kepada vektor_ untuk _pertanyaan_ teks menggunakan OpenAI Embedding API. Kemudian kira _keserupaan kosinus_ antara vektor pertanyaan dengan setiap vektor dalam Indeks Embedding. Ingat, Indeks Embedding mempunyai satu vektor bagi setiap segmen teks transkrip YouTube. Akhir sekali, susun hasil mengikut keserupaan kosinus. Segmen teks dengan keserupaan kosinus tertinggi ialah yang paling serupa dengan pertanyaan tersebut.

Dari sudut matematik, keserupaan kosinus mengukur kosinus sudut antara dua vektor yang dipetakan dalam ruang berbilang dimensi. Ukuran ini berguna kerana dua dokumen yang berjauhan dari segi jarak Euclidean disebabkan saiznya mungkin tetap mempunyai sudut yang lebih kecil antara satu sama lain, lalu menghasilkan keserupaan kosinus yang lebih tinggi. Untuk maklumat lanjut tentang persamaan keserupaan kosinus, lihat [Keserupaan kosinus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Membina aplikasi carian pertama anda

Seterusnya, kita akan belajar cara membina aplikasi carian menggunakan Embedding. Aplikasi carian ini membolehkan pelajar mencari video dengan menaip soalan. Aplikasi tersebut akan memaparkan senarai video yang berkaitan dengan soalan itu. Aplikasi carian ini juga akan memaparkan pautan ke bahagian dalam video yang mengandungi jawapan kepada soalan tersebut.

Gunakan Python 3.12 atau yang lebih baharu untuk penyelesaian ini; Python 3.14.11 disyorkan untuk persekitaran baharu. Ikuti [panduan persediaan setempat](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pada Windows, macOS atau Linux, dan pasang keperluan pelajaran ini dalam persekitaran yang berasingan.

## Tugasan - membina aplikasi carian untuk membantu pelajar

Kita telah memperkenalkan syarikat pemula kami pada awal pelajaran ini. Kini tiba masanya untuk membolehkan pelajar membina aplikasi carian bagi penilaian mereka.

Dalam tugasan ini, anda akan mencipta Azure OpenAI Services yang akan digunakan untuk membina aplikasi carian. Anda akan mencipta Azure OpenAI Services berikut. Anda memerlukan langganan Azure untuk melengkapkan tugasan ini.

### Mulakan Azure Cloud Shell

1. Log masuk ke [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Pilih ikon Cloud Shell di penjuru kanan atas portal Azure.
3. Pilih **Bash** sebagai jenis persekitaran.

#### Cipta kumpulan sumber

> Untuk arahan ini, kita menggunakan kumpulan sumber bernama "semantic-video-search" di East US.
> Anda boleh menukar nama kumpulan sumber, tetapi apabila menukar lokasi sumber,
> semak [jadual ketersediaan model](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Cipta sumber Azure OpenAI Service

Daripada Azure Cloud Shell, jalankan perintah berikut untuk mencipta sumber Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Dapatkan titik akhir dan kunci untuk digunakan dalam aplikasi ini

Daripada Azure Cloud Shell, jalankan perintah berikut untuk mendapatkan titik akhir dan kunci bagi sumber Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Sebarkan model OpenAI Embedding

Daripada Azure Cloud Shell, jalankan perintah berikut untuk menyebarkan model OpenAI Embedding.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Penyelesaian

Buka [notebook penyelesaian](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) dalam GitHub Codespaces dan ikuti arahan dalam Jupyter Notebook.

Apabila anda menjalankan notebook, anda akan diminta memasukkan pertanyaan. Kotak input akan kelihatan seperti ini:

![Kotak input untuk pengguna memasukkan pertanyaan](../../../translated_images/ms/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Syabas! Teruskan Pembelajaran Anda

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan anda tentang AI Generatif!

Pergi ke Pelajaran 9, yang akan membincangkan cara [membina aplikasi penjanaan imej](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->