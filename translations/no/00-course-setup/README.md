# Kom i gang med dette kurset

Vi gleder oss veldig til at du skal begynne på dette kurset og se hva du blir inspirert til å bygge med generativ KI!

For å sikre at du lykkes, beskriver denne siden oppsettstrinnene, de tekniske kravene og hvor du kan få hjelp ved behov.

## Oppsettstrinn

For å begynne på dette kurset må du fullføre følgende trinn.

### 1. Lag en fork av dette repoet

[Fork hele dette repoet](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) til din egen GitHub-konto, slik at du kan endre kode og fullføre utfordringene. Du kan også [gi en stjerne til (🌟) dette repoet](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) for å finne det og relaterte repoer enklere.

### 2. Opprett et codespace

For å unngå avhengighetsproblemer når du kjører koden, anbefaler vi at du tar dette kurset i et [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

I fork-en din: **Kode -> Codespaces -> Ny på main**

![Dialogboks som viser knapper for å opprette et codespace](../../../translated_images/no/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Legg til en hemmelighet for OpenAI-eksempler

1. ⚙️ Tannhjulikon -> Kommandopalett-> Codespaces: Administrer brukerhemmelighet -> Legg til en ny hemmelighet.
2. Navn OPENAI_API_KEY, lim inn nøkkelen din, og klikk på Save.

For [leksjon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)hopper du over dette trinnet for API-nøkkelen. Python- og .NET-eksemplene bruker Microsoft Entra ID-pålogging med et Foundry-prosjekt. Følg leksjonens egne instruksjoner for avhengigheter og miljøoppsett, inkludert Python 3.12+ (3.14.11 anbefales) eller .NET 8 SDK eller nyere.

### 3. Hva nå?

| Jeg vil …          | Gå til …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Begynn på leksjon 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Jobb frakoblet        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Konfigurer en LLM-leverandør | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Møt andre kursdeltakere | [Bli med på Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Feilsøking


| Symptom                                   | Løsning                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Containerbygget står fast > 10 min            | **Codespaces ➜ «Bygg container på nytt”**                            |
| `python: command not found`               | Terminalen ble ikke koblet til; klikk på **+** ➜ *bash*                    |
| `401 Unauthorized` fra OpenAI            | Feil / utløpt `OPENAI_API_KEY`                                |
| VS Code viser «Dev container monteres …»   | Oppdater nettleserfanen – Codespaces mister noen ganger forbindelsen   |
| Notatbokkjernen mangler                   | Notatbokmeny ➜ **Kjerne ▸ Velg kjerne ▸ Python 3**           |

   Unix-baserte systemer:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Rediger `.env` filen**: Åpne `.env` filen i et tekstredigeringsprogram (f.eks. VS Code, Notepad++ eller et annet redigeringsprogram). Legg til følgende linjer i filen, og erstatt plassholderne med det faktiske endepunktet og nøkkelen for Microsoft Foundry Models (se [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) for å finne ut hvordan du skaffer disse):

   > **Merk:** Bruk [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for vertsbaserte modeller. [Leksjon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruker Microsoft Entra ID i stedet for modell-API-nøkler; følg oppsettinstruksjonene i selve leksjonen.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lagre filen**: Lagre endringene og lukk tekstredigeringsprogrammet.

5. **Installer `python-dotenv`**: Hvis du ikke allerede har gjort det, må du installere `python-dotenv` pakken for å laste inn miljøvariabler fra `.env` filen i Python-programmet ditt. Du kan installere den med `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Last inn miljøvariabler i Python-skriptet**: I Python-skriptet bruker du `python-dotenv` pakken til å laste inn miljøvariablene fra `.env` filen:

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

Det var det! Du har opprettet en `.env` fil, lagt til legitimasjonen din for Microsoft Foundry Models og lastet den inn i Python-programmet ditt.

## Slik kjører du lokalt på datamaskinen

For å kjøre Python-eksempler lokalt [installerer du Python 3.14.11](https://www.python.org/downloads/release/python-31411/) og følger [veiledningen for lokalt oppsett](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 er minimumskravet for kurset. Leksjon 17 har egne avhengigheter; .NET-alternativet krever .NET 8 SDK eller nyere.

Deretter må du klone repoet for å bruke det:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Når du har hentet alt, kan du komme i gang!

## Valgfrie trinn

### Installere Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) er et lettvektsinstallasjonsprogram for å installere [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python og noen pakker.
Conda er i seg selv en pakkebehandler som gjør det enkelt å sette opp og bytte mellom ulike Python- [**virtuelle miljøer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) og pakker. Den er også nyttig for å installere pakker som ikke er tilgjengelige via `pip`.

Du kan følge [installasjonsveiledningen for MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) for å sette det opp.

Når Miniconda er installert, må du klone [repoet](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (hvis du ikke allerede har gjort det)

Bruk den medfølgende `.devcontainer/environment.yml` filen. Den velger den nyeste Python
3.14-oppdateringen som er tilgjengelig i Condas `defaults` kanal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-utgivelser kan ligge etter Python.org. Følg
det opprinnelige Python-alternativet i [veiledningen for lokalt oppsett](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
For en leksjon med egen kravfil oppretter du et separat miljø og
installerer disse kravene i stedet for å blande SDK-stakker.

Når dette er gjort, kan du opprette Conda-miljøet ved å kjøre kommandoene nedenfor i/terminalen

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se [veiledningen for Conda-miljøer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) hvis du støter på problemer.

### Bruke Visual Studio Code med støtteutvidelsen for Python

Vi anbefaler at du bruker [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) -redigeringsprogrammet med [støtteutvidelsen for Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installert for dette kurset. Dette er imidlertid bare en anbefaling, ikke et absolutt krav

> **Merk**: Når du åpner kursrepoet i VS Code, får du muligheten til å sette opp prosjektet i en container. Dette skyldes [spesial `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) -katalogen i kursrepoet. Mer om dette senere.

> **Merk**: Når du kloner og åpner katalogen i VS Code, foreslår programmet automatisk at du installerer en støtteutvidelse for Python.

> **Merk**: Hvis VS Code foreslår at du åpner repoet på nytt i en container, avslår du dette for å bruke den lokalt installerte versjonen av Python.

### Bruke Jupyter i nettleseren

Du kan også jobbe med prosjektet ved hjelp av [Jupyter-miljøet](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkte i nettleseren. Både klassiske Jupyter og [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) gir et svært godt utviklingsmiljø med funksjoner som autofullføring, kodesyntaksutheving osv.

For å starte Jupyter lokalt åpner du terminalen/kommandolinjen, går til kurskatalogen og kjører:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Dette starter en Jupyter-instans, og URL-en du bruker for å få tilgang, vises i kommandolinjevinduet.

Når du åpner URL-en, skal du se kursoversikten og kunne gå til hvilken som helst `*.ipynb` fil. For eksempel `08-building-search-applications/python/oai-solution.ipynb`.

### Kjøre i en container

Et alternativ til å sette opp alt på datamaskinen eller i Codespace er å bruke en [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Den spesielle `.devcontainer` mappen i kursrepoet gjør det mulig for VS Code å sette opp prosjektet i en container. Utenfor Codespaces krever dette at Docker installeres, og det innebærer ærlig talt en del arbeid. Derfor anbefaler vi dette bare for dem som har erfaring med containere.

En av de beste måtene å holde API-nøklene dine sikre på når du bruker GitHub Codespaces, er å bruke Codespace-hemmeligheter. Følg [veiledningen for administrering av Codespaces-hemmeligheter](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) for å finne ut mer om dette.


## Leksjoner og tekniske krav

Kurset har «Lær»-leksjoner som forklarer konsepter innen generativ KI, og «Bygg»-leksjoner med praktiske kodeeksempler i både **Python** og **TypeScript** der det er mulig.

I kodeleksjonene bruker vi Azure OpenAI i Microsoft Foundry. Du trenger et Azure-abonnement og en API-nøkkel. Tilgang er åpen – ingen søknad er nødvendig – så du kan [opprette en Microsoft Foundry-ressurs og distribuere en modell](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) for å få endepunktet og nøkkelen din.

Hver kodeleksjon inneholder også en `README.md` fil der du kan se koden og resultatene uten å kjøre noe.

## Bruke Azure OpenAI-tjenesten for første gang

Hvis dette er første gang du bruker Azure OpenAI-tjenesten, følger du denne veiledningen for å [opprette og distribuere en Azure OpenAI-tjenesteressurs.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Bruke OpenAI API for første gang

Hvis dette er første gang du bruker OpenAI API, følger du veiledningen for hvordan du kan [opprette og bruke grensesnittet.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Møt andre kursdeltakere

Vi har opprettet kanaler på vår offisielle [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) der du kan møte andre kursdeltakere. Dette er en flott måte å knytte kontakter med likesinnede gründere, utviklere, studenter og alle som ønsker å bli bedre innen generativ KI.

[![Bli med i Discord-kanalen](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Prosjektteamet vil også være på denne Discord-serveren for å hjelpe kursdeltakerne.

## Bidra

Dette kurset er et initiativ med åpen kildekode. Hvis du ser forbedringsmuligheter eller problemer, kan du opprette en [pull-forespørsel](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) eller registrere et [GitHub-problem](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Prosjektteamet følger med på alle bidrag. Å bidra til åpen kildekode er en fantastisk måte å bygge karrieren din innen generativ KI på.

De fleste bidrag krever at du godtar en bidragsyterlisensavtale (CLA) som erklærer at du har rett til å gi oss, og faktisk gir oss, rettighetene til å bruke bidraget ditt. Du finner mer informasjon på [nettstedet for CLA, bidragsyterlisensavtalen](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Viktig: Når du oversetter tekst i dette repoet, må du passe på at du ikke bruker maskinoversettelse. Vi vil få fellesskapet til å kontrollere oversettelsene, så meld deg bare som oversetter for språk du behersker godt.

Når du sender inn en pull-forespørsel, avgjør en CLA-bot automatisk om du må levere en CLA, og merker pull-forespørselen deretter (f.eks. med en etikett eller kommentar). Følg instruksjonene fra boten. Du trenger bare å gjøre dette én gang på tvers av alle repoer som bruker CLA-en vår.

Dette prosjektet har tatt i bruk [Microsofts retningslinjer for åpen kildekode](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Les vanlige spørsmål om retningslinjene, eller kontakt [send e-post til opencode](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

## La oss komme i gang

Nå som du har fullført trinnene som kreves for å gjennomføre dette kurset, kan vi komme i gang med en [introduksjon til generativ KI og LLM-er.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->