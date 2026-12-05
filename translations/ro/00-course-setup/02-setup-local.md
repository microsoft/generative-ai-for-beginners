# Configurare locală 🖥️

**Folosește acest ghid dacă preferi să rulezi totul pe laptopul tău.**  
Ai două opțiuni: **(A) Python nativ + virtual-env** sau **(B) VS Code Dev Container cu Docker**.  
Alege ce ți se pare mai ușor — ambele duc la aceleași lecții.

## 1.  Cerințe preliminare

| Unealtă            | Versiune / Note                                                                       |
|--------------------|-------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (obține-l de la <https://python.org>)                                   |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) pentru mostrele TypeScript din lecțiile 6-9 și 11 |
| **Git**            | Ultima versiune (vine cu Xcode / Git pentru Windows / manager pachete Linux)        |
| **VS Code**        | Opțional, dar recomandat <https://code.visualstudio.com>                                  |
| **Docker Desktop** | *Numai* pentru Opțiunea B. Instalare gratuită: <https://docs.docker.com/desktop/>            |

> 💡 **Sfat** – Verifică uneltele în terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Pentru mostrele TypeScript, verifică `node --version` înainte de a instala dependențele. În fiecare director al mostrei, rulează `npm ci`, `npm run build` și `npm start`. Păstrează compilatorul TypeScript 5 inclus: mostrele folosesc `ts-node`, care necesită o API de compilator pe care TypeScript 7 nu o oferă.

## 2.  Opțiunea A – Python nativ (cel mai rapid)

### Pasul 1  Clonează acest repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Pasul 2 Creează și activează un mediu virtual

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Promptul ar trebui acum să înceapă cu (.venv) — asta înseamnă că ești în mediu.

### Pasul 3 Instalează dependențele

```bash
pip install -r requirements.txt
```

Sari la Secțiunea 3 despre [Chei API](#3-add-your-api-keys)

## 2. Opțiunea B – VS Code Dev Container (Docker)

Am configurat acest depozit și curs cu un [container de dezvoltare](https://containers.dev?WT.mc_id=academic-105485-koreyst) care are un runtime Universal ce poate suporta dezvoltarea Python3, .NET, Node.js și Java. Configurația asociată este definită în fișierul `devcontainer.json` aflat în dosarul `.devcontainer/` din rădăcina acestui depozit.

>**De ce să alegi asta?**
>Mediu identic cu Codespaces; fără devieri în dependențe.

### Pasul 0 Instalează suplimentele

Docker Desktop – confirmă că ```docker --version``` funcționează.
Extensia VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Pasul 1 Deschide repo-ul în VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code detectează .devcontainer/ și afișează un prompt.

### Pasul 2 Redeschide în container

Apasă „Reopen in Container”. Docker construiește imaginea (≈ 3 min la prima rulare).
Când apare promptul terminalului, ești în container.

## 2.  Opțiunea C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) este un instalator ușor pentru a instala [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, precum și câteva pachete.
Conda este un manager de pachete care face ușoară configurarea și schimbarea între diferite [**medii virtuale**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) și pachete Python. De asemenea, este util pentru instalarea pachetelor care nu sunt disponibile prin `pip`.

### Pasul 0  Instalează Miniconda

Urmează [ghidul de instalare MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pentru a îl configura.

```bash
conda --version
```

### Pasul 1 Creează un mediu virtual

Creează un fișier de mediu nou (*environment.yml*). Dacă urmezi folosind Codespaces, creează-l în directorul `.devcontainer`, adică `.devcontainer/environment.yml`.

### Pasul 2  Completează fișierul de mediu

Adaugă următorul fragment în `environment.yml`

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

### Pasul 3 Creează mediul Conda

Rulează comenzile de mai jos în linia de comandă/terminalul tău

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Consultă [ghidul mediilor Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) dacă întâmpini probleme.

## 2  Opțiunea D – Jupyter clasic / Jupyter Lab (în browser)

> **Pentru cine este?**  
> Pentru oricine iubește interfața clasică Jupyter sau vrea să ruleze notebook-uri fără VS Code.  

### Pasul 1  Asigură-te că Jupyter este instalat

Pentru a porni Jupyter local, deschide terminalul/linia de comandă, navighează în directorul cursului și execută:

```bash
jupyter notebook
```

sau

```bash
jupyterhub
```

Aceasta va porni o instanță Jupyter iar URL-ul de acces va fi afișat în fereastra liniei de comandă.

Odată ce accesezi URL-ul, ar trebui să vezi cuprinsul cursului și să poți naviga către orice fișier `*.ipynb`. De exemplu, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Adaugă Cheile API

Păstrarea cheilor API în siguranță este importantă când construiești orice fel de aplicație. Recomandăm să nu stochezi cheile API direct în codul tău. Încadrarea acestor detalii într-un depozit public poate cauza probleme de securitate și chiar costuri nedorite dacă sunt folosite de o persoană rău intenționată.
Iată un ghid pas cu pas despre cum să creezi un fișier `.env` pentru Python și să adaugi datele tale de conectare Microsoft Foundry Models:

> **Notă:** Acest ghid folosește [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lecția 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) necesită Python 3.11+ și folosește autentificare Microsoft Entra ID în loc de chei API; urmează configurarea locală a lecției. Preferi să lucrezi complet offline? Vezi [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Navighează la directorul proiectului**: Deschide terminalul sau promptul de comandă și navighează la directorul rădăcină al proiectului unde dorești să creezi fișierul `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Creează fișierul `.env`**: Folosește editorul tău preferat pentru a crea un fișier nou numit `.env`. Dacă folosești linia de comandă, poți folosi `touch` (pe sisteme bazate pe Unix) sau `echo` (pe Windows):

   Sisteme bazate pe Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Editează fișierul `.env`**: Deschide fișierul `.env` într-un editor de text (de ex. VS Code, Notepad++, sau orice alt editor). Adaugă următoarele linii în fișier, înlocuind locurile rezervate cu endpoint-ul tău Microsoft Foundry și cheia API reală:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvează fișierul**: Salvează modificările și închide editorul de text.

5. **Instalează `python-dotenv`**: Dacă nu ai făcut-o deja, va trebui să instalezi pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env` în aplicația ta Python. Îl poți instala folosind `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Încarcă variabilele de mediu în scriptul tău Python**: În scriptul Python, folosește pachetul `python-dotenv` pentru a încărca variabilele de mediu din fișierul `.env`:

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

Gata! Ai creat cu succes fișierul `.env`, ai adăugat datele Microsoft Foundry Models și le-ai încărcat în aplicația ta Python.

🔐 Nu face commit la .env — este deja în .gitignore.
Instrucțiunile complete ale furnizorului sunt disponibile în [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Ce urmează?

| Vreau să…            | Merg la…                                                      |
|---------------------|----------------------------------------------------------------|
| Să încep Lecția 1   | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)                   |
| Să configurez un furnizor LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)              |
| Să cunosc alți cursanți | [Alătură-te Discord-ului nostru](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)    |

## 5. Depanare

| Simptom                                       | Soluție                                                          |
|-----------------------------------------------|-----------------------------------------------------------------|
| `python not found`                            | Adaugă Python în PATH sau redeschide terminalul după instalare  |
| `pip` nu poate construi wheels (Windows) | Instalează `pip install --upgrade pip setuptools wheel` apoi încearcă din nou.            |
| `ModuleNotFoundError: dotenv`                             | Rulează `pip install -r requirements.txt` (mediul nu a fost instalat).         |
| Docker build eșuează *No space left*          | Docker Desktop ▸ *Settings* ▸ *Resources* → mărește spațiul pe disc. |
| VS Code continuă să ceară redeschiderea         | Poate ai ambele opțiuni active; alege una (venv **sau** container)|
| Erori OpenAI 401 / 429                         | Verifică valoarea `OPENAI_API_KEY` / limitele de rate ale cererilor.|
| Erori folosind Conda                            | Instalează librăriile Microsoft AI folosind `conda install -c microsoft azure-ai-ml`  |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->