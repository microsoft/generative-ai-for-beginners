[![Video ya somo la mawakala wa AI (iliyorekodiwa kabla ya sasisho hili la Desemba 2026)](../../../translated_images/sw/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Kuunda mawakala wa AI

## Utangulizi

Mawakala wa AI huunganisha modeli ya lugha na zana na hali ya mazungumzo. Badala ya
kupendekeza tu cha kufanya, wakala anaweza kuchagua zana inayopatikana, kukagua matokeo yake na
kuamua cha kufanya baadaye. Wewe, msanidi programu, unaamua ni hatua zipi anazoweza kuchukua.

Somo hili linahusu vipengele vitatu vinavyokamilishana vya ujenzi kwenye jukwaa la Microsoft:

- **Microsoft Agent Framework**: andika na uratibu mawakala katika Python au .NET.
- **Foundry Agent Service**: tumia huduma inayosimamiwa kwa ufafanuzi wa mawakala, mazungumzo na zana.
- **Microsoft Foundry Models**: gundua na usambaze modeli ambazo mawakala wako hutumia.

Video ya awali inatambulisha mifumo ya awali. Fuata mifano iliyo hapa chini kwa
utekelezaji wa sasa. Taarifa za bidhaa na vifurushi zilikaguliwa tarehe **4 Desemba 2026**.

## Malengo ya kujifunza

Baada ya somo hili, utaweza:

- Kueleza ufafanuzi wa wakala wa **LLM + hali + zana** .
- Kuunda wakala wa Agent Framework mwenye zana ya kitendakazi yenye aina iliyobainishwa na uthibitishaji wa Microsoft Entra ID.
- Kuhifadhi hali ya mazungumzo na kuratibu mawakala kadhaa.
- Kuchagua kati ya kuendesha programu yako mwenyewe ya wakala na kutumia Foundry Agent Service.
- Kutathmini tabia ya wakala na kulinda zana kwa ruhusa na idhini ya binadamu.

## Mawakala wa AI ni nini?

**Mawakala wa AI huwezesha modeli kubwa za lugha (LLM) kutekeleza kazi kwa kuzipa ufikiaji
wa hali na zana.**

![Wakala huunganisha modeli ya lugha, hali ya mazungumzo na zana ili kutekeleza ombi la mtumiaji.](../../../translated_images/sw/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Modeli kubwa ya lugha** - Modeli hutafsiri ombi na kupendekeza hatua inayofuata.
Mifano katika orodha ya Foundry ni pamoja na `gpt-5-mini` (toleo `2025-08-07`),
`gpt-5.4-mini` (toleo `2026-03-17`) na `Llama-3.3-70B-Instruct`. Hizi
zinapatikana kwa ujumla (GA) katika
[jedwali la mzunguko wa maisha wa modeli lililokaguliwa](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA haimaanishi kuwa zinapatikana katika kila eneo au zinaoana na kila zana. Somo hili
linatumia chaguo-msingi la kozi, `gpt-5-mini`, lililosambazwa kwa jina unalochagua.

**Hali** - Historia ya mazungumzo, matokeo ya zana na data ya programu hutoa muktadha
kwa hatua inayofuata. Hali si sawa na mafunzo ya modeli, na haihifadhiwi
kiotomatiki baada ya mchakato kuanzishwa upya.

**Zana** - Vitendakazi, huduma za utafutaji, API au mawakala wengine hutekeleza kazi mahususi.
Modeli huomba zana iitwe; programu au huduma yako hutekeleza mwito huo.
Kuipa modeli zana hakuipi ruhusa ya kukwepa vidhibiti vya ufikiaji vya programu yako.

## Wakati wa kutumia mawakala

Mawakala ni muhimu pale hatua inayofuata inapotegemea taarifa zinazogunduliwa wakati wa kazi.
Msaidizi wa elimu anaweza kupata mwongozo wa kozi, kukagua mahitaji ya awali ya somo na
kumuuliza mwanafunzi swali la kufafanua. Wakala wa usaidizi anaweza kutambua tatizo na kuandaa
tiketi ili mtu aiidhinishe.

Tumia msimbo wa kawaida kwa hesabu isiyobadilika au mfuatano unaotabirika. Tumia urejeshaji na
mwito mmoja wa modeli unapohitaji tu jibu linalotegemea hati. Mawakala wengi
huongeza muda wa kusubiri, gharama na njia za kushindwa: anza na mmoja na uongeze wengine tu kwa sababu iliyo wazi.

| Unachohitaji | Sehemu inayofaa ya kuanzia | Unachosimamia |
| --- | --- | --- |
| Python maalum/mantiki ya .NET, mitiririko ya kazi iliyo wazi na zana za ndani | Microsoft Agent Framework | Programu yako, upangishaji, hifadhi ya hali na telemetria |
| Ufafanuzi wa mawakala unaosimamiwa, zana za upande wa huduma na mazungumzo | Foundry Agent Service | Usanidi wa mawakala, ufikiaji, tathmini na rasilimali zilizounganishwa; Foundry huendesha huduma ya mawakala |
| Programu iliyopo inayotegemea grafu au mfumo mwingine | Mifumo mingine, kama LangGraph | Programu yako na miunganisho ya mfumo; Foundry bado inaweza kutoa modeli |

Chaguo hizi hazizuiliani. Agent Framework inaweza kuita Foundry Agent Service,
na msimbo wa Agent Framework unaweza kufungashwa kama wakala anayepangishwa na Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
hutoa orodha ya modeli kutoka Microsoft, OpenAI na watoa huduma wengine. Kagua
kadi ya modeli ili kuona leseni yake, mzunguko wa maisha, API zinazotumika, kuita zana, maeneo na bei.
Usidhani kuwa kubadilisha jina la modeli kutahifadhi tabia ya wakala.

### Sambaza modeli na uthibitishe utambulisho

1. Fuata [usanidi wa mtoa huduma wa kozi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   na [mwongozo wa kuanza haraka wa rasilimali ya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   ili kuunda rasilimali na mradi wa Foundry katika usajili wako wa Azure.
2. Katika [orodha ya Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   chagua `gpt-5-mini` na uisambaze kwa kutumia usambazaji unaopatikana wa **Global Standard** .
   Rekodi **jina la usambazaji**, si ID ya modeli kwenye orodha pekee.
3. Nakili **endpoint ya mradi** kutoka kwenye ukurasa wa karibu/muhtasari wa mradi wako. Inaonekana kama
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Mwombe msimamizi wako jukumu la **Foundry User** ( (hapo awali **Azure AI User**) ) katika upeo unaofaa wa Foundry
   ili kuita modeli na mawakala. Kuunda rasilimali au usambazaji kunahitaji
   ruhusa za ziada; angalia [mahitaji ya awali ya mwongozo wa kuanza haraka](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Sakinisha [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   endesha `az login`, na uchague usajili unaokusudiwa kwa kutumia `az account set --subscription <subscription-id>`.
   Mifano inatumia `AzureCliCredential` ndani ya kifaa. Katika Azure, pendelea utambulisho unaosimamiwa
   uliosanidiwa kimakusudi, badala ya kipindi cha CLI cha msanidi programu.

> [!IMPORTANT]
> Foundry ni njia rahisi ya kuchunguza modeli, **si ahadi ya matumizi ya modeli bila malipo**.
> Kagua ustahiki wa majaribio, bili za usajili, gharama za modeli na zana, na viwango vya matumizi kabla ya
> kuendesha mifano. Weka bajeti na uondoe rasilimali ambazo huzihitaji tena.

### Elewa chaguo za usambazaji

**Serverless API** inamaanisha kuwa Microsoft huendesha miundombinu ya modeli. Katika
chaguo hilo, usambazaji wa **Standard** hutoza kwa kila tokeni, ilhali usambazaji wa **Provisioned** hutenga
uwezo wa kuchakata. Chaguo za Global, Data Zone na zinazotegemea jiografia huathiri
mahali ambapo modeli huchakata maombi. Kwa kawaida uwezo wa Provisioned hauhitajiki kwa zoezi hili.
Kompyuta inayosimamiwa ni chaguo tofauti kwa modeli zinazohitaji uwezo maalum wa kompyuta.
Angalia [ulinganisho wa aina za usambazaji](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, toleo la `2025-11-18`, linapatikana kwa ujumla na huchagua kati ya modeli za msingi
zinazotumika. Haliondoi hitaji la kukagua uoanifu wa zana au kutathmini matokeo.
Tumia usambazaji maalum kwa somo hili ili kulinganisha matokeo kwa urahisi zaidi.

> [!NOTE]
> **Ulitumia GitHub Models hapo awali? Hivi ndivyo unavyohama.** Huduma hiyo ilisitishwa tarehe
> **30 Julai 2026**, pamoja na API yake ya kutumia modeli. Unda mradi wa Foundry, sambaza
> modeli, badilisha endpoint na ubadilishe tokeni ya zamani ya ufikiaji wa modeli kwa
> uthibitishaji wa Entra ID. Ondoa siri ya zamani ya ufikiaji wa modeli katika mazingira yako.
> Angalia [mwongozo rasmi wa uhamishaji](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ufuatao ni ulinganisho wa uhamishaji, **si mfano wa zamani unaoweza kuendeshwa**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Mfano kamili wa [ufikiaji wa modeli](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) hupakia `.env`, huthibitisha utambulisho,
huita modeli iliyosambazwa na kufunga wateja wake. Endpoint za mradi na za rasilimali
ni tofauti: usiongeze njia ya mradi kwenye endpoint ya rasilimali kwa kubahatisha.

**Chaguo la ufunguo wa API:** sampuli zilizopo za kozi zinazotumia endpoint ya `/openai/v1/`
rasilimali zinaweza kupitisha ufunguo kutoka `AZURE_INFERENCE_CREDENTIAL` kwa mteja wa OpenAI.
Hili si chaguo-msingi hapa. Usipitishe ufunguo kama kitambulisho cha Entra au kudhani kuwa
ufunguo wa rasilimali unatoa ufikiaji wa API za usimamizi wa mawakala wa mradi.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ni mfumo wa Microsoft wa chanzo huria kwa mawakala na mitiririko ya kazi ya mawakala wengi katika Python na
.NET. Ni sehemu ya kuanzia inayopendekezwa na Microsoft inayotanguliza msimbo kwa somo hili.
Mfumo huu huendeshwa katika programu yako; kuuchagua hakupangishi kiotomatiki
msimbo wako wala kuhifadhi hali yako.

### Sanidi somo hili

Tumia **Python 3.11+**. Ingawa baadhi ya SDK za Foundry zinatumia Python 3.10, vifurushi vya sasa vya
Agent Framework vinahitaji 3.11 au toleo jipya zaidi. Vitegemezi hivi vya somo
havibadilishi mahitaji ya Python kwa sehemu nyingine za kozi.

Kutoka `17-ai-agents`, unda na uwashe mazingira pepe kwa kutumia
[maelekezo ya usanidi wa ndani](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), kisha endesha:

```bash
python -m pip install -r python/requirements.txt
```

Nakili [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) kwenda `.env` **katika saraka ya somo hili**, kisha weka
`FOUNDRY_PROJECT_ENDPOINT` na `FOUNDRY_MODEL` kuwa endpoint ya mradi wako na jina
la usambazaji. Hakuna ufunguo wa API wa modeli unaohitajika. Skripti za Python hupakia faili hii hasa bila
kubatilisha vigezo vya mazingira vilivyopo.

Mifano inafunga matoleo ya `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` na
`python-dotenv==1.2.4`. Kagua
[kifurushi cha PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
na [hazina ya chanzo](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
kabla ya kusasisha: matoleo ya vifurushi si sawa yote.

### Wakala mmoja mwenye zana ya kitendakazi yenye aina iliyobainishwa

Endesha [mfano kamili wa Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Kitendakazi cha `get_course_policy(topic: str) -> str` hurejesha sera fupi ya elimu
ya kubuni iliyoandikwa wazi. Dekoreta ya `@tool` , aina ya kigezo na maelezo ya kitendakazi
huifafanua zana kwa modeli. `FoundryChatClient` huunganisha kwenye mradi wako kwa kutumia
`AzureCliCredential`; `Agent` hushughulikia mzunguko wa kuita zana.

Hii ni zana ya kusoma pekee yenye maudhui yasiyobadilika, si huduma halisi ya sera za shule.
Katika programu halisi, hakiki hoja za zana na utekeleze ruhusa za mtumiaji
aliyeingia ndani ya zana, bila kutegemea maagizo ya modeli.

Kwa mfano sawa wa .NET, sakinisha **.NET 8 SDK au toleo jipya zaidi**, kisha, kutoka
`17-ai-agents`, endesha:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) hutumia `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` na `DefaultAzureCredential`, na hupakia faili ileile ya somo `.env`.
Faili ya [mradi](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) inafunga matoleo ya `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 na `dotenv.net` 4.2.0.
Kifurushi cha [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
huleta vitegemezi vya msingi vya Agent Framework.

### Mazungumzo, vipindi na uhifadhi

Mafunzo ya zamani huita kontena la mazungumzo *thread*. Katika API ya sasa ya Agent
Framework linaitwa **AgentSession**. Tumia tena kipindi katika hatua mbalimbali; vinginevyo
swali la kufuatilia linaweza kukosa muktadha.

Mfano wa Python huunda kipindi kwa kutumia `agent.create_session()`, huendesha hatua mbili,
hukibadilisha kuwa data inayoweza kuhifadhiwa kwa kutumia `session.to_dict()` na kukirejesha kwa kutumia `AgentSession.from_dict()`.
Uendeshe tena ili kuendelea na kipindi kilichohifadhiwa. Mfano sawa wa .NET huunda kipindi kwa kutumia
`CreateSessionAsync()`, hukibadilisha kuwa data inayoweza kuhifadhiwa kwa kutumia `SerializeSessionAsync()` na kukirejesha kwa kutumia
`DeserializeSessionAsync()`.

Mifano huhifadhi hali katika saraka ya `.state` ya somo inayopuuzwa. Hii ni
kwa urahisi wa kufundishia, **si muundo wa uhifadhi wa watumiaji wengi**. Linda na usimbue kwa njia fiche
hifadhi ya uzalishaji, weka vikomo vya muda wa kuhifadhi, na kagua umiliki wa mtumiaji/tenant kabla ya
kuendeleza mazungumzo. Kipindi cha ndani kinaweza kurejelea historia ya upande wa huduma; kuhifadhi
rejea hiyo si nakala huru ya akiba ya data ya huduma.
Angalia [mwongozo wa kuhifadhi vipindi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP na zana zinazopangishwa

Mfano wa [zana za hiari](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) unaonyesha chaguo mbili tofauti:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** hutekeleza Python katika mazingira yanayosimamiwa na huduma, si kwenye
kompyuta yako. Inaweza kukokotoa takwimu au kutengeneza chati, na ina gharama tofauti za zana.
Mfano unatumia `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** huwezesha ufikiaji wa zana kupitia kiolesura sanifu.
`FoundryChatClient.get_mcp_tool()` huiagiza Foundry kuita seva ya mbali ya MCP.
Mfano unaruhusu tu `microsoft_docs_search` kwenye seva ya umma ya Microsoft Learn
na unaruhusu wazi utekelezaji wa kiotomatiki wa utafutaji huo wa kusoma pekee. Hautoi
ufikiaji wa zana zozote au data ya faragha. Seva ya mbali ya MCP bado inahitaji
mtu wa kuiendesha: *utekelezaji wa zana* unaopangishwa haumaanishi kuwa Foundry hupangisha kila
seva ya MCP ya wahusika wengine.

Kwa zana zinazobadilisha hali au data, hitaji idhini na tekeleza mchakato kamili wa kuomba na kupokea idhini
kabla ya utekelezaji. Usitumie kamwe idhini ya jumla ya kiotomatiki kwa seva ya MCP isiyoaminika.
Angalia [zana za MCP zinazopangishwa](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Mitiririko ya kazi ya mawakala wengi

Vijenzi vya sasa vya uratibu vya Python ni `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` na `GroupChatBuilder` katika `agent_framework.orchestrations`.
Uchakataji wa mfuatano hupitisha muktadha katika mkondo wa hatua; uchakataji sambamba husambaza
kazi; handoff huhamisha udhibiti; group chat huratibu majadiliano ya pamoja.
Tazama [mafunzo ya mtiririko wa kazi mfululizo](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
kabla ya kuongeza miundo changamano zaidi.

[Mfano kamili wa mkutano wa biashara](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) unatumia mtiririko
wa kazi mfululizo: kiongozi wa ufundishaji, kiongozi wa uhandisi, kisha mwenyekiti. Kila mshiriki huona
majadiliano yaliyotangulia, na mwenyekiti hufupisha maswali ambayo hayajatatuliwa badala ya
kujifanya kuwa uamuzi wa biashara umeidhinishwa.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Ufuatiliaji wa OpenTelemetry

Wakala wa Python na mtiririko wa kazi hutumia `configure_otel_providers()`. Ili kukagua vifuatiliaji
ndani ya kompyuta yako, weka `ENABLE_CONSOLE_EXPORTERS=true` katika `.env` ya somo. Kwa mkusanyaji,
sanidi `OTEL_EXPORTER_OTLP_ENDPOINT` na uthibitishaji unaofaa wa kisafirishaji data.
Acha kunasa maudhui nyeti kumezimwa: vidokezo, data ya wanafunzi na matokeo ya zana
huenda yakawa na taarifa binafsi.

Kuunganisha Application Insights na mradi wa Foundry **hakufanyi** programu yako ya ndani iwekwe
zana za ufuatiliaji kiotomatiki. Sanidi kisafirishaji data cha programu yako ili kutuma
vifuatiliaji vyake, na utumie ufuatiliaji/tathmini ya Foundry kukagua chaguo za zana, hitilafu, muda wa kusubiri,
gharama na ubora wa majibu. Fuata [mwongozo wa ufuatiliaji wa Python na .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ni jukwaa linalosimamiwa la kuunda, kusambaza na kuendesha mawakala. **Wakala wa
kidokezo** huhifadhi ufafanuzi wenye matoleo (muundo, maagizo na zana) katika Foundry.
**Wakala mwenyeji** hufungasha msimbo wako mwenyewe ili uendeshwe kwenye miundombinu inayosimamiwa na Foundry.
**Wakala wa muda**, kama mfano wetu wa Agent Framework, huhifadhi ufafanuzi wake
katika programu yako huku ukitumia API ya Responses ya mradi wa Foundry.

Chagua wakala wa kidokezo unaosimamiwa pale ambapo muundo, maagizo na zana zinazosimamiwa
zinatosha. Chagua mchakato wako mwenyewe wa Agent Framework unapohitaji mantiki maalum ya programu,
zana za ndani au udhibiti wa upangishaji. Njia hizi zinaweza kutumia modeli na
zana za upande wa huduma kwa pamoja; si SDK zinazoshindana.

### Unda wakala katika mradi

Katika lango la Foundry, fungua mradi wako na ukurasa wake wa **Agents**, unda wakala wa kidokezo,
chagua uwekaji wako, ongeza maagizo na ujaribu kwenye uwanja wa majaribio.
Ongeza tu zana na miunganisho inayohitajika. Majina kwenye lango yanaweza kubadilika; 
[mwongozo wa haraka wa wakala wa kidokezo](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
una hatua za sasa.

Kwa njia sawa kupitia SDK:

```bash
python python/managed_agent.py
```

[Mfano kamili](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) unatumia `AIProjectClient`,
`PromptAgentDefinition` na `project.agents.create_version()`. Unaunda
wakala wa ufundishaji mwenye jina la kipekee, kuelekeza waziwazi mwisho wake wa Responses kwenye toleo jipya,
kutekeleza zamu mbili na kufuta mazungumzo yake, majibu na wakala wa muda
baadaye. Haufanyi uwekaji wa zana yako ya utendaji ya ndani:
msimbo wa ndani lazima ubaki kwa mpigaji au upangishwe kando.

### Ujumbe na mzunguko wa utekelezaji

Kwa **mawakala wapya**, unda toleo la wakala, unda **mazungumzo**, na tuma
ingizo kwa kutumia **Responses**. Mazungumzo huhifadhi ujumbe na vipengee vingine, ikiwemo
miito/matokeo ya zana; jibu huwakilisha utekelezaji na matokeo yake. Tumia tena
kitambulisho cha mazungumzo kwa ufuatiliaji. Jibu linalohitaji zana ya ndani au idhini halijakamilika
hadi mpigaji atoe matokeo au idhini iliyoombwa.

Bado unaweza kukutana na **nyuzi, ujumbe na utekelezaji** katika *Foundry (classic)*:
unda nyuzi, ongeza ujumbe wa mtumiaji, unda utekelezaji, shughulikia hatua zinazohitajika na
kagua kukamilika/kushindwa kabla ya kusoma ujumbe wa msaidizi. Usichanganye
vipengee hivyo vya SDK au miito ya mzunguko wa utekelezaji na mifano ya sasa ya conversations/Responses.
Uendelezaji mpya hapa hufuata
[mwongozo wa haraka wa API ya Responses ya mradi](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Zana na miunganisho iliyojengewa ndani

Zifuatazo ni njia za zana za GA katika nyaraka za sasa, isipokuwa pale ambapo
zimewekewa alama wazi ya hakikisho. Angalia mahitaji ya modeli/eneo ya kila
zana na ruhusa za muunganisho; huduma kuwa GA haimaanishi kila kipengele husika ni GA.


| Zana | Madhumuni na mipaka ya upatikanaji |
| --- | --- |
| [Utafutaji wa faili](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pata taarifa kutoka faili zilizopakiwa/hifadhi za vekta; dhibiti ruhusa za upakiaji na gharama za hifadhi. |
| [Mkalimani wa msimbo](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Tekeleza Python katika mazingira yanayosimamiwa; gharama za ziada zinatumika. |
| [Kutegemeza majibu kwa Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Tegemeza majibu kwa taarifa za wavuti ya umma na uhifadhi marejeo. Bing Custom Search ni **(hakikisho)** na haitumiki hapa. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Pata taarifa kutoka faharasa ya utafutaji iliyounganishwa; rasilimali ya utafutaji na ruhusa zake za data bado ni jukumu lako. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Fichua utendakazi kutoka vipimo vya OpenAPI vinavyotumika; sanidi uthibitishaji na uweke vizuizi kwa utendakazi. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Unganisha seva za zana za mbali kwa kutumia orodha za wazi za ruhusa na sera za idhini. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Unganisha mantiki ya biashara uliyopangisha kupitia zana iliyorekodiwa inayotegemea foleni au seva ya MCP; sambaza na ulinde utendakazi kando. |

[Aina ya zana ya A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
inatumia itifaki ya 1.0 na ni GA. Muunganisho wa zamani wa `a2a_preview` bado ni
**(hakikisho)**. Kuunganisha wakala mwingine hukasimu kazi kupitia mwisho; hakutoi
semantiki zilezile za utekelezaji kama mtiririko wa kazi mfululizo unaoendeshwa ndani ya mchakato.
Fanya zoezi la mawakala wengi la somo hili katika Agent Framework badala ya kunakili
mifano ya kawaida ya mawakala waliounganishwa kwenye SDK mpya.

### Utambulisho, usalama na tathmini

Tumia Entra ID, majukumu yenye upeo maalum na utambulisho unaosimamiwa kwa mizigo ya kazi. Haki ya mpigaji
ya kuitisha wakala haiidhinishi kiotomatiki ufikiaji wa data zake za chini.
Sanidi utambulisho wa miunganisho ya zana na ufikiaji wa data kwa makusudi.

Foundry hutoa vidhibiti vya usalama wa maudhui na uwezo wa ufuatiliaji/tathmini.
Tathmini mafanikio ya kazi, ulinganifu na vyanzo, ufichuaji usiofaa, chaguo la zana na
urejeshaji baada ya hitilafu, si majibu fasaha pekee. Vichujio vya maudhui havichukui nafasi ya uidhinishaji wa zana
au ukaguzi wa binadamu.

Agent Framework huunganishwa na huduma hii kupitia `FoundryChatClient` na
miunganisho yake ya mawakala wanaosimamiwa. Ikiwa unahitaji mwisho unaosimamiwa kwa mtiririko wako mwenyewe wa kazi,
fuata [mwongozo wa wakala mwenyeji wa Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
usidhani kuwa kuunda ufafanuzi wa wakala wa kidokezo kunapakia msimbo wa Python au .NET.

## Miundo mingine unayoweza kukutana nayo

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** hutoa
grafu zenye hali, utekelezaji endelevu na udhibiti unaohusisha binadamu. Ni chaguo linalotegemea grafu
la kujifunza badala ya mafunzo ya zamani ya kiteketezaji cha urithi cha LangChain katika somo hili.
Inaweza kuita Foundry Models kupitia muunganisho unaofaa wa modeli.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** hutoa mawakala,
zana na makabidhiano. Inaweza kutumia miisho ya Foundry Models inayoendana, lakini lazima
uangalie usaidizi wa API wa modeli iliyochaguliwa na usanidi ufuatiliaji kando badala ya
kudhani kuwa kila uwezo unaopangishwa na OpenAI unapatikana kwenye mwisho mwingine.

## AI inayowajibika: wadhibiti watu

- **Idhini inayohusisha binadamu**: hitaji idhini ya wazi kabla ya kutuma ujumbe,
  kubadilisha rekodi, kutumia pesa au kuchapisha ushauri. Tekeleza idhini katika msimbo,
  si kwenye kidokezo cha mfumo pekee.
- **Ruhusa za zana**: anza kwa ufikiaji wa kusoma pekee, ruhusu zana na utendakazi maalum tu, thibitisha
  hoja na utumie ruhusa za chini kabisa. Weka siri nje ya vidokezo na matokeo ya zana.
- **Uingizaji wa vidokezo**: hati, kurasa za wavuti na matokeo ya MCP ni data zisizoaminika.
  Puuza maagizo yaliyopachikwa ya kufichua siri, kubadilisha sera au kuita
  zana zisizohusiana. Jaribu mashambulizi haya na uweke mipaka ya athari hata modeli inapodanganywa.
- **Tathmini**: tengeneza seti ndogo ya kazi halisi na za kiadui, kagua vifuatiliaji,
  pima matokeo yaliyofanikiwa na weka vikomo vya muda/miito ya zana/gharama. Tathmini tena baada ya
kubadilisha modeli, kidokezo, zana au toleo la mfumo.

## Kazi ya kufanya

Unda programu inayoiga mkutano wa biashara kati ya idara za kampuni changa ya
elimu. Anza na [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) na uwekaji wako wa modeli ya Foundry.

1. Wasilisha wazo la bidhaa. Zipe idara za ufundishaji, uhandisi na fedha vipaumbele tofauti.
2. Tumia uratibu mfululizo wa Agent Framework ili kila idara iulize maswali ya maana
   ya ufuatiliaji. Mwambie mwenyekiti ahifadhi tofauti za maoni na aorodheshe maswali ambayo hayajajibiwa.
3. Ongeza zana ya utendakazi iliyoainishwa kwa aina ya data na ya kusoma pekee, kama vile kutafuta sera ya kozi ya kubuni.
   Hifadhi na urejeshe mazungumzo, kisha ukague kifuatiliaji chake.
4. Tathmini angalau mapendekezo matatu, yakiwemo bajeti isiyo halisi na ombi
   linalohusisha data nyeti ya mwanafunzi. Fanya maamuzi yawe ya ushauri: mawakala hawawezi
   kuidhinisha matumizi ya fedha au kuwasiliana na wanafunzi.

**Lengo la ziada:** sambaza mtiririko wa kazi wa mkutano kama wakala mwenyeji wa Foundry kwa kutumia
mwongozo wa upangishaji hapo juu, au unda wakala wa kidokezo unaosimamiwa ambao hufupisha mkutano.
Andika ni msimbo upi unaoendeshwa kwenye programu yako na upi unaoendeshwa katika Foundry. Ondoa
mawakala ya majaribio, mazungumzo yaliyohifadhiwa na rasilimali zinazotozwa zisizotumika unapomaliza.

## Mambo muhimu ya kukumbuka

- Wakala ni modeli pamoja na hali na zana, vinavyowekewa mipaka na ruhusa za programu yako.
- Anza na wakala mmoja wa Agent Framework na Entra ID; anzisha mitiririko ya kazi pale tu inapohitajika.
- Foundry Models hutoa uwekaji; Foundry Agent Service huongeza uwezo wa mawakala wanaosimamiwa.
- Hifadhi hali kwa makusudi, fuatilia miito ya zana na tathmini ubora pamoja na usalama.
- Kwa mawakala wapya wa Foundry, pendelea API za sasa za conversations/Responses.

## Endelea kujifunza

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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