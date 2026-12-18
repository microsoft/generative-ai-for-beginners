[![AI-agentide õppevideo (salvestatud enne 2026. aasta detsembri uuendust)](../../../translated_images/et/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI-agentide loomine

## Sissejuhatus

AI-agendid ühendavad keelemudeli tööriistade ja vestluse olekuga. Selle asemel et ainult
soovitada, mida teha, saab agent valida saadaoleva tööriista, uurida selle tulemust ja
otsustada, mida järgmisena teha. Sina, arendaja, määrad, milliseid toiminguid see teha võib.

See õppetund käsitleb kolme üksteist täiendavat ehitusplokki Microsofti platvormil:

- **Microsoft Agent Framework**: agentide kirjutamiseks ja orkestreerimiseks Pythonis või .NET-is.
- **Foundry Agent Service**: hallatud teenuse kasutamiseks agentide määratluste, vestluste ja tööriistade jaoks.
- **Microsoft Foundry Models**: mudelite avastamiseks ja juurutamiseks, mida sinu agendid kasutavad.

Algne video tutvustab varasemaid raamistikke. Järgi alltoodud näiteid
praeguse teostuse jaoks. Toodete ja pakettide teave kontrolliti **4. detsembril 2026**.

## Õpieesmärgid

Pärast seda õppetundi oskad:

- Selgitada agendi määratlust **LLM + olek + tööriistad** .
- Luua Agent Frameworki agendi tüübistatud funktsioonitööriista ja Microsoft Entra ID autentimisega.
- Säilitada vestluse olekut ja koordineerida mitut agenti.
- Valida, kas käitada enda agendirakendust või kasutada Foundry Agent Service'i.
- Hinnata agendi käitumist ning kaitsta tööriistu õiguste ja inimese heakskiiduga.

## Mis on AI-agendid?

**AI-agendid võimaldavad suurtel keelemudelitel (LLM-idel) ülesandeid täita, andes neile juurdepääsu
olekule ja tööriistadele.**

![Agent ühendab keelemudeli, vestluse oleku ja tööriistad, et kasutaja päringule tegutsedes vastata.](../../../translated_images/et/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Suur keelemudel** – Mudel tõlgendab päringut ja pakub välja järgmise toimingu.
Foundry kataloogi näidete hulka kuuluvad `gpt-5-mini` (versioon `2025-08-07`),
`gpt-5.4-mini` (versioon `2026-03-17`) ja `Llama-3.3-70B-Instruct`. Need on
üldiselt kättesaadavad ((GA)) kontrollitud
[mudelite elutsükli tabelis](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA ei tähenda, et mudel oleks saadaval igas piirkonnas või ühilduks iga tööriistaga. Selles õppetunnis
kasutatakse kursuse vaikemudelit, `gpt-5-mini`, mis juurutatakse sinu valitud nime all.

**Olek** – Vestluse ajalugu, tööriistade tulemused ja rakenduse andmed annavad järgmise vooru jaoks
konteksti. Olek ei ole sama mis mudeli treenimine ning see ei
säili automaatselt pärast protsessi taaskäivitamist.

**Tööriistad** – Funktsioonid, otsinguteenused, API-d või muud agendid täidavad konkreetseid ülesandeid.
Mudel taotleb tööriistakutset; sinu rakendus või teenus täidab selle.
Tööriista andmine mudelile ei anna sellele õigust sinu rakenduse juurdepääsukontrollidest mööda minna.

## Millal agente kasutada

Agendid on kasulikud siis, kui järgmine samm sõltub ülesande käigus avastatud teabest.
Haridusassistent võib otsida kursuse juhiseid, kontrollida tunni eeltingimusi ja
esitada õppijale täpsustava küsimuse. Tugiagent võib probleemi diagnoosida ja koostada
pileti, mille inimene peab heaks kiitma.

Kasuta tavalist koodi kindla arvutuse või ennustatava toimingujada jaoks. Kasuta otsingut ja
ühte mudelikutset, kui vajad ainult dokumentidele tuginevat vastust. Mitu agenti
suurendavad latentsust, kulu ja tõrkevõimalusi: alusta ühest ja lisa teisi ainult selgel põhjusel.

| Sinu vajadus | Sobiv lähtekoht | Mida haldad |
| --- | --- | --- |
| Kohandatud Python/.NET-i loogika, selgesõnalised töövood ja kohalikud tööriistad | Microsoft Agent Framework | Sinu rakendus, majutus, oleku salvestamine ja telemeetria |
| Hallatud agendimääratlused, teenusepoolsed tööriistad ja vestlused | Foundry Agent Service | Agendi konfiguratsioon, juurdepääs, hindamised ja ühendatud ressursid; Foundry haldab agenditeenust |
| Olemasolev graafipõhine rakendus või muu ökosüsteem | Muud raamistikud, näiteks LangGraph | Sinu rakendus ja raamistiku integratsioonid; Foundry saab endiselt mudeleid pakkuda |

Need võimalused ei välista üksteist. Agent Framework saab kutsuda Foundry Agent Service'i
ning Agent Frameworki koodi saab pakendada Foundry majutatud agendiks.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
pakub Microsofti, OpenAI ja teiste pakkujate mudelite kataloogi. Uuri
mudeli kaardilt selle litsentsi, elutsüklit, toetatud API-sid, tööriistakutseid, piirkondi ja hindu.
Ära eelda, et mudeli nime muutmine säilitab agendi käitumise.

### Juuruta mudel ja autendi

1. Järgi [kursuse pakkuja häälestusjuhiseid](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   ja [Foundry ressursi kiirkäivitust](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Foundry ressursi ja projekti loomiseks oma Azure'i tellimuses.
2. Vali [Foundry kataloogis](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   ja juuruta see, kasutades saadaolevat `gpt-5-mini` juurutustüüpi **Global Standard** .
   Jäta meelde **juurutuse nimi,**, mitte ainult kataloogis oleva mudeli ID.
3. Kopeeri **projekti lõpp-punkt** oma projekti tervitus-/ülevaatelehelt. See näeb välja nagu
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Palu administraatoril määrata sulle **Foundry Useri** roll ((varem **Azure AI User)**) sobivas Foundry ulatuses,
   et saaksid mudeleid ja agente kasutada. Ressursside või juurutuste loomine nõuab lisalube; vaata
   kiirkäivituse eeltingimusi [.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installi [Azure CLI,](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   käivita `az login`ja vali käsuga soovitud tellimus `az account set --subscription <subscription-id>`.
   . Näited kasutavad `AzureCliCredential` kohapeal. Azure'is eelista teadlikult
   konfigureeritud hallatavat identiteeti, mitte arendaja CLI-seanssi.

> [!IMPORTANT]
> Foundry abil on mudeleid lihtne katsetada, kuid see ei tähenda, et **järelduste tegemine oleks tasuta**.
> . Enne näidete käivitamist kontrolli prooviperioodi tingimusi, tellimuse arveldust, mudeli- ja tööriistatasusid ning kvoote.
> Määra eelarve ja eemalda ressursid, mida enam ei vaja.

### Juurutuse valikute mõistmine

**Serverless API** tähendab, et Microsoft haldab järeldustaristut. Selle
valiku puhul **Standard** juurutuste eest tasutakse tokeni kaupa, samas kui **Provisioned** juurutused
reserveerivad läbilaskevõime. Globaalsed, andmetsooni ja geograafiapõhised valikud mõjutavad seda,
kus järeldusi töödeldakse. Selle harjutuse jaoks pole ette nähtud võimsust tavaliselt vaja.
Hallatud arvutus on eraldi valik mudelitele, mis vajavad spetsiaalset arvutusvõimsust.
Vaata [juurutustüüpide võrdlust](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model routeri**, versioon `2025-11-18`on GA ning valib toetatud aluseks olevate
mudelite seast. See ei asenda tööriistade ühilduvuse kontrollimist ega tulemuste hindamist.
Kasuta selles õppetunnis kindlat juurutust, et võrdlusi oleks lihtsam tõlgendada.

> [!NOTE]
> **Kasutasid varem GitHub Modelsi? Siit saad teada, kuidas üle minna.** Teenus lõpetati
> **30. juulil 2026,**, sealhulgas selle järelduste API. Loo Foundry projekt, juuruta
> mudel, asenda lõpp-punkt ja asenda vana mudelijuurdepääsu luba Entra ID autentimisega.
> Eemalda vana mudelijuurdepääsu saladus oma keskkonnast.
> Vaata [ametlikku migreerimisjuhendit](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Järgnev on migreerimise võrdlus, **mitte käivitatav pärandnäide**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Täielik [mudelijuurdepääsu näide](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) laadib `.env`, autendib,
kutsub juurutatud mudelit ja sulgeb selle kliendid. Projekti lõpp-punktid ja ressursi
lõpp-punktid on erinevad: ära lisa projekti teed ressursi lõpp-punktile oletuse põhjal.

**API-võtme alternatiiv:** olemasolevates kursuse näidetes võidakse ressursi `/openai/v1/`
lõpp-punktile anda võti, mis pärineb muutujast `AZURE_INFERENCE_CREDENTIAL` , OpenAI kliendile.
See pole siin vaikimisi kasutatav meetod. Ära edasta võtit Entra mandaadina ega eelda, et
ressursivõti annab juurdepääsu projekti agendihalduse API-dele.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
on Microsofti avatud lähtekoodiga raamistik agentide ja mitme agendi töövoogude jaoks Pythonis ja
.NET-is. See on selle õppetunni jaoks soovitatav Microsofti koodikeskne lähtekoht.
Raamistik töötab sinu rakenduses; selle valimine ei majuta automaatselt sinu
koodi ega salvesta sinu olekut.

### Selle õppetunni häälestamine

Kasuta **Python 3.14.11** uue keskkonna jaoks; **Python 3.12** on kursuse minimaalne versioon.
Hoia selle õppetunni fikseeritud Agent Frameworki paketid eraldi virtuaal-
keskkonnas, ära sega neid kursuse juurkausta sõltuvustega.

Kaustast `17-ai-agents`loo ja aktiveeri virtuaalkeskkond, järgides
[kohaliku seadistuse juhiseid](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), seejärel käivita:

```bash
python -m pip install -r python/requirements.txt
```

Kopeeri [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) faili `.env` **sellesse õppetunni kataloogi**, ja määra seejärel
`FOUNDRY_PROJECT_ENDPOINT` ning `FOUNDRY_MODEL` oma projekti lõpp-punktiks ja juurutuse
nimeks. Mudeli API-võtit pole vaja. Pythoni skriptid laadivad just selle faili,
olemasolevaid keskkonnamuutujaid üle kirjutamata.

Näidetes on fikseeritud versioonid `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` ja
`python-dotenv==1.2.4`. Kontrolli
[PyPI paketti](https://pypi.org/project/agent-framework-foundry/1.16.2/)
ja [ülesvooluhoidlat](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
enne uuendamist: pakettide versioonid ei ole kõik ühesugused.

### Üks agent tüübistatud funktsioonitööriistaga

Käivita täielik [Pythoni näide](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktsioon `get_course_policy(topic: str) -> str` tagastab väikese, selgelt märgistatud
väljamõeldud hariduspoliitika. Dekoraator, parameetri annotatsioon ja dokumentatsioonistring `@tool` kirjeldavad tööriista mudelile.
loob ühenduse sinu projektiga, kasutades `FoundryChatClient` .
`AzureCliCredential`; `Agent` haldab tööriistakutse tsüklit.

See on kirjutuskaitstud tööriist fikseeritud sisuga, mitte kooli tegeliku poliitika teenus.
Päris rakenduses valideeri tööriista argumendid ja jõusta sisselogitud kasutaja
õigused tööriista sees, mudeli juhistest sõltumatult.

.NET-i samaväärse näite jaoks installi **.NET 8 SDK või uuem**, ja käivita seejärel asukohast
`17-ai-agents`:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) kasutab `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` ja `DefaultAzureCredential`ning laadib sama õppetunni `.env`.
faili. Projektifail [fikseerib versiooni](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) , `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 ja `dotenv.net` 4.2.0.
. [NuGeti pakett](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
toob sisse Agent Frameworki põhikomponendist sõltuvused.

### Lõimed, seansid ja püsisalvestus

Vanemates õpetustes nimetatakse vestluskonteinerit *lõimeks.*. Praeguses Agent
Frameworki API-s on selleks **AgentSession**. . Kasuta seanssi korduvate voorude jaoks; muidu võib
jätkuküsimusel kontekst puududa.

Pythoni näide loob seansi funktsiooniga `agent.create_session()`, käivitab kaks vooru,
serialiseerib selle funktsiooniga `session.to_dict()` ja taastab funktsiooniga `AgentSession.from_dict()`.
. Käivita see uuesti, et salvestatud seanssi jätkata. .NET-i samaväärne näide loob seansi funktsiooniga
`CreateSessionAsync()`, serialiseerib selle funktsiooniga `SerializeSessionAsync()` ja taastab funktsiooniga
`DeserializeSessionAsync()`.

. Näited salvestavad oleku õppetunni ignoreeritavasse `.state` kataloogi. See on
õppeotstarbeline mugavus, **mitte mitme kasutajaga püsisalvestuse lahendus**. . Kaitse ja krüpti
tootmiskeskkonna salvestus, määra säilitustähtajad ning kontrolli kasutaja/rentniku kuuluvust enne
vestluse jätkamist. Kohalik seanss võib viidata serveripoolsele ajaloole; selle viite salvestamine
ei ole teenuse andmete sõltumatu varukoopia.
Vaata [seansi salvestamise juhiseid](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP ja majutatud tööriistad

Valikuline [tööriistade näide](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) tutvustab kaht eri võimalust:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Kooditõlk** käivitab Pythoni teenuse hallatavas keskkonnas, mitte sinu
sülearvutis. Sellega saab arvutada statistikat või luua diagrammi ning selle kasutamise eest võetakse eraldi tasu.
Näide kasutab `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocoli ((MCP))** , mis pakub tööriistadele standardliidest.
`FoundryChatClient.get_mcp_tool()` annab Foundryle juhise kutsuda kaug-MCP-serverit.
Näide lubab ainult `microsoft_docs_search` avalikus Microsoft Learni serveris
ning lubab sõnaselgelt selle kirjutuskaitstud otsingu automaatse käivitamise. See ei
anna juurdepääsu suvalistele tööriistadele ega privaatandmetele. Kaug-MCP-server vajab siiski
haldurit: majutatud *tööriista käitamine* ei tähenda, et Foundry majutaks iga
kolmanda osapoole MCP-serverit.

Kõrvalmõjudega tööriistade puhul nõua heakskiitu ja rakenda heakskiiduvoor enne
käivitamist. Ära kasuta ebausaldusväärse MCP-serveri puhul kõikehõlmavat automaatset heakskiitu.
Vaata [majutatud MCP-tööriistu](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mitme agendi töövood

Praegused Pythoni orkestreerimisloojad on `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` ja `GroupChatBuilder` paketis `agent_framework.orchestrations`.
Järjestikune töötlemine edastab konteksti mööda töövoogu edasi; samaaegne töötlemine jagab töö osadeks;
üleandmine kannab juhtimise edasi; grupivestlus koordineerib ühist arutelu.
Vaata [järjestikuse töövoo õpetust](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
enne keerukamate mustrite lisamist.

Täielikus [ärikohtumise näites](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) kasutatakse järjestikust
töövoogu: esmalt õppejuht, seejärel tehnoloogiajuht ja lõpuks koosoleku juhataja. Iga osaleja näeb
varasemat arutelu ning juhataja võtab kokku lahendamata küsimused, mitte ei
teeskle, nagu oleks äriotsus heaks kiidetud.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry jälgitavus

Pythoni agent ja töövoog kutsuvad `configure_otel_providers()`. Jälgede vaatamiseks
lokaalselt määra `ENABLE_CONSOLE_EXPORTERS=true` õppetunnis `.env`. Koguja kasutamiseks
seadista `OTEL_EXPORTER_OTLP_ENDPOINT` ja sobiv eksportija autentimine.
Ära luba tundliku sisu hõivamist: viibad, õppijate andmed ja tööriistade tulemused
võivad sisaldada isikuandmeid.

Application Insightsi ühendamine Foundry projektiga **ei** instrumenteeri sinu
kohalikku rakendust automaatselt. Seadista rakenduse eksportija saatma
jäljed ja kasuta Foundry jälgede/hindamist tööriistavalikute, tõrgete, latentsuse,
kulu ja vastuste kvaliteedi uurimiseks. Vaata [Pythoni ja .NET-i jälgitavuse juhendit](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
on hallatud platvorm agentide loomiseks, juurutamiseks ja käitamiseks. **Viiba
agent** salvestab versioonitud määratluse ((mudel, juhised ja tööriistad)) Foundry keskkonnas.
A **majutatud agent** pakendab sinu koodi käitamiseks Foundry hallatavas taristus.
Ajutine **agent**, nagu meie Agent Frameworki näites, hoiab oma määratlust
sinu rakenduses, kasutades samal ajal Foundry projekti Responses API-t.

Vali hallatud viibaagent, kui mudelist, juhistest ja hallatud tööriistadest
piisab. Vali oma Agent Frameworki protsess, kui vajad kohandatud rakendusloogikat,
lokaalseid tööriistu või kontrolli majutuse üle. Need lahendused saavad kasutada samu mudeleid ja
teenusepoolseid tööriistu; need ei ole omavahel konkureerivad SDK-d.

### Loo projektis agent

Ava Foundry portaalis oma projekt ja selle **Agentide** leht, loo viiba
agent, vali oma juurutus, lisa juhised ja proovi seda mänguväljakul.
Lisa ainult vajalikud tööriistad ja ühendused. Portaali sildid võivad muutuda;
[viibaagendi kiirjuhend](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
sisaldab ajakohaseid juhiseid.

SDK vaste:

```bash
python python/managed_agent.py
```

Täielik [näide](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) kasutab `AIProjectClient`,
`PromptAgentDefinition` ja `project.agents.create_version()`. See loob
unikaalse nimega õppeagendi, suunab selle Responsesi lõpp-punkti selgesõnaliselt uuele
versioonile, käitab kaht vooru ning kustutab seejärel vestluse, vastused ja ajutise agendi.
See ei juuruta sinu lokaalset funktsioonitööriista:
lokaalne kood peab jääma kutsujasse või olema eraldi majutatud.

### Sõnumid ja käituse elutsükkel

Uute **agentide**, jaoks loo agendi versioon, vestlus **ja**, esita
sisend, kasutades **Responsesit**. Vestlus salvestab sõnumeid ja muid elemente, sealhulgas
tööriistakutseid/ja tulemusi; vastus tähistab käitust ja selle väljundit. Järelpäringute jaoks kasuta sama
vestluse ID-d. Vastus, mis vajab kohalikku tööriista või kinnitust, pole
lõpetatud enne, kui kutsuja annab nõutud tulemuse või kinnituse.

Võid endiselt kohata **lõimi, sõnumeid ja käivitusi** Foundry *classicus ((klassikalises Foundrys))*:
loo lõim, lisa kasutaja sõnum, loo käivitus, käsitle nõutavaid toiminguid ja
kontrolli, kas see lõpetati või/ebaõnnestus, enne kui loed assistendi sõnumeid. Ära sega neid
SDK objekte ega elutsükli kutseid praeguste vestluste/ja Responsesi näidetega.
Uue arenduse puhul järgi siin
[projekti Responses API kiirjuhendit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Sisseehitatud tööriistad ja ühendused

Järgmised tööriistad on praeguses dokumentatsioonis üldiselt saadaval (GA), välja arvatud juhul, kui need on selgesõnaliselt
eelversiooniks märgitud. Kontrolli iga
tööriista mudeli- ja/piirkonnanõudeid ning ühenduse õigusi; teenuse üldine saadavus
ei tähenda, et iga seotud funktsioon oleks üldiselt saadaval.

| Tööriist | Eesmärk ja saadavuse piirang |
| --- | --- |
| [Failiotsing](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Otsi üles laaditud failidest/vektorihoidlate kaudu; halda üleslaadimisõigusi ja salvestuskulusid. |
| [Kooditõlgendaja](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Käivita Pythonit hallatud keskkonnas; rakenduvad lisatasud. |
| [Bing Searchi põhjal allikatega põhjendamine](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Põhjenda vastuseid avaliku veebiteabega ja säilita viited. Bing Custom Search on **(eelversioon)** ja seda siin ei kasutata. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Otsi ühendatud otsinguindeksist; otsinguressurss ja selle andmete õigused jäävad sinu vastutusele. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Tee toimingud kättesaadavaks toetatud OpenAPI spetsifikatsiooni kaudu; seadista autentimine ja piira toiminguid. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Ühenda kaugserveris töötavad tööriistad selgesõnaliste lubatud loendite ja kinnituseeskirjadega. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ühenda majutatud äriloogika dokumenteeritud järjekorrapõhise tööriista või MCP-serveri kaudu; juuruta ja turva funktsioon eraldi. |

[A2A tööriistatüüp `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
toetab protokolli 1.0 ja on üldiselt saadaval. Vanem `a2a_preview` integratsioon on
**(eelversioon)**. Teise agendi ühendamine delegeerib töö lõpp-punkti kaudu; see
ei paku samu käituse semantikaid nagu protsessisisene järjestikune töövoog.
Hoia selle õppetunni mitme agendi harjutus Agent Frameworkis, selle asemel et kopeerida
klassikalisi ühendatud agentide näiteid uude SDK-sse.

### Identiteet, turvalisus ja hindamine

Kasuta töökoormuste jaoks Entra ID-d, piiratud õigustega rolle ja hallatud identiteete. Kutsuja õigus
agenti käivitada ei anna automaatselt õigust pääseda juurde selle järgneva etapi andmetele.
Seadista tööriistaühenduste identiteedid ja juurdepääs andmetele sihipäraselt.

Foundry pakub sisuturbe juhtelemente ning jälgede/hindamise võimalusi.
Hinda ülesande täitmist, põhjendatust, sobimatu teabe avaldamist, tööriistavalikut ja
tõrgetest taastumist, mitte ainult ladusaid vastuseid. Sisufiltrid ei asenda tööriistade
autoriseerimist ega inimlikku ülevaatust.

Agent Framework integreerub selle teenusega `FoundryChatClient` ja selle
hallatud agentide integratsioonide kaudu. Kui vajad oma töövoo jaoks hallatud lõpp-punkti,
järgi [Foundry majutatud agendi juhendit](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
ära eelda, et viibaagendi määratluse loomine laadib üles Pythoni või .NET-i koodi.

## Muud raamistikud, millega võid kokku puutuda

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** pakub
olekupõhiseid graafe, püsivat käivitust ja inimese sekkumise võimalust. See on graafipõhine
alternatiiv, mida õppida selle õppetunni varasema pärand-LangChaini täitja õpetuse asemel.
See saab sobiva mudeliintegratsiooni kaudu kasutada Foundry Modelsi.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** pakub agente,
tööriistu ja üleandmisi. See saab kasutada ühilduvaid Foundry Modelsi lõpp-punkte, kuid pead
kontrollima valitud mudeli API tuge ja seadistama jälgitavuse eraldi, selle asemel et
eeldada, et kõik OpenAI majutatud võimalused on saadaval ka teises lõpp-punktis.

## Vastutustundlik tehisintellekt: jäta inimesed kontrolli juurde

- **Inimese kinnitused**: nõuavad selgesõnalist kinnitust enne sõnumite saatmist,
  andmete muutmist, raha kulutamist või soovituste avaldamist. Rakenda kinnitus koodis,
  mitte ainult süsteemiviibas.
- **Tööriistade õigused**: alusta kirjutuskaitstud juurdepääsust, luba tööriistu ja toiminguid loendiga ning valideeri
  argumendid ja järgi vähimate õiguste põhimõtet. Hoia saladused viipadest ja tööriistade väljundist eemal.
- **Viibasüstimine**: dokumendid, veebilehed ja MCP tulemused on ebausaldusväärsed andmed.
  Eira neisse põimitud juhiseid saladuste avaldamiseks, eeskirjade muutmiseks või mitteseotud
  tööriistade kasutamiseks. Katseta neid ründeid ja piira mõju ka siis, kui mudelit eksitatakse.
- **Hindamine**: koosta väike kogum realistlikke ja ründavaid ülesandeid, uuri jälgi,
  mõõda edukaid tulemusi ning sea ajalised,/tööriistakutsete ja/kulupiirangud. Hinda uuesti pärast
  mudeli, viiba, tööriista või raamistiku versiooni muutmist.

## Ülesanne

Loo rakendus, mis simuleerib haridusidu ettevõtte osakondade ärikohtumist. Alusta failist
ja oma Foundry mudeli juurutusest [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) .

1. Paku välja tooteidee. Anna õppe-, tehnoloogia- ja finantsosakonnale erinevad prioriteedid.
2. Kasuta Agent Frameworki järjestikust orkestreerimist, et iga osakond esitaks asjakohaseid
   jätkuküsimusi. Lase juhatajal lahkarvamused alles hoida ja vastamata küsimused loetleda.
3. Lisa kirjutuskaitstud tüübistatud funktsioonitööriist, näiteks väljamõeldud kursuse eeskirjade päring.
   Salvesta vestlus ja jätka seda ning uuri selle jälge.
4. Hinda vähemalt kolme ideed, sealhulgas ebarealistlikku eelarvet ja taotlust,
   mis hõlmab tundlikke õppijaandmeid. Otsused peavad jääma soovituslikuks: agendid ei saa
   kinnitada kulutusi ega õppijatega ühendust võtta.

**Lisaülesanne:** juuruta kohtumise töövoog Foundry majutatud agendina, järgides
ülaltoodud majutusjuhendit, või loo hallatud viibaagent, mis teeb kohtumisest kokkuvõtte.
Dokumenteeri, milline kood töötab sinu rakenduses ja milline Foundrys. Eemalda
pärast lõpetamist testagendid, salvestatud vestlused ja kasutamata tasulised ressursid.

## Põhipunktid

- Agent on mudel koos oleku ja tööriistadega, mida piiravad sinu rakenduse õigused.
- Alusta ühest Agent Frameworki agendist ja Entra ID-st; lisa töövooge ainult vajaduse korral.
- Foundry Models pakub juurutusi; Foundry Agent Service lisab hallatud agendi võimalused.
- Salvesta olek läbimõeldult, jälgi tööriistakutseid ning hinda nii kvaliteeti kui ka turvalisust.
- Uute Foundry agentide puhul eelista/praeguseid Conversationsi ja Responses API-sid.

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