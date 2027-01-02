# செயல்பாட்டு அழைப்புடன் ஒருங்கிணைத்தல்

[![செயல்பாட்டு அழைப்புடன் ஒருங்கிணைத்தல்](../../../translated_images/ta/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

முந்தைய பாடங்களில் இதுவரை நீங்கள் நிறையக் கற்றுக்கொண்டீர்கள். இருப்பினும், இன்னும் மேம்படுத்தலாம். பதிலுடன் தொடர்ந்து வேலை செய்வதை எளிதாக்க, பதில் வடிவத்தை மேலும் சீரானதாகப் பெறுவது போன்ற சில அம்சங்களை மேம்படுத்தலாம். மேலும், எங்கள் பயன்பாட்டைச் செழுமைப்படுத்த பிற மூலங்களிலிருந்து தரவைச் சேர்க்க விரும்பலாம்.

மேலே குறிப்பிடப்பட்டுள்ள சிக்கல்களுக்குத் தீர்வளிப்பதே இந்த அத்தியாயத்தின் நோக்கம்.

## அறிமுகம்

இந்தப் பாடத்தில் உள்ளடக்கப்படுபவை:

- செயல்பாட்டு அழைப்பு என்றால் என்ன, அதன் பயன்பாட்டு நிகழ்வுகள் என்ன என்பதை விளக்குதல்.
- Azure OpenAI-ஐப் பயன்படுத்தி செயல்பாட்டு அழைப்பை உருவாக்குதல்.
- செயல்பாட்டு அழைப்பை ஒரு பயன்பாட்டில் ஒருங்கிணைப்பது எப்படி.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தின் முடிவில், உங்களால் பின்வருவனவற்றைச் செய்ய முடியும்:

- செயல்பாட்டு அழைப்பைப் பயன்படுத்துவதன் நோக்கத்தை விளக்குதல்.
- Azure OpenAI சேவையைப் பயன்படுத்தி செயல்பாட்டு அழைப்பை அமைத்தல்.
- உங்கள் பயன்பாட்டின் பயன்பாட்டு நிகழ்வுக்கான பயனுள்ள செயல்பாட்டு அழைப்புகளை வடிவமைத்தல்.

## சூழல்: செயல்பாடுகள் மூலம் எங்கள் சாட்பாட்டை மேம்படுத்துதல்

இந்தப் பாடத்திற்காக, தொழில்நுட்பப் படிப்புகளைக் கண்டறிய சாட்பாட்டைப் பயன்படுத்த பயனர்களை அனுமதிக்கும் அம்சத்தை எங்கள் கல்வி ஸ்டார்ட்அப்பிற்காக உருவாக்க விரும்புகிறோம். அவர்களின் திறன் நிலை, தற்போதைய பணி மற்றும் ஆர்வமுள்ள தொழில்நுட்பத்திற்குப் பொருந்தும் படிப்புகளைப் பரிந்துரைப்போம்.

இந்தச் சூழலை நிறைவேற்ற, பின்வருவனவற்றின் கலவையைப் பயன்படுத்துவோம்:

- `Azure OpenAI` பயனருக்கான உரையாடல் அனுபவத்தை உருவாக்க.
- `Microsoft Learn Catalog API` பயனர் விடுத்த கோரிக்கையின் அடிப்படையில் படிப்புகளைக் கண்டறிய உதவ.
- `Function Calling` பயனரின் வினவலைப் பெற்று, API கோரிக்கையை உருவாக்க அதை ஒரு செயல்பாட்டிற்கு அனுப்ப.

தொடங்குவதற்கு, முதலில் செயல்பாட்டு அழைப்பை ஏன் பயன்படுத்த விரும்புகிறோம் என்பதைப் பார்ப்போம்:

## செயல்பாட்டு அழைப்பு ஏன்

செயல்பாட்டு அழைப்பு அறிமுகப்படுத்தப்படுவதற்கு முன்பு, LLM-இன் பதில்கள் கட்டமைப்பற்றதாகவும் சீரற்றதாகவும் இருந்தன. பதிலின் ஒவ்வொரு மாறுபாட்டையும் கையாள முடிவதை உறுதிசெய்ய, சிக்கலான சரிபார்ப்புக் குறியீட்டை உருவாக்க வேண்டியிருந்தது. “ஸ்டாக்ஹோமில் தற்போதைய வானிலை என்ன?” போன்ற கேள்விகளுக்குப் பயனர்கள் பதில்களைப் பெற முடியவில்லை. ஏனெனில், மாதிரிகள் பயிற்சித் தரவு இருந்த காலப்பகுதிக்குள் மட்டுமே வரையறுக்கப்பட்டிருந்தன.

Azure OpenAI சேவையின் அம்சமான செயல்பாட்டு அழைப்பு, பின்வரும் வரம்புகளைக் கடக்க உதவுகிறது:

- **சீரான பதில் வடிவம்**. பதில் வடிவத்தை நம்மால் சிறப்பாகக் கட்டுப்படுத்த முடிந்தால், அந்தப் பதிலைத் தொடர்ந்து பிற அமைப்புகளுடன் எளிதாக ஒருங்கிணைக்கலாம்.
- **வெளிப்புறத் தரவு**. உரையாடல் சூழலில் பயன்பாட்டின் பிற மூலங்களிலிருந்து தரவைப் பயன்படுத்தும் திறன்.

## ஒரு சூழலின் மூலம் சிக்கலை விளக்குதல்

> நீங்கள் [சேர்க்கப்பட்ட நோட்புக்கைப்](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) பயன்படுத்திப் பின்வரும் சூழலை இயக்குமாறு பரிந்துரைக்கிறோம். செயல்பாடுகள் எவ்வாறு இந்தச் சிக்கலைத் தீர்க்க உதவும் என்பதை விளக்குவதால், நீங்கள் தொடர்ந்து வாசிக்கவும் செய்யலாம்.

பதில் வடிவச் சிக்கலை விளக்கும் உதாரணத்தைப் பார்ப்போம்:

மாணவர்களுக்குச் சரியான படிப்பைப் பரிந்துரைக்க, அவர்களின் தரவைக் கொண்ட ஒரு தரவுத்தளத்தை உருவாக்க விரும்புகிறோம் என்று வைத்துக்கொள்வோம். கீழே, தரவின் அடிப்படையில் ஒன்றுக்கொன்று மிகவும் ஒத்த இரண்டு மாணவர் விளக்கங்கள் உள்ளன.

1. எங்கள் Azure OpenAI வளத்துடன் இணைப்பை உருவாக்கவும்:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   கீழே, Azure OpenAI-உடனான எங்கள் இணைப்பை உள்ளமைப்பதற்கான Python குறியீடு உள்ளது. நாங்கள் v1 endpoint-ஐப் பயன்படுத்துவதால், அமைக்க வேண்டியது `api_key` மற்றும் `base_url` (இல்லை `api_version` தேவைப்படுகிறது).

1. மாறிகளைப் பயன்படுத்தி இரண்டு மாணவர் விளக்கங்களை உருவாக்குதல் `student_1_description` மற்றும் `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   மேலே உள்ள மாணவர் விளக்கங்களைத் தரவைப் பிரித்தெடுக்க ஒரு LLM-க்கு அனுப்ப விரும்புகிறோம். இந்தத் தரவைப் பின்னர் எங்கள் பயன்பாட்டில் பயன்படுத்தி, API-க்கு அனுப்பவோ அல்லது தரவுத்தளத்தில் சேமிக்கவோ முடியும்.

1. எங்களுக்கு ஆர்வமுள்ள தகவல்களைக் குறிப்பிடும் இரண்டு ஒரே மாதிரியான அறிவுறுத்தல்களை உருவாக்குவோம்:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   மேலே உள்ள அறிவுறுத்தல்கள் தகவல்களைப் பிரித்தெடுத்து, பதிலை JSON வடிவத்தில் வழங்குமாறு LLM-க்கு அறிவுறுத்துகின்றன.

1. அறிவுறுத்தல்களையும் Azure OpenAI-உடனான இணைப்பையும் அமைத்த பிறகு, இப்போது இதைப் பயன்படுத்தி அறிவுறுத்தல்களை LLM-க்கு அனுப்புவோம் `client.responses.create`அறிவுறுத்தலை இதில் சேமிக்கிறோம் `input` மாறிக்கு, பங்கையும் இதற்கு ஒதுக்குகிறோம் `user`. இது, சாட்பாட்டில் பயனர் ஒரு செய்தியை எழுதியது போலச் செய்வதற்காகும்.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

இப்போது இரண்டு கோரிக்கைகளையும் LLM-க்கு அனுப்பி, பதிலை இவ்வாறு கண்டறிந்து ஆராயலாம் `openai_response1.output_text`.

1. இறுதியாக, அழைப்பதன் மூலம் பதிலை JSON வடிவத்திற்கு மாற்றலாம் `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   பதில் 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   பதில் 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   அறிவுறுத்தல்களும் ஒன்றாகவும் விளக்கங்கள் ஒத்ததாகவும் இருந்தாலும், `Grades` பண்பின் மதிப்புகள் வெவ்வேறு வடிவத்தில் அமைக்கப்படுவதைக் காண்கிறோம்; சில நேரங்களில் நாம் பெறக்கூடிய வடிவம் `3.7` அல்லது `3.7 GPA` எடுத்துக்காட்டாக.

   எழுதப்பட்ட அறிவுறுத்தலின் வடிவிலுள்ள கட்டமைப்பற்ற தரவை LLM பெறுவதால் இந்த முடிவு கிடைக்கிறது; அதற்குப் பதிலாகக் கட்டமைப்பற்ற தரவையும் அது வழங்குகிறது. இந்தத் தரவைச் சேமிக்கும்போதோ பயன்படுத்தும்போதோ எதை எதிர்பார்க்கலாம் என்பதை அறிய, நமக்குக் கட்டமைக்கப்பட்ட வடிவம் தேவை.

அப்படியானால், வடிவமைப்புச் சிக்கலை எவ்வாறு தீர்ப்பது? செயல்பாட்டு அழைப்பைப் பயன்படுத்துவதன் மூலம், கட்டமைக்கப்பட்ட தரவைப் பெறுவதை உறுதிசெய்யலாம். செயல்பாட்டு அழைப்பைப் பயன்படுத்தும்போது, LLM உண்மையில் எந்தச் செயல்பாட்டையும் அழைப்பதோ இயக்குவதோ இல்லை. அதற்குப் பதிலாக, அதன் பதில்களை LLM பின்பற்றுவதற்கான கட்டமைப்பை உருவாக்குகிறோம். பின்னர், எங்கள் பயன்பாடுகளில் எந்தச் செயல்பாட்டை இயக்க வேண்டும் என்பதை அறிய அந்தக் கட்டமைக்கப்பட்ட பதில்களைப் பயன்படுத்துகிறோம்.

![செயல்பாட்டு ஓட்டம்](../../../translated_images/ta/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

செயல்பாட்டிலிருந்து திரும்பப் பெறப்படுவதை நாம் எடுத்து மீண்டும் LLM-க்கு அனுப்பலாம். பின்னர், பயனரின் வினவலுக்குப் பதிலளிக்க LLM இயல்பான மொழியில் பதிலளிக்கும்.

## செயல்பாட்டு அழைப்புகளுக்கான பயன்பாட்டு நிகழ்வுகள்

செயல்பாட்டு அழைப்புகள் உங்கள் பயன்பாட்டை மேம்படுத்தக்கூடிய பல்வேறு பயன்பாட்டு நிகழ்வுகள் உள்ளன:

- **வெளிப்புறக் கருவிகளை அழைத்தல்**. பயனர்களின் கேள்விகளுக்குப் பதிலளிப்பதில் சாட்பாட்கள் சிறந்தவை. செயல்பாட்டு அழைப்பைப் பயன்படுத்துவதன் மூலம், சில பணிகளைச் செய்ய பயனர்களிடமிருந்து வரும் செய்திகளைச் சாட்பாட்கள் பயன்படுத்தலாம். எடுத்துக்காட்டாக, ஒரு மாணவர் சாட்பாட்டிடம் “இந்தப் பாடத்தில் எனக்கு கூடுதல் உதவி தேவை என்று எனது பயிற்றுநருக்கு மின்னஞ்சல் அனுப்பு” என்று கேட்கலாம். இதனால் ஒரு செயல்பாட்டு அழைப்பைச் செய்ய முடியும் `send_email(to: string, body: string)`

- **API அல்லது தரவுத்தள வினவல்களை உருவாக்குதல்**. இயல்பான மொழியில் தகவலைக் கேட்கும் பயனர்களின் கோரிக்கை, வடிவமைக்கப்பட்ட வினவலாகவோ API கோரிக்கையாகவோ மாற்றப்படும். “கடைசிப் பணியை முடித்த மாணவர்கள் யார்?” என்று கேட்கும் ஆசிரியர் இதற்கு ஓர் எடுத்துக்காட்டு; இந்தக் கோரிக்கை, பெயரிடப்பட்ட ஒரு செயல்பாட்டை அழைக்கலாம் `get_completed(student_name: string, assignment: int, current_status: string)`

- **கட்டமைக்கப்பட்ட தரவை உருவாக்குதல்**. பயனர்கள் உரையின் ஒரு பகுதியையோ CSV-யையோ எடுத்துக்கொண்டு, அதிலிருந்து முக்கியமான தகவல்களைப் பிரித்தெடுக்க LLM-ஐப் பயன்படுத்தலாம். எடுத்துக்காட்டாக, ஒரு மாணவர், அமைதி ஒப்பந்தங்கள் குறித்த Wikipedia கட்டுரையை AI நினைவட்டைகளை உருவாக்கும் வகையில் மாற்றலாம். இதை ஒரு செயல்பாட்டைப் பயன்படுத்திச் செய்யலாம் `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## உங்கள் முதல் செயல்பாட்டு அழைப்பை உருவாக்குதல்

செயல்பாட்டு அழைப்பை உருவாக்கும் செயல்முறையில் 3 முக்கியப் படிகள் உள்ளன:

1. **அழைத்தல்** உங்கள் செயல்பாடுகளின் பட்டியலுடன் Responses API-ஐ (கருவிகள்) மற்றும் பயனர் செய்தி.
2. **வாசித்தல்** செயலைச் செய்வதற்காக மாதிரியின் பதிலை வாசித்தல்; அதாவது, ஒரு செயல்பாட்டையோ API அழைப்பையோ இயக்குதல்.
3. **செய்தல்** செயல்பாட்டிலிருந்து கிடைத்த பதிலுடன் Responses API-க்கு மீண்டும் ஒரு அழைப்பைச் செய்து, அந்தத் தகவலைப் பயன்படுத்தி பயனருக்கான பதிலை உருவாக்குதல்.

![LLM ஓட்டம்](../../../translated_images/ta/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### படி 1 - செய்திகளை உருவாக்குதல்

முதல் படியாக, ஒரு பயனர் செய்தியை உருவாக்க வேண்டும். உரை உள்ளீட்டின் மதிப்பைப் பயன்படுத்தி இதை மாறும் வகையில் அமைக்கலாம் அல்லது இங்கே ஒரு மதிப்பை ஒதுக்கலாம். Responses API-ஐப் பயன்படுத்துவது இதுவே முதல் முறை என்றால், நாம் வரையறுக்க வேண்டியது `role` மற்றும் `content` செய்தியின்.

என்பது `role` ஆக இருக்கலாம் `system` (விதிகளை உருவாக்குதல்), `assistant` (மாதிரி) அல்லது `user` (இறுதிப் பயனர்). செயல்பாட்டு அழைப்பிற்கு, இதை இவ்வாறு ஒதுக்குவோம் `user` மற்றும் ஓர் எடுத்துக்காட்டுக் கேள்வி.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

வெவ்வேறு பங்குகளை ஒதுக்குவதன் மூலம், ஏதாவது சொல்வது அமைப்பா அல்லது பயனரா என்பது LLM-க்கு தெளிவாகிறது; இதனால் LLM தொடர்ந்து உருவாக்கக்கூடிய உரையாடல் வரலாற்றை அமைக்க உதவுகிறது.

### படி 2 - செயல்பாடுகளை உருவாக்குதல்

அடுத்து, ஒரு செயல்பாட்டையும் அதன் அளவுருக்களையும் வரையறுப்போம். இங்கே ஒரு செயல்பாட்டை மட்டும் பயன்படுத்துவோம்; அதன் பெயர் `search_courses` ஆனால் பல செயல்பாடுகளை உருவாக்கலாம்.

> **முக்கியம்** : செயல்பாடுகள் LLM-க்கான system செய்தியில் சேர்க்கப்படுவதுடன், உங்களுக்குக் கிடைக்கும் டோக்கன்களின் அளவிலும் கணக்கில் எடுத்துக்கொள்ளப்படும்.

கீழே, செயல்பாடுகளை உருப்படிகளின் அணிவரிசையாக உருவாக்குகிறோம். ஒவ்வொரு உருப்படியும், பின்வரும் பண்புகளைக் கொண்ட தட்டையான Responses API வடிவிலுள்ள ஒரு கருவியாகும் `type`, `name`, `description` மற்றும் `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

ஒவ்வொரு செயல்பாட்டு நிகழ்வையும் கீழே மேலும் விரிவாக விளக்குவோம்:

- `name` நாம் அழைக்கப்பட வேண்டும் என்று விரும்பும் செயல்பாட்டின் பெயர்.
- `description` செயல்பாடு எவ்வாறு செயல்படுகிறது என்பதற்கான விளக்கம் இது. இங்கே குறிப்பாகவும் தெளிவாகவும் இருப்பது முக்கியம்.
- `parameters` மாதிரி தனது பதிலில் உருவாக்க வேண்டும் என்று நீங்கள் விரும்பும் மதிப்புகள் மற்றும் வடிவங்களின் பட்டியல். அளவுருக்கள் அணிவரிசையில் உள்ள உருப்படிகளுக்குப் பின்வரும் பண்புகள் இருக்கும்:
  1.  `type` பண்புகளின் தரவு வகை இதில் சேமிக்கப்படும்.
  1.  `properties` மாதிரி தனது பதிலுக்குப் பயன்படுத்தும் குறிப்பிட்ட மதிப்புகளின் பட்டியல்
      1. `name` வடிவமைக்கப்பட்ட பதிலில் மாதிரி பயன்படுத்தும் பண்பின் பெயரே விசையாகும்; எடுத்துக்காட்டாக, `product`.
      1. `type` இந்தப் பண்பின் தரவு வகை; எடுத்துக்காட்டாக, `string`.
      1. `description` குறிப்பிட்ட பண்பின் விளக்கம்.

ஒரு விருப்பப் பண்பும் உள்ளது `required` - செயல்பாட்டு அழைப்பை நிறைவு செய்யத் தேவையான பண்பு.

### படி 3 - செயல்பாட்டு அழைப்பைச் செய்தல்

ஒரு செயல்பாட்டை வரையறுத்த பிறகு, அதை Responses API-க்கான அழைப்பில் சேர்க்க வேண்டும். இதைச் செய்ய, கோரிக்கையில் சேர்ப்போம் `tools` . இந்தச் சூழலில் `tools=functions`.

அமைப்பதற்கான விருப்பமும் உள்ளது `tool_choice` என `auto`. இதன் பொருள், எந்தச் செயல்பாட்டை அழைக்க வேண்டும் என்பதை நாமே ஒதுக்குவதற்குப் பதிலாக, பயனர் செய்தியின் அடிப்படையில் அதை LLM தீர்மானிக்க அனுமதிப்போம்.

அழைக்கும் சில குறியீடுகள் கீழே உள்ளன `client.responses.create`, எவ்வாறு அமைக்கிறோம் என்பதைக் கவனியுங்கள் `tools=functions` மற்றும் `tool_choice="auto"` இதனால், நாம் வழங்கும் செயல்பாடுகளை எப்போது அழைக்க வேண்டும் என்பதை LLM தேர்வுசெய்ய முடிகிறது:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

இப்போது திரும்ப வரும் பதிலில் ஒரு `function_call` உருப்படி `response.output` பின்வருமாறு இருப்பதைக் காணலாம்:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

இங்கே செயல்பாடு எவ்வாறு `search_courses` அழைக்கப்பட்டது, மேலும் அதற்கான வாதங்கள் என்ன என்பதையும் காணலாம்; இவை `arguments` JSON பதிலில் உள்ள பண்பில் பட்டியலிடப்பட்டுள்ளன.

LLM கண்டறிந்த முடிவின்படி, செயல்பாட்டின் வாதங்களுக்குப் பொருந்தும் தரவை, Responses API அழைப்பில் வழங்கப்பட்ட `input` அளவுருவின் மதிப்பிலிருந்து பிரித்தெடுத்தது. நினைவூட்டலாக, கீழே `messages` மதிப்பு உள்ளது:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

நீங்கள் காண்பதுபோல், `student`, `Azure` மற்றும் `beginner` இதிலிருந்து பிரித்தெடுக்கப்பட்டு `messages` செயல்பாட்டிற்கான உள்ளீடாக அமைக்கப்பட்டது. இவ்வாறு செயல்பாடுகளைப் பயன்படுத்துவது, அறிவுறுத்தலிலிருந்து தகவல்களைப் பிரித்தெடுக்கவும், LLM-க்கு கட்டமைப்பை வழங்கவும், மீண்டும் பயன்படுத்தக்கூடிய செயல்பாட்டை உருவாக்கவும் சிறந்த வழியாகும்.

அடுத்து, இதை எங்கள் பயன்பாட்டில் எவ்வாறு பயன்படுத்தலாம் என்பதைப் பார்க்க வேண்டும்.

## ஒரு பயன்பாட்டில் செயல்பாட்டு அழைப்புகளை ஒருங்கிணைத்தல்

LLM-இலிருந்து கிடைத்த வடிவமைக்கப்பட்ட பதிலைச் சோதித்த பிறகு, இப்போது இதை ஒரு பயன்பாட்டில் ஒருங்கிணைக்கலாம்.

### ஓட்டத்தை நிர்வகித்தல்

இதை எங்கள் பயன்பாட்டில் ஒருங்கிணைக்க, பின்வரும் படிகளைப் பின்பற்றுவோம்:

1. முதலில், OpenAI சேவைகளுக்கான அழைப்பைச் செய்து, பதிலிலிருந்து செயல்பாட்டு அழைப்பு உருப்படிகளைப் பிரித்தெடுப்போம் `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Microsoft Learn API-ஐ அழைத்து படிப்புகளின் பட்டியலைப் பெறும் செயல்பாட்டை இப்போது வரையறுப்போம்:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   இப்போது `functions` மாறியில் அறிமுகப்படுத்தப்பட்ட செயல்பாட்டுப் பெயர்களுடன் பொருந்தும் உண்மையான Python செயல்பாட்டை உருவாக்குவதைக் கவனியுங்கள். எங்களுக்குத் தேவையான தரவைப் பெறுவதற்காக உண்மையான வெளிப்புற API அழைப்புகளையும் செய்கிறோம். இந்தச் சூழலில், பயிற்சி தொகுதிகளைத் தேட Microsoft Learn API-ஐப் பயன்படுத்துகிறோம்.

சரி, நாங்கள் உருவாக்கிவிட்டோம் `functions` மாறிகளையும் அதற்கேற்ப ஒரு Python செயல்பாட்டையும். இந்த இரண்டையும் எவ்வாறு ஒன்றிணைக்க வேண்டும் என்றும் எங்கள் Python செயல்பாட்டை அழைக்க வேண்டும் என்றும் LLM-க்கு எப்படித் தெரிவிப்பது?

1. Python செயல்பாட்டை அழைக்க வேண்டுமா என்பதை அறிய, LLM பதிலில் ஒரு `function_call` உருப்படி உள்ளதா எனப் பார்த்து, அதில் குறிப்பிடப்பட்டுள்ள செயல்பாட்டை அழைக்க வேண்டும். அந்தச் சரிபார்ப்பை கீழே காண்பதுபோல் செய்யலாம்:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   செயல்பாட்டின் பெயரையும் வாதங்களையும் பிரித்தெடுத்து, அழைப்பைச் செய்வதை இந்த மூன்று வரிகள் உறுதிசெய்கின்றன:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   எங்கள் குறியீட்டை இயக்கியதில் கிடைத்த வெளியீடு கீழே உள்ளது:

   **வெளியீடு**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. இப்போது புதுப்பிக்கப்பட்ட செய்தியை `messages` LLM-க்கு அனுப்புவோம்; இதனால் API JSON வடிவிலான பதிலுக்குப் பதிலாக இயல்பான மொழிப் பதிலைப் பெறலாம்.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **வெளியீடு**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## பணி

Azure OpenAI Function Calling பற்றிய உங்கள் கற்றலைத் தொடர, நீங்கள் உருவாக்கக்கூடியவை:

- கற்பவர்கள் மேலும் பல பாடநெறிகளைக் கண்டறிய உதவக்கூடிய செயல்பாட்டிற்கான கூடுதல் அளவுருக்கள்.
- கற்பவரின் தாய்மொழி போன்ற கூடுதல் தகவல்களைப் பெறும் மற்றொரு செயல்பாட்டு அழைப்பை உருவாக்குங்கள்
- செயல்பாட்டு அழைப்பு மற்றும்/அல்லது API அழைப்பு ஆகியவை பொருத்தமான பாடநெறிகள் எதையும் வழங்காவிட்டால், பிழைக் கையாளுதலை உருவாக்குங்கள்

குறிப்பு: [Learn API குறிப்பு ஆவணங்களைப்](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) பின்பற்றி, இந்தத் தரவு எங்கு, எவ்வாறு கிடைக்கிறது என்பதைப் பாருங்கள்.

## அருமையான பணி! பயணத்தைத் தொடருங்கள்

இந்தப் பாடத்தை முடித்த பிறகு, உங்கள் [உருவாக்கும் AI கற்றல் தொகுப்பைப்](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) பார்த்து, உருவாக்கும் AI பற்றிய உங்கள் அறிவை மேலும் வளர்த்துக்கொள்ளுங்கள்!

பாடம் 12-க்குச் செல்லுங்கள்; அங்கு நாம் எவ்வாறு [AI பயன்பாடுகளுக்கான UX-ஐ வடிவமைப்பது என்பதைப் பார்ப்போம்](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->