# AGENTS.md

## Gambaran Keseluruhan Projek

Repositori ini mengandungi kurikulum menyeluruh dengan 21 pelajaran yang mengajar asas AI Generatif dan pembangunan aplikasi. Kursus ini direka untuk pemula dan merangkumi segala-galanya daripada konsep asas hingga membina aplikasi yang sedia untuk pengeluaran.

**Teknologi Utama:**
- Python 3.9+ dengan pustaka: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript dengan Node.js dan pustaka: `openai` (Azure OpenAI dan Microsoft Foundry Models, kedua-duanya melalui titik akhir `/openai/v1/` tersebut)
- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) telah dihentikan pada 2026-08-26; jangan gunakannya - gunakan SDK `openai` dengan titik akhir Foundry `/openai/v1/` sebagai gantian
- Azure OpenAI Service, OpenAI API dan Microsoft Foundry Models (GitHub Models telah dihentikan pada akhir Julai 2026)
- Jupyter Notebooks untuk pembelajaran interaktif
- Dev Containers untuk persekitaran pembangunan yang konsisten

**Struktur Repositori:**
- 21 direktori pelajaran bernombor (00-21) yang mengandungi README, contoh kod dan tugasan
- Pelbagai pelaksanaan: contoh Python, TypeScript dan kadangkala .NET
- Direktori terjemahan dengan lebih 40 versi bahasa
- Konfigurasi berpusat melalui fail `.env` tersebut (gunakan `.env.copy` sebagai templat)

## Perintah Persediaan

### Persediaan Awal Repositori

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Persediaan Persekitaran Python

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

### Node.js/Persediaan TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Persediaan Dev Container (Disyorkan)

Repositori ini menyediakan konfigurasi `.devcontainer` untuk GitHub Codespaces atau VS Code Dev Containers:

1. Buka repositori dalam GitHub Codespaces atau VS Code dengan sambungan Dev Containers
2. Dev Container akan secara automatik:
   - Memasang kebergantungan Python daripada `requirements.txt`
   - Menjalankan skrip pascapenciptaan (`.devcontainer/post-create.sh`)
   - Menyediakan kernel Jupyter

## Aliran Kerja Pembangunan

### Pemboleh Ubah Persekitaran

Semua pelajaran yang memerlukan akses API menggunakan pemboleh ubah persekitaran yang ditakrifkan dalam `.env`:

