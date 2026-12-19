# MI-alkalmazások felhasználói élményének megtervezése

[![MI-alkalmazások felhasználói élményének megtervezése](../../../translated_images/hu/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

A felhasználói élmény nagyon fontos szempont az alkalmazások készítésekor. A felhasználóknak hatékonyan kell tudniuk használni az alkalmazást feladataik elvégzéséhez. A hatékonyság fontos, de úgy is meg kell tervezni az alkalmazásokat, hogy mindenki használhassa őket, és _hozzáférhetővé_. Ez a fejezet erre a területre összpontosít, így remélhetőleg olyan alkalmazást tervezel majd, amelyet az emberek használni tudnak és szeretnének is.

## Bevezetés

A felhasználói élmény azt mutatja meg, hogyan lép kapcsolatba a felhasználó egy adott termékkel vagy szolgáltatással, legyen az rendszer, eszköz vagy terv. MI-alkalmazások fejlesztésekor a fejlesztők nemcsak arra összpontosítanak, hogy a felhasználói élmény hatékony legyen, hanem arra is, hogy etikus legyen. Ebben a leckében azt mutatjuk be, hogyan készíthetünk mesterséges intelligencia (MI) alkalmazásokat, amelyek kielégítik a felhasználók igényeit.

A lecke a következő témaköröket veszi sorra:

- Bevezetés a felhasználói élménybe és a felhasználói igények megértése
- MI-alkalmazások tervezése a bizalom és az átláthatóság jegyében
- MI-alkalmazások tervezése az együttműködés és a visszajelzés jegyében

## Tanulási célok

A lecke elvégzése után képes leszel:

- Megérteni, hogyan készíthetők a felhasználói igényeket kielégítő MI-alkalmazások.
- Olyan MI-alkalmazásokat tervezni, amelyek elősegítik a bizalmat és az együttműködést.

### Előfeltétel

Szánj egy kis időt arra, hogy többet olvass a következőkről: [felhasználói élmény és tervezői gondolkodás.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Bevezetés a felhasználói élménybe és a felhasználói igények megértése

A fiktív oktatási startupunknak két fő felhasználói csoportja van: a tanárok és a diákok. Mindkét csoportnak egyedi igényei vannak. A felhasználóközpontú tervezés a felhasználót helyezi előtérbe, hogy a termékek relevánsak és hasznosak legyenek azok számára, akiknek készültek.

Az alkalmazásnak **hasznosnak, megbízhatónak, hozzáférhetőnek és kellemesnek** kell lennie ahhoz, hogy jó felhasználói élményt nyújtson.

### Használhatóság

A hasznosság azt jelenti, hogy az alkalmazás rendeltetésének megfelelő funkciókkal rendelkezik, például automatizálja az osztályozást vagy ismétlőkártyákat készít a tanuláshoz. Az osztályozást automatizáló alkalmazásnak képesnek kell lennie arra, hogy előre meghatározott szempontok alapján pontosan és hatékonyan értékelje a diákok munkáját. Hasonlóképpen, a tanuláshoz ismétlőkártyákat készítő alkalmazásnak képesnek kell lennie arra, hogy az adatai alapján releváns és változatos kérdéseket állítson össze.

### Megbízhatóság

A megbízhatóság azt jelenti, hogy az alkalmazás következetesen, hibák nélkül képes elvégezni a feladatát. Az MI azonban, akárcsak az ember, nem tökéletes, és előfordulhatnak benne hibák. Az alkalmazásokban is jelentkezhetnek olyan hibák vagy váratlan helyzetek, amelyek emberi beavatkozást vagy javítást igényelnek. Hogyan kezeled a hibákat? A lecke utolsó részében arról lesz szó, hogyan tervezik az MI-rendszereket és -alkalmazásokat az együttműködés és a visszajelzés támogatására.

### Hozzáférhetőség

A hozzáférhetőség azt jelenti, hogy a felhasználói élményt a különféle képességű felhasználók, köztük a fogyatékossággal élők számára is elérhetővé tesszük, így senki sem marad ki. A hozzáférhetőségi irányelvek és elvek követésével az MI-megoldások befogadóbbá, könnyebben használhatóvá és mindenki számára hasznosabbá válnak.

### Kellemesség

A kellemesség azt jelenti, hogy az alkalmazás használata örömet okoz. A vonzó felhasználói élmény pozitívan hathat a felhasználóra, arra ösztönözve, hogy visszatérjen az alkalmazáshoz, és növelve a vállalkozás bevételét.

![Az MI-alkalmazások UX-szempontjait bemutató ábra](../../../translated_images/hu/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Nem minden kihívás oldható meg MI-vel. Az MI kiegészíti a felhasználói élményt, például a manuális feladatok automatizálásával vagy a felhasználói élmény személyre szabásával.

## MI-alkalmazások tervezése a bizalom és az átláthatóság jegyében

Az MI-alkalmazások tervezésekor kritikus fontosságú a bizalom kiépítése. A bizalom révén a felhasználó biztos lehet abban, hogy az alkalmazás elvégzi a feladatot, következetes eredményeket ad, és ezek az eredmények megfelelnek az igényeinek. Ezen a területen a bizalmatlanság és a túlzott bizalom jelent kockázatot. Bizalmatlanságról akkor beszélünk, ha a felhasználó alig vagy egyáltalán nem bízik az MI-rendszerben, ezért elutasítja az alkalmazást. Túlzott bizalomról pedig akkor, ha a felhasználó túlbecsüli az MI-rendszer képességeit, és túlságosan megbízik benne. Például a túlzott bizalom miatt egy automatizált osztályozórendszert használó tanár nem ellenőriz néhány dolgozatot annak megállapítására, hogy a rendszer megfelelően működik-e. Ez igazságtalan vagy pontatlan osztályzatokhoz, illetve a visszajelzésre és fejlődésre kínálkozó lehetőségek elszalasztásához vezethet.

A bizalom tervezés középpontjába helyezésének két módja a megmagyarázhatóság és a felhasználói irányítás biztosítása.

### Megmagyarázhatóság

Amikor az MI olyan döntéseket segít meghozni, amelyek például a jövő nemzedékeinek oktatását érintik, fontos, hogy a tanárok és a szülők megértsék, hogyan születnek az MI döntései. Ezt nevezzük megmagyarázhatóságnak: annak megértését, hogyan hoznak döntéseket az MI-alkalmazások. A megmagyarázhatóságot szolgáló tervezés része, hogy olyan részleteket adunk meg, amelyekből kiderül, hogyan jutott el az MI az eredményhez. A felhasználóknak tudniuk kell, hogy az eredményt MI, nem pedig ember állította elő. Például ahelyett, hogy azt mondanánk: „Kezdj el most csevegni a tanároddal”, mondjuk inkább ezt: „Használj olyan MI-tanárt, amely alkalmazkodik az igényeidhez, és a saját tempódban segít tanulni.”

![Alkalmazás nyitóoldala, amely világosan szemlélteti a megmagyarázhatóságot az MI-alkalmazásokban](../../../translated_images/hu/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Egy másik példa az, ahogyan az MI a felhasználói és személyes adatokat használja. Például egy diákszemélyiséggel rendelkező felhasználóra a szerepköréből adódó korlátozások vonatkozhatnak. Előfordulhat, hogy az MI nem adhatja meg a kérdésekre a választ, de segíthet a felhasználónak végiggondolni a probléma megoldásának módját.

![Az MI a felhasználó szerepköre alapján válaszol a kérdésekre](../../../translated_images/hu/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

A megmagyarázhatóság utolsó fontos eleme a magyarázatok egyszerűsítése. A diákok és a tanárok nem feltétlenül MI-szakértők, ezért az alkalmazás képességeiről és korlátairól szóló magyarázatokat egyszerűen és könnyen érthetően kell megfogalmazni.

![Az MI képességeinek egyszerűsített magyarázata](../../../translated_images/hu/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Irányítás

A generatív MI együttműködést teremt az MI és a felhasználó között: a felhasználó például módosíthatja az utasításokat, hogy más eredményeket kapjon. Emellett az eredmény létrehozása után a felhasználóknak módosíthatniuk kell tudniuk azt, hogy úgy érezzék, irányításuk alatt tartják a folyamatot. Például a Microsoft Copilot használatakor (korábban Bing Chat), az utasítást a kívánt formátumhoz, hangnemhez és hosszhoz igazíthatod. Emellett módosításokat is végezhetsz az eredményen, ahogy az alább látható:

![Bing-keresési találatok, az utasítás és az eredmény módosítására szolgáló lehetőségekkel](../../../translated_images/hu/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

A Microsoft Copilot egy másik, a felhasználó alkalmazás feletti irányítását biztosító funkciója, hogy be- vagy kikapcsolhatja az MI által használt adatokat. Egy iskolai alkalmazásban például egy diák az órai jegyzeteit és a tanárok tananyagait is felhasználhatja ismétlési anyagként.

![Bing-keresési találatok, az utasítás és az eredmény módosítására szolgáló lehetőségekkel](../../../translated_images/hu/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Az MI-alkalmazások tervezésekor kulcsfontosságú a tudatos kialakítás, amely megakadályozza, hogy a felhasználók túlzottan megbízzanak az alkalmazásban, és irreális elvárásokat tápláljanak a képességeivel kapcsolatban. Ennek egyik módja, ha némi súrlódást iktatunk az utasítások és az eredmények közé. Emlékeztessük a felhasználót arra, hogy ez MI, nem pedig egy másik ember.

## MI-alkalmazások tervezése az együttműködés és a visszajelzés jegyében

Ahogy korábban említettük, a generatív MI együttműködést teremt a felhasználó és az MI között. A legtöbb esetben a felhasználó megad egy utasítást, az MI pedig létrehoz egy eredményt. Mi történik, ha az eredmény hibás? Hogyan kezeli az alkalmazás az esetleges hibákat? Az MI a felhasználót hibáztatja, vagy időt szán a hiba magyarázatára?

Az MI-alkalmazásokat úgy kell kialakítani, hogy képesek legyenek visszajelzést fogadni és adni. Ez nemcsak az MI-rendszer fejlődését segíti, hanem a felhasználók bizalmát is erősíti. A tervezés része kell legyen a visszajelzési lehetőség, például egy egyszerű pozitív vagy negatív értékelés az eredményről.

A problémakezelés másik módja, ha egyértelműen közöljük a rendszer képességeit és korlátait. Ha a felhasználó az MI képességeit meghaladó kérést ad meg, akkor erre is megfelelő választ kell adni, ahogy az alább látható.

![Visszajelzés adása és hibák kezelése](../../../translated_images/hu/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Az alkalmazásoknál gyakoriak a rendszerhibák. Előfordulhat, hogy a felhasználónak az MI hatókörén kívül eső információval kapcsolatban van szüksége segítségre, vagy az alkalmazás korlátozza, hogy hány kérdésre/vagy témakörben készíthet összefoglalót a felhasználó. Például egy korlátozott témakörökhöz – például történelemhez és matematikához – tartozó adatokon betanított MI-alkalmazás nem feltétlenül tud földrajzi kérdésekre válaszolni. Ennek elkerülésére az MI-rendszer például így válaszolhat: „Sajnáljuk, a termékünket a következő tantárgyak adataival tanítottuk be: …, ezért nem tudok válaszolni a feltett kérdésre.”

Az MI-alkalmazások nem tökéletesek, ezért elkerülhetetlenül hibáznak. Az alkalmazások tervezésekor gondoskodj arról, hogy a felhasználók visszajelzést adhassanak, a hibákat pedig egyszerűen és könnyen érthetően lehessen kezelni.

## Feladat

Válassz ki egyet az eddig elkészített MI-alkalmazásaid közül, és fontold meg az alábbi lépések megvalósítását:

- **Kellemesség:** Gondold át, hogyan tehetnéd kellemesebbé az alkalmazást. Mindenhol adsz magyarázatot? Ösztönzöd a felhasználót a felfedezésre? Hogyan fogalmazod meg a hibaüzeneteket?

- **Használhatóság:** Webalkalmazás készítésekor ügyelj arra, hogy az egérrel és a billentyűzettel is könnyen lehessen navigálni benne.

- **Bizalom és átláthatóság:** Ne bízz vakon az MI-ben és az általa adott eredményekben; gondold át, hogyan vonhatnál be egy embert az eredmény ellenőrzésébe. A bizalom és az átláthatóság megteremtésének más módjait is fontold meg és valósítsd meg.

- **Irányítás:** Adj lehetőséget a felhasználónak az alkalmazásnak megadott adatok kezelésére. Valósíts meg egy olyan funkciót, amellyel a felhasználó engedélyezheti vagy letilthatja az adatgyűjtést az MI-alkalmazásban.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Folytasd a tanulást!!

A lecke elvégzése után nézd meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítsd a generatív MI-vel kapcsolatos ismereteidet!

Lépj tovább a 13. leckére, ahol megvizsgáljuk, hogyan lehet [biztonságossá tenni az MI-alkalmazásokat](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->