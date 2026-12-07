# ഈ കോഴ്‌സ് ആരംഭിക്കാം

നിങ്ങൾ ഈ കോഴ്‌സ് ആരംഭിക്കുന്നതിലും ജനറേറ്റീവ് AI ഉപയോഗിച്ച് എന്തൊക്കെ നിർമ്മിക്കാൻ പ്രചോദനം നേടുമെന്ന് കാണുന്നതിലും ഞങ്ങൾക്ക് വളരെ ആവേശമുണ്ട്!

നിങ്ങളുടെ വിജയത്തിനായി, സജ്ജീകരണ ഘട്ടങ്ങൾ, സാങ്കേതിക ആവശ്യകതകൾ, ആവശ്യമെങ്കിൽ സഹായം ലഭിക്കുന്ന ഇടങ്ങൾ എന്നിവ ഈ പേജിൽ വിവരിക്കുന്നു.

## സജ്ജീകരണ ഘട്ടങ്ങൾ

ഈ കോഴ്‌സ് ആരംഭിക്കാൻ, നിങ്ങൾ താഴെ പറയുന്ന ഘട്ടങ്ങൾ പൂർത്തിയാക്കേണ്ടതുണ്ട്.

### 1. ഈ repo ഫോർക്ക് ചെയ്യുക

[ഈ repo മുഴുവനായി ഫോർക്ക് ചെയ്യുക](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) നിങ്ങളുടെ സ്വന്തം GitHub അക്കൗണ്ടിലേക്ക് ഫോർക്ക് ചെയ്യുന്നതിലൂടെ കോഡിൽ മാറ്റങ്ങൾ വരുത്താനും ചലഞ്ചുകൾ പൂർത്തിയാക്കാനും കഴിയും. നിങ്ങൾക്ക് [സ്റ്റാർ ചെയ്യാനും (🌟) ഈ repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) കഴിയും; ഇത് ഈ repoയും ബന്ധപ്പെട്ട repoകളും കൂടുതൽ എളുപ്പത്തിൽ കണ്ടെത്താൻ സഹായിക്കും.

### 2. ഒരു codespace സൃഷ്ടിക്കുക

