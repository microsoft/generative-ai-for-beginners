# Lokalno postavljanje 🖥️

**Upotrijebite ovaj vodič ako želite sve pokretati na vlastitom prijenosnom računalu.**   
Imate dva načina: **(A) izvorni Python + virtualno okruženje** ili **(B) razvojni spremnik VS Codea s Dockerom**.  
Odaberite što vam je lakše — oba vode do istih lekcija.

**Lokalni kod i lokalno izvođenje zaključivanja nisu isto.** Opcije u nastavku instaliraju alate za tečaj
na vaše računalo; primjeri u oblaku i dalje zahtijevaju odgovarajućeg davatelja usluge. Za izvođenje zaključivanja na uređaju upotrijebite izvorno okruženje i
dijagnostiku Foundry Local [dijagnostika Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces ne može pristupiti adresi povratne petlje vašeg prijenosnog računala, a spremnikova
`localhost` odnosi se na taj spremnik, a ne na glavno računalo.

## 1. Preduvjeti

| Alat               | Verzija / Napomene                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) preporučuje se; najmanje Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) za primjere TypeScripta u lekcijama 6–9 i 11 |
| **Git**            | Najnovija (dolazi uz Xcode / Git za Windows / upravitelj paketa za Linux)                   |
| **VS Code**        | Neobavezno, ali preporučeno <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Samo* za opciju B. Besplatna instalacija: <https://docs.docker.com/desktop/>                |

> 💡 **Savjet** – Provjerite alate u terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Za primjere TypeScripta provjerite `node --version` prije instaliranja ovisnosti. U direktoriju svakog primjera pokrenite `npm ci`, `npm run build`, a zatim `npm start`. Zadržite uključeni prevoditelj TypeScript 5: primjeri upotrebljavaju `ts-node`, za što je potreban API prevoditelja koji TypeScript 7 ne nudi.

