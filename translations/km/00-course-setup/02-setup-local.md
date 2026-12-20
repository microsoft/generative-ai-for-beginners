# ការរៀបចំក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន 🖥️

**ប្រើមគ្គុទ្ទេសក៍នេះ ប្រសិនបើអ្នកចង់ដំណើរការអ្វីៗទាំងអស់នៅលើកុំព្យូទ័រយួរដៃផ្ទាល់ខ្លួន.**   
អ្នកមានជម្រើសពីរ៖ **(ក) Python ដើម + បរិស្ថាននិម្មិត** ឬ **(ខ) VS Code Dev Container ជាមួយ Docker**.  
ជ្រើសរើសជម្រើសណាដែលអ្នកយល់ថាងាយស្រួល—ទាំងពីរនាំទៅកាន់មេរៀនដូចគ្នា។

**កូដក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន និងការសន្និដ្ឋានក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន គឺខុសគ្នា.** ជម្រើសខាងក្រោមនឹងដំឡើង
ឧបករណ៍វគ្គសិក្សានៅលើម៉ាស៊ីនរបស់អ្នក។ ឧទាហរណ៍ដែលប្រើសេវាពពកនៅតែត្រូវការអ្នកផ្តល់សេវារបស់វា។ សម្រាប់ការសន្និដ្ឋាន
លើឧបករណ៍ផ្ទាល់ខ្លួន សូមប្រើបរិស្ថានដើម និង [ការវិនិច្ឆ័យបញ្ហា Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces មិនអាចចូលប្រើអាសយដ្ឋាន loopback របស់កុំព្យូទ័រយួរដៃអ្នកបានទេ ហើយ
`localhost` សំដៅលើ container នោះ មិនមែនលើម៉ាស៊ីន host ទេ។

## ១. តម្រូវការជាមុន

| ឧបករណ៍               | កំណែ / កំណត់ចំណាំ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ណែនាំឱ្យប្រើ; តម្រូវឱ្យមាន Python 3.12 ឬខ្ពស់ជាងនេះ |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) សម្រាប់គំរូ TypeScript ក្នុងមេរៀនទី 6–9 និងទី 11 |
| **Git**            | ចុងក្រោយបំផុត (ភ្ជាប់មកជាមួយ Xcode / Git សម្រាប់ Windows / កម្មវិធីគ្រប់គ្រងកញ្ចប់ Linux)                   |
| **VS Code**        | ជាជម្រើស ប៉ុន្តែណែនាំឱ្យដំឡើង <https://code.visualstudio.com>                             |
| **Docker Desktop** | *តែប៉ុណ្ណោះ* សម្រាប់ជម្រើស B។ ដំឡើងដោយឥតគិតថ្លៃ៖ <https://docs.docker.com/desktop/>                |

> 💡 **គន្លឹះ** – ផ្ទៀងផ្ទាត់ឧបករណ៍ក្នុង terminal៖  
> `python --version`, `git --version`, `docker --version`, `code --version`  

សម្រាប់គំរូ TypeScript សូមពិនិត្យ `node --version` មុនពេលដំឡើង dependencies។ នៅក្នុងថតគំរូនីមួយៗ សូមដំណើរការ `npm ci`, `npm run build`ហើយ `npm start`។ សូមរក្សា compiler TypeScript 5 ដែលបានរួមបញ្ចូល ព្រោះគំរូទាំងនេះប្រើ `ts-node`ដែលត្រូវការរូបមន្ត API របស់ compiler ដែល TypeScript 7 មិនមាន។

