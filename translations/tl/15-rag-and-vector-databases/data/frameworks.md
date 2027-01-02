# Mga Framework ng Neural Network

Gaya ng natutuhan na natin, para mahusay na makapagsanay ng mga neural network, kailangan nating gawin ang dalawang bagay:

* Magsagawa ng mga operasyon sa mga tensor, halimbawa, magparami, magdagdag, at magkalkula ng ilang function gaya ng sigmoid o softmax
* Kalkulahin ang mga gradient ng lahat ng expression upang maisagawa ang optimization gamit ang gradient descent



Bagama't ang `numpy` library ay kayang gawin ang unang bahagi, kailangan natin ng mekanismo para magkalkula ng mga gradient. Sa framework na binuo natin sa nakaraang seksyon, kinailangan nating manu-manong i-program ang lahat ng derivative function sa loob ng `backward` na paraan, na nagsasagawa ng backpropagation. Sa isip, dapat bigyan tayo ng framework ng pagkakataong magkalkula ng mga gradient ng *anumang expression* na kaya nating itakda.

Mahalaga ring makapagsagawa ng mga kalkulasyon sa GPU o sa iba pang espesyal na yunit ng pagkuwenta, gaya ng TPU. Nangangailangan ng *maraming* kalkulasyon ang pagsasanay ng malalalim na neural network, at napakahalagang maisagawa nang parallel ang mga kalkulasyong iyon sa mga GPU.

> ✅ Ang ibig sabihin ng terminong 'isagawa nang parallel' ay ipamahagi ang mga kalkulasyon sa maraming device.

Sa kasalukuyan, ang dalawang pinakasikat na framework para sa neural network ay TensorFlow at PyTorch. Pareho silang nagbibigay ng mababang-antas na API para magsagawa ng mga operasyon sa mga tensor sa CPU at GPU. Bukod sa mababang-antas na API, mayroon ding API na mas mataas ang antas, na tinatawag na Keras at PyTorch Lightning, ayon sa pagkakasunod-sunod.

Mababang-antas na API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Mataas-antas na API| Keras| Pytorch

**Nagbibigay-daan sa iyo ang mga mababang-antas na API** sa parehong framework na bumuo ng tinatawag na **mga computational graph**. Tinutukoy ng graph na ito kung paano kakalkulahin ang output (karaniwan ay ang loss function) gamit ang mga ibinigay na input parameter, at maaari itong iproseso sa GPU kung mayroon nito. May mga function para mag-differentiate sa computational graph na ito at magkalkula ng mga gradient, na magagamit sa pag-optimize ng mga parameter ng modelo.

**Sa mga API na mataas ang antas** itinuturing ang mga neural network na **sunod-sunod na layer**, at mas pinadadali ang pagbuo ng karamihan sa mga neural network. Karaniwang nangangailangan ang pagsasanay ng modelo ng paghahanda ng data at pagtawag sa isang `fit` function para gawin ang trabaho.

Nagbibigay-daan ang API na mataas ang antas na mabilis kang makabuo ng mga karaniwang neural network nang hindi inaalala ang maraming detalye. Samantala, higit na kontrol sa proseso ng pagsasanay ang ibinibigay ng API na mababa ang antas, kaya madalas itong ginagamit sa pananaliksik kapag gumagawa ka ng mga bagong arkitektura ng neural network.

Mahalaga ring maunawaan na maaari mong gamitin nang magkasama ang dalawang API. Halimbawa, maaari mong buuin ang arkitektura ng sarili mong layer ng network gamit ang API na mababa ang antas, at pagkatapos ay gamitin ito sa loob ng mas malaking network na binuo at sinanay gamit ang API na mataas ang antas. O maaari kang tumukoy ng network bilang sunod-sunod na layer gamit ang API na mataas ang antas, at pagkatapos ay gamitin ang sarili mong low-level na training loop para magsagawa ng optimization. Iisa ang mga pangunahing konseptong pinagbabatayan ng dalawang API, at idinisenyo ang mga ito para mahusay na gumana nang magkasama.

## Pag-aaral

Sa kursong ito, iniaalok namin ang karamihan sa nilalaman para sa PyTorch at TensorFlow. Maaari mong piliin ang framework na gusto mo at pag-aralan lamang ang mga notebook para rito. Kung hindi ka sigurado kung aling framework ang pipiliin, magbasa ng ilang talakayan sa internet tungkol sa **PyTorch laban sa TensorFlow**. Maaari mo ring tingnan ang dalawang framework para mas maunawaan ang mga ito.

Kung maaari, gagamit kami ng mga API na mataas ang antas para maging simple. Gayunman, naniniwala kaming mahalagang maunawaan kung paano gumagana ang mga neural network mula sa mga batayang konsepto, kaya magsisimula kami sa paggamit ng API na mababa ang antas at mga tensor. Pero kung gusto mong mabilis na makapagsimula at ayaw mong gumugol ng maraming oras sa pag-aaral ng mga detalyeng ito, maaari mong laktawan ang mga iyon at dumiretso sa mga notebook na gumagamit ng API na mataas ang antas.

