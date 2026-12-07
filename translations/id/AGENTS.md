# AGENTS.md

## Gambaran Umum Proyek

Repositori ini berisi kurikulum lengkap dengan 21 pelajaran yang mengajarkan dasar-dasar AI generatif dan pengembangan aplikasi. Kursus ini dirancang untuk pemula dan mencakup segala hal mulai dari konsep dasar hingga pembuatan aplikasi yang siap produksi.

**Teknologi Utama:**
- Python 3.9+ dengan pustaka: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript dengan Node.js dan pustaka: `openai` (Azure OpenAI dan Microsoft Foundry Models, keduanya melalui endpoint `/openai/v1/` tersebut)
- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) telah dihentikan pada 2026-08-26; jangan gunakan SDK tersebut - gunakan SDK `openai` dengan endpoint Foundry `/openai/v1/` sebagai gantinya
- Azure OpenAI Service, OpenAI API, dan Microsoft Foundry Models (GitHub Models dihentikan pada akhir Juli 2026)
- Jupyter Notebooks untuk pembelajaran interaktif
- Dev Containers untuk lingkungan pengembangan yang konsisten

**Struktur Repositori:**
- 21 direktori pelajaran bernomor (00-21) yang berisi README, contoh kode, dan tugas
- Beberapa implementasi: contoh Python, TypeScript, dan terkadang .NET
- Direktori terjemahan dengan versi dalam lebih dari 40 bahasa
- Konfigurasi terpusat melalui file `.env` tersebut (gunakan `.env.copy` sebagai templat)

## Perintah Penyiapan

### Penyiapan Awal Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Penyiapan Lingkungan Python

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Penyiapan TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Penyiapan Dev Container (Direkomendasikan)

Repositori ini menyertakan konfigurasi `.devcontainer` untuk GitHub Codespaces atau VS Code Dev Containers:

1. Buka repositori di GitHub Codespaces atau VS Code dengan ekstensi Dev Containers
2. Dev Container akan secara otomatis:
   - Menginstal dependensi Python dari `requirements.txt`
   - Menjalankan skrip pascapembuatan (`.devcontainer/post-create.sh`)
   - Menyiapkan kernel Jupyter

## Alur Kerja Pengembangan

### Variabel Lingkungan

Semua pelajaran yang memerlukan akses API menggunakan variabel lingkungan yang didefinisikan dalam `.env`:

