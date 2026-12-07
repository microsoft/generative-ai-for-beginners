# Log Perubahan

Semua perubahan penting pada kurikulum Generative AI for Beginners didokumenkan dalam fail ini.

Format ini berdasarkan [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Oleh sebab ini ialah
kurikulum pembelajaran dan bukannya pakej perisian berversi, entri dikumpulkan mengikut tarikh.

## [2026-12-04] — Penyegaran pembangunan ejen Pelajaran 17

### Diubah

- Menjadikan Microsoft Agent Framework sebagai rangka kerja utama Pelajaran 17, menggantikan tutorial lama
  executor dan projek penyelidikan dengan Foundry Models, kitar hayat ejen
  terurus, kebenaran alat, kebolehcerapan dan aliran kerja syarikat pemula pendidikan.
- Menambah sampel Python 3.11+ dengan versi kebergantungan yang ditetapkan dan padanan .NET yang menggunakan Entra ID, alat bertip
  dan sesi yang disimpan; mengemas kini panduan persediaan bersama dan teks alternatif imej.
- Menandakan terjemahan yang dijana dan metadata imej untuk penjanaan semula aliran kerja;
  fail terjemahan kekal tidak berubah.

## [2026-11-03] — Beralih daripada Azure AI Inference SDK yang telah ditamatkan

### Diubah

- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) telah
  [ditamatkan pada 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Sampel Microsoft Foundry Models dalam pelajaran 04, 06, 07, 08, 11 dan 21 (`githubmodels-*` dan
  `js-githubmodels`) kini menggunakan SDK stabil `openai` dengan titik akhir Foundry `/openai/v1/` :
  `client.responses.create()` untuk `gpt-5-mini`, dan `client.chat.completions.create()` untuk
  Llama `temperature` demo dan model Llama dalam pelajaran 21. Sampel panggilan alat JS pelajaran 11 kini menggunakan
  Responses API `function_call` / `function_call_output` item.
- `AZURE_INFERENCE_ENDPOINT` kini ialah URL asas sumber Foundry
  (`https://<resource-name>.services.ai.azure.com`, tanpa `/models` akhiran); sampel menambahkan `/openai/v1/`.
- Menggugurkan `azure-ai-inference` daripada `requirements.txt`, `pyproject.toml`, dan persekitaran kontena pembangunan
  serta `@azure-rest/ai-inference` / `@azure/core-auth` daripada fail akar dan
  `js-githubmodels` `package.json` . Menaikkan versi minimum Python `openai` kepada `>=1.66.0` (Responses API).

## [2026-07-16] — Pengesahan Kandungan + Aset Imej Pelajaran 09

### Diubah

- **Pelajaran 10 (aplikasi AI kod rendah):** mengemas kini dua pautan `docs.microsoft.com/powerapps/...` Dataverse
  yang ditamatkan kepada pautan semasa `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (disahkan aktif).
- **Pelajaran 17 (ejen AI):** memodenkan contoh model yang lapuk (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) dan nama penempatan pemegang tempat dalam sampel Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Akar `README.md`:** menambah ID penjejakan `?WT.mc_id=academic-105485-koreyst` yang tiada pada pautan
  *Microsoft for Startups* .
- **Aset imej Pelajaran 09** dijana semula dengan model `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, dan
  `images/startup.png` (pasangan imej sebelum/selepas bagi contoh penyuntingan dihasilkan melalui panggilan
  `client.images.edit` sebenar dengan topeng yang dijana).

### Disahkan

- Mengaudit README untuk pelajaran 01, 03, 05, 12, 14 dan 16 — semuanya terkini (penamaan Microsoft Foundry
  dan pautan yang betul); tiada perubahan diperlukan.
- Menjalankan pengesahan markdown penuh pada kesemua 41 fail markdown dalam repositori (tidak termasuk terjemahan) untuk mengesan
  laluan dokumen yang tidak digunakan lagi, `/en-us/` lokal Microsoft, nama produk/model yang lapuk, ID penjejakan
  yang tiada dan pautan relatif yang rosak/imej. Hanya satu kekurangan ID penjejakan *Microsoft for Startups* yang
  memerlukan tindakan; semua tanda lain disahkan sebagai positif palsu (pautan terjemahan yang dijana secara automatik,
  pemegang tempat yang dikomenkan dan URL struktur `/en/` pihak ketiga).

## [2026-07-15] — Pelajaran 09 (Aplikasi Imej) Ditulis Semula untuk Model GPT Image

### Diubah

- **Menulis semula pelajaran 09 "Membina Aplikasi Penjanaan Imej"** berdasarkan keluarga model **`gpt-image`**
  semasa (lalai **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` juga tersedia secara umum), menggantikan kandungan lama
  DALL·E 2/3. Pembetulan utama:
  - `gpt-image` model mengembalikan imej sebagai **base64 (`b64_json`)**, bukan URL. Mengemas kini semua sampel supaya menggunakan
    `base64.b64decode(...)` dan bukannya memuat turun `url` dengan `requests`.
  - Menaikkan versi API imej kepada `2025-04-01-preview`.
  - Menggantikan bahagian "temperature" yang direka-reka (model imej tidak menerima `temperature`) dan kandungan
    imej khusus DALL·E 2 **variasi** dengan bahagian **penyuntingan imej** (topeng/inpainting) .
  - Mengemas kini `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, kedua-dua
    notebook tugasan (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), dan notebook .NET `.dib` .

### Dibuang

- Memadamkan sampel `python/aoai-app-variation.py` dan `python/oai-app-variation.py` yang usang
  (`images.create_variation` khusus untuk DALL·E 2 dan tidak disokong oleh `gpt-image`).
- Memadamkan 4 aset imej terbiar yang berkaitan dengan bahagian perbandingan suhu yang dibuang
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Menggugurkan kebergantungan `requests` yang tidak diperlukan daripada sampel dan keperluan Python pelajaran itu.

### Disahkan

- Menjalankan `aoai-app.py` dari mula hingga akhir pada model `gpt-image-1.5` yang telah ditempatkan dan mengesahkan bahawa aliran
  penyahkodan/penyimpanan base64 menghasilkan PNG. Notebook disahkan sebagai JSON yang sah.

## [2026-07-14] — Kemas Kini Model Lalai + Panduan Model Penaakulan

### Diubah

- **Model sembang lalai `gpt-4o-mini` → `gpt-5-mini`** di seluruh sampel kurikulum yang boleh dijalankan,
  dokumentasi dan konfigurasi. Ini didorong oleh status kitar hayat model: pada Microsoft Foundry,
  `gpt-4o-mini` (ditamatkan pada 2026-10-01) dan seluruh keluarga `gpt-4.1` termasuk (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ditamatkan pada 2026-10-14) sedang **Diusangkan**, manakala **keluarga GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) Tersedia Secara Umum** (ditamatkan pada 2027-02-06). Dikemas kini:
  - `.env.copy`, `00-course-setup/03-providers.md` (penempatan yang disyorkan dan perintah penempatan `az cognitiveservices`
    yang disyorkan), serta README untuk pelajaran 04, 06, 07 dan 15.
  - Sampel Python dalam pelajaran 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) dan skrip pelajaran 08.
  - Sampel TypeScript / JavaScript dalam pelajaran 06, 07 dan 11, serta notebook .NET `.dib` untuk
    pelajaran 06 dan 07.
  - Notebook tugasan dalam pelajaran 04, 06, 07 dan 11 (sel kod), serta contoh docstring `shared/python/api_utils.py`
    .
