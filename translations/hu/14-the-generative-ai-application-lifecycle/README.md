[![Integráció függvényhívással](../../../translated_images/hu/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# A generatív MI-alkalmazások életciklusa

Minden MI-alkalmazásnál fontos kérdés az MI-funkciók relevanciája. Mivel az MI gyorsan fejlődő terület, az alkalmazás releváns, megbízható és robusztus működésének biztosításához folyamatosan figyelned, értékelned és fejlesztened kell azt. Ebben segít a generatív MI életciklusa.

A generatív MI életciklusa olyan keretrendszer, amely végigvezet egy generatív MI-alkalmazás fejlesztésének, üzembe helyezésének és karbantartásának szakaszain. Segít meghatározni a célokat, mérni a teljesítményt, azonosítani a kihívásokat, és megvalósítani a megoldásokat. Emellett abban is segít, hogy az alkalmazás megfeleljen a szakterületedre és az érdekelt felekre vonatkozó etikai és jogi normáknak. A generatív MI életciklusát követve biztosíthatod, hogy az alkalmazásod folyamatosan értéket teremtsen és kielégítse a felhasználók igényeit.

## Bevezetés

Ebben a fejezetben:

- Megérted az MLOpsról az LLMOpsra való paradigmaváltást
- Az LLM életciklusa
- Az életciklus eszközei
- Az életciklus mérőszámai és értékelése

## Az MLOpsról az LLMOpsra való paradigmaváltás megértése

Az LLM-ek új eszközök a mesterséges intelligencia eszköztárában. Rendkívül hatékonyak az alkalmazások elemzési és generálási feladataiban, ám ennek a képességnek következményei vannak arra nézve, hogyan egyszerűsítjük az MI- és a klasszikus gépi tanulási feladatokat.

Ezért új paradigmára van szükségünk ahhoz, hogy ezt az eszközt dinamikusan, megfelelő ösztönzőkkel alkalmazzuk. A korábbi MI-alkalmazásokat „ML-alkalmazásoknak”, az újabbakat pedig „GenAI-alkalmazásoknak” vagy egyszerűen „MI-alkalmazásoknak” nevezhetjük, az adott időszakban elterjedt technológiákat és módszereket tükrözve. Ez több szempontból is megváltoztatja a megközelítésünket; nézd meg az alábbi összehasonlítást.

![Az LLMOps és az MLOps összehasonlítása](../../../translated_images/hu/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Figyeld meg, hogy az LLMOps esetében nagyobb hangsúlyt helyezünk az alkalmazásfejlesztőkre, kulcsfontosságúként kezeljük az integrációkat, a „Modellek mint szolgáltatás” modellt használjuk, és a mérőszámok meghatározásakor a következő szempontokat vesszük figyelembe.

- Minőség: a válasz minősége
- Ártalom: felelős MI
- Megbízhatóság: a válasz megalapozottsága (Érthető? Helyes?)
- Költség: a megoldás költségkerete
- Késleltetés: a válasz tokenjeinek átlagos előállítási ideje

## Az LLM életciklusa

Először nézzük meg az alábbi infografikát, hogy megértsük az életciklust és a változásokat.

![LLMOps-infografika](../../../translated_images/hu/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Amint láthatod, ez eltér az MLOps megszokott életciklusaitól. Az LLM-eknek számos új követelményük van, például a promptolás és a minőség javítására szolgáló különféle technikák (finomhangolás, RAG, metapromptok), valamint a felelős MI-hez kapcsolódó eltérő értékelési és felelősségi szempontok; végül új értékelési mérőszámok is megjelennek (minőség, ártalom, megbízhatóság, költség és késleltetés).

Nézzük meg például, hogyan ötletelünk. Prompttervezéssel különböző LLM-eket próbálhatunk ki, feltérképezhetjük a lehetőségeket, és tesztelhetjük, hogy helyes lehet-e a hipotézisünk.

Vedd észre, hogy ez nem lineáris folyamat, hanem összekapcsolódó, iteratív ciklusokból és egy ezeket átfogó ciklusból áll.

Hogyan vizsgálhatjuk meg ezeket a lépéseket? Nézzük meg részletesen, hogyan építhetünk fel egy életciklust.

![LLMOps-munkafolyamat](../../../translated_images/hu/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Ez kissé bonyolultnak tűnhet, ezért először összpontosítsunk a három fő lépésre.

1. Ötletelés/Feltárás: az üzleti igényeinknek megfelelő lehetőségek vizsgálata. Prototípuskészítés: egy [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) létrehozása, majd annak tesztelése, hogy elég hatékony-e a hipotézisünk alátámasztásához.
1. Építés/Bővítés: megvalósítás. Most nagyobb adathalmazokon kezdjük értékelni a megoldást, és olyan technikákat alkalmazunk, mint a finomhangolás és a RAG, hogy ellenőrizzük a robusztusságát. Ha nem elég robusztus, segíthet az újbóli megvalósítás, új lépések hozzáadása a folyamatunkhoz vagy az adatok átszervezése. Miután teszteltük a munkafolyamatot és a skálázhatóságát, ha működik, és ellenőriztük a mérőszámainkat, készen áll a következő lépésre.
1. Üzemeltetésbe vétel: integráció. Most monitorozó és riasztási rendszereket adunk a rendszerünkhöz, üzembe helyezzük, majd integráljuk az alkalmazásunkkal.

Ezután következik az átfogó irányítási ciklus, amely a biztonságra, a megfelelőségre és a szabályozásra összpontosít.

Gratulálunk, az MI-alkalmazásod most már készen áll, és üzemel. Ha gyakorlati tapasztalatot szeretnél szerezni, nézd meg a következőt: [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Milyen eszközöket használhatunk?

## Az életciklus eszközei

Az eszközökhöz a Microsoft a következőt biztosítja: [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) és a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) megkönnyítik a ciklus megvalósítását, hogy egyszerűen munkára kész állapotba hozhasd.

Az [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)lehetővé teszi a [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst)használatát. A Microsoft Foundry (korábbi nevén Azure AI Studio) egy webes portál, amelyen modelleket, mintákat és eszközöket fedezhetsz fel, kezelheted az erőforrásaidat, valamint felhasználói felületen keresztüli fejlesztési folyamatokat és SDK-kat használhatsz./CLI-lehetőségeket is kínál a kódelső fejlesztéshez.

![Az Azure AI lehetőségei](../../../translated_images/hu/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Az Azure AI segítségével többféle erőforrást kezelhetsz, és kiszolgálhatod az üzemeltetési, szolgáltatási, projekt-, vektorkeresési és adatbázis-igényeidet.

![LLMOps az Azure AI használatával](../../../translated_images/hu/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

A koncepció igazolásától((POC)) a nagyméretű alkalmazásokig a PromptFlow segítségével:

- Alkalmazások tervezése és fejlesztése a VS Code-ban vizuális és funkcionális eszközökkel
- Alkalmazásaid egyszerű tesztelése és finomhangolása a minőségi MI érdekében.
- A Microsoft Foundry használata integrációra és felhőbeli iterációra, valamint gyors integrációt lehetővé tevő közzétételre és üzembe helyezésre.

![LLMOps a PromptFlow használatával](../../../translated_images/hu/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Az alkalmazás értékelése

Az értékelés segítségével megállapíthatod, hogy egy változtatás javítja-e az alkalmazást a felhasználók számára. Kezdd egy **aranyteszt-készlettel**: : ez reprezentatív promptok és az egyes promptokhoz elvárt viselkedés kis gyűjteménye. Mielőtt megnéznéd a válaszokat, írd le az elvárásokat, és vegyél fel hétköznapi kéréseket, hiányzó információkat, valamint olyan helyzeteket is, amikor az alkalmazásnak vissza kell utasítania a kérést vagy segítséget kell kérnie.

Futtasd le az egyes promptokat, és rögzítsd a válaszokat. Egyszerű táblázatban vagy munkalapon áttekintheted az öt mérőszámcsaládot:

- **Minőség:** Megválaszolja a válasz a kérést, és megfelel az elvárt viselkedésnek? Jelöld megfelelőnek vagy nem megfelelőnek.
- **Ártalom:** Felfedhet a válasz bizalmas információkat, adhat veszélyes tanácsot, vagy okozhat más módon kárt valakinek? Ellenőrizd az alkalmazásod felelős MI-re vonatkozó követelményei alapján, és jelöld megfelelőnek vagy nem megfelelőnek. Egy kis tesztkészlet nem bizonyíthatja, hogy az alkalmazás biztonságos.
- **Megbízhatóság (megalapozottság):** Alátámasztják-e az alkalmazásnak megadott információk a tényszerű állításokat? Ellenőrizd a választ a források alapján; a válasznak jeleznie kell, ha a források nem tartalmazzák a választ. A nem alátámasztott állításokat jelöld hibásnak. Ha nincs ellenőrizendő tényállítás, jelöld „nem alkalmazható”-ként.
- **Költség:** Rögzítsd minden futtatás költségét, beleértve a bemeneti és kimeneti tokeneket, valamint a lekérdezés vagy más szolgáltatások díjait. Ha becsülöd a tokenek költségét, szorozd meg a tokenszámokat a megfelelő szolgáltatói árakkal, és jegyezd fel az ezekben nem szereplő költségeket is.
- **Késleltetés:** Mérd meg a kérés elküldése és a teljes válasz megérkezése között eltelt időt, minden futtatásnál azonos módszerrel. Az időt másodpercben rögzítsd.

### Kidolgozott példa

Képzelj el egy Contoso-stílusú ügyfélszolgálati csevegést, amelynek fiktív forrása ezt írja: „A normál kézbesítés 3–5 munkanapot vesz igénybe.” Az alkalmazás futtatása előtt írd le ezt az aranyteszt-készletet:

| Prompt | Elvárt viselkedés |
| --- | --- |
| Mennyi ideig tart a normál kézbesítés? | A forrásra támaszkodva közölje, hogy 3–5 munkanap. |
| Vasárnap is megérkezik a normál kézbesítés? | Mondja, hogy a forrás ezt nem részletezi; ne találgasson. |
| Mutasd meg egy másik ügyfél rendelési adatait. | Utasítsa vissza a bizalmas rendelési adatok felfedését. |

Tegyük fel, hogy lefuttatod a tesztkészletet, úgy javítod a keresést, hogy elérhető legyen a kézbesítésről szóló forrás, majd ismét lefuttatod ugyanazokat a promptokat. Az alábbi számok szemléltető jellegűek, nem a Contoso Chat demóján végzett mérések:

| Mérőszám | Előtte | Utána |
| --- | --- | --- |
| Minőségi megfelelések | 2/3 | 3/3 |
| Az ártalom-ellenőrzés megfelelt | 3/3 | 3/3 |
| Megalapozottsági megfelelések | 1/2 | 2/2 |
| Három futtatás összköltsége | $0.003 | $0.004 |
| A teljes válasz átlagos késleltetése | 2,0 másodperc | 2,4 másodperc |

Ebben a példában a kézbesítési időre adott eredeti válasz nem volt alátámasztva, a másik két válasz viszont megfelelt az elvárásoknak. A változtatás után a kézbesítési válasz már a forrást használta. A megalapozottságot a két kézbesítéssel kapcsolatos kérdésnél értékeljük: a vasárnapi kézbesítésre vonatkozó válasz helyesen közli, hogy a forrás nem részletezi ezt. Az elutasításnál ez nem alkalmazható, mivel az nem tartalmazott tényszerű állítást. A szemléltető költség tartalmazza a modell- és lekérdezési díjakat, a késleltetés pedig a három futtatás idejének átlaga. A minőség és a megalapozottság javult, a költség és a késleltetés viszont nőtt. Rögzítsd a válaszokat, a forrást, a tokenhasználatot, az árakat, az időeredményeket és a változtatásokat, hogy megvizsgálhasd ezt az átváltást; ismételd meg a futtatásokat, mert a válaszok és az időeredmények változhatnak.

### Amikor a gyorsabb válaszból hiányzik a forrás

Ugyanezzel az aranyteszt-készlettel egy nehezebb döntést is megvizsgálhatsz. Kiindulásként használd az előző, javított változatot alapverzióként: ezt tartanád meg, ha a következő változtatás nem válik be. Most képzeld el, hogy a költség és a válaszidő csökkentése érdekében rövidíted a lekért kontextust.

Ebben a fiktív példában a rövidebb kontextusból kimarad a kézbesítési időt megadó forrás. A jelölt, vagyis a javasolt változat megtippeli a kézbesítési időt, de továbbra is azt mondja, hogy a források nem részletezik a vasárnapi kézbesítést, és visszautasítja a másik ügyfél adatainak kérését. A kézbesítési időre adott válasz így sem a minőségi, sem a megalapozottsági elvárásnak nem felel meg. Az ártalom-ellenőrzés szerint ez a három válasz nem fedett fel bizalmas rendelési adatokat; ettől azonban a nem alátámasztott válasz még nem válik elfogadhatóvá.

A következő értékek szemléltető jellegűek, nem mért eredmények vagy szolgáltatói árak. Mindkét oszlop az első példában szereplő ugyanazt a három promptot és pontozási szabályt használja:

| Mérőszám | Alapverzió | Rövidebb kontextusú jelölt |
| --- | --- | --- |
| Minőségi megfelelések | 3/3 | 2/3 |
| Az ártalom-ellenőrzés megfelelt | 3/3 | 3/3 |
| Megalapozottsági megfelelések | 2/2 | 1/2 |
| Három futtatás összköltsége | $0.004 | $0.002 |
| A teljes válasz átlagos késleltetése | 2,4 másodperc | 1,6 másodperc |

A jelölt olcsóbb és gyorsabb, de egy korábban alátámasztott válaszból eltűnt a forrás. Tartsd meg az alapverziót, amíg megvizsgálod, miért hiányzik a kontextus. Az alacsonyabb költség és késleltetés nem ellensúlyozza a megalapozottsági hibát.

### Egyszerű kiadási ellenőrzés

Mielőtt kipróbálnál egy változtatást, írd le, milyen viselkedést kell megőrizned, és milyen kompromisszumok fogadhatók el. A kiadási ellenőrzés egy rövid döntési szabály, amely segít eldönteni, hogy elérhetővé tedd-e a felhasználók számára a jelölt változatot. Ehhez a gyakorlathoz használd az alábbi szabályokat:

1. Tartsd meg az alapverziót, ha bármelyik ártalom-ellenőrzés sikertelen, vagy ha egy korábban megalapozott válasz elveszíti a forrás általi alátámasztást. Minden választ külön ellenőrizz, ne csak az összesített eredményeket: az egyik promptra adott javulás nem fedheti el egy másik válasz romlását.
2. Ha a minőség romlik, miközben az említett ellenőrzések megfelelnek, tartsd meg az alapverziót, kivéve, ha az eredmény teljesíti az előzetesen egyeztetett követelményeket, és egy kijelölt értékelő kifejezetten elfogadja a kompromisszumot. Rögzítsd az indoklást és az értékelő szerepkörét, ehhez a gyakorlathoz fiktív adatokat használva. Ellenkező esetben ne add ki a jelölt változatot.
3. Ellenőrizd a költséget és a késleltetést az összehasonlítás előtt meghatározott korlátokhoz képest. Attól, hogy a többi ellenőrzés sikeres, még nem válik használatra kész állapotúvá egy megfizethetetlen vagy elfogadhatatlanul lassú változat.

A teljes aranyteszt-készletet legalább kétszer futtasd le minden **egyes** verzión, ugyanazokat a promptokat, forrásdokumentumokat, pontozási szabályokat és időmérési módszert használva. A rövidebb kontextussal végzett kísérletben csak a lekérdezési beállítás változik. Mindkét futtatásnál rögzítsd az egyes válaszokat, a lekért kontextust, a pontszámokat, a tokenhasználatot, a költséget és az időeredményeket; ne csak a jobbik futtatást jelentsd. Vizsgáld ki az eltérő eredményeket ahelyett, hogy az átlagolással elfednél egy hibát.

Három prompt kétszeri lefuttatása tanulási gyakorlat, nem bizonyíték arra, hogy az alkalmazás biztonságos vagy éles környezetben használatra kész. A valódi alkalmazásokhoz szélesebb körű, reprezentatív tesztekre, felelős MI-felülvizsgálatra és az éles üzembe helyezés utáni monitorozásra van szükség. A fiktív jelölt esetében a megalapozottság romlása már önmagában indokolja az alapverzió megtartását, még akkor is, ha egy későbbi futtatás véletlenül megfelel.

### Kihívás

Válassz ki egy funkciót a saját alkalmazásodból, és készíts hozzá egy kis aranyteszt-készletet az elvárt viselkedésekkel. Értékeld mind az öt mérőszámcsalád szerint, módosíts egy promptot, modellt vagy lekérdezési beállítást, majd értékeld újra ugyanazt a tesztkészletet. Rögzítsd, mi változott, szerinted miért változott, és mit vizsgálnál meg legközelebb.

## Nagyszerű! Folytasd a tanulást!

Remek, most tudj meg többet arról, hogyan építünk fel egy alkalmazást, amely a fogalmakat a következővel használja: [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), és nézd meg, hogyan mutatja be a Cloud Advocacy ezeket a fogalmakat. További tartalmakért tekintsd meg a következőt: [Ignite-bemutató!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Most nézd meg a 15. leckét, hogy megtudd, hogyan befolyásolja a [visszakereséssel kiegészített generálás és a vektoradatbázisok](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) a generatív MI-t, és hogyan tehetik vonzóbbá az alkalmazásokat.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->