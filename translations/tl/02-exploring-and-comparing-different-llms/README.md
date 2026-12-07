# Pagsusuri at paghahambing ng iba't ibang LLM

[![Pagsusuri at paghahambing ng iba't ibang LLM](../../../translated_images/tl/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _I-click ang larawan sa itaas upang mapanood ang video ng araling ito_

Sa nakaraang aralin, nakita natin kung paano binabago ng Generative AI ang larangan ng teknolohiya, kung paano gumagana ang Large Language Models (LLM), at kung paano magagamit ng isang negosyo—gaya ng aming startup—ang mga ito sa mga gamit nito at lumago! Sa kabanatang ito, ihahambing natin ang iba't ibang uri ng malalaking language model (LLM) upang maunawaan ang mga kalakasan at kahinaan ng mga ito.

Ang susunod na hakbang sa paglalakbay ng aming startup ay ang pagsusuri sa kasalukuyang kalagayan ng mga LLM at pag-unawa kung alin sa mga ito ang angkop sa aming gamit.

## Panimula

Tatalakayin sa araling ito ang:

- Iba't ibang uri ng LLM sa kasalukuyang kalagayan.
- Pagsubok, pag-ulit, at paghahambing ng iba't ibang modelo para sa iyong gamit sa Azure.
- Paano mag-deploy ng LLM.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Piliin ang tamang modelo para sa iyong gamit.
- Maunawaan kung paano subukan, ulitin, at pahusayin ang performance ng iyong modelo.
- Malaman kung paano nagde-deploy ng mga modelo ang mga negosyo.

## Unawain ang iba't ibang uri ng LLM

Maaaring uriin ang mga LLM sa iba't ibang paraan batay sa arkitektura, datos sa pagsasanay, at gamit ng mga ito. Makakatulong sa aming startup ang pag-unawa sa mga pagkakaibang ito upang mapili ang tamang modelo para sa sitwasyon, at maunawaan kung paano subukan, ulitin, at pahusayin ang performance.

Maraming iba't ibang uri ng LLM model. Nakadepende ang pagpili mo ng modelo sa layunin mo sa paggamit nito, sa iyong datos, sa halagang handa mong bayaran, at sa iba pa.

Depende kung gagamitin mo ang mga modelo para sa text, audio, video, pagbuo ng larawan, at iba pa, maaari kang pumili ng ibang uri ng modelo.

- **Pagkilala sa audio at pagsasalita**. Kapaki-pakinabang pa rin ang mga modelong tulad ng Whisper bilang mga pangkalahatang modelong kumikilala sa pagsasalita, ngunit kabilang na rin sa mga pagpipilian sa produksyon ang mas bagong mga speech-to-text model gaya ng `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, at mga baryanteng may diarization. Suriin ang saklaw ng mga wika, diarization, suporta sa real time, latency, at gastos para sa iyong sitwasyon. Matuto pa sa [dokumentasyon ng OpenAI tungkol sa speech-to-text](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Pagbuo ng larawan**. Kilalang mga opsyon sa pagbuo ng larawan ang DALL-E at Midjourney, ngunit nakasentro na ngayon ang mga API ng larawan ng OpenAI sa mga GPT Image model gaya ng `gpt-image-2`, habang karaniwan ding pinipili ang Stable Diffusion, Imagen, Flux, at iba pang pamilya ng modelo. Ihambing ang pagsunod sa prompt, suporta sa pag-edit, pagkontrol sa estilo, mga kinakailangan sa kaligtasan, at paglilisensya. Matuto pa sa [gabay ng OpenAI sa pagbuo ng larawan](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) at Kabanata 9 ng kurikulum na ito.

- **Pagbuo ng text**. Saklaw na ngayon ng mga text model ang mga nangungunang modelo, mga modelong may kakayahan sa pangangatwiran, mas maliliit na modelong mababa ang latency, at mga modelong may bukas na timbang. Kabilang sa mga kasalukuyang halimbawa ang mga OpenAI GPT-5.x model, Anthropic Claude 4.x model, Google Gemini 3.x model, Meta Llama 4 model, at Mistral model. Huwag pumili batay lang sa petsa ng paglabas o presyo; ihambing ang kalidad sa gawain, latency, laki ng context window, paggamit ng mga tool, gawi sa kaligtasan, kakayahang magamit sa rehiyon, at kabuuang gastos. Magandang lugar ang [katalogo ng modelo ng Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) para paghambingin ang mga modelong available sa Azure.

- **Multimodalidad**. Marami sa mga kasalukuyang modelo ang nakakaproseso ng higit pa sa text. Tumatanggap ang ilan ng mga input na larawan, audio, o video; nakakatawag ng mga tool ang ilan; at nakabubuo ng mga larawan, audio, o video ang mga espesyalisadong modelo. Halimbawa, sinusuportahan ng mga kasalukuyang modelo ng OpenAI ang text at larawan bilang input; kayang suportahan ng mga Gemini model ang text, code, larawan, audio, at video bilang input depende sa baryante; at mga multimodal na modelong likas na ganoon ang Llama 4 Scout at Maverick na may bukas na timbang. Palaging tingnan ang model card ng bawat modelo para sa mga sinusuportahang modalidad ng input at output bago bumuo ng workflow na nakabatay rito.

Kapag pumili ka ng modelo, nakakakuha ka ng ilang batayang kakayahan, ngunit maaaring hindi sapat ang mga ito. Kadalasan, may datos na partikular sa kumpanya na kailangan mong maipaalam sa LLM sa kung anong paraan. May ilang iba't ibang pagpipilian kung paano ito gagawin; tatalakayin pa natin ito sa mga susunod na seksyon.

### Mga Foundation Model kumpara sa mga LLM

Ang katawagang Foundation Model ay [likha ng mga mananaliksik sa Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) at binigyang-kahulugan bilang isang AI model na nakakatugon sa ilang pamantayan, gaya ng:

- **Sinasanay ang mga ito gamit ang unsupervised learning o self-supervised learning**, ibig sabihin, sinasanay ang mga ito gamit ang mga multimodal na datos na walang label, at hindi nangangailangan ng anotasyon o paglalagay ng label ng tao sa datos para sa proseso ng pagsasanay.
- **Napakalalaki ng mga ito**, batay sa napakalalalim na neural network na sinanay sa bilyun-bilyong parameter.
- **Karaniwang nilalayong magsilbi ang mga ito bilang ‘pundasyon’ para sa iba pang modelo**, ibig sabihin, magagamit ang mga ito bilang panimulang punto para sa pagbuo ng iba pang modelong nakabatay rito, sa pamamagitan ng fine-tuning.

![Mga Foundation Model kumpara sa mga LLM](../../../translated_images/tl/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Pinagmulan ng larawan: [Mahalagang Gabay sa mga Foundation Model at Large Language Model | ni Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Upang higit pang linawin ang pagkakaibang ito, gamitin nating halimbawa ang ChatGPT mula sa nakaraan. Gumamit ang mga naunang bersyon ng ChatGPT ng GPT-3.5 bilang foundation model. Pagkatapos, gumamit ang OpenAI ng datos na partikular sa chat at mga teknik sa alignment upang lumikha ng naka-fine-tune na bersyon na mas mahusay sa mga sitwasyong pakikipag-usap, gaya ng mga chatbot. Madalas na nagpapalipat-lipat ang mga modernong serbisyo ng AI sa ilang baryante ng modelo, kaya hindi laging iisa ang pangalan ng serbisyo at ang pangalan ng modelong pinagbabatayan nito.

![Foundation Model](../../../translated_images/tl/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Pinagmulan ng larawan: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Mga modelong may bukas na timbang/bukas na source kumpara sa mga pagmamay-aring modelo

Isa pang paraan ng pag-uuri sa mga LLM ay batay sa kung bukas ang timbang, bukas ang source, o pagmamay-ari ang mga ito.

Nagbibigay-daan ang mga open-source at open-weight model na siyasatin, i-download, o i-customize ang mga artifact ng modelo, ngunit magkakaiba ang mga lisensya ng mga ito. Ganap na open source ang ilan, samantalang mga open-weight model naman ang iba na may mga limitasyon sa paggamit. Kapaki-pakinabang ang mga ito kapag nangangailangan ang isang negosyo ng higit na kontrol sa deployment, lokasyon ng datos, gastos, o pagpapasadya. Gayunpaman, kailangan pa ring suriin ng mga team ang mga tuntunin ng lisensya, gastos sa paghahatid, pagpapanatili, mga update sa seguridad, at kalidad ng pagsusuri bago gamitin ang mga ito sa produksyon. Kabilang sa mga halimbawa ang [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), ilang [Mistral model](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), at maraming modelong naka-host sa [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Pag-aari at naka-host ng isang provider ang mga proprietary model. Madalas na ino-optimize ang mga modelong ito para sa pinamamahalaang paggamit sa produksyon at maaaring mag-alok ng mahusay na suporta, mga sistema sa kaligtasan, integrasyon ng tool, at kakayahang palakihin. Gayunpaman, karaniwang hindi nasisiyasat o nababago ng mga customer ang mga timbang ng modelo, at kailangan nilang suriin ang mga tuntunin ng provider tungkol sa privacy, pagpapanatili ng datos, pagsunod sa mga regulasyon, at katanggap-tanggap na paggamit. Kabilang sa mga halimbawa ang [mga modelo ng OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), at [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Mga embedding kumpara sa pagbuo ng larawan kumpara sa pagbuo ng text at code

Maaari ring uriin ang mga LLM batay sa output na binubuo ng mga ito.

Ang mga embedding ay pangkat ng mga modelong kayang mag-convert ng text sa anyong numerikal na tinatawag na embedding, na isang numerikal na representasyon ng input na text. Pinapadali ng mga embedding para sa mga makina na maunawaan ang mga ugnayan sa pagitan ng mga salita o pangungusap at magagamit ang mga ito bilang input ng iba pang modelo, gaya ng mga classification model o clustering model na mas mahusay ang performance sa numerikal na datos. Madalas gamitin ang mga embedding model para sa transfer learning, kung saan bumubuo ng modelo para sa isang kahaliling gawain na maraming magagamit na datos, at pagkatapos ay muling ginagamit ang mga timbang ng modelo (mga embedding) para sa iba pang kasunod na gawain. Isang halimbawa sa kategoryang ito ang [mga embedding ng OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/tl/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Mga modelong bumubuo ng larawan ang mga modelong lumilikha ng mga larawan. Madalas gamitin ang mga modelong ito sa pag-edit, pagbubuo, at pagsasalin ng larawan. Madalas sanayin ang mga modelong bumubuo ng larawan gamit ang malalaking dataset ng mga larawan, gaya ng [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), at magagamit ang mga ito upang bumuo ng mga bagong larawan o mag-edit ng mga kasalukuyang larawan gamit ang mga teknik na inpainting, super-resolution, at colorization. Kabilang sa mga halimbawa ang [mga GPT Image model](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [mga Stable Diffusion model](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), at mga Imagen model.

![Pagbuo ng larawan](../../../translated_images/tl/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Mga modelong bumubuo ng text at code ang mga modelong lumilikha ng text o code. Madalas gamitin ang mga modelong ito sa pagbubuod ng text, pagsasalin, at pagsagot sa mga tanong. Madalas sanayin ang mga modelong bumubuo ng text gamit ang malalaking dataset ng text, gaya ng [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), at magagamit ang mga ito upang bumuo ng bagong text o sumagot sa mga tanong. Madalas sanayin ang mga modelong bumubuo ng code, gaya ng [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), gamit ang malalaking dataset ng code, gaya ng GitHub, at magagamit ang mga ito upang bumuo ng bagong code o mag-ayos ng mga bug sa kasalukuyang code.

![Pagbuo ng text at code](../../../translated_images/tl/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder kumpara sa Decoder-only

Upang pag-usapan ang iba't ibang uri ng arkitektura ng mga LLM, gumamit tayo ng paghahambing.

Isipin mong binigyan ka ng manager mo ng gawaing sumulat ng pagsusulit para sa mga estudyante. Mayroon kang dalawang kasamahan; ang isa ang nangangasiwa sa paggawa ng nilalaman at ang isa naman ang nangangasiwa sa pagrerepaso nito.

Katulad ng decoder-only model ang tagalikha ng nilalaman: maaari niyang tingnan ang paksa, makita ang naisulat mo na, at pagkatapos ay ipagpatuloy ang pagbuo ng nilalaman batay sa kontekstong iyon. Napakahusay nilang sumulat ng kawili-wili at nagbibigay-kaalamang nilalaman, ngunit hindi sila palaging pinakamainam na pagpipilian kapag ang gawain ay pag-uuri, pagkuha, o pag-encode lamang ng impormasyon. Kabilang sa mga halimbawa ng mga pamilya ng decoder-only model ang mga GPT at Llama model.

Katulad naman ng encoder-only model ang tagasuri: tinitingnan niya ang kursong isinulat at ang mga sagot, napapansin ang mga ugnayan ng mga ito at nauunawaan ang konteksto, ngunit hindi siya mahusay sa pagbuo ng nilalaman. Isang halimbawa ng encoder-only model ang BERT.

Isipin namang may taong kayang gumawa at magsuri ng pagsusulit; ito ang Encoder-Decoder model. Kabilang sa mga halimbawa nito ang BART at T5.

### Serbisyo kumpara sa Modelo

Ngayon, talakayin natin ang pagkakaiba ng serbisyo at modelo. Ang serbisyo ay isang produktong iniaalok ng isang Cloud Service Provider, at madalas itong kombinasyon ng mga modelo, datos, at iba pang bahagi. Ang modelo ang pangunahing bahagi ng isang serbisyo, at madalas itong isang foundation model, gaya ng LLM.

Madalas na ino-optimize ang mga serbisyo para sa paggamit sa produksyon at mas madaling gamitin ang mga ito kaysa sa mga modelo sa pamamagitan ng graphical user interface. Gayunpaman, hindi palaging libre ang mga serbisyo, at maaaring mangailangan ng subscription o bayad upang magamit, kapalit ng paggamit sa kagamitan at mga mapagkukunan ng may-ari ng serbisyo, upang mapamahalaan ang mga gastos at madaling mapalaki ang kapasidad. Isang halimbawa ng serbisyo ang [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), na nag-aalok ng bayad batay sa aktuwal na paggamit, ibig sabihin, proporsyonal sa dami ng paggamit ng serbisyo ang sinisingil sa mga user. Nag-aalok din ang Azure OpenAI Service ng seguridad na pang-enterprise at balangkas para sa responsableng AI bukod pa sa mga kakayahan ng mga modelo.

Ang mga modelo ay mga artifact ng neural network: mga parameter, timbang, arkitektura, tokenizer, at mga sumusuportang configuration. Para magpatakbo ng modelo nang lokal o sa pribadong kapaligiran, kailangan ang angkop na hardware, imprastraktura para sa paghahatid, pagsubaybay, at alinman sa katugmang open-source/open-weight na lisensya o komersiyal na lisensya. Maaaring i-host ng sarili ang mga open-weight model gaya ng Llama 4 o mga Mistral model, ngunit nangangailangan pa rin ang mga ito ng computational power at kasanayan sa pagpapatakbo.

## Paano subukan at ulitin ang paggamit ng iba't ibang modelo upang maunawaan ang performance sa Azure

Kapag nasuri na ng aming team ang kasalukuyang kalagayan ng mga LLM at natukoy ang ilang angkop na kandidato para sa mga sitwasyon nila, ang susunod na hakbang ay subukan ang mga ito gamit ang kanilang datos at mga workload. Paulit-ulit na isinasagawa ang prosesong ito sa pamamagitan ng mga eksperimento at pagsukat.
Karamihan sa mga modelong binanggit natin sa mga naunang talata (mga modelo ng OpenAI, mga open-weight model gaya ng Llama 4 at Mistral, at mga modelo ng Hugging Face) ay available sa [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

Ang [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), na dating Azure AI Studio/Azure AI Foundry, ay isang pinag-isang Azure platform para sa pagbuo ng mga AI app at agent. Tinutulungan nito ang mga developer na pamahalaan ang buong siklo ng buhay, mula sa pag-eeksperimento at pagsusuri hanggang sa deployment, pagsubaybay, at pamamahala. Nagbibigay-daan ang katalogo ng modelo sa Microsoft Foundry sa user na:

- Hanapin sa katalogo ang foundation model na interesado sila, kabilang ang mga modelong ibinebenta ng Azure at mga modelong mula sa mga partner at provider sa komunidad. Maaaring mag-filter ang mga user ayon sa gawain, provider, lisensya, opsyon sa deployment, o pangalan.

![Katalogo ng modelo](../../../translated_images/tl/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Suriin ang model card, kabilang ang detalyadong paglalarawan ng nilalayong paggamit at datos sa pagsasanay, mga sample ng code, at mga resulta ng pagsusuri sa panloob na library ng pagsusuri.

![Model card](../../../translated_images/tl/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Ihambing ang mga benchmark ng iba't ibang modelo at dataset na available sa industriya upang matukoy kung alin ang tumutugon sa sitwasyon ng negosyo, sa pamamagitan ng pane na [Mga Benchmark ng Modelo](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Mga benchmark ng modelo](../../../translated_images/tl/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- I-fine-tune ang mga sinusuportahang modelo gamit ang pasadyang datos sa pagsasanay upang pahusayin ang performance ng modelo sa isang partikular na workload, gamit ang mga kakayahan ng Microsoft Foundry sa pag-eeksperimento at pagsubaybay.

![Fine-tuning ng modelo](../../../translated_images/tl/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- I-deploy ang orihinal na paunang sinanay na modelo o ang bersyong na-fine-tune sa isang malayuang endpoint para sa inference nang real time, gamit ang mga pinamamahalaang opsyon sa compute o serverless deployment, upang magamit ito ng mga application.

![Deployment ng modelo](../../../translated_images/tl/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Hindi lahat ng modelo sa katalogo ay kasalukuyang available para sa fine-tuning at/o deployment na pay-as-you-go. Tingnan ang model card para sa mga detalye tungkol sa mga kakayahan at limitasyon ng modelo.

## Pagpapahusay sa mga resulta ng LLM

Ginalugad namin kasama ng aming startup team ang iba’t ibang uri ng LLM at isang cloud platform (Microsoft Foundry) na nagbibigay-daan sa aming maghambing ng iba’t ibang modelo, magsuri ng mga ito gamit ang test data, magpahusay ng performance, at mag-deploy ng mga ito sa mga inference endpoint.

Pero kailan nila dapat isaalang-alang ang pag-fine-tune ng isang modelo sa halip na gumamit ng paunang sinanay na modelo? May iba pa bang paraan para mapahusay ang performance ng modelo sa mga partikular na workload?

Maraming paraang magagamit ang isang negosyo upang makuha ang mga resultang kailangan nito mula sa isang LLM. Maaari kang pumili ng iba’t ibang uri ng mga modelo na may iba’t ibang antas ng pagsasanay kapag nagde-deploy ng LLM sa production, na may iba’t ibang antas ng pagiging kumplikado, gastos, at kalidad. Narito ang ilang paraan:

- **Prompt engineering gamit ang konteksto**. Layunin nitong magbigay ng sapat na konteksto kapag gumagawa ka ng prompt upang matiyak na makukuha mo ang mga sagot na kailangan mo.

- **Retrieval Augmented Generation, RAG**. Halimbawa, maaaring nasa database o web endpoint ang iyong data. Upang matiyak na maisasama ang data na ito, o isang bahagi nito, sa oras ng paggawa ng prompt, maaari mong kunin ang kaugnay na data at idagdag ito sa prompt ng user.

- **Fine-tuned na modelo**. Dito, higit mo pang sinanay ang modelo gamit ang sarili mong data kaya naging mas tumpak at mas tumutugon ito sa mga pangangailangan mo, ngunit maaaring magastos ito.

![Deployment ng mga LLM](../../../translated_images/tl/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Pinagmulan ng larawan: [Apat na Paraan ng Pag-deploy ng mga LLM ng mga Enterprise | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt Engineering gamit ang Konteksto

Mahusay na gumagana ang mga paunang sinanay na LLM sa mga pangkalahatang gawain sa natural na wika, kahit na tawagin ang mga ito gamit ang maikling prompt, gaya ng pangungusap na kukumpletuhin o tanong — ang tinatawag na pagkatutong “zero-shot”.

Gayunpaman, kapag mas malinaw na nailalahad ng user ang kanyang tanong gamit ang detalyadong kahilingan at mga halimbawa — ang Konteksto — mas tumpak ang sagot at mas naaayon ito sa inaasahan ng user. Sa kasong ito, tinatawag itong pagkatutong “one-shot” kung iisang halimbawa lang ang kasama sa prompt, at “few-shot learning” naman kung maraming halimbawa ang kasama.
Ang prompt engineering gamit ang konteksto ang pinakamurang paraan para makapagsimula.

### Retrieval Augmented Generation (RAG)

Limitado ang mga LLM dahil ang data lamang na ginamit sa pagsasanay sa mga ito ang magagamit nila upang bumuo ng sagot. Nangangahulugan ito na wala silang alam tungkol sa mga katotohanang naganap pagkatapos ng proseso ng pagsasanay sa mga ito, at hindi nila maa-access ang hindi pampublikong impormasyon (gaya ng data ng kumpanya).
Malalampasan ito sa pamamagitan ng RAG, isang teknik na nagdaragdag ng panlabas na data sa prompt bilang mga bahagi ng dokumento, habang isinasaalang-alang ang mga limitasyon sa haba ng prompt. Sinusuportahan ito ng mga tool ng Vector database (gaya ng [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) na kumukuha ng mga kapaki-pakinabang na bahagi mula sa iba’t ibang paunang itinakdang pinagmumulan ng data at idinaragdag ang mga ito sa Konteksto ng prompt.

Lubhang kapaki-pakinabang ang teknik na ito kapag walang sapat na data, oras, o mapagkukunan ang isang negosyo para mag-fine-tune ng LLM, ngunit nais pa rin nitong pahusayin ang performance sa isang partikular na workload at bawasan ang panganib ng mga sagot na inimbento, lipas na, o walang sapat na batayan.

### Fine-tuned na modelo

Proseso ang fine-tuning na gumagamit ng transfer learning upang ‘iangkop’ ang modelo sa isang kasunod na gawain o lutasin ang isang partikular na problema. Hindi tulad ng few-shot learning at RAG, nagreresulta ito sa pagbuo ng bagong modelo na may mga na-update na weight at bias. Nangangailangan ito ng hanay ng mga halimbawa sa pagsasanay na binubuo ng iisang input (ang prompt) at ang kaugnay nitong output (ang completion).
Mas mainam ang paraang ito kung:

- **Paggamit ng mas maliliit na modelong para sa partikular na gawain**. Maaaring gustong mag-fine-tune ng isang negosyo ng mas maliit na modelo para sa isang makitid na gawain sa halip na paulit-ulit na gumamit ng mas malaking frontier model, na magreresulta sa mas matipid at mas mabilis na solusyon.

- **Pagsasaalang-alang sa latency**. Mahalaga ang latency para sa isang partikular na use case, kaya hindi posibleng gumamit ng napakahahabang prompt, o hindi kasya sa limitasyon sa haba ng prompt ang bilang ng mga halimbawang dapat matutuhan ng modelo.

- **Pag-angkop ng matatag na gawi**. Maraming de-kalidad na halimbawa ang isang negosyo at nais nitong palagiang sundin ng modelo ang isang pattern ng gawain, format ng output, tono, o estilong partikular sa domain. Kung ang pangunahing problema ay mga bagong katotohanan o pribadong kaalamang madalas magbago, gamitin ang RAG sa halip na umasa lamang sa fine-tuning.

### Sinanay na modelo

Walang alinlangang pinakamahirap at pinakamasalimuot na paraang gamitin ang pagsasanay ng LLM mula sa simula. Nangangailangan ito ng napakaraming data, mga bihasang tauhan, at angkop na kapangyarihan sa pag-compute. Dapat lamang isaalang-alang ang opsyong ito kapag may partikular sa domain na use case ang isang negosyo at marami itong data na nakatuon sa domain na iyon.

## Pagsubok sa kaalaman

Ano ang maaaring maging mahusay na paraan para mapahusay ang mga resulta ng completion ng LLM?

1. Prompt engineering gamit ang konteksto
1. RAG
1. Fine-tuned na modelo

A: Makakatulong ang tatlo. Magsimula sa prompt engineering at konteksto para sa mabilis na mga pagpapahusay, at gamitin ang RAG kapag nangangailangan ang modelo ng napapanahong mga katotohanan o pribadong data ng negosyo. Piliin ang fine-tuning kapag mayroon kang sapat na de-kalidad na mga halimbawa at kailangan mong palagiang sundin ng modelo ang isang gawain, format, tono, o pattern ng domain.

## 🚀 Hamon

Magbasa pa tungkol sa kung paano mo magagamit ang [RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) para sa iyong negosyo.

## Mahusay na Gawain, Ipagpatuloy ang Pagkatuto

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng Pagkatuto tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang higit pang palawakin ang iyong kaalaman tungkol sa Generative AI!

Pumunta sa Aralin 3 kung saan titingnan natin kung paano [bumuo gamit ang Generative AI nang responsable](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->