# Lokalna namestitev 🖥️

**Uporabite ta vodnik, če želite vse izvajati na svojem prenosniku.**   
Na voljo sta dve možnosti: **(A) izvorni Python + virtualno okolje** ali **(B) vsebnik za razvijalce v VS Code z Dockerjem**.  
Izberite tisto, ki se vam zdi lažja – obe vodita do istih lekcij.

## 1.  Predpogoji

| Orodje             | Različica / opombe                                                                    |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (prenesite ga z <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) za vzorce TypeScript v lekcijah 6–9 in 11 |
| **Git**            | Najnovejša različica (priložena Xcode / Git for Windows / upravljalniku paketov za Linux)                   |
| **VS Code**        | Izbirno, a priporočeno <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Samo* za možnost B. Brezplačna namestitev: <https://docs.docker.com/desktop/>                |

> 💡 **Nasvet** – Orodja preverite v terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Za vzorce TypeScript pred namestitvijo odvisnosti preverite `node --version`. V imeniku vsakega vzorca zaženite `npm ci`, `npm run build` in `npm start`. Ohranite priloženi prevajalnik TypeScript 5: vzorci uporabljajo `ts-node`, ki potrebuje API prevajalnika, ki ga TypeScript 7 ne ponuja.

## 2.  Možnost A – izvorni Python (najhitreje)

### 1. korak  Klonirajte ta repozitorij

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. korak Ustvarite in aktivirajte virtualno okolje

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Pozivni niz bi se moral zdaj začeti z (.venv)—to pomeni, da ste v okolju.

### 3. korak Namestite odvisnosti

```bash
pip install -r requirements.txt
```

