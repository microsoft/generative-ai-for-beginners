# Kom godt i gang med kurset

Vi glæder os meget til, at du skal begynde på dette kursus og se, hvad du får inspiration til at bygge med generativ AI!

For at sikre, at du får succes, beskriver denne side opsætningstrin, tekniske krav og hvor du kan få hjælp, hvis du får brug for det.

## Opsætningstrin

For at begynde på dette kursus skal du gennemføre følgende trin.

### 1. Opret en fork af dette repo

[Opret en fork af hele dette repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) til din egen GitHub-konto, så du kan ændre kode og gennemføre udfordringerne. Du kan også [stjernemarkere (🌟) dette repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) så det og relaterede repoer er nemmere at finde.

### 2. Opret et codespace

For at undgå afhængighedsproblemer, når du kører koden, anbefaler vi, at du tager dette kursus i et [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

I din fork: **Code –> Codespaces –> New on main**

![Dialogboks, der viser knapper til oprettelse af et codespace](../../../translated_images/da/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Tilføj en hemmelighed til OpenAI-eksempler

1. ⚙️ Tandhjulsikon –> Kommandopaletten –> Codespaces: Administrer brugerhemmelighed –> Tilføj en ny hemmelighed.
2. Navn OPENAI_API_KEY, indsæt din nøgle, og vælg Gem.

For [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), skal du springe dette trin med API-nøglen over. Python- og .NET-eksemplerne bruger Microsoft Entra ID-logon med et Foundry-projekt. Følg lektionens egen opsætning af afhængigheder og miljø, herunder Python 3.12 eller nyere (3.14.11 anbefales) eller .NET 8 SDK eller nyere.

### 3. Hvad er det næste?

| Jeg vil gerne…          | Gå til…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Begynd på lektion 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Arbejd offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Konfigurer en LLM-udbyder | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Mød andre kursister | [Deltag i vores Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Fejlfinding


| Symptom                                   | Løsning                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Containerbygning sidder fast > 10 min.            | **Codespaces ➜ »Genopbyg container”**                            |
| `python: command not found`               | Terminalen blev ikke tilsluttet; klik på **+** ➜ *bash*                    |
| `401 Unauthorized` fra OpenAI            | Forkert / udløbet `OPENAI_API_KEY`                                |
| VS Code viser »Dev container monteres…«   | Opdater browserfanen – Codespaces mister nogle gange forbindelsen   |
| Notebook-kerne mangler                   | Notebook-menu ➜ **Kerne ▸ Vælg kerne ▸ Python 3**           |

   Unix-baserede systemer:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Rediger `.env` filen**: Åbn `.env` filen i en teksteditor (f.eks. VS Code, Notepad++ eller en anden editor). Føj følgende linjer til filen, og erstat pladsholderne med dit faktiske Microsoft Foundry Models-slutpunkt og din nøgle (se [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) for at finde dem):

   > **Bemærk:** Brug [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) til hostede modeller. [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruger Microsoft Entra ID i stedet for model-API-nøgler; følg opsætningen i selve lektionen.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Gem filen**: Gem ændringerne, og luk teksteditoren.

5. **Installer `python-dotenv`**: Hvis du ikke allerede har gjort det, skal du installere `python-dotenv` pakken for at indlæse miljøvariabler fra `.env` filen i din Python-applikation. Du kan installere den ved hjælp af `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Indlæs miljøvariabler i dit Python-script**: Brug i dit Python-script `python-dotenv` pakken til at indlæse miljøvariablerne fra `.env` filen:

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

Det var det! Du har oprettet en `.env` fil, tilføjet dine Microsoft Foundry Models-legitimationsoplysninger og indlæst dem i din Python-applikation.

## Sådan kører du lokalt på din computer

Hvis du vil køre Python-eksempler lokalt, [skal du installere Python 3.14.11](https://www.python.org/downloads/release/python-31411/) og følge [vejledningen til lokal opsætning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 er minimumskravet til kurset. Lektion 17 har sine egne afhængigheder; .NET-alternativet kræver .NET 8 SDK eller nyere.

Derefter skal du klone repoet for at bruge det:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Når du har hentet alle filerne, kan du gå i gang!

## Valgfrie trin

### Installation af Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) er et letvægtsinstallationsprogram til installation af [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python samt nogle få pakker.
Conda er en pakkehåndtering, der gør det nemt at konfigurere og skifte mellem forskellige Python- [**virtuelle miljøer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) og pakker. Den er også nyttig til installation af pakker, der ikke er tilgængelige via `pip`.

Du kan følge [installationsvejledningen til Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) for at konfigurere det.

Når Miniconda er installeret, skal du klone [repoet](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (hvis du ikke allerede har gjort det)

Brug den medfølgende `.devcontainer/environment.yml` fil. Den vælger den nyeste Python-version
3.14-patchversion, der er tilgængelig i Condas `defaults` kanal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-udgivelser kan være forsinket i forhold til Python.org. Hvis du vil bruge præcis Python 3.14.11,
skal du følge den oprindelige Python-vejledning i [vejledningen til lokal opsætning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Hvis en lektion har sin egen kravfil, skal du oprette et separat miljø og
installere disse krav i stedet for at blande SDK-stakke.

Når dette er gjort, kan du oprette dit Conda-miljø ved at køre kommandoerne nedenfor i din/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se [vejledningen til Conda-miljøer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) hvis du støder på problemer.

### Brug af Visual Studio Code med Python-supportudvidelsen

Vi anbefaler, at du bruger [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editoren med [Python-supportudvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installeret til dette kursus. Det er dog kun en anbefaling og ikke et fast krav

> **Bemærk**: Når du åbner kursusrepoet i VS Code, får du mulighed for at konfigurere projektet i en container. Det skyldes [den særlige `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) mappe i kursusrepoet. Mere om dette senere.

> **Bemærk**: Når du kloner og åbner mappen i VS Code, foreslår programmet automatisk, at du installerer en Python-supportudvidelse.

> **Bemærk**: Hvis VS Code foreslår, at du åbner repoet igen i en container, skal du afslå forslaget for at bruge den lokalt installerede version af Python.

### Brug af Jupyter i browseren

Du kan også arbejde på projektet ved hjælp af [Jupyter-miljøet](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkte i browseren. Både klassisk Jupyter og [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) giver et behageligt udviklingsmiljø med funktioner som autofuldførelse, kodefremhævning osv.

Hvis du vil starte Jupyter lokalt, skal du åbne terminalen/gå til kursusmappen på kommandolinjen, og køre:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Dette starter en Jupyter-instans, og URL-adressen, du skal bruge for at få adgang til den, vises i kommandolinjevinduet.

Når du åbner URL-adressen, bør du se kursusoversigten og kunne navigere til en hvilken som helst `*.ipynb` fil. For eksempel, `08-building-search-applications/python/oai-solution.ipynb`.

### Kørsel i en container

Et alternativ til at konfigurere alt på din computer eller i et Codespace er at bruge en [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Den særlige `.devcontainer` mappe i kursusrepoet gør det muligt for VS Code at konfigurere projektet i en container. Uden for Codespaces kræver det, at Docker er installeret, og det indebærer helt ærligt en del arbejde, så vi anbefaler kun denne løsning til dem, der har erfaring med at arbejde med containere.

En af de bedste måder at beskytte dine API-nøgler på, når du bruger GitHub Codespaces, er at bruge Codespace Secrets. Følg [vejledningen til administration af Codespaces-hemmeligheder](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) for at få mere at vide.


## Lektioner og tekniske krav

Kurset indeholder »Learn«-lektioner, der forklarer begreber inden for generativ AI, og »Build«-lektioner med praktiske kodeeksempler i både **Python** og **TypeScript** hvor det er muligt.

I kodelektionerne bruger vi Azure OpenAI i Microsoft Foundry. Du skal bruge et Azure-abonnement og en API-nøgle. Adgangen er åben – du behøver ikke at ansøge – så du kan [oprette en Microsoft Foundry-ressource og udrulle en model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) for at få dit slutpunkt og din nøgle.

Hver kodelektion indeholder også en `README.md` fil, hvor du kan se koden og resultaterne uden at køre noget.

## Brug af Azure OpenAI-tjenesten for første gang

Hvis det er første gang, du arbejder med Azure OpenAI-tjenesten, skal du følge denne vejledning til, hvordan du [opretter og udruller en Azure OpenAI-tjenesteressource.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Brug af OpenAI API for første gang

Hvis det er første gang, du arbejder med OpenAI API, skal du følge vejledningen til, hvordan du [opretter og bruger grænsefladen.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Mød andre kursister

Vi har oprettet kanaler på vores officielle [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) hvor du kan møde andre kursister. Det er en god måde at skabe netværk med ligesindede iværksættere, udviklere, studerende og alle, der ønsker at blive bedre til generativ AI.

[![Deltag i Discord-kanalen](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projektteamet vil også være på denne Discord-server for at hjælpe kursister.

## Bidrag

Dette kursus er et open source-initiativ. Hvis du opdager områder, der kan forbedres, eller problemer, bedes du oprette en [pull-anmodning](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) eller oprette et [GitHub-issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektteamet vil følge alle bidrag. At bidrage til open source er en fantastisk måde at opbygge din karriere inden for generativ AI.

De fleste bidrag kræver, at du accepterer en Contributor License Agreement (CLA) hvor du erklærer, at du har ret til og rent faktisk giver os rettighederne til at bruge dit bidrag. Du kan finde flere oplysninger på [webstedet for CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Vigtigt: Når du oversætter tekst i dette repo, må du ikke bruge maskinoversættelse. Vi kontrollerer oversættelser gennem fællesskabet, så meld dig kun til at oversætte til sprog, du behersker.

Når du indsender en pull-anmodning, afgør en CLA-bot automatisk, om du skal indsende en CLA, og markerer pull-anmodningen i overensstemmelse hermed (f.eks. med en etiket eller kommentar). Følg blot instruktionerne fra botten. Du skal kun gøre dette én gang på tværs af alle repoer, der bruger vores CLA.

Dette projekt har indført [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Du kan få flere oplysninger ved at læse ofte stillede spørgsmål om adfærdskodeksen eller kontakte [E-mail opencode](mailto:opencode@microsoft.com) hvis du har yderligere spørgsmål eller kommentarer.

## Lad os komme i gang

Nu hvor du har gennemført de nødvendige trin for at gennemføre dette kursus, kan vi gå i gang med en [introduktion til generativ AI og LLM'er](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->