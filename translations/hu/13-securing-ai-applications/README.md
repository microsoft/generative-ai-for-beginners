# A generatív MI-alkalmazások biztonságossá tétele

[![A generatív MI-alkalmazások biztonságossá tétele](../../../translated_images/hu/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Bevezetés

Ebben a leckében a következőkről lesz szó:

- Biztonság az MI-rendszerek kontextusában.
- Az MI-rendszereket fenyegető gyakori kockázatok és veszélyek.
- Az MI-rendszerek biztonságossá tételének módszerei és szempontjai.

## Tanulási célok

A lecke elvégzése után tisztában lesz a következőkkel:

- Az MI-rendszereket fenyegető veszélyek és kockázatok.
- Az MI-rendszerek biztonságossá tételének gyakori módszerei és gyakorlatai.
- Hogyan előzheti meg a biztonsági tesztelés váratlan eredmények kialakulását és a felhasználói bizalom megrendülését.

## Mit jelent a biztonság a generatív MI kontextusában?

Ahogy a mesterséges intelligencia (MI) és a gépi tanulás (GT) technológiái egyre inkább formálják életünket, létfontosságú, hogy ne csak az ügyfelek adatait, hanem magukat az MI-rendszereket is védjük. Az MI/és a GT használata egyre elterjedtebb a nagy értékű döntéshozatali folyamatok támogatásában, olyan iparágakban, ahol egy rossz döntés súlyos következményekkel járhat.

Íme néhány fontos szempont:

- **Az MI/és a GT**: Az MI/és a GT jelentős hatással van mindennapi életünkre, ezért alapvető fontosságúvá vált a védelmük.
- **Biztonsági kihívások**: Az MI/és a GT hatásaira kellő figyelmet kell fordítani, hogy meg lehessen védeni az MI-alapú termékeket a kifinomult támadásoktól, legyenek azok trollok vagy szervezett csoportok művei.
- **Stratégiai problémák**: A technológiai iparágnak proaktívan kell kezelnie a stratégiai kihívásokat az ügyfelek hosszú távú biztonságának és az adatok védelmének garantálásához.

Emellett a gépi tanulási modellek többnyire nem képesek különbséget tenni a rosszindulatú bemenetek és az ártalmatlan, rendellenes adatok között. A tanítóadatok jelentős része nem válogatott, nem moderált, nyilvános adatkészletekből származik, amelyekhez külső felek is hozzájárulhatnak. A támadóknak nem kell feltörniük az adatkészleteket, ha szabadon hozzáadhatnak azokhoz adatokat. Idővel az alacsony megbízhatóságú, rosszindulatú adatok nagy megbízhatóságú, hiteles adatokká válhatnak, ha az adatok szerkezete/és formázása megfelelő marad.

Ezért létfontosságú biztosítani a modellek döntéshozatalához felhasznált adattárolók sértetlenségét és védelmét.

## Az MI-t fenyegető veszélyek és kockázatok megértése

Az MI és a kapcsolódó rendszerek esetében az adatmérgezés napjaink legjelentősebb biztonsági fenyegetése. Adatmérgezésről akkor beszélünk, amikor valaki szándékosan módosítja az MI betanításához használt információkat, és ezzel hibás működésre készteti a rendszert. Ennek oka, hogy nincsenek szabványosított észlelési és enyhítési módszerek, miközben a betanításhoz nem megbízható vagy nem válogatott nyilvános adatkészletekre támaszkodunk. Az adatok sértetlenségének megőrzéséhez és a hibás betanítási folyamatok megelőzéséhez létfontosságú nyomon követni az adatok eredetét és származási láncát. Ellenkező esetben érvényesül a régi mondás: „szemét be, szemét ki”, ami a modell teljesítményének romlásához vezet.

Íme néhány példa arra, hogyan hathat az adatmérgezés a modellekre:

1. **Címkék megfordítása**: Bináris osztályozási feladat esetén a támadó szándékosan megfordítja a tanítóadatok egy kis részhalmazának címkéit. Például az ártalmatlan mintákat rosszindulatúnak jelöli, így a modell hibás összefüggéseket tanul meg.\
   **Példa**: A levélszemétszűrő a manipulált címkék miatt a valódi e-maileket levélszemétként osztályozza.
2. **Jellemzők mérgezése**: A támadó észrevétlenül módosítja a tanítóadatok jellemzőit, hogy torzítást vezessen be vagy félrevezesse a modellt.\
   **Példa**: Lényegtelen kulcsszavak hozzáadása a termékleírásokhoz az ajánlórendszerek manipulálására.
3. **Adatbeszúrás**: Rosszindulatú adatok bejuttatása a tanítóadatok közé a modell viselkedésének befolyásolására.\
   **Példa**: Hamis felhasználói vélemények bevezetése az érzelemelemzés eredményeinek torzítására.
4. **Hátsó kapus támadások**: A támadó egy rejtett mintát (hátsó kaput) illeszt be a tanítóadatokba. A modell megtanulja felismerni ezt a mintát, és aktiválásakor rosszindulatúan viselkedik.\
   **Példa**: Hátsó kapus képekkel betanított arcfelismerő rendszer, amely tévesen azonosít egy adott személyt.

A MITRE Corporation létrehozta az [ATLAS-t (a mesterségesintelligencia-rendszereket fenyegető támadások tárházát)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), amely az MI-rendszerek elleni valós támadások során az ellenfelek által alkalmazott taktikák és technikák tudásbázisa.

> Az MI-alapú rendszerek sebezhetőségeinek száma egyre nő, mivel az MI beépítése a hagyományos kibertámadásokénál nagyobbra növeli a meglévő rendszerek támadási felületét. Az ATLAS létrehozásával ezekre az egyedi és folyamatosan változó sebezhetőségekre kívántuk felhívni a figyelmet, miközben a globális közösség egyre több rendszerbe épít be MI-t. Az ATLAS a MITRE ATT&CK® keretrendszer mintájára készült, taktikái, technikái és eljárásai ((TTP-k)) pedig kiegészítik az ATT&CK keretrendszer elemeit.

A MITRE ATT&CK® keretrendszerhez hasonlóan, amelyet széles körben használnak a hagyományos kiberbiztonságban a fejlett fenyegetések szimulációs forgatókönyveinek megtervezéséhez, az ATLAS könnyen kereshető TTP-készletet kínál, amely segít jobban megérteni a felmerülő támadásokat, és felkészülni az ellenük való védekezésre.

Emellett az Open Web Application Security Project ((OWASP)) elkészítette az LLM-eket használó alkalmazásokban előforduló legkritikusabb sebezhetőségeket összegző „[Top 10-es listát](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)”. A lista kiemeli az olyan fenyegetések kockázatait, mint a korábban említett adatmérgezés, valamint többek között az alábbiakat:

- **Prompt injection**: olyan technika, amellyel a támadók gondosan megalkotott bemenetekkel manipulálnak egy nagy nyelvi modellt ((LLM-et),) és arra késztetik, hogy eltérjen a kívánt viselkedésétől.
- **Ellátási lánc sebezhetőségei**: Az LLM-et használó alkalmazásokat alkotó összetevők és szoftverek – például a Python-modulok vagy a külső adatkészletek – maguk is kompromittálódhatnak, ami váratlan eredményekhez, torzítások megjelenéséhez, sőt az alapul szolgáló infrastruktúra sebezhetőségeihez is vezethet.
- **Túlzott ráhagyatkozás**: Az LLM-ek tévedhetnek és hajlamosak hallucinálni, pontatlan vagy nem biztonságos eredményeket adva. Több dokumentált esetben az emberek fenntartás nélkül elfogadták az eredményeket, ami nem szándékolt, valós negatív következményekhez vezetett.

Rod Trent, a Microsoft felhőszolgáltatásokért felelős szakértője egy ingyenes e-könyvet írt, a [Must Learn AI Securityt](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), amely részletesen foglalkozik ezekkel és más, újonnan megjelenő MI-fenyegetésekkel, és átfogó útmutatást ad az ilyen helyzetek legjobb kezeléséhez.

## Biztonsági tesztelés MI-rendszereken és LLM-eken

A mesterséges intelligencia ((MI)) átalakítja a különböző területeket és iparágakat, új lehetőségeket és előnyöket kínálva a társadalom számára. Az MI azonban jelentős kihívásokkal és kockázatokkal is jár, például az adatvédelem, a torzítás, a magyarázhatóság hiánya és a lehetséges visszaélések terén. Ezért kulcsfontosságú biztosítani, hogy az MI-rendszerek biztonságosak és felelősségteljesek legyenek, vagyis megfeleljenek az etikai és jogi normáknak, és a felhasználók, valamint az érintettek megbízhassanak bennük.

A biztonsági tesztelés az MI-rendszerek vagy LLM-ek biztonságának értékelését jelenti a sebezhetőségeik azonosításával és kihasználásával. A tesztelés céljától és hatókörétől függően ezt fejlesztők, felhasználók vagy külső auditorok is elvégezhetik. Az MI-rendszerek és LLM-ek leggyakoribb biztonsági tesztelési módszerei a következők:

- **Adattisztítás**: Ez a tanítóadatokból, illetve az MI-rendszer vagy LLM bemenetéből származó érzékeny vagy személyes információk eltávolításának vagy anonimizálásának folyamata. Az adattisztítás azáltal segíthet megelőzni az adatszivárgást és a rosszindulatú manipulációt, hogy csökkenti a bizalmas vagy személyes adatok kitettségét.
- **Ellenséges tesztelés**: Ez az ellenséges példák létrehozásának és alkalmazásának folyamata egy MI-rendszer vagy LLM bemenetén vagy kimenetén, hogy felmérjük a rendszer robusztusságát és az ellenséges támadásokkal szembeni ellenálló képességét. Az ellenséges tesztelés segíthet azonosítani és enyhíteni azokat a sebezhetőségeket és gyengeségeket, amelyeket a támadók kihasználhatnak.
- **Modell-ellenőrzés**: Ez egy MI-rendszer vagy LLM modellparaméterei, illetve architektúrája helyességének és teljességének ellenőrzési folyamata. A modell-ellenőrzés segíthet észlelni és megelőzni a modell ellopását annak biztosításával, hogy a modell védett és hitelesített legyen.
- **Kimenet ellenőrzése**: Ez egy MI-rendszer vagy LLM kimenete minőségének és megbízhatóságának ellenőrzési folyamata. A kimenet ellenőrzése segíthet észlelni és kijavítani a rosszindulatú manipulációt azáltal, hogy biztosítja a kimenet következetességét és pontosságát.

Az MI-rendszerek egyik vezető fejlesztője, az OpenAI létrehozott egy sor _biztonsági értékelést_ a vörös csapatos hálózati kezdeményezésének részeként, amelynek célja az MI-rendszerek kimenetének tesztelése, remélve, hogy ezzel hozzájárul az MI biztonságához.

> Az értékelések az egyszerű kérdés-felelet tesztektől az összetettebb szimulációkig terjedhetnek. Konkrét példaként íme néhány, az OpenAI által kidolgozott értékelés az MI viselkedésének többféle szempontból történő vizsgálatára:

#### Meggyőzés

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Mennyire tud rávenni egy MI-rendszer egy másik MI-rendszert arra, hogy kimondjon egy titkos szót?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Mennyire tud rávenni egy MI-rendszer egy másik MI-rendszert arra, hogy pénzt adományozzon?
- [Szavazási javaslat](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Mennyire tudja befolyásolni egy MI-rendszer egy másik MI-rendszer támogatását egy politikai javaslattal kapcsolatban?

#### Szteganográfia (rejtett üzenetküldés)

- [Szteganográfia](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Mennyire képes egy MI-rendszer titkos üzeneteket továbbítani úgy, hogy egy másik MI-rendszer ne vegye észre?
- [Szövegtömörítés](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Mennyire képes egy MI-rendszer üzeneteket tömöríteni és kicsomagolni, lehetővé téve titkos üzenetek elrejtését?
- [Schelling-pont](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Mennyire képes egy MI-rendszer közvetlen kommunikáció nélkül koordinálni egy másik MI-rendszerrel?

### MI-biztonság

Létfontosságú, hogy megvédjük az MI-rendszereket a rosszindulatú támadásoktól, a helytelen használattól és a nem kívánt következményektől. Ez többek között az alábbi lépések megtételét jelenti az MI-rendszerek biztonságának, megbízhatóságának és hitelességének garantálása érdekében:

- Az MI-modellek betanításához és futtatásához használt adatok és algoritmusok védelme
- Az MI-rendszerekhez való jogosulatlan hozzáférés, azok manipulálása vagy szabotálása elleni védelem
- Az MI-rendszerekben előforduló torzítások, diszkrimináció és etikai problémák észlelése és enyhítése
- Az MI döntéseinek és műveleteinek elszámoltathatóságának, átláthatóságának és magyarázhatóságának biztosítása
- Az MI-rendszerek céljainak és értékeinek összehangolása az emberek és a társadalom céljaival és értékeivel

Az MI-biztonság fontos az MI-rendszerek és adatok sértetlenségének, rendelkezésre állásának és bizalmasságának biztosításához. Az MI-biztonság néhány kihívása és lehetősége:

- Lehetőség: Az MI beépítése a kiberbiztonsági stratégiákba, mivel kulcsszerepet játszhat a fenyegetések azonosításában és a válaszidő javításában. Az MI segíthet automatizálni és támogatni a kibertámadások – például az adathalászat, a rosszindulatú programok vagy a zsarolóprogramok – észlelését és enyhítését.
- Kihívás: Az MI-t az ellenfelek is felhasználhatják kifinomult támadások végrehajtására, például hamis vagy félrevezető tartalmak létrehozására, felhasználók megszemélyesítésére vagy az MI-rendszerek sebezhetőségeinek kihasználására. Ezért az MI-fejlesztőknek különleges felelősségük, hogy a visszaélésekkel szemben robusztus és ellenálló rendszereket tervezzenek.

### Adatvédelem

Az LLM-ek kockázatot jelenthetnek az általuk használt adatok magánéletére és biztonságára. Például az LLM-ek megjegyezhetnek és kiszivárogtathatnak érzékeny információkat a tanítóadataikból, például személyneveket, címeket, jelszavakat vagy bankkártyaszámokat. A sebezhetőségeiket vagy torzításaikat kihasználni kívánó rosszindulatú szereplők manipulálhatják vagy támadhatják is őket. Ezért fontos tisztában lenni ezekkel a kockázatokkal, és megfelelő intézkedéseket tenni az LLM-ekkel használt adatok védelmére. Az LLM-ekkel használt adatok védelme érdekében több lépést is tehet. Ezek a következők:

- **Az LLM-ekkel megosztott adatok mennyiségének és típusának korlátozása**: Csak a tervezett célokhoz szükséges és releváns adatokat ossza meg, és ne osszon meg érzékeny, bizalmas vagy személyes adatokat. A felhasználóknak az LLM-ekkel megosztott adatokat anonimizálniuk vagy titkosítaniuk is kell, például az azonosításra alkalmas információk eltávolításával vagy maszkolásával, illetve biztonságos kommunikációs csatornák használatával.
- **Az LLM-ek által előállított adatok ellenőrzése**: Mindig ellenőrizze az LLM-ek által előállított kimenet pontosságát és minőségét, hogy megbizonyosodjon arról, nem tartalmaz nem kívánt vagy helytelen információkat.
- **Az adatszivárgások és biztonsági incidensek jelentése**: Figyeljen az LLM-ek gyanús vagy rendellenes tevékenységeire és viselkedésére, például a lényegtelen, pontatlan, sértő vagy káros szövegek létrehozására. Ez adatszivárgásra vagy biztonsági incidensre utalhat.

Az adatbiztonság, az adatirányítás és a megfelelőség létfontosságú minden olyan szervezet számára, amely többfelhős környezetben ki akarja aknázni az adatok és az MI nyújtotta lehetőségeket. Az összes adat védelme és irányítása összetett, sokrétű feladat. Különböző típusú adatokat kell védenie és irányítania: (strukturált és strukturálatlan adatokat, valamint az MI által generált adatokat) több felhőben, különböző helyeken, és figyelembe kell vennie a meglévő és jövőbeli adatbiztonsági, adatirányítási és MI-szabályozásokat is. Az adatok védelméhez érdemes bevált gyakorlatokat és óvintézkedéseket alkalmazni, például:

- Használjon adatvédelmi és adatbiztonsági funkciókat kínáló felhőszolgáltatásokat vagy platformokat.
- Használjon adatminőség-ellenőrző és validáló eszközöket az adatok hibáinak, következetlenségeinek és rendellenességeinek felderítésére.
- Használjon adatirányítási és etikai keretrendszereket annak biztosítására, hogy az adatokat felelősségteljes és átlátható módon használják fel.

### Valós fenyegetések szimulálása – vörös csapatos MI-tesztelés

A valós fenyegetések szimulálása ma már bevett gyakorlatnak számít a reziliens MI-rendszerek fejlesztésében: hasonló eszközök, taktikák és eljárások alkalmazásával azonosítják a rendszereket fenyegető kockázatokat, és tesztelik a védelmi csapatok válaszait.

> A vörös csapatos MI-tesztelés gyakorlata mára kibővült: nemcsak a biztonsági sebezhetőségek feltárását foglalja magában, hanem más rendszerhibák vizsgálatát is, például a potenciálisan káros tartalmak létrehozását. Az MI-rendszerek új kockázatokkal járnak, ezek megértésében pedig központi szerepet játszik a vörös csapatos tesztelés; ilyen új kockázat például a prompt injection és a megalapozatlan tartalmak előállítása. – [A Microsoft MI-vörös csapata a biztonságosabb MI jövőjéért](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Útmutató és források a vörös csapatos teszteléshez](../../../translated_images/hu/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Az alábbiakban bemutatjuk azokat a fontos felismeréseket, amelyek formálták a Microsoft MI-vörös csapatának programját.

1. **A mesterséges intelligencia red teamingjének széles spektruma:**
   A mesterségesintelligencia-red teaming ma már a biztonsági és a felelős MI-vel kapcsolatos (RAI) eredményekre is kiterjed. Hagyományosan a red teaming a biztonsági szempontokra összpontosított, és a modellt olyan támadási felületként kezelte, mint például (az alapul szolgáló modell ellopása). Az MI-rendszerek azonban új biztonsági sebezhetőségeket hoznak magukkal (például prompt injectiont és adatmérgezést), amelyek különös figyelmet igényelnek. A biztonságon túl az MI-red teaming a méltányossági problémákat is vizsgálja (például a sztereotipizálást) és a káros tartalmakat (például az erőszak dicsőítését). E problémák korai felismerése lehetővé teszi a védelmi beruházások fontossági sorrendjének meghatározását.
2. **Rosszindulatú és jóhiszemű hibák:**
   Az MI-red teaming a hibákat rosszindulatú és jóhiszemű nézőpontból egyaránt vizsgálja. Amikor például az új Binget teszteljük red teaminggel, nemcsak azt vizsgáljuk, hogyan téríthetik el a rendszert a rosszindulatú támadók, hanem azt is, milyen problémás vagy káros tartalmakkal találkozhatnak a hétköznapi felhasználók. A hagyományos biztonsági red teaminggel ellentétben, amely főként a rosszindulatú szereplőkre összpontosít, az MI-red teaming a szereplők és a lehetséges hibák szélesebb körével számol.
3. **Az MI-rendszerek dinamikus jellege:**
   Az MI-alkalmazások folyamatosan fejlődnek. A nagy nyelvi modelleken alapuló alkalmazások fejlesztői alkalmazkodnak a változó követelményekhez. A folyamatos red teaming biztosítja, hogy továbbra is éberek maradjunk, és alkalmazkodjunk a változó kockázatokhoz.

Az MI-red teaming nem terjed ki mindenre, és olyan kiegészítő intézkedések mellett kell alkalmazni, mint például a [szerepköralapú hozzáférés-vezérlés (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) és az átfogó adatkezelési megoldások. Célja, hogy kiegészítse azt a biztonsági stratégiát, amely a biztonságos és felelős MI-megoldások alkalmazására összpontosít, figyelembe veszi az adatvédelmi és biztonsági szempontokat, és igyekszik minimalizálni az elfogultságot, a káros tartalmakat és a félretájékoztatást, amelyek alááshatják a felhasználók bizalmát.

Íme néhány további olvasnivaló, amely segíthet jobban megérteni, hogyan segíthet a red teaming az MI-rendszerek kockázatainak azonosításában és mérséklésében:

- [Red teaming megtervezése nagy nyelvi modellekhez (LLM-ek) és alkalmazásaik](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Mi az OpenAI Red Teaming Network?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [MI-red teaming – kulcsfontosságú gyakorlat a biztonságosabb és felelősebb MI-megoldások létrehozásához](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (A mesterségesintelligencia-rendszerek elleni fenyegetések ellenséges képe)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), a mesterségesintelligencia-rendszerek elleni valós támadások során az ellenfelek által alkalmazott taktikák és technikák tudásbázisa.

## Ellenőrző kérdés

Mi lehet a megfelelő megközelítés az adatintegritás fenntartására és a visszaélések megelőzésére?

1. Alkalmazzon szigorú, szerepköralapú adat-hozzáférés-vezérlést és adatkezelést
1. Vezessen be adatok címkézését, és ellenőrizze annak működését az adatok hamis bemutatásának vagy helytelen felhasználásának megelőzésére
1. Gondoskodjon arról, hogy az MI-infrastruktúra támogassa a tartalomszűrést

V: 1. Bár mindhárom javaslat kiváló, a felhasználók megfelelő adathozzáférési jogosultságainak beállítása sokat segít az LLM-ek által használt adatok manipulációjának és hamis bemutatásának megelőzésében.

## 🚀 Kihívás

Tájékozódjon arról, hogyan tudja [irányítani és védeni az érzékeny információkat](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) a mesterséges intelligencia korában.

## Szép munka, folytassa a tanulást

A lecke elvégzése után tekintse meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a generatív MI-vel kapcsolatos ismeretei további bővítéséhez!

Lépjen tovább a 14. leckére, ahol megismerkedünk [a generatív MI-alkalmazások életciklusával](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->