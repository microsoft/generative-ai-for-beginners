[![MI-ügynökökről szóló lecke videója (a 2026. decemberi frissítés előtt készült)](../../../translated_images/hu/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# MI-ügynökök készítése

## Bevezetés

Az MI-ügynökök egy nyelvi modellt eszközökkel és beszélgetési állapottal kombinálnak. Ahelyett, hogy csupán
javasolná a teendőket, az ügynök kiválaszthat egy elérhető eszközt, megvizsgálhatja az eredményét, majd
eldöntheti, mi legyen a következő lépés. Fejlesztőként Ön határozza meg, milyen műveleteket végezhet.

Ez a lecke három egymást kiegészítő építőelemet mutat be a Microsoft platformján:

- **Microsoft Agent Framework**: ügynökök írásához és vezényléséhez Pythonban vagy .NET-ben.
- **Foundry Agent Service**: felügyelt szolgáltatás használatához ügynökdefiníciókhoz, beszélgetésekhez és eszközökhöz.
- **Microsoft Foundry Models**: az ügynökök által meghívott modellek felfedezéséhez és üzembe helyezéséhez.

Az eredeti videó korábbi keretrendszereket mutat be. A jelenlegi megvalósításhoz kövesse az alábbi
példákat. A termék- és csomaginformációk ellenőrzésének dátuma: **2026. december 4.**.

## Tanulási célok

A lecke elvégzése után képes lesz:

- elmagyarázni az ügynök **LLM + állapot + eszközök** definícióját.
- Agent Framework-ügynököt készíteni típusos függvényeszközzel és Microsoft Entra ID-hitelesítéssel.
- Megőrizni a beszélgetés állapotát, és több ügynököt összehangolni.
- Választani a saját ügynökalkalmazás futtatása és a Foundry Agent Service használata között.
- Kiértékelni az ügynök viselkedését, valamint jogosultságokkal és emberi jóváhagyással védeni az eszközöket.

## Mik azok az MI-ügynökök?

**Az MI-ügynökök lehetővé teszik a nagy nyelvi modellek ((LLM-ek)) számára, hogy feladatokat hajtsanak végre azáltal, hogy hozzáférést kapnak
az állapothoz és az eszközökhöz.**

![Az ügynök egy nyelvi modellt, beszélgetési állapotot és eszközöket egyesít, hogy végrehajtsa a felhasználó kérését.](../../../translated_images/hu/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Nagy nyelvi modell** – A modell értelmezi a kérést, és javaslatot tesz a következő műveletre.
A Foundry katalógusában például a következő modellek találhatók: `gpt-5-mini` (verziójú `2025-08-07`),
`gpt-5.4-mini` (verziójú `2026-03-17`) és `Llama-3.3-70B-Instruct`. Ezek
általánosan elérhetők ((GA)) az ellenőrzött
[modell-életciklustáblázat szerint](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
A GA-státusz nem jelenti azt, hogy a modell minden régióban elérhető, vagy minden eszközzel kompatibilis. Ez a lecke
a kurzus alapértelmezett modelljét használja: `gpt-5-mini`, amelyet az Ön által választott néven helyez üzembe.

**Állapot** – A beszélgetési előzmények, az eszközök eredményei és az alkalmazás adatai biztosítanak kontextust
a következő fordulóhoz. Az állapot nem azonos a modell betanításával, és
a folyamat újraindítását követően nem marad fenn automatikusan.

**Eszközök** – A függvények, keresőszolgáltatások, API-k és más ügynökök konkrét feladatokat végeznek el.
A modell eszközhívást kér; az alkalmazás vagy a szolgáltatás végrehajtja azt.
Ha eszközt ad a modellnek, azzal nem jogosítja fel arra, hogy megkerülje az alkalmazás hozzáférés-vezérlési szabályait.

## Mikor használjunk ügynököket?

Az ügynökök akkor hasznosak, ha a következő lépés a feladat során felfedezett információktól függ.
Egy oktatási asszisztens lekérheti a kurzus útmutatóját, ellenőrizheti az óra előfeltételeit, és
pontosító kérdést tehet fel a tanulónak. Egy támogatási ügynök diagnosztizálhat egy problémát, és
jóváhagyásra előkészíthet egy jegyet egy munkatárs számára.

Rögzített számításhoz vagy kiszámítható műveletsorozathoz használjon hagyományos kódot. Ha csak dokumentumokkal megalapozott válaszra van szüksége, használjon keresést és egyetlen
modellhívást. A több ügynök nagyobb késleltetést és költséget, valamint több hibalehetőséget jelent: kezdjen eggyel, és csak akkor adjon hozzá továbbiakat, ha annak egyértelmű oka van.
Az ügynökök számának növelése csak indokolt esetben éri meg.

| Igény | Javasolt kiindulópont | Amit Ön üzemeltet |
| --- | --- | --- |
| Egyéni Python-/vagy .NET-logika, explicit munkafolyamatok és helyi eszközök | Microsoft Agent Framework | Az alkalmazás, a tárhely, az állapottároló és a telemetria |
| Felügyelt ügynökdefiníciók, szolgáltatásoldali eszközök és beszélgetések | Foundry Agent Service | Az ügynök konfigurációja, hozzáférése, kiértékelései és kapcsolt erőforrásai; az ügynökszolgáltatást a Foundry üzemelteti |
| Meglévő gráfalapú alkalmazás vagy más ökoszisztéma | Más keretrendszerek, például a LangGraph | Az alkalmazás és a keretrendszer-integrációk; a Foundry ettől még biztosíthat modelleket |

Ezek a lehetőségek nem zárják ki egymást. Az Agent Framework meghívhatja a Foundry Agent Service-t,
az Agent Framework-kód pedig Foundry által üzemeltetett ügynökként csomagolható.

## Microsoft Foundry Models

[A Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
a Microsoft, az OpenAI és más szolgáltatók modelljeinek katalógusát kínálja. A modell
adatlapján ellenőrizze a licencet, az életciklust, a támogatott API-kat, az eszközhívást, a régiókat és az árakat.
Ne feltételezze, hogy a modell nevének megváltoztatása megőrzi az ügynök viselkedését.

### Modell üzembe helyezése és hitelesítés

1. Kövesse a [kurzus szolgáltatójának beállítási útmutatóját](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   és a [Foundry-erőforrás gyorsútmutatóját](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Foundry-erőforrás és projekt létrehozásához az Azure-előfizetésében.
2. A [Foundry-katalógusban](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   válassza ki a `gpt-5-mini` modellt, és helyezze üzembe az elérhető **Global Standard** üzembehelyezési típussal.
   Jegyezze fel az **üzembe helyezés nevét,**, ne csak a katalógusbeli modellazonosítót.
3. Másolja ki a **projektvégpontot** a projekt üdvözlő/áttekintő oldaláról. A formátuma például a következő:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Kérje meg a rendszergazdát, hogy adja meg Önnek a **Foundry-felhasználó** szerepkört (korábbi nevén **Azure AI-felhasználó**) a megfelelő Foundry-hatókörben
   modellek és ügynökök meghívásához. Az erőforrások vagy üzembe helyezések létrehozásához további
   jogosultságok szükségesek; lásd a [gyorsútmutató előfeltételeit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Telepítse az [Azure CLI-t,](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   futtassa a `az login`parancsot, majd válassza ki a kívánt előfizetést a `az account set --subscription <subscription-id>`.
   A példák helyben a következőt használják: `AzureCliCredential` Azure-ban inkább gondosan
   konfigurált felügyelt identitást használjon a fejlesztő CLI-munkamenete helyett.

> [!IMPORTANT]
> A Foundry egyszerű módot kínál a modellek kipróbálására, **de nem garantálja az ingyenes következtetést**.
> A példák futtatása előtt ellenőrizze a próbaidőszakra való jogosultságot, az előfizetés számlázását, a modell- és eszközdíjakat, valamint a kvótákat.
> Állítson be költségkeretet, és törölje a már nem szükséges erőforrásokat.

### Az üzembe helyezési lehetőségek megértése

**A kiszolgáló nélküli API** esetén a következtetési infrastruktúrát a Microsoft üzemelteti. Ezen
a lehetőségen belül a **Standard** üzembe helyezések tokenenkénti díjat számítanak fel, míg a **Provisioned** üzembe helyezések
átviteli kapacitást foglalnak le. A Global, Data Zone és földrajzi alapú lehetőségek befolyásolják,
hogy hol történik a következtetés. Ehhez a gyakorlathoz általában nincs szükség lefoglalt kapacitásra.
A felügyelt számítás külön lehetőség az olyan modellekhez, amelyek dedikált számítási kapacitást igényelnek.
Lásd az [üzembehelyezési típusok összehasonlítását](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**A modellrouter**, verziója `2025-11-18`, amely GA-státuszú, a támogatott mögöttes
modellek közül választ. Nem helyettesíti az eszközkompatibilitás ellenőrzését vagy az eredmények kiértékelését.
Ehhez a leckéhez használjon konkrét üzembe helyezést, hogy az összehasonlításokat könnyebb legyen értelmezni.

> [!NOTE]
> **Korábban a GitHub Models szolgáltatást használta? Így válthat.** A szolgáltatás 2026. július
> **30-án**, megszűnt, a következtetési API-val együtt. Hozzon létre egy Foundry-projektet, helyezzen üzembe egy
> modellt, cserélje le a végpontot, és váltsa fel a régi modellhozzáférési tokent Entra ID-
> hitelesítéssel. Távolítsa el a régi modellhozzáférési titkot a környezetéből.
> Lásd a [hivatalos migrációs útmutatót](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Az alábbi összehasonlítás az átállást mutatja be, **nem végrehajtható, régi példát**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

A teljes [modellhozzáférési példa](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) betölti a konfigurációt, `.env`hitelesít,
meghívja az üzembe helyezett modellt, majd bezárja az ügyfeleket. A projektvégpont és az erőforrás-végpont különbözik: ne fűzzön találomra projektútvonalat egy erőforrás-végponthoz.
Ellenőrizze a végpont típusát.

**API-kulcsos alternatíva::** az erőforrás végpontját használó meglévő kurzuspéldák átadhatnak egy kulcsot a `/openai/v1/`
végpontból a `AZURE_INFERENCE_CREDENTIAL` OpenAI-ügyfélnek.
Ez itt nem az alapértelmezett megoldás. Ne adjon át kulcsot Entra-hitelesítő adatként, és ne feltételezze, hogy egy
erőforráskulcs hozzáférést ad a projekt ügynökkezelési API-jaihoz.

## Microsoft Agent Framework

[A Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
a Microsoft nyílt forráskódú keretrendszere Pythonban és
.NET-ben megvalósított ügynökökhöz és többügynökös munkafolyamatokhoz. Ehhez a leckéhez ez a Microsoft által ajánlott, kódközpontú kiindulópont.
A keretrendszer az alkalmazásában fut; a használata nem jelenti automatikusan a
kód üzemeltetését vagy az állapot tartós tárolását.

### A lecke környezetének beállítása

Új környezethez használjon **Python 3.14.11-et;** a kurzus minimális verziója **a Python 3.12.** Ez a kurzus minimális verziója.
A lecke rögzített Agent Framework-csomagjait külön virtuális
környezetben tartsa, és ne keverje őket a kurzus gyökérkönyvtárának függőségeivel.

A `17-ai-agents`könyvtárból hozzon létre és aktiváljon egy virtuális környezetet a
[helyi beállítási útmutató](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)szerint, majd futtassa a következő parancsot:

```bash
python -m pip install -r python/requirements.txt
```

Másolja a [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) fájlt a `.env` **leckekönyvtárba**, majd állítsa be a
`FOUNDRY_PROJECT_ENDPOINT` és a `FOUNDRY_MODEL` változót a projektvégpontra és az üzembe helyezés
nevére. Nincs szükség modell-API-kulcsra. A Python-szkriptek pontosan ezt a fájlt töltik be,
és nem írják felül a már beállított környezeti változókat.

A példák rögzített verzióként használják a `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` és a
`python-dotenv==1.2.4`csomagot. Frissítés előtt ellenőrizze a
[PyPI-csomagot](https://pypi.org/project/agent-framework-foundry/1.16.2/)
és a [forráskódtárat](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
is: a csomagverziók nem mind azonosak.

### Egyetlen ügynök típusos függvényeszközzel

Futtassa a teljes [Python-példát](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

A `get_course_policy(topic: str) -> str` függvény egy rövid, egyértelműen fiktív oktatási szabályzatot ad vissza. A
dekorátor, a paraméter annotációja és a docstring `@tool` ismerteti az eszközt a modellel.
A `FoundryChatClient` a projektjéhez csatlakozik a
`AzureCliCredential`; `Agent` kezeli az eszközhívási ciklust.

Ez csak olvasható eszköz, rögzített tartalommal; nem élő iskolai szabályzati szolgáltatás.
Valódi alkalmazásban ellenőrizze az eszköz argumentumait, és érvényesítse a bejelentkezett felhasználó
jogosultságait az eszközön belül, a modell utasításaitól függetlenül.

Az ezzel egyenértékű .NET-példához telepítse a **.NET 8 SDK-t vagy újabbat,**, majd a
`17-ai-agents`könyvtárból futtassa a következőt:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[A Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) a `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` és a `DefaultAzureCredential`csomagot használja, és ugyanazt a lecke `.env`.
A [projektfájl](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) a következő verziókat rögzíti: `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0, valamint `dotenv.net` 4.2.0.
A [NuGet-csomag](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
tartalmazza az Agent Framework alapvető függőségeit.

### Szálak, munkamenetek és tartós tárolás

A régebbi útmutatók a beszélgetés tárolóját *szálnak*. nevezik. Az Agent
Framework jelenlegi API-jában ez az **AgentSession.**. Használja újra ugyanazt a munkamenetet a fordulók között, különben
a folytatólagos kérdéshez hiányozhat a kontextus.

A Python-példa munkamenetet hoz létre a `agent.create_session()`segítségével, két fordulót futtat,
szerializálja a `session.to_dict()` segítségével, majd a `AgentSession.from_dict()`.
segítségével visszaállítja. Futtassa újra a mentett munkamenet folytatásához. A .NET-megfelelője a
`CreateSessionAsync()`segítségével hoz létre munkamenetet, a `SerializeSessionAsync()` segítségével szerializálja, majd a
`DeserializeSessionAsync()`.

segítségével állítja vissza. `.state` A példák a lecke kizárásra beállított
könyvtárába mentik az állapotot. Ez **oktatási célú egyszerűsítés,**. nem többfelhasználós, tartós tárolási megoldás.
Védje és titkosítsa az éles környezetben használt tárolót, állítson be megőrzési korlátokat, és ellenőrizze a felhasználó/bérlőjéhez való tartozást, mielőtt
folytatná a beszélgetést. Egy helyi munkamenet hivatkozhat szerveroldali előzményekre; a hivatkozás mentése
nem jelent önálló biztonsági másolatot a szolgáltatás adatairól.
Lásd a [munkamenetek tárolásáról szóló útmutatót](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP és üzemeltetett eszközök

A [nem kötelező eszközöket bemutató példa](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) két különböző lehetőséget szemléltet:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**A kódértelmező** Python-kódot futtat a szolgáltatás által felügyelt környezetben, nem az Ön
számítógépén. Statisztikákat számíthat vagy diagramot készíthet vele, és külön eszközdíjak vonatkoznak rá.
A példa a `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol ((MCP))** szabványos felületen teszi elérhetővé az eszközöket.
`FoundryChatClient.get_mcp_tool()` utasítja a Foundryt egy távoli MCP-kiszolgáló meghívására.
A példa csak a `microsoft_docs_search` nyilvános Microsoft Learn-kiszolgálón elérhető eszközöket engedélyezi,
és kifejezetten engedélyezi ennek a csak olvasható keresőeszköznek az automatikus végrehajtását. Nem
engedélyezi tetszőleges eszközök vagy bizalmas adatok elérését. A távoli MCP-kiszolgáló működtetéséről továbbra is
valakinek gondoskodnia kell: az üzemeltetett *eszközvégrehajtás* nem jelenti azt, hogy a Foundry minden külső
MCP-kiszolgálót üzemeltet.

Mellékhatással járó eszközöknél kérjen jóváhagyást, és a végrehajtás előtt valósítsa meg a jóváhagyási folyamat teljes körét.
Nem megbízható MCP-kiszolgálónál soha ne használjon általános, automatikus jóváhagyást.
Lásd az [üzemeltetett MCP-eszközökről szóló útmutatót](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Többügynökös munkafolyamatok

A jelenlegi Python-vezénylési építők a következők: `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` és `GroupChatBuilder` az `agent_framework.orchestrations`.
A szekvenciális feldolgozás végigadja a kontextust a folyamaton; a párhuzamos feldolgozás több részfeladatra osztja a munkát; az átadás átviszi a vezérlést; a csoportos csevegés pedig közös megbeszélést hangol össze.
A
Tekintse meg a [szekvenciális munkafolyamatot bemutató útmutatót](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
mielőtt összetettebb mintákat adna hozzá.

A teljes [üzleti megbeszélésre vonatkozó példa](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) szekvenciális
munkafolyamatot használ: először az oktatásért felelős vezető, majd a mérnöki vezető, végül az elnök következik. Minden résztvevő látja a
korábbi megbeszélést, az elnök pedig összefoglalja a megválaszolatlan kérdéseket ahelyett, hogy
úgy tenne, mintha jóváhagytak volna egy üzleti döntést.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-megfigyelhetőség

A Python-ügynök és a munkafolyamat meghívja a `configure_otel_providers()`függvényt. A nyomkövetések
helyi vizsgálatához állítsa be a következőt: `ENABLE_CONSOLE_EXPORTERS=true` a leckében `.env`. Adatgyűjtő használatához
konfigurálja a következőt: `OTEL_EXPORTER_OTLP_ENDPOINT` és a megfelelő exportáló hitelesítését.
Hagyja letiltva az érzékeny tartalom rögzítését: a promptok, a tanulói adatok és az eszközök eredményei
személyes adatokat tartalmazhatnak.

Az Application Insights Foundry-projekthez való csatlakoztatása **nem** műszerezi automatikusan a
helyi alkalmazást. Állítsa be az alkalmazás exportálóját, hogy elküldje a
nyomkövetéseit, az eszközválasztások, a hibák, a késleltetés, a költség és a válaszok minőségének vizsgálatához pedig használja a Foundry nyomkövetési/kiértékelését
Kövesse a [Python- és .NET-megfigyelhetőségi útmutatót](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
az ügynökök létrehozására, üzembe helyezésére és működtetésére szolgáló felügyelt platform. A **promptalapú
ügynök** verziózott definíciót tárol (a modellről, az utasításokról és az eszközökről) a Foundryban.
A **üzemeltetett ügynök** a saját kódját csomagolja be, hogy az a Foundry által felügyelt infrastruktúrán fusson.
Az **ideiglenes ügynök**, – például az Agent Framework-példánk – a definícióját
az alkalmazásban tartja, miközben meghívja a Foundry-projekt Responses API-ját.

Akkor válasszon felügyelt promptalapú ügynököt, ha elegendő a modell, az utasítások és a felügyelt eszközök használata.
Akkor válassza a saját Agent Framework-folyamatát, ha egyéni alkalmazáslogikára, helyi eszközökre vagy a tárhely feletti irányításra van szüksége.
Ezek az útvonalak használhatnak közös modelleket és szolgáltatásoldali eszközöket;
nem egymással versengő SDK-król van szó.

### Ügynök létrehozása egy projektben

A Foundry portálon nyissa meg a projektet, majd annak **Ügynökök** lapját, hozzon létre egy promptalapú
ügynököt, válassza ki az üzembe helyezést, adja meg az utasításokat, és próbálja ki a játszótéren.
Csak a szükséges eszközöket és kapcsolatokat adja hozzá. A portál feliratai változhatnak; az
[promptalapú ügynökök gyorsútmutatója](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
tartalmazza az aktuális lépéseket.

Az SDK megfelelője:

```bash
python python/managed_agent.py
```

A [teljes példa](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) a következőket használja: `AIProjectClient`,
`PromptAgentDefinition` és `project.agents.create_version()`. Létrehoz egy
egyedi nevű oktatási ügynököt, kifejezetten az új verzióhoz irányítja a Responses-végpontját, két fordulót futtat, majd törli a beszélgetést, a válaszokat és az ideiglenes ügynököt.
Ezt követően. A helyi függvényeszközt nem helyezi üzembe:
a helyi kódnak a hívóban kell maradnia, vagy külön kell üzemeltetni.
A helyi kódnak a hívóban kell maradnia, vagy külön kell üzemeltetni.

### Üzenetek és a végrehajtás életciklusa

Az **új ügynökök**, esetében hozzon létre egy ügynökverziót, hozzon létre egy **beszélgetést**, és küldjön be
bemenetet a **Responses**. A beszélgetés üzeneteket és más elemeket tárol, többek között
eszközhívásokat/és eredményeket; a válasz egy végrehajtást és annak kimenetét jelöli. Egy további fordulóhoz használja újra a
beszélgetésazonosítót. A helyi eszközt vagy jóváhagyást igénylő válasz mindaddig nem
teljes, amíg a hívó meg nem adja a kért eredményt vagy jóváhagyást.

A **szálakkal, üzenetekkel és futtatásokkal** is találkozhat a *Foundry (klasszikus)*:
rendszerében: hozzon létre egy szálat, adjon hozzá egy felhasználói üzenetet, indítson futtatást, kezelje a szükséges műveleteket, és
ellenőrizze a befejezést vagy a/hibát, mielőtt elolvasná az asszisztens üzeneteit. Ne keverje ezeket az
SDK-objektumokat vagy életciklus-hívásokat az új/beszélgetés- és Responses-példákkal.
Az új fejlesztésekhez itt a
[projekt Responses API-jának gyorsútmutatóját](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Beépített eszközök és kapcsolatok

Az alábbiakban az aktuális dokumentációban ismertetett, általánosan elérhető eszközhasználati lehetőségek szerepelnek, kivéve ahol kifejezetten
előzetes verzióként van megjelölve. Ellenőrizze az egyes eszközök
modellre és/régióra vonatkozó követelményeit, valamint a kapcsolati engedélyeket; attól, hogy maga a szolgáltatás általánosan elérhető,
még nem válik minden hozzá kapcsolódó funkció általánosan elérhetővé.

| Eszköz | Rendeltetés és elérhetőségi korlátozások |
| --- | --- |
| [Fájlkeresés](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Feltöltött fájlokból kereshet/vektortárakban; kezelje a feltöltési engedélyeket és a tárolási költségeket. |
| [Kódértelmező](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Python-kód futtatása felügyelt környezetben; további díjak merülnek fel. |
| [Megalapozás Bing Search használatával](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | A válaszokat nyilvános webes információkra alapozza, és őrizze meg az idézeteket. A Bing Custom Search **(előzetes verzió)** állapotú, és itt nincs használatban. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Keresés csatlakoztatott keresési indexben; a keresési erőforrás és az adatokhoz való hozzáférési engedélyek továbbra is az Ön felelősségi körébe tartoznak. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Tegye elérhetővé egy támogatott OpenAPI-specifikáció műveleteit; állítsa be a hitelesítést, és korlátozza az elérhető műveleteket. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Csatlakozzon távoli eszközkiszolgálókhoz kifejezett engedélyezési listákkal és jóváhagyási szabályzatokkal. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Csatlakoztassa üzemeltetett üzleti logikáját a dokumentált, várólistán alapuló eszközzel vagy egy MCP-kiszolgálóval; a függvényt külön helyezze üzembe, és külön gondoskodjon a biztonságáról. |

[Az A2A eszköztípus `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
az 1.0-s protokollt támogatja, és általánosan elérhető. A régebbi `a2a_preview` integráció továbbra is
**(előzetes verzió)**. Egy másik ügynök csatlakoztatása egy végponti munkavégzést delegál; ez
nem nyújtja ugyanazt a végrehajtási szemantikát, mint egy folyamaton belüli szekvenciális munkafolyamat.
A lecke többügynökös feladatát az Agent Frameworkben valósítsa meg ahelyett, hogy
klasszikus, csatlakoztatottügynök-példákat másolna át az új SDK-ba.

### Identitás, biztonság és kiértékelés

Használjon Entra ID-t, körülhatárolt szerepköröket és felügyelt identitásokat a számítási feladatokhoz. Attól, hogy a hívó jogosult
egy ügynök meghívására, még nem kap automatikusan engedélyt az ügynök által használt háttéradatokhoz való hozzáférésre.
Tudatosan állítsa be az eszközkapcsolatok identitásait és az adatokhoz való hozzáférést.

A Foundry tartalombiztonsági vezérlőket és nyomkövetési/kiértékelési képességeket biztosít.
Értékelje a feladat sikerességét, a megalapozottságot, a nem megfelelő adatok közzétételét, az eszközválasztást és a
hibákból való helyreállítást, ne csak a gördülékeny válaszokat. A tartalomszűrők nem helyettesítik az eszközök engedélyezését vagy az emberi felülvizsgálatot.
Az Agent Framework ezen a szolgáltatáson keresztül integrálódik a

szolgáltatással, valamint annak `FoundryChatClient` felügyelt ügynökintegrációival. Ha saját munkafolyamatához felügyelt végpontra van szüksége,
kövesse a
Foundryban üzemeltetett ügynökökről szóló útmutatót; [ne feltételezze, hogy egy promptalapú ügynök definíciójának létrehozása feltölti a Python- vagy .NET-kódot.](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ne feltételezze, hogy egy promptalapú ügynök definíciójának létrehozása feltölti a Python- vagy .NET-kódot.

## További keretrendszerek, amelyekkel találkozhat

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** állapotkezelést,
tartós végrehajtást és emberi beavatkozással történő vezérlést biztosít. Ez a gráfalapú
lehetőség, amelyet a lecke korábbi, örökölt LangChain-végrehajtót bemutató útmutatója helyett érdemes megismerni.
A megfelelő modellintegráción keresztül képes meghívni a Foundry Modelst.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** ügynököket,
eszközöket és átadásokat biztosít. Használhat kompatibilis Foundry Models-végpontokat, de
ellenőriznie kell a kiválasztott modell API-támogatását, és külön kell beállítania a nyomkövetést; ne
feltételezze, hogy minden OpenAI által üzemeltetett képesség más végpontokon is elérhető.

## Felelős MI: az emberek maradjanak irányítási helyzetben

- **Az emberi jóváhagyás**: kifejezett jóváhagyást követel meg üzenetek küldése,
  nyilvántartások módosítása, pénzköltés vagy tanácsok közzététele előtt. A jóváhagyást a kódban érvényesítse,
  ne csak a rendszerpromptban.
- **Eszközengedélyek**: kezdetben legyenek csak olvasásra jogosítóak; engedélyezzen eszközöket és műveleteket listák alapján, érvényesítse az
  argumentumokat, és alkalmazza a legkisebb jogosultság elvét. A titkokat tartsa távol a promptoktól és az eszközök kimenetétől.
- **Promptinjektálás**: esetén a dokumentumok, weboldalak és MCP-eredmények nem megbízható adatok.
  Hagyja figyelmen kívül a titkok felfedésére, a szabályzat módosítására vagy oda nem tartozó
  eszközök meghívására vonatkozó beágyazott utasításokat. Tesztelje ezeket a támadásokat, és akkor is korlátozza a hatásukat, ha a modellt sikerül megtéveszteni.
- **A kiértékelés során**: állítson össze egy kisebb, valósághű és rosszindulatú feladatokat is tartalmazó készletet, vizsgálja meg a nyomkövetéseket,
  mérje a sikeres eredményeket, és szabjon korlátot az időnek, a/eszközhívásoknak és a/költségeknek. Értékelje újra a rendszert, miután
  megváltoztatott egy modellt, promptot, eszközt vagy keretrendszer-verziót.

## Feladat

Készítsen egy alkalmazást, amely egy oktatási startup részlegei közötti üzleti megbeszélést szimulál.
Kezdje a következővel: [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) és a Foundry-modell üzembe helyezésével.

1. Vessen fel egy termékötletet. Adjon eltérő prioritásokat az oktatási, mérnöki és pénzügyi részlegnek.
2. Használja az Agent Framework szekvenciális összehangolását, hogy minden részleg hasznos
   kiegészítő kérdéseket tegyen fel. Kérje meg az elnököt, hogy őrizze meg a nézeteltéréseket, és sorolja fel a megválaszolatlan kérdéseket.
3. Adjon hozzá egy csak olvasásra jogosító, típusos függvényeszközt, például egy kitalált kurzusszabályzat lekérdezését.
   Mentsen és folytasson egy beszélgetést, majd vizsgálja meg a nyomkövetését.
4. Értékeljen legalább három ötletet, köztük egy irreális költségvetést és egy olyan kérést,
   amely érzékeny tanulói adatokat érint. A döntések maradjanak tanácsadó jellegűek: az ügynökök nem
   hagyhatnak jóvá kiadásokat, és nem léphetnek kapcsolatba a tanulókkal.

**Kihívás:** helyezze üzembe a megbeszélési munkafolyamatot Foundryban üzemeltetett ügynökként a fenti
üzemeltetési útmutató segítségével, vagy hozzon létre egy felügyelt promptalapú ügynököt, amely összefoglalja a megbeszélést.
Dokumentálja, melyik kód fut az alkalmazásban, és melyik a Foundryban. A munka
befejezésekor távolítsa el a tesztügynököket, a tárolt beszélgetéseket és a fel nem használt, díjköteles erőforrásokat.

## Főbb tanulságok

- Az ügynök egy modellből, állapotból és eszközökből áll, amelyeket az alkalmazás engedélyei korlátoznak.
- Kezdjen egyetlen Agent Framework-ügynökkel és Entra ID-val; csak szükség esetén vezessen be munkafolyamatokat.
- A Foundry Models biztosítja a modelltelepítéseket; a Foundry Agent Service felügyelt ügynökképességeket ad hozzá.
- Tudatosan őrizze meg az állapotot, figyelje az eszközhívásokat, és értékelje a minőséget és a biztonságot is.
- Új Foundry-ügynökökhöz/a jelenlegi beszélgetési és Responses API-kat részesítse előnyben.

## További tanulás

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