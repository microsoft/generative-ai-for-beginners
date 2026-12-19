# Alacsony kódolású MI-alkalmazások készítése

[![Alacsony kódolású MI-alkalmazások készítése](../../../translated_images/hu/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

## Bevezetés

Most, hogy megtanultuk, hogyan készíthetünk képeket generáló alkalmazásokat, beszéljünk az alacsony kódolású fejlesztésről. A generatív MI számos különböző területen használható, többek között az alacsony kódolású fejlesztésben is, de mit jelent ez, és hogyan adhatunk hozzá MI-t?

Az alkalmazások és megoldások készítése a hagyományos fejlesztők és a fejlesztői tapasztalattal nem rendelkezők számára is könnyebbé vált az alacsony kódolású fejlesztési platformok használatával. Ezek a platformok lehetővé teszik, hogy kevés vagy akár semennyi kód megírása nélkül készítsen alkalmazásokat és megoldásokat. Ezt egy vizuális fejlesztői környezet biztosításával érik el, amelyben az összetevők húzással és ejtéssel helyezhetők el az alkalmazások és megoldások létrehozásához. Így gyorsabban, kevesebb erőforrással készíthet alkalmazásokat és megoldásokat. Ebben a leckében részletesen bemutatjuk az alacsony kódolású fejlesztés használatát, valamint azt, hogyan fejleszthető tovább MI-vel a Power Platform használatával.

A Power Platform lehetőséget kínál a szervezeteknek arra, hogy intuitív, alacsony kódolású vagy kódolást nem igénylő környezetben saját megoldások létrehozására ösztönözzék csapataikat. Ez a környezet leegyszerűsíti a megoldáskészítés folyamatát. A Power Platformmal megoldások hónapok vagy évek helyett napok vagy hetek alatt készíthetők el. A Power Platform öt fő termékből áll: Power Apps, Power Automate, Power BI, Power Pages és Copilot Studio.

A lecke témái:

- Bevezetés a generatív MI Power Platformban való használatába
- Bevezetés a Copilot használatába
- Alkalmazások és folyamatok készítése generatív MI-vel a Power Platformban
- A Power Platform MI-modelljeinek megismerése az AI Builderrel
- Intelligens ügynökök készítése a Microsoft Copilot Studio használatával

## Tanulási célok

A lecke végére képes lesz a következőkre:

- Megérteni, hogyan működik a Copilot a Power Platformban.

- Diákfeladat-követő alkalmazás készítése az oktatási startupunk számára.

- Számlafeldolgozási folyamat készítése, amely MI segítségével nyeri ki az adatokat a számlákból.

- A GPT MI-modellel történő szövegalkotás bevált gyakorlatainak alkalmazása.

- Megérteni, mi a Microsoft Copilot Studio, és hogyan készíthetők vele intelligens ügynökök.

A leckében a következő eszközöket és technológiákat fogja használni:

- **Power Apps**, a diákfeladat-követő alkalmazáshoz, amely alacsony kódolású fejlesztési környezetet biztosít az adatok nyomon követésére, kezelésére és az azokkal való interakcióra szolgáló alkalmazások készítéséhez.

- **Dataverse**, a diákfeladat-követő alkalmazás adatainak tárolására; a Dataverse alacsony kódolású adatplatformot biztosít az alkalmazás adatainak tárolásához.

- **Power Automate**, a számlafeldolgozási folyamathoz, amelyben alacsony kódolású fejlesztési környezet áll rendelkezésére a számlafeldolgozás automatizálására szolgáló munkafolyamatok létrehozásához.

- **AI Builder**, a számlafeldolgozó MI-modellhez, amelyben előre összeállított MI-modellekkel dolgozhatja fel startupunk számláit.

## Generatív MI a Power Platformban

A generatív MI-vel támogatott alacsony kódolású fejlesztés és alkalmazáskészítés a Power Platform egyik kiemelt területe. A cél az, hogy mindenki MI-alapú alkalmazásokat, webhelyeket és irányítópultokat készíthessen, valamint folyamatokat automatizálhasson MI-vel, _adattudományi szakértelem nélkül_. Ezt a célt úgy érjük el, hogy a generatív MI-t Copilot és AI Builder formájában integráljuk a Power Platform alacsony kódolású fejlesztési élményébe.

### Hogyan működik ez?

A Copilot egy MI-asszisztens, amellyel természetes nyelven, beszélgetéses lépések sorozatában megadott követelmények alapján készíthet Power Platform-megoldásokat. Például megkérheti az MI-asszisztenst, hogy adja meg, milyen mezőket használjon az alkalmazás, mire az létrehozza az alkalmazást és a hozzá tartozó adatmodellt is; de azt is megadhatja, hogyan állítson be egy folyamatot a Power Automate-ben.

A Copilot által vezérelt funkciókat alkalmazása képernyőin is használhatja, hogy a felhasználók beszélgetéses interakciókon keresztül tárhassanak fel betekintéseket.

Az AI Builder a Power Platformban elérhető, alacsony kódolású MI-képesség, amely MI-modellek használatával segít automatizálni a folyamatokat és előre jelezni az eredményeket. Az AI Builderrel MI-t vihet az alkalmazásaiba és folyamataiba, amelyek a Dataverse-ben vagy különféle felhőalapú adatforrásokban, például a SharePointban, a OneDrive-ban vagy az Azure-ban tárolt adatokhoz csatlakoznak.

A Copilot a Power Platform összes termékében elérhető: Power Apps, Power Automate, Power BI, Power Pages és Copilot Studio (korábbi nevén Power Virtual Agents). Az AI Builder a Power Appsben és a Power Automate-ben érhető el. Ebben a leckében arra összpontosítunk, hogyan használható a Copilot és az AI Builder a Power Appsben és a Power Automate-ben egy megoldás létrehozására oktatási startupunk számára.

### Copilot a Power Appsben

A Power Platform részeként a Power Apps alacsony kódolású fejlesztési környezetet biztosít az adatok nyomon követésére, kezelésére és az azokkal való interakcióra szolgáló alkalmazások készítéséhez. Alkalmazásfejlesztési szolgáltatások együttese, amely méretezhető adatplatformmal rendelkezik, és lehetővé teszi a felhőszolgáltatásokhoz, valamint a helyszíni adatokhoz való csatlakozást. A Power Apps segítségével böngészőben, táblagépen és telefonon futó, munkatársakkal megosztható alkalmazásokat készíthet. A Power Apps egyszerű felületével megkönnyíti az alkalmazásfejlesztés elsajátítását, így minden üzleti felhasználó és profi fejlesztő egyaránt készíthet egyéni alkalmazásokat. A Copilot a generatív MI-vel továbbfejleszti az alkalmazásfejlesztési élményt.

A Power Apps Copilot MI-asszisztens funkciójával leírhatja, milyen alkalmazásra van szüksége, és milyen információkat szeretne az alkalmazással nyomon követni, gyűjteni vagy megjeleníteni. A Copilot ezután a leírása alapján reszponzív vászonalapú alkalmazást hoz létre. Ezután igényeihez igazíthatja az alkalmazást. Az MI-alapú Copilot létrehoz és javasol egy Dataverse-táblát is, amely az Ön által nyomon követni kívánt adatok tárolásához szükséges mezőket és néhány mintarekordot tartalmazza. A lecke későbbi részében megismerkedünk a Dataverse-szel és annak Power Appsben való használatával. Ezután a Copilot MI-asszisztensének beszélgetéses lépéseivel igényeihez igazíthatja a táblát. Ez a funkció közvetlenül a Power Apps kezdőképernyőjéről érhető el.

### Copilot a Power Automate-ben

A Power Platform részeként a Power Automate lehetővé teszi a felhasználóknak, hogy automatizált munkafolyamatokat hozzanak létre alkalmazások és szolgáltatások között. Segít automatizálni az ismétlődő üzleti folyamatokat, például a kommunikációt, az adatgyűjtést és a jóváhagyási döntéseket. Egyszerű felületén bármilyen technikai felkészültségű felhasználó (a kezdőktől a tapasztalt fejlesztőkig) automatizálhatja a munkafeladatokat. A Copilot a generatív MI-vel a munkafolyamat-fejlesztési élményt is továbbfejleszti.

A Power Automate Copilot MI-asszisztens funkciójával leírhatja, milyen folyamatra van szüksége, és milyen műveleteket szeretne végrehajtatni vele. A Copilot ezután a leírása alapján létrehoz egy folyamatot. Ezt igényeihez igazíthatja. Az MI-alapú Copilot az automatizálni kívánt feladat végrehajtásához szükséges műveleteket is létrehozza és javasolja. A lecke későbbi részében megismerkedünk a folyamatokkal és azok Power Automate-ben való használatával. Ezután a Copilot MI-asszisztensének beszélgetéses lépéseivel igényeihez igazíthatja a műveleteket. Ez a funkció közvetlenül a Power Automate kezdőképernyőjéről érhető el.

## Intelligens ügynökök készítése a Microsoft Copilot Studio használatával

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (korábbi nevén Power Virtual Agents) a Power Platform alacsony kódolású eszköze, amellyel **MI-ügynökök** — beszélgető Copilotok, amelyek válaszolnak a kérdésekre, műveleteket hajtanak végre, és automatizálják a felhasználók nevében végzett feladatokat. A Power Platform többi részéhez hasonlóan ezeket az ügynököket is vizuális, természetes nyelvre épülő környezetben készítheti el: leírja, mit szeretne, hogy az ügynök tegyen, a Copilot Studio pedig segít összeállítani az utasításait, tudásanyagát és műveleteit.

Oktatási startupunk számára készíthetne például egy ügynököt, amely válaszol a diákok kurzusokkal kapcsolatos kérdéseire, ellenőrzi a feladatok határidejét, sőt e-mailt is küld az oktatónak — mindezt kódírás nélkül.

Íme néhány a Copilot Studio legújabb, hatékony képességei közül:

- **Generatív válaszok az Ön tudásanyagából**. Ahelyett, hogy minden beszélgetést kézzel hozna létre, csatlakoztathat **tudásforrásokat** — nyilvános webhelyeket, SharePointot, OneDrive-ot, Dataverse-t, feltöltött fájlokat vagy összekötőkön keresztül elérhető vállalati adatokat —, az ügynök pedig ezek alapján megalapozott válaszokat generál.

- **Generatív vezénylés**. A merev kiváltó kifejezésekre való támaszkodás helyett az ügynök MI-t használ a kérések megértésére, majd dinamikusan eldönti, mely tudásanyagokat, témákat és műveleteket kombinálja a feladat teljesítéséhez, akár több lépést is összefűzve.

- **Műveletek és összekötők**. Az ügynökök *műveleteket is végre tudnak hajtani* nem csupán csevegnek. Az ügynöknek az 1500-nál is több előre összeállított Power Platform-összekötővel, Power Automate-folyamatokkal, egyéni REST API-kkal, promptokkal vagy **Model Context Protocol ((MCP-))** kiszolgálókkal támogatott műveleteket adhat.

- **Autonóm ügynökök**. Az ügynökök nem korlátozódnak a csevegőablakban adott válaszokra. Létrehozhat **autonóm ügynököket** is, amelyeket események — például egy új e-mail, egy új Dataverse-rekord vagy egy fájl feltöltése — aktiválnak, majd a háttérben végrehajtják a feladatot.

- **Többügynökös vezénylés**. Az ügynökök más ügynököket is meghívhatnak. Egy Copilot Studio-ügynök átadhatja a feladatot más ügynököknek, vagy kiegészíthető velük, beleértve a Microsoft 365 Copilotba közzétett, valamint a Microsoft Foundryban készített ügynököket is.

- **Modellválasztás**. A beépített modellek mellett a Microsoft Foundry modellkatalógusából is használhat modelleket, hogy az ügynök következtetéseit és válaszait igényeihez igazítsa.

- **Közzététel bárhol**. Az elkészült ügynök több csatornán is közzétehető — például Microsoft Teamsben, Microsoft 365 Copilotban, webhelyen vagy egyéni alkalmazásban —, miközben a biztonság, a hitelesítés és az elemzések kezelését a Power Platform felügyeleti felülete biztosítja.

Az első ügynök készítését itt kezdheti el: [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) és további információkat a [Microsoft Copilot Studio dokumentációjában](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Feladat: diákfeladatok és számlák kezelése startupunknál a Copilot használatával

Startupunk online kurzusokat kínál a diákoknak. A vállalkozás gyorsan növekedett, és most nehezen tud lépést tartani a kurzusai iránti kereslettel. A startup Power Platform-fejlesztőként alkalmazta Önt, hogy alacsony kódolású megoldást készítsen a diákfeladatok és a számlák kezelésére. A megoldásnak alkalmazással kell segítenie a diákfeladatok nyomon követését és kezelését, valamint munkafolyamattal kell automatizálnia a számlafeldolgozást. A megoldás fejlesztéséhez generatív MI használatára kérték fel.

A Copilot használatának megkezdésekor segítségére lehet a [Power Platform Copilot-promptgyűjtemény](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) a promptokkal való ismerkedéshez. A gyűjtemény olyan promptokat tartalmaz, amelyekkel alkalmazásokat és folyamatokat készíthet a Copilot segítségével. A benne található promptok arra is ötleteket adhatnak, hogyan írja le az igényeit a Copilotnak.

### Diákfeladat-követő alkalmazás készítése startupunk számára

Startupunk oktatói nehezen tudják nyomon követni a diákok feladatait. Eddig táblázatban vezették őket, de a diákok számának növekedésével egyre nehezebbé vált a kezelésük. Olyan alkalmazás készítését kérték Öntől, amely segít nyomon követni és kezelni a diákfeladatokat. Az alkalmazásnak lehetővé kell tennie új feladatok hozzáadását, megtekintését, frissítését és törlését. Emellett az oktatók és a diákok számára is láthatóvá kell tennie az osztályozott és még nem osztályozott feladatokat.

Az alkalmazást a Power Apps Copilotjával fogja elkészíteni az alábbi lépések szerint:

1. Lépjen a [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) kezdőképernyőjére.

1. A kezdőképernyő szövegmezőjében írja le a létrehozni kívánt alkalmazást. Például: **_Olyan alkalmazást szeretnék készíteni, amellyel nyomon követhetem és kezelhetem a diákfeladatokat_**. Kattintson a **Küldés** gombra, hogy elküldje a promptot az MI-alapú Copilotnak.

![Írja le a létrehozni kívánt alkalmazást](../../../translated_images/hu/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Az MI-alapú Copilot javasolni fog egy Dataverse-táblát, amely a nyomon követni kívánt adatok tárolásához szükséges mezőket és néhány mintarekordot tartalmazza. Ezután a Copilot MI-asszisztensének beszélgetéses lépéseivel igényeihez igazíthatja a táblát.

   > **Fontos**: A Dataverse a Power Platform mögöttes adatplatformja. Alacsony kódolású adatplatformként szolgál az alkalmazás adatainak tárolására. Teljes körűen felügyelt szolgáltatás, amely biztonságosan tárolja az adatokat a Microsoft felhőjében, és a Power Platform-környezeten belül van kiépítve. Beépített adatirányítási képességeket kínál, például adatosztályozást, adatszármazás-követést és részletes hozzáférés-vezérlést. További információ a Dataverse-ről [itt](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Javasolt mezők az új táblában](../../../translated_images/hu/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Az oktatók e-mailt szeretnének küldeni azoknak a diákoknak, akik beküldték a feladataikat, hogy tájékoztassák őket a feladatok állapotáról. A Copilot segítségével új mezőt adhat a táblához a diák e-mail-címének tárolására. Például a következő prompttal adhat hozzá új mezőt a táblához: **_Szeretnék egy oszlopot hozzáadni a diákok e-mail-címének tárolására_**. Kattintson a **Küldés** gombra, hogy elküldje a promptot az MI-alapú Copilotnak.

![Új mező hozzáadása](../../../translated_images/hu/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Az MI-alapú Copilot létrehoz egy új mezőt, amelyet ezután igényeihez igazíthat.

1. Ha elkészült a táblával, kattintson az **Alkalmazás létrehozása** gombra az alkalmazás létrehozásához.

1. Az MI-alapú Copilot a leírása alapján reszponzív vászonalapú alkalmazást hoz létre. Ezután igényeihez igazíthatja az alkalmazást.

1. Az oktatók a Copilot segítségével új képernyőt adhatnak az alkalmazáshoz, amelyről e-mailt küldhetnek a diákoknak. Például a következő prompttal adhat új képernyőt az alkalmazáshoz: **_Szeretnék egy képernyőt hozzáadni, amelyről e-mailt küldhetek a diákoknak_**. Kattintson a **Küldés** gombra, hogy elküldje a promptot az MI-alapú Copilotnak.

![Új képernyő hozzáadása promptutasítással](../../../translated_images/hu/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Az MI-alapú Copilot létrehoz egy új képernyőt, amelyet ezután igényeihez igazíthat.

1. Ha végzett az alkalmazással, kattintson a **Mentés** gombra az alkalmazás mentéséhez.

1. Ha meg szeretné osztani az alkalmazást az oktatókkal, kattintson a **Megosztás** gombra, majd kattintson ismét a **Megosztás** gombra. Ezután az e-mail-címük megadásával megoszthatja az alkalmazást az oktatókkal.

> **Házi feladat**: Az imént létrehozott alkalmazás jó kiindulópont, de továbbfejleszthető. Az e-mail-funkcióval az oktatók csak manuálisan, az e-mail-címek begépelésével tudnak e-maileket küldeni a diákoknak. Használhatja a Copilotot olyan automatizálás létrehozására, amely lehetővé teszi az oktatóknak, hogy a feladatok beküldésekor automatikusan e-mailt küldjenek a diákoknak? Tipp: a megfelelő prompttal a Copilot segítségével létrehozhatja ezt a Power Automate-ben.

### Számlaadat-tábla létrehozása startupunk számára

Startupunk pénzügyi csapatának nehézséget okoz a számlák nyomon követése. Eddig táblázatban követték a számlákat, de a számlák számának növekedésével ezt egyre nehezebb kezelni. Arra kértek, hogy hozzon létre egy táblát, amelyben tárolhatják, nyomon követhetik és kezelhetik a beérkezett számlák adatait. A táblát olyan automatizálás létrehozására kell használni, amely kinyeri a számlák összes adatát, és eltárolja azokat a táblában. A táblának azt is lehetővé kell tennie, hogy a pénzügyi csapat megtekintse, mely számlákat fizették ki, és melyeket nem.

A Power Platform mögöttes adatplatformja a Dataverse, amely lehetővé teszi az alkalmazások és megoldások adatainak tárolását. A Dataverse alacsony kódolási igényű adatplatformot biztosít az alkalmazások adatainak tárolásához. Teljes körűen felügyelt szolgáltatás, amely biztonságosan tárolja az adatokat a Microsoft felhőjében, és a Power Platform-környezeten belül van üzembe helyezve. Beépített adatirányítási képességeket kínál, például adatosztályozást, adatszármazást, részletes hozzáférés-vezérlést és egyebeket. További információ [a Dataverse-ről itt](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Miért érdemes a Dataverse-t használnunk startupunk számára? A Dataverse szabványos és egyéni táblái biztonságos, felhőalapú tárolási lehetőséget biztosítanak az adatok számára. A táblák különféle típusú adatok tárolását teszik lehetővé, hasonlóan ahhoz, ahogyan egyetlen Excel-munkafüzetben több munkalapot használhat. A táblák segítségével a szervezete vagy üzleti igényei szempontjából releváns adatokat tárolhat. A Dataverse használatával startupunk többek között a következő előnyökhöz jut:

- **Könnyen kezelhető**: A metaadatok és az adatok is a felhőben vannak tárolva, így nem kell aggódnia a tárolásuk és kezelésük részletei miatt. Az alkalmazások és megoldások fejlesztésére összpontosíthat.

- **Biztonságos**: A Dataverse biztonságos, felhőalapú tárolási lehetőséget kínál az adatok számára. Szerepköralapú biztonsággal szabályozhatja, hogy ki férhet hozzá a táblák adataihoz, és hogyan érheti el azokat.

- **Gazdag metaadatok**: Az adattípusok és kapcsolatok közvetlenül használhatók a Power Appsben

- **Logika és ellenőrzés**: Üzleti szabályokkal, számított mezőkkel és érvényesítési szabályokkal érvényesítheti az üzleti logikát, és biztosíthatja az adatok pontosságát.

Most, hogy már tudja, mi a Dataverse, és miért érdemes használni, nézzük meg, hogyan hozhat létre Copilottal egy, a pénzügyi csapatunk igényeinek megfelelő táblát a Dataverse-ben.

> **Megjegyzés** : A következő szakaszban ezt a táblát fogja használni egy olyan automatizálás létrehozásához, amely kinyeri a számlák összes adatát, és eltárolja azokat a táblában.

Ha Copilottal szeretne táblát létrehozni a Dataverse-ben, kövesse az alábbi lépéseket:

1. Lépjen a [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) kezdőképernyőjére.

2. A bal oldali navigációs sávon válassza a **Táblák** lehetőséget, majd kattintson a **Az új tábla leírása**.

![Új tábla kiválasztása](../../../translated_images/hu/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Az **Az új tábla leírása** képernyőn a szövegmezőben írja le a létrehozni kívánt táblát. Például: **_Szeretnék létrehozni egy táblát a számlaadatok tárolására_**. Kattintson a **Küldés** gombra a prompt AI Copilotnak való elküldéséhez.

![A tábla leírása](../../../translated_images/hu/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. Az AI Copilot javasol egy Dataverse-táblát azokkal a mezőkkel, amelyekre a nyomon követni kívánt adatok tárolásához szüksége van, valamint néhány mintaadattal. Ezután az AI Copilot asszisztensfunkciójával, társalgásos lépésekben testre szabhatja a táblát az igényeinek megfelelően.

![Javasolt Dataverse-tábla](../../../translated_images/hu/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. A pénzügyi csapat e-mailt szeretne küldeni a beszállítónak, hogy tájékoztassa a számlája aktuális állapotáról. A Copilot segítségével új mezőt adhat a táblához a beszállító e-mail-címének tárolására. Például az alábbi prompttal új mezőt adhat a táblához: **_Szeretnék egy oszlopot hozzáadni a beszállító e-mail-címének tárolásához_**. Kattintson a **Küldés** gombra a prompt AI Copilotnak való elküldéséhez.

1. Az AI Copilot létrehoz egy új mezőt, amelyet ezután az igényeinek megfelelően testre szabhat.

1. Ha végzett a táblával, kattintson a **Létrehozás** gombra a tábla létrehozásához.

## AI-modellek a Power Platformban az AI Builderrel

Az AI Builder a Power Platformban elérhető, alacsony kódolási igényű AI-képesség, amely lehetővé teszi AI-modellek használatát a folyamatok automatizálására és az eredmények előrejelzésére. Az AI Builderrel AI-t vihet az alkalmazásaiba és folyamataiba, amelyek a Dataverse-ben vagy különféle felhőbeli adatforrásokban, például a SharePointban, a OneDrive-ban vagy az Azure-ban tárolt adatokhoz kapcsolódnak.

## Előre elkészített AI-modellek és egyéni AI-modellek

Az AI Builder kétféle AI-modellt kínál: előre elkészített AI-modelleket és egyéni AI-modelleket. Az előre elkészített AI-modellek a Microsoft által betanított, használatra kész, Power Platformban elérhető modellek. Segítségükkel intelligens funkciókkal bővítheti alkalmazásait és folyamatait anélkül, hogy adatokat kellene gyűjtenie, majd saját modelleket létrehoznia, betanítania és közzétennie. Ezekkel a modellekkel automatizálhatja a folyamatokat és előre jelezheti az eredményeket.

A Power Platformban elérhető előre elkészített AI-modellek közé tartoznak például a következők:

- **Kulcskifejezések kinyerése**: Ez a modell kulcskifejezéseket nyer ki a szövegből.
- **Nyelvfelismerés**: Ez a modell felismeri a szöveg nyelvét.
- **Hangulatelemzés**: Ez a modell felismeri a szöveg pozitív, negatív, semleges vagy vegyes hangulatát.
- **Névjegykártya-olvasó**: Ez a modell adatokat nyer ki a névjegykártyákból.
- **Szövegfelismerés**: Ez a modell szöveget nyer ki a képekből.
- **Objektumfelismerés**: Ez a modell objektumokat ismer fel és nyer ki a képekből.
- **Dokumentumfeldolgozás**: Ez a modell adatokat nyer ki az űrlapokból.
- **Számlafeldolgozás**: Ez a modell adatokat nyer ki a számlákból.

Az egyéni AI-modellekkel saját modellt vihet az AI Builderbe, és úgy használhatja, mint bármely más AI Builder-egyéni modellt; a modellt saját adataival taníthatja be. Ezek a modellek a Power Appsben és a Power Automate-ben egyaránt használhatók a folyamatok automatizálására és az eredmények előrejelzésére. Saját modell használatakor bizonyos korlátozások érvényesek. További információ ezekről a [korlátozásokról](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![AI Builder-modellek](../../../translated_images/hu/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Feladat #2 – Számlafeldolgozási folyamat létrehozása startupunk számára

A pénzügyi csapatnak nehézséget okoz a számlák feldolgozása. Eddig táblázatban követték a számlákat, de a számlák számának növekedésével ezt egyre nehezebb kezelni. Arra kértek, hogy hozzon létre egy AI-t használó munkafolyamatot, amely segít nekik feldolgozni a számlákat. A munkafolyamatnak lehetővé kell tennie a számlaadatok kinyerését és azok tárolását egy Dataverse-táblában. A munkafolyamatnak azt is lehetővé kell tennie, hogy a kinyert adatokkal e-mailt küldjenek a pénzügyi csapatnak.

Most, hogy már tudja, mi az AI Builder, és miért érdemes használni, nézzük meg, hogyan hozhat létre a korábban bemutatott, AI Builderben található Számlafeldolgozás AI-modellel olyan munkafolyamatot, amely segít a pénzügyi csapatnak feldolgozni a számlákat.

Ha olyan munkafolyamatot szeretne létrehozni, amely az AI Builder Számlafeldolgozás AI-modelljével segít a pénzügyi csapatnak feldolgozni a számlákat, kövesse az alábbi lépéseket:

1. Lépjen a [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) kezdőképernyőjére.

2. A kezdőképernyő szövegmezőjében írja le a létrehozni kívánt munkafolyamatot. Például: **_Számla feldolgozása, amikor megérkezik a postaládámba_**. Kattintson a **Küldés** gombra a prompt AI Copilotnak való elküldéséhez.

   ![Copilot a Power Automate-ben](../../../translated_images/hu/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. Az AI Copilot javaslatot tesz az automatizálni kívánt feladat végrehajtásához szükséges műveletekre. A következő lépések megtekintéséhez kattintson a **Tovább** gombra.

4. A következő lépésben a Power Automate felkéri, hogy állítsa be a folyamathoz szükséges kapcsolatokat. Ha végzett, kattintson a **Folyamat létrehozása** gombra a folyamat létrehozásához.

5. Az AI Copilot létrehoz egy folyamatot, amelyet ezután az igényeinek megfelelően testre szabhat.

6. Módosítsa a folyamat eseményindítóját, és állítsa be a **Mappa** értékét arra a mappára, amelyben a számlákat tárolja. Például a mappát beállíthatja erre: **Beérkezett üzenetek**. Kattintson erre: **Speciális beállítások megjelenítése** és állítsa be a **Csak melléklettel** értékét erre: **Igen**. Így a folyamat csak akkor fut le, ha mellékletet tartalmazó e-mail érkezik a mappába.

7. Távolítsa el a következő műveleteket a folyamatból: **HTML átalakítása szöveggé**, **Összeállítás**, **Összeállítás 2**, **Összeállítás 3** és **Összeállítás 4** mert ezeket nem fogja használni.

8. Távolítsa el a **Feltétel** műveletet a folyamatból, mert nem fogja használni. A folyamatnak az alábbi képernyőképhez hasonlóan kell kinéznie:

   ![Power Automate, műveletek eltávolítása](../../../translated_images/hu/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Kattintson a **Művelet hozzáadása** gombra, és keressen rá erre: **Dataverse**. Válassza a **Új sor hozzáadása** műveletet.

10. A **Adatok kinyerése a számlákból** műveletben módosítsa a **Számlafájl** értékét úgy, hogy az az e-mail **Melléklet tartalma** értékére mutasson. Így a folyamat kinyeri az adatokat a számlát tartalmazó mellékletből.

11. Válassza ki a korábban létrehozott **táblát. Például kiválaszthatja a** táblát. A következő mezők kitöltéséhez válassza ki az előző művelet dinamikus tartalmát: **Számlaadatok** táblát. A következő mezők kitöltéséhez válassza ki az előző művelet dinamikus tartalmát:

    - Azonosító
    - Összeg
    - Dátum
    - Név
    - Állapot – Állítsa az **Állapot** értékét erre: **Függőben**.
    - Beszállító e-mail-címe – Használja a **Feladó** dinamikus tartalmát a **Új e-mail érkezésekor** eseményindítóból.

    ![Power Automate – sor hozzáadása](../../../translated_images/hu/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Ha végzett a folyamattal, kattintson a **Mentés** gombra a folyamat mentéséhez. Ezután tesztelheti a folyamatot úgy, hogy számlát tartalmazó e-mailt küld az eseményindítóban megadott mappába.

> **Házi feladat**: Az imént létrehozott folyamat jó kiindulópont. Most gondolja át, hogyan hozhat létre olyan automatizálást, amely lehetővé teszi a pénzügyi csapatunk számára, hogy e-mailben tájékoztassa a beszállítót a számlája aktuális állapotáról. Tipp: a folyamatnak akkor kell lefutnia, amikor megváltozik a számla állapota.

## Szöveggeneráló AI-modell használata a Power Automate-ben

Az AI Builder GPT-alapú szöveglétrehozási AI-modellje lehetővé teszi prompt alapján történő szöveggenerálást, és a Microsoft Azure OpenAI Service működteti. Ezzel a képességgel GPT (generatív, előtanított transzformátor) technológiát építhet be az alkalmazásaiba és folyamataiba, hogy különféle automatizált folyamatokat és hasznos alkalmazásokat hozzon létre.

A GPT-modelleket hatalmas mennyiségű adaton tanítják be, így prompt megadásakor az emberi nyelvhez nagyon hasonló szöveget képesek előállítani. A munkafolyamat-automatizálással integrálva a GPT-hez hasonló AI-modellek számos feladat egyszerűsítésére és automatizálására használhatók.

Például létrehozhat folyamatokat különféle célokra szolgáló szövegek automatikus generálására, például e-mail-vázlatok, termékleírások és egyebek készítésére. A modellt számos alkalmazásban is használhatja szöveggenerálásra, például olyan chatbotokban és ügyfélszolgálati alkalmazásokban, amelyek segítik az ügyfélszolgálati munkatársakat az ügyfelek kérdéseire való hatékony és eredményes válaszadásban.

![prompt létrehozása](../../../translated_images/hu/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Ha meg szeretné tanulni, hogyan használhatja ezt az AI-modellt a Power Automate-ben, végezze el a következő modult: [Intelligens funkciók hozzáadása az AI Builderrel és a GPT-vel](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Szép munka! Folytassa a tanulást

A lecke elvégzése után tekintse meg a [Generatív AI-tanulási gyűjteményt](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a generatív AI-val kapcsolatos ismeretei további bővítéséhez!

Szeretné testre szabni a Copilotot, és többet kihozni belőle? Fedezze fel az [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) gyűjteményt – a közösség által összeállított utasítások, ügynökök, készségek és konfigurációk gyűjteményét, amely segít a legtöbbet kihozni a GitHub Copilotból.

Folytassa a 11. leckével, ahol megvizsgáljuk, hogyan lehet [integrálni a generatív AI-t a Function Callinggal](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->