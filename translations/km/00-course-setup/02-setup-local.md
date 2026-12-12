# ការរៀបចំក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន 🖥️

**ប្រើមគ្គុទ្ទេសក៍នេះ ប្រសិនបើអ្នកចង់ដំណើរការអ្វីៗទាំងអស់លើកុំព្យូទ័រយួរដៃរបស់អ្នកផ្ទាល់.**   
អ្នកមានជម្រើសពីរ៖ **(A) Python ដើម និង virtual-env** ឬ **(B) VS Code Dev Container ជាមួយ Docker**.  
ជ្រើសរើសជម្រើសណាដែលងាយស្រួលសម្រាប់អ្នក—ទាំងពីរនាំទៅកាន់មេរៀនដូចគ្នា។

## ១. តម្រូវការជាមុន

| ឧបករណ៍               | កំណែ / កំណត់ចំណាំ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ណែនាំឱ្យប្រើ; អប្បបរមា Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) សម្រាប់ឧទាហរណ៍ TypeScript ក្នុងមេរៀនទី 6-9 និង 11 |
| **Git**            | ចុងក្រោយបំផុត (មានមកជាមួយ Xcode / Git សម្រាប់ Windows / កម្មវិធីគ្រប់គ្រងកញ្ចប់ Linux)                   |
| **VS Code**        | មិនចាំបាច់ទេ ប៉ុន្តែណែនាំឱ្យប្រើ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *តែប៉ុណ្ណោះ* សម្រាប់ជម្រើស B។ ដំឡើងដោយឥតគិតថ្លៃ៖ <https://docs.docker.com/desktop/>                |

> 💡 **គន្លឹះ** – ផ្ទៀងផ្ទាត់ឧបករណ៍ក្នុងស្ថានីយ៖  
> `python --version`, `git --version`, `docker --version`, `code --version`  

សម្រាប់ឧទាហរណ៍ TypeScript សូមពិនិត្យ `node --version` មុនពេលដំឡើងភាពអាស្រ័យ។ ក្នុងថតឧទាហរណ៍នីមួយៗ សូមដំណើរការ `npm ci`, `npm run build`, និង `npm start`. សូមរក្សាកម្មវិធីចងក្រង TypeScript 5 ដែលមានមកជាមួយ៖ ឧទាហរណ៍ទាំងនេះប្រើ `ts-node`, ដែលត្រូវការមុខងារ API របស់កម្មវិធីចងក្រងដែល TypeScript 7 មិនមាន។

