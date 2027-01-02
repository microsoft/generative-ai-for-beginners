[![video lekcija o AI agentima (snimljena prije ovog ažuriranja iz prosinca 2026.)](../../../translated_images/hr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Izrada AI agenata

## Uvod

AI agenti kombiniraju jezični model s alatima i stanjem razgovora. Umjesto da samo
predlaže što učiniti, agent može odabrati dostupan alat, pregledati njegov rezultat i
odlučiti što učiniti sljedeće. Vi, kao razvojni inženjer, odlučujete koje radnje smije poduzeti.

Ova lekcija obrađuje tri komplementarna gradivna bloka na Microsoftovoj platformi:

- **Microsoft Agent Framework**: za pisanje i orkestraciju agenata u Pythonu ili .NET-u.
- **Foundry Agent Service**: za korištenje upravljane usluge za definicije agenata, razgovore i alate.
- **Microsoft Foundry Models**: za pronalaženje i implementaciju modela koje pozivaju vaši agenti.

Izvorni video predstavlja ranije okvire. Slijedite primjere u nastavku za
trenutačnu implementaciju. Informacije o proizvodima i paketima provjerene su **4. prosinca 2026.**.

## Ciljevi učenja

Nakon ove lekcije moći ćete:

- Objasniti **definiciju agenta: LLM + stanje + alati** .
- Izraditi agenta pomoću Agent Frameworka s tipiziranim funkcijskim alatom i autentifikacijom Microsoft Entra ID.
- Sačuvati stanje razgovora i koordinirati nekoliko agenata.
- Odabrati između pokretanja vlastite agentske aplikacije i korištenja usluge Foundry Agent Service.
- Procijeniti ponašanje agenta i zaštititi alate dopuštenjima i ljudskim odobrenjem.

## Što su AI agenti?

**AI agenti omogućuju velikim jezičnim modelima (LLM-ovima) izvršavanje zadataka tako što im daju pristup
stanju i alatima.**

![Agent objedinjuje jezični model, stanje razgovora i alate kako bi izvršio korisnikov zahtjev.](../../../translated_images/hr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veliki jezični model** – Model tumači zahtjev i predlaže sljedeću radnju.
Zadana verzija u tekstu tečaja je `gpt-6-luna` (verzija Azure `2026-09-22`), implementirana pod
nazivom koji odaberete. Objavljeni datum njezina povlačenja je **11. ožujka 2028.**. Oznaka GA ne
potvrđuje dostupnost u svim regijama, kompatibilnost s alatima ni šestomjesečno jamstvo.
Pratite [pregled životnog ciklusa davatelja usluge](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
i zatim provjerite agentske alate i stanje razgovora iz ove lekcije u svojoj implementaciji.
Za zaključivanje s alatima upotrijebite Responses; pozivi funkcija u Chat Completionsu zahtijevaju
`reasoning_effort="none"` za ovaj model.

**Stanje** – Povijest razgovora, rezultati alata i podaci aplikacije daju kontekst
za sljedeći red. Stanje nije isto što i treniranje modela i ne
zadržava se automatski nakon ponovnog pokretanja procesa.

**Alati** – Funkcije, usluge pretraživanja, API-ji ili drugi agenti izvršavaju određene zadatke.
Model zatraži poziv alata; aplikacija ili usluga izvršava ga.
Davanje alata modelu ne daje mu dopuštenje za zaobilaženje kontrola pristupa vaše aplikacije.

## Kada koristiti agente

Agenti su korisni kada sljedeći korak ovisi o informacijama otkrivenima tijekom zadatka.
Obrazovni asistent mogao bi dohvatiti smjernice za tečaj, provjeriti preduvjete lekcije i
postaviti polazniku dodatno pitanje. Agent za podršku mogao bi dijagnosticirati problem i sastaviti
zahtjev koji će odobriti neka osoba.

Za fiksni izračun ili predvidljiv slijed koristite običan kod. Koristite dohvat i jedan
poziv modela kada vam treba samo odgovor utemeljen na dokumentima. Više agenata
povećava latenciju, troškove i mogućnost pogrešaka: počnite s jednim i dodajte druge samo ako za to postoji jasan razlog.

| Vaša potreba | Prikladan početak | Čime upravljate |
| --- | --- | --- |
| Prilagođena Python//.NET logika, izričiti tijekovi rada i lokalni alati | Microsoft Agent Framework | Vaša aplikacija, hosting, pohrana stanja i telemetrija |
| Upravljane definicije agenata, alati i razgovori na strani usluge | Foundry Agent Service | Konfiguracija agenata, pristup, evaluacije i povezani resursi; Foundry upravlja uslugom agenata |
| Postojeća aplikacija temeljena na grafovima ili drugi ekosustav | Drugi okviri, kao što je LangGraph | Vaša aplikacija i integracije okvira; Foundry i dalje može pružati modele |

Ove se mogućnosti međusobno ne isključuju. Agent Framework može pozivati Foundry Agent Service,
a kod Agent Frameworka može se zapakirati kao agent hostan u Foundryju.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
pruža katalog modela Microsofta, OpenAI-ja i drugih davatelja usluga. Na kartici
modela provjerite licencu, životni ciklus, podržane API-je, pozivanje alata, regije i cijene.
Nemojte pretpostaviti da će promjena naziva modela očuvati ponašanje agenta.

### Implementacija modela i autentifikacija

1. Slijedite [upute za postavljanje davatelja usluge u tečaju](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   i [brzi početak za resurs Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   kako biste stvorili resurs i projekt Foundry u svojoj pretplati na Azure.
2. U [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   odaberite `gpt-6-luna` verziju `2026-09-22` i implementirajte je putem dostupne implementacije **Global Standard** .
   Zabilježite **naziv implementacije**, a ne samo ID modela iz kataloga.
3. Kopirajte **krajnju točku projekta** sa stranice pregleda/pozdravnog zaslona projekta. Izgleda ovako:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Zatražite od administratora dodjelu uloge **Foundry User** na odgovarajućem opsegu (koja se ranije zvala **Azure AI User**) kako biste pozivali modele i agente
   Za stvaranje resursa ili implementacija potrebna su dodatna
   dopuštenja; pogledajte [preduvjete brzog početka](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instalirajte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   pokrenite `az login`, a zatim odaberite željenu pretplatu pomoću `az account set --subscription <subscription-id>`.
   Primjeri koriste `AzureCliCredential` lokalno. U Azureu dajte prednost namjerno
   konfiguriranom upravljanom identitetu, a ne CLI sesiji razvojnog inženjera.

> [!IMPORTANT]
> Foundry omogućuje jednostavno istraživanje modela, **ali ne jamči besplatno zaključivanje**.
> Prije pokretanja primjera provjerite ispunjavate li uvjete za probno korištenje, naplatu pretplate, troškove modela i alata te kvote.
> Postavite proračun i uklonite resurse koji vam više nisu potrebni.

### Razumijevanje mogućnosti implementacije

**Poslužiteljski bez API-ja** znači da Microsoft upravlja infrastrukturom za zaključivanje. Unutar te
mogućnosti, **Standard** naplaćuje se po tokenu, dok se za implementacije **Provisioned** rezervira
propusni kapacitet. Globalne mogućnosti, mogućnosti podatkovne zone i geografske mogućnosti utječu na to
gdje se obrađuje zaključivanje. Za ovu vježbu obično nije potreban dodijeljeni kapacitet.
Upravljano računalstvo zasebna je mogućnost za modele kojima je potrebno namjensko računalstvo.
Pogledajte [usporedbu vrsta implementacije](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Usmjerivač modela**, verzija `2025-11-18`općenito je dostupna i odabire među podržanim temeljnim
modelima. Ne zamjenjuje provjeru kompatibilnosti s alatima ni evaluaciju rezultata.
Za ovu lekciju koristite određenu implementaciju kako biste lakše protumačili usporedbe.

> [!NOTE]
> **Ranije ste koristili GitHub Models? Evo kako prijeći na drugo rješenje.** Usluga je povučena iz upotrebe
> **30. srpnja 2026.**, uključujući njezin API za zaključivanje. Izradite projekt Foundry, implementirajte
> model, zamijenite krajnju točku i zamijenite stari token za pristup modelu autentifikacijom Entra ID.
> Uklonite stari tajni ključ za pristup modelu iz okruženja.
> Pogledajte [službeni vodič za migraciju](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Sljedeće je usporedba migracije, **a ne izvršiv primjer naslijeđenog načina rada**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Cjeloviti primjer [pristupa modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) učitava `.env`, provodi autentifikaciju,
poziva implementirani model i zatvara njegove klijente. Krajnje točke projekta i resursa
različite su: nemojte nasumično dodavati put projekta krajnjoj točki resursa.

**Alternativa s ključem API-ja:** postojeći primjeri tečaja koji koriste krajnju točku resursa `/openai/v1/`
mogu proslijediti ključ iz `AZURE_INFERENCE_CREDENTIAL` klijentu OpenAI.
Ovo ovdje nije zadana mogućnost. Nemojte prosljeđivati ključ kao vjerodajnicu Entra ni pretpostaviti da
ključ resursa omogućuje pristup API-jima za upravljanje agentima projekta.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Microsoftov je okvir otvorenog koda za agente i tijekove rada s više agenata u Pythonu i
.NET-u. Preporučeno je Microsoftovo polazište za pisanje koda u ovoj lekciji.
Okvir se izvršava u vašoj aplikaciji; odabirom okvira ne hosta se automatski vaš
kod niti se trajno pohranjuje vaše stanje.

### Postavljanje za ovu lekciju

Za novo okruženje upotrijebite **Python 3.14.11** ; **Python 3.12** minimalna je verzija za tečaj.
Prikvačene pakete Agent Frameworka iz ove lekcije držite u zasebnom virtualnom
okruženju umjesto da ih miješate s ovisnostima u korijenskom direktoriju tečaja.

U direktoriju `17-ai-agents`izradite i aktivirajte virtualno okruženje pomoću
[uputa za lokalno postavljanje](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), a zatim pokrenite:

```bash
python -m pip install -r python/requirements.txt
```

Kopirajte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) u `.env` **u direktoriju ove lekcije**, zatim postavite
`FOUNDRY_PROJECT_ENDPOINT` i `FOUNDRY_MODEL` na krajnju točku projekta i naziv implementacije
. Nije potreban API ključ modela. Python skripte učitavaju upravo ovu datoteku bez
nadjačavanja postojećih varijabli okruženja.

Primjeri fiksiraju verzije `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` i
`python-dotenv==1.2.4`. Prije nadogradnje provjerite
[paket na PyPI-ju](https://pypi.org/project/agent-framework-foundry/1.16.2/)
i [uzvodni repozitorij](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
: verzije paketa nisu sve jednake.

### Jedan agent s tipiziranim funkcijskim alatom

Pokrenite cjeloviti [primjer za Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` vraća kratku, jasno označenu
izmišljenu obrazovnu politiku. Dekorator, `@tool` anotacija parametra i docstring
opisuju alat modelu. `FoundryChatClient` povezuje se s vašim projektom pomoću
`AzureCliCredential`; `Agent` upravlja petljom pozivanja alata.

Ovo je alat samo za čitanje s fiksnim sadržajem, a ne aktivna usluga školskih pravila.
U stvarnoj aplikaciji provjerite argumente alata i unutar alata nametnite
dopuštenja prijavljenog korisnika, neovisno o uputama modela.

Za ekvivalentni primjer za .NET instalirajte **.NET SDK 8 ili noviji**, zatim iz direktorija
`17-ai-agents`pokrenite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) koristi `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` i `DefaultAzureCredential`, a učitava istu lekciju `.env`.
Datoteka [projekta](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fiksira verziju `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 i `dotenv.net` 4.2.0.
Paket [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
uključuje osnovne ovisnosti Agent Frameworka.

### Niti, sesije i trajna pohrana

U starijim se vodičima spremnik razgovora naziva *niti*. U trenutačnom API-ju okvira Agent
Framework to je **AgentSession**. Ponovno upotrijebite sesiju između poruka; u suprotnom
nastavak razgovora možda neće imati kontekst.

Primjer za Python stvara sesiju pomoću `agent.create_session()`, izvršava dva reda,
serijalizira je pomoću `session.to_dict()` i vraća iz serijaliziranog oblika pomoću `AgentSession.from_dict()`.
Pokrenite ga ponovno da biste nastavili spremljenu sesiju. Ekvivalentni primjer za .NET stvara sesiju pomoću
`CreateSessionAsync()`, serijalizira je pomoću `SerializeSessionAsync()` i vraća iz serijaliziranog oblika pomoću
`DeserializeSessionAsync()`.

Primjeri spremaju stanje u zanemareni direktorij `.state` lekcije. Ovo je
praktično za podučavanje, **ali nije rješenje za trajnu pohranu podataka više korisnika**. Zaštitite i šifrirajte
produkcijsku pohranu, postavite ograničenja zadržavanja i prije/nastavljanja razgovora provjerite pripada li korisniku
odnosni klijent. Lokalna sesija može upućivati na povijest pohranjenu na poslužitelju; spremanje
te reference nije neovisna sigurnosna kopija podataka usluge.
Pogledajte [smjernice za pohranu sesija](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP i hostani alati

Neobavezni primjer [s alatima](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) prikazuje dvije različite mogućnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** izvršava Python u okruženju kojim upravlja usluga, a ne na vašem
prijenosnom računalu. Može izračunati statistiku ili izraditi grafikon, a njegovo korištenje zasebno se naplaćuje.
Primjer koristi `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** izlaže alate putem standardnog sučelja.
`FoundryChatClient.get_mcp_tool()` govori Foundryju da pozove udaljeni MCP poslužitelj.
Primjer dopušta samo `microsoft_docs_search` na javnom poslužitelju Microsoft Learn
i izričito dopušta automatsko izvršavanje tog pretraživanja samo za čitanje. Ne
omogućuje pristup proizvoljnim alatima ni privatnim podacima. Udaljeni MCP poslužitelj i dalje mora
netko održavati: hostano izvršavanje *alata* ne znači da Foundry hosta svaki
MCP poslužitelj treće strane.

Za alate sa sporednim učincima zahtijevajte odobrenje i prije izvršavanja implementirajte cijeli postupak odobravanja.
Nikada nemojte koristiti opće automatsko odobravanje za nepouzdan MCP poslužitelj.
Pogledajte [hostane MCP alate](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Tijekovi rada s više agenata

Trenutačni graditelji orkestracije za Python jesu `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` i `GroupChatBuilder` u `agent_framework.orchestrations`.
Sekvencijalna obrada prosljeđuje kontekst kroz slijed, a konkurentna obrada dijeli ga na grane
predaje kontrolu; grupni razgovor koordinira zajedničku raspravu.
Pogledajte [vodič za sekvencijalni tijek rada](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
prije dodavanja složenijih obrazaca.

Cjeloviti [primjer poslovnog sastanka](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) koristi sekvencijalni
tijek rada: voditelj nastave, voditelj inženjeringa, a zatim predsjedavajući. Svaki sudionik vidi
prethodnu raspravu, a predsjedavajući sažima neriješena pitanja umjesto da
se pretvara da je donesena poslovna odluka.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Promatranje uz OpenTelemetry

Python agent i tijek rada pozivaju `configure_otel_providers()`. Za pregled tragova
lokalno postavite `ENABLE_CONSOLE_EXPORTERS=true` u lekciji `.env`. Za kolektor
konfigurirajte `OTEL_EXPORTER_OTLP_ENDPOINT` i odgovarajuću autentifikaciju izvoznika.
Ostavite prikupljanje osjetljivog sadržaja onemogućenim: upiti, podaci polaznika i rezultati alata
mogu sadržavati osobne podatke.

Povezivanje aplikacije Application Insights s projektom Foundry **ne** instrumentira automatski vašu
lokalnu aplikaciju. Konfigurirajte izvoznik svoje aplikacije tako da šalje svoje
tragove i upotrijebite Foundry tracing/evaluation za pregled odabira alata, pogrešaka, latencije,
troškova i kvalitete odgovora. Slijedite vodič za promatranje za [Python i .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je upravljana platforma za izradu, implementaciju i rad agenata. Agent koji se temelji na **upitu
pohranjuje verzioniranu definiciju** u Foundryju. (model, upute i alate) u Foundryju.
Agent **koji se izvršava na hostingu** pakira vaš kod za izvođenje na infrastrukturi kojom upravlja Foundry.
Agent **s kratkim vijekom trajanja**, poput našeg primjera Agent Framework, zadržava svoju definiciju
u vašoj aplikaciji, a pritom poziva Responses API projekta Foundry.

Odaberite upravljani agent koji se temelji na upitu kada su dovoljni model, upute i upravljani alati.
Odaberite vlastiti proces Agent Framework kada vam je potrebna prilagođena logika aplikacije,
lokalni alati ili kontrola nad hostingom. Ovi pristupi mogu dijeliti modele i
alate na strani servisa; nisu konkurentski SDK-ovi.

### Izradite agenta u projektu

Na portalu Foundry otvorite svoj projekt i njegovu stranicu **Agents** , izradite agenta koji se temelji na upitu,
odaberite svoju implementaciju, dodajte upute i isprobajte ga u igralištu.
Dodajte samo alate i veze koji su mu potrebni. Oznake na portalu mogu se promijeniti;
[vodič za brzi početak rada s agentom koji se temelji na upitu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
sadrži aktualne korake.

Ekvivalent putem SDK-a:

```bash
python python/managed_agent.py
```

Cjeloviti primjer [koristi](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) i `AIProjectClient`,
`PromptAgentDefinition` te `project.agents.create_version()`. Izrađuje
jedinstveno imenovanog agenta za nastavu, izričito usmjerava njegovu krajnju točku Responses na novu
verziju, izvodi dva poteza i nakon toga briše njegov razgovor, odgovore i privremeni agent.
Ne implementira vašu lokalnu funkciju-alat:
lokalni kod mora ostati u pozivatelju ili se zasebno ugostiti.

### Poruke i životni ciklus izvršavanja

Za **nove agente**, izradite verziju agenta, izradite **razgovor**, i pošaljite
ulaz pomoću **Responses**. Razgovor pohranjuje poruke i druge stavke, uključujući
pozive alata/i rezultate; odgovor predstavlja izvršavanje i njegov izlaz. Ponovno upotrijebite
ID razgovora za nastavak. Odgovor koji zahtijeva lokalni alat ili odobrenje nije
dovršen dok pozivatelj ne dostavi zatraženi rezultat ili odobrenje.

Možda ćete i dalje nailaziti na **niti, poruke i izvođenja** u *klasičnom Foundryju (stvarate nit, dodajete korisničku poruku, pokrećete izvođenje, obrađujete obavezne radnje i)*:
provjeravate dovršetak
ili neuspjeh prije čitanja poruka asistenta. Nemojte miješati te/objekte SDK-a ili pozive životnog ciklusa s primjerima
trenutačnih API-ja conversations/i Responses.
Novi razvoj ovdje slijedi
[vodič za brzi početak rada s API-jem Responses projekta](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ugrađeni alati i veze

Sljedeće su putanje alata općenito dostupne u aktualnoj dokumentaciji, osim ako su izričito
označene kao pretpregledne. Provjerite zahtjeve svakog
alata za model i/regiju te dopuštenja veza; opća dostupnost servisa
ne znači da su sve povezane značajke općenito dostupne.

| Alat | Namjena i ograničenja dostupnosti |
| --- | --- |
| [Pretraživanje datoteka](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Dohvaća podatke iz prenesenih datoteka i/vektorskih spremišta; upravljajte dopuštenjima za prijenos i troškovima pohrane. |
| [Tumač koda](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Izvršava Python u upravljanom okruženju; naplaćuju se dodatni troškovi. |
| [Utemeljenje pomoću Bing Searcha](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Utemeljuje odgovore na javnim internetskim informacijama i čuva citate. Bing Custom Search je **(u pretpregledu)** i ovdje se ne koristi. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Dohvaća podatke iz povezanog indeksa pretraživanja; resurs pretraživanja i dopuštenja za njegove podatke ostaju vaša odgovornost. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Izlaže operacije iz podržane specifikacije OpenAPI; konfigurirajte autentifikaciju i ograničite operacije. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Povezuje udaljene poslužitelje alata uz izričite popise dopuštenih stavki i pravila odobravanja. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Povežite svoju poslovnu logiku koja se izvršava na hostingu putem dokumentiranog alata temeljenog na redu čekanja ili MCP poslužitelja; zasebno implementirajte i zaštitite funkciju. |

[Vrsta alata A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podržava protokol 1.0 i općenito je dostupna. Starija `a2a_preview` integracija ostaje u
**(pretpregledu)**. Povezivanjem drugog agenta delegira se posao preko krajnje točke; to
ne pruža istu semantiku izvršavanja kao sekvencijalni tijek rada unutar procesa.
Vježbu s više agenata u ovoj lekciji zadržite u Agent Frameworku umjesto da kopirate
primjere povezanih agenata iz klasičnog SDK-a u novi SDK.

### Identitet, sigurnost i evaluacija

Za radna opterećenja koristite Entra ID, ograničene uloge i upravljane identitete. Pravo pozivatelja na
pozivanje agenta ne odobrava automatski pristup njegovim nizvodnim podacima.
Pažljivo konfigurirajte identitete veza alata i pristup podacima.

Foundry nudi kontrole sigurnosti sadržaja i mogućnosti praćenja/evaluacije.
Procjenjujte uspješnost zadatka, utemeljenost, neprimjereno otkrivanje, odabir alata i
oporavak od pogrešaka, a ne samo tečne odgovore. Filtri sadržaja ne zamjenjuju autorizaciju
alata ni ljudski pregled.

Agent Framework integrira se s ovim servisom putem `FoundryChatClient` i svojih
integracija upravljanih agenata. Ako vam je potrebna upravljana krajnja točka za vlastiti tijek rada,
slijedite vodič za [agente na hostingu Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nemojte pretpostavljati da se izradom definicije agenta koji se temelji na upitu prenosi Python ili .NET kod.

## Drugi okviri na koje možete naići

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** omogućuje
grafove sa stanjem, trajno izvršavanje i kontrolu s uključenim čovjekom. To je opcija temeljena na grafovima
koju možete naučiti umjesto nekadašnjeg vodiča ove lekcije za zastarjeli izvršitelj LangChain.
Može pozivati Foundry Models putem odgovarajuće integracije modela.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** omogućuje agente,
alate i predaju kontrole. Može koristiti kompatibilne krajnje točke Foundry Models, ali morate
provjeriti podržava li odabrani model API te zasebno konfigurirati praćenje, umjesto da
pretpostavite da je svaka mogućnost hostirana na OpenAI-ju dostupna i na drugoj krajnjoj točki.

## Odgovorna umjetna inteligencija: zadržite ljude u kontroli

- **Odobrenja uz uključivanje čovjeka**: zahtijevaju izričito odobrenje prije slanja poruka,
  mijenjanja zapisa, trošenja novca ili objavljivanja savjeta. Provedite odobrenje u kodu,
  a ne samo u sistemskom upitu.
- **Dopuštenja alata**: započnite s pristupom samo za čitanje, dopustite samo odobrene alate i operacije, provjeravajte
  argumente i primjenjujte načelo najmanjih ovlasti. Tajne držite izvan upita i izlaza alata.
- **Ubrizgavanje upita**: dokumenti, web-stranice i rezultati MCP-a nepouzdani su podaci.
  Zanemarite ugrađene upute za otkrivanje tajni, izmjenu pravila ili pozivanje nepovezanih
  alata. Testirajte takve napade i ograničite njihov učinak čak i ako je model prevaren.
- **Evaluacija**: izradite manji skup realističnih i adversarijalnih zadataka, pregledajte tragove,
  mjerite uspješne ishode i postavite ograničenja za vrijeme, broj/poziva alata i/troškove. Ponovno evaluirajte nakon
  promjene modela, upita, alata ili verzije okvira.

## Zadatak

Izradite aplikaciju koja simulira poslovni sastanak između odjela obrazovnog
startupa. Započnite s datotekom [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) i implementacijom modela Foundry.

1. Predstavite ideju proizvoda. Dodijelite nastavnom, inženjerskom i financijskom odjelu različite prioritete.
2. Upotrijebite sekvencijsku orkestraciju Agent Frameworka tako da svaki odjel postavi korisna
   dodatna pitanja. Neka predsjedavajući sačuva neslaganja i navede pitanja na koja nije odgovoreno.
3. Dodajte tipizirani funkcijski alat samo za čitanje, primjerice dohvat izmišljene politike kolegija.
   Spremite i nastavite razgovor te pregledajte njegov trag.
4. Procijenite najmanje tri prijedloga, uključujući nerealističan proračun i zahtjev
   koji uključuje osjetljive podatke polaznika. Odluke neka budu samo savjetodavne: agenti ne mogu
   odobravati troškove ni kontaktirati polaznike.

**Dodatni izazov:** Implementirajte tijek rada sastanka kao agenta na hostingu Foundry prema
gornjem vodiču za hosting ili izradite upravljanog agenta koji se temelji na upitu i sažima sastanak.
Dokumentirajte koji se kod izvršava u vašoj aplikaciji, a koji u Foundryju. Uklonite
testne agente, pohranjene razgovore i neiskorištene resurse koji se naplaćuju kada završite.

## Ključne pouke

- Agent je model sa stanjem i alatima, ograničen dopuštenjima vaše aplikacije.
- Započnite s jednim agentom Agent Frameworka i Entra ID-jem; uvodite tijekove rada samo kada su potrebni.
- Foundry Models nudi implementacije; Foundry Agent Service dodaje mogućnosti upravljanih agenata.
- Namjenski pohranjujte stanje, pratite pozive alata i procjenjujte kvalitetu i sigurnost.
- Za nove agente u Foundryju/preferirajte aktualne API-je conversations i Responses.

## Nastavite učiti

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [dokumentacija za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [dokumentacija za Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [dokumentacija za Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->