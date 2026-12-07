# Membina Aplikasi Carian

[![Pengenalan kepada AI Generatif dan Model Bahasa Besar](../../../translated_images/ms/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Klik imej di atas untuk menonton video pelajaran ini_

LLM bukan sekadar chatbot dan penjanaan teks. Anda juga boleh membina aplikasi carian menggunakan pembenaman. Pembenaman ialah perwakilan berangka data yang juga dikenali sebagai vektor, dan boleh digunakan untuk carian semantik data.

Dalam pelajaran ini, anda akan membina aplikasi carian untuk syarikat pemula pendidikan kami. Syarikat pemula kami ialah organisasi bukan untung yang menyediakan pendidikan percuma kepada pelajar di negara membangun. Syarikat pemula kami mempunyai banyak video YouTube yang boleh digunakan oleh pelajar untuk belajar tentang AI. Syarikat pemula kami ingin membina aplikasi carian yang membolehkan pelajar mencari video YouTube dengan menaip soalan.

Contohnya, pelajar mungkin menaip 'Apakah Jupyter Notebooks?' atau 'Apakah Azure ML' dan aplikasi carian akan memulangkan senarai video YouTube yang berkaitan dengan soalan tersebut. Lebih baik lagi, aplikasi carian akan memulangkan pautan ke bahagian video yang mengandungi jawapan kepada soalan tersebut.

## Pengenalan

Dalam pelajaran ini, kita akan membincangkan:

- Carian semantik berbanding carian kata kunci.
- Apakah Pembenaman Teks.
- Mencipta Indeks Pembenaman Teks.
- Mencari dalam Indeks Pembenaman Teks.

## Matlamat Pembelajaran

Selepas menyelesaikan pelajaran ini, anda akan dapat:

- Membezakan carian semantik dengan carian kata kunci.
- Menjelaskan maksud Pembenaman Teks.
- Mencipta aplikasi menggunakan pembenaman untuk mencari data.

## Mengapa membina aplikasi carian?

Membina aplikasi carian akan membantu anda memahami cara menggunakan pembenaman untuk mencari data. Anda juga akan belajar cara membina aplikasi carian yang boleh digunakan oleh pelajar untuk mencari maklumat dengan pantas.

Pelajaran ini merangkumi Indeks Pembenaman transkrip YouTube untuk saluran YouTube [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) Microsoft. AI Show ialah saluran YouTube yang mengajar anda tentang AI dan pembelajaran mesin. Indeks Pembenaman mengandungi pembenaman bagi setiap transkrip YouTube sehingga Oktober 2023. Anda akan menggunakan Indeks Pembenaman untuk membina aplikasi carian bagi syarikat pemula kami. Aplikasi carian ini memulangkan pautan ke bahagian video yang mengandungi jawapan kepada soalan tersebut. Ini cara yang bagus untuk pelajar mencari maklumat yang diperlukan dengan pantas.

Berikut ialah contoh pertanyaan semantik untuk soalan 'bolehkah anda menggunakan rstudio dengan azure ml?'. Lihat URL YouTube itu; anda akan mendapati URL tersebut mengandungi cap masa yang membawa anda ke bahagian video yang mengandungi jawapan kepada soalan tersebut.

![Pertanyaan semantik untuk soalan "bolehkah anda menggunakan rstudio dengan Azure ML"](../../../translated_images/ms/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Apakah carian semantik?

Anda mungkin tertanya-tanya, apakah carian semantik? Carian semantik ialah teknik carian yang menggunakan semantik, atau makna, perkataan dalam pertanyaan untuk memulangkan hasil yang berkaitan.

Berikut ialah contoh carian semantik. Katakan anda ingin membeli kereta, anda mungkin mencari 'kereta idaman saya'. Carian semantik memahami bahawa anda bukan `dreaming` tentang kereta, tetapi sebaliknya anda ingin membeli kereta `ideal` anda. Carian semantik memahami niat anda dan memulangkan hasil yang berkaitan. Alternatifnya ialah `keyword search` yang akan mencari secara literal tentang impian mengenai kereta dan selalunya memulangkan hasil yang tidak berkaitan.

## Apakah Pembenaman Teks?

[Pembenaman teks](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) ialah teknik perwakilan teks yang digunakan dalam [pemprosesan bahasa semula jadi](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Pembenaman teks ialah perwakilan berangka semantik bagi teks. Pembenaman digunakan untuk mewakili data dengan cara yang mudah difahami oleh mesin. Terdapat banyak model untuk membina pembenaman teks. Dalam pelajaran ini, kita akan menumpukan pada penjanaan pembenaman menggunakan Model Pembenaman OpenAI.

Berikut contohnya. Bayangkan teks berikut terdapat dalam transkrip salah satu episod di saluran YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Kita akan menghantar teks itu kepada API Pembenaman OpenAI dan API tersebut akan memulangkan pembenaman yang terdiri daripada 1536 nombor, iaitu vektor. Setiap nombor dalam vektor mewakili aspek teks yang berbeza. Untuk ringkasnya, berikut ialah 10 nombor pertama dalam vektor tersebut.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Bagaimanakah indeks Pembenaman dicipta?

Indeks Pembenaman untuk pelajaran ini dicipta menggunakan beberapa skrip Python. Anda akan menemui skrip tersebut berserta arahan dalam [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) di folder 'scripts` untuk pelajaran ini. Anda tidak perlu menjalankan skrip ini untuk menyelesaikan pelajaran ini kerana Indeks Pembenaman telah disediakan untuk anda.

Skrip tersebut menjalankan operasi berikut:

1. Transkrip bagi setiap video YouTube dalam senarai main [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) dimuat turun.
2. Menggunakan [Fungsi OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), percubaan dibuat untuk mengekstrak nama penceramah daripada 3 minit pertama transkrip YouTube. Nama penceramah bagi setiap video disimpan dalam Indeks Pembenaman bernama `embedding_index_3m.json`.
3. Teks transkrip kemudian dipecahkan kepada **segmen teks berdurasi 3 minit**. Segmen tersebut merangkumi kira-kira 20 perkataan bertindih daripada segmen seterusnya bagi memastikan Pembenaman untuk segmen itu tidak terputus dan memberikan konteks carian yang lebih baik.
4. Setiap segmen teks kemudian dihantar kepada API Sembang OpenAI untuk meringkaskan teks itu dalam 60 perkataan. Ringkasan itu juga disimpan dalam Indeks Pembenaman `embedding_index_3m.json`.
5. Akhir sekali, teks segmen dihantar kepada API Pembenaman OpenAI. API Pembenaman memulangkan vektor yang terdiri daripada 1536 nombor yang mewakili makna semantik segmen tersebut. Segmen itu bersama-sama vektor Pembenaman OpenAI disimpan dalam Indeks Pembenaman `embedding_index_3m.json`.

### Pangkalan Data Vektor

Demi memudahkan pelajaran ini, Indeks Pembenaman disimpan dalam fail JSON bernama `embedding_index_3m.json` dan dimuatkan ke dalam DataFrame Pandas. Walau bagaimanapun, dalam persekitaran produksi, Indeks Pembenaman akan disimpan dalam pangkalan data vektor seperti [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), antara beberapa contoh.

## Memahami keserupaan kosinus

Kita telah mempelajari tentang pembenaman teks. Langkah seterusnya ialah belajar cara menggunakan pembenaman teks untuk mencari data dan khususnya mencari pembenaman yang paling serupa dengan pertanyaan tertentu menggunakan keserupaan kosinus.

### Apakah keserupaan kosinus?

Keserupaan kosinus ialah ukuran keserupaan antara dua vektor, dan anda juga akan mendengarnya disebut sebagai `nearest neighbor search`. Untuk melakukan carian keserupaan kosinus, anda perlu _menvektorkan_ teks _pertanyaan_ menggunakan API Pembenaman OpenAI. Kemudian, kira _keserupaan kosinus_ antara vektor pertanyaan dengan setiap vektor dalam Indeks Pembenaman. Ingat, Indeks Pembenaman mempunyai satu vektor bagi setiap segmen teks transkrip YouTube. Akhir sekali, susun hasil mengikut keserupaan kosinus; segmen teks dengan keserupaan kosinus tertinggi adalah yang paling serupa dengan pertanyaan.

Dari sudut matematik, keserupaan kosinus mengukur kosinus sudut antara dua vektor yang diunjurkan dalam ruang berbilang dimensi. Ukuran ini berguna kerana jika dua dokumen berjauhan berdasarkan jarak Euclid disebabkan saiznya, sudut antara kedua-duanya mungkin tetap lebih kecil dan oleh itu keserupaan kosinusnya lebih tinggi. Untuk mendapatkan maklumat lanjut tentang persamaan keserupaan kosinus, lihat [Keserupaan kosinus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Membina aplikasi carian pertama anda

Seterusnya, kita akan belajar cara membina aplikasi carian menggunakan pembenaman. Aplikasi carian ini akan membolehkan pelajar mencari video dengan menaip soalan. Aplikasi carian ini akan memulangkan senarai video yang berkaitan dengan soalan tersebut. Aplikasi carian ini juga akan memulangkan pautan ke bahagian video yang mengandungi jawapan kepada soalan tersebut.

Penyelesaian ini dibina dan diuji pada Windows 11, macOS dan Ubuntu 22.04 menggunakan Python 3.10 atau lebih baharu. Anda boleh memuat turun Python daripada [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Tugasan - membina aplikasi carian untuk membolehkan pelajar

Kita telah memperkenalkan syarikat pemula kami pada permulaan pelajaran ini. Kini tiba masanya untuk membolehkan pelajar membina aplikasi carian bagi penilaian mereka.

Dalam tugasan ini, anda akan mencipta Perkhidmatan Azure OpenAI yang akan digunakan untuk membina aplikasi carian. Anda akan mencipta Perkhidmatan Azure OpenAI yang berikut. Anda memerlukan langganan Azure untuk menyelesaikan tugasan ini.

### Mulakan Azure Cloud Shell

1. Daftar masuk ke [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Pilih ikon Cloud Shell di penjuru kanan sebelah atas portal Azure.
3. Pilih **Bash** sebagai jenis persekitaran.

#### Cipta kumpulan sumber

> Untuk arahan ini, kita menggunakan kumpulan sumber bernama "semantic-video-search" di East US.
> Anda boleh menukar nama kumpulan sumber, tetapi apabila menukar lokasi sumber,
> semak [jadual ketersediaan model](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Cipta sumber Azure OpenAI Service

Dari Azure Cloud Shell, jalankan perintah berikut untuk mencipta sumber Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Dapatkan titik akhir dan kunci untuk digunakan dalam aplikasi ini

Dari Azure Cloud Shell, jalankan perintah berikut untuk mendapatkan titik akhir dan kunci bagi sumber Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Sebarkan model Pembenaman OpenAI

Dari Azure Cloud Shell, jalankan perintah berikut untuk menyebarkan model Pembenaman OpenAI.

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

Apabila anda menjalankan notebook, anda akan diminta untuk memasukkan pertanyaan. Kotak input akan kelihatan seperti ini:

![Kotak input untuk pengguna memasukkan pertanyaan](../../../translated_images/ms/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Syabas! Teruskan Pembelajaran Anda

Selepas menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus mempertingkatkan pengetahuan anda tentang AI Generatif!

Pergi ke Pelajaran 9 untuk melihat cara [membina aplikasi penjanaan imej](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->