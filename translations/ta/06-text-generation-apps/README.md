# உரை உருவாக்கும் பயன்பாடுகளை உருவாக்குதல்

[![உரை உருவாக்கும் பயன்பாடுகளை உருவாக்குதல்](../../../translated_images/ta/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(இந்தப் பாடத்தின் காணொளியைப் பார்க்க மேலே உள்ள படத்தைக் கிளிக் செய்யவும்)_

இந்தப் பாடத்திட்டத்தில் இதுவரை நீங்கள் பார்த்தபடி, அறிவுறுத்தல்கள் போன்ற அடிப்படைக் கருத்துகளும், "அறிவுறுத்தல் பொறியியல்" என்ற முழுமையான துறையும் உள்ளன. ChatGPT, Office 365, Microsoft Power Platform போன்ற பல கருவிகளில், ஒரு செயலை நிறைவேற்ற அறிவுறுத்தல்களைப் பயன்படுத்தலாம்.

இத்தகைய அனுபவத்தை ஒரு பயன்பாட்டில் சேர்க்க, அறிவுறுத்தல்கள், நிறைவாக்கங்கள் போன்ற கருத்துகளைப் புரிந்துகொண்டு, பயன்படுத்துவதற்கு ஒரு நூலகத்தையும் தேர்ந்தெடுக்க வேண்டும். இந்த அத்தியாயத்தில் நீங்கள் கற்றுக்கொள்ளப் போவது அதைத்தான்.

## அறிமுகம்

இந்த அத்தியாயத்தில் நீங்கள்:

- openai நூலகம் மற்றும் அதன் அடிப்படைக் கருத்துகளைப் பற்றிக் கற்றுக்கொள்வீர்கள்.
- openai பயன்படுத்தி உரை உருவாக்கும் பயன்பாட்டை உருவாக்குவீர்கள்.
- உரை உருவாக்கும் பயன்பாட்டை உருவாக்க அறிவுறுத்தல், வெப்பநிலை மற்றும் டோக்கன்கள் போன்ற கருத்துகளை எவ்வாறு பயன்படுத்துவது என்பதைப் புரிந்துகொள்வீர்கள்.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தின் முடிவில், உங்களால் பின்வருவனவற்றைச் செய்ய முடியும்:

- உரை உருவாக்கும் பயன்பாடு என்றால் என்ன என்பதை விளக்குதல்.
- openai பயன்படுத்தி உரை உருவாக்கும் பயன்பாட்டை உருவாக்குதல்.
- மாறுபட்ட வெளியீட்டைப் பெற, பயன்பாடு அதிக அல்லது குறைந்த டோக்கன்களைப் பயன்படுத்துமாறு உள்ளமைத்தல் மற்றும் வெப்பநிலையை மாற்றுதல்.

## உரை உருவாக்கும் பயன்பாடு என்றால் என்ன?

பொதுவாக ஒரு பயன்பாட்டை உருவாக்கும்போது, அதற்கு பின்வருவன போன்ற ஏதேனும் ஒரு இடைமுகம் இருக்கும்:

- கட்டளை அடிப்படையிலானது. கன்சோல் பயன்பாடுகளில் நீங்கள் ஒரு கட்டளையைத் தட்டச்சு செய்தால், அது ஒரு பணியைச் செய்கிறது. எடுத்துக்காட்டாக, `git` என்பது ஒரு கட்டளை அடிப்படையிலான பயன்பாடு.
- பயனர் இடைமுகம் (UI). சில பயன்பாடுகளில் வரைகலைப் பயனர் இடைமுகங்கள் (GUI-கள்) உள்ளன; அவற்றில் பொத்தான்களைக் கிளிக் செய்யலாம், உரையை உள்ளிடலாம், விருப்பங்களைத் தேர்ந்தெடுக்கலாம் மற்றும் பலவற்றைச் செய்யலாம்.

### கன்சோல் மற்றும் UI பயன்பாடுகளுக்குக் கட்டுப்பாடுகள் உள்ளன

ஒரு கட்டளையைத் தட்டச்சு செய்யும் கட்டளை அடிப்படையிலான பயன்பாட்டுடன் இதை ஒப்பிட்டுப் பாருங்கள்:

- **இது கட்டுப்படுத்தப்பட்டது**. நீங்கள் விரும்பும் எந்தக் கட்டளையையும் தட்டச்சு செய்ய முடியாது; பயன்பாடு ஆதரிக்கும் கட்டளைகளை மட்டுமே பயன்படுத்த முடியும்.
- **மொழி சார்ந்தது**. சில பயன்பாடுகள் பல மொழிகளை ஆதரிக்கின்றன. ஆனால் கூடுதல் மொழி ஆதரவைச் சேர்க்க முடிந்தாலும், இயல்பாக ஒரு குறிப்பிட்ட மொழிக்காகவே பயன்பாடு உருவாக்கப்படுகிறது.

### உரை உருவாக்கும் பயன்பாடுகளின் நன்மைகள்

அப்படியானால் உரை உருவாக்கும் பயன்பாடு எவ்வாறு வேறுபடுகிறது?

உரை உருவாக்கும் பயன்பாட்டில் உங்களுக்கு அதிக நெகிழ்வுத்தன்மை உள்ளது; குறிப்பிட்ட கட்டளைகள் அல்லது ஒரு குறிப்பிட்ட உள்ளீட்டு மொழிக்கு நீங்கள் கட்டுப்படுத்தப்படவில்லை. மாறாக, பயன்பாட்டுடன் தொடர்புகொள்ள இயல்பு மொழியைப் பயன்படுத்தலாம். மற்றொரு நன்மை என்னவென்றால், பெரும் அளவிலான தகவல்களைக் கொண்டு பயிற்சியளிக்கப்பட்ட தரவு மூலத்துடன் நீங்கள் தொடர்புகொள்கிறீர்கள்; அதேசமயம் பாரம்பரிய பயன்பாடு ஒரு தரவுத்தளத்தில் உள்ளவற்றுக்கு மட்டுமே கட்டுப்படுத்தப்பட்டிருக்கலாம்.

### உரை உருவாக்கும் பயன்பாட்டைக் கொண்டு நான் எதை உருவாக்கலாம்?

நீங்கள் பலவற்றை உருவாக்கலாம். எடுத்துக்காட்டாக:

- **உரையாடல் மென்பொருள்**. உங்கள் நிறுவனம் மற்றும் அதன் தயாரிப்புகள் போன்ற தலைப்புகள் பற்றிய கேள்விகளுக்குப் பதிலளிக்கும் உரையாடல் மென்பொருள் ஒரு சிறந்த தேர்வாக இருக்கலாம்.
- **உதவியாளர்**. உரையைச் சுருக்குதல், உரையிலிருந்து நுண்ணறிவுகளைப் பெறுதல், சுயவிவரக் குறிப்புகள் போன்ற உரைகளை உருவாக்குதல் உள்ளிட்ட பணிகளில் LLM-கள் சிறப்பாகச் செயல்படுகின்றன.
- **நிரல் உதவியாளர்**. நீங்கள் பயன்படுத்தும் மொழி மாதிரியைப் பொறுத்து, நிரல் எழுத உதவும் நிரல் உதவியாளரை உருவாக்கலாம். எடுத்துக்காட்டாக, நிரல் எழுத உதவ GitHub Copilot மற்றும் ChatGPT போன்ற தயாரிப்புகளைப் பயன்படுத்தலாம்.

## நான் எப்படித் தொடங்குவது?

LLM உடன் ஒருங்கிணைப்பதற்கான வழியை நீங்கள் கண்டறிய வேண்டும். பொதுவாக அதற்கு பின்வரும் இரண்டு அணுகுமுறைகள் உள்ளன:

- API-ஐப் பயன்படுத்துதல். இதில் உங்கள் அறிவுறுத்தலுடன் இணையக் கோரிக்கைகளை உருவாக்கி, உருவாக்கப்பட்ட உரையைப் பெறுவீர்கள்.
- ஒரு நூலகத்தைப் பயன்படுத்துதல். நூலகங்கள் API அழைப்புகளைத் தொகுத்து, அவற்றைப் பயன்படுத்துவதை எளிதாக்குகின்றன.

Microsoft Foundry-க்கு, பயன்படுத்தலுக்கு முன் பின்வரும் [வழங்குநர் மற்றும் வாழ்க்கைச் சுழற்சி அமைவு வழிமுறைகளைப் பின்பற்றவும்](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
தனித்து இயங்கும் [Python செய்முறை எடுத்துக்காட்டு](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
அனுமதிக்கப்பட்ட வள விசை அல்லது [விசையற்ற Microsoft Entra ID அங்கீகாரத்தை ஆதரிக்கிறது](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
அந்த அங்கீகார மாற்றம் இந்த ஸ்கிரிப்ட்டுக்கு மட்டுமே பொருந்தும்; நோட்புக்குகளும்
TypeScript எடுத்துக்காட்டுகளும் ஆவணப்படுத்தப்பட்ட விசை அடிப்படையிலான அமைப்பையே தொடர்ந்து பயன்படுத்துகின்றன.

## நூலகங்கள்/SDK-கள்

LLM-களுடன் பணிபுரியப் பரவலாக அறியப்பட்ட சில நூலகங்கள் உள்ளன:

- **openai**, இந்த நூலகம் உங்கள் மாதிரியுடன் இணைவதையும் அறிவுறுத்தல்களை அனுப்புவதையும் எளிதாக்குகிறது.

அதைவிட உயர்நிலையில் செயல்படும் நூலகங்களும் உள்ளன:

- **Langchain**. Langchain பரவலாக அறியப்பட்டது; அது Python-ஐ ஆதரிக்கிறது.
- **Semantic Kernel**. Semantic Kernel என்பது Microsoft வழங்கும் நூலகம்; இது C#, Python மற்றும் Java மொழிகளை ஆதரிக்கிறது.

## openai பயன்படுத்தும் முதல் பயன்பாடு

நமது முதல் பயன்பாட்டை எவ்வாறு உருவாக்குவது, எந்த நூலகங்கள் தேவை, எவ்வளவு வேலை தேவை என்பனவற்றைப் பார்ப்போம்.

### openai-ஐ நிறுவுதல்

OpenAI அல்லது Azure OpenAI உடன் தொடர்புகொள்ளப் பல நூலகங்கள் உள்ளன. C#, Python, JavaScript, Java போன்ற பல நிரலாக்க மொழிகளையும் பயன்படுத்தலாம். நாங்கள் `openai` Python நூலகத்தைப் பயன்படுத்தத் தேர்ந்தெடுத்துள்ளோம்; எனவே அதை நிறுவ `pip` பயன்படுத்துவோம்.

```bash
pip install openai
```

### ஒரு வளத்தை உருவாக்குதல்

நீங்கள் பின்வரும் படிகளைச் செய்ய வேண்டும்:

- Azure-இல் ஒரு கணக்கை உருவாக்கவும் [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI-க்கான அணுகலைப் பெறவும். இங்கே சென்று [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) அணுகலைக் கோரவும்.

  > [!NOTE]
  > இதை எழுதும் நேரத்தில், Azure OpenAI-க்கான அணுகலுக்கு விண்ணப்பிக்க வேண்டும்.

- Python-ஐ நிறுவவும் <https://www.python.org/>
- Azure OpenAI Service வளம் ஒன்றை உருவாக்கியிருக்க வேண்டும். எவ்வாறு என்பதை அறிய இந்த வழிகாட்டியைப் பார்க்கவும்: [ஒரு வளத்தை உருவாக்குதல்](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API விசை மற்றும் இறுதிப் புள்ளியைக் கண்டறிதல்

இப்போது உங்கள் `openai` நூலகத்திடம் எந்த API விசையைப் பயன்படுத்த வேண்டும் என்பதைக் குறிப்பிட வேண்டும். உங்கள் API விசையைக் கண்டறிய, Azure OpenAI வளத்தின் "Keys and Endpoint" பகுதிக்குச் சென்று "Key 1" மதிப்பை நகலெடுக்கவும்.

![Azure Portal-இல் உள்ள Keys and Endpoint வளப் பலகம்](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

இந்தத் தகவலை நகலெடுத்துவிட்டதால், அதைப் பயன்படுத்த நூலகங்களுக்கு அறிவுறுத்துவோம்.

> [!NOTE]
> உங்கள் API விசையை நிரல் குறியீட்டிலிருந்து தனியாக வைத்திருப்பது நல்லது. சூழல் மாறிகளைப் பயன்படுத்தி இதைச் செய்யலாம்.
>
> - சூழல் மாறியான `OPENAI_API_KEY` மதிப்பை உங்கள் API விசையாக அமைக்கவும்.
>   `export OPENAI_API_KEY='sk-...'`

### Azure கட்டமைப்பை அமைத்தல்

நீங்கள் Azure OpenAI-ஐப் பயன்படுத்தினால் (இப்போது Microsoft Foundry-இன் ஒரு பகுதி), கட்டமைப்பை இவ்வாறு அமைக்கலாம். நிலையான `OpenAI` கிளையன்ட்டை Azure OpenAI-இன் `/openai/v1/` இறுதிப் புள்ளியை நோக்கி அமைக்கிறோம்; இது Responses API உடன் வேலை செய்கிறது, இதற்குப் பின்வருவது தேவையில்லை: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

மேலே நாம் பின்வருவனவற்றை அமைக்கிறோம்:

- `api_key`, இது Azure Portal அல்லது Microsoft Foundry போர்ட்டலில் காணப்படும் உங்கள் API விசை.
- `base_url`, இது உங்கள் Foundry வளத்தின் இறுதிப் புள்ளி; இதனுடன் `/openai/v1/` சேர்க்கப்பட்டுள்ளது. நிலையான v1 இறுதிப் புள்ளி OpenAI மற்றும் Azure OpenAI இரண்டிலும் பின்வரும் மேலாண்மை இல்லாமலேயே செயல்படுகிறது: `api_version` மேலாண்மை.

> [!NOTE] > `os.environ` சூழல் மாறிகளைப் படிக்கிறது. இதைப் பயன்படுத்தி பின்வருவன போன்ற சூழல் மாறிகளைப் படிக்கலாம்: `AZURE_OPENAI_API_KEY` மற்றும் `AZURE_OPENAI_ENDPOINT`. இந்தச் சூழல் மாறிகளை உங்கள் முனையத்தில் அல்லது பின்வருவது போன்ற ஒரு நூலகத்தைப் பயன்படுத்தி அமைக்கவும்: `dotenv`.

## உரையை உருவாக்குதல்

உரையை உருவாக்க, Responses API-ஐ பின்வரும் `responses.create` முறை வழியாகப் பயன்படுத்த வேண்டும். இதோ ஒரு எடுத்துக்காட்டு:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

மேலே உள்ள நிரலில், ஒரு பதிலை உருவாக்கி, நாம் பயன்படுத்த விரும்பும் மாதிரியையும் அறிவுறுத்தலையும் வழங்குகிறோம். பின்னர் உருவாக்கப்பட்ட உரையைப் பின்வருவது வழியாக அச்சிடுகிறோம்: `response.output_text`.

### பல சுற்று உரையாடல்கள்

Responses API ஒற்றைச் சுற்று உரை உருவாக்கத்திற்கும் பல சுற்று உரையாடல் மென்பொருள்களுக்கும் மிகவும் ஏற்றது. உரையாடலை உருவாக்க, செய்திகளின் பட்டியலைப் பின்வருவதில் வழங்கவும்: `input` இவ்வாறு உரையாடலை உருவாக்கலாம்:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

இந்தச் செயல்பாட்டைப் பற்றி வரவிருக்கும் அத்தியாயத்தில் மேலும் பார்க்கலாம்.

## பயிற்சி - உங்கள் முதல் உரை உருவாக்கும் பயன்பாடு

openai-ஐ எவ்வாறு நிறுவி உள்ளமைப்பது என்பதைக் கற்றுக்கொண்டோம். இப்போது உங்கள் முதல் உரை உருவாக்கும் பயன்பாட்டை உருவாக்க வேண்டிய நேரம். அதற்கு இந்தப் படிகளைப் பின்பற்றவும்:

1. ஒரு மெய்நிகர் சூழலை உருவாக்கி openai-ஐ நிறுவவும்:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > நீங்கள் Windows பயன்படுத்தினால், பின்வருவதைத் தட்டச்சு செய்யவும்: `venv\Scripts\activate` இதற்குப் பதிலாக: `source venv/bin/activate`.

   > [!NOTE]
   > பின்வரும் இடத்திற்குச் சென்று உங்கள் Azure OpenAI விசையைக் கண்டறியவும்: [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) பின்னர் தேடவும்: `Open AI` பின்வருவதைத் தேர்ந்தெடுக்கவும்: `Open AI resource` பிறகு தேர்ந்தெடுக்கவும்: `Keys and Endpoint` பின்வரும் மதிப்பை நகலெடுக்கவும்: `Key 1` மதிப்பு.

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
   > நீங்கள் நேரடி OpenAI-ஐப் பயன்படுத்தினால் (Azure அல்ல), பின்வருவதைப் பயன்படுத்தவும்: `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (இல்லாமல் `base_url`) மேலும் ஒரு பயன்பாட்டுப் பெயருக்குப் பதிலாக, பின்வருவது போன்ற மாதிரிப் பெயரை வழங்கவும்: `gpt-6-luna` பின்வருவதைப் பார்க்கவும்: [வழங்குநர் சார்ந்த வாழ்க்கைச் சுழற்சி மதிப்பாய்வு](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure மற்றும் நேரடி OpenAI வெவ்வேறு கால அட்டவணைகளைக் கொண்டுள்ளன.

   பின்வருவது போன்ற வெளியீட்டை நீங்கள் காண வேண்டும்:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## வெவ்வேறு பணிகளுக்கான வெவ்வேறு வகை அறிவுறுத்தல்கள்

அறிவுறுத்தலைப் பயன்படுத்தி உரையை எவ்வாறு உருவாக்குவது என்பதை இப்போது பார்த்துவிட்டீர்கள். வெவ்வேறு வகையான உரைகளை உருவாக்க மாற்றியமைக்கக்கூடிய ஒரு நிரலையும் இயக்கியுள்ளீர்கள்.

அறிவுறுத்தல்களைப் பலவிதமான பணிகளுக்குப் பயன்படுத்தலாம். எடுத்துக்காட்டாக:

- **ஒரு வகையான உரையை உருவாக்குதல்**. எடுத்துக்காட்டாக, ஒரு கவிதை, வினாடி வினாவுக்கான கேள்விகள் போன்றவற்றை உருவாக்கலாம்.
- **தகவல்களைத் தேடுதல்**. பின்வரும் எடுத்துக்காட்டைப் போலத் தகவல்களைத் தேட அறிவுறுத்தல்களைப் பயன்படுத்தலாம்: 'இணைய மேம்பாட்டில் CORS என்றால் என்ன?'.
- **நிரல் குறியீட்டை உருவாக்குதல்**. நிரல் குறியீட்டை உருவாக்க அறிவுறுத்தல்களைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, மின்னஞ்சல்களைச் சரிபார்க்கும் வழக்கமான கோவையை உருவாக்கலாம்; அல்லது இணையப் பயன்பாடு போன்ற முழு நிரலையும் ஏன் உருவாக்கக்கூடாது?

## மேலும் நடைமுறைக்குரிய பயன்பாடு: சமையல் குறிப்பு உருவாக்கி

உங்கள் வீட்டில் சில பொருட்கள் இருப்பதாகவும், நீங்கள் ஏதாவது சமைக்க விரும்புவதாகவும் கற்பனை செய்யுங்கள். அதற்கு ஒரு சமையல் குறிப்பு தேவை. குறிப்புகளைக் கண்டறிய ஒரு தேடுபொறியைப் பயன்படுத்தலாம் அல்லது LLM-ஐப் பயன்படுத்தலாம்.

நீங்கள் இப்படி ஒரு அறிவுறுத்தலை எழுதலாம்:

> "பின்வரும் பொருட்களைக் கொண்டு சமைக்கக்கூடிய 5 சமையல் குறிப்புகளைக் காட்டு: கோழி இறைச்சி, உருளைக்கிழங்கு மற்றும் கேரட். ஒவ்வொரு குறிப்பிலும் பயன்படுத்தப்படும் அனைத்துப் பொருட்களையும் பட்டியலிடு"

மேலே உள்ள அறிவுறுத்தலுக்கு, பின்வருவது போன்ற பதிலை நீங்கள் பெறலாம்:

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

இந்த முடிவு சிறப்பாக உள்ளது; என்ன சமைப்பது என்று எனக்குத் தெரியும். இப்போது பயனுள்ளதாக இருக்கக்கூடிய மேம்பாடுகள்:

- எனக்குப் பிடிக்காத அல்லது எனக்கு ஒவ்வாமையை ஏற்படுத்தும் பொருட்களை வடிகட்டி நீக்குதல்.
- வீட்டில் அனைத்துப் பொருட்களும் இல்லாத பட்சத்தில், ஒரு கொள்முதல் பட்டியலை உருவாக்குதல்.

மேலே உள்ள தேவைகளுக்காக, கூடுதல் அறிவுறுத்தலைச் சேர்ப்போம்:

> "எனக்குப் பூண்டு ஒவ்வாமை இருப்பதால், பூண்டு உள்ள சமையல் குறிப்புகளை நீக்கி, அதற்குப் பதிலாக வேறு ஒன்றைச் சேர்க்கவும். மேலும், என்னிடம் ஏற்கனவே கோழி இறைச்சி, உருளைக்கிழங்கு மற்றும் கேரட் இருப்பதைக் கருத்தில் கொண்டு, சமையல் குறிப்புகளுக்கான கொள்முதல் பட்டியலை உருவாக்கவும்."

இப்போது உங்களுக்கு ஒரு புதிய முடிவு கிடைத்துள்ளது:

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

பூண்டு குறிப்பிடப்படாத ஐந்து சமையல் குறிப்புகளும், வீட்டில் ஏற்கனவே உள்ள பொருட்களைக் கருத்தில் கொண்ட கொள்முதல் பட்டியலும் உங்களிடம் உள்ளன.

## பயிற்சி - சமையல் குறிப்பு உருவாக்கியை உருவாக்குதல்

ஒரு சூழலைப் பார்த்துவிட்டோம்; இப்போது அதற்குப் பொருந்தும் நிரலை எழுதுவோம். இதற்கு இந்தப் படிகளைப் பின்பற்றவும்:

1. ஏற்கனவே உள்ள _app.py_ கோப்பைத் தொடக்கப் புள்ளியாகப் பயன்படுத்தவும்
1. பின்வரும் மாறியைக் கண்டறிந்து `prompt` அதன் நிரலைப் பின்வருமாறு மாற்றவும்:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   இப்போது நிரலை இயக்கினால், பின்வருவது போன்ற வெளியீட்டைக் காண வேண்டும்:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > குறிப்பு: உங்கள் LLM நிர்ணயிக்கப்பட்ட ஒரே முடிவைத் தராது; எனவே நிரலை இயக்கும் ஒவ்வொரு முறையும் வெவ்வேறு முடிவுகளைப் பெறலாம்.

   சிறப்பு, இதை எவ்வாறு மேம்படுத்தலாம் என்று பார்ப்போம். பொருட்களையும் சமையல் குறிப்புகளின் எண்ணிக்கையையும் மாற்றவும் மேம்படுத்தவும் நிரல் நெகிழ்வானதாக இருப்பதை உறுதிசெய்ய வேண்டும்.

1. நிரலைப் பின்வருமாறு மாற்றுவோம்:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   நிரலைச் சோதனைக்காக இயக்குவது இப்படி இருக்கலாம்:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### வடிகட்டியையும் கொள்முதல் பட்டியலையும் சேர்த்து மேம்படுத்துதல்

இப்போது சமையல் குறிப்புகளை உருவாக்கக்கூடிய செயல்படும் பயன்பாடு நம்மிடம் உள்ளது. இது சமையல் குறிப்புகளின் எண்ணிக்கை மற்றும் பயன்படுத்தப்படும் பொருட்கள் ஆகிய இரண்டிற்கும் பயனரின் உள்ளீடுகளைச் சார்ந்திருப்பதால் நெகிழ்வாக உள்ளது.

இதை மேலும் மேம்படுத்த, பின்வருவனவற்றைச் சேர்க்க விரும்புகிறோம்:

- **பொருட்களை வடிகட்டி நீக்குதல்**. நமக்குப் பிடிக்காத அல்லது ஒவ்வாமையை ஏற்படுத்தும் பொருட்களை வடிகட்டி நீக்க முடிந்திருக்க வேண்டும். இதைச் செய்ய, ஏற்கனவே உள்ள அறிவுறுத்தலைத் திருத்தி, அதன் இறுதியில் ஒரு வடிகட்டி நிபந்தனையை இவ்வாறு சேர்க்கலாம்:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  மேலே, பின்வருவதை `{filter}` அறிவுறுத்தலின் இறுதியில் சேர்ப்பதுடன், பயனரிடமிருந்து வடிகட்டி மதிப்பையும் பெறுகிறோம்.

  இப்போது நிரலை இயக்கும்போது கொடுக்கக்கூடிய எடுத்துக்காட்டு உள்ளீடு இப்படி இருக்கலாம்:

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

  நீங்கள் காண்பதுபோல், பால் உள்ள அனைத்து சமையல் குறிப்புகளும் வடிகட்டி நீக்கப்பட்டுள்ளன. ஆனால் உங்களுக்கு லாக்டோஸ் சகிப்பின்மை இருந்தால், பாலாடைக்கட்டி உள்ள குறிப்புகளையும் நீக்க விரும்பலாம்; எனவே தெளிவாகக் குறிப்பிட வேண்டும்.

- **ஒரு கொள்முதல் பட்டியலை உருவாக்குதல்**. வீட்டில் ஏற்கனவே உள்ளவற்றைக் கருத்தில் கொண்டு ஒரு கொள்முதல் பட்டியலை உருவாக்க விரும்புகிறோம்.

  இந்தச் செயல்பாட்டிற்கு, அனைத்தையும் ஒரே அறிவுறுத்தலில் தீர்க்க முயற்சிக்கலாம் அல்லது இரண்டு அறிவுறுத்தல்களாகப் பிரிக்கலாம். இரண்டாவது அணுகுமுறையை முயற்சிப்போம். இங்கே கூடுதல் அறிவுறுத்தலைச் சேர்க்கப் பரிந்துரைக்கிறோம்; அது செயல்பட, முதல் அறிவுறுத்தலின் முடிவை இரண்டாவது அறிவுறுத்தலுக்கான சூழலாகச் சேர்க்க வேண்டும்.

  முதல் அறிவுறுத்தலின் முடிவை அச்சிடும் நிரல் பகுதியைக் கண்டறிந்து, அதற்குக் கீழே பின்வரும் நிரலைச் சேர்க்கவும்:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  பின்வருவனவற்றைக் கவனிக்கவும்:

  1. முதல் prompt-இன் முடிவை புதிய prompt-இல் சேர்த்து, புதிய prompt ஒன்றை உருவாக்குகிறோம்:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. புதிய கோரிக்கையை உருவாக்கும்போது, முதல் prompt-இல் கேட்ட டோக்கன்களின் எண்ணிக்கையையும் கணக்கில் எடுத்துக்கொள்கிறோம். எனவே, இந்த முறை இவ்வாறு குறிப்பிடுகிறோம் `max_output_tokens` 1200 ஆகும்.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     இந்தக் குறியீட்டை இயக்கிப் பார்த்தால், இப்போது பின்வரும் வெளியீட்டைப் பெறுகிறோம்:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## உங்கள் அமைப்பை மேம்படுத்துங்கள்

இதுவரை நம்மிடம் இருப்பது செயல்படும் குறியீடு. ஆனால், மேலும் மேம்படுத்த சில மாற்றங்களைச் செய்ய வேண்டும். நாம் செய்ய வேண்டியவை:

- **ரகசியத் தகவல்களை குறியீட்டிலிருந்து பிரித்துவையுங்கள்**, API விசை போன்றவற்றை. ரகசியத் தகவல்கள் குறியீட்டில் இடம்பெறக்கூடாது; அவற்றைப் பாதுகாப்பான இடத்தில் சேமிக்க வேண்டும். ரகசியத் தகவல்களை குறியீட்டிலிருந்து பிரிக்க, சூழல் மாறிகளையும் அவற்றை ஒரு கோப்பிலிருந்து ஏற்றுவதற்கான `python-dotenv` போன்ற நூலகங்களையும் பயன்படுத்தலாம். குறியீட்டில் அது இவ்வாறு இருக்கும்:

  1. பின்வரும் உள்ளடக்கத்துடன் ஒரு `.env` கோப்பை உருவாக்குங்கள்:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > குறிப்பு: Microsoft Foundry-இல் Azure OpenAI-ஐப் பயன்படுத்தும்போது, அதற்குப் பதிலாகப் பின்வரும் சூழல் மாறிகளை அமைக்க வேண்டும்:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     குறியீட்டில், சூழல் மாறிகளை இவ்வாறு ஏற்றலாம்:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **டோக்கன் அளவைப் பற்றி**. நாம் விரும்பும் உரையை உருவாக்க எத்தனை டோக்கன்கள் தேவை என்பதைப் பரிசீலிக்க வேண்டும். டோக்கன்களுக்குக் கட்டணம் உண்டு; ஆகவே, முடிந்தவரை நாம் பயன்படுத்தும் டோக்கன்களின் எண்ணிக்கையைக் குறைவாக வைத்திருக்க வேண்டும். எடுத்துக்காட்டாக, குறைவான டோக்கன்களைப் பயன்படுத்தும் வகையில் prompt-ஐச் சொல்ல முடியுமா?

  பயன்படுத்தப்படும் டோக்கன்களின் எண்ணிக்கையை மாற்ற, இந்த `max_output_tokens` அளவுருவைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, 100 டோக்கன்களைப் பயன்படுத்த விரும்பினால், இவ்வாறு செய்வீர்கள்:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **வெப்பநிலையுடன் பரிசோதித்தல்**. வெப்பநிலை குறித்து இதுவரை நாம் குறிப்பிடவில்லை; ஆனால், நமது நிரல் எவ்வாறு செயல்படுகிறது என்பதைப் புரிந்துகொள்ள இது முக்கியமானது. வெப்பநிலை மதிப்பு அதிகமாக இருந்தால், வெளியீடு மேலும் சீரற்றதாக இருக்கும். மாறாக, வெப்பநிலை மதிப்பு குறைவாக இருந்தால், வெளியீடு மேலும் கணிக்கக்கூடியதாக இருக்கும். உங்கள் வெளியீட்டில் பல்வகைத் தன்மை வேண்டுமா என்பதைப் பரிசீலியுங்கள்.

  வெப்பநிலையை மாற்ற, இந்த `temperature` அளவுருவைப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, வெப்பநிலையை 0.5 ஆக அமைக்க விரும்பினால், இவ்வாறு செய்வீர்கள்:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > குறிப்பு: மதிப்பு 1.0-க்கு அருகில் இருக்கும்போது, வெளியீடு அதிகப் பல்வகைத் தன்மையுடன் இருக்கும்.

- **மாதிரியைப் பொறுத்து மாதிரித் தேர்வு மாறுபடும்; அதேபோல் பகுத்தறிதல் அமைப்பையும் சார்ந்தது**. இந்த எடுத்துக்காட்டுகள் பகுத்தறிதல் முடக்கப்பட்ட நிலையில் `gpt-6-luna` பயன்படுத்துகின்றன. வெப்பநிலை நோட்புக்குகளும் JavaScript மாதிரியும் Chat Completions-ஐப் பயன்படுத்துவதால், அவை `githubmodels-*` மற்றும் `reasoning_effort="none"` என்பவற்றுக்குப் பதிலாக `max_completion_tokens` அமைக்கின்றன. வெப்பநிலைகளை ஒப்பிடும்போது அந்த அமைப்பையே வைத்திருங்கள். முந்தைய `gpt-5-mini` மாதிரிகள் இந்த மாதிரித் தேர்வுக் கட்டுப்பாடுகளை ஆதரிக்கவில்லை; மேலும், முன்பு வழங்கப்பட்ட Llama தேர்வு எங்கள் மதிப்பாய்வுக்கான காலக்கெடுவுக்கு முன்பே ஓய்வுபெறுகிறது. பகுத்தறிதல் இயக்கப்பட்ட மாதிரியைப் பயன்படுத்தும்போது, இதைப் பயன்படுத்துங்கள்:
  - **Prompt பொறியியல்** - தெளிவான வழிமுறைகள், எடுத்துக்காட்டுகள், கட்டமைக்கப்பட்ட வெளியீடு (பாடம் [04 - Prompt பொறியியல்](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) மாதிரித் தேர்வு கட்டுப்பாடுகள் முன்பு செய்த வேலையைச் செய்கின்றன.
  - **பகுத்தறிதல் கட்டுப்பாடுகள்** - பகுத்தறிதல் முயற்சி போன்ற அளவுருக்கள்/விரிவான பகுத்தறிவுக்கும் தாமதத்துக்கும் செலவுக்கும் இடையில் சமநிலையை ஏற்படுத்துகின்றன.

  மாதிரிகளை மாற்றுவதற்கு முன், [GPT-6 அளவுரு வழிகாட்டுதலையும்](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) மற்றும் [Azure பகுத்தறிதல் ஆதரவையும்](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) பாருங்கள். பகுத்தறியும் திறன் கொண்ட மாதிரி, மாதிரித் தேர்வுக் கட்டுப்பாடுகளைத் தானாகவே ஏற்றுக்கொள்ளும் என்று கருத முடியாது. குறைந்த டோக்கன் வரம்பில் பகுத்தறிதல் டோக்கன்களும் அடங்கும்; ஆகவே, திரையில் தெளிவாகத் தெரியும் வெளியீட்டுக்கு இடமளிக்க, இந்தச் சிறிய பயிற்சிகளில் பகுத்தறிதலை முடக்குகிறோம்.

## பணி

இந்தப் பணிக்காக, நீங்கள் எதை உருவாக்குவது என்பதைத் தேர்ந்தெடுக்கலாம்.

இதோ சில பரிந்துரைகள்:

- செய்முறை உருவாக்கும் செயலியை மேலும் மேம்படுத்த மாற்றங்கள் செய்யுங்கள். வெப்பநிலை மதிப்புகளையும் prompt-களையும் மாற்றிப் பார்த்து, என்ன உருவாக்க முடியும் என்று ஆராயுங்கள்.
- ஒரு “படிப்புத் துணை” செயலியை உருவாக்குங்கள். இந்தச் செயலி, எடுத்துக்காட்டாக Python போன்ற தலைப்பைப் பற்றிய கேள்விகளுக்குப் பதிலளிக்க வேண்டும். “Python-இல் ஒரு குறிப்பிட்ட தலைப்பு என்ன?” போன்ற prompt-களைப் பயன்படுத்தலாம்; அல்லது ஒரு குறிப்பிட்ட தலைப்புக்கான குறியீட்டைக் காட்டுமாறு கேட்கும் prompt-ஐ உருவாக்கலாம்.
- வரலாற்று உரையாடல் பாட்: ஒரு குறிப்பிட்ட வரலாற்று நபராக நடிக்கும்படி பாட்டுக்கு அறிவுறுத்தி, அவரது வாழ்க்கை மற்றும் காலகட்டம் குறித்த கேள்விகளைக் கேட்டு வரலாற்றை உயிர்ப்பியுங்கள்.

## தீர்வு

### படிப்புத் துணை

கீழே தொடக்க prompt ஒன்று கொடுக்கப்பட்டுள்ளது. அதை எப்படிப் பயன்படுத்தி, உங்கள் விருப்பத்திற்கேற்ப மாற்றலாம் என்று பாருங்கள்.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### வரலாற்று உரையாடல் பாட்

நீங்கள் பயன்படுத்தக்கூடிய சில prompt-கள் இங்கே:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## அறிவுச் சோதனை

வெப்பநிலை என்ற கருத்து என்ன செய்கிறது?

1. வெளியீடு எவ்வளவு சீரற்றதாக இருக்கும் என்பதைக் கட்டுப்படுத்துகிறது.
1. பதில் எவ்வளவு பெரியதாக இருக்கும் என்பதைக் கட்டுப்படுத்துகிறது.
1. எத்தனை டோக்கன்கள் பயன்படுத்தப்படும் என்பதைக் கட்டுப்படுத்துகிறது.

## 🚀 சவால்

பணியில் ஈடுபடும்போது, வெப்பநிலையை மாற்றிப் பாருங்கள்; அதை 0, 0.5, 1 என அமைத்துப் பாருங்கள். 0 என்பது மிகக் குறைந்த பல்வகைத் தன்மையையும், 1 என்பது மிக அதிகமான பல்வகைத் தன்மையையும் குறிக்கிறது என்பதை நினைவில் கொள்ளுங்கள். உங்கள் செயலிக்கு எந்த மதிப்பு சிறப்பாகப் பொருந்துகிறது?

## சிறப்பாகச் செய்துள்ளீர்கள்! உங்கள் கற்றலைத் தொடருங்கள்

இந்தப் பாடத்தை முடித்த பிறகு, எங்கள் [ஜெனரேட்டிவ் AI கற்றல் தொகுப்பைப்](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) பார்த்து, ஜெனரேட்டிவ் AI பற்றிய உங்கள் அறிவை மேலும் வளர்த்துக்கொள்ளுங்கள்!

பாடம் 7-க்குச் சென்று, அங்கே நாம் [அரட்டை செயலிகளை உருவாக்குவது எப்படி என்று பார்ப்போம்](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->