- `OPENAI_API_KEY` - Untuk OpenAI API
- `AZURE_OPENAI_API_KEY` - Untuk Azure OpenAI di Microsoft Foundry (Azure OpenAI Service kini menjadi bagian dari Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint Azure OpenAI (endpoint sumber daya Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nama deployment model penyelesaian chat (nilai default kursus: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nama deployment model embeddings (nilai default kursus: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versi API (nilai default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Untuk model Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL dasar sumber daya Microsoft Foundry (misalnya `https://<resource-name>.services.ai.azure.com`, tanpa akhiran `/models` tersebut) untuk katalog model multipenyedia; contoh menambahkan `/openai/v1/` dan menggunakan SDK `openai` tersebut
- `AZURE_INFERENCE_CREDENTIAL` - Kunci API Microsoft Foundry Models (menggantikan yang telah dihentikan: `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model non-penalaran (misalnya `Llama-3.3-70B-Instruct`) yang digunakan oleh contoh `temperature` karena model penalaran tidak mendukung kontrol sampling

### Konvensi model (penting)

- **Model chat default adalah `gpt-5-mini`** - model **penalaran** terkini yang belum usang. Pada tahun 2026, model "mini" lama yang mendukung temperature (`gpt-4o-mini`, `gpt-4.1-mini`) sedang *dihentikan*, sehingga kurikulum ini menggunakan keluarga GPT-5 sebagai standar.
- **Model penalaran menolak `temperature` dan `top_p`**, serta menggunakan `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) alih-alih `max_tokens`. **Jangan** tambahkan `temperature`/`top_p`/`max_tokens` ke contoh yang memanggil `gpt-5-mini`.
- **Untuk mendemonstrasikan `temperature`**, contoh menggunakan model **Llama** tersebut (`Llama-3.3-70B-Instruct`) melalui endpoint Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Arahkan model penalaran menggunakan rekayasa prompt dan kontrol penalaran, bukan pengaturan sampling.
- **Fine-tuning (pelajaran 18)** tetap menggunakan `gpt-4.1-mini`: GPT-5 hanya mendukung reinforcement fine-tuning (RFT), bukan supervised fine-tuning (SFT) yang ditunjukkan di sana.
- Pelajaran 20 (Mistral) dan 21 (Meta) tetap menggunakan `temperature`/`max_tokens` karena ditujukan untuk model Mistral/Llama yang mendukungnya.

### Menjalankan Contoh Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Menjalankan Contoh TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Menjalankan Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Menangani Berbagai Jenis Pelajaran

- **"Pelajaran Learn"**: Berfokus pada dokumentasi README.md dan konsep
- **"Pelajaran Build"**: Menyertakan contoh kode Python dan TypeScript yang dapat dijalankan
- Setiap pelajaran memiliki README.md yang berisi teori, panduan kode, dan tautan ke konten video

## Panduan Gaya Kode

### Python

- Gunakan `python-dotenv` untuk pengelolaan variabel lingkungan
- Impor pustaka `openai` untuk interaksi API
- Gunakan `pylint` untuk linting (beberapa contoh menyertakan `# pylint: disable=all` demi kesederhanaan)
- Ikuti konvensi penamaan PEP 8
- Simpan kredensial API dalam file `.env` tersebut, jangan pernah di dalam kode

### TypeScript

- Gunakan paket `dotenv` untuk variabel lingkungan
- Konfigurasi TypeScript dalam `tsconfig.json` untuk setiap aplikasi
- Gunakan paket `openai` untuk Azure OpenAI dan Microsoft Foundry Models (arahkan klien ke endpoint `/openai/v1/` tersebut). Panggil `client.responses.create` untuk model OpenAI seperti `gpt-5-mini`; gunakan `client.chat.completions.create` untuk model non-OpenAI (misalnya Llama, Mistral) dan untuk demo `temperature` tersebut
- Gunakan `nodemon` untuk pengembangan dengan pemuatan ulang otomatis
- Bangun sebelum menjalankan: `npm run build` lalu `npm start`

### Konvensi Umum

- Jaga agar contoh kode tetap sederhana dan mendidik
- Sertakan komentar yang menjelaskan konsep utama
- Kode setiap pelajaran harus mandiri dan dapat dijalankan
- Gunakan penamaan yang konsisten: awalan `aoai-` untuk Azure OpenAI, `oai-` untuk OpenAI API, `githubmodels-` untuk Microsoft Foundry Models (awalan lama yang dipertahankan dari era GitHub Models)

## Panduan Dokumentasi

### Gaya Markdown

- Semua URL harus menggunakan format `[text](../../url)` tanpa spasi tambahan
- Tautan relatif harus dimulai dengan `./` atau `../`
- Semua tautan ke domain Microsoft harus menyertakan ID pelacakan: `?WT.mc_id=academic-105485-koreyst`
- Jangan gunakan lokal khusus negara dalam URL (hindari `/en-us/`)
- Gambar disimpan dalam folder `./images` dengan nama yang deskriptif
- Gunakan karakter bahasa Inggris, angka, dan tanda hubung dalam nama file

### Dukungan Terjemahan

- Repositori mendukung lebih dari 40 bahasa melalui GitHub Actions otomatis
- Terjemahan disimpan dalam direktori `translations/` tersebut
- Jangan kirim terjemahan parsial
- Terjemahan mesin tidak diterima
- Gambar yang diterjemahkan disimpan dalam direktori `translated_images/` tersebut

## Pengujian dan Validasi

### Pemeriksaan Sebelum Pengajuan

Repositori ini menggunakan GitHub Actions untuk validasi. Sebelum mengajukan PR:

1. **Periksa Tautan Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Pengujian Manual**:
   - Uji contoh Python: Aktifkan venv dan jalankan skrip
   - Uji contoh TypeScript: `npm install`, `npm run build`, `npm start`
   - Pastikan variabel lingkungan dikonfigurasi dengan benar
   - Periksa apakah kunci API berfungsi dengan contoh kode

3. **Contoh Kode**:
   - Pastikan semua kode berjalan tanpa kesalahan
   - Uji dengan Azure OpenAI dan OpenAI API jika berlaku
   - Pastikan contoh berfungsi dengan Microsoft Foundry Models jika didukung

### Tidak Ada Pengujian Otomatis

Ini adalah repositori pendidikan yang berfokus pada tutorial dan contoh. Tidak ada pengujian unit atau integrasi yang perlu dijalankan. Validasi terutama dilakukan melalui:
- Pengujian manual contoh kode
- GitHub Actions untuk validasi Markdown
- Peninjauan konten pendidikan oleh komunitas

## Panduan Pull Request

### Sebelum Mengajukan

1. Uji perubahan kode dalam Python dan TypeScript jika berlaku
2. Jalankan validasi Markdown (dipicu secara otomatis pada PR)
3. Pastikan ID pelacakan ada di semua URL Microsoft
4. Periksa apakah tautan relatif valid
5. Pastikan gambar dirujuk dengan benar

### Format Judul PR

- Gunakan judul yang deskriptif: `[Lesson 06] Fix Python example typo` atau `Update README for lesson 08`
- Cantumkan nomor issue jika berlaku: `Fixes #123`

### Deskripsi PR

- Jelaskan apa yang diubah dan alasannya
- Tautkan ke issue terkait
- Untuk perubahan kode, sebutkan contoh yang telah diuji
- Untuk PR terjemahan, sertakan semua file agar terjemahan lengkap

### Persyaratan Kontribusi

- Tandatangani Microsoft CLA (otomatis pada PR pertama)
- Fork repositori ke akun Anda sebelum membuat perubahan
- Satu PR untuk setiap perubahan logis (jangan gabungkan perbaikan yang tidak terkait)
- Jaga agar PR tetap terfokus dan kecil jika memungkinkan

## Alur Kerja Umum

### Menambahkan Contoh Kode Baru

1. Buka direktori pelajaran yang sesuai
2. Buat contoh dalam subdirektori `python/` atau `typescript/` tersebut
3. Ikuti konvensi penamaan: `{provider}-{example-name}.{py|ts|js}`
4. Uji dengan kredensial API yang sebenarnya
5. Dokumentasikan setiap variabel lingkungan baru dalam README pelajaran

### Memperbarui Dokumentasi

1. Edit README.md di direktori pelajaran
2. Ikuti panduan Markdown (ID pelacakan, tautan relatif)
3. Pembaruan terjemahan ditangani oleh GitHub Actions (jangan edit secara manual)
4. Uji apakah semua tautan valid

### Bekerja dengan Dev Containers

1. Repositori menyertakan `.devcontainer/devcontainer.json`
2. Skrip pascapembuatan menginstal dependensi Python secara otomatis
3. Ekstensi Python dan Jupyter telah dikonfigurasi sebelumnya
4. Lingkungan didasarkan pada `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Deployment dan Publikasi

Ini adalah repositori pembelajaran - tidak ada proses deployment. Kurikulum ini diakses melalui:

1. **Repositori GitHub**: Akses langsung ke kode dan dokumentasi
2. **GitHub Codespaces**: Lingkungan pengembangan instan dengan penyiapan yang telah dikonfigurasi
3. **Microsoft Learn**: Konten dapat disindikasikan ke platform pembelajaran resmi
4. **docsify**: Situs dokumentasi yang dibangun dari Markdown (lihat `docsifytopdf.js` dan `package.json`)

### Membangun Situs Dokumentasi

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Pemecahan Masalah

### Masalah Umum

**Kesalahan Impor Python**:
- Pastikan lingkungan virtual diaktifkan
- Jalankan `pip install -r requirements.txt`
- Periksa apakah versi Python adalah 3.9+

**Kesalahan Build TypeScript**:
- Jalankan `npm install` di direktori aplikasi yang bersangkutan
- Periksa apakah versi Node.js kompatibel
- Bersihkan `node_modules` dan instal ulang jika perlu

**Kesalahan Autentikasi API**:
- Pastikan file `.env` ada dan memiliki nilai yang benar
- Periksa apakah kunci API valid dan belum kedaluwarsa
- Pastikan URL endpoint benar untuk wilayah Anda

**Variabel Lingkungan Tidak Ada**:
- Salin `.env.copy` ke `.env`
- Isi semua nilai yang diperlukan untuk pelajaran yang sedang Anda kerjakan
- Mulai ulang aplikasi Anda setelah memperbarui `.env`

## Sumber Daya Tambahan

- [Panduan Penyiapan Kursus](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Panduan Kontribusi](./CONTRIBUTING.md)
- [Kode Etik](./CODE_OF_CONDUCT.md)
- [Kebijakan Keamanan](./SECURITY.md)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Kumpulan Contoh Kode Lanjutan](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Catatan Khusus Proyek

- Ini adalah **repositori pendidikan** yang berfokus pada pembelajaran, bukan kode produksi
- Contoh sengaja dibuat sederhana dan berfokus pada pengajaran konsep
- Kualitas kode diseimbangkan dengan kejelasan untuk pembelajaran
- Setiap pelajaran bersifat mandiri dan dapat diselesaikan secara terpisah
- Repositori ini mendukung beberapa penyedia API: Azure OpenAI, OpenAI, Microsoft Foundry Models, dan penyedia offline seperti Foundry Local dan Ollama
- Konten tersedia dalam berbagai bahasa dengan alur kerja terjemahan otomatis
- Komunitas aktif di Discord untuk pertanyaan dan dukungan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->