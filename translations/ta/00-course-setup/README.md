# இந்தப் பாடநெறியைத் தொடங்குதல்

இந்தப் பாடநெறியைத் தொடங்கி, உருவாக்கும் AI மூலம் எதை உருவாக்க உங்களுக்கு உத்வேகம் கிடைக்கிறது என்பதைப் பார்க்க நீங்கள் ஆர்வமாக உள்ளோம்!

நீங்கள் வெற்றிகரமாகத் தொடங்குவதற்கு, அமைவு படிகள், தொழில்நுட்பத் தேவைகள், தேவைப்பட்டால் உதவி எங்கே பெறுவது ஆகியவற்றை இந்தப் பக்கம் விளக்குகிறது.

## அமைவு படிகள்

இந்தப் பாடநெறியைத் தொடங்க, பின்வரும் படிகளை நிறைவேற்ற வேண்டும்.

### 1. இந்த Repo-வை Fork செய்யுங்கள்

[இந்த முழு repo-வையும் Fork செய்யுங்கள்](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) உங்கள் சொந்த GitHub கணக்கில், எந்தக் குறியீட்டையும் மாற்றவும் சவால்களை நிறைவேற்றவும். மேலும், [star (🌟) இந்த repo-வை](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) எளிதாகக் கண்டறியவும் தொடர்புடைய repo-களைக் கண்டறியவும்.

### 2. Codespace உருவாக்குங்கள்

