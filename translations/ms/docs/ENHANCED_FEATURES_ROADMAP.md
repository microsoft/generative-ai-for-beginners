# Pelan Hala Tuju Ciri dan Penambahbaikan yang Dipertingkat

Dokumen ini menggariskan peningkatan dan penambahbaikan yang disyorkan untuk kurikulum AI Generatif untuk Pemula, berdasarkan semakan kod yang menyeluruh dan analisis amalan terbaik industri.

## Ringkasan Eksekutif

Pangkalan kod telah dianalisis dari segi keselamatan, kualiti kod dan keberkesanan pendidikan. Dokumen ini memberikan cadangan untuk pembaikan segera, penambahbaikan jangka pendek dan peningkatan pada masa hadapan.

---

## 1. Penambahbaikan Keselamatan (Keutamaan: Kritikal)

### 1.1 Pembaikan Segera (Selesai)

| Isu | Fail Terjejas | Status |
|-------|----------------|--------|
| SECRET_KEY yang dikodkan secara keras SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Dibaiki |
| Pengesahan env tiada | Berbilang fail JS/TS | Dibaiki |
| Panggilan fungsi yang tidak selamat | `11-integrating-with-function-calling/js-githubmodels/app.js` | Dibaiki |
| Kebocoran pemegang fail | `08-building-search-applications/scripts/` | Dibaiki |
| Tamat masa permintaan tiada | `09-building-image-applications/python/` | Dibaiki |

### 1.2 Ciri Keselamatan Tambahan yang Disyorkan

1. **Contoh Pengehadan Kadar**
   - Tambahkan kod contoh yang menunjukkan cara melaksanakan pengehadan kadar untuk panggilan API
   - Tunjukkan corak jeda eksponen

2. **Penggiliran Kunci API**
   - Tambahkan dokumentasi tentang amalan terbaik untuk menggilirkankan kunci API
   - Sertakan contoh penggunaan Azure Key Vault atau perkhidmatan yang serupa

3. **Integrasi Keselamatan Kandungan**
   - Tambahkan contoh yang menggunakan Azure Content Safety API
   - Tunjukkan corak penyederhanaan input/dan output

---

## 2. Penambahbaikan Kualiti Kod

### 2.1 Fail Konfigurasi Ditambahkan

| Fail | Tujuan |
|------|---------|
| `.eslintrc.json` | JavaScript/Peraturan linting TypeScript |
| `.prettierrc` | Piawaian pemformatan kod |
| `pyproject.toml` | Konfigurasi perkakasan Python (Black, Ruff, mypy) |

### 2.2 Utiliti Dikongsi yang Dicipta

Modul `shared/python/` baharu dengan:
- `env_utils.py` - Pengendalian pemboleh ubah persekitaran
- `input_validation.py` - Pengesahan dan sanitasi input
- `api_utils.py` - Pembalut permintaan API yang selamat

### 2.3 Penambahbaikan Kod yang Disyorkan

1. **Liputan Petunjuk Jenis**
   - Tambahkan petunjuk jenis pada semua fail Python
   - Dayakan mod TypeScript ketat dalam semua projek TS

2. **Piawaian Dokumentasi**
   - Tambahkan docstring pada semua fungsi Python
   - Tambahkan ulasan JSDoc pada semua fungsi JavaScript/dan TypeScript

3. **Rangka Kerja Pengujian**
   - Tambahkan konfigurasi pytest dan ujian contoh _(selesai: konfigurasi pytest dalam `pyproject.toml`; ujian contoh untuk utiliti dikongsi dalam [`tests/`](../../../tests) dijalankan dalam CI)_
   - Tambahkan konfigurasi Jest untuk JavaScript/dan TypeScript

---

## 3. Penambahbaikan Pendidikan

### 3.1 Topik Pelajaran Baharu

1. **Keselamatan dalam Aplikasi AI** (Cadangan Pelajaran 22)
   - Serangan suntikan prompt dan pertahanan
   - Pengurusan kunci API
   - Penyederhanaan kandungan
   - Pengehadan kadar dan pencegahan penyalahgunaan

2. **Penggunaan dalam Pengeluaran** (Cadangan Pelajaran 23)
   - Pengkontenaan dengan Docker
   - Saluran paip CI/CD
   - Pemantauan dan pengelogan
   - Pengurusan kos

3. **Teknik RAG Lanjutan** (Cadangan Pelajaran 24)
   - Carian hibrid (kata kunci + semantik)
   - Strategi penyusunan semula kedudukan
   - RAG multimodal
   - Metrik penilaian

