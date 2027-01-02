# فنکشن کالنگ کے ساتھ انضمام

[![فنکشن کالنگ کے ساتھ انضمام](../../../translated_images/ur/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

آپ نے پچھلے اسباق میں اب تک خاصی معلومات حاصل کی ہیں۔ تاہم، ہم مزید بہتری لا سکتے ہیں۔ جن باتوں پر ہم توجہ دے سکتے ہیں ان میں یہ شامل ہے کہ جواب کا فارمیٹ زیادہ یکساں کیسے بنایا جائے، تاکہ بعد میں اس جواب کے ساتھ کام کرنا آسان ہو۔ اس کے علاوہ، ہم اپنی ایپلیکیشن کو مزید مفید بنانے کے لیے دیگر ذرائع سے ڈیٹا شامل کرنا چاہ سکتے ہیں۔

اوپر بیان کردہ مسائل ہی وہ ہیں جن کا حل یہ باب پیش کرتا ہے۔

## تعارف

اس سبق میں یہ موضوعات شامل ہوں گے:

- وضاحت کریں کہ فنکشن کالنگ کیا ہے اور اسے کن مقاصد کے لیے استعمال کیا جاتا ہے۔
- Azure OpenAI کا استعمال کرتے ہوئے فنکشن کال بنانا۔
- فنکشن کال کو ایپلیکیشن میں ضم کرنے کا طریقہ۔

## سیکھنے کے اہداف

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- فنکشن کالنگ استعمال کرنے کا مقصد بیان کریں۔
- Azure OpenAI سروس کے ذریعے فنکشن کال ترتیب دیں۔
- اپنی ایپلیکیشن کے استعمال کے معاملے کے لیے مؤثر فنکشن کالز ڈیزائن کریں۔

## منظرنامہ: فنکشنز کے ذریعے اپنے چیٹ بوٹ کو بہتر بنانا

اس سبق میں، ہم اپنے تعلیمی اسٹارٹ اپ کے لیے ایک ایسی خصوصیت بنانا چاہتے ہیں جس کے ذریعے صارفین تکنیکی کورسز تلاش کرنے کے لیے چیٹ بوٹ استعمال کر سکیں۔ ہم ایسے کورسز تجویز کریں گے جو ان کی مہارت کی سطح، موجودہ عہدے اور دلچسپی کی ٹیکنالوجی سے مطابقت رکھتے ہوں۔

اس منظرنامے کو مکمل کرنے کے لیے، ہم ان چیزوں کو ملا کر استعمال کریں گے:

- `Azure OpenAI` صارف کے لیے چیٹ کا تجربہ تخلیق کرنے کے لیے۔
- `Microsoft Learn Catalog API` صارف کی درخواست کی بنیاد پر کورسز تلاش کرنے میں صارفین کی مدد کے لیے۔
- `Function Calling` صارف کے سوال کو لے کر API کی درخواست کرنے کے لیے اسے کسی فنکشن کو بھیجنے کے لیے۔

شروع کرنے کے لیے، آئیے پہلے دیکھتے ہیں کہ ہم فنکشن کالنگ کیوں استعمال کرنا چاہیں گے:

## فنکشن کالنگ کیوں

فنکشن کالنگ سے پہلے، LLM کے جوابات غیر منظم اور غیر یکساں ہوتے تھے۔ ڈیولپرز کو پیچیدہ توثیقی کوڈ لکھنا پڑتا تھا تاکہ یہ یقینی بنایا جا سکے کہ وہ جواب کی ہر مختلف صورت کو سنبھال سکتے ہیں۔ صارفین کو ایسے سوالات کے جوابات نہیں مل سکتے تھے جیسے "اسٹاک ہوم میں اس وقت موسم کیسا ہے؟"۔ اس کی وجہ یہ تھی کہ ماڈلز صرف اس وقت تک کے ڈیٹا تک محدود تھے جس پر انہیں تربیت دی گئی تھی۔

Azure OpenAI سروس میں فنکشن کالنگ ایک ایسی خصوصیت ہے جو درج ذیل حدود پر قابو پانے میں مدد دیتی ہے:

- **جواب کا یکساں فارمیٹ**. اگر ہم جواب کے فارمیٹ کو بہتر طور پر قابو میں رکھ سکیں، تو بعد میں اس جواب کو دوسرے سسٹمز کے ساتھ زیادہ آسانی سے ضم کر سکتے ہیں۔
- **بیرونی ڈیٹا**. چیٹ کے سیاق و سباق میں ایپلیکیشن کے دیگر ذرائع سے ڈیٹا استعمال کرنے کی صلاحیت۔

## ایک منظرنامے کے ذریعے مسئلے کی وضاحت

> ہم آپ کو مشورہ دیتے ہیں کہ [شامل نوٹ بک](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) استعمال کریں، اگر آپ ذیل کے منظرنامے کو چلانا چاہتے ہیں۔ آپ ساتھ ساتھ پڑھ بھی سکتے ہیں؛ ہم یہ دکھانے کی کوشش کر رہے ہیں کہ ایسا مسئلہ جسے فنکشنز حل کرنے میں مدد دے سکتے ہیں، کیا ہے۔

آئیے اس مثال کو دیکھتے ہیں جو جواب کے فارمیٹ کے مسئلے کو واضح کرتی ہے:

فرض کریں کہ ہم طلبہ کے ڈیٹا کا ایک ڈیٹابیس بنانا چاہتے ہیں تاکہ انہیں مناسب کورس تجویز کر سکیں۔ ذیل میں طلبہ کی دو ایسی تفصیلات دی گئی ہیں جن میں شامل ڈیٹا کافی حد تک ایک جیسا ہے۔

1. اپنے Azure OpenAI وسائل سے کنکشن بنائیں:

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

   ذیل میں Azure OpenAI سے کنکشن ترتیب دینے کے لیے کچھ Python کوڈ دیا گیا ہے۔ چونکہ ہم v1 endpoint استعمال کرتے ہیں، اس لیے ہمیں صرف `api_key` اور `base_url` (نہیں `api_version` درکار ہے).

1. متغیرات استعمال کرتے ہوئے طلبہ کی دو تفصیلات بنانا `student_1_description` اور `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   ہم طالب علم کی مذکورہ تفصیلات LLM کو بھیجنا چاہتے ہیں تاکہ وہ ڈیٹا کو پارس کرے۔ یہ ڈیٹا بعد میں ہماری ایپلیکیشن میں استعمال کیا جا سکتا ہے اور کسی API کو بھیجا یا ڈیٹابیس میں محفوظ کیا جا سکتا ہے۔

1. آئیے دو یکساں پرامپٹس بناتے ہیں جن میں ہم LLM کو بتائیں گے کہ ہمیں کون سی معلومات درکار ہیں:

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

   مندرجہ بالا پرامپٹس LLM کو ہدایت دیتے ہیں کہ معلومات اخذ کرے اور جواب JSON فارمیٹ میں واپس کرے۔

1. پرامپٹس اور Azure OpenAI سے کنکشن ترتیب دینے کے بعد، اب ہم `client.responses.create`کا استعمال کرتے ہوئے پرامپٹس LLM کو بھیجیں گے۔ ہم پرامپٹ کو `input` متغیر میں محفوظ کرتے ہیں اور کردار کو `user`تفویض کرتے ہیں۔ اس طرح ہم اس پیغام کی نقل کرتے ہیں جو کوئی صارف چیٹ بوٹ کو لکھتا ہے۔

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

اب ہم دونوں درخواستیں LLM کو بھیج سکتے ہیں اور جواب کو اس طرح تلاش کرکے دیکھ سکتے ہیں کہ ہمیں کیا موصول ہوتا ہے `openai_response1.output_text`.

1. آخر میں، ہم `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   جواب 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   جواب 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   اگرچہ پرامپٹس ایک جیسے ہیں اور تفصیلات بھی ملتی جلتی ہیں، پھر بھی ہم دیکھتے ہیں کہ `Grades` پراپرٹی کی قدریں مختلف فارمیٹس میں دی گئی ہیں، کیونکہ بعض اوقات ہمیں فارمیٹ `3.7` یا `3.7 GPA` مل سکتا ہے، مثلاً۔

   یہ نتیجہ اس لیے سامنے آتا ہے کہ LLM تحریری پرامپٹ کی صورت میں غیر منظم ڈیٹا لیتا ہے اور جواب بھی غیر منظم ڈیٹا کی شکل میں دیتا ہے۔ ہمیں ایک منظم فارمیٹ درکار ہے تاکہ ڈیٹا محفوظ یا استعمال کرتے وقت ہمیں معلوم ہو کہ کیا توقع رکھنی ہے۔

تو پھر ہم فارمیٹنگ کے مسئلے کو کیسے حل کریں؟ فنکشن کالنگ استعمال کرکے، ہم اس بات کو یقینی بنا سکتے ہیں کہ ہمیں منظم ڈیٹا واپس ملے۔ فنکشن کالنگ کے دوران، LLM حقیقت میں کوئی فنکشن کال یا اجرا نہیں کرتا۔ اس کے بجائے، ہم LLM کے جوابات کے لیے ایک ساخت بناتے ہیں جس کی اسے پیروی کرنی ہوتی ہے۔ پھر ہم ان منظم جوابات کی مدد سے یہ طے کرتے ہیں کہ اپنی ایپلیکیشنز میں کون سا فنکشن چلانا ہے۔

![فنکشن کا بہاؤ](../../../translated_images/ur/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

اس کے بعد ہم فنکشن سے واپس آنے والی چیز لے کر LLM کو بھیج سکتے ہیں۔ پھر LLM صارف کے سوال کا جواب دینے کے لیے فطری زبان استعمال کرے گا۔

## فنکشن کالز کے استعمال کے مواقع

فنکشن کالز کے استعمال کے بہت سے مختلف مواقع ہیں جہاں وہ آپ کی ایپ کو بہتر بنا سکتی ہیں، مثلاً:

- **بیرونی ٹولز کو کال کرنا**. چیٹ بوٹس صارفین کے سوالات کے جوابات دینے میں بہت اچھے ہوتے ہیں۔ فنکشن کالنگ کے ذریعے، چیٹ بوٹس صارفین کے پیغامات استعمال کرکے مخصوص کام انجام دے سکتے ہیں۔ مثال کے طور پر، کوئی طالب علم چیٹ بوٹ سے کہہ سکتا ہے: "میرے انسٹرکٹر کو ای میل بھیجیں کہ مجھے اس مضمون میں مزید مدد درکار ہے"۔ اس سے یہ فنکشن کال کیا جا سکتا ہے `send_email(to: string, body: string)`

- **API یا ڈیٹابیس کی کوئریز بنانا**. صارفین قدرتی زبان میں معلومات تلاش کر سکتے ہیں، جسے فارمیٹ شدہ کوئری یا API درخواست میں تبدیل کیا جاتا ہے۔ اس کی مثال ایک استاد کی درخواست ہو سکتی ہے: "وہ کون سے طلبہ ہیں جنہوں نے آخری اسائنمنٹ مکمل کی؟" اس سے ایک فنکشن کال ہو سکتا ہے جس کا نام `get_completed(student_name: string, assignment: int, current_status: string)`

- **منظم ڈیٹا بنانا**. صارفین متن کے کسی حصے یا CSV سے اہم معلومات اخذ کرنے کے لیے LLM استعمال کر سکتے ہیں۔ مثال کے طور پر، کوئی طالب علم امن معاہدوں کے بارے میں ویکیپیڈیا کے مضمون کو AI فلیش کارڈز بنانے کے لیے تبدیل کر سکتا ہے۔ یہ کام ایک ایسے فنکشن کے ذریعے کیا جا سکتا ہے جسے کہا جاتا ہے `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## اپنی پہلی فنکشن کال بنانا

فنکشن کال بنانے کے عمل میں 3 بنیادی مراحل شامل ہیں:

1. **کال کرنا** اپنے فنکشنز کی فہرست کے ساتھ Responses API کو (ٹولز) اور صارف کے پیغام کے ساتھ۔
2. **پڑھنا** ماڈل کے جواب کو تاکہ کوئی عمل انجام دیا جا سکے، یعنی فنکشن یا API کال چلائی جا سکے۔
3. **کرنا** اپنے فنکشن کے جواب کے ساتھ Responses API کو ایک اور کال، تاکہ اس معلومات کو استعمال کرکے صارف کے لیے جواب تیار کیا جا سکے۔

![LLM کا بہاؤ](../../../translated_images/ur/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### مرحلہ 1 - پیغامات بنانا

پہلا مرحلہ صارف کا پیغام بنانا ہے۔ اسے متحرک طور پر ٹیکسٹ ان پٹ کی قدر لے کر تفویض کیا جا سکتا ہے، یا آپ یہاں کوئی قدر مقرر کر سکتے ہیں۔ اگر آپ پہلی بار Responses API استعمال کر رہے ہیں، تو ہمیں پیغام کا `role` اور `content` متعین کرنا ہوگا۔

یہ `role` ہو سکتا ہے `system` (قواعد بنانا), `assistant` (ماڈل کے لیے) یا `user` (آخری صارف کے لیے). فنکشن کالنگ کے لیے، ہم اسے `user` اور ایک مثالی سوال کے طور پر مقرر کریں گے۔

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

مختلف کردار تفویض کرنے سے LLM کو واضح ہو جاتا ہے کہ کوئی بات سسٹم کہہ رہا ہے یا صارف، جس سے گفتگو کی ایسی تاریخ بنانے میں مدد ملتی ہے جسے LLM آگے بڑھا سکے۔

### مرحلہ 2 - فنکشنز بنانا

اگلا، ہم ایک فنکشن اور اس کے پیرامیٹرز متعین کریں گے۔ یہاں ہم صرف ایک فنکشن استعمال کریں گے جسے کہتے ہیں `search_courses` لیکن آپ متعدد فنکشنز بنا سکتے ہیں۔

> **اہم** : فنکشنز LLM کے سسٹم پیغام میں شامل ہوتے ہیں اور آپ کے دستیاب ٹوکنز کی تعداد میں شمار کیے جائیں گے۔

ذیل میں، ہم فنکشنز کو آئٹمز کی ایک صف کے طور پر بناتے ہیں۔ ہر آئٹم، فلیٹ Responses API فارمیٹ میں ایک ٹول ہے، جس کی خصوصیات یہ ہیں `type`, `name`, `description` اور `parameters`:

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

آئیے ذیل میں ہر فنکشن کی مثال کو مزید تفصیل سے بیان کرتے ہیں:

- `name` - اس فنکشن کا نام جسے ہم کال کروانا چاہتے ہیں۔
- `description` - یہ فنکشن کے کام کرنے کے طریقے کی وضاحت ہے۔ یہاں واضح اور مخصوص ہونا ضروری ہے۔
- `parameters` - ان قدروں اور فارمیٹ کی فہرست جو آپ چاہتے ہیں کہ ماڈل اپنے جواب میں تیار کرے۔ پیرامیٹرز کی صف میں ایسے آئٹمز ہوتے ہیں جن کی خصوصیات یہ ہیں:
  1.  `type` - پراپرٹیز کے ڈیٹا کی قسم جس میں یہ محفوظ کیا جائے گا۔
  1.  `properties` - ان مخصوص قدروں کی فہرست جو ماڈل اپنا جواب دینے کے لیے استعمال کرے گا۔
      1. `name` - کلید پراپرٹی کا نام ہے جسے ماڈل اپنے فارمیٹ شدہ جواب میں استعمال کرے گا، مثلاً `product`.
      1. `type` - اس پراپرٹی کے ڈیٹا کی قسم، مثلاً `string`.
      1. `description` - مخصوص پراپرٹی کی وضاحت۔

ایک اختیاری پراپرٹی بھی موجود ہے `required` - فنکشن کال مکمل کرنے کے لیے درکار پراپرٹی۔

### مرحلہ 3 - فنکشن کال کرنا

فنکشن متعین کرنے کے بعد، اب ہمیں اسے Responses API کی کال میں شامل کرنا ہوگا۔ ہم یہ شامل کرکے کرتے ہیں `tools` درخواست میں۔ اس صورت میں `tools=functions`.

یہ اختیار بھی موجود ہے کہ `tool_choice` کو `auto`پر سیٹ کریں۔ اس کا مطلب ہے کہ ہم خود فنکشن منتخب کرنے کے بجائے LLM کو صارف کے پیغام کی بنیاد پر فیصلہ کرنے دیں گے کہ کون سا فنکشن کال ہونا چاہیے۔

ذیل میں کچھ کوڈ ہے جہاں ہم کال کرتے ہیں `client.responses.create`. نوٹ کریں کہ ہم نے `tools=functions` اور `tool_choice="auto"` کو اس طرح سیٹ کیا ہے کہ LLM کو ان فنکشنز کو کال کرنے کا اختیار ملتا ہے جو ہم اسے فراہم کرتے ہیں:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

اب واپس آنے والے جواب میں ایک `function_call` آئٹم شامل ہے، `response.output` جو اس طرح دکھائی دیتا ہے:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

یہاں ہم دیکھ سکتے ہیں کہ فنکشن `search_courses` کال کیا گیا اور اسے کون سے آرگیومنٹس دیے گئے، جیسا کہ JSON جواب کی `arguments` پراپرٹی میں درج ہے۔

نتیجہ یہ نکلا کہ LLM فنکشن کے آرگیومنٹس کے مطابق ڈیٹا تلاش کرنے میں کامیاب رہا، کیونکہ اس نے اسے دی گئی قدر سے اخذ کیا تھا `input` Responses API کال میں پیرامیٹر۔ ذیل میں `messages` قدر دوبارہ یاد دہانی کے لیے دی گئی ہے:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

جیسا کہ آپ دیکھ سکتے ہیں، `student`, `Azure` اور `beginner` کو `messages` سے اخذ کرکے فنکشن کے ان پٹ کے طور پر مقرر کیا گیا۔ اس طرح فنکشنز استعمال کرنا پرامپٹ سے معلومات اخذ کرنے کا ایک بہترین طریقہ ہے، اور ساتھ ہی LLM کو ساخت فراہم کرنے اور دوبارہ قابلِ استعمال فعالیت رکھنے کا بھی۔

اگلا، ہمیں دیکھنا ہے کہ ہم اسے اپنی ایپ میں کیسے استعمال کر سکتے ہیں۔

## فنکشن کالز کو ایپلیکیشن میں ضم کرنا

LLM سے فارمیٹ شدہ جواب کی جانچ کے بعد، اب ہم اسے کسی ایپلیکیشن میں ضم کر سکتے ہیں۔

### بہاؤ کا انتظام

اسے اپنی ایپلیکیشن میں ضم کرنے کے لیے، آئیے یہ مراحل اختیار کریں:

1. سب سے پہلے، OpenAI سروسز کو کال کریں اور جواب سے فنکشن کال کے آئٹمز اخذ کریں۔ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. اب ہم اس فنکشن کی وضاحت کریں گے جو کورسز کی فہرست حاصل کرنے کے لیے Microsoft Learn API کو کال کرے گا:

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

   غور کریں کہ اب ہم ایک حقیقی Python فنکشن بناتے ہیں جو `functions` متغیر میں متعارف کرائے گئے فنکشن کے ناموں سے مطابقت رکھتا ہے۔ ہم مطلوبہ ڈیٹا حاصل کرنے کے لیے حقیقی بیرونی API کالز بھی کر رہے ہیں۔ اس معاملے میں، ہم تربیتی ماڈیولز تلاش کرنے کے لیے Microsoft Learn API استعمال کرتے ہیں۔

اچھا، تو ہم نے `functions` متغیرات اور ان کے مطابق Python فنکشن بنا لیا ہے۔ اب ہم LLM کو کیسے بتائیں کہ ان دونوں کو آپس میں کیسے جوڑنا ہے تاکہ ہمارا Python فنکشن کال ہو؟

1. یہ جاننے کے لیے کہ آیا ہمیں Python فنکشن کال کرنا ہے، ہمیں LLM کے جواب کو دیکھنا ہوگا اور جانچنا ہوگا کہ آیا اس میں کوئی `function_call` آئٹم شامل ہے، اور پھر بتائے گئے فنکشن کو کال کرنا ہوگا۔ ذیل میں بتایا گیا ہے کہ یہ جانچ کیسے کی جا سکتی ہے:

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

   یہ تین سطریں فنکشن کا نام اور آرگیومنٹس اخذ کرتی ہیں اور فنکشن کال کرتی ہیں:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ذیل میں ہمارا کوڈ چلانے سے حاصل ہونے والا آؤٹ پٹ ہے:

   **آؤٹ پٹ**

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

1. اب ہم تازہ کردہ پیغام، `messages` کو LLM کو بھیجیں گے تاکہ ہمیں API کے JSON فارمیٹ والے جواب کے بجائے فطری زبان میں جواب مل سکے۔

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

   **آؤٹ پٹ**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## اسائنمنٹ

Azure OpenAI Function Calling کے بارے میں اپنی سیکھنے کا سلسلہ جاری رکھنے کے لیے، آپ یہ بنا سکتے ہیں:

- فنکشن کے مزید پیرامیٹرز، جو سیکھنے والوں کو مزید کورسز تلاش کرنے میں مدد دے سکتے ہیں۔
- ایک اور فنکشن کال بنائیں جو سیکھنے والے سے مزید معلومات لے، جیسے اس کی مادری زبان
- ایرر ہینڈلنگ بنائیں جب فنکشن کال اور/یا API کال کوئی موزوں کورس واپس نہ کرے

اشارہ: [Learn API حوالہ جاتی دستاویزات](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) صفحہ دیکھیں تاکہ معلوم ہو سکے کہ یہ ڈیٹا کہاں اور کیسے دستیاب ہے۔

## بہت خوب کام کیا! سفر جاری رکھیں

یہ سبق مکمل کرنے کے بعد، ہمارا یہ مجموعہ دیکھیں [جنریٹیو AI سیکھنے کا مجموعہ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) تاکہ جنریٹیو AI کے بارے میں اپنے علم کو مزید بہتر بنا سکیں!

سبق 12 پر جائیں، جہاں ہم دیکھیں گے کہ کیسے [AI ایپلی کیشنز کے لیے UX ڈیزائن کریں](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->