[![vaizdo įrašas apie AI agentų pamoką (įrašytas prieš šį 2026 m. gruodžio atnaujinimą)](../../../translated_images/lt/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI agentų kūrimas

## Įvadas

AI agentai sujungia kalbos modelį su įrankiais ir pokalbio būsena. Užuot tik
siūlęs, ką daryti, agentas gali pasirinkti prieinamą įrankį, peržiūrėti jo rezultatą ir
nuspręsti, ką daryti toliau. Jūs, kūrėjas, nustatote, kokių veiksmų jis gali imtis.

Šioje pamokoje aptariami trys vienas kitą papildantys „Microsoft“ platformos komponentai:

- **Microsoft Agent Framework**: kurkite ir koordinuokite agentus naudodami Python arba .NET.
- **Foundry Agent Service**: naudokite valdomąją paslaugą agentų aprašams, pokalbiams ir įrankiams.
- **Microsoft Foundry Models**: atraskite ir įdiekite modelius, kuriuos naudoja jūsų agentai.

Pradiniame vaizdo įraše pristatomos ankstesnės sistemos. Vadovaukitės toliau pateiktais pavyzdžiais,
kuriuose naudojama dabartinė realizacija. Informacija apie produktus ir paketus patikrinta **2026 m. gruodžio 4 d.**.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti **LLM + būsena + įrankiai** agento apibrėžtį.
- Sukurti Agent Framework agentą su tipizuotu funkcijos įrankiu ir „Microsoft Entra ID“ autentifikavimu.
- Išsaugoti pokalbio būseną ir koordinuoti kelis agentus.
- Pasirinkti, ar vykdyti savo agento programą, ar naudoti Foundry Agent Service.
- Įvertinti agento veikimą ir apsaugoti įrankius leidimais bei žmogaus patvirtinimu.

## Kas yra AI agentai?

**AI agentai leidžia dideliems kalbos modeliams (LLM) atlikti užduotis, suteikiant jiems prieigą
prie būsenos ir įrankių.**

![Agentas sujungia kalbos modelį, pokalbio būseną ir įrankius, kad galėtų vykdyti naudotojo užklausą.](../../../translated_images/lt/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Didelis kalbos modelis** – Modelis interpretuoja užklausą ir pasiūlo kitą veiksmą.
Numatytasis kurso teksto pasirinkimas yra `gpt-6-luna` (Azure versija `2026-09-22`), įdiegta pavadinimu, kurį pasirinksite. Numatoma jos palaikymo pabaiga –
11 March 2028 **2028 m. kovo 11 d.**. Bendrojo prieinamumo žyma
negarantuoja prieigos visuose regionuose, suderinamumo su įrankiais ar šešių mėnesių garantijos.
Vadovaukitės [tiekėjo gyvavimo ciklo apžvalga](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
ir patikrinkite šios pamokos agento įrankius bei pokalbio būseną savo dieginyje.
Naudokite Responses samprotavimui su įrankiais; norint naudoti Chat Completions funkcijų iškvietimus, reikia
`reasoning_effort="none"` šiam modeliui.

**Būsena** – Pokalbių istorija, įrankių rezultatai ir programos duomenys suteikia konteksto
kitam ėjimui. Būsena nėra tas pats, kas modelio mokymas, ir ji
automatiškai neišsaugoma iš naujo paleidus procesą.

**Įrankiai** – Funkcijos, paieškos paslaugos, API arba kiti agentai atlieka konkrečias užduotis.
Modelis paprašo iškviesti įrankį; jūsų programa arba paslauga jį įvykdo.
Suteikus modeliui įrankį, jam nesuteikiamas leidimas apeiti jūsų programos prieigos kontrolę.

## Kada naudoti agentus

Agentai naudingi, kai kitas žingsnis priklauso nuo užduoties metu rastos informacijos.
Mokymosi asistentas galėtų gauti kurso rekomendacijas, patikrinti pamokos išankstines sąlygas ir
užduoti besimokančiajam patikslinamąjį klausimą. Pagalbos agentas galėtų diagnozuoti problemą ir parengti
žmogui patvirtinti skirtą užklausą.

Fiksuotam skaičiavimui arba nuspėjamai veiksmų sekai naudokite įprastą kodą. Jei reikia tik atsakymo, pagrįsto dokumentais, naudokite paiešką ir
vieną modelio iškvietimą. Keli agentai didina delsą, kainą ir galimų trikčių skaičių: pradėkite nuo vieno ir pridėkite daugiau tik esant aiškiai priežasčiai.
Jūsų poreikis

| Jūsų poreikis | Tinkamas pradinis pasirinkimas | Ką valdote jūs |
| --- | --- | --- |
| Pasirinktinė Python/.NET logika, aiškios darbo eigos ir vietiniai įrankiai | Microsoft Agent Framework | Jūsų programa, jos priegloba, būsenos saugykla ir telemetrija |
| Valdomi agentų aprašai, serverio pusės įrankiai ir pokalbiai | Foundry Agent Service | Agento konfigūracija, prieiga, vertinimai ir prijungti ištekliai; Foundry valdo agentų paslaugą |
| Esama grafais pagrįsta programa arba kita ekosistema | Kitos sistemos, pavyzdžiui, LangGraph | Jūsų programa ir sistemos integracijos; Foundry vis tiek gali teikti modelius |

Šie pasirinkimai nėra vienas kitą paneigiantys. Agent Framework gali iškviesti Foundry Agent Service,
o Agent Framework kodą galima supakuoti kaip Foundry priglobiamą agentą.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
pateikia „Microsoft“, „OpenAI“ ir kitų tiekėjų modelių katalogą. Peržiūrėkite
modelio kortelę, kurioje nurodyta licencija, gyvavimo ciklas, palaikomos API, įrankių iškvietimas, regionai ir kainos.
Nemanykite, kad pakeitus modelio pavadinimą agento elgsena išliks tokia pati.

### Įdiekite modelį ir autentifikuokitės

1. Vadovaukitės [kurso teikėjo sąrankos instrukcijomis](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ir [Foundry išteklių greitojo pasirengimo vadovu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   kad savo Azure prenumeratoje sukurtumėte Foundry išteklių ir projektą.
2. Skiltyje [Foundry katalogas](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   pasirinkite `gpt-6-luna` versiją `2026-09-22` ir įdiekite ją naudodami prieinamą **Global Standard** diegimą.
   Užsirašykite **diegimo pavadinimą**, o ne vien katalogo modelio ID.
3. Nukopijuokite **projekto galinį punktą** iš projekto pasveikinimo/apžvalgos puslapio. Jo formatas panašus į
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Paprašykite administratoriaus priskirti **Foundry User** vaidmenį (anksčiau vadintą **Azure AI User**) atitinkamoje Foundry aprėptyje
   kad galėtumėte iškviesti modelius ir agentus. Ištekliams ar dieginiams kurti reikia papildomų
   teisių; žr. [greitojo pasirengimo vadovo būtinas sąlygas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Įdiekite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   paleiskite `az login`ir pasirinkite numatytą prenumeratą naudodami `az account set --subscription <subscription-id>`.
   Pavyzdžiuose naudojama `AzureCliCredential` vietoje. Azure aplinkoje geriau naudoti sąmoningai
   sukonfigūruotą valdomąją tapatybę, o ne kūrėjo CLI seansą.

> [!IMPORTANT]
> Foundry leidžia lengvai išbandyti modelius, tačiau tai nėra **nemokamo išvadų generavimo garantija**.
> Prieš vykdydami pavyzdžius patikrinkite bandomojo laikotarpio tinkamumą, prenumeratos apmokestinimą, modelių ir įrankių mokesčius bei kvotas.
> Nustatykite biudžetą ir pašalinkite nebereikalingus išteklius.

### Supraskite diegimo pasirinkimus

**Serverless API** reiškia, kad išvadų generavimo infrastruktūrą valdo „Microsoft“. Pasirinkus šią
parinktį, **Standard** dieginių mokestis skaičiuojamas pagal žetonus, o **Provisioned** dieginiuose
rezervuojamas pralaidumas. Pasirinkimai Global, Data Zone ir pagal geografinę vietovę lemia,
kur apdorojamos užklausos. Šiam pratimui Provisioned pajėgumo paprastai nereikia.
Valdomieji skaičiavimo ištekliai yra atskira parinktis modeliams, kuriems reikia specialios skaičiavimo infrastruktūros.
Žr. [diegimo tipų palyginimą](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versija `2025-11-18`yra bendrojo prieinamumo ir pasirenka vieną iš palaikomų pagrindinių
modelių. Tai nepakeičia poreikio tikrinti suderinamumą su įrankiais ar vertinti rezultatus.
Šioje pamokoje naudokite konkretų dieginį, kad palyginimus būtų lengviau interpretuoti.

> [!NOTE]
> **Anksčiau naudojote GitHub Models? Štai kaip pereiti.** Paslauga nutraukta
> **2026 m. liepos 30 d.**, kartu su jos išvadų generavimo API. Sukurkite Foundry projektą, įdiekite
> modelį, pakeiskite galinį punktą ir senąjį prieigos prie modelio prieigos raktą pakeiskite „Entra ID“
> autentifikavimu. Pašalinkite senąją prieigos prie modelio paslaptį iš savo aplinkos.
> Žr. [oficialų perkėlimo vadovą](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Toliau pateikiamas perkėlimo palyginimas, **o ne vykdomas senasis pavyzdys**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Visas [prieigos prie modelio pavyzdys](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) įkelia `.env`autentifikuojasi,
iškviečia įdiegtą modelį ir uždaro jo klientus. Projekto galiniai punktai ir išteklių
galiniai punktai skiriasi: nebandykite spėliodami pridėti projekto kelio prie ištekliaus galinio punkto.

**Alternatyva – API raktas:** esami kurso pavyzdžiai, kuriuose naudojamas ištekliaus `/openai/v1/`
galinis punktas, gali perduoti raktą iš `AZURE_INFERENCE_CREDENTIAL` OpenAI klientui.
Čia tai nėra numatytasis pasirinkimas. Nepateikite rakto kaip „Entra“ kredencialo ir nemanykite, kad
ištekliaus raktas suteikia prieigą prie projekto agentų valdymo API.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
yra „Microsoft“ atvirojo kodo sistema agentams ir kelių agentų darbo eigoms kurti naudojant Python bei
.NET. Šiai pamokai tai yra „Microsoft“ rekomenduojamas pradinis pasirinkimas kuriant kodu pagrįstus sprendimus.
Sistema veikia jūsų programoje; pasirinkus ją, jūsų kodas automatiškai nebus priglobtas, o būsena –
išsaugota.

### Paruoškite šios pamokos aplinką

Naujai aplinkai naudokite **Python 3.14.11** ; **Python 3.12** yra minimali kurso versija.
Šios pamokos prisegtus Agent Framework paketus laikykite atskiroje virtualiojoje
aplinkoje, o ne maišykite su pagrindinėmis kurso priklausomybėmis.

Aplanke `17-ai-agents`sukurkite ir suaktyvinkite virtualiąją aplinką vadovaudamiesi
[vietinės sąrankos instrukcijomis](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), tada paleiskite:

```bash
python -m pip install -r python/requirements.txt
```

Nukopijuokite [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) į `.env` **šios pamokos katalogą**, tada nustatykite
`FOUNDRY_PROJECT_ENDPOINT` ir `FOUNDRY_MODEL` savo projekto galinį punktą bei dieginio
pavadinimą. Modelio API rakto nereikia. Python scenarijai įkelia būtent šį failą
neperrašydami esamų aplinkos kintamųjų.

Pavyzdžiuose prisegtos versijos: `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ir
`python-dotenv==1.2.4`. Prieš atnaujindami patikrinkite
[PyPI paketą](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ir [pradinį šaltinio kodo saugyklos projektą](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
nes paketų versijos ne visos sutampa.

### Vienas agentas su tipizuotu funkcijos įrankiu

Paleiskite visą [Python pavyzdį](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funkcija `get_course_policy(topic: str) -> str` grąžina trumpą, aiškiai pažymėtą
išgalvotą švietimo politikos nuostatą. Dekoratorius, `@tool` parametro anotacija ir dokumentacijos eilutė
aprašo įrankį modeliui. `FoundryChatClient` prisijungia prie jūsų projekto naudodamas
`AzureCliCredential`; `Agent` tvarko įrankio iškvietimo ciklą.

Tai tik skaitymo įrankis su fiksuotu turiniu, o ne veikianti mokyklos politikos paslauga.
Tikroje programoje patikrinkite įrankio argumentus ir, nepriklausomai nuo modelio instrukcijų,
įrankyje užtikrinkite prisijungusio naudotojo leidimų laikymąsi.

Atitinkamam .NET pavyzdžiui įdiekite **.NET 8 SDK arba naujesnę versiją**, tada aplanke
`17-ai-agents`paleiskite:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) naudoja `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ir `DefaultAzureCredential`, taip pat įkelia tą pačią pamokos `.env`.
Projekto [failas](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) prisega versijas `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ir `dotenv.net` 4.2.0.
Paketą [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
sudaro pagrindinės Agent Framework priklausomybės.

### Gijos, seansai ir išsaugojimas

Senesnėse mokymo priemonėse pokalbio talpykla vadinama *gija*. Dabartinėje Agent
Framework API tai yra **AgentSession**. Pakartotinai naudokite seansą per kelis ėjimus, antraip
tolesniame pokalbyje gali nebūti konteksto.

Python pavyzdyje seansas sukuriamas naudojant `agent.create_session()`, vykdomi du ėjimai,
jis serializuojamas naudojant `session.to_dict()` ir atkuriamas naudojant `AgentSession.from_dict()`.
Paleiskite dar kartą, kad tęstumėte išsaugotą seansą. Atitinkamas .NET pavyzdys sukuria seansą naudodamas
`CreateSessionAsync()`, serializuoja jį naudodamas `SerializeSessionAsync()` ir atkuria naudodamas
`DeserializeSessionAsync()`.

Pavyzdžiuose būsena išsaugoma pamokos ignoruojamame `.state` kataloge. Tai
mokymosi patogumas, **o ne keliems naudotojams skirta išsaugojimo sistema**. Apsaugokite ir šifruokite
gamybinės aplinkos saugyklą, nustatykite saugojimo trukmės ribas ir prieš/tęsdami pokalbį patikrinkite naudotojo
nuomininko nuosavybę. Vietinis seansas gali nurodyti serverio pusėje saugomą istoriją; išsaugojus
šią nuorodą, tai nėra nepriklausinė paslaugos duomenų atsarginė kopija.
Žr. [seansų saugojimo gaires](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ir priglobti įrankiai

Pasirinktinio [įrankių pavyzdys](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) demonstruoja du skirtingus pasirinkimus:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** vykdo Python kodą paslaugos valdomoje aplinkoje, o ne jūsų
nešiojamajame kompiuteryje. Juo galima apskaičiuoti statistiką arba sukurti diagramą; už šį įrankį taikomi atskiri mokesčiai.
Pavyzdyje naudojamas `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** teikia įrankius per standartinę sąsają.
`FoundryChatClient.get_mcp_tool()` nurodo Foundry iškviesti nuotolinį MCP serverį.
Pavyzdyje leidžiama naudoti tik `microsoft_docs_search` viešajame „Microsoft Learn“ serveryje
esančią funkciją ir aiškiai leidžiama automatiškai vykdyti šią tik skaitymo paiešką. Tai nesuteikia
prieigos prie bet kokių įrankių ar privačių duomenų. Nuotolinį MCP serverį vis tiek turi kažkas
valdyti: priglobtas *įrankio vykdymas* nereiškia, kad Foundry priglobia kiekvieną
trečiosios šalies MCP serverį.

Jei įrankiai gali keisti duomenis, prieš vykdymą reikalaukite patvirtinimo ir įgyvendinkite patvirtinimo procedūrą.
Niekada nenaudokite bendro automatinio patvirtinimo nepatikimam MCP serveriui.
Žr. [priglobtus MCP įrankius](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Kelių agentų darbo eigos

Dabartiniai Python orkestravimo kūrimo įrankiai yra `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ir `GroupChatBuilder` sistemoje `agent_framework.orchestrations`.
Nuoseklus apdorojimas perduoda kontekstą grandine, o lygiagretus apdorojimas paskirsto darbą
išvesties; perdavimas perduoda valdymą; grupės pokalbyje koordinuojama bendra diskusija.
Žr. [nuosekliosios darbo eigos vadovėlį](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
prieš įtraukdami sudėtingesnių šablonų.

Visame [verslo susitikimo pavyzdyje](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) naudojama nuoseklioji
darbo eiga: pirmiausia dalyvauja mokymo vadovas, tada inžinerijos vadovas, o galiausiai – susitikimo pirmininkas. Kiekvienas dalyvis mato
ankstesnę diskusiją, o pirmininkas apibendrina neišspręstus klausimus, užuot
apsimetęs, kad verslo sprendimas jau patvirtintas.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry stebimumas

Python agentas ir darbo eiga iškviečia `configure_otel_providers()`. Norėdami patikrinti sekimo duomenis
vietoje, nustatykite `ENABLE_CONSOLE_EXPORTERS=true` pamokoje `.env`. Jei naudojate rinktuvą,
sukonfigūruokite `OTEL_EXPORTER_OTLP_ENDPOINT` ir atitinkamą eksportuotojo autentifikavimą.
Išjunkite jautraus turinio fiksavimą: raginimuose, besimokančiųjų duomenyse ir įrankių rezultatuose
gali būti asmeninės informacijos.

Application Insights prijungimas prie Foundry projekto **ne** instrumentuoja jūsų
vietinės programos automatiškai. Sukonfigūruokite programos eksportuotoją, kad jis siųstų jos
sekimo duomenis, o naudodami Foundry sekimo duomenų/vertinimą tikrinkite įrankių pasirinkimą, klaidas, delsą,
išlaidas ir atsakymų kokybę. Vadovaukitės [Python ir .NET stebimumo vadovu](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
yra valdoma platforma, skirta agentams kurti, diegti ir eksploatuoti. **Raginimo
agentas** saugo versijuotą apibrėžtį (modelį, instrukcijas ir įrankius) Foundry aplinkoje.
O **priglobtas agentas** supakuoja jūsų kodą, kad jis būtų vykdomas Foundry valdoma infrastruktūra.
Laikinasis **agentas**, pavyzdžiui, mūsų Agent Framework pavyzdyje, savo apibrėžtį laiko
programoje, o Foundry projekto Responses API iškviečia nuotoliniu būdu.

Rinkitės valdomą raginimo agentą, kai pakanka modelio, instrukcijų ir valdomų įrankių.
Rinkitės savo Agent Framework procesą, kai reikia pasirinktinės programos
logikos, vietinių įrankių arba prieglobos valdymo. Šie keliai gali naudoti tuos pačius modelius ir
paslaugos pusės įrankius; tai nėra konkuruojantys SDK.

### Agento kūrimas projekte

Foundry portale atidarykite savo projektą ir jo **Agents** puslapį, sukurkite raginimo
agentą, pasirinkite diegimo egzempliorių, pridėkite instrukcijas ir išbandykite jį žaidimų aikštelėje.
Pridėkite tik tuos įrankius ir ryšius, kurių jam reikia. Portalo žymos gali keistis;
[greitojo darbo su raginimo agentu vadove](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
pateikiami naujausi veiksmai.

SDK atitikmuo:

```bash
python python/managed_agent.py
```

Visame [pavyzdyje](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) naudojami `AIProjectClient`,
`PromptAgentDefinition` ir `project.agents.create_version()`. Jame sukuriamas
unikaliu pavadinimu mokymo agentas, jo Responses galinis punktas aiškiai nukreipiamas į naują
versiją, vykdomi du ėjimai, o vėliau pašalinamas jo pokalbis, atsakymai ir laikinas agentas.
Vietinis funkcinis įrankis čia nediegi​​amas:
vietinis kodas turi likti iškviečiančiojo programoje arba būti priglobtas atskirai.

### Pranešimai ir vykdymo gyvavimo ciklas

Naujiems **agentams**, sukurkite agento versiją, sukurkite **pokalbį**, ir pateikite
įvestį naudodami **Responses**. Pokalbyje saugomi pranešimai ir kiti elementai, įskaitant
įrankių iškvietimus/bei rezultatus; atsakymas reiškia vykdymą ir jo išvestį. Tolesniam veiksmui pakartotinai naudokite
pokalbio ID. Atsakymas, kuriam reikia vietinio įrankio arba patvirtinimo, nėra
užbaigtas, kol iškviečiantysis nepateikia prašyto rezultato arba patvirtinimo.

Vis dar galite susidurti su **gijomis, pranešimais ir vykdymais** naudodami *Foundry (klasikinę versiją)*:
sukurkite giją, pridėkite naudotojo pranešimą, sukurkite vykdymą, apdorokite reikiamus veiksmus ir
patikrinkite, ar vykdymas baigtas,/ar nepavyko, prieš skaitydami asistento pranešimus. Nemaišykite šių
SDK objektų ar gyvavimo ciklo iškvietimų su dabartiniais pokalbių ir/Responses pavyzdžiais.
Naujai kuriamai programai vadovaukitės
[projekto Responses API greitojo darbo vadovu](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Integruoti įrankiai ir ryšiai

Toliau išvardyti įrankiai šiuo metu dokumentacijoje yra visuotinai prieinami (GA), išskyrus atvejus, kai aiškiai
nurodyta, kad funkcija yra peržiūros versija. Patikrinkite kiekvieno
įrankio modelio/ir regiono reikalavimus bei ryšio leidimus; tai, kad paslauga yra visuotinai prieinama (GA),
nereiškia, kad visos susijusios funkcijos taip pat yra GA.

| Įrankis | Paskirtis ir prieinamumo ribos |
| --- | --- |
| [Failų paieška](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Gauti informaciją iš įkeltų failų/vektorių saugyklų; tvarkykite įkėlimo leidimus ir saugyklos išlaidas. |
| [Kodo interpretatorius](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Vykdyti Python valdomoje aplinkoje; taikomi papildomi mokesčiai. |
| [Įžeminimas naudojant Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Pagrįsti atsakymus vieša žiniatinklio informacija ir išsaugoti citatas. Bing Custom Search yra **(peržiūros versija)** ir čia nenaudojama. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Gauti informaciją iš prijungto paieškos indekso; už paieškos išteklių ir jo duomenų leidimus atsakote jūs. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Pateikti operacijas iš palaikomos OpenAPI specifikacijos; sukonfigūruokite autentifikavimą ir apribokite operacijas. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Prisijungti prie nuotolinių įrankių serverių naudojant aiškius leidžiamų elementų sąrašus ir patvirtinimo strategijas. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Prijungti priglobtą verslo logiką per dokumentuotą eilėmis pagrįstą įrankį arba MCP serverį; funkciją diekite ir apsaugokite atskirai. |

[A2A įrankio tipas `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
palaiko 1.0 protokolą ir yra visuotinai prieinamas (GA). Senesnė `a2a_preview` integracija tebėra
**(peržiūros versija)**. Kito agento prijungimas leidžia deleguoti darbą per galinį punktą; tai
nesuteikia tokios pačios vykdymo semantikos kaip nuoseklioji darbo eiga procese.
Šios pamokos kelių agentų užduotį atlikite naudodami Agent Framework, o ne kopijuokite
klasikinius prijungtų agentų pavyzdžius į naująjį SDK.

### Tapatybė, sauga ir vertinimas

Darbo krūviams naudokite Entra ID, apribotų teisių vaidmenis ir valdomas tapatybes. Iškviečiančiojo teisė
iškviesti agentą automatiškai nesuteikia leidimo pasiekti tolesnius jo duomenis.
Tikslingai sukonfigūruokite įrankių ryšių tapatybes ir prieigą prie duomenų.

Foundry teikia turinio saugos valdiklius ir sekimo duomenų/vertinimo galimybes.
Vertinkite užduoties sėkmę, pagrįstumą, netinkamą informacijos atskleidimą, įrankių pasirinkimą ir
atsigavimą po klaidų, o ne vien sklandžius atsakymus. Turinio filtrai nepakeičia įrankių
autorizavimo ar žmogaus atliekamos peržiūros.

Agent Framework su šia paslauga integruojamas per `FoundryChatClient` ir jos
valdomų agentų integracijas. Jei reikia jūsų darbo eigai skirto valdomo galinio punkto,
vadovaukitės [Foundry priglobto agento vadovu](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
nemanykite, kad sukūrus raginimo agento apibrėžtį įkeliama Python arba .NET kodas.

## Kitos sistemos, su kuriomis galite susidurti

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** teikia
būseną išsaugančius grafus, patvarų vykdymą ir žmogaus įtraukimą į ciklą. Tai grafais pagrįsta
alternatyva, kurią verta išmokti vietoj ankstesnio šios pamokos vadovėlio apie pasenusį LangChain vykdytoją.
Ji gali iškviesti Foundry Models naudodama atitinkamą modelio integraciją.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** teikia agentus,
įrankius ir perdavimus. Jis gali naudoti suderinamus Foundry Models galinius punktus, tačiau turite
patikrinti pasirinkto modelio API palaikymą ir atskirai sukonfigūruoti sekimo duomenis, o ne
manyti, kad visos OpenAI priglobtos galimybės veikia ir kitame galiniame punkte.

## Atsakingas DI: išlaikykite žmogaus kontrolę

- **Žmogaus atliekamo patvirtinimo**: reikalaukite prieš siunčiant pranešimus,
  keičiant įrašus, leidžiant pinigus ar skelbiant patarimus. Patvirtinimą užtikrinkite kode,
  o ne vien sistemos raginime.
- **Įrankių leidimai**: pradėkite nuo tik skaitymo prieigos, sudarykite leidžiamų įrankių ir operacijų sąrašą, tikrinkite
  argumentus ir taikykite mažiausių privilegijų principą. Laikykite paslaptis ne raginimuose ir įrankių išvestyje.
- **Raginimų injekcija**: dokumentai, tinklalapiai ir MCP rezultatai yra nepatikimi duomenys.
  Nepaisykite įterptų nurodymų atskleisti paslaptis, keisti strategiją ar iškviesti nesusijusius
  įrankius. Išbandykite tokias atakas ir apribokite jų poveikį net jei modelis apsigauna.
- **Vertinimas**: sudarykite nedidelį realistiškų ir priešiškų užduočių rinkinį, tikrinkite sekimo duomenis,
  matuokite sėkmingus rezultatus ir nustatykite laiko,/įrankių iškvietimų ir/išlaidų ribas. Įvertinkite iš naujo po to, kai pakeičiate
  modelį, raginimą, įrankį arba sistemos versiją.

## Užduotis

Sukurkite programą, kuri imituoja verslo susitikimą tarp švietimo startuolio
padalinių. Pradėkite nuo [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ir savo Foundry modelio diegimo egzemplioriaus.

1. Pristatykite produkto idėją. Suteikite mokymo, inžinerijos ir finansų atstovams skirtingus prioritetus.
2. Naudokite Agent Framework nuoseklųjį orkestravimą, kad kiekvienas skyrius užduotų naudingų
   papildomų klausimų. Tegul susitikimo pirmininkas išsaugo nesutarimus ir išvardija neatsakytus klausimus.
3. Pridėkite tik skaitymo tipizuotą funkcinį įrankį, pavyzdžiui, išgalvotos kursų politikos paiešką.
   Išsaugokite ir tęskite pokalbį, taip pat patikrinkite jo sekimo duomenis.
4. Įvertinkite bent tris pasiūlymus, įskaitant nerealų biudžetą ir prašymą,
   susijusį su jautriais besimokančiųjų duomenimis. Sprendimai turi būti tik patariamojo pobūdžio: agentai negali
   tvirtinti išlaidų ar susisiekti su besimokančiaisiais.

**Papildoma užduotis:** įdiekite susitikimo darbo eigą kaip Foundry priglobtą agentą, naudodami
pirmiau pateiktą prieglobos vadovą, arba sukurkite valdomą raginimo agentą, kuris apibendrina susitikimą.
Dokumentuokite, kuris kodas vykdomas jūsų programoje, o kuris – Foundry. Baigę pašalinkite
bandomuosius agentus, išsaugotus pokalbius ir nenaudojamus mokamus išteklius.

## Svarbiausios išvados

- Agentas yra modelis su būsena ir įrankiais, kurių veikimą apriboja jūsų programos leidimai.
- Pradėkite nuo vieno Agent Framework agento ir Entra ID; darbo eigas įtraukite tik tada, kai jų reikia.
- Foundry Models teikia diegimo egzempliorius; Foundry Agent Service suteikia valdomų agentų galimybes.
- Tikslingai išsaugokite būseną, stebėkite įrankių iškvietimus ir vertinkite kokybę bei saugą.
- Naujiems Foundry agentams/pirmenybę teikite dabartinėms conversations ir Responses API.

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