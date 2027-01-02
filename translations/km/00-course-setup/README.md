# ចាប់ផ្តើមជាមួយវគ្គសិក្សានេះ

យើងពិតជារំភើបណាស់ដែលអ្នកនឹងចាប់ផ្តើមវគ្គសិក្សានេះ ហើយចង់ឃើញអ្វីដែលអ្នកទទួលបានការបំផុសគំនិតឱ្យបង្កើតដោយប្រើ Generative AI!

ដើម្បីធានាថាអ្នកទទួលបានជោគជ័យ ទំព័រនេះរៀបរាប់ពីជំហានរៀបចំ តម្រូវការបច្ចេកទេស និងកន្លែងដែលអាចស្វែងរកជំនួយប្រសិនបើត្រូវការ។

## ជំហានរៀបចំ

ដើម្បីចាប់ផ្តើមរៀនវគ្គសិក្សានេះ អ្នកត្រូវបំពេញជំហានខាងក្រោម។

ជាដំបូង សូមជ្រើសរើសកន្លែងដែល **ម៉ូដែល** របស់អ្នកនឹងដំណើរការ។ ការដំណើរការ Python នៅលើកុំព្យូទ័រយួរដៃរបស់អ្នក មិន
ធ្វើឱ្យមេរៀនដំណើរការក្រៅបណ្ដាញដោយស្វ័យប្រវត្តិទេ៖ ឧទាហរណ៍លើ cloud នៅតែផ្ញើសំណើទៅ
អ្នកផ្តល់សេវាដែលបានកំណត់របស់វា។ សូមពិនិត្យមើល [មគ្គុទ្ទេសក៍អំពីអ្នកផ្តល់សេវា និងវដ្តជីវិត](./03-providers.md?WT.mc_id=academic-105485-koreyst)
មុនពេលជ្រើសរើសម៉ូដែល ឬបង់ប្រាក់សម្រាប់ការដាក់ឱ្យប្រើប្រាស់។

