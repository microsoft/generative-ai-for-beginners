# Otsinguga täiendatud genereerimine (RAG) ja vektorandmebaasid

[![Otsinguga täiendatud genereerimine (RAG) ja vektorandmebaasid](../../../translated_images/et/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Otsingurakenduste õppetunnis õppisime põgusalt, kuidas integreerida suuri keelemudeleid (LLM-e) oma andmetega. Selles õppetunnis süveneme põhjalikumalt sellesse, kuidas siduda oma andmed LLM-rakendusega, millised on selle protsessi mehhanismid ning kuidas andmeid, sealhulgas manuseid ja teksti, talletada.

> **Video peagi saadaval**

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- RAG-i tutvustus: mis see on ja miks seda tehisintellektis (AI-s) kasutatakse.

- Vektorandmebaaside mõistmine ja meie rakenduse jaoks sellise andmebaasi loomine.

- Praktiline näide RAG-i rakendusse integreerimise kohta.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- Selgitada RAG-i tähtsust andmete otsimisel ja töötlemisel.

- Seadistada RAG-rakenduse ja siduda LLM-i oma andmetega

- Integreerida RAG-i ja vektorandmebaase tõhusalt LLM-rakendustesse.

## Meie stsenaarium: LLM-ide täiendamine oma andmetega

Selles õppetunnis tahame lisada oma märkmed haridusvaldkonna idufirmasse, et vestlusrobot saaks eri teemade kohta rohkem teavet. Meie märkmete abil saavad õppijad paremini õppida ja eri teemasid mõista, mis muudab eksamiteks kordamise lihtsamaks. Stsenaariumi loomiseks kasutame järgmist:

- `Azure OpenAI:` LLM-i, mida kasutame vestlusroboti loomiseks

- `AI for beginners' lesson on Neural Networks`: need on andmed, millega seome oma LLM-i

- `Azure AI Search` ja `Azure Cosmos DB:` vektorandmebaasi, kuhu talletame oma andmed ja loome otsinguindeksi

Kasutajad saavad märkmete põhjal luua harjutusteste ja kordamiseks mälukaarte ning teha märkmetest lühikesi ülevaateid. Alustuseks vaatame, mis on RAG ja kuidas see töötab:

## Otsinguga täiendatud genereerimine (RAG)

LLM-il põhinev vestlusrobot töötleb kasutaja viipasid, et luua vastuseid. See on loodud suhtlema ja vestlema kasutajatega väga erinevatel teemadel. Selle vastused piirduvad aga antud konteksti ja algse treeningandmestikuga. Näiteks GPT-4 teadmiste lõppkuupäev on september 2021, mis tähendab, et mudel ei tea pärast seda aega toimunud sündmustest. Lisaks ei sisalda LLM-ide treenimiseks kasutatud andmed konfidentsiaalset teavet, näiteks isiklikke märkmeid või ettevõtte tootejuhendit.

### Kuidas RAG-süsteemid (otsinguga täiendatud genereerimine) töötavad

![joonis, mis näitab RAG-süsteemide tööpõhimõtet](../../../translated_images/et/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Oletame, et soovid juurutada vestlusroboti, mis koostab sinu märkmete põhjal teste. Selleks on vaja ühendust teadmistebaasiga. Siin tuleb appi RAG. RAG-süsteemid toimivad järgmiselt:

- **Teadmistebaas:** enne otsingut tuleb need dokumendid süsteemi sisestada ja eeltöödelda. Tavaliselt jagatakse suured dokumendid väiksemateks osadeks, teisendatakse need tekstimanusteks ja talletatakse andmebaasis.

- **Kasutaja päring:** kasutaja esitab küsimuse

- **Otsing:** kui kasutaja esitab küsimuse, otsib manustusmudel meie teadmistebaasist asjakohast teavet, et anda rohkem konteksti, mis lisatakse viipasse.

- **Täiendatud genereerimine:** LLM täiendab oma vastust otsitud andmete põhjal. See võimaldab koostada vastuse, mis põhineb lisaks eeltreeningu andmetele ka lisatud konteksti asjakohasel teabel. Otsitud andmeid kasutatakse LLM-i vastuste täiendamiseks. Seejärel vastab LLM kasutaja küsimusele.

![RAG-i arhitektuuri skeem](../../../translated_images/et/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG ühendab otsija ja generaatori: päring teisendatakse vektoriks, seda võrreldakse dokumendiindeksiga, et leida asjakohased tekstiosad, ja need osad antakse kontekstina LLM-ile, mis koostab vastuse. Otsija ja generaator võivad kasutada eri mudeleid; RAG ei nõua kodeerija-dekooderiga transformerit.

Kavandatud artikli [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) järgi on RAG-i rakendamiseks kaks lähenemisviisi:

- **_RAG-jada_** kasutab otsitud dokumente, et ennustada kasutaja päringule parimat võimalikku vastust

- **RAG-token** kasutab dokumente järgmise tokeni genereerimiseks ja otsib seejärel dokumentidest vastust kasutaja päringule

### Miks kasutada RAG-süsteeme? 

- **Teaberikkus:** tagab, et tekstivastused on ajakohased. Seega parandab see valdkonnaspetsiifiliste ülesannete sooritust, võimaldades kasutada sisemist teadmistebaasi.

- Vähendab väljamõeldud vastuseid, kasutades kasutaja päringutele konteksti andmiseks teadmistebaasis olevaid **kontrollitavaid andmeid**.

- See on **kulutõhus**, sest on LLM-i peenhäälestamisest ökonoomsem

## Teadmistebaasi loomine

Meie rakendus põhineb meie isiklikel andmetel, st tehisintellekti algajatele mõeldud õppekava närvivõrkude õppetunnil.

### Vektorandmebaasid

Vektorandmebaas on erinevalt tavapärasest andmebaasist eriotstarbeline andmebaas, mis on loodud manustatud vektorite talletamiseks, haldamiseks ja otsimiseks. Selles talletatakse dokumentide arvulisi esitusi. Andmete teisendamine arvulisteks manusteks aitab meie tehisintellektisüsteemil andmeid mõista ja töödelda.

Kuna LLM-idel on sisendtokenite arvu piirang, jagame dokumendid enne nende manustamist osadeks. Kui töötad suurte dokumentide või pikkade tekstidega, saad need osadeks jaotada eeldatavate päringute järgi. Teksti võib tükeldada lausete või lõikude kaupa. Kuna tükeldamisel tuletatakse tähendused ümbritsevatest sõnadest, võid lisada osale täiendavat konteksti, näiteks dokumendi pealkirja või teksti osa ette- või järele. Andmeid saab tükeldada järgmiselt:

Populaarsed vektorandmebaasid on näiteks Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ja DeepLake. Azure Cosmos DB mudeli saad luua Azure CLI abil järgmise käsuga:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Tekstist manusteks

Enne andmete talletamist peame need teisendama vektormanusteks. Kui töötad suurte dokumentide või pikkade tekstidega, saad need tükeldada eeldatavate päringute alusel. Tükeldada võib lausete või lõikude kaupa. Kuna tükeldamisel tuletatakse tähendused ümbritsevatest sõnadest, saad osale lisada täiendavat konteksti, näiteks dokumendi pealkirja või teksti osa ette- või järele. Andmeid saab tükeldada järgmiselt:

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

Pärast tükeldamist saame teksti manustada eri manustusmudelite abil. Kasutada saab näiteks järgmisi mudeleid: word2vec, OpenAI ada-002, Azure Computer Vision ja paljud teised. Mudeli valik sõltub kasutatavatest keeltest, kodeeritava sisu tüübist (tekst/pildid/heli), kodeeritava sisendi suurusest ja manustuse väljundi pikkusest.

Näide OpenAI mudeliga `text-embedding-ada-002` manustatud tekstist:
![sõna cat manus](../../../translated_images/et/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Otsing ja vektorotsing

Kui kasutaja esitab küsimuse, teisendab otsija selle päringu kodeerija abil vektoriks ning otsib seejärel meie dokumendiotsingu indeksist sisendiga seotud asjakohaseid vektoreid. Seejärel teisendab ta nii sisendvektori kui ka dokumendivektorid tekstiks ja edastab need LLM-ile.

### Otsing

Otsing toimub siis, kui süsteem püüab kiiresti leida indeksist otsingukriteeriumidele vastavaid dokumente. Otsija eesmärk on leida dokumendid, mida kasutatakse konteksti andmiseks ja LLM-i sinu andmetega sidumiseks.

Andmebaasis saab otsingut teha mitmel viisil, näiteks:

- **Märksõnaotsing** - kasutatakse teksti otsimiseks

- **Vektorotsing** - teisendab dokumendid manustusmudelite abil tekstist vektorkujule, võimaldades sõnade tähendusel põhinevat **semantilist otsingut**. Otsing toimub dokumentide hulgast nende pärimise teel, mille vektorkujutised asuvad kasutaja küsimusele kõige lähemal.

- **Hübriidotsing** - märksõna- ja vektorotsingu kombinatsioon.

Otsingu puhul tekib probleem siis, kui andmebaasis pole päringule sarnast vastust. Süsteem tagastab seejärel parima leitud teabe, kuid kasutada saab näiteks asjakohasuse maksimaalse kauguse määramist või hübriidotsingut, mis ühendab märksõna- ja vektorotsingu. Selles õppetunnis kasutame hübriidotsingut, mis ühendab vektor- ja märksõnaotsingu. Talletame andmed andmeraami, mille veerud sisaldavad nii osi kui ka manuseid.

### Vektorite sarnasus

Otsija otsib teadmistebaasist lähestikku asuvaid manuseid ehk lähimaid naabreid, sest need tähistavad sarnaseid tekste. Selles stsenaariumis manustatakse kasutaja päring esmalt ja seejärel võrreldakse seda sarnaste manustega. Kõige levinum vektorite sarnasuse mõõdik on koosinussarnasus, mis põhineb kahe vektori vahelisel nurgal.

Sarnasuse mõõtmiseks saab kasutada ka Eukleidilist kaugust, mis on vektorite otspunktide vaheline sirgjoon, ning skalaarkorrutist, mis mõõdab kahe vektori vastavate elementide korrutiste summat.

### Otsinguindeks

Enne otsingu tegemist peame oma teadmistebaasi jaoks looma otsinguindeksi. Indeks talletab manused ja suudab ka suures andmebaasis kiiresti leida kõige sarnasemad osad. Saame luua indeksi kohalikult järgmise käsuga:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Tulemuste ümberjärjestamine

Pärast andmebaasist päringu tegemist võib olla vaja tulemused asjakohasuse järgi järjestada. Ümberjärjestav LLM kasutab masinõpet otsingutulemuste asjakohasuse parandamiseks, järjestades need kõige asjakohasemast alates. Azure AI Search teeb ümberjärjestamise sinu eest automaatselt semantilise ümberjärjestaja abil. Näide sellest, kuidas ümberjärjestamine lähimate naabrite abil toimib:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Valikuline harjutus: lükka tagasi küsimused, millele puuduvad toetavad tekstilõigud

Ülaltoodud indeks kasutab vaikimisi Eukleidilist kaugust: **väiksemad kaugused on paremad**. `kneighbors` tagastab lähimad tekstilõigud ka siis, kui ükski neist küsimusele ei vasta. Proovi määrata maksimaalne kaugus enne nende tekstilõikude kasutamist:

1. Koosta märgendatud kalibreerimiskogum, milles on mitu õppetunni andmetega vastatavat küsimust, näiteks "Millist liiki klassifikatsiooni perceptron teeb?" ja "Milliseid närvivõrkude raamistikke käsitletakse?", ning mitu tahtlikult toetamata küsimust, näiteks "Mis on Jaapani pealinn?" ja "Kuidas teha juuretisega leiba?" Kontrolli allikatekstilõike, et märgendid kinnitada.
2. Manusta iga küsimus tööriistaga `create_embeddings`, tee päring `nbrs.kneighbors([query_vector])` abil ning salvesta lähim kaugus (`distances[0][0]`) koos selle märgendiga. Võrdle kaugusi ja vali nende märgendatud näidete põhjal maksimaalne kaugus; tulemused võivad kattuda, seega arvesta nii toetatud küsimustega, mis tagasi lükatakse, kui ka toetamata küsimustega, mis vastu võetakse.
3. Katseta valitud maksimaalset kaugust eraldi toetatud ja toetamata küsimustega, mida kalibreerimiseks ei kasutatud. Vaata otsitud tekstilõigud üle ja võrdle otsuseid märgenditega. Kui tulemused on kehvad, vaata kalibreerimiskogum uuesti üle ja hinda lahendust uute, seni kasutamata küsimuste põhjal.
4. Laiendusena allpool olevale vestlusrobotile seo iga tagastatud kaugus selle indeksiga ja lisa ainult need osad, mille kaugus on sinu valitud maksimaalsest kaugusest **väiksem või sellega võrdne**. Kui ükski osa tingimusele ei vasta, tagasta enne mudeli kutsumist näiteks teade "Esitatud dokumentides pole selle küsimuse vastamiseks piisavalt tõendeid." Vastasel juhul kasuta kontekstina ainult tingimusele vastavaid osi.

Kaugus on heuristik, mitte tõend selle kohta, et tekstilõik vastab küsimusele. Kalibreeri maksimaalne kaugus uuesti, kui korpus või manused muutuvad; ära kasuta mõne teise kauguse- või sarnasusemõõdiku lävendit uuesti.

## Paneme kõik kokku

Viimase sammuna lisame LLM-i, et saada vastuseid, mis on meie andmetega seotud. Saame seda rakendada järgmiselt:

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

## Rakenduse hindamine

### Hindamismõõdikud

- Esitatud vastuste kvaliteet: hinnatakse, kas need kõlavad loomulikult, ladusalt ja inimlikult

- Andmete põhjendatus: hinnatakse, kas vastus põhines esitatud dokumentidel

- Asjakohasus: hinnatakse, kas vastus vastab esitatud küsimusele ja on sellega seotud

- Ladusus - hinnatakse, kas vastus on grammatiliselt mõistlik

## RAG-i (otsinguga täiendatud genereerimine) ja vektorandmebaaside kasutusjuhud

RAG saab sinu rakendust täiustada paljudel juhtudel, näiteks:

- Küsimustele vastamine: ettevõtte andmete sidumine vestlusrobotiga, mille abil töötajad saavad küsimusi esitada.

- Soovitussüsteemid: süsteemi loomine, mis leiab kõige sarnasemad väärtused, näiteks filmid, restoranid ja palju muud.

- Vestlusroboti teenused: vestlusajalugu saab talletada ja vestlust kasutajaandmete põhjal isikupärastada.

- Vektormanustel põhinev pildiotsing, mis on kasulik pildituvastuses ja anomaaliate tuvastamisel.

## Kokkuvõte

Selles õppetunnis käsitlesime RAG-i põhialuseid alates andmete rakendusse lisamisest kuni päringu töötlemise ja vastuse genereerimiseni. Raamistikud, nagu Semantic Kernel ja LangChain, võivad aidata otsingutöövooge korraldada. Kui sinu rakendus vajab agenti, kes otsustab, millal teavet otsida või muid tööriistu kasutada, jätka õppetunniga [Õppetund 17: tehisintellekti agentide loomine](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), kus kasutatakse Microsoft Agent Frameworki ja Microsoft Foundryt.

## Ülesanne

Otsinguga täiendatud genereerimise (RAG) õppimise jätkamiseks saad luua järgmise:

- Loo rakendusele kasutajaliides enda valitud raamistikuga

- Kasuta kas LangChaini või Semantic Kerneli raamistikku ja loo oma rakendus uuesti.

Õnnitleme õppetunni läbimise puhul 👏.

## Õppimine ei piirdu siin, jätka teekonda

Pärast selle õppetunni läbimist vaata meie [generatiivse tehisintellekti õppekogumikku](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et oma teadmisi generatiivsest tehisintellektist edasi täiendada!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->