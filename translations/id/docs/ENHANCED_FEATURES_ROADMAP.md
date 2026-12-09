# Peta Jalan Fitur dan Peningkatan yang Disempurnakan

Dokumen ini menguraikan penyempurnaan dan peningkatan yang direkomendasikan untuk kurikulum Generative AI for Beginners, berdasarkan tinjauan kode yang komprehensif dan analisis praktik terbaik industri.

## Ringkasan Eksekutif

Basis kode telah dianalisis dari segi keamanan, kualitas kode, dan efektivitas pendidikan. Dokumen ini memberikan rekomendasi untuk perbaikan segera, peningkatan jangka pendek, dan penyempurnaan di masa mendatang.

---

## 1. Penyempurnaan Keamanan (Prioritas: Kritis)

### 1.1 Perbaikan Segera (Selesai)

| Masalah | File yang Terdampak | Status |
|-------|----------------|--------|
| SECRET_KEY hardcode | `05-advanced-prompts/python/aoai-solution.py` | Diperbaiki |
| Validasi env tidak ada | Beberapa file JS/TS | Diperbaiki |
| Pemanggilan fungsi yang tidak aman | `11-integrating-with-function-calling/js-githubmodels/app.js` | Diperbaiki |
| Kebocoran handle file | `08-building-search-applications/scripts/` | Diperbaiki |
| Timeout permintaan tidak ada | `09-building-image-applications/python/` | Diperbaiki |

### 1.2 Fitur Keamanan Tambahan yang Direkomendasikan

1. **Contoh Pembatasan Laju**
   - Tambahkan contoh kode yang menunjukkan cara menerapkan pembatasan laju untuk pemanggilan API
   - Tunjukkan pola jeda eksponensial

2. **Rotasi Kunci API**
   - Tambahkan dokumentasi tentang praktik terbaik untuk merotasi kunci API
   - Sertakan contoh penggunaan Azure Key Vault atau layanan serupa

3. **Integrasi Keamanan Konten**
   - Tambahkan contoh penggunaan Azure Content Safety API
   - Tunjukkan pola moderasi input/output

---

## 2. Peningkatan Kualitas Kode

### 2.1 File Konfigurasi yang Ditambahkan

| File | Tujuan |
|------|---------|
| `.eslintrc.json` | Aturan linting JavaScript/TypeScript |
| `.prettierrc` | Standar pemformatan kode |
| `pyproject.toml` | Konfigurasi alat Python (Black, Ruff, mypy) |

### 2.2 Utilitas Bersama yang Dibuat

Modul `shared/python/` baru dengan:
- `env_utils.py` - Penanganan variabel lingkungan
- `input_validation.py` - Validasi dan sanitasi input
- `api_utils.py` - Pembungkus permintaan API yang aman

### 2.3 Peningkatan Kode yang Direkomendasikan

1. **Cakupan Petunjuk Tipe**
   - Tambahkan petunjuk tipe ke semua file Python
   - Aktifkan mode TypeScript ketat di semua proyek TS

2. **Standar Dokumentasi**
   - Tambahkan docstring ke semua fungsi Python
   - Tambahkan komentar JSDoc ke semua fungsi JavaScript/TypeScript

3. **Kerangka Kerja Pengujian**
   - Tambahkan konfigurasi pytest dan contoh pengujian _(selesai: konfigurasi pytest di `pyproject.toml`; contoh pengujian untuk utilitas bersama di [`tests/`](../../../tests) dijalankan di CI)_
   - Tambahkan konfigurasi Jest untuk JavaScript/TypeScript

---

## 3. Penyempurnaan Pendidikan

### 3.1 Topik Pelajaran Baru

1. **Keamanan dalam Aplikasi AI** (Usulan Pelajaran 22)
   - Serangan injeksi prompt dan pertahanannya
   - Pengelolaan kunci API
   - Moderasi konten
   - Pembatasan laju dan pencegahan penyalahgunaan

2. **Penerapan Produksi** (Usulan Pelajaran 23)
   - Kontainerisasi dengan Docker
   - Pipeline CI/CD
   - Pemantauan dan pencatatan log
   - Pengelolaan biaya