Preskočite na 3. razdelek o [ključih API](#3-add-your-api-keys)

## 2. Možnost B – vsebnik za razvijalce v VS Code (Docker)

Ta repozitorij in tečaj smo pripravili z [razvojnim vsebnikom](https://containers.dev?WT.mc_id=academic-105485-koreyst), ki ima univerzalno izvajalno okolje za razvoj v Pythonu 3, .NET, Node.js in Javi. Povezana konfiguracija je določena v datoteki `devcontainer.json`, ki je v mapi `.devcontainer/` v korenski mapi tega repozitorija.

>**Zakaj izbrati to možnost?**
>Enako okolje kot v Codespaces; brez odstopanj med odvisnostmi.

### 0. korak Namestite dodatke

Docker Desktop – preverite, ali deluje ```docker --version```.
Razširitev VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### 1. korak Odprite repozitorij v VS Code

Datoteka ▸ Odpri mapo…  → generative-ai-for-beginners

VS Code zazna .devcontainer/ in prikaže poziv.

### 2. korak Znova odprite v vsebniku

Kliknite »Znova odpri v vsebniku«. Docker zgradi sliko (prvič traja ≈ 3 min).
Ko se prikaže poziv terminala, ste v vsebniku.

## 2.  Možnost C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) je lahek namestitveni program za namestitev [Conde](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona in nekaj paketov.
Conda je upravljalnik paketov, ki olajša nastavitev in preklapljanje med različnimi [**virtualnimi okolji**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Pythona ter paketi. Uporabna je tudi za namestitev paketov, ki niso na voljo prek `pip`.

### 0. korak  Namestite Minicondu

Za nastavitev upoštevajte [vodnik za namestitev MiniConde](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst).

```bash
conda --version
```

### 1. korak Ustvarite virtualno okolje

Ustvarite novo datoteko okolja (*environment.yml*). Če sledite navodilom v Codespaces, jo ustvarite v imeniku `.devcontainer`, torej `.devcontainer/environment.yml`.

### 2. korak  Izpolnite datoteko okolja

V datoteko  `environment.yml` dodajte naslednji delček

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

### 3. korak Ustvarite okolje Conda

V ukazni vrstici/terminalu zaženite spodnje ukaze

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Če naletite na težave, si oglejte [vodnik za okolja Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  Možnost D – klasični Jupyter / Jupyter Lab (v brskalniku)

> **Komu je to namenjeno?**  
> Vsem, ki imajo radi klasični vmesnik Jupyter ali želijo izvajati zvezke brez VS Code.  

### 1. korak  Preverite, ali je Jupyter nameščen

Če želite lokalno zagnati Jupyter, odprite terminal/ukazno vrstico, pomaknite se v imenik tečaja in izvedite:

```bash
jupyter notebook
```

ali

```bash
jupyterhub
```

S tem se zažene instanca Jupyterja, URL za dostop do nje pa bo prikazan v oknu ukazne vrstice.

Ko odprete URL, bi morali videti oris tečaja in se pomikati do katere koli datoteke `*.ipynb`. Na primer `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodajte ključe API

Pri ustvarjanju katere koli vrste aplikacije je pomembno, da so vaši ključi API varni in zaščiteni. Priporočamo, da ključev API ne shranjujete neposredno v kodo. Če te podatke objavite v javnem repozitoriju, lahko to povzroči varnostne težave in celo neželene stroške, če jih zlonamerni akter uporabi.
Tukaj je vodnik po korakih za ustvarjanje datoteke `.env` za Python in dodajanje poverilnic za Microsoft Foundry Models:

> **Opomba:** Ta vodnik uporablja [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) zahteva Python 3.11+ in namesto ključev API za modele uporablja preverjanje pristnosti Microsoft Entra ID; upoštevajte navodila za nastavitev v sami lekciji. Želite delati popolnoma brez povezave? Oglejte si [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Pomaknite se v imenik projekta**: Odprite terminal ali ukazno vrstico in se pomaknite v korenski imenik projekta, kjer želite ustvariti datoteko `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Ustvarite datoteko `.env`**: Z želenim urejevalnikom besedila ustvarite novo datoteko z imenom `.env`. Če uporabljate ukazno vrstico, lahko uporabite `touch` (v sistemih Unix) ali `echo` (v sistemu Windows):

   Sistemi Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Uredite datoteko `.env`**: Odprite datoteko `.env` v urejevalniku besedila (npr. VS Code, Notepad++ ali katerem koli drugem urejevalniku). V datoteko dodajte naslednje vrstice in nadomestite označbe z dejansko končno točko projekta Microsoft Foundry in ključem API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Shranite datoteko**: Shranite spremembe in zaprite urejevalnik besedila.

5. **Namestite `python-dotenv`**: Če tega še niste storili, boste morali namestiti paket `python-dotenv`, da boste lahko v aplikacijo Python naložili spremenljivke okolja iz datoteke `.env`. Namestite ga lahko z ukazom `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Naložite spremenljivke okolja v skript Python**: V skriptu Python uporabite paket `python-dotenv` za nalaganje spremenljivk okolja iz datoteke `.env`:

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

To je vse! Uspešno ste ustvarili datoteko `.env`, dodali poverilnice za Microsoft Foundry Models in jih naložili v aplikacijo Python.

🔐 Datoteke .env nikoli ne objavite – že je navedena v .gitignore.
Celotna navodila za ponudnike so na voljo v [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Kaj sledi?

| Želim …             | Obiščite …                                                              |
|---------------------|-------------------------------------------------------------------------|
| Začeti 1. lekcijo   | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nastaviti ponudnika LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Spoznati druge udeležence | [Pridružite se našemu Discordu](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Odpravljanje težav

| Težava                                   | Rešitev                                                         |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodajte Python v PATH ali po namestitvi znova odprite terminal            |
| `pip` ne more zgraditi koles (Windows)       | `pip install --upgrade pip setuptools wheel` in poskusite znova.        |
| `ModuleNotFoundError: dotenv`             | Zaženite `pip install -r requirements.txt` (okolje ni bilo nameščeno).   |
| Gradnja Dockerja ne uspe *Ni več prostora*        | Docker Desktop ▸ *Nastavitve* ▸ *Viri* → povečajte velikost diska. |
| VS Code nenehno poziva k ponovnemu odprtju         | Morda sta aktivni obe možnosti; izberite eno (venv **ali** vsebnik)|
| Napake OpenAI 401 / 429                   | Preverite vrednost `OPENAI_API_KEY` / omejitve hitrosti zahtev.             |
| Napake pri uporabi Conde                        | Namestite knjižnice Microsoft AI z ukazom `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->