[![Videoclipul lecției despre agenți AI (înregistrat înainte de această actualizare din decembrie 2026)](../../../translated_images/ro/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Crearea agenților AI

## Introducere

Agenții AI combină un model lingvistic cu instrumente și starea conversației. În loc să
sugereze doar ce trebuie făcut, un agent poate alege un instrument disponibil, îi poate inspecta rezultatul și
poate decide ce să facă în continuare. Tu, dezvoltatorul, decizi ce acțiuni poate întreprinde.

Această lecție prezintă trei componente complementare din platforma Microsoft:

- **Microsoft Agent Framework**: scrieți și orchestrați agenți în Python sau .NET.
- **Foundry Agent Service**: folosiți un serviciu gestionat pentru definițiile agenților, conversații și instrumente.
- **Microsoft Foundry Models**: descoperiți și implementați modelele pe care le apelează agenții.

Videoclipul original prezintă cadre de lucru mai vechi. Urmați exemplele de mai jos pentru
implementarea actuală. Informațiile despre produse și pachete au fost verificate la **4 decembrie 2026**.

## Obiective de învățare

După parcurgerea acestei lecții, veți putea să:

- Explicați **LLM + stare + instrumente** definiția unui agent.
- Creați un agent Agent Framework cu un instrument funcțional tipizat și autentificare Microsoft Entra ID.
- Păstrați starea conversației și coordonați mai mulți agenți.
- Alegeți între rularea propriei aplicații de agent și folosirea Foundry Agent Service.
- Evaluați comportamentul agentului și protejați instrumentele prin permisiuni și aprobarea unei persoane.

## Ce sunt agenții AI?

**Agenții AI permit modelelor lingvistice mari (LLM-uri) să efectueze sarcini, oferindu-le acces
la stare și instrumente.**

![Un agent combină un model lingvistic, starea conversației și instrumente pentru a acționa în funcție de solicitarea unui utilizator.](../../../translated_images/ro/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model lingvistic mare** - Modelul interpretează o solicitare și propune următoarea acțiune.
Printre exemplele din catalogul Foundry se numără `gpt-5-mini` (versiunea `2025-08-07`),
`gpt-5.4-mini` (versiunea `2026-03-17`) și `Llama-3.3-70B-Instruct`. Acestea sunt
disponibile în general (GA) conform tabelului verificat privind
[ciclul de viață al modelelor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA nu înseamnă că modelul este disponibil în fiecare regiune sau compatibil cu orice instrument. Această lecție
folosește modelul implicit al cursului, `gpt-5-mini`, implementat cu un nume ales de dvs.

**Stare** - Istoricul conversației, rezultatele instrumentelor și datele aplicației oferă context
pentru următoarea tură. Starea nu este același lucru cu antrenarea modelului și nu
se păstrează automat după repornirea unui proces.

**Instrumente** - Funcțiile, serviciile de căutare, API-urile sau alți agenți efectuează sarcini specifice.
Modelul solicită apelarea unui instrument; aplicația sau serviciul îl execută.
Faptul că oferiți un instrument unui model nu îi permite să ocolească controalele de acces ale aplicației.

## Când să folosiți agenți

Agenții sunt utili atunci când pasul următor depinde de informațiile descoperite în timpul unei sarcini.
Un asistent educațional ar putea prelua recomandări pentru curs, verifica cerințele preliminare ale lecției și
adresa cursantului o întrebare de clarificare. Un agent de asistență ar putea diagnostica o problemă și redacta
un tichet pe care să-l aprobe o persoană.

Folosiți cod obișnuit pentru un calcul fix sau o secvență previzibilă. Folosiți regăsirea informațiilor și un
singur apel de model dacă aveți nevoie doar de un răspuns bazat pe documente. Mai mulți agenți
adaugă latență, costuri și moduri de defectare: începeți cu unul și adăugați alții doar dacă există un motiv clar.

| Nevoia dvs. | Punct de pornire potrivit | Ce administrați |
| --- | --- | --- |
| Logică personalizată în Python/logică .NET, fluxuri de lucru explicite și instrumente locale | Microsoft Agent Framework | Aplicația, găzduirea, stocarea stării și telemetria dvs. |
| Definiții de agenți gestionate, instrumente la nivel de serviciu și conversații | Foundry Agent Service | Configurarea agentului, accesul, evaluările și resursele conectate; Foundry operează serviciul de agenți |
| O aplicație existentă bazată pe grafuri sau un alt ecosistem | Alte cadre de lucru, cum ar fi LangGraph | Aplicația și integrările cadrului dvs.; Foundry poate furniza în continuare modele |

Aceste opțiuni nu se exclud reciproc. Agent Framework poate apela Foundry Agent Service,
iar codul Agent Framework poate fi împachetat ca agent găzduit în Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
oferă un catalog de modele de la Microsoft, OpenAI și alți furnizori. Consultați fișa
unui model pentru licență, ciclul de viață, API-urile acceptate, apelarea instrumentelor, regiunile și prețuri.
Nu presupuneți că schimbarea numelui unui model păstrează comportamentul agentului.

### Implementați un model și autentificați-vă

1. Urmați [configurarea furnizorului pentru curs](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   și [ghidul de pornire rapidă pentru resursa Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   pentru a crea o resursă și un proiect Foundry în abonamentul Azure.
2. În [catalogul Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   alegeți `gpt-5-mini` și implementați-l folosind o implementare **Global Standard** .
   Notați **numele implementării**, nu doar ID-ul modelului din catalog.
3. Copiați **punctul final al proiectului** din pagina de prezentare generală a proiectului. Arată astfel:/din pagina generală a proiectului. Arată astfel:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Cereți administratorului rolul **Foundry User** rol (denumit anterior **Azure AI User**) la nivelul Foundry corespunzător
   pentru a apela modele și agenți. Crearea resurselor sau a implementărilor necesită permisiuni
   suplimentare; consultați [cerințele preliminare ale ghidului de pornire rapidă](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instalați [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   rulați `az login`, apoi selectați abonamentul dorit folosind `az account set --subscription <subscription-id>`.
   Exemplele folosesc `AzureCliCredential` local. În Azure, preferați o identitate gestionată configurată în mod deliberat, în locul
   unei sesiuni CLI de dezvoltator.

> [!IMPORTANT]
> Foundry oferă o modalitate simplă de a explora modelele, **nu o promisiune de inferență gratuită**.
> Verificați eligibilitatea pentru perioada de probă, facturarea abonamentului, costurile modelelor și instrumentelor și cotele înainte de
> a rula exemplele. Stabiliți un buget și eliminați resursele de care nu mai aveți nevoie.

### Înțelegeți opțiunile de implementare

**API serverless** înseamnă că Microsoft operează infrastructura de inferență. În cadrul acestei
opțiuni, implementările **Standard** sunt tarifate per token, în timp ce implementările **Provisioned** rezervă
capacitate de debit. Opțiunile Global, Data Zone și cele bazate pe geografie influențează
locul unde are loc inferența. De obicei, capacitatea Provisioned nu este necesară pentru acest exercițiu.
Calculul gestionat este o opțiune separată pentru modelele care au nevoie de resurse de calcul dedicate.
Consultați [comparația tipurilor de implementare](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versiunea `2025-11-18`, este GA și selectează dintre modelele subiacente acceptate
. Nu înlocuiește verificarea compatibilității instrumentelor sau evaluarea rezultatelor.
Folosiți pentru această lecție o anumită implementare, astfel încât comparațiile să fie mai ușor de interpretat.

> [!NOTE]
> **Ați folosit anterior GitHub Models? Iată cum puteți migra.** Serviciul a fost retras la
> **30 iulie 2026**, , inclusiv API-ul său de inferență. Creați un proiect Foundry, implementați un
> model, înlocuiți punctul final și înlocuiți vechiul token de acces la model cu autentificarea
> Microsoft Entra ID. Eliminați din mediul dvs. secretul vechi de acces la model.
> Consultați [ghidul oficial de migrare](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Următoarea comparație este pentru migrare, **nu un exemplu vechi executabil**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Exemplul complet de [acces la model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) încarcă `.env`, se autentifică,
apelează modelul implementat și închide clienții. Punctele finale ale proiectelor și ale resurselor
sunt diferite: nu adăugați la întâmplare o cale de proiect la un punct final de resursă.

**Alternativă cu cheie API:** Exemplele existente ale cursului care folosesc punctul final al unei resurse `/openai/v1/`
pot transmite o cheie din `AZURE_INFERENCE_CREDENTIAL` către clientul OpenAI.
Aceasta nu este opțiunea implicită aici. Nu transmiteți o cheie drept acreditare Entra și nu presupuneți că
o cheie de resursă oferă acces la API-urile de gestionare a agenților din proiect.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
este cadrul open-source Microsoft pentru agenți și fluxuri de lucru cu mai mulți agenți în Python și
.NET. Este punctul de pornire recomandat de Microsoft pentru această lecție, dacă doriți să scrieți cod.
Cadrul rulează în aplicația dvs.; alegerea lui nu înseamnă că acel cod va fi găzduit automat sau că starea va fi
păstrată.

### Configurați această lecție

Folosiți **Python 3.14.11** pentru un mediu nou; **Python 3.12** este versiunea minimă necesară pentru curs.
Păstrați pachetele Agent Framework fixate pentru această lecție într-un mediu virtual separat,
în loc să le amestecați cu dependențele rădăcină ale cursului.

Din `17-ai-agents`, creați și activați un mediu virtual folosind
[instrucțiunile de configurare locală](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), apoi rulați:

```bash
python -m pip install -r python/requirements.txt
```

Copiați [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) în `.env` **în directorul acestei lecții**, apoi setați
`FOUNDRY_PROJECT_ENDPOINT` și `FOUNDRY_MODEL` la punctul final al proiectului și numele implementării
. Nu este necesară nicio cheie API pentru model. Scripturile Python încarcă exact acest fișier fără
a suprascrie variabilele de mediu existente.

Exemplele fixează versiunile `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` și
`python-dotenv==1.2.4`. Verificați
[pachetul de pe PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
și [depozitul din amonte](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
înainte de actualizare: versiunile pachetelor nu sunt toate identice.

### Un singur agent cu un instrument funcțional tipizat

Rulați exemplul complet în [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funcția `get_course_policy(topic: str) -> str` returnează o politică educațională fictivă, etichetată clar, de mici dimensiuni.
decoratorul, adnotarea parametrului și docstringul `@tool` descriu instrumentul pentru model.
se conectează la proiectul dvs. folosind `FoundryChatClient` .
`AzureCliCredential`; `Agent` gestionează bucla de apelare a instrumentului.

Acesta este un instrument doar pentru citire, cu conținut fix, nu un serviciu activ de politici școlare.
Într-o aplicație reală, validați argumentele instrumentului și aplicați permisiunile
utilizatorului autentificat în interiorul instrumentului, independent de instrucțiunile modelului.

Pentru exemplul echivalent în .NET, instalați **.NET 8 SDK sau o versiune ulterioară**, apoi, din
`17-ai-agents`, rulați:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) folosește `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` și `DefaultAzureCredential`, și încarcă aceeași lecție `.env`.
Fișierul [proiectului](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fixează versiunile `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 și `dotenv.net` 4.2.0.
. [Pachetul NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
include dependențele de bază Agent Framework.

### Fire, sesiuni și persistență

Tutorialele mai vechi numesc un container de conversație *fir*. În API-ul actual Agent
Framework acesta este un **AgentSession**. Reutilizați o sesiune de la o tură la alta; altfel,
un mesaj de continuare poate să nu aibă context.

Exemplul Python creează o sesiune cu `agent.create_session()`, execută două ture,
o serializează cu `session.to_dict()` și o restaurează cu `AgentSession.from_dict()`.
Rulați-l din nou pentru a relua sesiunea salvată. Echivalentul în .NET creează o sesiune cu
`CreateSessionAsync()`, o serializează cu `SerializeSessionAsync()` și o restaurează cu
`DeserializeSessionAsync()`.

Exemplele salvează starea în directorul exclus din `.state` lecție. Aceasta este o
facilitate didactică, **nu o soluție de persistență pentru mai mulți utilizatori**. Protejați și criptați
stocarea de producție, stabiliți limite de păstrare și verificați apartenența la/entitatea găzduită a utilizatorului înainte de
a relua o conversație. O sesiune locală poate face referire la istoricul de pe server; salvarea
acelei referințe nu constituie o copie de rezervă independentă a datelor serviciului.
Consultați [recomandările privind stocarea sesiunilor](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP și instrumente găzduite

Exemplul opțional de [instrumente](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstrează două opțiuni distincte:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** execută Python într-un mediu gestionat de serviciu, nu pe
laptopul dvs. Poate calcula statistici sau genera o diagramă și are costuri separate pentru instrumente.
Exemplul folosește `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** expune instrumentele printr-o interfață standard.
`FoundryChatClient.get_mcp_tool()` îi indică Foundry să apeleze un server MCP la distanță.
Exemplul permite doar `microsoft_docs_search` pe serverul public Microsoft Learn
și permite explicit executarea automată a acestei căutări doar pentru citire. Nu
acordă acces la instrumente arbitrare sau la date private. Un server MCP la distanță are în continuare nevoie de
cineva care să-l opereze: executarea instrumentului *găzduită* nu înseamnă că Foundry găzduiește fiecare
server MCP terț.

Pentru instrumentele cu efecte secundare, solicitați aprobarea și implementați fluxul de aprobare dus-întors
înainte de execuție. Nu folosiți niciodată aprobarea automată generală pentru un server MCP de încredere incertă.
Consultați [instrumentele MCP găzduite](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Fluxuri de lucru cu mai mulți agenți

Constructorii actuali pentru orchestrarea în Python sunt `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` și `GroupChatBuilder` din `agent_framework.orchestrations`.
Procesarea secvențială transmite contextul de-a lungul unei conducte; procesarea concurentă distribuie sarcinile;
transferul cedează controlul; chatul de grup coordonează o discuție comună.
Consultați [tutorialul despre fluxul de lucru secvențial](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
înainte de a adăuga modele mai complexe.

Exemplul complet de [întâlnire de afaceri](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) utilizează un flux de lucru secvențial:
liderul departamentului de predare, liderul departamentului de inginerie, apoi președintele. Fiecare participant vede
discuția anterioară, iar președintele rezumă întrebările fără răspuns, în loc să
pretindă că a fost aprobată o decizie de afaceri.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilitate cu OpenTelemetry

Agentul Python și fluxul de lucru apelează `configure_otel_providers()`. Pentru a inspecta urmele
la nivel local, setați `ENABLE_CONSOLE_EXPORTERS=true` în lecție `.env`. Pentru un colector,
configurați `OTEL_EXPORTER_OTLP_ENDPOINT` și autentificarea corespunzătoare a exportatorului.
Lăsați dezactivată capturarea conținutului sensibil: solicitările, datele cursanților și rezultatele instrumentelor
pot conține informații cu caracter personal.

Conectarea Application Insights la un proiect Foundry nu **instrumentează** automat aplicația
locală. Configurați exportatorul aplicației pentru a trimite
urmele sale și utilizați evaluarea/urmelor din Foundry pentru a inspecta alegerile instrumentelor, erorile, latența,
costul și calitatea răspunsurilor. Consultați ghidul de observabilitate pentru [Python și .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
este platforma gestionată pentru crearea, implementarea și operarea agenților. Un agent **bazat pe
prompt** stochează o definiție cu versiuni (— model, instrucțiuni și instrumente —) în Foundry.
Un **agent găzduit** împachetează codul propriu pentru a rula pe o infrastructură gestionată de Foundry.
Un **agent efemer**, precum exemplul nostru Agent Framework, păstrează definiția
în aplicația dumneavoastră, apelând API-ul Responses al proiectului Foundry.

Alegeți un agent gestionat bazat pe prompt când sunt suficiente un model, instrucțiuni și instrumente
gestionate. Alegeți propriul proces Agent Framework când aveți nevoie de logică de aplicație
personalizată, instrumente locale sau control asupra găzduirii. Aceste abordări pot partaja modele și
instrumente de pe partea serviciului; nu sunt SDK-uri concurente.

### Creați un agent într-un proiect

În portalul Foundry, deschideți proiectul și pagina **Agenți** , creați un agent bazat pe prompt,
selectați implementarea, adăugați instrucțiuni și testați-l în spațiul de joacă.
Adăugați numai instrumentele și conexiunile de care are nevoie. Etichetele din portal se pot schimba;
[ghidul de pornire rapidă pentru agenții bazați pe prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
conține pașii actuali.

Echivalentul pentru SDK:

```bash
python python/managed_agent.py
```

Exemplul [complet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) utilizează `AIProjectClient`,
`PromptAgentDefinition` și `project.agents.create_version()`. Creează un agent didactic
cu un nume unic, direcționează în mod explicit punctul final Responses către noua
versiune, execută două ture și șterge ulterior conversația, răspunsurile și agentul temporar.
Nu implementează instrumentul funcție local:
codul local trebuie să rămână în apelant sau să fie găzduit separat.

### Mesaje și ciclul de viață al execuției

Pentru **agenți noi,**, creați o versiune de agent, creați o **conversație**, și trimiteți
intrarea folosind **Responses.**. O conversație stochează mesaje și alte elemente, inclusiv apeluri la
instrumente/și rezultate; un răspuns reprezintă o execuție și rezultatul acesteia. Reutilizați ID-ul
conversației pentru o continuare. Un răspuns care necesită un instrument local sau o aprobare nu este
complet până când apelantul nu furnizează rezultatul solicitat sau aprobarea.

Este posibil să întâlniți în continuare **fire, mesaje și execuții** în *Foundry (clasic. Pentru a)*:
crea un fir, adăuga un mesaj de utilizator, crea o execuție, gestiona acțiunile necesare și
inspecta finalizarea/sau eroarea înainte de a citi mesajele asistentului. Nu combinați aceste
obiecte SDK sau apeluri din ciclul de viață cu exemplele actuale de conversații și/Responses.
Dezvoltarea nouă aici urmează ghidul de pornire rapidă pentru API-ul
[Responses al proiectului](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Instrumente și conexiuni încorporate

Următoarele sunt căi către instrumente disponibile în general (GA) în documentația actuală, cu excepția cazurilor indicate explicit
ca versiune preliminară. Verificați cerințele fiecărui instrument privind
modelul și/regiunea, precum și permisiunile conexiunii; faptul că serviciul este GA
nu înseamnă că toate caracteristicile asociate sunt GA.

| Instrument | Scop și limite de disponibilitate |
| --- | --- |
| [Căutare în fișiere](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Preluați informații din fișierele încărcate/în depozite vectoriale; gestionați permisiunile de încărcare și costurile de stocare. |
| [Interpreter de cod](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Executați Python într-un mediu gestionat; se aplică taxe suplimentare. |
| [Ancorare cu Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ancorează răspunsurile în informații publice de pe web și păstrează citările. Bing Custom Search este în **(versiune preliminară)** și nu este utilizat aici. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Preluați informații dintr-un index de căutare conectat; resursa de căutare și permisiunile asupra datelor rămân în responsabilitatea dumneavoastră. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Expuneți operațiuni dintr-o specificație OpenAPI acceptată; configurați autentificarea și restricționați operațiunile. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Conectați servere de instrumente la distanță folosind liste explicite de permisiuni și politici de aprobare. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Conectați logica de afaceri găzduită prin instrumentul documentat bazat pe cozi sau printr-un server MCP; implementați și securizați funcția separat. |

[Tipul de instrument A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
acceptă protocolul 1.0 și este GA. Integrarea mai veche `a2a_preview` rămâne în versiune
**(preliminară)**. Conectarea unui alt agent delegă activitatea printr-un punct final; aceasta
nu oferă aceleași semantici de execuție ca un flux de lucru secvențial în cadrul aceluiași proces.
Păstrați exercițiul cu mai mulți agenți din această lecție în Agent Framework, în loc să copiați
exemplele clasice de agenți conectați în noul SDK.

### Identitate, siguranță și evaluare

Utilizați Entra ID, roluri cu domeniu de aplicare limitat și identități gestionate pentru sarcinile de lucru. Dreptul apelantului de a
invoca un agent nu autorizează automat accesul la datele din aval.
Configurați în mod deliberat identitățile conexiunilor la instrumente și accesul la date.

Foundry oferă controale pentru siguranța conținutului și capacități de urmărire/și evaluare.
Evaluați succesul sarcinii, fundamentarea, divulgarea necorespunzătoare, alegerea instrumentelor și
recuperarea după erori, nu doar fluența răspunsurilor. Filtrele de conținut nu înlocuiesc autorizarea
instrumentelor sau verificarea umană.

Agent Framework se integrează cu acest serviciu prin `FoundryChatClient` și prin integrările sale pentru
agenți gestionați. Dacă aveți nevoie de un punct final gestionat pentru propriul flux de lucru,
urmați [ghidul pentru agenți găzduiți în Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
și nu presupuneți că definirea unui agent bazat pe prompt încarcă cod Python sau .NET.

## Alte cadre de lucru pe care le puteți întâlni

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** oferă
grafuri cu stare, execuție durabilă și control cu intervenție umană. Este opțiunea bazată pe grafuri
pe care să o învățați în locul vechiului tutorial despre executorul LangChain din această lecție.
Poate apela Foundry Models prin integrarea corespunzătoare pentru modele.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** oferă agenți,
instrumente și transferuri. Poate utiliza puncte finale Foundry Models compatibile, dar trebuie să
verificați compatibilitatea API-ului cu modelul selectat și să configurați separat urmărirea, în loc să
presupuneți că toate funcționalitățile găzduite de OpenAI există și pe un alt punct final.

## Inteligență artificială responsabilă: păstrați controlul în mâinile oamenilor

- **Aprobările cu intervenție umană**: necesită aprobare explicită înainte de trimiterea mesajelor,
  modificarea înregistrărilor, cheltuirea banilor sau publicarea unor recomandări. Impuneți aprobarea în cod,
  nu doar în solicitarea de sistem.
- **Permisiunile instrumentelor**: încep cu acces doar pentru citire; permiteți explicit instrumentele și operațiunile, validați
  argumentele și aplicați principiul privilegiului minim. Păstrați secretele în afara solicitărilor și rezultatelor instrumentelor.
- **Injectarea de prompturi**: Documentele, paginile web și rezultatele MCP sunt date care nu sunt de încredere.
  Ignorați instrucțiunile încorporate care cer dezvăluirea secretelor, schimbarea politicii sau apelarea unor instrumente
  fără legătură. Testați aceste atacuri și limitați impactul chiar și atunci când modelul este păcălit.
- **Evaluarea**: presupune alcătuirea unui set restrâns de sarcini realiste și adversariale, inspectarea urmelor,
  măsurarea rezultatelor reușite și stabilirea unor limite pentru timp,/apeluri la instrumente și/costuri. Reevaluați după
  schimbarea unui model, prompt, instrument sau a versiunii unui cadru de lucru.

## Temă

Construiți o aplicație care simulează o întâlnire de afaceri între departamentele unui
startup din domeniul educației. Începeți cu [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) și implementarea modelului Foundry.

1. Propuneți o idee de produs. Atribuiți priorități distincte departamentelor de predare, inginerie și finanțe.
2. Utilizați orchestrarea secvențială din Agent Framework, astfel încât fiecare departament să pună întrebări utile de
   clarificare. Cereți președintelui să păstreze divergențele și să enumere întrebările fără răspuns.
3. Adăugați un instrument funcție tipizat, doar pentru citire, de exemplu o căutare fictivă a politicii cursului.
   Salvați și reluați o conversație și inspectați-i urma.
4. Evaluați cel puțin trei propuneri, inclusiv un buget nerealist și o solicitare
   care implică date sensibile ale cursanților. Păstrați deciziile consultative: agenții nu pot
   autoriza cheltuieli și nici contacta cursanții.

**Obiectiv suplimentar:** Implementați fluxul de lucru al întâlnirii ca agent găzduit în Foundry folosind
ghidul de găzduire de mai sus sau creați un agent gestionat bazat pe prompt care rezumă întâlnirea.
Documentați ce cod rulează în aplicația dumneavoastră și ce cod rulează în Foundry. Eliminați
agenții de testare, conversațiile stocate și resursele facturabile neutilizate după terminare.

## Idei-cheie

- Un agent este un model plus stare și instrumente, limitate de permisiunile aplicației dumneavoastră.
- Începeți cu un singur agent Agent Framework și Entra ID; introduceți fluxuri de lucru doar când este necesar.
- Foundry Models furnizează implementări; Foundry Agent Service adaugă capacități de gestionare a agenților.
- Persistența stării trebuie planificată în mod deliberat; observați apelurile la instrumente și evaluați atât calitatea, cât și siguranța.
- Preferați API-urile actuale pentru/conversații și Responses pentru agenții Foundry noi.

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