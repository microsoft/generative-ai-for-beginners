# Log perubahan

Semua perubahan ketara pada kurikulum Generative AI for Beginners didokumenkan dalam fail ini.

Format ini berdasarkan [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Oleh sebab ini ialah
kurikulum pembelajaran dan bukannya pakej perisian berversi, entri dikumpulkan mengikut tarikh.

## [2026-12-04] — Segarkan semula pembangunan ejen Pelajaran 17

### Diubah

- Menjadikan Microsoft Agent Framework sebagai rangka kerja utama Pelajaran 17, menggantikan tutorial
  executor dan projek penyelidikan legasi dengan Foundry Models, kitar hayat ejen terurus,
  kebenaran alat, kebolehcerapan dan aliran kerja syarikat pemula pendidikan.
- Menambah sampel Python 3.11+ yang dipinkan dan padanan .NET menggunakan Entra ID, alat bertip
  dan sesi berterusan; mengemas kini panduan persediaan bersama dan teks alternatif imej.
- Menandakan terjemahan yang dijana dan metadata imej untuk penjanaan semula aliran kerja;
  fail terjemahan kekal tanpa perubahan.

## [2026-11-03] — Beralih daripada Azure AI Inference SDK yang telah ditamatkan

### Diubah

- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) telah
  [ditamatkan pada 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Sampel Microsoft Foundry Models dalam pelajaran 04, 06, 07, 08, 11 dan 21 (`githubmodels-*` serta
  `js-githubmodels`) kini menggunakan `openai` SDK yang stabil dengan Foundry `/openai/v1/` titik akhir:
  `client.responses.create()` untuk `gpt-5-mini`, dan `client.chat.completions.create()` untuk
  Llama `temperature` demo dan model Llama Pelajaran 21. Sampel panggilan alat JS Pelajaran 11 kini menggunakan item
  Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` kini ialah URL asas sumber Foundry
  (`https://<resource-name>.services.ai.azure.com`, tanpa `/models` akhiran); sampel menambah `/openai/v1/`.
- Mengalih keluar `azure-ai-inference` daripada `requirements.txt`, `pyproject.toml`, dan persekitaran bekas dev
  serta `@azure-rest/ai-inference` / `@azure/core-auth` daripada fail akar dan
  `js-githubmodels` `package.json` . Menaikkan paras minimum Python kepada `openai` Responses API `>=1.66.0` (.).

## [2026-07-16] — Pengesahan Kandungan + Aset Imej Pelajaran 09

### Diubah

- **Pelajaran 10 (aplikasi AI kod rendah):** mengemas kini dua pautan `docs.microsoft.com/powerapps/...` Dataverse
  yang telah ditamatkan kepada pautan semasa yang `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (disahkan masih aktif).
- **Pelajaran 17 (ejen AI):** memodenkan contoh model yang lapuk (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) dan nama penggunaan contoh dalam Agent Framework yang hanya merupakan ruang letak
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Akar `README.md`:** menambah ID penjejakan yang tiada pada `?WT.mc_id=academic-105485-koreyst` pautan
  *Microsoft for Startups* .
- **Aset imej Pelajaran 09** dijana semula menggunakan `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, dan
  `images/startup.png` (pasangan sebelum dan selepas dalam contoh penyuntingan dihasilkan melalui/panggilan sebenar
  `client.images.edit` dengan topeng yang dijana).

### Disahkan

- Mengaudit README untuk pelajaran 01, 03, 05, 12, 14 dan 16 — semuanya menggunakan (penamaan dan pautan Microsoft Foundry yang betul
  semuanya terkini); tiada perubahan diperlukan.
- Menjalankan pengesahan markdown penuh merentas kesemua 41 fail markdown dalam repositori (tidak termasuk terjemahan) untuk mengesan
  laluan dokumentasi yang ditamatkan, `/en-us/` lokal Microsoft, nama produk dan/model yang lapuk, ID penjejakan yang hilang
  serta pautan relatif dan/imej yang rosak. Hanya satu jurang ID penjejakan *Microsoft for Startups* yang boleh diambil tindakan; semua tanda lain disahkan sebagai positif palsu
  yang boleh diambil tindakan; semua tanda lain disahkan sebagai positif palsu (pautan terjemahan yang dijana secara automatik,
  ruang letak yang dikomen keluar dan URL struktur pihak ketiga `/en/` .).

## [2026-07-15] — Pelajaran 09 (Aplikasi Imej) Penulisan semula untuk Model GPT Image

### Diubah

- **Menulis semula Pelajaran 09 "Membina Aplikasi Penjanaan Imej"** berdasarkan **`gpt-image`**
  keluarga model semasa (lalai **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` juga GA)), menggantikan kandungan
  DALL·E 2/3 legasi. Pembetulan utama:/Kandungan DALL·E 2/3 legasi. Pembetulan utama:
  - `gpt-image` model mengembalikan imej sebagai **base64 (`b64_json`)**, bukan URL. Mengemas kini semua sampel untuk
    `base64.b64decode(...)` dan bukannya memuat turun `url` dengan `requests`.
  - Menaikkan versi API imej kepada `2025-04-01-preview`.
  - Menggantikan bahagian "suhu" yang direka-reka (model imej tidak menerima `temperature`) dan kandungan
    imej khusus DALL·E-2 **variasi** dengan bahagian **penyuntingan imej** (topeng/inpainting) .
  - Mengemas kini `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, kedua-dua
    notebook tugasan (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)serta notebook .NET `.dib` .

### Dialih keluar

- Memadam `python/aoai-app-variation.py` dan `python/oai-app-variation.py` sampel
  (`images.create_variation` ialah khusus DALL·E-2 dan tidak disokong oleh `gpt-image`).
- Memadam 4 aset imej yatim yang berkaitan dengan bahagian perbandingan suhu yang dialih keluar
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Menggugurkan kebergantungan `requests` yang tidak diperlukan daripada sampel Python dan requirements pelajaran.

### Disahkan

- Menjalankan `aoai-app.py` ujian hujung ke hujung menggunakan `gpt-image-1.5` model yang digunakan dan mengesahkan aliran penyahkodan base64
  serta/penyimpanan menghasilkan PNG. Notebook disahkan sebagai JSON yang sah.

## [2026-07-14] — Kemas Kini Model Lalai + Panduan Model Penaakulan

### Diubah

- **Model sembang lalai `gpt-4o-mini` → `gpt-5-mini`** merentas sampel kurikulum yang boleh dijalankan,
  dokumen dan konfigurasi. Perubahan ini didorong oleh status kitar hayat model: pada Microsoft Foundry,
  `gpt-4o-mini` (ditamatkan pada 2026-10-01) dan seluruh `gpt-4.1` keluarga (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ditamatkan pada 2026-10-14) sedang **dihentikan**, manakala **keluarga GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) tersedia secara umum** (ditamatkan pada 2027-02-06). Dikemas kini:
  - `.env.copy`, `00-course-setup/03-providers.md` (penggunaan yang disyorkan dan `az cognitiveservices`
    arahan penggunaan), serta README untuk pelajaran 04, 06, 07 dan 15.
  - Sampel Python dalam Pelajaran 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) dan skrip Pelajaran 08.
  - Sampel TypeScript / JavaScript dalam pelajaran 06, 07 dan 11, serta `.dib` notebook .NET untuk
    pelajaran 06 dan 07.
  - Notebook tugasan dalam pelajaran 04, 06, 07 dan 11 (sel kod), serta `shared/python/api_utils.py`
    contoh docstring.
