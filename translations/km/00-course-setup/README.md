# ចាប់ផ្តើមជាមួយវគ្គសិក្សានេះ

យើងពិតជារំភើបដែលអ្នកចាប់ផ្តើមវគ្គសិក្សានេះ ហើយចង់ឃើញថាតើអ្នកទទួលបានការបំផុសគំនិតអ្វីខ្លះ ដើម្បីបង្កើតដោយប្រើ Generative AI!

ដើម្បីធានាថាអ្នកទទួលបានជោគជ័យ ទំព័រនេះរៀបរាប់អំពីជំហានរៀបចំ តម្រូវការបច្ចេកទេស និងកន្លែងដែលអ្នកអាចស្វែងរកជំនួយប្រសិនបើត្រូវការ។

## ជំហានរៀបចំ

ដើម្បីចាប់ផ្តើមរៀនវគ្គសិក្សានេះ អ្នកត្រូវបំពេញជំហានខាងក្រោម។

### 1. បង្កើត Fork នៃ Repo នេះ

[បង្កើត Fork នៃ repo ទាំងមូលនេះ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ទៅគណនី GitHub ផ្ទាល់ខ្លួនរបស់អ្នក ដើម្បីអាចកែប្រែកូដណាមួយ និងបំពេញលំហាត់ប្រកួតប្រជែង។ អ្នកក៏អាច [ដាក់ផ្កាយ (🌟) លើ repo នេះ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ដើម្បីងាយស្រួលស្វែងរកវា និង repo ដែលពាក់ព័ន្ធ។

### 2. បង្កើត codespace

ដើម្បីជៀសវាងបញ្ហាភាពអាស្រ័យនៅពេលដំណើរការកូដ យើងសូមណែនាំឱ្យដំណើរការវគ្គសិក្សានេះក្នុង [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst)។

នៅក្នុង fork របស់អ្នក៖ **Code -> Codespaces -> New on main**

![ប្រអប់បង្ហាញប៊ូតុងសម្រាប់បង្កើត codespace](../../../translated_images/km/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 បន្ថែម secret សម្រាប់ឧទាហរណ៍ OpenAI

1. ⚙️ រូបតំណាងស្ពឺ -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret។
2. ដាក់ឈ្មោះ OPENAI_API_KEY បិទភ្ជាប់ key របស់អ្នក រួចចុច Save។

សម្រាប់ [មេរៀនទី 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) សូមរំលងជំហាន API key នេះ។ ឧទាហរណ៍ Python និង .NET របស់វាប្រើការចូលដោយ Microsoft Entra ID ជាមួយគម្រោង Foundry។ អនុវត្តតាមការរៀបចំបរិស្ថាន និងភាពអាស្រ័យផ្ទាល់របស់មេរៀន រួមទាំង Python 3.11+ ឬ .NET 8 SDK ឬថ្មីជាងនេះ។

### 3.  តើមានអ្វីបន្ទាប់?

| ខ្ញុំចង់…          | ចូលទៅ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ចាប់ផ្តើមមេរៀនទី 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ធ្វើការក្រៅបណ្តាញ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| រៀបចំអ្នកផ្តល់សេវា LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ជួបអ្នកសិក្សាផ្សេងទៀត | [ចូលរួម Discord របស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ដោះស្រាយបញ្ហា


| រោគសញ្ញា                                   | ដំណោះស្រាយ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ការបង្កើត Container ជាប់គាំង > 10 នាទី            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal មិនបានភ្ជាប់; ចុច **+** ➜ *bash*                    |
| `401 Unauthorized` ពី OpenAI            | `OPENAI_API_KEY` ខុស / ផុតកំណត់                                |
| VS Code បង្ហាញ “Dev container mounting…”   | ផ្ទុកផ្ទាំងកម្មវិធីរុករកឡើងវិញ—ពេលខ្លះ Codespaces បាត់បង់ការតភ្ជាប់   |
| បាត់ kernel របស់ Notebook                   | ម៉ឺនុយ Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   ប្រព័ន្ធផ្អែកលើ Unix៖

   ```bash
   touch .env
   ```

   Windows៖

   ```cmd
   echo . > .env
   ```

3. **កែសម្រួលឯកសារ `.env`**៖ បើកឯកសារ `.env` ក្នុងកម្មវិធីកែសម្រួលអត្ថបទ (ឧ. VS Code, Notepad++ ឬកម្មវិធីកែសម្រួលផ្សេងទៀត)។ បន្ថែមបន្ទាត់ខាងក្រោមទៅឯកសារ ដោយជំនួសកន្លែងដាក់តម្លៃជាមួយ endpoint និង key របស់ Microsoft Foundry Models ពិតប្រាកដរបស់អ្នក (សូមមើល [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ដើម្បីដឹងពីរបៀបទទួលបានវា)៖

   > **ចំណាំ៖** ប្រើ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែលដែលបង្ហោះ។ [មេរៀនទី 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ប្រើ Microsoft Entra ID ជំនួសឱ្យ model API keys; សូមអនុវត្តតាមការរៀបចំក្នុងមេរៀននោះ។

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **រក្សាទុកឯកសារ**៖ រក្សាទុកការផ្លាស់ប្តូរ ហើយបិទកម្មវិធីកែសម្រួលអត្ថបទ។

5. **ដំឡើង `python-dotenv`**៖ ប្រសិនបើអ្នកមិនទាន់បានដំឡើងទេ អ្នកត្រូវដំឡើងកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env` ទៅក្នុងកម្មវិធី Python របស់អ្នក។ អ្នកអាចដំឡើងវាដោយប្រើ `pip`៖

   ```bash
   pip install python-dotenv
   ```

6. **ផ្ទុកអថេរបរិស្ថានក្នុងស្គ្រីប Python របស់អ្នក**៖ ក្នុងស្គ្រីប Python របស់អ្នក ប្រើកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env`៖

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

រួចរាល់ហើយ! អ្នកបានបង្កើតឯកសារ `.env` ដោយជោគជ័យ បន្ថែមព័ត៌មានសម្ងាត់ Microsoft Foundry Models របស់អ្នក ហើយផ្ទុកវាទៅក្នុងកម្មវិធី Python របស់អ្នក។

## របៀបដំណើរការនៅលើកុំព្យូទ័ររបស់អ្នក

ដើម្បីដំណើរការឧទាហរណ៍ Python នៅក្នុងម៉ាស៊ីនផ្ទាល់ សូម [ដំឡើង Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ហើយពិនិត្យមើលតម្រូវការសម្រាប់មេរៀនរបស់អ្នក។ មេរៀនទី 17 ត្រូវការ Python 3.11+ និងភាពអាស្រ័យផ្ទាល់របស់វា; ជម្រើស .NET របស់វាត្រូវការ .NET 8 SDK ឬថ្មីជាងនេះ។

បន្ទាប់មក ដើម្បីប្រើ repository នេះ អ្នកត្រូវ clone វា៖

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

នៅពេលអ្នកបានទាញយកអ្វីៗទាំងអស់រួចរាល់ហើយ អ្នកអាចចាប់ផ្តើមបាន!

## ជំហានស្រេចចិត្ត

### ការដំឡើង Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) គឺជាកម្មវិធីដំឡើងទម្ងន់ស្រាលសម្រាប់ដំឡើង [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python និងកញ្ចប់មួយចំនួន។
Conda គឺជាកម្មវិធីគ្រប់គ្រងកញ្ចប់ ដែលធ្វើឱ្យងាយស្រួលក្នុងការរៀបចំ និងប្តូររវាង [**បរិស្ថាននិម្មិត**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) និងកញ្ចប់ Python ផ្សេងៗគ្នា។ វាក៏មានប្រយោជន៍សម្រាប់ដំឡើងកញ្ចប់ដែលមិនមានតាមរយៈ `pip` ផងដែរ។

អ្នកអាចអនុវត្តតាម [មគ្គុទ្ទេសក៍ដំឡើង MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ដើម្បីរៀបចំវា។

នៅពេលដំឡើង Miniconda រួចហើយ អ្នកត្រូវ clone [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ប្រសិនបើអ្នកមិនទាន់បានធ្វើរួច)

បន្ទាប់មក អ្នកត្រូវបង្កើតបរិស្ថាននិម្មិត។ ដើម្បីធ្វើដូចនេះជាមួយ Conda សូមបង្កើតឯកសារបរិស្ថានថ្មី (_environment.yml_)។ ប្រសិនបើអ្នកធ្វើតាមដោយប្រើ Codespaces សូមបង្កើតវាក្នុងថត `.devcontainer` ដូច្នេះវានឹងជា `.devcontainer/environment.yml`។

សូមបំពេញឯកសារបរិស្ថានរបស់អ្នកជាមួយកូដខាងក្រោម៖

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

ប្រសិនបើអ្នកជួបប្រទះកំហុសនៅពេលប្រើ conda អ្នកអាចដំឡើង Microsoft AI Libraries ដោយដៃ ដោយប្រើពាក្យបញ្ជាខាងក្រោមក្នុង terminal។

```
conda install -c microsoft azure-ai-ml
```

ឯកសារបរិស្ថានកំណត់ភាពអាស្រ័យដែលយើងត្រូវការ។ `<environment-name>` គឺជាឈ្មោះដែលអ្នកចង់ប្រើសម្រាប់បរិស្ថាន Conda របស់អ្នក ហើយ `<python-version>` គឺជាកំណែ Python ដែលអ្នកចង់ប្រើ។ សម្រាប់មេរៀនទី 17 សូមជ្រើសរើស `3.11` ឬថ្មីជាងនេះ ហើយដំឡើងតម្រូវការផ្ទាល់របស់មេរៀន ជាជាងពឹងផ្អែកតែលើបរិស្ថានទូទៅនេះ។

នៅពេលរៀបចំរួចហើយ អ្នកអាចបង្កើតបរិស្ថាន Conda ដោយដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុងបន្ទាត់ពាក្យបញ្ជា/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

សូមយោងទៅ [មគ្គុទ្ទេសក៍បរិស្ថាន Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកជួបប្រទះបញ្ហាណាមួយ។

### ការប្រើ Visual Studio Code ជាមួយផ្នែកបន្ថែមគាំទ្រ Python

យើងសូមណែនាំឱ្យប្រើកម្មវិធីកែសម្រួល [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ដោយដំឡើង [ផ្នែកបន្ថែមគាំទ្រ Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) សម្រាប់វគ្គសិក្សានេះ។ ទោះជាយ៉ាងណា នេះគ្រាន់តែជាការណែនាំប៉ុណ្ណោះ មិនមែនជាតម្រូវការចាំបាច់ទេ

> **ចំណាំ**៖ នៅពេលបើក repository វគ្គសិក្សានេះក្នុង VS Code អ្នកមានជម្រើសរៀបចំគម្រោងក្នុង container។ នេះអាចទៅរួចដោយសារថត [`.devcontainer` ពិសេស](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ដែលមាននៅក្នុង repository វគ្គសិក្សា។ នឹងមានព័ត៌មានបន្ថែមអំពីរឿងនេះនៅពេលក្រោយ។

> **ចំណាំ**៖ នៅពេលអ្នក clone និងបើកថតក្នុង VS Code វានឹងណែនាំឱ្យអ្នកដំឡើងផ្នែកបន្ថែមគាំទ្រ Python ដោយស្វ័យប្រវត្តិ។

> **ចំណាំ**៖ ប្រសិនបើ VS Code ណែនាំឱ្យអ្នកបើក repository ឡើងវិញក្នុង container សូមបដិសេធសំណើនេះ ដើម្បីប្រើកំណែ Python ដែលបានដំឡើងក្នុងម៉ាស៊ីនផ្ទាល់។

### ការប្រើ Jupyter ក្នុងកម្មវិធីរុករក

អ្នកក៏អាចធ្វើការលើគម្រោងដោយប្រើ [បរិស្ថាន Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) នៅក្នុងកម្មវិធីរុករករបស់អ្នកផ្ទាល់បានដែរ។ ទាំង Jupyter បែបបុរាណ និង [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ផ្ដល់នូវបរិស្ថានអភិវឌ្ឍន៍ដែលងាយស្រួលប្រើ ជាមួយមុខងារដូចជាការបំពេញដោយស្វ័យប្រវត្តិ ការបន្លិចកូដ ជាដើម។

ដើម្បីចាប់ផ្តើម Jupyter ក្នុងម៉ាស៊ីនផ្ទាល់ សូមចូលទៅកាន់ terminal/បន្ទាត់ពាក្យបញ្ជា រុករកទៅកាន់ថតវគ្គសិក្សា ហើយដំណើរការ៖

```bash
jupyter notebook
```

ឬ

```bash
jupyterhub
```

វានឹងចាប់ផ្តើម Jupyter instance ហើយ URL សម្រាប់ចូលប្រើវានឹងបង្ហាញក្នុងបង្អួចបន្ទាត់ពាក្យបញ្ជា។

នៅពេលអ្នកចូលទៅកាន់ URL អ្នកគួរតែឃើញគ្រោងមេរៀនរបស់វគ្គសិក្សា ហើយអាចរុករកទៅឯកសារ `*.ipynb` ណាមួយបាន។ ឧទាហរណ៍ `08-building-search-applications/python/oai-solution.ipynb`។

### ដំណើរការក្នុង container

ជម្រើសមួយផ្សេងទៀតក្រៅពីការរៀបចំអ្វីៗគ្រប់យ៉ាងនៅលើកុំព្យូទ័រ ឬ Codespace របស់អ្នក គឺប្រើ [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)។ ថត `.devcontainer` ពិសេសក្នុង repository វគ្គសិក្សាអនុញ្ញាតឱ្យ VS Code រៀបចំគម្រោងក្នុង container។ ក្រៅពី Codespaces វានឹងតម្រូវឱ្យដំឡើង Docker ហើយនិយាយត្រង់ទៅ វាទាមទារការងារខ្លះ ដូច្នេះយើងណែនាំឱ្យប្រើវិធីនេះតែអ្នកដែលមានបទពិសោធន៍ធ្វើការជាមួយ container ប៉ុណ្ណោះ។

វិធីល្អបំផុតមួយក្នុងការរក្សា API keys របស់អ្នកឱ្យមានសុវត្ថិភាពនៅពេលប្រើ GitHub Codespaces គឺប្រើ Codespace Secrets។ សូមអនុវត្តតាមមគ្គុទ្ទេសក៍ [ការគ្រប់គ្រង secrets របស់ Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ដើម្បីស្វែងយល់បន្ថែម។


## មេរៀន និងតម្រូវការបច្ចេកទេស

វគ្គសិក្សានេះមានមេរៀន "សិក្សា" ដែលពន្យល់ពីគោលគំនិត Generative AI និងមេរៀន "បង្កើត" ដែលមានឧទាហរណ៍កូដអនុវត្តជាក់ស្តែងទាំង **Python** និង **TypeScript** នៅកន្លែងដែលអាចធ្វើទៅបាន។

សម្រាប់មេរៀនសរសេរកូដ យើងប្រើ Azure OpenAI ក្នុង Microsoft Foundry។ អ្នកត្រូវការការជាវ Azure និង API key។ អ្នកអាចចូលប្រើបានដោយសេរី—មិនចាំបាច់ដាក់ពាក្យស្នើសុំទេ—ដូច្នេះអ្នកអាច [បង្កើតធនធាន Microsoft Foundry និងដាក់ពង្រាយម៉ូដែល](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ដើម្បីទទួលបាន endpoint និង key របស់អ្នក។

មេរៀនសរសេរកូដនីមួយៗក៏មានឯកសារ `README.md` ដែលអ្នកអាចមើលកូដ និងលទ្ធផលដោយមិនចាំបាច់ដំណើរការអ្វីទាំងអស់។

## ការប្រើ Azure OpenAI Service ជាលើកដំបូង

ប្រសិនបើនេះជាលើកដំបូងដែលអ្នកធ្វើការជាមួយ Azure OpenAI service សូមអនុវត្តតាមមគ្គុទ្ទេសក៍នេះអំពីរបៀប [បង្កើត និងដាក់ពង្រាយធនធាន Azure OpenAI Service។](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## ការប្រើ OpenAI API ជាលើកដំបូង

ប្រសិនបើនេះជាលើកដំបូងដែលអ្នកធ្វើការជាមួយ OpenAI API សូមអនុវត្តតាមមគ្គុទ្ទេសក៍អំពីរបៀប [បង្កើត និងប្រើ Interface។](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ជួបអ្នកសិក្សាផ្សេងទៀត

យើងបានបង្កើត channels ក្នុង [ម៉ាស៊ីនមេ AI Community Discord ផ្លូវការ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) របស់យើង ដើម្បីជួបអ្នកសិក្សាផ្សេងទៀត។ នេះជាវិធីដ៏ល្អក្នុងការបង្កើតបណ្តាញទំនាក់ទំនងជាមួយសហគ្រិន អ្នកបង្កើត សិស្សនិស្សិត និងអ្នកដែលចង់បង្កើនជំនាញក្នុង Generative AI។

[![ចូលរួមឆានែល discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ក្រុមគម្រោងក៏នឹងនៅលើម៉ាស៊ីនមេ Discord នេះ ដើម្បីជួយអ្នកសិក្សាផងដែរ។

## ចូលរួមចំណែក

វគ្គសិក្សានេះជាគម្រោងប្រភពបើកចំហ។ ប្រសិនបើអ្នកឃើញចំណុចដែលអាចកែលម្អ ឬបញ្ហា សូមបង្កើត [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ឬរាយការណ៍ [បញ្ហា GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst)។

ក្រុមគម្រោងនឹងតាមដានរាល់ការចូលរួមចំណែក។ ការចូលរួមចំណែកក្នុងប្រភពបើកចំហ គឺជាវិធីដ៏អស្ចារ្យមួយដើម្បីកសាងអាជីពរបស់អ្នកក្នុង Generative AI។

ការចូលរួមចំណែកភាគច្រើនតម្រូវឱ្យអ្នកយល់ព្រមលើកិច្ចព្រមព្រៀងអាជ្ញាប័ណ្ណអ្នកចូលរួម (CLA) ដែលបញ្ជាក់ថាអ្នកមានសិទ្ធិ និងពិតជាផ្តល់សិទ្ធិឱ្យយើងប្រើប្រាស់ការចូលរួមចំណែករបស់អ្នក។ សម្រាប់ព័ត៌មានលម្អិត សូមចូលទៅកាន់ [គេហទំព័រ CLA, កិច្ចព្រមព្រៀងអាជ្ញាប័ណ្ណអ្នកចូលរួម](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst)។

សំខាន់៖ នៅពេលបកប្រែអត្ថបទក្នុង repo នេះ សូមធានាថាអ្នកមិនប្រើការបកប្រែដោយម៉ាស៊ីនទេ។ យើងនឹងផ្ទៀងផ្ទាត់ការបកប្រែតាមរយៈសហគមន៍ ដូច្នេះសូមស្ម័គ្រចិត្តបកប្រែតែភាសាដែលអ្នកមានជំនាញប៉ុណ្ណោះ។

នៅពេលអ្នកដាក់ស្នើ pull request, CLA-bot នឹងកំណត់ដោយស្វ័យប្រវត្តិថាតើអ្នកត្រូវផ្តល់ CLA ដែរឬទេ ហើយដាក់ស្លាក PR ឱ្យសមស្រប (ឧ. ស្លាក មតិយោបល់)។ គ្រាន់តែអនុវត្តតាមសេចក្តីណែនាំដែល bot ផ្តល់ឱ្យ។ អ្នកត្រូវធ្វើដូចនេះតែម្តងប៉ុណ្ណោះ សម្រាប់ repository ទាំងអស់ដែលប្រើ CLA របស់យើង។

គម្រោងនេះបានអនុម័ត [ក្រមប្រតិបត្តិប្រភពបើកចំហរបស់ Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)។ សម្រាប់ព័ត៌មានបន្ថែម សូមអានសំណួរញឹកញាប់អំពីក្រមប្រតិបត្តិ ឬទាក់ទង [Email opencode](mailto:opencode@microsoft.com) ប្រសិនបើអ្នកមានសំណួរ ឬមតិយោបល់បន្ថែម។

## តោះចាប់ផ្តើម

ឥឡូវនេះអ្នកបានបំពេញជំហានចាំបាច់សម្រាប់វគ្គសិក្សានេះរួចហើយ តោះចាប់ផ្តើមដោយសិក្សា [ការណែនាំអំពី Generative AI និង LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->