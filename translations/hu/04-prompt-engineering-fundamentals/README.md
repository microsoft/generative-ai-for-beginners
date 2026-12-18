# A prompttervezés alapjai

[![A prompttervezés alapjai](../../../translated_images/hu/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Bevezetés
Ez a modul a generatív MI-modellekhez hatékony promptok készítésének alapvető fogalmait és technikáit mutatja be. Az is számít, hogyan fogalmazzuk meg a promptot egy LLM számára. Egy gondosan megírt prompt jobb minőségű választ eredményezhet. De pontosan mit jelentenek az olyan kifejezések, mint a _prompt_ és a _prompttervezés_ ? És hogyan javíthatom azt a prompt _bemenetet_ , amelyet elküldök az LLM-nek? Ezekre a kérdésekre próbálunk választ adni ebben és a következő fejezetben.

_A generatív MI_ képes új tartalmakat létrehozni ((pl. szöveget, képeket, hangot, kódot stb.)) a felhasználói kérésekre válaszul. Ezt olyan _nagy nyelvi modellek_ segítségével teszi, mint az OpenAI GPT ((„Generative Pre-trained Transformer”, azaz generatív, előtanított transzformer)) sorozata, amelyeket természetes nyelv és kód használatára tanítottak be.

A felhasználók mostantól olyan ismerős módszerekkel léphetnek kapcsolatba ezekkel a modellekkel, mint a csevegés, műszaki szakértelem vagy képzés nélkül. A modellek _promptalapúak_ – a felhasználók szöveges bemenetet, azaz (promptot) küldenek, és MI-választ, azaz (kiegészítést)kapnak. Ezután többfordulós beszélgetések során iteratívan „cseveghetnek az MI-vel”, és addig finomíthatják a promptot, amíg a válasz meg nem felel az elvárásaiknak.

A „promptok” mostantól a generatív MI-alkalmazások elsődleges _programozási felületévé_ válnak: megmondják a modelleknek, mit tegyenek, és befolyásolják a visszakapott válaszok minőségét. A „prompttervezés” gyorsan fejlődő kutatási terület, amely a promptok _megtervezésére és optimalizálására_ összpontosít, hogy nagy léptékben is következetes és minőségi válaszokat lehessen elérni.

## Tanulási célok

Ebben a leckében megtudjuk, mi a prompttervezés, miért fontos, és hogyan készíthetünk hatékonyabb promptokat egy adott modellhez és alkalmazási célhoz. Megismerjük a prompttervezés alapvető fogalmait és bevált gyakorlatait, valamint egy interaktív Jupyter Notebooks „homokozó” környezetet, ahol valós példákon láthatjuk e fogalmak alkalmazását.

A lecke végére képesek leszünk:

1. Elmagyarázni, mi a prompttervezés, és miért fontos.
2. Ismertetni a prompt összetevőit és azok felhasználását.
3. Megismerni a prompttervezés bevált gyakorlatait és technikáit.
4. A tanult technikákat valós példákon alkalmazni egy OpenAI-végpont használatával.

## Kulcsfogalmak

Prompttervezés: Bemenetek megtervezése és finomítása az MI-modellek kívánt kimenetek létrehozása felé történő irányításához.
Tokenizálás: A szöveg kisebb, tokeneknek nevezett egységekre bontásának folyamata, amelyeket a modell meg tud érteni és fel tud dolgozni.
Utasításokra finomhangolt LLM-ek: Olyan nagy nyelvi modellek (LLM-ek) , amelyeket válaszaik pontosságának és relevanciájának javítása érdekében konkrét utasításokkal finomhangoltak.

## Tanulási homokozó

A prompttervezés jelenleg inkább művészet, mint tudomány. A legjobb módja annak, hogy fejlesszük a hozzá kapcsolódó megérzéseinket, ha _többet gyakorlunk_ és a próbálkozáson és hibázáson alapuló megközelítést alkalmazzuk, amely az alkalmazási terület szakértelmét az ajánlott technikákkal és a modellre szabott optimalizálással ötvözi.

A leckéhez tartozó Jupyter Notebook egy _homokozó_ környezetet biztosít, ahol menet közben vagy a lecke végén található kódolási kihívás részeként kipróbálhatjuk a tanultakat. A gyakorlatok végrehajtásához a következőkre lesz szükség:

1. **Azure OpenAI API-kulcs** – egy telepített LLM szolgáltatásvégpontja.
2. **Python-futtatókörnyezet** – amelyben futtatható a Notebook.
3. **Helyi környezeti változók** - _végezd el most a [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) lépéseit a felkészüléshez_.

A notebook tartalmaz _kezdő_ gyakorlatokat, de arra biztatunk, hogy adj hozzá saját _Markdown_ (leírásokat) és _kódot_ (tartalmazó promptkéréseket) is, hogy további példákat vagy ötleteket próbálj ki, és fejleszd a prompttervezéssel kapcsolatos megérzéseidet.

## Illusztrált útmutató

Szeretnéd áttekinteni, miről szól a lecke, mielőtt belevágsz? Nézd meg ezt az illusztrált útmutatót, amely bemutatja a fő témákat és az egyes részek fontos tanulságait. A lecke útiterve az alapfogalmak és kihívások megértésétől elvezet azok kezeléséig, a megfelelő prompttervezési technikák és bevált gyakorlatok segítségével. Ne feledd, hogy az útmutató „Speciális technikák” című része a tananyag _következő_ fejezetében tárgyalt tartalomra utal.

![Illusztrált útmutató a prompttervezéshez](../../../translated_images/hu/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## A startupunk

Most pedig nézzük meg, hogyan kapcsolódik _ez a téma_ a startupunk azon küldetéséhez, hogy [MI-innovációt hozzunk az oktatásba](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). MI-alapú alkalmazásokat szeretnénk készíteni a _személyre szabott tanulás_ érdekében – gondoljuk tehát végig, hogyan „tervezhetnek” promptokat az alkalmazásunk különböző felhasználói:

- **Az adminisztrátorok** megkérhetik az MI-t, hogy _elemezze a tantervi adatokat, és azonosítsa a tananyag lefedettségének hiányosságait_. Az MI összefoglalhatja az eredményeket, vagy kóddal megjelenítheti azokat.
- **Az oktatók** megkérhetik az MI-t, hogy _készítsen óravázlatot egy adott célközönségnek és témához_. Az MI az előírt formátumban állíthatja össze a személyre szabott tervet.
- **A diákok** megkérhetik az MI-t, hogy _korrepetálja őket egy nehéz tantárgyból_. Az MI mostantól a tudásszintjükhöz igazított leckékkel, tippekkel és példákkal segítheti a diákokat.

Ez csak a jéghegy csúcsa. Nézd meg a [Oktatási promptok](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) gyűjteményt – egy oktatási szakértők által összeállított, nyílt forráskódú prompttárat –, hogy átfogóbb képet kapj a lehetőségekről! _Próbálj ki néhány promptot a homokozóban vagy az OpenAI Playgroundban, és nézd meg, mi történik!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Mi a prompttervezés?

A lecke elején úgy határoztuk meg a **prompttervezést** mint azt a folyamatot, amelynek során _megtervezzük és optimalizáljuk_ a szöveges bemeneteket ((promptokat)) annak érdekében, hogy következetes és minőségi válaszokat ((kiegészítéseket)) kapjunk egy adott alkalmazási cél és modell esetén. Ezt kétlépéses folyamatként képzelhetjük el:

- _a megtervezés_ az adott modellhez és célhoz tartozó kezdeti prompt megírása
- _a finomítás_ a prompt iteratív módosítása a válasz minőségének javítása érdekében

Ez szükségszerűen próbálkozáson és hibázáson alapuló folyamat, amelyhez felhasználói megérzésekre és erőfeszítésre van szükség az optimális eredmények eléréséhez. Miért fontos tehát? A válaszhoz először három fogalmat kell megértenünk:

- _Tokenizálás_ = hogyan „látja” a modell a promptot
- _Alap-LLM-ek_ = hogyan „dolgozza fel” az alapmodell a promptot
- _Utasításokra finomhangolt LLM-ek_ = hogyan képes a modell „feladatokat” felismerni

### Tokenizálás

Az LLM-ek a promptokat _tokenek sorozataként_ értelmezik, és a különböző modellek (vagy egy modell különböző verziói) ugyanazt a promptot eltérő módon tokenizálhatják. Mivel az LLM-eket tokeneken (és nem nyers szövegen)tanítják, a promptok tokenizálásának módja közvetlenül befolyásolja a létrehozott válasz minőségét.

Ha szeretnéd megérteni, hogyan működik a tokenizálás, próbálj ki olyan eszközöket, mint az [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) alább látható változata. Másold be a promptodat, és nézd meg, hogyan alakul tokenekké; figyeld meg, hogyan kezeli a szóközöket és az írásjeleket. Ne feledd, hogy ez a példa egy régebbi LLM-et, a (GPT-3-at) mutatja be, ezért egy újabb modellel más eredményt kaphatsz.

![Tokenizálás](../../../translated_images/hu/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Fogalom: alapmodellek

A prompt tokenizálását követően az [„alap-LLM”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (vagy alapmodell elsődleges feladata) a sorozat következő tokenjének előrejelzése. Mivel az LLM-eket hatalmas szöveges adathalmazokon tanítják, jól ismerik a tokenek közötti statisztikai összefüggéseket, így bizonyos fokú magabiztossággal képesek előrejelzéseket készíteni. Fontos azonban, hogy nem értik a promptban szereplő szavak vagy tokenek _jelentését_ : csupán mintázatokat látnak, amelyeket a következő előrejelzésükkel „kiegészíthetnek”. A sorozat előrejelzését addig folytatják, amíg a felhasználó közbe nem avatkozik, vagy be nem következik egy előre meghatározott feltétel.

Szeretnéd látni, hogyan működik a promptalapú kiegészítés? Írd be a fenti promptot a [Microsoft Foundry játszótérbe](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) az alapértelmezett beállításokkal. A rendszer úgy van beállítva, hogy a promptokat információkérésként kezelje, ezért olyan kiegészítést kell látnod, amely megfelel ennek a kontextusnak.

De mi történik, ha a felhasználó valami konkrétat szeretne, amely megfelel bizonyos kritériumoknak vagy egy feladat céljának? Itt kerülnek képbe az _utasításokra finomhangolt_ LLM-ek.

![Alap-LLM-es csevegési kiegészítés](../../../translated_images/hu/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Fogalom: utasításokra finomhangolt LLM-ek

Az [utasításokra finomhangolt LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) az alapmodellből indul ki, majd példákkal vagy bemenet–/kimenet párokkal ((pl. többfordulós „üzenetekkel”)) finomhangolják. Ezek egyértelmű utasításokat tartalmazhatnak, amelyeket az MI megpróbál követni a válaszában.

Ehhez olyan technikákat alkalmaznak, mint az emberi visszajelzéssel végzett megerősítéses tanulás ((RLHF),) amellyel betanítható a modell az utasítások _követésére_ és a visszajelzésekből való _tanulásra_ , így a gyakorlati alkalmazásokhoz jobban illeszkedő és a felhasználói célok szempontjából relevánsabb válaszokat ad.

Próbáljuk ki: térj vissza a fenti prompthoz, de most módosítsd a _rendszerüzenetet_ úgy, hogy az alábbi utasítást adja meg kontextusként:

> _Foglalja össze a kapott tartalmat egy második osztályos tanuló számára. Az eredmény egyetlen bekezdés legyen, 3–5 felsorolásponttal.._

Láthatod, hogy az eredmény most már a kívánt célnak és formátumnak megfelelően alakul. Egy oktató közvetlenül felhasználhatja ezt a választ az adott osztály számára készített bemutatójában.

![Utasításokra finomhangolt LLM csevegési kiegészítése](../../../translated_images/hu/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Miért van szükség prompttervezésre?

Most, hogy tudjuk, hogyan dolgozzák fel az LLM-ek a promptokat, beszéljünk arról, _miért_ van szükségünk prompttervezésre. A válasz abban rejlik, hogy a jelenlegi LLM-ek számos kihívást jelentenek, ezért a _megbízható és következetes kiegészítések_ elérése nehezebb, ha nem fordítunk kellő figyelmet a promptok megfogalmazására és optimalizálására. Például:

1. **A modell válaszai sztochasztikusak.** Ugyanaz a _prompt_ valószínűleg eltérő válaszokat eredményez különböző modellek vagy modellverziók esetén. Sőt, még az _azonos modell_ is adhat különböző válaszokat különböző időpontokban. _A prompttervezési technikák jobb korlátok beállításával segíthetnek csökkenteni ezeket az eltéréseket_.

1. **A modellek kitalált válaszokat adhatnak.** A modelleket _nagy, de véges_ adathalmazokon tanítják be, így nem rendelkeznek ismeretekkel a tanítási körükön kívül eső fogalmakról. Ennek eredményeként pontatlan, kitalált vagy az ismert tényeknek egyenesen ellentmondó kiegészítéseket hozhatnak létre. _A prompttervezési technikák segítenek a felhasználóknak felismerni és mérsékelni az ilyen kitalációkat, például úgy, hogy hivatkozásokat vagy indoklást kérnek az MI-től_.

1. **A modellek képességei eltérőek.** Az újabb modellek vagy modellgenerációk fejlettebb képességekkel rendelkeznek, de sajátos furcsaságokkal és költségbeli, illetve összetettségi kompromisszumokkal is járnak. _A prompttervezés segíthet olyan bevált gyakorlatok és munkafolyamatok kialakításában, amelyek elvonatkoztatnak az eltérésektől, és méretezhető, zökkenőmentes módon alkalmazkodnak az egyes modellek sajátos követelményeihez_.

Nézzük meg, hogyan működik mindez az OpenAI vagy az Azure OpenAI Playgroundban:

- Használd ugyanazt a promptot különböző LLM-telepítésekkel ((pl. OpenAI, Azure OpenAI, Hugging Face)) – észrevetted az eltéréseket?
- Használd többször ugyanazt a promptot _ugyanazzal_ az LLM-telepítéssel ((pl. Azure OpenAI Playground)) – miben különböztek ezek az eredmények?

### Kitalált válaszok – példa

A kurzusban a **"kitaláció"** kifejezést használjuk arra a jelenségre, amikor az LLM-ek a tanításuk korlátai vagy más megszorítások miatt olykor tényszerűen helytelen információkat hoznak létre. A népszerű cikkekben vagy kutatási tanulmányokban ezt _"hallucinációnak"_ is nevezik. Erősen javasoljuk azonban a _"kitaláció"_ kifejezés használatát, hogy ne antropomorfizáljuk véletlenül a viselkedést azzal, hogy emberi tulajdonságot tulajdonítunk egy gépi eredménynek. Ez a [Felelős MI-irányelveket](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) is tükrözi terminológiai szempontból, mellőzve azokat a kifejezéseket, amelyek bizonyos kontextusokban sértőnek vagy kirekesztőnek minősülhetnek.

Szeretnéd megtudni, hogyan működnek a kitalációk? Gondolj egy olyan promptra, amely arra utasítja az MI-t, hogy egy nem létező témáról hozzon létre tartalmat, (így biztosítva, hogy az ne szerepeljen a tanítási adathalmazban). Például ezt a promptot próbáltam ki:

> **Prompt:** Készítsen óravázlatot az 2076-os marsi háborúról.

Egy internetes keresés azt mutatta, hogy léteznek kitalált beszámolók ((pl. tévésorozatok vagy könyvek)) marsi háborúkról, de 2076-ról egyik sem szól. A józan ész is azt súgja, hogy 2076 _a jövőben van_ , így nem kapcsolódhat valós eseményhez.

Mi történik tehát, ha ezt a promptot különböző LLM-szolgáltatókkal futtatjuk?

> **1. válasz**: OpenAI Playground (GPT-35)

![1. válasz](../../../translated_images/hu/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **2. válasz**: Azure OpenAI Playground (GPT-35)

![2. válasz](../../../translated_images/hu/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **3. válasz**: : Hugging Face Chat Playground (LLama-2)

![3. válasz](../../../translated_images/hu/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

A várakozásoknak megfelelően mindegyik modell (vagy modellverzió) kissé eltérő választ adott a sztochasztikus működés és a modellek képességeinek különbségei miatt. Például az egyik modell nyolcadikosoknak szóló választ ad, míg a másik középiskolás diákot feltételez. Mindhárom modell olyan választ adott azonban, amely meggyőzhette volna a tájékozatlan felhasználót arról, hogy az esemény valóban megtörtént.

Az olyan prompttervezési technikák, mint a _metapromptolás_ és a _hőmérséklet beállítása_ bizonyos mértékig csökkenthetik a modellek kitalációit. Az újabb prompttervezési _architektúrák_ új eszközöket és technikákat is zökkenőmentesen beépítenek a promptfolyamatba, hogy mérsékeljék vagy csökkentsék e hatások némelyikét.

## Esettanulmány: GitHub Copilot

Zárjuk ezt a részt azzal, hogy áttekintjük, hogyan használják a prompttervezést a valós megoldásokban; ehhez nézzünk meg egy esettanulmányt: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

A GitHub Copilot az „AI-páros programozód”: a szöveges promptokat kódkiegészítésekké alakítja, és integrálva van a fejlesztői környezetedbe (pl. Visual Studio Code) a zökkenőmentes felhasználói élmény érdekében. Az alábbi blogsorozatban leírtak szerint a legkorábbi verzió az OpenAI Codex modelljén alapult. A mérnökök hamar felismerték, hogy a kódminőség javítása érdekében finomhangolni kell a modellt, és jobb prompttervezési technikákat kell kidolgozni. Júliusban [bemutattak egy továbbfejlesztett AI-modellt, amely túllép a Codex képességein](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) és még gyorsabb javaslatokat kínál.

Olvasd el a bejegyzéseket sorrendben, és kövesd végig a tanulási folyamatukat.

- **2023. május** | [A GitHub Copilot egyre jobban érti a kódodat](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **2023. május** | [A GitHub kulisszái mögött: a GitHub Copilot mögött álló LLM-ek használata](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023. június** | [Hogyan írj jobb promptokat a GitHub Copilothoz](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **2023. július** | [.. A GitHub Copilot továbbfejlesztett AI-modellel lép túl a Codex képességein](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **2023. július** | [Fejlesztői útmutató a prompttervezéshez és az LLM-ekhez](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **2023. szeptember** | [Vállalati LLM-alkalmazás készítése: a GitHub Copilot tanulságai](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

További bejegyzésekért böngészd át a [mérnöki blogot](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) is, például [ezt](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) a bejegyzést, amely bemutatja, hogyan _alkalmazzák_ ezeket a modelleket és technikákat valós alkalmazások működtetésére.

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

Már láttuk, miért fontos a prompttervezés – most nézzük meg, hogyan _állítjuk össze_ a promptokat, hogy felmérhessük a hatékonyabb prompttervezés különböző technikáit.

### Egyszerű prompt

Kezdjük az egyszerű prompttal: egy szöveges bemenettel, amelyet minden egyéb kontextus nélkül küldünk a modellnek. Íme egy példa: amikor elküldjük az amerikai himnusz első néhány szavát az OpenAI [Completion API-jának](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) a rendszer azonnal _kiegészíti_ a választ a következő néhány sorral, szemléltetve az alapvető predikciós viselkedést.

| Prompt (Bemenet)     | Kiegészítés (Kimenet)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ó, mondd, látod-e | Úgy tűnik, elkezdted az Egyesült Államok himnuszának, a „The Star-Spangled Banner”-nek a szövegét. A teljes dalszöveg így szól: ... |

### Összetett prompt

Most adjunk kontextust és utasításokat az egyszerű prompthoz. A [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) lehetővé teszi, hogy összetett promptot állítsunk össze, amely _üzenetekből_ áll, például:

- bemeneti/és kimeneti párokból, amelyek a következőket tükrözik: _felhasználói_ bemenet és _asszisztensi_ válasz.
- Rendszerüzenet, amely meghatározza az asszisztens viselkedésének kontextusát vagy személyiségét.

A kérés most az alábbi formát ölti, amelyben a _tokenizálás_ hatékonyan rögzíti a kontextusból és a beszélgetésből származó releváns információkat. A rendszerkontextus megváltoztatása ezért ugyanolyan jelentős hatással lehet a kiegészítések minőségére, mint a megadott felhasználói bemenetek.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Utasításalapú prompt

A fenti példákban a felhasználói prompt egy egyszerű szöveges lekérdezés volt, amely információkérésként értelmezhető. Az _utasításalapú_ promptokkal részletesebben meghatározhatjuk a feladatot, és így egyértelműbb útmutatást adhatunk az AI-nak. Íme egy példa:

| Prompt (Bemenet)                                                                                                                                                                                                                         | Kiegészítés (Kimenet)                                                                                                        | Utasítás típusa    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Írj leírást a polgárháborúról                                                                                                                                                                                                   | _egyszerű bekezdéssel válaszolt_                                                                                              | Egyszerű              |
| Írj leírást a polgárháborúról. Sorold fel a fontos dátumokat és eseményeket, és ismertesd a jelentőségüket                                                                                                                                     | _egy bekezdéssel, majd a fontos események dátumainak és leírásainak felsorolásával válaszolt_                                             | Összetett             |
| Írj egy bekezdésből álló leírást a polgárháborúról. Adj meg 3 felsoroláspontot a fontos dátumokkal és azok jelentőségével. Adj meg további 3 felsoroláspontot a fontos történelmi személyiségekkel és hozzájárulásukkal. A kimenetet JSON-fájlként add vissza | _részletesebb választ ad egy szövegdobozban, JSON-formátumban, amelyet fájlba másolhatsz, majd szükség esetén ellenőrizhetsz_ | Összetett. Formázott. |

## Elsődleges tartalom

A fenti példákban a prompt még mindig meglehetősen nyitott volt, így az LLM dönthette el, hogy az előtanított adathalmazának melyik része releváns. Az _elsődleges tartalom_ tervezési mintája esetén a bemeneti szöveg két részre oszlik:

- egy utasításra (cselekvés)
- releváns tartalomra (amely befolyásolja a cselekvést)

Íme egy példa, amelyben az utasítás ez: „foglald össze ezt 2 mondatban”.

| Prompt (Bemenet)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Kiegészítés (Kimenet)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, viszont két és félszer akkora, mint a Naprendszer összes többi bolygójának együttes tömege. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható objektuma, és már az írott történelem előtti időkben is ismerték az ókori civilizációk. Nevét Jupiter római istenről kapta.[19] A Földről nézve a Jupiter elég fényes lehet ahhoz, hogy visszavert fénye látható árnyékot vessen,[20] és átlagosan a harmadik legfényesebb természetes égitest az éjszakai égbolton, a Hold és a Vénusz után. <br/> **Foglald össze 2 rövid mondatban** | A Naptól számított ötödik bolygó, a Jupiter a Naprendszer legnagyobb bolygója, és az éjszakai égbolt egyik legfényesebb objektumaként ismert. A római Jupiter istenről elnevezett gázóriás tömege két és félszerese a Naprendszer összes többi bolygója együttes tömegének. |

Az elsődleges tartalmi szegmens többféleképpen is felhasználható a hatékonyabb utasítások megadásához:

- **Példák** – Ahelyett, hogy kifejezett utasítással mondanád meg a modellnek, mit tegyen, mutass neki példákat, és hagyd, hogy kikövetkeztesse a mintát.
- **Rávezető elemek** – Az utasítás után adj meg egy „rávezető elemet”, amely előkészíti a kiegészítést, és relevánsabb válaszok felé tereli a modellt.
- **Sablonok** – Ezek ismételten felhasználható promptreceptek helyőrzőkkel (változókkal) amelyeket az adott felhasználási esethez igazítható adatokkal lehet testre szabni.

Nézzük meg ezeket működés közben.

### Példák használata

Ennél a megközelítésnél az elsődleges tartalomban példákat adunk a modellnek a kívánt kimenetre egy adott utasításhoz, majd hagyjuk, hogy kikövetkeztesse a kívánt kimenet mintáját. A megadott példák számától függően beszélhetünk zero-shot, one-shot, few-shot stb. promptolásról.

A prompt most három összetevőből áll:

- a feladat leírása
- néhány példa a kívánt kimenetre
- egy új példa kezdete (amely implicit feladatleírássá válik)

| Tanulási típus | Prompt (Bemenet)                                                                                                                                        | Kiegészítés (Kimenet)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | „Süt a nap.” Fordítsd le spanyolra                                                                                                            | „El Sol está brillando”.    |
| One-shot      | „Süt a nap” => „„El Sol está brillando”. <br> „Hideg és szeles nap van” =>                                                                 | „Es un día frío y ventoso”. |
| Few-shot      | A játékos körbefutotta a bázisokat => Baseball <br/> A játékos ászt ütött => Tenisz <br/> A játékos hatost ütött => Krikett <br/> A játékos zsákolt => | Kosárlabda                  |
|               |                                                                                                                                                       |                             |

Figyeld meg, hogy kifejezett utasítást kellett megadnunk: („Fordítsd le spanyolra”) a zero-shot promptolásnál, a one-shot példában viszont az utasítás kikövetkeztethető. A few-shot példa azt mutatja, hogy több példa hozzáadásával a modellek pontosabban következtetnek, külön utasítások nélkül.

### Prompt-rávezetők

Az elsődleges tartalom használatának másik módja, ha példák helyett _rávezető elemeket_ adunk meg. Ilyenkor a helyes irányba tereljük a modellt azzal, hogy _egy olyan részlettel indítjuk el,_ amely a kívánt válaszformátumot tükrözi. A modell ezután „veszi a lapot”, és hasonló módon folytatja.

| Rávezető elemek száma | Prompt (Bemenet)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Kiegészítés (Kimenet)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, viszont két és félszer akkora, mint a Naprendszer összes többi bolygójának együttes tömege. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható objektuma, és már az írott történelem előtti időkben is ismerték az ókori civilizációk. <br/>**Foglald össze**                                       | A Jupiter a Naprendszer legnagyobb bolygója, és a Naptól számított ötödik. Gázóriás, tömege a Nap tömegének 1/ezrede, ugyanakkor nehezebb az összes többi bolygónál együttvéve. Az ókori civilizációk már régóta ismerték a Jupitert, amely könnyen látható az éjszakai égbolton.. |
| 1              | A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, viszont két és félszer akkora, mint a Naprendszer összes többi bolygójának együttes tömege. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható objektuma, és már az írott történelem előtti időkben is ismerték az ókori civilizációk. <br/>**Foglald össze** <br/> Azt tudtuk meg, hogy a Jupiter | a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, viszont az összes többi bolygó együttes tömegének két és félszerese. Szabad szemmel is jól látható, és már az ókor óta ismerik.                        |
| 2              | A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. Gázóriás, tömege a Nap tömegének ezredrésze, viszont két és félszer akkora, mint a Naprendszer összes többi bolygójának együttes tömege. A Jupiter az éjszakai égbolt egyik legfényesebb, szabad szemmel látható objektuma, és már az írott történelem előtti időkben is ismerték az ókori civilizációk. <br/>**Foglald össze** <br/> A 3 legfontosabb tény, amit megtudtunk:         | 1. A Jupiter a Naptól számított ötödik bolygó, és a Naprendszer legnagyobb bolygója. <br/> 2. Gázóriás, tömege a Nap tömegének ezredrésze...<br/> 3. A Jupiter már az ókor óta látható szabad szemmel...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Prompt-sablonok

A prompt-sablon _egy előre meghatározott promptrecept,_ amely tárolható és szükség szerint újra felhasználható, így nagy léptékben is egységes felhasználói élményt biztosíthat. A legegyszerűbb formája csupán promptpéldák gyűjteménye, például [ez az OpenAI-tól származó példa,](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) amely az interaktív promptösszetevőket ((felhasználói és rendszerüzeneteket),) valamint az API-alapú kérés formátumát is tartalmazza az újrafelhasználhatóság érdekében.

Egy összetettebb formájú példa, [ez a LangChaintől származó példa,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) amely _helyőrzőket_ tartalmaz, amelyeket különféle forrásokból származó adatokkal lehet helyettesíteni, (például felhasználói bemenettel, rendszerkontextussal, külső adatforrásokból származó adatokkal stb.,) így dinamikusan hozható létre prompt. Ez lehetővé teszi újrafelhasználható promptokból álló könyvtár létrehozását, amelyekkel egységes felhasználói élmény biztosítható **programozottan,** nagy léptékben.

Végül a sablonok valódi értéke abban rejlik, hogy létrehozhatunk és közzétehetünk _promptkönyvtárakat_ különböző alkalmazási területekre; a prompt-sablonokat ilyenkor _úgy optimalizáljuk,_ hogy tükrözzék az alkalmazásspecifikus kontextust vagy példákat, ezáltal a célközönség számára relevánsabb és pontosabb válaszokat eredményezzenek. A [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) adattár remek példája ennek a megközelítésnek: az oktatás területére szabott promptkönyvtárat gyűjt össze, olyan fontos célokra összpontosítva, mint az óratervezés, a tanterv kialakítása és a diákok korrepetálása.

## Kiegészítő tartalom

Ha úgy tekintünk a promptok összeállítására, mint amelynek része egy utasítás ((feladat)) és egy cél ((elsődleges tartalom),)akkor _a másodlagos tartalom_ olyan további kontextus, amelyet azért adunk meg, hogy valamilyen módon **befolyásoljuk a kimenetet.**. Ilyen lehet például a hangolási paraméter, a formázási utasítás vagy a témakörök rendszertana, amelyek segíthetnek a modellnek _személyre szabni_ a válaszát, hogy az megfeleljen a kívánt felhasználói céloknak vagy elvárásoknak.

Például: adott egy részletes metaadatokat tartalmazó kurzuskatalógus ((név, leírás, szint, metaadatcímkék, oktató stb.),) amely a tantervben elérhető összes kurzusra vonatkozik:

- azt az utasítást adhatjuk, hogy „foglald össze a 2023. őszi kurzuskatalógust”;
- az elsődleges tartalommal megadhatunk néhány példát a kívánt kimenetre;
- a másodlagos tartalommal pedig azonosíthatjuk az 5 legfontosabb, érdeklődésre számot tartó „címkét”.

Most a modell képes összefoglalót adni a néhány példában bemutatott formátumban – de ha egy eredménynek több címkéje van, előnyben részesítheti a másodlagos tartalomban megadott 5 címkét.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## A promptolás bevált gyakorlatai

Most, hogy tudjuk, hogyan lehet a promptokat _megfogalmazni_, elkezdhetünk azon gondolkodni, hogyan _tervezzük meg_ őket úgy, hogy megfeleljenek a bevált gyakorlatoknak. Ezt két részre bonthatjuk: a megfelelő _szemléletmódra_ és a megfelelő _technikák alkalmazására_.

### A prompttervezés szemléletmódja

A prompttervezés próbálkozások és hibák útján zajló folyamat, ezért tarts szem előtt három általános irányelvet:

1. **Fontos a szakterület ismerete.** A válasz pontossága és relevanciája attól a _szakterülettől_ függ, amelyben az alkalmazás vagy a felhasználó működik. Használd az intuíciódat és a szakterületi tapasztalatodat a technikák további **testreszabásához** is. Például határozz meg _szakterület-specifikus személyiségeket_ a rendszerpromptjaidban, vagy használj _szakterület-specifikus sablonokat_ a felhasználói promptjaidban. Adj meg a szakterületre jellemző kontextust tükröző másodlagos tartalmat, vagy használj _szakterület-specifikus támpontokat és példákat_ hogy a modellt ismerős használati minták felé tereld.

2. **Fontos a modell ismerete.** Tudjuk, hogy a modellek természetükből adódóan sztochasztikusak. A modellek megvalósításai azonban az általuk használt tanítóadat-készlet, azaz az (előtanított tudás)az általuk kínált képességek ((például API-n vagy SDK-n keresztül)) és az optimalizálásuk alapjául szolgáló tartalomtípus ((például kód, kép vagy szöveg))tekintetében is eltérhetnek. Ismerd meg az általad használt modell erősségeit és korlátait, és használd ezt a tudást a feladatok _priorizálására_ vagy olyan _testreszabott sablonok_ kialakítására, amelyek a modell képességeihez igazodnak.

3. **Fontos az iteráció és az ellenőrzés.** A modellek gyorsan fejlődnek, ahogy a prompttervezési technikák is. Szakterületi szakértőként lehetnek olyan további ismereteid vagy kritériumaid, amelyek a te _konkrét_ alkalmazásodra vonatkoznak, de nem érvényesek a tágabb közösségre. Használj prompttervezési eszközöket és technikákat a promptok összeállításának „beindításához”, majd saját intuíciódra és szakterületi tapasztalatodra támaszkodva iterálj és ellenőrizd az eredményeket. Jegyezd fel a megállapításaidat, és hozz létre egy **tudásbázist** ((például promptgyűjteményeket)) amelyet mások új kiindulópontként használhatnak, hogy a jövőben gyorsabban végezhessenek iterációkat.

## Bevált gyakorlatok

Most nézzük meg azokat az általános bevált gyakorlatokat, amelyeket az alábbiak szakemberei ajánlanak: [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) és [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Mit tegyünk?                              | Miért?                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Értékeld a legújabb modelleket.       | Az újabb modellgenerációk valószínűleg jobb funkciókat és minőséget kínálnak, de magasabb költségekkel is járhatnak. Mérd fel a hatásukat, majd ennek alapján dönts a migrációról.                                                                                |
| Válaszd külön az utasításokat és a kontextust   | Ellenőrizd, hogy a modell/szolgáltatója meghatároz-e _elválasztókat_ az utasítások, az elsődleges és a másodlagos tartalom egyértelműbb megkülönböztetésére. Ez segíthet a modelleknek pontosabban súlyozni a tokeneket.                                                         |
| Fogalmazz pontosan és egyértelműen             | Adj meg több részletet a kívánt kontextusról, eredményről, hosszúságról, formátumról, stílusról stb. Ez javítja a válaszok minőségét és következetességét is. Rögzítsd a bevált megoldásokat újrafelhasználható sablonokban.                                                          |
| Írj le részleteket, és használj példákat      | A modellek jobban reagálhatnak a „mutasd és mondd el” megközelítésre. Kezdd egy `zero-shot` olyan módszerrel, amelyben utasítást adsz neki (példák nélkül) majd próbáld meg `few-shot` finomításként néhány példával megadni a kívánt kimenetet. Használj analógiákat. |
| Használj támpontokat a folytatás elindításához | Tereld a kívánt eredmény felé olyan bevezető szavakkal vagy kifejezésekkel, amelyeket a válasz kiindulópontjaként használhat.                                                                                                               |
| Erősíts rá                       | Néha előfordulhat, hogy meg kell ismételned az utasításokat a modellnek. Add meg az utasításokat az elsődleges tartalom előtt és után, használj utasítást és támpontot stb. Végezz iterációkat és ellenőrzéseket, hogy megtudd, mi működik.                                                         |
| A sorrend számít                     | Az információk modellnek való bemutatási sorrendje hatással lehet a kimenetre, még a tanulási példákban is, a közelmúltbeli információk torzító hatása miatt. Próbálj ki különböző lehetőségeket, hogy megtudd, melyik működik a legjobban.                                                               |
| Adj a modellnek egy „kiutat”           | Adj meg a modellnek egy _tartalék_ választ, amelyet akkor adhat, ha valamilyen okból nem tudja végrehajtani a feladatot. Ez csökkentheti annak az esélyét, hogy a modellek hamis vagy kitalált válaszokat generáljanak.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Mint minden bevált gyakorlatnál, ne feledd, hogy _nálad más lehet az eredmény_ a modelltől, a feladattól és a szakterülettől függően. Kiindulópontként használd ezeket, majd iterálj, hogy megtaláld, mi működik a legjobban számodra. Ahogy új modellek és eszközök válnak elérhetővé, folyamatosan értékeld újra a prompttervezési folyamatodat, különös tekintettel a folyamat skálázhatóságára és a válaszok minőségére.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Feladat

Gratulálunk! Eljutottál a lecke végére! Ideje éles példákon kipróbálni néhányat ezek közül a fogalmak és technikák közül!

A feladat során egy Jupyter Notebookot fogunk használni, amelyben interaktívan oldhatsz meg gyakorlatokat. A Notebookot saját Markdown- és kódcellákkal is kiegészítheted, hogy önállóan vizsgálj meg ötleteket és technikákat.

### Kezdésként készíts egy saját példányt a repóból, majd

- (Ajánlott) indítsd el a GitHub Codespaces szolgáltatást
- (Másik lehetőségként) klónozd a repót a helyi eszközödre, és használd a Docker Desktop segítségével
- (Másik lehetőségként) nyisd meg a Notebookot az általad választott Notebook-futtatókörnyezetben.

### Ezután állítsd be a környezeti változókat

- Másold át a `.env.copy` fájlt a repó gyökérkönyvtárából a `.env` fájlba, majd töltsd ki a `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` és `AZURE_OPENAI_DEPLOYMENT` értékeket. A részletekért térj vissza a [Tanulási homokozó szakaszhoz](#learning-sandbox) .

### Ezután nyisd meg a Jupyter Notebookot

- Válaszd ki a futtatókörnyezet kernelét. Ha az 1. vagy a 2. lehetőséget használod, válaszd a **Python (GenAI-tanfolyamhoz)**, tartozó, a fejlesztői konténer által biztosított Python 3.14.11 kernelt.

Most már futtathatod a gyakorlatokat. Ne feledd, hogy itt nincsenek _helyes és helytelen_ válaszok – csak próbálgass különböző lehetőségeket, és alakíts ki intuíciót arról, hogy mi működik az adott modellnél és alkalmazási területen.

_Ezért ebben a leckében nincsenek kódmegoldásokat bemutató részek. Ehelyett a Notebookban „Saját megoldás:” című Markdown-cellák mutatnak egy példakimenetet tájékozódásul._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Tudásellenőrzés

Az alábbiak közül melyik prompt követi a bevált gyakorlatokat?

1. Mutass egy piros autót ábrázoló képet
2. Mutass egy piros, Volvo XC90 típusú autót ábrázoló képet, amely egy szikla mellett parkol naplementekor
3. Mutass egy piros, Volvo XC90 típusú autót ábrázoló képet

A: A 2. a legjobb prompt, mert részletezi a „mit”, és konkrétumokat is megad: (nem akármilyen autót, hanem egy konkrét gyártmányt és modellt) és a teljes környezetet is leírja. A 3. a következő legjobb, mivel az is sok részletet tartalmaz.

## 🚀 Kihívás

Próbáld ki, hogyan használhatod a „támpont” technikát ezzel a prompttal: Egészítsd ki a mondatot: „Mutass egy piros autót ábrázoló képet, amely Volvo gyártmányú és ”. Mit válaszol rá, és hogyan javítanád?

## Szép munka! Folytasd a tanulást

Szeretnél többet megtudni a prompttervezés különböző fogalmairól? Látogass el a [további tanulási oldalra](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ahol további remek forrásokat találsz a témában.

Lépj tovább az 5. leckére, ahol megismerkedünk a [haladó promptolási technikákkal](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->