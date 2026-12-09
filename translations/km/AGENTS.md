# AGENTS.md

## ទិដ្ឋភាពទូទៅនៃគម្រោង

ឃ្លាំងនេះមានកម្មវិធីសិក្សាចំនួន ២១ មេរៀនដ៏ទូលំទូលាយ ដែលបង្រៀនអំពីមូលដ្ឋានគ្រឹះនៃ Generative AI និងការអភិវឌ្ឍកម្មវិធី។ វគ្គសិក្សានេះត្រូវបានរៀបចំឡើងសម្រាប់អ្នកចាប់ផ្ដើមដំបូង ហើយគ្របដណ្ដប់លើអ្វីៗចាប់ពីគោលគំនិតមូលដ្ឋាន រហូតដល់ការបង្កើតកម្មវិធីដែលរួចរាល់សម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្ម។

**បច្ចេកវិទ្យាសំខាន់ៗ:**
- Python 3.9+ ជាមួយបណ្ណាល័យ៖ `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript ជាមួយ Node.js និងបណ្ណាល័យ៖ `openai` (Azure OpenAI និង Microsoft Foundry Models ទាំងពីរតាមរយៈ `/openai/v1/` endpoint)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ត្រូវបានបញ្ឈប់ការប្រើប្រាស់នៅថ្ងៃទី 2026-08-26; កុំប្រើវា — សូមប្រើ `openai` SDK ជាមួយ Foundry `/openai/v1/` endpoint ជំនួសវិញ
- Azure OpenAI Service, OpenAI API និង Microsoft Foundry Models (GitHub Models ត្រូវបានបញ្ឈប់ការប្រើប្រាស់នៅចុងខែកក្កដា ឆ្នាំ 2026)
- Jupyter Notebooks សម្រាប់ការរៀនបែបអន្តរកម្ម
- Dev Containers សម្រាប់បរិស្ថានអភិវឌ្ឍន៍ដែលមានភាពស៊ីសង្វាក់គ្នា

**រចនាសម្ព័ន្ធឃ្លាំង:**
- ថតមេរៀនដែលមានលេខរៀងចំនួន ២១ (00-21) ដែលមានឯកសារ README, ឧទាហរណ៍កូដ និងកិច្ចការ
- ការអនុវត្តច្រើនប្រភេទ៖ ឧទាហរណ៍ Python, TypeScript និងពេលខ្លះ .NET
- ថត Translations ដែលមានកំណែជាង ៤០ ភាសា
- ការកំណត់រចនាសម្ព័ន្ធកណ្ដាលតាមរយៈឯកសារ `.env` ឯកសារ (ប្រើ `.env.copy` ជាគំរូ)

## ពាក្យបញ្ជាសម្រាប់ដំឡើង

### ការដំឡើងឃ្លាំងដំបូង

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### ការដំឡើងបរិស្ថាន Python

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### ការដំឡើង Node.js/និង TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### ការដំឡើង Dev Container (ណែនាំ)

ឃ្លាំងនេះមានការកំណត់រចនាសម្ព័ន្ធ `.devcontainer` សម្រាប់ GitHub Codespaces ឬ VS Code Dev Containers៖

1. បើកឃ្លាំងនៅក្នុង GitHub Codespaces ឬ VS Code ដែលមានផ្នែកបន្ថែម Dev Containers
2. Dev Container នឹងធ្វើសកម្មភាពទាំងនេះដោយស្វ័យប្រវត្តិ៖
   - ដំឡើងភាពអាស្រ័យរបស់ Python ពី `requirements.txt`
   - ដំណើរការស្គ្រីបក្រោយពេលបង្កើត (`.devcontainer/post-create.sh`)
   - ដំឡើងខឺណែល Jupyter

## លំហូរការងារអភិវឌ្ឍន៍

### អថេរបរិស្ថាន

មេរៀនទាំងអស់ដែលត្រូវការចូលប្រើ API ប្រើអថេរបរិស្ថានដែលបានកំណត់ក្នុង `.env`:

- `OPENAI_API_KEY` - សម្រាប់ OpenAI API
- `AZURE_OPENAI_API_KEY` - សម្រាប់ Azure OpenAI នៅក្នុង Microsoft Foundry (ឥឡូវនេះ Azure OpenAI Service ជាផ្នែកមួយនៃ Microsoft Foundry៖ https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint របស់ Azure OpenAI (endpoint ធនធាន Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - ឈ្មោះដាក់ឱ្យប្រើប្រាស់របស់ម៉ូដែលបំពេញការជជែក (លំនាំដើមរបស់វគ្គសិក្សា៖ `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - ឈ្មោះដាក់ឱ្យប្រើប្រាស់របស់ម៉ូដែល Embeddings (លំនាំដើមរបស់វគ្គសិក្សា៖ `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - កំណែ API (លំនាំដើម៖ `2024-10-21`)
- `HUGGING_FACE_API_KEY` - សម្រាប់ម៉ូដែល Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL មូលដ្ឋានរបស់ធនធាន Microsoft Foundry (ឧទាហរណ៍ `https://<resource-name>.services.ai.azure.com`, មិនមានបច្ច័យ `/models` ទេ) សម្រាប់កាតាឡុកម៉ូដែលច្រើនអ្នកផ្ដល់សេវា; គំរូបន្ថែម `/openai/v1/` ហើយប្រើ `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - សោ API របស់ Microsoft Foundry Models (ជំនួសឱ្យ `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - ម៉ូដែលដែលមិនប្រើការវែកញែក (ឧទាហរណ៍ `Llama-3.3-70B-Instruct`) ដែលប្រើដោយ `temperature` ឧទាហរណ៍ ព្រោះម៉ូដែលវែកញែកមិនគាំទ្រការគ្រប់គ្រងការយកគំរូទេ

### គោលការណ៍ប្រើប្រាស់ម៉ូដែល (សំខាន់)

- **ម៉ូដែលជជែកលំនាំដើមគឺ `gpt-5-mini`** - ម៉ូដែលបច្ចុប្បន្នដែលមិនទាន់ត្រូវបានលែងប្រើ **វែកញែក** ម៉ូដែល "mini" ចាស់ៗដែលគាំទ្រការកំណត់សីតុណ្ហភាព។ គិតត្រឹមឆ្នាំ 2026 (`gpt-4o-mini`, `gpt-4.1-mini`) កំពុង *ត្រូវបានលែងប្រើ*, ដូច្នេះ កម្មវិធីសិក្សាកំណត់ជាស្តង់ដារលើត្រកូល GPT-5។
- **ម៉ូដែលវែកញែកបដិសេធ `temperature` និង `top_p`**, ហើយប្រើ `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) ជំនួសវិញ។ កុំ `max_tokens`។ កុំ **បន្ថែម** ទៅក្នុងគំរូដែលហៅ `temperature`/`top_p`/`max_tokens` ។ ដើម្បីបង្ហាញ `gpt-5-mini`.
- **គំរូប្រើ `temperature`**, ម៉ូដែល **Llama** តាមរយៈ endpoint របស់ Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . គ្រប់គ្រងម៉ូដែលវែកញែកតាមរយៈការរៀបចំ prompt និងការគ្រប់គ្រងការវែកញែក ជំនួសឱ្យប៊ូតុងកំណត់ការយកគំរូ។ (`AZURE_INFERENCE_CHAT_MODEL`)ការកែសម្រួលបន្ថែម
- **មេរៀន (18)** រួមបញ្ចូល `gpt-4.1-mini`: GPT-5 គាំទ្រតែការកែសម្រួលបន្ថែមដោយការពង្រឹងប៉ុណ្ណោះ (RFT)មិនមែនការកែសម្រួលបន្ថែមដោយមានការត្រួតពិនិត្យ (SFT) ដែលបានបង្ហាញនៅទីនោះទេ។
- មេរៀន (Mistral) និង (Meta) ត្រូវបានរក្សាទុក `temperature`/`max_tokens` ព្រោះវាផ្ដោតលើម៉ូដែល Mistral/និង Llama ដែលគាំទ្រវា។

### ដំណើរការឧទាហរណ៍ Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### ដំណើរការឧទាហរណ៍ TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### ដំណើរការ Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### ការធ្វើការជាមួយប្រភេទមេរៀនផ្សេងៗ

- **"មេរៀន "Learn"**: ផ្ដោតលើឯកសារ README.md និងគោលគំនិត
- **"មេរៀន "Build"**: រួមបញ្ចូលឧទាហរណ៍កូដដែលអាចដំណើរការបានក្នុង Python និង TypeScript
- មេរៀននីមួយៗមាន README.md ដែលរួមមានទ្រឹស្ដី ការណែនាំអំពីកូដ និងតំណទៅកាន់វីដេអូ

## គោលការណ៍រចនាប័ទ្មកូដ

### Python

- ប្រើ `python-dotenv` សម្រាប់គ្រប់គ្រងអថេរបរិស្ថាន
- នាំចូល `openai` បណ្ណាល័យសម្រាប់អន្តរកម្មជាមួយ API
- ប្រើ `pylint` សម្រាប់ពិនិត្យកំហុសកូដ (ឧទាហរណ៍ខ្លះរួមមាន `# pylint: disable=all` ដើម្បីឱ្យសាមញ្ញ)
- អនុវត្តតាមអនុសញ្ញាដាក់ឈ្មោះ PEP 8
- រក្សាទុកព័ត៌មានសម្ងាត់ API ក្នុង `.env` ឯកសារ មិនត្រូវដាក់ក្នុងកូដឡើយ

### TypeScript

- ប្រើ `dotenv` កញ្ចប់សម្រាប់អថេរបរិស្ថាន
- ការកំណត់រចនាសម្ព័ន្ធ TypeScript ក្នុង `tsconfig.json` សម្រាប់កម្មវិធីនីមួយៗ
- ប្រើកញ្ចប់ `openai` សម្រាប់ទាំង Azure OpenAI និង Microsoft Foundry Models (កំណត់ឱ្យ client ភ្ជាប់ទៅកាន់ `/openai/v1/` endpoint). ហៅ `client.responses.create` សម្រាប់ម៉ូដែល OpenAI ដូចជា `gpt-5-mini`; ប្រើ `client.chat.completions.create` សម្រាប់ម៉ូដែលដែលមិនមែនជា OpenAI (ឧ. Llama, Mistral) និងសម្រាប់ `temperature` ឧទាហរណ៍សាកល្បង
- ប្រើ `nodemon` សម្រាប់ការអភិវឌ្ឍដែលផ្ទុកឡើងវិញដោយស្វ័យប្រវត្តិ
- បង្កើតមុនពេលដំណើរការ៖ `npm run build` បន្ទាប់មក `npm start`

### អនុសញ្ញាទូទៅ

- រក្សាឧទាហរណ៍កូដឱ្យសាមញ្ញ និងមានប្រយោជន៍សម្រាប់ការរៀន
- ដាក់មតិយោបល់ពន្យល់អំពីគោលគំនិតសំខាន់ៗ
- កូដក្នុងមេរៀននីមួយៗគួរតែមានគ្រប់គ្រាន់ដោយខ្លួនឯង និងអាចដំណើរការបាន
- ប្រើការដាក់ឈ្មោះឱ្យស៊ីសង្វាក់គ្នា៖ `aoai-` បុព្វបទសម្រាប់ Azure OpenAI, `oai-` សម្រាប់ OpenAI API, `githubmodels-` សម្រាប់ Microsoft Foundry Models (បុព្វបទចាស់ដែលបានរក្សាទុកពីសម័យ GitHub Models)

## គោលការណ៍ណែនាំអំពីឯកសារ

### រចនាប័ទ្ម Markdown

- URL ទាំងអស់ត្រូវតែស្ថិតក្នុងទម្រង់ `[text](../../url)` ដោយគ្មានដកឃ្លាបន្ថែម
- តំណភ្ជាប់ទាក់ទងត្រូវចាប់ផ្ដើមដោយ `./` ឬ `../`
- តំណភ្ជាប់ទាំងអស់ទៅកាន់ដែន Microsoft ត្រូវតែមាន tracking ID៖ `?WT.mc_id=academic-105485-koreyst`
- កុំប្រើ locale ជាក់លាក់តាមប្រទេសក្នុង URL (ជៀសវាង `/en-us/`)
- រូបភាពត្រូវរក្សាទុកក្នុងថត `./images` ដោយមានឈ្មោះពិពណ៌នាច្បាស់លាស់
- ប្រើតួអក្សរអង់គ្លេស លេខ និងសញ្ញាដកក្នុងឈ្មោះឯកសារ

### ការគាំទ្រការបកប្រែ

- ឃ្លាំងនេះគាំទ្រជាង ៤០ ភាសាតាមរយៈ GitHub Actions ស្វ័យប្រវត្តិ
- ការបកប្រែត្រូវបានរក្សាទុកក្នុងថត `translations/` directory
- កុំដាក់ស្នើការបកប្រែដែលមិនពេញលេញ
- មិនទទួលយកការបកប្រែដោយម៉ាស៊ីនទេ
- រូបភាពដែលបានបកប្រែត្រូវបានរក្សាទុកក្នុងថត `translated_images/` directory

## ការធ្វើតេស្ត និងការផ្ទៀងផ្ទាត់

### ការត្រួតពិនិត្យមុនពេលដាក់ស្នើ

ឃ្លាំងនេះប្រើ GitHub Actions សម្រាប់ការផ្ទៀងផ្ទាត់។ មុនដាក់ស្នើ PR៖

1. **ពិនិត្យតំណភ្ជាប់ Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **ការធ្វើតេស្តដោយដៃ**:
   - សាកល្បងឧទាហរណ៍ Python៖ បើកដំណើរការ venv ហើយដំណើរការស្គ្រីប
   - សាកល្បងឧទាហរណ៍ TypeScript៖ `npm install`, `npm run build`, `npm start`
   - ផ្ទៀងផ្ទាត់ថាអថេរបរិស្ថានត្រូវបានកំណត់រចនាសម្ព័ន្ធត្រឹមត្រូវ
   - ពិនិត្យថាសោ API ដំណើរការជាមួយឧទាហរណ៍កូដ

3. **ឧទាហរណ៍កូដ**:
   - ធានាថាកូដទាំងអស់ដំណើរការដោយគ្មានកំហុស
   - សាកល្បងជាមួយទាំង Azure OpenAI និង OpenAI API តាមដែលអាចអនុវត្តបាន
   - ផ្ទៀងផ្ទាត់ថាឧទាហរណ៍ដំណើរការជាមួយ Microsoft Foundry Models នៅកន្លែងដែលគាំទ្រ

### មិនមានការធ្វើតេស្តស្វ័យប្រវត្តិ

នេះជាឃ្លាំងអប់រំដែលផ្ដោតលើមេរៀនបង្រៀន និងឧទាហរណ៍។ មិនមានការធ្វើតេស្តឯកតា ឬការធ្វើតេស្តសមាហរណកម្មសម្រាប់ដំណើរការទេ។ ការផ្ទៀងផ្ទាត់ផ្អែកជាចម្បងលើ៖
- ការធ្វើតេស្តឧទាហរណ៍កូដដោយដៃ
- GitHub Actions សម្រាប់ការផ្ទៀងផ្ទាត់ Markdown
- ការពិនិត្យខ្លឹមសារអប់រំដោយសហគមន៍

## គោលការណ៍ណែនាំអំពី Pull Request

### មុនពេលដាក់ស្នើ

1. សាកល្បងការផ្លាស់ប្ដូរកូដទាំងក្នុង Python និង TypeScript តាមដែលអាចអនុវត្តបាន
2. ដំណើរការការផ្ទៀងផ្ទាត់ Markdown (ដំណើរការដោយស្វ័យប្រវត្តិនៅពេលដាក់ PR)
3. ធានាថាមាន tracking ID នៅលើ URL របស់ Microsoft ទាំងអស់
4. ពិនិត្យថាតំណភ្ជាប់ទាក់ទងត្រឹមត្រូវ
5. ផ្ទៀងផ្ទាត់ថារូបភាពត្រូវបានយោងយ៉ាងត្រឹមត្រូវ

### ទម្រង់ចំណងជើង PR

- ប្រើចំណងជើងដែលពិពណ៌នាច្បាស់៖ `[Lesson 06] Fix Python example typo` ឬ `Update README for lesson 08`
- យោងលេខ issue នៅពេលអាចអនុវត្តបាន៖ `Fixes #123`

### ការពិពណ៌នា PR

- ពន្យល់ពីអ្វីដែលបានផ្លាស់ប្ដូរ និងមូលហេតុ
- ភ្ជាប់ទៅកាន់ issue ដែលពាក់ព័ន្ធ
- សម្រាប់ការផ្លាស់ប្ដូរកូដ សូមបញ្ជាក់ឧទាហរណ៍ណាខ្លះដែលបានសាកល្បង
- សម្រាប់ PR បកប្រែ សូមរួមបញ្ចូលឯកសារទាំងអស់ដើម្បីឱ្យការបកប្រែពេញលេញ

### លក្ខខណ្ឌចូលរួមចំណែក

- ចុះហត្ថលេខាលើ Microsoft CLA (ធ្វើដោយស្វ័យប្រវត្តិនៅ PR ដំបូង)
- Fork ឃ្លាំងទៅកាន់គណនីរបស់អ្នក មុនពេលធ្វើការផ្លាស់ប្ដូរ
- PR មួយសម្រាប់ការផ្លាស់ប្ដូរឡូជីខលមួយ (កុំបញ្ចូលការកែតម្រូវដែលមិនពាក់ព័ន្ធគ្នា)
- បើអាច សូមផ្ដោតលើ PR ឱ្យតូច និងមានគោលដៅច្បាស់លាស់

## លំហូរការងារទូទៅ

### ការបន្ថែមឧទាហរណ៍កូដថ្មី

1. ចូលទៅកាន់ថតមេរៀនដែលសមស្រប
2. បង្កើតឧទាហរណ៍ក្នុងថតរង `python/` ឬ `typescript/` ថតរង
3. អនុវត្តតាមអនុសញ្ញាដាក់ឈ្មោះ៖ `{provider}-{example-name}.{py|ts|js}`
4. សាកល្បងជាមួយព័ត៌មានសម្ងាត់ API ពិត
5. កត់ត្រាអថេរបរិស្ថានថ្មីណាមួយក្នុង README របស់មេរៀន

### ការធ្វើបច្ចុប្បន្នភាពឯកសារ

1. កែសម្រួល README.md នៅក្នុងថតមេរៀន
2. អនុវត្តតាមគោលការណ៍ Markdown (tracking ID និងតំណភ្ជាប់ទាក់ទង)
3. ការធ្វើបច្ចុប្បន្នភាពការបកប្រែត្រូវបានគ្រប់គ្រងដោយ GitHub Actions (កុំកែសម្រួលដោយដៃ)
4. សាកល្បងថាតំណភ្ជាប់ទាំងអស់ត្រឹមត្រូវ

### ការធ្វើការជាមួយ Dev Containers

1. ឃ្លាំងនេះមាន `.devcontainer/devcontainer.json`
2. ស្គ្រីបក្រោយពេលបង្កើត ដំឡើងភាពអាស្រ័យរបស់ Python ដោយស្វ័យប្រវត្តិ
3. បានកំណត់រចនាសម្ព័ន្ធផ្នែកបន្ថែមសម្រាប់ Python និង Jupyter ជាមុន
4. បរិស្ថានផ្អែកលើ `mcr.microsoft.com/devcontainers/universal:2.11.2`

## ការដាក់ឱ្យប្រើប្រាស់ និងការបោះពុម្ពផ្សាយ

នេះជាឃ្លាំងសម្រាប់ការរៀន — មិនមានដំណើរការដាក់ឱ្យប្រើប្រាស់ទេ។ កម្មវិធីសិក្សានេះត្រូវបានប្រើប្រាស់តាមរយៈ៖

1. **ឃ្លាំង GitHub**: ចូលប្រើកូដ និងឯកសារដោយផ្ទាល់
2. **GitHub Codespaces**: បរិស្ថានអភិវឌ្ឍន៍ភ្លាមៗ ជាមួយការដំឡើងដែលបានកំណត់រចនាសម្ព័ន្ធជាមុន
3. **Microsoft Learn**: ខ្លឹមសារអាចត្រូវបានចែកចាយទៅកាន់វេទិកាសិក្សាផ្លូវការ
4. **docsify**: គេហទំព័រឯកសារដែលបង្កើតពី Markdown (មើល `docsifytopdf.js` និង `package.json`)

### ការបង្កើតគេហទំព័រឯកសារ

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ការដោះស្រាយបញ្ហា

### បញ្ហាទូទៅ

**កំហុសនាំចូល Python**:
- ត្រូវប្រាកដថាបានបើកដំណើរការបរិស្ថាននិម្មិត
- ដំណើរការ `pip install -r requirements.txt`
- ពិនិត្យថាកំណែ Python គឺ 3.9 ឬថ្មីជាងនេះ

**កំហុសបង្កើត TypeScript**:
- ដំណើរការ `npm install` នៅក្នុងថតកម្មវិធីជាក់លាក់
- ពិនិត្យថាកំណែ Node.js ត្រូវគ្នា
- សម្អាត `node_modules` ហើយដំឡើងឡើងវិញ ប្រសិនបើចាំបាច់

**កំហុសផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវ API**:
- ផ្ទៀងផ្ទាត់ថា `.env` ឯកសារមាន ហើយតម្លៃត្រឹមត្រូវ
- ពិនិត្យថាសោ API មានសុពលភាព និងមិនទាន់ផុតកំណត់
- ធានាថា URL endpoint ត្រឹមត្រូវសម្រាប់តំបន់របស់អ្នក

**អថេរបរិស្ថានបាត់**:
- ចម្លង `.env.copy` ទៅកាន់ `.env`
- បំពេញតម្លៃដែលត្រូវការទាំងអស់សម្រាប់មេរៀនដែលអ្នកកំពុងធ្វើការ
- ចាប់ផ្ដើមកម្មវិធីរបស់អ្នកឡើងវិញ បន្ទាប់ពីធ្វើបច្ចុប្បន្នភាព `.env`

## ធនធានបន្ថែម

- [មគ្គុទ្ទេសក៍ដំឡើងវគ្គសិក្សា](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [គោលការណ៍ណែនាំអំពីការចូលរួមចំណែក](./CONTRIBUTING.md)
- [ក្រមសីលធម៌](./CODE_OF_CONDUCT.md)
- [គោលការណ៍សុវត្ថិភាព](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [បណ្ដុំឧទាហរណ៍កូដកម្រិតខ្ពស់](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## កំណត់ចំណាំជាក់លាក់របស់គម្រោង

- នេះជា **ឃ្លាំងអប់រំ** ដែលផ្ដោតលើការរៀន មិនមែនកូដសម្រាប់ផលិតកម្មទេ
- ឧទាហរណ៍ត្រូវបានធ្វើឱ្យសាមញ្ញដោយចេតនា និងផ្ដោតលើការបង្រៀនគោលគំនិត
- គុណភាពកូដត្រូវបានថ្លឹងថ្លែងជាមួយភាពច្បាស់លាស់សម្រាប់ការរៀន
- មេរៀននីមួយៗមានគ្រប់គ្រាន់ដោយខ្លួនឯង ហើយអាចរៀនបានដោយឯករាជ្យ
- ឃ្លាំងនេះគាំទ្រអ្នកផ្ដល់សេវា API ច្រើន៖ Azure OpenAI, OpenAI, Microsoft Foundry Models និងអ្នកផ្ដល់សេវាក្រៅបណ្ដាញដូចជា Foundry Local និង Ollama
- ខ្លឹមសារមានច្រើនភាសា ជាមួយលំហូរការងារបកប្រែស្វ័យប្រវត្តិ
- សហគមន៍សកម្មនៅលើ Discord សម្រាប់សំណួរ និងការគាំទ្រ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->