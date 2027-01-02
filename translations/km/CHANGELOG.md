# កំណត់ហេតុនៃការផ្លាស់ប្តូរ

ការផ្លាស់ប្តូរគួរឱ្យកត់សម្គាល់ទាំងអស់ចំពោះកម្មវិធីសិក្សា Generative AI for Beginners ត្រូវបានកត់ត្រានៅក្នុងឯកសារនេះ។

ទម្រង់នេះផ្អែកលើ [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)។ ដោយសារនេះជា
កម្មវិធីសិក្សា មិនមែនជាកញ្ចប់កម្មវិធីដែលមានកំណែទេ ធាតុនានាត្រូវបានចាត់ជាក្រុមតាមកាលបរិច្ឆេទ។

## [2026-12-04] — ធ្វើបច្ចុប្បន្នភាពមេរៀនទី 17 ស្តីពីការអភិវឌ្ឍភ្នាក់ងារ

### បានផ្លាស់ប្តូរ

- បានកំណត់ Microsoft Agent Framework ជាក្របខណ្ឌចម្បងសម្រាប់មេរៀនទី 17 ជំនួស
  មេរៀនអំពី executor ចាស់ និងគម្រោងស្រាវជ្រាវ ដោយប្រើ Foundry Models វដ្តជីវិតភ្នាក់ងារដែលគ្រប់គ្រង
  សិទ្ធិប្រើប្រាស់ឧបករណ៍ ការសង្កេតតាមដាន និងលំហូរការងារសម្រាប់អាជីវកម្មចាប់ផ្តើមផ្នែកអប់រំ។
- បានបន្ថែមគំរូ Python 3.11+ ដែលបានកំណត់កំណែ និងសមមូល .NET ដោយប្រើ Entra ID ឧបករណ៍ដែលមានប្រភេទច្បាស់លាស់
  និងសម័យប្រើប្រាស់ដែលរក្សាទុកបាន។ បានធ្វើបច្ចុប្បន្នភាពការណែនាំរៀបចំទូទៅ និងអត្ថបទជំនួសរូបភាព។
- បានសម្គាល់ការបកប្រែដែលបង្កើតដោយស្វ័យប្រវត្តិ និងទិន្នន័យមេតារូបភាពឱ្យបង្កើតឡើងវិញតាមលំហូរការងារ។ ឯកសារ
  ដែលបានបកប្រែទុកដដែល។

## [2026-11-03] — ប្តូរចេញពី Azure AI Inference SDK ដែលត្រូវបានបញ្ឈប់

### បានផ្លាស់ប្តូរ

- បេតា `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ត្រូវបាន
  [បញ្ឈប់នៅថ្ងៃទី 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  គំរូ Microsoft Foundry Models ក្នុងមេរៀនទី 04, 06, 07, 08, 11 និង 21 (`githubmodels-*` និង
  `js-githubmodels`) ឥឡូវប្រើ `openai` SDK ដែលមានស្ថិរភាព ដោយភ្ជាប់ទៅកាន់ចំណុចបញ្ចប់ Foundry `/openai/v1/` ដូចជា៖
  `client.responses.create()` សម្រាប់ `gpt-5-mini`និង `client.chat.completions.create()` សម្រាប់
  Llama `temperature` ការបង្ហាញ និងគំរូ Llama ក្នុងមេរៀនទី 21។ ឥឡូវគំរូ JS សម្រាប់ការហៅឧបករណ៍ក្នុងមេរៀនទី 11 ប្រើ
  Responses API `function_call` / `function_call_output` ជាធាតុ។
- `AZURE_INFERENCE_ENDPOINT` ឥឡូវជា URL មូលដ្ឋាននៃធនធាន Foundry
  (`https://<resource-name>.services.ai.azure.com`ដោយគ្មាន `/models` បច្ច័យ)។ គំរូបន្ថែម `/openai/v1/`.
- បានដកចេញ `azure-ai-inference` ពី `requirements.txt`, `pyproject.toml`ហើយកុងតឺន័រអភិវឌ្ឍន៍
  បរិស្ថាន និង `@azure-rest/ai-inference` / `@azure/core-auth` ពីឯកសារនៅ root និងឯកសារ
  `js-githubmodels` `package.json` ។ បានបង្កើនកម្រិតអប្បបរមារបស់ Python `openai` ទៅជា `>=1.66.0` (Responses API).

## [2026-07-16] — ការផ្ទៀងផ្ទាត់ខ្លឹមសារ + ធនធានរូបភាពមេរៀនទី 09

