# Különböző LLM-ek felfedezése és összehasonlítása

[![Különböző LLM-ek felfedezése és összehasonlítása](../../../translated_images/hu/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kattints a fenti képre a lecke videójának megtekintéséhez_

Az előző leckében láttuk, hogyan változtatja meg a generatív AI a technológiai környezetet, hogyan működnek a nagy nyelvi modellek (LLM-ek) és hogyan alkalmazhatja őket egy vállalkozás – például a startupunk – a saját felhasználási eseteire és növekedésére! Ebben a fejezetben a nagy nyelvi modellek különböző típusait szeretnénk összehasonlítani és megkülönböztetni (LLM-ek) hogy megértsük az előnyeiket és hátrányaikat.

Startupunk következő lépése az LLM-ek jelenlegi kínálatának feltérképezése, valamint annak megértése, hogy mely modellek alkalmasak a felhasználási esetünkhöz.

## Bevezetés

Ez a lecke a következőkről szól:

- Az LLM-ek különböző típusai a jelenlegi kínálatban.
- Különböző modellek tesztelése, finomítása és összehasonlítása a saját felhasználási esetedhez az Azure-ban.
- LLM telepítése.

## Tanulási célok

A lecke elvégzése után képes leszel:

- A felhasználási esetedhez megfelelő modell kiválasztására.
- Megérteni, hogyan tesztelheted, finomíthatod és javíthatod a modelled teljesítményét.
- Tudni, hogyan telepítik a vállalkozások a modelleket.

## Az LLM-ek különböző típusainak megértése

Az LLM-ek architektúrájuk, tanítóadataik és felhasználási esetük alapján többféleképpen csoportosíthatók. E különbségek megértése segít startupunknak kiválasztani a megfelelő modellt az adott helyzethez, valamint megérteni, hogyan tesztelheti, finomíthatja és javíthatja annak teljesítményét.

Sokféle LLM-modell létezik; a modell kiválasztása attól függ, mire szeretnéd használni, milyen adatokkal rendelkezel, mennyit vagy hajlandó fizetni és egyéb tényezőktől.

Attól függően, hogy a modelleket szöveg, hang, videó vagy kép generálására, illetve más célra szeretnéd használni, különböző típusú modellt választhatsz.

- **Hangfelismerés és beszédfelismerés**. A Whisper-típusú modellek továbbra is hasznos, általános célú beszédfelismerő modellek, de az éles környezetben használható lehetőségek között ma már olyan újabb beszéd-szöveggé alakító modellek is vannak, mint a `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, valamint a diarizációra alkalmas változatok. A saját felhasználási esetedhez mérd fel a nyelvi lefedettséget, a diarizációt, a valós idejű támogatást, a késleltetést és a költségeket. További információ a [OpenAI beszéd-szöveggé alakítási dokumentációjában](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Képgenerálás**. A DALL-E és a Midjourney jól ismert képgenerálási lehetőségek, az OpenAI jelenlegi képalkotó API-jainak középpontjában azonban olyan GPT Image modellek állnak, mint a `gpt-image-2`, emellett a Stable Diffusion, az Imagen, a Flux és más modellcsaládok is elterjedt választások. Hasonlítsd össze a promptok követését, a szerkesztési lehetőségeket, a stílus szabályozhatóságát, a biztonsági követelményeket és a licencelést. További információ az [OpenAI képgenerálási útmutatójában](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) és a tananyag 9. fejezetében.

- **Szöveggenerálás**. A szövegmodellek között ma már megtalálhatók a legfejlettebb modellek, a következtető modellek, a kisebb, alacsony késleltetésű modellek és a nyílt súlyú modellek. A jelenlegi példák közé tartoznak az OpenAI GPT-5.x modelljei, az Anthropic Claude 4.x modelljei, a Google Gemini 3.x modelljei, a Meta Llama 4 modelljei és a Mistral modelljei. Ne csak a megjelenés dátuma vagy az ár alapján válassz; hasonlítsd össze a feladatokban nyújtott minőséget, a késleltetést, a kontextusablak méretét, az eszközhasználatot, a biztonsági viselkedést, a regionális elérhetőséget és a teljes költséget. A [Microsoft Foundry modellkatalógusa](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) jó kiindulópont az Azure-ban elérhető modellek összehasonlításához.

- **Többmodalitás**. Sok mai modell nem csupán szöveget képes feldolgozni. Egyesek kép-, hang- vagy videóbemenetet fogadnak; némelyek eszközöket is használhatnak; a specializált modellek pedig képet, hangot vagy videót is előállíthatnak. A jelenlegi OpenAI-modellek például szöveg- és képbemenetet is támogatnak; a Gemini-modellek változattól függően szöveget, kódot, képet, hangot és videót is feldolgozhatnak; a Llama 4 Scout és Maverick pedig nyílt súlyú, natívan többmodális modellek. Mielőtt munkafolyamatot építesz egy modellre, mindig ellenőrizd a modell adatlapján a támogatott bemeneti és kimeneti modalitásokat.

A modell kiválasztásával bizonyos alapvető képességeket kapsz, amelyek azonban nem feltétlenül elegendők. Gyakran vannak olyan, a vállalatra jellemző adataid, amelyeket valahogyan meg kell ismertetned az LLM-mel. Erre többféle megoldás létezik; ezekről a következő szakaszokban lesz szó.

### Alapmodellek és LLM-ek

Az alapmodell (Foundation Model) kifejezést [a Stanford kutatói alkották meg](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) és olyan AI-modellként határozták meg, amely megfelel bizonyos feltételeknek, például:

- **Felügyelet nélküli vagy önfelügyelt tanulással tanítják őket**, vagyis címkézetlen, többmodalitású adatokon tanulnak, és a tanítási folyamathoz nincs szükség emberi annotációra vagy adatcímkézésre.
- **Nagyon nagy modellek**, amelyek több milliárd paraméteren tanított, nagyon mély neurális hálózatokra épülnek.
- **Általában más modellek „alapjául” szolgálnak**, vagyis kiindulópontként szolgálhatnak további modellek létrehozásához, például finomhangolással.

![Alapmodellek és LLM-ek](../../../translated_images/hu/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

A kép forrása: [Alapmodellek és nagy nyelvi modellek – alapvető útmutató | Babar M Bhattitól | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

A különbség további tisztázásához tekintsük a ChatGPT-t történelmi példaként. A ChatGPT korai változatai a GPT-3.5-öt használták alapmodellként. Az OpenAI ezután chatspecifikus adatokat és igazítási technikákat alkalmazott, hogy egy finomhangolt változatot hozzon létre, amely jobban teljesített a társalgási helyzetekben, például chatbotok esetében. A modern AI-szolgáltatások gyakran több modellváltozat között irányítják a kéréseket, ezért a szolgáltatás neve és az alapjául szolgáló modell neve nem mindig azonos.

![Alapmodell](../../../translated_images/hu/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

A kép forrása: [2108.07258.pdf (arXiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Nyílt súlyú/és nyílt forráskódú, illetve saját tulajdonú modellek

Az LLM-ek csoportosításának egy másik módja annak alapján történik, hogy nyílt súlyúak, nyílt forráskódúak vagy saját tulajdonúak-e.

A nyílt forráskódú és nyílt súlyú modellek lehetővé teszik modellfájlok megtekintését, letöltését vagy testreszabását, de a licenceik eltérnek. Némelyik teljesen nyílt forráskódú, míg mások használati korlátozásokkal rendelkező, nyílt súlyú modellek. Hasznosak lehetnek, ha egy vállalkozásnak nagyobb ellenőrzésre van szüksége a telepítés, az adatok helye, a költségek vagy a testreszabás felett. Éles környezetben való használat előtt azonban a csapatoknak továbbra is át kell tekinteniük a licencfeltételeket, a kiszolgálás költségeit, a karbantartást, a biztonsági frissítéseket és az értékelés minőségét. Ilyen például a [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), néhány [Mistral-modell](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), valamint a következő platformon tárolt számos modell: [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

A saját tulajdonú modellek szolgáltatók tulajdonában vannak, és ők üzemeltetik őket. Ezeket a modelleket gyakran éles környezetben történő, menedzselt használatra optimalizálják, és erős támogatást, biztonsági rendszereket, eszközintegrációt és skálázhatóságot kínálhatnak. Az ügyfelek azonban általában nem vizsgálhatják meg és nem módosíthatják a modell súlyait, és át kell tekinteniük a szolgáltató adatvédelemre, megőrzésre, megfelelőségre és elfogadható használatra vonatkozó feltételeit. Ilyenek például az [OpenAI modelljei](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)és az [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Beágyazások, képgenerálás, valamint szöveg- és kódgenerálás

Az LLM-ek az általuk előállított kimenet alapján is csoportosíthatók.

A beágyazási modellek szöveget alakítanak át egy beágyazásnak nevezett numerikus formává, amely a bemeneti szöveg számszerű reprezentációja. A beágyazások megkönnyítik a gépek számára a szavak vagy mondatok közötti kapcsolatok megértését, és más modellek – például osztályozómodellek vagy a numerikus adatokon jobban teljesítő klaszterező modellek – bemeneteként használhatók. A beágyazási modelleket gyakran transzfertanuláshoz használják: ilyenkor egy modell olyan helyettesítő feladatra készül, amelyhez sok adat áll rendelkezésre, majd a modell súlyait (beágyazásait) más, későbbi feladatokhoz használják újra. Erre a kategóriára példa az [OpenAI beágyazásai](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Beágyazás](../../../translated_images/hu/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

A képgeneráló modellek képeket állítanak elő. Gyakran használják őket képszerkesztésre, képszintézisre és képek átalakítására. A képgeneráló modelleket gyakran nagy képgyűjteményeken tanítják, például a [LAION-5B-n](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst); új képek létrehozására vagy meglévő képek szerkesztésére is használhatók, például kitöltéses képszerkesztéssel, szuperfelbontással és színezéssel. Ilyenek például a [GPT Image modellek](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion modellek](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)és az Imagen modellek.

![Képgenerálás](../../../translated_images/hu/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

A szöveg- és kódgeneráló modellek szöveget vagy kódot állítanak elő. Gyakran használják őket szövegösszefoglalásra, fordításra és kérdések megválaszolására. A szöveggeneráló modelleket gyakran nagy szövegkorpuszokon tanítják, például a [BookCorpuson](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst); új szöveg előállítására vagy kérdések megválaszolására használhatók. A kódgeneráló modelleket, például a [CodeParrotot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst)gyakran nagy kódkorpuszokon, például a GitHubon található kódon tanítják, és új kód előállítására, illetve a meglévő kódban lévő hibák javítására használhatók.

![Szöveg- és kódgenerálás](../../../translated_images/hu/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder–decoder és csak decoder architektúra

Az LLM-ek különböző architektúratípusainak bemutatásához használjunk egy hasonlatot.

Képzeld el, hogy a vezetőd egy kvíz megírásával bízott meg a diákok számára. Két kollégád van: egyikük a tartalom létrehozásáért, másikuk az átnézéséért felel.

A tartalomkészítő olyan, mint a csak decoder architektúrájú modell: megnézi a témát és az addig megírt szöveget, majd a kontextus alapján folytatja a tartalom létrehozását. Kiválóan írnak érdekes és informatív tartalmat, de nem mindig ezek a legjobb választások, ha a feladat csupán információk osztályozása, visszakeresése vagy kódolása. A csak decoder architektúrájú modellek családjába tartoznak például a GPT- és Llama-modellek.

Az ellenőrző olyan, mint egy csak encoder architektúrájú modell: átnézi a kurzus anyagát és a válaszokat, észreveszi a köztük lévő kapcsolatokat, valamint megérti a kontextust, de nem alkalmas tartalom létrehozására. A BERT a csak encoder architektúrájú modellek egyik példája.

Képzeld el, hogy van valaki, aki a kvízt létrehozni és ellenőrizni is képes: ő az encoder–decoder modell. Ilyen például a BART és a T5.

### Szolgáltatás és modell

Most beszéljünk a szolgáltatás és a modell közötti különbségről. A szolgáltatás egy felhőszolgáltató által kínált termék, amely gyakran modellek, adatok és más összetevők kombinációja. A modell a szolgáltatás központi eleme, és gyakran egy alapmodell, például egy LLM.

A szolgáltatásokat gyakran éles használatra optimalizálják, és grafikus felületük révén sokszor könnyebb használni őket, mint a modelleket. A szolgáltatások azonban nem mindig ingyenesek: előfizetésre vagy fizetésre lehet szükség az igénybevételükhöz. Cserébe kihasználhatók a szolgáltatás tulajdonosának eszközei és erőforrásai, optimalizálhatók a kiadások, és egyszerűbbé válik a skálázás. Példa erre az [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), amely használatarányos díjszabást kínál, vagyis a felhasználók a szolgáltatás igénybevételének mértékével arányosan fizetnek. Az Azure OpenAI Service a modellek képességein felül vállalati szintű biztonságot és felelős AI-keretrendszert is biztosít.

A modellek a neurális hálózatok összetevői: paraméterek, súlyok, architektúra, tokenizáló és támogató konfiguráció. Egy modell helyi vagy privát környezetben történő futtatásához megfelelő hardverre, kiszolgáló infrastruktúrára, felügyeletre, valamint kompatibilis nyílt forráskódú/vagy nyílt súlyú licencre, illetve kereskedelmi licencre van szükség. Az olyan nyílt súlyú modellek, mint a Llama 4 vagy a Mistral modelljei, saját üzemeltetésbe vehetők, de ehhez továbbra is számítási kapacitás és üzemeltetési szakértelem szükséges.

## Különböző modellek tesztelése és finomítása a teljesítmény Azure-beli megértéséhez

Miután csapatunk feltérképezte az LLM-ek jelenlegi kínálatát, és azonosította a felhasználási eseteikhez megfelelő jelölteket, a következő lépés az adataikon és a munkaterhelésükön való tesztelés. Ez kísérletekkel és mérésekkel végzett, iteratív folyamat.
Az előző bekezdésekben említett modellek többsége (az OpenAI modelljei, a nyílt súlyú modellek, például a Llama 4 és a Mistral modelljei, valamint a Hugging Face modelljei) elérhető a következőn: [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), korábbi nevén Azure AI Studio/Az Azure AI Foundry egységes Azure-platform AI-alkalmazások és -ügynökök létrehozásához. Segít a fejlesztőknek a teljes életciklus kezelésében, a kísérletezéstől és értékeléstől kezdve az üzembe helyezésen, felügyeleten és irányításon át. A Microsoft Foundry modellkatalógusa lehetővé teszi a felhasználó számára, hogy:

- Megkeresse a számára érdekes alapmodellt a katalógusban, beleértve az Azure által értékesített, valamint a partner- és közösségi szolgáltatóktól származó modelleket. A felhasználók feladat, szolgáltató, licenc, telepítési lehetőség vagy név szerint szűrhetnek.

![Modellkatalógus](../../../translated_images/hu/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Áttekintse a modell adatlapját, amely részletesen ismerteti a tervezett felhasználást és a tanítóadatokat, továbbá kódmintákat és a belső értékelési könyvtár eredményeit tartalmazza.

![Modelladatlap](../../../translated_images/hu/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Összehasonlítsa az iparágban elérhető modellek és adatkészletek teljesítménymérési eredményeit, hogy megállapítsa, melyik felel meg az üzleti felhasználási esetnek; ehhez használhatja a [Modell-teljesítménymérések](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) panelt.

![Modell-teljesítménymérések](../../../translated_images/hu/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Finomhangolja a támogatott modelleket egyéni tanítóadatokon, hogy javítsa a modell teljesítményét egy adott munkaterhelésben, kihasználva a Microsoft Foundry kísérletezési és követési képességeit.

![Modell finomhangolása](../../../translated_images/hu/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Telepítse az eredeti, előtanított modellt vagy annak finomhangolt változatát egy távoli, valós idejű következtetési végpontra, menedzselt számítási kapacitás vagy kiszolgáló nélküli telepítési lehetőség használatával, hogy az alkalmazások igénybe vehessék.

![Modelltelepítés](../../../translated_images/hu/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> A katalógusban szereplő modellek közül jelenleg nem mindegyik érhető el finomhangolásra és/használatalapú üzembe helyezésre. A modell képességeiről és korlátairól a modellkártyán tájékozódhatsz.

## Az LLM-ek eredményeinek javítása

Az induló vállalkozásunk csapatával különböző LLM-eket és egy felhőplatformot vizsgáltunk meg (Microsoft Foundry) segítségével, amely lehetővé teszi, hogy összehasonlítsuk a különböző modelleket, tesztadatokon értékeljük őket, javítsuk a teljesítményüket, és következtetési végpontokon üzembe helyezzük őket.

De mikor érdemes inkább finomhangolni egy modellt, mint egy előre betanítottat használni? Vannak más módszerek is arra, hogy bizonyos feladatokban javítsuk a modell teljesítményét?

Egy vállalkozás többféle módszerrel érheti el az LLM-től elvárt eredményeket. Éles környezetben különböző típusú, eltérő mértékben betanított modellek közül választhatsz, amelyek bonyolultsága, költsége és minősége is különbözik. Íme néhány lehetséges megközelítés:

- **Prompttervezés kontextussal**. A lényeg, hogy a promptban elegendő kontextust adj meg, hogy megkapd a kívánt válaszokat.

- **Visszakereséssel kiegészített generálás (RAG)**. Az adataid például adatbázisban vagy webes végponton is lehetnek. Ahhoz, hogy ezek az adatok – vagy azok egy részhalmaza – a prompt elküldésekor rendelkezésre álljanak, lekérheted a releváns adatokat, és a felhasználó promptjához adhatod őket.

- **Finomhangolt modell**. Ebben az esetben a modellt továbbtanítod a saját adataiddal, így pontosabban és az igényeidnek megfelelőbben válaszolhat, ez azonban költséges lehet.

![LLM-ek üzembe helyezése](../../../translated_images/hu/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

A kép forrása: [Négy módszer, ahogyan a vállalatok üzembe helyezik az LLM-eket | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompttervezés kontextussal

Az előre betanított LLM-ek nagyon jól teljesítenek az általános természetesnyelv-feldolgozási feladatokban, még rövid promptokkal is, például egy kiegészítendő mondattal vagy egy kérdéssel – ezt nevezzük „zero-shot” tanulásnak.

Ha azonban a felhasználó részletes kéréssel és példákkal – vagyis kontextussal – pontosítja a kérdését, a válasz annál pontosabb lesz, és annál inkább megfelel a felhasználó elvárásainak. „One-shot” tanulásról beszélünk, ha a prompt egyetlen példát tartalmaz, és „few-shot” tanulásról, ha többet.
A kontextussal végzett prompttervezés a legköltséghatékonyabb módja a kezdésnek.

### Visszakereséssel kiegészített generálás (RAG)

Az LLM-ek korlátja, hogy válaszgeneráláskor csak azokat az adatokat tudják használni, amelyeken betanították őket. Ez azt jelenti, hogy semmit sem tudnak a betanításuk után történt eseményekről, és nem férnek hozzá a nem nyilvános információkhoz (például a vállalati adatokhoz.).
Ez a probléma RAG-gal küszöbölhető ki: ez a technika külső adatokat ad a prompthoz dokumentumrészletek formájában, figyelembe véve a prompt hosszának korlátait. Ezt vektoralapú adatbázis-eszközök támogatják, (például [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) amelyek különféle, előre meghatározott adatforrásokból keresik ki a hasznos részleteket, és hozzáadják őket a prompt kontextusához.

Ez a technika akkor különösen hasznos, ha egy vállalkozásnak nincs elegendő adata, ideje vagy erőforrása egy LLM finomhangolásához, de mégis szeretné javítani a teljesítményt egy adott feladatban, és csökkenteni a hallucinált, elavult vagy alá nem támasztott válaszok kockázatát.

### Finomhangolt modell

A finomhangolás az átviteli tanulást felhasználó folyamat, amelynek során a modellt egy további feladathoz „igazítjuk”, vagy egy konkrét probléma megoldására tesszük alkalmassá. A few-shot tanulástól és a RAG-tól eltérően ennek eredményeként új modell jön létre, frissített súlyokkal és torzításokkal. Ehhez olyan tanítópéldákra van szükség, amelyek egyetlen bemenetből állnak ((a promptból)) és a hozzá tartozó kimenetből ((a completionből).).
Ez a megközelítés akkor ajánlott, ha:

- **Kisebb, adott feladatra szabott modellek használata**. A vállalkozás egy kisebb modellt szeretne finomhangolni egy szűk feladatra, ahelyett hogy ismételten egy nagyobb, korszerű modellt promptolna; így költséghatékonyabb és gyorsabb megoldáshoz juthat.

- **A késleltetés figyelembevétele**. A késleltetés fontos egy adott felhasználási esetben, ezért nem lehet nagyon hosszú promptokat használni, vagy a modelltől megtanulandó példák száma nem fér bele a prompt hosszkorlátjába.

- **Stabil viselkedés kialakítása**. A vállalkozásnak sok jó minőségű példája van, és azt szeretné, hogy a modell következetesen kövessen egy feladatmintát, kimeneti formátumot, hangnemet vagy szakterületi stílust. Ha a fő problémát a gyakran változó, friss tények vagy bizalmas ismeretek jelentik, finomhangolás helyett használj RAG-ot.

### Betanított modell

Egy LLM nulláról történő betanítása kétségkívül a legnehezebb és legösszetettebb megközelítés: hatalmas mennyiségű adatot, képzett szakembereket és megfelelő számítási kapacitást igényel. Ezt a lehetőséget csak akkor érdemes megfontolni, ha a vállalkozásnak egy szakterület-specifikus felhasználási esete és nagy mennyiségű, az adott szakterülethez kapcsolódó adata van.

## Ellenőrizd a tudásodat

Milyen módszerrel javíthatók az LLM által generált válaszok?

1. Prompttervezés kontextussal
1. RAG
1. Finomhangolt modell

A: Mindhárom segíthet. A gyors javulás érdekében kezdd a prompttervezéssel és a kontextus megadásával, a friss tényekhez vagy bizalmas üzleti adatokhoz pedig használj RAG-ot. Akkor válaszd a finomhangolást, ha elegendő jó minőségű példával rendelkezel, és azt szeretnéd, hogy a modell következetesen kövessen egy feladatot, formátumot, hangnemet vagy szakterületi mintát.

## 🚀 Kihívás

Olvass többet arról, hogyan használhatod a [RAG-ot](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) a vállalkozásodban.

## Remek munka, folytasd a tanulást

A lecke elvégzése után nézd meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítsd a generatív MI-vel kapcsolatos tudásodat!

Lépj tovább a 3. leckére, ahol megnézzük, hogyan lehet [felelősen építeni generatív MI-megoldásokat](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->