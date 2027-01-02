# Catatan Perubahan

Semua perubahan penting pada kurikulum Generative AI for Beginners didokumentasikan dalam berkas ini.

Formatnya didasarkan pada [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Karena ini merupakan
kurikulum pembelajaran, bukan paket perangkat lunak berversi, entri dikelompokkan berdasarkan tanggal.

## [2026-12-04] — Penyegaran pengembangan agen Pelajaran 17

### Diubah

- Menjadikan Microsoft Agent Framework sebagai kerangka kerja utama Pelajaran 17, menggantikan
  tutorial executor dan proyek riset lama dengan Foundry Models, siklus hidup agen terkelola,
  izin alat, observabilitas, dan alur kerja perusahaan rintisan pendidikan.
- Menambahkan sampel Python 3.11+ yang versinya dikunci dan padanan .NET yang menggunakan Entra ID, alat bertipe
  dan sesi persisten; memperbarui panduan penyiapan bersama dan teks alternatif gambar.
- Menandai terjemahan yang dihasilkan dan metadata gambar untuk dibuat ulang melalui alur kerja;
  berkas terjemahan tetap tidak berubah.

## [2026-11-03] — Migrasi dari Azure AI Inference SDK yang sudah dihentikan

### Diubah

- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) telah
  [dihentikan pada 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Sampel Microsoft Foundry Models dalam pelajaran 04, 06, 07, 08, 11, dan 21 (`githubmodels-*` serta
  `js-githubmodels`) kini menggunakan SDK stabil `openai` pada endpoint Foundry `/openai/v1/` :
  `client.responses.create()` untuk `gpt-5-mini`, dan `client.chat.completions.create()` untuk
  Llama `temperature` demo dan model Llama Pelajaran 21. Sampel pemanggilan alat JS Pelajaran 11 kini menggunakan
  Responses API `function_call` / `function_call_output` items.
- `AZURE_INFERENCE_ENDPOINT` kini menjadi URL dasar sumber daya Foundry
  (`https://<resource-name>.services.ai.azure.com`, tanpa `/models` akhiran); sampel menambahkan `/openai/v1/`.
- Menghapus `azure-ai-inference` dari `requirements.txt`, `pyproject.toml`, serta dari
  lingkungan `@azure-rest/ai-inference` / `@azure/core-auth` dari berkas root dan
  `js-githubmodels` `package.json` berkas. Menaikkan batas minimum Python `openai` menjadi `>=1.66.0` (Responses API).

## [2026-07-16] — Validasi Konten + Aset Gambar Pelajaran 09

### Diubah

- **Pelajaran 10 (aplikasi AI low-code):** memperbarui dua tautan `docs.microsoft.com/powerapps/...` Dataverse
  yang sudah dihentikan ke tautan terkini yang `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (terverifikasi aktif).
- **Pelajaran 17 (agen AI):** memodernisasi contoh model lama (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) dan nama deployment placeholder dalam sampel Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** menambahkan ID pelacakan yang hilang ke `?WT.mc_id=academic-105485-koreyst` tautan
  *Microsoft for Startups* .
- **aset gambar Pelajaran 09** dibuat ulang menggunakan `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, dan
  `images/startup.png` (contoh penyuntingan sebelum/dan sesudah dibuat melalui
  `client.images.edit` panggilan nyata dengan mask yang dihasilkan).

### Divalidasi

- Mengaudit README untuk pelajaran 01, 03, 05, 12, 14, dan 16 — semuanya terkini (dengan penamaan dan tautan Microsoft Foundry yang benar
  dan); tidak diperlukan perubahan.
- Menjalankan validasi markdown lengkap pada semua 41 berkas markdown dalam repositori (tidak termasuk terjemahan) untuk memeriksa
  jalur dokumentasi usang, `/en-us/` lokal Microsoft, nama produk dan/model yang sudah usang, ID pelacakan yang hilang,
  serta tautan relatif dan gambar yang rusak/. Hanya satu *Microsoft for Startups* yang kekurangan ID pelacakan dan perlu ditindaklanjuti; semua peringatan lain dipastikan sebagai positif palsu
  yang dapat ditindaklanjuti; semua peringatan lainnya terbukti sebagai positif palsu (tautan terjemahan yang dibuat otomatis,
  placeholder yang dikomentari, dan URL struktural pihak ketiga `/en/` yang dikomentari serta URL struktural pihak ketiga).

## [2026-07-15] — Pelajaran 09 (Aplikasi Gambar) Penulisan Ulang untuk Model GPT Image

### Diubah

- **Menulis ulang pelajaran 09 "Membangun Aplikasi Pembuatan Gambar"** dengan mengacu pada keluarga model **`gpt-image`**
  terkini (sebagai default **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` juga tersedia secara umum), menggantikan konten
  DALL·E 2/dan 3 yang lama. Koreksi utama:
  - `gpt-image` model mengembalikan gambar dalam bentuk **base64 (`b64_json`)**, , bukan URL. Memperbarui semua sampel agar menggunakan
    `base64.b64decode(...)` alih-alih mengunduh `url` dengan `requests`.
  - Menaikkan versi API gambar menjadi `2025-04-01-preview`.
  - Mengganti bagian "temperature" yang dibuat-buat (model gambar tidak menerima `temperature`) dan konten
    gambar khusus DALL·E-2 **variasi** dengan bagian **penyuntingan gambar** (mask/inpainting) .
  - Memperbarui `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, kedua notebook tugas
    tugas (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), dan notebook .NET `.dib` notebook.

### Dihapus

- Menghapus `python/aoai-app-variation.py` dan `python/oai-app-variation.py` sampel
  (`images.create_variation` hanya untuk DALL·E-2 dan tidak didukung oleh `gpt-image`).
- Menghapus 4 aset gambar yatim yang terkait dengan bagian perbandingan temperature yang dihapus
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Menghapus dependensi `requests` yang tidak diperlukan dari sampel Python dan requirements pelajaran.

### Divalidasi

- Menjalankan `aoai-app.py` secara menyeluruh terhadap model `gpt-image-1.5` yang di-deploy dan memastikan alur dekode
  serta penyimpanan/menghasilkan PNG. Notebook dipastikan sebagai JSON yang valid.

## [2026-07-14] — Pembaruan Model Default + Panduan Model Penalaran

### Diubah

- **Model chat default `gpt-4o-mini` → `gpt-5-mini`** di seluruh sampel yang dapat dijalankan dalam kurikulum,
  dokumentasi, dan konfigurasi. Perubahan ini didorong oleh status siklus hidup model: di Microsoft Foundry,
  `gpt-4o-mini` (dihentikan pada 2026-10-01) dan seluruh keluarga `gpt-4.1` tersebut (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, dihentikan pada 2026-10-14) akan **Dihentikan**, sedangkan **keluarga GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) tersedia secara umum** (dihentikan pada 2027-02-06). Diperbarui:
  - `.env.copy`, `00-course-setup/03-providers.md` (deployment yang direkomendasikan dan perintah `az cognitiveservices`
    deployment), serta README untuk pelajaran 04, 06, 07, dan 15.
  - Sampel Python di pelajaran 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) dan skrip pelajaran 08.
  - TypeScript / sampel JavaScript di pelajaran 06, 07, dan 11, serta `.dib` notebook .NET untuk
    pelajaran 06 dan 07.
  - Notebook tugas di pelajaran 04, 06, 07, dan 11 (sel kode), serta `shared/python/api_utils.py`
    contoh docstring.
