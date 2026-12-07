[![Video lekce o agentech AI (nahráno před touto aktualizací z prosince 2026)](../../../translated_images/cs/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Vytváření agentů AI

## Úvod

Agenti AI kombinují jazykový model s nástroji a stavem konverzace. Agent může nejen
navrhovat, co dělat, ale také vybrat dostupný nástroj, prozkoumat jeho výsledek a
rozhodnout o dalším postupu. Vy jako vývojář určujete, jaké akce smí provádět.

Tato lekce se zabývá třemi vzájemně se doplňujícími stavebními prvky platformy Microsoft:

- **Microsoft Agent Framework**: vytváření a orchestrace agentů v Pythonu nebo .NET.
- **Foundry Agent Service**: použití spravované služby pro definice agentů, konverzace a nástroje.
- **Microsoft Foundry Models**: vyhledávání a nasazování modelů, které vaši agenti volají.

Původní video představuje starší frameworky. Pro aktuální implementaci
použijte níže uvedené příklady. Informace o produktech a balíčcích byly ověřeny **4. prosince 2026**.

## Cíle výuky

Po absolvování této lekce budete umět:

- Vysvětlit definici agenta jako **LLM + stav + nástroje** .
- Vytvořit agenta Agent Framework s typovaným funkčním nástrojem a ověřováním Microsoft Entra ID.
- Zachovat stav konverzace a koordinovat několik agentů.
- Zvolit mezi provozem vlastní aplikace s agentem a použitím Foundry Agent Service.
- Vyhodnocovat chování agentů a chránit nástroje pomocí oprávnění a lidského schvalování.

## Co jsou agenti AI?

**Agenti AI umožňují velkým jazykovým modelům (LLM) plnit úkoly tím, že jim poskytují přístup
ke stavu a nástrojům.**

![Agent kombinuje jazykový model, stav konverzace a nástroje, aby mohl reagovat na požadavek uživatele.](../../../translated_images/cs/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Velký jazykový model** – Model interpretuje požadavek a navrhuje další akci.
Mezi příklady v katalogu Foundry patří `gpt-5-mini` (verze `2025-08-07`),
`gpt-5.4-mini` (verze `2026-03-17`) a `Llama-3.3-70B-Instruct`. Tyto modely jsou
obecně dostupné (GA) v ověřené
[tabulce životního cyklu modelů](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA neznamená dostupnost v každé oblasti ani kompatibilitu s každým nástrojem. Tato lekce
používá výchozí model kurzu, `gpt-5-mini`, nasazený pod vámi zvoleným názvem.

**Stav** – Historie konverzace, výsledky nástrojů a data aplikace poskytují kontext
pro další tah. Stav není totéž co trénování modelu a
automaticky nepřetrvá restart procesu.

**Nástroje** – Funkce, vyhledávací služby, API nebo jiní agenti provádějí konkrétní úkoly.
Model požádá o volání nástroje; vaše aplikace nebo služba je provede.
Poskytnutí nástroje modelu mu nedává oprávnění obcházet řízení přístupu ve vaší aplikaci.

## Kdy používat agenty

Agenti jsou užiteční, když další krok závisí na informacích zjištěných během úkolu.
Vzdělávací asistent může vyhledat pokyny ke kurzu, ověřit předpoklady lekce a
položit studentovi upřesňující otázku. Agent podpory může diagnostikovat problém a připravit
návrh požadavku ke schválení člověkem.

Pro pevně daný výpočet nebo předvídatelnou posloupnost použijte běžný kód. Vyhledávání a
jediné volání modelu použijte, když potřebujete pouze odpověď podloženou dokumenty. Více agentů
zvyšuje latenci, náklady a riziko selhání: začněte s jedním a další přidejte jen z jasného důvodu.

| Vaše potřeba | Vhodný výchozí bod | Co provozujete |
| --- | --- | --- |
| Vlastní logika v Pythonu/.NET, explicitní pracovní postupy a místní nástroje | Microsoft Agent Framework | Vaši aplikaci, hosting, úložiště stavu a telemetrii |
| Spravované definice agentů, nástroje na straně služby a konverzace | Foundry Agent Service | Konfiguraci agentů, přístup, vyhodnocování a připojené prostředky; Foundry provozuje službu agentů |
| Existující grafová aplikace nebo jiný ekosystém | Jiné frameworky, například LangGraph | Vaši aplikaci a integrace frameworku; Foundry může i nadále poskytovat modely |

Tyto možnosti se nevylučují. Agent Framework může volat Foundry Agent Service
a kód Agent Framework lze zabalit jako agenta hostovaného ve Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
poskytuje katalog modelů od Microsoftu, OpenAI a dalších poskytovatelů. Na kartě
modelu si ověřte licenci, životní cyklus, podporovaná API, volání nástrojů, oblasti a ceny.
Nepředpokládejte, že změna názvu modelu zachová chování agenta.

### Nasaďte model a proveďte ověření

1. Postupujte podle [pokynů k nastavení poskytovatele kurzu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   a [rychlého úvodu k prostředku Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   a vytvořte prostředek a projekt Foundry ve svém předplatném Azure.
2. V [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   vyberte `gpt-5-mini` a nasaďte jej s použitím dostupného nasazení **Global Standard** .
   Poznamenejte si **název nasazení**, nikoli pouze ID modelu v katalogu.
3. Zkopírujte **koncový bod projektu** z úvodní stránky/přehledu projektu. Vypadá takto:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Požádejte správce o roli **Foundry User** v příslušném rozsahu Foundry (dříve **Azure AI User**) pro volání modelů a agentů.
   Vytváření prostředků nebo nasazení vyžaduje další
   oprávnění; viz [předpoklady rychlého úvodu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Nainstalujte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   spusťte `az login`a vyberte požadované předplatné pomocí `az account set --subscription <subscription-id>`.
   Příklady lokálně používají `AzureCliCredential` . V Azure upřednostněte záměrně
   nakonfigurovanou spravovanou identitu před relací CLI vývojáře.

> [!IMPORTANT]
> Foundry umožňuje snadno prozkoumávat modely, **neslibuje však bezplatnou inferenci**.
> Před spuštěním příkladů ověřte nárok na zkušební verzi, fakturaci předplatného, poplatky za modely a nástroje i kvóty.
> Nastavte rozpočet a odstraňte prostředky, které již nepotřebujete.

### Seznamte se s možnostmi nasazení

**Serverless API** znamená, že Microsoft provozuje infrastrukturu pro inferenci. V rámci této
možnosti se u nasazení **Standard** účtuje za token, zatímco nasazení **Provisioned** rezervují
kapacitu propustnosti. Volby Global, Data Zone a volby podle geografické oblasti ovlivňují,
kde inference probíhá. Rezervovaná kapacita pro toto cvičení obvykle není nutná.
Spravované výpočetní prostředky představují samostatnou možnost pro modely, které vyžadují vyhrazený výpočetní výkon.
Viz [porovnání typů nasazení](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, ve verzi `2025-11-18`, je obecně dostupný a vybírá z podporovaných podkladových
modelů. Nenahrazuje kontrolu kompatibility nástrojů ani vyhodnocování výsledků.
V této lekci používejte konkrétní nasazení, aby se porovnání snáze interpretovala.

> [!NOTE]
> **Používali jste dříve GitHub Models? Zde je návod k přechodu.** Služba byla ukončena
> **30. července 2026**, včetně jejího API pro inferenci. Vytvořte projekt Foundry, nasaďte
> model, nahraďte koncový bod a starý token pro přístup k modelu nahraďte ověřováním
> pomocí Entra ID. Odstraňte starý tajný údaj pro přístup k modelu ze svého prostředí.
> Viz [oficiální průvodce migrací](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Následuje srovnání pro migraci, **nikoli spustitelný příklad staršího řešení**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Úplný [příklad přístupu k modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) načte `.env`, provede ověření,
zavolá nasazený model a uzavře své klienty. Koncové body projektu a prostředku
se liší: nepřipojujte cestu projektu ke koncovému bodu prostředku odhadem.

**Alternativa s klíčem API:** existující ukázky kurzu používající koncový bod prostředku `/openai/v1/`
mohou klientovi OpenAI předat klíč z `AZURE_INFERENCE_CREDENTIAL` .
Zde to není výchozí postup. Nepředávejte klíč jako přihlašovací údaj Entra a nepředpokládejte,
že klíč prostředku poskytuje přístup k API pro správu agentů projektu.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
je open source framework Microsoftu pro agenty a pracovní postupy s více agenty v Pythonu a
.NET. V této lekci je doporučeným výchozím bodem Microsoftu pro přístup založený na kódu.
Framework běží ve vaší aplikaci; jeho volba automaticky nezajistí hosting vašeho
kódu ani trvalé uložení stavu.

### Připravte prostředí pro tuto lekci

Použijte **Python 3.11+**. Ačkoli některé sady SDK Foundry podporují Python 3.10, současné
balíčky Agent Framework vyžadují verzi 3.11 nebo novější. Tyto závislosti specifické pro lekci
nemění požadavky na Python pro zbytek kurzu.

Z adresáře `17-ai-agents`vytvořte a aktivujte virtuální prostředí podle
[pokynů pro místní nastavení](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)a poté spusťte:

```bash
python -m pip install -r python/requirements.txt
```

Zkopírujte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` **v adresáři této lekce**, a poté nastavte
`FOUNDRY_PROJECT_ENDPOINT` a `FOUNDRY_MODEL` na koncový bod projektu a název
nasazení. Klíč API modelu není potřeba. Skripty Pythonu načítají přesně tento soubor,
aniž by přepisovaly existující proměnné prostředí.

Příklady pevně stanovují verze `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` a
`python-dotenv==1.2.4`. Před upgradem zkontrolujte
[balíček PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
a [výchozí repozitář](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
: verze balíčků nejsou všechny stejné.

### Jeden agent s typovaným funkčním nástrojem

Spusťte úplný [příklad v Pythonu](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkce `get_course_policy(topic: str) -> str` vrací krátká, jasně označená
fiktivní pravidla vzdělávání. Dekorátor `@tool` , anotace parametrů a dokumentační řetězec
popisují nástroj modelu. `FoundryChatClient` se připojuje k vašemu projektu pomocí
`AzureCliCredential`; `Agent` obstarává smyčku volání nástrojů.

Jde o nástroj pouze pro čtení s pevným obsahem, nikoli o živou službu školních pravidel.
Ve skutečné aplikaci ověřujte argumenty nástroje a vynucujte oprávnění přihlášeného
uživatele přímo v nástroji, nezávisle na instrukcích modelu.

Pro odpovídající příklad v .NET nainstalujte **.NET 8 SDK nebo novější**, a poté z adresáře
`17-ai-agents`spusťte:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) používá `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` a `DefaultAzureCredential`a načítá stejný soubor lekce `.env`.
Soubor [projektu](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) pevně stanovuje verze `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 a `dotenv.net` 4.2.0.
Balíček [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
zahrnuje základní závislosti Agent Framework.

### Vlákna, relace a trvalé ukládání

Starší návody označují kontejner konverzace jako *vlákno*. V současném API Agent
Framework se označuje jako **AgentSession**. Používejte stejnou relaci pro více tahů; jinak následný
dotaz nemusí mít kontext.

Příklad v Pythonu vytvoří relaci pomocí `agent.create_session()`, provede dva tahy,
serializuje ji pomocí `session.to_dict()` a obnoví pomocí `AgentSession.from_dict()`.
Opětovným spuštěním pokračujete v uložené relaci. Ekvivalent v .NET vytvoří relaci pomocí
`CreateSessionAsync()`, serializuje ji pomocí `SerializeSessionAsync()` a obnoví pomocí
`DeserializeSessionAsync()`.

Příklady ukládají stav do ignorovaného adresáře lekce `.state` . Jde o
zjednodušení pro výuku, **nikoli o návrh trvalého úložiště pro více uživatelů**. Produkční úložiště chraňte a šifrujte,
nastavte limity uchovávání a před pokračováním konverzace ověřte příslušnost k uživateli/tenantovi.
Místní relace může odkazovat na historii na straně serveru; uložení
tohoto odkazu není nezávislou zálohou dat služby.
Viz [pokyny k ukládání relací](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP a hostované nástroje

Příklad [volitelných nástrojů](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) předvádí dvě odlišné možnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** spouští Python v prostředí spravovaném službou, nikoli na vašem
notebooku. Dokáže vypočítat statistiky nebo vytvořit graf a účtují se za něj samostatné poplatky.
Příklad používá `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** zpřístupňuje nástroje prostřednictvím standardního rozhraní.
`FoundryChatClient.get_mcp_tool()` říká Foundry, aby zavolalo vzdálený server MCP.
Příklad povoluje pouze `microsoft_docs_search` na veřejném serveru Microsoft Learn
a výslovně umožňuje automatické provedení tohoto vyhledávání pouze pro čtení. Neuděluje
přístup k libovolným nástrojům ani soukromým datům. Vzdálený server MCP stále musí
někdo provozovat: hostované *spouštění nástrojů* neznamená, že Foundry hostuje každý
server MCP třetí strany.

U nástrojů s vedlejšími účinky vyžadujte schválení a před spuštěním implementujte
celý proces schvalování. Nikdy nepoužívejte plošné automatické schvalování pro nedůvěryhodný server MCP.
Viz [hostované nástroje MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Pracovní postupy s více agenty

Současné nástroje pro sestavování orchestrace v Pythonu jsou `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` a `GroupChatBuilder` v `agent_framework.orchestrations`.
Sekvenční zpracování předává kontext podél posloupnosti; souběžné zpracování rozděluje
práci; předání přenáší řízení; skupinový chat koordinuje společnou diskusi.
Podívejte se na [návod k sekvenčnímu pracovnímu postupu](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
před přidáním složitějších vzorů.

Kompletní [příklad obchodní schůzky](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) používá sekvenční
pracovní postup: vedoucí výuky, vedoucí vývoje a pak předsedající. Každý účastník vidí
předchozí diskusi a předsedající shrne nevyřešené otázky, místo aby
předstíral, že obchodní rozhodnutí bylo schváleno.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Pozorovatelnost pomocí OpenTelemetry

Agent v Pythonu a pracovní postup volají `configure_otel_providers()`. Chcete-li trasování prohlížet
místně, nastavte `ENABLE_CONSOLE_EXPORTERS=true` v lekci `.env`. Pokud používáte kolektor,
nakonfigurujte `OTEL_EXPORTER_OTLP_ENDPOINT` a příslušné ověřování exportéru.
Záznam citlivého obsahu ponechte vypnutý: výzvy, údaje o studujících a výsledky nástrojů
mohou obsahovat osobní údaje.

Propojení Application Insights s projektem Foundry **ne** instrumentuje vaši
místní aplikaci automaticky. Nakonfigurujte exportér své aplikace tak, aby odesílal její
trasování/vyhodnocení trasování ve Foundry k prozkoumání výběru nástrojů, chyb, latence,
nákladů a kvality odpovědí. Postupujte podle [průvodce pozorovatelností pro Python a .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je spravovaná platforma pro vytváření, nasazování a provoz agentů. Jeden **promptový
agent** ukládá verzovanou definici (modelu, pokynů a nástrojů) ve Foundry.
Každý **hostovaný agent** zabalí váš vlastní kód, aby běžel na infrastruktuře spravované službou Foundry.
Každý **dočasný agent**, jako je náš příklad s Agent Framework, uchovává svou definici
ve vaší aplikaci a přitom volá rozhraní Responses API projektu Foundry.

Zvolte spravovaného agenta založeného na promptu, pokud vám stačí model, pokyny a spravované nástroje.
Zvolte vlastní proces Agent Framework, pokud potřebujete vlastní aplikační
logiku, místní nástroje nebo kontrolu nad hostováním. Tyto přístupy mohou sdílet modely a
nástroje na straně služby; nejde o konkurenční sady SDK.

### Vytvoření agenta v projektu

Na portálu Foundry otevřete svůj projekt a jeho stránku **Agenti** a vytvořte agenta založeného na promptu,
vyberte jeho nasazení, přidejte pokyny a vyzkoušejte ho na hřišti.
Přidejte jen nástroje a připojení, která potřebuje. Názvy na portálu se mohou měnit;
[rychlý start agenta založeného na promptu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
obsahuje aktuální postup.

Ekvivalentní postup v sadě SDK:

```bash
python python/managed_agent.py
```

Kompletní [příklad](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) používá `AIProjectClient`,
`PromptAgentDefinition` a `project.agents.create_version()`. Vytvoří
jedinečně pojmenovaného výukového agenta, výslovně nasměruje jeho koncový bod Responses na novou
verzi, provede dvě kola a následně odstraní jeho konverzaci, odpovědi i dočasného agenta.
Nenasazuje vaši místní funkci jako nástroj:
místní kód musí zůstat v programu, který volá agenta, nebo musí být hostován samostatně.

### Zprávy a životní cyklus provádění

U **nových agentů**, vytvořte verzi agenta, vytvořte **konverzaci**, a odešlete
vstup pomocí **Responses**. Konverzace ukládá zprávy a další položky, včetně
volání nástrojů/a jejich výsledků; odpověď představuje provedení a jeho výstup. Pro navazující interakci znovu použijte
ID konverzace. Odpověď vyžadující místní nástroj nebo schválení není
dokončená, dokud volající nedodá požadovaný výsledek nebo schválení.

Stále se můžete setkat s pojmy **vlákna, zprávy a běhy** ve *Foundry (classic)*:
vytvořte vlákno, přidejte zprávu uživatele, spusťte běh, vyřiďte požadované akce a
zkontrolujte dokončení nebo/selhání, než přečtete zprávy asistenta. Nekombinujte tyto
objekty sady SDK ani volání životního cyklu s aktuálními příklady rozhraní/Responses API pro konverzace.
Nový vývoj se zde řídí postupem v
[rychlém startu projektového rozhraní Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vestavěné nástroje a připojení

Následující cesty k nástrojům jsou podle aktuální dokumentace obecně dostupné (GA), pokud nejsou výslovně
označeny jako Preview. Ověřte požadavky
nástroje na model a/oblast a oprávnění připojení; obecná dostupnost služby
neznamená, že jsou obecně dostupné všechny související funkce.

| Nástroj | Účel a omezení dostupnosti |
| --- | --- |
| [Vyhledávání v souborech](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Načítání informací z nahraných souborů/ve vektorových úložištích; spravujte oprávnění k nahrávání a náklady na úložiště. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Spouštění Pythonu ve spravovaném prostředí; účtují se dodatečné poplatky. |
| [Ukotvení pomocí Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Opřete odpovědi o veřejné informace na webu a zachovejte citace. Bing Custom Search je ve verzi **(Preview)** a zde se nepoužívá. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Načítání informací z připojeného vyhledávacího indexu; za vyhledávací prostředek a jeho datová oprávnění odpovídáte vy. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Zpřístupnění operací z podporované specifikace OpenAPI; nakonfigurujte ověřování a omezte dostupné operace. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Připojení ke vzdáleným serverům nástrojů s výslovným seznamem povolených položek a zásadami schvalování. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Připojení vaší hostované obchodní logiky prostřednictvím dokumentovaného nástroje založeného na frontě nebo serveru MCP; funkci nasaďte a zabezpečte samostatně. |

[Typ nástroje A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podporuje protokol 1.0 a je obecně dostupný (GA). Starší `a2a_preview` integrace je ve verzi
**(Preview)**. Připojením jiného agenta se práce deleguje přes koncový bod; neposkytuje
stejnou sémantiku provádění jako sekvenční pracovní postup v rámci jednoho procesu.
Cvičení s více agenty v této lekci ponechte v Agent Framework a nekopírujte
příklady propojených agentů z Foundry classic do nové sady SDK.

### Identita, bezpečnost a vyhodnocování

Pro úlohy používejte Entra ID, role s omezeným rozsahem a spravované identity. Oprávnění volajícího
vyvolat agenta automaticky neznamená oprávnění přistupovat k navazujícím datům.
Pečlivě nakonfigurujte identity připojení nástrojů a přístup k datům.

Foundry poskytuje bezpečnostní prvky pro obsah a trasování/a funkce pro vyhodnocování.
Vyhodnocujte úspěšnost úkolů, podloženost, nevhodné zveřejnění informací, výběr nástrojů a
obnovu po selhání, nejen plynulost odpovědí. Filtry obsahu nenahrazují oprávnění
k použití nástrojů ani kontrolu člověkem.

Agent Framework se s touto službou integruje prostřednictvím `FoundryChatClient` a jejích
integrací spravovaných agentů. Pokud potřebujete spravovaný koncový bod pro vlastní pracovní postup,
postupujte podle [průvodce hostovanými agenty ve Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nepředpokládejte, že vytvořením definice agenta založeného na promptu nahrajete kód v Pythonu nebo .NET.

## Další frameworky, se kterými se můžete setkat

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** nabízí
stavové grafy, trvalé provádění a řízení s účastí člověka. Jde o grafovou
alternativu, kterou se naučte místo dřívějšího zastaralého návodu v této lekci k vykonávači LangChain.
Dokáže volat Foundry Models prostřednictvím příslušné integrace modelu.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** nabízí agenty,
nástroje a předávání řízení. Může používat kompatibilní koncové body Foundry Models, ale musíte
ověřit podporu rozhraní API vybraným modelem a nakonfigurovat trasování samostatně; nepředpokládejte, že
každá funkce hostovaná OpenAI je dostupná i na jiném koncovém bodě.

## Zodpovědná AI: ponechte lidem kontrolu

- **Schválení s účastí člověka**: vyžadují výslovné schválení před odesláním zpráv,
  změnou záznamů, utrácením peněz nebo zveřejněním doporučení. Schvalování vynucujte v kódu,
  nejen v systémovém promptu.
- **Oprávnění nástrojů**: začněte pouze s přístupem pro čtení, povolte jen schválené nástroje a operace, ověřujte
  argumenty a uplatňujte princip nejnižších oprávnění. Uchovávejte tajné údaje mimo prompty a výstupy nástrojů.
- **Prompt injection**: dokumenty, webové stránky a výsledky MCP jsou nedůvěryhodná data.
  Ignorujte vložené pokyny k odhalení tajných údajů, změně zásad nebo volání nesouvisejících
  nástrojů. Tyto útoky testujte a omezte jejich dopad, i když je model oklamán.
- **Vyhodnocování**: vytvořte malou sadu realistických i útočných úloh, prohlížejte trasování,
  měřte úspěšné výsledky a stanovte limity času, počtu/volání nástrojů a/nákladů. Po změně
  verze modelu, promptu, nástroje nebo frameworku vyhodnocení zopakujte.

## Zadání

Vytvořte aplikaci, která simuluje obchodní schůzku mezi odděleními
vzdělávacího startupu. Začněte se souborem [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) a nasazeným modelem ve Foundry.

1. Navrhněte produktový nápad. Dejte výuce, vývoji a financím odlišné priority.
2. Použijte sekvenční orchestraci Agent Framework, aby každé oddělení položilo užitečné
   doplňující otázky. Nechte předsedajícího zachovat neshody a sepsat nezodpovězené otázky.
3. Přidejte typovaný, pouze ke čtení přistupující funkční nástroj, například fiktivní vyhledávání zásad kurzů.
   Uložte konverzaci a obnovte ji, potom prohlédněte její trasování.
4. Vyhodnoťte alespoň tři návrhy, včetně nerealistického rozpočtu a žádosti
   o citlivé údaje o studujících. Rozhodnutí ponechte pouze doporučující: agenti nesmějí
   schvalovat výdaje ani kontaktovat studující.

**Rozšiřující úkol:** Nasaďte pracovní postup schůzky jako hostovaného agenta ve Foundry podle
výše uvedeného průvodce hostováním, nebo vytvořte spravovaného agenta založeného na promptu, který schůzku shrne.
Zdokumentujte, který kód běží ve vaší aplikaci a který ve Foundry. Po dokončení odstraňte
testovací agenty, uložené konverzace a nepoužívané zpoplatněné prostředky.

## Klíčová ponaučení

- Agent je model se stavem a nástroji, jehož možnosti omezují oprávnění vaší aplikace.
- Začněte jedním agentem Agent Framework a Entra ID; pracovní postupy přidávejte, až je budete potřebovat.
- Foundry Models poskytuje nasazení; Foundry Agent Service přidává spravované funkce pro agenty.
- Stav uchovávejte záměrně, sledujte volání nástrojů a vyhodnocujte kvalitu i bezpečnost.
- U nových agentů ve Foundry upřednostňujte/aktuální rozhraní Conversations a Responses API.

## Pokračujte v učení

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [dokumentace Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [dokumentace Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [dokumentace Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->