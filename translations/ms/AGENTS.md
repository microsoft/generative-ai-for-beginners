# AGENTS.md

## Gambaran Keseluruhan Projek

Repositori ini mengandungi kurikulum komprehensif 21 pelajaran yang mengajarkan asas AI Generatif dan pembangunan aplikasi. Kursus ini direka untuk pemula dan merangkumi segala-galanya daripada konsep asas hingga membina aplikasi sedia produksi.

**Teknologi Utama:**
- Python 3.12+ (Python 3.14.11 disyorkan) dengan pustaka: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript dengan Node.js dan pustaka: `openai` (Azure OpenAI dan Microsoft Foundry Models, kedua-duanya melalui `/openai/v1/` titik akhir)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK telah ditamatkan pada 2026-08-26; jangan gunakannya - gunakan `openai` SDK dengan titik akhir Foundry `/openai/v1/` sebaliknya
- Azure OpenAI Service, OpenAI API dan Microsoft Foundry Models (GitHub Models telah ditamatkan pada penghujung Julai 2026)
- Jupyter Notebooks untuk pembelajaran interaktif
- Dev Containers untuk persekitaran pembangunan yang konsisten

**Struktur Repositori:**
- 21 direktori pelajaran bernombor (00-21) yang mengandungi README, contoh kod dan tugasan
- Pelbagai pelaksanaan: contoh Python, TypeScript dan kadangkala .NET
- Direktori terjemahan dengan lebih 40 versi bahasa
- Konfigurasi berpusat melalui fail `.env` fail (gunakan `.env.copy` sebagai templat)

## Arahan Persediaan

### Persediaan Repositori Awal

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Persediaan Persekitaran Python

Gunakan Python 3.14.11 untuk persekitaran baharu. Python 3.12 ialah versi minimum yang disokong.
Cipta persekitaran berasingan untuk pelajaran yang mempunyai fail keperluan masing-masing.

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

Repositori ini menyertakan `.devcontainer` konfigurasi untuk GitHub Codespaces atau VS Code Dev Containers:

1. Buka repositori dalam GitHub Codespaces atau VS Code dengan sambungan Dev Containers
2. Dev Container akan secara automatik:
   - Memasang kebergantungan Python daripada `requirements.txt`
   - Menjalankan skrip selepas penciptaan (`.devcontainer/post-create.sh`)
   - Menyediakan kernel Jupyter

## Aliran Kerja Pembangunan

### Pemboleh Ubah Persekitaran

Semua pelajaran yang memerlukan akses API menggunakan pemboleh ubah persekitaran yang ditakrifkan dalam `.env`:

