[![Miundo ya Chanzo Huria](../../../translated_images/sw/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Ufundishaji Zaidi wa LLM Yako

Kutumia miundo mikubwa ya lugha kujenga programu za AI zalishi huleta changamoto mpya. Jambo muhimu ni kuhakikisha ubora wa majibu (usahihi na umuhimu) wa maudhui yanayozalishwa na modeli kwa ombi fulani la mtumiaji. Katika masomo yaliyotangulia, tulijadili mbinu kama uhandisi wa vidokezo na uzalishaji ulioboreshwa kwa urejeshaji, ambazo hujaribu kutatua tatizo hili kwa _kubadilisha ingizo la kidokezo_ kwa modeli iliyopo.

Katika somo la leo, tunajadili mbinu ya tatu, **ufundishaji zaidi kwa data maalum**, ambayo hujaribu kushughulikia changamoto hii kwa _kuifundisha upya modeli yenyewe_ kwa data ya ziada. Tuchunguze maelezo yake.

## Malengo ya Kujifunza

Somo hili linafafanua dhana ya ufundishaji zaidi kwa modeli za lugha zilizofunzwa awali, linachunguza faida na changamoto za mbinu hii, na linatoa mwongozo kuhusu lini na jinsi ya kutumia ufundishaji zaidi ili kuboresha utendakazi wa modeli zako za AI zalishi.

Kufikia mwisho wa somo hili, unapaswa kuwa na uwezo wa kujibu maswali yafuatayo:

- Ufundishaji zaidi wa modeli za lugha ni nini?
- Ni lini, na kwa nini, ufundishaji zaidi ni muhimu?
- Ninawezaje kufundisha zaidi modeli iliyofunzwa awali?
- Ufundishaji zaidi una vikwazo gani?

Uko tayari? Tuanze.

## Mwongozo wa Vielelezo

Unataka kupata picha pana ya tutakayojifunza kabla hatujaanza? Tazama mwongozo huu wa vielelezo unaoeleza safari ya kujifunza ya somo hili — kuanzia kujifunza dhana kuu na sababu za ufundishaji zaidi, hadi kuelewa mchakato na mbinu bora za kutekeleza kazi hiyo. Hii ni mada ya kuvutia ya kuchunguza, kwa hiyo usisahau kutazama ukurasa wa [Nyenzo](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) kwa viungo zaidi vitakavyokusaidia katika safari yako ya kujifunza binafsi!

![Mwongozo wa Vielelezo wa Ufundishaji Zaidi wa Modeli za Lugha](../../../translated_images/sw/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Ufundishaji zaidi wa modeli za lugha ni nini?

Kwa ufafanuzi, modeli kubwa za lugha huwa _zimefunzwa awali_ kwa kiasi kikubwa cha maandishi kutoka vyanzo mbalimbali, vikiwemo intaneti. Kama tulivyojifunza katika masomo yaliyotangulia, tunahitaji mbinu kama _uhandisi wa vidokezo_ na _uzalishaji ulioboreshwa kwa urejeshaji_ ili kuboresha ubora wa majibu ya modeli kwa maswali ya mtumiaji (“vidokezo”).

Mbinu maarufu ya uhandisi wa vidokezo huhusisha kuipa modeli mwongozo zaidi kuhusu jibu linalotarajiwa, ama kwa kutoa _maagizo_ (mwongozo wa wazi) au _kuipa mifano michache_ (mwongozo usio wa moja kwa moja). Hii huitwa _ujifunzaji wa mifano michache_ lakini ina vikwazo viwili:

- Vikomo vya tokeni vya modeli vinaweza kuzuia idadi ya mifano unayoweza kutoa na kupunguza ufanisi wake.
- Gharama za tokeni za modeli zinaweza kufanya iwe ghali kuongeza mifano kwenye kila kidokezo na kupunguza unyumbufu.

Ufundishaji zaidi ni zoezi la kawaida katika mifumo ya kujifunza kwa mashine ambapo tunachukua modeli iliyofunzwa awali na kuifundisha upya kwa data mpya ili kuboresha utendakazi wake katika kazi mahususi. Katika muktadha wa modeli za lugha, tunaweza kufundisha zaidi modeli iliyofunzwa awali _kwa seti iliyochaguliwa ya mifano ya kazi au eneo mahususi la matumizi_ ili kuunda **modeli maalum** ambayo inaweza kuwa sahihi na muhimu zaidi kwa kazi au eneo hilo mahususi. Faida ya ziada ya ufundishaji zaidi ni kwamba inaweza pia kupunguza idadi ya mifano inayohitajika kwa ujifunzaji wa mifano michache, na hivyo kupunguza matumizi ya tokeni na gharama zinazohusiana.

## Ni lini na kwa nini tunapaswa kufundisha zaidi modeli?

Katika _muktadha huu_ tunapozungumzia ufundishaji zaidi, tunarejelea **ufundishaji unaosimamiwa** ambapo modeli hufundishwa upya kwa **kuongeza data mpya** ambayo haikuwa sehemu ya seti ya data ya awali ya mafunzo. Hii ni tofauti na mbinu ya ufundishaji zaidi usiosimamiwa, ambapo modeli hufundishwa upya kwa data ya awali lakini kwa vigezo tofauti vya hyperparameter.

Jambo kuu la kukumbuka ni kwamba ufundishaji zaidi ni mbinu ya kiwango cha juu inayohitaji utaalamu fulani ili kupata matokeo yanayotarajiwa. Usipofanywa kwa usahihi, huenda usilete maboresho yaliyotarajiwa, na unaweza hata kupunguza utendakazi wa modeli katika eneo unalolenga.

Kwa hiyo, kabla ya kujifunza “jinsi” ya kufundisha zaidi modeli za lugha, unahitaji kujua “kwa nini” uchague njia hii na “lini” uanze mchakato wa ufundishaji zaidi. Anza kwa kujiuliza maswali haya:

- **Kisa cha Matumizi**: Kisa chako cha _matumizi_ cha ufundishaji zaidi ni kipi? Ni kipengele gani cha modeli ya sasa iliyofunzwa awali unachotaka kuboresha?
- **Njia Mbadala**: Je, umejaribu _mbinu nyingine_ ili kufikia matokeo yanayotakiwa? Zitumiwe kuweka msingi wa kulinganisha.
  - Uhandisi wa vidokezo: Jaribu mbinu kama vile vidokezo vya mifano michache vyenye mifano ya majibu yanayofaa kwa kidokezo. Tathmini ubora wa majibu.
  - Uzalishaji Ulioboreshwa kwa Urejeshaji: Jaribu kuboresha vidokezo kwa matokeo ya hoja yaliyopatikana kwa kutafuta kwenye data yako. Tathmini ubora wa majibu.
- **Gharama**: Je, umetambua gharama za ufundishaji zaidi?
  - Uwezo wa kufundishwa zaidi — je, modeli iliyofunzwa awali inapatikana kwa ufundishaji zaidi?
  - Juhudi — za kuandaa data ya mafunzo, kutathmini na kuboresha modeli.
  - Rasilimali za kompyuta — za kuendesha kazi za ufundishaji zaidi na kusambaza modeli iliyofundishwa zaidi
  - Data — upatikanaji wa mifano ya ubora wa kutosha ili ufundishaji zaidi uwe na athari
- **Faida**: Je, umethibitisha faida za ufundishaji zaidi?
  - Ubora — je, modeli iliyofundishwa zaidi ilifanya vizuri kuliko msingi wa kulinganisha?
  - Gharama — je, inapunguza matumizi ya tokeni kwa kurahisisha vidokezo?
  - Upanuzi — je, unaweza kutumia tena modeli msingi katika maeneo mapya?

Kwa kujibu maswali haya, unapaswa kuweza kuamua kama ufundishaji zaidi ndiyo mbinu inayofaa kwa kisa chako cha matumizi. Kwa hakika, mbinu hii inafaa tu ikiwa faida zinazidi gharama. Ukiamua kuendelea, ni wakati wa kufikiria _jinsi_ unavyoweza kufundisha zaidi modeli iliyofunzwa awali.

Unataka kupata maarifa zaidi kuhusu mchakato wa kufanya uamuzi? Tazama [Kufundisha zaidi au kutofundisha zaidi](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Tunawezaje kufundisha zaidi modeli iliyofunzwa awali?

Ili kufundisha zaidi modeli iliyofunzwa awali, unahitaji kuwa na:

- modeli iliyofunzwa awali ya kuifundisha zaidi
- seti ya data ya kutumia kwa ufundishaji zaidi
- mazingira ya mafunzo ya kuendeshea kazi ya ufundishaji zaidi
- mazingira ya upangishaji ya kusambazia modeli iliyofundishwa zaidi

## Ufundishaji Zaidi kwenye Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ndipo unapofundisha zaidi, kusambaza na kudhibiti modeli maalum kwenye Azure leo (inaleta pamoja huduma zilizokuwa Azure OpenAI Studio na Azure AI Studio). Kabla ya kuanzisha kazi, ni vyema kuelewa chaguo zinazotolewa na Foundry na mbinu bora zinazopendekezwa na jukwaa. Kwa ndani, Foundry hutumia **LoRA (urekebishaji wa kiwango cha chini)** ili kufundisha modeli kwa ufanisi zaidi, na hivyo kufanya mafunzo yawe ya haraka na nafuu zaidi kuliko kufundisha upya kila uzito.

### Hatua ya 1: Chagua mbinu ya mafunzo

Foundry inasaidia mbinu tatu za ufundishaji zaidi. **Anza na SFT** — inafaa kwa hali mbalimbali zaidi.

| Mbinu | Inachofanya | Wakati wa kuitumia |
| --- | --- | --- |
| **Ufundishaji Unaosimamiwa Zaidi (SFT)** | Hufunza kwa jozi za mifano ya ingizo na/matokeo ili modeli ijifunze kutoa majibu unayotaka. | Chaguo-msingi kwa kazi nyingi: utaalamu wa eneo, utendakazi wa kazi, mtindo na toni, kufuata maagizo na kuzoea lugha. |
| **Uboreshaji wa Moja kwa Moja wa Mapendeleo (DPO)** | Hujifunza kutokana na jozi za majibu _yanayopendelewa dhidi ya yasiyopendelewa_ ili kuoanisha matokeo na mapendeleo ya binadamu. | Kuboresha ubora, usalama na ulinganifu wa majibu unapokuwa na maoni ya kulinganisha. |
| **Ufundishaji Zaidi kwa Uimarishaji (RFT)** | Hutumia ishara za zawadi kutoka kwa _wakadiriaji_ ili kuboresha mienendo changamano kwa kujifunza kwa uimarishaji. | Maeneo yenye malengo bayana na yanayohitaji hoja nyingi (hisabati, kemia, fizikia) yenye majibu sahihi na/yasiyo sahihi yaliyo wazi. Inahitaji utaalamu zaidi wa ML. |

### Hatua ya 2: Chagua kiwango cha mafunzo

Foundry hukuruhusu kuchagua jinsi na mahali mafunzo yanapoendeshwa:

- **Kawaida** — hufundisha katika eneo la rasilimali yako na huhakikisha data inabaki katika eneo hilo. Itumie pale ambapo data lazima ibaki katika eneo mahususi.
- **Kimataifa** — foleni huwa nafuu na ya haraka zaidi kwa kutumia uwezo wa kompyuta nje ya eneo lako (data na uzani hunakiliwa hadi eneo la mafunzo). Ni chaguo-msingi zuri pale ambapo si lazima data ibaki katika eneo maalum.
- **Msanidi** — gharama ya chini zaidi, kwa kutumia uwezo usiotumika bila dhamana za/SLA za muda wa kusubiri (kazi zinaweza kusitishwa na kuendelea tena). Inafaa kwa majaribio.

### Hatua ya 3: Chagua modeli msingi

> **Kizuizi cha mzunguko wa maisha (imekaguliwa tarehe 11 Desemba 2026):** Mazoezi ya `gpt-4.1-mini` SFT hayajaidhinishwa kupitia tarehe **11 Juni 2027**. Azure hutenganisha mwisho wa muda wa mafunzo (usiotangulia tarehe **14 Aprili 2027** kwa wateja waliopo) na mwisho wa muda wa usambazaji wa modeli iliyofundishwa zaidi (**14 Oktoba 2027**). Huduma ya kujifanyia ya OpenAI ya ufundishaji zaidi itazimwa tarehe **15 Desemba 2026**. Dumisha lengo la kujifunza la SFT: modeli inayounga mkono utabiri, au ufundishaji zaidi kwa uimarishaji, haichukui nafasi ya SFT moja kwa moja. Angalia [mapitio ya mzunguko wa maisha wa mtoa huduma](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) kabla ya kuanzisha kazi.

Jedwali la sasa la usaidizi wa mafunzo [linaorodhesha usaidizi mahususi wa modeli kwa SFT, DPO na RFT. Usaidizi wa mafunzo ni tofauti na usaidizi wa kutoa huduma ya matokeo: tarehe ya mwisho wa matumizi ya modeli ya utabiri si dhamana ya mafunzo.](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) ya OpenAI ni njia inayowezekana ya kuhamia SFT, lakini haijathibitishwa kuwa mbadala unaofaa. Foundry inaeleza Mafunzo Yanayodhibitiwa kwa kutumia eneo la Data au mafunzo ya Kimataifa, na

usambazaji wa serverless wa Global Standard pekee `gpt-oss-20b` ; huhitaji kuandaa GPU za mafunzo. Hata hivyo, ratiba ya mwisho wa matumizi iliyokaguliwa haithibitishi muda wa mafunzo na utoaji wa huduma ya modeli hii iliyofundishwa zaidi hadi **11 Juni 2027**; Tarehe ya toleo la utabiri haitumiki kwa **Kabla ya kuhamisha daftari la mafunzo, msimamizi anahitaji kuthibitisha muda huo wa mzunguko wa maisha, rasilimali na eneo linalostahiki kwa mafunzo, ufikiaji wa modeli iliyochaguliwa, na bajeti ya mafunzo na utoaji wa huduma. Mwongozo wa Python wa**. SFT `gpt-oss-120b` unaeleza upakiaji wa v1 wa Azure na API ya kazi. Uhamishaji pia unahitaji hatua ya wazi ya usambazaji kabla ya utabiri; kitambulisho cha modeli ya OpenAI iliyofundishwa zaidi si jina la usambazaji la Azure. Acha zoezi lililopo liwekwe alama kuwa limezuiwa hadi ukaguzi huu ukamilike badala ya kubadilisha SFT kuwa RFT bila kueleza. `gpt-oss-20b`.

Foundry inatoa aina mbili: [serverless](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) bei hutegemea matumizi, hakuna mgao wa GPU wa kudhibiti, modeli za OpenAI na zilizochaguliwa

> na **kompyuta inayodhibitiwa** (mashine pepe zako mwenyewe kupitia Azure Machine Learning kwa wigo mpana zaidi wa modeli) . Watu wengi wanapaswa kuanza na serverless. **Mbinu bora za Foundry** (Anza kwa kuweka msingi)Pima modeli msingi kwa kutumia uhandisi wa vidokezo na RAG

### kabla

- **ya kuifundisha zaidi, ili uweze kuthibitisha faida iliyopatikana..** Anza kidogo, kisha panua _Anza na mifano 50–100 ya ubora wa juu ili kuthibitisha mbinu, kisha ongeza hadi 500+ kwa matumizi ya uzalishaji. Ubora ni muhimu kuliko wingi — ondoa mifano ya ubora wa chini._ Panga data katika umbizo sahihi
- **Faili za mafunzo na uthibitishaji lazima ziwe JSONL, UTF-8.** zenye BOM
- **na ziwe chini ya MB 512, zikitumia umbizo la ujumbe la chat-completions. Jumuisha faili ya uthibitishaji kila wakati ili uweze kufuatilia mafunzo kupita kiasi..** Dumisha kidokezo cha mfumo cha mafunzo wakati wa utabiri **Tumia ujumbe uleule wa mfumo unapoiita modeli uliotumia wakati wa mafunzo.**, Tathmini vituo vya ukaguzi — usisambaze cha mwisho bila kukichunguza
- **Foundry huhifadhi vipindi vitatu vya mwisho vya mafunzo kama vituo vya ukaguzi vinavyoweza kusambazwa; chagua kinachoweza kutumika kwa ujumla zaidi kwa kufuatilia.** na usahihi wa tokeni.
- **Pima gharama ya tokeni pamoja na ubora.** unapolinganisha modeli iliyofundishwa zaidi na modeli msingi. `train_loss` / `valid_loss` Rudia mchakato kwa ufundishaji zaidi endelevu
- **Unaweza kufundisha zaidi modeli ambayo tayari ilifundishwa zaidi kwa kutumia data mpya** inatumika kwa modeli za OpenAI
- **Zingatia gharama za upangishaji.** Modeli maalum iliyosambazwa hutozwa kwa saa, na usambazaji usiotumika huondolewa baada ya siku 15 — futa usichohitaji. (Fuata mwongozo wa hatua zote kuanzia mwanzo hadi mwisho katika).
- **Kubinafsisha modeli kwa ufundishaji zaidi.** , na tazama miongozo ya

DPO [na](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)RFT [unapokuwa tayari kujaribu mbinu nyingine.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) Ufundishaji Zaidi kwa Vitendo [Nyenzo zifuatazo zinaonyesha mtiririko wa kazi wa ufundishaji zaidi kwa kutumia seti za data zilizochaguliwa. Kabla ya kuanzisha kazi ya kulipia, linganisha modeli na huduma ya upangishaji ya kila mafunzo na mapitio ya mzunguko wa maisha yaliyo hapo juu. Unahitaji akaunti kwa mtoa huduma husika, pamoja na ufikiaji wa modeli na seti za data zinazohitajika.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) Mtoa huduma

## Mafunzo

Maelezo

| OpenAI     | Jinsi ya kufundisha zaidi modeli za gumzo                                                                                                                                                                       | Jifunze kufundisha zaidi modeli ya hivi karibuni ya gumzo ya OpenAI kwa eneo mahususi, kama vile                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| “msaidizi wa mapishi”       | [kwa kuandaa data ya mafunzo, kuendesha kazi ya ufundishaji zaidi na kutumia modeli iliyofundishwa zaidi kwa utabiri.](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Microsoft Foundry (Kubinafsisha modeli kwa ufundishaji zaidi) Jifunze kufundisha zaidi modeli inayotumika kwa sasa kama vile                                                                                                                                                                                                                                              |
| kwenye Azure | [kwa kutumia Microsoft Foundry: andaa na upakie data ya mafunzo na uthibitishaji, endesha kazi ya ufundishaji zaidi, kisha sambaza na utumie modeli mpya.](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | na `gpt-4.1-mini` **kwa** .                                                                                                                                                                                                                                                                 |
| Hugging Face | [Kufanyia LLM urekebishaji maalum kwa kutumia Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Makala haya ya blogu yanakuongoza katika kuifanyia _LLM huria_ (kwa mfano: `CodeLlama 7B`) kwa kutumia [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) na maktaba ya [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) kwa kutumia seti za data [wazi](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) kwenye Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Kufanyia LLM urekebishaji maalum kwa kutumia AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (au AutoTrain Advanced) ni maktaba ya Python iliyoundwa na Hugging Face inayoruhusu kufanyia kazi nyingi urekebishaji maalum, ikiwemo urekebishaji maalum wa LLM. AutoTrain ni suluhisho lisilohitaji kuandika msimbo, na urekebishaji maalum unaweza kufanywa katika wingu lako, kwenye Hugging Face Spaces au kwenye kifaa chako. Inasaidia GUI inayotegemea wavuti, CLI na mafunzo kupitia faili za usanidi za yaml.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Kufanyia LLM urekebishaji maalum kwa kutumia Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth ni mfumo huria unaotumia urekebishaji maalum wa LLM na ujifunzaji wa kuimarisha (RL). Unsloth hurahisisha mafunzo ya ndani, tathmini na uwekaji tayari kwa kutumia [madaftari ya msimbo](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Pia inasaidia ubadilishaji wa maandishi kuwa sauti (TTS), BERT na modeli za aina nyingi. Ili kuanza, soma mwongozo wao wa hatua kwa hatua wa [Kufanyia LLM urekebishaji maalum](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Zoezi

Chagua mojawapo ya mafunzo yaliyo hapo juu na uyafuate hatua kwa hatua. _Huenda tukatengeneza nakala ya mafunzo haya katika Jupyter Notebooks kwenye repo hii kwa ajili ya marejeleo pekee. Tafadhali tumia vyanzo asili moja kwa moja ili kupata matoleo ya hivi karibuni_.

## Kazi nzuri! Endelea kujifunza.

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa mafunzo ya AI zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili uendelee kuongeza maarifa yako kuhusu AI zalishi!

Hongera!! Umekamilisha somo la mwisho kutoka mfululizo wa v2 wa kozi hii! Usiache kujifunza na kujenga. \*\*Angalia ukurasa wa [RASILIMALI](RESOURCES.md?WT.mc_id=academic-105485-koreyst) kwa orodha ya mapendekezo zaidi kuhusu mada hii pekee.

Mfululizo wetu wa masomo wa v1 pia umesasishwa kwa kazi na dhana zaidi. Kwa hivyo, chukua dakika moja kuhuisha maarifa yako — na tafadhali [shiriki maswali na maoni yako](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) ili utusaidie kuboresha masomo haya kwa ajili ya jumuiya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->