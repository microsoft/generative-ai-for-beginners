# ការដំឡើងក្នុងម៉ាស៊ីនផ្ទាល់ 🖥️

**ប្រើការណែនាំនេះ ប្រសិនបើអ្នកចង់ដំណើរការអ្វីៗគ្រប់យ៉ាងលើកុំព្យូទ័រយួរដៃផ្ទាល់ខ្លួនរបស់អ្នក។**   
អ្នកមានជម្រើសពីរ៖ **(A) Python ដើម + បរិស្ថាននិម្មិត** ឬ **(B) VS Code Dev Container ជាមួយ Docker**។  
ជ្រើសរើសជម្រើសណាមួយដែលងាយស្រួលសម្រាប់អ្នក—ជម្រើសទាំងពីរនាំទៅកាន់មេរៀនដូចគ្នា។

## 1.  តម្រូវការជាមុន

| ឧបករណ៍               | កំណែ / កំណត់ចំណាំ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (ទាញយកពី <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) សម្រាប់គំរូ TypeScript ក្នុងមេរៀនទី 6-9 និង 11 |
| **Git**            | ចុងក្រោយបំផុត (ភ្ជាប់មកជាមួយ Xcode / Git for Windows / កម្មវិធីគ្រប់គ្រងកញ្ចប់ Linux)                   |
| **VS Code**        | ជាជម្រើស ប៉ុន្តែណែនាំឱ្យប្រើ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *តែ* សម្រាប់ជម្រើស B។ ដំឡើងដោយឥតគិតថ្លៃ៖ <https://docs.docker.com/desktop/>                |

> 💡 **គន្លឹះ** – ផ្ទៀងផ្ទាត់ឧបករណ៍ក្នុងស្ថានីយ៖  
> `python --version`, `git --version`, `docker --version`, `code --version`  

សម្រាប់គំរូ TypeScript សូមពិនិត្យ `node --version` មុនដំឡើង dependencies។ នៅក្នុងថតគំរូនីមួយៗ សូមដំណើរការ `npm ci`, `npm run build` និង `npm start`។ រក្សាកម្មវិធីចងក្រង TypeScript 5 ដែលបានរួមបញ្ចូល៖ គំរូទាំងនេះប្រើ `ts-node` ដែលត្រូវការព API របស់កម្មវិធីចងក្រង ដែល TypeScript 7 មិនមានផ្ដល់ឱ្យទេ។

## 2.  ជម្រើស A – Python ដើម (លឿនបំផុត)

### ជំហានទី 1  ក្លូនឃ្លាំងកូដនេះ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ជំហានទី 2 បង្កើត និងធ្វើឱ្យបរិស្ថាននិម្មិតសកម្ម

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ឥឡូវនេះ ប្រអប់បញ្ចូលគួរចាប់ផ្ដើមដោយ (.venv)—មានន័យថាអ្នកកំពុងស្ថិតក្នុង env។

### ជំហានទី 3 ដំឡើង dependencies

```bash
pip install -r requirements.txt
```

