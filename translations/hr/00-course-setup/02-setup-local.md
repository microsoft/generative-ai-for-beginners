# Lokalno postavljanje 🖥️

**Upotrijebite ovaj vodič ako sve radije pokrećete na vlastitom prijenosnom računalu.**   
Imate dvije mogućnosti: **(A) izvorni Python + virtualno okruženje** ili **(B) VS Code Dev Container s Dockerom**.  
Odaberite što vam se čini jednostavnijim — obje mogućnosti vode do istih lekcija.

## 1.  Preduvjeti

| Alat               | Verzija / napomene                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (preuzmite ga s <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) za primjere TypeScript u lekcijama 6–9 i 11 |
| **Git**            | Najnovija verzija (dolazi uz Xcode / Git za Windows / upravitelj paketa za Linux)                   |
| **VS Code**        | Nije obavezan, ali preporučuje se <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Samo* za mogućnost B. Besplatna instalacija: <https://docs.docker.com/desktop/>                |

> 💡 **Savjet** – Provjerite alate u terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Za primjere TypeScript provjerite `node --version` prije instaliranja ovisnosti. U svakom direktoriju s primjerima pokrenite `npm ci`, `npm run build` i `npm start`. Zadržite uključeni prevoditelj TypeScript 5: primjeri koriste `ts-node`, kojem je potreban API prevoditelja koji TypeScript 7 ne nudi.

## 2.  Mogućnost A – Izvorni Python (najbrže)

### 1. korak  Klonirajte ovaj repozitorij

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. korak Stvorite i aktivirajte virtualno okruženje

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Poziv bi sada trebao počinjati s (.venv) — to znači da ste unutar okruženja.

### 3. korak Instalirajte ovisnosti

```bash
pip install -r requirements.txt
```

