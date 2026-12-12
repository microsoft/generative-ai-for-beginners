# Lokalno postavljanje 🖥️

**Upotrijebite ovaj vodič ako radije želite sve pokretati na vlastitom prijenosnom računalu.**   
Imate dvije mogućnosti: **(A) izvorni Python + virtualno okruženje** ili **(B) razvojni spremnik VS Codea s Dockerom**.  
Odaberite ono što vam se čini jednostavnijim — oba vode do istih lekcija.

## 1. Preduvjeti

| Alat               | Verzija / Napomene                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) preporučeno; najmanje Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) za primjere TypeScripta u lekcijama 6–9 i 11 |
| **Git**            | Najnovija (dolazi uz Xcode / Git za Windows / upravitelj paketa za Linux)                   |
| **VS Code**        | Nije obavezno, ali se preporučuje <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Samo* za mogućnost B. Besplatna instalacija: <https://docs.docker.com/desktop/>                |

> 💡 **Savjet** – Provjerite alate u terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Za primjere TypeScripta provjerite `node --version` prije instaliranja ovisnosti. U svakom direktoriju primjera pokrenite `npm ci`, `npm run build`, a zatim `npm start`. Zadržite priloženi prevoditelj TypeScripta 5: primjeri upotrebljavaju `ts-node`, za što je potreban API prevoditelja koji TypeScript 7 ne pruža.

