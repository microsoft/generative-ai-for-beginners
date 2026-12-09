# Generiranje z razširjenim pridobivanjem (RAG) in vektorske podatkovne baze

[![Generiranje z razširjenim pridobivanjem (RAG) in vektorske podatkovne baze](../../../translated_images/sl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekciji o iskalnih aplikacijah smo se na kratko naučili, kako v velike jezikovne modele (LLM) vključiti lastne podatke. V tej lekciji bomo podrobneje obravnavali koncepte utemeljevanja vaše aplikacije LLM v podatkih, mehaniko postopka ter načine shranjevanja podatkov, vključno z vdelavami in besedilom.

> **Videoposnetek bo kmalu na voljo**

## Uvod

V tej lekciji bomo obravnavali naslednje:

- Uvod v RAG, kaj je in zakaj se uporablja v umetni inteligenci (AI).

- Razumevanje vektorskih podatkovnih baz in ustvarjanje ene za našo aplikacijo.

- Praktičen primer vključevanja RAG v aplikacijo.

## Cilji učenja

Po končani lekciji boste znali:

- Pojasniti pomen RAG pri pridobivanju in obdelavi podatkov.

- Nastaviti aplikacijo RAG in utemeljiti LLM v svojih podatkih

- Učinkovito vključiti RAG in vektorske podatkovne baze v aplikacije LLM.

## Naš scenarij: izboljšanje naših LLM z lastnimi podatki

V tej lekciji želimo dodati lastne zapiske v izobraževalno zagonsko podjetje, da bo lahko klepetalni robot pridobil več informacij o različnih predmetih. Z zapiski, ki jih imamo, se bodo lahko učenci bolje učili in razumeli različne teme, kar jim bo olajšalo pripravo na izpite. Za naš scenarij bomo uporabili:

- `Azure OpenAI:` LLM, ki ga bomo uporabili za ustvarjanje klepetalnega robota

- `AI for beginners' lesson on Neural Networks`: to bodo podatki, v katerih bomo utemeljili naš LLM

- `Azure AI Search` in `Azure Cosmos DB:` vektorsko podatkovno bazo za shranjevanje podatkov in ustvarjanje iskalnega indeksa

Uporabniki bodo lahko iz svojih zapiskov ustvarili kvize za vajo in kartice za ponavljanje ter zapiske povzeli v jedrnate preglede. Za začetek si oglejmo, kaj je RAG in kako deluje:

## Generiranje z razširjenim pridobivanjem (RAG)

Klepetalni robot, ki ga poganja LLM, obdeluje uporabniške pozive in ustvarja odgovore. Zasnovan je za interaktivno uporabo in z uporabniki sodeluje pri najrazličnejših temah. Vendar so njegovi odgovori omejeni na podani kontekst in podatke, uporabljene pri njegovem osnovnem učenju. GPT-4 na primer pozna dogodke do septembra 2021, kar pomeni, da ne pozna dogodkov, ki so se zgodili po tem obdobju. Poleg tega podatki, uporabljeni za učenje LLM, ne vključujejo zaupnih informacij, kot so osebni zapiski ali priročnik za izdelke podjetja.

### Kako deluje RAG (generiranje z razširjenim pridobivanjem)

![risba, ki prikazuje delovanje RAG](../../../translated_images/sl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Recimo, da želite uvesti klepetalnega robota, ki ustvarja kvize iz vaših zapiskov. Za to boste potrebovali povezavo z bazo znanja. Tu na pomoč priskoči RAG. RAG deluje tako:

- **Baza znanja:** pred pridobivanjem je treba te dokumente vnesti in predhodno obdelati; običajno se veliki dokumenti razdelijo na manjše dele, pretvorijo v besedilne vdelave in shranijo v podatkovno bazo.

- **Uporabniška poizvedba:** uporabnik zastavi vprašanje

- **Pridobivanje:** ko uporabnik zastavi vprašanje, model za vdelave iz naše baze znanja pridobi ustrezne informacije, ki zagotovijo dodaten kontekst, vključen v poziv.

- **Razširjeno generiranje:** LLM izboljša svoj odgovor na podlagi pridobljenih podatkov. Tako ustvarjeni odgovor ne temelji le na podatkih, uporabljenih za predhodno učenje, temveč tudi na ustreznih informacijah iz dodanega konteksta. Pridobljeni podatki razširijo odgovore LLM. LLM nato odgovori na uporabnikovo vprašanje.

![Diagram, ki prikazuje arhitekturo RAG](../../../translated_images/sl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG združuje pridobivalnik z generatorjem: poizvedba se pretvori v vektor, primerja z indeksom dokumentov, da poišče ustrezne besedilne dele, ti deli pa se posredujejo kot kontekst LLM, ki ustvari odgovor. Pridobivalnik in generator lahko uporabljata različna modela; RAG ne zahteva transformatorja kodirnik-dekodirnik.

Dva pristopa k uvedbi RAG v skladu s predlaganim člankom [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sta:

- **_RAG-Sequence_** uporablja pridobljene dokumente za napoved najboljšega možnega odgovora na uporabniško poizvedbo

- **RAG-Token** uporablja dokumente za ustvarjanje naslednjega žetona, nato pa jih pridobi za odgovor na uporabniško poizvedbo

### Zakaj bi uporabili RAG?

- **Bogatejše informacije:** zagotavlja, da so besedilni odgovori posodobljeni in aktualni. Zato izboljša učinkovitost pri nalogah, specifičnih za določeno področje, z dostopom do notranje baze znanja.

- Zmanjšuje izmišljanje informacij, saj za zagotavljanje konteksta uporabniškim poizvedbam uporablja **preverljive podatke** v bazi znanja.

- Je **stroškovno učinkovit**, saj je varčnejši od natančnega prilagajanja LLM

## Ustvarjanje baze znanja

Naša aplikacija temelji na naših osebnih podatkih, tj. lekciji o nevronskih mrežah iz učnega načrta AI for Beginners.

### Vektorske podatkovne baze

Vektorska podatkovna baza se za razliko od tradicionalnih podatkovnih baz specializira za shranjevanje, upravljanje in iskanje vektorskih vdelav. Shranjuje številske predstavitve dokumentov. Pretvorba podatkov v številske vdelave našemu sistemu umetne inteligence olajša razumevanje in obdelavo podatkov.

Ker imajo LLM omejitev števila vhodnih žetonov, dokumente pred vdelavo razdelimo na dele. Če delate z velikimi dokumenti ali dolgimi besedili, jih lahko razdelite glede na pričakovane poizvedbe. Razdelitev lahko opravite na ravni stavkov ali odstavkov. Ker se pri razdeljevanju pomen izlušči iz okoliških besed, lahko delu dodate še nekaj konteksta, na primer naslov dokumenta ali besedilo pred delom oziroma za njim. Podatke lahko razdelite takole:

Med priljubljene vektorske podatkovne baze sodijo Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant in DeepLake. Model Azure Cosmos DB lahko ustvarite z Azure CLI z naslednjim ukazom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od besedila do vdelav

Pred shranjevanjem podatkov jih moramo pretvoriti v vektorske vdelave. Če delate z velikimi dokumenti ali dolgimi besedili, jih lahko razdelite glede na poizvedbe, ki jih pričakujete. Razdelitev lahko opravite na ravni stavkov ali odstavkov. Ker se pri razdeljevanju pomen izlušči iz okoliških besed, lahko delu dodate še nekaj konteksta, na primer naslov dokumenta ali besedilo pred delom oziroma za njim. Podatke lahko razdelite takole:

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

Ko besedilo razdelimo na dele, ga lahko vdelamo z različnimi modeli za vdelave. Uporabite lahko na primer word2vec, OpenAI-jev ada-002, Azure Computer Vision in številne druge. Izbira modela je odvisna od jezikov, ki jih uporabljate, vrste kodirane vsebine (besedilo/slike/zvok), velikosti vhoda, ki ga lahko kodira, in dolžine izhoda vdelave.

Primer vdelanega besedila z uporabo modela OpenAI `text-embedding-ada-002`:
![vdelava besede mačka](../../../translated_images/sl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pridobivanje in vektorsko iskanje

Ko uporabnik zastavi vprašanje, ga pridobivalnik s kodirnikom poizvedbe pretvori v vektor, nato pa v našem indeksu za iskanje po dokumentih poišče ustrezne vektorje v dokumentu, ki so povezani z vhodom. Ko konča, vhodni vektor in vektorje dokumentov pretvori v besedilo ter jih posreduje LLM.

### Pridobivanje

Do pridobivanja pride, ko sistem poskuša v indeksu hitro poiskati dokumente, ki ustrezajo iskalnim pogojem. Cilj pridobivalnika je poiskati dokumente, ki bodo zagotovili kontekst in utemeljili LLM v vaših podatkih.

V naši podatkovni bazi lahko iščemo na več načinov, na primer:

- **Iskanje po ključnih besedah** - uporablja se za iskanje besedila

- **Vektorsko iskanje** - dokumente pretvori iz besedila v vektorske predstavitve z uporabo modelov za vdelave, kar omogoča **semantično iskanje** na podlagi pomena besed. Pridobivanje poteka s poizvedovanjem po dokumentih, katerih vektorske predstavitve so najbližje uporabnikovemu vprašanju.

- **Hibridno iskanje** - kombinacija iskanja po ključnih besedah in vektorskega iskanja.

Do težav pri pridobivanju pride, kadar v podatkovni bazi ni odgovora, podobnega poizvedbi. Sistem nato vrne najboljše informacije, ki jih lahko najde, vendar lahko uporabite pristope, kot sta nastavitev največje razdalje za ustreznost ali hibridno iskanje, ki združuje iskanje po ključnih besedah in vektorsko iskanje. V tej lekciji bomo uporabili hibridno iskanje, kombinacijo vektorskega iskanja in iskanja po ključnih besedah. Podatke bomo shranili v podatkovni okvir s stolpci za dele besedila in njihove vdelave.

### Vektorska podobnost

Pridobivalnik bo v bazi znanja poiskal vdelave, ki so si blizu – najbližje sosede –, saj predstavljajo podobna besedila. V tem scenariju se uporabnikova poizvedba najprej vgradi, nato pa primerja s podobnimi vdelavami. Najpogostejša mera za primerjavo vektorske podobnosti je kosinusna podobnost, ki temelji na kotu med dvema vektorjema.

Med drugimi metrikami za merjenje podobnosti sta evklidska razdalja, ki predstavlja ravno črto med krajiščema vektorjev, in skalarni produkt, ki meri vsoto produktov ustreznih elementov dveh vektorjev.

### Iskalni indeks

Pred iskanjem moramo za pridobivanje ustvariti iskalni indeks za svojo bazo znanja. Indeks shranjuje naše vdelave in lahko hitro pridobi najbolj podobne dele tudi iz velike podatkovne baze. Indeks lahko ustvarimo lokalno z uporabo:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Ponovno razvrščanje

Po poizvedbi po podatkovni bazi boste morda morali rezultate razvrstiti od najbolj do najmanj ustreznih. LLM za ponovno razvrščanje uporablja strojno učenje za izboljšanje ustreznosti rezultatov iskanja, tako da jih razvrsti od najbolj ustreznih naprej. Azure AI Search ponovno razvrščanje samodejno opravi s semantičnim ponovnim razvrščevalnikom. Primer delovanja ponovnega razvrščanja z uporabo najbližjih sosedov:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Izbirna vaja: zavrnite vprašanja brez podpornih odlomkov

Zgornji indeks uporablja privzeto evklidsko razdaljo: **manjše razdalje so boljše**. `kneighbors` še vedno vrne najbližje odlomke, tudi kadar nobeden ne odgovori na vprašanje. Pred uporabo teh odlomkov poskusite nastaviti največjo razdaljo:

1. Ustvarite označen kalibracijski nabor z več vprašanji, na katera odgovarjajo podatki iz lekcije, kot sta »Kakšno vrsto klasifikacije izvaja perceptron?« in »Kateri ogrodji za nevronske mreže sta obravnavani?«, ter z več vprašanji, na katera namenoma ni mogoče odgovoriti, kot sta »Kaj je glavno mesto Japonske?« in »Kako spečem kruh iz kislega testa?«. Preverite izvorne odlomke in potrdite oznake.
2. Vsako vprašanje vdelajte z `create_embeddings`, poizvedujte po `nbrs.kneighbors([query_vector])` in zabeležite najbližjo razdaljo (`distances[0][0]`) skupaj z njeno oznako. Primerjajte razdalje in izberite največjo vrednost na podlagi teh označenih primerov; rezultati se lahko prekrivajo, zato upoštevajte tako podprta vprašanja, ki so bila zavrnjena, kot nepodprta vprašanja, ki so bila sprejeta.
3. Izbrano največjo vrednost preizkusite na ločenih podprtih in nepodprtih vprašanjih, ki jih niste uporabili pri kalibraciji. Preglejte pridobljene odlomke in primerjajte odločitve z oznakami. Če so rezultati slabi, znova preglejte kalibracijski nabor in ocenjevanje ponovite z novimi, prej neuporabljenimi vprašanji.
4. Kot nadgradnjo spodnjega klepetalnega robota združite vsako vrnjeno razdaljo z njenim indeksom in vključite samo dele, katerih razdalja je **manjša ali enaka** izbrani največji vrednosti. Če noben del ne ustreza, pred klicem modela vrnite sporočilo, kot je »V priloženih dokumentih ni dovolj dokazov za odgovor na to vprašanje.« V nasprotnem primeru za kontekst uporabite samo ustrezne dele.

Razdalja je hevristika, ne dokaz, da odlomek odgovarja na vprašanje. Če se korpus ali vdelave spremenijo, največjo vrednost ponovno kalibrirajte; praga iz druge metrike razdalje ali podobnosti ne uporabite znova.

## Združimo vse

Zadnji korak je, da vključimo LLM in tako pridobimo odgovore, utemeljene v naših podatkih. Izvedemo ga lahko takole:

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

## Ocenjevanje naše aplikacije

### Metrike ocenjevanja

- Kakovost podanih odgovorov: ali zvenijo naravno, tekoče in človeško

- Utemeljenost v podatkih: ocena, ali odgovor izhaja iz priloženih dokumentov

- Ustreznost: ocena, ali se odgovor ujema z zastavljenim vprašanjem in je z njim povezan

- Tekočnost - ali je odgovor slovnično smiseln

## Primeri uporabe RAG (generiranja z razširjenim pridobivanjem) in vektorskih podatkovnih baz

RAG lahko izboljša vašo aplikacijo v številnih različnih primerih uporabe, na primer:

- Vprašanja in odgovori: utemeljitev klepeta v podatkih podjetja, ki ga zaposleni lahko uporabljajo za zastavljanje vprašanj.

- Priporočilni sistemi: ustvarite lahko sistem, ki poišče najbolj podobne vrednosti, npr. filme, restavracije in številne druge.

- Storitve klepetalnih robotov: shranite lahko zgodovino klepeta in prilagodite pogovor na podlagi uporabniških podatkov.

- Iskanje slik na podlagi vektorskih vdelav, uporabno pri prepoznavanju slik in zaznavanju anomalij.

## Povzetek

V tej lekciji smo obravnavali osnove RAG, od dodajanja podatkov v aplikacijo do obdelave poizvedbe in ustvarjanja odgovora. Ogrodja, kot sta Semantic Kernel in LangChain, lahko pomagajo pri organizaciji cevovodov za pridobivanje. Če vaša aplikacija potrebuje agenta, ki se odloča, kdaj pridobiti informacije ali poklicati druga orodja, nadaljujte z [Lekcijo 17: Ustvarjanje agentov umetne inteligence](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), v kateri uporabljamo Microsoft Agent Framework in Microsoft Foundry.

## Naloga

Če želite nadaljevati učenje o generiranju z razširjenim pridobivanjem (RAG), lahko izdelate:

- Uporabniški vmesnik za aplikacijo z ogrodjem po vaši izbiri

- Uporabite ogrodje LangChain ali Semantic Kernel in znova ustvarite svojo aplikacijo.

Čestitke za opravljeno lekcijo 👏.

## Učenje se tu ne konča, nadaljujte svojo pot

Po končani lekciji si oglejte našo [zbirko gradiv za učenje generativne umetne inteligence](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni umetni inteligenci!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->