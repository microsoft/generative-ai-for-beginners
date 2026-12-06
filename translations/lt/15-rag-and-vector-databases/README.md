# Paieškos Pagrindu Grįsta Generacija (RAG) ir Vektorinės Duomenų Bazės

[![Paieškos Pagrindu Grįsta Generacija (RAG) ir Vektorinės Duomenų Bazės](../../../translated_images/lt/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Paieškos programų pamokoje trumpai apžvelgėme, kaip integruoti savo duomenis į Didelius Kalbos Modelius (LLM). Šioje pamokoje gilinsimės į jūsų duomenų pagrindimą jūsų LLM taikomojoje programoje, proceso mechaniką ir duomenų saugojimo metodus, įskaitant tiek įterpimus, tiek tekstą.

> **Vaizdo įrašas netrukus**

## Įvadas

Šioje pamokoje apžvelgsime šiuos dalykus:

- Įvadas į RAG, kas tai yra ir kodėl tai naudojama dirbtiniame intelekte (DI).

- Supratimas, kas yra vektorinės duomenų bazės ir kaip sukurti jas mūsų taikomajai programai.

- Praktinis pavyzdys, kaip integruoti RAG į taikomąją programą.

## Mokymosi Tikslai

Baigę šią pamoką galėsite:

- Paaiškinti RAG svarbą duomenų paieškoje ir apdorojime.

- Sukonfigūruoti RAG taikomąją programą ir pagrįsti LLM savo duomenimis.

- Efektyviai integruoti RAG ir vektorines duomenų bazes LLM taikomosiose programose.

## Mūsų Scenarijus: mūsų LLM praturtinimas savo duomenimis

Šiai pamokai norime pridėti savo užrašus į švietimo startuolį, kad pokalbių robotas galėtų gauti daugiau informacijos apie įvairias temas. Naudodami mūsų užrašus, mokiniai galės geriau mokytis ir suprasti skirtingas temas, todėl lengviau ruošis egzaminams. Norėdami sukurti mūsų scenarijų, naudosime:

- `Azure OpenAI:` LLM, kurį naudosime kurdami savo pokalbių robotą

- `AI for beginners' lesson on Neural Networks`: tai bus duomenys, kuriais pagrįsime savo LLM

- `Azure AI Search` ir `Azure Cosmos DB:` vektorinę duomenų bazę mūsų duomenims saugoti ir paieškos indeksui kurti

Vartotojai galės kurti praktikos viktorinas ir peržiūros atmintines iš savo užrašų ir apibendrinti tuos užrašus į glaustus apžvalginius tekstus. Pradžiai pažvelkime, kas yra RAG ir kaip jis veikia:

## Paieškos Pagrindu Grįsta Generacija (RAG)

Pokalbių robotas, veikiantis su LLM, apdoroja naudotojo užklausas generuoti atsakymus. Jis skirtas būti interaktyvus ir bendrauti su vartotojais plačiu temų spektru. Tačiau jo atsakymai ribojami pateikto konteksto ir pagrindinių mokymosi duomenų. Pavyzdžiui, GPT-4 žinių riba yra 2021 metų rugsėjis, reiškiantis, kad jis nesuvokia įvykių, įvykusių po šios datos. Be to, duomenys, naudoti LLM mokymuisi, neapima konfidencialios informacijos, tokios kaip asmeniniai užrašai ar įmonės produktų vadovai.

### Kaip veikia RAG (Paieškos Pagrindu Grįsta Generacija)

![braižinys, rodantis, kaip veikia RAG](../../../translated_images/lt/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tarkime, norite sukurti pokalbių robotą, kuris kuria viktorinas iš jūsų užrašų — tam reikės prisijungimo prie žinių bazės. Čia RAG ateina į pagalbą. RAG veikia taip:

- **Žinių bazė:** prieš paiešką šie dokumentai turi būti įkelti ir išankstiniai apdoroti, dažniausiai dideli dokumentai suskaidomi į mažesnes dalis, paverčiami tekstiniais įterpimais ir saugomi duomenų bazėje.

- **Vartotojo užklausa:** vartotojas užduoda klausimą

- **Paieška:** kai vartotojas užduoda klausimą, įterpimo modelis suranda susijusią informaciją iš mūsų žinių bazės, kuri suteiks daugiau konteksto, įtraukiamo į užklausą.

- **Pagrįsta generacija:** LLM pagerina savo atsakymą, remdamasis surinktais duomenimis. Tai leidžia sugeneruotam atsakymui remtis ne tik iš anksto apmokytais duomenimis, bet ir svarbia informacija iš pridėto konteksto. Paieškos duomenys naudojami LLM atsakymų praturtinimui. Tada LLM pateikia atsakymą vartotojo klausimui.

![Diagrama, rodanti RAG architektūrą](../../../translated_images/lt/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG sujungia paieškos sistemą su generatoriumi: užklausa paverčiama vektoriumi, kuris lyginamas su dokumentų indeksu, kad būtų surastos susijusios teksto dalys, ir tos dalys pateikiamos kaip kontekstas LLM, kuris sugeneruoja atsakymą. Paieškos sistema ir generatorius gali naudoti skirtingus modelius; RAG nereikalauja kodavimo-dekodavimo transformatoriaus.

Du požiūriai į RAG įgyvendinimą pagal siūlomą straipsnį: [Retrieval-Augmented Generation for Knowledge intensive NLP (natūralios kalbos apdorojimo programinė įranga) užduotys](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) yra:

- **_RAG-Sequence_** naudojant gautus dokumentus geriausio įmanomo atsakymo vartotojo užklausai prognozavimui

- **RAG-Token** naudojant dokumentus kitam simboliui generuoti, tada juos gaunant atsakyti į vartotojo užklausą

### Kodėl naudoti RAG? 

- **Informacijos gausa:** užtikrina tekstinius atsakymus yra naujausius ir aktualius. Todėl jis pagerina našumą specifinėse srityse, pasiekiant vidinę žinių bazę.

- Mažina išgalvojimą, naudodamas **patikrintus duomenis** žinių bazėje, kad suteiktų kontekstą vartotojo užklausoms.

- Tai yra **ekonomiškai efektyvus**, nes jie yra pigesni, palyginti su didelio kalbos modelio (LLM) papildomu mokymu

## Žinių bazės kūrimas

Mūsų programa pagrįsta asmeniniais duomenimis, pvz., neuroninių tinklų pamoka iš AI pradedantiesiems programos.

### Vektorinės duomenų bazės

Vektorinė duomenų bazė, skirtingai nuo tradicinių duomenų bazių, yra specializuota duomenų bazė, skirta saugoti, valdyti ir ieškoti įterptų vektorių. Ji saugo dokumentų skaitmenines reprezentacijas. Duomenų skaidymas į skaitmeninius įterpimus leidžia mūsų AI sistemai lengviau suprasti ir apdoroti duomenis.

Kadangi LLM turi ribotą įvesties simbolių skaičių, mes suskaidome dokumentus į dalis prieš juos įterpiant. Kai vartotojas užduoda klausimą, įterpimai, kurie yra panašiausi į užklausą, identifikuoja atitinkamas teksto dalis, kurios grąžinamos kartu su užklausa. Dalinimas taip pat sumažina simbolių kiekį, perduodamų LLM, taigi gali sumažinti ir kaštus.

Populiarios vektorinių duomenų bazės yra Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ir DeepLake. Galite sukurti Azure Cosmos DB modelį naudodami Azure CLI su šia komanda:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Iš teksto į įterpimus

Prieš saugodami duomenis turėsime paversti juos vektoriniais įterpimais prieš juos saugant duomenų bazėje. Jei dirbate su dideliais dokumentais ar ilgais tekstais, galite juos suskaidyti pagal tikimąsi užklausas. Skaidymas gali būti sakinio lygiu arba pastraipos lygiu. Kadangi dalijimosi prasmingumas priklauso nuo žodžių aplink, galite pridėti ir kitą kontekstą prie dalies, pavyzdžiui, pridėdami dokumento pavadinimą arba įtraukę tekstą prieš arba po dalies. Duomenis galite suskaidyti taip:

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

Sukirčius, galime tada įterpti tekstą naudodami skirtingus įterpimo modelius. Kai kurie modeliai, kuriuos galite naudoti, yra: word2vec, OpenAI ada-002, Azure Kompiuterinė Vizija ir daugelis kitų. Modelio pasirinkimas priklausys nuo kalbų, kurias naudojate, užkoduoto turinio tipo (tekstai/vaizdai/garsai), įvesties dydžio ir įterpimo ilgumo.

Pavyzdys, kaip atrodo įterptas tekstas naudojant OpenAI `text-embedding-ada-002` modelį:
![žodžio cat įterpimas](../../../translated_images/lt/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Gavimas ir vektorinė paieška

Kai vartotojas užduoda klausimą, gavėjas paverčia jį į vektorių naudodamas užklausos koduoklį, tuomet ieško mūsų dokumentų paieškos indekse atitinkamų vektorių, susijusių su įvestimi. Baigęs, jis paverčia tiek įvesties vektorių, tiek dokumentų vektorius į tekstą ir perduoda per LLM.

### Gavimas

Gavimas vyksta, kai sistema bando greitai rasti dokumentus iš indekso, atitinkančius paieškos kriterijus. Gavėjo tikslas – gauti dokumentus, kurie bus naudojami kontekstui suteikti ir pagrįsti LLM jūsų duomenimis.

Galima keliais būdais atlikti paiešką mūsų duomenų bazėje, tokiomis kaip:

- **Raktinių žodžių paieška** – naudojama tekstinėms paieškoms

- **Vektorų paieška** – paverčia dokumentus iš teksto į vektorių reprezentacijas naudojant įterpimo modelius, leidžiančius atlikti **semantinę paiešką** žodžių reikšmės pagrindu. Gavimas bus vykdomas užklausiant dokumentus, kurių vektorinės reprezentacijos yra arčiausiai vartotojo klausimo.

- **Hibridinė** – abiejų, raktinių žodžių ir vektorinės paieškos, derinys.

Iššūkis gaunant yra tada, kai duomenų bazėje nėra panašaus atsakymo užklausai; sistema tuomet pateikia geriausią turimą informaciją, tačiau galite naudoti taktikas, tokias kaip nustatyti maksimalų reikšmingumo atstumą arba naudoti hibridinę paiešką, derinančią raktinių žodžių ir vektorinę paiešką. Šioje pamokoje naudosime hibridinę paiešką, apimančią tiek vektorinę, tiek raktinių žodžių paiešką. Mūsų duomenis saugosime duomenų lentelėje su stulpeliais, kuriuose yra dalys ir įterpimai.

### Vektorinė panašumas

Gavėjas ieškos žinių bazėje įterpimų, kurie yra arti vienas kito – artimiausių kaimynų – kadangi jie atspindi panašius tekstus. Šiuo atveju, kai vartotojas pateikia užklausą, ji pirmiausia įterpiama, o tada sutapatinama su panašiais įterpimais. Dažniausiai naudojamas vektorinės panašumo matas yra kosinuso panašumas, kuris grindžiamas kampu tarp dviejų vektorių.

Kiti panašumo matavimai yra Euklido atstumas, tiesi linija tarp vektorių galų, ir skalini produktas, kuris matuoja atitinkamų elementų dauginio sumą dviejuose vektoriuose.

### Paieškos indeksas

Atliekant gavimą, turėsime sukurti paieškos indeksą savo žinių bazei prieš atlikdami paiešką. Indeksas saugos mūsų įterpimus ir gali greitai rasti panašiausias dalis net didelėje duomenų bazėje. Galime sukurti indeksą vietoje naudodami:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Perskirstymas

Pateikus užklausą duomenų bazėje, gali reikėti rūšiuoti rezultatus nuo labiausiai aktualių. Perskirstymo LLM naudoja mašininį mokymąsi, kad pagerintų paieškos rezultatų aktualumą, surūšiuodamas juos nuo labiausiai tinkamų. Naudojant Azure AI Search perskirstymas atliekamas automatiškai, naudojant semantinį perskirstytoją. Pavyzdys, kaip veikia perskirstymas naudojant artimiausius kaimynus:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Viso sutelkimas

Paskutinis žingsnis – pridėti mūsų LLM, kad galėtume gauti atsakymus, pagrįstus mūsų duomenimis. Galime jį įgyvendinti taip:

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

## Mūsų programos vertinimas

### Vertinimo metrikos

- Atsakymų kokybė užtikrinant, kad jie skambėtų natūraliai, laisvai ir žmogaus kalbai būdingu stiliumi

- Duomenų pagrįstumas: vertinant, ar atsakymas buvo pateiktas iš pateiktų dokumentų

- Reikšmingumas: vertinant, ar atsakymas atitinka ir yra susijęs su užduotu klausimu

- Sklandumas – ar atsakymas yra gramatiškai prasmingas

## RAG (Retrieval Augmented Generation) ir vektorinių duomenų bazių panaudojimo atvejai

Yra daug įvairių panaudojimo atvejų, kai RAG gali pagerinti jūsų programą, pvz.:

- Klausimų ir atsakymų sistema: pagrindžiant įmonės duomenis pokalbiams, kuriuos darbuotojai gali naudoti užklausoms.

- Rekomendacijų sistemos: kur galite sukurti sistemą, kuri suranda panašiausias vertes, pvz., filmus, restoranus ir kt.

- Pokalbių robotų paslaugos: galite saugoti pokalbių istoriją ir suasmeninti pokalbį pagal vartotojo duomenis.

- Vaizdų paieška, pagrįsta vektorinių įterpimų analize, naudinga atliekant vaizdų atpažinimą ir anomalijų aptikimą.

## Santrauka

Ši pamoka apėmė RAG pagrindus – nuo duomenų įtraukimo į programą iki užklausos apdorojimo ir atsakymo generavimo. Tokie karkasai kaip Semantic Kernel ir LangChain gali padėti organizuoti gavimo srautus. Jei jūsų programa reikalauja agento, kuris pasirinktų, kada gauti informaciją ar kviesti kitus įrankius, tęskite su [Pamoka 17: AI agentų kūrimas](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), kuri naudoja Microsoft Agent Framework ir Microsoft Foundry.

## Užduotis

Tęsdami RAG mokymąsi, galite sukurti:

- Priekinę programos dalį naudodami savo pasirinktą karkasą

- Naudoti karkasą, pvz., LangChain arba Semantic Kernel, ir atkurti savo programą.

Sveikiname įveikus pamoką 👏.

## Mokymasis čia nesibaigia, tęskite kelionę

Baigę šią pamoką, pažiūrėkite mūsų [Generatyvios AI mokymosi kolekciją](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), kad toliau keltumėte savo generatyvios AI žinias!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->