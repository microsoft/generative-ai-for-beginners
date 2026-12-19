# Generavimas papildant paieška (RAG) ir vektorinės duomenų bazės

[![Generavimas papildant paieška (RAG) ir vektorinės duomenų bazės](../../../translated_images/lt/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Paieškos programų pamokoje trumpai sužinojome, kaip į didžiuosius kalbos modelius įtraukti savo duomenis (DKM). Šioje pamokoje išsamiau aptarsime, kaip susieti duomenis su DKM programa, kaip vyksta šis procesas ir kokie duomenų saugojimo būdai naudojami, įskaitant įterpinius ir tekstą.

> **Vaizdo įrašas bus pateiktas netrukus**

## Įvadas

Šioje pamokoje aptarsime:

- RAG įvadą: kas tai yra ir kodėl jis naudojamas dirbtinio intelekto srityje (dirbtinio intelekto).

- Kas yra vektorinės duomenų bazės ir kaip tokią sukurti mūsų programai.

- Praktinį pavyzdį, kaip integruoti RAG į programą.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti RAG svarbą gaunant ir apdorojant duomenis.

- Sukurti RAG programą ir susieti DKM su savo duomenimis

- Efektyviai integruoti RAG ir vektorines duomenų bazes į DKM programas.

## Mūsų scenarijus: kaip papildyti DKM savais duomenimis

Šioje pamokoje norime įtraukti savo užrašus į švietimo startuolio programą, kad pokalbių robotas turėtų daugiau informacijos įvairiomis temomis. Naudodamiesi turimais užrašais, besimokantieji galės geriau mokytis ir suprasti įvairias temas, todėl bus lengviau ruoštis egzaminams. Šiam scenarijui įgyvendinti naudosime:

- `Azure OpenAI:` DKM, kurį naudosime pokalbių robotui kurti

- `AI for beginners' lesson on Neural Networks`: tai bus duomenys, kuriais susiesime DKM

- `Azure AI Search` ir `Azure Cosmos DB:` vektorinę duomenų bazę, kurioje saugosime duomenis ir kursime paieškos indeksą

Naudotojai galės iš savo užrašų kurti praktinius testus ir kartojimo korteles bei glaustai apibendrinti užrašų turinį. Pradėkime nuo to, kas yra RAG ir kaip jis veikia:

## Generavimas papildant paieška (RAG)

DKM pagrindu veikiantis pokalbių robotas apdoroja naudotojų užklausas ir generuoja atsakymus. Jis sukurtas interaktyviam bendravimui su naudotojais įvairiomis temomis. Tačiau jo atsakymus riboja pateiktas kontekstas ir pagrindiniai mokymo duomenys. Pavyzdžiui, GPT-4 žinių riba yra 2021 m. rugsėjis, todėl modelis nežino apie vėliau įvykusius įvykius. Be to, DKM mokyti naudojami duomenys neapima konfidencialios informacijos, pavyzdžiui, asmeninių užrašų ar įmonės produktų vadovo.

### Kaip veikia (generavimas papildant paieška) sistemos

![brėžinys, rodantis, kaip veikia generavimas papildant paieška](../../../translated_images/lt/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Tarkime, norite įdiegti pokalbių robotą, kuris iš jūsų užrašų kuria testus. Tam reikės ryšio su žinių baze. Čia į pagalbą ateina RAG. RAG veikia taip:

- **Žinių bazė:** Prieš gaunant informaciją, šiuos dokumentus reikia įkelti ir iš anksto apdoroti: paprastai dideli dokumentai suskaidomi į mažesnes dalis, jos paverčiamos tekstiniais įterpiniais ir išsaugomos duomenų bazėje.

- **Naudotojo užklausa:** naudotojas užduoda klausimą

- **Informacijos gavimas:** Kai naudotojas užduoda klausimą, įterpinių modelis iš mūsų žinių bazės gauna aktualią informaciją, kuri suteikia daugiau konteksto ir įtraukiama į užklausą.

- **Papildytas generavimas:** DKM patobulina savo atsakymą, remdamasis gautais duomenimis. Taip generuojamas atsakymas grindžiamas ne tik iš anksto išmoktais duomenimis, bet ir aktualia papildomo konteksto informacija. Gauti duomenys papildo DKM atsakymus. Tada DKM atsako į naudotojo klausimą.

![Diagrama, rodanti RAG architektūrą](../../../translated_images/lt/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG sujungia informacijos gavimo komponentą su generavimo komponentu: užklausa paverčiama vektoriumi, kuris palyginamas su dokumentų indeksu, ieškant aktualių teksto dalių. Šios dalys pateikiamos DKM kaip kontekstas, pagal kurį jis generuoja atsakymą. Informacijos gavimo ir generavimo komponentai gali naudoti skirtingus modelius; RAG nereikalauja koduotuvo ir dekoduotuvo transformerių.

Siūlomame straipsnyje aprašomi du RAG diegimo būdai: [Generavimas papildant paieška žinioms imliose NLP (natūraliosios kalbos apdorojimo programinės įrangos) užduotims](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) yra:

- **_RAG seka_** naudojant gautus dokumentus geriausiam įmanomam atsakymui į naudotojo užklausą numatyti

- **RAG žetonas** naudojant dokumentus kitam žetonui generuoti, o tada juos gaunant, kad būtų atsakyta į naudotojo užklausą

### Kodėl verta naudoti RAG? 

- **Informacijos gausa:** užtikrina, kad tekstiniai atsakymai būtų aktualūs ir naujausi. Todėl prieiga prie vidinės žinių bazės pagerina konkrečios srities užduočių atlikimą.

- Mažina išgalvotos informacijos pateikimą, naudodamas **patikrinamus duomenis** žinių bazėje, kad naudotojų užklausoms būtų pateiktas kontekstas.

- Tai **ekonomiškai efektyvu** nes tai kainuoja mažiau nei DKM tikslinimas

## Žinių bazės kūrimas

Mūsų programa paremta asmeniniais duomenimis, t. y. Neural Network pamoka iš AI for Beginners mokymo programos.

### Vektorinės duomenų bazės

Kitaip nei tradicinės duomenų bazės, vektorinė duomenų bazė yra specializuota duomenų bazė, skirta vektorių įterpiniams saugoti, tvarkyti ir ieškoti. Joje saugomos skaitinės dokumentų reprezentacijos. Paverčiant duomenis skaitiniais įterpiniais mūsų DI sistemai lengviau juos suprasti ir apdoroti.

Kadangi DKM turi įvesties žetonų skaičiaus apribojimą, prieš kurdami įterpinius dokumentus suskaidome į dalis. Kai naudotojas užduoda klausimą, pagal į jį panašiausius įterpinius nustatomos aktualios teksto dalys, kurios grąžinamos kartu su užklausa. Skaidant į dalis taip pat sumažinamas DKM perduodamų žetonų skaičius, todėl gali sumažėti išlaidos.

Tarp populiarių vektorinių duomenų bazių yra Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ir DeepLake. Azure Cosmos DB modelį galite sukurti naudodami Azure CLI ir šią komandą:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Nuo teksto iki įterpinių

Prieš išsaugodami duomenis duomenų bazėje, turėsime juos paversti vektoriniais įterpiniais. Jei dirbate su dideliais dokumentais ar ilgais tekstais, galite juos suskaidyti į dalis pagal numatomas užklausas. Skaidyti galima sakinių arba pastraipų lygmeniu. Kadangi skaidant į dalis atsižvelgiama į aplinkinius žodžius, galite pateikti papildomo konteksto, pavyzdžiui, pridėti dokumento pavadinimą arba įtraukti teksto prieš dalį ar po jos. Duomenis galite skaidyti taip:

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

Suskaidę tekstą į dalis, galime jį paversti įterpiniais naudodami įvairius įterpinių modelius. Galite naudoti, pavyzdžiui, word2vec, OpenAI ada-002, Azure Computer Vision ir daugelį kitų modelių. Modelio pasirinkimas priklauso nuo naudojamų kalbų, koduojamo turinio tipo (teksto/vaizdų/garso), galimos koduoti įvesties dydžio ir įterpinio išvesties ilgio.

Teksto įterpinio, sukurto naudojant OpenAI `text-embedding-ada-002` modelį, pavyzdys:
![žodžio cat įterpinys](../../../translated_images/lt/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Informacijos gavimas ir vektorinė paieška

Kai naudotojas užduoda klausimą, informacijos gavimo komponentas užklausos koduotuvu paverčia jį vektoriumi, tada mūsų dokumentų paieškos indekse ieško su įvestimi susijusių dokumentų vektorių. Tai atlikęs, jis paverčia įvesties vektorių ir dokumentų vektorius tekstu ir perduoda juos DKM.

### Informacijos gavimas

Informacija gaunama, kai sistema bando greitai rasti indekse paieškos kriterijus atitinkančius dokumentus. Informacijos gavimo komponento tikslas – rasti dokumentus, kurie suteiks kontekstą ir susies DKM su jūsų duomenimis.

Mūsų duomenų bazėje galima ieškoti keliais būdais, pavyzdžiui:

- **Paieška pagal raktažodžius** – naudojama tekstinei paieškai

- **Vektorinė paieška** – dokumentai iš teksto paverčiami vektorinėmis reprezentacijomis naudojant įterpinių modelius, todėl galima atlikti **semantinę paiešką** pagal žodžių reikšmę. Informacija gaunama ieškant dokumentų, kurių vektorinės reprezentacijos yra artimiausios naudotojo klausimui.

- **Mišri paieška** – raktažodžių ir vektorinės paieškos derinys.

Informacijos gavimo iššūkis kyla tada, kai duomenų bazėje nėra į užklausą panašaus atsakymo. Tokiu atveju sistema pateikia geriausią rastą informaciją. Tačiau galite nustatyti didžiausią aktualumo atstumą arba naudoti mišrią paiešką, derinančią paiešką pagal raktažodžius ir vektorinę paiešką. Šioje pamokoje naudosime mišrią paiešką, derinančią vektorinę paiešką ir paiešką pagal raktažodžius. Duomenis saugosime duomenų lentelėje, kurios stulpeliuose bus dalys ir jų įterpiniai.

### Vektorių panašumas

Informacijos gavimo komponentas ieškos žinių bazėje artimų įterpinių – artimiausių kaimynų, nes jie atitinka panašius tekstus. Šiame scenarijuje naudotojui pateikus užklausą, ji pirmiausia paverčiama įterpiniu, o tada palyginama su panašiais įterpiniais. Dažniausiai vektorių panašumas matuojamas kosinuso panašumu, kuris apskaičiuojamas pagal kampą tarp dviejų vektorių.

Panašumą taip pat galima matuoti Euklido atstumu – tiesės atkarpa tarp vektorių galų – ir skaliarine sandauga, kuri apskaičiuojama sudedant dviejų vektorių atitinkamų elementų sandaugas.

### Paieškos indeksas

Prieš atlikdami paiešką, turėsime sukurti savo žinių bazės paieškos indeksą. Indekse bus saugomi įterpiniai, todėl net ir didelėje duomenų bazėje bus galima greitai rasti panašiausias dalis. Indeksą galime sukurti vietoje naudodami:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Rezultatų pertvarkymas pagal reitingą

Atlikus užklausą duomenų bazei, gali reikėti surikiuoti rezultatus nuo aktualiausių. Rezultatų pertvarkymo pagal reitingą DKM naudoja mašininį mokymąsi, kad pagerintų paieškos rezultatų aktualumą ir surikiuotų juos nuo aktualiausių. Azure AI Search šį pertvarkymą pagal reitingą atlieka automatiškai, naudodama semantinį reitinguotoją. Štai kaip veikia pertvarkymas pagal reitingą, naudojant artimiausius kaimynus:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Pasirenkama užduotis: atmesti klausimus, kuriems nėra pagrindžiančių ištraukų

Aukščiau pateiktame indekse naudojamas numatytasis Euklido atstumas: **mažesnis atstumas yra geriau**. `kneighbors` vis tiek grąžinamos artimiausios ištraukos, net jei nė viena neatsako į klausimą. Prieš naudodami šias ištraukas, pabandykite nustatyti didžiausią leistiną atstumą:

1. Sukurkite pažymėtą kalibravimo rinkinį, kuriame būtų keli klausimai, į kuriuos atsako pamokos duomenys, pavyzdžiui, „Kokio tipo klasifikaciją atlieka perceptronas?“ ir „Kokios neuroninių tinklų sistemos aptariamos?“, bei keli klausimai, į kuriuos duomenyse atsakymo tyčia nėra, pavyzdžiui, „Kokia Japonijos sostinė?“ ir „Kaip išsikepti raugo duoną?“ Patikrinkite šaltinio ištraukas ir įsitikinkite, kad žymos teisingos.
2. Kiekvieną klausimą paverskite įterpiniu naudodami `create_embeddings`, užklausą `nbrs.kneighbors([query_vector])`ir užrašykite artimiausią atstumą (`distances[0][0]`) bei atitinkamą žymą. Palyginkite atstumus ir pagal šiuos pažymėtus pavyzdžius pasirinkite didžiausią leistiną atstumą; reikšmės gali persidengti, todėl atsižvelkite ir į palaikomus klausimus, kurie buvo atmesti, ir į nepalaikomus klausimus, kurie buvo priimti.
3. Pasirinktą didžiausią atstumą išbandykite su atskirais, kalibravimui nenaudotais palaikomais ir nepalaikomais klausimais. Peržiūrėkite gautas ištraukas ir palyginkite sprendimus su žymomis. Jei rezultatai prasti, peržiūrėkite kalibravimo rinkinį ir iš naujo įvertinkite sistemą su naujais, anksčiau nenaudotais klausimais.
4. Kaip patobulinimą toliau pateiktam pokalbių robotui, susiekite kiekvieną grąžintą atstumą su jo indeksu ir įtraukite tik tas dalis, kurių atstumas yra **mažesnis arba lygus** jūsų nustatytam didžiausiam atstumui. Jei šios sąlygos neatitinka nė viena dalis, prieš kreipdamiesi į modelį pateikite tokį pranešimą: „Pateiktuose dokumentuose nepakanka įrodymų atsakyti į šį klausimą.“ Kitu atveju kaip kontekstą naudokite tik sąlygą atitinkančias dalis.

Atstumas yra euristinė reikšmė, o ne įrodymas, kad ištrauka atsako į klausimą. Jei pasikeičia duomenų rinkinys arba įterpiniai, iš naujo sukalibruokite didžiausią atstumą; nenaudokite slenkstinės reikšmės, nustatytos pagal kitą atstumo ar panašumo metriką.

## Viską sujungiame

Paskutinis žingsnis – įtraukti DKM, kad gautume mūsų duomenimis pagrįstus atsakymus. Tai galime įgyvendinti taip:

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

## Mūsų programos vertinimas

### Vertinimo metrikos

- Pateiktų atsakymų kokybė: įvertinama, ar jie skamba natūraliai, sklandžiai ir žmogiškai

- Duomenų pagrįstumas: įvertinama, ar atsakymas paremtas pateiktais dokumentais

- Aktualumas: įvertinama, ar atsakymas atitinka užduotą klausimą ir yra su juo susijęs

- Sklandumas – ar atsakymas gramatiškai taisyklingas

## RAG naudojimo atvejai (Generavimas papildant paieška) ir vektorinės duomenų bazės

RAG gali pagerinti jūsų programą įvairiais atvejais, pavyzdžiui:

- Klausimai ir atsakymai: įmonės duomenys susiejami su pokalbių sistema, kuria darbuotojai gali naudotis užduodami klausimus.

- Rekomendavimo sistemos: galima sukurti sistemą, kuri parenka panašiausias reikšmes, pavyzdžiui, filmus, restoranus ir daug kitų dalykų.

- Pokalbių robotų paslaugos: galite saugoti pokalbių istoriją ir suasmeninti pokalbį pagal naudotojo duomenis.

- Vaizdų paieška pagal vektorinius įterpinius, naudinga atpažįstant vaizdus ir aptinkant anomalijas.

## Santrauka

Šioje pamokoje aptarėme RAG pagrindus: nuo duomenų įtraukimo į programą iki užklausos apdorojimo ir atsakymo generavimo. Tokios sistemos kaip Semantic Kernel ir LangChain gali padėti tvarkyti informacijos gavimo procesus. Jei jūsų programai reikia agento, kuris nuspręstų, kada gauti informaciją ar iškviesti kitus įrankius, tęskite nuo [17 pamokos: DI agentų kūrimas](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), kurioje naudojami Microsoft Agent Framework ir Microsoft Foundry.

## Užduotis

Norėdami toliau mokytis apie generavimą papildant paieška (RAG) galite sukurti:

- Sukurkite programos sąsają naudodami pasirinktą sistemą

- Pasirinkite LangChain arba Semantic Kernel ir atkurkite savo programą naudodami šią sistemą.

Sveikiname baigus pamoką 👏.

## Mokymasis čia nesibaigia – tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite žinias apie generatyvinį DI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->