# AGENTS.md

## Ringkasan Proyek

Repositori ini berisi kurikulum komprehensif 21 pelajaran yang mengajarkan dasar-dasar AI Generatif dan pengembangan aplikasi. Kursus ini dirancang untuk pemula dan mencakup segala hal, mulai dari konsep dasar hingga membangun aplikasi siap produksi.

**Teknologi Utama:**
- Python 3.12+ (Python 3.14.11 direkomendasikan) dengan pustaka: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript dengan Node.js dan pustaka: `openai` (Azure OpenAI dan Microsoft Foundry Models, keduanya melalui `/openai/v1/` endpoint)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK dihentikan pada 2026-08-26; jangan gunakan — gunakan `openai` SDK untuk endpoint Foundry `/openai/v1/` sebagai gantinya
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
Buat lingkungan terpisah untuk pelajaran yang memiliki file persyaratannya sendiri.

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

### Penyiapan/Node.js/TypeScript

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

Semua pelajaran yang memerlukan akses API menggunakan variabel lingkungan yang ditentukan di `.env`:

- `OPENAI_API_KEY` - Untuk OpenAI API
- `OPENAI_IMAGE_MODEL` - Penggantian snapshot gambar OpenAI langsung, opsional (bawaan: `gpt-image-2.5-flare-2026-09-08`; gerbang siklus hidup tetap terbuka)
- `AZURE_OPENAI_API_KEY` - Untuk Azure OpenAI di Microsoft Foundry (Azure OpenAI Service kini menjadi bagian dari Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint Azure OpenAI (endpoint sumber daya Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nama deployment model teks (kandidat kursus: `gpt-6-luna`, versi Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nama deployment model embedding (bawaan kursus: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Deployment gambar terpisah untuk pelajaran 09; jangan pernah gunakan deployment teks
- `AZURE_OPENAI_API_VERSION` - Versi API (bawaan: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Untuk model Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL dasar sumber daya Microsoft Foundry (misalnya `https://<resource-name>.services.ai.azure.com`, tanpa `/models` akhiran) untuk katalog model multi-penyedia; contoh menambahkan `/openai/v1/` dan menggunakan SDK `openai` - Kunci API Microsoft Foundry Models
- `AZURE_INFERENCE_CREDENTIAL` menggantikan (yang telah dihentikan `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Hanya untuk contoh resep Python mandiri Pelajaran 06: `key` (bawaan) atau `entra` menggunakan kredensial Azure CLI. Contoh lain yang menggunakan kunci tidak membaca pengaturan ini.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` deployment yang digunakan oleh resep mandiri Pelajaran 06 dan `temperature` contoh dengan penalaran dinonaktifkan
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` deployment yang digunakan untuk embedding dokumen dan kueri di pelajaran 20

### Konvensi Model (penting)

- **Tinjau penghentian dukungan dan pengakhiran secara terpisah.** Tinjauan bertanggal **2026-12-11** menargetkan **2027-06-11**. Catat penyedia, jalur hosting, versi persis, jenis deployment, tahap siklus hidup, dan tanggal. Label GA atau tanggal yang tidak dicantumkan bukanlah jaminan dukungan. Lihat [daftar periksa siklus hidup penyedia](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandidat migrasi teks adalah `gpt-6-luna`**, yang menggunakan Responses API. Peluncuran GA Azure terverifikasinya pada `2026-09-22` ditambah kebijakan normal dua belas bulan menghasilkan batas penghentian dukungan turunan kebijakan pada `2027-09-22`; jadwal pengakhiran ditetapkan secara terpisah pada `2028-03-11`. Ini mendukung jendela tinjauan, bukan penyelesaian lab langsung. Jangan menyimpulkan tanggal hanya dari string versi. Tanggal pengakhiran versi embedding 1 tidak membuktikan ketersediaannya bagi langganan baru selama jendela tersebut. OpenAI langsung memiliki siklus hidup tersendiri.
- **Dukungan sampling berbeda untuk tiap model.** Latihan Pelajaran 04/dan 06 menggunakan `gpt-6-luna` melalui Chat Completions dengan `reasoning_effort="none"`, `temperature`/`top_p` dan `max_completion_tokens`. Jangan mengirim `max_tokens` atau berasumsi bahwa model penalaran lain menerima pengaturan ini.
- **Pastikan batas keluaran kecil tetap dapat digunakan.** Latihan teks sederhana dengan batas token ketat menonaktifkan penalaran (`reasoning={"effort": "none"}` untuk Responses). Untuk latihan yang memerlukan penalaran, alokasikan token untuk penalaran maupun keluaran yang terlihat. Pertahankan semua item keluaran respons saat mengembalikan hasil fungsi.
- **Pertahankan tujuan yang terblokir.** Latihan SFT Pelajaran 18 dan pelajaran 20 serta/21 untuk generasi Mistral/dan Meta tetap terblokir selama jendela tinjauan. Dukungan inferensi atau RFT bukan pengganti SFT; penerbit lain bukan padanan untuk lab Mistral/dan Meta. Pelajaran 20 membuat ulang semua vektor dokumen dan/indeks FAISS-nya dengan deployment embedding yang sama.
- **Gambar menggunakan deployment dan API terpisah.** Kandidat Python Pelajaran 09/serta migrasi TypeScript menggunakan `gpt-image-2.5-flare` dengan Images API v1, kualitas medium, dan keluaran/base64, tanpa versi API bertanggal atau `response_format`lama. Validasi siklus hidup dan gambar langsung yang pasti tetap terblokir; jalur .NET belum divalidasi.
- **Foundry Local bukan endpoint cloud yang bisa langsung digunakan sebagai pengganti.** Diagnostik teks CLI 0.14.0 yang terverifikasi menggunakan `/v1/chat/completions`, bukan `/openai/v1/responses`cloud. Cakupan dukungan pratinjaunya belum dipastikan. Respons teks Phi yang di-cache tidak memvalidasi embedding, gambar, agen yang dihosting, SFT, Mistral, atau Meta. Jangan pernah menerapkan tanggal pengakhiran yang berlaku untuk hosting Azure pada bobot model yang diunduh.
- **Batasi diagnostik lokal.** `19-slm/python/foundrylocal-chat.py` menemukan port dinamis server yang sudah ada dan ID model yang di-cache tanpa memulai server atau mengunduh model. Gunakan host asli, bukan antarmuka loopback Codespace atau kontainer.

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

### Bekerja dengan Berbagai Jenis Pelajaran

- **"Pelajaran "Learn**: Berfokus pada dokumentasi README.md dan konsep
- **"Pelajaran "Build**: Menyertakan contoh kode yang berfungsi dalam Python dan TypeScript
- Setiap pelajaran memiliki README.md berisi teori, panduan kode, dan tautan ke konten video

## Pedoman Gaya Kode

### Python

- Gunakan `python-dotenv` untuk mengelola variabel lingkungan
- Impor `openai` pustaka untuk interaksi API
- Gunakan `pylint` untuk linting (beberapa contoh menyertakan `# pylint: disable=all` demi kesederhanaan)
- Ikuti konvensi penamaan PEP 8
- Simpan kredensial API di `.env` file, jangan pernah di dalam kode

### TypeScript

- Gunakan `dotenv` paket untuk variabel lingkungan
- Konfigurasi TypeScript di `tsconfig.json` untuk setiap aplikasi
- Gunakan `openai` paket untuk Azure OpenAI dan Microsoft Foundry Models (arahkan klien ke `/openai/v1/` endpoint). Panggil `client.responses.create` untuk contoh teks dan pemanggilan fungsi yang menggunakan `gpt-6-luna`; gunakan `client.chat.completions.create` untuk model khusus penyedia dan demo suhu yang dikonfigurasi secara eksplisit
- Gunakan `nodemon` untuk pengembangan dengan muat ulang otomatis
- Bangun sebelum menjalankan: `npm run build` lalu `npm start`

### Konvensi Umum

- Buat contoh kode yang sederhana dan edukatif
- Sertakan komentar yang menjelaskan konsep utama
- Kode setiap pelajaran harus mandiri dan dapat dijalankan
- Gunakan penamaan yang konsisten: `aoai-` awalan untuk Azure OpenAI, `oai-` untuk OpenAI API, `githubmodels-` untuk Microsoft Foundry Models (awalan lama yang dipertahankan dari era GitHub Models)

## Pedoman Dokumentasi

### Gaya Markdown

- Gunakan tautan Markdown yang deskriptif, dengan teks tautan dalam tanda kurung siku dan URL dalam tanda kurung
- Tautan relatif harus diawali dengan `./` atau `../`
- Semua tautan ke domain Microsoft harus menyertakan ID pelacakan: `?WT.mc_id=academic-105485-koreyst`
- Tautan ke dalam direktori `translations/` yang dihasilkan tidak memerlukan ID pelacakan; file tujuan tetap harus tersedia
- Jangan gunakan lokal khusus negara di URL (hindari `/en-us/`)
- Gambar disimpan di folder `./images` dengan nama yang deskriptif
- Gunakan huruf, angka, dan tanda hubung bahasa Inggris pada nama file

### Dukungan Terjemahan

- Repositori mendukung lebih dari 40 bahasa melalui GitHub Actions otomatis
- Terjemahan disimpan di direktori `translations/` direktori
- Jangan kirimkan terjemahan parsial
- Terjemahan mesin tidak diterima
- Gambar terjemahan disimpan di direktori `translated_images/` direktori

## Pengujian dan Validasi

### Pemeriksaan Sebelum Pengajuan

Repositori ini menggunakan GitHub Actions untuk validasi. Sebelum mengirimkan PR:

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
   - Jika berlaku, uji dengan Azure OpenAI dan OpenAI API
   - Pastikan contoh berfungsi dengan Microsoft Foundry Models jika didukung

### Pengujian Otomatis

Jalankan pengujian utilitas bersama dan pemeriksaan regresi contoh ilmiah dari akar repositori:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Pemeriksaan ilmiah menjalankan kode notebook dengan pustaka numerik sungguhan dan respons penyedia
sintetis. Pemeriksaan ini tidak memvalidasi ketersediaan model langsung, kredensial, atau
perilaku layanan. Pisahkan pemeriksaan penyedia langsung dan jangan pernah mengirimkan rahasianya.
Pengujian permintaan model menggunakan OpenAI SDK Python yang sesungguhnya dengan transport HTTP tiruan;
pengujian ini memvalidasi serialisasi permintaan dan penanganan respons, bukan inferensi yang dihosting.

## Pedoman Pull Request

### Sebelum Mengirimkan

1. Jika berlaku, uji perubahan kode dalam Python dan TypeScript
2. Jalankan validasi Markdown (dipicu secara otomatis pada PR)
3. Pastikan ID pelacakan disertakan pada semua URL Microsoft
4. Pastikan tautan relatif valid
5. Pastikan gambar dirujuk dengan benar

### Format Judul PR

- Gunakan judul yang deskriptif: `[Lesson 06] Fix Python example typo` atau `Update README for lesson 08`
- Cantumkan nomor issue jika berlaku: `Fixes #123`

### Deskripsi PR

- Jelaskan perubahan yang dibuat dan alasannya
- Tautkan issue terkait
- Untuk perubahan kode, sebutkan contoh mana yang telah diuji
- Untuk PR terjemahan, sertakan semua file agar terjemahan lengkap

### Persyaratan Kontribusi

- Tanda tangani Microsoft CLA (otomatis pada PR pertama)
- Fork repositori ke akun Anda sebelum membuat perubahan
- Satu PR untuk setiap perubahan logis (jangan gabungkan perbaikan yang tidak berkaitan)
- Jika memungkinkan, buat PR tetap terfokus dan kecil

## Alur Kerja Umum

### Menambahkan Contoh Kode Baru

1. Buka direktori pelajaran yang sesuai
2. Buat contoh di `python/` atau `typescript/` subdirektori
3. Ikuti konvensi penamaan: `{provider}-{example-name}.{py|ts|js}`
4. Uji dengan kredensial API yang sebenarnya
5. Dokumentasikan variabel lingkungan baru apa pun di README pelajaran

### Memperbarui Dokumentasi

1. Edit README.md di direktori pelajaran
2. Ikuti pedoman Markdown (ID pelacakan, tautan relatif)
3. Pembaruan terjemahan ditangani oleh GitHub Actions (jangan edit secara manual)
4. Pastikan semua tautan valid

### Bekerja dengan Dev Containers

1. Repositori menyertakan `.devcontainer/devcontainer.json`
2. Skrip pascapembuatan menginstal dependensi Python secara otomatis
3. Ekstensi untuk Python dan Jupyter telah dikonfigurasi sebelumnya
4. Lingkungan ini didasarkan pada `mcr.microsoft.com/devcontainers/universal:2.13`, dengan Python 3.14.11 dipilih oleh fitur Python

## Deployment dan Penerbitan

Ini adalah repositori pembelajaran — tidak ada proses deployment. Kurikulum ini digunakan melalui:

1. **Repositori GitHub**: Akses langsung ke kode dan dokumentasi
2. **GitHub Codespaces**: Lingkungan pengembangan instan dengan konfigurasi yang sudah disiapkan
3. **Microsoft Learn**: Konten dapat disindikasikan ke platform pembelajaran resmi
4. **docsify**: Situs dokumentasi yang dibuat dari Markdown (lihat `docsifytopdf.js` dan `package.json`)

### Membangun Situs Dokumentasi

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Pemecahan Masalah

### Masalah Umum

**Kesalahan Impor Python**:
- Pastikan lingkungan virtual sudah diaktifkan
- Jalankan `pip install -r requirements.txt`
- Pastikan versi Python adalah 3.12 atau lebih baru (direkomendasikan versi 3.14.11)

**Kesalahan Build TypeScript**:
- Jalankan `npm install` di direktori aplikasi yang sesuai
- Pastikan versi Node.js kompatibel
- Hapus `node_modules` dan instal ulang jika perlu

**Kesalahan Autentikasi API**:
- Pastikan `.env` file ada dan memiliki nilai yang benar
- Pastikan kunci API valid dan belum kedaluwarsa
- Pastikan URL endpoint sudah benar untuk wilayah Anda

**Variabel Lingkungan yang Hilang**:
- Salin `.env.copy` ke `.env`
- Isi semua nilai yang diperlukan untuk pelajaran yang sedang Anda kerjakan
- Mulai ulang aplikasi setelah memperbarui `.env`

## Sumber Daya Tambahan

- [Panduan Penyiapan Kursus](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Panduan Kontribusi](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kode Etik](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Kebijakan Keamanan](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Kumpulan Contoh Kode Tingkat Lanjut](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Catatan Khusus Proyek

- Ini adalah **repositori edukasi** yang berfokus pada pembelajaran, bukan kode produksi
- Contoh sengaja dibuat sederhana dan berfokus pada pengajaran konsep
- Kualitas kode diseimbangkan dengan kejelasan edukatif
- Setiap pelajaran berdiri sendiri dan dapat diselesaikan secara mandiri
- Repositori ini mendukung beberapa penyedia API: Azure OpenAI, OpenAI, Microsoft Foundry Models, serta penyedia offline seperti Foundry Local dan Ollama
- Konten tersedia dalam berbagai bahasa dengan alur kerja penerjemahan otomatis
- Komunitas aktif di Discord untuk pertanyaan dan dukungan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->