[![Video lekce o agentech AI (nahrané před touto aktualizací z prosince 2026)](../../../translated_images/cs/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Vytváření agentů AI

## Úvod

Agenti AI kombinují jazykový model s nástroji a stavem konverzace. Agent nejen
navrhuje, co udělat, ale může také zvolit dostupný nástroj, prozkoumat jeho výsledek a
rozhodnout, co udělat dál. Vy jako vývojář určujete, jaké akce může provádět.

Tato lekce se zabývá třemi vzájemně se doplňujícími stavebními bloky na platformě Microsoft:

- **Microsoft Agent Framework**: umožňuje psát a orchestrovat agenty v Pythonu nebo .NET.
- **Foundry Agent Service**: je spravovaná služba pro definice agentů, konverzace a nástroje.
- **Microsoft Foundry Models**: umožňuje vyhledávat a nasazovat modely, které vaši agenti volají.

Původní video představuje dřívější frameworky. Aktuální implementaci najdete v
následujících příkladech. Informace o produktech a balíčcích byly ověřeny **4. prosince 2026**.

## Cíle výuky

Po absolvování této lekce budete umět:

- Vysvětlit **LLM + stav + nástroje** jako definici agenta.
- Vytvořit agenta Agent Framework s typovaným funkčním nástrojem a ověřováním pomocí Microsoft Entra ID.
- Zachovat stav konverzace a koordinovat více agentů.
- Rozhodnout se mezi provozováním vlastní aplikace agenta a použitím Foundry Agent Service.
- Vyhodnocovat chování agenta a chránit nástroje pomocí oprávnění a schvalování člověkem.

## Co jsou agenti AI?

**Agenti AI umožňují velkým jazykovým modelům (LLM) provádět úlohy tím, že jim zpřístupní
stav a nástroje.**

![Agent kombinuje jazykový model, stav konverzace a nástroje, aby mohl jednat na základě požadavku uživatele.](../../../translated_images/cs/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Velký jazykový model** – Model interpretuje požadavek a navrhuje další akci.
Mezi příklady v katalogu Foundry patří `gpt-5-mini` (verze `2025-08-07`),
`gpt-5.4-mini` (verze `2026-03-17`) a `Llama-3.3-70B-Instruct`. Tyto modely jsou
obecně dostupné (GA) podle ověřené
[tabulky životního cyklu modelu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Označení GA neznamená dostupnost ve všech oblastech ani kompatibilitu se všemi nástroji. Tato lekce
používá výchozí model kurzu, `gpt-5-mini`, nasazený pod názvem, který si zvolíte.

**Stav** – Historie konverzace, výsledky nástrojů a data aplikace poskytují kontext
pro další tah. Stav není totéž co trénování modelu a
po restartování procesu se automaticky nezachová.

**Nástroje** – Funkce, vyhledávací služby, rozhraní API nebo jiní agenti provádějí konkrétní úlohy.
Model požádá o volání nástroje; vaše aplikace nebo služba ho provede.
Poskytnutí nástroje modelu mu nedává oprávnění obcházet řízení přístupu vaší aplikace.

## Kdy používat agenty

Agenti jsou užiteční, když další krok závisí na informacích zjištěných během úlohy.
Vzdělávací asistent může načíst pokyny ke kurzu, zkontrolovat předpoklady lekce a
položit studentovi upřesňující otázku. Agent podpory může diagnostikovat problém a připravit
požadavek k odsouhlasení člověkem.

Pro pevně daný výpočet nebo předvídatelnou posloupnost použijte běžný kód. Pokud potřebujete pouze odpověď podloženou dokumenty, použijte vyhledávání a
jedno volání modelu. Více agentů zvyšuje latenci, náklady i počet možných selhání: začněte s jedním a přidávejte další jen z jasného důvodu.
Zbytečně nepřidávejte další agenty.

| Vaše potřeba | Vhodný výchozí bod | Co provozujete |
| --- | --- | --- |
| Vlastní logiku v Pythonu//.NET, explicitní pracovní postupy a místní nástroje | Microsoft Agent Framework | Vaši aplikaci, její hostování, úložiště stavu a telemetrii |
| Spravované definice agentů, nástroje na straně služby a konverzace | Foundry Agent Service | Konfiguraci agenta, přístup, vyhodnocování a připojené prostředky; Foundry provozuje službu agentů |
| Existující aplikaci založenou na grafech nebo jiné prostředí | Jiné frameworky, například LangGraph | Vaši aplikaci a integrace frameworku; Foundry může nadále poskytovat modely |

Tyto možnosti se navzájem nevylučují. Agent Framework může volat Foundry Agent Service
a kód Agent Framework lze zabalit jako agenta hostovaného ve Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
nabízí katalog modelů od Microsoftu, OpenAI a dalších poskytovatelů. Na kartě
modelu si ověřte licenci, životní cyklus, podporovaná rozhraní API, volání nástrojů, oblasti a ceny.
Nepředpokládejte, že změnou názvu modelu zachováte jeho chování jako agenta.

### Nasazení modelu a ověřování

1. Postupujte podle pokynů [k nastavení poskytovatele pro kurz](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   a [stručného úvodu ke zdroji Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   a vytvořte prostředek a projekt Foundry ve svém předplatném Azure.
2. V [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   vyberte `gpt-5-mini` a nasaďte ho pomocí dostupného nasazení **Global Standard** .
   Poznamenejte si **název nasazení**, nikoli pouze ID modelu v katalogu.
3. Zkopírujte **koncový bod projektu** ze stránky přehledu/uvítací stránky projektu. Vypadá takto:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Požádejte správce o roli **Foundry User** (Foundry User) (dříve označovanou jako **Azure AI User**) na příslušném rozsahu Foundry
   k volání modelů a agentů. Vytváření prostředků nebo nasazení vyžaduje další
   oprávnění; viz [předpoklady stručného úvodu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Nainstalujte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   spusťte `az login`a vyberte zamýšlené předplatné pomocí `az account set --subscription <subscription-id>`.
   Příklady používají `AzureCliCredential` lokálně. V Azure upřednostněte záměrně
   nakonfigurovanou spravovanou identitu před relací CLI vývojáře.

> [!IMPORTANT]
> Foundry umožňuje snadno prozkoumávat modely, **ale nezaručuje bezplatné odvozování**.
> Než spustíte příklady, ověřte si nárok na zkušební verzi, fakturaci předplatného, poplatky za modely a nástroje i kvóty.
> Nastavte rozpočet a odstraňte prostředky, které už nepotřebujete.

### Seznamte se s možnostmi nasazení

**Bezserverové rozhraní API** znamená, že infrastrukturu pro odvozování provozuje Microsoft. V rámci této
možnosti se za nasazení **Standard** účtuje podle počtu tokenů, zatímco nasazení **Provisioned** vyhrazují kapacitu propustnosti.
Možnosti Global, Data Zone a geografické oblasti ovlivňují, kde se odvozování zpracovává.
Vyhrazená kapacita obvykle není pro toto cvičení potřeba.
Spravované výpočetní prostředky představují samostatnou možnost pro modely, které vyžadují vyhrazené prostředky.
Viz [porovnání typů nasazení](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Směrovač modelů**, verze `2025-11-18`, je obecně dostupný a vybírá z podporovaných podkladových
modelů. Nenahrazuje ověřování kompatibility s nástroji ani vyhodnocování výsledků.
V této lekci použijte konkrétní nasazení, aby se výsledky daly snadněji porovnat.

> [!NOTE]
> **Používali jste dříve GitHub Models? Tady je postup přechodu.** Služba byla vyřazena
> **30. července 2026**, včetně jejího rozhraní API pro odvozování. Vytvořte projekt Foundry, nasaďte
> model, nahraďte koncový bod a starý přístupový token k modelu nahraďte ověřováním
> pomocí Entra ID. Odstraňte starý tajný klíč pro přístup k modelu z prostředí.
> Viz [oficiální průvodce migrací](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Následující text porovnává možnosti migrace, **nejde o spustitelný příklad zastaralého řešení**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Úplný příklad [přístupu k modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) načte `.env`, provede ověření,
zavolá nasazený model a zavře klienty. Koncové body projektů a prostředků
se liší: cestu projektu ke koncovému bodu prostředku nepřidávejte odhadem.

**Alternativa s klíčem API:** Existující ukázky kurzu používající `/openai/v1/`
koncový bod prostředku mohou předat klíč z `AZURE_INFERENCE_CREDENTIAL` klientovi OpenAI.
Toto zde není výchozí možnost. Nepředávejte klíč jako přihlašovací údaj Entra a nepředpokládejte, že
klíč prostředku umožňuje přístup k rozhraním API pro správu agentů projektu.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
je open-source framework společnosti Microsoft pro agenty a pracovní postupy s více agenty v Pythonu a
.NET. Pro tuto lekci je doporučeným výchozím bodem pro vývoj založený na kódu v prostředí Microsoft.
Framework běží ve vaší aplikaci; jeho použití samo o sobě nehostuje váš
kód ani neuchovává váš stav.

### Nastavení této lekce

Pro nové prostředí použijte **Python 3.14.11** ; **Python 3.12** je minimální verzí požadovanou kurzem.
Připnuté balíčky Agent Framework z této lekce nainstalujte do samostatného virtuálního
prostředí, nemíchejte je se závislostmi kořenového adresáře kurzu.

V adresáři `17-ai-agents`vytvořte a aktivujte virtuální prostředí podle
[pokynů k místnímu nastavení](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)a spusťte:

```bash
python -m pip install -r python/requirements.txt
```

Zkopírujte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) do `.env` **v adresáři této lekce**, a nastavte
`FOUNDRY_PROJECT_ENDPOINT` a `FOUNDRY_MODEL` na koncový bod projektu a název nasazení
Ve skriptech Pythonu se načítá přesně tento soubor, aniž by se
přepisovaly existující proměnné prostředí. Klíč API modelu není potřeba.

Příklady připínají verze balíčků `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` a
`python-dotenv==1.2.4`. Před aktualizací zkontrolujte
[balíček na PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
a [repozitář upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
, protože verze balíčků nejsou všechny totožné.

### Jeden agent s typovaným funkčním nástrojem

Spusťte úplný [příklad v Pythonu](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkce `get_course_policy(topic: str) -> str` vrací stručné, jasně označené
fiktivní zásady pro vzdělávání. Dekorátor `@tool` , anotace parametru a docstring
popisují nástroj modelu. `FoundryChatClient` se připojí k vašemu projektu pomocí
`AzureCliCredential`; `Agent` zajišťuje cyklus volání nástroje.

Jde o nástroj pouze pro čtení s pevně daným obsahem, nikoli o živou službu se školními zásadami.
V reálné aplikaci ověřujte argumenty nástroje a vynucujte oprávnění přihlášeného uživatele
přímo v nástroji, nezávisle na pokynech modelu.

Pro odpovídající příklad v .NET nainstalujte **.sadu SDK .NET 8 nebo novější**, a poté v adresáři
`17-ai-agents`spusťte:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) používá `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` a `DefaultAzureCredential`, a načítá stejnou lekci `.env`.
Soubor [projektu](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) připíná verzi `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 a `dotenv.net` 4.2.0.
Balíček [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
zahrnuje základní závislosti Agent Framework.

### Vlákna, relace a trvalé ukládání

Starší výukové materiály označují kontejner konverzace jako *thread*. V aktuálním rozhraní API Agent
Frameworku se používá **AgentSession**. Relaci používejte opakovaně napříč tahy; jinak nemusí
následná zpráva mít žádný kontext.

Příklad v Pythonu vytvoří relaci pomocí `agent.create_session()`, provede dva tahy,
serializuje ji pomocí `session.to_dict()` a obnoví ji pomocí `AgentSession.from_dict()`.
Spusťte ho znovu a pokračujte v uložené relaci. Odpovídající příklad v .NET vytvoří relaci pomocí
`CreateSessionAsync()`, serializuje ji pomocí `SerializeSessionAsync()` a obnoví ji pomocí
`DeserializeSessionAsync()`.

Příklady ukládají stav do adresáře lekce vyloučeného `.state` . Jde o
praktickou pomůcku pro výuku, **nikoli o návrh trvalého úložiště pro více uživatelů.**. Chraňte a šifrujte
produkční úložiště, nastavte limity uchovávání a před/obnovením konverzace ověřte vlastnictví tenanta uživatelem.
Místní relace může odkazovat na historii na straně serveru; uložení
tohoto odkazu není nezávislou zálohou dat služby.
Viz [pokyny k ukládání relací](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP a hostované nástroje

Volitelný [příklad nástrojů](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) ukazuje dvě odlišné možnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** spouští Python ve službou spravovaném prostředí, nikoli na vašem
počítači. Může počítat statistiky nebo vytvářet grafy a za jeho nástroje se účtují samostatné poplatky.
Příklad používá `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** zpřístupňuje nástroje prostřednictvím standardního rozhraní.
`FoundryChatClient.get_mcp_tool()` říká Foundry, aby volalo vzdálený server MCP.
Příklad povoluje pouze `microsoft_docs_search` na veřejném serveru Microsoft Learn
a výslovně povoluje automatické spuštění tohoto vyhledávání pouze pro čtení. Nepovoluje
přístup k libovolným nástrojům ani soukromým datům. Vzdálený server MCP musí někdo
provozovat: hostované spouštění *nástrojů* neznamená, že Foundry hostuje všechny
servery MCP třetích stran.

U nástrojů s vedlejšími účinky vyžadujte schválení a před spuštěním implementujte celý cyklus schvalování.
U nedůvěryhodného serveru MCP nikdy nepovolujte plošné automatické schvalování.
Viz [hostované nástroje MCP](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Pracovní postupy s více agenty

Aktuální tvůrci orchestrací v Pythonu jsou `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` a `GroupChatBuilder` v `agent_framework.orchestrations`.
Sekvenční zpracování předává kontext v rámci kanálu; souběžné zpracování rozděluje práci;
předání přesouvá řízení a skupinový chat koordinuje společnou diskusi.
Podívejte se na [tutoriál o sekvenčním workflow](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
než přidáte složitější vzory.

Kompletní [příklad obchodní schůzky](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) používá sekvenční
workflow: vedoucí výuky, vedoucí vývoje a poté předsedající. Každý účastník vidí
předchozí diskusi a předsedající shrne nevyřešené otázky, místo aby
předstíral, že bylo schváleno obchodní rozhodnutí.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilita OpenTelemetry

Python agent a workflow volají `configure_otel_providers()`. Chcete-li prohlížet trasování
lokálně, nastavte `ENABLE_CONSOLE_EXPORTERS=true` v lekci `.env`. Pro kolektor
nakonfigurujte `OTEL_EXPORTER_OTLP_ENDPOINT` a příslušné ověřování exportéru.
Nechte zachytávání citlivého obsahu vypnuté: výzvy, údaje studentů a výsledky nástrojů
mohou obsahovat osobní údaje.

Připojení Application Insights k projektu Foundry **ne** instrumentuje automaticky vaši
lokální aplikaci. Nakonfigurujte exportér aplikace tak, aby odesílal její
trasování, a pomocí vyhodnocování trasování Foundry/prověřte výběr nástrojů, chyby, latenci,
náklady a kvalitu odpovědí. Postupujte podle průvodce observabilitou pro [Python a .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je spravovaná platforma pro vytváření, nasazování a provoz agentů. Agent založený na **výzvě
agenta** uchovává verzovanou definici (modelu, pokynů a nástrojů) ve Foundry.
Agent **hostovaný** zabalí váš vlastní kód, aby běžel na infrastruktuře spravované Foundry.
Agent **dočasný**, jako náš příklad s Agent Framework, uchovává svou definici
ve vaší aplikaci a přitom volá rozhraní Responses API projektu Foundry.

Spravovaného agenta založeného na výzvě zvolte, pokud vám stačí model, pokyny a spravované nástroje.
Vlastní proces Agent Framework zvolte, pokud potřebujete vlastní aplikační
logiku, místní nástroje nebo kontrolu nad hostingem. Tyto cesty mohou sdílet modely a
nástroje na straně služby; nejde o konkurenční sady SDK.

### Vytvoření agenta v projektu

Na portálu Foundry otevřete svůj projekt a jeho stránku **Agents** a vytvořte agenta založeného na výzvě,
vyberte nasazení, přidejte pokyny a vyzkoušejte ho v prostředí Playground.
Přidávejte pouze potřebné nástroje a připojení. Popisky na portálu se mohou měnit;
[stručný návod k agentovi založenému na výzvě](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
obsahuje aktuální postup.

Postup pro sadu SDK:

```bash
python python/managed_agent.py
```

Kompletní [příklad](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) používá `AIProjectClient`,
`PromptAgentDefinition` a `project.agents.create_version()`. Vytvoří
jedinečně pojmenovaného agenta pro výuku, explicitně nasměruje jeho koncový bod Responses na novou
verzi, provede dva tahy a následně odstraní jeho konverzaci, odpovědi a dočasného agenta.
Nenasazuje vaši místní funkci nástroje:
místní kód musí zůstat v volající aplikaci nebo být hostován samostatně.

### Zprávy a životní cyklus provádění

U **nových agentů**, vytvořte verzi agenta, vytvořte **konverzaci**, a odešlete
vstup pomocí **Responses**. Konverzace uchovává zprávy a další položky, včetně
volání nástrojů/a výsledků; odpověď představuje provedení a jeho výstup. Pro navazující akci znovu použijte
ID konverzace. Odpověď vyžadující místní nástroj nebo schválení není dokončena, dokud
volající neposkytne požadovaný výsledek nebo schválení.

Můžete se stále setkat s pojmy **vlákna, zprávy a běhy** v *klasickém (Foundry)*:
vytvořte vlákno, přidejte zprávu uživatele, vytvořte běh, zpracujte požadované akce a
zkontrolujte dokončení/nebo selhání, než přečtete zprávy asistenta. Nemíchejte tyto
objekty sady SDK ani volání životního cyklu s aktuálními příklady pro konverzace/a Responses.
Nový vývoj zde se řídí
[stručným návodem k projektovému rozhraní Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Vestavěné nástroje a připojení

Následující možnosti použití nástrojů jsou v aktuální dokumentaci všeobecně dostupné, pokud nejsou výslovně
označeny jako verze Preview. Ověřte požadavky na model pro každý
nástroj,/regionální požadavky a oprávnění připojení; všeobecná dostupnost služby
neznamená, že jsou všeobecně dostupné všechny související funkce.

| Nástroj | Účel a omezení dostupnosti |
| --- | --- |
| [Vyhledávání v souborech](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Načítání obsahu z nahraných souborů/a vektorových úložišť; spravujte oprávnění k nahrávání a náklady na úložiště. |
| [Interpret kódu](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Spouštění Pythonu ve spravovaném prostředí; účtují se další poplatky. |
| [Zakotvení odpovědí pomocí Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Zakotvuje odpovědi ve veřejných informacích na webu a zachovává citace. Bing Custom Search je ve verzi **(Preview)** a zde se nepoužívá. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Načítání obsahu z připojeného vyhledávacího indexu; za prostředek vyhledávání a oprávnění k jeho datům odpovídáte vy. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Zpřístupnění operací z podporované specifikace OpenAPI; nakonfigurujte ověřování a omezte dostupné operace. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Připojení ke vzdáleným serverům nástrojů pomocí výslovných seznamů povolených položek a zásad schvalování. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Připojení hostované obchodní logiky prostřednictvím dokumentovaného nástroje založeného na frontě nebo serveru MCP; funkci nasazujte a zabezpečujte samostatně. |

[Typ nástroje A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podporuje protokol 1.0 a je všeobecně dostupný. Starší `a2a_preview` integrace zůstává ve verzi
**(Preview)**. Připojením jiného agenta se práce deleguje přes koncový bod; neposkytuje
stejnou sémantiku provádění jako sekvenční workflow v rámci jednoho procesu.
Víceagentní cvičení v této lekci ponechte v Agent Framework, místo abyste kopírovali
příklady klasických propojených agentů do nové sady SDK.

### Identita, bezpečnost a vyhodnocování

Pro úlohy používejte Entra ID, role s omezeným rozsahem a spravované identity. Oprávnění volajícího
vyvolat agenta automaticky neuděluje oprávnění k přístupu k jeho navazujícím datům.
Identitu připojení nástrojů a přístup k datům konfigurujte uvážlivě.

Foundry poskytuje bezpečnostní prvky pro obsah a možnosti trasování/a vyhodnocování.
Vyhodnocujte úspěšnost úloh, zakotvenost, nevhodné zveřejnění, výběr nástrojů a
obnovu po chybách, nejen plynulost odpovědí. Filtry obsahu nenahrazují autorizaci nástrojů
ani kontrolu člověkem.

Agent Framework se s touto službou integruje prostřednictvím `FoundryChatClient` a jejích
integrací spravovaných agentů. Pokud potřebujete spravovaný koncový bod pro vlastní workflow,
postupujte podle [průvodce hostovanými agenty Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
a nepředpokládejte, že vytvořením definice agenta založeného na výzvě nahrajete kód Pythonu nebo .NET.

## Další frameworky, se kterými se můžete setkat

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** poskytuje
stavové grafy, trvalé provádění a řízení se zapojením člověka. Jde o grafovou
alternativu, kterou se můžete naučit místo dřívějšího zastaralého tutoriálu s exekutorem LangChain v této lekci.
Dokáže volat Foundry Models prostřednictvím příslušné integrace modelu.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** poskytuje agenty,
nástroje a předávání řízení. Může používat kompatibilní koncové body Foundry Models, ale je třeba
ověřit podporu rozhraní API pro vybraný model a nakonfigurovat trasování samostatně; nepředpokládejte, že
každá funkce hostovaná OpenAI je dostupná i na jiném koncovém bodě.

## Odpovědná AI: udržujte lidi pod kontrolou

- **Schválení se zapojením člověka**: vyžadují výslovné schválení před odesláním zpráv,
  změnou záznamů, utrácením peněz nebo zveřejněním doporučení. Schválení vynucujte v kódu,
  nejen v systémovém pokynu.
- **Oprávnění nástrojů**: začněte pouze pro čtení, používejte seznamy povolených nástrojů a operací, ověřujte
  argumenty a uplatňujte princip nejnižších oprávnění. Uchovávejte tajné údaje mimo výzvy a výstupy nástrojů.
- **Injekce do výzvy**: dokumenty, webové stránky a výsledky MCP jsou nedůvěryhodná data.
  Ignorujte vložené pokyny k odhalení tajných údajů, změně zásad nebo volání nesouvisejících
  nástrojů. Tyto útoky testujte a omezujte jejich dopad, i když je model oklamán.
- **Vyhodnocování**: vytvořte malou sadu realistických i útočných úloh, prohlížejte trasování,
  měřte úspěšné výsledky a stanovte limity času,/volání nástrojů a/nákladů. Po změně
  modelu, výzvy, nástroje nebo verze frameworku vyhodnocení zopakujte.

## Zadání

Vytvořte aplikaci, která simuluje obchodní schůzku mezi odděleními vzdělávacího
start-upu. Začněte souborem [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) a nasazením modelu Foundry.

1. Navrhněte nápad na produkt. Dejte oddělením výuky, vývoje a financí odlišné priority.
2. Použijte sekvenční orchestraci Agent Framework, aby každé oddělení kladlo užitečné
   doplňující otázky. Nechte předsedajícího zachovat neshody a uvést nezodpovězené otázky.
3. Přidejte typovaný nástroj funkce pouze pro čtení, například fiktivní vyhledávání pravidel kurzu.
   Uložte a obnovte konverzaci a prohlédněte si její trasování.
4. Vyhodnoťte alespoň tři návrhy, včetně nerealistického rozpočtu a požadavku
   týkajícího se citlivých údajů studentů. Rozhodnutí ponechte pouze jako doporučení: agenti nemohou
   schvalovat výdaje ani kontaktovat studenty.

**Rozšiřující úkol:** Nasaďte workflow schůzky jako hostovaného agenta Foundry podle
výše uvedeného průvodce hostingem, nebo vytvořte spravovaného agenta založeného na výzvě, který schůzku shrne.
Zdokumentujte, který kód běží ve vaší aplikaci a který ve Foundry. Po dokončení odstraňte
testovací agenty, uložené konverzace a nevyužívané zpoplatněné prostředky.

## Hlavní poznatky

- Agent je model se stavem a nástroji, omezený oprávněními vaší aplikace.
- Začněte s jedním agentem Agent Framework a Entra ID; workflow přidávejte, až budou potřeba.
- Foundry Models poskytuje nasazení; Foundry Agent Service přidává možnosti spravovaných agentů.
- Stav uchovávejte uvážlivě, sledujte volání nástrojů a vyhodnocujte kvalitu i bezpečnost.
- Pro nové agenty Foundry upřednostňujte aktuální rozhraní API/conversations a Responses.

## Pokračujte v učení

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