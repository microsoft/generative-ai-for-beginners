[![Video lekcije o AI agentima (snimljen prije ovog ažuriranja iz prosinca 2026.)](../../../translated_images/hr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Izrada AI agenata

## Uvod

AI agenti kombiniraju jezični model s alatima i stanjem razgovora. Umjesto da samo
predlaže što učiniti, agent može odabrati dostupan alat, pregledati njegov rezultat i
odlučiti što dalje. Vi kao razvojni programer odlučujete koje radnje smije poduzeti.

Ova lekcija obuhvaća tri komplementarna sastavna dijela Microsoftove platforme:

- **Microsoft Agent Framework**: pišite i orkestrirajte agente u Pythonu ili .NET-u.
- **Foundry Agent Service**: upotrebljavajte upravljanu uslugu za definicije agenata, razgovore i alate.
- **Microsoft Foundry Models**: pronađite i implementirajte modele koje vaši agenti pozivaju.

Izvorni video predstavlja ranije radne okvire. Za trenutačnu implementaciju slijedite
primjere u nastavku. Podaci o proizvodima i paketima provjereni su **4. prosinca 2026.**.

## Ciljevi učenja

Nakon ove lekcije moći ćete:

- Objasniti definiciju agenta kao **LLM + stanje + alati** .
- Izraditi agenta u Agent Frameworku s funkcijskim alatom s definiranim tipovima i autentifikacijom putem Microsoft Entra ID-a.
- Sačuvati stanje razgovora i koordinirati više agenata.
- Odabrati između pokretanja vlastite aplikacije za agente i upotrebe usluge Foundry Agent Service.
- Vrednovati ponašanje agenata i zaštititi alate dozvolama i ljudskim odobrenjem.

## Što su AI agenti?

**AI agenti omogućuju velikim jezičnim modelima (LLM-ovima) izvršavanje zadataka tako što im daju pristup
stanju i alatima.**

![Agent kombinira jezični model, stanje razgovora i alate kako bi postupio prema korisnikovu zahtjevu.](../../../translated_images/hr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veliki jezični model** – Model tumači zahtjev i predlaže sljedeću radnju.
Primjeri u katalogu Foundry uključuju `gpt-5-mini` (verziju `2025-08-07`),
`gpt-5.4-mini` (verziju `2026-03-17`) i `Llama-3.3-70B-Instruct`. Oni su
općenito dostupni (GA) u provjerenoj
[tablici životnog ciklusa modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA ne znači da je model dostupan u svakoj regiji ili kompatibilan sa svakim alatom. Ova lekcija
upotrebljava zadani model tečaja, `gpt-5-mini`, implementiran pod nazivom koji odaberete.

**Stanje** – Povijest razgovora, rezultati alata i podaci aplikacije pružaju kontekst
za sljedeći korak razgovora. Stanje nije isto što i treniranje modela i ne
čuva se automatski nakon ponovnog pokretanja procesa.

**Alati** – Funkcije, usluge pretraživanja, API-ji ili drugi agenti izvršavaju određene zadatke.
Model zahtijeva poziv alata; vaša aplikacija ili usluga izvršava ga.
Davanje alata modelu ne daje mu dopuštenje da zaobiđe kontrole pristupa vaše aplikacije.

## Kada upotrebljavati agente

Agenti su korisni kada sljedeći korak ovisi o informacijama otkrivenima tijekom zadatka.
Obrazovni asistent mogao bi dohvatiti smjernice za tečaj, provjeriti preduvjete lekcije i
postaviti polazniku pitanje radi pojašnjenja. Agent podrške mogao bi dijagnosticirati problem i sastaviti
zahtjev za podršku koji će osoba odobriti.

Za fiksni izračun ili predvidljiv niz koraka upotrijebite običan kod. Dohvat podataka i
jedan poziv modela upotrijebite kada vam je potreban samo odgovor utemeljen na dokumentima. Više agenata
povećava latenciju, troškove i mogućnosti pogreške: počnite s jednim i dodajte druge samo ako za to postoji jasan razlog.

| Vaša potreba | Prikladno polazište | Čime upravljate |
| --- | --- | --- |
| Prilagođena logika u Pythonu/.NET-u, eksplicitni tijekovi rada i lokalni alati | Microsoft Agent Framework | Svojom aplikacijom, njezinim hostingom, pohranom stanja i telemetrijom |
| Upravljane definicije agenata, alati i razgovori na strani usluge | Foundry Agent Service | Konfiguracijom agenata, pristupom, evaluacijama i povezanim resursima; Foundry upravlja uslugom agenata |
| Postojeća aplikacija temeljena na grafu ili drugi ekosustav | Drugi radni okviri, kao što je LangGraph | Svojom aplikacijom i integracijama radnog okvira; Foundry i dalje može pružati modele |

Ove se mogućnosti međusobno ne isključuju. Agent Framework može pozvati Foundry Agent Service,
a kod Agent Frameworka može se zapakirati kao agent koji hostira Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
pruža katalog modela Microsofta, OpenAI-ja i drugih pružatelja. Pregledajte karticu
modela za njegovu licencu, životni ciklus, podržane API-je, pozivanje alata, regije i cijene.
Nemojte pretpostaviti da promjena naziva modela neće promijeniti ponašanje agenta.

### Implementirajte model i autentificirajte se

1. Slijedite [upute za postavljanje pružatelja usluga za tečaj](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   i [kratke upute za resurs Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   kako biste u svojoj pretplati na Azure stvorili resurs i projekt Foundry.
2. U [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   odaberite `gpt-5-mini` i implementirajte ga s pomoću dostupne implementacije vrste **Global Standard** .
   Zabilježite **naziv implementacije**, a ne samo ID modela iz kataloga.
3. Kopirajte **krajnju točku projekta** sa stranice dobrodošlice/pregleda projekta. Izgleda ovako:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Zatražite od administratora ulogu **Foundry User** koja se (prije zvala **Azure AI User**) u odgovarajućem opsegu usluge Foundry
   kako biste mogli pozivati modele i agente. Stvaranje resursa ili implementacija zahtijeva dodatne
   dozvole; pogledajte [preduvjete u kratkim uputama](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instalirajte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   pokrenite `az login`i odaberite željenu pretplatu s pomoću `az account set --subscription <subscription-id>`.
   Primjeri lokalno upotrebljavaju `AzureCliCredential` . U Azureu radije upotrijebite namjenski
   konfiguriran upravljani identitet nego CLI sesiju razvojnog programera.

> [!IMPORTANT]
> Foundry olakšava istraživanje modela, **ali ne jamči besplatno izvođenje modela**.
> Prije pokretanja primjera provjerite ispunjavate li uvjete za probnu verziju, način naplate pretplate, naknade za modele i alate te kvote.
> Postavite proračun i uklonite resurse koji vam više nisu potrebni.

### Razumijevanje mogućnosti implementacije

**Serverless API** znači da Microsoft upravlja infrastrukturom za izvođenje modela. U okviru te
opcije, **Standard** implementacije naplaćuju se po tokenu, dok **Provisioned** implementacije
rezerviraju kapacitet propusnosti. Globalne, Data Zone i geografske opcije utječu na
mjesto obrade zahtjeva modela. Rezervirani kapacitet za ovu vježbu obično nije potreban.
Upravljani računalni resursi zasebna su opcija za modele kojima su potrebni namjenski računalni resursi.
Pogledajte [usporedbu vrsta implementacije](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, verzija `2025-11-18`, općenito je dostupan i odabire među podržanim osnovnim
modelima. Ne zamjenjuje provjeru kompatibilnosti alata ni vrednovanje rezultata.
Za ovu lekciju upotrijebite određenu implementaciju kako bi usporedbe bilo lakše tumačiti.

> [!NOTE]
> **Prije ste upotrebljavali GitHub Models? Evo kako prijeći na novu uslugu.** Usluga je ukinuta
> **30. srpnja 2026.**, uključujući njezin API za izvođenje modela. Stvorite projekt Foundry, implementirajte
> model, zamijenite krajnju točku i stari token za pristup modelu zamijenite
> autentifikacijom putem Entra ID-a. Uklonite staru tajnu za pristup modelu iz svojeg okruženja.
> Pogledajte [službeni vodič za migraciju](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ono što slijedi usporedba je za migraciju, **a ne izvršivi primjer starog sustava**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Potpuni [primjer pristupa modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) učitava `.env`, autentificira se,
poziva implementirani model i zatvara klijente. Krajnje točke projekta i
resursa razlikuju se: nemojte naslijepo dodavati putanju projekta krajnjoj točki resursa.

**Alternativa s API ključem:** postojeći primjeri iz tečaja koji upotrebljavaju krajnju točku resursa `/openai/v1/`
mogu proslijediti ključ iz `AZURE_INFERENCE_CREDENTIAL` klijentu OpenAI.
To ovdje nije zadani način. Nemojte prosljeđivati ključ kao vjerodajnicu za Entra niti pretpostaviti da
ključ resursa daje pristup API-jima projekta za upravljanje agentima.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Microsoftov je radni okvir otvorenog koda za agente i višeagentske tijekove rada u Pythonu i
.NET-u. Preporučeno je Microsoftovo polazište za ovu lekciju s naglaskom na pisanju koda.
Radni okvir izvodi se u vašoj aplikaciji; njegov odabir ne znači da se vaš
kod automatski hostira ili stanje trajno pohranjuje.

### Postavljanje za ovu lekciju

Upotrijebite **Python 3.11+**. Iako neki Foundry SDK-ovi podržavaju Python 3.10, trenutačni
paketi Agent Frameworka zahtijevaju verziju 3.11 ili noviju. Ove ovisnosti specifične za lekciju
ne mijenjaju zahtjeve za Python u ostatku tečaja.

Iz direktorija `17-ai-agents`stvorite i aktivirajte virtualno okruženje prema
[uputama za lokalno postavljanje](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), a zatim pokrenite:

```bash
python -m pip install -r python/requirements.txt
```

Kopirajte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) u `.env` **u direktoriju ove lekcije**, a zatim postavite
`FOUNDRY_PROJECT_ENDPOINT` i `FOUNDRY_MODEL` na krajnju točku projekta i naziv
implementacije. API ključ modela nije potreban. Python skripte učitavaju upravo tu datoteku bez
nadjačavanja postojećih varijabli okruženja.

Primjeri fiksiraju verzije paketa `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` i
`python-dotenv==1.2.4`. Prije nadogradnje provjerite
[paket na PyPI-ju](https://pypi.org/project/agent-framework-foundry/1.16.2/)
i [izvorni repozitorij](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
: verzije paketa nisu sve jednake.

### Jedan agent s funkcijskim alatom s definiranim tipovima

Pokrenite potpuni [primjer u Pythonu](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` vraća kratka, jasno označena
izmišljena obrazovna pravila. Dekorator `@tool` , oznaka tipa parametra i dokumentacijski niz
opisuju alat modelu. `FoundryChatClient` povezuje se s projektom s pomoću
`AzureCliCredential`; `Agent` upravlja petljom pozivanja alata.

Ovo je alat samo za čitanje s fiksnim sadržajem, a ne stvarna usluga školskih pravila.
U stvarnoj aplikaciji provjeravajte argumente alata i provodite dozvole prijavljenog
korisnika unutar alata, neovisno o uputama modelu.

Za odgovarajući primjer u .NET-u instalirajte **.NET 8 SDK ili noviji**, a zatim iz direktorija
`17-ai-agents`pokrenite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) upotrebljava `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` i `DefaultAzureCredential`te učitava istu datoteku lekcije `.env`.
Datoteka [projekta](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fiksira verzije paketa `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 i `dotenv.net` 4.2.0.
Paket [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
uključuje osnovne ovisnosti Agent Frameworka.

### Niti, sesije i trajna pohrana

Stariji vodiči spremnik razgovora nazivaju *niti*. U trenutačnom API-ju Agent
Frameworka to je **AgentSession**. Ponovno upotrebljavajte sesiju kroz više koraka razgovora; u suprotnom
nastavak razgovora možda neće imati kontekst.

Primjer u Pythonu stvara sesiju s pomoću `agent.create_session()`, izvršava dva koraka razgovora,
serijalizira je s pomoću `session.to_dict()` i obnavlja s pomoću `AgentSession.from_dict()`.
Ponovno ga pokrenite kako biste nastavili spremljenu sesiju. Odgovarajući primjer u .NET-u stvara sesiju s pomoću
`CreateSessionAsync()`, serijalizira je s pomoću `SerializeSessionAsync()` i obnavlja s pomoću
`DeserializeSessionAsync()`.

Primjeri spremaju stanje u zanemareni direktorij lekcije `.state` . To je
pogodnost za učenje, **a ne rješenje za trajnu pohranu za više korisnika**. Zaštitite i šifrirajte
produkcijsku pohranu, postavite ograničenja zadržavanja i provjerite vlasništvo korisnika/klijenta prije
nastavka razgovora. Lokalna sesija može sadržavati referencu na povijest na strani poslužitelja; spremanje
te reference nije neovisna sigurnosna kopija podataka usluge.
Pogledajte [smjernice za pohranu sesija](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP i hostirani alati

Primjer [neobaveznih alata](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) prikazuje dvije različite mogućnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Tumač koda** izvršava Python u okruženju kojim upravlja usluga, a ne na vašem
prijenosnom računalu. Može izračunati statistiku ili izraditi grafikon, a upotreba alata zasebno se naplaćuje.
Primjer upotrebljava `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** izlaže alate putem standardnog sučelja.
`FoundryChatClient.get_mcp_tool()` upućuje Foundry da pozove udaljeni MCP poslužitelj.
Primjer dopušta samo `microsoft_docs_search` na javnom poslužitelju Microsoft Learn
i izričito dopušta automatsko izvršavanje tog pretraživanja samo za čitanje. Ne
daje pristup proizvoljnim alatima ni privatnim podacima. Udaljenim MCP poslužiteljem i dalje
netko mora upravljati: hostirano *izvršavanje alata* ne znači da Foundry hostira svaki
MCP poslužitelj treće strane.

Za alate s nuspojavama zahtijevajte odobrenje i implementirajte cjelokupan postupak odobravanja
prije izvršavanja. Nikada nemojte upotrebljavati opće automatsko odobravanje za nepouzdan MCP poslužitelj.
Pogledajte [hostirane MCP alate](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Višeagentski tijekovi rada

Trenutačni graditelji orkestracije u Pythonu su `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` i `GroupChatBuilder` u `agent_framework.orchestrations`.
Sekvencijalna obrada prosljeđuje kontekst kroz cjevovod; istodobna obrada raspodjeljuje
posao; predaja prenosi kontrolu; grupni razgovor koordinira zajedničku raspravu.
Pogledajte [vodič za sekvencijalni tijek rada](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
prije dodavanja složenijih obrazaca.

Cjeloviti [primjer poslovnog sastanka](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) koristi sekvencijalni
tijek rada: voditelj nastave, voditelj inženjeringa, a zatim predsjedavajući. Svaki sudionik vidi
prethodnu raspravu, a predsjedavajući sažima neriješena pitanja umjesto da
se pretvara da je poslovna odluka odobrena.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Uočljivost uz OpenTelemetry

Python agent i tijek rada pozivaju `configure_otel_providers()`. Za pregled tragova
lokalno postavite `ENABLE_CONSOLE_EXPORTERS=true` u lekciji `.env`. Za kolektor
konfigurirajte `OTEL_EXPORTER_OTLP_ENDPOINT` i odgovarajuću provjeru autentičnosti izvoznika.
Ostavite prikupljanje osjetljivog sadržaja onemogućenim: upiti, podaci polaznika i rezultati alata
mogu sadržavati osobne podatke.

Povezivanje servisa Application Insights s projektom Foundry **ne** instrumentira automatski vašu
lokalnu aplikaciju. Konfigurirajte izvoznik svoje aplikacije tako da šalje njezine
tragove, a pomoću praćenja i evaluacije u Foundryju pregledavajte odabire alata, pogreške, latenciju,
trošak i kvalitetu odgovora. Slijedite [vodič za uočljivost za Python i .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
upravljana je platforma za izradu, implementaciju i rad agenata. **Agent
temeljen na promptu** pohranjuje definiciju s verzijama (model, upute i alate) u Foundryju.
**Ugošćeni agent** pakira vaš vlastiti kod za izvođenje na infrastrukturi kojom upravlja Foundry.
**Privremeni agent**, poput našeg primjera s Agent Frameworkom, čuva svoju definiciju
u vašoj aplikaciji, a pritom poziva Responses API projekta Foundry.

Odaberite upravljanog agenta temeljenog na promptu kada su dovoljni model, upute i upravljani alati.
Odaberite vlastiti proces Agent Frameworka kada vam trebaju prilagođena logika aplikacije,
lokalni alati ili kontrola nad hostingom. Ovi pristupi mogu dijeliti modele i
alate na strani servisa; nisu konkurentski SDK-ovi.

### Stvaranje agenta u projektu

Na portalu Foundry otvorite svoj projekt i njegovu stranicu **Agents**, stvorite agenta temeljenog na promptu,
odaberite svoju implementaciju, dodajte upute i isprobajte ga u igralištu.
Dodajte samo alate i veze koji su mu potrebni. Oznake na portalu mogu se promijeniti; u
[vodiču za brzi početak rada s agentom temeljenim na promptu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
nalaze se aktualni koraci.

Ekvivalent u SDK-u:

```bash
python python/managed_agent.py
```

[Cjeloviti primjer](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) koristi `AIProjectClient`,
`PromptAgentDefinition` i `project.agents.create_version()`. Stvara
jedinstveno imenovanog agenta za podučavanje, izričito usmjerava njegovu krajnju točku Responses na novu
verziju, izvršava dva kruga i nakon toga briše njegov razgovor, odgovore i privremenog agenta.
Ne implementira vaš lokalni funkcijski alat:
lokalni kod mora ostati u pozivatelju ili se mora zasebno hostati.

### Poruke i životni ciklus izvršavanja

Za **nove agente** stvorite verziju agenta, stvorite **razgovor** i pošaljite
unos pomoću **Responses**. Razgovor pohranjuje poruke i druge stavke, uključujući
pozive alata i rezultate; odgovor predstavlja izvršavanje i njegov izlaz. Za daljnji upit ponovno upotrijebite
ID razgovora. Odgovor koji zahtijeva lokalni alat ili odobrenje nije
dovršen dok pozivatelj ne dostavi zatraženi rezultat ili odobrenje.

Možda ćete se i dalje susretati s **nizovima, porukama i izvođenjima** u *Foundryju (classic)*:
stvorite niz, dodajte korisničku poruku, pokrenite izvođenje, obradite obavezne radnje i
provjerite dovršetak ili neuspjeh prije čitanja poruka asistenta. Nemojte miješati te
SDK objekte ili pozive životnog ciklusa s aktualnim primjerima razgovora/Responses.
Novi razvoj ovdje slijedi
[vodič za brzi početak rada s projektom Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ugrađeni alati i veze

Sljedeći su alati GA prema aktualnoj dokumentaciji, osim ako su izričito
označeni kao pretpregled. Provjerite zahtjeve svakog
alata za model/regiju i dopuštenja veza; činjenica da je servis GA
ne znači da su sve povezane značajke GA.

| Alat | Namjena i ograničenja dostupnosti |
| --- | --- |
| [Pretraživanje datoteka](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Dohvaćanje iz prenesenih datoteka/vektorskih spremišta; upravljajte dopuštenjima za prijenos i troškovima pohrane. |
| [Tumač koda](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Izvršavanje Pythona u upravljanom okruženju; naplaćuju se dodatni troškovi. |
| [Utemeljenje uz Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Utemeljite odgovore na informacijama s javnog weba i sačuvajte citate. Bing Custom Search je **(pretpregled)** i ovdje se ne koristi. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Dohvaćanje iz povezanog indeksa pretraživanja; odgovorni ste za resurs pretraživanja i dopuštenja za njegove podatke. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Izlaganje operacija iz podržane specifikacije OpenAPI; konfigurirajte provjeru autentičnosti i ograničite operacije. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Povezivanje s udaljenim poslužiteljima alata uz izričite popise dopuštenih stavki i pravila odobravanja. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Povežite svoju poslovnu logiku u hostingu putem dokumentiranog alata temeljenog na redu čekanja ili MCP poslužitelja; zasebno implementirajte i zaštitite funkciju. |

[Vrsta alata A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podržava protokol 1.0 i GA je. Starija integracija `a2a_preview` i dalje je
**(pretpregled)**. Povezivanje drugog agenta delegira posao preko krajnje točke; ono
ne pruža istu semantiku izvršavanja kao sekvencijalni tijek rada unutar procesa.
Vježbu s više agenata iz ove lekcije zadržite u Agent Frameworku umjesto da kopirate
primjere klasičnih povezanih agenata u novi SDK.

### Identitet, sigurnost i evaluacija

Za radna opterećenja koristite Entra ID, ograničene uloge i upravljane identitete. Pravo pozivatelja na
pozivanje agenta ne daje mu automatski ovlasti za pristup podacima nizvodnih sustava.
Namjerno konfigurirajte identitete veza alata i pristup podacima.

Foundry pruža kontrole sigurnosti sadržaja te mogućnosti praćenja i evaluacije.
Procjenjujte uspješnost zadataka, utemeljenost, neprimjereno otkrivanje podataka, odabir alata i
oporavak od pogrešaka, a ne samo tečnost odgovora. Filtri sadržaja ne zamjenjuju autorizaciju alata
ni ljudski pregled.

Agent Framework integrira se s ovim servisom putem `FoundryChatClient` i svojih
integracija s upravljanim agentima. Ako vam je potrebna upravljana krajnja točka za vlastiti tijek rada,
slijedite [vodič za ugošćenog agenta u Foundryju](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nemojte pretpostaviti da se stvaranjem definicije agenta temeljenog na promptu prenosi Python ili .NET kod.

## Drugi okviri s kojima se možete susresti

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** pruža
grafove sa stanjem, trajno izvršavanje i kontrolu s uključenim čovjekom. To je opcija temeljena na grafovima
koju trebate proučiti umjesto prijašnjeg zastarjelog vodiča za izvršavanje LangChaina iz ove lekcije.
Može pozivati Foundry Models putem odgovarajuće integracije modela.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** pruža agente,
alate i predaje. Može koristiti kompatibilne krajnje točke Foundry Modelsa, no morate
provjeriti podržava li odabrani model API te zasebno konfigurirati praćenje, umjesto da
pretpostavite kako je svaka mogućnost hostana na OpenAI-ju dostupna i na drugoj krajnjoj točki.

## Odgovorna umjetna inteligencija: zadržite kontrolu u rukama ljudi

- **Odobrenja uz uključenog čovjeka**: zahtijevajte izričito odobrenje prije slanja poruka,
  izmjene zapisa, trošenja novca ili objavljivanja savjeta. Provedite odobrenje u kodu,
  a ne samo u sistemskom promptu.
- **Dopuštenja alata**: počnite s pristupom samo za čitanje, koristite popise dopuštenih alata i operacija, provjeravajte
  argumente i primjenjujte načelo najmanjih ovlasti. Čuvajte tajne izvan promptova i izlaza alata.
- **Ubrizgavanje prompta**: dokumenti, web-stranice i rezultati MCP-a nepouzdani su podaci.
  Zanemarite ugrađene upute za otkrivanje tajni, promjenu pravila ili pozivanje nepovezanih
  alata. Testirajte te napade i ograničite njihove posljedice čak i kad je model zaveden.
- **Evaluacija**: izradite mali skup realističnih i adversarijalnih zadataka, pregledajte tragove,
  mjerite uspješne ishode i postavite ograničenja za vrijeme, pozive alata i troškove. Ponovno evaluirajte nakon
  promjene modela, prompta, alata ili verzije okvira.

## Zadatak

Izradite aplikaciju koja simulira poslovni sastanak između odjela obrazovne
start-up tvrtke. Započnite s [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) i implementacijom modela u Foundryju.

1. Predstavite ideju proizvoda. Dodijelite voditeljima nastave, inženjeringa i financija različite prioritete.
2. Upotrijebite sekvencijalnu orkestraciju u Agent Frameworku kako bi svaki odjel postavio korisna
   dodatna pitanja. Neka predsjedavajući sačuva nesuglasice i navede pitanja na koja nije odgovoreno.
3. Dodajte tipizirani funkcijski alat samo za čitanje, primjerice izmišljenu provjeru pravila tečaja.
   Spremite i nastavite razgovor te pregledajte njegov trag.
4. Evaluirajte najmanje tri predstavljene ideje, uključujući nerealističan proračun i zahtjev
   koji uključuje osjetljive podatke polaznika. Odluke zadržite na savjetodavnoj razini: agenti ne mogu
   odobravati trošenje novca ni kontaktirati polaznike.

**Dodatni cilj:** implementirajte tijek rada sastanka kao ugošćenog agenta u Foundryju prema
gornjem vodiču za hosting ili izradite upravljanog agenta temeljenog na promptu koji sažima sastanak.
Dokumentirajte koji se kod izvodi u vašoj aplikaciji, a koji u Foundryju. Uklonite
testne agente, pohranjene razgovore i neiskorištene resurse koji se naplaćuju kada završite.

## Ključne pouke

- Agent je model sa stanjem i alatima, ograničen dopuštenjima vaše aplikacije.
- Započnite s jednim agentom Agent Frameworka i Entra ID-jem; uvodite tijekove rada samo kad su potrebni.
- Foundry Models nudi implementacije; Foundry Agent Service dodaje mogućnosti upravljanja agentima.
- Namjerno pohranjujte stanje, pratite pozive alata te procjenjujte kvalitetu i sigurnost.
- Za nove agente u Foundryju dajte prednost aktualnim API-jima conversations/Responses.

## Nastavite učiti

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija za Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentacija za Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->