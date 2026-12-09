[![Videó az MI-ügynökökről szóló leckéhez (a 2026. decemberi frissítés előtt rögzítve)](../../../translated_images/hu/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# MI-ügynökök építése

## Bevezetés

Az MI-ügynökök nyelvi modellt, eszközöket és beszélgetési állapotot kombinálnak. Egy ügynök nem csupán
javaslatot tesz a teendőkre, hanem kiválaszthat egy rendelkezésre álló eszközt, megvizsgálhatja az eredményét, és
eldöntheti a következő lépést. Fejlesztőként Ön határozza meg, milyen műveleteket hajthat végre.

Ez a lecke a Microsoft platformjának három, egymást kiegészítő építőelemét mutatja be:

- **Microsoft Agent Framework**: ügynökök írása és összehangolása Python vagy .NET használatával.
- **Foundry Agent Service**: felügyelt szolgáltatás használata ügynökdefiníciókhoz, beszélgetésekhez és eszközökhöz.
- **Microsoft Foundry Models**: az ügynökök által hívott modellek felfedezése és üzembe helyezése.

Az eredeti videó korábbi keretrendszereket mutat be. Az alábbi példákat kövesse
a jelenlegi megvalósításhoz. A termék- és csomaginformációkat ekkor ellenőriztük: **2026. december 4.**.

## Tanulási célok

A lecke elvégzése után képes lesz:

- Elmagyarázni az ügynök **LLM + állapot + eszközök** meghatározását.
- Agent Framework-ügynököt készíteni típusokkal ellátott függvényeszközzel és Microsoft Entra ID-hitelesítéssel.
- Megőrizni a beszélgetési állapotot és összehangolni több ügynököt.
- Választani saját ügynökalkalmazás futtatása és a Foundry Agent Service használata között.
- Kiértékelni az ügynök viselkedését, és jogosultságokkal, valamint emberi jóváhagyással védeni az eszközöket.

## Mik azok az MI-ügynökök?

**Az MI-ügynökök lehetővé teszik, hogy a nagy nyelvi modellek (LLM-ek) feladatokat hajtsanak végre azáltal, hogy hozzáférést biztosítanak számukra
az állapothoz és az eszközökhöz.**

![Az ügynök nyelvi modellt, beszélgetési állapotot és eszközöket kombinál, hogy teljesítse a felhasználó kérését.](../../../translated_images/hu/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Nagy nyelvi modell** – A modell értelmezi a kérést, és javaslatot tesz a következő műveletre.
A Foundry katalógusában szereplő példák: `gpt-5-mini` (verzió: `2025-08-07`),
`gpt-5.4-mini` (verzió: `2026-03-17`) és `Llama-3.3-70B-Instruct`. Ezek
általánosan elérhetők (GA) az ellenőrzött
[modelléletciklus-táblázat szerint](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
A GA nem jelenti azt, hogy a modell minden régióban elérhető vagy minden eszközzel kompatibilis. Ez a lecke
a kurzus alapértelmezett modelljét használja: `gpt-5-mini`, egy Ön által választott néven üzembe helyezve.

**Állapot** – A beszélgetési előzmények, az eszközök eredményei és az alkalmazásadatok kontextust biztosítanak
a következő fordulóhoz. Az állapot nem azonos a modell tanításával, és nem
marad meg automatikusan a folyamat újraindítása után.

**Eszközök** – Függvények, keresőszolgáltatások, API-k vagy más ügynökök meghatározott feladatokat hajtanak végre.
A modell eszközhívást kér; azt az alkalmazás vagy a szolgáltatás hajtja végre.
Ha egy modellnek eszközt ad, azzal nem jogosítja fel az alkalmazás hozzáférés-vezérlésének megkerülésére.

## Mikor használjunk ügynököket?

Az ügynökök akkor hasznosak, ha a következő lépés a feladat közben feltárt információktól függ.
Egy oktatási asszisztens lekérheti a kurzus útmutatóját, ellenőrizheti a lecke előfeltételeit, és
pontosító kérdést tehet fel a tanulónak. Egy támogatási ügynök diagnosztizálhat egy problémát, és
jóváhagyásra váró hibajegyet készíthet.

Rögzített számításhoz vagy kiszámítható műveletsorhoz használjon hagyományos kódot. Ha csak dokumentumokon alapuló válaszra van szükség, használjon információ-visszakeresést és
egyetlen modellhívást. Több ügynök
növeli a késleltetést, a költségeket és a hibalehetőségeket: kezdjen eggyel, és csak egyértelmű okból adjon hozzá többet.

| Az Ön igénye | Megfelelő kiindulópont | Amit Ön üzemeltet |
| --- | --- | --- |
| Egyéni Python/.NET-logika, explicit munkafolyamatok és helyi eszközök | Microsoft Agent Framework | Az alkalmazás, a tárhely, az állapottárolás és a telemetria |
| Felügyelt ügynökdefiníciók, szolgáltatásoldali eszközök és beszélgetések | Foundry Agent Service | Ügynökkonfiguráció, hozzáférés, kiértékelések és kapcsolódó erőforrások; az ügynökszolgáltatást a Foundry üzemelteti |
| Meglévő gráfalapú alkalmazás vagy más ökoszisztéma | Más keretrendszerek, például a LangGraph | Az alkalmazás és a keretrendszer-integrációk; a modelleket továbbra is biztosíthatja a Foundry |

Ezek nem zárják ki egymást. Az Agent Framework hívhatja a Foundry Agent Service-t,
és az Agent Framework-kód Foundry által hosztolt ügynökként is csomagolható.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
a Microsoft, az OpenAI és más szolgáltatók modelljeinek katalógusát kínálja. Ellenőrizze a
modell adatlapján a licencet, az életciklust, a támogatott API-kat, az eszközhívást, a régiókat és az árakat.
Ne feltételezze, hogy a modell nevének módosítása változatlanul hagyja az ügynök viselkedését.

### Modell üzembe helyezése és hitelesítés

1. Kövesse a [kurzus szolgáltatóbeállítási útmutatóját](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   és a [Foundry-erőforrások rövid útmutatóját](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Foundry-erőforrás és projekt létrehozásához az Azure-előfizetésében.
2. A [Foundry-katalógusban](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   válassza ki ezt: `gpt-5-mini` és helyezze üzembe egy elérhető **Global Standard** üzembe helyezési típussal.
   Jegyezze fel az **üzembe helyezés nevét**, ne csak a katalógusbeli modellazonosítót.
3. Másolja ki a **projektvégpontot** a projekt kezdő/áttekintő oldaláról. Így néz ki:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Kérje meg a rendszergazdát, hogy adja meg a **Foundry User** szerepkört (korábbi neve: **Azure AI User**) a megfelelő Foundry-hatókörben
   modellek és ügynökök meghívásához. Erőforrások vagy üzembe helyezések létrehozásához további
   engedélyek szükségesek; lásd a [rövid útmutató előfeltételeit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Telepítse az [Azure CLI-t](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   futtassa ezt: `az login`, majd válassza ki a kívánt előfizetést ezzel: `az account set --subscription <subscription-id>`.
   A példák helyben ezt használják: `AzureCliCredential` . Azure-ban inkább tudatosan
   konfigurált felügyelt identitást használjon a fejlesztő CLI-munkamenete helyett.

> [!IMPORTANT]
> A Foundry egyszerű lehetőséget kínál a modellek kipróbálására, **de nem ígér ingyenes következtetést**.
> A példák futtatása előtt ellenőrizze a próbaverzióra való jogosultságot, az előfizetés számlázását, a modell- és eszközdíjakat, valamint a kvótákat.
> Állítson be költségkeretet, és távolítsa el a már nem szükséges erőforrásokat.

### Az üzembe helyezési lehetőségek megértése

**Serverless API** esetén a következtetési infrastruktúrát a Microsoft üzemelteti. Ezen
lehetőségen belül a **Standard** üzembe helyezések tokenenként számítanak fel díjat, míg a **Provisioned** üzembe helyezések
átviteli kapacitást foglalnak le. A Global, Data Zone és földrajzi alapú választások befolyásolják,
hol történik a következtetés feldolgozása. Ehhez a gyakorlathoz általában nincs szükség lefoglalt kapacitásra.
A felügyelt számítás külön lehetőség a dedikált számítási kapacitást igénylő modellekhez.
Lásd az [üzembe helyezési típusok összehasonlítását](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, verzió: `2025-11-18`, általánosan elérhető, és a támogatott mögöttes
modellek közül választ. Nem helyettesíti az eszközkompatibilitás ellenőrzését vagy az eredmények kiértékelését.
Ebben a leckében használjon konkrét üzembe helyezést, hogy az összehasonlítások könnyebben értelmezhetők legyenek.

> [!NOTE]
> **Korábban GitHub Models-t használt? Így válthat.** A szolgáltatás megszűnt ekkor:
> **2026. július 30.**, a következtetési API-jával együtt. Hozzon létre egy Foundry-projektet, helyezzen üzembe egy
> modellt, cserélje le a végpontot és a régi modellhozzáférési tokent Entra ID-
> hitelesítésre. Távolítsa el a régi modellhozzáférési titkot a környezetéből.
> Lásd a [hivatalos migrációs útmutatót](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Az alábbi migrációs összehasonlítás, **nem végrehajtható régi példa**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

A teljes [modellhozzáférési példa](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) betölti ezt: `.env`, elvégzi a hitelesítést,
meghívja az üzembe helyezett modellt, és lezárja a klienseket. A projekt- és az erőforrás-
végpontok különböznek: ne fűzzön találomra projektútvonalat egy erőforrás-végponthoz.

**API-kulcsos alternatíva:** az erőforrás alábbi végpontját használó meglévő kurzuspéldák: `/openai/v1/`
az innen származó kulcsot `AZURE_INFERENCE_CREDENTIAL` átadhatják az OpenAI-kliensnek.
Itt nem ez az alapértelmezett. Ne adjon át kulcsot Entra-hitelesítő adatként, és ne feltételezze, hogy egy
erőforráskulcs hozzáférést biztosít a projekt ügynökkezelő API-jaihoz.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
a Microsoft nyílt forráskódú keretrendszere ügynökökhöz és többügynökös munkafolyamatokhoz Pythonban és
.NET-ben. Ez a Microsoft által ajánlott, kódközpontú kiindulópont ehhez a leckéhez.
A keretrendszer az alkalmazásában fut; a választása nem helyezi automatikusan tárhelyre a
kódját, és nem tárolja tartósan az állapotot.

### A lecke beállítása

Használjon legalább **Python 3.11+**. verziót. Bár egyes Foundry SDK-k támogatják a Python 3.10-et, a jelenlegi
Agent Framework-csomagok 3.11-es vagy újabb verziót igényelnek. A lecke helyi függőségei
nem módosítják a kurzus többi részének Python-követelményeit.

Innen: `17-ai-agents`, hozzon létre és aktiváljon egy virtuális környezetet a
[helyi beállítási útmutató](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)alapján, majd futtassa:

```bash
python -m pip install -r python/requirements.txt
```

Másolja ezt: [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ide: `.env` **a lecke könyvtárában**, majd állítsa be ezeket:
`FOUNDRY_PROJECT_ENDPOINT` és `FOUNDRY_MODEL` a projektvégpontra és az üzembe helyezés
nevére. Nincs szükség modell-API-kulcsra. A Python-szkriptek pontosan ezt a fájlt töltik be anélkül, hogy
felülírnák a meglévő környezeti változókat.

A példák rögzítik ezek verzióját: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` és
`python-dotenv==1.2.4`. Frissítés előtt ellenőrizze a
[PyPI-csomagot](https://pypi.org/project/agent-framework-foundry/1.16.2/)
és a [forrástárolót](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
mert a csomagverziók nem mind azonosak.

### Egyetlen ügynök típusokkal ellátott függvényeszközzel

Futtassa a teljes [Python-példát](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A `get_course_policy(topic: str) -> str` függvény egy rövid, egyértelműen jelölt
fiktív oktatási szabályzatot ad vissza. A `@tool` dekorátor, a paraméter típusjelölése és a dokumentációs karakterlánc
leírja az eszközt a modell számára. A `FoundryChatClient` csatlakozik a projekthez ezzel:
`AzureCliCredential`; `Agent` kezeli az eszközhívási ciklust.

Ez egy rögzített tartalmú, csak olvasható eszköz, nem éles iskolai szabályzatszolgáltatás.
Valódi alkalmazásban érvényesítse az eszköz argumentumait, és ellenőrizze a bejelentkezett felhasználó
jogosultságait az eszközön belül, a modell utasításaitól függetlenül.

Az egyenértékű .NET-példához telepítse a **.NET 8 SDK-t vagy újabbat**, majd innen:
`17-ai-agents`, futtassa:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) ezeket használja: `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` és `DefaultAzureCredential`, valamint betölti a lecke ugyanazon `.env`.
A [projektfájl](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) rögzíti ezeket: `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 és `dotenv.net` 4.2.0.
A [NuGet-csomag](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
behúzza az Agent Framework alapvető függőségeit.

### Szálak, munkamenetek és tartós tárolás

A régebbi útmutatók a beszélgetési tárolót így nevezik: *szál*. A jelenlegi Agent
Framework API-ban ez egy **AgentSession**. A munkamenetet használja újra a fordulók között, különben egy
utólagos kérdés kontextus nélkül maradhat.

A Python-példa ezzel hoz létre munkamenetet: `agent.create_session()`, két fordulót futtat,
szerializálja ezzel: `session.to_dict()` és visszaállítja ezzel: `AgentSession.from_dict()`.
Futtassa újra a mentett munkamenet folytatásához. A .NET-megfelelő ezzel hoz létre munkamenetet:
`CreateSessionAsync()`, szerializálja ezzel: `SerializeSessionAsync()` és visszaállítja ezzel:
`DeserializeSessionAsync()`.

A példák a lecke figyelmen kívül hagyott `.state` könyvtárába mentik az állapotot. Ez
oktatási célú kényelmi megoldás, **nem többfelhasználós tartós tárolási megoldás**. Védje és titkosítsa
az éles tárolót, állítson be megőrzési korlátokat, és ellenőrizze a felhasználó/bérlő tulajdonjogát a
beszélgetés folytatása előtt. A helyi munkamenet hivatkozhat kiszolgálóoldali előzményekre; e
hivatkozás mentése nem a szolgáltatás adatainak független biztonsági mentése.
Lásd a [munkamenet-tárolási útmutatót](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP és hosztolt eszközök

Az [opcionális eszközöket bemutató példa](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) két különböző lehetőséget szemléltet:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** Python-kódot futtat a szolgáltatás által felügyelt környezetben, nem az Ön
laptopján. Statisztikákat számíthat vagy diagramot készíthet, és külön eszközdíjakkal jár.
A példa ezt használja: `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** szabványos felületen teszi elérhetővé az eszközöket.
`FoundryChatClient.get_mcp_tool()` arra utasítja a Foundryt, hogy hívjon meg egy távoli MCP-kiszolgálót.
A példa csak ezt engedélyezi: `microsoft_docs_search` a nyilvános Microsoft Learn-kiszolgálón
és kifejezetten engedélyezi e csak olvasható keresés automatikus végrehajtását. Nem
biztosít hozzáférést tetszőleges eszközökhöz vagy személyes adatokhoz. A távoli MCP-kiszolgálót továbbra is
üzemeltetnie kell valakinek: a hosztolt *eszközvégrehajtás* nem jelenti azt, hogy a Foundry minden
külső MCP-kiszolgálót hosztol.

Mellékhatásokkal járó eszközöknél követeljen meg jóváhagyást, és valósítsa meg a jóváhagyási folyamatot
a végrehajtás előtt. Nem megbízható MCP-kiszolgálónál soha ne használjon általános automatikus jóváhagyást.
Lásd: [hosztolt MCP-eszközök](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Többügynökös munkafolyamatok

A jelenlegi Python-orkesztrációs építők: `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` és `GroupChatBuilder` itt: `agent_framework.orchestrations`.
A szekvenciális feldolgozás egy folyamatláncon adja tovább a kontextust; a párhuzamos feldolgozás
szétosztja a munkát; az átadás továbbadja a vezérlést; a csoportos csevegés közös megbeszélést hangol össze.
Tekintse meg a [szekvenciális munkafolyamat oktatóanyagát](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
mielőtt összetettebb mintákat adna hozzá.

A teljes [üzleti értekezletre vonatkozó példa](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) szekvenciális
munkafolyamatot használ: először az oktatási, majd a mérnöki vezető, végül az értekezlet elnöke szólal meg. Minden résztvevő látja a
korábbi beszélgetést, az elnök pedig összefoglalja a megoldatlan kérdéseket, ahelyett hogy
úgy tenne, mintha jóváhagytak volna egy üzleti döntést.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-megfigyelhetőség

A Python-ügynök és a munkafolyamat meghívja a `configure_otel_providers()`. A nyomkövetések
helyi megtekintéséhez állítsa be a `ENABLE_CONSOLE_EXPORTERS=true` leckében `.env`leírt módon. Gyűjtő használatához
konfigurálja a `OTEL_EXPORTER_OTLP_ENDPOINT` megfelelő exportőr-hitelesítést is.
Hagyja letiltva az érzékeny tartalmak rögzítését: a promptok, a tanulói adatok és az eszközök eredményei
személyes adatokat tartalmazhatnak.

Ha az Application Insightst egy Foundry-projekthez csatlakoztatja, az **nem** műszerezi automatikusan a
helyi alkalmazást. Állítsa be az alkalmazás exportőrét, hogy elküldje annak
nyomkövetéseit, és a Foundry nyomkövetési/kiértékelésével vizsgálja meg az eszközválasztást, a hibákat és a késleltetést,
a költségeket és a válaszok minőségét. Kövesse a [Python- és .NET-megfigyelhetőségi útmutatót](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
az ügynökök létrehozására, üzembe helyezésére és működtetésére szolgáló felügyelt platform. Egy **promptalapú
ügynök** verziózott definíciót tárol (a modellről, az utasításokról és az eszközökről) a Foundryban.
Egy **üzemeltetett ügynök** a saját kódját a Foundry által felügyelt infrastruktúrán futtatja.
Egy **ideiglenes ügynök**, — például az Agent Framework-példánk — a definícióját
az alkalmazásában tárolja, miközben a Foundry-projekt Responses API-ját hívja meg.

Akkor válasszon felügyelt promptügynököt, ha elegendő egy modell, utasítások és felügyelt eszközök használata.
Saját Agent Framework-folyamatot akkor válasszon, ha egyéni alkalmazáslogikára, helyi eszközökre vagy az üzemeltetés feletti irányításra van szüksége.
Ezek az elérési utak közös modelleket és szolgáltatásoldali eszközöket használhatnak;
nem egymással versengő SDK-k.

### Ügynök létrehozása egy projektben

A Foundry portálon nyissa meg a projektet, majd annak **Ügynökök** oldalát, és hozzon létre egy prompt
ügynököt. Válassza ki az üzembe helyezést, adjon hozzá utasításokat, majd próbálja ki a játszótéren.
Csak a szükséges eszközöket és kapcsolatokat adja hozzá. A portálon megjelenő feliratok változhatnak; a
[promptügynök gyorsútmutatója](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
tartalmazza az aktuális lépéseket.

Az SDK-val végrehajtható megfelelő művelet:

```bash
python python/managed_agent.py
```

A [teljes példa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) a következőket használja: `AIProjectClient`,
`PromptAgentDefinition` és `project.agents.create_version()`. Létrehoz egy
egyedi nevű oktatóügynököt, kifejezetten az új verzióhoz irányítja annak Responses-végpontját, két fordulót futtat, majd törli a beszélgetést, a válaszokat és az ideiglenes ügynököt.
Ezután törli a beszélgetést, a válaszokat és az ideiglenes ügynököt. A helyi függvényeszközét nem helyezi üzembe:
a helyi kódnak a hívóban kell maradnia, vagy külön kell üzemeltetni.
a helyi kódnak a hívóban kell maradnia, vagy külön kell üzemeltetni.

### Üzenetek és a végrehajtás életciklusa

Az **új ügynökök**, esetében hozzon létre egy ügynökverziót, majd egy **beszélgetést,**, és küldjön be
bemenetet a **Responses**. használatával. A beszélgetés üzeneteket és más elemeket tárol, például
eszközhívásokat/és azok eredményeit; a válasz egy végrehajtást és annak kimenetét jelöli. Egy későbbi kéréshez használja újra a
beszélgetésazonosítót. Ha egy válaszhoz helyi eszköz vagy jóváhagyás szükséges, a végrehajtás csak akkor
fejeződik be, ha a hívó megadja a kért eredményt vagy jóváhagyást.

A **szálakkal, üzenetekkel és futtatásokkal** a *Foundry (klasszikus)*:
verziójában is találkozhat. Hozzon létre egy szálat, adjon hozzá egy felhasználói üzenetet, indítson futtatást, kezelje a szükséges műveleteket, és
a befejezés vagy/a hiba ellenőrzése előtt vizsgálja meg az állapotot. Ne keverje ezeket az
SDK-objektumokat vagy életciklus-hívásokat a jelenlegi Conversations- és/Responses-példákkal.
Az új fejlesztés itt a következőt követi:
[a projekt Responses API-jának gyorsútmutatója](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Beépített eszközök és kapcsolatok

Az alábbiak a jelenlegi dokumentációban GA állapotú eszközhasználati módok, kivéve, ahol kifejezetten
előzetes verzióként vannak megjelölve. Ellenőrizze az egyes
eszközök modell- és/régiókövetelményeit, valamint a kapcsolatok engedélyeit; attól, hogy a szolgáltatás GA állapotú,
a hozzá kapcsolódó összes funkció még nem feltétlenül GA állapotú.

| Eszköz | Rendeltetés és elérhetőségi korlátok |
| --- | --- |
| [Fájlkeresés](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Feltöltött fájlokból kereshet/vektortárakban; kezelje a feltöltési engedélyeket és a tárolási költségeket. |
| [Kódértelmező](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Python-kód futtatása felügyelt környezetben; további díjak merülnek fel. |
| [Megalapozás Bing Search használatával](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | A válaszok megalapozása nyilvános webes információkkal, az idézetek megőrzésével. A Bing Custom Search **(előzetes verzió)** állapotú, és itt nem használjuk. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Keresés csatlakoztatott keresési indexben; a keresési erőforrás és az adatokhoz való hozzáférési engedélyek kezelése az Ön felelőssége. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Műveletek elérhetővé tétele támogatott OpenAPI-specifikációból; konfigurálja a hitelesítést, és korlátozza az engedélyezett műveleteket. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Távoli eszközkiszolgálók csatlakoztatása kifejezett engedélyezési listákkal és jóváhagyási szabályzatokkal. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Csatlakoztassa üzemeltetett üzleti logikáját a dokumentált, üzenetsor-alapú eszközzel vagy egy MCP-kiszolgálóval; a függvényt külön helyezze üzembe és védje. |

[A2A-eszköztípus `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
támogatja az 1.0-s protokollt, és GA állapotú. A régebbi `a2a_preview` integráció
**(előzetes verzió)**. Egy másik ügynök csatlakoztatásával egy végpontnak delegálhatja a munkát; ez
nem biztosít ugyanolyan végrehajtási szemantikát, mint egy folyamaton belüli szekvenciális munkafolyamat.
A lecke többügynökös gyakorlatát az Agent Frameworkben végezze el, ne másolja át
a klasszikus, csatlakoztatott ügynökökre épülő példákat az új SDK-ba.

### Identitás, biztonság és kiértékelés

Munkaterhelések esetén használjon Entra ID-t, hatókörhöz kötött szerepköröket és felügyelt identitásokat. Az ügynök meghívására jogosult hívó
nem kap automatikusan engedélyt a mögöttes adatok elérésére.
Tudatosan konfigurálja az eszközkapcsolatok identitásait és az adatokhoz való hozzáférést.

A Foundry tartalombiztonsági vezérlőket, nyomkövetést és/kiértékelési képességeket biztosít.
Ne csak a gördülékeny válaszokat értékelje: vizsgálja a feladat sikeres végrehajtását, a megalapozottságot, a nem megfelelő információközlést, az eszközválasztást és a
hibák utáni helyreállítást is. A tartalomszűrők nem helyettesítik az eszközök
engedélyezését vagy az emberi ellenőrzést.

Az Agent Framework ezen a szolgáltatáson keresztül integrálódik a `FoundryChatClient` szolgáltatással és annak
felügyelt ügynökökkel való integrációival. Ha saját munkafolyamatához felügyelt végpontra van szüksége,
kövesse a [Foundryban üzemeltetett ügynökökről szóló útmutatót;](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ne feltételezze, hogy egy promptügynök-definíció létrehozása feltölti a Python- vagy .NET-kódot.

## Más keretrendszerek, amelyekkel találkozhat

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** állapotfüggő gráfokat,
tartós végrehajtást és emberi beavatkozást lehetővé tevő vezérlést biztosít. Ez a gráfalapú
lehetőség, amelyet érdemes megtanulni a lecke korábbi, örökölt LangChain-végrehajtóval kapcsolatos oktatóanyaga helyett.
A megfelelő modellintegrációval Foundry-modelleket is meghívhat.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** ügynököket,
eszközöket és átadásokat biztosít. Kompatibilis Foundry Models-végpontokat is használhat, de
ellenőriznie kell a kiválasztott modell API-támogatását, és külön kell konfigurálnia a nyomkövetést; ne
feltételezze, hogy minden OpenAI által üzemeltetett képesség elérhető más végponton is.

## Felelős MI: az emberek kezében maradjon az irányítás

- **Az emberi jóváhagyás**: kifejezett jóváhagyást követel meg üzenetek küldése,
  rekordok módosítása, pénzköltés vagy tanácsok közzététele előtt. A jóváhagyást a kódban
  érvényesítse, ne csak a rendszerpromptban.
- **Az eszközök engedélyei**: kezdetben csak olvasási jogosultságot adjanak; engedélyezze listán az eszközöket és műveleteket, ellenőrizze az
  argumentumokat, és alkalmazza a legkisebb jogosultság elvét. A titkokat tartsa távol a promptoktól és az eszközök kimenetétől.
- **Promptinjektálás**: esetén a dokumentumok, weboldalak és MCP-eredmények nem megbízható adatok.
  Hagyja figyelmen kívül az olyan beágyazott utasításokat, amelyek titkok felfedésére, szabályzat módosítására vagy nem kapcsolódó
  eszközök meghívására kérnek. Tesztelje ezeket a támadásokat, és korlátozza a lehetséges károkat akkor is, ha a modellt megtévesztik.
- **A kiértékelés során**: állítson össze egy kis, valósághű és ellenséges feladatokból álló készletet, vizsgálja meg a nyomkövetéseket,
  mérje a sikeres eredményeket, és határozzon meg idő-,/eszközhívási/és költségkorlátokat. Értékelje újra a rendszert, ha
  modellt, promptot, eszközt vagy keretrendszer-verziót módosít.

## Feladat

Készítsen olyan alkalmazást, amely egy oktatási startup részlegei közötti üzleti értekezletet szimulál.
Kezdésként használja a [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) fájlt és a Foundry-modell üzembe helyezését.

1. Vázoljon fel egy termékötletet. Adjon eltérő prioritásokat az oktatási, mérnöki és pénzügyi területnek.
2. Használjon Agent Framework szekvenciális vezénylést, hogy minden részleg hasznos
   kiegészítő kérdéseket tegyen fel. Kérje meg az elnököt, hogy őrizze meg a nézeteltéréseket, és sorolja fel a megválaszolatlan kérdéseket.
3. Adjon hozzá egy csak olvasásra jogosult, típusos függvényeszközt, például egy kitalált kurzusszabályzat-keresőt.
   Mentsen és folytasson egy beszélgetést, majd vizsgálja meg annak nyomkövetését.
4. Értékeljen legalább három üzleti tervet, köztük egy irreális költségvetést és egy olyan kérést,
   amely érzékeny tanulói adatokat érint. A döntések maradjanak tanácsadó jellegűek: az ügynökök nem
   hagyhatnak jóvá kiadásokat, és nem léphetnek kapcsolatba a tanulókkal.

**Haladó feladat:** Helyezze üzembe az értekezlet-munkafolyamatot Foundryban üzemeltetett ügynökként a fenti
üzemeltetési útmutatót követve, vagy hozzon létre egy felügyelt promptügynököt, amely összefoglalja az értekezletet.
Dokumentálja, melyik kód fut az alkalmazásban, és melyik a Foundryban. Ha végzett, távolítsa el
a tesztügynököket, a tárolt beszélgetéseket és a használaton kívüli, díjköteles erőforrásokat.

## Fő tanulságok

- Az ügynök modellből, állapotból és eszközökből áll, amelyeket az alkalmazás engedélyei korlátoznak.
- Kezdje egyetlen Agent Framework-ügynökkel és az Entra ID-val; csak szükség esetén vezessen be munkafolyamatokat.
- A Foundry Models biztosítja az üzembe helyezéseket; a Foundry Agent Service felügyelt ügynökképességeket ad hozzá.
- Tudatosan őrizze meg az állapotot, figyelje az eszközhívásokat, és értékelje a minőséget és a biztonságot is.
- Az új Foundry-ügynökökhöz/a jelenlegi Conversations és Responses API-kat részesítse előnyben.

## Folytassa a tanulást

- [MI-ügynökök kezdőknek](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [A Microsoft Agent Framework dokumentációja](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [A Foundry Agent Service dokumentációja](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [A Microsoft Foundry Models dokumentációja](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->