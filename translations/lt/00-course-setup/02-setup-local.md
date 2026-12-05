# Vietinis nustatymas 🖥️

**Naudokite šį vadovą, jei norite viską vykdyti savo nešiojamame kompiuteryje.**  
Turite du kelius: **(A) natūrali Python + virtual-env** arba **(B) VS Code Dev Container su Docker**.  
Pasirinkite, kuris jums atrodo paprasčiau — abu veda prie tų pačių pamokų.

## 1.  Reikalavimai

| Įrankis           | Versija / Pastabos                                                               |
|-------------------|----------------------------------------------------------------------------------|
| **Python**        | 3.10 + (gaukite iš <https://python.org>)                                     |
| **Node.js**       | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) TypeScript pavyzdžiams pamokose 6-9 ir 11 |
| **Git**           | Naujausia (įeina su Xcode / Git for Windows / Linux paketo valdymu)              |
| **VS Code**       | Nebūtina, bet rekomenduojama <https://code.visualstudio.com>                            |
| **Docker Desktop**| *Tik* Option B. Nemokama instaliacija: <https://docs.docker.com/desktop/>                   |

> 💡 **Patarimas** – Patikrinkite įrankius terminale:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript pavyzdžiams prieš diegiant priklausomybes patikrinkite `node --version`. Kiekviename pavyzdžių kataloge paleiskite `npm ci`, `npm run build` ir `npm start`. Naudokite įtrauktą TypeScript 5 kompiliatorių: pavyzdžiai naudoja `ts-node`, kuriam reikia kompiliatoriaus API, kurios TypeScript 7 neturi.

## 2.  Pasirinkimas A – natūralus Python (greičiausias)

### 1 žingsnis  Nuklonuokite šį repozitoriją

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2 žingsnis Sukurkite ir aktyvuokite virtualią aplinką

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Promptas turėtų dabar prasidėti (.venv) — tai reiškia, kad esate aplinkoje.

### 3 žingsnis Įdiekite priklausomybes

```bash
pip install -r requirements.txt
```

