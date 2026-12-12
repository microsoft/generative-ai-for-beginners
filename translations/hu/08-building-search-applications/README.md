# Keresőalkalmazások készítése

[![Bevezetés a generatív MI-be és a nagy nyelvi modellekbe](../../../translated_images/hu/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _A videó megtekintéséhez kattints a fenti képre_

Az LLM-ek nem csupán chatbotok és szöveggenerálás céljára használhatók. Beágyazásokkal keresőalkalmazásokat is lehet készíteni. A beágyazások az adatok numerikus, vektoroknak is nevezett reprezentációi, amelyek szemantikai keresésre használhatók.

Ebben a leckében egy keresőalkalmazást készítesz az oktatási startupunk számára. Startupunk egy nonprofit szervezet, amely ingyenes oktatást biztosít a fejlődő országok diákjainak. Startupunk számos YouTube-videóval rendelkezik, amelyekből a diákok a mesterséges intelligenciáról tanulhatnak. Startupunk olyan keresőalkalmazást szeretne készíteni, amelyben a diákok kérdés beírásával kereshetnek YouTube-videókat.

Például egy diák beírhatja, hogy „Mik azok a Jupyter Notebookok?” vagy „Mi az az Azure ML?”, a keresőalkalmazás pedig visszaadja a kérdéshez kapcsolódó YouTube-videók listáját. Sőt, a keresőalkalmazás a videónak arra a pontjára mutató hivatkozást is megadja, ahol a kérdésre adott válasz található.

## Bevezetés

Ebben a leckében a következőkről lesz szó:

- Szemantikus és kulcsszavas keresés.
- Mik azok a szövegbeágyazások?
- Szövegbeágyazási index létrehozása.
- Keresés szövegbeágyazási indexben.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Megkülönböztetni a szemantikus és a kulcsszavas keresést.
- Elmagyarázni, mik azok a szövegbeágyazások.
- Beágyazásokkal adatokat kereső alkalmazást készíteni.

## Miért érdemes keresőalkalmazást készíteni?

Egy keresőalkalmazás létrehozása segít megérteni, hogyan használhatók a beágyazások az adatok keresésére. Azt is megtanulod, hogyan készíthetsz olyan keresőalkalmazást, amellyel a diákok gyorsan találhatnak információkat.

A lecke a Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube-csatorna videóinak átirataiból létrehozott beágyazási indexet tartalmazza. Az AI Show egy YouTube-csatorna, amely a mesterséges intelligenciáról és a gépi tanulásról tanít. A beágyazási index 2023 októberéig tartalmazza az egyes YouTube-átiratok beágyazásait. A beágyazási index segítségével keresőalkalmazást készítesz startupunk számára. A keresőalkalmazás hivatkozást ad arra a pontra a videóban, ahol a kérdésre adott válasz található. Ez nagyszerű módja annak, hogy a diákok gyorsan megtalálják a szükséges információkat.

Az alábbi példa egy szemantikus keresésre a „használható-e az RStudio az Azure ML-lel?” kérdéshez. Nézd meg a YouTube URL-jét: időbélyeget tartalmaz, amely a videó azon pontjára ugrik, ahol a kérdésre adott válasz található.

![Szemantikus keresés a „használható-e az RStudio az Azure ML-lel?” kérdésre](../../../translated_images/hu/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Mi az a szemantikus keresés?

Talán most azon tűnődsz, mi az a szemantikus keresés. A szemantikus keresés olyan keresési technika, amely a lekérdezésben szereplő szavak szemantikáját, vagyis jelentését használja a releváns találatok visszaadásához.

Íme egy példa a szemantikus keresésre. Tegyük fel, hogy autót szeretnél vásárolni, és erre keresnél rá: „álmaim autója”. A szemantikus keresés felismeri, hogy nem `dreaming` autókról álmodsz, hanem a saját `ideal` autódat szeretnéd megvásárolni. A szemantikus keresés megérti a szándékodat, és releváns találatokat ad vissza. Az alternatíva a `keyword search` amely szó szerint az autókról szóló álmokra keresne rá, és gyakran irreleváns találatokat adna.

## Mik azok a szövegbeágyazások?

[A szövegbeágyazások](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) olyan szövegreprezentációs technika, amelyet a [természetesnyelv-feldolgozásban](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst)használnak. A szövegbeágyazások a szöveg szemantikai, numerikus reprezentációi. A beágyazások az adatok olyan megjelenítésére szolgálnak, amelyet a gépek könnyen értelmeznek. Számos modell használható szövegbeágyazások létrehozására; ebben a leckében az OpenAI Embedding Model segítségével történő beágyazásgenerálásra összpontosítunk.

Példaként képzeld el, hogy az alábbi szöveg az AI Show YouTube-csatorna egyik epizódjának átiratában szerepel:

```text
Today we are going to learn about Azure Machine Learning.
```

A szöveget elküldenénk az OpenAI Embedding API-nak, amely 1536 számból álló beágyazást, más néven vektort adna vissza. A vektor minden egyes száma a szöveg egy-egy különböző jellemzőjét reprezentálja. Rövidség kedvéért itt a vektor első 10 száma látható.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Hogyan készül a beágyazási index?

A lecke beágyazási indexét Python-szkriptek sorozatával hoztuk létre. A szkripteket és a hozzájuk tartozó utasításokat a lecke [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) fájljának „scripts` mappájában találod. A lecke elvégzéséhez nem kell futtatnod ezeket a szkripteket, mivel a beágyazási index rendelkezésedre áll.

A szkriptek a következő műveleteket hajtják végre:

1. A lejátszási listában szereplő minden YouTube-videó átiratát letöltik a [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) lejátszási listából.
2. Az [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)segítségével megpróbálják kinyerni az előadó nevét a YouTube-átirat első 3 percéből. Az egyes videók előadójának neve a `embedding_index_3m.json`.
3. nevű beágyazási indexben szerepel. Ezután az átirat szövegét **3 perces szövegrészekre**. bontják. A szövegrészek körülbelül 20 szót átfednek a következő szakasszal, hogy az adott szakasz beágyazása ne szakadjon meg, és a keresés jobb kontextust kapjon.
4. Ezután minden szövegrészt elküldenek az OpenAI Chat API-nak, hogy 60 szóban összefoglalja a szöveget. Az összefoglalót is eltárolják a beágyazási indexben. `embedding_index_3m.json`.
5. Végül a szakasz szövegét elküldik az OpenAI Embedding API-nak. Az Embedding API 1536 számból álló vektort ad vissza, amely a szakasz szemantikai jelentését reprezentálja. A szakaszt és az OpenAI-beágyazási vektort együtt tárolják a beágyazási indexben. `embedding_index_3m.json`.

### Vektoradatbázisok

A lecke egyszerűsítése érdekében a beágyazási indexet egy `embedding_index_3m.json` nevű JSON-fájlban tároljuk, majd Pandas DataFrame-be töltjük. Éles környezetben azonban a beágyazási indexet egy vektoradatbázisban tárolnánk, például az alábbiak egyikében: [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), hogy csak néhányat említsünk.

## A koszinuszhasonlóság megértése

Megismertük a szövegbeágyazásokat; a következő lépés annak megtanulása, hogyan használjuk őket adatok keresésére, különösen arra, hogy koszinuszhasonlóság segítségével megtaláljuk egy adott lekérdezéshez leginkább hasonló beágyazásokat.

### Mi az a koszinuszhasonlóság?

A koszinuszhasonlóság két vektor közötti hasonlóság mérőszáma; ezt `nearest neighbor search`néven is hallhatod. Koszinuszhasonlóság-alapú kereséshez a következőt kell tenned: _vektorizálni_ a _lekérdezés_ szövegét az OpenAI Embedding API segítségével. Ezután számítsd ki a _koszinuszhasonlóságot_ a lekérdezés vektora és a beágyazási indexben lévő minden egyes vektor között. Ne feledd, hogy a beágyazási index minden YouTube-átirat szövegszakaszához tartalmaz egy vektort. Végül rendezd a találatokat koszinuszhasonlóság szerint; a legnagyobb koszinuszhasonlóságú szövegszakaszok hasonlítanak leginkább a lekérdezéshez.

Matematikai szempontból a koszinuszhasonlóság a többdimenziós térbe vetített két vektor által bezárt szög koszinuszát méri. Ez a mérőszám azért hasznos, mert ha két dokumentum méretük miatt nagy távolságra van egymástól az euklideszi távolság szerint, akkor is lehet közöttük kisebb szög, és így nagyobb a koszinuszhasonlóságuk. A koszinuszhasonlóság képleteiről további információért lásd: [Koszinuszhasonlóság](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Az első keresőalkalmazás elkészítése

Most megtanuljuk, hogyan készítsünk keresőalkalmazást beágyazások használatával. Az alkalmazás lehetővé teszi a diákok számára, hogy kérdés beírásával videót keressenek. Az alkalmazás visszaadja a kérdéshez kapcsolódó videók listáját, valamint egy hivatkozást arra a pontra a videóban, ahol a kérdésre adott válasz található.

Ehhez a megoldáshoz a Python 3.12-es vagy újabb verzióját használd; új környezethez a Python 3.14.11 ajánlott. Kövesd a [helyi beállítási útmutatót](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) Windows, macOS vagy Linux rendszeren, és telepítsd a lecke függőségeit egy külön környezetbe.

## Feladat – keresőalkalmazás készítése a diákok segítésére

A lecke elején bemutattuk a startupunkat. Most itt az ideje, hogy segítsünk a diákoknak keresőalkalmazást készíteni a felméréseikhez.

Ebben a feladatban létrehozod a keresőalkalmazás készítéséhez használandó Azure OpenAI-szolgáltatásokat. A feladat elvégzéséhez Azure-előfizetésre lesz szükséged.

### Az Azure Cloud Shell elindítása

1. Jelentkezz be az [Azure-portálra](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Válaszd ki az Azure-portál jobb felső sarkában található Cloud Shell ikont.
3. Válaszd a **Bash** lehetőséget környezettípusként.

#### Erőforráscsoport létrehozása

> Az útmutatóban az „semantic-video-search” nevű erőforráscsoportot használjuk az USA keleti régiójában.
> Megváltoztathatod az erőforráscsoport nevét, de ha az erőforrások helyét módosítod,
> ellenőrizd a [modell-rendelkezésreállási táblázatot](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Service-erőforrás létrehozása

Futtasd az alábbi parancsot az Azure Cloud Shellben egy Azure OpenAI Service-erőforrás létrehozásához.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Az alkalmazásban használható végpont és kulcsok lekérése

Futtasd az alábbi parancsokat az Azure Cloud Shellben az Azure OpenAI Service-erőforrás végpontjának és kulcsainak lekéréséhez.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Az OpenAI Embedding-modell üzembe helyezése

Futtasd az alábbi parancsot az Azure Cloud Shellben az OpenAI Embedding-modell üzembe helyezéséhez.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Megoldás

Nyisd meg a [megoldást tartalmazó notebookot](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) a GitHub Codespacesben, és kövesd a Jupyter Notebookban található utasításokat.

A notebook futtatásakor a rendszer kérni fogja egy lekérdezés megadását. A beviteli mező így fog kinézni:

![Beviteli mező, ahol a felhasználó megadhat egy lekérdezést](../../../translated_images/hu/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Szép munka! Folytasd a tanulást

A lecke elvégzése után tekintsd meg a [Generatív MI-tanulási gyűjteményt](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a generatív MI-vel kapcsolatos tudásod további bővítéséhez.!

Lépj tovább a 9. leckére, ahol megnézzük, hogyan lehet [képgeneráló alkalmazásokat készíteni](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->