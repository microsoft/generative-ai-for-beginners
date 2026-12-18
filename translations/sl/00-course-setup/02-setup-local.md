# Lokalna namestitev 🖥️

**Ta vodnik uporabite, če želite vse izvajati na svojem prenosniku.**   
Na voljo sta dve možnosti: **(A) izvirni Python + virtualno okolje** ali **(B) vsebnik za razvijalce VS Code z Dockerjem**.  
Izberite možnost, ki se vam zdi preprostejša — obe vodita do istih lekcij.

## 1.  Predpogoji

| Orodje               | Različica / Opombe                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) priporočeno; najmanj Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) za vzorce TypeScript v lekcijah 6–9 in 11 |
| **Git**            | Najnovejša (priložen Xcode / Git za Windows / upravitelj paketov Linux)                   |
| **VS Code**        | Izbirno, vendar priporočeno <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Samo* za možnost B. Brezplačna namestitev: <https://docs.docker.com/desktop/>                |

> 💡 **Namig** – Orodja preverite v terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Za vzorce TypeScript preverite `node --version` pred namestitvijo odvisnosti. V vsakem imeniku vzorca zaženite `npm ci`, `npm run build`, nato pa `npm start`. Ohranite priloženi prevajalnik TypeScript 5: vzorci uporabljajo `ts-node`, za kar je potreben API prevajalnika, ki ga TypeScript 7 ne ponuja.