Python 3.14 ទទួលបានការកែបញ្ហា និងការកែសម្រួលសុវត្ថិភាពពីគម្រោង Python។ Python
3.12 និង 3.13 នៅតែទទួលបានការកែសម្រួលសុវត្ថិភាព ប៉ុន្តែមិនមែនជាចំណុចចាប់ផ្តើមដែលណែនាំទេ
សម្រាប់បរិស្ថានថ្មី។ សូមពិនិត្យ [ស្ថានភាពកំណែ Python](https://devguide.python.org/versions/)
នៅពេលជ្រើសរើស interpreter។

ចាប់ផ្តើមជាមួយកំណែដែលបានណែនាំ ជាជាងសន្មត់ថាកំណែ Python ថ្មីជាងនេះ
មានកញ្ចប់សម្រាប់គ្រប់មេរៀន។ ជាពិសេស បណ្ណាល័យ FAISS ដែលប្រើក្នុងមេរៀនទី 20
ត្រូវការកំណែបង្កើតសម្រាប់កំណែ Python និងប្រព័ន្ធប្រតិបត្តិការរបស់អ្នក។

## ២. ជម្រើស A – Python ដើម (លឿនបំផុត)

### ជំហានទី 1 ក្លូនឃ្លាំងនេះ

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ជំហានទី 2 បង្កើត និងធ្វើឱ្យបរិស្ថាននិម្មិតសកម្ម

ដំបូង សូមដំណើរការ `python --version` ដើម្បីពិនិត្យមើលថាស្ថានីយរបស់អ្នកប្រើ interpreter ណា។
ប្រសិនបើអ្នកកំពុងធ្វើបច្ចុប្បន្នភាពបរិស្ថានដែលមានស្រាប់ សូមបង្កើតបរិស្ថានថ្មីដោយប្រើការដំឡើង
Python ថ្មី ជាជាងចម្លងបរិស្ថានចាស់។ បរិស្ថាននិម្មិត
ជួយរក្សាកញ្ចប់របស់វគ្គសិក្សានេះដាច់ដោយឡែកពីគម្រោងផ្សេងៗ។

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ឥឡូវនេះ ប្រអប់បញ្ចូលគួរតែចាប់ផ្តើមដោយ (.venv)—មានន័យថាអ្នកកំពុងស្ថិតនៅក្នុងបរិស្ថាននោះ។

### ជំហានទី 3 ដំឡើងភាពអាស្រ័យ

```bash
python -m pip install -r requirements.txt
python -m pip check
```

ប្រសិនបើមេរៀនណាមួយមានឯកសារ `requirements.txt`ផ្ទាល់ខ្លួន សូមបង្កើតបរិស្ថាននិម្មិតដាច់ដោយឡែក
សម្រាប់មេរៀននោះ ហើយដំឡើងឯកសារនោះជំនួសវិញ។ វាជួយរក្សាកំណែ SDK របស់វាឱ្យនៅជាមួយគ្នា;
ឧទាហរណ៍ មេរៀនទី 17 ប្រើបណ្ដុំ Agent Framework ដែលបានកំណែកំណែដាច់ដោយឡែក។

រំលងទៅផ្នែកទី 3 អំពី [សោ API](#3-add-your-api-keys)

## ២. ជម្រើស B – VS Code Dev Container (Docker)

យើងបានរៀបចំឃ្លាំង និងវគ្គសិក្សានេះជាមួយ [កុងតឺន័រអភិវឌ្ឍន៍](https://containers.dev?WT.mc_id=academic-105485-koreyst) ដែលមានឧបករណ៍ .NET, Node.js និង Java របស់រូបភាព Universal ព្រមទាំងជ្រើសរើស Python 3.14.11។ ការកំណត់រចនាសម្ព័ន្ធស្ថិតនៅក្នុង `.devcontainer/devcontainer.json`។ នៅពេលបើក notebook សូមជ្រើសរើសខឺណែល **Python (វគ្គសិក្សា GenAI)** .

>**ហេតុអ្វីគួរជ្រើសរើសវា?**
>បរិស្ថានដូចគ្នាបេះបិទនឹង Codespaces; គ្មានភាពខុសគ្នានៃភាពអាស្រ័យ។

### ជំហានទី 0 ដំឡើងកម្មវិធីបន្ថែម

Docker Desktop – បញ្ជាក់ថា ```docker --version``` ដំណើរការបាន។
ផ្នែកបន្ថែម VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### ជំហានទី 1 បើកឃ្លាំងក្នុង VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code រកឃើញ .devcontainer/ ហើយបង្ហាញប្រអប់សួរ។

### ជំហានទី 2 បើកឡើងវិញក្នុងកុងតឺន័រ

ចុច “Reopen in Container”។ ការបង្កើតដំបូងអាចចំណាយពេលច្រើននាទី ខណៈពេល Python និងកញ្ចប់វគ្គសិក្សាកំពុងដំឡើង។
នៅពេលប្រអប់បញ្ចូលក្នុងស្ថានីយបង្ហាញឡើង អ្នកស្ថិតនៅក្នុងកុងតឺន័រហើយ។

## ២. ជម្រើស C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) គឺជាកម្មវិធីដំឡើងទំហំស្រាល សម្រាប់ដំឡើង [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python និងកញ្ចប់មួយចំនួន។
Conda ផ្ទាល់ជាកម្មវិធីគ្រប់គ្រងកញ្ចប់ ដែលធ្វើឱ្យការរៀបចំ និងប្តូររវាងបរិស្ថាន Python ផ្សេងៗ [**និងកញ្ចប់**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) មានភាពងាយស្រួល។ វាក៏មានប្រយោជន៍សម្រាប់ដំឡើងកញ្ចប់ដែលមិនមានតាមរយៈ `pip`.

### ជំហានទី 0 ដំឡើង Miniconda

អនុវត្តតាម [មគ្គុទ្ទេសក៍ដំឡើង MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ដើម្បីរៀបចំវា។

```bash
conda --version
```

### ជំហានទី 1 បង្កើតបរិស្ថាននិម្មិត

ប្រើឯកសារ `.devcontainer/environment.yml` ដែលបានផ្តល់ឱ្យ ពីថតដើមរបស់ឃ្លាំង។

### ជំហានទី 2 បំពេញឯកសារបរិស្ថានរបស់អ្នក

ឯកសារនេះជ្រើសរើសកំណែបំណះ Python 3.14 ចុងក្រោយបំផុតដែលមាននៅក្នុង channel `defaults`
របស់ Conda។ កញ្ចប់ Conda អាចចេញផ្សាយយឺតជាងកំណែ Python.org; ប្រើជម្រើស A
ប្រសិនបើអ្នកត្រូវការប្រើ interpreter Python 3.14.11 ភ្លាមៗ។

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ជំហានទី 3 បង្កើតបរិស្ថាន Conda របស់អ្នក

ដំណើរការពាក្យបញ្ជាខាងក្រោមក្នុងបន្ទាត់ពាក្យបញ្ជា/ស្ថានីយ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

យោងទៅ [មគ្គុទ្ទេសក៍បរិស្ថាន Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកជួបបញ្ហាណាមួយ។

## ២ ជម្រើស D – Jupyter បែបបុរាណ / Jupyter Lab (ក្នុងកម្មវិធីរុករករបស់អ្នក)

> **តើនេះសម្រាប់អ្នកណា?**  
> អ្នកដែលចូលចិត្តចំណុចប្រទាក់ Jupyter បែបបុរាណ ឬចង់ដំណើរការ notebook ដោយមិនប្រើ VS Code។  

### ជំហានទី 1 ធានាថាបានដំឡើង Jupyter

ដើម្បីចាប់ផ្តើម Jupyter ក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន សូមចូលទៅកាន់ស្ថានីយ/បន្ទាត់ពាក្យបញ្ជា រុករកទៅកាន់ថតវគ្គសិក្សា ហើយប្រតិបត្តិ៖

```bash
jupyter notebook
```

ឬ

```bash
jupyterhub
```

វានឹងចាប់ផ្តើម Jupyter ហើយ URL សម្រាប់ចូលប្រើនឹងបង្ហាញក្នុងបង្អួចបន្ទាត់ពាក្យបញ្ជា។

នៅពេលអ្នកចូលប្រើ URL នោះ អ្នកគួរតែឃើញគ្រោងវគ្គសិក្សា ហើយអាចរុករកទៅកាន់ `*.ipynb` ឯកសារណាមួយ។ ឧទាហរណ៍ `08-building-search-applications/python/oai-solution.ipynb`.

## ៣. បន្ថែមសោ API របស់អ្នក

ការរក្សាសោ API របស់អ្នកឱ្យមានសុវត្ថិភាពគឺសំខាន់ នៅពេលបង្កើតកម្មវិធីគ្រប់ប្រភេទ។ យើងសូមណែនាំកុំឱ្យរក្សាទុកសោ API ណាមួយផ្ទាល់ក្នុងកូដរបស់អ្នក។ ការដាក់ព័ត៌មានលម្អិតទាំងនេះទៅក្នុងឃ្លាំងសាធារណៈអាចបង្កបញ្ហាសុវត្ថិភាព និងអាចបណ្តាលឱ្យមានការចំណាយដែលមិនចង់បាន ប្រសិនបើអ្នកប្រព្រឹត្តអាក្រក់យកទៅប្រើ។
នេះជាមគ្គុទ្ទេសក៍ជាជំហានៗអំពីរបៀបបង្កើតឯកសារ `.env` សម្រាប់ Python និងបន្ថែមព័ត៌មានសម្គាល់របស់ Microsoft Foundry Models របស់អ្នក៖

> **ចំណាំ:** មគ្គុទ្ទេសក៍នេះប្រើ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [មេរៀនទី 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ប្រើអប្បបរមា Python ដូចគ្នា និងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Microsoft Entra ID ជំនួសឱ្យសោ API របស់ម៉ូដែល; សូមអនុវត្តតាមការរៀបចំជាក់លាក់ក្នុងមេរៀននោះ។ ចង់ធ្វើការដោយគ្មានអ៊ីនធឺណិតទាំងស្រុងមែនទេ? សូមមើល [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **ចូលទៅកាន់ថតគម្រោងរបស់អ្នក**: បើកស្ថានីយ ឬប្រអប់បញ្ចូលពាក្យបញ្ជា ហើយចូលទៅកាន់ថតដើមរបស់គម្រោង ដែលអ្នកចង់បង្កើតឯកសារ `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **បង្កើតឯកសារ `.env` ឯកសារ**: ប្រើកម្មវិធីកែសម្រួលអត្ថបទដែលអ្នកចូលចិត្ត ដើម្បីបង្កើតឯកសារថ្មីមួយដែលមានឈ្មោះ `.env`. ប្រសិនបើអ្នកកំពុងប្រើបន្ទាត់ពាក្យបញ្ជា អ្នកអាចប្រើ `touch` (លើប្រព័ន្ធដែលមានមូលដ្ឋានលើ Unix) ឬ `echo` (លើ Windows):

   ប្រព័ន្ធដែលមានមូលដ្ឋានលើ Unix៖

   ```bash
   touch .env
   ```

   Windows៖

   ```cmd
   echo . > .env
   ```

3. **កែសម្រួលឯកសារ `.env` ឯកសារ**: បើកឯកសារ `.env` ក្នុងកម្មវិធីកែសម្រួលអត្ថបទ (ឧ. VS Code, Notepad++ ឬកម្មវិធីកែសម្រួលផ្សេងទៀត). បន្ថែមបន្ទាត់ខាងក្រោមទៅក្នុងឯកសារ ដោយជំនួសកន្លែងដាក់តម្លៃជំនួសទាំងនោះដោយ endpoint និងសោ API នៃគម្រោង Microsoft Foundry ពិតប្រាកដរបស់អ្នក៖

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **រក្សាទុកឯកសារ**: រក្សាទុកការផ្លាស់ប្តូរ ហើយបិទកម្មវិធីកែសម្រួលអត្ថបទ។

5. **ដំឡើង `python-dotenv`**: ប្រសិនបើអ្នកមិនទាន់បានធ្វើទេ អ្នកត្រូវដំឡើងកញ្ចប់ `python-dotenv` ដើម្បីផ្ទុកអថេរបរិស្ថានពីឯកសារ `.env` ចូលក្នុងកម្មវិធី Python របស់អ្នក។ អ្នកអាចដំឡើងវាដោយប្រើ `pip`:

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

ប៉ុណ្ណឹងហើយ! អ្នកបានបង្កើតឯកសារ `.env` ដោយជោគជ័យ បន្ថែមព័ត៌មានសម្គាល់ Microsoft Foundry Models របស់អ្នក និងផ្ទុកវាចូលក្នុងកម្មវិធី Python របស់អ្នក។

🔐 កុំដាក់ .env ក្នុងឃ្លាំងជាដាច់ខាត—វាមាននៅក្នុង .gitignore រួចហើយ។
សេចក្តីណែនាំពេញលេញសម្រាប់អ្នកផ្តល់សេវាមាននៅក្នុង [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ៤. តើត្រូវធ្វើអ្វីបន្ទាប់?

| ខ្ញុំចង់…          | ទៅកាន់…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ចាប់ផ្តើមមេរៀនទី 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| រៀបចំអ្នកផ្តល់សេវា LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| ជួបអ្នកសិក្សាផ្សេងទៀត | [ចូលរួម Discord របស់យើង](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ៥. ការដោះស្រាយបញ្ហា

| រោគសញ្ញា                                   | ដំណោះស្រាយ                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | បន្ថែម Python ទៅ PATH ឬបើកស្ថានីយឡើងវិញបន្ទាប់ពីដំឡើង            |
| `pip` មិនអាចបង្កើត wheels បាន (Windows)       | `pip install --upgrade pip setuptools wheel` បន្ទាប់មកសាកម្តងទៀត។        |
| `ModuleNotFoundError: dotenv`             | ដំណើរការ `pip install -r requirements.txt` (មិនបានដំឡើង env).   |
| ការបង្កើត Docker បរាជ័យ *គ្មានទំហំទំនេរទៀតទេ*        | Docker Desktop ▸ *ការកំណត់* ▸ *ធនធាន* → បង្កើនទំហំថាស។ |
| VS Code បន្តស្នើឱ្យបើកឡើងវិញ         | អ្នកអាចកំពុងបើកជម្រើសទាំងពីរ; ជ្រើសរើសមួយ (venv **ឬ** កុងតឺន័រ)|
| OpenAI 401 / កំហុស 429                   | ពិនិត្យ `OPENAI_API_KEY` តម្លៃ / ដែនកំណត់អត្រាសំណើ។             |
| Conda រកមិនឃើញកំណែ Python ដែលបានស្នើសុំ    | ពិនិត្យកំណែដែលមានក្នុង channel ដែលបានជ្រើសរើស ឬប្រើជម្រើស A សម្រាប់កំណែចេញផ្សាយរបស់ Python.org។ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->