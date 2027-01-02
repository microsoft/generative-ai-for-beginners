# Vietinė sąranka 🖥️

**Naudokite šį vadovą, jei norite viską paleisti savo nešiojamajame kompiuteryje.**   
Galite rinktis vieną iš dviejų būdų: **(A) savasis Python + virtualioji aplinka** arba **(B) VS Code kūrimo konteineris su Docker**.  
Pasirinkite jums patogesnį būdą – abiem atvejais mokysitės tų pačių dalykų.

**Vietinis kodas ir vietinis išvedimas – ne tas pats.** Toliau pateikti variantai įdiegia kurso
įrankius jūsų kompiuteryje; debesijos pavyzdžiams vis tiek reikės atitinkamo paslaugos teikėjo. Jei norite vykdyti
išvedimą įrenginyje, naudokite savąją aplinką ir [Foundry Local diagnostiką](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces negali pasiekti jūsų nešiojamojo kompiuterio loopback adreso, o konteinerio
`localhost` nurodo tą konteinerį, o ne pagrindinį kompiuterį.

## 1. Būtinosios sąlygos

| Įrankis               | Versija / Pastabos                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) rekomenduojama; mažiausia versija – Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) TypeScript pavyzdžiams 6–9 ir 11 pamokose |
| **Git**            | Naujausia (pateikiama kartu su Xcode / Git for Windows / Linux paketų tvarkytuvė)                   |
| **VS Code**        | Pasirinktinai, bet rekomenduojama <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Tik* B variantui. Įdiegti nemokamai: <https://docs.docker.com/desktop/>                |

> 💡 **Patarimas** – Patikrinkite įrankius terminale:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript pavyzdžiuose patikrinkite `node --version` prieš diegdami priklausomybes. Kiekvieno pavyzdžio kataloge paleiskite `npm ci`, `npm run build`, ir `npm start`. Palikite įtrauktą TypeScript 5 kompiliatorių: pavyzdžiuose naudojama `ts-node`, kuriai reikia kompiliatoriaus API, kurios TypeScript 7 neteikia.

