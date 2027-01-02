# Izrada aplikacija za pretraživanje

[![Uvod u generativnu umjetnu inteligenciju i velike jezične modele](../../../translated_images/hr/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknite gornju sliku da biste pogledali videozapis ove lekcije_

LLM-ovi su više od chatbotova i generiranja teksta. Pomoću vektorskih prikaza moguće je izraditi i aplikacije za pretraživanje. Vektorski prikazi numerički su prikazi podataka, poznati i kao vektori, a mogu se upotrebljavati za semantičko pretraživanje podataka.

U ovoj ćete lekciji izraditi aplikaciju za pretraživanje za našu obrazovnu startup organizaciju. Naša je organizacija neprofitna i učenicima u zemljama u razvoju pruža besplatno obrazovanje. Imamo velik broj videozapisa na YouTubeu koje učenici mogu upotrebljavati za učenje o umjetnoj inteligenciji. Želimo izraditi aplikaciju za pretraživanje koja učenicima omogućuje da pronađu videozapis na YouTubeu upisivanjem pitanja.

Primjerice, učenik bi mogao upisati „Što su Jupyterove bilježnice?” ili „Što je Azure ML?” Aplikacija za pretraživanje vratila bi popis videozapisa na YouTubeu relevantnih za pitanje. Još bolje, vratila bi i poveznicu na mjesto u videozapisu na kojem se nalazi odgovor.

## Uvod

U ovoj ćemo lekciji obraditi:

- Semantičko pretraživanje i pretraživanje po ključnim riječima.
- Što su tekstualni vektorski prikazi.
- Izradu indeksa tekstualnih vektorskih prikaza.
- Pretraživanje indeksa tekstualnih vektorskih prikaza.

## Ciljevi učenja

Nakon dovršetka ove lekcije moći ćete:

- Razlikovati semantičko pretraživanje od pretraživanja po ključnim riječima.
- Objasniti što su tekstualni vektorski prikazi.
- Izraditi aplikaciju koja pomoću vektorskih prikaza pretražuje podatke.

## Zašto izraditi aplikaciju za pretraživanje?

Izradom aplikacije za pretraživanje naučit ćete kako pomoću vektorskih prikaza pretraživati podatke. Naučit ćete i kako izraditi aplikaciju kojom učenici mogu brzo pronaći informacije.

Lekcija obuhvaća indeks vektorskih prikaza izrađen iz transkripata videozapisa na YouTubeu s kanala Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) na YouTubeu. AI Show kanal je na YouTubeu na kojem možete učiti o umjetnoj inteligenciji i strojnom učenju. Indeks vektorskih prikaza sadrži vektorske prikaze svakog transkripta s YouTubea do listopada 2023. Pomoću tog ćete indeksa izraditi aplikaciju za pretraživanje za našu organizaciju. Aplikacija vraća poveznicu na mjesto u videozapisu na kojem se nalazi odgovor na pitanje. To je odličan način da učenici brzo pronađu potrebne informacije.

U nastavku je primjer semantičkog upita za pitanje „možete li koristiti rstudio s azure ml?”. Pogledajte URL na YouTubeu: vidjet ćete da sadrži vremensku oznaku koja vodi do mjesta u videozapisu na kojem se nalazi odgovor na pitanje.

![Semantički upit za pitanje „možete li koristiti rstudio s Azure ML-om?”](../../../translated_images/hr/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Što je semantičko pretraživanje?

Možda se sada pitate što je semantičko pretraživanje. To je tehnika pretraživanja koja koristi semantiku, odnosno značenje riječi u upitu, kako bi vratila relevantne rezultate.

Evo primjera semantičkog pretraživanja. Recimo da želite kupiti automobil. Možda biste tražili „moj automobil iz snova”; semantičko pretraživanje razumije da ne `dreaming` sanjate o automobilu, nego želite kupiti svoj `ideal` automobil iz snova. Semantičko pretraživanje razumije vašu namjeru i vraća relevantne rezultate. Druga je mogućnost `keyword search` koja bi doslovno tražila snove o automobilima i često vraćala nerelevantne rezultate.

## Što su tekstualni vektorski prikazi?

[Tekstualni vektorski prikazi](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) tehnika su prikaza teksta koja se upotrebljava u [obradi prirodnog jezika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Tekstualni vektorski prikazi numerički su semantički prikazi teksta. Vektorski prikazi predstavljaju podatke na način koji stroj može lako razumjeti. Postoji mnogo modela za izradu tekstualnih vektorskih prikaza; u ovoj ćemo se lekciji usredotočiti na njihovo generiranje pomoću OpenAI-jeva modela za vektorske prikaze.

Evo primjera: zamislite da se sljedeći tekst nalazi u transkriptu jedne od epizoda kanala AI Show na YouTubeu:

```text
Today we are going to learn about Azure Machine Learning.
```

Proslijedili bismo tekst API-ju OpenAI Embedding, koji bi vratio sljedeći vektorski prikaz sastavljen od 1536 brojeva, odnosno vektor. Svaki broj u vektoru predstavlja drukčiji aspekt teksta. Radi sažetosti, ovdje je prikazano prvih 10 brojeva vektora.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kako se izrađuje indeks vektorskih prikaza?

Indeks vektorskih prikaza za ovu lekciju izrađen je nizom Python skripti. Skripte i upute pronaći ćete u datoteci [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) u mapi 'scripts` za ovu lekciju. Ne morate pokretati te skripte da biste dovršili lekciju jer vam je indeks vektorskih prikaza već dostupan.

Skripte izvode sljedeće postupke:

1. Preuzima se transkript svakog videozapisa s YouTubea na popisu za reprodukciju [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Pomoću [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)pokušava se izdvojiti ime govornika iz prvih 3 minute transkripta videozapisa na YouTubeu. Ime govornika za svaki videozapis pohranjuje se u indeks vektorskih prikaza pod nazivom `embedding_index_3m.json`.
3. Tekst transkripta zatim se dijeli na **tekstualne odsječke od 3 minute**. Svaki odsječak preklapa se s idućim za otprilike 20 riječi kako se njegov vektorski prikaz ne bi prekinuo i kako bi se dobio bolji kontekst za pretraživanje.
4. Zatim se svaki tekstualni odsječak prosljeđuje API-ju OpenAI Chat, koji ga sažima u 60 riječi. Sažetak se također pohranjuje u indeks vektorskih prikaza `embedding_index_3m.json`.
5. Naposljetku se tekst odsječka prosljeđuje API-ju OpenAI Embedding. Taj API vraća vektor od 1536 brojeva koji predstavljaju semantičko značenje odsječka. Odsječak se zajedno s vektorom koji vraća OpenAI Embedding pohranjuje u indeks vektorskih prikaza `embedding_index_3m.json`.

### Vektorske baze podataka

Radi jednostavnosti ove lekcije indeks vektorskih prikaza pohranjen je u JSON datoteci pod nazivom `embedding_index_3m.json` i učitan u Pandas DataFrame. U produkcijskom okruženju, međutim, indeks vektorskih prikaza pohranio bi se u vektorsku bazu podataka, primjerice [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), da navedemo samo neke.

## Razumijevanje kosinusne sličnosti

Naučili smo o tekstualnim vektorskim prikazima; sljedeći je korak naučiti kako ih upotrijebiti za pretraživanje podataka, a posebno kako pronaći vektorske prikaze najsličnije zadanom upitu pomoću kosinusne sličnosti.

### Što je kosinusna sličnost?

Kosinusna sličnost mjera je sličnosti između dvaju vektora; čut ćete i da se naziva `nearest neighbor search`. Da biste proveli pretraživanje pomoću kosinusne sličnosti, morate _vektorizirati_ za _tekst upita_ . Zatim izračunajte _kosinusnu sličnost_ između vektora upita i svakog vektora u indeksu vektorskih prikaza. Imajte na umu da indeks sadrži vektor za svaki tekstualni odsječak transkripta videozapisa s YouTubea. Na kraju razvrstajte rezultate prema kosinusnoj sličnosti; tekstualni odsječci s najvećom kosinusnom sličnošću najsličniji su upitu.

S matematičkog gledišta, kosinusna sličnost mjeri kosinus kuta između dvaju vektora projiciranih u višedimenzionalnom prostoru. Ta je mjera korisna jer dva dokumenta mogu biti udaljena prema euklidskoj udaljenosti zbog svoje veličine, a ipak imati manji kut između sebe i stoga veću kosinusnu sličnost. Dodatne informacije o jednadžbama kosinusne sličnosti potražite u članku [Kosinusna sličnost](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Izrada prve aplikacije za pretraživanje

Zatim ćemo naučiti kako izraditi aplikaciju za pretraživanje pomoću vektorskih prikaza. Učenici će u aplikaciji moći pretraživati videozapise upisivanjem pitanja. Aplikacija će vratiti popis videozapisa relevantnih za pitanje. Vratit će i poveznicu na mjesto u videozapisu na kojem se nalazi odgovor.

Za ovo rješenje koristite Python 3.12 ili noviju verziju; za novo okruženje preporučuje se Python 3.14.11. Slijedite [vodič za lokalno postavljanje](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) u sustavu Windows, macOS ili Linux te instalirajte preduvjete ove lekcije u zasebno okruženje.

## Zadatak – izrada aplikacije za pretraživanje kojom će se učenicima omogućiti

Na početku ove lekcije predstavili smo našu startup organizaciju. Sada je vrijeme da učenicima omogućimo izradu aplikacije za pretraživanje koja će im pomoći u pripremi za provjere znanja.

U ovom ćete zadatku izraditi usluge Azure OpenAI koje će se upotrebljavati za izradu aplikacije za pretraživanje. Izradit ćete sljedeće usluge Azure OpenAI. Za dovršetak zadatka potrebna vam je pretplata na Azure.

### Pokrenite Azure Cloud Shell

1. Prijavite se na [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Odaberite ikonu Cloud Shell u gornjem desnom kutu portala Azure.
3. Odaberite **Bash** kao vrstu okruženja.

#### Izradite grupu resursa

> U ovim ćemo uputama upotrijebiti grupu resursa naziva „semantic-video-search” u regiji East US.
> Možete promijeniti naziv grupe resursa, no ako mijenjate lokaciju resursa,
> provjerite [tablicu dostupnosti modela](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Izradite resurs usluge Azure OpenAI

U Azure Cloud Shellu pokrenite sljedeću naredbu da biste izradili resurs usluge Azure OpenAI.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Dohvatite krajnju točku i ključeve za upotrebu u ovoj aplikaciji

U Azure Cloud Shellu pokrenite sljedeće naredbe da biste dohvatili krajnju točku i ključeve resursa usluge Azure OpenAI.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Implementirajte model vektorskih prikaza OpenAI

U Azure Cloud Shellu pokrenite sljedeću naredbu da biste implementirali model vektorskih prikaza OpenAI.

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

![Okvir za unos upita korisnika](../../../translated_images/hr/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Odlično obavljeno! Nastavite učiti

Nakon dovršetka ove lekcije pogledajte našu [zbirku sadržaja za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste dodatno proširili svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 9, u kojoj ćemo pogledati kako [izraditi aplikacije za generiranje slika](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->