- `OPENAI_API_KEY` - Untuk OpenAI API
- `AZURE_OPENAI_API_KEY` - Untuk Azure OpenAI dalam Microsoft Foundry (Azure OpenAI Service kini sebahagian daripada Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL titik akhir Azure OpenAI (titik akhir sumber Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nama penempatan model pelengkapan sembang (lalai kursus: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nama penempatan model pembenaman (lalai kursus: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versi API (lalai: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Untuk model Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL asas sumber Microsoft Foundry (cth. `https://<resource-name>.services.ai.azure.com`, tanpa akhiran `/models` tersebut) untuk katalog model berbilang penyedia; contoh menambahkan `/openai/v1/` dan menggunakan SDK `openai` tersebut
- `AZURE_INFERENCE_CREDENTIAL` - Kunci API Microsoft Foundry Models (menggantikan yang telah dihentikan: `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model bukan penaakulan (cth. `Llama-3.3-70B-Instruct`) yang digunakan oleh contoh `temperature` kerana model penaakulan tidak menyokong kawalan pensampelan

### Konvensyen model (penting)

- **Model sembang lalai ialah `gpt-5-mini`** - model **penaakulan** semasa yang belum ditamatkan. Setakat 2026, model "mini" lama yang menyokong suhu (`gpt-4o-mini`, `gpt-4.1-mini`) sedang *ditamatkan*, jadi kurikulum ini menyeragamkan penggunaan keluarga GPT-5.
- **Model penaakulan menolak `temperature` dan `top_p`**, dan menggunakan `max_output_tokens` (Responses API) / `max_completion_tokens` (pelengkapan sembang) sebagai ganti `max_tokens`. **Jangan** tambahkan `temperature`/`top_p`/`max_tokens` pada contoh yang memanggil `gpt-5-mini`.
- **Untuk menunjukkan `temperature`**, contoh menggunakan model **Llama** tersebut (`Llama-3.3-70B-Instruct`) melalui titik akhir Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Pandu model penaakulan menggunakan kejuruteraan prom dan kawalan penaakulan dan bukannya tetapan pensampelan.
- **Penalaan halus (pelajaran 18)** mengekalkan `gpt-4.1-mini`: GPT-5 hanya menyokong penalaan halus pengukuhan (RFT), bukan penalaan halus terselia (SFT) yang ditunjukkan di situ.
- Pelajaran 20 (Mistral) dan 21 (Meta) mengekalkan `temperature`/`max_tokens` kerana kedua-duanya menyasarkan model Mistral/Llama yang menyokongnya.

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

### Bekerja dengan Pelbagai Jenis Pelajaran

- **"Pelajaran Learn"**: Tumpu pada dokumentasi README.md dan konsep
- **"Pelajaran Build"**: Merangkumi contoh kod yang berfungsi dalam Python dan TypeScript
- Setiap pelajaran mempunyai README.md yang mengandungi teori, panduan kod dan pautan ke kandungan video

## Garis Panduan Gaya Kod

### Python

- Gunakan `python-dotenv` untuk pengurusan pemboleh ubah persekitaran
- Import pustaka `openai` untuk interaksi API
- Gunakan `pylint` untuk linting (sesetengah contoh menyertakan `# pylint: disable=all` demi kesederhanaan)
- Ikuti konvensyen penamaan PEP 8
- Simpan kelayakan API dalam fail `.env` jangan sekali-kali dalam kod

### TypeScript

- Gunakan pakej `dotenv` untuk pemboleh ubah persekitaran
- Konfigurasi TypeScript dalam `tsconfig.json` untuk setiap aplikasi
- Gunakan pakej `openai` untuk kedua-dua Azure OpenAI dan Microsoft Foundry Models (halakan klien ke titik akhir `/openai/v1/` tersebut). Panggil `client.responses.create` untuk model OpenAI seperti `gpt-5-mini`; gunakan `client.chat.completions.create` untuk model bukan OpenAI (cth. Llama, Mistral) dan untuk demo `temperature` tersebut
- Gunakan `nodemon` untuk pembangunan dengan pemuatan semula automatik
- Bina sebelum menjalankan: `npm run build` kemudian `npm start`

### Konvensyen Umum

- Pastikan contoh kod ringkas dan bersifat pendidikan
- Sertakan komen yang menerangkan konsep utama
- Kod setiap pelajaran hendaklah lengkap dengan sendirinya dan boleh dijalankan
- Gunakan penamaan yang konsisten: `aoai-` awalan untuk Azure OpenAI, `oai-` untuk OpenAI API, `githubmodels-` untuk Microsoft Foundry Models (awalan lama dikekalkan daripada era GitHub Models)

## Garis Panduan Dokumentasi

### Gaya Markdown

- Semua URL mesti dibungkus dalam format `[text](../../url)` tanpa ruang tambahan
- Pautan relatif mesti bermula dengan `./` atau `../`
- Semua pautan ke domain Microsoft mesti menyertakan ID penjejakan: `?WT.mc_id=academic-105485-koreyst`
- Tiada lokal khusus negara dalam URL (elakkan `/en-us/`)
- Imej disimpan dalam folder `./images` dengan nama yang deskriptif
- Gunakan aksara bahasa Inggeris, nombor dan sempang dalam nama fail

### Sokongan Terjemahan

- Repositori menyokong lebih 40 bahasa melalui GitHub Actions automatik
- Terjemahan disimpan dalam direktori `translations/` tersebut
- Jangan hantar terjemahan separa
- Terjemahan mesin tidak diterima
- Imej terjemahan disimpan dalam direktori `translated_images/` tersebut

## Pengujian dan Pengesahan

### Semakan Sebelum Penghantaran

Repositori ini menggunakan GitHub Actions untuk pengesahan. Sebelum menghantar PR:

1. **Semak Pautan Markdown**:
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
   - Sahkan pemboleh ubah persekitaran dikonfigurasikan dengan betul
   - Semak bahawa kunci API berfungsi dengan contoh kod

3. **Contoh Kod**:
   - Pastikan semua kod berjalan tanpa ralat
   - Uji dengan Azure OpenAI dan OpenAI API apabila berkenaan
   - Sahkan contoh berfungsi dengan Microsoft Foundry Models apabila disokong

### Tiada Ujian Automatik

Ini ialah repositori pendidikan yang tertumpu pada tutorial dan contoh. Tiada ujian unit atau ujian integrasi untuk dijalankan. Pengesahan terutamanya melibatkan:
- Pengujian manual contoh kod
- GitHub Actions untuk pengesahan Markdown
- Semakan kandungan pendidikan oleh komuniti

## Garis Panduan Pull Request

### Sebelum Menghantar

1. Uji perubahan kod dalam Python dan TypeScript apabila berkenaan
2. Jalankan pengesahan Markdown (dicetuskan secara automatik pada PR)
3. Pastikan ID penjejakan ada pada semua URL Microsoft
4. Semak bahawa pautan relatif adalah sah
5. Sahkan imej dirujuk dengan betul

### Format Tajuk PR

- Gunakan tajuk deskriptif: `[Lesson 06] Fix Python example typo` atau `Update README for lesson 08`
- Rujuk nombor isu apabila berkenaan: `Fixes #123`

### Perihalan PR

- Terangkan apa yang diubah dan sebabnya
- Pautkan kepada isu berkaitan
- Untuk perubahan kod, nyatakan contoh yang telah diuji
- Untuk PR terjemahan, sertakan semua fail bagi terjemahan yang lengkap

### Keperluan Sumbangan

- Tandatangani Microsoft CLA (automatik pada PR pertama)
- Fork repositori ke akaun anda sebelum membuat perubahan
- Satu PR bagi setiap perubahan logik (jangan gabungkan pembaikan yang tidak berkaitan)
- Pastikan PR tertumpu dan kecil apabila boleh

## Aliran Kerja Lazim

### Menambah Contoh Kod Baharu

1. Pergi ke direktori pelajaran yang sesuai
2. Cipta contoh dalam subdirektori `python/` atau `typescript/` tersebut
3. Ikuti konvensyen penamaan: `{provider}-{example-name}.{py|ts|js}`
4. Uji dengan kelayakan API sebenar
5. Dokumentasikan sebarang pemboleh ubah persekitaran baharu dalam README pelajaran

### Mengemas Kini Dokumentasi

1. Edit README.md dalam direktori pelajaran
2. Ikuti garis panduan Markdown (ID penjejakan, pautan relatif)
3. Kemas kini terjemahan dikendalikan oleh GitHub Actions (jangan edit secara manual)
4. Uji bahawa semua pautan adalah sah

### Bekerja dengan Dev Containers

1. Repositori menyertakan `.devcontainer/devcontainer.json`
2. Skrip pascapenciptaan memasang kebergantungan Python secara automatik
3. Sambungan untuk Python dan Jupyter telah dikonfigurasikan terlebih dahulu
4. Persekitaran berasaskan `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Penempatan dan Penerbitan

Ini ialah repositori pembelajaran - tiada proses penempatan. Kurikulum ini digunakan melalui:

1. **Repositori GitHub**: Akses terus kepada kod dan dokumentasi
2. **GitHub Codespaces**: Persekitaran pembangunan segera dengan persediaan yang telah dikonfigurasikan
3. **Microsoft Learn**: Kandungan mungkin disindikasikan ke platform pembelajaran rasmi
4. **docsify**: Laman dokumentasi yang dibina daripada Markdown (lihat `docsifytopdf.js` dan `package.json`)

### Membina Laman Dokumentasi

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Penyelesaian Masalah

### Masalah Lazim

**Ralat Import Python**:
- Pastikan persekitaran maya diaktifkan
- Jalankan `pip install -r requirements.txt`
- Semak bahawa versi Python ialah 3.9+

**Ralat Binaan TypeScript**:
- Jalankan `npm install` dalam direktori aplikasi yang berkenaan
- Semak bahawa versi Node.js serasi
- Kosongkan `node_modules` dan pasang semula jika perlu

**Ralat Pengesahan API**:
- Sahkan bahawa fail `.env` wujud dan mempunyai nilai yang betul
- Semak bahawa kunci API sah dan belum tamat tempoh
- Pastikan URL titik akhir betul untuk rantau anda

**Pemboleh Ubah Persekitaran Tiada**:
- Salin `.env.copy` ke `.env`
- Isi semua nilai yang diperlukan untuk pelajaran yang sedang anda kerjakan
- Mulakan semula aplikasi anda selepas mengemas kini `.env`

## Sumber Tambahan

- [Panduan Persediaan Kursus](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Garis Panduan Sumbangan](./CONTRIBUTING.md)
- [Tatakelakuan](./CODE_OF_CONDUCT.md)
- [Dasar Keselamatan](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Koleksi Contoh Kod Lanjutan](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Nota Khusus Projek

- Ini ialah **repositori pendidikan** yang tertumpu pada pembelajaran, bukan kod pengeluaran
- Contoh sengaja diringkaskan dan tertumpu pada pengajaran konsep
- Kualiti kod diseimbangkan dengan kejelasan pendidikan
- Setiap pelajaran lengkap dengan sendirinya dan boleh diselesaikan secara berasingan
- Repositori ini menyokong pelbagai penyedia API: Azure OpenAI, OpenAI, Microsoft Foundry Models dan penyedia luar talian seperti Foundry Local dan Ollama
- Kandungan tersedia dalam pelbagai bahasa dengan aliran kerja terjemahan automatik
- Komuniti aktif di Discord untuk pertanyaan dan sokongan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->