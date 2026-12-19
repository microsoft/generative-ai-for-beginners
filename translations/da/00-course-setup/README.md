# Kom godt i gang med dette kursus

Vi glæder os rigtig meget til, at du starter på dette kursus og ser, hvad du bliver inspireret til at bygge med generativ AI!

For at sikre, at du får succes, beskriver denne side opsætningstrin, tekniske krav og hvor du kan få hjælp, hvis du får brug for det.

## Opsætningstrin

For at begynde på dette kursus skal du gennemføre følgende trin.

Vælg først, hvor din **model** skal køre. At køre Python på din bærbare computer betyder
ikke automatisk, at en lektion er offline: eksempler i skyen sender stadig forespørgsler til
den konfigurerede udbyder. Se [vejledningen om udbydere og livscyklus](./03-providers.md?WT.mc_id=academic-105485-koreyst)
før du vælger en model eller betaler for en implementering.

| Dit mål | Udgangspunkt |
| --- | --- |
| Brug Microsoft Foundry-cloudmodeller | Følg [vejledningen til opsætning af cloududbyder](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Hver model kræver en implementering, en tilladt godkendelsesmetode og et livscyklustjek. |
| Brug en Foundry-ressource, hvor API-nøgler er deaktiveret | Brug [det nøglefri Python-eksempel fra lektion 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) eller den separate opsætning til lektion 17. Andre eksempler, der bruger nøgler, kræver tilpasning; et CLI-login ændrer ikke i sig selv deres godkendelse. |
| Undersøg en downloadet model på din egen enhed | Følg [tekstdia­gnostikken for Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Det er et valgfrit forhåndstjek, ikke en erstatning for skylaboratorierne, der er godkendt til seks måneder. Kør det lokalt, uden for Codespaces. |

### 1. Fork dette repo

[Fork hele dette repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) til din egen GitHub-konto, så du kan ændre kode og gennemføre udfordringerne. Du kan også [give stjerne til (🌟) dette repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) så det og relaterede repoer er nemmere at finde.

### 2. Opret et codespace

For at undgå afhængighedsproblemer, når koden køres, anbefaler vi, at du gennemfører dette kursus i [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

I din fork: **Kode -> Codespaces -> Ny på main**

![Dialogboks med knapper til oprettelse af et codespace](../../../translated_images/da/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Tilføj en hemmelighed til OpenAI-eksempler

1. ⚙️ Tandhjulsikon -> Kommandopaletten -> Codespaces: Administrer brugerhemmelighed -> Tilføj en ny hemmelighed.
2. Navn OPENAI_API_KEY, indsæt din nøgle, og klik på Gem.

For [lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), spring dette trin med API-nøgle over. Python- og .NET-eksemplerne bruger Microsoft Entra ID-login med et Foundry-projekt. Følg lektionens egen opsætning af afhængigheder og miljø, herunder Python 3.12+ (3.14.11 anbefales) eller .NET 8 SDK eller nyere.

### 3. Hvad nu?

| Jeg vil…          | Gå til…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Begynd på lektion 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Arbejd offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Konfigurer en LLM-udbyder | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Mød andre kursister | [Bliv medlem af vores Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Fejlfinding


| Symptom                                   | Løsning                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Containerbygning sidder fast > 10 min.            | **Codespaces ➜ “Genopbyg container”**                            |
| `python: command not found`               | Terminalen blev ikke tilsluttet; klik på **+** ➜ *bash*                    |
| `401 Unauthorized` fra OpenAI            | Forkert / udløbet `OPENAI_API_KEY`                                |
| VS Code viser “Dev container monteres…”   | Opdater browserfanen – Codespaces mister nogle gange forbindelsen   |
| Notebook-kerne mangler                   | Notebook-menu ➜ **Kerne ▸ Vælg kerne ▸ Python 3**           |

   Unix-baserede systemer:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Rediger `.env` filen**: Åbn `.env` filen i et tekstredigeringsprogram (f.eks. VS Code, Notepad++ eller et hvilket som helst andet redigeringsprogram). Føj følgende linjer til filen, og erstat pladsholderne med dit faktiske Microsoft Foundry Models-slutpunkt og din nøgle (se [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) for at få oplysninger om, hvordan du henter disse):

   > **Bemærk:** Brug [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) til hostede modeller. [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruger Microsoft Entra ID i stedet for model-API-nøgler; følg opsætningen i selve lektionen.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Gem filen**: Gem ændringerne, og luk tekstredigeringsprogrammet.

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

Sådan! har du oprettet en `.env` fil, tilføjet dine Microsoft Foundry Models-legitimationsoplysninger og indlæst dem i din Python-applikation.

## Sådan kører du lokalt på din computer

Hvis du vil køre Python-eksempler lokalt, skal du [installere Python 3.14.11](https://www.python.org/downloads/release/python-31411/) og følge [vejledningen til lokal opsætning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 er minimumskravet for kurset. Lektion 17 har sine egne afhængigheder; .NET-alternativet kræver .NET 8 SDK eller nyere.

For derefter at bruge repoet skal du klone det:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Når du har hentet det hele, kan du gå i gang!

## Valgfrie trin

### Installation af Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) er et letvægtsinstallationsprogram til installation af [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python samt nogle få pakker.
Conda er en pakkehåndtering, der gør det nemt at konfigurere og skifte mellem forskellige Python [**virtuelle miljøer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) og pakker. Det er også nyttigt til at installere pakker, der ikke er tilgængelige via `pip`.

Du kan følge [installationsvejledningen til MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) for at konfigurere det.

Når Miniconda er installeret, skal du klone [repoet](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (hvis du ikke allerede har gjort det)

Brug den medfølgende `.devcontainer/environment.yml` fil. Den vælger den nyeste Python
3.14-patchversion, der er tilgængelig i Condas `defaults` kanal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-udgivelser kan være forsinkede i forhold til Python.org. Hvis du vil bruge præcis Python 3.14.11-udgivelsen,
skal du følge den indbyggede Python-mulighed i [vejledningen til lokal opsætning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Hvis en lektion har sin egen kravfil, skal du oprette et separat miljø og
installere disse krav i stedet for at blande SDK-stakke.

Når det er gjort, kan du oprette dit Conda-miljø ved at køre kommandoerne nedenfor i din kommandolinje/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se [vejledningen til Conda-miljøer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) hvis du støder på problemer.

### Brug af Visual Studio Code med Python-supportudvidelsen

Vi anbefaler at bruge [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editoren med [Python-supportudvidelsen](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installeret til dette kursus. Det er dog kun en anbefaling og ikke et ufravigeligt krav

> **Bemærk**: Når du åbner kursusrepoet i VS Code, har du mulighed for at konfigurere projektet i en container. Det skyldes den [særlige `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) mappe i kursusrepoet. Mere om det senere.

> **Bemærk**: Når du kloner og åbner mappen i VS Code, vil programmet automatisk foreslå, at du installerer en Python-supportudvidelse.

> **Bemærk**: Hvis VS Code foreslår, at du genåbner repoet i en container, skal du afslå forslaget, så du kan bruge den lokalt installerede version af Python.

### Brug af Jupyter i browseren

Du kan også arbejde på projektet i [Jupyter-miljøet](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkte i din browser. Både klassisk Jupyter og [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) giver et behageligt udviklingsmiljø med funktioner som autofuldførelse, kodefremhævning osv.

Hvis du vil starte Jupyter lokalt, skal du gå til terminalen/på kommandolinjen, navigere til kursuskataloget og køre:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Dette starter en Jupyter-instans, og URL-adressen, du skal bruge for at få adgang til den, vises i kommandolinjevinduet.

Når du åbner URL-adressen, bør du se kursusoversigten og kunne navigere til en vilkårlig `*.ipynb` fil. For eksempel `08-building-search-applications/python/oai-solution.ipynb`.

### Kørsel i en container

Et alternativ til at konfigurere alt på din computer eller i Codespace er at bruge en [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Den særlige `.devcontainer` mappe i kursusrepoet gør det muligt for VS Code at konfigurere projektet i en container. Uden for Codespaces kræver dette, at Docker installeres, og helt ærligt kræver det en del arbejde, så vi anbefaler kun denne løsning til dem, der har erfaring med containere.

En af de bedste måder at holde dine API-nøgler sikre på, når du bruger GitHub Codespaces, er at bruge Codespace Secrets. Følg [vejledningen til håndtering af Codespaces-hemmeligheder](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) for at få mere at vide.


## Lektioner og tekniske krav

Kurset indeholder lektioner af typen "Learn", der forklarer begreber inden for generativ AI, og lektioner af typen "Build" med praktiske kodeeksempler i både **Python** og **TypeScript** hvor det er muligt.

Mange kodelektioner bruger Azure OpenAI i Microsoft Foundry. Du skal have et Azure
abonnement, en kvalificeret modelimplementering og den godkendelsesmetode, som eksemplet understøtter
for det pågældende eksempel. Modeladgang, region, kvote og livscyklus varierer. Følg
[vejledningen til udbyderopsætning](./03-providers.md?WT.mc_id=academic-105485-koreyst) i stedet for
at gå ud fra, at alle ressourcer tillader API-nøgler, eller at alle modeller i kataloget kan implementeres.

Hver kodelektion indeholder også en `README.md` fil, hvor du kan se koden og resultaterne uden at køre noget.

## Brug af Azure OpenAI Service for første gang

Hvis det er første gang, du arbejder med Azure OpenAI-tjenesten, skal du følge denne vejledning til [oprettelse og implementering af en Azure OpenAI Service-ressource.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Brug af OpenAI API for første gang

Hvis det er første gang, du arbejder med OpenAI API, skal du følge vejledningen til [oprettelse og brug af interfacet.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Mød andre kursister

Vi har oprettet kanaler på vores officielle [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) hvor du kan møde andre kursister. Det er en god måde at skabe netværk med ligesindede iværksættere, udviklere, studerende og alle, der gerne vil blive bedre til generativ AI.

[![Bliv medlem af Discord-kanalen](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projektteamet vil også være på denne Discord-server for at hjælpe kursister.

## Bidrag

Dette kursus er et open source-initiativ. Hvis du finder områder, der kan forbedres, eller problemer, bedes du oprette en [pull-anmodning](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) eller oprette en [GitHub-issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektteamet følger alle bidrag. At bidrage til open source er en fantastisk måde at opbygge din karriere inden for generativ AI på.

De fleste bidrag kræver, at du accepterer en Contributor License Agreement (CLA) hvor du erklærer, at du har ret til at give os rettighederne til at bruge dit bidrag, og at du faktisk giver os disse rettigheder. Du kan finde flere oplysninger på [webstedet for CLA (Contributor License Agreement)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Vigtigt: Når du oversætter tekst i dette repo, må du ikke bruge maskinoversættelse. Vi får fællesskabet til at kontrollere oversættelser, så meld dig kun til at oversætte til sprog, du behersker.

Når du indsender en pull-anmodning, afgør en CLA-bot automatisk, om du skal indsende en CLA, og markerer PR'en i overensstemmelse hermed (f.eks. med en etiket eller kommentar). Følg blot instruktionerne fra botten. Du skal kun gøre dette én gang på tværs af alle repoer, der bruger vores CLA.

Dette projekt har indført [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Du kan få flere oplysninger ved at læse ofte stillede spørgsmål om adfærdskodeksen eller kontakte [Send en e-mail til opencode](mailto:opencode@microsoft.com) hvis du har flere spørgsmål eller kommentarer.

## Lad os komme i gang

Nu hvor du har gennemført de nødvendige trin for at fuldføre dette kursus, lad os komme i gang med at få en [introduktion til generativ AI og LLM'er](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->