# Bevezetés a generatív MI-be és a nagy nyelvi modellekbe

[![Bevezetés a generatív MI-be és a nagy nyelvi modellekbe](../../../translated_images/hu/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Kattints a fenti képre a lecke videójának megtekintéséhez)_

A generatív MI olyan mesterséges intelligencia, amely szöveg, képek és más típusú tartalmak létrehozására képes. Fantasztikus technológiává az teszi, hogy demokratizálja az MI-t: bárki használhatja, akár egyetlen szöveges utasítással, vagyis természetes nyelven írt mondattal. Nem kell olyan nyelvet megtanulnod, mint a Java vagy az SQL, hogy valami hasznosat hozz létre: elég, ha a saját nyelveden megfogalmazod, mit szeretnél, és az MI-modell máris javaslatot tesz. Ennek a technológiának óriásiak az alkalmazási lehetőségei és a hatásai: másodpercek alatt írhatunk vagy értelmezhetünk jelentéseket, készíthetünk alkalmazásokat és még sok minden mást.

Ebben a tananyagban megvizsgáljuk, hogyan használja startupunk a generatív MI-t az oktatás új lehetőségeinek kiaknázására, és hogyan kezeljük az alkalmazás társadalmi következményeivel, valamint a technológia korlátaival járó elkerülhetetlen kihívásokat.

## Bevezetés

Ebben a leckében a következőkről lesz szó:

- Bevezetés az üzleti helyzetbe: startupötletünk és küldetésünk.
- A generatív MI, és hogy miként jutottunk el a jelenlegi technológiai környezethez.
- A nagy nyelvi modellek működése.
- A nagy nyelvi modellek fő képességei és gyakorlati felhasználási esetei.

## Tanulási célok

A lecke elvégzése után meg fogod érteni:

- Mi a generatív MI, és hogyan működnek a nagy nyelvi modellek.
- Hogyan használhatod ki a nagy nyelvi modelleket különböző felhasználási esetekben, különös tekintettel az oktatási helyzetekre.

## A helyzet: oktatási startupunk

A generatív mesterséges intelligencia ((MI)) a MI-technológia csúcsát képviseli, és olyan lehetőségek határait feszegeti, amelyeket korábban lehetetlennek tartottunk. A generatív MI-modellek számos képességgel és alkalmazási lehetőséggel rendelkeznek, de ebben a tananyagban egy fiktív startup példáján keresztül azt vizsgáljuk meg, hogyan alakítja át az oktatást. Ezt a startupot _startupunknak_. nevezzük. Startupunk az oktatás területén működik, és ambiciózus küldetése:

> _az oktatás hozzáférhetőségének javítása világszerte, az oktatáshoz való egyenlő hozzáférés biztosítása, valamint személyre szabott tanulási élmények nyújtása minden tanulónak az igényeik szerint_.

Startupunk csapata tisztában van vele, hogy e cél eléréséhez ki kell használnunk korunk egyik leghatékonyabb eszközét – a nagy nyelvi modelleket ((LLM-eket)).

A generatív MI várhatóan forradalmasítja a tanulás és a tanítás mai módját: a diákok számára a nap 24 órájában elérhető virtuális tanárok nyújthatnak hatalmas mennyiségű információt és példát, a tanárok pedig innovatív eszközökkel értékelhetik diákjaikat és adhatnak nekik visszajelzést.

![Öt fiatal diák egy monitort néz – a kép a DALLE2 segítségével készült](../../../translated_images/hu/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Kezdésként határozzunk meg néhány alapfogalmat és kifejezést, amelyeket a tananyag során használni fogunk.

## Hogyan jutottunk el a generatív MI-ig?

A generatív MI-modellek bejelentése által nemrég keltett rendkívüli _felhajtás_ ellenére ez a technológia évtizedek munkájának eredménye: az első kutatások egészen a hatvanas évekre nyúlnak vissza. Mostanra az MI olyan emberi kognitív képességekkel rendelkezik, mint például a beszélgetés, ahogy azt többek között a [OpenAI ChatGPT](https://openai.com/chatgpt) vagy a [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst)példája is mutatja; ez utóbbi a webes keresési élményét biztosító beszélgetésekhez szintén GPT-modellt használ.

Ha egy kicsit visszatekintünk, az MI legelső prototípusai gépelt chatbotok voltak, amelyek egy szakértői csoporttól származó és számítógépen reprezentált tudásbázisra támaszkodtak. A tudásbázisban szereplő válaszokat a bemeneti szövegben megjelenő kulcsszavak hívták elő.
Hamar világossá vált azonban, hogy ez a gépelt chatbotokra épülő megközelítés nem skálázható jól.

### Statisztikai megközelítés az MI-hez: gépi tanulás

Fordulópontot jelentett a kilencvenes évek, amikor a szövegelemzésben statisztikai megközelítést kezdtek alkalmazni. Ennek nyomán új algoritmusok születtek – ezeket gépi tanulásnak nevezzük –, amelyek explicit programozás nélkül képesek mintákat tanulni az adatokból. Ez a megközelítés lehetővé teszi, hogy a gépek szimulálják az emberi nyelv megértését: egy statisztikai modellt szöveg–címke párokon tanítanak be, így a modell egy előre meghatározott, az üzenet szándékát jelölő címkével tudja osztályozni az ismeretlen bemeneti szöveget.

### Neurális hálózatok és modern virtuális asszisztensek

Az elmúlt években a hardver technológiai fejlődése – amely lehetővé tette nagyobb adatmennyiségek kezelését és összetettebb számítások elvégzését – ösztönözte az MI-kutatást, és olyan fejlett gépi tanulási algoritmusok kifejlesztéséhez vezetett, amelyeket neurális hálózatoknak vagy mélytanulási algoritmusoknak nevezünk.

A neurális hálózatok (és különösen a rekurrens neurális hálózatok (RNN-ek)) jelentősen továbbfejlesztették a természetesnyelv-feldolgozást, lehetővé téve a szöveg jelentésének árnyaltabb reprezentálását és a szavak mondatbeli kontextusának figyelembevételét.

Ez a technológia működtette az új évszázad első évtizedében megjelent virtuális asszisztenseket, amelyek igen jól értelmezték az emberi nyelvet, azonosították az igényeket, és az azok kielégítéséhez szükséges műveleteket is végrehajtották – például előre megírt válasszal feleltek, vagy igénybe vettek egy külső szolgáltatást.

### A generatív MI napjainkban

Így jutottunk el a mai generatív MI-hez, amely a mélytanulás egyik részterületének tekinthető.

![MI, gépi tanulás, mélytanulás és generatív MI](../../../translated_images/hu/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Az MI területén folytatott évtizedes kutatások után egy új modellarchitektúra – a _Transformer_ – túllépett az RNN-ek korlátain, és jóval hosszabb szövegsorozatokat is képes bemenetként kezelni. A Transformer-architektúrák a figyelmi mechanizmuson alapulnak, amely lehetővé teszi, hogy a modell eltérő súlyokat rendeljen a kapott bemenetekhez, vagyis „nagyobb figyelmet fordítson” azokra a részekre, ahol a legfontosabb információ található, függetlenül attól, hogy hol helyezkednek el a szövegsorozatban.

A legtöbb újabb generatív MI-modell – amelyeket nagy nyelvi modelleknek is nevezünk ((LLM-eknek),)mivel szöveges bemenetekkel és kimenetekkel dolgoznak – valóban ezen az architektúrán alapul. Ezeket a modelleket hatalmas mennyiségű, változatos forrásokból – például könyvekből, cikkekből és webhelyekről – származó, címkézetlen adaton tanították be. Érdekességük, hogy számos különböző feladathoz alkalmazhatók, és a kreativitás látszatát keltő, nyelvtanilag helyes szöveget tudnak létrehozni. Nemcsak a gépek bemeneti szöveg „megértésére” való képességét növelték rendkívüli mértékben, hanem azt is lehetővé tették, hogy eredeti, emberi nyelvű válaszokat hozzanak létre.

## Hogyan működnek a nagy nyelvi modellek?

A következő fejezetben a generatív MI-modellek különböző típusait vizsgáljuk meg, most azonban nézzük meg, hogyan működnek a nagy nyelvi modellek, különös tekintettel az OpenAI GPT ((Generative Pre-trained Transformer, azaz előtanított generatív Transformer)) modelljeire.

- **Tokenizáló: a szöveg számokká alakítása**: A nagy nyelvi modellek szöveget kapnak bemenetként, és szöveget állítanak elő kimenetként. Statisztikai modellekként azonban sokkal jobban működnek számokkal, mint szövegsorozatokkal. Ezért a modell minden bemenetét egy tokenizáló dolgozza fel, mielőtt az a központi modellhez kerül. A token egy változó számú karakterből álló szövegrészlet; így a tokenizáló fő feladata, hogy a bemenetet tokenek tömbjére bontsa. Ezután minden tokenhez egy tokenindexet rendel, amely az eredeti szövegrészlet egész számokkal való kódolása.

![Példa a tokenizálásra](../../../translated_images/hu/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **A kimeneti tokenek előrejelzése**: A bemenetként kapott n token alapján (ahol az n maximális értéke modellenként eltérő,)a modell egyetlen tokent tud kimenetként előrejelezni. Ez a token aztán bekerül a következő iteráció bemenetébe, egy bővülő ablakot alkotva. Ez jobb felhasználói élményt biztosít, hiszen egy (vagy több) mondatos választ kaphatunk. Ez magyarázza, hogy ha használtad már a ChatGPT-t, észrevehetted: néha úgy tűnik, mintha a mondat közepén állna le.

- **Kiválasztás: valószínűségi eloszlás**: A modell az aktuális szövegsorozat után várható előfordulásának valószínűsége alapján választja ki a kimeneti tokent. Ennek oka, hogy a modell a tanítása alapján valószínűségi eloszlást rendel az összes lehetséges „következő tokenhez”. Az eredményül kapott eloszlásból azonban nem mindig a legnagyobb valószínűségű tokent választja ki. A választásba bizonyos fokú véletlenszerűség kerül, így a modell nem determinisztikusan működik – vagyis ugyanarra a bemenetre nem mindig pontosan ugyanazt a kimenetet kapjuk. Ez a véletlenszerűség a kreatív gondolkodás folyamatának szimulálását szolgálja, és a temperature nevű modellparaméterrel szabályozható.

## Hogyan használhatja ki startupunk a nagy nyelvi modelleket?

Most, hogy jobban értjük, hogyan működik egy nagy nyelvi modell, nézzünk meg néhány gyakorlati példát a leggyakoribb feladatokra, amelyeket jól el tudnak végezni, szem előtt tartva üzleti helyzetünket.
Azt mondtuk, hogy egy nagy nyelvi modell fő képessége a _szöveg létrehozása a semmiből, természetes nyelven megfogalmazott szöveges bemenet alapján_.

De milyen típusú szöveges bemenetről és kimenetről van szó?
A nagy nyelvi modell bemenetét promptnak, a kimenetét pedig completionnek nevezzük. Ez utóbbi elnevezés arra utal, hogy a modell a következő token előállításával egészíti ki az aktuális bemenetet. Részletesen megvizsgáljuk, mi az a prompt, és hogyan lehet úgy megtervezni, hogy a legtöbbet hozzuk ki a modellünkből. Egyelőre elég annyit tudnunk, hogy egy prompt tartalmazhatja a következőket:

- Egy **utasítás,** amely meghatározza, milyen kimenetet várunk a modelltől. Az utasítás néha példákat vagy további adatokat is tartalmazhat.

  1. Cikkek, könyvek és termékértékelések összefoglalása, valamint további feladatok, illetve információk kinyerése strukturálatlan adatokból.
    
    ![Példa összefoglalásra](../../../translated_images/hu/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Cikkek, esszék, feladatok és más tartalmak kreatív megtervezése és megírása.
      
     ![Példa kreatív írásra](../../../translated_images/hu/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- Egy **kérdés,**, amelyet egy ügynökkel folytatott beszélgetés formájában tesznek fel.
  
  ![Példa beszélgetésre](../../../translated_images/hu/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Egy szövegrészlet, **amelyet ki kell egészíteni,**, ami közvetett módon írási segítség kérését jelenti.
  
  ![Példa szövegkiegészítésre](../../../translated_images/hu/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Egy kódrészlet, **kód** az elmagyarázására és dokumentálására vonatkozó kéréssel együtt, vagy egy olyan megjegyzés, amely egy adott feladatot végrehajtó kódrészlet létrehozását kéri.
  
  ![Példa programozásra](../../../translated_images/hu/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

A fenti példák meglehetősen egyszerűek, és nem mutatják be kimerítően a nagy nyelvi modellek képességeit. Azt szemléltetik, milyen lehetőségeket rejt a generatív MI használata, különösen – de nem kizárólag – oktatási környezetben.

A generatív MI-modellek kimenete nem tökéletes, és a modell kreativitása néha visszaüthet: az eredmény olyan szavak kombinációja lehet, amelyet az ember valóságtorzításként értelmezhet, vagy akár sértő is lehet. A generatív MI nem intelligens – legalábbis az intelligencia tágabb értelmében, amely magában foglalja a kritikai és kreatív gondolkodást, valamint az érzelmi intelligenciát. Nem determinisztikus és nem megbízható, hiszen a helyes információk közé téves hivatkozások, tartalmak és állítások is keveredhetnek, mégpedig meggyőző és magabiztos formában. A következő leckékben foglalkozunk ezekkel a korlátokkal, és megvizsgáljuk, hogyan enyhíthetjük őket.

## Feladat

Olvass utána részletesebben a [generatív MI-nek,](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) és próbálj meg azonosítani egy olyan területet, ahol ma bevezetnéd a generatív MI-t, de még nem használják. Miben lenne más a hatása a „hagyományos” megoldáshoz képest? Lehetővé tenne olyasmit, amit korábban nem tudtál megtenni, vagy gyorsabbá tenne valamit? Írj egy 300 szavas összefoglalót arról, hogyan képzeled el az ideális MI-startupodat, és használj olyan címsorokat, mint „Probléma”, „Hogyan használnám az MI-t”, „Hatás”, valamint – ha szeretnéd – egy üzleti tervet is.

Ha elvégezted ezt a feladatot, akár a Microsoft inkubátorprogramjába is jelentkezhetsz: [Microsoft for Startups Founders Hub.](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) Azure- és OpenAI-krediteket, mentorálást és még sok mást kínálunk – nézz utána!

## Tudásellenőrzés

Melyik állítás igaz a nagy nyelvi modellekre?

1. Minden alkalommal pontosan ugyanazt a választ kapod.
1. Mindent tökéletesen csinál; például kiválóan összead, működő kódot készít stb.
1. Ugyanazt a promptot használva is eltérhet a válasz. Arra is kiváló, hogy elkészítse valaminek az első vázlatát, legyen az szöveg vagy kód. Az eredményt azonban tovább kell javítanod.

A: 3. Az LLM nem determinisztikus, ezért a válasza változhat, de a változékonyság hőmérsékleti beállítással szabályozható. Azt sem szabad elvárnod tőle, hogy mindent tökéletesen csináljon: arra való, hogy levegye a válladról a munka nehezét. Így gyakran kapsz egy jó első változatot, amelyet fokozatosan tovább kell javítanod.

## Nagyszerű munka! Folytasd az utat

A lecke elvégzése után nézd meg a [Generatív MI-tananyaggyűjteményünket,](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább mélyítsd a generatív MI-vel kapcsolatos ismereteidet!

A 2. leckében megtudhatod, hogyan [vizsgálhatod meg és hasonlíthatod össze a különböző LLM-típusokat](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->