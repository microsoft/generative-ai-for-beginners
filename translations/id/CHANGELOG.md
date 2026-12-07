# Catatan Perubahan

Semua perubahan penting pada kurikulum Generative AI for Beginners didokumentasikan dalam berkas ini.

Formatnya didasarkan pada [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Karena ini adalah
kurikulum pembelajaran, bukan paket perangkat lunak berversi, entri dikelompokkan berdasarkan tanggal.

## [2026-12-04] — Penyegaran pengembangan agen Pelajaran 17

### Diubah

- Menjadikan Microsoft Agent Framework sebagai framework utama Pelajaran 17, menggantikan tutorial
  executor dan proyek riset lama dengan Foundry Models, siklus hidup agen terkelola,
  izin alat, observabilitas, dan alur kerja perusahaan rintisan pendidikan.
- Menambahkan contoh Python 3.11+ yang versinya dikunci dan padanan .NET menggunakan Entra ID, alat bertipe
  dan sesi persisten; memperbarui panduan penyiapan bersama dan teks alternatif gambar.
- Menandai terjemahan yang dihasilkan dan metadata gambar untuk dibuat ulang melalui alur kerja;
  berkas terjemahan tetap tidak berubah.

## [2026-11-03] — Migrasi dari Azure AI Inference SDK yang sudah dihentikan

### Diubah

- Versi beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK dihentikan pada
  [dihentikan pada 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Contoh Microsoft Foundry Models di pelajaran 04, 06, 07, 08, 11, dan 21 (`githubmodels-*` dan
  `js-githubmodels`) kini menggunakan `openai` SDK stabil pada endpoint Foundry: `/openai/v1/` endpoint:
  `client.responses.create()` untuk `gpt-5-mini`, dan `client.chat.completions.create()` untuk
  Llama `temperature` demo dan model Llama di pelajaran 21. Contoh pemanggilan alat JS di pelajaran 11 kini menggunakan
  Responses API `function_call` / `function_call_output` item.
- `AZURE_INFERENCE_ENDPOINT` kini menjadi URL dasar sumber daya Foundry
  (`https://<resource-name>.services.ai.azure.com`, tanpa `/models` akhiran); contoh menambahkan `/openai/v1/`.
- Menghapus `azure-ai-inference` dari `requirements.txt`, `pyproject.toml`, dan kontainer pengembangan
  lingkungan, dan `@azure-rest/ai-inference` / `@azure/core-auth` dari berkas di root dan
  `js-githubmodels` `package.json` berkas. Menaikkan batas minimum Python `openai` menjadi `>=1.66.0` (Responses API).

## [2026-07-16] — Validasi Konten + Aset Gambar Pelajaran 09

### Diubah

- **Pelajaran 10 (aplikasi AI low-code):** memperbarui dua tautan `docs.microsoft.com/powerapps/...` Dataverse
  yang sudah tidak berlaku ke tautan terkini yang `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (terverifikasi dan aktif).
- **Pelajaran 17 (agen AI):** memodernisasi contoh model lama (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) dan nama deployment placeholder dalam contoh Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Root `README.md`:** menambahkan `?WT.mc_id=academic-105485-koreyst` ID pelacakan yang sebelumnya hilang ke tautan
  *Microsoft for Startups* .
- **Aset gambar Pelajaran 09** dibuat ulang menggunakan `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, dan
  `images/startup.png` (contoh sebelum/dan sesudah pada proses penyuntingan dibuat melalui
  `client.images.edit` pemanggilan dengan mask yang dihasilkan).

### Divalidasi

- Mengaudit README untuk pelajaran 01, 03, 05, 12, 14, dan 16 — semuanya terkini (dengan penamaan dan tautan Microsoft Foundry yang benar
  penamaan dan tautan Microsoft Foundry yang benar); tidak diperlukan perubahan.
- Menjalankan validasi markdown lengkap pada semua 41 berkas markdown di repo (tidak termasuk terjemahan) untuk memeriksa
  jalur dokumentasi yang sudah tidak berlaku, `/en-us/` lokal Microsoft, nama produk atau/model yang sudah usang, ID pelacakan yang hilang,
  dan tautan relatif atau/gambar yang rusak. Hanya satu *Microsoft for Startups* kekurangan ID pelacakan yang perlu
  ditindaklanjuti; semua temuan lainnya dipastikan sebagai positif palsu (tautan terjemahan yang dibuat otomatis,
  placeholder yang dikomentari, dan URL struktural `/en/` pihak ketiga).

## [2026-07-15] — Pelajaran 09 (Aplikasi Gambar) Penulisan Ulang untuk Model GPT Image

### Diubah

- **Menulis ulang pelajaran 09 "Membangun Aplikasi Generasi Gambar"** dengan menggunakan **`gpt-image`**
  keluarga model saat ini (default **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` juga tersedia secara umum), menggantikan konten
  DALL·E 2/3 yang lama. Perbaikan utama:
  - `gpt-image` model mengembalikan gambar sebagai **base64 (`b64_json`)**, bukan URL. Memperbarui semua contoh agar menggunakan
    `base64.b64decode(...)` alih-alih mengunduh `url` dengan `requests`.
  - Menaikkan versi API gambar menjadi `2025-04-01-preview`.
  - Mengganti bagian "temperature" yang direkayasa (model gambar tidak menerima `temperature`) dan
    konten variasi gambar yang hanya tersedia pada **DALL·E-2** dengan bagian **penyuntingan gambar** (mask/inpainting) .
  - Memperbarui `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, kedua
    notebook tugas (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), dan notebook .NET `.dib` notebook.

### Dihapus

- Menghapus `python/aoai-app-variation.py` dan `python/oai-app-variation.py` contoh
  (`images.create_variation` hanya tersedia untuk DALL·E-2 dan tidak didukung oleh `gpt-image`).
- Menghapus 4 aset gambar yatim yang terkait dengan bagian perbandingan temperature yang dihapus
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Menghapus `requests` dependensi yang tidak diperlukan dari contoh dan requirements Python pelajaran tersebut.

### Divalidasi

- Menjalankan `aoai-app.py` secara menyeluruh terhadap model yang telah di-deploy dan memastikan alur `gpt-image-1.5` model dan base64
  decode/penyimpanan menghasilkan PNG. Notebook dipastikan sebagai JSON yang valid.

## [2026-07-14] — Pembaruan Model Default + Panduan Model Penalaran

### Diubah

- **Model chat default `gpt-4o-mini` → `gpt-5-mini`** pada contoh yang dapat dijalankan di seluruh kurikulum,
  dokumentasi, dan konfigurasi. Perubahan ini didorong oleh status siklus hidup model: di Microsoft Foundry,
  `gpt-4o-mini` (dihentikan pada 2026-10-01) dan seluruh `gpt-4.1` keluarga (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, dihentikan pada 2026-10-14) sedang **Dihentikan**, sedangkan **keluarga GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) tersedia secara umum** (dihentikan pada 2027-02-06). Diperbarui:
  - `.env.copy`, `00-course-setup/03-providers.md` (deployment yang disarankan dan `az cognitiveservices`
    perintah deploy), serta README untuk pelajaran 04, 06, 07, dan 15.
  - Contoh Python di pelajaran 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) dan skrip pelajaran 08.
  - TypeScript / Contoh JavaScript di pelajaran 06, 07, dan 11, serta `.dib` notebook .NET untuk
    pelajaran 06 dan 07.
  - Notebook tugas di pelajaran 04, 06, 07, dan 11 (sel kode), serta `shared/python/api_utils.py`
    contoh docstring.
- **Panduan parameter model penalaran (yang baru).** `gpt-5-mini` adalah sebuah *penalaran* model; model ini **tidak**
  mendukung `temperature`/`top_p`, dan menggunakan `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) sebagai gantinya `max_tokens`. Oleh karena itu:
  - Menghapus `temperature`/`top_p`/`max_tokens` dari contoh yang kini menggunakan default `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README RAG pelajaran 15).
  - Menambahkan **"Model penalaran tidak menggunakan `temperature`"** catatan di pelajaran 06 yang menjelaskan bahwa
    model penalaran diarahkan melalui **rekayasa prompt + kontrol penalaran** alih-alih
    parameter sampling, sementara `temperature`/`top_p` tetap valid untuk model non-penalaran
    (GPT-4.x, Mistral, Llama, Phi, model terbuka).
