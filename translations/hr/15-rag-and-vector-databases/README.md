# Generiranje potpomognuto dohvaćanjem (RAG) i vektorske baze podataka

[![Generiranje potpomognuto dohvaćanjem (RAG) i vektorske baze podataka](../../../translated_images/hr/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

U lekciji o aplikacijama za pretraživanje ukratko smo naučili kako integrirati vlastite podatke u velike jezične modele (LLM-ove). U ovoj ćemo lekciji detaljnije obraditi koncepte utemeljenja podataka u vašoj LLM aplikaciji, mehaniku tog procesa i metode pohrane podataka, uključujući ugrađene prikaze i tekst.

> **Video uskoro**

## Uvod

U ovoj ćemo lekciji obraditi sljedeće:

- Uvod u RAG, što je to i zašto se upotrebljava u umjetnoj inteligenciji (AI).

- Razumijevanje vektorskih baza podataka i stvaranje jedne za našu aplikaciju.

- Praktičan primjer integracije RAG-a u aplikaciju.

## Ciljevi učenja

Nakon dovršetka ove lekcije moći ćete:

- Objasniti važnost RAG-a u dohvaćanju i obradi podataka.

- Postaviti RAG aplikaciju i utemeljiti LLM na vlastitim podacima

- Učinkovito integrirati RAG i vektorske baze podataka u LLM aplikacije.

## Naš scenarij: obogaćivanje naših LLM-ova vlastitim podacima

U ovoj lekciji želimo dodati vlastite bilješke obrazovnom startupu kako bi chatbot mogao dobiti više informacija o različitim predmetima. Koristeći se bilješkama koje imamo, učenici će moći bolje učiti i razumjeti različite teme, što će im olakšati ponavljanje gradiva za ispite. Za izradu našeg scenarija upotrijebit ćemo:

- `Azure OpenAI:` LLM koji ćemo upotrijebiti za izradu chatbota

- `AI for beginners' lesson on Neural Networks`: to će biti podaci na kojima ćemo utemeljiti naš LLM

- `Azure AI Search` i `Azure Cosmos DB:` vektorsku bazu podataka za pohranu naših podataka i izradu indeksa za pretraživanje

Korisnici će moći izrađivati kvizove za vježbu i kartice za ponavljanje na temelju svojih bilješki te sažeti te bilješke u kratke preglede. Za početak pogledajmo što je RAG i kako funkcionira:

## Generiranje potpomognuto dohvaćanjem (RAG)

Chatbot pokretan LLM-om obrađuje korisničke upite kako bi generirao odgovore. Osmišljen je tako da bude interaktivan i komunicira s korisnicima o širokom rasponu tema. Međutim, njegovi su odgovori ograničeni pruženim kontekstom i temeljnim podacima za treniranje. Primjerice, GPT-4 ima datum završetka obuhvaćenog znanja u rujnu 2021., što znači da ne poznaje događaje koji su se zbili nakon tog razdoblja. Osim toga, podaci korišteni za treniranje LLM-ova ne uključuju povjerljive informacije poput osobnih bilješki ili priručnika za proizvode neke tvrtke.

### Kako funkcioniraju RAG sustavi (generiranje potpomognuto dohvaćanjem)

![crtež koji prikazuje kako funkcioniraju RAG sustavi](../../../translated_images/hr/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Pretpostavimo da želite implementirati chatbot koji izrađuje kvizove iz vaših bilješki; trebat će vam veza s bazom znanja. Tu RAG priskače u pomoć. RAG sustavi funkcioniraju na sljedeći način:

- **Baza znanja:** prije dohvaćanja te je dokumente potrebno unijeti i unaprijed obraditi, obično tako da se veliki dokumenti razdijele na manje odsječke, pretvore u tekstne ugrađene prikaze i pohrane u bazu podataka.

- **Korisnički upit:** korisnik postavlja pitanje

- **Dohvaćanje:** kada korisnik postavi pitanje, model za ugrađivanje dohvaća relevantne informacije iz naše baze znanja kako bi pružio dodatni kontekst koji će biti uključen u upit.

- **Prošireno generiranje:** LLM poboljšava svoj odgovor na temelju dohvaćenih podataka. Time se omogućuje da generirani odgovor ne bude utemeljen samo na podacima za treniranje, nego i na relevantnim informacijama iz dodanog konteksta. Dohvaćeni se podaci upotrebljavaju za obogaćivanje odgovora LLM-a. LLM zatim vraća odgovor na korisnikovo pitanje.

![Dijagram koji prikazuje arhitekturu RAG-a](../../../translated_images/hr/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinira dohvatitelj i generator: upit se pretvara u vektor, uspoređuje s indeksom dokumenata kako bi se pronašli relevantni tekstni odsječci, a ti se odsječci prosljeđuju LLM-u kao kontekst, koji generira odgovor. Dohvatitelj i generator mogu upotrebljavati različite modele; RAG ne zahtijeva enkoder-dekoder transformator.

Dva pristupa implementaciji RAG-a prema predloženom radu: [Generiranje potpomognuto dohvaćanjem za zadatke obrade prirodnog jezika (NLP) koji zahtijevaju opsežno znanje](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst):

- **_RAG-Sequence_** upotrebljava dohvaćene dokumente za predviđanje najboljeg mogućeg odgovora na korisnički upit

- **RAG-Token** upotrebljava dokumente za generiranje sljedećeg tokena, a zatim ih dohvaća kako bi odgovorio na korisnički upit

### Zašto biste upotrebljavali RAG sustave? 

- **Bogate informacije:** osigurava da su tekstni odgovori ažurni i aktualni. Stoga poboljšava učinkovitost u zadacima specifičnima za određenu domenu pristupom internoj bazi znanja.

- Smanjuje izmišljanje informacija upotrebom **provjerljivih podataka** u bazi znanja za pružanje konteksta korisničkim upitima.

- **Isplativ je** jer je ekonomičniji od finog podešavanja LLM-a

## Izrada baze znanja

Naša se aplikacija temelji na našim osobnim podacima, tj. lekciji o neuronskim mrežama iz kurikuluma AI for Beginners.

### Vektorske baze podataka

Za razliku od tradicionalnih baza podataka, vektorska je baza podataka specijalizirana baza namijenjena pohrani, upravljanju i pretraživanju ugrađenih vektora. Ona pohranjuje numeričke prikaze dokumenata. Pretvaranje podataka u numeričke ugrađene prikaze olakšava našem sustavu umjetne inteligencije razumijevanje i obradu podataka.

Budući da LLM-ovi imaju ograničenje broja ulaznih tokena, dokumente prije ugrađivanja dijelimo na odsječke. Kada korisnik postavi pitanje, ugrađeni prikazi najsličniji upitu prepoznaju relevantne tekstne odsječke koji se vraćaju zajedno s upitom. Dijeljenje na odsječke također smanjuje broj tokena koji se prosljeđuju LLM-u pa stoga može smanjiti troškove.

Neke popularne vektorske baze podataka uključuju Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant i DeepLake. Model Azure Cosmos DB možete izraditi pomoću Azure CLI-ja sljedećom naredbom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od teksta do ugrađenih prikaza

Prije pohrane podataka morat ćemo ih pretvoriti u vektorske ugrađene prikaze. Ako radite s velikim dokumentima ili dugim tekstovima, možete ih podijeliti na odsječke na temelju upita koje očekujete. Dijeljenje na odsječke može se obaviti na razini rečenice ili odlomka. Budući da se značenje odsječka izvodi iz okolnih riječi, možete mu dodati dodatni kontekst, primjerice naslov dokumenta ili dio teksta prije ili nakon odsječka. Podatke možete podijeliti na odsječke ovako:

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

Nakon dijeljenja na odsječke tekst možemo ugraditi pomoću različitih modela za ugrađivanje. Među modelima koje možete upotrijebiti su word2vec, ada-002 tvrtke OpenAI, Azure Computer Vision i mnogi drugi. Odabir modela ovisit će o jezicima koje upotrebljavate, vrsti sadržaja koji se kodira (tekst/slike/zvuk), veličini ulaza koji može kodirati i duljini izlaznog ugrađenog prikaza.

Primjer ugrađenog teksta pomoću modela `text-embedding-ada-002` tvrtke OpenAI:
![ugrađeni prikaz riječi mačka](../../../translated_images/hr/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Dohvaćanje i vektorsko pretraživanje

Kada korisnik postavi pitanje, dohvatitelj ga pretvara u vektor pomoću kodera upita, a zatim pretražuje indeks dokumenata kako bi pronašao relevantne vektore u dokumentima koji su povezani s ulazom. Nakon toga pretvara i ulazni vektor i vektore dokumenata u tekst te ih prosljeđuje LLM-u.

### Dohvaćanje

Dohvaćanje se odvija kada sustav pokušava brzo pronaći dokumente iz indeksa koji zadovoljavaju kriterije pretraživanja. Cilj je dohvatitelja pronaći dokumente koji će poslužiti za pružanje konteksta i utemeljenje LLM-a na vašim podacima.

U našoj bazi podataka možemo pretraživati na nekoliko načina, primjerice:

- **Pretraživanje ključnih riječi** - upotrebljava se za pretraživanje teksta

- **Vektorsko pretraživanje** - pretvara dokumente iz teksta u vektorske prikaze pomoću modela za ugrađivanje, što omogućuje **semantičko pretraživanje** na temelju značenja riječi. Dohvaćanje se obavlja upitom nad dokumentima čiji su vektorski prikazi najbliži korisničkom pitanju.

- **Hibridno pretraživanje** - kombinacija pretraživanja ključnih riječi i vektorskog pretraživanja.

Izazov pri dohvaćanju javlja se kada u bazi podataka nema sličnog odgovora na upit; sustav će tada vratiti najbolje informacije koje može pronaći. Međutim, možete primijeniti taktike poput postavljanja najveće udaljenosti za relevantnost ili upotrebe hibridnog pretraživanja koje kombinira pretraživanje ključnih riječi i vektorsko pretraživanje. U ovoj ćemo lekciji upotrijebiti hibridno pretraživanje, kombinaciju vektorskog pretraživanja i pretraživanja ključnih riječi. Podatke ćemo pohraniti u podatkovni okvir sa stupcima koji sadrže odsječke i ugrađene prikaze.

### Vektorska sličnost

Dohvatitelj će u bazi znanja potražiti ugrađene prikaze koji su blizu jedan drugome — najbliže susjede — jer predstavljaju slične tekstove. U ovom se scenariju korisnički upit najprije ugrađuje, a zatim uspoređuje sa sličnim ugrađenim prikazima. Najčešća mjera za usporedbu vektorske sličnosti jest kosinusna sličnost, koja se temelji na kutu između dvaju vektora.

Druge mjere koje možemo upotrijebiti za mjerenje sličnosti uključuju euklidsku udaljenost, odnosno duljinu pravca između krajnjih točaka vektora, i skalarni produkt, koji mjeri zbroj umnožaka odgovarajućih elemenata dvaju vektora.

### Indeks pretraživanja

Pri dohvaćanju ćemo prije pretraživanja morati izraditi indeks pretraživanja za bazu znanja. Indeks će pohranjivati naše ugrađene prikaze i može brzo dohvatiti najsličnije odsječke čak i iz velike baze podataka. Indeks možemo izraditi lokalno pomoću:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Ponovno rangiranje

Nakon upita prema bazi podataka možda ćete morati razvrstati rezultate prema relevantnosti. LLM za ponovno rangiranje upotrebljava strojno učenje kako bi poboljšao relevantnost rezultata pretraživanja, poredavši ih od najrelevantnijih. Azure AI Search automatski obavlja ponovno rangiranje pomoću semantičkog ponovnog rangiranja. Primjer ponovnog rangiranja pomoću najbližih susjeda:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Sve zajedno

Posljednji je korak uključiti naš LLM kako bismo mogli dobivati odgovore utemeljene na našim podacima. Možemo to implementirati ovako:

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

## Vrednovanje naše aplikacije

### Metrike vrednovanja

- Kvaliteta odgovora: provjerava se zvuče li prirodno, tečno i ljudski

- Utemeljenost na podacima: procjenjuje se je li odgovor proizašao iz priloženih dokumenata

- Relevantnost: procjenjuje se odgovara li odgovor postavljenom pitanju i je li povezan s njim

- Tečnost - provjerava se ima li odgovor gramatičkog smisla

## Slučajevi upotrebe RAG-a (generiranja potpomognutog dohvaćanjem) i vektorskih baza podataka

Postoji mnogo različitih slučajeva upotrebe u kojima RAG može poboljšati vašu aplikaciju, primjerice:

- Pitanja i odgovori: utemeljenje razgovora na podacima vaše tvrtke kako bi zaposlenici mogli postavljati pitanja.

- Sustavi preporuka: možete izraditi sustav koji pronalazi najsličnije vrijednosti, npr. filmove, restorane i još mnogo toga.

- Usluge chatbota: možete pohraniti povijest razgovora i personalizirati razgovor na temelju korisničkih podataka.

- Pretraživanje slika na temelju vektorskih ugrađenih prikaza, korisno za prepoznavanje slika i otkrivanje anomalija.

## Sažetak

U ovoj su lekciji obrađene osnove RAG-a, od dodavanja podataka u aplikaciju do obrade upita i generiranja odgovora. Okviri kao što su Semantic Kernel i LangChain mogu pomoći u organizaciji cjevovoda za dohvaćanje. Ako vašoj aplikaciji treba agent koji odlučuje kada dohvatiti informacije ili pozvati druge alate, nastavite s [Lekcijom 17: Izrada AI agenata](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), koja upotrebljava Microsoft Agent Framework i Microsoft Foundry.

## Zadatak

Kako biste nastavili učiti o generiranju potpomognutom dohvaćanjem (RAG), možete izraditi:

- Izradite sučelje aplikacije koristeći se okvirom po vlastitom izboru

- Upotrijebite okvir LangChain ili Semantic Kernel i ponovno izradite svoju aplikaciju.

Čestitamo na dovršetku lekcije 👏.

## Učenje se ovdje ne zaustavlja, nastavite putovanje

Nakon dovršetka ove lekcije posjetite našu [zbirku materijala za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili širiti svoje znanje o generativnoj umjetnoj inteligenciji!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->