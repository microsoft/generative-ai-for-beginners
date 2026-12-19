# Generatív mesterséges intelligenciával működő csevegőalkalmazások készítése

[![Generatív mesterséges intelligenciával működő csevegőalkalmazások készítése](../../../translated_images/hu/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(A lecke videójának megtekintéséhez kattintson a fenti képre)_

Most, hogy láttuk, hogyan készíthetünk szöveggeneráló alkalmazásokat, nézzük meg a csevegőalkalmazásokat.

A csevegőalkalmazások mindennapi életünk részévé váltak, és többet kínálnak az alkalmi beszélgetések lehetőségénél. Az ügyfélszolgálat, a műszaki támogatás, sőt a kifinomult tanácsadó rendszerek szerves részét képezik. Valószínűleg nem is olyan régen Ön is kapott segítséget egy csevegőalkalmazástól. Ahogy egyre fejlettebb technológiákat, például generatív MI-t integrálunk ezekbe a platformokba, a komplexitás és vele együtt a kihívások is növekednek.

Néhány kérdés, amelyre választ kell adnunk:

- **Az alkalmazás létrehozása**. Hogyan hozhatjuk létre hatékonyan, és hogyan integrálhatjuk zökkenőmentesen ezeket a MI-alapú alkalmazásokat konkrét felhasználási esetekhez?
- **Felügyelet**. Az üzembe helyezés után hogyan felügyelhetjük és biztosíthatjuk, hogy az alkalmazások a lehető legmagasabb minőségi szinten működjenek, mind a funkcionalitás, mind a következők betartása tekintetében: [a felelős MI hat alapelve](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Az automatizálás és a zökkenőmentes ember-gép interakciók által meghatározott korszakban egyre fontosabb megérteni, hogyan alakítja át a generatív MI a csevegőalkalmazások hatókörét, mélységét és alkalmazkodóképességét. Ez a lecke megvizsgálja azokat az architekturális szempontokat, amelyek támogatják ezeket az összetett rendszereket, bemutatja a területspecifikus feladatokra való finomhangolás módszereit, valamint értékeli a felelős MI-alkalmazás biztosítása szempontjából releváns mérőszámokat és megfontolásokat.

## Bevezetés

Ez a lecke a következőket tárgyalja:

- A csevegőalkalmazások hatékony létrehozásának és integrálásának technikái.
- Az alkalmazások testreszabásának és finomhangolásának módjai.
- Stratégiák és szempontok a csevegőalkalmazások hatékony felügyeletéhez.

## Tanulási célok

A lecke végére képes lesz:

- Ismertetni a csevegőalkalmazások meglévő rendszerekbe történő létrehozásával és integrálásával kapcsolatos megfontolásokat.
- Csevegőalkalmazásokat testre szabni konkrét felhasználási esetekhez.
- Azonosítani a MI-alapú csevegőalkalmazások minőségének hatékony felügyeletéhez és fenntartásához szükséges fő mérőszámokat és szempontokat.
- Biztosítani, hogy a csevegőalkalmazások felelősen használják a MI-t.

## A generatív MI integrálása a csevegőalkalmazásokba

A csevegőalkalmazások generatív MI-vel való továbbfejlesztése nem csupán arról szól, hogy okosabbá tegyük őket; az architektúrájuk, a teljesítményük és a felhasználói felületük optimalizálásáról is, hogy minőségi felhasználói élményt nyújtsanak. Ehhez meg kell vizsgálni az architekturális alapokat, az API-integrációkat és a felhasználói felülettel kapcsolatos szempontokat. Ez a szakasz átfogó útmutatást kíván nyújtani e komplex területek áttekintéséhez, akár meglévő rendszerekbe illeszti be az alkalmazásokat, akár önálló platformként építi fel őket.

A szakasz végére rendelkezni fog a csevegőalkalmazások hatékony létrehozásához és beépítéséhez szükséges szakértelemmel.

### Chatbot vagy csevegőalkalmazás?

Mielőtt belevágnánk a csevegőalkalmazások készítésébe, hasonlítsuk össze a „chatbotokat” és a „MI-alapú csevegőalkalmazásokat”, amelyek eltérő szerepet töltenek be és különböző funkciókat látnak el. A chatbot fő célja bizonyos párbeszédes feladatok automatizálása, például a gyakran ismételt kérdések megválaszolása vagy egy csomag nyomon követése. Működését jellemzően szabályalapú logika vagy összetett MI-algoritmusok vezérlik. Ezzel szemben a MI-alapú csevegőalkalmazás sokkal tágabb környezetet kínál, amely a digitális kommunikáció különböző formáit, például az emberi felhasználók közötti szöveges, hang- és videocsevegéseket teszi lehetővé. Meghatározó jellemzője egy olyan generatív MI-modell integrációja, amely árnyalt, emberi jellegű beszélgetéseket szimulál, és sokféle bemenet, valamint kontextuális jelzés alapján hoz létre válaszokat. A generatív MI-alapú csevegőalkalmazás nyílt témájú beszélgetésekben vehet részt, alkalmazkodhat a beszélgetés változó kontextusához, sőt kreatív vagy összetett párbeszédet is létrehozhat.

Az alábbi táblázat bemutatja a főbb különbségeket és hasonlóságokat, hogy megértsük a digitális kommunikációban betöltött egyedi szerepüket.

| Chatbot                               | Generatív MI-alapú csevegőalkalmazás |
| ------------------------------------- | -------------------------------------- |
| Feladatorientált és szabályalapú           | Kontextusérzékeny                          |
| Gyakran nagyobb rendszerekbe integrálják  | Egy vagy több chatbotot is tartalmazhat      |
| A programozott funkciókra korlátozódik       | Generatív MI-modelleket alkalmaz      |
| Specializált és strukturált interakciók | Nyílt témájú beszélgetésekre is képes     |

### Előre elkészített funkciók használata SDK-kkal és API-kkal

Csevegőalkalmazás készítésekor első lépésként érdemes felmérni, hogy mi áll már rendelkezésre. Az SDK-k és API-k használata a csevegőalkalmazások létrehozásához számos okból előnyös stratégia. A jól dokumentált SDK-k és API-k integrálásával stratégiailag megalapozza az alkalmazás hosszú távú sikerét, és kezeli a skálázhatósággal, valamint a karbantartással kapcsolatos kérdéseket.

- **Felgyorsítja a fejlesztési folyamatot és csökkenti a ráfordítást**: Ha az előre elkészített funkciókra támaszkodik, és nem maga építi fel őket költséges módon, az alkalmazás más, esetleg fontosabb részeire, például az üzleti logikára összpontosíthat.
- **Jobb teljesítmény**: Ha a funkciókat a semmiből építi fel, előbb-utóbb felteszi magának a kérdést: „Hogyan skálázható? Képes kezelni az alkalmazás a felhasználók számának hirtelen növekedését?” A jól karbantartott SDK-k és API-k gyakran beépített megoldásokat kínálnak ezekre a problémákra.
- **Egyszerűbb karbantartás**: A frissítések és fejlesztések könnyebben kezelhetők, mivel a legtöbb API és SDK esetében elegendő frissíteni egy könyvtárat, amikor megjelenik annak újabb verziója.
- **Hozzáférés a legkorszerűbb technológiához**: A kiterjedt adathalmazokon finomhangolt és betanított modellek használata természetesnyelv-feldolgozási képességekkel ruházza fel az alkalmazást.

Az SDK-k vagy API-k funkcióinak használatához általában engedélyt kell szerezni a szolgáltatások igénybevételére, ami gyakran egyedi kulccsal vagy hitelesítési tokennel történik. Nézzük meg, hogyan működik ez az OpenAI Python Library használatával. Ezt saját maga is kipróbálhatja az alábbi [OpenAI-jegyzetfüzetben](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) vagy az alábbi [Azure OpenAI Services-jegyzetfüzetben](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) ehhez a leckéhez.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

A fenti példa a GPT-5 mini modellt használja a Responses API-val a prompt feldolgozásához, de figyelje meg, hogy ehhez előbb be kell állítani az API-kulcsot. Ha nem állította volna be a kulcsot, hibaüzenetet kapna.

## Felhasználói élmény (UX)

A felhasználói élmény általános alapelvei a csevegőalkalmazásokra is érvényesek, de az alábbi további szempontok különösen fontosak az alkalmazásokban részt vevő gépi tanulási összetevők miatt.

- **A kétértelműség kezelésének lehetősége**: A generatív MI-modellek időnként kétértelmű válaszokat adnak. Hasznos lehet egy olyan funkció, amellyel a felhasználók pontosítást kérhetnek, ha ilyen problémával találkoznak.
- **A kontextus megőrzése**: A fejlett generatív MI-modellek képesek megjegyezni egy beszélgetés kontextusát, ami fontos előny lehet a felhasználói élmény szempontjából. Ha a felhasználók szabályozhatják és kezelhetik a kontextust, az javítja a felhasználói élményt, ugyanakkor magában hordozza az érzékeny felhasználói adatok megőrzésének kockázatát. Annak mérlegelése, hogy mennyi ideig tároljuk ezeket az adatokat – például megőrzési szabályzat bevezetésével –, egyensúlyt teremthet a kontextus megőrzésének igénye és az adatvédelem között.
- **Személyre szabás**: A MI-modellek tanulási és alkalmazkodási képessége révén személyre szabott élményt nyújthatnak a felhasználóknak. A felhasználói élmény olyan funkciókkal történő személyre szabása, mint a felhasználói profilok, nemcsak azt érezteti a felhasználóval, hogy megértik, hanem a konkrét válaszok megtalálását is segíti, így hatékonyabb és kielégítőbb interakciót eredményez.

A személyre szabás egyik példája az OpenAI ChatGPT „Egyéni utasítások” beállítása. Ez lehetővé teszi, hogy olyan információkat adjon meg magáról, amelyek fontos kontextust jelenthetnek a promptjaihoz. Íme egy példa az egyéni utasításra.

![Az egyéni utasítások beállításai a ChatGPT-ben](../../../translated_images/hu/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Ez a „profil” arra kéri a ChatGPT-t, hogy készítsen óravázlatot a láncolt listákról. Figyelje meg, hogy a ChatGPT figyelembe veszi: a felhasználó a tapasztalata alapján részletesebb óravázlatot igényelhet.

![Prompt a ChatGPT-ben láncolt listákról szóló óravázlat készítéséhez](../../../translated_images/hu/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### A Microsoft rendszerüzenet-keretrendszere nagy nyelvi modellekhez

[A Microsoft útmutatást adott](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) az LLM-ek válaszainak létrehozásakor használt hatékony rendszerüzenetek megfogalmazásához, négy területre bontva:

1. Annak meghatározása, hogy ki számára készült a modell, valamint a képességeinek és korlátainak megadása.
2. A modell kimeneti formátumának meghatározása.
3. A modell elvárt viselkedését bemutató konkrét példák megadása.
4. További viselkedési korlátok meghatározása.

### Akadálymentesség

Akár látási, hallási, mozgási vagy kognitív fogyatékossággal él a felhasználó, egy jól megtervezett csevegőalkalmazásnak mindenki számára használhatónak kell lennie. Az alábbi lista a különböző fogyatékossággal élő felhasználók hozzáférhetőségét javító konkrét funkciókat ismerteti.

- **Látássérülteknek szánt funkciók**: Nagy kontrasztú témák és átméretezhető szöveg, kompatibilitás képernyőolvasókkal.
- **Hallássérülteknek szánt funkciók**: Szövegfelolvasás és beszédfelismerés, vizuális jelzések a hangértesítésekhez.
- **Mozgáskorlátozottaknak szánt funkciók**: Billentyűzetes navigáció támogatása, hangvezérlés.
- **Kognitív fogyatékossággal élőknek szánt funkciók**: Egyszerűsített nyelvi beállítások.

## Testreszabás és finomhangolás területspecifikus nyelvi modellekhez

Képzeljen el egy olyan csevegőalkalmazást, amely érti a vállalata szakzsargonját, és előre látja azokat a konkrét kérdéseket, amelyeket a felhasználói gyakran feltesznek. Érdemes megemlíteni néhány megközelítést:

- **DSL-modellek használata**. A DSL a területspecifikus nyelv rövidítése. Egy adott területen betanított, úgynevezett DSL-modell segítségével megértheti az adott terület fogalmait és helyzeteit.
- **Finomhangolás alkalmazása**. A finomhangolás a modell további betanítása konkrét adatokkal.

## Testreszabás: DSL használata

Területspecifikus nyelvi modellek használata (DSL-modellek) fokozhatják a felhasználói elköteleződést, és speciális, kontextushoz illő interakciókat biztosíthatnak. Olyan modellről van szó, amelyet arra tanítottak be vagy hangoltak finomra, hogy megértsen és létrehozzon egy adott területhez, iparághoz vagy témához kapcsolódó szövegeket. A DSL-modellek használatának lehetőségei a saját modell nulláról történő betanításától a már létező modellek SDK-kon és API-kon keresztüli használatáig terjednek. További lehetőség a finomhangolás, amelynek során egy már előtanított modellt egy adott terület igényeihez igazítanak.

## Testreszabás: finomhangolás alkalmazása

A finomhangolást gyakran akkor veszik fontolóra, ha egy előtanított modell nem teljesít megfelelően egy specializált területen vagy egy konkrét feladatban.

Az orvosi kérdések például összetettek, és sok kontextust igényelnek. Amikor egy egészségügyi szakember diagnosztizál egy pácienst, számos tényezőt vesz figyelembe, például az életmódot vagy a meglévő betegségeket, és a diagnózis ellenőrzéséhez akár friss orvosi szakfolyóiratokat is felhasználhat. Ilyen árnyalt helyzetekben egy általános célú MI-alapú csevegőalkalmazás nem tekinthető megbízható forrásnak.

### Példa: orvosi alkalmazás

Képzeljen el egy olyan csevegőalkalmazást, amely kezelési irányelvekkel, gyógyszerkölcsönhatásokkal vagy a legújabb kutatási eredményekkel kapcsolatos gyors tájékoztatással segíti az egészségügyi szakembereket.

Egy általános célú modell alkalmas lehet alapvető orvosi kérdések megválaszolására vagy általános tanácsok adására, de a következő esetekben nehézségei lehetnek:

- **Nagyon specifikus vagy összetett esetek**. Például egy neurológus megkérdezheti az alkalmazástól: „Melyek a jelenlegi legjobb gyakorlatok a gyógyszerrezisztens epilepszia kezelésére gyermekeknél?”
- **A legújabb fejlemények ismeretének hiánya**. Egy általános célú modellnek nehézséget okozhat naprakész választ adni, amely figyelembe veszi a neurológia és a farmakológia legújabb fejleményeit.

Ilyen esetekben a modell specializált orvosi adathalmazzal történő finomhangolása jelentősen javíthatja annak képességét, hogy pontosabban és megbízhatóbban kezelje ezeket az összetett orvosi kérdéseket. Ehhez nagy és releváns adathalmazra van szükség, amely lefedi a megoldandó, területspecifikus kihívásokat és kérdéseket.

## Szempontok a kiváló minőségű, MI-vezérelt csevegési élményhez

Ez a szakasz ismerteti a „kiváló minőségű” csevegőalkalmazások kritériumait, amelyek közé tartozik a hasznosítható mérőszámok gyűjtése, valamint a MI-technológiát felelősen alkalmazó keretrendszer betartása.

### Fő mérőszámok

Az alkalmazás kiváló minőségű teljesítményének fenntartásához elengedhetetlen a fő mérőszámok és szempontok nyomon követése. Ezek a mérések nemcsak az alkalmazás működését biztosítják, hanem a MI-modell és a felhasználói élmény minőségét is értékelik. Az alábbi lista az alapvető, MI-vel kapcsolatos és felhasználóiélmény-mérőszámokat foglalja össze.

| Mérőszám                        | Meghatározás                                                                                                             | Megfontolandó szempontok a csevegőalkalmazás fejlesztője számára                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Üzemidő**                    | Azt méri, hogy az alkalmazás mennyi ideig működik és érhető el a felhasználók számára.                                              | Hogyan csökkenti az állásidőt?                                           |
| **Válaszidő**             | Az az idő, amely alatt az alkalmazás válaszol a felhasználó kérdésére.                                                          | Hogyan optimalizálhatja a lekérdezések feldolgozását a válaszidő javítása érdekében?           |
| **Precizitás**                 | A valódi pozitív előrejelzések aránya az összes pozitív előrejelzéshez viszonyítva                                     | Hogyan ellenőrzi a modell precizitását?                        |
| **Visszahívás (Érzékenység)**      | A valódi pozitív előrejelzések aránya a tényleges pozitív esetek számához viszonyítva                                               | Hogyan méri és javítja a visszahívást?                                  |
| **F1-pontszám**                  | A precizitás és a visszahívás harmonikus közepe, amely egyensúlyt teremt a kettő közötti kompromisszumban.                                   | Mi a célként kitűzött F1-pontszám? Hogyan teremt egyensúlyt a precizitás és a visszahívás között?  |
| **Perplexitás**                | Azt méri, hogy a modell által előre jelzett valószínűségi eloszlás mennyire illeszkedik az adatok tényleges eloszlásához. | Hogyan csökkenti a perplexitást?                                         |
| **Felhasználói elégedettségi mérőszámok** | Azt mérik, hogy a felhasználók hogyan ítélik meg az alkalmazást. Ezt gyakran felmérésekkel rögzítik.                                     | Milyen gyakran gyűjt visszajelzéseket a felhasználóktól? Hogyan alkalmazkodik ezek alapján? |
| **Hibaarány**                | Annak aránya, hogy a modell milyen gyakran hibázik a megértés vagy a kimenet létrehozása során.                                                 | Milyen stratégiákat alkalmaz a hibaarány csökkentésére?               |
| **Újratanítási ciklusok**         | Annak gyakorisága, hogy a modellt új adatok és ismeretek beépítésével frissítik.                                    | Milyen gyakran tanítja újra a modellt? Mi indít el egy újratanítási ciklust?   |
| **Anomáliadetektálás**         | A várt viselkedéstől eltérő, szokatlan mintázatok azonosítására szolgáló eszközök és technikák.                        | Hogyan reagál az anomáliákra?                                        |

### Felelős MI-gyakorlatok alkalmazása a csevegőalkalmazásokban

A Microsoft felelős MI-re vonatkozó megközelítése hat olyan alapelvet határoz meg, amelyeknek irányítaniuk kell a MI fejlesztését és használatát. Az alábbiakban bemutatjuk az alapelveket, azok meghatározását, valamint azokat a szempontokat, amelyeket a csevegőalkalmazás fejlesztőjének mérlegelnie kell, és amelyek miatt komolyan kell vennie ezeket.

| Alapelvek             | A Microsoft meghatározása                                | Megfontolandó szempontok a csevegőalkalmazás fejlesztője számára                                      | Miért fontos                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Méltányosság               | A mesterségesintelligencia-rendszereknek méltányosan kell bánniuk minden emberrel.            | Gondoskodjon arról, hogy a csevegőalkalmazás ne tegyen különbséget a felhasználói adatok alapján.  | Bizalmat és befogadást teremt a felhasználók körében, és segít elkerülni a jogi következményeket.                |
| Megbízhatóság és biztonság | A mesterségesintelligencia-rendszereknek megbízhatóan és biztonságosan kell működniük.        | Végezzen teszteket, és építsen be hibabiztos megoldásokat a hibák és kockázatok minimalizálása érdekében.         | Gondoskodik a felhasználói elégedettségről, és megelőzi az esetleges károkat.                                 |
| Adatvédelem és biztonság   | A mesterségesintelligencia-rendszereknek biztonságosnak kell lenniük, és tiszteletben kell tartaniuk a magánéletet.      | Alkalmazzon erős titkosítást és adatvédelmi intézkedéseket.              | Az érzékeny felhasználói adatok védelme és az adatvédelmi jogszabályok betartása érdekében.                         |
| Befogadás          | A mesterségesintelligencia-rendszereknek mindenkit támogatniuk kell, és ösztönözniük kell az emberek részvételét. | A felhasználói felület/és a felhasználói élmény legyen hozzáférhető és könnyen használható a sokféle célközönség számára. | Gondoskodik arról, hogy az alkalmazást az emberek szélesebb köre hatékonyan tudja használni.                   |
| Átláthatóság           | A mesterségesintelligencia-rendszereknek érthetőnek kell lenniük.                  | Biztosítson világos dokumentációt, és indokolja meg a mesterségesintelligencia-rendszer válaszait.            | A felhasználók nagyobb valószínűséggel bíznak egy rendszerben, ha értik, hogyan születnek a döntések. |
| Elszámoltathatóság         | Az embereknek felelősséget kell vállalniuk a mesterségesintelligencia-rendszerekért.          | Alakítson ki egyértelmű folyamatot a mesterségesintelligencia-rendszerek döntéseinek ellenőrzésére és javítására.     | Lehetővé teszi a folyamatos fejlesztést, valamint a hibák esetén szükséges korrekciós intézkedések megtételét.               |

## Feladat

Tekintse meg a [feladatot](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). A feladatok gyakorlatsorozaton vezetnek végig: az első csevegési utasítások futtatásától kezdve a szövegek osztályozásán és összefoglalásán át még sok mindenig. Ne feledje, hogy a feladatok különböző programozási nyelveken is elérhetők!

## Nagyszerű munka! Folytassa az utat

A lecke elvégzése után tekintse meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítse a generatív MI-vel kapcsolatos ismereteit!

Lépjen tovább a 8. leckére, és nézze meg, hogyan kezdhet [keresőalkalmazásokat építeni](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->