- **`gpt-5-mini` tidak digunakan untuk tutorial fine-tuning (pelajaran 18).** GPT-5 hanya mendukung
  fine-tuning penguatan (RFT); tutorial fine-tuning terawasi pelajaran 18 (SFT) tetap menggunakan
  `gpt-4.1-mini`, yang mendukung SFT/DPO.
- **Demo Temperature menggunakan model Llama.** Agar tetap mengajarkan `temperature` (model penalaran mana yang
  menolak), sebuah `Llama-3.3-70B-Instruct` model digunakan melalui endpoint Foundry Models. Menambahkan variabel baru
  `AZURE_INFERENCE_CHAT_MODEL` ke `.env.copy`notebook pelajaran 04/06 `githubmodels` notebook dan
  contoh `06` `js-githubmodels` membacanya (dengan nilai cadangan `Llama-3.3-70B-Instruct`) dan mempertahankan
  `temperature`/`top_p`/`max_tokens` demo.
- **JS / Contoh .NET diperbarui untuk GPT-5.** Menghapus `temperature`/`top_p`/`max_tokens` dari contoh GPT-5
  contoh (`06` `recipe-app` TypeScript, `06` `.dib` .NET — yang juga menaikkan `MaxOutputTokenCount`
  agar keluaran penalaran tidak terpotong). Contoh `06` `js-githubmodels` kini menggunakan Llama agar
  demo temperature-nya tetap terjaga. Contoh `.dib` mencatat bahwa `Azure.AI.Inference` + model Llama adalah cara untuk
  mendemonstrasikan `Temperature` di .NET.
