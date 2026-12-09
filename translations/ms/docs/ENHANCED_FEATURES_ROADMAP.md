# Pelan Hala Tuju Ciri dan Penambahbaikan yang Dipertingkat

Dokumen ini menggariskan peningkatan dan penambahbaikan yang disyorkan untuk kurikulum Generative AI for Beginners, berdasarkan semakan kod yang menyeluruh dan analisis amalan terbaik industri.

## Ringkasan Eksekutif

Pangkalan kod telah dianalisis dari segi keselamatan, kualiti kod dan keberkesanan pendidikan. Dokumen ini memberikan cadangan untuk pembaikan segera, penambahbaikan jangka pendek dan peningkatan masa hadapan.

---

## 1. Peningkatan Keselamatan (Keutamaan: Kritikal)

### 1.1 Pembaikan Segera (Selesai)

| Isu | Fail Terjejas | Status |
|-------|----------------|--------|
| SECRET_KEY dikodkan secara keras | `05-advanced-prompts/python/aoai-solution.py` | Dibaiki |
| Pengesahan env tiada | Berbilang fail JS/TS | Dibaiki |
| Panggilan fungsi tidak selamat | `11-integrating-with-function-calling/js-githubmodels/app.js` | Dibaiki |
| Kebocoran pemegang fail | `08-building-search-applications/scripts/` | Dibaiki |
| Had masa permintaan tiada | `09-building-image-applications/python/` | Dibaiki |

### 1.2 Ciri Keselamatan Tambahan yang Disyorkan

1. **Contoh Pengehadan Kadar**
   - Tambahkan contoh kod yang menunjukkan cara melaksanakan pengehadan kadar untuk panggilan API
   - Tunjukkan corak sela masa eksponen

2. **Penggiliran Kunci API**
   - Tambahkan dokumentasi tentang amalan terbaik untuk menggilirkankan kunci API
   - Sertakan contoh penggunaan Azure Key Vault atau perkhidmatan yang serupa

3. **Penyepaduan Keselamatan Kandungan**
   - Tambahkan contoh yang menggunakan Azure Content Safety API
   - Tunjukkan corak penyederhanaan input/output

---

## 2. Penambahbaikan Kualiti Kod

### 2.1 Fail Konfigurasi Ditambahkan

| Fail | Tujuan |
|------|---------|
| `.eslintrc.json` | Peraturan pelintingan JavaScript/TypeScript |
| `.prettierrc` | Piawaian pemformatan kod |
| `pyproject.toml` | Konfigurasi perkakasan Python (Black, Ruff, mypy) |

### 2.2 Utiliti Kongsi Dicipta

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
   - Tambahkan ulasan JSDoc pada semua fungsi JavaScript/TypeScript

3. **Rangka Kerja Pengujian**
   - Tambahkan konfigurasi pytest dan ujian contoh _(selesai: konfigurasi pytest dalam `pyproject.toml`; ujian contoh untuk utiliti kongsi dalam [`tests/`](../../../tests) dijalankan dalam CI)_
   - Tambahkan konfigurasi Jest untuk JavaScript/TypeScript

---

## 3. Peningkatan Pendidikan

### 3.1 Topik Pengajaran Baharu

1. **Keselamatan dalam Aplikasi AI** (Pengajaran 22 yang Dicadangkan)
   - Serangan suntikan prompt dan pertahanan
   - Pengurusan kunci API
   - Penyederhanaan kandungan
   - Pengehadan kadar dan pencegahan penyalahgunaan

2. **Penggunaan dalam Pengeluaran** (Pengajaran 23 yang Dicadangkan)
   - Pengkontenaan dengan Docker
   - Saluran paip CI/CD
   - Pemantauan dan pengelogan
   - Pengurusan kos

3. **Teknik RAG Lanjutan** (Pengajaran 24 yang Dicadangkan)
   - Carian hibrid (kata kunci + semantik)
   - Strategi pemeringkatan semula
   - RAG multimodal
   - Metrik penilaian