Prijeđite na 3. odjeljak o [API ključevima](#3-add-your-api-keys)

## 2. Mogućnost B – VS Code Dev Container (Docker)

Ovaj smo repozitorij i tečaj postavili pomoću [razvojnog spremnika](https://containers.dev?WT.mc_id=academic-105485-koreyst) s univerzalnim okruženjem koje podržava razvoj u Pythonu 3, .NET-u, Node.jsu i Javi. Povezana konfiguracija definirana je u datoteci `devcontainer.json`, koja se nalazi u mapi `.devcontainer/` u korijenu ovog repozitorija.

>**Zašto odabrati ovu mogućnost?**
>Okruženje je jednako onome u Codespacesu; nema razilaženja u ovisnostima.

### 0. korak Instalirajte dodatne komponente

Docker Desktop – provjerite radi li ```docker --version```.
VS Code Remote – proširenje Containers (ID: ms-vscode-remote.remote-containers).

### 1. korak Otvorite repozitorij u VS Codeu

Datoteka ▸ Otvori mapu…  → generative-ai-for-beginners

VS Code prepoznaje .devcontainer/ i prikazuje upit.

### 2. korak Ponovno otvorite u spremniku

Kliknite „Reopen in Container”. Docker će izraditi sliku (prvi put traje ≈ 3 min).
Kad se pojavi upit terminala, nalazite se unutar spremnika.

## 2.  Mogućnost C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je lagani instalacijski program za instalaciju [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i nekoliko paketa.
Sama Conda je upravitelj paketa koji olakšava postavljanje i prebacivanje između različitih [**virtualnih okruženja**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) za Python i paketa. Korisna je i za instalaciju paketa koji nisu dostupni putem `pip`.

### 0. korak  Instalirajte Minicondu

Slijedite [vodič za instalaciju MiniConde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) da biste je postavili.

```bash
conda --version
```

### 1. korak Stvorite virtualno okruženje

Stvorite novu datoteku okruženja (*environment.yml*). Ako pratite upute koristeći Codespaces, izradite je unutar direktorija `.devcontainer`, odnosno `.devcontainer/environment.yml`.

### 2. korak  Ispunite datoteku okruženja

Dodajte sljedeći isječak u  `environment.yml`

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

### 3. korak Izradite okruženje Conda

Pokrenite naredbe u nastavku u naredbenom retku/terminalu

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Ako naiđete na probleme, pogledajte [vodič za okruženja Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  Mogućnost D – Klasični Jupyter / Jupyter Lab (u pregledniku)

> **Kome je ovo namijenjeno?**  
> Svima koji vole klasično sučelje Jupytera ili žele pokretati bilježnice bez VS Codea.  

### 1. korak  Provjerite je li Jupyter instaliran

Da biste lokalno pokrenuli Jupyter, otvorite terminal/naredbeni redak, prijeđite u direktorij tečaja i izvršite:

```bash
jupyter notebook
```

ili

```bash
jupyterhub
```

Time će se pokrenuti instanca Jupytera, a URL za pristup prikazat će se u prozoru naredbenog retka.

Nakon što otvorite URL, trebali biste vidjeti pregled tečaja i moći prijeći na bilo koju datoteku `*.ipynb`. Na primjer, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodajte svoje API ključeve

Važno je čuvati svoje API ključeve na sigurnom prilikom izrade bilo koje vrste aplikacije. Preporučujemo da API ključeve ne pohranjujete izravno u kod. Objavljivanje tih podataka u javnom repozitoriju moglo bi uzrokovati sigurnosne probleme, pa čak i neželjene troškove ako ih iskoristi zlonamjerna osoba.
U nastavku je vodič korak po korak za izradu datoteke `.env` za Python i dodavanje vjerodajnica za Microsoft Foundry Models:

> **Napomena:** Ovaj vodič koristi [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). Za [lekciju 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) potreban je Python 3.11+ i koristi se provjera autentičnosti Microsoft Entra ID umjesto API ključeva modela; slijedite upute za postavljanje u samoj lekciji. Želite raditi potpuno izvan mreže? Pogledajte [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Prijeđite u direktorij projekta**: Otvorite terminal ili naredbeni redak i prijeđite u korijenski direktorij projekta u kojem želite izraditi datoteku `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Izradite datoteku `.env`**: Pomoću željenog uređivača teksta izradite novu datoteku pod nazivom `.env`. Ako koristite naredbeni redak, možete upotrijebiti `touch` (u sustavima temeljenima na Unixu) ili `echo` (u sustavu Windows):

   Sustavi temeljeni na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite datoteku `.env`**: Otvorite datoteku `.env` u uređivaču teksta (npr. VS Codeu, Notepadu++ ili nekom drugom uređivaču). U datoteku dodajte sljedeće retke i zamijenite rezervirana mjesta stvarnom krajnjom točkom projekta Microsoft Foundry i API ključem:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spremite datoteku**: Spremite promjene i zatvorite uređivač teksta.

5. **Instalirajte `python-dotenv`**: Ako to već niste učinili, morat ćete instalirati paket `python-dotenv` da biste učitali varijable okruženja iz datoteke `.env` u Python aplikaciju. Možete ga instalirati pomoću naredbe `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Učitajte varijable okruženja u Python skriptu**: U Python skripti upotrijebite paket `python-dotenv` da biste učitali varijable okruženja iz datoteke `.env`:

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

To je to! Uspješno ste izradili datoteku `.env`, dodali vjerodajnice za Microsoft Foundry Models i učitali ih u Python aplikaciju.

🔐 Nikad nemojte uvrstiti .env u repozitorij — već se nalazi u .gitignoreu.
Potpune upute za davatelje usluga nalaze se u [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Što dalje?

| Želim…              | Idite na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Započeti 1. lekciju | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Postaviti davatelja LLM-a | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Upoznati druge polaznike | [Pridružite se našem Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Otklanjanje poteškoća

| Simptom                                   | Rješenje                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodajte Python u PATH ili nakon instalacije ponovno otvorite terminal            |
| `pip` ne može izraditi wheels (Windows)       | `pip install --upgrade pip setuptools wheel` pa pokušajte ponovno.        |
| `ModuleNotFoundError: dotenv`             | Pokrenite `pip install -r requirements.txt` (okruženje nije instalirano).   |
| Izrada Docker slike ne uspijeva *Nema više prostora*        | Docker Desktop ▸ *Postavke* ▸ *Resursi* → povećajte veličinu diska. |
| VS Code stalno traži ponovno otvaranje         | Možda su aktivne obje mogućnosti; odaberite jednu (venv **ili** spremnik)|
| Pogreške OpenAI 401 / 429                   | Provjerite vrijednost `OPENAI_API_KEY` / ograničenja učestalosti zahtjeva.             |
| Pogreške pri korištenju Conde                        | Instalirajte biblioteke Microsoft AI pomoću `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->