Python 3.14 iš Python projekto gauna klaidų ir saugumo pataisymus. Python
3.12 ir 3.13 tebėra palaikomos saugumo pataisomis, tačiau nėra rekomenduojamas
naujos aplinkos pradinis pasirinkimas. Patikrinkite [Python versijų būseną](https://devguide.python.org/versions/)
rinkdamiesi interpretatorių.

Pradėkite nuo rekomenduojamos versijos, o ne manykite, kad naujesniam Python leidimui
yra paketų kiekvienai pamokai. Visų pirma 20-oje pamokoje naudojamai FAISS bibliotekai
reikia kompiliacijos, skirtos jūsų Python versijai ir operacinei sistemai.

## 2. A variantas – savasis Python (greičiausias)

### 1 žingsnis. Klonuokite šią saugyklą

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2 žingsnis. Sukurkite ir aktyvinkite virtualiąją aplinką

Pirmiausia paleiskite `python --version` ir patikrinkite, kurį interpretatorių naudoja jūsų terminalas.
Jei atnaujinate esamą aplinką, sukurkite naują naudodami naujesnį
Python diegimą, o ne kopijuokite seną aplinką. Virtualioji aplinka
atskiria šio kurso paketus nuo kitų projektų.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Raginimas dabar turėtų prasidėti (.venv)— tai reiškia, kad esate virtualiojoje aplinkoje.

### 3 žingsnis. Įdiekite priklausomybes

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Jei pamoka turi atskirą `requirements.txt`, sukurkite atskirą virtualiąją aplinką
tai pamokai ir įdiekite būtent tą failą. Taip jos SDK versijos lieka suderintos;
pavyzdžiui, 17-oje pamokoje naudojamas atskirai prisegtas Agent Framework rinkinys.

Pereikite prie 3 skyriaus apie [API raktus](#3-add-your-api-keys)

## 2. B variantas – VS Code kūrimo konteineris (Docker)

Šią saugyklą ir kursą parengėme naudodami [kūrimo konteinerį](https://containers.dev?WT.mc_id=academic-105485-koreyst) kuriame yra Universal atvaizdo .NET, Node.js ir Java įrankiai bei parenkama Python 3.14.11 versija. Konfigūracija yra faile `.devcontainer/devcontainer.json`. Atidarydami bloknotą, pasirinkite **Python (GenAI kurso)** branduolį.

>**Kodėl verta rinktis šį variantą?**
>Aplinka identiška Codespaces aplinkai; priklausomybių versijos nenukrypsta.

### 0 žingsnis. Įdiekite papildomus komponentus

Docker Desktop – patikrinkite, ar ```docker --version``` veikia.
VS Code Remote – Containers plėtinys (ID: ms-vscode-remote.remote-containers).

### 1 žingsnis. Atidarykite saugyklą VS Code

Failas ▸ Atidaryti aplanką… → generative-ai-for-beginners

VS Code aptinka .devcontainer/ ir pateikia raginimą.

### 2 žingsnis. Atidarykite iš naujo konteineryje

Spustelėkite „Atidaryti iš naujo konteineryje“. Pirmasis kūrimas gali trukti kelias minutes, kol įdiegiami Python ir kurso paketai.
Kai pasirodo terminalo raginimas, esate konteineryje.

## 2. C variantas – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yra lengva diegimo programa, skirta įdiegti [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ir kelis paketus.
Pati Conda yra paketų tvarkytuvė, leidžianti lengvai nustatyti ir perjungti skirtingas Python [**virtualiąsias aplinkas**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ir paketus. Ji taip pat praverčia diegiant paketus, kurių nėra `pip`.

### 0 žingsnis. Įdiekite Miniconda

Vadovaukitės [MiniConda diegimo vadovu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ir ją nustatykite.

```bash
conda --version
```

### 1 žingsnis. Sukurkite virtualiąją aplinką

Naudokite pateiktą `.devcontainer/environment.yml` failą iš saugyklos šakninio katalogo.

### 2 žingsnis. Užpildykite aplinkos failą

Faile pasirenkamas naujausias Python 3.14 pataisų leidimas, prieinamas Conda `defaults`
kanale. Conda paketai gali pasirodyti vėliau nei Python.org leidimas; jei
jums iškart reikia tikslaus Python 3.14.11 interpretatoriaus, naudokite A variantą.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3 žingsnis. Sukurkite Conda aplinką

Paleiskite toliau pateiktas komandas komandinės eilutės/terminale

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jei kyla problemų, žr. [Conda aplinkų vadovą](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. D variantas – klasikinis Jupyter / Jupyter Lab (naršyklėje)

> **Kam tai skirta?**  
> Visiems, kam patinka klasikinė Jupyter sąsaja arba kas nori paleisti bloknotus be VS Code.  

### 1 žingsnis. Įsitikinkite, kad įdiegtas Jupyter

Norėdami paleisti Jupyter vietoje, atidarykite terminalą/arba komandinę eilutę, pereikite į kurso katalogą ir vykdykite:

```bash
jupyter notebook
```

arba

```bash
jupyterhub
```

Taip bus paleistas Jupyter egzempliorius, o prieigos URL bus rodomas komandinės eilutės lange.

Atidarę URL, turėtumėte matyti kurso turinį ir galėti pereiti į bet kurį `*.ipynb` failą. Pavyzdžiui, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Pridėkite API raktus

Kuriant bet kokio tipo programą svarbu saugiai laikyti API raktus. Rekomenduojame nelaikyti API raktų tiesiogiai kode. Paskelbus šiuos duomenis viešoje saugykloje gali kilti saugumo problemų ir net nepageidaujamų išlaidų, jei jais pasinaudotų piktavalis.
Čia pateikiamas nuoseklus vadovas, kaip sukurti `.env` failą Python ir pridėti Microsoft Foundry Models prisijungimo duomenis:

> **Pastaba:** Šiame skyriuje konfigūruojami raktu grindžiami [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pavyzdžiai. Jei jūsų ištekliuje API raktai išjungti, neįjunkite jų vien dėl kurso: naudokite [06 pamokos sąranką be rakto](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) arba [17 pamoką](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local nereikia debesijos rakto, tačiau pradiniams modelio/vykdymo aplinkos atsisiuntimams reikalingas tinklo ryšys, o peržiūros palaikymo laikotarpis dar nepatvirtintas.

1. **Pereikite į projekto katalogą**: Atidarykite terminalą arba komandų eilutę ir pereikite į projekto šakninį katalogą, kuriame norite sukurti `.env` failą.

   ```bash
   cd path/to/your/project
   ```

2. **Sukurkite `.env` failą**: Naudodami pageidaujamą teksto rengyklę sukurkite naują failą pavadinimu `.env`. Jei naudojate komandinę eilutę, galite naudoti `touch` (Unix pagrindu veikiančiose sistemose) arba `echo` (Windows sistemoje):

   Unix pagrindu veikiančios sistemos:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redaguokite `.env` failą**: Atidarykite `.env` failą teksto rengyklėje (pvz., VS Code, Notepad++ ar bet kurioje kitoje rengyklėje). Įtraukite į failą toliau pateiktas eilutes, vietaženklius pakeisdami tikru Microsoft Foundry projekto adresu ir API raktu:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Išsaugokite failą**: Išsaugokite pakeitimus ir uždarykite teksto rengyklę.

5. **Įdiekite `python-dotenv`**: Jei dar to nepadarėte, turėsite įdiegti `python-dotenv` paketą, kad aplinkos kintamieji iš `.env` failo būtų įkelti į Python programą. Jį galite įdiegti naudodami `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Įkelkite aplinkos kintamuosius Python scenarijuje**: Python scenarijuje naudokite `python-dotenv` paketą aplinkos kintamiesiems iš `.env` failo įkelti:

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

Štai ir viskas! Sėkmingai sukūrėte `.env` failą, pridėjote Microsoft Foundry Models prisijungimo duomenis ir įkėlėte juos į Python programą.

🔐 Niekada neįtraukite .env į saugyklą – jis jau įtrauktas į .gitignore.
Išsamios teikėjų instrukcijos pateiktos [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Kas toliau?

| Noriu…          | Eiti į…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Pradėti 1 pamoką      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Nustatyti LLM teikėją | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Susipažinti su kitais besimokančiaisiais | [Prisijungti prie mūsų Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Trikčių šalinimas

| Požymis                                   | Sprendimas                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Įtraukite Python į PATH arba įdiegę iš naujo atidarykite terminalą            |
| `pip` nepavyksta sukurti wheels (Windows)       | `pip install --upgrade pip setuptools wheel` ir bandykite dar kartą.        |
| `ModuleNotFoundError: dotenv`             | Paleiskite `pip install -r requirements.txt` (aplinka nebuvo įdiegta).   |
| Docker kūrimas nepavyksta *Nebėra vietos*        | Docker Desktop ▸ *Parametrai* ▸ *Ištekliai* → padidinkite disko dydį. |
| VS Code vis prašo atidaryti iš naujo         | Gali būti aktyvūs abu variantai; pasirinkite vieną (venv **arba** konteinerį)|
| OpenAI 401 / 429 klaidos                   | Patikrinkite `OPENAI_API_KEY` reikšmę / užklausų dažnio ribojimus.             |
| Conda neranda prašomos Python versijos    | Patikrinkite pasirinktame kanale prieinamas versijas arba naudokite A variantą su Python.org leidimu. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->