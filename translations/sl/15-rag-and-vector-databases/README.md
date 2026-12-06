# Retrieval Augmented Generation (RAG) in vektorske podatkovne zbirke

[![Retrieval Augmented Generation (RAG) in vektorske podatkovne zbirke](../../../translated_images/sl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekciji o iskalnih aplikacijah smo na kratko spoznali, kako lastne podatke vključiti v velike jezikovne modele (LLM). V tej lekciji bomo podrobneje obravnavali pojme, povezane z utemeljevanjem vaše aplikacije LLM na vaših podatkih, mehaniko postopka ter načine shranjevanja podatkov, vključno z vdelavami in besedilom.

> **Videoposnetek bo kmalu na voljo**

## Uvod

V tej lekciji bomo obravnavali:

- Uvod v RAG, kaj je in zakaj se uporablja v umetni inteligenci (UI).

- Razumevanje vektorskih podatkovnih zbirk in ustvarjanje ene za našo aplikacijo.

- Praktičen primer vključevanja RAG v aplikacijo.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Pojasniti pomen RAG pri pridobivanju in obdelavi podatkov.

- Nastaviti aplikacijo RAG in utemeljiti LLM na svojih podatkih

- Učinkovito vključiti RAG in vektorske podatkovne zbirke v aplikacije LLM.

## Naš scenarij: izboljšanje naših LLM z lastnimi podatki

V tej lekciji želimo v zagonsko izobraževalno podjetje dodati lastne zapiske, da bo klepetalnik lahko pridobil več informacij o različnih predmetih. Z uporabo naših zapiskov se bodo učenci lahko bolje učili in razumeli različne teme, zato se bodo lažje pripravili na izpite. Za pripravo našega scenarija bomo uporabili:

- `Azure OpenAI:`, LLM, ki ga bomo uporabili za ustvarjanje klepetalnika

- `AI for beginners' lesson on Neural Networks`: to bodo podatki, na katerih bomo utemeljili naš LLM

- `Azure AI Search` in `Azure Cosmos DB:`, vektorsko podatkovno zbirko za shranjevanje naših podatkov in ustvarjanje iskalnega indeksa

Uporabniki bodo lahko iz svojih zapiskov ustvarjali kvize za vajo in kartice za ponavljanje ter jih povzeli v kratke preglede. Za začetek si poglejmo, kaj je RAG in kako deluje:

## Retrieval Augmented Generation (RAG)

Klepetalnik, ki ga poganja LLM, obdeluje uporabniške pozive in ustvarja odgovore. Zasnovan je za interaktivnost in sodelovanje z uporabniki pri številnih temah. Vendar so njegovi odgovori omejeni na podani kontekst in podatke, uporabljene pri njegovem temeljnem učenju. GPT-4 na primer kot skrajni datum svojega znanja navaja september 2021, kar pomeni, da ne pozna dogodkov po tem obdobju. Poleg tega podatki, uporabljeni za učenje LLM-jev, ne vključujejo zaupnih informacij, kot so osebni zapiski ali priročnik za izdelke podjetja.

### Kako delujejo RAG-i (Retrieval Augmented Generation)

![risba, ki prikazuje delovanje RAG-ov](../../../translated_images/sl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Recimo, da želite uvesti klepetalnik, ki ustvarja kvize iz vaših zapiskov. Za to boste potrebovali povezavo z zbirko znanja. Tu priskoči na pomoč RAG. RAG-i delujejo takole:

- **Zbirka znanja:** Pred pridobivanjem je treba te dokumente vnesti in predhodno obdelati; običajno se veliki dokumenti razdelijo na manjše odseke, pretvorijo v besedilne vdelave in shranijo v podatkovno zbirko.

- **Uporabniška poizvedba:** uporabnik zastavi vprašanje

- **Pridobivanje:** Ko uporabnik zastavi vprašanje, model za vdelave iz naše zbirke znanja pridobi ustrezne informacije, da zagotovi dodaten kontekst, ki bo vključen v poziv.

- **Razširjeno generiranje:** LLM izboljša svoj odgovor na podlagi pridobljenih podatkov. Tako ustvarjeni odgovor ne temelji samo na vnaprej naučenih podatkih, temveč tudi na ustreznih informacijah iz dodanega konteksta. Pridobljeni podatki se uporabijo za razširitev odgovorov LLM-ja. LLM nato odgovori na uporabnikovo vprašanje.

![Diagram, ki prikazuje arhitekturo RAG](../../../translated_images/sl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG združuje iskalnik in generator: poizvedba se pretvori v vektor, primerja z indeksom dokumentov za iskanje ustreznih besedilnih odsekov, ti odseki pa se posredujejo kot kontekst LLM-ju, ki ustvari odgovor. Iskalnik in generator lahko uporabljata različna modela; RAG ne zahteva transformatorja vrste kodirnik-dekodirnik.

Dva pristopa k izvajanju RAG-a, opisana v predlaganem članku: [Retrieval-Augmented Generation for Knowledge intensive NLP (naloge obdelave naravnega jezika) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst), sta:

- **_RAG-Sequence_** za napoved najboljšega možnega odgovora na uporabniško poizvedbo z uporabo pridobljenih dokumentov

- **RAG-Token** za ustvarjanje naslednjega žetona z uporabo dokumentov, nato pa za pridobivanje teh dokumentov pri odgovarjanju na uporabniško poizvedbo

### Zakaj bi uporabljali RAG-e?

- **Bogastvo informacij:** zagotavlja, da so besedilni odgovori posodobljeni in aktualni. Tako izboljša učinkovitost pri specifičnih nalogah na določenem področju z dostopom do interne zbirke znanja.

- Z uporabo **preverljivih podatkov** v zbirki znanja za zagotavljanje konteksta uporabniškim poizvedbam zmanjšuje izmišljanje dejstev.

- Je **stroškovno učinkovit**, saj je ekonomičnejši od dodatnega učenja LLM-ja

## Ustvarjanje zbirke znanja

Naša aplikacija temelji na naših osebnih podatkih, tj. lekciji o nevronskih mrežah iz učnega načrta AI for Beginners.

### Vektorske podatkovne zbirke

Vektorska podatkovna zbirka je za razliko od tradicionalnih podatkovnih zbirk specializirana zbirka, zasnovana za shranjevanje, upravljanje in iskanje vdelanih vektorjev. Shranjuje številske predstavitve dokumentov. Pretvorba podatkov v številske vdelave našemu sistemu UI olajša razumevanje in obdelavo podatkov.

Ker je število vhodnih žetonov za LLM-je omejeno, dokumente pred vdelavo razdelimo na odseke. Če delate z velikimi dokumenti ali dolgimi besedili, jih lahko razdelite glede na pričakovane poizvedbe. Odseke lahko ustvarite na ravni stavkov ali odstavkov. Ker se pomen odseka določa tudi na podlagi okoliških besed, mu lahko dodate dodaten kontekst, na primer naslov dokumenta ali nekaj besedila pred odsekom ali za njim. Podatke lahko razdelite takole:

Med priljubljene vektorske podatkovne zbirke sodijo Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant in DeepLake. Model Azure Cosmos DB lahko ustvarite z Azure CLI z naslednjim ukazom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od besedila do vdelav

Preden shranimo podatke, jih moramo pretvoriti v vektorske vdelave. Če delate z velikimi dokumenti ali dolgimi besedili, jih lahko razdelite na odseke glede na poizvedbe, ki jih pričakujete. Odseke lahko ustvarite na ravni stavkov ali odstavkov. Ker se pomen odseka določa na podlagi okoliških besed, mu lahko dodate dodaten kontekst, na primer naslov dokumenta ali nekaj besedila pred odsekom ali za njim. Podatke lahko razdelite takole:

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

Ko besedilo razdelimo na odseke, ga lahko vdelamo z različnimi modeli za vdelave. Uporabite lahko na primer word2vec, OpenAI-jev ada-002, Azure Computer Vision in številne druge. Izbira modela je odvisna od jezikov, ki jih uporabljate, vrste kodirane vsebine (besedilo/slike/zvok), velikosti vhodnih podatkov, ki jih lahko kodira, in dolžine izhoda vdelave.

Primer vdelanega besedila z uporabo modela OpenAI `text-embedding-ada-002`:
![vdelava besede cat](../../../translated_images/sl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pridobivanje in vektorsko iskanje

Ko uporabnik zastavi vprašanje, iskalnik z uporabo kodirnika poizvedb pretvori vprašanje v vektor, nato pa v našem iskalnem indeksu dokumentov poišče ustrezne vektorje, povezane z vhodnimi podatki. Ko je to končano, vhodni vektor in vektorje dokumentov pretvori v besedilo ter jih posreduje LLM-ju.

### Pridobivanje

Do pridobivanja pride, ko sistem poskuša hitro poiskati dokumente v indeksu, ki ustrezajo iskalnim kriterijem. Cilj iskalnika je pridobiti dokumente, ki bodo uporabljeni za zagotavljanje konteksta in utemeljevanje LLM-ja na vaših podatkih.

V naši podatkovni zbirki lahko iščemo na več načinov, na primer:

- **Iskanje po ključnih besedah** - uporablja se za iskanje besedila

- **Vektorsko iskanje** - dokumente pretvori iz besedila v vektorske predstavitve z uporabo modelov za vdelave, kar omogoča **semantično iskanje** na podlagi pomena besed. Iskanje poteka tako, da poizvedujemo po dokumentih, katerih vektorske predstavitve so najbližje uporabnikovemu vprašanju.

- **Hibridno iskanje** - kombinacija iskanja po ključnih besedah in vektorskega iskanja.

Pri pridobivanju nastane težava, če v podatkovni zbirki ni odgovora, podobnega poizvedbi. Sistem bo takrat vrnil najboljše informacije, ki jih lahko najde. Uporabite pa lahko pristope, kot je določitev največje razdalje za ustreznost, ali hibridno iskanje, ki združuje iskanje po ključnih besedah in vektorsko iskanje. V tej lekciji bomo uporabili hibridno iskanje, ki združuje vektorsko iskanje in iskanje po ključnih besedah. Podatke bomo shranili v podatkovni okvir s stolpci, ki vsebujejo odseke in vdelave.

### Vektorska podobnost

Iskalnik bo v zbirki znanja poiskal vdelave, ki so si blizu — najbližje sosede — saj predstavljajo podobna besedila. V tem scenariju se uporabniška poizvedba najprej vgradi, nato pa primerja s podobnimi vdelavami. Najpogostejše merilo za primerjavo vektorske podobnosti je kosinusna podobnost, ki temelji na kotu med dvema vektorjema.

Za merjenje podobnosti lahko uporabimo tudi druge metrike, vključno z evklidsko razdaljo, ki je ravna črta med krajiščema vektorjev, in skalarnim produktom, ki meri vsoto produktov ustreznih elementov dveh vektorjev.

### Iskalni indeks

Pred iskanjem moramo za zbirko znanja ustvariti iskalni indeks. Indeks bo shranil naše vdelave in lahko hitro pridobi najpodobnejše odseke, tudi v veliki podatkovni zbirki. Indeks lahko ustvarimo lokalno z uporabo:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Ponovno razvrščanje

Po poizvedbi v podatkovni zbirki boste morda morali rezultate razvrstiti od najbolj do najmanj ustreznih. LLM za ponovno razvrščanje uporablja strojno učenje za izboljšanje ustreznosti rezultatov iskanja, tako da jih razvrsti od najbolj ustreznih naprej. Azure AI Search ponovno razvrščanje samodejno izvede s semantičnim modelom za ponovno razvrščanje. Primer delovanja ponovnega razvrščanja z uporabo najbližjih sosedov:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Združimo vse

Zadnji korak je dodajanje LLM-ja, da bomo lahko dobili odgovore, utemeljene na naših podatkih. Izvedemo ga lahko takole:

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

## Vrednotenje naše aplikacije

### Merila vrednotenja

- Kakovost podanih odgovorov: preverimo, ali zvenijo naravno, tekoče in človeško

- Utemeljenost na podatkih: preverimo, ali odgovor izhaja iz podanih dokumentov

- Ustreznost: preverimo, ali se odgovor ujema z zastavljenim vprašanjem in je z njim povezan

- Tekočnost: preverimo, ali je odgovor slovnično smiseln

## Primeri uporabe RAG-a (Retrieval Augmented Generation) in vektorskih podatkovnih zbirk

Obstaja veliko primerov uporabe, pri katerih lahko RAG izboljša vašo aplikacijo, na primer:

- Vprašanja in odgovori: utemeljitev klepeta na podatkih podjetja, ki ga zaposleni lahko uporabljajo za zastavljanje vprašanj.

- Priporočilni sistemi: ustvarite lahko sistem, ki poišče najbolj podobne vrednosti, npr. filme, restavracije in še veliko drugega.

- Storitve klepetalnikov: shranite lahko zgodovino klepetov in prilagodite pogovor glede na uporabnikove podatke.

- Iskanje slik na podlagi vektorskih vdelav, uporabno pri prepoznavanju slik in zaznavanju anomalij.

## Povzetek

V tej lekciji smo obravnavali osnove RAG-a, od dodajanja podatkov v aplikacijo do obdelave poizvedbe in ustvarjanja odgovora. Ogrodja, kot sta Semantic Kernel in LangChain, lahko pomagajo pri organizaciji cevovodov za pridobivanje. Če vaša aplikacija potrebuje agenta, ki se odloči, kdaj pridobiti informacije ali poklicati druga orodja, nadaljujte z [Lekcijo 17: Izdelava agentov UI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), v kateri uporabljamo Microsoft Agent Framework in Microsoft Foundry.

## Naloga

Če želite nadaljevati učenje o Retrieval Augmented Generation (RAG), lahko izdelate:

- Ustvarite sprednji del aplikacije z izbranim ogrodjem

- Uporabite ogrodje LangChain ali Semantic Kernel in znova ustvarite svojo aplikacijo.

Čestitamo, zaključili ste lekcijo 👏.

## Učenje se tu ne konča, nadaljujte svojo pot

Po zaključku te lekcije si oglejte našo [zbirko učnih gradiv o generativni UI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej nadgrajujte svoje znanje o generativni UI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->