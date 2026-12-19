[![Video lekce o agentech AI (natočené před touto aktualizací z prosince 2026)](../../../translated_images/cs/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Vytváření agentů AI

## Úvod

Agent AI kombinuje jazykový model s nástroji a stavem konverzace. Místo pouhého
navrhování, co dělat, může agent zvolit dostupný nástroj, prohlédnout si jeho výsledek a
rozhodnout, co udělat dál. Vy, vývojář, určujete, jaké akce může provádět.

Tato lekce se věnuje třem vzájemně se doplňujícím stavebním blokům na platformě Microsoft:

- **Microsoft Agent Framework**: pro psaní a orchestraci agentů v Pythonu nebo .NET.
- **Foundry Agent Service**: pro využití spravované služby s definicemi agentů, konverzacemi a nástroji.
- **Microsoft Foundry Models**: pro vyhledávání a nasazování modelů, které vaši agenti používají.

Původní video představuje dřívější frameworky. Aktuální implementaci najdete v
následujících příkladech. Informace o produktech a balíčcích byly ověřeny **4. prosince 2026**.

## Cíle výuky

Po absolvování této lekce budete umět:

- Vysvětlit **definici agenta: LLM + stav + nástroje** .
- Vytvořit agenta pomocí Agent Framework s typovaným funkčním nástrojem a ověřováním pomocí Microsoft Entra ID.
- Zachovat stav konverzace a koordinovat více agentů.
- Rozhodnout se mezi spuštěním vlastní aplikace agenta a využitím Foundry Agent Service.
- Vyhodnocovat chování agentů a chránit nástroje pomocí oprávnění a lidského schválení.

## Co jsou agenti AI?

**Agenti AI umožňují velkým jazykovým modelům (LLM) provádět úlohy tím, že jim poskytnou přístup
ke stavu a nástrojům.**

![Agent kombinuje jazykový model, stav konverzace a nástroje, aby mohl reagovat na požadavek uživatele.](../../../translated_images/cs/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Velký jazykový model** – Model interpretuje požadavek a navrhne další akci.
Výchozí text kurzu používá `gpt-6-luna` (verze Azure `2026-09-22`), nasazenou pod
názvem, který si zvolíte. Její zveřejněné ukončení podpory je stanoveno na **11. března 2028**. Označení GA
nepotvrzuje dostupnost ve všech oblastech, kompatibilitu s nástroji ani záruku šesti měsíců.
Řiďte se [kontrolou životního cyklu poskytovatele](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
a pak ověřte kompatibilitu nástrojů agenta a stavu konverzace z této lekce ve svém nasazení.
Pro uvažování s nástroji použijte Responses; volání funkcí v Chat Completions vyžadují
`reasoning_effort="none"` pro tento model.

**Stav** – Historie konverzace, výsledky nástrojů a data aplikace poskytují kontext
pro další tah. Stav není totéž co trénování modelu a
automaticky se nezachová po restartu procesu.

**Nástroje** – Funkce, vyhledávací služby, rozhraní API nebo jiní agenti provádějí konkrétní úlohy.
Model požádá o volání nástroje; vaše aplikace nebo služba ho provede.
Poskytnutí nástroje modelu mu nedává oprávnění obcházet řízení přístupu vaší aplikace.

## Kdy používat agenty

Agenti se hodí, když další krok závisí na informacích zjištěných během úlohy.
Vzdělávací asistent může vyhledat pokyny ke kurzu, ověřit předpoklady lekce a
položit studentovi upřesňující otázku. Agent podpory může diagnostikovat problém a připravit
požadavek, který schválí člověk.

Pro pevný výpočet nebo předvídatelnou posloupnost použijte běžný kód. Pokud potřebujete jen odpověď podloženou dokumenty, použijte vyhledávání a
jediné volání modelu. Více agentů zvyšuje latenci, náklady i počet možných selhání: začněte s jedním a přidejte další jen z jasného důvodu.
Více agentů zvyšuje latenci, náklady i počet možných selhání: začněte s jedním a přidejte další jen z jasného důvodu.

| Vaše potřeba | Vhodný začátek | Co provozujete |
| --- | --- | --- |
| Vlastní logika v Pythonu/nebo .NET, explicitní pracovní postupy a místní nástroje | Microsoft Agent Framework | Vaši aplikaci, hosting, úložiště stavu a telemetrii |
| Spravované definice agentů, nástroje a konverzace na straně služby | Foundry Agent Service | Konfiguraci agentů, přístup, vyhodnocování a připojené prostředky; Foundry provozuje službu agentů |
| Existující aplikaci založenou na grafech nebo jiné ekosystémové řešení | Jiné frameworky, například LangGraph | Vaši aplikaci a integrace frameworku; Foundry může nadále poskytovat modely |

Tyto možnosti se vzájemně nevylučují. Agent Framework může volat Foundry Agent Service
a kód Agent Framework lze zabalit jako hostovaného agenta Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
nabízí katalog modelů od Microsoftu, OpenAI a dalších poskytovatelů. V kartě
modelu si ověřte jeho licenci, životní cyklus, podporovaná rozhraní API, volání nástrojů, oblasti a ceny.
Nepředpokládejte, že změnou názvu modelu zůstane chování agenta zachováno.

### Nasazení modelu a ověřování

1. Postupujte podle pokynů k [nastavení poskytovatele v kurzu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   a [rychlého průvodce prostředkem Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   a vytvořte prostředek a projekt Foundry ve svém předplatném Azure.
2. V [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   vyberte `gpt-6-luna` verzi `2026-09-22` a nasaďte ji pomocí dostupného nasazení **Global Standard** .
   Zaznamenejte si **název nasazení**, , nikoli pouze ID modelu v katalogu.
3. Zkopírujte **koncový bod projektu** ze stránky přehledu/na uvítací stránce projektu. Vypadá takto:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Požádejte správce o přiřazení role **Foundry User** v odpovídajícím oboru Foundry (dříve nazývané **Azure AI User**) v odpovídajícím oboru Foundry
   pro vyvolávání modelů a agentů. Vytváření prostředků nebo nasazení vyžaduje další
   oprávnění; viz [požadavky rychlého průvodce](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Nainstalujte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   spusťte `az login`a pomocí příkazu vyberte požadované předplatné `az account set --subscription <subscription-id>`.
   Příklady používají `AzureCliCredential` lokálně. V Azure upřednostněte záměrně
   nakonfigurovanou spravovanou identitu před relací CLI vývojáře.

> [!IMPORTANT]
> Foundry usnadňuje zkoumání modelů, **ale neslibuje bezplatné odvozování**.
> Před spuštěním příkladů ověřte nárok na zkušební verzi, fakturaci předplatného, poplatky za modely a nástroje i kvóty.
> Stanovte rozpočet a odstraňte prostředky, které už nepotřebujete.

### Seznamte se s možnostmi nasazení

**Serverless API** znamená, že infrastrukturu pro odvozování provozuje Microsoft. V rámci této
možnosti **Standard** účtuje poplatky za tokeny, zatímco nasazení **Provisioned** vyhrazují kapacitu propustnosti.
Možnosti Global, Data Zone a výběr podle zeměpisné oblasti určují,
kde probíhá odvozování. Pro toto cvičení vyhrazenou kapacitu obvykle nepotřebujete.
Spravovaný výpočetní výkon je samostatná možnost pro modely vyžadující vyhrazený výpočetní výkon.
Viz [porovnání typů nasazení](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Verze**, směrovače modelů `2025-11-18`je GA a vybírá z podporovaných podkladových
modelů. Nenahrazuje ověřování kompatibility s nástroji ani vyhodnocování výsledků.
V této lekci použijte konkrétní nasazení, aby se výsledky porovnávaly snáze.

> [!NOTE]
> **Používali jste dříve GitHub Models? Tady je postup přechodu.** Služba byla ukončena
> **30. července 2026**, včetně jejího rozhraní API pro odvozování. Vytvořte projekt Foundry, nasaďte
> model, nahraďte koncový bod a starý přístupový token k modelu nahraďte ověřováním pomocí Entra ID.
> Odstraňte starý tajný klíč pro přístup k modelu z prostředí.
> Viz [oficiální průvodce migrací](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Následující text představuje srovnání pro migraci, **nikoli spustitelný příklad pro starší verzi**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Kompletní příklad [přístupu k modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) načte `.env`, provede ověření,
zavolá nasazený model a zavře své klienty. Koncové body projektu a prostředku
se liší: cestu projektu nepřidávejte ke koncovému bodu prostředku odhadem.

**Alternativa s klíčem API:** Stávající ukázky kurzu využívající `/openai/v1/`
koncový bod prostředku mohou předat klíč z `AZURE_INFERENCE_CREDENTIAL` klientovi OpenAI.
Toto zde není výchozí postup. Nepředávejte klíč jako přihlašovací údaj Entra a nepředpokládejte, že
klíč prostředku poskytuje přístup k rozhraním API pro správu agentů projektu.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
je open source framework společnosti Microsoft pro agenty a pracovní postupy s více agenty v Pythonu a
.NET. Pro tuto lekci jde o doporučený výchozí bod pro vývoj agentů s kódem Microsoftu.
Framework běží ve vaší aplikaci; jeho výběr neznamená, že bude váš
kód automaticky hostován nebo že se váš stav bude ukládat.

### Příprava prostředí pro tuto lekci

Použijte **Python 3.14.11** pro nové prostředí; **Python 3.12** je minimální verze požadovaná kurzem.
Připnuté balíčky Agent Framework z této lekce ponechte v samostatném virtuálním
prostředí, nemíchejte je se závislostmi v kořenovém adresáři kurzu.

Vytvořte a aktivujte virtuální prostředí z adresáře `17-ai-agents`, postupujte podle
[pokynů k místnímu nastavení](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)a spusťte:

```bash
python -m pip install -r python/requirements.txt
```

Zkopírujte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` **v adresáři této lekce**, a nastavte
`FOUNDRY_PROJECT_ENDPOINT` a `FOUNDRY_MODEL` na koncový bod projektu a název nasazení
. Není potřeba žádný klíč API modelu. Skripty v Pythonu načítají právě tento soubor, aniž by
přepisovaly existující proměnné prostředí.

Příklady připínají verze `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` a
`python-dotenv==1.2.4`. Před aktualizací zkontrolujte
[balíček na PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
a [repozitář upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
, protože verze balíčků nejsou vždy totožné.

### Jeden agent s typovaným funkčním nástrojem

Spusťte kompletní [příklad v Pythonu](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkce `get_course_policy(topic: str) -> str` vrací stručné, jasně označené
smyšlené zásady vzdělávací instituce. Dekorátor, `@tool` anotace parametru a řetězec dokumentace
popisují nástroj modelu. `FoundryChatClient` se připojí k vašemu projektu pomocí
`AzureCliCredential`; `Agent` obsluhuje smyčku volání nástroje.

Jde o nástroj pouze pro čtení s pevným obsahem, nikoli o živou službu školních zásad.
Ve skutečné aplikaci ověřujte argumenty nástroje a vynucujte oprávnění
přihlášeného uživatele přímo v nástroji, nezávisle na pokynech modelu.

Pro ekvivalentní příklad v .NET nainstalujte **.sadu SDK NET 8 nebo novější**, a potom z adresáře
`17-ai-agents`spusťte:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) používá `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` a `DefaultAzureCredential`a načítá tutéž lekci `.env`.
Soubor [projektu](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) připíná verze `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 a `dotenv.net` 4.2.0.
Balíček [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
přináší základní závislosti Agent Framework.

### Vlákna, relace a trvalé ukládání

Starší návody označují kontejner konverzace jako *vlákno*. V aktuálním rozhraní API Agent
Framework jde o objekt **AgentSession**. Relaci používejte opakovaně pro jednotlivé tahy; jinak
může následný dotaz postrádat kontext.

Příklad v Pythonu vytvoří relaci pomocí `agent.create_session()`, provede dva tahy,
serializuje ji pomocí `session.to_dict()` a obnoví pomocí `AgentSession.from_dict()`.
Spusťte jej znovu a pokračujte v uložené relaci. Ekvivalentní příklad v .NET vytvoří relaci pomocí
`CreateSessionAsync()`, serializuje ji pomocí `SerializeSessionAsync()` a obnoví pomocí
`DeserializeSessionAsync()`.

Příklady ukládají stav do ignorovaného adresáře `.state` lekce. Jde o
praktickou pomůcku pro výuku, **nikoli o návrh trvalého úložiště pro více uživatelů**. Chraňte a šifrujte
produkční úložiště, nastavte limity uchovávání a před/obnovením konverzace ověřte, že uživatel patří do správného tenanta.
Místní relace může odkazovat na historii uloženou na straně serveru; uložení
tohoto odkazu není nezávislou zálohou dat služby.
Viz [pokyny k ukládání relací](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP a hostované nástroje

Příklad [s volitelnými nástroji](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) představuje dvě odlišné možnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** spouští Python v prostředí spravovaném službou, nikoli na vašem
notebooku. Může počítat statistiky nebo vytvářet grafy; za nástroje se účtují samostatné poplatky.
Příklad používá `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** zpřístupňuje nástroje prostřednictvím standardního rozhraní.
`FoundryChatClient.get_mcp_tool()` říká Foundry, aby zavolalo vzdálený server MCP.
Příklad povoluje pouze `microsoft_docs_search` na veřejném serveru Microsoft Learn
a výslovně povoluje automatické spuštění tohoto vyhledávání pouze pro čtení. Neposkytuje
přístup k libovolným nástrojům ani soukromým datům. Vzdálený server MCP musí stále
někdo provozovat: hostované *spouštění nástrojů* neznamená, že Foundry hostuje každý
server MCP třetí strany.

U nástrojů s vedlejšími účinky vyžadujte schválení a před spuštěním implementujte
celý proces jeho vyřízení. U nedůvěryhodného serveru MCP nikdy nepovolujte plošné automatické schvalování.
Viz [hostované nástroje MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Pracovní postupy s více agenty

Aktuální nástroje pro orchestraci v Pythonu jsou `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` a `GroupChatBuilder` v `agent_framework.orchestrations`.
Sekvenční zpracování předává kontext dál v rámci posloupnosti; souběžné zpracování rozděluje
rozděluje práci; předání předává řízení; skupinový chat koordinuje společnou diskusi.
Viz [kurz o sekvenčních pracovních postupech](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
než přidáte složitější vzory.

Kompletní [příklad obchodní schůzky](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) využívá sekvenční
pracovní postup: vedoucí výuky, vedoucí vývoje a poté předsedající. Každý účastník vidí
předchozí diskusi a předsedající shrne nevyřešené otázky, místo aby
předstíral, že bylo schváleno obchodní rozhodnutí.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Pozorovatelnost pomocí OpenTelemetry

Agent Python a pracovní postup volají `configure_otel_providers()`. Chcete-li prozkoumat trasování
lokálně, nastavte `ENABLE_CONSOLE_EXPORTERS=true` v lekci `.env`. Pro kolektor
nakonfigurujte `OTEL_EXPORTER_OTLP_ENDPOINT` a odpovídající ověřování exportéru.
Nechte zachycování citlivého obsahu vypnuté: výzvy, údaje o studujících a výsledky nástrojů
mohou obsahovat osobní údaje.

Připojení Application Insights k projektu Foundry **ne** instrumentuje vaši
lokální aplikaci automaticky. Nakonfigurujte exportér aplikace tak, aby odesílal její
trasovací data, a použijte trasování ve Foundry/k vyhodnocení výběru nástrojů, chyb, latence,
nákladů a kvality odpovědí. Postupujte podle příručky pro pozorovatelnost [pro Python a .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je spravovaná platforma pro vytváření, nasazování a provoz agentů. Agent založený na **výzvě
ukládá verzovanou definici** v projektu Foundry. (model, pokyny a nástroje) v projektu Foundry.
Hostovaný **agent** zabalí váš vlastní kód, aby běžel na infrastruktuře spravované Foundry.
Dočasný **agent**, jako je náš příklad Agent Framework, uchovává svou definici
v aplikaci a přitom volá rozhraní Responses API projektu Foundry.

Zvolte spravovaného agenta založeného na výzvě, pokud vám stačí model, pokyny a spravované nástroje.
Zvolte vlastní proces Agent Framework, pokud potřebujete vlastní aplikační
logiku, místní nástroje nebo kontrolu nad hostingem. Tyto možnosti mohou sdílet modely a
nástroje na straně služby; nejde o konkurenční sady SDK.

### Vytvoření agenta v projektu

Na portálu Foundry otevřete svůj projekt a stránku **Agents** a vytvořte agenta založeného na výzvě,
vyberte nasazení, přidejte pokyny a vyzkoušejte ho na hřišti.
Přidejte pouze nástroje a připojení, která potřebuje. Popisky na portálu se mohou měnit;
[rychlý úvod k agentovi založenému na výzvě](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
obsahuje aktuální postup.

Ekvivalent v sadě SDK:

```bash
python python/managed_agent.py
```

Tento [kompletní příklad](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) používá `AIProjectClient`,
`PromptAgentDefinition` a `project.agents.create_version()`. Vytvoří
jedinečně pojmenovaného výukového agenta, explicitně nasměruje jeho koncový bod Responses na novou
verzi, spustí dvě kola a následně odstraní jeho konverzaci, odpovědi i dočasného agenta.
Agent nenasazuje vaši místní funkci jako nástroj:
místní kód musí zůstat v volající aplikaci nebo být hostován samostatně.

### Zprávy a životní cyklus vykonávání

U **nových agentů**, vytvořte verzi agenta, vytvořte **konverzaci**, a odešlete
vstup pomocí **Responses**. Konverzace uchovává zprávy a další položky včetně
volání nástrojů/a výsledků; odpověď představuje vykonání a jeho výstup. Pro další zprávu znovu použijte
ID konverzace. Odpověď, která vyžaduje místní nástroj nebo schválení, není dokončena, dokud volající neposkytne požadovaný výsledek nebo schválení.
až volající dodá požadovaný výsledek nebo schválení.

Stále se můžete setkat s pojmy **vlákna, zprávy a běhy** v *klasickém (Foundry)*:
vytvořte vlákno, přidejte zprávu uživatele, vytvořte běh, zpracujte požadované akce a
než přečtete zprávy asistenta, zkontrolujte dokončení/nebo selhání. Nemíchejte tyto
objekty sady SDK ani volání životního cyklu s aktuálními příklady/konverzací a Responses.
Nový vývoj zde se řídí rychlým úvodem k
[rozhraní Responses API projektu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vestavěné nástroje a připojení

Následující nástroje jsou v aktuální dokumentaci obecně dostupné (GA), pokud nejsou výslovně
označené jako preview. U každého nástroje ověřte
požadavky modelu/na oblast a oprávnění připojení; obecná dostupnost služby
neznamená, že jsou obecně dostupné i všechny související funkce.

| Nástroj | Účel a omezení dostupnosti |
| --- | --- |
| [File search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Načítání z nahraných souborů/a vektorových úložišť; spravujte oprávnění k nahrávání a náklady na úložiště. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Spouštění Pythonu ve spravovaném prostředí; účtují se další poplatky. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Zakotvení odpovědí ve veřejných informacích na webu se zachováním citací. Bing Custom Search je **(ve verzi preview)** a zde se nepoužívá. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Načítání z připojeného vyhledávacího indexu; za prostředek vyhledávání a oprávnění k jeho datům odpovídáte vy. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Zpřístupnění operací z podporované specifikace OpenAPI; nakonfigurujte ověřování a omezte dostupné operace. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Připojení ke vzdáleným serverům nástrojů s výslovným seznamem povolených položek a zásadami schvalování. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Připojení hostované obchodní logiky prostřednictvím dokumentovaného nástroje založeného na frontě nebo serveru MCP; funkci nasaďte a zabezpečte samostatně. |

[Typ nástroje A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podporuje protokol 1.0 a je obecně dostupný (GA). Starší `a2a_preview` integrace zůstává ve verzi
**(preview)**. Připojením jiného agenta delegujete práci přes koncový bod; neposkytuje
stejnou sémantiku vykonávání jako sekvenční pracovní postup v rámci jednoho procesu.
Cvičení s více agenty v této lekci ponechte v Agent Framework a nekopírujte
příklady klasických propojených agentů do nové sady SDK.

### Identita, bezpečnost a vyhodnocování

Pro úlohy používejte Entra ID, role s omezeným rozsahem a spravované identity. Oprávnění volajícího
vyvolat agenta automaticky neznamená oprávnění k přístupu k navazujícím datům.
Pečlivě nakonfigurujte identity připojení nástrojů a přístup k datům.

Foundry poskytuje bezpečnostní kontroly obsahu a trasování/a možnosti vyhodnocování.
Vyhodnocujte úspěšnost úloh, zakotvenost, nevhodné zveřejnění informací, výběr nástrojů a
obnovu po chybě, nejen plynulost odpovědí. Filtry obsahu nenahrazují oprávnění nástrojů
ani lidskou kontrolu.

Agent Framework se s touto službou integruje prostřednictvím `FoundryChatClient` a svých
integrací spravovaných agentů. Pokud potřebujete spravovaný koncový bod pro vlastní pracovní postup,
postupujte podle [příručky k hostovanému agentovi Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
a nepředpokládejte, že vytvořením definice agenta založeného na výzvě nahrajete kód Pythonu nebo .NET.

## Další frameworky, se kterými se můžete setkat

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** nabízí
stavové grafy, trvalé vykonávání a řízení s možností zásahu člověka. Jde o grafovou
alternativu, kterou se můžete naučit místo dřívějšího výukového kurzu o zastaralém exekutoru LangChain.
Dokáže volat Foundry Models prostřednictvím příslušné integrace modelu.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** nabízí agenty,
nástroje a předávání řízení. Může používat kompatibilní koncové body Foundry Models, ale musíte
ověřit podporu rozhraní API u vybraného modelu a nakonfigurovat trasování samostatně; nepředpokládejte,
že každá funkce hostovaná OpenAI je dostupná i na jiném koncovém bodě.

## Zodpovědná AI: ponechte lidem kontrolu

- **Schvalování člověkem**: vyžaduje výslovné schválení před odesíláním zpráv,
  změnou záznamů, utrácením peněz nebo zveřejněním doporučení. Schválení vynucujte v kódu,
  nejen v systémové výzvě.
- **Oprávnění nástrojů**: začněte s přístupem pouze pro čtení, povolte jen schválené nástroje a operace, ověřujte
  argumenty a uplatňujte princip nejnižších oprávnění. Uchovávejte tajné údaje mimo výzvy a výstupy nástrojů.
- **Prompt injection**: Dokumenty, webové stránky a výsledky MCP jsou nedůvěryhodná data.
  Ignorujte vložené pokyny ke zveřejnění tajných údajů, změně zásad nebo volání nesouvisejících
  nástrojů. Tyto útoky testujte a omezte jejich dopad, i když je modelu neunikne rozpoznat.
- **Vyhodnocování**: Vytvořte malou sadu realistických i útočných úloh, kontrolujte trasování,
  měřte úspěšné výsledky a stanovte limity času,/volání nástrojů a/nákladů. Znovu vyhodnoťte po
  změně modelu, výzvy, nástroje nebo verze frameworku.

## Zadání

Vytvořte aplikaci, která simuluje obchodní schůzku mezi odděleními
vzdělávacího startupu. Začněte se souborem [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) a nasazením modelu ve Foundry.

1. Navrhněte produktový nápad. Dejte oddělením výuky, vývoje a financí odlišné priority.
2. Použijte sekvenční orchestrace Agent Framework, aby každé oddělení položilo užitečné
   doplňující otázky. Zajistěte, aby předsedající zachoval neshody a vypsal nezodpovězené otázky.
3. Přidejte typovaný nástroj funkce pouze pro čtení, například fiktivní vyhledávání zásad kurzu.
   Uložte konverzaci a obnovte ji, poté zkontrolujte její trasování.
4. Vyhodnoťte alespoň tři návrhy, včetně nerealistického rozpočtu a požadavku
   týkajícího se citlivých údajů o studujících. Rozhodnutí ponechte pouze doporučující: agenti nesmějí
   schvalovat výdaje ani kontaktovat studující.

**Rozšiřující úkol:** Nasaďte pracovní postup schůzky jako hostovaného agenta Foundry podle výše uvedené
příručky k hostování, nebo vytvořte spravovaného agenta založeného na výzvě, který schůzku shrne.
Zdokumentujte, který kód běží ve vaší aplikaci a který ve Foundry. Po dokončení odstraňte
testovací agenty, uložené konverzace a nepoužívané zpoplatněné prostředky.

## Klíčová shrnutí

- Agent je model doplněný o stav a nástroje, omezený oprávněními vaší aplikace.
- Začněte s jedním agentem Agent Framework a Entra ID; pracovní postupy přidávejte jen v případě potřeby.
- Foundry Models poskytuje nasazení; Foundry Agent Service přidává možnosti spravovaných agentů.
- Stav uchovávejte záměrně, sledujte volání nástrojů a vyhodnocujte kvalitu i bezpečnost.
- U nových agentů Foundry upřednostňujte/aktuální rozhraní API conversations a Responses.

## Pokračujte ve studiu

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentace Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentace Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentace Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->