- **Panduan parameter model penalaran (yang baru).** `gpt-5-mini` adalah model *penalaran* : model ini **tidak**
  mendukung `temperature`/`top_p`, dan menggunakan `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) alih-alih `max_tokens`. Oleh karena itu:
  - Menghapus `temperature`/`top_p`/`max_tokens` dari sampel yang kini menggunakan default `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README RAG Pelajaran 15).
  - Menambahkan catatan **"Model penalaran tidak menggunakan `temperature`"** ke pelajaran 06, yang menjelaskan bahwa
    model penalaran diarahkan dengan **rekayasa prompt + kontrol penalaran** alih-alih
    parameter sampling, sementara `temperature`/`top_p` tetap valid untuk model non-penalaran
    (GPT-4.x, Mistral, Llama, Phi, model terbuka).
- **`gpt-5-mini` tidak digunakan untuk tutorial fine-tuning (pelajaran 18).** GPT-5 hanya mendukung
  reinforcement fine-tuning (RFT); panduan supervised fine-tuning (SFT) di pelajaran 18 tetap menggunakan
  `gpt-4.1-mini`, yang mendukung SFT/DPO.
- **Demo Temperature menggunakan model Llama.** Agar tetap dapat mengajarkan `temperature` (model penalaran mana
  yang menolak), sebuah model `Llama-3.3-70B-Instruct` digunakan melalui endpoint Foundry Models. Menambahkan variabel baru
  `AZURE_INFERENCE_CHAT_MODEL` ke `.env.copy`; notebook pelajaran 04/06 `githubmodels` dan
  sampel `06` `js-githubmodels` membacanya (dengan nilai cadangan `Llama-3.3-70B-Instruct`) dan mempertahankan
  `temperature`/`top_p`/`max_tokens` demo-nya.
