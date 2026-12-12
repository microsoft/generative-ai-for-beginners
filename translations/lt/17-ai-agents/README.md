[![AI agentų pamokos vaizdo įrašas (įrašytas prieš šį 2026 m. gruodžio atnaujinimą)](../../../translated_images/lt/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI agentų kūrimas

## Įvadas

AI agentai sujungia kalbos modelį su įrankiais ir pokalbio būsena. Užuot tik
siūlęs, ką daryti, agentas gali pasirinkti prieinamą įrankį, patikrinti jo rezultatą ir
nuspręsti, ką daryti toliau. Jūs, kūrėjas, nustatote, kokius veiksmus jis gali atlikti.

Šioje pamokoje aptariami trys vienas kitą papildantys „Microsoft“ platformos komponentai:

- **Microsoft Agent Framework**: kurkite agentus ir koordinuokite jų darbą naudodami Python arba .NET.
- **Foundry Agent Service**: naudokite valdomą paslaugą agentų apibrėžtims, pokalbiams ir įrankiams.
- **Microsoft Foundry Models**: atraskite ir įdiekite modelius, kuriuos naudoja jūsų agentai.

Pradiniame vaizdo įraše pristatomos ankstesnės sistemos. Vadovaukitės toliau pateiktais pavyzdžiais, kad įgyvendintumėte
dabartinį sprendimą. Informacija apie produktus ir paketus patikrinta **2026 m. gruodžio 4 d.**.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti **LLM + būsena + įrankiai** paremtą agento apibrėžimą.
- Sukurti Agent Framework agentą su tipizuotu funkcijos įrankiu ir „Microsoft Entra ID“ autentifikavimu.
- Išsaugoti pokalbio būseną ir koordinuoti kelių agentų darbą.
- Pasirinkti, ar paleisti savo agento programą, ar naudoti Foundry Agent Service.
- Įvertinti agento elgseną ir apsaugoti įrankius leidimais bei žmogaus patvirtinimu.

## Kas yra AI agentai?

**AI agentai leidžia dideliems kalbos modeliams (LLM) atlikti užduotis suteikiant jiems prieigą
prie būsenos ir įrankių.**

![Agentas sujungia kalbos modelį, pokalbio būseną ir įrankius, kad vykdytų naudotojo užklausą.](../../../translated_images/lt/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Didelis kalbos modelis** – modelis interpretuoja užklausą ir pasiūlo kitą veiksmą.
Foundry kataloge pateikiami tokie pavyzdžiai kaip `gpt-5-mini` (versija `2025-08-07`),
`gpt-5.4-mini` (versija `2026-03-17`) ir `Llama-3.3-70B-Instruct`. Jie yra
visuotinai prieinami (GA) patikrintoje
[modelio gyvavimo ciklo lentelėje](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA statusas nereiškia, kad modelis pasiekiamas visuose regionuose arba suderinamas su kiekvienu įrankiu. Šioje pamokoje
naudojamas numatytasis kurso modelis, `gpt-5-mini`, įdiegtas jūsų pasirinktu pavadinimu.

**Būsena** – pokalbio istorija, įrankių rezultatai ir programos duomenys suteikia konteksto
kitam ėjimui. Būsena nėra tas pats, kas modelio mokymas, ir ji
automatiškai neišsaugoma iš naujo paleidus procesą.

**Įrankiai** – funkcijos, paieškos paslaugos, API arba kiti agentai atlieka konkrečias užduotis.
Modelis paprašo iškviesti įrankį; jį vykdo jūsų programa arba paslauga.
Suteikus modeliui įrankį, jis neįgyja teisės apeiti jūsų programos prieigos valdiklių.

## Kada naudoti agentus

Agentai naudingi, kai tolesnis veiksmas priklauso nuo atliekant užduotį rastos informacijos.
Švietimo asistentas galėtų gauti kurso rekomendacijas, patikrinti pamokos prielaidas ir
užduoti besimokančiajam patikslinamąjį klausimą. Pagalbos agentas galėtų diagnozuoti problemą ir parengti
bilietą, kurį patvirtintų žmogus.

Fiksuotam skaičiavimui arba nuspėjamai veiksmų sekai naudokite įprastą kodą. Jei jums reikia tik dokumentais pagrįsto atsakymo, naudokite gavimą ir
vieną modelio iškvietimą. Keli agentai didina delsą, kainą ir galimų trikčių skaičių: pradėkite nuo vieno ir pridėkite kitų tik esant aiškiai priežasčiai.
daugiau tik esant aiškiai priežasčiai.

| Jūsų poreikis | Tinkama pradžia | Ką valdote |
| --- | --- | --- |
| Pasirinktinė Python//.NET logika, aiškios darbo eigos ir vietiniai įrankiai | Microsoft Agent Framework | Jūsų programa, priegloba, būsenos saugykla ir telemetrija |
| Valdomos agentų apibrėžtys, serverio įrankiai ir pokalbiai | Foundry Agent Service | Agentų konfigūracija, prieiga, vertinimai ir prijungti ištekliai; Foundry valdo agentų paslaugą |
| Esama grafais pagrįsta programa arba kita ekosistema | Kitos sistemos, pvz., LangGraph | Jūsų programa ir sistemos integracijos; Foundry vis tiek gali teikti modelius |

Šios parinktys viena kitos nepaneigia. Agent Framework gali iškviesti Foundry Agent Service,
o Agent Framework kodą galima supakuoti kaip Foundry priglobtą agentą.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
pateikia „Microsoft“, „OpenAI“ ir kitų teikėjų modelių katalogą. Peržiūrėkite
modelio kortelę, kurioje nurodyta licencija, gyvavimo ciklas, palaikomos API, įrankių iškvietimas, regionai ir kainodara.
Nemanykite, kad pakeitus modelio pavadinimą agento elgsena išliks tokia pati.

### Įdiekite modelį ir autentifikuokitės

1. Vadovaukitės [kurso teikėjo sąrankos instrukcijomis](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ir [Foundry ištekliaus greitojo paleidimo vadovu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   kad savo „Azure“ prenumeratoje sukurtumėte Foundry išteklių ir projektą.
2. Eikite į [Foundry katalogą](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   pasirinkite `gpt-5-mini` ir įdiekite jį naudodami galimą **Global Standard** diegimą.
   Užsirašykite **diegimo pavadinimą**, o ne vien katalogo modelio ID.
3. Nukopijuokite **projekto galinį punktą** iš projekto pasveikinimo/apžvalgos puslapio. Jo formatas panašus į
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Paprašykite administratoriaus suteikti **Foundry User** vaidmenį (anksčiau vadintą **Azure AI User**) atitinkamoje Foundry aprėptyje
   modeliams ir agentams iškviesti. Ištekliams arba diegimams kurti reikia papildomų
   teisių; žr. [greitojo paleidimo būtinas sąlygas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Įdiekite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   paleiskite `az login`, tada pasirinkite norimą prenumeratą naudodami `az account set --subscription <subscription-id>`.
   Pavyzdžiuose naudojama `AzureCliCredential` vietoje. „Azure“ aplinkoje verčiau naudokite specialiai
   sukonfigūruotą valdomąją tapatybę, o ne kūrėjo CLI seansą.

> [!IMPORTANT]
> Foundry leidžia lengvai išbandyti modelius, **bet tai nereiškia, kad išvados yra nemokamos**.
> Prieš paleisdami pavyzdžius patikrinkite bandomosios versijos tinkamumo sąlygas, prenumeratos apmokestinimą, modelių ir įrankių kainas bei kvotas.
> Nustatykite biudžetą ir pašalinkite nebereikalingus išteklius.

### Supraskite diegimo parinktis

**Serverless API** reiškia, kad „Microsoft“ valdo išvadų infrastruktūrą. Šioje
parinktyje **Standard** diegimai apmokestinami pagal žetonų skaičių, o **Provisioned** diegimai
rezervuoja pralaidumo pajėgumus. Global, Data Zone ir geografija pagrįstos parinktys lemia,
kur apdorojamos išvados. Šiai užduočiai Provisioned pajėgumų paprastai nereikia.
Valdomieji skaičiavimo ištekliai yra atskira parinktis modeliams, kuriems reikia dedikuotų skaičiavimo išteklių.
Žr. [diegimo tipų palyginimą](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versija `2025-11-18`, yra GA ir pasirenka iš palaikomų bazinių
modelių. Tai nepakeičia būtinybės tikrinti suderinamumą su įrankiais ar vertinti rezultatus.
Šiai pamokai naudokite konkretų diegimą, kad palyginimus būtų lengviau interpretuoti.

> [!NOTE]
> **Anksčiau naudojote GitHub Models? Štai kaip pereiti.** Ši paslauga nutraukta
> **2026 m. liepos 30 d.**, kartu su jos išvadų API. Sukurkite Foundry projektą, įdiekite
> modelį, pakeiskite galinį punktą ir senąjį prieigos prie modelio prieigos raktą pakeiskite „Entra ID“
> autentifikavimu. Pašalinkite seną prieigos prie modelio slaptąjį raktą iš aplinkos.
> Žr. [oficialų perkėlimo vadovą](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Toliau pateikiamas perkėlimo palyginimas, **o ne vykdomas senojo sprendimo pavyzdys**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Visas [prieigos prie modelio pavyzdys](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) įkelia `.env`, autentifikuojasi,
iškviečia įdiegtą modelį ir uždaro klientus. Projekto ir ištekliaus galiniai punktai
skiriasi: nepridėkite projekto kelio prie ištekliaus galinio punkto spėliodami.

**API rakto alternatyva:** esamuose kurso pavyzdžiuose, naudojančiuose ištekliaus `/openai/v1/`
galinį punktą, klientui OpenAI galima perduoti raktą iš `AZURE_INFERENCE_CREDENTIAL` .
Čia tai nėra numatytasis būdas. Neperduokite rakto kaip „Entra“ kredencialo ir nemanykite, kad
ištekliaus raktas suteikia prieigą prie projekto agentų valdymo API.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
yra „Microsoft“ atvirojo kodo sistema, skirta agentams ir kelių agentų darbo eigoms kurti naudojant Python ir
.NET. Šiai pamokai tai yra rekomenduojama „Microsoft“ kodo pagrindu kuriamų sprendimų pradžios vieta.
Sistema veikia jūsų programoje; pasirinkus ją, jūsų kodas automatiškai nepriglobiamas, o būsena
neišsaugoma.

### Paruoškite šią pamoką

Naujai aplinkai naudokite **Python 3.14.11** ; **Python 3.12** yra minimali kurso versija.
Šios pamokos fiksuotas Agent Framework paketo versijas laikykite atskiroje virtualiojoje
aplinkoje, nemaišydami jų su pagrindinėmis kurso priklausomybėmis.

Aplanke `17-ai-agents`, sukurkite ir aktyvinkite virtualiąją aplinką pagal
[vietines sąrankos instrukcijas](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), tada paleiskite:

```bash
python -m pip install -r python/requirements.txt
```

Nukopijuokite [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) į `.env` **šios pamokos katalogą**, tada nustatykite
`FOUNDRY_PROJECT_ENDPOINT` ir `FOUNDRY_MODEL` į savo projekto galinį punktą ir diegimo
pavadinimą. Modelio API rakto nereikia. Python scenarijai įkelia būtent šį failą ir
neperrašo esamų aplinkos kintamųjų.

Pavyzdžiuose nurodytos konkrečios versijos: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ir
`python-dotenv==1.2.4`. Prieš atnaujindami patikrinkite
[PyPI paketą](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ir [pirminį saugyklos projektą](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
– paketų versijos ne visur sutampa.

### Vienas agentas su tipizuotu funkcijos įrankiu

Paleiskite visą [Python pavyzdį](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` grąžina trumpą, aiškiai pažymėtą
išgalvotą švietimo politiką. Dekoratorius, `@tool` parametro anotacija ir dokumentacijos eilutė
aprašo įrankį modeliui. `FoundryChatClient` prisijungia prie jūsų projekto naudodama
`AzureCliCredential`; `Agent` tvarko įrankio iškvietimo ciklą.

Tai tik skaitymo įrankis su nekintamu turiniu, o ne realiai veikianti mokyklos politikos paslauga.
Tikroje programoje patikrinkite įrankio argumentus ir užtikrinkite prisijungusio naudotojo
teises pačiame įrankyje, nepriklausomai nuo modelio instrukcijų.

Atitinkamam .NET pavyzdžiui įdiekite **.NET 8 SDK arba naujesnę versiją**, tada aplanke
`17-ai-agents`paleiskite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) naudoja `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ir `DefaultAzureCredential`, taip pat įkelia tą pačią pamokos `.env`.
projekto [failas](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) nurodo konkrečią `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ir `dotenv.net` 4.2.0.
NuGet [paketas](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
įtraukia pagrindines Agent Framework priklausomybes.

### Gijos, seansai ir išsaugojimas

Senesnėse mokymo priemonėse pokalbio konteineris vadinamas *gija*. Dabartinėje Agent Framework API jis yra
AgentSession **objektas**. Pakartotinai naudokite seansą per kelis ėjimus; priešingu atveju
tolesniame ėjime gali nebūti konteksto.

Python pavyzdyje seansas sukuriamas naudojant `agent.create_session()`, vykdomi du ėjimai,
jis serializuojamas naudojant `session.to_dict()` ir atkuriamas naudojant `AgentSession.from_dict()`.
Paleiskite dar kartą, kad tęstumėte išsaugotą seansą. Atitinkamame .NET pavyzdyje seansas sukuriamas naudojant
`CreateSessionAsync()`, serializuojamas naudojant `SerializeSessionAsync()` ir atkuriamas naudojant
`DeserializeSessionAsync()`.

Pavyzdžiuose būsena įrašoma į pamokos ignoruojamą `.state` katalogą. Tai
patogus mokymo sprendimas, **o ne keliems naudotojams skirta išsaugojimo sistema**. Apsaugokite ir šifruokite
gamybinės aplinkos saugyklą, nustatykite saugojimo trukmės apribojimus ir prieš/tęsdami pokalbį patikrinkite naudotojo
nuomininko nuosavybę. Vietinis seansas gali nurodyti serverio pusėje saugomą istoriją; išsaugojus
šią nuorodą nepadaroma nepriklausoma paslaugos duomenų atsarginė kopija.
Žr. [seansų saugojimo gaires](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ir priglobti įrankiai

Pasirinktinis [įrankių pavyzdys](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstruoja dvi skirtingas parinktis:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** vykdo Python kodą paslaugos valdomoje aplinkoje, o ne jūsų
nešiojamajame kompiuteryje. Jis gali apskaičiuoti statistinius duomenis arba sukurti diagramą; už įrankį taikomi atskiri mokesčiai.
Pavyzdyje naudojamas `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** leidžia pasiekti įrankius per standartinę sąsają.
`FoundryChatClient.get_mcp_tool()` nurodo Foundry iškviesti nuotolinį MCP serverį.
Pavyzdyje leidžiama naudoti tik `microsoft_docs_search` viešajame „Microsoft Learn“ serveryje
ir aiškiai leidžiama automatiškai vykdyti šią tik skaitymo paiešką. Tai nesuteikia
prieigos prie bet kokių įrankių ar privačių duomenų. Nuotolinį MCP serverį vis tiek turi valdyti
kas nors: priglobtas *įrankių vykdymas* nereiškia, kad Foundry priglobia kiekvieną
trečiosios šalies MCP serverį.

Šalutinį poveikį sukeliantiems įrankiams reikalaukite patvirtinimo ir prieš vykdydami įgyvendinkite visą patvirtinimo eigą.
Niekada neįjunkite visuotinio automatinio nepatikimo MCP serverio veiksmų patvirtinimo.
Žr. [priglobtus MCP įrankius](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Kelių agentų darbo eigos

Dabartiniai Python koordinavimo kūrimo įrankiai yra `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ir `GroupChatBuilder` sistemoje `agent_framework.orchestrations`.
Nuoseklus apdorojimas perduoda kontekstą vykdant veiksmus paeiliui, lygiagretus apdorojimas paskirsto užduotis, perdavimas perleidžia valdymą, o grupės pokalbis koordinuoja bendrą diskusiją.
.
Žr. [nuoseklios darbo eigos vadovėlį](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
prieš pridedant sudėtingesnių šablonų.

Visame [verslo susitikimo pavyzdyje](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) naudojama nuosekli
darbo eiga: mokymo vadovas, inžinerijos vadovas, tada pirmininkas. Kiekvienas dalyvis mato
ankstesnę diskusiją, o pirmininkas apibendrina neišspręstus klausimus, užuot
apsimetęs, kad verslo sprendimas jau patvirtintas.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry stebimumas

Python agentas ir darbo eiga iškviečia `configure_otel_providers()`. Norėdami peržiūrėti pėdsakus
vietoje, nustatykite `ENABLE_CONSOLE_EXPORTERS=true` pamokoje `.env`. Jei naudojate rinktuvą,
sukonfigūruokite `OTEL_EXPORTER_OTLP_ENDPOINT` ir atitinkamą eksportuotojo autentifikavimą.
Palikite išjungtą jautraus turinio fiksavimą: raginimuose, besimokančiųjų duomenyse ir įrankių rezultatuose
gali būti asmeninės informacijos.

„Application Insights“ prijungimas prie „Foundry“ projekto **ne** automatiškai neinstrumentuoja jūsų
vietinės programos. Sukonfigūruokite programos eksportuotoją, kad jis siųstų jos
pėdsakus, ir naudokite „Foundry“ pėdsakų/vertinimą įrankių pasirinkimui, klaidoms, delsai,
sąnaudoms ir atsakymų kokybei tikrinti. Vadovaukitės [stebimumo vadovu, skirtu Python ir .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## „Foundry Agent Service“

[„Foundry Agent Service“](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
yra valdoma platforma agentams kurti, diegti ir eksploatuoti. Raginimu **pagrįstas
agentas** saugo versijuotą apibrėžtį (modelį, instrukcijas ir įrankius) „Foundry“ aplinkoje.
O **priglobtas agentas** supakuoja jūsų kodą, kad jis veiktų „Foundry“ valdoma infrastruktūra.
Laikinasis **agentas**, kaip mūsų „Agent Framework“ pavyzdyje, laiko savo apibrėžtį
programoje, o „Foundry“ projekto „Responses“ API iškviečia iš programos.

Rinkitės valdomą raginimu pagrįstą agentą, kai pakanka modelio, instrukcijų ir valdomų įrankių.
Rinkitės savo „Agent Framework“ procesą, kai reikia pasirinktinės programos
logikos, vietinių įrankių arba prieglobos valdymo. Šie būdai gali naudoti bendrus modelius ir
paslaugos pusės įrankius; tai nėra konkuruojantys SDK.

### Sukurkite agentą projekte

„Foundry“ portale atidarykite projektą ir jo **agentų** puslapį, sukurkite raginimu pagrįstą
agentą, pasirinkite diegimą, pridėkite instrukcijas ir išbandykite jį žaidimų aikštelėje.
Pridėkite tik reikalingus įrankius ir ryšius. Portalo žymos gali keistis;
[raginimu pagrįsto agento pradžios vadove](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
pateikiami naujausi veiksmai.

SDK atitikmuo:

```bash
python python/managed_agent.py
```

Šiame [visame pavyzdyje](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) naudojami `AIProjectClient`,
`PromptAgentDefinition` ir `project.agents.create_version()`. Sukuriamas
unikaliu pavadinimu pavadintas mokymo agentas, aiškiai nukreipiamas jo „Responses“ galinis punktas į naują
versiją, vykdomi du ėjimai, o vėliau ištrinamas jo pokalbis, atsakymai ir laikinas agentas
. Vietinės funkcijos įrankis nediegiаmas:
vietinis kodas turi likti iškviečiančiojo programoje arba būti priglobtas atskirai.

### Pranešimai ir vykdymo ciklas

Naujiems **agentams**, sukurkite agento versiją, pokalbį **ir**, pateikite
įvestį naudodami **„Responses“.**. Pokalbyje saugomi pranešimai ir kiti elementai, įskaitant
įrankių iškvietimus/bei rezultatus; atsakymas žymi vykdymą ir jo išvestį. Tolesniam veiksmui pakartotinai naudokite
pokalbio ID. Atsakymas, kuriam reikia vietinio įrankio arba patvirtinimo, nėra
užbaigtas, kol iškviečiantysis nepateikia prašomo rezultato arba patvirtinimo.

Vis dar galite sutikti **gijas, pranešimus ir vykdymus** „Foundry“ *klasikiniame (scenarijuje)*:
sukurti giją, pridėti naudotojo pranešimą, sukurti vykdymą, atlikti reikiamus veiksmus ir
patikrinti, ar vykdymas užbaigtas/ar nepavyko, prieš skaitant asistento pranešimus. Nemaišykite šių
SDK objektų ar vykdymo ciklo iškvietimų su dabartinių pokalbių/ir „Responses“ pavyzdžiais.
Naujus sprendimus kurkite vadovaudamiesi
[projekto „Responses“ API pradžios vadovu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Integruoti įrankiai ir ryšiai

Toliau išvardyti įrankiai dabartinėje dokumentacijoje yra GA, nebent aiškiai
nurodyta, kad tai peržiūros versija. Patikrinkite kiekvieno
įrankio modelio/regiono reikalavimus ir ryšio teises; tai, kad paslauga yra GA,
nereiškia, kad visos susijusios funkcijos yra GA.

| Įrankis | Paskirtis ir prieinamumo ribos |
| --- | --- |
| [Failų paieška](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Gauti duomenis iš įkeltų failų/vektorių saugyklų; valdykite įkėlimo teises ir saugojimo išlaidas. |
| [Kodo interpretatorius](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Vykdyti Python valdomoje aplinkoje; taikomi papildomi mokesčiai. |
| [Pagrindimas naudojant „Bing Search“](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Pagrįsti atsakymus vieša žiniatinklio informacija ir išsaugoti citatas. „Bing Custom Search“ yra **(peržiūros versija)** ir čia nenaudojama. |
| [„Azure AI Search“ / „Foundry IQ“](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Gauti duomenis iš prijungto paieškos indekso; už paieškos išteklių ir jo duomenų teises atsakote jūs. |
| [„OpenAPI“](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Pateikti palaikomos „OpenAPI“ specifikacijos operacijas; sukonfigūruokite autentifikavimą ir apribokite operacijas. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Prisijungti prie nuotolinių įrankių serverių naudojant aiškius leidžiamų veiksmų sąrašus ir patvirtinimo strategijas. |
| [„Azure Functions“](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Prijungti jūsų priglobtą verslo logiką naudojant dokumentuotą eile pagrįstą įrankį arba MCP serverį; funkciją diekite ir apsaugokite atskirai. |

[A2A įrankio tipas `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
palaiko 1.0 protokolą ir yra GA. Senesnė `a2a_preview` integracija tebėra
**(peržiūros versija)**. Prijungus kitą agentą, darbas perduodamas kitam galiniam punktui; tai
nesuteikia tokios pačios vykdymo semantikos kaip procese veikianti nuosekli darbo eiga.
Šios pamokos kelių agentų užduotį atlikite naudodami „Agent Framework“, o ne kopijuokite
klasikinius prijungtų agentų pavyzdžius į naują SDK.

### Tapatybė, sauga ir vertinimas

Darbo krūviams naudokite „Entra ID“, apribotas roles ir valdomas tapatybes. Iškviečiančiojo teisė
iškviesti agentą automatiškai nesuteikia teisės pasiekti jo žemesnio lygmens duomenis.
Kruopščiai sukonfigūruokite įrankių ryšių tapatybes ir prieigą prie duomenų.

„Foundry“ teikia turinio saugos valdiklius ir pėdsakų/vertinimo galimybes.
Vertinkite užduoties sėkmę, pagrįstumą, netinkamą informacijos atskleidimą, įrankio pasirinkimą ir
atkūrimą po klaidų, o ne vien sklandžius atsakymus. Turinio filtrai nepakeičia įrankių
autorizavimo ar žmogaus atliekamos peržiūros.

„Agent Framework“ su šia paslauga integruojamas per `FoundryChatClient` ir jo
valdomų agentų integracijas. Jei jums reikia valdomo galinio punkto savo darbo eigai,
vadovaukitės [„Foundry“ priglobto agento vadovu](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nemanykite, kad sukūrus raginimu pagrįsto agento apibrėžtį įkeliama Python arba .NET kodo.

## Kitos sistemos, su kuriomis galite susidurti

**[„LangGraph“](https://docs.langchain.com/oss/python/langgraph/overview)** teikia
būseną išlaikančias diagramas, patvarų vykdymą ir žmogaus įsitraukimo valdymą. Tai diagramomis pagrįsta
alternatyva, kurią verta išmokti vietoje šioje pamokoje anksčiau naudoto pasenusio „LangChain“ vykdytojo vadovėlio.
Ji gali iškviesti „Foundry Models“ per atitinkamą modelio integraciją.

**[„OpenAI Agents SDK“](https://openai.github.io/openai-agents-python/)** teikia agentus,
įrankius ir perdavimus. Jis gali naudoti suderinamus „Foundry Models“ galinius punktus, tačiau turite
patikrinti pasirinkto modelio API palaikymą ir atskirai sukonfigūruoti pėdsakus, o ne
manyti, kad kiekviena „OpenAI“ priglobta galimybė veikia kitame galiniame punkte.

## Atsakingas DI: palikite žmonėms kontrolę

- **Žmogaus atliekamo patvirtinimo**: atveju prieš siunčiant pranešimus,
  keičiant įrašus, leidžiant pinigus ar skelbiant patarimus būtinas aiškus patvirtinimas. Patvirtinimą užtikrinkite kode,
  o ne vien sistemos raginime.
- **Įrankių teisės**: pradėkite nuo tik skaitymo prieigos, sudarykite leidžiamų įrankių ir operacijų sąrašus, patikrinkite
  argumentus ir taikykite mažiausių privilegijų principą. Nelaikykite slaptų duomenų raginimuose ar įrankių išvestyje.
- **Raginimų injekcijos**: dokumentuose, tinklalapiuose ir MCP rezultatuose yra nepatikimi duomenys.
  Nepaisykite įterptų nurodymų atskleisti paslaptis, pakeisti strategiją ar iškviesti nesusijusius
  įrankius. Išbandykite šias atakas ir apribokite galimą žalą net tada, kai modelis apgaunamas.
- **Vertinimas**: sudarykite nedidelį realistiškų ir priešiškų užduočių rinkinį, tikrinkite pėdsakus,
  matuokite sėkmingus rezultatus ir nustatykite laiko,/įrankių iškvietimų ir/išlaidų ribas. Įvertinkite iš naujo pakeitę
  modelį, raginimą, įrankį arba sistemos versiją.

## Užduotis

Sukurkite programą, kuri imituoja skirtingų švietimo startuolio skyrių verslo susitikimą.
Pradėkite nuo failo [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ir savo „Foundry“ modelio diegimo.

1. Pasiūlykite produkto idėją. Suteikite mokymo, inžinerijos ir finansų skyriams skirtingus prioritetus.
2. Naudokite „Agent Framework“ nuoseklią orkestraciją, kad kiekvienas skyrius užduotų naudingus
   papildomus klausimus. Pasirūpinkite, kad pirmininkas išsaugotų nesutarimus ir išvardytų neatsakytus klausimus.
3. Pridėkite tik skaitymo, tipizuotos funkcijos įrankį, pavyzdžiui, išgalvotos kursų politikos paiešką.
   Išsaugokite ir tęskite pokalbį, peržiūrėkite jo pėdsaką.
4. Įvertinkite bent tris pasiūlymus, įskaitant nerealų biudžetą ir užklausą,
   susijusią su jautriais besimokančiųjų duomenimis. Sprendimai turi būti tik rekomendaciniai: agentai negali
   patvirtinti išlaidų ar susisiekti su besimokančiaisiais.

**Papildoma užduotis:** Įdiekite susitikimo darbo eigą kaip „Foundry“ priglobtą agentą, vadovaudamiesi
pirmiau pateiktu prieglobos vadovu, arba sukurkite valdomą raginimu pagrįstą agentą, kuris apibendrina susitikimą.
Dokumentuokite, kuris kodas veikia jūsų programoje, o kuris – „Foundry“. Baigę pašalinkite
bandomuosius agentus, išsaugotus pokalbius ir nenaudojamus apmokestinamus išteklius.

## Svarbiausios išvados

- Agentas – tai modelis su būsena ir įrankiais, apribotas jūsų programos teisėmis.
- Pradėkite nuo vieno „Agent Framework“ agento ir „Entra ID“; darbo eigas įtraukite tik prireikus.
- „Foundry Models“ teikia diegimus; „Foundry Agent Service“ prideda valdomų agentų galimybes.
- Sąmoningai išsaugokite būseną, stebėkite įrankių iškvietimus ir vertinkite kokybę bei saugą.
- Naujiems „Foundry“ agentams/pirmenybę teikite dabartinėms „conversations“ ir „Responses“ API.

## Tęskite mokymąsi

- [DI agentai pradedantiesiems](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [„Microsoft Agent Framework“ dokumentacija](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [„Foundry Agent Service“ dokumentacija](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [„Microsoft Foundry Models“ dokumentacija](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->