- **Panduan parameter model penaakulan (baharu).** `gpt-5-mini` ialah model *penaakulan* yang **tidak**
  menyokong `temperature`/`top_p`, dan menggunakan `max_completion_tokens` (pelengkapan sembang) /
  `max_output_tokens` (Responses API) dan bukannya `max_tokens`. Oleh itu:
  - Membuang `temperature`/`top_p`/`max_tokens` daripada sampel yang kini menggunakan `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`secara lalai, README RAG pelajaran 15).
  - Menambah nota **"Model penaakulan tidak menggunakan `temperature`"** pada pelajaran 06, yang menerangkan bahawa
    model penaakulan dikawal melalui **kejuruteraan prom + kawalan penaakulan** dan bukannya
    parameter pensampelan, manakala `temperature`/`top_p` masih sah pada model bukan penaakulan
    (GPT-4.x, Mistral, Llama, Phi, model terbuka).
- **`gpt-5-mini` tidak digunakan untuk tutorial penalaan halus (pelajaran 18).** GPT-5 hanya menyokong
  penalaan halus pengukuhan (RFT); panduan penalaan halus terselia pelajaran 18 (SFT) mengekalkan
  `gpt-4.1-mini`, yang menyokong SFT/DPO.
- **Demo suhu menggunakan model Llama.** Untuk terus mengajar `temperature` (yang ditolak oleh model
  penaakulan), model `Llama-3.3-70B-Instruct` digunakan melalui titik akhir Foundry Models. Menambah pemboleh ubah
  `AZURE_INFERENCE_CHAT_MODEL` baharu pada `.env.copy`; notebook pelajaran 04/06 `githubmodels` dan
  sampel `06` `js-githubmodels` membacanya (beralih kepada `Llama-3.3-70B-Instruct`) dan mengekalkan demo
  `temperature`/`top_p`/`max_tokens` masing-masing.