- **Panduan parameter model penaakulan (baharu).** `gpt-5-mini` ialah model *penaakulan* : ia **tidak**
  menyokong `temperature`/`top_p`, dan menggunakan `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) sebaliknya `max_tokens`. Oleh itu:
  - Mengalih keluar `temperature`/`top_p`/`max_tokens` daripada sampel yang kini menggunakan lalai `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README RAG Pelajaran 15).
  - Menambah **"Model penaakulan tidak menggunakan `temperature`"** nota pada Pelajaran 06, yang menerangkan bahawa
    model penaakulan dipandu melalui **kejuruteraan gesaan + kawalan penaakulan** dan bukannya
    tetapan pensampelan, manakala `temperature`/`top_p` kekal sah untuk model bukan penaakulan
    (GPT-4.x, Mistral, Llama, Phi, model terbuka).
- **`gpt-5-mini` tidak digunakan untuk tutorial penalaan halus (Pelajaran 18).** GPT-5 hanya menyokong
  penalaan halus pengukuhan (RFT); panduan penalaan halus terselia Pelajaran 18 (SFT) mengekalkan
  `gpt-4.1-mini`, yang menyokong SFT/DPO.
- **Demo suhu menggunakan model Llama.** Untuk terus mengajar `temperature` (model penaakulan yang
  menolak), model `Llama-3.3-70B-Instruct` digunakan melalui titik akhir Foundry Models. Menambah pemboleh ubah baharu
  `AZURE_INFERENCE_CHAT_MODEL` kepada `.env.copy`; notebook Pelajaran 04 dan/06 `githubmodels` sampel
  membacanya `06` `js-githubmodels` sampel membacanya (dengan nilai sandaran `Llama-3.3-70B-Instruct`) dan mengekalkan
  `temperature`/`top_p`/`max_tokens` demo mereka.