### 3.2 Penambahbaikan Pengajaran Sedia Ada

| Pengajaran | Penambahbaikan yang Disyorkan |
|--------|------------------------|
| 06 - Penjanaan Teks | Tambahkan contoh respons penstriman |
| 07 - Aplikasi Sembang | Tambahkan corak memori perbualan |
| 08 - Aplikasi Carian | Tambahkan perbandingan pangkalan data vektor |
| 09 - Penjanaan Imej | Tambahkan contoh penyuntingan/variasi imej |
| 11 - Panggilan Fungsi | Tambahkan panggilan fungsi selari |
| 15 - RAG | Tambahkan perbandingan strategi pembahagian kepada cebisan |
| 17 - Ejen AI | Tambahkan orkestrasi berbilang ejen |

---

## 4. Pemodenan API

### 4.1 Corak API yang Tidak Digalakkan (Penghijrahan Selesai)

Semua contoh **sembang** Python dan TypeScript telah dipindahkan daripada Chat Completions API kepada **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Corak Lama | Corak Baharu | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (sembang) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Selesai |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Selesai |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | Pakej `openai` `client.responses.create()` → `response.output_text` | Selesai |
| `df.append()` (pandas) | `pd.concat()` | Selesai |

> **Nota:** SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) telah ditamatkan pada 2026-08-26. Contoh Microsoft Foundry Models kini menggunakan SDK `openai` dengan titik akhir Foundry `/openai/v1/`: `client.responses.create()` untuk model OpenAI seperti `gpt-5-mini`, dan `client.chat.completions.create()` untuk model bukan OpenAI (cth. Llama) serta demo `temperature`. `AzureOpenAI()` sengaja dikekalkan apabila masih sah (pembenaman dan penjanaan imej).

### 4.2 Ciri API Baharu untuk Ditunjukkan

1. **Output Berstruktur** (OpenAI)
   - Mod JSON
   - Panggilan fungsi dengan skema ketat

2. **Keupayaan Penglihatan**
   - Analisis imej dengan GPT-4o (penglihatan)
   - Prompt multimodal

3. **Alat Terbina dalam Responses API** (menggantikan Assistants API lama)
   - Pentafsir kod
   - Carian fail
   - Carian web dan alat tersuai

---

## 5. Penambahbaikan Infrastruktur

### 5.1 Penambahbaikan CI/CD

Dilaksanakan dalam [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): pelintingan/pemformatan Python (Ruff + Black) **dikuatkuasakan** pada modul utiliti `shared/` yang diselenggara dan dijalankan sebagai **nasihat** merentasi seluruh kurikulum, selain satu proses ESLint nasihat untuk JavaScript/TypeScript. Garis dasar ilustrasi ialah:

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

