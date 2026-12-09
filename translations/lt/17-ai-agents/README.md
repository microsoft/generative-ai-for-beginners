[![DI agentų pamokos vaizdo įrašas (įrašytas prieš šį 2026 m. gruodžio atnaujinimą)](../../../translated_images/lt/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# DI agentų kūrimas

## Įvadas

DI agentai sujungia kalbos modelį su įrankiais ir pokalbio būsena. Užuot tik
siūlęs, ką daryti, agentas gali pasirinkti prieinamą įrankį, patikrinti jo rezultatą ir
nuspręsti, ką daryti toliau. Jūs, kūrėjas, nusprendžiate, kokius veiksmus jis gali atlikti.

Šioje pamokoje aptariami trys vienas kitą papildantys „Microsoft“ platformos komponentai:

- **Microsoft Agent Framework**: kurkite ir orkestruokite agentus naudodami Python arba .NET.
- **Foundry Agent Service**: naudokite valdomąją paslaugą agentų apibrėžtims, pokalbiams ir įrankiams.
- **Microsoft Foundry Models**: atraskite ir įdiekite modelius, kuriuos naudoja jūsų agentai.

Pradiniame vaizdo įraše pristatomos ankstesnės platformos. Toliau pateikti pavyzdžiai rodo
dabartinį įgyvendinimą. Informacija apie produktus ir paketus patikrinta **2026 m. gruodžio 4 d.**.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti agento apibrėžtį **LLM + būsena + įrankiai** ir jos reikšmę.
- Sukurti Agent Framework agentą su tipizuotu funkcijos įrankiu ir Microsoft Entra ID tapatybės nustatymu.
- Išsaugoti pokalbio būseną ir koordinuoti kelis agentus.
- Pasirinkti, ar vykdyti savo agento programą, ar naudoti Foundry Agent Service.
- Įvertinti agentų elgseną ir apsaugoti įrankius leidimais bei žmogaus patvirtinimu.

## Kas yra DI agentai?

**DI agentai leidžia didiesiems kalbos modeliams (LLM) atlikti užduotis suteikdami jiems prieigą
prie būsenos ir įrankių.**

![Agentas sujungia kalbos modelį, pokalbio būseną ir įrankius, kad įvykdytų naudotojo užklausą.](../../../translated_images/lt/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Didysis kalbos modelis** – modelis interpretuoja užklausą ir pasiūlo kitą veiksmą.
Foundry kataloge pateikiami pavyzdžiai: `gpt-5-mini` (versija `2025-08-07`),
`gpt-5.4-mini` (versija `2026-03-17`) ir `Llama-3.3-70B-Instruct`. Patikrintoje
modelių gyvavimo ciklo lentelėje jie nurodyti kaip visuotinai prieinami (GA) žr.
[modelių gyvavimo ciklo lentelę](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA nereiškia, kad modelis prieinamas kiekviename regione ar suderinamas su kiekvienu įrankiu. Šioje pamokoje
naudojamas kurso numatytasis modelis `gpt-5-mini`, įdiegtas jūsų pasirinktu pavadinimu.

**Būsena** – pokalbio istorija, įrankių rezultatai ir programos duomenys suteikia kontekstą
kitam pokalbio žingsniui. Būsena nėra tas pats, kas modelio mokymas, ir ji
automatiškai neišlieka iš naujo paleidus procesą.

**Įrankiai** – funkcijos, paieškos paslaugos, API ar kiti agentai atlieka konkrečias užduotis.
Modelis paprašo iškviesti įrankį, o jūsų programa arba paslauga jį vykdo.
Suteikus modeliui įrankį, jam nesuteikiamas leidimas apeiti jūsų programos prieigos kontrolę.

## Kada naudoti agentus

Agentai naudingi, kai kitas žingsnis priklauso nuo atliekant užduotį sužinotos informacijos.
Mokymo asistentas galėtų gauti kurso gaires, patikrinti pamokos prielaidas ir
užduoti besimokančiajam tikslinamąjį klausimą. Pagalbos agentas galėtų diagnozuoti problemą ir parengti
užklausą, kurią patvirtintų žmogus.

Fiksuotam skaičiavimui ar nuspėjamai sekai naudokite įprastą kodą. Naudokite informacijos paiešką ir
vieną modelio iškvietimą, kai reikia tik dokumentais pagrįsto atsakymo. Keli agentai
didina delsą, išlaidas ir galimų gedimų skaičių: pradėkite nuo vieno, o daugiau pridėkite tik turėdami aiškią priežastį.

| Jūsų poreikis | Tinkama pradžia | Ką valdote jūs |
| --- | --- | --- |
| Pasirinktinė Python/.NET logika, aiškiai apibrėžtos darbo eigos ir vietiniai įrankiai | Microsoft Agent Framework | Jūsų programa, jos talpinimas, būsenos saugykla ir telemetrija |
| Valdomosios agentų apibrėžtys, paslaugos pusės įrankiai ir pokalbiai | Foundry Agent Service | Agentų konfigūracija, prieiga, vertinimai ir prijungti ištekliai; Foundry valdo agentų paslaugą |
| Esama grafais pagrįsta programa arba kita ekosistema | Kitos platformos, pavyzdžiui, LangGraph | Jūsų programa ir platformų integracijos; Foundry vis tiek gali teikti modelius |

Šios galimybės viena kitos neatmeta. Agent Framework gali iškviesti Foundry Agent Service,
o Agent Framework kodą galima supakuoti kaip Foundry talpinamą agentą.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
teikia „Microsoft“, „OpenAI“ ir kitų tiekėjų modelių katalogą. Modelio kortelėje patikrinkite
jo licenciją, gyvavimo ciklą, palaikomas API, įrankių iškvietimą, regionus ir kainodarą.
Nemanykite, kad pakeitus modelio pavadinimą agento elgsena išliks tokia pati.

### Įdiekite modelį ir nustatykite tapatybę

1. Vadovaukitės [kurso paslaugų teikėjo sąrankos instrukcijomis](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ir [Foundry ištekliaus trumpuoju vadovu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   , kad savo Azure prenumeratoje sukurtumėte Foundry išteklių ir projektą.
2. Atverkite [Foundry katalogą](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   ir pasirinkite `gpt-5-mini` bei įdiekite jį naudodami prieinamą **Global Standard** diegimo tipą.
   Užsirašykite **diegimo pavadinimą**, o ne tik katalogo modelio ID.
3. Nukopijuokite **projekto galinį tašką** iš projekto pasveikinimo/apžvalgos puslapio. Jis atrodo taip:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Paprašykite administratoriaus suteikti **Foundry User** vaidmenį (anksčiau vadintą **Azure AI User**) atitinkamoje Foundry aprėptyje,
   kad galėtumėte iškviesti modelius ir agentus. Ištekliams ar diegimams kurti reikia papildomų
   leidimų; žr. [trumpojo vadovo būtinas sąlygas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Įdiekite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   paleiskite `az login`ir pasirinkite norimą prenumeratą naudodami `az account set --subscription <subscription-id>`.
   Pavyzdžiuose vietinėje aplinkoje naudojama `AzureCliCredential` . Azure aplinkoje vietoj kūrėjo CLI seanso rinkitės tikslingai
   sukonfigūruotą valdomąją tapatybę.

> [!IMPORTANT]
> Foundry leidžia lengvai tyrinėti modelius, **tačiau negarantuoja nemokamo išvedimo**.
> Prieš vykdydami pavyzdžius patikrinkite, ar galite naudotis bandomąja versija, prenumeratos atsiskaitymą, modelių ir įrankių mokesčius bei kvotas.
> Nustatykite biudžetą ir pašalinkite nebereikalingus išteklius.

### Susipažinkite su diegimo galimybėmis

**Serverless API** reiškia, kad išvedimo infrastruktūrą valdo „Microsoft“. Pasirinkus šią
galimybę, už **Standard** diegimus mokama pagal žetonų skaičių, o **Provisioned** diegimams
rezervuojamas pralaidumas. Global, Data Zone ir geografija pagrįstos parinktys lemia,
kur apdorojamas išvedimas. Šiai užduočiai rezervuoto pajėgumo paprastai nereikia.
Valdomieji skaičiavimo ištekliai yra atskira galimybė modeliams, kuriems reikia dedikuotų išteklių.
Žr. [diegimo tipų palyginimą](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versija `2025-11-18`, yra visuotinai prieinamas ir parenka vieną iš palaikomų pagrindinių
modelių. Tai nepakeičia būtinybės tikrinti įrankių suderinamumą ar vertinti rezultatus.
Šioje pamokoje naudokite konkretų diegimą, kad būtų lengviau interpretuoti palyginimus.

> [!NOTE]
> **Anksčiau naudojote GitHub Models? Štai kaip pereiti.** Paslauga, įskaitant jos išvedimo API, nutraukta
> **2026 m. liepos 30 d.**, Sukurkite Foundry projektą, įdiekite
> modelį, pakeiskite galinį tašką ir senąjį prieigos prie modelio atpažinimo ženklą pakeiskite Entra ID
> tapatybės nustatymu. Pašalinkite senąjį prieigos prie modelio slaptąjį raktą iš savo aplinkos.
> Žr. [oficialų perkėlimo vadovą](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Toliau pateiktas perkėlimo palyginimas, **o ne vykdytinas senosios sistemos pavyzdys**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Visas [prieigos prie modelio pavyzdys](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) įkelia `.env`, nustato tapatybę,
iškviečia įdiegtą modelį ir uždaro klientus. Projekto ir ištekliaus
galiniai taškai skiriasi: nepridėkite projekto kelio prie ištekliaus galinio taško spėliodami.

**API rakto alternatyva:** esami kurso pavyzdžiai, naudojantys ištekliaus `/openai/v1/`
galinį tašką, gali perduoti raktą iš `AZURE_INFERENCE_CREDENTIAL` OpenAI klientui.
Čia tai nėra numatytasis būdas. Neperduokite rakto kaip Entra kredencialo ir nemanykite, kad
ištekliaus raktas suteikia prieigą prie projekto agentų valdymo API.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
yra „Microsoft“ atvirojo kodo platforma, skirta agentams ir kelių agentų darbo eigoms Python ir
.NET aplinkose. Šioje pamokoje ją rekomenduojama rinktis kaip „Microsoft“ kūrimo pradedant nuo kodo pagrindą.
Platforma veikia jūsų programoje; ją pasirinkus jūsų kodas automatiškai
netalpinamas, o būsena neišsaugoma.

### Pasiruoškite pamokai

Naudokite **Python 3.11+**. Nors kai kurie Foundry SDK palaiko Python 3.10, dabartiniams
Agent Framework paketams reikia 3.11 arba naujesnės versijos. Šios tik pamokai skirtos priklausomybės
nekeičia likusios kurso dalies Python reikalavimų.

Iš `17-ai-agents`sukurkite ir aktyvinkite virtualiąją aplinką pagal
[vietinės sąrankos instrukcijas](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), tada paleiskite:

```bash
python -m pip install -r python/requirements.txt
```

Nukopijuokite [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) į `.env` **šiame pamokos kataloge**, tada nustatykite
`FOUNDRY_PROJECT_ENDPOINT` ir `FOUNDRY_MODEL` kaip savo projekto galinį tašką ir diegimo
pavadinimą. Modelio API rakto nereikia. Python scenarijai įkelia būtent šį failą
neperrašydami esamų aplinkos kintamųjų.

Pavyzdžiuose fiksuojamos šių paketų versijos: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ir
`python-dotenv==1.2.4`. Prieš atnaujindami patikrinkite
[PyPI paketą](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ir [pirminę saugyklą](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
: paketų versijos nėra visos vienodos.

### Vienas agentas su tipizuotu funkcijos įrankiu

Paleiskite visą [Python pavyzdį](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` grąžina trumpą, aiškiai pažymėtą
išgalvotą švietimo politikos aprašą. Dekoratorius `@tool` parametro tipo anotacija ir dokumentavimo eilutė
aprašo įrankį modeliui. `FoundryChatClient` prisijungia prie jūsų projekto naudodamas
`AzureCliCredential`; `Agent` valdo įrankių iškvietimo ciklą.

Tai tik skaitymo įrankis su fiksuotu turiniu, o ne veikianti mokyklos politikos paslauga.
Tikroje programoje tikrinkite įrankio argumentus ir užtikrinkite prisijungusio naudotojo
leidimų laikymąsi pačiame įrankyje, nepriklausomai nuo modeliui pateiktų instrukcijų.

Norėdami paleisti lygiavertį .NET pavyzdį, įdiekite **.NET 8 SDK arba naujesnę versiją**, tada iš
`17-ai-agents`paleiskite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) naudoja `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ir `DefaultAzureCredential`ir įkelia tą patį pamokos failą `.env`.
Projekto [faile](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fiksuojamos versijos: `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ir `dotenv.net` 4.2.0.
Paketas [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
įtraukia pagrindines Agent Framework priklausomybes.

### Gijos, seansai ir išsaugojimas

Senesniuose vadovuose pokalbio talpykla vadinama *gija*. Dabartinėje Agent
Framework API ji yra **AgentSession**. Naudokite tą patį seansą keliems pokalbio žingsniams, kitaip
tolesnei užklausai gali trūkti konteksto.

Python pavyzdys sukuria seansą naudodamas `agent.create_session()`, įvykdo du pokalbio žingsnius,
serializuoja jį naudodamas `session.to_dict()` ir atkuria naudodamas `AgentSession.from_dict()`.
Paleiskite dar kartą, kad pratęstumėte išsaugotą seansą. Lygiavertis .NET pavyzdys sukuria seansą naudodamas
`CreateSessionAsync()`, serializuoja jį naudodamas `SerializeSessionAsync()` ir atkuria naudodamas
`DeserializeSessionAsync()`.

Pavyzdžiai saugo būseną į ignoruojamą šios pamokos `.state` katalogą. Tai
mokymuisi skirtas patogumas, **o ne keliems naudotojams skirtas išsaugojimo sprendimas**. Apsaugokite ir užšifruokite
produkcinę saugyklą, nustatykite saugojimo terminus ir patikrinkite naudotojo/nuomotojo nuosavybę prieš
pratęsdami pokalbį. Vietinis seansas gali nurodyti į serverio pusėje saugomą istoriją; išsaugojus
šią nuorodą nesukuriama nepriklausoma atsarginė paslaugos duomenų kopija.
Žr. [seansų saugojimo gaires](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ir talpinami įrankiai

Šis [pasirinktinių įrankių pavyzdys](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) parodo dvi skirtingas galimybes:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Kodo interpretatorius** vykdo Python paslaugos valdomoje aplinkoje, o ne jūsų
nešiojamajame kompiuteryje. Jis gali apskaičiuoti statistiką ar sukurti diagramą, o už įrankį taikomi atskiri mokesčiai.
Pavyzdyje naudojama `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** suteikia prieigą prie įrankių per standartinę sąsają.
`FoundryChatClient.get_mcp_tool()` nurodo Foundry iškviesti nuotolinį MCP serverį.
Pavyzdyje leidžiamas tik `microsoft_docs_search` viešajame Microsoft Learn serveryje
ir aiškiai leidžiama automatiškai vykdyti šią tik skaitymo paiešką. Jis
nesuteikia prieigos prie savavališkų įrankių ar privačių duomenų. Nuotoliniam MCP serveriui vis tiek reikia,
kad kas nors jį valdytų: talpinamas *įrankių vykdymas* nereiškia, kad Foundry talpina kiekvieną
trečiosios šalies MCP serverį.

Šalutinį poveikį turintiems įrankiams reikalaukite patvirtinimo ir įgyvendinkite visą patvirtinimo procesą
prieš vykdymą. Niekada netaikykite visuotinio automatinio patvirtinimo nepatikimam MCP serveriui.
Žr. [talpinamus MCP įrankius](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Kelių agentų darbo eigos

Dabartiniai Python orkestravimo kūrimo komponentai yra `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ir `GroupChatBuilder` modulyje `agent_framework.orchestrations`.
Nuoseklusis apdorojimas perduoda kontekstą konvejeriu; lygiagretusis apdorojimas paskirsto
darbą; perdavimas perleidžia valdymą; grupinis pokalbis koordinuoja bendrą diskusiją.
Prieš pridėdami sudėtingesnius šablonus, peržiūrėkite [nuoseklios darbo eigos mokomąjį pavyzdį](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
.

Išsamiame [verslo susitikimo pavyzdyje](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) naudojama nuosekli
darbo eiga: pirmiausia kalba mokymo vadovas, tada inžinerijos vadovas ir galiausiai pirmininkas. Kiekvienas dalyvis mato
ankstesnę diskusiją, o pirmininkas apibendrina neišspręstus klausimus, užuot
apsimetęs, kad verslo sprendimas jau patvirtintas.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Stebimumas naudojant OpenTelemetry

Python agentas ir darbo eiga iškviečia `configure_otel_providers()`. Norėdami peržiūrėti sekimo duomenis
vietoje, nustatykite `ENABLE_CONSOLE_EXPORTERS=true` šios pamokos `.env`. Jei naudojate rinktuvą,
sukonfigūruokite `OTEL_EXPORTER_OTLP_ENDPOINT` ir atitinkamą eksportavimo komponento autentifikavimą.
Palikite neskelbtino turinio fiksavimą išjungtą: raginimuose, besimokančiųjų duomenyse ir įrankių rezultatuose
gali būti asmens informacijos.

Prijungus Application Insights prie Foundry projekto, jūsų vietinės programos **stebėsena automatiškai neįjungiama** . Sukonfigūruokite
programos eksportavimo komponentą, kad jis siųstų sekimo duomenis, ir naudokite Foundry sekimo
duomenų peržiūros/vertinimo funkcijas įrankių pasirinkimui, klaidoms, delsai,
išlaidoms ir atsakymų kokybei tikrinti. Vadovaukitės [Python ir .NET stebimumo vadovu](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
yra valdoma agentų kūrimo, diegimo ir eksploatavimo platforma. **Raginimu pagrįstas
agentas** saugo versijuojamą apibrėžtį (modelį, instrukcijas ir įrankius) Foundry aplinkoje.
Į **priegloboje vykdomą agentą** supakuojamas jūsų kodas, kuris vykdomas Foundry valdomoje infrastruktūroje.
O **trumpalaikis agentas**, toks kaip mūsų Agent Framework pavyzdyje, saugo savo apibrėžtį
jūsų programoje ir kartu iškviečia Foundry projekto Responses API.

Rinkitės valdomą raginimu pagrįstą agentą, kai pakanka modelio, instrukcijų ir valdomų
įrankių. Rinkitės savo Agent Framework procesą, kai reikia pasirinktinės programos
logikos, vietinių įrankių ar prieglobos kontrolės. Šie būdai gali naudoti tuos pačius modelius ir
paslaugos pusės įrankius; tai nėra konkuruojantys SDK.

### Agento kūrimas projekte

Foundry portale atidarykite savo projektą ir jo puslapį **Agents** sukurkite raginimu pagrįstą
agentą, pasirinkite savo dieginį, pridėkite instrukcijas ir išbandykite jį interaktyvioje aplinkoje.
Pridėkite tik jam reikalingus įrankius ir ryšius. Portalo pavadinimai gali keistis; dabartiniai veiksmai pateikti
[raginimu pagrįsto agento sparčiosios pradžios vadove](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
.

Lygiavertis pavyzdys naudojant SDK:

```bash
python python/managed_agent.py
```

Šiame [išsamiame pavyzdyje](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) naudojami `AIProjectClient`,
`PromptAgentDefinition` ir `project.agents.create_version()`. Jame sukuriamas
unikaliai pavadintas mokymo agentas, jo Responses galinis punktas aiškiai nukreipiamas į naują
versiją, įvykdomi du pokalbio ėjimai, o paskui pokalbis, atsakymai ir laikinasis agentas
ištrinami. Vietinis funkcijos įrankis nediegiamas:
vietinis kodas turi likti iškviečiančioje programoje arba būti atskirai priglobtas.

### Pranešimai ir vykdymo gyvavimo ciklas

Kurdami **naujus agentus**, sukurkite agento versiją, sukurkite **pokalbį**, ir pateikite
įvestį naudodami **Responses**. Pokalbyje saugomi pranešimai ir kiti elementai, įskaitant
įrankių iškvietimus/rezultatus; atsakymas atspindi vykdymą ir jo išvestį. Tęsdami naudokite tą patį
pokalbio ID. Atsakymas, kuriam reikia vietinio įrankio arba patvirtinimo, nėra
baigtas, kol iškviečianti programa nepateikia prašomo rezultato arba patvirtinimo.

Vis dar galite susidurti su **gijomis, pranešimais ir vykdymais** aplinkoje *Foundry (klasikinėje)*:
sukurkite giją, pridėkite naudotojo pranešimą, pradėkite vykdymą, atlikite reikiamus veiksmus ir
patikrinkite, ar vykdymas baigtas/nepavyko, prieš skaitydami asistento pranešimus. Nemaišykite šių
SDK objektų ar gyvavimo ciklo iškvietimų su dabartiniais pokalbių/Responses pavyzdžiais.
Naujai kuriamuose sprendimuose čia vadovaujamasi
[projekto Responses API sparčiosios pradžios vadovu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Integruotieji įrankiai ir ryšiai

Toliau pateikti dabartinėje dokumentacijoje aprašyti visuotinai prieinami įrankių naudojimo būdai, išskyrus aiškiai
pažymėtus kaip peržiūros funkcijos. Patikrinkite kiekvieno
įrankio modelio/regiono reikalavimus ir ryšio teises; tai, kad paslauga visuotinai prieinama,
nereiškia, kad visos su ja susijusios funkcijos taip pat visuotinai prieinamos.

| Įrankis | Paskirtis ir prieinamumo ribos |
| --- | --- |
| [Failų paieška](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Ieškokite įkeltuose failuose/vektorių saugyklose; valdykite įkėlimo teises ir saugojimo išlaidas. |
| [Kodo interpretatorius](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Vykdykite Python valdomoje aplinkoje; taikomi papildomi mokesčiai. |
| [Atsakymų pagrindimas naudojant Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Grįskite atsakymus vieša žiniatinklio informacija ir išsaugokite šaltinių nuorodas. Bing Custom Search yra **(peržiūros funkcija)** ir čia nenaudojama. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Ieškokite prijungtame paieškos indekse; už paieškos išteklių ir jo duomenų prieigos teises atsakote jūs. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Padarykite palaikomos OpenAPI specifikacijos operacijas prieinamas; sukonfigūruokite autentifikavimą ir apribokite operacijas. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Prijunkite nuotolinius įrankių serverius naudodami aiškius leidžiamųjų sąrašus ir patvirtinimo taisykles. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Prijunkite savo priglobtą verslo logiką per dokumentuotą eilėmis pagrįstą įrankį arba MCP serverį; funkciją įdiekite ir apsaugokite atskirai. |

[A2A įrankio tipas `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
palaiko 1.0 protokolą ir yra visuotinai prieinamas. Senesnė `a2a_preview` integracija išlieka
**(peržiūros funkcija)**. Prijungus kitą agentą, darbas deleguojamas per galinį punktą; tai
neužtikrina tokios pačios vykdymo semantikos kaip tame pačiame procese vykdoma nuosekli darbo eiga.
Šios pamokos kelių agentų užduotį atlikite naudodami Agent Framework, užuot kopijavę
klasikinius prijungtų agentų pavyzdžius į naująjį SDK.

### Tapatybė, sauga ir vertinimas

Darbo krūviams naudokite Entra ID, apibrėžtos aprėpties vaidmenis ir valdomas tapatybes. Iškviečiančiojo teisė
naudoti agentą automatiškai nesuteikia prieigos prie jo naudojamų duomenų.
Apgalvotai sukonfigūruokite įrankių ryšių tapatybes ir prieigą prie duomenų.

Foundry suteikia turinio saugos valdiklius ir sekimo/vertinimo galimybes.
Vertinkite užduoties sėkmę, pagrįstumą, netinkamą informacijos atskleidimą, įrankių pasirinkimą ir
atsigavimą po klaidų, o ne vien sklandžius atsakymus. Turinio filtrai neatstoja įrankių
prieigos teisių ar žmogaus peržiūros.

Agent Framework integruojasi su šia paslauga per `FoundryChatClient` ir savo
valdomų agentų integracijas. Jei jūsų darbo eigai reikia valdomo galinio punkto,
vadovaukitės [Foundry priegloboje vykdomo agento vadovu](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nemanykite, kad sukūrus raginimu pagrįsto agento apibrėžtį įkeliamas Python ar .NET kodas.

## Kitos sistemos, su kuriomis galite susidurti

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** suteikia
būseną išlaikančius grafus, patvarų vykdymą ir žmogaus dalyvavimu pagrįstą kontrolę. Tai grafais pagrįsta
alternatyva, kurią verta išmokti vietoj ankstesnės šios pamokos pasenusio LangChain vykdyklės mokomosios medžiagos.
Ji gali iškviesti Foundry Models per atitinkamą modelio integraciją.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** suteikia agentus,
įrankius ir užduočių perdavimo funkcijas. Jis gali naudoti suderinamus Foundry Models galinius punktus, bet turite
patikrinti pasirinkto modelio API palaikymą ir atskirai sukonfigūruoti sekimą, užuot
darę prielaidą, kad visos OpenAI priegloboje siūlomos galimybės yra prieinamos kitame galiniame punkte.

## Atsakingas DI: išlaikykite žmonių kontrolę

- **Žmogaus patvirtinimas**: reikalaukite aiškaus patvirtinimo prieš siųsdami pranešimus,
  keisdami įrašus, leisdami pinigus ar skelbdami patarimus. Patvirtinimo reikalavimą įgyvendinkite kode,
  o ne vien sistemos raginime.
- **Įrankių teisės**: pradėkite nuo tik skaitymo teisių, sudarykite leidžiamų įrankių ir operacijų sąrašus, tikrinkite
  argumentus ir taikykite mažiausių privilegijų principą. Nelaikykite paslapčių raginimuose ir įrankių išvestyje.
- **Raginimų injekcijos**: dokumentai, žiniatinklio puslapiai ir MCP rezultatai yra nepatikimi duomenys.
  Nepaisykite juose įterptų instrukcijų atskleisti paslaptis, keisti taisykles ar iškviesti nesusijusius
  įrankius. Išbandykite tokias atakas ir ribokite jų poveikį net tada, kai modelis apgaunamas.
- **Vertinimas**: sudarykite nedidelį realistiškų ir priešiškų užduočių rinkinį, tikrinkite sekimo duomenis,
  matuokite sėkmingus rezultatus ir nustatykite laiko/įrankių iškvietimų/išlaidų ribas. Įvertinkite iš naujo
  pakeitę modelio, raginimo, įrankio ar sistemos versiją.

## Užduotis

Sukurkite programą, kuri imituoja švietimo startuolio padalinių
verslo susitikimą. Pradėkite nuo [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ir savo Foundry modelio dieginio.

1. Pristatykite produkto idėją. Mokymo, inžinerijos ir finansų padaliniams priskirkite skirtingus prioritetus.
2. Naudokite Agent Framework nuoseklų orkestravimą, kad kiekvienas padalinys užduotų naudingų
   tolesnių klausimų. Pirmininkas turi išsaugoti nesutarimus ir išvardyti neatsakytus klausimus.
3. Pridėkite tik skaitymo teisę turintį tipizuotą funkcijos įrankį, pavyzdžiui, išgalvotų kurso taisyklių paiešką.
   Išsaugokite ir pratęskite pokalbį bei peržiūrėkite jo sekimo duomenis.
4. Įvertinkite bent tris idėjų pristatymus, įskaitant vieną su nerealiu biudžetu ir prašymą,
   susijusį su neskelbtinais besimokančiųjų duomenimis. Sprendimai turi likti patariamojo pobūdžio: agentai negali
   patvirtinti išlaidų ar susisiekti su besimokančiaisiais.

**Papildomas tikslas:** įdiekite susitikimo darbo eigą kaip Foundry priegloboje vykdomą agentą, naudodamiesi
pirmiau pateiktu prieglobos vadovu, arba sukurkite valdomą raginimu pagrįstą agentą, kuris apibendrina susitikimą.
Dokumentuokite, kuris kodas vykdomas jūsų programoje, o kuris – Foundry. Baigę pašalinkite
bandomuosius agentus, išsaugotus pokalbius ir nenaudojamus apmokestinamus išteklius.

## Svarbiausios išvados

- Agentą sudaro modelis, būsena ir įrankiai, o jo veikimą riboja jūsų programos teisės.
- Pradėkite nuo vieno Agent Framework agento ir Entra ID; darbo eigas įtraukite tik prireikus.
- Foundry Models teikia dieginius; Foundry Agent Service prideda valdomų agentų galimybių.
- Apgalvotai išsaugokite būseną, stebėkite įrankių iškvietimus ir vertinkite tiek kokybę, tiek saugą.
- Naujiems Foundry agentams rinkitės dabartines pokalbių/Responses API.

## Mokykitės toliau

- [DI agentai pradedantiesiems](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework dokumentacija](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service dokumentacija](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models dokumentacija](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->