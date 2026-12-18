# Lokal installation 🖥️

**Använd den här guiden om du föredrar att köra allt på din egen dator.**   
Du har två alternativ: **(A) inbyggd Python + virtuell miljö** eller **(B) VS Code Dev Container med Docker**.  
Välj det som känns enklast – båda leder till samma lektioner.

## 1. Förkunskaper

| Verktyg               | Version / Kommentarer                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) rekommenderas; Python 3.12 är minimum |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) för TypeScript-exemplen i lektion 6–9 och 11 |
| **Git**            | Senaste (ingår i Xcode / Git för Windows / pakethanteraren för Linux)                   |
| **VS Code**        | Valfritt men rekommenderas <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Endast* för alternativ B. Kostnadsfri installation: <https://docs.docker.com/desktop/>                |

> 💡 **Tips** – Kontrollera verktygen i en terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

För TypeScript-exemplen kontrollerar du `node --version` innan du installerar beroenden. Kör följande i varje exempelkatalog: `npm ci`, `npm run build`, och `npm start`. Behåll den medföljande TypeScript 5-kompilatorn: exemplen använder `ts-node`, vilket kräver ett kompilator-API som TypeScript 7 inte tillhandahåller.

Python 3.14 får buggfixar och säkerhetsuppdateringar från Python-projektet. Python
3.12 och 3.13 får fortfarande säkerhetsuppdateringar, men rekommenderas inte som
utgångspunkt för en ny miljö. Se [supportstatus för Python-versioner](https://devguide.python.org/versions/)
när du väljer en interpreter.

Börja med den rekommenderade versionen i stället för att anta att en nyare Python-version
har paket för varje lektion. I synnerhet behöver FAISS-biblioteket som används i lektion 20
en version som är byggd för din Python-version och ditt operativsystem.

## 2. Alternativ A – Inbyggd Python (snabbast)

### Steg 1 Klona det här arkivet

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Steg 2 Skapa och aktivera en virtuell miljö

Kör först `python --version` för att kontrollera vilken interpreter terminalen använder.
Om du uppgraderar en befintlig miljö skapar du en ny med den nyare
Python-installationen i stället för att kopiera den gamla miljön. En virtuell miljö
håller kursens paket åtskilda från andra projekt.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Kommandotolken ska nu börja med (.venv)– det betyder att du är inne i den virtuella miljön.

### Steg 3 Installera beroenden

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Om en lektion har en egen `requirements.txt`skapar du en separat virtuell miljö
för den lektionen och installerar den filen i stället. Då hålls dess SDK-versioner samlade;
till exempel använder lektion 17 en separat, versionslåst Agent Framework-stack.

Gå vidare till avsnitt 3 om [API-nycklar](#3-add-your-api-keys)

## 2. Alternativ B – VS Code Dev Container (Docker)

Vi har konfigurerat det här arkivet och kursen med en [utvecklingscontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) som innehåller Universal-avbildningens .NET-, Node.js- och Java-verktyg och väljer Python 3.14.11. Konfigurationen finns i `.devcontainer/devcontainer.json`. När du öppnar en notebook väljer du kärnan **Python (GenAI-kurs)** .

>**Varför välja detta?**
>Samma miljö som i Codespaces; inga avvikelser i beroenden.

### Steg 0 Installera tilläggen

Docker Desktop – kontrollera att det ```docker --version``` fungerar.
VS Code-tillägget Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Steg 1 Öppna arkivet i VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code identifierar .devcontainer/ och visar en fråga.

### Steg 2 Öppna på nytt i containern

Klicka på ”Reopen in Container”. Det första bygget kan ta flera minuter medan Python och kurspaketen installeras.
När terminalens kommandotolk visas är du inne i containern.

## 2. Alternativ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) är ett lättviktigt installationsprogram för [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python och några paket.
Conda är en pakethanterare som gör det enkelt att konfigurera och växla mellan olika virtuella [**Python-miljöer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) och paket. Den är också praktisk för att installera paket som inte finns tillgängliga via `pip`.

### Steg 0 Installera Miniconda

Följ [installationsguiden för MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) för att konfigurera det.

```bash
conda --version
```

### Steg 1 Skapa en virtuell miljö

Använd den medföljande `.devcontainer/environment.yml` filen från arkivets rotkatalog.

### Steg 2 Fyll i miljöfilen

Filen väljer den senaste Python 3.14-korrigeringsversionen som finns i Condas `defaults`
kanal. Conda-paket kan bli tillgängliga senare än en Python.org-version; använd alternativ A
om du behöver exakt Python 3.14.11-interpreter direkt.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Steg 3 Skapa din Conda-miljö

Kör kommandona nedan på kommandoraden/i terminalen

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se [guiden för Conda-miljöer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) om du stöter på problem.

## 2 Alternativ D – Klassiska Jupyter / Jupyter Lab (i webbläsaren)

> **Vem passar detta för?**  
> Alla som gillar det klassiska Jupyter-gränssnittet eller vill köra notebook-filer utan VS Code.  

### Steg 1 Kontrollera att Jupyter är installerat

Om du vill starta Jupyter lokalt öppnar du terminalen/och går till kurskatalogen på kommandoraden och kör:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Detta startar en Jupyter-instans, och URL:en du använder för att komma åt den visas i kommandoradsfönstret.

När du öppnar URL:en bör du se kursöversikten och kunna navigera till valfri `*.ipynb` fil. Till exempel `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Lägg till dina API-nycklar

Det är viktigt att skydda dina API-nycklar när du bygger alla typer av program. Vi rekommenderar att du inte lagrar några API-nycklar direkt i koden. Om du checkar in sådana uppgifter i ett offentligt arkiv kan det leda till säkerhetsproblem och oönskade kostnader om någon illasinnad använder dem.
Här följer en stegvis guide till hur du skapar en `.env` fil för Python och lägger till dina autentiseringsuppgifter för Microsoft Foundry Models:

> **Obs!:** Den här guiden använder [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) använder samma minimikrav för Python och autentisering med Microsoft Entra ID i stället för modell-API-nycklar; följ den lokala konfigurationen för lektionen. Vill du arbeta helt offline? Se [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Gå till projektkatalogen**: Öppna terminalen eller kommandotolken och gå till projektets rotkatalog där du vill skapa `.env` filen.

   ```bash
   cd path/to/your/project
   ```

2. **Skapa `.env` filen**: Använd valfri textredigerare för att skapa en ny fil med namnet `.env`. Om du använder kommandoraden kan du använda `touch` (på Unix-baserade system) eller `echo` (i Windows):

   Unix-baserade system:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redigera `.env` filen**: Öppna `.env` filen i en textredigerare (till exempel VS Code, Notepad++ eller någon annan redigerare). Lägg till följande rader i filen och ersätt platshållarna med din faktiska projekt-slutpunkt och API-nyckel för Microsoft Foundry:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spara filen**: Spara ändringarna och stäng textredigeraren.

5. **Installera `python-dotenv`**: Om du inte redan har gjort det behöver du installera paketet `python-dotenv` för att läsa in miljövariabler från `.env` filen i ditt Python-program. Du kan installera det med `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Läs in miljövariabler i Python-skriptet**: Använd paketet `python-dotenv` i Python-skriptet för att läsa in miljövariablerna från `.env` filen:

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

Klart! Du har skapat en `.env` fil, lagt till dina autentiseringsuppgifter för Microsoft Foundry Models och läst in dem i Python-programmet.

🔐 Checka aldrig in .env – den finns redan i .gitignore.
Fullständiga instruktioner för leverantörer finns i [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Vad händer härnäst?

| Jag vill…          | Gå till…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Börja lektion 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Konfigurera en LLM-leverantör | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Träffa andra som lär sig | [Gå med i vår Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Felsökning

| Symptom                                   | Lösning                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Lägg till Python i PATH eller öppna terminalen igen efter installationen            |
| `pip` det går inte att bygga wheels (Windows)       | `pip install --upgrade pip setuptools wheel` och försök igen.        |
| `ModuleNotFoundError: dotenv`             | Kör `pip install -r requirements.txt` (miljön har inte installerats).   |
| Docker-bygget misslyckas *Slut på diskutrymme*        | Docker Desktop ▸ *Inställningar* ▸ *Resurser* → öka diskutrymmet. |
| VS Code ber hela tiden om att öppna på nytt         | Du kan ha båda alternativen aktiva; välj ett (virtuell miljö **eller** container)|
| OpenAI 401-fel / 429-fel                   | Kontrollera `OPENAI_API_KEY` värdet / och gränserna för anropsfrekvens.             |
| Conda hittar inte den begärda Python-versionen    | Kontrollera vilka versioner som finns i den valda kanalen, eller använd alternativ A för Python.org-versionen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->