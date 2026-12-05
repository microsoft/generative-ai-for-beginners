# Kohalik seadistamine 🖥️

**Kasuta seda juhendit, kui soovid kõike enda sülearvutis käivitada.**  
Sul on kaks võimalust: **(A) natiivne Python + virtual-env** või **(B) VS Code Dev Container Dockeriga**.  
Vali lihtsalt see, mis tundub lihtsam—mõlemad viivad sama õppetukseni.

## 1. Eeltingimused

| Tööriist           | Versioon / Märkused                                                                   |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**          | 3.10+ (lae siit alla <https://python.org>)                                      |
| **Node.js**         | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) TypeScript’i näidete jaoks õppetundides 6-9 ja 11 |
| **Git**             | Viimane versioon (tuleb koos Xcode, Git for Windows või Linuxi paketihalduriga)     |
| **VS Code**         | Valikuline, kuid soovitatav <https://code.visualstudio.com>                               |
| **Docker Desktop**  | *Ainult* B valiku jaoks. Tasuta install: <https://docs.docker.com/desktop/>                   |

> 💡 **Nipp** – Kontrolli tööriistu terminalis:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript’i näidete jaoks kontrolli `node --version` enne sõltuvuste paigaldamist. Igas näidiskataloogis käivita `npm ci`, `npm run build` ja `npm start`. Hoia kaasasolev TypeScript 5 kompilaator: näited kasutavad `ts-node`, mis vajab kompilaatori API-d, mida TypeScript 7 ei paku.

## 2. Valik A – Natiivne Python (kõige kiirem)

### Samm 1 Klooni see repoteek

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Samm 2 Loo ja aktiveeri virtuaalne keskkond

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Käskluse prompt peaks nüüd algama (.venv)—see tähendab, et oled keskkonnas sees.

### Samm 3 Paigalda sõltuvused

```bash
pip install -r requirements.txt
```

