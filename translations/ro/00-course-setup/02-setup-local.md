# Configurare locală 🖥️

**Folosiți acest ghid dacă preferați să rulați totul pe propriul laptop.**   
Aveți două opțiuni: **(A) Python nativ + mediu virtual** sau **(B) Container de dezvoltare VS Code cu Docker**.  
Alegeți varianta care vi se pare mai ușoară—ambele duc la aceleași lecții.

**Codul local și inferența locală sunt lucruri diferite.** Opțiunile de mai jos instalează pe
mașina dvs. instrumentele cursului; exemplele din cloud necesită în continuare furnizorul respectiv. Pentru inferență
pe dispozitiv, folosiți mediul nativ și [diagnosticarea Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces nu poate accesa adresa de loopback a laptopului dvs., iar într-un container,
`localhost` se referă la acel container, nu la mașina gazdă.

## 1.  Cerințe preliminare

| Instrument               | Versiune / Note                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) recomandată; Python 3.12 este versiunea minimă |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pentru exemplele TypeScript din lecțiile 6–9 și 11 |
| **Git**            | Cea mai recentă (inclus cu Xcode / Git pentru Windows / managerul de pachete Linux)                   |
| **VS Code**        | Opțional, dar recomandat <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Doar* pentru opțiunea B. Instalare gratuită: <https://docs.docker.com/desktop/>                |

> 💡 **Sfat** – Verificați instrumentele într-un terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Pentru exemplele TypeScript, verificați `node --version` înainte de a instala dependențele. În directorul fiecărui exemplu, rulați `npm ci`, `npm run build`, apoi `npm start`. Păstrați compilatorul TypeScript 5 inclus: exemplele folosesc `ts-node`, care necesită un API de compilator pe care TypeScript 7 nu îl oferă.

