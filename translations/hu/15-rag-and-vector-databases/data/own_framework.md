# Bevezetés a neurális hálózatokba: többrétegű perceptron

Az előző részben megismerkedtél a legegyszerűbb neurális hálózati modellel: az egyrétegű perceptronnal, amely egy lineáris, kétosztályos osztályozási modell.

Ebben a részben rugalmasabb keretrendszerré bővítjük ezt a modellt, amely lehetővé teszi, hogy:

* végezzünk **többosztályos osztályozást** a kétosztályos osztályozáson kívül
* oldjunk meg **regressziós problémákat** az osztályozáson kívül
* szétválasszunk olyan osztályokat is, amelyek lineárisan nem választhatók szét

Saját, moduláris keretrendszert is készítünk Pythonban, amellyel különböző neurális hálózati architektúrákat hozhatunk létre.

## A gépi tanulás formalizálása

Kezdjük a gépi tanulási probléma formalizálásával. Tegyük fel, hogy rendelkezésünkre áll egy tanító adathalmaz: **X** címkékkel **Y**, és olyan modellt kell létrehoznunk *f* amely a lehető legpontosabb előrejelzéseket adja. Az előrejelzések minőségét a **veszteségfüggvény** &lagran;méri. Gyakran használják a következő veszteségfüggvényeket:

* Regressziós feladat esetén, amikor egy számot kell előre jeleznünk, használhatjuk az **abszolút hibát** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|vagy a **négyzetes hibát** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Osztályozás esetén a **0–1 veszteséget** (használjuk, amely lényegében megegyezik a modell **pontosságával** modell), illetve a **logisztikus veszteséget**.

Az egyrétegű perceptron esetén az *f* függvényt lineáris függvényként definiáltuk: *f(x)=wx+b* (ahol a *w* a súlymátrix, az *x* a bemeneti jellemzők vektora, a *b* pedig az eltolásvektor). Különböző neurális hálózati architektúrák esetén ez a függvény összetettebb alakú is lehet.

> Osztályozás esetén gyakran szeretnénk, hogy a hálózat kimenete a megfelelő osztályok valószínűségeit adja meg. Tetszőleges számok valószínűségekké alakítására ((például a kimenet normalizálására))gyakran használjuk a **softmax** függvényt &sigma;, ekkor pedig az *f* függvény *f(x)=&sigma;(wx+b)*

A fenti *f* függvény definíciójában a *w* és a *b* neve **paraméterek** &theta;=⟨*w,b*⟩. Az adathalmaz ⟨**X**,**Y**⟩, ismeretében a paraméterek függvényében kiszámíthatjuk a teljes adathalmazon mért hibát. &theta;.

> ✅ **A neurális hálózat tanításának célja a hiba minimalizálása a paraméterek változtatásával. &theta;**

## Gradienscsökkentéses optimalizálás

A függvényoptimalizálás egyik jól ismert módszere a **gradienscsökkentés**. Az alapötlet az, hogy kiszámítjuk a deriváltat (többdimenziós esetben ezt **gradiensnek**) nevezzük, vagyis a veszteségfüggvény paraméterek szerinti gradiensét, majd úgy változtatjuk a paramétereket, hogy a hiba csökkenjen. Ez a következőképpen formalizálható:

* Inicializáld a paramétereket véletlenszerű w<sup>(0)</sup>, b<sup>(0)</sup>
* Sokszor ismételd meg a következő lépést:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

A tanítás során az optimalizálási lépéseket elvileg a teljes adathalmaz figyelembevételével kell kiszámítani ((ne feledd, hogy a veszteséget az összes tanítómintára összegezve számítjuk ki)). A gyakorlatban azonban az adathalmaz kis részeit használjuk, ezeket **minibatch-eknek**, nevezzük, és az adatok egy részhalmaza alapján számítjuk ki a gradienseket. Mivel a részhalmazt minden alkalommal véletlenszerűen választjuk ki, ezt a módszert **sztochasztikus gradienscsökkentésnek** (SGD-nek).

## Többrétegű perceptronok és visszaterjesztés

Ahogy fentebb láttuk, az egyrétegű hálózat képes a lineárisan szétválasztható osztályok osztályozására. Gazdagabb modell létrehozásához a hálózat több rétegét is kombinálhatjuk. Matematikailag ez azt jelenti, hogy a függvény *f* összetettebb alakú lenne, és több lépésben számítanánk ki:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Itt az &alpha; egy **nemlineáris aktivációs függvény**, &sigma; pedig softmax függvény, a paraméterek pedig &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

A gradienscsökkentés algoritmusa ugyanaz marad, de a gradiensek kiszámítása bonyolultabbá válik. A deriválás láncszabályának segítségével a deriváltakat így számíthatjuk ki:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ A láncszabály segítségével kiszámíthatjuk a veszteségfüggvény paraméterek szerinti deriváltjait.

Figyeld meg, hogy ezeknek a kifejezéseknek a bal szélső része azonos, ezért hatékonyan kiszámíthatjuk a deriváltakat a veszteségfüggvényből kiindulva, és a számítási gráfon „visszafelé” haladva. Ezért a többrétegű perceptron tanításának módszerét **visszaterjesztésnek**, vagy „backprop”-nak nevezzük.



> TODO: képhivatkozás

> ✅ A backprop módszert sokkal részletesebben tárgyaljuk a jegyzetfüzetes példánkban.  

## Összegzés

Ebben a leckében létrehoztuk saját neurális hálózati könyvtárunkat, és egy egyszerű, kétdimenziós osztályozási feladatra használtuk.

## 🚀 Kihívás

A mellékelt jegyzetfüzetben saját keretrendszert valósíthatsz meg többrétegű perceptronok létrehozására és tanítására. Részletesen megfigyelheted, hogyan működnek a modern neurális hálózatok.

Lépj tovább az OwnFramework jegyzetfüzethez, és dolgozd végig.



## Áttekintés és önálló tanulás

A visszaterjesztés a mesterséges intelligenciában és a gépi tanulásban használt gyakori algoritmus, amelyet érdemes részletesebben tanulmányozni.

## Feladat

Ebben a laborban az a feladatod, hogy az ebben a leckében létrehozott keretrendszerrel oldd meg a kézzel írt MNIST-számjegyek osztályozását.

* Útmutató
* Jegyzetfüzet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->