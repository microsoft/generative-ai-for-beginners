# Visszakereséssel bővített generálás (RAG) és vektoradatbázisok

[![Visszakereséssel bővített generálás (RAG) és vektoradatbázisok](../../../translated_images/hu/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

A keresési alkalmazásokról szóló leckében röviden megtanultuk, hogyan integrálhatjuk saját adatainkat a nagy nyelvi modellekbe (LLM-ek). Ebben a leckében alaposabban megismerkedünk azzal, hogyan alapozhatjuk LLM-alkalmazásunkat az adatainkra, hogyan működik ez a folyamat, és milyen módszerekkel tárolhatjuk az adatokat, beleértve a beágyazásokat és a szöveget is.

> **A videó hamarosan érkezik**

## Bevezetés

Ebben a leckében a következő témákkal foglalkozunk:

- A RAG bemutatása: mi ez, és miért használják a mesterséges intelligenciában (mesterséges intelligencia).

- A vektoradatbázisok megismerése és egy ilyen adatbázis létrehozása az alkalmazásunkhoz.

- Gyakorlati példa arra, hogyan integrálható a RAG egy alkalmazásba.

## Tanulási célok

A lecke elvégzése után képes leszel:

- Elmagyarázni a RAG jelentőségét az adat-visszakeresésben és -feldolgozásban.

- Beállítani egy RAG-alkalmazást, és az adataiddal megalapozni egy LLM működését

- Hatékonyan integrálni a RAG-ot és a vektoradatbázisokat az LLM-alkalmazásokba.

## Példánk: LLM-jeink kiegészítése saját adatainkkal

Ebben a leckében saját jegyzeteinket szeretnénk hozzáadni az oktatási startupunkhoz, hogy a chatbot több információt nyújthasson a különböző tantárgyakról. A jegyzeteink segítségével a tanulók hatékonyabban tanulhatnak és jobban megérthetik a különböző témákat, így könnyebben felkészülhetnek a vizsgáikra. A példánk elkészítéséhez a következőket használjuk:

- `Azure OpenAI:` az LLM-et, amellyel létrehozzuk a chatbotunkat

- `AI for beginners' lesson on Neural Networks`: ezek lesznek azok az adatok, amelyekre az LLM működését alapozzuk

- `Azure AI Search` és egy `Azure Cosmos DB:` vektoradatbázist az adataink tárolására és egy keresési index létrehozására

A felhasználók gyakorló kvízeket és ismétlőkártyákat készíthetnek a jegyzeteikből, valamint tömör összefoglalókat készíthetnek belőlük. Kezdésként nézzük meg, mi a RAG, és hogyan működik:

## Visszakereséssel bővített generálás (RAG)

Egy LLM-alapú chatbot a felhasználói promptok feldolgozásával generál válaszokat. Interaktív használatra tervezték, és számos témában képes párbeszédet folytatni a felhasználókkal. Válaszait azonban korlátozza a rendelkezésére bocsátott kontextus és az alapjául szolgáló tanítási adatok. A GPT-4 tudásának például 2021 szeptemberében van a határa, vagyis nem ismeri az ezt követően történt eseményeket. Emellett az LLM-ek tanításához használt adatokból hiányoznak a bizalmas információk, például a személyes jegyzetek vagy egy vállalat termékkézikönyve.

### Hogyan működnek a (visszakereséssel bővített generálási rendszerek) ?

![ábra a RAG-rendszerek működéséről](../../../translated_images/hu/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tegyük fel, hogy olyan chatbotot szeretnél üzembe helyezni, amely kvízeket készít a jegyzeteidből. Ehhez hozzá kell kapcsolnod egy tudásbázist. Ebben segít a RAG. A RAG-rendszerek működése a következő:

- **Tudásbázis:** A visszakeresés előtt be kell tölteni és elő kell dolgozni ezeket a dokumentumokat: általában a nagy dokumentumokat kisebb részekre bontjuk, szövegbeágyazásokká alakítjuk, majd adatbázisban tároljuk.

- **Felhasználói lekérdezés:** a felhasználó feltesz egy kérdést

- **Visszakeresés:** Amikor a felhasználó feltesz egy kérdést, a beágyazási modell releváns információkat keres a tudásbázisunkban, hogy további kontextust biztosítson a promptba foglaláshoz.

- **Kiegészített generálás:** az LLM a visszakeresett adatok alapján továbbfejleszti a válaszát. Így a generált válasz nemcsak az előzetesen betanított adatokon alapulhat, hanem a hozzáadott kontextusból származó releváns információkat is tartalmazhatja. A visszakeresett adatok kiegészítik az LLM válaszait. Ezután az LLM megválaszolja a felhasználó kérdését.

![A RAG-architektúra ábrája](../../../translated_images/hu/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

A RAG egy visszakeresőt és egy generátort kapcsol össze: a lekérdezés vektorrá alakul, majd a dokumentumindexben keresünk hozzá illő elemeket a releváns szövegrészek megtalálásához. Ezek a részek kontextusként kerülnek az LLM-hez, amely létrehozza a választ. A visszakereső és a generátor eltérő modelleket is használhat; a RAG-hoz nem szükséges enkóder-dekóder transzformer.

A javasolt tanulmány két megközelítést ismertet a RAG megvalósítására: [Visszakereséssel kiegészített generálás a tudásintenzív NLP- (természetesnyelv-feldolgozó szoftver) feladatokhoz](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) :

- **_RAG-Sequence_** a visszakeresett dokumentumok felhasználása a felhasználói lekérdezésre adható legjobb válasz előrejelzésére

- **RAG-Token** dokumentumok felhasználása a következő token generálásához, majd ezek újbóli visszakeresése a felhasználói lekérdezés megválaszolásához

### Miért érdemes RAG-rendszereket használni? 

- **Gazdag információtartalom:** biztosítja, hogy a szöveges válaszok naprakészek és aktuálisak legyenek. Ezáltal javítja a teljesítményt a szakterület-specifikus feladatokban, mivel hozzáfér a belső tudásbázishoz.

- Csökkenti a kitalált válaszok számát azáltal, hogy **ellenőrizhető adatokat** használ fel a tudásbázisból a felhasználói lekérdezések kontextusának megadására.

- Költséghatékony, **költséghatékonyak,** mivel gazdaságosabbak egy LLM finomhangolásánál

## Tudásbázis létrehozása

Alkalmazásunk a saját adatainkra épül, vagyis az AI kezdőknek szóló tananyag neurális hálózatokról szóló leckéjére.

### Vektoradatbázisok

A hagyományos adatbázisoktól eltérően a vektoradatbázisok olyan speciális adatbázisok, amelyeket beágyazott vektorok tárolására, kezelésére és keresésére terveztek. A dokumentumok numerikus reprezentációit tárolják. Az adatok numerikus beágyazásokká alakítása megkönnyíti a mesterségesintelligencia-rendszerünk számára az adatok megértését és feldolgozását.

Mivel az LLM-ek korlátozott számú bemeneti tokent tudnak kezelni, a beágyazás előtt részekre bontjuk a dokumentumokat. Amikor a felhasználó kérdést tesz fel, a lekérdezéshez leginkább hasonló beágyazások azonosítják a releváns szövegrészeket, amelyeket a rendszer a prompttal együtt ad vissza. A részekre bontás csökkenti az LLM-nek átadott tokenek számát is, így a költségeket is mérsékelheti.

Néhány népszerű vektoradatbázis: Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant és DeepLake. Az Azure CLI segítségével a következő paranccsal hozhatsz létre Azure Cosmos DB-modellt:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### A szövegtől a beágyazásokig

Az adatok tárolása előtt vektorbeágyazásokká kell alakítanunk őket. Nagy dokumentumok vagy hosszú szövegek esetén az általad várt lekérdezések alapján darabolhatod fel őket. A darabolás történhet mondat- vagy bekezdésszinten. Mivel a darabok jelentését a környező szavak is befolyásolják, további kontextust adhatsz hozzájuk, például a dokumentum címét, vagy a darab előtti, illetve utáni szövegrészt. Az adatokat a következőképpen darabolhatod fel:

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

A darabolás után különböző beágyazási modellekkel alakíthatjuk beágyazásokká a szöveget. Használható például a word2vec, az OpenAI ada-002 modellje, az Azure Computer Vision és még sok más. A modell kiválasztásakor vedd figyelembe a használt nyelveket, a kódolt tartalom típusát (szöveg/kép/hang), a kódolható bemenet méretét és a beágyazás kimeneti hosszát.

Példa az OpenAI `text-embedding-ada-002` modelljével beágyazott szövegre:
![a „macska” szó beágyazása](../../../translated_images/hu/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Visszakeresés és vektorkeresés

Amikor a felhasználó kérdést tesz fel, a visszakereső a lekérdezésenkóder segítségével vektorrá alakítja azt, majd a dokumentumok keresési indexében a bemenethez kapcsolódó, releváns vektorokat keres. Ezután a bemeneti vektort és a dokumentumvektorokat is szöveggé alakítja, majd az LLM-nek adja át őket.

### Visszakeresés

A visszakeresés során a rendszer megpróbálja gyorsan megtalálni az indexben azokat a dokumentumokat, amelyek megfelelnek a keresési feltételeknek. A visszakereső célja, hogy olyan dokumentumokat találjon, amelyek kontextust biztosítanak, és megalapozzák az LLM válaszait az adataid alapján.

Az adatbázisban többféleképpen is kereshetünk, például:

- **Kulcsszavas keresés** – szöveges keresésre használható

- **Vektorkeresés** – beágyazási modellekkel szövegből vektoros reprezentációkká alakítja a dokumentumokat, lehetővé téve a **szemantikus keresést** a szavak jelentésének felhasználásával. A visszakeresés során azokat a dokumentumokat kérdezzük le, amelyek vektoros reprezentációi a legközelebb állnak a felhasználó kérdéséhez.

- **Hibrid keresés** – a kulcsszavas és a vektorkeresés kombinációja.

A visszakeresés egyik kihívása, hogy az adatbázisban előfordulhat, hogy nincs a lekérdezéshez hasonló válasz. Ilyenkor a rendszer az elérhető legjobb információt adja vissza. Alkalmazhatsz olyan módszereket, mint a relevancia maximális távolságának beállítása, vagy a kulcsszavas és vektorkeresést kombináló hibrid keresés. Ebben a leckében hibrid keresést használunk, amely a vektoros és a kulcsszavas keresést ötvözi. Az adatainkat egy adatkeretben tároljuk, amelynek oszlopai a szövegrészeket és a beágyazásokat tartalmazzák.

### Vektorhasonlóság

A visszakereső a tudásbázisban olyan beágyazásokat keres, amelyek közel vannak egymáshoz – vagyis a legközelebbi szomszédokat –, mert ezek hasonló szövegeket jelölnek. Ebben a példában a felhasználói lekérdezést először beágyazzuk, majd hasonló beágyazásokkal vetjük össze. A vektorhasonlóság mérésének leggyakoribb módja a koszinuszhasonlóság, amely két vektor által bezárt szögön alapul.

A hasonlóság mérésére más mutatókat is használhatunk, például az euklideszi távolságot, amely a vektorok végpontjai közötti egyenes távolság, valamint a skalárszorzatot, amely két vektor megfelelő elemeinek szorzatösszegét méri.

### Keresési index

A visszakereséshez előbb keresési indexet kell létrehoznunk a tudásbázisunkhoz. Az index tárolja a beágyazásainkat, és még nagy adatbázis esetén is gyorsan visszakeresi a leghasonlóbb részeket. Az indexet helyben is létrehozhatjuk a következővel:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Újrarangsorolás

Az adatbázis lekérdezése után előfordulhat, hogy a találatokat relevancia szerint kell sorba rendezned. Az újrarangsoroló LLM gépi tanulással javítja a keresési eredmények relevanciáját, és a legrelevánsabbakat teszi előre. Az Azure AI Search automatikusan végzi el az újrarangsorolást egy szemantikus újrarangsorolóval. Íme egy példa arra, hogyan működik az újrarangsorolás a legközelebbi szomszédok használatával:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Opcionális gyakorlat: utasítsd el azokat a kérdéseket, amelyekhez nincsenek alátámasztó szövegrészek

A fenti index az alapértelmezett euklideszi távolságot használja: **a kisebb távolságok jobbak**. `kneighbors` a legközelebbi szövegrészeket akkor is visszaadja, ha egyik sem válaszolja meg a kérdést. Próbálj meg maximális távolságot beállítani, mielőtt felhasználnád ezeket a szövegrészeket:

1. Készíts címkézett kalibrációs adatkészletet olyan kérdésekkel, amelyekre választ ad a lecke anyaga, például: „Milyen típusú osztályozást végez egy perceptron?” és „Mely neurálishálózat-keretrendszerekről esik szó?”, valamint olyan, szándékosan alá nem támasztott kérdésekkel, mint például: „Mi Japán fővárosa?” és „Hogyan süssek kovászos kenyeret?” A forrásként szolgáló szövegrészek ellenőrzésével győződj meg a címkék helyességéről.
2. Ágyazz be minden kérdést a `create_embeddings`lekérdezés `nbrs.kneighbors([query_vector])`segítségével, és rögzítsd a legközelebbi találat távolságát (`distances[0][0]`) a címkéjével együtt. Hasonlítsd össze a távolságokat, és válassz egy maximális értéket ezekből a címkézett példákból; előfordulhat átfedés, ezért vedd figyelembe az elutasított, alátámasztott kérdéseket és az elfogadott, alá nem támasztott kérdéseket is.
3. A kiválasztott maximális értéket teszteld különálló, a kalibrációhoz nem használt alátámasztott és alá nem támasztott kérdéseken. Vizsgáld meg a visszakeresett szövegrészeket, és hasonlítsd össze a döntéseket a címkékkel. Ha az eredmények nem megfelelőek, módosítsd a kalibrációs adatkészletet, majd értékeld újra a rendszert új, félretett kérdéseken.
4. Az alábbi chatbot kiegészítéseként párosítsd a visszaadott távolságokat a hozzájuk tartozó indexekkel, és csak azokat a szövegrészeket vedd figyelembe, amelyek távolsága **kisebb vagy egyenlő, mint** a beállított maximális érték. Ha egyik szövegrész sem felel meg ennek, az modellhívás előtti válaszként jelezze például a következőt: „A megadott dokumentumokban nincs elegendő bizonyíték a kérdés megválaszolásához.” Ellenkező esetben csak a megfelelő szövegrészeket használd kontextusként.

A távolság heurisztika, nem bizonyíték arra, hogy egy szövegrész megválaszolja a kérdést. Ha a korpusz vagy a beágyazások megváltoznak, kalibráld újra a maximális értéket; ne használj fel újra egy másik távolság- vagy hasonlósági metrikához tartozó küszöbértéket.

## Állítsuk össze a teljes megoldást

Az utolsó lépés az LLM hozzáadása, hogy az adatainkra alapozott válaszokat kaphassunk. A megvalósítás menete:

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

## Alkalmazásunk értékelése

### Értékelési mutatók

- A megadott válaszok minősége: természetes, gördülékeny és emberi hangzásúak-e

- Az adatokkal való megalapozottság: annak értékelése, hogy a megadott dokumentumokból származik-e a válasz

- Relevancia: annak értékelése, hogy a válasz megfelel-e a feltett kérdésnek, és kapcsolódik-e hozzá

- Gördülékenység – nyelvtanilag értelmes-e a válasz

## A RAG felhasználási esetei (Visszakereséssel bővített generálás) és vektoradatbázisok használata

A RAG számos különböző felhasználási esetben javíthatja az alkalmazásodat, például:

- Kérdések és válaszok: a vállalati adatok felhasználása egy olyan csevegőfelület megalapozására, amelyen az alkalmazottak kérdéseket tehetnek fel.

- Ajánlórendszerek: olyan rendszer létrehozása, amely megtalálja a leginkább hasonló elemeket, például filmeket, éttermeket és sok mást.

- Chatbotszolgáltatások: a beszélgetési előzmények tárolása és a felhasználói adatok alapján személyre szabott beszélgetés.

- Vektorbágyazásokon alapuló képkeresés, amely képfelismerésnél és anomáliadetektálásnál hasznos.

## Összefoglalás

Ebben a leckében áttekintettük a RAG alapjait: az adatok alkalmazáshoz adásától kezdve a lekérdezés feldolgozásán át a válasz létrehozásáig. Az olyan keretrendszerek, mint a Semantic Kernel és a LangChain, segíthetnek a visszakeresési folyamatok rendszerezésében. Ha az alkalmazásodnak olyan ügynökre van szüksége, amely eldönti, mikor keressen vissza információkat vagy hívjon meg más eszközöket, folytasd a következő leckével: [17. lecke: MI-ügynökök létrehozása](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), amely a Microsoft Agent Frameworköt és a Microsoft Foundryt használja.

## Feladat

A visszakereséssel bővített generálás témájában való további tanuláshoz (RAG) készíthetsz egy alkalmazást az alábbiak szerint:

- Készítsd el az alkalmazás kezelőfelületét az általad választott keretrendszerrel.

- Használd a LangChain vagy a Semantic Kernel keretrendszert, és készítsd el újra az alkalmazásodat.

Gratulálunk a lecke elvégzéséhez 👏.

## A tanulás itt nem ér véget, folytasd az utat

A lecke elvégzése után nézd meg a [Generatív MI tanulási gyűjteményt](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a generatív MI-vel kapcsolatos ismereteid további bővítéséhez!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->