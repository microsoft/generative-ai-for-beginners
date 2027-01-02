# Bevezetés a kis nyelvi modellekbe a generatív mesterséges intelligencia kezdőknek szóló világában
A generatív mesterséges intelligencia a mesterséges intelligencia lenyűgöző területe, amely olyan rendszerek létrehozására összpontosít, amelyek képesek új tartalmakat generálni. Ez a tartalom a szövegektől és képektől kezdve a zenén át egészen teljes virtuális környezetekig terjedhet. A generatív mesterséges intelligencia egyik legizgalmasabb alkalmazási területe a nyelvi modellek világa.

## Mik azok a kis nyelvi modellek?

Egy kis nyelvi modell (SLM) egy nagy nyelvi modell (LLM)kisebb változata, amely az LLM-ek számos architekturális alapelvét és technikáját alkalmazza, miközben számítási erőforrásigénye jelentősen alacsonyabb. 

Az SLM-ek az emberihez hasonló szöveg létrehozására tervezett nyelvi modellek egy részhalmazát alkotják. A nagyobb társaikkal, például a GPT-4-gyel ellentétben az SLM-ek kompaktabbak és hatékonyabbak, ezért ideálisak olyan alkalmazásokhoz, amelyekben korlátozottak a számítási erőforrások. Kisebb méretük ellenére továbbra is számos feladatot képesek elvégezni. Az SLM-eket jellemzően LLM-ek tömörítésével vagy desztillálásával hozzák létre, hogy megőrizzék az eredeti modell funkcionalitásának és nyelvi képességeinek jelentős részét. A modellméret csökkentése mérsékli az általános összetettséget, így az SLM-ek hatékonyabban használják fel a memóriát, és kisebb számítási kapacitást igényelnek. Ezekkel az optimalizálásokkal együtt is sokféle természetesnyelv-feldolgozási feladatot tudnak ellátni (NLP) feladatot:

- Szöveggenerálás: Összefüggő, a kontextushoz illő mondatok vagy bekezdések létrehozása.
- Szövegkiegészítés: Mondatok előrejelzése és kiegészítése egy adott prompt alapján.
- Fordítás: Szöveg átalakítása egyik nyelvről a másikra.
- Összefoglalás: Hosszú szövegek rövidebb, könnyebben befogadható összefoglalóvá tömörítése.

Bár ez a nagyobb modellekhez képest a teljesítmény vagy a megértés mélységének bizonyos mértékű csökkenésével járhat. 

## Hogyan működnek a kis nyelvi modellek?
Az SLM-eket hatalmas mennyiségű szöveges adaton tanítják. A tanítás során megtanulják a nyelv mintázatait és szerkezetét, így nyelvtanilag helyes és a kontextushoz illő szöveget tudnak létrehozni. A tanítási folyamat a következő lépésekből áll:

- Adatgyűjtés: Nagy szöveges adathalmazok összegyűjtése különböző forrásokból.
- Előfeldolgozás: Az adatok megtisztítása és rendszerezése, hogy alkalmassá váljanak a tanításra.
- Tanítás: Gépi tanulási algoritmusok használata annak megtanítására, hogyan értse meg és hozza létre a szöveget a modell.
- Finomhangolás: A modell teljesítményének javítása meghatározott feladatokon.

Az SLM-ek fejlesztése összhangban áll azzal az egyre növekvő igénnyel, hogy korlátozott erőforrású környezetekben – például mobileszközökön vagy peremhálózati számítástechnikai platformokon – is használható modellek álljanak rendelkezésre. Ezeken a helyeken a teljes méretű LLM-ek nagy erőforrásigényük miatt nem feltétlenül használhatók. A hatékonyságra összpontosítva az SLM-ek egyensúlyt teremtenek a teljesítmény és a hozzáférhetőség között, és így szélesebb körű alkalmazásokat tesznek lehetővé különböző területeken.

