# ការរួមបញ្ចូលការហៅអនុគមន៍

[![ការរួមបញ្ចូលការហៅអនុគមន៍](../../../translated_images/km/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

នៅក្នុងមេរៀនមុនៗ អ្នកបានរៀនបានច្រើនគួរសមហើយ។ ទោះជាយ៉ាងណា យើងអាចកែលម្អបន្ថែមទៀតបាន។ ចំណុចខ្លះដែលយើងអាចដោះស្រាយបាន គឺរបៀបធ្វើឱ្យទម្រង់ចម្លើយមានភាពស៊ីសង្វាក់គ្នាកាន់តែប្រសើរ ដើម្បីងាយស្រួលប្រើចម្លើយបន្តនៅជំហានបន្ទាប់។ ម្យ៉ាងទៀត យើងប្រហែលជាចង់បន្ថែមទិន្នន័យពីប្រភពផ្សេងទៀត ដើម្បីពង្រឹងកម្មវិធីរបស់យើង។

បញ្ហាដែលបានរៀបរាប់ខាងលើ គឺជាអ្វីដែលជំពូកនេះមានបំណងដោះស្រាយ។

## សេចក្តីផ្តើម

មេរៀននេះនឹងគ្របដណ្តប់លើ៖

- ពន្យល់ថាការហៅអនុគមន៍ជាអ្វី និងករណីប្រើប្រាស់របស់វា។
- បង្កើតការហៅអនុគមន៍ដោយប្រើ Azure OpenAI។
- របៀបបញ្ចូលការហៅអនុគមន៍ទៅក្នុងកម្មវិធី។

## គោលដៅនៃការសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ពន្យល់ពីគោលបំណងនៃការប្រើការហៅអនុគមន៍។
- រៀបចំការហៅអនុគមន៍ដោយប្រើ Azure OpenAI Service។
- រៀបចំការហៅអនុគមន៍ប្រកបដោយប្រសិទ្ធភាព សម្រាប់ករណីប្រើប្រាស់ក្នុងកម្មវិធីរបស់អ្នក។

## សេណារីយ៉ូ៖ កែលម្អ chatbot របស់យើងដោយប្រើអនុគមន៍

នៅក្នុងមេរៀននេះ យើងចង់បង្កើតមុខងារមួយសម្រាប់ក្រុមហ៊ុនអប់រំចាប់ផ្តើមអាជីវកម្មរបស់យើង ដែលអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់ប្រើ chatbot ដើម្បីស្វែងរកវគ្គសិក្សាបច្ចេកទេស។ យើងនឹងណែនាំវគ្គសិក្សាដែលសមស្របនឹងកម្រិតជំនាញ តួនាទីបច្ចុប្បន្ន និងបច្ចេកវិទ្យាដែលពួកគេចាប់អារម្មណ៍។

ដើម្បីបំពេញសេណារីយ៉ូនេះ យើងនឹងប្រើការរួមបញ្ចូលគ្នានៃ៖

- `Azure OpenAI` ដើម្បីបង្កើតបទពិសោធន៍ជជែកសម្រាប់អ្នកប្រើប្រាស់។
- `Microsoft Learn Catalog API` ដើម្បីជួយអ្នកប្រើប្រាស់ស្វែងរកវគ្គសិក្សាដោយផ្អែកលើសំណើរបស់ពួកគេ។
- `Function Calling` ដើម្បីយកសំណួររបស់អ្នកប្រើប្រាស់ ហើយផ្ញើវាទៅកាន់អនុគមន៍ ដើម្បីធ្វើសំណើ API។

ដើម្បីចាប់ផ្តើម សូមមើលថាហេតុអ្វីបានជាយើងចង់ប្រើការហៅអនុគមន៍តាំងពីដំបូង៖

## មូលហេតុដែលត្រូវប្រើការហៅអនុគមន៍

មុនពេលមានការហៅអនុគមន៍ ចម្លើយពី LLM មិនមានរចនាសម្ព័ន្ធ និងមិនស៊ីសង្វាក់គ្នាទេ។ អ្នកអភិវឌ្ឍន៍ត្រូវសរសេរកូដផ្ទៀងផ្ទាត់ដ៏ស្មុគស្មាញ ដើម្បីធានាថាអាចគ្រប់គ្រងចម្លើយគ្រប់ទម្រង់បាន។ អ្នកប្រើប្រាស់មិនអាចទទួលបានចម្លើយដូចជា តើអាកាសធាតុនៅ Stockholm ឥឡូវនេះយ៉ាងដូចម្តេច? បានទេ។ នេះដោយសារតែម៉ូដែលត្រូវបានកំណត់ត្រឹមទិន្នន័យដែលមាននៅពេលបណ្តុះបណ្តាលប៉ុណ្ណោះ។

Function Calling គឺជាមុខងាររបស់ Azure OpenAI Service ដែលដោះស្រាយដែនកំណត់ដូចខាងក្រោម៖

- **ទម្រង់ចម្លើយស៊ីសង្វាក់គ្នា**. ប្រសិនបើយើងអាចគ្រប់គ្រងទម្រង់ចម្លើយបានកាន់តែប្រសើរ នោះយើងអាចបញ្ចូលចម្លើយទៅក្នុងប្រព័ន្ធផ្សេងទៀតនៅជំហានបន្ទាប់បានកាន់តែងាយស្រួល។
- **ទិន្នន័យខាងក្រៅ**. សមត្ថភាពប្រើទិន្នន័យពីប្រភពផ្សេងទៀតក្នុងកម្មវិធី នៅក្នុងបរិបទនៃការជជែក។

## បង្ហាញបញ្ហាតាមរយៈសេណារីយ៉ូមួយ

> យើងណែនាំឱ្យអ្នកប្រើ [notebook ដែលបានរួមបញ្ចូល](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ប្រសិនបើអ្នកចង់ដំណើរការសេណារីយ៉ូខាងក្រោម។ អ្នកក៏អាចអានតាមប៉ុណ្ណោះបានដែរ ខណៈដែលយើងព្យាយាមបង្ហាញបញ្ហាមួយដែលអនុគមន៍អាចជួយដោះស្រាយបាន។

សូមមើលឧទាហរណ៍ដែលបង្ហាញពីបញ្ហាទម្រង់ចម្លើយ៖

ឧបមាថាយើងចង់បង្កើតមូលដ្ឋានទិន្នន័យព័ត៌មានសិស្ស ដើម្បីណែនាំវគ្គសិក្សាដែលសមស្របដល់ពួកគេ។ ខាងក្រោមនេះ យើងមានការពិពណ៌នាសិស្សពីរនាក់ដែលមានទិន្នន័យស្រដៀងគ្នាខ្លាំង។

1. បង្កើតការតភ្ជាប់ទៅកាន់ធនធាន Azure OpenAI របស់យើង៖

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

   ខាងក្រោមនេះជាកូដ Python សម្រាប់កំណត់រចនាសម្ព័ន្ធការតភ្ជាប់របស់យើងទៅកាន់ Azure OpenAI។ ដោយសារយើងប្រើ endpoint v1 យើងត្រូវកំណត់តែ `api_key` និង `base_url` (មិន `api_version` ត្រូវការទេ).

1. បង្កើតការពិពណ៌នាសិស្សពីរនាក់ដោយប្រើអថេរ `student_1_description` និង `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   យើងចង់ផ្ញើការពិពណ៌នាសិស្សខាងលើទៅកាន់ LLM ដើម្បីញែកទិន្នន័យ។ ទិន្នន័យនេះអាចប្រើក្នុងកម្មវិធីរបស់យើងនៅពេលក្រោយ ហើយផ្ញើទៅ API ឬរក្សាទុកក្នុងមូលដ្ឋានទិន្នន័យបាន។

1. ចូរបង្កើត prompt ពីរដែលដូចគ្នា ដោយណែនាំ LLM អំពីព័ត៌មានដែលយើងចាប់អារម្មណ៍៖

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

   prompt ខាងលើណែនាំ LLM ឱ្យស្រង់ព័ត៌មាន និងបញ្ជូនចម្លើយត្រឡប់ជាទម្រង់ JSON។

1. បន្ទាប់ពីរៀបចំ prompt និងការតភ្ជាប់ទៅកាន់ Azure OpenAI រួច ឥឡូវយើងនឹងផ្ញើ prompt ទៅ LLM ដោយប្រើ `client.responses.create`។ យើងរក្សាទុក prompt នៅក្នុងអថេរ `input` ហើយកំណត់តួនាទីជា `user`។ នេះធ្វើត្រាប់តាមសារដែលអ្នកប្រើប្រាស់សរសេរទៅកាន់ chatbot។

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

ឥឡូវនេះយើងអាចផ្ញើសំណើទាំងពីរទៅ LLM ហើយពិនិត្យមើលចម្លើយដែលទទួលបាន ដោយស្វែងរកវាដូចតទៅនេះ `openai_response1.output_text`.

1. ចុងក្រោយ យើងអាចបម្លែងចម្លើយទៅជាទម្រង់ JSON ដោយហៅ `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   ចម្លើយទី 1៖

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   ចម្លើយទី 2៖

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   ទោះបីជា prompt ដូចគ្នា ហើយការពិពណ៌នាក៏ស្រដៀងគ្នាក៏ដោយ យើងឃើញថាតម្លៃរបស់លក្ខណៈសម្បត្តិ `Grades` មានទម្រង់ខុសៗគ្នា ព្រោះពេលខ្លះយើងអាចទទួលបានទម្រង់ `3.7` ឬ `3.7 GPA` ជាឧទាហរណ៍។

   លទ្ធផលនេះកើតឡើងដោយសារ LLM ទទួលយកទិន្នន័យដែលគ្មានរចនាសម្ព័ន្ធក្នុងទម្រង់ជា prompt ដែលសរសេរ ហើយក៏បញ្ជូនទិន្នន័យដែលគ្មានរចនាសម្ព័ន្ធត្រឡប់មកវិញដែរ។ យើងត្រូវការទម្រង់មានរចនាសម្ព័ន្ធ ដើម្បីដឹងថាត្រូវរំពឹងអ្វី នៅពេលរក្សាទុក ឬប្រើទិន្នន័យនេះ

ដូច្នេះ តើយើងដោះស្រាយបញ្ហាទម្រង់នេះដោយរបៀបណា? តាមរយៈការប្រើការហៅអនុគមន៍ យើងអាចធានាថាទទួលបានទិន្នន័យមានរចនាសម្ព័ន្ធត្រឡប់មកវិញ។ នៅពេលប្រើការហៅអនុគមន៍ LLM មិនបានហៅ ឬដំណើរការអនុគមន៍ណាមួយពិតប្រាកដទេ។ ផ្ទុយទៅវិញ យើងបង្កើតរចនាសម្ព័ន្ធមួយឱ្យ LLM អនុវត្តតាមសម្រាប់ចម្លើយរបស់វា។ បន្ទាប់មក យើងប្រើចម្លើយដែលមានរចនាសម្ព័ន្ធទាំងនេះ ដើម្បីដឹងថាត្រូវដំណើរការអនុគមន៍ណាក្នុងកម្មវិធីរបស់យើង។

![លំហូរអនុគមន៍](../../../translated_images/km/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

បន្ទាប់មក យើងអាចយកអ្វីដែលអនុគមន៍បញ្ជូនត្រឡប់មកវិញ ហើយផ្ញើវាទៅ LLM។ បន្ទាប់មក LLM នឹងឆ្លើយតបជាភាសាធម្មជាតិ ដើម្បីឆ្លើយសំណួររបស់អ្នកប្រើប្រាស់។

## ករណីប្រើប្រាស់ការហៅអនុគមន៍

មានករណីប្រើប្រាស់ផ្សេងៗជាច្រើន ដែលការហៅអនុគមន៍អាចកែលម្អកម្មវិធីរបស់អ្នក ដូចជា៖

- **ហៅឧបករណ៍ខាងក្រៅ**. Chatbot ពូកែក្នុងការផ្តល់ចម្លើយចំពោះសំណួររបស់អ្នកប្រើប្រាស់។ តាមរយៈការប្រើការហៅអនុគមន៍ chatbot អាចប្រើសារពីអ្នកប្រើប្រាស់ ដើម្បីបំពេញកិច្ចការជាក់លាក់។ ឧទាហរណ៍ សិស្សអាចស្នើទៅ chatbot ថា ផ្ញើអ៊ីមែលទៅគ្រូបង្រៀនរបស់ខ្ញុំ ដោយប្រាប់ថាខ្ញុំត្រូវការជំនួយបន្ថែមលើមុខវិជ្ជានេះ។ វាអាចធ្វើការហៅអនុគមន៍ទៅកាន់ `send_email(to: string, body: string)`

- **បង្កើតសំណួរ API ឬមូលដ្ឋានទិន្នន័យ**. អ្នកប្រើប្រាស់អាចស្វែងរកព័ត៌មានដោយប្រើភាសាធម្មជាតិ ដែលត្រូវបានបម្លែងទៅជាសំណួរ ឬសំណើ API ដែលមានទម្រង់។ ឧទាហរណ៍ គ្រូបង្រៀនអាចសួរថា តើសិស្សណាខ្លះបានបញ្ចប់កិច្ចការចុងក្រោយ? ហើយសំណួរនេះអាចហៅអនុគមន៍ឈ្មោះ `get_completed(student_name: string, assignment: int, current_status: string)`

- **បង្កើតទិន្នន័យមានរចនាសម្ព័ន្ធ**. អ្នកប្រើប្រាស់អាចយកប្លុកអត្ថបទ ឬ CSV ហើយប្រើ LLM ដើម្បីស្រង់ព័ត៌មានសំខាន់ៗពីវា។ ឧទាហរណ៍ សិស្សអាចបម្លែងអត្ថបទ Wikipedia អំពីកិច្ចព្រមព្រៀងសន្តិភាព ដើម្បីបង្កើតកាតសំណួរ AI។ អាចធ្វើដូច្នេះបានដោយប្រើអនុគមន៍ឈ្មោះ `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## បង្កើតការហៅអនុគមន៍ដំបូងរបស់អ្នក

ដំណើរការបង្កើតការហៅអនុគមន៍មាន 3 ជំហានសំខាន់ៗ៖

1. **ហៅ** Responses API ដោយផ្តល់បញ្ជីអនុគមន៍របស់អ្នក (ឧបករណ៍) និងសាររបស់អ្នកប្រើប្រាស់។
2. **អាន** ចម្លើយរបស់ម៉ូដែល ដើម្បីអនុវត្តសកម្មភាព ដូចជា ដំណើរការអនុគមន៍ ឬការហៅ API។
3. **ធ្វើ** ការហៅ Responses API ម្តងទៀត ដោយផ្តល់ចម្លើយពីអនុគមន៍របស់អ្នក ដើម្បីប្រើព័ត៌មាននោះបង្កើតចម្លើយជូនអ្នកប្រើប្រាស់។

![លំហូរ LLM](../../../translated_images/km/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ជំហានទី 1 - បង្កើតសារ

ជំហានដំបូងគឺបង្កើតសាររបស់អ្នកប្រើប្រាស់។ អ្នកអាចកំណត់សារនេះដោយថាមវន្ត ដោយយកតម្លៃពីប្រអប់បញ្ចូលអត្ថបទ ឬកំណត់តម្លៃនៅទីនេះក៏បាន។ ប្រសិនបើនេះជាលើកដំបូងដែលអ្នកធ្វើការជាមួយ Responses API យើងត្រូវកំណត់ `role` និង `content` នៃសារ។

តួនាទី `role` អាចជា `system` (កំណត់ច្បាប់), `assistant` (សម្រាប់ម៉ូដែល) ឬ `user` (អ្នកប្រើប្រាស់ចុងក្រោយ)។ សម្រាប់ការហៅអនុគមន៍ យើងនឹងកំណត់វាជា `user` និងសំណួរឧទាហរណ៍មួយ។

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ការកំណត់តួនាទីផ្សេងៗគ្នា ធ្វើឱ្យ LLM ដឹងច្បាស់ថាតើប្រព័ន្ធកំពុងនិយាយ ឬអ្នកប្រើប្រាស់កំពុងនិយាយ។ វាជួយបង្កើតប្រវត្តិសន្ទនា ដែល LLM អាចយកទៅបន្តបាន។

### ជំហានទី 2 - បង្កើតអនុគមន៍

បន្ទាប់មក យើងនឹងកំណត់អនុគមន៍មួយ និងប៉ារ៉ាម៉ែត្ររបស់អនុគមន៍នោះ។ នៅទីនេះយើងនឹងប្រើអនុគមន៍តែមួយឈ្មោះ `search_courses` ប៉ុន្តែអ្នកអាចបង្កើតអនុគមន៍ច្រើនបាន។

> **សំខាន់** : អនុគមន៍ត្រូវបានបញ្ចូលក្នុងសារប្រព័ន្ធទៅកាន់ LLM ហើយនឹងត្រូវរាប់បញ្ចូលក្នុងចំនួន token ដែលអាចប្រើបាន។

ខាងក្រោមនេះ យើងបង្កើតអនុគមន៍ជាអារេនៃធាតុ។ ធាតុនីមួយៗគឺជាឧបករណ៍មួយក្នុងទម្រង់ Responses API រាបស្មើ ដែលមានលក្ខណៈសម្បត្តិ `type`, `name`, `description` និង `parameters`:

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

សូមពិពណ៌នាអំពីធាតុអនុគមន៍នីមួយៗឱ្យលម្អិតជាងនេះនៅខាងក្រោម៖

- `name` - ឈ្មោះអនុគមន៍ដែលយើងចង់ឱ្យហៅ។
- `description` - នេះជាការពិពណ៌នាអំពីរបៀបដំណើរការរបស់អនុគមន៍។ នៅទីនេះ វាសំខាន់ណាស់ដែលត្រូវបញ្ជាក់ឱ្យច្បាស់ និងជាក់លាក់។
- `parameters` - បញ្ជីតម្លៃ និងទម្រង់ដែលអ្នកចង់ឱ្យម៉ូដែលបង្កើតនៅក្នុងចម្លើយរបស់វា។ អារេ parameters មានធាតុដែលមានលក្ខណៈសម្បត្តិដូចខាងក្រោម៖
  1.  `type` - ប្រភេទទិន្នន័យដែលលក្ខណៈសម្បត្តិនឹងត្រូវរក្សាទុកជា។
  1.  `properties` - បញ្ជីតម្លៃជាក់លាក់ដែលម៉ូដែលនឹងប្រើសម្រាប់ចម្លើយរបស់វា
      1. `name` - គន្លឹះនេះគឺជាឈ្មោះលក្ខណៈសម្បត្តិដែលម៉ូដែលនឹងប្រើក្នុងចម្លើយដែលមានទម្រង់របស់វា ឧទាហរណ៍ `product`.
      1. `type` - ប្រភេទទិន្នន័យរបស់លក្ខណៈសម្បត្តិនេះ ឧទាហរណ៍ `string`.
      1. `description` - ការពិពណ៌នាអំពីលក្ខណៈសម្បត្តិជាក់លាក់។

ក៏មានលក្ខណៈសម្បត្តិជាជម្រើសមួយទៀតផងដែរ `required` - លក្ខណៈសម្បត្តិ required សម្រាប់បញ្ចប់ការហៅអនុគមន៍។

### ជំហានទី 3 - ធ្វើការហៅអនុគមន៍

បន្ទាប់ពីកំណត់អនុគមន៍រួច ឥឡូវយើងត្រូវបញ្ចូលវាទៅក្នុងការហៅទៅកាន់ Responses API។ យើងធ្វើដូច្នេះដោយបន្ថែម `tools` ទៅក្នុងសំណើ។ ក្នុងករណីនេះ `tools=functions`.

ក៏មានជម្រើសកំណត់ `tool_choice` ជា `auto`ផងដែរ។ នេះមានន័យថា យើងនឹងអនុញ្ញាតឱ្យ LLM សម្រេចថាត្រូវហៅអនុគមន៍ណា ដោយផ្អែកលើសាររបស់អ្នកប្រើប្រាស់ ជំនួសឱ្យការកំណត់ដោយខ្លួនយើង។

ខាងក្រោមនេះជាកូដដែលយើងហៅ `client.responses.create`។ សូមកត់សម្គាល់ពីរបៀបដែលយើងកំណត់ `tools=functions` និង `tool_choice="auto"` ដូច្នេះទើប LLM អាចជ្រើសរើសពេលហៅអនុគមន៍ដែលយើងផ្តល់ឱ្យវា៖

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ឥឡូវនេះ ចម្លើយដែលត្រឡប់មកវិញមានធាតុ `function_call` នៅក្នុង `response.output` ដែលមានទម្រង់ដូចខាងក្រោម៖

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

នៅទីនេះយើងអាចមើលឃើញថា អនុគមន៍ `search_courses` ត្រូវបានហៅ ហើយមានអាគុយម៉ង់អ្វីខ្លះ ដូចដែលបានរាយក្នុងលក្ខណៈសម្បត្តិ `arguments` នៅក្នុងចម្លើយ JSON។

សេចក្តីសន្និដ្ឋានគឺ LLM អាចស្វែងរកទិន្នន័យដែលត្រូវនឹងអាគុយម៉ង់របស់អនុគមន៍ ដោយស្រង់វាចេញពីតម្លៃដែលបានផ្តល់ទៅប៉ារ៉ាម៉ែត្រ `input` នៅក្នុងការហៅ Responses API។ ខាងក្រោមនេះជាការរំលឹកអំពីតម្លៃ `messages` ៖

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ដូចដែលអ្នកឃើញ `student`, `Azure` និង `beginner` ត្រូវបានស្រង់ចេញពី `messages` ហើយកំណត់ជាធាតុបញ្ចូលទៅកាន់អនុគមន៍។ ការប្រើអនុគមន៍តាមរបៀបនេះ គឺជាវិធីដ៏ល្អក្នុងការស្រង់ព័ត៌មានពី prompt ព្រមទាំងផ្តល់រចនាសម្ព័ន្ធដល់ LLM និងមានមុខងារដែលអាចប្រើឡើងវិញបាន។

បន្ទាប់មក យើងត្រូវមើលថាតើយើងអាចប្រើវាក្នុងកម្មវិធីរបស់យើងដោយរបៀបណា។

## បញ្ចូលការហៅអនុគមន៍ទៅក្នុងកម្មវិធី

បន្ទាប់ពីបានសាកល្បងចម្លើយដែលមានទម្រង់ពី LLM រួច ឥឡូវយើងអាចបញ្ចូលវាទៅក្នុងកម្មវិធីបាន។

### គ្រប់គ្រងលំហូរ

ដើម្បីបញ្ចូលវាទៅក្នុងកម្មវិធីរបស់យើង សូមអនុវត្តជំហានខាងក្រោម៖

1. ជាដំបូង សូមហៅទៅកាន់សេវាកម្ម OpenAI ហើយស្រង់ធាតុការហៅអនុគមន៍ចេញពីចម្លើយ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ឥឡូវយើងនឹងកំណត់អនុគមន៍ដែលនឹងហៅ Microsoft Learn API ដើម្បីទទួលបានបញ្ជីវគ្គសិក្សា៖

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

   សូមកត់សម្គាល់ថា ឥឡូវយើងបង្កើតអនុគមន៍ Python ពិតប្រាកដមួយ ដែលផ្គូផ្គងនឹងឈ្មោះអនុគមន៍ដែលបានណែនាំនៅក្នុង `functions` អថេរ។ យើងក៏កំពុងធ្វើការហៅ API ខាងក្រៅពិតប្រាកដ ដើម្បីទាញយកទិន្នន័យដែលយើងត្រូវការ។ ក្នុងករណីនេះ យើងប្រើ Microsoft Learn API ដើម្បីស្វែងរកម៉ូឌុលបណ្តុះបណ្តាល។

ល្អហើយ យើងបានបង្កើតអថេរ `functions` និងអនុគមន៍ Python ដែលត្រូវគ្នា។ តើយើងប្រាប់ LLM ឱ្យផ្គូផ្គងអ្វីទាំងពីរនេះជាមួយគ្នា ដើម្បីឱ្យអនុគមន៍ Python របស់យើងត្រូវបានហៅដោយរបៀបណា?

1. ដើម្បីពិនិត្យមើលថាតើយើងត្រូវហៅអនុគមន៍ Python ឬអត់ យើងត្រូវពិនិត្យចម្លើយរបស់ LLM ហើយមើលថាតើមានធាតុ `function_call` នៅក្នុងនោះឬទេ ហើយហៅអនុគមន៍ដែលបានចង្អុលបង្ហាញ។ ខាងក្រោមនេះជារបៀបធ្វើការត្រួតពិនិត្យដែលបានរៀបរាប់៖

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

   បន្ទាត់ទាំងបីនេះធានាថាយើងស្រង់ឈ្មោះអនុគមន៍ និងអាគុយម៉ង់ ហើយធ្វើការហៅ៖

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ខាងក្រោមនេះជាលទ្ធផលពីការដំណើរការកូដរបស់យើង៖

   **លទ្ធផល**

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

1. ឥឡូវនេះយើងនឹងផ្ញើសារដែលបានធ្វើបច្ចុប្បន្នភាព `messages` ទៅ LLM ដើម្បីទទួលបានចម្លើយជាភាសាធម្មជាតិ ជំនួសឱ្យចម្លើយដែលមានទម្រង់ជា JSON របស់ API។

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

   **លទ្ធផល**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## លំហាត់

ដើម្បីបន្តការសិក្សារបស់អ្នកអំពី Azure OpenAI Function Calling អ្នកអាចបង្កើត៖

- បន្ថែមប៉ារ៉ាម៉ែត្រនៃមុខងារ ដែលអាចជួយអ្នកសិក្សាស្វែងរកវគ្គសិក្សាបន្ថែម។
- បង្កើតការហៅមុខងារមួយទៀតដែលស្នើសុំព័ត៌មានបន្ថែមពីអ្នកសិក្សា ដូចជាភាសាកំណើតរបស់ពួកគេ
- បង្កើតការដោះស្រាយកំហុស នៅពេលការហៅមុខងារ និង/ឬការហៅ API មិនត្រឡប់មកវិញនូវវគ្គសិក្សាដែលសមស្របណាមួយ

គន្លឹះ៖ សូមអនុវត្តតាម [ឯកសារយោង API សិក្សា](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ទំព័រ ដើម្បីមើលថាតើទិន្នន័យនេះមាននៅទីណា និងតាមរបៀបណា។

## ធ្វើបានល្អណាស់! បន្តដំណើរទៅមុខ

បន្ទាប់ពីបញ្ចប់មេរៀននេះ សូមមើល [បណ្តុំសិក្សា Generative AI របស់យើង](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ដើម្បីបន្តបង្កើនចំណេះដឹងរបស់អ្នកអំពី Generative AI!

សូមទៅកាន់មេរៀនទី 12 ដែលយើងនឹងពិនិត្យមើលពីរបៀប [រចនា UX សម្រាប់កម្មវិធី AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->