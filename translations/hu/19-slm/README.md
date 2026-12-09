# Bevezetés a generatív MI kis nyelvi modelljeibe kezdőknek
A generatív MI a mesterséges intelligencia izgalmas területe, amely új tartalmak létrehozására képes rendszerekkel foglalkozik. Ezek a tartalmak a szövegtől és a képektől a zenéig, sőt akár teljes virtuális környezetekig terjedhetnek. A generatív MI egyik legizgalmasabb alkalmazási területe a nyelvi modellek világa.

## Mik azok a kis nyelvi modellek?

A kis nyelvi modell (SLM) egy nagy nyelvi modell (LLM)kisebb változata, amely az LLM-ek számos architekturális alapelvét és technikáját alkalmazza, miközben számítási erőforrásigénye lényegesen kisebb. 

Az SLM-ek a nyelvi modellek azon csoportját alkotják, amelyeket emberi szöveghez hasonló tartalom létrehozására terveztek. Nagyobb társaikkal, például a GPT-4 modellel ellentétben az SLM-ek kompaktabbak és hatékonyabbak, így ideálisak olyan alkalmazásokhoz, ahol a számítási erőforrások korlátozottak. Kisebb méretük ellenére számos feladatot képesek elvégezni. Az SLM-eket jellemzően LLM-ek tömörítésével vagy desztillációjával hozzák létre, azzal a céllal, hogy megőrizzék az eredeti modell funkcióinak és nyelvi képességeinek jelentős részét. A modellméret csökkentése mérsékli az általános komplexitást, így az SLM-ek mind memóriahasználat, mind számítási igény tekintetében hatékonyabbak. Az optimalizálások ellenére az SLM-ek továbbra is számos természetesnyelv-feldolgozási (NLP) feladatot képesek ellátni:

- Szöveggenerálás: összefüggő, a kontextushoz illő mondatok vagy bekezdések létrehozása.
- Szövegkiegészítés: mondatok előrejelzése és kiegészítése egy megadott utasítás alapján.
- Fordítás: szöveg átültetése egyik nyelvről a másikra.
- Összefoglalás: hosszú szövegek tömörítése rövidebb, könnyebben befogadható összefoglalókká.

Mindez azonban bizonyos kompromisszumokkal jár a teljesítmény vagy a megértés mélysége terén a nagyobb modellekhez képest. 

## Hogyan működnek a kis nyelvi modellek?
Az SLM-eket hatalmas mennyiségű szöveges adaton tanítják. A tanítás során megtanulják a nyelv mintázatait és szerkezeteit, így nyelvtanilag helyes és a kontextushoz illő szöveget tudnak generálni. A tanítási folyamat részei:

- Adatgyűjtés: nagy szöveges adathalmazok összegyűjtése különböző forrásokból.
- Előfeldolgozás: az adatok tisztítása és rendszerezése, hogy alkalmasak legyenek a tanításra.
- Tanítás: gépi tanulási algoritmusok használata a modell szövegértési és szöveggenerálási képességének kialakításához.
- Finomhangolás: a modell beállítása annak érdekében, hogy jobban teljesítsen meghatározott feladatokban.

Az SLM-ek fejlesztése összhangban van az olyan modellek iránti növekvő igénnyel, amelyek korlátozott erőforrásokkal rendelkező környezetekben, például mobileszközökön vagy peremhálózati számítási platformokon is üzembe helyezhetők, ahol a teljes méretű LLM-ek nagy erőforrásigényük miatt nem feltétlenül praktikusak. A hatékonyságra összpontosítva az SLM-ek egyensúlyt teremtenek a teljesítmény és a hozzáférhetőség között, ami szélesebb körű alkalmazást tesz lehetővé különböző területeken.

