# Úvod do neuronových sítí: perceptron

Jeden z prvních pokusů o implementaci něčeho podobného moderní neuronové síti provedl v roce 1957 Frank Rosenblatt z Cornell Aeronautical Laboratory. Šlo o hardwarovou implementaci nazvanou „Mark-1“, navrženou k rozpoznávání jednoduchých geometrických útvarů, jako jsou trojúhelníky, čtverce a kruhy.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/cs/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/cs/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Obrázky z Wikipedie

Vstupní obraz byl reprezentován polem fotobuněk o rozměrech 20 × 20, takže neuronová síť měla 400 vstupů a jeden binární výstup. Jednoduchá síť obsahovala jeden neuron, nazývaný také **prahová logická jednotka**. Váhy neuronové sítě fungovaly jako potenciometry, které bylo třeba během fáze trénování nastavovat ručně.

> ✅ Potenciometr je zařízení, které uživateli umožňuje nastavit odpor obvodu.

> The New York Times tehdy psal o perceptronu: *zárodek elektronického počítače, který [the Navy] má být schopen chodit, mluvit, vidět, psát, rozmnožovat se a uvědomovat si svou existenci.*

## Model perceptronu

Předpokládejme, že náš model má N příznaků; v takovém případě bude vstupní vektor vektorem velikosti N. Perceptron je **model binární klasifikace** , tj. dokáže rozlišit mezi dvěma třídami vstupních dat. Budeme předpokládat, že pro každý vstupní vektor x bude výstup našeho perceptronu buď +1, nebo -1, v závislosti na třídě. Výstup se vypočítá podle vzorce:

y(x) = f(w<sup>T</sup>x)

kde f je skoková aktivační funkce

## Trénování perceptronu

Abychom perceptron natrénovali, musíme najít vektor vah w, který správně klasifikuje co nejvíce hodnot, tj. vede k nejmenší **chybě**. Tato chyba je definována **perceptronovým kritériem** následujícím způsobem:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kde:

* součet se počítá přes ty trénovací datové body i, které vedou k nesprávné klasifikaci
* x<sub>i</sub> je vstupní údaj a t<sub>i</sub> je buď -1, nebo +1 pro záporné, respektive kladné příklady.

Toto kritérium považujeme za funkci vah w a musíme ho minimalizovat. Často se používá metoda nazývaná **gradientní sestup** ; začneme s nějakými počátečními vahami w<sup>(0)</sup>, a poté v každém kroku aktualizujeme váhy podle vzorce:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Zde &eta; je takzvaná **rychlost učení**, a &nabla;E(w) označuje **gradient** funkce E. Po vypočítání gradientu dostaneme

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmus v Pythonu vypadá takto:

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

## Závěr

V této lekci jste se dozvěděli o perceptronu, což je model binární klasifikace, a o tom, jak ho trénovat pomocí vektoru vah.

## 🚀 Výzva

Chcete-li si zkusit vytvořit vlastní perceptron, vyzkoušejte tuto laboratorní úlohu v Microsoft Learn, která používá návrhář Azure ML


## Opakování a samostudium

Chcete-li zjistit, jak můžeme perceptron použít k řešení jednoduchého problému i problémů z reálného života a pokračovat v učení, přejděte do poznámkového bloku Perceptron.

Tady je také zajímavý článek o perceptronech.

## Zadání

V této lekci jsme implementovali perceptron pro úlohu binární klasifikace a použili jsme ho ke klasifikaci dvou ručně psaných číslic. V této laboratorní úloze máte za úkol vyřešit celý problém klasifikace číslic, tj. určit, která číslice nejspíše odpovídá danému obrázku.

* Pokyny
* Poznámkový blok

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->