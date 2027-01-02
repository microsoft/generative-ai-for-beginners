# ടെക്സ്റ്റ് ജനറേഷൻ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ

[![ടെക്സ്റ്റ് ജനറേഷൻ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ](../../../translated_images/ml/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ഈ പാഠത്തിന്റെ വീഡിയോ കാണാൻ മുകളിലെ ചിത്രത്തിൽ ക്ലിക്ക് ചെയ്യുക)_

പ്രോംപ്റ്റുകൾ പോലുള്ള അടിസ്ഥാന ആശയങ്ങളും "പ്രോംപ്റ്റ് എൻജിനീയറിങ്" എന്ന ഒരു പഠനശാഖ തന്നെയും ഈ പാഠ്യപദ്ധതിയിലൂടെ നിങ്ങൾ ഇതുവരെ കണ്ടു. ChatGPT, Office 365, Microsoft Power Platform തുടങ്ങിയ നിരവധി ടൂളുകൾ കാര്യങ്ങൾ ചെയ്യാൻ പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കാൻ നിങ്ങളെ സഹായിക്കുന്നു.

ഒരു ആപ്പിൽ അത്തരമൊരു അനുഭവം ചേർക്കാൻ, പ്രോംപ്റ്റുകൾ, കംപ്ലീഷനുകൾ തുടങ്ങിയ ആശയങ്ങൾ മനസ്സിലാക്കുകയും പ്രവർത്തിക്കാനൊരു ലൈബ്രറി തിരഞ്ഞെടുക്കുകയും വേണം. ഈ അധ്യായത്തിൽ നിങ്ങൾ പഠിക്കുന്നത് അതാണ്.

## ആമുഖം

ഈ അധ്യായത്തിൽ നിങ്ങൾ:

- openai ലൈബ്രറിയെയും അതിന്റെ അടിസ്ഥാന ആശയങ്ങളെയും കുറിച്ച് പഠിക്കും.
- openai ഉപയോഗിച്ച് ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കും.
- ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കാൻ പ്രോംപ്റ്റ്, ടെമ്പറേച്ചർ, ടോക്കണുകൾ തുടങ്ങിയ ആശയങ്ങൾ എങ്ങനെ ഉപയോഗിക്കാമെന്ന് മനസ്സിലാക്കും.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് എന്താണെന്ന് വിശദീകരിക്കുക.
- openai ഉപയോഗിച്ച് ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കുക.
- വ്യത്യസ്തമായ ഔട്ട്പുട്ട് ലഭിക്കാൻ കൂടുതലോ കുറവോ ടോക്കണുകൾ ഉപയോഗിക്കുന്നതിനും ടെമ്പറേച്ചർ മാറ്റുന്നതിനും ആപ്പ് ക്രമീകരിക്കുക.

## എന്താണ് ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ്?

സാധാരണയായി ഒരു ആപ്പ് നിർമ്മിക്കുമ്പോൾ അതിന് താഴെപ്പറയുന്നതുപോലുള്ള ഏതെങ്കിലും തരത്തിലുള്ള ഇന്റർഫേസ് ഉണ്ടാകും:

- കമാൻഡ് അധിഷ്ഠിതം. ഒരു കമാൻഡ് ടൈപ്പ് ചെയ്യുമ്പോൾ അത് ഒരു പ്രവർത്തനം നടത്തുന്ന സാധാരണ ആപ്പുകളാണ് കൺസോൾ ആപ്പുകൾ. ഉദാഹരണത്തിന്, `git` ഒരു കമാൻഡ് അധിഷ്ഠിത ആപ്പാണ്.
- യൂസർ ഇന്റർഫേസ് (UI). ചില ആപ്പുകൾക്ക് ഗ്രാഫിക്കൽ യൂസർ ഇന്റർഫേസുകളുണ്ട് (GUI-കൾ) ഇവയിൽ നിങ്ങൾക്ക് ബട്ടണുകളിൽ ക്ലിക്ക് ചെയ്യാനും ടെക്സ്റ്റ് നൽകാനും ഓപ്ഷനുകൾ തിരഞ്ഞെടുക്കാനും മറ്റും കഴിയും.

### കൺസോൾ, UI ആപ്പുകൾക്ക് പരിമിതികളുണ്ട്

നിങ്ങൾ കമാൻഡ് ടൈപ്പ് ചെയ്യുന്ന ഒരു കമാൻഡ് അധിഷ്ഠിത ആപ്പുമായി ഇതിനെ താരതമ്യം ചെയ്യുക:

- **പരിമിതമാണ്**. ഏത് കമാൻഡും ടൈപ്പ് ചെയ്യാനാകില്ല; ആപ്പ് പിന്തുണയ്ക്കുന്നവ മാത്രമേ ഉപയോഗിക്കാനാകൂ.
- **ഭാഷാ നിർദ്ദിഷ്ടം**. ചില ആപ്പുകൾ പല ഭാഷകളെയും പിന്തുണയ്ക്കുന്നു. എന്നാൽ കൂടുതൽ ഭാഷകൾക്ക് പിന്തുണ ചേർക്കാനാകുമെങ്കിലും, സാധാരണയായി ഒരു പ്രത്യേക ഭാഷയ്ക്കായാണ് ആപ്പ് നിർമ്മിച്ചിരിക്കുന്നത്.

### ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പുകളുടെ ഗുണങ്ങൾ

അപ്പോൾ ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് എങ്ങനെയാണ് വ്യത്യസ്തമാകുന്നത്?

ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പിൽ നിങ്ങൾക്ക് കൂടുതൽ വഴക്കമുണ്ട്; ഒരു കൂട്ടം കമാൻഡുകളിലോ ഒരു പ്രത്യേക ഇൻപുട്ട് ഭാഷയിലോ നിങ്ങൾ പരിമിതപ്പെടുന്നില്ല. പകരം, ആപ്പുമായി സംവദിക്കാൻ സ്വാഭാവിക ഭാഷ ഉപയോഗിക്കാം. മറ്റൊരു ഗുണം, വിപുലമായ വിവരശേഖരത്തിൽ പരിശീലിപ്പിച്ച ഒരു ഡാറ്റാ സ്രോതസ്സുമായാണ് നിങ്ങൾ സംവദിക്കുന്നത് എന്നതാണ്. പരമ്പരാഗത ആപ്പാകട്ടെ ഒരു ഡാറ്റാബേസിലുള്ള വിവരങ്ങളിൽ പരിമിതപ്പെട്ടേക്കാം.

### ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് ഉപയോഗിച്ച് എനിക്ക് എന്തൊക്കെ നിർമ്മിക്കാനാകും?

നിങ്ങൾക്ക് പലതും നിർമ്മിക്കാനാകും. ഉദാഹരണത്തിന്:

- **ഒരു ചാറ്റ്ബോട്ട്**. നിങ്ങളുടെ കമ്പനിയെയും അതിന്റെ ഉൽപ്പന്നങ്ങളെയും പോലുള്ള വിഷയങ്ങളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്ന ഒരു ചാറ്റ്ബോട്ട് നല്ലൊരു തിരഞ്ഞെടുപ്പായിരിക്കും.
- **സഹായി**. ടെക്സ്റ്റ് സംഗ്രഹിക്കുക, അതിൽ നിന്ന് ഉൾക്കാഴ്ചകൾ കണ്ടെത്തുക, റെസ്യൂമെ പോലുള്ള ടെക്സ്റ്റ് സൃഷ്ടിക്കുക തുടങ്ങിയ കാര്യങ്ങളിൽ LLM-കൾ മികച്ചതാണ്.
- **കോഡ് അസിസ്റ്റന്റ്**. നിങ്ങൾ ഉപയോഗിക്കുന്ന ഭാഷാ മോഡലിനെ ആശ്രയിച്ച്, കോഡ് എഴുതാൻ സഹായിക്കുന്ന ഒരു കോഡ് അസിസ്റ്റന്റ് നിർമ്മിക്കാം. ഉദാഹരണത്തിന്, കോഡ് എഴുതാൻ സഹായിക്കുന്നതിന് GitHub Copilot പോലുള്ള ഒരു ഉൽപ്പന്നവും ChatGPT-യും ഉപയോഗിക്കാം.

## എങ്ങനെ തുടങ്ങാം?

ഒരു LLM-മായി സംയോജിപ്പിക്കാനുള്ള വഴി കണ്ടെത്തണം. സാധാരണയായി അതിന് താഴെപ്പറയുന്ന രണ്ട് സമീപനങ്ങളാണുള്ളത്:

- ഒരു API ഉപയോഗിക്കുക. ഇവിടെ നിങ്ങളുടെ പ്രോംപ്റ്റ് ഉപയോഗിച്ച് വെബ് റിക്വസ്റ്റുകൾ നിർമ്മിക്കുകയും സൃഷ്ടിച്ച ടെക്സ്റ്റ് തിരികെ ലഭിക്കുകയും ചെയ്യുന്നു.
- ഒരു ലൈബ്രറി ഉപയോഗിക്കുക. API കോളുകൾ ഉൾക്കൊള്ളാനും അവയുടെ ഉപയോഗം എളുപ്പമാക്കാനും ലൈബ്രറികൾ സഹായിക്കുന്നു.

Microsoft Foundry-ക്കായി, ഡിപ്ലോയ് ചെയ്യുന്നതിന് മുമ്പ് പിന്തുടരുക: [പ്രൊവൈഡർ, ലൈഫ്‌സൈക്കിൾ സജ്ജീകരണം](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
അതേസമയം, [സ്വതന്ത്ര Python റെസിപ്പി സാമ്പിൾ](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
അനുവദനീയമായ റിസോഴ്‌സ് കീ അല്ലെങ്കിൽ [കീയില്ലാത്ത Microsoft Entra ID ഓതന്റിക്കേഷൻ പിന്തുണയ്ക്കുന്നു](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
ആ ഓതന്റിക്കേഷൻ മാറ്റം ഈ സ്ക്രിപ്റ്റിന് മാത്രം ബാധകമാണ്; നോട്ട്ബുക്കുകളും
TypeScript ഉദാഹരണങ്ങളും ഡോക്യുമെന്റേഷനിലുള്ള കീ അധിഷ്ഠിത സജ്ജീകരണം നിലനിർത്തുന്നു.

## ലൈബ്രറികൾ/SDK-കൾ

LLM-കളുമായി പ്രവർത്തിക്കാൻ അറിയപ്പെടുന്ന ഏതാനും ലൈബ്രറികളുണ്ട്:

- **openai**, ഈ ലൈബ്രറി നിങ്ങളുടെ മോഡലുമായി ബന്ധിപ്പിക്കാനും പ്രോംപ്റ്റുകൾ അയയ്ക്കാനും എളുപ്പമാക്കുന്നു.

തുടർന്ന് ഉയർന്ന തലത്തിൽ പ്രവർത്തിക്കുന്ന ലൈബ്രറികളുമുണ്ട്:

- **Langchain**. Langchain അറിയപ്പെടുന്ന ഒരു ലൈബ്രറിയാണ്, അത് Python പിന്തുണയ്ക്കുന്നു.
- **Semantic Kernel**. C#, Python, Java എന്നീ ഭാഷകളെ പിന്തുണയ്ക്കുന്ന Microsoft-ന്റെ ഒരു ലൈബ്രറിയാണ് Semantic Kernel.

## openai ഉപയോഗിച്ചുള്ള ആദ്യ ആപ്പ്

നമ്മുടെ ആദ്യ ആപ്പ് എങ്ങനെ നിർമ്മിക്കാം, ഏതൊക്കെ ലൈബ്രറികൾ വേണം, എത്രമാത്രം പ്രവർത്തനം ആവശ്യമാണ് തുടങ്ങിയവ നോക്കാം.

### openai ഇൻസ്റ്റാൾ ചെയ്യുക

OpenAI അല്ലെങ്കിൽ Azure OpenAI-യുമായി സംവദിക്കാൻ നിരവധി ലൈബ്രറികളുണ്ട്. C#, Python, JavaScript, Java തുടങ്ങി നിരവധി പ്രോഗ്രാമിങ് ഭാഷകളും ഉപയോഗിക്കാം. നമ്മൾ തിരഞ്ഞെടുത്തിരിക്കുന്നത് `openai` Python ലൈബ്രറിയാണ്, അതിനാൽ `pip` ഉപയോഗിച്ച് അത് ഇൻസ്റ്റാൾ ചെയ്യും.

```bash
pip install openai
```

### ഒരു റിസോഴ്‌സ് സൃഷ്ടിക്കുക

നിങ്ങൾ താഴെപ്പറയുന്ന ഘട്ടങ്ങൾ നടപ്പിലാക്കണം:

- Azure-ൽ ഒരു അക്കൗണ്ട് സൃഷ്ടിക്കുക [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI-ലേക്ക് ആക്‌സസ് നേടുക. സന്ദർശിക്കുക: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) തുടർന്ന് ആക്‌സസിനായി അപേക്ഷിക്കുക.

  > [!NOTE]
  > ഇത് എഴുതുന്ന സമയത്ത്, Azure OpenAI-ലേക്കുള്ള ആക്‌സസിനായി അപേക്ഷിക്കേണ്ടതുണ്ട്.

- Python ഇൻസ്റ്റാൾ ചെയ്യുക <https://www.python.org/>
- ഒരു Azure OpenAI Service റിസോഴ്‌സ് സൃഷ്ടിച്ചിരിക്കണം. എങ്ങനെയെന്ന് അറിയാൻ ഈ ഗൈഡ് കാണുക: [ഒരു റിസോഴ്‌സ് സൃഷ്ടിക്കുക](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API കീയും എൻഡ്‌പോയിന്റും കണ്ടെത്തുക

ഇപ്പോൾ നിങ്ങളുടെ `openai` ലൈബ്രറിയോട് ഏത് API കീ ഉപയോഗിക്കണമെന്ന് പറയണം. API കീ കണ്ടെത്താൻ, നിങ്ങളുടെ Azure OpenAI റിസോഴ്‌സിലെ "Keys and Endpoint" വിഭാഗത്തിലേക്ക് പോയി "Key 1" മൂല്യം പകർത്തുക.

![Azure Portal-ലെ Keys and Endpoint റിസോഴ്‌സ് ബ്ലേഡ്](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ഈ വിവരങ്ങൾ പകർത്തിയതിനാൽ, അവ ഉപയോഗിക്കാൻ ലൈബ്രറികളോട് നിർദേശിക്കാം.

> [!NOTE]
> API കീ കോഡിൽ നിന്ന് വേർതിരിച്ചു സൂക്ഷിക്കുന്നതാണ് നല്ലത്. എൻവയോൺമെന്റ് വേരിയബിളുകൾ ഉപയോഗിച്ച് അത് ചെയ്യാം.
>
> - എൻവയോൺമെന്റ് വേരിയബിൾ സജ്ജമാക്കുക `OPENAI_API_KEY` നിങ്ങളുടെ API കീ ആയി.
>   `export OPENAI_API_KEY='sk-...'`

### Azure കോൺഫിഗറേഷൻ സജ്ജമാക്കുക

നിങ്ങൾ Azure OpenAI ആണ് ഉപയോഗിക്കുന്നതെങ്കിൽ (ഇപ്പോൾ Microsoft Foundry-യുടെ ഭാഗമാണ്), കോൺഫിഗറേഷൻ സജ്ജമാക്കുന്നത് ഇങ്ങനെയാണ്. നമ്മൾ സാധാരണ `OpenAI` ക്ലയന്റിനെ Azure OpenAI-യുടെ `/openai/v1/` എൻഡ്‌പോയിന്റിലേക്ക് ചൂണ്ടുന്നു. ഇത് Responses API-യുമായി പ്രവർത്തിക്കുന്നു, ഇതിന് ആവശ്യമില്ല: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

മുകളിൽ നമ്മൾ സജ്ജമാക്കുന്നത് ഇവയാണ്:

- `api_key`, ഇത് Azure Portal-ലോ Microsoft Foundry പോർട്ടലിലോ കാണുന്ന നിങ്ങളുടെ API കീയാണ്.
- `base_url`, ഇത് നിങ്ങളുടെ Foundry റിസോഴ്‌സ് എൻഡ്‌പോയിന്റാണ്; ഇതിന്റെ അവസാനം `/openai/v1/` ചേർത്തിരിക്കുന്നു. സ്ഥിരതയുള്ള v1 എൻഡ്‌പോയിന്റ് OpenAI, Azure OpenAI എന്നിവയിലുടനീളം പ്രവർത്തിക്കുന്നു; ഇതിന് `api_version` മാനേജ്മെന്റ് ആവശ്യമില്ല.

> [!NOTE] > `os.environ` എൻവയോൺമെന്റ് വേരിയബിളുകൾ വായിക്കുന്നു. ഇതുപയോഗിച്ച് നിങ്ങൾക്ക് ഇത്തരത്തിലുള്ള എൻവയോൺമെന്റ് വേരിയബിളുകൾ വായിക്കാം: `AZURE_OPENAI_API_KEY` കൂടാതെ `AZURE_OPENAI_ENDPOINT`. ഈ എൻവയോൺമെന്റ് വേരിയബിളുകൾ ടെർമിനലിലോ ഇതുപോലുള്ള ഒരു ലൈബ്രറി ഉപയോഗിച്ചോ സജ്ജമാക്കുക: `dotenv`.

## ടെക്സ്റ്റ് സൃഷ്ടിക്കുക

ടെക്സ്റ്റ് സൃഷ്ടിക്കാൻ Responses API ഉപയോഗിക്കേണ്ടത് `responses.create` മെഥഡ് വഴിയാണ്. ഇതാ ഒരു ഉദാഹരണം:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

മുകളിലെ കോഡിൽ നമ്മൾ ഒരു റെസ്‌പോൺസ് സൃഷ്ടിക്കുകയും ഉപയോഗിക്കേണ്ട മോഡലും പ്രോംപ്റ്റും നൽകുകയും ചെയ്യുന്നു. തുടർന്ന് സൃഷ്ടിച്ച ടെക്സ്റ്റ് പ്രിന്റ് ചെയ്യുന്നത് ഇതുവഴിയാണ്: `response.output_text`.

### മൾട്ടി-ടേൺ സംഭാഷണങ്ങൾ

സിംഗിൾ-ടേൺ ടെക്സ്റ്റ് ജനറേഷനും മൾട്ടി-ടേൺ ചാറ്റ്ബോട്ടുകൾക്കും Responses API നന്നായി അനുയോജ്യമാണ്. സംഭാഷണം രൂപപ്പെടുത്താൻ സന്ദേശങ്ങളുടെ ഒരു ലിസ്റ്റ് നൽകുന്നത് `input` ഇതിലാണ്:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

ഈ പ്രവർത്തനത്തെക്കുറിച്ച് വരാനിരിക്കുന്ന ഒരു അധ്യായത്തിൽ കൂടുതൽ അറിയാം.

## പരിശീലനം - നിങ്ങളുടെ ആദ്യ ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ്

openai എങ്ങനെ സജ്ജീകരിക്കുകയും കോൺഫിഗർ ചെയ്യുകയും ചെയ്യാമെന്ന് പഠിച്ചതിനാൽ, നിങ്ങളുടെ ആദ്യ ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കാൻ സമയമായി. ആപ്പ് നിർമ്മിക്കാൻ ഈ ഘട്ടങ്ങൾ പിന്തുടരുക:

1. ഒരു വെർച്വൽ എൻവയോൺമെന്റ് സൃഷ്ടിച്ച് openai ഇൻസ്റ്റാൾ ചെയ്യുക:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > നിങ്ങൾ Windows ആണ് ഉപയോഗിക്കുന്നതെങ്കിൽ ടൈപ്പ് ചെയ്യുക: `venv\Scripts\activate` ഇതിന് പകരം: `source venv/bin/activate`.

   > [!NOTE]
   > നിങ്ങളുടെ Azure OpenAI കീ കണ്ടെത്താൻ സന്ദർശിക്കുക: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) തുടർന്ന് തിരയുക: `Open AI` എന്നിട്ട് തിരഞ്ഞെടുക്കുക: `Open AI resource` തുടർന്ന് തിരഞ്ഞെടുക്കുക: `Keys and Endpoint` പിന്നീട് പകർത്തുക: `Key 1` മൂല്യം.

1. ഒരു _app.py_ ഫയൽ സൃഷ്ടിച്ച് അതിൽ താഴെപ്പറയുന്ന കോഡ് നൽകുക:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > നിങ്ങൾ സാധാരണ OpenAI ആണ് ഉപയോഗിക്കുന്നതെങ്കിൽ (Azure അല്ല), ഉപയോഗിക്കുക: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ഇല്ലാതെ: `base_url`) കൂടാതെ, ഡിപ്ലോയ്‌മെന്റ് പേരിന് പകരം ഇതുപോലൊരു മോഡൽ പേര് നൽകുക: `gpt-6-luna` പരിശോധിക്കുക: [പ്രൊവൈഡർ-നിർദ്ദിഷ്ട ലൈഫ്‌സൈക്കിൾ അവലോകനം](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure-നും നേരിട്ടുള്ള OpenAI-ക്കും വ്യത്യസ്ത ഷെഡ്യൂളുകളാണുള്ളത്.

   താഴെപ്പറയുന്നതുപോലുള്ള ഒരു ഔട്ട്പുട്ട് നിങ്ങൾക്ക് കാണാനാകും:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## വ്യത്യസ്ത കാര്യങ്ങൾക്കായി വ്യത്യസ്ത തരത്തിലുള്ള പ്രോംപ്റ്റുകൾ

ഒരു പ്രോംപ്റ്റ് ഉപയോഗിച്ച് ടെക്സ്റ്റ് സൃഷ്ടിക്കുന്നത് എങ്ങനെയെന്ന് നിങ്ങൾ കണ്ടു. വ്യത്യസ്ത തരത്തിലുള്ള ടെക്സ്റ്റ് സൃഷ്ടിക്കാൻ പരിഷ്കരിക്കാവുന്ന ഒരു പ്രോഗ്രാം നിങ്ങൾ പ്രവർത്തിപ്പിക്കുകയും ചെയ്തു.

എല്ലാത്തരം ജോലികൾക്കും പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്:

- **ഒരു തരം ടെക്സ്റ്റ് സൃഷ്ടിക്കുക**. ഉദാഹരണത്തിന്, ഒരു കവിതയോ ക്വിസിനുള്ള ചോദ്യങ്ങളോ മറ്റോ സൃഷ്ടിക്കാം.
- **വിവരങ്ങൾ അന്വേഷിക്കുക**. വിവരങ്ങൾ അന്വേഷിക്കാൻ പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, 'വെബ് ഡെവലപ്‌മെന്റിൽ CORS എന്താണ് അർത്ഥമാക്കുന്നത്?'
- **കോഡ് സൃഷ്ടിക്കുക**. കോഡ് സൃഷ്ടിക്കാനും പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, ഇമെയിലുകൾ സാധൂകരിക്കുന്നതിനുള്ള ഒരു റെഗുലർ എക്സ്പ്രഷനോ ഒരു വെബ് ആപ്പ് പോലുള്ള മുഴുവൻ പ്രോഗ്രാം തന്നെയോ സൃഷ്ടിക്കാം.

## കൂടുതൽ പ്രായോഗികമായ ഒരു ഉപയോഗം: റെസിപ്പി ജനറേറ്റർ

നിങ്ങളുടെ വീട്ടിൽ ചില ചേരുവകളുണ്ടെന്നും നിങ്ങൾ എന്തെങ്കിലും പാചകം ചെയ്യാൻ ആഗ്രഹിക്കുന്നുവെന്നും സങ്കൽപ്പിക്കുക. അതിന് ഒരു പാചകക്കുറിപ്പ് വേണം. പാചകക്കുറിപ്പുകൾ കണ്ടെത്താൻ ഒരു സെർച്ച് എൻജിനോ LLM-ഓ ഉപയോഗിക്കാം.

ഇതുപോലെ ഒരു പ്രോംപ്റ്റ് എഴുതാം:

> "ചിക്കൻ, ഉരുളക്കിഴങ്ങ്, കാരറ്റ് എന്നീ ചേരുവകൾ ഉപയോഗിച്ചുള്ള വിഭവങ്ങളുടെ 5 പാചകക്കുറിപ്പുകൾ കാണിക്കുക. ഓരോ പാചകക്കുറിപ്പിലും ഉപയോഗിക്കുന്ന എല്ലാ ചേരുവകളും പട്ടികപ്പെടുത്തുക"

മുകളിലെ പ്രോംപ്റ്റിന് ഇതുപോലൊരു ഉത്തരം ലഭിച്ചേക്കാം:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

ഈ ഫലം മികച്ചതാണ്, എന്ത് പാചകം ചെയ്യണമെന്ന് എനിക്കറിയാം. ഇനി പ്രയോജനകരമായ മെച്ചപ്പെടുത്തലുകൾ ഇവയാകാം:

- എനിക്ക് ഇഷ്ടമില്ലാത്തതോ അലർജിയുണ്ടാക്കുന്നതോ ആയ ചേരുവകൾ ഒഴിവാക്കുക.
- എല്ലാ ചേരുവകളും വീട്ടിലില്ലെങ്കിൽ വാങ്ങേണ്ട സാധനങ്ങളുടെ ഒരു പട്ടിക തയ്യാറാക്കുക.

മുകളിലെ ആവശ്യങ്ങൾക്കായി, ഒരു അധിക പ്രോംപ്റ്റ് ചേർക്കാം:

> "എനിക്ക് വെളുത്തുള്ളിയോട് അലർജിയുള്ളതിനാൽ അതുള്ള പാചകക്കുറിപ്പുകൾ നീക്കം ചെയ്ത് പകരം മറ്റെന്തെങ്കിലും ചേർക്കുക. കൂടാതെ, വീട്ടിൽ ചിക്കൻ, ഉരുളക്കിഴങ്ങ്, കാരറ്റ് എന്നിവ ഇതിനകം ഉണ്ടെന്ന് പരിഗണിച്ച് പാചകക്കുറിപ്പുകൾക്കായി വാങ്ങേണ്ട സാധനങ്ങളുടെ പട്ടിക തയ്യാറാക്കുക."

ഇപ്പോൾ നിങ്ങൾക്ക് ഒരു പുതിയ ഫലം ലഭിക്കും:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

വെളുത്തുള്ളി പരാമർശിക്കാത്ത അഞ്ച് പാചകക്കുറിപ്പുകളും വീട്ടിൽ ഇതിനകം ഉള്ളവ പരിഗണിച്ചുള്ള ഷോപ്പിങ് ലിസ്റ്റും നിങ്ങൾക്കിപ്പോൾ ലഭിച്ചു.

## പരിശീലനം - ഒരു റെസിപ്പി ജനറേറ്റർ നിർമ്മിക്കുക

ഇപ്പോൾ ഒരു സാഹചര്യം പരിശോധിച്ചതിനാൽ, അതിനനുസരിച്ചുള്ള കോഡ് എഴുതാം. അതിന് ഈ ഘട്ടങ്ങൾ പിന്തുടരുക:

1. നിലവിലുള്ള _app.py_ ഫയൽ ആരംഭബിന്ദുവായി ഉപയോഗിക്കുക
1. കണ്ടെത്തുക: `prompt` എന്ന വേരിയബിൾ; അതിന്റെ കോഡ് താഴെപ്പറയുന്നതിലേക്ക് മാറ്റുക:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ഇപ്പോൾ കോഡ് പ്രവർത്തിപ്പിച്ചാൽ, ഇതുപോലൊരു ഔട്ട്പുട്ട് കാണാനാകും:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ശ്രദ്ധിക്കുക, നിങ്ങളുടെ LLM നിർണയാത്മകമല്ല; അതിനാൽ പ്രോഗ്രാം പ്രവർത്തിപ്പിക്കുമ്പോഴെല്ലാം വ്യത്യസ്ത ഫലങ്ങൾ ലഭിച്ചേക്കാം.

   നല്ലത്, ഇത് എങ്ങനെ മെച്ചപ്പെടുത്താമെന്ന് നോക്കാം. ചേരുവകളും പാചകക്കുറിപ്പുകളുടെ എണ്ണവും പരിഷ്കരിക്കാനും മാറ്റാനും കഴിയുന്ന വിധത്തിൽ കോഡ് വഴക്കമുള്ളതാക്കണം.

1. താഴെപ്പറയുന്ന രീതിയിൽ കോഡ് മാറ്റാം:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   കോഡ് പരീക്ഷിച്ചുനോക്കുന്നത് ഇതുപോലെയാകാം:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ഫിൽട്ടറും ഷോപ്പിങ് ലിസ്റ്റും ചേർത്ത് മെച്ചപ്പെടുത്തുക

ഇപ്പോൾ പാചകക്കുറിപ്പുകൾ തയ്യാറാക്കാൻ കഴിയുന്ന ഒരു പ്രവർത്തനക്ഷമമായ ആപ്പ് നമുക്കുണ്ട്. പാചകക്കുറിപ്പുകളുടെ എണ്ണവും ഉപയോഗിക്കുന്ന ചേരുവകളും ഉപയോക്താവിന്റെ ഇൻപുട്ടിനെ ആശ്രയിക്കുന്നതിനാൽ അത് വഴക്കമുള്ളതുമാണ്.

ഇത് കൂടുതൽ മെച്ചപ്പെടുത്താൻ താഴെപ്പറയുന്നവ ചേർക്കണം:

- **ചേരുവകൾ ഒഴിവാക്കുക**. നമുക്ക് ഇഷ്ടമില്ലാത്തതോ അലർജിയുണ്ടാക്കുന്നതോ ആയ ചേരുവകൾ ഫിൽട്ടർ ചെയ്ത് ഒഴിവാക്കാൻ കഴിയണം. ഇതിനായി നിലവിലുള്ള പ്രോംപ്റ്റ് തിരുത്തി അതിന്റെ അവസാനം ഒരു ഫിൽട്ടർ വ്യവസ്ഥ ചേർക്കാം:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  മുകളിൽ നമ്മൾ ചേർക്കുന്നത് `{filter}` പ്രോംപ്റ്റിന്റെ അവസാനത്തിലാണ്. ഉപയോക്താവിൽ നിന്ന് ഫിൽട്ടർ മൂല്യവും സ്വീകരിക്കുന്നു.

  പ്രോഗ്രാം പ്രവർത്തിപ്പിക്കുമ്പോഴുള്ള ഒരു ഉദാഹരണ ഇൻപുട്ട് ഇതുപോലെയാകാം:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  കാണുന്നതുപോലെ, പാൽ അടങ്ങിയ എല്ലാ പാചകക്കുറിപ്പുകളും ഒഴിവാക്കിയിട്ടുണ്ട്. എന്നാൽ നിങ്ങൾക്ക് ലാക്ടോസ് അസഹിഷ്ണുതയുണ്ടെങ്കിൽ ചീസ് അടങ്ങിയ പാചകക്കുറിപ്പുകളും ഒഴിവാക്കേണ്ടിവന്നേക്കാം. അതിനാൽ വ്യക്തമായി പറയേണ്ടതുണ്ട്.

- **ഒരു ഷോപ്പിങ് ലിസ്റ്റ് തയ്യാറാക്കുക**. വീട്ടിൽ ഇതിനകം ഉള്ളവ പരിഗണിച്ച് വാങ്ങേണ്ട സാധനങ്ങളുടെ ഒരു പട്ടിക തയ്യാറാക്കണം.

  ഈ പ്രവർത്തനത്തിനായി എല്ലാം ഒരു പ്രോംപ്റ്റിൽ തന്നെ പരിഹരിക്കാൻ ശ്രമിക്കാം, അല്ലെങ്കിൽ രണ്ട് പ്രോംപ്റ്റുകളായി വിഭജിക്കാം. രണ്ടാമത്തെ സമീപനം പരീക്ഷിക്കാം. ഇവിടെ ഒരു അധിക പ്രോംപ്റ്റ് ചേർക്കാനാണ് നിർദേശിക്കുന്നത്. എന്നാൽ അത് പ്രവർത്തിക്കാൻ ആദ്യ പ്രോംപ്റ്റിന്റെ ഫലം രണ്ടാമത്തേതിൽ സന്ദർഭമായി ചേർക്കണം.

  ആദ്യ പ്രോംപ്റ്റിന്റെ ഫലം പ്രിന്റ് ചെയ്യുന്ന കോഡിലെ ഭാഗം കണ്ടെത്തി അതിനു താഴെ താഴെപ്പറയുന്ന കോഡ് ചേർക്കുക:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  താഴെപ്പറയുന്നവ ശ്രദ്ധിക്കുക:

  1. ആദ്യ പ്രോംപ്റ്റിൽ നിന്നുള്ള ഫലം പുതിയ പ്രോംപ്റ്റിലേക്ക് ചേർത്ത് ഞങ്ങൾ ഒരു പുതിയ പ്രോംപ്റ്റ് നിർമ്മിക്കുകയാണ്:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ഞങ്ങൾ ഒരു പുതിയ അഭ്യർത്ഥന നടത്തുന്നു; എന്നാൽ ആദ്യ പ്രോംപ്റ്റിൽ ആവശ്യപ്പെട്ട ടോക്കണുകളുടെ എണ്ണവും പരിഗണിച്ച്, ഇത്തവണ ഇങ്ങനെ പറയുന്നു `max_output_tokens` 1200 ആണ്.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     ഈ കോഡ് പരീക്ഷിച്ചുനോക്കുമ്പോൾ, ഇപ്പോൾ നമുക്ക് ലഭിക്കുന്ന ഔട്ട്പുട്ട് ഇതാണ്:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## നിങ്ങളുടെ സജ്ജീകരണം മെച്ചപ്പെടുത്തുക

ഇതുവരെ നമുക്കുള്ളത് പ്രവർത്തിക്കുന്ന കോഡാണ്. എന്നാൽ കാര്യങ്ങൾ കൂടുതൽ മെച്ചപ്പെടുത്താൻ ചില മാറ്റങ്ങൾ വരുത്തേണ്ടതുണ്ട്. ചെയ്യേണ്ട ചില കാര്യങ്ങൾ ഇവയാണ്:

- **രഹസ്യവിവരങ്ങൾ കോഡിൽ നിന്ന് വേർതിരിക്കുക**, API കീ പോലുള്ളവ. രഹസ്യവിവരങ്ങൾ കോഡിൽ ഉൾപ്പെടരുത്; അവ സുരക്ഷിതമായ ഒരു സ്ഥലത്ത് സൂക്ഷിക്കണം. രഹസ്യവിവരങ്ങൾ കോഡിൽ നിന്ന് വേർതിരിക്കാൻ, പരിസ്ഥിതി വേരിയബിളുകളും അവ ഒരു ഫയലിൽ നിന്ന് ലോഡ് ചെയ്യുന്നതിനുള്ള `python-dotenv` പോലുള്ള ലൈബ്രറികളും ഉപയോഗിക്കാം. കോഡിൽ അത് ഇങ്ങനെയായിരിക്കും:

  1. താഴെപ്പറയുന്ന ഉള്ളടക്കമുള്ള ഒരു `.env` ഫയൽ സൃഷ്ടിക്കുക:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ശ്രദ്ധിക്കുക: Microsoft Foundryയിലെ Azure OpenAI-യ്ക്ക് പകരം താഴെപ്പറയുന്ന പരിസ്ഥിതി വേരിയബിളുകൾ സജ്ജമാക്കണം:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     കോഡിൽ പരിസ്ഥിതി വേരിയബിളുകൾ ഇങ്ങനെ ലോഡ് ചെയ്യാം:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ടോക്കൺ ദൈർഘ്യത്തെക്കുറിച്ച്**. നമുക്ക് വേണ്ട ടെക്സ്റ്റ് സൃഷ്ടിക്കാൻ എത്ര ടോക്കണുകൾ ആവശ്യമാണെന്ന് പരിഗണിക്കണം. ടോക്കണുകൾക്ക് പണം ചെലവാകുന്നതിനാൽ, സാധിക്കുന്നിടത്തെല്ലാം ഉപയോഗിക്കുന്ന ടോക്കണുകളുടെ എണ്ണം കുറയ്ക്കാൻ ശ്രമിക്കണം. ഉദാഹരണത്തിന്, കുറച്ച് ടോക്കണുകൾ ഉപയോഗിക്കാവുന്ന രീതിയിൽ പ്രോംപ്റ്റ് രൂപപ്പെടുത്താൻ കഴിയുമോ?

  ഉപയോഗിക്കുന്ന ടോക്കണുകളുടെ എണ്ണം മാറ്റാൻ, നിങ്ങൾക്ക് `max_output_tokens` പരാമീറ്റർ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, 100 ടോക്കണുകൾ ഉപയോഗിക്കണമെങ്കിൽ ഇങ്ങനെ ചെയ്യാം:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **ടെമ്പറേച്ചർ ഉപയോഗിച്ച് പരീക്ഷണം നടത്തൽ**. ഇതുവരെ നമ്മൾ പരാമർശിച്ചിട്ടില്ലാത്ത, എന്നാൽ നമ്മുടെ പ്രോഗ്രാം എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്നതിന് പ്രധാനമായ ഒരു കാര്യമാണ് ടെമ്പറേച്ചർ. ടെമ്പറേച്ചർ മൂല്യം കൂടുന്തോറും ഔട്ട്പുട്ട് കൂടുതൽ യാദൃച്ഛികമാകും. മറിച്ച്, ടെമ്പറേച്ചർ മൂല്യം കുറയുന്തോറും ഔട്ട്പുട്ട് കൂടുതൽ പ്രവചനീയമാകും. നിങ്ങളുടെ ഔട്ട്പുട്ടിൽ വ്യത്യാസം വേണമോ എന്ന് പരിഗണിക്കുക.

  ടെമ്പറേച്ചർ മാറ്റാൻ, നിങ്ങൾക്ക് `temperature` പരാമീറ്റർ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, 0.5 ടെമ്പറേച്ചർ ഉപയോഗിക്കണമെങ്കിൽ ഇങ്ങനെ ചെയ്യാം:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > ശ്രദ്ധിക്കുക: 1.0-നോട് അടുക്കുന്തോറും ഔട്ട്പുട്ടിലെ വ്യത്യാസം കൂടും.

- **സാംപ്ലിംഗ് മോഡലിനെയും റീസണിംഗ് ക്രമീകരണത്തെയും ആശ്രയിച്ചിരിക്കുന്നു**. ഈ ഉദാഹരണങ്ങളിൽ റീസണിംഗ് പ്രവർത്തനരഹിതമാക്കിയ `gpt-6-luna` ഉപയോഗിക്കുന്നു. ടെമ്പറേച്ചർ നോട്ട്ബുക്കുകളും JavaScript സാമ്പിളും Chat Completions ഉപയോഗിക്കുന്നതിനാൽ, അവ `githubmodels-*` യും `reasoning_effort="none"` യും സജ്ജമാക്കുന്നു `max_completion_tokens` എന്നിവയ്ക്ക് പകരം. ടെമ്പറേച്ചറുകൾ താരതമ്യം ചെയ്യുമ്പോൾ ഈ ക്രമീകരണം നിലനിർത്തുക. പഴയ `gpt-5-mini` സാമ്പിളുകൾ ഈ സാംപ്ലിംഗ് നിയന്ത്രണങ്ങളെ പിന്തുണച്ചിരുന്നില്ല; മുമ്പ് ഹോസ്റ്റ് ചെയ്തിരുന്ന Llama തിരഞ്ഞെടുപ്പ് ഞങ്ങളുടെ അവലോകനത്തിനുള്ള അവസാന തീയതിക്ക് മുമ്പ് പിൻവലിക്കപ്പെടും. റീസണിംഗ് പ്രവർത്തനക്ഷമമാക്കിയ മോഡൽ ഉപയോഗിക്കുമ്പോൾ, ഇത് ഉപയോഗിക്കുക:
  - **പ്രോംപ്റ്റ് എഞ്ചിനീയറിംഗ്** - വ്യക്തമായ നിർദ്ദേശങ്ങൾ, ഉദാഹരണങ്ങൾ, ഘടനാപരമായ ഔട്ട്പുട്ട് (പാഠം കാണുക [04 - പ്രോംപ്റ്റ് എഞ്ചിനീയറിംഗ്](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) സാംപ്ലിംഗ് ക്രമീകരണങ്ങൾ മുമ്പ് ചെയ്തിരുന്ന ജോലി ചെയ്യുന്നു.
  - **റീസണിംഗ് നിയന്ത്രണങ്ങൾ** - റീസണിംഗ് എഫർട്ട് പോലുള്ള പരാമീറ്ററുകൾ/യും വെർബോസിറ്റിയും റീസണിംഗിന്റെ ആഴം, ലേറ്റൻസി, ചെലവ് എന്നിവയ്ക്കിടയിലെ സന്തുലിതാവസ്ഥ മാറ്റുന്നു.

  മോഡലുകൾ മാറ്റുന്നതിന് മുമ്പ് [GPT-6 പാരാമീറ്റർ മാർഗ്ഗനിർദ്ദേശവും](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) യും [Azure റീസണിംഗ് പിന്തുണയും](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) പരിശോധിക്കുക. റീസണിംഗ് ശേഷിയുള്ള ഒരു മോഡൽ സാംപ്ലിംഗ് നിയന്ത്രണങ്ങൾ സ്വയമേവ സ്വീകരിക്കണമെന്നില്ല. ചെറിയ ടോക്കൺ പരിധിയിൽ റീസണിംഗ് ടോക്കണുകളും ഉൾപ്പെടും; അതിനാൽ ദൃശ്യമായ ഔട്ട്പുട്ടിന് ഇടം നൽകാൻ ഈ ചെറിയ പരിശീലനങ്ങൾ റീസണിംഗ് പ്രവർത്തനരഹിതമാക്കുന്നു.

## അസൈൻമെന്റ്

ഈ അസൈൻമെന്റിനായി, എന്ത് നിർമ്മിക്കണമെന്ന് നിങ്ങൾക്ക് തിരഞ്ഞെടുക്കാം.

ചില നിർദ്ദേശങ്ങൾ ഇതാ:

- റെസിപ്പി ജനറേറ്റർ ആപ്പ് കൂടുതൽ മെച്ചപ്പെടുത്താൻ അതിൽ മാറ്റങ്ങൾ വരുത്തുക. ടെമ്പറേച്ചർ മൂല്യങ്ങളും പ്രോംപ്റ്റുകളും പരീക്ഷിച്ചുനോക്കി എന്തൊക്കെ ചെയ്യാനാകുമെന്ന് കണ്ടെത്തുക.
- ഒരു "പഠന സഹായി" നിർമ്മിക്കുക. Python പോലുള്ള ഒരു വിഷയത്തെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകാൻ ഈ ആപ്പിന് കഴിയണം. "Python-ലെ ഒരു പ്രത്യേക വിഷയം എന്താണ്?" എന്നതുപോലുള്ള പ്രോംപ്റ്റുകളോ, ഒരു പ്രത്യേക വിഷയത്തിനുള്ള കോഡ് കാണിച്ചുതരാൻ ആവശ്യപ്പെടുന്ന പ്രോംപ്റ്റോ ഉപയോഗിക്കാം.
- ചരിത്ര ബോട്ട്: ഒരു പ്രത്യേക ചരിത്രവ്യക്തിയായി അഭിനയിക്കാൻ ബോട്ടിനോട് നിർദ്ദേശിച്ച്, ആ വ്യക്തിയുടെ ജീവിതത്തെയും കാലഘട്ടത്തെയും കുറിച്ച് ചോദ്യങ്ങൾ ചോദിച്ച് ചരിത്രത്തെ സജീവമാക്കുക.

## പരിഹാരം

### പഠന സഹായി

തുടക്കത്തിനുള്ള ഒരു പ്രോംപ്റ്റ് താഴെ നൽകിയിരിക്കുന്നു. അത് ഉപയോഗിച്ചുനോക്കുകയും നിങ്ങളുടെ ഇഷ്ടാനുസരണം മാറ്റങ്ങൾ വരുത്തുകയും ചെയ്യുക.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ചരിത്ര ബോട്ട്

നിങ്ങൾക്ക് ഉപയോഗിക്കാവുന്ന ചില പ്രോംപ്റ്റുകൾ ഇതാ:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## അറിവ് പരിശോധിക്കുക

ടെമ്പറേച്ചർ എന്ന ആശയം എന്താണ് ചെയ്യുന്നത്?

1. ഔട്ട്പുട്ട് എത്രത്തോളം യാദൃച്ഛികമാണെന്ന് ഇത് നിയന്ത്രിക്കുന്നു.
1. പ്രതികരണം എത്ര വലുതാണെന്ന് ഇത് നിയന്ത്രിക്കുന്നു.
1. എത്ര ടോക്കണുകൾ ഉപയോഗിക്കണമെന്ന് ഇത് നിയന്ത്രിക്കുന്നു.

## 🚀 വെല്ലുവിളി

അസൈൻമെന്റിൽ പ്രവർത്തിക്കുമ്പോൾ, ടെമ്പറേച്ചർ മാറ്റിമാറ്റി പരീക്ഷിക്കുക; അത് 0, 0.5, 1 എന്നിങ്ങനെ സജ്ജമാക്കിനോക്കുക. 0-ൽ വ്യത്യാസം ഏറ്റവും കുറവും 1-ൽ ഏറ്റവും കൂടുതലുമാണെന്ന് ഓർക്കുക. നിങ്ങളുടെ ആപ്പിന് ഏത് മൂല്യമാണ് ഏറ്റവും അനുയോജ്യം?

## മികച്ച പ്രവർത്തനം! നിങ്ങളുടെ പഠനം തുടരുക

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങളുടെ [ജനറേറ്റീവ് AI പഠന ശേഖരം](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) പരിശോധിച്ച് ജനറേറ്റീവ് AI-യെക്കുറിച്ചുള്ള അറിവ് തുടർന്നും മെച്ചപ്പെടുത്തുക!

പാഠം 7-ലേക്ക് പോകുക; അവിടെ നമ്മൾ [ചാറ്റ് ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുന്നത്](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->