រំលងទៅផ្នែកទី 3 ស្ដីពី [សោ API](#3-add-your-api-keys)

## 2. ជម្រើស B – VS Code Dev Container (Docker)

យើងបានរៀបចំឃ្លាំងកូដ និងវគ្គសិក្សានេះជាមួយ [កុងតឺន័រអភិវឌ្ឍន៍](https://containers.dev?WT.mc_id=academic-105485-koreyst) ដែលមាន runtime សកល អាចគាំទ្រការអភិវឌ្ឍ Python3, .NET, Node.js និង Java។ ការកំណត់រចនាសម្ព័ន្ធដែលពាក់ព័ន្ធត្រូវបានកំណត់ក្នុងឯកសារ `devcontainer.json` ដែលមានទីតាំងនៅក្នុងថត `.devcontainer/` នៅឫសនៃឃ្លាំងកូដនេះ។

>**ហេតុអ្វីគួរជ្រើសរើសជម្រើសនេះ?**
>បរិស្ថានដូចគ្នាបេះបិទនឹង Codespaces; គ្មានការប្រែប្រួល dependencies។

### ជំហានទី 0 ដំឡើងកម្មវិធីបន្ថែម

Docker Desktop – បញ្ជាក់ថា ```docker --version``` ដំណើរការ។
កម្មវិធីបន្ថែម VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers)។

### ជំហានទី 1 បើកឃ្លាំងកូដក្នុង VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code រកឃើញ .devcontainer/ ហើយបង្ហាញសារ។

### ជំហានទី 2 បើកឡើងវិញក្នុងកុងតឺន័រ

ចុច “Reopen in Container”។ Docker បង្កើត image (ប្រហែល 3 នាទីលើកដំបូង)។
នៅពេលប្រអប់បញ្ចូលរបស់ស្ថានីយបង្ហាញឡើង អ្នកកំពុងស្ថិតក្នុងកុងតឺន័រ។

## 2.  ជម្រើស C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) គឺជាកម្មវិធីដំឡើងទម្ងន់ស្រាលសម្រាប់ដំឡើង [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python និងកញ្ចប់មួយចំនួន។
Conda ផ្ទាល់គឺជាកម្មវិធីគ្រប់គ្រងកញ្ចប់ ដែលធ្វើឱ្យការរៀបចំ និងប្ដូររវាង [**បរិស្ថាននិម្មិត**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) និងកញ្ចប់ Python ផ្សេងៗគ្នាមានភាពងាយស្រួល។ វាក៏មានប្រយោជន៍សម្រាប់ដំឡើងកញ្ចប់ដែលមិនមានតាមរយៈ `pip` ផងដែរ។

### ជំហានទី 0  ដំឡើង Miniconda

អនុវត្តតាម [ការណែនាំដំឡើង MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ដើម្បីរៀបចំវា។

```bash
conda --version
```

### ជំហានទី 1 បង្កើតបរិស្ថាននិម្មិត

បង្កើតឯកសារបរិស្ថានថ្មី (*environment.yml*)។ ប្រសិនបើអ្នកកំពុងអនុវត្តតាមដោយប្រើ Codespaces សូមបង្កើតវានៅក្នុងថត `.devcontainer` ដូច្នេះគឺជា `.devcontainer/environment.yml`។

### ជំហានទី 2  បំពេញឯកសារបរិស្ថានរបស់អ្នក

បន្ថែមកូដខាងក្រោមទៅក្នុង `environment.yml` របស់អ្នក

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

### ជំហានទី 3 បង្កើតបរិស្ថាន Conda របស់អ្នក

ដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុងបន្ទាត់ពាក្យបញ្ជា/ស្ថានីយរបស់អ្នក

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

សូមមើល [ការណែនាំអំពីបរិស្ថាន Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកជួបបញ្ហាណាមួយ។

## 2  ជម្រើស D – Jupyter បែបបុរាណ / Jupyter Lab (ក្នុងកម្មវិធីរុករករបស់អ្នក)

> **សម្រាប់អ្នកណា?**  
> អ្នកដែលចូលចិត្តចំណុចប្រទាក់ Jupyter បែបបុរាណ ឬចង់ដំណើរការ notebooks ដោយមិនប្រើ VS Code។  

### ជំហានទី 1  ធានាថាបានដំឡើង Jupyter

ដើម្បីចាប់ផ្ដើម Jupyter ក្នុងម៉ាស៊ីនរបស់អ្នក សូមបើកស្ថានីយ/បន្ទាត់ពាក្យបញ្ជា ចូលទៅកាន់ថតវគ្គសិក្សា ហើយដំណើរការ៖

```bash
jupyter notebook
```

ឬ

```bash
jupyterhub
```

វានឹងចាប់ផ្ដើម Jupyter instance ហើយ URL សម្រាប់ចូលប្រើវានឹងបង្ហាញក្នុងផ្ទាំងបន្ទាត់ពាក្យបញ្ជា។

នៅពេលអ្នកចូលទៅកាន់ URL អ្នកគួរឃើញគ្រោងមេរៀននៃវគ្គសិក្សា ហើយអាចចូលទៅកាន់ឯកសារ `*.ipynb` ណាមួយបាន។ ឧទាហរណ៍ `08-building-search-applications/python/oai-solution.ipynb`។

## 3. បន្ថែមសោ API របស់អ្នក

ការរក្សាសោ API របស់អ្នកឱ្យមានសុវត្ថិភាពគឺសំខាន់នៅពេលបង្កើតកម្មវិធីគ្រប់ប្រភេទ។ យើងណែនាំមិនឱ្យរក្សាទុកសោ API ណាមួយដោយផ្ទាល់ក្នុងកូដរបស់អ្នកទេ។ ការបញ្ចូលព័ត៌មានលម្អិតទាំងនោះទៅក្នុងឃ្លាំងកូដសាធារណៈអាចបង្កបញ្ហាសុវត្ថិភាព និងសូម្បីតែការចំណាយដែលមិនចង់បាន ប្រសិនបើតួអង្គអាក្រក់ប្រើប្រាស់វា។
នេះជាការណែនាំជាជំហានៗអំពីរបៀបបង្កើតឯកសារ `.env` សម្រាប់ Python និងបន្ថែមព័ត៌មានសម្ងាត់ Microsoft Foundry Models របស់អ្នក៖

> **ចំណាំ៖** ការណែនាំនេះប្រើ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)។ [មេរៀនទី 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ត្រូវការ Python 3.11+ និងប្រើការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Microsoft Entra ID ជំនួសឱ្យសោ API របស់ model; សូមអនុវត្តតាមការរៀបចំជាក់លាក់ក្នុងមេរៀននោះ។ ចង់ធ្វើការដោយមិនប្រើអ៊ីនធឺណិតទាំងស្រុងមែនទេ? សូមមើល [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)។

1. **ចូលទៅកាន់ថតគម្រោងរបស់អ្នក**៖ បើកស្ថានីយ ឬប្រអប់បញ្ចូលពាក្យបញ្ជា រួចចូលទៅកាន់ថតឫសរបស់គម្រោងដែលអ្នកចង់បង្កើតឯកសារ `.env`។

   ```bash
   cd path/to/your/project
   ```

2. **បង្កើតឯកសារ `.env`**៖ ប្រើកម្មវិធីកែសម្រួលអត្ថបទដែលអ្នកចូលចិត្តដើម្បីបង្កើតឯកសារថ្មីឈ្មោះ `.env`។ ប្រសិនបើអ្នកប្រើបន្ទាត់ពាក្យបញ្ជា អ្នកអាចប្រើ `touch` (លើប្រព័ន្ធផ្អែកលើ Unix) ឬ `echo` (លើ Windows)៖

   ប្រព័ន្ធផ្អែកលើ Unix៖

   ```bash
   touch .env
   ```

   Windows៖

   ```cmd
   echo . > .env
   ```

3. **កែសម្រួលឯកសារ `.env`**៖ បើកឯកសារ `.env` ក្នុងកម្មវិធីកែសម្រួលអត្ថបទ (ឧ. VS Code, Notepad++ ឬកម្មវិធីកែសម្រួលផ្សេងទៀត)។ បន្ថែមបន្ទាត់ខាងក្រោមទៅក្នុងឯកសារ ដោយជំនួសអត្ថបទកន្លែងដាក់ជាមួយ endpoint គម្រោង Microsoft Foundry និងសោ API ពិតប្រាកដរបស់អ្នក៖

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **រក្សាទុកឯកសារ**៖ រក្សាទុកការផ្លាស់ប្ដូរ ហើយបិទកម្មវិធីកែសម្រួលអត្ថបទ។

5. **ដំឡើង `python-dotenv`**៖ ប្រសិនបើអ្នកមិនទាន់បានដំឡើងទេ អ្នកត្រូវដំឡើងកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env` ចូលទៅក្នុងកម្មវិធី Python របស់អ្នក។ អ្នកអាចដំឡើងវាដោយប្រើ `pip`៖

   ```bash
   pip install python-dotenv
   ```

6. **ផ្ទុកអថេរបរិស្ថានក្នុងស្គ្រីប Python របស់អ្នក**៖ ក្នុងស្គ្រីប Python របស់អ្នក សូមប្រើកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env`៖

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

នោះជាការស្រេច! អ្នកបានបង្កើតឯកសារ `.env` ដោយជោគជ័យ បន្ថែមព័ត៌មានសម្ងាត់ Microsoft Foundry Models របស់អ្នក ហើយផ្ទុកពួកវាទៅក្នុងកម្មវិធី Python របស់អ្នក។

🔐 កុំដាក់ .env ទៅក្នុង commit ជាដាច់ខាត—វាមាននៅក្នុង .gitignore រួចហើយ។
សេចក្តីណែនាំពេញលេញសម្រាប់អ្នកផ្ដល់សេវា មាននៅក្នុង [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)។

## 4. តើត្រូវធ្វើអ្វីបន្ទាប់?

| ខ្ញុំចង់…          | ចូលទៅ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ចាប់ផ្ដើមមេរៀនទី 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| រៀបចំអ្នកផ្ដល់សេវា LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ជួបអ្នកសិក្សាផ្សេងទៀត | [ចូលរួម Discord របស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. ដោះស្រាយបញ្ហា

| រោគសញ្ញា                                   | ដំណោះស្រាយ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | បន្ថែម Python ទៅក្នុង PATH ឬបើកស្ថានីយឡើងវិញក្រោយដំឡើង            |
| `pip` មិនអាចបង្កើត wheels បាន (Windows)       | `pip install --upgrade pip setuptools wheel` រួចព្យាយាមម្ដងទៀត។        |
| `ModuleNotFoundError: dotenv`             | ដំណើរការ `pip install -r requirements.txt` (env មិនត្រូវបានដំឡើងទេ)។   |
| ការបង្កើត Docker បរាជ័យ *អស់ទំហំផ្ទុក*        | Docker Desktop ▸ *Settings* ▸ *Resources* → បង្កើនទំហំថាស។ |
| VS Code បន្តស្នើឱ្យបើកឡើងវិញ         | អ្នកប្រហែលជាបានបើកជម្រើសទាំងពីរ; ជ្រើសរើសមួយ (venv **ឬ** container)|
| កំហុស OpenAI 401 / 429                   | ពិនិត្យតម្លៃ `OPENAI_API_KEY` / ដែនកំណត់អត្រាសំណើ។             |
| កំហុសពេលប្រើ Conda                        | ដំឡើងបណ្ណាល័យ Microsoft AI ដោយប្រើ `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->