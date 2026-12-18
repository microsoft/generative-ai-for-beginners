# Memilih & Mengonfigurasi Penyedia LLM 🔑

Tugas **juga dapat** disiapkan agar berfungsi dengan satu atau beberapa (LLM) deployment model bahasa besar melalui penyedia layanan yang didukung seperti OpenAI, Azure, atau Hugging Face. Penyedia ini menyediakan _endpoint yang dihosting_ (API) yang dapat kita akses secara terprogram dengan kredensial yang tepat (kunci atau token API). Dalam kursus ini, kita membahas penyedia berikut:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) dengan beragam model, termasuk seri GPT inti.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) untuk model OpenAI dengan fokus pada kesiapan perusahaan
 - [Model Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model dari OpenAI, Meta, Mistral, Cohere, Microsoft, dan lainnya, dengan autentikasi Microsoft Entra ID atau kunci API sumber daya jika didukung oleh endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) untuk model sumber terbuka dan server inferensi
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) atau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) jika Anda lebih suka menjalankan model sepenuhnya secara offline di perangkat sendiri, tanpa perlu berlangganan cloud

**Anda perlu menggunakan akun sendiri untuk latihan ini**. Tugas bersifat opsional, jadi Anda dapat memilih untuk menyiapkan salah satu, semua, atau tidak satu pun penyedia sesuai minat Anda. Panduan pendaftaran:

