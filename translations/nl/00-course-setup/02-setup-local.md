# Lokale installatie 🖥️

**Gebruik deze handleiding als je alles liever op je eigen laptop uitvoert.**   
Je hebt twee opties: **(A) native Python + virtual-env** of **(B) VS Code Dev Container met Docker**.  
Kies wat je het makkelijkst vindt—beide leiden naar dezelfde lessen.

## 1.  Vereisten

| Tool               | Versie / opmerkingen                                                                 |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (haal het op bij <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) voor de TypeScript-voorbeelden in lessen 6-9 en 11 |
| **Git**            | Nieuwste versie (wordt meegeleverd met Xcode / Git voor Windows / pakketbeheerder voor Linux)                   |
| **VS Code**        | Optioneel, maar aanbevolen <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Alleen* voor optie B. Gratis te installeren: <https://docs.docker.com/desktop/>                |

> 💡 **Tip** – Controleer de tools in een terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Controleer voor de TypeScript-voorbeelden `node --version` voordat je afhankelijkheden installeert. Voer in elke voorbeeldmap `npm ci`, `npm run build` en `npm start` uit. Behoud de meegeleverde TypeScript 5-compiler: de voorbeelden gebruiken `ts-node`, waarvoor een compiler-API nodig is die TypeScript 7 niet biedt.

## 2.  Optie A – Native Python (snelste optie)

### Stap 1  Kloon deze repo

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Stap 2 Maak een virtuele omgeving en activeer deze

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ De prompt zou nu moeten beginnen met (.venv)—dat betekent dat je in de omgeving zit.

### Stap 3 Installeer afhankelijkheden

```bash
pip install -r requirements.txt
```

