# Keresőalkalmazások készítése

[![Bevezetés a generatív MI-be és a nagy nyelvi modellekbe](../../../translated_images/hu/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _A lecke videójának megtekintéséhez kattintson a fenti képre_

Az LLM-ek nem csak chatbotok és szöveggenerálás létrehozására alkalmasak. Beágyazások segítségével keresőalkalmazásokat is készíthetünk. A beágyazások az adatok numerikus reprezentációi, más néven vektorok, amelyek használhatók az adatok szemantikus keresésére.

Ebben a leckében egy keresőalkalmazást fog készíteni oktatási startupunk számára. Startupunk egy nonprofit szervezet, amely ingyenes oktatást biztosít a fejlődő országok diákjai számára. Startupunknak számos YouTube-videója van, amelyek segítségével a diákok a mesterséges intelligenciáról tanulhatnak. Startupunk olyan keresőalkalmazást szeretne készíteni, amely lehetővé teszi a diákok számára, hogy kérdés beírásával keressenek YouTube-videókat.

Például egy diák beírhatja, hogy „Mik azok a Jupyter Notebooks?” vagy „Mi az Azure ML?”, a keresőalkalmazás pedig visszaadja a kérdés szempontjából releváns YouTube-videók listáját. Sőt, a keresőalkalmazás egy olyan hivatkozást is visszaad, amely a videónak arra a részére mutat, ahol a kérdésre adott válasz található.

## Bevezetés

Ebben a leckében a következőket tekintjük át:

- Szemantikus és kulcsszavas keresés.
- Mik azok a szövegbeágyazások?
- Szövegbeágyazási index létrehozása.
- Keresés szövegbeágyazási indexben.

## Tanulási célok

A lecke elvégzése után képes lesz:

- Megkülönböztetni a szemantikus és a kulcsszavas keresést.
- Elmagyarázni, mik azok a szövegbeágyazások.
- Beágyazásokat használó alkalmazást készíteni adatok keresésére.

## Miért érdemes keresőalkalmazást készíteni?

Egy keresőalkalmazás létrehozásával megértheti, hogyan használhatók a beágyazások adatok keresésére. Azt is megtanulja, hogyan készíthet olyan keresőalkalmazást, amellyel a diákok gyorsan megtalálhatják az információkat.

A lecke tartalmaz egy beágyazási indexet a Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube-csatornájának YouTube-átirataiból. Az AI Show egy YouTube-csatorna, amely a mesterséges intelligenciáról és a gépi tanulásról tanít. A beágyazási index tartalmazza az egyes YouTube-átiratok beágyazásait 2023 októberéig. A beágyazási index segítségével keresőalkalmazást készít majd startupunk számára. A keresőalkalmazás egy olyan hivatkozást ad vissza, amely a videónak arra a részére mutat, ahol a kérdésre adott válasz található. Ez nagyszerű lehetőség arra, hogy a diákok gyorsan megtalálják a szükséges információkat.

Az alábbi példa szemantikus lekérdezést mutat a következő kérdésre: „használható az rstudio az azure ml-lel?”. Nézze meg a YouTube URL-címét: az URL-címben egy időbélyeget talál, amely a videónak arra a részére viszi, ahol a kérdésre adott válasz található.

![Szemantikus lekérdezés a „használható az rstudio az Azure ML-lel?” kérdésre](../../../translated_images/hu/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Mi a szemantikus keresés?

Most talán azon tűnődik, mi is az a szemantikus keresés. A szemantikus keresés olyan keresési technika, amely egy lekérdezés szavainak szemantikáját, vagyis jelentését használja fel a releváns találatok visszaadásához.

Íme egy példa a szemantikus keresésre. Tegyük fel, hogy autót szeretne vásárolni, és a „dream car” kifejezésre keres. A szemantikus keresés megérti, hogy nem `dreaming` egy autóról, hanem a `ideal` autóját szeretné megvásárolni. A szemantikus keresés megérti a szándékát, és releváns találatokat ad vissza. Az alternatíva a `keyword search`, amely szó szerint az autókról szóló álmokat keresné, és gyakran irreleváns találatokat adna vissza.

## Mik azok a szövegbeágyazások?

A [szövegbeágyazások](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) a [természetes nyelvfeldolgozásban](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst) használt szövegreprezentációs technikák. A szövegbeágyazások a szöveg szemantikus, numerikus reprezentációi. A beágyazások az adatok olyan reprezentálására szolgálnak, amelyet a gépek könnyen értelmeznek. Számos modell létezik szövegbeágyazások létrehozására; ebben a leckében az OpenAI Embedding Model segítségével történő beágyazásgenerálásra összpontosítunk.

Íme egy példa: képzelje el, hogy a következő szöveg az AI Show YouTube-csatorna egyik epizódjának átiratában szerepel:

```text
Today we are going to learn about Azure Machine Learning.
```

A szöveget elküldenénk az OpenAI Embedding API-nak, amely a következő, 1536 számból álló beágyazást, azaz vektort adná vissza. A vektor minden száma a szöveg egy-egy különböző aspektusát jelöli. A rövidség kedvéért itt a vektor első 10 száma látható.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Hogyan jön létre a beágyazási index?

A lecke beágyazási indexe egy sor Python-szkripttel készült. A szkripteket és a hozzájuk tartozó útmutatást a lecke „scripts” mappájában található [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) fájlban találja. A lecke elvégzéséhez nem kell futtatnia ezeket a szkripteket, mivel a beágyazási index rendelkezésére áll.

A szkriptek a következő műveleteket hajtják végre:

1. Letöltik az [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) lejátszási lista minden YouTube-videójának átiratát.
2. Az [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst) használatával megpróbálják kinyerni az előadó nevét a YouTube-átirat első 3 percéből. Az egyes videók előadójának nevét a `embedding_index_3m.json` nevű beágyazási index tárolja.
3. Ezután az átirat szövegét **3 perces szövegrészekre** bontják. A részek a következő szegmensből körülbelül 20 átfedő szót tartalmaznak, hogy a szegmens beágyazása ne szakadjon meg, és jobb keresési kontextust biztosítson.
4. Ezután minden szövegrészt elküldenek az OpenAI Chat API-nak, hogy a szöveget 60 szóban összefoglalja. Az összefoglalót a `embedding_index_3m.json` beágyazási index is tárolja.
5. Végül a szövegrészt elküldik az OpenAI Embedding API-nak. Az Embedding API egy 1536 számból álló vektort ad vissza, amely a szegmens szemantikai jelentését reprezentálja. A szegmenst és az OpenAI Embedding vektort a `embedding_index_3m.json` beágyazási index tárolja.

### Vektoradatbázisok

A lecke egyszerűségének kedvéért a beágyazási index egy `embedding_index_3m.json` nevű JSON-fájlban van tárolva, és egy Pandas DataFrame-be töltődik be. Éles környezetben azonban a beágyazási indexet egy vektoradatbázisban tárolnánk, például az [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), a [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), a [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst) vagy a [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst) szolgáltatásban, hogy csak néhányat említsünk.

## A koszinusz-hasonlóság megértése

Megismerkedtünk a szövegbeágyazásokkal; a következő lépés annak megtanulása, hogyan használhatjuk őket adatok keresésére, és különösen arra, hogy koszinusz-hasonlóság segítségével megtaláljuk egy adott lekérdezéshez leginkább hasonló beágyazásokat.

### Mi a koszinusz-hasonlóság?

A koszinusz-hasonlóság két vektor hasonlóságának mérőszáma; ezt `nearest neighbor search` néven is hallhatja. Koszinusz-hasonlóságon alapuló kereséshez az OpenAI Embedding API segítségével _vektorossá kell alakítania_ a _lekérdezés_ szövegét. Ezután ki kell számítania a _koszinusz-hasonlóságot_ a lekérdezés vektora és a beágyazási index minden vektora között. Ne feledje, hogy a beágyazási index a YouTube-átirat minden egyes szövegrészéhez tartalmaz egy vektort. Végül rendezze az eredményeket koszinusz-hasonlóság szerint: a legnagyobb koszinusz-hasonlóságú szövegrészek hasonlítanak leginkább a lekérdezésre.

Matematikai szempontból a koszinusz-hasonlóság két, többdimenziós térbe vetített vektor közötti szög koszinuszát méri. Ez a mérés azért hasznos, mert ha két dokumentum méretük miatt nagy távolságra van egymástól az euklideszi távolság alapján, attól még kisebb szög lehet közöttük, így a koszinusz-hasonlóságuk nagyobb lehet. A koszinusz-hasonlóság képleteiről további információt a [Koszinusz-hasonlóság](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst) oldalon talál.

## Az első keresőalkalmazás elkészítése

Ezután megtanuljuk, hogyan készíthetünk keresőalkalmazást beágyazások használatával. A keresőalkalmazás lehetővé teszi a diákok számára, hogy kérdés beírásával keressenek egy videót. Az alkalmazás visszaadja a kérdés szempontjából releváns videók listáját. A keresőalkalmazás egy olyan hivatkozást is visszaad, amely a videónak arra a részére mutat, ahol a kérdésre adott válasz található.

Ezt a megoldást Windows 11, macOS és Ubuntu 22.04 rendszeren, Python 3.10-es vagy újabb verziójával készítették és tesztelték. A Python letölthető a [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) webhelyről.

## Feladat – keresőalkalmazás készítése a diákok számára

A lecke elején bemutattuk startupunkat. Most eljött az ideje, hogy lehetővé tegyük a diákok számára, hogy értékeléseikhez keresőalkalmazást készítsenek.

Ebben a feladatban létrehozza azokat az Azure OpenAI-szolgáltatásokat, amelyeket a keresőalkalmazás készítéséhez használ majd. A következő Azure OpenAI-szolgáltatásokat fogja létrehozni. A feladat elvégzéséhez Azure-előfizetésre lesz szüksége.

### Az Azure Cloud Shell elindítása

1. Jelentkezzen be az [Azure Portalra](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Válassza ki a Cloud Shell ikont az Azure Portal jobb felső sarkában.
3. Környezettípusként válassza a **Bash** lehetőséget.

#### Erőforráscsoport létrehozása

> Az útmutatóban az East US régióban található, „semantic-video-search” nevű erőforráscsoportot használjuk.
> Megváltoztathatja az erőforráscsoport nevét, de ha módosítja az erőforrások helyét,
> ellenőrizze a [modellek rendelkezésre állását bemutató táblázatot](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Service-erőforrás létrehozása

Futtassa a következő parancsot az Azure Cloud Shellben egy Azure OpenAI Service-erőforrás létrehozásához.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Az alkalmazásban használni kívánt végpont és kulcsok lekérése

Futtassa a következő parancsokat az Azure Cloud Shellben az Azure OpenAI Service-erőforrás végpontjának és kulcsainak lekéréséhez.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Az OpenAI Embedding-modell üzembe helyezése

Futtassa a következő parancsot az Azure Cloud Shellben az OpenAI Embedding-modell üzembe helyezéséhez.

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

Nyissa meg a [megoldás jegyzetfüzetét](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) a GitHub Codespacesben, és kövesse a Jupyter Notebookban található utasításokat.

A jegyzetfüzet futtatásakor a rendszer egy lekérdezés megadására kéri. A beviteli mező így fog kinézni:

![Beviteli mező, amelybe a felhasználó beírhat egy lekérdezést](../../../translated_images/hu/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Szép munka! Folytassa a tanulást

A lecke elvégzése után tekintse meg a [Generatív MI-tanulási gyűjteményünket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), hogy tovább bővítse a generatív MI-vel kapcsolatos ismereteit!

Lépjen tovább a 9. leckére, ahol megismerkedünk a [képgeneráló alkalmazások készítésével](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->