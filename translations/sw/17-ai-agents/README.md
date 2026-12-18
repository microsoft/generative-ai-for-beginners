[![Video ya somo kuhusu mawakala wa AI (iliyorekodiwa kabla ya sasisho hili la Desemba 2026)](../../../translated_images/sw/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Kujenga mawakala wa AI

## Utangulizi

Mawakala wa AI huunganisha modeli ya lugha na zana pamoja na hali ya mazungumzo. Badala ya
kupendekeza tu cha kufanya, wakala anaweza kuchagua zana inayopatikana, kukagua matokeo yake na
kuamua hatua inayofuata. Wewe, kama msanidi programu, unaamua hatua anazoweza kuchukua.

Somo hili linahusu vipengele vitatu vya msingi vinavyokamilishana kwenye jukwaa la Microsoft:

- **Microsoft Agent Framework**: kuandika na kuratibu mawakala katika Python au .NET.
- **Foundry Agent Service**: kutumia huduma inayosimamiwa kwa ufafanuzi wa mawakala, mazungumzo na zana.
- **Microsoft Foundry Models**: kutafuta na kusambaza modeli ambazo mawakala wako hutumia.

Video asili inatambulisha mifumo ya awali. Fuata mifano iliyo hapa chini kwa utekelezaji wa
sasa. Taarifa za bidhaa na vifurushi zilihakikiwa tarehe **4 Desemba 2026**.

## Malengo ya kujifunza

Baada ya somo hili, utaweza:

- Kueleza **LLM + hali + zana** kama ufafanuzi wa wakala.
- Kujenga wakala wa Agent Framework wenye zana ya kitendakazi iliyoainishwa kwa aina na uthibitishaji wa Microsoft Entra ID.
- Kuhifadhi hali ya mazungumzo na kuratibu mawakala kadhaa.
- Kuchagua kati ya kuendesha programu yako mwenyewe ya wakala na kutumia Foundry Agent Service.
- Kutathmini tabia ya wakala na kulinda zana kwa ruhusa na idhini ya binadamu.

## Mawakala wa AI ni nini?

**Mawakala wa AI huwezesha modeli kubwa za lugha (LLM) kutekeleza kazi kwa kuzipa ufikiaji
wa hali na zana.**

![Wakala huunganisha modeli ya lugha, hali ya mazungumzo na zana ili kutekeleza ombi la mtumiaji.](../../../translated_images/sw/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modeli kubwa ya lugha** - Modeli hufasiri ombi na kupendekeza hatua inayofuata.
Mifano katika katalogi ya Foundry ni pamoja na `gpt-5-mini` (toleo `2025-08-07`),
`gpt-5.4-mini` (toleo `2026-03-17`) na `Llama-3.3-70B-Instruct`. Hizi
zinapatikana kwa ujumla (GA) katika jedwali lililokaguliwa la
[mzunguko wa maisha wa modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA haimaanishi kuwa zinapatikana katika kila eneo au zinaoana na kila zana. Somo hili
linatumia chaguomsingi la kozi, `gpt-5-mini`, lililosambazwa kwa jina utakalochagua.

**Hali** - Historia ya mazungumzo, matokeo ya zana na data ya programu hutoa muktadha
kwa zamu inayofuata. Hali si sawa na mafunzo ya modeli, na haihifadhiwi
kiotomatiki programu inapoanzishwa upya.

**Zana** - Vitendakazi, huduma za utafutaji, API au mawakala wengine hutekeleza kazi mahususi.
Modeli huomba mwito wa zana; programu au huduma yako huitumia.
Kumpa modeli zana hakumpi ruhusa ya kukwepa vidhibiti vya ufikiaji vya programu yako.

## Wakati wa kutumia mawakala

Mawakala ni muhimu wakati hatua inayofuata inategemea taarifa zinazogunduliwa wakati wa kazi.
Msaidizi wa elimu anaweza kutafuta mwongozo wa kozi, kukagua masharti ya awali ya somo na
kumuuliza mwanafunzi swali la ufafanuzi. Wakala wa usaidizi anaweza kutambua tatizo na kuandika
tiketi ili mtu aidhinishe.

Tumia msimbo wa kawaida kwa hesabu isiyobadilika au mfuatano unaotabirika. Tumia utafutaji na
mwito mmoja wa modeli unapohitaji tu jibu linalotegemea nyaraka. Mawakala wengi huongeza
muda wa kusubiri, gharama na uwezekano wa hitilafu: anza na mmoja na uongeze wengine kwa sababu mahsusi tu.

| Hitaji lako | Mahali pazuri pa kuanzia | Unachosimamia |
| --- | --- | --- |
| Maalum ya Python/mantiki ya .NET, mtiririko wa kazi ulio wazi na zana za ndani | Microsoft Agent Framework | Programu yako, upangishaji, hifadhi ya hali na telemetry |
| Ufafanuzi wa mawakala unaosimamiwa, zana za upande wa huduma na mazungumzo | Foundry Agent Service | Usanidi wa wakala, ufikiaji, tathmini na rasilimali zilizounganishwa; Foundry huendesha huduma ya wakala |
| Programu iliyopo inayotegemea grafu au mfumo mwingine wa ikolojia | Mifumo mingine, kama LangGraph | Programu yako na miunganisho ya mfumo; Foundry bado inaweza kutoa modeli |

Hivi havitengani. Agent Framework inaweza kuita Foundry Agent Service,
na msimbo wa Agent Framework unaweza kufungashwa kama wakala anayopangishwa na Foundry.

## Miundo ya Microsoft Foundry

[Miundo ya Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
hutoa katalogi ya modeli kutoka Microsoft, OpenAI na watoa huduma wengine. Kagua kadi ya
modeli ili kuona leseni yake, mzunguko wa maisha, API zinazotumika, mwito wa zana, maeneo na bei.
Usidhani kuwa kubadilisha jina la modeli kutahifadhi tabia ya wakala.

### Sambaza modeli na uthibitishe utambulisho

1. Fuata [usanidi wa mtoa huduma wa kozi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   na [mwongozo wa haraka wa rasilimali ya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   ili kuunda rasilimali na mradi wa Foundry katika usajili wako wa Azure.
2. Katika [katalogi ya Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   chagua `gpt-5-mini` na uisambaze kwa kutumia **Global Standard** inayopatikana.
   Andika **jina la usambazaji**, wala si tu kitambulisho cha modeli kwenye katalogi.
3. Nakili **ncha ya mradi** kutoka kwenye ukurasa wa muhtasari wa/mradi wako. Inaonekana kama
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Mwombe msimamizi akupe jukumu la **Foundry User** katika kiwango kinachofaa cha Foundry (lililojulikana awali kama **Azure AI User**) ili kuita modeli na mawakala
   Ili kuunda rasilimali au usambazaji, ruhusa za ziada zinahitajika; tazama
   sharti za mwongozo wa haraka [.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Sakinisha [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   iendeshe `az login`, na uchague usajili unaokusudiwa kwa kutumia `az account set --subscription <subscription-id>`.
   Mifano hutumia `AzureCliCredential` ndani ya kompyuta. Kwenye Azure, pendelea utambulisho unaosimamiwa uliosanidiwa kwa makusudi
   badala ya kipindi cha CLI cha msanidi programu.

> [!IMPORTANT]
> Foundry ni njia rahisi ya kuchunguza modeli, **si ahadi ya matumizi ya hitimisho bila malipo**.
> Kagua ustahiki wa jaribio, bili ya usajili, gharama za modeli na zana, pamoja na viwango kabla ya
> kuendesha mifano. Weka bajeti na ufute rasilimali ambazo huzihitaji tena.

### Elewa chaguo za usambazaji

**API isiyo na seva** humaanisha kuwa Microsoft husimamia miundombinu ya hitimisho. Ndani ya chaguo hilo,
usambazaji wa **Standard** hutoza kwa kila tokeni, ilhali **usambazaji wa** Provisioned
huhifadhi uwezo wa matokeo. Chaguo za kimataifa, za eneo la data na za kijiografia huathiri
mahali ambapo hitimisho huchakatwa. Kwa kawaida uwezo wa Provisioned hauhitajiki kwa zoezi hili.
Kompyuta inayosimamiwa ni chaguo tofauti kwa modeli zinazohitaji kompyuta maalum.
Tazama [ulinganisho wa aina za usambazaji](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Kipanga modeli**, toleo `2025-11-18`, kinapatikana kwa GA na huchagua kati ya modeli za msingi zinazotumika.
Si mbadala wa kukagua uoanifu wa zana au kutathmini matokeo.
Tumia usambazaji mahususi kwa somo hili ili kurahisisha kutafsiri ulinganisho.

> [!NOTE]
> **Ulitumia GitHub Models hapo awali? Hivi ndivyo unavyohamia.** Huduma hiyo ilisitishwa tarehe
> **30 Julai 2026**, pamoja na API yake ya hitimisho. Unda mradi wa Foundry, sambaza
> modeli, badilisha ncha na ubadilishe tokeni ya zamani ya ufikiaji wa modeli na uthibitishaji wa Entra ID.
> Ondoa siri ya zamani ya ufikiaji wa modeli kwenye mazingira yako.
> Tazama [mwongozo rasmi wa uhamishaji](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ufuatao ni ulinganisho wa uhamishaji, **si mfano wa zamani unaoweza kutekelezwa**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Mfano kamili wa [ufikiaji wa modeli](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) hupakia `.env`, huthibitisha utambulisho,
huita modeli iliyosambazwa na kufunga viteja vyake. Ncha za mradi na ncha za rasilimali
ni tofauti: usiongeze njia ya mradi kwenye ncha ya rasilimali kwa kubahatisha.

**Chaguo mbadala la ufunguo wa API:** sampuli zilizopo za kozi zinazotumia `/openai/v1/`
ncha ya rasilimali zinaweza kupitisha ufunguo kutoka `AZURE_INFERENCE_CREDENTIAL` kwenda kwa kiteja cha OpenAI.
Hii si chaguo-msingi hapa. Usipitishie ufunguo kama kitambulisho cha Entra au kudhani kuwa
ufunguo wa rasilimali unatoa ufikiaji wa API za usimamizi wa mawakala wa mradi.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ni mfumo huria wa Microsoft wa mawakala na mitiririko ya kazi ya mawakala wengi katika Python na
.NET. Ndiyo mwanzo unaopendekezwa na Microsoft wa somo hili kwa uandishi wa msimbo.
Mfumo huendeshwa katika programu yako; kuuchagua hakumaanishi kuwa msimbo wako utapangishwa au
hali yako itahifadhiwa kiotomatiki.

### Sanidi somo hili

Tumia **Python 3.14.11** kwa mazingira mapya; **Python 3.12** ndilo toleo la chini linalohitajika na kozi.
Hifadhi vifurushi vya Agent Framework vilivyobandikwa vya somo hili katika mazingira tofauti ya
mtandaoni badala ya kuvichanganya na vitegemezi vya kozi vilivyo kwenye mzizi.

Kutoka `17-ai-agents`, unda na uwashe mazingira ya mtandaoni kwa kutumia
[maelekezo ya usanidi wa ndani](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), kisha endesha:

```bash
python -m pip install -r python/requirements.txt
```

Nakili [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) kwenda `.env` **katika saraka ya somo hili**, kisha weka
`FOUNDRY_PROJECT_ENDPOINT` na `FOUNDRY_MODEL` kuwa ncha ya mradi wako na jina la usambazaji
. Hakuna ufunguo wa API ya modeli unaohitajika. Hati za Python hupakia faili hii hii bila
kubadilisha vigeu vya mazingira vilivyopo.

Mifano inabandika matoleo ya `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` na
`python-dotenv==1.2.4`. Kagua
[kifurushi cha PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
na [hazina ya mradi asili](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
kabla ya kusasisha: matoleo ya vifurushi si yote yanayofanana.

### Wakala mmoja wenye zana ya kitendakazi iliyoainishwa kwa aina

Endesha mfano kamili wa [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Kitendakazi cha `get_course_policy(topic: str) -> str` hurejesha sera ndogo ya elimu ya kubuni iliyo na lebo wazi. Kipambo cha
, `@tool` maelezo ya kigezo na docstring
hueleza zana kwa modeli. `FoundryChatClient` huunganisha kwenye mradi wako kwa kutumia
`AzureCliCredential`; `Agent` hudhibiti mzunguko wa mwito wa zana.

Hii ni zana ya kusoma tu yenye maudhui yasiyobadilika, si huduma halisi ya sera za shule.
Katika programu halisi, hakiki hoja za zana na utekeleze ruhusa za mtumiaji aliyeingia
ndani ya zana, bila kutegemea maagizo ya modeli.

Kwa mfano sawa wa .NET, sakinisha **.NET 8 SDK au toleo la baadaye**, kisha, kutoka
`17-ai-agents`, endesha:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) hutumia `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` na `DefaultAzureCredential`, na hupakia somo hilo hilo `.env`.
Faili ya [mradi](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) hubandika `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 na `dotenv.net` 4.2.0.
Kifurushi cha [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
huleta vitegemezi vya msingi vya Agent Framework.

### Minyororo, vipindi na uhifadhi

Mafunzo ya zamani huita kontena la mazungumzo *thread*. Katika API ya sasa ya Agent
Framework, ni **AgentSession**. Tumia tena kipindi katika zamu mbalimbali; vinginevyo
ujumbe wa kufuatilia huenda usiwe na muktadha.

Mfano wa Python huunda kipindi kwa kutumia `agent.create_session()`, huendesha zamu mbili,
hukisawazisha kuwa mfuatano kwa kutumia `session.to_dict()` na kukirejesha kwa kutumia `AgentSession.from_dict()`.
Endesha tena ili kuendelea na kipindi kilichohifadhiwa. Mfano sawa wa .NET huunda kipindi kwa kutumia
`CreateSessionAsync()`, hukisawazisha kuwa mfuatano kwa kutumia `SerializeSessionAsync()` na kukirejesha kwa kutumia
`DeserializeSessionAsync()`.

Mifano huhifadhi hali katika saraka ya somo isiyojumuishwa kwenye udhibiti wa matoleo. Hii ni `.state` njia rahisi ya
kufundishia, **si usanifu wa uhifadhi wa watumiaji wengi**. Linda na usimbishe
hifadhi ya uzalishaji, weka vikomo vya muda wa kuhifadhi, na uhakiki umiliki wa/mpangaji wa mtumiaji kabla ya
kuendelea na mazungumzo. Kipindi cha ndani kinaweza kurejelea historia ya upande wa seva; kuhifadhi
rejeleo hilo si nakala huru ya data ya huduma.
Tazama [mwongozo wa uhifadhi wa vipindi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP na zana zinazopangishwa

Mfano wa [zana za hiari](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) unaonyesha chaguo mbili tofauti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** huendesha Python katika mazingira yanayosimamiwa na huduma, si kwenye
kompyuta yako. Inaweza kukokotoa takwimu au kutengeneza chati, na ina gharama tofauti za zana.
Mfano huu hutumia `FoundryChatClient.get_code_interpreter_tool()`.

**Itifaki ya Muktadha wa Modeli (MCP)** hutoa zana kupitia kiolesura sanifu.
`FoundryChatClient.get_mcp_tool()` huiambia Foundry kuita seva ya mbali ya MCP.
Mfano huu huruhusu tu `microsoft_docs_search` kwenye seva ya umma ya Microsoft Learn
na huruhusu wazi utekelezaji wa kiotomatiki wa utafutaji huo wa kusoma tu. Hautoi
ufikiaji wa zana zozote au data binafsi kiholela. Bado mtu anahitaji kuendesha seva ya mbali ya MCP:
utekelezaji wa *zana* haumaanishi kuwa Foundry hupangisha kila seva ya MCP ya
mtoa huduma mwingine.

Kwa zana zenye madhara yanayotokana na utekelezaji, hitaji idhini na tekeleza mchakato wa kurudisha idhini
kabla ya kuzitekeleza. Usitumie kamwe idhini ya kiotomatiki ya jumla kwa seva ya MCP isiyoaminika.
Tazama [zana za MCP zinazopangishwa](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mitiririko ya kazi ya mawakala wengi

Wajenzi wa sasa wa uratibu wa Python ni `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` na `GroupChatBuilder` katika `agent_framework.orchestrations`.
Uchakataji wa mfuatano hupitisha muktadha kwenye hatua za mtiririko; uchakataji wa pamoja husambaza
kazi; uhamishaji hukabidhi udhibiti; mazungumzo ya kikundi huratibu majadiliano ya pamoja.
Tazama [mafunzo ya mtiririko wa kazi wa hatua kwa hatua](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
kabla ya kuongeza mifumo changamano zaidi.

Mfano kamili wa [mkutano wa kibiashara](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) unatumia mtiririko wa kazi wa hatua kwa hatua:
kiongozi wa ufundishaji, kiongozi wa uhandisi, kisha mwenyekiti. Kila mshiriki huona
mazungumzo yaliyotangulia, na mwenyekiti hufupisha maswali ambayo hayajajibiwa badala ya
kujifanya kwamba uamuzi wa kibiashara umeidhinishwa.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Uangalizi wa OpenTelemetry

Wakala wa Python na mtiririko wa kazi huita `configure_otel_providers()`. Ili kukagua vifuatiliaji
ndani ya kifaa, weka `ENABLE_CONSOLE_EXPORTERS=true` katika somo `.env`. Kwa mkusanyaji,
sanidi `OTEL_EXPORTER_OTLP_ENDPOINT` na uthibitishaji unaofaa wa kisafirisha data.
Acha kunasa maudhui nyeti kumezimwa: vidokezo, data ya wanafunzi na matokeo ya zana
vinaweza kuwa na taarifa za kibinafsi.

Kuunganisha Application Insights kwenye mradi wa Foundry hakufanyi **hivyo** programu yako ya ndani irekodi shughuli kiotomatiki. Sanidi kisafirisha data cha programu yako ili kitume
vifuatiliaji vyake, na utumie tathmini ya ufuatiliaji wa Foundry
kukagua chaguo za zana, hitilafu, ucheleweshaji,/gharama na ubora wa majibu. Fuata mwongozo wa
uangalizi wa Python na .NET [Huduma ya Wakala ya Foundry](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Huduma ya Wakala ya Foundry

[ni jukwaa linalodhibitiwa la kuunda, kupeleka na kuendesha mawakala. Wakala wa](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
vidokezo **hifadhi ufafanuzi wenye matoleo
unaotegemea modeli** katika Foundry, pamoja na modeli, maelekezo na zana zake. (modeli, maelekezo na zana) huhifadhiwa katika Foundry.
Wakala **unaopangishwa** hufunga msimbo wako mwenyewe ili uendeshwe kwenye miundombinu inayodhibitiwa na Foundry.
Wakala **wa muda**, kama mfano wetu wa Agent Framework, huhifadhi ufafanuzi wake
kwenye programu yako huku ukiita API ya Responses ya mradi wa Foundry.

Chagua wakala wa vidokezo unaodhibitiwa wakati modeli, maelekezo na zana zinazodhibitiwa
zinatosha. Chagua mchakato wako wa Agent Framework unapohitaji mantiki maalum ya programu,
zana za ndani au udhibiti wa upangishaji. Njia hizi zinaweza kutumia modeli na zana za
upande wa huduma kwa pamoja; si SDK zinazoshindana.

### Unda wakala katika mradi

Katika tovuti ya Foundry, fungua mradi wako na ukurasa wake wa **Mawakala** , unda wakala wa vidokezo,
chagua uwekaji wako, ongeza maelekezo na ujaribu katika uwanja wa majaribio.
Ongeza zana na miunganisho inayohitajika tu. Majina yanayoonekana kwenye tovuti yanaweza kubadilika;
[mwongozo wa kuanza haraka wa wakala wa vidokezo](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
una hatua za sasa.

Kwa toleo linalotumia SDK:

```bash
python python/managed_agent.py
```

Mfano [kamili](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) unatumia `AIProjectClient`,
`PromptAgentDefinition` na `project.agents.create_version()`. Unaunda
wakala wa ufundishaji mwenye jina la kipekee, unaelekeza wazi mwisho wa Responses kwenye toleo jipya,
unaendesha zamu mbili na baadaye kufuta mazungumzo yake, majibu na wakala wa muda.
Haupeleki zana ya utendaji ya ndani:
msimbo wa ndani lazima ubaki kwenye programu inayoita au upangishwe kivyake.

### Ujumbe na mzunguko wa utekelezaji

Kwa **mawakala wapya**, unda toleo la wakala, unda **mazungumzo**, na utume
ingizo ukitumia **Responses**. Mazungumzo huhifadhi ujumbe na vipengee vingine, ikiwemo
miito ya zana/na matokeo yake; jibu huwakilisha utekelezaji na matokeo yake. Tumia tena
kitambulisho cha mazungumzo unapofuatilia. Jibu linalohitaji zana ya ndani au idhini halijakamilika
mpaka anayepiga simu atoe matokeo au idhini iliyoombwa.

Bado unaweza kukutana na **nyuzi, ujumbe na uendeshaji** katika *Foundry (ya zamani)*:
unda uzi, ongeza ujumbe wa mtumiaji, anzisha uendeshaji, shughulikia vitendo vinavyohitajika na
kagua kama umekamilika/au umeshindwa kabla ya kusoma ujumbe wa msaidizi. Usichanganye
vipengee hivyo vya SDK au miito ya mzunguko wa utekelezaji na mifano ya sasa ya/mazungumzo na Responses.
Uendelezaji mpya hapa hufuata
[mwongozo wa kuanza haraka wa API ya Responses ya mradi](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Zana na miunganisho iliyojengewa ndani

Zifuatazo ni njia za zana za GA katika nyaraka za sasa, isipokuwa pale ambapo zimewekewa alama wazi ya
hakiki. Angalia mahitaji ya
modeli ya kila zana/ya eneo na ruhusa za miunganisho; hali ya GA ya huduma
haimaanishi kuwa kila kipengele kinachohusiana nayo ni GA.

| Zana | Madhumuni na mipaka ya upatikanaji |
| --- | --- |
| [Utafutaji wa faili](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pata taarifa kutoka kwa faili zilizopakiwa/kwenye hifadhi za vekta; dhibiti ruhusa za upakiaji na gharama za hifadhi. |
| [Mkalimani wa msimbo](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Tekeleza Python katika mazingira yanayodhibitiwa; ada za ziada zinatumika. |
| [Utafutaji wa Bing kwa msingi wa taarifa](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Jibu kwa kutegemea taarifa za umma za wavuti na uhifadhi marejeo. Bing Custom Search iko katika **(hakiki)** na haitumiki hapa. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pata taarifa kutoka kwenye faharasa ya utafutaji iliyounganishwa; rasilimali ya utafutaji na ruhusa zake za data ni jukumu lako. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Fichua shughuli kutoka kwa vipimo vya OpenAPI vinavyotumika; sanidi uthibitishaji na zuia shughuli. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Unganisha seva za zana za mbali kwa kutumia orodha za ruhusa na sera za idhini zilizo wazi. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Unganisha mantiki ya biashara iliyopangishwa kupitia zana ya foleni iliyoandikwa kwenye nyaraka au seva ya MCP; peleka na linda utendaji huo kivyake. |

[Aina ya zana ya A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
inaunga mkono itifaki ya 1.0 na iko GA. Ya zamani `a2a_preview` ya muunganisho bado iko katika
**(hakiki)**. Kuunganisha wakala mwingine hukasimu kazi kupitia mwisho;
hakutoi semantiki sawa za utekelezaji na mtiririko wa kazi wa hatua kwa hatua unaoendeshwa ndani ya mchakato mmoja.
Weka zoezi la mawakala wengi la somo hili katika Agent Framework badala ya kunakili
mifano ya mawakala waliounganishwa ya zamani kwenda kwenye SDK mpya.

### Utambulisho, usalama na tathmini

Tumia Entra ID, majukumu yenye wigo maalum na utambulisho unaodhibitiwa kwa mizigo ya kazi. Haki ya anayepiga simu ya
kuita wakala haimpi moja kwa moja ruhusa ya kufikia data yake ya chini ya mkondo.
Sanidi kwa makusudi utambulisho wa miunganisho ya zana na ufikiaji wa data.

Foundry hutoa vidhibiti vya usalama wa maudhui na uwezo wa ufuatiliaji/na tathmini.
Tathmini mafanikio ya kazi, msingi wa taarifa, ufichuaji usiofaa, chaguo la zana na
urejeshaji baada ya hitilafu, si majibu fasaha pekee. Vichujio vya maudhui havichukui nafasi ya
idhini ya zana au ukaguzi wa binadamu.

Agent Framework huunganishwa na huduma hii kupitia `FoundryChatClient` na
miunganisho yake ya mawakala wanaodhibitiwa. Ikiwa unahitaji mwisho unaodhibitiwa kwa mtiririko wako wa kazi,
fuata [mwongozo wa wakala anayopangishwa wa Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
usidhani kwamba kuunda ufafanuzi wa wakala wa vidokezo hupakia msimbo wa Python au .NET.

## Mifumo mingine unayoweza kukutana nayo

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** hutoa
grafu zenye hali, utekelezaji endelevu na udhibiti unaomhusisha binadamu. Ni chaguo la
msingi wa grafu la kujifunza badala ya mafunzo ya zamani ya kitekelezaji cha LangChain yaliyotumika awali katika somo hili.
Inaweza kuita Foundry Models kupitia muunganisho unaofaa wa modeli.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** hutoa mawakala,
zana na makabidhiano. Inaweza kutumia miisho ya Foundry Models inayooana, lakini lazima
ukague usaidizi wa API wa modeli iliyochaguliwa na usanidi ufuatiliaji kivyake badala ya
kudhani kuwa kila uwezo unaopangishwa na OpenAI unapatikana kwenye miisho mingine.

## AI inayowajibika: hakikisha watu wanadhibiti

- **Idhini zinazohusisha binadamu**: zinahitaji idhini ya wazi kabla ya kutuma ujumbe,
  kubadilisha rekodi, kutumia pesa au kuchapisha ushauri. Tekeleza idhini kwenye msimbo,
  si kwenye kidokezo cha mfumo pekee.
- **Ruhusa za zana**: anza kwa ruhusa za kusoma pekee, ruhusu zana na shughuli zilizoorodheshwa, thibitisha
  hoja na utumie ruhusa za kiwango cha chini zaidi. Weka siri nje ya vidokezo na matokeo ya zana.
- **Uingizaji wa vidokezo**: huchukulia nyaraka, kurasa za wavuti na matokeo ya MCP kuwa data isiyoaminika.
  Puuza maagizo yaliyopachikwa ya kufichua siri, kubadilisha sera au kuita
  zana zisizohusiana. Jaribu mashambulizi haya na punguza athari hata modeli inapodanganywa.
- **Tathmini**: unda seti ndogo ya kazi halisi na za kupinga, kagua vifuatiliaji,
  pima matokeo yaliyofanikiwa na weka vikomo vya muda,/miito ya zana na/gharama. Fanya tathmini upya baada ya
  kubadilisha modeli, kidokezo, zana au toleo la mfumo.

## Kazi ya kufanya

Jenga programu inayoiga mkutano wa kibiashara kati ya idara za kampuni changa ya
elimu. Anza na [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) na uwekaji wako wa modeli ya Foundry.

1. Wasilisha wazo la bidhaa. Zipe idara za ufundishaji, uhandisi na fedha vipaumbele tofauti.
2. Tumia uratibu wa hatua kwa hatua wa Agent Framework ili kila idara iulize
   maswali muhimu ya ufuatiliaji. Mwambie mwenyekiti ahifadhi kutokubaliana na kuorodhesha maswali ambayo hayajajibiwa.
3. Ongeza zana ya utendaji iliyoandikwa kwa aina na ya kusoma pekee, kama vile kutafuta sera ya kubuni ya kozi.
   Hifadhi na endeleza mazungumzo, kisha kagua kifuatiliaji chake.
4. Tathmini angalau mapendekezo matatu, yakiwemo bajeti isiyowezekana na ombi
   linalohusisha data nyeti ya wanafunzi. Fanya maamuzi yawe ushauri tu: mawakala hawawezi
   kuidhinisha matumizi ya fedha au kuwasiliana na wanafunzi.

**Lengo la ziada:** peleka mtiririko wa mkutano kama wakala anayopangishwa wa Foundry ukitumia
mwongozo wa upangishaji hapo juu, au unda wakala wa vidokezo unaodhibitiwa unaofupisha mkutano.
Andika ni msimbo gani unaoendeshwa kwenye programu yako na ni upi unaoendeshwa Foundry. Ondoa
mawakala wa majaribio, mazungumzo yaliyohifadhiwa na rasilimali zisizotumika zinazotozwa ukimaliza.

## Mambo muhimu ya kukumbuka

- Wakala ni modeli pamoja na hali na zana, vinavyowekewa mipaka na ruhusa za programu yako.
- Anza na wakala mmoja wa Agent Framework na Entra ID; ongeza mitiririko ya kazi pale tu inapohitajika.
- Foundry Models hutoa uwekaji; Huduma ya Wakala ya Foundry huongeza uwezo wa mawakala wanaodhibitiwa.
- Hifadhi hali kwa makusudi, fuatilia miito ya zana na tathmini ubora pamoja na usalama.
- Pendelea API za sasa za/mazungumzo na Responses kwa mawakala wapya wa Foundry.

## Endelea kujifunza

- [Mawakala wa AI kwa Wanaoanza](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Nyaraka za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Nyaraka za Huduma ya Wakala ya Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Nyaraka za Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->