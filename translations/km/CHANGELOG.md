# កំណត់ហេតុការផ្លាស់ប្ដូរ

ការផ្លាស់ប្ដូរសំខាន់ៗទាំងអស់ចំពោះកម្មវិធីសិក្សា Generative AI for Beginners ត្រូវបានកត់ត្រាក្នុងឯកសារនេះ។

ទម្រង់នេះផ្អែកលើ [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)។ ដោយសារនេះជា
កម្មវិធីសិក្សា មិនមែនជាកញ្ចប់កម្មវិធីដែលមានកំណែទេ កំណត់ត្រាត្រូវបានដាក់ជាក្រុមតាមកាលបរិច្ឆេទ។

## [2026-12-04] — ធ្វើបច្ចុប្បន្នភាពការអភិវឌ្ឍភ្នាក់ងារក្នុងមេរៀនទី 17

### បានផ្លាស់ប្ដូរ

- កំណត់ Microsoft Agent Framework ជា framework ចម្បងក្នុងមេរៀនទី 17 ដោយជំនួសមេរៀនចាស់ៗ
  អំពី executor និងគម្រោងស្រាវជ្រាវ ដោយប្រើ Foundry Models ការគ្រប់គ្រងវដ្តជីវិតភ្នាក់ងារ
  សិទ្ធិប្រើឧបករណ៍ សមត្ថភាពតាមដាន និងលំហូរការងារសម្រាប់សហគ្រាសអប់រំទើបបង្កើត។
- បានបន្ថែមឧទាហរណ៍ Python 3.11+ ដែលកំណត់កំណែជាក់លាក់ និងឧទាហរណ៍ .NET សមមូលដោយប្រើ Entra ID ឧបករណ៍មានប្រភេទកំណត់
  និងសម័យដែលបានរក្សាទុក; បានធ្វើបច្ចុប្បន្នភាពការណែនាំដំឡើងរួម និងអត្ថបទជំនួសរូបភាព។
- បានសម្គាល់ការបកប្រែដែលបានបង្កើត និងទិន្នន័យមេតារូបភាពសម្រាប់បង្កើតឡើងវិញតាមលំហូរការងារ;
  ឯកសារបកប្រែនៅតែមិនផ្លាស់ប្ដូរ។

## [2026-11-03] — ផ្លាស់ប្ដូរចេញពី Azure AI Inference SDK ដែលបានបញ្ឈប់

### បានផ្លាស់ប្ដូរ

- SDK បេតា `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) ត្រូវបាន
  [បញ្ឈប់នៅថ្ងៃទី 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  ឧទាហរណ៍ Microsoft Foundry Models ក្នុងមេរៀនទី 04, 06, 07, 08, 11 និង 21 (`githubmodels-*` និង
  `js-githubmodels`) ឥឡូវប្រើ SDK កំណែមានស្ថិរភាព `openai` ជាមួយ endpoint របស់ Foundry `/openai/v1/` ៖
  `client.responses.create()` សម្រាប់ `gpt-5-mini`និង `client.chat.completions.create()` សម្រាប់
  Llama `temperature` ក្នុងការបង្ហាញ និងម៉ូដែល Llama នៃមេរៀនទី 21។ ឧទាហរណ៍ហៅឧបករណ៍ JS ក្នុងមេរៀនទី 11 ឥឡូវប្រើ
  Responses API `function_call` / `function_call_output` ជា items។
- `AZURE_INFERENCE_ENDPOINT` ឥឡូវជា URL មូលដ្ឋាននៃធនធាន Foundry
  (`https://<resource-name>.services.ai.azure.com`ដោយគ្មាន `/models` ជាបច្ច័យ); ឧទាហរណ៍បន្ថែម `/openai/v1/`.
- បានដក `azure-ai-inference` ចេញពី `requirements.txt`, `pyproject.toml`និងបរិស្ថាន dev container
  ព្រមទាំងដក `@azure-rest/ai-inference` / `@azure/core-auth` ចេញពីឯកសារនៅ root និង
  `js-githubmodels` `package.json` ។ បានដំឡើងកំណែអប្បបរមា Python `openai` ដល់ `>=1.66.0` (Responses API).

## [2026-07-16] — ការផ្ទៀងផ្ទាត់ខ្លឹមសារ និងទ្រព្យសម្បត្តិរូបភាពមេរៀនទី 09

