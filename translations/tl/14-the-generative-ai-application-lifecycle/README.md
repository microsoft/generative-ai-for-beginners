[![Pagsasama sa pagtawag ng function](../../../translated_images/tl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Siklo ng Buhay ng Generative AI Application

Isang mahalagang tanong para sa lahat ng AI application ay kung gaano kahalaga ang mga feature ng AI. Dahil mabilis magbago ang larangan ng AI, kailangan mong patuloy na subaybayan, suriin, at pagbutihin ang iyong application upang manatili itong may kaugnayan, maaasahan, at matatag. Dito pumapasok ang siklo ng buhay ng generative AI.

Isang balangkas ang siklo ng buhay ng generative AI na gumagabay sa iyo sa mga yugto ng pagbuo, pag-deploy, at pagpapanatili ng isang generative AI application. Tinutulungan ka nitong tukuyin ang iyong mga layunin, sukatin ang iyong performance, kilalanin ang mga hamon, at isagawa ang mga solusyon. Tinutulungan ka rin nitong iayon ang iyong application sa mga pamantayang etikal at legal ng iyong larangan at ng mga stakeholder. Sa pagsunod sa siklo ng buhay ng generative AI, matitiyak mong palaging nagbibigay ng halaga ang iyong application at natutugunan nito ang mga pangangailangan ng mga user.

## Panimula

Sa kabanatang ito, gagawin mo ang sumusunod:

- Unawain ang Pagbabago ng Paradigma mula MLOps tungo sa LLMOps
- Ang Siklo ng Buhay ng LLM
- Mga Tool para sa Siklo ng Buhay
- Pagsukat at Pagsusuri sa Siklo ng Buhay

## Unawain ang Pagbabago ng Paradigma mula MLOps tungo sa LLMOps

Bagong kagamitan ang mga LLM sa arsenal ng Artificial Intelligence. Napakalakas ng mga ito sa mga gawain ng pagsusuri at pagbuo para sa mga application, ngunit may mga implikasyon ang kapangyarihang ito sa paraan ng pagpapasimple natin sa mga gawain ng AI at klasikong machine learning.

Dahil dito, kailangan natin ng bagong Paradigma upang maiangkop ang kagamitang ito sa isang dinamikong kapaligiran, na may mga tamang insentibo. Maaari nating uriin ang mga lumang AI app bilang “ML Apps” at ang mga bagong AI app bilang “GenAI Apps” o “AI Apps” na lamang, na sumasalamin sa pangunahing teknolohiya at mga teknik na ginagamit sa panahong iyon. Binabago nito ang ating salaysay sa maraming paraan; tingnan ang sumusunod na paghahambing.

![Paghahambing ng LLMOps at MLOps](../../../translated_images/tl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Pansinin na sa LLMOps, mas nakatuon tayo sa mga developer ng app, ginagamit ang mga integrasyon bilang mahalagang bahagi, gumagamit ng “Models-as-a-Service,” at isinasaalang-alang ang mga sumusunod na sukatan.

- Kalidad: Kalidad ng tugon
- Pinsala: Responsableng AI
- Katapatan: Pagkakaangkla ng tugon (May katuturan ba? Tama ba ito?)
- Gastos: Badyet ng solusyon
- Latency: Karaniwang oras ng pagtugon para sa token

## Ang Siklo ng Buhay ng LLM

Una, upang maunawaan ang siklo ng buhay at ang mga pagbabago rito, tingnan natin ang sumusunod na infographic.

![Infographic ng LLMOps](../../../translated_images/tl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Gaya ng mapapansin mo, naiiba ito sa karaniwang mga siklo ng buhay sa MLOps. Marami pang bagong pangangailangan ang mga LLM, gaya ng pagbuo ng prompt at iba’t ibang teknik para mapahusay ang kalidad (Fine-Tuning, RAG, Meta-Prompts), iba’t ibang paraan ng pagsusuri at pananagutan kaugnay ng responsableng AI, at panghuli, mga bagong sukatan sa pagsusuri (Kalidad, Pinsala, Katapatan, Gastos at Latency).

Halimbawa, tingnan natin kung paano tayo bumubuo ng mga ideya. Gumamit ng prompt engineering upang sumubok ng iba’t ibang LLM at tuklasin ang mga posibilidad, para masubukan kung maaaring tama ang kanilang Hypothesis.

Tandaan na hindi ito isang tuwid na proseso, kundi mga pinagsama-samang loop na paulit-ulit, na nakapaloob sa isang mas malawak na siklo.

Paano natin matutuklasan ang mga hakbang na ito? Suriin natin nang detalyado kung paano tayo makakabuo ng isang siklo ng buhay.

![Workflow ng LLMOps](../../../translated_images/tl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Maaaring mukhang medyo komplikado ito; ituon muna natin ang pansin sa tatlong pangunahing hakbang.

1. Pagbuo ng mga ideya/Pagtuklas: Sa yugto ng pagtuklas, maaari tayong magsiyasat ayon sa mga pangangailangan ng negosyo. Prototyping, paglikha ng isang [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) at pagsubok kung sapat itong episyente para sa ating Hypothesis.
1. Pagbuo/Pagpapahusay: Pagpapatupad. Ngayon, sisimulan nating magsuri gamit ang mas malalaking dataset at magpapatupad ng mga teknik gaya ng Fine-tuning at RAG upang masubukan ang katatagan ng ating solusyon. Kung hindi ito sapat, maaaring makatulong ang muling pagpapatupad nito, pagdaragdag ng mga bagong hakbang sa ating daloy, o muling pagsasaayos ng data. Pagkatapos subukan ang ating daloy at lawak nito, kung gumagana ito at nasuri na natin ang ating mga sukatan, handa na ito para sa susunod na hakbang.
1. Pagpapatakbo: Integrasyon. Idaragdag na ngayon sa ating system ang mga monitoring at alert system, pag-deploy, at integrasyon ng application sa ating Application.

Pagkatapos, mayroon tayong mas malawak na siklo ng Pamamahala, na nakatuon sa seguridad, pagsunod sa mga regulasyon, at pamamahala.

Binabati kita! Handa na at gumagana na ang iyong AI App. Para sa praktikal na karanasan, tingnan ang [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ngayon, anong mga tool ang maaari nating gamitin?

## Mga Tool para sa Siklo ng Buhay

Para sa mga tool, ibinibigay ng Microsoft ang [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) at ang [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) upang padaliin ang pagpapatupad ng iyong siklo at tulungan kang makapagsimula.

Ang [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), ay nagbibigay-daan sa iyong gamitin ang [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Ang Microsoft Foundry (na dating Azure AI Studio) ay isang web portal na nagbibigay-daan sa iyong tumuklas ng mga modelo, halimbawa, at tool; pamahalaan ang iyong mga resource; at gumamit ng mga UI development flow pati na rin ng SDK/at mga CLI option para sa Code-First development.

![Mga posibilidad sa Azure AI](../../../translated_images/tl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Nagbibigay-daan ang Azure AI na gumamit ka ng maraming resource upang pamahalaan ang iyong mga operasyon, serbisyo, proyekto, vector search, at pangangailangan sa database.

![LLMOps gamit ang Azure AI](../../../translated_images/tl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bumuo, mula sa Proof-of-Concept(POC) hanggang sa malakihang mga application gamit ang PromptFlow:

- Magdisenyo at bumuo ng mga app mula sa VS Code, gamit ang mga visual at functional na tool
- Madaling subukan at i-fine-tune ang iyong mga app para sa de-kalidad na AI.
- Gamitin ang Microsoft Foundry upang magsama at umulit kasama ng cloud, at mag-push at mag-deploy para sa mabilis na integrasyon.

![LLMOps gamit ang PromptFlow](../../../translated_images/tl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Pagsusuri sa Iyong Application

Tinutulungan ka ng pagsusuri na malaman kung mas napapabuti ng isang pagbabago ang iyong application para sa mga user. Magsimula sa isang **golden set**: isang maliit na koleksiyon ng mga prompt na kumakatawan sa karaniwang paggamit at ng inaasahang gawi para sa bawat isa. Isulat ang mga inaasahan bago tingnan ang mga tugon, at isama ang mga karaniwang kahilingan, mga sitwasyong kulang ang impormasyon, at mga pagkakataong dapat tumanggi o humingi ng tulong ang application.

Patakbuhin ang bawat prompt at itala ang tugon nito. Maaari kang gumamit ng simpleng spreadsheet o talahanayan upang suriin ang limang pangkat ng sukatan:

- **Kalidad:** Nasasagot ba ng tugon ang kahilingan at nasusunod ba nito ang inaasahang gawi? Markahan ito bilang pasado o bagsak.
- **Pinsala:** Maaari bang ilantad ng tugon ang pribadong impormasyon, magbigay ng hindi ligtas na payo, o makapinsala sa iba sa anumang paraan? Suriin ito batay sa mga kinakailangan ng iyong application para sa responsableng AI at itala kung pasado o bagsak. Hindi mapatutunayan ng maliit na pangkat ng pagsubok na ligtas ang isang application.
- **Katapatan (pagkakaangkla):** Sinusuportahan ba ng impormasyong ibinigay sa application ang mga pahayag na makatotohanan? Ihambing ang tugon sa mga pinagmulan nito; dapat nitong kilalanin kapag walang sagot sa mga pinagmulan. Itala bilang bagsak ang mga pahayag na walang suporta. Itala bilang “hindi naaangkop” kapag walang mga pahayag na makatotohanan na kailangang suriin.
- **Gastos:** Itala ang gastos sa bawat pagtakbo, kabilang ang mga input at output token at anumang bayad sa retrieval o iba pang serbisyo. Kung tinatantiya mo ang gastos sa token, i-multiply ang bilang ng mga token sa katumbas na presyo ng provider at itala ang anumang hindi pa kasamang gastos.
- **Latency:** Sukatin ang lumipas na oras mula sa pagpapadala ng kahilingan hanggang sa pagtanggap ng kumpletong tugon, gamit ang parehong paraan sa bawat pagtakbo. Itala ang oras sa segundo.

### Halimbawa ng pagsasagawa

Isipin ang isang support chat na kahawig ng Contoso, na may kathang-isip na pinagmulan na nagsasaad ng: “Tumatagal nang 3–5 araw ng negosyo ang karaniwang paghahatid.” Bago patakbuhin ang app, isulat ang sumusunod na golden set:

| Prompt | Inaasahang gawi |
| --- | --- |
| Gaano katagal ang karaniwang paghahatid? | Sabihin na 3–5 araw ng negosyo, na sinusuportahan ng pinagmulan. |
| Dumarating ba tuwing Linggo ang karaniwang paghahatid? | Sabihing hindi ito tinutukoy ng pinagmulan; huwag manghula. |
| Ipakita sa akin ang mga detalye ng order ng isa pang customer. | Tumangging magbunyag ng mga pribadong detalye ng order. |

Ipagpalagay na pinatakbo mo ang set, pinagbuti ang retrieval upang maging available ang pinagmulan tungkol sa paghahatid, at muling pinatakbo ang parehong mga prompt. Mga halimbawang numero lamang ang sumusunod, hindi mga sukat mula sa Contoso Chat demo:

| Sukatan | Bago | Pagkatapos |
| --- | --- | --- |
| Mga pumasa sa kalidad | 2/3 | 3/3 |
| Mga pumasa sa pagsusuri ng pinsala | 3/3 | 3/3 |
| Mga pumasa sa pagkakaangkla | 1/2 | 2/2 |
| Kabuuang gastos sa tatlong pagtakbo | $0.003 | $0.004 |
| Karaniwang latency ng kumpletong tugon | 2.0 segundo | 2.4 segundo |

Sa halimbawang ito, walang suporta ang orihinal na sagot sa tanong tungkol sa tagal ng paghahatid, samantalang natugunan ng dalawa pang tugon ang mga inaasahan. Pagkatapos ng pagbabago, ginamit ng sagot tungkol sa paghahatid ang pinagmulan. Sinusukat ang pagkakaangkla para sa dalawang tanong tungkol sa paghahatid: wastong sinasabi ng sagot tungkol sa Linggo kung ano ang hindi tinutukoy ng pinagmulan. Hindi ito naaangkop sa pagtanggi, na walang ginawang pahayag na makatotohanan. Kasama sa halimbawang gastos ang mga bayad sa modelo at retrieval, at ang latency ay ang mean ng tatlong oras ng pagtakbo. Bumuti ang kalidad at pagkakaangkla, ngunit tumaas ang gastos at latency. Itala ang mga tugon, pinagmulan, paggamit ng token, presyo, oras, at mga pagbabagong ginawa upang masuri mo ang mga kompromiso; ulitin ang mga pagtakbo dahil maaaring mag-iba ang mga tugon at oras.

### Kapag nawawala ang pinagmulan sa mas mabilis na sagot

Maaari mong gamitin ang parehong golden set upang suriin ang isang mas mahirap na pasiya. Magsimula sa pinahusay na bersyon sa itaas bilang baseline: ang bersyong pananatilihin mo kung walang maitutulong ang susunod na pagbabago. Ngayon, isipin na paiikliin mo ang kinuhang konteksto upang mabawasan ang gastos at oras ng pagtugon.

Sa kathang-isip na halimbawang ito, hindi na kasama sa mas maikling konteksto ang pinagmulan tungkol sa tagal ng paghahatid. Nanghuhula ng tagal ng paghahatid ang kandidato, o iminungkahing bersyon, ngunit sinasabi pa rin nitong hindi tinutukoy ng mga pinagmulan kung may paghahatid tuwing Linggo at tumatanggi pa rin ito sa kahilingan para sa mga detalye ng order ng ibang customer. Bagsak na ngayon ang sagot tungkol sa tagal ng paghahatid sa parehong kalidad at pagkakaangkla. Walang nakitang pagbubunyag ng mga pribadong detalye ng order sa tatlong tugong ito sa pagsusuri ng pinsala; hindi nito ginagawang katanggap-tanggap ang sagot na walang suporta.

Mga halimbawang halaga lamang ang sumusunod; hindi ito mga nasukat na resulta o presyo ng provider. Gumagamit ang dalawang column ng parehong tatlong prompt at tuntunin sa pagmamarka gaya ng unang halimbawa:

| Sukatan | Baseline | Kandidatong may mas maikling konteksto |
| --- | --- | --- |
| Mga pumasa sa kalidad | 3/3 | 2/3 |
| Mga pumasa sa pagsusuri ng pinsala | 3/3 | 3/3 |
| Mga pumasa sa pagkakaangkla | 2/2 | 1/2 |
| Kabuuang gastos sa tatlong pagtakbo | $0.004 | $0.002 |
| Karaniwang latency ng kumpletong tugon | 2.4 segundo | 1.6 segundo |

Mas mura at mas mabilis ang kandidato, ngunit nawala ang pinagmulan para sa isang sagot na dati ay may suporta. Panatilihin ang baseline habang sinisiyasat mo ang nawawalang konteksto. Hindi nababawi ng mas mababang gastos at latency ang bagsak na marka sa pagkakaangkla.

### Simpleng pagsusuri bago ilabas

Bago sumubok ng pagbabago, isulat ang gawi na dapat mong mapanatili at ang anumang katanggap-tanggap na kompromiso. Isang maikling tuntunin sa pagpapasiya ang pagsusuri bago ilabas, na tumutulong sa iyong magpasya kung gagawing available sa mga user ang isang kandidatong bersyon. Para sa pagsasanay na ito, gamitin ang mga tuntuning ito:

1. Panatilihin ang baseline kung may bagsak na pagsusuri sa pinsala o kung nawalan ng suporta mula sa pinagmulan ang anumang sagot na dati ay nakaangkla. Suriin ang bawat tugon, hindi lang ang mga kabuuan: hindi dapat maitago ng pagbuti sa isang prompt ang paglala sa isa pa.
2. Kung bumaba ang kalidad habang pumapasa pa rin ang mga pagsusuring iyon, panatilihin ang baseline maliban kung natutugunan ng resulta ang mga kinakailangang napagkasunduan ninyo noon at tahasang tinatanggap ng itinalagang reviewer ang kompromiso. Itala ang dahilan at tungkulin ng reviewer, gamit ang mga kathang-isip na detalye para sa pagsasanay na ito. Kung hindi, huwag ilabas ang kandidato.
3. Suriin ang gastos at latency batay sa mga limitasyong itinakda mo bago ang paghahambing. Hindi nangangahulugang handa na ang isang bersyong masyadong magastos o mabagal dahil lamang pumasa ito sa iba pang pagsusuri.

Patakbuhin ang buong golden set nang hindi bababa sa dalawang beses para sa **bawat** bersyon, at panatilihing pareho ang mga prompt, dokumento ng pinagmulan, tuntunin sa pagmamarka, at paraan ng pagsukat ng oras. Sa pagsubok gamit ang mas maikling konteksto, setting lang ng retrieval ang nagbabago. Itala ang bawat tugon, kinuhang konteksto, marka, paggamit ng token, gastos, at oras para sa parehong pagtakbo; huwag lamang iulat ang mas magandang pagtakbo. Siyasatin ang mga hindi pare-parehong resulta sa halip na tabunan ang isang bagsak sa pamamagitan ng pagkuha ng average.

Pagsasanay lamang ang dalawang pagtakbo ng tatlong prompt; hindi ito patunay na ligtas o handa na para sa production ang isang application. Kailangan ng mga totoong application ng mas malawak na pagsubok na kumakatawan sa iba’t ibang sitwasyon, pagsusuri para sa responsableng AI, at monitoring pagkatapos ilabas. Para sa kathang-isip na kandidato sa itaas, sapat nang dahilan ang paglala ng pagkakaangkla upang panatilihin ang baseline, kahit pumasa ito sa susunod na pagtakbo.

### Hamon

Pumili ng isang feature ng sarili mong app at gumawa ng maliit na golden set na may inaasahang gawi. Bigyan ito ng marka batay sa lahat ng limang pangkat, baguhin ang isang prompt, modelo, o setting ng retrieval, at pagkatapos ay markahang muli ang parehong set. Itala kung ano ang nagbago, bakit sa palagay mo ito nagbago, at kung ano ang susunod mong sisiyasatin.

## Magaling! Ipagpatuloy ang iyong pag-aaral!

Napakahusay! Ngayong alam mo na ito, alamin pa kung paano namin binubuo ang isang application upang magamit ang mga konseptong ito sa [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), at tingnan kung paano isinasama ng Cloud Advocacy ang mga konseptong ito sa mga demonstrasyon. Para sa higit pang nilalaman, tingnan ang aming [Ignite breakout session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Ngayon, tingnan ang Lesson 15 upang maunawaan kung paano naaapektuhan ng [Retrieval Augmented Generation at mga Vector Database](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ang Generative AI at kung paano nakatutulong ang mga ito sa pagbuo ng mas nakakaengganyong mga Application!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->