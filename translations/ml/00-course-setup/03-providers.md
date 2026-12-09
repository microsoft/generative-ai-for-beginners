# ഒരു LLM ദാതാവിനെ തിരഞ്ഞെടുക്കലും കോൺഫിഗർ ചെയ്യലും 🔑

അസൈൻമെന്റുകൾ **ആവശ്യമെങ്കിൽ** ഒന്നോ അതിലധികമോ Large Language Model (LLM) ഡിപ്ലോയ്‌മെന്റുകൾക്കൊപ്പം പ്രവർത്തിക്കാൻ OpenAI, Azure അല്ലെങ്കിൽ Hugging Face പോലുള്ള പിന്തുണയുള്ള സേവന ദാതാവ് വഴി സജ്ജീകരിക്കാം. ഇവ ഒരു _ഹോസ്റ്റ് ചെയ്ത എൻഡ്‌പോയിന്റ്_ (API) നൽകുന്നു; ശരിയായ ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ച് ഇത് പ്രോഗ്രാം വഴി ആക്‌സസ് ചെയ്യാം (API കീ അല്ലെങ്കിൽ ടോക്കൺ). ഈ കോഴ്‌സിൽ നമ്മൾ ചർച്ച ചെയ്യുന്ന ദാതാക്കൾ:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) പ്രധാന GPT ശ്രേണി ഉൾപ്പെടെ വിവിധ മോഡലുകൾക്കായി.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) എന്റർപ്രൈസ് ആവശ്യങ്ങൾക്ക് പ്രാധാന്യം നൽകുന്ന OpenAI മോഡലുകൾക്കായി
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft തുടങ്ങിയവയുടെ മോഡലുകൾക്കായി; എൻഡ്‌പോയിന്റ് പിന്തുണയ്ക്കുന്നതനുസരിച്ച് Microsoft Entra ID അല്ലെങ്കിൽ റിസോഴ്‌സ് API കീ പ്രാമാണീകരണം ഉപയോഗിക്കുന്നു
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ഓപ്പൺ സോഴ്‌സ് മോഡലുകൾക്കും ഇൻഫറൻസ് സെർവറിനുമായി
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) അല്ലെങ്കിൽ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ക്ലൗഡ് സബ്‌സ്‌ക്രിപ്ഷൻ ആവശ്യമില്ലാതെ മോഡലുകൾ പൂർണമായും ഓഫ്‌ലൈനായി നിങ്ങളുടെ ഉപകരണത്തിൽ പ്രവർത്തിപ്പിക്കാനാണ് താൽപര്യമെങ്കിൽ

**ഈ പരിശീലനങ്ങൾക്ക് നിങ്ങളുടെ സ്വന്തം അക്കൗണ്ടുകൾ ഉപയോഗിക്കേണ്ടതുണ്ട്**. അസൈൻമെന്റുകൾ നിർബന്ധമല്ല. അതിനാൽ നിങ്ങളുടെ താൽപര്യമനുസരിച്ച് ദാതാക്കളിൽ ഒന്നോ എല്ലാമോ സജ്ജീകരിക്കാം; ഒന്നും സജ്ജീകരിക്കാതിരിക്കുകയുമാകാം. സൈൻ അപ്പിനുള്ള ചില നിർദേശങ്ങൾ:

| സൈൻ അപ്പ് | ചെലവ് | API കീ | പ്ലേഗ്രൗണ്ട് | അഭിപ്രായങ്ങൾ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [നിരക്കുകൾ](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [പ്രോജക്റ്റ് അടിസ്ഥാനത്തിൽ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [കോഡ് ആവശ്യമില്ല, വെബ്](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | ഒന്നിലധികം മോഡലുകൾ ലഭ്യമാണ് |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [നിരക്കുകൾ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK ക്വിക്ക്സ്റ്റാർട്ട്](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio ക്വിക്ക്സ്റ്റാർട്ട്](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ആക്‌സസിനായി മുൻകൂട്ടി അപേക്ഷിക്കണം](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [നിരക്കുകൾ](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [പ്രോജക്റ്റ് സജ്ജീകരണം](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry പ്ലേഗ്രൗണ്ട്](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure സബ്‌സ്‌ക്രിപ്ഷൻ ആവശ്യമാണ്; മോഡൽ/ടൂൾ നിരക്കുകൾ, ട്രയൽ യോഗ്യത, ക്വാട്ടകൾ എന്നിവ പരിശോധിക്കുക |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [നിരക്കുകൾ](https://huggingface.co/pricing) | [ആക്‌സസ് ടോക്കണുകൾ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat-ൽ പരിമിതമായ മോഡലുകളേയുള്ളൂ](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | സൗജന്യം (നിങ്ങളുടെ ഉപകരണത്തിൽ പ്രവർത്തിക്കുന്നു) | ആവശ്യമില്ല | [ലോക്കൽ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | പൂർണമായും ഓഫ്‌ലൈൻ, OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന എൻഡ്‌പോയിന്റ് |
| | | | | |

വിവിധ ദാതാക്കളോടൊപ്പം ഉപയോഗിക്കുന്നതിന് ഈ റിപ്പോസിറ്ററി _കോൺഫിഗർ ചെയ്യാൻ_ താഴെയുള്ള നിർദേശങ്ങൾ പിന്തുടരുക. ഒരു പ്രത്യേക ദാതാവ് ആവശ്യമുള്ള അസൈൻമെന്റുകളുടെ ഫയൽനാമത്തിൽ ഈ ടാഗുകളിലൊന്ന് ഉണ്ടാകും:

- `aoai` - Azure OpenAI എൻഡ്‌പോയിന്റും കീയും ആവശ്യമാണ്
- `oai` - OpenAI എൻഡ്‌പോയിന്റും കീയും ആവശ്യമാണ്
- `hf` - Hugging Face ടോക്കൺ ആവശ്യമാണ്
- `githubmodels` - പഴയ ഫയൽനാമ പ്രിഫിക്സ്; മൈഗ്രേറ്റ് ചെയ്ത ഈ സാമ്പിളുകൾക്ക് Microsoft Foundry Models എൻഡ്‌പോയിന്റും കീയും ആവശ്യമാണ്

നിങ്ങൾക്ക് ഒരു ദാതാവിനെയോ എല്ലാ ദാതാക്കളെയോ കോൺഫിഗർ ചെയ്യാം; ആരെയും കോൺഫിഗർ ചെയ്യാതിരിക്കുകയുമാകാം. ക്രെഡൻഷ്യലുകൾ ഇല്ലെങ്കിൽ ബന്ധപ്പെട്ട അസൈൻമെന്റുകൾ പിശക് കാണിക്കും.

## സൃഷ്ടിക്കുക: `.env` ഫയൽ

മുകളിലുള്ള മാർഗനിർദേശങ്ങൾ നിങ്ങൾ ഇതിനകം വായിക്കുകയും ബന്ധപ്പെട്ട ദാതാവിൽ സൈൻ അപ്പ് ചെയ്ത് ആവശ്യമായ പ്രാമാണീകരണ ക്രെഡൻഷ്യലുകൾ നേടുകയും ചെയ്തിട്ടുണ്ടെന്ന് ഞങ്ങൾ കരുതുന്നു (API_KEY അല്ലെങ്കിൽ ടോക്കൺ). Azure OpenAI-യുടെ കാര്യത്തിൽ, സാധുവായ ഒരു Azure OpenAI Service ഡിപ്ലോയ്‌മെന്റും നിങ്ങൾക്കുണ്ടെന്ന് ഞങ്ങൾ കരുതുന്നു (എൻഡ്‌പോയിന്റ്) അതിൽ ചാറ്റ് കംപ്ലീഷനായി കുറഞ്ഞത് ഒരു GPT മോഡലെങ്കിലും ഡിപ്ലോയ് ചെയ്തിരിക്കണം.

അടുത്ത ഘട്ടമായി നിങ്ങളുടെ **ലോക്കൽ എൻവയൺമെന്റ് വേരിയബിളുകൾ** ഇനിപ്പറയുന്ന രീതിയിൽ കോൺഫിഗർ ചെയ്യുക:

1. റൂട്ട് ഫോൾഡറിൽ ഒരു `.env.copy` ഫയൽ തിരയുക; അതിലെ ഉള്ളടക്കം ഇങ്ങനെയായിരിക്കണം:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. താഴെയുള്ള കമാൻഡ് ഉപയോഗിച്ച് ആ ഫയൽ ഇതിലേക്ക് പകർത്തുക: `.env` . ഈ ഫയൽ _gitignore-ൽ ഉൾപ്പെടുത്തിയിരിക്കുന്നു_, അതിനാൽ രഹസ്യ വിവരങ്ങൾ സുരക്ഷിതമായി നിലനിൽക്കും.

   ```bash
   cp .env.copy .env
   ```

3. മൂല്യങ്ങൾ പൂരിപ്പിക്കുക (ഇതിന്റെ വലതുവശത്തുള്ള പ്ലേസ്‌ഹോൾഡറുകൾ മാറ്റി നൽകുക: `=`) അടുത്ത വിഭാഗത്തിൽ വിവരിച്ചിരിക്കുന്നതുപോലെ.

4. (ഓപ്ഷൻ) നിങ്ങൾ GitHub Codespaces ഉപയോഗിക്കുന്നുവെങ്കിൽ, എൻവയൺമെന്റ് വേരിയബിളുകൾ ഈ റിപ്പോസിറ്ററിയുമായി ബന്ധപ്പെട്ട _Codespaces രഹസ്യങ്ങളായി_ സംരക്ഷിക്കാം. അങ്ങനെയെങ്കിൽ ഒരു ലോക്കൽ .env ഫയൽ സജ്ജീകരിക്കേണ്ടതില്ല. **എന്നിരുന്നാലും, ഈ ഓപ്ഷൻ GitHub Codespaces ഉപയോഗിക്കുമ്പോൾ മാത്രമേ പ്രവർത്തിക്കൂ എന്നത് ശ്രദ്ധിക്കുക.** പകരം Docker Desktop ഉപയോഗിക്കുകയാണെങ്കിൽ .env ഫയൽ സജ്ജീകരിക്കേണ്ടതുണ്ട്.

## പൂരിപ്പിക്കുക: `.env` ഫയൽ

വേരിയബിളുകൾ എന്തിനെ പ്രതിനിധീകരിക്കുന്നു എന്ന് മനസ്സിലാക്കാൻ അവയുടെ പേരുകൾ ഒന്ന് പരിശോധിക്കാം:

| വേരിയബിൾ  | വിവരണം  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | നിങ്ങളുടെ പ്രൊഫൈലിൽ സജ്ജീകരിച്ച യൂസർ ആക്‌സസ് ടോക്കൺ ആണിത് |
| OPENAI_API_KEY | Azure ഇതര OpenAI എൻഡ്‌പോയിന്റുകൾക്കായി സേവനം ഉപയോഗിക്കാനുള്ള അംഗീകാര കീ ആണിത് |
| AZURE_OPENAI_API_KEY | ആ സേവനം ഉപയോഗിക്കാനുള്ള അംഗീകാര കീ ആണിത് |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI റിസോഴ്‌സിനായി ഡിപ്ലോയ് ചെയ്ത എൻഡ്‌പോയിന്റ് ആണിത് |
| AZURE_OPENAI_DEPLOYMENT | ഇത് _ടെക്സ്റ്റ് ജനറേഷൻ_ മോഡൽ ഡിപ്ലോയ്‌മെന്റ് എൻഡ്‌പോയിന്റാണ് |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ഇത് _ടെക്സ്റ്റ് എംബെഡ്ഡിംഗ്സ്_ മോഡൽ ഡിപ്ലോയ്‌മെന്റ് എൻഡ്‌പോയിന്റാണ് |
| AZURE_INFERENCE_ENDPOINT | നിങ്ങളുടെ Microsoft Foundry റിസോഴ്‌സിന്റെ അടിസ്ഥാന എൻഡ്‌പോയിന്റ് ആണിത് (ഉദാ. `https://<resource-name>.services.ai.azure.com`), ഇത് Microsoft Foundry Models-നായി ഉപയോഗിക്കുന്നു. സാമ്പിളുകൾ ഇതിലേക്ക് ചേർക്കുന്നത് `/openai/v1/` ആണ് |
| AZURE_INFERENCE_CREDENTIAL | നിങ്ങളുടെ Microsoft Foundry പ്രോജക്റ്റിന്റെ API കീ ആണിത് |
| | |

ശ്രദ്ധിക്കുക: അവസാനത്തെ രണ്ട് Azure OpenAI വേരിയബിളുകൾ യഥാക്രമം ചാറ്റ് കംപ്ലീഷനുള്ള ഡിഫോൾട്ട് മോഡലിനെയും (ടെക്സ്റ്റ് ജനറേഷൻ) വെക്റ്റർ സെർച്ചിനുള്ള ഡിഫോൾട്ട് മോഡലിനെയും സൂചിപ്പിക്കുന്നു (എംബെഡ്ഡിംഗ്സ്) . ഇവ സജ്ജീകരിക്കാനുള്ള നിർദേശങ്ങൾ ബന്ധപ്പെട്ട അസൈൻമെന്റുകളിൽ നൽകും.

## Azure OpenAI കോൺഫിഗർ ചെയ്യുക: പോർട്ടലിൽ നിന്ന്

> **ശ്രദ്ധിക്കുക:** Azure OpenAI Service ഇപ്പോൾ ഇതിന്റെ ഭാഗമാണ്: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). റിസോഴ്‌സുകളും ഡിപ്ലോയ്‌മെന്റുകളും ഇപ്പോഴും Azure Portal-ൽ കാണാം, എന്നാൽ ദൈനംദിന മോഡൽ മാനേജ്‌മെന്റ് (ഡിപ്ലോയ്‌മെന്റുകൾ, പ്ലേഗ്രൗണ്ട്, മോണിറ്ററിംഗ്) ഇപ്പോൾ പഴയ സ്വതന്ത്രമായ "Azure OpenAI Studio"-ക്കു പകരം Foundry പോർട്ടലിലാണ് നടക്കുന്നത്.

Azure OpenAI എൻഡ്‌പോയിന്റും കീ മൂല്യങ്ങളും ഇവിടെ കണ്ടെത്താം: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) അതുകൊണ്ട് അവിടെ നിന്ന് തുടങ്ങാം.

1. ഇവിടേക്ക് പോകുക: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. സൈഡ്‌ബാറിലെ **Keys and Endpoint** ഓപ്ഷനിൽ ക്ലിക്ക് ചെയ്യുക (ഇടതുവശത്തെ മെനു).
1. ക്ലിക്ക് ചെയ്യുക: **Show Keys** - തുടർന്ന് KEY 1, KEY 2, Endpoint എന്നിവ കാണും.
1. ഇതിനായി KEY 1 മൂല്യം ഉപയോഗിക്കുക: AZURE_OPENAI_API_KEY
1. ഇതിനായി Endpoint മൂല്യം ഉപയോഗിക്കുക: AZURE_OPENAI_ENDPOINT

അടുത്തതായി, ഡിപ്ലോയ് ചെയ്ത പ്രത്യേക മോഡലുകളുടെ എൻഡ്‌പോയിന്റുകൾ ആവശ്യമാണ്.

1. Azure OpenAI റിസോഴ്‌സിന്റെ സൈഡ്‌ബാറിലെ **Model deployments** ഓപ്ഷനിൽ ക്ലിക്ക് ചെയ്യുക (ഇടതുവശത്തെ മെനു) .
1. തുറക്കുന്ന പേജിൽ ക്ലിക്ക് ചെയ്യുക: **Go to Microsoft Foundry portal** (അല്ലെങ്കിൽ **Manage Deployments**, നിങ്ങളുടെ റിസോഴ്‌സ് തരം അനുസരിച്ച്)

ഇത് നിങ്ങളെ Microsoft Foundry പോർട്ടലിലേക്ക് കൊണ്ടുപോകും; താഴെ വിവരിച്ചിരിക്കുന്നതുപോലെ അവിടെ നിന്ന് മറ്റ് മൂല്യങ്ങൾ കണ്ടെത്താം.

## Azure OpenAI കോൺഫിഗർ ചെയ്യുക: Microsoft Foundry പോർട്ടലിൽ നിന്ന്

1. മുകളിൽ വിവരിച്ചതുപോലെ [Microsoft Foundry പോർട്ടലിലേക്ക്](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **നിങ്ങളുടെ റിസോഴ്‌സിൽ നിന്ന്** പോകുക.
1. നിലവിൽ ഡിപ്ലോയ് ചെയ്ത മോഡലുകൾ കാണാൻ **Deployments** ടാബിൽ ക്ലിക്ക് ചെയ്യുക (ഇടതുവശത്തെ സൈഡ്‌ബാർ) .
1. ആവശ്യമുള്ള മോഡൽ ഡിപ്ലോയ് ചെയ്തിട്ടില്ലെങ്കിൽ, **Deploy model** ഉപയോഗിച്ച് ഇത് ഇവിടെ നിന്ന് ഡിപ്ലോയ് ചെയ്യുക: [മോഡൽ കാറ്റലോഗ്](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. നിങ്ങൾക്ക് ഒരു _ടെക്സ്റ്റ് ജനറേഷൻ_ മോഡൽ ആവശ്യമാണ് - ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത്: **gpt-5-mini**
1. നിങ്ങൾക്ക് ഒരു _ടെക്സ്റ്റ് എംബെഡ്ഡിംഗ്_ മോഡൽ ആവശ്യമാണ് - ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത് **text-embedding-3-small**

ഇപ്പോൾ ഉപയോഗിച്ച _Deployment name_ പ്രതിഫലിപ്പിക്കുന്നതിന് എൻവയൺമെന്റ് വേരിയബിളുകൾ പുതുക്കുക. നിങ്ങൾ വ്യക്തമായി മാറ്റിയിട്ടില്ലെങ്കിൽ ഇത് സാധാരണയായി മോഡലിന്റെ പേരുതന്നെയായിരിക്കും. ഉദാഹരണത്തിന്, ഇങ്ങനെയായിരിക്കാം:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**പൂർത്തിയാകുമ്പോൾ .env ഫയൽ സംരക്ഷിക്കാൻ മറക്കരുത്**. ഇപ്പോൾ ഫയലിൽ നിന്ന് പുറത്തുകടന്ന് നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിക്കാനുള്ള നിർദേശങ്ങളിലേക്ക് മടങ്ങാം.

## OpenAI കോൺഫിഗർ ചെയ്യുക: പ്രൊഫൈലിൽ നിന്ന്

നിങ്ങളുടെ OpenAI API കീ ഇവിടെ കണ്ടെത്താം: [OpenAI അക്കൗണ്ട്](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). അക്കൗണ്ട് ഇല്ലെങ്കിൽ സൈൻ അപ്പ് ചെയ്ത് ഒരു API കീ സൃഷ്ടിക്കാം. കീ ലഭിച്ചുകഴിഞ്ഞാൽ അത് ഉപയോഗിച്ച് `OPENAI_API_KEY` വേരിയബിൾ പൂരിപ്പിക്കാം, ഈ `.env` ഫയലിൽ.

## Hugging Face കോൺഫിഗർ ചെയ്യുക: പ്രൊഫൈലിൽ നിന്ന്

നിങ്ങളുടെ Hugging Face ടോക്കൺ പ്രൊഫൈലിലെ ഈ വിഭാഗത്തിൽ കണ്ടെത്താം: [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). ഇവ പരസ്യമായി പോസ്റ്റ് ചെയ്യുകയോ പങ്കിടുകയോ ചെയ്യരുത്. പകരം, ഈ പ്രോജക്റ്റിൽ ഉപയോഗിക്കാൻ ഒരു പുതിയ ടോക്കൺ സൃഷ്ടിച്ച് അത് `.env` ഫയലിലെ `HUGGING_FACE_API_KEY` വേരിയബിളിലേക്ക് പകർത്തുക. _ശ്രദ്ധിക്കുക:_ സാങ്കേതികമായി ഇതൊരു API കീ അല്ല, എന്നാൽ പ്രാമാണീകരണത്തിനായി ഉപയോഗിക്കുന്നതിനാൽ സ്ഥിരതയ്ക്കായി അതേ നാമകരണ രീതി പിന്തുടരുന്നു.

## Microsoft Foundry Models കോൺഫിഗർ ചെയ്യുക: പോർട്ടലിൽ നിന്ന്

> **ശ്രദ്ധിക്കുക:** Microsoft Foundry Models ഒന്നിലധികം ദാതാക്കളുടെ മോഡൽ കാറ്റലോഗ് നൽകുന്നു. ഉപയോഗം സൗജന്യമായിരിക്കണമെന്നില്ല: സബ്‌സ്‌ക്രിപ്ഷൻ ബില്ലിംഗ്, മോഡൽ നിരക്കുകൾ, ക്വാട്ടകൾ എന്നിവ പരിശോധിക്കുക. നിലവിലുള്ള കോഴ്‌സ് സാമ്പിളുകൾ ഒരു റിസോഴ്‌സിന്റെ `/openai/v1/` എൻഡ്‌പോയിന്റ് വഴി സ്റ്റാൻഡേർഡ് OpenAI SDK ഉപയോഗിക്കുന്നു.

1. ഇവിടേക്ക് പോകുക: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) എന്നിട്ട് സൃഷ്ടിക്കുക (അല്ലെങ്കിൽ തുറക്കുക) ഒരു Foundry പ്രോജക്റ്റ്.
1. ഇത് പരിശോധിക്കുക: [മോഡൽ കാറ്റലോഗ്](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) എന്നിട്ട് ഒരു മോഡൽ ഡിപ്ലോയ് ചെയ്യുക, ഉദാഹരണത്തിന് `gpt-5-mini`.
1. പ്രോജക്റ്റിന്റെ **Overview** പേജിൽ നിന്ന് **endpoint** ഉം **API key**.
1. ഈ വേരിയബിളിനായി കീ മൂല്യം ഉപയോഗിക്കുക: `AZURE_INFERENCE_CREDENTIAL` ഇതിനായി റിസോഴ്‌സിന്റെ അടിസ്ഥാന URL-ഉം ഉപയോഗിക്കുക: `AZURE_INFERENCE_ENDPOINT` നിങ്ങളുടെ `.env` ഫയലിൽ - `https://<resource-name>.services.ai.azure.com`മാത്രം, `/models` അല്ലെങ്കിൽ `/api/projects/...` സഫിക്സ് ഒന്നുമില്ലാതെ. സാമ്പിളുകൾ ഇതിലേക്ക് ചേർക്കുന്നത് `/openai/v1/` ആണ്; അവ ഉപയോഗിക്കുന്നത് `openai` SDK ആയതിനാൽ ഒരേ എൻഡ്‌പോയിന്റ് OpenAI മോഡലുകൾക്കും (ഉദാ. `gpt-5-mini`) മറ്റ് കാറ്റലോഗ് മോഡലുകൾക്കും പ്രവർത്തിക്കും (ഉദാ. `Llama-3.3-70B-Instruct`).

### പാഠം 17: കീയില്ലാത്ത ഏജന്റ് സജ്ജീകരണം

[പാഠം 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ഉപയോഗിക്കുന്നത് **പ്രോജക്റ്റ്
എൻഡ്‌പോയിന്റാണ്**, മുകളിലെ റിസോഴ്‌സ് അടിസ്ഥാന URL അല്ല. ഇതിന് Python 3.11+ ആവശ്യമാണ് (അല്ലെങ്കിൽ .NET 8
SDK), ഒരു മോഡൽ ഡിപ്ലോയ്‌മെന്റ്, കൂടാതെ **Foundry User** റോളുള്ള ഒരു Entra ഐഡന്റിറ്റി
(മുമ്പ് **Azure AI User**) ഉചിതമായ
സ്കോപ്പിൽ ആവശ്യമാണ്. റിസോഴ്‌സ്/ഡിപ്ലോയ്‌മെന്റ് സൃഷ്ടിക്കാൻ അധിക അനുമതികൾ ആവശ്യമാണ്.
ഇത് പിന്തുടരുക: [Foundry റിസോഴ്‌സ് ക്വിക്ക്സ്റ്റാർട്ട്](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

പ്രവർത്തിപ്പിക്കുക: `az login`, നിങ്ങളുടെ സബ്‌സ്‌ക്രിപ്ഷൻ തിരഞ്ഞെടുക്കുക, തുടർന്ന് പാഠം 17-ലെ
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ഇതിലേക്ക് പകർത്തുക: `.env` ആ പാഠത്തിന്റെ ഡയറക്ടറിയിൽ:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework ഇതിലേക്ക് ചേർക്കുന്നതിനുപകരം പാഠത്തിനായി നിശ്ചിത പതിപ്പുകളോടെ നൽകിയ ആവശ്യകതകൾ ഇൻസ്റ്റാൾ ചെയ്യുക:
കോഴ്‌സ് മുഴുവനും ഉപയോഗിക്കുന്ന എൻവയൺമെന്റ്. ഉദാഹരണങ്ങൾ Python-ൽ `AzureCliCredential` ഉം
`DefaultAzureCredential` .NET-ൽ ഉപയോഗിക്കുന്നു. ഡിപ്ലോയ് ചെയ്ത ആപ്ലിക്കേഷനുകൾക്കായി ഒരു നിയന്ത്രിത
ഐഡന്റിറ്റി വ്യക്തമായി കോൺഫിഗർ ചെയ്യുക. മോഡൽ API കീയോ GitHub ക്രെഡൻഷ്യലോ ആവശ്യമില്ല.

## ഓഫ്‌ലൈൻ / ലോക്കൽ ദാതാക്കൾ

ക്ലൗഡ് സബ്‌സ്‌ക്രിപ്ഷൻ തീരെ ഉപയോഗിക്കാൻ താൽപര്യമില്ലെങ്കിൽ, പൊരുത്തപ്പെടുന്ന ഓപ്പൺ മോഡലുകൾ നിങ്ങളുടെ ഉപകരണത്തിൽ നേരിട്ട് പ്രവർത്തിപ്പിക്കാം:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft-ന്റെ ഓൺ-ഡിവൈസ് റൺടൈം. ഇത് മികച്ച എക്സിക്യൂഷൻ പ്രൊവൈഡറെ സ്വയമേവ തിരഞ്ഞെടുക്കുന്നു (NPU, GPU, അല്ലെങ്കിൽ CPU) കൂടാതെ OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന ഒരു എൻഡ്‌പോയിന്റ് നൽകുന്നു. അതിനാൽ ഈ കോഴ്‌സിലെ മിക്ക സാമ്പിൾ കോഡുകളും ചെറിയ മാറ്റങ്ങളോടെ വീണ്ടും ഉപയോഗിക്കാം. ആരംഭിക്കാൻ കാണുക: [Foundry Local ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) അല്ലെങ്കിൽ ഇതുപയോഗിച്ച് ഇൻസ്റ്റാൾ ചെയ്യുക: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral, Gemma പോലുള്ള ഓപ്പൺ മോഡലുകൾ ലോക്കലായി പ്രവർത്തിപ്പിക്കാനുള്ള ജനപ്രിയ ബദൽ.

കാണുക: [പാഠം 19: SLM-കൾ ഉപയോഗിച്ച് നിർമ്മിക്കൽ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) രണ്ട് ഓപ്ഷനുകളും ഉപയോഗിച്ചുള്ള പ്രായോഗിക ഉദാഹരണങ്ങൾക്കായി.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->