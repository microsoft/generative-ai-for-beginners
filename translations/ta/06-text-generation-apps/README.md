# உரை உருவாக்கும் பயன்பாடுகளை உருவாக்குதல்

[![உரை உருவாக்கும் பயன்பாடுகளை உருவாக்குதல்](../../../translated_images/ta/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(இந்தப் பாடத்தின் காணொளியைக் காண மேலே உள்ள படத்தைக் கிளிக் செய்யவும்)_

இந்தப் பாடத்திட்டத்தில் இதுவரை, தூண்டுரைகள் போன்ற அடிப்படைக் கருத்துகளும், "தூண்டுரை பொறியியல்" எனப்படும் ஒரு முழுத் துறையும் இருப்பதைப் பார்த்தீர்கள். ChatGPT, Office 365, Microsoft Power Platform உள்ளிட்ட பல கருவிகள், செயல்களை நிறைவேற்ற தூண்டுரைகளைப் பயன்படுத்த உதவுகின்றன.

இத்தகைய அனுபவத்தை ஒரு பயன்பாட்டில் சேர்க்க, தூண்டுரைகள், நிறைவாக்கங்கள் போன்ற கருத்துகளைப் புரிந்துகொண்டு, பயன்படுத்த ஒரு நூலகத்தையும் தேர்ந்தெடுக்க வேண்டும். அதைத்தான் இந்த அத்தியாயத்தில் கற்றுக்கொள்வீர்கள்.

## அறிமுகம்

இந்த அத்தியாயத்தில் நீங்கள்:

- openai நூலகம் மற்றும் அதன் அடிப்படைக் கருத்துகளைப் பற்றிக் கற்றுக்கொள்வீர்கள்.
- openai பயன்படுத்தி உரை உருவாக்கும் பயன்பாட்டை உருவாக்குவீர்கள்.
- உரை உருவாக்கும் பயன்பாட்டை உருவாக்க தூண்டுரை, temperature, tokens போன்ற கருத்துகளை எவ்வாறு பயன்படுத்துவது என்பதைப் புரிந்துகொள்வீர்கள்.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தின் முடிவில் உங்களால்:

- உரை உருவாக்கும் பயன்பாடு என்றால் என்ன என்பதை விளக்க முடியும்.
- openai பயன்படுத்தி உரை உருவாக்கும் பயன்பாட்டை உருவாக்க முடியும்.
- வெவ்வேறு வெளியீடுகளைப் பெற, அதிகமாகவோ குறைவாகவோ tokens பயன்படுத்தவும் temperature-ஐ மாற்றவும் உங்கள் பயன்பாட்டை உள்ளமைக்க முடியும்.

## உரை உருவாக்கும் பயன்பாடு என்றால் என்ன?

பொதுவாக நீங்கள் ஒரு பயன்பாட்டை உருவாக்கும்போது, அதில் பின்வருபவை போன்ற ஒரு இடைமுகம் இருக்கும்:

- கட்டளை அடிப்படையிலானது. Console பயன்பாடுகளில் நீங்கள் ஒரு கட்டளையைத் தட்டச்சு செய்தால், அது ஒரு பணியைச் செய்கிறது. எடுத்துக்காட்டாக, `git` ஒரு கட்டளை அடிப்படையிலான பயன்பாடு.
- பயனர் இடைமுகம் (UI). சில பயன்பாடுகளில் வரைகலை பயனர் இடைமுகங்கள் (GUIs) உள்ளன; அவற்றில் நீங்கள் பொத்தான்களைக் கிளிக் செய்யலாம், உரையை உள்ளிடலாம், விருப்பங்களைத் தேர்ந்தெடுக்கலாம் மற்றும் பலவற்றைச் செய்யலாம்.

### Console மற்றும் UI பயன்பாடுகளுக்கு வரம்புகள் உள்ளன

நீங்கள் கட்டளையைத் தட்டச்சு செய்யும் கட்டளை அடிப்படையிலான பயன்பாட்டுடன் இதை ஒப்பிடுங்கள்:

- **வரம்புக்குட்பட்டது**. எந்தவொரு கட்டளையையும் தட்டச்சு செய்ய முடியாது; பயன்பாடு ஆதரிக்கும் கட்டளைகளை மட்டுமே பயன்படுத்த முடியும்.
- **மொழி சார்ந்தது**. சில பயன்பாடுகள் பல மொழிகளை ஆதரிக்கின்றன. ஆனால் கூடுதல் மொழி ஆதரவைச் சேர்க்க முடிந்தாலும், இயல்பாக பயன்பாடு ஒரு குறிப்பிட்ட மொழிக்காகவே உருவாக்கப்படுகிறது.

### உரை உருவாக்கும் பயன்பாடுகளின் நன்மைகள்

அப்படியானால் உரை உருவாக்கும் பயன்பாடு எவ்வாறு வேறுபடுகிறது?

உரை உருவாக்கும் பயன்பாட்டில் உங்களுக்கு அதிக நெகிழ்வுத்தன்மை உள்ளது; குறிப்பிட்ட கட்டளைகளுக்கோ ஒரு குறிப்பிட்ட உள்ளீட்டு மொழிக்கோ நீங்கள் கட்டுப்பட வேண்டியதில்லை. மாறாக, பயன்பாட்டுடன் தொடர்புகொள்ள இயல்பான மொழியைப் பயன்படுத்தலாம். மற்றொரு நன்மை என்னவென்றால், ஏராளமான தகவல்களைக் கொண்டு பயிற்சியளிக்கப்பட்ட தரவு மூலத்துடன் நீங்கள் தொடர்புகொள்கிறீர்கள்; பாரம்பரிய பயன்பாடோ தரவுத்தளத்தில் உள்ளவற்றுக்கு மட்டுமே வரம்புக்குட்பட்டதாக இருக்கலாம்.

### உரை உருவாக்கும் பயன்பாட்டைக் கொண்டு நான் என்ன உருவாக்கலாம்?

நீங்கள் பலவற்றை உருவாக்கலாம். எடுத்துக்காட்டாக:

- **ஒரு உரையாடல் bot**. உங்கள் நிறுவனம் மற்றும் அதன் தயாரிப்புகள் போன்ற தலைப்புகள் குறித்த கேள்விகளுக்குப் பதிலளிக்கும் உரையாடல் bot ஒரு சிறந்த தேர்வாக இருக்கலாம்.
- **உதவியாளர்**. உரையைச் சுருக்குதல், உரையிலிருந்து நுண்ணறிவுகளைப் பெறுதல், சுயவிவரக் குறிப்புகள் போன்ற உரைகளை உருவாக்குதல் உள்ளிட்ட பணிகளில் LLMs சிறப்பாகச் செயல்படுகின்றன.
- **நிரலாக்க உதவியாளர்**. நீங்கள் பயன்படுத்தும் மொழி மாதிரியைப் பொறுத்து, நிரல் எழுத உதவும் ஒரு நிரலாக்க உதவியாளரை உருவாக்கலாம். எடுத்துக்காட்டாக, நிரல் எழுத உதவ GitHub Copilot போன்ற தயாரிப்பையும் ChatGPT-ஐயும் பயன்படுத்தலாம்.

## நான் எவ்வாறு தொடங்குவது?

நீங்கள் ஒரு LLM உடன் ஒருங்கிணைக்க வழி கண்டறிய வேண்டும். பொதுவாக அதற்குப் பின்வரும் இரண்டு அணுகுமுறைகள் உள்ளன:

- API பயன்படுத்துதல். இதில் உங்கள் தூண்டுரையுடன் இணையக் கோரிக்கைகளை உருவாக்கி, உருவாக்கப்பட்ட உரையைப் பெறுவீர்கள்.
- நூலகத்தைப் பயன்படுத்துதல். நூலகங்கள் API அழைப்புகளை உள்ளடக்கி, அவற்றைப் பயன்படுத்துவதை எளிதாக்குகின்றன.

## நூலகங்கள்/SDKs

LLMs உடன் பணிபுரியப் பரவலாக அறியப்பட்ட சில நூலகங்கள் உள்ளன:

- **openai**, இந்த நூலகம் உங்கள் மாதிரியுடன் இணைவதையும் தூண்டுரைகளை அனுப்புவதையும் எளிதாக்குகிறது.

அடுத்து, மேலும் உயர்நிலையில் செயல்படும் நூலகங்களும் உள்ளன:

- **Langchain**. Langchain பரவலாக அறியப்பட்ட நூலகம்; இது Python-ஐ ஆதரிக்கிறது.
- **Semantic Kernel**. Semantic Kernel என்பது Microsoft வழங்கும் நூலகம்; இது C#, Python மற்றும் Java மொழிகளை ஆதரிக்கிறது.

## openai பயன்படுத்தும் முதல் பயன்பாடு

நமது முதல் பயன்பாட்டை எவ்வாறு உருவாக்குவது, எந்த நூலகங்கள் தேவை, எவ்வளவு வேலை தேவை போன்றவற்றைப் பார்ப்போம்.

### openai-ஐ நிறுவுதல்

OpenAI அல்லது Azure OpenAI உடன் தொடர்புகொள்ள பல நூலகங்கள் உள்ளன. C#, Python, JavaScript, Java உள்ளிட்ட பல நிரலாக்க மொழிகளையும் பயன்படுத்தலாம். நாங்கள் தேர்ந்தெடுத்துள்ள `openai` Python நூலகத்தை நிறுவ `pip` பயன்படுத்துவோம்.

```bash
pip install openai
```

### ஒரு வளத்தை உருவாக்குதல்

நீங்கள் பின்வரும் படிகளைச் செய்ய வேண்டும்:

- Azure-இல் ஒரு கணக்கை உருவாக்கவும் [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI-க்கான அணுகலைப் பெறவும். இதற்குச் செல்லவும்: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) பின்னர் அணுகலைக் கோரவும்.

  > [!NOTE]
  > இதை எழுதும் நேரத்தில், Azure OpenAI-க்கான அணுகலைப் பெற நீங்கள் விண்ணப்பிக்க வேண்டும்.

- Python-ஐ நிறுவவும் <https://www.python.org/>
- ஒரு Azure OpenAI Service வளத்தை உருவாக்கியிருக்க வேண்டும். அதற்கான வழிகாட்டியைப் பார்க்கவும்: [வளத்தை உருவாக்குதல்](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API விசையையும் endpoint-ஐயும் கண்டறிதல்

இப்போது உங்கள் `openai` நூலகத்திற்கு எந்த API விசையைப் பயன்படுத்த வேண்டும் என்று தெரிவிக்க வேண்டும். API விசையைக் கண்டறிய, உங்கள் Azure OpenAI வளத்தின் "Keys and Endpoint" பகுதிக்குச் சென்று "Key 1" மதிப்பை நகலெடுக்கவும்.

![Azure Portal-இல் உள்ள Keys and Endpoint வளப் பலகம்](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

இந்தத் தகவலை நகலெடுத்துவிட்டதால், அதை நூலகங்கள் பயன்படுத்துமாறு அறிவுறுத்துவோம்.

> [!NOTE]
> உங்கள் API விசையை நிரலிலிருந்து தனியாக வைத்திருப்பது நல்லது. சூழல் மாறிகளைப் பயன்படுத்தி இதைச் செய்யலாம்.
>
> - சூழல் மாறியான `OPENAI_API_KEY` என்பதை உங்கள் API விசையாக அமைக்கவும்.
>   `export OPENAI_API_KEY='sk-...'`

### Azure உள்ளமைவை அமைத்தல்

நீங்கள் Azure OpenAI-ஐப் பயன்படுத்தினால் (இப்போது Microsoft Foundry-இன் ஒரு பகுதி), உள்ளமைவை எவ்வாறு அமைப்பது என்பது இங்கே கொடுக்கப்பட்டுள்ளது. Azure OpenAI-இன் `OpenAI` endpoint-ஐ நோக்கி அமைக்கப்பட்ட நிலையான `/openai/v1/` client-ஐப் பயன்படுத்துகிறோம்; இது Responses API உடன் செயல்படும், இதற்கு `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

மேலே நாம் பின்வருவனவற்றை அமைக்கிறோம்:

- `api_key`, இது Azure Portal அல்லது Microsoft Foundry portal-இல் காணப்படும் உங்கள் API விசை.
- `base_url`, இது உங்கள் Foundry வள endpoint; இதன் இறுதியில் `/openai/v1/` சேர்க்கப்பட்டுள்ளது. நிலையான v1 endpoint, OpenAI மற்றும் Azure OpenAI இரண்டிலும் `api_version` மேலாண்மை இன்றிச் செயல்படுகிறது.

> [!NOTE] > `os.environ` சூழல் மாறிகளைப் படிக்கிறது. இதைப் பயன்படுத்தி `AZURE_OPENAI_API_KEY` மற்றும் `AZURE_OPENAI_ENDPOINT`போன்ற சூழல் மாறிகளைப் படிக்கலாம். இந்தச் சூழல் மாறிகளை உங்கள் terminal-இல் அல்லது இது போன்ற நூலகத்தைப் பயன்படுத்தி அமைக்கவும்: `dotenv`.

## உரையை உருவாக்குதல்

உரையை உருவாக்க, Responses API-ஐ `responses.create` முறை மூலம் பயன்படுத்தலாம். இதோ ஓர் எடுத்துக்காட்டு:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

மேலே உள்ள நிரலில், ஒரு response-ஐ உருவாக்கி, பயன்படுத்த விரும்பும் மாதிரியையும் தூண்டுரையையும் வழங்குகிறோம். பின்னர் உருவாக்கப்பட்ட உரையை இதன் மூலம் அச்சிடுகிறோம்: `response.output_text`.

### பல சுற்று உரையாடல்கள்

Responses API, ஒரு சுற்று உரை உருவாக்கத்திற்கும் பல சுற்று உரையாடல் bot-களுக்கும் ஏற்றது. உரையாடலை உருவாக்க, செய்திகளின் பட்டியலை `input` என்பதில் வழங்குகிறீர்கள்:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

இந்தச் செயல்பாட்டைப் பற்றி வரவிருக்கும் அத்தியாயத்தில் மேலும் காணலாம்.

## பயிற்சி - உங்கள் முதல் உரை உருவாக்கும் பயன்பாடு

openai-ஐ எவ்வாறு அமைத்து உள்ளமைப்பது என்பதைக் கற்றுக்கொண்டோம். இப்போது உங்கள் முதல் உரை உருவாக்கும் பயன்பாட்டை உருவாக்கலாம். அதற்கு இந்தப் படிகளைப் பின்பற்றவும்:

1. ஒரு மெய்நிகர் சூழலை உருவாக்கி openai-ஐ நிறுவவும்:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > நீங்கள் Windows பயன்படுத்தினால், `venv\Scripts\activate` என்பதற்குப் பதிலாக இதைத் தட்டச்சு செய்யவும்: `source venv/bin/activate`.

   > [!NOTE]
   > உங்கள் Azure OpenAI விசையைக் கண்டறிய இதற்குச் செல்லவும்: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) பின்னர் இதைத் தேடவும்: `Open AI` அதைத் தொடர்ந்து இதைத் தேர்ந்தெடுக்கவும்: `Open AI resource` பின்னர் இதைத் தேர்ந்தெடுத்து, `Keys and Endpoint` இதன் `Key 1` மதிப்பை நகலெடுக்கவும்.

1. ஒரு _app.py_ கோப்பை உருவாக்கி, அதில் பின்வரும் நிரலைச் சேர்க்கவும்:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > நீங்கள் சாதாரண OpenAI-ஐப் பயன்படுத்தினால் (Azure அல்ல), இதைப் பயன்படுத்தவும்: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (இதுவின்றி: `base_url`) மேலும், deployment பெயருக்குப் பதிலாக இது போன்ற மாதிரிப் பெயரை `gpt-5-mini` வழங்கவும்.

   பின்வருவதைப் போன்ற வெளியீட்டை நீங்கள் காண வேண்டும்:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## வெவ்வேறு பணிகளுக்கான வெவ்வேறு தூண்டுரைகள்

ஒரு தூண்டுரையைப் பயன்படுத்தி உரையை எவ்வாறு உருவாக்குவது என்பதை இப்போது பார்த்துவிட்டீர்கள். வெவ்வேறு வகையான உரைகளை உருவாக்க மாற்றியமைக்கக்கூடிய ஒரு நிரலையும் இயக்கியுள்ளீர்கள்.

அனைத்து வகையான பணிகளுக்கும் தூண்டுரைகளைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக:

- **ஒரு வகையான உரையை உருவாக்குதல்**. எடுத்துக்காட்டாக, கவிதை, வினாடி வினாவுக்கான கேள்விகள் போன்றவற்றை உருவாக்கலாம்.
- **தகவலைத் தேடுதல்**. தகவலைத் தேட தூண்டுரைகளைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, 'வலை உருவாக்கத்தில் CORS என்பதன் பொருள் என்ன?' என்று கேட்கலாம்.
- **நிரலை உருவாக்குதல்**. நிரலை உருவாக்கத் தூண்டுரைகளைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, மின்னஞ்சல்களைச் சரிபார்க்கும் regular expression-ஐ உருவாக்கலாம்; அல்லது ஒரு இணையப் பயன்பாடு போன்ற முழு நிரலையும்கூட உருவாக்கலாம்.

## மேலும் நடைமுறையான பயன்பாடு: சமையல் குறிப்பு உருவாக்கி

உங்கள் வீட்டில் சில பொருட்கள் உள்ளன, அவற்றைக் கொண்டு ஏதாவது சமைக்க விரும்புகிறீர்கள் என்று வைத்துக்கொள்ளுங்கள். அதற்கு ஒரு சமையல் குறிப்பு தேவை. குறிப்புகளைக் கண்டறிய தேடுபொறியையோ LLM-ஐயோ பயன்படுத்தலாம்.

நீங்கள் இது போன்ற ஒரு தூண்டுரையை எழுதலாம்:

> "பின்வரும் பொருட்களைக் கொண்டு தயாரிக்கக்கூடிய 5 சமையல் குறிப்புகளைக் காட்டுங்கள்: கோழி இறைச்சி, உருளைக்கிழங்கு மற்றும் கேரட். ஒவ்வொரு குறிப்பிலும் பயன்படுத்தப்படும் அனைத்துப் பொருட்களையும் பட்டியலிடுங்கள்"

மேலே உள்ள தூண்டுரைக்கு இது போன்ற பதில் கிடைக்கலாம்:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

இந்த முடிவு சிறப்பாக உள்ளது; என்ன சமைக்கலாம் என்பது எனக்குத் தெரிகிறது. இப்போது பயனுள்ளதாக இருக்கக்கூடிய மேம்பாடுகள்:

- எனக்குப் பிடிக்காத அல்லது ஒவ்வாமை ஏற்படுத்தும் பொருட்களை வடிகட்டுதல்.
- எல்லாப் பொருட்களும் வீட்டில் இல்லாவிட்டால் வாங்க வேண்டிய பொருட்களின் பட்டியலை உருவாக்குதல்.

மேற்கண்ட தேவைகளுக்கு, கூடுதல் தூண்டுரையைச் சேர்ப்போம்:

> "எனக்குப் பூண்டு ஒவ்வாமை இருப்பதால், பூண்டு உள்ள சமையல் குறிப்புகளை நீக்கி அவற்றுக்குப் பதிலாக வேறு குறிப்புகளைச் சேர்க்கவும். மேலும், என்னிடம் ஏற்கனவே கோழி இறைச்சி, உருளைக்கிழங்கு மற்றும் கேரட் இருப்பதைக் கருத்தில் கொண்டு, சமையல் குறிப்புகளுக்கான கொள்முதல் பட்டியலை உருவாக்கவும்."

இப்போது உங்களுக்குப் புதிய முடிவு கிடைக்கும்:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

இவை பூண்டு குறிப்பிடப்படாத ஐந்து சமையல் குறிப்புகள். ஏற்கனவே வீட்டில் உள்ள பொருட்களைக் கருத்தில் கொண்ட கொள்முதல் பட்டியலும் உங்களிடம் உள்ளது.

## பயிற்சி - சமையல் குறிப்பு உருவாக்கியை உருவாக்குதல்

இப்போது ஒரு சூழலைப் பார்த்துவிட்டதால், அதற்கேற்ற நிரலை எழுதுவோம். அதற்குப் பின்வரும் படிகளைப் பின்பற்றவும்:

1. ஏற்கனவே உள்ள _app.py_ கோப்பைத் தொடக்கப் புள்ளியாகப் பயன்படுத்தவும்
1. இந்த மாறியைக் கண்டறிந்து: `prompt` அதன் நிரலைப் பின்வருமாறு மாற்றவும்:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   இப்போது நிரலை இயக்கினால், பின்வருவதைப் போன்ற வெளியீட்டைக் காண வேண்டும்:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > குறிப்பு: உங்கள் LLM நிர்ணயிக்கப்பட்ட ஒரே முடிவைத் தராது; எனவே நிரலை இயக்கும் ஒவ்வொரு முறையும் வெவ்வேறு முடிவுகள் கிடைக்கலாம்.

   சிறப்பு, இதை எவ்வாறு மேம்படுத்தலாம் என்று பார்ப்போம். பொருட்களையும் சமையல் குறிப்புகளின் எண்ணிக்கையையும் மாற்றியமைக்க ஏதுவாக, நிரல் நெகிழ்வாக இருப்பதை உறுதிசெய்ய வேண்டும்.

1. நிரலைப் பின்வருமாறு மாற்றுவோம்:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   நிரலைச் சோதனைக்காக இயக்கினால், அது இவ்வாறு இருக்கலாம்:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### வடிகட்டி மற்றும் கொள்முதல் பட்டியலைச் சேர்த்து மேம்படுத்துதல்

இப்போது சமையல் குறிப்புகளை உருவாக்கக்கூடிய ஒரு செயல்படும் பயன்பாடு நம்மிடம் உள்ளது. குறிப்புகளின் எண்ணிக்கை மற்றும் பயன்படுத்தப்படும் பொருட்கள் ஆகிய இரண்டிற்கும் பயனர் உள்ளீடுகளைச் சார்ந்திருப்பதால், அது நெகிழ்வாகவும் உள்ளது.

அதை மேலும் மேம்படுத்த, பின்வருவனவற்றைச் சேர்க்க விரும்புகிறோம்:

- **பொருட்களை வடிகட்டுதல்**. நமக்குப் பிடிக்காத அல்லது ஒவ்வாமை ஏற்படுத்தும் பொருட்களை வடிகட்ட விரும்புகிறோம். இதற்காக, ஏற்கனவே உள்ள தூண்டுரையைத் திருத்தி, அதன் இறுதியில் ஒரு வடிகட்டி நிபந்தனையை இவ்வாறு சேர்க்கலாம்:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  மேலே நாம் `{filter}` என்பதைத் தூண்டுரையின் இறுதியில் சேர்ப்பதுடன், பயனரிடமிருந்து வடிகட்டி மதிப்பையும் பெறுகிறோம்.

  இப்போது நிரலை இயக்கும்போது வழங்கும் எடுத்துக்காட்டு உள்ளீடு இவ்வாறு இருக்கலாம்:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  நீங்கள் பார்ப்பதுபோல், பால் உள்ள சமையல் குறிப்புகள் வடிகட்டப்பட்டுள்ளன. ஆனால் உங்களுக்கு லாக்டோஸ் ஒவ்வாமை இருந்தால், பாலாடைக்கட்டி உள்ள குறிப்புகளையும் வடிகட்ட விரும்பலாம்; எனவே தெளிவாகக் குறிப்பிடுவது அவசியம்.

- **கொள்முதல் பட்டியலை உருவாக்குதல்**. ஏற்கனவே வீட்டில் உள்ள பொருட்களைக் கருத்தில் கொண்டு ஒரு கொள்முதல் பட்டியலை உருவாக்க விரும்புகிறோம்.

  இந்தச் செயல்பாட்டிற்கு, அனைத்தையும் ஒரே தூண்டுரையில் தீர்க்க முயற்சிக்கலாம் அல்லது இரண்டு தூண்டுரைகளாகப் பிரிக்கலாம். இரண்டாவது அணுகுமுறையை முயற்சிப்போம். இங்கே கூடுதல் தூண்டுரையைச் சேர்க்கப் பரிந்துரைக்கிறோம்; ஆனால் அது செயல்பட, முந்தைய தூண்டுரையின் முடிவைப் பிந்தைய தூண்டுரைக்குச் சூழலாகச் சேர்க்க வேண்டும்.

  முதல் தூண்டுரையின் முடிவை அச்சிடும் நிரல் பகுதியைக் கண்டறிந்து, அதற்குக் கீழே பின்வரும் நிரலைச் சேர்க்கவும்:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  பின்வருவனவற்றைக் கவனிக்கவும்:

  1. முதல் தூண்டுரையின் முடிவைப் புதிய தூண்டுரையில் சேர்த்து ஒரு புதிய தூண்டுரையை உருவாக்குகிறோம்:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. நாம் ஒரு புதிய கோரிக்கையை உருவாக்குகிறோம்; முதல் தூண்டுரையில் கேட்ட tokens எண்ணிக்கையையும் கருத்தில் கொண்டு, இம்முறை `max_output_tokens` என்பது 1200 எனக் குறிப்பிடுகிறோம்.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     இந்த நிரலை இயக்கிப் பார்த்தால், பின்வரும் வெளியீடு கிடைக்கும்:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## உங்கள் அமைப்பை மேம்படுத்துதல்

இதுவரை நம்மிடம் செயல்படும் குறியீடு உள்ளது, ஆனால் அதை மேலும் மேம்படுத்த சில மாற்றங்களைச் செய்ய வேண்டும். அவற்றில் சில:

- **ரகசியத் தகவல்களைக் குறியீட்டிலிருந்து பிரித்தல்**, API விசை போன்றவற்றை. ரகசியத் தகவல்கள் குறியீட்டில் இருக்கக் கூடாது; அவை பாதுகாப்பான இடத்தில் சேமிக்கப்பட வேண்டும். அவற்றைக் குறியீட்டிலிருந்து பிரிக்க, சூழல் மாறிகளையும் இது போன்ற நூலகங்களையும் பயன்படுத்தலாம்: `python-dotenv` அவற்றைக் கோப்பிலிருந்து ஏற்றுவதற்கு. குறியீட்டில் அது எப்படி இருக்கும் என்பதைப் பார்ப்போம்:

  1. ஒரு `.env` கோப்பைப் பின்வரும் உள்ளடக்கத்துடன் உருவாக்கவும்:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Microsoft Foundry-இல் Azure OpenAI-ஐப் பயன்படுத்தினால், அதற்குப் பதிலாக பின்வரும் சூழல் மாறிகளை அமைக்க வேண்டும் என்பதை நினைவில் கொள்ளவும்:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     குறியீட்டில் சூழல் மாறிகளை இவ்வாறு ஏற்றலாம்:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **டோக்கன் நீளம் குறித்த சில சொற்கள்**. நமக்குத் தேவையான உரையை உருவாக்க எத்தனை டோக்கன்கள் தேவை என்பதைக் கருத்தில் கொள்ள வேண்டும். டோக்கன்களுக்குப் பணம் செலவாகும், எனவே முடிந்தவரை குறைந்த எண்ணிக்கையிலான டோக்கன்களைப் பயன்படுத்த முயற்சிக்க வேண்டும். எடுத்துக்காட்டாக, குறைவான டோக்கன்களைப் பயன்படுத்தும் வகையில் கட்டளையை அமைக்க முடியுமா?

  பயன்படுத்தப்படும் டோக்கன்களின் எண்ணிக்கையை மாற்ற, `max_output_tokens` அளவுருவைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, 100 டோக்கன்களைப் பயன்படுத்த விரும்பினால், இவ்வாறு செய்யலாம்:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **temperature மதிப்பைப் பரிசோதித்தல்**. temperature பற்றி இதுவரை குறிப்பிடவில்லை, ஆனால் நமது நிரலின் செயல்பாட்டில் அது முக்கியப் பங்கு வகிக்கிறது. temperature மதிப்பு அதிகமாக இருந்தால் வெளியீடு மேலும் சீரற்றதாக இருக்கும். மாறாக, மதிப்பு குறைவாக இருந்தால் வெளியீட்டை மேலும் கணிக்க முடியும். உங்கள் வெளியீட்டில் மாறுபாடு வேண்டுமா என்பதைக் கருத்தில் கொள்ளுங்கள்.

  temperature-ஐ மாற்ற, `temperature` அளவுருவைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, temperature மதிப்பை 0.5 ஆக அமைக்க விரும்பினால், இவ்வாறு செய்யலாம்:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > மதிப்பு 1.0-க்கு நெருக்கமாக இருக்கும்போது, வெளியீட்டில் அதிக மாறுபாடு இருக்கும் என்பதை நினைவில் கொள்ளவும்.

- **பகுத்தறிவு மாதிரிகள் இதைப் பயன்படுத்துவதில்லை: `temperature`**. இது 2026-இல் ஏற்பட்டுள்ள முக்கியமான மாற்றம். Microsoft Foundry-இல் தற்போது பயன்பாட்டில் உள்ள, காலாவதியாகாத மாதிரிகள் **பகுத்தறிவு மாதிரிகள்** (GPT-5 குடும்பம், o-series) - மேலும் அவை **ஆதரிப்பதில்லை: `temperature` அல்லது `top_p`** (இதையும் அல்ல: `max_tokens`; இதைப் பயன்படுத்தவும்: `max_output_tokens`). நீங்கள் `temperature` என்பதை இதற்கு அனுப்பினால்: `gpt-5-mini` "parameter not supported" என்ற பிழை கிடைக்கும். எனவே மேலே உள்ள temperature எடுத்துக்காட்டை முயற்சிக்க, sampling கட்டுப்பாடுகளை இன்னும் ஆதரிக்கும் மாதிரியைப் பயன்படுத்தவும் - எடுத்துக்காட்டாக, ஒரு திறந்த **Llama** மாதிரி, இதைப் போன்றது: `Llama-3.3-70B-Instruct` இதிலிருந்து: [Microsoft Foundry மாதிரிப் பட்டியல்](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), Foundry Models அல்லது / Azure AI Inference endpoint வழியாக அழைக்கப்படும் (இதைப் போலவே: `githubmodels-*` எடுத்துக்காட்டுகள்). GPT-5 போன்ற பகுத்தறிவு மாதிரிகளுக்கு, வெளியீட்டை வேறுவிதமாக வழிநடத்தலாம்:
  - **கட்டளை வடிவமைப்பு** - தெளிவான வழிமுறைகள், எடுத்துக்காட்டுகள் மற்றும் கட்டமைக்கப்பட்ட வெளியீடு (இந்தப் பாடத்தைப் பார்க்கவும்: [04 - கட்டளை வடிவமைப்பு](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ஆகியவை முன்பு sampling கட்டுப்பாடுகள் செய்த வேலையைச் செய்கின்றன.
  - **பகுத்தறிவுக் கட்டுப்பாடுகள்** - reasoning effort போன்ற அளவுருக்கள்/verbosity ஆகியவை பகுத்தறிவின் ஆழத்திற்கும் தாமதம் மற்றும் செலவுக்கும் இடையே சமநிலையை ஏற்படுத்துகின்றன.

  சுருக்கமாக: `temperature`/`top_p` இன்னும் பல மாதிரிகளில் செல்லுபடியாகும் (Llama, Mistral, Phi மற்றும் GPT-4.x குடும்பம் - எனினும் GPT-4.x படிப்படியாக நீக்கப்படுகிறது), ஆனால் GPT-5 போன்ற பகுத்தறிவு மாதிரிகளில் கட்டளை வடிவமைப்பு + பகுத்தறிவுக் கட்டுப்பாடுகளை நோக்கியே மாற்றம் செல்கிறது.

## பயிற்சி

இந்தப் பயிற்சியில், எதை உருவாக்குவது என்பதை நீங்களே தேர்வு செய்யலாம்.

இதோ சில பரிந்துரைகள்:

- சமையல் குறிப்பு உருவாக்கும் பயன்பாட்டை மேலும் மேம்படுத்த மாற்றியமைக்கவும். temperature மதிப்புகளையும் கட்டளைகளையும் மாற்றிப் பரிசோதித்து, என்ன உருவாக்க முடிகிறது என்று பாருங்கள்.
- ஒரு "படிப்புத் துணையை" உருவாக்கவும். இந்தப் பயன்பாடு Python போன்ற ஒரு தலைப்பைப் பற்றிய கேள்விகளுக்குப் பதிலளிக்க வேண்டும். "Python-இல் ஒரு குறிப்பிட்ட தலைப்பு என்றால் என்ன?" என்பது போன்ற கட்டளைகளையோ, ஒரு தலைப்புக்கான குறியீட்டைக் காட்டச் சொல்லும் கட்டளையையோ பயன்படுத்தலாம்.
- வரலாற்று உரையாடல் நிரலை உருவாக்கி வரலாற்றுக்கு உயிரூட்டுங்கள். ஒரு குறிப்பிட்ட வரலாற்று நபராக நடிக்க நிரலுக்கு அறிவுறுத்தி, அதன் வாழ்க்கை மற்றும் காலத்தைப் பற்றிக் கேள்விகள் கேளுங்கள்.

## தீர்வு

### படிப்புத் துணை

கீழே ஒரு தொடக்கக் கட்டளை உள்ளது. அதை எப்படிப் பயன்படுத்தலாம் என்றும் உங்கள் விருப்பப்படி மாற்றலாம் என்றும் பாருங்கள்.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### வரலாற்று உரையாடல் நிரல்

நீங்கள் பயன்படுத்தக்கூடிய சில கட்டளைகள் இங்கே:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## அறிவுச் சரிபார்ப்பு

temperature என்ற கருத்து என்ன செய்கிறது?

1. வெளியீடு எந்த அளவுக்குச் சீரற்றதாக இருக்க வேண்டும் என்பதைக் கட்டுப்படுத்துகிறது.
1. பதில் எவ்வளவு பெரியதாக இருக்க வேண்டும் என்பதைக் கட்டுப்படுத்துகிறது.
1. எத்தனை டோக்கன்கள் பயன்படுத்தப்படுகின்றன என்பதைக் கட்டுப்படுத்துகிறது.

## 🚀 சவால்

பயிற்சியைச் செய்யும்போது, temperature மதிப்பை மாற்றிப் பாருங்கள்; அதை 0, 0.5 மற்றும் 1 ஆக அமைத்துப் பாருங்கள். 0 என்பது மிகக் குறைந்த மாறுபாட்டையும் 1 என்பது மிக அதிக மாறுபாட்டையும் தரும் என்பதை நினைவில் கொள்ளுங்கள். உங்கள் பயன்பாட்டிற்கு எந்த மதிப்பு சிறப்பாகச் செயல்படுகிறது?

## அருமையான பணி! உங்கள் கற்றலைத் தொடருங்கள்

இந்தப் பாடத்தை முடித்த பிறகு, எங்கள் [Generative AI கற்றல் தொகுப்பைப்](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) பார்த்து, Generative AI பற்றிய உங்கள் அறிவைத் தொடர்ந்து மேம்படுத்துங்கள்!

பாடம் 7-க்குச் செல்லுங்கள்; அங்கு எவ்வாறு [அரட்டை பயன்பாடுகளை உருவாக்குவது என்று பார்ப்போம்](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->