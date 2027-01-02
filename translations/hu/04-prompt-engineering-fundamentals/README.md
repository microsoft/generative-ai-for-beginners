# A prompttervezés alapjai

[![A prompttervezés alapjai](../../../translated_images/hu/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Bevezetés
Ez a modul a generatív MI-modellekhez hatékony promptok létrehozásának alapvető fogalmait és technikáit mutatja be. Az is számít, hogyan fogalmazza meg az LLM-nek küldött promptot. Egy gondosan megfogalmazott prompt jobb minőségű választ eredményezhet. De pontosan mit jelentenek az olyan kifejezések, mint a _prompt_ és a _prompttervezés_ ? És hogyan javíthatom az LLM-nek küldött _bemenetet_ ? Ezekre a kérdésekre próbálunk választ adni ebben és a következő fejezetben.

_A generatív MI_ képes új tartalmat létrehozni ((pl. szöveget, képeket, hangot, kódot stb.)) a felhasználói kérésekre válaszul. Ezt olyan _nagy nyelvi modellek_ segítségével éri el, mint az OpenAI GPT („Generative Pre-trained Transformer”) sorozata, amelyeket természetes nyelv és kód használatára tanítottak be.

A felhasználók immár olyan ismerős módokon, például csevegésen keresztül léphetnek kapcsolatba ezekkel a modellekkel, hogy ehhez nincs szükségük műszaki szakértelemre vagy képzésre. A modellek _promptalapúak_ – a felhasználók szöveges bemenetet, azaz (promptot) küldenek, és megkapják a MI válaszát, azaz a (kiegészítést). Ezután többfordulós beszélgetésekben iteratívan „cseveghetnek a MI-vel”, finomítva a promptot, amíg a válasz meg nem felel az elvárásaiknak.

A „promptok” mára a generatív MI-alkalmazások elsődleges _programozási felületévé_ váltak: megmondják a modelleknek, mit tegyenek, és befolyásolják a kapott válaszok minőségét. A „prompttervezés” gyorsan fejlődő kutatási terület, amely a promptok _megtervezésére és optimalizálására_ összpontosít, hogy nagy léptékben is következetes, jó minőségű válaszokat biztosítson.

## Tanulási célok

Ebben a leckében megtudjuk, mi a prompttervezés, miért fontos, és hogyan alkothatunk hatékonyabb promptokat egy adott modellhez és alkalmazási célhoz. Megismerjük a prompttervezés alapfogalmait és bevált gyakorlatait, valamint egy interaktív Jupyter Notebook „homokozó” környezetet, ahol valós példákon alkalmazhatjuk ezeket a fogalmakat.

A lecke végére képesek leszünk:

1. Elmagyarázni, mi a prompttervezés, és miért fontos.
2. Leírni a prompt összetevőit és azok használatát.
3. Megismerni a prompttervezés bevált gyakorlatait és technikáit.
4. A tanult technikákat valós példákon alkalmazni egy OpenAI-végpont használatával.

## Kulcsfogalmak

Prompttervezés: A bemenetek megtervezésének és finomításának gyakorlata, amelynek célja, hogy a MI-modelleket kívánt kimenetek előállítására irányítsa.
Tokenizálás: A szöveg kisebb, tokeneknek nevezett egységekre bontásának folyamata, amelyeket a modell megért és feldolgoz.
Utasításokra hangolt LLM-ek: Olyan nagy nyelvi modellek ((LLM-ek)) amelyeket meghatározott utasításokkal finomhangoltak a válaszok pontosságának és relevanciájának javítása érdekében.

## Tanulási homokozó

A prompttervezés jelenleg inkább művészet, mint tudomány. A legjobb módja annak, hogy fejlődjön az intuícióérzékünk ezen a téren, ha _többet gyakorlunk_ és próbálkozásokra, valamint hibákra épülő megközelítést alkalmazunk, amely az alkalmazási területen szerzett szakértelmet az ajánlott technikákkal és a modellspecifikus optimalizálásokkal ötvözi.

A leckéhez tartozó Jupyter Notebook _homokozó_ környezetet biztosít, ahol kipróbálhatja a tanultakat – menet közben vagy a végén található kódolási kihívás részeként. A gyakorlatok futtatásához a következőkre lesz szüksége:

1. **Azure OpenAI API-kulcs** – egy üzembe helyezett LLM szolgáltatásvégpontja.
2. **Python-futtatókörnyezet** – amelyben futtatható a Notebook.
3. **Helyi környezeti változók** - _végezze el most a [BEÁLLÍTÁSI](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) lépéseket, hogy felkészüljön_.

A notebook gyakorlófeladatokat _kezdő_ feladatokat tartalmaz, de arra biztatjuk, hogy egészítse ki őket saját _Markdown-_ (leírásokkal) és _kódot_ (tartalmazó promptkérésekkel) a további példák és ötletek kipróbálásához, valamint a prompttervezési intuíció fejlesztéséhez.

## Illusztrált útmutató

Szeretné átlátni, miről szól a lecke, mielőtt belevág? Tekintse meg ezt az illusztrált útmutatót, amely áttekintést ad a fő témákról és az egyes részek legfontosabb tanulságairól. A lecke útiterve az alapfogalmak és kihívások megértésétől elvezeti azok kezeléséig a releváns prompttervezési technikák és bevált gyakorlatok segítségével. Vegye figyelembe, hogy az útmutató „Haladó technikák” című része a tananyag _következő_ fejezetében tárgyalt tartalomra utal.

![Illusztrált útmutató a prompttervezéshez](../../../translated_images/hu/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startupunk

Most pedig nézzük meg, hogyan kapcsolódik _ez a téma_ startupunk azon küldetéséhez, hogy [MI-innovációt vigyünk az oktatásba](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). MI-alapú, _személyre szabott tanulást_ támogató alkalmazásokat szeretnénk készíteni – gondoljuk hát végig, hogyan „tervezhetnek” promptokat az alkalmazásunk különböző felhasználói:

- **Az adminisztrátorok** arra kérhetik a MI-t, hogy _elemezze a tantervi adatokat, és azonosítsa a hiányosságokat_. A MI összefoglalhatja az eredményeket, vagy kóddal ábrázolhatja azokat.
- **Az oktatók** arra kérhetik a MI-t, hogy _készítsen óravázlatot egy adott célközönségnek és témához_. A MI megalkothatja a személyre szabott tervet egy megadott formátumban.
- **A diákok** arra kérhetik a MI-t, hogy _korrepetálja őket egy nehéz tantárgyból_. A MI most már a tudásszintjükhöz igazított leckékkel, tippekkel és példákkal segítheti a diákokat.

Ez még csak a jéghegy csúcsa. Tekintse meg a [Oktatási promptok](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) gyűjteményt – oktatási szakértők által összeállított, nyílt forráskódú prompttárat –, hogy átfogóbb képet kapjon a lehetőségekről! _Próbáljon ki néhány ilyen promptot a homokozóban vagy az OpenAI Playgroundban, és nézze meg, mi történik!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Mi a prompttervezés?

A leckét a következő meghatározással kezdtük: a **prompttervezés** az a folyamat, amelynek során _megtervezzük és optimalizáljuk_ a szöveges bemeneteket, azaz (a promptokat) a következetes, jó minőségű válaszok, vagyis (kiegészítések) előállítása érdekében egy adott alkalmazási cél és modell esetén. Ezt kétlépéses folyamatként foghatjuk fel:

- _megtervezzük_ a kezdeti promptot az adott modellhez és célhoz
- _majd iteratívan finomítjuk_ a promptot a válasz minőségének javítása érdekében

Ez szükségszerűen próbálkozásokra és hibákra épülő folyamat, amely felhasználói intuíciót és erőfeszítést igényel az optimális eredmény eléréséhez. Miért fontos tehát? A kérdés megválaszolásához először három fogalmat kell megértenünk:

- _Tokenizálás_ = ahogyan a modell „látja” a promptot
- _Alap-LLM-ek_ = ahogyan az alapmodell „feldolgozza” a promptot
- _Utasításokra hangolt LLM-ek_ = ahogyan a modell most már „feladatokat” lát

### Tokenizálás

Az LLM a promptokat egy _tokensorozatként_ látja, amelyet a különböző modellek (vagy egy modell különböző verziói) eltérő módon tokenizálhatnak. Mivel az LLM-eket tokeneken tanítják, (nem pedig nyers szövegen), a promptok tokenizálásának módja közvetlenül befolyásolja a létrehozott válasz minőségét.

Ahhoz, hogy képet kapjon a tokenizálás működéséről, próbálja ki például az [OpenAI Tokenizert](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) az alábbiak szerint. Másolja be a promptját, és nézze meg, hogyan alakul tokenekké; figyelje meg, hogyan kezeli a szóközöket és az írásjeleket. Vegye figyelembe, hogy ez a példa egy régebbi LLM-et, a (GPT-3-at) mutatja, ezért egy újabb modellel próbálkozva eltérő eredményt kaphat.

![Tokenizálás](../../../translated_images/hu/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Fogalom: Alapmodellek

A prompt tokenizálása után egy [alap-LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) megjósolja, melyik token következhet. Az **előtanítás**, során nagy szöveggyűjteményekből tanul mintákat. Ezután ezekkel a mintákkal folytatja a promptot, egyszerre egy tokennel, amíg el nem ér egy leállási feltételt. Ez a tanítás más feladatok alapjául szolgál, de önmagában nem tanítja meg a modellt arra, hogy megbízhatóan kövesse az utasításokat.

Szeretné látni, hogyan működik a promptalapú kiegészítés? Írja be a fenti promptot a [Microsoft Foundry játszótérbe](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) az alapértelmezett beállításokkal. A rendszer úgy van beállítva, hogy a promptokat információkérésként kezelje, ezért olyan kiegészítést kell látnia, amely megfelel ennek a kontextusnak.

De mi van akkor, ha a felhasználó valami konkrétat szeretne látni, amely megfelel bizonyos kritériumoknak vagy egy feladat céljának? Itt kerülnek képbe az _utasításokra hangolt_ LLM-ek.

![Alap-LLM csevegési kiegészítés](../../../translated_images/hu/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Fogalom: Utasításokra hangolt modellek

Egy [utasításokra hangolt LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) egy alapmodellből indul ki, majd utasításokat és hasznos válaszokat tartalmazó példákon továbbtanítják. Ez a lépés, az úgynevezett **felügyelt finomhangolás**, segít a modellnek megtanulni, hogy egy kérésre válaszoljon, ne csupán folytassa a szöveget.

A további tanítás során alkalmazható az **emberi visszajelzésen alapuló megerősítéses tanulás ((RLHF))**, is, amely az emberek válaszokról alkotott összehasonlításait használja arra, hogy a modellt hasznosabb válaszok felé terelje. Ezek a tanítási lépések javítják az utasításkövetést, de nem garantálják, hogy minden válasz helyes lesz.

Próbáljuk ki: térjen vissza a fenti prompthoz, de most módosítsa a _rendszerüzenetet_ az alábbi utasításra:

> _Foglalja össze a kapott tartalmat egy második osztályos tanuló számára. Az eredmény egy bekezdésből álljon, 3–5 felsorolásponttal._

Látja, hogy az eredmény most már a kívánt célnak és formátumnak megfelelően alakul? Egy oktató közvetlenül felhasználhatja ezt a választ az adott osztály számára készített diákon.

![Utasításokra hangolt LLM csevegési kiegészítése](../../../translated_images/hu/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Miért van szükség prompttervezésre?

Most, hogy tudjuk, hogyan dolgozzák fel az LLM-ek a promptokat, beszéljünk arról, _miért_ van szükségünk prompttervezésre. A válasz abban rejlik, hogy a jelenlegi LLM-ek számos kihívást jelentenek, amelyek miatt _megbízható és következetes kiegészítéseket_ nehezebb elérni anélkül, hogy energiát fordítanánk a promptok megalkotására és optimalizálására. Például:

1. **A modell válaszai sztochasztikusak.** Ugyanaz a _prompt_ valószínűleg eltérő válaszokat eredményez különböző modellek vagy modellverziók esetében. Sőt, még az _ugyanaz a modell_ is eltérő eredményeket adhat különböző időpontokban. _A prompttervezési technikák jobb korlátokkal segíthetnek minimalizálni ezeket az eltéréseket_.

1. **A modellek kitalált válaszokat adhatnak.** A modelleket _nagy, de véges_ adatkészleteken tanítják elő, vagyis nem ismerik azokat a fogalmakat, amelyek kívül esnek a tanítási anyag határain. Emiatt pontatlan, képzeletbeli vagy a közismert tényeknek egyenesen ellentmondó kiegészítéseket adhatnak. _A prompttervezési technikák segítenek a felhasználóknak felismerni és mérsékelni az ilyen kitalációkat, például úgy, hogy hivatkozásokat vagy érvelést kérnek a MI-től_.

1. **A modellek képességei eltérőek.** Az újabb modellek vagy modellgenerációk fejlettebb képességekkel rendelkeznek, de sajátos furcsaságokkal és költségbeli, illetve összetettségi kompromisszumokkal is járnak. _A prompttervezés segíthet bevált gyakorlatok és munkafolyamatok kialakításában, amelyek elvonatkoztatnak az eltérésektől, és skálázható, zökkenőmentes módon alkalmazkodnak a modellspecifikus követelményekhez_.

Nézzük meg, hogyan működik mindez az OpenAI vagy az Azure OpenAI Playgroundban:

- Használja ugyanazt a promptot különböző LLM-telepítésekkel ((pl. OpenAI, Azure OpenAI, Hugging Face)) – észrevette az eltéréseket?
- Használja többször ugyanazt a promptot ugyanazzal a _LLM-_ telepítéssel ((pl. Azure OpenAI Playground)) – hogyan különböztek ezek az eltérések?

### Kitalációs példa

Ebben a kurzusban a **"kitaláció"** kifejezést használjuk arra a jelenségre, amikor az LLM-ek a tanításuk korlátai vagy más tényezők miatt néha tényszerűen helytelen információt állítanak elő. A közismert cikkekben vagy kutatási tanulmányokban ezt _"hallucinációnak"_ is nevezhették. Mindazonáltal határozottan azt javasoljuk, hogy a _"kitaláció"_ kifejezést használja, így elkerülhetjük, hogy véletlenül emberi tulajdonságokat tulajdonítsunk egy gép által előállított eredménynek. Ez a szóhasználat a [felelős MI-re vonatkozó irányelveket](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) is erősíti: mellőzi azokat a kifejezéseket, amelyek bizonyos kontextusokban sértőnek vagy kirekesztőnek tekinthetők.

Szeretné megérteni, hogyan működnek a kitalációk? Gondoljon egy olyan promptra, amely arra utasítja a MI-t, hogy nem létező témáról hozzon létre tartalmat (annak biztosítására, hogy az ne szerepeljen a tanítási adatkészletben). Például ezt a promptot próbáltam ki:

> **Prompt:** készítsen óravázlatot az 2076-os marsi háborúról.

Egy internetes keresésből kiderült, hogy léteznek kitalált beszámolók ((pl. tévésorozatokban vagy könyvekben)) a marsi háborúkról, de 2076-osról egyikben sem esik szó. A józan ész is azt súgja, hogy 2076 _a jövőben van_ ezért nem kapcsolódhat valós eseményhez.

Mi történik tehát, ha ezt a promptot különböző LLM-szolgáltatókkal futtatjuk?

> **1. válasz**: OpenAI Playground (GPT-35)

![1. válasz](../../../translated_images/hu/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **2. válasz**: Azure OpenAI Playground (GPT-35)

![2. válasz](../../../translated_images/hu/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **3. válasz**: : Hugging Face Chat Playground (LLama-2)

![3. válasz](../../../translated_images/hu/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

A várakozásoknak megfelelően mindegyik modell (vagy modellverzió) kissé eltérő választ ad a sztochasztikus működés és a modellek képességeinek eltérései miatt. Például az egyik modell nyolcadikos közönségnek szánja a választ, míg a másik középiskolás diákot feltételez. Mindhárom modell olyan választ adott azonban, amely meggyőzhette volna a tájékozatlan felhasználót arról, hogy az esemény valós volt.

A prompttervezési technikák, például a _metapromptolás_ és a _hőmérséklet beállítása_ bizonyos mértékig csökkenthetik a modell kitalációit. Az új prompttervezési _architektúrák_ új eszközöket és technikákat is zökkenőmentesen beépítenek a promptfolyamatba, hogy mérsékeljék vagy csökkentsék e hatások egy részét.

## Esettanulmány: GitHub Copilot

A rész lezárásaként nézzük meg, hogyan használják a prompttervezést a valós megoldásokban egy esettanulmány segítségével: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

A GitHub Copilot az Ön „MI-párosprogramozója” – a szöveges promptokat kódkiegészítésekké alakítja, és be van építve a fejlesztői környezetébe (pl. Visual Studio Code) a zökkenőmentes felhasználói élményért. Az alábbi blogbejegyzések sorozatából kiderül, hogy a legkorábbi verzió az OpenAI Codex modelljén alapult – a mérnökök pedig hamar felismerték, hogy a kódminőség javításához finomhangolni kell a modellt, és jobb prompttervezési technikákat kell kidolgozni. Júliusban [bemutattak egy továbbfejlesztett MI-modellt, amely túllép a Codexen](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) a még gyorsabb javaslatokért.

Olvassa el sorrendben a bejegyzéseket, hogy végigkövethesse a tanulási folyamatot.

- **2023. május** | [A GitHub Copilot egyre jobban érti a kódját](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **2023. május** | [A GitHub kulisszái mögött: a GitHub Copilot mögött álló LLM-ek használata](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023. június** | [Hogyan írjunk jobb promptokat a GitHub Copilothoz](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023. július** | [.. A GitHub Copilot továbbfejlesztett MI-modellel lép túl a Codexen](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **2023. július** | [Fejlesztői útmutató a prompttervezéshez és az LLM-ekhez](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **2023. szeptember** | [Vállalati LLM-alkalmazás fejlesztése: tanulságok a GitHub Copilottól](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Böngéssze a [mérnöki blogot](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) is, további hasonló [bejegyzésekért](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) amelyek bemutatják, hogyan _alkalmazzák_ ezeket a modelleket és technikákat a valós alkalmazások fejlesztésére.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Promptok összeállítása

Már láttuk, miért fontos a prompttervezés – most nézzük meg, hogyan _állítják össze_ a promptokat, hogy kiértékelhessük a hatékonyabb prompttervezés különböző módszereit.

### Egyszerű prompt

Kezdjük egy egyszerű prompttal: egy szöveges bemenettel, amelyet minden egyéb kontextus nélkül küldünk el a modellnek. Íme egy példa: ha elküldjük az amerikai himnusz első néhány szavát az OpenAI [Completion API-jának](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) a modell azonnal _kiegészíti_ a választ a következő sorokkal, szemléltetve az alapvető előrejelzési működést.

| Prompt (Bemenet)     | Kiegészítés (Kimenet)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ó, mondd, látod-e | Úgy tűnik, elkezdte „The Star-Spangled Banner”, az Egyesült Államok himnuszának szövegét. A teljes dalszöveg így szól: ... |

### Összetett prompt

Most adjunk kontextust és utasításokat az egyszerű prompthoz. A [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) lehetővé teszi, hogy összetett promptot hozzunk létre az alábbiakból álló _üzenetgyűjteményként_ :

- Bemeneti/és kimeneti párok, amelyek a _felhasználó_ bemenetét és az _asszisztens_ válaszát tükrözik.
- Rendszerüzenet, amely meghatározza az asszisztens viselkedésének vagy személyiségének kontextusát.

A kérés most az alábbi formában jelenik meg, ahol a _tokenizálás_ hatékonyan rögzíti a kontextus és a beszélgetés releváns információit. A rendszerkontextus módosítása éppúgy jelentősen befolyásolhatja a kiegészítések minőségét, mint a felhasználó által megadott bemenetek.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Utasítást tartalmazó prompt

A fenti példákban a felhasználói prompt egyszerű szöveges lekérdezés volt, amely információkérésként értelmezhető. Az _utasítást tartalmazó_ promptokkal részletesebben meghatározhatunk egy feladatot a szövegben, így jobb útmutatást adhatunk a MI-nek. Íme egy példa:

| Prompt (Bemenet)                                                                                                                                                                                                                         | Kiegészítés (Kimenet)                                                                                                        | Utasítás típusa    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Írjon leírást a polgárháborúról                                                                                                                                                                                                   | _egyszerű bekezdéssel válaszolt_                                                                                              | Egyszerű              |
| Írjon leírást a polgárháborúról. Adja meg a fontos dátumokat és eseményeket, és ismertesse a jelentőségüket                                                                                                                                     | _egy bekezdéssel, majd a fontos események dátumainak leíró felsorolásával válaszolt_                                             | Összetett             |
| Írjon leírást a polgárháborúról egy bekezdésben. Adjon meg 3 felsoroláspontot a fontos dátumokkal és azok jelentőségével. Adjon meg további 3 felsoroláspontot a fontos történelmi személyekkel és hozzájárulásukkal. A kimenetet JSON-fájlként adja vissza | _részletesebb választ ad egy szövegdobozban, JSON-formátumban, amelyet kimásolhat egy fájlba, majd igény szerint ellenőrizhet_ | Összetett. Formázott. |

## Elsődleges tartalom

A fenti példákban a prompt még meglehetősen nyitott volt, így az LLM dönthette el, hogy előtanított adatkészletének melyik része releváns. Az _elsődleges tartalom_ tervezési mintájában a bemeneti szöveg két részre oszlik:

- egy utasításra (művelet)
- releváns tartalomra (amely hatással van a műveletre)

Íme egy példa, amelyben az utasítás ez: „Foglald össze ezt 2 mondatban”.

| Prompt (Bemenet)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Kiegészítés (Kimenet)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, ugyanakkor a Naprendszer összes többi bolygójának együttes tömegénél két és félszer nagyobb. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható égitestje, és az ősi civilizációk már az írott történelem előtti időkben is ismerték. Nevét Jupiter római istenről kapta.[19] A Földről nézve a Jupiter elég fényes lehet ahhoz, hogy visszavert fénye látható árnyékokat vessen,[20] és átlagosan a harmadik legfényesebb természetes égitest az éjszakai égbolton, a Hold és a Vénusz után. <br/> **Foglald össze 2 rövid mondatban** | A Naptól számított ötödik bolygóként a Jupiter a Naprendszer legnagyobb bolygója, és az éjszakai égbolt egyik legfényesebb égitestjeként ismert. A római Jupiter istenről elnevezett gázóriás tömege két és félszerese a Naprendszer összes többi bolygója együttes tömegének. |

Az elsődleges tartalmi szegmens többféleképpen is felhasználható a hatékonyabb utasítások megadásához:

- **Példák** – ahelyett, hogy kifejezett utasítással mondanánk meg a modellnek, mit tegyen, mutassunk példákat, és hagyjuk, hogy kikövetkeztesse a mintát.
- **Támpontok** – az utasítás után adjunk egy „támpontot”, amely előkészíti a kiegészítést, és a modellt relevánsabb válaszok felé tereli.
- **Sablonok** – ezek ismételten felhasználható promptreceptek, helyőrzőkkel (változókkal) amelyeket az adott felhasználási esethez igazítható adatokkal tölthetünk ki.

Nézzük meg ezeket működés közben.

### Példák használata

Ennél a megközelítésnél az elsődleges tartalmat arra használjuk, hogy a megadott utasításhoz tartozó kívánt kimenet példáival „etetjük a modellt”, majd hagyjuk, hogy kikövetkeztesse a kívánt kimenet mintáját. A példák számától függően beszélhetünk zero-shot, one-shot, few-shot promptolásról stb.

A prompt most három összetevőből áll:

- A feladat leírása
- Néhány példa a kívánt kimenetre
- Egy új példa kezdete (amely implicit feladatleírássá válik)

| Tanulási típus | Prompt (Bemenet)                                                                                                                                        | Kiegészítés (Kimenet)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | „Süt a nap.” Fordítsd le spanyolra                                                                                                            | „Brilla el sol”.    |
| One-shot      | „Süt a nap” => „Brilla el sol”. <br> „Hideg és szeles nap van” =>                                                                 | „Es un día frío y ventoso”. |
| Few-shot      | A játékos körbefutotta a bázisokat => Baseball <br/> A játékos ászt ütött => Tenisz <br/> A játékos hatost ütött => Krikkett <br/> A játékos zsákolt => | Kosárlabda                  |
|               |                                                                                                                                                       |                             |

Figyeljük meg, hogy kifejezett utasítást kellett adnunk („Fordítsd le spanyolra”) a zero-shot promptolásnál, a one-shot példában viszont a modell kikövetkezteti az utasítást. A few-shot példa megmutatja, hogy további példák hozzáadásával a modellek utasítások nélkül is pontosabb következtetéseket tudnak levonni.

### Promptbeli támpontok

Az elsődleges tartalom felhasználásának egy másik módja, ha példák helyett _támpontokat_ adunk. Ebben az esetben a megfelelő irányba tereljük a modellt azzal, hogy _elkezdjük a választ_ a kívánt válaszformátumot tükröző részlettel. A modell ezután „veszi a lapot”, és hasonló módon folytatja.

| Támpontok száma | Prompt (Bemenet)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Kiegészítés (Kimenet)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, ugyanakkor a Naprendszer összes többi bolygójának együttes tömegénél két és félszer nagyobb. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható égitestje, és az ősi civilizációk már az írott történelem előtti időkben is ismerték. <br/>**Foglald össze**                                       | A Jupiter a Naprendszer legnagyobb bolygója, és a Naptól számított ötödik. Gázóriás, amelynek tömege a Napénak 1/ezredrésze, mégis nehezebb az összes többi bolygónál együttvéve. Az ősi civilizációk már régóta ismerték a Jupitert, amely könnyen megfigyelhető az éjszakai égbolton. |
| 1              | A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, ugyanakkor a Naprendszer összes többi bolygójának együttes tömegénél két és félszer nagyobb. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható égitestje, és az ősi civilizációk már az írott történelem előtti időkben is ismerték. <br/>**Foglald össze** <br/> Azt tudjuk, hogy a Jupiter | a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, ugyanakkor az összes többi bolygó együttes tömegénél két és félszer nagyobb. Könnyen megfigyelhető szabad szemmel, és már az ókor óta ismert.                        |
| 2              | A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, ugyanakkor a Naprendszer összes többi bolygójának együttes tömegénél két és félszer nagyobb. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható égitestje, és az ősi civilizációk már az írott történelem előtti időkben is ismerték. <br/>**Foglald össze** <br/> A 3 legfontosabb tény, amit megtudtunk:         | 1. A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. <br/> 2. Gázóriás, amelynek tömege a Napénak ezredrésze...<br/> 3. A Jupiter már az ókor óta látható szabad szemmel...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Prompt-sablonok

A prompt-sablon egy _előre meghatározott promptrecept,_ amely tárolható és szükség szerint újra felhasználható, így nagy léptékben is következetes felhasználói élményt biztosít. A legegyszerűbb formájában csupán promptpéldák gyűjteménye, például [ez az OpenAI-tól származó példa,](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) amely az interaktív promptelemeket (– a felhasználói és rendszerüzeneteket –,) valamint az API-alapú kérés formátumát is megadja az újrafelhasználás támogatásához.

Összetettebb formájában, mint például [ez a LangChain-példa,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) olyan _helyőrzőket_ tartalmaz, amelyeket különböző forrásokból származó adatokkal lehet helyettesíteni (– például felhasználói bemenettel, rendszerkontextussal, külső adatforrásokkal stb. –,) hogy dinamikusan hozzunk létre promptokat. Így újrafelhasználható promptok könyvtárát hozhatjuk létre, amellyel következetes felhasználói élményt biztosíthatunk **programozott módon** nagy léptékben.

Végül a sablonok valódi értéke abban rejlik, hogy létrehozhatunk és közzétehetünk _promptkönyvtárakat_ különféle alkalmazási területekre – a prompt-sablonokat pedig úgy _optimalizálhatjuk,_ hogy azok tükrözzék az adott alkalmazásra jellemző kontextust vagy példákat, és így relevánsabb, pontosabb válaszokat adjanak a célközönségnek. A [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) adattár remek példája ennek a megközelítésnek: az oktatási terület számára gyűjt össze promptokat, olyan fontos célokra összpontosítva, mint az óratervezés, a tanterv kialakítása és a diákok korrepetálása.

## Kiegészítő tartalom

Ha úgy tekintünk a prompt összeállítására, mint amely egy utasításból áll (feladat) és egy céltartalomból, (elsődleges tartalom)akkor a _másodlagos tartalom_ olyan kiegészítő kontextus, amelyet azért adunk meg, hogy valamilyen módon **befolyásolja a kimenetet**. Ez lehetnek hangolási paraméterek, formázási utasítások, témakörök osztályozása stb., amelyek segíthetnek a modellnek _testre szabni_ a válaszát a kívánt felhasználói céloknak vagy elvárásoknak megfelelően.

Például: adott egy részletes metaadatokat tartalmazó kurzuskatalógus (– név, leírás, szint, metaadatcímkék, oktató stb. –) az összes elérhető tantervi kurzusról:

- meghatározhatunk egy utasítást: „foglald össze a 2023-as őszi kurzuskatalógust”;
- az elsődleges tartalommal megadhatunk néhány példát a kívánt kimenetre;
- a másodlagos tartalommal pedig kiválaszthatjuk az 5 legfontosabb „címkét”.

A modell így a néhány példa által bemutatott formátumban készíthet összefoglalót, de ha egy találat több címkével is rendelkezik, előnyben részesítheti a másodlagos tartalomban megadott 5 címkét.

---

<!--
LESSON TEMPLATE:
Ennek a leckének az alapfogalmat kell bemutatnia #1.
Példákkal és hivatkozásokkal erősítse meg a fogalmat.

FOGALOM #3:
Prompttervezési technikák.
Melyek a prompttervezés alapvető technikái?
Szemléltesse néhány gyakorlattal.
-->

## A promptírás bevált módszerei

Most, hogy tudjuk, hogyan lehet a promptokat _megfogalmazni_, elkezdhetünk azon gondolkodni, hogyan _tervezzük meg_ őket úgy, hogy megfeleljenek a bevált módszereknek. Ezt két részre bonthatjuk: a megfelelő _szemléletmódra_ és a megfelelő _technikák alkalmazására_.

### A prompttervezés szemléletmódja

A prompttervezés próbálkozások és hibák folyamata, ezért tartson szem előtt három általános irányelvet:

1. **A szakterület ismerete számít.** A válasz pontossága és relevanciája attól a _szakterülettől_ függ, amelyben az alkalmazás vagy a felhasználó működik. Használja intuícióját és szakterületi ismereteit a **technikák további testreszabására** is. Például határozzon meg _szakterület-specifikus személyiségeket_ a rendszerpromptokban, vagy használjon _szakterület-specifikus sablonokat_ a felhasználói promptokban. Adjon meg olyan kiegészítő tartalmat, amely tükrözi az adott szakterület kontextusát, vagy használjon _szakterület-specifikus utalásokat és példákat_ a modell ismerős használati minták felé tereléséhez.

2. **A modell ismerete számít.** Tudjuk, hogy a modellek természetüknél fogva sztochasztikusak. A modellimplementációk azonban az általuk használt betanító adatkészlet ( (előre betanított tudás)), az általuk kínált képességek (például API-n vagy SDK-n keresztül) és az általuk optimalizált tartalom típusa (például kód, kép vagy szöveg)) tekintetében is eltérhetnek. Ismerje meg az Ön által használt modell erősségeit és korlátait, és használja ezt a tudást a _feladatok fontossági sorrendjének meghatározására_ vagy olyan _testreszabott sablonok_ kialakítására, amelyek a modell képességeihez igazodnak.

3. **Az iteráció és az érvényesítés számít.** A modellek gyorsan fejlődnek, és velük együtt a prompttervezési technikák is. Szakterületi szakértőként lehetnek további ismeretei vagy kritériumai _az Ön_ adott alkalmazására vonatkozóan, amelyek a tágabb közösségre nem feltétlenül érvényesek. Használjon prompttervezési eszközöket és technikákat a promptok összeállításának „beindításához”, majd saját intuíciója és szakterületi ismeretei alapján finomítsa és érvényesítse az eredményeket. Jegyezze fel a meglátásait, és hozzon létre egy **tudásbázist** (például promptkönyvtárakat) amelyeket mások új kiindulópontként használhatnak, így a jövőben gyorsabban végezhetnek iterációkat.

## Bevált módszerek

Most nézzünk meg néhány gyakori, a [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) és az [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) szakemberei által ajánlott bevált módszert.

| Mi                              | Miért                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Értékelje a legújabb modelleket.       | Az új modellgenerációk valószínűleg jobb funkciókat és minőséget kínálnak, de magasabb költségekkel is járhatnak. Mérje fel a hatásukat, majd döntsön az átállásról.                                                                                |
| Válassza külön az utasításokat és a kontextust   | Ellenőrizze, hogy a modell/szolgáltatója meghatároz-e _elválasztókat_ az utasítások, az elsődleges és a másodlagos tartalom egyértelműbb elkülönítésére. Ez segíthet a modelleknek pontosabban súlyozni a tokeneket.                                                         |
| Legyen konkrét és egyértelmű             | Adjon több részletet a kívánt kontextusról, eredményről, hosszúságról, formátumról, stílusról stb. Ez javítja a válaszok minőségét és következetességét is. A bevált megoldásokat rögzítse újrafelhasználható sablonokban.                                                          |
| Fogalmazzon leíróan, használjon példákat      | A modellek jobban reagálhatnak a „mutasd meg” megközelítésre. Kezdjen egy `zero-shot` utasítást adó megközelítéssel (de példák nélkül) majd próbálja ki `few-shot` finomításként, hogy néhány példát ad a kívánt kimenetre. Használjon hasonlatokat. |
| Használjon utalásokat a folytatás elindításához | Terelje a modellt a kívánt eredmény felé olyan bevezető szavakkal vagy kifejezésekkel, amelyek kiindulópontként szolgálhatnak a válaszhoz.                                                                                                               |
| Nyomatékosítsa                       | Néha előfordulhat, hogy meg kell ismételnie az utasítást a modellnek. Adjon utasításokat az elsődleges tartalom előtt és után, használjon utasítást és utalást, és így tovább. Végezzen iterációkat és ellenőrizze, mi működik.                                                         |
| A sorrend számít                     | Az információk modellnek való bemutatási sorrendje hatással lehet a kimenetre, még a példákon történő tanulás során is, a közelmúltbeli információk előnyben részesítése miatt. Próbáljon ki különböző lehetőségeket, hogy megtudja, melyik működik a legjobban.                                                               |
| Adjon a modellnek egy „kiutat”           | Adjon a modellnek egy _tartalék_ befejezési választ, amelyet megadhat, ha bármilyen okból nem tudja végrehajtani a feladatot. Ezzel csökkentheti annak esélyét, hogy a modell hamis vagy kitalált válaszokat adjon.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Mint minden bevált módszer esetében, ne feledje, hogy _az eredmények eltérőek lehetnek_ a modelltől, a feladattól és a szakterülettől függően. Használja ezeket kiindulópontként, és végezzen iterációkat, hogy megtalálja az Ön számára legjobban működő megoldást. Folyamatosan értékelje újra a prompttervezési folyamatát, ahogy új modellek és eszközök válnak elérhetővé, különös tekintettel a folyamat skálázhatóságára és a válaszok minőségére.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Feladat

Gratulálunk! Eljutott a lecke végére! Itt az ideje, hogy valódi példákon próbáljon ki néhányat az itt tanult fogalmak és technikák közül!

A feladat során egy Jupyter Notebookot fogunk használni, amelyben interaktívan végezhet el gyakorlatokat. A Notebookot saját Markdown- és kódcella hozzáadásával is bővítheti, hogy önállóan fedezzen fel ötleteket és technikákat.

### A kezdéshez készítsen egy forkot a repóról, majd

- (Ajánlott) Indítsa el a GitHub Codespaces szolgáltatást
- (Másik lehetőségként) klónozza a repót a helyi eszközére, és használja a Docker Desktop alkalmazással
- (Másik lehetőségként) nyissa meg a Notebookot az Ön által választott Notebook-futtatókörnyezetben.

### Ezután állítsa be a környezeti változókat

- Másolja a `.env.copy` fájlt a repó gyökérkönyvtárából ide: `.env` és töltse ki a `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` és `AZURE_OPENAI_DEPLOYMENT` értékeket. Térjen vissza a [Tanulási homokozó szakaszhoz](#learning-sandbox) az útmutatásért.

### Ezután nyissa meg a Jupyter Notebookot

- Válassza ki a futtatókörnyezet kernelét. Ha az 1. vagy 2. lehetőséget használja, válassza a **Python (GenAI-tanfolyam)**, fejlesztői konténer által biztosított Python 3.14.11 kernelt.

Most már futtathatja a gyakorlatokat. Ne feledje, hogy itt nincsenek _helyes és helytelen_ válaszok – csak próbálgassa a lehetőségeket, és alakítsa ki a megérzését arról, mi működik egy adott modell és alkalmazási terület esetén.

_Ezért ebben a leckében nincsenek kódmegoldásokat tartalmazó részek. Ehelyett a Notebookban „Megoldásom:” című Markdown-cellák mutatnak be egy-egy példakimenetet referenciaként._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Tudásellenőrzés

Az alábbiak közül melyik prompt követi a bevált módszereket?

1. Mutass egy piros autót ábrázoló képet
2. Mutass egy piros, Volvo márkájú, XC90 típusú autót ábrázoló képet, amely egy szikla mellett parkol naplementekor
3. Mutass egy piros, Volvo márkájú, XC90 típusú autót ábrázoló képet

A: A 2. a legjobb prompt, mert részletezi, hogy „mit” ábrázoljon, és konkrétumokat is megad (nem akármilyen autót, hanem egy konkrét márkát és modellt) és a teljes környezetet is leírja. A 3. a következő legjobb, mivel az is sok leírást tartalmaz.

## 🚀 Kihívás

Próbálja ki, hogy tudja-e alkalmazni az „utalás” technikát ezzel a prompttal: Fejezze be a mondatot: „Mutass egy piros, Volvo márkájú autót, amelynek típusa ”. Mit válaszol rá a modell, és hogyan javítaná a promptot?

## Szép munka! Folytassa a tanulást

Szeretne többet megtudni a prompttervezés különböző fogalmairól? Látogasson el a [további tanulási oldalra](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ahol további nagyszerű forrásokat talál a témában.

Lépjen tovább az 5. leckére, ahol megismerjük a [haladó promptolási technikákat](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->