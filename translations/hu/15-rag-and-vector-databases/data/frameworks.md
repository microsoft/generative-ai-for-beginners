# Neurális hálózati keretrendszerek

Amint azt már megtanultuk, a neurális hálózatok hatékony tanításához két dolgot kell tennünk:

* Műveleteket kell végeznünk tenzorokon, például szoroznunk, összeadnunk, és függvényeket, például szigmoidot vagy softmaxot kell kiszámítanunk
* Ki kell számítanunk az összes kifejezés gradiensét a gradienscsökkenéses optimalizálás elvégzéséhez



Míg a `numpy` könyvtár képes elvégezni az első feladatot, a gradiensek kiszámításához szükségünk van valamilyen mechanizmusra. Az előző részben kifejlesztett keretrendszerünkben kézzel kellett megírnunk az összes deriváltfüggvényt a `backward` metódusban, amely elvégzi a hibaterjesztést. Ideális esetben egy keretrendszer lehetővé teszi, hogy kiszámítsuk bármely általunk definiálható *kifejezés* gradiensét.

Egy másik fontos szempont, hogy GPU-n vagy más speciális számítási egységeken, például TPU-n is végre tudjuk hajtani a számításokat. A mély neurális hálózatok tanítása *nagyon sok* számítást igényel, ezért rendkívül fontos, hogy ezeket a számításokat párhuzamosítani tudjuk a GPU-kon.

> ✅ A „párhuzamosítás” azt jelenti, hogy a számításokat több eszköz között osztjuk el.

Jelenleg a két legnépszerűbb neurális hálózati keretrendszer a TensorFlow és a PyTorch. Mindkettő alacsony szintű API-t biztosít a tenzorok CPU-n és GPU-n történő kezeléséhez. Az alacsony szintű API mellett magas szintű API is rendelkezésre áll: ezek rendre a Keras és a PyTorch Lightning.

Alacsony szintű API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Magas szintű API| Keras| Pytorch

**Mindkét keretrendszer alacsony szintű API-ja** lehetővé teszi úgynevezett **számítási gráfok**. A gráf határozza meg, hogyan számítható ki a kimenet (általában a veszteségfüggvény) a megadott bemeneti paraméterekből, és ha rendelkezésre áll, GPU-n történő számításra is átadható. A számítási gráf deriválására és a gradiensek kiszámítására is vannak függvények, amelyek aztán felhasználhatók a modellparaméterek optimalizálására.

**A magas szintű API-k** a neurális hálózatokat lényegében **rétegek sorozatának**, tekintik, így a legtöbb neurális hálózat összeállítása sokkal egyszerűbb. A modell tanításához általában elő kell készíteni az adatokat, majd meg kell hívni egy `fit` függvényt, amely elvégzi a feladatot.

A magas szintű API-val nagyon gyorsan összeállíthatók a szokásos neurális hálózatok, anélkül, hogy sok részlettel kellene foglalkozni. Az alacsony szintű API ugyanakkor jóval nagyobb irányítást biztosít a tanítási folyamat felett, ezért gyakran használják kutatásban, amikor új neurális hálózati architektúrákkal dolgozunk.

Fontos azt is megérteni, hogy a két API együtt is használható. Például alacsony szintű API-val kifejleszthetjük a saját hálózati rétegarchitektúránkat, majd felhasználhatjuk egy magas szintű API-val összeállított és betanított nagyobb hálózatban. Vagy definiálhatunk egy hálózatot magas szintű API-val, rétegek sorozataként, majd saját, alacsony szintű tanítási ciklust használhatunk az optimalizáláshoz. Mindkét API ugyanazokra az alapvető fogalmakra épül, és úgy tervezték őket, hogy jól működjenek együtt.

## Tanulás

Ebben a kurzusban a legtöbb tananyagot PyTorchhoz és TensorFlow-hoz is biztosítjuk. Kiválaszthatod a számodra megfelelő keretrendszert, és csak a hozzá tartozó jegyzetfüzeteket dolgozhatod fel. Ha nem tudod, melyik keretrendszert válaszd, olvass el néhány internetes összehasonlítást a következőkről: **PyTorch vagy TensorFlow**. A jobb megértés érdekében mindkét keretrendszert kipróbálhatod.

Ahol csak lehet, az egyszerűség kedvéért magas szintű API-kat használunk. Ugyanakkor fontosnak tartjuk, hogy megértsük a neurális hálózatok működését az alapoktól, ezért kezdetben alacsony szintű API-val és tenzorokkal dolgozunk. Ha viszont gyorsan szeretnél haladni, és nem akarsz sok időt tölteni ezeknek a részleteknek a tanulásával, kihagyhatod őket, és rögtön a magas szintű API-kat bemutató jegyzetfüzetekkel folytathatod.

## ✍️ Gyakorlatok: keretrendszerek

