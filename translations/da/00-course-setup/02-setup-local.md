# Lokal opsætning 🖥️

**Brug denne vejledning, hvis du foretrækker at køre alt på din egen bærbare computer.**   
Du har to muligheder: **(A) native Python + virtuelt miljø** eller **(B) VS Code Dev Container med Docker**.  
Vælg den mulighed, der virker nemmest – begge fører til de samme lektioner.

## 1. Forudsætninger

| Værktøj               | Version / Bemærkninger                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) anbefalet; Python 3.12 som minimum |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) til TypeScript-eksemplerne i lektion 6-9 og 11 |
| **Git**            | Seneste (følger med Xcode / Git til Windows / Linux-pakkehåndtering)                   |
| **VS Code**        | Valgfrit, men anbefalet <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Kun* til mulighed B. Gratis installation: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Kontrollér værktøjerne i en terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Til TypeScript-eksemplerne skal du kontrollere `node --version` før du installerer afhængigheder. Kør følgende i hver eksempelkatalog: `npm ci`, `npm run build`, og `npm start`. Behold den medfølgende TypeScript 5-kompiler: Eksemplerne bruger `ts-node`, som kræver en compiler-API, der ikke findes i TypeScript 7.

Python 3.14 modtager fejlrettelser og sikkerhedsopdateringer fra Python-projektet. Python
3.12 og 3.13 understøttes fortsat med sikkerhedsopdateringer, men anbefales ikke som
udgangspunkt for et nyt miljø. Se [status for Python-versioner](https://devguide.python.org/versions/)
når du vælger en fortolker.

Start med den anbefalede version i stedet for at antage, at en nyere Python-version
har pakker til alle lektioner. Især kræver FAISS-biblioteket, der bruges i lektion 20,
et build, der passer til din Python-version og dit operativsystem.

## 2. Mulighed A – Native Python (hurtigst)

### Trin 1: Klon dette repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Trin 2: Opret og aktivér et virtuelt miljø

Kør først `python --version` for at kontrollere, hvilken fortolker din terminal bruger.
Hvis du opgraderer et eksisterende miljø, skal du oprette et nyt med den nyere
Python-installation i stedet for at kopiere det gamle miljø. Et virtuelt miljø
holder dette kursus' pakker adskilt fra andre projekter.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Prompten bør nu begynde med (.venv)— det betyder, at du er inde i miljøet.

### Trin 3: Installer afhængigheder

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Hvis en lektion har sin egen `requirements.txt`, skal du oprette et separat virtuelt miljø
til den lektion og installere den fil i stedet. Så holdes dens SDK-versioner samlet;
for eksempel bruger lektion 17 en separat, fastlåst Agent Framework-stak.

Gå videre til afsnit 3 om [API-nøgler](#3-add-your-api-keys)

## 2. Mulighed B – VS Code Dev Container (Docker)

Vi har konfigureret dette repo og kursus med en [udviklingscontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) der indeholder Universal-imagets .NET-, Node.js- og Java-værktøjer og vælger Python 3.14.11. Konfigurationen findes i `.devcontainer/devcontainer.json`. Når du åbner en notesbog, skal du vælge kernen **Python (GenAI-kursus)** .

>**Hvorfor vælge denne mulighed?**
>Samme miljø som i Codespaces; ingen afvigelser i afhængighederne.

### Trin 0: Installer tilføjelserne

Docker Desktop – bekræft, at ```docker --version``` virker.
VS Code-udvidelsen Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Trin 1: Åbn repoet i VS Code

Fil ▸ Åbn mappe… → generative-ai-for-beginners

VS Code registrerer .devcontainer/ og viser en prompt.

### Trin 2: Åbn igen i containeren

Klik på “Åbn igen i container”. Det første build kan tage flere minutter, mens Python og kursets pakker installeres.
Når terminalprompten vises, er du inde i containeren.

## 2. Mulighed C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) er et letvægtsinstallationsprogram til installation af [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python samt nogle få pakker.
Conda er selv en pakkehåndtering, der gør det nemt at konfigurere og skifte mellem forskellige Python [**virtuelle miljøer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) og pakker. Det er også nyttigt til at installere pakker, der ikke er tilgængelige via `pip`.

### Trin 0: Installer Miniconda

Følg [installationsvejledningen til MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) for at konfigurere det.

```bash
conda --version
```

### Trin 1: Opret et virtuelt miljø

Brug den medfølgende `.devcontainer/environment.yml` fil fra repoets rodmappe.

### Trin 2: Udfyld miljøfilen

Filen vælger den seneste Python 3.14-patchversion, der er tilgængelig i Condas `defaults`
kanal. Conda-pakker kan blive tilgængelige senere end en Python.org-udgivelse; brug mulighed A
hvis du har brug for Python 3.14.11-fortolkeren med det samme.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Trin 3: Opret dit Conda-miljø

Kør kommandoerne nedenfor i din/kommandolinjeterminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se [vejledningen til Conda-miljøer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) hvis du støder på problemer.

## 2. Mulighed D – Klassisk Jupyter / Jupyter Lab (i din browser)

> **Hvem er dette til?**  
> Alle, der holder af den klassiske Jupyter-grænseflade eller vil køre notesbøger uden VS Code.  

### Trin 1: Sørg for, at Jupyter er installeret

Hvis du vil starte Jupyter lokalt, skal du gå til/kommandolinjen, navigere til kursuskataloget og køre:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Dette starter en Jupyter-instans, og URL-adressen til at åbne den vises i kommandolinjevinduet.

Når du åbner URL-adressen, bør du se kursusoversigten og kunne navigere til en hvilken som helst `*.ipynb` fil. For eksempel, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Tilføj dine API-nøgler

Det er vigtigt at beskytte dine API-nøgler, når du bygger enhver form for applikation. Vi anbefaler, at du ikke gemmer API-nøgler direkte i din kode. Hvis du overfører disse oplysninger til et offentligt repo, kan det medføre sikkerhedsproblemer og endda uønskede omkostninger, hvis en ondsindet aktør bruger dem.
Her er en trinvis vejledning til, hvordan du opretter en `.env` fil til Python og tilføjer dine legitimationsoplysninger til Microsoft Foundry Models:

> **Bemærk:** Denne vejledning bruger [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruger det samme minimum for Python og Microsoft Entra ID-godkendelse i stedet for model-API-nøgler; følg opsætningen for den pågældende lektion. Foretrækker du at arbejde helt offline? Se [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Gå til projektmappen**: Åbn din terminal eller kommandoprompt, og gå til projektets rodmappe, hvor du vil oprette `.env` filen.

   ```bash
   cd path/to/your/project
   ```

2. **Opret `.env` filen**: Brug din foretrukne teksteditor til at oprette en ny fil med navnet `.env`. Hvis du bruger kommandolinjen, kan du bruge `touch` (på Unix-baserede systemer) eller `echo` (på Windows):

   Unix-baserede systemer:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Rediger `.env` filen**: Åbn `.env` filen i en teksteditor (f.eks. VS Code, Notepad++ eller en anden editor). Føj følgende linjer til filen, og erstat pladsholderne med dit faktiske Microsoft Foundry-projekts slutpunkt og API-nøgle:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Gem filen**: Gem ændringerne, og luk teksteditoren.

5. **Installer `python-dotenv`**: Hvis du ikke allerede har gjort det, skal du installere `python-dotenv` pakken for at indlæse miljøvariabler fra `.env` filen i din Python-applikation. Du kan installere den ved hjælp af `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Indlæs miljøvariabler i dit Python-script**: Brug `python-dotenv` pakken i dit Python-script til at indlæse miljøvariablerne fra `.env` filen:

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

Sådan! Du har oprettet en `.env` fil, tilføjet dine legitimationsoplysninger til Microsoft Foundry Models og indlæst dem i din Python-applikation.

🔐 Indsend aldrig .env til repoet – den er allerede i .gitignore.
Du finder de fulde instruktioner for udbydere i [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Hvad nu?

| Jeg vil…          | Gå til…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Start lektion 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Konfigurer en LLM-udbyder | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Mød andre kursister | [Deltag i vores Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Fejlfinding

| Symptom                                   | Løsning                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Føj Python til PATH, eller åbn terminalen igen efter installationen            |
| `pip` kan ikke bygge wheels (Windows)       | `pip install --upgrade pip setuptools wheel` og prøv igen.        |
| `ModuleNotFoundError: dotenv`             | Kør `pip install -r requirements.txt` (miljøet blev ikke installeret).   |
| Docker-build mislykkes *Ikke mere plads*        | Docker Desktop ▸ *Indstillinger* ▸ *Ressourcer* → øg diskstørrelsen. |
| VS Code bliver ved med at bede om at åbne igen         | Du har muligvis begge muligheder aktive; vælg enten (venv **eller** container)|
| OpenAI 401 / 429-fejl                   | Kontrollér `OPENAI_API_KEY` værdien / for anmodningshastighedsgrænser.             |
| Conda kan ikke finde den ønskede Python-version    | Kontrollér, hvilke versioner der er tilgængelige i den valgte kanal, eller brug mulighed A til Python.org-udgivelsen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->