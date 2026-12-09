# Izrada aplikacije za pretraživanje

[![Uvod u generativnu umjetnu inteligenciju i velike jezične modele](../../../translated_images/hr/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknite gornju sliku da biste pogledali videozapis ove lekcije_

Veliki jezični modeli nisu korisni samo za chatbotove i generiranje teksta. Pomoću ugradnji moguće je izraditi i aplikacije za pretraživanje. Ugradnje su numerički prikazi podataka, poznati i kao vektori, a mogu se koristiti za semantičko pretraživanje podataka.

U ovoj ćete lekciji izraditi aplikaciju za pretraživanje za naš obrazovni startup. Naš je startup neprofitna organizacija koja učenicima u zemljama u razvoju pruža besplatno obrazovanje. Naš startup ima velik broj YouTube videozapisa koje učenici mogu koristiti za učenje o umjetnoj inteligenciji. Naš startup želi izraditi aplikaciju za pretraživanje koja učenicima omogućuje da pronađu YouTube videozapis tako što upišu pitanje.

Primjerice, učenik može upisati „Što su Jupyter Notebooks?” ili „Što je Azure ML?”, a aplikacija za pretraživanje vratit će popis YouTube videozapisa relevantnih za pitanje. Još bolje, aplikacija za pretraživanje vratit će poveznicu na mjesto u videozapisu na kojem se nalazi odgovor na pitanje.

## Uvod

U ovoj ćemo lekciji obraditi:

- Semantičko pretraživanje i pretraživanje po ključnim riječima.
- Što su tekstualne ugradnje.
- Izradu indeksa tekstualnih ugradnji.
- Pretraživanje indeksa tekstualnih ugradnji.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Objasniti razliku između semantičkog pretraživanja i pretraživanja po ključnim riječima.
- Objasniti što su tekstualne ugradnje.
- Izraditi aplikaciju koja koristi ugradnje za pretraživanje podataka.

## Zašto izraditi aplikaciju za pretraživanje?

Izrada aplikacije za pretraživanje pomoći će vam da shvatite kako ugradnje koristiti za pretraživanje podataka. Naučit ćete i izraditi aplikaciju za pretraživanje koju učenici mogu koristiti za brzo pronalaženje informacija.

Lekcija uključuje indeks ugradnji za transkripte YouTube kanala Microsoftova [AI Showa](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). AI Show je YouTube kanal na kojem možete učiti o umjetnoj inteligenciji i strojnom učenju. Indeks ugradnji sadrži ugradnje za svaki od YouTube transkripata do listopada 2023. Indeks ugradnji koristit ćete za izradu aplikacije za pretraživanje za naš startup. Aplikacija za pretraživanje vraća poveznicu na mjesto u videozapisu na kojem se nalazi odgovor na pitanje. To je odličan način da učenici brzo pronađu potrebne informacije.

U nastavku je primjer semantičkog upita za pitanje „može li se rstudio koristiti s azure ml?”. Pogledajte YouTube URL; vidjet ćete da sadrži vremensku oznaku koja vas vodi do mjesta u videozapisu na kojem se nalazi odgovor na pitanje.

![Semantički upit za pitanje „može li se rstudio koristiti s Azure ML-om”](../../../translated_images/hr/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Što je semantičko pretraživanje?

Možda se sada pitate što je semantičko pretraživanje. Semantičko pretraživanje tehnika je pretraživanja koja koristi semantiku, odnosno značenje riječi u upitu, kako bi vratila relevantne rezultate.

Evo primjera semantičkog pretraživanja. Recimo da želite kupiti automobil. Možda biste tražili „moj automobil iz snova”; semantičko pretraživanje razumije da ne `dreaming` o automobilu, nego da želite kupiti svoj `ideal` automobil. Semantičko pretraživanje razumije vašu namjeru i vraća relevantne rezultate. Alternativa je `keyword search` koja bi doslovno tražila snove o automobilima i često vraćala nerelevantne rezultate.

## Što su tekstualne ugradnje?

[Tekstualne ugradnje](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) tehnika su prikaza teksta koja se koristi u [obradi prirodnog jezika](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Tekstualne ugradnje semantički su numerički prikazi teksta. Ugradnje se koriste za prikaz podataka na način koji stroj lako razumije. Postoje mnogi modeli za izradu tekstualnih ugradnji; u ovoj ćemo se lekciji usredotočiti na generiranje ugradnji pomoću modela za ugradnje OpenAI.

Evo primjera: zamislite da se sljedeći tekst nalazi u transkriptu jedne od epizoda YouTube kanala AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Tekst bismo proslijedili API-ju OpenAI Embedding, a on bi vratio sljedeću ugradnju koja se sastoji od 1536 brojeva, odnosno vektor. Svaki broj u vektoru predstavlja različit aspekt teksta. Radi sažetosti, evo prvih 10 brojeva u vektoru.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kako se izrađuje indeks ugradnji?

Indeks ugradnji za ovu lekciju izrađen je nizom Python skripti. Skripte i upute pronaći ćete u datoteci [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) u mapi 'scripts` za ovu lekciju. Ne morate pokretati te skripte da biste završili ovu lekciju jer vam je indeks ugradnji već dostupan.

Skripte izvršavaju sljedeće radnje:

1. Preuzima se transkript svakog YouTube videozapisa na popisu za reprodukciju [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1).
2. Pomoću [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst) pokušava se izdvojiti ime govornika iz prve 3 minute YouTube transkripta. Ime govornika za svaki videozapis pohranjuje se u indeksu ugradnji pod nazivom `embedding_index_3m.json`.
3. Tekst transkripta zatim se dijeli na **tekstne segmente od 3 minute**. Segment obuhvaća oko 20 riječi iz sljedećeg segmenta kako bi se osiguralo da se ugradnja segmenta ne prekine i da se omogući bolji kontekst za pretraživanje.
4. Svaki se tekstni segment zatim prosljeđuje API-ju OpenAI Chat kako bi se tekst sažeo u 60 riječi. Sažetak se također pohranjuje u indeks ugradnji `embedding_index_3m.json`.
5. Naposljetku se tekst segmenta prosljeđuje API-ju OpenAI Embedding. API za ugradnje vraća vektor od 1536 brojeva koji predstavljaju semantičko značenje segmenta. Segment se zajedno s vektorom ugradnje OpenAI pohranjuje u indeks ugradnji `embedding_index_3m.json`.

### Vektorske baze podataka

Radi jednostavnosti lekcije, indeks ugradnji pohranjen je u JSON datoteci pod nazivom `embedding_index_3m.json` i učitan u Pandas DataFrame. Međutim, u produkcijskom okruženju indeks ugradnji pohranjivao bi se u vektorskoj bazi podataka kao što su [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst) i [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), a to su samo neki od primjera.

## Razumijevanje kosinusne sličnosti

Naučili smo o tekstualnim ugradnjama; sljedeći je korak naučiti kako ih upotrijebiti za pretraživanje podataka, a posebice kako pronaći ugradnje najsličnije zadanom upitu pomoću kosinusne sličnosti.

### Što je kosinusna sličnost?

Kosinusna sličnost mjera je sličnosti između dvaju vektora; čut ćete i da se naziva `nearest neighbor search`. Da biste izvršili pretraživanje prema kosinusnoj sličnosti, tekst _upita_ morate _vektorizirati_ pomoću API-ja OpenAI Embedding. Zatim izračunajte _kosinusnu sličnost_ između vektora upita i svakog vektora u indeksu ugradnji. Imajte na umu da indeks ugradnji sadrži vektor za svaki tekstni segment YouTube transkripta. Naposljetku razvrstajte rezultate prema kosinusnoj sličnosti; tekstni segmenti s najvećom kosinusnom sličnošću najsličniji su upitu.

S matematičkog gledišta, kosinusna sličnost mjeri kosinus kuta između dvaju vektora projiciranih u višedimenzionalni prostor. Ovo je mjerenje korisno jer između dvaju dokumenata može postojati manja udaljenost između kutova, a time i veća kosinusna sličnost, čak i ako su zbog svoje veličine znatno udaljeni prema euklidskoj udaljenosti. Više informacija o jednadžbama kosinusne sličnosti potražite na stranici [Kosinusna sličnost](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Izrada prve aplikacije za pretraživanje

Zatim ćemo naučiti kako izraditi aplikaciju za pretraživanje pomoću ugradnji. Aplikacija za pretraživanje omogućit će učenicima da pronađu videozapis tako što upišu pitanje. Vratit će popis videozapisa relevantnih za pitanje. Aplikacija za pretraživanje vratit će i poveznicu na mjesto u videozapisu na kojem se nalazi odgovor na pitanje.

Ovo je rješenje izrađeno i testirano u sustavima Windows 11, macOS i Ubuntu 22.04 pomoću Pythona 3.10 ili novije verzije. Python možete preuzeti sa stranice [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Zadatak – izrada aplikacije za pretraživanje kako bi se učenicima omogućilo

Naš smo startup predstavili na početku ove lekcije. Sada je vrijeme da učenicima omogućimo da izrade aplikaciju za pretraživanje za svoje procjene znanja.

U ovom ćete zadatku izraditi usluge Azure OpenAI koje će se koristiti za izradu aplikacije za pretraživanje. Izradit ćete sljedeće usluge Azure OpenAI. Za dovršetak ovog zadatka trebat će vam pretplata na Azure.

### Pokretanje Azure Cloud Shell

1. Prijavite se na [portal Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Odaberite ikonu Cloud Shell u gornjem desnom kutu portala Azure.
3. Za vrstu okruženja odaberite **Bash**.

#### Izrada grupe resursa

> U ovim uputama koristimo grupu resursa pod nazivom "semantic-video-search" u regiji East US.
> Možete promijeniti naziv grupe resursa, no ako mijenjate lokaciju resursa,
> provjerite [tablicu dostupnosti modela](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Izrada resursa usluge Azure OpenAI

U ljusci Azure Cloud Shell pokrenite sljedeću naredbu da biste izradili resurs usluge Azure OpenAI.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Dohvaćanje krajnje točke i ključeva za korištenje u ovoj aplikaciji

U ljusci Azure Cloud Shell pokrenite sljedeće naredbe da biste dohvatili krajnju točku i ključeve resursa usluge Azure OpenAI.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Implementacija modela OpenAI Embedding

U ljusci Azure Cloud Shell pokrenite sljedeću naredbu da biste implementirali model OpenAI Embedding.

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

Otvorite [bilježnicu s rješenjem](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) u GitHub Codespacesu i slijedite upute u bilježnici Jupyter.

Kada pokrenete bilježnicu, od vas će se zatražiti da unesete upit. Okvir za unos izgledat će ovako:

![Okvir za unos upita](../../../translated_images/hr/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Odličan posao! Nastavite učiti

Nakon što završite ovu lekciju, pogledajte našu [zbirku materijala za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili proširivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 9, u kojoj ćemo pogledati kako [izraditi aplikacije za generiranje slika](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->