குறியீட்டை இயக்கும்போது சார்புநிலைச் சிக்கல்களைத் தவிர்க்க, இந்தப் பாடநெறியை [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

உங்கள் fork-இல்: **Code -> Codespaces -> main-இல் புதியது**

![Codespace உருவாக்குவதற்கான பொத்தான்களைக் காட்டும் உரையாடல் பெட்டி](../../../translated_images/ta/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI எடுத்துக்காட்டுகளுக்கான ரகசியத்தைச் சேர்க்கவும்

1. ⚙️ கியர் ஐகான் -> கட்டளைத் தட்டு-> Codespaces : பயனர் ரகசியத்தை நிர்வகி -> புதிய ரகசியத்தைச் சேர்க்கவும்.
2. பெயர் OPENAI_API_KEY, உங்கள் விசையை ஒட்டி, Save செய்யவும்.

இதற்கு [பாடம் 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), இந்த API விசைப் படியைத் தவிர்க்கவும். இதன் Python மற்றும் .NET மாதிரிகள் Foundry திட்டத்துடன் Microsoft Entra ID உள்நுழைவைப் பயன்படுத்துகின்றன. Python 3.12+ உட்பட, அந்தப் பாடத்திற்கான சார்புநிலை மற்றும் சூழல் அமைவு வழிமுறைகளைப் பின்பற்றவும் (3.14.11 பரிந்துரைக்கப்படுகிறது) அல்லது .NET 8 SDK அல்லது அதற்குப் பிந்தைய பதிப்பைப் பயன்படுத்தவும்.

### 3. அடுத்து என்ன?

| நான் விரும்புவது…          | செல்ல…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| பாடம் 1-ஐத் தொடங்கு      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| இணையமின்றிப் பணி செய்        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM வழங்குநரை அமை | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| மற்ற கற்பவர்களைச் சந்தி | [எங்கள் Discord-இல் இணையுங்கள்](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## பிழைத்திருத்தம்


| அறிகுறி                                   | தீர்வு                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| கண்டெய்னர் உருவாக்கம் நின்றுவிட்டது > 10 நிமிடம்            | **Codespaces ➜ “கண்டெய்னரை மீண்டும் உருவாக்கு””**                            |
| `python: command not found`               | Terminal இணைக்கப்படவில்லை; இதைக் கிளிக் செய்யுங்கள் **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI-இலிருந்து            | தவறானது / காலாவதியானது `OPENAI_API_KEY`                                |
| VS Code-இல் “Dev container mounting…” என்று காட்டுகிறது   | உலாவிப் பக்கத்தைப் புதுப்பிக்கவும்—சில நேரங்களில் Codespaces இணைப்பை இழக்கக்கூடும்   |
| Notebook kernel காணவில்லை                   | Notebook மெனு ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix அடிப்படையிலான கணினிகள்:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **இதைத் திருத்தவும் `.env` கோப்பு**: திறக்கவும் `.env` கோப்பை உரைத் திருத்தியில் (எ.கா., VS Code, Notepad++ அல்லது வேறு ஏதேனும் திருத்தி). உண்மையான Microsoft Foundry Models endpoint மற்றும் key-ஐப் பயன்படுத்தி இடம்காட்டிகளை மாற்றி, பின்வரும் வரிகளை கோப்பில் சேர்க்கவும் (பார்க்கவும் [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) இவற்றைப் பெறுவது எப்படி என்பதை):

   > **குறிப்பு:** பயன்படுத்தவும் [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) வழங்கப்படும் மாடல்களுக்கு. [பாடம் 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) மாடல் API விசைகளுக்குப் பதிலாக Microsoft Entra ID-ஐப் பயன்படுத்துகிறது; அந்தப் பாடத்திற்கான அமைவு வழிமுறைகளைப் பின்பற்றவும்.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **கோப்பைச் சேமிக்கவும்**: மாற்றங்களைச் சேமித்து உரைத் திருத்தியை மூடவும்.

5. **நிறுவவும் `python-dotenv`**: ஏற்கெனவே நிறுவவில்லை என்றால், இதை நிறுவ வேண்டும் `python-dotenv` சூழல் மாறிகளை இதிலிருந்து ஏற்றுவதற்கான package `.env` கோப்பை உங்கள் Python பயன்பாட்டில். இதை இவ்வாறு நிறுவலாம் `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **உங்கள் Python ஸ்கிரிப்டில் சூழல் மாறிகளை ஏற்றுதல்**: உங்கள் Python ஸ்கிரிப்டில், இதைப் பயன்படுத்தவும் `python-dotenv` சூழல் மாறிகளை இதிலிருந்து ஏற்றுவதற்கான package `.env` கோப்பு:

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

அவ்வளவுதான்! வெற்றிகரமாக உருவாக்கிவிட்டீர்கள் `.env` கோப்பை உருவாக்கி, Microsoft Foundry Models சான்றுகளைச் சேர்த்து, அவற்றை உங்கள் Python பயன்பாட்டில் ஏற்றியுள்ளீர்கள்.

## உங்கள் கணினியில் உள்ளூரில் இயக்குவது எப்படி

Python எடுத்துக்காட்டுகளை உள்ளூரில் இயக்க, [Python 3.14.11-ஐ நிறுவி](https://www.python.org/downloads/release/python-31411/) உள்ளூர் அமைவு வழிகாட்டியைப் [பின்பற்றவும்](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 என்பது இந்தப் பாடநெறிக்கான குறைந்தபட்சப் பதிப்பாகும். பாடம் 17-க்கு தனித்த சார்புநிலைகள் உள்ளன; அதன் .NET மாற்று முறைக்கு .NET 8 SDK அல்லது அதற்குப் பிந்தைய பதிப்பு தேவை.

பின்னர் repo-வைப் பயன்படுத்த, அதை clone செய்ய வேண்டும்:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

எல்லா கோப்புகளையும் பெற்றதும், நீங்கள் தொடங்கலாம்!

## விருப்பத்தேர்வு படிகள்

### Miniconda-வை நிறுவுதல்

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) நிறுவுவதற்கான எளிய நிறுவி [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python மற்றும் சில package-களையும்.
Conda என்பது package மேலாளர். வெவ்வேறு Python மெய்நிகர் சூழல்களையும் [**மெய்நிகர் சூழல்கள்**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) package-களையும் எளிதாக அமைக்கவும் அவற்றுக்கிடையே மாறவும் இது உதவுகிறது. இதன் மூலம் கிடைக்காத package-களை நிறுவவும் இது பயனுள்ளதாக இருக்கும் `pip`.

இதனை அமைக்க, [MiniConda நிறுவல் வழிகாட்டியைப்](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) பின்பற்றலாம்.

Miniconda-வை நிறுவியதும், ஏற்கெனவே செய்யவில்லை என்றால் [repo-வை](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (நீங்கள் clone செய்ய வேண்டும்)

வழங்கப்பட்டுள்ள `.devcontainer/environment.yml` கோப்பைப் பயன்படுத்தவும். இது Conda-வின்
சேனலில் கிடைக்கும் சமீபத்திய Python `defaults` 3.14 patch பதிப்பைத் தேர்ந்தெடுக்கிறது:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda வெளியீடுகள் Python.org-ஐ விடத் தாமதமாகலாம். துல்லியமான Python 3.14.11 வெளியீட்டைப் பயன்படுத்த,
இலக்குமுறையான Python விருப்பத்தைப் பின்பற்றவும் [உள்ளூர் அமைவு வழிகாட்டியில்](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
தனித்த தேவைகள் கோப்பு கொண்ட பாடத்திற்கு, தனி சூழலை உருவாக்கி
SDK தொகுப்புகளைக் கலக்காமல், அந்தத் தேவைகளை நிறுவவும்.

அது முடிந்ததும், உங்கள் கட்டளை வரியில் கீழே உள்ள கட்டளைகளை இயக்கி Conda சூழலை உருவாக்கலாம்/முனையத்தில்

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

பிரச்சினைகள் ஏற்பட்டால், [Conda சூழல்கள் வழிகாட்டியைப்](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) பார்க்கவும்.

### Python ஆதரவு நீட்டிப்புடன் Visual Studio Code-ஐப் பயன்படுத்துதல்

இந்தப் பாடநெறிக்கு, [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) திருத்தியையும், நிறுவப்பட்டுள்ள [Python ஆதரவு நீட்டிப்பையும்](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) பயன்படுத்தப் பரிந்துரைக்கிறோம். இருப்பினும், இது ஒரு பரிந்துரை மட்டுமே; கட்டாயத் தேவை அல்ல

> **குறிப்பு**: VS Code-இல் பாடநெறி repo-வைத் திறப்பதன் மூலம், திட்டத்தை ஒரு கண்டெய்னருக்குள் அமைக்கலாம். இதற்குக் காரணம் பாடநெறி repo-வில் உள்ள [சிறப்பு `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) அடைவு. இதைப் பற்றி பின்னர் மேலும் பார்க்கலாம்.

> **குறிப்பு**: நீங்கள் VS Code-இல் அடைவை clone செய்து திறந்ததும், Python ஆதரவு நீட்டிப்பை நிறுவுமாறு அது தானாகவே பரிந்துரைக்கும்.

> **குறிப்பு**: repo-வை ஒரு கண்டெய்னரில் மீண்டும் திறக்குமாறு VS Code பரிந்துரைத்தால், உள்ளூரில் நிறுவப்பட்ட Python பதிப்பைப் பயன்படுத்த அந்தக் கோரிக்கையை நிராகரிக்கவும்.

### உலாவியில் Jupyter-ஐப் பயன்படுத்துதல்

இதையும் பயன்படுத்தி திட்டத்தில் பணியாற்றலாம் [Jupyter சூழலில்](https://jupyter.org?WT.mc_id=academic-105485-koreyst) உங்கள் உலாவியிலேயே. Classic Jupyter மற்றும் [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) தானியங்கி நிறைவு, குறியீடு சிறப்பித்துக் காட்டுதல் போன்ற அம்சங்களுடன் மிகவும் வசதியான மேம்பாட்டுச் சூழலை வழங்குகின்றன.

Jupyter-ஐ உள்ளூரில் தொடங்க, முனையத்திற்குச் செல்லவும்/கட்டளை வரியில் பாடநெறி அடைவுக்குச் சென்று இதை இயக்கவும்:

```bash
jupyter notebook
```

அல்லது

```bash
jupyterhub
```

இது Jupyter நிகழ்வைத் தொடங்கும்; அதை அணுகுவதற்கான URL கட்டளை வரி சாளரத்தில் காட்டப்படும்.

URL-ஐ அணுகியதும், பாடநெறியின் உள்ளடக்கத் திட்டத்தைப் பார்த்து, எந்த `*.ipynb` கோப்பிற்கும் செல்லலாம். எடுத்துக்காட்டாக, `08-building-search-applications/python/oai-solution.ipynb`.

### கண்டெய்னரில் இயக்குதல்

உங்கள் கணினி அல்லது Codespace-இல் அனைத்தையும் அமைப்பதற்கு மாற்றாக, [கண்டெய்னரை](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)பயன்படுத்தலாம். பாடநெறி repo-வில் உள்ள சிறப்பு `.devcontainer` கோப்புறை, VS Code மூலம் திட்டத்தை ஒரு கண்டெய்னருக்குள் அமைக்க உதவுகிறது. Codespaces-க்கு வெளியே இதற்கு Docker-ஐ நிறுவ வேண்டும்; உண்மையில், இதற்கு ஓரளவு முயற்சி தேவை. எனவே கண்டெய்னர்களுடன் பணியாற்றிய அனுபவம் உள்ளவர்களுக்கு மட்டுமே இதைப் பரிந்துரைக்கிறோம்.

GitHub Codespaces-ஐப் பயன்படுத்தும்போது உங்கள் API விசைகளைப் பாதுகாப்பாக வைத்திருக்கச் சிறந்த வழிகளில் ஒன்று Codespace Secrets-ஐப் பயன்படுத்துவதாகும். மேலும் அறிய, [Codespaces ரகசியங்கள் மேலாண்மை](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) வழிகாட்டியைப் பின்பற்றவும்.


## பாடங்களும் தொழில்நுட்பத் தேவைகளும்

இந்தப் பாடநெறியில் உருவாக்கும் AI கருத்துகளை விளக்கும் “Learn” பாடங்களும், செய்முறை குறியீட்டு எடுத்துக்காட்டுகளைக் கொண்ட “Build” பாடங்களும் உள்ளன. அவை இரண்டிலும் **Python** மற்றும் **TypeScript** இயன்ற இடங்களில் பயன்படுத்தப்படுகின்றன.

குறியீட்டுப் பாடங்களுக்கு, Microsoft Foundry-இல் Azure OpenAI-ஐப் பயன்படுத்துகிறோம். உங்களுக்கு Azure சந்தாவும் API விசையும் தேவைப்படும். அணுகல் திறந்துள்ளது—விண்ணப்பிக்க வேண்டியதில்லை—எனவே நீங்கள் [Microsoft Foundry வளத்தை உருவாக்கி ஒரு மாடலைப் பயன்படுத்த](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) உங்கள் endpoint மற்றும் key-ஐப் பெறலாம்.

ஒவ்வொரு குறியீட்டுப் பாடத்திலும் ஒரு `README.md` கோப்பும் உள்ளது; எதையும் இயக்காமல் அதிலுள்ள குறியீட்டையும் வெளியீடுகளையும் பார்க்கலாம்.

## முதல் முறையாக Azure OpenAI சேவையைப் பயன்படுத்துதல்

Azure OpenAI சேவையை முதன்முறையாகப் பயன்படுத்துகிறீர்கள் என்றால், இதற்கான வழிகாட்டியைப் பின்பற்றவும் [Azure OpenAI சேவை வளத்தை உருவாக்கிப் பயன்படுத்தவும்.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## முதல் முறையாக OpenAI API-ஐப் பயன்படுத்துதல்

OpenAI API-ஐ முதன்முறையாகப் பயன்படுத்துகிறீர்கள் என்றால், இதற்கான வழிகாட்டியைப் பின்பற்றவும் [Interface-ஐ உருவாக்கிப் பயன்படுத்தவும்.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## மற்ற கற்பவர்களைச் சந்திக்கவும்

எங்கள் அதிகாரப்பூர்வ [AI Community Discord சேவையகத்தில்](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) மற்ற கற்பவர்களைச் சந்திக்க சேனல்களை உருவாக்கியுள்ளோம். உருவாக்கும் AI-யில் தங்கள் திறனை மேம்படுத்த விரும்பும் ஒத்த எண்ணமுள்ள தொழில்முனைவோர், உருவாக்குநர்கள், மாணவர்கள் மற்றும் பிறருடன் தொடர்புகளை ஏற்படுத்த இது சிறந்த வழியாகும்.

[![Discord சேனலில் இணையுங்கள்](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

கற்பவர்களுக்கு உதவத் திட்டக் குழுவும் இந்த Discord சேவையகத்தில் இருக்கும்.

## பங்களிக்கவும்

இந்தப் பாடநெறி திறந்த மூல முயற்சியாகும். மேம்படுத்த வேண்டிய இடங்களையோ சிக்கல்களையோ கண்டால், தயவுசெய்து [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) உருவாக்கவும் அல்லது [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

பதிவு செய்யவும். திட்டக் குழு எல்லாப் பங்களிப்புகளையும் கண்காணிக்கும். திறந்த மூலத் திட்டங்களுக்குப் பங்களிப்பது, உருவாக்கும் AI துறையில் உங்கள் தொழில்வாழ்க்கையை வளர்த்துக்கொள்ளச் சிறந்த வழியாகும்.

பெரும்பாலான பங்களிப்புகளுக்கு, பங்களிப்பாளர் உரிம ஒப்பந்தத்தில் நீங்கள் ஒப்புக்கொள்ள வேண்டும் (CLA) அதாவது, உங்கள் பங்களிப்பைப் பயன்படுத்துவதற்கான உரிமைகளை எங்களுக்கு வழங்க உங்களுக்கு உரிமை உண்டு என்றும், உண்மையிலேயே அவற்றை வழங்குகிறீர்கள் என்றும் அறிவிப்பதாகும். விவரங்களுக்கு, இதைப் பார்வையிடவும் [CLA, பங்களிப்பாளர் உரிம ஒப்பந்த இணையதளம்](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

முக்கியம்: இந்த repo-வில் உள்ள உரையை மொழிபெயர்க்கும்போது, இயந்திர மொழிபெயர்ப்பைப் பயன்படுத்த வேண்டாம். மொழிபெயர்ப்புகளைச் சமூகத்தினர் சரிபார்ப்பார்கள். எனவே, உங்களுக்குத் தேர்ச்சி உள்ள மொழிகளில் மட்டுமே மொழிபெயர்க்க முன்வரவும்.

நீங்கள் pull request சமர்ப்பிக்கும்போது, CLA தேவைப்படுகிறதா என்பதை CLA-bot தானாகக் கண்டறிந்து, PR-ஐ அதற்கேற்ப குறியிடும் (எ.கா., லேபிள், கருத்து). Bot வழங்கும் வழிமுறைகளைப் பின்பற்றவும். எங்கள் CLA-ஐப் பயன்படுத்தும் எல்லா repo-களிலும் இதை ஒருமுறை மட்டுமே செய்ய வேண்டும்.

இந்தத் திட்டம் ஏற்றுக்கொண்டுள்ளது [Microsoft திறந்த மூல நடத்தை விதிமுறைகளை](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). மேலும் தகவலுக்கு, நடத்தை விதிமுறைகள் தொடர்பான FAQ-ஐப் படிக்கவும் அல்லது தொடர்புகொள்ளவும் [opencode-க்கு மின்னஞ்சல் அனுப்பவும்](mailto:opencode@microsoft.com) கூடுதல் கேள்விகள் அல்லது கருத்துகள் இருந்தால்.

## தொடங்குவோம்

இந்தப் பாடநெறியை நிறைவு செய்ய வேண்டிய படிகளை இப்போது முடித்துவிட்டீர்கள். ஆகவே, இதற்கான ஓர் [உருவாக்கும் AI மற்றும் LLM-களுக்கான அறிமுகத்துடன் தொடங்குவோம்.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->