- **Sampel JS / .NET dikemas kini untuk GPT-5.** Membuang `temperature`/`top_p`/`max_tokens` daripada sampel GPT-5
  berikut (`06` `recipe-app` TypeScript, `06` `.dib` .NET - yang turut menaikkan `MaxOutputTokenCount`
  supaya output penaakulan tidak terpotong). Sampel `06` `js-githubmodels` kini menggunakan Llama untuk mengekalkan demo
  suhunya. Nota `.dib` menyatakan bahawa `Azure.AI.Inference` + model Llama ialah cara untuk
  menunjukkan `Temperature` dalam .NET.
- Mengekalkan `gpt-4o-mini` / `gpt-5-mini` di tempat yang masih tepat: `tiktoken` rujukan pengekodan token
  , senarai ketersediaan katalog model dan model pertuturan pelajaran 02 (`gpt-4o-transcribe`).
- Sampel pelajaran 20 (Mistral) dan 21 (Meta) mengekalkan `temperature`/`max_tokens` kerana menyasarkan
  model Mistral/Llama yang menyokong parameter tersebut.

## [2026-07-06] — Penyegaran Pemodenan Kandungan

Penyegaran menyeluruh untuk memastikan kurikulum tepat bagi tahun 2026: API moden, nama produk dan
model semasa, panduan penyedia yang dikemas kini serta alat baharu untuk pengalaman pembangun.

### Ditambah

