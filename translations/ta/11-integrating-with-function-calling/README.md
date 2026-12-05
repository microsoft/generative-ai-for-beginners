# செயல்பாடு அழைப்புடன் ஒருங்கிணைத்தல்

[![செயல்பாடு அழைப்புடன் ஒருங்கிணைத்தல்](../../../translated_images/ta/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

முந்தைய பாடங்களில் நீங்கள் இதுவரை நல்ல அளவு கற்றுக்கொண்டுள்ளீர்கள். இருப்பினும், நாம் மேலும் மேம்படுத்த முடியும். சில விஷயங்கள் நம்மால் நோக்கப்பட வேண்டியுள்ளது என்பது பதிலின் ஒற்றுமையான வடிவமைப்பை எப்படிப் பெறுவது என்பதையும், பதிலை கீழ்த்தரத்திற்கு எளிதாங்கள் வேலை செய்ய உதவும் முறையையும் உள்ளது. அதேபோல், நம்முடைய பயன்பாட்டை மேலும் செல்வாக்குமிக்கதாக்க மற்ற மூலம் தரவையும் சேர்க்க விரும்பலாம்.

மேற்படி கேள்விகளைக் குழுத்திசத்தால் இந்த அத்தியாயம் தீர்க்க முயற்சிக்கிறது.

## அறிமுகம்

இந்த பாடத்தில் நாம் படிப்போம்:

- செயல்பாடு அழைப்பின் பொருள் மற்றும் அதன் பயன்பாடுகளை விளக்குவது.
- Azure OpenAI பயன்படுத்தி செயல்பாடு அழைப்பை உருவாக்குவது.
- செயல்பாடு அழைப்பை பயன்பாட்டில் ஒருங்கிணைப்பது எப்படி என்பதைப் பற்றி.

## கற்றல் குறிக்கோள்கள்

இந்த பாடம் முடிவில் நாமைச் செய்யக்கூடியவை:

- செயல்பாடு அழைப்பின் நோக்கத்தை விளக்கக்கூடியது.
- Azure OpenAI சேவையை பயன்படுத்தி செயல்பாடு அழைப்பை அமைக்கக்கூடியது.
- உங்கள் பயன்பாட்டிற்கான சிறந்த செயல்பாடு அழைப்புகளை வடிவமைக்கக்கூடியது.

## சூழல்: நமது chatbot ஐ செயல்பாடுகளால் மேம்படுத்துதல்

இந்த ஆபீசில், நமது கல்வி நிறுவனம் பயனர்கள் தொழில்நுட்ப பாடங்கள் கண்டுபிடிக்க chatbot பயன்படுத்தும் அம்சத்தை உருவாக்க விரும்புகிறது. நாங்கள் அவர்களின் திறன் நிலை, தற்போதைய பங்கு மற்றும் ஆர்வமான தொழில்நுட்பத்துடன் பொருந்தும் பாடங்களை பரிந்துரைக்க செய்வோம்.

இந்த சூழலை முடிக்க, நாம் பின்வரும் ஒன்றிணைப்பை பயன்படுத்துவோம்:

- `Azure OpenAI` பயனருக்கான சந்திப்பு அனுபவத்தை உருவாக்க.
- `Microsoft Learn Catalog API` பயனரின் கோரிக்கையின் அடிப்படையில் பாடங்களை கண்டுபிடிக்க உதவ.
- `Function Calling` பயனரின் கேள்வியை எடுத்து, API கோரிக்கையைச் செய்ய ஒரு செயல்பாடுக்கு அனுப்ப.

துவக்குவதற்காக, முதலாவதாக செயல்பாடு அழைப்பை ஏன் நாம் பயன்படுத்த நினைக்கிறோம் என்பதை பார்ப்போம்:

## செயல்பாடு அழைப்பின் காரணம்

செயல்பாடு அழைப்புக்கு முன்பு, LLM இன் பதில்கள் அமைப்பற்றதும் ஒற்றுமையற்றவையும் ஆகின. உருவாக்குநர்கள் பதிலின் மாற்றங்களை கையாளுவதற்கு கடுமையான சரிபார்ப்பு நிரலை எழுத வேண்டியிருந்தது. משתמשக்கள் "ஸ்டாக்ஹோலத்தில் தற்போதைய வானிலை என்ன?" போன்ற கேள்விகளுக்கு பதில் பெற முடியவில்லை. இதற்கான காரணம் மாடல்கள் பயிற்சித்த தரவின் காலத்துக்கு மட்டுப்பட்டிருந்தது.

செயல்பாடு அழைப்பும் Azure OpenAI சேவையின் ஒரு அம்சமாக, பின்வரும் குறைகளை கடக்க உதவுகிறது:

- **ஒற்றுமையான பதில் வடிவம்**. பதில் வடிவமைப்பை சிறப்பாக கட்டுப்படுத்தக்கூடியால், நம்மால் பதிலை பிற அமைப்புகளில் எளிதில் ஒருங்கிணைக்க முடியும்.
- **புறத் தரவு**. பயன்பாட்டின் பிற மூலங்கள் தரவுகளை சந்தை தொடர்பிலுள் பயன்படுத்தும் திறன்.

## ஒரு சூழல் மூலம் பிரச்சினையை விளக்குதல்

> கீழேயுள்ள சூழலை இயக்க விரும்பினால் [உள்ளடக்கப்பட்ட நோட்புக்](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) பயன்படுத்த பரிந்துரைக்கிறோம். இல்லை என்றால், நாம் பிரச்சினையை விளக்கும் நோக்கில் படிப்பதற்கும் முடியும்.

பதிலின் வடிவமைப்பு பிரச்சினையை விளக்கும் உதாரணத்தைக் காண்போம்:

நாங்கள் மாணவர் தரவுகளுக்கான தரவுத்தளத்தை உருவாக்க விரும்புகிறோம், அதன் மூலம் சரியான பாடங்களை அவர்களுக்கு பரிந்துரைக்க. கீழே இரண்டு மாணவர் விவரங்களை காணலாம், அவை தரவில் மிகவும் ஒத்திருக்கின்றன.

1. Azure OpenAI வளத்திற்கு இணைப்பு இணைத்துவிடுதல்:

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

   கீழே Azure OpenAI-க்கு இணைப்பை உள்ளமைவுசெய்யும் Python குறியீடு உள்ளது. v1 தொடர்ச்சி முனையில் பயன்படுத்துவதால், `api_key` மற்றும் `base_url` மட்டுமே அமைக்க வேண்டும் (கட்டாயம் `api_version` இல்லை).

1. மாணவர் விவரங்களை உருவாக்குதல், இரண்டு மாற்றிலுள்ள `student_1_description` மற்றும் `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   மேலே வழங்கிய மாணவர் விவரங்களை LLM க்கு அனுப்பி, தரவை பகுப்பாய்வு செய்யுகிறோம். இந்த தரவு பின்னர் நமது பயன்பாட்டில் பயன்படுத்தப்படலாம் அல்லது API க்கு அனுப்பப்படலாம், அல்லது தரவுத்தளத்தில் சேமிக்கப்படுகிறது.

1. LLM எப்படி தகவலை எடுக்க வேண்டும் என்பதற்கான இரண்டு ஒரே மாதிரிப் பிரொம்ப்ட்களை உருவாக்குவோம்:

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

   மேலே குறிப்பிட்டுள்ள பிரொம்ப்ட்கள் LLM க்கு தகவலை எடுத்து JSON வடிவில் பதில் அளிக்கச் சொல்கின்றன.

1. பிரொம்ப்ட்கள் மற்றும் Azure OpenAI இணைப்பை அமைத்த பிறகு, `client.responses.create` மூலம் பிரொம்ப்ட்களை LLM க்கு அனுப்புவோம். பிரொம்ப்டை `input` என்ற மாற்றியில் வைப்போம் மற்றும் வேடிக்கினை `user` ஆக அமைப்போம். இது chatbot இல் பயனர் சுட்டி எழுதுவது போல இருக்க.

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

இப்போது இரு கோரிக்கைகளையும் LLM க்கு அனுப்பி, பதிலை `openai_response1.output_text` மூலம் கண்டுபிடித்து பார்ப்போம்.

1. இறுதியாக, பதிலை JSON வடிவிற்கு மாற்ற `json.loads` அழைக்கலாம்:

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

   பிரொம்ப்ட்கள் ஒரே மாதிரி இருந்தாலும் மற்றும் விவரங்கள் ஒத்தாலும், `Grades` சொத்துக்களின் மதிப்புகள் வெவ்வேறு வடிவில் காணப்படுகிறது, உதாரணமாக `3.7` அல்லது `3.7 GPA` வடிவத்திலாக கிடைக்கலாம்.

   இந்த முடிவுக்கு காரணம், LLM எழுதப்பட்ட பிரொம்ப்ட் வடிவத்தில் அமைப்பற்ற தரவை எடுத்துக் கொள்கிறது, பதிலும் அமைப்பற்றதாக உருவாகிறது. நமக்கு அமைப்புத்திட்டம் தேவை, அதனால் தரவை சேமிக்கும் போது அல்லது பயன்படுத்தும் போது என்ன எதிர்பார்க்க வேண்டும் என்று தெரியும்.

அப்போதைய, எப்படி இந்த வடிவமைப்புப் பிரச்சினையைத் தீர்க்கலாம்? செயல்பாடு அழைப்பைப் பயன்படுத்துவதன் மூலம், நாங்கள் அமைப்புள்ள தரவை திரும்ப பெறுவோம் என்று உறுதி செய்கிறோம். செயல்பாடு அழைப்பைப் பயன்படுத்தும் போது, LLM செயல்பாடுகளை இயக்கு அல்லது அழைக்கவில்லை. பதிலுக்கு பின்பற்ற மிகைப்படுத்திய அமைப்பை நாங்கள் உருவாக்குவோம். அந்த அமைப்புள்ள பதில்களைப் பயன்படுத்தி, எந்த செயல்பாட்டை இயக்க வேண்டும் என்பது தெரிந்துகொள்ளலாம்.

![செயல்பாடு பாய்ச்சி](../../../translated_images/ta/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

பின்னர் செயல்பாட்டிலிருந்து வரும் பதிலை எடுத்து LLM க்கு மீண்டும் அனுப்பலாம். LLM அப்பொழுது இயல்பான மொழியில் பயனரின் கேள்விக்கு பதிலளிக்கும்.

## செயல்பாடு அழைப்புகளைப் பயன்படுத்தும் பயன்பாடுகள்

செயல்பாடு அழைப்புகள் உங்கள் பயன்பாட்டை மேம்படுத்த பல விதமான பயன்பாடுக்கள் உள்ளன போன்றவை:

- **புற கருவிகள் அழைத்தல்**. Chatbot க்கள் பயனர்களின் கேள்விகளுக்கு பதில் அளிப்பதற்கு சிறந்தவை. செயல்பாடு அழைப்பை பயன்படுத்தி, chatbot கள் பயனரின் செய்திகளைக் கொண்டு சில பணிகளை முடிக்க முடியும். உதாரணமாக, ஒரு மாணவர் chatbot க்கு "என் பயிற்சியாளருக்கு, இந்த பாடத்தில் அதிக உதவி தேவை என்று ஒரு மின்னஞ்சல் அனுப்பு" என்று கேட்கலாம். இதுவே `send_email(to: string, body: string)` என்ற செயல்பாட்டை அழைக்கலாம்.

- **API அல்லது தரவுத்தள கேள்விகள் உருவாக்குதல்**. பயனர்கள் இயல்பான மொழி மூலம் தகவலை கண்டறிந்து, அதை சரியான வடிவில் கேள்வியோ API கோரிக்கையோ ஆக மாற்றலாம். உதாரணமாக, ஒரு ஆசான் "நிகழ்ந்த கடைசி பணியை முடித்த மாணவர்கள் யார்?" என்று கேட்டால், `get_completed(student_name: string, assignment: int, current_status: string)` என்ற செயல்பாட்டை அழைக்கலாம்.

- **அமைப்புள்ள தரவு உருவாக்கம்**. பயனர்கள் ஒரு உரை தொகுதி அல்லது CSV இல் இருந்து முக்கிய தகவலை LLM பயன்படுத்தி எடுக்கலாம். உதாரணமாக, ஒரு மாணவர் Wikipedia ல் அமைதிசார் ஒப்பந்தங்கள் பற்றி கட்டுரையை AI ஃபிளாஷ்க்கார்ட்களாக மாற்றலாம். இது `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)` என்ற செயல்பாடு மூலம் செய்யப்படலாம்.

## உங்கள் முதல் செயல்பாடு அழைப்பை உருவாக்குதல்

செயல்பாடு அழைப்பை உருவாக்கும் செயல்முறை 3 முக்கிய படிகளை கொண்டுள்ளது:

1. உங்கள் செயல்பாடுகள் (கருவிகள்) பட்டியலுடன் Responses API க்கு அழைக்கல் மற்றும் பயனர் செய்தி அனுப்பல்.
2. மாடல் பதிலை வாசித்து ஒரு செயலை செய்யுதல், அதாவது செயல்பாடு அல்லது API அழைப்பை இயக்கு.
3. உங்கள் செயல்பாட்டின் பதிலை Responses API க்கு அனுப்பி, அந்த தகவலை பயனருக்கு பதில் உருவாக்க பயன்படுத்தல்.

![LLM பாய்ச்சி](../../../translated_images/ta/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### படி 1 - செய்திகள் உருவாக்குதல்

முதலாவது படி ஒரு பயனர் செய்தியை உருவாக்குவதாகும். இது டைனமிக்கமாக ஒரு உரை உள்ளீட்டின் மதிப்பைப் பெற்று ஒதுக்கலாம் அல்லது நீங்கள் இங்கே ஒரு மதிப்பினை ஒதுக்கலாம். Responses API உடன் முதன்முறையாக பணியாற்றினால், `role` மற்றும் `content` ஐ வரையறுக்க வேண்டும்.

`role` என்பது `system` (நியமங்கள் உருவாக்குவது), `assistant` (மாடல்) அல்லது `user` (இயல்புநிலை பயனர்) ஆக இருக்கலாம். செயல்பாடு அழைப்பிற்கு, நாங்கள் இதனை `user` ஆகவும் ஒரு உதாரணக் கேள்வியுடன் வழங்குவோம்.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

வேறுபட்ட வேடிக்கை ஒதுக்குவது மூலம், அது LLM-க்கு அது ஒரு அமைப்பு கூறுவதாகவோ அல்லது பயனர் என்பதாய்ச் சொல்லப்படுகிறது என்பதைக் தெளிவாகச் செய்கிறது, இது LLM உரையாடல் வரலாறை கட்டியெடுக்க உதவுகிறது.

### படி 2 - செயல்பாடுகள் உருவாக்குதல்

பிறகு, ஒரு செயல்பாடு மற்றும் அதன் அளவுருக்களை வரையறுப்போம். இங்கே நாம் ஒரு செயல்பாடு மட்டும் உருவாக்குகின்றோம், அது `search_courses` என அழைக்கப்படும், ஆனால் பல செயல்பாடுகளை உருவாக்கலாம்.

> **முக்கியம்** : செயல்பாடுகள் LLM-க்கு அனுப்பப்படும் அமைப்பு செய்தியில் சேர்க்கப்படுகின்றன மற்றும் உங்கள் கிடைக்கும் டோக்கன் கணக்கில் சேர்க்கப்படும்.

கீழே, நாங்கள் செயல்பாடுகளை உருப்படிகளின் வரிசையாக உருவாக்கினோம். ஒவ்வொரு உருப்படியும் ஒரு கருவி ஆகும் Responses API நெறிமுறையின் வடிவில், பின்வரும் சொத்துகளைக் கொண்டது: `type`, `name`, `description` மற்றும் `parameters`:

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

இப்போது, ஒவ்வொரு செயல்பாடு உதாரணத்தையும் விரிவாக விவரிப்போம்:

- `name` -நாம் அழைக்க வேண்டிய செயல்பாட்டின் பெயர்.
- `description` -இந்த செயல்பாட்டின் வேலை செய்முறை விளக்கம். இது தெளிவாகவும் விஷயமாகவும் இருக்க வேண்டும்.
- `parameters` - மாடல் பதிலில் உருவாக்க வேண்டிய மதிப்புகளின் பட்டியல் மற்றும் வடிவம். அளவுருக்களின் வரிசையில் உள்ள உருப்படிகள் பின்வரும் சொத்துகளை உள்ளடக்கியவை:
  1. `type` - சொத்துக்களை சேமிக்கும் தரவின் வகை.
  1. `properties` - பதிலுக்கு மாடல் பயன்படுத்தும் மதிப்புகளின் பட்டியல்.
      1. `name` - இந்த பெயர், மாடல் வடிவமைக்கப்பெறும் பதிலில் இக்கீயாக பயன்படுத்தப்படும், உதாரணமாக, `product`.
      1. `type` - இந்த சொத்துக்களின் தரவுத்தரம், உதாரணமாக, `string`.
      1. `description` - இந்த சொத்தின் விளக்கம்.

விருப்பமான சொத்து `required` பயன்பாட்டின் அழைப்பை முழுமையாக்க தேவையான சொத்து.

### படி 3 - செயல்பாடு அழைப்பைச் செய்யல்

ஒரு செயல்பாடை வரையறுத்த பிறகு, அதை Responses API அழைப்பில் சேர்க்க வேண்டும். இது `tools` அளவுருவாக கோரிக்கையில் சேர்ப்பதன் மூலம் செய்யப்படுகிறது. இங்கு `tools=functions` ஆகும்.

மேலும் `tool_choice` ஐ `auto` ஆக அமைக்க முடியும். இதன் பொருள், பயனர் செய்தியின் அடிப்படையில் எந்த செயல்பாடு அழைக்கபட வேண்டும் என்பதை LLM யே தீர்மானிக்குமெனும்.

கீழே சில குறியீடு உள்ளது, இதில் `client.responses.create` அழைக்கப்பட்டுள்ளது, எவ்வாறு `tools=functions` மற்றும் `tool_choice="auto"` அமைக்கப்படுகிறது என்பதைக் கவனியுங்கள், இது LLM க்கு எப்போது எந்த செயல்பாடுகள் அழைக்கப்பட வேண்டும் என்பதில் தீர்வான தேர்வை வழங்குகிறது:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

இப்போது வரவேற்கும் பதிலில் `function_call` எனும் உருப்படி `response.output` உள்ளே கீழ்காணும் வடிவில் இருக்கும்:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

இங்கு எவ்வாறு `search_courses` செயல்பாடு அழைக்கப்பட்டுள்ளது மற்றும் எந்த அளவுருக்களுடன், JSON பதிலில் `arguments` சொத்தில் பட்டியலிடப்பட்டுள்ளது என்பதை பார்க்கலாம்.

LLM மின் அழைப்பிற்கு அளவுருவாக வழங்கிய `input` இல் இருந்து தரவை எடுத்து, செயல்பாட்டு அளவுருக்களுக்கு பொருந்துவதாக தீர்மானித்துள்ளது. கீழே `messages` மதிப்பு மறுஉறுதிப்படுத்தப்பட்டுள்ளது:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

நீங்கள் பார்க்க முடியும், `student`, `Azure` மற்றும் `beginner`  `messages` இலிருந்து எடுக்கப்பட்டு செயல்பாட்டிற்கு உள்ளீடாக அமைக்கப்பட்டது. இதுபோன்று செயல்பாடுகளைப் பயன்படுத்தி தகவலை பிரொம்ப்டிலிருந்து எடுக்கவும், LLM க்கு அமைப்பை வழங்கவும் மற்றும் மறுபயன்பாடு பண்புகளை உருவாக்கவும் ஒரு சிறந்த வழியாகும்.

அடுத்ததாக, நம்முடைய பயன்பாட்டில் இதைப் பயன்படுத்த எப்படி பார்க்கலாம்.

## செயல்பாடு அழைப்புகளை பயன்பாட்டில் ஒருங்கிணைத்தல்

LLM இலிருந்து வடிவமைக்கப்பட்ட பதிலை சோதித்தபின், அதைத் பயன்பாட்டில் ஒருங்கிணைக்கலாம்.

### ஓட்டத்தை மேலாண்மை செய்தல்

இதனை நமது பயன்பாட்டில் ஒருங்கிணைக்க, பின்வரும் படிகளை மேற்கொள்வோம்:

1. முதலில் OpenAI சேவைகளுக்கு அழைத்து, பதிலிலிருந்து செயல்பாட்டு பொறுத்துகளை `output` எடுத்து விடுவோம்.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. இப்போது Microsoft Learn API ஐ அழைக்கும் செயல்பாட்டை வரையறுக்கிறோம், இது பாடங்களின் பட்டியலை பெறும்:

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

   இப்போது நாம் ஒரு உண்மையான Python செயல்பாடு உருவாக்குகிறோம் இது `functions` என்ற மாறி வழங்கும் செயல்பாட்டுப் பெயர்களுடன் ஒப்பிடும். உண்மையிலேயே புற API அழைப்புகளையும் செய்யப்படுகிறது. இங்கு Microsoft Learn API இல் பயிற்சி பயில்கார்களைத் தேடுகிறோம்.

சரி, நாங்கள் `functions` என்ற மாறியுடன் மற்றும் அதற்குரிய Python செயல்பாட்டைக் உருவாக்கினோம், இப்பொழுது LLM இற்கு இந்த இரண்டினையும் எப்படி இணைப்பது என காண்போம், அதாவது எவ்வாறு நமது Python செயல்பாடு அழைக்கப்படும்?

1. Python செயல்பாடு அழைக்க வேண்டுமா என்பதை பார்க்க, LLM பதிலில் `function_call` எனும் உருப்படி இருக்கிறதா என்று பாருங்கள் மற்றும் குறிப்பிடப்பட்ட செயல்பாட்டை அழைக்கவும். கீழே எவ்வாறு சரிபார்க்கலாம்:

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

   இந்த மூன்று வரிகள் செயல்பாடு பெயர், அளவுருக்கள் எடுத்துக்கொள்ளப்படுகிறது மற்றும் அழைக்கிறது:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   கீழே நமது குறியீடு இயக்கப்பட்ட வெளியீடு:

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

1. இப்போது புதுப்பிக்கப்பட்ட செய்தி, `messages` LLM க்கு அனுப்பப்படுகிறது; இப்பொழுது இயல்பான மொழி பதில் கிடைக்கும் JSON பதில் அல்ல.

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

## பணிகள்

Azure OpenAI Function Calling கற்றலை தொடர, நீங்கள் உருவாக்கலாம்:

- கற்கையாளர் மேலும் படிப்புகளை கண்டுபிடிக்க உதவும் செயல்பாட்டு மேலும் அளவுருக்கள்.
- கற்கையாளரின் தாய்மொழி போன்ற அதிக தகவல்கள் கொண்ட மற்றொரு செயல்பாட்டு அழைப்பை உருவாக்கவும்
- செயல்பாட்டு அழைப்பும்/அல்லது API அழைப்பும் பொருத்தமான படிப்புகளை திருப்பாதபோது பிழை கையாளுதலை உருவாக்கவும்

குறிப்பு: இந்தத் தரவு எங்கே மற்றும் எப்படி கிடைக்கின்றதென்று பார்க்க [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) பக்கத்தினை பின்பற்றவும்.

## சிறந்த பணிகள்! பயணத்தை தொடரவும்

இந்த பாடம் முடிந்த பிறகு, உங்கள் Generative AI அறிவை மேம்படுத்த [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ஐ சரிபார்க்கவும்!

பாடம் 12 அன்று செல்லவும், அங்கு நாம் [AI பயன்பாடுகளுக்கான UX வடிவமைக்க](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) கற்கப்போகிறோம்!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->