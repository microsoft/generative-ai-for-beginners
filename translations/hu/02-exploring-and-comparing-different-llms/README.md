# Különböző LLM-ek felfedezése és összehasonlítása

[![Különböző LLM-ek felfedezése és összehasonlítása](../../../translated_images/hu/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kattints a fenti képre a lecke videójának megtekintéséhez_

Az előző leckében láttuk, hogyan változtatja meg a generatív mesterséges intelligencia a technológiai környezetet, hogyan működnek a nagy nyelvi modellek (LLM-ek), és hogyan alkalmazhatja őket egy vállalkozás – például a startupunk – a saját felhasználási eseteire, és hogyan növekedhet! Ebben a fejezetben a nagy nyelvi modellek (LLM-ek) különböző típusait hasonlítjuk össze, hogy megértsük az előnyeiket és hátrányaikat.

Startupunk következő lépése az LLM-ek jelenlegi kínálatának feltérképezése és annak megértése, hogy mely modellek alkalmasak a felhasználási esetünkre.

## Bevezetés

Ez a lecke a következő témákat tárgyalja:

- Az LLM-ek különböző típusai a jelenlegi kínálatban.
- Különböző modellek tesztelése, finomítása és összehasonlítása az Azure-ban a felhasználási esetedhez.
- LLM üzembe helyezése.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Kiválasztani a felhasználási esetedhez megfelelő modellt.
- Megérteni, hogyan tesztelheted, finomíthatod és javíthatod a modelled teljesítményét.
- Tudni, hogyan helyezik üzembe a vállalkozások a modelleket.

## Az LLM-ek különböző típusainak megismerése

Az LLM-ek architektúrájuk, betanítási adataik és felhasználási esetük alapján többféleképpen csoportosíthatók. E különbségek megértése segít startupunknak kiválasztani a forgatókönyvhöz megfelelő modellt, és megérteni, hogyan tesztelheti, finomíthatja és javíthatja annak teljesítményét.

Sokféle LLM-modell létezik; a modell kiválasztása attól függ, mire szeretnéd használni, milyen adataid vannak, mennyit vagy hajlandó fizetni, és még sok mástól.

Attól függően, hogy a modelleket szöveg-, hang-, videó- vagy képgenerálásra és hasonló feladatokra szeretnéd használni, más-más modelltípust választhatsz.

- **Hang- és beszédfelismerés**. A Whisper-típusú modellek továbbra is hasznos, általános célú beszédfelismerő modellek, de éles környezetben ma már újabb beszédfelismerő modellek is szóba jöhetnek, például a `gpt-4o-transcribe`, a `gpt-4o-mini-transcribe` és a diarizációs változatok. A forgatókönyvedhez mérlegeld a nyelvek támogatását, a diarizációt, a valós idejű működést, a késleltetést és a költségeket. További információ az [OpenAI beszéd-szöveg dokumentációjában](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Képgenerálás**. A DALL-E és a Midjourney jól ismert képgenerálási lehetőségek, az OpenAI jelenlegi képi API-jainak középpontjában azonban a GPT Image modellek állnak, például a `gpt-image-2`, miközben a Stable Diffusion, az Imagen, a Flux és más modellcsaládok is gyakran választott megoldások. Hasonlítsd össze a promptok követését, a szerkesztési lehetőségeket, a stílus szabályozását, a biztonsági követelményeket és a licencelést. További információ az [OpenAI képgenerálási útmutatójában](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) és a tananyag 9. fejezetében.

- **Szöveg generálása**. A szöveges modellek között ma már megtalálhatók a legfejlettebb modellek, a következtetési modellek, a kisebb, alacsony késleltetésű modellek és a nyílt súlyú modellek. A jelenlegi példák közé tartoznak az OpenAI GPT-5.x modelljei, az Anthropic Claude 4.x modelljei, a Google Gemini 3.x modelljei, a Meta Llama 4 modelljei és a Mistral modelljei. Ne csak a megjelenés dátuma vagy az ár alapján válassz; hasonlítsd össze a feladatok minőségét, a késleltetést, a kontextusablakot, az eszközhasználatot, a biztonsági viselkedést, a regionális elérhetőséget és a teljes költséget. Az [Microsoft Foundry modellkatalógusa](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) jó kiindulópont az Azure-ban elérhető modellek összehasonlításához.

- **Többmodalitás**. Számos jelenlegi modell a szövegen kívül más típusú adatot is képes feldolgozni. Egyes modellek képi, hang- vagy videóbemenetet fogadnak; egyesek eszközöket tudnak meghívni; a specializált modellek pedig képeket, hangot vagy videót is képesek létrehozni. Például a jelenlegi OpenAI-modellek szöveges és képi bemenetet támogatnak, a Gemini-modellek a változattól függően szöveges, kód-, képi, hang- és videóbemenetet is támogathatnak, a Llama 4 Scout és Maverick pedig nyílt súlyú, natívan multimodális modellek. Mielőtt munkafolyamatot építenél egy modell köré, mindig ellenőrizd a modellkártyán, hogy milyen bemeneti és kimeneti modalitásokat támogat.

Egy modell kiválasztásával bizonyos alapvető képességeket kapsz, de ezek nem feltétlenül elegendőek. Gyakran szükség van arra, hogy valahogyan megismertesd az LLM-mel a vállalatodra jellemző adatokat. Erre többféle megközelítés is létezik; erről a következő szakaszokban lesz szó.

### Alapmodellek és LLM-ek

Az Alapmodell kifejezést [a Stanford kutatói alkották meg](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst), és olyan mesterségesintelligencia-modellként határozták meg, amely megfelel bizonyos kritériumoknak, például:

- **Felügyelet nélküli vagy önfelügyelt tanulással tanítják őket**, vagyis címkézetlen, multimodális adatokon tanulnak, és a betanítási folyamathoz nincs szükség emberi adatannotálásra vagy -címkézésre.
- **Nagyon nagy modellek**, amelyek több milliárd paraméteren betanított, nagyon mély neurális hálózatokra épülnek.
- **Általában más modellek „alapjául” szolgálnak**, vagyis kiindulási pontként használhatók olyan további modellek létrehozásához, amelyek finomhangolással építhetők rájuk.

![Alapmodellek és LLM-ek](../../../translated_images/hu/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Kép forrása: [Essential Guide to Foundation Models and Large Language Models | Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

A különbség további tisztázásához tekintsük történelmi példaként a ChatGPT-t. A ChatGPT korai változatai a GPT-3.5-öt használták alapmodellként. Az OpenAI ezután csevegésre specializált adatok és igazítási technikák segítségével hangolta tovább a modellt, hogy az jobban teljesítsen társalgási helyzetekben, például chatbotokban. A modern MI-szolgáltatások gyakran több modellváltozat között választanak, ezért a szolgáltatás neve és az alapjául szolgáló modell neve nem mindig azonos.

![Alapmodell](../../../translated_images/hu/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Kép forrása: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Nyílt súlyú/nyílt forráskódú és védett modellek

Az LLM-ek csoportosításának másik módja annak megvizsgálása, hogy nyílt súlyú, nyílt forráskódú vagy védett modellekről van-e szó.

A nyílt forráskódú és a nyílt súlyú modellek modellfájljai megtekinthetők, letölthetők vagy testreszabhatók, de a licenceik eltérnek. Egyesek teljes mértékben nyílt forráskódúak, mások pedig használati korlátozásokkal rendelkező nyílt súlyú modellek. Hasznosak lehetnek, ha egy vállalkozásnak nagyobb szabályozási lehetőségre van szüksége az üzembe helyezés, az adatok helye, a költségek vagy a testreszabás terén. Éles környezetben való használat előtt azonban a csapatoknak át kell tekinteniük a licencfeltételeket, a kiszolgálás költségeit, a karbantartást, a biztonsági frissítéseket és az értékelés minőségét. Ilyen például a [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), néhány [Mistral-modell](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) és a [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst) számos modellje.

A védett modellek egy szolgáltató tulajdonában vannak, és az üzemeltetésüket is az végzi. Ezeket a modelleket gyakran éles környezetben történő, felügyelt használatra optimalizálják, és erős támogatást, biztonsági rendszereket, eszközintegrációt és skálázhatóságot kínálhatnak. Az ügyfelek azonban általában nem tekinthetik meg és nem módosíthatják a modell súlyait, valamint át kell tekinteniük a szolgáltató adatvédelemre, adatmegőrzésre, megfelelőségre és elfogadható használatra vonatkozó feltételeit. Ilyenek például az [OpenAI modelljei](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), a [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) és az [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Beágyazások, képgenerálás, valamint szöveg- és kódgenerálás

Az LLM-ek a létrehozott kimenet alapján is csoportosíthatók.

A beágyazási modellek szöveget alakítanak át egy beágyazásnak nevezett numerikus formává, amely a bemeneti szöveg számokkal kifejezett reprezentációja. A beágyazások megkönnyítik a gépek számára a szavak vagy mondatok közötti kapcsolatok megértését, és más modellek bemeneteként is felhasználhatók, például osztályozó- vagy klaszterező modellekben, amelyek numerikus adatokon jobban teljesítenek. A beágyazási modelleket gyakran transzfertanulásra használják: ilyenkor egy modell egy olyan helyettesítő feladatra készül, amelyhez rengeteg adat áll rendelkezésre, majd a modell súlyait (a beágyazásokat) más, későbbi feladatokhoz használják újra. E kategória egyik példája az [OpenAI beágyazási modelljei](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Beágyazás](../../../translated_images/hu/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

A képgeneráló modellek képeket hoznak létre. Ezeket a modelleket gyakran képszerkesztésre, képszintézisre és képátalakításra használják. A képgeneráló modelleket gyakran képekből álló nagy adathalmazokon, például a [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst) adathalmazon tanítják be, és új képek létrehozására vagy meglévő képek szerkesztésére használhatók kitöltési, szuperfelbontási és színezési technikákkal. Ilyenek például a [GPT Image modellek](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), a [Stable Diffusion modellek](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) és az Imagen-modellek.

![Képgenerálás](../../../translated_images/hu/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

A szöveg- és kódgeneráló modellek szöveget vagy kódot hoznak létre. Ezeket a modelleket gyakran szövegösszefoglalásra, fordításra és kérdések megválaszolására használják. A szöveggeneráló modelleket gyakran nagy szöveges adathalmazokon, például a [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst) adathalmazon tanítják be, és új szövegek létrehozására vagy kérdések megválaszolására használhatók. A kódgeneráló modelleket, például a [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst) modellt, gyakran nagy kód-adathalmazokon, például a GitHub tartalmán tanítják be, és új kód létrehozására vagy meglévő kódban található hibák javítására használhatják.

![Szöveg- és kódgenerálás](../../../translated_images/hu/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Kódoló-dekódoló és csak dekódoló architektúrák

Az LLM-ek különböző architektúratípusainak bemutatásához használjunk egy hasonlatot.

Képzeld el, hogy a vezetőd azt a feladatot adta neked, hogy állíts össze egy kvízt a diákoknak. Két kollégád van; az egyik a tartalom létrehozásáért, a másik annak ellenőrzéséért felel.

A tartalomkészítő a csak dekódoló modellhez hasonlít: megnézi a témát, áttekinti, amit már leírtál, majd a kontextus alapján folytatja a tartalom létrehozását. Nagyon jók az érdekes és informatív tartalmak megírásában, de nem mindig ők a legjobb választás, ha a feladat csupán az információk osztályozása, visszakeresése vagy kódolása. A csak dekódoló modellek családjainak példái a GPT- és Llama-modellek.

Az ellenőr a csak kódoló modellhez hasonlít: átnézi az elkészült tananyagot és a válaszokat, észreveszi a köztük lévő kapcsolatokat, és megérti a kontextust, de nem alkalmas tartalom létrehozására. A csak kódoló modellek egyik példája a BERT.

Képzeld el, hogy van valaki, aki a kvízt létrehozni és ellenőrizni is képes; ez egy kódoló-dekódoló modell. Ilyen például a BART és a T5.

### Szolgáltatás és modell

Most beszéljünk a szolgáltatás és a modell közötti különbségről. A szolgáltatás egy felhőszolgáltató által kínált termék, amely gyakran modellek, adatok és egyéb összetevők kombinációja. A modell a szolgáltatás központi eleme, és gyakran egy alapmodell, például egy LLM.

A szolgáltatásokat gyakran éles környezetben történő használatra optimalizálják, és grafikus felületük révén sokszor könnyebben használhatók, mint a modellek. A szolgáltatások azonban nem mindig ingyenesek, és előfizetésre vagy fizetésre lehet szükség a használatukhoz. Cserébe igénybe vehetjük a szolgáltatás tulajdonosának berendezéseit és erőforrásait, optimalizálhatjuk a költségeket, és egyszerűen skálázhatunk. Szolgáltatás például az [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), amely használatarányos díjszabást kínál, vagyis a felhasználók a szolgáltatás használatának mértékével arányosan fizetnek. Az Azure OpenAI Service a modellek képességein felül vállalati szintű biztonságot és felelős MI-keretrendszert is kínál.

A modellek neurális hálózati elemekből állnak: paraméterekből, súlyokból, architektúrából, tokenizálóból és támogató konfigurációból. Egy modell helyi vagy privát környezetben történő futtatásához megfelelő hardverre, kiszolgáló infrastruktúrára, felügyeletre, valamint kompatibilis nyílt forráskódú/nyílt súlyú vagy kereskedelmi licencre van szükség. Az olyan nyílt súlyú modellek, mint a Llama 4 vagy a Mistral modelljei, saját üzemeltetésben is futtathatók, de ehhez továbbra is jelentős számítási kapacitásra és üzemeltetési szakértelemre van szükség.

## Különböző modellek tesztelése és finomítása a teljesítmény Azure-ban történő megismeréséhez

Miután csapatunk feltérképezte az LLM-ek jelenlegi kínálatát, és azonosított néhány megfelelő jelöltet a különböző forgatókönyveihez, a következő lépés az adatokon és a munkaterhelésen történő tesztelés. Ez kísérletekkel és mérésekkel végzett, iteratív folyamat.
Az előző bekezdésekben említett modellek többsége (az OpenAI-modelljei, az olyan nyílt súlyú modellek, mint a Llama 4 és a Mistral, valamint a Hugging Face modelljei) elérhető a [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst) kínálatában.

A [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), korábban Azure AI Studio/Azure AI Foundry, egy egységes Azure-platform MI-alkalmazások és -ügynökök létrehozására. Segítségével a fejlesztők a kísérletezéstől és az értékeléstől az üzembe helyezésen, a felügyeleten és az irányításon át kezelhetik az életciklust. A Microsoft Foundry modellkatalógusában a felhasználók a következőkre képesek:

- Megkereshetik a katalógusban a kívánt alapmodellt, beleértve az Azure által értékesített, valamint a partnerek és közösségi szolgáltatók modelljeit is. A felhasználók feladat, szolgáltató, licenc, üzembe helyezési lehetőség vagy név alapján szűrhetnek.

![Modellkatalógus](../../../translated_images/hu/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Áttekinthetik a modellkártyát, amely részletes leírást tartalmaz a tervezett felhasználásról és a betanítási adatokról, valamint kódmintákat és a belső értékelési könyvtár eredményeit.

![Modellkártya](../../../translated_images/hu/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Összehasonlíthatják az iparágban elérhető modellek és adathalmazok teljesítményét, hogy felmérjék, melyik felel meg az üzleti forgatókönyvnek, a [Modell-benchmarkok](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) panel segítségével.

![Modell-benchmarkok](../../../translated_images/hu/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- A Microsoft Foundry kísérletezési és nyomon követési képességeit kihasználva egyéni betanítási adatokon finomhangolhatják a támogatott modelleket, hogy javítsák azok teljesítményét egy adott munkaterhelés esetén.

![Modell finomhangolása](../../../translated_images/hu/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Az eredeti, előre betanított modellt vagy annak finomhangolt változatát távoli, valós idejű következtetési végpontra helyezhetik üzembe, felügyelt számítási kapacitás vagy kiszolgáló nélküli üzembe helyezési lehetőségek használatával, így az alkalmazások felhasználhatják a modellt.

![Modell üzembe helyezése](../../../translated_images/hu/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> A katalógusban szereplő modellek közül jelenleg nem mindegyik érhető el finomhangoláshoz és/vagy használatalapú telepítéshez. A modell képességeiről és korlátairól a modellkártyán tájékozódhat.

## Az LLM-ek eredményeinek javítása

Startupunk csapatával különböző LLM-típusokat és egy felhőplatformot (Microsoft Foundry) vizsgáltunk meg, amely lehetővé teszi számunkra a különböző modellek összehasonlítását, tesztadatokon történő értékelését, teljesítményük javítását, valamint következtetési végpontokon való üzembe helyezését.

De mikor érdemes finomhangolni egy modellt egy előre betanított modell használata helyett? Vannak más módszerek is arra, hogy javítsuk a modell teljesítményét adott feladatok esetén?

Egy vállalkozás többféle módszerrel érheti el az LLM-től elvárt eredményeket. Egy LLM éles környezetben történő üzembe helyezésekor különböző típusú, eltérő mértékben betanított modellek közül választhat, amelyek összetettség, költség és minőség tekintetében is különböznek. Íme néhány lehetséges megközelítés:

- **Prompttervezés kontextussal**. Az a cél, hogy elegendő kontextust adjunk meg a promptban, így biztosítva, hogy a szükséges válaszokat kapjuk.

- **Visszakereséssel kiegészített generálás (RAG)**. Az adatok például adatbázisban vagy webes végponton is megtalálhatók. Ahhoz, hogy ezek az adatok vagy azok egy része bekerüljön a promptba, lekérhetjük a releváns adatokat, és hozzáadhatjuk őket a felhasználó promptjához.

- **Finomhangolt modell**. Ebben az esetben a modellt tovább tanítjuk a saját adatainkon, így pontosabban és a szükségleteinkre jobban reagálva működik, ez azonban költséges lehet.

![LLM-ek üzembe helyezése](../../../translated_images/hu/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Kép forrása: [Négy módszer, ahogyan a vállalatok üzembe helyezik az LLM-eket | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompttervezés kontextussal

Az előre betanított LLM-ek nagyon jól teljesítenek az általános természetes nyelvi feladatokban, még akkor is, ha rövid prompttal hívjuk meg őket, például egy befejezendő mondattal vagy egy kérdéssel – ezt nevezzük „zero-shot” tanulásnak.

Minél jobban körülhatárolja azonban a felhasználó a lekérdezést részletes kéréssel és példákkal – vagyis kontextussal –, annál pontosabb és a felhasználó elvárásaihoz közelebb álló lesz a válasz. Ebben az esetben „one-shot” tanulásról beszélünk, ha a prompt csak egy példát tartalmaz, és „few-shot” tanulásról, ha több példát tartalmaz.
A kontextussal végzett prompttervezés a legköltséghatékonyabb kiindulási megközelítés.

### Visszakereséssel kiegészített generálás (RAG)

Az LLM-ek korlátja, hogy a válaszok létrehozásához csak azokat az adatokat tudják felhasználni, amelyeket a betanításuk során használtak. Ez azt jelenti, hogy nem tudnak semmit a betanítási folyamatuk után történt eseményekről, és nem férnek hozzá a nem nyilvános információkhoz (például a vállalati adatokhoz).
Ezt a problémát a RAG segítségével lehet megoldani. Ez a technika külső adatokat – dokumentumdarabok formájában – ad a prompthoz, figyelembe véve a prompt hosszának korlátait. Ezt vektoradatbázis-eszközök támogatják (például az [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), amelyek különféle, előre meghatározott adatforrásokból lekérik a hasznos részleteket, és hozzáadják őket a prompt kontextusához.

Ez a technika nagyon hasznos, ha egy vállalkozásnak nincs elegendő adata, ideje vagy erőforrása egy LLM finomhangolásához, de mégis szeretné javítani a teljesítményt egy adott feladat esetében, és csökkenteni a hallucinált, elavult vagy nem alátámasztott válaszok kockázatát.

### Finomhangolt modell

A finomhangolás egy olyan folyamat, amely transzfertanulással „adaptálja” a modellt egy későbbi feladathoz vagy egy konkrét probléma megoldásához. A few-shot tanulástól és a RAG-tól eltérően ennek eredményeként egy új modell jön létre frissített súlyokkal és torzításokkal. Ehhez olyan tanítópéldákra van szükség, amelyek egyetlen bemenetből (a promptból) és az ahhoz tartozó kimenetből (a kiegészítésből) állnak.
Ezt a megközelítést érdemes választani, ha:

- **Kisebb, feladatspecifikus modellek használata**. Egy vállalkozás egy szűk feladatra szeretne finomhangolni egy kisebb modellt ahelyett, hogy ismételten egy nagyobb, élvonalbeli modellt használna, így költséghatékonyabb és gyorsabb megoldást kapva.

- **A késleltetés figyelembevétele**. Egy adott felhasználási esetben fontos a késleltetés, ezért nem lehet nagyon hosszú promptokat használni, vagy a modelltől megtanulandó példák száma nem fér bele a prompt hosszának korlátjába.

- **Stabil viselkedés kialakítása**. Egy vállalkozásnak sok jó minőségű példája van, és azt szeretné, hogy a modell következetesen kövessen egy feladatmintát, kimeneti formátumot, hangnemet vagy szakterület-specifikus stílust. Ha a fő probléma az, hogy az új tények vagy a gyakran változó bizalmas ismeretek naprakészek legyenek, finomhangolás helyett használjon RAG-ot.

### Betanított modell

Egy LLM nulláról történő betanítása kétségtelenül a legnehezebb és legösszetettebb megközelítés, amely óriási mennyiségű adatot, képzett szakembereket és megfelelő számítási kapacitást igényel. Ezt a lehetőséget csak olyan esetben érdemes megfontolni, amikor a vállalkozásnak szakterület-specifikus felhasználási esete és nagy mennyiségű, az adott területre vonatkozó adata van.

## Tudásellenőrzés

Mi lehet jó megközelítés az LLM-ek által generált kiegészítések eredményének javítására?

1. Prompttervezés kontextussal
1. RAG
1. Finomhangolt modell

V: Mindhárom segíthet. A gyors fejlesztésekhez kezdje prompttervezéssel és kontextussal, és használjon RAG-ot, amikor a modellnek naprakész tényekre vagy bizalmas vállalati adatokra van szüksége. Akkor válassza a finomhangolást, ha elegendő jó minőségű példával rendelkezik, és azt szeretné, hogy a modell következetesen kövessen egy feladatot, formátumot, hangnemet vagy szakterület-specifikus mintát.

## 🚀 Kihívás

Olvasson tovább arról, hogyan [használhat RAG-ot](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) a vállalkozásában.

## Nagyszerű munka, folytassa a tanulást

A lecke befejezése után tekintse meg a [Generatív AI tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), és mélyítse tovább generatív AI-ismereteit!

Lépjen tovább a 3. leckére, ahol megnézzük, hogyan [építhet felelősségteljesen generatív AI-val](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->