### 3.2 Penambahbaikan Pelajaran Sedia Ada

| Pelajaran | Penambahbaikan yang Disyorkan |
|--------|------------------------|
| 06 - Penjanaan Teks | Tambahkan contoh respons penstriman |
| 07 - Aplikasi Sembang | Tambahkan corak ingatan perbualan |
| 08 - Aplikasi Carian | Tambahkan perbandingan pangkalan data vektor |
| 09 - Penjanaan Imej | Tambahkan penyuntingan imej/dan contoh variasi |
| 11 - Panggilan Fungsi | Tambahkan panggilan fungsi selari |
| 15 - RAG | Tambahkan perbandingan strategi pembahagian cebisan |
| 17 - Ejen AI | Tambahkan orkestrasi berbilang ejen |

---

## 4. Pemodenan API

### 4.1 Corak API yang Dihentikan (Migrasi Selesai)

Semua sampel Python dan TypeScript **sembang** telah dimigrasikan daripada API Chat Completions kepada **API Responses** (`client.responses.create(...)` → `response.output_text`).

| Corak Lama | Corak Baharu | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Selesai |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Selesai |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pakej `client.responses.create()` → `response.output_text` | Selesai |
| `df.append()` (pandas) | `pd.concat()` | Selesai |

> **Nota:** Beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) telah ditamatkan pada 2026-08-26. Sampel Microsoft Foundry Models kini menggunakan `openai` SDK dengan titik akhir Foundry `/openai/v1/` : `client.responses.create()` untuk model OpenAI seperti `gpt-5-mini`, dan `client.chat.completions.create()` untuk model bukan OpenAI (cth. Llama) serta `temperature` demo. `AzureOpenAI()` sengaja dikekalkan jika masih sah (pembenaman dan penjanaan imej).

### 4.2 Ciri API Baharu untuk Ditunjukkan

1. **Output Berstruktur** (OpenAI)
   - Mod JSON
   - Panggilan fungsi dengan skema ketat

2. **Keupayaan Penglihatan**
   - Analisis imej dengan GPT-4o (vision)
   - Prompt multimodal

3. **Alat Terbina Dalam API Responses** (menggantikan Assistants API lama)
   - Pentafsir kod
   - Carian fail
   - Carian web dan alat tersuai

---

## 5. Penambahbaikan Infrastruktur

### 5.1 CI/Penambahbaikan CD