Praleiskite iki 3 skyriaus [API raktų](#3-add-your-api-keys)

## 2. Pasirinkimas B – VS Code Dev Container (Docker)

Šis repozitorijus ir kursas sukonfigūruoti su [plėtros konteineriu](https://containers.dev?WT.mc_id=academic-105485-koreyst), kuriame yra universalus vykdymo laikas, palaikantis Python3, .NET, Node.js ir Java kūrimą. Susijusi konfigūracija apibrėžta faile `devcontainer.json`, esančiame `.devcontainer/` kataloge šio repozitorijaus šaknyje.

>**Kodėl verta rinktis tai?**
>Aplinka identiška Codespaces; jokių priklausomybių nukrypimų.

### 0 žingsnis Įdiekite papildinius

Docker Desktop – patikrinkite, ar veikia ```docker --version```.
VS Code Remote – Containers plėtinys (ID: ms-vscode-remote.remote-containers).

### 1 žingsnis Atidarykite repozitoriją VS Code

Failas ▸ Atidaryti katalogą… → generative-ai-for-beginners

VS Code aptiks .devcontainer/ ir išmes raginimą.

### 2 žingsnis Atidarykite konteinerį iš naujo

Spustelėkite „Reopen in Container“. Docker sukurs atvaizdą (pirmą kartą apie 3 min).
Kai terminalo promptas pasirodys, esate konteineryje.

## 2.  Pasirinkimas C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yra lengvas diegėjas įdiegti [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ir keletą paketų.
Conda yra paketų tvarkyklė, leidžianti lengvai kurti ir keisti Python [**virtualias aplinkas**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) bei paketus. Taip pat naudinga diegiant paketus, kurių nėra prieinami per `pip`.

### 0 žingsnis  Įdiekite Miniconda

Sekite [MiniConda diegimo gidą](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) kaip ją įdiegti.

```bash
conda --version
```

### 1 žingsnis Sukurkite virtualią aplinką

Sukurkite naują aplinkos failą (*environment.yml*). Jei dirbate pasitelkdami Codespaces, sukurkite jį `.devcontainer` kataloge, taigi `.devcontainer/environment.yml`.

### 2 žingsnis Užpildykite aplinkos failą

Įdėkite šį fragmentą į savo `environment.yml`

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

### 3 žingsnis Sukurkite Conda aplinką

Paleiskite žemiau nurodytas komandas terminale / komandų eilutėje

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Žr. [Conda aplinkų gidą](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst), jei kyla problemų.

## 2  Pasirinkimas D – Klasikinis Jupyter / Jupyter Lab (naršyklėje)

> **Kam tai skirta?**  
> Kiekvienam, kas mėgsta klasikinę Jupyter sąsają arba nori vykdyti užrašų knygutes be VS Code.  

### 1 žingsnis  Įsitikinkite, kad Jupyter įdiegtas

Norėdami paleisti Jupyter vietoje, eikite į terminalą / komandų eilutę, eikite į kurso katalogą ir vykdykite:

```bash
jupyter notebook
```

arba

```bash
jupyterhub
```

Tai paleis Jupyter egzempliorių ir URL jo pasiekti bus parodytas komandų eilutėje.

Kai pasieksite URL, turėtumėte pamatyti kurso planą ir galėsite naršyti bet kurį `*.ipynb` failą, pvz., `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Pridėkite savo API raktus

API raktų saugumas yra svarbus bet kokiam programos kūrimui. Rekomenduojame nerodyti API raktų tiesiai savo kode. Viešai paskelbus tokią informaciją gali kilti saugumo problemų ir net nepageidaujamų išlaidų, jei juos naudos piktybiniai asmenys.
Štai žingsnis po žingsnio vadovas, kaip sukurti `.env` failą Python ir pridėti savo Microsoft Foundry Models kredencialus:

> **Pastaba:** Šis vadovas naudoja [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Pamoka 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) reikalauja Python 3.11+ ir naudoja Microsoft Entra ID autentifikaciją vietoje modelio API raktų; sekite jos vietinį nustatymą. Norite pilnai dirbti be interneto? Žr. [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Eikite į savo projekto katalogą**: Atidarykite terminalą arba komandų eilutę ir eikite į savo projekto šakninį katalogą, kur norite sukurti `.env` failą.

   ```bash
   cd path/to/your/project
   ```

2. **Sukurkite `.env` failą**: Naudodami pageidaujamą teksto redaktorių sukurkite naują failą pavadinimu `.env`. Jei naudojate komandų eilutę, galite naudoti `touch` (Unix sistemose) arba `echo` (Windows):

   Unix sistemos:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redaguokite `.env` failą**: Atidarykite `.env` failą teksto redaktoriuje (pvz., VS Code, Notepad++, ar kitame). Įrašykite šias eilutes, pakeisdami vietas savo tikru Microsoft Foundry projekto galiniu tašku ir API raktu:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Išsaugokite failą**: Išsaugokite pakeitimus ir uždarykite redaktorių.

5. **Įdiekite `python-dotenv`**: Jei dar neįdiegėte, reikės įdiegti paketą `python-dotenv`, kad galėtumėte įkelti aplinkos kintamuosius iš `.env` failo į Python programą. Galite įdiegti per `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Įkelkite aplinkos kintamuosius į savo Python skriptą**: Naudokite paketą `python-dotenv`, kad įkeltumėte aplinkos kintamuosius iš `.env` failo:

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

Viskas! Jūs sėkmingai sukūrėte `.env` failą, pridėjote Microsoft Foundry Models kredencialus ir įkrovėte juos į savo Python programą.

🔐 Niekada neįtraukite .env į commit — jis jau įtrauktas į .gitignore.
Pilni teikėjo nurodymai rasite [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Kas toliau?

| Noriu…                 | Eiti į…                                                                |
|------------------------|------------------------------------------------------------------------|
| Pradėti pamoką 1       | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)                          |
| Susikonfigūruoti LLM teikėją | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                      |
| Susipažinti su kitais mokiniais | [Prisijunkite prie mūsų Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)         |

## 5. Trikčių šalinimas

| Simptomai                              | Sprendimas                                                            |
|--------------------------------------|----------------------------------------------------------------------|
| `python not found`                   | Pridėkite Python į PATH arba perkraukite terminalą po diegimo       |
| `pip` negali sukurti ratų (Windows) | Įdiekite `pip install --upgrade pip setuptools wheel` ir bandykite dar kartą.    |
| `ModuleNotFoundError: dotenv`                    | Paleiskite `pip install -r requirements.txt` (aplinka nebuvo įdiegta).             |
| Docker build nepavyksta *Nėra vietos* | Docker Desktop ▸ *Settings* ▸ *Resources* → padidinkite disko dydį.|
| VS Code nuolat prašo persidaryti    | Gali būti įjungti abu pasirinkimai; rinkitės vieną (venv **arba** konteinerį)|
| OpenAI 401 / 429 klaidos             | Patikrinkite `OPENAI_API_KEY` reikšmę / užklausų greičio ribas     |
| Klaidos naudojant Conda               | Įdiekite Microsoft AI bibliotekas per `conda install -c microsoft azure-ai-ml`             |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->