Projekt Python za različico 3.14 zagotavlja popravke napak in varnostne popravke. Različici Python
3.12 in 3.13 še vedno prejemata varnostne popravke, vendar nista priporočeni
izhodiščni točki za novo okolje. Oglejte si [stanje različic Pythona](https://devguide.python.org/versions/)
pri izbiri tolmača.

Začnite s priporočeno različico, namesto da bi predvidevali, da so za novejšo izdajo Pythona
na voljo paketi za vsako lekcijo. Knjižnica FAISS, uporabljena v lekciji 20, zlasti
potrebuje različico za vašo različico Pythona in operacijski sistem.

## 2.  Možnost A – izvirni Python (najhitrejša)

### 1. korak: Klonirajte ta repozitorij

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. korak: Ustvarite in aktivirajte virtualno okolje

Najprej zaženite `python --version` da preverite, kateri tolmač uporablja vaš terminal.
Če nadgrajujete obstoječe okolje, ustvarite novo z novejšo
namestitvijo Pythona, namesto da kopirate staro okolje. Virtualno okolje
ohranja pakete tega tečaja ločene od drugih projektov.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Pozivni niz bi se zdaj moral začeti z (.venv)— to pomeni, da ste v virtualnem okolju.

### 3. korak: Namestite odvisnosti

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Če ima lekcija svojo datoteko `requirements.txt`, zanjo ustvarite ločeno virtualno okolje
in namesto nje namestite to datoteko. Tako ostanejo različice njenega SDK-ja usklajene;
na primer, lekcija 17 uporablja ločeno zaklenjen sklad Agent Framework.

Preskočite na razdelek 3 o [ključih API](#3-add-your-api-keys)

## 2. Možnost B – vsebnik za razvijalce VS Code (Docker)

Ta repozitorij in tečaj smo pripravili z [razvojnim vsebnikom](https://containers.dev?WT.mc_id=academic-105485-koreyst) ki zagotavlja orodja .NET, Node.js in Java iz univerzalne slike ter izbere Python 3.14.11. Konfiguracija je v `.devcontainer/devcontainer.json`. Ko odprete zvezek, izberite jedro **Python (tečaj GenAI)** .

>**Zakaj izbrati to možnost?**
>Enako okolje kot v Codespaces; brez odstopanj med odvisnostmi.

### 0. korak: Namestite dodatne komponente

Docker Desktop – preverite, ali ```docker --version``` deluje.
razširitev VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### 1. korak: Odprite repozitorij v VS Code

Datoteka ▸ Odpri mapo…  → generative-ai-for-beginners

VS Code zazna .devcontainer/ in prikaže poziv.

### 2. korak: Znova odprite v vsebniku

Kliknite »Znova odpri v vsebniku«. Prva gradnja lahko traja več minut, medtem ko se nameščata Python in paketi tečaja.
Ko se prikaže poziv terminala, ste znotraj vsebnika.

## 2.  Možnost C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je lahek namestitveni program za namestitev [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona in nekaj paketov.
Conda je sama po sebi upravitelj paketov, ki olajša nastavitev in preklapljanje med različnimi virtualnimi okolji Pythona [**virtualna okolja**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) in paketi. Prav tako pride prav pri nameščanju paketov, ki niso na voljo prek `pip`.

### 0. korak: Namestite Minicondo

Upoštevajte [navodila za namestitev MiniConde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) za nastavitev.

```bash
conda --version
```

### 1. korak: Ustvarite virtualno okolje

Uporabite priloženo `.devcontainer/environment.yml` datoteko iz korenske mape repozitorija.

### 2. korak: Izpolnite datoteko okolja

Datoteka izbere najnovejši popravek Pythona 3.14, ki je na voljo v kanalu Conda `defaults`
. Paketi Conda so lahko na voljo pozneje kot izdaja s Python.org; uporabite možnost A,
če takoj potrebujete tolmač Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. korak: Ustvarite okolje Conda

Spodnje ukaze zaženite v ukazni/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Če naletite na težave, si oglejte [vodnik za okolja Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. možnost D – klasični Jupyter / Jupyter Lab (v brskalniku)

> **Komu je namenjeno?**  
> Vsem, ki imajo radi klasični vmesnik Jupyter ali želijo izvajati zvezke brez VS Code.  

### 1. korak: Preverite, ali je Jupyter nameščen

Če želite Jupyter zagnati lokalno, odprite terminal/ukazno vrstico, pomaknite se do imenika tečaja in izvedite:

```bash
jupyter notebook
```

ali

```bash
jupyterhub
```

S tem se bo zagnala instanca Jupyter, URL za dostop do nje pa bo prikazan v oknu ukazne vrstice.

Ko odprete URL, bi morali videti oris tečaja in se pomakniti do katere koli `*.ipynb` datoteke. Na primer, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodajte ključe API

Pri izdelavi katere koli vrste aplikacije je pomembno, da so vaši ključi API varni. Priporočamo, da ključev API ne shranjujete neposredno v kodi. Če te podatke objavite v javnem repozitoriju, lahko pride do varnostnih težav in celo neželenih stroškov, če jih zlorabi napadalec.
Tukaj je vodnik po korakih za ustvarjanje datoteke `.env` za Python in dodajanje poverilnic za Microsoft Foundry Models:

> **Opomba:** Ta vodnik uporablja [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) uporablja enako najnižjo zahtevano različico Pythona in preverjanje pristnosti Microsoft Entra ID namesto ključev API za modele; upoštevajte lokalna navodila za nastavitev v lekciji. Želite delati povsem brez povezave? Oglejte si [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Pomaknite se do imenika projekta**: Odprite terminal ali ukazni poziv in se pomaknite do korenskega imenika projekta, v katerem želite ustvariti `.env` datoteko.

   ```bash
   cd path/to/your/project
   ```

2. **Ustvarite `.env` datoteko**: Z želenim urejevalnikom besedila ustvarite novo datoteko z imenom `.env`. Če uporabljate ukazno vrstico, lahko uporabite `touch` (v sistemih Unix) ali `echo` (v sistemu Windows):

   Sistemi Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite `.env` datoteko**: Odprite `.env` datoteko v urejevalniku besedila (npr. VS Code, Notepad++ ali katerem koli drugem urejevalniku). V datoteko dodajte naslednje vrstice in nadomestne vrednosti zamenjajte z dejansko končno točko projekta Microsoft Foundry in ključem API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Shranite datoteko**: Shranite spremembe in zaprite urejevalnik besedila.

5. **Namestite `python-dotenv`**: Če tega še niste storili, boste morali namestiti paket `python-dotenv` za nalaganje spremenljivk okolja iz datoteke `.env` v svojo aplikacijo Python. Namestite ga lahko z ukazom `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Naložite spremenljivke okolja v skript Python**: V skriptu Python uporabite paket `python-dotenv` za nalaganje spremenljivk okolja iz datoteke `.env` :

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

To je vse! Uspešno ste ustvarili datoteko `.env` , dodali poverilnice za Microsoft Foundry Models in jih naložili v svojo aplikacijo Python.

🔐 Datoteke .env nikoli ne objavite v repozitoriju — že je navedena v .gitignore.
Celotna navodila za ponudnike so v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Kaj sledi?

| Želim …          | Pojdi na …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Začeti 1. lekcijo      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nastaviti ponudnika LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Spoznati druge udeležence | [Pridružite se našemu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Odpravljanje težav

| Simptom                                   | Rešitev                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodajte Python v PATH ali po namestitvi znova odprite terminal            |
| `pip` ni mogoče zgraditi koles (Windows)       | `pip install --upgrade pip setuptools wheel` in poskusite znova.        |
| `ModuleNotFoundError: dotenv`             | Zaženite `pip install -r requirements.txt` (okolje ni bilo nameščeno).   |
| Gradnja Dockerja ne uspe *Ni več prostora*        | Docker Desktop ▸ *Nastavitve* ▸ *Viri* → povečajte velikost diska. |
| VS Code nenehno predlaga ponovno odpiranje         | Morda imate aktivni obe možnosti; izberite eno (venv **ali** vsebnik)|
| Napaka OpenAI 401 / napake 429                   | Preverite `OPENAI_API_KEY` vrednost / omejitve hitrosti zahtev.             |
| Conda ne najde zahtevane različice Pythona    | Preverite razpoložljive različice v izbranem kanalu ali uporabite možnost A za izdajo s Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->