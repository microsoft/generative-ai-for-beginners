# Memilih & Mengonfigurasi Penyedia LLM 🔑

Tugas **dapat** juga disiapkan agar bekerja dengan satu atau beberapa deployment Large Language Model (LLM) melalui penyedia layanan yang didukung seperti OpenAI, Azure, atau Hugging Face. Layanan ini menyediakan _endpoint yang dihosting_ (API) yang dapat kita akses secara terprogram dengan kredensial yang tepat (kunci API atau token). Dalam kursus ini, kita membahas penyedia berikut:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) dengan beragam model, termasuk seri GPT inti.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) untuk model OpenAI dengan fokus pada kesiapan perusahaan
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model dari OpenAI, Meta, Mistral, Cohere, Microsoft, dan lainnya, dengan autentikasi Microsoft Entra ID atau kunci API sumber daya sesuai dukungan endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) untuk model sumber terbuka dan server inferensi
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) atau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) untuk inferensi di perangkat setelah unduhan awal, dengan pemeriksaan dukungan/runtime model terpisah

**Anda perlu menggunakan akun sendiri untuk latihan ini**. Tugas bersifat opsional, jadi Anda dapat memilih untuk menyiapkan satu, semua, atau tidak satu pun penyedia berdasarkan minat Anda. Berikut beberapa panduan pendaftaran:

