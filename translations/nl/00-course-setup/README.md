# Aan de slag met deze cursus

We zijn erg enthousiast dat je aan deze cursus begint en benieuwd wat je geïnspireerd raakt om met generatieve AI te bouwen!

Om je kansen op succes te vergroten, beschrijft deze pagina de installatiestappen, technische vereisten en waar je hulp kunt krijgen als dat nodig is.

## Installatiestappen

Om met deze cursus aan de slag te gaan, moet je de volgende stappen uitvoeren.

### 1. Fork deze repo

[Fork deze volledige repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) naar je eigen GitHub-account, zodat je code kunt aanpassen en de opdrachten kunt voltooien. Je kunt deze repo ook [een ster geven aan (🌟) deze repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) zodat je deze en gerelateerde repo's gemakkelijker kunt terugvinden.

### 2. Maak een codespace aan

Om afhankelijkheidsproblemen tijdens het uitvoeren van de code te voorkomen, raden we aan deze cursus uit te voeren in [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

In je fork: **Code -> Codespaces -> Nieuw op main**

![Dialoogvenster met knoppen om een codespace aan te maken](../../../translated_images/nl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Een geheim toevoegen voor OpenAI-voorbeelden

1. ⚙️ Tandwielpictogram -> Opdrachtpalet-> Codespaces: gebruikersgeheim beheren -> Een nieuw geheim toevoegen.
2. Naam OPENAI_API_KEY, plak je sleutel en klik op Opslaan.

Voor [Les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)sla je deze stap voor de API-sleutel over. De Python- en .NET-voorbeelden gebruiken Microsoft Entra ID-aanmelding met een Foundry-project. Volg de eigen installatie van afhankelijkheden en omgeving voor de les, inclusief Python 3.12 of hoger (3.14.11 aanbevolen) of de .NET 8 SDK of hoger.

### 3. Wat nu?

| Ik wil…          | Ga naar…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Les 1 starten      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Offline werken        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Een LLM-provider instellen | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Andere cursisten ontmoeten | [Word lid van onze Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Problemen oplossen


| Probleem                                   | Oplossing                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Containerbuild loopt vast > 10 min            | **Codespaces ➜ ‘Container opnieuw opbouwen’”**                            |
| `python: command not found`               | Terminal is niet gekoppeld; klik op **+** ➜ *bash*                    |
| `401 Unauthorized` van OpenAI            | Onjuiste / verlopen `OPENAI_API_KEY`                                |
| VS Code toont ‘Dev-container wordt gekoppeld…’   | Vernieuw het browsertabblad—Codespaces verliest soms de verbinding   |
| Notebookkernel ontbreekt                   | Notebookmenu ➜ **Kernel ▸ Kernel selecteren ▸ Python 3**           |

   Unix-gebaseerde systemen:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bewerk het `.env` Bestand**: Open het `.env` bestand in een teksteditor (bijv. VS Code, Notepad++ of een andere editor). Voeg de volgende regels toe aan het bestand en vervang de tijdelijke aanduidingen door je eigen Microsoft Foundry Models-eindpunt en sleutel (zie [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) voor meer informatie over hoe je deze kunt verkrijgen):

   > **Opmerking:** Gebruik [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) voor gehoste modellen. [Les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) gebruikt Microsoft Entra ID in plaats van modelsleutels voor de API; volg de installatie-instructies in de les zelf.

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

Dat is alles! Je hebt met succes een `.env` bestand aangemaakt, je Microsoft Foundry Models-referenties toegevoegd en deze in je Python-toepassing geladen.

## Lokaal uitvoeren op je computer

Om Python-voorbeelden lokaal uit te voeren, [installeer je Python 3.14.11](https://www.python.org/downloads/release/python-31411/) en volg je de [lokale installatiehandleiding](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 is de minimale versie voor de cursus. Les 17 heeft eigen afhankelijkheden; voor het .NET-alternatief is de .NET 8 SDK of hoger vereist.

Daarna moet je de repository klonen om ermee aan de slag te gaan:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Zodra je alles hebt uitgecheckt, kun je aan de slag!

## Optionele stappen

### Miniconda installeren

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) is een lichtgewicht installatieprogramma voor het installeren van [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python en enkele pakketten.
Conda is zelf een pakketbeheerder waarmee je eenvoudig verschillende Python- [**virtuele omgevingen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) en pakketten kunt instellen en ertussen kunt wisselen. Het is ook handig voor het installeren van pakketten die niet beschikbaar zijn via `pip`.

Je kunt de [Miniconda-installatiehandleiding](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) volgen om het in te stellen.

Zodra Miniconda is geïnstalleerd, moet je de [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (klonen als je dat nog niet hebt gedaan)

Gebruik het meegeleverde `.devcontainer/environment.yml` bestand. Hiermee wordt de nieuwste Python-versie geselecteerd
3.14-patch die beschikbaar is in Conda's `defaults` kanaal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-releases kunnen achterlopen op Python.org. Als je exact Python 3.14.11 wilt gebruiken,
volg je de systeemeigen Python-optie in de [lokale installatiehandleiding](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Maak voor een les met een eigen vereistenbestand een afzonderlijke omgeving aan en
installeer die vereisten in plaats van verschillende SDK-stacks te combineren.

Nu dit is gebeurd, kun je je Conda-omgeving aanmaken door de onderstaande opdrachten uit te voeren op de opdrachtregel/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Raadpleeg de [handleiding voor Conda-omgevingen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) als je problemen ondervindt.

### Visual Studio Code gebruiken met de Python-ondersteuningsuitbreiding

We raden aan om voor deze cursus de [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) -editor te gebruiken met de [Python-ondersteuningsuitbreiding](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) geïnstalleerd. Dit is echter slechts een aanbeveling en geen harde vereiste

> **Opmerking**: Als je de cursusrepository opent in VS Code, kun je het project instellen in een container. Dit komt door de [speciale `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) map in de cursusrepository. Hierover later meer.

> **Opmerking**: Zodra je de map kloont en opent in VS Code, wordt automatisch voorgesteld om een Python-ondersteuningsuitbreiding te installeren.

> **Opmerking**: Als VS Code voorstelt de repository opnieuw te openen in een container, wijs dit verzoek dan af om de lokaal geïnstalleerde versie van Python te gebruiken.

### Jupyter in de browser gebruiken

Je kunt ook aan het project werken met de [Jupyter-omgeving](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direct in je browser. Zowel klassieke Jupyter als [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) bieden een prettige ontwikkelomgeving met functies zoals automatisch aanvullen, codeaccentuering enzovoort.

Om Jupyter lokaal te starten, ga je naar de terminal/opdrachtregel, navigeer je naar de cursusmap en voer je het volgende uit:

```bash
jupyter notebook
```

of

```bash
jupyterhub
```

Hiermee wordt een Jupyter-instantie gestart en wordt de URL om deze te openen weergegeven in het opdrachtregelvenster.

Zodra je de URL opent, zie je de cursusinhoudsopgave en kun je naar elk `*.ipynb` bestand navigeren. Bijvoorbeeld: `08-building-search-applications/python/oai-solution.ipynb`.

### Uitvoeren in een container

Een alternatief voor alles instellen op je computer of in Codespace is het gebruik van een [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Dankzij de speciale `.devcontainer` map in de cursusrepository kan VS Code het project in een container instellen. Buiten Codespaces moet je hiervoor Docker installeren. Eerlijk gezegd kost het ook wat werk, dus we raden dit alleen aan als je ervaring hebt met containers.

Een van de beste manieren om je API-sleutels veilig te houden wanneer je GitHub Codespaces gebruikt, is Codespace Secrets te gebruiken. Volg de [handleiding voor het beheren van Codespaces-geheimen](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) voor meer informatie.


## Lessen en technische vereisten

De cursus bevat ‘Leer’-lessen waarin concepten van generatieve AI worden uitgelegd en ‘Bouw’-lessen met praktische codevoorbeelden in zowel **Python** als **TypeScript** waar mogelijk.

Voor de coderingslessen gebruiken we Azure OpenAI in Microsoft Foundry. Je hebt een Azure-abonnement en een API-sleutel nodig. Toegang is open—je hoeft geen aanvraag in te dienen—dus je kunt [een Microsoft Foundry-resource aanmaken en een model implementeren](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) om je eindpunt en sleutel te verkrijgen.

Elke coderingsles bevat ook een `README.md` bestand waarin je de code en uitvoer kunt bekijken zonder iets uit te voeren.

## De Azure OpenAI-service voor het eerst gebruiken

Als je voor het eerst met de Azure OpenAI-service werkt, volg dan deze handleiding om te leren hoe je een [Azure OpenAI-serviceresource aanmaakt en implementeert.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## De OpenAI API voor het eerst gebruiken

Als je voor het eerst met de OpenAI API werkt, volg dan de handleiding om te leren hoe je de interface [aanmaakt en gebruikt.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Andere cursisten ontmoeten

We hebben kanalen aangemaakt op onze officiële [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) waar je andere cursisten kunt ontmoeten. Dit is een geweldige manier om contacten te leggen met gelijkgestemde ondernemers, bouwers, studenten en iedereen die zich verder wil ontwikkelen op het gebied van generatieve AI.

[![Word lid van het Discord-kanaal](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Het projectteam is ook aanwezig op deze Discord-server om cursisten te helpen.

## Bijdragen

Deze cursus is een opensource-initiatief. Zie je punten die verbeterd kunnen worden of problemen, maak dan een [pull-request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) of meld een [GitHub-issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Het projectteam houdt alle bijdragen bij. Bijdragen aan opensourcesoftware is een geweldige manier om je carrière in generatieve AI op te bouwen.

Voor de meeste bijdragen moet je akkoord gaan met een Contributor License Agreement (CLA) waarin je verklaart dat je het recht hebt om ons toestemming te geven je bijdrage te gebruiken en dat je ons die toestemming daadwerkelijk geeft. Ga voor meer informatie naar de [website van de CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Belangrijk: gebruik bij het vertalen van tekst in deze repo geen automatische vertaling. We controleren vertalingen via de community, dus meld je alleen aan voor vertalingen in talen die je goed beheerst.

Wanneer je een pull-request indient, bepaalt een CLA-bot automatisch of je een CLA moet verstrekken en voorziet deze de PR van de juiste aanduidingen (bijv. label, opmerking). Volg gewoon de instructies van de bot. Je hoeft dit maar één keer te doen voor alle repositories die onze CLA gebruiken.

Dit project heeft de [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)aangenomen. Lees voor meer informatie de FAQ over de gedragscode of neem contact op met [E-mail opencode](mailto:opencode@microsoft.com) als je nog vragen of opmerkingen hebt.

## Aan de slag

Nu je de benodigde stappen voor deze cursus hebt voltooid, gaan we aan de slag met een [inleiding tot generatieve AI en LLM's](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->