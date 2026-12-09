# Retrieval Augmented Generation (RAG) és vektoradatbázisok

[![Retrieval Augmented Generation (RAG) és vektoradatbázisok](../../../translated_images/hu/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

A keresőalkalmazásokról szóló leckében röviden megtanultuk, hogyan integrálhatod saját adataidat a nagy nyelvi modellekbe (LLM-ekbe). Ebben a leckében részletesebben foglalkozunk azzal, hogyan alapozhatod az LLM-alkalmazásodat a saját adataidra, a folyamat működésével és az adatok – beleértve a beágyazásokat és a szöveget is – tárolásának módszereivel.

> **Hamarosan érkezik a videó**

## Bevezetés

Ebben a leckében a következőket vesszük át:

- A RAG bemutatása: mi ez, és miért használják a mesterséges intelligenciában (AI).

- A vektoradatbázisok megismerése, valamint egy létrehozása az alkalmazásunkhoz.

- Gyakorlati példa arra, hogyan integrálható a RAG egy alkalmazásba.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Elmagyarázni a RAG jelentőségét az adatlekérésben és -feldolgozásban.

- Beállítani egy RAG-alkalmazást, és a saját adataiddal megalapozni egy LLM válaszait.

- Hatékonyan integrálni a RAG-et és a vektoradatbázisokat az LLM-alkalmazásokba.

## A forgatókönyvünk: LLM-jeink kiegészítése a saját adatainkkal

Ebben a leckében saját jegyzeteinket szeretnénk hozzáadni az oktatási startuphoz, így a chatbot több információt tudhat meg a különböző tantárgyakról. A jegyzetek segítségével a tanulók hatékonyabban készülhetnek, és jobban megérthetik a különböző témákat, így könnyebben ismételhetnek a vizsgáikra. A forgatókönyv megvalósításához a következőket használjuk:

- `Azure OpenAI:` – az LLM, amelyet a chatbot létrehozásához használunk

- `AI for beginners' lesson on Neural Networks`: ezek lesznek azok az adatok, amelyekre az LLM válaszait alapozzuk

- `Azure AI Search` és `Azure Cosmos DB:` vektoradatbázis az adataink tárolására és keresési index létrehozására

A felhasználók gyakorló kvízeket és ismétlőkártyákat készíthetnek a jegyzeteikből, valamint tömör áttekintésekké foglalhatják össze azokat. Kezdésként nézzük meg, mi a RAG, és hogyan működik:

## Visszakereséssel bővített generálás (RAG)

Egy LLM-alapú chatbot feldolgozza a felhasználói promptokat, és válaszokat generál. Interaktív használatra készült, és számos témában folytat párbeszédet a felhasználókkal. Válaszait azonban korlátozza a rendelkezésére bocsátott kontextus és az alapjául szolgáló betanítási adatok. A GPT-4 tudásának határideje például 2021 szeptembere, vagyis nem ismeri az ezt követően történt eseményeket. Emellett az LLM-ek betanításához használt adatokból hiányoznak a bizalmas információk, például a személyes jegyzetek vagy egy vállalat termékének kézikönyve.

### Hogyan működik a RAG (visszakereséssel bővített generálás)?

![ábra a RAG működéséről](../../../translated_images/hu/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tegyük fel, hogy olyan chatbotot szeretnél üzembe helyezni, amely kvízeket készít a jegyzeteidből. Ehhez hozzá kell férnie a tudásbázishoz. Itt jön segítségünkre a RAG. A RAG működése a következő:

- **Tudásbázis:** A visszakeresés előtt a dokumentumokat be kell olvasni és elő kell készíteni: a nagy dokumentumokat jellemzően kisebb részekre bontjuk, szöveges beágyazásokká alakítjuk, majd adatbázisban tároljuk.

- **Felhasználói lekérdezés:** a felhasználó feltesz egy kérdést

- **Visszakeresés:** Amikor a felhasználó kérdést tesz fel, a beágyazási modell releváns információkat keres a tudásbázisunkban, hogy további kontextust biztosítson, amely bekerül a promptba.

- **Bővített generálás:** az LLM a visszakeresett adatok alapján javítja a válaszát. Így a generált válasz nemcsak a betanítás során használt adatokon alapul, hanem a hozzáadott kontextus releváns információin is. A visszakeresett adatok bővítik az LLM válaszait. Az LLM ezután megválaszolja a felhasználó kérdését.

![A RAG architektúráját bemutató diagram](../../../translated_images/hu/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

A RAG egy keresőt és egy generátort kapcsol össze: a lekérdezést vektorrá alakítja, összeveti a dokumentumindexszel, hogy megtalálja a releváns szövegrészeket, majd ezeket a részeket kontextusként megadja egy LLM-nek, amely létrehozza a választ. A kereső és a generátor különböző modelleket is használhat; a RAG-hez nem szükséges encoder-decoder transzformer.

A javasolt tanulmányban, a [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) című munkában a RAG megvalósításának két megközelítése szerepel:

- **_RAG-Sequence_** – a visszakeresett dokumentumok használata a felhasználói lekérdezésre adható lehető legjobb válasz előrejelzésére

- **RAG-Token** – dokumentumok használata a következő token generálásához, majd ezek visszakeresése a felhasználói lekérdezés megválaszolásához

### Miért érdemes RAG-et használni?

- **Gazdagabb információ:** naprakész és aktuális szöveges válaszokat biztosít. A belső tudásbázis elérésével javítja a teljesítményt a szakterület-specifikus feladatokban.

- Csökkenti a kitalált információkat, mivel a felhasználói lekérdezések kontextusának biztosításához a tudásbázis **ellenőrizhető adatait** használja.

- **Költséghatékony**, mivel gazdaságosabb egy LLM finomhangolásánál.

## Tudásbázis létrehozása

Az alkalmazásunk a személyes adatainkra épül, azaz az AI for Beginners tananyag neurális hálózatokról szóló leckéjére.

### Vektoradatbázisok

A hagyományos adatbázisoktól eltérően a vektoradatbázis olyan speciális adatbázis, amely beágyazott vektorok tárolására, kezelésére és keresésére szolgál. A dokumentumok numerikus reprezentációit tárolja. Az adatok numerikus beágyazásokká alakítása megkönnyíti, hogy a mesterséges intelligencián alapuló rendszerünk megértse és feldolgozza őket.

Mivel az LLM-ek által feldolgozható bemeneti tokenek száma korlátozott, a dokumentumokat beágyazásuk előtt részekre bontjuk. Nagy dokumentumok vagy hosszú szövegek esetén a várt lekérdezésekhez igazodva alakíthatjuk ki ezeket a részeket. A szöveget mondat- vagy bekezdésszinten is fel lehet darabolni. Mivel a részek jelentését a bennük szereplő szavak környezete is meghatározza, további kontextust adhatunk hozzájuk, például a dokumentum címét, illetve a rész előtti vagy utáni szöveget. Az adatokat a következőképpen darabolhatod fel:

Néhány népszerű vektoradatbázis: Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant és DeepLake. Az Azure CLI használatával a következő paranccsal hozhatsz létre Azure Cosmos DB-modellt:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Szövegből beágyazások

Az adatok tárolása előtt vektorbeágyazásokká kell alakítanunk őket. Nagy dokumentumok vagy hosszú szövegek esetén a várt lekérdezések alapján darabolhatod fel azokat. A darabolás mondat- vagy bekezdésszinten is elvégezhető. Mivel a darabolás a szövegkörnyezet alapján nyeri ki a jelentést, további kontextust adhatsz egy részhez, például a dokumentum címének hozzáadásával, vagy a rész előtti, illetve utáni szöveg bevonásával. Az adatokat így darabolhatod fel:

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

A szöveg feldarabolása után különböző beágyazási modellekkel alakíthatjuk beágyazásokká. Néhány használható modell: word2vec, az OpenAI ada-002 modellje, az Azure Computer Vision és sok más. A modell kiválasztásakor figyelembe kell venni a használt nyelveket, a kódolt tartalom típusát (szöveg/kép/hang), a kódolható bemenet méretét és a beágyazás kimeneti hosszát.

Az OpenAI `text-embedding-ada-002` modelljével beágyazott szövegre példa:
![a „macska” szó beágyazása](../../../translated_images/hu/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Visszakeresés és vektorkeresés

Amikor a felhasználó kérdést tesz fel, a kereső a lekérdezéskódoló segítségével vektorrá alakítja azt, majd a dokumentumok keresési indexében keres a bemenettel kapcsolatos releváns vektorok után. Ezt követően mind a bemeneti vektort, mind a dokumentumvektorokat szöveggé alakítja, majd átadja azokat az LLM-nek.

### Visszakeresés

Visszakereséskor a rendszer gyorsan megpróbálja megtalálni az indexben azokat a dokumentumokat, amelyek megfelelnek a keresési feltételeknek. A kereső célja olyan dokumentumok lekérése, amelyek kontextusként szolgálnak, és amelyekre alapozva az LLM a saját adataid alapján adhat választ.

Az adatbázisban többféleképpen is kereshetünk, például:

- **Kulcsszavas keresés** – szöveges keresésekhez használatos

- **Vektorkeresés** – beágyazási modellekkel a dokumentumokat szövegből vektorreprezentációkká alakítja, és a szavak jelentését használó **szemantikus keresést** tesz lehetővé. A visszakeresés a vektorreprezentációjuk alapján a felhasználó kérdéséhez legközelebb álló dokumentumok lekérdezésével történik.

- **Hibrid** – a kulcsszavas és a vektorkeresés kombinációja.

A visszakeresés egyik kihívása, hogy ha az adatbázisban nincs a lekérdezéshez hasonló válasz, a rendszer a lehető legjobb elérhető információt adja vissza. Használhatsz azonban olyan megoldásokat, mint a relevanciához tartozó maximális távolság beállítása, vagy a kulcsszavas és vektorkeresést kombináló hibrid keresés. Ebben a leckében hibrid keresést használunk, amely a vektoros és a kulcsszavas keresést ötvözi. Az adatainkat egy adatkeretben tároljuk, amelynek oszlopai a részeket és azok beágyazásait tartalmazzák.

### Vektorhasonlóság

A kereső a tudásbázisban egymáshoz közeli beágyazásokra – a legközelebbi szomszédokra – keres, mivel ezek hasonló szövegeket reprezentálnak. Ebben az esetben, amikor a felhasználó lekérdezést küld be, a rendszer először beágyazássá alakítja, majd hasonló beágyazásokkal veti össze. A vektorhasonlóság összehasonlítására leggyakrabban használt mérőszám a koszinuszos hasonlóság, amely két vektor közötti szögön alapul.

A hasonlóság mérésére más mutatókat is használhatunk, például az euklideszi távolságot, amely a vektorok végpontjai közötti egyenes távolság, illetve a skaláris szorzatot, amely két vektor megfelelő elemeinek szorzatösszegét méri.

### Keresési index

A visszakereséshez előbb keresési indexet kell létrehoznunk a tudásbázishoz. Az index tárolja a beágyazásainkat, és nagy adatbázis esetén is gyorsan vissza tudja keresni a leghasonlóbb részeket. Az indexet helyben a következőképpen hozhatjuk létre:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Újrarangsorolás

Az adatbázis lekérdezése után előfordulhat, hogy az eredményeket relevancia szerint kell rendezned. Az újrarangsoroló LLM gépi tanulással javítja a keresési eredmények relevanciáját, és a legrelevánsabbak szerint rendezi őket. Az Azure AI Search automatikusan, szemantikus újrarangsorolóval végzi ezt a feladatot. Íme egy példa arra, hogyan működik az újrarangsorolás a legközelebbi szomszédok használatával:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Az egész összeállítása

Az utolsó lépés az LLM bevonása, hogy az adatainkra alapozott válaszokat kapjunk. A megvalósítás így néz ki:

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
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Az alkalmazásunk értékelése

### Értékelési mutatók

- A válaszok minősége: természetesnek, gördülékenynek és emberinek hangzanak-e

- Az adatok megalapozottsága: annak értékelése, hogy a választ a megadott dokumentumok alapján adta-e a rendszer

- Relevancia: annak értékelése, hogy a válasz megfelel-e a feltett kérdésnek, és kapcsolódik-e hozzá

- Gördülékenység – nyelvtanilag értelmes-e a válasz

## Felhasználási esetek a RAG és a vektoradatbázisok alkalmazására

Számos területen javíthatja az alkalmazásodat a RAG, például:

- Kérdések és válaszok: vállalati adatok használata egy olyan chatben, amelyben az alkalmazottak kérdéseket tehetnek fel.

- Ajánlórendszerek: olyan rendszer létrehozása, amely a leghasonlóbb értékeket párosítja, például filmek, éttermek és sok más esetében.

- Chatbotszolgáltatások: tárolhatod a csevegési előzményeket, és a felhasználói adatok alapján személyre szabhatod a beszélgetést.

- Képkeresés vektorbeágyazások alapján, amely hasznos képfelismerésnél és anomáliadetektálásnál.

## Összefoglalás

Ebben a leckében áttekintettük a RAG alapjait, az adatok alkalmazáshoz való hozzáadásától a lekérdezés feldolgozásán át a válasz generálásáig. Az olyan keretrendszerek, mint a Semantic Kernel és a LangChain, segíthetnek a visszakeresési folyamatok összeállításában. Ha az alkalmazásodnak olyan ügynökre van szüksége, amely eldönti, mikor keressen információt vagy hívjon meg más eszközöket, folytasd a [17. leckével: AI-ügynökök létrehozása](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), amely a Microsoft Agent Frameworköt és a Microsoft Foundryt használja.

## Feladat

A visszakereséssel bővített generálás (RAG) további megismeréséhez készítsd el a következőket:

- Készíts kezelőfelületet az alkalmazáshoz az általad választott keretrendszer használatával

- Használj egy keretrendszert, a LangChaint vagy a Semantic Kernelt, és készítsd el újra az alkalmazásodat.

Gratulálunk a lecke elvégzéséhez 👏.

## A tanulás itt nem ér véget, folytasd az utat

A lecke elvégzése után nézd meg a [Generatív mesterséges intelligencia tanulási gyűjteményt](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), és mélyítsd tovább a generatív mesterséges intelligenciával kapcsolatos ismereteidet!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->