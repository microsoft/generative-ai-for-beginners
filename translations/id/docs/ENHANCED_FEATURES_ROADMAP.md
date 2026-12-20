# Peta Jalan Fitur dan Peningkatan

Dokumen ini menguraikan peningkatan dan perbaikan yang direkomendasikan untuk kurikulum Generative AI for Beginners, berdasarkan tinjauan kode menyeluruh dan analisis praktik terbaik industri.

## Ringkasan Eksekutif

Basis kode telah dianalisis dari segi keamanan, kualitas kode, dan efektivitas pembelajaran. Dokumen ini memberikan rekomendasi untuk perbaikan segera, peningkatan jangka pendek, dan penyempurnaan di masa mendatang.

---

## 1. Peningkatan Keamanan (Prioritas: Kritis)

### 1.1 Perbaikan Segera (Selesai)

| Masalah | File Terdampak | Status |
|-------|----------------|--------|
| Hard-coded SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Diperbaiki |
| Validasi env tidak ada | Beberapa file JS/TS | Diperbaiki |
| Pemanggilan fungsi yang tidak aman | `11-integrating-with-function-calling/js-githubmodels/app.js` | Diperbaiki |
| Kebocoran handle file | `08-building-search-applications/scripts/` | Diperbaiki |
| Batas waktu permintaan tidak tersedia | `09-building-image-applications/python/` | Diperbaiki |

### 1.2 Fitur Keamanan Tambahan yang Direkomendasikan

1. **Contoh Pembatasan Laju**
   - Tambahkan contoh kode yang menunjukkan cara menerapkan pembatasan laju untuk panggilan API
   - Tunjukkan pola backoff eksponensial

2. **Rotasi Kunci API**
   - Tambahkan dokumentasi tentang praktik terbaik untuk merotasi kunci API
   - Sertakan contoh penggunaan Azure Key Vault atau layanan serupa

3. **Integrasi Keamanan Konten**
   - Tambahkan contoh penggunaan Azure Content Safety API
   - Tunjukkan pola moderasi/masukan dan keluaran

---

## 2. Peningkatan Kualitas Kode

### 2.1 File Konfigurasi yang Ditambahkan

| File | Tujuan |
|------|---------|
| `.eslintrc.json` | JavaScript/Aturan linting TypeScript |
| `.prettierrc` | Standar pemformatan kode |
| `pyproject.toml` | Konfigurasi perkakas Python (Black, Ruff, mypy) |

### 2.2 Utilitas Bersama yang Dibuat

Modul `shared/python/` baru dengan:
- `env_utils.py` - Penanganan variabel lingkungan
- `input_validation.py` - Validasi dan sanitasi masukan
- `api_utils.py` - Pembungkus permintaan API yang aman

### 2.3 Peningkatan Kode yang Direkomendasikan

1. **Cakupan Petunjuk Tipe**
   - Tambahkan petunjuk tipe ke semua file Python
   - Aktifkan mode TypeScript ketat di semua proyek TS

2. **Standar Dokumentasi**
   - Tambahkan docstring ke semua fungsi Python
   - Tambahkan komentar JSDoc ke semua fungsi/JavaScript dan TypeScript

3. **Kerangka Pengujian**
   - Tambahkan konfigurasi pytest dan contoh pengujian _(sudah dilakukan: konfigurasi pytest di `pyproject.toml`; contoh pengujian untuk utilitas bersama di [`tests/`](../../../tests) dijalankan di CI)_
   - Tambahkan konfigurasi Jest untuk/JavaScript dan TypeScript

---

## 3. Peningkatan Pembelajaran

### 3.1 Topik Pelajaran Baru

1. **Keamanan dalam Aplikasi AI** (Usulan Pelajaran 22)
   - Serangan injeksi prompt dan pertahanannya
   - Pengelolaan kunci API
   - Moderasi konten
   - Pembatasan laju dan pencegahan penyalahgunaan

2. **Deployment Produksi** (Usulan Pelajaran 23)
   - Kontainerisasi dengan Docker
   - Pipeline CI/CD
   - Pemantauan dan pencatatan log
   - Pengelolaan biaya

