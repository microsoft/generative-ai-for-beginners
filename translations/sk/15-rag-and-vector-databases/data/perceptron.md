# Úvod do neurónových sietí: perceptrón

Jeden z prvých pokusov o implementáciu niečoho podobného modernej neurónovej sieti uskutočnil Frank Rosenblatt z Cornell Aeronautical Laboratory v roku 1957. Išlo o hardvérovú implementáciu s názvom „Mark-1“, navrhnutú na rozpoznávanie jednoduchých geometrických útvarov, ako sú trojuholníky, štvorce a kruhy.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/sk/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/sk/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Obrázky z Wikipédie

Jednoduchá sieť obsahovala jeden neurón, nazývaný aj **prahová logická jednotka**. Váhy neurónovej siete fungovali ako potenciometre, ktoré bolo potrebné počas fázy trénovania nastavovať manuálne.

> ✅ Potenciometer je zariadenie, ktoré používateľovi umožňuje nastavovať odpor obvodu.

> Denník The New York Times v tom čase napísal o perceptróne: *zárodok elektronického počítača, ktorý [the Navy] podľa očakávaní bude schopný chodiť, hovoriť, vidieť, písať, rozmnožovať sa a uvedomovať si svoju existenciu.*

## Model perceptrónu

Predpokladajme, že náš model má N príznakov; vstupný vektor bude mať teda veľkosť N. Perceptrón je **binárny klasifikačný** model, t. j. dokáže rozlišovať medzi dvoma triedami vstupných údajov. Predpokladajme, že výstup perceptrónu bude pre každý vstupný vektor x buď +1, alebo -1, podľa príslušnej triedy. Výstup vypočítame pomocou vzorca:

y(x) = f(w<sup>T</sup>x)

kde f je stupňová aktivačná funkcia

## Trénovanie perceptrónu

Na natrénovanie perceptrónu musíme nájsť vektor váh w, ktorý správne klasifikuje čo najviac hodnôt, t. j. vedie k najmenšej **chybe**. Táto chyba je definovaná **kritériom perceptrónu** takto:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kde:

* súčet sa počíta za tie tréningové dátové body i, pri ktorých dôjde k nesprávnej klasifikácii
* x<sub>i</sub> sú vstupné údaje a t<sub>i</sub> je -1 alebo +1 pre záporné, respektíve kladné príklady.

Toto kritérium považujeme za funkciu váh w a musíme ho minimalizovať. Často sa používa metóda nazývaná **gradientný zostup** sa používa, pričom začíname s počiatočnými váhami w<sup>(0)</sup>, a potom v každom kroku aktualizujeme váhy podľa vzorca:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tu &eta; je takzvaná **rýchlosť učenia**, a &nabla;E(w) označuje **gradient** funkcie E. Po vypočítaní gradientu dostaneme

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmus v jazyku Python vyzerá takto:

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

## Záver

V tejto lekcii ste sa oboznámili s perceptrónom, modelom binárnej klasifikácie, a s tým, ako ho trénovať pomocou vektora váh.

## 🚀 Výzva

Ak si chcete skúsiť vytvoriť vlastný perceptrón, vyskúšajte toto laboratórne cvičenie v Microsoft Learn, ktoré využíva návrhára Azure ML.


## Opakovanie a samostatné štúdium

Ak sa chcete pozrieť, ako môžeme perceptrón použiť na riešenie jednoduchých aj skutočných problémov a pokračovať v štúdiu, prejdite do poznámkového bloku Perceptron.

Tu je aj zaujímavý článok o perceptrónoch.

## Zadanie

V tejto lekcii sme implementovali perceptrón na úlohu binárnej klasifikácie a použili sme ho na klasifikáciu dvoch ručne písaných číslic. V tomto laboratórnom cvičení máte za úlohu vyriešiť problém klasifikácie číslic ako celok, t. j. určiť, ktorá číslica s najväčšou pravdepodobnosťou zodpovedá danému obrázku.

* Pokyny
* Poznámkový blok

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->