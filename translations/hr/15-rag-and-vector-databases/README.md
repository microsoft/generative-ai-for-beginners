# Generiranje potpomognuto dohvaćanjem (RAG) i vektorske baze podataka

[![Generiranje potpomognuto dohvaćanjem (RAG) i vektorske baze podataka](../../../translated_images/hr/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

U lekciji o aplikacijama za pretraživanje ukratko smo naučili kako integrirati vlastite podatke u velike jezične modele (LLM-ove). U ovoj ćemo lekciji detaljnije razmotriti kako utemeljiti svoju aplikaciju LLM-a na vlastitim podacima, kako taj postupak funkcionira te koje se metode koriste za pohranu podataka, uključujući i ugradnje i tekst.

> **Video stiže uskoro**

## Uvod

U ovoj ćemo lekciji obraditi sljedeće:

- Uvod u RAG, što je to i zašto se koristi u umjetnoj inteligenciji (umjetnoj inteligenciji).

- Razumijevanje vektorskih baza podataka i izrada jedne za našu aplikaciju.

- Praktičan primjer integracije RAG-a u aplikaciju.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Objasniti važnost RAG-a za dohvaćanje i obradu podataka.

- Postaviti RAG aplikaciju i utemeljiti LLM na svojim podacima

- Učinkovito integrirati RAG i vektorske baze podataka u aplikacije koje upotrebljavaju LLM-ove.

## Naš scenarij: poboljšanje naših LLM-ova vlastitim podacima

U ovoj lekciji želimo dodati vlastite bilješke u obrazovnu startup-tvrtku kako bi chatbot mogao pružiti više informacija o različitim predmetima. Uz pomoć bilješki koje imamo, polaznici će moći bolje učiti i razumjeti različite teme, što će im olakšati ponavljanje gradiva za ispite. Za naš ćemo scenarij upotrijebiti:

- `Azure OpenAI:` LLM koji ćemo upotrijebiti za izradu chatbota

- `AI for beginners' lesson on Neural Networks`: to će biti podaci na kojima ćemo utemeljiti svoj LLM

- `Azure AI Search` i `Azure Cosmos DB:` vektorsku bazu podataka za pohranu podataka i izradu indeksa pretraživanja

Korisnici će moći izrađivati probne kvizove i kartice za ponavljanje gradiva iz svojih bilješki te sažimati bilješke u kratke preglede. Za početak pogledajmo što je RAG i kako funkcionira:

## Generiranje potpomognuto dohvaćanjem (RAG)

Chatbot koji pokreće LLM obrađuje korisničke upite i generira odgovore. Osmišljen je za interakciju s korisnicima o širokom rasponu tema. Međutim, njegovi su odgovori ograničeni kontekstom koji mu je pružen i podacima na kojima je izvorno treniran. Primjerice, GPT-4 ima datum prekida znanja u rujnu 2021., što znači da ne poznaje događaje koji su se zbili nakon tog razdoblja. Osim toga, podaci upotrijebljeni za treniranje LLM-ova ne uključuju povjerljive informacije poput osobnih bilješki ili priručnika za proizvod neke tvrtke.

### Kako funkcionira (generiranje potpomognuto dohvaćanjem) ?

![crtež koji prikazuje kako funkcionira RAG](../../../translated_images/hr/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Zamislite da želite implementirati chatbot koji izrađuje kvizove iz vaših bilješki. Za to će vam trebati veza s bazom znanja. Tu u pomoć priskače RAG. RAG funkcionira ovako:

- **Baza znanja:** Prije dohvaćanja te dokumente treba unijeti i predobraditi, obično tako da se veliki dokumenti podijele na manje dijelove, pretvore u tekstne ugradnje i pohrane u bazu podataka.

- **Korisnički upit:** korisnik postavlja pitanje

- **Dohvaćanje:** Kada korisnik postavi pitanje, model za ugradnje dohvaća relevantne informacije iz naše baze znanja kako bi pružio dodatni kontekst koji će se uključiti u upit.

- **Generiranje s proširenim kontekstom:** LLM poboljšava svoj odgovor na temelju dohvaćenih podataka. Tako se generirani odgovor ne temelji samo na podacima za prethodno treniranje, nego i na relevantnim informacijama iz dodanog konteksta. Dohvaćeni se podaci upotrebljavaju za proširenje odgovora LLM-a. LLM zatim vraća odgovor na korisnikovo pitanje.

![Dijagram koji prikazuje arhitekturu RAG-a](../../../translated_images/hr/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinira dohvaćivač i generator: upit se pretvara u vektor, uspoređuje s indeksom dokumenata radi pronalaženja relevantnih tekstnih odsječaka, a ti se odsječci prosljeđuju LLM-u kao kontekst, na temelju kojeg se generira odgovor. Dohvaćivač i generator mogu upotrebljavati različite modele; RAG ne zahtijeva transformator s arhitekturom enkoder-dekoder.

Dva pristupa implementaciji RAG-a prema predloženom radu: [Generiranje potpomognuto dohvaćanjem za NLP zadatke s mnogo znanja (obrada prirodnog jezika) zadaci](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) su:

- **_RAG-Sequence_** upotreba dohvaćenih dokumenata za predviđanje najboljeg mogućeg odgovora na korisnički upit

- **RAG-Token** upotreba dokumenata za generiranje sljedećeg tokena, a zatim njihovo dohvaćanje radi odgovora na korisnički upit

### Zašto upotrebljavati RAG? 

- **Bogatstvo informacija:** osigurava da su tekstni odgovori aktualni i ažurni. Stoga poboljšava izvedbu u zadacima specifičnima za određenu domenu pristupom internoj bazi znanja.

- Smanjuje izmišljanje informacija upotrebom **provjerljivih podataka** iz baze znanja za pružanje konteksta korisničkim upitima.

- Rješenje je **isplativo** jer je ekonomičnije od finog podešavanja LLM-a

## Izrada baze znanja

Naša se aplikacija temelji na našim osobnim podacima, odnosno lekciji o neuronskim mrežama iz kurikuluma AI for Beginners.

### Vektorske baze podataka

Za razliku od tradicionalnih baza podataka, vektorska je baza podataka specijalizirana za pohranu, upravljanje i pretraživanje ugrađenih vektora. U njoj se pohranjuju brojčani prikazi dokumenata. Pretvaranje podataka u brojčane ugradnje olakšava našem sustavu umjetne inteligencije njihovo razumijevanje i obradu.

Budući da broj ulaznih tokena u LLM-ovima ima ograničenje, dokumente prije ugradnje dijelimo na odsječke. Kada korisnik postavi pitanje, ugradnje koje su najsličnije upitu pomažu pronaći relevantne tekstne odsječke, koji se zatim vraćaju zajedno s upitom. Dijeljenje na odsječke smanjuje i broj tokena koji se prosljeđuju LLM-u, pa time može smanjiti troškove.

Među popularnim vektorskim bazama podataka nalaze se Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant i DeepLake. Model Azure Cosmos DB možete izraditi pomoću Azure CLI-ja sljedećom naredbom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od teksta do ugradnji

Prije pohrane podataka morat ćemo ih pretvoriti u vektorske ugradnje. Ako radite s velikim dokumentima ili dugačkim tekstovima, možete ih podijeliti na odsječke prema upitima koje očekujete. Odsječke možete izrađivati na razini rečenica ili odlomaka. Budući da se značenje odsječka izvodi iz riječi koje ga okružuju, možete mu dodati dodatni kontekst, primjerice naslov dokumenta ili dio teksta koji mu prethodi ili slijedi. Podatke možete podijeliti na odsječke ovako:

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

Nakon podjele možemo ugraditi tekst pomoću različitih modela za ugradnje. Među modelima koje možete upotrijebiti nalaze se word2vec, ada-002 tvrtke OpenAI, Azure Computer Vision i mnogi drugi. Odabir modela ovisit će o jezicima koje upotrebljavate, vrsti kodiranog sadržaja (tekst/slike/zvuk), veličini ulaza koji može kodirati i duljini izlazne ugradnje.

Primjer ugrađenog teksta pomoću modela `text-embedding-ada-002` tvrtke OpenAI je:
![ugradnja riječi mačka](../../../translated_images/hr/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Dohvaćanje i vektorsko pretraživanje

Kada korisnik postavi pitanje, dohvaćivač ga pretvara u vektor pomoću kodera upita, a zatim pretražuje indeks dokumenata kako bi pronašao relevantne vektore u dokumentima koji su povezani s ulazom. Nakon toga pretvara i ulazni vektor i vektore dokumenata u tekst te ih prosljeđuje LLM-u.

### Dohvaćanje

Dohvaćanje se odvija kada sustav pokušava brzo pronaći dokumente iz indeksa koji zadovoljavaju kriterije pretraživanja. Cilj je dohvaćivača pronaći dokumente koji će poslužiti za pružanje konteksta i utemeljenje LLM-a na vašim podacima.

Postoji nekoliko načina pretraživanja naše baze podataka, primjerice:

- **Pretraživanje po ključnim riječima** – upotrebljava se za tekstno pretraživanje

- **Vektorsko pretraživanje** – pretvara dokumente iz teksta u vektorske prikaze pomoću modela za ugradnje, što omogućuje **semantičko pretraživanje** na temelju značenja riječi. Dohvaćanje se provodi upitom nad dokumentima čiji su vektorski prikazi najbliži korisničkom pitanju.

- **Hibridno pretraživanje** – kombinacija pretraživanja po ključnim riječima i vektorskog pretraživanja.

Izazov pri dohvaćanju nastaje kada u bazi podataka nema odgovora sličnog upitu. Sustav će tada vratiti najbolje informacije koje može pronaći. No, možete primijeniti strategije poput postavljanja najveće udaljenosti za relevantnost ili hibridnog pretraživanja koje kombinira ključne riječi i vektorsko pretraživanje. U ovoj ćemo lekciji upotrijebiti hibridno pretraživanje, kombinaciju vektorskog pretraživanja i pretraživanja po ključnim riječima. Podatke ćemo pohraniti u podatkovni okvir sa stupcima koji sadrže odsječke i njihove ugradnje.

### Sličnost vektora

Dohvaćivač će u bazi znanja tražiti ugradnje koje su blizu jedna drugoj — najbliže susjede — jer predstavljaju slične tekstove. U ovom se scenariju korisnički upit najprije ugrađuje, a zatim uspoređuje sa sličnim ugradnjama. Najčešća mjera za usporedbu sličnosti vektora jest kosinusna sličnost, koja se temelji na kutu između dvaju vektora.

Ostale mjere sličnosti uključuju euklidsku udaljenost, odnosno duljinu pravca između krajnjih točaka vektora, te skalarni umnožak, koji mjeri zbroj umnožaka odgovarajućih elemenata dvaju vektora.

### Indeks pretraživanja

Za dohvaćanje ćemo prije pretraživanja morati izraditi indeks pretraživanja za našu bazu znanja. Indeks pohranjuje naše ugradnje i može brzo dohvatiti najsličnije odsječke, čak i u velikoj bazi podataka. Indeks možemo izraditi lokalno pomoću:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Ponovno rangiranje

Nakon upita prema bazi podataka možda ćete rezultate morati poredati od najrelevantnijih prema manje relevantnima. LLM za ponovno rangiranje upotrebljava strojno učenje kako bi poboljšao relevantnost rezultata pretraživanja i poredio ih prema relevantnosti. Azure AI Search automatski obavlja ponovno rangiranje pomoću semantičkog alata za ponovno rangiranje. Primjer rada ponovnog rangiranja na temelju najbližih susjeda:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Neobvezna vježba: odbacivanje pitanja bez potkrepljujućih odlomaka

Gornji indeks upotrebljava zadanu euklidsku udaljenost: **manje udaljenosti su bolje**. `kneighbors` i dalje vraća najbliže odlomke čak i kada nijedan ne odgovara na pitanje. Pokušajte postaviti najveću udaljenost prije upotrebe tih odlomaka:

1. Izradite označeni skup za kalibraciju koji sadrži nekoliko pitanja na koja podaci iz lekcije daju odgovor, primjerice „Kakvu vrstu klasifikacije provodi perceptron?” i „Koji se okviri za neuronske mreže spominju?”, te nekoliko pitanja na koja namjerno nema odgovora, primjerice „Koji je glavni grad Japana?” i „Kako ispeći kruh s kiselim tijestom?”. Provjerite izvorne odlomke kako biste potvrdili oznake.
2. Ugradite svako pitanje pomoću `create_embeddings`, upita `nbrs.kneighbors([query_vector])`, a zatim zabilježite najbližu udaljenost (`distances[0][0]`) uz njegovu oznaku. Usporedite udaljenosti i na temelju ovih označenih primjera odaberite najveću dopuštenu udaljenost. Rezultati se mogu preklapati, pa uzmite u obzir i odbijena pitanja s odgovorom i prihvaćena pitanja bez odgovora.
3. Ispitajte odabranu najveću udaljenost na zasebnim pitanjima s odgovorom i bez odgovora koja nisu upotrijebljena za kalibraciju. Pregledajte dohvaćene odlomke i usporedite odluke s oznakama. Ako su rezultati loši, ponovno pregledajte skup za kalibraciju i ponovite procjenu na novim izdvojenim pitanjima.
4. Kao proširenje donjeg chatbota, povežite svaku vraćenu udaljenost s njezinim indeksom i uključite samo odsječke čija je udaljenost **manja ili jednaka** vašoj najvećoj dopuštenoj udaljenosti. Ako nijedan odsječak ne zadovoljava taj uvjet, prije pozivanja modela vratite poruku poput „U priloženim dokumentima nema dovoljno dokaza za odgovor na ovo pitanje.” U suprotnom upotrijebite samo odsječke koji zadovoljavaju uvjet kao kontekst.

Udaljenost je heuristika, a ne dokaz da odlomak odgovara na pitanje. Ponovno kalibrirajte najveću dopuštenu udaljenost ako se korpus ili ugradnje promijene; nemojte ponovno upotrebljavati prag izračunat drugom mjerom udaljenosti ili sličnosti.

## Povežimo sve u cjelinu

Posljednji je korak uključiti naš LLM kako bismo dobili odgovore utemeljene na našim podacima. To možemo implementirati ovako:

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

## Procjena naše aplikacije

### Mjerne vrijednosti za procjenu

- Kvaliteta isporučenih odgovora: procijenite zvuče li prirodno, tečno i ljudski

- Utemeljenost u podacima: procijenite je li odgovor proizašao iz priloženih dokumenata

- Relevantnost: procijenite odgovara li odgovor postavljenom pitanju i je li povezan s njim

- Tečnost – ima li odgovor gramatičkog smisla

## Primjene RAG-a (generiranja potpomognutog dohvaćanjem) i vektorskih baza podataka

Postoji mnogo različitih slučajeva primjene u kojima RAG može poboljšati vašu aplikaciju, primjerice:

- Pitanja i odgovori: utemeljite razgovor na podacima svoje tvrtke kako bi zaposlenici mogli postavljati pitanja.

- Sustavi preporuka: možete izraditi sustav koji pronalazi najsličnije vrijednosti, primjerice filmove, restorane i mnoge druge sadržaje.

- Chatbot usluge: možete pohraniti povijest razgovora i prilagoditi razgovor korisničkim podacima.

- Pretraživanje slika na temelju vektorskih ugradnji, korisno za prepoznavanje slika i otkrivanje anomalija.

## Sažetak

U ovoj smo lekciji obradili osnove RAG-a, od dodavanja podataka u aplikaciju do obrade upita i generiranja odgovora. Okviri kao što su Semantic Kernel i LangChain mogu pomoći u organizaciji cjevovoda za dohvaćanje. Ako vašoj aplikaciji treba agent koji će odlučivati kada dohvaćati informacije ili pozivati druge alate, nastavite s [Lekcijom 17: Izrada agenata umjetne inteligencije](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), u kojoj se upotrebljavaju Microsoft Agent Framework i Microsoft Foundry.

## Zadatak

Kako biste nastavili učiti o generiranju potpomognutom dohvaćanjem (RAG-u) možete izraditi:

- Izradite sučelje aplikacije koristeći okvir po vlastitom izboru

- Upotrijebite okvir LangChain ili Semantic Kernel i ponovno izradite svoju aplikaciju.

Čestitamo na završetku lekcije 👏.

## Učenje se ovdje ne zaustavlja, nastavite svoje putovanje

Nakon završetka ove lekcije pogledajte našu zbirku [za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili usavršavati svoje znanje o generativnoj umjetnoj inteligenciji!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->