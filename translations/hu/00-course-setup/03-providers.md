# LLM-szolgáltató kiválasztása és konfigurálása 🔑

Feladatok **is** úgy is beállíthatók, hogy egy vagy több nagy nyelvi modell (LLM) telepítésével működjenek valamely támogatott szolgáltatónál, például az OpenAI-nál, az Azure-nál vagy a Hugging Face-nél. Ezek egy _hosztolt végpontot_ (API-t) biztosítanak, amelyet a megfelelő hitelesítő adatokkal programozottan érhetünk el (API-kulccsal vagy tokennel). Ebben a kurzusban ezeket a szolgáltatókat ismertetjük:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) különféle modellekkel, köztük a GPT alapsorozattal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) az OpenAI-modelljeihez, vállalati felhasználásra összpontosítva
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) az OpenAI, a Meta, a Mistral, a Cohere, a Microsoft és mások modelljeihez; a végpont által támogatott módon Microsoft Entra ID-val vagy erőforrás-API-kulccsal hitelesítve
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) nyílt forráskódú modellekhez és következtetési kiszolgálókhoz
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) vagy [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ha inkább teljesen offline, a saját eszközödön futtatnád a modelleket, felhő-előfizetés nélkül

**Ezekhez a feladatokhoz a saját fiókjaidat kell használnod**. A feladatok elvégzése nem kötelező, így az érdeklődésednek megfelelően egy, akár az összes szolgáltatót beállíthatod, vagy egyiket sem. Néhány útmutató a regisztrációhoz:

| Regisztráció | Költség | API-kulcs | Játszótér | Megjegyzések |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Árak](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektenként](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kódolás nélkül, webes felületen](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Több modell érhető el |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Árak](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK – gyorsútmutató](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio – gyorsútmutató](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [A hozzáférést előre kell igényelni](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Árak](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektbeállítás](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry-játszótér](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-előfizetés szükséges; ellenőrizd a modell/eszközhasználati díjait, a próbaidőszakra való jogosultságot és a kvótákat |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Árak](https://huggingface.co/pricing) | [Hozzáférési tokenek](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [A Hugging Chaten korlátozott számú modell érhető el](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Ingyenes (az eszközödön fut) | Nem szükséges | [Helyi CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Teljesen offline, OpenAI-kompatibilis végpont |
| | | | | |

Az alábbi útmutatót követve _konfiguráld_ ezt a tárházat a különböző szolgáltatókkal való használathoz. Az adott szolgáltatót igénylő feladatok fájlnevében az alábbi címkék egyike szerepel:

- `aoai` - Azure OpenAI-végpontot és -kulcsot igényel
- `oai` - OpenAI-végpontot és -kulcsot igényel
- `hf` - Hugging Face-tokent igényel
- `githubmodels` - régi fájlnélelőtag; ezek az áthelyezett példák Microsoft Foundry Models-végpontot és -kulcsot igényelnek

Beállíthatsz egy vagy akár az összes szolgáltatót, vagy egyiket sem. A kapcsolódó feladatok egyszerűen hibát jeleznek, ha hiányoznak a hitelesítő adatok.

## Hozz létre egy `.env` fájlt

Feltételezzük, hogy már elolvastad a fenti útmutatót, regisztráltál a megfelelő szolgáltatónál, és megszerezted a szükséges hitelesítő adatokat (API_KEY vagy tokent). Az Azure OpenAI esetében azt is feltételezzük, hogy rendelkezel egy érvényes Azure OpenAI Service-telepítéssel (végponttal) és legalább egy csevegésbefejezéshez telepített GPT-modellel.

A következő lépés a **helyi környezeti változók** alábbiak szerinti beállítása:

1. Keresd meg a gyökérmappában azt a `.env.copy` fájlt, amelynek tartalma ehhez hasonló:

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

2. Másold át ezt a fájlt ide: `.env` az alábbi paranccsal. Ez a fájl ki van zárva a _gitignore-ban,_, így biztonságban maradnak a titkaid.

   ```bash
   cp .env.copy .env
   ```

3. Töltsd ki az értékeket (a jobb oldalon lévő helyőrzők lecserélésével `=`) a következő szakaszban leírtak szerint.

4. (Lehetőség) Ha GitHub Codespaces-t használsz, a környezeti változókat a tárházhoz kapcsolódó _Codespaces-titkokként_ is elmentheted. Ebben az esetben nem kell helyi .env fájlt beállítanod. **Fontos azonban, hogy ez a lehetőség csak GitHub Codespaces használatakor működik..** Ha ehelyett Docker Desktopot használsz, továbbra is be kell állítanod a .env fájlt.

## Töltsd ki a `.env` fájlt

Nézzük meg röviden a változóneveket, hogy megértsük, mit jelentenek:

| Változó  | Leírás  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ez a profilodban beállított felhasználói hozzáférési token |
| OPENAI_API_KEY | Ez a szolgáltatás használatához szükséges hitelesítési kulcs nem Azure OpenAI-végpontok esetén |
| AZURE_OPENAI_API_KEY | Ez a szolgáltatás használatához szükséges hitelesítési kulcs |
| AZURE_OPENAI_ENDPOINT | Ez egy Azure OpenAI-erőforrás telepített végpontja |
| AZURE_OPENAI_DEPLOYMENT | Ez a _szöveggeneráló_ modell telepítési végpontja |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ez a _szövegbeágyazási_ modell telepítési végpontja |
| AZURE_INFERENCE_ENDPOINT | Ez a Microsoft Foundry-erőforrásod alapvégpontja (például `https://<resource-name>.services.ai.azure.com`), amelyet a Microsoft Foundry Models használ. A minták hozzáfűzik `/openai/v1/` ehhez |
| AZURE_INFERENCE_CREDENTIAL | Ez a Microsoft Foundry-projekted API-kulcsa |
| | |

Megjegyzés: Az utolsó két Azure OpenAI-változó a csevegésbefejezéshez használt alapértelmezett modellt (szöveggeneráláshoz) és vektorkereséshez (szövegbeágyazásokhoz) jelöli. A beállításukra vonatkozó útmutatót a kapcsolódó feladatok tartalmazzák.

## Azure OpenAI konfigurálása: a portálról

> **Megjegyzés:** Az Azure OpenAI Service mostantól a [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)része. Az erőforrások és a telepítések továbbra is megjelennek az Azure Portalon, de a modellek mindennapos kezelése (– a telepítések, a játszótér és a monitorozás –) mostantól a Foundry-portálon történik, nem a régi, önálló „Azure OpenAI Studio” felületen.

Az Azure OpenAI-végpont és -kulcs értékeit az [Azure Portalon](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) találod, ezért kezdjük ott.

1. Nyisd meg az [Azure Portalt](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kattints az oldalsáv **Keys and Endpoint** lehetőségére (a bal oldali menüben.).
1. Kattints a **Show Keys** lehetőségre – a következőket kell látnod: KEY 1, KEY 2 és Endpoint.
1. A KEY 1 értékét használd ehhez: AZURE_OPENAI_API_KEY
1. Az Endpoint értékét használd ehhez: AZURE_OPENAI_ENDPOINT

Ezután szükségünk van az általunk telepített konkrét modellek végpontjaira.

1. Kattints az oldalsáv **Model deployments** lehetőségére (a bal oldali menüben) az Azure OpenAI-erőforrásnál.
1. A céloldalon kattints a **Go to Microsoft Foundry portal** (vagy a **Manage Deployments**, lehetőségre, az erőforrás típusától függően.)

Ezzel megnyílik a Microsoft Foundry-portál, ahol megtaláljuk a lent ismertetett további értékeket.

## Azure OpenAI konfigurálása: a Microsoft Foundry-portálról

1. Lépj a [Microsoft Foundry-portálra](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **az erőforrásodból** a fent leírtak szerint.
1. Kattints a **Deployments** fülre (a bal oldali oldalsávon) az aktuálisan telepített modellek megtekintéséhez.
1. Ha a kívánt modell még nincs telepítve, használd a **Deploy model** lehetőséget a [modellkatalógusból](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Egy _szöveggeneráló_ modellre lesz szükséged – ezt ajánljuk: **gpt-5-mini**
1. Egy _szövegbeágyazó_ modellre lesz szükséged – ezt ajánljuk: **text-embedding-3-small**

Most frissítsd a környezeti változókat, hogy azok a használt _telepítés nevét_ tartalmazzák. Ez általában megegyezik a modell nevével, hacsak kifejezetten meg nem változtattad. Például így nézhet ki:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ne felejtsd el menteni a .env fájlt, ha végeztél**. Most bezárhatod a fájlt, és visszatérhetsz a jegyzetfüzet futtatására vonatkozó útmutatóhoz.

## OpenAI konfigurálása: a profilból

Az OpenAI API-kulcsodat az [OpenAI-fiókodban](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)találod. Ha még nincs fiókod, regisztrálhatsz, és létrehozhatsz egy API-kulcsot. Miután megvan a kulcs, felhasználhatod a `OPENAI_API_KEY` változó `.env` fájlban való kitöltéséhez.

## Hugging Face konfigurálása: a profilból

A Hugging Face-tokened a profilodban, az [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)részben található. Ne tedd közzé és ne oszd meg másokkal. Ehelyett hozz létre egy új tokent ehhez a projekthez, és másold be a `.env` fájlba, a `HUGGING_FACE_API_KEY` változóhoz. _Megjegyzés:_ Technikailag ez nem API-kulcs, de hitelesítésre szolgál, ezért az egységesség érdekében megtartjuk ezt az elnevezési konvenciót.

## Microsoft Foundry Models konfigurálása: a portálról

> **Megjegyzés:** A Microsoft Foundry Models több szolgáltató modelljeit tartalmazó katalógust kínál. A használat nem feltétlenül ingyenes: ellenőrizd az előfizetés számlázását, a modellárakat és a kvótákat. A kurzus meglévő példái a szabványos OpenAI SDK-t használják egy erőforrás `/openai/v1/` végpontján keresztül.

1. Nyisd meg a [Microsoft Foundryt,](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) és hozz létre (vagy nyiss meg) egy Foundry-projektet.
1. Böngészd át a [modellkatalógust,](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) és telepíts egy modellt, például `gpt-5-mini`.
1. A projekt **Overview** oldalán másold ki a **végpontot** és az **API-kulcsot.**.
1. A kulcs értékét használd ehhez: `AZURE_INFERENCE_CREDENTIAL` az erőforrás alap-URL-jét pedig ehhez: `AZURE_INFERENCE_ENDPOINT` a `.env` fájlban – csak `https://<resource-name>.services.ai.azure.com`ezt, minden `/models` vagy `/api/projects/...` utótag nélkül. A minták hozzáfűzik `/openai/v1/` ehhez, és az `openai` SDK-t használják, így ugyanaz a végpont az OpenAI-modelljeivel (például `gpt-5-mini`) és a katalógus egyéb modelljeivel is működik (például `Llama-3.3-70B-Instruct`).

### 17. lecke: kulcs nélküli ügynök beállítása

[17. lecke](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) a **projekt
végpontját**, használja, nem a fenti erőforrás-alap-URL-t. Python 3.12-es vagy újabb verziót (vagy .NET 8-at
SDK-t)igényel, valamint egy modelltelepítést és egy Entra-identitást a **Foundry User** szerepkörrel
(korábbi nevén **Azure AI User**) a
megfelelő hatókörben. Az erőforrás/telepítésének létrehozásához további engedélyek szükségesek.
Kövesd a [Foundry-erőforrás gyorsútmutatóját.](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Futtasd a `az login`parancsot, válaszd ki az előfizetésedet, majd másold ki a 17. leckéhez tartozó
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) értéket `.env` a lecke könyvtárában található fájlba:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

A lecke rögzített követelményeit telepítsd, ne pedig az Agent Frameworköt add hozzá a
kurzus egészére érvényes környezethez. A példák Pythonban a `AzureCliCredential` csomagot, .NET-ben pedig a
`DefaultAzureCredential` csomagot használják. Telepített alkalmazások esetén konfigurálj kifejezetten felügyelt
identitást. Nincs szükség modell-API-kulcsra vagy GitHub-hitelesítő adatokra.

## Offline / helyi szolgáltatók

Ha egyáltalán nem szeretnél felhő-előfizetést használni, kompatibilis nyílt modelleket futtathatsz közvetlenül a saját eszközödön:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – a Microsoft eszközön futó futtatókörnyezete. Automatikusan kiválasztja a legjobb végrehajtási szolgáltatót (NPU-t, GPU-t vagy CPU-t,) és OpenAI-kompatibilis végpontot biztosít, így a kurzus példakódjainak nagy részét minimális módosítással újra felhasználhatod. Az első lépésekhez tekintsd meg a [Foundry Local dokumentációját,](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) vagy telepítsd a következő paranccsal: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – népszerű alternatíva olyan nyílt modellek helyi futtatására, mint a Llama, a Phi, a Mistral és a Gemma.

Tekintsd meg a [19. lecke: fejlesztés SLM-ekkel](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) részt, ahol mindkét lehetőség gyakorlati példáit találod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->