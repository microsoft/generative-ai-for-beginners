# Įvadas į neuroninius tinklus: perceptronas

Vieną pirmųjų bandymų įgyvendinti kažką panašaus į šiuolaikinį neuroninį tinklą 1957 m. atliko Frankas Rosenblattas iš Kornelio aeronautikos laboratorijos. Tai buvo aparatinė realizacija, pavadinta „Mark-1“, skirta atpažinti paprastas geometrines figūras, pavyzdžiui, trikampius, kvadratus ir apskritimus.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/lt/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/lt/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Vaizdai iš Vikipedijos

Įvesties vaizdas buvo atvaizduojamas 20x20 fotoelementų matrica, todėl neuroninis tinklas turėjo 400 įvesčių ir vieną dvejetainę išvestį. Paprastą tinklą sudarė vienas neuronas, dar vadinamas **slenkstiniu loginiu bloku**. Neuroninio tinklo svoriai veikė kaip potenciometrai, kuriuos mokymo etape reikėjo reguliuoti rankiniu būdu.

> ✅ Potenciometras yra įtaisas, leidžiantis naudotojui reguliuoti grandinės varžą.

> Tuo metu „The New York Times“ rašė apie perceptroną: *elektroninio kompiuterio užuomazga, kuri, [the Navy] tikimasi, galės vaikščioti, kalbėti, matyti, rašyti, daugintis ir suvokti savo egzistavimą.*

## Perceptrono modelis

Tarkime, kad mūsų modelyje yra N požymių; tokiu atveju įvesties vektorius būtų N dydžio vektorius. Perceptronas yra **dvejetainės klasifikacijos** modelis, t. y. jis gali atskirti dvi įvesties duomenų klases. Tarkime, kad kiekvieno įvesties vektoriaus x atveju perceptrono išvestis bus arba +1, arba -1, priklausomai nuo klasės. Išvestis apskaičiuojama pagal formulę:

y(x) = f(w<sup>T</sup>x)

kur f yra laiptuotoji aktyvacijos funkcija

## Perceptrono mokymas

Norint išmokyti perceptroną, reikia rasti svorių vektorių w, kuris teisingai klasifikuotų daugumą reikšmių, t. y. duotų mažiausią **klaidą**. Ši klaida apibrėžiama pagal **perceptrono kriterijų** taip:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kur:

* suma skaičiuojama tiems mokymo duomenų taškams i, kurie klasifikuojami neteisingai
* x<sub>i</sub> yra įvesties duomenys, o t<sub>i</sub> neigiamiems ir teigiamiems pavyzdžiams atitinkamai yra -1 arba +1.

Šis kriterijus laikomas svorių w funkcija, kurią reikia minimizuoti. Dažnai naudojamas metodas, vadinamas **gradiento nusileidimu** ; pradedame nuo pradinių svorių w<sup>(0)</sup>, o tada kiekviename žingsnyje atnaujiname svorius pagal formulę:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Čia &eta; yra vadinamasis **mokymosi greitis**, o &nabla;E(w) žymi **gradientą** E. Apskaičiavę gradientą, gauname

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmas Python kalba atrodo taip:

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

## Išvada

Šioje pamokoje sužinojote apie perceptroną – dvejetainės klasifikacijos modelį – ir kaip jį išmokyti naudojant svorių vektorių.

## 🚀 Iššūkis

Jei norite pabandyti sukurti savo perceptroną, išbandykite šią „Microsoft Learn“ laboratoriją, kurioje naudojamas „Azure ML“ dizaineris


## Apžvalga ir savarankiškas mokymasis

Norėdami pamatyti, kaip perceptronu galima išspręsti tiek paprastą, tiek realaus pasaulio uždavinį, ir tęsti mokymąsi, pereikite prie perceptrono užrašinės.

Štai dar vienas įdomus straipsnis apie perceptronus.

## Užduotis

Šioje pamokoje įgyvendinome perceptroną dvejetainei klasifikacijai ir panaudojome jį dviem ranka užrašytiems skaitmenims atskirti. Šioje laboratorijoje jūsų prašoma išspręsti visą skaitmenų klasifikavimo uždavinį, t. y. nustatyti, kuris skaitmuo greičiausiai pavaizduotas pateiktame vaizde.

* Instrukcijos
* Užrašinė

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->