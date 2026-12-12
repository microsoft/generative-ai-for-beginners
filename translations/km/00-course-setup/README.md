# ចាប់ផ្តើមជាមួយវគ្គសិក្សានេះ

យើងរីករាយណាស់ដែលអ្នកចាប់ផ្តើមវគ្គសិក្សានេះ ហើយចង់ឃើញអ្វីដែលអ្នកទទួលបានការបំផុសគំនិតឱ្យបង្កើតដោយប្រើ Generative AI!

ដើម្បីធានាថាអ្នកទទួលបានជោគជ័យ ទំព័រនេះបង្ហាញពីជំហានរៀបចំ តម្រូវការបច្ចេកទេស និងកន្លែងដែលត្រូវស្វែងរកជំនួយប្រសិនបើចាំបាច់។

## ជំហានរៀបចំ

ដើម្បីចាប់ផ្តើមរៀនវគ្គសិក្សានេះ អ្នកត្រូវបំពេញជំហានខាងក្រោម។

### 1. Fork Repo នេះ

[Fork repo ទាំងមូលនេះ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ទៅកាន់គណនី GitHub របស់អ្នក ដើម្បីអាចកែប្រែកូដ និងបំពេញលំហាត់បាន។ អ្នកក៏អាច [ផ្តល់ផ្កាយដល់ (🌟) repo នេះ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ដើម្បីងាយស្រួលស្វែងរកវា និង repo ពាក់ព័ន្ធផ្សេងទៀត។

### 2. បង្កើត codespace

ដើម្បីជៀសវាងបញ្ហាពាក់ព័ន្ធនឹង dependency នៅពេលដំណើរការកូដ យើងណែនាំឱ្យដំណើរការវគ្គសិក្សានេះនៅក្នុង [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

នៅក្នុង fork របស់អ្នក៖ **កូដ -> Codespaces -> ថ្មីនៅលើ main**

![ប្រអប់បង្ហាញប៊ូតុងសម្រាប់បង្កើត codespace](../../../translated_images/km/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 បន្ថែម secret សម្រាប់ឧទាហរណ៍ OpenAI

1. រូបតំណាង ⚙️ -> ផ្ទាំងបញ្ជាពាក្យបញ្ជា-> Codespaces៖ គ្រប់គ្រង secret អ្នកប្រើ -> បន្ថែម secret ថ្មី។
2. ឈ្មោះ OPENAI_API_KEY, បិទភ្ជាប់ key របស់អ្នក រួចចុច Save។

សម្រាប់ [មេរៀន 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), រំលងជំហាន API key នេះ។ ឧទាហរណ៍ Python និង .NET របស់វាប្រើការចូលដោយ Microsoft Entra ID ជាមួយគម្រោង Foundry។ អនុវត្តតាមការរៀបចំ dependency និង environment ផ្ទាល់របស់មេរៀន រួមទាំង Python 3.12+ (ណែនាំឱ្យប្រើ 3.14.11) ឬ .NET 8 SDK ឬកំណែថ្មីជាងនេះ។

### 3. តើត្រូវធ្វើអ្វីបន្ទាប់?

| ខ្ញុំចង់…          | ទៅកាន់…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ចាប់ផ្តើមមេរៀន 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ធ្វើការក្រៅបណ្ដាញ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| រៀបចំ LLM Provider | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ជួបអ្នកសិក្សាផ្សេងទៀត | [ចូលរួម Discord របស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ការដោះស្រាយបញ្ហា


| រោគសញ្ញា                                   | ដំណោះស្រាយ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ការបង្កើត container ជាប់គាំង > 10 នាទី            | **Codespaces ➜ “បង្កើត Container ឡើងវិញ”**                            |
| `python: command not found`               | Terminal មិនបានភ្ជាប់ទេ; ចុច **+** ➜ *bash*                    |
| `401 Unauthorized` ពី OpenAI            | មិនត្រឹមត្រូវ / ផុតកំណត់ `OPENAI_API_KEY`                                |
| VS Code បង្ហាញ “កំពុងភ្ជាប់ Dev container…”   | ផ្ទុកផ្ទាំងកម្មវិធីរុករកឡើងវិញ—ពេលខ្លះ Codespaces បាត់បង់ការតភ្ជាប់   |
| បាត់ Notebook kernel                   | ម៉ឺនុយ Notebook ➜ **Kernel ▸ ជ្រើសរើស Kernel ▸ Python 3**           |

   ប្រព័ន្ធដែលមានមូលដ្ឋានលើ Unix៖

   ```bash
   touch .env
   ```

   Windows៖

   ```cmd
   echo . > .env
   ```

3. **កែសម្រួល `.env` ឯកសារ**: បើក `.env` ឯកសារនៅក្នុងកម្មវិធីកែអត្ថបទ (ឧ. VS Code, Notepad++ ឬកម្មវិធីកែអត្ថបទផ្សេងទៀត). បន្ថែមបន្ទាត់ខាងក្រោមទៅឯកសារ ដោយជំនួសកន្លែងដាក់ជំនួសនឹង endpoint និង key របស់ Microsoft Foundry Models ពិតប្រាកដរបស់អ្នក (មើល [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) សម្រាប់វិធីយកព័ត៌មានទាំងនេះ៖):

   > **ចំណាំ:** ប្រើ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែលដែលបង្ហោះ។ [មេរៀន 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ប្រើ Microsoft Entra ID ជំនួសឱ្យ model API keys; អនុវត្តតាមការរៀបចំផ្ទាល់របស់មេរៀននោះ។

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **រក្សាទុកឯកសារ**: រក្សាទុកការផ្លាស់ប្តូរ រួចបិទកម្មវិធីកែអត្ថបទ។

5. **ដំឡើង `python-dotenv`**: ប្រសិនបើអ្នកមិនទាន់បានដំឡើងទេ អ្នកត្រូវដំឡើង `python-dotenv` package សម្រាប់ផ្ទុកអថេរ environment ពីឯកសារ `.env` ទៅក្នុងកម្មវិធី Python របស់អ្នក។ អ្នកអាចដំឡើងវាដោយប្រើ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ផ្ទុកអថេរ Environment នៅក្នុង Python Script របស់អ្នក**: នៅក្នុង Python script របស់អ្នក ប្រើ `python-dotenv` package ដើម្បីផ្ទុកអថេរ environment ពីឯកសារ `.env` ៖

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

ប៉ុណ្ណឹងហើយ!! អ្នកបានបង្កើត `.env` ឯកសារដោយជោគជ័យ បន្ថែមព័ត៌មានសម្គាល់ Microsoft Foundry Models របស់អ្នក ហើយផ្ទុកវាទៅក្នុងកម្មវិធី Python របស់អ្នក។

## របៀបដំណើរការក្នុងមូលដ្ឋាននៅលើកុំព្យូទ័ររបស់អ្នក

ដើម្បីដំណើរការឧទាហរណ៍ Python ក្នុងមូលដ្ឋាន [ដំឡើង Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ហើយអនុវត្តតាម [មគ្គុទ្ទេសក៍រៀបចំក្នុងមូលដ្ឋាន](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 គឺជាកំណែអប្បបរមាដែលវគ្គសិក្សានេះត្រូវការ។ មេរៀន 17 មាន dependency ផ្ទាល់ខ្លួន; ជម្រើស .NET របស់វាត្រូវការ .NET 8 SDK ឬកំណែថ្មីជាងនេះ។

បន្ទាប់មក ដើម្បីប្រើ repository នេះ អ្នកត្រូវ clone វា៖

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

នៅពេលអ្នកបាន checkout អ្វីៗទាំងអស់រួច អ្នកអាចចាប់ផ្តើមបាន!

## ជំហានជាជម្រើស

### ដំឡើង Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) គឺជាកម្មវិធីដំឡើងទំហំតូចសម្រាប់ដំឡើង [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)Python និង package មួយចំនួន។
Conda គឺជាកម្មវិធីគ្រប់គ្រង package ដែលធ្វើឱ្យងាយស្រួលក្នុងការរៀបចំ និងប្ដូររវាង Python ផ្សេងៗ [**environment និម្មិត**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) និង package។ វាក៏មានប្រយោជន៍សម្រាប់ដំឡើង package ដែលមិនមានតាមរយៈ `pip`.

អ្នកអាចអនុវត្តតាម [មគ្គុទ្ទេសក៍ដំឡើង MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ដើម្បីរៀបចំវា។

បន្ទាប់ពីដំឡើង Miniconda រួច អ្នកត្រូវ clone [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ប្រសិនបើអ្នកមិនទាន់បានធ្វើរួច)

ប្រើឯកសារ `.devcontainer/environment.yml` ដែលបានផ្តល់ឱ្យ។ វាជ្រើសរើសកំណែ Python ចុងក្រោយបំផុត
3.14 ដែលមាននៅក្នុង `defaults` channel៖

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

កំណែចេញផ្សាយរបស់ Conda អាចយឺតជាង Python.org។ ដើម្បីប្រើកំណែ Python 3.14.11 ជាក់លាក់
អនុវត្តតាមជម្រើស Python ដើមនៅក្នុង [មគ្គុទ្ទេសក៍រៀបចំក្នុងមូលដ្ឋាន](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
សម្រាប់មេរៀនដែលមានឯកសារតម្រូវការផ្ទាល់ខ្លួន បង្កើត environment ដាច់ដោយឡែក ហើយ
ដំឡើងតម្រូវការទាំងនោះ ជំនួសឱ្យការលាយបញ្ចូល SDK ផ្សេងៗគ្នា។

បន្ទាប់ពីធ្វើរួច អ្នកអាចបន្តបង្កើត Conda environment ដោយដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុងបន្ទាត់ពាក្យបញ្ជារបស់អ្នក/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

យោងទៅកាន់ [មគ្គុទ្ទេសក៍ Conda environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកជួបបញ្ហាណាមួយ។

### ប្រើ Visual Studio Code ជាមួយផ្នែកបន្ថែមគាំទ្រ Python

យើងណែនាំឱ្យប្រើ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor ជាមួយ [ផ្នែកបន្ថែមគាំទ្រ Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ដែលបានដំឡើងសម្រាប់វគ្គសិក្សានេះ។ ទោះយ៉ាងណា នេះគ្រាន់តែជាការណែនាំប៉ុណ្ណោះ មិនមែនជាតម្រូវការចាំបាច់ទេ

> **ចំណាំ**: នៅពេលបើក repository វគ្គសិក្សានេះក្នុង VS Code អ្នកអាចរៀបចំគម្រោងនៅក្នុង container បាន។ នេះគឺដោយសារតែ [ពិសេស `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) directory ដែលមាននៅក្នុង repository វគ្គសិក្សានេះ។ នឹងពន្យល់បន្ថែមនៅពេលក្រោយ។

> **ចំណាំ**: នៅពេលអ្នក clone និងបើក directory ក្នុង VS Code វានឹងណែនាំឱ្យអ្នកដំឡើងផ្នែកបន្ថែមគាំទ្រ Python ដោយស្វ័យប្រវត្តិ។

> **ចំណាំ**: ប្រសិនបើ VS Code ណែនាំឱ្យអ្នកបើក repository ឡើងវិញនៅក្នុង container សូមបដិសេធសំណើនេះ ដើម្បីប្រើកំណែ Python ដែលបានដំឡើងក្នុងមូលដ្ឋាន។

### ប្រើ Jupyter ក្នុងកម្មវិធីរុករក

អ្នកក៏អាចធ្វើការលើគម្រោងនេះដោយប្រើ [បរិស្ថាន Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ដោយផ្ទាល់នៅក្នុងកម្មវិធីរុករករបស់អ្នក។ ទាំង Jupyter បែបបុរាណ និង [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ផ្ដល់បរិស្ថានអភិវឌ្ឍន៍ដ៏ងាយស្រួល ដែលមានមុខងារដូចជា ការបំពេញកូដស្វ័យប្រវត្តិ ការបន្លិចកូដ ជាដើម។

ដើម្បីចាប់ផ្តើម Jupyter ក្នុងមូលដ្ឋាន សូមបើក terminal/បន្ទាត់ពាក្យបញ្ជា ចូលទៅកាន់ថតវគ្គសិក្សា ហើយដំណើរការ៖

```bash
jupyter notebook
```

ឬ

```bash
jupyterhub
```

វានឹងចាប់ផ្តើម Jupyter instance ហើយ URL សម្រាប់ចូលប្រើវានឹងបង្ហាញនៅក្នុងផ្ទាំងបន្ទាត់ពាក្យបញ្ជា។

នៅពេលអ្នកចូលទៅកាន់ URL នោះ អ្នកគួរតែឃើញគ្រោងមេរៀន ហើយអាចចូលទៅកាន់ `*.ipynb` ឯកសារណាមួយ។ ឧទាហរណ៍ `08-building-search-applications/python/oai-solution.ipynb`.

### ដំណើរការក្នុង container

ជម្រើសមួយជំនួសឱ្យការរៀបចំអ្វីៗគ្រប់យ៉ាងនៅលើកុំព្យូទ័រ ឬ Codespace របស់អ្នក គឺប្រើ [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). ថតពិសេស `.devcontainer` នៅក្នុង repository វគ្គសិក្សា អាចឱ្យ VS Code រៀបចំគម្រោងនៅក្នុង container បាន។ ក្រៅពី Codespaces វាតម្រូវឱ្យដំឡើង Docker ហើយនិយាយត្រង់ទៅ វាត្រូវការការងារខ្លះ ដូច្នេះយើងណែនាំឱ្យប្រើវិធីនេះតែចំពោះអ្នកដែលមានបទពិសោធន៍ធ្វើការជាមួយ container ប៉ុណ្ណោះ។

វិធីដ៏ល្អបំផុតមួយក្នុងការរក្សា API keys របស់អ្នកឱ្យមានសុវត្ថិភាពពេលប្រើ GitHub Codespaces គឺប្រើ Codespace Secrets។ សូមអនុវត្តតាម [មគ្គុទ្ទេសក៍គ្រប់គ្រង Codespaces secrets](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ដើម្បីស្វែងយល់បន្ថែមអំពីរឿងនេះ។


## មេរៀន និងតម្រូវការបច្ចេកទេស

វគ្គសិក្សានេះមានមេរៀន “រៀន” ដែលពន្យល់ពីគោលគំនិត Generative AI និងមេរៀន “បង្កើត” ដែលមានឧទាហរណ៍កូដអនុវត្តជាក់ស្តែងទាំងក្នុង **Python** និង **TypeScript** នៅពេលអាចធ្វើទៅបាន។

សម្រាប់មេរៀនសរសេរកូដ យើងប្រើ Azure OpenAI ក្នុង Microsoft Foundry។ អ្នកត្រូវការការជាវ Azure និង API key។ អ្នកអាចចូលប្រើបានដោយសេរី ដោយមិនចាំបាច់ដាក់ពាក្យស្នើសុំទេ ដូច្នេះអ្នកអាច [បង្កើតធនធាន Microsoft Foundry និងដាក់ឱ្យដំណើរការម៉ូដែល](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ដើម្បីទទួលបាន endpoint និង key របស់អ្នក។

មេរៀនសរសេរកូដនីមួយៗក៏មាន `README.md` ឯកសារ ដែលអ្នកអាចមើលកូដ និងលទ្ធផលដោយមិនចាំបាច់ដំណើរការអ្វីទាំងអស់។

## ប្រើ Azure OpenAI Service ជាលើកដំបូង

ប្រសិនបើនេះជាលើកដំបូងដែលអ្នកប្រើ Azure OpenAI service សូមអនុវត្តតាមមគ្គុទ្ទេសក៍នេះ ដើម្បីស្វែងយល់ពីរបៀប [បង្កើត និងដាក់ឱ្យដំណើរការធនធាន Azure OpenAI Service។](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## ប្រើ OpenAI API ជាលើកដំបូង

ប្រសិនបើនេះជាលើកដំបូងដែលអ្នកប្រើ OpenAI API សូមអនុវត្តតាមមគ្គុទ្ទេសក៍អំពីរបៀប [បង្កើត និងប្រើ Interface។](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ជួបអ្នកសិក្សាផ្សេងទៀត

យើងបានបង្កើត channel នៅក្នុង [ម៉ាស៊ីនមេ AI Community Discord ផ្លូវការរបស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) សម្រាប់ជួបអ្នកសិក្សាផ្សេងទៀត។ នេះជាវិធីដ៏ល្អក្នុងការបង្កើតបណ្ដាញទំនាក់ទំនងជាមួយសហគ្រិន អ្នកបង្កើត សិស្ស និងអ្នកដែលចង់បង្កើនជំនាញ Generative AI ដែលមានគំនិតស្រដៀងគ្នា។

[![ចូលរួម channel Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ក្រុមគម្រោងក៏នឹងមានវត្តមាននៅក្នុងម៉ាស៊ីនមេ Discord នេះ ដើម្បីជួយអ្នកសិក្សាផងដែរ។

## ចូលរួមចំណែក

វគ្គសិក្សានេះជាគំនិតផ្តួចផ្តើមប្រភពបើកចំហ។ ប្រសិនបើអ្នកឃើញចំណុចដែលអាចកែលម្អ ឬបញ្ហាណាមួយ សូមបង្កើត [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ឬរាយការណ៍ [បញ្ហា GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ក្រុមគម្រោងនឹងតាមដានរាល់ការចូលរួមចំណែក។ ការចូលរួមចំណែកក្នុងគម្រោងប្រភពបើកចំហ គឺជាវិធីដ៏អស្ចារ្យមួយក្នុងការកសាងអាជីពរបស់អ្នកក្នុង Generative AI។

ការចូលរួមចំណែកភាគច្រើនតម្រូវឱ្យអ្នកយល់ព្រមលើកិច្ចព្រមព្រៀងអាជ្ញាបណ្ណអ្នកចូលរួម (CLA) ដែលបញ្ជាក់ថាអ្នកមានសិទ្ធិ ហើយពិតជាផ្តល់សិទ្ធិឱ្យយើងប្រើប្រាស់ការចូលរួមចំណែករបស់អ្នក។ សម្រាប់ព័ត៌មានលម្អិត សូមចូលទៅកាន់ [គេហទំព័រ CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

សំខាន់៖ នៅពេលបកប្រែអត្ថបទក្នុង repo នេះ សូមប្រាកដថាអ្នកមិនប្រើការបកប្រែដោយម៉ាស៊ីនទេ។ យើងនឹងផ្ទៀងផ្ទាត់ការបកប្រែតាមរយៈសហគមន៍ ដូច្នេះសូមស្ម័គ្រចិត្តបកប្រែតែភាសាដែលអ្នកមានជំនាញប៉ុណ្ណោះ។

នៅពេលអ្នកដាក់ pull request, CLA-bot នឹងកំណត់ដោយស្វ័យប្រវត្តិថាតើអ្នកត្រូវផ្តល់ CLA ដែរឬទេ ហើយដាក់ស្លាក PR ឱ្យបានត្រឹមត្រូវ (ឧ. ស្លាក មតិយោបល់). គ្រាន់តែអនុវត្តតាមការណែនាំដែល bot ផ្តល់ឱ្យ។ អ្នកត្រូវធ្វើដំណើរការនេះតែម្តងប៉ុណ្ណោះ សម្រាប់ repository ទាំងអស់ដែលប្រើ CLA របស់យើង។

គម្រោងនេះបានអនុម័ត [ក្រមប្រតិបត្តិប្រភពបើកចំហរបស់ Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). សម្រាប់ព័ត៌មានបន្ថែម សូមអានសំណួរដែលសួរញឹកញាប់អំពីក្រមប្រតិបត្តិ ឬទាក់ទង [អ៊ីមែល opencode](mailto:opencode@microsoft.com) ប្រសិនបើមានសំណួរ ឬមតិយោបល់បន្ថែម។

## តោះចាប់ផ្តើម

ឥឡូវនេះ អ្នកបានបំពេញជំហានចាំបាច់សម្រាប់វគ្គសិក្សានេះរួចហើយ តោះចាប់ផ្តើមដោយស្វែងយល់អំពី [ការណែនាំអំពី Generative AI និង LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->