Python 3.14 prima ispravke programskih pogrešaka i sigurnosne zakrpe od projekta Python. Python
3.12 i 3.13 i dalje primaju sigurnosne zakrpe, ali se ne preporučuju kao početna
točka za novo okruženje. Provjerite [status verzija Pythona](https://devguide.python.org/versions/)
pri odabiru interpretera.

Započnite s preporučenom verzijom umjesto da pretpostavite kako novije izdanje Pythona
ima pakete za svaku lekciju. Konkretno, biblioteka FAISS koja se upotrebljava u lekciji 20
zahtijeva međuverziju za vašu verziju Pythona i operacijski sustav.

## 2. Opcija A – izvorni Python (najbrže)

### 1. korak: klonirajte ovaj repozitorij

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. korak: izradite i aktivirajte virtualno okruženje

Najprije pokrenite `python --version` da biste provjerili koji interpreter upotrebljava vaš terminal.
Ako nadograđujete postojeće okruženje, izradite novo s novijom
instalacijom Pythona umjesto da kopirate staro okruženje. Virtualno okruženje
drži pakete ovog tečaja odvojenima od paketa drugih projekata.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Upit u terminalu sada bi trebao počinjati s (.venv)— to znači da ste unutar okruženja.

### 3. korak: instalirajte ovisnosti

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ako lekcija ima vlastitu `requirements.txt`, izradite zasebno virtualno okruženje
za tu lekciju i umjesto toga instalirajte tu datoteku. Tako će verzije SDK-a ostati zajedno;
na primjer, lekcija 17 upotrebljava zaseban, zaključan skup paketa Agent Framework.

Prijeđite na 3. odjeljak o [API ključevima](#3-add-your-api-keys)

## 2. opcija B – razvojni spremnik VS Codea (Docker)

Ovaj smo repozitorij i tečaj postavili s pomoću [razvojnog spremnika](https://containers.dev?WT.mc_id=academic-105485-koreyst) koji uključuje alate .NET, Node.js i Java iz univerzalne slike te odabire Python 3.14.11. Konfiguracija se nalazi u `.devcontainer/devcontainer.json`. Pri otvaranju bilježnice odaberite jezgru **Python (tečaja GenAI)** .

>**Zašto odabrati ovu mogućnost?**
>Okruženje je jednako onome u Codespacesu; nema odstupanja u ovisnostima.

### 0. korak: instalirajte dodatne komponente

Docker Desktop – provjerite da ```docker --version``` radi.
Proširenje VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### 1. korak: otvorite repozitorij u VS Codeu

Datoteka ▸ Otvori mapu… → generative-ai-for-beginners

VS Code prepoznaje .devcontainer/ i prikazuje upit.

### 2. korak: ponovno otvorite u spremniku

Kliknite „Ponovno otvori u spremniku”. Prva izgradnja može potrajati nekoliko minuta dok se instaliraju Python i paketi tečaja.
Kad se prikaže upit terminala, nalazite se unutar spremnika.

## 2. opcija C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) lagani je instalacijski program za instaliranje [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i nekoliko paketa.
Conda je upravitelj paketa koji olakšava postavljanje i prebacivanje između različitih Pythonovih [**virtualnih okruženja**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) i paketa. Korisna je i za instaliranje paketa koji nisu dostupni putem `pip`.

### 0. korak: instalirajte Minicondu

Slijedite [vodič za instalaciju Miniconde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) da biste je postavili.

```bash
conda --version
```

### 1. korak: izradite virtualno okruženje

Upotrijebite priloženu `.devcontainer/environment.yml` datoteku iz korijena repozitorija.

### 2. korak: popunite datoteku okruženja

Datoteka odabire najnoviju zakrpu Pythona 3.14 dostupnu u Condinu `defaults`
kanalu. Condini paketi mogu biti dostupni kasnije od izdanja na Python.org; upotrijebite opciju A
ako vam je odmah potreban točno interpreter Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. korak: izradite Condino okruženje

Pokrenite naredbe u nastavku u svojem terminalu/naredbenog retka

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ako naiđete na probleme, pogledajte [vodič za Condina okruženja](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. opcija D – klasični Jupyter / Jupyter Lab (u pregledniku)

> **Kome je namijenjena ova mogućnost?**  
> Svima koji vole klasično sučelje Jupytera ili žele pokretati bilježnice bez VS Codea.  

### 1. korak: provjerite je li Jupyter instaliran

Da biste lokalno pokrenuli Jupyter, otvorite terminal/naredbenog retka, prijeđite u direktorij tečaja i pokrenite:

```bash
jupyter notebook
```

ili

```bash
jupyterhub
```

Pokrenut će se instanca Jupytera, a URL za pristup prikazat će se u prozoru naredbenog retka.

Kad otvorite URL, trebali biste vidjeti pregled tečaja i moći prijeći na bilo koju `*.ipynb` datoteku. Na primjer, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodajte svoje API ključeve

Važno je čuvati API ključeve na sigurnom pri izradi bilo koje vrste aplikacije. Preporučujemo da API ključeve ne pohranjujete izravno u kod. Predaja tih podataka u javni repozitorij može dovesti do sigurnosnih problema, pa čak i neželjenih troškova ako ih zlonamjerna osoba iskoristi.
Evo vodiča korak po korak za izradu datoteke `.env` za Python i dodavanje vjerodajnica za Microsoft Foundry Models:

> **Napomena:** U ovom se odjeljku konfiguriraju primjeri koji upotrebljavaju ključeve za [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) primjere. Ako vaš resurs ne dopušta API ključeve, nemojte ih omogućivati samo za ovaj tečaj: upotrijebite postavljanje bez ključa u [lekciji 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ili u [lekciji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Za Foundry Local nije potreban ključ za oblak, no početna preuzimanja modela/za izvođenje zahtijevaju mrežnu vezu, a trajanje podrške za pretpregled nije potvrđeno.

1. **Prijeđite u direktorij svojeg projekta**: Otvorite terminal ili naredbeni redak i prijeđite u korijenski direktorij projekta u kojem želite izraditi datoteku `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Izradite datoteku `.env` Datoteka**: Upotrijebite željeni uređivač teksta da biste izradili novu datoteku naziva `.env`. Ako upotrebljavate naredbeni redak, možete upotrijebiti `touch` (na sustavima temeljenima na Unixu) ili `echo` (u sustavu Windows):

   Sustavi temeljeni na Unixu:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite datoteku `.env` Datoteka**: Otvorite datoteku `.env` u uređivaču teksta (npr. VS Codeu, Notepad++-u ili nekom drugom uređivaču). Dodajte sljedeće retke u datoteku i zamijenite rezervirana mjesta stvarnom krajnjom točkom projekta Microsoft Foundry i API ključem:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spremite datoteku**: Spremite promjene i zatvorite uređivač teksta.

5. **Instalirajte `python-dotenv`**: Ako to još niste učinili, morat ćete instalirati paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` u svoju Pythonovu aplikaciju. Možete ga instalirati pomoću `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Učitajte varijable okruženja u Pythonovu skriptu**: U Pythonovoj skripti upotrijebite paket `python-dotenv` za učitavanje varijabli okruženja iz datoteke `.env` :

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

I to je to! Uspješno ste izradili datoteku `.env` , dodali vjerodajnice za Microsoft Foundry Models i učitali ih u Pythonovu aplikaciju.

🔐 Nikad nemojte predati .env u repozitorij — već se nalazi u .gitignore.
Cjelovite upute za davatelje usluga nalaze se u [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Što dalje?

| Želim…          | Prijeđi na…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Započni lekciju 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Postavi davatelja usluge LLM-a | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Upoznaj druge polaznike | [Pridruži se našem Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Otklanjanje poteškoća

| Simptom                                   | Rješenje                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodajte Python u PATH ili ponovno otvorite terminal nakon instalacije            |
| `pip` nije moguće izraditi kotačiće (Windows)       | `pip install --upgrade pip setuptools wheel` pa pokušajte ponovno.        |
| `ModuleNotFoundError: dotenv`             | Pokrenite `pip install -r requirements.txt` (okruženje nije instalirano).   |
| Izgradnja Dockera ne uspijeva *Nema više prostora*        | Docker Desktop ▸ *Postavke* ▸ *Resursi* → povećajte veličinu diska. |
| VS Code stalno traži ponovno otvaranje         | Možda su aktivne obje opcije; odaberite jednu (virtualno okruženje **ili** spremnik)|
| Pogreška 401 OpenAI-ja / pogreške 429                   | Provjerite `OPENAI_API_KEY` vrijednost / ograničenja brzine zahtjeva.             |
| Conda ne može pronaći traženu verziju Pythona    | Provjerite dostupne verzije u odabranom kanalu ili upotrijebite opciju A za izdanje s Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->