### បានផ្លាស់ប្ដូរ

- **មេរៀនទី 10 (កម្មវិធី AI ប្រើកូដតិច):** បានធ្វើបច្ចុប្បន្នភាពតំណ `docs.microsoft.com/powerapps/...` Dataverse ដែលបានបញ្ឈប់ចំនួនពីរ
  ទៅតំណបច្ចុប្បន្ន `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (បានផ្ទៀងផ្ទាត់ថាដំណើរការ).
- **មេរៀនទី 17 (ភ្នាក់ងារ AI):** បានធ្វើទំនើបកម្មឧទាហរណ៍ម៉ូដែលហួសសម័យ (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) និងឈ្មោះ deployment ជំនួសក្នុងឧទាហរណ៍ Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **នៅ root `README.md`:** បានបន្ថែម `?WT.mc_id=academic-105485-koreyst` tracking ID ដែលបាត់ទៅតំណ
  *Microsoft for Startups* ។
- **ទ្រព្យសម្បត្តិរូបភាពមេរៀនទី 09** បានបង្កើតឡើងវិញដោយប្រើម៉ូដែល `gpt-image` ៖ `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`និង
  `images/startup.png` (គូរូបភាពមុន/ក្រោយនៃឧទាហរណ៍កែសម្រួល ត្រូវបានបង្កើតតាមរយៈការហៅ
  `client.images.edit` ពិតប្រាកដដោយប្រើ mask ដែលបានបង្កើត).

### បានផ្ទៀងផ្ទាត់

- បានពិនិត្យ README សម្រាប់មេរៀនទី 01, 03, 05, 12, 14 និង 16 — ទាំងអស់សុទ្ធតែទាន់សម័យ (ការដាក់ឈ្មោះ Microsoft Foundry
  និងតំណត្រឹមត្រូវ); មិនចាំបាច់ផ្លាស់ប្ដូរទេ។
- បានផ្ទៀងផ្ទាត់ markdown ពេញលេញលើឯកសារ markdown ទាំង 41 ក្នុងឃ្លាំង (មិនរាប់បញ្ចូលការបកប្រែ) ដើម្បីរក
  ផ្លូវឯកសារដែលលែងប្រើ `/en-us/` locale របស់ Microsoft ឈ្មោះផលិតផល/ឈ្មោះម៉ូដែលហួសសម័យ tracking
  ID ដែលបាត់ និងតំណទាក់ទងដែលខូច/រូបភាព។ មានតែបញ្ហា tracking ID មួយរបស់ *Microsoft for Startups* ប៉ុណ្ណោះដែល
  ត្រូវកែ; សញ្ញាសម្គាល់ផ្សេងទៀតទាំងអស់ត្រូវបានបញ្ជាក់ថាជាការរកឃើញខុស (តំណបកប្រែដែលបង្កើតដោយស្វ័យប្រវត្តិ
  កន្លែងជំនួសដែលបានដាក់ជា comment និង URL រចនាសម្ព័ន្ធរបស់ `/en/` ភាគីទីបី).

## [2026-07-15] — មេរៀនទី 09 (កម្មវិធីរូបភាព) សរសេរឡើងវិញសម្រាប់ម៉ូដែល GPT Image

### បានផ្លាស់ប្ដូរ

- **បានសរសេរមេរៀនទី 09 ឡើងវិញ "ការបង្កើតកម្មវិធីបង្កើតរូបភាព"** ដោយផ្អែកលើក្រុមម៉ូដែលបច្ចុប្បន្ន **`gpt-image`**
  ជា (លំនាំដើម **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ក៏ចេញផ្សាយជាទូទៅដែរ)ដោយជំនួសខ្លឹមសារចាស់របស់
  DALL·E 2/3។ ការកែសំខាន់ៗ៖
  - `gpt-image` ម៉ូដែលបញ្ជូនរូបភាពត្រឡប់ជា **base64 (`b64_json`)**, មិនមែន URL ទេ។ បានធ្វើបច្ចុប្បន្នភាពឧទាហរណ៍ទាំងអស់ឱ្យប្រើ
    `base64.b64decode(...)` ជំនួសការទាញយក `url` ដោយប្រើ `requests`.
  - បានដំឡើងកំណែ image API ទៅ `2025-04-01-preview`.
  - បានជំនួសផ្នែក "temperature" ដែលប្រឌិតឡើង (ម៉ូដែលរូបភាពមិនទទួល `temperature`) និង
    ខ្លឹមសាររូបភាពសម្រាប់តែ DALL·E-2 អំពី **ការប្រែប្រួល** ដោយផ្នែក **កែសម្រួលរូបភាព** (mask/inpainting) ។
  - បានធ្វើបច្ចុប្បន្នភាព `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`ទាំង
    notebook កិច្ចការទាំងពីរ (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)និង notebook .NET `.dib` ។

### បានដកចេញ

- បានលុបឧទាហរណ៍ហួសសម័យ `python/aoai-app-variation.py` និង `python/oai-app-variation.py` ចេញ
  (`images.create_variation` ប្រើបានតែជាមួយ DALL·E-2 ហើយមិនត្រូវបានគាំទ្រដោយ `gpt-image`).
- បានលុបទ្រព្យសម្បត្តិរូបភាពកំព្រា 4 ដែលពាក់ព័ន្ធនឹងផ្នែកប្រៀបធៀប temperature ដែលបានដកចេញ
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- បានដក dependency `requests` ដែលមិនចាំបាច់ចេញពីឧទាហរណ៍ Python និង requirements របស់មេរៀន។

### បានផ្ទៀងផ្ទាត់

- បានដំណើរការ `aoai-app.py` ពីដើមដល់ចប់ជាមួយម៉ូដែល `gpt-image-1.5` ដែលបានដាក់ឱ្យប្រើ ហើយបានបញ្ជាក់ថាលំហូរ base64
  ឌិកូដ/រក្សាទុក បង្កើតបាន PNG។ បានបញ្ជាក់ថា notebook ជា JSON ត្រឹមត្រូវ។

## [2026-07-14] — ធ្វើបច្ចុប្បន្នភាពម៉ូដែលលំនាំដើម និងការណែនាំអំពីម៉ូដែលហេតុផល

### បានផ្លាស់ប្ដូរ

- **ម៉ូដែលជជែកលំនាំដើម `gpt-4o-mini` → `gpt-5-mini`** នៅទូទាំងឧទាហរណ៍ដែលអាចដំណើរការបាន
  ឯកសារ និងការកំណត់រចនាសម្ព័ន្ធនៃកម្មវិធីសិក្សា។ ការផ្លាស់ប្ដូរនេះផ្អែកលើស្ថានភាពវដ្តជីវិតម៉ូដែល៖ នៅលើ Microsoft Foundry
  `gpt-4o-mini` (បញ្ឈប់នៅថ្ងៃទី 2026-10-01) និងក្រុម `gpt-4.1` ទាំងមូល (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`បញ្ឈប់នៅថ្ងៃទី 2026-10-14) ស្ថិតក្នុងស្ថានភាព **កំពុងឈប់ប្រើ**, ខណៈដែល **ក្រុម GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) ចេញផ្សាយជាទូទៅ** (បញ្ឈប់នៅថ្ងៃទី 2027-02-06)។ បានធ្វើបច្ចុប្បន្នភាព៖
  - `.env.copy`, `00-course-setup/03-providers.md` (deployment ដែលបានណែនាំ និងពាក្យបញ្ជា `az cognitiveservices`
    សម្រាប់ដាក់ឱ្យប្រើ)ព្រមទាំង README សម្រាប់មេរៀនទី 04, 06, 07 និង 15។
  - ឧទាហរណ៍ Python ក្នុងមេរៀនទី 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) និងស្គ្រីបមេរៀនទី 08។
  - TypeScript / ឧទាហរណ៍ JavaScript ក្នុងមេរៀនទី 06, 07 និង 11 និង `.dib` notebook .NET សម្រាប់
    មេរៀនទី 06 និង 07។
  - notebook កិច្ចការក្នុងមេរៀនទី 04, 06, 07 និង 11 (ក្រឡាកូដ)ព្រមទាំងឧទាហរណ៍ `shared/python/api_utils.py`
    docstring។
