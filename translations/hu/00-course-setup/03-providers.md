# LLM-szolgáltató kiválasztása és konfigurálása 🔑

A feladatok **akár** egy vagy több nagy nyelvi modell (LLM) telepítésének használatára is beállíthatók egy támogatott szolgáltatón, például az OpenAI-on, az Azure-on vagy a Hugging Face-en keresztül. Ezek egy _hosztolt végpontot_ (API) biztosítanak, amelyet a megfelelő hitelesítő adatokkal programozottan érhetünk el (API-kulcs vagy token). Ebben a kurzusban az alábbi szolgáltatókat tárgyaljuk:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) különféle modellekkel, köztük a GPT alapmodellcsaláddal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI-modellekhez, a nagyvállalati felhasználásra összpontosítva
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) az OpenAI, a Meta, a Mistral, a Cohere, a Microsoft és mások modelljeihez, a végpont által támogatott Microsoft Entra ID-s vagy erőforrás-API-kulcsos hitelesítéssel
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) nyílt forráskódú modellekhez és következtetési kiszolgálóhoz
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) vagy [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ha inkább teljesen offline, saját eszközön futtatná a modelleket, felhő-előfizetés nélkül

**Ezekhez a gyakorlatokhoz saját fiókokat kell használnia**. A feladatok opcionálisak, így érdeklődésétől függően egy, az összes vagy akár egyetlen szolgáltatót sem állíthat be. Néhány útmutató a regisztrációhoz:

| Regisztráció | Költség | API-kulcs | Játszótér | Megjegyzések |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Árazás](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektalapú](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kódolás nélkül, weben](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Több modell érhető el |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Árazás](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK gyorsútmutató](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio gyorsútmutató](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [A hozzáférést előre kérelmezni kell](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Árazás](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projektbeállítás](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry játszótér](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-előfizetés szükséges; ellenőrizze a modell/az eszköz díjait, a próbaidőszakra való jogosultságot és a kvótákat |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Árazás](https://huggingface.co/pricing) | [Hozzáférési tokenek](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [A Hugging Chat korlátozott számú modellt kínál](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Ingyenes (az Ön eszközén fut) | Nem szükséges | [Helyi CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Teljesen offline, OpenAI-kompatibilis végpont |
| | | | | |

Kövesse az alábbi utasításokat a tároló különböző szolgáltatókkal való használatra történő _konfigurálásához_ . Az adott szolgáltatót igénylő feladatok fájlneve az alábbi címkék egyikét tartalmazza:

- `aoai` - Azure OpenAI-végpontot és -kulcsot igényel
- `oai` - OpenAI-végpontot és -kulcsot igényel
- `hf` - Hugging Face-tokent igényel
- `githubmodels` - régi fájlnévi előtag; ezek az áttelepített példák Microsoft Foundry Models-végpontot és -kulcsot igényelnek

Egy, egyetlen vagy az összes szolgáltatót is konfigurálhatja. Hiányzó hitelesítő adatok esetén a kapcsolódó feladatok egyszerűen hibával leállnak.

## Hozza létre a `.env` fájlt

Feltételezzük, hogy már elolvasta a fenti útmutatót, regisztrált a megfelelő szolgáltatónál, és megszerezte a szükséges hitelesítő adatokat (API_KEY vagy token). Az Azure OpenAI esetében azt is feltételezzük, hogy rendelkezik az Azure OpenAI Service érvényes telepítésével (végpont) , amelyen legalább egy GPT-modell telepítve van csevegéses válaszgeneráláshoz.

A következő lépés a **helyi környezeti változók** konfigurálása az alábbiak szerint:

1. Keressen a gyökérmappában egy `.env.copy` fájlt, amelynek tartalma a következőhöz hasonló:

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

2. Másolja ezt a fájlt ide: `.env` az alábbi paranccsal. Ez a fájl _szerepel a gitignore-ban_, így a titkos adatok biztonságban maradnak.

   ```bash
   cp .env.copy .env
   ```

3. Töltse ki az értékeket (cserélje ki az ettől jobbra lévő helyőrzőket: `=`) a következő szakaszban leírtak szerint.

4. (Lehetőség) Ha GitHub Codespaces-t használ, a környezeti változókat mentheti a tárolóhoz társított _Codespaces-titkokként_ is. Ebben az esetben nem kell helyi .env fájlt beállítania. **Ne feledje azonban, hogy ez a lehetőség csak GitHub Codespaces használata esetén működik.** Ha helyette Docker Desktopot használ, továbbra is be kell állítania a .env fájlt.

## Töltse ki a `.env` fájlt

Nézzük át röviden a változóneveket, hogy megértsük, mit jelentenek:

| Változó  | Leírás  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | A profiljában beállított felhasználói hozzáférési token |
| OPENAI_API_KEY | A szolgáltatás nem Azure OpenAI-végpontokon való használatához szükséges jogosultsági kulcs |
| AZURE_OPENAI_API_KEY | A szolgáltatás használatához szükséges jogosultsági kulcs |
| AZURE_OPENAI_ENDPOINT | Egy Azure OpenAI-erőforrás telepített végpontja |
| AZURE_OPENAI_DEPLOYMENT | A _szöveggeneráló_ modelltelepítés végpontja |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | A _szövegbeágyazási_ modelltelepítés végpontja |
| AZURE_INFERENCE_ENDPOINT | A Microsoft Foundry-erőforrás alapvégpontja (például `https://<resource-name>.services.ai.azure.com`), amelyet a Microsoft Foundry Models használ. A példák ehhez fűzik hozzá a `/openai/v1/` értéket |
| AZURE_INFERENCE_CREDENTIAL | A Microsoft Foundry-projekt API-kulcsa |
| | |

Megjegyzés: Az utolsó két Azure OpenAI-változó rendre a csevegéses válaszgeneráláshoz (szöveggenerálás) és a vektorkereséshez (beágyazások) használt alapértelmezett modellt jelöli. A beállításukra vonatkozó utasításokat a megfelelő feladatok tartalmazzák.

## Az Azure OpenAI konfigurálása: a portálról

> **Megjegyzés:** Az Azure OpenAI Service ma már a [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)része. Az erőforrások és a telepítések továbbra is megjelennek az Azure Portalon, de a mindennapi modellkezelés (telepítések, játszótér, monitorozás) ma már a Foundry portálon történik a régi, önálló „Azure OpenAI Studio” helyett.

Az Azure OpenAI végpontjának és kulcsának értékei az [Azure Portalon](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) találhatók, ezért kezdjük ott.

1. Nyissa meg az [Azure Portalt](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kattintson a **Keys and Endpoint** lehetőségre az oldalsávban (bal oldali menü).
1. Kattintson a **Show Keys** lehetőségre – a következőket kell látnia: KEY 1, KEY 2 és Endpoint.
1. A KEY 1 értékét használja ehhez: AZURE_OPENAI_API_KEY
1. Az Endpoint értékét használja ehhez: AZURE_OPENAI_ENDPOINT

Ezután szükségünk lesz az általunk telepített modellek végpontjaira.

1. Kattintson a **Model deployments** lehetőségre az oldalsávban (bal oldali menü) az Azure OpenAI-erőforrásnál.
1. A megnyíló oldalon kattintson a **Go to Microsoft Foundry portal** (vagy a **Manage Deployments**, lehetőségre, az erőforrás típusától függően)

Ezzel a Microsoft Foundry portálra jut, ahol az alábbiak szerint megtaláljuk a többi értéket.

## Az Azure OpenAI konfigurálása: a Microsoft Foundry portálról

1. Nyissa meg a [Microsoft Foundry portált](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **az erőforrásából** a fent leírtak szerint.
1. Kattintson a **Deployments** fülre (oldalsáv, balra) a jelenleg telepített modellek megtekintéséhez.
1. Ha a kívánt modell nincs telepítve, a **Deploy model** lehetőséggel telepítse a [modellkatalógusból](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Szüksége lesz egy _szöveggeneráló_ modellre – javaslatunk: **gpt-5-mini**
1. Szüksége lesz egy _szövegbeágyazási_ modellre – javaslatunk: **text-embedding-3-small**

Most frissítse a környezeti változókat a használt _telepítési névnek_ megfelelően. Ez általában megegyezik a modell nevével, kivéve, ha kifejezetten módosította. Például a következőt kaphatja:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ha végzett, ne felejtse el menteni a .env fájlt**. Most kiléphet a fájlból, és visszatérhet a notebook futtatására vonatkozó utasításokhoz.

## Az OpenAI konfigurálása: a profilból

Az OpenAI API-kulcsát az [OpenAI-fiókjában](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)találja. Ha még nincs fiókja, regisztrálhat egyet, és létrehozhat egy API-kulcsot. Ha megvan a kulcs, ezzel töltheti ki a `OPENAI_API_KEY` változót a `.env` fájlban.

## A Hugging Face konfigurálása: a profilból

A Hugging Face-tokent a profiljában, az [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)alatt találja. Ne tegye közzé és ne ossza meg ezeket nyilvánosan. Ehelyett hozzon létre egy új tokent ehhez a projekthez, és másolja be a `.env` fájlba, a `HUGGING_FACE_API_KEY` változóhoz. _Megjegyzés::_ Ez technikailag nem API-kulcs, de hitelesítésre szolgál, ezért a következetesség kedvéért megtartjuk ezt az elnevezési konvenciót.

## A Microsoft Foundry Models konfigurálása: a portálról

> **Megjegyzés:** A Microsoft Foundry Models több szolgáltató modelljeit tartalmazó katalógust kínál. A használata nem feltétlenül ingyenes: ellenőrizze az előfizetés számlázását, a modellek árazását és a kvótákat. A meglévő kurzuspéldák a szabványos OpenAI SDK-t használják egy erőforrás `/openai/v1/` végpontján keresztül.

1. Nyissa meg a [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) felületét, és hozzon létre (vagy nyisson meg) egy Foundry-projektet.
1. Böngéssze a [modellkatalógust](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) és telepítsen egy modellt, például: `gpt-5-mini`.
1. A projekt **Overview** oldalán másolja ki a **végpontot** és az **API-kulcsot**.
1. A kulcs értékét használja ehhez: `AZURE_INFERENCE_CREDENTIAL` az erőforrás alap-URL-jét pedig ehhez: `AZURE_INFERENCE_ENDPOINT` a `.env` fájlban – csak ezt: `https://<resource-name>.services.ai.azure.com`, semmilyen `/models` vagy `/api/projects/...` utótag nélkül. A példák ehhez fűzik hozzá a `/openai/v1/` értéket, és a `openai` SDK-t használják, így ugyanaz a végpont működik az OpenAI-modellekhez (például `gpt-5-mini`) és a katalógus egyéb modelljeihez is (például `Llama-3.3-70B-Instruct`).

### 17. lecke: ügynök beállítása kulcs nélkül

[A 17. lecke](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) a **projekt
végpontját**, használja, nem a fenti erőforrás-alap-URL-t. Python 3.11+ szükséges hozzá (vagy a .NET 8
SDK), egy modelltelepítés és egy olyan Entra-identitás, amely rendelkezik a **Foundry User** szerepkörrel
(korábban **Azure AI User**) a
megfelelő hatókörben. Erőforrás/telepítés létrehozásához további engedélyek szükségesek.
Kövesse a [Foundry-erőforrás gyorsútmutatóját](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Futtassa ezt: `az login`, válassza ki az előfizetését, majd másolja a 17. lecke
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) fájlját ide: `.env` a lecke könyvtárában:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

A lecke rögzített verziójú függőségeit telepítse ahelyett, hogy az Agent Frameworköt hozzáadná a
teljes kurzus környezetéhez. A példák a `AzureCliCredential` elemet használják Pythonban, és a
`DefaultAzureCredential` elemet .NET-ben. Telepített alkalmazások esetén konfiguráljon kifejezetten egy felügyelt
identitást. Nincs szükség modell-API-kulcsra vagy GitHub-hitelesítő adatra.

## Offline / helyi szolgáltatók

Ha egyáltalán nem szeretne felhő-előfizetést használni, kompatibilis nyílt modelleket közvetlenül a saját eszközén is futtathat:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – a Microsoft eszközön futó futtatókörnyezete. Automatikusan kiválasztja a legjobb végrehajtási szolgáltatót (NPU, GPU vagy CPU) és egy OpenAI-kompatibilis végpontot tesz elérhetővé, így a kurzus legtöbb példakódját minimális módosítással újra felhasználhatja. A kezdéshez tekintse meg a [Foundry Local dokumentációját](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) vagy telepítse ezzel: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – népszerű alternatíva olyan nyílt modellek helyi futtatásához, mint a Llama, a Phi, a Mistral és a Gemma.

Tekintse meg a [19. leckét: Építkezés SLM-ekkel](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) a mindkét lehetőséget bemutató gyakorlati példákért.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->