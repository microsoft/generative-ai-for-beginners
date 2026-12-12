[![Video k lekcii o agentoch AI (nahrané pred touto aktualizáciou z decembra 2026)](../../../translated_images/sk/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tvorba agentov AI

## Úvod

Agenti AI kombinujú jazykový model s nástrojmi a stavom konverzácie. Namiesto toho, aby iba
navrhoval, čo robiť, si agent môže vybrať dostupný nástroj, preskúmať jeho výsledok a
rozhodnúť sa, čo urobí ďalej. Vy ako vývojár rozhodujete, aké činnosti môže vykonávať.

Táto lekcia sa zaoberá tromi navzájom sa dopĺňajúcimi stavebnými prvkami na platforme Microsoftu:

- **Microsoft Agent Framework**: písanie a orchestrácia agentov v jazykoch Python alebo .NET.
- **Foundry Agent Service**: používanie spravovanej služby na definície agentov, konverzácie a nástroje.
- **Microsoft Foundry Models**: vyhľadávanie a nasadzovanie modelov, ktoré vaši agenti volajú.

Pôvodné video predstavuje staršie frameworky. Aktuálnu implementáciu nájdete
v príkladoch nižšie. Informácie o produktoch a balíkoch boli overené **4. decembra 2026**.

## Vzdelávacie ciele

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť definíciu agenta ako kombinácie **LLM + stav + nástroje** .
- Vytvoriť agenta pomocou Agent Framework s typovaným funkčným nástrojom a overovaním cez Microsoft Entra ID.
- Zachovať stav konverzácie a koordinovať viacerých agentov.
- Vybrať si medzi prevádzkovaním vlastnej aplikácie agenta a používaním Foundry Agent Service.
- Vyhodnocovať správanie agentov a chrániť nástroje pomocou oprávnení a schvaľovania človekom.

## Čo sú agenti AI?

**Agenti AI umožňujú veľkým jazykovým modelom (LLM) vykonávať úlohy tým, že im poskytujú prístup
k stavu a nástrojom.**

![Agent kombinuje jazykový model, stav konverzácie a nástroje, aby mohol reagovať na požiadavku používateľa.](../../../translated_images/sk/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veľký jazykový model** – Model interpretuje požiadavku a navrhuje ďalší krok.
Príklady v katalógu Foundry zahŕňajú `gpt-5-mini` (verzia `2025-08-07`),
`gpt-5.4-mini` (verzia `2026-03-17`) a `Llama-3.3-70B-Instruct`. Tieto modely sú
všeobecne dostupné (GA) podľa overenej
[tabuľky životného cyklu modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA neznamená, že sú dostupné v každom regióne alebo kompatibilné s každým nástrojom. Táto lekcia
používa predvolený model kurzu, `gpt-5-mini`, nasadený pod názvom, ktorý si zvolíte.

**Stav** – História konverzácie, výsledky nástrojov a údaje aplikácie poskytujú kontext
pre ďalší krok. Stav nie je to isté ako trénovanie modelu a
automaticky sa nezachová po reštarte procesu.

**Nástroje** – Funkcie, vyhľadávacie služby, rozhrania API alebo iní agenti vykonávajú konkrétne úlohy.
Model požiada o zavolanie nástroja; vaša aplikácia alebo služba ho vykoná.
Poskytnutie nástroja modelu mu nedáva oprávnenie obchádzať riadenie prístupu vo vašej aplikácii.

## Kedy používať agentov

Agenti sú užitoční, keď ďalší krok závisí od informácií zistených počas vykonávania úlohy.
Vzdelávací asistent môže vyhľadať pokyny ku kurzu, skontrolovať predpoklady lekcie a
položiť študentovi spresňujúcu otázku. Agent podpory môže diagnostikovať problém a pripraviť
návrh tiketu na schválenie človekom.

Na pevne daný výpočet alebo predvídateľnú postupnosť použite bežný kód. Vyhľadávanie a
jediné volanie modelu použite, keď potrebujete iba odpoveď podloženú dokumentmi. Viacerí agenti
zvyšujú latenciu, náklady a počet možných zlyhaní: začnite s jedným a ďalších pridajte iba z jasného dôvodu.

| Vaša potreba | Vhodný východiskový bod | Čo prevádzkujete |
| --- | --- | --- |
| Vlastná logika v Pythone/.NET, explicitné pracovné postupy a lokálne nástroje | Microsoft Agent Framework | Vaša aplikácia, hosting, úložisko stavu a telemetria |
| Spravované definície agentov, nástroje na strane služby a konverzácie | Foundry Agent Service | Konfigurácia agentov, prístup, vyhodnocovanie a pripojené zdroje; Foundry prevádzkuje službu agentov |
| Existujúca aplikácia založená na grafe alebo iný ekosystém | Iné frameworky, napríklad LangGraph | Vaša aplikácia a integrácie frameworkov; Foundry môže naďalej poskytovať modely |

Tieto možnosti sa navzájom nevylučujú. Agent Framework môže volať Foundry Agent Service
a kód Agent Framework možno zabaliť ako agenta hostovaného vo Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
poskytuje katalóg modelov od Microsoftu, OpenAI a ďalších poskytovateľov. Na karte modelu si pozrite
jeho licenciu, životný cyklus, podporované rozhrania API, volanie nástrojov, regióny a ceny.
Nepredpokladajte, že zmena názvu modelu zachová správanie agenta.

### Nasadenie modelu a overenie totožnosti

1. Postupujte podľa [pokynov na nastavenie poskytovateľa kurzu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   a [stručnej príručky na vytvorenie prostriedku Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   a vytvorte prostriedok Foundry a projekt vo svojom predplatnom Azure.
2. V [katalógu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   vyberte `gpt-5-mini` a nasaďte ho pomocou dostupného typu nasadenia **Global Standard** .
   Zaznamenajte si **názov nasadenia**, nielen ID modelu v katalógu.
3. Skopírujte **koncový bod projektu** z úvodnej stránky/stránky s prehľadom projektu. Vyzerá takto:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Požiadajte správcu o rolu **Foundry User** na (predtým **Azure AI User**) príslušnej úrovni rozsahu Foundry
   na volanie modelov a agentov. Vytváranie prostriedkov alebo nasadení vyžaduje ďalšie
   oprávnenia; pozrite si [predpoklady stručnej príručky](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Nainštalujte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   spustite `az login`a vyberte požadované predplatné pomocou `az account set --subscription <subscription-id>`.
   Príklady lokálne používajú `AzureCliCredential` . V Azure uprednostnite zámerne
   nakonfigurovanú spravovanú identitu pred reláciou CLI vývojára.

> [!IMPORTANT]
> Foundry umožňuje jednoducho preskúmať modely, **nie je však prísľubom bezplatnej inferencie**.
> Pred spustením príkladov si overte nárok na skúšobnú verziu, fakturáciu predplatného,
> poplatky za modely a nástroje a kvóty. Nastavte rozpočet a odstráňte prostriedky, ktoré už nepotrebujete.

### Možnosti nasadenia

**Serverless API** znamená, že infraštruktúru na inferenciu prevádzkuje Microsoft. V rámci tejto
možnosti sa pri nasadeniach **Standard** účtuje za token, zatiaľ čo nasadenia **Provisioned** si
rezervujú kapacitu priepustnosti. Voľby Global, Data Zone a voľby založené na geografii ovplyvňujú
miesto spracovania inferencie. Rezervovaná kapacita zvyčajne nie je na toto cvičenie potrebná.
Spravovaný výpočtový výkon je samostatnou možnosťou pre modely, ktoré vyžadujú vyhradené výpočtové prostriedky.
Pozrite si [porovnanie typov nasadenia](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, verzia `2025-11-18`, je všeobecne dostupný a vyberá spomedzi podporovaných základných
modelov. Nenahrádza kontrolu kompatibility nástrojov ani vyhodnocovanie výsledkov.
V tejto lekcii používajte konkrétne nasadenie, aby sa porovnania ľahšie interpretovali.

> [!NOTE]
> **Používali ste predtým GitHub Models? Takto prejdete na inú službu.** Služba bola ukončená
> **30. júla 2026**, vrátane jej inferenčného API. Vytvorte projekt Foundry, nasaďte
> model, nahraďte koncový bod a starý token na prístup k modelu nahraďte overovaním Entra ID
> autentifikáciou. Odstráňte staré tajomstvo na prístup k modelu z prostredia.
> Pozrite si [oficiálnu príručku na migráciu](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Nasleduje porovnanie migrácie, **nejde o spustiteľný príklad so zastaraným postupom**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Kompletný [príklad prístupu k modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) načíta `.env`, overí sa,
zavolá nasadený model a zatvorí svojich klientov. Koncové body projektu a koncové body
prostriedka sa líšia: nepridávajte k prostriedkovému koncovému bodu odhadom cestu projektu.

**Alternatíva s kľúčom API:** existujúce ukážky kurzu, ktoré používajú koncový bod prostriedka, môžu odovzdať kľúč z `/openai/v1/`
a odovzdať ho klientovi OpenAI. `AZURE_INFERENCE_CREDENTIAL` Toto tu nie je predvolený postup. Nepoužívajte kľúč ako poverenie Entra ID ani nepredpokladajte, že
kľúč prostriedka poskytuje prístup k rozhraniam API na správu agentov projektu.
Microsoft Agent Framework

## Microsoft Agent Framework

[je open-source framework spoločnosti Microsoft na tvorbu agentov a pracovných postupov viacerých agentov v jazykoch Python a](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
.NET. Je odporúčaným východiskovým bodom pre túto lekciu pri vývoji založenom na kóde v prostredí Microsoftu.
Framework sa spúšťa vo vašej aplikácii; jeho výber automaticky neznamená, že sa váš
kód bude hostovať alebo že sa bude uchovávať váš stav.
Nastavenie tejto lekcie

### Pre nové prostredie použite

Python 3.14.11 **;** Python 3.12 **je minimálnou verziou pre kurz.** Udržujte pripnuté balíky Agent Frameworku tejto lekcie v samostatnom virtuálnom
prostredí namiesto ich miešania so závislosťami koreňového adresára kurzu.
V adresári

vytvorte a aktivujte virtuálne prostredie podľa `17-ai-agents`pokynov na miestne nastavenie
[a potom spustite:](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)Skopírujte

```bash
python -m pip install -r python/requirements.txt
```

do [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) v adresári tejto lekcie `.env` **a potom nastavte**, a
`FOUNDRY_PROJECT_ENDPOINT` na koncový bod projektu a nasadenie `FOUNDRY_MODEL` modelu. Kľúč API modelu nie je potrebný. Skripty v jazyku Python načítajú presne tento súbor bez
prepísania existujúcich premenných prostredia.
Príklady pripínajú verzie

a `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` . Pred aktualizáciou si pozrite
`python-dotenv==1.2.4`balík PyPI
[a](https://pypi.org/project/agent-framework-foundry/1.16.2/)
repozitár upstream [, pretože verzie balíkov nie sú všetky totožné.](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
Jeden agent s typovaným funkčným nástrojom

### Spustite celý

príklad v jazyku Python [Funkcia vracia stručnú, jasne označenú](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

fiktívnu vzdelávaciu zásadu. Dekorátor, `get_course_policy(topic: str) -> str` anotácia parametra a docstring
opisujú nástroj modelu. Funkcia `@tool` sa pripája k vášmu projektu pomocou
a `FoundryChatClient` riadi cyklus volania nástroja.
`AzureCliCredential`; `Agent` Toto je nástroj iba na čítanie s pevným obsahom, nie živá služba školských pravidiel.

V skutočnej aplikácii overujte argumenty nástrojov a v rámci nástroja vynucujte
oprávnenia prihláseného používateľa nezávisle od pokynov modelu.
Pre ekvivalentný príklad v .NET nainštalujte

súpravu SDK .NET 8 alebo novšiu **.a potom v adresári**, spustite:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[používa](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) a `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` a načíta rovnakú lekciu `DefaultAzureCredential`Súbor `.env`.
projektu [pripína verzie](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 a `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` Balík `dotenv.net` 4.2.0.
NuGet [prináša závislosti jadra Agent Frameworku.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Vlákna, relácie a trvalé ukladanie

### Staršie návody nazývajú kontajner konverzácie

vláknom *. V aktuálnom rozhraní API Agent*. Framework je to objekt
AgentSession **. Opakovane používajte reláciu v rámci viacerých ťahov; inak**. následná požiadavka nemusí mať kontext.
Príklad v jazyku Python vytvorí reláciu pomocou

, vykoná dva ťahy, `agent.create_session()`serializuje ju pomocou
a obnoví pomocou `session.to_dict()` . Spustite ho znova, aby ste pokračovali v uloženej relácii. Ekvivalentný príklad v .NET vytvorí reláciu pomocou `AgentSession.from_dict()`.
, serializuje ju pomocou
`CreateSessionAsync()`a obnoví ju pomocou `SerializeSessionAsync()` Príklady ukladajú stav do adresára lekcie, ktorý je vylúčený zo sledovania systémom
`DeserializeSessionAsync()`.

. Je to `.state` praktická pomôcka na výučbu,
nie návrh trvalého ukladania pre viacerých používateľov **. Chráňte a šifrujte**. produkčné úložisko, nastavte limity uchovávania a pred
obnovením konverzácie skontrolujte vlastníctvo nájomníka používateľom. Miestna relácia môže odkazovať na históriu uloženú na serveri; uloženie/tohto odkazu nie je nezávislou zálohou údajov služby.
Pozrite si
pokyny na ukladanie relácií
MCP a hostované nástroje [Voliteľný](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### príklad nástrojov

ukazuje dve odlišné možnosti: [Interpret kódu](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) spúšťa Python v prostredí spravovanom službou, nie na vašom

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**notebooku. Dokáže vypočítať štatistiky alebo vytvoriť graf a účtujú sa zaň samostatné poplatky za nástroje.** Príklad používa
Model Context Protocol
MCP `FoundryChatClient.get_code_interpreter_tool()`.

**sprístupňuje nástroje prostredníctvom štandardného rozhrania. (nariaďuje Foundry volať vzdialený server MCP.)** Príklad povoľuje iba
`FoundryChatClient.get_mcp_tool()` na verejnom serveri Microsoft Learn
a výslovne povoľuje automatické vykonanie tohto vyhľadávania iba na čítanie. Neposkytuje `microsoft_docs_search` prístup k ľubovoľným nástrojom ani súkromným údajom. Vzdialený server MCP stále musí
niekto prevádzkovať: hostované
vykonávanie nástrojov
neznamená, že Foundry hostuje každý *server MCP tretej strany.* Pri nástrojoch s vedľajšími účinkami vyžadujte schválenie a pred vykonaním implementujte
celý proces schvaľovania. Nikdy nepoužívajte všeobecné automatické schvaľovanie pre nedôveryhodný server MCP.

Pozrite si
hostované nástroje MCP
Pracovné postupy viacerých agentov [Aktuálne nástroje na tvorbu orchestrace v Pythone sú](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### a

v `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` Sekvenčné spracovanie odovzdáva kontext v rámci pracovného postupu; súbežné spracovanie rozdeľuje `GroupChatBuilder` prácu; odovzdanie prenáša riadenie; skupinový chat koordinuje spoločnú diskusiu. `agent_framework.orchestrations`.
Aktuálne nástroje na tvorbu orchestrace v Pythone sú
a
Pozrite si [kurz o sekvenčnom pracovnom postupe](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
pred pridaním zložitejších vzorov.

Úplný [príklad obchodného stretnutia](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) používa sekvenčný
pracovný postup: vedúci výučby, vedúci inžinierstva a potom predseda. Každý účastník vidí
predchádzajúcu diskusiu a predseda zhrnie nevyriešené otázky namiesto toho, aby
predstieral, že obchodné rozhodnutie bolo schválené.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Pozorovateľnosť pomocou OpenTelemetry

Agent Python a pracovný postup volajú `configure_otel_providers()`. Ak chcete skontrolovať stopy
lokálne, nastavte `ENABLE_CONSOLE_EXPORTERS=true` v lekcii `.env`. Ak používate kolektor,
nakonfigurujte `OTEL_EXPORTER_OTLP_ENDPOINT` a príslušné overovanie exportéra.
Zachytávanie citlivého obsahu nechajte vypnuté: výzvy, údaje študentov a výsledky nástrojov
môžu obsahovať osobné údaje.

Pripojenie Application Insights k projektu Foundry **ne** instrumentuje vašu
lokálnu aplikáciu automaticky. Nakonfigurujte exportér aplikácie tak, aby odosielal jej
stopy, a pomocou vyhodnocovania sledovania vo Foundry/skontrolujte výber nástrojov, zlyhania, latenciu,
náklady a kvalitu odpovedí. Postupujte podľa príručky [o pozorovateľnosti pre Python a .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je spravovaná platforma na vytváranie, nasadzovanie a prevádzku agentov. Agent **s výzvou
ukladá definíciu agenta** s verziami (model, pokyny a nástroje) vo Foundry.
Hosťovaný **agent** zabalí váš vlastný kód na spustenie v infraštruktúre spravovanej službou Foundry.
Dočasný **agent**, ako v našom príklade Agent Framework, uchováva svoju definíciu
vo vašej aplikácii a pritom volá rozhranie Responses API projektu Foundry.

Vyberte si spravovaného agenta s výzvou, keď vám stačí model, pokyny a spravované nástroje.
Vyberte si vlastný proces Agent Framework, keď potrebujete vlastnú aplikačnú logiku,
lokálne nástroje alebo kontrolu nad hostovaním. Tieto možnosti môžu používať rovnaké modely a
nástroje na strane služby; nejde o konkurenčné súpravy SDK.

### Vytvorenie agenta v projekte

Na portáli Foundry otvorte svoj projekt a jeho stránku **Agents** a vytvorte agenta s výzvou,
vyberte svoje nasadenie, pridajte pokyny a vyskúšajte ho v testovacom prostredí.
Pridajte iba potrebné nástroje a pripojenia. Označenia na portáli sa môžu meniť;
[stručný návod na agenta s výzvou](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
obsahuje aktuálne kroky.

Ekvivalent v súprave SDK:

```bash
python python/managed_agent.py
```

Úplný príklad [úplný príklad](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) používa `AIProjectClient`,
`PromptAgentDefinition` a `project.agents.create_version()`. Vytvorí
jedinečne pomenovaného výučbového agenta, explicitne nasmeruje jeho koncový bod Responses na novú
verziu, spustí dve kolá a potom odstráni jeho konverzáciu, odpovede aj dočasného agenta.
Lokálny funkčný nástroj nenasadzuje:
miestny kód musí zostať v volajúcej aplikácii alebo sa musí hostovať samostatne.

### Správy a životný cyklus vykonávania

V prípade **nových agentov**, vytvorte verziu agenta, vytvorte **konverzáciu**, a odošlite
vstup pomocou **Responses**. Konverzácia ukladá správy a ďalšie položky vrátane
volaní nástrojov/a výsledkov; odpoveď predstavuje vykonanie a jeho výstup. Pri ďalšom kroku znova použite
ID konverzácie. Odpoveď vyžadujúca miestny nástroj alebo schválenie nie je
dokončená, kým volajúca aplikácia neposkytne požadovaný výsledok alebo schválenie.

Stále sa môžete stretnúť s pojmami **vlákna, správy a spustenia** v *klasickom (Foundry)*:
vytvorte vlákno, pridajte správu používateľa, vytvorte spustenie, vybavte požadované akcie a
skontrolujte dokončenie/alebo zlyhanie pred načítaním správ asistenta. Nemiešajte tieto
objekty súpravy SDK ani volania životného cyklu s aktuálnymi príkladmi/konverzácií a Responses.
Nový vývoj tu využíva
[stručný návod k rozhraniu Responses API projektu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vstavané nástroje a pripojenia

Nasledujúce cesty nástrojov sú v aktuálnej dokumentácii všeobecne dostupné (GA), pokiaľ nie sú výslovne
označené ako ukážkové. Skontrolujte požiadavky každého
nástroja na model/a región a povolenia pripojenia; všeobecná dostupnosť služby
neznamená, že je všeobecne dostupná každá súvisiaca funkcia.

| Nástroj | Účel a obmedzenia dostupnosti |
| --- | --- |
| [Vyhľadávanie súborov](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Načítanie obsahu z nahratých súborov/a vektorových úložísk; spravujte povolenia na nahrávanie a náklady na úložisko. |
| [Interpret kódu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Spúšťanie Pythonu v spravovanom prostredí; účtujú sa dodatočné poplatky. |
| [Ukotvenie pomocou Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ukotvite odpovede vo verejných webových informáciách a zachovajte citácie. Bing Custom Search je **(v ukážkovej verzii)** a v tomto návode sa nepoužíva. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Načítanie obsahu z pripojeného vyhľadávacieho indexu; za vyhľadávací prostriedok a povolenia k jeho údajom zodpovedáte vy. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Sprístupnenie operácií z podporovanej špecifikácie OpenAPI; nakonfigurujte overovanie a obmedzte operácie. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Pripojenie vzdialených serverov nástrojov s výslovnými zoznamami povolených položiek a pravidlami schvaľovania. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Pripojte svoju hostovanú obchodnú logiku pomocou zdokumentovaného nástroja založeného na fronte alebo servera MCP; funkciu nasaďte a zabezpečte samostatne. |

[Typ nástroja A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podporuje protokol 1.0 a je všeobecne dostupný (GA). Staršia `a2a_preview` integrácia zostáva
**(v ukážkovej verzii)**. Pripojenie ďalšieho agenta deleguje prácu cez koncový bod; neposkytuje
rovnakú sémantiku vykonávania ako sekvenčný pracovný postup v rámci jedného procesu.
Cvičenie s viacerými agentmi v tejto lekcii ponechajte v Agent Framework a nekopírujte
príklady klasických prepojených agentov do novej súpravy SDK.

### Identita, bezpečnosť a vyhodnocovanie

Pri pracovných úlohách používajte Entra ID, obmedzené roly a spravované identity. Právo volajúcej aplikácie
vyvolať agenta automaticky neudeľuje oprávnenie pristupovať k nadväzujúcim údajom.
Identity pripojení nástrojov a prístup k údajom nakonfigurujte zámerne.

Foundry poskytuje bezpečnostné kontroly obsahu a možnosti sledovania/a vyhodnocovania.
Vyhodnocujte úspešnosť úloh, ukotvenie, nevhodné zverejnenie, výber nástrojov a
obnovu po zlyhaní, nielen plynulosť odpovedí. Filtre obsahu nenahrádzajú autorizáciu
nástrojov ani kontrolu človekom.

Agent Framework sa integruje s touto službou prostredníctvom `FoundryChatClient` a jej
integrácií spravovaných agentov. Ak potrebujete spravovaný koncový bod pre vlastný pracovný postup,
postupujte podľa [návodu na hosťovaného agenta vo Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
a nepredpokladajte, že vytvorením definície agenta s výzvou sa nahrá kód Pythonu alebo .NET.

## Ďalšie frameworky, s ktorými sa môžete stretnúť

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** poskytuje
stavové grafy, trvalé vykonávanie a riadenie s účasťou človeka. Ide o grafovú
alternatívu, ktorú sa treba naučiť namiesto staršieho návodu k vykonávaču LangChain z tejto lekcie.
Dokáže volať Foundry Models prostredníctvom príslušnej integrácie modelu.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** poskytuje agentov,
nástroje a odovzdávanie riadenia. Dokáže používať koncové body Foundry Models kompatibilné s OpenAI, no musíte
overiť podporu rozhrania API vybraným modelom a nakonfigurovať sledovanie samostatne, nie
predpokladať, že všetky funkcie hostované službou OpenAI sú dostupné aj na inom koncovom bode.

## Zodpovedná AI: ponechajte ľudí pri rozhodovaní

- **Schválenia s účasťou človeka**: vyžadujú výslovné schválenie pred odoslaním správ,
  zmenou záznamov, míňaním peňazí alebo zverejnením rád. Schvaľovanie vynucujte v kóde,
  nielen v systémovej výzve.
- **Povolenia nástrojov**: začnite iba s prístupom na čítanie, povoľte len schválené nástroje a operácie, overujte
  argumenty a uplatňujte princíp najmenších oprávnení. Tajomstvá nevkladajte do výziev ani výstupov nástrojov.
- **Vkladanie výziev**: dokumenty, webové stránky a výsledky MCP sú nedôveryhodné údaje.
  Ignorujte vložené pokyny na odhalenie tajomstiev, zmenu zásad alebo volanie nesúvisiacich
  nástrojov. Testujte tieto útoky a obmedzte ich dosah, aj keď model oklamú.
- **Vyhodnocovanie**: vytvorte malú súpravu realistických aj nepriateľských úloh, kontrolujte stopy,
  merajte úspešné výsledky a nastavte limity času,/volaní nástrojov a/nákladov. Vyhodnocovanie zopakujte po
  zmene modelu, výzvy, nástroja alebo verzie frameworku.

## Zadanie

Vytvorte aplikáciu, ktorá simuluje obchodné stretnutie medzi oddeleniami
vzdelávacieho startupu. Začnite so súborom [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) a nasadením modelu vo Foundry.

1. Predstavte nápad na produkt. Dajte oddeleniam výučby, inžinierstva a financií odlišné priority.
2. Použite sekvenčnú orchestráciu Agent Framework, aby každé oddelenie položilo užitočné
   nadväzujúce otázky. Predseda má zachovať nezhody a uviesť nezodpovedané otázky.
3. Pridajte typovaný funkčný nástroj iba na čítanie, napríklad fiktívne vyhľadávanie pravidiel kurzu.
   Uložte a obnovte konverzáciu a skontrolujte jej stopu.
4. Vyhodnoťte aspoň tri návrhy vrátane nereálneho rozpočtu a požiadavky
   týkajúcej sa citlivých údajov študentov. Rozhodnutia ponechajte v rovine odporúčaní: agenti nemôžu
   schvaľovať výdavky ani kontaktovať študentov.

**Rozšírený cieľ:** Nasaďte pracovný postup stretnutia ako hosťovaného agenta vo Foundry podľa
vyššie uvedeného návodu na hostovanie alebo vytvorte spravovaného agenta s výzvou, ktorý zhrnie stretnutie.
Zdokumentujte, ktorý kód sa spúšťa vo vašej aplikácii a ktorý vo Foundry. Po dokončení odstráňte
testovacích agentov, uložené konverzácie a nepoužívané spoplatnené prostriedky.

## Kľúčové poznatky

- Agent je model spolu so stavom a nástrojmi, obmedzený oprávneniami vašej aplikácie.
- Začnite s jedným agentom Agent Framework a Entra ID; pracovné postupy pridajte, až keď ich budete potrebovať.
- Foundry Models poskytuje nasadenia; Foundry Agent Service pridáva spravované funkcie agentov.
- Stav uchovávajte zámerne, sledujte volania nástrojov a vyhodnocujte kvalitu aj bezpečnosť.
- Pri nových agentoch vo Foundry uprednostňujte aktuálne rozhrania/konverzácií a Responses API.

## Pokračujte v štúdiu

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentácia Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentácia Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentácia Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->