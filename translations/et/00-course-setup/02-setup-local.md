# Kohalik seadistus 🖥️

**Kasuta seda juhendit, kui eelistad kõike oma sülearvutis käitada.**   
Sul on kaks võimalust: **(A) natiivne Python + virtuaalkeskkond** või **(B) VS Code'i Dev Container Dockeriga**.  
Vali see, mis tundub lihtsam – mõlemad viivad samade õppetundideni.

**Kohalik kood ja kohalik järeldamine on eri asjad.** Allolevate valikutega installid kursuse
tööriistad oma arvutisse; pilvenäidete jaoks on endiselt vaja teenusepakkujat. Seadmes
järeldamiseks kasuta natiivset keskkonda ja [Foundry Locali diagnostikat](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces ei pääse ligi sinu sülearvuti loopback-aadressile ning konteineri
`localhost` viitab sellele konteinerile, mitte hostmasinale.

## 1. Eeltingimused

| Tööriist               | Versioon / Märkused                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) soovitatav; vähemalt Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) õppetundide 6–9 ja 11 TypeScripti näidete jaoks |
| **Git**            | Uusim (on Xcode'iga kaasas / Git for Windows / Linuxi paketihaldur)                   |
| **VS Code**        | Valikuline, kuid soovitatav <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Ainult* valiku B jaoks. Tasuta install: <https://docs.docker.com/desktop/>                |

> 💡 **Nõuanne** – Kontrolli terminalis tööriistu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScripti näidete puhul kontrolli `node --version` enne sõltuvuste installimist. Käivita igas näidiskataloogis `npm ci`, `npm run build`ja `npm start`. Säilita kaasasolev TypeScript 5 kompilaator: näidetes kasutatakse `ts-node`, mille jaoks on vaja kompilaatori API-t, mida TypeScript 7 ei paku.

Python 3.14 saab Pythoniprojektilt veaparandusi ja turvaparandusi. Python
3.12 ja 3.13 saavad jätkuvalt turvaparandusi, kuid uue keskkonna jaoks ei ole need soovitatav
lähtekoht. Vaata [Pythoni versioonide toe olekut](https://devguide.python.org/versions/)
interpretaatori valimisel.

Alusta soovitatud versioonist, selle asemel et eeldada, et uuema Pythoni väljalaske jaoks
on paketid igas õppetunnis saadaval. Eelkõige vajab 20. õppetunnis kasutatav FAISS-i teek
sinu Pythoni versioonile ja operatsioonisüsteemile sobivat järku.

## 2. Valik A – natiivne Python (kiireim)

### 1. samm: klooni see hoidla

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. samm: loo ja aktiveeri virtuaalkeskkond

Kõigepealt käivita `python --version` et kontrollida, millist interpretaatorit sinu terminal kasutab.
Kui uuendad olemasolevat keskkonda, loo uus keskkond uuema
Pythoni installatsiooniga, mitte ära kopeeri vana keskkonda. Virtuaalkeskkond
hoiab selle kursuse paketid teistest projektidest eraldi.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Viip peaks nüüd algama tekstiga (.venv)— see tähendab, et oled keskkonnas.

### 3. samm: installi sõltuvused

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Kui õppetunnil on oma `requirements.txt`, loo selle õppetunni jaoks eraldi virtuaalkeskkond
ja installi selle asemel see fail. Nii jäävad selle SDK versioonid kokku;
näiteks kasutatakse 17. õppetunnis eraldi fikseeritud versioonidega Agent Frameworki pinu.

Jäta vahele ja mine 3. jaotise juurde, kus käsitletakse [API-võtmeid](#3-add-your-api-keys)

## 2. valik B – VS Code Dev Container (Docker)

Seadistasime selle hoidla ja kursuse kasutamiseks [arenduskonteineri](https://containers.dev?WT.mc_id=academic-105485-koreyst) mis sisaldab Universal-tõmmise .NET-i, Node.js-i ja Java tööriistu ning valib Python 3.14.11. Seadistus asub failis `.devcontainer/devcontainer.json`. Märkmiku avamisel vali **Pythoni (GenAI kursuse)** kernel.

>**Miks see valida?**
>Keskkond on Codespacesiga identne; sõltuvuste triivi ei teki.

### 0. samm: installi lisad

Docker Desktop – veendu, et ```docker --version``` töötab.
VS Code'i laiendus Remote – Containers (ID: ms-vscode-remote.remote-containers).

### 1. samm: ava hoidla VS Code'is

File ▸ Open Folder… → generative-ai-for-beginners

VS Code tuvastab .devcontaineri/ ja kuvab viiba.

### 2. samm: ava konteineris uuesti

Klõpsa „Reopen in Container”. Esimene järk võib võtta mitu minutit, kuni Python ja kursuse paketid installitakse.
Kui terminali viip ilmub, oled konteineris.

## 2. valik C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kerge paigaldusprogramm, millega saab installida [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)ja Pythoni ning mõned paketid.
Conda ise on paketihaldur, mis muudab eri Pythoni [**virtuaalkeskkondade**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettide seadistamise ning nende vahel vahetamise lihtsaks. See on kasulik ka selliste pakettide installimiseks, mis pole saadaval `pip`.

### 0. samm: installi Miniconda

Järgi [MiniConda installimisjuhendit](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) selle seadistamiseks.

```bash
conda --version
```

### 1. samm: loo virtuaalkeskkond

Kasuta hoidla juurkaustas olevat `.devcontainer/environment.yml` faili.

### 2. samm: seadista keskkonnafail

Fail valib Conda `defaults`
kanalis saadaoleva uusima Python 3.14 paiga. Conda paketid võivad saabuda hiljem kui Python.org-i väljalase; kui vajad kohe täpselt Python 3.14.11 interpretaatorit, kasuta valikut A
.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. samm: loo Conda keskkond

Käivita alltoodud käsud käsurea/terminalis

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Kui tekib probleeme, vaata [Conda keskkondade juhendit](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. valik D – klassikaline Jupyter / Jupyter Lab (brauseris)

> **Kellele see sobib?**  
> Kõigile, kellele meeldib klassikaline Jupyteri liides või kes soovivad käitada märkmikke ilma VS Code'ita.  

### 1. samm: veendu, et Jupyter on installitud

Jupyteri käivitamiseks kohalikus arvutis ava terminal/või käsurida, liigu kursuse kataloogi ja käivita:

```bash
jupyter notebook
```

või

```bash
jupyterhub
```

See käivitab Jupyteri eksemplari ning sellele juurdepääsemise URL kuvatakse käsurea aknas.

Kui avad URL-i, peaksid nägema kursuse sisukorda ja saama liikuda ükskõik millise `*.ipynb` faili juurde. Näiteks `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Lisa oma API-võtmed

API-võtmete kaitsmine ja turvalisena hoidmine on igasuguse rakenduse loomisel oluline. Soovitame API-võtmeid otse koodi mitte salvestada. Nende andmete avalikku hoidlasse lisamine võib põhjustada turvaprobleeme ja isegi soovimatuid kulusid, kui pahatahtlik isik neid kasutab.
Siin on samm-sammuline juhend, kuidas luua `.env` fail Pythoni jaoks ja lisada Microsoft Foundry Modelsi mandaadid:

> **Märkus:** Selles jaotises seadistatakse võtmel põhinevad [Microsoft Foundry Modelsi](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) näited. Kui sinu ressurss ei luba API-võtmeid kasutada, ära luba võtmeid ainult selle kursuse jaoks: kasuta [võtmeta seadistust 06. õppetunnis](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) või [17. õppetundi](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local ei vaja pilvevõtit, kuid mudeli/käitusaja esialgne allalaadimine vajab võrguühendust ning selle eelversiooni toe kestus pole veel teada.

1. **Liigu oma projekti kataloogi**: Ava terminal või käsuviip ja liigu oma projekti juurkataloogi, kuhu soovid luua faili `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Loo `.env` fail**: Kasuta eelistatud tekstiredaktorit ja loo uus fail nimega `.env`. Käsurea kasutamisel saad kasutada käsku `touch` (Unixil põhinevates süsteemides) või `echo` (Windowsis):

   Unixil põhinevad süsteemid:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redigeeri `.env` faili**: Ava `.env` fail tekstiredaktoris (näiteks VS Code'is, Notepad++is või mõnes muus redaktoris). Lisa faili järgmised read, asendades kohatäited oma Microsoft Foundry projekti lõpp-punkti ja API-võtmega:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvesta fail**: Salvesta muudatused ja sule tekstiredaktor.

5. **Installi `python-dotenv`**: Kui sa pole seda veel teinud, pead installima `python-dotenv` paketi, et laadida keskkonnamuutujad `.env` failist oma Pythoni rakendusse. Saad selle installida käsuga `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laadi keskkonnamuutujad Pythoni skriptis**: Kasuta Pythoni skriptis `python-dotenv` paketti, et laadida keskkonnamuutujad `.env` failist:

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

Valmis!! Oled edukalt loonud `.env` faili, lisanud Microsoft Foundry Modelsi mandaadid ja laadinud need oma Pythoni rakendusse.

🔐 Ära lisa kunagi .env-faili hoidlasse – see on juba .gitignore'is.
Teenusepakkujate täielikud juhised leiad siit: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mis edasi?

| Soovin…          | Mine…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Alusta 1. õppetundi      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Seadista LLM-i teenusepakkuja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Tutvu teiste õppijatega | [Liitu meie Discordiga](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Tõrkeotsing

| Sümptom                                   | Lahendus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Lisa Python PATH-i või ava terminal pärast installimist uuesti            |
| `pip` ei saa wheel'e koostada (Windows)       | `pip install --upgrade pip setuptools wheel` ja proovi uuesti.        |
| `ModuleNotFoundError: dotenv`             | Käivita `pip install -r requirements.txt` (keskkond pole installitud).   |
| Dockeri järk nurjub *Kettal pole ruumi*        | Docker Desktop ▸ *Settings* ▸ *Resources* → suurenda kettaruumi. |
| VS Code palub pidevalt uuesti avada         | Sul võib olla korraga aktiivne mitu valikut; vali kas (venv **või** konteiner)|
| OpenAI 401 / 429 vead                   | Kontrolli `OPENAI_API_KEY` väärtust / ja päringute sageduspiiranguid.             |
| Conda ei leia soovitud Pythoni versiooni    | Kontrolli valitud kanalis saadaolevaid versioone või kasuta Python.org-i väljalaske jaoks valikut A. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->