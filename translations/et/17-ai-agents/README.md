[![AI-agentide õppevideo (salvestatud enne 2026. aasta detsembri uuendust)](../../../translated_images/et/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Tehisintellektiagentide loomine

## Sissejuhatus

Tehisintellektiagendid ühendavad keelemudeli tööriistade ja vestluse olekuga. Selle asemel et üksnes
soovitada, mida teha, saab agent valida saadaoleva tööriista, uurida selle tulemust ja
otsustada, mida järgmisena teha. Sina kui arendaja otsustad, milliseid toiminguid agent teha võib.

Selles õppetükis käsitletakse Microsofti platvormi kolme üksteist täiendavat ehitusplokki:

- **Microsoft Agent Framework**: agentide kirjutamiseks ja orkestreerimiseks Pythonis või .NETis.
- **Foundry Agent Service**: hallatud teenuse kasutamiseks agendimääratluste, vestluste ja tööriistade jaoks.
- **Microsoft Foundry Models**: mudelite leidmiseks ja juurutamiseks, mida agendid kasutavad.

Algne video tutvustab varasemaid raamistikke. Järgi allolevaid näiteid, et kasutada
praegust teostust. Toodete ja pakettide teavet kontrolliti **4. detsembril 2026**.

## Õpieesmärgid

Pärast selle õppetüki läbimist oskad:

- selgitada agendi määratlust **LLM + olek + tööriistad** .
- luua Agent Frameworki agendi, millel on tüübistatud funktsioonitööriist ja Microsoft Entra ID autentimine.
- säilitada vestluse olekut ja koordineerida mitut agenti.
- valida, kas käitada oma agendirakendust või kasutada Foundry Agent Service'it.
- hinnata agendi käitumist ning kaitsta tööriistu õiguste ja inimese kinnitusega.

## Mis on tehisintellektiagendid?

**Tehisintellektiagendid võimaldavad suurtel keelemudelitel (LLM-idel) ülesandeid täita, andes neile juurdepääsu
olekule ja tööriistadele.**

![Agent ühendab keelemudeli, vestluse oleku ja tööriistad, et täita kasutaja päringut.](../../../translated_images/et/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Suur keelemudel** – Mudel tõlgendab päringut ja pakub välja järgmise toimingu.
Foundry kataloogi näidete hulka kuuluvad `gpt-5-mini` (versioon `2025-08-07`),
`gpt-5.4-mini` (versioon `2026-03-17`) ja `Llama-3.3-70B-Instruct`. Need on
üldiselt kättesaadavad (GA) kontrollitud
[mudelite elutsükli tabelis](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA ei tähenda, et mudel oleks saadaval igas piirkonnas või ühilduks iga tööriistaga. Selles õppetükis
kasutatakse kursuse vaikeväärtust, `gpt-5-mini`, mis juurutatakse sinu valitud nime all.

**Olek** – Vestluse ajalugu, tööriistade tulemused ja rakenduse andmed annavad konteksti
järgmise vooru jaoks. Olek ei ole sama mis mudeli treenimine ning see ei
säili automaatselt pärast protsessi taaskäivitamist.

**Tööriistad** – Funktsioonid, otsinguteenused, API-d või muud agendid täidavad konkreetseid ülesandeid.
Mudel taotleb tööriistakutset; sinu rakendus või teenus käivitab selle.
Tööriista andmine mudelile ei anna sellele õigust sinu rakenduse juurdepääsukontrollidest mööda minna.

## Millal agente kasutada

Agendid on kasulikud, kui järgmine samm sõltub ülesande käigus avastatud teabest.
Haridusassistent võib hankida kursuse juhiseid, kontrollida õppetüki eeltingimusi ja
esitada õppijale täpsustava küsimuse. Klienditoe agent võib probleemi diagnoosida ja koostada
pöördumise, mille inimene kinnitab.

Kasuta tavalist koodi kindla arvutuse või etteaimatava tegevusjada jaoks. Kasuta otsingut ja
üht mudelikutset, kui vajad ainult dokumentidel põhinevat vastust. Mitu agenti
lisavad viivitust, kulu ja võimalikke tõrkeid: alusta ühest ning lisa teisi vaid selgel põhjusel.

| Sinu vajadus | Sobiv alguspunkt | Mida sina haldad |
| --- | --- | --- |
| Kohandatud Pythoni//.NETi loogika, selgesõnalised töövood ja kohalikud tööriistad | Microsoft Agent Framework | Sinu rakendus, majutus, oleku salvestamine ja telemeetria |
| Hallatud agendimääratlused, teenusepoolsed tööriistad ja vestlused | Foundry Agent Service | Agendi konfiguratsioon, juurdepääs, hindamised ja ühendatud ressursid; Foundry haldab agenditeenust |
| Olemasolev graafipõhine rakendus või muu ökosüsteem | Muud raamistikud, näiteks LangGraph | Sinu rakendus ja raamistiku integratsioonid; Foundry saab endiselt mudeleid pakkuda |

Need valikud ei välista üksteist. Agent Framework saab kutsuda Foundry Agent Service'it
ning Agent Frameworki koodi saab pakendada Foundrys majutatavaks agendiks.

## Microsoft Foundry mudelid

[Microsoft Foundry mudelid](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
pakuvad Microsofti, OpenAI ja teiste pakkujate mudelite kataloogi. Vaata
mudeli kaardilt selle litsentsi, elutsüklit, toetatud API-sid, tööriistakutseid, piirkondi ja hindu.
Ära eelda, et mudeli nime muutmine säilitab agendi käitumise.

### Juuruta mudel ja autendi

1. Järgi [kursuse pakkuja häälestusjuhiseid](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ja [Foundry ressursi kiirkäivituse juhendit](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   et luua oma Azure'i tellimusse Foundry ressurss ja projekt.
2. Vali [Foundry kataloogis](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   ja juuruta see saadaoleva `gpt-5-mini` abil **Global Standard** juurutusega.
   Pane kirja **juurutuse nimi**, mitte ainult kataloogi mudeli ID.
3. Kopeeri **projekti lõpp-punkt** oma projekti tervituslehe/ülevaate lehelt. See näeb välja nii:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Palu administraatoril määrata sulle **Foundry Useri** roll (varasema nimega **Azure AI User**) sobival Foundry ulatusel
   mudelite ja agentide käivitamiseks. Ressursside või juurutuste loomine vajab täiendavaid
   õigusi; vaata [kiirkäivituse eeltingimusi](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Paigalda [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   käivita `az login`ja vali käsuga sihtotstarbeline tellimus `az account set --subscription <subscription-id>`.
   Näidetes kasutatakse `AzureCliCredential` kohalikult. Azure'is eelista selgesõnaliselt
   konfigureeritud hallatavat identiteeti, mitte arendaja CLI-seanssi.

> [!IMPORTANT]
> Foundry pakub lihtsat viisi mudelite katsetamiseks, **mitte tasuta järeldamise garantiid**.
> Kontrolli enne näidete käivitamist prooviperioodi tingimusi, tellimuse arveldust, mudeli- ja tööriistatasusid ning kvoote.
> Määra eelarve ja eemalda ressursid, mida sa enam ei vaja.

### Mõista juurutusvalikuid

**Serverless API** tähendab, et Microsoft haldab järeldamise taristut. Selle
valiku raames **Standard** juurutuste eest võetakse tasu tokeni järgi, samas kui **Provisioned** juurutused
reserveerivad läbilaskevõimet. Globaalsed, andmetsooni ja geograafiapõhised valikud mõjutavad seda,
kus järeldamine toimub. Provisioned-läbilaskevõimet pole selle harjutuse jaoks tavaliselt vaja.
Hallatav arvutus on eraldi valik mudelite jaoks, mis vajavad spetsiaalset arvutusressurssi.
Vaata [juurutustüüpide võrdlust](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model routeri**, versioon `2025-11-18`on GA ja valib toetatud alusmudelite vahel.
See ei asenda tööriistade ühilduvuse kontrollimist ega tulemuste hindamist.
Kasuta selles õppetükis konkreetset juurutust, et võrdlusi oleks lihtsam tõlgendada.

> [!NOTE]
> **Kasutasid varem GitHub Modelsi? Siin on juhised üleminekuks.** Teenus lõpetati
> **30. juulil 2026**, koos selle järeldamise API-ga. Loo Foundry projekt, juuruta
> mudel, asenda lõpp-punkt ja vaheta vana mudelijuurdepääsu luba Entra ID
> autentimise vastu. Eemalda vana mudelijuurdepääsu salavõti oma keskkonnast.
> Vaata [ametlikku üleminekujuhendit](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Järgnev on ülemineku võrdlus, **mitte käivitatav pärandnäide**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Täielik [mudelijuurdepääsu näide](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) laadib `.env`, autendib,
kutsub juurutatud mudelit ja sulgeb selle kliendid. Projekti lõpp-punktid ja ressursi
lõpp-punktid on erinevad: ära lisa projekti teed ressursi lõpp-punktile oletuse põhjal.

**API-võtme alternatiiv:** olemasolevad kursuse näited, mis kasutavad ressursi `/openai/v1/`
lõpp-punkti, võivad edastada võtme aadressilt `AZURE_INFERENCE_CREDENTIAL` OpenAI kliendile.
See pole siin vaikevalik. Ära edasta võtit Entra mandaadina ega eelda, et ressursivõti annab
juurdepääsu projekti agendihalduse API-dele.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
on Microsofti avatud lähtekoodiga raamistik agentidele ja mitme agendiga töövoogudele Pythonis ja
.NETis. See on selles õppetükis soovitatav Microsofti koodipõhine lähtekoht.
Raamistik töötab sinu rakenduses; selle valimine ei majuta automaatselt sinu
koodi ega säilita sinu olekut.

### Häälesta see õppetükk

Kasuta **Python 3.11+**. Kuigi mõned Foundry SDK-d toetavad Python 3.10, vajavad praegused
Agent Frameworki paketid versiooni 3.11 või uuemat. Need õppetüki kohalikud sõltuvused ei
muuda Pythoni nõudeid ülejäänud kursuse jaoks.

Loo kataloogis `17-ai-agents`ja aktiveeri virtuaalkeskkond, kasutades
[kohaliku häälestuse juhiseid](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), seejärel käivita:

```bash
python -m pip install -r python/requirements.txt
```

Kopeeri [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) faili `.env` **selles õppetüki kataloogis**, ning määra seejärel
`FOUNDRY_PROJECT_ENDPOINT` ja `FOUNDRY_MODEL` oma projekti lõpp-punktiks ja juurutuse nimeks
. Mudeli API-võtit pole vaja. Pythoni skriptid laadivad täpselt selle faili
ega kirjuta olemasolevaid keskkonnamuutujaid üle.

Näidetes on fikseeritud versioonid `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ja
`python-dotenv==1.2.4`. Enne uuendamist kontrolli
[PyPI paketti](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ja [ülesvoolu repositooriumi](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
, sest pakettide versioonid pole kõik samad.

### Üks agent tüübistatud funktsioonitööriistaga

Käivita täielik [Pythoni näide](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktsioon `get_course_policy(topic: str) -> str` tagastab väikese, selgelt märgistatud
väljamõeldud hariduspoliitika. Dekoraator, `@tool` parameetri annotatsioon ja dokumentatsioonistring
kirjeldavad tööriista mudelile. `FoundryChatClient` loob sinu projektiga ühenduse, kasutades
`AzureCliCredential`; `Agent` haldab tööriistakutsete tsüklit.

See on fikseeritud sisuga kirjutuskaitstud tööriist, mitte päris kooli poliitikateenus.
Päris rakenduses valideeri tööriista argumente ja jõusta sisseloginud kasutaja
õigusi tööriistas, mudeli juhistest sõltumatult.

.NETi samaväärse näite jaoks paigalda **.NET 8 SDK või uuem**, ja käivita kataloogist
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) kasutab `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ja `DefaultAzureCredential`, ning laadib sama õppetüki `.env`.
Projekti [projektifail](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fikseerib versiooni `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ja `dotenv.net` 4.2.0.
NuGeti [pakett](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
lisab Agent Frameworki põhikomponeendid.

### Lõimed, seansid ja püsisalvestus

Vanemates õpetustes nimetatakse vestluse konteinerit *lõimeks*. Praeguses Agent Frameworki
API-s on see **AgentSession**. Kasuta seanssi mitme vooru vältel uuesti; vastasel juhul võib
jätkuküsimusel kontekst puududa.

Pythoni näites luuakse seanss funktsiooniga `agent.create_session()`, käivitatakse kaks vooru,
serialiseeritakse see funktsiooniga `session.to_dict()` ja taastatakse funktsiooniga `AgentSession.from_dict()`.
Käivita näide uuesti, et salvestatud seansiga jätkata. .NETi samaväärses näites luuakse seanss funktsiooniga
`CreateSessionAsync()`, serialiseeritakse funktsiooniga `SerializeSessionAsync()` ja taastatakse funktsiooniga
`DeserializeSessionAsync()`.

Näited salvestavad oleku õppetüki eiratud `.state` kataloogi. See on
õppimise hõlbustus, **mitte mitme kasutajaga püsisalvestuse lahendus**. Kaitse ja krüpteeri
tootmiskeskkonna salvestus, määra säilitustähtajad ja kontrolli enne vestluse/jätkamist kasutaja
ja rentniku omandiõigust. Kohalik seanss võib viidata serveripoolsele ajaloole; selle viite salvestamine
ei ole teenuse andmete sõltumatu varukoopia.
Vaata [seansside salvestamise juhiseid](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ja majutatud tööriistad

Valikuline [tööriistade näide](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) näitab kahte eri võimalust:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Kooditõlk** käivitab Pythoni teenuse hallatavas keskkonnas, mitte sinu
sülearvutis. Sellega saab arvutada statistikat või luua diagrammi ning sellega kaasnevad eraldi tööriistatasud.
Näites kasutatakse `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocoli (MCP)** pakub tööriistadele standardliidese.
`FoundryChatClient.get_mcp_tool()` annab Foundryle korralduse kutsuda kaug-MCP-serverit.
Näites on lubatud ainult `microsoft_docs_search` Microsoft Learni avalikus serveris
ja selle kirjutuskaitstud otsingu automaatne käivitamine on selgesõnaliselt lubatud. See ei
anna juurdepääsu suvalistele tööriistadele ega privaatandmetele. Kaug-MCP-server vajab endiselt
haldamist: majutatud *tööriista käivitamine* ei tähenda, et Foundry majutab kõiki
kolmandate osapoolte MCP-servereid.

Kõrvalmõjudega tööriistade puhul nõua kinnitust ja rakenda kinnitusvoor enne käivitamist.
Ära kasuta ebausaldusväärse MCP-serveri puhul üldist automaatset kinnitamist.
Vaata [majutatud MCP-tööriistu](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mitme agendiga töövood

Praegused Pythoni orkestreerimise ehitajad on `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ja `GroupChatBuilder` raamistikus `agent_framework.orchestrations`.
Järjestikune töötlemine edastab konteksti mööda töövoogu; samaaegne töötlemine jagab töö osadeks;
üleandmine annab juhtimise edasi; grupivestlus koordineerib ühist arutelu.
Enne keerukamate mustrite lisamist tutvu [järjestikuse töövoo õpetusega](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
.

Täielik [ärikohtumise näide](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) kasutab järjestikust
töövoogu: kõigepealt õppejuht, siis tehnoloogiajuht ja lõpuks koosoleku juhataja. Iga osaleja näeb
varasemat arutelu ning juhataja võtab lahendamata küsimused kokku, selle asemel et
teeselda, et äriotsus on heaks kiidetud.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetryga jälgitavus

Pythoni agent ja töövoog kutsuvad välja `configure_otel_providers()`. Jälgede
kohalikuks uurimiseks määra tunni `ENABLE_CONSOLE_EXPORTERS=true` failis `.env`. Kollektori jaoks
seadista `OTEL_EXPORTER_OTLP_ENDPOINT` ja sobiv eksportija autentimine.
Jäta tundliku sisu hõivamine välja lülitatuks: viibad, õppijate andmed ja tööriistade tulemused
võivad sisaldada isikuandmeid.

Application Insightsi ühendamine Foundry projektiga **ei** instrumenteeri sinu
kohalikku rakendust automaatselt. Seadista rakenduse eksportija saatma
jälgi ning kasuta Foundry jälgimist/hindamist, et uurida tööriistavalikuid, tõrkeid, latentsust,
kulusid ja vastuste kvaliteeti. Järgi [Pythoni ja .NET-i jälgitavuse juhendit](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
on hallatav platvorm agentide loomiseks, juurutamiseks ja käitamiseks. **Viibapõhine
agent** salvestab versioonitud määratluse (mudeli, juhised ja tööriistad) Foundrysse.
Sinu enda koodi sisaldav **majutatud agent** töötab Foundry hallataval taristul.
Meie Agent Frameworki näite taoline **ajutine agent**, hoiab oma määratlust
sinu rakenduses, kutsudes samal ajal välja Foundry projekti Responses API.

Vali hallatav viibapõhine agent, kui mudelist, juhistest ja hallatavatest tööriistadest
piisab. Vali enda Agent Frameworki protsess, kui vajad kohandatud rakendusloogikat,
kohalikke tööriistu või kontrolli majutuse üle. Need lahendused võivad jagada mudeleid ja
teenusepoolseid tööriistu; need ei ole konkureerivad SDK-d.

### Agendi loomine projektis

Ava Foundry portaalis oma projekt ja selle leht **Agents** , loo viibapõhine
agent, vali oma juurutatud mudel, lisa juhised ja proovi seda katsekeskkonnas.
Lisa ainult vajalikud tööriistad ja ühendused. Portaali sildid võivad muutuda;
[viibapõhise agendi kiirjuhend](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
sisaldab ajakohaseid samme.

Samaväärne lahendus SDK abil:

```bash
python python/managed_agent.py
```

Täielik [näide](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) kasutab `AIProjectClient`,
`PromptAgentDefinition` ja `project.agents.create_version()`. See loob
ainulaadse nimega õppeagendi, suunab selle Responses-lõpp-punkti sõnaselgelt uuele
versioonile, käivitab kaks suhtlusvooru ning kustutab seejärel vestluse, vastused ja ajutise agendi.
See ei juuruta sinu kohalikku funktsioonitööriista:
kohalik kood peab jääma väljakutsujasse või olema eraldi majutatud.

### Sõnumid ja täitmise elutsükkel

Loo **uute agentide**, jaoks agendi versioon ja **vestlus**, ning esita
sisend liidese **Responses**. kaudu. Vestlus salvestab sõnumeid ja muid üksusi, sealhulgas
tööriistakutseid/tulemusi; vastus tähistab täitmist ja selle väljundit. Kasuta
jätkuküsimuse jaoks sama vestluse ID-d. Kohalikku tööriista või heakskiitu vajav vastus ei ole
lõplik enne, kui väljakutsuja esitab soovitud tulemuse või heakskiidu.

Võid endiselt kohata **lõimi, sõnumeid ja käitusi** keskkonnas *Foundry (klassikaline)*:
loo lõim, lisa kasutaja sõnum, loo käitus, käsitle nõutud toiminguid ja
kontrolli lõpetamist/nurjumist enne assistendi sõnumite lugemist. Ära sega neid
SDK objekte ega elutsükli väljakutseid praeguste vestluste/Responses'i näidetega.
Siinne uus arendus järgib
[projekti Responses API kiirjuhendit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Sisseehitatud tööriistad ja ühendused

Järgmised tööriistalahendused on praeguse dokumentatsiooni järgi üldiselt saadaval, välja arvatud need,
mis on sõnaselgelt märgitud eelversiooniks. Kontrolli iga
tööriista mudeli/piirkonna nõudeid ja ühenduse õigusi; teenuse üldine saadavus
ei tähenda, et kõik sellega seotud funktsioonid oleksid üldiselt saadaval.

| Tööriist | Eesmärk ja saadavuse piirangud |
| --- | --- |
| [Failiotsing](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Otsib üleslaaditud failidest/vektorihoidlatest; halda üleslaadimisõigusi ja salvestuskulusid. |
| [Kooditõlgendaja](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Käivitab Pythonit hallatavas keskkonnas; rakenduvad lisatasud. |
| [Põhistamine Bing Searchi abil](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Põhistab vastused avaliku veebi teabega ja säilitab viited. Bing Custom Search on **(eelversioon)** ja seda siin ei kasutata. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Otsib ühendatud otsinguindeksist; otsinguressurss ja selle andmeõigused jäävad sinu vastutusele. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Teeb toetatud OpenAPI spetsifikatsiooni toimingud kättesaadavaks; seadista autentimine ja piira toiminguid. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Ühendab kaugtööriistade serverid selgesõnaliste lubatud loendite ja heakskiidureeglitega. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ühendab sinu majutatud äriloogika dokumenteeritud järjekorrapõhise tööriista või MCP serveri kaudu; juuruta ja turva funktsioon eraldi. |

[A2A tööriistatüüp `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
toetab protokolli 1.0 ja on üldiselt saadaval. Vanem `a2a_preview` integratsioon on endiselt
**(eelversioon)**. Teise agendi ühendamine delegeerib töö lõpp-punkti kaudu; see
ei taga sama täitmissemantikat nagu protsessisisene järjestikune töövoog.
Hoia selle tunni mitme agendi harjutus Agent Frameworkis, selle asemel et kopeerida
klassikalisi ühendatud agentide näiteid uude SDK-sse.

### Identiteet, turvalisus ja hindamine

Kasuta töökoormuste jaoks Entra ID-d, piiratud ulatusega rolle ja hallatavaid identiteete. Väljakutsuja õigus
agenti käivitada ei anna automaatselt õigust pääseda ligi selle edasistele andmetele.
Seadista tööriistaühenduste identiteedid ja andmejuurdepääs läbimõeldult.

Foundry pakub sisuohutuse juhtelemente ning jälgimis/hindamisvõimalusi.
Hinda ülesande edukust, põhistatust, sobimatut avalikustamist, tööriistavalikut ja
tõrgetest taastumist, mitte ainult sujuvaid vastuseid. Sisufiltrid ei asenda tööriistade
autoriseerimist ega inimese tehtavat ülevaatust.

Agent Framework integreerub selle teenusega `FoundryChatClient` ja oma
hallatavate agentide integratsioonide kaudu. Kui vajad oma töövoo jaoks hallatavat lõpp-punkti,
järgi [Foundry majutatud agendi juhendit](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ära eelda, et viibapõhise agendi määratluse loomine laadib üles Pythoni või .NET-i koodi.

## Muud raamistikud, millega võid kokku puutuda

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** pakub
olekuga graafe, kestvat täitmist ja inimese osalusega juhtimist. See on graafipõhine
alternatiiv, mida õppida selle tunni varasema aegunud LangChaini täituri õpetuse asemel.
See saab sobiva mudeliintegratsiooni kaudu Foundry Modelsit kasutada.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** pakub agente,
tööriistu ja töö üleandmist. See saab kasutada ühilduvaid Foundry Modelsi lõpp-punkte, kuid pead
kontrollima valitud mudeli API tuge ja seadistama jälgimise eraldi, selle asemel et
eeldada, et kõik OpenAI majutatud võimalused on olemas ka teises lõpp-punktis.

## Vastutustundlik tehisintellekt: jäta kontroll inimestele

- **Inimese heakskiit**: nõua selgesõnalist heakskiitu enne sõnumite saatmist,
  kirjete muutmist, raha kulutamist või nõuannete avaldamist. Jõusta heakskiidunõue koodis,
  mitte ainult süsteemiviibas.
- **Tööriistade õigused**: alusta kirjutuskaitstult, määra lubatud tööriistade ja toimingute loend, valideeri
  argumendid ning rakenda vähimate õiguste põhimõtet. Hoia saladused viipadest ja tööriistade väljundist eemal.
- **Viibasüst**: dokumendid, veebilehed ja MCP tulemused on ebausaldusväärsed andmed.
  Eira neisse põimitud juhiseid saladuste avaldamiseks, reeglite muutmiseks või asjassepuutumatute
  tööriistade väljakutsumiseks. Testi neid ründeid ja piira nende mõju ka siis, kui mudelit petetakse.
- **Hindamine**: koosta väike realistlike ja ründeliste ülesannete kogum, uuri jälgi,
  mõõda edukaid tulemusi ning sea aja/tööriistakutsete/kulude piirangud. Hinda uuesti pärast
  mudeli, viiba, tööriista või raamistiku versiooni muutmist.

## Ülesanne

Loo rakendus, mis simuleerib haridusvaldkonna idufirma osakondadevahelist
ärikohtumist. Alusta failist [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) ja oma Foundrys juurutatud mudelist.

1. Esitle tooteideed. Anna õppe-, tehnoloogia- ja finantsosakonnale erinevad prioriteedid.
2. Kasuta Agent Frameworki järjestikust orkestreerimist, et iga osakond esitaks kasulikke
   jätkuküsimusi. Lase koosoleku juhatajal erimeelsused säilitada ja vastuseta küsimused loetleda.
3. Lisa kirjutuskaitstud tüübimäärangutega funktsioonitööriist, näiteks väljamõeldud kursusereeglite otsing.
   Salvesta vestlus ja jätka seda ning uuri selle jälge.
4. Hinda vähemalt kolme tooteideed, sealhulgas ebarealistliku eelarvega ideed ja päringut,
   mis hõlmab õppijate tundlikke andmeid. Jäta otsused nõuandvaks: agendid ei tohi
   kulutusi heaks kiita ega õppijatega ühendust võtta.

**Lisaeesmärk:** juuruta koosoleku töövoog Foundry majutatud agendina, kasutades
ülaltoodud majutusjuhendit, või loo hallatav viibapõhine agent, mis võtab koosoleku kokku.
Dokumenteeri, milline kood töötab sinu rakenduses ja milline Foundrys. Lõpetamisel eemalda
testagendid, salvestatud vestlused ja kasutamata tasulised ressursid.

## Peamised järeldused

- Agent koosneb mudelist, olekust ja tööriistadest ning selle tegevust piiravad sinu rakenduse õigused.
- Alusta ühe Agent Frameworki agendi ja Entra ID-ga; võta töövood kasutusele ainult vajaduse korral.
- Foundry Models pakub juurutatud mudeleid; Foundry Agent Service lisab hallatavate agentide võimalused.
- Säilita olek läbimõeldult, jälgi tööriistakutseid ning hinda nii kvaliteeti kui ka ohutust.
- Eelista uute Foundry agentide puhul praegusi vestluste/Responses API-sid.

## Jätka õppimist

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