# Paieška papildytas generavimas (RAG) ir vektorinės duomenų bazės

[![Paieška papildytas generavimas (RAG) ir vektorinės duomenų bazės](../../../translated_images/lt/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Paieškos programų pamokoje trumpai sužinojome, kaip integruoti savo duomenis į didžiuosius kalbos modelius (LLM). Šioje pamokoje išsamiau nagrinėsime, kaip susieti duomenis su LLM programa, šio proceso mechaniką ir duomenų saugojimo metodus, įskaitant įterpinius ir tekstą.

> **Vaizdo įrašas netrukus**

## Įvadas

Šioje pamokoje aptarsime:

- RAG įvadą, kas tai yra ir kodėl jis naudojamas dirbtinio intelekto (DI) srityje.

- Suprasime, kas yra vektorinės duomenų bazės, ir sukursime ją savo programai.

- Praktinį pavyzdį, kaip integruoti RAG į programą.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti RAG svarbą nuskaitant ir apdorojant duomenis.

- Sukurti RAG programą ir susieti LLM su savo duomenimis

- Veiksmingai integruoti RAG ir vektorines duomenų bazes LLM programose.

## Mūsų scenarijus: LLM papildymas savais duomenimis

Šioje pamokoje norime įtraukti savo užrašus į švietimo startuolio programą, kad pokalbių robotas galėtų pateikti daugiau informacijos apie įvairius dalykus. Naudodamiesi užrašais, mokiniai galės geriau mokytis ir suprasti įvairias temas, todėl jiems bus lengviau kartotis prieš egzaminus. Scenarijui įgyvendinti naudosime:

- `Azure OpenAI:` – LLM, kurį naudosime pokalbių robotui kurti

- `AI for beginners' lesson on Neural Networks`: tai bus duomenys, su kuriais susiesime LLM

- `Azure AI Search` ir `Azure Cosmos DB:` vektorinę duomenų bazę duomenims saugoti ir paieškos indeksui kurti

Naudotojai galės iš savo užrašų kurti praktinius testus ir kartojimo korteles bei apibendrinti užrašus į glaustas apžvalgas. Pradėkime nuo to, kas yra RAG ir kaip jis veikia:

## Paieška papildytas generavimas (RAG)

LLM pagrindu veikiantis pokalbių robotas apdoroja naudotojų raginimus ir generuoja atsakymus. Jis sukurtas interaktyviam bendravimui su naudotojais įvairiomis temomis. Tačiau jo atsakymai ribojami pateiktu kontekstu ir pradiniais mokymo duomenimis. Pavyzdžiui, GPT-4 žinių riba yra 2021 m. rugsėjis, o tai reiškia, kad jis nežino apie po šio laikotarpio įvykius. Be to, LLM mokymui naudojami duomenys neapima konfidencialios informacijos, pavyzdžiui, asmeninių užrašų ar įmonės gaminio vadovo.

### Kaip veikia RAG (paieška papildytas generavimas)

![piešinys, rodantis, kaip veikia RAG](../../../translated_images/lt/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tarkime, norite įdiegti pokalbių robotą, kuris kuria testus iš jūsų užrašų. Tam reikės prisijungti prie žinių bazės. Čia į pagalbą ateina RAG. RAG veikia taip:

- **Žinių bazė:** prieš nuskaitant dokumentus, juos reikia įkelti ir išankstiniu būdu apdoroti – paprastai dideli dokumentai suskaidomi į mažesnes dalis, paverčiami tekstiniais įterpiniais ir išsaugomi duomenų bazėje.

- **Naudotojo užklausa:** naudotojas užduoda klausimą

- **Informacijos paieška:** kai naudotojas užduoda klausimą, įterpinių modelis iš mūsų žinių bazės nuskaito susijusią informaciją, kuri suteiks papildomo konteksto ir bus įtraukta į raginimą.

- **Papildytas generavimas:** LLM patobulina atsakymą, remdamasis nuskaitytais duomenimis. Taip sugeneruotas atsakymas grindžiamas ne tik iš anksto parengtais mokymo duomenimis, bet ir susijusia informacija iš pridėto konteksto. Nuskaityti duomenys naudojami LLM atsakymams papildyti. Tada LLM pateikia atsakymą į naudotojo klausimą.

![diagrama, rodanti RAG architektūrą](../../../translated_images/lt/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG sujungia informacijos paieškos komponentą su generavimo komponentu: užklausa paverčiama vektoriumi, palyginama su dokumentų indeksu, siekiant rasti susijusius teksto fragmentus, o šie fragmentai pateikiami kaip kontekstas LLM, kuris sugeneruoja atsakymą. Informacijos paieškos komponentas ir generavimo komponentas gali naudoti skirtingus modelius; RAG nereikalauja kodavimo ir dekodavimo transformerių.

Siūlomame straipsnyje [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) aprašomi du RAG įgyvendinimo būdai:

- **_RAG-Sequence_** naudoja nuskaitytus dokumentus, kad numatytų geriausią atsakymą į naudotojo užklausą

- **RAG-Token** naudoja dokumentus kitam žetonui sugeneruoti, tada juos nuskaito ir atsako į naudotojo užklausą

### Kodėl verta naudoti RAG?

- **Informacijos išsamumas:** užtikrina, kad tekstiniai atsakymai būtų atnaujinti ir aktualūs. Todėl, pasitelkus vidinę žinių bazę, pagerinami konkrečios srities užduočių rezultatai.

- Sumažina išgalvotų atsakymų tikimybę, naudodamas žinių bazėje esančius **patikrinamus duomenis** naudotojų užklausų kontekstui pateikti.

- Tai **ekonomiškai efektyvu**, nes kainuoja mažiau nei LLM tikslusis derinimas

## Žinių bazės kūrimas

Mūsų programa pagrįsta asmeniniais duomenimis, t. y. AI for Beginners mokymo programos neuroninių tinklų pamoka.

### Vektorinės duomenų bazės

Vektorinė duomenų bazė, skirtingai nuo tradicinių duomenų bazių, yra specializuota duomenų bazė, skirta įterptiniams vektoriams saugoti, tvarkyti ir ieškoti. Joje saugomos dokumentų skaitinės išraiškos. Paversti duomenis skaitiniais įterpiniais lengviau mūsų DI sistemai juos suprasti ir apdoroti.

Kadangi LLM gali apdoroti tik ribotą įvesties žetonų skaičių, prieš kurdami įterpinius dokumentus suskaidome į dalis. Jei dirbate su dideliais dokumentais ar ilgais tekstais, galite juos suskaidyti pagal numatomas užklausas. Dalinti galima sakinių ar pastraipų lygmeniu. Kadangi skaidant fragmentų reikšmė išvedama atsižvelgiant į aplinkinius žodžius, prie fragmento galima pridėti papildomo konteksto, pavyzdžiui, dokumento pavadinimą arba prieš fragmentą ar po jo esantį tekstą. Duomenis galite suskaidyti taip:

Tarp populiarių vektorinių duomenų bazių yra Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ir DeepLake. Azure Cosmos DB modelį galite sukurti naudodami Azure CLI ir šią komandą:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Nuo teksto iki įterpinių

Prieš išsaugodami duomenis, turėsime juos paversti vektoriniais įterpiniais. Jei dirbate su dideliais dokumentais ar ilgais tekstais, galite juos suskaidyti į dalis pagal numatomas užklausas. Dalinti galima sakinių ar pastraipų lygmeniu. Kadangi skaidant fragmentų reikšmė išvedama atsižvelgiant į aplinkinius žodžius, prie fragmento galima pridėti papildomo konteksto, pavyzdžiui, dokumento pavadinimą arba prieš fragmentą ar po jo esantį tekstą. Duomenis galite suskaidyti taip:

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

Suskaidę tekstą, galime jį paversti įterpiniais naudodami skirtingus įterpinių modelius. Galima naudoti tokius modelius kaip word2vec, OpenAI ada-002, Azure Computer Vision ir daugelį kitų. Modelį reikėtų rinktis atsižvelgiant į naudojamas kalbas, koduojamo turinio tipą (tekstą / vaizdus / garsą), įvesties dydį, kurį jis gali užkoduoti, ir išvesties įterpinio ilgį.

Pavyzdžiui, štai kaip atrodo tekstas, paverstas įterpiniu naudojant OpenAI `text-embedding-ada-002` modelį:
![žodžio „katė“ įterpinys](../../../translated_images/lt/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Informacijos paieška ir vektorinė paieška

Kai naudotojas užduoda klausimą, informacijos paieškos komponentas, naudodamas užklausų kodavimo priemonę, paverčia jį vektoriumi, tada dokumentų paieškos indekse ieško su įvestimi susijusių vektorių. Baigęs šį veiksmą, jis įvesties vektorių ir dokumentų vektorius paverčia tekstu ir perduoda jį LLM.

### Informacijos paieška

Informacijos paieška vykdoma tada, kai sistema bando greitai rasti indekse esančius dokumentus, atitinkančius paieškos kriterijus. Paieškos komponento tikslas – rasti dokumentus, kurie suteiks kontekstą ir susies LLM su jūsų duomenimis.

Duomenų bazėje galima atlikti paiešką keliais būdais, pavyzdžiui:

- **Paieška pagal raktažodžius** – naudojama teksto paieškai

- **Vektorinė paieška** – naudojant įterpinių modelius dokumentai iš teksto paverčiami vektorinėmis išraiškomis, todėl galima atlikti **semantinę paiešką**, pagrįstą žodžių reikšme. Informacijos ieškoma užklausiant dokumentų, kurių vektorinės išraiškos yra artimiausios naudotojo klausimui.

- **Mišri paieška** – paieškos pagal raktažodžius ir vektorinės paieškos derinys.

Informacijos paieškos iššūkis kyla tada, kai duomenų bazėje nėra į užklausą panašaus atsakymo. Tokiu atveju sistema pateikia geriausią rastą informaciją, tačiau galima taikyti tokias priemones kaip maksimaliojo aktualumo atstumo nustatymas arba mišri paieška, jungianti paiešką pagal raktažodžius ir vektorinę paiešką. Šioje pamokoje naudosime mišrią paiešką – vektorinės paieškos ir paieškos pagal raktažodžius derinį. Duomenis saugosime duomenų kadre, kurio stulpeliuose bus fragmentai ir jų įterpiniai.

### Vektorių panašumas

Paieškos komponentas žinių bazėje ieškos artimų įterpinių – artimiausių kaimynų, nes jie atitinka panašius tekstus. Šiame scenarijuje, kai naudotojas pateikia užklausą, ji pirmiausia paverčiama įterpiniu, o tada palyginama su panašiais įterpiniais. Dažniausiai vektorių panašumui palyginti naudojamas kosinusinis panašumas, grindžiamas kampu tarp dviejų vektorių.

Panašumui matuoti galima naudoti ir kitus rodiklius, įskaitant Euklido atstumą – tiesiosios atkarpos ilgį tarp vektorių galinių taškų, ir skaliarinę sandaugą, kuri matuoja dviejų vektorių atitinkamų elementų sandaugų sumą.

### Paieškos indeksas

Prieš pradėdami ieškoti, turėsime sukurti žinių bazės paieškos indeksą. Indekse bus saugomi įterpiniai, ir net didelėje duomenų bazėje bus galima greitai rasti panašiausius fragmentus. Indeksą galime sukurti vietoje naudodami:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Perreitingavimas

Pateikus užklausą duomenų bazei, gali reikėti surikiuoti rezultatus pagal aktualumą. Perreitingavimo LLM naudoja mašininį mokymąsi, kad pagerintų paieškos rezultatų aktualumą ir surikiuotų juos nuo aktualiausių. Naudojant Azure AI Search, perreitingavimas atliekamas automatiškai, pasitelkiant semantinį perreitingavimo modelį. Štai pavyzdys, kaip veikia perreitingavimas naudojant artimiausius kaimynus:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Pasirenkama užduotis: atmesti klausimus, į kuriuos nėra atsakymą pagrindžiančių ištraukų

Aukščiau pateiktame indekse pagal numatytuosius nustatymus naudojamas Euklido atstumas: **mažesnis atstumas yra geresnis**. `kneighbors` vis tiek pateikia artimiausias ištraukas, net jei nė viena neatsako į klausimą. Prieš naudodami šias ištraukas pabandykite nustatyti maksimalų atstumą:

1. Sudarykite pažymėtą kalibravimo rinkinį iš kelių klausimų, į kuriuos atsakoma pamokos duomenyse, pavyzdžiui, „Kokio tipo klasifikaciją atlieka perceptronas?“ ir „Kokios neuroninių tinklų sistemos aptariamos?“, taip pat iš kelių klausimų, į kuriuos atsakymų tyčia nepateikta, pavyzdžiui, „Kokia yra Japonijos sostinė?“ ir „Kaip iškepti raugintos tešlos duoną?“ Patikrinkite šaltinio ištraukas, kad patvirtintumėte žymas.
2. Paverskite kiekvieną klausimą įterpiniu naudodami `create_embeddings`, užklauskite `nbrs.kneighbors([query_vector])` ir užrašykite artimiausią atstumą (`distances[0][0]`) kartu su žyma. Palyginkite atstumus ir pasirinkite maksimalią reikšmę iš šių pažymėtų pavyzdžių; reikšmės gali persidengti, todėl įvertinkite ir atmestus atsakymus turinčius klausimus, ir priimtus klausimus, į kuriuos atsakymų nėra.
3. Patikrinkite pasirinktą maksimalią reikšmę su atskirais klausimais, į kuriuos atsakymų yra ir nėra, tačiau kurie nebuvo naudojami kalibravimui. Peržiūrėkite gautas ištraukas ir palyginkite sprendimus su žymomis. Jei rezultatai prasti, peržiūrėkite kalibravimo rinkinį ir iš naujo įvertinkite naujus, anksčiau nenaudotus klausimus.
4. Kaip pokalbių roboto toliau pateiktą plėtinį susiekite kiekvieną grąžintą atstumą su jo indeksu ir įtraukite tik tuos fragmentus, kurių atstumas yra **mažesnis arba lygus** jūsų maksimaliai reikšmei. Jei nė vienas fragmentas šios sąlygos neatitinka, prieš kreipdamiesi į modelį pateikite tokį pranešimą kaip „Pateiktuose dokumentuose nepakanka įrodymų, kad būtų galima atsakyti į šį klausimą.“ Kitu atveju kaip kontekstą naudokite tik sąlygą atitinkančius fragmentus.

Atstumas yra euristinis rodiklis, o ne įrodymas, kad ištraukoje atsakoma į klausimą. Jei pasikeičia korpusas arba įterpiniai, iš naujo kalibruokite maksimalią reikšmę; nenaudokite slenksčio, nustatyto pagal kitą atstumo ar panašumo rodiklį.

## Viską sujungiame

Paskutinis žingsnis – įtraukti LLM, kad galėtume gauti mūsų duomenimis pagrįstus atsakymus. Tai galime įgyvendinti taip:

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

## Programos vertinimas

### Vertinimo rodikliai

- Pateikiamų atsakymų kokybė – ar jie skamba natūraliai, sklandžiai ir žmogiškai

- Duomenų pagrįstumas: vertinama, ar atsakymas pagrįstas pateiktais dokumentais

- Aktualumas: vertinama, ar atsakymas atitinka užduotą klausimą ir yra su juo susijęs

- Sklandumas – ar atsakymas gramatiškai taisyklingas

## RAG (paieška papildyto generavimo) ir vektorinių duomenų bazių naudojimo atvejai

RAG gali pagerinti jūsų programą daugeliu atvejų, pavyzdžiui:

- Klausimai ir atsakymai: įmonės duomenų susiejimas su pokalbių sistema, kuria darbuotojai gali naudotis užduodami klausimus.

- Rekomendavimo sistemos: galima sukurti sistemą, kuri parenka panašiausias vertes, pvz., filmus, restoranus ir daugelį kitų dalykų.

- Pokalbių robotų paslaugos: galima saugoti pokalbių istoriją ir pritaikyti pokalbį pagal naudotojo duomenis.

- Vaizdų paieška pagal vektorinius įterpinius – naudinga atpažįstant vaizdus ir aptinkant anomalijas.

## Santrauka

Šioje pamokoje aptarėme RAG pagrindus – nuo duomenų įtraukimo į programą iki užklausos apdorojimo ir atsakymo generavimo. Tokios sistemos kaip Semantic Kernel ir LangChain gali padėti organizuoti informacijos paieškos konvejerius. Jei jūsų programai reikia agento, kuris nuspręstų, kada ieškoti informacijos arba iškviesti kitus įrankius, tęskite mokymąsi pamokoje [17 pamoka: DI agentų kūrimas](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), kurioje naudojami Microsoft Agent Framework ir Microsoft Foundry.

## Užduotis

Norėdami toliau mokytis apie paieška papildytą generavimą (RAG), galite sukurti:

- Sukurkite programos priekinę dalį naudodami pasirinktą sistemą

- Pasirinkite sistemą – LangChain arba Semantic Kernel – ir atkurkite savo programą.

Sveikiname baigus pamoką 👏.

## Mokymasis čia nesibaigia – tęskite kelionę

Baigę šią pamoką, apsilankykite mūsų [generatyvinio DI mokymosi rinkinyje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite generatyvinio DI žinias!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->