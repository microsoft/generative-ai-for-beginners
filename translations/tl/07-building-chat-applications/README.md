# Pagbuo ng mga Chat Application na Pinapagana ng Generative AI

[![Pagbuo ng mga Chat Application na Pinapagana ng Generative AI](../../../translated_images/tl/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

Ngayong nakita na natin kung paano bumuo ng mga app na bumubuo ng teksto, talakayin naman natin ang mga chat application.

Naging bahagi na ng ating pang-araw-araw na buhay ang mga chat application, at higit pa ang naiaalok ng mga ito kaysa sa simpleng kaswal na pakikipag-usap. Mahahalagang bahagi ang mga ito ng serbisyo sa customer, teknikal na suporta, at maging ng mga sopistikadong sistema ng pagpapayo. Malamang na nakatanggap ka na ng tulong mula sa isang chat application kamakailan lamang. Habang isinasama natin sa mga platform na ito ang mas mahuhusay na teknolohiya gaya ng generative AI, dumarami ang mga hamon kasabay ng pagtaas ng pagiging masalimuot ng mga ito.

Narito ang ilan sa mga tanong na kailangan nating masagot:

- **Pagbuo ng app**. Paano natin mahusay na mabubuo at maisasama nang walang sagabal ang mga application na pinapagana ng AI para sa mga partikular na gamit?
- **Pagsubaybay**. Kapag na-deploy na, paano natin masusubaybayan at matitiyak na gumagana ang mga application sa pinakamataas na antas ng kalidad, kapwa sa aspekto ng paggana at pagsunod sa [anim na prinsipyo ng responsableng AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Habang lalo tayong pumapasok sa panahong itinatakda ng automation at maayos na ugnayan ng tao at makina, mahalagang maunawaan kung paano binabago ng generative AI ang saklaw, lalim, at kakayahang umangkop ng mga chat application. Susuriin sa araling ito ang mga aspekto ng arkitektura na sumusuporta sa masasalimuot na sistemang ito, tatalakayin ang mga pamamaraan ng pag-aangkop sa mga ito para sa mga gawaing partikular sa isang larangan, at susuriin ang mga panukat at pagsasaalang-alang na mahalaga upang matiyak ang responsableng pag-deploy ng AI.

## Panimula

Saklaw ng araling ito ang:

- Mga pamamaraan para mahusay na bumuo at magsama ng mga chat application.
- Kung paano maglapat ng pagpapasadya at fine-tuning sa mga application.
- Mga estratehiya at pagsasaalang-alang para epektibong masubaybayan ang mga chat application.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Ilarawan ang mga dapat isaalang-alang sa pagbuo at pagsasama ng mga chat application sa mga umiiral na sistema.
- Ipasadya ang mga chat application para sa mga partikular na gamit.
- Tukuyin ang mahahalagang panukat at pagsasaalang-alang para epektibong masubaybayan at mapanatili ang kalidad ng mga chat application na pinapagana ng AI.
- Tiyaking responsableng ginagamit ng mga chat application ang AI.

## Pagsasama ng Generative AI sa mga Chat Application

Hindi lamang pagpapatalino sa mga chat application ang layunin ng pagpapahusay sa mga ito gamit ang generative AI; layunin din nitong i-optimize ang arkitektura, performance, at user interface ng mga ito upang makapaghatid ng de-kalidad na karanasan sa user. Kabilang dito ang pagsusuri sa mga pundasyon ng arkitektura, pagsasama ng API, at mga pagsasaalang-alang sa user interface. Nilalayon ng seksiyong ito na magbigay sa iyo ng komprehensibong gabay sa pag-navigate sa mga masasalimuot na aspektong ito, isinasama mo man ang mga ito sa mga umiiral na sistema o binubuo bilang mga hiwalay na platform.

Sa pagtatapos ng seksiyong ito, magkakaroon ka ng kinakailangang kadalubhasaan upang mahusay na bumuo at magsama ng mga chat application.

### Chatbot o chat application?

Bago natin talakayin ang pagbuo ng mga chat application, paghambingin muna natin ang mga “chatbot” at “chat application na pinapagana ng AI,” na may magkakaibang tungkulin at paggana. Pangunahing layunin ng chatbot na i-automate ang mga partikular na gawain sa pakikipag-usap, gaya ng pagsagot sa mga madalas itanong o pagsubaybay sa isang pakete. Karaniwang pinapatakbo ito ng lohikang nakabatay sa mga panuntunan o ng masasalimuot na algorithm ng AI. Sa kabilang banda, mas malawak na kapaligiran ang chat application na pinapagana ng AI na idinisenyo upang suportahan ang iba't ibang anyo ng digital na komunikasyon, gaya ng mga text, boses, at video chat sa pagitan ng mga user. Pangunahing katangian nito ang pagsasama ng isang generative AI model na gumagaya sa masalimuot at parang-taong mga pag-uusap, at bumubuo ng mga tugon batay sa iba't ibang input at pahiwatig sa konteksto. Maaaring makilahok ang isang chat application na pinapagana ng generative AI sa mga talakayang walang takdang paksa, umangkop sa nagbabagong konteksto ng pag-uusap, at bumuo pa nga ng malikhain o masalimuot na diyalogo.

Inilalahad sa talahanayan sa ibaba ang mahahalagang pagkakaiba at pagkakatulad upang maunawaan natin ang natatanging papel ng mga ito sa digital na komunikasyon.

| Chatbot                               | Chat Application na Pinapagana ng Generative AI |
| ------------------------------------- | -------------------------------------- |
| Nakatuon sa gawain at nakabatay sa mga panuntunan           | Nakauunawa sa konteksto                          |
| Madalas isinasama sa mas malalaking sistema  | Maaaring maglaman ng isa o maraming chatbot      |
| Limitado sa mga naka-program na paggana       | Gumagamit ng mga generative AI model      |
| Mga espesyalisado at organisadong ugnayan | Kayang makilahok sa mga talakayang walang takdang paksa     |

### Paggamit ng mga paunang binuong kakayahan sa pamamagitan ng mga SDK at API

Kapag bumubuo ng chat application, magandang unang hakbang ang suriin kung ano na ang makukuha. Kapaki-pakinabang na estratehiya ang paggamit ng mga SDK at API sa pagbuo ng mga chat application, sa iba't ibang dahilan. Sa pagsasama ng mga SDK at API na may maayos na dokumentasyon, inihahanda mo ang iyong application para sa pangmatagalang tagumpay at tinutugunan ang mga usapin tungkol sa kakayahang lumawak at pagpapanatili.

- **Pinabibilis ang proseso ng pagbuo at binabawasan ang karagdagang gastusin**: Kung aasa ka sa mga paunang binuong kakayahan sa halip na maglaan ng malaking gastos sa pagbuo ng mga ito nang mag-isa, makapagtutuon ka sa iba pang aspekto ng iyong application na maaaring mas mahalaga para sa iyo, gaya ng lohika ng negosyo.
- **Mas mahusay na performance**: Kapag bumubuo ng paggana mula sa simula, darating ang panahong itatanong mo sa iyong sarili, “Paano ito makalalawak? Kaya ba ng application na ito ang biglaang pagdami ng mga user?” Kadalasang may nakalaang solusyon ang mga SDK at API na maayos na pinananatili para sa mga usaping ito.
- **Mas madaling pagpapanatili**: Mas madaling pamahalaan ang mga update at pagpapahusay dahil karaniwang kailangan lang i-update ang library ng karamihan sa mga API at SDK kapag may inilabas na mas bagong bersyon.
- **Pagkakaroon ng makabagong teknolohiya**: Sa paggamit ng mga modelong isinailalim sa fine-tuning at sinanay gamit ang malalawak na dataset, nagkakaroon ang iyong application ng mga kakayahan sa natural na wika.

Karaniwang kailangang kumuha ng pahintulot upang magamit ang mga serbisyong ibinibigay ng SDK o API. Madalas itong ginagawa sa pamamagitan ng paggamit ng natatanging key o authentication token. Gagamitin natin ang OpenAI Python Library upang makita kung paano ito gumagana. Maaari mo rin itong subukan sa sarili mo gamit ang sumusunod na [notebook para sa OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) o [notebook para sa Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) para sa araling ito.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Ginagamit ng halimbawa sa itaas ang modelong GPT-5 mini at ang Responses API upang kumpletuhin ang prompt, pero pansinin na itinakda muna ang API key. Magkakaroon ka ng error kung hindi mo itinakda ang key.

## Karanasan ng User (UX)

Naaangkop sa mga chat application ang mga pangkalahatang prinsipyo ng UX, pero may ilan pang dapat isaalang-alang na lalong mahalaga dahil sa mga bahaging may kinalaman sa machine learning.

- **Paraan ng pagtugon sa kalabuan**: Paminsan-minsang nagbibigay ng malabong sagot ang mga generative AI model. Makakatulong ang feature na nagbibigay-daan sa mga user na humingi ng paglilinaw kapag naranasan nila ang problemang ito.
- **Pagpapanatili ng konteksto**: Kayang tandaan ng mga advanced na generative AI model ang konteksto sa loob ng isang pag-uusap, na maaaring maging mahalaga sa karanasan ng user. Napapabuti ang karanasan ng user kapag nabibigyan sila ng kakayahang kontrolin at pamahalaan ang konteksto, pero nagdudulot din ito ng panganib na mapanatili ang sensitibong impormasyon ng user. Makakatulong ang mga pagsasaalang-alang sa tagal ng pag-iimbak ng impormasyong ito, gaya ng pagtatakda ng patakaran sa pagpapanatili, upang mabalanse ang pangangailangan sa konteksto at ang privacy.
- **Pag-personalize**: Dahil kaya nitong matuto at umangkop, nakapagbibigay ang mga AI model ng indibiduwal na karanasan sa user. Hindi lamang ipinadarama ng pag-angkop sa karanasan ng user sa pamamagitan ng mga feature gaya ng mga profile ng user na nauunawaan sila; natutulungan din sila nitong makahanap ng mga partikular na sagot, kaya nagiging mas episyente at kasiya-siya ang ugnayan.

Isang halimbawa ng pag-personalize ang mga setting na “Custom instructions” sa ChatGPT ng OpenAI. Nagbibigay-daan ito sa iyo na magbigay ng impormasyon tungkol sa iyong sarili na maaaring mahalagang konteksto para sa iyong mga prompt. Narito ang isang halimbawa ng custom instruction.

![Mga Setting ng Custom Instructions sa ChatGPT](../../../translated_images/tl/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Hinihimok ng “profile” na ito ang ChatGPT na gumawa ng lesson plan tungkol sa mga linked list. Pansinin na isinasaalang-alang ng ChatGPT na maaaring gusto ng user ng mas malalim na lesson plan batay sa kanyang karanasan.

![Isang prompt sa ChatGPT para sa lesson plan tungkol sa mga linked list](../../../translated_images/tl/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Framework ng System Message ng Microsoft para sa mga Large Language Model

[Nagbigay ang Microsoft ng gabay](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) sa pagsulat ng mga epektibong system message kapag bumubuo ng mga tugon mula sa mga LLM, na hinati sa 4 na bahagi:

1. Pagtukoy kung para kanino ang model, pati na rin sa mga kakayahan at limitasyon nito.
2. Pagtukoy sa format ng output ng model.
3. Pagbibigay ng mga partikular na halimbawang nagpapakita ng nilalayong gawi ng model.
4. Pagbibigay ng karagdagang panuntunang naglilimita sa gawi.

### Accessibility

May kapansanan man sa paningin, pandinig, pagkilos, o pag-iisip ang user, dapat magamit ng lahat ang isang chat application na mahusay ang disenyo. Inilalahad sa sumusunod na listahan ang mga partikular na feature na naglalayong pahusayin ang accessibility para sa iba't ibang kapansanan ng user.

- **Mga Feature para sa May Kapansanan sa Paningin**: Mga temang may mataas na contrast at nababagong laki ng teksto, at pagiging tugma sa mga screen reader.
- **Mga Feature para sa May Kapansanan sa Pandinig**: Mga function na text-to-speech at speech-to-text, at mga biswal na palatandaan para sa mga audio notification.
- **Mga Feature para sa May Kapansanan sa Pagkilos**: Suporta sa pag-navigate gamit ang keyboard at mga voice command.
- **Mga Feature para sa May Kapansanan sa Pag-iisip**: Mga opsyon sa pinasimpleng wika.

## Pagpapasadya at Fine-tuning para sa mga Language Model na Partikular sa Isang Larangan

Isipin ang isang chat application na nakauunawa sa mga katawagang ginagamit ng iyong kumpanya at nakahuhula sa mga partikular na tanong na karaniwang itinatanong ng mga user nito. May ilang paraang dapat banggitin:

- **Paggamit ng mga DSL model**. Ang DSL ay nangangahulugang domain-specific language. Maaari kang gumamit ng tinatawag na DSL model na sinanay para sa isang partikular na larangan upang maunawaan ang mga konsepto at sitwasyon nito.
- **Paglalapat ng fine-tuning**. Ang fine-tuning ay proseso ng higit pang pagsasanay sa iyong model gamit ang partikular na datos.

## Pagpapasadya: Paggamit ng DSL

Paggamit ng mga modelong domain-specific language (Mga DSL Model) Maaaring mapahusay ng paggamit ng mga domain-specific language model ang pakikilahok ng user sa pamamagitan ng pagbibigay ng mga ugnayang espesyalisado at naaangkop sa konteksto. Sinanay o isinailalim sa fine-tuning ang modelong ito upang maunawaan at makabuo ng tekstong may kaugnayan sa isang partikular na larangan, industriya, o paksa. Iba-iba ang mga opsyon sa paggamit ng DSL model: maaari kang magsanay nito mula sa simula o gumamit ng mga dati nang model sa pamamagitan ng mga SDK at API. Ang isa pang opsyon ay fine-tuning, na kinabibilangan ng pag-aangkop ng dati nang sinanay na model para sa isang partikular na larangan.

## Pagpapasadya: Paglalapat ng fine-tuning

Madalas isaalang-alang ang fine-tuning kapag hindi sapat ang isang paunang sinanay na model para sa isang espesyalisadong larangan o partikular na gawain.

Halimbawa, masalimuot ang mga tanong tungkol sa medisina at nangangailangan ng maraming konteksto. Kapag nag-diagnose ng pasyente ang isang propesyonal sa medisina, ibinabatay niya ito sa iba't ibang salik gaya ng pamumuhay o mga dati nang kondisyon, at maaari pa ngang umasa sa mga kamakailang medikal na journal upang tiyakin ang diagnosis. Sa ganitong masasalimuot na sitwasyon, hindi maaasahang mapagkukunan ang isang pangkalahatang gamit na AI chat application.

### Sitwasyon: isang medikal na application

Isaalang-alang ang isang chat application na idinisenyo upang tumulong sa mga medikal na propesyonal sa pamamagitan ng pagbibigay ng mabilisang sanggunian sa mga gabay sa paggamot, interaksiyon ng mga gamot, o mga kamakailang natuklasan sa pananaliksik.

Maaaring sapat ang isang pangkalahatang gamit na model para sa pagsagot sa mga batayang tanong tungkol sa medisina o pagbibigay ng pangkalahatang payo, pero maaaring mahirapan ito sa mga sumusunod:

- **Mga kasong lubhang partikular o masalimuot**. Halimbawa, maaaring itanong ng isang neurologist sa application, “Ano ang kasalukuyang pinakamahuhusay na pamamaraan sa pangangasiwa ng epilepsy na hindi tinatalaban ng gamot sa mga batang pasyente?”
- **Kakulangan sa mga kamakailang pagsulong**. Maaaring mahirapan ang isang pangkalahatang gamit na model na magbigay ng napapanahong sagot na nagsasaalang-alang sa pinakabagong mga pagsulong sa neurology at pharmacology.

Sa mga ganitong pagkakataon, malaki ang maitutulong ng pagsasailalim sa fine-tuning ng model gamit ang isang espesyalisadong medikal na dataset upang mas tumpak at maaasahan nitong matugunan ang masasalimuot na tanong tungkol sa medisina. Nangangailangan ito ng access sa malaki at nauugnay na dataset na kumakatawan sa mga hamon at tanong na partikular sa larangang kailangang tugunan.

## Mga Pagsasaalang-alang para sa De-kalidad na Karanasan sa Chat na Pinapagana ng AI

Inilalahad sa seksiyong ito ang mga pamantayan para sa mga chat application na “de-kalidad,” kabilang ang pagkolekta ng mga sukatan na magagamit sa pagkilos at pagsunod sa isang balangkas na responsableng gumagamit ng teknolohiya ng AI.

### Mahahalagang Panukat

Upang mapanatili ang mataas na kalidad ng performance ng isang application, mahalagang subaybayan ang mga pangunahing panukat at pagsasaalang-alang. Hindi lamang tinitiyak ng mga sukat na ito ang paggana ng application; sinusuri rin ng mga ito ang kalidad ng AI model at karanasan ng user. Nasa ibaba ang listahan ng mga panukat para sa batayang paggana, AI, at karanasan ng user na dapat isaalang-alang.

| Panukat                        | Kahulugan                                                                                                             | Mga Dapat Isaalang-alang ng Developer ng Chat                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Uptime**                    | Sinusukat nito ang tagal na gumagana at nagagamit ng mga user ang application.                                              | Paano mo babawasan ang downtime?                                           |
| **Oras ng Pagtugon**             | Ang tagal na ginugugol ng application sa pagsagot sa tanong ng user.                                                          | Paano mo ma-o-optimize ang pagproseso ng mga tanong upang mapabilis ang oras ng pagtugon?           |
| **Precision**                 | Ang proporsyon ng mga tamang positibong prediksyon kumpara sa kabuuang bilang ng mga positibong prediksyon                                     | Paano mo susuriin ang precision ng iyong model?                        |
| **Recall (Sensitivity)**      | Ang proporsyon ng mga tamang positibong prediksyon kumpara sa aktuwal na bilang ng mga positibo                                               | Paano mo susukatin at pahuhusayin ang recall?                                  |
| **F1 Score**                  | Ang harmonic mean ng precision at recall na nagbabalanse sa pagpapalit-palit ng dalawang ito.                                   | Ano ang target mong F1 Score? Paano mo babalansehin ang precision at recall?  |
| **Perplexity**                | Sinusukat nito kung gaano kalapit ang probability distribution na hinulaan ng model sa aktuwal na distribution ng datos. | Paano mo babawasan ang perplexity?                                         |
| **Mga Panukat sa Kasiyahan ng User** | Sinusukat nito ang pananaw ng user tungkol sa application. Kadalasang kinukuha ito sa pamamagitan ng mga survey.                                     | Gaano kadalas ka mangongolekta ng feedback mula sa mga user? Paano ka mag-aangkop batay rito? |
| **Rate ng Error**                | Ang dalas ng pagkakamali ng model sa pag-unawa o pagbuo ng output.                                                 | Anong mga estratehiya ang mayroon ka upang mabawasan ang mga error?               |
| **Mga Siklo ng Muling Pagsasanay**         | Ang dalas ng pag-update sa model upang maisama ang bagong datos at mga bagong kaalaman.                                    | Gaano kadalas mo muling sasanayin ang model? Ano ang mag-uudyok ng siklo ng muling pagsasanay?   |
| **Pagtukoy ng Anomalya**         | Mga tool at teknik para matukoy ang mga di-pangkaraniwang padron na hindi umaayon sa inaasahang gawi.                        | Paano ka tutugon sa mga anomalya?                                        |

### Pagpapatupad ng mga Kasanayan sa Responsableng AI sa mga Chat Application

Natukoy sa pamamaraan ng Microsoft sa Responsableng AI ang anim na prinsipyong dapat gumabay sa pagbuo at paggamit ng AI. Nasa ibaba ang mga prinsipyo, ang mga kahulugan ng mga ito, at ang mga dapat isaalang-alang ng developer ng chat, pati na ang dahilan kung bakit dapat seryosohin ang mga ito.

| Mga Prinsipyo             | Kahulugan ng Microsoft                                | Mga Dapat Isaalang-alang ng Developer ng Chat                                      | Bakit Ito Mahalaga                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Pagkamakatarungan               | Dapat patas ang pakikitungo ng mga AI system sa lahat ng tao.            | Tiyaking walang diskriminasyong ginagawa ang chat application batay sa data ng user.  | Upang magkaroon ng tiwala at pagiging inklusibo sa mga user; naiiwasan din ang mga legal na problema.                |
| Pagiging Maaasahan at Kaligtasan | Dapat gumana nang maaasahan at ligtas ang mga AI system.        | Magsagawa ng mga pagsubok at magpatupad ng mga mekanismong pangkaligtasan upang mabawasan ang mga error at panganib.         | Tinitiyak nito ang kasiyahan ng user at pinipigilan ang posibleng pinsala.                                 |
| Pagkapribado at Seguridad   | Dapat maging ligtas ang mga AI system at igalang ang pagkapribado.      | Magpatupad ng matibay na encryption at mga hakbang sa pagprotekta ng data.              | Upang mapangalagaan ang sensitibong data ng user at makasunod sa mga batas sa pagkapribado.                         |
| Pagiging Inklusibo          | Dapat bigyang-kakayahan ng mga AI system ang lahat at hikayatin ang pakikilahok ng mga tao. | Disenyo ng UI/UX na naa-access at madaling gamitin para sa iba’t ibang pangkat ng user. | Tinitiyak nito na mas maraming tao ang epektibong makakagamit ng application.                   |
| Pagiging Bukas           | Dapat madaling maunawaan ang mga AI system.                  | Magbigay ng malinaw na dokumentasyon at paliwanag sa mga tugon ng AI.            | Mas malamang na magtiwala ang mga user sa isang sistema kung nauunawaan nila kung paano ginagawa ang mga desisyon. |
| Pananagutan         | Dapat managot ang mga tao para sa mga AI system.          | Magtakda ng malinaw na proseso para sa pag-audit at pagpapahusay ng mga desisyon ng AI.     | Nagbibigay-daan ito sa patuloy na pagpapahusay at mga hakbang sa pagwawasto kapag may mga pagkakamali.               |

## Mga Gawain

Tingnan ang [mga gawain](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Gagabayan ka nito sa sunod-sunod na pagsasanay, mula sa pagpapatakbo ng iyong mga unang chat prompt hanggang sa pag-uuri at pagbubuod ng teksto, at marami pang iba. Tandaan na makukuha ang mga gawain sa iba’t ibang programming language!

## Magaling na Trabaho! Ipagpatuloy ang Paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksyon ng Pagkatuto sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na mapalawak ang iyong kaalaman sa Generative AI!

Pumunta sa Aralin 8 upang malaman kung paano ka makapagsisimulang [bumuo ng mga application para sa paghahanap](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->