- **JS / Sampel .NET dikemas kini untuk GPT-5.** Mengalih keluar `temperature`/`top_p`/`max_tokens` daripada sampel GPT-5
  sampel (`06` `recipe-app` TypeScript, `06` `.dib` .NET - yang turut menaikkan `MaxOutputTokenCount`
  supaya output penaakulan tidak terpotong). Sampel `06` `js-githubmodels` kini menggunakan Llama untuk mengekalkan
  demo suhunya. Nota `.dib` menyatakan bahawa `Azure.AI.Inference` + model Llama ialah cara untuk
  menunjukkan `Temperature` dalam .NET.
- Mengekalkan `gpt-4o-mini` / `gpt-5-mini` di tempat asal apabila masih tepat: `tiktoken` rujukan pengekodan token
  senarai ketersediaan katalog model dan model pertuturan Pelajaran 02 (`gpt-4o-transcribe`).
- Pelajaran 20 (Mistral) dan Pelajaran 21 (Meta) mengekalkan sampel `temperature`/`max_tokens` kerana ia menyasarkan model
  Mistral/dan Llama, yang menyokong parameter tersebut.

## [2026-07-06] — Segar Semula Pemodenan Kandungan

Penyegaran menyeluruh untuk memastikan kurikulum tepat bagi tahun 2026: API moden, nama produk dan
model semasa, panduan penyedia yang dikemas kini serta alatan pengalaman pembangun yang baharu.

### Ditambah

