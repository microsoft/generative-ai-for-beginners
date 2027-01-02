# AGENTS.md

## Gambaran Keseluruhan Projek

Repositori ini mengandungi kurikulum komprehensif 21 pelajaran yang mengajarkan asas AI Generatif dan pembangunan aplikasi. Kursus ini direka untuk pemula dan merangkumi segala-galanya daripada konsep asas hingga pembinaan aplikasi yang sedia untuk produksi.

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
- Direktori terjemahan dengan lebih daripada 40 versi bahasa
- Konfigurasi berpusat melalui `.env` fail (gunakan `.env.copy` sebagai templat)

## Arahan Persediaan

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

Gunakan Python 3.14.11 untuk persekitaran baharu. Python 3.12 ialah versi minimum yang disokong.
Cipta persekitaran berasingan untuk pelajaran yang mempunyai fail keperluan tersendiri.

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

Repositori ini menyertakan konfigurasi `.devcontainer` untuk GitHub Codespaces atau VS Code Dev Containers:

1. Buka repositori dalam GitHub Codespaces atau VS Code dengan sambungan Dev Containers
2. Dev Container akan melaksanakan perkara berikut secara automatik:
   - Pasang kebergantungan Python daripada `requirements.txt`
   - Jalankan skrip selepas penciptaan (`.devcontainer/post-create.sh`)
   - Sediakan kernel Jupyter

## Aliran Kerja Pembangunan

### Pemboleh Ubah Persekitaran

Semua pelajaran yang memerlukan akses API menggunakan pemboleh ubah persekitaran yang ditakrifkan dalam `.env`:

- `OPENAI_API_KEY` - Untuk OpenAI API
- `OPENAI_IMAGE_MODEL` - Pilihan untuk mengatasi syot kilat imej OpenAI secara langsung (lalai: `gpt-image-2.5-flare-2026-09-08`; gerbang kitar hayat kekal terbuka)
- `AZURE_OPENAI_API_KEY` - Untuk Azure OpenAI dalam Microsoft Foundry (Azure OpenAI Service kini sebahagian daripada Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL titik akhir Azure OpenAI (Titik akhir sumber Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nama pelaksanaan model teks (calon kursus: `gpt-6-luna`, versi Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nama pelaksanaan model embeddings (lalai kursus: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Pelaksanaan imej berasingan untuk pelajaran 09; jangan sekali-kali gunakan pelaksanaan teks
- `AZURE_OPENAI_API_VERSION` - Versi API (lalai: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Untuk model Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL asas sumber Microsoft Foundry (cth. `https://<resource-name>.services.ai.azure.com`, tanpa `/models` akhiran) untuk katalog model berbilang penyedia; sampel menambah `/openai/v1/` dan menggunakan `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Kunci API Microsoft Foundry Models (menggantikan `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Sampel resipi Python kendiri untuk Pelajaran 06 sahaja: `key` (lalai) atau `entra` menggunakan kelayakan Azure CLI. Sampel berasaskan kunci lain tidak membaca suis ini.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` pelaksanaan yang digunakan oleh resipi kendiri Pelajaran 06 dan `temperature` contoh dengan penaakulan dinyahdayakan
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` pelaksanaan yang digunakan untuk embeddings dokumen dan pertanyaan dalam pelajaran 20

### Konvensyen model (penting)

- **Semak penyusutan dan penamatan secara berasingan.** Semakan bertarikh **2026-12-11** menyasarkan **2027-06-11**. Catat penyedia, laluan pengehosan, versi tepat, jenis pelaksanaan, peringkat kitar hayat dan tarikh. Label GA atau tarikh yang tiada bukan jaminan sokongan. Lihat [senarai semak kitar hayat penyedia](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Calon migrasi teks ialah `gpt-6-luna`**, yang menggunakan Responses API. Pelancaran GA Azure yang disahkan pada `2026-09-22` berserta dasar biasa dua belas bulan memberikan tarikh sempadan penyusutan yang diperoleh daripada dasar, iaitu `2027-09-22`; tarikh penamatan berjadual pula `2028-03-11`. Ini menyokong tempoh semakan, bukan penyempurnaan makmal langsung. Jangan membuat kesimpulan tentang tarikh berdasarkan rentetan versi sahaja. Tarikh penamatan Embedding versi 1 tidak membuktikan ketersediaan kepada langganan baharu sepanjang tempoh tersebut. OpenAI secara langsung mempunyai kitar hayat yang berasingan.
- **Sokongan pensampelan berbeza mengikut model.** Pelajaran 04/Latihan 06 menggunakan `gpt-6-luna` melalui Chat Completions dengan `reasoning_effort="none"`, `temperature`/`top_p` dan `max_completion_tokens`. Jangan hantar `max_tokens` atau menganggap model penaakulan lain menerima tetapan ini.
- **Pastikan had output kecil boleh digunakan.** Latihan teks ringkas dengan had token ketat menyahdayakan penaakulan (`reasoning={"effort": "none"}` untuk Responses). Bagi latihan yang memerlukan penaakulan, peruntukkan token untuk penaakulan selain output yang kelihatan. Kekalkan semua item output respons apabila memulangkan hasil fungsi.
- **Kekalkan objektif yang disekat.** Latihan SFT Pelajaran 18 serta Pelajaran 20/21 dengan Mistral/Meta kekal disekat sepanjang tempoh semakan. Sokongan inferens atau RFT bukan pengganti SFT; penerbit lain bukan pengganti yang setara untuk makmal Mistral/Meta. Pelajaran 20 menjana semula semua dokumen/vektor pertanyaan dan indeks FAISS dengan pelaksanaan embeddings yang sama.
- **Imej menggunakan pelaksanaan dan API yang berasingan.** Calon Python untuk Pelajaran 09/migrasi TypeScript menggunakan `gpt-image-2.5-flare` dengan Images API v1, kualiti sederhana dan output PNG/berkekunci base64, tanpa versi API bertarikh atau `response_format`legasi. Kitar hayat yang tepat dan pengesahan imej langsung kekal disekat; laluan .NET belum disahkan.
- **Foundry Local bukan titik akhir awan yang boleh digunakan terus sebagai pengganti.** Diagnostik teks CLI 0.14.0 yang disahkan menggunakan `/v1/chat/completions`, bukannya `/openai/v1/responses`awan. Tempoh sokongan pratonton masih belum dipastikan. Respons teks Phi yang dicache tidak mengesahkan embeddings, imej, ejen terhos, SFT, Mistral atau Meta. Jangan sekali-kali menggunakan tarikh penamatan yang dihoskan Azure untuk pemberat yang dimuat turun.
- **Pastikan diagnostik setempat terkawal.** `19-slm/python/foundrylocal-chat.py` mengesan port dinamik pelayan sedia ada dan ID model yang dicache tanpa memulakan pelayan atau memuat turun model. Gunakan hos natif, bukan antara muka gelung balik Codespace atau kontena.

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

- **"Pelajaran "Belajar**: Tumpukan perhatian pada dokumentasi README.md dan konsep
- **"Pelajaran "Bina**: Sertakan contoh kod berfungsi dalam Python dan TypeScript
- Setiap pelajaran mempunyai README.md dengan teori, panduan kod dan pautan ke kandungan video

## Garis Panduan Gaya Kod

### Python

- Gunakan `python-dotenv` untuk pengurusan pemboleh ubah persekitaran
- Import `openai` pustaka untuk interaksi API
- Gunakan `pylint` untuk lint (sesetengah contoh menyertakan `# pylint: disable=all` untuk memudahkan)
- Ikuti konvensyen penamaan PEP 8
- Simpan kelayakan API dalam fail `.env` , bukan dalam kod

### TypeScript

- Gunakan `dotenv` pakej untuk pemboleh ubah persekitaran
- Konfigurasi TypeScript dalam `tsconfig.json` bagi setiap aplikasi
- Gunakan `openai` pakej untuk Azure OpenAI dan Microsoft Foundry Models (halakan klien ke titik akhir `/openai/v1/` tersebut). Panggil `client.responses.create` untuk sampel teks dan panggilan fungsi yang menggunakan `gpt-6-luna`; gunakan `client.chat.completions.create` untuk model khusus penyedia dan demonstrasi suhu yang dikonfigurasikan secara jelas
- Gunakan `nodemon` untuk pembangunan dengan muat semula automatik
- Bina sebelum menjalankan: `npm run build` kemudian `npm start`

### Konvensyen Umum

- Pastikan contoh kod ringkas dan bersifat pendidikan
- Sertakan komen yang menerangkan konsep utama
- Kod setiap pelajaran hendaklah kendiri dan boleh dijalankan
- Gunakan penamaan yang konsisten: `aoai-` awalan untuk Azure OpenAI, `oai-` untuk OpenAI API, `githubmodels-` untuk Microsoft Foundry Models (awalan legasi yang dikekalkan sejak era GitHub Models)

## Garis Panduan Dokumentasi

### Gaya Markdown

- Gunakan pautan Markdown yang deskriptif, dengan teks pautan dalam kurungan siku dan URL dalam kurungan
- Pautan relatif mesti bermula dengan `./` atau `../`
- Semua pautan ke domain Microsoft mesti menyertakan ID penjejakan: `?WT.mc_id=academic-105485-koreyst`
- Pautan ke dalam direktori `translations/` yang dijana tidak memerlukan ID penjejakan; fail sasaran tetap mesti wujud
- Jangan gunakan lokal khusus negara dalam URL (elakkan `/en-us/`)
- Imej disimpan dalam folder `./images` dengan nama yang deskriptif
- Gunakan aksara Inggeris, nombor dan tanda sempang dalam nama fail

### Sokongan Terjemahan

- Repositori menyokong lebih daripada 40 bahasa melalui GitHub Actions automatik
- Terjemahan disimpan dalam direktori `translations/` tersebut
- Jangan hantar terjemahan separa
- Terjemahan mesin tidak diterima
- Imej terjemahan disimpan dalam direktori `translated_images/` tersebut

## Pengujian dan Pengesahan

### Semakan Sebelum Penyerahan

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
   - Pastikan kunci API berfungsi dengan contoh kod

3. **Contoh Kod**:
   - Pastikan semua kod berjalan tanpa ralat
   - Uji dengan Azure OpenAI dan OpenAI API apabila berkenaan
   - Sahkan contoh berfungsi dengan Microsoft Foundry Models jika disokong

### Ujian Automatik

Jalankan ujian utiliti bersama dan semakan regresi sampel saintifik dari akar repositori:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Semakan saintifik menjalankan kod notebook dengan pustaka berangka sebenar dan respons
penyedia sintetik. Semakan ini tidak mengesahkan ketersediaan model langsung, kelayakan atau
tingkah laku perkhidmatan. Asingkan semakan penyedia langsung dan jangan sekali-kali komit rahsianya.
Ujian permintaan model menggunakan OpenAI SDK Python sebenar dengan pengangkutan HTTP olok-olok;
ujian ini mengesahkan pensirian permintaan dan pengendalian respons, bukan inferens terhos.

## Garis Panduan Permintaan Tarik

### Sebelum Menghantar

1. Uji perubahan kod dalam Python dan TypeScript jika berkenaan
2. Jalankan pengesahan Markdown (dicetuskan secara automatik pada PR)
3. Pastikan ID penjejakan disertakan pada semua URL Microsoft
4. Pastikan pautan relatif sah
5. Sahkan imej dirujuk dengan betul

### Format Tajuk PR

- Gunakan tajuk yang deskriptif: `[Lesson 06] Fix Python example typo` atau `Update README for lesson 08`
- Rujuk nombor isu jika berkenaan: `Fixes #123`

### Perihalan PR

- Terangkan perkara yang diubah dan sebabnya
- Pautkan isu berkaitan
- Bagi perubahan kod, nyatakan contoh yang telah diuji
- Bagi PR terjemahan, sertakan semua fail untuk terjemahan lengkap

### Keperluan Sumbangan

- Tandatangani CLA Microsoft (automatik pada PR pertama)
- Fork repositori ke akaun anda sebelum membuat perubahan
- Satu PR bagi setiap perubahan logik (jangan gabungkan pembaikan yang tidak berkaitan)
- Pastikan PR tertumpu dan kecil apabila boleh

## Aliran Kerja Lazim

### Menambah Contoh Kod Baharu

1. Pergi ke direktori pelajaran yang berkenaan
2. Cipta contoh dalam subdirektori `python/` atau `typescript/` tersebut
3. Ikuti konvensyen penamaan: `{provider}-{example-name}.{py|ts|js}`
4. Uji dengan kelayakan API sebenar
5. Dokumentasikan sebarang pemboleh ubah persekitaran baharu dalam README pelajaran

### Mengemas Kini Dokumentasi

1. Edit README.md dalam direktori pelajaran
2. Ikuti garis panduan Markdown (ID penjejakan, pautan relatif)
3. Kemas kini terjemahan dikendalikan oleh GitHub Actions (jangan edit secara manual)
4. Uji kesahihan semua pautan

### Bekerja dengan Dev Containers

1. Repositori menyertakan `.devcontainer/devcontainer.json`
2. Skrip selepas penciptaan memasang kebergantungan Python secara automatik
3. Sambungan untuk Python dan Jupyter telah diprakonfigurasi
4. Persekitaran ini berasaskan `mcr.microsoft.com/devcontainers/universal:2.13`, dengan Python 3.14.11 dipilih melalui ciri Python

## Penggunaan dan Penerbitan

Ini ialah repositori pembelajaran - tiada proses penggunaan. Kurikulum ini digunakan melalui:

1. **Repositori GitHub**: Akses terus kepada kod dan dokumentasi
2. **GitHub Codespaces**: Persekitaran pembangunan segera dengan persediaan yang telah dikonfigurasikan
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
- Sahkan `.env` fail wujud dan mempunyai nilai yang betul
- Pastikan kunci API sah dan belum tamat tempoh
- Pastikan URL titik akhir betul untuk rantau anda

**Pemboleh Ubah Persekitaran Tiada**:
- Salin `.env.copy` ke `.env`
- Isikan semua nilai yang diperlukan untuk pelajaran yang sedang anda ikuti
- Mulakan semula aplikasi selepas mengemas kini `.env`

## Sumber Tambahan

- [Panduan Persediaan Kursus](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Garis Panduan Sumbangan](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Tatakelakuan](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Dasar Keselamatan](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Koleksi Contoh Kod Lanjutan](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Nota Khusus Projek

- Ini ialah **repositori pendidikan** yang menumpukan pada pembelajaran, bukan kod produksi
- Contoh sengaja dibuat ringkas dan berfokus pada pengajaran konsep
- Kualiti kod diseimbangkan dengan kejelasan pendidikan
- Setiap pelajaran berdiri sendiri dan boleh diselesaikan secara berasingan
- Repositori ini menyokong berbilang penyedia API: Azure OpenAI, OpenAI, Microsoft Foundry Models dan penyedia luar talian seperti Foundry Local dan Ollama
- Kandungan tersedia dalam pelbagai bahasa dengan aliran kerja terjemahan automatik
- Komuniti aktif di Discord untuk soalan dan sokongan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->