- **JS / Sampel .NET diperbarui untuk GPT-5.** Menghapus `temperature`/`top_p`/`max_tokens` dari sampel GPT-5
  sampel (`06` `recipe-app` TypeScript, `06` `.dib` .NET — yang juga menaikkan `MaxOutputTokenCount`
  agar output penalaran tidak terpotong). Sampel `06` `js-githubmodels` kini menggunakan Llama agar demo
  temperature-nya tetap ada. Catatan `.dib` menyebutkan bahwa `Azure.AI.Inference` + model Llama adalah cara untuk
  mendemonstrasikan `Temperature` di .NET.
- Mempertahankan `gpt-4o-mini` / `gpt-5-mini` di tempatnya jika masih akurat: `tiktoken` referensi pengodean token
  referensi, daftar ketersediaan katalog model, dan model ucapan Pelajaran 02 (`gpt-4o-transcribe`).
- Sampel Pelajaran 20 (Mistral) dan Pelajaran 21 (Meta) tetap menggunakan `temperature`/`max_tokens` karena ditujukan untuk
  model Mistral/dan Llama, yang mendukung parameter tersebut.

## [2026-07-06] — Penyegaran Modernisasi Konten

Penyegaran menyeluruh agar kurikulum akurat untuk 2026: API modern, nama produk dan
model terkini, panduan penyedia yang diperbarui, dan alat pengalaman pengembang baru.

### Ditambahkan

