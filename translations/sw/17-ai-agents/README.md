[![Video ya somo kuhusu mawakala wa AI (iliyorekodiwa kabla ya sasisho hili la Desemba 2026)](../../../translated_images/sw/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Kujenga mawakala wa AI

## Utangulizi

Mawakala wa AI huunganisha modeli ya lugha na zana na hali ya mazungumzo. Badala ya
kupendekeza tu cha kufanya, wakala anaweza kuchagua zana inayopatikana, kukagua matokeo yake na
kuamua hatua inayofuata. Wewe, msanidi programu, unaamua ni hatua zipi anaweza kuchukua.

Somo hili linahusu vipengele vitatu vinavyokamilishana kwenye jukwaa la Microsoft:

- **Microsoft Agent Framework**: andika na kuratibu mawakala katika Python au .NET.
- **Foundry Agent Service**: tumia huduma inayosimamiwa kwa ufafanuzi wa mawakala, mazungumzo na zana.
- **Microsoft Foundry Models**: gundua na upeleke modeli ambazo mawakala wako huitisha.

Video ya awali inatanguliza mifumo ya awali. Fuata mifano iliyo hapa chini kwa
utekelezaji wa sasa. Maelezo ya bidhaa na vifurushi yalithibitishwa tarehe **4 Desemba 2026**.

## Malengo ya kujifunza

Baada ya somo hili, utaweza:

- Eleza **LLM + hali + zana** kama ufafanuzi wa wakala.
- Tengeneza wakala wa Agent Framework wenye zana ya kitendaji yenye aina maalum na uthibitishaji wa Microsoft Entra ID.
- Hifadhi hali ya mazungumzo na uratibu mawakala kadhaa.
- Chagua kati ya kuendesha programu yako ya wakala mwenyewe na kutumia Foundry Agent Service.
- Tathmini tabia ya wakala na ulinde zana kwa ruhusa na idhini ya binadamu.

## Mawakala wa AI ni nini?

**Mawakala wa AI huwezesha modeli kubwa za lugha (LLM) kutekeleza kazi kwa kuzipa ufikiaji
wa hali na zana.**

![Wakala huunganisha modeli ya lugha, hali ya mazungumzo na zana ili kutekeleza ombi la mtumiaji.](../../../translated_images/sw/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modeli kubwa ya lugha** - Modeli hufasiri ombi na kupendekeza hatua inayofuata.
Maandishi ya kozi hutumia chaguomsingi la `gpt-6-luna` (toleo la Azure `2026-09-22`), lililopelekwa chini ya
jina unalochagua. Tarehe yake iliyochapishwa ya kusitishwa ni **11 Machi 2028**. Lebo ya GA haimaanishi
kwamba ufikiaji unapatikana katika kila eneo, zana zinaoana, au kuna dhamana ya miezi sita.
Fuata [ukaguzi wa mzunguko wa maisha wa mtoa huduma](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
kisha uthibitishe zana za wakala na hali ya mazungumzo za somo hili kwenye uwekaji wako.
Tumia Responses kwa hoja zinazotumia zana; miito ya kitendaji ya Chat Completions inahitaji
`reasoning_effort="none"` kwa modeli hii.

**Hali** - Historia ya mazungumzo, matokeo ya zana na data ya programu hutoa muktadha
wa zamu inayofuata. Hali si sawa na mafunzo ya modeli, na haihifadhiwi
kiotomatiki baada ya mchakato kuwashwa upya.

**Zana** - Vitendaji, huduma za utafutaji, API au mawakala wengine hutekeleza kazi mahususi.
Modeli huomba mwito wa zana; programu yako au huduma huutekeleza.
Kupa modeli zana hakuipei ruhusa ya kukwepa vidhibiti vya ufikiaji vya programu yako.

## Wakati wa kutumia mawakala

Mawakala ni muhimu wakati hatua inayofuata hutegemea taarifa inayogunduliwa wakati wa kazi.
Msaidizi wa elimu anaweza kupata mwongozo wa kozi, kukagua masharti ya awali ya somo na
kumuuliza mwanafunzi swali la ufafanuzi. Wakala wa usaidizi anaweza kutambua tatizo na kuandika
tiketi ili mtu aidhinishe.

Tumia msimbo wa kawaida kwa hesabu isiyobadilika au mfuatano unaotabirika. Tumia urejeshaji na
mwito mmoja wa modeli unapohitaji tu jibu linalotegemea hati. Mawakala wengi huongeza
ucheleweshaji, gharama na aina za hitilafu: anza na mmoja na uongeze wengine kwa sababu iliyo wazi tu.

| Hitaji lako | Mahali pazuri pa kuanzia | Unachohusika nacho |
| --- | --- | --- |
| Python maalum/mantiki ya .NET, mtiririko wa kazi ulio wazi na zana za ndani | Microsoft Agent Framework | Programu yako, upangishaji, hifadhi ya hali na telemetry |
| Ufafanuzi wa mawakala unaosimamiwa, zana za upande wa huduma na mazungumzo | Foundry Agent Service | Mipangilio ya wakala, ufikiaji, tathmini na rasilimali zilizounganishwa; Foundry huendesha huduma ya wakala |
| Programu iliyopo inayotumia grafu au mfumo mwingine wa ikolojia | Mifumo mingine, kama LangGraph | Programu na miunganisho ya mfumo wako; Foundry bado inaweza kutoa modeli |

Chaguo hizi hazitengani. Agent Framework inaweza kuita Foundry Agent Service,
na msimbo wa Agent Framework unaweza kufungashwa kama wakala anayopangishwa na Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
hutoa katalogi ya modeli kutoka Microsoft, OpenAI na watoa huduma wengine. Kagua ukurasa wa
modeli kwa leseni yake, mzunguko wa maisha, API zinazotumika, miito ya zana, maeneo na bei.
Usidhani kuwa kubadilisha jina la modeli kutahifadhi tabia ya wakala.

### Peleka modeli na uthibitishe

1. Fuata [usanidi wa mtoa huduma wa kozi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   na [mwongozo wa kuanza haraka wa rasilimali ya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   ili kuunda rasilimali na mradi wa Foundry katika usajili wako wa Azure.
2. Katika [katalogi ya Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   chagua `gpt-6-luna` toleo `2026-09-22` na ulipeleke kwa kutumia **Global Standard** uwekaji.
   Andika **jina la uwekaji**, wala si kitambulisho cha modeli cha katalogi pekee.
3. Nakili **mwisho wa mradi** kutoka kwenye ukurasa wa muhtasari wa mwanzo wa mradi wako. Una muundo kama/huu
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Mwombe msimamizi wako akupatie jukumu la **Foundry User** (Mtumiaji wa Foundry) (lililojulikana hapo awali kama **Azure AI User**) katika upeo unaofaa wa Foundry
   ili kuita modeli na mawakala. Kuunda rasilimali au uwekaji kunahitaji
   ruhusa za ziada; tazama [masharti ya awali ya mwongozo wa kuanza haraka](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Sakinisha [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   iendeshe `az login`, na uchague usajili unaokusudiwa kwa kutumia `az account set --subscription <subscription-id>`.
   Mifano hutumia `AzureCliCredential` ndani ya kifaa chako. Katika Azure, pendelea utambulisho unaosimamiwa uliosanidiwa kwa makusudi, badala ya
   kikao cha CLI cha msanidi programu.

> [!IMPORTANT]
> Foundry ni njia rahisi ya kuchunguza modeli, **si ahadi ya uendeshaji wa modeli bila malipo**.
> Kagua ustahiki wa majaribio, bili ya usajili, gharama za modeli na zana, na viwango kabla ya
> kuendesha mifano. Weka bajeti na uondoe rasilimali ambazo huzihitaji tena.

### Elewa chaguo za uwekaji

**API isiyo na seva** inamaanisha Microsoft huendesha miundombinu ya uendeshaji wa modeli. Ndani ya chaguo hilo,
uwekaji wa **Kawaida** hutoza kwa kila tokeni, ilhali uwekaji wa **Uliotengewa** huhifadhi
uwezo wa upitishaji. Chaguo za Global, Data Zone na za kijiografia huathiri
mahali ambapo modeli huendeshwa. Uwezo uliotengewa kwa kawaida hauhitajiki kwa zoezi hili.
Hesabu inayosimamiwa ni chaguo tofauti kwa modeli zinazohitaji rasilimali maalum za hesabu.
Tazama [ulinganisho wa aina za uwekaji](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Kipanga modeli**, toleo `2025-11-18`, ni GA na huchagua kati ya modeli za msingi zinazotumika.
Si mbadala wa kukagua uoanifu wa zana au kutathmini matokeo.
Tumia uwekaji mahususi kwa somo hili ili iwe rahisi kufasiri ulinganisho.

> [!NOTE]
> **Ulitumia GitHub Models hapo awali? Hivi ndivyo unavyohamia.** Huduma ilisitishwa tarehe
> **30 Julai 2026**, ikiwemo API yake ya uendeshaji wa modeli. Unda mradi wa Foundry, peleka
> modeli, badilisha mwisho wa huduma na ubadilishe tokeni ya zamani ya ufikiaji wa modeli kwa
> uthibitishaji wa Entra ID. Ondoa siri ya zamani ya ufikiaji wa modeli kwenye mazingira yako.
> Tazama [mwongozo rasmi wa uhamishaji](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ifuatayo ni ulinganisho wa uhamishaji, **si mfano wa urithi unaoweza kutekelezwa**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Mfano kamili wa [ufikiaji wa modeli](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) hupakia `.env`, huthibitisha,
huita modeli iliyowekwa na kufunga wateja wake. Miisho ya miradi na miisho ya rasilimali
ni tofauti: usiongeze njia ya mradi kwenye mwisho wa rasilimali kwa kubahatisha.

**Njia mbadala ya ufunguo wa API:** Sampuli za kozi zilizopo zinazotumia mwisho wa rasilimali `/openai/v1/`
zinaweza kupitisha ufunguo kutoka `AZURE_INFERENCE_CREDENTIAL` kwa mteja wa OpenAI.
Hii si chaguo-msingi hapa. Usipitishie ufunguo kama kitambulisho cha Entra au kudhani kuwa
ufunguo wa rasilimali unaruhusu ufikiaji wa API za usimamizi wa mawakala wa mradi.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ni mfumo huria wa Microsoft wa mawakala na mitiririko ya kazi ya mawakala wengi katika Python na
.NET. Ndiyo mwanzo unaopendekezwa na Microsoft wa somo hili, unaotegemea msimbo.
Mfumo huendeshwa ndani ya programu yako; kuuchagua hakumaanishi moja kwa moja kuwa msimbo wako
utapangishwa au hali yako itahifadhiwa.

### Sanidi somo hili

Tumia **Python 3.14.11** kwa mazingira mapya; **Python 3.12** ndiyo toleo la chini kabisa linalokubaliwa na kozi.
Weka vifurushi vya Agent Framework vilivyofungwa kwa matoleo maalum vya somo hili katika mazingira tofauti ya
virtual badala ya kuvichanganya na vitegemezi vya msingi vya kozi.

Kutoka `17-ai-agents`, unda na uwashe mazingira ya virtual kwa kutumia
[maelekezo ya usanidi wa ndani](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), kisha endesha:

```bash
python -m pip install -r python/requirements.txt
```

Nakili [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) kwenye `.env` **katika saraka hii ya somo**, kisha weka
`FOUNDRY_PROJECT_ENDPOINT` na `FOUNDRY_MODEL` ziwe mwisho wa mradi wako na jina la uwekaji
. Hakuna ufunguo wa API ya modeli unaohitajika. Hati za Python hupakia faili hii hii bila
kubatilisha vigeu vya mazingira vilivyopo.

Mifano imeweka matoleo mahususi ya `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` na
`python-dotenv==1.2.4`. Kagua
[kifurushi cha PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
na [hazina ya chanzo](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
kabla ya kusasisha: matoleo ya vifurushi si yote yanayofanana.

### Wakala mmoja wenye zana ya kitendaji yenye aina maalum

Endesha [mfano kamili wa Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Kazi ya `get_course_policy(topic: str) -> str` kitendaji hurejesha sera ya elimu ya kubuni, fupi na iliyoainishwa wazi. Kipambo cha
, ufafanuzi wa aina ya kigezo na maelezo ya kazi `@tool` hufafanua zana kwa modeli.
huunganisha kwenye mradi wako kwa kutumia `FoundryChatClient` . hushughulikia mzunguko wa miito ya zana.
`AzureCliCredential`; `Agent` Hii ni zana ya kusoma pekee yenye maudhui yasiyobadilika, si huduma halisi ya sera za shule.

Katika programu halisi, thibitisha hoja za zana na utekeleze ruhusa za mtumiaji
aliyeingia ndani ya zana, bila kutegemea maagizo ya modeli.
Kwa mfano sawia wa .NET, sakinisha

NET 8 SDK au toleo jipya zaidi **.kisha, kutoka**, , endesha:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[hutumia](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) na `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , na hupakia somo hilohilo `DefaultAzureCredential`Faili ya `.env`.
mradi [hufunga toleo la](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 na `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 3.0.0, `dotenv.net` 4.2.0.
Kifurushi cha [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
huleta vitegemezi vya msingi vya Agent Framework.

### Threads, vipindi na uhifadhi

Mafunzo ya zamani huita chombo cha mazungumzo *thread*. Katika API ya sasa ya Agent
Framework ni **AgentSession**. Tumia tena kipindi katika zamu zote; la sivyo,
swali la ufuatiliaji huenda likakosa muktadha.

Mfano wa Python huunda kipindi kwa kutumia `agent.create_session()`, huendesha zamu mbili,
hukisawazisha kwa kutumia `session.to_dict()` na kukirejesha kwa kutumia `AgentSession.from_dict()`.
Endesha tena ili kuendelea na kipindi kilichohifadhiwa. Mfano sawia wa .NET huunda kipindi kwa kutumia
`CreateSessionAsync()`, hukisawazisha kwa kutumia `SerializeSessionAsync()` na kukirejesha kwa kutumia
`DeserializeSessionAsync()`.

Mifano huhifadhi hali chini ya saraka ya somo iliyopuuzwa ya `.state` . Hii ni
urahisi wa kufundishia, **si usanifu wa hifadhi kwa watumiaji wengi**. Linda na usimbue kwa njia fiche
hifadhi ya uzalishaji, weka vikomo vya muda wa kuhifadhi na ukague umiliki wa mtumiaji na/mpangaji kabla ya
kuendelea na mazungumzo. Kipindi cha ndani kinaweza kurejelea historia iliyo upande wa seva; kuhifadhi
rejeleo hilo si nakala huru ya data ya huduma.
Tazama [mwongozo wa hifadhi ya vipindi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP na zana zinazopangishwa

Mfano wa zana za [hiari](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) unaonyesha chaguo mbili tofauti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Mkalimani wa msimbo** hutekeleza Python katika mazingira yanayosimamiwa na huduma, si kwenye
kompyuta yako mpakato. Anaweza kuhesabu takwimu au kutengeneza chati, na ana gharama tofauti za zana.
Mfano hutumia `FoundryChatClient.get_code_interpreter_tool()`.

**Itifaki ya Muktadha wa Modeli (MCP)** hutoa zana kupitia kiolesura sanifu.
`FoundryChatClient.get_mcp_tool()` huambia Foundry kuita seva ya MCP ya mbali.
Mfano huruhusu tu `microsoft_docs_search` kwenye seva ya umma ya Microsoft Learn
na kuruhusu wazi utekelezaji otomatiki wa utafutaji huo wa kusoma pekee. Hautoi
ufikiaji wa zana zisizodhibitiwa au data ya faragha. Seva ya MCP ya mbali bado inahitaji
mtu wa kuiendesha: utekelezaji wa zana *unaopangishwa* haumaanishi kuwa Foundry hupangisha kila seva ya MCP ya
watu wengine.

Kwa zana zenye athari za moja kwa moja, hitaji idhini na utekeleze mchakato wa kurudisha idhini
kabla ya utekelezaji. Kamwe usitumie idhini ya kiotomatiki kwa kila kitu kwenye seva ya MCP isiyoaminika.
Tazama [zana za MCP zinazopangishwa](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mitiririko ya kazi ya mawakala wengi

Viunda vya sasa vya uratibu vya Python ni `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` na `GroupChatBuilder` katika `agent_framework.orchestrations`.
Uchakataji wa mfuatano hupitisha muktadha katika mrija wa kazi; uchakataji wa wakati mmoja hugawa kazi
makabidhiano ya kazi; makabidhiano huhamisha udhibiti; gumzo la kikundi huratibu majadiliano ya pamoja.
Tazama [mafunzo ya mtiririko wa kazi wa mfuatano](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
kabla ya kuongeza mifumo changamano zaidi.

Kamili [mfano wa mkutano wa biashara](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) unatumia
mtiririko wa kazi wa mfuatano: kiongozi wa ufundishaji, kiongozi wa uhandisi, kisha mwenyekiti. Kila mshiriki huona
mazungumzo ya awali, na mwenyekiti hufupisha maswali ambayo hayajatatuliwa badala ya
kujifanya kuwa uamuzi wa biashara umeidhinishwa.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Uchunguzi wa OpenTelemetry

Wakala wa Python na mtiririko wa kazi huita `configure_otel_providers()`. Ili kukagua michoro ya ufuatiliaji
ndani ya mashine yako, weka `ENABLE_CONSOLE_EXPORTERS=true` katika somo `.env`. Kwa mkusanyaji,
sanidi `OTEL_EXPORTER_OTLP_ENDPOINT` na uthibitishaji unaofaa wa mtumaji data.
Acha kunasa maudhui nyeti kukiwa kumezimwa: vidokezo, data ya wanafunzi na matokeo ya zana
vinaweza kuwa na taarifa za kibinafsi.

Kuunganisha Application Insights kwenye mradi wa Foundry **hakufanyi** programu yako ya
ndani ya mashine yako ichunguzwe kiotomatiki. Sanidi mtumaji data wa programu yako ili utume
michoro yake ya ufuatiliaji, na utumie tathmini ya ufuatiliaji wa Foundry kukagua chaguo za zana, hitilafu, muda wa kusubiri,/gharama na ubora wa majibu. Fuata mwongozo wa uchunguzi wa
Python na .NET [mwongozo wa uchunguzi](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Huduma ya Wakala ya Foundry

[Huduma ya Wakala ya Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ndio jukwaa linalosimamiwa la kuunda, kusambaza na kuendesha mawakala. Wakala wa **maelekezo
huhifadhi ufafanuzi wenye matoleo** ya modeli, maelekezo na zana (katika Foundry.) katika Foundry.
Wakala **unaopangishwa** hufungasha msimbo wako mwenyewe ili uendeshwe kwenye miundombinu inayosimamiwa na Foundry.
Wakala **wa muda**, kama mfano wetu wa Agent Framework, huhifadhi ufafanuzi wake
katika programu yako huku ukiita API ya Responses ya mradi wa Foundry.

Chagua wakala wa maelekezo unaosimamiwa wakati modeli, maelekezo na zana zinazosimamiwa zinatosha.
Chagua mchakato wako wa Agent Framework unapohitaji mantiki maalum ya programu, zana za ndani au udhibiti wa upangishaji.
Njia hizi zinaweza kutumia modeli na zana za upande wa huduma kwa pamoja; si SDK zinazoshindana.
Hazishindani kama SDK.

### Unda wakala katika mradi

Katika tovuti ya Foundry, fungua mradi wako na ukurasa wake wa **Mawakala** undaa wakala wa maelekezo
chagua utumaji wako, ongeza maelekezo na ujaribu katika uwanja wa majaribio.
Ongeza zana na miunganisho inayohitajika pekee. Majina kwenye tovuti yanaweza kubadilika;
[mwongozo wa kuanza haraka wa wakala wa maelekezo](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
una hatua za sasa.

Kwa njia sawia ya SDK:

```bash
python python/managed_agent.py
```

The [mfano kamili](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) unatumia `AIProjectClient`,
`PromptAgentDefinition` na `project.agents.create_version()`. Huunda
wakala wa ufundishaji mwenye jina la kipekee, huelekeza wazi mwisho wake wa Responses kwenye toleo jipya,
huendesha zamu mbili na baadaye hufuta mazungumzo yake, majibu na wakala wa muda.
Haupeleki zana ya chaguo za kukokotoa ya ndani:
msimbo wa ndani lazima ubaki kwa upande wa mpigaji au upangishwe kando.

### Ujumbe na mzunguko wa utekelezaji

Kwa **mawakala wapya**, unda toleo la wakala, unda **mazungumzo**, na utume
ingizo kwa kutumia **Responses**. Mazungumzo huhifadhi ujumbe na vipengee vingine, ikijumuisha
miito ya zana/na matokeo; jibu huwakilisha utekelezaji na matokeo yake. Tumia tena
kitambulisho cha mazungumzo kwa mwendelezo. Jibu linalohitaji zana ya ndani au idhini halijakamilika
mpaka mpigaji atoe matokeo au idhini iliyoombwa.

Huenda bado ukakutana na **nyuzi, ujumbe na uendeshaji** katika *Foundry (ya awali)*:
unda nyuzi, ongeza ujumbe wa mtumiaji, anzisha uendeshaji, shughulikia hatua zinazohitajika na
ukague kukamilika/au hitilafu kabla ya kusoma ujumbe wa msaidizi. Usichanganye
vipengee hivyo vya SDK au miito ya mzunguko wa utekelezaji na mifano ya sasa ya/mazungumzo na Responses.
Uundaji mpya hapa hufuata
[mwongozo wa kuanza haraka wa API ya Responses ya mradi](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Zana na miunganisho iliyojengewa ndani

Zifuatazo ni njia za zana za GA katika nyaraka za sasa, isipokuwa pale ambapo zimewekewa alama wazi kuwa za
hakikisho. Angalia mahitaji ya modeli ya kila
zana,/eneo na ruhusa za muunganisho; huduma kuwa GA
hakumaanishi kuwa kila kipengele kinachohusiana nayo ni GA.

| Zana | Madhumuni na mipaka ya upatikanaji |
| --- | --- |
| [Utafutaji wa faili](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pata taarifa kutoka kwenye faili zilizopakiwa/katika hifadhi za vekta; simamia ruhusa za upakiaji na gharama za hifadhi. |
| [Mkalimani wa msimbo](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Tekeleza Python katika mazingira yanayosimamiwa; ada za ziada hutumika. |
| [Uwekaji msingi kwa Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Weka majibu kwenye msingi wa taarifa za wavuti za umma na uhifadhi marejeo. Bing Custom Search iko katika **(hakikisho)** na haitumiki hapa. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pata taarifa kutoka kwenye faharasa ya utafutaji iliyounganishwa; rasilimali ya utafutaji na ruhusa zake za data ni wajibu wako. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Fichua utendakazi kutoka kwenye vipimo vya OpenAPI vinavyotumika; sanidi uthibitishaji na uweke mipaka ya utendakazi. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Unganisha seva za zana za mbali kwa kutumia orodha za ruhusa na sera za idhini zilizo wazi. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Unganisha mantiki ya biashara uliyopangisha kupitia zana iliyoandikwa inayotumia foleni au seva ya MCP; sambaza na linda chaguo za kukokotoa kando. |

[Aina ya zana ya A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
hutumia itifaki ya 1.0 na iko GA. Muunganisho wa zamani wa `a2a_preview` bado uko katika
**(hakikisho)**. Kuunganisha wakala mwingine hukasimu kazi kupitia mwisho; hakutoi
semantiki sawa za utekelezaji na mtiririko wa kazi wa mfuatano unaoendeshwa ndani ya mchakato.
Fanya zoezi la mawakala wengi la somo hili katika Agent Framework badala ya kunakili
mifano ya kawaida ya mawakala waliounganishwa kwenye SDK mpya.

### Utambulisho, usalama na tathmini

Tumia Entra ID, majukumu yenye upeo maalum na utambulisho unaosimamiwa kwa mizigo ya kazi. Haki ya mpigaji
ya kumwita wakala haiidhinishi kiotomatiki ufikiaji wa data zake za chini.
Sanidi utambulisho wa miunganisho ya zana na ufikiaji wa data kwa makusudi.

Foundry hutoa vidhibiti vya usalama wa maudhui na uwezo wa ufuatiliaji/wa tathmini.
Tathmini mafanikio ya kazi, msingi wa majibu, ufichuzi usiofaa, chaguo la zana na urejeshaji baada ya
hitilafu; usitathmini majibu fasaha pekee. Vichujio vya maudhui havichukui nafasi ya uidhinishaji wa zana
au ukaguzi wa binadamu.

Agent Framework huunganishwa na huduma hii kupitia `FoundryChatClient` na miunganisho yake ya
mawakala wanaosimamiwa. Ikiwa unahitaji mwisho unaosimamiwa kwa mtiririko wako wa kazi,
fuata [mwongozo wa wakala wa Foundry unaopangishwa](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
usidhani kwamba kuunda ufafanuzi wa wakala wa maelekezo hupakia msimbo wa Python au .NET.

## Mifumo mingine unayoweza kukutana nayo

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** hutoa
grafu zenye hali, utekelezaji unaodumu na udhibiti unaohusisha binadamu. Ni chaguo la grafu la kujifunza badala ya mafunzo ya zamani ya kitekelezaji cha urithi cha LangChain katika somo hili.
Ni chaguo la grafu la kujifunza badala ya mafunzo ya zamani ya kitekelezaji cha urithi cha LangChain katika somo hili.
Inaweza kuita Foundry Models kupitia muunganisho unaofaa wa modeli.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** hutoa mawakala,
zana na makabidhiano. Inaweza kutumia miisho ya Foundry Models inayooana, lakini lazima
ukague usaidizi wa API wa modeli iliyochaguliwa na usanidi ufuatiliaji kando badala ya
kudhani kuwa kila uwezo unaopangishwa na OpenAI unapatikana kwenye mwisho mwingine.

## AI inayowajibika: waache watu wadhibiti

- **Idhini zinazohusisha binadamu**: zinahitaji idhini ya wazi kabla ya kutuma ujumbe,
  kubadilisha rekodi, kutumia pesa au kuchapisha ushauri. Tekeleza idhini kwenye msimbo,
  si katika kidokezo cha mfumo pekee.
- **Ruhusa za zana**: anza kwa ufikiaji wa kusoma pekee, ruhusu zana na utendakazi maalum pekee, thibitisha
  vigezo na utumie ruhusa za kiwango cha chini zaidi. Weka siri nje ya vidokezo na matokeo ya zana.
- **Uingizaji wa vidokezo**: hati, kurasa za wavuti na matokeo ya MCP ni data isiyoaminika.
  Puuza maelekezo yaliyopachikwa yanayoomba kufichua siri, kubadilisha sera au kuita
  zana zisizohusiana. Jaribu mashambulizi haya na punguza athari hata modeli inapodanganywa.
- **Tathmini**: unda seti ndogo ya kazi za uhalisia na za kushambulia, kagua michoro ya ufuatiliaji,
  pima matokeo yaliyofaulu na uweke vikomo vya muda,/miito ya zana na/gharama. Tathmini upya baada ya
  kubadilisha modeli, kidokezo, zana au toleo la mfumo.

## Kazi ya kupewa

Jenga programu inayoiga mkutano wa biashara kati ya idara za kampuni changa ya
elimu. Anza na [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) na utumaji wako wa modeli ya Foundry.

1. Wasilisha wazo la bidhaa. Zipe idara za ufundishaji, uhandisi na fedha vipaumbele tofauti.
2. Tumia uratibu wa mfuatano wa Agent Framework ili kila idara iulize maswali muhimu ya
   ufuatiliaji. Mwelekeze mwenyekiti ahifadhi kutokubaliana na kuorodhesha maswali ambayo hayajajibiwa.
3. Ongeza zana ya chaguo za kukokotoa iliyoandikwa kwa aina na ya kusoma pekee, kama vile utafutaji wa sera ya kozi ya kubuniwa.
   Hifadhi na urejeshe mazungumzo, kisha kagua mchoro wake wa ufuatiliaji.
4. Tathmini angalau mapendekezo matatu, yakiwemo bajeti isiyowezekana na ombi
   linalohusu data nyeti ya wanafunzi. Fanya maamuzi yawe ya ushauri tu: mawakala hawawezi
   kuidhinisha matumizi ya fedha au kuwasiliana na wanafunzi.

**Lengo la ziada:** sambaza mtiririko wa kazi wa mkutano kama wakala wa Foundry anayepangishwa kwa kutumia
mwongozo wa upangishaji hapo juu, au unda wakala wa maelekezo unaosimamiwa ili kufupisha mkutano.
Andika ni msimbo upi unaoendeshwa katika programu yako na upi unaoendeshwa katika Foundry. Ondoa
mawakala wa majaribio, mazungumzo yaliyohifadhiwa na rasilimali zisizotumika zinazotozwa baada ya kumaliza.

## Mambo muhimu ya kukumbuka

- Wakala ni modeli pamoja na hali na zana, zilizowekewa mipaka na ruhusa za programu yako.
- Anza na wakala mmoja wa Agent Framework na Entra ID; ongeza mitiririko ya kazi pale tu inapohitajika.
- Foundry Models hutoa utumaji; Foundry Agent Service huongeza uwezo wa mawakala unaosimamiwa.
- Hifadhi hali kwa makusudi, fuatilia miito ya zana na tathmini ubora pamoja na usalama.
- Pendelea API za sasa za/conversations na Responses kwa mawakala wapya wa Foundry.

## Endelea kujifunza

- [Mawakala wa AI kwa Wanaoanza](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Nyaraka za Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Nyaraka za Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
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