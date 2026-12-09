# உள்ளூர் அமைப்பு 🖥️

**எல்லாவற்றையும் உங்கள் சொந்த மடிக்கணினியில் இயக்க விரும்பினால் இந்த வழிகாட்டியைப் பயன்படுத்தவும்.**   
உங்களுக்கு இரண்டு வழிகள் உள்ளன: **(அ) நேட்டிவ் Python + மெய்நிகர் சூழல்** அல்லது **(ஆ) Docker உடன் VS Code Dev Container**.  
உங்களுக்கு எது எளிதாகத் தோன்றுகிறதோ அதைத் தேர்ந்தெடுக்கவும்—இரண்டுமே ஒரே பாடங்களுக்கு வழிவகுக்கும்.

## 1. முன்தேவைகள்

| கருவி               | பதிப்பு / குறிப்புகள்                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (இங்கிருந்து பெறவும் <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) பாடங்கள் 6–9 மற்றும் 11-இல் உள்ள TypeScript எடுத்துக்காட்டுகளுக்கு |
| **Git**            | சமீபத்தியது (Xcode உடன் வருகிறது / Windows-க்கான Git / Linux தொகுப்பு மேலாளர்)                   |
| **VS Code**        | விருப்பத்தேர்வு, ஆனால் பரிந்துரைக்கப்படுகிறது <https://code.visualstudio.com>                             |
| **Docker Desktop** | *மட்டும்* விருப்பம் B-க்கு. இலவசமாக நிறுவவும்: <https://docs.docker.com/desktop/>                |

> 💡 **உதவிக்குறிப்பு** – முனையத்தில் கருவிகளைச் சரிபார்க்கவும்:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript எடுத்துக்காட்டுகளுக்கு, சார்புகளை நிறுவுவதற்கு முன் `node --version` என்பதைச் சரிபார்க்கவும். ஒவ்வொரு எடுத்துக்காட்டு அடைவிலும், இதை இயக்கவும் `npm ci`, `npm run build`, பின்னர் `npm start`. சேர்க்கப்பட்டுள்ள TypeScript 5 கம்பைலரைப் பயன்படுத்தவும்: எடுத்துக்காட்டுகள் `ts-node`ஐப் பயன்படுத்துகின்றன; இதற்குத் TypeScript 7 வழங்காத கம்பைலர் API தேவைப்படுகிறது.

## 2. விருப்பம் A – நேட்டிவ் Python (மிக விரைவானது)

### படி 1 இந்தக் களஞ்சியத்தை க்ளோன் செய்யவும்

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### படி 2 மெய்நிகர் சூழலை உருவாக்கி செயல்படுத்தவும்

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ இப்போது கட்டளை வரியில் தொடக்கத்தில் (.venv)எனத் தோன்ற வேண்டும்—அதாவது நீங்கள் சூழலுக்குள் இருக்கிறீர்கள்.

### படி 3 சார்புகளை நிறுவவும்

```bash
pip install -r requirements.txt
```

