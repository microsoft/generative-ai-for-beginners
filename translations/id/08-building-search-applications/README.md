# Membangun Aplikasi Penelusuran

[![Pengantar AI Generatif dan Model Bahasa Besar](../../../translated_images/id/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Klik gambar di atas untuk melihat video pelajaran ini_

LLM tidak hanya digunakan untuk chatbot dan menghasilkan teks. Anda juga dapat membangun aplikasi penelusuran menggunakan embedding. Embedding adalah representasi numerik data yang juga dikenal sebagai vektor, dan dapat digunakan untuk menelusuri data secara semantik.

Dalam pelajaran ini, Anda akan membangun aplikasi penelusuran untuk perusahaan rintisan pendidikan kami. Perusahaan rintisan kami adalah organisasi nirlaba yang menyediakan pendidikan gratis bagi para pelajar di negara berkembang. Perusahaan rintisan kami memiliki banyak video YouTube yang dapat digunakan para pelajar untuk belajar tentang AI. Perusahaan rintisan kami ingin membangun aplikasi penelusuran yang memungkinkan para pelajar mencari video YouTube dengan mengetikkan pertanyaan.

Sebagai contoh, seorang pelajar mungkin mengetik 'Apa itu Jupyter Notebook?' atau 'Apa itu Azure ML', lalu aplikasi penelusuran akan menampilkan daftar video YouTube yang relevan dengan pertanyaan tersebut. Lebih baik lagi, aplikasi penelusuran akan memberikan tautan ke bagian video yang memuat jawaban atas pertanyaan tersebut.

## Pengantar

Dalam pelajaran ini, kita akan membahas:

- Penelusuran semantik vs. penelusuran kata kunci.
- Apa itu embedding teks.
- Membuat indeks embedding teks.
- Menelusuri indeks embedding teks.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan dapat:

- Membedakan penelusuran semantik dan penelusuran kata kunci.
- Menjelaskan apa itu embedding teks.
- Membuat aplikasi yang menggunakan embedding untuk menelusuri data.

## Mengapa membangun aplikasi penelusuran?

Membuat aplikasi penelusuran akan membantu Anda memahami cara menggunakan embedding untuk menelusuri data. Anda juga akan belajar membangun aplikasi penelusuran yang dapat digunakan para pelajar untuk menemukan informasi dengan cepat.

Pelajaran ini menyertakan Indeks Embedding transkrip YouTube untuk kanal YouTube Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show adalah kanal YouTube yang mengajarkan AI dan pembelajaran mesin. Indeks Embedding ini memuat embedding untuk setiap transkrip YouTube hingga Oktober 2023. Anda akan menggunakan Indeks Embedding untuk membangun aplikasi penelusuran bagi perusahaan rintisan kami. Aplikasi penelusuran ini memberikan tautan ke bagian video yang memuat jawaban atas pertanyaan tersebut. Ini adalah cara yang bagus bagi para pelajar untuk menemukan informasi yang mereka butuhkan dengan cepat.

Berikut adalah contoh kueri semantik untuk pertanyaan 'bisakah Anda menggunakan rstudio dengan azure ml?'. Lihat URL YouTube-nya; Anda akan melihat bahwa URL tersebut memuat penanda waktu yang membawa Anda ke bagian video yang memuat jawaban atas pertanyaan tersebut.

![Kueri semantik untuk pertanyaan "bisakah Anda menggunakan rstudio dengan Azure ML"](../../../translated_images/id/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Apa itu penelusuran semantik?

Sekarang, Anda mungkin bertanya-tanya, apa itu penelusuran semantik? Penelusuran semantik adalah teknik penelusuran yang menggunakan semantik, atau makna, kata-kata dalam kueri untuk menampilkan hasil yang relevan.

Berikut contoh penelusuran semantik. Misalnya, Anda ingin membeli mobil. Anda mungkin menelusuri 'mobil impian saya'; penelusuran semantik memahami bahwa yang Anda cari bukan `dreaming` tentang mobil, melainkan Anda ingin membeli mobil `ideal` Anda. Penelusuran semantik memahami maksud Anda dan menampilkan hasil yang relevan. Alternatifnya adalah penelusuran `keyword search` yang akan secara harfiah mencari mimpi tentang mobil dan sering kali menampilkan hasil yang tidak relevan.

## Apa itu Embedding Teks?

[Embedding teks](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) adalah teknik representasi teks yang digunakan dalam [pemrosesan bahasa alami](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embedding teks adalah representasi numerik semantik dari teks. Embedding digunakan untuk merepresentasikan data dengan cara yang mudah dipahami mesin. Ada banyak model untuk membuat embedding teks; dalam pelajaran ini, kita akan berfokus pada pembuatan embedding menggunakan Model Embedding OpenAI.

Berikut contohnya. Bayangkan teks berikut terdapat dalam transkrip salah satu episode di kanal YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Kita akan meneruskan teks tersebut ke OpenAI Embedding API, yang akan menghasilkan embedding berikut, yang terdiri atas 1536 angka atau disebut juga vektor. Setiap angka dalam vektor mewakili aspek teks yang berbeda. Agar lebih ringkas, berikut 10 angka pertama dalam vektor.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Bagaimana indeks embedding dibuat?

Indeks Embedding untuk pelajaran ini dibuat menggunakan serangkaian skrip Python. Anda dapat menemukan skrip beserta petunjuknya di [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) dalam folder 'scripts` untuk pelajaran ini. Anda tidak perlu menjalankan skrip ini untuk menyelesaikan pelajaran karena Indeks Embedding sudah disediakan untuk Anda.

Skrip tersebut melakukan operasi berikut:

1. Transkrip setiap video YouTube dalam daftar putar [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) diunduh.
2. Dengan menggunakan [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), nama pembicara dicoba untuk diekstrak dari 3 menit pertama transkrip YouTube. Nama pembicara setiap video disimpan dalam Indeks Embedding bernama `embedding_index_3m.json`.
3. Teks transkrip kemudian dibagi menjadi segmen teks berdurasi **3 menit**. Setiap segmen mencakup sekitar 20 kata yang tumpang tindih dengan segmen berikutnya untuk memastikan embedding segmen tersebut tidak terpotong dan memberikan konteks penelusuran yang lebih baik.
4. Setiap segmen teks kemudian dikirim ke OpenAI Chat API untuk diringkas menjadi 60 kata. Ringkasan tersebut juga disimpan dalam Indeks Embedding `embedding_index_3m.json`.
5. Terakhir, teks segmen dikirim ke OpenAI Embedding API. Embedding API menghasilkan vektor berisi 1536 angka yang mewakili makna semantik segmen tersebut. Segmen beserta vektor OpenAI Embedding disimpan dalam Indeks Embedding `embedding_index_3m.json`.

### Basis Data Vektor

Agar pelajaran ini lebih sederhana, Indeks Embedding disimpan dalam file JSON bernama `embedding_index_3m.json` dan dimuat ke dalam DataFrame Pandas. Namun, dalam lingkungan produksi, Indeks Embedding akan disimpan dalam basis data vektor seperti [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), untuk menyebutkan beberapa contoh.

## Memahami kesamaan kosinus

Kita telah mempelajari embedding teks. Langkah selanjutnya adalah mempelajari cara menggunakan embedding teks untuk menelusuri data, khususnya cara menemukan embedding yang paling mirip dengan kueri tertentu menggunakan kesamaan kosinus.

### Apa itu kesamaan kosinus?

Kesamaan kosinus adalah ukuran kemiripan antara dua vektor. Anda mungkin juga mendengar istilah ini disebut sebagai `nearest neighbor search`. Untuk melakukan penelusuran kesamaan kosinus, Anda perlu membuat vektor dari _teks_ untuk _kueri_ menggunakan OpenAI Embedding API. Kemudian, hitung _kesamaan kosinus_ antara vektor kueri dan setiap vektor dalam Indeks Embedding. Ingat, Indeks Embedding memiliki satu vektor untuk setiap segmen teks transkrip YouTube. Terakhir, urutkan hasil berdasarkan kesamaan kosinus. Segmen teks dengan nilai kesamaan kosinus tertinggi adalah yang paling mirip dengan kueri.

Dari sudut pandang matematika, kesamaan kosinus mengukur kosinus sudut antara dua vektor yang diproyeksikan dalam ruang multidimensi. Pengukuran ini bermanfaat karena dua dokumen yang berjauhan menurut jarak Euclidean akibat ukurannya mungkin tetap memiliki sudut yang lebih kecil di antara keduanya, sehingga kesamaan kosinusnya lebih tinggi. Untuk informasi lebih lanjut tentang persamaan kesamaan kosinus, lihat [Kesamaan kosinus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Membangun aplikasi penelusuran pertama Anda

Selanjutnya, kita akan belajar membangun aplikasi penelusuran menggunakan embedding. Aplikasi penelusuran ini memungkinkan para pelajar mencari video dengan mengetikkan pertanyaan. Aplikasi tersebut akan menampilkan daftar video yang relevan dengan pertanyaan. Aplikasi ini juga akan memberikan tautan ke bagian video yang memuat jawaban atas pertanyaan tersebut.

Gunakan Python 3.12 atau yang lebih baru untuk solusi ini; Python 3.14.11 direkomendasikan untuk lingkungan baru. Ikuti [panduan penyiapan lokal](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) di Windows, macOS, atau Linux, lalu instal persyaratan pelajaran ini dalam lingkungan terpisah.

## Tugas - membangun aplikasi penelusuran untuk membantu para pelajar

Kita telah memperkenalkan perusahaan rintisan kami di awal pelajaran ini. Kini saatnya membantu para pelajar membangun aplikasi penelusuran untuk tugas penilaian mereka.

Dalam tugas ini, Anda akan membuat Azure OpenAI Services yang akan digunakan untuk membangun aplikasi penelusuran. Anda akan membuat Azure OpenAI Services berikut. Anda memerlukan langganan Azure untuk menyelesaikan tugas ini.

### Mulai Azure Cloud Shell

1. Masuk ke [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Pilih ikon Cloud Shell di sudut kanan atas portal Azure.
3. Pilih **Bash** sebagai jenis lingkungan.

#### Buat grup sumber daya

> Untuk petunjuk ini, kita menggunakan grup sumber daya bernama "semantic-video-search" di US Timur.
> Anda dapat mengubah nama grup sumber daya, tetapi jika mengubah lokasi sumber daya,
> periksa [tabel ketersediaan model](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Buat sumber daya Azure OpenAI Service

Dari Azure Cloud Shell, jalankan perintah berikut untuk membuat sumber daya Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Dapatkan endpoint dan kunci untuk digunakan dalam aplikasi ini

Dari Azure Cloud Shell, jalankan perintah berikut untuk mendapatkan endpoint dan kunci bagi sumber daya Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Terapkan model OpenAI Embedding

Dari Azure Cloud Shell, jalankan perintah berikut untuk menerapkan model OpenAI Embedding.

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

## Solusi

Buka [notebook solusi](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) di GitHub Codespaces dan ikuti petunjuk dalam Jupyter Notebook.

Saat menjalankan notebook, Anda akan diminta memasukkan kueri. Kotak inputnya akan terlihat seperti ini:

![Kotak input bagi pengguna untuk memasukkan kueri](../../../translated_images/id/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, kunjungi [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Lanjutkan ke Pelajaran 9, tempat kita akan membahas cara [membangun aplikasi pembuatan gambar](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->