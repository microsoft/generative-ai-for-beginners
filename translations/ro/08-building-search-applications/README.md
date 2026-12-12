# Construirea unei aplicații de căutare

[![Introducere în IA generativă și modelele lingvistice mari](../../../translated_images/ro/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Fă clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții_

LLM-urile nu se limitează la chatboturi și la generarea de text. De asemenea, este posibil să construiești aplicații de căutare folosind încorporări. Încorporările sunt reprezentări numerice ale datelor, cunoscute și sub numele de vectori, și pot fi folosite pentru căutarea semantică a datelor.

În această lecție, vei construi o aplicație de căutare pentru startup-ul nostru din domeniul educației. Startup-ul nostru este o organizație nonprofit care oferă educație gratuită elevilor din țările în curs de dezvoltare. Startup-ul nostru are un număr mare de videoclipuri YouTube pe care elevii le pot folosi pentru a învăța despre IA. Startup-ul nostru dorește să construiască o aplicație de căutare care le permite elevilor să găsească un videoclip YouTube tastând o întrebare.

De exemplu, un elev ar putea tasta „Ce sunt Jupyter Notebooks?” sau „Ce este Azure ML?”, iar aplicația de căutare va returna o listă de videoclipuri YouTube relevante pentru întrebare. Mai bine, aplicația va furniza un link către momentul din videoclip în care se găsește răspunsul la întrebare.

## Introducere

În această lecție vom aborda:

- Căutarea semantică și căutarea după cuvinte-cheie.
- Ce sunt încorporările de text.
- Crearea unui index de încorporări de text.
- Căutarea într-un index de încorporări de text.

## Obiective de învățare

După ce finalizezi această lecție, vei putea să:

- Deosebești căutarea semantică de căutarea după cuvinte-cheie.
- Explici ce sunt încorporările de text.
- Creezi o aplicație care folosește încorporări pentru a căuta date.

## De ce să construiești o aplicație de căutare?

Crearea unei aplicații de căutare te va ajuta să înțelegi cum să folosești încorporările pentru a căuta date. De asemenea, vei învăța cum să construiești o aplicație de căutare pe care elevii o pot folosi pentru a găsi rapid informații.

Lecția include un index de încorporări al transcrierilor videoclipurilor de pe canalul YouTube Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show este un canal YouTube care te învață despre IA și învățarea automată. Indexul de încorporări conține încorporările pentru fiecare transcriere YouTube până în octombrie 2023. Vei folosi indexul de încorporări pentru a construi o aplicație de căutare pentru startup-ul nostru. Aplicația de căutare furnizează un link către momentul din videoclip în care se găsește răspunsul la întrebare. Aceasta este o modalitate excelentă prin care elevii pot găsi rapid informațiile de care au nevoie.

Iată un exemplu de interogare semantică pentru întrebarea „poți folosi rstudio cu azure ml?”. Verifică adresa URL YouTube: vei vedea că include un marcaj temporal care te duce la momentul din videoclip în care se găsește răspunsul la întrebare.

![Interogare semantică pentru întrebarea „poți folosi rstudio cu Azure ML”](../../../translated_images/ro/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Ce este căutarea semantică?

Poate te întrebi ce este căutarea semantică. Căutarea semantică este o tehnică de căutare care folosește semantica sau sensul cuvintelor dintr-o interogare pentru a returna rezultate relevante.

Iată un exemplu de căutare semantică. Să presupunem că vrei să cumperi o mașină. Ai putea căuta „mașina visurilor mele”, iar căutarea semantică înțelege că nu cauți `dreaming` o mașină, ci mai degrabă vrei să-ți cumperi mașina `ideal` visurilor tale. Căutarea semantică îți înțelege intenția și returnează rezultate relevante. Alternativa este `keyword search` o căutare literală după mașini din vise, care adesea returnează rezultate irelevante.

## Ce sunt încorporările de text?

[Încorporările de text](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) sunt o tehnică de reprezentare a textului folosită în [procesarea limbajului natural](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Încorporările de text sunt reprezentări numerice semantice ale textului. Încorporările sunt folosite pentru a reprezenta datele într-un mod ușor de înțeles pentru o mașină. Există multe modele pentru crearea încorporărilor de text; în această lecție ne vom concentra pe generarea încorporărilor folosind modelul de încorporări OpenAI.

Iată un exemplu: imaginează-ți că următorul text apare într-o transcriere a unuia dintre episoadele de pe canalul YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Am transmite textul către API-ul de încorporări OpenAI, care ar returna încorporarea următoare, formată din 1536 de numere, adică un vector. Fiecare număr din vector reprezintă un aspect diferit al textului. Pentru concizie, iată primele 10 numere din vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Cum se creează indexul de încorporări?

Indexul de încorporări pentru această lecție a fost creat folosind o serie de scripturi Python. Vei găsi scripturile, împreună cu instrucțiunile, în fișierul [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) din dosarul „scripts` al acestei lecții. Nu trebuie să rulezi aceste scripturi pentru a finaliza lecția, deoarece indexul de încorporări este pus la dispoziția ta.

Scripturile efectuează următoarele operațiuni:

1. Se descarcă transcrierea fiecărui videoclip YouTube din lista de redare [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Folosind [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), se încearcă extragerea numelui vorbitorului din primele 3 minute ale transcrierii YouTube. Numele vorbitorului pentru fiecare videoclip este stocat în indexul de încorporări, numit `embedding_index_3m.json`.
3. Textul transcrierii este apoi împărțit în segmente de text de **3 minute**. . Segmentul include aproximativ 20 de cuvinte suprapuse din segmentul următor, pentru a ne asigura că încorporarea segmentului nu este trunchiată și pentru a oferi un context mai bun pentru căutare.
4. Fiecare segment de text este apoi transmis API-ului Chat OpenAI pentru a rezuma textul în 60 de cuvinte. Rezumatul este, de asemenea, stocat în indexul de încorporări `embedding_index_3m.json`.
5. În cele din urmă, textul segmentului este transmis API-ului de încorporări OpenAI. API-ul de încorporări returnează un vector format din 1536 de numere, care reprezintă sensul semantic al segmentului. Segmentul și vectorul de încorporări OpenAI sunt stocate într-un index de încorporări `embedding_index_3m.json`.

### Baze de date vectoriale

Pentru simplitatea lecției, indexul de încorporări este stocat într-un fișier JSON numit `embedding_index_3m.json` și încărcat într-un DataFrame Pandas. Totuși, într-un mediu de producție, indexul de încorporări ar fi stocat într-o bază de date vectorială, precum [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), pentru a numi doar câteva.

## Înțelegerea similarității cosinusului

Am învățat despre încorporările de text; următorul pas este să învățăm cum să le folosim pentru a căuta date și, în special, cum să găsim încorporările cele mai asemănătoare cu o anumită interogare folosind similaritatea cosinusului.

### Ce este similaritatea cosinusului?

Similaritatea cosinusului măsoară asemănarea dintre doi vectori; vei auzi și termenul `nearest neighbor search`. Pentru a efectua o căutare după similaritatea cosinusului, trebuie să _vectorizezi_ pentru _interogarea_ text folosind API-ul de încorporări OpenAI. Apoi calculezi _similaritatea cosinusului_ dintre vectorul interogării și fiecare vector din indexul de încorporări. Reține că indexul de încorporări conține un vector pentru fiecare segment de text din transcrierile YouTube. În cele din urmă, sortezi rezultatele după similaritatea cosinusului; segmentele de text cu cea mai mare similaritate cosinus sunt cele mai asemănătoare cu interogarea.

Din punct de vedere matematic, similaritatea cosinusului măsoară cosinusul unghiului dintre doi vectori proiectați într-un spațiu multidimensional. Această măsurătoare este utilă deoarece, dacă două documente sunt îndepărtate unul de celălalt în distanța euclidiană din cauza dimensiunii lor, unghiul dintre ele poate fi totuși mai mic și, prin urmare, similaritatea cosinusului mai mare. Pentru mai multe informații despre ecuațiile similarității cosinusului, consultă [Similaritatea cosinusului](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Construiește-ți prima aplicație de căutare

În continuare, vom învăța cum să construim o aplicație de căutare folosind încorporări. Aplicația le va permite elevilor să caute un videoclip tastând o întrebare. Aplicația va returna o listă de videoclipuri relevante pentru întrebare. De asemenea, va furniza un link către momentul din videoclip în care se găsește răspunsul la întrebare.

Folosește Python 3.12 sau o versiune ulterioară pentru această soluție; pentru un mediu nou, se recomandă Python 3.14.11. Urmează [ghidul de configurare locală](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pentru Windows, macOS sau Linux și instalează cerințele acestei lecții într-un mediu separat.

## Temă – construirea unei aplicații de căutare pentru a le permite elevilor

Am prezentat startup-ul nostru la începutul acestei lecții. Acum a venit momentul să le oferim elevilor posibilitatea de a construi o aplicație de căutare pentru evaluările lor.

În această temă, vei crea serviciile Azure OpenAI care vor fi folosite pentru a construi aplicația de căutare. Vei crea următoarele servicii Azure OpenAI. Pentru a finaliza această temă, ai nevoie de un abonament Azure.

### Pornește Azure Cloud Shell

1. Conectează-te la [portalul Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Selectează pictograma Cloud Shell din colțul din dreapta sus al portalului Azure.
3. Selectează **Bash** ca tip de mediu.

#### Creează un grup de resurse

> În aceste instrucțiuni folosim grupul de resurse numit „semantic-video-search”, în regiunea East US.
> Poți schimba numele grupului de resurse, dar dacă schimbi locația resurselor,
> verifică [tabelul de disponibilitate a modelelor](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Creează o resursă Azure OpenAI Service

Din Azure Cloud Shell, rulează următoarea comandă pentru a crea o resursă Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Obține punctul final și cheile pentru a le folosi în această aplicație

Din Azure Cloud Shell, rulează următoarele comenzi pentru a obține punctul final și cheile resursei Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Implementează modelul de încorporări OpenAI

Din Azure Cloud Shell, rulează următoarea comandă pentru a implementa modelul de încorporări OpenAI.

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

Deschide [notebookul cu soluția](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) în GitHub Codespaces și urmează instrucțiunile din notebookul Jupyter.

Când rulezi notebookul, ți se va solicita să introduci o interogare. Caseta de introducere va arăta astfel:

![Casetă în care utilizatorul introduce o interogare](../../../translated_images/ro/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Foarte bine! Continuă să înveți

După ce finalizezi această lecție, consultă colecția noastră [de materiale de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți aprofunda în continuare cunoștințele despre IA generativă!

Treci la lecția 9, unde vom vedea cum să [construiești aplicații de generare a imaginilor](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->