Dilaksanakan dalam [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting Python/pemformatan (Ruff + Black) dikuatkuasakan **pada** modul utiliti yang diselenggara `shared/` dan dijalankan dalam mod nasihat pada seluruh kurikulum yang lain, serta pemeriksaan ESLint nasihat untuk JavaScript **bersifat nasihat** merentasi seluruh kurikulum, bersama pemeriksaan ESLint nasihat untuk JavaScript dan TypeScript. Garis dasar ilustrasi adalah seperti berikut:/Garis dasar ilustrasi adalah seperti berikut:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Pengimbasan Keselamatan

Dilaksanakan dalam [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analisis CodeQL untuk Python dan JavaScript/dan TypeScript (apabila push, permintaan tarik dan mengikut jadual mingguan) serta semakan kebergantungan pada permintaan tarik. Garis dasar ilustrasi adalah seperti berikut:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Penambahbaikan Pengalaman Pembangun

### 6.1 Penambahbaikan DevContainer

Dilaksanakan dalam [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) dan [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): bekas itu kini disertakan dengan sambungan Pylance, pemformat Black, Ruff, ESLint, Prettier dan Copilot, mendayakan pemformatan semasa simpan yang disambungkan kepada konfigurasi Black/dan Prettier repositori, serta memasang perkakasan pembangun (`ruff`, `black`, `mypy`, `pytest`) supaya [aliran kerja kualiti kod](../../../.github/workflows/code-quality.yml) boleh dihasilkan semula secara setempat. Imej asas `mcr.microsoft.com/devcontainers/universal` sudah menyertakan Python dan Node, jadi tiada ciri tambahan diperlukan. Garis dasar ilustrasi adalah seperti berikut:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Taman Permainan Interaktif

Pertimbangkan untuk menambahkan:
- Buku nota Jupyter dengan kunci API yang telah diisi (melalui persekitaran)
- Demo Gradio/dan Streamlit untuk pelajar visual
- Kuiz interaktif untuk penilaian pengetahuan

---

## 7. Sokongan Berbilang Bahasa

### 7.1 Liputan Bahasa Semasa

| Teknologi | Pelajaran yang Diliputi | Status |
|------------|-----------------|--------|
| Python | Semua | Lengkap |
| TypeScript | 06-09, 11 | Separa |
| JavaScript | 06-08, 11 | Separa |
| .NET/C## | Beberapa | Separa |

### 7.2 Penambahan yang Disyorkan

1. **Go** - Perkakasan AI yang semakin berkembang/dan ML
2. **Rust** - Aplikasi yang kritikal dari segi prestasi
3. **Java/dan Kotlin** - Aplikasi perusahaan

---

## 8. Pengoptimuman Prestasi

### 8.1 Pengoptimuman Peringkat Kod

1. **Corak Async/dan Await**
   - Tambahkan contoh async untuk pemprosesan kelompok
   - Tunjukkan panggilan API serentak

2. **Strategi Pencachean**
   - Tambahkan contoh pencachean pembenaman
   - Tunjukkan corak pencachean respons

3. **Pengoptimuman Token**
   - Tambahkan contoh penggunaan tiktoken
   - Tunjukkan teknik pemampatan prompt

### 8.2 Contoh Pengoptimuman Kos

Tambahkan contoh yang menunjukkan:
- Pemilihan model berdasarkan kerumitan tugas
- Kejuruteraan prompt untuk kecekapan token
- Pemprosesan kelompok untuk operasi pukal

---

## 9. Kebolehcapaian dan Pengantarabangsaan

### 9.1 Status Terjemahan Semasa

Semua terjemahan **lengkap** dan dijana secara automatik oleh [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), yang menghasilkan dan menyegerakkan lebih daripada 50 versi bahasa kurikulum dengan sumber bahasa Inggeris. Kandungan terjemahan disimpan di bawah `translations/` dan imej setempat di bawah `translated_images/`; senarai penuh bahasa yang tersedia diterbitkan di bahagian atas README repositori.

| Aspek | Status |
|--------|--------|
| Liputan terjemahan | Lengkap — lebih daripada 50 bahasa, semua pelajaran |
| Kaedah terjemahan | Automatik melalui [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Disegerakkan dengan sumber bahasa Inggeris | Ya — dijana semula secara automatik |

### 9.2 Penambahbaikan Kebolehcapaian

1. Tambahkan teks alternatif pada semua imej
2. Pastikan sampel kod mempunyai penyerlahan sintaks yang betul
3. Tambahkan transkrip video untuk semua kandungan video
4. Pastikan kontras warna memenuhi garis panduan WCAG

---

## 10. Keutamaan Pelaksanaan

### Fasa 1: Segera (Minggu 1-2)
- [x] Baiki isu keselamatan kritikal
- [x] Tambahkan konfigurasi kualiti kod
- [x] Cipta utiliti dikongsi
- [x] Dokumentasikan garis panduan keselamatan

### Fasa 2: Jangka pendek (Minggu 3-4)
- [x] Kemas kini corak API yang dihentikan (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tambahkan petunjuk jenis pada semua fail Python (siap untuk `shared/` modul yang diselenggara; sampel pelajaran dikekalkan ringkas)
- [x] Tambahkan aliran kerja CI/dan CD untuk kualiti kod
- [x] Cipta aliran kerja pengimbasan keselamatan

### Fasa 3: Jangka sederhana (Bulan 2-3)
- [ ] Tambahkan pelajaran keselamatan baharu
- [ ] Tambahkan pelajaran penggunaan dalam pengeluaran
- [x] Tingkatkan persediaan DevContainer
- [ ] Tambahkan demo interaktif

### Fasa 4: Jangka panjang (Bulan 4+)
- [ ] Tambahkan pelajaran RAG lanjutan
- [ ] Luaskan liputan bahasa
- [ ] Tambahkan suite ujian yang menyeluruh
- [ ] Cipta program pensijilan

---

## Kesimpulan

Pelan hala tuju ini menyediakan pendekatan berstruktur untuk meningkatkan kurikulum AI Generatif untuk Pemula. Dengan menangani kebimbangan keselamatan, memodenkan API dan menambahkan kandungan pendidikan, kursus ini akan menyediakan pelajar dengan lebih baik untuk membangunkan aplikasi AI dalam dunia sebenar.

Untuk pertanyaan atau sumbangan, sila buka isu dalam repositori GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->