കോഡ് പ്രവർത്തിപ്പിക്കുമ്പോൾ ഡിപെൻഡൻസി പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ, ഈ കോഴ്‌സ് പ്രവർത്തിപ്പിക്കാൻ ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത് [GitHub Codespaces ആണ്](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

നിങ്ങളുടെ ഫോർക്കിൽ: **Code -> Codespaces -> New on main**

![ഒരു codespace സൃഷ്ടിക്കാനുള്ള ബട്ടണുകൾ കാണിക്കുന്ന ഡയലോഗ്](../../../translated_images/ml/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ഉദാഹരണങ്ങൾക്കായി ഒരു സീക്രട്ട് ചേർക്കുക

1. ⚙️ ഗിയർ ഐക്കൺ -> Command Pallete-> Codespaces : Manage user secret -> ഒരു പുതിയ സീക്രട്ട് ചേർക്കുക.
2. പേര് നൽകുക: OPENAI_API_KEY, നിങ്ങളുടെ കീ പേസ്റ്റ് ചെയ്ത് സേവ് ചെയ്യുക.

ഈ API കീ ഘട്ടം ഒഴിവാക്കുക: [പാഠം 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). അതിന്റെ Python, .NET ഉദാഹരണങ്ങൾ ഒരു Foundry പ്രോജക്റ്റിനൊപ്പം Microsoft Entra ID സൈൻ-ഇൻ ഉപയോഗിക്കുന്നു. Python 3.11+ അല്ലെങ്കിൽ .NET 8 SDK അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ് ഉൾപ്പെടെ, പാഠത്തിലെ തന്നെ ഡിപെൻഡൻസി, എൻവയോൺമെന്റ് സജ്ജീകരണ നിർദ്ദേശങ്ങൾ പാലിക്കുക.

### 3. അടുത്തതായി എന്ത്?

| എനിക്ക് വേണ്ടത്…          | ഇവിടേക്ക് പോകുക…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| പാഠം 1 ആരംഭിക്കുക      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ഓഫ്‌ലൈനായി പ്രവർത്തിക്കുക        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ഒരു LLM പ്രൊവൈഡർ സജ്ജീകരിക്കുക | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുക | [ഞങ്ങളുടെ Discord-ൽ ചേരുക](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## പ്രശ്നപരിഹാരം


| പ്രശ്നം                                   | പരിഹാരം                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| കണ്ടെയ്‌നർ ബിൽഡ് സ്തംഭിച്ചു > 10 മിനിറ്റ്            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | ടെർമിനൽ അറ്റാച്ച് ചെയ്തില്ല; ക്ലിക്ക് ചെയ്യുക **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI-യിൽ നിന്ന്            | തെറ്റായ / കാലഹരണപ്പെട്ട `OPENAI_API_KEY`                                |
| VS Code-ൽ “Dev container mounting…” കാണിക്കുന്നു   | ബ്രൗസർ ടാബ് റിഫ്രഷ് ചെയ്യുക—Codespaces-ന്റെ കണക്ഷൻ ചിലപ്പോൾ നഷ്ടപ്പെടാറുണ്ട്   |
| നോട്ട്ബുക്ക് കേർണൽ കാണുന്നില്ല                   | നോട്ട്ബുക്ക് മെനു ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix അടിസ്ഥാനമാക്കിയ സിസ്റ്റങ്ങൾ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **എഡിറ്റ് ചെയ്യുക: `.env` ഫയൽ**: തുറക്കുക: `.env` ഫയൽ ഒരു ടെക്സ്റ്റ് എഡിറ്ററിൽ (ഉദാ., VS Code, Notepad++, അല്ലെങ്കിൽ മറ്റേതെങ്കിലും എഡിറ്റർ). പ്ലേസ്‌ഹോൾഡറുകൾക്ക് പകരം നിങ്ങളുടെ യഥാർത്ഥ Microsoft Foundry Models എൻഡ്‌പോയിന്റും കീയും നൽകി, താഴെ പറയുന്ന വരികൾ ഫയലിൽ ചേർക്കുക (കാണുക: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ഇവ എങ്ങനെ ലഭിക്കുമെന്ന് അറിയാൻ):

   > **കുറിപ്പ്:** ഉപയോഗിക്കുക: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ഹോസ്റ്റ് ചെയ്ത മോഡലുകൾക്കായി. [പാഠം 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) മോഡൽ API കീകൾക്ക് പകരം Microsoft Entra ID ഉപയോഗിക്കുന്നു; അതിലെ തന്നെ സജ്ജീകരണ നിർദ്ദേശങ്ങൾ പാലിക്കുക.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ഫയൽ സേവ് ചെയ്യുക**: മാറ്റങ്ങൾ സേവ് ചെയ്ത് ടെക്സ്റ്റ് എഡിറ്റർ അടയ്ക്കുക.

5. **ഇൻസ്റ്റാൾ ചെയ്യുക: `python-dotenv`**: ഇതിനകം ചെയ്തിട്ടില്ലെങ്കിൽ, നിങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതുണ്ട്: `python-dotenv` എൻവയോൺമെന്റ് വേരിയബിളുകൾ ഇതിൽ നിന്ന് ലോഡ് ചെയ്യാനുള്ള പാക്കേജ്: `.env` ഫയലിൽ നിന്ന് നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക്. ഇത് ഇൻസ്റ്റാൾ ചെയ്യാൻ ഉപയോഗിക്കാവുന്നത്: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ എൻവയോൺമെന്റ് വേരിയബിളുകൾ ലോഡ് ചെയ്യുക**: നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ ഉപയോഗിക്കുക: `python-dotenv` എൻവയോൺമെന്റ് വേരിയബിളുകൾ ഇതിൽ നിന്ന് ലോഡ് ചെയ്യാനുള്ള പാക്കേജ്: `.env` ഫയലിൽ നിന്ന്:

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

അത്രയേ ഉള്ളൂ! നിങ്ങൾ വിജയകരമായി സൃഷ്ടിച്ചത്: `.env` ഫയൽ. അതിൽ നിങ്ങളുടെ Microsoft Foundry Models ക്രെഡൻഷ്യലുകൾ ചേർത്ത് അവ നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക് ലോഡ് ചെയ്തു.

## നിങ്ങളുടെ കമ്പ്യൂട്ടറിൽ ലോക്കലായി എങ്ങനെ പ്രവർത്തിപ്പിക്കാം

Python ഉദാഹരണങ്ങൾ ലോക്കലായി പ്രവർത്തിപ്പിക്കാൻ, [Python ഇൻസ്റ്റാൾ ചെയ്യുക](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) തുടർന്ന് നിങ്ങളുടെ പാഠത്തിന്റെ ആവശ്യകതകൾ പരിശോധിക്കുക. പാഠം 17-ന് Python 3.11+ ഉം അതിന്റേതായ ഡിപെൻഡൻസികളും ആവശ്യമാണ്; അതിന്റെ .NET ബദലിന് .NET 8 SDK അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ് ആവശ്യമാണ്.

ശേഷം repository ഉപയോഗിക്കാൻ, അത് ക്ലോൺ ചെയ്യേണ്ടതുണ്ട്:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

എല്ലാം ചെക്ക്ഔട്ട് ചെയ്തുകഴിഞ്ഞാൽ, നിങ്ങൾക്ക് ആരംഭിക്കാം!

## ഓപ്ഷണൽ ഘട്ടങ്ങൾ

### Miniconda ഇൻസ്റ്റാൾ ചെയ്യുക

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ഇവ ഇൻസ്റ്റാൾ ചെയ്യാനുള്ള ഭാരം കുറഞ്ഞ ഇൻസ്റ്റാളറാണ്: [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, കൂടാതെ ഏതാനും പാക്കേജുകളും.
വ്യത്യസ്ത Python [**വെർച്വൽ എൻവയോൺമെന്റുകളും**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) പാക്കേജുകളും സജ്ജീകരിക്കാനും അവയ്ക്കിടയിൽ മാറാനും എളുപ്പമാക്കുന്ന ഒരു പാക്കേജ് മാനേജറാണ് Conda. ഇതിലൂടെ ലഭ്യമല്ലാത്ത പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യാനും ഇത് സഹായകരമാണ്: `pip`.

സജ്ജീകരിക്കാൻ നിങ്ങൾക്ക് പിന്തുടരാവുന്നത് [MiniConda ഇൻസ്റ്റാളേഷൻ ഗൈഡ്](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ആണ്.

Miniconda ഇൻസ്റ്റാൾ ചെയ്തുകഴിഞ്ഞാൽ, നിങ്ങൾ ക്ലോൺ ചെയ്യേണ്ടത് [repository ആണ്](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ഇതിനകം ചെയ്തിട്ടില്ലെങ്കിൽ)

അടുത്തതായി, നിങ്ങൾ ഒരു വെർച്വൽ എൻവയോൺമെന്റ് സൃഷ്ടിക്കേണ്ടതുണ്ട്. Conda ഉപയോഗിച്ച് ഇത് ചെയ്യാൻ, ഒരു പുതിയ എൻവയോൺമെന്റ് ഫയൽ സൃഷ്ടിക്കുക (_environment.yml_). നിങ്ങൾ Codespaces ഉപയോഗിച്ചാണ് പിന്തുടരുന്നതെങ്കിൽ, ഇത് സൃഷ്ടിക്കേണ്ടത് `.devcontainer` ഡയറക്ടറിക്കുള്ളിലാണ്, അതായത് `.devcontainer/environment.yml`.

താഴെയുള്ള സ്നിപ്പറ്റ് നിങ്ങളുടെ എൻവയോൺമെന്റ് ഫയലിൽ ചേർക്കുക:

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

conda ഉപയോഗിക്കുമ്പോൾ പിശകുകൾ നേരിടുന്നുണ്ടെങ്കിൽ, ടെർമിനലിൽ താഴെയുള്ള കമാൻഡ് ഉപയോഗിച്ച് നിങ്ങൾക്ക് Microsoft AI Libraries സ്വമേധയാ ഇൻസ്റ്റാൾ ചെയ്യാം.

```
conda install -c microsoft azure-ai-ml
```

എൻവയോൺമെന്റ് ഫയൽ നമുക്ക് ആവശ്യമായ ഡിപെൻഡൻസികൾ വ്യക്തമാക്കുന്നു. `<environment-name>` എന്നത് നിങ്ങളുടെ Conda എൻവയോൺമെന്റിന് ഉപയോഗിക്കാനാഗ്രഹിക്കുന്ന പേരിനെയും `<python-version>` എന്നത് ഉപയോഗിക്കാനാഗ്രഹിക്കുന്ന Python പതിപ്പിനെയും സൂചിപ്പിക്കുന്നു. പാഠം 17-ന് തിരഞ്ഞെടുക്കുക: `3.11` അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്. ഈ പൊതുവായ എൻവയോൺമെന്റിനെ മാത്രം ആശ്രയിക്കുന്നതിന് പകരം, ആ പാഠത്തിന്റെ തന്നെ ആവശ്യകതകൾ ഇൻസ്റ്റാൾ ചെയ്യുക.

അങ്ങനെ ചെയ്തുകഴിഞ്ഞാൽ, കമാൻഡ് ലൈൻ/ടെർമിനലിൽ താഴെ പറയുന്ന കമാൻഡുകൾ പ്രവർത്തിപ്പിച്ച് നിങ്ങളുടെ Conda പരിസ്ഥിതി സൃഷ്ടിക്കാം

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

എന്തെങ്കിലും പ്രശ്നങ്ങളുണ്ടായാൽ [Conda പരിസ്ഥിതികളെക്കുറിച്ചുള്ള മാർഗ്ഗനിർദ്ദേശം](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) കാണുക.

### Python പിന്തുണാ എക്സ്റ്റൻഷനോടൊപ്പം Visual Studio Code ഉപയോഗിക്കൽ

ഈ കോഴ്‌സിനായി [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) എഡിറ്ററും [Python പിന്തുണാ എക്സ്റ്റൻഷനും](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ഇൻസ്റ്റാൾ ചെയ്യാൻ ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നു. എന്നിരുന്നാലും, ഇതൊരു ശുപാർശ മാത്രമാണ്; നിർബന്ധമായ ആവശ്യമല്ല

> **കുറിപ്പ്**: കോഴ്‌സ് ശേഖരം VS Code-ൽ തുറക്കുമ്പോൾ, പ്രോജക്റ്റ് ഒരു കണ്ടെയ്‌നറിനുള്ളിൽ സജ്ജീകരിക്കാനുള്ള അവസരമുണ്ട്. കാരണം, കോഴ്‌സ് ശേഖരത്തിനുള്ളിൽ [പ്രത്യേകമായ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ഡയറക്ടറി ഉണ്ട്. ഇതിനെക്കുറിച്ച് പിന്നീട് കൂടുതൽ പറയാം.

> **കുറിപ്പ്**: നിങ്ങൾ ഡയറക്ടറി ക്ലോൺ ചെയ്ത് VS Code-ൽ തുറന്നുകഴിഞ്ഞാൽ, ഒരു Python പിന്തുണാ എക്സ്റ്റൻഷൻ ഇൻസ്റ്റാൾ ചെയ്യാൻ അത് സ്വയം നിർദ്ദേശിക്കും.

> **കുറിപ്പ്**: റിപ്പോസിറ്ററി ഒരു കണ്ടെയ്‌നറിൽ വീണ്ടും തുറക്കാൻ VS Code നിർദ്ദേശിച്ചാൽ, പ്രാദേശികമായി ഇൻസ്റ്റാൾ ചെയ്ത Python പതിപ്പ് ഉപയോഗിക്കുന്നതിന് ആ അഭ്യർത്ഥന നിരസിക്കുക.

### ബ്രൗസറിൽ Jupyter ഉപയോഗിക്കൽ

നിങ്ങൾക്ക് പ്രോജക്റ്റിൽ പ്രവർത്തിക്കാൻ [Jupyter പരിസ്ഥിതിയും](https://jupyter.org?WT.mc_id=academic-105485-koreyst) നേരിട്ട് ബ്രൗസറിൽ ഉപയോഗിക്കാം. ക്ലാസിക് Jupyter-ഉം [Jupyter Hub-ഉം](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) സ്വയംപൂർത്തീകരണം, കോഡ് ഹൈലൈറ്റിംഗ് തുടങ്ങിയ സവിശേഷതകളുള്ള വളരെ സൗകര്യപ്രദമായ വികസന പരിസ്ഥിതി നൽകുന്നു.

Jupyter പ്രാദേശികമായി ആരംഭിക്കാൻ, ടെർമിനലിലേക്ക്/പോയി കമാൻഡ് ലൈനിൽ കോഴ്‌സ് ഡയറക്ടറിയിലേക്ക് നാവിഗേറ്റ് ചെയ്ത് ഈ കമാൻഡ് പ്രവർത്തിപ്പിക്കുക:

```bash
jupyter notebook
```

അല്ലെങ്കിൽ

```bash
jupyterhub
```

ഇത് ഒരു Jupyter ഇൻസ്റ്റൻസ് ആരംഭിക്കും; അതിലേക്ക് പ്രവേശിക്കാനുള്ള URL കമാൻഡ് ലൈൻ വിൻഡോയിൽ കാണിക്കും.

URL-ൽ പ്രവേശിച്ചുകഴിഞ്ഞാൽ, കോഴ്‌സിന്റെ രൂപരേഖ കാണാനും ഏതെങ്കിലും `*.ipynb` ഫയലിലേക്ക് നാവിഗേറ്റ് ചെയ്യാനും കഴിയും. ഉദാഹരണത്തിന്, `08-building-search-applications/python/oai-solution.ipynb`.

### കണ്ടെയ്‌നറിൽ പ്രവർത്തിപ്പിക്കൽ

നിങ്ങളുടെ കമ്പ്യൂട്ടറിലോ Codespace-ലോ എല്ലാം സജ്ജീകരിക്കുന്നതിന് പകരമായി [ഒരു കണ്ടെയ്‌നർ ഉപയോഗിക്കാം](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). കോഴ്‌സ് ശേഖരത്തിനുള്ളിലെ പ്രത്യേകമായ `.devcontainer` ഫോൾഡർ ഉപയോഗിച്ച് VS Code-ന് പ്രോജക്റ്റ് ഒരു കണ്ടെയ്‌നറിനുള്ളിൽ സജ്ജീകരിക്കാനാകും. Codespaces-ന് പുറത്ത് ഇത് ചെയ്യാൻ Docker ഇൻസ്റ്റാൾ ചെയ്യേണ്ടിവരും; സത്യത്തിൽ, ഇതിന് കുറച്ച് പരിശ്രമം ആവശ്യമാണ്. അതിനാൽ കണ്ടെയ്‌നറുകളിൽ പ്രവർത്തിച്ച പരിചയമുള്ളവർക്കു മാത്രമാണ് ഞങ്ങൾ ഇത് ശുപാർശ ചെയ്യുന്നത്.

GitHub Codespaces ഉപയോഗിക്കുമ്പോൾ നിങ്ങളുടെ API കീകൾ സുരക്ഷിതമായി സൂക്ഷിക്കാനുള്ള ഏറ്റവും നല്ല മാർഗങ്ങളിലൊന്ന് Codespace Secrets ഉപയോഗിക്കലാണ്. ഇതിനെക്കുറിച്ച് കൂടുതലറിയാൻ [Codespaces രഹസ്യങ്ങളുടെ മാനേജ്‌മെന്റ്](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) മാർഗ്ഗനിർദ്ദേശം പിന്തുടരുക.


## പാഠങ്ങളും സാങ്കേതിക ആവശ്യകതകളും

കോഴ്‌സിൽ, ജനറേറ്റീവ് AI ആശയങ്ങൾ വിശദീകരിക്കുന്ന “Learn” പാഠങ്ങളും പ്രായോഗിക കോഡ് ഉദാഹരണങ്ങളുള്ള “Build” പാഠങ്ങളും ഉൾപ്പെടുന്നു; സാധ്യമായിടത്തെല്ലാം ഇവ **Python** കൂടാതെ **TypeScript** എന്നിവയിലാണ്.

കോഡിംഗ് പാഠങ്ങൾക്കായി ഞങ്ങൾ Microsoft Foundry-യിലെ Azure OpenAI ഉപയോഗിക്കുന്നു. നിങ്ങൾക്ക് ഒരു Azure സബ്‌സ്‌ക്രിപ്ഷനും API കീയും ആവശ്യമാണ്. ആക്‌സസ് തുറന്നിരിക്കുന്നു; അപേക്ഷിക്കേണ്ടതില്ല. അതിനാൽ നിങ്ങൾക്ക് [Microsoft Foundry റിസോഴ്‌സ് സൃഷ്ടിച്ച് ഒരു മോഡൽ വിന്യസിക്കാം](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) എന്നിട്ട് നിങ്ങളുടെ എൻഡ്‌പോയിന്റും കീയും നേടാം.

ഓരോ കോഡിംഗ് പാഠത്തിലും `README.md` പ്രവർത്തിപ്പിക്കാതെ തന്നെ കോഡും ഔട്ട്‌പുട്ടുകളും കാണാൻ കഴിയുന്ന ഫയലും ഉൾപ്പെടുന്നു.

## Azure OpenAI Service ആദ്യമായി ഉപയോഗിക്കൽ

നിങ്ങൾ Azure OpenAI സേവനം ആദ്യമായാണ് ഉപയോഗിക്കുന്നതെങ്കിൽ, എങ്ങനെ [Azure OpenAI Service റിസോഴ്‌സ് സൃഷ്ടിച്ച് വിന്യസിക്കാമെന്ന് അറിയാൻ ഈ മാർഗ്ഗനിർദ്ദേശം പിന്തുടരുക.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ആദ്യമായി ഉപയോഗിക്കൽ

നിങ്ങൾ OpenAI API ആദ്യമായാണ് ഉപയോഗിക്കുന്നതെങ്കിൽ, എങ്ങനെ [ഇന്റർഫേസ് സൃഷ്ടിച്ച് ഉപയോഗിക്കാമെന്നതിനെക്കുറിച്ചുള്ള മാർഗ്ഗനിർദ്ദേശം പിന്തുടരുക.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുക

ഞങ്ങളുടെ ഔദ്യോഗിക [AI Community Discord സെർവറിൽ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടാനുള്ള ചാനലുകൾ ഞങ്ങൾ സൃഷ്ടിച്ചിട്ടുണ്ട്. ജനറേറ്റീവ് AI-യിൽ മുന്നേറാൻ ആഗ്രഹിക്കുന്ന സമാന ചിന്താഗതിക്കാരായ സംരംഭകർ, നിർമാതാക്കൾ, വിദ്യാർഥികൾ, മറ്റുള്ളവരുമായി ബന്ധപ്പെടാനുള്ള മികച്ച മാർഗമാണിത്.

[![Discord ചാനലിൽ ചേരുക](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

പഠിതാക്കളെ സഹായിക്കാൻ പ്രോജക്റ്റ് ടീമും ഈ Discord സെർവറിൽ ഉണ്ടാകും.

## സംഭാവന ചെയ്യുക

ഈ കോഴ്‌സ് ഒരു ഓപ്പൺ സോഴ്‌സ് സംരംഭമാണ്. മെച്ചപ്പെടുത്തേണ്ട മേഖലകളോ പ്രശ്നങ്ങളോ ശ്രദ്ധയിൽപ്പെട്ടാൽ, ഒരു [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) സൃഷ്ടിക്കുകയോ ഒരു [GitHub പ്രശ്നം](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

രേഖപ്പെടുത്തുകയോ ചെയ്യുക. എല്ലാ സംഭാവനകളും പ്രോജക്റ്റ് ടീം നിരീക്ഷിക്കും. ഓപ്പൺ സോഴ്‌സിലേക്ക് സംഭാവന ചെയ്യുന്നത് ജനറേറ്റീവ് AI-യിലെ നിങ്ങളുടെ കരിയർ വളർത്താനുള്ള മികച്ച മാർഗമാണ്.

മിക്ക സംഭാവനകൾക്കും നിങ്ങൾ ഒരു Contributor License Agreement-ന് സമ്മതിക്കേണ്ടതുണ്ട് (CLA) നിങ്ങളുടെ സംഭാവന ഉപയോഗിക്കാനുള്ള അവകാശം ഞങ്ങൾക്ക് നൽകാൻ നിങ്ങൾക്ക് അവകാശമുണ്ടെന്നും അത് യഥാർത്ഥത്തിൽ നൽകുന്നുവെന്നും പ്രഖ്യാപിക്കുന്നതാണ് ഇത്. വിശദാംശങ്ങൾക്ക് സന്ദർശിക്കുക: [CLA, Contributor License Agreement വെബ്‌സൈറ്റ്](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

പ്രധാനപ്പെട്ടത്: ഈ റിപ്പോസിറ്ററിയിലെ വാചകം വിവർത്തനം ചെയ്യുമ്പോൾ, മെഷീൻ വിവർത്തനം ഉപയോഗിക്കരുത്. വിവർത്തനങ്ങൾ കമ്മ്യൂണിറ്റി വഴി ഞങ്ങൾ പരിശോധിക്കും. അതിനാൽ നിങ്ങൾക്ക് പ്രാവീണ്യമുള്ള ഭാഷകളിലേക്കുള്ള വിവർത്തനങ്ങൾക്കു മാത്രമേ സന്നദ്ധരാകാവൂ.

നിങ്ങൾ ഒരു pull request സമർപ്പിക്കുമ്പോൾ, നിങ്ങൾ CLA നൽകേണ്ടതുണ്ടോ എന്ന് CLA-bot സ്വയം നിർണയിക്കുകയും PR-നെ അതിനനുസരിച്ച് അടയാളപ്പെടുത്തുകയും ചെയ്യും (ഉദാ., ലേബൽ, കമന്റ്). ബോട്ട് നൽകുന്ന നിർദ്ദേശങ്ങൾ പിന്തുടരുക. ഞങ്ങളുടെ CLA ഉപയോഗിക്കുന്ന എല്ലാ റിപ്പോസിറ്ററികളിലുമായി ഇത് ഒരിക്കൽ മാത്രം ചെയ്താൽ മതി.

ഈ പ്രോജക്റ്റ് [Microsoft ഓപ്പൺ സോഴ്‌സ് പെരുമാറ്റച്ചട്ടം](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)സ്വീകരിച്ചിരിക്കുന്നു. കൂടുതൽ വിവരങ്ങൾക്ക് പെരുമാറ്റച്ചട്ടത്തെക്കുറിച്ചുള്ള പതിവുചോദ്യങ്ങൾ വായിക്കുക, അല്ലെങ്കിൽ ബന്ധപ്പെടുക: [opencode-ന് ഇമെയിൽ അയയ്ക്കുക](mailto:opencode@microsoft.com) കൂടുതൽ ചോദ്യങ്ങളോ അഭിപ്രായങ്ങളോ ഉണ്ടെങ്കിൽ.

## നമുക്ക് തുടങ്ങാം

ഈ കോഴ്‌സ് പൂർത്തിയാക്കാൻ ആവശ്യമായ ഘട്ടങ്ങൾ പൂർത്തിയാക്കിയതിനാൽ, ഇനി [ജനറേറ്റീവ് AI-യെയും LLM-കളെയും പരിചയപ്പെട്ടുകൊണ്ട് തുടങ്ങാം](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->