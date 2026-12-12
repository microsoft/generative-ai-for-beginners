# AGENTS.md

## ទិដ្ឋភាពទូទៅអំពីគម្រោង

ឃ្លាំងនេះមានកម្មវិធីសិក្សា ២១ មេរៀនដ៏ទូលំទូលាយ ដែលបង្រៀនមូលដ្ឋានគ្រឹះ Generative AI និងការអភិវឌ្ឍកម្មវិធី។ វគ្គសិក្សានេះត្រូវបានរៀបចំឡើងសម្រាប់អ្នកចាប់ផ្ដើម ហើយគ្របដណ្ដប់លើគ្រប់យ៉ាង ចាប់ពីគោលគំនិតមូលដ្ឋាន រហូតដល់ការបង្កើតកម្មវិធីដែលត្រៀមប្រើប្រាស់ក្នុងបរិស្ថានផលិតកម្ម។

**បច្ចេកវិទ្យាសំខាន់ៗ:**
- Python 3.12+ (ណែនាំ Python 3.14.11) ជាមួយបណ្ណាល័យ៖ `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript ជាមួយ Node.js និងបណ្ណាល័យ៖ `openai` (Azure OpenAI និង Microsoft Foundry Models ទាំងពីរប្រើ `/openai/v1/` endpoint)
- បែតា `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ត្រូវបានបញ្ឈប់ការប្រើប្រាស់នៅថ្ងៃទី 2026-08-26; កុំប្រើវា - ត្រូវប្រើ `openai` SDK ជាមួយ Foundry `/openai/v1/` endpoint វិញ
- Azure OpenAI Service, OpenAI API និង Microsoft Foundry Models (GitHub Models ត្រូវបានបញ្ឈប់ការប្រើប្រាស់នៅចុងខែកក្កដា ឆ្នាំ 2026)
- Jupyter Notebooks សម្រាប់ការរៀនអន្តរកម្ម
- Dev Containers សម្រាប់បរិស្ថានអភិវឌ្ឍន៍ដែលមានភាពស្របគ្នា

**រចនាសម្ព័ន្ធឃ្លាំង:**
- ថតមេរៀនដែលមានលេខរៀងចំនួន ២១ (00-21) ដែលមាន README ឧទាហរណ៍កូដ និងលំហាត់
- ការអនុវត្តច្រើនបែប៖ ឧទាហរណ៍ Python, TypeScript និងពេលខ្លះ .NET
- ថតបកប្រែដែលមានកំណែជាង ៤០ ភាសា
- ការកំណត់រចនាសម្ព័ន្ធកណ្ដាលតាមរយៈ `.env` ឯកសារ (ប្រើ `.env.copy` ជាគំរូ)

## ពាក្យបញ្ជារៀបចំ

### ការរៀបចំឃ្លាំងដំបូង

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### ការរៀបចំបរិស្ថាន Python

ប្រើ Python 3.14.11 សម្រាប់បរិស្ថានថ្មី។ Python 3.12 គឺជាកំណែអប្បបរមាដែលគាំទ្រ។
បង្កើតបរិស្ថានដាច់ដោយឡែកសម្រាប់មេរៀនដែលមានឯកសារ requirements ផ្ទាល់ខ្លួន។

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

### Node.js/ការរៀបចំ TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### ការរៀបចំ Dev Container (ណែនាំ)

ឃ្លាំងនេះមាន `.devcontainer` ការកំណត់រចនាសម្ព័ន្ធសម្រាប់ GitHub Codespaces ឬ VS Code Dev Containers៖

1. បើកឃ្លាំងនេះក្នុង GitHub Codespaces ឬ VS Code ដែលមានផ្នែកបន្ថែម Dev Containers
2. Dev Container នឹងធ្វើសកម្មភាពទាំងនេះដោយស្វ័យប្រវត្តិ៖
   - ដំឡើងភាពអាស្រ័យ Python ពី `requirements.txt`
   - ដំណើរការស្គ្រីប post-create (`.devcontainer/post-create.sh`)
   - រៀបចំ Jupyter kernel

## លំហូរការងារអភិវឌ្ឍន៍