Jätka 3. jaotise juurde, mis käsitleb [API võtmeid](#3-add-your-api-keys)

## 2. Valik B – VS Code Dev Container (Docker)

Selle repoteegi ja kursuse seadistasime kasutades [arenduscontainerit](https://containers.dev?WT.mc_id=academic-105485-koreyst), mis sisaldab Universaalset käitusaega toetamaks Python3, .NET, Node.js ja Java arendust. Seotud konfiguratsioon on defineeritud failis `devcontainer.json`, mis asub juurkataloogis `.devcontainer/`.

>**Miks valida see?**
>Identne keskkond nagu Codespaces’is; ei esine sõltuvuste nihkumist.

### Samm 0 Paigalda lisad

Docker Desktop – veendu, et ```docker --version``` töötab.
VS Code Remote – Containers laiendus (ID: ms-vscode-remote.remote-containers).

### Samm 1 Ava repoteek VS Codes

File ▸ Open Folder… → generative-ai-for-beginners

VS Code tuvastab .devcontainer/ ja kuvab vastava küsitluse.

### Samm 2 Ava uuesti konteineris

Vajuta "Reopen in Container". Docker ehitab pildi (≈ 3 minutit esimesel korral).
Kui terminali prompt ilmub, oled konteineris sees.

## 2. Valik C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kergekaaluline paigaldaja [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythoni ja mitmete pakettide installeerimiseks.
Conda ise on pakettide haldur, mis teeb lihtsaks luua ja vahetada erinevate Python [**virtuaalkeskkondade**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettide vahel. See tuleb kasuks ka siis, kui paigaldatavad paketid pole saadaval `pip` kaudu.

### Samm 0 Paigalda Miniconda

Järgi [MiniConda paigaldusjuhendit](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) selle seadistamiseks.

```bash
conda --version
```

### Samm 1 Loo virtuaalkeskkond

Loo uus keskkonna fail (*environment.yml*). Kui kasutad Codespaces’i, loo see faili `.devcontainer` kataloogis, seega `.devcontainer/environment.yml`.

### Samm 2 Täida oma keskkonna fail

Lisa järgmine koodilõik oma  `environment.yml` faili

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

### Samm 3 Loo oma Conda keskkond

Käivita alljärgnevad käsud oma käsureal/terminalis

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Kui tekib probleeme, vaata [Conda keskkondade juhendit](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2 Valik D – Klassikaline Jupyter / Jupyter Lab (brauseris)

> **Kellele see sobib?**  
> Kõigile, kes armastavad klassikalist Jupyteri kasutajaliidest või soovivad käivitada märkmikke ilma VS Codeta.  

### Samm 1 Veendu, et Jupyter on paigaldatud

Jupyteri lokaalseks käivitamiseks ava terminal/käsurida, liigu kursuse kataloogi ja käivita:

```bash
jupyter notebook
```

või

```bash
jupyterhub
```

See käivitab Jupyteri instantsi ning URL, millelt sellele ligi pääseda, kuvatakse käsurida aknas.

Kui avad URL-i, peaksid nägema kursuse sisukorda ja saama navigeerida suvalisse `*.ipynb` faili, näiteks `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Lisa oma API võtmed

Oma API võtmete turvalisuse hoidmine on oluline mis tahes rakenduse loomisel. Soovitame mitte salvestada API võtmeid otse koodi. Avalikku repoteeki pühendades võivad need põhjustada turvariske ja ebasoovitavaid kulusid, kui neid kasutab pahatahtlik isik.
Siin on samm-sammult juhend, kuidas luua `.env` fail Pythoni jaoks ja lisada oma Microsoft Foundry mudelite volitused:

> **Märkus:** See juhend kasutab [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Õppetund 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) nõuab Python 3.11+ ja kasutab Microsoft Entra ID autentimist mudeli API võtmete asemel; järgi selle õppetunni kohalikke seadistusi. Eelistad täielikult võrguvabalt töötada? Vaata [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Mine oma projekti kausta**: Ava terminal või käsuviip ja mine oma projekti juurkataloogi, kuhu soovid `.env` faili luua.

   ```bash
   cd path/to/your/project
   ```

2. **Loo `.env` Fail**: Kasuta oma lemmikteksiredaktorit, et luua uus fail nimega `.env`. Kui kasutad käsurida, võid kasutada `touch` (Unix-põhistel süsteemidel) või `echo` (Windowsil):

   Unix-põhised süsteemid:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Muuda `.env` Faili**: Ava `.env` fail tekstiredaktoris (nt VS Code, Notepad++ või mõni muu redaktor). Lisa faili järgmised read, asendades kohatäitjad oma tegeliku Microsoft Foundry projekti lõpp-punkti ja API võtmega:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvesta fail**: Salvesta muudatused ja sulge tekstiredaktor.

5. **Paigalda `python-dotenv`**: Kui pole veel paigaldatud, pead paigaldama paketi `python-dotenv`, et laadida keskkonna muutujad `.env` failist oma Python rakendusse. Saad selle paigaldada kasutades `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laadi keskkonnamuutujad oma Python skriptis**: Kasuta oma Python skriptis paketti `python-dotenv`, et laadida keskkonna muutujad failist `.env`:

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

See on kõik! Sa lõid edukalt `.env` faili, lisasid oma Microsoft Foundry Models volitused ja laadisid need oma Python rakendusse.

🔐 Ära kunagi pühenda .env—see on juba .gitignore’s.
Täielikud teenusepakkuja juhised on saadaval [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mis edasi?

| Ma tahan…         | Mine…                                                                    |
|-------------------|--------------------------------------------------------------------------|
| Alustada õppetundi 1 | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)                         |
| Seadistada LLM-teenuse pakkuja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                     |
| Tutvuda teiste õppuritega | [Liitu meie Discordiga](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)                   |

## 5. Veaotsing

| Sümptom                                | Lahendus                                                         |
|---------------------------------------|-----------------------------------------------------------------|
| `python not found`                     | Lisa Python PATH-i või ava terminal uuesti peale paigaldust     |
| `pip` ei saa ehitada rattaid (Windows) | Paigalda `pip install --upgrade pip setuptools wheel` ja proovi uuesti.                   |
| `ModuleNotFoundError: dotenv`                     | Käivita `pip install -r requirements.txt` (keskkond polnud paigaldatud).       |
| Dockeri ehitus ebaõnnestub *Puudub kettaruum* | Docker Desktop ▸ *Settings* ▸ *Resources* → suurenda ketta suurust. |
| VS Code pidevalt küsib uuesti avamist | Sul võib olla mõlemad võimalused korraga aktiivsed; vali üks (venv **või** konteiner) |
| OpenAI 401 / 429 vead                  | Kontrolli `OPENAI_API_KEY` väärtust / päringute sagedust.      |
| Vead Conda kasutamisel                 | Paigalda Microsoft AI raamatukogud kasutades `conda install -c microsoft azure-ai-ml` |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->