Ga verder naar sectie 3 over [API-sleutels](#3-add-your-api-keys)

## 2. Optie B – VS Code Dev Container (Docker)

We hebben deze repo en cursus ingericht met een [ontwikkelcontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) met een universele runtime die Python3-, .NET-, Node.js- en Java-ontwikkeling ondersteunt. De bijbehorende configuratie staat in het bestand `devcontainer.json` in de map `.devcontainer/` in de hoofdmap van deze repo.

>**Waarom hiervoor kiezen?**
>Identieke omgeving als Codespaces; geen afwijkingen in afhankelijkheden.

### Stap 0 Installeer de extra's

Docker Desktop – controleer of ```docker --version``` werkt.
De VS Code-extensie Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Stap 1 Open de repo in VS Code

Bestand ▸ Map openen…  → generative-ai-for-beginners

VS Code detecteert .devcontainer/ en geeft een prompt weer.

### Stap 2 Open opnieuw in de container

Klik op “Opnieuw openen in container”. Docker bouwt de image (≈ 3 min de eerste keer).
Wanneer de terminalprompt verschijnt, zit je in de container.

## 2.  Optie C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) is een lichtgewicht installatieprogramma voor het installeren van [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python en een paar pakketten.
Conda zelf is een pakketbeheerder die het eenvoudig maakt om verschillende Python-[**virtuele omgevingen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) en pakketten in te stellen en ertussen te wisselen. Het is ook handig om pakketten te installeren die niet beschikbaar zijn via `pip`.

### Stap 0  Installeer Miniconda

Volg de [installatiehandleiding voor MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) om het in te stellen.

```bash
conda --version
```

### Stap 1 Maak een virtuele omgeving

Maak een nieuw omgevingsbestand (*environment.yml*). Als je de cursus volgt met Codespaces, maak dit bestand dan aan in de map `.devcontainer`, dus `.devcontainer/environment.yml`.

### Stap 2  Vul je omgevingsbestand in

Voeg het volgende fragment toe aan je  `environment.yml`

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

### Stap 3 Maak je Conda-omgeving aan

Voer de onderstaande opdrachten uit op de opdrachtregel/in de terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Raadpleeg de [handleiding voor Conda-omgevingen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) als je problemen ondervindt.

## 2  Optie D – Klassieke Jupyter / Jupyter Lab (in je browser)

> **Voor wie is dit?**  
> Iedereen die de klassieke Jupyter-interface prettig vindt of notebooks zonder VS Code wil uitvoeren.  

### Stap 1  Zorg ervoor dat Jupyter is geïnstalleerd

Om Jupyter lokaal te starten, open je de terminal/opdrachtregel, navigeer je naar de cursusmap en voer je het volgende uit:

```bash
jupyter notebook
```

of

```bash
jupyterhub
```

Hiermee start je een Jupyter-instantie; de URL om deze te openen wordt weergegeven in het opdrachtregelvenster.

Zodra je de URL opent, zou je de cursusinhoud moeten zien en naar elk bestand van het type `*.ipynb` moeten kunnen navigeren. Bijvoorbeeld `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Je API-sleutels toevoegen

Het is belangrijk om je API-sleutels veilig te houden wanneer je een applicatie bouwt. We raden aan om API-sleutels niet rechtstreeks in je code op te slaan. Als je deze gegevens vastlegt in een openbare repo, kan dat tot beveiligingsproblemen en zelfs ongewenste kosten leiden als kwaadwillenden ze gebruiken.
Hier volgt een stapsgewijze handleiding voor het maken van een `.env`-bestand voor Python en het toevoegen van je Microsoft Foundry Models-referenties:

> **Opmerking:** Deze handleiding gebruikt [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). Voor [les 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) is Python 3.11+ vereist en wordt Microsoft Entra ID-verificatie gebruikt in plaats van model-API-sleutels; volg de installatie-instructies bij die les. Werk je liever volledig offline? Bekijk dan [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Navigeer naar je projectmap**: Open je terminal of opdrachtprompt en navigeer naar de hoofdmap van je project waar je het bestand `.env` wilt maken.

   ```bash
   cd path/to/your/project
   ```

2. **Maak het bestand `.env`**: Gebruik je favoriete teksteditor om een nieuw bestand met de naam `.env` te maken. Als je de opdrachtregel gebruikt, kun je `touch` (op Unix-gebaseerde systemen) of `echo` (op Windows) gebruiken:

   Unix-gebaseerde systemen:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bewerk het bestand `.env`**: Open het bestand `.env` in een teksteditor (bijvoorbeeld VS Code, Notepad++ of een andere editor). Voeg de volgende regels aan het bestand toe en vervang de tijdelijke aanduidingen door het eindpunt en de API-sleutel van je Microsoft Foundry-project:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Sla het bestand op**: Sla de wijzigingen op en sluit de teksteditor.

5. **Installeer `python-dotenv`**: Als je dat nog niet hebt gedaan, moet je het pakket `python-dotenv` installeren om omgevingsvariabelen uit het bestand `.env` in je Python-applicatie te laden. Je kunt het installeren met `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laad omgevingsvariabelen in je Python-script**: Gebruik in je Python-script het pakket `python-dotenv` om de omgevingsvariabelen uit het bestand `.env` te laden:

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

Dat is alles! Je hebt nu een bestand `.env` gemaakt, je Microsoft Foundry Models-referenties toegevoegd en deze in je Python-applicatie geladen.

🔐 Leg .env nooit vast—het staat al in .gitignore.
Volledige instructies voor providers vind je in [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Wat nu?

| Ik wil…          | Ga naar…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Begin met les 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Een LLM-provider instellen | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Andere cursisten ontmoeten | [Word lid van onze Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Probleemoplossing

| Probleem                                   | Oplossing                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Voeg Python toe aan PATH of open de terminal opnieuw na de installatie            |
| `pip` kan geen wheels bouwen (Windows)       | `pip install --upgrade pip setuptools wheel` en probeer het opnieuw.        |
| `ModuleNotFoundError: dotenv`             | Voer `pip install -r requirements.txt` uit (de omgeving is niet geïnstalleerd).   |
| Docker-build mislukt *Geen ruimte meer*        | Docker Desktop ▸ *Instellingen* ▸ *Resources* → vergroot de schijfruimte. |
| VS Code blijft vragen om opnieuw te openen         | Mogelijk zijn beide opties actief; kies er één (venv **of** container)|
| OpenAI 401 / 429-fouten                   | Controleer de waarde van `OPENAI_API_KEY` / verzoeklimieten.             |
| Fouten bij gebruik van Conda                        | Installeer Microsoft AI-bibliotheken met `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->