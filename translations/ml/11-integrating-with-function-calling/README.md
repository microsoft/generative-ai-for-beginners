# ഫംഗ്ഷൻ കോളിംഗുമായി സംയോജിപ്പിക്കൽ

[![ഫംഗ്ഷൻ കോളിംഗുമായി സംയോജിപ്പിക്കൽ](../../../translated_images/ml/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

മുൻപത്തെ പാഠങ്ങളിൽ ഇതുവരെ നിങ്ങൾ കുറെയധികം കാര്യങ്ങൾ പഠിച്ചു. എന്നാൽ നമുക്ക് ഇനിയും മെച്ചപ്പെടുത്താനാകും. പ്രതികരണത്തെ പിന്നീട് കൈകാര്യം ചെയ്യുന്നത് എളുപ്പമാക്കാൻ കൂടുതൽ സ്ഥിരതയുള്ള പ്രതികരണ ഫോർമാറ്റ് എങ്ങനെ നേടാം എന്നതുപോലുള്ള ചില കാര്യങ്ങൾ പരിഹരിക്കാം. കൂടാതെ, നമ്മുടെ ആപ്ലിക്കേഷനെ കൂടുതൽ സമ്പന്നമാക്കാൻ മറ്റു സ്രോതസ്സുകളിൽ നിന്നുള്ള ഡാറ്റയും ചേർക്കാം.

മുകളിൽ പറഞ്ഞ പ്രശ്നങ്ങൾ പരിഹരിക്കാനാണ് ഈ അധ്യായം ശ്രമിക്കുന്നത്.

## ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നവ:

- ഫംഗ്ഷൻ കോളിംഗ് എന്താണെന്നും അതിന്റെ ഉപയോഗസാധ്യതകൾ എന്താണെന്നും വിശദീകരിക്കുക.
- Azure OpenAI ഉപയോഗിച്ച് ഒരു ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കുക.
- ഒരു ഫംഗ്ഷൻ കോൾ ആപ്ലിക്കേഷനുമായി സംയോജിപ്പിക്കുന്ന വിധം.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിക്കുന്നതിന്റെ ഉദ്ദേശ്യം വിശദീകരിക്കുക.
- Azure OpenAI Service ഉപയോഗിച്ച് ഫംഗ്ഷൻ കോൾ സജ്ജീകരിക്കുക.
- നിങ്ങളുടെ ആപ്ലിക്കേഷന്റെ ഉപയോഗസാഹചര്യത്തിന് അനുയോജ്യമായ ഫലപ്രദമായ ഫംഗ്ഷൻ കോളുകൾ രൂപകൽപ്പന ചെയ്യുക.

## സാഹചര്യം: ഫംഗ്ഷനുകൾ ഉപയോഗിച്ച് നമ്മുടെ ചാറ്റ്ബോട്ട് മെച്ചപ്പെടുത്തൽ

ഈ പാഠത്തിൽ, സാങ്കേതിക കോഴ്‌സുകൾ കണ്ടെത്താൻ ചാറ്റ്ബോട്ട് ഉപയോഗിക്കാൻ ഉപയോക്താക്കളെ അനുവദിക്കുന്ന ഒരു സവിശേഷത നമ്മുടെ വിദ്യാഭ്യാസ സ്റ്റാർട്ടപ്പിനായി നിർമ്മിക്കാനാണ് ഉദ്ദേശിക്കുന്നത്. അവരുടെ നൈപുണ്യനില, നിലവിലെ ജോലി, താൽപ്പര്യമുള്ള സാങ്കേതികവിദ്യ എന്നിവയ്ക്ക് അനുയോജ്യമായ കോഴ്‌സുകൾ ഞങ്ങൾ ശുപാർശ ചെയ്യും.

ഈ സാഹചര്യം പൂർത്തിയാക്കാൻ, നാം ഇവ സംയോജിപ്പിച്ച് ഉപയോഗിക്കും:

- `Azure OpenAI` ഉപയോക്താവിനായി ഒരു ചാറ്റ് അനുഭവം സൃഷ്ടിക്കാൻ.
- `Microsoft Learn Catalog API` ഉപയോക്താവിന്റെ അഭ്യർത്ഥനയെ അടിസ്ഥാനമാക്കി കോഴ്‌സുകൾ കണ്ടെത്താൻ ഉപയോക്താക്കളെ സഹായിക്കാൻ.
- `Function Calling` ഉപയോക്താവിന്റെ ചോദ്യം എടുത്ത് API അഭ്യർത്ഥന നടത്താൻ അത് ഒരു ഫംഗ്ഷനിലേക്ക് അയയ്ക്കാൻ.

ആരംഭിക്കുന്നതിന്, ആദ്യം ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിക്കാൻ നാം ആഗ്രഹിക്കുന്നതെന്തുകൊണ്ടെന്ന് നോക്കാം:

## ഫംഗ്ഷൻ കോളിംഗ് എന്തിന്

ഫംഗ്ഷൻ കോളിംഗ് വരുന്നതിന് മുമ്പ്, LLM-ൽ നിന്നുള്ള പ്രതികരണങ്ങൾ ഘടനയില്ലാത്തതും സ്ഥിരതയില്ലാത്തതുമായിരുന്നു. പ്രതികരണത്തിലെ ഓരോ വ്യത്യാസവും കൈകാര്യം ചെയ്യാനാകുമെന്ന് ഉറപ്പാക്കാൻ ഡെവലപ്പർമാർ സങ്കീർണ്ണമായ പരിശോധനാ കോഡ് എഴുതേണ്ടിവന്നു. “സ്റ്റോക്ക്‌ഹോമിലെ ഇപ്പോഴത്തെ കാലാവസ്ഥ എന്താണ്?” പോലുള്ള ചോദ്യങ്ങൾക്ക് ഉപയോക്താക്കൾക്ക് ഉത്തരം ലഭിക്കുമായിരുന്നില്ല. കാരണം, മോഡലുകൾ പരിശീലനത്തിനായി ഉപയോഗിച്ച ഡാറ്റയുടെ കാലയളവിൽ മാത്രമായി പരിമിതപ്പെട്ടിരുന്നു.

താഴെപ്പറയുന്ന പരിമിതികൾ മറികടക്കാനുള്ള Azure OpenAI Service-ന്റെ സവിശേഷതയാണ് ഫംഗ്ഷൻ കോളിംഗ്:

- **സ്ഥിരതയുള്ള പ്രതികരണ ഫോർമാറ്റ്**. പ്രതികരണ ഫോർമാറ്റ് കൂടുതൽ നന്നായി നിയന്ത്രിക്കാനായാൽ, പ്രതികരണത്തെ പിന്നീട് മറ്റു സിസ്റ്റങ്ങളുമായി കൂടുതൽ എളുപ്പത്തിൽ സംയോജിപ്പിക്കാം.
- **ബാഹ്യ ഡാറ്റ**. ചാറ്റ് സാഹചര്യത്തിൽ ആപ്ലിക്കേഷന്റെ മറ്റ് സ്രോതസ്സുകളിൽ നിന്നുള്ള ഡാറ്റ ഉപയോഗിക്കാനുള്ള കഴിവ്.

## ഒരു സാഹചര്യം വഴി പ്രശ്നം വ്യക്തമാക്കൽ

> ഇത് ഉപയോഗിക്കാൻ ഞങ്ങൾ ശുപാർശ ചെയ്യുന്നു: [ഉൾപ്പെടുത്തിയിരിക്കുന്ന നോട്ട്ബുക്ക്](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) താഴെയുള്ള സാഹചര്യം പ്രവർത്തിപ്പിക്കണമെങ്കിൽ. ഫംഗ്ഷനുകൾ പരിഹരിക്കാൻ സഹായിക്കുന്ന ഒരു പ്രശ്നം വ്യക്തമാക്കാനാണ് ഞങ്ങൾ ശ്രമിക്കുന്നത്; അതിനാൽ നിങ്ങൾക്ക് കൂടെ വായിച്ചാൽ മതി.

പ്രതികരണ ഫോർമാറ്റിലെ പ്രശ്നം വ്യക്തമാക്കുന്ന ഉദാഹരണം നോക്കാം:

വിദ്യാർത്ഥികൾക്ക് അനുയോജ്യമായ കോഴ്‌സ് നിർദ്ദേശിക്കാനായി അവരുടെ ഡാറ്റയുടെ ഒരു ഡാറ്റാബേസ് സൃഷ്ടിക്കണമെന്ന് കരുതുക. ഡാറ്റയിൽ വളരെ സാമ്യമുള്ള രണ്ട് വിദ്യാർത്ഥി വിവരണങ്ങൾ താഴെ നൽകിയിരിക്കുന്നു.

1. നമ്മുടെ Azure OpenAI റിസോഴ്‌സുമായി ഒരു കണക്ഷൻ സൃഷ്ടിക്കുക:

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

   Azure OpenAI-യിലേക്കുള്ള കണക്ഷൻ ക്രമീകരിക്കുന്നതിനുള്ള കുറച്ച് Python കോഡ് താഴെ കൊടുക്കുന്നു. v1 endpoint ഉപയോഗിക്കുന്നതിനാൽ, നമുക്ക് സജ്ജീകരിക്കേണ്ടത് `api_key` ഉം `base_url` (ഇല്ല `api_version` ആവശ്യമാണ്).

1. വേരിയബിളുകൾ ഉപയോഗിച്ച് രണ്ട് വിദ്യാർത്ഥി വിവരണങ്ങൾ സൃഷ്ടിക്കൽ `student_1_description` ഉം `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   മുകളിലെ വിദ്യാർത്ഥി വിവരണങ്ങൾ ഡാറ്റ പാഴ്‌സ് ചെയ്യുന്നതിനായി ഒരു LLM-ലേക്ക് അയയ്ക്കണം. ഈ ഡാറ്റ പിന്നീട് നമ്മുടെ ആപ്ലിക്കേഷനിൽ ഉപയോഗിക്കാം; API-യിലേക്ക് അയയ്ക്കുകയോ ഡാറ്റാബേസിൽ സൂക്ഷിക്കുകയോ ചെയ്യാം.

1. താൽപ്പര്യമുള്ള വിവരങ്ങൾ ഏതൊക്കെയാണെന്ന് LLM-നോട് നിർദ്ദേശിക്കുന്ന, ഒരേപോലെയുള്ള രണ്ട് പ്രോംപ്റ്റുകൾ സൃഷ്ടിക്കാം:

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

   മുകളിലെ പ്രോംപ്റ്റുകൾ വിവരങ്ങൾ എക്‌സ്‌ട്രാക്റ്റ് ചെയ്ത് പ്രതികരണം JSON ഫോർമാറ്റിൽ നൽകാൻ LLM-നോട് നിർദ്ദേശിക്കുന്നു.

1. പ്രോംപ്റ്റുകളും Azure OpenAI-യിലേക്കുള്ള കണക്ഷനും സജ്ജീകരിച്ച ശേഷം, ഇപ്പോൾ ഉപയോഗിച്ച് പ്രോംപ്റ്റുകൾ LLM-ലേക്ക് അയയ്ക്കാം `client.responses.create`. പ്രോംപ്റ്റ് നാം സൂക്ഷിക്കുന്നത് `input` വേരിയബിളിലാണ്; റോൾ നൽകുന്നത് `user`എന്നതിനാണ്. ഒരു ഉപയോക്താവ് ചാറ്റ്ബോട്ടിൽ സന്ദേശം എഴുതുന്നതിനെ അനുകരിക്കാനാണിത്.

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

ഇപ്പോൾ രണ്ട് അഭ്യർത്ഥനകളും LLM-ലേക്ക് അയച്ച്, ലഭിക്കുന്ന പ്രതികരണം ഇങ്ങനെ കണ്ടെത്തി പരിശോധിക്കാം `openai_response1.output_text`.

1. അവസാനമായി, വിളിച്ച് പ്രതികരണത്തെ JSON ഫോർമാറ്റിലേക്ക് മാറ്റാം `json.loads`:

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

   പ്രോംപ്റ്റുകൾ ഒരുപോലെയും വിവരണങ്ങൾ സമാനവുമാണെങ്കിലും, `Grades` പ്രോപ്പർട്ടിയുടെ മൂല്യങ്ങൾ വ്യത്യസ്ത ഫോർമാറ്റിലാണ് നൽകിയിരിക്കുന്നത്; കാരണം ചിലപ്പോൾ നമുക്ക് ലഭിക്കുന്നത് `3.7` അല്ലെങ്കിൽ `3.7 GPA` എന്ന ഫോർമാറ്റുകളാണ്.

   എഴുതിയ പ്രോംപ്റ്റിലെ ഘടനയില്ലാത്ത ഡാറ്റ LLM സ്വീകരിച്ച് ഘടനയില്ലാത്ത ഡാറ്റയായി തന്നെ തിരികെ നൽകുന്നതിനാലാണ് ഈ ഫലം. ഈ ഡാറ്റ സൂക്ഷിക്കുമ്പോഴോ ഉപയോഗിക്കുമ്പോഴോ എന്താണ് പ്രതീക്ഷിക്കേണ്ടതെന്ന് അറിയാൻ നമുക്ക് ഘടനാപരമായ ഫോർമാറ്റ് വേണം

അപ്പോൾ ഫോർമാറ്റിംഗിലെ പ്രശ്നം എങ്ങനെ പരിഹരിക്കാം? ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിച്ച് ഘടനാപരമായ ഡാറ്റ തിരികെ ലഭിക്കുന്നുവെന്ന് ഉറപ്പാക്കാം. ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിക്കുമ്പോൾ, LLM യഥാർത്ഥത്തിൽ ഫംഗ്ഷനുകളൊന്നും വിളിക്കുകയോ പ്രവർത്തിപ്പിക്കുകയോ ചെയ്യുന്നില്ല. പകരം, അതിന്റെ പ്രതികരണങ്ങൾ പിന്തുടരാൻ LLM-നായി നാം ഒരു ഘടന സൃഷ്ടിക്കുന്നു. തുടർന്ന്, നമ്മുടെ ആപ്ലിക്കേഷനുകളിൽ ഏത് ഫംഗ്ഷൻ പ്രവർത്തിപ്പിക്കണമെന്ന് തീരുമാനിക്കാൻ ആ ഘടനാപരമായ പ്രതികരണങ്ങൾ ഉപയോഗിക്കുന്നു.

![ഫംഗ്ഷൻ പ്രവാഹം](../../../translated_images/ml/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

തുടർന്ന്, ഫംഗ്ഷനിൽ നിന്ന് ലഭിച്ചതു LLM-ലേക്ക് തിരികെ അയയ്ക്കാം. അപ്പോൾ ഉപയോക്താവിന്റെ ചോദ്യത്തിന് മറുപടി നൽകാൻ LLM സ്വാഭാവിക ഭാഷയിൽ പ്രതികരിക്കും.

## ഫംഗ്ഷൻ കോളുകളുടെ ഉപയോഗസാഹചര്യങ്ങൾ

ഫംഗ്ഷൻ കോളുകൾക്ക് നിങ്ങളുടെ ആപ്ലിക്കേഷൻ മെച്ചപ്പെടുത്താനാകുന്ന നിരവധി ഉപയോഗസാഹചര്യങ്ങളുണ്ട്, ഉദാഹരണത്തിന്:

- **ബാഹ്യ ഉപകരണങ്ങൾ വിളിക്കൽ**. ഉപയോക്താക്കളുടെ ചോദ്യങ്ങൾക്ക് മറുപടി നൽകുന്നതിൽ ചാറ്റ്ബോട്ടുകൾ മികച്ചതാണ്. ഫംഗ്ഷൻ കോളിംഗ് ഉപയോഗിച്ച്, ഉപയോക്താക്കളുടെ സന്ദേശങ്ങൾ ഉപയോഗിച്ച് ചാറ്റ്ബോട്ടുകൾക്ക് ചില ജോലികൾ പൂർത്തിയാക്കാനാകും. ഉദാഹരണത്തിന്, “ഈ വിഷയത്തിൽ എനിക്ക് കൂടുതൽ സഹായം വേണമെന്ന് എന്റെ അധ്യാപകന് ഇമെയിൽ അയയ്ക്കൂ” എന്ന് ഒരു വിദ്യാർത്ഥിക്ക് ചാറ്റ്ബോട്ടിനോട് ആവശ്യപ്പെടാം. ഇതിന് ഒരു ഫംഗ്ഷൻ കോൾ നടത്താം `send_email(to: string, body: string)`

- **API അല്ലെങ്കിൽ ഡാറ്റാബേസ് ക്വറികൾ സൃഷ്ടിക്കൽ**. സ്വാഭാവിക ഭാഷ ഉപയോഗിച്ച് ഉപയോക്താക്കൾക്ക് വിവരങ്ങൾ കണ്ടെത്താം; അത് ഫോർമാറ്റ് ചെയ്ത ക്വറിയായോ API അഭ്യർത്ഥനയായോ മാറ്റപ്പെടും. ഉദാഹരണത്തിന്, “അവസാനത്തെ അസൈൻമെന്റ് പൂർത്തിയാക്കിയ വിദ്യാർത്ഥികൾ ആരൊക്കെയാണ്?” എന്ന് ഒരു അധ്യാപകൻ ചോദിച്ചാൽ, പേരുള്ള ഒരു ഫംഗ്ഷൻ വിളിക്കാം `get_completed(student_name: string, assignment: int, current_status: string)`

- **ഘടനാപരമായ ഡാറ്റ സൃഷ്ടിക്കൽ**. ഉപയോക്താക്കൾക്ക് ടെക്സ്റ്റിന്റെയോ CSV-യുടെയോ ഒരു ഭാഗത്തിൽ നിന്ന് LLM ഉപയോഗിച്ച് പ്രധാനപ്പെട്ട വിവരങ്ങൾ എക്‌സ്‌ട്രാക്റ്റ് ചെയ്യാം. ഉദാഹരണത്തിന്, സമാധാന ഉടമ്പടികളെക്കുറിച്ചുള്ള ഒരു വിക്കിപീഡിയ ലേഖനത്തെ AI ഫ്ലാഷ്‌കാർഡുകളാക്കി മാറ്റാൻ ഒരു വിദ്യാർത്ഥിക്ക് കഴിയും. പേരുള്ള ഒരു ഫംഗ്ഷൻ ഉപയോഗിച്ച് ഇത് ചെയ്യാം `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## നിങ്ങളുടെ ആദ്യ ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കൽ

ഒരു ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കുന്ന പ്രക്രിയയിൽ 3 പ്രധാന ഘട്ടങ്ങളുണ്ട്:

1. **വിളിക്കുക** നിങ്ങളുടെ ഫംഗ്ഷനുകളുടെ പട്ടികയുള്ള Responses API (ടൂളുകൾ) കൂടാതെ ഒരു ഉപയോക്തൃ സന്ദേശവും.
2. **വായിക്കുക** ഒരു പ്രവർത്തനം നടത്താൻ മോഡലിന്റെ പ്രതികരണം; അതായത്, ഒരു ഫംഗ്ഷനോ API കോളോ പ്രവർത്തിപ്പിക്കുക.
3. **നടത്തുക** ഫംഗ്ഷനിൽ നിന്നുള്ള പ്രതികരണത്തോടെ Responses API-യിലേക്ക് മറ്റൊരു കോൾ; ആ വിവരങ്ങൾ ഉപയോഗിച്ച് ഉപയോക്താവിന് മറുപടി സൃഷ്ടിക്കാൻ.

![LLM പ്രവാഹം](../../../translated_images/ml/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ഘട്ടം 1 - സന്ദേശങ്ങൾ സൃഷ്ടിക്കൽ

ആദ്യ ഘട്ടം ഒരു ഉപയോക്തൃ സന്ദേശം സൃഷ്ടിക്കലാണ്. ടെക്സ്റ്റ് ഇൻപുട്ടിന്റെ മൂല്യം എടുത്ത് ഇത് ചലനാത്മകമായി നൽകാം, അല്ലെങ്കിൽ ഇവിടെ ഒരു മൂല്യം നൽകാം. Responses API ആദ്യമായി ഉപയോഗിക്കുന്നതാണെങ്കിൽ, നാം നിർവചിക്കേണ്ടത് `role` ഉം `content` സന്ദേശത്തിന്റെ

ഉം ആണ്. `role` ഇത് `system` (നിയമങ്ങൾ സൃഷ്ടിക്കൽ), `assistant` (മോഡലിനായുള്ള) അല്ലെങ്കിൽ `user` (അന്തിമ ഉപയോക്താവിന്റെ)ആകാം. ഫംഗ്ഷൻ കോളിംഗിനായി, ഇത് ഇങ്ങനെ നൽകും `user` അതോടൊപ്പം ഒരു മാതൃകാ ചോദ്യവും.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

വ്യത്യസ്ത റോളുകൾ നൽകുന്നതിലൂടെ, സിസ്റ്റമാണോ ഉപയോക്താവാണോ എന്തെങ്കിലും പറയുന്നതെന്ന് LLM-ന് വ്യക്തമാകും. ഇതുവഴി LLM-ന് തുടർന്നു വികസിപ്പിക്കാനാകുന്ന സംഭാഷണ ചരിത്രം നിർമ്മിക്കാം.

### ഘട്ടം 2 - ഫംഗ്ഷനുകൾ സൃഷ്ടിക്കൽ

അടുത്തതായി, ഒരു ഫംഗ്ഷനും അതിന്റെ പാരാമീറ്ററുകളും നിർവചിക്കും. ഇവിടെ നാം ഒരു ഫംഗ്ഷൻ മാത്രം ഉപയോഗിക്കും; അതിന്റെ പേര് `search_courses` എന്നാണ്; എന്നാൽ നിങ്ങൾക്ക് ഒന്നിലധികം ഫംഗ്ഷനുകൾ സൃഷ്ടിക്കാം.

> **പ്രധാനമാണ്** : ഫംഗ്ഷനുകൾ LLM-നുള്ള സിസ്റ്റം സന്ദേശത്തിൽ ഉൾപ്പെടുത്തും; നിങ്ങൾക്ക് ലഭ്യമായ ടോക്കണുകളുടെ എണ്ണത്തിലും അവ ഉൾപ്പെടും.

താഴെ, ഇനങ്ങളുടെ ഒരു അറേയായാണ് ഫംഗ്ഷനുകൾ സൃഷ്ടിക്കുന്നത്. ഓരോ ഇനവും ഫ്ലാറ്റ് Responses API ഫോർമാറ്റിലുള്ള ഒരു ടൂളാണ്; അതിൽ `type`, `name`, `description` കൂടാതെ `parameters`:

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

ഓരോ ഫംഗ്ഷൻ ഇൻസ്റ്റൻസും കൂടുതൽ വിശദമായി താഴെ വിവരിക്കാം:

- `name` വിളിക്കണമെന്ന് നാം ആഗ്രഹിക്കുന്ന ഫംഗ്ഷന്റെ പേര്.
- `description` ഫംഗ്ഷൻ എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്നതിന്റെ വിവരണം. ഇവിടെ വ്യക്തവും കൃത്യവുമായിരിക്കേണ്ടത് പ്രധാനമാണ്.
- `parameters` പ്രതികരണത്തിൽ മോഡൽ സൃഷ്ടിക്കണമെന്ന് നിങ്ങൾ ആഗ്രഹിക്കുന്ന മൂല്യങ്ങളുടെയും ഫോർമാറ്റിന്റെയും പട്ടിക. പാരാമീറ്ററുകളുടെ അറേയിൽ ഇനങ്ങളുണ്ട്; അവയ്ക്ക് താഴെ പറയുന്ന പ്രോപ്പർട്ടികളുണ്ട്:
  1.  `type` പ്രോപ്പർട്ടികളുടെ ഡാറ്റാ തരം ഇതിൽ സൂക്ഷിക്കും.
  1.  `properties` പ്രതികരണം നൽകുമ്പോൾ മോഡൽ ഉപയോഗിക്കുന്ന നിർദ്ദിഷ്ട മൂല്യങ്ങളുടെ പട്ടിക
      1. `name` ഫോർമാറ്റ് ചെയ്ത പ്രതികരണത്തിൽ മോഡൽ ഉപയോഗിക്കുന്ന പ്രോപ്പർട്ടിയുടെ പേരാണ് കീ; ഉദാഹരണത്തിന്, `product`.
      1. `type` ഈ പ്രോപ്പർട്ടിയുടെ ഡാറ്റാ തരം; ഉദാഹരണത്തിന്, `string`.
      1. `description` നിർദ്ദിഷ്ട പ്രോപ്പർട്ടിയുടെ വിവരണം.

ഓപ്ഷണലായ ഒരു പ്രോപ്പർട്ടിയും ഉണ്ട് `required` - ഫംഗ്ഷൻ കോൾ പൂർത്തിയാക്കാൻ ആവശ്യമായ പ്രോപ്പർട്ടി.

### ഘട്ടം 3 - ഫംഗ്ഷൻ കോൾ നടത്തൽ

ഒരു ഫംഗ്ഷൻ നിർവചിച്ച ശേഷം, Responses API-യിലേക്കുള്ള കോളിൽ അത് ഉൾപ്പെടുത്തണം. ഇത് ചെയ്യാൻ അഭ്യർത്ഥനയിൽ ചേർക്കുന്നത് `tools` ആണ്. ഈ സാഹചര്യത്തിൽ `tools=functions`.

സജ്ജീകരിക്കാനുള്ള മറ്റൊരു ഓപ്ഷനുമുണ്ട് `tool_choice` എന്നതായി `auto`. ഉപയോക്തൃ സന്ദേശത്തിന്റെ അടിസ്ഥാനത്തിൽ ഏത് ഫംഗ്ഷൻ വിളിക്കണമെന്ന് LLM തീരുമാനിക്കാൻ അനുവദിക്കും എന്നാണ് ഇതിനർത്ഥം; നാം തന്നെ അത് നിശ്ചയിക്കുന്നതിനുപകരം.

താഴെ, വിളിക്കുന്ന ചില കോഡ് നൽകിയിട്ടുണ്ട് `client.responses.create`. ഇവിടെ നാം സജ്ജീകരിക്കുന്നത് ശ്രദ്ധിക്കുക `tools=functions` ഉം `tool_choice="auto"` ഉം ആണ്; അതുവഴി നൽകിയിരിക്കുന്ന ഫംഗ്ഷനുകൾ എപ്പോൾ വിളിക്കണമെന്ന് LLM-ന് തീരുമാനിക്കാനാകും:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ഇപ്പോൾ തിരികെ ലഭിക്കുന്ന പ്രതികരണത്തിൽ ഒരു `function_call` ഇനം ഉൾപ്പെടുന്നു `response.output` അത് ഇങ്ങനെയാണ്:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ഫംഗ്ഷൻ എങ്ങനെ `search_courses` വിളിക്കപ്പെട്ടുവെന്നും ഏത് ആർഗ്യുമെന്റുകളോടെയാണെന്നും ഇവിടെ കാണാം; അവ `arguments` JSON പ്രതികരണത്തിലെ പ്രോപ്പർട്ടിയിൽ പട്ടികപ്പെടുത്തിയിരിക്കുന്നു.

പ്രവർത്തനം ആർഗ്യുമെന്റുകൾക്ക് അനുയോജ്യമായ ഡാറ്റ കണ്ടെത്തിയെന്നാണ് LLM-ന്റെ നിഗമനം; അത് നൽകിയിരിക്കുന്ന മൂല്യത്തിൽ നിന്ന് വിവരങ്ങൾ എക്‌സ്‌ട്രാക്റ്റ് ചെയ്യുകയായിരുന്നു `input` Responses API കോളിലെ പാരാമീറ്റർ. അതിന്റെ `messages` മൂല്യം വീണ്ടും താഴെ കൊടുക്കുന്നു:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

നിങ്ങൾക്ക് കാണാനാകുന്നതുപോലെ, `student`, `Azure` ഉം `beginner` ഉം ഇതിൽ നിന്ന് എക്‌സ്‌ട്രാക്റ്റ് ചെയ്തു `messages` ഫംഗ്ഷനിലേക്കുള്ള ഇൻപുട്ടായി സജ്ജീകരിച്ചു. ഈ രീതിയിൽ ഫംഗ്ഷനുകൾ ഉപയോഗിക്കുന്നത് പ്രോംപ്റ്റിൽ നിന്ന് വിവരങ്ങൾ എക്‌സ്‌ട്രാക്റ്റ് ചെയ്യുന്നതിനൊപ്പം, LLM-ന് ഘടനയും വീണ്ടും ഉപയോഗിക്കാവുന്ന പ്രവർത്തനക്ഷമതയും നൽകാനുള്ള മികച്ച മാർഗമാണ്.

അടുത്തതായി, നമ്മുടെ ആപ്പിൽ ഇത് എങ്ങനെ ഉപയോഗിക്കാമെന്ന് നോക്കണം.

## ഒരു ആപ്ലിക്കേഷനിലേക്ക് ഫംഗ്ഷൻ കോളുകൾ സംയോജിപ്പിക്കൽ

LLM-ൽ നിന്നുള്ള ഫോർമാറ്റ് ചെയ്ത പ്രതികരണം പരിശോധിച്ച ശേഷം, ഇപ്പോൾ ഇത് ഒരു ആപ്ലിക്കേഷനിലേക്ക് സംയോജിപ്പിക്കാം.

### പ്രവാഹം നിയന്ത്രിക്കൽ

ഇത് നമ്മുടെ ആപ്ലിക്കേഷനിലേക്ക് സംയോജിപ്പിക്കാൻ, താഴെപ്പറയുന്ന ഘട്ടങ്ങൾ സ്വീകരിക്കാം:

1. ആദ്യം, OpenAI സേവനങ്ങളിലേക്ക് കോൾ നടത്തി പ്രതികരണത്തിൽ നിന്ന് ഫംഗ്ഷൻ കോൾ ഇനങ്ങൾ എക്‌സ്‌ട്രാക്റ്റ് ചെയ്യാം `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ഇനി, കോഴ്‌സുകളുടെ പട്ടിക ലഭിക്കാൻ Microsoft Learn API-യെ വിളിക്കുന്ന ഫംഗ്ഷൻ നിർവചിക്കാം:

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

   നാം ഇപ്പോൾ യഥാർത്ഥ Python ഫംഗ്ഷൻ സൃഷ്ടിച്ച്, അത് `functions` വേരിയബിളിൽ അവതരിപ്പിച്ച ഫംഗ്ഷൻ പേരുകളുമായി ബന്ധിപ്പിക്കുന്നത് ശ്രദ്ധിക്കുക. ആവശ്യമായ ഡാറ്റ ലഭിക്കാൻ യഥാർത്ഥ ബാഹ്യ API കോളുകളും നടത്തുന്നുണ്ട്. ഈ സാഹചര്യത്തിൽ, പരിശീലന മൊഡ്യൂളുകൾ തിരയാൻ Microsoft Learn API ഉപയോഗിക്കുന്നു.

ശരി, നാം സൃഷ്ടിച്ചു `functions` വേരിയബിളുകളും അതിനനുസരിച്ചുള്ള ഒരു Python ഫംഗ്ഷനും. നമ്മുടെ Python ഫംഗ്ഷൻ വിളിക്കപ്പെടുന്നതിന് ഇവ രണ്ടും തമ്മിലുള്ള ബന്ധം LLM-നോട് എങ്ങനെ വ്യക്തമാക്കാം?

1. ഒരു Python ഫംഗ്ഷൻ വിളിക്കേണ്ടതുണ്ടോ എന്ന് അറിയാൻ, LLM പ്രതികരണം പരിശോധിച്ച് അതിൽ `function_call` ഇനം ഉൾപ്പെട്ടിട്ടുണ്ടോയെന്ന് നോക്കി, സൂചിപ്പിച്ച ഫംഗ്ഷൻ വിളിക്കണം. താഴെ പറയുന്ന പരിശോധന എങ്ങനെ നടത്താമെന്ന് നോക്കാം:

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

   ഈ മൂന്ന് വരികൾ ഫംഗ്ഷന്റെ പേരും ആർഗ്യുമെന്റുകളും എക്‌സ്‌ട്രാക്റ്റ് ചെയ്ത് കോൾ നടത്താൻ സഹായിക്കുന്നു:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   നമ്മുടെ കോഡ് പ്രവർത്തിപ്പിച്ചപ്പോൾ ലഭിച്ച ഔട്ട്‌പുട്ട് താഴെ കൊടുക്കുന്നു:

   **ഔട്ട്‌പുട്ട്**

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

1. ഇപ്പോൾ പുതുക്കിയ സന്ദേശം അയയ്ക്കാം, `messages` API-യിൽ നിന്നുള്ള JSON ഫോർമാറ്റിലുള്ള പ്രതികരണത്തിന് പകരം സ്വാഭാവിക ഭാഷയിലുള്ള പ്രതികരണം ലഭിക്കാൻ LLM-ലേക്ക്.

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

   **ഔട്ട്‌പുട്ട്**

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

Azure OpenAI Function Calling-നെക്കുറിച്ചുള്ള നിങ്ങളുടെ പഠനം തുടരാൻ, നിങ്ങൾക്ക് ഇവ നിർമ്മിക്കാം:

- പഠിതാക്കൾക്ക് കൂടുതൽ കോഴ്‌സുകൾ കണ്ടെത്താൻ സഹായിക്കുന്ന ഫംഗ്ഷന്റെ കൂടുതൽ പാരാമീറ്ററുകൾ.
- പഠിതാവിന്റെ മാതൃഭാഷ പോലുള്ള കൂടുതൽ വിവരങ്ങൾ സ്വീകരിക്കുന്ന മറ്റൊരു ഫംഗ്ഷൻ കോൾ സൃഷ്ടിക്കുക
- ഫംഗ്ഷൻ കോളും/അല്ലെങ്കിൽ API കോളും അനുയോജ്യമായ കോഴ്‌സുകളൊന്നും നൽകുന്നില്ലെങ്കിൽ പിശക് കൈകാര്യം ചെയ്യൽ സൃഷ്ടിക്കുക

സൂചന: ഈ ഡാറ്റ എവിടെയും എങ്ങനെയും ലഭ്യമാണെന്ന് കാണാൻ [Learn API റഫറൻസ് ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) പേജ് പിന്തുടരുക.

## മികച്ച പ്രവർത്തനം! യാത്ര തുടരുക

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, ഞങ്ങളുടെ [ജനറേറ്റീവ് AI പഠന ശേഖരം](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) പരിശോധിച്ച് നിങ്ങളുടെ ജനറേറ്റീവ് AI അറിവ് കൂടുതൽ മെച്ചപ്പെടുത്തുന്നത് തുടരുക!

പാഠം 12-ലേക്ക് പോകൂ; അവിടെ നാം [AI ആപ്ലിക്കേഷനുകൾക്കായുള്ള UX രൂപകൽപ്പന ചെയ്യുന്നതെങ്ങനെ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->