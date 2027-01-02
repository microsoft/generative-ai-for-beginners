# Kom i gang med dette kurset

Vi gleder oss veldig til at du skal starte på dette kurset og se hva du blir inspirert til å bygge med generativ KI!

For å sikre at du lykkes, beskriver denne siden oppsettstrinn, tekniske krav og hvor du kan få hjelp ved behov.

## Oppsettstrinn

For å begynne på dette kurset må du fullføre følgende trinn.

Velg først hvor **modellen** skal kjøre. Det at du kjører Python på den bærbare datamaskinen din, gjør ikke
automatisk en leksjon frakoblet: skyeksempler sender fortsatt forespørsler til
den konfigurerte leverandøren. Se gjennom [veiledningen for leverandører og livssyklus](./03-providers.md?WT.mc_id=academic-105485-koreyst)
før du velger en modell eller betaler for en distribusjon.

| Målet ditt | Utgangspunkt |
| --- | --- |
| Bruk Microsoft Foundry-skymodeller | Følg [oppsettet for skyleverandøren](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Hver modell trenger en distribusjon, en tillatt autentiseringsmetode og en livssykluskontroll. |
| Bruk en Foundry-ressurs der API-nøkler er deaktivert | Bruk [den nøkkelfrie Python-eksempelkoden for Lesson 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) eller det egne oppsettet for Lesson 17. Andre eksempler som bruker nøkler, må tilpasses; en CLI-pålogging endrer ikke autentiseringen deres. |
| Undersøk en nedlastet modell på din egen enhet | Følg [Foundry Local-tekstd diagnostikken](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Dette er en valgfri forhåndskontroll, ikke en godkjent erstatning for skylabene i seks måneder. Kjør den lokalt, utenfor Codespaces. |

### 1. Opprett en fork av dette repositoriet

[Opprett en fork av hele dette repositoriet](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) til din egen GitHub-konto, slik at du kan endre kode og fullføre utfordringene. Du kan også [stjerne (🌟) dette repositoriet](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) for enklere å finne det og relaterte repositorier.

### 2. Opprett et codespace

For å unngå avhengighetsproblemer når du kjører koden, anbefaler vi at du kjører dette kurset i et [GitHub Codespaces-miljø](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

I forken din: **Kode –> Codespaces –> Nytt på main**

![Dialogboks som viser knapper for å opprette et codespace](../../../translated_images/no/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Legg til en hemmelighet for OpenAI-eksempler

1. ⚙️ Tannhjulikon –> Kommandopalett –> Codespaces: Administrer brukerhemmelighet –> Legg til en ny hemmelighet.
2. Navn OPENAI_API_KEY, lim inn nøkkelen din og klikk på Lagre.

For [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), hopp over dette trinnet for API-nøkkel. Python- og .NET-eksemplene bruker Microsoft Entra ID-pålogging med et Foundry-prosjekt. Følg leksjonens egne instruksjoner for avhengigheter og miljøoppsett, inkludert Python 3.12 eller nyere (3.14.11 anbefales) eller .NET 8 SDK eller nyere.

### 3. Hva nå?

| Jeg vil …          | Gå til …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Starte Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Jobbe frakoblet        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Konfigurere en LLM-leverandør | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Møte andre deltakere | [Bli med på Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Feilsøking


| Symptom                                   | Løsning                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Containerbyggingen står fast > 10 min            | **Codespaces ➜ «Bygg container på nytt»”**                            |
| `python: command not found`               | Terminalen ble ikke koblet til; klikk på **+** ➜ *bash*                    |
| `401 Unauthorized` fra OpenAI            | Feil / utløpt `OPENAI_API_KEY`                                |
| VS Code viser «Dev container monteres …»   | Oppdater nettleserfanen – Codespaces mister noen ganger tilkoblingen   |
| Notatbokkjernen mangler                   | Notatbokmeny ➜ **Kjerne ▸ Velg kjerne ▸ Python 3**           |

   Unix-baserte systemer:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Rediger `.env` filen**: Åpne `.env` filen i et tekstredigeringsprogram (f.eks. VS Code, Notepad++ eller et annet redigeringsprogram). Legg til følgende linjer i filen, og erstatt plassholderne med det faktiske endepunktet og nøkkelen for Microsoft Foundry Models (se [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) hvordan du får tak i disse):

   > **Merk:** Bruk [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) for vertsbaserte modeller. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) bruker Microsoft Entra ID i stedet for modell-API-nøkler; følg oppsettinstruksjonene i leksjonen.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lagre filen**: Lagre endringene og lukk tekstredigeringsprogrammet.

5. **Installer `python-dotenv`**: Hvis du ikke allerede har gjort det, må du installere `python-dotenv` pakken for å laste inn miljøvariabler fra `.env` filen i Python-programmet ditt. Du kan installere den med `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Last inn miljøvariabler i Python-skriptet**: Bruk `python-dotenv` pakken i Python-skriptet for å laste inn miljøvariablene fra `.env` filen:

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

Det var det! Du har opprettet `.env` filen, lagt til legitimasjonen din for Microsoft Foundry Models og lastet den inn i Python-programmet ditt.

## Slik kjører du lokalt på datamaskinen

Hvis du vil kjøre Python-eksempler lokalt, [installer Python 3.14.11](https://www.python.org/downloads/release/python-31411/) og følg [veiledningen for lokalt oppsett](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 er minimumskravet for kurset. Lesson 17 har egne avhengigheter; .NET-alternativet krever .NET 8 SDK eller nyere.

For å bruke repositoriet må du deretter klone det:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Når du har hentet alt, kan du begynne!

## Valgfrie trinn

### Installere Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) er et lettvekts installasjonsprogram for [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python og noen pakker.
Conda er en pakkebehandler som gjør det enkelt å sette opp og bytte mellom ulike Python- [**virtuelle miljøer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) og pakker. Det er også nyttig for å installere pakker som ikke er tilgjengelige via `pip`.

Du kan følge [installasjonsveiledningen for MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) for å sette det opp.

Når Miniconda er installert, må du klone [repositoriet](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (hvis du ikke allerede har gjort det)

Bruk den medfølgende `.devcontainer/environment.yml` filen. Den velger den nyeste Python-versjonen
3.14-oppdateringen som er tilgjengelig i Condas `defaults` kanal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-utgivelser kan komme senere enn Python.org-utgivelser. Hvis du vil bruke nøyaktig Python 3.14.11,
følger du det opprinnelige Python-alternativet i [veiledningen for lokalt oppsett](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Hvis en leksjon har sin egen kravfil, oppretter du et separat miljø og
installerer disse kravene i stedet for å blande SDK-stakker.

Når dette er gjort, kan du opprette Conda-miljøet ved å kjøre kommandoene nedenfor i kommandolinje-/terminalen

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se [veiledningen for Conda-miljøer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) hvis du støter på problemer.

### Bruke Visual Studio Code med utvidelsen for Python-støtte

Vi anbefaler at du bruker [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) redigeringsprogrammet med [utvidelsen for Python-støtte](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installert for dette kurset. Dette er likevel bare en anbefaling, ikke et absolutt krav

> **Merk**: Når du åpner kursrepositoriet i VS Code, kan du velge å sette opp prosjektet i en container. Dette skyldes [den spesielle `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) mappen i kursrepositoriet. Mer om dette senere.

> **Merk**: Når du kloner og åpner mappen i VS Code, foreslår programmet automatisk at du installerer en utvidelse for Python-støtte.

> **Merk**: Hvis VS Code foreslår at du åpner repositoriet på nytt i en container, avslår du forespørselen for å bruke den lokalt installerte versjonen av Python.

### Bruke Jupyter i nettleseren

Du kan også jobbe med prosjektet ved hjelp av [Jupyter-miljøet](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkte i nettleseren. Både klassisk Jupyter og [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) gir et svært godt utviklingsmiljø med funksjoner som autofullføring, kodesyntaksutheving osv.

Hvis du vil starte Jupyter lokalt, åpner du terminalen/og går til kursmappen fra kommandolinjen før du kjører:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Dette starter en Jupyter-forekomst, og URL-en du skal bruke for å få tilgang, vises i kommandolinjevinduet.

Når du åpner URL-en, skal du se kursoversikten og kunne gå til hvilken som helst `*.ipynb` fil. For eksempel, `08-building-search-applications/python/oai-solution.ipynb`.

### Kjøre i en container

Et alternativ til å sette opp alt på datamaskinen eller i Codespace er å bruke en [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Den spesielle `.devcontainer` mappen i kursrepositoriet gjør det mulig for VS Code å sette opp prosjektet i en container. Utenfor Codespaces må du installere Docker, og det krever ganske mye arbeid. Derfor anbefaler vi bare dette hvis du har erfaring med containere.

En av de beste måtene å holde API-nøklene dine sikre på når du bruker GitHub Codespaces, er å benytte Codespace Secrets. Følg [veiledningen for administrasjon av Codespaces-hemmeligheter](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) for å lese mer om dette.


## Leksjoner og tekniske krav

Kurset inneholder «Lær»-leksjoner som forklarer konsepter innen generativ KI, og «Bygg»-leksjoner med praktiske kodeeksempler i både **Python** og **TypeScript** der det er mulig.

Mange kodeleksjoner bruker Azure OpenAI i Microsoft Foundry. Du trenger et Azure-
abonnement, en kvalifisert modelldistribusjon og autentiseringsmetoden som støttes
av det aktuelle eksempelet. Modelltilgang, region, kvote og livssyklus varierer. Følg
[oppsettet for leverandøren](./03-providers.md?WT.mc_id=academic-105485-koreyst) i stedet for
å anta at alle ressurser tillater API-nøkler, eller at alle modeller i katalogen kan distribueres.

Hver kodeleksjon inneholder også en `README.md` fil der du kan se koden og resultatene uten å kjøre noe.

## Bruke Azure OpenAI-tjenesten for første gang

Hvis dette er første gang du bruker Azure OpenAI-tjenesten, følger du denne veiledningen for å [opprette og distribuere en Azure OpenAI-tjenesteressurs.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Bruke OpenAI API-et for første gang

Hvis dette er første gang du bruker OpenAI API-et, følger du veiledningen for hvordan du kan [opprette og bruke grensesnittet.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Møt andre deltakere

Vi har opprettet kanaler på vår offisielle [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) der du kan møte andre deltakere. Dette er en flott måte å knytte kontakter med gründere, utviklere, studenter og andre som ønsker å bli bedre innen generativ KI.

[![Bli med i Discord-kanalen](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Prosjektteamet er også på denne Discord-serveren for å hjelpe deltakerne.

## Bidra

Dette kurset er et åpen kildekode-initiativ. Hvis du ser forbedringsmuligheter eller problemer, kan du opprette en [pull-forespørsel](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) eller registrere et [GitHub-problem](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Prosjektteamet følger opp alle bidrag. Å bidra til åpen kildekode er en fantastisk måte å bygge karrieren din innen generativ KI på.

De fleste bidrag krever at du godtar en Contributor License Agreement (CLA) der du erklærer at du har rett til å gi oss, og faktisk gir oss, rettighetene til å bruke bidraget ditt. Du finner mer informasjon på [nettstedet for CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Viktig: Når du oversetter tekst i dette repositoriet, må du ikke bruke maskinoversettelse. Vi vil kontrollere oversettelsene gjennom fellesskapet, så meld deg bare frivillig til å oversette til språk du behersker.

Når du sender inn en pull-forespørsel, avgjør en CLA-bot automatisk om du må levere en CLA, og merker pull-forespørselen deretter (f.eks. med etikett eller kommentar). Følg instruksjonene fra boten. Du trenger bare å gjøre dette én gang på tvers av alle repositorier som bruker CLA-en vår.

Dette prosjektet har tatt i bruk [Microsofts retningslinjer for åpen kildekode](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Hvis du vil vite mer, kan du lese vanlige spørsmål om retningslinjene eller kontakte [send e-post til opencode](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

## La oss komme i gang

Nå som du har fullført trinnene som trengs for å fullføre dette kurset, la oss komme i gang med å få en [introduksjon til generativ KI og LLM-er](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->