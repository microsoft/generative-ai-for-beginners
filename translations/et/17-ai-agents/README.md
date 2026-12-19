[![AI-agentide õppevideo (salvestatud enne 2026. aasta detsembri uuendust)](../../../translated_images/et/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI-agentide loomine

## Sissejuhatus

AI-agendid ühendavad keelemudeli tööriistade ja vestluse olekuga. Selle asemel et üksnes
soovitada, mida teha, saab agent valida saadaoleva tööriista, uurida selle tulemust ja
otsustada, mida järgmisena teha. Arendajana otsustate teie, milliseid toiminguid see teha võib.

Selles õppetunnis käsitletakse kolme üksteist täiendavat Microsofti platvormi komponenti:

- **Microsoft Agent Framework**: agentide kirjutamiseks ja orkestreerimiseks Pythonis või .NET-is.
- **Foundry Agent Service**: hallatud teenus agentide määratluste, vestluste ja tööriistade jaoks.
- **Microsoft Foundry Models**: agentide kasutatavate mudelite leidmiseks ja juurutamiseks.

Algne video tutvustab varasemaid raamistikke. Järgi allolevaid näiteid, et näha
praegust teostust. Toodete ja pakettide teave kontrolliti **4. detsembril 2026**.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- selgitada agendi määratlust **LLM + olek + tööriistad** .
- luua Agent Frameworki agendi, millel on tüübistatud funktsioonitööriist ja Microsoft Entra ID autentimine.
- säilitada vestluse olekut ja koordineerida mitut agenti.
- valida oma agendirakenduse käitamise ja Foundry Agent Service'i kasutamise vahel.
- hinnata agendi käitumist ning kaitsta tööriistu õiguste ja inimese heakskiiduga.

## Mis on AI-agendid?

**AI-agendid võimaldavad suurtel keelemudelitel (LLM-idel) ülesandeid täita, andes neile juurdepääsu
olekule ja tööriistadele.**

![Agent ühendab keelemudeli, vestluse oleku ja tööriistad, et täita kasutaja päringut.](../../../translated_images/et/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Suur keelemudel** – Mudel tõlgendab päringut ja pakub välja järgmise toimingu.
Kursuse tekstis kasutatakse vaikimisi `gpt-6-luna` (Azure'i versiooni `2026-09-22`), mis on juurutatud teie valitud nime all. Selle avaldatud kasutuselt kõrvaldamise kuupäev on
Mudelile märgitud GA ei **11. märts 2028**. tõenda juurdepääsu igas piirkonnas, tööriistadega ühilduvust ega kuuekuulist garantiid.
Järgi
teenusepakkuja elutsükli ülevaadet [ning seejärel valideeri oma juurutuses selle õppetunni agenditööriistad ja vestluse olek.](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
Kasuta tööriistadega arutlemiseks Responsesit; Chat Completionsi funktsioonikutsed vajavad
selle mudeli puhul.
`reasoning_effort="none"` Olek

**– Vestluse ajalugu, tööriistade tulemused ja rakenduse andmed annavad konteksti** järgmise käigu jaoks. Olek ei ole sama mis mudeli treenimine ja see ei
säili protsessi taaskäivitamisel automaatselt.
Tööriistad

**– Funktsioonid, otsinguteenused, API-d või teised agendid täidavad konkreetseid ülesandeid.** Mudel taotleb tööriista kasutamist; teie rakendus või teenus käivitab selle.
Tööriista andmine mudelile ei anna sellele õigust rakenduse juurdepääsukontrollidest mööda minna.
Millal agente kasutada

## Agendid on kasulikud, kui järgmine samm sõltub ülesande käigus avastatud teabest.

Haridusassistent võib hankida kursuse juhiseid, kontrollida õppetunni eeldusi ja
esitada õppijale täpsustava küsimuse. Klienditoe agent võib probleemi diagnoosida ja koostada
pileti, mille inimene kinnitab.
Kasuta tavalist koodi kindla arvutuse või etteaimatava toimingujada jaoks. Kui vajad vaid dokumentidel põhinevat vastust, kasuta otsingut ja üht

mudelikutset. Mitu agenti suurendavad viivitust, kulu ja tõrkevõimalusi: alusta ühega ning lisa neid vaid selge vajaduse korral.
Sinu vajadus
Sobiv lähtekoht

| Mida sina haldad | Kohandatud Python | .NET-i loogika, selgesõnalised töövood ja kohalikud tööriistad |
| --- | --- | --- |
| Microsoft Agent Framework/Sinu rakendus, majutus, oleku salvestus ja telemeetria | Hallatud agendimääratlused, teenusepoolsed tööriistad ja vestlused | Foundry Agent Service |
| Agendi konfiguratsioon, juurdepääs, hindamised ja ühendatud ressursid; Foundry haldab agenditeenust | Olemasolev graafipõhine rakendus või mõni muu ökosüsteem | Muud raamistikud, näiteks LangGraph |
| Sinu rakendus ja raamistiku integratsioonid; Foundry saab siiski mudeleid pakkuda | Need võimalused ei välista üksteist. Agent Framework saab kutsuda Foundry Agent Service'i | ja Agent Frameworki koodi saab pakendada Foundrys majutatavaks agendiks. |

Microsoft Foundry Models
Microsoft Foundry Models

## pakub Microsofti, OpenAI ja teiste teenusepakkujate mudelite kataloogi. Kontrolli mudeli

[kaardilt selle litsentsi, elutsüklit, toetatud API-sid, tööriistakutseid, piirkondi ja hindu.](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
Ära eelda, et mudeli nime muutmine säilitab agendi käitumise.
Mudelijuurutuse loomine ja autentimine
Järgi

### kursuse teenusepakkuja häälestusjuhiseid

1. ning [Foundry ressursi kiirkäivitust](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   et luua oma Azure'i tellimuses Foundry ressurss ja projekt. [Ava](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Foundry kataloogis
2. vali [versioon](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   ja juuruta see saadaoleva `gpt-6-luna` Global Standard `2026-09-22` juurutusega. **Pane kirja** juurutuse nimi
   , mitte ainult kataloogis oleva mudeli ID. **Kopeeri**, projekti lõpp-punkt
3. projekti tervituslehe **ülevaatelehelt. See näeb välja nii:** Küsi administraatorilt/Foundry Useri
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. rolli **varasema nimega** Azure AI User (sobival Foundry ulatusel **mudelite ja agentide käivitamiseks. Ressursside või juurutuste loomine vajab lisaõigusi; vaata**) kiirkäivituse eeltingimusi
   Paigalda
   Azure CLI [, käivita see ja vali käsuga](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. soovitud tellimus. [Näidetes kasutatakse](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   kohalikult. Azure'is eelista teadlikult `az login`konfigureeritud hallatavat identiteeti, mitte arendaja CLI-seanssi. `az account set --subscription <subscription-id>`.
   Foundry võimaldab mudeleid hõlpsalt katsetada, `AzureCliCredential` kuid see ei tähenda, et järeldamine oleks tasuta
   Enne näidete käivitamist kontrolli proovikasutuse tingimustele vastavust, tellimuse arveldamist, mudelite ja tööriistade tasusid ning kvoote.

> [!IMPORTANT]
> Määra eelarve ja eemalda ressursid, mida sa enam ei vaja. **Juurutusvalikute mõistmine**.
> Serverless API
> tähendab, et Microsoft haldab järeldamise taristut. Selle

### valiku piires

**Standard** juurutuste eest tasutakse tokeni põhjal, samas kui
Provisioned **juurutused** reserveerivad läbilaskevõime. Globali, Data Zone'i ja geograafilise piirkonna valikud mõjutavad **järeldamise töötlemise asukohta. Provisioned-läbilaskevõimet pole selle harjutuse jaoks tavaliselt vaja.** Hallatav arvutus on eraldi valik mudelite jaoks, mis vajavad spetsiaalset arvutusressurssi.
Vaata
juurutustüüpide võrdlust
Model routeri
versioon [on GA ning valib toetatud aluseks olevate](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**mudelite vahel. See ei asenda tööriistadega ühilduvuse kontrollimist ega tulemuste hindamist.**, Kasuta selles õppetunnis kindlat juurutust, et võrdlusi oleks lihtsam tõlgendada. `2025-11-18`Kasutasid varem GitHub Modelsi? Vaata, kuidas üle minna
Teenuse kasutus lõpetati
30. juulil 2026

> [!NOTE]
> **koos järeldamise API-ga. Loo Foundry projekt, juuruta.** mudel, asenda lõpp-punkt ja vana mudelijuurdepääsu luba Entra ID autentimisega.
> **Eemalda keskkonnast vana mudelijuurdepääsu salavõti.**, Vaata
> ametlikku migratsioonijuhendit
> Järgnev on migratsiooni võrdlus,
> mitte käivitatav pärandnäide [Täielik](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

mudelile juurdepääsu näide **laadib**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

, autentib, [kutsub juurutatud mudelit ja sulgeb kliendid.](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) Projekti lõpp-punktid ja ressursi lõpp-punktid on erinevad: ära lisa oletuse põhjal ressursi lõpp-punktile projekti teed. `.env`API-võtme alternatiiv
Olemasolevad kursuse näited, mis kasutavad ressursi
lõpp-punkti, võivad edastada võtme aadressilt

**OpenAI kliendile.:** See pole siin vaikimisi valik. Ära kasuta võtit Entra mandaadina ega eelda, et `/openai/v1/`
ressursi võti annab juurdepääsu projekti agendihalduse API-dele. `AZURE_INFERENCE_CREDENTIAL` Microsoft Agent Framework
Microsoft Agent Framework
on Microsofti avatud lähtekoodiga raamistik Pythonis ja

## .NET-is agentide ning mitme agendi töövoogude loomiseks. See on Microsofti soovitatud koodipõhine lähtekoht selles õppetunnis.

[Raamistik töötab sinu rakenduses; selle valimine ei majuta automaatselt sinu](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
koodi ega salvesta sinu olekut.
Selle õppetunni häälestamine
Kasuta uue keskkonna jaoks
Python 3.14.11

### ; kursuse miinimumnõue on

Python 3.12 **.** Hoia selle õppetunni fikseeritud Agent Frameworki paketid eraldi virtuaal- **keskkonnas, selle asemel et segada neid kursuse juurkausta sõltuvustega.** Loo ja aktiveeri asukohas
virtuaalkeskkond, järgides kohaliku häälestuse juhiseid
, seejärel käivita:

Kopeeri `17-ai-agents`sellesse õppetunni kataloogi
[ja määra seejärel](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)ning

```bash
python -m pip install -r python/requirements.txt
```

oma projekti lõpp-punktiks ja juurutuse [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) nimeks. Mudeli API-võtit pole vaja. Pythoni skriptid laadivad täpselt selle faili, `.env` **olemasolevaid keskkonnamuutujaid üle kirjutamata.**, Näidetes on fikseeritud versioonid
`FOUNDRY_PROJECT_ENDPOINT` ja `FOUNDRY_MODEL` . Enne uuendamist kontrolli
PyPI paketti
ja

ülesvooluhoidlat `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` : pakettide versioonid ei ole kõik ühesugused.
`python-dotenv==1.2.4`Üks agent tüübistatud funktsioonitööriistaga
[Käivita täielik](https://pypi.org/project/agent-framework-foundry/1.16.2/)
Pythoni näide [Funktsioon](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
tagastab lühikese ja selgelt märgistatud

### väljamõeldud hariduspoliitika. Dekoraator, parameetri annotatsioon ja docstring

kirjeldavad mudelile tööriista. [loob ühenduse sinu projektiga, kasutades](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

tööriistakutse tsüklit. `get_course_policy(topic: str) -> str` See on kirjutuskaitstud tööriist fikseeritud sisuga, mitte reaalajas koolipoliitika teenus.
Pärisrakenduses valideeri tööriista argumendid ja jõusta tööriistas sisselogitud kasutaja `@tool` õigusi mudeli juhistest sõltumatult.
.NET-i samaväärse näite jaoks paigalda `FoundryChatClient` NET 8 SDK või uuem
`AzureCliCredential`; `Agent` ning käivita asukohast

:
Program.cs
kasutab

ja **., ning laadib sama õppetunni**, Projekti
`17-ai-agents`fail

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[fikseerib versioonid](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 1.21.0 ja `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` NuGeti pakett `DefaultAzureCredential`lisab Agent Frameworki põhikomponendi sõltuvused. `.env`.
Lõimed, seansid ja püsisalvestus [Vanemates õpetustes nimetatakse vestluse konteinerit](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) lõimeks `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` . Praeguses Agent `dotenv.net` 4.2.0.
Frameworki API-s on see [AgentSession](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
.

### Kasuta seanssi kordamööda käikude vahel, vastasel juhul

ei pruugi järelküsimusel konteksti olla. *Pythoni näites luuakse seanss käsuga*. , käivitatakse kaks käiku,
seerialiseeritakse see käsuga **ja taastatakse käsuga**. Käivita see uuesti, et salvestatud seanssi jätkata. Samaväärses .NET-i näites luuakse seanss käsuga
, seerialiseeritakse see käsuga

ja taastatakse käsuga `agent.create_session()`Näited salvestavad oleku õppetunni eiratavasse
kataloogi. See on `session.to_dict()` õppimise lihtsustamiseks, `AgentSession.from_dict()`.
mitte mitme kasutaja püsisalvestuse lahendus
`CreateSessionAsync()`Kaitse ja krüpteeri `SerializeSessionAsync()` tootmiskeskkonna salvestus, määra säilitustähtajad ning kontrolli kasutaja
`DeserializeSessionAsync()`.

rentniku kuuluvust enne `.state` vestluse jätkamist. Kohalik seanss võib viidata serveripoolsele ajaloole; selle viite salvestamine ei ole teenuse andmete sõltumatu varukoopia.
Vaata **seansi salvestamise juhiseid**. MCP ja majutatud tööriistad
Valikuline/tööriistade näide
näitab kaht eri võimalust:
Code interpreter
käivitab Pythoni teenuse hallatavas keskkonnas, mitte sinu [sülearvutis. See saab arvutada statistikat või koostada graafiku ning selle eest võetakse eraldi tööriistatasu.](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### Näites kasutatakse

Model Context Protocoli [(MCP), mis](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) pakub tööriistu standardse liidese kaudu.

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**käsib Foundryl kutsuda kaug-MCP-serverit.** Näide lubab ainult
avalikus Microsoft Learni serveris
ning lubab selgesõnaliselt selle kirjutuskaitstud otsingu automaatse käivitamise. See ei `FoundryChatClient.get_code_interpreter_tool()`.

**anna juurdepääsu suvalistele tööriistadele ega privaatsetele andmetele. Kaug-MCP-server vajab siiski (haldurit: majutatud)** tööriista käivitamine
`FoundryChatClient.get_mcp_tool()` ei tähenda, et Foundry majutab kõiki
kolmandate osapoolte MCP-servereid. `microsoft_docs_search` Kõrvalmõjudega tööriistade puhul nõua heakskiitu ja rakenda heakskiidu edasi-tagasi protsess
enne käivitamist. Ära kasuta ebausaldusväärse MCP-serveri puhul üldist automaatset heakskiitu.
Vaata
majutatud MCP-tööriistu *Mitme agendi töövood* Praegused Pythoni orkestreerimise koostajad on
ja

asukohas
Jada töötlemine edastab konteksti mööda töövoogu; samaaegne töötlemine jagab töö laiali
ja [asukohas](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Jada töötlemine edastab konteksti mööda töövoogu; samaaegne töötlemine jagab töö laiali

Praegused Pythoni orkestreerimise koostajad on `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ja `GroupChatBuilder` asukohas `agent_framework.orchestrations`.
Jada töötlemine edastab konteksti mööda töövoogu; samaaegne töötlemine jagab töö laiali
töövoog; üleandmine annab juhtimise edasi; grupivestlus koordineerib ühist arutelu.
Vaadake [järjestikuse töövoo õpetust](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
enne keerukamate mustrite lisamist.

Täielikus [ärikohtumise näites](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) kasutatakse järjestikust
töövoogu: esmalt õpetamise eest vastutaja, seejärel insenerijuht ja lõpuks koosoleku juhataja. Iga osaleja näeb
varasemat arutelu ning juhataja võtab kokku lahendamata küsimused, mitte ei teeskle,
et äriotsus on heaks kiidetud.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry jälgitavus

Pythoni agent ja töövoog kutsuvad välja `configure_otel_providers()`. Jälgede vaatamiseks
kohapeal määrake `ENABLE_CONSOLE_EXPORTERS=true` õppetükis `.env`. Kollektori kasutamiseks
seadistage `OTEL_EXPORTER_OTLP_ENDPOINT` ja sobiv eksportija autentimine.
Ärge lubage tundliku sisu jäädvustamist: viibad, õppijate andmed ja tööriistade tulemused
võivad sisaldada isikuandmeid.

Application Insightsi ühendamine Foundry projektiga ei **instrumenteeri** teie
kohalikku rakendust automaatselt. Seadistage rakenduse eksportija saatma
jälgi ning kasutage Foundry jälgede/hindamist tööriistavalikute, tõrgete, latentsuse,
kulude ja vastuste kvaliteedi kontrollimiseks. Järgige [Pythoni ja .NET-i jälgitavuse juhendit](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
on hallatav platvorm agentide loomiseks, juurutamiseks ja käitamiseks. A **viiba
agent** salvestab versioonitud määratluse, mis sisaldab (mudelit, juhiseid ja tööriistu) Foundrys.
A **majutatud agent** pakendab teie koodi Foundry hallatavas taristus käitamiseks.
Üks **ajutine agent**, nagu meie Agent Frameworki näide, hoiab oma määratlust
rakenduses, kuid kasutab Foundry projekti Responses API-t.

Valige hallatav viibaagent, kui piisab mudelist, juhistest ja hallatavatest tööriistadest.
Valige oma Agent Frameworki protsess, kui vajate kohandatud rakendusloogikat,
kohalikke tööriistu või kontrolli majutuse üle. Need lahendused võivad kasutada samu mudeleid ja
teenusepoolseid tööriistu; need ei ole konkureerivad SDK-d.

### Agendi loomine projektis

Avage Foundry portaalis oma projekt ja selle **Agents** leht, looge viiba
agent, valige juurutus, lisage juhised ja proovige seda mänguväljakul.
Lisage ainult vajalikud tööriistad ja ühendused. Portaali sildid võivad muutuda;
[viibaagendi kiirkäivitusjuhend](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
sisaldab kehtivaid juhiseid.

SDK-s samaväärne lahendus:

```bash
python python/managed_agent.py
```

The [täielik näide](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) kasutab `AIProjectClient`,
`PromptAgentDefinition` ja `project.agents.create_version()`. See loob
unikaalse nimega õpetamisagendi, suunab selle Responsesi lõpp-punkti selgesõnaliselt uuele
versioonile, käivitab kaks vooru ja kustutab seejärel vestluse, vastused ning ajutise agendi.
See ei juuruta teie kohalikku funktsioonitööriista:
kohalik kood peab jääma kutsujasse või olema eraldi majutatud.

### Sõnumid ja täitmistsükkel

Uute **agentide puhul**, looge agendi versioon, vestlus ja **vestlus**, ning esitage
sisend, kasutades **Responsesit**. Vestlusse salvestatakse sõnumid ja muud elemendid, sealhulgas
tööriistakutsed/ja tulemused; vastus tähistab täitmist ja selle väljundit. Järelpäringu jaoks kasutage uuesti
vestluse ID-d. Kohalikku tööriista või kinnitust vajav vastus pole
valmis enne, kui kutsuja esitab nõutud tulemuse või kinnituse.

Võite siiski kohata **lõimi, sõnumeid ja käivitusi** jaotises *Foundry (classic)*:
looge lõim, lisage kasutajasõnum, käivitage täitmine, käsitlege nõutud toiminguid ja
kontrollige enne assistendi sõnumite lugemist, kas täitmine lõppes või ebaõnnestus./Ärge segage neid
SDK-objekte ega elutsükli kutseid praeguste vestluste ja/Responsesi näidetega.
Uus arendus järgib siin
[projekti Responses API kiirkäivitusjuhendit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Sisseehitatud tööriistad ja ühendused

Järgmised on kehtiva dokumentatsiooni GA-tööriistateed, välja arvatud juhul, kui need on selgesõnaliselt
märgitud eelvaatena. Kontrollige iga
tööriista mudeli- ja/regiooninõudeid ning ühenduse õigusi; teenuse GA-olek
ei tähenda, et iga seotud funktsioon oleks GA-olekus.

| Tööriist | Eesmärk ja saadavuse piirangud |
| --- | --- |
| [Failiotsing](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Otsib üleslaaditud failidest/vektorhoidlate kaudu; hallake üleslaadimisõigusi ja salvestuskulusid. |
| [Kooditõlk](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Käivitab Pythoni hallatavas keskkonnas; rakenduvad lisatasud. |
| [Bing Searchiga maandamine](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Maandab vastused avaliku veebi teabele ja säilitab viited. Bing Custom Search on **(eelvaates)** ja seda siin ei kasutata. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Toob andmeid ühendatud otsinguindeksist; otsinguressurss ja selle andmete õigused jäävad teie vastutusele. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Teeb toetatud OpenAPI spetsifikatsiooni toimingud kättesaadavaks; seadistage autentimine ja piirake toiminguid. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Ühendab kaugserveris tööriistu selgesõnaliste lubatud loendite ja kinnitamispõhimõtetega. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ühendage oma majutatud äriloogika dokumenteeritud järjekorrapõhise tööriista või MCP-serveri kaudu; juurutage ja turvake funktsioon eraldi. |

[A2A tööriistatüüp `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
toetab protokolli 1.0 ja on GA-olekus. Vanem `a2a_preview` integratsioon on endiselt
**(eelvaates)**. Teise agendi ühendamine delegeerib töö lõpp-punktile; see
ei paku samu täitmissemantikaid nagu protsessisisene järjestikune töövoog.
Hoidke selle õppetüki mitme agendi harjutus Agent Frameworkis, selle asemel et kopeerida
uude SDK-sse vanu ühendatud agentide näiteid.

### Identiteet, ohutus ja hindamine

Kasutage Entra ID-d, piiratud ulatusega rolle ja töökoormuste hallatavaid identiteete. Kutsuja õigus
agendi käivitamiseks ei anna automaatselt luba pääseda ligi selle taga olevatele andmetele.
Seadistage tööriistaühenduste identiteedid ja andmetele juurdepääs teadlikult.

Foundry pakub sisuturbe juhtelemente ja jälgede/hindamise võimalusi.
Hinnake ülesande edukat täitmist, põhjendatust, sobimatu teabe avaldamist, tööriistavalikut ja
tõrgetest taastumist, mitte ainult ladusaid vastuseid. Sisufiltrid ei asenda tööriistade
autoriseerimist ega inimese tehtavat ülevaatust.

Agent Framework integreerub selle teenusega järgmise kaudu: `FoundryChatClient` ja selle
hallatavate agentide integratsioonid. Kui vajate oma töövoo jaoks hallatavat lõpp-punkti,
järgige [Foundry majutatud agendi juhendit](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ärge eeldage, et viibaagendi määratluse loomine laadib üles Pythoni või .NET-i koodi.

## Muud raamistikud, millega võite kokku puutuda

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** pakub
olekuga graafe, kestvat täitmist ja inimese sekkumisega juhtimist. See on graafipõhine
võimalus, mida õppida selle õppetüki varasema, nüüdseks aegunud LangChaini täituri õpetuse asemel.
See saab sobiva mudeliintegratsiooni kaudu kutsuda Foundry Modelsi.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** pakub agente,
tööriistu ja üleandmisi. See saab kasutada ühilduvaid Foundry Modelsi lõpp-punkte, kuid peate
kontrollima valitud mudeli API tuge ja seadistama jälgitavuse eraldi, mitte
eeldama, et kõik OpenAI majutatud võimalused on saadaval ka teises lõpp-punktis.

## Vastutustundlik tehisintellekt: hoidke inimesed kontrolli all

- **Inimese kinnitused**: nõuavad selgesõnalist kinnitust enne sõnumite saatmist,
  kirjete muutmist, raha kulutamist või nõuannete avaldamist. Jõustage kinnitus koodis,
  mitte ainult süsteemiviibas.
- **Tööriistaõigused**: alustage kirjutuskaitstud režiimist, lubage ainult loendisse kantud tööriistu ja toiminguid, valideerige
  argumente ning rakendage vähimate õiguste põhimõtet. Hoidke saladused viipadest ja tööriistade väljundist eemal.
- **Viiba süstimine**: dokumendid, veebilehed ja MCP tulemused on ebausaldusväärsed andmed.
  Eirake manustatud juhiseid, mis paluvad avaldada saladusi, muuta põhimõtteid või kutsuda välja mitteseotud
  tööriistu. Katsetage neid ründeid ja piirake nende mõju ka juhul, kui mudel eksib.
- **Hindamine**: koostage väike kogum realistlikke ja vastandlikke ülesandeid, uurige jälgi,
  mõõtke edukaid tulemusi ning seadke ajalisi ja/tööriistakutsete/kulupiire. Hinnake uuesti pärast
  mudeli, viiba, tööriista või raamistiku versiooni muutmist.

## Ülesanne

Looge rakendus, mis simuleerib haridusidufirma osakondade ärikohtumist. Alustage failist
ja oma Foundry mudeli juurutusest: [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ja teie Foundry mudeli juurutusest.

1. Esitage tooteidee. Andke õpetamise, inseneeria ja rahanduse esindajatele erinevad prioriteedid.
2. Kasutage Agent Frameworki järjestikust orkestreerimist, nii et iga osakond esitab kasulikke
   täpsustavaid küsimusi. Paluge koosoleku juhatajal säilitada eriarvamused ja loetleda vastamata küsimused.
3. Lisage kirjutuskaitstud tüübiga funktsioonitööriist, näiteks väljamõeldud kursusepoliitika päring.
   Salvestage vestlus ja jätkake seda hiljem ning uurige selle jälge.
4. Hinnake vähemalt kolme ideed, sealhulgas ebarealistlikku eelarvet ja õppijate tundlikke
   andmeid puudutavat päringut. Hoidke otsused nõuandvatena: agendid ei saa
   lubada kulutusi ega õppijatega ühendust võtta.

**Lisaväljakutse:** Juurutage koosoleku töövoog ülaltoodud majutamisjuhendi abil Foundry majutatud agendina
või looge hallatav viibaagent, mis võtab koosoleku kokku.
Dokumenteerige, milline kood käivitatakse teie rakenduses ja milline Foundrys. Eemaldage
pärast lõpetamist testagendid, salvestatud vestlused ja kasutamata tasulised ressursid.

## Põhijäreldused

- Agent on mudel koos oleku ja tööriistadega, millele seavad piirid teie rakenduse õigused.
- Alustage ühe Agent Frameworki agendi ja Entra ID-ga; lisage töövooge ainult vajaduse korral.
- Foundry Models pakub juurutusi; Foundry Agent Service lisab hallatava agendi võimalused.
- Salvestage olek teadlikult, jälgige tööriistakutseid ning hinnake nii kvaliteeti kui ka ohutust.
- Eelistage uusi Foundry agente arendades/praeguseid conversations

## Jätkake õppimist

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Frameworki dokumentatsioon](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service'i dokumentatsioon](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Modelsi dokumentatsioon](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->