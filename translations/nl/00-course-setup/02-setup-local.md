# Lokale installatie 🖥️

**Gebruik deze handleiding als je alles liever op je eigen laptop uitvoert.**   
Je hebt twee mogelijkheden: **(A) native Python + virtuele omgeving** of **(B) VS Code Dev Container met Docker**.  
Kies wat je het makkelijkst vindt—beide leiden tot dezelfde lessen.

## 1. Vereisten

| Tool               | Versie / Opmerkingen                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) aanbevolen; minimaal Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) voor de TypeScript-voorbeelden in lessen 6-9 en 11 |
| **Git**            | Nieuwste (wordt meegeleverd met Xcode / Git voor Windows / pakketbeheerder voor Linux)                   |
| **VS Code**        | Optioneel, maar aanbevolen <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Alleen* voor optie B. Gratis installatie: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Controleer de tools in een terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Controleer voor de TypeScript-voorbeelden `node --version` voordat je afhankelijkheden installeert. Voer in elke voorbeeldmap `npm ci`, `npm run build`, en `npm start`. Gebruik de meegeleverde TypeScript 5-compiler: de voorbeelden gebruiken `ts-node`, waarvoor een compiler-API nodig is die TypeScript 7 niet biedt.

Python 3.14 ontvangt bug- en beveiligingsupdates van het Python-project. Python
3.12 en 3.13 blijven beveiligingsupdates ontvangen, maar zijn niet het aanbevolen
startpunt voor een nieuwe omgeving. Bekijk de [status van Python-versies](https://devguide.python.org/versions/)
bij het kiezen van een interpreter.

Begin met de aanbevolen versie in plaats van ervan uit te gaan dat een nieuwere Python-release
pakketten heeft voor elke les. De FAISS-bibliotheek die in les 20 wordt gebruikt,
vereist met name een build voor jouw Python-versie en besturingssysteem.

## 2. Optie A – Native Python (snelste)

### Stap 1 Kloon deze repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Stap 2 Maak een virtuele omgeving aan en activeer die

Voer eerst `python --version` uit om te controleren welke interpreter je terminal gebruikt.
Als je een bestaande omgeving bijwerkt, maak dan een nieuwe aan met de nieuwere
Python-installatie in plaats van de oude omgeving te kopiëren. Een virtuele omgeving
houdt de pakketten van deze cursus gescheiden van die van andere projecten.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ De prompt begint nu met (.venv)—dat betekent dat je in de omgeving zit.

### Stap 3 Installeer de afhankelijkheden

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Als een les een eigen `requirements.txt`heeft, maak dan een aparte virtuele omgeving aan
voor die les en installeer dat bestand in plaats daarvan. Zo blijven de SDK-versies bij elkaar;
les 17 gebruikt bijvoorbeeld een afzonderlijk vastgezette Agent Framework-stack.

Ga verder naar sectie 3 voor [API-sleutels](#3-add-your-api-keys)

## 2. Optie B – VS Code Dev Container (Docker)

We hebben deze repository en cursus opgezet met een [ontwikkelcontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) die de .NET-, Node.js- en Java-tools van de Universal-image bevat en Python 3.14.11 selecteert. De configuratie staat in `.devcontainer/devcontainer.json`. Selecteer bij het openen van een notebook de **Python (GenAI-cursus)** kernel.

>**Waarom hiervoor kiezen?**
>Dezelfde omgeving als Codespaces; geen afwijkingen in afhankelijkheden.

### Stap 0 Installeer de extra's

Docker Desktop – controleer of ```docker --version``` werkt.
De VS Code-extensie Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Stap 1 Open de repo in VS Code

Bestand ▸ Map openen… → generative-ai-for-beginners

VS Code detecteert .devcontainer/ en toont een prompt.

### Stap 2 Open opnieuw in de container

Klik op “Opnieuw openen in container”. De eerste build kan enkele minuten duren terwijl Python en de cursus-pakketten worden geïnstalleerd.
Wanneer de terminalprompt verschijnt, zit je in de container.

## 2. Optie C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) is een lichtgewicht installatieprogramma voor [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python en enkele pakketten.
Conda zelf is een pakketbeheerder waarmee je eenvoudig verschillende Python-omgevingen kunt instellen en ertussen kunt schakelen [**virtuele omgevingen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) en pakketten. Het is ook handig voor het installeren van pakketten die niet beschikbaar zijn via `pip`.

### Stap 0 Installeer Miniconda

Volg de [Miniconda-installatiehandleiding](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) om het in te stellen.

```bash
conda --version
```

### Stap 1 Maak een virtuele omgeving aan

Gebruik het meegeleverde `.devcontainer/environment.yml` bestand vanuit de hoofdmap van de repository.

### Stap 2 Vul je omgevingsbestand in

Het bestand selecteert de nieuwste beschikbare patchversie van Python 3.14 in het Conda- `defaults`
kanaal. Conda-pakketten kunnen later beschikbaar komen dan een Python.org-release; gebruik optie A
als je direct de exacte Python 3.14.11-interpreter nodig hebt.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Stap 3 Maak je Conda-omgeving aan

Voer de onderstaande opdrachten uit in je/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Raadpleeg de [handleiding voor Conda-omgevingen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) als je problemen ondervindt.

## 2. Optie D – Klassieke Jupyter / Jupyter Lab (in je browser)

> **Voor wie is dit bedoeld?**  
> Voor iedereen die de klassieke Jupyter-interface prettig vindt of notebooks zonder VS Code wil uitvoeren.  

### Stap 1 Controleer of Jupyter is geïnstalleerd

Om Jupyter lokaal te starten, open je de/opdrachtregelterminal, navigeer je naar de cursusmap en voer je het volgende uit:

```bash
jupyter notebook
```

of

```bash
jupyterhub
```

Hiermee wordt een Jupyter-exemplaar gestart en wordt de URL om toegang te krijgen in het opdrachtregelvenster weergegeven.

Nadat je de URL hebt geopend, zie je het cursusoverzicht en kun je naar elk `*.ipynb` bestand navigeren. Bijvoorbeeld: `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Voeg je API-sleutels toe

Je API-sleutels veilig bewaren is belangrijk bij het bouwen van elke soort toepassing. We raden aan om API-sleutels niet rechtstreeks in je code op te slaan. Als je deze gegevens aan een openbare repository toevoegt, kan dat beveiligingsproblemen en zelfs ongewenste kosten veroorzaken als kwaadwillenden ze gebruiken.
Hier volgt een stapsgewijze handleiding voor het maken van een `.env` bestand voor Python en het toevoegen van je Microsoft Foundry Models-referenties:

> **Opmerking:** Deze handleiding gebruikt [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) gebruikt dezelfde minimale Python-versie en Microsoft Entra ID-verificatie in plaats van model-API-sleutels; volg de installatie-instructies bij die les. Werk je liever volledig offline? Bekijk dan [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Navigeer naar je projectmap**: Open je terminal of opdrachtprompt en navigeer naar de hoofdmap van je project waarin je het `.env` bestand wilt maken.

   ```bash
   cd path/to/your/project
   ```

2. **Maak het `.env` bestand aan**: Gebruik je favoriete teksteditor om een nieuw bestand met de naam `.env`te maken. Als je de opdrachtregel gebruikt, kun je `touch` (op Unix-systemen) of `echo` (op Windows gebruiken):

   Unix-systemen:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bewerk het `.env` bestand**: Open het `.env` bestand in een teksteditor (bijvoorbeeld VS Code, Notepad++ of een andere editor). Voeg de volgende regels aan het bestand toe en vervang de tijdelijke aanduidingen door het eindpunt en de API-sleutel van je Microsoft Foundry-project:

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

Dat is alles! Je hebt met succes een `.env` bestand gemaakt, je Microsoft Foundry Models-referenties toegevoegd en ze in je Python-toepassing geladen.

🔐 Commit .env nooit; het staat al in .gitignore.
De volledige instructies voor providers staan in [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Hoe nu verder?

| Ik wil…          | Ga naar…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Les 1 starten      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Een LLM-provider instellen | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Andere cursisten ontmoeten | [Word lid van onze Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Problemen oplossen

| Symptoom                                   | Oplossing                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Voeg Python toe aan PATH of open de terminal opnieuw na de installatie            |
| `pip` kan geen wheels bouwen (Windows)       | `pip install --upgrade pip setuptools wheel` en probeer het opnieuw.        |
| `ModuleNotFoundError: dotenv`             | Voer `pip install -r requirements.txt` (omgeving is niet geïnstalleerd).   |
| Docker-build mislukt *Onvoldoende schijfruimte*        | Docker Desktop ▸ *Instellingen* ▸ *Resources* → vergroot de schijfruimte. |
| VS Code blijft vragen om opnieuw te openen         | Mogelijk zijn beide opties actief; kies één optie (venv **of** container)|
| OpenAI 401-fouten / 429-fouten                   | Controleer de `OPENAI_API_KEY` waarde / aanvraaglimieten.             |
| Conda kan de gevraagde Python-versie niet vinden    | Controleer welke versies beschikbaar zijn in het geselecteerde kanaal of gebruik optie A voor de Python.org-release. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->