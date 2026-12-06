# Taaste Tugevdatud Generatsioon (RAG) ja Vektorandmebaasid

[![Taaste Tugevdatud Generatsioon (RAG) ja Vektorandmebaasid](../../../translated_images/et/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Otsingu rakenduste õppetükis õppisime lühidalt, kuidas oma andmeid suures keelemudelis (LLM) integreerida. Selles õppetükis süveneme rohkem andmete kinnitamise kontseptsioonidesse LLM-rakenduses, protsessi mehhanismidesse ja andmete salvestamise meetoditesse, kaasa arvatud nii embeddingsid kui ka tekst.

> **Video saabub varsti**

## Sissejuhatus

Selles õppetükis käsitleme järgmist:

- Sissejuhatus RAG-i, mis see on ja miks seda tehisintellektis (AI) kasutatakse.

- Arusaamine sellest, mis on vektorandmebaasid ja kuidas meie rakenduseks sellist luua.

- Praktiline näide, kuidas RAG-i rakendusse integreerida.

## Õpieesmärgid

Pärast selle õppetüki lõpetamist suudad:

- Selgitada RAG olulist rolli andmete hankimisel ja töötlemisel.

- Koostada RAG-rakendus ja kinnitada LLM oma andmetele

- Tõhusalt integreerida RAG ja vektorandmebaasid LLM-rakendustesse.

## Meie stsenaarium: täiustame oma LLM-e oma andmetega

Selle õppetüki jaoks tahame lisada oma märkmed haridusstartuppi, mis võimaldab vestlusrobotil saada rohkem infot erinevate teemade kohta. Kasutades meie olemasolevaid märkmeid, saavad õppijad paremini õppida ja mõista erinevaid teemasid, lihtsustades eksamiteks kordamist. Stsenaariumi loomiseks kasutame:

- `Azure OpenAI:` LLM-i, mida kasutame vestlusroboti tegemiseks

- `AI for beginners' lesson on Neural Networks`: see on andmestik, millele meie LLM-i kinnitame

- `Azure AI Search` ja `Azure Cosmos DB:` vektorandmebaasi oma andmete salvestamiseks ja otsinguloo loomiseks

Kasutajad saavad luua harjutusviktoriine ja kordamiskaarte oma märkmete põhjal ning kokku võtta need märkmed lühikesteks ülevaadeteks. Alustuseks vaatleme, mis on RAG ja kuidas see töötab:

## Taaste Tugevdatud Generatsioon (RAG)

LLM-i jõul töötav vestlusrobot töötleb kasutaja päringuid vastuste genereerimiseks. See on loodud interaktiivseks ja suhtleb kasutajatega paljudel teemadel. Kuid selle vastused on piiratud antud konteksti ja algse treeningandmestikuga. Näiteks GPT-4 teadmiste lõppkuupäev on september 2021, mis tähendab, et tal puudub teadmine sündmustest, mis on toimunud selle perioodi järel. Lisaks sisaldab LLM-ide treenerandmestik konfidentsiaalset infot, nagu isiklikud märkmed või ettevõtte tootejuhend, väldituna.

### Kuidas RAG-id (Taaste Tugevdatud Generatsioon) töötavad

![joonis, mis näitab, kuidas RAG-id töötavad](../../../translated_images/et/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Oletame, et soovid juurutada vestlusroboti, mis loob viktoriine sinu märkmetest; selleks vajad ühendust teadmistebaasiga. Siin tulebki RAG appi. RAG-id toimivad järgmiselt:

- **Teadmistebaas:** Enne hankimist tuleb dokumendid sisse lugeda ja eeltöödelda, tavaliselt jagades suured dokumendid väiksemateks osadeks, teisendades need teksti-embeddinguteks ja salvestades need andmebaasi.

- **Kasutaja päring:** kasutaja esitab küsimuse

- **Hankimine:** Kui kasutaja esitab küsimuse, toob embeddingu mudel meie teadmistebaasist asjakohase info, mis lisatakse kontekstina päringusse.

- **Tugevdatud genereerimine:** LLM täiendab oma vastust saadud andmete põhjal. See võimaldab vastusel põhineda mitte ainult eeltreenitud andmetel, vaid ka asjakohasel lisatud kontekstil. Hankitud andmed kasutatakse LLM-i vastuste parandamiseks. Seejärel tagastab LLM vastuse kasutaja küsimusele.

![Diagramm, mis näitab RAG arhitektuuri](../../../translated_images/et/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG ühendab hankija ja generaatori: päring teisendatakse vektoriks, otsitakse dokumendiindeksist asjakohaseid tekstitükke ja need tükid antakse kontekstina LLM-ile, mis genereerib vastuse. Hankija ja generaator võivad kasutada erinevaid mudeleid; RAG ei vaja encoder-decoder transformerit.

Kaks lähenemisviisi RAG rakendamisel vastavalt ettepanekus olevale artiklile: [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst), on:

- **_RAG-Sequence_** kasutades tagastatud dokumente kasutajapäringule parima võimaliku vastuse ennustamiseks

- **RAG-Token** kasutades dokumente järgmise tokeni genereerimiseks ja seejärel nende tagastamiseks kasutaja päringu vastamiseks

### Miks kasutada RAG-e? 

- **Informatsiooni rikkus:** tagab, et tekstipõhised vastused on ajakohased ja värsked. Seega parandab see toimivust domeenipõhiste ülesannete puhul, kasutades sisemist teadmistebaasi.

- Vähendab väljamõeldist, kasutades **kontrollitavaid andmeid** teadmistebaasis, et pakkuda kasutajapäringutele konteksti.

- See on **kulutõhus**, sest need on odavamad võrreldes LLM-i peenhäälestamisega

## Teadmistebaasi loomine

Meie rakendus põhineb meie isiklikel andmetel, st närvivõrgu loengul AI algajate õppekavast.

### Vektoriandmebaasid

Vektoriandmebaas on erinevalt traditsioonilistest andmebaasidest eriline andmebaas, mis on mõeldud manustatud vektorite salvestamiseks, haldamiseks ja otsimiseks. See salvestab dokumentide numbrilised esindused. Andmete lagundamine numbrilisteks manusteks muudab meie tehisintellektisüsteemi jaoks andmete mõistmise ja töötlemise lihtsamaks.

Kuna LLM-idel on piirang sisendtokenite arvu osas, jagame dokumendid enne manustamist tükkideks. Kui kasutaja esitab küsimuse, tuvastavad päringuga kõige sarnasemad manused asjakohased tekstilõigud, mis tagastatakse koos promptiga. Tükkideks jagamine vähendab ka LLM-i antavate tokenite arvu ja seetõttu võib see vähendada kulusid.

Mõned populaarsed vektoriandmebaasid on Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ja DeepLake. Saate luua Azure Cosmos DB mudeli, kasutades Azure CLI-d järgmise käsuga:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Tekstist manustusteks

Enne andmete salvestamist peame need teisendama vektormanusteks. Kui töötate suurte dokumentide või pikkade tekstidega, saate neid tükkideks jagada vastavalt oodatavatele päringutele. Tükkideks jagamine võib toimuda lausetasandil või lõigutasandil. Kuna tükkideks jagamine tuletab tähendusi neid ümbritsevatest sõnadest, võite tükkidele lisada ka teistsugust konteksti, näiteks dokumendi pealkirja või mõningaid sõnu enne või pärast tükki. Andmeid saab tükkideks jagada järgmiselt:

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

Kui andmed on tükkidena olemas, saame kasutada erinevaid manustamismudeleid teksti manustamiseks. Mõned kasutatavad mudelid on: word2vec, OpenAI ada-002, Azure Computer Vision ja paljud teised. Mudeli valik sõltub kasutatavast keelest, kodeeritava sisu tüübist (tekst/pildid/heli), sisendi mahust ja manustuse väljundi pikkusest.

Näiteks OpenAI mudeli `text-embedding-ada-002` abil manustatud tekst näeb välja selline:
![kassi sõna manustus](../../../translated_images/et/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Tagastamine ja vektoripõhine otsing

Kui kasutaja esitab küsimuse, teisendab ta otsija selle vektoriks, kasutades päringukodeerijat, seejärel otsib meie dokumentide otsindeksist dokumendis asjakohaseid vektoreid, mis on sisendiga seotud. Kui see on tehtud, teisendab ta nii sisendvektori kui ka dokumendivektorid tekstiks ja edastab need LLM-ile.

### Tagastamine

Tagastamine toimub siis, kui süsteem püüab kiiresti leida indeksist dokumendid, mis vastavad otsingukriteeriumidele. Otsija eesmärk on saada dokumendid, mida kasutatakse konteksti pakkumiseks ja LLM-i alusena teie andmetel.

Meie andmebaasis otsimiseks on mitu võimalust, näiteks:

- **Märksõnaotsing** - kasutatakse tekstipõhiseks otsinguks

- **Vektoriotsing** - teisendab dokumendid tekstist vektoriesindusteks, kasutades manustamismudeleid, võimaldades **semaantilist otsingut** sõnade tähenduse järgi. Tagastamine toimub päringute põhjal dokumentidele, mille vektoriesindused on kasutajaküsimusele kõige lähemal.

- **Hübriid** - märksõna- ja vektoriotsingu kombinatsioon.

Probleem tekib siis, kui andmebaasis pole sarnast vastust päringule; süsteem tagastab parimat võimalikku teavet, kuid võite rakendada meetodeid, näiteks seada asjakohasuse maksimaalne kaugus või kasutada hübriidotsingut, mis ühendab märksõna- ja vektoriotsingu. Selles õppetükis kasutame hübriidotsingut, mis kombineerib mõlemat tüüpi otsingut. Salvestame oma andmed andmeraami veergudesse, mis sisaldavad nii tükke kui ka manuseid.

### Vektorisarnasus

Otsija otsib teadmistebaasist manuseid, mis asuvad üksteisele lähedal — lähimad naabrid — sest need esindavad sarnaseid tekste. Sellises olukorras, kui kasutaja esitab päringu, manustatakse see esmalt ja seejärel sobitatakse sarnaste manustega. Vektorite sarnasuse võrdlemiseks kasutatakse kõige sagedamini kosinussarnasust, mis põhineb kahe vektori vahelisel nurgal.

Muud sarnasuse mõõdikud on näiteks Eukleidese kaugus, mis on sirge joon vektori otspunktide vahel, ja dot product, mis mõõdab kahe vektori vastavate elementide korrutiste summat.

### Otsinguindeks

Tagastuse tegemiseks peame enne otsingu sooritamist looma teadmistebaasi jaoks otsinguindeksi. Indeks salvestab meie manused ja suudab kiiresti leida kõige sarnasemad tükid isegi suure andmebaasi puhul. Indeksi saame luua lokaalselt järgmiselt:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Uuesti järjestamine

Kui olete päringu esitanud, võib osutuda vajalikuks tulemusi kõige asjakohasemast alates sorteerida. Uuesti järjestamise LLM kasutab masinõpet, et parandada otsingutulemuste asjakohasust, paigutades need kõige asjakohasemast alates. Azure AI Search kasutamisel toimub uuesti järjestamine teie jaoks automaatselt semantilise uuesti järjestaja abil. Näide uuesti järjestamisest lähimate naabrite alusel:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Kõige ühendamine

Viimane samm on lisada LLM, et saada vastuseid, mis tuginevad meie andmetele. Saame selle rakendada järgmiselt:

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

## Meie rakenduse hindamine

### Hindamiskriteeriumid

- Vastuste kvaliteet – tagada, et need kõlaksid loomulikult, ladusalt ja inimlikult

- Andmetel põhinevus – hinnata, kas vastused pärinevad esitatud dokumentidest

- Asjakohasus – hinnata, kas vastus vastab ja on seotud esitatud küsimusega

- Ladusus – kas vastus on grammatikaliselt mõistlik

## RAG-i (Retrieval Augmented Generation) ja vektoriandmebaaside kasutusjuhtumid

On palju erinevaid juhtumeid, kus RAG võib teie rakendust paremaks muuta, näiteks:

- Küsimustele vastamine: oma ettevõtte andmeid kasutaval vestlusbotil, mida töötajad saavad kasutada küsimuste esitamiseks.

- Soovitussüsteemid: süsteem, mis sobitab kõige sarnasemad väärtused, näiteks filmid, restoranid ja palju muud.

- Vestlusbotiteenused: saab salvestada vestluste ajalugu ja kohandada vestlust kasutajaandmete põhjal.

- Pildipõhine otsing vektori manuste põhjal, kasulik pildituvastusel ja anomaaliate tuvastamisel.

## Kokkuvõte

See õppetükk katab RAG põhitõed, alates andmete lisamisest rakendusse kuni päringu töötlemise ja vastuse genereerimiseni. Raamistikud nagu Semantic Kernel ja LangChain aitavad korraldada tagastusprotsesse. Kui teie rakendus vajab agendi funktsiooni, mis otsustab, millal infot pärida või muid tööriistu kutsuda, jätkake [Lesson 17: Building AI agents](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kursusega, mis kasutab Microsoft Agent Frameworki ja Microsoft Foundryt.

## Kodutöö

Et jätkata Retrieval Augmented Generation (RAG) õppimist, võite ehitada:

- Rakenduse esiosa, kasutades valitud raamistikku

- Kasutada kas LangChaini või Semantic Kernelit ja taasluua oma rakendus.

Palju õnne õppetüki lõpetamise puhul 👏.

## Õppimine ei lõpe siin, jätka teekonda

Pärast selle õppetüki lõpetamist vaadake meie [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et jätkata oma generatiivse tehisintellekti teadmiste taseme tõstmist!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->