Python 3.14 prima ispravke programskih pogrešaka i sigurnosne ispravke od projekta Python. Python
3.12 i 3.13 i dalje primaju sigurnosne ispravke, ali se ne preporučuju kao
polazna točka za novo okruženje. Provjerite [status verzija Pythona](https://devguide.python.org/versions/)
pri odabiru interpretera.

Počnite s preporučenom verzijom umjesto da pretpostavite kako novije izdanje Pythona
ima pakete za svaku lekciju. Konkretno, biblioteka FAISS koja se upotrebljava u lekciji 20
zahtijeva verziju izrađenu za vašu verziju Pythona i operacijski sustav.

## 2. Mogućnost A – izvorni Python (najbrže)

### 1. korak Klonirajte ovaj repozitorij

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. korak Izradite i aktivirajte virtualno okruženje

Najprije pokrenite `python --version` kako biste provjerili koji interpreter upotrebljava vaš terminal.
Ako nadograđujete postojeće okruženje, izradite novo pomoću novije
instalacije Pythona umjesto da kopirate staro okruženje. Virtualno okruženje
drži pakete ovog tečaja odvojeno od ostalih projekata.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Upit bi sada trebao počinjati s (.venv)— to znači da ste unutar okruženja.

### 3. korak Instalirajte ovisnosti

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ako lekcija ima vlastitu datoteku `requirements.txt`, izradite zasebno virtualno okruženje
za tu lekciju i umjesto toga instalirajte tu datoteku. Tako su verzije SDK-a
za nju usklađene; primjerice, u lekciji 17 upotrebljava se zasebno zaključani skup Agent Frameworka.

Prijeđite na 3. odjeljak o [API ključevima](#3-add-your-api-keys)

## 2. Mogućnost B – razvojni spremnik VS Codea (Docker)

Ovaj smo repozitorij i tečaj postavili pomoću [razvojnog spremnika](https://containers.dev?WT.mc_id=academic-105485-koreyst) koji sadrži alate .NET, Node.js i Java iz Universal slike te odabire Python 3.14.11. Konfiguracija se nalazi u datoteci `.devcontainer/devcontainer.json`. Pri otvaranju bilježnice odaberite jezgru **Python (tečaja GenAI)** .

>**Zašto odabrati ovu mogućnost?**
>Isto okruženje kao u Codespacesu; nema odstupanja među ovisnostima.

### 0. korak Instalirajte dodatne komponente

Docker Desktop – provjerite ```docker --version``` radi li.
proširenje VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### 1. korak Otvorite repozitorij u VS Codeu

Datoteka ▸ Otvori mapu… → generative-ai-for-beginners

VS Code prepoznaje .devcontainer/ i prikazuje upit.

### 2. korak Ponovno otvorite u spremniku

Kliknite „Ponovno otvori u spremniku”. Prva izgradnja može potrajati nekoliko minuta dok se instaliraju Python i paketi tečaja.
Kad se pojavi upit terminala, nalazite se unutar spremnika.

## 2. Mogućnost C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) lagani je instalacijski program za instalaciju [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i nekoliko paketa.
Conda je sama po sebi upravitelj paketa koji olakšava postavljanje i prebacivanje između različitih [**virtualnih okruženja**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) i paketa za Python. Korisna je i za instaliranje paketa koji nisu dostupni putem `pip`.

### 0. korak Instalirajte Minicondu

Slijedite [vodič za instalaciju MiniConde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) da biste je postavili.

```bash
conda --version
```

### 1. korak Izradite virtualno okruženje

Upotrijebite priloženu `.devcontainer/environment.yml` datoteku iz korijenskog direktorija repozitorija.

### 2. korak Ispunite datoteku okruženja

Datoteka odabire najnoviju zakrpu Pythona 3.14 dostupnu u Condinom `defaults`
kanalu. Condini paketi mogu postati dostupni kasnije od izdanja na Python.org; upotrijebite mogućnost A
ako vam je odmah potreban točno interpreter Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. korak Izradite Condino okruženje

Pokrenite naredbe u nastavku u svojem terminalu/naredbenog retka

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Pogledajte vodič za [Condina okruženja](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) ako naiđete na probleme.

## 2. Mogućnost D – klasični Jupyter / Jupyter Lab (u pregledniku)

> **Kome je ovo namijenjeno?**  
> Svima koji vole klasično sučelje Jupytera ili žele pokretati bilježnice bez VS Codea.  

### 1. korak Provjerite je li Jupyter instaliran

Da biste lokalno pokrenuli Jupyter, otvorite terminal/naredbenog retka, prijeđite u direktorij tečaja i pokrenite:

```bash
jupyter notebook
```

ili

```bash
jupyterhub
```

Time će se pokrenuti instanca Jupytera, a URL za pristup prikazat će se u prozoru naredbenog retka.

Nakon što otvorite URL, trebali biste vidjeti pregled sadržaja tečaja i moći prijeći na bilo koju `*.ipynb` datoteku. Na primjer, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodajte API ključeve

Pri izradi bilo koje vrste aplikacije važno je čuvati API ključeve na sigurnom. Preporučujemo da API ključeve ne pohranjujete izravno u kod. Predaja tih podataka u javni repozitorij može dovesti do sigurnosnih problema, pa čak i neželjenih troškova ako ih zloupotrijebi zlonamjerna osoba.
Evo vodiča korak po korak za izradu datoteke `.env` za Python i dodavanje vjerodajnica za Microsoft Foundry Models:

> **Napomena:** U ovom se vodiču upotrebljavaju [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [U lekciji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) upotrebljavaju se isti minimalni zahtjevi za Python i provjera autentičnosti Microsoft Entra ID-jem umjesto API ključeva modela; slijedite upute za postavljanje unutar te lekcije. Želite li sve obavljati izvan mreže? Pogledajte [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Prijeđite u direktorij projekta**: Otvorite terminal ili naredbeni redak i prijeđite u korijenski direktorij projekta u kojem želite izraditi `.env` datoteku.

   ```bash
   cd path/to/your/project
   ```

2. **Izradite `.env` datoteku**: U željenom uređivaču teksta izradite novu datoteku pod nazivom `.env`. Ako upotrebljavate naredbeni redak, možete upotrijebiti `touch` (na sustavima temeljenima na Unixu) ili `echo` (u sustavu Windows):

   Sustavi temeljeni na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite `.env` datoteku**: Otvorite `.env` datoteku u uređivaču teksta (npr. VS Codeu, Notepadu++ ili bilo kojem drugom uređivaču). Dodajte u datoteku sljedeće retke i zamijenite rezervirana mjesta stvarnom krajnjom točkom projekta Microsoft Foundry i API ključem:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spremite datoteku**: Spremite promjene i zatvorite uređivač teksta.

5. **Instalirajte `python-dotenv`**: Ako to već niste učinili, morat ćete instalirati paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` u aplikaciju Python. Možete ga instalirati pomoću `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Učitajte varijable okruženja u skripti Python**: U skripti Python upotrijebite paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` :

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

To je sve! Uspješno ste izradili datoteku `.env` , dodali vjerodajnice za Microsoft Foundry Models i učitali ih u aplikaciju Python.

🔐 Nikad nemojte predavati .env — već se nalazi u .gitignore.
Cjelovite upute za davatelje usluga nalaze se u [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Što dalje?

| Želim…          | Idi na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Započni 1. lekciju      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Postavi davatelja LLM-a | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Upoznaj druge polaznike | [Pridruži se našem Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Otklanjanje poteškoća

| Simptom                                   | Rješenje                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodajte Python u PATH ili ponovno otvorite terminal nakon instalacije            |
| `pip` nije moguće izraditi kotačiće (Windows)       | `pip install --upgrade pip setuptools wheel` pa pokušajte ponovno.        |
| `ModuleNotFoundError: dotenv`             | Pokrenite `pip install -r requirements.txt` (okruženje nije instalirano).   |
| Izgradnja Dockera ne uspijeva *Nema više prostora*        | Docker Desktop ▸ *Postavke* ▸ *Resursi* → povećajte veličinu diska. |
| VS Code stalno traži ponovno otvaranje         | Možda su aktivne obje mogućnosti; odaberite jednu (virtualno okruženje **ili** spremnik)|
| Pogreška OpenAI 401 / pogreške 429                   | Provjerite `OPENAI_API_KEY` vrijednost / ograničenja brzine zahtjeva.             |
| Conda ne može pronaći traženu verziju Pythona    | Provjerite dostupne verzije u odabranom kanalu ili upotrijebite mogućnost A za izdanje s Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->