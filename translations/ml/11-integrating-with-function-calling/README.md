# ഫംഗ്ഷൻ കോളിംഗുമായുള്ള സംയോജനം

[![ഫംഗ്ഷൻ കോളിംഗുമായുള്ള സംയോജനം](../../../translated_images/ml/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

മുൻ പാഠങ്ങളിലൂടെ നിങ്ങൾ ഇതിനകം ധാരാളം പഠിച്ചുകഴിഞ്ഞു. എന്നിരുന്നാലും, നമുക്ക് ഇനിയും മെച്ചപ്പെടുത്താം. പ്രതികരണം തുടർന്നുള്ള ഘട്ടങ്ങളിൽ കൈകാര്യം ചെയ്യുന്നത് എളുപ്പമാക്കാൻ കൂടുതൽ സ്ഥിരതയുള്ള പ്രതികരണ ഫോർമാറ്റ് എങ്ങനെ ലഭ്യമാക്കാമെന്നത് പരിഹരിക്കാവുന്ന ഒരു കാര്യമാണ്. കൂടാതെ, നമ്മുടെ ആപ്ലിക്കേഷൻ കൂടുതൽ സമ്പന്നമാക്കാൻ മറ്റ് ഉറവിടങ്ങളിൽ നിന്നുള്ള ഡാറ്റ ചേർക്കാനും നാം ആഗ്രഹിച്ചേക്കാം.

മുകളിൽ പറഞ്ഞ പ്രശ്നങ്ങളാണ് ഈ അധ്യായത്തിൽ പരിഹരിക്കാൻ ശ്രമിക്കുന്നത്.

## ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നവ:

- ഫംഗ്ഷൻ കോളിംഗ് എന്താണെന്നും അതിന്റെ ഉപയോഗ സാഹചര്യങ്ങൾ എന്തൊക്കെയാണെന്നും വിശദീകരിക്കുക.
- Azure OpenAI ഉപയോഗിച്ച് ഒരു ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കുക.
- ഒരു ആപ്ലിക്കേഷനിലേക്ക് ഫംഗ്ഷൻ കോൾ എങ്ങനെ സംയോജിപ്പിക്കാം.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനത്തോടെ നിങ്ങൾക്ക് താഴെപ്പറയുന്നവ ചെയ്യാനാകും:

- ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിക്കുന്നതിന്റെ ഉദ്ദേശ്യം വിശദീകരിക്കുക.
- Azure OpenAI Service ഉപയോഗിച്ച് ഫംഗ്ഷൻ കോൾ സജ്ജമാക്കുക.
- നിങ്ങളുടെ ആപ്ലിക്കേഷന്റെ ഉപയോഗ സാഹചര്യത്തിന് ഫലപ്രദമായ ഫംഗ്ഷൻ കോളുകൾ രൂപകൽപ്പന ചെയ്യുക.

## സാഹചര്യം: ഫംഗ്ഷനുകൾ ഉപയോഗിച്ച് നമ്മുടെ ചാറ്റ്ബോട്ട് മെച്ചപ്പെടുത്തൽ

ഈ പാഠത്തിൽ, ഉപയോക്താക്കൾക്ക് സാങ്കേതിക കോഴ്സുകൾ കണ്ടെത്താൻ ചാറ്റ്ബോട്ട് ഉപയോഗിക്കാനാകുന്ന ഒരു ഫീച്ചർ നമ്മുടെ വിദ്യാഭ്യാസ സ്റ്റാർട്ടപ്പിനായി നിർമ്മിക്കുകയാണ് ലക്ഷ്യം. അവരുടെ നൈപുണ്യ നിലവാരത്തിനും നിലവിലെ ജോലിക്കും താൽപ്പര്യമുള്ള സാങ്കേതികവിദ്യയ്ക്കും അനുയോജ്യമായ കോഴ്സുകൾ നാം ശുപാർശ ചെയ്യും.

ഈ സാഹചര്യം പൂർത്തിയാക്കാൻ, താഴെപ്പറയുന്നവ സംയോജിപ്പിച്ച് ഉപയോഗിക്കും:

- `Azure OpenAI` ഉപയോക്താവിന് ഒരു ചാറ്റ് അനുഭവം സൃഷ്ടിക്കാൻ.
- `Microsoft Learn Catalog API` ഉപയോക്താവിന്റെ അഭ്യർത്ഥനയുടെ അടിസ്ഥാനത്തിൽ കോഴ്സുകൾ കണ്ടെത്താൻ സഹായിക്കുന്നതിന്.
- `Function Calling` ഉപയോക്താവിന്റെ ചോദ്യം സ്വീകരിച്ച് API അഭ്യർത്ഥന നടത്തുന്നതിനായി ഒരു ഫംഗ്ഷനിലേക്ക് അയയ്ക്കാൻ.

ആരംഭിക്കുന്നതിന്, ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിക്കാൻ ആഗ്രഹിക്കുന്നത് എന്തുകൊണ്ടാണെന്ന് ആദ്യം നോക്കാം:

## എന്തുകൊണ്ട് ഫംഗ്ഷൻ കോളിംഗ്

ഫംഗ്ഷൻ കോളിംഗ് വരുന്നതിനുമുമ്പ്, LLM-ൽ നിന്നുള്ള പ്രതികരണങ്ങൾ ഘടനയില്ലാത്തതും സ്ഥിരതയില്ലാത്തതുമായിരുന്നു. പ്രതികരണത്തിന്റെ ഓരോ വ്യതിയാനവും കൈകാര്യം ചെയ്യാനാകുമെന്ന് ഉറപ്പാക്കാൻ ഡെവലപ്പർമാർ സങ്കീർണ്ണമായ പരിശോധനാ കോഡ് എഴുതേണ്ടിയിരുന്നു. ഉപയോക്താക്കൾക്ക് "സ്റ്റോക്ക്ഹോമിലെ ഇപ്പോഴത്തെ കാലാവസ്ഥ എന്താണ്?" പോലുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം ലഭിക്കുമായിരുന്നില്ല. മോഡലുകളുടെ അറിവ് അവയെ പരിശീലിപ്പിച്ച ഡാറ്റയുടെ കാലപരിധിയിൽ ഒതുങ്ങിയിരുന്നതാണ് ഇതിന് കാരണം.

താഴെപ്പറയുന്ന പരിമിതികളെ മറികടക്കാനുള്ള Azure OpenAI Service-ന്റെ ഒരു ഫീച്ചറാണ് ഫംഗ്ഷൻ കോളിംഗ്:

- **സ്ഥിരതയുള്ള പ്രതികരണ ഫോർമാറ്റ്**. പ്രതികരണ ഫോർമാറ്റ് കൂടുതൽ നന്നായി നിയന്ത്രിക്കാനായാൽ, തുടർന്നുള്ള ഘട്ടങ്ങളിൽ പ്രതികരണം മറ്റ് സിസ്റ്റങ്ങളുമായി കൂടുതൽ എളുപ്പത്തിൽ സംയോജിപ്പിക്കാം.
- **ബാഹ്യ ഡാറ്റ**. ഒരു ആപ്ലിക്കേഷന്റെ മറ്റ് ഉറവിടങ്ങളിൽ നിന്നുള്ള ഡാറ്റ ചാറ്റ് സാഹചര്യത്തിൽ ഉപയോഗിക്കാനുള്ള കഴിവ്.

## ഒരു സാഹചര്യത്തിലൂടെ പ്രശ്നം വിശദീകരിക്കൽ

> താഴെയുള്ള സാഹചര്യം പ്രവർത്തിപ്പിക്കണമെങ്കിൽ [ഉൾപ്പെടുത്തിയിരിക്കുന്ന നോട്ട്ബുക്ക്](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ഉപയോഗിക്കാൻ ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നു. ഫംഗ്ഷനുകൾക്ക് പരിഹരിക്കാൻ സഹായിക്കാവുന്ന ഒരു പ്രശ്നം വിശദീകരിക്കാനാണ് ഞങ്ങൾ ശ്രമിക്കുന്നത് എന്നതിനാൽ, നിങ്ങൾക്ക് വായിച്ചുകൊണ്ടും മുന്നോട്ടുപോകാം.

പ്രതികരണ ഫോർമാറ്റിലെ പ്രശ്നം വിശദീകരിക്കുന്ന ഉദാഹരണം നോക്കാം:

വിദ്യാർത്ഥികൾക്ക് അനുയോജ്യമായ കോഴ്സ് നിർദ്ദേശിക്കാൻ അവരുടെ ഡാറ്റയുടെ ഒരു ഡാറ്റാബേസ് സൃഷ്ടിക്കണമെന്ന് കരുതുക. അടങ്ങിയിരിക്കുന്ന ഡാറ്റയിൽ വളരെ സാമ്യമുള്ള രണ്ട് വിദ്യാർത്ഥി വിവരണങ്ങൾ താഴെ നൽകിയിരിക്കുന്നു.

1. നമ്മുടെ Azure OpenAI റിസോഴ്സിലേക്ക് ഒരു കണക്ഷൻ സൃഷ്ടിക്കുക:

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

   Azure OpenAI-യിലേക്കുള്ള കണക്ഷൻ കോൺഫിഗർ ചെയ്യുന്നതിനുള്ള ചില Python കോഡ് താഴെ നൽകിയിരിക്കുന്നു. നാം v1 endpoint ഉപയോഗിക്കുന്നതിനാൽ, സജ്ജമാക്കേണ്ടത് `api_key` കൂടാതെ `base_url` (ഇതൊന്നും `api_version` ആവശ്യമില്ല).

1. വേരിയബിളുകൾ ഉപയോഗിച്ച് രണ്ട് വിദ്യാർത്ഥി വിവരണങ്ങൾ സൃഷ്ടിക്കുക `student_1_description` കൂടാതെ `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   ഡാറ്റ പാഴ്സ് ചെയ്യാൻ മുകളിലെ വിദ്യാർത്ഥി വിവരണങ്ങൾ ഒരു LLM-ലേക്ക് അയയ്ക്കണം. ഈ ഡാറ്റ പിന്നീട് നമ്മുടെ ആപ്ലിക്കേഷനിൽ ഉപയോഗിക്കാനും API-യിലേക്ക് അയയ്ക്കാനും ഡാറ്റാബേസിൽ സൂക്ഷിക്കാനും കഴിയും.

1. നമുക്ക് ഏത് വിവരങ്ങളിലാണ് താൽപ്പര്യമെന്ന് LLM-ന് നിർദ്ദേശം നൽകുന്ന ഒരേപോലുള്ള രണ്ട് പ്രോംപ്റ്റുകൾ സൃഷ്ടിക്കാം:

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

   മുകളിലെ പ്രോംപ്റ്റുകൾ വിവരങ്ങൾ വേർതിരിച്ചെടുത്ത് JSON ഫോർമാറ്റിൽ പ്രതികരണം നൽകാൻ LLM-ന് നിർദ്ദേശം നൽകുന്നു.

1. പ്രോംപ്റ്റുകളും Azure OpenAI-യിലേക്കുള്ള കണക്ഷനും സജ്ജമാക്കിയ ശേഷം, ഇപ്പോൾ ഇത് ഉപയോഗിച്ച് പ്രോംപ്റ്റുകൾ LLM-ലേക്ക് അയയ്ക്കാം: `client.responses.create`. നാം പ്രോംപ്റ്റ് ഇതിൽ സൂക്ഷിക്കുന്നു: `input` എന്ന വേരിയബിളിൽ; റോളായി നൽകുന്നത് `user`. ഒരു ചാറ്റ്ബോട്ടിലേക്ക് ഉപയോക്താവ് എഴുതുന്ന സന്ദേശം അനുകരിക്കാനാണിത്.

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

ഇപ്പോൾ രണ്ട് അഭ്യർത്ഥനകളും LLM-ലേക്ക് അയച്ച്, ലഭിക്കുന്ന പ്രതികരണം ഇങ്ങനെ കണ്ടെത്തി പരിശോധിക്കാം: `openai_response1.output_text`.

1. അവസാനമായി, ഇത് വിളിച്ച് പ്രതികരണം JSON ഫോർമാറ്റിലേക്ക് മാറ്റാം: `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   പ്രതികരണം 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   പ്രതികരണം 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   പ്രോംപ്റ്റുകൾ ഒരുപോലെയും വിവരണങ്ങൾ സമാനവുമാണെങ്കിലും, താഴെപ്പറയുന്ന പ്രോപ്പർട്ടിയുടെ മൂല്യങ്ങൾ വ്യത്യസ്തമായി ഫോർമാറ്റ് ചെയ്തിരിക്കുന്നതായി കാണാം: `Grades` എന്ന പ്രോപ്പർട്ടി; ഉദാഹരണത്തിന്, ചിലപ്പോൾ ലഭിക്കുന്ന ഫോർമാറ്റ് `3.7` അല്ലെങ്കിൽ `3.7 GPA` ആയിരിക്കാം.

   LLM എഴുതിയ പ്രോംപ്റ്റിന്റെ രൂപത്തിലുള്ള ഘടനയില്ലാത്ത ഡാറ്റ സ്വീകരിക്കുകയും ഘടനയില്ലാത്ത ഡാറ്റ തന്നെ തിരികെ നൽകുകയും ചെയ്യുന്നതിനാലാണ് ഈ ഫലം ഉണ്ടാകുന്നത്. ഈ ഡാറ്റ സൂക്ഷിക്കുമ്പോഴോ ഉപയോഗിക്കുമ്പോഴോ എന്താണ് പ്രതീക്ഷിക്കേണ്ടതെന്ന് അറിയാൻ നമുക്ക് ഒരു ഘടനാപരമായ ഫോർമാറ്റ് ആവശ്യമാണ്.

അപ്പോൾ ഫോർമാറ്റിംഗ് പ്രശ്നം എങ്ങനെ പരിഹരിക്കാം? ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിച്ച് ഘടനാപരമായ ഡാറ്റ തിരികെ ലഭിക്കുന്നുവെന്ന് ഉറപ്പാക്കാം. ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിക്കുമ്പോൾ LLM യഥാർത്ഥത്തിൽ ഫംഗ്ഷനുകളൊന്നും വിളിക്കുകയോ പ്രവർത്തിപ്പിക്കുകയോ ചെയ്യുന്നില്ല. പകരം, LLM അതിന്റെ പ്രതികരണങ്ങളിൽ പിന്തുടരേണ്ട ഒരു ഘടന നാം സൃഷ്ടിക്കുന്നു. തുടർന്ന്, നമ്മുടെ ആപ്ലിക്കേഷനുകളിൽ ഏത് ഫംഗ്ഷൻ പ്രവർത്തിപ്പിക്കണമെന്ന് അറിയാൻ ആ ഘടനാപരമായ പ്രതികരണങ്ങൾ ഉപയോഗിക്കുന്നു.

![ഫംഗ്ഷൻ പ്രവാഹം](../../../translated_images/ml/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

ഫംഗ്ഷൻ തിരികെ നൽകുന്ന ഫലം എടുത്ത് നമുക്ക് LLM-ലേക്ക് വീണ്ടും അയയ്ക്കാം. തുടർന്ന് ഉപയോക്താവിന്റെ ചോദ്യത്തിന് ഉത്തരം നൽകാൻ LLM സ്വാഭാവിക ഭാഷയിൽ പ്രതികരിക്കും.

## ഫംഗ്ഷൻ കോളുകളുടെ ഉപയോഗ സാഹചര്യങ്ങൾ

ഫംഗ്ഷൻ കോളുകൾക്ക് നിങ്ങളുടെ ആപ്പ് മെച്ചപ്പെടുത്താൻ കഴിയുന്ന നിരവധി ഉപയോഗ സാഹചര്യങ്ങളുണ്ട്, ഉദാഹരണത്തിന്:

- **ബാഹ്യ ടൂളുകൾ വിളിക്കൽ**. ഉപയോക്താക്കളുടെ ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്നതിൽ ചാറ്റ്ബോട്ടുകൾ മികച്ചതാണ്. ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിച്ച് ചാറ്റ്ബോട്ടുകൾക്ക് ഉപയോക്താക്കളുടെ സന്ദേശങ്ങൾ ഉപയോഗിച്ച് ചില ജോലികൾ പൂർത്തിയാക്കാം. ഉദാഹരണത്തിന്, ഒരു വിദ്യാർത്ഥിക്ക് ചാറ്റ്ബോട്ടിനോട് "ഈ വിഷയത്തിൽ എനിക്ക് കൂടുതൽ സഹായം വേണമെന്ന് പറഞ്ഞ് എന്റെ അധ്യാപകന് ഒരു ഇമെയിൽ അയയ്ക്കുക" എന്ന് ആവശ്യപ്പെടാം. ഇത് താഴെപ്പറയുന്ന ഫംഗ്ഷനിലേക്ക് ഒരു കോൾ നടത്താം: `send_email(to: string, body: string)`

- **API അല്ലെങ്കിൽ ഡാറ്റാബേസ് ക്വറികൾ സൃഷ്ടിക്കൽ**. ഫോർമാറ്റ് ചെയ്ത ക്വറിയിലേക്കോ API അഭ്യർത്ഥനയിലേക്കോ മാറ്റപ്പെടുന്ന സ്വാഭാവിക ഭാഷ ഉപയോഗിച്ച് ഉപയോക്താക്കൾക്ക് വിവരങ്ങൾ കണ്ടെത്താം. ഉദാഹരണത്തിന്, "കഴിഞ്ഞ അസൈൻമെന്റ് പൂർത്തിയാക്കിയ വിദ്യാർത്ഥികൾ ആരൊക്കെയാണ്" എന്ന് ഒരു അധ്യാപകൻ ചോദിക്കുമ്പോൾ, താഴെപ്പറയുന്ന പേരിലുള്ള ഫംഗ്ഷൻ വിളിക്കാം: `get_completed(student_name: string, assignment: int, current_status: string)`

- **ഘടനാപരമായ ഡാറ്റ സൃഷ്ടിക്കൽ**. ഉപയോക്താക്കൾക്ക് ഒരു ടെക്സ്റ്റ് ബ്ലോക്കോ CSV-യോ എടുത്ത് അതിൽ നിന്ന് പ്രധാന വിവരങ്ങൾ വേർതിരിച്ചെടുക്കാൻ LLM ഉപയോഗിക്കാം. ഉദാഹരണത്തിന്, സമാധാന ഉടമ്പടികളെക്കുറിച്ചുള്ള ഒരു Wikipedia ലേഖനം ഉപയോഗിച്ച് ഒരു വിദ്യാർത്ഥിക്ക് AI ഫ്ലാഷ്കാർഡുകൾ സൃഷ്ടിക്കാം. താഴെപ്പറയുന്ന പേരിലുള്ള ഫംഗ്ഷൻ ഉപയോഗിച്ച് ഇത് ചെയ്യാം: `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## നിങ്ങളുടെ ആദ്യ ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കൽ

ഒരു ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കുന്ന പ്രക്രിയയിൽ മൂന്ന് പ്രധാന ഘട്ടങ്ങളുണ്ട്:

1. **വിളിക്കുക** നിങ്ങളുടെ ഫംഗ്ഷനുകളുടെ പട്ടിക (ടൂളുകൾ) ഒരു ഉപയോക്തൃ സന്ദേശം എന്നിവ സഹിതം Responses API വിളിക്കുക.
2. **വായിക്കുക** ഒരു പ്രവർത്തനം നടത്താൻ, അതായത് ഒരു ഫംഗ്ഷനോ API കോളോ പ്രവർത്തിപ്പിക്കാൻ, മോഡലിന്റെ പ്രതികരണം വായിക്കുക.
3. **നടത്തുക** നിങ്ങളുടെ ഫംഗ്ഷനിൽ നിന്നുള്ള പ്രതികരണം സഹിതം Responses API-യിലേക്ക് മറ്റൊരു കോൾ നടത്തുക. ഉപയോക്താവിന് മറുപടി സൃഷ്ടിക്കാൻ ആ വിവരം ഉപയോഗിക്കാനാണിത്.

![LLM പ്രവാഹം](../../../translated_images/ml/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ഘട്ടം 1 - സന്ദേശങ്ങൾ സൃഷ്ടിക്കൽ

ആദ്യ ഘട്ടം ഒരു ഉപയോക്തൃ സന്ദേശം സൃഷ്ടിക്കുകയാണ്. ഒരു ടെക്സ്റ്റ് ഇൻപുട്ടിന്റെ മൂല്യം എടുത്ത് ഇത് ഡൈനാമിക്കായി നൽകാം, അല്ലെങ്കിൽ ഇവിടെ ഒരു മൂല്യം നൽകാം. നിങ്ങൾ ആദ്യമായാണ് Responses API ഉപയോഗിക്കുന്നതെങ്കിൽ, സന്ദേശത്തിന്റെ താഴെപ്പറയുന്നവ നിർവചിക്കേണ്ടതുണ്ട്: `role` കൂടാതെ `content` എന്നിവ.

ഈ `role` താഴെപ്പറയുന്നവയിൽ ഒന്നാകാം: `system` (നിയമങ്ങൾ സൃഷ്ടിക്കുന്നത്), `assistant` (മോഡൽ) അല്ലെങ്കിൽ `user` (അന്തിമ ഉപയോക്താവ്). ഫംഗ്ഷൻ കോളിംഗിനായി, നാം ഇത് ഇങ്ങനെ നിശ്ചയിക്കും: `user` കൂടാതെ ഒരു ഉദാഹരണ ചോദ്യവും നൽകും.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

വ്യത്യസ്ത റോളുകൾ നൽകുന്നതിലൂടെ, എന്തെങ്കിലും പറയുന്നത് സിസ്റ്റമാണോ ഉപയോക്താവാണോ എന്ന് LLM-ന് വ്യക്തമാകും. ഇതുവഴി LLM-ന് തുടർന്നുപയോഗിക്കാവുന്ന സംഭാഷണ ചരിത്രം നിർമ്മിക്കാൻ സഹായിക്കുന്നു.

### ഘട്ടം 2 - ഫംഗ്ഷനുകൾ സൃഷ്ടിക്കൽ

അടുത്തതായി, ഒരു ഫംഗ്ഷനും അതിന്റെ പാരാമീറ്ററുകളും നിർവചിക്കും. ഇവിടെ താഴെപ്പറയുന്ന പേരിലുള്ള ഒരു ഫംഗ്ഷൻ മാത്രമേ ഉപയോഗിക്കുന്നുള്ളൂ: `search_courses` എന്നാൽ നിങ്ങൾക്ക് ഒന്നിലധികം ഫംഗ്ഷനുകൾ സൃഷ്ടിക്കാം.

> **പ്രധാനം** : ഫംഗ്ഷനുകൾ LLM-ലേക്കുള്ള സിസ്റ്റം സന്ദേശത്തിൽ ഉൾപ്പെടുന്നു; അതിനാൽ നിങ്ങൾക്ക് ലഭ്യമായ ടോക്കണുകളുടെ എണ്ണത്തിൽ അവയും കണക്കാക്കപ്പെടും.

താഴെ, ഇനങ്ങളുടെ ഒരു അറേ ആയാണ് നാം ഫംഗ്ഷനുകൾ സൃഷ്ടിക്കുന്നത്. ഓരോ ഇനവും ഫ്ലാറ്റ് Responses API ഫോർമാറ്റിലുള്ള ഒരു ടൂളാണ്; അതിന്റെ പ്രോപ്പർട്ടികൾ ഇവയാണ്: `type`, `name`, `description` കൂടാതെ `parameters`:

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

ഓരോ ഫംഗ്ഷൻ ഇൻസ്റ്റൻസും താഴെ കൂടുതൽ വിശദമായി വിവരിക്കാം:

- `name` - നാം വിളിക്കാൻ ആഗ്രഹിക്കുന്ന ഫംഗ്ഷന്റെ പേര്.
- `description` - ഫംഗ്ഷൻ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്നതിന്റെ വിവരണം. ഇവിടെ കൃത്യവും വ്യക്തവുമായിരിക്കേണ്ടത് പ്രധാനമാണ്.
- `parameters` - മോഡൽ അതിന്റെ പ്രതികരണത്തിൽ സൃഷ്ടിക്കണമെന്ന് നിങ്ങൾ ആഗ്രഹിക്കുന്ന മൂല്യങ്ങളുടെയും ഫോർമാറ്റിന്റെയും പട്ടിക. parameters അറേയിലെ ഇനങ്ങൾക്ക് താഴെപ്പറയുന്ന പ്രോപ്പർട്ടികളുണ്ട്:
  1.  `type` - പ്രോപ്പർട്ടികൾ സൂക്ഷിക്കുന്ന ഡാറ്റാ തരം.
  1.  `properties` - മോഡൽ അതിന്റെ പ്രതികരണത്തിനായി ഉപയോഗിക്കുന്ന നിർദ്ദിഷ്ട മൂല്യങ്ങളുടെ പട്ടിക.
      1. `name` - ഫോർമാറ്റ് ചെയ്ത പ്രതികരണത്തിൽ മോഡൽ ഉപയോഗിക്കുന്ന പ്രോപ്പർട്ടിയുടെ പേരാണ് കീ, ഉദാഹരണത്തിന്, `product`.
      1. `type` - ഈ പ്രോപ്പർട്ടിയുടെ ഡാറ്റാ തരം, ഉദാഹരണത്തിന്, `string`.
      1. `description` - നിർദ്ദിഷ്ട പ്രോപ്പർട്ടിയുടെ വിവരണം.

ഓപ്ഷണലായ ഒരു പ്രോപ്പർട്ടിയും ഉണ്ട്: `required` - ഫംഗ്ഷൻ കോൾ പൂർത്തിയാക്കാൻ ആവശ്യമായ പ്രോപ്പർട്ടി.

### ഘട്ടം 3 - ഫംഗ്ഷൻ കോൾ നടത്തൽ

ഒരു ഫംഗ്ഷൻ നിർവചിച്ച ശേഷം, അത് Responses API-യിലേക്കുള്ള കോളിൽ ഉൾപ്പെടുത്തേണ്ടതുണ്ട്. അഭ്യർത്ഥനയിൽ ഇത് ചേർത്താണ് നാം അത് ചെയ്യുന്നത്: `tools` . ഈ സാഹചര്യത്തിൽ `tools=functions`.

ഇത് സജ്ജമാക്കാനുള്ള ഓപ്ഷനും ഉണ്ട്: `tool_choice` ഇങ്ങനെ: `auto`. അതായത്, നാം സ്വയം നിശ്ചയിക്കുന്നതിന് പകരം ഉപയോക്തൃ സന്ദേശത്തിന്റെ അടിസ്ഥാനത്തിൽ ഏത് ഫംഗ്ഷൻ വിളിക്കണമെന്ന് LLM-നെ തീരുമാനിക്കാൻ അനുവദിക്കും.

താഴെയുള്ള കോഡിൽ നാം ഇത് വിളിക്കുന്നു: `client.responses.create`, ഇത് എങ്ങനെ സജ്ജമാക്കുന്നു എന്ന് ശ്രദ്ധിക്കുക: `tools=functions` കൂടാതെ `tool_choice="auto"` ഇങ്ങനെ നാം നൽകുന്ന ഫംഗ്ഷനുകൾ എപ്പോൾ വിളിക്കണമെന്ന് തിരഞ്ഞെടുക്കാൻ LLM-ന് അവസരം നൽകുന്നു:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ഇപ്പോൾ തിരികെ വരുന്ന പ്രതികരണത്തിൽ ഒരു ഇനം ഉൾപ്പെടുന്നു: `function_call` എന്ന ഇനം ഇതിൽ: `response.output` അത് ഇങ്ങനെയിരിക്കും:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ഇവിടെ താഴെപ്പറയുന്ന ഫംഗ്ഷൻ എങ്ങനെ വിളിക്കപ്പെട്ടുവെന്നും ഏതൊക്കെ ആർഗ്യുമെന്റുകളാണ് നൽകിയതെന്നും കാണാം; അവ പട്ടികപ്പെടുത്തിയിരിക്കുന്നത് `search_courses` എന്ന ഫംഗ്ഷൻ; അവ പട്ടികപ്പെടുത്തിയിരിക്കുന്നത് `arguments` എന്ന JSON പ്രതികരണത്തിലെ പ്രോപ്പർട്ടിയിലാണ്.

Responses API കോളിലെ താഴെപ്പറയുന്ന പാരാമീറ്ററിന് നൽകിയ മൂല്യത്തിൽ നിന്ന് വിവരങ്ങൾ വേർതിരിച്ചെടുക്കുമ്പോൾ, ഫംഗ്ഷന്റെ ആർഗ്യുമെന്റുകൾക്ക് അനുയോജ്യമായ ഡാറ്റ കണ്ടെത്താൻ LLM-ന് കഴിഞ്ഞു എന്നതാണ് നിഗമനം: `input` എന്ന പാരാമീറ്റർ. താഴെ ഇതിന്റെ മൂല്യം വീണ്ടും കാണിക്കുന്നു: `messages` എന്നതിന്റെ മൂല്യം:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

നിങ്ങൾക്ക് കാണാനാകുന്നതുപോലെ, `student`, `Azure` കൂടാതെ `beginner` എന്നിവ ഇതിൽ നിന്ന് വേർതിരിച്ചെടുത്ത്: `messages` ഫംഗ്ഷന്റെ ഇൻപുട്ടായി സജ്ജമാക്കി. ഇങ്ങനെ ഫംഗ്ഷനുകൾ ഉപയോഗിക്കുന്നത് ഒരു പ്രോംപ്റ്റിൽ നിന്ന് വിവരങ്ങൾ വേർതിരിച്ചെടുക്കാനും LLM-ന് ഘടന നൽകാനും വീണ്ടും ഉപയോഗിക്കാവുന്ന പ്രവർത്തനക്ഷമത ലഭ്യമാക്കാനുമുള്ള മികച്ച മാർഗമാണ്.

അടുത്തതായി, ഇത് നമ്മുടെ ആപ്പിൽ എങ്ങനെ ഉപയോഗിക്കാമെന്ന് നോക്കണം.

## ഒരു ആപ്ലിക്കേഷനിലേക്ക് ഫംഗ്ഷൻ കോളുകൾ സംയോജിപ്പിക്കൽ

LLM-ൽ നിന്നുള്ള ഫോർമാറ്റ് ചെയ്ത പ്രതികരണം പരീക്ഷിച്ചുകഴിഞ്ഞതിനാൽ, ഇപ്പോൾ ഇത് ഒരു ആപ്ലിക്കേഷനിലേക്ക് സംയോജിപ്പിക്കാം.

### പ്രവാഹം നിയന്ത്രിക്കൽ

ഇത് നമ്മുടെ ആപ്ലിക്കേഷനിലേക്ക് സംയോജിപ്പിക്കാൻ, താഴെപ്പറയുന്ന ഘട്ടങ്ങൾ പിന്തുടരാം:

1. ആദ്യം, OpenAI സേവനങ്ങളിലേക്ക് കോൾ നടത്തി പ്രതികരണത്തിൽ നിന്ന് ഫംഗ്ഷൻ കോൾ ഇനങ്ങൾ വേർതിരിച്ചെടുക്കാം: `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ഇപ്പോൾ കോഴ്സുകളുടെ പട്ടിക ലഭിക്കാൻ Microsoft Learn API വിളിക്കുന്ന ഫംഗ്ഷൻ നിർവചിക്കും:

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

   താഴെപ്പറയുന്ന വേരിയബിളിൽ അവതരിപ്പിച്ച ഫംഗ്ഷൻ പേരുകളുമായി പൊരുത്തപ്പെടുന്ന ഒരു യഥാർത്ഥ Python ഫംഗ്ഷൻ നാം ഇപ്പോൾ സൃഷ്ടിക്കുന്നത് ശ്രദ്ധിക്കുക: `functions` എന്ന വേരിയബിൾ. ആവശ്യമായ ഡാറ്റ ലഭിക്കാൻ നാം യഥാർത്ഥ ബാഹ്യ API കോളുകളും നടത്തുന്നു. ഈ സാഹചര്യത്തിൽ, പരിശീലന മൊഡ്യൂളുകൾ തിരയാൻ Microsoft Learn API ഉപയോഗിക്കുന്നു.

ശരി, നാം സൃഷ്ടിച്ചത് `functions` എന്ന വേരിയബിളുകളും അവയ്ക്ക് അനുബന്ധമായ ഒരു Python ഫംഗ്ഷനുമാണ്. നമ്മുടെ Python ഫംഗ്ഷൻ വിളിക്കപ്പെടാൻ ഇവ രണ്ടും എങ്ങനെ ബന്ധിപ്പിക്കണമെന്ന് LLM-നോട് എങ്ങനെ പറയും?

1. ഒരു Python ഫംഗ്ഷൻ വിളിക്കേണ്ടതുണ്ടോ എന്നറിയാൻ, LLM പ്രതികരണം പരിശോധിച്ച് താഴെപ്പറയുന്ന ഇനം അതിന്റെ ഭാഗമാണോ എന്ന് നോക്കണം: `function_call` എന്ന ഇനം; ഉണ്ടെങ്കിൽ സൂചിപ്പിച്ച ഫംഗ്ഷൻ വിളിക്കണം. ആ പരിശോധന എങ്ങനെ നടത്താമെന്ന് താഴെ കാണിക്കുന്നു:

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

   ഈ മൂന്ന് വരികൾ ഫംഗ്ഷന്റെ പേരും ആർഗ്യുമെന്റുകളും വേർതിരിച്ചെടുത്ത് കോൾ നടത്തുന്നുവെന്ന് ഉറപ്പാക്കുന്നു:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   നമ്മുടെ കോഡ് പ്രവർത്തിപ്പിച്ചപ്പോൾ ലഭിച്ച ഔട്ട്പുട്ട് താഴെ കൊടുക്കുന്നു:

   **ഔട്ട്പുട്ട്**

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

1. ഇപ്പോൾ പുതുക്കിയ സന്ദേശം അയയ്ക്കും: `messages` ഇത് LLM-ലേക്ക് അയയ്ക്കുന്നതിലൂടെ API-യുടെ JSON ഫോർമാറ്റിലുള്ള പ്രതികരണത്തിന് പകരം സ്വാഭാവിക ഭാഷയിലുള്ള പ്രതികരണം ലഭിക്കും.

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

   **ഔട്ട്പുട്ട്**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## അസൈൻമെന്റ്

Azure OpenAI ഫംഗ്ഷൻ കോളിംഗിനെക്കുറിച്ചുള്ള നിങ്ങളുടെ പഠനം തുടരാൻ, നിങ്ങൾക്ക് ഇവ നിർമ്മിക്കാം:

- പഠിതാക്കളെ കൂടുതൽ കോഴ്സുകൾ കണ്ടെത്താൻ സഹായിച്ചേക്കാവുന്ന ഫംഗ്ഷന്റെ കൂടുതൽ പാരാമീറ്ററുകൾ.
- പഠിതാവിന്റെ മാതൃഭാഷ പോലുള്ള കൂടുതൽ വിവരങ്ങൾ സ്വീകരിക്കുന്ന മറ്റൊരു ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കുക
- ഫംഗ്ഷൻ കോളും കൂടാതെ/അല്ലെങ്കിൽ API കോളും അനുയോജ്യമായ കോഴ്സുകളൊന്നും നൽകുന്നില്ലെങ്കിൽ പിശക് കൈകാര്യം ചെയ്യൽ സൃഷ്ടിക്കുക

സൂചന: ഈ ഡാറ്റ എങ്ങനെ, എവിടെ ലഭ്യമാണെന്ന് കാണാൻ [Learn API റഫറൻസ് ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) പേജ് പിന്തുടരുക.

## മികച്ച പ്രവർത്തനം! യാത്ര തുടരൂ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങളുടെ ജനറേറ്റീവ് AI അറിവ് വർധിപ്പിക്കുന്നത് തുടരാൻ ഞങ്ങളുടെ [ജനറേറ്റീവ് AI പഠന ശേഖരം](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) പരിശോധിക്കുക!

പാഠം 12-ലേക്ക് പോകൂ; അവിടെ [AI ആപ്ലിക്കേഷനുകൾക്കായുള്ള UX രൂപകൽപ്പന ചെയ്യുന്നത്](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) എങ്ങനെയെന്ന് പരിശോധിക്കാം!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->