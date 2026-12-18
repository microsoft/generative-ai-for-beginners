# Configurare locală 🖥️

**Folosește acest ghid dacă preferi să rulezi totul pe propriul laptop.**   
Ai două variante: **(A) Python nativ + mediu virtual** sau **(B) Container de dezvoltare VS Code cu Docker**.  
Alege varianta care ți se pare mai ușoară — ambele parcurg aceleași lecții.

## 1.  Cerințe preliminare

| Instrument               | Versiune / Note                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) recomandat; minimum Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pentru exemplele TypeScript din lecțiile 6-9 și 11 |
| **Git**            | Cea mai recentă (inclus cu Xcode / Git pentru Windows / managerul de pachete Linux)                   |
| **VS Code**        | Opțional, dar recomandat <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Doar* pentru Opțiunea B. Instalare gratuită: <https://docs.docker.com/desktop/>                |

> 💡 **Sfat** – Verifică instrumentele într-un terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Pentru exemplele TypeScript, verifică `node --version` înainte de a instala dependențele. În directorul fiecărui exemplu, rulează `npm ci`, `npm run build`, apoi `npm start`. Păstrează compilatorul TypeScript 5 inclus: exemplele folosesc `ts-node`, care necesită un API de compilator pe care TypeScript 7 nu îl oferă.

