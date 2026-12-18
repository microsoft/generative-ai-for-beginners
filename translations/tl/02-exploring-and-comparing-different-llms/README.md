# Paggalugad at paghahambing ng iba't ibang LLM

[![Paggalugad at paghahambing ng iba't ibang LLM](../../../translated_images/tl/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _I-click ang larawan sa itaas para mapanood ang video ng araling ito_

Sa nakaraang aralin, nakita natin kung paano binabago ng Generative AI ang larangan ng teknolohiya, kung paano gumagana ang malalaking modelo ng wika (LLM) at kung paano magagamit ng isang negosyo—gaya ng aming startup—ang mga ito sa mga use case nito at umunlad! Sa kabanatang ito, ihahambing natin ang iba't ibang uri ng malalaking modelo ng wika (LLM) upang maunawaan ang mga bentahe at kahinaan ng mga ito.

Ang susunod na hakbang sa paglalakbay ng aming startup ay tuklasin ang kasalukuyang kalagayan ng mga LLM at unawain kung alin ang angkop sa aming use case.

## Panimula

Tatalakayin sa araling ito ang:

- Iba't ibang uri ng LLM sa kasalukuyang larangan.
- Pagsubok, pag-ulit, at paghahambing ng iba't ibang modelo para sa iyong use case sa Azure.
- Kung paano mag-deploy ng LLM.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Piliin ang tamang modelo para sa iyong use case.
- Unawain kung paano subukan, ulitin, at pahusayin ang performance ng iyong modelo.
- Malaman kung paano nagde-deploy ng mga modelo ang mga negosyo.

## Unawain ang iba't ibang uri ng LLM

Maaaring uriin ang mga LLM sa maraming paraan batay sa arkitektura, data ng pagsasanay, at use case ng mga ito. Makakatulong ang pag-unawa sa mga pagkakaibang ito sa aming startup na pumili ng tamang modelo para sa sitwasyon, at maunawaan kung paano subukan, ulitin, at pahusayin ang performance.

Maraming iba't ibang uri ng LLM; nakadepende ang pagpili mo ng modelo sa layunin ng paggamit nito, sa data mo, sa halagang handa mong gastusin, at sa iba pa.

Depende kung gagamitin mo ang mga modelo para sa text, audio, video, pagbuo ng larawan, at iba pa, maaari kang pumili ng ibang uri ng modelo.

- **Pagkilala sa audio at pananalita**. Kapaki-pakinabang pa rin ang mga modelong tulad ng Whisper bilang mga modelong pangkalahatang gamit para sa pagkilala sa pananalita, ngunit kasama na rin sa mga opsiyon para sa production ang mas bagong mga speech-to-text na modelo gaya ng `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, at mga variant para sa diarization. Suriin ang suporta sa mga wika, diarization, real-time na paggamit, latency, at gastos para sa iyong sitwasyon. Matuto pa sa [dokumentasyon ng OpenAI para sa speech-to-text](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Pagbuo ng larawan**. Mga kilalang opsiyon sa pagbuo ng larawan ang DALL-E at Midjourney, ngunit nakasentro na ngayon ang mga image API ng OpenAI sa mga modelong GPT Image gaya ng `gpt-image-2`, habang karaniwan ding pinipili ang Stable Diffusion, Imagen, Flux, at iba pang pamilya ng modelo. Ihambing ang pagsunod sa prompt, suporta sa pag-edit, pagkontrol sa estilo, mga kinakailangan sa kaligtasan, at paglilisensiya. Matuto pa sa [gabay ng OpenAI sa pagbuo ng larawan](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) at Kabanata 9 ng kurikulum na ito.

- **Pagbuo ng text**. Saklaw na ngayon ng mga text model ang mga makabagong modelo, mga modelong pangangatwiran, mas maliliit na modelong mababa ang latency, at mga open-weight na modelo. Kabilang sa mga kasalukuyang halimbawa ang mga modelong OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4, at Mistral. Huwag pumili batay lamang sa petsa ng paglabas o presyo; ihambing ang kalidad sa gawain, latency, haba ng context window, paggamit ng mga tool, gawi sa kaligtasan, kakayahang magamit sa rehiyon, at kabuuang gastos. Magandang lugar ang [katalogo ng mga modelo ng Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) para ihambing ang mga modelong magagamit sa Azure.

- **Multimodality**. Marami sa mga kasalukuyang modelo ang nakapoproseso ng higit pa sa text. May mga tumatanggap ng input na larawan, audio, o video; may mga nakakatawag ng mga tool; at may mga espesyalisadong modelong nakakabuo ng mga larawan, audio, o video. Halimbawa, sinusuportahan ng mga kasalukuyang modelo ng OpenAI ang input na text at larawan; kayang suportahan ng mga modelo ng Gemini ang input na text, code, larawan, audio, at video depende sa variant; at mga open-weight na modelong likas na multimodal ang Llama 4 Scout at Maverick. Palaging tingnan ang card ng bawat modelo para malaman kung aling mga modality ng input at output ang sinusuportahan nito bago bumuo ng workflow batay rito.

Kapag pumili ka ng modelo, makakakuha ka ng ilang pangunahing kakayahan, ngunit maaaring hindi sapat ang mga iyon. Kadalasan, may partikular na data ang iyong kumpanya na kailangan mong ipaalam sa LLM sa kung anong paraan. May ilang paraan para gawin ito; higit pa rito sa mga susunod na seksiyon.

### Mga Foundation Model kumpara sa mga LLM

Ang terminong Foundation Model ay [nilikha ng mga mananaliksik sa Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) at binigyang-kahulugan bilang isang AI model na tumutupad sa ilang pamantayan, gaya ng:

- **Sinasanay ang mga ito gamit ang unsupervised learning o self-supervised learning**, ibig sabihin, sinasanay ang mga ito gamit ang walang-label na multimodal na data, at hindi nangangailangan ng anotasyon o paglalagay ng label ng tao sa data para sa proseso ng pagsasanay.
- **Napakalalaki ng mga ito**, at nakabatay sa napakalalalim na neural network na sinanay gamit ang bilyun-bilyong parameter.
- **Karaniwan, nilalayong magsilbing 'pundasyon' ang mga ito para sa iba pang modelo**, ibig sabihin, maaari silang gamiting panimulang batayan sa pagbuo ng iba pang modelo sa ibabaw ng mga ito, na maaaring gawin sa pamamagitan ng fine-tuning.

![Mga Foundation Model kumpara sa mga LLM](../../../translated_images/tl/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Pinagmulan ng larawan: [Mahalagang Gabay sa mga Foundation Model at Malalaking Modelo ng Wika | ni Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Para higit na linawin ang pagkakaibang ito, gamitin natin ang ChatGPT bilang halimbawa mula sa kasaysayan. Ginamit ng mga unang bersiyon ng ChatGPT ang GPT-3.5 bilang foundation model. Pagkatapos, gumamit ang OpenAI ng data para sa chat at mga teknik sa alignment upang makalikha ng naka-tune na bersiyong mas mahusay sa mga sitwasyong pang-usap, gaya ng mga chatbot. Kadalasang nagpapalipat-lipat ang mga makabagong serbisyo ng AI sa ilang variant ng modelo, kaya hindi laging iisa ang pangalan ng serbisyo at ang pangalan ng modelong nasa likod nito.

![Foundation Model](../../../translated_images/tl/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Pinagmulan ng larawan: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Open-Weight/Mga Open-Source kumpara sa Proprietary na Modelo

Ang isa pang paraan ng pag-uuri sa mga LLM ay batay sa kung open-weight, open-source, o proprietary ang mga ito.

Ginagawang available ng mga open-source at open-weight na modelo ang mga artifact ng modelo para masuri, ma-download, o mai-customize, ngunit magkakaiba ang mga lisensiya ng mga ito. Ganap na open source ang ilan, samantalang mga open-weight na modelong may mga paghihigpit sa paggamit ang iba. Kapaki-pakinabang ang mga ito kapag kailangan ng negosyo ng higit na kontrol sa deployment, lokasyon ng data, gastos, o pag-customize. Gayunpaman, kailangan pa ring suriin ng mga team ang mga tuntunin ng lisensiya, gastos sa pagpapatakbo, maintenance, mga update sa seguridad, at kalidad ng pagsusuri bago gamitin ang mga ito sa production. Kabilang sa mga halimbawa ang [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), ilang modelo ng [Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), at maraming modelong naka-host sa [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Pag-aari at naka-host ng isang provider ang mga proprietary na modelo. Kadalasang ino-optimize ang mga ito para sa pinamamahalaang paggamit sa production at maaaring mag-alok ng matibay na suporta, mga sistema ng kaligtasan, integrasyon ng tool, at kakayahang magsilbi sa malawakang paggamit. Gayunpaman, karaniwang hindi nasusuri o nababago ng mga customer ang mga timbang ng modelo, at kailangan nilang suriin ang mga tuntunin ng provider tungkol sa privacy, pagpapanatili ng data, pagsunod sa regulasyon, at katanggap-tanggap na paggamit. Kabilang sa mga halimbawa ang [mga modelo ng OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), at [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Mga Embedding kumpara sa Pagbuo ng Larawan kumpara sa Pagbuo ng Text at Code

Maaari ring uriin ang mga LLM batay sa output na ginagawa ng mga ito.

Isang hanay ng mga modelo ang mga embedding na nakapagko-convert ng text sa numerikal na anyo na tinatawag na embedding, isang numerikal na representasyon ng input na text. Pinadadali ng mga embedding para sa mga makina na maunawaan ang mga ugnayan ng mga salita o pangungusap, at maaari itong gamiting input ng iba pang modelo, gaya ng mga modelo para sa classification o clustering na mas mahusay gumana sa numerikal na data. Madalas gamitin ang mga embedding model para sa transfer learning, kung saan binubuo ang isang modelo para sa isang pantulong na gawain na maraming available na data, at pagkatapos ay ginagamit muli ang mga timbang ng modelo (mga embedding) para sa iba pang kasunod na gawain. Halimbawa ng kategoryang ito ang [mga embedding ng OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/tl/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Mga modelong bumubuo ng larawan ang mga image generation model. Madalas gamitin ang mga ito para mag-edit, mag-synthesize, at magsalin ng mga larawan. Kadalasang sinasanay ang mga ito gamit ang malalaking dataset ng mga larawan, gaya ng [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), at magagamit ang mga ito para bumuo ng mga bagong larawan o mag-edit ng mga umiiral na larawan gamit ang mga teknik na inpainting, super-resolution, at colorization. Kabilang sa mga halimbawa ang [mga modelong GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [mga modelong Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), at mga modelong Imagen.

![Pagbuo ng larawan](../../../translated_images/tl/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Mga modelong bumubuo ng text o code ang mga text at code generation model. Madalas gamitin ang mga ito para magbuod ng text, magsalin, at sumagot ng mga tanong. Kadalasang sinasanay ang mga text generation model gamit ang malalaking dataset ng text, gaya ng [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), at magagamit ang mga ito para bumuo ng bagong text o sumagot ng mga tanong. Kadalasang sinasanay ang mga code generation model, gaya ng [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), gamit ang malalaking dataset ng code, gaya ng GitHub, at magagamit ang mga ito para bumuo ng bagong code o mag-ayos ng mga bug sa umiiral na code.

![Pagbuo ng text at code](../../../translated_images/tl/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder kumpara sa Decoder-only

Para talakayin ang iba't ibang uri ng arkitektura ng mga LLM, gumamit tayo ng paghahambing.

Ipagpalagay na binigyan ka ng manager mo ng gawaing gumawa ng pagsusulit para sa mga mag-aaral. May dalawa kang kasamahan; ang isa ang nangangasiwa sa paggawa ng nilalaman at ang isa naman ang nagsusuri nito.

Katulad ng decoder-only na modelo ang tagalikha ng nilalaman: maaari niyang tingnan ang paksa, tingnan ang naisulat mo na, at pagkatapos ay ipagpatuloy ang pagbuo ng nilalaman batay sa kontekstong iyon. Mahusay silang sumulat ng kawili-wili at nagbibigay-kaalamang nilalaman, ngunit hindi sila palaging pinakamahusay na pagpipilian kapag pag-uuri, pagkuha, o pag-encode lamang ng impormasyon ang gawain. Kabilang sa mga halimbawa ng pamilya ng decoder-only na modelo ang mga modelo ng GPT at Llama.

Katulad naman ng encoder-only na modelo ang tagasuri: tinitingnan niya ang isinulat na kurso at ang mga sagot, napapansin ang ugnayan ng mga ito at nauunawaan ang konteksto, ngunit hindi siya mahusay sa pagbuo ng nilalaman. Halimbawa ng encoder-only na modelo ang BERT.

Isipin namang may isang taong kayang gumawa at magsuri ng pagsusulit; ito ang Encoder-Decoder na modelo. Kabilang sa mga halimbawa nito ang BART at T5.

### Serbisyo kumpara sa Modelo

Pag-usapan naman natin ang pagkakaiba ng serbisyo at modelo. Ang serbisyo ay produktong iniaalok ng isang Cloud Service Provider, at kadalasan ay pinagsasama nito ang mga modelo, data, at iba pang bahagi. Ang modelo ang pangunahing bahagi ng isang serbisyo, at kadalasan ay isa itong foundation model, gaya ng LLM.

Kadalasang ino-optimize ang mga serbisyo para sa paggamit sa production at mas madali itong gamitin kaysa sa mga modelo, sa pamamagitan ng graphical user interface. Gayunpaman, hindi palaging libre ang mga serbisyo, at maaaring mangailangan ang mga ito ng subscription o bayad para magamit; kapalit nito, magagamit ang kagamitan at mga mapagkukunan ng may-ari ng serbisyo, ma-optimize ang mga gastos, at madaling mapalawak ang paggamit. Halimbawa ng serbisyo ang [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), na nag-aalok ng planong bayad ayon sa paggamit, ibig sabihin, proporsyonal sa dami ng paggamit ng serbisyo ang singil sa mga user. Nag-aalok din ang Azure OpenAI Service ng seguridad na pang-enterprise at balangkas para sa responsableng AI, bukod pa sa mga kakayahan ng mga modelo.

Mga artifact ng neural network ang mga modelo: mga parameter, timbang, arkitektura, tokenizer, at sumusuportang configuration. Para patakbuhin ang isang modelo nang lokal o sa pribadong kapaligiran, kailangan ng angkop na hardware, imprastraktura para sa pagpapatakbo, monitoring, at alinman sa katugmang open-source na/lisensiyang open-weight o lisensiyang pangkomersiyo. Maaaring i-self-host ang mga open-weight na modelo gaya ng Llama 4 o mga modelo ng Mistral, ngunit kailangan pa rin ng mga ito ng kapangyarihan sa pag-compute at kasanayan sa pagpapatakbo.

## Paano subukan at ulitin ang paggamit ng iba't ibang modelo upang maunawaan ang performance ng mga ito sa Azure

Kapag nasuri na ng aming team ang kasalukuyang kalagayan ng mga LLM at natukoy ang ilang angkop na kandidato para sa mga sitwasyon nila, ang susunod na hakbang ay subukan ang mga ito gamit ang kanilang data at workload. Paulit-ulit na isinasagawa ang prosesong ito sa pamamagitan ng mga eksperimento at pagsukat.
Available ang karamihan sa mga modelong binanggit natin sa mga naunang talata (mga modelo ng OpenAI, mga open-weight na modelo gaya ng Llama 4 at Mistral, at mga modelo ng Hugging Face) sa [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), dating Azure AI Studio/Azure AI Foundry, ay isang pinag-isang Azure platform para sa pagbuo ng mga AI app at agent. Tinutulungan nito ang mga developer na pamahalaan ang buong lifecycle mula sa pag-eeksperimento at pagsusuri hanggang sa deployment, monitoring, at pamamahala. Nagbibigay-daan ang katalogo ng mga modelo sa Microsoft Foundry para sa user na:

- Hanapin sa katalogo ang nais na foundation model, kabilang ang mga modelong ibinebenta ng Azure at mga modelong mula sa mga partner at provider sa komunidad. Maaaring mag-filter ang mga user ayon sa gawain, provider, lisensiya, opsiyon sa deployment, o pangalan.

![Katalogo ng mga modelo](../../../translated_images/tl/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Suriin ang card ng modelo, kabilang ang detalyadong paglalarawan ng nilalayong paggamit at data ng pagsasanay, mga sample ng code, at mga resulta ng pagsusuri sa internal na library ng mga pagsusuri.

![Card ng modelo](../../../translated_images/tl/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Ihambing ang mga benchmark sa iba't ibang modelo at dataset na available sa industriya upang matukoy kung alin ang tumutugon sa sitwasyon ng negosyo, sa pamamagitan ng [Mga Benchmark ng Modelo](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) pane.

![Mga benchmark ng modelo](../../../translated_images/tl/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- I-fine-tune ang mga sinusuportahang modelo gamit ang pasadyang data ng pagsasanay para mapahusay ang performance ng modelo sa isang partikular na workload, gamit ang mga kakayahan sa pag-eeksperimento at pagsubaybay ng Microsoft Foundry.

![Fine-tuning ng modelo](../../../translated_images/tl/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- I-deploy ang orihinal na pre-trained na modelo o ang fine-tuned na bersiyon nito sa isang remote na real-time inference endpoint, gamit ang mga opsiyon sa pinamamahalaang compute o serverless deployment, upang magamit ito ng mga application.

![Deployment ng modelo](../../../translated_images/tl/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Hindi kasalukuyang available ang lahat ng modelo sa catalog para sa fine-tuning at/o sa deployment na pay-as-you-go. Tingnan ang model card para sa mga detalye tungkol sa mga kakayahan at limitasyon ng modelo.

## Pagpapahusay sa mga resulta ng LLM

Sinuri namin kasama ng aming startup team ang iba’t ibang uri ng LLM at isang cloud platform (Microsoft Foundry) na nagbibigay-daan sa aming paghambingin ang iba’t ibang modelo, suriin ang mga ito gamit ang test data, paghusayin ang performance, at i-deploy ang mga ito sa mga inference endpoint.

Kailan nila dapat isaalang-alang ang fine-tuning ng modelo sa halip na gumamit ng paunang sinanay na modelo? May iba pa bang paraan para mapahusay ang performance ng modelo sa mga partikular na workload?

May ilang paraang magagamit ang isang negosyo para makuha ang mga resultang kailangan nito mula sa isang LLM. Maaari kang pumili ng iba’t ibang uri ng modelo na may iba’t ibang antas ng pagsasanay kapag nagde-deploy ng LLM sa production, na may iba’t ibang antas ng pagiging kumplikado, gastos, at kalidad. Narito ang ilang paraan:

- **Prompt engineering na may konteksto**. Layunin nitong magbigay ng sapat na konteksto sa prompt para matiyak na makukuha mo ang mga sagot na kailangan mo.

- **Retrieval Augmented Generation, RAG**. Maaaring nasa database o web endpoint ang iyong data, halimbawa. Para matiyak na maisasama ang data na ito, o bahagi nito, sa oras ng pagbuo ng prompt, maaari mong kunin ang kaugnay na data at idagdag iyon sa prompt ng user.

- **Pinong-inangkop na modelo**. Dito, higit mo pang sinanay ang modelo gamit ang sarili mong data, kaya naging mas eksakto at mas tumutugon ito sa mga pangangailangan mo, pero maaaring magastos ito.

![Pag-deploy ng mga LLM](../../../translated_images/tl/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Pinagmulan ng larawan: [Apat na Paraan ng Pag-deploy ng mga LLM ng mga Enterprise | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt Engineering na may Konteksto

Napakahusay ng mga paunang sinanay na LLM sa mga pangkalahatang gawain sa natural na wika, kahit maikling prompt lang ang ibigay sa mga ito, gaya ng pangungusap na tatapusin o tanong—ang tinatawag na “zero-shot” learning.

Gayunman, habang mas malinaw na nailalarawan ng user ang tanong sa pamamagitan ng detalyadong kahilingan at mga halimbawa—ang Konteksto—mas magiging tumpak at mas malapit sa inaasahan ng user ang sagot. Sa ganitong kaso, “one-shot” learning ang tawag kapag iisang halimbawa lang ang nasa prompt, at “few-shot learning” naman kapag maraming halimbawa ang kasama.
Ang prompt engineering na may konteksto ang pinakamurang paraan para makapagsimula.

### Retrieval Augmented Generation (RAG)

May limitasyon ang mga LLM dahil ang data lang na ginamit sa pagsasanay sa mga ito ang magagamit nila sa pagbuo ng sagot. Ibig sabihin, wala silang alam tungkol sa mga katotohanang naganap pagkatapos ng proseso ng pagsasanay, at hindi nila maa-access ang impormasyong hindi pampubliko (gaya ng data ng kumpanya).
Malulutas ito sa pamamagitan ng RAG, isang pamamaraang nagdaragdag ng panlabas na data sa prompt bilang mga bahagi ng dokumento, habang isinasaalang-alang ang mga limitasyon sa haba ng prompt. Sinusuportahan ito ng mga tool para sa vector database (gaya ng [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) na kumukuha ng mga kapaki-pakinabang na bahagi mula sa iba’t ibang paunang itinakdang pinagmumulan ng data at nagdaragdag ng mga ito sa Konteksto ng prompt.

Lubhang kapaki-pakinabang ang pamamaraang ito kapag walang sapat na data, oras, o mapagkukunan ang isang negosyo para i-fine-tune ang isang LLM, pero nais pa rin nitong paghusayin ang performance sa isang partikular na workload at mabawasan ang panganib ng mga sagot na gawa-gawa, lipas na, o walang sapat na batayan.

### Pinong-inangkop na modelo

Proseso ang fine-tuning na gumagamit ng transfer learning para “iangkop” ang modelo sa isang kasunod na gawain o para lutasin ang isang partikular na problema. Di-gaya ng few-shot learning at RAG, nagreresulta ito sa pagbuo ng bagong modelo na may mga na-update na weight at bias. Nangangailangan ito ng hanay ng mga halimbawa sa pagsasanay na binubuo ng iisang input (ang prompt) at kaugnay nitong output (ang completion).
Mas mainam piliin ang paraang ito kung:

- **Paggamit ng mas maliliit na modelong nakatuon sa gawain**. Gustong i-fine-tune ng isang negosyo ang mas maliit na modelo para sa isang partikular na gawain sa halip na paulit-ulit na mag-prompt sa mas malaking frontier model, upang makakuha ng mas matipid at mas mabilis na solusyon.

- **Pagsasaalang-alang sa latency**. Mahalaga ang latency para sa isang partikular na gamit, kaya hindi puwedeng gumamit ng napakahahabang prompt, o hindi kasya sa limitasyon sa haba ng prompt ang dami ng halimbawang kailangang matutuhan ng modelo.

- **Pag-angkop ng matatag na gawi**. Maraming de-kalidad na halimbawa ang isang negosyo at nais nitong palaging sundin ng modelo ang isang padron ng gawain, format ng output, tono, o istilong partikular sa domain. Kung ang pangunahing problema ay mga bagong katotohanan o pribadong kaalamang madalas magbago, RAG ang gamitin sa halip na umasa lang sa fine-tuning.

### Sinanay na modelo

Walang dudang pinakamahirap at pinakamasalimuot na paraang gamitin ang pagsasanay ng LLM mula sa simula. Nangangailangan ito ng napakaraming data, mga bihasang tauhan, at angkop na kapangyarihan sa pag-compute. Dapat lamang isaalang-alang ang opsyong ito kapag may partikular na gamit sa isang domain ang negosyo at marami itong data na nakasentro sa domain na iyon.

## Pagsubok sa kaalaman

Ano ang maaaring maging mabisang paraan para mapahusay ang mga resulta ng completion ng LLM?

1. Prompt engineering na may konteksto
1. RAG
1. Pinong-inangkop na modelo

A: Makakatulong ang tatlo. Magsimula sa prompt engineering at konteksto para sa mabilisang pagpapahusay, at gumamit ng RAG kapag kailangan ng modelo ang mga kasalukuyang katotohanan o pribadong data ng negosyo. Piliin ang fine-tuning kapag mayroon kang sapat na de-kalidad na halimbawa at kailangan mong palaging sundin ng modelo ang isang gawain, format, tono, o padron ng domain.

## 🚀 Hamon

Magbasa pa tungkol sa kung paano mo magagamit ang [RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) para sa iyong negosyo.

## Mahusay! Ipagpatuloy ang Pag-aaral

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon sa pag-aaral ng Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para higit pang mapalawak ang kaalaman mo tungkol sa Generative AI!

Pumunta sa Aralin 3, kung saan titingnan natin kung paano [bumuo gamit ang Generative AI nang responsable](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->