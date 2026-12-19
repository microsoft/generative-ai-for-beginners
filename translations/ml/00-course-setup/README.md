# ഈ കോഴ്‌സിന്റെ തുടക്കം

ഈ കോഴ്‌സ് ആരംഭിക്കുന്നതിലും ജനറേറ്റീവ് AI ഉപയോഗിച്ച് എന്ത് നിർമ്മിക്കാനാണ് നിങ്ങൾക്ക് പ്രചോദനം ലഭിക്കുന്നതെന്ന് കാണുന്നതിലും ഞങ്ങൾക്ക് അതിയായ സന്തോഷമുണ്ട്!

നിങ്ങളുടെ വിജയം ഉറപ്പാക്കാൻ, സജ്ജീകരണ ഘട്ടങ്ങൾ, സാങ്കേതിക ആവശ്യകതകൾ, ആവശ്യമെങ്കിൽ സഹായം എവിടെ ലഭിക്കും എന്നിവ ഈ പേജിൽ വിശദീകരിക്കുന്നു.

## സജ്ജീകരണ ഘട്ടങ്ങൾ

ഈ കോഴ്‌സ് ആരംഭിക്കാൻ, താഴെപ്പറയുന്ന ഘട്ടങ്ങൾ പൂർത്തിയാക്കണം.