- **Microsoft Agent Framework** bahagian dalam pelajaran `17-ai-agents` yang merangkumi ejen sembang tunggal,
  alat/panggilan fungsi, konfigurasi Azure OpenAI (Microsoft Foundry) dan pengorkestraan aliran kerja
  berbilang ejen (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** didokumenkan sebagai penyedia luar talian / pada peranti (bersama Ollama) dalam
  `00-course-setup/03-providers.md` dan pelajaran `19-slm`.
- **Aliran kerja integrasi berterusan**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (dikuatkuasakan pada modul `shared/`
    yang diselenggara, bersifat nasihat di seluruh kurikulum yang lain), pemeriksaan ESLint bersifat nasihat dan tugas pytest.
  - `.github/workflows/security.yml` — analisis CodeQL (Python + JavaScript/TypeScript) dan
    semakan kebergantungan pada permintaan tarik.
- **Set ujian** di bawah `tests/` — 41 ujian pytest yang meliputi modul utiliti bersama.
- **Kemahiran migrasi Azure OpenAI → Responses API** di bawah
  `.github/skills/azure-openai-to-responses/` yang digunakan untuk memandu migrasi API.

### Diubah

- **Chat Completions API → Responses API** di seluruh sampel sembang Python dan TypeScript
  (`client.responses.create(...)` → `response.output_text`), termasuk pelajaran 04, 06, 07, 11,
  15 dan 18, serta README masing-masing.
- **GitHub Models → Microsoft Foundry Models** di seluruh prosa, pautan dan sampel. GitHub Models
  akan ditamatkan pada penghujung Julai 2026; sampel kini merujuk kepada katalog model Microsoft Foundry dan menggunakan
  yang berikut `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` pemboleh ubah persekitaran.
- **`.env.copy`, `AGENTS.md`, dan dokumentasi penyedia** sebahagian daripada
  Microsoft Foundry, dan versi API lalai dinaikkan kepada `2024-10-21`.
- **Sampel TypeScript** (pelajaran 06, 07, 08, 11) telah berhijrah daripada SDK beta yang tidak digunakan lagi kepada `@azure/openai`
  pakej `openai` pakej (aplikasi sembang menggunakan Responses API; aplikasi carian menggunakan
  klien embeddings).
- **.Buku nota .NET** (`dotnet/*.dib`) diseragamkan kepada `Azure.AI.OpenAI` **2.1.0**: pelajaran 06 dan 07
  menggunakan `ChatClient` API, pelajaran 08 menggunakan `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), dan
  pelajaran 09 menggunakan `ImageClient` (`GenerateImage`) bersama `gpt-image-1`, menggantikan
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` yang lama daripada `1.0.0-beta.9`.
- **Pemodenan nama produk**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (pelajaran 14, 16, 17) dan “Bing” → **Microsoft Copilot** (pelajaran 12), yang merujuk kepada
  produk semasa.
- **DevContainer** (`.devcontainer/`) kini menyertakan Pylance, Black, Ruff, ESLint, Prettier dan Copilot
  sambungan, mendayakan pemformatan semasa menyimpan dan memasang `ruff`, `black`, `mypy`, serta `pytest` supaya
  semakan CI dapat dihasilkan semula secara setempat.
- **Penjanaan imej** (pelajaran 09) mengesyorkan `gpt-image-1` untuk Azure (katalog Azure telah menggugurkan
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** dikemas kini untuk mencerminkan kerja yang telah selesai (penghijrahan API, CI,
  DevContainer, ujian) dan fakta semasa (terjemahan dijana secara automatik oleh
  Azure Co-op Translator; Assistants API telah digantikan oleh Responses API).

### Dibetulkan

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` kini mengembalikan
  rentetan kosong untuk input yang hanya mengandungi ruang kosong, dan bukannya menghasilkan ralat “terlalu pendek” (selaras dengan
  `None` kes). Ditemui dan diliputi oleh suite ujian baharu.
- **Sampel imej pelajaran 09** — membetulkan pepijat sebenar: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  dan pemboleh ubah yang membayangi `openai` modul.
- **Buku nota RAG pelajaran 15** — membaiki persediaan klien, menggantikan `DataFrame.append`
  yang telah dialih keluar `pd.concat`dan memodenkan penggunaan SDK lama.
- Nama model / yang telah ditamatkan dan tidak lagi digunakan (`gpt-3.5-turbo`, `gpt-35-turbo`) digantikan dengan `gpt-4o-mini`
  dalam sampel aktif; output penalaan halus bersejarah dalam pelajaran 18 dikekalkan dan diberi anotasi
  dan bukannya ditulis semula.

### Nota / Usang

- **Sampel Microsoft Foundry Models** yang menggunakan `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` dan `js-githubmodels` sampel serta pelajaran 19, 20
  dan 21 — kekal menggunakan Model Inference API, yang tidak **menyokong** Responses API. Sampel ini
  sengaja dikekalkan pada SDK tersebut.
- `AzureOpenAI()` dikekalkan dengan sengaja apabila masih sesuai (embeddings dan penjanaan imej),
  kerana aliran kerja tersebut bukan sebahagian daripada penghijrahan Responses API.
- `text-embedding-ada-002` rujukan dikekalkan apabila indeks embeddings yang telah diprakira bergantung padanya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->