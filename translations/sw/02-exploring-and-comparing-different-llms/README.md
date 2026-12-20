# Kuchunguza na kulinganisha LLM tofauti

[![Kuchunguza na kulinganisha LLM tofauti](../../../translated_images/sw/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Bofya picha iliyo hapo juu ili kutazama video ya somo hili_

Katika somo lililopita, tuliona jinsi AI zalishi inavyobadilisha mazingira ya teknolojia, jinsi Miundo Mikubwa ya Lugha (LLMs) inavyofanya kazi na jinsi biashara—kama kampuni yetu changa—inaweza kuitumia kwa mahitaji yake na kukua! Katika sura hii, tunatafuta kulinganisha na kutofautisha aina mbalimbali za miundo mikubwa ya lugha (LLMs) ili kuelewa faida na hasara zake.

Hatua inayofuata katika safari ya kampuni yetu changa ni kuchunguza hali ya sasa ya LLM na kuelewa ni ipi inayofaa kwa matumizi yetu.

## Utangulizi

Somo hili litashughulikia:

- Aina tofauti za LLM katika hali ya sasa.
- Kujaribu, kurudia na kulinganisha miundo tofauti kwa matumizi yako katika Azure.
- Jinsi ya kusambaza LLM.

## Malengo ya Kujifunza

Baada ya kukamilisha somo hili, utaweza:

- Kuchagua modeli inayofaa kwa matumizi yako.
- Kuelewa jinsi ya kujaribu, kurudia na kuboresha utendaji wa modeli yako.
- Kujua jinsi biashara zinavyosambaza modeli.

## Kuelewa aina tofauti za LLM

LLM zinaweza kuainishwa kwa njia nyingi kulingana na usanifu wake, data ya mafunzo na matumizi yake. Kuelewa tofauti hizi kutasaidia kampuni yetu changa kuchagua modeli inayofaa kwa hali husika, na kuelewa jinsi ya kuijaribu, kuirudia na kuboresha utendaji wake.

Kuna aina nyingi tofauti za modeli za LLM; uchaguzi wako wa modeli hutegemea unachotaka kuzitumia, data yako, kiasi unachotaka kulipia na mambo mengine.

Kulingana na kama unataka kutumia modeli kwa maandishi, sauti, video, utengenezaji wa picha na kadhalika, unaweza kuchagua aina tofauti ya modeli.

- **Utambuzi wa sauti na usemi**. Modeli za aina ya Whisper bado ni modeli muhimu za jumla za utambuzi wa usemi, lakini chaguo za matumizi ya uzalishaji sasa zinajumuisha pia modeli mpya zaidi za sauti-hadi-maandishi kama vile `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, na matoleo yenye utambuzi wa wazungumzaji. Tathmini ufunikaji wa lugha, utambuzi wa wazungumzaji, usaidizi wa wakati halisi, ucheleweshaji na gharama kulingana na hali yako. Pata maelezo zaidi katika [hati za OpenAI za sauti-hadi-maandishi](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Uzalishaji wa picha**. DALL-E na Midjourney ni chaguo zinazojulikana za kutengeneza picha, lakini API za sasa za picha za OpenAI zinajikita kwenye modeli za GPT Image kama vile `gpt-image-2`, ilhali Stable Diffusion, Imagen, Flux na familia nyingine za modeli pia ni chaguo zinazotumika sana. Linganisha ufuataji wa maagizo, usaidizi wa kuhariri, udhibiti wa mtindo, mahitaji ya usalama na masharti ya leseni. Pata maelezo zaidi katika [mwongozo wa OpenAI wa kutengeneza picha](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) na Sura ya 9 ya mtaala huu.

- **Uzalishaji wa maandishi**. Modeli za maandishi sasa zinajumuisha modeli za kisasa zaidi, modeli za kufikiri, modeli ndogo zenye ucheleweshaji mdogo na modeli zenye uzani wazi. Mifano ya sasa ni modeli za OpenAI GPT-5.x, modeli za Anthropic Claude 4.x, modeli za Google Gemini 3.x, modeli za Meta Llama 4 na modeli za Mistral. Usichague kwa kuzingatia tarehe ya kutolewa au bei pekee; linganisha ubora wa kazi, ucheleweshaji, ukubwa wa muktadha, matumizi ya zana, mienendo ya usalama, upatikanaji wa kikanda na gharama ya jumla. [katalogi ya modeli za Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) ni mahali pazuri pa kulinganisha modeli zinazopatikana kwenye Azure.

- **Uwezo wa kutumia aina nyingi za data**. Modeli nyingi za sasa zinaweza kuchakata zaidi ya maandishi pekee. Baadhi hupokea picha, sauti au video; baadhi zinaweza kuita zana; na modeli maalumu zinaweza kutengeneza picha, sauti au video. Kwa mfano, modeli za sasa za OpenAI zinaunga mkono ingizo la maandishi na picha, modeli za Gemini zinaweza kusaidia ingizo la maandishi, msimbo, picha, sauti na video kulingana na toleo, na Llama 4 Scout na Maverick ni modeli zenye uzani wazi zinazotumia aina nyingi za data kiasili. Kagua kila kadi ya modeli ili kuona aina za ingizo na matokeo zinazoungwa mkono kabla ya kujenga mtiririko wa kazi unaoitumia.

Kuchagua modeli kunakupa uwezo fulani wa msingi, lakini huenda usitoshe. Mara nyingi una data maalumu ya kampuni ambayo unahitaji kwa namna fulani kuifahamisha LLM. Kuna njia kadhaa tofauti za kushughulikia hili; tutazieleza zaidi katika sehemu zijazo.

### Modeli za Msingi dhidi ya LLM

Neno Modeli ya Msingi [lilibuniwa na watafiti wa Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) na kufafanuliwa kuwa modeli ya AI inayotimiza vigezo fulani, kama vile:

- **Hufunzwa kwa kutumia ujifunzaji usiosimamiwa au ujifunzaji unaojisimamia**, yaani hufunzwa kwa data isiyo na lebo inayojumuisha aina nyingi za data, na haihitaji data kuelezwa au kuwekewa lebo na binadamu wakati wa mchakato wa mafunzo.
- **Ni modeli kubwa sana**, zinazotegemea mitandao ya neva yenye kina kikubwa iliyofunzwa kwa mabilioni ya vigezo.
- **Kwa kawaida hukusudiwa kuwa ‘msingi’ wa modeli nyingine**, yaani zinaweza kutumiwa kama kianzio cha kutengeneza modeli nyingine juu yake, jambo linaloweza kufanywa kwa kuiboresha zaidi modeli kwa mafunzo ya ziada.

![Modeli za Msingi dhidi ya LLM](../../../translated_images/sw/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Chanzo cha picha: [Mwongozo Muhimu wa Modeli za Msingi na Miundo Mikubwa ya Lugha | na Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Ili kufafanua zaidi tofauti hii, tuchukulie ChatGPT kama mfano wa kihistoria. Matoleo ya awali ya ChatGPT yalitumia GPT-3.5 kama modeli ya msingi. Kisha OpenAI ilitumia data maalumu ya mazungumzo na mbinu za ulinganifu kuunda toleo lililoboreshwa lililofanya vizuri zaidi katika hali za mazungumzo, kama vile chatiboti. Huduma za kisasa za AI mara nyingi huchagua kati ya matoleo kadhaa ya modeli, kwa hiyo jina la huduma na jina la modeli inayotumika si lazima yawe kitu kimoja.

![Modeli ya Msingi](../../../translated_images/sw/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Chanzo cha picha: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Uzani Wazi/Modeli Zenye Msimbo Huria dhidi ya Modeli za Umiliki

Njia nyingine ya kuainisha LLM ni kuangalia kama zina uzani wazi, ni za msimbo huria au ni za umiliki.

Modeli za msimbo huria na modeli zenye uzani wazi huruhusu vipengee vya modeli kukaguliwa, kupakuliwa au kubinafsishwa, lakini leseni zake hutofautiana. Baadhi ni za msimbo huria kikamilifu, ilhali nyingine zina uzani wazi lakini zina vizuizi vya matumizi. Zinaweza kuwa muhimu pale biashara inapohitaji udhibiti zaidi wa usambazaji, mahali data ilipo, gharama au ubinafsishaji. Hata hivyo, kabla ya kuzitumia katika mazingira ya uzalishaji, timu bado zinahitaji kuchunguza masharti ya leseni, gharama za kuziendesha, matengenezo, masasisho ya usalama na ubora wa tathmini. Mifano ni pamoja na [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), baadhi ya modeli za [Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), na modeli nyingi zinazopatikana kwenye [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Modeli za umiliki zinamilikiwa na kupangishwa na mtoa huduma. Mara nyingi modeli hizi zimeboreshwa kwa matumizi ya uzalishaji yanayosimamiwa na zinaweza kutoa usaidizi imara, mifumo ya usalama, ujumuishaji wa zana na uwezo wa kupanuka. Hata hivyo, kwa kawaida wateja hawawezi kukagua au kurekebisha uzani wa modeli, na lazima wachunguze masharti ya mtoa huduma kuhusu faragha, uhifadhi wa data, uzingatiaji wa sheria na matumizi yanayokubalika. Mifano ni pamoja na [modeli za OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), na [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Miundo ya Vekta dhidi ya Uzalishaji wa Picha dhidi ya Uzalishaji wa Maandishi na Msimbo

LLM zinaweza pia kuainishwa kulingana na matokeo zinazozalisha.

Miundo ya vekta ni familia ya modeli zinazoweza kubadilisha maandishi kuwa umbo la nambari, linaloitwa vekta ya ujumuishaji, ambalo ni uwakilishaji wa nambari wa maandishi ya ingizo. Miundo hii hurahisisha mashine kuelewa uhusiano kati ya maneno au sentensi na inaweza kutumiwa kama ingizo na modeli nyingine, kama vile modeli za uainishaji au modeli za makundi ambazo hufanya vizuri zaidi kwa data ya nambari. Modeli za vekta mara nyingi hutumiwa katika ujifunzaji wa uhamishaji, ambapo modeli huundwa kwa ajili ya kazi mbadala yenye data nyingi, kisha uzani wa modeli (ya vekta) hutumiwa tena kwa kazi nyingine zinazofuata. Mfano wa aina hii ni [miundo ya vekta ya OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Vekta ya ujumuishaji](../../../translated_images/sw/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modeli za kutengeneza picha ni modeli zinazozalisha picha. Mara nyingi hutumiwa kuhariri, kusanisi na kubadilisha picha. Modeli hizi mara nyingi hufunzwa kwa seti kubwa za data za picha, kama vile [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), na zinaweza kutumiwa kutengeneza picha mpya au kuhariri picha zilizopo kwa mbinu za kujaza sehemu zilizokosekana, kuongeza ubora na kuweka rangi. Mifano ni pamoja na [modeli za GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modeli za Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), na modeli za Imagen.

![Uzalishaji wa picha](../../../translated_images/sw/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modeli za kutengeneza maandishi na msimbo ni modeli zinazozalisha maandishi au msimbo. Mara nyingi hutumiwa kufupisha maandishi, kutafsiri na kujibu maswali. Modeli za kutengeneza maandishi mara nyingi hufunzwa kwa seti kubwa za data za maandishi, kama vile [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), na zinaweza kutumiwa kutengeneza maandishi mapya au kujibu maswali. Modeli za kutengeneza msimbo, kama vile [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), mara nyingi hufunzwa kwa seti kubwa za data za msimbo, kama vile GitHub, na zinaweza kutumiwa kutengeneza msimbo mpya au kurekebisha hitilafu katika msimbo uliopo.

![Uzalishaji wa maandishi na msimbo](../../../translated_images/sw/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Usanifu wa Kisimbaji-Kisimbuaji dhidi ya Kisimbuaji Pekee

Ili kuzungumzia aina tofauti za usanifu wa LLM, tutumie mlinganisho.

Wazia kwamba meneja wako amekupa kazi ya kuandika jaribio kwa wanafunzi. Una wenzako wawili; mmoja anasimamia kuunda maudhui na mwingine anasimamia kuyapitia.

Muundaji wa maudhui ni kama modeli ya kisimbuaji pekee: anaweza kuangalia mada, kuona ulichokwishaandika, kisha kuendelea kutengeneza maudhui kulingana na muktadha huo. Modeli hizi zina uwezo mkubwa wa kuandika maudhui ya kuvutia na yenye taarifa, lakini si chaguo bora kila wakati ikiwa kazi ni kuainisha, kupata au kusimba taarifa pekee. Mifano ya familia za modeli za kisimbuaji pekee ni modeli za GPT na Llama.

Mkaguzi ni kama modeli ya kisimbaji pekee. Huangalia kozi iliyoandikwa na majibu, hutambua uhusiano baina yake na kuelewa muktadha, lakini si mzuri katika kutengeneza maudhui. Mfano wa modeli ya kisimbaji pekee ni BERT.

Wazia kwamba tungekuwa na mtu ambaye anaweza pia kuunda na kukagua jaribio; huyo angekuwa modeli ya kisimbaji-kisimbuaji. Baadhi ya mifano ni BART na T5.

### Huduma dhidi ya Modeli

Sasa, tuzungumzie tofauti kati ya huduma na modeli. Huduma ni bidhaa inayotolewa na Mtoa Huduma wa Wingu, na mara nyingi huwa mchanganyiko wa modeli, data na vipengele vingine. Modeli ndiyo sehemu kuu ya huduma, na mara nyingi huwa modeli ya msingi, kama vile LLM.

Huduma mara nyingi huboreshwa kwa matumizi ya uzalishaji na huwa rahisi kutumia kuliko modeli kupitia kiolesura cha picha. Hata hivyo, huduma hazipatikani bure kila wakati, na zinaweza kuhitaji usajili au malipo ili zitumike. Kwa malipo hayo, mtumiaji hutumia vifaa na rasilimali za mmiliki wa huduma, hupunguza gharama na anaweza kupanua matumizi kwa urahisi. Mfano wa huduma ni [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), inayotoa mpango wa malipo kulingana na matumizi, yaani watumiaji hutozwa sawia na kiwango wanachotumia huduma. Azure OpenAI Service pia hutoa usalama wa kiwango cha biashara na mfumo wa AI inayowajibika juu ya uwezo wa modeli.

Modeli ni vipengee vya mtandao wa neva: vigezo, uzani, usanifu, tokenizer na usanidi saidizi. Kuendesha modeli ndani ya kifaa au katika mazingira binafsi kunahitaji vifaa vinavyofaa, miundombinu ya kuiendesha, ufuatiliaji na leseni inayooana ya msimbo huria au/leseni ya uzani wazi au leseni ya kibiashara. Modeli zenye uzani wazi kama Llama 4 au modeli za Mistral zinaweza kupangishwa na mtumiaji mwenyewe, lakini bado zinahitaji nguvu ya kompyuta na utaalamu wa uendeshaji.

## Jinsi ya kujaribu na kuboresha modeli tofauti ili kuelewa utendaji wake kwenye Azure

Baada ya timu yetu kuchunguza hali ya sasa ya LLM na kubaini baadhi ya modeli zinazofaa kwa hali zao, hatua inayofuata ni kuzijaribu kwa kutumia data na mzigo wao wa kazi. Huu ni mchakato wa kurudia, unaotekelezwa kwa majaribio na vipimo.
Modeli nyingi tulizotaja katika aya zilizotangulia (modeli za OpenAI, modeli zenye uzani wazi kama Llama 4 na Mistral, na modeli za Hugging Face) zinapatikana katika [Modeli za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), iliyokuwa ikiitwa Azure AI Studio/Azure AI Foundry ni jukwaa jumuishi la Azure la kujenga programu na mawakala wa AI. Huwasaidia wasanidi kudhibiti mzunguko mzima wa maisha ya bidhaa, kuanzia majaribio na tathmini hadi usambazaji, ufuatiliaji na usimamizi. Katalogi ya modeli katika Microsoft Foundry humwezesha mtumiaji:

- Kupata modeli ya msingi anayohitaji katika katalogi, ikijumuisha modeli zinazouzwa na Azure na modeli kutoka kwa washirika na watoa huduma wa jumuiya. Watumiaji wanaweza kuchuja kulingana na kazi, mtoa huduma, leseni, chaguo la usambazaji au jina.

![Katalogi ya modeli](../../../translated_images/sw/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Kukagua kadi ya modeli, ikijumuisha maelezo ya kina kuhusu matumizi yaliyokusudiwa na data ya mafunzo, sampuli za msimbo na matokeo ya tathmini kutoka kwenye maktaba ya ndani ya tathmini.

![Kadi ya modeli](../../../translated_images/sw/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Kulinganisha vipimo linganishi vya modeli na seti za data zinazopatikana katika sekta ili kutathmini ni ipi inayokidhi mahitaji ya biashara, kupitia kidirisha cha [Vipimo Linganishi vya Modeli](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Vipimo linganishi vya modeli](../../../translated_images/sw/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Kufanya mafunzo ya ziada kwa modeli zinazotumika kwa kutumia data maalumu ya mafunzo ili kuboresha utendaji wa modeli kwa mzigo mahususi wa kazi, kwa kutumia uwezo wa majaribio na ufuatiliaji wa Microsoft Foundry.

![Mafunzo ya ziada ya modeli](../../../translated_images/sw/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Kusambaza modeli ya awali iliyofunzwa au toleo lililofanyiwa mafunzo ya ziada kwenye sehemu ya mwisho ya hitimisho la wakati halisi iliyo mbali, kwa kutumia kompyuta inayosimamiwa au chaguo za usambazaji usio na seva, ili programu ziweze kuitumia.

![Usambazaji wa modeli](../../../translated_images/sw/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Si modeli zote katika katalogi zinapatikana kwa sasa kwa ajili ya urekebishaji maalum na/au usambazaji wa kulipia kadri unavyotumia. Angalia kadi ya modeli kwa maelezo kuhusu uwezo na vikwazo vya modeli.

## Kuboresha matokeo ya LLM

Tumechunguza pamoja na timu yetu ya kampuni changa aina mbalimbali za LLM na jukwaa la wingu (Microsoft Foundry) linalotuwezesha kulinganisha modeli tofauti, kuzitathmini kwa kutumia data ya majaribio, kuboresha utendaji, na kuzisambaza kwenye vituo vya mwisho vya inference.

Lakini ni wakati gani wanapaswa kufikiria kurekebisha modeli badala ya kutumia modeli iliyofunzwa awali? Je, kuna mbinu nyingine za kuboresha utendaji wa modeli kwenye mizigo mahususi ya kazi?

Kuna mbinu kadhaa ambazo biashara zinaweza kutumia kupata matokeo zinazohitaji kutoka kwa LLM. Unapotumia LLM katika mazingira ya uzalishaji, unaweza kuchagua aina tofauti za modeli zenye viwango tofauti vya mafunzo, pamoja na viwango tofauti vya utata, gharama na ubora. Hizi hapa ni baadhi ya mbinu:

- **Uhandisi wa vidokezo kwa muktadha**. Wazo ni kutoa muktadha wa kutosha unapotoa kidokezo ili kuhakikisha unapata majibu unayohitaji.

- **Uzalishaji Ulioboreshwa kwa Urejeshaji, RAG**. Kwa mfano, data yako inaweza kuwa katika hifadhidata au sehemu ya mwisho ya wavuti. Ili kuhakikisha data hii, au sehemu yake, inajumuishwa wakati wa kutoa kidokezo, unaweza kupata data husika na kuijumuisha katika kidokezo cha mtumiaji.

- **Modeli iliyorekebishwa**. Hapa, unaifundisha modeli zaidi kwa kutumia data yako mwenyewe, jambo linaloifanya modeli iwe sahihi zaidi na kuitikia mahitaji yako, lakini huenda likawa na gharama kubwa.

![Usambazaji wa LLM](../../../translated_images/sw/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Chanzo cha picha: [Njia Nne Ambazo Biashara Husambaza LLM | Blogu ya Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Uhandisi wa Vidokezo kwa Muktadha

LLM zilizofunzwa awali hufanya kazi vizuri sana katika kazi za jumla za lugha asilia, hata unapozitumia kwa kidokezo kifupi, kama vile sentensi ya kukamilisha au swali—huku ndiko kunakoitwa kujifunza kwa “zero-shot”.

Hata hivyo, kadiri mtumiaji anavyoweza kueleza ombi lake kwa kina na kutoa mifano—yaani, Muktadha—ndivyo jibu litakavyokuwa sahihi zaidi na karibu zaidi na matarajio ya mtumiaji. Katika hali hii, tunazungumzia kujifunza kwa “one-shot” ikiwa kidokezo kina mfano mmoja tu, na kujifunza kwa “few-shot” ikiwa kina mifano kadhaa.
Uhandisi wa vidokezo kwa muktadha ndiyo njia yenye gharama nafuu zaidi ya kuanzia.

### Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG)

LLM zina kikwazo cha kutumia tu data iliyotumika wakati wa mafunzo yake ili kutoa jibu. Hii inamaanisha kwamba hazijui chochote kuhusu mambo yaliyotokea baada ya mchakato wake wa mafunzo, na haziwezi kufikia taarifa zisizo za umma (kama vile data za kampuni).
Hili linaweza kutatuliwa kwa kutumia RAG, mbinu inayoongeza data za nje kwenye kidokezo katika mfumo wa vipande vya hati, huku ikizingatia vikomo vya urefu wa kidokezo. Mbinu hii inasaidiwa na zana za hifadhidata za vekta (kama vile [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) ambazo hupata vipande muhimu kutoka vyanzo mbalimbali vya data vilivyobainishwa awali na kuviongeza kwenye Muktadha wa kidokezo.

Mbinu hii husaidia sana biashara ambayo haina data ya kutosha, muda wa kutosha au rasilimali za kutosha za kurekebisha LLM, lakini bado inataka kuboresha utendaji kwenye kazi mahususi na kupunguza hatari ya majibu yaliyobuniwa, yaliyopitwa na wakati au yasiyoungwa mkono na ushahidi.

### Modeli iliyorekebishwa

Fine-tuning ni mchakato unaotumia ujifunzaji wa uhamishaji ili ‘kurekebisha’ modeli kwa kazi ya hatua inayofuata au kutatua tatizo mahususi. Tofauti na kujifunza kwa few-shot na RAG, mchakato huu huzalisha modeli mpya yenye uzani na upendeleo uliosasishwa. Unahitaji seti ya mifano ya mafunzo inayojumuisha ingizo moja (kidokezo) na matokeo yanayohusiana nalo (ukamilishaji).
Hii ndiyo njia inayopendelewa ikiwa:

- **Kutumia modeli ndogo maalum kwa kazi**. Biashara inataka kurekebisha modeli ndogo kwa kazi finyu badala ya kutoa vidokezo mara kwa mara kwa modeli kubwa ya kisasa zaidi, ili kupata suluhisho la gharama nafuu na la haraka zaidi.

- **Kuzingatia muda wa kusubiri**. Muda wa kusubiri ni muhimu kwa matumizi mahususi, kwa hivyo haiwezekani kutumia vidokezo virefu sana, au idadi ya mifano ambayo modeli inapaswa kujifunza kutokana nayo haingii ndani ya kikomo cha urefu wa kidokezo.

- **Kurekebisha tabia thabiti**. Biashara ina mifano mingi ya ubora wa juu na inataka modeli ifuate kwa uthabiti muundo wa kazi, umbizo la matokeo, toni au mtindo mahususi wa eneo la maarifa. Ikiwa tatizo kuu ni ukweli mpya au maarifa ya faragha yanayobadilika mara kwa mara, tumia RAG badala ya kutegemea fine-tuning pekee.

### Modeli iliyofunzwa

Kufundisha LLM kuanzia mwanzo bila shaka ndiyo mbinu ngumu na changamano zaidi kutumia; inahitaji data nyingi sana, rasilimali zenye ujuzi na nguvu ya kutosha ya kompyuta. Chaguo hili linapaswa kuzingatiwa tu katika hali ambapo biashara ina matumizi mahususi ya eneo la maarifa na data nyingi zinazohusu eneo hilo.

## Jaribio la maarifa

Ni mbinu gani inaweza kuwa nzuri ya kuboresha matokeo ya ukamilishaji wa LLM?

1. Uhandisi wa vidokezo kwa muktadha
1. RAG
1. Modeli iliyorekebishwa

J: Zote tatu zinaweza kusaidia. Anza na uhandisi wa vidokezo na muktadha ili kufanya maboresho ya haraka, na utumie RAG wakati modeli inahitaji ukweli wa sasa au data ya faragha ya biashara. Chagua fine-tuning unapokuwa na mifano ya kutosha ya ubora wa juu na unahitaji modeli ifuate kwa uthabiti kazi, umbizo, toni au muundo wa eneo la maarifa.

## 🚀 Changamoto

Soma zaidi kuhusu jinsi unavyoweza [kutumia RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) kwa biashara yako.

## Hongera kwa Kazi Nzuri, Endelea Kujifunza

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa mafunzo ya Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kuongeza maarifa yako ya Generative AI!

Nenda kwenye Somo la 3 ambapo tutaangalia jinsi ya [kujenga kwa Uwajibikaji kwa kutumia Generative AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->