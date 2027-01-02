# Membangun Aplikasi Pencarian

[![Pengantar AI Generatif dan Model Bahasa Besar](../../../translated_images/id/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Klik gambar di atas untuk menonton video pelajaran ini_

LLM bukan hanya tentang chatbot dan pembuatan teks. Anda juga dapat membangun aplikasi pencarian menggunakan embedding. Embedding adalah representasi numerik data yang juga dikenal sebagai vektor, dan dapat digunakan untuk pencarian semantik data.

Dalam pelajaran ini, Anda akan membangun aplikasi pencarian untuk organisasi rintisan pendidikan kami. Organisasi kami adalah organisasi nirlaba yang menyediakan pendidikan gratis bagi siswa di negara berkembang. Organisasi kami memiliki banyak video YouTube yang dapat digunakan siswa untuk belajar tentang AI. Organisasi kami ingin membangun aplikasi pencarian yang memungkinkan siswa mencari video YouTube dengan mengetikkan pertanyaan.

Misalnya, siswa mungkin mengetikkan 'Apa itu Jupyter Notebook?' atau 'Apa itu Azure ML', lalu aplikasi pencarian akan menampilkan daftar video YouTube yang relevan dengan pertanyaan tersebut. Lebih baik lagi, aplikasi pencarian akan memberikan tautan ke bagian video yang berisi jawaban atas pertanyaan itu.

## Pengantar

Dalam pelajaran ini, kita akan membahas:

- Pencarian semantik vs. pencarian kata kunci.
- Apa itu embedding teks.
- Membuat indeks embedding teks.
- Menelusuri indeks embedding teks.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Membedakan pencarian semantik dengan pencarian kata kunci.
- Menjelaskan apa itu embedding teks.
- Membuat aplikasi yang menggunakan embedding untuk mencari data.

## Mengapa membangun aplikasi pencarian?

Membuat aplikasi pencarian akan membantu Anda memahami cara menggunakan embedding untuk mencari data. Anda juga akan mempelajari cara membangun aplikasi pencarian yang dapat digunakan siswa untuk menemukan informasi dengan cepat.

Pelajaran ini menyertakan Indeks Embedding transkrip YouTube untuk kanal Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show adalah kanal YouTube yang mengajarkan AI dan machine learning. Indeks Embedding berisi embedding untuk setiap transkrip YouTube hingga Oktober 2023. Anda akan menggunakan Indeks Embedding untuk membangun aplikasi pencarian bagi organisasi kami. Aplikasi pencarian ini memberikan tautan ke bagian video yang berisi jawaban atas pertanyaan tersebut. Ini cara yang bagus bagi siswa untuk menemukan informasi yang mereka perlukan dengan cepat.

Berikut contoh kueri semantik untuk pertanyaan 'bisakah Anda menggunakan rstudio dengan azure ml?'. Perhatikan URL YouTube-nya; Anda akan melihat bahwa URL tersebut berisi stempel waktu yang membawa Anda ke bagian video yang berisi jawaban atas pertanyaan tersebut.

![Kueri semantik untuk pertanyaan "bisakah Anda menggunakan rstudio dengan Azure ML"](../../../translated_images/id/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Apa itu pencarian semantik?

Sekarang Anda mungkin bertanya-tanya, apa itu pencarian semantik? Pencarian semantik adalah teknik pencarian yang menggunakan semantik, atau makna, kata-kata dalam kueri untuk menampilkan hasil yang relevan.

Berikut contoh pencarian semantik. Misalnya, Anda ingin membeli mobil. Anda mungkin mencari 'mobil impian saya'; pencarian semantik memahami bahwa Anda tidak `dreaming` sedang mencari mimpi tentang mobil, melainkan ingin membeli mobil `ideal` impian Anda. Pencarian semantik memahami maksud Anda dan menampilkan hasil yang relevan. Alternatifnya adalah pencarian `keyword search` yang secara harfiah akan mencari mimpi tentang mobil dan sering kali menampilkan hasil yang tidak relevan.

## Apa itu embedding teks?

[Embedding teks](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) adalah teknik representasi teks yang digunakan dalam [pemrosesan bahasa alami](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embedding teks adalah representasi numerik semantik dari teks. Embedding digunakan untuk merepresentasikan data dengan cara yang mudah dipahami mesin. Ada banyak model untuk membuat embedding teks; dalam pelajaran ini, kita akan berfokus pada pembuatan embedding menggunakan Model Embedding OpenAI.

Berikut contohnya: bayangkan teks berikut berasal dari transkrip salah satu episode di kanal YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Kita akan mengirimkan teks tersebut ke OpenAI Embedding API, lalu API akan mengembalikan embedding berikut yang terdiri dari 1536 angka, atau yang disebut vektor. Setiap angka dalam vektor merepresentasikan aspek teks yang berbeda. Agar ringkas, berikut 10 angka pertama dalam vektor tersebut.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Bagaimana indeks embedding dibuat?

Indeks embedding untuk pelajaran ini dibuat dengan serangkaian skrip Python. Anda dapat menemukan skrip beserta petunjuknya di [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) di folder 'scripts` untuk pelajaran ini. Anda tidak perlu menjalankan skrip ini untuk menyelesaikan pelajaran karena Indeks Embedding telah disediakan untuk Anda.

Skrip tersebut melakukan operasi berikut:

1. Transkrip untuk setiap video YouTube dalam daftar putar [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) diunduh.
2. Dengan menggunakan [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), nama pembicara diupayakan untuk diekstrak dari 3 menit pertama transkrip YouTube. Nama pembicara untuk setiap video disimpan dalam Indeks Embedding bernama `embedding_index_3m.json`.
3. Teks transkrip kemudian dibagi menjadi segmen teks berdurasi **3 menit**. Segmen tersebut mencakup sekitar 20 kata yang tumpang tindih dengan segmen berikutnya untuk memastikan embedding segmen tidak terpotong dan memberikan konteks pencarian yang lebih baik.
4. Setiap segmen teks kemudian dikirim ke OpenAI Chat API untuk diringkas menjadi 60 kata. Ringkasannya juga disimpan dalam Indeks Embedding `embedding_index_3m.json`.
5. Terakhir, teks segmen dikirim ke OpenAI Embedding API. Embedding API mengembalikan vektor berisi 1536 angka yang merepresentasikan makna semantik segmen tersebut. Segmen beserta vektor OpenAI Embedding disimpan dalam Indeks Embedding `embedding_index_3m.json`.

### Basis Data Vektor

Agar pelajaran ini sederhana, Indeks Embedding disimpan dalam file JSON bernama `embedding_index_3m.json` dan dimuat ke dalam DataFrame Pandas. Namun, dalam penggunaan produksi, Indeks Embedding akan disimpan dalam basis data vektor seperti [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), dan masih banyak lagi.

## Memahami kemiripan kosinus

Kita telah mempelajari embedding teks. Langkah berikutnya adalah mempelajari cara menggunakan embedding teks untuk mencari data, khususnya menemukan embedding yang paling mirip dengan kueri tertentu menggunakan kemiripan kosinus.

### Apa itu kemiripan kosinus?

Kemiripan kosinus adalah ukuran kemiripan antara dua vektor. Anda mungkin juga mendengarnya disebut `nearest neighbor search`. Untuk melakukan pencarian kemiripan kosinus, Anda perlu membuat _vektor_ dari teks _kueri_ menggunakan OpenAI Embedding API. Lalu hitung _kemiripan kosinus_ antara vektor kueri dan setiap vektor dalam Indeks Embedding. Ingat, Indeks Embedding memiliki satu vektor untuk setiap segmen teks transkrip YouTube. Terakhir, urutkan hasil berdasarkan kemiripan kosinus; segmen teks dengan kemiripan kosinus tertinggi adalah yang paling mirip dengan kueri.

Dari sudut pandang matematika, kemiripan kosinus mengukur kosinus sudut antara dua vektor yang diproyeksikan dalam ruang multidimensi. Pengukuran ini bermanfaat karena jika dua dokumen berjauhan berdasarkan jarak Euclidean karena ukurannya, keduanya mungkin tetap memiliki sudut yang lebih kecil di antara keduanya sehingga kemiripan kosinusnya lebih tinggi. Untuk informasi lebih lanjut tentang persamaan kemiripan kosinus, lihat [Kemiripan kosinus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Membangun aplikasi pencarian pertama Anda

Selanjutnya, kita akan mempelajari cara membangun aplikasi pencarian menggunakan embedding. Aplikasi pencarian ini memungkinkan siswa mencari video dengan mengetikkan pertanyaan. Aplikasi tersebut akan menampilkan daftar video yang relevan dengan pertanyaan. Aplikasi pencarian juga akan memberikan tautan ke bagian video yang berisi jawaban atas pertanyaan tersebut.

Gunakan Python 3.12 atau yang lebih baru untuk solusi ini; Python 3.14.11 direkomendasikan untuk lingkungan baru. Ikuti [panduan penyiapan lokal](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) di Windows, macOS, atau Linux, lalu instal persyaratan pelajaran ini di lingkungan terpisah.

## Tugas - membangun aplikasi pencarian agar siswa dapat

Kita memperkenalkan organisasi rintisan kami di awal pelajaran ini. Sekarang saatnya membantu siswa membangun aplikasi pencarian untuk penilaian mereka.

Dalam tugas ini, Anda akan membuat Azure OpenAI Services yang akan digunakan untuk membangun aplikasi pencarian. Anda akan membuat Azure OpenAI Services berikut. Anda memerlukan langganan Azure untuk menyelesaikan tugas ini.

### Mulai Azure Cloud Shell

1. Masuk ke [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Pilih ikon Cloud Shell di sudut kanan atas portal Azure.
3. Pilih **Bash** sebagai jenis lingkungan.

#### Membuat grup sumber daya

> Dalam petunjuk ini, kita menggunakan grup sumber daya bernama "semantic-video-search" di East US.
> Anda dapat mengubah nama grup sumber daya, tetapi saat mengubah lokasi sumber daya,
> periksa [tabel ketersediaan model](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Membuat sumber daya Azure OpenAI Service

Dari Azure Cloud Shell, jalankan perintah berikut untuk membuat sumber daya Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Mendapatkan endpoint dan kunci untuk digunakan dalam aplikasi ini

Dari Azure Cloud Shell, jalankan perintah berikut untuk mendapatkan endpoint dan kunci bagi sumber daya Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Menerapkan model OpenAI Embedding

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

Buka [notebook solusi](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) di GitHub Codespaces dan ikuti petunjuk di Jupyter Notebook.

Saat menjalankan notebook, Anda akan diminta memasukkan kueri. Kotak input akan terlihat seperti ini:

![Kotak input bagi pengguna untuk memasukkan kueri](../../../translated_images/id/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Lanjutkan ke Pelajaran 9, tempat kita akan membahas cara [membangun aplikasi pembuatan gambar](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->