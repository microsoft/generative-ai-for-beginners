# Otsinguga rikastatud genereerimine (RAG) ja vekt andmebaasid

[![Otsinguga rikastatud genereerimine (RAG) ja vekt andmebaasid](../../../translated_images/et/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Otsingurakenduste õppetunnis õppisime põgusalt, kuidas integreerida oma andmeid suurtesse keelemudelitesse (LLM-id). Selles õppetunnis süveneme põhjalikumalt sellesse, kuidas siduda andmed LLM-rakendusega, millised on protsessi mehhanismid ning milliseid andmete salvestamise meetodeid saab kasutada, sealhulgas vektorrepresentatsioone ja teksti.

> **Video tuleb peagi**

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Sissejuhatus RAG-i: mis see on ja miks seda AI-s kasutatakse (tehisintellekt).

- Saame teada, mis on vekt andmebaasid, ja loome ühe oma rakenduse jaoks.

- Praktiline näide RAG-i integreerimisest rakendusse.

## Õpieesmärgid

Selle õppetunni läbimise järel oskad:

- Selgitada RAG-i tähtsust andmete otsimisel ja töötlemisel.

- Seadistada RAG-rakenduse ja siduda LLM-i oma andmetega

- Integreerida RAG-i ja vekt andmebaase tõhusalt LLM-rakendustesse.

## Meie stsenaarium: täiendame LLM-e oma andmetega

Selles õppetunnis soovime lisada oma märkmed haridusiduettevõtte rakendusse, et vestlusrobot saaks eri teemade kohta rohkem teavet. Meie märkmete abil saavad õppijad paremini õppida ja eri teemasid mõista, mis hõlbustab eksamiteks kordamist. Stsenaariumi loomiseks kasutame järgmist:

- `Azure OpenAI:` LLM-i, mille abil loome oma vestlusroboti

- `AI for beginners' lesson on Neural Networks`: need on andmed, mille abil LLM-i täiendame

- `Azure AI Search` ja `Azure Cosmos DB:` vekt andmebaasi andmete salvestamiseks ja otsinguindeksi loomiseks

Kasutajad saavad märkmete põhjal luua harjutusteste ja kordamiseks mõeldud mälukaarte ning võtta märkmed kokku lühikesteks ülevaadeteks. Alustuseks vaatame, mis on RAG ja kuidas see töötab:

## Otsinguga rikastatud genereerimine (RAG)

LLM-il põhinev vestlusrobot töötleb kasutaja viipasid, et vastuseid luua. See on loodud kasutajatega suhtlemiseks ja käsitleb paljusid eri teemasid. Selle vastused piirduvad aga esitatud konteksti ja mudeli algsete treeningandmetega. Näiteks on GPT-4 teadmiste piiriks september 2021, mistõttu puuduvad tal teadmised pärast seda aega toimunud sündmustest. Lisaks ei sisalda LLM-ide treenimiseks kasutatud andmed konfidentsiaalset teavet, näiteks isiklikke märkmeid või ettevõtte tootejuhendit.

### Kuidas RAG-id (otsinguga rikastatud genereerimine) töötavad

![joonis, mis näitab, kuidas RAG-id töötavad](../../../translated_images/et/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Oletame, et soovid juurutada vestlusroboti, mis koostab sinu märkmetest teste. Selleks on vaja ühendust teadmistebaasiga. Siin tulebki appi RAG. RAG toimib järgmiselt:

- **Teadmistebaas:** Enne otsingut tuleb need dokumendid sisse lugeda ja eeltöödelda. Tavaliselt jaotatakse suured dokumendid väiksemateks osadeks, teisendatakse need tekstivektorrepresentatsioonideks ja salvestatakse andmebaasi.

- **Kasutaja päring:** kasutaja esitab küsimuse

- **Otsing:** Kui kasutaja esitab küsimuse, otsib vektorrepresentatsiooni mudel meie teadmistebaasist asjakohast teavet, et lisada viibale rohkem konteksti.

- **Täiendatud genereerimine:** LLM täiendab oma vastust otsitud andmete põhjal. Nii ei põhine loodud vastus ainult eeltreeningu andmetel, vaid arvestab ka lisatud kontekstis oleva asjakohase teabega. Otsitud andmete abil täiendatakse LLM-i vastuseid. Seejärel vastab LLM kasutaja küsimusele.

![RAG-arhitektuuri diagramm](../../../translated_images/et/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG ühendab otsija ja generaatori: päring teisendatakse vektoriks, seda võrreldakse dokumendiindeksiga asjakohaste tekstiosade leidmiseks ning need osad antakse kontekstina LLM-ile, mis koostab vastuse. Otsija ja generaator võivad kasutada eri mudeleid; RAG ei nõua kodeerija-dekodeerija transformerit.

Kavandatavas artiklis kirjeldatakse RAG-i rakendamiseks kaht lähenemisviisi: [Otsinguga täiendatud genereerimine teadmistepõhiste NLP-ülesannete jaoks (loomuliku keele töötlemise tarkvara) ülesanded](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) on järgmised:

- **_RAG-Sequence_** otsitud dokumentide kasutamine kasutaja päringule parima võimaliku vastuse ennustamiseks

- **RAG-Token** dokumentide kasutamine järgmise tokeni genereerimiseks ja seejärel nende otsimine kasutaja päringule vastamiseks

### Miks kasutada RAG-i? 

- **Teaberikkus:** tagab, et tekstivastused on ajakohased. Seega parandab see valdkonnapõhiste ülesannete täitmist, võimaldades kasutada sisemist teadmistebaasi.

- Vähendab väljamõeldud vastuseid, kasutades **kontrollitavaid andmeid** teadmistebaasis, et anda kasutaja päringutele konteksti.

- See on **kulutõhus** sest see on LLM-i peenhäälestamisest soodsam

## Teadmistebaasi loomine

Meie rakendus põhineb meie isiklikel andmetel, st AI for Beginnersi õppekava närvivõrkude õppetunnil.

### Vekt andmebaasid

Erinevalt tavapärastest andmebaasidest on vekt andmebaas spetsiaalne andmebaas, mis on loodud vektorrepresentatsioonide salvestamiseks, haldamiseks ja otsimiseks. See salvestab dokumentide arvulisi esitusi. Andmete teisendamine arvulisteks vektorrepresentatsioonideks hõlbustab meie tehisintellektisüsteemil andmete mõistmist ja töötlemist.

Kuna LLM-idel on sisendtokenite arvule piirang, jaotame dokumendid enne vektorrepresentatsioonide loomist osadeks. Kui kasutaja esitab küsimuse, leitakse päringuga kõige sarnasemad vektorrepresentatsioonid, mille põhjal tuvastatakse asjakohased tekstiosad ja lisatakse need viibale. Osadeks jaotamine vähendab ka LLM-ile edastatavate tokenite arvu ja seega võib vähendada kulusid.

Populaarsete vekt andmebaaside hulka kuuluvad Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ja DeepLake. Azure CLI abil saab Azure Cosmos DB mudeli luua järgmise käsuga:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Tekstist vektorrepresentatsioonideks

Enne andmete salvestamist peame need teisendama vektorrepresentatsioonideks. Kui töötad suurte dokumentide või pikkade tekstidega, võid need jaotada osadeks eeldatavate päringute põhjal. Osadeks jaotada saab lausete või lõikude kaupa. Kuna osade tähendus sõltub neid ümbritsevatest sõnadest, võid lisada osale konteksti, näiteks dokumendi pealkirja või teksti enne või pärast seda. Andmeid saab osadeks jaotada järgmiselt:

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

Pärast osadeks jaotamist saame teksti vektorrepresentatsioonideks teisendada eri vektoriseerimismudelite abil. Kasutada saab näiteks word2vec-i, OpenAI ada-002 mudelit, Azure Computer Visioni ja paljusid teisi. Mudeli valik sõltub kasutatavatest keeltest, kodeeritava sisu tüübist (tekst/pildid/heli), kodeeritava sisendi suurusest ja vektorrepresentatsiooni pikkusest.

Näide OpenAI abil vektorrepresentatsiooniks teisendatud tekstist: `text-embedding-ada-002` mudel:
![sõna „cat” vektorrepresentatsioon](../../../translated_images/et/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Otsing ja vektorotsing

Kui kasutaja esitab küsimuse, teisendab otsija selle päringukodeerija abil vektoriks ja otsib seejärel meie dokumentide otsinguindeksist sisendiga seotud asjakohaseid dokumendivektoreid. Seejärel teisendab süsteem nii sisendvektori kui ka dokumendivektorid tekstiks ja edastab need LLM-ile.

### Otsing

Otsimine toimub siis, kui süsteem püüab otsingukriteeriumidele vastavad dokumendid indeksist kiiresti leida. Otsija eesmärk on leida dokumendid, mis annavad konteksti ja seovad LLM-i sinu andmetega.

Andmebaasis saab otsida mitmel viisil, näiteks:

- **Märksõnaotsing** – kasutatakse tekstiotsinguks

- **Vektorotsing** – teisendab dokumendid vektoriseerimismudelite abil tekstist vektoriteks, võimaldades **semantilist otsingut** sõnade tähenduse põhjal. Otsinguks leitakse dokumendid, mille vektorrepresentatsioonid on kasutaja küsimusele kõige lähemal.

- **Hübriidotsing** – märksõna- ja vektorotsingu kombinatsioon.

Otsingul võib tekkida probleem, kui andmebaasis pole päringuga sarnast vastust: sel juhul tagastab süsteem parima leitud teabe. Selle vältimiseks saab näiteks määrata asjakohasuse maksimaalse kauguse või kasutada hübriidotsingut, mis ühendab märksõna- ja vektorotsingu. Selles õppetunnis kasutame hübriidotsingut, mis ühendab vektor- ja märksõnaotsingu. Salvestame andmed andmeraami, mille veergudes on nii tekstiosad kui ka nende vektorrepresentatsioonid.

### Vektorite sarnasus

Otsija leiab teadmistebaasist lähestikku asuvad vektorrepresentatsioonid ehk lähimad naabrid, sest need esindavad sarnaseid tekste. Selles stsenaariumis teisendatakse kasutaja päring esmalt vektorrepresentatsiooniks ja seejärel võrreldakse seda sarnaste vektorrepresentatsioonidega. Kõige levinum vektorite sarnasuse mõõdik on koosinussarnasus, mis põhineb kahe vektori vahelisel nurgal.

Sarnasuse mõõtmiseks saab kasutada ka eukleidilist kaugust, mis on vektorite otspunktide vaheline sirgjoon, ja skalaarkorrutist, mis mõõdab kahe vektori vastavate elementide korrutiste summat.

### Otsinguindeks

Enne otsingu tegemist peame looma oma teadmistebaasi jaoks otsinguindeksi. Indeks salvestab vektorrepresentatsioonid ja võimaldab sarnaseimad tekstiosad kiiresti leida isegi suurest andmebaasist. Saame luua indeksi kohapeal järgmise käsuga:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Tulemuste ümberjärjestamine

Pärast andmebaasi päringut võib olla vaja tulemused asjakohasuse järgi järjestada. Ümberjärjestav LLM kasutab masinõpet otsingutulemuste asjakohasuse parandamiseks, järjestades need kõige asjakohasemast alates. Azure AI Searchi abil toimub ümberjärjestamine automaatselt semantilise ümberjärjestaja abil. Näide lähimate naabrite abil ümberjärjestamise toimimisest:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Valikuline harjutus: lükka tagasi küsimused, millele toetavaid tekstilõike pole

Ülaltoodud indeks kasutab vaikimisi eukleidilist kaugust: **väiksemad kaugused on paremad**. `kneighbors` see tagastab siiski lähimad tekstilõigud ka siis, kui ükski neist küsimusele ei vasta. Proovi enne nende tekstilõikude kasutamist määrata maksimaalne kaugus:

1. Koosta märgendatud kalibreerimiskomplekt, milles on mitu küsimust, millele õppetunni andmed vastavad, näiteks „Millist liiki klassifikatsiooni teeb perceptron?” ja „Milliseid närvivõrkude raamistikke käsitletakse?”, ning mitu küsimust, millele andmed teadlikult tuge ei paku, näiteks „Mis on Jaapani pealinn?” ja „Kuidas küpsetada juuretisesaia?”. Kontrolli lähteteksti lõike, et märgendid kinnitada.
2. Teisenda iga küsimus vektorrepresentatsiooniks mudeli `create_embeddings`abil, kasuta päringukodeerijat `nbrs.kneighbors([query_vector])`ning salvesta lähim kaugus (`distances[0][0]`) koos märgendiga. Võrdle kaugusi ja vali nende märgendatud näidete põhjal maksimaalne väärtus; väärtused võivad kattuda, seega arvesta nii sellega, et toetatud küsimused võidakse tagasi lükata, kui ka sellega, et toetamata küsimused võidakse vastu võtta.
3. Testi valitud maksimumi eraldi toetatud ja toetamata küsimustega, mida kalibreerimisel ei kasutatud. Vaata otsitud tekstilõigud üle ja võrdle otsuseid märgenditega. Kui tulemused on kehvad, vaata kalibreerimiskomplekt uuesti läbi ja hinda uuesti uute, katsekomplektist välja jäetud küsimuste põhjal.
4. Täienda allpool olevat vestlusrobotit nii, et seostad iga tagastatud kauguse selle indeksiga ja kaasad ainult need tekstiosad, mille kaugus on **väiksem või võrdne** maksimumväärtusega. Kui ükski tekstiosa tingimust ei täida, tagasta enne mudeli käivitamist näiteks teade „Esitatud dokumentides pole sellele küsimusele vastamiseks piisavalt tõendeid.” Vastasel juhul kasuta kontekstina ainult tingimusele vastavaid tekstilõike.

Kaugus on heuristik, mitte tõend selle kohta, et tekstilõik küsimusele vastab. Kui korpus või vektorrepresentatsioonid muutuvad, kalibreeri maksimum uuesti; ära kasuta teise kaugus- või sarnasuse mõõdiku lävendit.

## Paneme kõik kokku

Viimase sammuna lisame protsessi LLM-i, et saada vastuseid, mis põhinevad meie andmetel. Saame selle rakendada järgmiselt:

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

## Meie rakenduse hindamine

### Hindamismõõdikud

- Vastuste kvaliteet: hinnata, kas vastused kõlavad loomuliku, ladusa ja inimlikuna

- Andmete põhjendatus: hinnata, kas vastus pärineb esitatud dokumentidest

- Asjakohasus: hinnata, kas vastus sobib esitatud küsimusega ja on sellega seotud

- Ladusus – kas vastus on grammatiliselt arusaadav

## RAG-i kasutusjuhtumid (otsinguga rikastatud genereerimine) ja vekt andmebaasid

RAG võib sinu rakendust täiustada paljudel eri juhtudel, näiteks:

- Küsimustele vastamine: ettevõtte andmete sidumine vestlusega, kus töötajad saavad küsimusi esitada.

- Soovitussüsteemid: luua süsteem, mis leiab kõige sarnasemad väärtused, näiteks filmid, restoranid ja palju muud.

- Vestlusrobotite teenused: vestlusajalugu saab salvestada ja kasutajaandmete põhjal vestlust isikupärastada.

- Vektorrepresentatsioonidel põhinev pildiotsing, mis on kasulik pildituvastuses ja anomaaliate tuvastamisel.

## Kokkuvõte

Selles õppetunnis käsitleti RAG-i põhialuseid alates andmete lisamisest rakendusse kuni päringu töötlemise ja vastuse koostamiseni. Raamistikud, näiteks Semantic Kernel ja LangChain, aitavad otsingutorustikke korraldada. Kui sinu rakendus vajab agenti, kes otsustab, millal teavet otsida või muid tööriistu kasutada, jätka teemaga [17. õppetund: tehisintellekti agentide loomine](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), kus kasutatakse Microsoft Agent Frameworki ja Microsoft Foundryt.

## Ülesanne

Otsinguga rikastatud genereerimise õppimise jätkamiseks (RAG-i) võid teha järgmist:

- Loo rakendusele kasutajaliides enda valitud raamistikuga

- Kasuta kas LangChaini või Semantic Kerneli raamistikku ja loo oma rakendus uuesti.

Palju õnne õppetunni läbimise puhul 👏.

## Õppimine ei lõpe siin – jätka oma teekonda

Pärast selle õppetunni läbimist vaata ka meie [generatiivse tehisintellekti õppematerjalide kogu](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et jätkata oma generatiivse tehisintellekti alaste teadmiste täiendamist!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->