### បានផ្លាស់ប្តូរ

- **មេរៀនទី 10 (កម្មវិធី AI ដែលប្រើកូដតិច):** បានធ្វើបច្ចុប្បន្នភាពតំណភ្ជាប់ `docs.microsoft.com/powerapps/...` Dataverse
  ចាស់ចំនួនពីរ ទៅកាន់តំណភ្ជាប់បច្ចុប្បន្នដែល `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (បានផ្ទៀងផ្ទាត់ថាដំណើរការពិត).
- **មេរៀនទី 17 (ភ្នាក់ងារ AI):** បានធ្វើទំនើបកម្មឧទាហរណ៍គំរូដែលហួសសម័យ (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) និងឈ្មោះ deployment ជំនួសក្នុងគំរូ Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **root `README.md`:** បានបន្ថែម `?WT.mc_id=academic-105485-koreyst` លេខសម្គាល់តាមដានដែលបាត់ទៅកាន់តំណភ្ជាប់
  *Microsoft for Startups* ។
- **ធនធានរូបភាពមេរៀនទី 09** បានបង្កើតឡើងវិញដោយប្រើ `gpt-image` គំរូ៖ `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`និង
  `images/startup.png` (ឧទាហរណ៍កែរូបភាពមុន/និងក្រោយ ត្រូវបានបង្កើតតាមរយៈការហៅ
  `client.images.edit` ពិត ដោយប្រើរបាំងដែលបានបង្កើត).

### បានផ្ទៀងផ្ទាត់

- បានពិនិត្យ README សម្រាប់មេរៀនទី 01, 03, 05, 12, 14 និង 16 — ទាំងអស់មានព័ត៌មានបច្ចុប្បន្ន (ឈ្មោះ និងតំណភ្ជាប់ Microsoft Foundry ត្រឹមត្រូវ
  ដែលត្រឹមត្រូវ)។ មិនត្រូវការការផ្លាស់ប្តូរទេ។
- បានដំណើរការការផ្ទៀងផ្ទាត់ Markdown ពេញលេញលើឯកសារ Markdown ទាំង 41 ក្នុងឃ្លាំងកូដ (ដោយមិនរាប់បញ្ចូលការបកប្រែ) ដើម្បីពិនិត្យ
  ផ្លូវឯកសារដែលលែងប្រើ `/en-us/` ភាសា Microsoft ឈ្មោះផលិតផល/និងគំរូដែលហួសសម័យ លេខសម្គាល់តាមដានដែលបាត់
  និងតំណភ្ជាប់រូបភាពដែលទាក់ទងខូច/។ មានតែចន្លោះខ្វះលេខសម្គាល់តាមដានមួយប៉ុណ្ណោះ *Microsoft for Startups* ដែលអាចចាត់វិធានការបាន។ ចំណែកការជូនដំណឹងផ្សេងទៀតទាំងអស់ត្រូវបានបញ្ជាក់ថាជាការជូនដំណឹងមិនពិត
  ។ (តំណភ្ជាប់ការបកប្រែដែលបង្កើតដោយស្វ័យប្រវត្តិ
  កន្លែងដាក់ដែលបានបិទជាមតិយោបល់ និង URL រចនាសម្ព័ន្ធរបស់ភាគីទីបី `/en/` ។).

## [2026-07-15] — មេរៀនទី 09 (កម្មវិធីរូបភាព) សរសេរឡើងវិញសម្រាប់ GPT Image Models

### បានផ្លាស់ប្តូរ

- **បានសរសេរមេរៀនទី 09 ឡើងវិញ «ការបង្កើតកម្មវិធីបង្កើតរូបភាព"** ដោយផ្អែកលើ **`gpt-image`**
  ក្រុមគំរូបច្ចុប្បន្ន (លំនាំដើម **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ក៏ទូទៅមានស្ថិរភាព (GA) ដែរ)ដោយជំនួស
  ខ្លឹមសារ DALL·E 2/3 ចាស់។ ការកែតម្រូវសំខាន់ៗ៖
  - `gpt-image` គំរូបញ្ជូនរូបភាពត្រឡប់ជាទម្រង់ **base64 (`b64_json`)**, មិនមែនជា URL ទេ។ បានធ្វើបច្ចុប្បន្នភាពគំរូទាំងអស់ ដើម្បីប្រើ
    `base64.b64decode(...)` ជំនួសឱ្យការទាញយក `url` ដោយប្រើ `requests`.
  - បានដំឡើងកំណែ API រូបភាពទៅជា `2025-04-01-preview`.
  - បានជំនួសផ្នែក «temperature» ដែលប្រឌិតឡើង (គំរូរូបភាពមិនទទួលយក `temperature`) និង
    មាតិកាបង្កើតបម្រែបម្រួលរូបភាពដែលមានតែ DALL·E-2 **បម្រែបម្រួលរូបភាព** ដោយផ្នែក **កែសម្រួលរូបភាព** (របាំង/បំពេញតំបន់ក្នុងរូបភាព) ។
  - បានធ្វើបច្ចុប្បន្នភាព `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`ទាំងពីរ
    សៀវភៅកត់ត្រាលំហាត់ (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)និងសៀវភៅកត់ត្រា .NET `.dib` ។

### បានលុបចេញ

- បានលុប `python/aoai-app-variation.py` និង `python/oai-app-variation.py` គំរូដែលលែងប្រើ
  (`images.create_variation` គាំទ្រតែ DALL·E-2 ប៉ុណ្ណោះ ហើយមិនត្រូវបាន `gpt-image`).
- បានលុបធនធានរូបភាពដែលលែងប្រើចំនួន 4 ដែលពាក់ព័ន្ធនឹងផ្នែកប្រៀបធៀប temperature ដែលបានដកចេញ
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- បានដកចេញ `requests` dependency ដែលមិនចាំបាច់ពីគំរូ Python និង requirements របស់មេរៀន។

### បានផ្ទៀងផ្ទាត់

- បានដំណើរការ `aoai-app.py` ពីដើមដល់ចប់ ដោយប្រើគំរូដែលបានដាក់ពង្រាយ `gpt-image-1.5` ហើយបញ្ជាក់ថាលំហូរ base64
  ឌិកូដ/និងរក្សាទុក បង្កើតឯកសារ PNG បានត្រឹមត្រូវ។ បានបញ្ជាក់ថាសៀវភៅកត់ត្រាមានទម្រង់ JSON ត្រឹមត្រូវ។

## [2026-07-14] — ការធ្វើបច្ចុប្បន្នភាពគំរូលំនាំដើម + ការណែនាំអំពីគំរូ reasoning

### បានផ្លាស់ប្តូរ

- **គំរូជជែកលំនាំដើម `gpt-4o-mini` → `gpt-5-mini`** នៅទូទាំងគំរូដែលអាចដំណើរការបានក្នុងកម្មវិធីសិក្សា
  ឯកសារ និងការកំណត់រចនាសម្ព័ន្ធ។ ការផ្លាស់ប្តូរនេះផ្អែកលើស្ថានភាពវដ្តជីវិតរបស់គំរូ៖ នៅលើ Microsoft Foundry
  `gpt-4o-mini` (នឹងត្រូវដកចេញនៅ 2026-10-01) ហើយក្រុមទាំងមូល `gpt-4.1` គ្រួសារ (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`នឹងត្រូវដកចេញនៅ 2026-10-14) កំពុង **ត្រូវបានដកចេញ**, ចំណែក **គ្រួសារ GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) មានជាទូទៅ (Generally Available)** (នឹងត្រូវដកចេញនៅ 2027-02-06). បានធ្វើបច្ចុប្បន្នភាព៖
  - `.env.copy`, `00-course-setup/03-providers.md` (deployment ដែលបានណែនាំ និង `az cognitiveservices`
    ពាក្យបញ្ជាដាក់ពង្រាយ)និង README សម្រាប់មេរៀនទី 04, 06, 07 និង 15។
  - គំរូ Python ក្នុងមេរៀនទី 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) និងស្គ្រីបមេរៀនទី 08។
  - TypeScript / គំរូ JavaScript ក្នុងមេរៀនទី 06, 07 និង 11 ព្រមទាំង `.dib` សៀវភៅកត់ត្រា .NET សម្រាប់
    មេរៀនទី 06 និង 07។
  - សៀវភៅកត់ត្រាលំហាត់ក្នុងមេរៀនទី 04, 06, 07 និង 11 (ក្រឡាកូដ)ព្រមទាំង `shared/python/api_utils.py`
    ឧទាហរណ៍ docstring។
