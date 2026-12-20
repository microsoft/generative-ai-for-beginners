# Lokal konfigurasjon 🖥️

**Bruk denne veiledningen hvis du foretrekker å kjøre alt på din egen bærbare datamaskin.**   
Du har to alternativer: **(A) opprinnelig Python + virtuelt miljø** eller **(B) VS Code Dev Container med Docker**.  
Velg det som virker enklest – begge gir deg de samme leksjonene.

**Lokal kode og lokal inferens er forskjellig.** Alternativene nedenfor installerer kursets
verktøy på maskinen din; skyeksempler krever fortsatt den aktuelle leverandøren. For inferens på enheten
bruk det opprinnelige miljøet og [Foundry Local-diagnostikk](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces får ikke tilgang til loopback-adressen på den bærbare datamaskinen din, og en containers
`localhost` viser til den containeren, ikke vertsmaskinen.

## 1.  Forutsetninger

| Verktøy               | Versjon / Merknader                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) anbefalt; Python 3.12 er minimum |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) for TypeScript-eksemplene i leksjon 6–9 og 11 |
| **Git**            | Nyeste (følger med Xcode / Git for Windows / Linux-pakkebehandler)                   |
| **VS Code**        | Valgfritt, men anbefalt <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Bare* for alternativ B. Gratis installasjon: <https://docs.docker.com/desktop/>                |

> 💡 **Tips** – Bekreft verktøyene i en terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

For TypeScript-eksemplene må du kontrollere `node --version` før du installerer avhengigheter. Kjør følgende i hver eksempelmappe `npm ci`, `npm run build`, og `npm start`. Behold den inkluderte TypeScript 5-kompilatoren: Eksemplene bruker `ts-node`, som krever et kompilator-API som TypeScript 7 ikke tilbyr.