3. **Teknik RAG Tingkat Lanjut** (Usulan Pelajaran 24)
   - Pencarian hibrida (kata kunci + semantik)
   - Strategi pemeringkatan ulang
   - RAG multimodal
   - Metrik evaluasi

### 3.2 Penyempurnaan Pelajaran yang Ada

| Pelajaran | Peningkatan yang Direkomendasikan |
|--------|------------------------|
| 06 - Pembuatan Teks | Tambahkan contoh respons streaming |
| 07 - Aplikasi Obrolan | Tambahkan pola memori percakapan |
| 08 - Aplikasi Pencarian | Tambahkan perbandingan basis data vektor |
| 09 - Pembuatan Gambar | Tambahkan contoh penyuntingan/variasi gambar |
| 11 - Pemanggilan Fungsi | Tambahkan pemanggilan fungsi paralel |
| 15 - RAG | Tambahkan perbandingan strategi pemecahan |
| 17 - Agen AI | Tambahkan orkestrasi multiagen |

---

## 4. Modernisasi API

### 4.1 Pola API yang Tidak Digunakan Lagi (Migrasi Selesai)

Semua contoh **obrolan** Python dan TypeScript telah dimigrasikan dari Chat Completions API ke **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Pola Lama | Pola Baru | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (obrolan) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Selesai |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Selesai |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | paket `openai` `client.responses.create()` → `response.output_text` | Selesai |
| `df.append()` (pandas) | `pd.concat()` | Selesai |

> **Catatan:** SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) dihentikan pada 2026-08-26. Contoh Microsoft Foundry Models kini menggunakan SDK `openai` terhadap endpoint Foundry `/openai/v1/`: `client.responses.create()` untuk model OpenAI seperti `gpt-5-mini`, dan `client.chat.completions.create()` untuk model non-OpenAI (misalnya Llama) serta demo `temperature`. `AzureOpenAI()` sengaja dipertahankan jika masih valid (embedding dan pembuatan gambar).

### 4.2 Fitur API Baru untuk Diperagakan

1. **Output Terstruktur** (OpenAI)
   - Mode JSON
   - Pemanggilan fungsi dengan skema ketat

2. **Kemampuan Visi**
   - Analisis gambar dengan GPT-4o (visi)
   - Prompt multimodal

3. **Alat Bawaan Responses API** (menggantikan Assistants API lama)
   - Penafsir kode
   - Pencarian file
   - Pencarian web dan alat khusus

---

## 5. Peningkatan Infrastruktur

### 5.1 Penyempurnaan CI/CD

