# Aan de slag met deze cursus

We vinden het geweldig dat je aan deze cursus begint en zien graag wat je geïnspireerd raakt om met generatieve AI te bouwen!

Om je succes te verzekeren, vind je op deze pagina de stappen voor de installatie, de technische vereisten en waar je hulp kunt krijgen als dat nodig is.

## Installatiestappen

Om met deze cursus te beginnen, moet je de volgende stappen uitvoeren.

Kies eerst waar je **model** gaat draaien. Python uitvoeren op je laptop betekent niet
automatisch dat een les offline werkt: cloudvoorbeelden versturen nog steeds verzoeken naar
de ingestelde provider. Raadpleeg de [handleiding voor providers en levenscycli](./03-providers.md?WT.mc_id=academic-105485-koreyst)
voordat je een model kiest of betaalt voor een implementatie.

| Je doel | Beginpunt |
| --- | --- |
| Microsoft Foundry-cloudmodellen gebruiken | Volg de [installatie van de cloudprovider](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Voor elk model zijn een implementatie, een toegestane verificatiemethode en een controle van de levenscyclus nodig. |
| Een Foundry-resource gebruiken waarvoor API-sleutels zijn uitgeschakeld | Gebruik het [sleutelloze Python-voorbeeld van les 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) of de eigen installatie van les 17. Andere voorbeelden die API-sleutels gebruiken, moeten worden aangepast; alleen aanmelden via de CLI verandert de verificatiemethode niet. |
| Een gedownload model op je eigen apparaat inspecteren | Volg de [tekstd diagnose van Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Dit is een optionele voorbeeldcontrole, geen vervanging voor de cloudlabs die gedurende zes maanden zijn goedgekeurd. Voer deze lokaal uit, buiten Codespaces. |

### 1. Fork deze repository

[Fork de volledige repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) naar je eigen GitHub-account om code te kunnen wijzigen en de uitdagingen te voltooien. Je kunt ook [deze repository een ster geven (🌟) aan deze repository](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) zodat je deze en verwante repositories gemakkelijker terugvindt.

### 2. Een codespace maken

Om afhankelijkheidsproblemen bij het uitvoeren van de code te voorkomen, raden we aan deze cursus uit te voeren in een [GitHub Codespace](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

In je fork: **Code -> Codespaces -> New on main**

![Dialoogvenster met knoppen om een codespace te maken](../../../translated_images/nl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Een geheim toevoegen voor OpenAI-voorbeelden

1. ⚙️ Tandwielpictogram -> Opdrachtpalet-> Codespaces : gebruikersgeheim beheren -> Een nieuw geheim toevoegen.
2. Naam OPENAI_API_KEY, plak je sleutel en klik op Save.

Voor [les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), sla deze stap voor de API-sleutel over. De Python- en .NET-voorbeelden gebruiken Microsoft Entra ID om je aan te melden bij een Foundry-project. Volg de eigen installatie-instructies van de les voor afhankelijkheden en de omgeving, waaronder Python 3.12+ (3.14.11 aanbevolen) of de .NET 8 SDK of hoger.

### 3. Wat nu?

| Ik wil…          | Ga naar…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Begin met les 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Offline werken        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Een LLM-provider instellen | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Andere cursisten ontmoeten | [Word lid van onze Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Probleemoplossing


| Symptoom                                   | Oplossing                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Containerbuild blijft hangen > 10 min            | **Codespaces ➜ “Container opnieuw bouwen”**                            |
| `python: command not found`               | De terminal is niet gekoppeld; klik op **+** ➜ *bash*                    |
| `401 Unauthorized` van OpenAI            | Verkeerd / verlopen `OPENAI_API_KEY`                                |
| In VS Code wordt “Dev-container wordt gekoppeld…” weergegeven   | Vernieuw het browsertabblad—Codespaces verliest soms de verbinding   |
| Notebookkernel ontbreekt                   | Notebookmenu ➜ **Kernel ▸ Kernel selecteren ▸ Python 3**           |

   Unix-systemen:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bewerk het `.env` bestand**: Open het `.env` bestand in een teksteditor (bijvoorbeeld VS Code, Notepad++ of een andere editor). Voeg de volgende regels toe aan het bestand en vervang de tijdelijke aanduidingen door het daadwerkelijke eindpunt en de sleutel van je Microsoft Foundry Models (zie [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) voor instructies om deze te verkrijgen):

   > **Opmerking:** Gebruik [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) voor gehoste modellen. [Les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) gebruikt Microsoft Entra ID in plaats van model-API-sleutels; volg de installatie-instructies van de les zelf.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Sla het bestand op**: Sla de wijzigingen op en sluit de teksteditor.

5. **Installeren `python-dotenv`**: Als je dit nog niet hebt gedaan, moet je het `python-dotenv` pakket installeren om omgevingsvariabelen uit het `.env` bestand in je Python-toepassing te laden. Je kunt het installeren met `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Omgevingsvariabelen laden in je Python-script**: Gebruik in je Python-script het `python-dotenv` pakket om de omgevingsvariabelen uit het `.env` bestand te laden:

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

Dat is alles! Je hebt met succes een `.env` bestand gemaakt, je inloggegevens voor Microsoft Foundry Models toegevoegd en deze in je Python-toepassing geladen.

## Lokaal uitvoeren op je computer

Om Python-voorbeelden lokaal uit te voeren, [installeer Python 3.14.11](https://www.python.org/downloads/release/python-31411/) en volg de [lokale installatiehandleiding](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 is de minimale versie voor de cursus. Les 17 heeft eigen afhankelijkheden; voor het .NET-alternatief is de .NET 8 SDK of hoger vereist.

Vervolgens moet je de repository klonen om deze te gebruiken:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Zodra je alles hebt uitgecheckt, kun je aan de slag!

## Optionele stappen

### Miniconda installeren

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) is een lichtgewicht installatieprogramma voor het installeren van [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python en enkele pakketten.
Conda is zelf een pakketbeheerder waarmee je eenvoudig verschillende Python- [**virtuele omgevingen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) en pakketten kunt instellen en ertussen kunt wisselen. Het is ook handig voor het installeren van pakketten die niet beschikbaar zijn via `pip`.

Je kunt de [installatiehandleiding voor Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) volgen om dit in te stellen.

Als Miniconda is geïnstalleerd, moet je de [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (klonen, als je dat nog niet hebt gedaan)

Gebruik het meegeleverde `.devcontainer/environment.yml` bestand. Dit selecteert de nieuwste Python-
3.14-patchversie die beschikbaar is in Conda's `defaults` kanaal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-releases kunnen achterlopen op Python.org. Volg de systeemeigen Python-optie in de
om precies de Python 3.14.11-release te gebruiken, [lokale installatiehandleiding](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Voor een les met een eigen vereistenbestand maak je een afzonderlijke omgeving aan en
installeer je die vereisten, in plaats van SDK-stacks te combineren.

Nu dat is geregeld, kun je je Conda-omgeving maken door de onderstaande opdrachten uit te voeren in je/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Raadpleeg de [handleiding voor Conda-omgevingen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) als je problemen ondervindt.

### Visual Studio Code gebruiken met de Python Support-extensie

We raden aan om voor deze cursus de editor [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) te gebruiken, met de [Python Support-extensie](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) geïnstalleerd. Dit is echter een aanbeveling, geen harde eis

> **Opmerking**: Als je de cursusrepository in VS Code opent, kun je het project instellen in een container. Dit komt door de [speciale `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) map in de cursusrepository. Hierover later meer.

> **Opmerking**: Zodra je de map in VS Code hebt gekloond en geopend, wordt automatisch voorgesteld om een Python Support-extensie te installeren.

> **Opmerking**: Als VS Code voorstelt de repository opnieuw te openen in een container, wijs dit verzoek dan af om de lokaal geïnstalleerde versie van Python te gebruiken.

### Jupyter in de browser gebruiken

Je kunt ook aan het project werken met de [Jupyter-omgeving](https://jupyter.org?WT.mc_id=academic-105485-koreyst) rechtstreeks in je browser. Zowel klassieke Jupyter als [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) bieden een prettige ontwikkelomgeving met functies zoals automatisch aanvullen, codeaccentuering enzovoort.

Om Jupyter lokaal te starten, open je de terminal/ga je naar de cursusmap en voer je het volgende uit:

```bash
jupyter notebook
```

of

```bash
jupyterhub
```

Hiermee start je een Jupyter-instantie. De URL om deze te openen wordt weergegeven in het opdrachtregelvenster.

Als je de URL opent, zie je de cursusinhoudsopgave en kun je naar elk `*.ipynb` bestand navigeren. Bijvoorbeeld, `08-building-search-applications/python/oai-solution.ipynb`.

### Uitvoeren in een container

Een alternatief voor alles op je computer of in Codespace instellen, is een [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Met de speciale `.devcontainer` map in de cursusrepository kan VS Code het project in een container instellen. Buiten Codespaces moet hiervoor Docker worden geïnstalleerd. Eerlijk gezegd kost dit wat werk, dus we raden deze optie alleen aan voor mensen met ervaring met containers.

Een van de beste manieren om je API-sleutels veilig te houden wanneer je GitHub Codespaces gebruikt, is door Codespace Secrets te gebruiken. Volg de [handleiding voor het beheren van Codespaces-geheimen](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) voor meer informatie.


## Lessen en technische vereisten

De cursus bevat lessen met de titel ‘Leren’ die concepten van generatieve AI uitleggen en lessen met de titel ‘Bouwen’ met praktische codevoorbeelden in zowel **Python** als **TypeScript** waar mogelijk.

In veel programmeerlessen wordt Azure OpenAI in Microsoft Foundry gebruikt. Je hebt een Azure-
abonnement, een in aanmerking komende modelimplementatie en de verificatiemethode nodig die door het voorbeeld wordt ondersteund. Toegang tot modellen, regio, quota en levenscyclus kunnen verschillen. Volg de
instellingen zijn afhankelijk van modeltoegang, regio, quota en levenscyclus. Volg de
[installatie van de provider](./03-providers.md?WT.mc_id=academic-105485-koreyst) en ga er niet van uit
dat elke resource API-sleutels toestaat of dat elk catalogusmodel kan worden geïmplementeerd.

Elke programmeerles bevat ook een `README.md` bestand waarin je de code en uitvoer kunt bekijken zonder iets uit te voeren.

## De eerste keer Azure OpenAI Service gebruiken

Als je Azure OpenAI Service voor het eerst gebruikt, volg dan deze handleiding om een [Azure OpenAI Service-resource te maken en te implementeren.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## De eerste keer de OpenAI API gebruiken

Als je de OpenAI API voor het eerst gebruikt, volg dan de handleiding om de [interface te maken en te gebruiken.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Andere cursisten ontmoeten

We hebben kanalen aangemaakt op onze officiële [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) om andere cursisten te ontmoeten. Dit is een geweldige manier om contacten te leggen met andere ondernemers, makers, studenten en iedereen die zich verder wil ontwikkelen op het gebied van generatieve AI.

[![Word lid van het Discord-kanaal](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Het projectteam is ook aanwezig op deze Discord-server om cursisten te helpen.

## Bijdragen

Deze cursus is een open-source-initiatief. Als je verbeterpunten of problemen ziet, maak dan een [pull request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) of meld een [GitHub-issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Het projectteam volgt alle bijdragen. Bijdragen aan open source is een geweldige manier om je carrière in generatieve AI op te bouwen.

Voor de meeste bijdragen moet je akkoord gaan met een Contributor License Agreement ((CLA)) waarin je verklaart dat je het recht hebt om ons toestemming te geven je bijdrage te gebruiken en dat je ons die toestemming daadwerkelijk verleent. Ga voor meer informatie naar [de website van de Contributor License Agreement (CLA)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Belangrijk: gebruik bij het vertalen van tekst in deze repository geen automatische vertaling. We controleren vertalingen via de community; meld je daarom alleen aan voor vertalingen in talen die je goed beheerst.

Wanneer je een pull request indient, bepaalt een CLA-bot automatisch of je een CLA moet aanleveren en voorziet deze de PR van de juiste aanduidingen (bijvoorbeeld een label of opmerking). Volg gewoon de instructies van de bot. Je hoeft dit maar één keer te doen voor alle repositories die onze CLA gebruiken.

Dit project heeft de [Microsoft Open Source-gedragscode](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)aangenomen. Lees voor meer informatie de FAQ over de gedragscode of neem contact op met [E-mail opencode](mailto:opencode@microsoft.com) als je nog vragen of opmerkingen hebt.

## Laten we beginnen

Nu je de benodigde stappen hebt voltooid om deze cursus af te ronden, gaan we van start met een [inleiding tot generatieve AI en LLM's](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->