- Mempertahankan `gpt-4o-mini` / `gpt-5-mini` di tempat yang masih akurat: `tiktoken` referensi pengodean token
  daftar ketersediaan katalog model, dan model ucapan pelajaran 02 (`gpt-4o-transcribe`).
- Contoh Mistral di pelajaran 20 (Mistral) dan pelajaran 21 (Meta) tetap menggunakan `temperature`/`max_tokens` karena ditujukan untuk
  model Mistral/dan Llama, yang mendukung parameter tersebut.

## [2026-07-06] — Penyegaran Modernisasi Konten

Penyegaran luas agar kurikulum tetap akurat untuk 2026: API modern, nama produk dan
nama model terkini, panduan penyedia yang diperbarui, serta alat pengalaman pengembang baru.

### Ditambahkan

- **Microsoft Agent Framework** bagian di pelajaran `17-ai-agents` yang mencakup agen chat tunggal,
  alat/pemanggilan fungsi, Azure OpenAI (Microsoft Foundry) konfigurasi, serta orkestrasi alur kerja
  multiagen (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** didokumentasikan sebagai penyedia offline / di perangkat (bersama Ollama) di
  `00-course-setup/03-providers.md` dan pelajaran `19-slm`.
- **Alur kerja integrasi berkelanjutan**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (diterapkan pada `shared/`
    modul yang dipelihara, bersifat anjuran untuk bagian kurikulum lainnya), pemeriksaan ESLint yang bersifat anjuran, dan tugas pytest.
  - `.github/workflows/security.yml` — Analisis CodeQL (Python + JavaScript/TypeScript) dan
    tinjauan dependensi pada pull request.
- **Rangkaian pengujian** menggunakan `tests/` — 41 pengujian pytest yang mencakup modul utilitas bersama.
- **Keahlian migrasi Azure OpenAI → Responses API** di
  `.github/skills/azure-openai-to-responses/` digunakan untuk memandu migrasi API.

### Diubah

- **Chat Completions API → Responses API** di seluruh contoh chat Python dan TypeScript
  (`client.responses.create(...)` → `response.output_text`), termasuk pelajaran 04, 06, 07, 11,
  15, dan 18, beserta README-nya.
- **GitHub Models → Microsoft Foundry Models** di seluruh teks, tautan, dan contoh. GitHub Models
  akan dihentikan pada akhir Juli 2026; contoh kini mengarah ke katalog model Microsoft Foundry dan menggunakan
  variabel `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` lingkungan.
- **`.env.copy`, `AGENTS.md`, dan dokumentasi penyedia** diperbarui untuk mencerminkan bahwa Azure OpenAI kini merupakan bagian
  dari Microsoft Foundry, dan versi API default dinaikkan menjadi `2024-10-21`.
- **Contoh TypeScript** (pelajaran 06, 07, 08, 11) telah dimigrasikan dari `@azure/openai`
  SDK beta ke `openai` paket (aplikasi chat menggunakan Responses API; aplikasi pencarian menggunakan
  klien embeddings).
- **.Notebook .NET** (`dotnet/*.dib`) distandardisasi menggunakan `Azure.AI.OpenAI` **2.1.0**: pelajaran 06 dan 07
  menggunakan `ChatClient` API, pelajaran 08 menggunakan `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), dan
  pelajaran 09 menggunakan `ImageClient` (`GenerateImage`) dengan `gpt-image-1`, menggantikan yang lama
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` dari `1.0.0-beta.9`.
- **Modernisasi nama produk**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (pelajaran 14, 16, 17) dan “Bing” → **Microsoft Copilot** (pelajaran 12), saat nama-nama itu merujuk pada
  produk yang berlaku saat ini.
- **DevContainer** (`.devcontainer/`) kini menyertakan Pylance, Black, Ruff, ESLint, Prettier, dan Copilot
  ekstensi, mengaktifkan pemformatan saat menyimpan, dan memasang `ruff`, `black`, `mypy`, dan `pytest` sehingga pemeriksaan CI
  dapat direproduksi secara lokal.
- **Pembuatan gambar** (pelajaran 09) merekomendasikan `gpt-image-1` untuk Azure (katalog Azure telah menghapus
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** diperbarui untuk mencerminkan pekerjaan yang telah diselesaikan (migrasi API, CI,
  DevContainer, pengujian) dan fakta terkini (terjemahan dihasilkan secara otomatis oleh
  Azure Co-op Translator; Assistants API telah digantikan oleh Responses API).

### Perbaikan

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` kini mengembalikan sebuah
  string kosong untuk input yang hanya berisi spasi, alih-alih menampilkan kesalahan “terlalu pendek” (sesuai dengan
  `None` kasus). Ditemukan dan dicakup oleh rangkaian pengujian baru.
- **Contoh gambar Pelajaran 09** — memperbaiki bug nyata: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  dan variabel yang menutupi `openai` modul.
- **Notebook RAG Pelajaran 15** — memperbaiki konfigurasi klien, mengganti yang sudah tidak tersedia `DataFrame.append`
  dengan `pd.concat`, dan memodernisasi penggunaan SDK lama.
- Usang / nama model yang sudah dihentikan (`gpt-3.5-turbo`, `gpt-35-turbo`) diganti dengan `gpt-4o-mini`
  dalam contoh aktif; keluaran fine-tuning historis di pelajaran 18 dipertahankan dan diberi anotasi
  alih-alih ditulis ulang.

### Usang / Catatan

- **Contoh Microsoft Foundry Models** yang menggunakan `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — contoh `githubmodels-*` dan `js-githubmodels` serta pelajaran 19, 20,
  dan 21 — tetap menggunakan Model Inference API, yang tidak **mendukung** Responses API. Contoh-contoh ini
  sengaja tetap menggunakan SDK tersebut.
- `AzureOpenAI()` sengaja dipertahankan jika masih sesuai (embeddings dan pembuatan gambar),
  karena alur kerja tersebut bukan bagian dari migrasi Responses API.
- `text-embedding-ada-002` referensi dipertahankan jika indeks embedding yang telah dihitung sebelumnya bergantung padanya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->