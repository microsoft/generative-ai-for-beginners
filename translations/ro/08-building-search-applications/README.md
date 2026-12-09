# Construirea aplicațiilor de căutare

[![Introducere în AI Generativ și Modele Mari de Limbaj](../../../translated_images/ro/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții_

Există mai mult în Modelele Mari de Limbaj decât chatboți și generarea de text. De asemenea, este posibil să construiești aplicații de căutare folosind Încorporări (Embeddings). Încorporările sunt reprezentări numerice ale datelor, cunoscute și sub denumirea de vectori, și pot fi folosite pentru căutare semantică a datelor.

În această lecție, vei construi o aplicație de căutare pentru startup-ul nostru educațional. Startup-ul nostru este o organizație non-profit care oferă educație gratuită studenților din țările în curs de dezvoltare. Startup-ul nostru are un număr mare de videoclipuri pe YouTube pe care studenții le pot folosi pentru a învăța despre AI. Startup-ul nostru dorește să construiască o aplicație de căutare care să le permită studenților să caute un videoclip YouTube tastând o întrebare.

De exemplu, un student ar putea introduce „Ce sunt Jupyter Notebooks?” sau „Ce este Azure ML” și aplicația de căutare va returna o listă de videoclipuri YouTube relevante pentru întrebare și, mai mult, aplicația de căutare va returna un link către locul din videoclip unde se află răspunsul la întrebare.

## Introducere

În această lecție, vom acoperi:

- Căutarea semantică vs căutarea pe cuvinte cheie.
- Ce sunt Încorporările de Text.
- Crearea unui Index de Încorporări de Text.
- Căutarea într-un Index de Încorporări de Text.

## Obiective de învățare

După finalizarea acestei lecții, vei putea:

- Să deosebești căutarea semantică de căutarea pe cuvinte cheie.
- Să explici ce sunt Încorporările de Text.
- Să creezi o aplicație folosind Încorporări pentru a căuta date.

## De ce să construiești o aplicație de căutare?

Crearea unei aplicații de căutare te va ajuta să înțelegi cum să folosești Încorporările pentru a căuta date. De asemenea, vei învăța cum să construiești o aplicație de căutare care poate fi folosită de studenți pentru a găsi informații rapid.

Lecția include un Index de Încorporări ale transcrierilor YouTube pentru canalul YouTube Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). AI Show este un canal YouTube care te învață despre AI și învățarea automată. Indexul de Încorporări conține Încorporările pentru fiecare dintre transcrierile YouTube până în octombrie 2023. Vei folosi Indexul de Încorporări pentru a construi o aplicație de căutare pentru startup-ul nostru. Aplicația de căutare returnează un link către locul din videoclip unde se află răspunsul la întrebare. Aceasta este o metodă excelentă pentru ca studenții să găsească rapid informațiile de care au nevoie.

Următorul este un exemplu de interogare semantică pentru întrebarea „poți folosi rstudio cu azure ml?”. Verifică URL-ul YouTube, vei vedea că URL-ul conține un timestamp care te duce la locul din videoclip unde este răspunsul la întrebare.

![Interogare semantică pentru întrebarea „poți folosi rstudio cu Azure ML”](../../../translated_images/ro/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Ce este căutarea semantică?

Te întrebi acum, ce este căutarea semantică? Căutarea semantică este o tehnică de căutare care folosește semantica, sau sensul, cuvintelor dintr-o interogare pentru a returna rezultate relevante.

Iată un exemplu de căutare semantică. Să zicem că cauți o mașină, ai putea căuta „mașina visurilor mele”, căutarea semantică înțelege că nu ești `dreaming` despre o mașină, ci mai degrabă cauți să cumperi mașina `ideal`. Căutarea semantică îți înțelege intenția și returnează rezultate relevante. Alternativa este `keyword search` care ar căuta literal vise despre mașini și de multe ori returnează rezultate irelevante.

## Ce sunt Încorporările de Text?

[Încorporările de text](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) sunt o tehnică de reprezentare a textului folosită în [procesarea limbajului natural](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Încorporările de text sunt reprezentări numerice semantice ale textului. Încorporările sunt folosite pentru a reprezenta date într-un mod ușor de înțeles pentru o mașină. Există multe modele pentru construirea încorporărilor de text, în această lecție ne vom concentra pe generarea încorporărilor folosind Modelul OpenAI Embedding.

Iată un exemplu, imaginează-ți că următorul text face parte dintr-o transcriere a unuia dintre episoadele de pe canalul YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Am trimite textul către API-ul OpenAI Embedding și acesta ar returna următoarea încorporare constând din 1536 de numere, adică un vector. Fiecare număr din vector reprezintă un aspect diferit al textului. Pentru concizie, iată primele 10 numere din vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Cum se creează indexul de încorporări?

Indexul de încorporări pentru această lecție a fost creat cu o serie de scripturi Python. Vei găsi scripturile împreună cu instrucțiunile în [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) în folderul 'scripts' pentru această lecție. Nu trebuie să rulezi aceste scripturi pentru a finaliza această lecție, deoarece Indexul de Încorporări este oferit pentru tine.

Scripturile efectuează următoarele operațiuni:

1. Transcrierea pentru fiecare videoclip YouTube din lista de redare [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) este descărcată.
2. Folosind [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), se încearcă extragerea numelui vorbitorului din primele 3 minute ale transcrierii YouTube. Numele vorbitorului pentru fiecare videoclip este stocat în Indexul de Încorporări numit `embedding_index_3m.json`.
3. Textul transcrierii este apoi împărțit în **segmente de text de 3 minute**. Segmentul include aproximativ 20 de cuvinte care se suprapun din următorul segment pentru a asigura că Încorporarea pentru segment nu este întreruptă și pentru a oferi un context mai bun pentru căutare.
4. Fiecare segment de text este apoi trimis la API-ul OpenAI Chat pentru a rezuma textul în 60 de cuvinte. Rezumatul este de asemenea stocat în Indexul de Încorporări `embedding_index_3m.json`.
5. În final, textul segmentului este trimis către API-ul OpenAI Embedding. API-ul de Încorporare returnează un vector de 1536 de numere care reprezintă sensul semantic al segmentului. Segmentul împreună cu vectorul OpenAI Embedding este stocat în Indexul de Încorporări `embedding_index_3m.json`.

### Baze de date vectoriale

Pentru simplitatea lecției, Indexul de Încorporări este stocat într-un fișier JSON numit `embedding_index_3m.json` și încărcat într-un Pandas DataFrame. Totuși, în producție, Indexul de Încorporări ar fi stocat într-o bază de date vectorială precum [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), pentru a numi doar câteva.

## Înțelegerea similitudinii cosinus

Am învățat despre încorporările de text, următorul pas este să învățăm cum să folosim încorporările de text pentru a căuta date și în special cum să găsim cele mai similare încorporări unei interogări date folosind similitudinea cosinus.

### Ce este similitudinea cosinus?

Similitudinea cosinus este o măsură a similitudinii dintre doi vectori, vei auzi adesea acest lucru denumit `nearest neighbor search`. Pentru a efectua o căutare prin similitudinea cosinus trebuie să _vectorizezi_ textul de _interogare_ folosind API-ul OpenAI Embedding. Apoi să calculezi _similitudinea cosinus_ între vectorul interogării și fiecare vector din Indexul de Încorporări. Amintește-ți, Indexul de Încorporări are câte un vector pentru fiecare segment de text al transcrierii YouTube. În final, sortează rezultatele după similitudinea cosinus și segmentele de text cu cea mai mare similitudine cosinus sunt cele mai apropiate de interogare.

Din punct de vedere matematic, similitudinea cosinus măsoară cosinusul unghiului dintre doi vectori proiectați într-un spațiu multidimensional. Această măsurătoare este benefică deoarece, dacă două documente sunt îndepărtate după distanța euclidiană din cauza dimensiunii, ele ar putea avea totuși un unghi mai mic între ele și astfel o similitudine cosinus mai mare. Pentru mai multe informații despre ecuațiile similitudinii cosinus, vezi [Similitudinea cosinus](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Construirea primei tale aplicații de căutare

Următorul pas este să învățăm cum să construim o aplicație de căutare folosind Încorporările. Aplicația de căutare va permite studenților să caute un videoclip tastând o întrebare. Aplicația de căutare va returna o listă de videoclipuri relevante pentru întrebare. De asemenea, aplicația de căutare va returna un link către locul din videoclip unde se află răspunsul la întrebare.

Această soluție a fost construită și testată pe Windows 11, macOS și Ubuntu 22.04 folosind Python 3.10 sau versiuni ulterioare. Poți descărca Python de pe [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Tema - construirea unei aplicații de căutare pentru a ajuta studenții

Am prezentat startup-ul nostru la începutul acestei lecții. Acum este timpul să îi ajuți pe studenți să construiască o aplicație de căutare pentru evaluările lor.

În această temă, vei crea serviciile Azure OpenAI care vor fi folosite pentru a construi aplicația de căutare. Vei crea următoarele servicii Azure OpenAI. Vei avea nevoie de un abonament Azure pentru a finaliza această temă.

### Pornește Azure Cloud Shell

1. Autentifică-te în [portalul Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Selectează iconița Cloud Shell în colțul din dreapta sus al portalului Azure.
3. Selectează **Bash** pentru tipul de mediu.

#### Creează un grup de resurse

> Pentru aceste instrucțiuni, folosim grupul de resurse numit "semantic-video-search" în regiunea East US.
> Poți schimba numele grupului de resurse, dar când schimbi locația resurselor,
> verifică [tabelul cu disponibilitatea modelelor](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Creează o resursă Azure OpenAI Service

Din Azure Cloud Shell, rulează următoarea comandă pentru a crea o resursă Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Obține endpoint-ul și cheile pentru utilizare în această aplicație

Din Azure Cloud Shell, rulează următoarele comenzi pentru a obține endpoint-ul și cheile pentru resursa Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Desfășurarea modelului OpenAI Embedding

Din Azure Cloud Shell, rulează următoarea comandă pentru a desfășura modelul OpenAI Embedding.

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

Deschide [notebook-ul soluției](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) în GitHub Codespaces și urmează instrucțiunile din Jupyter Notebook.

Când rulezi notebook-ul, ți se va cere să introduci o interogare. Caseta de intrare va arăta astfel:

![Caseta de introducere pentru utilizator pentru a introduce o interogare](../../../translated_images/ro/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Grozav! Continuă să înveți

După ce ai finalizat această lecție, vezi colecția noastră [Generative AI Learning](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a-ți continua dezvoltarea cunoștințelor despre AI Generativ!

Mergi la Lecția 9 unde vom vedea cum să [construim aplicații de generare a imaginilor](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->