# Aan de slag met deze cursus

We zijn erg enthousiast dat je aan deze cursus begint en kijken ernaar uit om te zien wat je met generatieve AI gaat bouwen!

Om je op weg te helpen, beschrijft deze pagina de installatiestappen, technische vereisten en waar je indien nodig hulp kunt krijgen.

## Installatiestappen

Om met deze cursus te beginnen, moet je de volgende stappen uitvoeren.

### 1. Maak een fork van deze repository

[Maak een fork van deze volledige repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) naar je eigen GitHub-account om code te kunnen aanpassen en de opdrachten te voltooien. Je kunt ook [een ster (🌟) aan deze repository geven](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) om deze en gerelateerde repositories gemakkelijker terug te vinden.

### 2. Maak een codespace aan

Om afhankelijkheidsproblemen bij het uitvoeren van de code te voorkomen, raden we aan deze cursus uit te voeren in [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

In je fork: **Code -> Codespaces -> New on main**

![Dialoogvenster met knoppen om een codespace aan te maken](../../../translated_images/nl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Voeg een geheim toe voor de OpenAI-voorbeelden

1. ⚙️ Tandwielpictogram -> Command Palette -> Codespaces: Manage user secret -> Voeg een nieuw geheim toe.
2. Geef het de naam OPENAI_API_KEY, plak je sleutel en sla op.

Voor [les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)kun je deze stap voor de API-sleutel overslaan. De Python- en .NET-voorbeelden gebruiken aanmelding met Microsoft Entra ID en een Foundry-project. Volg de instructies van de les voor afhankelijkheden en de omgeving, waaronder Python 3.11+ of de .NET 8 SDK of hoger.

### 3. Wat nu?

| Ik wil…          | Ga naar…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Beginnen met les 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Offline werken        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Een LLM-provider instellen | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Andere cursisten ontmoeten | [Word lid van onze Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Problemen oplossen


| Probleem                                   | Oplossing                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Containerbuild loopt vast > 10 min            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal niet gekoppeld; klik op **+** ➜ *bash*                    |
| `401 Unauthorized` van OpenAI            | Onjuiste / verlopen `OPENAI_API_KEY`                                |
| VS Code toont “Dev container mounting…”   | Vernieuw het browsertabblad; Codespaces verliest soms de verbinding   |
| Notebookkernel ontbreekt                   | Notebookmenu ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-gebaseerde systemen:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bewerk het bestand `.env` bestand**: Open het `.env` bestand in een teksteditor (bijvoorbeeld VS Code, Notepad++ of een andere editor). Voeg de volgende regels toe aan het bestand en vervang de tijdelijke aanduidingen door je daadwerkelijke Microsoft Foundry Models-eindpunt en -sleutel (zie [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) om te leren hoe je deze verkrijgt):

   > **Opmerking:** Gebruik [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) voor gehoste modellen. [Les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) gebruikt Microsoft Entra ID in plaats van model-API-sleutels; volg de installatie-instructies van die les.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Sla het bestand op**: Sla de wijzigingen op en sluit de teksteditor.

5. **Installeer `python-dotenv`**: Als je dat nog niet hebt gedaan, moet je het `python-dotenv` pakket installeren om omgevingsvariabelen uit het `.env` bestand in je Python-applicatie te laden. Je kunt het installeren met `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laad omgevingsvariabelen in je Python-script**: Gebruik in je Python-script het `python-dotenv` pakket om de omgevingsvariabelen uit het `.env` bestand te laden:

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

Dat is alles! Je hebt een `.env` bestand aangemaakt, je Microsoft Foundry Models-inloggegevens toegevoegd en deze in je Python-applicatie geladen.

## Lokaal uitvoeren op je computer

Om Python-voorbeelden lokaal uit te voeren, [installeer je Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) en controleer je de vereisten voor je les. Les 17 vereist Python 3.11+ en eigen afhankelijkheden; het .NET-alternatief vereist de .NET 8 SDK of hoger.

Om de repository te gebruiken, moet je deze vervolgens klonen:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Zodra je alles hebt uitgecheckt, kun je aan de slag!

## Optionele stappen

### Miniconda installeren

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) is een lichtgewicht installatieprogramma voor [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python en enkele pakketten.
Conda zelf is een pakketbeheerder waarmee je gemakkelijk verschillende Python- [**virtuele omgevingen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) en pakketten kunt instellen en ertussen kunt wisselen. Het is ook handig voor het installeren van pakketten die niet beschikbaar zijn via `pip`.

Je kunt de [installatiehandleiding voor MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) volgen om het in te stellen.

Als Miniconda is geïnstalleerd, moet je de [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (klonen als je dat nog niet hebt gedaan)

Vervolgens moet je een virtuele omgeving maken. Maak hiervoor met Conda een nieuw omgevingsbestand aan (_environment.yml_). Als je Codespaces gebruikt, maak je dit aan in de `.devcontainer` map, dus `.devcontainer/environment.yml`.

Vul je omgevingsbestand met het onderstaande fragment:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Als je fouten krijgt bij het gebruik van conda, kun je de Microsoft AI Libraries handmatig installeren met de volgende opdracht in een terminal.

```
conda install -c microsoft azure-ai-ml
```

Het omgevingsbestand specificeert de afhankelijkheden die we nodig hebben. `<environment-name>` verwijst naar de naam die je voor je Conda-omgeving wilt gebruiken en `<python-version>` is de versie van Python die je wilt gebruiken. Kies voor les 17 `3.11` of hoger en installeer de vereisten van die les in plaats van alleen op deze algemene omgeving te vertrouwen.

Daarna kun je je Conda-omgeving maken door de onderstaande opdrachten uit te voeren in je opdrachtregel/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Raadpleeg de [handleiding voor Conda-omgevingen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) als je problemen ondervindt.

### Visual Studio Code gebruiken met de Python-ondersteuningsextensie

We raden aan de [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) editor te gebruiken met de [Python-ondersteuningsextensie](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) geïnstalleerd voor deze cursus. Dit is echter een aanbeveling en geen absolute vereiste

> **Opmerking**: Door de cursusrepository in VS Code te openen, kun je het project in een container instellen. Dit is mogelijk dankzij de [speciale `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) map in de cursusrepository. Hierover later meer.

> **Opmerking**: Zodra je de map hebt gekloond en in VS Code hebt geopend, zal VS Code automatisch voorstellen om een Python-ondersteuningsextensie te installeren.

> **Opmerking**: Als VS Code voorstelt om de repository opnieuw in een container te openen, wijs dit verzoek dan af om de lokaal geïnstalleerde versie van Python te gebruiken.

### Jupyter gebruiken in de browser

Je kunt ook aan het project werken met de [Jupyter-omgeving](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direct in je browser. Zowel klassieke Jupyter als [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) bieden een prettige ontwikkelomgeving met functies zoals automatisch aanvullen, codekleuring enzovoort.

Om Jupyter lokaal te starten, open je de terminal/opdrachtregel, ga je naar de cursusmap en voer je het volgende uit:

```bash
jupyter notebook
```

of

```bash
jupyterhub
```

Hiermee start je een Jupyter-instantie en wordt de URL om deze te openen in het opdrachtregelvenster getoond.

Zodra je de URL opent, zou je het cursusoverzicht moeten zien en naar elk `*.ipynb` bestand kunnen navigeren. Bijvoorbeeld, `08-building-search-applications/python/oai-solution.ipynb`.

### Uitvoeren in een container

Een alternatief voor het instellen van alles op je computer of Codespace is het gebruik van een [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). De speciale `.devcontainer` map in de cursusrepository maakt het voor VS Code mogelijk om het project in een container in te stellen. Buiten Codespaces moet je hiervoor Docker installeren en het kost nogal wat werk. Daarom raden we dit alleen aan voor mensen met ervaring met containers.

Een van de beste manieren om je API-sleutels veilig te bewaren bij het gebruik van GitHub Codespaces is met Codespace Secrets. Volg de [handleiding voor het beheren van Codespaces-geheimen](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) om hier meer over te leren.


## Lessen en technische vereisten

De cursus bevat "Learn"-lessen die concepten van generatieve AI uitleggen en "Build"-lessen met praktische codevoorbeelden in zowel **Python** als **TypeScript** waar mogelijk.

Voor de programmeerlessen gebruiken we Azure OpenAI in Microsoft Foundry. Je hebt een Azure-abonnement en een API-sleutel nodig. De toegang is open en je hoeft geen aanvraag in te dienen, dus je kunt [een Microsoft Foundry-resource maken en een model implementeren](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) om je eindpunt en sleutel te verkrijgen.

Elke programmeerles bevat ook een `README.md` bestand waarin je de code en uitvoer kunt bekijken zonder iets uit te voeren.

## De Azure OpenAI-service voor het eerst gebruiken

Als je voor het eerst met de Azure OpenAI-service werkt, volg dan deze handleiding om [een Azure OpenAI Service-resource te maken en te implementeren.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## De OpenAI API voor het eerst gebruiken

Als je voor het eerst met de OpenAI API werkt, volg dan de handleiding om [de interface te maken en te gebruiken.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Ontmoet andere cursisten

We hebben kanalen aangemaakt op onze officiële [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) om andere cursisten te ontmoeten. Dit is een uitstekende manier om te netwerken met gelijkgestemde ondernemers, makers, studenten en iedereen die zich verder wil ontwikkelen in generatieve AI.

[![Word lid van het Discord-kanaal](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Het projectteam is ook aanwezig op deze Discord-server om cursisten te helpen.

## Bijdragen

Deze cursus is een opensource-initiatief. Als je verbeterpunten of problemen ziet, maak dan een [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) aan of meld een [GitHub-issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Het projectteam houdt alle bijdragen bij. Bijdragen aan open source is een geweldige manier om je carrière in generatieve AI op te bouwen.

Voor de meeste bijdragen moet je akkoord gaan met een Contributor License Agreement (CLA) waarin je verklaart dat je het recht hebt om ons rechten op het gebruik van je bijdrage te verlenen en dat ook daadwerkelijk doet. Ga voor meer informatie naar de [website van de CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Belangrijk: gebruik geen machinevertaling bij het vertalen van tekst in deze repository. We laten vertalingen door de community controleren, dus meld je alleen aan voor vertalingen in talen die je goed beheerst.

Wanneer je een pull request indient, bepaalt een CLA-bot automatisch of je een CLA moet indienen en voorziet deze de PR van de juiste informatie (bijvoorbeeld een label of opmerking). Volg gewoon de instructies van de bot. Je hoeft dit slechts één keer te doen voor alle repositories die onze CLA gebruiken.

Dit project heeft de [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)overgenomen. Lees voor meer informatie de veelgestelde vragen over de gedragscode of neem contact op via [e-mail opencode](mailto:opencode@microsoft.com) voor aanvullende vragen of opmerkingen.

## Laten we beginnen

Nu je de nodige stappen voor deze cursus hebt voltooid, gaan we beginnen met een [inleiding tot generatieve AI en LLM's](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->