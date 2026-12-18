# Kohalik seadistus 🖥️

**Kasuta seda juhendit, kui eelistad kõike oma sülearvutis käitada.**   
Sul on kaks võimalust: **(A) kohalik Python + virtuaalkeskkond** või **(B) VS Code'i arenduskonteiner Dockeriga**.  
Vali variant, mis tundub lihtsam — mõlemad viivad samade õppetundideni.

## 1. Eeltingimused

| Tööriist               | Versioon / Märkused                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) soovitatav; vähemalt Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) õppetundide 6–9 ja 11 TypeScripti näidete jaoks |
| **Git**            | Uusim (on Xcode'iga kaasas / Git for Windows / Linuxi paketihaldur)                   |
| **VS Code**        | Valikuline, kuid soovitatav <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Ainult* variandi B jaoks. Tasuta allalaadimine: <https://docs.docker.com/desktop/>                |

> 💡 **Nõuanne** – Kontrolli tööriistu terminalis:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScripti näidete puhul kontrolli `node --version` enne sõltuvuste installimist. Käivita iga näidise kataloogis `npm ci`, `npm run build`, ja `npm start`. Jäta kaasasolev TypeScript 5 kompilaator alles: näited kasutavad `ts-node`, mis vajab kompilaatori API-t, mida TypeScript 7 ei paku.

Python 3.14 saab Pythonilt veaparandusi ja turvavärskendusi. Python
3.12 ja 3.13 saavad jätkuvalt turvavärskendusi, kuid neid ei soovitata uue keskkonna
lähtepunktiks. Kontrolli [Pythoni versioonide olekut](https://devguide.python.org/versions/)
interpretaatori valimisel.

Alusta soovitatud versiooniga, selle asemel et eeldada, et uuema Pythoni väljalaske jaoks
on olemas paketid igas õppetunnis. Eelkõige vajab õppetunnis 20 kasutatav FAISS-i teek
järku sinu Pythoni versiooni ja operatsioonisüsteemi jaoks.

## 2. Variant A – kohalik Python (kiireim)

### 1. samm: klooni see repositoorium

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. samm: loo virtuaalkeskkond ja aktiveeri see

Kõigepealt käivita `python --version` et kontrollida, millist interpretaatorit sinu terminal kasutab.
Kui uuendad olemasolevat keskkonda, loo uus keskkond uuema
Pythoni installatsiooniga, selle asemel et vana keskkonda kopeerida. Virtuaalkeskkond
hoiab selle kursuse paketid teistest projektidest lahus.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Käsuviip peaks nüüd algama tekstiga (.venv)— see tähendab, et oled keskkonnas.

### 3. samm: installi sõltuvused

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Kui õppetunnil on oma `requirements.txt`, loo selle jaoks eraldi virtuaalkeskkond
ja installi selle asemel see fail. Nii püsivad selle SDK versioonid koos;
näiteks kasutab õppetund 17 eraldi kindlaks määratud Agent Frameworki komplekti.

Jäta vahele ja jätka 3. jaotisest: [API-võtmed](#3-add-your-api-keys)

## 2. Variant B – VS Code'i arenduskonteiner (Docker)

Seadistasime selle repositooriumi ja kursuse kasutama [arenduskonteinerit](https://containers.dev?WT.mc_id=academic-105485-koreyst) mis sisaldab universaalse tõmmise .NET-i, Node.js-i ja Java tööriistu ning valib Python 3.14.11. Seadistus asub failis `.devcontainer/devcontainer.json`. Märkmiku avamisel vali **Pythoni (GenAI kursuse)** kernel.

>**Miks see valida?**
>Sama keskkond mis Codespacesis; sõltuvused ei erine.

### 0. samm: installi lisad

Docker Desktop – veendu, et ```docker --version``` töötab.
VS Code'i laiendus Remote – Containers (ID: ms-vscode-remote.remote-containers).

### 1. samm: ava repositoorium VS Codes

File ▸ Open Folder… → generative-ai-for-beginners

VS Code tuvastab .devcontaineri/ ja kuvab viiba.

### 2. samm: ava konteiner uuesti

Klõpsa „Reopen in Container”. Esimene järk võib võtta mitu minutit, kuni Python ja kursuse paketid installitakse.
Kui terminali viip ilmub, oled konteineris.

## 2. Variant C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kerge installer, millega saab installida [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythoni ja ka mõned paketid.
Conda ise on paketihaldur, mis teeb eri Pythoni [**virtuaalkeskkondade**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettide seadistamise ning nende vahel vahetamise lihtsaks. See on kasulik ka selliste pakettide installimiseks, mida pole saadaval `pip`.

### 0. samm: installi Miniconda

Järgi [MiniConda installimisjuhendit](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) selle seadistamiseks.

```bash
conda --version
```

### 1. samm: loo virtuaalkeskkond

Kasuta repositooriumi juurkataloogis olevat `.devcontainer/environment.yml` faili.

### 2. samm: täida oma keskkonnafail

Fail valib Conda `defaults`
kanalis saadaoleva uusima Python 3.14 paigaversiooni. Conda paketid võivad saabuda hiljem kui Python.org-i väljalase; kasuta varianti A,
kui vajad kohe täpselt Python 3.14.11 interpretaatorit.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. samm: loo Conda keskkond

Käivita allolevad käsud oma käsurea/terminalis

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Kui tekib probleeme, tutvu [Conda keskkondade juhendiga](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. Variant D – klassikaline Jupyter / Jupyter Lab (brauseris)

> **Kellele see sobib?**  
> Kõigile, kellele meeldib klassikaline Jupyteri liides või kes soovivad märkmikke käitada ilma VS Code'ita.  

### 1. samm: veendu, et Jupyter on installitud

Jupyteri kohalikuks käivitamiseks ava terminali/käsurida, liigu kursuse kataloogi ja käivita:

```bash
jupyter notebook
```

või

```bash
jupyterhub
```

See käivitab Jupyteri eksemplari ning sellele juurdepääsemise URL kuvatakse käsureaaknas.

Kui avad URL-i, peaksid nägema kursuse ülevaadet ja saama liikuda mis tahes `*.ipynb` faili juurde. Näiteks `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Lisa API-võtmed

API-võtmete turvalisena hoidmine on mis tahes rakenduse loomisel oluline. Soovitame API-võtmeid mitte otse koodi salvestada. Nende andmete avalikku repositooriumisse üleslaadimine võib põhjustada turvaprobleeme ja isegi soovimatuid kulusid, kui pahatahtlik isik neid kasutab.
Siin on samm-sammuline juhend, kuidas luua `.env` fail Pythoni jaoks ja lisada sinna oma Microsoft Foundry Modelsi mandaadid:

> **Märkus:** Selles juhendis kasutatakse [Microsoft Foundry Modelsi](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Õppetund 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kasutab sama Pythoni miinimumversiooni ja mudeli API-võtmete asemel Microsoft Entra ID autentimist; järgi selle õppetunni kohalikku seadistusjuhendit. Eelistad töötada täielikult võrguühenduseta? Vaata [Foundry Localit](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Liigu oma projekti kataloogi**: Ava terminal või käsuviip ja liigu oma projekti juurkataloogi, kuhu soovid luua `.env` faili.

   ```bash
   cd path/to/your/project
   ```

2. **Loo `.env` fail**: Loo oma eelistatud tekstiredaktoriga uus fail nimega `.env`. Kui kasutad käsurida, võid kasutada käsku `touch` (Unix-põhistes süsteemides) või `echo` (Windowsis):

   Unix-põhised süsteemid:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Muuda `.env` faili**: Ava `.env` fail tekstiredaktoris (nt VS Code'is, Notepad++-is või mõnes muus redaktoris). Lisa faili järgmised read ja asenda kohatäited oma Microsoft Foundry projekti lõpp-punkti ja API-võtmega:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvesta fail**: Salvesta muudatused ja sulge tekstiredaktor.

5. **Installi `python-dotenv`**: Kui sa pole seda veel teinud, pead installima `python-dotenv` paketi, et laadida keskkonnamuutujad `.env` failist oma Pythoni rakendusse. Saad selle installida käsuga `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laadi keskkonnamuutujad oma Pythoni skriptis**: Kasuta oma Pythoni skriptis `python-dotenv` paketti, et laadida keskkonnamuutujad `.env` failist:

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

Valmis! Lõid edukalt `.env` faili, lisasid sinna oma Microsoft Foundry Modelsi mandaadid ja laadisid need oma Pythoni rakendusse.

🔐 Ära kunagi lisa .env-faili repositooriumisse — see on juba .gitignore'is.
Teenusepakkuja täielikud juhised leiad failist [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mis edasi?

| Soovin…          | Mine…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Alusta 1. õppetundi      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Seadista LLM-i teenusepakkuja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Tutvu teiste õppijatega | [Liitu meie Discordi serveriga](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Tõrkeotsing

| Probleem                                   | Lahendus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Lisa Python PATH-i või ava terminal pärast installimist uuesti            |
| `pip` wheel'ide järk ebaõnnestub (Windows)       | `pip install --upgrade pip setuptools wheel` ja proovi uuesti.        |
| `ModuleNotFoundError: dotenv`             | Käivita `pip install -r requirements.txt` (keskkonda ei installitud).   |
| Dockeri järk ebaõnnestub *Kettal pole ruumi*        | Docker Desktop ▸ *Seaded* ▸ *Ressursid* → suurenda ketta mahtu. |
| VS Code palub pidevalt uuesti avada         | Sul võib olla aktiivne mitu valikut; vali üks (virtuaalkeskkond **või** konteiner)|
| OpenAI 401 / 429 vead                   | Kontrolli `OPENAI_API_KEY` väärtust / ja päringute sageduspiiranguid.             |
| Conda ei leia soovitud Pythoni versiooni    | Kontrolli valitud kanalis saadaolevaid versioone või kasuta Python.org-i väljalaske jaoks varianti A. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->