Diterapkan di [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting/pemformatan Python (Ruff + Black) **diberlakukan** pada modul utilitas `shared/` yang dipelihara dan dijalankan sebagai **anjuran** di seluruh bagian kurikulum lainnya, ditambah pemeriksaan ESLint anjuran untuk JavaScript/TypeScript. Dasar ilustratifnya adalah:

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

### 5.2 Pemindaian Keamanan

Diterapkan di [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analisis CodeQL untuk Python dan JavaScript/TypeScript (saat push, pull request, dan sesuai jadwal mingguan) serta tinjauan dependensi pada pull request. Dasar ilustratifnya adalah:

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

## 6. Peningkatan Pengalaman Pengembang

### 6.1 Penyempurnaan DevContainer

Diterapkan di [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) dan [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontainer kini menyertakan ekstensi Pylance, pemformat Black, Ruff, ESLint, Prettier, dan Copilot, mengaktifkan pemformatan saat penyimpanan yang terhubung ke konfigurasi Black/Prettier repo, serta memasang alat pengembang (`ruff`, `black`, `mypy`, `pytest`) agar [alur kerja kualitas kode](../../../.github/workflows/code-quality.yml) dapat direproduksi secara lokal. Citra dasar `mcr.microsoft.com/devcontainers/universal` sudah menyertakan Python dan Node, sehingga tidak memerlukan fitur tambahan. Dasar ilustratifnya adalah:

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

### 6.2 Taman Bermain Interaktif

Pertimbangkan untuk menambahkan:
- Notebook Jupyter dengan kunci API yang telah diisi (melalui lingkungan)
- Demo Gradio/Streamlit untuk pembelajar visual
- Kuis interaktif untuk menilai pengetahuan

---

## 7. Dukungan Multi-Bahasa

### 7.1 Cakupan Bahasa Saat Ini

| Teknologi | Pelajaran yang Dicakup | Status |
|------------|-----------------|--------|
| Python | Semua | Selesai |
| TypeScript | 06-09, 11 | Sebagian |
| JavaScript | 06-08, 11 | Sebagian |
| .NET/C# | Beberapa | Sebagian |

### 7.2 Penambahan yang Direkomendasikan

1. **Go** - Berkembang dalam perangkat AI/ML
2. **Rust** - Aplikasi yang sangat membutuhkan performa
3. **Java/Kotlin** - Aplikasi perusahaan

---

## 8. Optimalisasi Performa

### 8.1 Optimalisasi Tingkat Kode

1. **Pola Async/Await**
   - Tambahkan contoh async untuk pemrosesan batch
   - Tunjukkan pemanggilan API konkuren

2. **Strategi Caching**
   - Tambahkan contoh caching embedding
   - Tunjukkan pola caching respons

3. **Optimalisasi Token**
   - Tambahkan contoh penggunaan tiktoken
   - Tunjukkan teknik kompresi prompt

### 8.2 Contoh Optimalisasi Biaya

Tambahkan contoh yang menunjukkan:
- Pemilihan model berdasarkan kompleksitas tugas
- Rekayasa prompt untuk efisiensi token
- Pemrosesan batch untuk operasi massal

---

## 9. Aksesibilitas dan Internasionalisasi

### 9.1 Status Terjemahan Saat Ini

Semua terjemahan **selesai** dan dibuat secara otomatis oleh [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), yang menghasilkan dan menjaga sinkronisasi lebih dari 50 versi bahasa kurikulum dengan sumber bahasa Inggris. Konten terjemahan berada di bawah `translations/` dan gambar yang dilokalkan di bawah `translated_images/`; daftar lengkap bahasa yang tersedia diterbitkan di bagian atas README repositori.

| Aspek | Status |
|--------|--------|
| Cakupan terjemahan | Selesai — lebih dari 50 bahasa, semua pelajaran |
| Metode penerjemahan | Otomatis melalui [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Tetap sinkron dengan sumber bahasa Inggris | Ya — dibuat ulang secara otomatis |

### 9.2 Peningkatan Aksesibilitas

1. Tambahkan teks alt ke semua gambar
2. Pastikan contoh kode memiliki penyorotan sintaks yang tepat
3. Tambahkan transkrip video untuk semua konten video
4. Pastikan kontras warna memenuhi pedoman WCAG

---

## 10. Prioritas Implementasi

### Fase 1: Segera (Minggu 1-2)
- [x] Perbaiki masalah keamanan kritis
- [x] Tambahkan konfigurasi kualitas kode
- [x] Buat utilitas bersama
- [x] Dokumentasikan panduan keamanan

### Fase 2: Jangka Pendek (Minggu 3-4)
- [x] Perbarui pola API yang tidak digunakan lagi (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tambahkan petunjuk tipe ke semua file Python (selesai untuk modul `shared/` yang dipelihara; contoh pelajaran dibuat tetap sederhana)
- [x] Tambahkan alur kerja CI/CD untuk kualitas kode
- [x] Buat alur kerja pemindaian keamanan

### Fase 3: Jangka Menengah (Bulan 2-3)
- [ ] Tambahkan pelajaran keamanan baru
- [ ] Tambahkan pelajaran penerapan produksi
- [x] Sempurnakan penyiapan DevContainer
- [ ] Tambahkan demo interaktif

### Fase 4: Jangka Panjang (Bulan 4+)
- [ ] Tambahkan pelajaran RAG tingkat lanjut
- [ ] Perluas cakupan bahasa
- [ ] Tambahkan rangkaian pengujian komprehensif
- [ ] Buat program sertifikasi

---

## Kesimpulan

Peta jalan ini menyediakan pendekatan terstruktur untuk meningkatkan kurikulum Generative AI for Beginners. Dengan menangani masalah keamanan, memodernisasi API, dan menambahkan konten pendidikan, kursus ini akan lebih mempersiapkan siswa untuk pengembangan aplikasi AI di dunia nyata.

Untuk pertanyaan atau kontribusi, silakan buka issue di repositori GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->