பிரிவு 3-க்குச் செல்லவும்; அங்கு [API விசைகள்](#3-add-your-api-keys)

## 2. விருப்பம் B – VS Code Dev Container (Docker)

இந்தக் களஞ்சியத்தையும் பாடத்திட்டத்தையும் நாங்கள் [மேம்பாட்டுக் கன்டெய்னர்](https://containers.dev?WT.mc_id=academic-105485-koreyst) கொண்டு அமைத்துள்ளோம்; இதில் Python3, .NET, Node.js மற்றும் Java மேம்பாட்டை ஆதரிக்கும் Universal இயக்கச்சூழல் உள்ளது. இதற்கான உள்ளமைவு `devcontainer.json` கோப்பில் வரையறுக்கப்பட்டுள்ளது; அது இந்தக் களஞ்சியத்தின் மூல `.devcontainer/` கோப்புறையில் உள்ளது.

>**இதை ஏன் தேர்ந்தெடுக்க வேண்டும்?**
>Codespaces-இல் உள்ளதற்கு இணையான சூழல்; சார்புகளில் வேறுபாடு ஏற்படாது.

### படி 0 கூடுதல் அம்சங்களை நிறுவவும்

Docker Desktop – இது ```docker --version``` செயல்படுகிறதா என உறுதிப்படுத்தவும்.
VS Code Remote – Containers நீட்டிப்பு (ID: ms-vscode-remote.remote-containers).

### படி 1 களஞ்சியத்தை VS Code-இல் திறக்கவும்

கோப்பு ▸ கோப்புறையைத் திற… → generative-ai-for-beginners

VS Code .devcontainer-ஐக் கண்டறிந்து/ ஒரு அறிவிப்பைக் காட்டும்.

### படி 2 கன்டெய்னரில் மீண்டும் திறக்கவும்

“கன்டெய்னரில் மீண்டும் திற” என்பதைக் கிளிக் செய்யவும். Docker படிமத்தை உருவாக்கும் (முதல் முறை சுமார் 3 நிமிடங்கள்).
முனையக் கட்டளை வரி தோன்றும்போது, நீங்கள் கன்டெய்னருக்குள் இருப்பீர்கள்.

## 2. விருப்பம் C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) நிறுவுவதற்கான எளிய நிறுவி [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)மற்றும் Python, அத்துடன் சில தொகுப்புகளையும் நிறுவுகிறது.
Conda என்பது தொகுப்பு மேலாளர்; வெவ்வேறு Python [**மெய்நிகர் சூழல்கள்**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) மற்றும் தொகுப்புகளுக்கு இடையில் மாறுவதையும் அவற்றை அமைப்பதையும் இது எளிதாக்குகிறது. இதன் மூலம் கிடைக்காத தொகுப்புகளையும் நிறுவலாம் `pip`.

### படி 0 Miniconda-ஐ நிறுவவும்

இதிலுள்ள வழிமுறைகளைப் பின்பற்றவும்: [MiniConda நிறுவல் வழிகாட்டி](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) அதை அமைக்க.

```bash
conda --version
```

### படி 1 மெய்நிகர் சூழலை உருவாக்கவும்

புதிய சூழல் கோப்பை உருவாக்கவும் (*environment.yml*)கோப்பை. Codespaces-ஐப் பயன்படுத்தி தொடர்கிறீர்கள் என்றால், இதை `.devcontainer` அடைவுக்குள் உருவாக்கவும்; அதாவது `.devcontainer/environment.yml`.

### படி 2 உங்கள் சூழல் கோப்பை நிரப்பவும்

பின்வரும் குறியீட்டுத் துண்டை உங்கள்  `environment.yml`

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

### இல் சேர்க்கவும்

படி 3 உங்கள் Conda சூழலை உருவாக்கவும்/கீழே உள்ள கட்டளைகளை உங்கள் கட்டளை வரி

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

முனையத்தில் இயக்கவும் [ஏதேனும் சிக்கல்கள் ஏற்பட்டால்,](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) Conda சூழல்கள் வழிகாட்டியைப் பார்க்கவும்.

## 2. விருப்பம் D – பாரம்பரிய Jupyter / Jupyter Lab (உங்கள் உலாவியில்)

> **இது யாருக்கானது?**  
> பாரம்பரிய Jupyter இடைமுகத்தை விரும்புபவர்கள் அல்லது VS Code இல்லாமல் நோட்புக்குகளை இயக்க விரும்புபவர்கள்.  

### படி 1 Jupyter நிறுவப்பட்டுள்ளதா என்பதை உறுதிப்படுத்தவும்

Jupyter-ஐ உள்ளூரில் தொடங்க, முனையத்திற்குச் சென்று/கட்டளை வரியில் பாடத்திட்ட அடைவுக்குச் சென்று, பின்வருவதை இயக்கவும்:

```bash
jupyter notebook
```

அல்லது

```bash
jupyterhub
```

இது Jupyter நிகழ்வைத் தொடங்கும்; அதை அணுகுவதற்கான URL கட்டளை வரிச் சாளரத்தில் காட்டப்படும்.

URL-ஐ அணுகியதும், பாடத்திட்டத்தின் உள்ளடக்கத்தைப் பார்த்து எந்த `*.ipynb` கோப்பிற்கும் செல்லலாம். எடுத்துக்காட்டாக, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. உங்கள் API விசைகளைச் சேர்க்கவும்

எந்த வகையான பயன்பாட்டை உருவாக்கும்போதும் உங்கள் API விசைகளைப் பாதுகாப்பாக வைத்திருப்பது முக்கியம். API விசைகளை உங்கள் குறியீட்டில் நேரடியாகச் சேமிக்க வேண்டாம் எனப் பரிந்துரைக்கிறோம். அவற்றைப் பொது களஞ்சியத்தில் சேர்ப்பது பாதுகாப்புச் சிக்கல்களையும், தீங்கிழைக்கும் ஒருவர் அவற்றைப் பயன்படுத்தினால் தேவையற்ற செலவுகளையும் ஏற்படுத்தக்கூடும்.
உருவாக்குவது எப்படி என்பதற்கான படிப்படியான வழிகாட்டி இதோ: `.env` Python-க்கான கோப்பை உருவாக்கி, உங்கள் Microsoft Foundry Models சான்றுகளைச் சேர்க்கவும்:

> **குறிப்பு:** இந்த வழிகாட்டி [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [பாடம் 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) க்கு Python 3.11+ தேவை; மேலும் மாதிரி API விசைகளுக்குப் பதிலாக Microsoft Entra ID அங்கீகாரத்தைப் பயன்படுத்துகிறது. அந்தப் பாடத்திற்கான உள்ளூர் அமைப்பு வழிமுறைகளைப் பின்பற்றவும். முழுவதும் இணையமின்றிச் செயல்பட விரும்புகிறீர்களா? இதைப் பார்க்கவும்: [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **உங்கள் திட்ட அடைவுக்குச் செல்லவும்**: முனையம் அல்லது கட்டளை வரியைத் திறந்து, நீங்கள் `.env` கோப்பை உருவாக்க விரும்பும் உங்கள் திட்டத்தின் மூல அடைவுக்குச் செல்லவும்.

   ```bash
   cd path/to/your/project
   ```

2. **கோப்பை `.env` உருவாக்கவும்**: உங்களுக்குப் பிடித்த உரைத் திருத்தியைப் பயன்படுத்தி, பின்வரும் பெயரில் புதிய கோப்பை உருவாக்கவும்: `.env`. கட்டளை வரியைப் பயன்படுத்தினால், இதைப் பயன்படுத்தலாம்: `touch` (Unix-அடிப்படையிலான கணினிகளில்) அல்லது `echo` (Windows-இல்):

   Unix-அடிப்படையிலான கணினிகள்:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **கோப்பைத் `.env` திருத்தவும்**: உரைத் திருத்தியில் `.env` கோப்பைத் திறக்கவும் ((எ.கா., VS Code, Notepad++ அல்லது வேறு எந்தத் திருத்தியும்)). கோப்பில் பின்வரும் வரிகளைச் சேர்த்து, மாதிரி உரைகளை உங்கள் உண்மையான Microsoft Foundry திட்ட முடிப்புப் புள்ளி மற்றும் API விசையால் மாற்றவும்:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **கோப்பைச் சேமிக்கவும்**: மாற்றங்களைச் சேமித்து, உரைத் திருத்தியை மூடவும்.

5. **நிறுவவும் `python-dotenv`**: ஏற்கெனவே நிறுவவில்லை என்றால், இதை நிறுவ வேண்டும்: `python-dotenv` சூழல் மாறிகளை `.env` கோப்பிலிருந்து உங்கள் Python பயன்பாட்டில் ஏற்றும் தொகுப்பு. இதை இவ்வாறு நிறுவலாம்: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **உங்கள் Python ஸ்கிரிப்டில் சூழல் மாறிகளை ஏற்றவும்**: உங்கள் Python ஸ்கிரிப்டில், இதைப் பயன்படுத்தவும்: `python-dotenv` தொகுப்பைப் பயன்படுத்தி, சூழல் மாறிகளை `.env` கோப்பிலிருந்து ஏற்றவும்:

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

அவ்வளவுதான்! நீங்கள் வெற்றிகரமாக `.env` கோப்பை உருவாக்கி, அதில் Microsoft Foundry Models சான்றுகளைச் சேர்த்து, அவற்றை உங்கள் Python பயன்பாட்டில் ஏற்றியுள்ளீர்கள்.

🔐 .env கோப்பை ஒருபோதும் கமிட் செய்ய வேண்டாம்—அது ஏற்கெனவே .gitignore-இல் உள்ளது.
வழங்குநருக்கான முழு வழிமுறைகள் இங்கே உள்ளன: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. அடுத்து என்ன?

| நான் செய்ய விரும்புவது…          | செல்ல வேண்டிய இடம்…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| பாடம் 1-ஐத் தொடங்கவும்      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM வழங்குநரை அமைக்கவும் | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| மற்ற கற்றலாளர்களைச் சந்திக்கவும் | [எங்கள் Discord-இல் இணையவும்](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. சிக்கல் தீர்த்தல்

| அறிகுறி                                   | தீர்வு                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python-ஐ PATH-இல் சேர்க்கவும் அல்லது நிறுவிய பின் முனையத்தை மீண்டும் திறக்கவும்            |
| `pip` wheels உருவாக்க முடியவில்லை (Windows)       | `pip install --upgrade pip setuptools wheel` பின்னர் மீண்டும் முயற்சிக்கவும்.        |
| `ModuleNotFoundError: dotenv`             | இயக்கவும் `pip install -r requirements.txt` (env நிறுவப்படவில்லை).   |
| Docker உருவாக்கம் தோல்வியடைகிறது *இடம் இல்லை*        | Docker Desktop ▸ *அமைப்புகள்* ▸ *வளங்கள்* → வட்டு அளவை அதிகரிக்கவும். |
| VS Code மீண்டும் திறக்கச் சொல்லிக்கொண்டே இருக்கிறது         | இரண்டு விருப்பங்களையும் செயல்படுத்தியிருக்கலாம்; ஒன்றைத் தேர்ந்தெடுக்கவும்: (venv **அல்லது** கன்டெய்னர்)|
| OpenAI 401 / 429 பிழைகள்                   | சரிபார்க்கவும்: `OPENAI_API_KEY` மதிப்பு / கோரிக்கை விகித வரம்புகள்.             |
| Conda-ஐப் பயன்படுத்தும்போது பிழைகள்                        | Microsoft AI நூலகங்களை நிறுவவும் `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->