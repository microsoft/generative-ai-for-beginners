# ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ನೊಂದಿಗೆ ಏಕೀಕರಣ

[![ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ನೊಂದಿಗೆ ಏಕೀಕರಣ](../../../translated_images/kn/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

ಹಿಂದಿನ ಪಾಠಗಳಲ್ಲಿ ನೀವು ಈಗಾಗಲೇ ಸಾಕಷ್ಟು ಕಲಿತಿದ್ದೀರಿ. ಆದರೂ ನಾವು ಇನ್ನಷ್ಟು ಸುಧಾರಿಸಬಹುದು. ಪ್ರತಿಕ್ರಿಯೆಯೊಂದಿಗೆ ಮುಂದಿನ ಹಂತಗಳಲ್ಲಿ ಸುಲಭವಾಗಿ ಕೆಲಸ ಮಾಡಲು, ಹೆಚ್ಚು ಸ್ಥಿರವಾದ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪವನ್ನು ಹೇಗೆ ಪಡೆಯಬಹುದು ಎಂಬುದು ನಾವು ಪರಿಹರಿಸಬಹುದಾದ ಒಂದು ಸಮಸ್ಯೆ. ಜೊತೆಗೆ, ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಇನ್ನಷ್ಟು ಸಮೃದ್ಧಗೊಳಿಸಲು ಇತರ ಮೂಲಗಳಿಂದ ಡೇಟಾವನ್ನು ಸೇರಿಸಲು ನಮಗೆ ಬೇಕಾಗಬಹುದು.

ಮೇಲೆ ತಿಳಿಸಿದ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸುವುದೇ ಈ ಅಧ್ಯಾಯದ ಉದ್ದೇಶ.

## ಪರಿಚಯ

ಈ ಪಾಠದಲ್ಲಿ ಇವುಗಳನ್ನು ಕಲಿಯುವಿರಿ:

- ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಎಂದರೇನು ಮತ್ತು ಅದರ ಬಳಕೆಯ ಸಂದರ್ಭಗಳನ್ನು ವಿವರಿಸಿ.
- Azure OpenAI ಬಳಸಿ ಫಂಕ್ಷನ್ ಕಾಲ್ ರಚಿಸುವುದು.
- ಫಂಕ್ಷನ್ ಕಾಲ್ ಅನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸುವುದು ಹೇಗೆ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯದ ವೇಳೆಗೆ, ನಿಮಗೆ ಇವು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸುವ ಉದ್ದೇಶವನ್ನು ವಿವರಿಸುವುದು.
- Azure OpenAI Service ಬಳಸಿ ಫಂಕ್ಷನ್ ಕಾಲ್ ಅನ್ನು ಹೊಂದಿಸುವುದು.
- ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನ ಬಳಕೆಯ ಸಂದರ್ಭಕ್ಕೆ ಪರಿಣಾಮಕಾರಿ ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸುವುದು.

## ಸನ್ನಿವೇಶ: ಫಂಕ್ಷನ್‌ಗಳ ಮೂಲಕ ನಮ್ಮ ಚಾಟ್‌ಬಾಟ್ ಅನ್ನು ಸುಧಾರಿಸುವುದು

ಈ ಪಾಠಕ್ಕಾಗಿ, ನಮ್ಮ ಶಿಕ್ಷಣ ಸ್ಟಾರ್ಟ್‌ಅಪ್‌ಗಾಗಿ ಬಳಕೆದಾರರು ತಾಂತ್ರಿಕ ಕೋರ್ಸ್‌ಗಳನ್ನು ಹುಡುಕಲು ಚಾಟ್‌ಬಾಟ್ ಬಳಸಲು ಅವಕಾಶ ನೀಡುವ ವೈಶಿಷ್ಟ್ಯವೊಂದನ್ನು ನಿರ್ಮಿಸಲು ಬಯಸುತ್ತೇವೆ. ಬಳಕೆದಾರರ ಕೌಶಲ್ಯ ಮಟ್ಟ, ಪ್ರಸ್ತುತ ಹುದ್ದೆ ಮತ್ತು ಆಸಕ್ತಿಯ ತಂತ್ರಜ್ಞಾನಕ್ಕೆ ಹೊಂದುವ ಕೋರ್ಸ್‌ಗಳನ್ನು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ.

ಈ ಸನ್ನಿವೇಶವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು, ನಾವು ಇವುಗಳ ಸಂಯೋಜನೆಯನ್ನು ಬಳಸುತ್ತೇವೆ:

- `Azure OpenAI` ಬಳಕೆದಾರರಿಗೆ ಚಾಟ್ ಅನುಭವವನ್ನು ರಚಿಸಲು.
- `Microsoft Learn Catalog API` ಬಳಕೆದಾರರ ವಿನಂತಿಯ ಆಧಾರದ ಮೇಲೆ ಕೋರ್ಸ್‌ಗಳನ್ನು ಹುಡುಕಲು ಸಹಾಯ ಮಾಡಲು.
- `Function Calling` ಬಳಕೆದಾರರ ಪ್ರಶ್ನೆಯನ್ನು ತೆಗೆದುಕೊಂಡು API ವಿನಂತಿಯನ್ನು ಮಾಡಲು ಅದನ್ನು ಫಂಕ್ಷನ್‌ಗೆ ಕಳುಹಿಸಲು.

ಪ್ರಾರಂಭಿಸಲು, ಮೊದಲಿಗೆ ನಾವು ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಅನ್ನು ಏಕೆ ಬಳಸಲು ಬಯಸುತ್ತೇವೆ ಎಂಬುದನ್ನು ನೋಡೋಣ:

## ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಏಕೆ

ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ಗಿಂತ ಮೊದಲು, LLM‌ನ ಪ್ರತಿಕ್ರಿಯೆಗಳು ರಚನೆಯಿಲ್ಲದ ಮತ್ತು ಅಸಂಗತವಾಗಿದ್ದವು. ಪ್ರತಿಕ್ರಿಯೆಯ ಪ್ರತಿಯೊಂದು ವ್ಯತ್ಯಾಸವನ್ನೂ ನಿಭಾಯಿಸಬಹುದೆಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು ಡೆವಲಪರ್‌ಗಳು ಸಂಕೀರ್ಣವಾದ ದೃಢೀಕರಣ ಕೋಡ್ ಬರೆಯಬೇಕಾಗುತ್ತಿತ್ತು. “ಸ್ಟಾಕ್‌ಹೋಮ್‌ನಲ್ಲಿ ಈಗಿನ ಹವಾಮಾನ ಹೇಗಿದೆ?” ಎಂಬಂತಹ ಪ್ರಶ್ನೆಗಳಿಗೆ ಬಳಕೆದಾರರಿಗೆ ಉತ್ತರ ಸಿಗುತ್ತಿರಲಿಲ್ಲ. ಏಕೆಂದರೆ ಮಾದರಿಗಳು ತರಬೇತಿಗಾಗಿ ಬಳಸಿದ ಡೇಟಾದ ಕಾಲಾವಧಿಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿದ್ದವು.

ಕೆಳಗಿನ ಮಿತಿಗಳನ್ನು ಮೀರಲು Azure OpenAI Service ಒದಗಿಸುವ ವೈಶಿಷ್ಟ್ಯವೇ ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್:

- **ಸ್ಥಿರವಾದ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪ**. ಪ್ರತಿಕ್ರಿಯೆಯ ಸ್ವರೂಪವನ್ನು ಉತ್ತಮವಾಗಿ ನಿಯಂತ್ರಿಸಲು ಸಾಧ್ಯವಾದರೆ, ಆ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನಂತರದ ಹಂತಗಳಲ್ಲಿ ಇತರ ವ್ಯವಸ್ಥೆಗಳೊಂದಿಗೆ ಸುಲಭವಾಗಿ ಸಂಯೋಜಿಸಬಹುದು.
- **ಬಾಹ್ಯ ಡೇಟಾ**. ಚಾಟ್ ಸಂದರ್ಭದಲ್ಲೇ ಅಪ್ಲಿಕೇಶನ್‌ನ ಇತರ ಮೂಲಗಳಿಂದ ಡೇಟಾವನ್ನು ಬಳಸುವ ಸಾಮರ್ಥ್ಯ.

## ಸನ್ನಿವೇಶದ ಮೂಲಕ ಸಮಸ್ಯೆಯನ್ನು ವಿವರಿಸುವುದು

> ನೀವು ಬಳಸಲು ನಾವು ಶಿಫಾರಸು ಮಾಡುವುದು [ಒಳಗೊಂಡಿರುವ ನೋಟ್‌ಬುಕ್](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ಕೆಳಗಿನ ಸನ್ನಿವೇಶವನ್ನು ಚಲಾಯಿಸಲು ಬಯಸಿದರೆ. ಫಂಕ್ಷನ್‌ಗಳು ಪರಿಹರಿಸಲು ಸಹಾಯ ಮಾಡುವ ಸಮಸ್ಯೆಯನ್ನು ವಿವರಿಸಲು ನಾವು ಪ್ರಯತ್ನಿಸುತ್ತಿರುವಾಗ, ನೀವು ಜೊತೆಯಲ್ಲೇ ಓದಬಹುದು ಕೂಡ.

ಪ್ರತಿಕ್ರಿಯೆಯ ಸ್ವರೂಪಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಸಮಸ್ಯೆಯನ್ನು ವಿವರಿಸುವ ಉದಾಹರಣೆಯನ್ನು ನೋಡೋಣ:

ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಸೂಕ್ತವಾದ ಕೋರ್ಸ್‌ಗಳನ್ನು ಶಿಫಾರಸು ಮಾಡಲು ಅವರ ಡೇಟಾಬೇಸ್ ರಚಿಸಲು ಬಯಸುತ್ತೇವೆ ಎಂದುಕೊಳ್ಳಿ. ಕೆಳಗೆ, ಡೇಟಾದಲ್ಲಿ ಬಹಳಷ್ಟು ಸಾಮ್ಯತೆ ಇರುವ ಇಬ್ಬರು ವಿದ್ಯಾರ್ಥಿಗಳ ವಿವರಣೆಗಳಿವೆ.

1. ನಮ್ಮ Azure OpenAI ಸಂಪನ್ಮೂಲಕ್ಕೆ ಸಂಪರ್ಕವನ್ನು ರಚಿಸಿ:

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

   Azure OpenAI ಗೆ ನಮ್ಮ ಸಂಪರ್ಕವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲು ಬಳಸುವ ಕೆಲವು Python ಕೋಡ್ ಕೆಳಗಿದೆ. ನಾವು v1 ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸುವುದರಿಂದ, ನಾವು ಹೊಂದಿಸಬೇಕಾಗಿರುವುದು `api_key` ಮತ್ತು `base_url` (ಯಾವುದೇ `api_version` ಅಗತ್ಯವಿಲ್ಲ).

1. ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಇಬ್ಬರು ವಿದ್ಯಾರ್ಥಿಗಳ ವಿವರಣೆಗಳನ್ನು ರಚಿಸುವುದು `student_1_description` ಮತ್ತು `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   ಮೇಲಿನ ವಿದ್ಯಾರ್ಥಿಗಳ ವಿವರಣೆಗಳನ್ನು ಡೇಟಾ ಪಾರ್ಸ್ ಮಾಡಲು LLM‌ಗೆ ಕಳುಹಿಸಲು ಬಯಸುತ್ತೇವೆ. ಈ ಡೇಟಾವನ್ನು ನಂತರ ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಬಳಸಬಹುದು, API ಗೆ ಕಳುಹಿಸಬಹುದು ಅಥವಾ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಬಹುದು.

1. ನಮಗೆ ಆಸಕ್ತಿಯಿರುವ ಮಾಹಿತಿಯನ್ನು ಸೂಚಿಸುವ ಎರಡು ಒಂದೇ ರೀತಿಯ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸೋಣ:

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

   ಮೇಲಿನ ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆದು JSON ಸ್ವರೂಪದಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಹಿಂತಿರುಗಿಸುವಂತೆ LLM‌ಗೆ ಸೂಚಿಸುತ್ತವೆ.

1. ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮತ್ತು Azure OpenAI ಗೆ ಸಂಪರ್ಕವನ್ನು ಹೊಂದಿಸಿದ ನಂತರ, ಈಗ LLM‌ಗೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಕಳುಹಿಸಲು ನಾವು ಇದನ್ನು ಬಳಸುತ್ತೇವೆ `client.responses.create`ನಾವು ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಇಲ್ಲಿ ಸಂಗ್ರಹಿಸುತ್ತೇವೆ `input` ವೇರಿಯೇಬಲ್‌ಗೆ ಮತ್ತು ಪಾತ್ರವನ್ನು ನಿಯೋಜಿಸುತ್ತೇವೆ `user`ಇದರಿಂದ ಚಾಟ್‌ಬಾಟ್‌ಗೆ ಬಳಕೆದಾರರು ಸಂದೇಶ ಬರೆದಂತೆ ಅನುಕರಿಸಬಹುದು.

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

ಈಗ ನಾವು ಎರಡೂ ವಿನಂತಿಗಳನ್ನು LLM‌ಗೆ ಕಳುಹಿಸಿ, ಹೀಗೆ ಕಂಡುಹಿಡಿಯುವ ಮೂಲಕ ನಮಗೆ ಸಿಗುವ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರಿಶೀಲಿಸಬಹುದು `openai_response1.output_text`.

1. ಕೊನೆಯದಾಗಿ, ಇದನ್ನು ಕರೆದು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು JSON ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸಬಹುದು `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   ಪ್ರತಿಕ್ರಿಯೆ 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   ಪ್ರತಿಕ್ರಿಯೆ 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಒಂದೇ ಆಗಿದ್ದರೂ ಮತ್ತು ವಿವರಣೆಗಳು ಹೋಲುತ್ತಿದ್ದರೂ, `Grades` ಗುಣಲಕ್ಷಣದ ಮೌಲ್ಯಗಳು ವಿಭಿನ್ನ ರೀತಿಯಲ್ಲಿ ಫಾರ್ಮ್ಯಾಟ್ ಆಗಿರುವುದನ್ನು ನಾವು ನೋಡುತ್ತೇವೆ. ಕೆಲವೊಮ್ಮೆ ನಮಗೆ `3.7` ಅಥವಾ `3.7 GPA` ಸ್ವರೂಪ ಸಿಗಬಹುದು.

   LLM ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಬರೆದಿರುವ ರಚನೆಯಿಲ್ಲದ ಡೇಟಾವನ್ನು ತೆಗೆದುಕೊಂಡು, ರಚನೆಯಿಲ್ಲದ ಡೇಟಾವನ್ನೇ ಹಿಂತಿರುಗಿಸುವುದರಿಂದ ಹೀಗೆ ಆಗುತ್ತದೆ. ಈ ಡೇಟಾವನ್ನು ಸಂಗ್ರಹಿಸುವಾಗ ಅಥವಾ ಬಳಸುವಾಗ ಏನನ್ನು ನಿರೀಕ್ಷಿಸಬೇಕು ಎಂದು ತಿಳಿಯಲು ನಮಗೆ ರಚನಾತ್ಮಕ ಸ್ವರೂಪ ಬೇಕು

ಹಾಗಾದರೆ ಸ್ವರೂಪದ ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ ಪರಿಹರಿಸುವುದು? ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸುವ ಮೂಲಕ, ನಾವು ರಚನಾತ್ಮಕ ಡೇಟಾವನ್ನು ಮರಳಿ ಪಡೆಯುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬಹುದು. ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸಿದಾಗ, LLM ನಿಜವಾಗಿ ಯಾವುದೇ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಕರೆಯುವುದಿಲ್ಲ ಅಥವಾ ಚಲಾಯಿಸುವುದಿಲ್ಲ. ಬದಲಿಗೆ, LLM ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಗಳಲ್ಲಿ ಅನುಸರಿಸಬೇಕಾದ ರಚನೆಯೊಂದನ್ನು ನಾವು ರಚಿಸುತ್ತೇವೆ. ನಂತರ ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲಿ ಯಾವ ಫಂಕ್ಷನ್ ಅನ್ನು ಚಲಾಯಿಸಬೇಕೆಂದು ತಿಳಿಯಲು ಆ ರಚನಾತ್ಮಕ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಬಳಸುತ್ತೇವೆ.

![ಫಂಕ್ಷನ್‌ನ ಹರಿವು](../../../translated_images/kn/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

ನಂತರ ಫಂಕ್ಷನ್‌ನಿಂದ ಹಿಂತಿರುಗಿದುದನ್ನು ತೆಗೆದುಕೊಂಡು ಮತ್ತೆ LLM‌ಗೆ ಕಳುಹಿಸಬಹುದು. ಆಗ LLM ಬಳಕೆದಾರರ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸಲು ನೈಸರ್ಗಿಕ ಭಾಷೆಯಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ.

## ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳ ಬಳಕೆಯ ಸಂದರ್ಭಗಳು

ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಸುಧಾರಿಸಲು ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳು ಸಹಾಯ ಮಾಡುವ ಹಲವು ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿವೆ:

- **ಬಾಹ್ಯ ಪರಿಕರಗಳನ್ನು ಕರೆಯುವುದು**. ಬಳಕೆದಾರರ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಗಳನ್ನು ನೀಡುವುದರಲ್ಲಿ ಚಾಟ್‌ಬಾಟ್‌ಗಳು ಉತ್ತಮವಾಗಿವೆ. ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸಿ, ಬಳಕೆದಾರರ ಸಂದೇಶಗಳ ಮೂಲಕ ನಿರ್ದಿಷ್ಟ ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಚಾಟ್‌ಬಾಟ್‌ಗಳಿಗೆ ಸಾಧ್ಯವಾಗುತ್ತದೆ. ಉದಾಹರಣೆಗೆ, ವಿದ್ಯಾರ್ಥಿಯೊಬ್ಬರು “ಈ ವಿಷಯದಲ್ಲಿ ನನಗೆ ಇನ್ನಷ್ಟು ಸಹಾಯ ಬೇಕು ಎಂದು ನನ್ನ ಬೋಧಕರಿಗೆ ಇಮೇಲ್ ಕಳುಹಿಸಿ” ಎಂದು ಚಾಟ್‌ಬಾಟ್‌ಗೆ ಕೇಳಬಹುದು. ಇದರಿಂದ ಈ ಫಂಕ್ಷನ್ ಅನ್ನು ಕರೆಸಬಹುದು `send_email(to: string, body: string)`

- **API ಅಥವಾ ಡೇಟಾಬೇಸ್ ಪ್ರಶ್ನೆಗಳನ್ನು ರಚಿಸುವುದು**. ನೈಸರ್ಗಿಕ ಭಾಷೆಯಲ್ಲಿ ಮಾಹಿತಿಯನ್ನು ಹುಡುಕಿದಾಗ ಅದನ್ನು ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಿದ ಪ್ರಶ್ನೆ ಅಥವಾ API ವಿನಂತಿಯಾಗಿ ಪರಿವರ್ತಿಸಬಹುದು. ಉದಾಹರಣೆಗೆ, “ಕೊನೆಯ ಕಾರ್ಯಯೋಜನೆಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ವಿದ್ಯಾರ್ಥಿಗಳು ಯಾರು?” ಎಂದು ಶಿಕ್ಷಕರೊಬ್ಬರು ಕೇಳಿದಾಗ, ಈ ಹೆಸರಿನ ಫಂಕ್ಷನ್ ಅನ್ನು ಕರೆಯಬಹುದು `get_completed(student_name: string, assignment: int, current_status: string)`

- **ರಚನಾತ್ಮಕ ಡೇಟಾವನ್ನು ರಚಿಸುವುದು**. ಬಳಕೆದಾರರು ಪಠ್ಯದ ಭಾಗ ಅಥವಾ CSV ಅನ್ನು ತೆಗೆದುಕೊಂಡು, ಅದರಿಂದ ಪ್ರಮುಖ ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆಯಲು LLM ಅನ್ನು ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ವಿದ್ಯಾರ್ಥಿಯೊಬ್ಬರು ಶಾಂತಿ ಒಪ್ಪಂದಗಳ ಕುರಿತು ಇರುವ Wikipedia ಲೇಖನವನ್ನು AI ಫ್ಲ್ಯಾಷ್‌ಕಾರ್ಡ್‌ಗಳಾಗಿ ಪರಿವರ್ತಿಸಬಹುದು. ಇದನ್ನು ಈ ಹೆಸರಿನ ಫಂಕ್ಷನ್ ಬಳಸಿ ಮಾಡಬಹುದು `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## ನಿಮ್ಮ ಮೊದಲ ಫಂಕ್ಷನ್ ಕಾಲ್ ರಚಿಸುವುದು

ಫಂಕ್ಷನ್ ಕಾಲ್ ರಚಿಸುವ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ 3 ಮುಖ್ಯ ಹಂತಗಳಿವೆ:

1. **ಕರೆ ಮಾಡುವುದು** ನಿಮ್ಮ ಫಂಕ್ಷನ್‌ಗಳ ಪಟ್ಟಿಯೊಂದಿಗೆ Responses API ಗೆ (ಟೂಲ್‌ಗಳು) ಮತ್ತು ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು ಕಳುಹಿಸುವುದು.
2. **ಓದುವುದು** ಕ್ರಿಯೆ ಕೈಗೊಳ್ಳಲು, ಅಂದರೆ ಫಂಕ್ಷನ್ ಅಥವಾ API ಕಾಲ್ ಕಾರ್ಯಗತಗೊಳಿಸಲು ಮಾದರಿಯ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು.
3. **ಮಾಡುವುದು** ನಿಮ್ಮ ಫಂಕ್ಷನ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯೊಂದಿಗೆ Responses API ಗೆ ಮತ್ತೊಂದು ಕಾಲ್, ಆ ಮಾಹಿತಿಯನ್ನು ಬಳಸಿ ಬಳಕೆದಾರರಿಗೆ ಪ್ರತಿಕ್ರಿಯೆ ರಚಿಸಲು.

![LLM ಹರಿವು](../../../translated_images/kn/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ಹಂತ 1 - ಸಂದೇಶಗಳನ್ನು ರಚಿಸುವುದು

ಮೊದಲ ಹಂತವೆಂದರೆ ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು ರಚಿಸುವುದು. ಪಠ್ಯ ಇನ್‌ಪುಟ್‌ನ ಮೌಲ್ಯವನ್ನು ತೆಗೆದುಕೊಂಡು ಇದನ್ನು ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ನಿಗದಿಪಡಿಸಬಹುದು ಅಥವಾ ಇಲ್ಲಿ ಒಂದು ಮೌಲ್ಯವನ್ನು ನೀಡಬಹುದು. Responses API ಯೊಂದಿಗೆ ಇದು ನಿಮ್ಮ ಮೊದಲ ಅನುಭವವಾಗಿದ್ದರೆ, ನಾವು ಇವುಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಬೇಕು `role` ಮತ್ತು `content` ಸಂದೇಶದ.

ಇದನ್ನು `role` ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಆಗಿರಬಹುದು `system` (ನಿಯಮಗಳನ್ನು ರಚಿಸುವ), `assistant` (ಮಾದರಿಯನ್ನು) ಅಥವಾ `user` (ಅಂತಿಮ ಬಳಕೆದಾರರನ್ನು)ಎಂದು ನಿಗದಿಪಡಿಸುತ್ತೇವೆ. ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ಗಾಗಿ, ಇದನ್ನು ಹೀಗೆ ನಿಗದಿಪಡಿಸುತ್ತೇವೆ `user` ಮತ್ತು ಒಂದು ಮಾದರಿ ಪ್ರಶ್ನೆಯನ್ನು ಸೇರಿಸುತ್ತೇವೆ.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ವಿಭಿನ್ನ ಪಾತ್ರಗಳನ್ನು ನಿಗದಿಪಡಿಸುವುದರಿಂದ, ಯಾವುದನ್ನಾದರೂ ಹೇಳುತ್ತಿರುವುದು ಸಿಸ್ಟಮ್‌ವೋ ಅಥವಾ ಬಳಕೆದಾರರೋ ಎಂಬುದು LLM‌ಗೆ ಸ್ಪಷ್ಟವಾಗುತ್ತದೆ. ಇದರಿಂದ LLM ಮುಂದುವರಿಸಬಹುದಾದ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ನಿರ್ಮಿಸಲು ಸಹಾಯವಾಗುತ್ತದೆ.

### ಹಂತ 2 - ಫಂಕ್ಷನ್‌ಗಳನ್ನು ರಚಿಸುವುದು

ಮುಂದೆ, ನಾವು ಒಂದು ಫಂಕ್ಷನ್ ಮತ್ತು ಅದರ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತೇವೆ. ಇಲ್ಲಿ ನಾವು ಒಂದೇ ಫಂಕ್ಷನ್ ಅನ್ನು ಬಳಸುತ್ತೇವೆ, ಅದರ ಹೆಸರು `search_courses` ಆದರೆ ನೀವು ಹಲವು ಫಂಕ್ಷನ್‌ಗಳನ್ನು ರಚಿಸಬಹುದು.

> **ಮುಖ್ಯ** : ಫಂಕ್ಷನ್‌ಗಳನ್ನು LLM‌ಗೆ ಕಳುಹಿಸುವ ಸಿಸ್ಟಮ್ ಸಂದೇಶದಲ್ಲಿ ಸೇರಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ನಿಮಗೆ ಲಭ್ಯವಿರುವ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯಲ್ಲಿಯೂ ಅವು ಸೇರಿಕೊಳ್ಳುತ್ತವೆ.

ಕೆಳಗೆ, ನಾವು ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಅಂಶಗಳ ಸರಣಿಯಾಗಿ ರಚಿಸುತ್ತೇವೆ. ಪ್ರತಿಯೊಂದು ಅಂಶವೂ flat Responses API ಸ್ವರೂಪದಲ್ಲಿರುವ ಒಂದು ಟೂಲ್ ಆಗಿದ್ದು, ಅದರಲ್ಲಿ ಗುಣಲಕ್ಷಣಗಳು `type`, `name`, `description` ಮತ್ತು `parameters`:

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

ಕೆಳಗೆ ಪ್ರತಿ ಫಂಕ್ಷನ್ ನಿದರ್ಶನವನ್ನು ಹೆಚ್ಚು ವಿವರವಾಗಿ ನೋಡೋಣ:

- `name` - ಕರೆಸಬೇಕಾದ ಫಂಕ್ಷನ್‌ನ ಹೆಸರು.
- `description` - ಫಂಕ್ಷನ್ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬ ವಿವರಣೆ. ಇಲ್ಲಿ ನಿರ್ದಿಷ್ಟವಾಗಿಯೂ ಸ್ಪಷ್ಟವಾಗಿಯೂ ಹೇಳುವುದು ಮುಖ್ಯ.
- `parameters` - ಮಾದರಿಯು ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಉತ್ಪಾದಿಸಬೇಕೆಂದು ನೀವು ಬಯಸುವ ಮೌಲ್ಯಗಳು ಮತ್ತು ಸ್ವರೂಪಗಳ ಪಟ್ಟಿ. ಪ್ಯಾರಾಮೀಟರ್‌ಗಳ ಸರಣಿಯಲ್ಲಿರುವ ಪ್ರತಿಯೊಂದು ಅಂಶಕ್ಕೂ ಈ ಕೆಳಗಿನ ಗುಣಲಕ್ಷಣಗಳಿವೆ:
  1.  `type` - ಗುಣಲಕ್ಷಣಗಳ ಡೇಟಾ ಪ್ರಕಾರವನ್ನು ಇಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ.
  1.  `properties` - ಮಾದರಿಯು ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಬಳಸುವ ನಿರ್ದಿಷ್ಟ ಮೌಲ್ಯಗಳ ಪಟ್ಟಿ
      1. `name` - ಮಾದರಿಯು ತನ್ನ ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಿದ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಬಳಸುವ ಗುಣಲಕ್ಷಣದ ಹೆಸರು, ಉದಾಹರಣೆಗೆ, `product`.
      1. `type` - ಈ ಗುಣಲಕ್ಷಣದ ಡೇಟಾ ಪ್ರಕಾರ, ಉದಾಹರಣೆಗೆ, `string`.
      1. `description` - ನಿರ್ದಿಷ್ಟ ಗುಣಲಕ್ಷಣದ ವಿವರಣೆ.

ಐಚ್ಛಿಕ ಗುಣಲಕ್ಷಣವೂ ಇದೆ `required` - ಫಂಕ್ಷನ್ ಕಾಲ್ ಪೂರ್ಣಗೊಳ್ಳಲು ಅಗತ್ಯವಿರುವ ಗುಣಲಕ್ಷಣ.

### ಹಂತ 3 - ಫಂಕ್ಷನ್ ಕಾಲ್ ಮಾಡುವುದು

ಫಂಕ್ಷನ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿದ ನಂತರ, ಅದನ್ನು Responses API ಗೆ ಮಾಡುವ ಕಾಲ್‌ನಲ್ಲಿ ಸೇರಿಸಬೇಕು. ಇದನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ಮಾಡುತ್ತೇವೆ `tools` ವಿನಂತಿಗೆ. ಈ ಸಂದರ್ಭದಲ್ಲಿ `tools=functions`.

ಹೊಂದಿಸುವ ಆಯ್ಕೆಯೂ ಇದೆ `tool_choice` ಗೆ `auto`. ಅಂದರೆ, ನಾವೇ ಆಯ್ಕೆ ಮಾಡುವ ಬದಲು ಬಳಕೆದಾರರ ಸಂದೇಶದ ಆಧಾರದ ಮೇಲೆ ಯಾವ ಫಂಕ್ಷನ್ ಕರೆಸಬೇಕು ಎಂಬುದನ್ನು LLM ನಿರ್ಧರಿಸಲು ಬಿಡುತ್ತೇವೆ.

ಕೆಳಗೆ ನಾವು ಮಾಡುವ ಕಾಲ್‌ನ ಕೋಡ್ ಇದೆ `client.responses.create`; ನಾವು ಹೇಗೆ ಹೊಂದಿಸಿದ್ದೇವೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ `tools=functions` ಮತ್ತು `tool_choice="auto"` ಹೀಗೆ, ನಾವು ಒದಗಿಸುವ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಯಾವಾಗ ಕರೆಯಬೇಕು ಎಂಬ ಆಯ್ಕೆಯನ್ನು LLM‌ಗೆ ನೀಡುತ್ತೇವೆ:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ಈಗ ಹಿಂತಿರುಗುವ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಒಂದು `function_call` ಅಂಶವು `response.output` ನಲ್ಲಿ ಈ ರೀತಿ ಕಾಣುತ್ತದೆ:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ಇಲ್ಲಿ ಫಂಕ್ಷನ್ `search_courses` ಯಾವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕರೆಯಲ್ಪಟ್ಟಿದೆ ಎಂಬುದನ್ನು ನಾವು ನೋಡಬಹುದು. ಅವುಗಳನ್ನು ಇಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ `arguments` JSON ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿರುವ ಗುಣಲಕ್ಷಣ.

ಫಂಕ್ಷನ್‌ನ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೆ ಹೊಂದುವ ಡೇಟಾವನ್ನು LLM ಕಂಡುಹಿಡಿದಿದೆ. ಅದನ್ನು Responses API ಕಾಲ್‌ನಲ್ಲಿ ಒದಗಿಸಿದ ಮೌಲ್ಯದಿಂದ ಹೊರತೆಗೆಯಲಾಗಿದೆ `input` ಪ್ಯಾರಾಮೀಟರ್. ಇಲ್ಲಿ ಅದರ `messages` ಮೌಲ್ಯವನ್ನು ಮತ್ತೆ ನೀಡಲಾಗಿದೆ:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ನೀವು ನೋಡುವಂತೆ, `student`, `Azure` ಮತ್ತು `beginner` ಇದರಿಂದ ಹೊರತೆಗೆಯಲ್ಪಟ್ಟು `messages` ಫಂಕ್ಷನ್‌ಗೆ ಇನ್‌ಪುಟ್ ಆಗಿ ಹೊಂದಿಸಲಾಗಿದೆ. ಈ ರೀತಿಯಲ್ಲಿ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಬಳಸುವುದು ಪ್ರಾಂಪ್ಟ್‌ನಿಂದ ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆಯಲು ಮಾತ್ರವಲ್ಲ, LLM‌ಗೆ ರಚನೆ ಒದಗಿಸಲು ಮತ್ತು ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ಕಾರ್ಯಸಾಮರ್ಥ್ಯವನ್ನು ಹೊಂದಲು ಸಹ ಉತ್ತಮ ಮಾರ್ಗವಾಗಿದೆ.

ಮುಂದೆ, ಇದನ್ನು ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಹೇಗೆ ಬಳಸಬಹುದು ಎಂಬುದನ್ನು ನೋಡಬೇಕು.

## ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸುವುದು

LLM‌ನಿಂದ ಬಂದ ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಿದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರೀಕ್ಷಿಸಿದ ನಂತರ, ಈಗ ಇದನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸಬಹುದು.

### ಹರಿವನ್ನು ನಿರ್ವಹಿಸುವುದು

ಇದನ್ನು ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸಲು, ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಅನುಸರಿಸೋಣ:

1. ಮೊದಲು, OpenAI ಸೇವೆಗಳಿಗೆ ಕಾಲ್ ಮಾಡಿ ಪ್ರತಿಕ್ರಿಯೆಯಿಂದ ಫಂಕ್ಷನ್ ಕಾಲ್ ಅಂಶಗಳನ್ನು ಹೊರತೆಗೆಯೋಣ. `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ಈಗ ಕೋರ್ಸ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯಲು Microsoft Learn API ಗೆ ಕಾಲ್ ಮಾಡುವ ಫಂಕ್ಷನ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸೋಣ:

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

   ಇಲ್ಲಿ ನಾವು ಈಗ `functions` ವೇರಿಯೇಬಲ್‌ನಲ್ಲಿ ಪರಿಚಯಿಸಿದ ಫಂಕ್ಷನ್ ಹೆಸರುಗಳಿಗೆ ಹೊಂದುವ ನಿಜವಾದ Python ಫಂಕ್ಷನ್ ಅನ್ನು ರಚಿಸುತ್ತಿದ್ದೇವೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ. ನಮಗೆ ಬೇಕಾದ ಡೇಟಾವನ್ನು ಪಡೆಯಲು ನೈಜ ಬಾಹ್ಯ API ಕಾಲ್‌ಗಳನ್ನೂ ಮಾಡುತ್ತಿದ್ದೇವೆ. ಈ ಸಂದರ್ಭದಲ್ಲಿ, ತರಬೇತಿ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಹುಡುಕಲು Microsoft Learn API ಅನ್ನು ಬಳಸುತ್ತೇವೆ.

ಸರಿ, ನಾವು `functions` ವೇರಿಯೇಬಲ್‌ಗಳು ಮತ್ತು ಅದಕ್ಕೆ ಹೊಂದುವ Python ಫಂಕ್ಷನ್ ಅನ್ನು ರಚಿಸಿದ್ದೇವೆ. ಈಗ ನಮ್ಮ Python ಫಂಕ್ಷನ್ ಕರೆಸುವಂತೆ ಈ ಎರಡನ್ನೂ ಹೇಗೆ ಹೊಂದಿಸಬೇಕೆಂದು LLM‌ಗೆ ತಿಳಿಸುವುದು ಹೇಗೆ?

1. Python ಫಂಕ್ಷನ್ ಕರೆಯಬೇಕೇ ಎಂದು ತಿಳಿಯಲು, ನಾವು LLM ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರಿಶೀಲಿಸಿ ಅದರಲ್ಲಿ `function_call` ಅಂಶವಿದೆಯೇ ಎಂದು ನೋಡಬೇಕು; ಇದ್ದರೆ, ಸೂಚಿಸಲಾದ ಫಂಕ್ಷನ್ ಅನ್ನು ಕರೆಯಬೇಕು. ಕೆಳಗೆ ಆ ಪರಿಶೀಲನೆಯನ್ನು ಹೇಗೆ ಮಾಡಬಹುದು ಎಂಬುದನ್ನು ನೋಡಿ:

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

   ಈ ಮೂರು ಸಾಲುಗಳು ಫಂಕ್ಷನ್ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಹೊರತೆಗೆದು, ಫಂಕ್ಷನ್ ಕಾಲ್ ಮಾಡುವುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತವೆ:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ನಮ್ಮ ಕೋಡ್ ಅನ್ನು ಚಲಾಯಿಸಿದಾಗ ಬಂದ ಔಟ್‌ಪುಟ್ ಕೆಳಗಿದೆ:

   **ಔಟ್‌ಪುಟ್**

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

1. ಈಗ, ನವೀಕರಿಸಿದ ಸಂದೇಶವನ್ನು `messages` LLM‌ಗೆ ಕಳುಹಿಸುತ್ತೇವೆ. ಇದರಿಂದ API ಯ JSON ಸ್ವರೂಪದ ಪ್ರತಿಕ್ರಿಯೆಯ ಬದಲಿಗೆ ನೈಸರ್ಗಿಕ ಭಾಷೆಯ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪಡೆಯಬಹುದು.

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

   **ಔಟ್‌ಪುಟ್**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## ಕಾರ್ಯ

Azure OpenAI ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಕಲಿಕೆಯನ್ನು ಮುಂದುವರಿಸಲು, ನೀವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ನಿರ್ಮಿಸಬಹುದು:

- ಕಲಿಯುವವರಿಗೆ ಹೆಚ್ಚಿನ ಕೋರ್ಸ್‌ಗಳನ್ನು ಹುಡುಕಲು ಸಹಾಯ ಮಾಡುವ ಫಂಕ್ಷನ್‌ನ ಹೆಚ್ಚಿನ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು.
- ಕಲಿಯುವವರ ಮಾತೃಭಾಷೆಯಂತಹ ಹೆಚ್ಚಿನ ಮಾಹಿತಿಯನ್ನು ಪಡೆಯುವ ಮತ್ತೊಂದು ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ರಚಿಸಿ
- ಫಂಕ್ಷನ್ ಕರೆ ಮತ್ತು/ಅಥವಾ API ಕರೆ ಸೂಕ್ತವಾದ ಯಾವುದೇ ಕೋರ್ಸ್‌ಗಳನ್ನು ಹಿಂತಿರುಗಿಸದಿದ್ದಾಗ ದೋಷ ನಿರ್ವಹಣೆಯನ್ನು ರಚಿಸಿ

ಸುಳಿವು: ಈ ಡೇಟಾ ಎಲ್ಲಿ ಮತ್ತು ಹೇಗೆ ಲಭ್ಯವಿದೆ ಎಂಬುದನ್ನು ನೋಡಲು [Learn API ಉಲ್ಲೇಖ ದಸ್ತಾವೇಜೀಕರಣ](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ಪುಟವನ್ನು ಅನುಸರಿಸಿ.

## ಉತ್ತಮ ಕೆಲಸ! ಪ್ರಯಾಣವನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಹೆಚ್ಚಿಸಿಕೊಳ್ಳಲು ನಮ್ಮ [ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹವನ್ನು](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ನೋಡಿ!

ಪಾಠ 12ಕ್ಕೆ ಹೋಗಿ, ಅಲ್ಲಿ [AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ UX ವಿನ್ಯಾಸಗೊಳಿಸುವುದು](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) ಹೇಗೆ ಎಂಬುದನ್ನು ನೋಡೋಣ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->