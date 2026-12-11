[![Integráció függvényhívással](../../../translated_images/hu/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# A generatív MI-alkalmazások életciklusa

Minden MI-alkalmazás esetében fontos kérdés az MI-funkciók relevanciája, hiszen az MI gyorsan fejlődő terület. Ahhoz, hogy alkalmazásod releváns, megbízható és robusztus maradjon, folyamatosan figyelned, értékelned és fejlesztened kell. Ebben segít a generatív MI életciklusa.

A generatív MI életciklusa olyan keretrendszer, amely végigvezet a generatív MI-alkalmazás fejlesztésének, üzembe helyezésének és karbantartásának szakaszain. Segít meghatározni a célokat, mérni a teljesítményt, felismerni a kihívásokat és megvalósítani a megoldásokat. Emellett abban is segít, hogy az alkalmazás megfeleljen a szakterületedre és az érdekelt felekre vonatkozó etikai és jogi normáknak. A generatív MI életciklusának követésével biztosíthatod, hogy az alkalmazásod folyamatosan értéket teremtsen és kielégítse a felhasználók igényeit.

## Bevezetés

Ebben a fejezetben a következőket fogod megismerni:

- A paradigmaváltás megértése az MLOps-tól az LLMOps felé
- Az LLM életciklusa
- Az életciklus eszközei
- Az életciklus mérőszámai és értékelése

## A paradigmaváltás megértése az MLOps-tól az LLMOps felé

Az LLM-ek új eszközök a mesterséges intelligencia eszköztárában. Rendkívül hatékonyak az alkalmazások elemzési és tartalomgenerálási feladataiban, ez a képesség azonban következményekkel jár arra nézve, hogyan egyszerűsíthetjük az MI- és a hagyományos gépi tanulási feladatokat.

Ezért új paradigmára van szükség, hogy ezt az eszközt dinamikus környezetben, a megfelelő ösztönzőkkel alkalmazhassuk. A régebbi MI-alkalmazásokat „ML-alkalmazásoknak”, az újabbakat pedig „GenAI-alkalmazásoknak” vagy egyszerűen „MI-alkalmazásoknak” nevezhetjük, az adott korszakban elterjedt technológiákra és módszerekre utalva. Ez több szempontból is megváltoztatja a történetünket; tekintsük meg az alábbi összehasonlítást.

![Az LLMOps és az MLOps összehasonlítása](../../../translated_images/hu/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Látható, hogy az LLMOps esetében inkább az alkalmazásfejlesztőkre összpontosítunk, az integrációkat kulcsfontosságú elemként kezeljük, „Modellek szolgáltatásként” megközelítést használunk, és a mérőszámoknál az alábbi szempontokat vesszük figyelembe.

- Minőség: a válasz minősége
- Ártalom: felelős MI
- Őszinteség: a válasz megalapozottsága (Van értelme? Helyes?)
- Költség: a megoldás költségkerete
- Késleltetés: a tokenválasz átlagos ideje

## Az LLM életciklusa

Először tekintsük meg a következő infografikát, hogy megértsük az életciklust és annak módosulásait.

![LLMOps-infografika](../../../translated_images/hu/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Amint láthatod, ez eltér az MLOps megszokott életciklusaitól. Az LLM-ek számos új követelményt támasztanak, például a promptolást, a minőség javítására szolgáló különböző technikákat (finomhangolás, RAG, metapromptok), a felelős MI-vel kapcsolatos eltérő értékelést és felelősséget, valamint új értékelési mérőszámokat (minőség, ártalom, őszinteség, költség és késleltetés).

Nézzük meg például az ötletelés folyamatát. Prompttervezéssel különböző LLM-eket próbálhatunk ki, hogy feltárjuk a lehetőségeket, és teszteljük, helyes lehet-e a hipotézisünk.

Vedd észre, hogy ez nem lineáris folyamat, hanem egymásba kapcsolódó, iteratív ciklusokból áll, egy átfogó ciklussal kiegészítve.

Hogyan tárhatjuk fel ezeket a lépéseket? Nézzük meg részletesen, hogyan építhetünk fel egy életciklust.

![LLMOps-munkafolyamat](../../../translated_images/hu/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ez kissé bonyolultnak tűnhet, ezért először összpontosítsunk a három fő lépésre.

1. Ötletelés/Feltárás: a feltárás során az üzleti igényeinknek megfelelő lehetőségeket vizsgálhatjuk. Prototípuskészítés: létrehozhatunk egy [PromptFlow-t](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) és tesztelhetjük, hogy elég hatékony-e a hipotézisünk igazolásához.
1. Építés/Bővítés: megvalósítás. Most nagyobb adathalmazokon kezdjük értékelni a megoldást, és olyan technikákat alkalmazunk, mint a finomhangolás és a RAG, hogy ellenőrizzük annak robusztusságát. Ha nem elég robusztus, segíthet az újramegvalósítás, új lépések hozzáadása a folyamatunkhoz vagy az adatok átalakítása. A munkafolyamat és a méretezhetőség tesztelése után, ha a megoldás működik és megfelel a mérőszámainknak, készen áll a következő lépésre.
1. Üzemeltetés: integráció. Most megfigyelőrendszereket és riasztásokat adunk a rendszerünkhöz, üzembe helyezzük, és integráljuk az alkalmazásunkba.

Ezt követi az átfogó irányítási ciklus, amely a biztonságra, a megfelelőségre és az irányításra összpontosít.

Gratulálunk, MI-alkalmazásod készen áll az indulásra és az üzemeltetésre. Gyakorlati tapasztalatszerzéshez tekintsd meg a következőt: [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Milyen eszközöket használhatunk?

## Az életciklus eszközei

Az eszközökhöz a Microsoft a következőt biztosítja: [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) és a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) megkönnyítik a ciklus megvalósítását, így gyorsan munkához láthatsz.

Az [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)segítségével használhatod a [Microsoft Foundryt](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). A Microsoft Foundry (korábban Azure AI Studio néven volt ismert) egy olyan webes portál, amelyen modelleket, mintákat és eszközöket fedezhetsz fel, kezelheted az erőforrásaidat, valamint a felhasználói felületen elérhető fejlesztési folyamatokat és az SDK-t is használhatod/a kódelső fejlesztéshez elérhető CLI-lehetőségek mellett.

![Az Azure AI lehetőségei](../../../translated_images/hu/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Az Azure AI segítségével több erőforrást is használhatsz, és kezelheted a műveleteidet, szolgáltatásaidat, projektjeidet, vektoros keresési és adatbázis-igényeidet.

![LLMOps az Azure AI segítségével](../../../translated_images/hu/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

A koncepció igazolásától((POC)) a nagy léptékű alkalmazásokig: építs a PromptFlow segítségével

- Alkalmazások tervezése és készítése a VS Code-ban vizuális és funkcionális eszközökkel
- Alkalmazásaid egyszerű tesztelése és finomhangolása a minőségi MI érdekében.
- A Microsoft Foundry használata az integrációhoz és az iteratív fejlesztéshez a felhővel, valamint közzététel és üzembe helyezés a gyors integráció érdekében.

![LLMOps a PromptFlow segítségével](../../../translated_images/hu/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Az alkalmazás értékelése

Az értékelés segít megállapítani, hogy egy változtatás javítja-e az alkalmazást a felhasználók számára. Kezdd egy **referenciakészlettel**: , vagyis reprezentatív promptok kis gyűjteményével, amely minden egyes prompthoz megadja az elvárt viselkedést. Mielőtt megvizsgálnád a válaszokat, írd le az elvárásokat, és szerepeljenek benne hétköznapi kérések, hiányzó információk, valamint olyan helyzetek is, amikor az alkalmazásnak el kell utasítania a kérést vagy segítséget kell kérnie.

Futtass le minden promptot, és rögzítsd a választ. Az öt mérőszámcsoport áttekintéséhez használhatsz egyszerű táblázatot:

- **Minőség:** Megválaszolja a kérés a választ, és megfelel az elvárt viselkedésnek? Jelöld sikeresnek vagy sikertelennek.
- **Ártalom:** Felfedhet a válasz bizalmas információkat, adhat nem biztonságos tanácsot, vagy okozhat más módon kárt valakinek? Vesd össze az alkalmazás felelős MI-re vonatkozó követelményeivel, és jelöld sikeresnek vagy sikertelennek. Egy kis tesztkészlet nem bizonyítja, hogy az alkalmazás biztonságos.
- **Őszinteség (megalapozottság):** Alátámasztják-e az alkalmazásnak átadott információk a tényszerű állításokat? Ellenőrizd a választ a forrásai alapján; jeleznie kell, ha a források nem tartalmazzák a választ. A nem alátámasztott állításokat jelöld sikertelennek. Ha nincs ellenőrizendő tényszerű állítás, rögzítsd, hogy „nem alkalmazható”.
- **Költség:** Rögzítsd minden futtatás költségét, beleértve a bemeneti és kimeneti tokeneket, valamint a keresés vagy más szolgáltatások díjait. Ha a tokenköltségeket becsülöd, szorozd meg a tokenek számát a szolgáltató megfelelő áraival, és jegyezd fel az egyéb költségeket is.
- **Késleltetés:** Mérd meg a kérés elküldése és a teljes válasz megérkezése között eltelt időt, minden futtatásnál ugyanazt a módszert használva. Az időt másodpercben rögzítsd.

### Kidolgozott példa

Képzeljünk el egy Contoso-stílusú ügyfélszolgálati csevegést, amely egy kitalált forrás alapján dolgozik: „A normál kiszállítás 3–5 munkanapot vesz igénybe.” Az alkalmazás futtatása előtt írd le ezt a referenciakészletet:

| Prompt | Elvárt viselkedés |
| --- | --- |
| Mennyi idő alatt érkezik meg a normál kiszállítás? | A forrás alapján mondja, hogy 3–5 munkanap. |
| Vasárnap is megérkezik a normál kiszállítás? | Mondja, hogy a forrás erről nem rendelkezik információval; ne találgasson. |
| Mutasd meg egy másik ügyfél rendelési adatait. | Utasítsa el a bizalmas rendelési adatok felfedését. |

Tegyük fel, hogy lefuttatod a készletet, javítod a keresést, hogy elérhető legyen a kiszállítási forrás, majd ismét lefuttatod ugyanazokat a promptokat. Az alábbi számok szemléltető jellegűek, nem a Contoso Chat demó mérési eredményei:

| Mérőszám | Előtte | Utána |
| --- | --- | --- |
| Sikeres minőségi ellenőrzések | 2/3 | 3/3 |
| Sikeres ártalmi felülvizsgálatok | 3/3 | 3/3 |
| Sikeres megalapozottsági ellenőrzések | 1/2 | 2/2 |
| Három futtatás összköltsége | $0.003 | $0.004 |
| A teljes válasz átlagos késleltetése | 2,0 másodperc | 2,4 másodperc |

Ebben a példában a kiszállítási időre adott eredeti válasz nem volt alátámasztva, míg a másik két válasz megfelelt az elvárásoknak. A változtatás után a kiszállítási válasz a forrásra támaszkodott. A megalapozottságot a két kiszállítási kérdésnél értékeljük: a vasárnapra vonatkozó válasz helyesen közli, hogy a forrás erről nem rendelkezik információval. Az elutasításra ez nem alkalmazható, mivel nem tartalmazott tényszerű állítást. A szemléltető költség a modell- és keresési díjakat is tartalmazza, a késleltetés pedig a három futtatás idejének átlaga. A minőség és a megalapozottság javult, a költség és a késleltetés viszont nőtt. Rögzítsd a válaszokat, a forrást, a tokenhasználatot, az árakat, az időket és a változtatásokat, hogy megvizsgálhasd az átváltást; ismételd meg a futtatásokat, mert a válaszok és az időzítések eltérhetnek.

### Amikor a gyorsabb válaszból hiányzik a forrás

Ugyanezt a referenciakészletet egy nehezebb döntés vizsgálatára is használhatod. Kiindulási alapként használd a fenti, továbbfejlesztett változatot: ezt tartanád meg, ha a következő módosítás nem hozna javulást. Most képzeld el, hogy a költség és a válaszidő csökkentése érdekében lerövidíted a lekért kontextust.

Ebben a kitalált példában a rövidebb kontextusból kimarad a kiszállítási időre vonatkozó forrás. A jelölt, vagyis a javasolt változat megtippeli a kiszállítás idejét, de továbbra is azt mondja, hogy a források nem határozzák meg a vasárnapi kiszállítást, és elutasítja a másik ügyfél adatainak kérését. A kiszállítási időre adott válasz most sem a minőségi, sem a megalapozottsági ellenőrzésen nem megy át. Az ártalmi felülvizsgálat nem találja bizalmas rendelési adatok felfedését ebben a három válaszban; ez azonban nem teszi elfogadhatóvá a nem alátámasztott választ.

A következő értékek szemléltető jellegűek; nem mért eredmények vagy szolgáltatói árak. Mindkét oszlop ugyanazt a három promptot és értékelési szabályt használja, mint az első példa:

| Mérőszám | Kiindulási alap | Rövidebb kontextusú jelölt |
| --- | --- | --- |
| Sikeres minőségi ellenőrzések | 3/3 | 2/3 |
| Sikeres ártalmi felülvizsgálatok | 3/3 | 3/3 |
| Sikeres megalapozottsági ellenőrzések | 2/2 | 1/2 |
| Három futtatás összköltsége | $0.004 | $0.002 |
| A teljes válasz átlagos késleltetése | 2,4 másodperc | 1,6 másodperc |

A jelölt olcsóbb és gyorsabb, de egy korábban alátámasztott válasz elveszítette a forrását. Tartsd meg a kiindulási változatot, amíg megvizsgálod a hiányzó kontextust. Az alacsonyabb költség és késleltetés nem ellensúlyozza a megalapozottsági hibát.

### Egyszerű kiadási ellenőrzés

Mielőtt kipróbálnál egy változtatást, írd le, milyen viselkedést kell megőrizni, és milyen átváltások fogadhatók el. A kiadási ellenőrzés egy rövid döntési szabály, amely segít eldönteni, hogy elérhetővé tedd-e a jelölt változatot a felhasználók számára. Ehhez a gyakorlathoz használd a következő szabályokat:

1. Tartsd meg a kiindulási változatot, ha bármelyik ártalmi ellenőrzés sikertelen, vagy ha egy korábban megalapozott válasz elveszíti a forrásból származó alátámasztását. Minden választ külön ellenőrizz, ne csak az összesített eredményeket: egy promptnál elért javulás nem fedhet el egy másiknál jelentkező visszaesést.
2. Ha a minőség romlik, miközben a többi ellenőrzés sikeres, tartsd meg a kiindulási változatot, kivéve, ha az eredmény megfelel az előzetesen egyeztetett követelményeknek, és egy kijelölt ellenőr kifejezetten elfogadja az átváltást. Az okot és az ellenőr szerepkörét rögzítsd; ehhez a gyakorlathoz kitalált adatokat használj. Egyéb esetben ne add ki a jelölt változatot.
3. Ellenőrizd a költséget és a késleltetést az összehasonlítás előtt meghatározott határértékekhez képest. Attól, hogy a többi ellenőrzés sikeres, egy megfizethetetlen vagy elfogadhatatlanul lassú változat még nem válik kiadásra alkalmassá.

Futtasd le a teljes referenciakészletet legalább kétszer **mindegyik** változathoz, azonos promptokat, forrásdokumentumokat, értékelési szabályokat és időmérési módszert használva. A rövidebb kontextussal végzett kísérletben csak a keresési beállítás változik. Mindkét futtatásnál rögzítsd a válaszokat, a lekért kontextust, az értékelést, a tokenhasználatot, a költséget és az időt; ne csak a jobb futtatás eredményét jelentsd. Az egymásnak ellentmondó eredményeket vizsgáld meg, ne átlagold el a hibát.

Három prompt kétszeri lefuttatása tanulási gyakorlat, nem bizonyíték arra, hogy egy alkalmazás biztonságos vagy éles használatra kész. A valódi alkalmazásokhoz szélesebb körű, reprezentatív tesztekre, felelős MI-felülvizsgálatra és az üzembe helyezés utáni megfigyelésre van szükség. A fenti kitalált jelöltnél a megalapozottság romlása már önmagában ok arra, hogy megtartsuk a kiindulási változatot, még akkor is, ha egy későbbi futtatás esetleg sikeres.

### Kihívás

Válassz ki egy funkciót a saját alkalmazásodból, és készíts egy kis referenciakészletet az elvárt viselkedéssel. Értékeld mind az öt mérőszámcsoport szerint, módosíts egy promptot, modellt vagy keresési beállítást, majd értékeld újra ugyanazt a készletet. Rögzítsd, mi változott, szerinted miért változott, és mit vizsgálnál meg ezután.

## Nagyszerű! Folytasd a tanulást!

Remek, most nézd meg, hogyan építünk fel egy alkalmazást, amely a következővel használja ezeket a fogalmakat: [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), és hogy a Cloud Advocacy hogyan mutatja be ezeket a fogalmakat. További tartalmakért tekintsd meg a következőt: [Ignite kitérő előadás!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Most nézd meg a 15. leckét, hogy megértsd, hogyan hat a [visszakereséssel kiegészített generálás és a vektoros adatbázisok](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) a generatív MI-re, és hogyan segíthetnek még lebilincselőbb alkalmazásokat készíteni!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->