- **ការណែនាំអំពីប៉ារ៉ាម៉ែត្រម៉ូដែលហេតុផល (ថ្មី).** `gpt-5-mini` ជា *ម៉ូដែលហេតុផល* ៖ វា **មិន**
  គាំទ្រ `temperature`/`top_p`ហើយប្រើ `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) ជំនួស `max_tokens`។ ដូច្នេះ៖
  - បានដក `temperature`/`top_p`/`max_tokens` ចេញពីឧទាហរណ៍ដែលឥឡូវប្រើលំនាំដើម `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`README RAG មេរៀនទី 15).
  - បានបន្ថែមចំណាំ **"ម៉ូដែលហេតុផលមិនប្រើ `temperature`"** ទៅមេរៀនទី 06 ដោយពន្យល់ថា
    ម៉ូដែលហេតុផលត្រូវបានដឹកនាំដោយ **វិស្វកម្ម prompt និងការគ្រប់គ្រងហេតុផល** ជំនួស
    ប៉ារ៉ាម៉ែត្រ sampling ខណៈដែល `temperature`/`top_p` នៅតែប្រើបានលើម៉ូដែលមិនមែនហេតុផល
    (GPT-4.x, Mistral, Llama, Phi, ម៉ូដែលបើកចំហ).
- **`gpt-5-mini` មិនត្រូវបានប្រើសម្រាប់មេរៀន fine-tuning (មេរៀនទី 18).** GPT-5 គាំទ្រតែ
  reinforcement fine-tuning (RFT); ការណែនាំ supervised fine-tuning ក្នុងមេរៀនទី 18 (SFT) នៅតែប្រើ
  `gpt-4.1-mini`ដែលគាំទ្រ SFT/DPO។
- **ការបង្ហាញ temperature ប្រើម៉ូដែល Llama.** ដើម្បីបន្តបង្រៀន `temperature` (ដែលម៉ូដែលហេតុផល
  មិនទទួល)ម៉ូដែល `Llama-3.3-70B-Instruct` ត្រូវបានប្រើតាមរយៈ endpoint របស់ Foundry Models។ បានបន្ថែមអថេរ
  `AZURE_INFERENCE_CHAT_MODEL` ថ្មីទៅ `.env.copy`; notebook មេរៀនទី 04/06 `githubmodels` និង
  ឧទាហរណ៍ `06` `js-githubmodels` អានវា (ដោយប្រើជំនួស `Llama-3.3-70B-Instruct`) និងរក្សាការបង្ហាញ
  `temperature`/`top_p`/`max_tokens` របស់វា។
- **JS / ឧទាហរណ៍ .NET ត្រូវបានធ្វើបច្ចុប្បន្នភាពសម្រាប់ GPT-5.** បានដក `temperature`/`top_p`/`max_tokens` ចេញពីឧទាហរណ៍ GPT-5
  ទាំងនេះ (`06` `recipe-app` TypeScript, `06` `.dib` .NET - ដែលក៏បង្កើន `MaxOutputTokenCount`
  ដើម្បីកុំឱ្យលទ្ធផលហេតុផលត្រូវកាត់ផ្ដាច់)។ ឧទាហរណ៍ `06` `js-githubmodels` ឥឡូវប្រើ Llama ដើម្បីរក្សាការបង្ហាញ
  temperature របស់វា។ `.dib` កត់សម្គាល់ថា `Azure.AI.Inference` រួមនឹងម៉ូដែល Llama ជាវិធី
  បង្ហាញ `Temperature` ក្នុង .NET។
- បានទុក `gpt-4o-mini` / `gpt-5-mini` នៅកន្លែងដែលវានៅតែត្រឹមត្រូវ៖ ឯកសារយោង `tiktoken` token-encoding
  បញ្ជីម៉ូដែលដែលមានក្នុងកាតាឡុក និងម៉ូដែលសំឡេងមេរៀនទី 02 (`gpt-4o-transcribe`).
- ឧទាហរណ៍មេរៀនទី 20 (Mistral) និង 21 (Meta) នៅតែប្រើ `temperature`/`max_tokens` ព្រោះវាផ្ដោតលើម៉ូដែល
  Mistral/Llama ដែលគាំទ្រប៉ារ៉ាម៉ែត្រទាំងនោះ។

## [2026-07-06] — ធ្វើទំនើបកម្មខ្លឹមសារ

ការធ្វើបច្ចុប្បន្នភាពទូលំទូលាយដើម្បីរក្សាកម្មវិធីសិក្សាឱ្យត្រឹមត្រូវសម្រាប់ឆ្នាំ 2026៖ API ទំនើប ឈ្មោះផលិតផល និង
ឈ្មោះម៉ូដែលបច្ចុប្បន្ន ការណែនាំអ្នកផ្តល់សេវាដែលបានធ្វើបច្ចុប្បន្នភាព និងឧបករណ៍ថ្មីសម្រាប់បទពិសោធន៍អ្នកអភិវឌ្ឍ។

### បានបន្ថែម

- **Microsoft Agent Framework** ជាផ្នែកក្នុងមេរៀន `17-ai-agents` ដែលគ្របដណ្ដប់លើភ្នាក់ងារជជែកតែមួយ
  ឧបករណ៍/ការហៅមុខងារ ការកំណត់ Azure OpenAI (Microsoft Foundry) និងការរៀបចំលំហូរការងារ
  ភ្នាក់ងារច្រើន (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** បានចងក្រងជាអ្នកផ្តល់សេវាក្រៅបណ្ដាញ / លើឧបករណ៍ (រួមជាមួយ Ollama) ក្នុង
  `00-course-setup/03-providers.md` និងមេរៀន `19-slm`.
- **លំហូរការងារសមាហរណកម្មបន្ត**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (អនុវត្តជាកាតព្វកិច្ចលើម៉ូឌុល `shared/`
    ដែលថែទាំ និងជាការណែនាំលើផ្នែកផ្សេងទៀតនៃកម្មវិធីសិក្សា)ការត្រួតពិនិត្យ ESLint ជាការណែនាំ និងកិច្ចការ pytest។
  - `.github/workflows/security.yml` — ការវិភាគ CodeQL (Python + JavaScript/TypeScript) និង
    ការពិនិត្យ dependency លើ pull request។
- **សំណុំតេស្ត** ក្រោម `tests/` — តេស្ត pytest ចំនួន 41 គ្របដណ្ដប់លើម៉ូឌុលឧបករណ៍ប្រើប្រាស់រួម។
- **ជំនាញផ្លាស់ប្ដូរពី Azure OpenAI → Responses API** ក្រោម
  `.github/skills/azure-openai-to-responses/` ប្រើសម្រាប់ណែនាំការផ្លាស់ប្ដូរ API។

### បានផ្លាស់ប្ដូរ

- **Chat Completions API → Responses API** នៅទូទាំងឧទាហរណ៍ជជែក Python និង TypeScript ទាំងអស់
  (`client.responses.create(...)` → `response.output_text`)រួមទាំងមេរៀនទី 04, 06, 07, 11,
  15 និង 18 ព្រមទាំង README របស់វា។
- **GitHub Models → Microsoft Foundry Models** នៅទូទាំងអត្ថបទ តំណភ្ជាប់ និងឧទាហរណ៍។ GitHub Models
  នឹងត្រូវបញ្ឈប់នៅចុងខែកក្កដា ឆ្នាំ 2026; ឥឡូវនេះឧទាហរណ៍ចង្អុលទៅកាតាឡុកម៉ូដែល Microsoft Foundry ហើយប្រើ
  នូវ `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` អថេរបរិស្ថាន។
- **`.env.copy`, `AGENTS.md`, និងឯកសាររបស់អ្នកផ្តល់សេវា** ត្រូវបានធ្វើបច្ចុប្បន្នភាពដើម្បីឆ្លុះបញ្ចាំងថា Azure OpenAI ឥឡូវនេះជាផ្នែកមួយ
  នៃ Microsoft Foundry ហើយកំណែ API លំនាំដើមត្រូវបានដំឡើងទៅ `2024-10-21`.
- **ឧទាហរណ៍ TypeScript** (មេរៀន 06, 07, 08, 11) ត្រូវបានផ្លាស់ប្តូរចេញពី `@azure/openai`
  SDK បែតាដែលលែងប្រើ ទៅកាន់កញ្ចប់ `openai` កញ្ចប់ (កម្មវិធីជជែកប្រើ Responses API; កម្មវិធីស្វែងរកប្រើ
  កម្មវិធី embeddings).
- **.សៀវភៅកត់ត្រា .NET** (`dotnet/*.dib`) បានធ្វើឱ្យមានស្តង់ដារលើ `Azure.AI.OpenAI` **2.1.0**: មេរៀន 06 និង 07
  ប្រើ `ChatClient` API, មេរៀន 08 ប្រើ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), ហើយ
  មេរៀន 09 ប្រើ `ImageClient` (`GenerateImage`) ជាមួយ `gpt-image-1`, ជំនួស
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` ចាស់ពី `1.0.0-beta.9`.
- **ការធ្វើទំនើបកម្មឈ្មោះផលិតផល**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (មេរៀន 14, 16, 17) និង “Bing” → **Microsoft Copilot** (មេរៀន 12), ដែលឈ្មោះទាំងនោះសំដៅលើ
  ផលិតផលបច្ចុប្បន្ន។
- **DevContainer** (`.devcontainer/`) ឥឡូវនេះរួមបញ្ចូល Pylance, Black, Ruff, ESLint, Prettier និង Copilot
  ផ្នែកបន្ថែម បើកការធ្វើទ្រង់ទ្រាយពេលរក្សាទុក ហើយដំឡើង `ruff`, `black`, `mypy`, និង `pytest` ដូច្នេះ ការត្រួតពិនិត្យ CI
  អាចធ្វើឡើងវិញក្នុងមូលដ្ឋានបាន។
- **ការបង្កើតរូបភាព** (មេរៀន 09) ណែនាំឱ្យប្រើ `gpt-image-1` សម្រាប់ Azure (កាតាឡុក Azure បានលុបចេញ
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** បានធ្វើបច្ចុប្បន្នភាពដើម្បីឆ្លុះបញ្ចាំងការងារដែលបានបញ្ចប់ (ការផ្លាស់ប្តូរ API, CI,
  DevContainer, ការធ្វើតេស្ត) និងព័ត៌មានបច្ចុប្បន្ន (ការបកប្រែត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិដោយ
  Azure Co-op Translator; Assistants API ត្រូវបានជំនួសដោយ Responses API).

### បានជួសជុល

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ឥឡូវនេះត្រឡប់ជា
  ខ្សែអក្សរទទេសម្រាប់ធាតុបញ្ចូលដែលមានតែចន្លោះទទេ ជំនួសឱ្យការបង្កកំហុស “ខ្លីពេក” (ស្របតាមករណី
  `None` នេះ). បានរកឃើញ និងគ្របដណ្តប់ដោយសំណុំតេស្តថ្មី។
- **ឧទាហរណ៍រូបភាពក្នុងមេរៀន 09** — បានកែបញ្ហាពិតប្រាកដ៖ `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  និងអថេរមួយដែលបានបាំង `openai` ម៉ូឌុល។
- **សៀវភៅកត់ត្រា RAG ក្នុងមេរៀន 15** — បានជួសជុលការកំណត់រចនាសម្ព័ន្ធ client ជំនួស `DataFrame.append`
  ដែលត្រូវបានដកចេញ `pd.concat`ដោយ
- ឈ្មោះម៉ូដែលដែលលែងប្រើ / និងត្រូវបានបញ្ឈប់ (`gpt-3.5-turbo`, `gpt-35-turbo`) បានជំនួសដោយ `gpt-4o-mini`
  ក្នុងឧទាហរណ៍ដែលកំពុងប្រើ; លទ្ធផល fine-tuning ចាស់ៗក្នុងមេរៀន 18 ត្រូវបានរក្សាទុក និងដាក់កំណត់សម្គាល់
  ជំនួសឱ្យការសរសេរឡើងវិញ។

### កំណត់ចំណាំ / ដែលលែងប្រើ

- **ឧទាហរណ៍ Microsoft Foundry Models** ដែលប្រើ `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` និង `js-githubmodels` ឧទាហរណ៍ និងមេរៀន 19, 20,
  និង 21 — នៅតែប្រើ Model Inference API ដែល **មិន** គាំទ្រ Responses API ទេ។ ទាំងនេះត្រូវបាន
  រក្សាឱ្យប្រើ SDK នោះដោយចេតនា។
- `AzureOpenAI()` ត្រូវបានរក្សាទុកដោយចេតនា នៅកន្លែងដែលនៅតែសមស្រប (ការបង្កើត embeddings និងរូបភាព),
  ព្រោះលំហូរការងារទាំងនេះមិនមែនជាផ្នែកនៃការផ្លាស់ប្តូរទៅ Responses API ទេ។
- `text-embedding-ada-002` ឯកសារយោងត្រូវបានរក្សាទុក នៅពេលសន្ទស្សន៍ embedding ដែលបានគណនាជាមុនពឹងផ្អែកលើវា។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->