- **Microsoft Agent Framework** bagian pada pelajaran `17-ai-agents` yang mencakup agen chat tunggal,
  alat/pemanggilan fungsi, Azure OpenAI (Microsoft Foundry) konfigurasi, dan orkestrasi alur kerja
  multiagen (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** didokumentasikan sebagai penyedia luring / di perangkat (bersama Ollama) di
  `00-course-setup/03-providers.md` dan pelajaran `19-slm`.
- **Alur kerja integrasi berkelanjutan**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (diterapkan pada `shared/`
    modul yang dipelihara, bersifat saran untuk bagian kurikulum lainnya), pemeriksaan ESLint bersifat saran, dan tugas pytest.
  - `.github/workflows/security.yml` — Analisis CodeQL (Python + JavaScript/TypeScript) serta
    peninjauan dependensi pada pull request.
- **Rangkaian pengujian** di bawah `tests/` — 41 pengujian pytest yang mencakup modul utilitas bersama.
- **Keahlian migrasi Azure OpenAI → Responses API** di bawah
  `.github/skills/azure-openai-to-responses/` digunakan untuk memandu migrasi API.

### Diubah

- **Chat Completions API → Responses API** di seluruh sampel chat Python dan TypeScript
  (`client.responses.create(...)` → `response.output_text`), termasuk pelajaran 04, 06, 07, 11,
  15, dan 18, beserta README-nya.
- **GitHub Models → Microsoft Foundry Models** di seluruh prosa, tautan, dan sampel. GitHub Models
  akan dihentikan pada akhir Juli 2026; sampel kini mengarah ke katalog model Microsoft Foundry dan menggunakan
  sebagai `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variabel lingkungan.
- **`.env.copy`, `AGENTS.md`, serta dokumentasi penyedia** diperbarui untuk mencerminkan bahwa Azure OpenAI kini menjadi bagian
  dari Microsoft Foundry, dan versi API default dinaikkan ke `2024-10-21`.
- **Sampel TypeScript** (pelajaran 06, 07, 08, 11) dimigrasikan dari `@azure/openai`
  SDK beta ke paket `openai` package (aplikasi obrolan menggunakan Responses API; aplikasi pencarian menggunakan
  klien embeddings).
- **.Notebook .NET** (`dotnet/*.dib`) distandardisasi menggunakan `Azure.AI.OpenAI` **2.1.0**: pelajaran 06 dan 07
  menggunakan `ChatClient` API, pelajaran 08 menggunakan `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), dan
  pelajaran 09 menggunakan `ImageClient` (`GenerateImage`) dengan `gpt-image-1`, menggantikan
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` dari `1.0.0-beta.9`.
- **Modernisasi nama produk**: "Azure AI Studio / Azure AI Foundry → **Microsoft Foundry**
  (pelajaran 14, 16, 17) dan “Bing” → **Microsoft Copilot** (pelajaran 12), ketika istilah tersebut merujuk pada
  produk saat ini.
- **DevContainer** (`.devcontainer/`) kini menyertakan Pylance, Black, Ruff, ESLint, Prettier, dan Copilot
  ekstensi, mengaktifkan pemformatan saat disimpan, dan memasang `ruff`, `black`, `mypy`, serta `pytest` agar pemeriksaan CI
  dapat direproduksi secara lokal.
- **Pembuatan gambar** (pelajaran 09) merekomendasikan `gpt-image-1` untuk Azure (katalog Azure tidak lagi menyediakan
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** diperbarui untuk mencerminkan pekerjaan yang telah selesai (migrasi API, CI,
  DevContainer, pengujian) dan fakta terkini (terjemahan dihasilkan secara otomatis oleh
  Azure Co-op Translator; Assistants API telah digantikan oleh Responses API).

### Diperbaiki

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` kini mengembalikan
  string kosong untuk input yang hanya berisi spasi, alih-alih menampilkan kesalahan “terlalu pendek” (sesuai dengan
  `None` kasus). Ditemukan dan dicakup oleh rangkaian pengujian baru.
- **Sampel gambar pelajaran 09** — memperbaiki bug nyata: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  dan variabel yang menimpa `openai` modul.
- **Notebook RAG pelajaran 15** — memperbaiki penyiapan klien, mengganti `DataFrame.append`
  dengan `pd.concat`, dan memodernisasi penggunaan SDK lama.
- Nama model usang / yang sudah dihentikan (`gpt-3.5-turbo`, `gpt-35-turbo`) diganti dengan `gpt-4o-mini`
  dalam sampel aktif; keluaran fine-tuning historis di pelajaran 18 dipertahankan dan diberi anotasi
  alih-alih ditulis ulang.

### Usang / Catatan

- **Sampel Microsoft Foundry Models** yang menggunakan `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` serta `js-githubmodels` sampel dan pelajaran 19, 20,
  dan 21 — tetap menggunakan Model Inference API, yang **tidak** mendukung Responses API. Semua ini
  sengaja tetap menggunakan SDK tersebut.
- `AzureOpenAI()` sengaja dipertahankan jika masih sesuai (embeddings dan pembuatan gambar),
  karena alur kerja tersebut bukan bagian dari migrasi Responses API.
- `text-embedding-ada-002` referensi tetap disertakan jika indeks embedding yang telah dihitung sebelumnya bergantung padanya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->