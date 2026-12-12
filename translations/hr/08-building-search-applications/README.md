# Izrada aplikacija za pretraživanje

[![Uvod u generativnu umjetnu inteligenciju i velike jezične modele](../../../translated_images/hr/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknite gornju sliku da biste pogledali videozapis ove lekcije_

LLM-ovi nisu samo chatbotovi i generiranje teksta. Pomoću embeddinga moguće je izraditi i aplikacije za pretraživanje. Embeddingi su numerički prikazi podataka, poznati i kao vektori, a mogu se upotrebljavati za semantičko pretraživanje podataka.

U ovoj ćete lekciji izraditi aplikaciju za pretraživanje za našu obrazovnu startup organizaciju. Riječ je o neprofitnoj organizaciji koja učenicima u zemljama u razvoju pruža besplatno obrazovanje. Naša organizacija ima velik broj YouTube videozapisa koje učenici mogu upotrebljavati za učenje o umjetnoj inteligenciji. Želi izraditi aplikaciju koja učenicima omogućuje da pronađu YouTube videozapis upisivanjem pitanja.

Primjerice, učenik može upisati „Što su Jupyter Notebooks?” ili „Što je Azure ML?”, a aplikacija za pretraživanje vratit će popis YouTube videozapisa relevantnih za pitanje. Još bolje, aplikacija će vratiti poveznicu na mjesto u videozapisu na kojem se nalazi odgovor.

## Uvod

U ovoj ćemo lekciji obraditi sljedeće:

- Semantičko pretraživanje i pretraživanje po ključnim riječima.
- Što su tekstualni embeddingi.
- Izrada indeksa tekstualnih embeddinga.
- Pretraživanje indeksa tekstualnih embeddinga.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Razlikovati semantičko pretraživanje od pretraživanja po ključnim riječima.
- Objasniti što su tekstualni embeddingi.
- Izraditi aplikaciju koja upotrebljava embeddinge za pretraživanje podataka.

## Zašto izraditi aplikaciju za pretraživanje?

Izradom aplikacije za pretraživanje naučit ćete kako upotrebljavati embeddinge za pretraživanje podataka. Naučit ćete i kako izraditi aplikaciju koju učenici mogu upotrebljavati za brzo pronalaženje informacija.

Lekcija obuhvaća indeks embeddinga koji sadrži transkripte s YouTube kanala Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube. AI Show YouTube je kanal na kojem možete učiti o umjetnoj inteligenciji i strojnom učenju. Indeks embeddinga sadrži embeddinge za svaki YouTube transkript do listopada 2023. Indeks embeddinga upotrijebit ćete za izradu aplikacije za pretraživanje za našu organizaciju. Aplikacija vraća poveznicu na mjesto u videozapisu na kojem se nalazi odgovor na pitanje. To je odličan način da učenici brzo pronađu potrebne informacije.

Slijedi primjer semantičkog upita za pitanje „Može li se koristiti RStudio s Azure ML-om?”. Pogledajte YouTube URL: vidjet ćete da sadrži vremensku oznaku koja vodi do mjesta u videozapisu na kojem se nalazi odgovor na pitanje.

![Semantički upit za pitanje „Može li se koristiti RStudio s Azure ML-om?”](../../../translated_images/hr/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Što je semantičko pretraživanje?

Možda se pitate što je semantičko pretraživanje. Semantičko pretraživanje tehnika je pretraživanja koja upotrebljava semantiku, odnosno značenje riječi u upitu, kako bi vratila relevantne rezultate.

Evo primjera semantičkog pretraživanja. Recimo da želite kupiti automobil. Možda biste pretraživali izraz „moj automobil iz snova”, a semantičko pretraživanje razumije da ne `dreaming` sanjate o automobilu, već želite kupiti svoj `ideal` automobil. Semantičko pretraživanje razumije vašu namjeru i vraća relevantne rezultate. Alternativa je `keyword search` koje bi doslovno pretraživalo snove o automobilima i često vraćalo nerelevantne rezultate.

## Što su tekstualni embeddingi?

[Tekstualni embeddingi](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) tehnika su prikaza teksta koja se upotrebljava u području [obrade prirodnog jezika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Tekstualni embeddingi semantički su numerički prikazi teksta. Embeddingi služe za prikaz podataka na način koji stroj može lako razumjeti. Postoji mnogo modela za izradu tekstualnih embeddinga; u ovoj ćemo se lekciji usredotočiti na generiranje embeddinga pomoću embedding modela OpenAI.

Evo primjera: zamislite da se sljedeći tekst nalazi u transkriptu jedne od epizoda YouTube kanala AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Tekst bismo proslijedili API-ju OpenAI Embedding, koji bi vratio sljedeći embedding sastavljen od 1536 brojeva, odnosno vektor. Svaki broj u vektoru predstavlja drukčiji aspekt teksta. Radi jednostavnosti, evo prvih 10 brojeva u vektoru.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kako se izrađuje indeks embeddinga?

Indeks embeddinga za ovu lekciju izrađen je nizom Python skripti. Skripte i upute pronaći ćete u datoteci [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) u mapi 'scripts` za ovu lekciju. Ne morate pokretati te skripte da biste dovršili lekciju jer vam je indeks embeddinga već dostupan.

Skripte izvode sljedeće radnje:

1. Preuzima se transkript svakog YouTube videozapisa s popisa za reprodukciju [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Pomoću [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)pokušava se izdvojiti ime govornika iz prvih 3 minute YouTube transkripta. Ime govornika za svaki videozapis pohranjuje se u indeks embeddinga pod nazivom `embedding_index_3m.json`.
3. Zatim se tekst transkripta dijeli na **tekstualne segmente od 3 minute**. Segment obuhvaća oko 20 riječi koje se preklapaju sa sljedećim segmentom kako bi se osiguralo da embedding segmenta nije odrezan te da se pruži bolji kontekst za pretraživanje.
4. Svaki se tekstualni segment zatim prosljeđuje API-ju OpenAI Chat kako bi se tekst sažeo u 60 riječi. Sažetak se također pohranjuje u indeks embeddinga `embedding_index_3m.json`.
5. Na kraju se tekst segmenta prosljeđuje API-ju OpenAI Embedding. API vraća vektor od 1536 brojeva koji predstavljaju semantičko značenje segmenta. Segment i OpenAI embedding vektor pohranjuju se u indeks embeddinga `embedding_index_3m.json`.

### Vektorske baze podataka

Radi jednostavnosti lekcije, indeks embeddinga pohranjen je u JSON datoteci pod nazivom `embedding_index_3m.json` i učitava se u Pandas DataFrame. Međutim, u produkcijskom okruženju indeks embeddinga pohranjivao bi se u vektorskoj bazi podataka kao što su [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), da navedemo samo neke.

## Razumijevanje kosinusne sličnosti

Naučili smo o tekstualnim embeddingima; sljedeći je korak naučiti kako ih upotrebljavati za pretraživanje podataka, a posebice kako pomoću kosinusne sličnosti pronaći embeddinge najsličnije zadanom upitu.

### Što je kosinusna sličnost?

Kosinusna sličnost mjera je sličnosti između dvaju vektora; čut ćete i naziv `nearest neighbor search`. Da biste proveli pretraživanje prema kosinusnoj sličnosti, morate _vektorizirati_ tekst _upita_ pomoću API-ja OpenAI Embedding. Zatim izračunajte _kosinusnu sličnost_ između vektora upita i svakog vektora u indeksu embeddinga. Imajte na umu da indeks embeddinga sadrži vektor za svaki tekstualni segment YouTube transkripta. Na kraju sortirajte rezultate prema kosinusnoj sličnosti; tekstualni segmenti s najvećom kosinusnom sličnošću najsličniji su upitu.

S matematičkog gledišta, kosinusna sličnost mjeri kosinus kuta između dvaju vektora projiciranih u višedimenzionalnom prostoru. To je mjerenje korisno jer dva dokumenta mogu biti udaljena prema euklidskoj udaljenosti zbog svoje veličine, ali svejedno imati manji kut između sebe, a time i veću kosinusnu sličnost. Više informacija o jednadžbama kosinusne sličnosti potražite u članku [Kosinusna sličnost](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Izrada prve aplikacije za pretraživanje

Zatim ćemo naučiti kako izraditi aplikaciju za pretraživanje pomoću embeddinga. Aplikacija će učenicima omogućiti da pronađu videozapis upisivanjem pitanja. Vratit će popis videozapisa relevantnih za pitanje, kao i poveznicu na mjesto u videozapisu na kojem se nalazi odgovor.

Za ovo rješenje upotrijebite Python 3.12 ili noviju verziju; za novo okruženje preporučuje se Python 3.14.11. Slijedite [vodič za lokalno postavljanje](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) u sustavu Windows, macOS ili Linux te instalirajte preduvjete ove lekcije u zasebno okruženje.

## Zadatak – izrada aplikacije za pretraživanje kako bi se učenicima omogućilo

Na početku ove lekcije predstavili smo našu startup organizaciju. Sada je vrijeme da učenicima omogućimo izradu aplikacije za pretraživanje koju će upotrebljavati za svoje provjere znanja.

U ovom ćete zadatku izraditi usluge Azure OpenAI koje će se upotrebljavati za izradu aplikacije za pretraživanje. Izradit ćete sljedeće usluge Azure OpenAI. Za dovršetak zadatka trebat će vam pretplata na Azure.

### Pokrenite Azure Cloud Shell

1. Prijavite se na [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Odaberite ikonu Cloud Shell u gornjem desnom kutu portala Azure.
3. Odaberite **Bash** kao vrstu okruženja.

#### Izradite grupu resursa

> U ovim se uputama koristi grupa resursa pod nazivom „semantic-video-search” u regiji East US.
> Možete promijeniti naziv grupe resursa, no ako mijenjate lokaciju resursa,
> provjerite [tablicu dostupnosti modela](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Izradite resurs usluge Azure OpenAI

U usluzi Azure Cloud Shell pokrenite sljedeću naredbu da biste izradili resurs usluge Azure OpenAI.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Dohvatite krajnju točku i ključeve za upotrebu u ovoj aplikaciji

U usluzi Azure Cloud Shell pokrenite sljedeće naredbe da biste dohvatili krajnju točku i ključeve resursa usluge Azure OpenAI.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Implementirajte embedding model OpenAI

U usluzi Azure Cloud Shell pokrenite sljedeću naredbu da biste implementirali embedding model OpenAI.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Rješenje

Otvorite [bilježnicu s rješenjem](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) u GitHub Codespacesu i slijedite upute u Jupyter bilježnici.

Kada pokrenete bilježnicu, od vas će se zatražiti da unesete upit. Okvir za unos izgledat će ovako:

![Okvir za unos u koji korisnik upisuje upit](../../../translated_images/hr/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Odlično!! Nastavite učiti

Nakon što dovršite ovu lekciju, pogledajte našu [zbirku sadržaja za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 9, u kojoj ćemo pogledati kako [izraditi aplikacije za generiranje slika](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->