ആദ്യം നിങ്ങളുടെ **മോഡൽ** എവിടെ പ്രവർത്തിക്കുമെന്ന് തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ ലാപ്‌ടോപ്പിൽ Python പ്രവർത്തിപ്പിക്കുന്നതുകൊണ്ട്
ഒരു പാഠം സ്വയം ഓഫ്‌ലൈനാകില്ല: ക്ലൗഡ് ഉദാഹരണങ്ങൾ ഇപ്പോഴും അഭ്യർത്ഥനകൾ അയയ്ക്കുന്നത്
അതിനായി ക്രമീകരിച്ചിരിക്കുന്ന ദാതാവിലേക്കാണ്. മോഡൽ തിരഞ്ഞെടുക്കുന്നതിനോ വിന്യാസത്തിന് പണം നൽകുന്നതിനോ മുമ്പ് [ദാതാവിനെയും ലൈഫ്‌സൈക്കിൾ ഗൈഡിനെയും പരിശോധിക്കുക](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| നിങ്ങളുടെ ലക്ഷ്യം | ആരംഭിക്കാനുള്ള വഴി |
| --- | --- |
| Microsoft Foundry ക്ലൗഡ് മോഡലുകൾ ഉപയോഗിക്കുക | പിന്തുടരുക: [ക്ലൗഡ് ദാതാവിന്റെ സജ്ജീകരണം](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). ഓരോ മോഡലിനും ഒരു വിന്യാസവും അനുവദനീയമായ പ്രാമാണീകരണ രീതിയും ലൈഫ്‌സൈക്കിൾ പരിശോധനയും ആവശ്യമാണ്. |
| API കീകൾ പ്രവർത്തനരഹിതമാക്കിയ Foundry റിസോഴ്‌സ് ഉപയോഗിക്കുക | ഉപയോഗിക്കുക: [കീകളില്ലാത്ത Lesson 06 Python ഉദാഹരണം](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) അല്ലെങ്കിൽ Lesson 17-ന്റെ സ്വന്തം സജ്ജീകരണം. കീ അടിസ്ഥാനമാക്കിയുള്ള മറ്റ് ഉദാഹരണങ്ങൾക്കായി മാറ്റങ്ങൾ വേണം; CLI-യിൽ സൈൻ ഇൻ ചെയ്തതുകൊണ്ട് മാത്രം അവയുടെ പ്രാമാണീകരണ രീതി മാറില്ല. |
| ഡൗൺലോഡ് ചെയ്ത മോഡൽ നിങ്ങളുടെ സ്വന്തം ഉപകരണത്തിൽ പരിശോധിക്കുക | പിന്തുടരുക: [Foundry Local ടെക്സ്റ്റ് ഡയഗ്നോസ്റ്റിക്](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). ഇത് ഐച്ഛികമായ പ്രിവ്യൂ പരിശോധന മാത്രമാണ്; ആറുമാസത്തേക്ക് അംഗീകരിച്ച ക്ലൗഡ് ലാബുകൾക്ക് പകരമല്ല. Codespaces-ന് പുറത്ത്, നേറ്റീവായി ഇത് പ്രവർത്തിപ്പിക്കുക. |

### 1. ഈ Repo ഫോർക്ക് ചെയ്യുക

[ഈ മുഴുവൻ റിപ്പോ ഫോർക്ക് ചെയ്ത്](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) കോഡ് മാറ്റാനും ചലഞ്ചുകൾ പൂർത്തിയാക്കാനും നിങ്ങളുടെ സ്വന്തം GitHub അക്കൗണ്ടിലേക്ക് മാറ്റുക. നിങ്ങൾക്ക് [സ്റ്റാർ ചെയ്യാനും (🌟) ഈ റിപ്പോ](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) കൂടാതെ ബന്ധപ്പെട്ട റിപ്പോകളും എളുപ്പത്തിൽ കണ്ടെത്താനും കഴിയും.

### 2. ഒരു codespace സൃഷ്ടിക്കുക

കോഡ് പ്രവർത്തിപ്പിക്കുമ്പോൾ ഡിപെൻഡൻസി പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ, ഈ കോഴ്‌സ് പ്രവർത്തിപ്പിക്കാൻ ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത് [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

നിങ്ങളുടെ ഫോർക്ക് ചെയ്ത റിപ്പോയിൽ: **Code -> Codespaces -> New on main**

![ഒരു codespace സൃഷ്ടിക്കുന്നതിനുള്ള ബട്ടണുകൾ കാണിക്കുന്ന ഡയലോഗ്](../../../translated_images/ml/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI ഉദാഹരണങ്ങൾക്കായി ഒരു രഹസ്യവില ചേർക്കുക

1. ⚙️ ഗിയർ ഐക്കൺ -> Command Pallete-> Codespaces : Manage user secret -> ഒരു പുതിയ രഹസ്യവില ചേർക്കുക.
2. പേര് OPENAI_API_KEY, നിങ്ങളുടെ കീ ഒട്ടിച്ച് Save ചെയ്യുക.

ഇതിനായി [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ഈ API കീ ഘട്ടം ഒഴിവാക്കുക. ഇതിലെ Python, .NET ഉദാഹരണങ്ങൾ Foundry പ്രോജക്റ്റിൽ Microsoft Entra ID ഉപയോഗിച്ചുള്ള സൈൻ-ഇൻ ആണ് ഉപയോഗിക്കുന്നത്. Python 3.12+ ഉൾപ്പെടെ, ആ പാഠത്തിന്റേതായ ഡിപെൻഡൻസിയും എൻവയോൺമെന്റ് സജ്ജീകരണവും പിന്തുടരുക (3.14.11 ശുപാർശ ചെയ്യുന്നു) അല്ലെങ്കിൽ .NET 8 SDK-യോ അതിനുശേഷമുള്ള പതിപ്പോ.

### 3. ഇനി എന്ത്?

| എനിക്ക് വേണ്ടത്…          | ഇവിടേക്ക് പോകുക…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 ആരംഭിക്കുക      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ഓഫ്‌ലൈനായി പ്രവർത്തിക്കുക        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ഒരു LLM ദാതാവിനെ സജ്ജീകരിക്കുക | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുക | [ഞങ്ങളുടെ Discord-ൽ ചേരുക](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## പ്രശ്നപരിഹാരം


| ലക്ഷണം                                   | പരിഹാരം                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| കണ്ടെയ്‌നർ ബിൽഡ് നിലച്ചിരിക്കുന്നു > 10 മിനിറ്റ്            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal ബന്ധിപ്പിച്ചില്ല; ക്ലിക്ക് ചെയ്യുക **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI-യിൽ നിന്ന്            | തെറ്റായ / കാലാവധി കഴിഞ്ഞ `OPENAI_API_KEY`                                |
| VS Code-ൽ “Dev container mounting…” കാണിക്കുന്നു   | ബ്രൗസർ ടാബ് പുതുക്കുക—Codespaces-ന് ചിലപ്പോൾ കണക്ഷൻ നഷ്ടപ്പെടാറുണ്ട്   |
| Notebook kernel കാണാനില്ല                   | Notebook മെനു ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-അധിഷ്ഠിത സിസ്റ്റങ്ങൾ:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **തിരുത്തുക: `.env` File**: തുറക്കുക: `.env` ഒരു ടെക്സ്റ്റ് എഡിറ്ററിൽ ഫയൽ (ഉദാ., VS Code, Notepad++, അല്ലെങ്കിൽ മറ്റേതെങ്കിലും എഡിറ്റർ). നിങ്ങളുടെ Microsoft Foundry Models എൻഡ്‌പോയിന്റും കീയും ചേർത്ത്, പ്ലേസ്‌ഹോൾഡറുകൾ മാറ്റി, താഴെപ്പറയുന്ന വരികൾ ഫയലിൽ ചേർക്കുക (കാണുക [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ഇവ ലഭിക്കുന്ന വിധത്തിന്:):

   > **കുറിപ്പ്:** ഉപയോഗിക്കുക: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ഹോസ്റ്റ് ചെയ്ത മോഡലുകൾക്കായി. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) മോഡൽ API കീകൾക്കുപകരം Microsoft Entra ID ഉപയോഗിക്കുന്നു; അതത് പാഠത്തിനുള്ളിലെ സജ്ജീകരണം പിന്തുടരുക.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **ഫയൽ സംരക്ഷിക്കുക**: മാറ്റങ്ങൾ സംരക്ഷിച്ച് ടെക്സ്റ്റ് എഡിറ്റർ അടയ്ക്കുക.

5. **ഇൻസ്റ്റാൾ ചെയ്യുക `python-dotenv`**: ഇതുവരെ ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ലെങ്കിൽ, ഇൻസ്റ്റാൾ ചെയ്യേണ്ടത് `python-dotenv` എൻവയോൺമെന്റ് വേരിയബിളുകൾ `.env` ഫയലിൽ നിന്ന് നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക് ലോഡ് ചെയ്യുന്നതിനുള്ള പാക്കേജ്. ഇത് ഇൻസ്റ്റാൾ ചെയ്യാൻ ഉപയോഗിക്കാവുന്നത് `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ എൻവയോൺമെന്റ് വേരിയബിളുകൾ ലോഡ് ചെയ്യുക**: നിങ്ങളുടെ Python സ്ക്രിപ്റ്റിൽ, ഉപയോഗിക്കുക: `python-dotenv` ഫയലിൽ നിന്നുള്ള എൻവയോൺമെന്റ് വേരിയബിളുകൾ ലോഡ് ചെയ്യാൻ പാക്കേജ് `.env` :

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

അത്രമാത്രം! നിങ്ങൾ വിജയകരമായി സൃഷ്ടിച്ചു: `.env` ഫയൽ, Microsoft Foundry Models ക്രെഡൻഷ്യലുകൾ ചേർത്തു, അവ നിങ്ങളുടെ Python ആപ്ലിക്കേഷനിലേക്ക് ലോഡ് ചെയ്തു.

## നിങ്ങളുടെ കമ്പ്യൂട്ടറിൽ ലോക്കലായി എങ്ങനെ പ്രവർത്തിപ്പിക്കാം

Python ഉദാഹരണങ്ങൾ ലോക്കലായി പ്രവർത്തിപ്പിക്കാൻ, [Python 3.14.11 ഇൻസ്റ്റാൾ ചെയ്യുക](https://www.python.org/downloads/release/python-31411/) ഇത് പിന്തുടരുക: [ലോക്കൽ സജ്ജീകരണ ഗൈഡ്](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ആണ് കോഴ്‌സിന്റെ ഏറ്റവും കുറഞ്ഞ പതിപ്പ്. Lesson 17-ന് അതിന്റേതായ ഡിപെൻഡൻസികളുണ്ട്; അതിന്റെ .NET ബദലിന് .NET 8 SDK-യോ അതിനുശേഷമുള്ള പതിപ്പോ ആവശ്യമാണ്.

തുടർന്ന് റിപ്പോ ഉപയോഗിക്കാൻ, അത് ക്ലോൺ ചെയ്യണം:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

എല്ലാം ചെക്ക് ഔട്ട് ചെയ്തുകഴിഞ്ഞാൽ, നിങ്ങൾക്ക് തുടങ്ങാം!

## ഐച്ഛിക ഘട്ടങ്ങൾ

### Miniconda ഇൻസ്റ്റാൾ ചെയ്യൽ

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ഇൻസ്റ്റാൾ ചെയ്യുന്നതിനുള്ള ലഘുവായ ഇൻസ്റ്റാളറാണ് [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, കൂടാതെ കുറച്ച് പാക്കേജുകൾ.
Conda ഒരു പാക്കേജ് മാനേജറാണ്; വ്യത്യസ്ത Python [**വെർച്വൽ എൻവയോൺമെന്റുകൾ**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) പാക്കേജുകൾ എന്നിവ സജ്ജീകരിക്കാനും അവയ്ക്കിടയിൽ മാറാനും ഇത് എളുപ്പമാക്കുന്നു. ഇതിലൂടെ ലഭ്യമല്ലാത്ത പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യാനും ഇത് ഉപകരിക്കും: `pip`.

ഇത് സജ്ജീകരിക്കാൻ [MiniConda ഇൻസ്റ്റാളേഷൻ ഗൈഡ്](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) പിന്തുടരാം.

Miniconda ഇൻസ്റ്റാൾ ചെയ്തുകഴിഞ്ഞാൽ, ക്ലോൺ ചെയ്യണം: [റിപ്പോസിറ്ററി](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ഇതുവരെ ചെയ്തിട്ടില്ലെങ്കിൽ)

നൽകിയിരിക്കുന്ന `.devcontainer/environment.yml` ഫയൽ ഉപയോഗിക്കുക. ഇത് ഏറ്റവും പുതിയ Python പതിപ്പ് തിരഞ്ഞെടുക്കുന്നു
Conda-യിലെ 3.14 പാച്ച് പതിപ്പുകളിൽ ലഭ്യമായത് `defaults` ചാനൽ:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Python.org-നെ അപേക്ഷിച്ച് Conda പതിപ്പുകൾ ലഭ്യമാകാൻ വൈകാം. കൃത്യമായ Python 3.14.11 പതിപ്പ് ഉപയോഗിക്കാൻ,
നേറ്റീവ് Python ഓപ്ഷൻ [ലോക്കൽ സജ്ജീകരണ ഗൈഡിൽ പിന്തുടരുക](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
സ്വന്തമായ ആവശ്യകതാ ഫയലുള്ള പാഠത്തിന്, വേറൊരു എൻവയോൺമെന്റ് സൃഷ്ടിച്ച്
ആ SDK സ്റ്റാക്കുകൾ കലർത്താതെ അവയുടെ ആവശ്യകതകൾ ഇൻസ്റ്റാൾ ചെയ്യുക.

അത് ചെയ്തുകഴിഞ്ഞാൽ, കമാൻഡ് ലൈനിലെ താഴെയുള്ള കമാൻഡുകൾ പ്രവർത്തിപ്പിച്ച് നിങ്ങളുടെ Conda എൻവയോൺമെന്റ് സൃഷ്ടിക്കാം/ടെർമിനലിൽ

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

പ്രശ്നങ്ങളുണ്ടെങ്കിൽ [Conda എൻവയോൺമെന്റുകൾക്കായുള്ള ഗൈഡ്](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) പരാമർശിക്കുക.

### Python പിന്തുണാ എക്സ്റ്റൻഷനോടൊപ്പം Visual Studio Code ഉപയോഗിക്കൽ

ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത് [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) എഡിറ്ററും [Python പിന്തുണാ എക്സ്റ്റൻഷനും](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ഈ കോഴ്‌സിനായി ഇൻസ്റ്റാൾ ചെയ്യുന്നതാണ്. എന്നിരുന്നാലും, ഇത് ഒരു ശുപാർശ മാത്രമാണ്; നിർബന്ധമായ ആവശ്യകതയല്ല

> **കുറിപ്പ്**: VS Code-ൽ കോഴ്‌സ് റിപ്പോസിറ്ററി തുറക്കുമ്പോൾ, കണ്ടെയ്‌നറിനുള്ളിൽ പ്രോജക്റ്റ് സജ്ജീകരിക്കാനുള്ള ഓപ്ഷൻ നിങ്ങൾക്കുണ്ടാകും. ഇതിന് കാരണം കോഴ്‌സ് റിപ്പോസിറ്ററിയിലുള്ള [പ്രത്യേക `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ഡയറക്ടറിയാണ്. ഇതിനെക്കുറിച്ച് പിന്നീട് കൂടുതൽ.

> **കുറിപ്പ്**: VS Code-ൽ നിങ്ങൾ ഡയറക്ടറി ക്ലോൺ ചെയ്ത് തുറന്നാൽ, Python പിന്തുണാ എക്സ്റ്റൻഷൻ ഇൻസ്റ്റാൾ ചെയ്യാൻ അത് സ്വയം നിർദേശിക്കും.

> **കുറിപ്പ്**: റിപ്പോസിറ്ററി കണ്ടെയ്‌നറിൽ വീണ്ടും തുറക്കാൻ VS Code നിർദേശിച്ചാൽ, ലോക്കലായി ഇൻസ്റ്റാൾ ചെയ്ത Python പതിപ്പ് ഉപയോഗിക്കുന്നതിന് ആ നിർദേശം നിരസിക്കുക.

### ബ്രൗസറിൽ Jupyter ഉപയോഗിക്കൽ

ഇതുപയോഗിച്ചും നിങ്ങൾക്ക് പ്രോജക്റ്റിൽ പ്രവർത്തിക്കാം: [Jupyter എൻവയോൺമെന്റ്](https://jupyter.org?WT.mc_id=academic-105485-koreyst) നേരിട്ട് നിങ്ങളുടെ ബ്രൗസറിൽ. ക്ലാസിക് Jupyter-യും [Jupyter Hub-ഉം](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) ഓട്ടോ-കംപ്ലീഷൻ, കോഡ് ഹൈലൈറ്റിംഗ് തുടങ്ങിയ സവിശേഷതകളുള്ള, വളരെ സൗകര്യപ്രദമായ വികസന എൻവയോൺമെന്റ് നൽകുന്നു.

Jupyter ലോക്കലായി ആരംഭിക്കാൻ, ടെർമിനലിലേക്ക് പോകുക/കമാൻഡ് ലൈനിൽ കോഴ്‌സ് ഡയറക്ടറിയിലേക്ക് നാവിഗേറ്റ് ചെയ്ത്, താഴെയുള്ളത് പ്രവർത്തിപ്പിക്കുക:

```bash
jupyter notebook
```

അല്ലെങ്കിൽ

```bash
jupyterhub
```

ഇത് ഒരു Jupyter ഇൻസ്റ്റൻസ് ആരംഭിക്കും; അതിലേക്ക് പ്രവേശിക്കാനുള്ള URL കമാൻഡ് ലൈൻ വിൻഡോയിൽ കാണിക്കും.

URL തുറന്നുകഴിഞ്ഞാൽ, കോഴ്‌സിന്റെ ഉള്ളടക്കപ്പട്ടിക കാണാനും ഏതെങ്കിലും `*.ipynb` ഫയലിലേക്ക് നാവിഗേറ്റ് ചെയ്യാനും കഴിയും. ഉദാഹരണത്തിന്, `08-building-search-applications/python/oai-solution.ipynb`.

### ഒരു കണ്ടെയ്‌നറിൽ പ്രവർത്തിപ്പിക്കൽ

നിങ്ങളുടെ കമ്പ്യൂട്ടറിലോ Codespace-ലോ എല്ലാം സജ്ജീകരിക്കുന്നതിന് പകരമായി, [കണ്ടെയ്‌നർ](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)ഉപയോഗിക്കാം. പ്രത്യേക `.devcontainer` കോഴ്‌സ് റിപ്പോസിറ്ററിയിലെ ഫോൾഡർ, കണ്ടെയ്‌നറിനുള്ളിൽ പ്രോജക്റ്റ് സജ്ജീകരിക്കാൻ VS Code-നെ പ്രാപ്തമാക്കുന്നു. Codespaces-ന് പുറത്ത് ഇത് ഉപയോഗിക്കാൻ Docker ഇൻസ്റ്റാൾ ചെയ്യേണ്ടിവരും; സത്യത്തിൽ, ഇതിന് കുറച്ച് പരിശ്രമം ആവശ്യമാണ്. അതിനാൽ കണ്ടെയ്‌നറുകളിൽ പ്രവർത്തിച്ച പരിചയമുള്ളവർക്ക് മാത്രമാണ് ഞങ്ങൾ ഇത് ശുപാർശ ചെയ്യുന്നത്.

GitHub Codespaces ഉപയോഗിക്കുമ്പോൾ നിങ്ങളുടെ API കീകൾ സുരക്ഷിതമായി സൂക്ഷിക്കാനുള്ള ഏറ്റവും നല്ല മാർഗങ്ങളിലൊന്ന് Codespace Secrets ഉപയോഗിക്കലാണ്. ഇതിനെക്കുറിച്ച് കൂടുതലറിയാൻ പിന്തുടരുക: [Codespaces രഹസ്യവിലകൾ കൈകാര്യം ചെയ്യുന്നതിനുള്ള](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) ഗൈഡ്.


## പാഠങ്ങളും സാങ്കേതിക ആവശ്യകതകളും

ഈ കോഴ്‌സിൽ ജനറേറ്റീവ് AI ആശയങ്ങൾ വിശദീകരിക്കുന്ന “Learn” പാഠങ്ങളും, പ്രായോഗിക കോഡ് ഉദാഹരണങ്ങളുള്ള “Build” പാഠങ്ങളും ഉണ്ട്; കഴിയുന്നിടത്തോളം അവ രണ്ടും **Python** യും **TypeScript** ഉപയോഗിക്കുന്നു.

കോഡിംഗ് പാഠങ്ങളിൽ പലതും Microsoft Foundry-യിലെ Azure OpenAI ഉപയോഗിക്കുന്നു. നിങ്ങൾക്ക് ഒരു Azure
സബ്‌സ്‌ക്രിപ്ഷൻ, യോഗ്യമായ മോഡൽ വിന്യാസം, ആ സാമ്പിൾ പിന്തുണയ്ക്കുന്ന പ്രാമാണീകരണ രീതി എന്നിവ ആവശ്യമാണ്
ആവശ്യമായിരിക്കും. മോഡൽ ലഭ്യത, മേഖല, ക്വോട്ട, ലൈഫ്‌സൈക്കിൾ എന്നിവ വ്യത്യാസപ്പെടും. പിന്തുടരുക:
[ദാതാവിന്റെ സജ്ജീകരണം](./03-providers.md?WT.mc_id=academic-105485-koreyst) എന്നതിനെ;
എല്ലാ റിസോഴ്‌സുകളും API കീകൾ അനുവദിക്കുമെന്നോ കാറ്റലോഗിലെ എല്ലാ മോഡലുകളും വിന്യസിക്കാനാകുമെന്നോ കരുതരുത്.

ഓരോ കോഡിംഗ് പാഠത്തിലും ഒരു `README.md` ഫയലും ഉൾപ്പെടുത്തിയിട്ടുണ്ട്; ഒന്നും പ്രവർത്തിപ്പിക്കാതെ തന്നെ കോഡും ഔട്ട്പുട്ടുകളും അതിൽ കാണാം.

## Azure OpenAI Service ആദ്യമായി ഉപയോഗിക്കുമ്പോൾ

Azure OpenAI സേവനത്തിൽ നിങ്ങൾ ആദ്യമായാണ് പ്രവർത്തിക്കുന്നതെങ്കിൽ, ഇതെങ്ങനെ ചെയ്യാമെന്നറിയാൻ ഈ ഗൈഡ് പിന്തുടരുക: [Azure OpenAI Service റിസോഴ്‌സ് സൃഷ്ടിച്ച് വിന്യസിക്കുക.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API ആദ്യമായി ഉപയോഗിക്കുമ്പോൾ

OpenAI API-യിൽ നിങ്ങൾ ആദ്യമായാണ് പ്രവർത്തിക്കുന്നതെങ്കിൽ, ഇതെങ്ങനെ ചെയ്യാമെന്നറിയാൻ ഈ ഗൈഡ് പിന്തുടരുക: [ഇന്റർഫേസ് സൃഷ്ടിക്കുകയും ഉപയോഗിക്കുകയും ചെയ്യുക.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുക

ഞങ്ങളുടെ ഔദ്യോഗിക [AI Community Discord സെർവറിൽ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടുന്നതിനായി ഞങ്ങൾ ചാനലുകൾ സൃഷ്ടിച്ചിട്ടുണ്ട്. ജനറേറ്റീവ് AI-യിൽ മുന്നേറാൻ ആഗ്രഹിക്കുന്ന സമാന ചിന്താഗതിക്കാരായ സംരംഭകർ, നിർമ്മാതാക്കൾ, വിദ്യാർത്ഥികൾ, മറ്റുള്ളവർ എന്നിവരുമായി ബന്ധപ്പെടാനുള്ള മികച്ച മാർഗമാണിത്.

[![Discord ചാനലിൽ ചേരുക](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

പഠിതാക്കളെ സഹായിക്കാൻ പ്രോജക്റ്റ് ടീമും ഈ Discord സെർവറിൽ ഉണ്ടായിരിക്കും.

## സംഭാവന ചെയ്യുക

ഈ കോഴ്‌സ് ഒരു ഓപ്പൺ സോഴ്‌സ് സംരംഭമാണ്. മെച്ചപ്പെടുത്തേണ്ട മേഖലകളോ പ്രശ്നങ്ങളോ കണ്ടാൽ, ദയവായി സൃഷ്ടിക്കുക: [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) അല്ലെങ്കിൽ രേഖപ്പെടുത്തുക: [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

എല്ലാ സംഭാവനകളും പ്രോജക്റ്റ് ടീം നിരീക്ഷിക്കും. ഓപ്പൺ സോഴ്‌സിലേക്ക് സംഭാവന ചെയ്യുന്നത് ജനറേറ്റീവ് AI മേഖലയിലെ നിങ്ങളുടെ കരിയർ വളർത്താനുള്ള മികച്ച മാർഗമാണ്.

മിക്ക സംഭാവനകൾക്കും Contributor License Agreement-നോട് നിങ്ങൾ സമ്മതിക്കേണ്ടതുണ്ട് (CLA) നിങ്ങളുടെ സംഭാവന ഉപയോഗിക്കാനുള്ള അവകാശം ഞങ്ങൾക്ക് നൽകാനുള്ള അധികാരം നിങ്ങൾക്കുണ്ടെന്നും നിങ്ങൾ അത് നൽകുന്നുവെന്നും പ്രഖ്യാപിക്കുന്നതാണ്. വിശദാംശങ്ങൾക്ക് സന്ദർശിക്കുക: [CLA, Contributor License Agreement വെബ്സൈറ്റ്](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

പ്രധാനപ്പെട്ടത്: ഈ റിപ്പോയിലെ വാചകം വിവർത്തനം ചെയ്യുമ്പോൾ, മെഷീൻ വിവർത്തനം ഉപയോഗിക്കരുത്. കമ്മ്യൂണിറ്റി വിവർത്തനങ്ങൾ പരിശോധിക്കുന്നതിനാൽ, നിങ്ങൾക്ക് പ്രാവീണ്യമുള്ള ഭാഷകളിലേക്കുള്ള വിവർത്തനങ്ങൾക്കു മാത്രമേ സന്നദ്ധരാകാവൂ.

നിങ്ങൾ ഒരു pull request സമർപ്പിക്കുമ്പോൾ, CLA നൽകേണ്ടതുണ്ടോ എന്ന് CLA-bot സ്വയം നിർണയിക്കുകയും PR-നെ ഉചിതമായ രീതിയിൽ അടയാളപ്പെടുത്തുകയും ചെയ്യും (ഉദാ., ലേബൽ, കമന്റ്). ബോട്ട് നൽകുന്ന നിർദേശങ്ങൾ പിന്തുടരുക. ഞങ്ങളുടെ CLA ഉപയോഗിക്കുന്ന എല്ലാ റിപ്പോസിറ്ററികളിലും ഇത് ഒരിക്കൽ മാത്രം ചെയ്താൽ മതി.

ഈ പ്രോജക്റ്റ് സ്വീകരിച്ചിരിക്കുന്നത് [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)ആണ്. കൂടുതൽ വിവരങ്ങൾക്ക് Code of Conduct FAQ വായിക്കുക, അല്ലെങ്കിൽ ബന്ധപ്പെടുക: [Email opencode](mailto:opencode@microsoft.com) കൂടുതൽ ചോദ്യങ്ങളോ അഭിപ്രായങ്ങളോ ഉണ്ടെങ്കിൽ.

## നമുക്ക് തുടങ്ങാം

ഈ കോഴ്‌സ് പൂർത്തിയാക്കാൻ ആവശ്യമായ ഘട്ടങ്ങൾ നിങ്ങൾ പൂർത്തിയാക്കിയതിനാൽ, ഇനി നമുക്ക് ... ഒരു [ജനറേറ്റീവ് AI-യെയും LLM-കളെയും കുറിച്ചുള്ള പരിചയം](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->