# Vietinė sąranka 🖥️

**Naudokite šį vadovą, jei norite viską paleisti savo kompiuteryje.**   
Galite rinktis vieną iš dviejų būdų: **(A) vietinę Python ir virtualiosios aplinkos sąranką** arba **(B) VS Code kūrimo konteinerį su Docker**.  
Rinkitės, kuris būdas atrodo paprastesnis – abiem atvejais išmoksite tą patį.

## 1. Būtinosios sąlygos

| Įrankis               | Versija / Pastabos                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) rekomenduojama; minimali versija – Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) TypeScript pavyzdžiams 6–9 ir 11 pamokose |
| **Git**            | Naujausia (yra su Xcode / Git for Windows / Linux paketų tvarkytuvė)                   |
| **VS Code**        | Pasirinktinai, bet rekomenduojama <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Tik* B parinkčiai. Nemokamai atsisiųsti: <https://docs.docker.com/desktop/>                |

> 💡 **Patarimas** – patikrinkite įrankius terminale:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript pavyzdžių atveju prieš diegdami priklausomybes patikrinkite `node --version` Kiekvieno pavyzdžio kataloge paleiskite `npm ci`, `npm run build`, tada `npm start`. Palikite įtrauktą TypeScript 5 kompiliatorių: pavyzdžiuose naudojamas `ts-node`, kuriam reikia kompiliatoriaus API, kurios TypeScript 7 nepateikia.

