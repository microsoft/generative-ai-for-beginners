# AGENTS.md

## Ikhtisar Proyek

Repositori ini berisi kurikulum komprehensif 21 pelajaran yang mengajarkan dasar-dasar AI Generatif dan pengembangan aplikasi. Kursus ini dirancang untuk pemula dan mencakup segala hal, mulai dari konsep dasar hingga pembuatan aplikasi siap produksi.

**Teknologi Utama:**
- Python 3.12+ (Python 3.14.11 direkomendasikan) dengan pustaka: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript dengan Node.js dan pustaka: `openai` (Model Azure OpenAI dan Microsoft Foundry, keduanya melalui `/openai/v1/` endpoint)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK dihentikan pada 2026-08-26; jangan gunakan—pakai `openai` SDK untuk endpoint Foundry `/openai/v1/` sebagai gantinya
- Azure OpenAI Service, OpenAI API, dan Microsoft Foundry Models (GitHub Models dihentikan pada akhir Juli 2026)
- Jupyter Notebooks untuk pembelajaran interaktif
- Dev Containers untuk lingkungan pengembangan yang konsisten

**Struktur Repositori:**
- 21 direktori pelajaran bernomor (00-21) yang berisi README, contoh kode, dan tugas
- Beragam implementasi: contoh Python, TypeScript, dan terkadang .NET
- Direktori terjemahan dengan lebih dari 40 versi bahasa
- Konfigurasi terpusat melalui `.env` file (gunakan `.env.copy` sebagai templat)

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

Gunakan Python 3.14.11 untuk lingkungan baru. Python 3.12 adalah versi minimum yang didukung.
Buat lingkungan terpisah untuk pelajaran yang memiliki file persyaratan tersendiri.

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

Repositori ini menyertakan `.devcontainer` konfigurasi untuk GitHub Codespaces atau VS Code Dev Containers:

1. Buka repositori di GitHub Codespaces atau VS Code dengan ekstensi Dev Containers
2. Dev Container akan secara otomatis:
   - Menginstal dependensi Python dari `requirements.txt`
   - Menjalankan skrip pascapembuatan (`.devcontainer/post-create.sh`)
   - Menyiapkan kernel Jupyter

## Alur Kerja Pengembangan

### Variabel Lingkungan

Semua pelajaran yang memerlukan akses API menggunakan variabel lingkungan yang ditentukan dalam `.env`:

