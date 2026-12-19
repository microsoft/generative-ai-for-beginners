# Lokale installatie 🖥️

**Gebruik deze handleiding als u liever alles op uw eigen laptop uitvoert.**   
U hebt twee opties: **(A) native Python + virtuele omgeving** of **(B) VS Code Dev Container met Docker**.  
Kies wat u het makkelijkst vindt—beide leiden naar dezelfde lessen.

**Lokale code en lokale inferentie verschillen van elkaar.** Met de onderstaande opties installeert u de cursus
hulpmiddelen op uw computer; voor cloudvoorbeelden hebt u nog steeds de betreffende provider nodig. Voor inferentie
op het apparaat gebruikt u de native omgeving en de [diagnose voor Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces heeft geen toegang tot het loopbackadres van uw laptop, en in een container verwijst
`localhost` naar die container, niet naar de hostcomputer.

## 1. Vereisten

| Hulpmiddel               | Versie / Opmerkingen                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) aanbevolen; minimaal Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) voor de TypeScript-voorbeelden in lessen 6-9 en 11 |
| **Git**            | Nieuwste versie (meegeleverd met Xcode / Git voor Windows / Linux-pakketbeheerder)                   |
| **VS Code**        | Optioneel, maar aanbevolen <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Alleen* voor optie B. Gratis te installeren: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Controleer de hulpmiddelen in een terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Controleer voor de TypeScript-voorbeelden `node --version` voordat u afhankelijkheden installeert. Voer in elke voorbeeldmap `npm ci`, `npm run build`, en `npm start`. Behoud de meegeleverde TypeScript 5-compiler: de voorbeelden gebruiken `ts-node`, waarvoor een compiler-API nodig is die TypeScript 7 niet biedt.

