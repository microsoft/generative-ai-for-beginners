# ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ನೊಂದಿಗೆ ಸಂಯೋಜನೆ

[![ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ನೊಂದಿಗೆ ಸಂಯೋಜನೆ](../../../translated_images/kn/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

ಹಿಂದಿನ ಪಾಠಗಳಲ್ಲಿ ನೀವು ಈಗಾಗಲೇ ಸಾಕಷ್ಟು ವಿಷಯಗಳನ್ನು ಕಲಿತಿದ್ದೀರಿ. ಆದರೆ ನಾವು ಇನ್ನಷ್ಟು ಸುಧಾರಿಸಬಹುದು. ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಮುಂದಿನ ಹಂತಗಳಲ್ಲಿ ಬಳಸಲು ಸುಲಭವಾಗುವಂತೆ, ಹೆಚ್ಚು ಸ್ಥಿರವಾದ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪವನ್ನು ಹೇಗೆ ಪಡೆಯಬಹುದು ಎಂಬುದನ್ನು ನಾವು ಪರಿಹರಿಸಬಹುದಾದ ಕೆಲವು ವಿಷಯಗಳಲ್ಲಿ ಸೇರಿವೆ. ಜೊತೆಗೆ, ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಮತ್ತಷ್ಟು ಸಮೃದ್ಧಗೊಳಿಸಲು ಇತರ ಮೂಲಗಳಿಂದಲೂ ಡೇಟಾವನ್ನು ಸೇರಿಸಲು ನಾವು ಬಯಸಬಹುದು.

ಮೇಲೆ ತಿಳಿಸಿದ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸುವುದೇ ಈ ಅಧ್ಯಾಯದ ಉದ್ದೇಶ.

## ಪರಿಚಯ

ಈ ಪಾಠದಲ್ಲಿ ಇವುಗಳನ್ನು ಒಳಗೊಳ್ಳಲಾಗುತ್ತದೆ:

- ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಎಂದರೇನು ಮತ್ತು ಅದರ ಬಳಕೆಯ ಸಂದರ್ಭಗಳನ್ನು ವಿವರಿಸಿ.
- Azure OpenAI ಬಳಸಿ ಫಂಕ್ಷನ್ ಕಾಲ್ ರಚಿಸುವುದು.
- ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಫಂಕ್ಷನ್ ಕಾಲ್ ಅನ್ನು ಸಂಯೋಜಿಸುವುದು ಹೇಗೆ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯಕ್ಕೆ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸುವ ಉದ್ದೇಶವನ್ನು ವಿವರಿಸಿ.
- Azure OpenAI Service ಬಳಸಿ ಫಂಕ್ಷನ್ ಕಾಲ್ ಅನ್ನು ಹೊಂದಿಸಿ.
- ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನ ಬಳಕೆಯ ಸಂದರ್ಭಕ್ಕೆ ಪರಿಣಾಮಕಾರಿ ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಿ.

## ಸನ್ನಿವೇಶ: ಫಂಕ್ಷನ್‌ಗಳೊಂದಿಗೆ ನಮ್ಮ ಚಾಟ್‌ಬಾಟ್ ಅನ್ನು ಸುಧಾರಿಸುವುದು

ಈ ಪಾಠಕ್ಕಾಗಿ, ಬಳಕೆದಾರರು ತಾಂತ್ರಿಕ ಕೋರ್ಸ್‌ಗಳನ್ನು ಹುಡುಕಲು ಚಾಟ್‌ಬಾಟ್ ಬಳಸಲು ಅವಕಾಶ ನೀಡುವ ವೈಶಿಷ್ಟ್ಯವನ್ನು ನಮ್ಮ ಶಿಕ್ಷಣ ಸ್ಟಾರ್ಟ್‌ಅಪ್‌ಗಾಗಿ ನಿರ್ಮಿಸಲು ನಾವು ಬಯಸುತ್ತೇವೆ. ಅವರ ಕೌಶಲ್ಯ ಮಟ್ಟ, ಪ್ರಸ್ತುತ ಪಾತ್ರ ಮತ್ತು ಆಸಕ್ತಿಯ ತಂತ್ರಜ್ಞಾನಕ್ಕೆ ಹೊಂದುವ ಕೋರ್ಸ್‌ಗಳನ್ನು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ.

ಈ ಸನ್ನಿವೇಶವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು, ನಾವು ಇವುಗಳ ಸಂಯೋಜನೆಯನ್ನು ಬಳಸುತ್ತೇವೆ:

- `Azure OpenAI` ಬಳಕೆದಾರರಿಗಾಗಿ ಚಾಟ್ ಅನುಭವವನ್ನು ರಚಿಸಲು.
- `Microsoft Learn Catalog API` ಬಳಕೆದಾರರ ವಿನಂತಿಯ ಆಧಾರದ ಮೇಲೆ ಕೋರ್ಸ್‌ಗಳನ್ನು ಹುಡುಕಲು ಅವರಿಗೆ ಸಹಾಯ ಮಾಡಲು.
- `Function Calling` ಬಳಕೆದಾರರ ಪ್ರಶ್ನೆಯನ್ನು ಪಡೆದು API ವಿನಂತಿಯನ್ನು ಮಾಡಲು ಅದನ್ನು ಫಂಕ್ಷನ್‌ಗೆ ಕಳುಹಿಸಲು.

ಆರಂಭಿಸಲು, ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಅನ್ನು ಮೊದಲಿಗೆ ಏಕೆ ಬಳಸಲು ಬಯಸುತ್ತೇವೆ ಎಂಬುದನ್ನು ನೋಡೋಣ:

## ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಏಕೆ

ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ಗೆ ಮೊದಲು, LLM ನಿಂದ ಬಂದ ಪ್ರತಿಕ್ರಿಯೆಗಳು ರಚನೆಯಿಲ್ಲದ ಮತ್ತು ಅಸಂಗತವಾಗಿದ್ದವು. ಪ್ರತಿಕ್ರಿಯೆಯ ಪ್ರತಿಯೊಂದು ವ್ಯತ್ಯಾಸವನ್ನೂ ನಿರ್ವಹಿಸಲು ಸಾಧ್ಯವಾಗುವಂತೆ ನೋಡಿಕೊಳ್ಳಲು, ಡೆವಲಪರ್‌ಗಳು ಸಂಕೀರ್ಣ ಪರಿಶೀಲನಾ ಕೋಡ್ ಬರೆಯಬೇಕಾಗಿತ್ತು. “ಸ್ಟಾಕ್‌ಹೋಮ್‌ನಲ್ಲಿ ಈಗಿನ ಹವಾಮಾನ ಹೇಗಿದೆ?” ಎಂಬಂತಹ ಪ್ರಶ್ನೆಗಳಿಗೆ ಬಳಕೆದಾರರಿಗೆ ಉತ್ತರ ಸಿಗುತ್ತಿರಲಿಲ್ಲ. ಏಕೆಂದರೆ ಮಾದರಿಗಳು ತಮ್ಮ ತರಬೇತಿಯಲ್ಲಿ ಬಳಸಿದ ಡೇಟಾದ ಕಾಲಾವಧಿಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿದ್ದವು.

ಕೆಳಗಿನ ಮಿತಿಗಳನ್ನು ನಿವಾರಿಸಲು Azure OpenAI Service ಒದಗಿಸುವ ವೈಶಿಷ್ಟ್ಯವೇ ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್:

- **ಸ್ಥಿರವಾದ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪ**. ಪ್ರತಿಕ್ರಿಯೆಯ ಸ್ವರೂಪವನ್ನು ನಾವು ಉತ್ತಮವಾಗಿ ನಿಯಂತ್ರಿಸಿದರೆ, ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಮುಂದಿನ ಹಂತಗಳಲ್ಲಿ ಇತರ ವ್ಯವಸ್ಥೆಗಳೊಂದಿಗೆ ಹೆಚ್ಚು ಸುಲಭವಾಗಿ ಸಂಯೋಜಿಸಬಹುದು.
- **ಬಾಹ್ಯ ಡೇಟಾ**. ಚಾಟ್ ಸಂದರ್ಭದಲ್ಲೇ ಅಪ್ಲಿಕೇಶನ್‌ನ ಇತರ ಮೂಲಗಳಿಂದ ಡೇಟಾವನ್ನು ಬಳಸುವ ಸಾಮರ್ಥ್ಯ.

## ಸನ್ನಿವೇಶದ ಮೂಲಕ ಸಮಸ್ಯೆಯನ್ನು ವಿವರಿಸುವುದು

> ನೀವು ಇದನ್ನು ಬಳಸಬೇಕೆಂದು ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ [ಒಳಗೊಂಡಿರುವ ನೋಟ್‌ಬುಕ್](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ಕೆಳಗಿನ ಸನ್ನಿವೇಶವನ್ನು ರನ್ ಮಾಡಲು ಬಯಸಿದರೆ. ಫಂಕ್ಷನ್‌ಗಳು ಈ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಲು ಹೇಗೆ ಸಹಾಯ ಮಾಡಬಹುದು ಎಂಬುದನ್ನು ವಿವರಿಸಲು ನಾವು ಪ್ರಯತ್ನಿಸುತ್ತಿರುವಾಗ, ನೀವು ಓದುತ್ತಾ ಮುಂದುವರಿಯಬಹುದು ಕೂಡ.

ಪ್ರತಿಕ್ರಿಯೆಯ ಸ್ವರೂಪಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಸಮಸ್ಯೆಯನ್ನು ವಿವರಿಸುವ ಉದಾಹರಣೆಯನ್ನು ನೋಡೋಣ:

ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಸೂಕ್ತವಾದ ಕೋರ್ಸ್ ಅನ್ನು ಶಿಫಾರಸು ಮಾಡಲು ಅವರ ಡೇಟಾಬೇಸ್ ರಚಿಸಲು ಬಯಸುತ್ತೇವೆ ಎಂದುಕೊಳ್ಳಿ. ಕೆಳಗೆ, ಡೇಟಾದ ವಿಷಯದಲ್ಲಿ ಬಹಳ ಹೋಲುವ ಇಬ್ಬರು ವಿದ್ಯಾರ್ಥಿಗಳ ವಿವರಣೆಗಳಿವೆ.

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

   Azure OpenAI ಗೆ ನಮ್ಮ ಸಂಪರ್ಕವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವ ಕೆಲವು Python ಕೋಡ್ ಕೆಳಗಿದೆ. ನಾವು v1 ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸುವುದರಿಂದ, ಕೇವಲ ಇದನ್ನು ಮಾತ್ರ ಹೊಂದಿಸಬೇಕು `api_key` ಮತ್ತು `base_url` (ಅಗತ್ಯವಿಲ್ಲ `api_version` ಅಗತ್ಯವಿದೆ).

1. ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಇಬ್ಬರು ವಿದ್ಯಾರ್ಥಿಗಳ ವಿವರಣೆಗಳನ್ನು ರಚಿಸುವುದು `student_1_description` ಮತ್ತು `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   ಡೇಟಾವನ್ನು ಪಾರ್ಸ್ ಮಾಡಲು ಮೇಲಿನ ವಿದ್ಯಾರ್ಥಿಗಳ ವಿವರಣೆಗಳನ್ನು LLM ಗೆ ಕಳುಹಿಸಲು ನಾವು ಬಯಸುತ್ತೇವೆ. ಈ ಡೇಟಾವನ್ನು ನಂತರ ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಬಳಸಬಹುದು, API ಗೆ ಕಳುಹಿಸಬಹುದು ಅಥವಾ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಬಹುದು.

1. ನಮಗೆ ಆಸಕ್ತಿಯಿರುವ ಮಾಹಿತಿಯನ್ನು LLM ಗೆ ಸೂಚಿಸುವ ಎರಡು ಒಂದೇ ರೀತಿಯ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸೋಣ:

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

   ಮೇಲಿನ ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆದು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು JSON ಸ್ವರೂಪದಲ್ಲಿ ಹಿಂತಿರುಗಿಸುವಂತೆ LLM ಗೆ ಸೂಚಿಸುತ್ತವೆ.

1. ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮತ್ತು Azure OpenAI ಸಂಪರ್ಕವನ್ನು ಹೊಂದಿಸಿದ ನಂತರ, ಈಗ ಇದನ್ನು ಬಳಸಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು LLM ಗೆ ಕಳುಹಿಸುತ್ತೇವೆ `client.responses.create`ನಲ್ಲಿ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಸಂಗ್ರಹಿಸುತ್ತೇವೆ `input` ವೇರಿಯೇಬಲ್‌ಗೆ ಪಾತ್ರವನ್ನು ನಿಯೋಜಿಸುತ್ತೇವೆ `user`ಇದು ಬಳಕೆದಾರರು ಚಾಟ್‌ಬಾಟ್‌ಗೆ ಸಂದೇಶ ಬರೆಯುವುದನ್ನು ಅನುಕರಿಸುತ್ತದೆ.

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

ಈಗ ನಾವು ಎರಡೂ ವಿನಂತಿಗಳನ್ನು LLM ಗೆ ಕಳುಹಿಸಬಹುದು ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಈ ರೀತಿಯಾಗಿ ಕಂಡು ಪರಿಶೀಲಿಸಬಹುದು `openai_response1.output_text`.

1. ಕೊನೆಯದಾಗಿ, ಇದನ್ನು ಕರೆಯುವ ಮೂಲಕ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು JSON ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸಬಹುದು `json.loads`:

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

   ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಒಂದೇ ಆಗಿದ್ದರೂ, ವಿವರಣೆಗಳು ಹೋಲುತ್ತವೆಯಾದರೂ, ಈ ಗುಣಲಕ್ಷಣದ ಮೌಲ್ಯಗಳು `Grades` ವಿಭಿನ್ನವಾಗಿ ಸ್ವರೂಪಗೊಳಿಸಿರುವುದನ್ನು ನಾವು ಕಾಣುತ್ತೇವೆ. ಕೆಲವೊಮ್ಮೆ ನಮಗೆ ಈ ಸ್ವರೂಪ ಸಿಗಬಹುದು `3.7` ಅಥವಾ `3.7 GPA` ಉದಾಹರಣೆಗೆ.

   ಈ ಫಲಿತಾಂಶಕ್ಕೆ ಕಾರಣ, LLM ಲಿಖಿತ ಪ್ರಾಂಪ್ಟ್ ರೂಪದಲ್ಲಿರುವ ರಚನೆಯಿಲ್ಲದ ಡೇಟಾವನ್ನು ಪಡೆದು, ರಚನೆಯಿಲ್ಲದ ಡೇಟಾವನ್ನೇ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಈ ಡೇಟಾವನ್ನು ಸಂಗ್ರಹಿಸುವಾಗ ಅಥವಾ ಬಳಸುವಾಗ ಏನನ್ನು ನಿರೀಕ್ಷಿಸಬೇಕು ಎಂದು ತಿಳಿಯಲು ನಮಗೆ ರಚನಾತ್ಮಕ ಸ್ವರೂಪ ಬೇಕು

ಹಾಗಾದರೆ ಸ್ವರೂಪದ ಸಮಸ್ಯೆಯನ್ನು ಹೇಗೆ ಪರಿಹರಿಸಬಹುದು? ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸುವುದರಿಂದ, ನಮಗೆ ರಚನಾತ್ಮಕ ಡೇಟಾ ಹಿಂತಿರುಗುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬಹುದು. ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸುವಾಗ, LLM ವಾಸ್ತವವಾಗಿ ಯಾವುದೇ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಕರೆಯುವುದಿಲ್ಲ ಅಥವಾ ರನ್ ಮಾಡುವುದಿಲ್ಲ. ಬದಲಾಗಿ, ಅದರ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಅನುಸರಿಸಲು LLM ಗಾಗಿ ನಾವು ಒಂದು ರಚನೆಯನ್ನು ಸೃಷ್ಟಿಸುತ್ತೇವೆ. ನಂತರ, ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲಿ ಯಾವ ಫಂಕ್ಷನ್ ಅನ್ನು ರನ್ ಮಾಡಬೇಕು ಎಂದು ತಿಳಿಯಲು ಆ ರಚನಾತ್ಮಕ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಬಳಸುತ್ತೇವೆ.

![ಫಂಕ್ಷನ್ ಹರಿವು](../../../translated_images/kn/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

ನಂತರ ಫಂಕ್ಷನ್‌ನಿಂದ ಹಿಂತಿರುಗಿದುದನ್ನು ಪಡೆದು LLM ಗೆ ಮತ್ತೆ ಕಳುಹಿಸಬಹುದು. ಆಗ LLM ಬಳಕೆದಾರರ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸಲು ಸಹಜ ಭಾಷೆಯಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ.

## ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳ ಬಳಕೆಯ ಸಂದರ್ಭಗಳು

ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳು ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಸುಧಾರಿಸಬಹುದಾದ ಹಲವು ವಿಭಿನ್ನ ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿವೆ, ಉದಾಹರಣೆಗೆ:

- **ಬಾಹ್ಯ ಸಾಧನಗಳನ್ನು ಕರೆಯುವುದು**. ಬಳಕೆದಾರರ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಗಳನ್ನು ಒದಗಿಸುವಲ್ಲಿ ಚಾಟ್‌ಬಾಟ್‌ಗಳು ಉತ್ತಮವಾಗಿವೆ. ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್ ಬಳಸುವುದರಿಂದ, ಬಳಕೆದಾರರ ಸಂದೇಶಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಚಾಟ್‌ಬಾಟ್‌ಗಳು ಕೆಲವು ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ವಿದ್ಯಾರ್ಥಿಯೊಬ್ಬರು “ಈ ವಿಷಯದಲ್ಲಿ ನನಗೆ ಹೆಚ್ಚಿನ ಸಹಾಯ ಬೇಕೆಂದು ನನ್ನ ಬೋಧಕರಿಗೆ ಇಮೇಲ್ ಕಳುಹಿಸಿ” ಎಂದು ಚಾಟ್‌ಬಾಟ್‌ಗೆ ಕೇಳಬಹುದು. ಇದರಿಂದ ಈ ಫಂಕ್ಷನ್ ಕಾಲ್ ಆಗಬಹುದು `send_email(to: string, body: string)`

- **API ಅಥವಾ ಡೇಟಾಬೇಸ್ ಪ್ರಶ್ನೆಗಳನ್ನು ರಚಿಸುವುದು**. ಸಹಜ ಭಾಷೆಯನ್ನು ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಿದ ಪ್ರಶ್ನೆ ಅಥವಾ API ವಿನಂತಿಯಾಗಿ ಪರಿವರ್ತಿಸುವ ಮೂಲಕ ಬಳಕೆದಾರರು ಮಾಹಿತಿಯನ್ನು ಹುಡುಕಬಹುದು. ಉದಾಹರಣೆಗೆ, “ಕೊನೆಯ ಅಸೈನ್‌ಮೆಂಟ್ ಅನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ವಿದ್ಯಾರ್ಥಿಗಳು ಯಾರು?” ಎಂದು ಶಿಕ್ಷಕರು ಕೇಳಿದಾಗ, ಈ ಹೆಸರಿನ ಫಂಕ್ಷನ್ ಅನ್ನು ಕರೆಯಬಹುದು `get_completed(student_name: string, assignment: int, current_status: string)`

- **ರಚನಾತ್ಮಕ ಡೇಟಾವನ್ನು ರಚಿಸುವುದು**. ಬಳಕೆದಾರರು ಪಠ್ಯದ ಬ್ಲಾಕ್ ಅಥವಾ CSV ತೆಗೆದುಕೊಂಡು, ಅದರಿಂದ ಮುಖ್ಯ ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆಯಲು LLM ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ವಿದ್ಯಾರ್ಥಿಯೊಬ್ಬರು ಶಾಂತಿ ಒಪ್ಪಂದಗಳ ಕುರಿತಾದ ವಿಕಿಪೀಡಿಯ ಲೇಖನವನ್ನು AI ಫ್ಲ್ಯಾಶ್‌ಕಾರ್ಡ್‌ಗಳನ್ನು ರಚಿಸಲು ಪರಿವರ್ತಿಸಬಹುದು. ಇದನ್ನು ಈ ಹೆಸರಿನ ಫಂಕ್ಷನ್ ಬಳಸಿ ಮಾಡಬಹುದು `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## ನಿಮ್ಮ ಮೊದಲ ಫಂಕ್ಷನ್ ಕಾಲ್ ರಚಿಸುವುದು

ಫಂಕ್ಷನ್ ಕಾಲ್ ರಚಿಸುವ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ 3 ಮುಖ್ಯ ಹಂತಗಳಿವೆ:

1. **ಕರೆಯುವುದು** ನಿಮ್ಮ ಫಂಕ್ಷನ್‌ಗಳ ಪಟ್ಟಿಯೊಂದಿಗೆ Responses API ಅನ್ನು (ಟೂಲ್‌ಗಳು) ಮತ್ತು ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು.
2. **ಓದುವುದು** ಕ್ರಿಯೆಯನ್ನು ನಿರ್ವಹಿಸಲು ಮಾದರಿಯ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು, ಅಂದರೆ ಫಂಕ್ಷನ್ ಅಥವಾ API ಕಾಲ್ ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದನ್ನು.
3. **ಮಾಡುವುದು** ಫಂಕ್ಷನ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯೊಂದಿಗೆ Responses API ಗೆ ಮತ್ತೊಂದು ಕಾಲ್ ಮಾಡಿ, ಆ ಮಾಹಿತಿಯನ್ನು ಬಳಸಿ ಬಳಕೆದಾರರಿಗೆ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ರಚಿಸುವುದನ್ನು.

![LLM ಹರಿವು](../../../translated_images/kn/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ಹಂತ 1 - ಸಂದೇಶಗಳನ್ನು ರಚಿಸುವುದು

ಮೊದಲ ಹಂತವೆಂದರೆ ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು ರಚಿಸುವುದು. ಪಠ್ಯ ಇನ್‌ಪುಟ್‌ನ ಮೌಲ್ಯವನ್ನು ಪಡೆದು ಇದನ್ನು ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ನಿಯೋಜಿಸಬಹುದು ಅಥವಾ ಇಲ್ಲಿ ಮೌಲ್ಯವನ್ನು ನಿಗದಿಪಡಿಸಬಹುದು. ನೀವು Responses API ಬಳಸುತ್ತಿರುವುದು ಇದೇ ಮೊದಲಾದರೆ, ನಾವು ಇದನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಬೇಕು `role` ಮತ್ತು `content` ಸಂದೇಶದ.

ಇದು `role` ಆಗಿರಬಹುದು `system` (ನಿಯಮಗಳನ್ನು ರಚಿಸುವುದು), `assistant` (ಮಾದರಿಗಾಗಿ) ಅಥವಾ `user` (ಅಂತಿಮ ಬಳಕೆದಾರರಿಗಾಗಿ)ಆಗಿರಬಹುದು. ಫಂಕ್ಷನ್ ಕಾಲಿಂಗ್‌ಗಾಗಿ, ಇದನ್ನು ಹೀಗೆ ನಿಯೋಜಿಸುತ್ತೇವೆ `user` ಮತ್ತು ಉದಾಹರಣೆಯ ಪ್ರಶ್ನೆ.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ವಿಭಿನ್ನ ಪಾತ್ರಗಳನ್ನು ನಿಯೋಜಿಸುವುದರಿಂದ, ಸಿಸ್ಟಮ್ ಏನನ್ನಾದರೂ ಹೇಳುತ್ತಿದೆಯೇ ಅಥವಾ ಬಳಕೆದಾರರೇ ಹೇಳುತ್ತಿದ್ದಾರೆಯೇ ಎಂಬುದು LLM ಗೆ ಸ್ಪಷ್ಟವಾಗುತ್ತದೆ. ಇದರಿಂದ LLM ಮುಂದುವರಿಸಬಹುದಾದ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ನಿರ್ಮಿಸಲು ಸಹಾಯವಾಗುತ್ತದೆ.

### ಹಂತ 2 - ಫಂಕ್ಷನ್‌ಗಳನ್ನು ರಚಿಸುವುದು

ಮುಂದೆ, ನಾವು ಫಂಕ್ಷನ್ ಮತ್ತು ಅದರ ನಿಯತಾಂಕಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತೇವೆ. ಇಲ್ಲಿ ನಾವು ಕೇವಲ ಒಂದು ಫಂಕ್ಷನ್ ಅನ್ನು ಬಳಸುತ್ತೇವೆ; ಅದರ ಹೆಸರು `search_courses` ಆದರೆ ನೀವು ಹಲವು ಫಂಕ್ಷನ್‌ಗಳನ್ನು ರಚಿಸಬಹುದು.

> **ಮುಖ್ಯ** : ಫಂಕ್ಷನ್‌ಗಳನ್ನು LLM ಗೆ ಕಳುಹಿಸುವ ಸಿಸ್ಟಮ್ ಸಂದೇಶದಲ್ಲಿ ಸೇರಿಸಲಾಗುತ್ತದೆ; ನಿಮ್ಮಲ್ಲಿ ಲಭ್ಯವಿರುವ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯಲ್ಲಿಯೂ ಅವು ಸೇರುತ್ತವೆ.

ಕೆಳಗೆ, ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಐಟಂಗಳ ಸರಣಿಯಾಗಿ ರಚಿಸುತ್ತೇವೆ. ಪ್ರತಿಯೊಂದು ಐಟಂ ಸರಳ Responses API ಸ್ವರೂಪದಲ್ಲಿರುವ ಒಂದು ಟೂಲ್ ಆಗಿದ್ದು, ಅದರಲ್ಲಿ ಈ ಗುಣಲಕ್ಷಣಗಳಿರುತ್ತವೆ `type`, `name`, `description` ಮತ್ತು `parameters`:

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

ಪ್ರತಿಯೊಂದು ಫಂಕ್ಷನ್ ಉದಾಹರಣೆಯನ್ನು ಕೆಳಗೆ ಹೆಚ್ಚು ವಿವರವಾಗಿ ನೋಡೋಣ:

- `name` ನಾವು ಕರೆಯಿಸಬೇಕೆಂದು ಬಯಸುವ ಫಂಕ್ಷನ್‌ನ ಹೆಸರು.
- `description` ಇದು ಫಂಕ್ಷನ್ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದರ ವಿವರಣೆ. ಇಲ್ಲಿ ನಿರ್ದಿಷ್ಟವಾಗಿ ಮತ್ತು ಸ್ಪಷ್ಟವಾಗಿ ಹೇಳುವುದು ಮುಖ್ಯ.
- `parameters` ಮಾದರಿಯು ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ನೀಡಬೇಕೆಂದು ನೀವು ಬಯಸುವ ಮೌಲ್ಯಗಳು ಮತ್ತು ಸ್ವರೂಪಗಳ ಪಟ್ಟಿ. ನಿಯತಾಂಕಗಳ ಸರಣಿಯು ಐಟಂಗಳನ್ನು ಹೊಂದಿರುತ್ತದೆ; ಆ ಐಟಂಗಳಲ್ಲಿ ಈ ಗುಣಲಕ್ಷಣಗಳಿರುತ್ತವೆ:
  1.  `type` ಗುಣಲಕ್ಷಣಗಳ ಡೇಟಾ ಪ್ರಕಾರವನ್ನು ಇಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ.
  1.  `properties` ಮಾದರಿಯು ತನ್ನ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ ಬಳಸುವ ನಿರ್ದಿಷ್ಟ ಮೌಲ್ಯಗಳ ಪಟ್ಟಿ
      1. `name` ಕೀ ಎಂದರೆ, ಮಾದರಿಯು ತನ್ನ ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಿದ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಬಳಸುವ ಗುಣಲಕ್ಷಣದ ಹೆಸರು. ಉದಾಹರಣೆಗೆ, `product`.
      1. `type` ಈ ಗುಣಲಕ್ಷಣದ ಡೇಟಾ ಪ್ರಕಾರ. ಉದಾಹರಣೆಗೆ, `string`.
      1. `description` ನಿರ್ದಿಷ್ಟ ಗುಣಲಕ್ಷಣದ ವಿವರಣೆ.

ಇದರ ಜೊತೆಗೆ ಐಚ್ಛಿಕ ಗುಣಲಕ್ಷಣವೂ ಇದೆ `required` - ಫಂಕ್ಷನ್ ಕಾಲ್ ಪೂರ್ಣಗೊಳ್ಳಲು ಅಗತ್ಯವಿರುವ ಗುಣಲಕ್ಷಣ.

### ಹಂತ 3 - ಫಂಕ್ಷನ್ ಕಾಲ್ ಮಾಡುವುದು

ಫಂಕ್ಷನ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿದ ನಂತರ, ಅದನ್ನು Responses API ಗೆ ಮಾಡುವ ಕಾಲ್‌ನಲ್ಲಿ ಸೇರಿಸಬೇಕು. ಇದನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ಮಾಡುತ್ತೇವೆ `tools` ವಿನಂತಿಗೆ. ಈ ಸಂದರ್ಭದಲ್ಲಿ `tools=functions`.

ಹೊಂದಿಸಲು ಇನ್ನೊಂದು ಆಯ್ಕೆಯೂ ಇದೆ `tool_choice` ಗೆ `auto`. ಇದರರ್ಥ, ಯಾವ ಫಂಕ್ಷನ್ ಕರೆಯಬೇಕು ಎಂಬುದನ್ನು ನಾವೇ ನಿಯೋಜಿಸುವ ಬದಲು, ಬಳಕೆದಾರರ ಸಂದೇಶದ ಆಧಾರದ ಮೇಲೆ LLM ನಿರ್ಧರಿಸಲು ಬಿಡುತ್ತೇವೆ.

ಕೆಳಗೆ ನಾವು ಕರೆ ಮಾಡುವ ಕೆಲವು ಕೋಡ್ ಇದೆ `client.responses.create`, ನಾವು ಹೇಗೆ ಹೊಂದಿಸಿದ್ದೇವೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ `tools=functions` ಮತ್ತು `tool_choice="auto"` ಹೀಗೆ ನಾವು ಒದಗಿಸಿದ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಯಾವಾಗ ಕರೆಯಬೇಕು ಎಂಬ ಆಯ್ಕೆಯನ್ನು LLM ಗೆ ನೀಡುತ್ತೇವೆ:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ಈಗ ಹಿಂತಿರುಗುವ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಒಂದು `function_call` ಐಟಂ ಇರುತ್ತದೆ `response.output` ಅದು ಹೀಗಿರುತ್ತದೆ:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ಇಲ್ಲಿ ಫಂಕ್ಷನ್ ಹೇಗೆ `search_courses` ಕರೆಯಲ್ಪಟ್ಟಿದೆ ಮತ್ತು ಯಾವ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕರೆಯಲ್ಪಟ್ಟಿದೆ ಎಂಬುದನ್ನು ನಾವು ನೋಡಬಹುದು. ಅವುಗಳನ್ನು ಈ ಗುಣಲಕ್ಷಣದಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ `arguments` JSON ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿನ ಗುಣಲಕ್ಷಣ.

LLM, ಒದಗಿಸಿದ ಮೌಲ್ಯದಿಂದ ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆಯುವಾಗ, ಫಂಕ್ಷನ್‌ನ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೆ ಹೊಂದುವ ಡೇಟಾವನ್ನು ಕಂಡುಹಿಡಿಯಲು ಸಾಧ್ಯವಾಯಿತು. Responses API ಕಾಲ್‌ನಲ್ಲಿರುವ ಈ ನಿಯತಾಂಕಕ್ಕೆ ಒದಗಿಸಿದ ಮೌಲ್ಯದಿಂದ ಇದನ್ನು ಪಡೆಯಲಾಗಿದೆ. ಕೆಳಗೆ ಇದರ ಮೌಲ್ಯವನ್ನು ಮತ್ತೊಮ್ಮೆ ನೆನಪಿಗಾಗಿ ನೀಡಲಾಗಿದೆ `input` ಮೌಲ್ಯ: `messages` ಮೌಲ್ಯ:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ನೀವು ನೋಡುವಂತೆ, `student`, `Azure` ಮತ್ತು `beginner` ಇದರಿಂದ ಹೊರತೆಗೆಯಲಾಯಿತು `messages` ಮತ್ತು ಫಂಕ್ಷನ್‌ಗೆ ಇನ್‌ಪುಟ್ ಆಗಿ ಹೊಂದಿಸಲಾಯಿತು. ಈ ರೀತಿಯಲ್ಲಿ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಬಳಸುವುದು ಪ್ರಾಂಪ್ಟ್‌ನಿಂದ ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆಯಲು ಮಾತ್ರವಲ್ಲ, LLM ಗೆ ರಚನೆ ನೀಡಲು ಮತ್ತು ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ಕಾರ್ಯಸಾಮರ್ಥ್ಯ ಒದಗಿಸಲು ಉತ್ತಮ ಮಾರ್ಗವಾಗಿದೆ.

ಮುಂದೆ, ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಇದನ್ನು ಹೇಗೆ ಬಳಸಬಹುದು ಎಂಬುದನ್ನು ನೋಡಬೇಕು.

## ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಫಂಕ್ಷನ್ ಕಾಲ್‌ಗಳನ್ನು ಸಂಯೋಜಿಸುವುದು

LLM ನಿಂದ ಬಂದ ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಿದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರೀಕ್ಷಿಸಿದ ನಂತರ, ಈಗ ಇದನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸಬಹುದು.

### ಹರಿವನ್ನು ನಿರ್ವಹಿಸುವುದು

ಇದನ್ನು ನಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸಂಯೋಜಿಸಲು, ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಅನುಸರಿಸೋಣ:

1. ಮೊದಲು, OpenAI ಸೇವೆಗಳಿಗೆ ಕಾಲ್ ಮಾಡಿ ಪ್ರತಿಕ್ರಿಯೆಯಿಂದ ಫಂಕ್ಷನ್ ಕಾಲ್ ಐಟಂಗಳನ್ನು ಹೊರತೆಗೆಯೋಣ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ಈಗ ಕೋರ್ಸ್‌ಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯಲು Microsoft Learn API ಅನ್ನು ಕರೆಯುವ ಫಂಕ್ಷನ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸೋಣ:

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

   ಈಗ ನಾವು ನಿಜವಾದ Python ಫಂಕ್ಷನ್ ಅನ್ನು ರಚಿಸುತ್ತೇವೆ; ಅದು ಇಲ್ಲಿ ಪರಿಚಯಿಸಿದ ಫಂಕ್ಷನ್ ಹೆಸರುಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ `functions` ವೇರಿಯೇಬಲ್. ನಮಗೆ ಅಗತ್ಯವಿರುವ ಡೇಟಾವನ್ನು ಪಡೆಯಲು ನಿಜವಾದ ಬಾಹ್ಯ API ಕಾಲ್‌ಗಳನ್ನೂ ಮಾಡುತ್ತಿದ್ದೇವೆ. ಈ ಸಂದರ್ಭದಲ್ಲಿ, ತರಬೇತಿ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಹುಡುಕಲು Microsoft Learn API ಅನ್ನು ಬಳಸುತ್ತೇವೆ.

ಸರಿ, ನಾವು ರಚಿಸಿದ್ದೇವೆ `functions` ವೇರಿಯೇಬಲ್‌ಗಳು ಮತ್ತು ಅದಕ್ಕೆ ಹೊಂದುವ Python ಫಂಕ್ಷನ್. ನಮ್ಮ Python ಫಂಕ್ಷನ್ ಕರೆಯಲ್ಪಡುವಂತೆ ಈ ಎರಡನ್ನು ಹೇಗೆ ಜೋಡಿಸಬೇಕೆಂದು LLM ಗೆ ತಿಳಿಸುವುದು ಹೇಗೆ?

1. ನಾವು Python ಫಂಕ್ಷನ್ ಕರೆಯಬೇಕೇ ಎಂದು ತಿಳಿಯಲು, LLM ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರಿಶೀಲಿಸಿ ಅದರಲ್ಲಿ ಒಂದು `function_call` ಐಟಂ ಇದೆಯೇ ಎಂದು ನೋಡಿ, ಸೂಚಿಸಿರುವ ಫಂಕ್ಷನ್ ಅನ್ನು ಕರೆಯಬೇಕು. ಕೆಳಗೆ ತಿಳಿಸಿದ ಪರಿಶೀಲನೆಯನ್ನು ಹೇಗೆ ಮಾಡಬಹುದು ಎಂಬುದು ಇಲ್ಲಿದೆ:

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

   ಈ ಮೂರು ಸಾಲುಗಳು ಫಂಕ್ಷನ್ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಹೊರತೆಗೆಯುವುದನ್ನು ಹಾಗೂ ಕಾಲ್ ಮಾಡುವುದನ್ನು ಖಚಿತಪಡಿಸುತ್ತವೆ:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ನಮ್ಮ ಕೋಡ್ ರನ್ ಮಾಡಿದಾಗ ಬಂದ ಔಟ್‌ಪುಟ್ ಕೆಳಗಿದೆ:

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

1. ಈಗ ನವೀಕರಿಸಿದ ಸಂದೇಶವನ್ನು ಕಳುಹಿಸುತ್ತೇವೆ, `messages` API ಯ JSON ಫಾರ್ಮ್ಯಾಟ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯ ಬದಲಿಗೆ ಸಹಜ ಭಾಷೆಯ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪಡೆಯಲು ಅದನ್ನು LLM ಗೆ ಕಳುಹಿಸುತ್ತೇವೆ.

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

Azure OpenAI Function Calling ಕುರಿತು ನಿಮ್ಮ ಕಲಿಕೆಯನ್ನು ಮುಂದುವರಿಸಲು, ನೀವು ಇವುಗಳನ್ನು ನಿರ್ಮಿಸಬಹುದು:

- ಕಲಿಯುವವರಿಗೆ ಇನ್ನಷ್ಟು ಕೋರ್ಸ್‌ಗಳನ್ನು ಹುಡುಕಲು ಸಹಾಯ ಮಾಡಬಹುದಾದ, ಫಂಕ್ಷನ್‌ನ ಹೆಚ್ಚಿನ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು.
- ಕಲಿಯುವವರ ಮಾತೃಭಾಷೆಯಂತಹ ಹೆಚ್ಚಿನ ಮಾಹಿತಿಯನ್ನು ಕೇಳುವ ಮತ್ತೊಂದು ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ರಚಿಸಿ
- ಫಂಕ್ಷನ್ ಕರೆ ಮತ್ತು/ಅಥವಾ API ಕರೆ ಯಾವುದೇ ಸೂಕ್ತ ಕೋರ್ಸ್‌ಗಳನ್ನು ಹಿಂತಿರುಗಿಸದಿದ್ದಾಗ ದೋಷ ನಿರ್ವಹಣೆಯನ್ನು ರಚಿಸಿ

ಸುಳಿವು: ಲಭ್ಯವಿರುವ ಈ ಡೇಟಾವನ್ನು ಹೇಗೆ ಮತ್ತು ಎಲ್ಲಿ ನೋಡಬಹುದು ಎಂದು ತಿಳಿಯಲು [Learn API ಉಲ್ಲೇಖ ದಸ್ತಾವೇಜೀಕರಣ](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ಪುಟವನ್ನು ಅನುಸರಿಸಿ.

## ಅತ್ಯುತ್ತಮ ಕೆಲಸ! ಪ್ರಯಾಣವನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಮ್ಮ [ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ಗೆ ಭೇಟಿ ನೀಡಿ, ಜನರೇಟಿವ್ AI ಕುರಿತು ನಿಮ್ಮ ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಹೆಚ್ಚಿಸಿಕೊಳ್ಳಿ!

ಪಾಠ 12ಕ್ಕೆ ತೆರಳಿ. ಅಲ್ಲಿ ನಾವು [AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ UX ವಿನ್ಯಾಸಗೊಳಿಸುವುದನ್ನು](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->