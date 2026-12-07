# ടെക്സ്റ്റ് ജനറേഷൻ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ

[![ടെക്സ്റ്റ് ജനറേഷൻ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ](../../../translated_images/ml/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ഈ പാഠത്തിന്റെ വീഡിയോ കാണാൻ മുകളിലെ ചിത്രത്തിൽ ക്ലിക്കുചെയ്യുക)_

ഈ പാഠ്യപദ്ധതിയിൽ ഇതുവരെ നിങ്ങൾ കണ്ടതുപോലെ, പ്രോംപ്റ്റുകൾ പോലുള്ള അടിസ്ഥാന ആശയങ്ങളും "പ്രോംപ്റ്റ് എഞ്ചിനീയറിംഗ്" എന്ന ഒരു പഠനമേഖല തന്നെയും ഉണ്ട്. ChatGPT, Office 365, Microsoft Power Platform തുടങ്ങിയ നിരവധി ടൂളുകൾ ഉപയോഗിച്ച് പ്രോംപ്റ്റുകളിലൂടെ വിവിധ കാര്യങ്ങൾ ചെയ്യാൻ കഴിയും.

ഒരു ആപ്പിൽ ഇത്തരം അനുഭവം ചേർക്കാൻ, പ്രോംപ്റ്റുകൾ, കംപ്ലീഷനുകൾ തുടങ്ങിയ ആശയങ്ങൾ മനസ്സിലാക്കുകയും ഉപയോഗിക്കാൻ ഒരു ലൈബ്രറി തിരഞ്ഞെടുക്കുകയും വേണം. അതാണ് ഈ അധ്യായത്തിൽ നിങ്ങൾ പഠിക്കുന്നത്.

## ആമുഖം

ഈ അധ്യായത്തിൽ നിങ്ങൾ:

- openai ലൈബ്രറിയെയും അതിന്റെ അടിസ്ഥാന ആശയങ്ങളെയും കുറിച്ച് പഠിക്കും.
- openai ഉപയോഗിച്ച് ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കും.
- പ്രോംപ്റ്റ്, ടെംപറേച്ചർ, ടോക്കണുകൾ തുടങ്ങിയ ആശയങ്ങൾ ഉപയോഗിച്ച് ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കുന്നത് എങ്ങനെയെന്ന് മനസ്സിലാക്കും.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം നിങ്ങൾക്ക് ഇവ ചെയ്യാൻ കഴിയും:

- ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് എന്താണെന്ന് വിശദീകരിക്കുക.
- openai ഉപയോഗിച്ച് ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കുക.
- വൈവിധ്യമാർന്ന ഔട്ട്പുട്ട് ലഭിക്കാൻ കൂടുതലോ കുറവോ ടോക്കണുകൾ ഉപയോഗിക്കാനും ടെംപറേച്ചർ മാറ്റാനും നിങ്ങളുടെ ആപ്പ് ക്രമീകരിക്കുക.

## എന്താണ് ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ്?

സാധാരണയായി ഒരു ആപ്പ് നിർമ്മിക്കുമ്പോൾ അതിന് താഴെപ്പറയുന്നതുപോലുള്ള ഏതെങ്കിലും തരത്തിലുള്ള ഇന്റർഫേസ് ഉണ്ടായിരിക്കും:

- കമാൻഡ് അധിഷ്ഠിതം. ഒരു കമാൻഡ് ടൈപ്പ് ചെയ്യുമ്പോൾ അതനുസരിച്ച് ഒരു ജോലി ചെയ്യുന്ന സാധാരണ ആപ്പുകളാണ് കൺസോൾ ആപ്പുകൾ. ഉദാഹരണത്തിന്, `git` ഒരു കമാൻഡ് അധിഷ്ഠിത ആപ്പാണ്.
- യൂസർ ഇന്റർഫേസ് (UI). ചില ആപ്പുകൾക്ക് ഗ്രാഫിക്കൽ യൂസർ ഇന്റർഫേസുകൾ ഉണ്ട് (GUI-കൾ) ഇവയിൽ നിങ്ങൾക്ക് ബട്ടണുകളിൽ ക്ലിക്കുചെയ്യാനും ടെക്സ്റ്റ് നൽകാനും ഓപ്ഷനുകൾ തിരഞ്ഞെടുക്കാനും മറ്റും കഴിയും.

### കൺസോൾ, UI ആപ്പുകൾക്ക് പരിമിതികളുണ്ട്

നിങ്ങൾ ഒരു കമാൻഡ് ടൈപ്പ് ചെയ്യുന്ന കമാൻഡ് അധിഷ്ഠിത ആപ്പുമായി ഇതിനെ താരതമ്യം ചെയ്യുക:

- **ഇതിന് പരിമിതികളുണ്ട്**. ഏത് കമാൻഡും ടൈപ്പ് ചെയ്യാനാവില്ല; ആപ്പ് പിന്തുണയ്ക്കുന്നവ മാത്രം ഉപയോഗിക്കാം.
- **ഭാഷാ നിർദിഷ്ടം**. ചില ആപ്പുകൾ പല ഭാഷകളെയും പിന്തുണയ്ക്കുന്നു. എന്നാൽ കൂടുതൽ ഭാഷകൾക്ക് പിന്തുണ ചേർക്കാൻ കഴിയുമെങ്കിലും, ആപ്പ് സാധാരണയായി ഒരു പ്രത്യേക ഭാഷയ്ക്കുവേണ്ടിയാണ് നിർമ്മിച്ചിരിക്കുന്നത്.

### ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പുകളുടെ പ്രയോജനങ്ങൾ

അപ്പോൾ ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് എങ്ങനെയാണ് വ്യത്യസ്തമാകുന്നത്?

ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പിൽ നിങ്ങൾക്ക് കൂടുതൽ സ്വാതന്ത്ര്യമുണ്ട്; ഒരു കൂട്ടം കമാൻഡുകളിലോ ഒരു പ്രത്യേക ഇൻപുട്ട് ഭാഷയിലോ ഒതുങ്ങേണ്ടതില്ല. പകരം, ആപ്പുമായി സംവദിക്കാൻ സ്വാഭാവിക ഭാഷ ഉപയോഗിക്കാം. മറ്റൊരു പ്രയോജനം, വിപുലമായ വിവരശേഖരം ഉപയോഗിച്ച് പരിശീലിപ്പിച്ച ഒരു ഡാറ്റാ ഉറവിടവുമായാണ് നിങ്ങൾ സംവദിക്കുന്നത് എന്നതാണ്. അതേസമയം, ഒരു പരമ്പരാഗത ആപ്പ് ഡാറ്റാബേസിലുള്ള വിവരങ്ങളിൽ മാത്രമായി പരിമിതപ്പെട്ടേക്കാം.

### ഒരു ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് ഉപയോഗിച്ച് എനിക്ക് എന്തൊക്കെ നിർമ്മിക്കാം?

നിങ്ങൾക്ക് പലതും നിർമ്മിക്കാനാകും. ഉദാഹരണത്തിന്:

- **ഒരു ചാറ്റ്ബോട്ട്**. നിങ്ങളുടെ കമ്പനിയും അതിന്റെ ഉൽപ്പന്നങ്ങളും പോലുള്ള വിഷയങ്ങളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്ന ഒരു ചാറ്റ്ബോട്ട് നല്ലൊരു തിരഞ്ഞെടുപ്പായിരിക്കും.
- **സഹായി**. ടെക്സ്റ്റ് സംഗ്രഹിക്കുക, അതിൽ നിന്ന് ഉൾക്കാഴ്ചകൾ നേടുക, റെസ്യൂമെ പോലുള്ള ടെക്സ്റ്റ് സൃഷ്ടിക്കുക തുടങ്ങിയ കാര്യങ്ങളിൽ LLM-കൾ മികച്ചതാണ്.
- **കോഡ് അസിസ്റ്റന്റ്**. നിങ്ങൾ ഉപയോഗിക്കുന്ന ഭാഷാ മോഡലിനെ ആശ്രയിച്ച്, കോഡ് എഴുതാൻ സഹായിക്കുന്ന ഒരു കോഡ് അസിസ്റ്റന്റ് നിർമ്മിക്കാം. ഉദാഹരണത്തിന്, കോഡ് എഴുതാൻ നിങ്ങളെ സഹായിക്കാൻ GitHub Copilot പോലുള്ള ഒരു ഉൽപ്പന്നവും ChatGPT-യും ഉപയോഗിക്കാം.

## എനിക്ക് എങ്ങനെ തുടങ്ങാം?

ഒരു LLM-മായി സംയോജിപ്പിക്കാനുള്ള വഴി കണ്ടെത്തേണ്ടതുണ്ട്. സാധാരണയായി അതിന് താഴെപ്പറയുന്ന രണ്ട് മാർഗങ്ങളുണ്ട്:

- ഒരു API ഉപയോഗിക്കുക. ഇവിടെ നിങ്ങളുടെ പ്രോംപ്റ്റ് ഉൾപ്പെടുത്തി വെബ് റിക്വസ്റ്റുകൾ സൃഷ്ടിക്കുകയും തിരികെ ജനറേറ്റ് ചെയ്ത ടെക്സ്റ്റ് നേടുകയും ചെയ്യുന്നു.
- ഒരു ലൈബ്രറി ഉപയോഗിക്കുക. API കോളുകളെ പൊതിഞ്ഞ് ഉപയോഗിക്കാൻ എളുപ്പമാക്കാൻ ലൈബ്രറികൾ സഹായിക്കുന്നു.

## ലൈബ്രറികൾ/SDK-കൾ

LLM-കളുമായി പ്രവർത്തിക്കാൻ അറിയപ്പെടുന്ന ചില ലൈബ്രറികൾ ഇവയാണ്:

- **openai**, നിങ്ങളുടെ മോഡലുമായി ബന്ധിപ്പിക്കാനും പ്രോംപ്റ്റുകൾ അയയ്ക്കാനും ഈ ലൈബ്രറി എളുപ്പമാക്കുന്നു.

കൂടുതൽ ഉയർന്ന തലത്തിൽ പ്രവർത്തിക്കുന്ന ലൈബ്രറികളും ഉണ്ട്. ഉദാഹരണത്തിന്:

- **Langchain**. Langchain അറിയപ്പെടുന്ന ഒരു ലൈബ്രറിയാണ്; ഇത് Python-നെ പിന്തുണയ്ക്കുന്നു.
- **Semantic Kernel**. C#, Python, Java എന്നീ ഭാഷകളെ പിന്തുണയ്ക്കുന്ന Microsoft-ന്റെ ഒരു ലൈബ്രറിയാണ് Semantic Kernel.

## openai ഉപയോഗിച്ചുള്ള ആദ്യ ആപ്പ്

നമ്മുടെ ആദ്യ ആപ്പ് എങ്ങനെ നിർമ്മിക്കാം, ഏതൊക്കെ ലൈബ്രറികൾ വേണം, എത്രത്തോളം ജോലി ആവശ്യമാണ് തുടങ്ങിയവ നോക്കാം.

### openai ഇൻസ്റ്റാൾ ചെയ്യുക

OpenAI അല്ലെങ്കിൽ Azure OpenAI-യുമായി സംവദിക്കാൻ നിരവധി ലൈബ്രറികൾ ലഭ്യമാണ്. C#, Python, JavaScript, Java തുടങ്ങിയ നിരവധി പ്രോഗ്രാമിംഗ് ഭാഷകളും ഉപയോഗിക്കാം. ഞങ്ങൾ തിരഞ്ഞെടുത്തിരിക്കുന്നത് `openai` Python ലൈബ്രറിയാണ്, അതിനാൽ `pip` ഉപയോഗിച്ച് അത് ഇൻസ്റ്റാൾ ചെയ്യും.

```bash
pip install openai
```

### ഒരു റിസോഴ്‌സ് സൃഷ്ടിക്കുക

നിങ്ങൾ താഴെപ്പറയുന്ന ഘട്ടങ്ങൾ നടപ്പിലാക്കേണ്ടതുണ്ട്:

- Azure-ൽ ഒരു അക്കൗണ്ട് സൃഷ്ടിക്കുക [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI-യിലേക്ക് ആക്സസ് നേടുക. സന്ദർശിക്കുക [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) എന്നിട്ട് ആക്സസിനായി അപേക്ഷിക്കുക.

  > [!NOTE]
  > ഇത് എഴുതുന്ന സമയത്ത്, Azure OpenAI-യിലേക്കുള്ള ആക്സസിനായി നിങ്ങൾ അപേക്ഷിക്കേണ്ടതുണ്ട്.

- Python ഇൻസ്റ്റാൾ ചെയ്യുക <https://www.python.org/>
- ഒരു Azure OpenAI Service റിസോഴ്‌സ് സൃഷ്ടിച്ചിരിക്കണം. എങ്ങനെയെന്ന് അറിയാൻ ഈ ഗൈഡ് കാണുക: [ഒരു റിസോഴ്‌സ് സൃഷ്ടിക്കുക](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API കീയും എൻഡ്‌പോയിന്റും കണ്ടെത്തുക

ഈ ഘട്ടത്തിൽ, നിങ്ങളുടെ `openai` ലൈബ്രറി ഏത് API കീ ഉപയോഗിക്കണമെന്ന് അറിയിക്കേണ്ടതുണ്ട്. നിങ്ങളുടെ API കീ കണ്ടെത്താൻ, Azure OpenAI റിസോഴ്‌സിലെ "Keys and Endpoint" വിഭാഗത്തിലേക്ക് പോയി "Key 1" എന്നതിന്റെ മൂല്യം പകർത്തുക.

![Azure Portal-ലെ Keys and Endpoint റിസോഴ്‌സ് ബ്ലേഡ്](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ഇപ്പോൾ ഈ വിവരങ്ങൾ പകർത്തിയതിനാൽ, അവ ഉപയോഗിക്കാൻ ലൈബ്രറികൾക്ക് നിർദേശം നൽകാം.

> [!NOTE]
> നിങ്ങളുടെ API കീ കോഡിൽ നിന്ന് വേർതിരിച്ചു വയ്ക്കുന്നത് നല്ലതാണ്. എൻവയോൺമെന്റ് വേരിയബിളുകൾ ഉപയോഗിച്ച് അത് ചെയ്യാം.
>
> - എൻവയോൺമെന്റ് വേരിയബിൾ `OPENAI_API_KEY` നിങ്ങളുടെ API കീയായി സജ്ജമാക്കുക.
>   `export OPENAI_API_KEY='sk-...'`

### Azure കോൺഫിഗറേഷൻ സജ്ജമാക്കുക

നിങ്ങൾ Azure OpenAI ആണ് ഉപയോഗിക്കുന്നതെങ്കിൽ (ഇപ്പോൾ Microsoft Foundry-യുടെ ഭാഗമാണ്), കോൺഫിഗറേഷൻ ഇങ്ങനെ സജ്ജമാക്കാം. ഞങ്ങൾ സാധാരണ `OpenAI` ക്ലയന്റ് Azure OpenAI-യുടെ `/openai/v1/` എൻഡ്‌പോയിന്റിലേക്ക് ചൂണ്ടിക്കാണിച്ച് ഉപയോഗിക്കുന്നു. ഇത് Responses API-യുമായി പ്രവർത്തിക്കുകയും ഇതിന്റെ ആവശ്യമില്ലാതിരിക്കുകയും ചെയ്യുന്നു `api_version`:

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
- `base_url`, ഇത് നിങ്ങളുടെ Foundry റിസോഴ്‌സ് എൻഡ്‌പോയിന്റാണ്; ഇതിന്റെ അവസാനം `/openai/v1/` ചേർത്തിരിക്കുന്നു. സ്ഥിരതയുള്ള v1 എൻഡ്‌പോയിന്റ് OpenAI, Azure OpenAI എന്നിവയിൽ പ്രവർത്തിക്കുന്നു; ഇതിനായി `api_version` മാനേജ്മെന്റ് ആവശ്യമില്ല.

> [!NOTE] > `os.environ` എൻവയോൺമെന്റ് വേരിയബിളുകൾ വായിക്കുന്നു. ഇത് ഉപയോഗിച്ച് `AZURE_OPENAI_API_KEY` പോലുള്ള എൻവയോൺമെന്റ് വേരിയബിളുകളും `AZURE_OPENAI_ENDPOINT`എന്ന വേരിയബിളും വായിക്കാം. ഈ എൻവയോൺമെന്റ് വേരിയബിളുകൾ നിങ്ങളുടെ ടെർമിനലിലോ ഇതുപോലുള്ള ഒരു ലൈബ്രറി ഉപയോഗിച്ചോ സജ്ജമാക്കുക: `dotenv`.

## ടെക്സ്റ്റ് ജനറേറ്റ് ചെയ്യുക

ടെക്സ്റ്റ് ജനറേറ്റ് ചെയ്യാൻ Responses API ഉപയോഗിക്കേണ്ടത് ഈ `responses.create` മെതേഡ് വഴിയാണ്. ഇതാ ഒരു ഉദാഹരണം:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

മുകളിലെ കോഡിൽ, ഞങ്ങൾ ഒരു response സൃഷ്ടിച്ച് ഉപയോഗിക്കേണ്ട model-ഉം prompt-ഉം അതിന് നൽകുന്നു. തുടർന്ന് ജനറേറ്റ് ചെയ്ത ടെക്സ്റ്റ് പ്രിന്റ് ചെയ്യാൻ ഉപയോഗിക്കുന്നത് `response.output_text`.

### മൾട്ടി-ടേൺ സംഭാഷണങ്ങൾ

ഒറ്റ ടേൺ ടെക്സ്റ്റ് ജനറേഷനും മൾട്ടി-ടേൺ ചാറ്റ്ബോട്ടുകൾക്കും Responses API അനുയോജ്യമാണ്. സന്ദേശങ്ങളുടെ ഒരു പട്ടിക `input` ൽ നൽകി ഒരു സംഭാഷണം രൂപപ്പെടുത്താം:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

ഈ പ്രവർത്തനത്തെക്കുറിച്ച് വരാനിരിക്കുന്ന ഒരു അധ്യായത്തിൽ കൂടുതൽ വിവരിക്കും.

## പരിശീലനം - നിങ്ങളുടെ ആദ്യ ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ്

openai എങ്ങനെ സജ്ജീകരിക്കാമെന്നും കോൺഫിഗർ ചെയ്യാമെന്നും പഠിച്ചുകഴിഞ്ഞതിനാൽ, നിങ്ങളുടെ ആദ്യ ടെക്സ്റ്റ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കാനുള്ള സമയമായി. ആപ്പ് നിർമ്മിക്കാൻ ഈ ഘട്ടങ്ങൾ പിന്തുടരുക:

1. ഒരു virtual environment സൃഷ്ടിച്ച് openai ഇൻസ്റ്റാൾ ചെയ്യുക:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > നിങ്ങൾ Windows ആണ് ഉപയോഗിക്കുന്നതെങ്കിൽ `venv\Scripts\activate` എന്നതിനുപകരം ടൈപ്പ് ചെയ്യുക `source venv/bin/activate`.

   > [!NOTE]
   > നിങ്ങളുടെ Azure OpenAI key കണ്ടെത്താൻ സന്ദർശിക്കുക [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) തുടർന്ന് തിരയുക `Open AI` ശേഷം തിരഞ്ഞെടുക്കുക `Open AI resource` തുടർന്ന് തിരഞ്ഞെടുക്കുക `Keys and Endpoint` ശേഷം പകർത്തുക `Key 1` എന്നതിന്റെ മൂല്യം.

1. ഒരു _app.py_ ഫയൽ സൃഷ്ടിച്ച് അതിൽ താഴെയുള്ള കോഡ് ചേർക്കുക:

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
   > നിങ്ങൾ സാധാരണ OpenAI ആണ് ഉപയോഗിക്കുന്നതെങ്കിൽ (Azure അല്ല), ഉപയോഗിക്കുക `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ഇല്ലാതെ `base_url`) കൂടാതെ deployment പേരിനുപകരം ഇതുപോലുള്ള ഒരു model പേര് നൽകുക: `gpt-5-mini` എന്നത്.

   താഴെ കാണുന്നതുപോലുള്ള ഒരു ഔട്ട്പുട്ട് നിങ്ങൾക്ക് ലഭിക്കും:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## വ്യത്യസ്ത ആവശ്യങ്ങൾക്ക് വ്യത്യസ്ത തരം prompt-കൾ

ഒരു prompt ഉപയോഗിച്ച് ടെക്സ്റ്റ് എങ്ങനെ ജനറേറ്റ് ചെയ്യാമെന്ന് നിങ്ങൾ കണ്ടുകഴിഞ്ഞു. വ്യത്യസ്ത തരം ടെക്സ്റ്റുകൾ ജനറേറ്റ് ചെയ്യാൻ പരിഷ്കരിക്കാവുന്ന ഒരു പ്രോഗ്രാമും നിങ്ങൾ പ്രവർത്തിപ്പിക്കുന്നുണ്ട്.

എല്ലാത്തരം ജോലികൾക്കും prompt-കൾ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്:

- **ഒരു തരം ടെക്സ്റ്റ് ജനറേറ്റ് ചെയ്യുക**. ഉദാഹരണത്തിന്, നിങ്ങൾക്ക് ഒരു കവിതയോ ക്വിസിനുള്ള ചോദ്യങ്ങളോ മറ്റോ ജനറേറ്റ് ചെയ്യാം.
- **വിവരങ്ങൾ തിരയുക**. വിവരങ്ങൾ തിരയാൻ prompt-കൾ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, 'വെബ് ഡെവലപ്‌മെന്റിൽ CORS എന്നാൽ എന്താണ്?'
- **കോഡ് ജനറേറ്റ് ചെയ്യുക**. കോഡ് ജനറേറ്റ് ചെയ്യാൻ prompt-കൾ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, ഇമെയിലുകൾ സാധൂകരിക്കാനുള്ള ഒരു regular expression വികസിപ്പിക്കാം. അല്ലെങ്കിൽ ഒരു വെബ് ആപ്പ് പോലുള്ള സമ്പൂർണ പ്രോഗ്രാം തന്നെ ജനറേറ്റ് ചെയ്തുകൂടേ?

## കൂടുതൽ പ്രായോഗികമായ ഒരു ഉപയോഗം: റെസിപ്പി ജനറേറ്റർ

നിങ്ങളുടെ വീട്ടിൽ ചില ചേരുവകളുണ്ടെന്നും എന്തെങ്കിലും പാകം ചെയ്യാൻ ആഗ്രഹിക്കുന്നുവെന്നും കരുതുക. അതിന് ഒരു റെസിപ്പി വേണം. റെസിപ്പികൾ കണ്ടെത്താൻ ഒരു സെർച്ച് എഞ്ചിനോ LLM-ഓ ഉപയോഗിക്കാം.

ഇതുപോലെ ഒരു prompt എഴുതാം:

> "ചിക്കൻ, ഉരുളക്കിഴങ്ങ്, കാരറ്റ് എന്നീ ചേരുവകൾ ഉപയോഗിച്ചുള്ള വിഭവങ്ങളുടെ 5 റെസിപ്പികൾ കാണിക്കൂ. ഓരോ റെസിപ്പിയിലും ഉപയോഗിക്കുന്ന എല്ലാ ചേരുവകളും പട്ടികപ്പെടുത്തുക"

മുകളിലെ prompt നൽകിയാൽ, ഇതുപോലൊരു പ്രതികരണം ലഭിച്ചേക്കാം:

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

ഈ ഫലം മികച്ചതാണ്; എന്താണ് പാകം ചെയ്യേണ്ടതെന്ന് എനിക്കറിയാം. ഈ ഘട്ടത്തിൽ ഉപകാരപ്രദമായ മെച്ചപ്പെടുത്തലുകൾ ഇവയാകാം:

- എനിക്ക് ഇഷ്ടമില്ലാത്തതോ അലർജിയുള്ളതോ ആയ ചേരുവകൾ ഒഴിവാക്കുക.
- എല്ലാ ചേരുവകളും വീട്ടിൽ ഇല്ലെങ്കിൽ ഉപയോഗിക്കാൻ ഒരു ഷോപ്പിംഗ് ലിസ്റ്റ് തയ്യാറാക്കുക.

മുകളിലുള്ള ആവശ്യങ്ങൾക്കായി, നമുക്ക് ഒരു അധിക prompt ചേർക്കാം:

> "എനിക്ക് വെളുത്തുള്ളിയോട് അലർജിയുള്ളതിനാൽ അതുള്ള റെസിപ്പികൾ നീക്കം ചെയ്ത് പകരം മറ്റെന്തെങ്കിലും ചേർക്കുക. കൂടാതെ, ചിക്കൻ, ഉരുളക്കിഴങ്ങ്, കാരറ്റ് എന്നിവ എന്റെ വീട്ടിൽ നേരത്തേയുണ്ടെന്ന് പരിഗണിച്ച് റെസിപ്പികൾക്കായി ഒരു ഷോപ്പിംഗ് ലിസ്റ്റും തയ്യാറാക്കുക."

ഇപ്പോൾ നിങ്ങൾക്ക് ഒരു പുതിയ ഫലം ലഭിക്കും, അതായത്:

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

വെളുത്തുള്ളി പരാമർശിക്കാത്ത അഞ്ച് റെസിപ്പികളും വീട്ടിൽ നേരത്തേയുള്ളവ പരിഗണിച്ചുള്ള ഒരു ഷോപ്പിംഗ് ലിസ്റ്റും നിങ്ങൾക്കുണ്ട്.

## പരിശീലനം - ഒരു റെസിപ്പി ജനറേറ്റർ നിർമ്മിക്കുക

ഇപ്പോൾ നാം ഒരു സാഹചര്യം പരിശോധിച്ചുകഴിഞ്ഞതിനാൽ, അതിന് അനുയോജ്യമായ കോഡ് എഴുതാം. അതിനായി ഈ ഘട്ടങ്ങൾ പിന്തുടരുക:

1. നിലവിലുള്ള _app.py_ ഫയൽ ഒരു ആരംഭ പോയിന്റായി ഉപയോഗിക്കുക
1. കണ്ടെത്തുക `prompt` എന്ന variable കണ്ടെത്തി അതിന്റെ കോഡ് താഴെ കാണുന്നതുപോലെ മാറ്റുക:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ഇപ്പോൾ കോഡ് പ്രവർത്തിപ്പിച്ചാൽ, ഇതുപോലൊരു ഔട്ട്പുട്ട് നിങ്ങൾക്ക് ലഭിക്കും:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > കുറിപ്പ്: നിങ്ങളുടെ LLM നിർണിത സ്വഭാവമുള്ളതല്ല, അതിനാൽ പ്രോഗ്രാം ഓരോ തവണ പ്രവർത്തിപ്പിക്കുമ്പോഴും വ്യത്യസ്ത ഫലങ്ങൾ ലഭിച്ചേക്കാം.

   കൊള്ളാം, ഇനി ഇത് എങ്ങനെ മെച്ചപ്പെടുത്താമെന്ന് നോക്കാം. ചേരുവകളും റെസിപ്പികളുടെ എണ്ണവും മാറ്റാനാകുന്ന തരത്തിൽ കോഡ് അയവുള്ളതാണെന്ന് ഉറപ്പാക്കണം.

1. നമുക്ക് കോഡ് താഴെ പറയുന്ന രീതിയിൽ മാറ്റാം:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   കോഡ് പരീക്ഷണാടിസ്ഥാനത്തിൽ പ്രവർത്തിപ്പിക്കുമ്പോൾ ഫലം ഇതുപോലെയാകാം:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ഫിൽട്ടറും ഷോപ്പിംഗ് ലിസ്റ്റും ചേർത്ത് മെച്ചപ്പെടുത്തുക

നമുക്കിപ്പോൾ റെസിപ്പികൾ തയ്യാറാക്കാൻ കഴിയുന്ന ഒരു ആപ്പുണ്ട്. റെസിപ്പികളുടെ എണ്ണവും ഉപയോഗിക്കുന്ന ചേരുവകളും ഉപയോക്താവിൽ നിന്ന് സ്വീകരിക്കുന്നതിനാൽ അത് അയവുള്ളതുമാണ്.

ഇത് കൂടുതൽ മെച്ചപ്പെടുത്താൻ, താഴെപ്പറയുന്നവ ചേർക്കാം:

- **ചേരുവകൾ ഫിൽട്ടർ ചെയ്ത് ഒഴിവാക്കുക**. നമുക്ക് ഇഷ്ടമില്ലാത്തതോ അലർജിയുള്ളതോ ആയ ചേരുവകൾ ഫിൽട്ടർ ചെയ്ത് ഒഴിവാക്കാൻ കഴിയണം. ഇതിനായി നിലവിലുള്ള prompt തിരുത്തി അതിന്റെ അവസാനം ഇതുപോലെ ഒരു ഫിൽട്ടർ വ്യവസ്ഥ ചേർക്കാം:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  മുകളിൽ നാം ചേർക്കുന്നത് `{filter}` എന്നത് prompt-ന്റെ അവസാനത്തിലാണ്; കൂടാതെ ഫിൽട്ടറിന്റെ മൂല്യം ഉപയോക്താവിൽ നിന്ന് സ്വീകരിക്കുകയും ചെയ്യുന്നു.

  ഇപ്പോൾ പ്രോഗ്രാം പ്രവർത്തിപ്പിക്കുമ്പോഴുള്ള ഒരു ഉദാഹരണ ഇൻപുട്ട് ഇതുപോലെയാകാം:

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

  നിങ്ങൾക്ക് കാണാനാകുന്നതുപോലെ, പാലുള്ള എല്ലാ റെസിപ്പികളും ഫിൽട്ടർ ചെയ്ത് ഒഴിവാക്കിയിട്ടുണ്ട്. എന്നാൽ നിങ്ങൾക്ക് ലാക്ടോസ് അസഹിഷ്ണുതയുണ്ടെങ്കിൽ, ചീസുള്ള റെസിപ്പികളും ഒഴിവാക്കേണ്ടിവന്നേക്കാം. അതിനാൽ വ്യക്തമായി നിർദേശിക്കേണ്ടതുണ്ട്.

- **ഒരു ഷോപ്പിംഗ് ലിസ്റ്റ് തയ്യാറാക്കുക**. വീട്ടിൽ നേരത്തേയുള്ളവ പരിഗണിച്ച് ഒരു ഷോപ്പിംഗ് ലിസ്റ്റ് തയ്യാറാക്കണം.

  ഈ പ്രവർത്തനത്തിനായി എല്ലാം ഒറ്റ prompt-ൽ ചെയ്യാൻ ശ്രമിക്കുകയോ രണ്ട് prompt-കളായി വിഭജിക്കുകയോ ചെയ്യാം. നമുക്ക് രണ്ടാമത്തെ സമീപനം പരീക്ഷിക്കാം. ഇവിടെ ഒരു അധിക prompt ചേർക്കാനാണ് നിർദേശിക്കുന്നത്. എന്നാൽ അത് പ്രവർത്തിക്കാൻ ആദ്യത്തെ prompt-ന്റെ ഫലം രണ്ടാമത്തേതിന് context ആയി നൽകണം.

  ആദ്യത്തെ prompt-ന്റെ ഫലം പ്രിന്റ് ചെയ്യുന്ന കോഡിന്റെ ഭാഗം കണ്ടെത്തി അതിനു താഴെ ഈ കോഡ് ചേർക്കുക:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  താഴെപ്പറയുന്നവ ശ്രദ്ധിക്കുക:

  1. ആദ്യത്തെ prompt-ന്റെ ഫലം പുതിയ prompt-ലേക്ക് ചേർത്താണ് നാം പുതിയ prompt നിർമ്മിക്കുന്നത്:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. നാം ഒരു പുതിയ request നൽകുന്നു. എന്നാൽ ആദ്യത്തെ prompt-ൽ ആവശ്യപ്പെട്ട token-കളുടെ എണ്ണവും പരിഗണിക്കുന്നതിനാൽ, ഇത്തവണ `max_output_tokens` 1200 ആണെന്ന് പറയുന്നു.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     ഈ കോഡ് പരീക്ഷിച്ചു പ്രവർത്തിപ്പിക്കുമ്പോൾ, നമുക്ക് താഴെ കാണുന്ന ഔട്ട്പുട്ട് ലഭിക്കുന്നു:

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

ഇതുവരെ നമുക്കുള്ളത് പ്രവർത്തിക്കുന്ന കോഡാണ്, എന്നാൽ കാര്യങ്ങൾ കൂടുതൽ മെച്ചപ്പെടുത്താൻ ചില മാറ്റങ്ങൾ വരുത്തണം. ചെയ്യേണ്ട ചില കാര്യങ്ങൾ:

- **രഹസ്യങ്ങളെ കോഡിൽ നിന്ന് വേർതിരിക്കുക**, ഉദാഹരണത്തിന് API കീ. രഹസ്യങ്ങൾ കോഡിൽ ഉൾപ്പെടരുത്; അവ സുരക്ഷിതമായ സ്ഥലത്ത് സൂക്ഷിക്കണം. രഹസ്യങ്ങളെ കോഡിൽ നിന്ന് വേർതിരിക്കാൻ, പരിസ്ഥിതി വേരിയബിളുകളും `python-dotenv` ഒരു ഫയലിൽ നിന്ന് അവ ലോഡ് ചെയ്യാൻ ഉപയോഗിക്കുന്ന ലൈബ്രറികളും ഉപയോഗിക്കാം. കോഡിൽ അത് ഇങ്ങനെയായിരിക്കും:

  1. ഒരു `.env` ഫയൽ സൃഷ്ടിച്ച് അതിൽ താഴെപ്പറയുന്ന ഉള്ളടക്കം ചേർക്കുക:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ശ്രദ്ധിക്കുക, Microsoft Foundryയിലെ Azure OpenAI-യ്ക്ക് പകരം താഴെപ്പറയുന്ന പരിസ്ഥിതി വേരിയബിളുകളാണ് സജ്ജമാക്കേണ്ടത്:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     കോഡിൽ, പരിസ്ഥിതി വേരിയബിളുകൾ ഇങ്ങനെ ലോഡ് ചെയ്യാം:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ടോക്കൺ ദൈർഘ്യത്തെക്കുറിച്ച്**. നമുക്ക് ആവശ്യമായ വാചകം സൃഷ്ടിക്കാൻ എത്ര ടോക്കണുകൾ വേണമെന്ന് പരിഗണിക്കണം. ടോക്കണുകൾക്ക് ചെലവുണ്ട്; അതിനാൽ സാധ്യമാകുമ്പോഴെല്ലാം ഉപയോഗിക്കുന്ന ടോക്കണുകളുടെ എണ്ണം കുറയ്ക്കാൻ ശ്രമിക്കണം. ഉദാഹരണത്തിന്, കുറച്ച് ടോക്കണുകൾ ഉപയോഗിക്കാനാകുന്ന രീതിയിൽ പ്രോംപ്റ്റ് എഴുതാമോ?

  ഉപയോഗിക്കുന്ന ടോക്കണുകളുടെ എണ്ണം മാറ്റാൻ, `max_output_tokens` പാരാമീറ്റർ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, 100 ടോക്കണുകൾ ഉപയോഗിക്കണമെങ്കിൽ ഇങ്ങനെ ചെയ്യാം:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **താപനില പരീക്ഷിച്ചുനോക്കൽ**. ഇതുവരെ നമ്മൾ പരാമർശിച്ചിട്ടില്ലാത്ത ഒന്നാണ് താപനില; എന്നാൽ നമ്മുടെ പ്രോഗ്രാം എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്നതിൽ അതിന് പ്രധാന പങ്കുണ്ട്. താപനിലയുടെ മൂല്യം കൂടുന്തോറും ഔട്ട്പുട്ട് കൂടുതൽ യാദൃച്ഛികമാകും. മറിച്ച്, താപനിലയുടെ മൂല്യം കുറയുന്തോറും ഔട്ട്പുട്ട് കൂടുതൽ പ്രവചനീയമാകും. ഔട്ട്പുട്ടിൽ വൈവിധ്യം വേണമോ എന്ന് പരിഗണിക്കുക.

  താപനില മാറ്റാൻ, `temperature` പാരാമീറ്റർ ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, താപനില 0.5 ആക്കണമെങ്കിൽ ഇങ്ങനെ ചെയ്യാം:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > ശ്രദ്ധിക്കുക, മൂല്യം 1.0-നോട് അടുക്കുന്തോറും ഔട്ട്പുട്ടിൽ വൈവിധ്യം കൂടും.

- **തർക്കനിർണ്ണയ മോഡലുകൾ `temperature`**. ഇത് 2026-ലെ ഒരു പ്രധാന മാറ്റമാണ്. Microsoft Foundryയിലെ നിലവിലുള്ളതും ഒഴിവാക്കപ്പെടാത്തതുമായ മോഡലുകൾ **തർക്കനിർണ്ണയ മോഡലുകളാണ്** ((GPT-5 കുടുംബവും o-series-ഉം)) - ഇവ **പിന്തുണയ്ക്കുന്നില്ല `temperature` അല്ലെങ്കിൽ `top_p`** (അതുപോലും `max_tokens`; ഉപയോഗിക്കുക `max_output_tokens`)നിങ്ങൾ `temperature` എന്നതിലേക്ക് `gpt-5-mini` അയച്ചാൽ “parameter not supported” എന്ന പിശക് ലഭിക്കും. അതിനാൽ മുകളിലെ താപനില ഉദാഹരണം പരീക്ഷിക്കാൻ, sampling നിയന്ത്രണങ്ങളെ ഇപ്പോഴും പിന്തുണയ്ക്കുന്ന ഒരു മോഡൽ ഉപയോഗിക്കുക — ഉദാഹരണത്തിന് ഒരു ഓപ്പൺ **Llama** പോലുള്ള മോഡൽ `Llama-3.3-70B-Instruct` ഇതിൽ നിന്ന് [Microsoft Foundry മോഡൽ കാറ്റലോഗ്](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), Foundry Models വഴി വിളിക്കാവുന്ന / Azure AI Inference endpoint (അതേ രീതിയിൽ `githubmodels-*` സാമ്പിളുകൾ). GPT-5 പോലുള്ള തർക്കനിർണ്ണയ മോഡലുകളിൽ ഔട്ട്പുട്ടിനെ മറ്റൊരു രീതിയിൽ നിയന്ത്രിക്കാം:
  - **പ്രോംപ്റ്റ് എഞ്ചിനീയറിംഗ്** - വ്യക്തമായ നിർദ്ദേശങ്ങൾ, ഉദാഹരണങ്ങൾ, ഘടനാബദ്ധമായ ഔട്ട്പുട്ട് (പാഠം കാണുക [04 - പ്രോംപ്റ്റ് എഞ്ചിനീയറിംഗ്](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) മുമ്പ് sampling നിയന്ത്രണങ്ങൾ നിർവഹിച്ചിരുന്ന ജോലി ചെയ്യുന്നു.
  - **തർക്കനിർണ്ണയ നിയന്ത്രണങ്ങൾ** - തർക്കശ്രമം പോലുള്ള പാരാമീറ്ററുകൾ/വിശദത എന്നിവ തർക്കത്തിന്റെ ആഴം, പ്രതികരണസമയം, ചെലവ് എന്നിവ തമ്മിൽ സമതുലിതമാക്കുന്നു.

  ചുരുക്കത്തിൽ: `temperature`/`top_p` പല മോഡലുകളിലും ഇപ്പോഴും സാധുവാണ് ((Llama, Mistral, Phi, GPT-4.x കുടുംബം എന്നിവയിൽ — എന്നാൽ GPT-4.x ഒഴിവാക്കപ്പെടുകയാണ്)), പക്ഷേ GPT-5 പോലുള്ള തർക്കനിർണ്ണയ മോഡലുകളിൽ പ്രോംപ്റ്റ് എഞ്ചിനീയറിംഗും തർക്കനിർണ്ണയ നിയന്ത്രണങ്ങളുമാണ് മുന്നോട്ടുള്ള വഴി.

## അസൈൻമെന്റ്

ഈ അസൈൻമെന്റിനായി, എന്ത് നിർമ്മിക്കണമെന്ന് നിങ്ങൾക്ക് തിരഞ്ഞെടുക്കാം.

ചില നിർദ്ദേശങ്ങൾ ഇതാ:

- റെസിപ്പി ജനറേറ്റർ ആപ്പ് കൂടുതൽ മെച്ചപ്പെടുത്താൻ മാറ്റങ്ങൾ വരുത്തുക. താപനിലയുടെ മൂല്യങ്ങളും പ്രോംപ്റ്റുകളും പരീക്ഷിച്ചുനോക്കി എന്തൊക്കെ ചെയ്യാനാകുമെന്ന് കാണുക.
- ഒരു “പഠനസഹായി” നിർമ്മിക്കുക. Python പോലുള്ള ഒരു വിഷയത്തെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഈ ആപ്പിന് ഉത്തരം നൽകാനാകണം. ഉദാഹരണത്തിന്, “Python-ലെ ഒരു പ്രത്യേക വിഷയം എന്താണ്?” എന്നോ, ഒരു പ്രത്യേക വിഷയത്തിനുള്ള കോഡ് കാണിച്ചുതരാൻ ആവശ്യപ്പെടുന്ന പ്രോംപ്റ്റോ ഉപയോഗിക്കാം.
- ചരിത്ര ബോട്ട് — ചരിത്രത്തെ സജീവമാക്കുക. ഒരു പ്രത്യേക ചരിത്രവ്യക്തിയായി അഭിനയിക്കാൻ ബോട്ടിനോട് നിർദ്ദേശിക്കുക; അയാളുടെ ജീവിതത്തെയും കാലഘട്ടത്തെയും കുറിച്ച് ചോദ്യങ്ങൾ ചോദിക്കുക.

## പരിഹാരം

### പഠനസഹായി

തുടക്കത്തിനുള്ള ഒരു പ്രോംപ്റ്റ് താഴെ കൊടുത്തിരിക്കുന്നു. അത് ഉപയോഗിച്ച് നിങ്ങൾക്ക് ഇഷ്ടമുള്ള രീതിയിൽ മാറ്റങ്ങൾ വരുത്തിനോക്കൂ.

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

## അറിവ് പരിശോധിക്കാം

താപനില എന്ന ആശയം എന്താണ് ചെയ്യുന്നത്?

1. ഔട്ട്പുട്ട് എത്രത്തോളം യാദൃച്ഛികമാണെന്ന് ഇത് നിയന്ത്രിക്കുന്നു.
1. പ്രതികരണം എത്ര വലുതാണെന്ന് ഇത് നിയന്ത്രിക്കുന്നു.
1. എത്ര ടോക്കണുകൾ ഉപയോഗിക്കപ്പെടുന്നുവെന്ന് ഇത് നിയന്ത്രിക്കുന്നു.

## 🚀 വെല്ലുവിളി

അസൈൻമെന്റ് ചെയ്യുമ്പോൾ, താപനില മാറ്റിനോക്കുക: 0, 0.5, 1 എന്നീ മൂല്യങ്ങൾ സജ്ജമാക്കുക. 0-ൽ വൈവിധ്യം ഏറ്റവും കുറവും 1-ൽ ഏറ്റവും കൂടുതലുമാണെന്ന് ഓർക്കുക. നിങ്ങളുടെ ആപ്പിന് ഏത് മൂല്യമാണ് ഏറ്റവും അനുയോജ്യം?

## മികച്ച പ്രവർത്തനം! പഠനം തുടരുക

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങളുടെ [ജനറേറ്റീവ് AI പഠന ശേഖരം](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) കണ്ടുനോക്കി ജനറേറ്റീവ് AI-യെക്കുറിച്ചുള്ള അറിവ് കൂടുതൽ മെച്ചപ്പെടുത്തൂ!

പാഠം 7-ലേക്ക് പോകൂ. അവിടെ നമ്മൾ [ചാറ്റ് ആപ്പുകൾ നിർമ്മിക്കുന്നത്](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->