Python 3.14 primește remedieri de erori și de securitate din partea proiectului Python. Python
3.12 și 3.13 beneficiază în continuare de remedieri de securitate, dar nu sunt punctul de plecare recomandat
pentru un mediu nou. Consultați [starea versiunilor Python](https://devguide.python.org/versions/)
atunci când alegeți un interpretor.

Începeți cu versiunea recomandată, în loc să presupuneți că o versiune Python mai nouă
are pachete pentru fiecare lecție. În special, biblioteca FAISS folosită în Lecția 20
necesită o versiune compilată pentru versiunea dvs. de Python și sistemul de operare.

## 2.  Opțiunea A – Python nativ (cea mai rapidă)

### Pasul 1  Clonați acest depozit

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Pasul 2 Creați și activați un mediu virtual

Mai întâi, rulați `python --version` pentru a verifica ce interpretor folosește terminalul.
Dacă actualizați un mediu existent, creați unul nou folosind noua
instalare Python, în loc să copiați mediul vechi. Un mediu virtual
păstrează pachetele acestui curs separate de cele ale altor proiecte.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Promptul ar trebui să înceapă acum cu (.venv)—asta înseamnă că vă aflați în mediul virtual.

### Pasul 3 Instalați dependențele

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Dacă o lecție are propriul `requirements.txt`, creați un mediu virtual separat
pentru acea lecție și instalați în schimb acel fișier. Astfel, versiunile SDK-urilor rămân compatibile;
de exemplu, Lecția 17 folosește separat un set de componente Agent Framework cu versiuni fixate.

Treceți la Secțiunea 3 pentru [cheile API](#3-add-your-api-keys)

## 2. Opțiunea B – Container de dezvoltare VS Code (Docker)

Am configurat acest depozit și cursul cu un [container de dezvoltare](https://containers.dev?WT.mc_id=academic-105485-koreyst) care păstrează instrumentele .NET, Node.js și Java din imaginea Universal și selectează Python 3.14.11. Configurația se află în `.devcontainer/devcontainer.json`. Când deschideți un notebook, selectați nucleul **Python (cursului GenAI)** .

>**De ce să alegeți această variantă?**
>Mediu identic cu cel din Codespaces; fără variații ale dependențelor.

### Pasul 0 Instalați componentele suplimentare

Docker Desktop – confirmați că ```docker --version``` funcționează.
Extensia VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Pasul 1 Deschideți depozitul în VS Code

Fișier ▸ Deschidere folder… → generative-ai-for-beginners

VS Code detectează .devcontainer/ și afișează o solicitare.

### Pasul 2 Redeschideți în container

Faceți clic pe „Redeschideți în container”. Prima compilare poate dura câteva minute, timp în care se instalează Python și pachetele cursului.
Când apare promptul terminalului, vă aflați în container.

## 2.  Opțiunea C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) este un program de instalare simplificat pentru instalarea [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), a limbajului Python și a câtorva pachete.
Conda este un manager de pachete care facilitează configurarea și comutarea între diferite medii virtuale Python [**virtuale**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) și pachete. Este util și pentru instalarea pachetelor care nu sunt disponibile prin intermediul `pip`.

### Pasul 0  Instalați Miniconda

Urmați [ghidul de instalare MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pentru a o configura.

```bash
conda --version
```

### Pasul 1 Creați un mediu virtual

Folosiți fișierul `.devcontainer/environment.yml` furnizat în rădăcina depozitului.

### Pasul 2  Completați fișierul de mediu

Fișierul selectează cel mai recent patch Python 3.14 disponibil în canalul `defaults`
Conda. Pachetele Conda pot apărea mai târziu decât o versiune Python.org; folosiți Opțiunea A
dacă aveți nevoie imediat de interpretorul Python 3.14.11 exact.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Pasul 3 Creați mediul Conda

Rulați comenzile de mai jos în terminalul/din linia de comandă

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consultați ghidul pentru [mediile Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) dacă întâmpinați probleme.

## 2  Opțiunea D – Jupyter clasic / Jupyter Lab (în browser)

> **Cui i se adresează?**  
> Oricui îi place interfața clasică Jupyter sau dorește să ruleze notebook-uri fără VS Code.  

### Pasul 1  Asigurați-vă că Jupyter este instalat

Pentru a porni Jupyter local, deschideți terminalul/din linia de comandă, navigați la directorul cursului și executați:

```bash
jupyter notebook
```

sau

```bash
jupyterhub
```

Aceasta va porni o instanță Jupyter, iar URL-ul de acces va fi afișat în fereastra liniei de comandă.

După ce accesați URL-ul, ar trebui să vedeți cuprinsul cursului și să puteți naviga la orice `*.ipynb` fișier. De exemplu, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Adăugați cheile API

Este important să vă păstrați cheile API în siguranță atunci când creați orice tip de aplicație. Vă recomandăm să nu stocați chei API direct în cod. Trimiterea acestor detalii într-un depozit public ar putea cauza probleme de securitate și chiar costuri nedorite dacă sunt folosite de o persoană rău intenționată.
Iată un ghid pas cu pas despre cum să creați un fișier `.env` pentru Python și să adăugați acreditările Microsoft Foundry Models:

> **Notă:** Această secțiune configurează exemplele [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) care folosesc chei. Dacă resursa dvs. dezactivează cheile API, nu le activați doar pentru curs: folosiți configurarea fără cheie din [Lecția 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) sau [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local nu necesită o cheie cloud, însă descărcarea inițială a modelelor/necesită o conexiune la rețea, iar perioada de asistență pentru previzualizare nu este încă confirmată.

1. **Navigați la directorul proiectului**: Deschideți terminalul sau promptul de comandă și navigați la directorul rădăcină al proiectului, în care doriți să creați fișierul `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Creați fișierul `.env` de mediu**: Folosiți editorul de text preferat pentru a crea un fișier nou numit `.env`. Dacă folosiți linia de comandă, puteți utiliza `touch` (pe sistemele bazate pe Unix) sau `echo` (pe Windows):

   Sisteme bazate pe Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Editați fișierul `.env` de mediu**: Deschideți fișierul `.env` într-un editor de text (de exemplu, VS Code, Notepad++ sau orice alt editor). Adăugați următoarele linii în fișier, înlocuind substituenții cu punctul final al proiectului Microsoft Foundry și cheia API reale:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvați fișierul**: Salvați modificările și închideți editorul de text.

5. **Instalați `python-dotenv`**: Dacă nu ați făcut-o deja, va trebui să instalați pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` în aplicația Python. Îl puteți instala folosind `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Încărcați variabilele de mediu în scriptul Python**: În scriptul Python, folosiți pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` :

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

Gata! Ați creat cu succes un fișier `.env` , ați adăugat acreditările Microsoft Foundry Models și le-ați încărcat în aplicația Python.

🔐 Nu trimiteți niciodată .env în depozit—este deja inclus în .gitignore.
Instrucțiunile complete pentru furnizori se găsesc în [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Ce urmează?

| Vreau să…          | Accesez…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Încep Lecția 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Configurez un furnizor LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Cunosc alți cursanți | [Alăturați-vă serverului nostru Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Depanare

| Simptom                                   | Soluție                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Adăugați Python la PATH sau redeschideți terminalul după instalare            |
| `pip` nu se pot compila wheels (Windows)       | `pip install --upgrade pip setuptools wheel` apoi încercați din nou.        |
| `ModuleNotFoundError: dotenv`             | Rulați `pip install -r requirements.txt` (mediul nu a fost instalat).   |
| Compilarea Docker eșuează *Nu mai este spațiu disponibil*        | Docker Desktop ▸ *Setări* ▸ *Resurse* → măriți dimensiunea discului. |
| VS Code solicită în continuare redeschiderea         | Este posibil să aveți ambele opțiuni active; alegeți una (venv **sau** container)|
| Eroare OpenAI 401 / Erori 429                   | Verificați `OPENAI_API_KEY` valoarea / și limitele de viteză ale solicitărilor.             |
| Conda nu găsește versiunea Python solicitată    | Verificați versiunile disponibile în canalul selectat sau folosiți Opțiunea A pentru versiunea Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->