- **ការណែនាំអំពីប៉ារ៉ាម៉ែត្ររបស់គំរូ reasoning (ថ្មី).** `gpt-5-mini` គឺជា *គំរូ reasoning* វាមិន **គាំទ្រ**
  ទេ `temperature`/`top_p`ហើយប្រើ `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) ជំនួសវិញ `max_tokens`. ដូច្នេះ៖
  - បានដកចេញ `temperature`/`top_p`/`max_tokens` ពីគំរូដែលឥឡូវប្រើជាលំនាំដើម `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`និង README RAG ក្នុងមេរៀនទី 15).
  - បានបន្ថែមកំណត់ចំណាំមួយ **"គំរូ reasoning មិនប្រើ `temperature`"** ក្នុងមេរៀនទី 06 ដោយពន្យល់ថា
    គំរូ reasoning ត្រូវបានណែនាំដោយប្រើ **វិស្វកម្ម prompt + ការគ្រប់គ្រង reasoning** ជាជាង
    ប៉ារ៉ាម៉ែត្រការជ្រើសរើសគំរូ ខណៈដែល `temperature`/`top_p` នៅតែមានសុពលភាពលើគំរូដែលមិនប្រើ reasoning
    (GPT-4.x, Mistral, Llama, Phi និងគំរូបើកចំហ).
- **`gpt-5-mini` មិនត្រូវបានប្រើសម្រាប់មេរៀនបង្រៀន fine-tuning ទេ (មេរៀនទី 18).** GPT-5 គាំទ្រតែ
  ការកែសម្រួលដោយ reinforcement ប៉ុណ្ណោះ (RFT)។ មេរៀន fine-tuning ដោយមានការត្រួតពិនិត្យក្នុងមេរៀនទី 18 (SFT) នៅតែប្រើ
  `gpt-4.1-mini`ដែលគាំទ្រ SFT/និង DPO។
- **ការបង្ហាញ Temperature ប្រើគំរូ Llama.** ដើម្បីបន្តបង្រៀនអំពី `temperature` (គំរូ reasoning ណាខ្លះ
  ដែលបដិសេធ)គេប្រើគំរូ `Llama-3.3-70B-Instruct` តាមរយៈចំណុចបញ្ចប់ Foundry Models។ បានបន្ថែមអថេរ
  `AZURE_INFERENCE_CHAT_MODEL` ទៅកាន់ `.env.copy`សៀវភៅកត់ត្រាមេរៀនទី 04 និង/06 `githubmodels` សៀវភៅកត់ត្រា
  និង `06` `js-githubmodels` គំរូអានវា (ដោយប្រើតម្លៃជំនួស `Llama-3.3-70B-Instruct`) ហើយរក្សា
  `temperature`/`top_p`/`max_tokens` ការបង្ហាញរបស់វា។
- **JS / គំរូ .NET ត្រូវបានធ្វើបច្ចុប្បន្នភាពសម្រាប់ GPT-5.** បានដកចេញ `temperature`/`top_p`/`max_tokens` ពីគំរូ GPT-5
  គំរូ (`06` `recipe-app` TypeScript `06` `.dib` និង .NET — ដែលបង្កើន `MaxOutputTokenCount`
  ដើម្បីកុំឱ្យលទ្ធផល reasoning ត្រូវបានកាត់ចោល)។ គំរូ `06` `js-githubmodels` ប្រើ Llama ដើម្បីរក្សា
  ការបង្ហាញ temperature របស់វា។ `.dib` កំណត់ចំណាំ `Azure.AI.Inference` និងគំរូ Llama ជាវិធី
  បង្ហាញ `Temperature` ក្នុង .NET។
- បានទុក `gpt-4o-mini` / `gpt-5-mini` នៅដដែលត្រង់កន្លែងដែលនៅតែត្រឹមត្រូវ៖ `tiktoken` ឯកសារយោងការអ៊ិនកូដ token
  បញ្ជីភាពអាចប្រើបានក្នុងកាតាឡុកគំរូ និងគំរូ speech ក្នុងមេរៀនទី 02 (`gpt-4o-transcribe`).
- គំរូក្នុងមេរៀនទី 20 (Mistral) និងមេរៀនទី 21 (Meta) នៅតែប្រើ `temperature`/`max_tokens` ព្រោះគោលដៅរបស់វាគឺ
  គំរូ Mistral/និង Llama ដែលគាំទ្រប៉ារ៉ាម៉ែត្រទាំងនោះ។

## [2026-07-06] — ការធ្វើទំនើបកម្មខ្លឹមសារឡើងវិញ

ការធ្វើបច្ចុប្បន្នភាពទូលំទូលាយ ដើម្បីឱ្យកម្មវិធីសិក្សាត្រឹមត្រូវសម្រាប់ឆ្នាំ 2026៖ API ទំនើប ឈ្មោះផលិតផលបច្ចុប្បន្ន និង
ឈ្មោះគំរូ ការណែនាំអ្នកផ្តល់សេវាដែលបានធ្វើបច្ចុប្បន្នភាព និងឧបករណ៍បទពិសោធន៍អ្នកអភិវឌ្ឍន៍ថ្មី។

### បានបន្ថែម

- **Microsoft Agent Framework** ផ្នែកមួយក្នុងមេរៀន `17-ai-agents` ដែលគ្របដណ្តប់ភ្នាក់ងារជជែកតែមួយ
  ឧបករណ៍/ការហៅមុខងារ Azure OpenAI (Microsoft Foundry) ការកំណត់រចនាសម្ព័ន្ធ និងការរៀបចំលំហូរការងារ
  ភ្នាក់ងារច្រើន (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** ត្រូវបានពន្យល់ជាអ្នកផ្តល់សេវាក្រៅបណ្តាញ / នៅលើឧបករណ៍ (ជាមួយ Ollama) ក្នុង
  `00-course-setup/03-providers.md` និងមេរៀន `19-slm`.
- **លំហូរការងារសមាហរណកម្មជាបន្តបន្ទាប់**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (បានបង្ខំឱ្យប្រើលើ `shared/`
    ម៉ូឌុលដែលថែទាំ និងជាការណែនាំលើផ្នែកផ្សេងទៀតនៃកម្មវិធីសិក្សា)។ ក៏មានការដំណើរការ ESLint ជាការណែនាំ និងការងារ pytest ផងដែរ។
  - `.github/workflows/security.yml` — ការវិភាគ CodeQL (Python + JavaScript/TypeScript) និង
    ការពិនិត្យ dependency លើ pull request។
- **ឈុតតេស្ត** នៅក្រោម `tests/` — តេស្ត pytest ចំនួន 41 គ្របដណ្តប់ម៉ូឌុលឧបករណ៍ប្រើប្រាស់រួម។
- **ជំនាញផ្លាស់ប្តូរ Azure OpenAI → Responses API** នៅក្រោម
  `.github/skills/azure-openai-to-responses/` ត្រូវបានប្រើដើម្បីណែនាំការផ្លាស់ប្តូរ API។

### បានផ្លាស់ប្តូរ

- **Chat Completions API → Responses API** នៅទូទាំងគំរូជជែក Python និង TypeScript ទាំងអស់
  (`client.responses.create(...)` → `response.output_text`)រួមទាំងមេរៀនទី 04, 06, 07, 11
  15 និង 18 ព្រមទាំង README របស់មេរៀនទាំងនោះ។
- **GitHub Models → Microsoft Foundry Models** នៅទូទាំងអត្ថបទ តំណ និងឧទាហរណ៍។ GitHub Models
  នឹងបញ្ចប់សេវានៅចុងខែកក្កដា ឆ្នាំ 2026; ឥឡូវនេះឧទាហរណ៍ចង្អុលទៅកាតាឡុកម៉ូដែល Microsoft Foundry ហើយប្រើ
  ទាំង `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` អថេរបរិស្ថាន។
- **`.env.copy`, `AGENTS.md`, និងឯកសាររបស់អ្នកផ្តល់សេវា** ត្រូវបានធ្វើបច្ចុប្បន្នភាពដើម្បីបង្ហាញថា Azure OpenAI ឥឡូវនេះជាផ្នែកមួយនៃ
  Microsoft Foundry ហើយកំណែ API លំនាំដើមត្រូវបានដំឡើងទៅ `2024-10-21`.
- **ឧទាហរណ៍ TypeScript** (មេរៀន 06, 07, 08, 11) ត្រូវបានប្ដូរចេញពី `@azure/openai`
  SDK បេតាដែលលែងប្រើ ទៅកាន់កញ្ចប់ `openai` នេះ (កម្មវិធីជជែកប្រើ Responses API; កម្មវិធីស្វែងរកប្រើ
  កម្មវិធីភ្ញៀវ embeddings).
- **.សៀវភៅកត់ត្រា .NET** (`dotnet/*.dib`) ត្រូវបានធ្វើឱ្យមានស្តង់ដារដូចគ្នា `Azure.AI.OpenAI` **2.1.0**: មេរៀន 06 និង 07
  ប្រើ `ChatClient` API ខណៈមេរៀន 08 ប្រើ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)ហើយ
  មេរៀន 09 ប្រើ `ImageClient` (`GenerateImage`) ជាមួយ `gpt-image-1`, ជំនួសឱ្យ
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` ពី `1.0.0-beta.9`.
- **ការធ្វើទំនើបកម្មឈ្មោះផលិតផល**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (មេរៀន 14, 16, 17) និង "Bing" → **Microsoft Copilot** (មេរៀន 12), ដែលពាក្យទាំងនោះសំដៅលើ
  ផលិតផលបច្ចុប្បន្ន។
- **DevContainer** (`.devcontainer/`) ឥឡូវនេះរួមមាន Pylance, Black, Ruff, ESLint, Prettier និង Copilot
  ផ្នែកបន្ថែម បើកការធ្វើទ្រង់ទ្រាយពេលរក្សាទុក និងដំឡើង `ruff`, `black`, `mypy`, និង `pytest` ដូច្នេះការត្រួតពិនិត្យ CI
  អាចត្រូវបានធ្វើឡើងវិញក្នុងមូលដ្ឋាន។
- **ការបង្កើតរូបភាព** (មេរៀន 09) ណែនាំឱ្យប្រើ `gpt-image-1` សម្រាប់ Azure (កាតាឡុក Azure បានដកចេញ
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ត្រូវបានធ្វើបច្ចុប្បន្នភាពដើម្បីបង្ហាញការងារដែលបានបញ្ចប់ (ការផ្លាស់ប្តូរ API, CI,
  DevContainer, ការធ្វើតេស្ត) និងព័ត៌មានបច្ចុប្បន្ន (ការបកប្រែត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិដោយ
  Azure Co-op Translator; Assistants API ត្រូវបានជំនួសដោយ Responses API).

### បានកែតម្រូវ

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ឥឡូវនេះត្រឡប់មកវិញនូវ
  ខ្សែអក្សរទទេសម្រាប់ធាតុបញ្ចូលដែលមានតែចន្លោះទទេ ជំនួសឱ្យការបញ្ចេញកំហុស "ខ្លីពេក" (ស្របតាមករណី
  `None` នេះ). បានរកឃើញ និងគ្របដណ្តប់ដោយសំណុំតេស្តថ្មី។
- **ឧទាហរណ៍រូបភាពក្នុងមេរៀន 09** — បានកែបញ្ហាពិតប្រាកដ៖ `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  និងអថេរមួយដែលបានបាំង `openai` ម៉ូឌុល។
- **សៀវភៅកត់ត្រា RAG ក្នុងមេរៀន 15** — បានជួសជុលការរៀបចំកម្មវិធីភ្ញៀវ ហើយជំនួស `DataFrame.append`
  ដែលត្រូវបានដកចេញ ដោយ `pd.concat`និងធ្វើទំនើបកម្មការប្រើប្រាស់ SDK ចាស់។
- ឈ្មោះម៉ូដែលដែលលែងប្រើ / ដែលត្រូវបានដកចេញពីការប្រើប្រាស់ (`gpt-3.5-turbo`, `gpt-35-turbo`) ត្រូវបានជំនួសដោយ `gpt-4o-mini`
  នៅក្នុងឧទាហរណ៍ដែលកំពុងប្រើ; លទ្ធផល fine-tuning ប្រវត្តិសាស្ត្រក្នុងមេរៀន 18 ត្រូវបានរក្សាទុក និងបន្ថែមចំណារពន្យល់
  ជាជាងសរសេរឡើងវិញ។

### លែងប្រើ / កំណត់ចំណាំ

- **ឧទាហរណ៍ Microsoft Foundry Models** ដែលប្រើ `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ចំណែកឯ `githubmodels-*` និង `js-githubmodels` ឧទាហរណ៍ និងមេរៀន 19, 20,
  និង 21 — នៅតែប្រើ Model Inference API ដែលមិន **គាំទ្រ** Responses API។ ទាំងនេះត្រូវបាន
  រក្សាទុកឱ្យនៅប្រើ SDK នោះដោយចេតនា។
- `AzureOpenAI()` ត្រូវបានរក្សាទុកដោយចេតនា នៅកន្លែងដែលវានៅតែសមស្រប (embeddings និងការបង្កើតរូបភាព),
  ព្រោះលំហូរការងារទាំងនេះមិនមែនជាផ្នែកនៃការផ្លាស់ប្តូរទៅ Responses API ទេ។
- `text-embedding-ada-002` ឯកសារយោងត្រូវបានរក្សាទុក នៅកន្លែងដែលលិបិក្រម embedding ដែលបានគណនាជាមុនពឹងផ្អែកលើវា។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->