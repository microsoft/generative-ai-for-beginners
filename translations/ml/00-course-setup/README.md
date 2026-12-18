# ഈ കോഴ്‌സിന്റെ തുടക്കം

ഈ കോഴ്‌സ് ആരംഭിക്കുന്നതിൽ ഞങ്ങൾക്ക് ഏറെ ആവേശമുണ്ട്. ജനറേറ്റീവ് AI ഉപയോഗിച്ച് നിർമ്മിക്കാൻ നിങ്ങൾക്ക് എന്തെല്ലാം പ്രചോദനം ലഭിക്കുമെന്ന് കാണാനും ഞങ്ങൾ ആകാംക്ഷയോടെ കാത്തിരിക്കുന്നു!

നിങ്ങളുടെ വിജയം ഉറപ്പാക്കാൻ, സജ്ജീകരണ ഘട്ടങ്ങൾ, സാങ്കേതിക ആവശ്യകതകൾ, ആവശ്യമെങ്കിൽ സഹായം എവിടെ നിന്ന് ലഭിക്കുമെന്നത് എന്നിവ ഈ പേജിൽ വിശദീകരിക്കുന്നു.

## സജ്ജീകരണ ഘട്ടങ്ങൾ

ഈ കോഴ്‌സ് ആരംഭിക്കാൻ, നിങ്ങൾ താഴെപ്പറയുന്ന ഘട്ടങ്ങൾ പൂർത്തിയാക്കണം.

### 1. ഈ Repo Fork ചെയ്യുക

[ഈ മുഴുവൻ repo Fork ചെയ്യുക](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) കോഡ് മാറ്റാനും വെല്ലുവിളികൾ പൂർത്തിയാക്കാനും കഴിയുന്നതിനായി നിങ്ങളുടെ സ്വന്തം GitHub അക്കൗണ്ടിലേക്ക്. എളുപ്പത്തിൽ കണ്ടെത്തുന്നതിനും ബന്ധപ്പെട്ട repo-കൾ കണ്ടെത്തുന്നതിനുമായി നിങ്ങൾക്ക് ഈ repo-യ്ക്ക് [സ്റ്റാർ (🌟) ചെയ്യാനും](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) കഴിയും.

### 2. ഒരു codespace സൃഷ്ടിക്കുക

