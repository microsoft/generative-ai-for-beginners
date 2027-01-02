# Johdanto neuroverkkoihin: perceptroni

Yksi ensimmäisistä yrityksistä toteuttaa jotain nykyisen neuroverkon kaltaista tehtiin Cornell Aeronautical Laboratoryssa vuonna 1957. Frank Rosenblatt kehitti laitteistototeutuksen, jota kutsuttiin nimellä ”Mark-1”. Se suunniteltiin tunnistamaan yksinkertaisia geometrisia kuvioita, kuten kolmioita, neliöitä ja ympyröitä.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/fi/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/fi/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Kuvat Wikipediasta

Syötekuva esitettiin 20 × 20 valokennon matriisina, joten neuroverkossa oli 400 syötettä ja yksi binäärinen tuloste. Yksinkertainen verkko sisälsi yhden neuronin, jota kutsutaan myös **kynnyslogiikkayksiköksi**. Neuroverkon painot toimivat potentiometrien tavoin, ja niitä piti säätää manuaalisesti koulutusvaiheen aikana.

> ✅ Potentiometri on laite, jonka avulla käyttäjä voi säätää piirin resistanssia.

> The New York Times kirjoitti tuolloin perceptronista: *elektronisen tietokoneen alkio, jonka [the Navy] odottaa pystyvän kävelemään, puhumaan, näkemään, kirjoittamaan, lisääntymään ja tiedostamaan olemassaolonsa.*

## Perceptron-malli

Oletetaan, että mallissamme on N piirrettä, jolloin syötevektori on kooltaan N:n suuruinen vektori. Perceptroni on **binääriluokittelu** malli, eli se pystyy erottamaan kaksi syötedataluokkaa toisistaan. Oletamme, että perceptronin tuloste on kullekin syötevektorille x joko +1 tai -1 luokasta riippuen. Tuloste lasketaan kaavalla:

y(x) = f(w<sup>T</sup>x)

missä f on askelmainen aktivointifunktio

## Perceptronin kouluttaminen

Perceptronin kouluttamiseksi meidän on löydettävä painovektori w, joka luokittelee useimmat arvot oikein eli tuottaa pienimmän **virheen**. Tämä virhe määritellään **perceptronikriteerin** seuraavasti:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

missä:

* summa lasketaan niiden koulutusdatan pisteiden i yli, jotka luokitellaan väärin
* x<sub>i</sub> on syötedata, ja t<sub>i</sub> on negatiivisille esimerkeille joko -1 ja positiivisille esimerkeille +1.

Tätä kriteeriä tarkastellaan painojen w funktiona, ja se on minimoitava. Usein käytetään menetelmää nimeltä **gradienttilasku** jossa aloitetaan joillakin alkuperäisillä painoilla w<sup>(0)</sup>, minkä jälkeen painoja päivitetään jokaisessa vaiheessa seuraavan kaavan mukaisesti:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tässä &eta; on niin sanottu **oppimisnopeus**, ja &nabla;E(w) tarkoittaa **gradienttia** E:stä. Kun gradientti on laskettu, saadaan

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmi näyttää Pythonissa tältä:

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

## Yhteenveto

Tässä oppitunnissa opit perceptronista, joka on binääriluokittelumalli, ja siitä, miten se koulutetaan painovektorin avulla.

## 🚀 Haaste

Jos haluat kokeilla oman perceptronin rakentamista, kokeile tätä laboratoriota Microsoft Learnissa. Siinä käytetään Azure ML designeria.


## Kertaus ja itseopiskelu

Jos haluat nähdä, miten perceptronia voidaan käyttää yksinkertaisen ja tosielämän ongelmien ratkaisemiseen, sekä jatkaa oppimista, siirry Perceptron-notebookiin.

Tässä on myös kiinnostava perceptroneja käsittelevä artikkeli.

## Tehtävä

Tässä oppitunnissa toteutimme perceptronin binääriluokittelutehtävää varten ja käytimme sitä kahden käsinkirjoitetun numeron luokitteluun. Tässä laboratoriossa sinun tulee ratkaista numeroluokittelutehtävä kokonaan eli määrittää, mikä numero vastaa todennäköisimmin annettua kuvaa.

* Ohjeet
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->