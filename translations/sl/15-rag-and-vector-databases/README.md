# Generiranje z dopolnjevanjem z iskanjem (RAG) in vektorske podatkovne zbirke

[![Generiranje z dopolnjevanjem z iskanjem (RAG) in vektorske podatkovne zbirke](../../../translated_images/sl/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekciji o iskalnih aplikacijah smo na kratko spoznali, kako v velike jezikovne modele vključiti lastne podatke (LLM). V tej lekciji bomo podrobneje obravnavali utemeljevanje vaše aplikacije LLM na vaših podatkih, delovanje tega postopka in načine shranjevanja podatkov, vključno z vektorskimi vložitvami in besedilom.

> **Videoposnetek bo kmalu na voljo**

## Uvod

V tej lekciji bomo obravnavali:

- Uvod v RAG: kaj je in zakaj se uporablja v umetni inteligenci (umetno inteligenco).

- Razumevanje vektorskih podatkovnih zbirk in ustvarjanje ene za našo aplikacijo.

- Praktični primer vključevanja RAG v aplikacijo.

## Cilji učenja

Po zaključku te lekcije boste znali:

- Pojasniti pomen RAG pri pridobivanju in obdelavi podatkov.

- Vzpostaviti aplikacijo RAG in utemeljiti LLM na svojih podatkih

- Učinkovito vključiti RAG in vektorske podatkovne zbirke v aplikacije LLM.

## Naš primer: izboljšanje naših LLM z lastnimi podatki

V tej lekciji želimo v izobraževalni zagonski projekt dodati lastne zapiske, da bo klepetalni robot lahko pridobil več informacij o različnih temah. Z našimi zapiski se bodo učenci lahko učinkoviteje učili in bolje razumeli različne teme, zato se bodo lažje pripravili na izpite. Za naš primer bomo uporabili:

- `Azure OpenAI:` LLM, ki ga bomo uporabili za izdelavo klepetalnega robota

- `AI for beginners' lesson on Neural Networks`: to bodo podatki, na katerih bomo utemeljili naš LLM

- `Azure AI Search` in `Azure Cosmos DB:` vektorsko podatkovno zbirko za shranjevanje podatkov in ustvarjanje iskalnega indeksa

Uporabniki bodo lahko iz svojih zapiskov ustvarjali kvize za vajo in kartice za ponavljanje ter jih povzemali v jedrnate preglede. Za začetek si oglejmo, kaj je RAG in kako deluje:

## Generiranje z dopolnjevanjem z iskanjem (RAG)

Klepetalni robot, ki ga poganja LLM, obdeluje uporabniške pozive in ustvarja odgovore. Zasnovan je za interakcijo z uporabniki o številnih temah. Vendar so njegovi odgovori omejeni na podani kontekst in podatke, uporabljene za njegovo osnovno učenje. GPT-4 na primer pozna dogodke do septembra 2021, zato ne pozna dogodkov, ki so se zgodili pozneje. Poleg tega podatki, uporabljeni za učenje LLM, ne vključujejo zaupnih informacij, kot so osebni zapiski ali priročnik za izdelek podjetja.

### Kako deluje RAG (generiranje z dopolnjevanjem z iskanjem) ?

![prikaz delovanja RAG](../../../translated_images/sl/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Recimo, da želite uvesti klepetalnega robota, ki iz vaših zapiskov ustvarja kvize. Za to boste potrebovali povezavo z bazo znanja. Tu na pomoč priskoči RAG. RAG deluje takole:

- **Baza znanja:** Pred pridobivanjem je treba te dokumente zaužiti in predhodno obdelati, običajno tako, da velike dokumente razdelimo na manjše odseke, jih pretvorimo v besedilne vektorske vložitve in shranimo v podatkovno zbirko.

- **Uporabniška poizvedba:** uporabnik zastavi vprašanje

- **Pridobivanje:** Ko uporabnik zastavi vprašanje, model za vektorske vložitve iz naše baze znanja pridobi ustrezne informacije, ki zagotovijo dodatni kontekst za vključitev v poziv.

- **Generiranje z dopolnjenim kontekstom:** LLM izboljša svoj odgovor na podlagi pridobljenih podatkov. Tako ustvarjeni odgovor ne temelji le na podatkih iz predhodnega učenja, temveč upošteva tudi ustrezne informacije iz dodanega konteksta. Pridobljeni podatki dopolnijo odgovore LLM. Nato LLM odgovori na uporabnikovo vprašanje.

![diagram arhitekture RAG](../../../translated_images/sl/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG združuje iskalnik in generator: poizvedba se pretvori v vektor, primerja z indeksom dokumentov, da se poiščejo ustrezni besedilni odseki, ti odseki pa se kot kontekst posredujejo LLM, ki ustvari odgovor. Iskalnik in generator lahko uporabljata različna modela; RAG ne zahteva transformatorja z arhitekturo kodirnik-dekodirnik.

Dva pristopa k uporabi RAG glede na predlagani članek: [Generiranje z dopolnjevanjem z iskanjem za naloge NLP, ki zahtevajo veliko znanja (programsko opremo za obdelavo naravnega jezika) naloge](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sta:

- **_RAG-Sequence_** uporaba pridobljenih dokumentov za napoved čim boljšega odgovora na uporabniško poizvedbo

- **RAG-Token** uporaba dokumentov za generiranje naslednjega žetona, nato pa njihovo pridobivanje za odgovor na uporabniško poizvedbo

### Zakaj bi uporabljali RAG? 

- **Bogastvo informacij:** zagotavlja, da so besedilni odgovori ažurni in posodobljeni. Tako izboljša učinkovitost pri nalogah, specifičnih za določeno področje, saj dostopa do notranje baze znanja.

- Zmanjšuje izmišljanje z uporabo **preverljivih podatkov** iz baze znanja, ki uporabniškim poizvedbam zagotovijo kontekst.

- Je **stroškovno učinkovit** saj je cenovno ugodnejši od dodatnega učenja LLM

## Ustvarjanje baze znanja

Naša aplikacija temelji na naših osebnih podatkih, tj. lekciji o nevronskih mrežah iz učnega načrta AI for Beginners.

### Vektorske podatkovne zbirke

Vektorska podatkovna zbirka je za razliko od tradicionalnih podatkovnih zbirk specializirana za shranjevanje, upravljanje in iskanje vektorskih vložitev. Shranjuje številske predstavitve dokumentov. S pretvorbo podatkov v številske vektorske vložitve jih naš sistem umetne inteligence lažje razume in obdela.

Ker je število vhodnih žetonov, ki jih lahko obdela LLM, omejeno, dokumente pred pretvorbo v vektorske vložitve razdelimo na odseke. Ko uporabnik zastavi vprašanje, se z vektorskimi vložitvami, ki so mu najbolj podobne, poiščejo ustrezni besedilni odseki, ki se vrnejo skupaj s pozivom. Razdelitev na odseke zmanjša tudi število žetonov, posredovanih LLM, in s tem lahko zniža stroške.

Med priljubljene vektorske podatkovne zbirke spadajo Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant in DeepLake. Model Azure Cosmos DB lahko ustvarite z Azure CLI in naslednjim ukazom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od besedila do vektorskih vložitev

Preden shranimo podatke, jih moramo pretvoriti v vektorske vložitve. Če delate z velikimi dokumenti ali dolgimi besedili, jih lahko razdelite na odseke glede na poizvedbe, ki jih pričakujete. Odseke lahko oblikujete na ravni stavkov ali odstavkov. Ker se pomen odseka določa tudi na podlagi okoliških besed, mu lahko dodate dodaten kontekst, na primer naslov dokumenta ali besedilo pred odsekom oziroma za njim. Podatke lahko razdelite takole:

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

Ko besedilo razdelimo na odseke, ga lahko pretvorimo v vektorske vložitve z različnimi modeli. Med drugim lahko uporabite word2vec, ada-002 podjetja OpenAI, Azure Computer Vision in številne druge. Izbira modela je odvisna od jezikov, ki jih uporabljate, vrste kodirane vsebine (besedila/slik/zvoka), velikosti vhodnih podatkov, ki jih lahko kodira, in dolžine izhodne vektorske vložitve.

Primer vektorske vložitve besedila z uporabo modela podjetja OpenAI `text-embedding-ada-002` je:
![vektorska vložitev besede cat](../../../translated_images/sl/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pridobivanje in vektorsko iskanje

Ko uporabnik zastavi vprašanje, iskalnik z uporabo kodirnika poizvedb pretvori vprašanje v vektor, nato pa v indeksu dokumentov poišče ustrezne vektorje v dokumentih, povezane z vhodnimi podatki. Ko je iskanje končano, pretvori vhodni vektor in vektorje dokumentov v besedilo ter jih posreduje LLM.

### Pridobivanje

Pridobivanje poteka, ko sistem skuša hitro najti dokumente v indeksu, ki ustrezajo iskalnim merilom. Cilj iskalnika je pridobiti dokumente, ki bodo zagotovili kontekst in utemeljili LLM na vaših podatkih.

V naši podatkovni zbirki lahko iskanje izvedemo na več načinov, na primer:

- **Iskanje po ključnih besedah** – uporablja se za iskanje besedila

- **Vektorsko iskanje** – pretvori dokumente iz besedila v vektorske predstavitve z uporabo modelov za vektorske vložitve, kar omogoča **pomensko iskanje** na podlagi pomena besed. Iskanje poteka tako, da poizvedujemo po dokumentih, katerih vektorske predstavitve so najbližje uporabnikovemu vprašanju.

- **Hibridno iskanje** – kombinacija iskanja po ključnih besedah in vektorskega iskanja.

Težava pri pridobivanju se pojavi, kadar v podatkovni zbirki ni odgovora, podobnega poizvedbi. Sistem bo v tem primeru vrnil najboljše informacije, ki jih lahko najde. Uporabite pa lahko pristope, kot sta nastavitev največje razdalje za ustreznost ali hibridno iskanje, ki združuje iskanje po ključnih besedah in vektorjih. V tej lekciji bomo uporabili hibridno iskanje, ki združuje vektorsko iskanje in iskanje po ključnih besedah. Podatke bomo shranili v podatkovni okvir s stolpci za odseke in njihove vektorske vložitve.

### Podobnost vektorjev

Iskalnik bo v bazi znanja poiskal vektorske vložitve, ki so si blizu – najbližje sosede –, saj predstavljajo podobna besedila. V tem primeru se uporabniška poizvedba najprej pretvori v vektorsko vložitev, nato pa primerja s podobnimi vektorskimi vložitvami. Za primerjavo podobnosti vektorjev se najpogosteje uporablja kosinusna podobnost, ki temelji na kotu med vektorjema.

Za merjenje podobnosti lahko uporabimo tudi druge metrike, med drugim evklidsko razdaljo, ki je ravna črta med krajiščema vektorjev, in skalarni produkt, ki meri vsoto zmnožkov ustreznih elementov dveh vektorjev.

### Indeks iskanja

Pred iskanjem moramo za bazo znanja ustvariti indeks iskanja. V indeksu bodo shranjene vektorske vložitve, zato bomo lahko tudi v veliki podatkovni zbirki hitro pridobili najbolj podobne odseke. Indeks lahko ustvarimo lokalno z uporabo:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Ponovno razvrščanje

Po poizvedbi v podatkovni zbirki boste morda želeli rezultate razvrstiti od najbolj do najmanj ustreznih. LLM za ponovno razvrščanje z uporabo strojnega učenja izboljša ustreznost rezultatov iskanja tako, da jih razvrsti glede na ustreznost. V Azure AI Search se ponovno razvrščanje samodejno izvede s semantičnim razvrščevalnikom. Primer delovanja ponovnega razvrščanja z uporabo najbližjih sosedov:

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

Zgornji indeks privzeto uporablja evklidsko razdaljo: **manjše razdalje so boljše**. `kneighbors` kljub temu vrne najbližje odlomke, tudi kadar nobeden ne odgovarja na vprašanje. Pred uporabo odlomkov poskusite nastaviti največjo razdaljo:

1. Pripravite označen nabor za umerjanje, ki vsebuje več vprašanj, na katera odgovarjajo podatki iz lekcije, na primer »Katero vrsto klasifikacije izvaja perceptron?« in »Kateri ogrodji za nevronske mreže sta obravnavani?«, ter več vprašanj, na katera podatki namenoma ne dajejo odgovora, na primer »Katero je glavno mesto Japonske?« in »Kako spečem kruh z drožmi?«. Preverite izvorne odlomke in potrdite oznake.
2. Vsako vprašanje pretvorite v vektorsko vložitev z uporabo `create_embeddings`, poizvedbe `nbrs.kneighbors([query_vector])`, nato pa zabeležite najbližjo razdaljo (`distances[0][0]`) in oznako. Primerjajte razdalje in na podlagi teh označenih primerov izberite največjo razdaljo; vrednosti se lahko prekrivajo, zato upoštevajte tako podprta vprašanja, ki so bila zavrnjena, kot tudi nepodprta vprašanja, ki so bila sprejeta.
3. Izbrano največjo razdaljo preizkusite na ločenih podprtih in nepodprtih vprašanjih, ki jih niste uporabili za umerjanje. Preglejte pridobljene odlomke in primerjajte odločitve z oznakami. Če so rezultati slabi, znova preglejte nabor za umerjanje in oceno ponovite z novimi, prej neuporabljenimi vprašanji.
4. Kot nadgradnjo spodnjega klepetalnega robota povežite vsako vrnjeno razdaljo z njenim indeksom in vključite samo odseke, katerih razdalja je **manjša ali enaka** vaši največji vrednosti. Če noben odsek ne ustreza pogoju, pred klicem modela vrnite sporočilo, kot je »V podanih dokumentih ni dovolj dokazov za odgovor na to vprašanje.« Sicer kot kontekst uporabite samo ustrezne odseke.

Razdalja je hevristika, ne dokaz, da odlomek odgovarja na vprašanje. Če se korpus ali vektorske vložitve spremenijo, največjo razdaljo znova umerite; praga iz druge metrike razdalje ali podobnosti ne uporabite znova.

## Povežimo vse skupaj

Zadnji korak je, da vključimo LLM, da bomo lahko pridobili odgovore, utemeljene na naših podatkih. Izvedemo ga lahko takole:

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

## Vrednotenje naše aplikacije

### Merila vrednotenja

- Kakovost odgovorov: preverite, ali so naravni, tekoči in podobni človeškim

- Utemeljenost na podatkih: preverite, ali odgovor temelji na priloženih dokumentih

- Ustreznost: preverite, ali se odgovor ujema z zastavljenim vprašanjem in se nanj nanaša

- Tekočnost – ali je odgovor slovnično smiseln

## Primeri uporabe RAG (generiranja z dopolnjevanjem z iskanjem) in vektorskih podatkovnih zbirk

RAG lahko izboljša vašo aplikacijo v številnih primerih uporabe, na primer:

- Vprašanja in odgovori: utemeljitev klepeta na podatkih podjetja, ki ga zaposleni lahko uporabljajo za zastavljanje vprašanj.

- Priporočilni sistemi: ustvarite lahko sistem, ki poišče najbolj podobne možnosti, na primer filme, restavracije in še veliko več.

- Storitve klepetalnih robotov: shranite lahko zgodovino klepeta in prilagodite pogovor glede na uporabniške podatke.

- Iskanje slik na podlagi vektorskih vložitev je uporabno pri prepoznavanju slik in zaznavanju anomalij.

## Povzetek

V tej lekciji smo obravnavali osnove RAG, od dodajanja podatkov v aplikacijo do obdelave poizvedbe in ustvarjanja odgovora. Ogrodja, kot sta Semantic Kernel in LangChain, lahko pomagajo pri organizaciji cevovodov za pridobivanje. Če mora vaša aplikacija uporabljati agenta, ki se odloča, kdaj pridobiti informacije ali poklicati druga orodja, nadaljujte z lekcijo [17: Izdelava agentov umetne inteligence](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), v kateri sta predstavljena Microsoft Agent Framework in Microsoft Foundry.

## Naloga

Če želite nadaljevati učenje o generiranju z dopolnjevanjem z iskanjem (RAG) lahko izdelate:

- Izdelajte sprednji del aplikacije z izbranim ogrodjem

- Uporabite ogrodje LangChain ali Semantic Kernel in znova ustvarite svojo aplikacijo.

Čestitamo za zaključek lekcije 👏.

## Učenje se tu ne konča, nadaljujte svojo pot

Po zaključku te lekcije si oglejte še našo zbirko za učenje [o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni umetni inteligenci!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->