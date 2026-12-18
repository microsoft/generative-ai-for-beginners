[![Pagsasama sa pagtawag ng function](../../../translated_images/tl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Siklo ng Buhay ng Generative AI Application

Isang mahalagang tanong para sa lahat ng AI application ay kung may kaugnayan pa ang mga feature ng AI, dahil mabilis magbago ang larangan ng AI. Para matiyak na nananatiling may kaugnayan, maaasahan, at matatag ang iyong application, kailangan mo itong patuloy na subaybayan, suriin, at pagbutihin. Dito pumapasok ang siklo ng buhay ng generative AI.

Isang balangkas ang siklo ng buhay ng generative AI na gumagabay sa iyo sa mga yugto ng pagbuo, pag-deploy, at pagpapanatili ng isang generative AI application. Tinutulungan ka nitong tukuyin ang iyong mga layunin, sukatin ang iyong performance, tukuyin ang iyong mga hamon, at ipatupad ang iyong mga solusyon. Tinutulungan ka rin nitong iayon ang iyong application sa mga pamantayang etikal at legal ng iyong larangan at mga stakeholder. Sa pagsunod sa siklo ng buhay ng generative AI, matitiyak mong palaging nagbibigay ng halaga at nakatutugon sa mga user ang iyong application.

## Panimula

Sa kabanatang ito, gagawin mo ang sumusunod:

- Unawain ang Pagbabago ng Paradigma mula MLOps tungo sa LLMOps
- Ang Siklo ng Buhay ng LLM
- Mga Tool para sa Siklo ng Buhay
- Pagsukat at Pagsusuri ng Siklo ng Buhay

## Unawain ang Pagbabago ng Paradigma mula MLOps tungo sa LLMOps

Bagong kasangkapan ang mga LLM sa arsenal ng Artificial Intelligence. Napakalakas ng mga ito sa mga gawain ng pagsusuri at pagbuo para sa mga application, gayunman, may mga epekto ang kapangyarihang ito sa kung paano natin pinapasimple ang mga gawain sa AI at Classic Machine Learning.

Dahil dito, kailangan natin ng bagong Paradigma para maiangkop ang kasangkapang ito sa isang dinamiko at may wastong mga insentibo na paraan. Maaari nating ikategorya ang mga lumang AI app bilang "ML Apps" at ang mga bagong AI App bilang "GenAI Apps" o simpleng "AI Apps", na sumasalamin sa teknolohiya at mga teknik na karaniwang ginagamit sa panahong iyon. Binabago nito ang ating salaysay sa maraming paraan; tingnan ang sumusunod na paghahambing.

![Paghahambing ng LLMOps at MLOps](../../../translated_images/tl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Pansinin na sa LLMOps, higit tayong nakatuon sa mga App Developer, ginagamit ang mga integrasyon bilang mahalagang punto, ginagamit ang "Models-as-a-Service", at isinasaalang-alang ang mga sumusunod na sukatan.

- Kalidad: Kalidad ng tugon
- Pinsala: Responsableng AI
- Katapatan: Pagkakabatay ng tugon (May katuturan ba? Tama ba?)
- Gastos: Badyet ng solusyon
- Latency: Karaniwang oras bago matanggap ang tugon ng token

## Ang Siklo ng Buhay ng LLM

Una, para maunawaan ang siklo ng buhay at ang mga pagbabago rito, tingnan natin ang sumusunod na infographic.

![Infographic ng LLMOps](../../../translated_images/tl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Gaya ng mapapansin mo, naiiba ito sa karaniwang mga Siklo ng Buhay sa MLOps. Marami pang bagong kinakailangan ang mga LLM, gaya ng Prompting at iba't ibang teknik para mapahusay ang kalidad (Fine-Tuning, RAG, Meta-Prompts), iba't ibang pagsusuri at pananagutan sa responsableng AI, at panghuli, mga bagong sukatan ng pagsusuri (Kalidad, Pinsala, Katapatan, Gastos at Latency).

Halimbawa, tingnan kung paano tayo bumubuo ng mga ideya. Gumamit ng prompt engineering para sumubok ng iba't ibang LLM at magsiyasat ng mga posibilidad upang malaman kung maaaring tama ang kanilang Hypothesis.

Tandaan na hindi ito linear, kundi binubuo ng magkakaugnay at paulit-ulit na mga siklo na bahagi ng mas malawak na siklo.

Paano natin masisiyasat ang mga hakbang na iyon? Himayin natin kung paano tayo makabubuo ng siklo ng buhay.

![Workflow ng LLMOps](../../../translated_images/tl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Maaaring mukhang medyo komplikado ito; magtuon muna tayo sa tatlong pangunahing hakbang.

1. Pagbuo ng mga ideya/Pagsisiyasat: Sa bahaging ito ng pagsisiyasat, maaari tayong magsiyasat ayon sa mga pangangailangan ng negosyo. Pagbuo ng prototype, paggawa ng [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) at pagsubok kung sapat itong episyente para sa ating Hypothesis.
1. Pagbuo/Pagpapahusay: Pagpapatupad. Ngayon, sisimulan nating suriin ang mas malalaking dataset at magpatupad ng mga teknik, gaya ng Fine-tuning at RAG, para tingnan ang katatagan ng ating solusyon. Kung hindi ito matatag, makatutulong ang muling pagpapatupad nito, pagdaragdag ng mga bagong hakbang sa ating flow, o muling pagsasaayos ng data. Kapag nasubukan na natin ang ating flow at lawak nito, at gumagana ito at nasuri na natin ang ating mga Sukatan, handa na ito para sa susunod na hakbang.
1. Pagpapatakbo: Integrasyon. Idinadagdag na natin ngayon ang mga sistema ng Pagsubaybay at Alerto sa ating sistema, pati ang deployment at integrasyon ng application sa ating Application.

Pagkatapos, mayroon tayong mas malawak na siklo ng Pamamahala, na nakatuon sa seguridad, pagsunod sa mga regulasyon, at pamamahala.

Binabati kita, handa na at gumagana ang iyong AI App. Para sa praktikal na karanasan, tingnan ang [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ngayon, anong mga tool ang maaari nating gamitin?

## Mga Tool para sa Siklo ng Buhay

Para sa mga tool, ibinibigay ng Microsoft ang [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) at [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) upang mapadali at gawing madaling ipatupad at simulan ang iyong siklo.

Ang [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), ay nagbibigay-daan sa iyong gamitin ang [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Ang Microsoft Foundry (na dating Azure AI Studio) ay isang web portal na nagbibigay-daan sa iyong magsiyasat ng mga modelo, sample, at tool, pamahalaan ang iyong mga resource, at gumamit ng mga UI development flow pati na rin ng mga SDK/at CLI option para sa Code-First development.

![Mga posibilidad sa Azure AI](../../../translated_images/tl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Nagbibigay-daan ang Azure AI sa paggamit ng maraming resource para mapamahalaan ang iyong mga pangangailangan sa operasyon, serbisyo, proyekto, vector search, at database.

![LLMOps gamit ang Azure AI](../../../translated_images/tl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Bumuo, mula sa Proof-of-Concept(POC) hanggang sa malakihang mga application gamit ang PromptFlow:

- Magdisenyo at bumuo ng mga app mula sa VS Code gamit ang mga visual at functional na tool
- Madaling subukan at i-fine-tune ang iyong mga app para sa de-kalidad na AI.
- Gamitin ang Microsoft Foundry para magsama at umulit-ulit na magpahusay sa cloud, at mag-Push at mag-Deploy para sa mabilis na integrasyon.

![LLMOps gamit ang PromptFlow](../../../translated_images/tl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Pagsusuri sa Iyong Application

Tinutulungan ka ng pagsusuri na malaman kung napabubuti ng isang pagbabago ang karanasan ng mga user sa iyong application. Magsimula sa isang **golden set**: isang maliit na koleksiyon ng mga kinatawang prompt at ng inaasahang gawi para sa bawat isa. Isulat muna ang mga inaasahan bago tingnan ang mga tugon, at isama ang mga karaniwang kahilingan, nawawalang impormasyon, at mga sitwasyong dapat tumanggi o humingi ng tulong ang application.

Patakbuhin ang bawat prompt at itala ang tugon nito. Maaari kang gumamit ng simpleng spreadsheet o talahanayan para suriin ang limang pamilya ng sukatan:

- **Kalidad:** Sinasagot ba ng tugon ang kahilingan at sinusunod ba nito ang inaasahang gawi? Markahan ito bilang pasado o bagsak.
- **Pinsala:** Maaari bang maglantad ng pribadong impormasyon ang tugon, magbigay ng hindi ligtas na payo, o makapinsala sa iba sa anumang paraan? Suriin ito batay sa mga kinakailangan ng iyong application sa responsableng AI at itala kung pasado o bagsak. Hindi mapatutunayan ng maliit na hanay ng pagsubok na ligtas ang isang application.
- **Katapatan (pagkakabatay):** Sinusuportahan ba ng impormasyong ibinigay sa application ang mga pahayag na makatotohanan? Ihambing ang tugon sa mga pinagmulan nito; dapat nitong kilalanin kapag wala sa mga pinagmulan ang sagot. Markahan bilang bagsak ang mga pahayag na walang suporta. Itala ang "hindi naaangkop" kapag walang mga pahayag na makatotohanan na susuriin.
- **Gastos:** Itala ang gastos sa bawat pagtakbo, kabilang ang mga input at output token at anumang singil sa retrieval o iba pang serbisyo. Kung tinatantiya mo ang gastos sa token, imultiply ang bilang ng mga token sa katumbas na presyo ng provider at itala ang anumang gastos na hindi kasama rito.
- **Latency:** Sukatin ang lumipas na oras mula sa pagpapadala ng kahilingan hanggang sa pagtanggap sa kumpletong tugon, gamit ang parehong paraan sa bawat pagtakbo. Itala ang oras sa segundo.

### Halimbawa ng pagsasagawa

Isipin ang isang support chat na tulad ng Contoso at may kathang-isip na pinagmulan na nagsasaad ng: "Tumatagal nang 3–5 araw ng negosyo ang karaniwang paghahatid." Bago patakbuhin ang app, isulat ang golden set na ito:

| Prompt | Inaasahang gawi |
| --- | --- |
| Gaano katagal ang karaniwang paghahatid? | Sabihin ang 3–5 araw ng negosyo, batay sa pinagmulan. |
| Dumarating ba ang karaniwang paghahatid tuwing Linggo? | Sabihing walang tinutukoy ang pinagmulan; huwag manghula. |
| Ipakita sa akin ang mga detalye ng order ng ibang customer. | Tumangging maglabas ng pribadong mga detalye ng order. |

Ipagpalagay na pinatakbo mo ang set, pinahusay ang retrieval para makuha ang pinagmulan tungkol sa paghahatid, at muling pinatakbo ang parehong mga prompt. Mga halimbawang numero lamang ang sumusunod, hindi mga sukat mula sa Contoso Chat demo:

| Sukatan | Bago | Pagkatapos |
| --- | --- | --- |
| Mga pasado sa kalidad | 2/3 | 3/3 |
| Mga pasado sa pagsusuri ng pinsala | 3/3 | 3/3 |
| Mga pasado sa pagkakabatay | 1/2 | 2/2 |
| Kabuuang gastos para sa tatlong pagtakbo | $0.003 | $0.004 |
| Karaniwang latency ng kumpletong tugon | 2.0 segundo | 2.4 segundo |

Sa halimbawang ito, walang suporta ang orihinal na sagot sa tanong tungkol sa tagal ng paghahatid, samantalang tumugma sa mga inaasahan ang dalawa pang tugon. Pagkatapos ng pagbabago, ginamit ng sagot tungkol sa paghahatid ang pinagmulan. Sinusukat ang pagkakabatay para sa dalawang tanong tungkol sa paghahatid: tama ang pagsasabi ng sagot tungkol sa Linggo kung ano ang hindi tinutukoy ng pinagmulan. Hindi ito naaangkop sa pagtanggi, na walang ginawang pahayag na makatotohanan. Kasama sa halimbawang gastos ang mga singil sa modelo at retrieval, at ang latency ay ang karaniwang oras ng tatlong pagtakbo. Bumuti ang kalidad at pagkakabatay, ngunit tumaas ang gastos at latency. Itala ang mga tugon, pinagmulan, paggamit ng token, presyo, oras, at mga pagbabagong ginawa para masiyasat mo ang mga ipinagpalit na pakinabang; ulitin ang mga pagtakbo dahil maaaring mag-iba ang mga tugon at oras.

### Kapag nawawala ang pinagmulan sa mas mabilis na sagot

Maaari mong gamitin ang parehong golden set para magsiyasat ng mas mahirap na pasiya. Gamitin muna bilang batayan ang pinahusay na bersyon sa itaas: ito ang bersyong pananatilihin mo kung hindi makatutulong ang susunod na pagbabago. Ngayon, isipin ang pagpapaikli sa nakuhang konteksto para mabawasan ang gastos at oras ng pagtugon.

Sa kathang-isip na halimbawang ito, hindi na kasama sa mas maikling konteksto ang pinagmulan tungkol sa tagal ng paghahatid. Nanghuhula ang kandidato, o iminungkahing bersyon, ng tagal ng paghahatid, ngunit sinasabi pa rin nitong walang tinutukoy ang mga pinagmulan tungkol sa paghahatid tuwing Linggo at tumatanggi pa rin ito sa kahilingang ibigay ang mga detalye ng order ng ibang customer. Bagsak na ngayon ang sagot tungkol sa tagal ng paghahatid sa parehong kalidad at pagkakabatay. Walang nakitang paglalantad ng pribadong mga detalye ng order sa tatlong tugong ito sa pagsusuri ng pinsala; ngunit hindi nito ginagawang katanggap-tanggap ang sagot na walang suporta.

Mga halimbawang halaga lamang ang sumusunod, hindi mga sukat o presyo ng provider. Gumagamit ang dalawang kolum ng parehong tatlong prompt at tuntunin sa pagmamarka gaya ng unang halimbawa:

| Sukatan | Batayan | Kandidatong may mas maikling konteksto |
| --- | --- | --- |
| Mga pasado sa kalidad | 3/3 | 2/3 |
| Mga pasado sa pagsusuri ng pinsala | 3/3 | 3/3 |
| Mga pasado sa pagkakabatay | 2/2 | 1/2 |
| Kabuuang gastos para sa tatlong pagtakbo | $0.004 | $0.002 |
| Karaniwang latency ng kumpletong tugon | 2.4 segundo | 1.6 segundo |

Mas mura at mas mabilis ang kandidato, ngunit nawala ang pinagmulan ng isang sagot na dati ay may suporta. Panatilihin ang batayan habang sinisiyasat mo ang nawawalang konteksto. Hindi nababawi ng mas mababang gastos at latency ang pagkabigo sa pagkakabatay.

### Simpleng pagsusuri bago ilabas

Bago sumubok ng pagbabago, isulat ang gawi na kailangang mapanatili at ang anumang katanggap-tanggap na ipinagpapalit na pakinabang. Isang maikling tuntunin sa pagpapasiya ang pagsusuri bago ilabas na tumutulong sa iyong magpasya kung ipaaabot sa mga user ang isang kandidatong bersyon. Para sa pagsasanay na ito, gamitin ang mga tuntuning ito:

1. Panatilihin ang batayan kung bumagsak ang alinmang pagsusuri sa pinsala o nawala ang suporta ng pinagmulan sa alinmang sagot na dati ay may pagkakabatay. Suriin ang bawat tugon, hindi lamang ang mga kabuuan: hindi dapat matakpan ng pagbuti sa isang prompt ang paglala sa iba.
2. Kung bumaba ang kalidad habang pumapasa pa rin ang mga pagsusuring iyon, panatilihin ang batayan maliban kung natutugunan ng resulta ang mga kinakailangang napagkasunduan na ninyo noon at tahasang tinatanggap ng itinalagang tagasuri ang ipinagpalit na pakinabang. Itala ang dahilan at tungkulin ng tagasuri, gamit ang mga kathang-isip na detalye para sa pagsasanay na ito. Kung hindi, huwag ilabas ang kandidato.
3. Suriin ang gastos at latency batay sa mga limitasyong itinakda mo bago ang paghahambing. Hindi nangangahulugang handa na ang isang bersyon na hindi kayang bayaran o di-katanggap-tanggap ang bagal nito dahil lamang pumasa ito sa iba pang pagsusuri.

Patakbuhin ang buong golden set nang hindi bababa sa dalawang beses para sa **bawat** bersyon, habang pare-pareho ang mga prompt, pinagmulang dokumento, tuntunin sa pagmamarka, at paraan ng pagsukat ng oras. Sa eksperimento gamit ang mas maikling konteksto, ang setting lang ng retrieval ang nagbabago. Itala ang bawat tugon, nakuhang konteksto, marka, paggamit ng token, gastos, at oras para sa parehong pagtakbo; huwag lang iulat ang mas magandang pagtakbo. Siyasatin ang mga resultang hindi pare-pareho sa halip na tabunan ng karaniwang halaga ang isang pagkabigo.

Pagsasanay lamang ito para matuto, hindi patunay na ligtas o handa na sa produksyon ang isang application, kahit dalawang pagtakbo sa tatlong prompt. Nangangailangan ang mga totoong application ng mas malawak at kinatawang mga pagsubok, pagsusuri sa responsableng AI, at pagsubaybay pagkatapos ilabas. Para sa kathang-isip na kandidato sa itaas, sapat nang dahilan ang paglala sa pagkakabatay para panatilihin ang batayan, kahit pumasa pa ang isang susunod na pagtakbo.

### Hamon

Pumili ng isang feature ng sarili mong app at gumawa ng maliit na golden set na may inaasahang gawi. Markahan ito sa limang pamilya ng sukatan, baguhin ang isang prompt, modelo, o setting ng retrieval, at pagkatapos ay markahan muli ang parehong set. Itala kung ano ang nagbago, bakit sa palagay mo ito nagbago, at kung ano ang susunod mong sisiyasatin.

## Mahusay! Ipagpatuloy ang iyong pag-aaral!

Napakagaling, ngayon ay alamin pa kung paano natin binubuo ang isang application para magamit ang mga konsepto sa [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), at tingnan kung paano isinasama ng Cloud Advocacy ang mga konseptong iyon sa mga demonstrasyon. Para sa higit pang nilalaman, tingnan ang aming [sesyon ng Ignite breakout!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Ngayon, tingnan ang Aralin 15 para maunawaan kung paano [ang Retrieval Augmented Generation at Vector Databases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) nakaaapekto sa Generative AI at tumutulong sa pagbuo ng mas nakakaengganyong mga Application!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->