# ഇമേജ് ജനറേഷൻ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ

[![ഇമേജ് ജനറേഷൻ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കൽ](../../../translated_images/ml/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMs വാക്കുകൾ പിറപ്പിക്കാൻ മാത്രമല്ല. ടെക്സ്റ്റ് വിവരണങ്ങളിൽ നിന്ന് ചിത്രങ്ങളും സൃഷ്ടിക്കാം. മെഡടെക്ക്, വാസ്തുവിദ്യ, ടൂറിസം, ഗെയിം ഡെവലപ്‌മെന്റ്, മാർക്കറ്റിംഗ്, മറ്റ് മേഖലകളിൽ ഇമേജുകൾ ഒരു ആശയമാകുന്നു. ഈ പാഠത്തിൽ നാം ഇന്ന് ഉള്ള **GPT Image** മോഡലുകളെ കുറിച്ച് പഠിച്ച് ഒരു ഇമേജ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കും.

## പരിചയം

ഇമേജ് ജനറേഷൻ കൊണ്ട് സ്വാഭാവിക ഭാഷ പ്രോംപ്റ്റിൽ നിന്നും ഒരു ചിത്രം സൃഷ്ടിക്കാം. ഈ പാഠത്തിൽ നാം OpenAI ലെ **`gpt-image`** സെറീസ് മോഡലുകളുമായി പ്രവർത്തിക്കുന്നു - ഇത് **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ഉം OpenAI പ്ലാറ്റ്‌ഫോമിലുമുള്ള ഇപ്പോഴത്തെ ഇമേജ് മോഡലുകളാണ്. ഇവ പഴയ DALL·E മോഡലുകൾക്ക് (DALL·E 2/3 ലെഗസി മോഡലുകൾ) പകരം വരുന്നു.

പാഠത്തിന്റെ മുഴുവൻ സമയത്തും, പഠന ഉപകരണങ്ങൾ നിർമ്മിക്കുന്ന ഒരു കൃത്രിമ സ്റ്റാർട്ടപ്പായ **Edu4All** ഉപയോഗിക്കുന്നു. ടീമിനു അസൈൻമെന്റുകളും പഠന സാമഗ്രികൾക്കും ഇലസ്റ്റ്രേഷനുകൾ സൃഷ്ടിക്കേണ്ടതാണ്.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠം അവസാനിക്കുന്നപ്പോൾ നിങ്ങൾക്ക് കഴിയുന്നത്:

- ഇമേജ് ജനറേഷൻ എന്താണെന്ന്, എവിടെ ഉപയോഗപ്രദമാണെന്ന് വിശദീകരിക്കുക.
- `gpt-image` മോഡൽ കുടുംബത്തെ മനസിലാക്കി, ലെഗസി DALL·E മോഡലുകളുമായി വ്യത്യാസങ്ങൾ അറിയുക.
- Python (ടൈപ്പ്‌സ്‌ക്രിപ്റ്റ് / .NET കൂടെ) ഇമേജ് ജനറേഷൻ ആപ്പ് നിർമ്മിക്കുക.
- ചിത്രങ്ങൾ എഡിറ്റ് ചെയ്ത് സുരക്ഷാ ഗാർഡ്‌റെയിലുകൾ മെടാപ്രോംപ്റ്റുകൾ ഉപയോഗിച്ച് പ്രയോഗിക്കുക.

## ഇമേജ് ജനറേഷൻ എന്താണ്?

ടെക്സ്റ്റ് പ്രോംപ്റ്റിൽ നിന്നു തന്നെയൊരു ചിത്രം സൃഷ്ടിക്കുന്ന മോഡലുകളാണ് ഇമേജ് ജനറേഷൻ മോഡലുകൾ. ഞായർപരിധി പ്രകാരം `gpt-image` പോലുള്ള ആധുനിക മോഡലുകൾ ട്രാൻസ്ഫോർമർ + ഡിഫ്യൂഷൻ സാങ്കേതികവിദ്യ ഉപയോഗിക്കുന്നു: പരിശീലനരീതിയിൽ മോഡൽ ടെക്സ്റ്റിന്റെയും ചിത്രത്തിന്റെയും ബന്ധം പഠിക്കുന്നു, തുടർന്ന് പ്രോംപ്റ്റ് നൽകിയാല്, രാമ്ദം ശബ്ദം ഒരു ചിത്രം ആക്കുന്നതിന് പഠിച്ച് പൂരിപ്പിക്കുന്നു.

രണ്ട് പ്രശസ്തമായ ഇമേജ് മോഡൽ കൂട്ടുകാർ:

- **`gpt-image` (OpenAI)** - ഇന്നത്തെ തലമുറ, ഈ പാഠത്തിൽ ഉപയോഗിക്കുന്നു. ടെക്സ്റ്റ്-ടു-ഇമേജ് ജനറേഷൻ, ചിത്ര എഡിറ്റിംഗ് (മാസ്ക് ഉപയോഗിച്ച് ഇൻപെയിന്റിംഗ്) എന്നിവ പിന്തുണയ്ക്കുന്നു.
- **Midjourney** - തനതായ സേവനവും Discord അടിസ്ഥാനമാക്കിയുള്ള പ്രവൃത്തി രീതിയും ഉള്ള പ്രശസ്തമായ വിദ്യ അപൂർവ മോഡൽ.

> പഴയ OpenAI ഇമേജ് മോഡലുകൾ - **DALL·E 2** ഉം **DALL·E 3** ഉം ലെഗസി ആണ്. DALL·E 3 പുതിയ വിന്യാസങ്ങൾക്ക് കിട്ടാറില്ല, `create_variation` പോലുള്ള പ്രത്യേകതകൾ DALL·E 2ൽ മാത്രം ഉണ്ടായിരുന്നു. പുതിയ ആപ്ലിക്കേഷനുകൾക്കായി `gpt-image` മോഡലുകൾ ഉപയോഗിക്കുക.

### ഏത് `gpt-image` മോഡൽ ഉപയോഗിക്കണം?

**ലൈഫ്‌സൈക്കിൾ അവലോകനം, 11 ഡിസംബർ 2026:** Python, TypeScript സാമ്പിളുകൾ ഇപ്പോൾ ഉപയോഗിക്കുന്നു **`gpt-image-2.5-flare`**, താഴെ വിവരിച്ചിരിക്കുന്ന ജനറേഷൻ, എഡിറ്റിംഗ് അഭ്യർത്ഥനാ ഫോർമാറ്റുകളോടെ. Flare വേഗത്തിലുള്ള, ദൈനംദിന ഉപയോഗത്തിനുള്ള ഇമേജ് ഓപ്ഷനാണ്; കൂടുതൽ ചെലവേറിയ പരമാവധി ക്രമീകരണത്തിനു പകരം ഞങ്ങൾ മീഡിയം ഗുണനിലവാരമാണ് ഉപയോഗിക്കുന്നത്. ഈ മൈഗ്രേഷൻ നേരിട്ടുള്ള OpenAI `gpt-image-2` ഷട്ട്ഡൗൺ നീക്കം ചെയ്യുന്നു, എന്നാൽ ഇത് **11 ജൂൺ 2027 വരെ ഡിപ്രിക്കേഷൻ ഉണ്ടാകില്ലെന്ന് ഉറപ്പുനൽകുന്നില്ല**. Azure-നും നേരിട്ടുള്ള OpenAI-ക്കും വ്യത്യസ്ത ഷെഡ്യൂളുകളുണ്ട്.

| മോഡൽ | കുറിപ്പുകൾ |
| --- | --- |
| **`gpt-image-2.5-flare`** | പുതിയ സാമ്പിൾ തിരഞ്ഞെടുപ്പ്. Azure-ന്റെ പൊതുവായ ഷെഡ്യൂളിൽ പതിപ്പ് `2026-09-09`, GA, വിരമിക്കൽ തീയതി 2027 സെപ്റ്റംബർ 9 എന്ന് പറയുന്നു; അതിന്റെ Images API റഫറൻസിൽ സ്നാപ്ഷോട്ട് `2026-09-08`. പരിശോധിച്ച ഷെഡ്യൂളിലെ തീയതികളെ പരസ്പരം മാറ്റിസ്ഥാപിക്കാവുന്നവയായി കാണാതെ, കൃത്യമായ വിന്യാസ പതിപ്പും SKU-വും പരിശോധിക്കുക. Direct OpenAI-യിൽ സ്നാപ്ഷോട്ട് `gpt-image-2.5-flare-2026-09-08`ആണ്; പരിശോധിച്ച ഷെഡ്യൂളിൽ അടച്ചുപൂട്ടൽ പ്രഖ്യാപിച്ചിട്ടില്ല. അതൊരു ആറുമാസത്തെ ഉറപ്പല്ല. |
| `gpt-image-2` | മുൻ സാമ്പിൾ തിരഞ്ഞെടുപ്പ്. Azure പതിപ്പ് `2026-04-21` 2027 ഒക്ടോബർ 21-ന് വിരമിക്കുന്നു. Direct OpenAI ഇത് ഒഴിവാക്കിയിരിക്കുന്നു; 2027 ഫെബ്രുവരി 10-ന് അടച്ചുപൂട്ടും. |
| `gpt-image-2.5-sunburst` | ഷെഡ്യൂളിലുള്ള മറ്റൊരു Azure GA ഓപ്ഷൻ. ഈ അഭ്യാസത്തിന് ആവശ്യമില്ല; മാറുന്നതിന് മുമ്പ് അതിന്റെ ചെലവും ഗുണനിലവാരവും വിലയിരുത്തുക. |
| `gpt-image-1.5` | Azure-യിലെ വിരമിക്കൽ തീയതിയായ 2027 ജൂൺ 16 കട്ട്‌ഓഫിന് ശേഷം അഞ്ച് ദിവസം മാത്രമേ നൽകുന്നുള്ളൂ; ഒഴിവാക്കപ്പെടില്ലെന്ന ഉറപ്പല്ല. Direct OpenAI ഇത് 2026 ഡിസംബർ 1-ന് അടച്ചുപൂട്ടി. |
| `gpt-image-1-mini` | Azure ഇത് 2027 ഏപ്രിൽ 7-ന് വിരമിക്കുന്നു; Direct OpenAI ഇത് 2026 ഡിസംബർ 1-ന് അടച്ചുപൂട്ടി. ഈ കാലയളവിന് പകരമായി ഉപയോഗിക്കരുത്. |
| `gpt-image-1` | Azure പ്രിവ്യൂ ഓഫർ 2026 ഒക്ടോബർ 28-ന് വിരമിച്ചു. ഇത് വിന്യസിക്കരുത്. |

Azure, v1-ൽ Flare-നെ രേഖപ്പെടുത്തുന്നു [ജനറേഷൻ എൻഡ്‌പോയിന്റ്](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) കൂടാതെ [എഡിറ്റിംഗ് എൻഡ്‌പോയിന്റ്](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). രണ്ടും സ്വീകരിക്കുന്നു `1024x1024`, `quality="medium"` കൂടാതെ `output_format="png"` കൂടാതെ base64 ഇമേജ് ഡാറ്റ തിരികെ നൽകുന്നു. പഴയ `response_format` പാരാമീറ്റർ അയക്കരുത്. [OpenAI മോഡൽ കാർഡ്](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) നേരിട്ടുള്ള OpenAI snapshot-ന് ജനറേഷൻ, എഡിറ്റിംഗ്, ഇൻപെയിന്റിംഗ് എന്നിവ ലഭ്യമാണെന്ന് സ്ഥിരീകരിക്കുന്നു.

പ്രൊവിഷനിംഗിന് മുമ്പ് പൂർത്തിയാക്കേണ്ടത് [പ്രൊവൈഡർ ലൈഫ്‌സൈക്കിൾ അവലോകനം](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), അതിൽ പുതിയ ഉപഭോക്താക്കൾക്കുള്ള ഒഴിവാക്കൽ തീയതികൾ, മേഖലാതല ലഭ്യത, ചെലവ് എന്നിവ ഉൾപ്പെടുന്നു. API ഫോർമാറ്റുകൾ ഡോക്യുമെന്റേഷനും ഓഫ്‌ലൈൻ പരിശോധനകളും ഉപയോഗിച്ചാണ് പരിശോധിച്ചത്; തത്സമയ ഇമേജ് വിന്യാസം ഉപയോഗിച്ചല്ല.

**ഈ അവലോകന കാലയളവിൽ ലൈവ് ലാബ് ഇപ്പോഴും തടസ്സപ്പെട്ട നിലയിലാണ്.** Flare എൻട്രിയൊന്നും
പരിശോധിച്ച ടെസ്റ്റ് റിസോഴ്‌സിന്റെ പ്രാദേശിക കാറ്റലോഗിൽ കണ്ടെത്തിയില്ല, കൂടാതെ ഒരു ഇമേജ് മോഡലും
വിന്യസിച്ചിട്ടില്ല. OpenAI-യുടെ ഇമേജ് നയം കുറഞ്ഞത് മൂന്ന് മാസത്തെ വിരമിക്കൽ
മുൻകൂർ അറിയിപ്പാണ് നൽകുന്നത്, ആറുമാസമല്ല. താഴെയുള്ള നിർദ്ദേശങ്ങൾ പ്രത്യേകം അംഗീകാരം ലഭിച്ച വിന്യാസത്തിനായുള്ള ജനറേഷൻ,
എഡിറ്റിംഗ് പരിശീലനം നിലനിർത്തുന്നു; മോക്ക് PNG ബൈറ്റുകളോ
Foundry Local ടെക്സ്റ്റ് ജനറേഷനോ ഈ ഇമേജ് ലാബ് പരിശോധിച്ച് ഉറപ്പിക്കുന്നില്ല.

> **പ്രീതിഷ്ടമുള്:** `gpt-image` മോഡലുകൾ സൃഷ്ടിച്ച ചിത്രം **base64** (`b64_json`) ആയി നൽകുന്നു, URL ആയി അല്ല. നിങ്ങളുടെ കോഡ് base64 സ്ട്രിംഗിനെ ബൈറ്റുകളിൽ ഡികോഡ് ചെയ്ത് സേവ് ചെയ്യും - ഡൗൺലോഡ് ചെയ്യാനുള്ള ചിത്രം URL ഇല്ല.

## സെറ്റപ്പ്

നിങ്ങൾ **Azure OpenAI Microsoft Foundry** (അഥവാ `aoai-*` സാമ്പിളുകൾ) അല്ലെങ്കിൽ **OpenAI പ്ലാറ്റ്‌ഫോം** (അഥവാ `oai-*` സാമ്പിളുകൾ) ഉപയോഗിച്ച് കോഡ് പ്രവർത്തിപ്പിക്കാം.

### 1. മോഡൽ സൃഷ്ടിക്കുക ഒരിക്കൽ വിന്യാസം ചെയ്യുക

Azure-നായി, ഒരു `gpt-image-2.5-flare` മുകളിൽ പറഞ്ഞ കൃത്യമായ പതിപ്പ്, പ്രദേശം, ജീവിതചക്രം എന്നിവ പരിശോധിച്ച ശേഷം വിന്യാസം തിരഞ്ഞെടുക്കുക. ഇത് ഉപയോഗിക്കുക [ഒരു റിസോഴ്‌സ് സൃഷ്ടിക്കുന്നതിനുള്ള ഗൈഡ്](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) നിങ്ങൾക്ക് ഇതിനകം അനുയോജ്യമായ ഒരു റിസോഴ്‌സ് ഇല്ലെങ്കിൽ. നേരിട്ടുള്ള OpenAI-ക്കായി, ഇതിലേക്കുള്ള ആക്‌സസ് ഉറപ്പാക്കുക `gpt-image-2.5-flare-2026-09-08`. ചിത്ര അഭ്യർത്ഥനകൾക്ക് നിരക്കുകൾ ബാധകമാണ്; നേരിട്ടുള്ള OpenAI സ്ക്രിപ്റ്റ് ഒരു ജനറേഷൻ അഭ്യർത്ഥനയും ഒരു എഡിറ്റിംഗ് അഭ്യർത്ഥനയും നടത്തുന്നു.

### 2. നിങ്ങളുടെ `.env` ഫയൽ ക്രമീകരിക്കുക

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

ഈ മൂല്യങ്ങൾ കണ്ടെത്തുക **ഡിപ്ലോയ്‌മെന്റുകൾ** നിങ്ങളുടെ റിസോഴ്‌സിന്റെ പേജിൽ [Foundry പോർട്ടലിൽ](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). ഇമേജ് ഡിപ്ലോയ്‌മെന്റ് ഇതിൽ നിന്ന് വേർതിരിച്ച് സൂക്ഷിക്കുക `AZURE_OPENAI_DEPLOYMENT`, മറ്റ് പാഠങ്ങൾ ടെക്സ്റ്റിനായി ഉപയോഗിക്കുന്നത്. നിലവിലുള്ള ഇമേജ്-മാത്രം സജ്ജീകരണങ്ങൾക്കായി സ്റ്റാൻഡലോൺ Azure സ്ക്രിപ്റ്റുകളും TypeScript ആപ്പും പഴയ വേരിയബിൾ ഒരു പകരം മൂല്യമായി ഇപ്പോഴും സ്വീകരിക്കുന്നു.

നേരിട്ടുള്ള OpenAI ഉപയോഗത്തിനായി, സജ്ജമാക്കുക `OPENAI_API_KEY`. സ്ക്രിപ്റ്റ് തീയതി ചേർത്ത Flare snapshot ആണ് ഡിഫോൾട്ടായി ഉപയോഗിക്കുന്നത്; സജ്ജമാക്കുക `OPENAI_IMAGE_MODEL` മറ്റൊരു പൊരുത്തപ്പെടുന്ന, ജീവിതചക്ര അവലോകനം പൂർത്തിയാക്കിയ ഇമേജ് മോഡൽ മനഃപൂർവം തിരഞ്ഞെടുക്കുമ്പോൾ മാത്രം.

### 3. ലൈബ്രറികൾ ഇൻസ്റ്റാൾ ചെയ്യുക

`requirements.txt` ഫയൽ സൃഷ്ടിക്കുക:

```text
python-dotenv
openai
pillow
```

തുടർന്ന് വേർചിതയുള്ള environment സൃഷ്ടിച്ച് ആക്ടിവേറ്റ് ചെയ്ത് ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
python3 -m venv venv
source venv/bin/activate        # വിൻഡോസ്: venv\Scripts\activate
pip install -r requirements.txt
```

## ആപ്പ് നിർമ്മാണം

താഴെയുള്ള കോഡ് ഉപയോഗിച്ച് `app.py` സൃഷ്ടിക്കുക. ഇത് ഒരു ചിത്രം സൃഷ്ടിച്ച് PNG ആയി സേവ് ചെയ്യും.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

`python app.py` എന്ന് ഓടിക്കുക. `images/` ഫോളഡറിൽ PNG ആയി സേവ് ചെയ്യും.

> ഓരോ `images.generate` വിളിയും ഒരേ പ്രോംപ്റ്റിനായി വ്യത്യസ്ത ചിത്രം നൽകും - ഇമേജ് മോഡലുകൾക്ക് `temperature` പാരാമീറ്റർ ഇല്ല (അത് ടെക്സ്റ്റ് ജനറേഷനിലേക്ക്). വൈവിധ്യം വേണ്ടെങ്കിൽ API വീണ്ടും വിളിക്കാം; കുറയ്ക്കാൻ പ്രോംപ്റ്റ് കൂടുതൽ വ്യക്തമാക്കുക.

## ഇമേജുകൾ എഡിറ്റ് ചെയ്യൽ

`gpt-image` മോഡലുകൾക്ക് **എഡിറ്റ് ചെയ്യാം** നിലവിലുള്ള ഒരു ചിത്രം: ചിത്രം നൽകുക, ഐച്ഛികമായ ഒരു **മാസ്ക്** (മാറ്റേണ്ട പ്രദേശം അടയാളപ്പെടുത്തുന്നത്), കൂടാതെ മാറ്റം വിവരിക്കുന്ന ഒരു പ്രോംപ്റ്റും. ജനറേഷൻ പോലെ, എഡിറ്റുകളും base64 ആയി തിരികെ നൽകുന്നു. ഒരു മാസ്ക് 4 MB-ൽ താഴെയുള്ള PNG ആയിരിക്കണം, ഇൻപുട്ട് ചിത്രത്തിന്റെ അതേ അളവുകൾ ഉണ്ടായിരിക്കണം, മാറ്റേണ്ട പ്രദേശത്തിനായി സുതാര്യമായ പിക്സലുകൾ ഉപയോഗിക്കണം.

ലൗഞ്ച് ചിത്രവും അതിനൊത്ത മാസ്കും ഉപയോഗിക്കാൻ ഈ ഉദാഹരണം പാഠ ഡയറക്ടറിയിൽ നിന്ന് പ്രവർത്തിപ്പിക്കുക `images/`. ഇത് ജനറേഷൻ ഉദാഹരണത്തിലെ അതേ ക്ലയന്റും ഡിപ്ലോയ്‌മെന്റും ഉപയോഗിക്കുന്നു. ഉപയോഗിക്കേണ്ടത് `images.edit`, വിരമിപ്പിച്ച DALL-E-യുടെ `images.create_variation` ഓപ്പറേഷനല്ല.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/ml/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ml/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ml/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## മെടാപ്രോംപ്റ്റുകളിലൂടെ പരിധികൾ നിശ്ചയിക്കൽ

ഇമേജുകൾ സൃഷ്ടിക്കാൻ തുടങ്ങിയാൽ, നിങ്ങളുടെ ആപ്പ് സുരക്ഷിതമല്ലാത്ത അല്ലെങ്കിൽ ബ്രാൻഡിന് വിരുദ്ധവുമായ ഉള്ളടക്കം സൃഷ്ടിക്കാതിരിക്കാൻ ഗാർഡ്‌റെയിലുകൾ വേണം. **മെടാപ്രോംപ്റ്റ്** എന്ന് പറയുന്നത് ഉപയോക്താവിന്റെ പ്രോംപ്റ്റിന് മുമ്പിൽ ചേർക്കുന്ന ടെക്സ്റ്റ് ആണ്, ഇത് മോഡലിന്റെ ഔട്ട്പുട്ടിനെ നിയന്ത്രിക്കുന്നു.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` ക്ലയന്റ്.images.generate(...) ന് പാസ്സ് ചെയ്യുക
```

ഓരോ ചിത്രം മെടാപ്രോംപ്റ്റ് നിശ്ചയിച്ച പരിധികളിലേക്ക് പരിമിതപ്പെടുത്തുന്നു. സുരക്ഷായ്ക്ക് Microsoft Foundry യിലെ ഉള്ളടക്ക ഫിൽട്ടറുകളുമായും ഇത് ഒത്തുപോകുന്നു.

## അസൈൻമെന്റ് - വിദ്യാർത്ഥികളെ സഹായിക്കാം

Edu4All വിദ്യാർത്ഥികൾക്ക് അവരുടെ അസൈൻമെന്റുകൾക്ക് ചിത്രങ്ങൾ വേണം. നിങ്ങൾക്ക് ഇഷ്ടമുള്ള **സ്മാരകങ്ങൾ** വിവിധ സൃഷ്ടിപരമായ പശ്ചാത്തലങ്ങളിൽ ചിത്രീകരിക്കുന്ന ഒരു ആപ്പ് നിർമ്മിക്കുക - ഉദാഹരണത്തിന്, പകലൊഴുകിയ ഒരു പ്രശസ്തസ്മാരകം, ഒരു കുട്ടി കാണുന്ന കാഴ്ച.

നിങ്ങൾ സ്വയം ശ്രമിക്കുക, പിന്നീട് റഫറൻസ് പരിഹാരങ്ങൾ പരിശോധിക്കുക:

- **Python (Azure) പരിഹാരം:** നിങ്ങളുടെ പ്രവർത്തനം ഇതുമായി താരതമ്യം ചെയ്യുക [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) ആപ്പ്:** പൂർണ്ണ ജനറേഷൻ ഉദാഹരണം ഇവിടെ പരിശോധിക്കുക [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) ആപ്പ്:** നേരിട്ടുള്ള OpenAI ഉദാഹരണം ഇവിടെ കാണുക [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) ആപ്പ്:** പര്യവേക്ഷണം ചെയ്യുക [ചിത്രം സൃഷ്ടിക്കുന്ന പ്രോജക്റ്റ്](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **..NET (Azure) നോട്ട്ബുക്ക്:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) ഇത് പഴയ SDK പാത ഇപ്പോഴും നിലനിർത്തുന്നു. ഇതിന്റെ Flare അഭ്യർത്ഥനാ കരാറും റൺടൈമും ഇപ്പോഴും സാധൂകരിക്കേണ്ടതുണ്ട്; ഈ മൈഗ്രേഷനായി Python അല്ലെങ്കിൽ TypeScript v1 ഉദാഹരണം ഉപയോഗിക്കുക.

മാർഗനിർദേശത്തോടെയുള്ള പരിശീലനത്തിനായി, നോട്ട്ബുക്കുകൾ പ്രവർത്തിച്ചുനോക്കുക [Python ഫോൾഡറിൽ](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` നായി അല്ലെങ്കിൽ `oai-assignment.ipynb` നായി.

## മികച്ച പ്രവർത്തി! പഠനം جاريനിർക്കൂ

ഈ പാഠം പൂർത്തിയാക്കിയതിനുശേഷം നമുടെ [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) പരിശോധിച്ച് Generative AI അറിവ് ഉയർത്തി തുടരൂ!

പാഠം 10 ൽ പ്രവേശിച്ച് പഠനം തുടർക്കൂ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->