| Pendaftaran | Biaya | Kunci API | Playground | Komentar |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Harga](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Berbasis proyek](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Tanpa kode, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Tersedia banyak model |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Harga](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Panduan memulai cepat SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Panduan memulai cepat Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Harus mengajukan permohonan akses terlebih dahulu](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Harga](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Penyiapan proyek](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Perlu langganan Azure; periksa model/biaya penggunaan, kelayakan uji coba, dan kuota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Harga](https://huggingface.co/pricing) | [Token Akses](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat memiliki model terbatas](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Gratis (berjalan di perangkat Anda) | Tidak diperlukan | [CLI Lokal/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Endpoint yang sepenuhnya offline dan kompatibel dengan OpenAI |
| | | | | |

Ikuti petunjuk di bawah untuk _mengonfigurasi_ repositori ini agar dapat digunakan dengan berbagai penyedia. Tugas yang memerlukan penyedia tertentu akan mencantumkan salah satu tag berikut dalam nama filenya:

- `aoai` - memerlukan endpoint dan kunci Azure OpenAI
- `oai` - memerlukan endpoint dan kunci OpenAI
- `hf` - memerlukan token Hugging Face
- `githubmodels` - prefiks nama file lama; contoh yang telah dimigrasikan ini memerlukan endpoint dan kunci Microsoft Foundry Models

Anda dapat mengonfigurasi satu, tidak satu pun, atau semua penyedia. Tugas terkait hanya akan menampilkan kesalahan jika kredensial tidak tersedia.

## Buat `.env` file

Kami berasumsi bahwa Anda telah membaca panduan di atas, mendaftar ke penyedia terkait, dan memperoleh kredensial autentikasi yang diperlukan (API_KEY atau token). Untuk Azure OpenAI, kami juga berasumsi bahwa Anda memiliki deployment Azure OpenAI Service yang valid (endpoint) dengan setidaknya satu model GPT yang di-deploy untuk penyelesaian obrolan.

Langkah berikutnya adalah mengonfigurasi **variabel lingkungan lokal** Anda sebagai berikut:

1. Cari di folder root `.env.copy` file yang isinya seharusnya seperti ini:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Salin file itu ke `.env` menggunakan perintah di bawah. File ini _diabaikan oleh git_, untuk menjaga keamanan rahasia.

   ```bash
   cp .env.copy .env
   ```

3. Isi nilainya (ganti placeholder di sisi kanan `=`) sesuai penjelasan di bagian berikutnya.

4. (Opsi) Jika menggunakan GitHub Codespaces, Anda dapat menyimpan variabel lingkungan sebagai _rahasia Codespaces_ yang terkait dengan repositori ini. Dalam hal ini, Anda tidak perlu menyiapkan file .env lokal. **Namun, perlu diketahui bahwa opsi ini hanya berfungsi jika Anda menggunakan GitHub Codespaces.** Anda tetap perlu menyiapkan file .env jika menggunakan Docker Desktop.

## Isi `.env` file

Mari kita lihat sekilas nama variabel untuk memahami fungsinya:

| Variabel  | Deskripsi  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ini adalah token akses pengguna yang Anda siapkan di profil |
| OPENAI_API_KEY | Ini adalah kunci otorisasi untuk menggunakan layanan pada endpoint OpenAI non-Azure |
| AZURE_OPENAI_API_KEY | Ini adalah kunci otorisasi untuk menggunakan layanan tersebut |
| AZURE_OPENAI_ENDPOINT | Ini adalah endpoint ter-deploy untuk sumber daya Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ini adalah _pembuatan teks_ endpoint deployment model |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ini adalah _penyematan teks_ endpoint deployment model |
| AZURE_INFERENCE_ENDPOINT | Ini adalah endpoint dasar sumber daya Microsoft Foundry Anda (mis. `https://<resource-name>.services.ai.azure.com`), digunakan untuk Microsoft Foundry Models. Contoh akan menambahkan `/openai/v1/` di ujungnya |
| AZURE_INFERENCE_CREDENTIAL | Ini adalah kunci API untuk proyek Microsoft Foundry Anda |
| | |

Catatan: Dua variabel Azure OpenAI terakhir menunjukkan model default untuk penyelesaian obrolan (pembuatan teks) dan pencarian vektor (penyematan) secara berurutan. Petunjuk untuk mengaturnya akan dijelaskan dalam tugas terkait.

## Konfigurasikan Azure OpenAI: Dari Portal

> **Catatan:** Azure OpenAI Service kini menjadi bagian dari [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Sumber daya dan deployment masih ditampilkan di Azure Portal, tetapi pengelolaan model sehari-hari (deployment, playground, pemantauan) kini dilakukan di portal Foundry, bukan di "Azure OpenAI Studio" mandiri yang lama.

Nilai endpoint dan kunci Azure OpenAI dapat ditemukan di [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) jadi mari mulai dari sana.

1. Buka [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik opsi **Kunci dan Endpoint** di bilah sisi (menu di sebelah kiri).
1. Klik **Tampilkan Kunci** - Anda akan melihat yang berikut: KEY 1, KEY 2, dan Endpoint.
1. Gunakan nilai KEY 1 untuk AZURE_OPENAI_API_KEY
1. Gunakan nilai Endpoint untuk AZURE_OPENAI_ENDPOINT

Selanjutnya, kita memerlukan endpoint untuk model tertentu yang telah kita deploy.

1. Klik opsi **Deployment Model** di bilah sisi (menu sebelah kiri) untuk sumber daya Azure OpenAI.
1. Di halaman tujuan, klik **Buka portal Microsoft Foundry** (atau **Kelola Deployment**, tergantung jenis sumber daya Anda)

Ini akan membawa Anda ke portal Microsoft Foundry, tempat kita akan menemukan nilai lainnya seperti dijelaskan di bawah.

## Konfigurasikan Azure OpenAI: Dari portal Microsoft Foundry

1. Buka [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **dari sumber daya Anda** seperti dijelaskan di atas.
1. Klik tab **Deployment** di (bilah sisi sebelah kiri) untuk melihat model yang saat ini di-deploy.
1. Jika model yang diinginkan belum di-deploy, gunakan **Deploy model** untuk men-deploy-nya dari [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Anda memerlukan model _pembuatan teks_ - kami merekomendasikan: **gpt-5-mini**
1. Anda memerlukan model _penyematan teks_ - kami merekomendasikan **text-embedding-3-small**

Sekarang perbarui variabel lingkungan agar sesuai dengan _Nama deployment_ yang digunakan. Biasanya nama ini sama dengan nama model, kecuali jika Anda mengubahnya secara eksplisit. Jadi, sebagai contoh, Anda mungkin memiliki:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Jangan lupa menyimpan file .env setelah selesai**. Kini Anda dapat keluar dari file dan kembali ke petunjuk untuk menjalankan notebook.

## Konfigurasikan OpenAI: Dari Profil

Kunci API OpenAI Anda dapat ditemukan di [akun OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jika belum memilikinya, Anda dapat mendaftar akun dan membuat kunci API. Setelah memiliki kunci, Anda dapat menggunakannya untuk mengisi variabel `OPENAI_API_KEY` di `.env` file.

## Konfigurasikan Hugging Face: Dari Profil

Token Hugging Face Anda dapat ditemukan di profil, di bagian [Token Akses](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Jangan memublikasikan atau membagikannya. Sebagai gantinya, buat token baru untuk penggunaan proyek ini dan salin ke `.env` file, pada `HUGGING_FACE_API_KEY` variabel. _Catatan:_ Secara teknis ini bukan kunci API, tetapi digunakan untuk autentikasi, jadi kami mempertahankan konvensi penamaan tersebut agar konsisten.

## Konfigurasikan Microsoft Foundry Models: Dari Portal

> **Catatan:** Microsoft Foundry Models menawarkan katalog model multi-penyedia. Penggunaannya belum tentu gratis: periksa tagihan langganan, harga model, dan kuota. Contoh kursus yang ada menggunakan SDK OpenAI standar melalui `/openai/v1/` endpoint sumber daya.

1. Buka [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dan buat (atau buka) proyek Foundry.
1. Jelajahi [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dan deploy model, misalnya `gpt-5-mini`.
1. Pada halaman **Ringkasan** proyek, salin **endpoint** dan **kunci API**.
1. Gunakan nilai kunci untuk `AZURE_INFERENCE_CREDENTIAL` dan URL dasar sumber daya untuk `AZURE_INFERENCE_ENDPOINT` di `.env` file Anda - cukup `https://<resource-name>.services.ai.azure.com`, tanpa akhiran `/models` atau `/api/projects/...` . Contoh akan menambahkan `/openai/v1/` di ujungnya dan menggunakan `openai` SDK, sehingga endpoint yang sama dapat digunakan untuk model OpenAI (mis. `gpt-5-mini`) dan model katalog lainnya (mis. `Llama-3.3-70B-Instruct`).

### Pelajaran 17: penyiapan agen tanpa kunci

[Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan endpoint **proyek
endpoint**, bukan URL dasar sumber daya di atas. Ini memerlukan Python 3.12+ (atau
SDK .NET 8), deployment model, dan identitas Entra dengan peran **Foundry User** role
(sebelumnya bernama **Azure AI User**) pada
cakupan yang sesuai. Pembuatan deployment sumber daya/memerlukan izin tambahan.
Ikuti [panduan memulai cepat sumber daya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Jalankan `az login`, pilih langganan Anda, lalu salin
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) milik Pelajaran 17 ke `.env` di direktori pelajaran tersebut:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Instal persyaratan yang dipatok untuk pelajaran ini, alih-alih menambahkan Agent Framework ke lingkungan seluruh kursus. Contoh menggunakan
di Python dan `AzureCliCredential` di .NET. Untuk aplikasi yang di-deploy, konfigurasikan identitas terkelola
`DefaultAzureCredential` secara eksplisit. Tidak diperlukan kunci API model atau kredensial GitHub.
Tidak diperlukan kunci API model atau kredensial GitHub.

## Offline / Penyedia Lokal

Jika Anda tidak ingin menggunakan langganan cloud sama sekali, Anda dapat menjalankan model terbuka yang kompatibel langsung di perangkat sendiri:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - runtime lokal Microsoft di perangkat. Runtime ini secara otomatis memilih penyedia eksekusi terbaik (NPU, GPU, atau CPU) dan menyediakan endpoint yang kompatibel dengan OpenAI, sehingga Anda dapat menggunakan kembali sebagian besar kode contoh dalam kursus ini dengan sedikit perubahan. Lihat [dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) untuk memulai, atau instal dengan `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - alternatif populer untuk menjalankan model terbuka seperti Llama, Phi, Mistral, dan Gemma secara lokal.

Lihat [Pelajaran 19: Membangun dengan SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) untuk contoh praktik menggunakan kedua opsi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->