| គោលដៅរបស់អ្នក | ចំណុចចាប់ផ្តើម |
| --- | --- |
| ប្រើម៉ូដែល cloud របស់ Microsoft Foundry | អនុវត្តតាម [ការរៀបចំអ្នកផ្តល់សេវា cloud](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). ម៉ូដែលនីមួយៗត្រូវការការដាក់ឱ្យប្រើប្រាស់ វិធីសាស្ត្រផ្ទៀងផ្ទាត់ដែលអនុញ្ញាត និងការត្រួតពិនិត្យវដ្តជីវិត។ |
| ប្រើធនធាន Foundry ដែលបានបិទ API keys | ប្រើ [ឧទាហរណ៍ Python ដែលមិនប្រើ key ក្នុង Lesson 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ឬការរៀបចំផ្ទាល់របស់ Lesson 17។ ឧទាហរណ៍ផ្សេងទៀតដែលប្រើ key ត្រូវកែសម្រួល។ ការចូល CLI តែមួយមុខមិនផ្លាស់ប្តូរវិធីផ្ទៀងផ្ទាត់របស់ពួកវាទេ។ |
| ពិនិត្យម៉ូដែលដែលបានទាញយកនៅលើឧបករណ៍ផ្ទាល់ខ្លួនរបស់អ្នក | អនុវត្តតាម [ការវិនិច្ឆ័យអត្ថបទ Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). នេះជាការត្រួតពិនិត្យមើលជាមុនដែលស្រេចចិត្ត មិនមែនជាជម្រើសជំនួសដែលបានអនុម័តសម្រាប់រយៈពេលប្រាំមួយខែជំនួសមន្ទីរពិសោធន៍ cloud ទេ។ ដំណើរការវាដោយផ្ទាល់លើម៉ាស៊ីន ក្រៅពី Codespaces។ |

### 1. Fork ឃ្លាំងនេះ

[Fork ឃ្លាំងទាំងមូលនេះ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ទៅកាន់គណនី GitHub ផ្ទាល់ខ្លួនរបស់អ្នក ដើម្បីអាចកែប្រែកូដណាមួយ និងបំពេញការប្រកួតប្រជែង។ អ្នកក៏អាច [ដាក់ផ្កាយ (🌟) ឃ្លាំងនេះ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ដើម្បីងាយស្រួលស្វែងរកវា និងឃ្លាំងពាក់ព័ន្ធផ្សេងទៀត។

### 2. បង្កើត codespace

ដើម្បីជៀសវាងបញ្ហាភាពអាស្រ័យនៅពេលដំណើរការកូដ យើងសូមណែនាំឱ្យដំណើរការវគ្គសិក្សានេះនៅក្នុង [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

នៅក្នុង fork របស់អ្នក៖ **កូដ -> Codespaces -> ថ្មីនៅលើ main**

![ប្រអប់បង្ហាញប៊ូតុងសម្រាប់បង្កើត codespace](../../../translated_images/km/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 បន្ថែម secret សម្រាប់ឧទាហរណ៍ OpenAI

1. រូបតំណាងស្ពឺ ⚙️ -> Command Pallete-> Codespaces : គ្រប់គ្រង secret របស់អ្នកប្រើ -> បន្ថែម secret ថ្មី។
2. ឈ្មោះ OPENAI_API_KEY, បិទភ្ជាប់ key របស់អ្នក រួចចុច Save។

សម្រាប់ [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), រំលងជំហាន API key នេះ។ ឧទាហរណ៍ Python និង .NET របស់វាប្រើការចូល Microsoft Entra ID ជាមួយគម្រោង Foundry។ អនុវត្តតាមការរៀបចំភាពអាស្រ័យ និងបរិស្ថានផ្ទាល់របស់មេរៀននេះ រួមទាំង Python 3.12+ (ណែនាំឱ្យប្រើ 3.14.11) ឬ .NET 8 SDK ឬកំណែក្រោយនេះ។

### 3. តើត្រូវធ្វើអ្វីបន្ទាប់?

| ខ្ញុំចង់…          | ទៅកាន់…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ចាប់ផ្តើម Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ធ្វើការក្រៅបណ្ដាញ        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| រៀបចំអ្នកផ្តល់សេវា LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| ជួបអ្នកសិក្សាផ្សេងទៀត | [ចូលរួម Discord របស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ការដោះស្រាយបញ្ហា


| រោគសញ្ញា                                   | ដំណោះស្រាយ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ការបង្កើត container ជាប់គាំង > 10 នាទី            | **Codespaces ➜ “បង្កើត Container ឡើងវិញ”**                            |
| `python: command not found`               | Terminal មិនភ្ជាប់ទេ៖ ចុច **+** ➜ *bash*                    |
| `401 Unauthorized` ពី OpenAI            | ខុស / ផុតកំណត់ `OPENAI_API_KEY`                                |
| VS Code បង្ហាញ “កំពុងភ្ជាប់ Dev container…”   | ផ្ទុកផ្ទាំងកម្មវិធីរុករកឡើងវិញ—ពេលខ្លះ Codespaces បាត់ការតភ្ជាប់   |
| បាត់ kernel របស់ Notebook                   | ម៉ឺនុយ Notebook ➜ **Kernel ▸ ជ្រើសរើស Kernel ▸ Python 3**           |

   ប្រព័ន្ធផ្អែកលើ Unix៖

   ```bash
   touch .env
   ```

   Windows៖

   ```cmd
   echo . > .env
   ```

3. **កែសម្រួល `.env` ឯកសារ**: បើក `.env` ឯកសារនៅក្នុងកម្មវិធីកែអត្ថបទ (ឧ. VS Code, Notepad++ ឬកម្មវិធីកែអត្ថបទផ្សេងទៀត). បន្ថែមបន្ទាត់ខាងក្រោមទៅក្នុងឯកសារ ដោយជំនួសកន្លែងដាក់ជំនួសដោយ endpoint និង key របស់ Microsoft Foundry Models ពិតប្រាកដរបស់អ្នក (មើល [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ពីរបៀបយករបស់ទាំងនេះ):

   > **ចំណាំ:** ប្រើ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) សម្រាប់ម៉ូដែលដែលបង្ហោះ។ [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ប្រើ Microsoft Entra ID ជំនួសឱ្យ model API keys។ អនុវត្តតាមការរៀបចំជាក់លាក់របស់មេរៀននេះ។

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **រក្សាទុកឯកសារ**: រក្សាទុកការផ្លាស់ប្តូរ ហើយបិទកម្មវិធីកែអត្ថបទ។

5. **ដំឡើង `python-dotenv`**: ប្រសិនបើអ្នកមិនទាន់បានដំឡើងទេ អ្នកត្រូវដំឡើង `python-dotenv` កញ្ចប់នេះ ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env` ទៅក្នុងកម្មវិធី Python របស់អ្នក។ អ្នកអាចដំឡើងវាដោយប្រើ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ផ្ទុកអថេរបរិស្ថានក្នុងស្គ្រីប Python របស់អ្នក**: នៅក្នុងស្គ្រីប Python របស់អ្នក សូមប្រើកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env` ៖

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

រួចរាល់ហើយ! អ្នកបានបង្កើត `.env` ឯកសារដោយជោគជ័យ បន្ថែមព័ត៌មានសម្ងាត់របស់ Microsoft Foundry Models ហើយផ្ទុកវាទៅក្នុងកម្មវិធី Python របស់អ្នក។

## របៀបដំណើរការក្នុងមូលដ្ឋាននៅលើកុំព្យូទ័ររបស់អ្នក

ដើម្បីដំណើរការឧទាហរណ៍ Python ក្នុងមូលដ្ឋាន [ដំឡើង Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ហើយអនុវត្តតាម [មគ្គុទ្ទេសក៍រៀបចំក្នុងមូលដ្ឋាន](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 គឺជាកំណែអប្បបរមាសម្រាប់វគ្គសិក្សានេះ។ Lesson 17 មានភាពអាស្រ័យផ្ទាល់ខ្លួន។ ជម្រើស .NET របស់វាត្រូវការ .NET 8 SDK ឬកំណែក្រោយនេះ។

បន្ទាប់មក ដើម្បីប្រើឃ្លាំងនេះ អ្នកត្រូវក្លូនវា៖

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

នៅពេលអ្នកបានទាញយកអ្វីៗទាំងអស់រួចហើយ អ្នកអាចចាប់ផ្តើមបាន!

## ជំហានស្រេចចិត្ត

### ការដំឡើង Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) គឺជាកម្មវិធីដំឡើងទម្ងន់ស្រាលសម្រាប់ដំឡើង [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ព្រមទាំងកញ្ចប់មួយចំនួន។
Conda ខ្លួនវាជាកម្មវិធីគ្រប់គ្រងកញ្ចប់ ដែលធ្វើឱ្យងាយស្រួលក្នុងការរៀបចំ និងប្ដូររវាង Python [**បរិស្ថាននិម្មិត**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) និងកញ្ចប់ផ្សេងៗ។ វាក៏មានប្រយោជន៍សម្រាប់ដំឡើងកញ្ចប់ដែលមិនមានតាមរយៈ `pip`.

អ្នកអាចអនុវត្តតាម [មគ្គុទ្ទេសក៍ដំឡើង MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ដើម្បីរៀបចំវា។

នៅពេលដំឡើង Miniconda រួច អ្នកត្រូវក្លូន [ឃ្លាំង](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ប្រសិនបើអ្នកមិនទាន់បានធ្វើរួច)

ប្រើឯកសារ `.devcontainer/environment.yml` ដែលបានផ្តល់ឱ្យ។ វាជ្រើសរើស Python កំណែចុងក្រោយបំផុត
3.14 ដែលមាននៅក្នុង `defaults` channel របស់ Conda៖

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

ការចេញផ្សាយរបស់ Conda អាចយឺតជាង Python.org។ ដើម្បីប្រើ Python 3.14.11 កំណែពិតប្រាកដ
អនុវត្តតាមជម្រើស Python ដើមនៅក្នុង [មគ្គុទ្ទេសក៍រៀបចំក្នុងមូលដ្ឋាន](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
សម្រាប់មេរៀនដែលមានឯកសារតម្រូវការផ្ទាល់ខ្លួន សូមបង្កើតបរិស្ថានដាច់ដោយឡែក ហើយ
ដំឡើងតម្រូវការទាំងនោះ ជាជាងលាយបញ្ចូលជង់ SDK។

បន្ទាប់ពីធ្វើរួច អ្នកអាចបង្កើតបរិស្ថាន Conda ដោយដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុង/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

សូមយោងទៅកាន់ [មគ្គុទ្ទេសក៍បរិស្ថាន Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកជួបបញ្ហាណាមួយ។

### ការប្រើ Visual Studio Code ជាមួយផ្នែកបន្ថែមគាំទ្រ Python

យើងសូមណែនាំឱ្យប្រើ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) កម្មវិធីកែអត្ថបទ ជាមួយនឹង [ផ្នែកបន្ថែមគាំទ្រ Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ដែលបានដំឡើងសម្រាប់វគ្គសិក្សានេះ។ ទោះយ៉ាងណា នេះគ្រាន់តែជាការណែនាំប៉ុណ្ណោះ មិនមែនជាតម្រូវការដាច់ខាតទេ

> **ចំណាំ**: នៅពេលបើកឃ្លាំងវគ្គសិក្សានៅក្នុង VS Code អ្នកអាចរៀបចំគម្រោងនៅក្នុង container បាន។ នេះដោយសារតែមាន [ពិសេស `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) នៅក្នុងឃ្លាំងវគ្គសិក្សា។ ព័ត៌មានបន្ថែមនឹងមាននៅពេលក្រោយ។

> **ចំណាំ**: នៅពេលអ្នកក្លូន និងបើកថតនៅក្នុង VS Code វានឹងណែនាំដោយស្វ័យប្រវត្តិឱ្យដំឡើងផ្នែកបន្ថែមគាំទ្រ Python។

> **ចំណាំ**: ប្រសិនបើ VS Code ណែនាំឱ្យអ្នកបើកឃ្លាំងឡើងវិញនៅក្នុង container សូមបដិសេធសំណើនេះ ដើម្បីប្រើកំណែ Python ដែលបានដំឡើងក្នុងមូលដ្ឋាន។

### ប្រើ Jupyter នៅក្នុងកម្មវិធីរុករក

អ្នកក៏អាចធ្វើការលើគម្រោងដោយប្រើ [បរិស្ថាន Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ដោយផ្ទាល់នៅក្នុងកម្មវិធីរុករករបស់អ្នក។ ទាំង Jupyter បែបបុរាណ និង [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ផ្តល់បរិស្ថានអភិវឌ្ឍន៍ដ៏ងាយស្រួល ជាមួយលក្ខណៈពិសេសដូចជាការបំពេញកូដដោយស្វ័យប្រវត្តិ ការបន្លិចកូដ ជាដើម។

ដើម្បីចាប់ផ្តើម Jupyter ក្នុងមូលដ្ឋាន សូមទៅកាន់/បន្ទាត់ពាក្យបញ្ជា រុករកទៅកាន់ថតវគ្គសិក្សា ហើយដំណើរការ៖

```bash
jupyter notebook
```

ឬ

```bash
jupyterhub
```

វានឹងចាប់ផ្តើម Jupyter ហើយ URL សម្រាប់ចូលប្រើនឹងបង្ហាញនៅក្នុងបង្អួចបន្ទាត់ពាក្យបញ្ជា។

នៅពេលអ្នកចូលទៅកាន់ URL អ្នកគួរតែឃើញគ្រោងវគ្គសិក្សា ហើយអាចរុករកទៅកាន់ `*.ipynb` ឯកសារណាមួយ។ ឧទាហរណ៍ `08-building-search-applications/python/oai-solution.ipynb`.

### ដំណើរការនៅក្នុង container

ជម្រើសមួយផ្សេងទៀតជំនួសឱ្យការរៀបចំអ្វីៗទាំងអស់នៅលើកុំព្យូទ័រ ឬ Codespace របស់អ្នក គឺប្រើ [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). ថត `.devcontainer` ពិសេសនៅក្នុងឃ្លាំងវគ្គសិក្សា អនុញ្ញាតឱ្យ VS Code រៀបចំគម្រោងនៅក្នុង container។ ក្រៅពី Codespaces វាតម្រូវឱ្យដំឡើង Docker ហើយនិយាយតាមត្រង់ វាត្រូវការការងារបន្តិច ដូច្នេះយើងណែនាំវិធីនេះសម្រាប់តែអ្នកដែលមានបទពិសោធន៍ធ្វើការជាមួយ container ប៉ុណ្ណោះ។

វិធីដ៏ល្អបំផុតមួយក្នុងការរក្សា API keys ឱ្យមានសុវត្ថិភាពនៅពេលប្រើ GitHub Codespaces គឺប្រើ Codespace Secrets។ សូមអនុវត្តតាម [ការគ្រប់គ្រង secrets របស់ Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) មគ្គុទ្ទេសក៍ ដើម្បីស្វែងយល់បន្ថែម។


## មេរៀន និងតម្រូវការបច្ចេកទេស

វគ្គសិក្សានេះមានមេរៀន “Learn” ដែលពន្យល់អំពីគំនិត Generative AI និងមេរៀន “Build” ដែលមានឧទាហរណ៍កូដអនុវត្តផ្ទាល់ទាំងក្នុង **Python** និង **TypeScript** ប្រសិនបើអាចធ្វើបាន។

មេរៀនសរសេរកូដជាច្រើនប្រើ Azure OpenAI នៅក្នុង Microsoft Foundry។ អ្នកត្រូវការ Azure
subscription ការដាក់ឱ្យប្រើប្រាស់ម៉ូដែលដែលមានសិទ្ធិ និងវិធីសាស្ត្រផ្ទៀងផ្ទាត់ដែលគាំទ្រ
ដោយឧទាហរណ៍នោះ។ ការចូលប្រើម៉ូដែល តំបន់ កូតា និងវដ្តជីវិតអាចខុសៗគ្នា។ សូមអនុវត្តតាម
[ការរៀបចំអ្នកផ្តល់សេវា](./03-providers.md?WT.mc_id=academic-105485-koreyst) ជាជាង
សន្មតថាធនធានទាំងអស់អនុញ្ញាតឱ្យប្រើ API keys ឬម៉ូដែលទាំងអស់ក្នុងកាតាឡុកអាចដាក់ឱ្យប្រើបាន។

មេរៀនសរសេរកូដនីមួយៗក៏មានឯកសារ `README.md` ដែលអ្នកអាចមើលកូដ និងលទ្ធផលដោយមិនចាំបាច់ដំណើរការអ្វីទាំងអស់។

## ប្រើ Azure OpenAI Service ជាលើកដំបូង

ប្រសិនបើនេះជាលើកដំបូងដែលអ្នកប្រើ Azure OpenAI service សូមអនុវត្តតាមមគ្គុទ្ទេសក៍នេះអំពីរបៀប [បង្កើត និងដាក់ឱ្យប្រើប្រាស់ធនធាន Azure OpenAI Service។](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## ប្រើ OpenAI API ជាលើកដំបូង

ប្រសិនបើនេះជាលើកដំបូងដែលអ្នកប្រើ OpenAI API សូមអនុវត្តតាមមគ្គុទ្ទេសក៍អំពីរបៀប [បង្កើត និងប្រើ Interface។](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## ជួបអ្នកសិក្សាផ្សេងទៀត

យើងបានបង្កើតបណ្តាញនៅក្នុង [ម៉ាស៊ីនមេ AI Community Discord ផ្លូវការរបស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) សម្រាប់ជួបអ្នកសិក្សាផ្សេងទៀត។ នេះជាវិធីដ៏ល្អក្នុងការបង្កើតបណ្តាញទំនាក់ទំនងជាមួយសហគ្រិន អ្នកបង្កើត សិស្សនិស្សិត និងអ្នកដែលចង់អភិវឌ្ឍជំនាញ Generative AI។

[![ចូលរួមបណ្តាញ Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ក្រុមគម្រោងក៏នឹងនៅលើម៉ាស៊ីនមេ Discord នេះ ដើម្បីជួយអ្នកសិក្សាទាំងអស់ផងដែរ។

## ចូលរួមចំណែក

វគ្គសិក្សានេះជាគំនិតផ្តួចផ្តើមប្រភពបើកចំហ។ ប្រសិនបើអ្នកឃើញចំណុចដែលអាចកែលម្អ ឬបញ្ហាណាមួយ សូមបង្កើត [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ឬរាយការណ៍ [បញ្ហា GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ក្រុមគម្រោងនឹងតាមដានការចូលរួមចំណែកទាំងអស់។ ការចូលរួមចំណែកក្នុងគម្រោងប្រភពបើកចំហគឺជាវិធីដ៏អស្ចារ្យក្នុងការកសាងអាជីពរបស់អ្នកក្នុង Generative AI។

ការចូលរួមចំណែកភាគច្រើនតម្រូវឱ្យអ្នកយល់ព្រមលើកិច្ចព្រមព្រៀងអាជ្ញាបណ្ណអ្នកចូលរួម (CLA) ដែលប្រកាសថាអ្នកមានសិទ្ធិ និងពិតជាផ្តល់សិទ្ធិឱ្យយើងប្រើប្រាស់ការចូលរួមចំណែករបស់អ្នក។ សម្រាប់ព័ត៌មានលម្អិត សូមចូលទៅកាន់ [គេហទំព័រ CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

សំខាន់៖ នៅពេលបកប្រែអត្ថបទក្នុងឃ្លាំងនេះ សូមប្រាកដថាអ្នកមិនប្រើការបកប្រែដោយម៉ាស៊ីនទេ។ យើងនឹងផ្ទៀងផ្ទាត់ការបកប្រែតាមរយៈសហគមន៍ ដូច្នេះសូមស្ម័គ្រចិត្តបកប្រែតែភាសាដែលអ្នកមានជំនាញប៉ុណ្ណោះ។

នៅពេលអ្នកដាក់ស្នើ pull request CLA-bot នឹងកំណត់ដោយស្វ័យប្រវត្តិថាតើអ្នកត្រូវផ្តល់ CLA ដែរឬទេ ហើយកំណត់ស្លាក PR ឱ្យសមស្រប (ឧ. ស្លាក មតិយោបល់). គ្រាន់តែអនុវត្តតាមការណែនាំដែល bot ផ្តល់ឱ្យ។ អ្នកត្រូវធ្វើដូចនេះតែម្តងប៉ុណ្ណោះសម្រាប់ឃ្លាំងទាំងអស់ដែលប្រើ CLA របស់យើង។

គម្រោងនេះបានអនុវត្ត [ក្រមប្រតិបត្តិប្រភពបើកចំហរបស់ Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). សម្រាប់ព័ត៌មានបន្ថែម សូមអាន FAQ អំពីក្រមប្រតិបត្តិ ឬទាក់ទង [អ៊ីមែល opencode](mailto:opencode@microsoft.com) ប្រសិនបើមានសំណួរ ឬមតិយោបល់បន្ថែម។

## តោះចាប់ផ្តើម

ឥឡូវនេះ អ្នកបានបញ្ចប់ជំហានចាំបាច់ដើម្បីបញ្ចប់វគ្គសិក្សានេះហើយ តោះចាប់ផ្តើមដោយទទួលយក [ការណែនាំអំពី Generative AI និង LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->