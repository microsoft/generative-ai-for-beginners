# Crearea unei aplicații de căutare

[![Introducere în IA generativă și modelele lingvistice mari](../../../translated_images/ro/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Dați clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții_

LLM-urile nu se limitează la chatboturi și la generarea de text. De asemenea, este posibil să creați aplicații de căutare folosind embeddings. Embeddingurile sunt reprezentări numerice ale datelor, cunoscute și sub numele de vectori, și pot fi utilizate pentru căutarea semantică a datelor.

În această lecție, veți crea o aplicație de căutare pentru startupul nostru din domeniul educației. Startupul nostru este o organizație non-profit care oferă educație gratuită elevilor din țările în curs de dezvoltare. Startupul nostru are un număr mare de videoclipuri YouTube pe care elevii le pot folosi pentru a învăța despre IA. Startupul nostru dorește să creeze o aplicație de căutare care să le permită elevilor să caute un videoclip YouTube tastând o întrebare.

De exemplu, un elev ar putea tasta „Ce sunt notebookurile Jupyter?” sau „Ce este Azure ML?”, iar aplicația de căutare va returna o listă de videoclipuri YouTube relevante pentru întrebare și, mai mult decât atât, va oferi un link către locul din videoclip în care se găsește răspunsul la întrebare.

## Introducere

În această lecție, vom aborda:

- Căutarea semantică și căutarea după cuvinte-cheie.
- Ce sunt embeddingurile textuale.
- Crearea unui index de embeddinguri textuale.
- Căutarea într-un index de embeddinguri textuale.

## Obiective de învățare

După finalizarea acestei lecții, veți putea:

- Să faceți diferența dintre căutarea semantică și căutarea după cuvinte-cheie.
- Să explicați ce sunt embeddingurile textuale.
- Să creați o aplicație care folosește embeddinguri pentru a căuta date.

## De ce să creați o aplicație de căutare?

Crearea unei aplicații de căutare vă va ajuta să înțelegeți cum se folosesc embeddingurile pentru a căuta date. Veți învăța, de asemenea, cum să creați o aplicație de căutare pe care elevii o pot folosi pentru a găsi rapid informații.

Lecția include un index de embeddinguri pentru transcrierile videoclipurilor de pe canalul YouTube [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show este un canal YouTube care vă învață despre IA și învățarea automată. Indexul de embeddinguri conține embeddingurile fiecărei transcrieri YouTube, până în octombrie 2023. Veți folosi indexul de embeddinguri pentru a crea o aplicație de căutare pentru startupul nostru. Aplicația de căutare oferă un link către locul din videoclip în care se găsește răspunsul la întrebare. Aceasta este o modalitate excelentă prin care elevii pot găsi rapid informațiile de care au nevoie.

Mai jos este un exemplu de interogare semantică pentru întrebarea „poți folosi rstudio cu azure ml?”. Uitați-vă la adresa URL YouTube: veți observa că aceasta conține un marcaj temporal care vă duce la locul din videoclip în care se găsește răspunsul la întrebare.

![Interogare semantică pentru întrebarea „poți folosi rstudio cu Azure ML”](../../../translated_images/ro/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Ce este căutarea semantică?

Poate vă întrebați acum: ce este căutarea semantică? Căutarea semantică este o tehnică de căutare care folosește semantica, adică sensul cuvintelor dintr-o interogare, pentru a returna rezultate relevante.

Iată un exemplu de căutare semantică. Să presupunem că doriți să cumpărați o mașină și că ați căuta „mașina visurilor mele”; căutarea semantică înțelege că nu căutați `dreaming` o mașină, ci că doriți să vă cumpărați `ideal` mașina. Căutarea semantică vă înțelege intenția și returnează rezultate relevante. Alternativa este `keyword search` căutarea literală a viselor despre mașini, care returnează adesea rezultate irelevante.

## Ce sunt embeddingurile textuale?

[Embeddingurile textuale](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) sunt o tehnică de reprezentare a textului utilizată în [procesarea limbajului natural](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embeddingurile textuale sunt reprezentări numerice semantice ale textului. Embeddingurile sunt folosite pentru a reprezenta datele într-un mod ușor de înțeles pentru o mașină. Există multe modele pentru crearea embeddingurilor textuale; în această lecție, ne vom concentra pe generarea embeddingurilor folosind modelul de embedding OpenAI.

Iată un exemplu: imaginați-vă că textul următor apare într-o transcriere a unuia dintre episoadele de pe canalul YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Am transmite textul către API-ul OpenAI Embedding, care ar returna embeddingul următor, alcătuit din 1536 de numere, adică un vector. Fiecare număr din vector reprezintă un aspect diferit al textului. Pentru concizie, iată primele 10 numere din vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Cum este creat indexul de embeddinguri?

Indexul de embeddinguri pentru această lecție a fost creat cu ajutorul unei serii de scripturi Python. Veți găsi scripturile, împreună cu instrucțiunile, în fișierul [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) din dosarul` pentru această lecție. Nu este nevoie să rulați aceste scripturi pentru a finaliza lecția, deoarece indexul de embeddinguri vă este pus la dispoziție.

Scripturile efectuează următoarele operațiuni:

1. Se descarcă transcrierea fiecărui videoclip YouTube din lista de redare [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Folosind [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), se încearcă extragerea numelui vorbitorului din primele 3 minute ale transcrierii YouTube. Numele vorbitorului pentru fiecare videoclip este stocat în indexul de embeddinguri numit `embedding_index_3m.json`.
3. Apoi, textul transcrierii este împărțit în **segmente de text de 3 minute**. Segmentul include aproximativ 20 de cuvinte suprapuse din segmentul următor, pentru a vă asigura că embeddingul segmentului nu este trunchiat și pentru a oferi un context de căutare mai bun.
4. Apoi, fiecare segment de text este transmis către API-ul OpenAI Chat pentru a rezuma textul în 60 de cuvinte. Rezumatul este, de asemenea, stocat în indexul de embeddinguri `embedding_index_3m.json`.
5. În cele din urmă, textul segmentului este transmis către API-ul OpenAI Embedding. API-ul Embedding returnează un vector de 1536 de numere care reprezintă sensul semantic al segmentului. Segmentul, împreună cu vectorul de embedding OpenAI, este stocat într-un index de embeddinguri `embedding_index_3m.json`.

### Baze de date vectoriale

Pentru simplitatea lecției, indexul de embeddinguri este stocat într-un fișier JSON numit `embedding_index_3m.json` și încărcat într-un DataFrame Pandas. Într-un mediu de producție, însă, indexul de embeddinguri ar fi stocat într-o bază de date vectorială, cum ar fi [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), pentru a numi doar câteva.

## Înțelegerea similarității cosinus

Am învățat despre embeddingurile textuale; următorul pas este să învățăm cum să le folosim pentru a căuta date și, mai precis, cum să găsim embeddingurile cele mai asemănătoare cu o anumită interogare folosind similaritatea cosinus.

### Ce este similaritatea cosinus?

Similaritatea cosinus este o măsură a asemănării dintre doi vectori, denumită și `nearest neighbor search`. Pentru a efectua o căutare bazată pe similaritatea cosinus, trebuie să _vectorizați_ textul _interogării_ folosind API-ul OpenAI Embedding. Apoi, calculați _similaritatea cosinus_ dintre vectorul interogării și fiecare vector din indexul de embeddinguri. Rețineți că indexul de embeddinguri conține un vector pentru fiecare segment de text din transcrierile YouTube. În cele din urmă, sortați rezultatele după similaritatea cosinus; segmentele de text cu cea mai mare similaritate cosinus sunt cele mai asemănătoare cu interogarea.

Din punct de vedere matematic, similaritatea cosinus măsoară cosinusul unghiului dintre doi vectori proiectați într-un spațiu multidimensional. Această măsurătoare este utilă deoarece, dacă două documente sunt departe unul de celălalt în funcție de distanța euclidiană din cauza dimensiunii lor, ele pot avea totuși un unghi mai mic între ele și, prin urmare, o similaritate cosinus mai mare. Pentru mai multe informații despre ecuațiile similarității cosinus, consultați [Similaritate cosinus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Crearea primei aplicații de căutare

În continuare, vom învăța cum să creăm o aplicație de căutare folosind embeddinguri. Aplicația le va permite elevilor să caute un videoclip tastând o întrebare. Ea va returna o listă de videoclipuri relevante pentru întrebare și va oferi, de asemenea, un link către locul din videoclip în care se găsește răspunsul.

Folosiți Python 3.12 sau o versiune ulterioară pentru această soluție; pentru un mediu nou, se recomandă Python 3.14.11. Urmați ghidul de [configurare locală](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pentru Windows, macOS sau Linux și instalați cerințele acestei lecții într-un mediu separat.

## Temă – crearea unei aplicații de căutare pentru a le oferi elevilor posibilitatea de a căuta

Am prezentat startupul nostru la începutul acestei lecții. Acum a venit timpul să le oferim elevilor posibilitatea de a crea o aplicație de căutare pentru evaluările lor.

În această temă, veți crea serviciile Azure OpenAI care vor fi folosite pentru a crea aplicația de căutare. Veți crea următoarele servicii Azure OpenAI. Pentru a finaliza această temă, veți avea nevoie de un abonament Azure.

### Porniți Azure Cloud Shell

1. Conectați-vă la [portalul Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Selectați pictograma Cloud Shell din colțul din dreapta sus al portalului Azure.
3. Selectați **Bash** ca tip de mediu.

#### Creați un grup de resurse

> În aceste instrucțiuni, folosim grupul de resurse numit „semantic-video-search”, în regiunea East US.
> Puteți schimba numele grupului de resurse, însă, dacă schimbați locația resurselor,
> verificați [tabelul de disponibilitate a modelelor](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Creați o resursă Azure OpenAI Service

Din Azure Cloud Shell, executați următoarea comandă pentru a crea o resursă Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Obțineți punctul final și cheile pentru utilizarea în această aplicație

Din Azure Cloud Shell, executați următoarele comenzi pentru a obține punctul final și cheile resursei Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Implementați modelul OpenAI Embedding

Din Azure Cloud Shell, executați următoarea comandă pentru a implementa modelul OpenAI Embedding.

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

## Soluție

Deschideți [notebookul cu soluția](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) în GitHub Codespaces și urmați instrucțiunile din notebookul Jupyter.

Când rulați notebookul, vi se va solicita să introduceți o interogare. Caseta de introducere va arăta astfel:

![Casetă de introducere a unei interogări de către utilizator](../../../translated_images/ro/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Felicitări pentru munca depusă! Continuați să învățați

După ce finalizați această lecție, consultați colecția noastră [Colecția de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!

Treceți la lecția 9, în care vom vedea cum să [creați aplicații de generare a imaginilor](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->