Dilaksanakan dalam [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analisis CodeQL untuk Python dan JavaScript/TypeScript (semasa push, permintaan tarik dan mengikut jadual mingguan) serta semakan kebergantungan pada permintaan tarik. Garis dasar ilustrasi ialah:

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

Dilaksanakan dalam [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) dan [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontena kini disertakan dengan sambungan Pylance, pemformat Black, Ruff, ESLint, Prettier dan Copilot, membolehkan pemformatan semasa penyimpanan yang disambungkan kepada konfigurasi Black/Prettier repositori, serta memasang perkakasan pembangun (`ruff`, `black`, `mypy`, `pytest`) supaya [aliran kerja kualiti kod](../../../.github/workflows/code-quality.yml) boleh dihasilkan semula secara setempat. Imej asas `mcr.microsoft.com/devcontainers/universal` sudah menyertakan Python dan Node, jadi tiada ciri tambahan diperlukan. Garis dasar ilustrasi ialah:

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
- Demo Gradio/Streamlit untuk pelajar visual
- Kuiz interaktif untuk menilai pengetahuan

---

## 7. Sokongan Berbilang Bahasa

### 7.1 Liputan Bahasa Semasa

| Teknologi | Pengajaran yang Diliputi | Status |
|------------|-----------------|--------|
| Python | Semua | Lengkap |
| TypeScript | 06-09, 11 | Separa |
| JavaScript | 06-08, 11 | Separa |
| .NET/C# | Beberapa | Separa |

### 7.2 Penambahan yang Disyorkan

1. **Go** - Semakin berkembang dalam perkakasan AI/ML
2. **Rust** - Aplikasi yang kritikal dari segi prestasi
3. **Java/Kotlin** - Aplikasi perusahaan

---

## 8. Pengoptimuman Prestasi

### 8.1 Pengoptimuman Peringkat Kod

1. **Corak Async/Await**
   - Tambahkan contoh async untuk pemprosesan kelompok
   - Tunjukkan panggilan API serentak

2. **Strategi Pengecachean**
   - Tambahkan contoh pengecachean pembenaman
   - Tunjukkan corak pengecachean respons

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

Semua terjemahan **telah lengkap** dan dijana secara automatik oleh [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), yang menghasilkan dan memastikan lebih daripada 50 versi bahasa kurikulum sentiasa selaras dengan sumber bahasa Inggeris. Kandungan terjemahan disimpan di bawah `translations/` dan imej setempat di bawah `translated_images/`; senarai penuh bahasa yang tersedia diterbitkan di bahagian atas README repositori.

| Aspek | Status |
|--------|--------|
| Liputan terjemahan | Lengkap — lebih daripada 50 bahasa, semua pengajaran |
| Kaedah terjemahan | Automatik melalui [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Diselaraskan dengan sumber bahasa Inggeris | Ya — dijana semula secara automatik |

### 9.2 Penambahbaikan Kebolehcapaian

1. Tambahkan teks alt pada semua imej
2. Pastikan contoh kod mempunyai penyerlahan sintaks yang betul
3. Tambahkan transkrip video untuk semua kandungan video
4. Pastikan kontras warna memenuhi garis panduan WCAG

---

## 10. Keutamaan Pelaksanaan

### Fasa 1: Segera (Minggu 1-2)
- [x] Baiki isu keselamatan kritikal
- [x] Tambahkan konfigurasi kualiti kod
- [x] Cipta utiliti kongsi
- [x] Dokumentasikan garis panduan keselamatan

### Fasa 2: Jangka Pendek (Minggu 3-4)
- [x] Kemas kini corak API yang tidak digalakkan (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tambahkan petunjuk jenis pada semua fail Python (selesai untuk modul `shared/` yang diselenggara; contoh pengajaran dikekalkan ringkas)
- [x] Tambahkan aliran kerja CI/CD untuk kualiti kod
- [x] Cipta aliran kerja pengimbasan keselamatan

### Fasa 3: Jangka Sederhana (Bulan 2-3)
- [ ] Tambahkan pengajaran keselamatan baharu
- [ ] Tambahkan pengajaran penggunaan dalam pengeluaran
- [x] Perbaik persediaan DevContainer
- [ ] Tambahkan demo interaktif

### Fasa 4: Jangka Panjang (Bulan 4+)
- [ ] Tambahkan pengajaran RAG lanjutan
- [ ] Luaskan liputan bahasa
- [ ] Tambahkan suite ujian yang menyeluruh
- [ ] Cipta program pensijilan

---

## Kesimpulan

Pelan hala tuju ini menyediakan pendekatan berstruktur untuk menambah baik kurikulum Generative AI for Beginners. Dengan menangani kebimbangan keselamatan, memodenkan API dan menambahkan kandungan pendidikan, kursus ini akan menyediakan pelajar dengan lebih baik untuk pembangunan aplikasi AI dunia sebenar.

Untuk pertanyaan atau sumbangan, sila buka isu dalam repositori GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->