![slm](../../../translated_images/hu/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Tanulási célok

Ebben a leckében bemutatjuk az SLM-ek alapjait, és a Microsoft Phi-3 segítségével megismerjük a szöveges tartalmakkal, a képi feldolgozással és az MoE-vel kapcsolatos különböző alkalmazási eseteket.

A lecke végére képes leszel megválaszolni a következő kérdéseket:

- Mi az az SLM?
- Mi a különbség az SLM és az LLM között?
- Mi a Microsoft Phi-3/3.5 család?
- Hogyan lehet következtetést futtatni a Microsoft Phi-3/3.5 család modelljeivel?

Készen állsz? Kezdjünk hozzá!

## A nagy nyelvi modellek (LLM-ek) és a kis nyelvi modellek (SLM-ek)

Az LLM-ek és az SLM-ek egyaránt a valószínűségi gépi tanulás alapelveire épülnek, és hasonló megközelítéseket követnek az architektúra, a tanítási módszerek, az adatgenerálási folyamatok és a modellértékelési technikák terén. Ugyanakkor számos lényeges tényező különbözteti meg ezt a két modelltípust.

## A kis nyelvi modellek alkalmazásai

Az SLM-ek számos területen alkalmazhatók, többek között:

- Csevegőrobotok: ügyfélszolgálat biztosítása és beszélgetés a felhasználókkal.
- Tartalomkészítés: írók segítése ötletek generálásával vagy akár teljes cikkek megírásával.
- Oktatás: diákok segítése írásbeli feladatokban vagy új nyelvek tanulásában.
- Akadálymentesítés: eszközök létrehozása fogyatékossággal élők számára, például szövegfelolvasó rendszerek.

**Méret**
  
Az LLM-ek és az SLM-ek közötti egyik fő különbség a modellek mérete. Az LLM-ek, például a ChatGPT (GPT-4)becslések szerint akár 1,76 billió paraméterből is állhatnak, míg az olyan nyílt forráskódú SLM-eket, mint a Mistral 7B, lényegesen kevesebb, körülbelül 7 milliárd paraméterrel tervezik. Ez az eltérés elsősorban a modellarchitektúra és a tanítási folyamatok különbségeiből adódik. A ChatGPT például önfigyelmi mechanizmust alkalmaz egy encoder-decoder keretrendszeren belül, míg a Mistral 7B csúszó ablakos figyelmet használ, amely hatékonyabb tanítást tesz lehetővé egy csak decoderből álló modellben. Ez az architekturális eltérés jelentősen befolyásolja a modellek komplexitását és teljesítményét.

**Megértés**

Az SLM-eket általában meghatározott szakterületeken nyújtott teljesítményre optimalizálják, így rendkívül specializáltak, de több tudásterületre kiterjedő kontextus megértésében korlátozottak lehetnek. Ezzel szemben az LLM-ek célja az emberi intelligenciához hasonló működés átfogóbb szimulálása. Az LLM-eket hatalmas és változatos adathalmazokon tanítják, és úgy tervezik őket, hogy számos területen jól teljesítsenek, így sokoldalúbbak és jobban alkalmazkodnak. Következésképpen az LLM-ek alkalmasabbak a későbbi feladatok szélesebb körére, például természetesnyelv-feldolgozásra és programozásra.

**Számítási igény**

Az LLM-ek tanítása és üzembe helyezése erőforrás-igényes folyamat, amely gyakran jelentős számítási infrastruktúrát, például nagyméretű GPU-klasztereket igényel. Egy ChatGPT-hez hasonló modell nulláról történő tanításához például több ezer GPU-ra lehet szükség hosszabb időn át. Ezzel szemben az SLM-ek kisebb paraméterszámuk miatt számítási erőforrások tekintetében könnyebben hozzáférhetők. Az olyan modellek, mint a Mistral 7B, mérsékelt GPU-kapacitással rendelkező helyi gépeken is taníthatók és futtathatók, bár a tanítás továbbra is több órát igényel több GPU használatával.

**Torzítás**

A torzítás az LLM-ek ismert problémája, elsősorban a tanítási adatok jellege miatt. Ezek a modellek gyakran az internetről származó, nyers és nyilvánosan elérhető adatokra támaszkodnak, amelyek bizonyos csoportokat alulreprezentálhatnak vagy tévesen ábrázolhatnak, hibás címkéket tartalmazhatnak, illetve nyelvjárások, földrajzi eltérések és nyelvtani szabályok által befolyásolt nyelvi torzításokat tükrözhetnek. Az LLM-architektúrák összetettsége emellett akaratlanul is fokozhatja a torzítást, amely gondos finomhangolás nélkül észrevétlen maradhat. Az SLM-eket ezzel szemben korlátozottabb, szakterület-specifikus adathalmazokon tanítják, ezért eleve kevésbé hajlamosak az ilyen torzításokra, bár nem mentesek tőlük.

**Következtetés**

Az SLM-ek kisebb mérete jelentős előnyt biztosít a következtetés sebességében: helyi hardveren, kiterjedt párhuzamos feldolgozás nélkül képesek hatékonyan kimenetet generálni. Ezzel szemben az LLM-ek méretük és összetettségük miatt gyakran jelentős párhuzamos számítási erőforrásokat igényelnek az elfogadható következtetési idő eléréséhez. Több egyidejű felhasználó tovább lassítja az LLM-ek válaszidejét, különösen nagyszabású üzemeltetés esetén.

Összefoglalva: bár az LLM-ek és az SLM-ek egyaránt a gépi tanuláson alapulnak, jelentősen különböznek a modellméret, az erőforrásigény, a kontextus megértése, a torzításra való hajlam és a következtetés sebessége tekintetében. Ezek a különbségek meghatározzák, hogy mely alkalmazási esetekre alkalmasak: az LLM-ek sokoldalúbbak, de erőforrás-igényesek, míg az SLM-ek kisebb számítási igény mellett hatékonyabbak lehetnek egy-egy szakterületen.

***Megjegyzés: Ebben a leckében az SLM-eket a Microsoft Phi-3 / 3.5 példáján mutatjuk be.***

## A Phi-3 / Phi-3.5 család bemutatása

A Phi-3 / 3.5 család elsősorban a szöveges, képi és ágensalapú (MoE) alkalmazási eseteket célozza meg:

### Phi-3 / 3.5 Instruct

Elsősorban szöveggenerálásra, csevegéses válaszok létrehozására és információkinyerésre szolgál.

**Phi-3-mini**

A 3,8 milliárd paraméteres nyelvi modell elérhető a Microsoft Foundry, a Hugging Face és az Ollama platformon. A Phi-3 modellek a fontosabb teljesítményteszteken jelentősen felülmúlják az azonos és nagyobb méretű nyelvi modelleket (lásd az alábbi teszteredményeket; a magasabb érték jobb). A Phi-3-mini a kétszer akkora modelleknél is jobban teljesít, míg a Phi-3-small és a Phi-3-medium nagyobb modelleket, köztük a GPT-3.5 modellt is felülmúlja.

**Phi-3-small és medium**

A mindössze 7 milliárd paraméteres Phi-3-small számos nyelvi, következtetési, programozási és matematikai teszten felülmúlja a GPT-3.5T modellt.

A 14 milliárd paraméteres Phi-3-medium folytatja ezt a tendenciát, és felülmúlja a Gemini 1.0 Pro modellt.

**Phi-3.5-mini**

A Phi-3-mini továbbfejlesztett változatának tekinthető. Bár a paraméterek száma változatlan, javítja a többnyelvű támogatást (több mint 20 nyelvet támogat: arab, kínai, cseh, dán, holland, angol, finn, francia, német, héber, magyar, olasz, japán, koreai, norvég, lengyel, portugál, orosz, spanyol, svéd, thai, török, ukrán) és jobb támogatást nyújt a hosszú kontextusokhoz.

A 3,8 milliárd paraméteres Phi-3.5-mini felülmúlja az azonos méretű nyelvi modelleket, és a kétszer akkora modellekkel is egyenrangú.

### Phi-3 / 3.5 Vision

A Phi-3/3.5 Instruct modelljét a Phi megértési képességének tekinthetjük, míg a Vision szemeket ad a Phi számára a világ megértéséhez.


**Phi-3-Vision**

A mindössze 4,2 milliárd paraméteres Phi-3-vision folytatja ezt a tendenciát, és az általános vizuális következtetési feladatokban, az OCR-ben, valamint a táblázatok és diagramok értelmezésében felülmúlja az olyan nagyobb modelleket, mint a Claude-3 Haiku és a Gemini 1.0 Pro V.


**Phi-3.5-Vision**

A Phi-3.5-Vision szintén a Phi-3-Vision továbbfejlesztett változata, amely több kép kezelését is támogatja. A vizuális képességek fejlődésének tekinthető: nemcsak képeket, hanem videókat is képes feldolgozni.

A Phi-3.5-vision az OCR, valamint a táblázatok és grafikonok értelmezése terén felülmúlja az olyan nagyobb modelleket, mint a Claude-3.5 Sonnet és a Gemini 1.5 Flash, az általános vizuális tudást igénylő következtetési feladatokban pedig egyenrangú velük. Támogatja a több képkockából álló bemenetet, vagyis több bemeneti képen is képes következtetéseket végezni.


### Phi-3.5-MoE

***Szakértők keveréke(MoE)*** lehetővé teszi a modellek előtanítását jóval kisebb számítási kapacitással, így ugyanakkora számítási keret mellett jelentősen növelhető a modell vagy az adathalmaz mérete egy sűrű modellhez képest. Egy MoE-modell különösen az előtanítás során sokkal gyorsabban érheti el a sűrű megfelelőjével azonos minőséget.

A Phi-3.5-MoE 16 darab, egyenként 3,8 milliárd paraméteres szakértői modulból áll. A mindössze 6,6 milliárd aktív paraméterrel rendelkező Phi-3.5-MoE következtetésben, nyelvértésben és matematikában a jóval nagyobb modellekhez hasonló szintet ér el.

A Phi-3/3.5 család modelljeit különböző alkalmazási esetekben használhatjuk. Az LLM-ekkel ellentétben a Phi-3/3.5-mini vagy a Phi-3/3.5-Vision peremhálózati eszközökön is üzembe helyezhető.


## A Phi-3/3.5 család modelljeinek használata

A Phi-3/3.5 modelleket különböző alkalmazási esetekben szeretnénk használni. A következőkben a Phi-3/3.5 használatát mutatjuk be különböző helyzetekben.

![phi3](../../../translated_images/hu/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Következtetés felhőalapú API-kon keresztül

**Microsoft Foundry Models**

> **Megjegyzés:** A GitHub Models szolgáltatás 2026 júliusának végén megszűnt. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a közvetlen utódja.

> **Megjegyzés:** A teljes Phi-3/3.5 családot (az Instruct, Vision és MoE változatokat) 2025-08-30-án kivezették a Microsoft Foundry Models katalógusából. Használd helyettük a következőt: `Phi-4` (Instruct) vagy `Phi-4-mini-instruct` a szolgáltatásban; az alábbi Phi-3/3.5 példák továbbra is működnek a Hugging Face, Ollama, ONNX Runtime és NVIDIA NIM segítségével.

A Microsoft Foundry Models mostantól a Phi-4 utódmodelleket kínálja. Használd a következőt: `Phi-4` vagy `Phi-4-mini-instruct` a kivezetett Phi-3/3.5 modellek helyett a felhőalapú API-példák követésekor.

- Bemutató: a Phi-3-mini és a Phi-3.5-mini eredményeinek összehasonlítása kínai nyelvű alkalmazási esetekben

![phi3](../../../translated_images/hu/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/hu/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Ha képi (multimodális) modelleket szeretnél használni a felhőben, használd a jelenleg elérhető `Phi-4-multimodal-instruct` modellt a Microsoft Foundry szolgáltatáson keresztül a kivezetett Phi-3/3.5 Vision modellek helyett; szöveges feladatokhoz használd a következőt: `Phi-4` vagy `Phi-4-mini-instruct`. A Phi-3.5 MoE modellt kivezették a Microsoft Foundry szolgáltatásból, ezért ha kísérletezni szeretnél vele, használd a leckében ismertetett többi lehetőséget (például a Hugging Face platformot) . Ha érdekel, a Phi Cookbook segítségével megtudhatod, hogyan hívhatók meg a Phi-modellek a Microsoft Foundry szolgáltatáson keresztül: [Kattints erre a hivatkozásra](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

A felhőalapú Microsoft Foundry Models katalógus mellett a kapcsolódó hívások végrehajtásához használhatod az [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) szolgáltatást is. Az NVIDIA NIM segítségével elvégezheted a Phi-3/3.5 család API-hívásait. Az NVIDIA NIM (NVIDIA Inference Microservices) gyorsított következtetési mikroszolgáltatások együttese, amely segít a fejlesztőknek hatékonyan üzembe helyezni MI-modelleket különféle környezetekben, például felhőkben, adatközpontokban és munkaállomásokon.

Az NVIDIA NIM néhány fő jellemzője:

- **Egyszerű telepítés:** A NIM lehetővé teszi az AI-modellek egyetlen paranccsal történő telepítését, így egyszerűen integrálható a meglévő munkafolyamatokba.
- **Optimalizált teljesítmény:** Az NVIDIA előre optimalizált következtetési motorjait, például a TensorRT-t és a TensorRT-LLM-et használja az alacsony késleltetés és a nagy átviteli sebesség biztosításához.
- **Skálázhatóság:** A NIM támogatja a Kubernetes automatikus skálázását, így hatékonyan képes kezelni a változó terhelést.
- **Biztonság és felügyelet:** A szervezetek megtarthatják az adataik és alkalmazásaik feletti ellenőrzést azáltal, hogy saját maguk üzemeltetik a NIM-mikroszolgáltatásokat a saját, általuk kezelt infrastruktúrájukon.
- **Szabványos API-k:** A NIM iparági szabványoknak megfelelő API-kat biztosít, megkönnyítve az olyan AI-alkalmazások létrehozását és integrálását, mint a csevegőrobotok, az AI-asszisztensek és más megoldások.

A NIM az NVIDIA AI Enterprise része, amelynek célja az AI-modellek telepítésének és üzemeltetésének egyszerűsítése, biztosítva, hogy azok hatékonyan fussanak az NVIDIA GPU-kon.

- Bemutató: A Phi-3.5-Vision-API meghívása az NVIDIA NIM használatával  [[Kattintson erre a hivatkozásra](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### A Phi-3/3.5 helyi futtatása
A Phi-3 vagy bármely más nyelvi modell, például a GPT-3 esetében a következtetés a kapott bemenet alapján történő válasz- vagy előrejelzés-generálás folyamatát jelenti. Amikor utasítást vagy kérdést ad meg a Phi-3-nak, az a betanított neurális hálózatával elemzi azokat a mintázatokat és kapcsolatokat, amelyeket a betanítási adatokban megtanult, majd kikövetkezteti a legvalószínűbb és legrelevánsabb választ.

**Hugging Face Transformer**
A Hugging Face Transformers egy hatékony, természetesnyelv-feldolgozásra (NLP) és egyéb gépi tanulási feladatokra tervezett könyvtár. Íme néhány fontos tudnivaló róla:

1. **Előre betanított modellek**: Több ezer előre betanított modellt kínál, amelyek különféle feladatokra használhatók, például szövegosztályozásra, névelem-felismerésre, kérdések megválaszolására, összefoglalásra, fordításra és szöveggenerálásra.

2. **Keretrendszerek közötti együttműködés**: A könyvtár több mélytanulási keretrendszert támogat, többek között a PyTorchot, a TensorFlow-t és a JAX-et. Ez lehetővé teszi, hogy az egyik keretrendszerben betanított modellt egy másikban használja.

3. **Multimodális képességek**: Az NLP mellett a Hugging Face Transformers a számítógépes látással (például képosztályozással és objektumfelismeréssel), valamint a hangfeldolgozással (például beszédfelismeréssel és hangosztályozással) kapcsolatos feladatokat is támogatja.

4. **Egyszerű használat**: A könyvtár API-kat és eszközöket kínál a modellek egyszerű letöltéséhez és finomhangolásához, így kezdők és szakértők számára egyaránt hozzáférhető.

5. **Közösség és források**: A Hugging Face élénk közösséggel, valamint kiterjedt dokumentációval, oktatóanyagokkal és útmutatókkal rendelkezik, amelyek segítik a felhasználókat az indulásban és a könyvtár lehető legjobb kihasználásában.
[hivatalos dokumentáció](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) vagy a [GitHub-tárházuk](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ez a leggyakrabban használt módszer, de GPU-s gyorsítást is igényel. Végül is az olyan esetek, mint a Vision és az MoE, sok számítást igényelnek, amelyek kvantálás nélkül nagyon lassan futnak CPU-n.


- Bemutató: A Phi-3.5-Instruct meghívása Transformer használatával [Kattintson erre a hivatkozásra](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bemutató: A Phi-3.5-Vision meghívása Transformer használatával [Kattintson erre a hivatkozásra](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bemutató: A Phi-3.5-MoE meghívása Transformer használatával [Kattintson erre a hivatkozásra](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
Az [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) egy olyan platform, amely megkönnyíti a nagy nyelvi modellek (LLM-ek) helyi, saját gépen történő futtatását. Többek között különféle modelleket támogat, például a Llama 3.1-et, a Phi 3-at, a Mistralt és a Gemma 2-t. A platform a modell súlyait, konfigurációját és adatait egyetlen csomagba foglalja, így a felhasználók könnyebben testre szabhatják és létrehozhatják saját modelljeiket. Az Ollama macOS, Linux és Windows rendszereken érhető el. Remek eszköz, ha felhőszolgáltatások igénybevétele nélkül szeretne kísérletezni LLM-ekkel vagy üzembe helyezni azokat. Az Ollama a legegyszerűbb módszer, csak futtassa a következő parancsot.


```bash

ollama run phi3.5

```

**Foundry Local**

A [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) a Microsoft offline, eszközön futó futtatókörnyezete, amellyel a Phi-hez hasonló modelleket teljes egészében saját hardverén futtathatja – Azure-előfizetés, API-kulcs vagy hálózati kapcsolat nélkül. Automatikusan kiválasztja az elérhető legjobb végrehajtási szolgáltatót (NPU, GPU vagy CPU), és OpenAI-kompatibilis végpontot tesz elérhetővé, így a meglévő `openai`/Azure AI Inference SDK-kód minimális módosításokkal használható vele. A kezdéshez tekintse meg a [Foundry Local dokumentációját](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Vagy használja közvetlenül az SDK-t Pythonban:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

Az [ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) egy többplatformos, gépi tanulást gyorsító eszköz következtetéshez és betanításhoz. Az ONNX Runtime for Generative AI (GENAI) egy hatékony eszköz, amely segít a generatív AI-modellek hatékony futtatásában különféle platformokon.

## Mi az ONNX Runtime?
Az ONNX Runtime egy nyílt forráskódú projekt, amely lehetővé teszi a gépi tanulási modellek nagy teljesítményű következtetését. Támogatja az Open Neural Network Exchange (ONNX) formátumú modelleket, amely a gépi tanulási modellek ábrázolásának szabványa. Az ONNX Runtime következtetési képessége gyorsabb felhasználói élményt és alacsonyabb költségeket tehet lehetővé, és támogatja a mélytanulási keretrendszerekből, például a PyTorchból és a TensorFlow/Kerasból származó modelleket, valamint a klasszikus gépi tanulási könyvtárakat, például a scikit-learnt, a LightGBM-et, az XGBoostot stb. Az ONNX Runtime különböző hardverekkel, illesztőprogramokkal és operációs rendszerekkel kompatibilis, és a hardveres gyorsítók használatával, valamint gráfoptimalizálásokkal és -átalakításokkal biztosít optimális teljesítményt.

## Mi a generatív AI?
A generatív AI olyan AI-rendszerekre utal, amelyek a betanításukhoz használt adatok alapján új tartalmakat, például szöveget, képeket vagy zenét tudnak létrehozni. Ilyenek például a GPT-3-hoz hasonló nyelvi modellek és a Stable Diffusionhoz hasonló képgeneráló modellek. Az ONNX Runtime for GenAI könyvtár biztosítja az ONNX-modellek generatív AI-folyamatát, amely magában foglalja az ONNX Runtime-tal végzett következtetést, a logits feldolgozását, a keresést és mintavételezést, valamint a KV-gyorsítótár kezelését.

## ONNX Runtime for GENAI
Az ONNX Runtime for GENAI kiterjeszti az ONNX Runtime képességeit a generatív AI-modellek támogatásával. Íme néhány fontos funkció:

- **Széles körű platformtámogatás:** Különböző platformokon működik, többek között Windowson, Linuxon, macOS-en, Androidon és iOS-en.
- **Modelltámogatás:** Számos népszerű generatív AI-modellt támogat, például a LLaMA-t, a GPT-Neót, a BLOOM-ot és másokat.
- **Teljesítményoptimalizálás:** Különböző hardveres gyorsítókhoz, például NVIDIA GPU-khoz és AMD GPU-khoz tartalmaz optimalizálásokat, és még sok máshoz2.
- **Egyszerű használat:** API-kat biztosít az alkalmazásokba történő egyszerű integráláshoz, lehetővé téve szövegek, képek és más tartalmak minimális kódolással történő generálását
- A felhasználók meghívhatják a magas szintű generate() metódust, vagy ciklusban futtathatják a modell egyes iterációit, egyszerre egy tokent generálva, és opcionálisan módosíthatják a generálási paramétereket a cikluson belül.
- Az ONNX Runtime támogatja a mohó/nyalábkeresést, valamint a TopP- és TopK-mintavételezést tokensorozatok generálásához, és beépített logitsfeldolgozással, például ismétlődési büntetésekkel rendelkezik. Egyéni pontozás is könnyedén hozzáadható.

## Első lépések
Az ONNX Runtime for GENAI használatának megkezdéséhez kövesse az alábbi lépéseket:

### Az ONNX Runtime telepítése:
```Python
pip install onnxruntime
```
### A Generative AI Extensions telepítése:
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
### Bemutató: A Phi-3.5-Vision meghívása az ONNX Runtime GenAI használatával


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


**Egyéb**

Az ONNX Runtime, az Ollama és a Foundry Local referenciamódszerei mellett a különböző gyártók által biztosított modellreferencia-módszerekkel kvantált modelleket is használhatunk. Ilyen például az Apple MLX keretrendszer az Apple Metal használatával, a Qualcomm QNN NPU-val, az Intel OpenVINO CPU-val/GPU-val stb. További tartalmakat is találhat a [Phi-3 Cookbookban](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## További információ

Megismertük a Phi-3/3.5 család alapjait, de az SLM-ek további megismeréséhez még több tudásra van szükségünk. A válaszokat a Phi-3 Cookbookban találhatja meg. Ha többet szeretne megtudni, látogasson el a [Phi-3 Cookbookba](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->