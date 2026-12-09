# Introducere în acest curs

Ne bucurăm că începi acest curs și abia așteptăm să vedem ce te va inspira să construiești cu AI generativă!

Pentru a te ajuta să reușești, această pagină prezintă pașii de configurare, cerințele tehnice și unde poți găsi ajutor la nevoie.

## Pași de configurare

Pentru a începe acest curs, trebuie să parcurgi pașii următori.

### 1. Creează un fork al acestui depozit

[Creează un fork al întregului depozit](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) în propriul cont GitHub, pentru a putea modifica codul și rezolva provocările. De asemenea, poți [acorda o stea (🌟) acestui depozit](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) pentru a-l găsi mai ușor, împreună cu depozitele conexe.

### 2. Creează un codespace

Pentru a evita problemele legate de dependențe la rularea codului, recomandăm să parcurgi acest curs într-un [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

În fork-ul tău: **Code -> Codespaces -> New on main**

![Dialog cu butoane pentru crearea unui codespace](../../../translated_images/ro/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adaugă un secret pentru exemplele OpenAI

1. ⚙️ Pictograma roată dințată -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Nume OPENAI_API_KEY, lipește cheia și salvează.

Pentru [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), omite acest pas legat de cheia API. Exemplele sale Python și .NET folosesc autentificarea Microsoft Entra ID cu un proiect Foundry. Urmează instrucțiunile de configurare a dependențelor și a mediului din lecție, inclusiv Python 3.11+ sau .NET 8 SDK ori o versiune ulterioară.

### 3. Ce urmează?

| Vreau să…          | Accesează…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Încep lecția 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Lucrez offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurez un furnizor LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Cunosc alți cursanți | [Alătură-te serverului nostru Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Depanare


| Simptom                                   | Soluție                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Construirea containerului este blocată > 10 min            | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | Terminalul nu s-a conectat; apasă **+** ➜ *bash*                    |
| `401 Unauthorized` de la OpenAI            | Greșit / expirat `OPENAI_API_KEY`                                |
| VS Code afișează „Dev container mounting…”   | Reîmprospătează fila browserului — Codespaces pierde uneori conexiunea   |
| Lipsește kernelul notebookului                   | Meniul notebookului ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sisteme bazate pe Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Editează fișierul `.env` din proiect**: Deschide `.env` într-un editor de text (de exemplu, VS Code, Notepad++ sau orice alt editor). Adaugă următoarele linii în fișier, înlocuind substituenții cu endpointul și cheia tale Microsoft Foundry Models (consultă [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) pentru a afla cum le obții):

   > **Notă:** Folosește [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pentru modele găzduite. [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) folosește Microsoft Entra ID în locul cheilor API ale modelelor; urmează instrucțiunile de configurare din lecție.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvează fișierul**: Salvează modificările și închide editorul de text.

5. **Instalează `python-dotenv`**: Dacă nu ai făcut-o deja, trebuie să instalezi pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` în aplicația ta Python. Îl poți instala folosind `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Încarcă variabilele de mediu în scriptul Python**: În scriptul Python, folosește pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Gata! Ai creat cu succes un fișier `.env` , ai adăugat datele de autentificare Microsoft Foundry Models și le-ai încărcat în aplicația ta Python.

## Cum rulezi local pe computer

Pentru a rula exemplele Python local, [instalează Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) și verifică cerințele lecției tale. Lecția 17 necesită Python 3.11+ și propriile dependențe; alternativa sa .NET necesită .NET 8 SDK sau o versiune ulterioară.

Pentru a folosi apoi depozitul, trebuie să îl clonezi:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

După ce ai descărcat totul, poți începe!

## Pași opționali

### Instalarea Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) este un program de instalare simplu pentru [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python și câteva pachete.
Conda este un manager de pachete care facilitează configurarea și comutarea între diferite [**medii virtuale**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python și pachete. Este util și pentru instalarea pachetelor care nu sunt disponibile prin `pip`.

Poți urma [ghidul de instalare MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pentru a-l configura.

După instalarea Miniconda, trebuie să clonezi [depozitul](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (dacă nu ai făcut-o deja)

În continuare, trebuie să creezi un mediu virtual. Pentru a face acest lucru cu Conda, creează un fișier nou de mediu (_environment.yml_). Dacă lucrezi folosind Codespaces, creează-l în directorul `.devcontainer` , astfel `.devcontainer/environment.yml`.

Completează fișierul de mediu cu fragmentul de mai jos:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Dacă întâmpini erori folosind conda, poți instala manual Microsoft AI Libraries folosind următoarea comandă într-un terminal.

```
conda install -c microsoft azure-ai-ml
```

Fișierul de mediu specifică dependențele necesare. `<environment-name>` reprezintă numele pe care dorești să îl folosești pentru mediul Conda, iar `<python-version>` este versiunea Python pe care dorești să o folosești. Pentru lecția 17, alege `3.11` sau o versiune ulterioară și instalează cerințele specifice lecției, în loc să te bazezi doar pe acest mediu general.

După aceea, poți crea mediul Conda rulând comenzile de mai jos în linia de comandă/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Consultă [ghidul mediilor Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) dacă întâmpini probleme.

### Utilizarea Visual Studio Code cu extensia de suport Python

Recomandăm folosirea editorului [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) cu [extensia de suport Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) instalată pentru acest curs. Aceasta este însă doar o recomandare, nu o cerință obligatorie

> **Notă**: Deschizând depozitul cursului în VS Code, ai opțiunea de a configura proiectul într-un container. Acest lucru este posibil datorită directorului special [numit `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) din depozitul cursului. Mai multe despre acesta mai târziu.

> **Notă**: După ce clonezi și deschizi directorul în VS Code, acesta îți va sugera automat să instalezi o extensie de suport Python.

> **Notă**: Dacă VS Code îți sugerează să redeschizi depozitul într-un container, refuză solicitarea pentru a folosi versiunea Python instalată local.

### Utilizarea Jupyter în browser

Poți lucra la proiect și folosind [mediul Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direct în browser. Atât Jupyter clasic, cât și [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) oferă un mediu de dezvoltare plăcut, cu funcții precum completarea automată, evidențierea codului etc.

Pentru a porni Jupyter local, deschide terminalul/linia de comandă, navighează la directorul cursului și execută:

```bash
jupyter notebook
```

sau

```bash
jupyterhub
```

Aceasta va porni o instanță Jupyter, iar adresa URL de acces va fi afișată în fereastra liniei de comandă.

După accesarea adresei URL, ar trebui să vezi structura cursului și să poți naviga la orice fișier `*.ipynb` . De exemplu, `08-building-search-applications/python/oai-solution.ipynb`.

### Rularea într-un container

O alternativă la configurarea tuturor componentelor pe computer sau în Codespace este folosirea unui [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folderul special `.devcontainer` din depozitul cursului permite VS Code să configureze proiectul într-un container. În afara Codespaces, acest lucru necesită instalarea Docker și, sincer, presupune ceva efort, așa că îl recomandăm doar celor cu experiență în lucrul cu containere.

Una dintre cele mai bune metode de a-ți păstra cheile API în siguranță când folosești GitHub Codespaces este utilizarea Codespace Secrets. Consultă [ghidul de gestionare a secretelor Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) pentru a afla mai multe.


## Lecții și cerințe tehnice

Cursul conține lecții „Learn”, care explică concepte de AI generativă, și lecții „Build”, cu exemple practice de cod atât în **Python** cât și în **TypeScript** acolo unde este posibil.

Pentru lecțiile de programare, folosim Azure OpenAI în Microsoft Foundry. Ai nevoie de un abonament Azure și de o cheie API. Accesul este deschis, fără a fi necesară o cerere, așa că poți [crea o resursă Microsoft Foundry și implementa un model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) pentru a obține endpointul și cheia.

Fiecare lecție de programare include și un fișier `README.md` în care poți vedea codul și rezultatele fără a rula nimic.

## Prima utilizare a Azure OpenAI Service

Dacă lucrezi pentru prima dată cu serviciul Azure OpenAI, urmează acest ghid despre cum să [creezi și să implementezi o resursă Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Prima utilizare a OpenAI API

Dacă lucrezi pentru prima dată cu OpenAI API, urmează ghidul despre cum să [creezi și să folosești interfața.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Cunoaște alți cursanți

Am creat canale pe serverul nostru oficial [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) pentru a cunoaște alți cursanți. Este o modalitate excelentă de a intra în legătură cu antreprenori, creatori, studenți și alte persoane cu interese similare care doresc să își dezvolte abilitățile în AI generativă.

[![Alătură-te canalului Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Echipa proiectului va fi și ea pe acest server Discord pentru a ajuta cursanții.

## Contribuie

Acest curs este o inițiativă open-source. Dacă observi aspecte care pot fi îmbunătățite sau probleme, creează un [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) sau raportează un [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Echipa proiectului va urmări toate contribuțiile. Contribuția la proiecte open-source este o modalitate excelentă de a-ți construi o carieră în AI generativă.

Majoritatea contribuțiilor necesită acceptarea unui acord de licență pentru contribuitori (CLA) prin care declari că ai dreptul și că ne acorzi efectiv drepturile de a utiliza contribuția ta. Pentru detalii, vizitează [site-ul CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Important: când traduci texte din acest depozit, te rugăm să nu folosești traducerea automată. Vom verifica traducerile prin intermediul comunității, așa că oferă-te voluntar doar pentru traduceri în limbi pe care le cunoști foarte bine.

Când trimiți un pull request, un CLA-bot va determina automat dacă trebuie să furnizezi un CLA și va marca PR-ul corespunzător (de exemplu, printr-o etichetă sau un comentariu). Urmează instrucțiunile furnizate de bot. Va trebui să faci acest lucru o singură dată pentru toate depozitele care folosesc CLA-ul nostru.

Acest proiect a adoptat [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Pentru mai multe informații, citește întrebările frecvente despre codul de conduită sau contactează [opencode prin e-mail](mailto:opencode@microsoft.com) pentru orice alte întrebări sau comentarii.

## Să începem

Acum că ai parcurs pașii necesari pentru acest curs, să începem cu o [introducere în AI generativă și LLM-uri](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->