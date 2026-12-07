# Membangun Aplikasi Pencarian

[![Pengantar AI Generatif dan Model Bahasa Besar](../../../translated_images/id/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Klik gambar di atas untuk menonton video pelajaran ini_

LLM lebih dari sekadar chatbot dan pembuatan teks. Kita juga dapat membangun aplikasi pencarian menggunakan Embedding. Embedding adalah representasi numerik dari data yang juga dikenal sebagai vektor, dan dapat digunakan untuk pencarian semantik data.

Dalam pelajaran ini, Anda akan membangun aplikasi pencarian untuk startup pendidikan kami. Startup kami adalah organisasi nirlaba yang menyediakan pendidikan gratis bagi siswa di negara berkembang. Startup kami memiliki banyak video YouTube yang dapat digunakan siswa untuk belajar tentang AI. Startup kami ingin membangun aplikasi pencarian yang memungkinkan siswa mencari video YouTube dengan mengetikkan pertanyaan.

Misalnya, siswa dapat mengetik 'Apa itu Jupyter Notebooks?' atau 'Apa itu Azure ML' dan aplikasi pencarian akan menampilkan daftar video YouTube yang relevan dengan pertanyaan tersebut. Lebih baik lagi, aplikasi pencarian akan menampilkan tautan ke bagian video tempat jawaban atas pertanyaan tersebut berada.

## Pengantar

Dalam pelajaran ini, kita akan membahas:

- Pencarian semantik vs kata kunci.
- Apa itu Embedding Teks.
- Membuat Indeks Embedding Teks.
- Mencari dalam Indeks Embedding Teks.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Membedakan pencarian semantik dan pencarian kata kunci.
- Menjelaskan apa itu Embedding Teks.
- Membuat aplikasi menggunakan Embedding untuk mencari data.

## Mengapa membangun aplikasi pencarian?

Membuat aplikasi pencarian akan membantu Anda memahami cara menggunakan Embedding untuk mencari data. Anda juga akan belajar cara membangun aplikasi pencarian yang dapat digunakan siswa untuk menemukan informasi dengan cepat.

Pelajaran ini mencakup Indeks Embedding transkrip YouTube dari kanal YouTube Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). AI Show adalah kanal YouTube yang mengajari Anda tentang AI dan pembelajaran mesin. Indeks Embedding berisi Embedding untuk setiap transkrip YouTube hingga Oktober 2023. Anda akan menggunakan Indeks Embedding untuk membangun aplikasi pencarian bagi startup kami. Aplikasi pencarian menampilkan tautan ke bagian video tempat jawaban atas pertanyaan tersebut berada. Ini adalah cara yang bagus bagi siswa untuk menemukan informasi yang mereka butuhkan dengan cepat.

Berikut adalah contoh kueri semantik untuk pertanyaan 'bisakah Anda menggunakan rstudio dengan azure ml?'. Perhatikan URL YouTube-nya, Anda akan melihat URL tersebut berisi stempel waktu yang membawa Anda ke bagian video tempat jawaban atas pertanyaan tersebut berada.

![Kueri semantik untuk pertanyaan "bisakah Anda menggunakan rstudio dengan Azure ML"](../../../translated_images/id/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Apa itu pencarian semantik?

Anda mungkin bertanya-tanya, apa itu pencarian semantik? Pencarian semantik adalah teknik pencarian yang menggunakan semantik, atau makna, kata-kata dalam kueri untuk menampilkan hasil yang relevan.

Berikut adalah contoh pencarian semantik. Misalkan Anda ingin membeli mobil, Anda mungkin mencari 'mobil impian saya', pencarian semantik memahami bahwa Anda tidak `dreaming` tentang sebuah mobil, melainkan Anda ingin membeli mobil `ideal` Anda. Pencarian semantik memahami maksud Anda dan menampilkan hasil yang relevan. Alternatifnya adalah `keyword search` yang akan mencari secara harfiah tentang mimpi mengenai mobil dan sering kali menampilkan hasil yang tidak relevan.

## Apa itu Embedding Teks?

[Embedding teks](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) adalah teknik representasi teks yang digunakan dalam [pemrosesan bahasa alami](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embedding teks adalah representasi numerik semantik dari teks. Embedding digunakan untuk merepresentasikan data dengan cara yang mudah dipahami oleh mesin. Ada banyak model untuk membuat embedding teks. Dalam pelajaran ini, kita akan berfokus pada pembuatan embedding menggunakan Model Embedding OpenAI.

Berikut contohnya, bayangkan teks berikut ada dalam transkrip salah satu episode di kanal YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Kita akan mengirim teks tersebut ke API Embedding OpenAI dan API itu akan mengembalikan embedding yang terdiri dari 1536 angka, alias sebuah vektor. Setiap angka dalam vektor mewakili aspek teks yang berbeda. Agar ringkas, berikut adalah 10 angka pertama dalam vektor.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Bagaimana indeks Embedding dibuat?

Indeks Embedding untuk pelajaran ini dibuat dengan serangkaian skrip Python. Anda akan menemukan skrip beserta petunjuknya di [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) dalam folder 'scripts` untuk pelajaran ini. Anda tidak perlu menjalankan skrip ini untuk menyelesaikan pelajaran ini karena Indeks Embedding telah disediakan untuk Anda.

Skrip tersebut melakukan operasi berikut:

1. Transkrip setiap video YouTube dalam daftar putar [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) diunduh.
2. Dengan menggunakan [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), dilakukan upaya untuk mengekstrak nama pembicara dari 3 menit pertama transkrip YouTube. Nama pembicara untuk setiap video disimpan dalam Indeks Embedding bernama `embedding_index_3m.json`.
3. Teks transkrip kemudian dibagi menjadi **segmen teks berdurasi 3 menit**. Segmen ini menyertakan sekitar 20 kata yang tumpang tindih dari segmen berikutnya untuk memastikan Embedding segmen tidak terpotong dan memberikan konteks pencarian yang lebih baik.
4. Setiap segmen teks kemudian dikirim ke API Chat OpenAI untuk meringkas teks menjadi 60 kata. Ringkasan tersebut juga disimpan dalam Indeks Embedding `embedding_index_3m.json`.
5. Terakhir, teks segmen dikirim ke API Embedding OpenAI. API Embedding mengembalikan vektor berisi 1536 angka yang merepresentasikan makna semantik segmen tersebut. Segmen beserta vektor Embedding OpenAI disimpan dalam Indeks Embedding `embedding_index_3m.json`.

### Basis Data Vektor

Agar pelajaran ini sederhana, Indeks Embedding disimpan dalam file JSON bernama `embedding_index_3m.json` dan dimuat ke dalam DataFrame Pandas. Namun, dalam lingkungan produksi, Indeks Embedding akan disimpan dalam basis data vektor seperti [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), dan beberapa lainnya.

## Memahami kemiripan kosinus

Kita telah mempelajari embedding teks, langkah selanjutnya adalah mempelajari cara menggunakan embedding teks untuk mencari data, khususnya menemukan embedding yang paling mirip dengan kueri tertentu menggunakan kemiripan kosinus.

### Apa itu kemiripan kosinus?

Kemiripan kosinus adalah ukuran kemiripan antara dua vektor. Anda juga akan mendengar istilah `nearest neighbor search` untuk menyebutnya. Untuk melakukan pencarian kemiripan kosinus, Anda perlu _mengubah_ teks _kueri_ menjadi vektor menggunakan API Embedding OpenAI. Kemudian hitung _kemiripan kosinus_ antara vektor kueri dan setiap vektor dalam Indeks Embedding. Ingat, Indeks Embedding memiliki vektor untuk setiap segmen teks transkrip YouTube. Terakhir, urutkan hasil berdasarkan kemiripan kosinus. Segmen teks dengan kemiripan kosinus tertinggi adalah yang paling mirip dengan kueri.

Dari sudut pandang matematika, kemiripan kosinus mengukur kosinus sudut antara dua vektor yang diproyeksikan dalam ruang multidimensi. Pengukuran ini bermanfaat karena jika dua dokumen berjauhan menurut jarak Euclidean akibat ukurannya, keduanya mungkin tetap memiliki sudut yang lebih kecil di antaranya dan oleh karena itu kemiripan kosinus yang lebih tinggi. Untuk informasi lebih lanjut tentang persamaan kemiripan kosinus, lihat [Kemiripan kosinus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Membangun aplikasi pencarian pertama Anda

Selanjutnya, kita akan belajar cara membangun aplikasi pencarian menggunakan Embedding. Aplikasi pencarian ini memungkinkan siswa mencari video dengan mengetikkan pertanyaan. Aplikasi pencarian akan menampilkan daftar video yang relevan dengan pertanyaan tersebut. Aplikasi pencarian juga akan menampilkan tautan ke bagian video tempat jawaban atas pertanyaan tersebut berada.

Solusi ini dibangun dan diuji di Windows 11, macOS, dan Ubuntu 22.04 menggunakan Python 3.10 atau yang lebih baru. Anda dapat mengunduh Python dari [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Tugas - membangun aplikasi pencarian untuk membantu siswa

Kita memperkenalkan startup kita di awal pelajaran ini. Sekarang saatnya membantu siswa membangun aplikasi pencarian untuk penilaian mereka.

Dalam tugas ini, Anda akan membuat Azure OpenAI Services yang akan digunakan untuk membangun aplikasi pencarian. Anda akan membuat Azure OpenAI Services berikut. Anda memerlukan langganan Azure untuk menyelesaikan tugas ini.

### Mulai Azure Cloud Shell

1. Masuk ke [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Pilih ikon Cloud Shell di pojok kanan atas portal Azure.
3. Pilih **Bash** untuk jenis lingkungan.

#### Buat grup sumber daya

> Untuk petunjuk ini, kita menggunakan grup sumber daya bernama "semantic-video-search" di East US.
> Anda dapat mengubah nama grup sumber daya, tetapi saat mengubah lokasi sumber daya,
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

#### Dapatkan endpoint dan kunci untuk digunakan di aplikasi ini

Dari Azure Cloud Shell, jalankan perintah berikut untuk mendapatkan endpoint dan kunci bagi sumber daya Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Deploy model Embedding OpenAI

Dari Azure Cloud Shell, jalankan perintah berikut untuk melakukan deployment model Embedding OpenAI.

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

Saat menjalankan notebook, Anda akan diminta memasukkan kueri. Kotak input akan terlihat seperti ini:

![Kotak input untuk memasukkan kueri](../../../translated_images/id/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, kunjungi [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif Anda!

Lanjutkan ke Pelajaran 9, tempat kita akan membahas cara [membangun aplikasi pembuatan gambar](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->