[![video lekcija o agentima umjetne inteligencije (snimljena prije ovog ažuriranja iz prosinca 2026.)](../../../translated_images/hr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Izrada agenata umjetne inteligencije

## Uvod

Agenti umjetne inteligencije kombiniraju jezični model s alatima i stanjem razgovora. Umjesto da samo
predlaže što učiniti, agent može odabrati dostupni alat, pregledati njegov rezultat i
odlučiti što dalje učiniti. Vi, kao razvojni inženjer, određujete koje radnje može poduzeti.

Ova lekcija obrađuje tri komplementarna gradivna bloka na Microsoftovoj platformi:

- **Microsoft Agent Framework**: za pisanje i orkestraciju agenata u Pythonu ili .NET-u.
- **Foundry Agent Service**: za korištenje upravljane usluge za definicije agenata, razgovore i alate.
- **Microsoft Foundry Models**: za otkrivanje i implementaciju modela koje pozivaju vaši agenti.

Izvorni video predstavlja ranije okvire. Za aktualnu implementaciju slijedite primjere u nastavku.
Informacije o proizvodima i paketima provjerene su **4. prosinca 2026.**.

## Ciljevi učenja

Nakon ove lekcije moći ćete:

- Objasniti **LLM + stanje + alati** kao definiciju agenta.
- Izraditi agenta Agent Framework s tipiziranim funkcijskim alatom i provjerom autentičnosti Microsoft Entra ID.
- Sačuvati stanje razgovora i koordinirati više agenata.
- Odabrati između pokretanja vlastite aplikacije agenta i korištenja Foundry Agent Service.
- Procijeniti ponašanje agenta i zaštititi alate dozvolama i ljudskim odobrenjem.

## Što su agenti umjetne inteligencije?

**Agenti umjetne inteligencije omogućuju velikim jezičnim modelima (LLM-ovima) da obavljaju zadatke tako što im daju pristup
stanju i alatima.**

![Agent kombinira jezični model, stanje razgovora i alate kako bi postupio prema korisnikovu zahtjevu.](../../../translated_images/hr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Veliki jezični model** – Model tumači zahtjev i predlaže sljedeću radnju.
Primjeri u katalogu Foundry obuhvaćaju `gpt-5-mini` (verzije `2025-08-07`),
`gpt-5.4-mini` (verzije `2026-03-17`) i `Llama-3.3-70B-Instruct`. One su
općenito dostupne ((GA)) u provjerenoj
[tablici životnog ciklusa modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Oznaka GA ne znači da je model dostupan u svakoj regiji ili kompatibilan sa svakim alatom. Ova lekcija
koristi zadani model tečaja, `gpt-5-mini`, implementiran pod nazivom koji odaberete.

**Stanje** – Povijest razgovora, rezultati alata i podaci aplikacije pružaju kontekst
za sljedeći potez. Stanje nije isto što i treniranje modela i ne
zadržava se automatski nakon ponovnog pokretanja procesa.

**Alati** – Funkcije, usluge pretraživanja, API-ji ili drugi agenti izvršavaju određene zadatke.
Model zatraži poziv alata; vaša aplikacija ili usluga izvršava ga.
Davanje alata modelu ne daje mu dopuštenje da zaobiđe kontrole pristupa vaše aplikacije.

## Kada koristiti agente

Agenti su korisni kada sljedeći korak ovisi o informacijama otkrivenima tijekom zadatka.
Obrazovni pomoćnik mogao bi dohvatiti upute za tečaj, provjeriti preduvjete lekcije i
postaviti polazniku dodatno pitanje. Agent za podršku mogao bi dijagnosticirati problem i sastaviti
zahtjev za odobrenje koji će pregledati osoba.

Za fiksni izračun ili predvidljiv slijed upotrijebite običan kod. Upotrijebite dohvat i jedan
poziv modela kada vam treba samo odgovor utemeljen na dokumentima. Više agenata
povećava latenciju, troškove i mogućnost pogrešaka: počnite s jednim i dodajte druge samo uz jasan razlog.

| Vaša potreba | Prikladna početna opcija | Što je u vašoj domeni upravljanja |
| --- | --- | --- |
| Prilagođena logika u Pythonu//.NET-u, eksplicitni tijekovi rada i lokalni alati | Microsoft Agent Framework | Vaša aplikacija, hosting, pohrana stanja i telemetrija |
| Upravljane definicije agenata, alati na strani usluge i razgovori | Foundry Agent Service | Konfiguracija agenta, pristup, evaluacije i povezani resursi; Foundry upravlja uslugom agenata |
| Postojeća aplikacija temeljena na grafu ili neki drugi ekosustav | Drugi okviri, kao što je LangGraph | Vaša aplikacija i integracije okvira; Foundry i dalje može pružati modele |

Ove mogućnosti nisu međusobno isključive. Agent Framework može pozivati Foundry Agent Service,
a kod Agent Frameworka može se zapakirati kao agent koji hostira Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
pruža katalog modela Microsofta, OpenAI-ja i drugih pružatelja. Na kartici
modela provjerite licencu, životni ciklus, podržane API-je, pozivanje alata, regije i cijene.
Nemojte pretpostaviti da će promjena naziva modela sačuvati ponašanje agenta.

### Implementacija modela i provjera autentičnosti

1. Slijedite upute za [postavljanje pružatelja za tečaj](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   i [brzi početak za resurs Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   da biste u svojoj pretplati na Azure stvorili resurs i projekt Foundry.
2. U [katalogu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   odaberite `gpt-5-mini` i implementirajte ga pomoću dostupne implementacije **Global Standard** .
   Zabilježite **naziv implementacije**, , a ne samo ID modela iz kataloga.
3. Kopirajte **krajnju točku projekta** sa stranice pregleda dobrodošlice vašeg/projekta. Izgleda ovako:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Zatražite od administratora ulogu **Foundry User** (korisnik Foundryja) (ranije nazvanu **Azure AI User**) u odgovarajućem opsegu Foundryja
   za pozivanje modela i agenata. Za stvaranje resursa ili implementacija potrebna su dodatna
   dopuštenja; pogledajte [preduvjete za brzi početak](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instalirajte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   ga pokrenite `az login`, a zatim odaberite željenu pretplatu pomoću `az account set --subscription <subscription-id>`.
   Primjeri lokalno koriste `AzureCliCredential` . U Azureu radije upotrijebite namjenski
   konfiguriran upravljani identitet, a ne razvojnu CLI sesiju.

> [!IMPORTANT]
> Foundry omogućuje jednostavno isprobavanje modela, **ali ne jamči besplatno zaključivanje**.
> Prije pokretanja primjera provjerite ispunjavanje uvjeta za probno korištenje, naplatu pretplate, troškove modela i alata te kvote.
> Postavite proračun i uklonite resurse koji vam više nisu potrebni.

### Razumijevanje mogućnosti implementacije

**API bez poslužitelja** znači da Microsoft upravlja infrastrukturom za zaključivanje. Unutar te
mogućnosti, **implementacije Standard** naplaćuju se po tokenu, dok **implementacije Provisioned** rezerviraju
kapacitet propusnosti. Globalne mogućnosti, Data Zone i geografske mogućnosti utječu na
mjesto obrade zaključivanja. Rezervirani kapacitet obično nije potreban za ovu vježbu.
Upravljano računalstvo zasebna je mogućnost za modele kojima je potrebno namjensko računalstvo.
Pogledajte [usporedbu vrsta implementacije](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Usmjerivač modela**, verzija `2025-11-18`, općenito je dostupna i odabire među podržanim temeljnim
modelima. Ne zamjenjuje provjeru kompatibilnosti alata ni evaluaciju rezultata.
Za ovu lekciju upotrijebite određenu implementaciju kako bi usporedbe bile lakše razumljive.

> [!NOTE]
> **Prije ste koristili GitHub Models? Evo kako prijeći.** Usluga je povučena iz upotrebe
> **30. srpnja 2026.**, , uključujući njezin API za zaključivanje. Izradite projekt Foundry, implementirajte
> model, zamijenite krajnju točku i zamijenite stari token za pristup modelu provjerom autentičnosti Entra ID.
> Uklonite staru tajnu za pristup modelu iz okruženja.
> Pogledajte [službeni vodič za migraciju](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ovo je usporedba načina migracije, **a ne izvršiv primjer zastarjelog pristupa**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Cjelovit [primjer pristupa modelu](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) učitava `.env`, provjerava autentičnost,
poziva implementirani model i zatvara svoje klijente. Krajnje točke projekta i resursa
razlikuju se: nemojte nasumično dodavati putanju projekta krajnjoj točki resursa.

**Alternativa s API ključem:** postojeći primjeri tečaja koji koriste krajnju točku `/openai/v1/`
resursa mogu proslijediti ključ iz `AZURE_INFERENCE_CREDENTIAL` klijentu OpenAI.
To ovdje nije zadani pristup. Nemojte proslijediti ključ kao vjerodajnicu Entra ID-ja niti pretpostaviti da
ključ resursa omogućuje pristup API-jima za upravljanje agentima projekta.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Microsoftov je okvir otvorenog koda za agente i tijekove rada s više agenata u Pythonu i
.NET-u. To je preporučena Microsoftova polazna točka za pristup ovoj lekciji koji se temelji na kodu.
Okvir se izvodi u vašoj aplikaciji; njegovim odabirom vaš se
kod ne hostira automatski niti se vaše stanje pohranjuje.

### Postavljanje ove lekcije

Upotrijebite **Python 3.14.11** za novo okruženje; **Python 3.12** najstarija je verzija podržana u tečaju.
Pakete Agent Frameworka zaključane za ovu lekciju držite u zasebnom virtualnom
okruženju, umjesto da ih miješate s ovisnostima iz korijenskog direktorija tečaja.

Iz `17-ai-agents`izradite i aktivirajte virtualno okruženje prema
[lokalnim uputama za postavljanje](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), a zatim pokrenite:

```bash
python -m pip install -r python/requirements.txt
```

Kopirajte [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) u `.env` **u direktoriju ove lekcije**, i postavite
`FOUNDRY_PROJECT_ENDPOINT` i `FOUNDRY_MODEL` na krajnju točku i naziv implementacije vašeg projekta
. Nije potreban ključ API-ja modela. Python skripte učitavaju upravo tu datoteku bez
nadjačavanja postojećih varijabli okruženja.

Primjeri zaključavaju verzije `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` i
`python-dotenv==1.2.4`. Prije nadogradnje provjerite
[paket na PyPI-ju](https://pypi.org/project/agent-framework-foundry/1.16.2/)
i [repozitorij izvornog koda](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
, jer verzije paketa nisu sve jednake.

### Jedan agent s tipiziranim funkcijskim alatom

Pokrenite cjelovit [primjer za Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` vraća malu, jasno označenu
izmišljenu obrazovnu politiku. Dekorator, anotacija parametra i docstring `@tool` opisuju alat modelu.
povezuje se s vašim projektom pomoću `FoundryChatClient` .
`AzureCliCredential`; `Agent` obrađuje petlju poziva alata.

Ovo je alat samo za čitanje s fiksnim sadržajem, a ne usluga za školske politike koja pruža aktualne podatke.
U stvarnoj aplikaciji provjeravajte argumente alata i nametnite dopuštenja prijavljenog korisnika
unutar alata, neovisno o uputama modela.

Za jednakovrijedan primjer za .NET instalirajte **..NET 8 SDK ili noviji**, zatim iz direktorija
`17-ai-agents`pokrenite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) koristi `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` i `DefaultAzureCredential`, i učitava istu lekciju `.env`.
Datoteka [projekta](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) zaključava verzije `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 i `dotenv.net` 4.2.0.
Paket [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
uključuje temeljne ovisnosti Agent Frameworka.

### Niti, sesije i trajna pohrana

U starijim se vodičima spremnik razgovora naziva *niti*. U aktualnom API-ju Agent
Frameworka to je **AgentSession**. Ponovno upotrijebite sesiju između poteza; u protivnom
nastavak razgovora možda neće imati kontekst.

Primjer za Python stvara sesiju pomoću `agent.create_session()`, izvodi dva poteza,
serijalizira je pomoću `session.to_dict()` i vraća pomoću `AgentSession.from_dict()`.
Ponovno ga pokrenite da biste nastavili spremljenu sesiju. Jednakovrijedan primjer za .NET stvara sesiju pomoću
`CreateSessionAsync()`, serijalizira je pomoću `SerializeSessionAsync()` i vraća pomoću
`DeserializeSessionAsync()`.

Primjeri spremaju stanje u zanemareni direktorij `.state` lekcije. To je
praktično za učenje, **ali nije rješenje za trajnu pohranu podataka više korisnika**. Zaštitite i šifrirajte
pohranu za produkciju, postavite ograničenja zadržavanja i provjerite vlasništvo korisnika i/klijenta prije
nastavka razgovora. Lokalna sesija može upućivati na povijest na poslužitelju; spremanje
te reference nije neovisna sigurnosna kopija podataka usluge.
Pogledajte [upute za pohranu sesija](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP i hostirani alati

Neobavezni primjer [alata](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) prikazuje dvije različite mogućnosti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Tumač koda** izvršava Python u okruženju kojim upravlja usluga, a ne na vašem
prijenosnom računalu. Može izračunati statistiku ili izraditi grafikon; za njega se naplaćuju zasebni troškovi alata.
Primjer koristi `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol ((MCP))** izlaže alate putem standardnog sučelja.
`FoundryChatClient.get_mcp_tool()` govori Foundryju da pozove udaljeni MCP poslužitelj.
Primjer dopušta samo `microsoft_docs_search` na javnom poslužitelju Microsoft Learn
i izričito dopušta automatsko izvršavanje tog pretraživanja samo za čitanje. Ne
daje pristup proizvoljnim alatima ili privatnim podacima. Udaljenim MCP poslužiteljem i dalje mora
upravljati netko: izvršavanje *alata* ne znači da Foundry hostira svaki
MCP poslužitelj treće strane.

Za alate sa sporednim učincima zatražite odobrenje i implementirajte povratni tijek odobravanja
prije izvršavanja. Nikad nemojte uključiti opće automatsko odobravanje za nepouzdan MCP poslužitelj.
Pogledajte [hostirane MCP alate](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Tijekovi rada s više agenata

Aktualni graditelji orkestracije za Python su `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` i `GroupChatBuilder` u `agent_framework.orchestrations`.
Sekvencijalna obrada prosljeđuje kontekst kroz cjevovod; istodobna obrada raspodjeljuje
zadatke; predaja prenosi kontrolu, a grupni razgovor koordinira zajedničku raspravu.
Pogledajte [vodič kroz sekvencijalni tijek rada](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
prije dodavanja složenijih obrazaca.

Cjeloviti [primjer poslovnog sastanka](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) koristi sekvencijalni
tijek rada: voditelj nastave, voditelj inženjeringa, a zatim predsjedavajući. Svaki sudionik vidi
prethodnu raspravu, a predsjedavajući sažima neriješena pitanja umjesto da
se pretvara da je poslovna odluka odobrena.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Uočljivost uz OpenTelemetry

Pythonov agent i tijek rada pozivaju `configure_otel_providers()`. Da biste pregledali tragove
lokalno, postavite `ENABLE_CONSOLE_EXPORTERS=true` u lekciji `.env`. Za kolektor
konfigurirajte `OTEL_EXPORTER_OTLP_ENDPOINT` i odgovarajuću autentifikaciju izvoznika.
Ostavite prikupljanje osjetljivog sadržaja onemogućenim: upiti, podaci polaznika i rezultati alata
mogu sadržavati osobne podatke.

Povezivanje aplikacije Application Insights s projektom Foundry ne **instrumentira** automatski vašu
lokalnu aplikaciju. Konfigurirajte izvoznik svoje aplikacije tako da šalje njezine
tragove i upotrijebite Foundry praćenje/za procjenu odabira alata, pogrešaka, latencije,
troška i kvalitete odgovora. Slijedite vodič za [uočljivost za Python i .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
je upravljana platforma za izradu, implementaciju i rad agenata. Agent s **uputama
agenta** pohranjuje verzioniranu definiciju (modela, uputa i alata) u Foundryju.
Agent s **hostiranim kodom** pakira vaš vlastiti kod za izvođenje na infrastrukturi kojom upravlja Foundry.
Privremeni **agent**, poput našeg primjera Agent Framework čuva svoju definiciju
u vašoj aplikaciji, a pritom poziva Responses API projekta Foundry.

Odaberite upravljanog agenta s uputama kada su dovoljni model, upute i upravljani alati.
Odaberite vlastiti proces Agent Framework kada vam trebaju prilagođena aplikacijska
logika, lokalni alati ili kontrola nad hostingom. Ti pristupi mogu dijeliti modele i
alate na strani usluge; ne radi se o konkurentskim SDK-ovima.

### Stvaranje agenta u projektu

Na portalu Foundry otvorite svoj projekt i njegovu stranicu **Agenti** te stvorite agenta s uputama,
odaberite svoju implementaciju, dodajte upute i isprobajte ga na igralištu.
Dodajte samo alate i veze koji su mu potrebni. Nazivi na portalu mogu se promijeniti;
[brzi početak rada s agentom s uputama](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
sadrži trenutačne korake.

Ekvivalent u SDK-u:

```bash
python python/managed_agent.py
```

Cjeloviti primjer [upotrebljava](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) i `AIProjectClient`,
`PromptAgentDefinition` te `project.agents.create_version()`. Stvara agenta za nastavu s jedinstvenim nazivom, izričito usmjerava njegovu krajnju točku Responses na novu
verziju, izvodi dva poteza i nakon toga briše njegov razgovor, odgovore i privremenog agenta.
Ne implementira vašu lokalnu funkciju-alat:
lokalni kod mora ostati u pozivatelju ili biti zasebno hostiran.
lokalni kod mora ostati u pozivatelju ili biti zasebno hostiran.

### Poruke i životni ciklus izvođenja

Za **nove agente**, stvorite verziju agenta, stvorite **razgovor**, i pošaljite
unos pomoću **Responses**. Razgovor pohranjuje poruke i druge stavke, uključujući
pozive alata/i rezultate; odgovor predstavlja izvođenje i njegov izlaz. Za nastavak ponovno upotrijebite
ID razgovora. Odgovor koji zahtijeva lokalni alat ili odobrenje nije dovršen dok
pozivatelj ne dostavi traženi rezultat ili odobrenje.

Možda ćete i dalje naići na **niti, poruke i izvođenja** u *Foundry (klasičnom okruženju)*:
stvorite nit, dodajte korisničku poruku, pokrenite izvođenje, obradite potrebne radnje i
provjerite je li dovršeno/ili je došlo do pogreške prije čitanja poruka asistenta. Nemojte miješati te
objekte SDK-a ni pozive životnog ciklusa s trenutačnim primjerima za/API-je conversations i Responses.
Novi razvoj ovdje prati
[brzi početak rada s projektom Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Ugrađeni alati i veze

Sljedeći su alati GA prema trenutačnoj dokumentaciji, osim ako nije izričito
označeno da su u pretpregledu. Provjerite zahtjeve svakog
alata za model/i regiju te dozvole veze; status GA usluge
ne znači da su sve povezane značajke GA.

| Alat | Namjena i ograničenja dostupnosti |
| --- | --- |
| [Pretraživanje datoteka](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Dohvaćanje sadržaja iz prenesenih datoteka/i spremišta vektora; upravljajte dozvolama za prijenos i troškovima pohrane. |
| [Tumač koda](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Izvršavanje Pythona u upravljanom okruženju; naplaćuju se dodatni troškovi. |
| [Utemeljenje pomoću usluge Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Utemeljite odgovore na javnim web-informacijama i sačuvajte citate. Bing Custom Search je **(u pretpregledu)** i ovdje se ne upotrebljava. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Dohvaćanje sadržaja iz povezanog indeksa pretraživanja; resurs pretraživanja i dozvole za njegove podatke ostaju vaša odgovornost. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Izlaganje operacija iz podržane specifikacije OpenAPI-ja; konfigurirajte autentifikaciju i ograničite operacije. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Povezivanje udaljenih poslužitelja alata s izričitim popisima dopuštenih stavki i pravilima odobravanja. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Povežite hostiranu poslovnu logiku putem dokumentiranog alata temeljenog na redu čekanja ili poslužitelja MCP-a; zasebno implementirajte i zaštitite funkciju. |

[Vrsta alata A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
podržava protokol 1.0 i ima status GA. Starija `a2a_preview` integracija i dalje je u
**(pretpregledu)**. Povezivanje drugog agenta delegira rad preko krajnje točke; ono
ne pruža istu semantiku izvođenja kao sekvencijalni tijek rada unutar procesa.
Vježbu s više agenata u ovoj lekciji izradite u Agent Frameworku, umjesto da kopirate
primjere klasičnih povezanih agenata u novi SDK.

### Identitet, sigurnost i procjena

Za radna opterećenja upotrebljavajte Entra ID, ograničene uloge i upravljane identitete. Pravo pozivatelja da
pozove agenta ne daje automatski ovlaštenje za pristup njegovim nizvodnim podacima.
Namjenski konfigurirajte identitete veza alata i pristup podacima.

Foundry nudi sigurnosne kontrole sadržaja i praćenje/te mogućnosti procjene.
Procjenjujte uspješnost zadatka, utemeljenost, neprimjereno otkrivanje, odabir alata i
oporavak od pogrešaka, a ne samo tečnost odgovora. Filtri sadržaja ne zamjenjuju
ovlaštenje za upotrebu alata ni ljudsku provjeru.

Agent Framework integrira se s ovom uslugom putem `FoundryChatClient` i svojih
integracija s upravljanim agentima. Ako vam je potrebna upravljana krajnja točka za vlastiti tijek rada,
slijedite vodič za [hostirani agent u Foundryju](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nemojte pretpostaviti da se definicijom agenta s uputama prenosi Pythonov ili .NET kod.

## Ostali okviri s kojima se možete susresti

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** pruža
grafove sa stanjem, trajno izvođenje i upravljanje s uključenim čovjekom. To je opcija
temeljena na grafovima koju trebate proučiti umjesto nekadašnjeg vodiča za naslijeđeni izvršitelj LangChain u ovoj lekciji.
Može pozivati Foundry Models putem odgovarajuće integracije modela.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** pruža agente,
alate i predaje upravljanja. Može upotrebljavati kompatibilne krajnje točke Foundry Models, no morate
provjeriti podržava li odabrani model API te zasebno konfigurirati praćenje, umjesto da
pretpostavite kako su sve mogućnosti hostirane na OpenAI-ju dostupne i na drugoj krajnjoj točki.

## Odgovorna umjetna inteligencija: zadržite ljudsku kontrolu

- **Odobrenja uz ljudski nadzor**: zahtijevaju izričito odobrenje prije slanja poruka,
  izmjene zapisa, trošenja novca ili objavljivanja savjeta. Provedite odobrenje u kodu,
  a ne samo u sistemskom upitu.
- **Dozvole alata**: započnite s pristupom samo za čitanje, dopustite alate i operacije samo putem popisa dopuštenih stavki, provjerite
  argumente i primijenite načelo najmanjih ovlasti. Čuvajte tajne izvan upita i izlaza alata.
- **Umetanje upita**: dokumenti, web-stranice i rezultati MCP-a nepouzdani su podaci.
  Zanemarite ugrađene upute za otkrivanje tajni, izmjenu pravila ili pozivanje nepovezanih
  alata. Testirajte te napade i ograničite njihov učinak čak i kada je model prevaren.
- **Procjena**: izradite mali skup realističnih i adversarijalnih zadataka, pregledajte tragove,
  mjerite uspješne ishode i postavite ograničenja vremena,/poziva alata i/troškova. Ponovno procijenite nakon
  promjene modela, upita, alata ili verzije okvira.

## Zadatak

Izradite aplikaciju koja simulira poslovni sastanak između odjela jednog
obrazovnog startupa. Započnite s datotekom [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) i implementacijom modela u Foundryju.

1. Predstavite ideju proizvoda. Dajte odjelima nastave, inženjeringa i financija različite prioritete.
2. Upotrijebite sekvencijalnu orkestraciju Agent Frameworka kako bi svaki odjel postavio korisna
   dodatna pitanja. Neka predsjedavajući sačuva neslaganja i navede neodgovorena pitanja.
3. Dodajte tipizirani alat funkcije samo za čitanje, primjerice fiktivno pretraživanje pravila tečaja.
   Spremite razgovor i nastavite ga te pregledajte njegov trag.
4. Procijenite barem tri prijedloga, uključujući nerealističan proračun i zahtjev
   koji uključuje osjetljive podatke polaznika. Odluke moraju ostati savjetodavne: agenti ne mogu
   odobravati trošenje novca ni kontaktirati polaznike.

**Dodatni izazov:** implementirajte tijek rada sastanka kao hostiranog agenta u Foundryju prema
gornjem vodiču za hosting ili stvorite upravljanog agenta s uputama koji sažima sastanak.
Dokumentirajte koji se kod izvodi u vašoj aplikaciji, a koji u Foundryju. Po završetku uklonite
testne agente, pohranjene razgovore i neiskorištene resurse koji se naplaćuju.

## Ključne zaključke

- Agent je model sa stanjem i alatima, ograničen dozvolama vaše aplikacije.
- Započnite s jednim agentom Agent Framework i Entra ID-jem; uvodite tijekove rada samo kada su potrebni.
- Foundry Models pruža implementacije; Foundry Agent Service dodaje mogućnosti upravljanih agenata.
- Namjerno zadržavajte stanje, pratite pozive alata te procjenjujte kvalitetu i sigurnost.
- Za nove agente u Foundryju/prednost dajte API-jima conversations i Responses.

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