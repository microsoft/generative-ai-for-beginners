# Panimula sa mga Neural Network: Perceptron

Isa sa mga unang pagtatangkang magpatupad ng isang bagay na kahawig ng makabagong neural network ay ginawa ni Frank Rosenblatt mula sa Cornell Aeronautical Laboratory noong 1957. Isa itong implementasyong hardware na tinawag na "Mark-1", na idinisenyo upang kumilala ng mga payak na hugis-heometriko, gaya ng mga tatsulok, parisukat at bilog.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/tl/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/tl/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Mga larawan mula sa Wikipedia

Kinakatawan ang isang input image gamit ang hanay ng mga photocell na may sukat na 20x20, kaya 400 ang input ng neural network at mayroon itong isang binary output. Binubuo ang isang payak na network ng isang neuron, na tinatawag ding **threshold logic unit**. Kumikilos ang mga weight ng neural network na parang mga potentiometer na nangangailangan ng manu-manong pagsasaayos habang nagsasanay.

> ✅ Ang potentiometer ay isang aparatong nagbibigay-daan sa gumagamit na ayusin ang resistansiya ng isang circuit.

> Ganito ang isinulat ng The New York Times tungkol sa perceptron noon: *ang embryo ng isang elektronikong computer na [the Navy] inaasahan ng Hukbong-Dagat na makakalakad, makapagsasalita, makakakita, makasusulat, makapagpaparami ng sarili at magkakaroon ng kamalayan sa pag-iral nito.*

## Modelo ng Perceptron

Ipagpalagay na mayroon tayong N feature sa ating modelo; sa gayong kaso, magiging vector na may sukat na N ang input vector. Ang perceptron ay isang **binary classification** modelo, ibig sabihin, kaya nitong pag-ibahin ang dalawang klase ng input data. Ipagpapalagay natin na para sa bawat input vector x, ang output ng ating perceptron ay maaaring +1 o -1, depende sa klase. Kakalkulahin ang output gamit ang pormula:

y(x) = f(w<sup>T</sup>x)

kung saan ang f ay isang step activation function

## Pagsasanay sa Perceptron

Upang sanayin ang isang perceptron, kailangan nating maghanap ng weight vector w na wastong nag-uuri sa karamihan ng mga value, ibig sabihin, nagbubunga ng pinakamaliit na **error**. Itinatakda ang error na ito ng **pamantayan ng perceptron** sa sumusunod na paraan:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kung saan:

* kinukuha ang kabuuan para sa mga punto ng training data na i na nagresulta sa maling pag-uuri
* x<sub>i</sub> ay ang input data, at ang t<sub>i</sub> ay alinman sa -1 o +1 para sa mga negatibo at positibong halimbawa, ayon sa pagkakasunod.

Itinuturing na function ng mga weight w ang pamantayang ito, at kailangan natin itong bawasan. Kadalasang ginagamit ang paraang tinatawag na **gradient descent** kung saan nagsisimula tayo sa ilang paunang weight na w<sup>(0)</sup>, at pagkatapos ay ina-update ang mga weight sa bawat hakbang ayon sa pormula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Dito &eta; ay ang tinatawag na **bilis ng pagkatuto**, at &nabla;E(w) ay tumutukoy sa **gradient** ng E. Pagkatapos kalkulahin ang gradient, makukuha natin ang

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Ganito ang hitsura ng algorithm sa Python:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Konklusyon

Sa araling ito, natutuhan mo ang tungkol sa perceptron, na isang modelong binary classification, at kung paano ito sanayin gamit ang weight vector.

## 🚀 Hamon

Kung gusto mong subukang gumawa ng sarili mong perceptron, subukan ang lab na ito sa Microsoft Learn na gumagamit ng Azure ML designer


## Pagrepaso at Pag-aaral sa Sarili

Para makita kung paano natin magagamit ang perceptron sa paglutas ng isang payak na problema gayundin ng mga problemang mula sa totoong buhay, at upang magpatuloy sa pag-aaral, pumunta sa Perceptron notebook.

Narito rin ang isang kawili-wiling artikulo tungkol sa mga perceptron.

## Takdang-aralin

Sa araling ito, nagpatupad tayo ng perceptron para sa gawaing binary classification, at ginamit natin ito upang pag-ibahin ang dalawang sulat-kamay na digit. Sa lab na ito, hinihiling sa iyong lutasin ang buong problema ng pag-uuri ng digit, ibig sabihin, tukuyin kung aling digit ang pinakamalamang na tumutugma sa ibinigay na image.

* Mga tagubilin
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->