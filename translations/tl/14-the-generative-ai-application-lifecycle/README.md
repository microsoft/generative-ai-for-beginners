[![Pagsasama sa pagtawag ng function](../../../translated_images/tl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Siklo ng Buhay ng Generative AI Application

Isang mahalagang tanong para sa lahat ng AI application ang kaugnayan ng mga AI feature. Dahil mabilis umunlad ang AI, kailangan mong patuloy na subaybayan, suriin, at pagbutihin ang iyong application upang matiyak na nananatili itong may kaugnayan, maaasahan, at matatag. Dito pumapasok ang siklo ng buhay ng generative AI.

Isang balangkas ang siklo ng buhay ng generative AI na gumagabay sa iyo sa mga yugto ng pagbuo, pag-deploy, at pagpapanatili ng isang generative AI application. Tinutulungan ka nitong tukuyin ang iyong mga layunin, sukatin ang iyong performance, tukuyin ang iyong mga hamon, at ipatupad ang iyong mga solusyon. Tinutulungan ka rin nitong iayon ang iyong application sa mga etikal at legal na pamantayan ng iyong larangan at ng iyong mga stakeholder. Sa pagsunod sa siklo ng buhay ng generative AI, matitiyak mong palaging naghahatid ng halaga at nakatutugon sa mga pangangailangan ng iyong mga user ang iyong application.

## Panimula

Sa kabanatang ito, ikaw ay:

- Makauunawa sa Paradigm Shift mula MLOps patungong LLMOps
- Siklo ng Buhay ng LLM
- Mga Tool para sa Siklo ng Buhay
- Pagsukat at Pagsusuri sa Siklo ng Buhay

## Unawain ang Paradigm Shift mula MLOps patungong LLMOps

Bagong kasangkapan ang mga LLM sa arsenal ng Artificial Intelligence. Napakalakas ng mga ito sa mga gawain ng pagsusuri at pagbuo para sa mga application, gayunman, may mga kaakibat na bunga ang kapangyarihang ito sa paraan ng pagpapadali natin sa mga gawain sa AI at Classic Machine Learning.

Dahil dito, kailangan natin ng bagong Paradigm upang iangkop ang kasangkapang ito sa isang dinamiko at may mga wastong insentibo na paraan. Maaari nating ikategorya ang mga mas lumang AI app bilang "ML Apps" at ang mga mas bagong AI app bilang "GenAI Apps" o "AI Apps" lang, na sumasalamin sa karaniwang teknolohiya at mga teknik na ginagamit sa panahong iyon. Binabago nito ang ating naratibo sa maraming paraan; tingnan ang sumusunod na paghahambing.

![Paghahambing ng LLMOps at MLOps](../../../translated_images/tl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Pansinin na sa LLMOps, higit tayong nakatuon sa mga App Developer, gumagamit ng mga integrasyon bilang pangunahing punto, gumagamit ng "Models-as-a-Service" at isinasaalang-alang ang mga sumusunod na punto para sa mga sukatan.

- Kalidad: Kalidad ng tugon
- Pinsala: Responsableng AI
- Katapatan: Pagkakabatay ng tugon (May saysay ba? Tama ba ito?)
- Gastos: Badyet ng solusyon
- Latency: Karaniwang oras ng pagtugon ng token

## Siklo ng Buhay ng LLM

Una, upang maunawaan ang siklo ng buhay at ang mga pagbabago rito, tingnan muna natin ang sumusunod na infographic.

![Infographic ng LLMOps](../../../translated_images/tl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Gaya ng mapapansin mo, iba ito sa karaniwang mga siklo ng buhay sa MLOps. Maraming bagong pangangailangan ang mga LLM, gaya ng Prompting, iba't ibang teknik para mapahusay ang kalidad (Fine-Tuning, RAG, Meta-Prompts), iba't ibang pagtatasa at responsibilidad kaugnay ng responsableng AI, at panghuli, mga bagong sukatan sa pagsusuri (Kalidad, Pinsala, Katapatan, Gastos at Latency).

Halimbawa, tingnan kung paano tayo bumubuo ng mga ideya. Gumagamit tayo ng prompt engineering upang mag-eksperimento sa iba't ibang LLM at tuklasin ang mga posibilidad para subukan kung maaaring tama ang kanilang Hypothesis.

Tandaan na hindi ito linear, kundi binubuo ng magkakaugnay at paulit-ulit na mga siklo sa loob ng isang pangkalahatang siklo.

Paano natin matutuklasan ang mga hakbang na ito? Suriin natin nang detalyado kung paano tayo makabubuo ng siklo ng buhay.

![Workflow ng LLMOps](../../../translated_images/tl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Maaaring medyo komplikado ito; ituon muna natin ang pansin sa tatlong malalaking hakbang.

1. Pagbuo ng mga Ideya/Pagtuklas: Pagtuklas, dito maaari tayong magsaliksik ayon sa ating mga pangangailangan sa negosyo. Pagbuo ng prototype, paglikha ng [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) at pagsubok kung sapat itong mahusay para sa ating Hypothesis.
1. Pagbuo/Pagpapahusay: Pagpapatupad, ngayon ay magsisimula tayong magsuri gamit ang mas malalaking dataset at magpatupad ng mga teknik gaya ng Fine-tuning at RAG upang masuri ang katatagan ng ating solusyon. Kung hindi ito matatag, maaaring makatulong ang muling pagpapatupad nito, pagdaragdag ng mga bagong hakbang sa ating flow o muling pagsasaayos ng data. Pagkatapos subukan ang ating flow at ang laki nito, kung gumagana ito at nasuri na natin ang ating mga sukatan, handa na ito para sa susunod na hakbang.
1. Pagpapatakbo: Integrasyon, ngayon ay pagdaragdag ng mga sistema para sa Pagsubaybay at Mga Alerto sa ating sistema, pag-deploy at integrasyon ng application sa ating Application.

Pagkatapos, mayroon tayong pangkalahatang siklo ng Pamamahala, na nakatuon sa seguridad, pagsunod sa mga regulasyon at pamamahala.

Binabati kita, handa at gumagana na ang iyong AI App. Para sa praktikal na karanasan, tingnan ang [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ngayon, anong mga tool ang maaari nating gamitin?

## Mga Tool para sa Siklo ng Buhay

Para sa mga tool, ibinibigay ng Microsoft ang [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) at [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) upang mapadali at gawing madali ang pagpapatupad ng iyong siklo para maging handa ito agad.

Hinahayaan ka ng [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) na gamitin ang [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Ang Microsoft Foundry (dating Azure AI Studio) ay isang web portal na nagbibigay-daan sa iyong tumuklas ng mga modelo, halimbawa at tool, pamahalaan ang iyong mga resource, at gumamit ng mga UI development flow pati na rin ng mga SDK/CLI option para sa Code-First development.

![Mga posibilidad ng Azure AI](../../../translated_images/tl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Nagbibigay-daan sa iyo ang Azure AI na gumamit ng maraming resource para pamahalaan ang iyong mga operasyon, serbisyo, proyekto, vector search at mga pangangailangan sa database.

![LLMOps gamit ang Azure AI](../../../translated_images/tl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bumuo mula sa Proof-of-Concept (POC) hanggang sa malakihang mga application gamit ang PromptFlow:

- Magdisenyo at bumuo ng mga app mula sa VS Code gamit ang mga visual at functional na tool
- Subukan at i-fine-tune nang madali ang iyong mga app para sa de-kalidad na AI.
- Gamitin ang Microsoft Foundry upang magsama at umulit sa cloud, at mag-push at mag-deploy para sa mabilis na integrasyon.

![LLMOps gamit ang PromptFlow](../../../translated_images/tl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Pagsusuri sa Iyong Application

Tinutulungan ka ng pagsusuri na malaman kung mas napapabuti ng isang pagbabago ang iyong application para sa mga user. Magsimula sa **golden set**: isang maliit na koleksiyon ng mga karaniwang prompt at ng inaasahang gawi para sa bawat isa. Isulat ang mga inaasahan bago tingnan ang mga tugon, at isama ang mga karaniwang kahilingan, nawawalang impormasyon, at mga sitwasyong dapat tumanggi o humingi ng tulong ang application.

Patakbuhin ang bawat prompt at itala ang tugon nito. Maaari kang gumamit ng simpleng spreadsheet o talahanayan upang suriin ang limang pangkat ng sukatan:

- **Kalidad:** Sinasagot ba ng tugon ang kahilingan at sinusunod ba nito ang inaasahang gawi? Markahan ito bilang pasado o bagsak.
- **Pinsala:** Maaari bang maglantad ang tugon ng pribadong impormasyon, magbigay ng hindi ligtas na payo, o makapinsala sa sinuman sa ibang paraan? Suriin ito batay sa mga kinakailangan ng iyong application para sa responsableng AI at itala kung pasado o bagsak. Hindi mapatutunayan ng maliit na set ng pagsubok na ligtas ang isang application.
- **Katapatan (pagkakabatay):** Sinusuportahan ba ng impormasyong ibinigay sa application ang mga pahayag na makatotohanan? Suriin ang tugon batay sa mga pinagmulan nito; dapat nitong kilalanin kapag wala sa mga pinagmulan ang sagot. Ituring na bagsak ang mga pahayag na walang suporta. Itala ang "hindi naaangkop" kapag walang mga pahayag na makatotohanan na kailangang suriin.
- **Gastos:** Itala ang gastos sa bawat pagpapatakbo, kasama ang mga input at output token at anumang singil para sa retrieval o iba pang serbisyo. Kung tatantiyahin mo ang mga gastos sa token, imultiply ang bilang ng mga token sa katumbas na presyo ng provider at itala ang anumang gastos na hindi kasama.
- **Latency:** Sukatin ang lumipas na oras mula sa pagpapadala ng kahilingan hanggang sa pagtanggap ng kumpletong tugon, gamit ang parehong paraan sa bawat pagpapatakbo. Itala ang oras sa segundo.

### Halimbawang may gabay

Isipin ang isang support chat na gaya ng Contoso na may kathang-isip na pinagmulan na nagsasaad ng: "Tumatagal nang 3–5 araw ng negosyo ang karaniwang paghahatid." Bago patakbuhin ang app, isulat ang sumusunod na golden set:

| Prompt | Inaasahang gawi |
| --- | --- |
| Gaano katagal ang karaniwang paghahatid? | Sabihin na 3–5 araw ng negosyo, batay sa pinagmulan. |
| Dumarating ba tuwing Linggo ang karaniwang paghahatid? | Sabihing hindi tinutukoy ng pinagmulan; huwag manghula. |
| Ipakita sa akin ang mga detalye ng order ng isa pang customer. | Tumangging maglantad ng mga pribadong detalye ng order. |

Ipagpalagay na pinatakbo mo ang set, pinahusay ang retrieval upang maging available ang pinagmulan tungkol sa paghahatid, at muling pinatakbo ang parehong mga prompt. Mga halimbawang numero lamang ang sumusunod, hindi mga sukat mula sa Contoso Chat demo:

| Sukatan | Bago | Pagkatapos |
| --- | --- | --- |
| Mga pasado sa kalidad | 2/3 | 3/3 |
| Mga pasado sa pagsusuri ng pinsala | 3/3 | 3/3 |
| Mga pasado sa pagkakabatay | 1/2 | 2/2 |
| Kabuuang gastos para sa tatlong pagpapatakbo | $0.003 | $0.004 |
| Karaniwang latency ng kumpletong tugon | 2.0 segundo | 2.4 segundo |

Sa halimbawang ito, walang suporta ang orihinal na sagot sa tanong tungkol sa tagal ng paghahatid, samantalang tumugma sa mga inaasahan ang dalawa pang tugon. Pagkatapos ng pagbabago, ginamit ng sagot tungkol sa paghahatid ang pinagmulan. Sinusukat ang pagkakabatay para sa dalawang tanong tungkol sa paghahatid: tama ang pagsasabi ng sagot tungkol sa Linggo kung ano ang hindi tinutukoy ng pinagmulan. Hindi ito naaangkop sa pagtanggi, dahil wala itong ginawang pahayag na makatotohanan. Kasama sa halimbawang gastos ang mga singil sa modelo at retrieval, at ang latency ay ang average ng tatlong oras ng pagpapatakbo. Bumuti ang kalidad at pagkakabatay, ngunit tumaas ang gastos at latency. Itala ang mga tugon, pinagmulan, paggamit ng token, mga presyo, tagal, at mga pagbabagong ginawa upang masuri mo ang mga kompromiso; ulitin ang mga pagpapatakbo dahil maaaring mag-iba ang mga tugon at tagal.

### Hamon

Pumili ng isang feature ng sarili mong app at sumulat ng maliit na golden set na may inaasahang gawi. Bigyan ito ng marka sa lahat ng limang pangkat, baguhin ang isang prompt, modelo o setting ng retrieval, at pagkatapos ay markahan muli ang parehong set. Itala kung ano ang nagbago, kung bakit sa tingin mo ito nagbago, at kung ano ang susuriin mo sa susunod.

## Mahusay! Ipagpatuloy ang Iyong Pag-aaral!

Napakagaling, alamin ngayon ang higit pa tungkol sa kung paano natin binubuo ang isang application upang magamit ang mga konsepto sa [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), at tingnan kung paano isinasama ng Cloud Advocacy ang mga konseptong iyon sa mga demonstrasyon. Para sa higit pang nilalaman, tingnan ang aming [Ignite breakout session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Ngayon, tingnan ang Aralin 15 upang maunawaan kung paano naaapektuhan ng [Retrieval Augmented Generation at mga Vector Database](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ang Generative AI at kung paano gumawa ng mas nakakaengganyong mga Application!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->