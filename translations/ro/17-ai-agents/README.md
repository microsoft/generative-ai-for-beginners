[![Video lecție agenți AI (înregistrat înainte de această actualizare din decembrie 2026)](../../../translated_images/ro/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Construirea agenților AI

## Introducere

Agenții AI combină un model de limbaj cu instrumente și starea conversației. În loc să doar
sugereze ce să facă, un agent poate alege un instrument disponibil, să-i inspecteze rezultatul și
să decidă ce să facă în continuare. Tu, ca dezvoltator, decizi ce acțiuni poate efectua.

Această lecție acoperă trei blocuri complementare pe platforma Microsoft:

- **Microsoft Agent Framework**: scrie și orchestrează agenți în Python sau .NET.
- **Foundry Agent Service**: folosește un serviciu gestionat pentru definiții de agenți, conversații și instrumente.
- **Microsoft Foundry Models**: descoperă și implementează modelele pe care agenții tăi le apelează.

Videoclipul original prezintă cadre mai vechi. Urmează exemplele de mai jos pentru
implementarea curentă. Informațiile despre produs și pachet au fost verificate pe **4 decembrie 2026**.

## Obiective de învățare

După parcurgerea acestei lecții, vei fi capabil să:

- Explici definiția unui agent ca **LLM + stare + instrumente**.
- Construiești un agent Agent Framework cu un instrument funcție tipizat și autentificare Microsoft Entra ID.
- Păstrezi starea conversației și coordonezi mai mulți agenți.
- Alegi între rularea propriei aplicații agent și utilizarea Foundry Agent Service.
- Evaluezi comportamentul agentului și protejezi instrumentele cu permisiuni și aprobare umană.

## Ce sunt agenții AI?

**Agenții AI permit modelelor mari de limbaj (LLM) să execute sarcini oferindu-le acces
la stare și instrumente.**

![Un agent combină un model de limbaj, starea conversației și instrumente pentru a acționa la cererea utilizatorului.](../../../translated_images/ro/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model mare de limbaj** - Modelul interpretează o cerere și propune următoarea acțiune.
Exemple din catalogul Foundry includ `gpt-5-mini` (versiunea `2025-08-07`),
`gpt-5.4-mini` (versiunea `2026-03-17`) și `Llama-3.3-70B-Instruct`. Acestea sunt
disponibile în general (GA) în
[tabelul ciclului de viață al modelului](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA nu înseamnă disponibil în fiecare regiune sau compatibil cu fiecare instrument. Această lecție
folosește setarea implicită a cursului, `gpt-5-mini`, implementată sub un nume pe care îl alegi.

**Stare** - Istoricul conversației, rezultatele instrumentelor și datele aplicației oferă context
pentru următorul pas. Starea nu este aceeași cu antrenamentul modelului și nu
supraviețuiește automat unei reporniri a procesului.

**Instrumente** - Funcții, servicii de căutare, API-uri sau alți agenți execută sarcini specifice.
Modelul solicită un apel la un instrument; aplicația ta sau serviciul îl execută.
Oferind unui model un instrument, nu îi dai permisiunea de a ocoli controalele de acces ale aplicației tale.

## Când să folosești agenți

Agenții sunt utili când pasul următor depinde de informații descoperite în timpul unei sarcini.
Un asistent educațional ar putea prelua ghiduri de curs, verifica prerechizitele lecției și
adresa o întrebare pentru clarificare unui cursant. Un agent de suport ar putea diagnostica o problemă și redacta
un tichet pentru aprobare umană.

Folosește cod obișnuit pentru un calcul fix sau o secvență predictibilă. Folosește interogare și un
singur apel model atunci când ai nevoie doar de un răspuns fundamentat pe documente. Mai mulți agenți
adaugă latență, cost și surse de eșec: începe cu unul și adaugă alții doar pentru un motiv clar.

| Nevoia ta | Un punct de pornire potrivit | Ce operezi |
| --- | --- | --- |
| Logică personalizată Python/.NET, fluxuri de lucru explicite și instrumente locale | Microsoft Agent Framework | Aplicația ta, găzduirea, stocarea stării și telemetria |
| Definiții gestionate de agenți, instrumente și conversații gestionate de serviciu | Foundry Agent Service | Configurarea agentului, acces, evaluări și resurse conectate; Foundry operează serviciul agentului |
| O aplicație bazată pe graf existentă sau alt ecosistem | Alte cadre, cum ar fi LangGraph | Aplicația ta și integrările cadrului; Foundry poate furniza în continuare modele |

Acestea nu sunt mutual exclusive. Agent Framework poate apela Foundry Agent Service,
iar codul Agent Framework poate fi împachetat ca un agent găzduit de Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
oferă un catalog de modele de la Microsoft, OpenAI și alți furnizori. Inspectează
fișa modelului pentru licența, ciclul de viață, API-urile suportate, apelurile către instrumente, regiunile și prețurile sale.
Nu presupune că schimbarea numelui unui model păstrează comportamentul agentului.

### Implementează un model și autentifică-te

1. Urmează [configurarea furnizorului cursului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   și [pornirea rapidă a resurselor Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   pentru a crea o resursă Foundry și un proiect în abonamentul tău Azure.
2. În [catalogul Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   alege `gpt-5-mini` și implementează-l folosind o implementare **Global Standard** disponibilă.
   Notează **numele implementării**, nu doar ID-ul modelului din catalog.
3. Copiază **punctul final al proiectului** de pe pagina de întâmpinare/prezentare generală a proiectului. Arată ca
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Cere administratorului tău rolul **Foundry User** (anterior **Azure AI User**) la domeniul Foundry corespunzător
   pentru a invoca modelele și agenții. Crearea resurselor sau implementărilor necesită permisiuni suplimentare;
   vezi [cerințele prealabile pentru pornire rapidă](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instalează [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   rulează `az login`, și selectează abonamentul dorit cu `az account set --subscription <subscription-id>`.
   Exemplele folosesc `AzureCliCredential` local. În Azure, preferă o identitate gestionată configurată deliberat,
   în locul unei sesiuni CLI a dezvoltatorului.

> [!IMPORTANT]
> Foundry este o modalitate cu fricțiune redusă de a explora modelele, **nu o promisiune de inferență gratuită**.
> Verifică eligibilitatea testului, facturarea abonamentului, taxele modelelor și instrumentelor și cotele înainte de
> a rula exemplele. Setează un buget și elimină resursele de care nu mai ai nevoie.

### Înțelege opțiunile de implementare

**API fără server (serverless API)** înseamnă că Microsoft operează infrastructura de inferență. În această
opțiune, implementările **Standard** taxează per token, în timp ce implementările **Provisioned**
rezervă capacitate de throughput. Alegerea Globală, pe Zonă de Date și bazată pe geografie afectează
locația procesării inferenței. Capacitatea provisionată este de obicei inutilă pentru acest exercițiu.
Calculul gestionat este o opțiune separată pentru modelele care au nevoie de calcul dedicat.
Vezi [compararea tipurilor de implementare](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Routerul modelului**, versiunea `2025-11-18`, este GA și selectează dintre modelele suportate existente.
Nu este un înlocuitor pentru verificarea compatibilității uneltelor sau evaluarea rezultatelor.
Folosește o implementare specifică pentru această lecție pentru ca comparațiile să fie mai ușor de interpretat.

> [!NOTE]
> **Ai folosit anterior Modelele GitHub? Iată cum să treci la noul sistem.** Serviciul s-a retras pe
> **30 iulie 2026**, inclusiv API-ul său de inferență. Creează un proiect Foundry, implementează un
> model, înlocuiește endpoint-ul și înlocuiește token-ul vechi de acces la model cu autentificarea Entra ID.
> Elimină secretul vechi de acces la model din mediul tău.
> Vezi [ghidul oficial de migrare](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Următorul este o comparație de migrare, **nu un exemplu executabil din sistemul vechi**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Exemplarul complet de [acces la model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) încarcă `.env`, se autentifică,
apelează modelul implementat și închide clienții. Endpoint-urile proiectului și
cele ale resurselor sunt diferite: nu adăuga un path de proiect la un endpoint de resurse după presupuneri.

**Alternativă cheie API:** mostrele existente din curs care folosesc un endpoint `/openai/v1/` al unei resurse
pot transmite o cheie de la `AZURE_INFERENCE_CREDENTIAL` către clientul OpenAI.
Aceasta nu este configurarea implicită aici. Nu transmite o cheie ca și credential Entra și nu presupune că o
cheie de resurse conferă acces la API-urile de administrare a agenților din proiect.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
este cadrul open-source Microsoft pentru agenți și fluxuri de lucru multi-agent în Python și
.NET. Este punctul de start recomandat de Microsoft bazat pe cod pentru această lecție.
Cadrul rulează în aplicația ta; alegerea lui nu găzduiește automat codul
tău sau nu păstrează starea ta.

### Configurează această lecție

Folosește **Python 3.11+**. Deși unele SDK-uri Foundry suportă Python 3.10, pachetele curente
Agent Framework necesită 3.11 sau o versiune ulterioară. Aceste dependențe locale ale lecției nu
schimbă cerințele pentru Python în restul cursului.

Din `17-ai-agents`, creează și activează un mediu virtual folosind
[instrucțiunile locale de configurare](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), apoi rulează:

```bash
python -m pip install -r python/requirements.txt
```

Copiază [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) în `.env` **în acest director al lecției**, apoi setează
`FOUNDRY_PROJECT_ENDPOINT` și `FOUNDRY_MODEL` la endpoint-ul proiectului și numele implementării.
Nu este nevoie de nicio cheie API pentru model. Scripturile Python încarcă acest fișier exact fără să
suprascrie variabilele existente de mediu.

Exemplele fixează versiunile `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` și
`python-dotenv==1.2.4`. Verifică
[pachetul PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
și [depozitul sursă](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
înainte de a face upgrade: versiunile pachetelor nu sunt toate identice.

### Un singur agent cu o unealtă de funcție tipizată

Rulează exemplul complet [în Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funcția `get_course_policy(topic: str) -> str` returnează o politică educațională fictivă mică, clar etichetată.
Decoratorul `@tool`, anotarea parametrilor și docstring-ul
descriu unealta pentru model. `FoundryChatClient` se conectează la proiectul tău folosind
`AzureCliCredential`; `Agent` gestionează bucla apelurilor uneltei.

Aceasta este o unealtă doar pentru citire, cu conținut fix, nu un serviciu live de politici școlare.
Într-o aplicație reală, validează argumentele uneltei și impune permisiunile utilizatorului conectat
în interiorul uneltei, independent de instrucțiunile modelului.

Pentru exemplul echivalent în .NET, instalează SDK-ul **.NET 8 sau mai recent**, apoi, din
`17-ai-agents`, rulează:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) folosește `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` și `DefaultAzureCredential` și încarcă același fișier `.env` al lecției.
Fișierul [proiectului](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) blochează `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 și `dotenv.net` 4.2.0.
Pachetul [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
aduce dependențele de bază ale Agent Framework.

### Firuri, sesiuni și persistență

Tutorialele mai vechi numesc un container de conversație un *fir (thread)*. În API-ul curent al
Agent Framework este o **AgentSession**. Reutilizați o sesiune pe parcursul rundelor; altfel o
continuare poate să nu aibă context.

Exemplul Python creează o sesiune cu `agent.create_session()`, rulează două runde,
o serializă cu `session.to_dict()` și o restaurează cu `AgentSession.from_dict()`.
Rulați din nou pentru a relua sesiunea salvată. Echivalentul .NET creează o sesiune cu
`CreateSessionAsync()`, o serializă cu `SerializeSessionAsync()` și o restaurează cu
`DeserializeSessionAsync()`.

Exemplele salvează starea în directorul ignorat `.state` al lecției. Aceasta este o
comoditate didactică, **nu un design de persistență multi-utilizator**. Protejați și criptați
stocarea de producție, setați limite de retenție și verificați proprietatea utilizator/tenant înainte de
a relua o conversație. O sesiune locală poate face referire la istoricul de pe server; salvarea
acelei referințe nu este o copie de siguranță independentă a datelor serviciului.
Consultați [ghidul de stocare a sesiunii](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP și instrumente găzduite

Exemplul [instrumentelor opționale](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstrează două alegeri distincte:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpreterul de cod** execută Python într-un mediu gestionat de serviciu, nu pe
laptopul dumneavoastră. Poate calcula statistici sau produce un grafic și are costuri separate pentru instrumente.
Exemplul folosește `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** expune instrumentele printr-o interfață standard.
`FoundryChatClient.get_mcp_tool()` indică Foundry să apeleze un server MCP de la distanță.
Exemplul permite doar `microsoft_docs_search` pe serverul public Microsoft Learn
și permite explicit executarea automată a acelei căutări doar în citire. Nu
acordă acces la instrumente arbitrare sau date private. Un server MCP la distanță încă are nevoie
de cineva care să-l opereze: *executarea* instrumentelor găzduite nu înseamnă că Foundry găzduiește fiecare
server MCP terț.

Pentru instrumente cu efecte secundare, cereți aprobarea și implementați ciclul de aprobare
înainte de execuție. Nu folosiți niciodată aprobare automată generală pentru un server MCP neîncredere.
Consultați [instrumentele MCP găzduite](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxuri de lucru multi-agent

Constructorii actuali de orchestrare Python sunt `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` și `GroupChatBuilder` în `agent_framework.orchestrations`.
Procesarea secvențială transmite contextul de-a lungul unei conducte; procesarea concurentă multiplica
munca; transferul de control realizează predarea; chat-ul de grup coordonează o discuție comună.
Vezi [tutorialul fluxului de lucru secvențial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
înainte de a adăuga modele mai complexe.

Exemplul complet [întâlnirii de afaceri](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) utilizează un flux de lucru secvențial:
lead de predare, lead de inginerie, apoi președintele. Fiecare participant vede
discuția anterioară, iar președintele rezumă întrebările nerezolvate în loc să
pretindă că o decizie de afaceri a fost aprobată.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilitate OpenTelemetry

Agentul Python și fluxul de lucru apelează `configure_otel_providers()`. Pentru a inspecta trasările
local, setează `ENABLE_CONSOLE_EXPORTERS=true` în lecția `.env`. Pentru un colector,
configurează `OTEL_EXPORTER_OTLP_ENDPOINT` și autentificarea corespunzătoare pentru exportator.
Lasă captarea conținutului sensibil dezactivată: prompturile, datele cursantului și rezultatele uneltelor
pot conține informații personale.

Conectarea Application Insights la un proiect Foundry **nu** instrumentează aplicația ta
locală automat. Configurează exportatorul aplicației tale să trimită
trasările și folosește trasarea/evaluarea Foundry pentru a inspecta alegerile uneltelor,
eșecurile, latența, costul și calitatea răspunsurilor. Urmează [ghidul de observabilitate Python și .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Serviciul Agent Foundry

[Serviciul Agent Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
este platforma gestionată pentru construirea, implementarea și operarea agenților. Un **agent prompt**
stochează o definiție versiune (model, instrucțiuni și unelte) în Foundry.
Un **agent găzduit** include codul tău pentru a rula pe infrastructura gestionată de Foundry.
Un **agent efemer**, cum este exemplul nostru Agent Framework, păstrează definiția
în aplicația ta în timp ce apelează API-ul Responses al proiectului Foundry.

Alege un agent prompt gestionat când un model, instrucțiuni și unelte gestionate sunt
suficiente. Alege propriul proces Agent Framework când ai nevoie de logică aplicațională personalizată,
unelte locale sau control asupra găzduirii. Aceste căi pot împărți modele și
unelte pe partea de serviciu; nu sunt SDK-uri rivale.

### Creează un agent într-un proiect

În portalul Foundry, deschide proiectul tău și pagina sa **Agents**, creează un agent prompt,
selectează implementarea, adaugă instrucțiuni și încearcă-l în zona de test.
Adaugă doar uneltele și conexiunile de care are nevoie. Etichetele din portal se pot schimba; 
[pornire rapidă agent prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
conține pașii curenți.

Pentru echivalentul din SDK:

```bash
python python/managed_agent.py
```

Exemplul [complet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) folosește `AIProjectClient`,
`PromptAgentDefinition` și `project.agents.create_version()`. Creează un
agent didactic cu nume unic, direcționează explicit endpoint-ul său de Răspunsuri către noua
versiune, execută două runde și apoi șterge conversația, răspunsurile și agentul temporar.
Nu face deploy instrumentului de funcție local:
codul local trebuie să rămână într-un apelant sau să fie găzduit separat.

### Mesaje și ciclul de viață al execuției

Pentru **agenți noi**, creează o versiune de agent, creează o **conversație** și trimite
input folosind **Răspunsuri**. O conversație stochează mesaje și alte elemente, inclusiv
apeluri/rezultate de instrumente; un răspuns reprezintă o execuție și output-ul său. Refolosește
ID-ul conversației pentru o continuare. Un răspuns care necesită un instrument local sau aprobare nu este
complet până când apelantul nu furnizează rezultatul cerut sau aprobarea.

Poți întâlni în continuare **fire, mesaje și rulări** în *Foundry (clasic)*:
creează un fir, adaugă un mesaj de utilizator, creează o rulare, gestionează acțiunile necesare și
inspectează finalizarea/eșecul înainte de a citi mesajele asistentului. Nu amesteca aceste
obiecte SDK sau apeluri de cicluri de viață cu exemplele curente de conversații/Răspunsuri.
Dezvoltarea nouă aici urmează
[pornire rapidă API Răspunsuri proiect](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Unelte și conexiuni integrate

Următoarele sunt căi ale uneltelor GA în documentația curentă, cu excepția
cazului în care sunt marcate explicit ca previzualizare. Verificați fiecare
cerință de model/regiune și permisiunile de conexiune ale uneletei; faptul că serviciul este GA
nu face ca fiecare funcționalitate asociată să fie GA.

| Unealtă | Scop și limită de disponibilitate |
| --- | --- |
| [Căutare în fișiere](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Recuperați din fișiere încărcate/magazine vectoriale; gestionați permisiunile de încărcare și costurile de stocare. |
| [Interpret de cod](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Executați Python într-un mediu gestionat; se aplică taxe suplimentare. |
| [Ancorare cu Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ancorează răspunsurile în informații publice web și păstrează citările. Bing Custom Search este **(previzualizare)** și nu este utilizat aici. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Recuperați dintr-un index de căutare conectat; resursa de căutare și permisiunile de date rămân responsabilitatea dvs. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expune operațiuni dintr-o specificație OpenAPI suportată; configurați autentificarea și restricționați operațiunile. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Conectați servere de unelte la distanță cu liste explicite permise și politici de aprobare. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Conectați logica afacerii găzduită prin unealta bazată pe cozi documentată sau un server MCP; implementați și asigurați funcția separat. |

[Tip unealtă A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
suportă protocolul 1.0 și este GA. Integrarea mai veche `a2a_preview` rămâne
**(previzualizare)**. Conectarea unui alt agent delegă munca printr-un endpoint; nu oferă
aceleași semantici de execuție ca un flux de lucru secvențial în proces.
Păstrați exercițiul multi-agent din această lecție în Agent Framework mai degrabă decât să copiați
exemplele clasice de agenți conectați în noul SDK.

### Identitate, siguranță și evaluare

Folosiți Entra ID, roluri cu domeniu delimitat și identități gestionate pentru sarcini. Dreptul unui apelant
de a invoca un agent nu autoriză automat accesul la datele acestuia din aval.
Configurați identitățile de conectare ale uneltelor și accesul la date deliberat.

Foundry oferă controale de siguranță a conținutului și capacități de urmărire/evaluare.
Evaluați succesul sarcinii, ancorarea, divulgarea inadecvată, alegerea uneltei și
recuperarea eșecului, nu doar răspunsurile fluente. Filtrele de conținut nu înlocuiesc
autorizarea uneltelor sau revizuirea umană.

Agent Framework se integrează cu acest serviciu prin `FoundryChatClient` și
integrările sale cu agenți gestionați. Dacă aveți nevoie de un endpoint gestionat pentru propriul flux de lucru,
urmați ghidul [agentului găzduit Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nu presupuneți că definirea unui agent prompt încarcă cod Python sau .NET.

## Alte framework-uri pe care le puteți întâlni

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** oferă
grafuri stateful, execuție durabilă și control cu implicare umană. Este opțiunea bazată pe graf
pentru a învăța în locul fostului tutorial executor LangChain din această lecție.
Poate apela modelele Foundry prin integrarea modelului corespunzătoare.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** oferă agenți,
unelte și transferuri. Poate utiliza endpointuri compatibile Foundry Models, dar trebuie
să verificați suportul API al modelului selectat și să configurați urmărirea separat, în loc să presupuneți
că fiecare capacitate găzduită de OpenAI există pe un alt endpoint.

## Inteligență artificială responsabilă: păstrează oamenii în control

- **Aprobări cu implicare umană**: solicitați aprobare explicită înainte de a trimite mesaje,
  modifica înregistrări, cheltui bani sau publica sfaturi. Impuneți aprobarea în cod,
  nu doar în promptul sistemului.
- **Permisiuni pentru unelte**: începeți cu acces doar în citire, listați uneltele și operațiile permise, validați
  argumentele și aplicați principiul privilegiului minim. Păstrați secretele în afara prompturilor și rezultatelor uneltelor.
- **Injectarea în prompt**: documentele, paginile web și rezultatele MCP sunt date neîncrezătoare.
  Ignorați instrucțiunile încorporate pentru a dezvălui secrete, schimba politica sau apela unelte nelegate.
  Testați aceste atacuri și limitați impactul chiar și când modelul este păcălit.
- **Evaluare**: construiți un set mic de sarcini realiste și adversariale, inspectați urmele,
  măsurați rezultatele de succes și setați limite de timp/apeluri unelte/costuri. Reevaluează după
  schimbarea unui model, prompt, unealtă sau versiune de framework.

## Temă

Construiți o aplicație care simulează o întâlnire de afaceri între departamentele unei
startup educaționale. Începeți cu [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) și implementarea modelului Foundry.

1. Propuneți o idee de produs. Atribuiți priorități distincte pentru predare, inginerie și finanțe.
2. Folosiți orchestrarea secvențială Agent Framework astfel încât fiecare departament să pună întrebări suplimentare utile.
   Președintele întâlnirii păstrează dezacordurile și listează întrebările fără răspuns.
3. Adăugați o unealtă funcțională tipizată doar în citire, cum ar fi o verificare fictivă a politicii unui curs.
   Salvați și reluați conversația, și inspectați urma acesteia.
4. Evaluați cel puțin trei propuneri, inclusiv un buget nerealist și o solicitare
   care implică date sensibile despre cursanți. Păstrați deciziile cu rol consultativ: agenții nu pot
   autoriza cheltuieli sau contacta cursanții.

**Obiectiv avansat:** implementați fluxul de lucru al întâlnirii ca agent găzduit Foundry folosind
ghidul de găzduire de mai sus, sau creați un agent prompt gestionat care să rezume întâlnirea.
Documentați care cod rulează în aplicația dvs. și care în Foundry. Eliminați
agenții de test, conversațiile stocate și resursele facturabile neutilizate când ați terminat.

## Concluzii cheie

- Un agent este un model plus stare și unelte, limitat de permisiunile aplicației dvs.
- Începeți cu un agent Agent Framework și Entra ID; introduceți fluxuri de lucru doar când este necesar.
- Foundry Models furnizează implementări; Foundry Agent Service adaugă capabilități de agenți gestionați.
- Păstrați starea deliberat, observați apelurile uneltelor și evaluați atât calitatea, cât și siguranța.
- Preferabil folosiți conversațiile/API-urile Responses curente pentru agenții noi Foundry.

## Continuați să învățați

- [Agenți AI pentru începători](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Documentația Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Documentația Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Documentația Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->