കോഡ് പ്രവർത്തിപ്പിക്കുമ്പോൾ ഡിപെൻഡൻസി പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ, ഈ കോഴ്‌സ് പ്രവർത്തിപ്പിക്കാൻ [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

നിങ്ങളുടെ fork-ൽ: **Code -> Codespaces -> New on main**

![ഒരു codespace സൃഷ്ടിക്കുന്നതിനുള്ള ബട്ടണുകൾ കാണിക്കുന്ന ഡയലോഗ്](../../../translated_images/ml/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ഉദാഹരണങ്ങൾക്കായി ഒരു secret ചേർക്കുക

1. ⚙️ ഗിയർ ഐക്കൺ -> Command Pallete-> Codespaces : Manage user secret -> ഒരു പുതിയ secret ചേർക്കുക.
2. പേര് OPENAI_API_KEY, നിങ്ങളുടെ കീ ഒട്ടിച്ച് Save ചെയ്യുക.

ഇതിനായി [പാഠം 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ഈ API കീ ഘട്ടം ഒഴിവാക്കുക. ഇതിലെ Python, .NET മാതൃകകൾ Foundry പ്രോജക്റ്റിൽ Microsoft Entra ID സൈൻ-ഇൻ ഉപയോഗിക്കുന്നു. Python 3.12+ ഉൾപ്പെടെ, പാഠത്തിൽ തന്നെയുള്ള ഡിപെൻഡൻസികളും പരിസ്ഥിതി സജ്ജീകരണ നിർദ്ദേശങ്ങളും പിന്തുടരുക (3.14.11 ആണ് ശുപാർശ ചെയ്യുന്നത്) അല്ലെങ്കിൽ .NET 8 SDK-യോ അതിന്റെ പുതിയ പതിപ്പോ.

### 3. ഇനി എന്ത്?

| എനിക്ക് വേണ്ടത്…          | ഇതിലേക്ക് പോകുക…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| പാഠം 1 ആരംഭിക്കുക      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ഓഫ്‌ലൈനായി പ്രവർത്തിക്കുക        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ഒരു LLM ദാതാവിനെ സജ്ജീകരിക്കുക | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുക | [ഞങ്ങളുടെ Discord-ൽ ചേരുക](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## പ്രശ്നപരിഹാരം


| ലക്ഷണം                                   | പരിഹാരം                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| കണ്ടെയ്‌നർ ബിൽഡ് നിലച്ചിരിക്കുന്നു > 10 മിനിറ്റ്            | **Codespaces ➜ “കണ്ടെയ്‌നർ വീണ്ടും ബിൽഡ് ചെയ്യുക”**                            |
| `python: command not found`               | Terminal കണക്റ്റായില്ല; ക്ലിക്ക് ചെയ്യുക **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI-യിൽ നിന്ന്            | തെറ്റായ / കാലഹരണപ്പെട്ട `OPENAI_API_KEY`                                |
| VS Code-ൽ “Dev container മൗണ്ട് ചെയ്യുന്നു…” എന്ന് കാണിക്കുന്നു   | ബ്രൗസർ ടാബ് പുതുക്കുക—Codespaces-ന് ചിലപ്പോൾ കണക്ഷൻ നഷ്ടപ്പെടാറുണ്ട്   |
| Notebook kernel കാണാനില്ല                   | Notebook മെനു ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-അധിഷ്ഠിത സിസ്റ്റങ്ങൾ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ഫയൽ `.env` ഫയൽ**: തുറക്കുക `.env` ഒരു ടെക്സ്റ്റ് എഡിറ്ററിൽ ഫയൽ (ഉദാ., VS Code, Notepad++ അല്ലെങ്കിൽ മറ്റേതെങ്കിലും എഡിറ്റർ)തുറക്കുക. യഥാർത്ഥ Microsoft Foundry Models endpoint-ഉം കീയും ചേർത്ത്, പ്ലെയ്‌സ്‌ഹോൾഡറുകൾ മാറ്റി താഴെപ്പറയുന്ന വരികൾ ഫയലിൽ ചേർക്കുക (ഇവ എങ്ങനെ ലഭിക്കുമെന്ന് അറിയാൻ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) കാണുക):

   > **കുറിപ്പ്:** ഉപയോഗിക്കുക [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ഹോസ്റ്റ് ചെയ്ത മോഡലുകൾക്കായി. [പാഠം 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) മോഡൽ API കീകൾക്ക് പകരം Microsoft Entra ID ഉപയോഗിക്കുന്നു; അതിന്റെ പാഠത്തിൽ തന്നെയുള്ള സജ്ജീകരണ നിർദ്ദേശങ്ങൾ പിന്തുടരുക.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ഫയൽ സംരക്ഷിക്കുക**: മാറ്റങ്ങൾ സംരക്ഷിച്ച് ടെക്സ്റ്റ് എഡിറ്റർ അടയ്ക്കുക.

5. **ഇൻസ്റ്റാൾ ചെയ്യുക `python-dotenv`**: നിങ്ങൾ ഇതിനകം ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ലെങ്കിൽ, `python-dotenv` ഫയലിൽ നിന്ന് പരിസ്ഥിതി വേരിയബിളുകൾ നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക് ലോഡ് ചെയ്യുന്നതിനുള്ള പാക്കേജ് ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതുണ്ട്. ഇത് ഇൻസ്റ്റാൾ ചെയ്യാൻ `.env` ഉപയോഗിക്കാം `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ പരിസ്ഥിതി വേരിയബിളുകൾ ലോഡ് ചെയ്യുക**: നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ, `python-dotenv` ഫയലിൽ നിന്ന് പരിസ്ഥിതി വേരിയബിളുകൾ ലോഡ് ചെയ്യാൻ പാക്കേജ് ഉപയോഗിക്കുക `.env` ഫയൽ:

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

അത്രയേ ഉള്ളൂ! നിങ്ങൾ വിജയകരമായി ഒരു `.env` ഫയൽ സൃഷ്ടിക്കുകയും Microsoft Foundry Models ക്രെഡൻഷ്യലുകൾ ചേർക്കുകയും അവ നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക് ലോഡ് ചെയ്യുകയും ചെയ്തു.

## നിങ്ങളുടെ കമ്പ്യൂട്ടറിൽ ലോക്കലായി എങ്ങനെ പ്രവർത്തിപ്പിക്കാം

Python ഉദാഹരണങ്ങൾ ലോക്കലായി പ്രവർത്തിപ്പിക്കാൻ, [Python 3.14.11 ഇൻസ്റ്റാൾ ചെയ്യുക](https://www.python.org/downloads/release/python-31411/) ലോക്കൽ സജ്ജീകരണ ഗൈഡ് [പിന്തുടരുക](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). കോഴ്‌സിന് കുറഞ്ഞത് Python 3.12 ആവശ്യമാണ്. പാഠം 17-ന് അതിന്റേതായ ഡിപെൻഡൻസികളുണ്ട്; അതിലെ .NET ബദലിന് .NET 8 SDK-യോ അതിന്റെ പുതിയ പതിപ്പോ ആവശ്യമാണ്.

ശേഷം ഈ repository ഉപയോഗിക്കാൻ, അത് clone ചെയ്യണം:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

എല്ലാം checkout ചെയ്തുകഴിഞ്ഞാൽ, നിങ്ങൾക്ക് ആരംഭിക്കാം!

## ഐച്ഛിക ഘട്ടങ്ങൾ

### Miniconda ഇൻസ്റ്റാൾ ചെയ്യുക

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ഇൻസ്റ്റാൾ ചെയ്യുന്നതിനുള്ള ലളിതമായ ഇൻസ്റ്റാളറാണ് [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)കൂടാതെ Python, കുറച്ച് പാക്കേജുകളും.
Conda ഒരു പാക്കേജ് മാനേജറാണ്. വ്യത്യസ്ത Python [**വെർച്വൽ എൻവയോൺമെന്റുകൾ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) മറ്റും പാക്കേജുകളും എളുപ്പത്തിൽ സജ്ജീകരിക്കാനും അവയ്ക്കിടയിൽ മാറാനും ഇത് സഹായിക്കുന്നു. ഇതിലൂടെ ലഭ്യമല്ലാത്ത പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യാനും ഇത് പ്രയോജനപ്പെടും `pip`.

ഇതിനായി നിങ്ങൾക്ക് [MiniConda ഇൻസ്റ്റാളേഷൻ ഗൈഡ്](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) പിന്തുടർന്ന് ഇത് സജ്ജീകരിക്കാം.

Miniconda ഇൻസ്റ്റാൾ ചെയ്തുകഴിഞ്ഞാൽ, നിങ്ങൾ [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ഇതിനകം clone ചെയ്തിട്ടില്ലെങ്കിൽ അത് clone ചെയ്യണം)

നൽകിയിരിക്കുന്ന `.devcontainer/environment.yml` ഫയൽ ഉപയോഗിക്കുക. ഇത് Conda-യുടെ
ചാനലിൽ ലഭ്യമായ ഏറ്റവും പുതിയ Python `defaults` 3.14 പാച്ച് പതിപ്പ് തിരഞ്ഞെടുക്കുന്നു:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda പതിപ്പുകൾ Python.org-നെ അപേക്ഷിച്ച് വൈകിയെത്താം. കൃത്യമായ Python 3.14.11 പതിപ്പ് ഉപയോഗിക്കാൻ,
ലോക്കൽ സജ്ജീകരണ ഗൈഡിലെ നേറ്റീവ് Python ഓപ്ഷൻ [പിന്തുടരുക](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
സ്വന്തമായി requirements ഫയലുള്ള ഒരു പാഠത്തിനായി, പ്രത്യേക പരിസ്ഥിതി സൃഷ്ടിച്ച്
SDK സ്റ്റാക്കുകൾ കലർത്തുന്നതിന് പകരം ആ ആവശ്യകതകൾ ഇൻസ്റ്റാൾ ചെയ്യുക.

അത് പൂർത്തിയാക്കിയാൽ, താഴെ കൊടുത്തിരിക്കുന്ന കമാൻഡുകൾ നിങ്ങളുടെ കമാൻഡ് ലൈനിൽ പ്രവർത്തിപ്പിച്ച് Conda എൻവയോൺമെന്റ് സൃഷ്ടിക്കാം/ടെർമിനലിൽ

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

പ്രശ്നങ്ങളുണ്ടായാൽ [Conda എൻവയോൺമെന്റ്സ് ഗൈഡ്](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) കാണുക.

### Python സപ്പോർട്ട് എക്സ്റ്റൻഷനോടൊപ്പം Visual Studio Code ഉപയോഗിക്കുക

ഉപയോഗിക്കാൻ ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത് [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) എന്ന എഡിറ്ററാണ്; ഇതിൽ [Python സപ്പോർട്ട് എക്സ്റ്റൻഷൻ](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ഇൻസ്റ്റാൾ ചെയ്തിരിക്കണം. എന്നാൽ, ഇത് ഒരു ശുപാർശ മാത്രമാണ്; നിർബന്ധമായ ആവശ്യകതയല്ല

> **കുറിപ്പ്**: കോഴ്‌സ് repository VS Code-ൽ തുറക്കുമ്പോൾ, കണ്ടെയ്‌നറിനുള്ളിൽ പ്രോജക്റ്റ് സജ്ജീകരിക്കാനുള്ള ഓപ്ഷൻ ലഭിക്കും. ഇതിന് കാരണം കോഴ്‌സ് repository-യിൽ കാണപ്പെടുന്ന [പ്രത്യേക `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ഡയറക്ടറിയാണ്. ഇതിനെക്കുറിച്ച് പിന്നീട് കൂടുതൽ പറയാം.

> **കുറിപ്പ്**: VS Code-ൽ ഡയറക്ടറി clone ചെയ്ത് തുറന്നാൽ, Python സപ്പോർട്ട് എക്സ്റ്റൻഷൻ ഇൻസ്റ്റാൾ ചെയ്യാൻ അത് സ്വമേധയാ നിർദ്ദേശിക്കും.

> **കുറിപ്പ്**: VS Code repository കണ്ടെയ്‌നറിൽ വീണ്ടും തുറക്കാൻ നിർദ്ദേശിച്ചാൽ, ലോക്കലായി ഇൻസ്റ്റാൾ ചെയ്ത Python പതിപ്പ് ഉപയോഗിക്കുന്നതിനായി ആ നിർദ്ദേശം നിരസിക്കുക.

### ബ്രൗസറിൽ Jupyter ഉപയോഗിക്കുക

നിങ്ങൾക്ക് ഈ പ്രോജക്റ്റിൽ പ്രവർത്തിക്കാനും കഴിയും [Jupyter എൻവയോൺമെന്റ്](https://jupyter.org?WT.mc_id=academic-105485-koreyst) നേരിട്ട് നിങ്ങളുടെ ബ്രൗസറിൽ. ക്ലാസിക് Jupyter-ഉം [Jupyter Hub-ഉം](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ഓട്ടോ-കംപ്ലീഷൻ, കോഡ് ഹൈലൈറ്റിംഗ് തുടങ്ങിയ സവിശേഷതകളുള്ള, ഉപയോഗിക്കാൻ ഏറെ സൗകര്യപ്രദമായ വികസന പരിസ്ഥിതി നൽകുന്നു.

Jupyter ലോക്കലായി ആരംഭിക്കാൻ, ടെർമിനലിലേക്ക് പോകുക/കമാൻഡ് ലൈനിൽ, കോഴ്‌സ് ഡയറക്ടറിയിലേക്ക് മാറി ഈ കമാൻഡ് പ്രവർത്തിപ്പിക്കുക:

```bash
jupyter notebook
```

അല്ലെങ്കിൽ

```bash
jupyterhub
```

ഇത് ഒരു Jupyter ഇൻസ്റ്റൻസ് ആരംഭിക്കും; അതിലേക്ക് പ്രവേശിക്കാനുള്ള URL കമാൻഡ് ലൈൻ വിൻഡോയിൽ കാണിക്കും.

URL തുറന്നാൽ, കോഴ്‌സിന്റെ ഉള്ളടക്കപ്പട്ടിക കാണാനും ഏതെങ്കിലും `*.ipynb` ഫയലിലേക്ക് പോകാനും കഴിയും. ഉദാഹരണത്തിന്, `08-building-search-applications/python/oai-solution.ipynb`.

### ഒരു കണ്ടെയ്‌നറിൽ പ്രവർത്തിപ്പിക്കൽ

നിങ്ങളുടെ കമ്പ്യൂട്ടറിലോ Codespace-ലോ എല്ലാം സജ്ജീകരിക്കുന്നതിന് പകരമായി, ഒരു [കണ്ടെയ്‌നർ](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ഉപയോഗിക്കാം. പ്രത്യേക `.devcontainer` ഫോൾഡർ കോഴ്‌സ് repository-യിലെ പ്രോജക്റ്റ് കണ്ടെയ്‌നറിനുള്ളിൽ സജ്ജീകരിക്കാൻ VS Code-നെ അനുവദിക്കുന്നു. Codespaces-ന് പുറത്ത് ഇത് ഉപയോഗിക്കാൻ Docker ഇൻസ്റ്റാൾ ചെയ്യേണ്ടിവരും; സത്യമായി പറഞ്ഞാൽ, ഇതിന് കുറച്ച് അധ്വാനം ആവശ്യമാണ്. അതിനാൽ കണ്ടെയ്‌നറുകളിൽ പ്രവർത്തിച്ച പരിചയമുള്ളവർക്ക് മാത്രമാണ് ഞങ്ങൾ ഇത് ശുപാർശ ചെയ്യുന്നത്.

GitHub Codespaces ഉപയോഗിക്കുമ്പോൾ നിങ്ങളുടെ API കീകൾ സുരക്ഷിതമായി സൂക്ഷിക്കാനുള്ള ഏറ്റവും നല്ല മാർഗങ്ങളിൽ ഒന്ന് Codespace Secrets ഉപയോഗിക്കുകയാണ്. കൂടുതൽ അറിയാൻ [Codespaces secrets മാനേജ്മെന്റ്](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ഗൈഡ് പിന്തുടരുക.


## പാഠങ്ങളും സാങ്കേതിക ആവശ്യകതകളും

ഈ കോഴ്‌സിൽ ജനറേറ്റീവ് AI ആശയങ്ങൾ വിശദീകരിക്കുന്ന “Learn” പാഠങ്ങളും, പ്രായോഗിക കോഡ് ഉദാഹരണങ്ങളുള്ള “Build” പാഠങ്ങളും ഉൾപ്പെടുന്നു. സാധ്യമാകുന്നിടത്ത് ഇവ രണ്ടിലും **Python** ഉം **TypeScript** ഉം ഉപയോഗിക്കുന്നു.

കോഡിംഗ് പാഠങ്ങൾക്കായി Microsoft Foundry-യിലെ Azure OpenAI ആണ് ഞങ്ങൾ ഉപയോഗിക്കുന്നത്. നിങ്ങൾക്ക് Azure സബ്‌സ്‌ക്രിപ്ഷനും API കീയും ആവശ്യമാണ്. ആക്‌സസ് തുറന്നതാണ്—അപേക്ഷിക്കേണ്ടതില്ല—അതിനാൽ നിങ്ങൾക്ക് [Microsoft Foundry റിസോഴ്‌സ് സൃഷ്ടിച്ച് ഒരു മോഡൽ ഡിപ്ലോയ് ചെയ്യാം](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) നിങ്ങളുടെ endpoint-ഉം കീയും ലഭിക്കാൻ.

ഓരോ കോഡിംഗ് പാഠത്തിലും ഒരു `README.md` ഫയലും ഉൾപ്പെടുന്നു. ഒന്നും പ്രവർത്തിപ്പിക്കാതെ തന്നെ അതിൽ കോഡും ഔട്ട്പുട്ടുകളും കാണാം.

## Azure OpenAI Service ആദ്യമായി ഉപയോഗിക്കുമ്പോൾ

Azure OpenAI Service-ൽ നിങ്ങൾ ആദ്യമായാണ് പ്രവർത്തിക്കുന്നതെങ്കിൽ, എങ്ങനെ [Azure OpenAI Service റിസോഴ്‌സ് സൃഷ്ടിച്ച് ഡിപ്ലോയ് ചെയ്യാമെന്നതിനെക്കുറിച്ചുള്ള ഈ ഗൈഡ് പിന്തുടരുക.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ആദ്യമായി ഉപയോഗിക്കുമ്പോൾ

OpenAI API-യിൽ നിങ്ങൾ ആദ്യമായാണ് പ്രവർത്തിക്കുന്നതെങ്കിൽ, എങ്ങനെ [Interface സൃഷ്ടിച്ച് ഉപയോഗിക്കാമെന്നതിനെക്കുറിച്ചുള്ള ഗൈഡ് പിന്തുടരുക.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുക

ഞങ്ങളുടെ ഔദ്യോഗിക [AI Community Discord സെർവറിൽ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുന്നതിനായി ഞങ്ങൾ ചാനലുകൾ സൃഷ്ടിച്ചിട്ടുണ്ട്. ജനറേറ്റീവ് AI-യിൽ മുന്നേറാൻ ആഗ്രഹിക്കുന്ന സമാന ചിന്താഗതിക്കാരായ സംരംഭകർ, ബിൽഡർമാർ, വിദ്യാർത്ഥികൾ, മറ്റുള്ളവർ എന്നിവരുമായി ബന്ധം സ്ഥാപിക്കാനുള്ള മികച്ച മാർഗമാണിത്.

[![Discord ചാനലിൽ ചേരുക](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

പഠിതാക്കളെ സഹായിക്കാൻ പ്രോജക്റ്റ് ടീമും ഈ Discord സെർവറിൽ ഉണ്ടാകും.

## സംഭാവന ചെയ്യുക

ഈ കോഴ്‌സ് ഒരു ഓപ്പൺ സോഴ്‌സ് സംരംഭമാണ്. മെച്ചപ്പെടുത്തേണ്ട കാര്യങ്ങളോ പ്രശ്നങ്ങളോ ശ്രദ്ധയിൽപ്പെട്ടാൽ, ഒരു [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) സൃഷ്ടിക്കുകയോ [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

രേഖപ്പെടുത്തുകയോ ചെയ്യുക. എല്ലാ സംഭാവനകളും പ്രോജക്റ്റ് ടീം നിരീക്ഷിക്കുന്നതാണ്. ഓപ്പൺ സോഴ്‌സിലേക്ക് സംഭാവന ചെയ്യുന്നത് ജനറേറ്റീവ് AI-യിൽ നിങ്ങളുടെ കരിയർ വളർത്താനുള്ള മികച്ച മാർഗമാണ്.

മിക്ക സംഭാവനകൾക്കും Contributor License Agreement-നോട് നിങ്ങൾ സമ്മതിക്കേണ്ടതുണ്ട് (CLA) അതിലൂടെ നിങ്ങളുടെ സംഭാവന ഉപയോഗിക്കാനുള്ള അവകാശം നിങ്ങൾക്കുണ്ടെന്നും ആ അവകാശം ഞങ്ങൾക്ക് നൽകുന്നുവെന്നും പ്രഖ്യാപിക്കുന്നു. വിശദാംശങ്ങൾക്ക് സന്ദർശിക്കുക [CLA, Contributor License Agreement വെബ്സൈറ്റ്](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

പ്രധാനപ്പെട്ടത്: ഈ repo-യിലെ വാചകം വിവർത്തനം ചെയ്യുമ്പോൾ, മെഷീൻ വിവർത്തനം ഉപയോഗിക്കരുത്. കമ്മ്യൂണിറ്റി വിവർത്തനങ്ങൾ പരിശോധിക്കുന്നതിനാൽ, നിങ്ങൾക്ക് പ്രാവീണ്യമുള്ള ഭാഷകളിലേക്ക് മാത്രമേ വിവർത്തനം ചെയ്യാൻ സന്നദ്ധരാകാവൂ.

നിങ്ങൾ ഒരു pull request സമർപ്പിക്കുമ്പോൾ, CLA നൽകേണ്ടതുണ്ടോ എന്ന് CLA-bot സ്വമേധയാ നിർണയിക്കുകയും PR-നെ അതിനനുസരിച്ച് അടയാളപ്പെടുത്തുകയും ചെയ്യും (ഉദാ., ലേബൽ, കമന്റ്). ബോട്ട് നൽകുന്ന നിർദ്ദേശങ്ങൾ പിന്തുടരുക. ഞങ്ങളുടെ CLA ഉപയോഗിക്കുന്ന എല്ലാ repository-കളിലുമായി ഇത് ഒരിക്കൽ മാത്രം ചെയ്താൽ മതി.

ഈ പ്രോജക്റ്റ് സ്വീകരിച്ചിരിക്കുന്നത് [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ആണ്. കൂടുതൽ വിവരങ്ങൾക്ക് Code of Conduct FAQ വായിക്കുകയോ ബന്ധപ്പെടുകയോ ചെയ്യുക [Email opencode](mailto:opencode@microsoft.com) കൂടുതൽ ചോദ്യങ്ങളോ അഭിപ്രായങ്ങളോ ഉണ്ടെങ്കിൽ.

## നമുക്ക് ആരംഭിക്കാം

ഈ കോഴ്‌സ് പൂർത്തിയാക്കാൻ ആവശ്യമായ ഘട്ടങ്ങൾ പൂർത്തിയാക്കിയതിനാൽ, ഇനി നമുക്ക് [ജനറേറ്റീവ് AI-യെയും LLM-കളെയും പരിചയപ്പെട്ടുകൊണ്ട് ആരംഭിക്കാം.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->