Python 3.14 ទទួលបានការកែកំហុស និងការធ្វើបច្ចុប្បន្នភាពសុវត្ថិភាពពីគម្រោង Python។ Python
3.12 និង 3.13 នៅតែទទួលបានការធ្វើបច្ចុប្បន្នភាពសុវត្ថិភាព ប៉ុន្តែមិនមែនជាជម្រើសដែលណែនាំឱ្យចាប់ផ្តើម
បរិស្ថានថ្មីទេ។ សូមពិនិត្យមើល [ស្ថានភាពកំណែ Python](https://devguide.python.org/versions/)
នៅពេលជ្រើសរើស interpreter។

ចាប់ផ្តើមជាមួយកំណែដែលបានណែនាំ ជាជាងសន្មតថាកំណែ Python ថ្មីជាងនេះ
មានកញ្ចប់សម្រាប់គ្រប់មេរៀន។ ជាពិសេស បណ្ណាល័យ FAISS ដែលប្រើក្នុងមេរៀនទី 20
ត្រូវការកំណែសម្រាប់ Python និងប្រព័ន្ធប្រតិបត្តិការរបស់អ្នក។

## ២. ជម្រើស A – Python ដើម (លឿនបំផុត)

### ជំហានទី 1 ក្លូនឃ្លាំងនេះ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ជំហានទី 2 បង្កើត និងធ្វើឱ្យបរិស្ថាននិម្មិតសកម្ម

ដំបូង សូមដំណើរការ `python --version` ដើម្បីពិនិត្យថា terminal របស់អ្នកកំពុងប្រើ interpreter មួយណា។
ប្រសិនបើអ្នកកំពុងធ្វើបច្ចុប្បន្នភាពបរិស្ថានដែលមានស្រាប់ សូមបង្កើតបរិស្ថានថ្មីដោយប្រើ
ការដំឡើង Python ថ្មី ជាជាងចម្លងបរិស្ថានចាស់។ បរិស្ថាននិម្មិត
ជួយរក្សាកញ្ចប់របស់វគ្គសិក្សានេះឱ្យដាច់ដោយឡែកពីគម្រោងផ្សេងៗ។

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ប្រអប់បញ្ចូលគួរតែចាប់ផ្តើមដោយ (.venv)—នោះមានន័យថាអ្នកកំពុងស្ថិតនៅក្នុងបរិស្ថាននិម្មិត។

### ជំហានទី 3 ដំឡើង dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

ប្រសិនបើមេរៀនណាមួយមានឯកសារ `requirements.txt`ផ្ទាល់ខ្លួន សូមបង្កើតបរិស្ថាននិម្មិតដាច់ដោយឡែក
សម្រាប់មេរៀននោះ ហើយដំឡើងឯកសារនោះជំនួសវិញ។ វាជួយរក្សាកំណែ SDK របស់វាឱ្យនៅជាមួយគ្នា;
ឧទាហរណ៍ មេរៀនទី 17 ប្រើជង់ Agent Framework ដែលបានកំណត់កំណែដាច់ដោយឡែក។

រំលងទៅផ្នែកទី 3 ស្តីពី [សោ API](#3-add-your-api-keys)

## ២. ជម្រើស B – VS Code Dev Container (Docker)

យើងបានរៀបចំឃ្លាំង និងវគ្គសិក្សានេះដោយប្រើ [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) ដែលរក្សាឧបករណ៍ .NET, Node.js និង Java របស់រូបភាព Universal ហើយជ្រើសរើស Python 3.14.11។ ការកំណត់រចនាសម្ព័ន្ធស្ថិតនៅក្នុង `.devcontainer/devcontainer.json`។ នៅពេលបើក notebook សូមជ្រើសរើស kernel **Python (វគ្គសិក្សា GenAI)** ។

>**ហេតុអ្វីគួរជ្រើសរើសវា?**
>បរិស្ថានដូចគ្នាបេះបិទនឹង Codespaces; មិនមានការប្រែប្រួលនៃ dependencies។

### ជំហានទី 0 ដំឡើងកម្មវិធីបន្ថែម

Docker Desktop – បញ្ជាក់ថា ```docker --version``` ដំណើរការ។
ផ្នែកបន្ថែម VS Code Remote – Containers (ID៖ ms-vscode-remote.remote-containers).

### ជំហានទី 1 បើកឃ្លាំងក្នុង VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code រកឃើញ .devcontainer/ ហើយបង្ហាញសំណួរមួយ។

### ជំហានទី 2 បើកឡើងវិញក្នុង container

ចុច “Reopen in Container”។ ការបង្កើតដំបូងអាចចំណាយពេលច្រើននាទី ខណៈពេលដំឡើង Python និងកញ្ចប់របស់វគ្គសិក្សា។
នៅពេលប្រអប់បញ្ចូលក្នុង terminal បង្ហាញឡើង អ្នកកំពុងស្ថិតនៅក្នុង container។

## ២. ជម្រើស C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ជា​កម្មវិធីដំឡើងទំហំតូចសម្រាប់ដំឡើង [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)Python ព្រមទាំងកញ្ចប់មួយចំនួន។
Conda ខ្លួនវាជាកម្មវិធីគ្រប់គ្រងកញ្ចប់ ដែលធ្វើឱ្យងាយស្រួលក្នុងការរៀបចំ និងប្ដូររវាងបរិស្ថាន Python នានា [**និម្មិត**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) និងកញ្ចប់។ វាក៏មានប្រយោជន៍សម្រាប់ដំឡើងកញ្ចប់ដែលមិនមានតាមរយៈ `pip`.

### ជំហានទី 0 ដំឡើង Miniconda

អនុវត្តតាម [មគ្គុទ្ទេសក៍ដំឡើង MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ដើម្បីរៀបចំវា។

```bash
conda --version
```

### ជំហានទី 1 បង្កើតបរិស្ថាននិម្មិត

ប្រើឯកសារ `.devcontainer/environment.yml` ដែលបានផ្ដល់ពីថត root របស់ឃ្លាំង។

### ជំហានទី 2 បំពេញឯកសារបរិស្ថានរបស់អ្នក

ឯកសារនេះជ្រើសរើសកំណែ Python 3.14 patch ចុងក្រោយបំផុតដែលមាននៅក្នុង channel `defaults`
របស់ Conda។ កញ្ចប់ Conda អាចចេញយឺតជាងកំណែ Python.org; សូមប្រើជម្រើស A
ប្រសិនបើអ្នកត្រូវការប្រើ interpreter Python 3.14.11 ពិតប្រាកដភ្លាមៗ។

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ជំហានទី 3 បង្កើតបរិស្ថាន Conda របស់អ្នក

ដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុងបន្ទាត់ពាក្យបញ្ជា/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

សូមមើល [មគ្គុទ្ទេសក៍បរិស្ថាន Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកជួបបញ្ហាណាមួយ។

## ២ ជម្រើស D – Jupyter បែបបុរាណ / Jupyter Lab (ក្នុងកម្មវិធីរុករករបស់អ្នក)

> **តើវាសម្រាប់អ្នកណា?**  
> សម្រាប់អ្នកដែលចូលចិត្តចំណុចប្រទាក់ Jupyter បែបបុរាណ ឬចង់ដំណើរការ notebook ដោយមិនប្រើ VS Code។  

### ជំហានទី 1 ត្រូវប្រាកដថាបានដំឡើង Jupyter

ដើម្បីចាប់ផ្ដើម Jupyter ក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន សូមបើក terminal/បន្ទាត់ពាក្យបញ្ជា ចូលទៅកាន់ថតវគ្គសិក្សា ហើយប្រតិបត្តិ៖

```bash
jupyter notebook
```

ឬ

```bash
jupyterhub
```

វានឹងចាប់ផ្ដើម Jupyter ហើយ URL សម្រាប់ចូលប្រើនឹងបង្ហាញនៅក្នុងបង្អួចបន្ទាត់ពាក្យបញ្ជា។

នៅពេលអ្នកចូលទៅកាន់ URL នោះ អ្នកនឹងឃើញគ្រោងមេរៀន ហើយអាចចូលទៅកាន់ `*.ipynb` ឯកសារណាមួយ។ ឧទាហរណ៍ `08-building-search-applications/python/oai-solution.ipynb`.

## ៣. បន្ថែមសោ API របស់អ្នក

ការរក្សាសោ API របស់អ្នកឱ្យមានសុវត្ថិភាព និងការពារបាន គឺមានសារៈសំខាន់នៅពេលបង្កើតកម្មវិធីគ្រប់ប្រភេទ។ យើងណែនាំមិនឱ្យរក្សាទុកសោ API ដោយផ្ទាល់ក្នុងកូដរបស់អ្នកទេ។ ការដាក់ព័ត៌មានទាំងនោះក្នុងឃ្លាំងសាធារណៈអាចបង្កបញ្ហាសុវត្ថិភាព ហើយថែមទាំងអាចបង្កការចំណាយដែលមិនចង់បាន ប្រសិនបើអ្នកប្រព្រឹត្តអាក្រក់យកទៅប្រើ។
នេះជាមគ្គុទ្ទេសក៍ជាជំហានៗស្តីពីរបៀបបង្កើតឯកសារ `.env` សម្រាប់ Python និងបន្ថែមព័ត៌មានសម្គាល់របស់ Microsoft Foundry Models៖

> **ចំណាំ:** ផ្នែកនេះកំណត់រចនាសម្ព័ន្ធឧទាហរណ៍ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ដែលប្រើសោ។ ប្រសិនបើធនធានរបស់អ្នកបិទសោ API សូមកុំបើកសោត្រឹមតែសម្រាប់វគ្គសិក្សានេះ៖ ប្រើ [ការរៀបចំ Lesson 06 ដោយមិនប្រើសោ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ឬ [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)។ Foundry Local មិនត្រូវការសោពពកទេ ប៉ុន្តែការទាញយកម៉ូដែល/ដំបូងត្រូវការការតភ្ជាប់បណ្ដាញ ហើយរយៈពេលនៃការគាំទ្រជាមុនរបស់វានៅមិនទាន់បានផ្ទៀងផ្ទាត់ទេ។

1. **ចូលទៅកាន់ថតគម្រោងរបស់អ្នក**: បើក terminal ឬប្រអប់បញ្ចូលពាក្យបញ្ជា ហើយចូលទៅថត root របស់គម្រោងដែលអ្នកចង់បង្កើតឯកសារ `.env` ។

   ```bash
   cd path/to/your/project
   ```

2. **បង្កើតឯកសារ `.env` ឯកសារ**: ប្រើកម្មវិធីកែសម្រួលអត្ថបទដែលអ្នកពេញចិត្ត ដើម្បីបង្កើតឯកសារថ្មីមួយដែលមានឈ្មោះ `.env`។ ប្រសិនបើអ្នកប្រើបន្ទាត់ពាក្យបញ្ជា អ្នកអាចប្រើ `touch` (លើប្រព័ន្ធផ្អែកលើ Unix) ឬ `echo` (លើ Windows):

   ប្រព័ន្ធផ្អែកលើ Unix៖

   ```bash
   touch .env
   ```

   Windows៖

   ```cmd
   echo . > .env
   ```

3. **កែសម្រួលឯកសារ `.env` ឯកសារ**: បើកឯកសារ `.env` ក្នុងកម្មវិធីកែសម្រួលអត្ថបទ (ឧ. VS Code, Notepad++ ឬកម្មវិធីកែសម្រួលផ្សេងទៀត)។ បន្ថែមបន្ទាត់ខាងក្រោមទៅក្នុងឯកសារ ហើយជំនួសកន្លែងដាក់តម្លៃដោយ endpoint និងសោ API ពិតប្រាកដនៃគម្រោង Microsoft Foundry របស់អ្នក៖

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **រក្សាទុកឯកសារ**: រក្សាទុកការផ្លាស់ប្ដូរ ហើយបិទកម្មវិធីកែសម្រួលអត្ថបទ។

5. **ដំឡើង `python-dotenv`**: ប្រសិនបើអ្នកមិនទាន់បានធ្វើទេ អ្នកនឹងត្រូវដំឡើងកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env` ចូលក្នុងកម្មវិធី Python របស់អ្នក។ អ្នកអាចដំឡើងវាដោយប្រើ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **ផ្ទុកអថេរបរិស្ថានក្នុងស្គ្រីប Python របស់អ្នក**: ក្នុងស្គ្រីប Python របស់អ្នក ប្រើកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env` ៖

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

រួចរាល់ហើយ! អ្នកបានបង្កើតឯកសារ `.env` ដោយជោគជ័យ បន្ថែមព័ត៌មានសម្គាល់របស់ Microsoft Foundry Models ហើយផ្ទុកវាចូលក្នុងកម្មវិធី Python របស់អ្នក។

🔐 កុំដាក់ .env ក្នុង commit ជាដាច់ខាត—វាមានក្នុង .gitignore រួចហើយ។
សេចក្ដីណែនាំពេញលេញសម្រាប់អ្នកផ្តល់សេវានីមួយៗមាននៅក្នុង [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ៤. តើត្រូវធ្វើអ្វីបន្ទាប់?

| ខ្ញុំចង់…          | ទៅកាន់…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ចាប់ផ្ដើមមេរៀនទី 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| រៀបចំអ្នកផ្តល់សេវា LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ជួបអ្នកសិក្សាផ្សេងទៀត | [ចូលរួម Discord របស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ៥. ការដោះស្រាយបញ្ហា

| រោគសញ្ញា                                   | ដំណោះស្រាយ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | បន្ថែម Python ទៅ PATH ឬបើក terminal ឡើងវិញបន្ទាប់ពីដំឡើង            |
| `pip` មិនអាចបង្កើត wheels បាន (Windows)       | `pip install --upgrade pip setuptools wheel` បន្ទាប់មកព្យាយាមម្ដងទៀត។        |
| `ModuleNotFoundError: dotenv`             | ដំណើរការ `pip install -r requirements.txt` (មិនបានដំឡើងបរិស្ថាន).   |
| ការបង្កើត Docker បរាជ័យ *គ្មានទំហំទំនេរទៀតទេ*        | Docker Desktop ▸ *ការកំណត់* ▸ *ធនធាន* → បង្កើនទំហំថាស។ |
| VS Code នៅតែសួរឱ្យបើកឡើងវិញ         | អ្នកប្រហែលជាបានបើកជម្រើសទាំងពីរ។ សូមជ្រើសរើសមួយ (venv **ឬ** container)|
| OpenAI 401 / កំហុស 429                   | ពិនិត្យ `OPENAI_API_KEY` តម្លៃ / កម្រិតអត្រាសំណើ។             |
| Conda រកមិនឃើញ Python ដែលបានស្នើសុំ    | ពិនិត្យកំណែដែលមាននៅក្នុង channel ដែលបានជ្រើសរើស ឬប្រើជម្រើស A សម្រាប់កំណែ Python.org។ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->