Python 3.14 ontvangt bugfixes en beveiligingsupdates van het Python-project. Python
3.12 en 3.13 blijven ondersteund met beveiligingsupdates, maar zijn niet het aanbevolen
uitgangspunt voor een nieuwe omgeving. Raadpleeg de [status van Python-versies](https://devguide.python.org/versions/)
bij het kiezen van een interpreter.

Begin met de aanbevolen versie in plaats van ervan uit te gaan dat er voor een nieuwere Python-release
pakketten beschikbaar zijn voor elke les. De FAISS-bibliotheek die in les 20 wordt gebruikt,
vereist bijvoorbeeld een build voor uw Python-versie en besturingssysteem.

## 2. Optie A – Native Python (snelste)

### Stap 1 Kloon deze repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Stap 2 Maak een virtuele omgeving en activeer deze

Voer eerst uit `python --version` om te controleren welke interpreter uw terminal gebruikt.
Als u een bestaande omgeving bijwerkt, maakt u een nieuwe met de nieuwere
Python-installatie in plaats van de oude omgeving te kopiëren. Een virtuele omgeving
houdt de pakketten van deze cursus gescheiden van die van andere projecten.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ De prompt begint nu met (.venv)— dat betekent dat u zich in de omgeving bevindt.

### Stap 3 Installeer afhankelijkheden

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Als een les een eigen `requirements.txt`heeft, maakt u een aparte virtuele omgeving
voor die les en installeert u dat bestand in plaats daarvan. Zo blijven de SDK-versies bij elkaar;
les 17 gebruikt bijvoorbeeld een afzonderlijk vastgezette Agent Framework-stack.

Ga naar sectie 3 voor [API-sleutels](#3-add-your-api-keys)

## 2. Optie B – VS Code Dev Container (Docker)

We hebben deze repo en cursus opgezet met een [ontwikkelcontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) die de .NET-, Node.js- en Java-hulpmiddelen van de Universal-image bevat en Python 3.14.11 selecteert. De configuratie staat in `.devcontainer/devcontainer.json`. Selecteer bij het openen van een notebook de **Python (GenAI-cursus)** kernel.

>**Waarom hiervoor kiezen?**
>Dezelfde omgeving als in Codespaces; geen afwijkende afhankelijkheden.

### Stap 0 Installeer de extra's

Docker Desktop – controleer of ```docker --version``` werkt.
De VS Code-extensie Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Stap 1 Open de repo in VS Code

Bestand ▸ Map openen… → generative-ai-for-beginners

VS Code detecteert .devcontainer/ en geeft een prompt weer.

### Stap 2 Opnieuw openen in de container

Klik op “Opnieuw openen in container”. De eerste build kan enkele minuten duren terwijl Python en de cursus-pakketten worden geïnstalleerd.
Wanneer de terminalprompt verschijnt, bevindt u zich in de container.

## 2. Optie C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) is een lichtgewicht installatieprogramma voor het installeren van [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python en enkele pakketten.
Conda zelf is een pakketbeheerder waarmee u eenvoudig verschillende Python [**virtuele omgevingen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) en pakketten kunt instellen en ertussen kunt schakelen. Het is ook handig voor het installeren van pakketten die niet beschikbaar zijn via `pip`.

### Stap 0 Installeer Miniconda

Volg de [installatiehandleiding voor MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) om het in te stellen.

```bash
conda --version
```

### Stap 1 Maak een virtuele omgeving

Gebruik het meegeleverde `.devcontainer/environment.yml` bestand vanuit de hoofdmap van de repository.

### Stap 2 Vul uw omgevingsbestand in

Het bestand selecteert de nieuwste Python 3.14-patchversie die beschikbaar is in het Conda- `defaults`
kanaal. Conda-pakketten kunnen later beschikbaar komen dan een Python.org-release; gebruik optie A
als u meteen de exacte Python 3.14.11-interpreter nodig hebt.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Stap 3 Maak uw Conda-omgeving

Voer de onderstaande opdrachten uit in uw opdrachtregel-/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Raadpleeg de [handleiding voor Conda-omgevingen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) als u problemen ondervindt.

## 2. Optie D – Klassieke Jupyter / Jupyter Lab (in uw browser)

> **Voor wie is dit bedoeld?**  
> Iedereen die dol is op de klassieke Jupyter-interface of notebooks wil uitvoeren zonder VS Code.  

### Stap 1 Zorg dat Jupyter is geïnstalleerd

Om Jupyter lokaal te starten, opent u de terminal/opdrachtregel, navigeert u naar de cursusmap en voert u het volgende uit:

```bash
jupyter notebook
```

of

```bash
jupyterhub
```

Hiermee wordt een Jupyter-instantie gestart; de URL waarmee u deze kunt openen, wordt weergegeven in het opdrachtregelvenster.

Wanneer u de URL opent, ziet u het cursusoverzicht en kunt u naar elk `*.ipynb` bestand navigeren. Bijvoorbeeld, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Voeg uw API-sleutels toe

Het is belangrijk om uw API-sleutels veilig te bewaren wanneer u een toepassing bouwt. We raden aan API-sleutels niet rechtstreeks in uw code op te slaan. Als u die gegevens vastlegt in een openbare repository, kan dat leiden tot beveiligingsproblemen en zelfs ongewenste kosten als kwaadwillenden ze gebruiken.
Hier vindt u een stapsgewijze handleiding voor het maken van een `.env` bestand voor Python en het toevoegen van uw Microsoft Foundry Models-referenties:

> **Opmerking:** In dit gedeelte configureert u voorbeelden die gebruikmaken van sleutels voor [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) . Als uw resource API-sleutels uitschakelt, schakel deze dan niet alleen voor de cursus in: gebruik de [sleutelloze configuratie van les 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) of [les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Voor Foundry Local is geen cloudsleutel nodig, maar voor de eerste model-/runtime-downloads is een netwerkverbinding vereist en de duur van de preview-ondersteuning is niet geverifieerd.

1. **Navigeer naar uw projectmap**: Open uw terminal of opdrachtprompt en navigeer naar de hoofdmap van uw project, waar u het `.env` bestand wilt maken.

   ```bash
   cd path/to/your/project
   ```

2. **Maak het `.env` bestand**: Gebruik de teksteditor van uw voorkeur om een nieuw bestand met de naam `.env`te maken. Als u de opdrachtregel gebruikt, kunt u `touch` (gebruiken op Unix-systemen) of `echo` (op Windows):

   Unix-systemen:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bewerk het `.env` bestand**: Open het `.env` bestand in een teksteditor (bijvoorbeeld VS Code, Notepad++ of een andere editor). Voeg de volgende regels toe aan het bestand en vervang de tijdelijke aanduidingen door het endpoint en de API-sleutel van uw Microsoft Foundry-project:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Sla het bestand op**: Sla de wijzigingen op en sluit de teksteditor.

5. **Installeren `python-dotenv`**: Als u dit nog niet hebt gedaan, moet u het `python-dotenv` pakket installeren om omgevingsvariabelen uit het `.env` bestand in uw Python-toepassing te laden. U kunt het installeren met `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Omgevingsvariabelen laden in uw Python-script**: Gebruik in uw Python-script het `python-dotenv` pakket om de omgevingsvariabelen uit het `.env` bestand te laden:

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

Dat is alles! U hebt met succes een `.env` bestand gemaakt, uw Microsoft Foundry Models-referenties toegevoegd en deze in uw Python-toepassing geladen.

🔐 Leg .env nooit vast in de repository—het staat al in .gitignore.
De volledige instructies van providers vindt u in [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Wat nu?

| Ik wil…          | Ga naar…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Begin met les 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Een LLM-provider instellen | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Andere cursisten ontmoeten | [Word lid van onze Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Problemen oplossen

| Symptoom                                   | Oplossing                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Voeg Python toe aan PATH of open de terminal na de installatie opnieuw            |
| `pip` kan geen wheels bouwen (Windows)       | `pip install --upgrade pip setuptools wheel` en probeer het opnieuw.        |
| `ModuleNotFoundError: dotenv`             | Voer uit `pip install -r requirements.txt` (omgeving is niet geïnstalleerd).   |
| Docker-build mislukt *Geen schijfruimte meer*        | Docker Desktop ▸ *Instellingen* ▸ *Bronnen* → vergroot de schijfruimte. |
| VS Code blijft vragen om opnieuw te openen         | Mogelijk hebt u beide opties actief; kies er één (venv **of** container)|
| OpenAI 401 / 429-fouten                   | Controleer de `OPENAI_API_KEY` waarde / aanvraaglimieten.             |
| Conda kan de aangevraagde Python-versie niet vinden    | Controleer welke versies beschikbaar zijn in het geselecteerde kanaal, of gebruik optie A voor de Python.org-release. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->