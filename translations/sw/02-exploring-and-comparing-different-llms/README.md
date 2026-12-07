# Kuchunguza na kulinganisha LLM tofauti

[![Kuchunguza na kulinganisha LLM tofauti](../../../translated_images/sw/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Bofya picha iliyo hapo juu ili kutazama video ya somo hili_

Katika somo lililopita, tumeona jinsi AI Zalishi inavyobadilisha mazingira ya teknolojia, jinsi Miundo Mikubwa ya Lugha (LLMs) inavyofanya kazi na jinsi biashara - kama kampuni yetu changa - inavyoweza kuitumia katika matumizi yake na kukua! Katika sura hii, tunalenga kulinganisha na kutofautisha aina tofauti za miundo mikubwa ya lugha (LLMs) ili kuelewa faida na hasara zake.

Hatua inayofuata katika safari ya kampuni yetu changa ni kuchunguza mazingira ya sasa ya LLMs na kuelewa ni ipi inayofaa kwa matumizi yetu.

## Utangulizi

Somo hili litashughulikia:

- Aina tofauti za LLMs katika mazingira ya sasa.
- Kujaribu, kurudia na kulinganisha miundo tofauti kwa matumizi yako katika Azure.
- Jinsi ya kupeleka LLM.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kuchagua modeli inayofaa kwa matumizi yako.
- Kuelewa jinsi ya kujaribu, kurudia na kuboresha utendaji wa modeli yako.
- Kujua jinsi biashara zinavyoweka modeli katika matumizi.

## Elewa aina tofauti za LLMs

LLMs zinaweza kuwekwa katika kategoria nyingi kulingana na usanifu wake, data ya mafunzo na matumizi yake. Kuelewa tofauti hizi kutasaidia kampuni yetu changa kuchagua modeli inayofaa kwa hali husika, na kuelewa jinsi ya kujaribu, kurudia na kuboresha utendaji.

Kuna aina nyingi tofauti za modeli za LLM, na uchaguzi wako wa modeli hutegemea unalenga kuzitumia kwa ajili ya nini, data yako, kiasi ambacho uko tayari kulipa na mambo mengine.

Kutegemea kama unalenga kutumia modeli kwa maandishi, sauti, video, utengenezaji wa picha na kadhalika, unaweza kuchagua aina tofauti ya modeli.

- **Utambuzi wa sauti na usemi**. Miundo ya aina ya Whisper bado ni modeli za jumla zinazofaa kwa utambuzi wa usemi, lakini chaguo za uzalishaji sasa zinajumuisha pia modeli mpya zaidi za kubadilisha usemi kuwa maandishi kama `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, na matoleo ya diarization. Tathmini usaidizi wa lugha, diarization, usaidizi wa wakati halisi, muda wa kusubiri na gharama kwa hali yako. Pata maelezo zaidi katika [nyaraka za OpenAI za kubadilisha usemi kuwa maandishi](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Utengenezaji wa picha**. DALL-E na Midjourney ni chaguo zinazojulikana za kutengeneza picha, lakini API za sasa za OpenAI za picha zinajikita kwenye modeli za GPT Image kama vile `gpt-image-2`, huku Stable Diffusion, Imagen, Flux na familia nyingine za modeli zikiwa pia chaguo za kawaida. Linganisha ufuataji wa vidokezo, usaidizi wa kuhariri, udhibiti wa mtindo, mahitaji ya usalama na utoaji wa leseni. Pata maelezo zaidi katika [mwongozo wa OpenAI wa utengenezaji wa picha](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) na Sura ya 9 ya mtaala huu.

- **Utengenezaji wa maandishi**. Miundo ya maandishi sasa inajumuisha modeli za hali ya juu, modeli za kufikiri, modeli ndogo zenye muda mfupi wa kusubiri, na modeli zenye uzani wazi. Mifano ya sasa inajumuisha modeli za OpenAI GPT-5.x, modeli za Anthropic Claude 4.x, modeli za Google Gemini 3.x, modeli za Meta Llama 4 na modeli za Mistral. Usichague kwa kuzingatia tu tarehe ya kutolewa au bei; linganisha ubora wa kazi, muda wa kusubiri, ukubwa wa muktadha, matumizi ya zana, tabia ya usalama, upatikanaji katika eneo lako na gharama yote. [Katalogi ya modeli za Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) ni mahali pazuri pa kulinganisha modeli zinazopatikana kwenye Azure.

- **Uwezo wa kutumia aina nyingi za data**. Modeli nyingi za sasa zinaweza kuchakata zaidi ya maandishi. Baadhi hupokea picha, sauti au video kama ingizo; baadhi zinaweza kuita zana; na modeli maalumu zinaweza kutengeneza picha, sauti au video. Kwa mfano, modeli za sasa za OpenAI zinaunga mkono ingizo la maandishi na picha, modeli za Gemini zinaweza kusaidia ingizo la maandishi, msimbo, picha, sauti na video kulingana na toleo, na Llama 4 Scout na Maverick ni modeli zenye uzani wazi zinazotumia aina nyingi za data kiasili. Kila mara angalia kadi ya modeli ili kuhakikisha aina za ingizo na matokeo zinazoungwa mkono kabla ya kujenga mtiririko wa kazi unaoitegemea.

Kuchagua modeli kunamaanisha kupata uwezo fulani wa msingi, ambao huenda usitoshe. Mara nyingi kampuni huwa na data maalumu ambayo unahitaji kwa namna fulani kuiwasilisha kwa LLM. Kuna chaguo kadhaa za jinsi ya kulishughulikia hilo, na tutazungumzia zaidi katika sehemu zijazo.

### Modeli za Msingi dhidi ya LLMs

Neno Modeli ya Msingi [lilibuniwa na watafiti wa Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) na kufafanuliwa kama modeli ya AI inayotimiza baadhi ya vigezo, kama vile:

- **Hufunzwa kwa kutumia ujifunzaji usiosimamiwa au ujifunzaji unaojisimamia**, kumaanisha kwamba hufunzwa kwa data isiyo na lebo ya aina nyingi, na haihitaji data iwekwe alama au kufafanuliwa na binadamu kwa ajili ya mchakato wake wa mafunzo.
- **Ni modeli kubwa sana**, zinazotegemea mitandao ya neva yenye kina kirefu iliyofunzwa kwa mabilioni ya vigezo.
- **Kwa kawaida hulenga kutumika kama ‘msingi’ wa modeli nyingine**, kumaanisha kwamba zinaweza kutumika kama mahali pa kuanzia kwa ajili ya kujenga modeli nyingine juu yake, jambo linaloweza kufanywa kwa kuifanyia fine-tuning.

![Modeli za Msingi dhidi ya LLMs](../../../translated_images/sw/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Chanzo cha picha: [Mwongozo Muhimu wa Modeli za Msingi na Miundo Mikubwa ya Lugha | na Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Ili kufafanua zaidi tofauti hii, tuchukulie ChatGPT kama mfano wa kihistoria. Matoleo ya awali ya ChatGPT yalitumia GPT-3.5 kama modeli ya msingi. Kisha OpenAI ilitumia data maalumu ya mazungumzo na mbinu za ulinganifu ili kuunda toleo lililoboreshwa ambalo lilifanya kazi vizuri zaidi katika hali za mazungumzo, kama vile chatbots. Huduma za kisasa za AI mara nyingi huchagua kati ya matoleo kadhaa ya modeli, kwa hiyo jina la huduma na jina la modeli iliyo chini yake si lazima yawe kitu kilekile.

![Modeli ya Msingi](../../../translated_images/sw/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Chanzo cha picha: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modeli zenye Uzani Wazi/Chanzo Wazi dhidi ya Modeli za Umiliki

Njia nyingine ya kuweka LLMs katika kategoria ni kuangalia kama zina uzani wazi, ni za chanzo wazi au ni za umiliki.

Modeli za chanzo wazi na zenye uzani wazi huruhusu faili za modeli kukaguliwa, kupakuliwa au kubinafsishwa, lakini leseni zake hutofautiana. Baadhi ni za chanzo wazi kikamilifu, huku nyingine zikiwa modeli zenye uzani wazi zenye vizuizi vya matumizi. Zinaweza kuwa muhimu pale ambapo biashara inahitaji udhibiti zaidi wa uwekaji, mahali data ilipo, gharama au ubinafsishaji. Hata hivyo, timu bado zinahitaji kupitia masharti ya leseni, gharama za utoaji huduma, matengenezo, masasisho ya usalama na ubora wa tathmini kabla ya kuzitumia katika uzalishaji. Mifano ni pamoja na [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), baadhi ya [modeli za Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), na modeli nyingi zinazopangishwa kwenye [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Modeli za umiliki zinamilikiwa na kupangishwa na mtoa huduma. Modeli hizi mara nyingi huboreshwa kwa matumizi ya uzalishaji yanayosimamiwa na zinaweza kutoa usaidizi thabiti, mifumo ya usalama, ujumuishaji wa zana na uwezo wa kupanuka. Hata hivyo, kwa kawaida wateja hawawezi kukagua au kurekebisha uzani wa modeli, na wanapaswa kupitia masharti ya mtoa huduma kuhusu faragha, uhifadhi, uzingatiaji wa kanuni na matumizi yanayokubalika. Mifano ni pamoja na [modeli za OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), na [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding dhidi ya Utengenezaji wa Picha dhidi ya Utengenezaji wa Maandishi na Msimbo

LLMs pia zinaweza kuwekwa katika kategoria kulingana na matokeo zinazozalisha.

Embeddings ni kundi la modeli zinazoweza kubadilisha maandishi kuwa muundo wa nambari unaoitwa embedding, ambao ni uwakilishi wa maandishi ya ingizo kwa nambari. Embeddings hurahisisha mashine kuelewa uhusiano kati ya maneno au sentensi na zinaweza kutumiwa kama ingizo na modeli nyingine, kama vile modeli za uainishaji, au modeli za makundi ambazo hufanya vizuri zaidi kwenye data ya nambari. Modeli za embedding mara nyingi hutumika kwa ujifunzaji wa uhamishaji, ambapo modeli hujengwa kwa ajili ya kazi mbadala iliyo na data nyingi, kisha uzani wa modeli (embeddings) hutumiwa tena kwa kazi nyingine za baadaye. Mfano wa kategoria hii ni [embeddings za OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/sw/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modeli za utengenezaji wa picha ni modeli zinazozalisha picha. Mara nyingi hutumika kuhariri picha, kuunda picha na kubadilisha picha. Modeli za utengenezaji wa picha mara nyingi hufunzwa kwa seti kubwa za data za picha, kama vile [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), na zinaweza kutumika kutengeneza picha mpya au kuhariri picha zilizopo kwa kutumia mbinu za kujaza sehemu zilizoondolewa, kuongeza ubora wa picha na kuweka rangi. Mifano ni pamoja na [modeli za GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modeli za Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), na modeli za Imagen.

![Utengenezaji wa picha](../../../translated_images/sw/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modeli za utengenezaji wa maandishi na msimbo ni modeli zinazozalisha maandishi au msimbo. Mara nyingi hutumika kufupisha maandishi, kutafsiri na kujibu maswali. Modeli za utengenezaji wa maandishi mara nyingi hufunzwa kwa seti kubwa za data za maandishi, kama vile [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), na zinaweza kutumika kutengeneza maandishi mapya au kujibu maswali. Modeli za utengenezaji wa msimbo, kama vile [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), mara nyingi hufunzwa kwa seti kubwa za data za msimbo, kama vile GitHub, na zinaweza kutumika kutengeneza msimbo mpya au kurekebisha hitilafu katika msimbo uliopo.

![Utengenezaji wa maandishi na msimbo](../../../translated_images/sw/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder dhidi ya Decoder pekee

Ili kuzungumzia aina tofauti za usanifu wa LLMs, tutumie mfano wa kulinganisha.

Hebu fikiria meneja wako amekupa jukumu la kuandika jaribio kwa wanafunzi. Una wafanyakazi wenzako wawili; mmoja anasimamia uundaji wa maudhui na mwingine anasimamia kuyapitia.

Muundaji wa maudhui anafanana na modeli ya decoder pekee: anaweza kuangalia mada, kuona ulichoandika tayari, kisha kuendelea kuzalisha maudhui kulingana na muktadha huo. Ni wazuri sana katika kuandika maudhui ya kuvutia na yenye taarifa, lakini si chaguo bora kila wakati wakati kazi ni kuainisha, kupata au kusimba taarifa pekee. Mifano ya familia za modeli za decoder pekee ni modeli za GPT na Llama.

Mhakiki anafanana na modeli ya Encoder pekee; huangalia kozi iliyoandikwa na majibu, akitambua uhusiano kati yake na kuelewa muktadha, lakini hana uwezo mzuri wa kuzalisha maudhui. Mfano wa modeli ya Encoder pekee ni BERT.

Fikiria kwamba tunaweza pia kuwa na mtu anayeweza kuunda na kukagua jaribio; hii ni modeli ya Encoder-Decoder. Baadhi ya mifano ni BART na T5.

### Huduma dhidi ya Modeli

Sasa, tuzungumzie tofauti kati ya huduma na modeli. Huduma ni bidhaa inayotolewa na Mtoa Huduma wa Wingu, na mara nyingi ni mchanganyiko wa modeli, data na vipengele vingine. Modeli ni sehemu kuu ya huduma, na mara nyingi ni modeli ya msingi, kama vile LLM.

Huduma mara nyingi huboreshwa kwa matumizi ya uzalishaji na huwa rahisi kutumia kuliko modeli kupitia kiolesura cha picha. Hata hivyo, huduma hazipatikani bila malipo kila wakati, na huenda zikahitaji usajili au malipo ili zitumike, badala ya kutumia vifaa na rasilimali za mmiliki wa huduma, kupunguza gharama na kupanuka kwa urahisi. Mfano wa huduma ni [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), inayotoa mpango wa bei wa kulipia kadri unavyotumia, kumaanisha kwamba watumiaji hutozwa kulingana na kiasi cha matumizi ya huduma. Azure OpenAI Service pia hutoa usalama wa kiwango cha biashara na mfumo wa AI inayowajibika juu ya uwezo wa modeli.

Modeli ni faili za mtandao wa neva: vigezo, uzani, usanifu, tokenizer na usanidi saidizi. Kuendesha modeli ndani ya kifaa au katika mazingira binafsi kunahitaji vifaa vinavyofaa, miundombinu ya uendeshaji, ufuatiliaji na leseni inayooana ya chanzo wazi/uzani wazi au leseni ya kibiashara. Modeli zenye uzani wazi kama Llama 4 au modeli za Mistral zinaweza kupangishwa na mtumiaji mwenyewe, lakini bado zinahitaji nguvu za kompyuta na utaalamu wa kiutendaji.

## Jinsi ya kujaribu na kurudia kutumia modeli tofauti ili kuelewa utendaji katika Azure

Baada ya timu yetu kuchunguza mazingira ya sasa ya LLMs na kubainisha baadhi ya modeli zinazofaa kwa hali zao, hatua inayofuata ni kuzijaribu kwa kutumia data na mzigo wao wa kazi. Huu ni mchakato wa kurudia, unaofanywa kwa majaribio na vipimo.
Modeli nyingi tulizotaja katika aya zilizopita (modeli za OpenAI, modeli zenye uzani wazi kama Llama 4 na Mistral, na modeli za Hugging Face) zinapatikana katika [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), iliyokuwa ikijulikana kama Azure AI Studio/Azure AI Foundry, ni jukwaa la Azure linalounganisha zana za kujenga programu na mawakala wa AI. Husaidia wasanidi programu kusimamia mzunguko mzima wa maisha kuanzia majaribio na tathmini hadi uwekaji, ufuatiliaji na usimamizi. Katalogi ya modeli katika Microsoft Foundry humwezesha mtumiaji:

- Kupata modeli ya msingi inayotakiwa katika katalogi, ikijumuisha modeli zinazouzwa na Azure na modeli kutoka kwa washirika na watoa huduma wa jumuiya. Watumiaji wanaweza kuchuja kwa kazi, mtoa huduma, leseni, chaguo la uwekaji au jina.

![Katalogi ya modeli](../../../translated_images/sw/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Kupitia kadi ya modeli, ikijumuisha maelezo ya kina kuhusu matumizi yaliyokusudiwa na data ya mafunzo, sampuli za msimbo na matokeo ya tathmini katika maktaba ya ndani ya tathmini.

![Kadi ya modeli](../../../translated_images/sw/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Kulinganisha vipimo vya utendaji kati ya modeli na seti za data zinazopatikana katika sekta ili kutathmini ni ipi inayokidhi hali ya biashara, kupitia kidirisha cha [Vigezo vya Modeli](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Vigezo vya modeli](../../../translated_images/sw/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Kufanya fine-tuning ya modeli zinazoungwa mkono kwa kutumia data maalumu ya mafunzo ili kuboresha utendaji wa modeli katika mzigo mahususi wa kazi, kwa kutumia uwezo wa majaribio na ufuatiliaji wa Microsoft Foundry.

![Fine-tuning ya modeli](../../../translated_images/sw/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Kuweka modeli ya awali iliyofunzwa au toleo lililofanyiwa fine-tuning kwenye sehemu ya mwisho ya utabiri wa wakati halisi ya mbali, kwa kutumia chaguo za kompyuta zinazosimamiwa au uwekaji usiohitaji seva, ili programu ziweze kuitumia.

![Uwekaji wa modeli](../../../translated_images/sw/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Si modeli zote kwenye katalogi zinapatikana kwa sasa kwa ajili ya urekebishaji maalum na/au utumaji wa kulipia kadri unavyotumia. Angalia kadi ya modeli kwa maelezo kuhusu uwezo na vikwazo vya modeli.

## Kuboresha matokeo ya LLM

Tumechunguza aina mbalimbali za LLM pamoja na timu yetu ya kampuni changa na jukwaa la wingu (Microsoft Foundry) linalotuwezesha kulinganisha modeli mbalimbali, kuzitathmini kwa kutumia data ya majaribio, kuboresha utendaji na kuzituma kwenye ncha za makisio.

Lakini ni lini wanapaswa kufikiria kufanya urekebishaji maalum wa modeli badala ya kutumia modeli iliyofunzwa awali? Je, kuna mbinu nyingine za kuboresha utendaji wa modeli kwenye kazi mahususi?

Kuna mbinu kadhaa ambazo biashara inaweza kutumia kupata matokeo inayohitaji kutoka kwa LLM. Unapoweka LLM katika uzalishaji, unaweza kuchagua aina mbalimbali za modeli zenye viwango tofauti vya mafunzo, utata, gharama na ubora. Hizi ni baadhi ya mbinu tofauti:

- **Uhandisi wa vishawishi kwa kutumia muktadha**. Wazo ni kutoa muktadha wa kutosha unapotoa kishawishi ili kuhakikisha unapata majibu unayohitaji.

- **Uzalishaji Ulioboreshwa kwa Urejeshaji, RAG**. Kwa mfano, data yako inaweza kuwa katika hifadhidata au ncha ya wavuti. Ili kuhakikisha data hii, au sehemu yake, inajumuishwa wakati wa kutoa kishawishi, unaweza kupata data husika na kuifanya sehemu ya kishawishi cha mtumiaji.

- **Modeli iliyofanyiwa urekebishaji maalum**. Hapa, unaifundisha modeli zaidi kwa kutumia data yako mwenyewe, jambo linaloifanya modeli iwe sahihi zaidi na kuitikia mahitaji yako, lakini huenda likawa na gharama kubwa.

![Utumaji wa LLM](../../../translated_images/sw/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Chanzo cha picha: [Njia Nne Ambazo Biashara Hutumia Kutuma LLM | Blogu ya Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Uhandisi wa Vishawishi kwa Kutumia Muktadha

LLM zilizofunzwa awali hufanya vizuri sana katika kazi za jumla za lugha asilia, hata zinapopewa kishawishi kifupi, kama vile sentensi ya kukamilisha au swali — kinachoitwa kujifunza kwa “zero-shot”.

Hata hivyo, kadiri mtumiaji anavyoweza kuweka swali lake katika muktadha, kwa kutoa ombi la kina na mifano — yaani, Muktadha — ndivyo jibu litakavyokuwa sahihi zaidi na kukidhi matarajio ya mtumiaji. Katika hali hii, tunazungumzia kujifunza kwa “one-shot” ikiwa kishawishi kina mfano mmoja tu, na “few-shot learning” ikiwa kina mifano mingi.
Uhandisi wa vishawishi kwa kutumia muktadha ndiyo mbinu yenye gharama nafuu zaidi ya kuanzia.

### Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG)

LLM zina kikwazo cha kutumia tu data iliyotumika wakati wa mafunzo yake ili kuzalisha jibu. Hii ina maana kwamba hazijui chochote kuhusu ukweli uliotokea baada ya mchakato wa mafunzo, na haziwezi kufikia taarifa zisizo za umma (kama vile data ya kampuni).
Hili linaweza kutatuliwa kwa kutumia RAG, mbinu inayoongeza data ya nje kwenye kishawishi kwa njia ya vipande vya hati, huku ikizingatia vikomo vya urefu wa kishawishi. Hili linaungwa mkono na zana za hifadhidata za vekta (kama vile [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) zinazopata vipande muhimu kutoka kwa vyanzo mbalimbali vya data vilivyobainishwa awali na kuviongeza kwenye Muktadha wa kishawishi.

Mbinu hii husaidia sana pale ambapo biashara haina data ya kutosha, muda wa kutosha au rasilimali za kutosha za kufanya urekebishaji maalum wa LLM, lakini bado inataka kuboresha utendaji kwenye kazi mahususi na kupunguza hatari ya majibu ya kubuni, yaliyopitwa na wakati au yasiyoungwa mkono.

### Modeli iliyofanyiwa urekebishaji maalum

Urekebishaji maalum ni mchakato unaotumia ujifunzaji wa uhamishaji ili ‘kurekebisha’ modeli kwa kazi ya baadaye au kutatua tatizo mahususi. Tofauti na kujifunza kwa mifano michache na RAG, mchakato huu huzalisha modeli mpya yenye uzani na vihisishi vilivyosasishwa. Unahitaji seti ya mifano ya mafunzo inayojumuisha ingizo moja (kishawishi) na matokeo yake yanayohusiana (ukamilishaji).
Hii ndiyo mbinu inayopendelewa ikiwa:

- **Unatumia modeli ndogo zinazolenga kazi mahususi**. Biashara inataka kufanya urekebishaji maalum wa modeli ndogo kwa kazi finyu badala ya kutoa kishawishi mara kwa mara kwa modeli kubwa ya kisasa zaidi, ili kupata suluhisho lenye gharama nafuu na la haraka zaidi.

- **Unazingatia ucheleweshaji**. Ucheleweshaji ni muhimu kwa matumizi mahususi, kwa hivyo haiwezekani kutumia vishawishi virefu sana au idadi ya mifano ambayo modeli inapaswa kujifunza kutoka kwayo haikidhi kikomo cha urefu wa kishawishi.

- **Unarekebisha tabia thabiti**. Biashara ina mifano mingi ya ubora wa juu na inataka modeli ifuate kwa uthabiti mtindo wa kazi, muundo wa matokeo, toni au mtindo mahususi wa eneo la utaalamu. Ikiwa tatizo kuu ni ukweli mpya au maarifa ya faragha yanayobadilika mara kwa mara, tumia RAG badala ya kutegemea urekebishaji maalum pekee.

### Modeli iliyofunzwa

Kufundisha LLM kuanzia mwanzo bila shaka ndiyo mbinu ngumu na changamano zaidi kutumia, kwani huhitaji kiasi kikubwa cha data, rasilimali zenye ujuzi na uwezo ufaao wa kimahesabu. Chaguo hili linapaswa kuzingatiwa tu pale ambapo biashara ina matumizi mahususi ya eneo la utaalamu na kiasi kikubwa cha data kinachohusiana na eneo hilo.

## Jaribio la maarifa

Ni mbinu gani inaweza kuwa nzuri ya kuboresha matokeo ya ukamilishaji wa LLM?

1. Uhandisi wa vishawishi kwa kutumia muktadha
1. RAG
1. Modeli iliyofanyiwa urekebishaji maalum

J: Zote tatu zinaweza kusaidia. Anza na uhandisi wa vishawishi na muktadha ili kupata maboresho ya haraka, na utumie RAG wakati modeli inahitaji ukweli wa sasa au data ya faragha ya biashara. Chagua urekebishaji maalum unapokuwa na mifano ya kutosha ya ubora wa juu na unahitaji modeli ifuate kwa uthabiti kazi, muundo, toni au mtindo wa eneo la utaalamu.

## 🚀 Changamoto

Soma zaidi kuhusu jinsi unavyoweza [kutumia RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) kwa biashara yako.

## Kazi Nzuri, Endelea Kujifunza

Baada ya kukamilisha somo hili, tembelea [mkusanyiko wetu wa mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili uendelee kupanua maarifa yako kuhusu AI Zalishi!

Nenda kwenye Somo la 3 ambapo tutaangalia jinsi ya [kujenga kwa Uwajibikaji kwa kutumia AI Zalishi](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->