- `OPENAI_API_KEY` - Untuk OpenAI API
- `AZURE_OPENAI_API_KEY` - Untuk Azure OpenAI dalam Microsoft Foundry (Azure OpenAI Service kini merupakan sebahagian daripada Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL titik akhir Azure OpenAI (Titik akhir sumber Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nama penggunaan model pelengkapan sembang (lalai kursus: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nama penggunaan model pembenaman (lalai kursus: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Versi API (lalai: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Untuk model Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL asas sumber Microsoft Foundry (cth. `https://<resource-name>.services.ai.azure.com`, tanpa `/models` akhiran) untuk katalog model berbilang penyedia; sampel menambah `/openai/v1/` dan menggunakan `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Kunci API Microsoft Foundry Models (menggantikan yang telah ditamatkan `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model tanpa penaakulan (cth. `Llama-3.3-70B-Instruct`) yang digunakan oleh `temperature` contoh, kerana model penaakulan tidak menyokong kawalan pensampelan

### Konvensyen model (penting)

- **Model sembang lalai ialah `gpt-5-mini`** - model semasa yang tidak ditamatkan **penaakulan** model. Setakat 2026, model "mini" lama yang menyokong temperature (`gpt-4o-mini`, `gpt-4.1-mini`) sedang *ditamatkan*, jadi kurikulum ini menggunakan keluarga GPT-5 sebagai piawaian.
- **Model penaakulan menolak `temperature` dan `top_p`**, dan menggunakan `max_output_tokens` (Responses API) / `max_completion_tokens` (pelengkapan sembang) daripada `max_tokens`. Jangan **sekali-kali** menambah `temperature`/`top_p`/`max_tokens` pada sampel yang memanggil `gpt-5-mini`.
- **Untuk menunjukkan `temperature`**, sampel menggunakan model **Llama** melalui (`Llama-3.3-70B-Instruct`) titik akhir Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Pandu model penaakulan dengan kejuruteraan gesaan + kawalan penaakulan, bukannya tombol pensampelan.
- **Penalaan halus (pelajaran 18)** mengekalkan `gpt-4.1-mini`: GPT-5 hanya menyokong penalaan halus pengukuhan (RFT), bukan penalaan halus terselia (SFT) yang ditunjukkan di situ.
- Pelajaran 20 (Mistral) dan 21 (Meta) mengekalkan `temperature`/`max_tokens` kerana pelajaran tersebut menyasarkan model Mistral/dan Llama, yang menyokongnya.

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

### Bekerja dengan Jenis Pelajaran yang Berbeza

- **"Pelajaran "Learn"**: Fokus pada dokumentasi README.md dan konsep
- **"Pelajaran "Build"**: Sertakan contoh kod berfungsi dalam Python dan TypeScript
- Setiap pelajaran mempunyai README.md yang mengandungi teori, panduan kod dan pautan ke kandungan video

## Garis Panduan Gaya Kod

### Python

- Gunakan `python-dotenv` untuk mengurus pemboleh ubah persekitaran
- Import pustaka `openai` untuk interaksi API
- Gunakan `pylint` untuk lint (sesetengah contoh menyertakan `# pylint: disable=all` demi kesederhanaan)
- Patuhi konvensyen penamaan PEP 8
- Simpan kelayakan API dalam fail `.env` , bukan dalam kod

### TypeScript

- Gunakan `dotenv` pakej untuk pemboleh ubah persekitaran
- Konfigurasi TypeScript dalam `tsconfig.json` bagi setiap aplikasi
- Gunakan pakej `openai` untuk Azure OpenAI dan Microsoft Foundry Models (arahkan klien ke `/openai/v1/` titik akhir). Panggil `client.responses.create` untuk model OpenAI seperti `gpt-5-mini`; gunakan `client.chat.completions.create` untuk model bukan OpenAI (cth. Llama, Mistral) dan untuk `temperature` demo
- Gunakan `nodemon` untuk pembangunan dengan muat semula automatik
- Bina sebelum menjalankan: `npm run build` kemudian `npm start`

### Konvensyen Umum

- Pastikan contoh kod ringkas dan bersifat pendidikan
- Sertakan ulasan yang menerangkan konsep utama
- Kod bagi setiap pelajaran hendaklah kendiri dan boleh dijalankan
- Gunakan penamaan yang konsisten: `aoai-` awalan untuk Azure OpenAI, `oai-` untuk OpenAI API, `githubmodels-` untuk Microsoft Foundry Models (awalan legasi yang dikekalkan daripada era GitHub Models)

## Garis Panduan Dokumentasi

### Gaya Markdown

- Gunakan pautan Markdown yang jelas, dengan teks pautan dalam kurungan siku dan URL dalam kurungan biasa
- Pautan relatif mesti bermula dengan `./` atau `../`
- Semua pautan ke domain Microsoft mesti menyertakan ID penjejakan: `?WT.mc_id=academic-105485-koreyst`
- Pautan ke dalam direktori terjana `translations/` tidak memerlukan ID penjejakan; fail sasaran tetap mesti wujud
- Jangan gunakan lokal khusus negara dalam URL (elakkan `/en-us/`)
- Imej disimpan dalam folder `./images` dengan nama yang jelas
- Gunakan aksara Inggeris, nombor dan tanda sempang dalam nama fail

### Sokongan Terjemahan

- Repositori menyokong lebih 40 bahasa melalui GitHub Actions automatik
- Terjemahan disimpan dalam `translations/` direktori
- Jangan serahkan terjemahan separa
- Terjemahan mesin tidak diterima
- Imej terjemahan disimpan dalam `translated_images/` direktori

## Ujian dan Pengesahan

### Pemeriksaan Sebelum Penyerahan

Repositori ini menggunakan GitHub Actions untuk pengesahan. Sebelum menyerahkan PR:

1. **Periksa Pautan Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Ujian Manual**:
   - Uji contoh Python: Aktifkan venv dan jalankan skrip
   - Uji contoh TypeScript: `npm install`, `npm run build`, `npm start`
   - Sahkan pemboleh ubah persekitaran dikonfigurasikan dengan betul
   - Periksa sama ada kunci API berfungsi dengan contoh kod

3. **Contoh Kod**:
   - Pastikan semua kod berjalan tanpa ralat
   - Uji dengan Azure OpenAI dan OpenAI API jika berkenaan
   - Sahkan contoh berfungsi dengan Microsoft Foundry Models jika disokong

### Ujian Automatik

Jalankan ujian utiliti kongsi dan pemeriksaan regresi sampel saintifik dari akar repositori:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Pemeriksaan saintifik menjalankan kod notebook dengan pustaka berangka sebenar dan respons penyedia
sintetik. Pemeriksaan ini tidak mengesahkan ketersediaan model langsung, kelayakan atau
tingkah laku perkhidmatan. Asingkan pemeriksaan penyedia langsung dan jangan sekali-kali komit rahsianya.

## Garis Panduan Permintaan Tarik

### Sebelum Menghantar

1. Uji perubahan kod dalam Python dan TypeScript jika berkenaan
2. Jalankan pengesahan Markdown (dicetuskan secara automatik pada PR)
3. Pastikan ID penjejakan disertakan pada semua URL Microsoft
4. Pastikan pautan relatif sah
5. Sahkan imej dirujuk dengan betul

### Format Tajuk PR

- Gunakan tajuk yang jelas: `[Lesson 06] Fix Python example typo` atau `Update README for lesson 08`
- Rujuk nombor isu jika berkenaan: `Fixes #123`

### Perihalan PR

- Terangkan perkara yang diubah dan sebabnya
- Pautkan isu berkaitan
- Bagi perubahan kod, nyatakan contoh yang diuji
- Bagi PR terjemahan, sertakan semua fail untuk terjemahan lengkap

### Keperluan Sumbangan

- Tandatangani Microsoft CLA (automatik pada PR pertama)
- Fork repositori ke akaun anda sebelum membuat perubahan
- Satu PR bagi setiap perubahan logik (jangan gabungkan pembaikan yang tidak berkaitan)
- Pastikan PR tertumpu dan kecil jika boleh

## Aliran Kerja Lazim

### Menambah Contoh Kod Baharu

1. Pergi ke direktori pelajaran yang sesuai
2. Cipta contoh dalam subdirektori `python/` atau `typescript/` subdirektori
3. Ikuti konvensyen penamaan: `{provider}-{example-name}.{py|ts|js}`
4. Uji dengan kelayakan API sebenar
5. Dokumentasikan sebarang pemboleh ubah persekitaran baharu dalam README pelajaran

### Mengemas Kini Dokumentasi

1. Edit README.md dalam direktori pelajaran
2. Ikuti garis panduan Markdown (ID penjejakan, pautan relatif)
3. Pengemaskinian terjemahan dikendalikan oleh GitHub Actions (jangan edit secara manual)
4. Uji kesahihan semua pautan

### Bekerja dengan Dev Containers

1. Repositori menyertakan `.devcontainer/devcontainer.json`
2. Skrip selepas penciptaan memasang kebergantungan Python secara automatik
3. Sambungan untuk Python dan Jupyter telah diprakonfigurasi
4. Persekitaran berdasarkan `mcr.microsoft.com/devcontainers/universal:2.13`, dengan Python 3.14.11 dipilih oleh ciri Python

## Penggunaan dan Penerbitan

Ini ialah repositori pembelajaran - tiada proses penggunaan. Kurikulum ini digunakan melalui:

1. **Repositori GitHub**: Akses terus kepada kod dan dokumentasi
2. **GitHub Codespaces**: Persekitaran pembangunan segera dengan persediaan yang telah diprakonfigurasi
3. **Microsoft Learn**: Kandungan mungkin disindiketkan ke platform pembelajaran rasmi
4. **docsify**: Tapak dokumentasi yang dibina daripada Markdown (lihat `docsifytopdf.js` dan `package.json`)

### Membina Tapak Dokumentasi

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Penyelesaian Masalah

### Isu Lazim

**Ralat Import Python**:
- Pastikan persekitaran maya diaktifkan
- Jalankan `pip install -r requirements.txt`
- Pastikan versi Python ialah 3.12 atau lebih baharu (3.14.11 disyorkan)

**Ralat Binaan TypeScript**:
- Jalankan `npm install` dalam direktori aplikasi tertentu
- Pastikan versi Node.js serasi
- Kosongkan `node_modules` dan pasang semula jika perlu

**Ralat Pengesahan API**:
- Sahkan fail `.env` wujud dan mengandungi nilai yang betul
- Pastikan kunci API sah dan belum tamat tempoh
- Pastikan URL titik akhir betul untuk rantau anda

**Pemboleh Ubah Persekitaran Tiada**:
- Salin `.env.copy` ke `.env`
- Isi semua nilai yang diperlukan untuk pelajaran yang sedang anda kerjakan
- Mulakan semula aplikasi selepas mengemas kini `.env`

## Sumber Tambahan

- [Panduan Persediaan Kursus](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Garis Panduan Penyumbang](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Tata Kelakuan](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Dasar Keselamatan](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Koleksi Contoh Kod Lanjutan](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Nota Khusus Projek

- Ini ialah repositori **pendidikan** yang memfokuskan pembelajaran, bukan kod produksi
- Contoh sengaja dibuat ringkas dan tertumpu pada pengajaran konsep
- Kualiti kod diseimbangkan dengan kejelasan pendidikan
- Setiap pelajaran kendiri dan boleh diselesaikan secara berasingan
- Repositori ini menyokong berbilang penyedia API: Azure OpenAI, OpenAI, Microsoft Foundry Models dan penyedia luar talian seperti Foundry Local dan Ollama
- Kandungan berbilang bahasa dengan aliran kerja terjemahan automatik
- Komuniti aktif di Discord untuk pertanyaan dan sokongan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->