### អថេរបរិស្ថាន

មេរៀនទាំងអស់ដែលត្រូវការសិទ្ធិចូលប្រើ API ប្រើអថេរបរិស្ថានដែលបានកំណត់ក្នុង `.env`:

- `OPENAI_API_KEY` - សម្រាប់ OpenAI API
- `AZURE_OPENAI_API_KEY` - សម្រាប់ Azure OpenAI ក្នុង Microsoft Foundry (ឥឡូវនេះ Azure OpenAI Service ជាផ្នែកមួយនៃ Microsoft Foundry៖ https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint របស់ Azure OpenAI (endpoint របស់ធនធាន Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - ឈ្មោះ deployment របស់ម៉ូដែលបំពេញការជជែក (លំនាំដើមរបស់វគ្គសិក្សា៖ `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - ឈ្មោះ deployment របស់ម៉ូដែល Embeddings (លំនាំដើមរបស់វគ្គសិក្សា៖ `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - កំណែ API (លំនាំដើម៖ `2024-10-21`)
- `HUGGING_FACE_API_KEY` - សម្រាប់ម៉ូដែល Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL មូលដ្ឋានរបស់ធនធាន Microsoft Foundry (ឧទាហរណ៍ `https://<resource-name>.services.ai.azure.com`, គ្មាន `/models` បច្ច័យ) សម្រាប់កាតាឡុកម៉ូដែលពហុអ្នកផ្ដល់សេវា; គំរូបន្ថែម `/openai/v1/` ហើយប្រើ `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - សោ API របស់ Microsoft Foundry Models (ជំនួស `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - ម៉ូដែលដែលមិនប្រើការវែកញែក (ឧទាហរណ៍ `Llama-3.3-70B-Instruct`) ដែលប្រើដោយឧទាហរណ៍ `temperature` ដោយសារម៉ូដែលវែកញែកមិនគាំទ្រការគ្រប់គ្រងការយកគំរូ

### អនុសញ្ញាម៉ូដែល (សំខាន់)

- **ម៉ូដែលជជែកលំនាំដើមគឺជា `gpt-5-mini`** - ម៉ូដែលបច្ចុប្បន្នដែលមិនទាន់ត្រូវបានលែងប្រើ **វែកញែក** ។ គិតត្រឹមឆ្នាំ 2026 ម៉ូដែល "mini" ចាស់ៗដែលអាចកំណត់ temperature បាន (`gpt-4o-mini`, `gpt-4.1-mini`) កំពុងត្រូវបាន *លែងប្រើ*, ដូច្នេះ កម្មវិធីសិក្សាកំណត់ប្រើគ្រួសារ GPT-5 ជាស្តង់ដារ។
- **ម៉ូដែលវែកញែកបដិសេធ `temperature` និង `top_p`**, ហើយប្រើ `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) ជំនួសឱ្យ `max_tokens`។ កុំ **បន្ថែម** ទៅក្នុងឧទាហរណ៍ដែលហៅ `temperature`/`top_p`/`max_tokens` ។ `gpt-5-mini`.
- **ដើម្បីបង្ហាញ `temperature`**, ឧទាហរណ៍ប្រើម៉ូដែល **Llama** តាមរយៈ endpoint របស់ Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . គ្រប់គ្រងម៉ូដែលវែកញែកដោយប្រើការកែលម្អ prompt និងការគ្រប់គ្រងការវែកញែក ជំនួសឱ្យប៉ារ៉ាម៉ែត្រការយកគំរូ។ (`AZURE_INFERENCE_CHAT_MODEL`)។
- **ការកែសម្រួលបន្ថែម (មេរៀនទី 18)** រក្សា `gpt-4.1-mini`: GPT-5 គាំទ្រតែការកែសម្រួលបន្ថែមដោយការពង្រឹងប៉ុណ្ណោះ (RFT)មិនមែនការកែសម្រួលបន្ថែមដោយមានការត្រួតពិនិត្យទេ (SFT) ដែលបានបង្ហាញនៅទីនោះ។
- មេរៀនទី 20 (Mistral) និងទី 21 (Meta) នៅតែប្រើ `temperature`/`max_tokens` ពីព្រោះវាផ្ដោតលើម៉ូដែល Mistral/និង Llama ដែលគាំទ្រវា។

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

### ធ្វើការជាមួយប្រភេទមេរៀនផ្សេងៗ

- **"មេរៀន "Learn"**: ផ្ដោតលើឯកសារ README.md និងគោលគំនិត
- **"មេរៀន "Build"**: រួមបញ្ចូលឧទាហរណ៍កូដដែលដំណើរការបានក្នុង Python និង TypeScript
- មេរៀននីមួយៗមាន README.md ដែលផ្ទុកទ្រឹស្ដី ការណែនាំអំពីកូដ និងតំណទៅមាតិកាវីដេអូ

## គោលការណ៍ណែនាំអំពីរចនាប័ទ្មកូដ

### Python

- ប្រើ `python-dotenv` សម្រាប់គ្រប់គ្រងអថេរបរិស្ថាន
- នាំចូលបណ្ណាល័យ `openai` សម្រាប់អន្តរកម្មជាមួយ API
- ប្រើ `pylint` សម្រាប់ពិនិត្យរចនាប័ទ្មកូដ (ឧទាហរណ៍ខ្លះប្រើ `# pylint: disable=all` ដើម្បីឱ្យងាយស្រួល)
- អនុវត្តតាមអនុសញ្ញាដាក់ឈ្មោះ PEP 8
- រក្សាទុកព័ត៌មានសម្ងាត់ API ក្នុងឯកសារ `.env` មិនត្រូវដាក់ក្នុងកូដឡើយ

### TypeScript

- ប្រើ `dotenv` package សម្រាប់អថេរបរិស្ថាន
- ការកំណត់រចនាសម្ព័ន្ធ TypeScript ក្នុង `tsconfig.json` សម្រាប់កម្មវិធីនីមួយៗ
- ប្រើ package `openai` សម្រាប់ទាំង Azure OpenAI និង Microsoft Foundry Models (កំណត់ client ឱ្យប្រើ `/openai/v1/` endpoint). ហៅ `client.responses.create` សម្រាប់ម៉ូដែល OpenAI ដូចជា `gpt-5-mini`; ប្រើ `client.chat.completions.create` សម្រាប់ម៉ូដែលដែលមិនមែនជា OpenAI (ឧ. Llama, Mistral) និងសម្រាប់ការបង្ហាញ `temperature` ។
- ប្រើ `nodemon` សម្រាប់ការអភិវឌ្ឍជាមួយការផ្ទុកឡើងវិញដោយស្វ័យប្រវត្តិ
- បង្កើត build មុនពេលដំណើរការ៖ `npm run build` បន្ទាប់មក `npm start`

### អនុសញ្ញាទូទៅ

- ធ្វើឱ្យឧទាហរណ៍កូដសាមញ្ញ និងងាយស្រួលរៀន
- ដាក់មតិយោបល់ពន្យល់អំពីគោលគំនិតសំខាន់ៗ
- កូដរបស់មេរៀននីមួយៗគួរតែមានដោយខ្លួនឯង និងអាចដំណើរការបាន
- ប្រើការដាក់ឈ្មោះឱ្យស្របគ្នា៖ `aoai-` បុព្វបទសម្រាប់ Azure OpenAI, `oai-` សម្រាប់ OpenAI API, `githubmodels-` សម្រាប់ Microsoft Foundry Models (បុព្វបទចាស់ដែលបានរក្សាទុកពីសម័យ GitHub Models)

## គោលការណ៍ណែនាំអំពីឯកសារ

### រចនាប័ទ្ម Markdown

- ប្រើតំណ Markdown ដែលមានអត្ថបទពណ៌នាច្បាស់លាស់ ដោយដាក់អត្ថបទតំណក្នុងសញ្ញាក្រចកជ្រុង និង URL ក្នុងវង់ក្រចក
- តំណដែលទាក់ទងត្រូវចាប់ផ្ដើមដោយ `./` ឬ `../`
- តំណទាំងអស់ទៅកាន់ដែន Microsoft ត្រូវមាន tracking ID៖ `?WT.mc_id=academic-105485-koreyst`
- តំណទៅក្នុងថតដែលបានបង្កើត `translations/` មិនចាំបាច់មាន tracking ID ទេ; ប៉ុន្តែឯកសារគោលដៅត្រូវតែមាន
- កុំប្រើ locale ជាក់លាក់របស់ប្រទេសក្នុង URL (ជៀសវាង `/en-us/`)
- រូបភាពត្រូវរក្សាទុកក្នុងថត `./images` ដោយប្រើឈ្មោះពណ៌នាច្បាស់លាស់
- ប្រើអក្សរអង់គ្លេស លេខ និងសញ្ញាដកក្នុងឈ្មោះឯកសារ

### ការគាំទ្រការបកប្រែ

- ឃ្លាំងនេះគាំទ្រជាង ៤០ ភាសាតាមរយៈ GitHub Actions ស្វ័យប្រវត្តិ
- ការបកប្រែត្រូវបានរក្សាទុកក្នុង `translations/` ថត
- កុំដាក់ស្នើការបកប្រែដែលមិនពេញលេញ
- មិនទទួលយកការបកប្រែដោយម៉ាស៊ីនទេ
- រូបភាពដែលបានបកប្រែត្រូវបានរក្សាទុកក្នុងថត `translated_images/` ។

## ការធ្វើតេស្ត និងការផ្ទៀងផ្ទាត់

### ការត្រួតពិនិត្យមុនដាក់ស្នើ

ឃ្លាំងនេះប្រើ GitHub Actions សម្រាប់ការផ្ទៀងផ្ទាត់។ មុនដាក់ស្នើ PR៖

1. **ពិនិត្យតំណ Markdown**:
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
   - ផ្ទៀងផ្ទាត់ថាអថេរបរិស្ថានត្រូវបានកំណត់ត្រឹមត្រូវ
   - ពិនិត្យថាសោ API ដំណើរការជាមួយឧទាហរណ៍កូដ

3. **ឧទាហរណ៍កូដ**:
   - ធានាថាកូដទាំងអស់ដំណើរការដោយគ្មានកំហុស
   - សាកល្បងជាមួយ Azure OpenAI និង OpenAI API ទាំងពីរ តាមដែលអាចធ្វើបាន
   - ផ្ទៀងផ្ទាត់ថាឧទាហរណ៍ដំណើរការជាមួយ Microsoft Foundry Models ក្នុងករណីដែលគាំទ្រ

### ការធ្វើតេស្តស្វ័យប្រវត្តិ

ដំណើរការការធ្វើតេស្តឧបករណ៍ប្រើប្រាស់រួម និងការត្រួតពិនិត្យតេស្តត្រឡប់ក្រោយនៃគំរូវិទ្យាសាស្ត្រ ពីថតឫសរបស់ឃ្លាំង៖

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

ការត្រួតពិនិត្យផ្នែកវិទ្យាសាស្ត្រដំណើរការកូដ notebook ជាមួយបណ្ណាល័យគណិតវិទ្យាពិត និងចម្លើយសិប្បនិម្មិតពី
អ្នកផ្ដល់សេវា។ វាមិនផ្ទៀងផ្ទាត់ភាពអាចប្រើបានរបស់ម៉ូដែលផ្ទាល់ ព័ត៌មានសម្ងាត់ ឬ
ឥរិយាបថសេវាទេ។ ត្រូវបំបែកការត្រួតពិនិត្យអ្នកផ្ដល់សេវាផ្ទាល់ ហើយកុំដាក់បញ្ចូលសោសម្ងាត់របស់វាឡើយ។

## គោលការណ៍ណែនាំសម្រាប់ Pull Request

### មុនដាក់ស្នើ

1. សាកល្បងការផ្លាស់ប្ដូរកូដទាំងក្នុង Python និង TypeScript តាមដែលអាចធ្វើបាន
2. ដំណើរការការផ្ទៀងផ្ទាត់ Markdown (ដំណើរការដោយស្វ័យប្រវត្តិនៅពេលបង្កើត PR)
3. ធានាថា URL Microsoft ទាំងអស់មាន tracking ID
4. ពិនិត្យថាតំណដែលទាក់ទងមានសុពលភាព
5. ផ្ទៀងផ្ទាត់ថារូបភាពមានការយោងត្រឹមត្រូវ

### ទម្រង់ចំណងជើង PR

- ប្រើចំណងជើងដែលពណ៌នាច្បាស់៖ `[Lesson 06] Fix Python example typo` ឬ `Update README for lesson 08`
- យោងទៅលេខបញ្ហា នៅពេលសមស្រប៖ `Fixes #123`

### ការពិពណ៌នា PR

- ពន្យល់ពីអ្វីដែលបានផ្លាស់ប្ដូរ និងមូលហេតុ
- ភ្ជាប់ទៅបញ្ហាដែលពាក់ព័ន្ធ
- សម្រាប់ការផ្លាស់ប្ដូរកូដ សូមបញ្ជាក់ថាបានសាកល្បងឧទាហរណ៍ណាខ្លះ
- សម្រាប់ PR បកប្រែ សូមដាក់បញ្ចូលឯកសារទាំងអស់ ដើម្បីឱ្យការបកប្រែពេញលេញ

### តម្រូវការសម្រាប់ការរួមចំណែក

- ចុះហត្ថលេខាលើ Microsoft CLA (ធ្វើដោយស្វ័យប្រវត្តិនៅ PR ដំបូង)
- Fork ឃ្លាំងទៅគណនីរបស់អ្នក មុនពេលធ្វើការផ្លាស់ប្ដូរ
- PR មួយសម្រាប់ការផ្លាស់ប្ដូរឡូជីខលមួយ (កុំរួមបញ្ចូលការកែតម្រូវដែលមិនពាក់ព័ន្ធគ្នា)
- រក្សា PR ឱ្យផ្ដោតលើចំណុចតែមួយ និងតូច នៅពេលអាចធ្វើបាន

## លំហូរការងារទូទៅ

### បន្ថែមឧទាហរណ៍កូដថ្មី

1. ចូលទៅកាន់ថតមេរៀនដែលសមស្រប
2. បង្កើតឧទាហរណ៍ក្នុង `python/` ឬ `typescript/` ថតរង
3. អនុវត្តតាមអនុសញ្ញាដាក់ឈ្មោះ៖ `{provider}-{example-name}.{py|ts|js}`
4. សាកល្បងដោយប្រើព័ត៌មានសម្ងាត់ API ពិត
5. កត់ត្រាអថេរបរិស្ថានថ្មីណាមួយក្នុង README របស់មេរៀន

### ធ្វើបច្ចុប្បន្នភាពឯកសារ

1. កែសម្រួល README.md ក្នុងថតមេរៀន
2. អនុវត្តតាមគោលការណ៍ណែនាំ Markdown (tracking ID និងតំណដែលទាក់ទង)
3. ការធ្វើបច្ចុប្បន្នភាពការបកប្រែត្រូវបានគ្រប់គ្រងដោយ GitHub Actions (កុំកែសម្រួលដោយដៃ)
4. សាកល្បងថាតំណទាំងអស់មានសុពលភាព

### ធ្វើការជាមួយ Dev Containers

1. ឃ្លាំងនេះមាន `.devcontainer/devcontainer.json`
2. ស្គ្រីប post-create ដំឡើងភាពអាស្រ័យ Python ដោយស្វ័យប្រវត្តិ
3. ផ្នែកបន្ថែមសម្រាប់ Python និង Jupyter ត្រូវបានកំណត់រចនាសម្ព័ន្ធជាមុន
4. បរិស្ថានផ្អែកលើ `mcr.microsoft.com/devcontainers/universal:2.13`, ដោយបានជ្រើស Python 3.14.11 តាមរយៈមុខងារ Python

## ការដាក់ឱ្យប្រើប្រាស់ និងការបោះពុម្ពផ្សាយ

នេះជាឃ្លាំងសិក្សា - មិនមានដំណើរការដាក់ឱ្យប្រើប្រាស់ទេ។ កម្មវិធីសិក្សានេះត្រូវបានប្រើប្រាស់តាមរយៈ៖

1. **ឃ្លាំង GitHub**: ចូលប្រើកូដ និងឯកសារដោយផ្ទាល់
2. **GitHub Codespaces**: បរិស្ថានអភិវឌ្ឍន៍ភ្លាមៗ ជាមួយការរៀបចំដែលបានកំណត់ជាមុន
3. **Microsoft Learn**: មាតិកាអាចត្រូវបានចែកចាយទៅកាន់វេទិកាសិក្សាផ្លូវការ
4. **docsify**: គេហទំព័រឯកសារដែលបង្កើតពី Markdown (មើល `docsifytopdf.js` និង `package.json`)

### បង្កើតគេហទំព័រឯកសារ

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## ការដោះស្រាយបញ្ហា

### បញ្ហាទូទៅ

**កំហុសនាំចូល Python**:
- ធានាថាបានបើកដំណើរការបរិស្ថាននិម្មិត
- ដំណើរការ `pip install -r requirements.txt`
- ពិនិត្យថាកំណែ Python គឺ 3.12 ឬថ្មីជាងនេះ (ណែនាំ 3.14.11)

**កំហុសក្នុងការបង្កើត Build TypeScript**:
- ដំណើរការ `npm install` ក្នុងថតកម្មវិធីជាក់លាក់
- ពិនិត្យថាកំណែ Node.js មានភាពឆបគ្នា
- លុប `node_modules` ហើយដំឡើងឡើងវិញ បើចាំបាច់

**កំហុសក្នុងការផ្ទៀងផ្ទាត់ API**:
- ផ្ទៀងផ្ទាត់ថា `.env` ឯកសារមាន ហើយមានតម្លៃត្រឹមត្រូវ
- ពិនិត្យថាសោ API មានសុពលភាព និងមិនទាន់ផុតកំណត់
- ធានាថា URL endpoint ត្រឹមត្រូវសម្រាប់តំបន់របស់អ្នក

**បាត់អថេរបរិស្ថាន**:
- ចម្លង `.env.copy` ទៅ `.env`
- បំពេញតម្លៃដែលត្រូវការទាំងអស់សម្រាប់មេរៀនដែលអ្នកកំពុងធ្វើ
- ចាប់ផ្ដើមកម្មវិធីរបស់អ្នកឡើងវិញ បន្ទាប់ពីធ្វើបច្ចុប្បន្នភាព `.env`

## ធនធានបន្ថែម

- [មគ្គុទ្ទេសក៍រៀបចំវគ្គសិក្សា](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [គោលការណ៍ណែនាំអំពីការរួមចំណែក](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [ក្រមសីលធម៌](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [គោលការណ៍សុវត្ថិភាព](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [សំណុំគំរូកូដកម្រិតខ្ពស់](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## កំណត់ចំណាំជាក់លាក់របស់គម្រោង

- នេះគឺជា **ឃ្លាំងសម្រាប់ការអប់រំ** ដែលផ្ដោតលើការរៀន មិនមែនកូដសម្រាប់ផលិតកម្មទេ
- ឧទាហរណ៍ត្រូវបានធ្វើឱ្យសាមញ្ញ និងផ្ដោតដោយចេតនាលើការបង្រៀនគោលគំនិត
- គុណភាពកូដត្រូវបានធ្វើឱ្យមានតុល្យភាពជាមួយភាពច្បាស់លាស់សម្រាប់ការអប់រំ
- មេរៀននីមួយៗមានដោយខ្លួនឯង ហើយអាចរៀនបានដោយឯករាជ្យ
- ឃ្លាំងនេះគាំទ្រអ្នកផ្ដល់សេវា API ច្រើន៖ Azure OpenAI, OpenAI, Microsoft Foundry Models និងអ្នកផ្ដល់សេវាដែលដំណើរការក្រៅបណ្ដាញ ដូចជា Foundry Local និង Ollama
- មាតិកាមានច្រើនភាសា ជាមួយនឹងដំណើរការបកប្រែដោយស្វ័យប្រវត្តិ
- សហគមន៍សកម្មនៅលើ Discord សម្រាប់សំណួរ និងការគាំទ្រ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->