Python 3.14 får feilrettinger og sikkerhetsoppdateringer fra Python-prosjektet. Python
3.12 og 3.13 støttes fortsatt med sikkerhetsoppdateringer, men anbefales ikke som
utgangspunkt for et nytt miljø. Sjekk [status for Python-versjoner](https://devguide.python.org/versions/)
når du velger en tolk.

Begynn med den anbefalte versjonen i stedet for å anta at en nyere Python-versjon
har pakker for alle leksjonene. FAISS-biblioteket som brukes i leksjon 20
krever spesielt en versjon som er bygget for din Python-versjon og ditt operativsystem.

## 2.  Alternativ A – Opprinnelig Python (raskest)

### Trinn 1  Klon dette repositoriet

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Trinn 2 Opprett og aktiver et virtuelt miljø

Kjør først `python --version` for å sjekke hvilken tolk terminalen bruker.
Hvis du oppgraderer et eksisterende miljø, oppretter du et nytt med den nyere
Python-installasjonen i stedet for å kopiere det gamle miljøet. Et virtuelt miljø
holder pakkene for dette kurset atskilt fra andre prosjekter.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Ledeteksten skal nå begynne med (.venv)– det betyr at du er inne i miljøet.

### Trinn 3 Installer avhengigheter

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Hvis en leksjon har sin egen `requirements.txt`, oppretter du et eget virtuelt miljø
for den leksjonen og installerer den filen i stedet. Da holdes SDK-versjonene samlet;
for eksempel bruker leksjon 17 en egen, versjonslåst Agent Framework-stakk.

Gå til del 3 om [API-nøkler](#3-add-your-api-keys)

## 2. Alternativ B – VS Code Dev Container (Docker)

Vi har konfigurert dette repositoriet og kurset med en [utviklingscontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) som inkluderer .NET-, Node.js- og Java-verktøyene i Universal-avbildningen og velger Python 3.14.11. Konfigurasjonen finnes i `.devcontainer/devcontainer.json`. Når du åpner en notatblokk, velger du kjernen **Python (GenAI-kurset)** .

>**Hvorfor velge dette?**
>Identisk miljø som i Codespaces; ingen avvik i avhengighetene.

### Trinn 0 Installer tilleggene

Docker Desktop – bekreft at ```docker --version``` fungerer.
VS Code-utvidelsen Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Trinn 1 Åpne repositoriet i VS Code

Fil ▸ Åpne mappe…  → generative-ai-for-beginners

VS Code oppdager .devcontainer/ og viser en melding.

### Trinn 2 Åpne på nytt i containeren

Klikk på «Åpne på nytt i container». Det første bygget kan ta flere minutter mens Python og pakkene for kurset installeres.
Når terminalledeteksten vises, er du inne i containeren.

## 2.  Alternativ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) er et lettvektsinstallasjonsprogram for å installere [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python og noen få pakker.
Conda er i seg selv en pakkebehandler som gjør det enkelt å konfigurere og bytte mellom ulike Python- [**virtuelle miljøer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) og pakker. Den er også nyttig for å installere pakker som ikke er tilgjengelige via `pip`.

### Trinn 0  Installer Miniconda

Følg [installasjonsveiledningen for MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) for å konfigurere det.

```bash
conda --version
```

### Trinn 1 Opprett et virtuelt miljø

Bruk den medfølgende `.devcontainer/environment.yml` filen fra roten av repositoriet.

### Trinn 2  Fyll ut miljøfilen

Filen velger den nyeste Python 3.14-oppdateringen som er tilgjengelig i Condas `defaults`
kanal. Conda-pakker kan bli tilgjengelige senere enn en Python.org-utgivelse; bruk alternativ A
hvis du trenger Python 3.14.11-tolken med en gang.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Trinn 3 Opprett Conda-miljøet ditt

Kjør kommandoene nedenfor i kommandolinje-/terminalen

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se veiledningen for [Conda-miljøer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) hvis du får problemer.

## 2  Alternativ D – Klassisk Jupyter / Jupyter Lab (i nettleseren din)

> **Hvem passer dette for?**  
> Alle som liker det klassiske Jupyter-grensesnittet eller vil kjøre notatblokker uten VS Code.  

### Trinn 1  Sørg for at Jupyter er installert

Gå til terminalen for å starte Jupyter lokalt/og naviger til kursmappen på kommandolinjen. Kjør deretter:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Dette starter en Jupyter-instans, og nettadressen du bruker for å få tilgang til den, vises i kommandolinjevinduet.

Når du åpner nettadressen, skal du se kursoversikten og kunne navigere til hvilken som helst `*.ipynb` fil. For eksempel, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Legg til API-nøklene dine

Det er viktig å holde API-nøklene dine trygge og sikre når du bygger alle typer applikasjoner. Vi anbefaler at du ikke lagrer API-nøkler direkte i koden. Hvis du legger inn slike opplysninger i et offentlig repositorium, kan det føre til sikkerhetsproblemer og til og med uønskede kostnader dersom en ondsinnet aktør bruker dem.
Her er en trinnvis veiledning for hvordan du oppretter en `.env` fil for Python og legger til legitimasjonen din for Microsoft Foundry Models:

> **Merk:** Denne delen konfigurerer eksempler som bruker nøkkelbasert tilgang til [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) . Hvis ressursen din ikke tillater API-nøkler, skal du ikke aktivere nøkler bare for dette kurset: Bruk det [nøkkelløse oppsettet i leksjon 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) eller [leksjon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local trenger ingen skybasert nøkkel, men de første modell-/nedlastingene krever nettverkstilkobling, og det er ikke bekreftet hvor lenge forhåndsvisningsstøtten vil vare.

1. **Gå til prosjektmappen**: Åpne terminalen eller ledeteksten og gå til rotmappen for prosjektet der du vil opprette `.env` filen.

   ```bash
   cd path/to/your/project
   ```

2. **Opprett `.env` filen**: Bruk tekstredigeringsprogrammet du foretrekker, til å opprette en ny fil med navnet `.env`. Hvis du bruker kommandolinjen, kan du bruke `touch` (på Unix-baserte systemer) eller `echo` (på Windows):

   Unix-baserte systemer:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Rediger `.env` filen**: Åpne `.env` filen i et tekstredigeringsprogram (f.eks. VS Code, Notepad++ eller et annet redigeringsprogram). Legg til følgende linjer i filen, og erstatt plassholderne med endepunktet for Microsoft Foundry-prosjektet og API-nøkkelen din:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lagre filen**: Lagre endringene og lukk tekstredigeringsprogrammet.

5. **Installer `python-dotenv`**: Hvis du ikke allerede har gjort det, må du installere `python-dotenv` pakken for å laste inn miljøvariabler fra `.env` filen i Python-applikasjonen. Du kan installere den med `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Last inn miljøvariabler i Python-skriptet ditt**: Bruk `python-dotenv` pakken i Python-skriptet ditt for å laste inn miljøvariablene fra `.env` filen:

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

Det var det! Du har opprettet en `.env` fil, lagt til legitimasjonen din for Microsoft Foundry Models og lastet den inn i Python-applikasjonen.

🔐 Aldri legg inn .env i et commit – den er allerede i .gitignore.
Du finner fullstendige instruksjoner for leverandøren i [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Hva nå?

| Jeg vil …          | Gå til …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Begynn på leksjon 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Konfigurer en LLM-leverandør | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Møt andre som lærer | [Bli med i Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Feilsøking

| Symptom                                   | Løsning                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Legg Python til i PATH, eller åpne terminalen på nytt etter installasjonen            |
| `pip` kan ikke bygge hjul (Windows)       | `pip install --upgrade pip setuptools wheel` og prøv igjen.        |
| `ModuleNotFoundError: dotenv`             | Kjør `pip install -r requirements.txt` (env ble ikke installert).   |
| Docker-bygget mislykkes *Ikke mer diskplass*        | Docker Desktop ▸ *Innstillinger* ▸ *Ressurser* → øk diskstørrelsen. |
| VS Code ber stadig om å åpne på nytt         | Du kan ha begge alternativene aktive; velg enten (venv **eller** container)|
| OpenAI 401 / 429-feil                   | Kontroller `OPENAI_API_KEY` verdien / forespørselsgrensene.             |
| Conda finner ikke den forespurte Python-versjonen    | Sjekk hvilke versjoner som er tilgjengelige i den valgte kanalen, eller bruk alternativ A for Python.org-utgivelsen. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->