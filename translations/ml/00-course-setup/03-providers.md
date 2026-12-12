# LLM ദാതാവിനെ തിരഞ്ഞെടുക്കലും ക്രമീകരിക്കലും 🔑

അസൈൻമെന്റുകൾ **സജ്ജീകരിക്കാനും** ഒന്നോ അതിലധികമോ ലാർജ് ലാംഗ്വേജ് മോഡൽ (LLM) OpenAI, Azure അല്ലെങ്കിൽ Hugging Face പോലുള്ള പിന്തുണയുള്ള സേവനദാതാവിലൂടെ വിന്യസിക്കാം. ഇവ നൽകുന്നത് _ഹോസ്റ്റ് ചെയ്ത എൻഡ്‌പോയിന്റാണ്_ (API) ശരിയായ ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ച് പ്രോഗ്രാമാറ്റിക്കായി നമുക്ക് ആക്‌സസ് ചെയ്യാവുന്നത് (API കീ അല്ലെങ്കിൽ ടോക്കൺ)ആണ്. ഈ കോഴ്‌സിൽ, ഈ ദാതാക്കളെക്കുറിച്ചാണ് നമ്മൾ ചർച്ച ചെയ്യുന്നത്:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) പ്രധാന GPT സീരീസ് ഉൾപ്പെടെ വൈവിധ്യമാർന്ന മോഡലുകളോടെ.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) എന്റർപ്രൈസ് ഉപയോഗത്തിനുള്ള സജ്ജതയ്ക്ക് മുൻഗണന നൽകി OpenAI മോഡലുകൾക്കായി
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft എന്നിവയുടെയും മറ്റും മോഡലുകൾക്കായി; എൻഡ്‌പോയിന്റ് പിന്തുണയ്ക്കുന്നതനുസരിച്ച് Microsoft Entra ID അല്ലെങ്കിൽ റിസോഴ്‌സ് API കീ ഉപയോഗിച്ചുള്ള പ്രാമാണീകരണം ലഭ്യമാണ്
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) ഓപ്പൺ-സോഴ്‌സ് മോഡലുകൾക്കും ഇൻഫറൻസ് സെർവറിനുമായി
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) അല്ലെങ്കിൽ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ക്ലൗഡ് സബ്‌സ്‌ക്രിപ്ഷൻ ആവശ്യമില്ലാതെ മോഡലുകൾ സ്വന്തം ഉപകരണത്തിൽ പൂർണമായും ഓഫ്‌ലൈനായി പ്രവർത്തിപ്പിക്കാനാണ് നിങ്ങൾ ആഗ്രഹിക്കുന്നതെങ്കിൽ

**ഈ അഭ്യാസങ്ങൾക്കായി നിങ്ങൾ സ്വന്തം അക്കൗണ്ടുകൾ ഉപയോഗിക്കേണ്ടതുണ്ട്**. അസൈൻമെന്റുകൾ ഐച്ഛികമാണ്. അതിനാൽ നിങ്ങളുടെ താൽപ്പര്യങ്ങൾക്കനുസരിച്ച് ഒന്നോ, എല്ലാമോ, ഒന്നുമില്ലാതെയോ ദാതാക്കളെ സജ്ജീകരിക്കാം. സൈൻ അപ്പ് ചെയ്യുന്നതിനുള്ള ചില മാർഗനിർദേശങ്ങൾ:

| സൈൻ അപ്പ് | ചെലവ് | API കീ | പ്ലേഗ്രൗണ്ട് | കുറിപ്പുകൾ |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [വിലനിർണ്ണയം](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [പ്രോജക്റ്റ് അടിസ്ഥാനത്തിൽ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [കോഡ് വേണ്ട, വെബ്](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | ഒന്നിലധികം മോഡലുകൾ ലഭ്യം |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [വിലനിർണ്ണയം](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK ദ്രുതാരംഭം](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio ദ്രുതാരംഭം](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [മുൻകൂട്ടി പ്രവേശനത്തിന് അപേക്ഷിക്കണം](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [വിലനിർണ്ണയം](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [പ്രോജക്റ്റ് സജ്ജീകരണം](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure സബ്‌സ്‌ക്രിപ്ഷൻ ആവശ്യമാണ്; മോഡലിന്റെ/ടൂൾ ചാർജുകൾ, ട്രയലിനുള്ള യോഗ്യത, ക്വാട്ടകൾ എന്നിവ പരിശോധിക്കുക |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [വിലനിർണ്ണയം](https://huggingface.co/pricing) | [ആക്‌സസ് ടോക്കണുകൾ](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat-ൽ പരിമിതമായ മോഡലുകളേ ഉള്ളൂ](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | സൗജന്യം (നിങ്ങളുടെ ഉപകരണത്തിൽ പ്രവർത്തിക്കുന്നു) | ആവശ്യമില്ല | [ലോക്കൽ CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | പൂർണമായും ഓഫ്‌ലൈനായ, OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന എൻഡ്‌പോയിന്റ് |
| | | | | |

വ്യത്യസ്ത ദാതാക്കളോടൊപ്പം ഉപയോഗിക്കാൻ ഈ റിപ്പോസിറ്ററി _ക്രമീകരിക്കുന്നതിന്_ താഴെയുള്ള നിർദേശങ്ങൾ പിന്തുടരുക. ഒരു പ്രത്യേക ദാതാവ് ആവശ്യമായ അസൈൻമെന്റുകളുടെ ഫയൽനാമത്തിൽ ഈ ടാഗുകളിൽ ഒന്ന് ഉണ്ടായിരിക്കും:

- `aoai` - Azure OpenAI എൻഡ്‌പോയിന്റും കീയും ആവശ്യമാണ്
- `oai` - OpenAI എൻഡ്‌പോയിന്റും കീയും ആവശ്യമാണ്
- `hf` - Hugging Face ടോക്കൺ ആവശ്യമാണ്
- `githubmodels` - പഴയ ഫയൽനാമ പ്രിഫിക്സ്; ഈ മാറ്റിയ സാമ്പിളുകൾക്ക് Microsoft Foundry Models എൻഡ്‌പോയിന്റും കീയും ആവശ്യമാണ്

ഒന്നോ, ഒന്നുമില്ലാതെയോ, എല്ലാ ദാതാക്കളെയോ ക്രമീകരിക്കാം. ബന്ധപ്പെട്ട അസൈൻമെന്റുകൾക്ക് ആവശ്യമായ ക്രെഡൻഷ്യലുകൾ ഇല്ലെങ്കിൽ അവ പിശക് കാണിക്കും.

## സൃഷ്ടിക്കുക `.env` ഫയൽ

മുകളിലെ മാർഗനിർദേശം നിങ്ങൾ ഇതിനകം വായിച്ചിട്ടുണ്ടെന്നും ബന്ധപ്പെട്ട ദാതാവിൽ സൈൻ അപ്പ് ചെയ്ത് ആവശ്യമായ പ്രാമാണീകരണ ക്രെഡൻഷ്യലുകൾ നേടിയിട്ടുണ്ടെന്നും ഞങ്ങൾ കരുതുന്നു (API_KEY അല്ലെങ്കിൽ ടോക്കൺ)Azure OpenAI ആണെങ്കിൽ, Azure OpenAI Service-ൽ സാധുവായ ഒരു വിന്യാസവും നിങ്ങളുടെ പക്കലുണ്ടെന്നും ഞങ്ങൾ കരുതുന്നു (എൻഡ്‌പോയിന്റ്) ചാറ്റ് പൂർത്തീകരണത്തിനായി കുറഞ്ഞത് ഒരു GPT മോഡലെങ്കിലും വിന്യസിച്ചിട്ടുള്ളത്.

അടുത്തതായി, നിങ്ങളുടെ **പ്രാദേശിക പരിസ്ഥിതി വേരിയബിളുകൾ** താഴെപ്പറയുന്ന രീതിയിൽ ക്രമീകരിക്കുക:

1. റൂട്ട് ഫോൾഡറിൽ `.env.copy` ഇതുപോലുള്ള ഉള്ളടക്കമുള്ള ഒരു ഫയൽ തിരയുക:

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

2. ആ ഫയൽ പകർത്തുക `.env` താഴെയുള്ള കമാൻഡ് ഉപയോഗിച്ച്. ഈ ഫയൽ _gitignore-ൽ ഉൾപ്പെടുത്തിയതാണ്_, രഹസ്യങ്ങൾ സുരക്ഷിതമായി സൂക്ഷിക്കാൻ.

   ```bash
   cp .env.copy .env
   ```

3. മൂല്യങ്ങൾ പൂരിപ്പിക്കുക (വലതുഭാഗത്തുള്ള പ്ലേസ്‌ഹോൾഡറുകൾ മാറ്റി `=`) അടുത്ത വിഭാഗത്തിൽ വിവരിച്ചിരിക്കുന്നതനുസരിച്ച്.

4. (ഐച്ഛികം) GitHub Codespaces ഉപയോഗിക്കുന്നുവെങ്കിൽ, പരിസ്ഥിതി വേരിയബിളുകൾ _Codespaces രഹസ്യങ്ങളായി_ ഈ റിപ്പോസിറ്ററിയുമായി ബന്ധപ്പെടുത്തി സംരക്ഷിക്കാം. അങ്ങനെയെങ്കിൽ, ഒരു പ്രാദേശിക .env ഫയൽ സജ്ജീകരിക്കേണ്ടതില്ല. **എന്നിരുന്നാലും, ഈ ഐച്ഛികം GitHub Codespaces ഉപയോഗിക്കുമ്പോൾ മാത്രമേ പ്രവർത്തിക്കൂ എന്നത് ശ്രദ്ധിക്കുക.** പകരം Docker Desktop ഉപയോഗിക്കുന്നുവെങ്കിൽ .env ഫയൽ സജ്ജീകരിക്കേണ്ടിവരും.

## പൂരിപ്പിക്കുക `.env` ഫയൽ

അവ എന്തിനെ സൂചിപ്പിക്കുന്നുവെന്ന് മനസ്സിലാക്കാൻ വേരിയബിൾ പേരുകൾ ഒന്ന് വേഗത്തിൽ നോക്കാം:

| വേരിയബിൾ  | വിവരണം  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | നിങ്ങളുടെ പ്രൊഫൈലിൽ സജ്ജീകരിച്ച ഉപയോക്തൃ ആക്‌സസ് ടോക്കൺ ഇതാണ് |
| OPENAI_API_KEY | Azure അല്ലാത്ത OpenAI എൻഡ്‌പോയിന്റുകൾക്കായി സേവനം ഉപയോഗിക്കുന്നതിനുള്ള അംഗീകാര കീ ഇതാണ് |
| AZURE_OPENAI_API_KEY | ആ സേവനം ഉപയോഗിക്കുന്നതിനുള്ള അംഗീകാര കീ ഇതാണ് |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI റിസോഴ്‌സിനായി വിന്യസിച്ച എൻഡ്‌പോയിന്റാണിത് |
| AZURE_OPENAI_DEPLOYMENT | ഇത് _ടെക്സ്റ്റ് ജനറേഷൻ_ മോഡൽ വിന്യാസ എൻഡ്‌പോയിന്റാണ് |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | ഇത് _ടെക്സ്റ്റ് എംബെഡ്ഡിംഗ്_ മോഡൽ വിന്യാസ എൻഡ്‌പോയിന്റാണ് |
| AZURE_INFERENCE_ENDPOINT | നിങ്ങളുടെ Microsoft Foundry റിസോഴ്‌സിന്റെ അടിസ്ഥാന എൻഡ്‌പോയിന്റാണിത് (ഉദാ. `https://<resource-name>.services.ai.azure.com`); Microsoft Foundry Models-നായി ഉപയോഗിക്കുന്നത്. സാമ്പിളുകൾ ഇതിന്റെ അവസാനം ചേർക്കുന്നത് `/openai/v1/` ഇതിലേക്ക് |
| AZURE_INFERENCE_CREDENTIAL | നിങ്ങളുടെ Microsoft Foundry പ്രോജക്റ്റിനുള്ള API കീ ഇതാണ് |
| | |

കുറിപ്പ്: അവസാനത്തെ രണ്ട് Azure OpenAI വേരിയബിളുകൾ ചാറ്റ് പൂർത്തീകരണത്തിനുള്ള സ്ഥിരസ്ഥിതി മോഡലിനെ പ്രതിനിധീകരിക്കുന്നു (ടെക്സ്റ്റ് ജനറേഷൻ) വെക്ടർ തിരയൽ (എംബെഡ്ഡിംഗുകൾ) എന്നിവയ്ക്കായി. അവ സജ്ജീകരിക്കുന്നതിനുള്ള നിർദേശങ്ങൾ ബന്ധപ്പെട്ട അസൈൻമെന്റുകളിൽ നൽകും.

## Azure OpenAI ക്രമീകരിക്കുക: പോർട്ടലിൽ നിന്ന്

> **കുറിപ്പ്:** Azure OpenAI Service ഇപ്പോൾ ഇതിന്റെ ഭാഗമാണ് [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). റിസോഴ്‌സുകളും വിന്യാസങ്ങളും ഇപ്പോഴും Azure Portal-ൽ കാണാം, എന്നാൽ ദൈനംദിന മോഡൽ മാനേജ്മെന്റ് (വിന്യാസങ്ങൾ, പ്ലേഗ്രൗണ്ട്, നിരീക്ഷണം) ഇപ്പോൾ പഴയ സ്വതന്ത്രമായ "Azure OpenAI Studio"-യ്ക്ക് പകരം Foundry പോർട്ടലിലാണ് നടക്കുന്നത്.

Azure OpenAI എൻഡ്‌പോയിന്റിന്റെയും കീയുടെ മൂല്യങ്ങളും ഇവിടെ കണ്ടെത്താം [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) അതിനാൽ അവിടെ നിന്ന് തുടങ്ങാം.

1. പോകുക [Azure Portal-ിലേക്ക്](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. ക്ലിക്ക് ചെയ്യുക **Keys and Endpoint** സൈഡ്‌ബാറിലെ ഐച്ഛികം (ഇടതുവശത്തെ മെനുവിൽ).
1. ക്ലിക്ക് ചെയ്യുക **Show Keys** - അപ്പോൾ താഴെപ്പറയുന്നവ കാണണം: KEY 1, KEY 2, Endpoint.
1. ഇതിനായി KEY 1 മൂല്യം ഉപയോഗിക്കുക AZURE_OPENAI_API_KEY
1. ഇതിനായി Endpoint മൂല്യം ഉപയോഗിക്കുക AZURE_OPENAI_ENDPOINT

അടുത്തതായി, വിന്യസിച്ചിരിക്കുന്ന പ്രത്യേക മോഡലുകളുടെ എൻഡ്‌പോയിന്റുകൾ ആവശ്യമാണ്.

1. ക്ലിക്ക് ചെയ്യുക **Model deployments** സൈഡ്‌ബാറിലെ ഐച്ഛികം (ഇടതുവശത്തെ മെനുവിൽ) Azure OpenAI റിസോഴ്‌സിനായി.
1. തുറക്കുന്ന പേജിൽ ക്ലിക്ക് ചെയ്യുക **Go to Microsoft Foundry portal** (അല്ലെങ്കിൽ **Manage Deployments**, നിങ്ങളുടെ റിസോഴ്‌സ് തരമനുസരിച്ച്)

ഇത് നിങ്ങളെ Microsoft Foundry പോർട്ടലിലേക്ക് കൊണ്ടുപോകും. താഴെ വിവരിച്ചിരിക്കുന്ന മറ്റ് മൂല്യങ്ങൾ അവിടെ കണ്ടെത്താം.

## Azure OpenAI ക്രമീകരിക്കുക: Microsoft Foundry പോർട്ടലിൽ നിന്ന്

1. നാവിഗേറ്റ് ചെയ്യുക [Microsoft Foundry പോർട്ടലിലേക്ക്](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **നിങ്ങളുടെ റിസോഴ്‌സിൽ നിന്ന്** മുകളിൽ വിവരിച്ചതുപോലെ.
1. ക്ലിക്ക് ചെയ്യുക **Deployments** ടാബ് (ഇടതുവശത്തെ സൈഡ്‌ബാറിൽ) നിലവിൽ വിന്യസിച്ചിരിക്കുന്ന മോഡലുകൾ കാണാൻ.
1. നിങ്ങൾക്ക് വേണ്ട മോഡൽ വിന്യസിച്ചിട്ടില്ലെങ്കിൽ, ഉപയോഗിക്കുക **Deploy model** അതിനെ വിന്യസിക്കാൻ [മോഡൽ കാറ്റലോഗിൽ നിന്ന്](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. നിങ്ങൾക്ക് ഒരു _ടെക്സ്റ്റ്-ജനറേഷൻ_ മോഡൽ ആവശ്യമാണ് - ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത്: **gpt-5-mini**
1. നിങ്ങൾക്ക് ഒരു _ടെക്സ്റ്റ്-എംബെഡ്ഡിംഗ്_ മോഡൽ ആവശ്യമാണ് - ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നത് **text-embedding-3-small**

ഇപ്പോൾ പരിസ്ഥിതി വേരിയബിളുകൾ ഉപയോഗിച്ചിരിക്കുന്ന _വിന്യാസ നാമം_ പ്രതിഫലിപ്പിക്കുന്ന വിധത്തിൽ പുതുക്കുക. പേര് വ്യക്തമായി മാറ്റിയിട്ടില്ലെങ്കിൽ, ഇത് സാധാരണയായി മോഡലിന്റെ പേരായിരിക്കും. ഉദാഹരണത്തിന്, നിങ്ങൾക്ക് ഇങ്ങനെ ഉണ്ടായേക്കാം:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ഫയൽ പൂർത്തിയാക്കിയ ശേഷം സേവ് ചെയ്യാൻ മറക്കരുത്**. ഇപ്പോൾ ഫയലിൽ നിന്ന് പുറത്തുകടന്ന് നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിക്കുന്നതിനുള്ള നിർദേശങ്ങളിലേക്ക് മടങ്ങാം.

## OpenAI ക്രമീകരിക്കുക: പ്രൊഫൈലിൽ നിന്ന്

നിങ്ങളുടെ OpenAI API കീ ഇവിടെ കണ്ടെത്താം [OpenAI അക്കൗണ്ടിൽ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). അക്കൗണ്ട് ഇല്ലെങ്കിൽ, സൈൻ അപ്പ് ചെയ്ത് API കീ സൃഷ്ടിക്കാം. കീ ലഭിച്ചുകഴിഞ്ഞാൽ, അത് ഉപയോഗിച്ച് പൂരിപ്പിക്കാം `OPENAI_API_KEY` വേരിയബിൾ `.env` ഫയലിൽ.

## Hugging Face ക്രമീകരിക്കുക: പ്രൊഫൈലിൽ നിന്ന്

നിങ്ങളുടെ Hugging Face ടോക്കൺ പ്രൊഫൈലിലെ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)എന്ന വിഭാഗത്തിൽ കണ്ടെത്താം. ഇവ പരസ്യമായി പോസ്റ്റ് ചെയ്യുകയോ പങ്കിടുകയോ ചെയ്യരുത്. പകരം, ഈ പ്രോജക്റ്റിനായി ഒരു പുതിയ ടോക്കൺ സൃഷ്ടിച്ച് അത് പകർത്തുക `.env` ഫയലിലെ `HUGGING_FACE_API_KEY` വേരിയബിളിൽ. _കുറിപ്പ്:_ സാങ്കേതികമായി ഇതൊരു API കീ അല്ല, പക്ഷേ പ്രാമാണീകരണത്തിന് ഉപയോഗിക്കുന്നതിനാൽ സ്ഥിരതയ്ക്കായി അതേ പേരിടൽ രീതി തുടരുന്നു.

## Microsoft Foundry Models ക്രമീകരിക്കുക: പോർട്ടലിൽ നിന്ന്

> **കുറിപ്പ്:** Microsoft Foundry Models നിരവധി ദാതാക്കളിൽ നിന്നുള്ള മോഡൽ കാറ്റലോഗ് നൽകുന്നു. ഉപയോഗം നിർബന്ധമായും സൗജന്യമാകണമെന്നില്ല: സബ്‌സ്‌ക്രിപ്ഷൻ ബില്ലിംഗ്, മോഡൽ വിലനിർണ്ണയം, ക്വാട്ടകൾ എന്നിവ പരിശോധിക്കുക. നിലവിലുള്ള കോഴ്‌സ് സാമ്പിളുകൾ ഒരു റിസോഴ്‌സിന്റെ `/openai/v1/` എൻഡ്‌പോയിന്റ് വഴി സ്റ്റാൻഡേർഡ് OpenAI SDK ഉപയോഗിക്കുന്നു.

1. പോകുക [Microsoft Foundry-യിലേക്ക്](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) സൃഷ്ടിക്കുക (അല്ലെങ്കിൽ തുറക്കുക) ഒരു Foundry പ്രോജക്റ്റ്.
1. ബ്രൗസ് ചെയ്യുക [മോഡൽ കാറ്റലോഗ്](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ഉദാഹരണത്തിന് ഒരു മോഡൽ വിന്യസിക്കുക `gpt-5-mini`.
1. പ്രോജക്റ്റിന്റെ **Overview** പേജിൽ, പകർത്തുക **എൻഡ്‌പോയിന്റും** യും **API കീയും**.
1. ഇതിനായി കീ മൂല്യം ഉപയോഗിക്കുക `AZURE_INFERENCE_CREDENTIAL` കൂടാതെ റിസോഴ്‌സിന്റെ അടിസ്ഥാന URL ഇതിനായി ഉപയോഗിക്കുക `AZURE_INFERENCE_ENDPOINT` നിങ്ങളുടെ `.env` ഫയലിൽ - വെറും `https://<resource-name>.services.ai.azure.com`മാത്രം, യാതൊരു `/models` യോ `/api/projects/...` പ്രത്യയവുമില്ലാതെ. സാമ്പിളുകൾ ചേർക്കുന്നത് `/openai/v1/` ഇതിലേക്ക്; കൂടാതെ `openai` SDK ഉപയോഗിക്കുന്നു, അതിനാൽ അതേ എൻഡ്‌പോയിന്റ് OpenAI മോഡലുകൾക്കായി പ്രവർത്തിക്കും (ഉദാ. `gpt-5-mini`) മറ്റ് കാറ്റലോഗ് മോഡലുകൾക്കും (ഉദാ. `Llama-3.3-70B-Instruct`).

### പാഠം 17: കീ ആവശ്യമില്ലാത്ത ഏജന്റ് സജ്ജീകരണം

[പാഠം 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ഉപയോഗിക്കുന്നത് **പ്രോജക്റ്റ്
എൻഡ്‌പോയിന്റാണ്**, മുകളിലെ റിസോഴ്‌സ് അടിസ്ഥാന URL അല്ല. ഇതിന് Python 3.12+ (അല്ലെങ്കിൽ .NET 8
SDK)യും ഒരു മോഡൽ വിന്യാസവും, കൂടാതെ താഴെപ്പറയുന്ന റോൾ ഉള്ള Entra ഐഡന്റിറ്റിയും ആവശ്യമാണ് **Foundry User** റോൾ
(മുമ്പ് **Azure AI User**) ൽ
ഉചിതമായ സ്കോപ്പ്. റിസോഴ്‌സ്/വിന്യാസം സൃഷ്ടിക്കാൻ അധിക അനുമതികൾ ആവശ്യമാണ്.
പിന്തുടരുക [Foundry റിസോഴ്‌സ് ദ്രുതാരംഭം](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

പ്രവർത്തിപ്പിക്കുക `az login`, നിങ്ങളുടെ സബ്‌സ്‌ക്രിപ്ഷൻ തിരഞ്ഞെടുക്കുക, തുടർന്ന് പാഠം 17-നുള്ളത് പകർത്തുക
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ഇതിലേക്ക് `.env` ആ പാഠത്തിന്റെ ഡയറക്ടറിയിൽ:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework കോഴ്‌സ് മുഴുവനുള്ള പരിസ്ഥിതിയിലേക്ക് ചേർക്കുന്നതിന് പകരം പാഠത്തിനായി നിശ്ചയിച്ചിരിക്കുന്ന ആവശ്യകതകൾ ഇൻസ്റ്റാൾ ചെയ്യുക.
ഉദാഹരണങ്ങൾ Python-ൽ `AzureCliCredential` യും .NET-ൽ
`DefaultAzureCredential` യും ഉപയോഗിക്കുന്നു. വിന്യസിച്ച ആപ്ലിക്കേഷനുകൾക്കായി, മാനേജ് ചെയ്ത
ഐഡന്റിറ്റി വ്യക്തമായി ക്രമീകരിക്കുക. മോഡൽ API കീ അല്ലെങ്കിൽ GitHub ക്രെഡൻഷ്യൽ ആവശ്യമില്ല.

## ഓഫ്‌ലൈൻ / പ്രാദേശിക ദാതാക്കൾ

ക്ലൗഡ് സബ്‌സ്‌ക്രിപ്ഷൻ ഉപയോഗിക്കാൻ താൽപ്പര്യമില്ലെങ്കിൽ, അനുയോജ്യമായ ഓപ്പൺ മോഡലുകൾ നിങ്ങളുടെ ഉപകരണത്തിൽ നേരിട്ട് പ്രവർത്തിപ്പിക്കാം:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft-ന്റെ ഉപകരണത്തിൽ പ്രവർത്തിക്കുന്ന റൺടൈം. ഇത് മികച്ച എക്സിക്യൂഷൻ പ്രൊവൈഡർ സ്വയമേവ തിരഞ്ഞെടുക്കുന്നു (NPU, GPU, അല്ലെങ്കിൽ CPU) കൂടാതെ OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന എൻഡ്‌പോയിന്റ് നൽകുന്നു. അതിനാൽ ഈ കോഴ്‌സിലെ മിക്ക സാമ്പിൾ കോഡുകളും വളരെ കുറച്ച് മാറ്റങ്ങളോടെ വീണ്ടും ഉപയോഗിക്കാം. ആരംഭിക്കാൻ കാണുക [Foundry Local ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) അല്ലെങ്കിൽ ഇൻസ്റ്റാൾ ചെയ്യുക `winget install Microsoft.FoundryLocal` (Windows-ൽ) / `brew install microsoft/foundrylocal/foundrylocal` (macOS-ൽ).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral, Gemma തുടങ്ങിയ ഓപ്പൺ മോഡലുകൾ പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കുന്നതിനുള്ള ജനപ്രിയമായ മറ്റൊരു മാർഗം.

കാണുക [പാഠം 19: SLM-കൾ ഉപയോഗിച്ച് നിർമ്മിക്കൽ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) രണ്ട് ഓപ്ഷനുകളും ഉപയോഗിച്ചുള്ള പ്രായോഗിക ഉദാഹരണങ്ങൾക്കായി.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->