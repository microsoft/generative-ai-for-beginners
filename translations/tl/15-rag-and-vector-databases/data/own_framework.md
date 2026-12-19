# Panimula sa mga Neural Network: Multi-Layer Perceptron

Sa nakaraang seksyon, natutuhan mo ang tungkol sa pinakasimpleng modelo ng neural network — ang one-layer perceptron, isang linear na modelo ng klasipikasyon para sa dalawang klase.

Sa seksyong ito, palalawakin natin ang modelong ito tungo sa isang mas nababagong balangkas, na magbibigay-daan sa atin na:

* magsagawa ng **klasipikasyong maraming klase** bukod pa sa klasipikasyong dalawang klase
* lutasin ang **mga problema sa regression** bukod pa sa klasipikasyon
* paghiwa-hiwalayin ang mga klaseng hindi maihihiwalay nang linear

Bubuo rin tayo ng sarili nating modular na balangkas sa Python na magbibigay-daan sa atin na gumawa ng iba't ibang arkitektura ng neural network.

## Pormalisasyon ng Machine Learning

Magsimula tayo sa pormalisasyon ng problema sa Machine Learning. Ipagpalagay na mayroon tayong training dataset na **X** na may mga label na **Y**, at kailangan nating bumuo ng modelong *f* na gagawa ng mga pinakatumpak na prediksyon. Sinusukat ang kalidad ng mga prediksyon sa pamamagitan ng **function ng loss** &lagran;. Madalas gamitin ang mga sumusunod na function ng loss:

* Para sa problema sa regression, kung saan kailangan nating maghula ng numero, maaari nating gamitin ang **absolute error** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, o ang **squared error** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para sa klasipikasyon, ginagamit natin ang **0-1 loss** (na halos kapareho ng **accuracy** ng modelo), o ang **logistic loss**.

Para sa one-layer perceptron, tinukoy ang function na *f* bilang isang linear na function *f(x)=wx+b* (kung saan ang *w* ay ang weight matrix, *x* ang vector ng mga input feature, at ang *b* ay ang bias vector). Para sa iba't ibang arkitektura ng neural network, maaaring maging mas komplikado ang anyo ng function na ito.

> Sa klasipikasyon, kadalasang kanais-nais na makuha bilang output ng network ang mga probabilidad ng mga kaukulang klase. Upang gawing mga probabilidad ang mga arbitraryong numero (halimbawa, upang i-normalize ang output), madalas nating ginagamit ang **softmax** function &sigma;, at nagiging ganito ang function *f* na *f(x)=&sigma;(wx+b)*

Sa depinisyon ng *f* sa itaas, *w* at *b* ay tinatawag na mga **parameter** &theta;=⟨*w,b*⟩. Kung mayroon tayong dataset na ⟨**X**,**Y**⟩, maaari nating kalkulahin ang kabuuang error sa buong dataset bilang function ng mga parameter &theta;.

> ✅ **Layunin ng pagsasanay sa neural network na bawasan ang error sa pamamagitan ng pagbabago sa mga parameter &theta;**

## Pag-optimize gamit ang Gradient Descent

May kilalang paraan ng pag-optimize ng function na tinatawag na **gradient descent**. Ang ideya ay maaari nating kalkulahin ang derivative (na tinatawag na **gradient**) sa mga kasong maraming dimensyon, ng function ng loss kaugnay ng mga parameter, at baguhin ang mga parameter sa paraang magpapababa sa error. Maaari itong ipormalisa gaya ng sumusunod:

* I-initialize ang mga parameter gamit ang ilang random na value na w<sup>(0)</sup>, b<sup>(0)</sup>
* Ulitin nang maraming beses ang sumusunod na hakbang:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Sa panahon ng pagsasanay, dapat kalkulahin ang mga hakbang sa pag-optimize batay sa buong dataset (tandaan na kinakalkula ang loss bilang suma ng lahat ng training sample). Gayunman, sa aktuwal na paggamit ay kumukuha tayo ng maliliit na bahagi ng dataset na tinatawag na **mini-batch**, at kinakalkula ang mga gradient batay sa isang subset ng data. Dahil random na kinukuha ang subset sa bawat pagkakataon, tinatawag ang paraang ito na **stochastic gradient descent** (SGD).

## Mga Multi-Layer Perceptron at Backpropagation

Gaya ng nakita natin sa itaas, kayang magklasipika ng mga klase na linearly separable ang isang one-layer network. Upang makabuo ng mas mayamang modelo, maaari nating pagsamahin ang ilang layer ng network. Sa matematikal na pananaw, mangangahulugan ito na ang function na *f* ay magkakaroon ng mas komplikadong anyo at kakalkulahin sa ilang hakbang:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Dito, &alpha; ay isang **nonlinear na activation function**, &sigma; ay isang function na softmax, at ang mga parameter ay &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Mananatiling pareho ang algorithm ng gradient descent, ngunit magiging mas mahirap kalkulahin ang mga gradient. Gamit ang chain rule ng differentiation, maaari nating kalkulahin ang mga derivative gaya ng sumusunod:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Ginagamit ang chain rule ng differentiation upang kalkulahin ang mga derivative ng function ng loss kaugnay ng mga parameter.

Pansinin na pare-pareho ang pinakakaliwang bahagi ng lahat ng ekspresyong ito, kaya mahusay nating makakalkula ang mga derivative simula sa function ng loss at pabalik sa computational graph. Kaya tinatawag na **backpropagation**, o “backprop” ang paraan ng pagsasanay sa multi-layer perceptron.



> TODO: sanggunian ng larawan

> ✅ Tatalakayin natin nang mas detalyado ang backprop sa halimbawa sa ating notebook.  

## Konklusyon

Sa araling ito, gumawa tayo ng sarili nating library para sa mga neural network at ginamit natin ito sa isang payak na gawaing klasipikasyon na may dalawang dimensyon.

## 🚀 Hamon

Sa kalakip na notebook, ipapatupad mo ang sarili mong balangkas para sa pagbuo at pagsasanay ng mga multi-layer perceptron. Makikita mo nang detalyado kung paano gumagana ang mga makabagong neural network.

Pumunta sa notebook na OwnFramework at gawin ang mga nakasaad dito.



## Pagrepaso at Sariling Pag-aaral

Karaniwang algorithm sa AI at ML ang backpropagation, at nararapat itong pag-aralan nang mas detalyado

## Takdang Gawain

Sa lab na ito, gagamitin mo ang balangkas na binuo mo sa araling ito upang lutasin ang klasipikasyon ng mga sulat-kamay na digit sa MNIST.

* Mga Tagubilin
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->