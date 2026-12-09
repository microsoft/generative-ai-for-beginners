# പ്രാദേശിക സജ്ജീകരണം 🖥️

**എല്ലാം സ്വന്തം ലാപ്‌ടോപ്പിൽ പ്രവർത്തിപ്പിക്കാനാണ് നിങ്ങൾക്ക് താൽപ്പര്യമെങ്കിൽ ഈ ഗൈഡ് ഉപയോഗിക്കുക.**   
നിങ്ങൾക്ക് രണ്ട് വഴികളുണ്ട്: **(A) നേറ്റീവ് Python + virtual-env** അല്ലെങ്കിൽ **(B) Docker ഉപയോഗിച്ചുള്ള VS Code Dev Container**.  
നിങ്ങൾക്ക് എളുപ്പമെന്ന് തോന്നുന്ന വഴി തിരഞ്ഞെടുക്കുക—രണ്ടിലൂടെയും ഒരേ പാഠങ്ങളിലേക്കാണ് എത്തുക.

## 1. മുൻവ്യവസ്ഥകൾ

| ഉപകരണം               | പതിപ്പ് / കുറിപ്പുകൾ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (ഇവിടെ നിന്ന് നേടുക <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) പാഠങ്ങൾ 6–9, 11 എന്നിവയിലെ TypeScript സാമ്പിളുകൾക്ക് |
| **Git**            | ഏറ്റവും പുതിയത് (Xcode-നൊപ്പം ലഭിക്കും / Windows-നുള്ള Git / Linux പാക്കേജ് മാനേജർ)                   |
| **VS Code**        | ഐച്ഛികം, എന്നാൽ ശുപാർശ ചെയ്യുന്നു <https://code.visualstudio.com>                             |
| **Docker Desktop** | *മാത്രം* ഓപ്ഷൻ B-യ്ക്ക്. സൗജന്യമായി ഇൻസ്റ്റാൾ ചെയ്യാം: <https://docs.docker.com/desktop/>                |

> 💡 **നുറുങ്ങ്** – ടെർമിനലിൽ ഉപകരണങ്ങൾ പരിശോധിക്കുക:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript സാമ്പിളുകൾക്കായി, പരിശോധിക്കുക `node --version` ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യുന്നതിന് മുമ്പ്. ഓരോ സാമ്പിൾ ഡയറക്ടറിയിലും പ്രവർത്തിപ്പിക്കുക `npm ci`, `npm run build`, കൂടാതെ `npm start`. ഉൾപ്പെടുത്തിയിരിക്കുന്ന TypeScript 5 കമ്പൈലർ തന്നെ ഉപയോഗിക്കുക: സാമ്പിളുകൾ ഉപയോഗിക്കുന്നത് `ts-node`ആണ്; ഇതിന് TypeScript 7 നൽകാത്ത ഒരു കമ്പൈലർ API ആവശ്യമാണ്.

## 2. ഓപ്ഷൻ A – നേറ്റീവ് Python (ഏറ്റവും വേഗത്തിലുള്ളത്)

### ഘട്ടം 1 ഈ റിപ്പോ ക്ലോൺ ചെയ്യുക

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ഘട്ടം 2 ഒരു virtual environment സൃഷ്ടിച്ച് സജീവമാക്കുക

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ പ്രോംപ്റ്റ് ഇപ്പോൾ ഇതോടെ തുടങ്ങണം (.venv)—അതിനർത്ഥം നിങ്ങൾ env-നുള്ളിലാണ് എന്നാണ്.

### ഘട്ടം 3 ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യുക

```bash
pip install -r requirements.txt
```

