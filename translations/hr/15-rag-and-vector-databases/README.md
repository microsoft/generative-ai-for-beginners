# Generiranje prošireno dohvaćanjem (RAG) i vektorske baze podataka

[![Generiranje prošireno dohvaćanjem (RAG) i vektorske baze podataka](../../../translated_images/hr/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

U lekciji o aplikacijama za pretraživanje ukratko smo naučili kako integrirati vlastite podatke u velike jezične modele (LLM-ove). U ovoj ćemo lekciji detaljnije istražiti koncepte utemeljenja vaše aplikacije LLM-om na vašim podacima, mehaniku tog postupka i metode pohrane podataka, uključujući ugrađene prikaze i tekst.

> **Video stiže uskoro**

## Uvod

U ovoj ćemo lekciji obraditi sljedeće:

- Uvod u RAG, što je to i zašto se koristi u umjetnoj inteligenciji (AI).

- Razumijevanje vektorskih baza podataka i izrada jedne za našu aplikaciju.

- Praktičan primjer integracije RAG-a u aplikaciju.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Objasniti važnost RAG-a u dohvaćanju i obradi podataka.

- Postaviti aplikaciju RAG i utemeljiti LLM na svojim podacima

- Učinkovito integrirati RAG i vektorske baze podataka u aplikacije LLM-a.

## Naš scenarij: poboljšavanje LLM-ova vlastitim podacima

U ovoj lekciji želimo dodati vlastite bilješke u obrazovni startup kako bi chatbot dobio više informacija o različitim predmetima. Koristeći se bilješkama koje imamo, polaznici će moći bolje učiti i razumjeti različite teme, čime će im biti lakše ponavljati gradivo za ispite. Za izradu našeg scenarija koristit ćemo:

- `Azure OpenAI:` LLM koji ćemo koristiti za izradu chatbota

- `AI for beginners' lesson on Neural Networks`: to će biti podaci na kojima ćemo utemeljiti svoj LLM

- `Azure AI Search` i `Azure Cosmos DB:` vektorsku bazu podataka za pohranu podataka i izradu indeksa pretraživanja

Korisnici će moći izrađivati kvizove za vježbu i kartice za ponavljanje iz svojih bilješki te sažimati bilješke u sažete preglede. Za početak pogledajmo što je RAG i kako funkcionira:

## Generiranje prošireno dohvaćanjem (RAG)

Chatbot koji pokreće LLM obrađuje upite korisnika kako bi generirao odgovore. Osmišljen je tako da bude interaktivan i da komunicira s korisnicima o širokom rasponu tema. Međutim, njegovi su odgovori ograničeni kontekstom koji mu je dan i podacima na kojima je izvorno treniran. Primjerice, datum do kojeg seže znanje GPT-4 jest rujan 2021., što znači da nema znanja o događajima koji su se zbili nakon tog razdoblja. Osim toga, podaci korišteni za treniranje LLM-ova ne obuhvaćaju povjerljive informacije kao što su osobne bilješke ili priručnik za proizvode neke tvrtke.

### Kako funkcioniraju sustavi RAG-a (generiranja proširenog dohvaćanjem)

![crtež koji prikazuje kako funkcioniraju sustavi RAG-a](../../../translated_images/hr/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Pretpostavimo da želite implementirati chatbot koji izrađuje kvizove iz vaših bilješki; za to će vam biti potrebna veza s bazom znanja. Tu u pomoć uskače RAG. Sustavi RAG-a funkcioniraju na sljedeći način:

- **Baza znanja:** prije dohvaćanja te dokumente treba unijeti u sustav i predobraditi, obično tako da se veliki dokumenti razbiju na manje dijelove, pretvore u tekstne ugrađene prikaze i pohrane u bazu podataka.

- **Upit korisnika:** korisnik postavlja pitanje

- **Dohvaćanje:** kada korisnik postavi pitanje, model za ugrađivanje dohvaća relevantne informacije iz naše baze znanja kako bi pružio dodatni kontekst koji će se uključiti u upit.

- **Prošireno generiranje:** LLM poboljšava svoj odgovor na temelju dohvaćenih podataka. To omogućuje da se generirani odgovor temelji ne samo na podacima za prethodno treniranje već i na relevantnim informacijama iz dodanog konteksta. Dohvaćeni podaci koriste se za proširivanje odgovora LLM-a. LLM zatim vraća odgovor na pitanje korisnika.

![Dijagram koji prikazuje arhitekturu RAG-a](../../../translated_images/hr/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG povezuje dohvaćivač s generatorom: upit se pretvara u vektor, uspoređuje s indeksom dokumenata kako bi se pronašli relevantni tekstni dijelovi, a ti se dijelovi predaju LLM-u kao kontekst, na temelju kojeg se generira odgovor. Dohvaćivač i generator mogu koristiti različite modele; RAG ne zahtijeva transformator s enkoderom i dekoderom.

Dva pristupa implementaciji RAG-a prema predloženom radu: [Retrieval-Augmented Generation for Knowledge intensive NLP (softver za obradu prirodnog jezika) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) su:

- **_RAG-Sequence_** koristi dohvaćene dokumente za predviđanje najboljeg mogućeg odgovora na korisnički upit

- **RAG-Token** koristi dokumente za generiranje sljedećeg tokena, a zatim ih dohvaća kako bi odgovorio na korisnički upit

### Zašto koristiti RAG?

- **Bogate informacije:** osigurava da tekstni odgovori budu ažurni i aktualni. Stoga poboljšava učinkovitost u zadacima specifičnima za određenu domenu pristupom internoj bazi znanja.

- Smanjuje izmišljanje činjenica korištenjem **provjerljivih podataka** iz baze znanja za pružanje konteksta korisničkim upitima.

- **Isplativ je** jer je ekonomičniji od finog podešavanja LLM-a

## Izrada baze znanja

Naša se aplikacija temelji na našim osobnim podacima, odnosno lekciji o neuronskim mrežama iz kurikuluma AI for Beginners.

### Vektorske baze podataka

Za razliku od tradicionalnih baza podataka, vektorska baza podataka specijalizirana je baza osmišljena za pohranu, upravljanje i pretraživanje vektorskih ugrađenih prikaza. Pohranjuje numeričke prikaze dokumenata. Pretvaranjem podataka u numeričke ugrađene prikaze naš ih sustav umjetne inteligencije lakše razumije i obrađuje.

Budući da LLM-ovi imaju ograničenje broja ulaznih tokena, dokumente prije ugrađivanja dijelimo na dijelove. Kada korisnik postavi pitanje, ugrađeni prikazi najsličniji upitu određuju relevantne tekstne dijelove koji se vraćaju zajedno s upitom. Dijeljenje na dijelove također smanjuje broj tokena koji se šalju LLM-u i time može smanjiti troškove.

Među popularnim vektorskim bazama podataka nalaze se Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant i DeepLake. Model Azure Cosmos DB možete izraditi pomoću Azure CLI-ja sljedećom naredbom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od teksta do ugrađenih prikaza

Prije pohrane podataka morat ćemo ih pretvoriti u vektorske ugrađene prikaze. Ako radite s velikim dokumentima ili dugačkim tekstovima, možete ih podijeliti na dijelove prema upitima koje očekujete. Dijeljenje se može obaviti na razini rečenice ili odlomka. Budući da se značenje dijelova izvodi iz okolnih riječi, dijelu možete dodati i dodatni kontekst, primjerice naslov dokumenta ili neki tekst prije ili poslije tog dijela. Podatke možete podijeliti na sljedeći način:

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

Nakon što tekst podijelimo na dijelove, možemo ga pretvoriti u ugrađene prikaze pomoću različitih modela za ugrađivanje. Među modelima koje možete koristiti nalaze se word2vec, ada-002 tvrtke OpenAI, Azure Computer Vision i mnogi drugi. Odabir modela ovisi o jezicima koje koristite, vrsti kodiranog sadržaja (tekst/slike/zvuk), veličini ulaza koji može kodirati i duljini izlaznog ugrađenog prikaza.

Primjer ugrađenog prikaza teksta pomoću modela `text-embedding-ada-002` tvrtke OpenAI:
![ugrađeni prikaz riječi cat](../../../translated_images/hr/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Dohvaćanje i vektorsko pretraživanje

Kada korisnik postavi pitanje, dohvaćivač ga pretvara u vektor pomoću kodera upita, a zatim pretražuje indeks pretraživanja dokumenata kako bi pronašao relevantne vektore u dokumentu koji su povezani s ulaznim podatkom. Nakon toga pretvara i ulazni vektor i vektore dokumenata u tekst te ih šalje LLM-u.

### Dohvaćanje

Dohvaćanje se odvija kada sustav pokušava brzo pronaći dokumente iz indeksa koji zadovoljavaju kriterije pretraživanja. Cilj je dohvaćivača pribaviti dokumente koji će se koristiti za pružanje konteksta i utemeljenje LLM-a na vašim podacima.

U našoj bazi podataka možemo pretraživati na nekoliko načina, primjerice:

- **Pretraživanje po ključnim riječima** - koristi se za pretraživanje teksta

- **Vektorsko pretraživanje** - pretvara dokumente iz teksta u vektorske prikaze pomoću modela za ugrađivanje, što omogućuje **semantičko pretraživanje** na temelju značenja riječi. Dohvaćanje se obavlja upitom nad dokumentima čiji su vektorski prikazi najbliži korisničkom pitanju.

- **Hibridno** - kombinacija pretraživanja po ključnim riječima i vektorskog pretraživanja.

Izazov pri dohvaćanju nastaje kada u bazi podataka nema odgovora sličnog upitu; sustav će tada vratiti najbolje informacije koje može pronaći. Međutim, možete primijeniti taktike poput postavljanja najveće udaljenosti za relevantnost ili upotrebe hibridnog pretraživanja koje kombinira pretraživanje po ključnim riječima i vektorsko pretraživanje. U ovoj ćemo lekciji koristiti hibridno pretraživanje, kombinaciju vektorskog pretraživanja i pretraživanja po ključnim riječima. Podatke ćemo pohraniti u podatkovni okvir sa stupcima koji sadrže dijelove i ugrađene prikaze.

### Vektorska sličnost

Dohvaćivač će pretražiti bazu znanja i pronaći ugrađene prikaze koji su blizu jedan drugome — najbliže susjede — jer predstavljaju slične tekstove. U ovom se scenariju korisnički upit najprije pretvara u ugrađeni prikaz, a zatim uspoređuje sa sličnim ugrađenim prikazima. Najčešća mjera za usporedbu vektorske sličnosti jest kosinusna sličnost, koja se temelji na kutu između dvaju vektora.

Druge mjere koje možemo koristiti za mjerenje sličnosti uključuju euklidsku udaljenost, koja predstavlja pravac između krajnjih točaka vektora, i skalarni produkt, koji mjeri zbroj umnožaka odgovarajućih elemenata dvaju vektora.

### Indeks pretraživanja

Prije pretraživanja morat ćemo izraditi indeks pretraživanja za našu bazu znanja. Indeks pohranjuje naše ugrađene prikaze i može brzo dohvatiti najsličnije dijelove čak i u velikoj bazi podataka. Indeks možemo izraditi lokalno pomoću:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Ponovno rangiranje

Nakon upita bazi podataka možda ćete morati sortirati rezultate prema relevantnosti. LLM za ponovno rangiranje upotrebljava strojno učenje kako bi poboljšao relevantnost rezultata pretraživanja tako što ih slaže od najrelevantnijih prema manje relevantnima. Azure AI Search automatski ponovno rangira rezultate pomoću semantičkog sustava za ponovno rangiranje. Primjer funkcioniranja ponovnog rangiranja pomoću najbližih susjeda:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Izborna vježba: odbacivanje pitanja bez potkrepljujućih odlomaka

Indeks iznad koristi zadanu euklidsku udaljenost: **manje udaljenosti su bolje**. `kneighbors` i dalje vraća najbliže odlomke čak i kada nijedan ne odgovara na pitanje. Pokušajte postaviti najveću udaljenost prije korištenja tih odlomaka:

1. Izradite označeni skup za kalibraciju s nekoliko pitanja na koja odgovaraju podaci iz lekcije, primjerice „Koju vrstu klasifikacije provodi perceptron?” i „O kojim se okvirima neuronskih mreža govori?”, te nekoliko namjerno nepovezanih pitanja, kao što su „Koji je glavni grad Japana?” i „Kako ispeći kruh od kiselog tijesta?” Provjerite izvorne odlomke kako biste potvrdili oznake.
2. Pretvorite svako pitanje u ugrađeni prikaz pomoću `create_embeddings`, postavite upit `nbrs.kneighbors([query_vector])` i zabilježite najbližu udaljenost (`distances[0][0]`) zajedno s oznakom. Usporedite udaljenosti i odaberite najveću na temelju ovih označenih primjera; moguće je preklapanje pa razmotrite i podržana pitanja koja su odbačena i nepodržana pitanja koja su prihvaćena.
3. Isprobajte odabranu najveću udaljenost na zasebnim podržanim i nepodržanim pitanjima koja nisu korištena za kalibraciju. Pregledajte dohvaćene odlomke i usporedite odluke s oznakama. Ako su rezultati loši, ponovno pregledajte skup za kalibraciju i ponovite procjenu na novim izdvojenim pitanjima.
4. Kao proširenje donjeg chatbota, povežite svaku vraćenu udaljenost s njezinim indeksom i uključite samo dijelove čija je udaljenost **manja od ili jednaka** vašoj najvećoj udaljenosti. Ako nijedan dio ne zadovoljava uvjet, vratite poruku kao što je „U dostavljenim dokumentima nema dovoljno dokaza za odgovor na ovo pitanje.” prije pozivanja modela. U suprotnom kao kontekst koristite samo dijelove koji zadovoljavaju uvjet.

Udaljenost je heuristika, a ne dokaz da odlomak odgovara na pitanje. Ponovno kalibrirajte najveću udaljenost ako se korpus ili ugrađeni prikazi promijene; nemojte ponovno koristiti prag izračunat prema drugoj mjeri udaljenosti ili sličnosti.

## Objedinjavanje svega

Posljednji je korak dodati naš LLM kako bismo dobivali odgovore utemeljene na našim podacima. Možemo ga implementirati na sljedeći način:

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

## Procjena naše aplikacije

### Mjerni pokazatelji procjene

- Kvaliteta odgovora, koja osigurava da zvuče prirodno, tečno i ljudski

- Utemeljenost u podacima: procjena je li odgovor proizašao iz dostavljenih dokumenata

- Relevantnost: procjena odgovara li odgovor postavljenom pitanju i je li povezan s njim

- Tečnost - ima li odgovor gramatičkog smisla

## Primjene RAG-a (generiranja proširenog dohvaćanjem) i vektorskih baza podataka

Postoje mnoge primjene u kojima RAG može poboljšati vašu aplikaciju, primjerice:

- Pitanja i odgovori: utemeljenje razgovora na podacima vaše tvrtke kako bi ih zaposlenici mogli koristiti za postavljanje pitanja.

- Sustavi za preporuke: možete izraditi sustav koji pronalazi vrijednosti najsličnije zadanim, primjerice filmove, restorane i mnoge druge.

- Usluge chatbota: možete pohraniti povijest razgovora i personalizirati razgovor na temelju korisničkih podataka.

- Pretraživanje slika na temelju vektorskih ugrađenih prikaza, korisno za prepoznavanje slika i otkrivanje anomalija.

## Sažetak

U ovoj smo lekciji obradili osnove RAG-a, od dodavanja podataka u aplikaciju do obrade upita i generiranja odgovora. Okviri kao što su Semantic Kernel i LangChain mogu pomoći u organizaciji cjevovoda za dohvaćanje. Ako je vašoj aplikaciji potreban agent koji odlučuje kada dohvatiti informacije ili pozvati druge alate, nastavite s lekcijom [Lekcija 17: Izrada agenata umjetne inteligencije](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), koja koristi Microsoft Agent Framework i Microsoft Foundry.

## Zadatak

Kako biste nastavili učiti o generiranju proširenom dohvaćanjem (RAG), možete izraditi:

- Izradite sučelje aplikacije pomoću okvira po vlastitom izboru

- Upotrijebite okvir LangChain ili Semantic Kernel i ponovno izradite svoju aplikaciju.

Čestitamo na završetku lekcije 👏.

## Učenje ne završava ovdje, nastavite putovanje

Nakon završetka ove lekcije pogledajte našu [kolekciju za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili proširivati svoje znanje o generativnoj umjetnoj inteligenciji!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->