- **Microsoft Agent Framework** bahagian dalam pelajaran `17-ai-agents` yang merangkumi ejen sembang tunggal,
  alat/panggilan fungsi, Azure OpenAI (Microsoft Foundry) konfigurasi dan orkestrasi aliran kerja
  berbilang ejen (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** didokumenkan sebagai penyedia luar talian / pada peranti (bersama Ollama) dalam
  `00-course-setup/03-providers.md` dan pelajaran `19-slm`.
- **Aliran kerja penyepaduan berterusan**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (dikuatkuasakan pada `shared/`
    modul yang diselenggara, berbentuk nasihat bagi bahagian kurikulum yang lain), semakan ESLint berbentuk nasihat dan tugas pytest.
  - `.github/workflows/security.yml` — Analisis CodeQL (Python + JavaScript/TypeScript) serta
    semakan kebergantungan pada permintaan tarik.
- **Suite ujian** di bawah `tests/` — 41 ujian pytest yang meliputi modul utiliti bersama.
- **Kemahiran migrasi Azure OpenAI → Responses API** di bawah
  `.github/skills/azure-openai-to-responses/` digunakan untuk membimbing migrasi API.

### Diubah

- **Chat Completions API → Responses API** merentas semua sampel sembang Python dan TypeScript
  (`client.responses.create(...)` → `response.output_text`), termasuk pelajaran 04, 06, 07, 11,
  15 dan 18, serta README masing-masing.
- **GitHub Models → Microsoft Foundry Models** di seluruh prosa, pautan dan sampel. GitHub Models
  akan ditamatkan pada penghujung Julai 2026; sampel kini merujuk kepada katalog model Microsoft Foundry dan menggunakan
  pemboleh ubah `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` persekitaran.
- **`.env.copy`, `AGENTS.md`dan dokumen penyedia** dikemas kini untuk mencerminkan bahawa Azure OpenAI kini merupakan sebahagian
  daripada Microsoft Foundry, dan versi API lalai dinaikkan kepada `2024-10-21`.
- **Sampel TypeScript** (pelajaran 06, 07, 08, 11) telah beralih daripada `@azure/openai`
  SDK beta kepada `openai` pakej (aplikasi sembang menggunakan Responses API; aplikasi carian menggunakan
  klien embeddings).
- **.Buku nota .NET** (`dotnet/*.dib`) diseragamkan menggunakan `Azure.AI.OpenAI` **2.1.0**: pelajaran 06 dan 07
  menggunakan `ChatClient` API, pelajaran 08 menggunakan `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), dan
  pelajaran 09 menggunakan `ImageClient` (`GenerateImage`) dengan `gpt-image-1`, menggantikan yang lama daripada
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` daripada `1.0.0-beta.9`.
- **Pemodenan nama produk**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (pelajaran 14, 16, 17) dan "Bing" → **Microsoft Copilot** (pelajaran 12), apabila nama tersebut merujuk kepada produk
  semasa.
- **DevContainer** (`.devcontainer/`) kini menyertakan Pylance, Black, Ruff, ESLint, Prettier dan Copilot
  sambungan, mengaktifkan pemformatan semasa menyimpan, dan memasang `ruff`, `black`, `mypy`, dan `pytest` supaya semakan CI
  boleh dihasilkan semula secara setempat.
- **Penjanaan imej** (pelajaran 09) mengesyorkan `gpt-image-1` untuk Azure (katalog Azure tidak lagi menyertakan
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** dikemas kini untuk mencerminkan kerja yang telah diselesaikan (penghijrahan API, CI,
  DevContainer, ujian) dan fakta semasa (terjemahan dihasilkan secara automatik oleh
  Azure Co-op Translator; Assistants API telah digantikan oleh Responses API).

### Dibaiki

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` kini memulangkan rentetan
  kosong untuk input yang hanya mengandungi ruang kosong dan bukannya menimbulkan ralat "terlalu pendek" (selaras dengan
  `None` kes). Ditemui dan diliputi oleh suite ujian baharu.
- **Sampel imej pelajaran 09** — pepijat sebenar telah dibetulkan: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  dan satu pemboleh ubah yang membayangi `openai` modul.
- **Buku nota RAG pelajaran 15** — persediaan klien dibaiki, yang telah dibuang digantikan `DataFrame.append`
  dengan `pd.concat`, dan penggunaan SDK lama dimodenkan.
- Nama model yang tidak digunakan lagi / dan telah ditamatkan (`gpt-3.5-turbo`, `gpt-35-turbo`) digantikan dengan `gpt-4o-mini`
  dalam sampel aktif; output penalaan halus bersejarah dalam pelajaran 18 dikekalkan dan diberikan anotasi
  dan bukannya ditulis semula.

### Nota / Nota

- **Sampel Microsoft Foundry Models** yang menggunakan `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — sampel `githubmodels-*` dan `js-githubmodels` serta pelajaran 19, 20,
  dan 21 — kekal menggunakan Model Inference API, yang tidak **menyokong** Responses API. Sampel ini
  sengaja dikekalkan menggunakan SDK tersebut.
- `AzureOpenAI()` dikekalkan dengan sengaja apabila masih sesuai (embeddings dan penjanaan imej),
  kerana aliran kerja tersebut bukan sebahagian daripada penghijrahan Responses API.
- `text-embedding-ada-002` rujukan dikekalkan apabila indeks embedding yang telah dipraira bergantung padanya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->