3. **Teknik RAG Tingkat Lanjut** (Usulan Pelajaran 24)
   - Pencarian hibrida (kata kunci + semantik)
   - Strategi pemeringkatan ulang
   - RAG multimodal
   - Metrik evaluasi

### 3.2 Peningkatan Pelajaran yang Ada

| Pelajaran | Peningkatan yang Direkomendasikan |
|--------|------------------------|
| 06 - Pembuatan Teks | Tambahkan contoh respons streaming |
| 07 - Aplikasi Obrolan | Tambahkan pola memori percakapan |
| 08 - Aplikasi Pencarian | Tambahkan perbandingan basis data vektor |
| 09 - Pembuatan Gambar | Tambahkan contoh pengeditan/dan variasi gambar |
| 11 - Pemanggilan Fungsi | Tambahkan pemanggilan fungsi paralel |
| 15 - RAG | Tambahkan perbandingan strategi pemecahan teks |
| 17 - Agen AI | Tambahkan orkestrasi multiagen |

---

## 4. Modernisasi API

### 4.1 Pola API yang Tidak Digunakan Lagi (Migrasi Selesai)

Semua contoh Python dan TypeScript **chat** telah dimigrasikan dari Chat Completions API ke **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Pola Lama | Pola Baru | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Selesai |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Selesai |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` package `client.responses.create()` → `response.output_text` | Selesai |
| `df.append()` (pandas) | `pd.concat()` | Selesai |

> **Catatan:** Beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) dihentikan pada 2026-08-26. Contoh Microsoft Foundry Models kini menggunakan `openai` SDK dengan endpoint Foundry `/openai/v1/` : `client.responses.create()` untuk model OpenAI seperti `gpt-5-mini`, dan `client.chat.completions.create()` untuk model non-OpenAI (misalnya Llama) serta `temperature` demo. `AzureOpenAI()` sengaja dipertahankan jika masih valid (embedding dan pembuatan gambar).

### 4.2 Fitur API Baru untuk Diperagakan

1. **Output Terstruktur** (OpenAI)
   - Mode JSON
   - Pemanggilan fungsi dengan skema ketat

2. **Kemampuan Visi**
   - Analisis gambar dengan GPT-4o (Vision)
   - Prompt multimodal

3. **Alat Bawaan Responses API** (menggantikan Assistants API lama)
   - Penerjemah kode
   - Pencarian file
   - Pencarian web dan alat khusus

---

## 5. Peningkatan Infrastruktur

### 5.1 CI/Peningkatan CD

Diimplementasikan di [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): linting Python/pemformatan (Ruff + Black) diterapkan **secara wajib** pada modul `shared/` utilitas yang dipelihara dan dijalankan **sebagai saran** di seluruh bagian kurikulum lainnya, ditambah pemeriksaan ESLint yang bersifat saran untuk JavaScript/dan TypeScript. Baseline ilustratifnya adalah:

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

Diimplementasikan di [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analisis CodeQL untuk Python dan JavaScript/serta TypeScript (saat push, pull request, dan sesuai jadwal mingguan) serta tinjauan dependensi pada pull request. Baseline ilustratifnya adalah:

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

### 6.1 Peningkatan DevContainer

Diimplementasikan di [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) dan [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontainer kini menyertakan ekstensi Pylance, pemformat Black, Ruff, ESLint, Prettier, dan Copilot, mengaktifkan pemformatan saat menyimpan yang terhubung ke konfigurasi Black/dan Prettier di repositori, serta memasang perkakas pengembang (`ruff`, `black`, `mypy`, `pytest`) agar [alur kerja kualitas kode](../../../.github/workflows/code-quality.yml) dapat direproduksi secara lokal. Citra `mcr.microsoft.com/devcontainers/universal` dasar sudah menyertakan Python dan Node, sehingga tidak diperlukan fitur tambahan. Baseline ilustratifnya adalah:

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

### 6.2 Playground Interaktif

Pertimbangkan untuk menambahkan:
- Notebook Jupyter dengan kunci API yang telah diisi (melalui lingkungan)
- Demo Gradio/dan Streamlit untuk pembelajar visual
- Kuis interaktif untuk penilaian pengetahuan

---

## 7. Dukungan Multibahasa

### 7.1 Cakupan Bahasa Saat Ini

| Teknologi | Pelajaran yang Dicakup | Status |
|------------|-----------------|--------|
| Python | Semua | Lengkap |
| TypeScript | 06-09, 11 | Sebagian |
| JavaScript | 06-08, 11 | Sebagian |
| .NET/C# | Beberapa | Sebagian |

### 7.2 Penambahan yang Direkomendasikan

1. **Go** - Perangkat/AI dan ML yang berkembang
2. **Rust** - Aplikasi yang membutuhkan performa tinggi
3. **Java/Kotlin** - Aplikasi perusahaan

---

## 8. Optimasi Performa

### 8.1 Optimasi Tingkat Kode

1. **Pola Async/dan Await**
   - Tambahkan contoh async untuk pemrosesan batch
   - Tunjukkan panggilan API secara konkuren

2. **Strategi Caching**
   - Tambahkan contoh caching embedding
   - Tunjukkan pola caching respons

3. **Optimasi Token**
   - Tambahkan contoh penggunaan tiktoken
   - Tunjukkan teknik kompresi prompt

### 8.2 Contoh Optimasi Biaya

Tambahkan contoh yang menunjukkan:
- Pemilihan model berdasarkan kompleksitas tugas
- Rekayasa prompt untuk efisiensi token
- Pemrosesan batch untuk operasi massal

---

## 9. Aksesibilitas dan Internasionalisasi

### 9.1 Status Terjemahan Saat Ini

Semua terjemahan **telah diselesaikan** dan dibuat secara otomatis oleh [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), yang menghasilkan dan menjaga sinkronisasi versi kurikulum dalam lebih dari 50 bahasa dengan sumber berbahasa Inggris. Konten terjemahan berada di `translations/` dan gambar yang dilokalkan berada di `translated_images/`; daftar lengkap bahasa yang tersedia dipublikasikan di bagian atas README repositori.

| Aspek | Status |
|--------|--------|
| Cakupan terjemahan | Lengkap — lebih dari 50 bahasa, semua pelajaran |
| Metode penerjemahan | Otomatis melalui [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Disinkronkan dengan sumber berbahasa Inggris | Ya — dibuat ulang secara otomatis |

### 9.2 Peningkatan Aksesibilitas

1. Tambahkan teks alternatif ke semua gambar
2. Pastikan contoh kode memiliki penyorotan sintaks yang sesuai
3. Tambahkan transkrip video untuk semua konten video
4. Pastikan kontras warna memenuhi panduan WCAG

---

## 10. Prioritas Implementasi

### Fase 1: Segera (Minggu 1-2)
- [x] Perbaiki masalah keamanan kritis
- [x] Tambahkan konfigurasi kualitas kode
- [x] Buat utilitas bersama
- [x] Dokumentasikan panduan keamanan

### Fase 2: Jangka Pendek (Minggu 3-4)
- [x] Perbarui pola API yang tidak digunakan lagi (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tambahkan petunjuk tipe ke semua file Python (telah dilakukan untuk modul `shared/` yang dipelihara; contoh pelajaran tetap sederhana)
- [x] Tambahkan alur kerja CI/dan CD untuk kualitas kode
- [x] Buat alur kerja pemindaian keamanan

### Fase 3: Jangka Menengah (Bulan 2-3)
- [ ] Tambahkan pelajaran keamanan baru
- [ ] Tambahkan pelajaran deployment produksi
- [x] Tingkatkan penyiapan DevContainer
- [ ] Tambahkan demo interaktif

### Fase 4: Jangka Panjang (Bulan 4+)
- [ ] Tambahkan pelajaran RAG tingkat lanjut
- [ ] Perluas cakupan bahasa
- [ ] Tambahkan rangkaian pengujian yang komprehensif
- [ ] Buat program sertifikasi

---

## Kesimpulan

Peta jalan ini memberikan pendekatan terstruktur untuk meningkatkan kurikulum Generative AI for Beginners. Dengan menangani masalah keamanan, memodernisasi API, dan menambahkan konten pembelajaran, kursus ini akan lebih mempersiapkan siswa untuk mengembangkan aplikasi AI di dunia nyata.

Untuk pertanyaan atau kontribusi, silakan buat issue di repositori GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->