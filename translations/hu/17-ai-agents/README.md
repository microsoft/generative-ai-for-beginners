[![AI-ügynökökről szóló tananyagvideó (a 2026. decemberi frissítés előtt rögzítve)](../../../translated_images/hu/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI-ügynökök készítése

## Bevezetés

Az AI-ügynökök egy nyelvi modellt eszközökkel és beszélgetési állapottal kombinálnak. Ahelyett, hogy csupán
javaslatokat tennének arra, mit kellene tenni, egy ügynök kiválaszthat egy rendelkezésre álló eszközt, megvizsgálhatja az eredményét, és
eldöntheti, mi legyen a következő lépés. Fejlesztőként te határozod meg, milyen műveleteket hajthat végre.

Ez a lecke három, egymást kiegészítő építőelemet mutat be a Microsoft platformján:

- **Microsoft Agent Framework**: ügynökök írásához és összehangolásához Pythonban vagy .NET-ben.
- **Foundry Agent Service**: felügyelt szolgáltatás használatához az ügynökdefiníciókhoz, beszélgetésekhez és eszközökhöz.
- **Microsoft Foundry Models**: az ügynökeid által használt modellek felderítéséhez és üzembe helyezéséhez.

Az eredeti videó korábbi keretrendszereket mutat be. Az alábbi példák a
jelenlegi megvalósítást követik. A termék- és csomaginformációk ellenőrzésének dátuma: **2026. december 4.**.

## Tanulási célok

A lecke elvégzése után képes leszel:

- elmagyarázni az **LLM + állapot + eszközök** alapú ügynökdefiníciót.
- Agent Framework-ügynököt építeni típusos függvényeszközzel és Microsoft Entra ID-hitelesítéssel.
- Megőrizni a beszélgetési állapotot, és több ügynök munkáját összehangolni.
- Választani a saját ügynökalkalmazás futtatása és a Foundry Agent Service használata között.
- Értékelni az ügynök viselkedését, és engedélyekkel, valamint emberi jóváhagyással védeni az eszközöket.

## Mik azok az AI-ügynökök?

**Az AI-ügynökök lehetővé teszik, hogy a nagy nyelvi modellek (LLM-ek) feladatokat hajtsanak végre azáltal, hogy hozzáférést kapnak
az állapothoz és az eszközökhöz.**

![Az ügynök egy nyelvi modellt, beszélgetési állapotot és eszközöket kombinál, hogy végrehajtsa a felhasználó kérését.](../../../translated_images/hu/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Nagy nyelvi modell** – A modell értelmezi a kérést, és javaslatot tesz a következő műveletre.
A kurzus szövegében alapértelmezésként megadott `gpt-6-luna` (Azure-verzió `2026-09-22`)az általad választott néven van üzembe helyezve. A közzétett kivezetési dátuma
A GA-címke nem bizonyítja, hogy **2028. március 11.**. a hozzáférés minden régióban biztosított, az eszközök kompatibilisek, vagy hat hónapig garantált az elérhetőség.
Kövesd a
szolgáltatói életciklus felülvizsgálatát, [majd ellenőrizd az üzembe helyezéseden a lecke ügynökeszközeit és beszélgetési állapotát.](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
Eszközökkel történő következtetéshez használd a Responses API-t; a Chat Completions függvényhívásaihoz
ehhez a modellhez.
`reasoning_effort="none"` Állapot

**– A beszélgetési előzmények, az eszközök eredményei és az alkalmazásadatok biztosítanak kontextust** a következő fordulóhoz. Az állapot nem azonos a modell betanításával, és
a folyamat újraindítása után nem marad meg automatikusan.
Eszközök

**– A függvények, keresőszolgáltatások, API-k vagy más ügynökök konkrét feladatokat hajtanak végre.** A modell eszközhívást kér; az alkalmazásod vagy a szolgáltatás hajtja végre.
Ha eszközt adsz a modellnek, az nem jogosítja fel arra, hogy megkerülje az alkalmazásod hozzáférés-vezérlési szabályait.
Mikor érdemes ügynököket használni?

## Az ügynökök akkor hasznosak, ha a következő lépés a feladat során felfedezett információktól függ.

Egy oktatási asszisztens lekérheti a kurzusra vonatkozó útmutatást, ellenőrizheti a leckék előfeltételeit, és
pontosító kérdést tehet fel a tanulónak. Egy támogatási ügynök diagnosztizálhat egy problémát, és elkészíthet
egy jegytervezetet, amelyet egy ember jóváhagyhat.
Használj hagyományos kódot rögzített számításhoz vagy kiszámítható lépéssorozathoz. Ha csak dokumentumokra alapozott válaszra van szükséged, használj visszakeresést és egyetlen

modellhívást. Több ügynök növeli a késleltetést, a költséget és a hibalehetőségeket: kezdj eggyel, és csak indokolt esetben adj hozzá továbbiakat.
Igény
Megfelelő kiindulópont

| Amit te üzemeltetsz | Egyéni Python- | /.NET-logika, explicit munkafolyamatok és helyi eszközök |
| --- | --- | --- |
| Microsoft Agent Framework/Az alkalmazásod, a tárhelyszolgáltatás, az állapottárolás és a telemetria | Felügyelt ügynökdefiníciók, szolgáltatásoldali eszközök és beszélgetések | Foundry Agent Service |
| Az ügynök konfigurációja, hozzáférése, kiértékelései és kapcsolódó erőforrásai; a Foundry üzemelteti az ügynökszolgáltatást | Meglévő gráfalapú alkalmazás vagy más ökoszisztéma | Más keretrendszerek, például a LangGraph |
| Az alkalmazásod és a keretrendszer-integrációk; a Foundry továbbra is biztosíthat modelleket | Ezek nem zárják ki egymást. Az Agent Framework meghívhatja a Foundry Agent Service-t, | az Agent Framework-kód pedig Foundry által üzemeltetett ügynökként csomagolható. |

Microsoft Foundry Models
Microsoft Foundry Models

## Microsoft-, OpenAI- és más szolgáltatók modelljeinek katalógusát kínálja. A modell

[adatlapján ellenőrizd a licencet, az életciklust, a támogatott API-kat, az eszközhívást, a régiókat és az árazást.](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
Ne feltételezd, hogy a modell nevének módosítása megőrzi az ügynök viselkedését.
Modell üzembe helyezése és hitelesítés
Kövesd a

### kurzus szolgáltatójának beállítási útmutatóját

1. és a [Foundry-erőforrás rövid útmutatóját](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   egy Foundry-erőforrás és -projekt létrehozásához az Azure-előfizetésedben. [A](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Foundry-katalógusban
2. válaszd ki a [verziót,](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   és helyezd üzembe egy elérhető `gpt-6-luna` Global Standard `2026-09-22` üzembehelyezési lehetőséggel. **Jegyezd fel az** üzembe helyezési nevet,
   ne csak a katalógusbeli modellazonosítót. **Másold ki a**, projektvégpontot
3. a projekted üdvözlő **áttekintő oldaláról. A formátuma ilyen:** Kérd meg a rendszergazdádat, hogy a megfelelő Foundry-hatókörben rendelje hozzá a/Foundry User
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. szerepkört (korábbi neve: **Azure AI User),** hogy modelleket és ügynököket hívhass meg. Az erőforrások vagy üzembe helyezések létrehozásához további (engedélyekre van szükség; lásd a **rövid útmutató előfeltételeit.**) Telepítsd az
   Azure CLI-t,
   futtasd, majd válaszd ki a kívánt előfizetést ezzel: [A példák helyben használják. Az Azure-ban inkább egy szándékosan](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. konfigurált felügyelt identitást használj a fejlesztő CLI-munkamenete helyett. [A Foundry egyszerű módot kínál a modellek kipróbálására,](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   nem pedig ingyenes következtetésre vonatkozó ígéretet. `az login`A példák futtatása előtt ellenőrizd a próbaidőszakra való jogosultságot, az előfizetés számlázását, a modell- és eszközköltségeket, valamint a kvótákat. `az account set --subscription <subscription-id>`.
   Állíts be költségkeretet, és távolítsd el a már nem szükséges erőforrásokat. `AzureCliCredential` Az üzembe helyezési lehetőségek megértése
   A

> [!IMPORTANT]
> kiszolgáló nélküli API **esetén a Microsoft üzemelteti a következtetési infrastruktúrát. Ezen a**.
> lehetőségen belül a
> Standard

### üzembe helyezések tokenenkénti díjat számítanak fel, míg a

**Provisioned** üzembe helyezések
átviteli kapacitást foglalnak le. A Global, Data Zone és földrajzi alapú lehetőségek befolyásolják, **hol történik a következtetés feldolgozása. Ehhez a gyakorlathoz általában nincs szükség lefoglalt kapacitásra.** A felügyelt számítás külön lehetőség a dedikált számítást igénylő modellekhez. **Lásd az** üzembehelyezési típusok összehasonlítását.
A
Model router
verziója
GA állapotú, és a támogatott mögöttes modellek közül választ. [Nem helyettesíti az eszközkompatibilitás ellenőrzését vagy az eredmények kiértékelését.](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Ehhez a leckéhez használj egy konkrét üzembe helyezést, így könnyebb értelmezni az összehasonlításokat.**, Korábban GitHub Models-t használtál? Így válthatsz `2025-11-18`A szolgáltatás kivezetésének dátuma
2026. július 30.,
beleértve a következtetési API-t is. Hozz létre egy Foundry-projektet, helyezz üzembe egy

> [!NOTE]
> **modellt, cseréld le a végpontot, és a régi modellhozzáférési tokent váltsd fel Entra ID-.** hitelesítéssel. Távolítsd el a régi modellhozzáférési titkot a környezetedből.
> **Lásd a**, hivatalos migrációs útmutatót.
> Az alábbiak migrációs összehasonlítást mutatnak,
> nem pedig futtatható, régi példát.
> A teljes [modell-hozzáférési példa](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

betölti a modellt, **hitelesít,**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

meghívja az üzembe helyezett modellt, majd lezárja az ügyfeleit. A projektvégpontok és az erőforrás- [végpontok különböznek: ne fűzz hozzá találomra projektútvonalat egy erőforrás-végponthoz.](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) API-kulcsos alternatíva `.env`A kurzus meglévő példái, amelyek egy erőforrás
végpontját használják, átadhatják az
címen elérhető kulcsot az OpenAI-ügyfélnek.

**Itt ez nem az alapértelmezett megoldás. Ne adj át kulcsot Entra-hitelesítő adatként, és ne feltételezd, hogy egy:** erőforráskulcs hozzáférést biztosít a projekt ügynökkezelési API-jaihoz. `/openai/v1/`
Microsoft Agent Framework `AZURE_INFERENCE_CREDENTIAL` Microsoft Agent Framework
a Microsoft nyílt forráskódú keretrendszere ügynökök és többügynökös munkafolyamatok készítéséhez Pythonban és
.NET-ben. Ehhez a leckéhez ez a Microsoft által ajánlott, kódalapú kiindulópont.

## A keretrendszer az alkalmazásodban fut; a használata önmagában nem üzemelteti a

[kódodat, és nem őrzi meg az állapotodat.](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
A lecke környezetének beállítása
Használj új környezethez
Python 3.14.11-et;
a kurzus minimumkövetelménye a

### Python 3.12.

A lecke rögzített Agent Framework-csomagjait külön virtuális környezetben tartsd, **ne keverd őket a kurzus gyökérkönyvtárának függőségeivel.** A **könyvtárból** hozz létre és aktiválj virtuális környezetet a
helyi beállítási útmutató
követésével, majd futtasd:

Másold a `17-ai-agents`fájlt ebbe
[a leckekönyvtárba,](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)majd állítsd be a

```bash
python -m pip install -r python/requirements.txt
```

és a [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) értékét a projektvégpontra és az üzembe helyezés `.env` **nevére. Modell-API-kulcsra nincs szükség. A Python-szkriptek pontosan ezt a fájlt töltik be,**, és nem írják felül a már beállított környezeti változókat.
`FOUNDRY_PROJECT_ENDPOINT` A példák rögzítik a `FOUNDRY_MODEL` és
verzióját. Ellenőrizd a
PyPI-csomagot

és a `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` felsőbb szintű tárolót
`python-dotenv==1.2.4`frissítés előtt: a csomagverziók nem mind azonosak.
[Egyetlen ügynök típusos függvényeszközzel](https://pypi.org/project/agent-framework-foundry/1.16.2/)
Futtasd a teljes [Python-példát.](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
A

### függvény egy kis, egyértelműen fiktív oktatási szabályzatot ad vissza. A

dekorátor, a paraméter annotációja és a docstring [ismerteti az eszközt a modellel.](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

a projektedhez csatlakozik a `get_course_policy(topic: str) -> str` segítségével, és kezeli az eszközhívási ciklust.
Ez csak olvasásra szolgáló, rögzített tartalmú eszköz, nem valós iskolai szabályzatokat kínáló szolgáltatás. `@tool` Valós alkalmazásban ellenőrizd az eszköz argumentumait, és az eszközön belül, a modell utasításaitól függetlenül érvényesítsd a bejelentkezett felhasználó
engedélyeit. `FoundryChatClient` A megfelelő .NET-példához telepítsd a
`AzureCliCredential`; `Agent` NET 8 SDK-t vagy újabbat,

majd a
könyvtárból futtasd:
A

Program.cs **.a következőket használja:**, és
`17-ai-agents`, továbbá ugyanazt a lecke

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[projektfájlját](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) tölti be. A `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` projektfájl `DefaultAzureCredential`rögzíti a `.env`.
1.21.0-s verziót, valamint a [A](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) NuGet-csomag `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` magával hozza az Agent Framework alapvető függőségeit. `dotenv.net` 4.2.0.
Munkamenetek, beszélgetések és állapotmegőrzés [A régebbi oktatóanyagok a beszélgetések tárolóját](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
szálnak

### nevezik. A jelenlegi Agent

Framework API-ban ez egy *AgentSession.*. Használd ugyanazt a munkamenetet a fordulók között; különben
előfordulhat, hogy egy folytatólagos üzenetnek nincs kontextusa. **A Python-példa egy munkamenetet hoz létre ezzel:**. , két fordulót futtat,
szerializálja ezzel:

majd visszaállítja ezzel: `agent.create_session()`Futtasd újra a mentett munkamenet folytatásához. A .NET-megfelelője ezzel hoz létre munkamenetet:
, ezzel szerializálja: `session.to_dict()` , majd ezzel állítja vissza: `AgentSession.from_dict()`.
A példák az állapotot a lecke figyelmen kívül hagyott
`CreateSessionAsync()`könyvtárába mentik. Ez `SerializeSessionAsync()` oktatási célú kényelmi megoldás,
`DeserializeSessionAsync()`.

nem többfelhasználós állapotmegőrzési architektúra. `.state` Védd és titkosítsd
az éles környezetben használt tárhelyet, állíts be megőrzési korlátokat, és a beszélgetés folytatása előtt ellenőrizd a felhasználó **bérlői tulajdonjogát. Egy helyi munkamenet hivatkozhat a kiszolgálóoldali előzményekre; a hivatkozás mentése**. nem jelent független biztonsági mentést a szolgáltatás adatairól.
Lásd a/munkamenetek tárolására vonatkozó útmutatót.
MCP és üzemeltetett eszközök
Az
opcionális eszközöket bemutató példa [két különböző lehetőséget mutat be:](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### A

code interpreter [Python-kódot hajt végre a szolgáltatás által kezelt környezetben, nem a](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) laptopodon. Statisztikákat számíthat vagy diagramot készíthet, és külön eszközdíjai vannak.

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**A példa a** Model Context Protocolt
(MCP) használja, amely szabványos felületen teszi elérhetővé az eszközöket.
utasítja a Foundryt egy távoli MCP-kiszolgáló meghívására. `FoundryChatClient.get_code_interpreter_tool()`.

**A példa csak a következőt engedélyezi: (a nyilvános Microsoft Learn-kiszolgálón)** és kifejezetten engedélyezi ennek a csak olvasásra szolgáló keresésnek az automatikus végrehajtását. Nem ad
`FoundryChatClient.get_mcp_tool()` hozzáférést tetszőleges eszközökhöz vagy privát adatokhoz. A távoli MCP-kiszolgálót továbbra is valakinek kell üzemeltetnie: az üzemeltetett
eszköz-végrehajtás `microsoft_docs_search` nem jelenti azt, hogy a Foundry minden
külső MCP-kiszolgálót üzemeltet.
Mellékhatással járó eszközök esetén kérj jóváhagyást, és végrehajtás előtt valósítsd meg a jóváhagyási oda-vissza folyamatot. Megbízhatatlan MCP-kiszolgálónál soha ne használj általános automatikus jóváhagyást.
Lásd az *üzemeltetett MCP-eszközöket.* Többügynökös munkafolyamatok
A jelenlegi Python-koordinációs építőkockák a

és a
az
csomagban találhatók. [A szekvenciális feldolgozás egy folyamat mentén továbbítja a kontextust; a párhuzamos feldolgozás szétosztja a feladatot.](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-agent workflows

Current Python orchestration builders are `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` and `GroupChatBuilder` in `agent_framework.orchestrations`.
Sequential processing passes context along a pipeline; concurrent processing fans
a munka befejezése; az átadás átadja az irányítást; a csoportos csevegés közös megbeszélést koordinál.
Lásd a [szekvenciális munkafolyamatot bemutató oktatóanyagot](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
mielőtt összetettebb mintákat adna hozzá.

A teljes [üzleti értekezletre vonatkozó példa](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) szekvenciális
munkafolyamatot használ: először az oktatási, majd a mérnöki vezető, végül az elnök következik. Minden résztvevő látja a
korábbi megbeszélést, az elnök pedig összefoglalja a megoldatlan kérdéseket ahelyett, hogy
úgy tenne, mintha jóváhagytak volna egy üzleti döntést.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-megfigyelhetőség

A Python-ügynök és a munkafolyamat a következőt hívja meg: `configure_otel_providers()`. A nyomkövetések
helyi vizsgálatához állítsa be a `ENABLE_CONSOLE_EXPORTERS=true` lecke során `.env`értéket. Gyűjtő használatához
állítsa be `OTEL_EXPORTER_OTLP_ENDPOINT` és a megfelelő exportáló hitelesítését.
Hagyja letiltva az érzékeny tartalom rögzítését: a promptok, a tanulói adatok és az eszközök eredményei
személyes adatokat tartalmazhatnak.

Az Application Insights Foundry-projekthez való csatlakoztatása **nem** műszerezi automatikusan a
helyi alkalmazását. Állítsa be az alkalmazás exportálóját, hogy elküldje a
nyomkövetéseit, és használja a Foundry nyomkövetés/kiértékelését az eszközválasztások, a hibák, a késleltetés,
a költségek és a válaszok minőségének vizsgálatához. Kövesse a [Python- és .NET-megfigyelhetőségi útmutatót](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
az ügynökök létrehozására, üzembe helyezésére és működtetésére szolgáló felügyelt platform. Egy **prompt
ügynök** verziózott definíciót tárol ((modellt, utasításokat és eszközöket)) a Foundryban.
Egy **üzemeltetett ügynök** a saját kódját csomagolja a Foundry által felügyelt infrastruktúrán való futtatáshoz.
Egy **ideiglenes ügynök**, például az Agent Framework-példánk, a definícióját
az alkalmazásában tartja, miközben a Foundry-projekt Responses API-ját hívja meg.

Válasszon felügyelt promptügynököt, ha elegendő egy modell, utasítások és felügyelt eszközök használata.
Akkor válassza a saját Agent Framework-folyamatát, ha egyedi alkalmazáslogikára, helyi eszközökre vagy a tárhely feletti irányításra van szüksége.
Ezek az utak közösen használhatják a modelleket és a szolgáltatásoldali eszközöket;
nem egymással versengő SDK-król van szó.

### Ügynök létrehozása egy projektben

A Foundry portálon nyissa meg a projektet, majd annak **Ügynökök** oldalát, hozzon létre egy prompt
ügynököt, válassza ki az üzembe helyezést, adjon hozzá utasításokat, majd próbálja ki a játszótéren.
Csak a szükséges eszközöket és kapcsolatokat adja hozzá. A portál feliratai változhatnak; a
[promptügynökök gyorsútmutatója](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
tartalmazza az aktuális lépéseket.

Az SDK-val végrehajtható megfelelője:

```bash
python python/managed_agent.py
```

A [teljes példa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) a következőt használja: `AIProjectClient`,
`PromptAgentDefinition` és `project.agents.create_version()`. Létrehoz egy
egyedi nevű oktatóügynököt, kifejezetten az új verzióra irányítja a Responses-végpontját, két fordulót futtat, majd törli a beszélgetését, a válaszait és az ideiglenes ügynököt.
Ezután törli a beszélgetést, a válaszokat és az ideiglenes ügynököt. Nem helyezi üzembe a helyi függvényeszközt:
a helyi kódnak a hívóban kell maradnia, vagy külön kell üzemeltetni.
A helyi kódnak a hívóban kell maradnia, vagy külön kell üzemeltetni.

### Üzenetek és a végrehajtás életciklusa

Az **új ügynökökhöz**, hozzon létre egy ügynökverziót, egy **beszélgetést**, és küldjön be
bemenetet a **Responses**. segítségével. A beszélgetés üzeneteket és más elemeket tárol, például
eszközhívásokat/és eredményeket; a válasz egy végrehajtást és annak kimenetét jelenti. Az utólagos üzenetváltáshoz használja újra a
beszélgetésazonosítót. Az a válasz, amely helyi eszközt vagy jóváhagyást igényel, nem
tekinthető befejezettnek, amíg a hívó meg nem adja a kért eredményt vagy jóváhagyást.

Továbbra is találkozhat a **szálakkal, üzenetekkel és futtatásokkal** a *Foundry (klasszikus változatában:)*:
hozzon létre egy szálat, adjon hozzá felhasználói üzenetet, indítson futtatást, kezelje a szükséges műveleteket, és
a befejezés ellenőrzése/előtt vizsgálja meg, hogy történt-e hiba. Ne keverje ezeket az
SDK-objektumokat vagy életciklus-hívásokat az aktuális beszélgetések/és a Responses-példák elemeivel.
Az új fejlesztésekhez itt a
[projekt Responses API-jának gyorsútmutatóját](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### használja.

A következők a jelenlegi dokumentációban GA állapotú eszközútvonalak, kivéve, ha kifejezetten
előzetes verzióként vannak megjelölve. Ellenőrizze az egyes
eszközök modell- és/régiókövetelményeit, valamint a kapcsolatok engedélyeit; attól, hogy a szolgáltatás GA állapotú,
még nem lesz minden kapcsolódó funkció GA állapotú.

| Eszköz | Rendeltetés és rendelkezésre állási korlátozás |
| --- | --- |
| [Fájlkeresés](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Feltöltött fájlokból kér le adatokat./vektortárak; kezelje a feltöltési engedélyeket és a tárolási költségeket. |
| [Kódértelmező](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Python-kódot hajt végre felügyelt környezetben; további díjak merülhetnek fel. |
| [Megalapozás a Bing Search segítségével](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | A válaszokat nyilvános webes információkra alapozza, és megőrzi az idézeteket. A Bing Custom Search **(előzetes verzió)** állapotú, és itt nincs használatban. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Kapcsolt keresési indexből kér le adatokat; a keresési erőforrás és az adatokhoz való hozzáférési engedélyek továbbra is az Ön felelősségi körébe tartoznak. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Műveleteket tesz elérhetővé egy támogatott OpenAPI-specifikációból; állítsa be a hitelesítést, és korlátozza a műveleteket. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Távoli eszközkiszolgálókhoz csatlakozik kifejezett engedélyezési listákkal és jóváhagyási szabályzatokkal. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Dokumentált, üzenetsor-alapú eszközön vagy MCP-kiszolgálón keresztül csatlakozik az üzemeltetett üzleti logikához; a függvényt külön kell üzembe helyezni és biztonságossá tenni. |

[Az A2A-eszköztípus `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
az 1.0-s protokollt támogatja, és GA állapotú. A régebbi `a2a_preview` integráció továbbra is
**(előzetes verziójú)**. Egy másik ügynök csatlakoztatása egy végponton keresztül delegálja a munkát; ez
nem biztosít ugyanolyan végrehajtási szemantikát, mint egy folyamaton belüli szekvenciális munkafolyamat.
A lecke többügynökös gyakorlatát hagyja az Agent Frameworkben, ahelyett, hogy
klasszikus, csatlakoztatott ügynökökre vonatkozó példákat másolna az új SDK-ba.

### Identitás, biztonság és kiértékelés

Használjon Entra ID-t, megfelelően korlátozott szerepköröket és felügyelt identitásokat a számítási feladatokhoz. Az ügynök meghívására jogosult hívó
nem kap automatikusan engedélyt az ügynök által használt további adatok elérésére.
Tudatosan állítsa be az eszközkapcsolatok identitásait és az adatokhoz való hozzáférést.

A Foundry tartalombiztonsági vezérlőket, nyomkövetést és/kiértékelési képességeket biztosít.
Ne csak a gördülékeny válaszokat értékelje, hanem a feladat sikerességét, a megalapozottságot, a nem megfelelő információközlést, az eszközválasztást és a
hibákból való helyreállítást is. A tartalomszűrők nem helyettesítik az eszközök
engedélyezését vagy az emberi ellenőrzést.

Az Agent Framework a következőn keresztül integrálódik ezzel a szolgáltatással: `FoundryChatClient` és annak
felügyelt ügynökintegrációi. Ha saját munkafolyamatához felügyelt végpontra van szüksége,
kövesse a [Foundry üzemeltetett ügynökeiről szóló útmutatót](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ne feltételezze, hogy egy promptügynök-definíció létrehozása feltölti a Python- vagy .NET-kódot.

## Más keretrendszerek, amelyekkel találkozhat

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** állapotkezelést biztosít
állapotot kezelő gráfokat, tartós végrehajtást és emberi beavatkozással járó vezérlést. Ez a gráfalapú
lehetőség, amelyet a lecke korábbi, elavult LangChain-végrehajtó oktatóanyaga helyett érdemes megismerni.
A megfelelő modellintegráción keresztül képes meghívni a Foundry Modelst.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** ügynököket,
eszközöket és átadásokat biztosít. Használhat kompatibilis Foundry Models-végpontokat, de
ellenőriznie kell a kiválasztott modell API-támogatását, és külön kell beállítania a nyomkövetést ahelyett, hogy
azt feltételezné, hogy minden OpenAI által üzemeltetett képesség elérhető egy másik végponton.

## Felelős MI: az emberek maradjanak irányítási helyzetben

- **Ember általi jóváhagyás**: szükséges üzenetek küldése,
  rekordok módosítása, pénzköltés vagy tanács közzététele előtt. A jóváhagyást kódban kényszerítse ki,
  ne csak a rendszerpromptban.
- **Eszközengedélyek**: kezdjen csak olvasási hozzáféréssel, engedélyezze listán az eszközöket és a műveleteket, ellenőrizze az
  argumentumokat, és alkalmazza a legkisebb jogosultság elvét. A titkokat tartsa távol a promptoktól és az eszközök kimenetétől.
- **Promptinjektálás**: a dokumentumok, weboldalak és MCP-eredmények nem megbízható adatok.
  Hagyja figyelmen kívül a titkok felfedésére, a szabályzat módosítására vagy nem kapcsolódó
  eszközök meghívására irányuló, beágyazott utasításokat. Tesztelje ezeket a támadásokat, és korlátozza a hatásukat akkor is, ha a modellt sikerül megtéveszteni.
- **Kiértékelés**: állítson össze egy kis, valósághű és támadó jellegű feladatokból álló készletet, vizsgálja meg a nyomkövetéseket,
  mérje a sikeres eredményeket, és határozzon meg idő- és/eszközhívási/költségkorlátokat. Értékelje újra, ha
  modellt, promptot, eszközt vagy keretrendszer-verziót módosít.

## Feladat

Készítsen olyan alkalmazást, amely egy oktatási startup különböző részlegei közötti üzleti értekezletet szimulál.
Kezdje a [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) fájllal és a Foundry-modell üzembe helyezésével.

1. Mutasson be egy termékötletet. Adjon eltérő prioritásokat az oktatási, mérnöki és pénzügyi részlegnek.
2. Használja az Agent Framework szekvenciális összehangolását, hogy minden részleg hasznos
   pontosító kérdéseket tegyen fel. Az elnök őrizze meg az eltérő véleményeket, és sorolja fel a megválaszolatlan kérdéseket.
3. Adjon hozzá egy csak olvasásra jogosult, típusos függvényeszközt, például egy kitalált kurzusszabályzat lekérdezésére.
   Mentsen és folytasson egy beszélgetést, majd vizsgálja meg annak nyomkövetését.
4. Értékeljen legalább három ajánlatot, beleértve egy irreális költségvetést és egy olyan kérést,
   amely érzékeny tanulói adatokat érint. A döntések maradjanak tanácsadó jellegűek: az ügynökök nem
   engedélyezhetnek kiadásokat, és nem léphetnek kapcsolatba a tanulókkal.

**Kihívás:** üzemeltesse be az értekezlet munkafolyamatát Foundry által üzemeltetett ügynökként a
fenti üzemeltetési útmutató használatával, vagy hozzon létre egy felügyelt promptügynököt, amely összefoglalja az értekezletet.
Dokumentálja, hogy melyik kód fut az alkalmazásában, és melyik a Foundryban. Távolítsa el
a tesztügynököket, a tárolt beszélgetéseket és a már nem használt, díjköteles erőforrásokat, amikor végzett.

## Fontos tanulságok

- Az ügynök modellből, állapotból és eszközökből áll, amelyeket az alkalmazás engedélyei korlátoznak.
- Kezdje egy Agent Framework-ügynökkel és az Entra ID-val; csak szükség esetén vezessen be munkafolyamatokat.
- A Foundry Models biztosítja a modellek üzembe helyezéseit; a Foundry Agent Service felügyelt ügynökképességeket ad hozzá.
- Tudatosan őrizze meg az állapotot, figyelje az eszközhívásokat, és értékelje a minőséget és a biztonságot is.
- Az új Foundry-ügynökökhöz/a jelenlegi conversations és Responses API-kat részesítse előnyben.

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