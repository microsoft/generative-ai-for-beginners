# Keresőalkalmazások készítése

[![Bevezetés a generatív MI-be és a nagy nyelvi modellekbe](../../../translated_images/hu/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kattints a fenti képre a lecke videójának megtekintéséhez_

Az LLM-ek nemcsak chatbotokhoz és szöveggeneráláshoz használhatók. Beágyazások segítségével keresőalkalmazásokat is készíthetsz. A beágyazások az adatok numerikus, vektorokként is ismert reprezentációi, amelyek szemantikai keresésre használhatók.

Ebben a leckében egy keresőalkalmazást készítesz oktatási startupunk számára. Startupunk egy nonprofit szervezet, amely ingyenes oktatást biztosít a fejlődő országok diákjainak. Számos YouTube-videónk van, amelyekből a diákok a mesterséges intelligenciáról tanulhatnak. Startupunk olyan keresőalkalmazást szeretne létrehozni, amellyel a diákok kérdés beírásával kereshetnek YouTube-videókat.

Például egy diák beírhatja, hogy „Mik azok a Jupyter-notebookok?” vagy „Mi az az Azure ML?”, a keresőalkalmazás pedig visszaadja a kérdéshez kapcsolódó YouTube-videók listáját. Sőt, az alkalmazás egy olyan hivatkozást is megad, amely a videónak arra a pontjára mutat, ahol a kérdésre adott válasz található.

## Bevezetés

Ebben a leckében a következőket vesszük át:

- Szemantikai és kulcsszavas keresés.
- Mik azok a szövegbeágyazások?
- Szövegbeágyazási index létrehozása.
- Keresés szövegbeágyazási indexben.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Megkülönböztetni a szemantikai és a kulcsszavas keresést.
- Elmagyarázni, mik azok a szövegbeágyazások.
- Beágyazásokat használó alkalmazást készíteni adatok kereséséhez.

## Miért érdemes keresőalkalmazást készíteni?

Egy keresőalkalmazás készítésével megértheted, hogyan használhatók a beágyazások adatok keresésére. Azt is megtanulod, hogyan készíts olyan keresőalkalmazást, amellyel a diákok gyorsan találhatnak információkat.

A lecke része a Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube-csatorna átiratainak beágyazási indexe. Az AI Show egy YouTube-csatorna, amely a mesterséges intelligenciáról és a gépi tanulásról tanít. A beágyazási index a YouTube-átiratok beágyazásait tartalmazza 2023 októberéig. Ezt az indexet használod fel startupunk keresőalkalmazásának elkészítéséhez. Az alkalmazás egy olyan hivatkozást ad vissza, amely a videónak arra a pontjára mutat, ahol a kérdésre adott válasz található. Így a diákok gyorsan megtalálhatják a szükséges információkat.

Az alábbi példa egy szemantikai lekérdezést mutat a „használható az RStudio az Azure ML-lel?” kérdésre. Nézd meg a YouTube URL-címét: az időbélyeg közvetlenül a videónak arra a pontjára visz, ahol a kérdésre adott válasz található.

![Szemantikai lekérdezés a „használható az RStudio az Azure ML-lel?” kérdésre](../../../translated_images/hu/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Mi a szemantikai keresés?

Talán most arra gondolsz, hogy mi is az a szemantikai keresés. A szemantikai keresés olyan keresési technika, amely a lekérdezésben szereplő szavak szemantikáját, vagyis jelentését használja a releváns találatok visszaadásához.

Íme egy példa a szemantikai keresésre. Tegyük fel, hogy autót szeretnél vásárolni. Rákereshetsz arra, hogy „álmaim autója”; a szemantikai keresés megérti, hogy nem `dreaming` autókról szóló álmot keresel, hanem a saját `ideal` autódat szeretnéd megvásárolni. A szemantikai keresés megérti a szándékodat, és releváns találatokat ad vissza. Az alternatíva a `keyword search` kulcsszavas keresés, amely szó szerint az autókról szóló álmokra keresne, és gyakran irreleváns találatokat adna.

## Mik azok a szövegbeágyazások?

[A szövegbeágyazások](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) olyan szövegreprezentációs technika, amelyet a [természetesnyelv-feldolgozásban](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst)használnak. A szövegbeágyazások a szöveg szemantikai, numerikus reprezentációi. A beágyazások olyan módon jelenítik meg az adatokat, amelyet a gépek könnyen értelmeznek. Számos modell áll rendelkezésre szövegbeágyazások készítéséhez; ebben a leckében az OpenAI Embedding Modellel történő beágyazás-generálásra összpontosítunk.

Íme egy példa: képzeld el, hogy a következő szöveg az AI Show YouTube-csatorna egyik epizódjának átiratában szerepel:

```text
Today we are going to learn about Azure Machine Learning.
```

A szöveget elküldenénk az OpenAI Embedding API-nak, amely az alábbi, 1536 számot tartalmazó beágyazást, vagyis vektort adná vissza. A vektor minden száma a szöveg egy-egy különböző jellemzőjét képviseli. Az egyszerűség kedvéért itt a vektor első 10 száma látható.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Hogyan készül a beágyazási index?

A lecke beágyazási indexe egy sor Python-szkripttel készült. A szkripteket és az útmutatót a [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) fájlban, a lecke „scripts` mappájában találod. A lecke elvégzéséhez nem kell futtatnod ezeket a szkripteket, mert a beágyazási index rendelkezésedre áll.

A szkriptek a következő műveleteket hajtják végre:

1. A lejátszási listában szereplő minden YouTube-videó átiratát letöltik az [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) lejátszási listából.
2. Az [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)segítségével megpróbálják kinyerni az előadó nevét a YouTube-átirat első 3 percéből. Az egyes videók előadóinak neve a következő nevű beágyazási indexben kerül tárolásra: `embedding_index_3m.json`.
3. Az átirat szövegét ezután **3 perces szövegrészekre**. bontják. A szegmensek körülbelül 20 szót átfednek a következő szegmenssel, így a szegmens beágyazása nem szakad meg, és a kereséshez is jobb kontextus áll rendelkezésre.
4. Ezután minden szövegrészletet elküldenek az OpenAI Chat API-nak, hogy 60 szavas összefoglalót készítsen belőle. Az összefoglaló is a beágyazási indexben kerül tárolásra. `embedding_index_3m.json`.
5. Végül a szövegrészletet elküldik az OpenAI Embedding API-nak. Az Embedding API egy 1536 számból álló vektort ad vissza, amely a szegmens szemantikai jelentését képviseli. A szegmens az OpenAI-beágyazási vektorral együtt egy beágyazási indexben kerül tárolásra. `embedding_index_3m.json`.

### Vektoradatbázisok

A lecke egyszerűsége érdekében a beágyazási index egy `embedding_index_3m.json` nevű JSON-fájlban van tárolva, és egy Pandas DataFrame-be töltődik be. Éles környezetben azonban az indexet vektoradatbázisban tárolnák, például a következők valamelyikében: [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), hogy csak néhányat említsünk.

## A koszinusz-hasonlóság megértése

Megismertük a szövegbeágyazásokat; a következő lépés annak megtanulása, hogyan használhatjuk őket adatok keresésére, különösen arra, hogy koszinusz-hasonlóság segítségével megtaláljuk egy adott lekérdezéshez leginkább hasonló beágyazásokat.

### Mi a koszinusz-hasonlóság?

A koszinusz-hasonlóság két vektor hasonlóságának mérőszáma; ezt gyakran `nearest neighbor search`néven is említik. A koszinusz-hasonlóságon alapuló kereséshez először _vektorizálnod_ kell a _lekérdezés_ szövegét az OpenAI Embedding API-val. Ezután ki kell számítanod a _koszinusz-hasonlóságot_ a lekérdezés vektora és a beágyazási indexben lévő összes vektor között. Ne feledd, hogy az index minden YouTube-átirat szövegrészletéhez tartalmaz egy vektort. Végül rendezd az eredményeket koszinusz-hasonlóság szerint: a legnagyobb hasonlóságú szövegrészletek állnak a legközelebb a lekérdezéshez.

Matematikai szempontból a koszinusz-hasonlóság a többdimenziós térbe vetített két vektor által bezárt szög koszinuszát méri. Ez azért hasznos, mert ha két dokumentum méretük miatt nagy euklideszi távolságra van egymástól, a köztük lévő szög még lehet kicsi, így a koszinusz-hasonlóságuk magas. A koszinusz-hasonlóság egyenleteiről további információt itt találsz: [Koszinusz-hasonlóság](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Az első keresőalkalmazásod elkészítése

Ezután megtanuljuk, hogyan készítsünk beágyazásokat használó keresőalkalmazást. Az alkalmazás lehetővé teszi a diákok számára, hogy kérdés beírásával videókra keressenek. Visszaadja a kérdéshez kapcsolódó videók listáját, valamint egy hivatkozást is, amely a videónak arra a pontjára mutat, ahol a kérdésre adott válasz található.

Ehhez a megoldáshoz Python 3.12-es vagy újabb verziót használj; új környezethez a Python 3.14.11 ajánlott. Kövesd a [helyi beállítási útmutatót](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) Windows, macOS vagy Linux rendszeren, és telepítsd a lecke követelményeit egy külön környezetbe.

## Feladat – keresőalkalmazás készítése a diákok támogatására

A lecke elején bemutattuk a startupunkat. Most itt az ideje, hogy segítsünk a diákoknak egy keresőalkalmazás létrehozásában, amelyet a felméréseikhez használhatnak.

Ebben a feladatban létrehozod azokat az Azure OpenAI-szolgáltatásokat, amelyekre a keresőalkalmazás elkészítéséhez lesz szükség. A feladat elvégzéséhez Azure-előfizetés szükséges.

### Az Azure Cloud Shell elindítása

1. Jelentkezz be az [Azure Portalra](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Az Azure Portal jobb felső sarkában válaszd a Cloud Shell ikont.
3. Válaszd a **Bash** lehetőséget környezettípusként.

#### Erőforráscsoport létrehozása

> Az útmutatóban a „semantic-video-search” nevű, az USA keleti régiójában található erőforráscsoportot használjuk.
> Megváltoztathatod az erőforráscsoport nevét, de az erőforrások helyének módosításakor
> ellenőrizd a [modell-elérhetőségi táblázatot](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI-szolgáltatás erőforrásának létrehozása

Az Azure Cloud Shellben futtasd a következő parancsot egy Azure OpenAI-szolgáltatás erőforrásának létrehozásához.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### A végpont és a kulcsok lekérése az alkalmazás használatához

Az Azure Cloud Shellben futtasd a következő parancsokat az Azure OpenAI-szolgáltatás erőforrásának végpontjáért és kulcsaiért.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Az OpenAI Embedding modell üzembe helyezése

Az Azure Cloud Shellben futtasd a következő parancsot az OpenAI Embedding modell üzembe helyezéséhez.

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

A notebook futtatásakor a rendszer egy lekérdezés megadására kér. A beviteli mező így fog kinézni:

![A felhasználó lekérdezésének megadására szolgáló beviteli mező](../../../translated_images/hu/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Szép munka! Folytasd a tanulást

A lecke elvégzése után tekintsd meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) generatív MI-vel kapcsolatos ismereteid további bővítéséhez!

Lépj tovább a 9. leckére, ahol megismerjük, hogyan lehet [képgeneráló alkalmazásokat készíteni](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->