## ✍️ Mga Pagsasanay: Mga Framework

Ipagpatuloy ang pag-aaral mo sa mga sumusunod na notebook:

Mababang-antas na API | Notebook ng TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
Mataas-antas na API| Keras | *PyTorch Lightning*

Ngayong alam mo na ang mga framework, balikan natin ang konsepto ng overfitting.

# Overfitting

Napakahalagang konsepto sa machine learning ang overfitting, at napakahalagang maunawaan ito nang tama!

Isaalang-alang ang sumusunod na problema ng pagtantya sa 5 tuldok (na kinakatawan ng `x` sa mga graph sa ibaba):

!linear | overfit
-------------------------|--------------------------
**Linear na modelo, 2 parameter** | **Di-linear na modelo, 7 parameter**
Error sa pagsasanay = 5.3 | Error sa pagsasanay = 0
Error sa validation = 5.1 | Error sa validation = 20

* Sa kaliwa, makikita natin ang mahusay na pagtatantiya gamit ang tuwid na linya. Dahil sapat ang dami ng parameter, natutukoy nang tama ng modelo ang padron ng pagkakabahagi ng mga punto.
* Sa kanan, napakalakas ng modelo. Dahil 5 puntos lamang ang mayroon tayo at 7 ang parameter ng modelo, maaari itong mag-adjust upang dumaan sa lahat ng punto, kaya nagiging 0 ang error sa pagsasanay. Gayunman, dahil dito ay hindi natututuhan ng modelo ang tamang padron sa likod ng data, kaya napakataas ng error sa validation.

Napakahalagang magkaroon ng tamang balanse sa pagitan ng pagiging komplikado ng modelo (dami ng parameter) at dami ng sample sa pagsasanay.

## Bakit nangyayari ang overfitting

  * Hindi sapat ang data sa pagsasanay
  * Napakalakas na modelo
  * Napakaraming ingay sa input data

## Paano matutukoy ang overfitting

Gaya ng makikita mo sa graph sa itaas, matutukoy ang overfitting kapag napakababa ng error sa pagsasanay at mataas ang error sa validation. Karaniwan, habang nagsasanay, makikita nating nagsisimulang bumaba ang error sa pagsasanay at validation, at pagdating sa isang punto ay maaaring tumigil sa pagbaba at magsimulang tumaas ang error sa validation. Palatandaan ito ng overfitting, at hudyat na marahil ay dapat na nating ihinto ang pagsasanay sa puntong ito (o kahit man lang kumuha ng snapshot ng modelo).

overfitting

## Paano maiiwasan ang overfitting

Kung makita mong nangyayari ang overfitting, maaari mong gawin ang alinman sa mga sumusunod:

 * Dagdagan ang dami ng data sa pagsasanay
 * Bawasan ang pagiging komplikado ng modelo
 * Gumamit ng teknik sa regularization, gaya ng Dropout, na tatalakayin natin sa susunod.

## Overfitting at Bias-Variance Tradeoff

Sa katunayan, kaso ng mas pangkalahatang problemang tinatawag na Bias-Variance Tradeoff sa estadistika ang overfitting. Kung isasaalang-alang natin ang mga posibleng pinagmumulan ng error sa ating modelo, makikita natin ang dalawang uri ng error:

* **Mga error dahil sa bias** na dulot ng kawalan ng kakayahan ng ating algorithm na matukoy nang tama ang ugnayan sa data ng pagsasanay. Maaaring mangyari ito dahil hindi sapat ang kakayahan ng ating modelo (**underfitting**).
* **Mga error dahil sa variance**, na dulot ng pagtantiya ng modelo sa ingay sa input data sa halip na sa makabuluhang ugnayan (**overfitting**).

Habang nagsasanay, bumababa ang error dahil sa bias (habang natututuhan ng modelo nating tantiyahin ang data), at tumataas naman ang error dahil sa variance. Mahalagang ihinto ang pagsasanay—manu-mano man (kapag natukoy natin ang overfitting) o awtomatiko (sa pamamagitan ng pagdaragdag ng regularization) —upang maiwasan ang overfitting.

## Konklusyon

Sa araling ito, natutuhan mo ang mga pagkakaiba ng iba't ibang API para sa dalawang pinakasikat na AI framework, ang TensorFlow at PyTorch. Bukod dito, natutuhan mo ang isang napakahalagang paksa: ang overfitting.

## 🚀 Hamon

Makikita mo ang mga 'gawain' sa ibaba ng mga kasamang notebook; pag-aralan ang mga notebook at tapusin ang mga gawain.

## Pagbabalik-aral at Sariling Pag-aaral

Magsaliksik tungkol sa mga sumusunod na paksa:

- TensorFlow
- PyTorch
- Overfitting

Itanong sa iyong sarili ang mga sumusunod:

- Ano ang pagkakaiba ng TensorFlow at PyTorch?
- Ano ang pagkakaiba ng overfitting at underfitting?

## Takdang-aralin

Sa lab na ito, hinihiling sa iyo na lutasin ang dalawang problema sa klasipikasyon gamit ang mga fully-connected network na may isa o maraming layer, gamit ang PyTorch o TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->