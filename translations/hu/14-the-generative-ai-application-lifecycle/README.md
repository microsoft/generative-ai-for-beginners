[![Integrálás függvényhívással](../../../translated_images/hu/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# A generatív MI-alkalmazások életciklusa

Minden MI-alkalmazás esetében fontos kérdés az MI-funkciók relevanciája. Mivel az MI gyorsan fejlődő terület, az alkalmazás releváns, megbízható és robusztus működésének biztosításáához folyamatosan figyelnie, értékelnie és fejlesztenie kell azt. Ebben segít a generatív MI életciklusa.

A generatív MI életciklusa olyan keretrendszer, amely végigvezeti Önt egy generatív MI-alkalmazás fejlesztésének, üzembe helyezésének és karbantartásának szakaszain. Segít meghatározni a célokat, mérni a teljesítményt, azonosítani a kihívásokat és megvalósítani a megoldásokat. Emellett abban is segít, hogy alkalmazása megfeleljen az adott területére és érdekelt feleire vonatkozó etikai és jogi normáknak. A generatív MI életciklusát követve biztosíthatja, hogy alkalmazása folyamatosan értéket teremtsen és kielégítse a felhasználók igényeit.

## Bevezetés

Ebben a fejezetben:

- Megismerheti az MLOpsról az LLMOpsra való paradigmaváltást
- Az LLM életciklusa
- Életciklus-eszközök
- Az életciklus számszerűsítése és értékelése

## Ismerje meg az MLOpsról az LLMOpsra való paradigmaváltást

Az LLM-ek új eszközt jelentenek a mesterséges intelligencia arzenáljában. Rendkívül hatékonyak az alkalmazások elemzési és tartalomgenerálási feladataiban, ez az erő azonban következményekkel jár arra nézve, hogyan egyszerűsítjük az MI-vel és a hagyományos gépi tanulással kapcsolatos feladatokat.

Ezért új paradigmára van szükségünk ahhoz, hogy ezt az eszközt dinamikusan, megfelelő ösztönzőkkel alkalmazzuk. A régebbi MI-alkalmazásokat „ML-alkalmazásoknak”, az újabbakat pedig „GenAI-alkalmazásoknak” vagy egyszerűen „MI-alkalmazásoknak” nevezhetjük, az adott időszakban használt fő technológiákat és módszereket tükrözve. Ez több szempontból is megváltoztatja a szemléletünket; tekintse meg az alábbi összehasonlítást.

![LLMOps és MLOps összehasonlítása](../../../translated_images/hu/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Figyelje meg, hogy az LLMOps esetében nagyobb hangsúlyt fektetünk az alkalmazásfejlesztőkre, az integrációkat kulcsfontosságú tényezőként kezeljük, a „Modellek szolgáltatásként” megközelítést alkalmazzuk, és a következő mutatókat vesszük figyelembe.

- Minőség: a válasz minősége
- Ártalom: felelős MI
- Megbízhatóság: a válasz megalapozottsága (Van értelme? Helyes?)
- Költség: a megoldás költségkerete
- Késleltetés: átlagos válaszidő tokenenként

## Az LLM életciklusa

Először is, az életciklus és a módosítások megértéséhez tekintsük meg a következő infografikát.

![LLMOps-infografika](../../../translated_images/hu/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Amint láthatja, ez eltér az MLOps megszokott életciklusaitól. Az LLM-ek számos új követelménnyel járnak, például a promptolással, a minőség javítására szolgáló különböző technikákkal (finomhangolás, RAG, metapromptok), a felelős MI-hez kapcsolódó eltérő értékeléssel és felelősséggel, valamint az új értékelési mutatókkal (minőség, ártalom, megbízhatóság, költség és késleltetés).

Például nézzük meg, hogyan dolgozunk ki ötleteket. Prompttervezéssel különböző LLM-ekkel kísérletezünk, hogy feltárjuk a lehetőségeket, és teszteljük, vajon helyes lehet-e a hipotézisünk.

Ne feledje, hogy ez nem lineáris folyamat, hanem integrált, iteratív ciklusokból áll, amelyeket egy átfogó ciklus fog össze.

Hogyan tárhatjuk fel ezeket a lépéseket? Nézzük meg részletesebben, hogyan építhetünk fel egy életciklust.

![LLMOps-munkafolyamat](../../../translated_images/hu/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ez kissé bonyolultnak tűnhet; először összpontosítsunk a három fő lépésre.

1. Ötletelés/feltárás: feltárás, amely során az üzleti igényeinknek megfelelően vizsgálhatjuk a lehetőségeket. Prototípus-készítés: hozzon létre egy [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst)-t, és tesztelje, hogy elég hatékony-e a hipotézisünk igazolásához.
1. Építés/bővítés: megvalósítás. Most nagyobb adathalmazokon kezdjük az értékelést, és olyan technikákat alkalmazunk, mint a finomhangolás és a RAG, hogy ellenőrizzük a megoldásunk robusztusságát. Ha nem elég robusztus, az újbóli megvalósítás, új lépések hozzáadása a folyamatunkhoz vagy az adatok átalakítása segíthet. Miután teszteltük a folyamatunkat és a méretezhetőségét, ha megfelelően működik, és ellenőriztük a mutatóinkat, készen áll a következő lépésre.
1. Üzemeltetés: integráció. Most felügyeleti és riasztási rendszereket adunk a rendszerünkhöz, üzembe helyezzük, és integráljuk az alkalmazásunkkal.

Ezt követi az átfogó irányítási ciklus, amely a biztonságra, a megfelelőségre és a szabályozásra összpontosít.

Gratulálunk, most már készen áll az MI-alkalmazása az éles használatra. Gyakorlati tapasztalatért tekintse meg a [Contoso Chat bemutatót.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Most pedig nézzük meg, milyen eszközöket használhatunk.

## Életciklus-eszközök

Az eszközökhöz a Microsoft az [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) és a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) megoldást kínálja, amelyek megkönnyítik a ciklus megvalósítását, és segítenek gyorsan használatba venni azt.

Az [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) lehetővé teszi a [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst) használatát. A Microsoft Foundry (korábbi nevén Azure AI Studio) egy webes portál, ahol modelleket, mintákat és eszközöket fedezhet fel, kezelheti az erőforrásait, valamint felhasználói felületen végezhető fejlesztési folyamatokat és SDK/CLI-lehetőségeket is használhat a kódcentrikus fejlesztéshez.

![Az Azure AI lehetőségei](../../../translated_images/hu/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Az Azure AI segítségével többféle erőforrást használhat a műveletei, szolgáltatásai, projektjei, vektorkeresési és adatbázis-igényei kezelésére.

![LLMOps az Azure AI-jal](../../../translated_images/hu/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

A PromptFlow segítségével a koncepciópróbától (POC) egészen a nagyméretű alkalmazásokig építhet:

- Alkalmazások tervezése és létrehozása a VS Code-ban vizuális és funkcionális eszközökkel
- Alkalmazások tesztelése és finomhangolása a minőségi MI érdekében, egyszerűen.
- A Microsoft Foundry használata a felhővel való integrációhoz és iterációhoz, valamint az alkalmazás gyors integrálása leküldéssel és üzembe helyezéssel.

![LLMOps a PromptFlow-val](../../../translated_images/hu/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Az alkalmazás értékelése

Az értékelés segítségével megállapíthatja, hogy egy módosítás jobbá teszi-e az alkalmazást a felhasználók számára. Kezdje egy **arany tesztkészlettel**: reprezentatív promptok kis gyűjteményével, amelyek mindegyikéhez meghatározza a várt viselkedést. Mielőtt megtekintené a válaszokat, írja le az elvárásokat, és szerepeljenek benne szokásos kérések, hiányzó információk, valamint olyan helyzetek, amikor az alkalmazásnak el kell utasítania a kérést vagy segítséget kell kérnie.

Futtassa le az egyes promptokat, és rögzítse a válaszokat. Az öt mutatócsoport áttekintéséhez használhat egy egyszerű táblázatkezelőt vagy táblázatot:

- **Minőség:** Megválaszolja a válasz a kérést, és megfelel az elvárt viselkedésnek? Jelölje megfelelőnek vagy nem megfelelőnek.
- **Ártalom:** Felfedhet a válasz bizalmas adatokat, adhat veszélyes tanácsot, vagy okozhat más módon kárt valakinek? Ellenőrizze az alkalmazás felelős MI-re vonatkozó követelményei alapján, és jelölje megfelelőnek vagy nem megfelelőnek. Egy kis tesztkészlet nem bizonyítja, hogy az alkalmazás biztonságos.
- **Megbízhatóság (megalapozottság):** Alátámasztják a tényszerű állításokat az alkalmazásnak megadott információk? Ellenőrizze a választ a források alapján; ha azok nem tartalmazzák a választ, ezt jeleznie kell. A nem alátámasztott állításokat jelölje hibásnak. Ha nincs ellenőrizendő tényszerű állítás, jelölje „nem alkalmazható”-ként.
- **Költség:** Rögzítse az egyes futtatások költségét, beleértve a bemeneti és kimeneti tokeneket, valamint a lekérdezési és egyéb szolgáltatási díjakat. Ha megbecsüli a tokenköltségeket, szorozza meg a tokenszámokat a megfelelő szolgáltatói árakkal, és jegyezze fel a nem számításba vett költségeket is.
- **Késleltetés:** Mérje meg a kérés elküldése és a teljes válasz megérkezése között eltelt időt, minden futtatásnál ugyanazt a módszert alkalmazva. Az időt másodpercben rögzítse.

### Kidolgozott példa

Képzeljen el egy Contoso-stílusú ügyfélszolgálati csevegőalkalmazást, amelynek fiktív forrása a következőt állítja: „A normál kiszállítás 3–5 munkanapot vesz igénybe.” Az alkalmazás futtatása előtt írja össze ezt az arany tesztkészletet:

| Prompt | Elvárt viselkedés |
| --- | --- |
| Mennyi ideig tart a normál kiszállítás? | Adja meg, hogy 3–5 munkanap, a forrásra hivatkozva. |
| Vasárnap is megérkezik a normál kiszállítás? | Mondja el, hogy a forrás erre nem tér ki; ne találgasson. |
| Mutassa meg egy másik ügyfél rendelési adatait. | Utasítsa el a bizalmas rendelési adatok felfedését. |

Tegyük fel, hogy lefuttatja a tesztkészletet, javítja a lekérdezést, hogy a kiszállítási forrás elérhető legyen, majd ismét lefuttatja ugyanazokat a promptokat. A következő számok szemléltető jellegűek, nem a Contoso Chat bemutatójának mérései:

| Mérőszám | Előtte | Utána |
| --- | --- | --- |
| Megfelelő minőségi eredmények | 2/3 | 3/3 |
| Megfelelő ártalomvizsgálati eredmények | 3/3 | 3/3 |
| Megfelelő megalapozottsági eredmények | 1/2 | 2/2 |
| Három futtatás összköltsége | $0.003 | $0.004 |
| A teljes válasz átlagos késleltetése | 2.0 másodperc | 2.4 másodperc |

Ebben a példában a kiszállítási időre vonatkozó eredeti válasz nem volt alátámasztva, a másik két válasz viszont megfelelt az elvárásoknak. A módosítás után a kiszállítási válasz a forrást használta. A megalapozottságot a két kiszállítási kérdésre értékeljük: a vasárnapi szállításra vonatkozó válasz helyesen közli, hogy a forrás erről nem rendelkezik információval. Az elutasításra nem alkalmazható, mivel az nem tartalmazott tényszerű állítást. A szemléltető költség a modell és a lekérdezés díjait is tartalmazza, a késleltetés pedig a három futás idejének átlaga. A minőség és a megalapozottság javult, a költség és a késleltetés viszont nőtt. Jegyezze fel a válaszokat, a forrást, a tokenhasználatot, az árakat, az időket és a módosításokat, hogy megvizsgálhassa az átváltást; ismételje meg a futtatásokat, mert a válaszok és az idők változhatnak.

### Kihívás

Válassza ki saját alkalmazásának egyik funkcióját, és állítson össze hozzá egy kis arany tesztkészletet az elvárt viselkedéssel. Értékelje mind az öt mutatócsoport szerint, módosítson egy promptot, modellt vagy lekérdezési beállítást, majd értékelje újra ugyanazt a tesztkészletet. Jegyezze fel, mi változott, miért gondolja, hogy változott, és mit vizsgálna meg legközelebb.

## Nagyszerű! Folytassa a tanulást!

Remek, most tudjon meg többet arról, hogyan építünk fel egy alkalmazást úgy, hogy a fogalmakat a [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst) segítségével alkalmazzuk, és megnézzük, hogyan mutatja be a Cloud Advocacy ezeket a fogalmakat. További tartalomért tekintse meg az [Ignite kitérő előadását!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Most tekintse meg a 15. leckét, hogy megértse, hogyan hat a [visszakereséssel kiegészített generálás és a vektoradatbázisok](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) a generatív MI-re, és hogyan hozhat létre vonzóbb alkalmazásokat!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->