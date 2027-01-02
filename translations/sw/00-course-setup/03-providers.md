# Kuchagua na Kusanidi Mtoa Huduma wa LLM 🔑

Kazi za mazoezi **zinaweza** pia kusanidiwa ili zitumie usambazaji mmoja au zaidi wa Modeli Kubwa ya Lugha (LLM) kupitia mtoa huduma anayetumika kama OpenAI, Azure au Hugging Face. Hawa hutoa _mwisho wa huduma unaopangishwa_ (API) ambayo tunaweza kufikia kupitia programu kwa kutumia vitambulisho sahihi (ufunguo au tokeni ya API). Katika kozi hii, tunajadili watoa huduma hawa:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) yenye modeli mbalimbali ikiwemo mfululizo mkuu wa GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) kwa modeli za OpenAI zinazolenga utayari wa matumizi ya biashara
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kwa modeli kutoka OpenAI, Meta, Mistral, Cohere, Microsoft na wengine, zenye uthibitishaji wa Microsoft Entra ID au ufunguo wa API wa rasilimali kulingana na usaidizi wa mwisho wa huduma
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) kwa modeli huria na seva ya inference
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) au [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) kwa inference kwenye kifaa baada ya upakuaji wa awali, ikiwa na ukaguzi tofauti wa usaidizi wa/muda wa utekelezaji wa modeli

**Utahitaji kutumia akaunti zako mwenyewe kwa mazoezi haya**. Kazi za mazoezi ni za hiari, kwa hivyo unaweza kuchagua kusanidi mtoa huduma mmoja, wote au hakuna kulingana na mambo yanayokuvutia. Mwongozo wa kujisajili:

| Usajili | Gharama | Ufunguo wa API | Mazingira ya majaribio | Maoni |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Bei](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Kulingana na mradi](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Bila msimbo, wavuti](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Modeli nyingi zinapatikana |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Bei](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Mwanzo wa haraka wa SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Mwanzo wa haraka wa Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Lazima uombe ufikiaji mapema](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Bei](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Usanidi wa mradi](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Mazingira ya majaribio ya Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Usajili wa Azure unahitajika; angalia gharama za zana za modeli/ustahiki wa majaribio na viwango vya juu |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Bei](https://huggingface.co/pricing) | [Tokeni za ufikiaji](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ina modeli chache](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Huendeshwa kwenye kifaa chako; maunzi/na nafasi ya kuhifadhi vinahitajika | Haihitajiki | [CLI ya ndani](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Toleo la hakikisho; inference nje ya mtandao baada ya kupakua, si sawa na API ya wingu |
| | | | | |

Fuata maelekezo yaliyo hapa chini ili _usanidi_ hazina hii itumike na watoa huduma mbalimbali. Kazi za mazoezi zinazohitaji mtoa huduma mahususi zitakuwa na mojawapo ya lebo hizi katika jina la faili:

- `aoai` - inahitaji mwisho wa huduma na ufunguo wa Azure OpenAI
- `oai` - inahitaji mwisho wa huduma na ufunguo wa OpenAI
- `hf` - inahitaji tokeni ya Hugging Face
- `githubmodels` - kiambishi awali cha jina la faili la zamani; sampuli hizi hutumia Microsoft Foundry Models. Nyingi zinahitaji ufunguo; hati ya pekee ya mapishi ya Python ya Somo la 06 pia inasaidia Entra ID.

Unaweza kusanidi mtoa huduma mmoja, hakuna au wote. Kazi zinazohusiana zitaripoti hitilafu tu ikiwa vitambulisho vinakosekana.

## Mapitio ya mzunguko wa maisha wa modeli

Kabla ya kusambaza, hakikisha modeli uliyochagua itaendelea kupatikana kwa muda unaouhitaji. **Kuondolewa kwa matumizi** kunaweza kuwazuia wanafunzi wapya kusambaza modeli hata kama usambazaji uliopo bado unafanya kazi; **kusitishwa** hukomesha inference. Mapitio haya yalikaguliwa tarehe **11 Desemba 2026** kwa kipindi cha kujifunza kinachoishia **11 Juni 2027**.

Chaguo zilizo hapa chini zinatumia taarifa zilizochapishwa kwa sasa, si ahadi kwamba watoa huduma hawatatoa matangazo mapya. Azure na OpenAI ya moja kwa moja zina ratiba tofauti. Angalia modeli mahususi **toleo**, huduma ya upangishaji, eneo na aina ya usambazaji (namna Azure inavyotoa na kutoza modeli yako), badala ya kutegemea jina la modeli pekee.

| Njia ya sampuli | Chaguo au kizuizi kilichopo | Matokeo ya mapitio |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, toleo `2026-09-22` | **Inaungwa mkono na kipindi cha kawaida cha sera cha mzunguko wa maisha; ukaguzi mdogo wa moja kwa moja ulifaulu.** Uzinduzi wake wa GA uliothibitishwa tarehe **22 Septemba 2026** pamoja na sera ya Azure ya miezi kumi na miwili vinatoa **kikomo cha kuondolewa kwa matumizi kinachokokotolewa kwa sera cha 22 Septemba 2027**. Kando na hilo, kusitishwa kulikopangwa ni tarehe **11 Machi 2028**, kunaothibitishwa na ratiba na Models API. Tarehe zote mbili ni baada ya tarehe ya mwisho ya mapitio; tarehe za mzunguko wa maisha hazithibitishi maabara nzima. Tazama upeo wa ukaguzi wa haraka hapa chini. |
| Mazoezi ya Temperature, masomo ya 04/06 | `gpt-6-luna` kupitia Chat Completions | Weka `reasoning_effort="none"` na utumie `max_completion_tokens`. Vidhibiti vya sampuli bado ni sehemu ya zoezi; hili si kanuni ya jumla kwa modeli zote za reasoning. |
| Maandishi ya OpenAI ya moja kwa moja, Responses API | `gpt-6-luna` | Inatumika bila tangazo la kufungwa katika ratiba iliyokaguliwa; hili pekee **halithibitishi miezi sita bila kuondolewa kwa matumizi**. OpenAI ya moja kwa moja `gpt-5-mini` hufungwa tarehe **11 Desemba 2026**, tofauti na ratiba ya Azure. |
| Azure embeddings, ikiwemo somo la 20 | `text-embedding-3-small`, toleo `1` | Kwa sasa ni GA; kusitishwa kumepangwa **9 Februari 2028** kunasaidia kipindi cha inference kwa usajili unaosambaza modeli huku ukiwa na ustahiki. **Upatikanaji kwa usajili mpya katika kipindi chote cha kujifunza bado haujathibitishwa.** Kuongezwa kwa tarehe ya kusitishwa hakuongezi ufikiaji kwa wateja wapya. Tumia usambazaji mmoja na vipimo vinavyolingana kwa hati na hoja; jenga upya kila vekta na faharasa iliyohifadhiwa unapobadilisha modeli. |
| Uzalishaji wa picha, somo la 09 | Python/TypeScript: `gpt-image-2.5-flare` kupitia v1 Images API | **Umezuiwa kwa kipindi kali cha mzunguko wa maisha; uhamishaji nje ya mtandao pekee.** Ratiba ya Azure inaorodhesha toleo `2026-09-09` na kusitishwa **9 Septemba 2027**, ilhali rejeleo la API linaorodhesha muhtasari `2026-09-08`; hivi haviwezi kubadilishana. Hakuna ingizo la Flare lililopatikana kwenye katalogi ya eneo ya rasilimali iliyokaguliwa. OpenAI ya moja kwa moja inaorodhesha muhtasari `gpt-image-2.5-flare-2026-09-08` bila tangazo la kufungwa, lakini modeli za picha zina notisi ya chini kabisa ya miezi mitatu kabla ya kusitishwa. Njia ya .NET SDK bado haijathibitishwa. |
| Mafunzo ya SFT, somo la 18 | Yaliyopo `gpt-4.1-mini` zoezi | **Limezuiwa.** Urekebishaji mzuri wa kujihudumia wa OpenAI ya moja kwa moja unafungwa tarehe **15 Desemba 2026**. Azure inaorodhesha kusitishwa kwa mafunzo kuanzia tarehe hii au baadaye: **14 Aprili 2027** (wateja waliopo) na kusitishwa kwa usambazaji uliorekebishwa vizuri tarehe **14 Oktoba 2027**; hizi ni dhamana tofauti. Modeli ya inference pekee si mbadala wa SFT. |
| Uzalishaji wa Mistral, somo la 20 | Mazoezi yaliyopo ya Mistral Small/na Large | **Yamezuiwa.** `mistral-small-2503` limeondolewa kwenye matumizi na litasitishwa **15 Februari 2027**. `Mistral-Large-3` ni toleo la hakikisho lisilo na tarehe iliyochapishwa ya kusitishwa. Mbadala wa Small uliopendekezwa hutumia kompyuta inayosimamiwa na haujathibitishwa kuwa mbadala wa moja kwa moja. |
| Inference inayopangishwa ya Meta, somo la 21 | Matoleo yaliyopo ya Llama 3.3/4 | **Yamezuiwa.** Matoleo haya yanayopangishwa yatasitishwa tarehe **3 Februari 2027**. Kubadilisha Meta na mchapishaji mwingine kungebadilisha lengo la somo. |
| Mifano mingine ya katalogi inayopangishwa | Familia ya Phi-4; Cohere v3 embeddings | **Si mbadala kwa kipindi hiki.** Matoleo ya Phi-4 yanayopangishwa yatasitishwa **17 Januari 2027**; Matoleo ya Cohere v3 embedding yatasitishwa **15 Februari 2027**. Tarehe hizi hazihusu uzani uliopakuliwa na kuhifadhiwa ndani ya kifaa. |
| Modeli zilizopakuliwa/tokenizer, somo la 19 na sehemu za ndani za 20/21 | Uzani wa modeli na faili za tokenizer za ndani | Kusitishwa kwa toleo linalopangishwa **hakumaanishi** kusitishwa kwa vipakuliwa hivi. Thibitisha leseni, maunzi na muda wa utekelezaji wa ndani kando; upatikanaji endelevu wa upakuaji haujathibitishwa hapa. |
| Utambuzi wa Foundry Local, somo la 19 | CLI `0.14.0`, iliyoakibishwa `Phi-4-mini-instruct-generic-cpu:5` | CLI na maombi ya maandishi ya OpenAI SDK yalirudisha majibu yasiyo tupu. **Idhini ya usaidizi wa miezi sita bado imezuiwa:** CLI/na REST API ziko katika toleo la hakikisho, na nyaraka zake zinaruhusu mabadiliko yanayoweza kuvunja utangamano bila notisi. Huu ni ushahidi wa njia ya maandishi ya sasa, si ahadi ya mzunguko wa maisha au uthibitisho wa somo zima. |

Kwa kulinganisha, Azure `gpt-5-mini` toleo `2025-08-07` kwa sasa ni GA na
kusitishwa kwa inference kumepangwa **13 Julai 2027**. Tarehe hiyo ni baada ya tarehe ya mwisho ya mapitio,
lakini haibainishi lini kuondolewa kwa matumizi kwa wateja wapya kunaanza. OpenAI ya moja kwa moja
ilitangaza kuondolewa kwa matumizi kwa `gpt-5-mini` / `gpt-5-mini-2025-08-07` tarehe **11 Juni 2026**
na inaorodhesha kufungwa tarehe **11 Desemba 2026**. Ratiba moja haiwezi kuchukua nafasi
ya nyingine. Modeli za OpenAI zinazotumika kwa madhumuni ya jumla zina notisi ya chini kabisa ya miezi sita kabla ya
kusitishwa, isipokuwa kwa masuala ya usalama/na uzingatiaji; hii si ahadi
kwamba hakuna tangazo la kuondolewa kwa matumizi litakalotolewa.

Ukaguzi wa awali wa kusoma pekee haukupata usambazaji wa modeli. Baada ya idhini tofauti,
**maombi 7 ya maandishi na 4 ya embedding yalifaulu** katika ukaguzi mdogo wa moja kwa moja kwa kutumia usambazaji wa muda wa
Azure `gpt-6-luna` na `text-embedding-3-small` . **Ukaguzi wa haraka** ni
jaribio dogo lenye muda mfupi la tabia iliyochaguliwa, si utekelezaji kamili wa somo. Usambazaji wote wa muda
ulifutwa baada ya majaribio.

Ukaguzi huu ulijaribu mapishi ya Somo la 06 yasiyohitaji ufunguo, visaidizi vilivyochaguliwa vya Somo la 04
, ulinganisho wa embedding wa Somo la 08, na majaribio madogo ya API ya mazungumzo/.
Haya **hayathibitishi** njia zote za sampuli, daftari zima, sampuli za TypeScript
au kozi nzima. Ukaguzi wa visaidizi vya daftari ulitumia kiteja cha Entra ID
kilichotolewa na kiendesha majaribio, si visanduku vyake vya usanidi vinavyotumia ufunguo. Mipangilio inayotumia ufunguo
bado haiendani na rasilimali ambazo funguo za API zimezimwa isipokuwa ibadilishwe
kando. Weka maelezo halisi ya akaunti, rasilimali na mwisho wa huduma kuwa ya faragha unaposhiriki
matokeo.

Tumia pamoja [ratiba ya kusitishwa ya Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [na sera ya mzunguko wa maisha](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), pamoja na [kuondolewa kwa matumizi kwa OpenAI ya moja kwa moja](https://developers.openai.com/api/docs/deprecations) . Sera ya kawaida ya Azure huanza kuondolewa kwa matumizi baada ya miezi 12 na kusitisha baada ya miezi 18, kukiwa na vighairi mahususi kwa mchapishaji. Usikokotoe tarehe sahihi ya kuondolewa kwa matumizi kutokana na mfuatano wa toleo la modeli au kudhani kuwa tarehe ya kusitishwa iliyoongezwa inaongeza ufikiaji kwa wateja wapya.

Kwa Azure Luna, [tangazo rasmi la uzinduzi wa GA](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) linathibitisha **22 Septemba 2026** bila kutegemea mfuatano wa toleo. Kuongeza miezi kumi na miwili ya sera kunatoa **22 Septemba 2027**. . Hiki ni kikomo kinachotokana na sera, si tarehe ya kuondolewa kwa matumizi ya modeli mahususi iliyochapishwa kando. Weka tarehe iliyopangwa ya kusitishwa ya **11 Machi 2028** kando badala ya kuikokotoa upya. Ahadi za sera ya kawaida ni ushahidi wa kutosha wa kupanga kwa mapitio haya; haziondoi mipaka ya uwezo wa maeneo wala kusitishwa kwa kipekee kwa sababu za usalama.

Azure hufafanua mteja aliyepo kwa kiwango cha **usajili na toleo mahsusi la modeli** : usajili huo lazima uwe ulisambaza toleo hilo hapo awali. Usajili mpya katika mpangaji huyo huyo haurithi ufikiaji. Hili ni muhimu kwa embeddings: kusambaza toleo linalostahiki kwa sasa kunasaidia matumizi endelevu hadi tarehe yake iliyopangwa ya kusitishwa, lakini hakubainishi lini usajili mpya wa mwanafunzi wa baadaye utaweza kulisambaza kwa mara ya kwanza.

• **Kagua usambazaji wako**: Kagua `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` na kila SKU katika `deprecationDate` Models API [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Ulinganifu wa API wa sera nzima ya mzunguko wa maisha](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) unafafanua wazi `GenerallyAvailable` kuwa GA, `Deprecating` kuwa limeondolewa kwenye matumizi lakini bado linahudumia wateja waliopo, na `Deprecated` kuwa limesitishwa. Soma hali na tarehe kwa pamoja: `deprecation.inference` ni mpaka wa kusitishwa kwa inference, si mwanzo wa kuondolewa kwa matumizi kwa wateja wapya. Linganisha na ratiba ya sasa na tofautisha tarehe zilizochapishwa, mipaka inayotokana na sera na tarehe ambazo hazijatatuliwa.
• **Kagua ombi**: Thibitisha [usaidizi wa Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [wa reasoning na vigezo vya sampuli](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), pamoja na [mwongozo wa uhamishaji wa GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Mifano yetu mifupi yenye kikomo cha tokeni huzima reasoning ili bajeti ndogo iweze kutoa maandishi yanayoonekana. Usibadilishe `max_tokens` kwa `max_output_tokens`.
• **Jaribu mfano mdogo**: Kagua vidokezo wakilishi, miito ya vitendaji, embeddings na matokeo ya picha kwenye usambazaji wako mwenyewe kabla ya kuendesha somo zima. Majaribio ya sintaksia ya ndani au maombi yaliyoigwa hayawezi kuthibitisha upatikanaji wa huduma, ubora wa majibu au gharama. Kadi ya modeli ya [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) inaieleza kuwa chaguo lenye gharama nafuu; angalia bei na viwango vya juu vya mtoa huduma wako.
• **Weka usanidi kuwa wa faragha**: Weka funguo na mwisho halisi wa huduma katika faili yako isiyojumuishwa `.env`. Shiriki vibadala vya mfano katika msimbo, picha za skrini na matokeo ya daftari. Kagua upya tarehe za mzunguko wa maisha kabla ya kila uendeshaji wa kozi na fuatilia matangazo ya mtoa huduma.

## Unda `.env` faili

Tunadhania kuwa tayari umesoma mwongozo hapo juu, umejisajili kwa mtoa huduma husika, na umepata vitambulisho vinavyohitajika vya uthibitishaji (API_KEY au tokeni). Kwa Azure OpenAI, tunadhania pia una deployment halali ya Azure OpenAI Service (endpoint) yenye angalau modeli moja ya GPT iliyowekwa kwa ajili ya kukamilisha mazungumzo.

Hatua inayofuata ni kusanidi **vigezo vya mazingira vya ndani** kama ifuatavyo:

1. Tafuta kwenye folda ya mzizi `.env.copy` faili ambayo inapaswa kuwa na maudhui kama haya:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Nakili faili hiyo hadi `.env` kwa kutumia amri iliyo hapa chini. Faili hii imewekwa kwenye _gitignore_, ili kulinda siri.

   ```bash
   cp .env.copy .env
   ```

3. Jaza thamani (za kubadilisha nafasi za vishikiliaji zilizo upande wa kulia wa `=`) kama ilivyoelezwa katika sehemu inayofuata.

4. (Chaguo) Ukitumia GitHub Codespaces, unaweza kuhifadhi vigezo vya mazingira kama _siri za Codespaces_ zinazohusishwa na hazina hii. Katika hali hiyo, hutahitaji kusanidi faili ya .env ya ndani. **Hata hivyo, kumbuka kuwa chaguo hili hufanya kazi tu ukitumia GitHub Codespaces.** Bado utahitaji kusanidi faili ya .env ukitumia Docker Desktop badala yake.

## Jaza `.env` faili

Hebu tuangalie kwa haraka majina ya vigezo ili kuelewa yanawakilisha nini:

| Kigezo  | Maelezo  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Hii ni tokeni ya ufikiaji wa mtumiaji uliyoisanidi kwenye wasifu wako |
| OPENAI_API_KEY | Huu ni ufunguo wa idhini ya kutumia huduma kwa endpoint zisizo za Azure OpenAI |
| OPENAI_IMAGE_MODEL | Ubadilishaji wa hiari wa picha ya muhtasari kwa hati ya moja kwa moja ya OpenAI; kagua mzunguko wa matumizi yake kando na Azure |
| AZURE_OPENAI_API_KEY | Huu ni ufunguo wa idhini ya kutumia huduma hiyo |
| AZURE_OPENAI_ENDPOINT | Hii ndiyo endpoint iliyowekwa kwa rasilimali ya Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Hii ni _uzalishaji wa maandishi_ endpoint ya deployment ya modeli |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Hii ni _viwakilishi vya maandishi_ endpoint ya deployment ya modeli |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Hili ni jina tofauti la _uzalishaji wa picha_ deployment linalotumiwa na somo la 09 |
| AZURE_INFERENCE_ENDPOINT | Hii ndiyo endpoint ya msingi ya rasilimali yako ya Microsoft Foundry (kwa mfano `https://<resource-name>.services.ai.azure.com`), inayotumika kwa Microsoft Foundry Models. Sampuli huongeza `/openai/v1/` kwake |
| AZURE_INFERENCE_CREDENTIAL | Ufunguo wa API wa rasilimali kwa sampuli za Microsoft Foundry zinazotumia ufunguo, pale tu inaporuhusiwa |
| AZURE_INFERENCE_AUTH | Ni sampuli huru ya Python ya Somo la 06 pekee inayosoma swichi hii ya hiari: `key` (chaguomsingi) au `entra`. Haibadilishi daftari au programu nyingine. |
| AZURE_INFERENCE_CHAT_MODEL | Jina la deployment kwa mazoezi ya temperature na hati huru ya mapishi ya Somo la 06 inayotumia `gpt-6-luna` huku reasoning ikiwa imezimwa |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Jina la deployment la embeddings za somo la 20; tumia modeli ileile kwa hati na hoja |
| | |

Kumbuka: Vigezo vya deployment vya Azure OpenAI hutenganisha modeli za maandishi, embeddings na picha. Fuata mwongozo wa modeli na mzunguko wa matumizi wa kila kazi unapovisanidi; deployment ya maandishi haiwezi kutengeneza picha.

## Sanidi Azure OpenAI: Kupitia Portal

> **Kumbuka:** Azure OpenAI Service sasa ni sehemu ya [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Rasilimali na deployments bado huonekana kwenye Azure Portal, lakini usimamizi wa kila siku wa modeli (deployments, playground na ufuatiliaji) sasa hufanyika kwenye portal ya Foundry badala ya "Azure OpenAI Studio" ya zamani inayojitegemea.

Thamani za endpoint na ufunguo wa Azure OpenAI zinapatikana kwenye [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) kwa hiyo tuanze hapo.

1. Nenda kwenye [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Bofya chaguo la **Keys and Endpoint** kwenye upau wa pembeni (wa menyu iliyo kushoto).
1. Bofya **Show Keys** - unapaswa kuona yafuatayo: KEY 1, KEY 2 na Endpoint.
1. Tumia thamani ya KEY 1 kwa AZURE_OPENAI_API_KEY
1. Tumia thamani ya Endpoint kwa AZURE_OPENAI_ENDPOINT

Kisha, tunahitaji endpoints za modeli mahususi tulizoweka.

1. Bofya chaguo la **Model deployments** kwenye upau wa pembeni (wa menyu ya kushoto) kwa rasilimali ya Azure OpenAI.
1. Kwenye ukurasa unaofuata, bofya **Go to Microsoft Foundry portal** (au **Manage Deployments**, kutegemea aina ya rasilimali yako)

Hii itakupeleka kwenye portal ya Microsoft Foundry, ambako tutapata thamani nyingine kama ilivyoelezwa hapa chini.

## Sanidi Azure OpenAI: Kupitia portal ya Microsoft Foundry

1. Nenda kwenye [portal ya Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **kutoka kwenye rasilimali yako** kama ilivyoelezwa hapo juu.
1. Bofya kichupo cha **Deployments** kwenye (upau wa pembeni, upande wa kushoto) ili kuona modeli zilizowekwa kwa sasa.
1. Ikiwa modeli unayotaka haijawekwa, tumia **Deploy model** ili kuiweka kutoka kwenye [orodha ya modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Utahitaji modeli ya _uzalishaji wa maandishi_ - tumia **gpt-6-luna**, toleo **2026-09-22**, baada ya kukamilisha ukaguzi wa mzunguko wa matumizi ulioelezwa hapo juu.
1. Utahitaji modeli ya _embedding za maandishi_ - tunapendekeza **text-embedding-3-small**

Sasa sasisha vigezo vya mazingira viakisi _jina la deployment_ lililotumika. Kwa kawaida litakuwa sawa na jina la modeli isipokuwa ulilibadilisha waziwazi. Kwa mfano, unaweza kuwa na:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Usisahau kuhifadhi faili ya .env ukimaliza**. Sasa unaweza kutoka kwenye faili na kurejea kwenye maelekezo ya kuendesha daftari.

## Sanidi OpenAI: Kupitia Wasifu

Ufunguo wako wa API wa OpenAI unapatikana kwenye akaunti yako ya [OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Ikiwa huna akaunti, unaweza kujisajili na kuunda ufunguo wa API. Ukishakuwa na ufunguo, unaweza kuutumia kujaza `OPENAI_API_KEY` kigezo kwenye `.env` faili.

## Sanidi Hugging Face: Kupitia Wasifu

Tokeni yako ya Hugging Face inapatikana kwenye wasifu wako chini ya [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Usichapishe wala kushiriki tokeni hizi hadharani. Badala yake, unda tokeni mpya kwa matumizi ya mradi huu na unakili kwenye `.env` faili chini ya kigezo cha `HUGGING_FACE_API_KEY` . _Kumbuka:_ Kitaalamu, huu si ufunguo wa API, lakini hutumika kwa uthibitishaji, kwa hiyo tunahifadhi utaratibu huo wa kutaja kwa ajili ya uthabiti.

## Sanidi Microsoft Foundry Models: Kupitia Portal

> **Kumbuka:** Microsoft Foundry Models hutoa katalogi ya modeli za watoa huduma wengi. Matumizi si lazima yawe bila malipo: angalia bili ya usajili, bei za modeli na viwango vya matumizi. Sampuli zilizopo za kozi hutumia OpenAI SDK ya kawaida kupitia `/openai/v1/` endpoint ya rasilimali.

1. Nenda kwenye [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) na uunde (au ufungue) mradi wa Foundry.
1. Vinjari [katalogi ya modeli](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) na uweke `gpt-6-luna` toleo `2026-09-22` katika eneo na aina ya deployment inayoungwa mkono.
1. Nakili **URL ya msingi ya rasilimali** ya `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, bila `/models` au `/api/projects/...`.
1. Kwa sampuli inayotumia ufunguo, pata ufunguo wa rasilimali ikiwa tu shirika lako linaruhusu uthibitishaji wa ndani kwa/ufunguo, kisha weka `AZURE_INFERENCE_CREDENTIAL`. Ikiwa funguo zimezimwa, tumia sampuli isiyotumia ufunguo iliyo hapa chini badala ya kubadilisha mipangilio ya usalama ya rasilimali. Sampuli huongeza `/openai/v1/`; kila modeli bado inahitaji deployment yake na ukaguzi wa ulinganifu.

### Somo la 06: uzalishaji wa maandishi bila ufunguo

Sampuli ya [mapishi inayojitegemea](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
inaunga mkono **Microsoft Entra ID**, inayotumia utambulisho wako ulioingia badala ya
ufunguo wa modeli uliohifadhiwa. Hii huruhusu zoezi la mapishi kuendelea kwenye rasilimali ambayo funguo
zimezimwa. Sampuli nyingine `githubmodels-*` bado zinahitaji funguo zilizoelezwa kwenye nyaraka zake;
swichi hii haizihamishii kimyakimya.

Tumia utambulisho wenye ruhusa ya kuita modeli, kama vile **Cognitive Services
OpenAI User** katika wigo unaofaa wa rasilimali, na fuata
[mfano wa ombi lisilotumia ufunguo](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Ingia kwa kutumia `az login` ikihitajika na uchague usajili wako. Msimamizi
lazima ashughulikie ruhusa zozote zinazokosekana; sampuli hii haiundi majukumu, rasilimali au
deployments.

Kwenye `.env`iliyopuuzwa ya hazina, weka:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Thamani ya kwanza huchagua uthibitishaji. Ya pili ni anwani ya rasilimali, si
anwani ya mradi. Ya tatu ni jina la deployment **lililopo tayari**, ambalo linaweza kutofautiana
na jina la modeli kwenye katalogi. `AZURE_INFERENCE_CREDENTIAL` hupuuzwa katika hali ya Entra.

Unda mazingira tofauti ya Python ya Somo la 06 kama ilivyoelezwa kwenye mwongozo wa usanidi wa ndani
kisha endesha amri hizi kutoka kwenye folda ya mzizi ya hazina:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Sampuli hutumia `AzureCliCredential` na mtoa tokeni inayoweza kusasishwa kwa
`https://cognitiveservices.azure.com/.default` wigo. Hufanya ombi moja la Responses linalotozwa, lenye kikomo cha bajeti ya matokeo. Tumia chaguo-msingi la kutumia ufunguo unapokuwa
unatumia usanidi wa ufunguo uliopo na unaoruhusiwa. Chaguo batili za uthibitishaji hushindwa
waziwazi badala ya kutumia utambulisho mwingine kama mbadala.
kuwa chaguo la akiba.

### Somo la 17: usanidi wa wakala bila ufunguo

[Somo la 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) hutumia endpoint ya **mradi
badala ya URL ya msingi ya rasilimali hapo juu. Inahitaji Python 3.12+**, au .NET 8 (SDK
, deployment ya modeli na utambulisho wa Entra wenye jukumu la)Foundry User **ambalo awali lilikuwa** Azure AI User
(katika **wigo unaofaa. Kuunda rasilimali na**) deployment
kunahitaji ruhusa za ziada./Fuata
mwongozo wa haraka wa rasilimali ya Foundry [.](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Endesha `az login`, chagua usajili wako, kisha nakili
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ya Somo la 17 hadi `.env` kwenye folda ya somo hilo:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Sakinisha mahitaji mahususi ya somo yaliyofungwa kwa matoleo badala ya kuongeza Agent Framework kwenye mazingira ya kozi nzima. Mifano hutumia
katika Python na `AzureCliCredential` katika .NET. Kwa programu zilizowekwa, sanidi
`DefaultAzureCredential` utambulisho unaosimamiwa
waziwazi. Hakuna ufunguo wa API wa modeli au kitambulisho cha GitHub kinachohitajika.

## Nje ya mtandao / Watoa huduma wa ndani

Uendeshaji wa modeli kwenye kifaa humaanisha modeli huchakata agizo kwenye kompyuta yako
badala ya kulituma kwenye rasilimali ya wingu. Hii inaweza kusaidia kuchunguza modeli ndogo
za lugha, lakini kusakinisha mazingira ya ndani ya uendeshaji hakufanyi kila kazi ya kozi
iweze kutumika nayo.

Anza na [uchunguzi wa maandishi wa Somo la 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
kwenye kompyuta yako ya kawaida. Foundry Local inahitaji intaneti ili kupakua modeli na watoa huduma wa utekelezaji mara ya kwanza. CLI yake
na [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
bado ziko katika hali ya majaribio; muda wa usaidizi wa miezi sita bado haujaanzishwa. [na](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
bado ziko katika hali ya majaribio; muda wa usaidizi wa miezi sita bado haujaanzishwa.

| Lengo la kozi | Hali ya Foundry Local katika ukaguzi huu |
| --- | --- |
| Uzalishaji wa msingi wa maandishi na agizo rahisi | Uchunguzi wa maandishi wa Phi uliowekwa kwenye akiba ulifaulu kupitia CLI na OpenAI Chat Completions; njia ya hiari ya majaribio pekee. |
| Ulinganisho wa temperature katika masomo ya 04/06 | Jibu moja la ndani si zoezi la ulinganisho wala uthibitishaji wa ubora wa modeli. Njia ya sampuli ya GPT-6 ya wingu ni tofauti. |
| Embeddings na RAG katika masomo ya 07/08/15/20 | Haijathibitishwa ndani ya mfumo. Kagua modeli halisi ya embedding na uzalishe upya vekta zote zilizohifadhiwa; usaidizi wa uzalishaji wa maandishi hautoshi. |
| Uzalishaji wa picha/na uhariri katika somo la 09 | Hakuna maabara sawia ya ndani ya uzalishaji wa picha iliyothibitishwa. Ingizo la picha kwenye modeli ya kuona si matokeo ya picha. |
| Zana za function na mawakala wenyeji katika masomo ya 11/17 | Haijathibitishwa ndani ya mfumo. Alama ya katalogi ya `supportsToolCalling` haithibitishi kuwa miito ya zana inafanya kazi. Katika ukaguzi huu, `mistral-nemo-12b-instruct-generic-cpu:1` ilikuwa na alama hiyo, lakini Foundry Local ilirudisha hitilafu ya seva ombi lilipotoa zana ya function. Hakuna mzunguko wa zana wa ndani, huduma yenyeji au jaribio la usimamizi wa hali lililofaulu. |
| SFT katika somo la 18 | Haitolewi na uchunguzi wa maandishi wa ndani; usibadilishe mafunzo kwa uendeshaji wa modeli. |
| Uzalishaji wa Mistral katika somo la 20 | Toleo la `mistral-nemo-12b-instruct-generic-cpu:1` lililopakuliwa (la takriban GB 7) lilijibu agizo moja fupi na tafsiri moja ya Kihispania. Ombi lake la zana ya function lilishindwa. Ukaguzi huu hauwezi kuthibitisha zoezi la ulinganisho la Large/Small au la RAG. |
| Zana za Meta/na kuona katika somo la 21 | Hakuna ingizo la Meta/Llama lililopatikana kwenye katalogi ya ndani iliyokaguliwa. Hakuna mbadala wa Foundry Local unaodaiwa. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ni mazingira tofauti ya ndani ya
uendeshaji yanayojadiliwa katika Somo la 19. Usaidizi wa modeli zake na mzunguko wake wa matumizi unahitaji
ukaguzi wake yenyewe; si mbadala ulioidhinishwa kiotomatiki kwa maabara za Foundry zilizozuiwa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->