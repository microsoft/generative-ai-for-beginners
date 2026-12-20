[![Videoclipul lecției despre agenții AI (înregistrat înainte de această actualizare din decembrie 2026)](../../../translated_images/ro/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Crearea agenților AI

## Introducere

Agenții AI combină un model lingvistic cu instrumente și starea conversației. În loc să
sugereze doar ce trebuie făcut, un agent poate alege un instrument disponibil, îi poate examina rezultatul și
poate decide ce să facă în continuare. Tu, dezvoltatorul, decizi ce acțiuni poate întreprinde.

Această lecție prezintă trei componente complementare de pe platforma Microsoft:

- **Microsoft Agent Framework**: pentru a scrie și orchestra agenți în Python sau .NET.
- **Foundry Agent Service**: folosește un serviciu gestionat pentru definițiile agenților, conversații și instrumente.
- **Microsoft Foundry Models**: pentru a descoperi și implementa modelele apelate de agenții tăi.

Videoclipul original prezintă frameworkuri anterioare. Urmează exemplele de mai jos pentru
implementarea actuală. Informațiile despre produse și pachete au fost verificate la **4 decembrie 2026**.

## Obiective de învățare

După parcurgerea acestei lecții, vei putea:

- Explica **LLM + stare + instrumente** ca definiție a unui agent.
- Creează un agent Agent Framework cu un instrument funcțional tipizat și autentificare Microsoft Entra ID.
- Păstrează starea conversației și coordonează mai mulți agenți.
- Alege între rularea propriei aplicații de agent și utilizarea Foundry Agent Service.
- Evaluează comportamentul agentului și protejează instrumentele cu permisiuni și aprobare umană.

## Ce sunt agenții AI?

**Agenții AI permit modelelor lingvistice mari (LLM-uri) să efectueze sarcini oferindu-le acces
la stare și instrumente.**

![Un agent combină un model lingvistic, starea conversației și instrumente pentru a acționa la cererea unui utilizator.](../../../translated_images/ro/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model lingvistic mare** - Modelul interpretează o solicitare și propune următoarea acțiune.
Versiunea implicită din materialul cursului este `gpt-6-luna` (versiune Azure `2026-09-22`), implementată sub
un nume ales de tine. Retragerea sa anunțată este programată pentru **11 martie 2028**. O etichetă GA nu
confirmă disponibilitatea în fiecare regiune, compatibilitatea cu instrumentele sau o garanție de șase luni.
Urmează [analiza ciclului de viață al furnizorului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
apoi validează instrumentele agentului și starea conversației din această lecție în implementarea ta.
Folosește Responses pentru raționament cu instrumente; apelurile de funcții din Chat Completions necesită
`reasoning_effort="none"` pentru acest model.

**Stare** - Istoricul conversației, rezultatele instrumentelor și datele aplicației oferă context
pentru următoarea tură. Starea nu este același lucru cu antrenarea modelului și nu
se păstrează automat după repornirea unui proces.

**Instrumente** - Funcțiile, serviciile de căutare, API-urile sau alți agenți efectuează sarcini specifice.
Modelul solicită apelarea unui instrument; aplicația sau serviciul tău îl execută.
Oferirea unui instrument unui model nu îi dă permisiunea de a ocoli controalele de acces ale aplicației tale.

## Când să folosești agenți

Agenții sunt utili atunci când următorul pas depinde de informațiile descoperite pe parcursul unei sarcini.
Un asistent educațional ar putea prelua îndrumări despre curs, verifica cerințele preliminare ale lecției și
adresa cursantului o întrebare de clarificare. Un agent de asistență ar putea diagnostica o problemă și redacta
un tichet pe care o persoană să îl aprobe.

Folosește cod obișnuit pentru un calcul fix sau o secvență previzibilă. Folosește regăsirea informațiilor și un
singur apel către model când ai nevoie doar de un răspuns bazat pe documente. Mai mulți agenți
adaugă latență, costuri și moduri de eșec: începe cu unul singur și adaugă alții doar dacă există un motiv clar.

| Nevoia ta | Punct de pornire potrivit | Ce administrezi |
| --- | --- | --- |
| Logică personalizată în Python//.NET, fluxuri de lucru explicite și instrumente locale | Microsoft Agent Framework | Aplicația, găzduirea, stocarea stării și telemetria ta |
| Definiții de agenți gestionate, instrumente la nivel de serviciu și conversații | Foundry Agent Service | Configurarea agentului, accesul, evaluările și resursele conectate; Foundry operează serviciul de agenți |
| O aplicație existentă bazată pe grafuri sau un alt ecosistem | Alte frameworkuri, precum LangGraph | Aplicația și integrările frameworkului tău; Foundry poate furniza în continuare modele |

Aceste opțiuni nu se exclud reciproc. Agent Framework poate apela Foundry Agent Service,
iar codul Agent Framework poate fi împachetat ca agent găzduit în Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
oferă un catalog de modele de la Microsoft, OpenAI și alți furnizori. Consultă fișa unui
model pentru licență, ciclu de viață, API-uri acceptate, apelarea instrumentelor, regiuni și prețuri.
Nu presupune că schimbarea numelui unui model păstrează comportamentul agentului.

### Implementează un model și autentifică-te

1. Urmează [configurarea furnizorului din curs](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   și [ghidul de pornire rapidă pentru resursa Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   pentru a crea o resursă și un proiect Foundry în abonamentul tău Azure.
2. În [catalogul Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   alege `gpt-6-luna` versiunea `2026-09-22` și implementeaz-o folosind o implementare **Global Standard** disponibilă.
   Notează **numele implementării**, nu doar ID-ul modelului din catalog.
3. Copiază **punctul final al proiectului** din pagina de prezentare generală/a proiectului tău. Arată astfel:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Cere-i administratorului rolul **Foundry User** rol (denumit anterior **Azure AI User**) la domeniul Foundry corespunzător
   pentru a apela modele și agenți. Crearea resurselor sau a implementărilor necesită permisiuni suplimentare; consultă
   cerințele preliminare din ghidul de pornire rapidă [cerințele preliminare din ghidul de pornire rapidă](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instalează [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   rulează `az login`, apoi selectează abonamentul dorit folosind `az account set --subscription <subscription-id>`.
   Exemplele folosesc `AzureCliCredential` la nivel local. În Azure, preferă o identitate gestionată configurată intenționat,
   în locul unei sesiuni CLI de dezvoltator.

> [!IMPORTANT]
> Foundry este o modalitate simplă de a explora modele, **nu o promisiune de inferență gratuită**.
> Verifică eligibilitatea pentru versiunea de încercare, facturarea abonamentului, tarifele modelelor și instrumentelor, precum și cotele înainte de
> a rula exemplele. Stabilește un buget și șterge resursele de care nu mai ai nevoie.

### Înțelege opțiunile de implementare

**API fără server** înseamnă că Microsoft operează infrastructura de inferență. În cadrul acestei
opțiuni, implementările **Standard** sunt tarifate per token, în timp ce implementările **Provisioned** rezervă
capacitatea de debit. Opțiunile Global, Data Zone și cele bazate pe geografie influențează
locul în care este procesată inferența. Capacitatea Provisioned nu este de obicei necesară pentru acest exercițiu.
Calculul gestionat este o opțiune distinctă pentru modelele care necesită resurse de calcul dedicate.
Consultă [comparația tipurilor de implementare](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Versiunea**, a model routerului `2025-11-18`este GA și selectează dintre modelele de bază acceptate.
Nu înlocuiește verificarea compatibilității instrumentelor sau evaluarea rezultatelor.
Folosește o implementare specifică pentru această lecție, astfel încât comparațiile să fie mai ușor de interpretat.

> [!NOTE]
> **Ai folosit anterior GitHub Models? Iată cum poți migra.** Serviciul a fost retras la
> **30 iulie 2026**, inclusiv API-ul său de inferență. Creează un proiect Foundry, implementează un
> model, înlocuiește punctul final și tokenul vechi de acces la model cu autentificarea Entra ID.
> Elimină secretul vechi de acces la model din mediul tău.
> Consultă [ghidul oficial de migrare](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Următoarea comparație este despre migrare, **nu este un exemplu vechi executabil**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Exemplul complet de [acces la model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) încarcă `.env`, se autentifică,
apelează modelul implementat și închide clienții. Punctele finale ale proiectului și ale resursei
sunt diferite: nu adăuga un traseu de proiect la un punct final de resursă prin presupuneri.

**Alternativa cheii API:** eșantioanele existente din curs care folosesc punctul final al unei resurse `/openai/v1/`
pot transmite o cheie din `AZURE_INFERENCE_CREDENTIAL` către clientul OpenAI.
Aceasta nu este opțiunea implicită aici. Nu transmite o cheie drept acreditare Entra și nu presupune că o
cheie de resursă oferă acces la API-urile de gestionare a agenților proiectului.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
este frameworkul open-source Microsoft pentru agenți și fluxuri de lucru cu mai mulți agenți în Python și
.NET. Este punctul de pornire recomandat de Microsoft, bazat pe cod, pentru această lecție.
Frameworkul rulează în aplicația ta; alegerea lui nu găzduiește automat
codul și nici nu persistă starea.

### Configurează această lecție

Folosește **Python 3.14.11** pentru un mediu nou; **Python 3.12** este versiunea minimă necesară pentru curs.
Păstrează pachetele Agent Framework fixate pentru această lecție într-un mediu virtual separat,
în loc să le amesteci cu dependențele cursului din directorul rădăcină.

Din `17-ai-agents`, creează și activează un mediu virtual folosind
[instrucțiunile de configurare locală](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), apoi rulează:

```bash
python -m pip install -r python/requirements.txt
```

Copiază [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) în `.env` **directorul acestei lecții**, apoi setează
`FOUNDRY_PROJECT_ENDPOINT` și `FOUNDRY_MODEL` la punctul final al proiectului și numele implementării
. Nu este necesară o cheie API pentru model. Scripturile Python încarcă exact acest fișier fără
să suprascrie variabilele de mediu existente.

Exemplele fixează versiunile `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` și
`python-dotenv==1.2.4`. Verifică
[pachetul PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
și [depozitul din amonte](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
înainte de actualizare: versiunile pachetelor nu sunt toate identice.

### Un singur agent cu un instrument funcțional tipizat

Rulează exemplul complet în [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funcția `get_course_policy(topic: str) -> str` returnează o politică educațională fictivă, etichetată clar și de dimensiuni reduse.
Decoratorul `@tool` , adnotarea parametrului și șirul docstring
descriu instrumentul pentru model. `FoundryChatClient` se conectează la proiectul tău folosind
`AzureCliCredential`; `Agent` gestionează bucla apelului instrumentului.

Acesta este un instrument doar pentru citire, cu un conținut fix, nu un serviciu funcțional de politici școlare.
Într-o aplicație reală, validează argumentele instrumentului și aplică permisiunile
utilizatorului autentificat în interiorul instrumentului, independent de instrucțiunile modelului.

Pentru exemplul echivalent în .NET, instalează **.SDK-ul .NET 8 sau o versiune ulterioară**, apoi, din
`17-ai-agents`, rulează:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) folosește `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` și `DefaultAzureCredential`, și încarcă aceeași lecție `.env`.
Fișierul [de proiect](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fixează versiunile `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 și `dotenv.net` 4.2.0.
Pachetul [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
include dependențele de bază ale Agent Framework.

### Fire de execuție, sesiuni și persistență

Tutorialele mai vechi numesc un container de conversație *un fir de execuție*. În API-ul actual al Agent
Framework, acesta este un **AgentSession**. Reutilizează o sesiune între ture; altfel,
o întrebare ulterioară poate să nu aibă context.

Exemplul Python creează o sesiune cu `agent.create_session()`, execută două ture,
o serializează cu `session.to_dict()` și o restaurează cu `AgentSession.from_dict()`.
Rulează din nou pentru a relua sesiunea salvată. Echivalentul .NET creează o sesiune cu
`CreateSessionAsync()`, o serializează cu `SerializeSessionAsync()` și o restaurează cu
`DeserializeSessionAsync()`.

Exemplele salvează starea în directorul exclus din controlul versiunilor al lecției `.state` . Aceasta este o
comoditate didactică, **nu un sistem de persistență pentru mai mulți utilizatori**. Protejează și criptează
stocarea pentru producție, stabilește limite de păstrare și verifică apartenența utilizatorului la/entitate înainte de
a relua o conversație. O sesiune locală poate face referire la istoricul de pe server; salvarea
acelei referințe nu reprezintă o copie de rezervă independentă a datelor serviciului.
Consultă [îndrumările despre stocarea sesiunilor](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP și instrumente găzduite

Exemplul opțional cu [instrumente](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstrează două opțiuni distincte:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** execută Python într-un mediu gestionat de serviciu, nu pe
laptopul tău. Poate calcula statistici sau produce un grafic și implică tarife separate pentru instrumente.
Exemplul folosește `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** expune instrumente printr-o interfață standard.
`FoundryChatClient.get_mcp_tool()` îi indică lui Foundry să apeleze un server MCP la distanță.
Exemplul permite doar `microsoft_docs_search` pe serverul public Microsoft Learn
și permite explicit executarea automată a acestei căutări doar pentru citire. Nu
acordă acces la instrumente arbitrare sau la date private. Un server MCP la distanță are totuși nevoie de
cineva care să îl opereze: executarea instrumentului *găzduit* nu înseamnă că Foundry găzduiește fiecare server MCP
terț.

Pentru instrumentele cu efecte secundare, solicită aprobare și implementează fluxul de aprobare cu confirmare
înainte de execuție. Nu folosi niciodată aprobarea automată generală pentru un server MCP nefiabil.
Consultă [instrumentele MCP găzduite](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxuri de lucru cu mai mulți agenți

Constructorii actuali de orchestrare în Python sunt `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` și `GroupChatBuilder` în `agent_framework.orchestrations`.
Procesarea secvențială transmite contextul de-a lungul unei conducte; procesarea concurentă distribuie
distribuie lucrul; predarea transferă controlul; chatul de grup coordonează o discuție comună.
Consultați [tutorialul despre fluxurile de lucru secvențiale](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
înainte de a adăuga modele mai complexe.

Exemplul complet de [întâlnire de afaceri](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) folosește un flux de lucru
secvențial: responsabilul de predare, responsabilul de inginerie, apoi președintele. Fiecare participant vede
discuția anterioară, iar președintele rezumă întrebările nerezolvate în loc să
pretindă că a fost aprobată o decizie de afaceri.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilitate cu OpenTelemetry

Agentul Python și fluxul de lucru apelează `configure_otel_providers()`. Pentru a inspecta urmele
local, setați `ENABLE_CONSOLE_EXPORTERS=true` în lecție `.env`. Pentru un colector,
configurați `OTEL_EXPORTER_OTLP_ENDPOINT` și autentificarea corespunzătoare a exportatorului.
Lăsați dezactivată capturarea conținutului sensibil: solicitările, datele cursanților și rezultatele instrumentelor
pot conține informații cu caracter personal.

Conectarea Application Insights la un proiect Foundry **nu** instrumentează automat aplicația
locală. Configurați exportatorul aplicației pentru a-i trimite
urmele și folosiți evaluarea/urmăririi din Foundry pentru a inspecta alegerile instrumentelor, erorile, latența,
costul și calitatea răspunsurilor. Consultați ghidul de observabilitate [pentru Python și .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
este platforma gestionată pentru construirea, implementarea și operarea agenților. Un agent bazat pe **prompt
stochează o definiție cu versiuni** a agentului, care include modelul, instrucțiunile și instrumentele (în Foundry.) Un
agent găzduit **împachetează propriul cod pentru a rula pe infrastructura gestionată de Foundry.** Un
agent efemer **precum exemplul nostru Agent Framework, își păstrează definiția**, în aplicația dumneavoastră, apelând în același timp API-ul Responses al proiectului Foundry.
Alegeți un agent gestionat bazat pe prompt când sunt suficiente un model, instrucțiunile și instrumentele gestionate. Alegeți propriul proces Agent Framework când aveți nevoie de logică personalizată a aplicației, instrumente locale sau control asupra găzduirii. Aceste abordări pot folosi în comun modele și instrumente de pe server; nu sunt SDK-uri concurente.

Alegeți un agent gestionat bazat pe prompt când sunt suficiente un model, instrucțiunile și instrumentele gestionate.
Alegeți propriul proces Agent Framework când aveți nevoie de logică personalizată a aplicației, instrumente locale sau control asupra găzduirii.
Aceste abordări pot folosi în comun modele și instrumente de pe server;
nu sunt SDK-uri concurente.

### Creați un agent într-un proiect

În portalul Foundry, deschideți proiectul și pagina **Agenți** , creați un agent bazat pe prompt
și selectați implementarea, adăugați instrucțiuni și testați-l în locul de joacă.
Adăugați numai instrumentele și conexiunile de care are nevoie. Etichetele din portal se pot schimba;
[ghidul de pornire rapidă pentru agenți bazați pe prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
conține pașii actuali.

Echivalentul pentru SDK:

```bash
python python/managed_agent.py
```

Exemplul [complet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) folosește `AIProjectClient`,
`PromptAgentDefinition` și `project.agents.create_version()`. Creează un
agent de predare cu un nume unic, direcționează explicit punctul său final Responses către noua
versiune, execută două runde și șterge ulterior conversația, răspunsurile și agentul temporar.
Nu implementează instrumentul funcție local:
codul local trebuie să rămână în apelant sau să fie găzduit separat.

### Mesaje și ciclul de viață al execuției

Pentru **agenții noi,**, creați o versiune de agent, creați o **conversație**, și trimiteți
intrarea folosind **Responses**. . O conversație stochează mesaje și alte elemente, inclusiv
apeluri de instrumente/și rezultate; un răspuns reprezintă o execuție și rezultatul acesteia. Reutilizați
ID-ul conversației pentru o continuare. Un răspuns care necesită un instrument local sau o aprobare nu este
complet până când apelantul nu furnizează rezultatul sau aprobarea solicitată.

Este posibil să întâlniți în continuare **fire de conversație, mesaje și execuții** în *Foundry (classic)*:
. Creați un fir de conversație, adăugați un mesaj de utilizator, creați o execuție, gestionați acțiunile necesare și
inspectați finalizarea/sau eșecul înainte de a citi mesajele asistentului. Nu combinați aceste
obiecte SDK sau apeluri ale ciclului de viață cu exemplele curente de/conversații și Responses.
Dezvoltarea nouă urmează aici
[ghidul de pornire rapidă pentru API-ul Responses al proiectului](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Instrumente și conexiuni încorporate

Următoarele sunt căi pentru instrumente disponibile în general (GA) în documentația actuală, cu excepția cazurilor marcate explicit ca
previzualizare. Verificați cerințele fiecărui
instrument privind modelul,/regiunea și permisiunile conexiunii; faptul că serviciul este disponibil în general (GA)
nu înseamnă că toate caracteristicile asociate sunt disponibile în general (GA).

| Instrument | Scop și limite privind disponibilitatea |
| --- | --- |
| [Căutare în fișiere](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Regăsiți informații din fișierele încărcate și din/magazinele vectoriale; gestionați permisiunile de încărcare și costurile de stocare. |
| [Interpreter de cod](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Executați Python într-un mediu gestionat; se aplică taxe suplimentare. |
| [Grounding cu Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Bazați răspunsurile pe informații de pe webul public și păstrați citările. Bing Custom Search este în **(previzualizare)** și nu este folosit aici. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Regăsiți informații dintr-un index de căutare conectat; resursa de căutare și permisiunile asupra datelor sale rămân responsabilitatea dumneavoastră. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expuneți operațiuni dintr-o specificație OpenAPI acceptată; configurați autentificarea și restricționați operațiunile. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Conectați servere de instrumente la distanță folosind liste de permisiuni explicite și politici de aprobare. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Conectați logica de afaceri găzduită prin instrumentul documentat bazat pe cozi sau printr-un server MCP; implementați și securizați separat funcția. |

[Tipul de instrument A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
acceptă protocolul 1.0 și este disponibil în general (GA). Integrarea mai veche `a2a_preview` rămâne în
**(previzualizare)**. . Conectarea unui alt agent deleagă activitatea printr-un punct final; nu
oferă aceeași semantică de execuție ca un flux de lucru secvențial în același proces.
Păstrați exercițiul cu mai mulți agenți din această lecție în Agent Framework, în loc să copiați
exemple clasice cu agenți conectați în noul SDK.

### Identitate, siguranță și evaluare

Folosiți Entra ID, roluri cu domeniu de aplicare limitat și identități gestionate pentru sarcinile de lucru. Dreptul unui apelant de a
invoca un agent nu autorizează automat accesul la datele din aval.
Configurați cu atenție identitățile conexiunilor instrumentelor și accesul la date.

Foundry oferă controale de siguranță a conținutului și funcționalități de urmărire și/evaluare.
Evaluați succesul sarcinii, fundamentarea, divulgarea necorespunzătoare, alegerea instrumentelor și
recuperarea după erori, nu doar fluența răspunsurilor. Filtrele de conținut nu înlocuiesc autorizarea
instrumentelor sau revizuirea umană.

Agent Framework se integrează cu acest serviciu prin `FoundryChatClient` și prin integrările sale pentru
agenți gestionați. Dacă aveți nevoie de un punct final gestionat pentru propriul flux de lucru,
urmați [ghidul pentru agenți găzduiți din Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
; nu presupuneți că crearea unei definiții de agent bazat pe prompt încarcă cod Python sau .NET.

## Alte cadre pe care le-ați putea întâlni

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** oferă
grafuri cu stare, execuție durabilă și control cu intervenție umană. Este opțiunea bazată pe grafuri
pe care o puteți învăța în locul fostului tutorial din această lecție despre executorul LangChain vechi.
Poate apela Foundry Models prin integrarea corespunzătoare pentru modele.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** oferă agenți,
instrumente și transferuri. Poate folosi puncte finale compatibile Foundry Models, dar trebuie să
verificați suportul API al modelului selectat și să configurați separat urmărirea, în loc să
presupuneți că toate capacitățile găzduite de OpenAI există și pe un alt punct final.

## IA responsabilă: păstrați controlul în mâinile oamenilor

- **Aprobările cu intervenție umană**: necesită aprobare explicită înainte de a trimite mesaje,
  de a modifica înregistrări, de a cheltui bani sau de a publica recomandări. Impuneți aprobarea în cod,
  nu doar în solicitarea de sistem.
- **Permisiunile instrumentelor**: începeți cu acces doar pentru citire, permiteți explicit instrumentele și operațiunile, validați
  argumentele și aplicați principiul privilegiului minim. Păstrați secretele în afara solicitărilor și a rezultatelor instrumentelor.
- **Injectarea de prompturi**: documentele, paginile web și rezultatele MCP sunt date de neîncredere.
  Ignorați instrucțiunile încorporate care cer dezvăluirea secretelor, schimbarea politicii sau apelarea unor
  instrumente fără legătură. Testați aceste atacuri și limitați impactul chiar și atunci când modelul este păcălit.
- **Evaluarea**: creați un set restrâns de sarcini realiste și adversariale, inspectați urmele,
  măsurați rezultatele reușite și stabiliți limite pentru timp,/apeluri de instrumente și/cost. Reevaluați după
  schimbarea unui model, a unui prompt, a unui instrument sau a versiunii cadrului.

## Temă

Construiți o aplicație care simulează o întâlnire de afaceri între departamentele unui
startup din domeniul educației. Începeți cu [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) și implementarea modelului Foundry.

1. Propuneți o idee de produs. Atribuiți priorități distincte departamentelor de predare, inginerie și finanțe.
2. Folosiți orchestrarea secvențială din Agent Framework, astfel încât fiecare departament să adreseze întrebări utile de
   clarificare. Cereți-i președintelui să păstreze dezacordurile și să enumere întrebările fără răspuns.
3. Adăugați un instrument funcțional tipizat, doar pentru citire, cum ar fi o căutare fictivă în politicile cursului.
   Salvați și reluați o conversație și inspectați-i urma.
4. Evaluați cel puțin trei propuneri, inclusiv un buget nerealist și o solicitare
   care implică date sensibile despre cursanți. Păstrați caracterul consultativ al deciziilor: agenții nu pot
   autoriza cheltuieli și nu pot contacta cursanții.

**Obiectiv suplimentar:** implementați fluxul de lucru al întâlnirii ca agent găzduit în Foundry, folosind
ghidul de găzduire de mai sus, sau creați un agent gestionat bazat pe prompt care să rezume întâlnirea.
Documentați ce cod rulează în aplicația dumneavoastră și ce cod rulează în Foundry. Eliminați
agenții de testare, conversațiile stocate și resursele facturabile nefolosite când terminați.

## Idei principale

- Un agent este un model plus stare și instrumente, limitate de permisiunile aplicației dumneavoastră.
- Începeți cu un singur agent Agent Framework și Entra ID; introduceți fluxuri de lucru doar când este necesar.
- Foundry Models furnizează implementări; Foundry Agent Service adaugă capabilități gestionate pentru agenți.
- Persistă starea în mod deliberat, observă apelurile instrumentelor și evaluează atât calitatea, cât și siguranța.
- Pentru agenții Foundry noi, preferați API-urile curente/Conversations și Responses.

## Continuați să învățați

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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