- `OPENAI_API_KEY` - Untuk OpenAI API
- `AZURE_OPENAI_API_KEY` - Untuk Azure OpenAI di Microsoft Foundry (Azure OpenAI Service kini merupakan bagian dari Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint Azure OpenAI (Endpoint sumber daya Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nama deployment model penyelesaian obrolan (default kursus: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nama deployment model embeddings (default kursus: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versi API (default: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Untuk model Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL dasar sumber daya Microsoft Foundry (misalnya `https://<resource-name>.services.ai.azure.com`, tanpa `/models` sufiks) untuk katalog model multipenyedia; contoh menambahkan `/openai/v1/` dan menggunakan `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Kunci API Microsoft Foundry Models (menggantikan yang dihentikan `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model non-penalaran (misalnya `Llama-3.3-70B-Instruct`) yang digunakan oleh contoh `temperature` , karena model penalaran tidak mendukung kontrol sampling

### Konvensi Model (penting)

- **Model obrolan default adalah `gpt-5-mini`** - model terkini yang tidak usang dan bukan model **penalaran** model. Pada 2026, model "mini" lama yang mendukung temperature (`gpt-4o-mini`, `gpt-4.1-mini`) sedang *dihentikan*, sehingga kurikulum menstandarkan penggunaan keluarga GPT-5.
- **Model penalaran menolak `temperature` dan `top_p`**, serta menggunakan `max_output_tokens` (Responses API) / `max_completion_tokens` (penyelesaian obrolan) alih-alih `max_tokens`. Jangan **pernah** menambahkan `temperature`/`top_p`/`max_tokens` ke contoh yang memanggil `gpt-5-mini`.
- **Untuk menunjukkan `temperature`**, contoh menggunakan model **Llama** melalui endpoint Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . Arahkan model penalaran dengan rekayasa prompt + kontrol penalaran, bukan pengaturan sampling. (`AZURE_INFERENCE_CHAT_MODEL`)Penyetelan halus
- **pelajaran 18 (tetap)** : GPT-5 hanya mendukung penyetelan halus penguatan `gpt-4.1-mini`RFT (, bukan penyetelan halus terawasi)SFT (yang ditampilkan di sana.) Pelajaran 20
- Mistral (dan 21) Meta (tetap menggunakan) karena pelajaran tersebut ditujukan untuk model Mistral `temperature`/`max_tokens` dan Llama, yang mendukungnya./Menjalankan Contoh Python

### Menjalankan Contoh TypeScript

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Menjalankan Jupyter Notebooks

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Bekerja dengan Berbagai Jenis Pelajaran

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Pelajaran "Learn"

- **"Fokus pada dokumentasi README.md dan konsep**: Pelajaran "Build"
- **"Sertakan contoh kode yang berfungsi dalam Python dan TypeScript**: Setiap pelajaran memiliki README.md berisi teori, panduan kode, dan tautan ke konten video
- Pedoman Gaya Kode

## Python

### Gunakan

- untuk pengelolaan variabel lingkungan `python-dotenv` Impor pustaka
- untuk interaksi API `openai` Gunakan
- untuk linting `pylint` beberapa contoh menyertakan (demi kesederhanaan `# pylint: disable=all` Ikuti konvensi penamaan PEP 8)
- Simpan kredensial API di
- file, jangan pernah di dalam kode `.env` TypeScript

### Gunakan paket

- untuk variabel lingkungan `dotenv` Konfigurasi TypeScript di
- untuk setiap aplikasi `tsconfig.json` Gunakan paket
- untuk Azure OpenAI dan Microsoft Foundry Models `openai` arahkan klien ke (endpoint `/openai/v1/` . Panggil)untuk model OpenAI seperti `client.responses.create` ; gunakan `gpt-5-mini`untuk model non-OpenAI `client.chat.completions.create` misalnya Llama, Mistral (dan untuk demo) Gunakan `temperature` untuk pengembangan dengan muat ulang otomatis
- Bangun sebelum menjalankan: `nodemon` lalu
- Konvensi Umum `npm run build` Buat contoh kode tetap sederhana dan edukatif `npm start`

### Sertakan komentar yang menjelaskan konsep utama

- Kode setiap pelajaran harus mandiri dan dapat dijalankan
- Gunakan penamaan yang konsisten:
- prefiks untuk Azure OpenAI,
- untuk OpenAI API, `aoai-` untuk Microsoft Foundry Models `oai-` prefiks lama yang dipertahankan dari era GitHub Models `githubmodels-` Pedoman Dokumentasi (Gaya Markdown)

## Gunakan tautan Markdown yang deskriptif, dengan teks tautan di dalam tanda kurung siku dan URL di dalam tanda kurung

### Tautan relatif harus diawali dengan

- atau
- Semua tautan ke domain Microsoft harus menyertakan ID pelacakan: `./` Tautan ke direktori hasil pembuatan `../`
- tidak memerlukan ID pelacakan; file tujuannya tetap harus ada `?WT.mc_id=academic-105485-koreyst`
- Jangan gunakan lokal khusus negara pada URL `translations/` hindari
- Gambar disimpan di folder (dengan nama yang deskriptif `/en-us/`)
- Gunakan karakter bahasa Inggris, angka, dan tanda hubung pada nama file `./images` Dukungan Terjemahan
- Repositori mendukung lebih dari 40 bahasa melalui GitHub Actions otomatis

### Terjemahan disimpan di direktori

- Jangan kirimkan terjemahan yang tidak lengkap
- Terjemahan mesin tidak diterima `translations/` Gambar terjemahan disimpan di direktori
- Pengujian dan Validasi
- Pemeriksaan Sebelum Pengiriman
- Repositori ini menggunakan GitHub Actions untuk validasi. Sebelum mengirimkan PR: `translated_images/` Periksa Tautan Markdown

## Pengujian Manual

### Uji contoh Python: Aktifkan venv dan jalankan skrip

Uji contoh TypeScript:

1. **Pastikan variabel lingkungan dikonfigurasi dengan benar**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Pastikan kunci API berfungsi dengan contoh kode**:
   - Contoh Kode
   - Pastikan semua kode berjalan tanpa kesalahan `npm install`, `npm run build`, `npm start`
   - Uji dengan Azure OpenAI dan OpenAI API jika berlaku
   - Pastikan contoh berfungsi dengan Microsoft Foundry Models jika didukung

3. **Pengujian Otomatis**:
   - Jalankan pengujian utilitas bersama dan pemeriksaan regresi sampel ilmiah dari root repositori:
   - Pemeriksaan ilmiah menjalankan kode notebook dengan pustaka numerik sungguhan dan respons
   - penyedia sintetis. Pemeriksaan ini tidak memvalidasi ketersediaan model langsung, kredensial, atau

### perilaku layanan. Pisahkan pemeriksaan penyedia langsung dan jangan pernah melakukan commit rahasianya.

Pedoman Pull Request

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Sebelum Mengirimkan
Uji perubahan kode pada Python dan TypeScript jika berlaku
Jalankan validasi Markdown

## dipicu secara otomatis pada PR

### Pastikan ID pelacakan tersedia pada semua URL Microsoft

1. Periksa apakah tautan relatif valid
2. Pastikan gambar dirujuk dengan benar (Format Judul PR)
3. Gunakan judul yang deskriptif:
4. atau
5. Cantumkan nomor isu jika berlaku:

### Deskripsi PR

- Jelaskan apa yang diubah dan alasannya `[Lesson 06] Fix Python example typo` Tautkan ke isu terkait `Update README for lesson 08`
- Untuk perubahan kode, sebutkan contoh yang telah diuji `Fixes #123`

### Untuk PR terjemahan, sertakan semua file agar terjemahan lengkap

- Persyaratan Kontribusi
- Tanda tangani Microsoft CLA
- otomatis pada PR pertama
- Fork repositori ke akun Anda sebelum membuat perubahan

### Satu PR untuk setiap perubahan logis

- jangan gabungkan perbaikan yang tidak terkait (Usahakan PR tetap terfokus dan ringkas)
- Alur Kerja Umum
- Menambahkan Contoh Kode Baru (Buka direktori pelajaran yang sesuai)
- Buat contoh di

## atau

### subdirektori

1. Ikuti konvensi penamaan:
2. Uji dengan kredensial API yang sebenarnya `python/` Dokumentasikan variabel lingkungan baru di README pelajaran `typescript/` Memperbarui Dokumentasi
3. Edit README.md di direktori pelajaran `{provider}-{example-name}.{py|ts|js}`
4. Ikuti pedoman Markdown
5. ID pelacakan, tautan relatif

### Pembaruan terjemahan ditangani oleh GitHub Actions

1. jangan edit secara manual
2. Uji validitas semua tautan (Bekerja dengan Dev Containers)
3. Repositori menyertakan (Skrip pascapembuatan menginstal dependensi Python secara otomatis)
4. Ekstensi untuk Python dan Jupyter telah dikonfigurasi sebelumnya

### Lingkungan ini didasarkan pada

1. , dengan Python 3.14.11 dipilih oleh fitur Python `.devcontainer/devcontainer.json`
2. Penyebaran dan Penerbitan
3. Ini adalah repositori pembelajaran—tidak ada proses penyebaran. Kurikulum ini digunakan melalui:
4. Repositori GitHub `mcr.microsoft.com/devcontainers/universal:2.13`Akses langsung ke kode dan dokumentasi

## GitHub Codespaces

Lingkungan pengembangan instan dengan penyiapan yang telah dikonfigurasi

1. **Microsoft Learn**: Konten mungkin disindikasikan ke platform pembelajaran resmi
2. **docsify**: Situs dokumentasi yang dibuat dari Markdown
3. **lihat**: dan
4. **Membangun Situs Dokumentasi**: Pemecahan Masalah (Masalah Umum `docsifytopdf.js` Kesalahan Impor Python `package.json`)

### Pastikan lingkungan virtual telah diaktifkan

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Jalankan

### Pastikan versi Python adalah 3.12 atau lebih baru

**3.14.11 direkomendasikan**:
- Kesalahan Build TypeScript
- Jalankan `pip install -r requirements.txt`
- di direktori aplikasi terkait (Pastikan versi Node.js kompatibel)

**Hapus**:
- dan instal ulang jika diperlukan `npm install` Kesalahan Autentikasi API
- Pastikan file
- tersedia dan berisi nilai yang benar `node_modules` Pastikan kunci API valid dan belum kedaluwarsa

**Pastikan URL endpoint benar untuk wilayah Anda**:
- Variabel Lingkungan Tidak Ada `.env` Salin
- ke
- Isi semua nilai yang diperlukan untuk pelajaran yang sedang Anda kerjakan

**Mulai ulang aplikasi setelah memperbarui**:
- Sumber Daya Tambahan `.env.copy` Panduan Penyiapan Kursus `.env`
- Pedoman Kontribusi
- Kode Etik `.env`

## Kebijakan Keamanan

- [Discord Azure AI](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Kumpulan Contoh Kode Lanjutan](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Catatan Khusus Proyek](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Ini adalah repositori](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [edukasi](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [yang berfokus pada pembelajaran, bukan kode produksi](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Contoh sengaja dibuat sederhana dan berfokus pada pengajaran konsep

- Kualitas kode diseimbangkan dengan kejelasan edukatif **Setiap pelajaran berdiri sendiri dan dapat diselesaikan secara terpisah** Repositori ini mendukung beberapa penyedia API: Azure OpenAI, OpenAI, Microsoft Foundry Models, serta penyedia offline seperti Foundry Local dan Ollama.
- Contoh sengaja dibuat sederhana dan berfokus pada pengajaran konsep
- Kualitas kode diseimbangkan dengan kejelasan edukatif
- Setiap pelajaran berdiri sendiri dan dapat diselesaikan secara terpisah
- Repositori ini mendukung beberapa penyedia API: Azure OpenAI, OpenAI, Microsoft Foundry Models, serta penyedia offline seperti Foundry Local dan Ollama.
- Konten multibahasa dengan alur kerja penerjemahan otomatis
- Komunitas Discord yang aktif untuk pertanyaan dan dukungan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->