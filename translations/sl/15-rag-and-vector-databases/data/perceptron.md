# Uvod v nevronske mreže: perceptron

Eden prvih poskusov implementacije nečesa, kar je podobno sodobni nevronski mreži, je leta 1957 izvedel Frank Rosenblatt iz Cornellovega letalskega laboratorija. Šlo je za strojno izvedbo z imenom »Mark-1«, zasnovano za prepoznavanje preprostih geometrijskih likov, kot so trikotniki, kvadrati in krogi.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/sl/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/sl/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Slike z Wikipedije

Vhodno sliko je predstavljala mreža 20 × 20 fotocelic, zato je imela nevronska mreža 400 vhodov in en binarni izhod. Preprosto omrežje je vsebovalo en nevron, imenovan tudi **pragovna logična enota**. Uteži nevronske mreže so delovale kot potenciometri, ki jih je bilo treba med fazo učenja nastavljati ročno.

> ✅ Potenciometer je naprava, ki uporabniku omogoča prilagajanje upornosti vezja.

> The New York Times je takrat pisal o perceptronu: *zarodek elektronskega računalnika, ki [the Navy] naj bi se lahko premikal, govoril, videl, pisal, se razmnoževal in se zavedal svojega obstoja.*

## Model perceptrona

Predpostavimo, da imamo v modelu N značilk. V tem primeru je vhodni vektor vektor velikosti N. Perceptron je **binarni klasifikacijski** model, tj. lahko razlikuje med dvema razredoma vhodnih podatkov. Predpostavili bomo, da je izhod perceptrona za vsak vhodni vektor x bodisi +1 bodisi -1, odvisno od razreda. Izhod izračunamo po formuli:

y(x) = f(w<sup>T</sup>x)

kjer je f stopničasta aktivacijska funkcija

## Učenje perceptrona

Za učenje perceptrona moramo poiskati vektor uteži w, ki pravilno razvrsti čim več vrednosti, tj. da je rezultat najmanjše **napake**. Ta napaka je določena s **perceptronskim kriterijem** na naslednji način:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kjer:

* vsoto izračunamo za tiste učne podatkovne točke i, pri katerih je razvrstitev napačna
* x<sub>i</sub> je vhodni podatek, t<sub>i</sub> pa je za negativne oziroma pozitivne primere enak -1 oziroma +1.

Ta kriterij obravnavamo kot funkcijo uteži w, zato ga moramo minimizirati. Pogosto se uporablja metoda, imenovana **gradientni spust** pri kateri začnemo z začetnimi utežmi w<sup>(0)</sup>, nato pa pri vsakem koraku uteži posodobimo po formuli:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tukaj &eta; je tako imenovana **učna stopnja**, in &nabla;E(w) označuje **gradient** funkcije E. Ko izračunamo gradient, dobimo

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritem v Pythonu je videti takole:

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

## Sklep

V tej lekciji ste spoznali perceptron, model binarne klasifikacije, in kako ga učiti z uporabo vektorja uteži.

## 🚀 Izziv

Če želite poskusiti izdelati lasten perceptron, preizkusite to vajo v Microsoft Learn, ki uporablja Azure ML designer


## Pregled in samostojni študij

Če želite izvedeti, kako lahko s perceptronom rešujemo preprost in tudi resnične probleme ter nadaljevati učenje, obiščite zvezek Perceptron.

Tukaj je tudi zanimiv članek o perceptronih.

## Naloga

V tej lekciji smo implementirali perceptron za nalogo binarne klasifikacije in ga uporabili za razvrščanje dveh ročno napisanih števk. V tej vaji morate v celoti rešiti problem razvrščanja števk, tj. določiti, katera števka najverjetneje ustreza dani sliki.

* Navodila
* Zvezek

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->