API കീകളെക്കുറിച്ചുള്ള വിഭാഗം 3-ലേക്ക് പോകുക [API കീകൾ](#3-add-your-api-keys)

## 2. ഓപ്ഷൻ B – VS Code Dev Container (Docker)

ഈ റിപ്പോയും കോഴ്‌സും ഞങ്ങൾ സജ്ജീകരിച്ചത് ഒരു [ഡെവലപ്‌മെന്റ് കണ്ടെയ്‌നർ](https://containers.dev?WT.mc_id=academic-105485-koreyst) ഉപയോഗിച്ചാണ്. Python3, .NET, Node.js, Java എന്നിവയുടെ ഡെവലപ്‌മെന്റിന് പിന്തുണ നൽകാൻ കഴിയുന്ന യൂണിവേഴ്‌സൽ റൺടൈം ഇതിലുണ്ട്. ഇതുമായി ബന്ധപ്പെട്ട കോൺഫിഗറേഷൻ നിർവചിച്ചിരിക്കുന്നത് ഈ റിപ്പോയുടെ റൂട്ടിലുള്ള `devcontainer.json` ഫയലിലാണ്, അത് `.devcontainer/` ഫോൾഡറിലാണ്.

>**ഇത് തിരഞ്ഞെടുക്കുന്നതെന്തിന്?**
>Codespaces-ലേതിന് സമാനമായ പരിതസ്ഥിതി; ഡിപെൻഡൻസികളിൽ വ്യതിയാനമില്ല.

### ഘട്ടം 0 ആവശ്യമായ അധിക ഘടകങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്യുക

Docker Desktop – ഇത് പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ```docker --version``` ഉറപ്പാക്കുക.
VS Code Remote – Containers എക്സ്റ്റൻഷൻ (ID: ms-vscode-remote.remote-containers).

### ഘട്ടം 1 റിപ്പോ VS Code-ൽ തുറക്കുക

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer കണ്ടെത്തി/ ഒരു പ്രോംപ്റ്റ് കാണിക്കും.

### ഘട്ടം 2 കണ്ടെയ്‌നറിൽ വീണ്ടും തുറക്കുക

“Reopen in Container” ക്ലിക്കുചെയ്യുക. Docker ഇമേജ് നിർമ്മിക്കും (ആദ്യ തവണ ഏകദേശം 3 മിനിറ്റ്).
ടെർമിനൽ പ്രോംപ്റ്റ് കാണുമ്പോൾ, നിങ്ങൾ കണ്ടെയ്‌നറിനുള്ളിലായിരിക്കും.

## 2. ഓപ്ഷൻ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ഇൻസ്റ്റാൾ ചെയ്യുന്നതിനുള്ള ഭാരം കുറഞ്ഞ ഇൻസ്റ്റാളറാണ് [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, കൂടാതെ ഏതാനും പാക്കേജുകളും.
Conda ഒരു പാക്കേജ് മാനേജറാണ്. വ്യത്യസ്ത Python [**വെർച്വൽ എൻവയോൺമെന്റുകൾ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) തമ്മിൽ മാറുന്നതും അവ സജ്ജീകരിക്കുന്നതും എളുപ്പമാക്കുന്നതിനൊപ്പം, ലഭ്യമല്ലാത്ത പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യാനും ഇത് സഹായിക്കുന്നു `pip`.

### ഘട്ടം 0 Miniconda ഇൻസ്റ്റാൾ ചെയ്യുക

ഇത് സജ്ജീകരിക്കാൻ [MiniConda ഇൻസ്റ്റാളേഷൻ ഗൈഡ്](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) പിന്തുടരുക.

```bash
conda --version
```

### ഘട്ടം 1 ഒരു വെർച്വൽ എൻവയോൺമെന്റ് സൃഷ്ടിക്കുക

ഒരു പുതിയ എൻവയോൺമെന്റ് ഫയൽ സൃഷ്ടിക്കുക (*environment.yml*)നിങ്ങൾ Codespaces ഉപയോഗിച്ചാണ് പിന്തുടരുന്നതെങ്കിൽ, ഇത് `.devcontainer` ഡയറക്ടറിയിൽ സൃഷ്ടിക്കുക, അങ്ങനെ `.devcontainer/environment.yml`.

### ഘട്ടം 2 എൻവയോൺമെന്റ് ഫയലിൽ വിവരങ്ങൾ ചേർക്കുക

ഇനിപ്പറയുന്ന കോഡ് സ്നിപ്പറ്റ് നിങ്ങളുടെ  `environment.yml`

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

### ഘട്ടം 3 നിങ്ങളുടെ Conda എൻവയോൺമെന്റ് സൃഷ്ടിക്കുക

താഴെയുള്ള കമാൻഡുകൾ നിങ്ങളുടെ കമാൻഡ് ലൈനിലെ/ടെർമിനലിൽ പ്രവർത്തിപ്പിക്കുക

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

എന്തെങ്കിലും പ്രശ്നങ്ങൾ നേരിട്ടാൽ [Conda എൻവയോൺമെന്റുകളുടെ ഗൈഡ്](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) കാണുക.

## 2. ഓപ്ഷൻ D – ക്ലാസിക് Jupyter / Jupyter Lab (നിങ്ങളുടെ ബ്രൗസറിൽ)

> **ആർക്കാണ് ഇത് അനുയോജ്യം?**  
> ക്ലാസിക് Jupyter ഇന്റർഫേസ് ഇഷ്ടപ്പെടുന്നവർക്കോ VS Code ഇല്ലാതെ നോട്ട്ബുക്കുകൾ പ്രവർത്തിപ്പിക്കാൻ ആഗ്രഹിക്കുന്നവർക്കോ.  

### ഘട്ടം 1 Jupyter ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക

Jupyter പ്രാദേശികമായി ആരംഭിക്കാൻ, ടെർമിനൽ/കമാൻഡ് ലൈനിൽ തുറന്ന് കോഴ്‌സ് ഡയറക്ടറിയിലേക്ക് പോയി താഴെപ്പറയുന്നത് പ്രവർത്തിപ്പിക്കുക:

```bash
jupyter notebook
```

അല്ലെങ്കിൽ

```bash
jupyterhub
```

ഇത് ഒരു Jupyter ഇൻസ്റ്റൻസ് ആരംഭിക്കുകയും അത് ആക്‌സസ് ചെയ്യാനുള്ള URL കമാൻഡ് ലൈൻ വിൻഡോയിൽ കാണിക്കുകയും ചെയ്യും.

URL ആക്‌സസ് ചെയ്താൽ, നിങ്ങൾക്ക് കോഴ്‌സിന്റെ രൂപരേഖ കാണാനും ഏതെങ്കിലും `*.ipynb` ഫയലിലേക്ക് പോകാനും കഴിയും. ഉദാഹരണത്തിന്, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. നിങ്ങളുടെ API കീകൾ ചേർക്കുക

ഏത് തരത്തിലുള്ള ആപ്ലിക്കേഷനും നിർമ്മിക്കുമ്പോൾ API കീകൾ സുരക്ഷിതമായി സൂക്ഷിക്കുന്നത് പ്രധാനമാണ്. API കീകൾ നേരിട്ട് നിങ്ങളുടെ കോഡിൽ സൂക്ഷിക്കരുതെന്ന് ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നു. ഈ വിവരങ്ങൾ ഒരു പൊതു റിപ്പോസിറ്ററിയിൽ കമ്മിറ്റ് ചെയ്യുന്നത് സുരക്ഷാ പ്രശ്നങ്ങൾക്കും, മോശം ഉദ്ദേശ്യത്തോടെ ആരെങ്കിലും ഉപയോഗിച്ചാൽ അനാവശ്യ ചെലവുകൾക്കും കാരണമാകാം.
ഒരു `.env` ഫയൽ സൃഷ്ടിച്ച് അതിൽ നിങ്ങളുടെ Microsoft Foundry Models ക്രെഡൻഷ്യലുകൾ ചേർക്കുന്നതെങ്ങനെ എന്നതിന്റെ ഘട്ടംഘട്ടമായുള്ള ഗൈഡ് ഇതാ:

> **കുറിപ്പ്:** ഈ ഗൈഡിൽ ഉപയോഗിക്കുന്നത് [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [പാഠം 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) Python 3.11+ ആവശ്യമാണ്; മോഡൽ API കീകൾക്ക് പകരം Microsoft Entra ID ഓതന്റിക്കേഷൻ ഉപയോഗിക്കുന്നു. അതിനുള്ള സജ്ജീകരണത്തിന് ആ പാഠത്തിലെ നിർദ്ദേശങ്ങൾ പിന്തുടരുക. പൂർണ്ണമായും ഓഫ്‌ലൈനായി പ്രവർത്തിക്കണോ? കാണുക [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **നിങ്ങളുടെ പ്രോജക്റ്റ് ഡയറക്ടറിയിലേക്ക് പോകുക**: നിങ്ങൾ `.env` ഫയൽ സൃഷ്ടിക്കാൻ ഉദ്ദേശിക്കുന്ന നിങ്ങളുടെ പ്രോജക്റ്റിന്റെ റൂട്ട് ഡയറക്ടറിയിലേക്ക് ടെർമിനലിലോ കമാൻഡ് പ്രോംപ്റ്റിലോ പോയി തുറക്കുക.

   ```bash
   cd path/to/your/project
   ```

2. **ഫയൽ സൃഷ്ടിക്കുക `.env` ഫയൽ**: നിങ്ങൾക്ക് ഇഷ്ടമുള്ള ടെക്സ്റ്റ് എഡിറ്റർ ഉപയോഗിച്ച് പേരുള്ള ഒരു പുതിയ ഫയൽ സൃഷ്ടിക്കുക `.env`. കമാൻഡ് ലൈൻ ഉപയോഗിക്കുന്നുവെങ്കിൽ, നിങ്ങൾക്ക് ഇത് ഉപയോഗിക്കാം `touch` (Unix-അധിഷ്ഠിത സിസ്റ്റങ്ങളിൽ) അല്ലെങ്കിൽ `echo` (Windows-ൽ):

   Unix-അധിഷ്ഠിത സിസ്റ്റങ്ങൾ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ഫയൽ എഡിറ്റ് ചെയ്യുക `.env` ഫയൽ**: ഫയൽ തുറക്കുക `.env` ഒരു ടെക്സ്റ്റ് എഡിറ്ററിൽ (ഉദാ. VS Code, Notepad++, അല്ലെങ്കിൽ മറ്റേതെങ്കിലും എഡിറ്റർ). പ്ലേസ്‌ഹോൾഡറുകൾക്ക് പകരം നിങ്ങളുടെ യഥാർത്ഥ Microsoft Foundry പ്രോജക്റ്റ് എൻഡ്‌പോയിന്റും API കീയും നൽകി, താഴെപ്പറയുന്ന വരികൾ ഫയലിൽ ചേർക്കുക:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ഫയൽ സേവ് ചെയ്യുക**: മാറ്റങ്ങൾ സേവ് ചെയ്ത് ടെക്സ്റ്റ് എഡിറ്റർ അടയ്ക്കുക.

5. **ഇൻസ്റ്റാൾ ചെയ്യുക `python-dotenv`**: ഇതുവരെ ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ലെങ്കിൽ, `python-dotenv` പാക്കേജ് ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതുണ്ട്. പരിസ്ഥിതി വേരിയബിളുകൾ `.env` ഫയലിൽ നിന്ന് നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക് ലോഡ് ചെയ്യാൻ ഈ പാക്കേജ് സഹായിക്കും. ഇത് ഇൻസ്റ്റാൾ ചെയ്യാൻ ഉപയോഗിക്കുക `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ പരിസ്ഥിതി വേരിയബിളുകൾ ലോഡ് ചെയ്യുക**: നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ, `python-dotenv` പാക്കേജ് ഉപയോഗിച്ച് പരിസ്ഥിതി വേരിയബിളുകൾ `.env` ഫയലിൽ നിന്ന് ലോഡ് ചെയ്യുക:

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

അത്രയേ ഉള്ളൂ! നിങ്ങൾ വിജയകരമായി ഒരു `.env` ഫയൽ സൃഷ്ടിക്കുകയും അതിൽ നിങ്ങളുടെ Microsoft Foundry Models ക്രെഡൻഷ്യലുകൾ ചേർക്കുകയും അവ നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക് ലോഡ് ചെയ്യുകയും ചെയ്തു.

🔐 .env ഒരിക്കലും കമ്മിറ്റ് ചെയ്യരുത്—ഇത് ഇതിനകം .gitignore-ൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്.
പൂർണ്ണമായ പ്രൊവൈഡർ നിർദ്ദേശങ്ങൾ ഇവിടെ ലഭ്യമാണ് [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ഇനി എന്ത്?

| എനിക്ക് ചെയ്യേണ്ടത്…          | പോകേണ്ടത്…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| പാഠം 1 ആരംഭിക്കുക      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ഒരു LLM പ്രൊവൈഡർ സജ്ജീകരിക്കുക | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുക | [ഞങ്ങളുടെ Discord-ൽ ചേരുക](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. പ്രശ്നപരിഹാരം

| ലക്ഷണം                                   | പരിഹാരം                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python-നെ PATH-ലേക്ക് ചേർക്കുക, അല്ലെങ്കിൽ ഇൻസ്റ്റാൾ ചെയ്ത ശേഷം ടെർമിനൽ വീണ്ടും തുറക്കുക            |
| `pip` wheels നിർമ്മിക്കാനാകുന്നില്ല (Windows)       | `pip install --upgrade pip setuptools wheel` തുടർന്ന് വീണ്ടും ശ്രമിക്കുക.        |
| `ModuleNotFoundError: dotenv`             | പ്രവർത്തിപ്പിക്കുക `pip install -r requirements.txt` (env ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ല).   |
| Docker ബിൽഡ് പരാജയപ്പെടുന്നു *സ്ഥലം ശേഷിക്കുന്നില്ല*        | Docker Desktop ▸ *ക്രമീകരണങ്ങൾ* ▸ *വിഭവങ്ങൾ* → ഡിസ്ക് വലുപ്പം കൂട്ടുക. |
| VS Code വീണ്ടും തുറക്കാൻ തുടർച്ചയായി ആവശ്യപ്പെടുന്നു         | രണ്ട് ഓപ്ഷനുകളും സജീവമായിരിക്കാം; ഒന്ന് തിരഞ്ഞെടുക്കുക (venv **അല്ലെങ്കിൽ** കണ്ടെയ്‌നർ)|
| OpenAI 401 പിശക് / 429 പിശകുകൾ                   | പരിശോധിക്കുക `OPENAI_API_KEY` മൂല്യം / അഭ്യർത്ഥനാ നിരക്ക് പരിധികൾ.             |
| Conda ഉപയോഗിക്കുമ്പോഴുള്ള പിശകുകൾ                        | Microsoft AI ലൈബ്രറികൾ ഇൻസ്റ്റാൾ ചെയ്യുക, ഇതുപയോഗിച്ച് `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->