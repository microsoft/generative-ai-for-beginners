[![Video lekcie o agentoch AI (nahraté pred touto aktualizáciou z decembra 2026)](../../../translated_images/sk/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Vytváranie agentov AI

## Úvod

Agenti AI kombinujú jazykový model s nástrojmi a stavom konverzácie. Namiesto toho, aby iba
navrhovali, čo robiť, môže agent vybrať dostupný nástroj, preskúmať jeho výsledok a
rozhodnúť, čo urobiť ďalej. Vy, vývojár, určujete, aké činnosti môže vykonávať.

Táto lekcia sa venuje trom dopĺňajúcim sa stavebným blokom na platforme Microsoft:

- **Microsoft Agent Framework**: na písanie a orchestráciu agentov v jazyku Python alebo .NET.
- **Foundry Agent Service**: na používanie spravovanej služby pre definície agentov, konverzácie a nástroje.
- **Microsoft Foundry Models**: na vyhľadávanie a nasadzovanie modelov, ktoré agenti volajú.

Pôvodné video predstavuje staršie rámce. Aktuálnu implementáciu nájdete v
príkladoch nižšie. Informácie o produktoch a balíkoch boli overené **4. decembra 2026**.

## Ciele učenia

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť **LLM + stav + nástroje** ako definíciu agenta.
- Vytvoriť agenta Agent Framework s typovaným funkčným nástrojom a overovaním Microsoft Entra ID.
- Zachovať stav konverzácie a koordinovať viacerých agentov.
- Vybrať medzi spustením vlastnej aplikácie agenta a použitím Foundry Agent Service.
- Vyhodnocovať správanie agenta a chrániť nástroje pomocou povolení a schvaľovania človekom.

## Čo sú agenti AI?

**Agenti AI umožňujú veľkým jazykovým modelom (LLM) vykonávať úlohy tým, že im poskytnú prístup
k stavu a nástrojom.**

![Agent kombinuje jazykový model, stav konverzácie a nástroje na vykonanie požiadavky používateľa.](../../../translated_images/sk/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veľký jazykový model** – Model interpretuje požiadavku a navrhuje ďalšiu akciu.
Predvolený model v texte kurzu je `gpt-6-luna` (verzia Azure `2026-09-22`), nasadená pod
vami zvoleným názvom. Jej zverejnený dátum ukončenia podpory je **11. marca 2028**. Označenie GA
nepotvrdzuje dostupnosť v každom regióne, kompatibilitu nástrojov ani šesťmesačnú záruku.
Postupujte podľa [prehľadu životného cyklu poskytovateľa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
a potom vo svojom nasadení overte nástroje agenta a stav konverzácie tejto lekcie.
Na uvažovanie s nástrojmi používajte Responses; volania funkcií cez Chat Completions vyžadujú
`reasoning_effort="none"` pre tento model.

**Stav** – História konverzácie, výsledky nástrojov a údaje aplikácie poskytujú kontext
pre ďalší ťah. Stav nie je to isté ako trénovanie modelu a
po reštartovaní procesu sa automaticky nezachová.

**Nástroje** – Funkcie, vyhľadávacie služby, rozhrania API alebo iní agenti vykonávajú konkrétne úlohy.
Model požiada o volanie nástroja; vaša aplikácia alebo služba ho vykoná.
Poskytnutie nástroja modelu mu nedáva oprávnenie obchádzať riadenie prístupu vašej aplikácie.

## Kedy používať agentov

Agenti sú užitoční, keď ďalší krok závisí od informácií zistených počas úlohy.
Vzdelávací asistent by mohol načítať pokyny ku kurzu, skontrolovať predpoklady lekcie a
položiť študentovi doplňujúcu otázku. Agent podpory by mohol diagnostikovať problém a pripraviť
požiadavku, ktorú schváli človek.

Na pevne daný výpočet alebo predvídateľnú postupnosť použite bežný kód. Ak potrebujete iba odpoveď podloženú dokumentmi, použite vyhľadávanie a
jediné volanie modelu. Viacerí agenti zvyšujú latenciu, náklady a počet možných zlyhaní: začnite jedným a ďalších pridávajte iba z jasného dôvodu.
Vaša potreba

| Vhodný začiatok | Čo prevádzkujete | Vlastná logika v jazyku Python |
| --- | --- | --- |
| .NET/logika, explicitné pracovné postupy a lokálne nástroje | Microsoft Agent Framework | Vaša aplikácia, hosting, úložisko stavu a telemetria |
| Spravované definície agentov, nástroje na strane služby a konverzácie | Foundry Agent Service | Konfigurácia agentov, prístup, vyhodnocovanie a pripojené zdroje; Foundry prevádzkuje službu agentov |
| Existujúca aplikácia založená na grafoch alebo iný ekosystém | Iné rámce, napríklad LangGraph | Vaša aplikácia a integrácie rámca; Foundry môže naďalej poskytovať modely |

Tieto možnosti sa navzájom nevylučujú. Agent Framework môže volať Foundry Agent Service
a kód Agent Framework možno zabaliť ako agenta hostovaného službou Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
poskytuje katalóg modelov od spoločností Microsoft, OpenAI a ďalších poskytovateľov. Na karte modelu si pozrite
licenciu, životný cyklus, podporované rozhrania API, volanie nástrojov, regióny a ceny.
Nepredpokladajte, že zmena názvu modelu zachová správanie agenta.

### Nasadenie modelu a overovanie

1. Postupujte podľa [nastavenia poskytovateľa kurzu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   a [stručného úvodu k zdroju Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   a vytvorte zdroj a projekt Foundry vo svojom predplatnom Azure.
2. V [katalógu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   vyberte `gpt-6-luna` verziu `2026-09-22` a nasaďte ju pomocou dostupného nasadenia **Global Standard** .
   Poznačte si **názov nasadenia**, , nielen ID modelu z katalógu.
3. Skopírujte **koncový bod projektu** zo stránky uvítacieho prehľadu projektu. Vyzerá takto:/Požiadajte správcu o rolu
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Foundry User **predtým** Azure AI User (v príslušnom rozsahu Foundry **na volanie modelov a agentov. Vytváranie zdrojov alebo nasadení vyžaduje ďalšie**) povolenia; pozrite si
   predpoklady stručného úvodu
   Nainštalujte [Azure CLI](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. spustite [a vyberte zamýšľané predplatné pomocou](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   Príklady používajú `az login`lokálne. V Azure uprednostňujte zámerne `az account set --subscription <subscription-id>`.
   nakonfigurovanú spravovanú identitu namiesto relácie CLI vývojára. `AzureCliCredential` Foundry umožňuje jednoducho skúmať modely,
   ale nezaručuje bezplatné odvodzovanie

> [!IMPORTANT]
> Pred spustením príkladov skontrolujte oprávnenosť na skúšobnú verziu, fakturáciu predplatného, poplatky za modely a nástroje a kvóty. **Stanovte rozpočet a odstráňte zdroje, ktoré už nepotrebujete.**.
> Pochopenie možností nasadenia
> Serverless API

### znamená, že infraštruktúru na odvodzovanie prevádzkuje Microsoft. V rámci tejto

**možnosti** nasadenia Standard sa účtujú za token, zatiaľ čo nasadenia
Provisioned **rezervujú priepustnosť.** Možnosti Global, Data Zone a geograficky založené možnosti ovplyvňujú **miesto spracovania odvodzovania. Kapacita Provisioned zvyčajne nie je na toto cvičenie potrebná.** Spravované výpočtové prostredie je samostatná možnosť pre modely, ktoré potrebujú vyhradené výpočtové prostriedky.
Pozrite si
porovnanie typov nasadenia
Verzia modelu router
je GA a vyberá z podporovaných základných [modelov. Nenahrádza kontrolu kompatibility nástrojov ani vyhodnocovanie výsledkov.](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Pre túto lekciu použite konkrétne nasadenie, aby sa výsledky porovnávali jednoduchšie.**, Používali ste predtým GitHub Models? Tu je postup prechodu `2025-11-18`Služba bola ukončená
30. júla 2026
vrátane jej rozhrania API na odvodzovanie. Vytvorte projekt Foundry, nasaďte

> [!NOTE]
> **model, nahraďte koncový bod a starý prístupový token k modelu nahraďte overovaním Entra ID..** Odstráňte starý tajný kľúč na prístup k modelu zo svojho prostredia.
> **Pozrite si**, oficiálnu príručku na migráciu
> Nasledujúce porovnanie znázorňuje migráciu,
> nejde o spustiteľný príklad staršej verzie
> Úplný [príklad prístupu k modelu](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

načíta **, overí prístup,**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

zavolá nasadený model a zatvorí jeho klientov. Koncové body projektov a zdrojov [sa líšia: cestu projektu nepridávajte ku koncovému bodu zdroja odhadom.](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) Alternatíva s kľúčom API `.env`existujúce ukážky kurzu používajúce koncový bod zdroja môžu odovzdať kľúč z
klientovi OpenAI.
Tu to nie je predvolená možnosť. Kľúč neodovzdávajte ako prihlasovací údaj Entra a nepredpokladajte, že

**kľúč zdroja poskytuje prístup k rozhraniam API na správu agentov projektu.:** Microsoft Agent Framework `/openai/v1/`
Microsoft Agent Framework `AZURE_INFERENCE_CREDENTIAL` je open source rámec spoločnosti Microsoft pre agentov a pracovné postupy viacerých agentov v jazykoch Python a
.NET. Je to odporúčaný východiskový bod tejto lekcie pre vývoj s kódom v ekosystéme Microsoft.
Rámec sa spúšťa vo vašej aplikácii; jeho výber automaticky nehostuje váš

## kód ani neuchováva váš stav.

[Nastavenie tejto lekcie](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Pre nové prostredie použite
Python 3.14.11
;
Python 3.12

### je minimálna verzia kurzu.

Ponechajte pripnuté balíky Agent Framework z tejto lekcie v samostatnom virtuálnom **prostredí namiesto ich miešania so závislosťami koreňového adresára kurzu.** Vytvorte a aktivujte virtuálne prostredie pomocou **pokynov na lokálne nastavenie** a potom spustite:
Skopírujte
do

v adresári tejto lekcie `17-ai-agents`a nastavte
[a](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)na koncový bod projektu a názov nasadenia.

```bash
python -m pip install -r python/requirements.txt
```

Kľúč API modelu nie je potrebný. Skripty Python načítajú presne tento súbor bez [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) prepísania existujúcich premenných prostredia. `.env` **Príklady pripínajú verzie**, a
`FOUNDRY_PROJECT_ENDPOINT` . Pred aktualizáciou skontrolujte `FOUNDRY_MODEL` balík PyPI
a
repozitár upstream

: verzie balíkov nie sú všetky rovnaké. `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` Jeden agent s typovaným funkčným nástrojom
`python-dotenv==1.2.4`Spustite úplný
[príklad v jazyku Python](https://pypi.org/project/agent-framework-foundry/1.16.2/)
Funkcia [vracia malú, jasne označenú](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
fiktívnu vzdelávaciu smernicu. Dekorátor, anotácia parametra a reťazec dokumentácie

### opisujú nástroj pre model.

sa pripája k vášmu projektu pomocou [obsluhuje cyklus volania nástroja.](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Ide o nástroj iba na čítanie s pevným obsahom, nie o živú službu školských smerníc. `get_course_policy(topic: str) -> str` V skutočnej aplikácii overujte argumenty nástroja a presadzujte v ňom oprávnenia prihláseného používateľa
nezávisle od pokynov modelu. `@tool` Pre ekvivalentný príklad v .NET nainštalujte
súpravu SDK .NET 8 alebo novšiu `FoundryChatClient` a potom v adresári
`AzureCliCredential`; `Agent` spustite:

Program.cs
používa
a

a načíta rovnakú lekciu **.Súbor**, projektu
`17-ai-agents`pripína verzie

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[1.21.0 a](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) Balík NuGet `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` zabezpečuje základné závislosti Agent Framework. `DefaultAzureCredential`Vlákna, relácie a trvalé ukladanie `.env`.
Staršie návody nazývajú kontajner konverzácie [vlákno](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) V aktuálnom rozhraní API Agent Framework je to `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` AgentSession `dotenv.net` 4.2.0.
Reláciu opakovane používajte v ďalších ťahoch; inak [následná požiadavka nemusí mať kontext.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Príklad v jazyku Python vytvorí reláciu pomocou

### , vykoná dva ťahy,

serializuje ju pomocou *a obnoví pomocou*. Spustite ho znova, aby ste pokračovali v uloženej relácii. Ekvivalent v .NET vytvorí reláciu pomocou
, serializuje ju pomocou **a obnoví pomocou**. Príklady ukladajú stav do ignorovaného adresára
tejto lekcie. Je to

praktická pomôcka na učenie, `agent.create_session()`nie návrh trvalého ukladania pre viacerých používateľov
Chráňte a šifrujte `session.to_dict()` produkčné úložisko, nastavte limity uchovávania a pred `AgentSession.from_dict()`.
obnovením konverzácie overte vlastníctvo používateľa a
`CreateSessionAsync()`tenanta. Lokálna relácia môže odkazovať na históriu na strane servera; uloženie `SerializeSessionAsync()` tohto odkazu nie je samostatnou zálohou údajov služby.
`DeserializeSessionAsync()`.

Pozrite si `.state` pokyny na ukladanie relácií
MCP a hostované nástroje **Voliteľný**. príklad nástrojov
predstavuje dve odlišné možnosti:/Code interpreter
spúšťa Python v prostredí spravovanom službou, nie na vašom
prenosnom počítači. Dokáže vypočítať štatistiky alebo vytvoriť graf a účtujú sa zaň samostatné poplatky.
Príklad používa [Model Context Protocol](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP

sprístupňuje nástroje prostredníctvom štandardného rozhrania. [určuje Foundry, aby zavolal vzdialený server MCP.](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) Príklad povoľuje iba

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**na verejnom serveri Microsoft Learn** a výslovne povoľuje automatické vykonávanie tohto vyhľadávania iba na čítanie. Neposkytuje
prístup k ľubovoľným nástrojom ani súkromným údajom. Vzdialený server MCP musí stále
niekto prevádzkovať: hostované `FoundryChatClient.get_code_interpreter_tool()`.

**vykonávanie nástrojov (neznamená, že Foundry hostuje každý)** server MCP tretej strany.
`FoundryChatClient.get_mcp_tool()` Pri nástrojoch s vedľajšími účinkami vyžadujte schválenie a pred vykonaním implementujte celý proces
schvaľovania. Nikdy nepoužívajte plošné automatické schvaľovanie pre nedôveryhodný server MCP. `microsoft_docs_search` Pozrite si
hostované nástroje MCP
Pracovné postupy viacerých agentov
Aktuálne nástroje na tvorbu orchestrácie v Pythone sú *a* v
Sekvenčné spracovanie odovzdáva kontext v rámci kanála; súbežné spracovanie rozdeľuje kontext na vetvy

.
.
. [.](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### .

. `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` . `GroupChatBuilder` . `agent_framework.orchestrations`.
.
výstup; odovzdanie prenáša riadenie; skupinový chat koordinuje spoločnú diskusiu.
Pozrite si [kurz o sekvenčnom pracovnom postupe](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
pred pridaním zložitejších vzorov.

Kompletný [príklad obchodného stretnutia](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) používa sekvenčný
pracovný postup: vedúci výučby, vedúci inžinierstva a potom predseda. Každý účastník vidí
predchádzajúcu diskusiu a predseda zhrnie nevyriešené otázky namiesto toho, aby
predstieral, že bolo schválené obchodné rozhodnutie.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Pozorovateľnosť pomocou OpenTelemetry

Agent Python a pracovný postup volajú `configure_otel_providers()`. Ak chcete skontrolovať stopy
lokálne, nastavte `ENABLE_CONSOLE_EXPORTERS=true` v lekcii `.env`. V prípade kolektora
nakonfigurujte `OTEL_EXPORTER_OTLP_ENDPOINT` a príslušné overenie exportéra.
Zachytávanie citlivého obsahu ponechajte vypnuté: výzvy, údaje študentov a výsledky nástrojov
môžu obsahovať osobné údaje.

Pripojenie služby Application Insights k projektu Foundry **neznamená** automatické instrumentovanie vašej
lokálnej aplikácie. Nakonfigurujte exportér aplikácie tak, aby odosielal jej
stopy, a pomocou vyhodnocovania sledovania vo Foundry/skontrolujte výber nástrojov, zlyhania, latenciu,
náklady a kvalitu odpovedí. Postupujte podľa príručky na [pozorovateľnosť v jazykoch Python a .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je spravovaná platforma na vytváranie, nasadzovanie a prevádzku agentov. Agent s **výzvou
agenta** uchováva verzovanú definíciu (modelu, pokynov a nástrojov) vo Foundry.
Vlastný **hosťovaný agent** zabalí váš vlastný kód, aby sa spúšťal v infraštruktúre spravovanej službou Foundry.
Dočasný agent, **napríklad náš príklad s Agent Framework,**, uchováva svoju definíciu
vo vašej aplikácii a pritom volá rozhranie Responses API projektu Foundry.

Spravovaného agenta s výzvou vyberte vtedy, keď postačuje model, pokyny a spravované nástroje.
Vlastný proces Agent Framework vyberte vtedy, keď potrebujete vlastnú aplikačnú
logiku, lokálne nástroje alebo kontrolu nad hosťovaním. Tieto možnosti môžu zdieľať modely a
nástroje na strane služby; nejde o konkurenčné súpravy SDK.

### Vytvorenie agenta v projekte

Na portáli Foundry otvorte svoj projekt a jeho stránku **Agents** a vytvorte agenta s výzvou,
vyberte svoje nasadenie, pridajte pokyny a vyskúšajte ho na ihrisku.
Pridajte iba potrebné nástroje a pripojenia. Označenia na portáli sa môžu meniť;
[stručný návod na agenta s výzvou](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
obsahuje aktuálny postup.

Ekvivalent v súprave SDK:

```bash
python python/managed_agent.py
```

Kompletný [príklad](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) používa `AIProjectClient`,
`PromptAgentDefinition` a `project.agents.create_version()`. Vytvorí agenta výučby s jedinečným názvom, výslovne nasmeruje jeho koncový bod Responses na novú
verziu, vykoná dve kolá a následne odstráni jeho konverzáciu, odpovede a dočasného agenta.
Nenasadzuje vašu lokálnu funkciu nástroja:
lokálny kód musí zostať v aplikácii volajúceho alebo byť hosťovaný samostatne.
Lokálny kód musí zostať v aplikácii volajúceho alebo byť hosťovaný samostatne.

### Správy a životný cyklus vykonávania

V prípade **nových agentov**, vytvorte verziu agenta, vytvorte **konverzáciu**, a odošlite
vstup pomocou **Responses**. Konverzácia uchováva správy a ďalšie položky vrátane
volaní nástrojov/a výsledkov; odpoveď predstavuje vykonanie a jeho výstup. Pri následnej požiadavke znova použite
ID konverzácie. Odpoveď, ktorá vyžaduje lokálny nástroj alebo schválenie, nie je
dokončená, kým volajúca aplikácia neposkytne požadovaný výsledok alebo schválenie.

Stále sa môžete stretnúť s pojmami **vlákna, správy a spustenia** v *klasickom (Foundry)*:
vytvorte vlákno, pridajte používateľskú správu, vytvorte spustenie, spracujte požadované akcie a
skontrolujte dokončenie alebo/zlyhanie ešte pred čítaním správ asistenta. Nemiešajte tieto
objekty SDK ani volania životného cyklu s aktuálnymi príkladmi/konverzácií a Responses.
Nový vývoj tu využíva
[stručný návod k rozhraniu Responses API projektu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vstavané nástroje a pripojenia

Nasledujúce možnosti nástrojov sú podľa aktuálnej dokumentácie všeobecne dostupné (GA), okrem výslovne
označených ako ukážkové verzie. Skontrolujte požiadavky každého
nástroja na model/a oblasť, ako aj povolenia pripojenia; všeobecná dostupnosť služby
neznamená, že sú všeobecne dostupné aj všetky súvisiace funkcie.

| Nástroj | Účel a obmedzenia dostupnosti |
| --- | --- |
| [Vyhľadávanie v súboroch](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Získavanie informácií z nahraných súborov/a vektorových úložísk; spravujte povolenia na nahrávanie a náklady na úložisko. |
| [Interpret kódu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Spúšťanie Pythonu v spravovanom prostredí; účtujú sa dodatočné poplatky. |
| [Ukotvenie pomocou Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ukotvite odpovede vo verejne dostupných informáciách z webu a zachovajte citácie. Bing Custom Search je **(ukážková verzia)** a v tomto prípade sa nepoužíva. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Získavanie informácií z pripojeného vyhľadávacieho indexu; za vyhľadávací prostriedok a povolenia na jeho údaje zodpovedáte vy. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Sprístupnenie operácií z podporovanej špecifikácie OpenAPI; nakonfigurujte overovanie a obmedzte povolené operácie. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Pripojenie vzdialených serverov nástrojov pomocou výslovných zoznamov povolených položiek a zásad schvaľovania. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Pripojte svoju hosťovanú obchodnú logiku prostredníctvom zdokumentovaného nástroja založeného na fronte alebo servera MCP; funkciu nasaďte a zabezpečte samostatne. |

[Typ nástroja A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podporuje protokol 1.0 a je všeobecne dostupný. Staršia `a2a_preview` integrácia zostáva
**(ukážkovou verziou)**. Pripojenie iného agenta deleguje prácu cez koncový bod; neposkytuje
rovnakú sémantiku vykonávania ako sekvenčný pracovný postup v rámci jedného procesu.
Cvičenie s viacerými agentmi v tejto lekcii ponechajte v Agent Framework namiesto kopírovania
príkladov klasických prepojených agentov do novej súpravy SDK.

### Identita, bezpečnosť a vyhodnocovanie

Pre pracovné zaťaženia používajte Entra ID, obmedzené roly a spravované identity. Oprávnenie volajúceho
vyvolať agenta automaticky nepovoľuje prístup k následným údajom, ktoré agent používa.
Identity pripojení nástrojov a prístup k údajom konfigurujte zámerne.

Foundry poskytuje bezpečnostné mechanizmy na ochranu obsahu, sledovanie/a možnosti vyhodnocovania.
Vyhodnocujte úspešnosť úloh, ukotvenie, nevhodné zverejnenie, výber nástrojov a
obnovu po zlyhaní, nielen plynulosť odpovedí. Filtre obsahu nenahrádzajú autorizáciu
nástrojov ani kontrolu človekom.

Agent Framework sa integruje s touto službou prostredníctvom `FoundryChatClient` a jej
integrácií spravovaných agentov. Ak potrebujete spravovaný koncový bod pre vlastný pracovný postup,
postupujte podľa [príručky k hosťovaným agentom Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
a nepredpokladajte, že vytvorením definície agenta s výzvou sa nahrá kód Python alebo .NET.

## Ďalšie rámce, s ktorými sa môžete stretnúť

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** poskytuje
stavové grafy, trvalé vykonávanie a riadenie s možnosťou zapojenia človeka. Je to grafová
možnosť, ktorú sa môžete naučiť namiesto bývalého zastaraného návodu na vykonávač LangChain v tejto lekcii.
Dokáže volať Foundry Models prostredníctvom príslušnej integrácie modelu.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** poskytuje agentov,
nástroje a odovzdávanie riadenia. Môže používať kompatibilné koncové body Foundry Models, ale musíte
overiť podporu rozhrania API pre vybraný model a samostatne nakonfigurovať sledovanie, namiesto
predpokladu, že všetky možnosti hostované službou OpenAI sú dostupné aj na inom koncovom bode.

## Zodpovedná AI: ponechajte ľudí pod kontrolou

- **Schvaľovanie so zapojením človeka**: vyžaduje výslovné schválenie pred odoslaním správ,
  zmenou záznamov, míňaním peňazí alebo zverejnením odporúčaní. Schválenie vynucujte v kóde,
  nielen v systémovej výzve.
- **Povolenia nástrojov**: začnite prístupom iba na čítanie, povoľte len nástroje a operácie zo zoznamu povolených položiek, overujte
  argumenty a uplatňujte princíp najmenších oprávnení. Tajomstvá uchovávajte mimo výziev a výstupov nástrojov.
- **Vkladanie pokynov do výziev**: Dokumenty, webové stránky a výsledky MCP sú nedôveryhodné údaje.
  Ignorujte vložené pokyny na odhalenie tajomstiev, zmenu zásad alebo volanie nesúvisiacich
  nástrojov. Testujte tieto útoky a obmedzte ich dosah, aj keď model naletí.
- **Vyhodnocovanie**: vytvorte malú sadu realistických aj nepriateľských úloh, skontrolujte stopy,
  merajte úspešné výsledky a stanovte limity času,/volaní nástrojov a/nákladov. Znova vyhodnoťte po
  zmene modelu, výzvy, nástroja alebo verzie rámca.

## Zadanie

Vytvorte aplikáciu, ktorá simuluje obchodné stretnutie medzi oddeleniami
vzdelávacieho startupu. Začnite súborom [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) a nasadením modelu Foundry.

1. Predstavte nápad na produkt. Určte odlišné priority pre výučbu, inžinierstvo a financie.
2. Použite sekvenčné orchestrácie Agent Framework, aby každé oddelenie kládlo užitočné
   nadväzujúce otázky. Nechajte predsedu zachovať nezhody a uviesť nezodpovedané otázky.
3. Pridajte typovaný funkčný nástroj iba na čítanie, napríklad fiktívne vyhľadávanie pravidiel kurzov.
   Uložte a obnovte konverzáciu a skontrolujte jej stopu.
4. Vyhodnoťte aspoň tri návrhy vrátane nereálneho rozpočtu a požiadavky
   týkajúcej sa citlivých údajov študentov. Rozhodnutia ponechajte v poradnej rovine: agenti nemôžu
   schvaľovať výdavky ani kontaktovať študentov.

**Rozširujúca úloha:** Nasaďte pracovný postup stretnutia ako hosťovaného agenta Foundry podľa
vyššie uvedenej príručky na hosťovanie alebo vytvorte spravovaného agenta s výzvou, ktorý zhrnie stretnutie.
Zdokumentujte, ktorý kód sa spúšťa vo vašej aplikácii a ktorý vo Foundry. Po dokončení odstráňte
testovacích agentov, uložené konverzácie a nepoužívané spoplatnené prostriedky.

## Kľúčové poznatky

- Agent je model so stavom a nástrojmi, obmedzený povoleniami vašej aplikácie.
- Začnite jedným agentom Agent Framework a Entra ID; pracovné postupy zaveďte, až keď budú potrebné.
- Foundry Models poskytuje nasadenia; Foundry Agent Service pridáva spravované možnosti agentov.
- Stav ukladajte zámerne, sledujte volania nástrojov a vyhodnocujte kvalitu aj bezpečnosť.
- Pri nových agentoch Foundry uprednostňujte aktuálne rozhrania/API Conversations a Responses.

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