A tanulást a következő jegyzetfüzetekkel folytasd:

Alacsony szintű API | TensorFlow+Keras jegyzetfüzet | PyTorch
--------------|-------------------------------------|--------------------------------
Magas szintű API| Keras | *PyTorch Lightning*

Miután megismerkedtünk a keretrendszerekkel, tekintsük át újra a túlillesztés fogalmát.

# Túlillesztés

A túlillesztés rendkívül fontos fogalom a gépi tanulásban, és nagyon fontos, hogy helyesen értsük.!

Tekintsük az alábbi feladatot: 5 pont közelítése (amelyeket a grafikonokon `x` jelöl):

!lineáris | túlillesztett
-------------------------|--------------------------
**Lineáris modell, 2 paraméter** | **Nemlineáris modell, 7 paraméter**
Tanítási hiba = 5,3 | Tanítási hiba = 0
Validációs hiba = 5,1 | Validációs hiba = 20

* A bal oldalon egy jó közelítést látunk egy egyenes vonallal. Mivel a paraméterek száma megfelelő, a modell helyesen ragadja meg a pontok eloszlásának lényegét.
* A jobb oldalon a modell túl összetett. Mivel csak 5 pontunk van, a modellnek pedig 7 paramétere, úgy tudja alakítani a paramétereit, hogy minden ponton áthaladjon, így a tanítási hiba 0 lesz. Ez azonban megakadályozza, hogy a modell felismerje az adatok mögötti helyes mintázatot, ezért a validációs hiba nagyon magas.

Nagyon fontos megtalálni a megfelelő egyensúlyt a modell összetettsége ((a paraméterek száma)) és a tanítóminták száma között.

## Miért fordul elő túlillesztés?

  * Nincs elegendő tanítóadat
  * Túl összetett modell
  * Túl sok zaj a bemeneti adatokban

## Hogyan ismerhető fel a túlillesztés?

Ahogy a fenti grafikonon látható, a túlillesztést az alacsony tanítási hiba és a magas validációs hiba jelezheti. A tanítás során általában azt látjuk, hogy a tanítási és a validációs hiba is csökkenni kezd, majd egy bizonyos ponton a validációs hiba csökkenése megállhat, és emelkedni kezdhet. Ez a túlillesztés jele, és azt mutatja, hogy valószínűleg itt kell abbahagynunk a tanítást (vagy legalább pillanatfelvételt kell készítenünk a modellről).

a túlillesztés

## Hogyan előzhető meg a túlillesztés?

Ha azt látod, hogy túlillesztés történik, a következők egyikét teheted:

 * Növeld a tanítóadatok mennyiségét
 * Csökkentsd a modell összetettségét
 * Használj valamilyen regularizációs technikát, például a Dropoutot, amelyet később tárgyalunk.

## Túlillesztés és a torzítás-variancia kompromisszum

A túlillesztés valójában egy általánosabb statisztikai probléma, a torzítás-variancia kompromisszum egyik esete. Ha megvizsgáljuk a modellünk hibáinak lehetséges forrásait, kétféle hibát különböztethetünk meg:

* **Torzítási hibák** akkor keletkeznek, ha az algoritmusunk nem képes helyesen megragadni a tanítóadatok közötti összefüggéseket. Ennek oka lehet, hogy a modellünk nem elég összetett (**alultanulás**).
* **Varianciahibák**, akkor keletkeznek, ha a modell a bemeneti adatokban lévő zajt közelíti ahelyett, hogy az érdemi összefüggést ragadná meg (**túlillesztés**).

A tanítás során a torzítási hiba csökken (ahogy a modellünk megtanulja közelíteni az adatokat), a varianciahiba pedig növekszik. Fontos abbahagyni a tanítást – akár manuálisan (amikor észleljük a túlillesztést) akár automatikusan (regularizáció bevezetésével) – a túlillesztés megelőzése érdekében.

## Összefoglalás

Ebben a leckében megismerted a két legnépszerűbb MI-keretrendszer, a TensorFlow és a PyTorch különböző API-jai közötti eltéréseket. Emellett egy rendkívül fontos témáról, a túlillesztésről is tanultál.

## 🚀 Kihívás

A mellékelt jegyzetfüzetek alján „feladatokat” találsz; dolgozd végig a jegyzetfüzeteket, és oldd meg a feladatokat.

## Ismétlés és önálló tanulás

Nézz utána a következő témáknak:

- TensorFlow
- PyTorch
- Túlillesztés

Tedd fel magadnak a következő kérdéseket:

- Mi a különbség a TensorFlow és a PyTorch között?
- Mi a különbség a túlillesztés és az alultanulás között?

## Feladat

Ebben a laborban két osztályozási feladatot kell megoldanod teljesen összekapcsolt, egy- és többrétegű hálózatok használatával, PyTorch vagy TensorFlow segítségével.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->