Python projektas teikia Python 3.14 klaidų ir saugos pataisas. Python
3.12 ir 3.13 tebepalaikomos teikiant saugos pataisas, tačiau naujai aplinkai kurti jų
nerekomenduojama rinktis pirmiausia. Rinkdamiesi interpretatorių, patikrinkite [Python versijų palaikymo būseną](https://devguide.python.org/versions/)
.

Pradėkite nuo rekomenduojamos versijos, o ne manykite, kad naujesniam Python leidimui
yra paketų kiekvienai pamokai. Visų pirma, 20-oje pamokoje naudojamai FAISS bibliotekai
reikia versijos, skirtos jūsų Python versijai ir operacinei sistemai.

## 2. A parinktis – vietinė Python sąranka (greičiausias)

### 1 veiksmas. Klonuokite šią saugyklą

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2 veiksmas. Sukurkite ir aktyvinkite virtualiąją aplinką

Pirmiausia paleiskite `python --version` ir patikrinkite, kurį interpretatorių naudoja jūsų terminalas.
Jei atnaujinate esamą aplinką, sukurkite naują naudodami naujesnę
Python diegimo versiją, užuot kopijavę seną aplinką. Virtualioji aplinka
leidžia šio kurso paketus laikyti atskirai nuo kitų projektų.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Raginimas dabar turėtų prasidėti (.venv)— tai reiškia, kad esate aplinkoje.

### 3 veiksmas. Įdiekite priklausomybes

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Jei pamoka turi atskirą `requirements.txt`, sukurkite tai pamokai atskirą virtualiąją aplinką
ir vietoj jo įdiekite tą failą. Taip kartu išlaikomos jos SDK versijos;
pavyzdžiui, 17-oje pamokoje naudojama atskirai nurodytų versijų Agent Framework komponentų grupė.

Pereikite į 3 skyrių apie [API raktus](#3-add-your-api-keys)

## 2. B parinktis – VS Code kūrimo konteineris (Docker)

Šią saugyklą ir kursą paruošėme naudodami [kūrimo konteinerį](https://containers.dev?WT.mc_id=academic-105485-koreyst) su Universal atvaizdu, kuriame yra .NET, Node.js ir Java įrankiai, o Python versija nustatyta į 3.14.11. Konfigūracija pateikta `.devcontainer/devcontainer.json`. Atverdami bloknotą, pasirinkite **Python (GenAI kurso)** branduolį.

>**Kodėl verta rinktis šį būdą?**
>Aplinka tokia pati kaip Codespaces; priklausomybių versijos nesiskiria.

### 0 veiksmas. Įdiekite papildomus komponentus

Docker Desktop – patikrinkite, ar ```docker --version``` veikia.
VS Code plėtinys Remote – Containers (ID: ms-vscode-remote.remote-containers).

### 1 veiksmas. Atverkite saugyklą VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code aptinka .devcontainer/ ir pateikia raginimą.

### 2 veiksmas. Atverkite iš naujo konteineryje

Spustelėkite „Reopen in Container“. Pirmasis komponavimas gali užtrukti kelias minutes, kol įdiegiami Python ir kurso paketai.
Kai pasirodo terminalo raginimas, esate konteineryje.

## 2. C parinktis – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yra nedidelė diegimo programa, skirta įdiegti [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ir kelis paketus.
Conda yra paketų tvarkytuvė, leidžianti lengvai nustatyti ir perjungti skirtingas Python [**virtualiąsias aplinkas**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) bei paketus. Ji taip pat praverčia diegiant paketus, kurių nėra per `pip`.

### 0 veiksmas. Įdiekite Miniconda

Vadovaukitės [MiniConda diegimo vadovu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ir ją nustatykite.

```bash
conda --version
```

### 1 veiksmas. Sukurkite virtualiąją aplinką

Naudokite pateiktą `.devcontainer/environment.yml` failą iš saugyklos šakninio katalogo.

### 2 veiksmas. Užpildykite aplinkos failą

Faile pasirenkamas naujausias Python 3.14 pataisų leidimas, pasiekiamas Conda `defaults`
kanale. Conda paketai gali pasirodyti vėliau nei Python.org leidimas; jei iškart
reikia būtent Python 3.14.11 interpretatoriaus, naudokite A parinktį.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3 veiksmas. Sukurkite Conda aplinką

Paleiskite toliau pateiktas komandas komandų eilutės/terminale

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jei kyla problemų, žr. [Conda aplinkų vadovą](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. D parinktis – klasikinis Jupyter / Jupyter Lab (naršyklėje)

> **Kam tai skirta?**  
> Visiems, mėgstantiems klasikinę Jupyter sąsają arba norintiems paleisti bloknotus nenaudojant VS Code.  

### 1 veiksmas. Įsitikinkite, kad įdiegtas Jupyter

Norėdami paleisti Jupyter vietiniame kompiuteryje, atverkite terminalą/arba komandų eilutę, pereikite į kurso katalogą ir vykdykite:

```bash
jupyter notebook
```

arba

```bash
jupyterhub
```

Bus paleistas Jupyter egzempliorius, o URL, kuriuo jį pasieksite, bus parodytas komandų eilutės lange.

Atvėrę URL, turėtumėte matyti kurso turinį ir galėti pereiti prie bet kurio `*.ipynb` failo. Pavyzdžiui, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Pridėkite API raktus

Kuriant bet kokio tipo programas svarbu saugoti API raktus. Rekomenduojame nelaikyti API raktų tiesiogiai kode. Jei šiuos duomenis įkelsite į viešą saugyklą, gali kilti saugos problemų, o piktavaliui juos panaudojus – ir nenumatytų išlaidų.
Toliau pateikiamas nuoseklus vadovas, kaip sukurti `.env` failą, skirtą Python, ir pridėti Microsoft Foundry Models kredencialus:

> **Pastaba:** Šiame vadove naudojama [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [17-oje pamokoje](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) naudojamas tas pats minimalus Python reikalavimas ir Microsoft Entra ID autentifikavimas, o ne modelio API raktai; vadovaukitės tos pamokos sąrankos instrukcijomis. Norite dirbti visiškai neprisijungę? Žr. [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Pereikite į projekto katalogą**: Atverkite terminalą arba komandų eilutę ir pereikite į projekto šakninį katalogą, kuriame norite sukurti `.env` failą.

   ```bash
   cd path/to/your/project
   ```

2. **Sukurkite `.env` failą**: Naudodami norimą teksto rengyklę sukurkite naują failą pavadinimu `.env`. Jei naudojate komandų eilutę, galite naudoti `touch` (Unix pagrindu veikiančiose sistemose) arba `echo` (Windows sistemoje):

   Unix pagrindu veikiančios sistemos:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redaguokite `.env` failą**: Atverkite `.env` failą teksto rengyklėje ((pvz., VS Code, Notepad++ ar bet kurioje kitoje rengyklėje)). Į failą įtraukite šias eilutes ir vietoj vietaženklių nurodykite tikrą Microsoft Foundry projekto galinį punktą ir API raktą:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Išsaugokite failą**: Išsaugokite pakeitimus ir užverkite teksto rengyklę.

5. **Įdiekite `python-dotenv`**: Jei dar to nepadarėte, turėsite įdiegti `python-dotenv` paketą, kuris įkelia aplinkos kintamuosius iš `.env` failo į Python programą. Jį galite įdiegti naudodami `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Įkelkite aplinkos kintamuosius į Python scenarijų**: Python scenarijuje naudokite `python-dotenv` paketą, kad iš `.env` failo įkeltumėte aplinkos kintamuosius:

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

Štai ir viskas! Sėkmingai sukūrėte `.env` failą, įtraukėte Microsoft Foundry Models kredencialus ir įkėlėte juos į Python programą.

🔐 Niekada neįkelkite .env į saugyklą – šis failas jau įtrauktas į .gitignore.
Išsamias teikėjo instrukcijas rasite [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Kas toliau?

| Noriu…          | Pereiti į…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Pradėti 1-ą pamoką      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nustatyti LLM teikėją | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Susipažinti su kitais besimokančiaisiais | [Prisijunkite prie mūsų Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Trikčių šalinimas

| Požymis                                   | Sprendimas                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Įtraukite Python į PATH arba įdiegę iš naujo atverkite terminalą            |
| `pip` nepavyksta sukurti dvejetainių paketų (Windows)       | `pip install --upgrade pip setuptools wheel` tada bandykite dar kartą.        |
| `ModuleNotFoundError: dotenv`             | Paleiskite `pip install -r requirements.txt` (aplinka neįdiegta).   |
| Docker komponavimas nepavyksta *Nebėra vietos*        | Docker Desktop ▸ *Nustatymai* ▸ *Ištekliai* → padidinkite disko dydį. |
| VS Code nuolat ragina atverti iš naujo         | Gali būti aktyvios abi parinktys; pasirinkite vieną: (virtualiąją aplinką **arba** konteinerį)|
| OpenAI klaida 401 / arba 429 klaidos                   | Patikrinkite `OPENAI_API_KEY` reikšmę ir / užklausų spartos apribojimus.             |
| Conda neranda nurodytos Python versijos    | Patikrinkite, kokios versijos pasiekiamos pasirinktame kanale, arba Python.org leidimui naudokite A parinktį. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->