| Pendaftaran | Biaya | Kunci API | Playground | Komentar |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Harga](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Berbasis proyek](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Tanpa kode, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Tersedia beberapa model |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Harga](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Panduan memulai SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Panduan memulai Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Harus mengajukan akses terlebih dahulu](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Harga](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Penyiapan proyek](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Memerlukan langganan Azure; periksa biaya/alat model, kelayakan uji coba, dan kuota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Harga](https://huggingface.co/pricing) | [Token Akses](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat memiliki model terbatas](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Berjalan di perangkat Anda; perangkat keras/dan penyimpanan diperlukan | Tidak diperlukan | [CLI lokal](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Pratinjau; inferensi luring setelah unduhan, tidak setara dengan API cloud |
| | | | | |

Ikuti petunjuk di bawah untuk _mengonfigurasi_ repositori ini agar dapat digunakan dengan berbagai penyedia. Tugas yang memerlukan penyedia tertentu akan memiliki salah satu tag berikut pada nama filenya:

- `aoai` - memerlukan endpoint dan kunci Azure OpenAI
- `oai` - memerlukan endpoint dan kunci OpenAI
- `hf` - memerlukan token Hugging Face
- `githubmodels` - prefiks nama berkas lama; contoh ini menggunakan Microsoft Foundry Models. Sebagian besar memerlukan kunci; skrip resep Python mandiri Lesson 06 juga mendukung Entra ID.

Anda dapat mengonfigurasi satu, tidak satu pun, atau semua penyedia. Tugas terkait hanya akan mengalami kesalahan jika kredensial tidak tersedia.

## Tinjauan siklus hidup model

Sebelum melakukan deployment, periksa apakah model pilihan Anda akan tetap tersedia selama waktu yang diperlukan. **Penghentian dukungan** dapat menghalangi pelajar baru untuk melakukan deployment model meskipun deployment yang sudah ada masih berfungsi; **penghentian** menghentikan inferensi. Tinjauan ini diperiksa pada **11 Desember 2026** untuk periode pembelajaran yang berakhir pada **11 Juni 2027**.

Pilihan di bawah ini menggunakan informasi yang dipublikasikan saat ini, bukan jaminan bahwa penyedia tidak akan membuat pengumuman baru. Azure dan OpenAI langsung memiliki jadwal yang berbeda. Periksa **versi**, layanan hosting, wilayah, dan jenis deployment (cara Azure melayani dan menagih model Anda), alih-alih hanya mengandalkan nama model.

| Contoh jalur | Pilihan atau batasan yang ada | Hasil tinjauan |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, versi `2026-09-22` | **Jendela siklus hidup sesuai kebijakan normal didukung; pemeriksaan teks langsung terbatas berhasil.** Peluncuran GA terverifikasinya pada **22 September 2026** ditambah kebijakan Azure selama dua belas bulan menghasilkan **batas penghentian dukungan berdasarkan kebijakan pada 22 September 2027**. Secara terpisah, penghentian terjadwal adalah pada **11 Maret 2028**, sebagaimana dikonfirmasi oleh jadwal dan Models API. Keduanya berada setelah batas akhir tinjauan; tanggal siklus hidup tidak memvalidasi seluruh lab. Lihat cakupan pemeriksaan singkat di bawah. |
| Latihan temperature, pelajaran 04/06 | `gpt-6-luna` hingga Chat Completions | Tetapkan `reasoning_effort="none"` dan gunakan `max_completion_tokens`. Kontrol sampling tetap menjadi bagian latihan; ini bukan aturan umum untuk semua model penalaran. |
| Teks OpenAI langsung, Responses API | `gpt-6-luna` | Aktif tanpa penutupan yang diumumkan dalam jadwal yang diperiksa; hal ini saja **tidak menjamin enam bulan tanpa penghentian dukungan**. OpenAI langsung `gpt-5-mini` akan dihentikan pada **11 Desember 2026**, berbeda dengan jadwal Azure. |
| Embedding Azure, termasuk pelajaran 20 | `text-embedding-3-small`, versi `1` | Saat ini GA; penghentian terjadwal pada **9 Februari 2028** mendukung periode inferensi untuk langganan yang melakukan deployment saat memenuhi syarat. **Ketersediaan bagi langganan baru sepanjang periode pembelajaran belum terverifikasi.** Tanggal penghentian yang diperpanjang tidak memperpanjang akses pelanggan baru. Gunakan satu deployment dan dimensi yang cocok untuk dokumen dan kueri; bangun ulang setiap vektor tersimpan dan indeks saat mengganti model. |
| Pembuatan gambar, pelajaran 09 | Python/TypeScript: `gpt-image-2.5-flare` melalui Images API v1 | **Terblokir untuk periode siklus hidup yang ketat; hanya migrasi luring.** Jadwal Azure mencantumkan versi `2026-09-09` dan penghentian pada **9 September 2027**, sedangkan referensi API mencantumkan snapshot `2026-09-08`; keduanya tidak dapat dipertukarkan. Tidak ada entri Flare yang ditemukan di katalog regional sumber daya yang diperiksa. OpenAI langsung mencantumkan snapshot `gpt-image-2.5-flare-2026-09-08` tanpa penghentian yang diumumkan, tetapi model gambar hanya memiliki pemberitahuan penghentian minimum tiga bulan. Jalur SDK .NET belum divalidasi. |
| Pelatihan SFT, pelajaran 18 | Latihan yang sudah ada `gpt-4.1-mini` latihan | **Terblokir.** Fine-tuning mandiri OpenAI langsung ditutup pada **15 Desember 2026**. Azure mencantumkan penghentian pelatihan paling cepat pada **14 April 2027** (untuk pelanggan yang sudah ada) dan penghentian deployment yang telah di-fine-tune pada **14 Oktober 2027**; jaminan tersebut berbeda. Model khusus inferensi bukan pengganti SFT. |
| Pembuatan teks Mistral, pelajaran 20 | Latihan Mistral Small yang sudah ada/Large | **Terblokir.** `mistral-small-2503` sudah tidak digunakan lagi dan dihentikan pada **15 Februari 2027**. `Mistral-Large-3` masih dalam pratinjau tanpa tanggal penghentian yang dipublikasikan. Pengganti Small yang disarankan menggunakan komputasi terkelola dan belum terverifikasi sebagai pengganti langsung. |
| Inferensi terhosting Meta, pelajaran 21 | Penawaran Llama 3.3 yang sudah ada/4 | **Terblokir.** Penawaran terhosting ini dihentikan pada **3 Februari 2027**. Mengganti Meta dengan penerbit lain akan mengubah tujuan pelajaran. |
| Contoh katalog terhosting lainnya | keluarga Phi-4; embedding Cohere v3 | **Bukan alternatif untuk periode ini.** Penawaran Phi-4 terhosting dihentikan pada **17 Januari 2027**; Penawaran embedding Cohere v3 dihentikan pada **15 Februari 2027**. Tanggal ini tidak berlaku untuk bobot yang diunduh secara lokal. |
| Model yang diunduh/tokenizer, pelajaran 19 dan bagian lokal pelajaran 20/21 | Bobot lokal dan berkas tokenizer | Penghentian penawaran terhosting **tidak** menghentikan unduhan ini. Verifikasi lisensi, perangkat keras, dan runtime lokal secara terpisah; ketersediaan unduhan yang berlanjut tidak disertifikasi di sini. |
| Diagnostik Foundry Local, pelajaran 19 | CLI `0.14.0`, yang di-cache `Phi-4-mini-instruct-generic-cpu:5` | Permintaan teks melalui CLI dan OpenAI SDK menghasilkan respons tidak kosong. **Persetujuan dukungan enam bulan tetap terblokir:** CLI/REST API masih dalam pratinjau dan dokumentasinya mengizinkan perubahan yang dapat merusak kompatibilitas tanpa pemberitahuan. Ini adalah bukti jalur teks saat ini, bukan jaminan siklus hidup atau validasi seluruh pelajaran. |

Sebagai perbandingan, Azure `gpt-5-mini` versi `2025-08-07` saat ini GA dengan
penghentian inferensi terjadwal pada **13 Juli 2027**. Tanggal tersebut setelah batas akhir,
tetapi tidak menetapkan kapan penghentian dukungan bagi pelanggan baru dimulai. OpenAI langsung
mengumumkan penghentian dukungan untuk `gpt-5-mini` / `gpt-5-mini-2025-08-07` pada **11 Juni 2026**
dan mencantumkan penutupan pada **11 Desember 2026**. Kedua jadwal tersebut tidak dapat saling menggantikan
dengan yang lain. Model serbaguna OpenAI yang aktif memiliki pemberitahuan penghentian minimum enam bulan, dengan tunduk pada pengecualian kepatuhan
keselamatan; ini bukan jaminan/bahwa penghentian dukungan tidak akan diumumkan.
Pemeriksaan awal hanya-baca tidak menemukan deployment model. Setelah persetujuan terpisah,

7 permintaan teks dan 4 permintaan embedding berhasil
**dalam pemeriksaan langsung terbatas menggunakan deployment** Azure
sementara dan `gpt-6-luna` sementara. Sebuah `text-embedding-3-small` pemeriksaan singkat **adalah** pengujian kecil dengan batas waktu untuk perilaku terpilih, bukan pelaksanaan pelajaran secara lengkap. Kedua
deployment sementara dihapus setelah pengujian.
Pemeriksaan ini menguji resep Lesson 06 tanpa kunci, helper Lesson 04 terpilih, perbandingan embedding Lesson 08, dan probe API fungsi chat berukuran kecil.

Pemeriksaan tersebut menguji helper Lesson 04 terpilih, perbandingan embedding Lesson 08, serta probe API fungsi chat berukuran kecil.
dan probe API fungsi chat berukuran kecil./Pemeriksaan itu
tidak **memvalidasi semua jalur dalam sebuah contoh, seluruh notebook,** contoh TypeScript, atau keseluruhan kursus. Pemeriksaan helper notebook menggunakan klien Entra ID
yang disediakan oleh pelari pengujian, bukan sel penyiapan berbasis kunci. Penyiapan berbasis kunci
tetap tidak kompatibel dengan sumber daya yang menonaktifkan kunci API, kecuali jika diadaptasi secara terpisah. Jaga kerahasiaan detail akun, sumber daya, dan endpoint yang sebenarnya saat membagikan
hasil.
Gunakan
jadwal penghentian Foundry

kebijakan siklus hidup [, dan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [penghentian dukungan OpenAI langsung](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)secara bersamaan. Kebijakan standar Azure memulai penghentian dukungan pada bulan ke-12 dan penghentian layanan pada bulan ke-18, dengan pengecualian khusus penerbit. Jangan menghitung tanggal pasti penghentian dukungan dari string versi model atau berasumsi bahwa tanggal penghentian yang diperpanjang memperluas akses pelanggan baru. [Untuk Azure Luna,](https://developers.openai.com/api/docs/deprecations) pengumuman peluncuran GA resmi

menetapkan [22 September 2026](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) secara terpisah dari string versi. Menambahkan dua belas bulan sesuai kebijakan menghasilkan **22 September 2027** Ini adalah batas berdasarkan kebijakan, bukan tanggal penghentian dukungan khusus model yang dipublikasikan secara terpisah. Pertahankan tanggal penghentian terjadwal **11 Maret 2028**. secara terpisah, alih-alih menghitungnya ulang. Komitmen berdasarkan kebijakan normal merupakan bukti perencanaan yang memadai untuk tinjauan ini; komitmen tersebut tidak menghilangkan keterbatasan kapasitas regional atau penghentian luar biasa yang didorong oleh keamanan. **Azure menetapkan pelanggan yang sudah ada pada tingkat** langganan dan versi model yang persis

: langganan tersebut harus sudah melakukan deployment versi itu sebelumnya. Langganan baru dalam tenant yang sama tidak mewarisi akses. Hal ini penting untuk embedding: melakukan deployment versi yang saat ini memenuhi syarat mendukung penggunaan berkelanjutan hingga tanggal penghentian terjadwal, tetapi tidak menetapkan kapan langganan baru milik pelajar di masa mendatang dapat mulai melakukan deployment. **Periksa deployment Anda** Periksa

• **dan setiap SKU melalui**: Models API `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` . `deprecationDate` Pemetaan API kebijakan siklus hidup lengkap [secara eksplisit mendefinisikan](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)sebagai GA, [sebagai tidak digunakan lagi tetapi masih melayani pelanggan yang sudah ada, dan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) sebagai dihentikan. Baca status dan tanggal secara bersamaan: `GenerallyAvailable` adalah batas penghentian inferensi, bukan awal penghentian dukungan bagi pelanggan baru. Bandingkan dengan jadwal terkini dan bedakan tanggal yang dipublikasikan, batas berdasarkan kebijakan, dan tanggal yang belum dipastikan. `Deprecating` Periksa permintaan `Deprecated` Pastikan dukungan Responses, `deprecation.inference` parameter penalaran dan sampling
• **, serta**: panduan migrasi GPT-6 [. Contoh singkat kami yang dibatasi token menonaktifkan penalaran agar anggaran kecil dapat menghasilkan teks yang terlihat. Jangan mengganti](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [dengan](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)Coba contoh kecil [Uji prompt representatif, pemanggilan fungsi, embedding, dan keluaran gambar pada deployment Anda sendiri sebelum menjalankan seluruh pelajaran. Pengujian sintaks lokal atau permintaan tiruan tidak dapat membuktikan ketersediaan layanan, kualitas jawaban, atau biaya. Kartu model](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)GPT-6 Luna `max_tokens` menyebutnya sebagai opsi hemat biaya; periksa harga dan kuota sebenarnya dari penyedia Anda. `max_output_tokens`.
• **Jaga kerahasiaan konfigurasi**: Simpan kunci dan endpoint sebenarnya hanya di berkas terabaikan Anda [. Bagikan placeholder dalam kode sumber, tangkapan layar, dan keluaran notebook. Periksa ulang tanggal siklus hidup sebelum setiap pelaksanaan kursus dan pantau pemberitahuan penyedia.](https://developers.openai.com/api/docs/models/gpt-6-luna) Buat
• **berkas**: tambahkan `.env`ini

## Buat `.env` berkas

Kami mengasumsikan Anda telah membaca panduan di atas, mendaftar pada penyedia terkait, dan memperoleh kredensial autentikasi yang diperlukan (API_KEY atau token). Untuk Azure OpenAI, kami mengasumsikan Anda juga memiliki deployment Azure OpenAI Service yang valid (endpoint) dengan setidaknya satu model GPT yang di-deploy untuk penyelesaian chat.

Langkah berikutnya adalah mengonfigurasi **variabel lingkungan lokal** Anda sebagai berikut:

1. Cari di folder root sebuah file `.env.copy` yang isinya seharusnya seperti ini:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Salin file tersebut ke `.env` menggunakan perintah di bawah ini. File ini _dikecualikan oleh gitignore_, sehingga rahasia tetap aman.

   ```bash
   cp .env.copy .env
   ```

3. Isi nilainya (ganti placeholder di sisi kanan `=`) seperti yang dijelaskan di bagian berikutnya.

4. (Opsi) Jika menggunakan GitHub Codespaces, Anda dapat menyimpan variabel lingkungan sebagai _rahasia Codespaces_ yang terkait dengan repositori ini. Dengan demikian, Anda tidak perlu menyiapkan file .env lokal. **Namun, perhatikan bahwa opsi ini hanya berfungsi jika Anda menggunakan GitHub Codespaces.** Anda tetap perlu menyiapkan file .env jika menggunakan Docker Desktop.

## Isi file `.env` tersebut

Mari kita lihat sekilas nama variabel untuk memahami artinya:

| Variabel  | Deskripsi  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ini adalah token akses pengguna yang Anda siapkan di profil |
| OPENAI_API_KEY | Ini adalah kunci otorisasi untuk menggunakan layanan pada endpoint OpenAI non-Azure |
| OPENAI_IMAGE_MODEL | Penggantian snapshot gambar opsional untuk skrip OpenAI langsung; tinjau siklus hidupnya secara terpisah dari Azure |
| AZURE_OPENAI_API_KEY | Ini adalah kunci otorisasi untuk menggunakan layanan tersebut |
| AZURE_OPENAI_ENDPOINT | Ini adalah endpoint yang di-deploy untuk sumber daya Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ini adalah endpoint deployment model _generasi teks_ tersebut |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ini adalah endpoint deployment model _embedding teks_ tersebut |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Ini adalah nama deployment terpisah untuk _generasi gambar_ yang digunakan oleh pelajaran 09 |
| AZURE_INFERENCE_ENDPOINT | Ini adalah endpoint dasar sumber daya Microsoft Foundry Anda (misalnya `https://<resource-name>.services.ai.azure.com`), yang digunakan untuk Microsoft Foundry Models. Contoh-contoh ini menambahkan `/openai/v1/` ke endpoint tersebut |
| AZURE_INFERENCE_CREDENTIAL | Kunci API sumber daya untuk contoh Microsoft Foundry berbasis kunci, hanya jika diizinkan |
| AZURE_INFERENCE_AUTH | Hanya contoh Python mandiri Pelajaran 06 yang membaca pengaturan opsional ini: `key` (default) atau `entra`. Pengaturan ini tidak mengubah notebook atau aplikasi lain. |
| AZURE_INFERENCE_CHAT_MODEL | Nama deployment untuk latihan suhu dan skrip resep mandiri Pelajaran 06 yang menggunakan `gpt-6-luna` dengan penalaran dinonaktifkan |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nama deployment untuk embedding pelajaran 20; gunakan model yang sama untuk dokumen dan kueri |
| | |

Catatan: Variabel deployment Azure OpenAI memisahkan model teks, embedding, dan gambar. Ikuti panduan model dan siklus hidup setiap tugas saat mengaturnya; deployment teks tidak dapat menghasilkan gambar.

## Konfigurasi Azure OpenAI: Dari Portal

> **Catatan:** Azure OpenAI Service kini menjadi bagian dari [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Sumber daya dan deployment masih ditampilkan di Azure Portal, tetapi pengelolaan model sehari-hari (deployment, playground, pemantauan) kini dilakukan di portal Foundry, bukan di "Azure OpenAI Studio" mandiri yang lama.

Nilai endpoint dan kunci Azure OpenAI dapat ditemukan di [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) jadi mari mulai dari sana.

1. Buka [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik opsi **Keys and Endpoint** di bilah sisi (menu di sebelah kiri).
1. Klik **Show Keys** - Anda akan melihat: KEY 1, KEY 2, dan Endpoint.
1. Gunakan nilai KEY 1 untuk AZURE_OPENAI_API_KEY
1. Gunakan nilai Endpoint untuk AZURE_OPENAI_ENDPOINT

Selanjutnya, kita memerlukan endpoint untuk model tertentu yang telah kita deploy.

1. Klik opsi **Model deployments** di bilah sisi (menu kiri) untuk sumber daya Azure OpenAI.
1. Pada halaman tujuan, klik **Go to Microsoft Foundry portal** (atau **Manage Deployments**, tergantung jenis sumber daya Anda)

Anda akan dibawa ke portal Microsoft Foundry, tempat kita akan menemukan nilai lainnya seperti dijelaskan di bawah ini.

## Konfigurasi Azure OpenAI: Dari portal Microsoft Foundry

1. Buka [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **dari sumber daya Anda** seperti dijelaskan di atas.
1. Klik tab **Deployments** tersebut (bilah sisi, kiri) untuk melihat model yang saat ini di-deploy.
1. Jika model yang Anda inginkan belum di-deploy, gunakan **Deploy model** untuk melakukan deployment dari [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Anda memerlukan model _generasi teks_ - gunakan **gpt-6-luna**, versi **2026-09-22**, setelah menyelesaikan pemeriksaan siklus hidup di atas.
1. Anda memerlukan model _embedding teks_ - kami merekomendasikan **text-embedding-3-small**

Sekarang perbarui variabel lingkungan agar sesuai dengan _nama deployment_ yang digunakan. Biasanya nama ini sama dengan nama model kecuali Anda mengubahnya secara eksplisit. Sebagai contoh, Anda mungkin memiliki:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Jangan lupa menyimpan file .env setelah selesai**. Anda sekarang dapat keluar dari file dan kembali ke petunjuk untuk menjalankan notebook.

## Konfigurasi OpenAI: Dari Profil

Kunci API OpenAI Anda dapat ditemukan di [akun OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)Anda. Jika belum memilikinya, Anda dapat mendaftar dan membuat kunci API. Setelah memiliki kunci, Anda dapat menggunakannya untuk mengisi `OPENAI_API_KEY` variabel dalam file `.env` tersebut.

## Konfigurasi Hugging Face: Dari Profil

Token Hugging Face Anda dapat ditemukan di profil Anda pada bagian [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Jangan memublikasikan atau membagikannya secara publik. Sebagai gantinya, buat token baru untuk digunakan dalam proyek ini dan salin ke file `.env` pada variabel `HUGGING_FACE_API_KEY` tersebut. _Catatan:_ Secara teknis ini bukan kunci API, tetapi digunakan untuk autentikasi sehingga kami mempertahankan konvensi penamaan tersebut demi konsistensi.

## Konfigurasi Microsoft Foundry Models: Dari Portal

> **Catatan:** Microsoft Foundry Models menawarkan katalog model dari berbagai penyedia. Penggunaannya tidak selalu gratis: periksa tagihan langganan, harga model, dan kuota. Contoh kursus yang ada menggunakan SDK OpenAI standar melalui endpoint `/openai/v1/` sumber daya.

1. Buka [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dan buat (atau buka) proyek Foundry.
1. Jelajahi [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dan deploy `gpt-6-luna` versi `2026-09-22` di wilayah dan jenis deployment yang didukung.
1. Salin **URL dasar sumber daya** untuk `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, tanpa `/models` atau `/api/projects/...`.
1. Untuk contoh berbasis kunci, dapatkan kunci sumber daya hanya jika organisasi Anda mengizinkan autentikasi/kunci lokal, lalu atur `AZURE_INFERENCE_CREDENTIAL`. Jika kunci dinonaktifkan, gunakan contoh tanpa kunci di bawah ini alih-alih mengubah pengaturan keamanan sumber daya. Contoh-contoh ini menambahkan `/openai/v1/`; setiap model tetap memerlukan deployment dan pemeriksaan kompatibilitasnya sendiri.

### Pelajaran 06: generasi teks tanpa kunci

Contoh [resep mandiri](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
mendukung **Microsoft Entra ID**, yang menggunakan identitas Anda yang telah masuk, bukan
kunci model yang disimpan. Dengan demikian, latihan resep tetap dapat digunakan pada sumber daya yang
kuncinya dinonaktifkan. Contoh `githubmodels-*` lain masih memerlukan kunci yang didokumentasikan;
pengaturan ini tidak secara otomatis memigrasikannya.

Gunakan identitas yang memiliki izin untuk memanggil model, seperti **Cognitive Services
OpenAI User** pada cakupan sumber daya yang sesuai, dan ikuti
[contoh permintaan tanpa kunci](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Masuk menggunakan `az login` jika diperlukan dan pilih langganan Anda. Administrator
harus menangani akses yang belum tersedia; contoh ini tidak membuat peran, sumber daya, atau
deployment.

Dalam file `.env`repositori yang diabaikan, atur:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Nilai pertama memilih autentikasi. Nilai kedua adalah alamat sumber daya, bukan
alamat proyek. Nilai ketiga adalah **nama deployment yang sudah ada**, yang dapat berbeda
dari nama model dalam katalog. `AZURE_INFERENCE_CREDENTIAL` diabaikan dalam mode Entra.

Buat lingkungan Python Pelajaran 06 terpisah yang dijelaskan dalam panduan
penyiapan lokal, lalu jalankan perintah berikut dari root repositori:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Contoh ini menggunakan `AzureCliCredential` dan penyedia token yang dapat diperbarui untuk cakupan
`https://cognitiveservices.azure.com/.default` tersebut. Contoh ini membuat satu
permintaan Responses yang dikenai biaya dengan batas output. Pertahankan default berbasis kunci saat
menggunakan konfigurasi kunci yang sudah ada dan diizinkan. Pilihan autentikasi yang tidak valid akan gagal
secara eksplisit, bukan beralih ke identitas lain.

### Pelajaran 17: penyiapan agen tanpa kunci

[Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan **endpoint
proyek**, bukan URL dasar sumber daya di atas. Ini memerlukan Python 3.12+ (atau SDK .NET 8
tersebut), deployment model, dan identitas Entra dengan peran **Foundry User** tersebut
(sebelumnya **Azure AI User**) pada
cakupan yang sesuai. Pembuatan sumber daya/deployment memerlukan izin tambahan.
Ikuti [panduan mulai cepat sumber daya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Jalankan `az login`, pilih langganan Anda, lalu salin
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) Pelajaran 17 ke `.env` di direktori pelajaran tersebut:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Instal dependensi versi tetap untuk pelajaran ini alih-alih menambahkan Agent Framework ke
lingkungan seluruh kursus. Contoh-contoh ini menggunakan `AzureCliCredential` di Python dan
`DefaultAzureCredential` di .NET. Untuk aplikasi yang di-deploy, konfigurasikan
identitas terkelola secara eksplisit. Kunci API model atau kredensial GitHub tidak diperlukan.

## Offline / Penyedia Lokal

Inferensi pada perangkat berarti model memproses prompt di komputer Anda alih-alih
mengirimkannya ke sumber daya cloud. Ini dapat berguna untuk menjelajahi model
bahasa kecil, tetapi menginstal runtime lokal tidak membuat setiap tugas
kursus kompatibel dengannya.

Mulailah dengan [diagnostik teks Pelajaran 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
di mesin lokal Anda. Foundry Local memerlukan akses internet untuk mengunduh model dan
penyedia eksekusi awal. Antarmuka [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
dan [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
masih berstatus pratinjau; jangka dukungan enam bulan belum ditetapkan.

| Tujuan kursus | Status Foundry Local dalam tinjauan ini |
| --- | --- |
| Generasi teks dasar dan prompt sederhana | Diagnostik teks Phi yang di-cache berhasil melalui CLI dan OpenAI Chat Completions; hanya jalur pratinjau opsional. |
| Perbandingan suhu dalam pelajaran 04/06 | Satu respons lokal bukanlah latihan perbandingan atau validasi kualitas model. Jalur sampling GPT-6 cloud tetap terpisah. |
| Embedding dan RAG dalam pelajaran 07/08/15/20 | Belum divalidasi secara lokal. Periksa model embedding yang sebenarnya dan buat ulang semua vektor yang disimpan; dukungan generasi teks saja tidak cukup. |
| Generasi gambar/pengeditan dalam pelajaran 09 | Tidak ada lab generasi gambar lokal yang setara yang telah divalidasi. Input gambar pada model visi bukanlah output gambar. |
| Alat fungsi dan agen ter-host dalam pelajaran 11/17 | Belum divalidasi secara lokal. Flag `supportsToolCalling` dalam katalog tidak membuktikan bahwa pemanggilan alat berfungsi. Dalam tinjauan ini, `mistral-nemo-12b-instruct-generic-cpu:1` memiliki flag tersebut, tetapi Foundry Local mengembalikan kesalahan server ketika permintaan menyertakan alat fungsi. Tidak ada pengujian loop alat lokal, layanan ter-host, atau pengelolaan status yang berhasil. |
| SFT dalam pelajaran 18 | Tidak disediakan oleh diagnostik teks lokal; jangan mengganti pelatihan dengan inferensi. |
| Generasi Mistral dalam pelajaran 20 | Varian `mistral-nemo-12b-instruct-generic-cpu:1` yang diunduh (sekitar 7 GB) menjawab satu prompt pendek dan satu terjemahan bahasa Spanyol. Permintaan alat fungsinya gagal. Pemeriksaan ini tidak dapat memastikan kelayakan perbandingan Large/Small atau latihan RAG. |
| Alat Meta/visi dalam pelajaran 21 | Tidak ada entri Meta/Llama yang dikembalikan oleh katalog lokal yang diperiksa. Tidak diklaim adanya pengganti Foundry Local. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) adalah runtime lokal
terpisah yang dibahas dalam Pelajaran 19. Dukungan model dan siklus hidupnya memerlukan
pemeriksaan tersendiri; ini bukan alternatif yang otomatis disetujui untuk lab Foundry yang terblokir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->