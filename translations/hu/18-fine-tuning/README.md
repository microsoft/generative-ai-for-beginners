[![Nyílt forráskódú modellek](../../../translated_images/hu/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Az LLM finomhangolása

A nagy nyelvi modellek generatív MI-alkalmazások fejlesztésére való használata új kihívásokkal jár. Az egyik legfontosabb kérdés annak biztosítása, hogy a modell által egy adott felhasználói kérésre generált tartalom megfelelő minőségű legyen, (pontos és releváns) a korábbi leckékben olyan technikákról beszéltünk, mint a prompttervezés és a visszakereséssel kiegészített generálás, amelyek a probléma megoldására törekednek azáltal, hogy _módosítják a prompt bemenetét_ a meglévő modell számára.

A mai leckében egy harmadik technikát mutatunk be: a **finomhangolást**, amely úgy próbálja kezelni ezt a kihívást, hogy _magát a modellt tanítja újra_ további adatokkal. Nézzük meg a részleteket.

## Tanulási célok

Ez a lecke bemutatja az előre betanított nyelvi modellek finomhangolásának fogalmát, feltárja a megközelítés előnyeit és kihívásait, valamint útmutatást ad arra vonatkozóan, hogy mikor és hogyan használhatod a finomhangolást a generatív MI-modellek teljesítményének javítására.

A lecke végére képes leszel megválaszolni a következő kérdéseket:

- Mit jelent a nyelvi modellek finomhangolása?
- Mikor és miért hasznos a finomhangolás?
- Hogyan finomhangolhatok egy előre betanított modellt?
- Milyen korlátai vannak a finomhangolásnak?

Készen állsz? Vágjunk bele.

## Illusztrált útmutató

Szeretnéd előre átlátni, miről lesz szó, mielőtt belevágunk? Nézd meg ezt az illusztrált útmutatót, amely bemutatja a lecke tanulási útját: a finomhangolás alapfogalmainak és motivációjának megismerésétől a folyamat és a finomhangolási feladat végrehajtásának bevált módszereiig. Ez egy izgalmas téma, ezért ne felejtsd el megnézni a [Források](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) oldalt is, ahol további hivatkozásokat találsz az önálló tanuláshoz!

![Illusztrált útmutató a nyelvi modellek finomhangolásához](../../../translated_images/hu/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Mit jelent a nyelvi modellek finomhangolása?

Meghatározásuk szerint a nagy nyelvi modelleket _előre betanítják_ az internetet is magukban foglaló, változatos forrásokból származó nagy mennyiségű szövegen. Ahogy a korábbi leckékben megtanultuk, olyan technikákra van szükségünk, mint a _prompttervezés_ és a _visszakereséssel kiegészített generálás_ a modell felhasználói kérdésekre adott válaszainak minőségi javításához („promptok”).

A prompttervezés egyik népszerű technikája, hogy pontosítjuk a modell számára, mit várunk a választól: ezt úgy tehetjük meg, hogy _utasításokat adunk_ (kifejezett útmutatást) vagy _néhány példát adunk neki_ (burkolt útmutatást). Ezt _few-shot tanulásnak_ nevezzük, de két korlátja van:

- A modell tokenkorlátai korlátozhatják a megadható példák számát, és csökkenthetik a hatékonyságot.
- A modell tokenjeinek költsége miatt drága lehet minden prompthoz példákat adni, ami csökkenti a rugalmasságot.

A finomhangolás a gépi tanulási rendszerekben elterjedt gyakorlat: egy előre betanított modellt új adatokkal tanítunk újra, hogy javítsuk a teljesítményét egy adott feladaton. A nyelvi modellek esetében az előre betanított modellt finomhangolhatjuk _az adott feladathoz vagy alkalmazási területhez kiválogatott példák halmazával_ így létrehozva egy **testreszabott modellt** amely pontosabb és relevánsabb lehet az adott feladat vagy terület szempontjából. A finomhangolás egyik további előnye, hogy csökkentheti a few-shot tanuláshoz szükséges példák számát, mérsékelve a tokenhasználatot és az ezzel járó költségeket.

## Mikor és miért érdemes finomhangolni a modelleket?

Ebben a _kontextusban_ a finomhangolás alatt azt értjük, hogy **felügyelt** finomhangolásról van szó, amelynek során az újratanítás úgy történik, hogy **új adatokat adunk hozzá** amelyek nem tartoztak az eredeti betanítási adatkészlethez. Ez eltér a felügyelet nélküli finomhangolástól, amelynek során a modellt az eredeti adatokon tanítják újra, de más hiperparaméterekkel.

A legfontosabb, hogy a finomhangolás egy haladó technika, amely a kívánt eredmények eléréséhez bizonyos szintű szakértelmet igényel. Ha helytelenül végzik, előfordulhat, hogy nem hozza meg a várt javulást, sőt akár ronthatja is a modell teljesítményét a megcélzott területen.

Mielőtt tehát megtanulnád, „hogyan” kell finomhangolni a nyelvi modelleket, tudnod kell, „miért” érdemes ezt az utat választanod, és „mikor” kell elkezdeni a finomhangolást. Először tedd fel magadnak a következő kérdéseket:

- **Felhasználási eset**: Mi a _felhasználási eseted_ a finomhangolással? Az előre betanított modell melyik tulajdonságát szeretnéd javítani?
- **Alternatívák**: Próbáltál már _más technikákat_ a kívánt eredmény elérésére? Használd ezeket összehasonlítási alapként.
  - Prompttervezés: Próbáld ki az olyan technikákat, mint a few-shot promptolás releváns promptokra adott válaszok példáival. Értékeld a válaszok minőségét.
  - Visszakereséssel kiegészített generálás: Próbáld meg a promptokat az adataidban végzett keresésből származó eredményekkel kiegészíteni. Értékeld a válaszok minőségét.
- **Költségek**: Felmérted a finomhangolás költségeit?
  - Finomhangolhatóság – elérhető az előre betanított modell finomhangolásra?
  - Ráfordítás – a betanítási adatok előkészítésére, valamint a modell értékelésére és finomítására.
  - Számítási kapacitás – a finomhangolási feladatok futtatásához és a finomhangolt modell üzembe helyezéséhez.
  - Adatok – hozzáférsz elegendő, megfelelő minőségű példához ahhoz, hogy a finomhangolás eredményes legyen?
- **Előnyök**: Megerősítetted a finomhangolás előnyeit?
  - Minőség – jobban teljesített a finomhangolt modell az alapmodellnél?
  - Költség – csökkenti a tokenhasználatot a promptok egyszerűsítésével?
  - Bővíthetőség – felhasználhatod az alapmodellt új területeken?

E kérdések megválaszolásával eldöntheted, hogy a finomhangolás megfelelő megközelítés-e a felhasználási esetedhez. Ideális esetben csak akkor érdemes belevágni, ha az előnyök meghaladják a költségeket. Ha a folytatás mellett döntesz, itt az ideje átgondolni, _hogyan_ finomhangolhatod az előre betanított modellt.

Szeretnél többet megtudni a döntési folyamatról? Nézd meg ezt: [Finomhangoljunk vagy ne finomhangoljunk?](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Hogyan finomhangolhatunk egy előre betanított modellt?

Egy előre betanított modell finomhangolásához a következőkre van szükség:

- egy finomhangolható, előre betanított modellre
- egy finomhangoláshoz használható adatkészletre
- egy betanítási környezetre a finomhangolási feladat futtatásához
- egy üzemeltetési környezetre a finomhangolt modell üzembe helyezéséhez

## Finomhangolás a Microsoft Foundryban

[A Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) az a hely, ahol ma egyéni modelleket finomhangolhatsz, helyezhetsz üzembe és kezelhetsz az Azure-ban; (egyesíti az Azure OpenAI Studio és az Azure AI Studio korábbi funkcióit). Mielőtt elindítasz egy feladatot, érdemes megismerned a Foundry által kínált lehetőségeket és a platform által ajánlott bevált módszereket. A Foundry a háttérben a **LoRA (alacsony rangú adaptáció)** technikát használja a modellek hatékony finomhangolásához, így a betanítás gyorsabb és megfizethetőbb, mint minden súly újratanítása.

### 1. lépés: Válassz betanítási technikát

A Foundry három finomhangolási technikát támogat. **Kezdd az SFT-vel** – ez fedi le a legkülönfélébb felhasználási eseteket.

| Technika | Működése | Mikor használd? |
| --- | --- | --- |
| **Felügyelt finomhangolás (SFT)** | Bemeneti és kimeneti/példapárokon tanít, hogy a modell megtanulja az általad kívánt válaszok előállítását. | A legtöbb feladathoz ez az alapértelmezett választás: szakterületre szabás, feladatteljesítmény, stílus és hangnem, utasításkövetés, valamint nyelvi adaptáció. |
| **Közvetlen preferenciaoptimalizálás (DPO)** | A _preferált és nem preferált_ válaszpárokból tanul, hogy az eredményeket az emberi preferenciákhoz igazítsa. | A válaszok minőségének, biztonságosságának és összehangoltságának javítására, ha összehasonlító visszajelzés áll rendelkezésre. |
| **Megerősítéses finomhangolás (RFT)** | A _értékelőktől_ származó jutalmazási jelzéseket használja összetett viselkedések megerősítéses tanulással történő optimalizálására. | Objektíven értékelhető, következtetésigényes területek (matematika, kémia, fizika) egyértelmű helyes és/helytelen válaszokkal. Több gépitanulási szakértelmet igényel. |

### 2. lépés: Válassz betanítási szintet

A Foundry lehetővé teszi annak kiválasztását, hogy hogyan és hol fusson a betanítás:

- **Standard** – a saját erőforrásod régiójában fut a betanítás, és garantált az adatok régión belüli tárolása. Akkor használd, ha az adatoknak egy adott régióban kell maradniuk.
- **Global** – olcsóbban és gyorsabban sorba állítható, mert a saját régiódon kívüli kapacitást is igénybe veszi (az adatok és a súlyok a betanítási régióba kerülnek). Jó alapértelmezett választás, ha nem követelmény az adatok régión belüli tárolása.
- **Developer** – a legalacsonyabb költségű lehetőség, amely készenléti kapacitást használ késleltetési/SLA-garanciák nélkül (a feladatok megszakíthatók, majd folytathatók). Kísérletezéshez ideális.

### 3. lépés: Válassz alapmodellt

> **Életciklus miatti akadály (ellenőrizve: 2026. december 11.):** Az `gpt-4.1-mini` SFT-gyakorlat tanúsított támogatása nem biztosított **2027. június 11-ig**. Az Azure külön kezeli a betanítás kivezetését: (legkorábban **2027. április 14-én** a meglévő ügyfelek számára;) valamint a finomhangolt modellek üzembe helyezésének kivezetését: (**2027. október 14-én**). Az OpenAI közvetlen, önkiszolgáló finomhangolása **2026. december 15-én**. A tanulási cél továbbra is az SFT legyen: az a modell, amely támogatja a következtetést vagy a megerősítéses finomhangolást, nem feltétlenül helyettesíti az SFT-t. Feladat indítása előtt ellenőrizd a [szolgáltató életciklusának áttekintését](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

A [jelenlegi betanítási támogatási táblázat](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) felsorolja az egyes modellek SFT-, DPO- és RFT-támogatását. A betanítás támogatása különbözik az eredmény kiszolgálásának támogatásától: egy következtetési modell kivezetési dátuma nem jelent garanciát a betanítás támogatására.

Az OpenAI `gpt-oss-20b` lehetséges SFT-migrációs útvonal, de nem tekinthető jóváhagyott helyettesítőnek. A Foundry dokumentációja a felügyelt betanítást Data zone vagy Global betanítási móddal, valamint a **kizárólag Global Standard kiszolgáló nélküli üzembe helyezést**; ismerteti; nincs szükség betanítási GPU-k kiosztására. Az ellenőrzött kivezetési ütemterv azonban nem igazolja, hogy a modell betanítása és a finomhangolt változat kiszolgálása támogatott lesz **2027. június 11-ig**. A `gpt-oss-120b` következtetési ajánlat dátuma nem vonatkozik erre `gpt-oss-20b`.

A jegyzetfüzet migrálása előtt egy karbantartónak meg kell erősítenie az életciklusra vonatkozó időtávot, a megfelelő betanítási erőforrás és régió meglétét, a kiválasztott modellhez való hozzáférést, valamint a betanítás és a kiszolgálás költségkeretét. Az [SFT Python-útmutató](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) ismerteti az Azure v1-es feltöltési és feladatindítási API-ját. A migrációhoz külön üzembe helyezési lépés is szükséges a következtetés előtt; a közvetlen OpenAI finomhangolt modellazonosító nem Azure-beli üzembehelyezési név. A meglévő gyakorlatot hagyd blokkoltként megjelölve, amíg ezek az ellenőrzések be nem fejeződtek; ne válts észrevétlenül SFT-ről RFT-re.

> A Foundry két üzemmódot kínál: **kiszolgáló nélküli** (használatalapú díjszabással, kezelendő GPU-kvóta nélkül; OpenAI- és kiválasztott modellekkel) és **felügyelt számítási kapacitást** (saját virtuális gépekkel az Azure Machine Learningben, a modellek legszélesebb választékához). A legtöbb felhasználónak érdemes a kiszolgáló nélküli móddal kezdenie.

### A Foundry bevált gyakorlatai

- **Először mérd fel az alapállapotot.** Mérd fel az alapmodell teljesítményét prompttervezéssel és RAG-gel, _mielőtt_ finomhangolnád, így bizonyítani tudod a javulást.
- **Kezdd kicsiben, majd növeld a méretet.** Kezdj 50–100 jó minőségű példával a megközelítés érvényesítéséhez, majd éles használathoz növeld a számukat 500 fölé. A minőség fontosabb a mennyiségnél – távolítsd el a gyenge minőségű példákat.
- **Formázd helyesen az adatokat.** A betanítási és validációs fájloknak JSONL-formátumúnak, UTF-8-kódolásúnak és **BOM-mal ellátottnak**, kell lenniük, 512 MB-nál kisebb méretben, a chat completions üzenetformátumát használva. Mindig adj meg validációs fájlt, hogy ellenőrizhesd a túltanulást.
- **Éles használatkor is tartsd meg a betanítási rendszerpromptot.** A modell meghívásakor ugyanazt a rendszerüzenetet használd, mint a betanítás során.
- **Értékeld az ellenőrzőpontokat – ne telepítsd vakon az utolsót.** A Foundry az utolsó három tanítási korszakot üzembe helyezhető ellenőrzőpontként őrzi meg; válaszd ki azt, amelyik a legjobban általánosít, és figyeld a `train_loss` / `valid_loss` valamint a tokenpontosságot.
- **A minőség mellett mérd a tokenköltséget is** a finomhangolt modell és az alapmodell összehasonlításakor.
- **Végezz iteratív, folyamatos finomhangolást.** Új adatokon egy már finomhangolt modellt is tovább finomhangolhatsz (az OpenAI-modelleknél támogatott).
- **Figyelj az üzemeltetési költségekre.** Az üzembe helyezett egyéni modellek díja óránként értendő, a nem használt üzembe helyezések pedig 15 nap után törlődnek – takarítsd el, amire nincs szükséged.

Végezd el a teljes folyamatot bemutató útmutatót itt: [Modell testreszabása finomhangolással](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst), és nézd meg a [DPO-ról](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) és az [RFT-ről](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) szóló útmutatókat, ha készen állsz a többi technika kipróbálására.

## Finomhangolás a gyakorlatban

Az alábbi források válogatott adatkészletekkel mutatják be a finomhangolási munkafolyamatot. Fizetős feladat indítása előtt ellenőrizd az egyes oktatóanyagokban szereplő modellt és üzemeltetési szolgáltatást a fenti életciklus-áttekintés alapján. Szükséged lesz fiókra az adott szolgáltatónál, valamint hozzáférésre a megfelelő modellhez és adatkészletekhez.

| Szolgáltató     | Oktatóanyag                                                                                                                                                                       | Leírás                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Csevegőmodellek finomhangolása](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Ismerd meg, hogyan hangolhatsz finomra egy újabb OpenAI-csevegőmodellt egy adott területre, például („receptasszisztens”) alkalmazáshoz: készítsd elő a betanítási adatokat, futtasd a finomhangolási feladatot, majd használd a finomhangolt modellt következtetésre.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Modell testreszabása finomhangolással](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Ismerd meg, hogyan finomhangolhatsz egy jelenleg támogatott modellt, például a `gpt-4.1-mini` **Azure-on** a Microsoft Foundry használatával: készítsd elő és töltsd fel a betanítási és validációs adatokat, futtasd a finomhangolási feladatot, majd helyezd üzembe és használd az új modellt.                                                                                                                                                                                                                                                                 |
| Hugging Face | [LLM-ek finomhangolása a Hugging Face segítségével](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Ez a blogbejegyzés végigvezet egy _nyílt LLM_ (pl.: `CodeLlama 7B`) a [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) könyvtár és a [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) nyílt [adatkészletekkel](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) a Hugging Face-en. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [LLM-ek finomhangolása az AutoTrain segítségével](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | Az AutoTrain (vagy az AutoTrain Advanced) a Hugging Face által fejlesztett Python-könyvtár, amely számos különböző feladathoz teszi lehetővé a finomhangolást, beleértve az LLM-ek finomhangolását is. Az AutoTrain kódírás nélküli megoldás, a finomhangolás pedig elvégezhető a saját felhődben, a Hugging Face Spaces-en vagy helyben. Webalapú grafikus felületet, CLI-t és YAML-konfigurációs fájlokon keresztüli tanítást is támogat.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [LLM-ek finomhangolása az Unsloth segítségével](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Az Unsloth egy nyílt forráskódú keretrendszer, amely támogatja az LLM-ek finomhangolását és a megerősítéses tanulást (RL). Az Unsloth leegyszerűsíti a helyi tanítást, értékelést és üzembe helyezést az azonnal használható [jegyzetfüzetekkel](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Emellett támogatja a szövegfelolvasást (TTS), a BERT-et és a multimodális modelleket is. Az első lépésekhez olvasd el az útmutatójukat, amely lépésről lépésre végigvezet [az LLM-ek finomhangolásán](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Feladat

Válassz ki egyet a fenti oktatóanyagok közül, és haladj végig rajta. _Előfordulhat, hogy az oktatóanyagok egyik változatát referenciaként Jupyter Notebooks formában is közzétesszük ebben a repóban. A legfrissebb verziókért közvetlenül az eredeti forrásokat használd._.

## Szép munka! Folytasd a tanulást.

A lecke elvégzése után nézd meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítsd a generatív MI-vel kapcsolatos ismereteidet!

Gratulálunk!! Elvégezted a kurzus v2-es sorozatának utolsó leckéjét! Ne hagyd abba a tanulást és az alkotást. \*\*Nézd meg a [FORRÁSOK](RESOURCES.md?WT.mc_id=academic-105485-koreyst) oldalt, ahol további, kifejezetten ehhez a témához kapcsolódó javaslatokat találsz.

A leckék v1-es sorozatát is frissítettük további feladatokkal és fogalmakkal. Szánj hát egy percet az ismereteid felfrissítésére – és kérjük, [oszd meg velünk kérdéseidet és visszajelzéseidet](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) hogy segíts nekünk továbbfejleszteni ezeket a leckéket a közösség számára.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->