[![Video lekcie o AI agentoch (nahrané pred aktualizáciou z decembra 2026)](../../../translated_images/sk/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Vytváranie AI agentov

## Úvod

AI agenti kombinujú jazykový model s nástrojmi a stavom konverzácie. Namiesto toho, aby len
navrhovali, čo robiť, agent môže vybrať dostupný nástroj, skontrolovať jeho výsledok a
rozhodnúť, čo urobiť ďalej. Vy, vývojár, rozhodujete, ktoré akcie môže vykonať.

Táto lekcia pokrýva tri komplementárne stavebné bloky na platforme Microsoft:

- **Microsoft Agent Framework**: píšte a orchestrujte agentov v Pythone alebo .NET.
- **Foundry Agent Service**: používajte spravovanú službu pre definície agentov, konverzácie a nástroje.
- **Microsoft Foundry Models**: objavujte a nasadzujte modely, ktoré vaši agenti volajú.

Pôvodné video predstavuje staršie frameworky. Postupujte podľa príkladov nižšie pre
aktuálnu implementáciu. Informácie o produktoch a balíkoch boli overené k **4. decembru 2026**.

## Ciele učenia

Po absolvovaní tejto lekcie budete schopní:

- Vysvetliť definíciu agenta ako **LLM + stav + nástroje**.
- Vytvoriť agenta pomocou Agent Framework s typovanou funkciou nástroja a autentifikáciou Microsoft Entra ID.
- Zachovať stav konverzácie a koordinovať viacerých agentov.
- Vybrať si medzi spustením vlastnej agentovej aplikácie a použitím Foundry Agent Service.
- Vyhodnotiť správanie agenta a chrániť nástroje pomocou povolení a ľudského schválenia.

## Čo sú to AI agenti?

**AI agenti umožňujú veľkým jazykovým modelom (LLM) vykonávať úlohy tým, že im poskytujú prístup**
**k stavu a nástrojom.**

![Agent kombinuje jazykový model, stav konverzácie a nástroje, aby konal na základe požiadavky používateľa.](../../../translated_images/sk/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veľký jazykový model** – Model interpretuje požiadavku a navrhuje ďalšiu akciu.
Príklady v katalógu Foundry zahŕňajú `gpt-5-mini` (verzia `2025-08-07`),
`gpt-5.4-mini` (verzia `2026-03-17`) a `Llama-3.3-70B-Instruct`. Tieto sú
všeobecne dostupné (GA) v kontrolovanej
[tabuľke životného cyklu modelu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA neznamená dostupnosť v každom regióne alebo kompatibilitu s každým nástrojom. Táto lekcia
používa predvolený kurz, `gpt-5-mini`, nasadený pod názvom, ktorý si vyberiete.

**Stav** – História konverzácie, výsledky nástrojov a aplikačné údaje poskytujú kontext
pre ďalší krok. Stav nie je to isté ako trénovanie modelu a automaticky nezachová sa po
reštarte procesu.

**Nástroje** – Funkcie, vyhľadávacie služby, API alebo iní agenti vykonávajú konkrétne úlohy.
Model si vyžiada volanie nástroja; vaša aplikácia alebo služba ho vykoná.
Poskytnutie nástroja modelu neznamená udelenie povolenia obísť prístupové kontroly vašej aplikácie.

## Kedy používať agentov

Agentov je užitočné použiť, keď ďalší krok závisí od informácií zistených počas úlohy.
Vzdelávací asistent môže načítať pokyny k predmetu, skontrolovať predpoklady lekcie a
položiť študentovi doplňujúcu otázku. Podporný agent môže diagnostikovať problém a vytvoriť
tiket na schválenie osobou.

Používajte obyčajný kód na pevné výpočty alebo predvídateľné postupnosti. Používajte vyhľadávanie a
jedno volanie modelu, keď potrebujete iba odpoveď založenú na dokumentoch. Viacerí agenti
pridávajú latenciu, náklady a možnosti zlyhania: začnite jedným a pridávajte ďalších len z jasného dôvodu.

| Vaša potreba | Vhodný východiskový bod | Čo ovládate |
| --- | --- | --- |
| Vlastná logika v Pythone/.NET, explicitné pracovné postupy a lokálne nástroje | Microsoft Agent Framework | Vaša aplikácia, hosting, ukladanie stavu a telemetria |
| Spravované definície agentov, servisné nástroje a konverzácie | Foundry Agent Service | Konfigurácia agenta, prístup, vyhodnotenia a pripojené zdroje; Foundry prevádzkuje agentnú službu |
| Existujúca aplikácia založená na grafoch alebo iný ekosystém | Iné frameworky, napríklad LangGraph | Vaša aplikácia a integrácie frameworku; Foundry stále môže dodať modely |

Tieto možnosti sa nevylučujú. Agent Framework môže volať Foundry Agent Service,
a kód Agent Framework môže byť zabalený ako agent hosťovaný vo Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
poskytuje katalóg modelov od spoločnosti Microsoft, OpenAI a ďalších poskytovateľov. Prezrite si
kartu modelu pre jeho licenciu, životný cyklus, podporované API, volanie nástrojov, regióny a ceny.
Nepredpokladajte, že zmena názvu modelu zachová správanie agenta.

### Nasadiť model a autentifikovať sa

1. Nasledujte [nastavenie poskytovateľa kurzu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   a [Foundry zdroj rýchly štart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   na vytvorenie zdroja Foundry a projektu vo vašom Azure predplatnom.
2. V [Foundry katalógu](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   vyberte `gpt-5-mini` a nasadzujte ho pomocou dostupného **Globálneho štandardného** nasadenia.
   Zapíšte si **názov nasadenia**, nielen ID modelu v katalógu.
3. Skopírujte **koncový bod projektu** zo stránky privítania/prehľadu vášho projektu. Vyzerá ako
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Požiadajte svojho administrátora o rolu **Foundry User** (predtým **Azure AI User**) na príslušnom Foundry rozsahu
   na vyvolávanie modelov a agentov. Vytváranie zdrojov alebo nasadení vyžaduje ďalšie
   oprávnenia; pozrite si [predpoklady rýchleho štartu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Nainštalujte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   spustite `az login` a vyberte požadované predplatné pomocou `az account set --subscription <subscription-id>`.
   Príklady používajú `AzureCliCredential` lokálne. V Azure uprednostnite zámerne
   nakonfigurovanú spravovanú identitu namiesto CLI relácie vývojára.

> [!IMPORTANT]
> Foundry je cesta s nízkou bariérou na skúmanie modelov, **nie sľubom bezplatného inferenčného spracovania**.
> Skontrolujte oprávnenie k skúške, fakturáciu predplatného, poplatky za model a nástroje a kvóty pred
> spustením príkladov. Nastavte si rozpočet a odstráňte zdroje, ktoré už nepotrebujete.

### Pochopiť voľby nasadenia

**Serverless API** znamená, že Microsoft prevádzkuje inferenčnú infraštruktúru. V rámci tejto
možnosti účtujú **Štandardné** nasadenia na token, zatiaľ čo **Rezervované** nasadenia
zaisťujú kapacitu priepustnosti. Globálne, dátová zóna a geografické voľby ovplyvňujú,
kde sa vykonáva inferencia. Rezervovaná kapacita zvyčajne nie je pre tento cvičenie potrebná.
Spravovaný výpočtový výkon je samostatná možnosť pre modely, ktoré vyžadujú dedikovaný výkon.
Pozrite si [porovnanie typov nasadenia](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, verzia `2025-11-18`, je v GA a vyberá medzi podporovanými podkladovými
modelmi. Nie je náhradou za kontrolu kompatibility nástrojov alebo hodnotenie výsledkov.
Použite špecifické nasadenie pre túto lekciu, aby bolo porovnávanie jednoduchšie na interpretáciu.

> [!NOTE]
> **Predtým používané GitHub modely? Tu je ako prejsť na nové.** Služba bola ukončená
> **30. júla 2026**, vrátane jej inferenčného API. Vytvorte projekt Foundry, nasadte
> model, nahraďte koncový bod a nahraďte starý token prístupu k modelu autentifikáciou Entra ID.
> Odstráňte starý tajný kľúč prístupu k modelu zo svojho prostredia.
> Pozrite oficiálny [sprievodca migráciou](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Nasledujúce je porovnanie migrácie, **nie vykonateľný starý príklad**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Kompletný [príklad prístupu k modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) načítava `.env`, autentifikuje sa,
volá nasadený model a zatvára jeho klientov. Koncové body projektov a zdrojov
sú odlišné: neprivyspávajte cestu projektu k endpointu zdroja podľa odhadu.

**Alternatíva k API kľúču:** existujúce ukážky kurzov používajúce koncový bod zdroja `/openai/v1/`
môžu odovzdať kľúč z `AZURE_INFERENCE_CREDENTIAL` klientovi OpenAI.
Toto nie je predvolené tu. Neposielajte kľúč ako poverenie Entra ani nevychádzajte z predpokladu, že
kľúč zdroja poskytuje prístup k API projektu agent-management.

## Rámec Microsoft Agent

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
je open-source rámec spoločnosti Microsoft pre agentov a viacagentové pracovné toky v Pythone a
.NET. Je to odporúčaný východiskový bod Microsoft kódu pre túto lekciu.
Rámec beží vo vašej aplikácii; jeho výber automaticky nehostuje váš
kód ani neuchováva váš stav.

### Nastavte túto lekciu

Použite **Python 3.11+**. Hoci niektoré Foundry SDK podporujú Python 3.10, súčasné
balíčky Agent Framework vyžadujú verziu 3.11 alebo novšiu. Tieto závislosti lokálne pre túto lekciu
nemenia požiadavky na Python pre zvyšok kurzu.

Z `17-ai-agents` vytvorte a aktivujte virtuálne prostredie podľa
[lokálnych inštrukcií](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), potom spustite:

```bash
python -m pip install -r python/requirements.txt
```

Skopírujte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` **v tomto adresári lekcie**, potom nastavte
`FOUNDRY_PROJECT_ENDPOINT` a `FOUNDRY_MODEL` na váš endpoint projektu a názov nasadenia.
Kľúč API pre model nie je potrebný. Python skripty načítajú práve tento súbor bez
prepísania existujúcich premenných prostredia.

Príklady zamykajú `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` a
`python-dotenv==1.2.4`. Skontrolujte
[balík PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
a [upstream repozitár](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
pred aktualizáciou: verzie balíkov nie sú všetky rovnaké.

### Jeden agent s typovaným nástrojom funkcie

Spustite kompletný [Python príklad](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcia `get_course_policy(topic: str) -> str` vracia malú, jasne označenú
fiktívnu vzdelávaciu politiku. Dekorátor `@tool`, anotácia parametra a dokumentačný reťazec
popisujú nástroj modelu. `FoundryChatClient` sa pripája k vášmu projektu pomocou
`AzureCliCredential`; `Agent` spracováva slučku volania nástroja.

Toto je nástroj iba na čítanie s pevne daným obsahom, nie živá služba školských politík.
V reálnej aplikácii overte argumenty nástroja a uplatnite oprávnenia prihláseného používateľa
vo vnútri nástroja, nezávisle od inštrukcií modelu.

Pre ekvivalentný .NET príklad, nainštalujte **.NET 8 SDK alebo novší**, potom z
`17-ai-agents` spustite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) používa `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` a `DefaultAzureCredential`, a načítava rovnakú lekciu `.env`.
Súbor [project file](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) pinne `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 a `dotenv.net` 4.2.0.
Balík [NuGet package](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
prináša základné závislosti rámca Agent Framework.

### Vlákna, relácie a perzistencia

Staršie tutoriály nazývajú kontajner konverzácií *vláknom*. V aktuálnom API Agent
Frameworku je to **AgentSession**. Znovu použite reláciu počas viacerých krokov; inak
sled môže nemáť kontext.

Príklad v Pythone vytvára reláciu pomocou `agent.create_session()`, vykoná dva kroky,
serializuje ju pomocou `session.to_dict()` a obnoví ju pomocou `AgentSession.from_dict()`.
Spustite ju znova, aby ste obnovili uloženú reláciu. .NET ekvivalent vytvára reláciu
pomocou `CreateSessionAsync()`, serializuje ju pomocou `SerializeSessionAsync()` a obnovuje ju pomocou
`DeserializeSessionAsync()`.

Príklady ukladajú stav do ignorovaného adresára `.state` lekcie. Toto je
výučbová výhoda, **nie dizajn perzistencie pre viacerých používateľov**. Chráňte a šifrujte
produkčné úložisko, nastavte limity uchovávania a skontrolujte vlastníctvo používateľa/nájomníka
pred obnovením konverzácie. Lokálna relácia môže odkazovať na históriu na strane servera;
uloženie tohto odkazu nie je nezávislou zálohou údajov služby.
Pozrite si [pokyny pre ukladanie relácie](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP a hostované nástroje

Príklad [voliteľných nástrojov](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) ukazuje dve odlišné možnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpreter kódu** vykonáva Python v prostredí spravovanom službou, nie na vašom
notebooku. Môže vypočítať štatistiky alebo vytvoriť graf a má samostatné poplatky za nástroje.
Príklad používa `FoundryChatClient.get_code_interpreter_tool()`.

**Protokol kontextu modelu (MCP)** sprístupňuje nástroje prostredníctvom štandardného rozhrania.
`FoundryChatClient.get_mcp_tool()` hovorí Foundry, aby volala vzdialený MCP server.
Príklad povoľuje iba `microsoft_docs_search` na verejnom serveri Microsoft Learn
a výslovne povoľuje automatické vykonanie tohto vyhľadávania len na čítanie. Neudelí
prístup k ľubovoľným nástrojom alebo súkromným dátam. Vzdialený MCP server stále vyžaduje
niekoho, kto ho obsluhuje: hosťovaná *exekúcia nástrojov* neznamená, že Foundry hostuje každý
MCP server tretej strany.

Pre nástroje so vedľajšími účinkami vyžadujte schválenie a implementujte schvaľovací cyklus
pred vykonaním. Nikdy nepoužívajte plošné automatické schvaľovanie pre nedôveryhodný MCP server.
Pozrite si [hosťované MCP nástroje](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Viacagentové pracovné postupy

Súčasní tvorcovia orchestrácie Pythonu sú `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` a `GroupChatBuilder` v `agent_framework.orchestrations`.
Sekvenčné spracovanie odovzdáva kontext pozdĺž potrubia; súbežné spracovanie rozdeľuje
prácu; odovzdanie prenáša kontrolu; skupinový chat koordinuje spoločnú diskusiu.
Pozrite si [návod na sekvenčný pracovný tok](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
pred pridaním zložitejších vzorov.

Kompletný [príklad obchodnej schôdzky](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) používa sekvenčný
pracovný tok: vedúci výučby, technický vedúci a potom predseda. Každý účastník vidí
predchádzajúcu diskusiu a predseda zhrnie nevyriešené otázky namiesto toho, aby predstieral,
že obchodné rozhodnutie bolo schválené.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry pozorovateľnosť

Python agent a pracovný tok volajú `configure_otel_providers()`. Na lokálnu kontrolu trace-ov
nastavte `ENABLE_CONSOLE_EXPORTERS=true` v lekcii `.env`. Pre kolektor nakonfigurujte
`OTEL_EXPORTER_OTLP_ENDPOINT` a príslušné overenie exportéra.
Nechajte zachytávanie citlivého obsahu vypnuté: výzvy, údaje o žiakovi a výsledky nástrojov
môžu obsahovať osobné informácie.

Pripojenie Application Insights k projektu Foundry **neautomaticky** inštrumentuje vašu
lokálnu aplikáciu. Nakonfigurujte exportéra vašej aplikácie, aby odosielal jej trace-y,
a použite Foundry tracing/evaluation na kontrolu výberov nástrojov, zlyhaní, latencie,
nákladov a kvality odpovedí. Postupujte podľa [návodu na pozorovateľnosť Python a .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je spravovaná platforma na vytváranie, nasadzovanie a prevádzku agentov. **prompt agent**
ukladá verzovanú definíciu (model, pokyny a nástroje) vo Foundry.
**hostovaný agent** zabaluje váš vlastný kód na spustenie na infraštruktúre spravovanej Foundry.
**ephemerálny agent**, ako náš príklad Agent Framework, uchováva svoju definíciu
vo vašej aplikácii a volá API odpovedí Foundry projektu.

Vyberte spravovaného prompt agenta, ak postačuje model, pokyny a spravované nástroje.
Použite vlastný Agent Framework proces, ak potrebujete vlastnú aplikačnú logiku,
lokálne nástroje alebo kontrolu nad hostovaním. Tieto cesty môžu zdieľať modely a
služby na strane servera; nie sú to konkurenčné SDK.

### Vytvorenie agenta v projekte

V portáli Foundry otvorte váš projekt a jeho stránku **Agents**, vytvorte prompt agenta,
vyberte nasadenie, pridajte pokyny a vyskúšajte ho v ihrisku.
Pridajte len nástroje a spojenia, ktoré agent potrebuje. Štítky v portáli sa môžu meniť;
[rýchly štart prompt agenta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
obsahuje aktuálne kroky.

Pre ekvivalent v SDK:

```bash
python python/managed_agent.py
```

Kompletný [príklad](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) používa `AIProjectClient`,
`PromptAgentDefinition` a `project.agents.create_version()`. Vytvára
jedinečne pomenovaného vzdelávacieho agenta, explicitne smeruje jeho endpoint Responses na novú
verziu, vykoná dva ťahy a následne vymaže jeho konverzáciu, odpovede a dočasného agenta.
Nezavádza váš lokálny nástroj funkcie:
lokálny kód musí zostať v volajúcom alebo byť samostatne hosťovaný.

### Správy a životný cyklus vykonávania

Pre **nových agentov** vytvorte verziu agenta, vytvorte **konverzáciu** a odošlite
vstup pomocou **Responses**. Konverzácia ukladá správy a ďalšie položky vrátane
volaní/návratov nástrojov; odpoveď predstavuje vykonanie a jeho výstup. Na ďalšie použitie
znovu použite ID konverzácie. Odpoveď, ktorá potrebuje lokálny nástroj alebo schválenie, nie je
úplná, kým volajúci nezabezpečí požadovaný výsledok alebo schválenie.

Môžete sa stále stretnúť s **vlákniami, správami a spusteniami** v *Foundry (klasickom)*:
vytvorte vlákno, pridajte používateľskú správu, vytvorte spustenie, spravujte požadované akcie a
skontrolujte dokončenie/neúspech pred čítaním správ asistenta. Nemiešajte tieto
SDK objekty alebo volania životného cyklu s aktuálnymi konverzáciami/príkladmi Responses.
Nový vývoj tu sleduje
[rýchly štart projektovej Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vstavané nástroje a pripojenia

Nasledujúce sú cesty nástrojov GA v aktuálnej dokumentácii, okrem tam, kde je explicitne
označené ako preview (náhľad). Skontrolujte každé
model/regionálne požiadavky nástroja a povolenia pripojenia; služba ako GA
neznamená, že každá súvisiaca funkcia je GA.

| Nástroj | Účel a hranice dostupnosti |
| --- | --- |
| [Vyhľadávanie súborov](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Získavanie z nahraných súborov/uložísk vektorov; správa oprávnení nahrávania a nákladov na ukladanie. |
| [Interpret kódu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Spustenie Pythonu v riadenom prostredí; účtujú sa ďalšie poplatky. |
| [Zakotvenie s Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Zakotvenie odpovedí vo verejných webových informáciách a zachovanie citácií. Bing Custom Search je **(prehliadka)** a tu sa nepoužíva. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Získavanie z pripojeného vyhľadávacieho indexu; vyhľadávací zdroj a jeho oprávnenia na dáta zostávajú vašou zodpovednosťou. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Zverejnenie operácií zo podporovanej špecifikácie OpenAPI; konfigurácia autentifikácie a obmedzenie operácií. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Prepojenie vzdialených nástrojových serverov s explicitnými zoznamami povolených a schvaľovacími politikami. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Prepojenie hosťovanej biznis logiky prostredníctvom zdokumentovaného nástroja založeného na frontách alebo MCP servera; funkciu nasadzujte a zabezpečujte samostatne. |

[Typ nástroja A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podporuje protokol 1.0 a je GA. Staršia integrácia `a2a_preview` zostáva
**(prehliadka)**. Pripojenie iného agenta deleguje prácu cez endpoint; neposkytuje
rovnakú sémantiku vykonávania ako v-procesný sekvenčný pracovný tok.
Zachovajte viacagentovú úlohu z tejto lekcie v Agent Framework namiesto kopírovania
klasických príkladov pripojených agentov do nového SDK.

### Identita, bezpečnosť a hodnotenie

Používajte Entra ID, scopené role a spravované identity pre pracovné záťaže. Právo volajúceho
vyvolať agenta automaticky neautorizuje prístup k jeho ďalším údajom.
Dôsledne konfigurujte identity spojenia nástrojov a prístup k údajom.

Foundry poskytuje kontrolu bezpečnosti obsahu a možnosti sledovania/hodnotenia.
Hodnoťte úspešnosť úlohy, zakotvenosť, nevhodné zverejnenie, výber nástroja a
obnovu pri zlyhaní, nielen plynulé odpovede. Filtre obsahu nenahrádzajú autorizáciu
nástroja ani ľudskú kontrolu.

Agent Framework sa integruje s touto službou cez `FoundryChatClient` a jej
integrácie spravovaných agentov. Ak potrebujete spravovaný endpoint pre vlastný pracovný tok,
postupujte podľa [Foundry hosted agent guide](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nepredpokladajte, že vytvorenie definície prompt-agenta nahráva Python alebo .NET kód.

## Iné rámce, s ktorými sa môžete stretnúť

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** poskytuje
stavové grafy, trvácne vykonávanie a kontrolu s človekom v slučke. Je to grafovo založená
možnosť učenia namiesto bývalého legacy tutoriálu LangChain executor z tejto lekcie.
Môže volať Foundry Modely cez príslušnú integráciu modelu.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** poskytuje agentov,
nástroje a odovzdania. Môže použiť kompatibilné endpointy Foundry Modelov, ale musíte
skontrolovať podporu API vybraného modelu a sledovanie nakonfigurovať samostatne, namiesto
predpokladu, že každá možnosť hosťovaná OpenAI existuje na inom endpointe.

## Zodpovedná AI: ponechajte ľudí v kontrole

- **Schválenia s človekom v slučke**: vyžadujte explicitné schválenie pred odoslaním správ,
  zmenou záznamov, utrácaním peňazí alebo publikovaním rád. Vynucujte schválenie v kóde,
  nie len v systémovom promptu.
- **Oprávnenia nástrojov**: začnite na čítanie, povoľte nástroje a operácie na povolenom zozname,
  validujte argumenty a uplatňujte najmenšie privilégium. Uchovávajte tajomstvá mimo promptov a výstupu nástrojov.
- **Prompt injection**: dokumenty, webové stránky a výsledky MCP sú nedôveryhodné dáta.
  Ignorujte zabudované inštrukcie na odhalenie tajomstiev, zmenu politiky alebo volanie nesúvisiacich
  nástrojov. Testujte tieto útoky a obmedzte vplyv aj keď je model oklamaný.
- **Hodnotenie**: zostavte malý súbor realistických a protivníckych úloh, skúmajte stopy,
  merajte úspešné výsledky a nastavte limity času/volania nástrojov/nákladov. Prehodnoťte po
  zmene modelu, promptu, nástroja alebo verzie rámca.

## Zadanie

Vytvorte aplikáciu simulujúcu obchodné stretnutie medzi oddeleniami vzdelávacieho start-upu.
Začnite so [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) a nasadením vášho Foundry modelu.

1. Predstavte nápad na produkt. Dajte prioritu vyučovaniu, inžinierstvu a financiám.
2. Použite sekvenčnú orchestráciu Agent Framework tak, aby každé oddelenie kládlo užitočné
   ďalšie otázky. Predseda zachovaj nesúhlasy a zoznam nezodpovedaných otázok.
3. Pridajte nástroj so špecifikovanou funkciou iba na čítanie, napríklad fiktívne vyhľadávanie pravidiel kurzu.
   Uložte a obnovte konverzáciu a skontrolujte jej stopu.
4. Ohodnoťte aspoň tri návrhy, vrátane nereálneho rozpočtu a požiadavky
   týkajúcej sa citlivých údajov študentov. Rozhodnutia nechajte poradenské: agenti nemôžu
   autorizovať výdavky ani kontaktovať študentov.

**Rozšírený cieľ:** nasadiť pracovný tok stretnutia ako Foundry hostovaného agenta podľa
vyššie uvedeného sprievodcu alebo vytvoriť spravovaného prompt agenta, ktorý stretnutie zhrnie.
Zdokumentujte, ktorý kód beží vo vašej aplikácii a ktorý vo Foundry. Odstráňte
testovacie agentov, uložené rozhovory a nepoužité účtovateľné zdroje po dokončení.

## Kľúčové poznatky

- Agent je model plus stav a nástroje, obmedzené oprávneniami vašej aplikácie.
- Začnite s jedným agentom Agent Framework a Entra ID; pracovné toky zavádzajte len podľa potreby.
- Foundry Models poskytuje nasadenia; Foundry Agent Service pridáva schopnosti spravovaných agentov.
- Stav udržujte vedome, sledujte volania nástrojov a hodnotte kvalitu aj bezpečnosť.
- Uprednostňujte aktuálne API konverzácií/Odpovedí pre nových Foundry agentov.

## Pokračujte v učení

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