Python 3.14 primește remedieri de erori și actualizări de securitate de la proiectul Python. Python
3.12 și 3.13 beneficiază în continuare de actualizări de securitate, dar nu sunt punctele de pornire recomandate
pentru un mediu nou. Consultă [starea versiunilor Python](https://devguide.python.org/versions/)
atunci când alegi un interpretor.

Începe cu versiunea recomandată, în loc să presupui că o versiune mai nouă de Python
are pachete pentru fiecare lecție. În special, biblioteca FAISS folosită în Lecția 20
necesită o versiune compatibilă cu versiunea ta de Python și cu sistemul de operare.

## 2.  Opțiunea A – Python nativ (cea mai rapidă)

### Pasul 1  Clonează acest depozit

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Pasul 2 Creează și activează un mediu virtual

Mai întâi, rulează `python --version` pentru a verifica ce interpretor folosește terminalul.
Dacă actualizezi un mediu existent, creează unul nou cu instalarea mai recentă de
Python, în loc să copiezi mediul vechi. Un mediu virtual
păstrează pachetele acestui curs separate de cele ale altor proiecte.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Promptul ar trebui să înceapă acum cu (.venv)— asta înseamnă că te afli în mediul virtual.

### Pasul 3 Instalează dependențele

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Dacă o lecție are propriul fișier `requirements.txt`, creează un mediu virtual separat
pentru acea lecție și instalează acel fișier. Astfel, versiunile SDK-urilor rămân împreună;
de exemplu, Lecția 17 folosește o stivă Agent Framework cu versiuni fixate separat.

Treci la Secțiunea 3 despre [cheile API](#3-add-your-api-keys)

## 2. Opțiunea B – Container de dezvoltare VS Code (Docker)

Am configurat acest depozit și cursul cu un [container de dezvoltare](https://containers.dev?WT.mc_id=academic-105485-koreyst) care păstrează instrumentele .NET, Node.js și Java din imaginea Universal și selectează Python 3.14.11. Configurația se află în `.devcontainer/devcontainer.json`. Când deschizi un notebook, selectează nucleul **Python (GenAI course)** .

>**De ce să alegi această variantă?**
>Mediu identic cu Codespaces; fără diferențe între dependențe.

### Pasul 0 Instalează componentele suplimentare

Docker Desktop – confirmă că ```docker --version``` funcționează.
Extensia VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Pasul 1 Deschide depozitul în VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code detectează .devcontainer/ și afișează o solicitare.

### Pasul 2 Redeschide în container

Fă clic pe „Reopen in Container”. Prima compilare poate dura câteva minute, timp în care se instalează Python și pachetele cursului.
Când apare promptul terminalului, te afli în container.

## 2.  Opțiunea C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) este un program de instalare simplificat pentru instalarea [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, precum și a câtorva pachete.
Conda este un manager de pachete care facilitează configurarea și comutarea între diferite [**medii virtuale**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python și pachete. Este util și pentru instalarea pachetelor care nu sunt disponibile prin `pip`.

### Pasul 0  Instalează Miniconda

Urmează [ghidul de instalare MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pentru a o configura.

```bash
conda --version
```

### Pasul 1 Creează un mediu virtual

Folosește fișierul `.devcontainer/environment.yml` furnizat în rădăcina depozitului.

### Pasul 2  Completează fișierul de mediu

Fișierul selectează cel mai recent patch Python 3.14 disponibil în canalul Conda `defaults`
. Pachetele Conda pot apărea mai târziu decât o versiune Python.org; folosește Opțiunea A
dacă ai nevoie imediat de interpretorul exact Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Pasul 3 Creează mediul Conda

Rulează comenzile de mai jos în linia de comandă/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consultă [ghidul mediilor Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) dacă întâmpini probleme.

## 2  Opțiunea D – Jupyter clasic / Jupyter Lab (în browser)

> **Pentru cine este această variantă?**  
> Pentru oricine preferă interfața clasică Jupyter sau dorește să ruleze notebookuri fără VS Code.  

### Pasul 1  Asigură-te că Jupyter este instalat

Pentru a porni Jupyter local, deschide terminalul/linia de comandă, navighează la directorul cursului și execută:

```bash
jupyter notebook
```

sau

```bash
jupyterhub
```

Aceasta va porni o instanță Jupyter, iar URL-ul de acces va fi afișat în fereastra liniei de comandă.

După ce accesezi URL-ul, ar trebui să vezi planul cursului și să poți naviga la orice `*.ipynb` fișier. De exemplu, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Adaugă cheile API

Este important să păstrezi cheile API în siguranță atunci când construiești orice tip de aplicație. Îți recomandăm să nu stochezi cheile API direct în cod. Dacă publici aceste date într-un depozit public, pot apărea probleme de securitate și chiar costuri nedorite dacă sunt folosite de o persoană rău intenționată.
Iată un ghid pas cu pas despre cum să creezi un fișier `.env` pentru Python și să adaugi acreditările Microsoft Foundry Models:

> **Notă:** Acest ghid folosește [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) folosește același nivel minim de Python și autentificarea Microsoft Entra ID în locul cheilor API ale modelului; urmează instrucțiunile de configurare din lecția respectivă. Preferi să lucrezi complet offline? Consultă [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Navighează la directorul proiectului**: Deschide terminalul sau promptul de comandă și navighează la directorul rădăcină al proiectului în care dorești să creezi fișierul `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Creează fișierul `.env` Fișier**: Folosește editorul de text preferat pentru a crea un fișier nou numit `.env`. Dacă folosești linia de comandă, poți utiliza `touch` (pe sistemele bazate pe Unix) sau `echo` (pe Windows):

   Sisteme bazate pe Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Editează fișierul `.env` Fișier**: Deschide fișierul `.env` într-un editor de text (de exemplu, VS Code, Notepad++ sau orice alt editor). Adaugă următoarele linii în fișier, înlocuind substituenții cu punctul final al proiectului Microsoft Foundry și cheia API proprii:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvează fișierul**: Salvează modificările și închide editorul de text.

5. **Instalează `python-dotenv`**: Dacă nu ai făcut-o deja, va trebui să instalezi pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` în aplicația Python. Îl poți instala folosind `pip`:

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

Gata! Ai creat cu succes un fișier `.env` , ai adăugat acreditările Microsoft Foundry Models și le-ai încărcat în aplicația Python.

🔐 Nu publica niciodată .env — acesta este deja în .gitignore.
Instrucțiunile complete pentru furnizori se găsesc în [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Ce urmează?

| Vreau să…          | Accesează…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Începe Lecția 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurează un furnizor LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Cunoaște alți cursanți | [Alătură-te serverului nostru Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Depanare

| Simptom                                   | Soluție                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Adaugă Python la PATH sau redeschide terminalul după instalare            |
| `pip` nu se pot compila roțile (Windows)       | `pip install --upgrade pip setuptools wheel` apoi încearcă din nou.        |
| `ModuleNotFoundError: dotenv`             | Rulează `pip install -r requirements.txt` (mediul nu a fost instalat).   |
| Compilarea Docker eșuează *Spațiu insuficient*        | Docker Desktop ▸ *Settings* ▸ *Resources* → mărește dimensiunea discului. |
| VS Code solicită în continuare redeschiderea         | Este posibil să ai ambele Opțiuni active; alege una (mediu virtual **sau** container)|
| Eroare OpenAI 401 / erori 429                   | Verifică `OPENAI_API_KEY` valoarea / limitele de frecvență ale solicitărilor.             |
| Conda nu găsește versiunea Python solicitată    | Verifică versiunile disponibile în canalul selectat sau folosește Opțiunea A pentru versiunea Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->