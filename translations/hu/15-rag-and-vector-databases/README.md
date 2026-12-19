# Visszakereséssel kiegészített generálás (RAG) és vektoradatbázisok

[![Visszakereséssel kiegészített generálás (RAG) és vektoradatbázisok](../../../translated_images/hu/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

A keresési alkalmazásokról szóló leckében röviden megtanultuk, hogyan integrálhatjuk saját adatainkat a nagy nyelvi modellekbe (LLM-ek). Ebben a leckében részletesebben megvizsgáljuk az adatok LLM-alkalmazásban történő megalapozásának fogalmát, a folyamat működését, valamint az adatok – köztük a beágyazások és a szövegek – tárolására szolgáló módszereket.

> **A videó hamarosan érkezik**

## Bevezetés

Ebben a leckében a következőket tekintjük át:

- Bevezetés a RAG-ba: mi ez, és miért használják a mesterséges intelligenciában (mesterséges intelligencia).

- A vektoradatbázisok megértése és egy adatbázis létrehozása az alkalmazásunkhoz.

- Gyakorlati példa arra, hogyan integrálható a RAG egy alkalmazásba.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Elmagyarázni a RAG jelentőségét az adat-visszakeresésben és -feldolgozásban.

- Beállítani egy RAG-alkalmazást, és saját adataiddal megalapozni egy LLM-et

- Hatékonyan integrálni a RAG-ot és a vektoradatbázisokat az LLM-alkalmazásokba.

## A helyzetünk: LLM-eink bővítése saját adatainkkal

Ebben a leckében saját jegyzeteinket szeretnénk hozzáadni az oktatási startuphoz, hogy a chatbot több információval szolgálhasson az egyes témakörökről. Jegyzeteink segítségével a tanulók hatékonyabban tanulhatnak és jobban megérthetik az egyes témákat, így könnyebben felkészülhetnek a vizsgáikra. A példánk megvalósításához a következőket fogjuk használni:

- `Azure OpenAI:` az LLM-et, amellyel létrehozzuk a chatbotunkat

- `AI for beginners' lesson on Neural Networks`: ezek lesznek azok az adatok, amelyekkel megalapozzuk az LLM-ünket

- `Azure AI Search` és `Azure Cosmos DB:` vektoradatbázist az adataink tárolására és egy keresési index létrehozására

A felhasználók gyakorló kvízeket és ismétlőkártyákat készíthetnek a jegyzeteikből, és tömör összefoglalókat készíthetnek belőlük. Kezdjük azzal, hogy megnézzük, mi a RAG, és hogyan működik:

## Visszakereséssel kiegészített generálás (RAG)

Az LLM-alapú chatbot a felhasználói promptok alapján állít elő válaszokat. Interaktív működésre tervezték, és a témák széles körében folytat párbeszédet a felhasználókkal. A válaszait azonban korlátozza a megadott kontextus és az alapjául szolgáló tanítóadatok. A GPT-4 tudásának például 2021 szeptemberében van a határa, így nem ismeri az ezután történt eseményeket. Emellett az LLM-ek betanításához használt adatokból hiányoznak a bizalmas információk, például a személyes jegyzetek vagy egy vállalat termékkézikönyve.

### Hogyan működik a (visszakereséssel kiegészített generálás) (RAG)

![ábra a RAG működéséről](../../../translated_images/hu/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tegyük fel, hogy olyan chatbotot szeretnél üzembe helyezni, amely kvízeket készít a jegyzeteidből. Ehhez kapcsolatot kell létesítened a tudásbázissal. Ebben segít a RAG. A RAG működése a következő:

- **Tudásbázis:** A visszakeresés előtt ezeket a dokumentumokat be kell tölteni és elő kell dolgozni. Ez általában a nagy dokumentumok kisebb részekre bontását, szöveges beágyazásokká alakítását és adatbázisban való tárolását jelenti.

- **Felhasználói lekérdezés:** a felhasználó feltesz egy kérdést

- **Visszakeresés:** Amikor a felhasználó kérdést tesz fel, a beágyazási modell a tudásbázisunkból releváns információkat keres ki, hogy további kontextust biztosítson, amely bekerül a promptba.

- **Kiegészített generálás:** az LLM a visszakeresett adatok alapján bővíti a válaszát. Így a válasz nemcsak az előzetes betanítás során szerzett adatokon, hanem a hozzáadott kontextusból származó releváns információkon is alapulhat. A visszakeresett adatok kiegészítik az LLM válaszait. Az LLM ezután megválaszolja a felhasználó kérdését.

![A RAG architektúráját bemutató ábra](../../../translated_images/hu/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

A RAG egy visszakeresőt és egy generátort kapcsol össze: a lekérdezés vektorrá alakul, majd a dokumentumindexszel összevetve megkeresi a releváns szövegrészeket. Ezeket a szövegrészeket kontextusként adja át az LLM-nek, amely előállítja a választ. A visszakereső és a generátor eltérő modelleket is használhat; a RAG működéséhez nincs szükség encoder-decoder transzformerre.

A javasolt tanulmány két megközelítést ismertet a RAG megvalósítására: [Visszakereséssel kiegészített generálás tudásigényes NLP-feladatokhoz (természetesnyelv-feldolgozó szoftver) feladatok](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) :

- **_RAG-szekvencia_** a visszakeresett dokumentumok felhasználása a felhasználói lekérdezésre adható lehető legjobb válasz előrejelzéséhez

- **RAG-token** dokumentumok felhasználása a következő token előállításához, majd azok visszakeresése a felhasználói lekérdezés megválaszolásához

### Miért érdemes RAG-ot használni? 

- **Gazdag információtartalom:** biztosítja, hogy a szöveges válaszok naprakészek legyenek. Ezáltal javítja a szakterület-specifikus feladatok teljesítményét, mivel hozzáférést biztosít a belső tudásbázishoz.

- Csökkenti a kitalált válaszok számát az alábbiak felhasználásával: **ellenőrizhető adatok** a tudásbázisban, amelyek kontextust biztosítanak a felhasználói lekérdezésekhez.

- Emellett **költséghatékony** is, mivel gazdaságosabb egy LLM finomhangolásánál

## Tudásbázis létrehozása

Az alkalmazásunk saját adatainkon alapul, pontosabban az AI for Beginners tananyag neurális hálózatokról szóló leckéjén.

### Vektoradatbázisok

A hagyományos adatbázisoktól eltérően a vektoradatbázisok olyan speciális adatbázisok, amelyeket beágyazott vektorok tárolására, kezelésére és keresésére terveztek. A dokumentumok numerikus reprezentációit tárolják. Az adatok numerikus beágyazásokká alakításával a mesterséges intelligencián alapuló rendszerünk könnyebben megértheti és feldolgozhatja azokat.

Mivel az LLM-ek korlátozott számú bemeneti tokent tudnak kezelni, a dokumentumokat beágyazás előtt részekre bontjuk. Amikor a felhasználó kérdést tesz fel, a lekérdezéshez leginkább hasonló beágyazások azonosítják a releváns szövegrészeket, amelyeket a rendszer a prompttal együtt visszaad. A részekre bontás az LLM-nek átadott tokenek számát is csökkenti, így a költségeket is mérsékelheti.

Néhány népszerű vektoradatbázis: Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant és DeepLake. Azure Cosmos DB-modellt az Azure CLI segítségével, a következő paranccsal hozhatsz létre:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### A szövegtől a beágyazásokig

Mielőtt tárolnánk az adatainkat, vektorbeágyazásokká kell alakítanunk őket. Ha nagy dokumentumokkal vagy hosszú szövegekkel dolgozol, a várható lekérdezések alapján részekre bonthatod őket. A szöveget mondat- vagy bekezdésszinten is fel lehet darabolni. Mivel a részek jelentése a környező szavaktól is függ, további kontextust is adhatsz egy-egy részhez, például hozzáadhatod a dokumentum címét, vagy beilleszthetsz előtte vagy utána valamennyi szöveget. Az adatokat a következőképpen bonthatod részekre:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

A részekre bontás után különféle beágyazási modellekkel alakíthatjuk beágyazássá a szöveget. Ilyen például a word2vec, az OpenAI ada-002 modellje, az Azure Computer Vision és még sok más. A modell kiválasztása a használt nyelvektől, a kódolt tartalom típusától – például (szövegek/képek/hang)–, a kódolható bemenet méretétől és a beágyazás kimenetének hosszától függ.

Példa az OpenAI `text-embedding-ada-002` modelljével beágyazott szövegre:
![a „cat” szó beágyazása](../../../translated_images/hu/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Visszakeresés és vektorkeresés

Amikor a felhasználó kérdést tesz fel, a visszakereső a lekérdezéskódoló segítségével vektorrá alakítja azt, majd dokumentumaink keresési indexében megkeresi a bemenethez kapcsolódó releváns vektorokat. Ezután a bemeneti vektort és a dokumentumvektorokat is szöveggé alakítja, majd átadja az LLM-nek.

### Visszakeresés

Visszakereséskor a rendszer megpróbálja gyorsan megtalálni az indexben azokat a dokumentumokat, amelyek megfelelnek a keresési feltételeknek. A visszakereső célja olyan dokumentumok megtalálása, amelyek kontextust biztosítanak, és megalapozzák az LLM válaszait a saját adataiddal.

Az adatbázisban többféleképpen kereshetünk, például:

- **Kulcsszavas keresés** – szöveges kereséshez használható

- **Vektorkeresés** – beágyazási modellekkel szövegből vektorreprezentációkká alakítja a dokumentumokat, lehetővé téve a **szemantikus keresést** a szavak jelentése alapján. A visszakeresés a felhasználó kérdéséhez legközelebb eső vektorreprezentációjú dokumentumok lekérdezésével történik.

- **Hibrid keresés** – a kulcsszavas és a vektorkeresés kombinációja.

A visszakeresés egyik kihívása, hogy előfordulhat: az adatbázisban nincs a lekérdezéshez hasonló válasz. Ilyenkor a rendszer a lehető legjobb információt adja vissza. Használhatsz azonban olyan módszereket, mint a relevancia maximális távolságának beállítása vagy a kulcsszavas és vektorkeresést kombináló hibrid keresés. Ebben a leckében hibrid keresést alkalmazunk, amely a vektoros és a kulcsszavas keresést ötvözi. Az adatainkat egy adatkeretben tároljuk, amelynek oszlopai a szövegrészeket és a beágyazásokat tartalmazzák.

### Vektorhasonlóság

A visszakereső a tudásbázisban egymáshoz közeli beágyazásokat – a legközelebbi szomszédokat – keres, mivel ezek hasonló szövegeket reprezentálnak. Ebben a példában a felhasználó lekérdezése először beágyazássá alakul, majd a rendszer hasonló beágyazásokkal veti össze. A vektorhasonlóság összehasonlítására leggyakrabban a koszinuszos hasonlóságot használják, amely két vektor közötti szögön alapul.

A hasonlóság mérésére használható további mutatók közé tartozik az euklideszi távolság, amely a vektorok végpontjai közötti egyenes távolság, valamint a skalárszorzat, amely két vektor megfelelő elemei szorzatainak összegét méri.

### Keresési index

A visszakeresés előtt keresési indexet kell létrehoznunk a tudásbázishoz. Az index tárolja a beágyazásokat, és nagy adatbázisban is gyorsan visszakeresi a leghasonlóbb szövegrészeket. Az indexet helyben a következővel hozhatjuk létre:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Újrarangsorolás

Az adatbázis lekérdezése után előfordulhat, hogy a találatokat relevancia szerint kell rendezned. Az újrarangsoroló LLM gépi tanulással javítja a keresési eredmények relevanciáját, és a legrelevánsabbakat sorolja előre. Az Azure AI Search ezt automatikusan végzi egy szemantikus újrarangsorolóval. Íme egy példa arra, hogyan működik az újrarangsorolás a legközelebbi szomszédok használatával:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Választható feladat: utasítsd el a kellő alátámasztás nélküli kérdéseket

A fenti index az alapértelmezett euklideszi távolságot használja: **a kisebb távolságok kedvezőbbek**. `kneighbors` akkor is visszaadja a legközelebbi szövegrészeket, ha egyik sem válaszolja meg a kérdést. Próbálj meg maximális távolságot beállítani, mielőtt felhasználnád ezeket a szövegrészeket:

1. Készíts címkézett kalibrációs adathalmazt olyan kérdésekkel, amelyekre a lecke adatai választ adnak, például: „Milyen osztályozást végez egy perceptron?” és „Mely neurálishálózat-keretrendszerekről esik szó?”, valamint néhány szándékosan nem alátámasztott kérdéssel, például: „Mi Japán fővárosa?” és „Hogyan süssek kovászos kenyeret?”. A forrásként szolgáló szövegrészek ellenőrzésével győződj meg róla, hogy a címkék helyesek.
2. Ágyazd be az egyes kérdéseket a `create_embeddings`, lekérdezés `nbrs.kneighbors([query_vector])`, és jegyezd fel a legközelebbi távolságot (`distances[0][0]`) a címkéjükkel együtt. Hasonlítsd össze a távolságokat, és válassz maximális értéket ezekből a címkézett példákból; előfordulhat átfedés, ezért vedd figyelembe a tévesen elutasított, alátámasztott kérdéseket és a tévesen elfogadott, alá nem támasztott kérdéseket is.
3. A kiválasztott maximális értéket teszteld különálló, kalibrálásra nem használt, alátámasztott és alá nem támasztott kérdéseken. Vizsgáld meg a visszakeresett szövegrészeket, és hasonlítsd össze a döntéseket a címkékkel. Ha az eredmények nem megfelelőek, módosítsd a kalibrációs adathalmazt, és végezd el újra az értékelést új, korábban nem használt kérdéseken.
4. A lenti chatbot továbbfejlesztéseként párosítsd az egyes visszaadott távolságokat az indexükkel, és csak azokat a szövegrészeket vedd figyelembe, amelyek távolsága **kisebb vagy egyenlő** a maximális értékednél. Ha egyetlen szövegrész sem felel meg ennek, a modell meghívása előtt adj vissza egy ilyen üzenetet: „A megadott dokumentumokban nincs elegendő bizonyíték a kérdés megválaszolásához.” Ellenkező esetben csak a feltételnek megfelelő szövegrészeket használd kontextusként.

A távolság csak heurisztika, nem bizonyíték arra, hogy egy szövegrész megválaszolja a kérdést. Ha változik a korpusz vagy a beágyazások, kalibráld újra a maximális értéket; ne használj újra egy másik távolság- vagy hasonlóságmérőhöz tartozó küszöbértéket.

## Az egész összeállítása

Utolsó lépésként az LLM-et is bevonjuk, hogy az adatainkra alapozott válaszokat kaphassunk. A megvalósítás a következő:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Az alkalmazás értékelése

### Értékelési mutatók

- A válaszok minősége: természetes, gördülékeny és emberi hangzásúak-e

- Az adatokkal való megalapozottság: annak értékelése, hogy a válasz valóban a megadott dokumentumokból származik-e

- Relevancia: annak értékelése, hogy a válasz illeszkedik-e a feltett kérdéshez, és kapcsolódik-e hozzá

- Gördülékenység – nyelvtanilag helyes és értelmes-e a válasz

## A RAG felhasználási esetei (Visszakereséssel kiegészített generálás) és vektoradatbázisok

Számos különböző felhasználási esetben javíthatja a RAG az alkalmazásodat, például:

- Kérdések és válaszok: a vállalati adatokon alapuló csevegés létrehozása, amelyben az alkalmazottak kérdéseket tehetnek fel.

- Ajánlórendszerek: olyan rendszerek létrehozása, amelyek egymáshoz leginkább hasonló elemeket ajánlanak, például filmeket, éttermeket és egyebeket.

- Chatbotszolgáltatások: a csevegési előzmények tárolása és a beszélgetés személyre szabása a felhasználói adatok alapján.

- Vektorb beágyazásokon alapuló képkeresés, amely képfelismerésnél és anomáliadetektálásnál hasznos.

## Összefoglalás

Ebben a leckében áttekintettük a RAG alapjait az adatok alkalmazáshoz való hozzáadásától a lekérdezések feldolgozásán át a válaszok létrehozásáig. Az olyan keretrendszerek, mint a Semantic Kernel és a LangChain, segíthetnek a visszakeresési folyamatok megszervezésében. Ha az alkalmazásodnak olyan ügynökre van szüksége, amely eldönti, mikor keressen vissza információt vagy hívjon meg más eszközöket, folytasd a [17. lecke: AI-ügynökök készítése](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)leckével, amely a Microsoft Agent Framework és a Microsoft Foundry használatát mutatja be.

## Feladat

A visszakereséssel kiegészített generálásról szóló tanulmányaid folytatásához (RAG) a következőket építheted meg:

- Készíts előtétet az alkalmazáshoz az általad választott keretrendszerrel

- Használj egy keretrendszert – LangChaint vagy Semantic Kernelt –, és készítsd el újra az alkalmazásodat.

Gratulálunk a lecke elvégzéséhez 👏.

## A tanulás itt nem ér véget, folytasd az utat

A lecke elvégzése után tekintsd meg a [Generatív MI-tanulási gyűjteményt](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a generatív MI-vel kapcsolatos ismereteid további bővítéséhez!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->