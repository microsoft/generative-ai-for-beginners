# Bevezetés a neurális hálózatokba: perceptron

A modern neurális hálózathoz hasonló megoldás megvalósítására tett első kísérletek egyikét Frank Rosenblatt végezte a Cornell Repüléstechnikai Laboratóriumban 1957-ben. Ez egy „Mark-1” nevű hardveres megvalósítás volt, amelyet egyszerű geometriai alakzatok, például háromszögek, négyzetek és körök felismerésére terveztek.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/hu/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/hu/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Képek a Wikipédiáról

A bemeneti képet egy 20×20-as fotocella-tömb reprezentálta, így a neurális hálózatnak 400 bemenete és egy bináris kimenete volt. Az egyszerű hálózat egyetlen neuront tartalmazott, amelyet más néven **küszöblogikai egységnek**. is neveznek. A neurális hálózat súlyai potenciométerekként működtek, amelyeket a tanítási szakaszban kézzel kellett beállítani.

> ✅ A potenciométer olyan eszköz, amely lehetővé teszi a felhasználó számára egy áramkör ellenállásának beállítását.

> A New York Times akkoriban így írt a perceptronról: *egy elektronikus számítógép embriója, amelyről [the Navy] a haditengerészet azt reméli, hogy képes lesz járni, beszélni, látni, írni, szaporodni, és tudatában lesz saját létezésének.*

## A perceptron modellje

Tegyük fel, hogy a modellünkben N jellemző van, ebben az esetben a bemeneti vektor N méretű vektor lesz. A perceptron egy **bináris osztályozási** modell, azaz két bemeneti adatosztályt tud megkülönböztetni. Feltételezzük, hogy a perceptron kimenete minden x bemeneti vektor esetén vagy +1, vagy -1 lesz, az osztálytól függően. A kimenetet a következő képlettel számítjuk ki:

y(x) = f(w<sup>T</sup>x)

ahol f egy lépcsős aktivációs függvény

## A perceptron tanítása

A perceptron tanításához olyan w súlyvektort kell találnunk, amely az értékek többségét helyesen osztályozza, azaz a lehető legkisebb **hibát**. Ez a hiba a **perceptron-kritérium** szerint a következőképpen van meghatározva:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

ahol:

* az összegzés azokra az i tanítópontokra vonatkozik, amelyek helytelen osztályozást eredményeznek
* x<sub>i</sub> a bemeneti adat, t<sub>i</sub> pedig -1 vagy +1, a negatív, illetve pozitív példáknak megfelelően.

Ezt a kritériumot a w súlyok függvényének tekintjük, és minimalizálnunk kell. Ehhez gyakran a **gradienscsökkentés** nevű módszert használjuk: ilyenkor kezdeti w súlyokat választunk<sup>(0)</sup>, majd minden lépésben a következő képlet szerint frissítjük a súlyokat:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Itt &eta; az úgynevezett **tanulási ráta**, és &nabla;E(w) az E **gradiensét** jelöli. A gradiens kiszámítása után a következő eredményt kapjuk:

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Az algoritmus Pythonban így néz ki:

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

## Összefoglalás

Ebben a leckében megismerkedtél a perceptronnal, amely egy bináris osztályozási modell, és azzal, hogyan taníthatod be egy súlyvektor használatával.

## 🚀 Kihívás

Ha szeretnéd kipróbálni egy saját perceptron megépítését, végezd el ezt a Microsoft Learn-labort, amely az Azure ML designert használja


## Áttekintés és önálló tanulás

Ha látni szeretnéd, hogyan használhatjuk a perceptront egy egyszerű, illetve valós problémák megoldására, és folytatnád a tanulást, nyisd meg a Perceptron-jegyzetfüzetet.

Íme egy érdekes cikk a perceptronokról is.

## Feladat

Ebben a leckében megvalósítottunk egy perceptront bináris osztályozási feladathoz, és két kézzel írt számjegy megkülönböztetésére használtuk. Ebben a laborban a teljes számjegyosztályozási problémát kell megoldanod, vagyis meg kell határoznod, hogy egy adott kép nagy valószínűséggel melyik számjegyet ábrázolja.

* Útmutató
* Jegyzetfüzet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->