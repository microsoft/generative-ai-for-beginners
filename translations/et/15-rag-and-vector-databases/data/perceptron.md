# Sissejuhatus närvivõrkudesse: perceptron

Ühe esimese katsena rakendada midagi tänapäevase närvivõrgu sarnast lõi Frank Rosenblatt Cornelli lennunduslaborist 1957. aastal. See oli riistvaraline teostus nimega „Mark-1“, mis oli mõeldud lihtsate geomeetriliste kujundite, näiteks kolmnurkade, ruutude ja ringide äratundmiseks.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/et/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/et/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Pildid pärinevad Vikipeediast

Sisendpilti esitati 20 × 20 fotoelemendist koosneva massiivina, seega oli närvivõrgul 400 sisendit ja üks binaarne väljund. Lihtne võrk koosnes ühest neuronist, mida nimetatakse ka **läviväärtusloogikaelemendiks**. Närvivõrgu kaalud toimisid potentsiomeetritena, mida tuli treeningufaasis käsitsi reguleerida.

> ✅ Potentsiomeeter on seade, mis võimaldab kasutajal vooluahela takistust reguleerida.

> The New York Times kirjutas tol ajal perceptroni kohta: *elektroonilise arvuti embrüo, mis [the Navy] eeldatavasti suudab kõndida, rääkida, näha, kirjutada, end paljundada ja olla teadlik oma olemasolust.*

## Perceptroni mudel

Oletame, et meie mudelis on N tunnust, mille korral sisendvektori suurus on N. Perceptron on **binaarse klassifitseerimise** mudel, st see suudab eristada kahte sisendandmete klassi. Eeldame, et iga sisendvektori x korral on perceptroni väljund kas +1 või -1, olenevalt klassist. Väljund arvutatakse valemiga:

y(x) = f(w<sup>T</sup>x)

kus f on astmeline aktiveerimisfunktsioon

## Perceptroni treenimine

Perceptroni treenimiseks peame leidma kaalude vektori w, mis klassifitseerib enamiku väärtusi õigesti, st annab väikseima **vea**. See viga määratletakse **perceptroni kriteeriumi** järgmiselt:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kus:

* summa arvutamisel võetakse arvesse need treeningandmete punktid i, mille klassifikatsioon on vale
* x<sub>i</sub> on sisendandmed ja t<sub>i</sub> on negatiivsete ja positiivsete näidete korral vastavalt kas -1 või +1.

Seda kriteeriumi käsitletakse kaalude w funktsioonina ja me peame selle minimeerima. Sageli kasutatakse meetodit nimega **gradiendilangus** kus alustame esialgsete kaaludega w<sup>(0)</sup>, ning seejärel uuendame igal sammul kaale valemi järgi:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Siin &eta; on niinimetatud **õppimiskiirus**, ning &nabla;E(w) tähistab **gradienti** , mis kuulub funktsioonile E. Pärast gradiendi arvutamist saame tulemuseks

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritm Pythonis näeb välja selline:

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

## Kokkuvõte

Selles õppetükis tutvusid perceptroniga, mis on binaarse klassifitseerimise mudel, ning õppisid seda kaalude vektori abil treenima.

## 🚀 Väljakutse

Kui soovid proovida oma perceptroni loomist, tee Microsoft Learni see labor, kus kasutatakse Azure ML-i disainerit


## Ülevaade ja iseseisev õpe

Et näha, kuidas saame perceptroni abil lahendada nii lihtsustatud kui ka päriselu probleeme, ja õpinguid jätkata, ava Perceptroni märkmik.

Siin on ka üks huvitav artikkel perceptronide kohta.

## Ülesanne

Selles õppetükis rakendasime binaarse klassifitseerimise ülesande jaoks perceptroni ja kasutasime seda kahe käsitsi kirjutatud numbri eristamiseks. Selles laboris tuleb lahendada numbrite klassifitseerimise ülesanne tervikuna, st teha kindlaks, milline number vastab kõige tõenäolisemalt antud pildile.

* Juhised
* Märkmik

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->