![slm](../../../translated_images/hu/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Tanulási célok

Ebben a leckében bemutatjuk az SLM-ekkel kapcsolatos ismereteket, és a Microsoft Phi-3-mal együtt alkalmazva különböző szöveges, vizuális és MoE-forgatókönyveket vizsgálunk meg.

A lecke végére választ kell tudnod adni a következő kérdésekre:

- Mi az az SLM?
- Mi a különbség az SLM és az LLM között?
- Mi a Microsoft Phi-3/3.5 család?
- Hogyan futtatható következtetés a Microsoft Phi-3/3.5 családdal?

Készen állsz? Vágjunk bele. A Phi-3/3.5-ről szóló összehasonlítások alább továbbra is a lecke
tanulási céljai. A [Foundry Local szöveges diagnosztika](#foundry-local-text-diagnostic)
egy külön gyorsítótárazott Phi-modellt ellenőriz; nem helyettesíti a látással vagy a
szakértői keverékkel kapcsolatos gyakorlatokat.

## A nagy nyelvi modellek (LLM-ek) és a kis nyelvi modellek (SLM-ek)

közötti különbségek. Az LLM-ek és az SLM-ek egyaránt a valószínűségi gépi tanulás alapelveire épülnek, és hasonló megközelítést alkalmaznak az architekturális kialakítás, a tanítási módszerek, az adatgenerálási folyamatok és a modellértékelési technikák terén. A két modellcsaládot azonban több fontos tényező is megkülönbözteti.

## A kis nyelvi modellek alkalmazásai

Az SLM-ek számos területen alkalmazhatók, például:

- Csevegőrobotok: Ügyféltámogatás nyújtása és a felhasználókkal folytatott beszélgetések.
- Tartalomkészítés: Ötletek generálásával vagy akár teljes cikkek megírásával segítik az írókat.
- Oktatás: Segítség a diákoknak az írásbeli feladatokban vagy új nyelvek tanulásában.
- Akadálymentesítés: Eszközök létrehozása fogyatékossággal élők számára, például szövegfelolvasó rendszerek.

**Méret**
  
Az LLM-ek és az SLM-ek közötti egyik alapvető különbség a modellek mérete. Az LLM-ek, például a ChatGPT (GPT-4)becslések szerint 1,76 billió paramétert is tartalmazhatnak, míg az olyan nyílt forráskódú SLM-eket, mint a Mistral 7B, jóval kevesebb, körülbelül 7 milliárd paraméterrel tervezték. Ez az eltérés elsősorban a modellarchitektúrák és a tanítási folyamatok különbségeiből adódik. A ChatGPT például önfigyelmi mechanizmust alkalmaz egy kódoló-dekódoló keretrendszerben, míg a Mistral 7B csúszóablakos figyelmet használ, amely hatékonyabb tanítást tesz lehetővé egy csak dekódert alkalmazó modellben. Ez az architekturális különbség jelentősen befolyásolja a modellek összetettségét és teljesítményét.

**Szövegértés**

Az SLM-eket jellemzően meghatározott területeken nyújtott teljesítményre optimalizálják, így rendkívül specializáltak, de több tudományterület átfogó kontextusának megértésére korlátozottan lehetnek képesek. Ezzel szemben az LLM-ek célja, hogy átfogóbb szinten utánozzák az emberi intelligenciát. Hatalmas és változatos adathalmazokon tanítják őket, így különböző területeken is jól teljesítenek, és sokoldalúbbak, alkalmazkodóképesebbek. Ennek eredményeként az LLM-ek szélesebb körű későbbi feladatokra alkalmasabbak, például természetesnyelv-feldolgozásra és programozásra.

**Számítási kapacitás**

Az LLM-ek tanítása és üzembe helyezése erőforrás-igényes folyamat, amely gyakran jelentős számítási infrastruktúrát, például nagyméretű GPU-fürtöket igényel. Egy olyan modell, mint a ChatGPT, akár több ezer GPU-t is igényelhet a hosszú ideig tartó, nulláról történő betanításhoz. Ezzel szemben az SLM-ek kisebb paraméterszámuk miatt kevesebb számítási erőforrással is elérhetők. Az olyan modellek, mint a Mistral 7B, közepes teljesítményű GPU-val felszerelt helyi gépeken is betaníthatók és futtathatók, bár a tanításuk még így is több GPU-n, több órát vesz igénybe.

**Elfogultság**

Az elfogultság ismert probléma az LLM-eknél, amely elsősorban a tanítási adatok jellegéből ered. Ezek a modellek gyakran az internetről származó nyers, nyilvánosan hozzáférhető adatokra támaszkodnak, amelyek bizonyos csoportokat alulreprezentálhatnak vagy pontatlanul ábrázolhatnak, hibás címkézést tartalmazhatnak, illetve a nyelvjárás, a földrajzi változatok és a nyelvtani szabályok által befolyásolt nyelvi elfogultságokat tükrözhetnek. Az LLM-ek architektúrájának összetettsége ráadásul akaratlanul is fokozhatja az elfogultságot, amely gondos finomhangolás nélkül észrevétlen maradhat. Az SLM-ek ezzel szemben korlátozottabb, adott területre szabott adathalmazokon tanulnak, ezért természetüknél fogva kevésbé hajlamosak az ilyen elfogultságokra, bár nem mentesek tőlük.

**Következtetés**

Az SLM-ek kisebb mérete jelentős előnyt biztosít a következtetés sebessége szempontjából: helyi hardveren, kiterjedt párhuzamos feldolgozás nélkül is hatékonyan képesek kimenetet generálni. Ezzel szemben az LLM-ek méretük és összetettségük miatt gyakran jelentős párhuzamos számítási erőforrást igényelnek az elfogadható következtetési idő eléréséhez. Ha egyszerre több felhasználó használja őket, az tovább lassítja az LLM-ek válaszidejét, különösen nagy léptékű üzembe helyezés esetén.

Összefoglalva: bár az LLM-ek és az SLM-ek egyaránt a gépi tanulás alapjaira épülnek, jelentősen különböznek a modellméret, az erőforrásigény, a kontextus megértése, az elfogultságra való hajlam és a következtetési sebesség terén. Ezek a különbségek azt tükrözik, hogy mely felhasználási esetekhez alkalmasak: az LLM-ek sokoldalúbbak, de erőforrás-igényesek, míg az SLM-ek kisebb számítási igény mellett hatékonyabbak az adott területekre szabott feladatokban.

***Megjegyzés: Ebben a leckében a Microsoft Phi-3-at használjuk az SLM bemutatására / példaként a 3.5-ös változattal.***

## A Phi-3 bemutatása / A Phi-3.5 család

A Phi-3 / 3.5 család főként szöveges, vizuális és ügynökös (MoE-) alkalmazási forgatókönyvekre összpontosít:

### A Phi-3 / 3.5 Instruct

Főként szöveggenerálásra, csevegés-kiegészítésre és tartalmi információk kinyerésére szolgál.

**Phi-3-mini**

A 3,8 milliárd paraméteres nyelvi modellt a Microsoft Foundry kínálta, és a Hugging Face-en, valamint az Ollamán keresztül terjesztették. A Microsoft által üzemeltetett ajánlatot azóta megszüntették; a letölthető súlyokat és a helyi futtatókörnyezeteket külön kell ellenőrizni. A Phi-3 modellek fontos teljesítményteszteken jelentősen felülmúlják az azonos és nagyobb méretű nyelvi modelleket (lásd alább a teljesítménytesztek eredményeit; a magasabb értékek jobbak). A Phi-3-mini a kétszer akkora modelleknél is jobban teljesít, a Phi-3-small és a Phi-3-medium pedig nagyobb modelleket, köztük a GPT-3.5-öt is felülmúlja.

**Phi-3-small és medium**

Mindössze 7 milliárd paraméterrel a Phi-3-small számos nyelvi, következtetési, kódolási és matematikai teljesítményteszten felülmúlja a GPT-3.5T-t.

A 14 milliárd paraméteres Phi-3-medium folytatja ezt a tendenciát, és felülmúlja a Gemini 1.0 Prót.

**Phi-3.5-mini**

A Phi-3-mini továbbfejlesztett változataként tekinthetünk rá. Bár a paraméterek száma változatlan, javult a több nyelv támogatására való képessége (több mint 20 nyelvet támogat: arab, kínai, cseh, dán, holland, angol, finn, francia, német, héber, magyar, olasz, japán, koreai, norvég, lengyel, portugál, orosz, spanyol, svéd, thai, török és ukrán) ​​és a hosszú kontextusok kezelése is hatékonyabbá vált.

A 3,8 milliárd paraméteres Phi-3.5-mini felülmúlja az azonos méretű nyelvi modelleket, és a kétszer akkora modellekkel azonos szinten teljesít.

### Phi-3 / 3.5 Vision

A Phi-3/3.5 Instruct modelljére úgy tekinthetünk, mint a Phi megértési képességére, a Vision pedig szemeket ad neki, hogy megértse a világot.


**Phi-3-Vision**

A mindössze 4,2 milliárd paraméteres Phi-3-vision folytatja ezt a tendenciát, és általános vizuális következtetési feladatokban, OCR-ben, valamint táblázatok és diagramok értelmezésében felülmúlja a nagyobb modelleket, például a Claude-3 Haikut és a Gemini 1.0 Pro V-t.


**Phi-3.5-Vision**

A Phi-3.5-Vision szintén a Phi-3-Vision továbbfejlesztése, és több kép támogatását is hozzáadja. A látási képességek javulásaként értelmezhetjük: nemcsak képeket tud megnézni, hanem videókat is.

A Phi-3.5-vision az OCR, a táblázatok és diagramok értelmezése terén felülmúlja az olyan nagyobb modelleket, mint a Claude-3.5 Sonnet és a Gemini 1.5 Flash, az általános vizuális ismeretekre épülő következtetési feladatokban pedig hasonlóan teljesít. Több képkockás bemenetet is támogat, vagyis több bemeneti képen végez következtetést.


### Phi-3.5-MoE

***Szakértők keveréke(MoE)*** lehetővé teszi, hogy a modelleket jóval kevesebb számítási erőforrással tanítsák elő, így ugyanazzal a számítási kerettel jelentősen növelhető a modell vagy az adathalmaz mérete. Különösen igaz, hogy egy MoE-modellnek az előtanítás során sokkal gyorsabban kellene elérnie a sűrű modell megfelelőjével azonos minőséget.

A Phi-3.5-MoE 16 darab, egyenként 3,8 milliárd paraméteres szakértői modulból áll. A mindössze 6,6 milliárd aktív paraméterrel rendelkező Phi-3.5-MoE a jóval nagyobb modellekhez hasonló szintű következtetési, nyelvértési és matematikai teljesítményt ér el.

A Phi-3/3.5 család különböző modelljeit használhatjuk az egyes forgatókönyvekhez. Az LLM-ekkel ellentétben a Phi-3/3.5-mini vagy a Phi-3/3.5-Vision peremeszközökön is üzembe helyezhető.


## A Phi-3/3.5 család modelljeinek használata

A Phi-3/3.5-öt különböző forgatókönyvekben szeretnénk használni. A következőkben a Phi-3/3.5-öt az egyes forgatókönyvek alapján alkalmazzuk.

![phi3](../../../translated_images/hu/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Következtetés felhőalapú API-kon keresztül

**Microsoft Foundry Models**

> **Megjegyzés:** A GitHub Models szolgáltatást 2026. július végén megszüntették. [A Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a közvetlen utódja.

> **Életciklus-korlátozás (ellenőrizve: 2026. december 11.):** A Phi-3/3.5-ös, Microsoft Foundryban üzemeltetett ajánlatait megszüntették. Az üzemeltetett Phi-4-utódok kivezetési dátuma **2027. január 17.**, ezért nem felelnek meg a kurzus **2027. június 11-i** felülvizsgálati határidejének. Ne helyezd üzembe őket hat hónapos helyettesítőként. Lásd a [szolgáltatói életciklus áttekintését](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Az alábbi összehasonlítások az eredeti oktatási forgatókönyveket mutatják be, nem pedig aktuális
üzembehelyezési ajánlást. A letölthető súlyokra, a helyi futtatókörnyezetekre és a külső
üzemeltetésre külön licencek és támogatási irányelvek vonatkoznak; ezek egyikére sem terjed ki a
Microsoft által üzemeltetett ajánlat megszüntetésének dátuma.

- Bemutató: A Phi-3-mini és a Phi-3.5-mini hatásának összehasonlítása kínai nyelvi forgatókönyvekben

![phi3](../../../translated_images/hu/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/hu/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

A felhőalapú szöveges, vizuális és MoE-gyakorlatok mindaddig nem végezhetők el, amíg nem ellenőriztük a szükséges tanulási időszakra érvényes, támogatott Phi
üzemeltetési megoldást. Egy kizárólag szöveges modell
nem helyettesíthet egy látási modellt, a sűrű modell következtetése pedig nem mutatja be a
MoE-t. A [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
háttérinformációkat nyújt a megvalósításhoz, de a példáit is ellenőrizni kell a fenti életciklus-
és képességvizsgálatok alapján.


**NVIDIA NIM**

A felhőalapú Microsoft Foundry Models katalógus mellett használhatod a [NVIDIA NIM-et](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) is a kapcsolódó hívások végrehajtásához. Az NVIDIA NIM segítségével végrehajthatod a Phi-3/3.5 család API-hívásait. Az NVIDIA NIM ((NVIDIA Inference Microservices)) gyorsított következtetési mikroszolgáltatások gyűjteménye, amelynek célja, hogy segítse a fejlesztőket az AI-modellek hatékony üzembe helyezésében különböző környezetekben, többek között felhőkben, adatközpontokban és munkaállomásokon.

Az NVIDIA NIM néhány fő jellemzője:

- **Egyszerű telepítés:** A NIM egyetlen paranccsal lehetővé teszi a mesterségesintelligencia-modellek telepítését, így könnyen beilleszthető a meglévő munkafolyamatokba.
- **Optimalizált teljesítmény:** Az NVIDIA előre optimalizált következtetési motorjait, például a TensorRT-t és a TensorRT-LLM-et használja az alacsony késleltetés és a nagy áteresztőképesség biztosításához.
- **Skálázhatóság:** A NIM támogatja az automatikus skálázást a Kubernetesben, így hatékonyan kezeli a változó terhelést.
- **Biztonság és felügyelet:** A szervezetek megőrizhetik az adataik és alkalmazásaik feletti ellenőrzést, ha a NIM-mikroszolgáltatásokat saját kezelésű infrastruktúrájukon futtatják.
- **Szabványos API-k:** A NIM iparági szabványoknak megfelelő API-kat biztosít, így egyszerűen fejleszthetők és integrálhatók MI-alkalmazások, például chatbotok és MI-asszisztensek.

A NIM az NVIDIA AI Enterprise része, amelynek célja a mesterségesintelligencia-modellek telepítésének és üzembe állításának egyszerűsítése, valamint hatékony futtatásuk biztosítása NVIDIA GPU-kon.

- Bemutató: A Phi-3.5-Vision-API hívása NVIDIA NIM használatával  [[Kattintson erre a hivatkozásra](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### A Phi-3 futtatása/3.5 helyben
A Phi-3 vagy bármely más nyelvi modell, például a GPT-3 esetében a következtetés a kapott bemenet alapján történő válasz- vagy előrejelzés-generálás folyamata. Amikor utasítást vagy kérdést ad a Phi-3-nak, a modell a betanított neurális hálózatával elemzi a tanítóadatok mintázatait és összefüggéseit, majd ezek alapján következtet a legvalószínűbb és leginkább releváns válaszra.

**Hugging Face Transformer**
A Hugging Face Transformers egy hatékony könyvtár, amelyet természetesnyelv-feldolgozási (NLP) és egyéb gépi tanulási feladatokra terveztek. Íme néhány fő jellemzője:

1. **Előre betanított modellek**: Több ezer előre betanított modellt kínál különféle feladatokhoz, például szövegosztályozáshoz, névfelismeréshez, kérdésmegválaszoláshoz, összefoglaláshoz, fordításhoz és szöveggeneráláshoz.

2. **Keretrendszerek közötti átjárhatóság**: A könyvtár több mélytanulási keretrendszert támogat, köztük a PyTorchot, a TensorFlow-t és a JAX-et. Így egy modell az egyik keretrendszerben betanítható, majd egy másikban használható.

3. **Multimodális képességek**: Az NLP mellett a Hugging Face Transformers számítógépes látási feladatokat (például képosztályozást és objektumfelismerést) és hangfeldolgozási feladatokat is támogat (például beszédfelismerést és hangosztályozást).

4. **Egyszerű használat**: A könyvtár API-kat és eszközöket kínál a modellek egyszerű letöltéséhez és finomhangolásához, így kezdők és szakértők számára egyaránt hozzáférhető.

5. **Közösség és erőforrások**: A Hugging Face aktív közösséggel, valamint átfogó dokumentációval, oktatóanyagokkal és útmutatókkal segíti a felhasználókat az indulásban és a könyvtár lehetőségeinek kihasználásában.
[hivatalos dokumentáció](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) vagy a [GitHub-adattár](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ez a leggyakrabban használt módszer, de GPU-gyorsítást is igényel. Az olyan alkalmazási esetek, mint a Vision és a MoE, sok számítást igényelnek, amelyek CPU-n nagyon lassúak, ha nincsenek kvantálva.


- Bemutató: A Phi-3.5-Instruct hívása Transformer használatával [Kattintson erre a hivatkozásra](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bemutató: A Phi-3.5-Vision hívása Transformer használatával [Kattintson erre a hivatkozásra](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bemutató: A Phi-3.5-MoE hívása Transformer használatával [Kattintson erre a hivatkozásra](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Az Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) egy olyan platform, amely megkönnyíti a nagy nyelvi modellek (LLM-ek) helyi futtatását a saját gépen. Többek között olyan modelleket támogat, mint a Llama 3.1, a Phi 3, a Mistral és a Gemma 2. A platform egyetlen csomagba foglalja a modellsúlyokat, a konfigurációt és az adatokat, így egyszerűbbé teszi a modellek testreszabását és saját modellek létrehozását. Az Ollama macOS-re, Linuxra és Windowsra érhető el. Kiváló eszköz, ha felhőszolgáltatások nélkül szeretne LLM-ekkel kísérletezni vagy azokat üzembe helyezni. Az Ollama a legközvetlenebb megoldás: mindössze a következő parancsot kell végrehajtani.


```bash

ollama run phi3.5

```

### Foundry Local szöveges diagnosztika

[A Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) lehetővé teszi a
következtetés futtatását saját hardveren, felhő-előfizetés vagy modell-API-kulcs nélkül.
A kezdeti telepítéshez, a modellek és a végrehajtási szolgáltatók letöltéséhez
hálózati kapcsolatra és elegendő lemezterületre van szükség. A **végrehajtási szolgáltató** az a
futtatókörnyezeti komponens, amely CPU-n, GPU-n vagy NPU-n futtatja a modellt.

Ezt az opcionális diagnosztikát a CLI **0.14.0** verziójával és a gyorsítótárazott CPU
változattal ellenőriztük. **`Phi-4-mini-instruct-generic-cpu:5`**. Mind a CLI-, mind az OpenAI SDK-kérések
szöveget adtak vissza. A [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
és a [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
előzetes verzió: dokumentációjuk szerint előzetes értesítés nélkül is történhetnek kompatibilitást megszakító változások.
**A hat hónapos támogatási időtáv nem ellenőrzött.** Tekintse ezt egy aktuális szöveges
diagnosztikának, ne a lecke teljesítésének vagy a felhős gyakorlatok helyettesítőjének.

Telepítse a futtatókörnyezetet a következő útmutató alapján: [Foundry Local telepítési útmutató](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
A következő parancsokat a saját gépén futtassa, ne Codespacesben vagy fejlesztői
konténerben. A CLI 0.14.0 verziójában vizsgálja meg a meglévő szervert és a kiválasztott modellt:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Ha nem fut szerver, indítsa el a következővel: `foundry server start`. Ha a kiválasztott
modell nincs a gyorsítótárban, először ellenőrizze a licencét, a letöltés méretét és a támogatott
hardvert. A letöltés külön, kifejezetten elindított művelet:

```shell
foundry model download phi-4-mini
```

Miután a modell a gyorsítótárba került, próbáljon ki egy rövid kérést. Ez a generálást ellenőrzi, nem
a modell pontosságát vagy támogatási időtartamát:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Ezután használja a kurzus Python-környezetét a telepített `openai` csomaggal.
Az adattár gyökérkönyvtárából futtassa a [Python-diagnosztikát](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

A szkript beolvassa a szerver aktuális loopback-címét és a CLI által
kiválasztott tényleges modellazonosítót. Nem tölt le modellt, nem indít szervert, és nem használ felhős
hitelesítő adatokat. A port futtatásonként változhat, ezért ne másoljon be egy régi címet.
Ha a kiválasztott modell nincs a gyorsítótárban, vagy a szerver nem áll készen, a szkript
magyarázattal leáll.

A Foundry Local itt a következőt használja: `/v1/chat/completions` nem pedig a felhős
`/openai/v1/responses` útvonalat. A helyőrző kulcsra csak az OpenAI
kliens felülete miatt van szükség; ez nem Azure-titok. A végpont egyszerű cseréjével
nem ültethetők át a kurzus Responses-előzményei, beágyazásai, képei, hosztolt ágensei vagy
finomhangolási gyakorlatai. Ebben a diagnosztikában egyetlen helyi Vision-, MoE- vagy eszközvégrehajtási gyakorlatot sem
ellenőriztek.

**ONNX Runtime for GenAI**

[Az ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) egy platformfüggetlen gépi tanulási gyorsító következtetéshez és tanításhoz. Az ONNX Runtime for Generative AI (GENAI) hatékony eszköz, amely segít generatív MI-modelleket hatékonyan futtatni különféle platformokon. 

## Mi az ONNX Runtime?
Az ONNX Runtime nyílt forráskódú projekt, amely lehetővé teszi a gépi tanulási modellek nagy teljesítményű következtetését. Támogatja az Open Neural Network Exchange (ONNX) formátumú modelleket, amely formátum a gépi tanulási modellek reprezentálásának szabványa. Az ONNX Runtime következtetése gyorsabb felhasználói élményt és alacsonyabb költségeket eredményezhet, és támogatja az olyan mélytanulási keretrendszerek modelljeit, mint a PyTorch és a TensorFlow/Keras, valamint a klasszikus gépi tanulási könyvtárakat is, például a scikit-learn, a LightGBM és az XGBoost könyvtárat. Az ONNX Runtime különféle hardverekkel, illesztőprogramokkal és operációs rendszerekkel kompatibilis, és az optimális teljesítmény érdekében a gráfoptimalizálások és -átalakítások mellett lehetőség szerint hardveres gyorsítókat is használ.

## Mi a generatív MI?
A generatív MI olyan mesterségesintelligencia-rendszereket jelent, amelyek a tanítóadataik alapján új tartalmat, például szöveget, képeket vagy zenét tudnak létrehozni. Ilyenek például a GPT-3-hoz hasonló nyelvi modellek és a Stable Diffusionhöz hasonló képgeneráló modellek. Az ONNX Runtime for GenAI könyvtár biztosítja az ONNX-modellek generatív MI-ciklusát, beleértve az ONNX Runtime-mal végzett következtetést, a logitok feldolgozását, a keresést és mintavételezést, valamint a KV-gyorsítótár kezelését.

## ONNX Runtime for GENAI
Az ONNX Runtime for GENAI a generatív MI-modellek támogatásával bővíti az ONNX Runtime képességeit. Íme néhány fő jellemzője:

- **Széles körű platformtámogatás:** Különféle platformokon működik, többek között Windowson, Linuxon, macOS-en, Androidon és iOS-en.
- **Modelltámogatás:** Számos népszerű generatív MI-modellt támogat, például a LLaMA-t, a GPT-Neót és a BLOOM-ot.
- **Teljesítményoptimalizálás:** Optimalizálásokat tartalmaz különféle hardveres gyorsítókhoz, például NVIDIA és AMD GPU-khoz és más eszközökhöz2.
- **Egyszerű használat:** API-kat biztosít az alkalmazásokba való egyszerű integráláshoz, így minimális kóddal generálhat szöveget, képeket és egyéb tartalmakat
- A felhasználók meghívhatják a magas szintű generate() metódust, vagy ciklusban futtathatják a modell egyes iterációit, egyszerre egy tokent generálva, és szükség esetén a cikluson belül frissítve a generálási paramétereket.
- Az ONNX Runtime támogatja a mohó/sugárkeresést, valamint a TopP és TopK mintavételezést tokenszekvenciák generálásához, továbbá a logitok beépített feldolgozását, például az ismétlési büntetéseket. Egyéni pontozás is egyszerűen hozzáadható.

## Első lépések
Az ONNX Runtime for GENAI használatának megkezdéséhez kövesse az alábbi lépéseket:

### Az ONNX Runtime telepítése:
```Python
pip install onnxruntime
```
### A generatív MI-bővítmények telepítése:
```Python
pip install onnxruntime-genai
```

### Modell futtatása: Íme egy egyszerű Python-példa:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Bemutató: A Phi-3.5-Vision hívása ONNX Runtime GenAI használatával


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Egyéb lehetőségek**

Az ONNX Runtime, az Ollama és a Foundry Local referencia-módszerein kívül a kvantitatív modellek referenciáját a különböző gyártók által kínált modellreferencia-módszerekkel is elkészíthetjük. Ilyen például az Apple MLX keretrendszer Apple Metal használatával, a Qualcomm QNN NPU-val, az Intel OpenVINO CPU-val/GPU-val stb. További tartalmakat is találhat itt: [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## További tudnivalók

Megismerkedtünk a Phi-3/3.5 modellcsalád alapjaival, de az SLM mélyebb megértéséhez további ismeretekre van szükség. A válaszokat megtalálja a Phi-3 Cookbookban. Ha többet szeretne megtudni, keresse fel a következőt: [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->