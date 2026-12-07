# فنکشن کالنگ کے ساتھ انٹیگریشن

[![فنکشن کالنگ کے ساتھ انٹیگریشن](../../../translated_images/ur/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

اب تک کے پچھلے اسباق میں آپ نے کافی کچھ سیکھ لیا ہے۔ تاہم، ہم مزید بہتری لا سکتے ہیں۔ ہم جن چیزوں پر کام کر سکتے ہیں، ان میں یہ شامل ہے کہ جواب کا فارمیٹ زیادہ یکساں کیسے بنایا جائے تاکہ بعد کے مراحل میں جواب کے ساتھ کام کرنا آسان ہو۔ اس کے علاوہ، ہم اپنی ایپلیکیشن کو مزید بہتر بنانے کے لیے دوسرے ذرائع سے ڈیٹا شامل کرنا چاہیں گے۔

اوپر بیان کیے گئے مسائل ہی اس باب میں حل کرنے کی کوشش کی جائے گی۔

## تعارف

اس سبق میں یہ موضوعات شامل ہوں گے:

- بتائیں کہ فنکشن کالنگ کیا ہے اور اسے کن مقاصد کے لیے استعمال کیا جاتا ہے۔
- Azure OpenAI کا استعمال کرتے ہوئے فنکشن کال بنائیں۔
- فنکشن کال کو کسی ایپلیکیشن میں ضم کرنے کا طریقہ۔

## سیکھنے کے اہداف

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- فنکشن کالنگ کے استعمال کا مقصد بیان کریں۔
- Azure OpenAI سروس کا استعمال کرتے ہوئے فنکشن کال ترتیب دیں۔
- اپنی ایپلیکیشن کے استعمال کے مقصد کے لیے مؤثر فنکشن کالز ڈیزائن کریں۔

## منظرنامہ: اپنے چیٹ بوٹ کو فنکشنز کے ذریعے بہتر بنانا

اس سبق میں، ہم اپنے تعلیمی اسٹارٹ اپ کے لیے ایک ایسی سہولت بنانا چاہتے ہیں جو صارفین کو چیٹ بوٹ کے ذریعے تکنیکی کورسز تلاش کرنے دے۔ ہم ایسے کورسز تجویز کریں گے جو ان کی مہارت کی سطح، موجودہ عہدے اور دلچسپی کی ٹیکنالوجی کے مطابق ہوں۔

اس منظرنامے کو مکمل کرنے کے لیے، ہم ان چیزوں کو یکجا کریں گے:

- `Azure OpenAI` صارف کے لیے چیٹ کا تجربہ بنانے کے لیے۔
- `Microsoft Learn Catalog API` صارف کی درخواست کی بنیاد پر کورسز تلاش کرنے میں اس کی مدد کے لیے۔
- `Function Calling` صارف کے سوال کو لے کر API کی درخواست کرنے کے لیے اسے فنکشن کو بھیجنے کے لیے۔

آئیے یہ دیکھ کر آغاز کریں کہ ہم فنکشن کالنگ کیوں استعمال کرنا چاہیں گے:

## فنکشن کالنگ کیوں؟

فنکشن کالنگ سے پہلے، LLM کے جوابات غیرمنظم اور غیر مستقل ہوتے تھے۔ ڈویلپرز کو اس بات کی یقین دہانی کے لیے پیچیدہ توثیقی کوڈ لکھنا پڑتا تھا کہ وہ جواب کی ہر ممکنہ صورت سے نمٹ سکیں۔ صارفین کو "اسٹاک ہوم میں موجودہ موسم کیا ہے؟" جیسے سوالات کے جواب نہیں مل سکتے تھے۔ اس کی وجہ یہ تھی کہ ماڈلز صرف اس وقت تک کے ڈیٹا تک محدود تھے جس پر انہیں تربیت دی گئی تھی۔

فنکشن کالنگ، Azure OpenAI سروس کی ایک سہولت ہے جو درج ذیل حدود پر قابو پانے کے لیے بنائی گئی ہے:

- **جواب کا یکساں فارمیٹ**. اگر ہم جواب کے فارمیٹ کو بہتر طور پر کنٹرول کر سکیں، تو بعد کے مراحل میں جواب کو دوسرے سسٹمز کے ساتھ زیادہ آسانی سے ضم کر سکتے ہیں۔
- **بیرونی ڈیٹا**. چیٹ کے سیاق و سباق میں ایپلیکیشن کے دیگر ذرائع سے ڈیٹا استعمال کرنے کی صلاحیت۔

## ایک منظرنامے کے ذریعے مسئلے کی وضاحت

> ہم تجویز کرتے ہیں کہ آپ [شامل نوٹ بک](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) استعمال کریں، اگر آپ نیچے دیا گیا منظرنامہ چلانا چاہتے ہیں۔ آپ ساتھ ساتھ پڑھ بھی سکتے ہیں؛ ہم یہ دکھانے کی کوشش کر رہے ہیں کہ فنکشنز اس مسئلے کو حل کرنے میں کس طرح مدد کر سکتے ہیں۔

آئیے ایک ایسی مثال دیکھتے ہیں جو جواب کے فارمیٹ کا مسئلہ واضح کرتی ہے:

فرض کریں کہ ہم طلبہ کے ڈیٹا کا ایک ڈیٹابیس بنانا چاہتے ہیں تاکہ انہیں موزوں کورس تجویز کر سکیں۔ ذیل میں طلبہ کی دو ایسی تفصیلات دی گئی ہیں جن میں موجود ڈیٹا کافی حد تک ایک جیسا ہے۔

1. اپنے Azure OpenAI وسیلے سے کنکشن بنائیں:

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

   ذیل میں Azure OpenAI سے کنکشن ترتیب دینے کے لیے Python کا کچھ کوڈ ہے۔ چونکہ ہم v1 اینڈ پوائنٹ استعمال کر رہے ہیں، اس لیے ہمیں صرف `api_key` اور `base_url` (کوئی نہیں `api_version` درکار ہے).

1. متغیرات کے ذریعے طلبہ کی دو تفصیلات بنانا `student_1_description` اور `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   ہم اوپر دی گئی طلبہ کی تفصیلات کسی LLM کو بھیجنا چاہتے ہیں تاکہ وہ ڈیٹا کا تجزیہ کرے۔ یہ ڈیٹا بعد میں ہماری ایپلیکیشن میں استعمال کیا جا سکتا ہے، کسی API کو بھیجا جا سکتا ہے یا ڈیٹابیس میں محفوظ کیا جا سکتا ہے۔

1. آئیے دو یکساں پرامپٹس بناتے ہیں جن میں ہم LLM کو بتاتے ہیں کہ ہمیں کون سی معلومات درکار ہیں:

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

   اوپر دیے گئے پرامپٹس، LLM کو معلومات اخذ کرنے اور جواب کو JSON فارمیٹ میں واپس کرنے کی ہدایت دیتے ہیں۔

1. پرامپٹس اور Azure OpenAI سے کنکشن ترتیب دینے کے بعد، اب ہم `client.responses.create`استعمال کرتے ہوئے پرامپٹس LLM کو بھیجیں گے۔ ہم پرامپٹ کو `input` متغیر میں محفوظ کرتے ہیں اور کردار کو `user`تفویض کرتے ہیں۔ اس سے یہ ظاہر ہوتا ہے کہ جیسے کوئی صارف چیٹ بوٹ کو پیغام لکھ رہا ہو۔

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

اب ہم دونوں درخواستیں LLM کو بھیج سکتے ہیں اور جواب کو اس طرح تلاش کر کے دیکھ سکتے ہیں کہ ہمیں کیا جواب ملتا ہے `openai_response1.output_text`.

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

   اگرچہ پرامپٹس ایک جیسے ہیں اور تفصیلات بھی ملتی جلتی ہیں، لیکن ہم دیکھتے ہیں کہ `Grades` خاصیت کی قدر مختلف فارمیٹس میں ہے، کیونکہ بعض اوقات ہمیں فارمیٹ `3.7` یا `3.7 GPA` مثلاً مل سکتا ہے۔

   یہ نتیجہ اس لیے سامنے آتا ہے کہ LLM تحریری پرامپٹ کی صورت میں غیرمنظم ڈیٹا لیتا ہے اور غیرمنظم ڈیٹا ہی واپس کرتا ہے۔ ہمیں ایک منظم فارمیٹ درکار ہے تاکہ ہمیں معلوم ہو کہ اس ڈیٹا کو محفوظ یا استعمال کرتے وقت کیا توقع رکھنی ہے۔

تو پھر ہم فارمیٹنگ کا مسئلہ کیسے حل کریں؟ فنکشن کالنگ کے ذریعے ہم یہ یقینی بنا سکتے ہیں کہ ہمیں منظم ڈیٹا واپس ملے۔ فنکشن کالنگ کے دوران، LLM دراصل کسی فنکشن کو کال یا چلاتا نہیں ہے۔ اس کے بجائے، ہم LLM کے جوابات کے لیے ایک ساخت بناتے ہیں جس کی اسے پیروی کرنی ہوتی ہے۔ پھر ہم ان منظم جوابات کی مدد سے طے کرتے ہیں کہ اپنی ایپلیکیشن میں کون سا فنکشن چلانا ہے۔

![فنکشن کا فلو](../../../translated_images/ur/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

اس کے بعد ہم فنکشن سے موصول ہونے والی چیز LLM کو واپس بھیج سکتے ہیں۔ پھر LLM صارف کے سوال کا جواب دینے کے لیے قدرتی زبان میں جواب دے گا۔

## فنکشن کالز کے استعمال کے مواقع

استعمال کے بہت سے ایسے مواقع ہیں جہاں فنکشن کالز آپ کی ایپ کو بہتر بنا سکتی ہیں، مثلاً:

- **بیرونی ٹولز کو کال کرنا**. چیٹ بوٹس صارفین کے سوالات کے جواب دینے میں بہت اچھے ہوتے ہیں۔ فنکشن کالنگ کے ذریعے، چیٹ بوٹس صارفین کے پیغامات کی مدد سے کچھ کام مکمل کر سکتے ہیں۔ مثال کے طور پر، کوئی طالب علم چیٹ بوٹ سے کہہ سکتا ہے، "میرے انسٹرکٹر کو ای میل بھیجیں کہ مجھے اس مضمون میں مزید مدد درکار ہے"۔ اس سے یہ فنکشن کال کیا جا سکتا ہے `send_email(to: string, body: string)`

- **API یا ڈیٹابیس کے سوالات بنانا**. صارفین قدرتی زبان میں معلومات تلاش کر سکتے ہیں، جسے ایک فارمیٹ شدہ سوال یا API درخواست میں تبدیل کیا جاتا ہے۔ اس کی ایک مثال یہ ہو سکتی ہے کہ کوئی استاد پوچھے، "کون سے طلبہ نے آخری اسائنمنٹ مکمل کی؟"، جس سے یہ نام والا فنکشن کال کیا جا سکتا ہے `get_completed(student_name: string, assignment: int, current_status: string)`

- **منظم ڈیٹا بنانا**. صارفین متن کے کسی حصے یا CSV کو لے کر اس میں سے اہم معلومات اخذ کرنے کے لیے LLM استعمال کر سکتے ہیں۔ مثلاً، کوئی طالب علم امن معاہدوں کے بارے میں Wikipedia کے مضمون کو AI فلیش کارڈز بنانے کے لیے تبدیل کر سکتا ہے۔ یہ کام اس فنکشن کے ذریعے کیا جا سکتا ہے جسے کہتے ہیں `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## اپنی پہلی فنکشن کال بنانا

فنکشن کال بنانے کے عمل میں 3 اہم مراحل شامل ہیں:

1. **کال کرنا** اپنے فنکشنز کی فہرست کے ساتھ Responses API کو (ٹولز) اور صارف کے پیغام کے ساتھ۔
2. **پڑھنا** ماڈل کے جواب کو، تاکہ کوئی عمل انجام دیا جا سکے، یعنی فنکشن یا API کال چلائی جا سکے۔
3. **کرنا** فنکشن کے جواب کے ساتھ Responses API کو ایک اور کال، تاکہ اس معلومات کو صارف کے لیے جواب بنانے میں استعمال کیا جا سکے۔

![LLM کا فلو](../../../translated_images/ur/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### مرحلہ 1 - پیغامات بنانا

پہلا مرحلہ صارف کا پیغام بنانا ہے۔ آپ کسی ٹیکسٹ اِن پٹ کی قدر لے کر اسے متحرک طور پر مقرر کر سکتے ہیں یا یہاں کوئی قدر تفویض کر سکتے ہیں۔ اگر آپ پہلی بار Responses API استعمال کر رہے ہیں، تو ہمیں پیغام کا `role` اور `content` متعین کرنا ہوگا۔

یہ `role` ہو سکتا ہے `system` (قواعد بنانا), `assistant` (ماڈل کے لیے) یا `user` (آخری صارف کے لیے)ہو۔ فنکشن کالنگ کے لیے، ہم اسے `user` اور ایک مثالی سوال کے طور پر مقرر کریں گے۔

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

مختلف کردار تفویض کرنے سے LLM کو واضح ہوتا ہے کہ کون سی بات سسٹم کہہ رہا ہے اور کون سی صارف، جس سے گفتگو کی ایسی تاریخ بنانے میں مدد ملتی ہے جسے LLM آگے بڑھا سکتا ہے۔

### مرحلہ 2 - فنکشنز بنانا

اگلا، ہم ایک فنکشن اور اس کے پیرامیٹرز متعین کریں گے۔ یہاں ہم صرف ایک فنکشن استعمال کریں گے جس کا نام ہے `search_courses` لیکن آپ متعدد فنکشنز بنا سکتے ہیں۔

> **اہم** : فنکشنز کو LLM کے سسٹم پیغام میں شامل کیا جاتا ہے اور وہ دستیاب ٹوکنز کی مقدار میں شمار ہوں گے۔

ذیل میں، ہم فنکشنز کو آئٹمز کی ایک ارے کے طور پر بناتے ہیں۔ ہر آئٹم، سادہ Responses API فارمیٹ میں ایک ٹول ہے، جس میں یہ خصوصیات ہیں `type`, `name`, `description` اور `parameters`:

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

آئیے ذیل میں ہر فنکشن کی تفصیل کو زیادہ وضاحت سے دیکھتے ہیں:

- `name` - اس فنکشن کا نام جسے ہم کال کروانا چاہتے ہیں۔
- `description` - یہ فنکشن کے کام کرنے کا طریقہ بیان کرتا ہے۔ یہاں واضح اور مخصوص ہونا اہم ہے۔
- `parameters` - ان قدروں اور فارمیٹ کی فہرست جو آپ چاہتے ہیں کہ ماڈل اپنے جواب میں تیار کرے۔ پیرامیٹرز کی ارے میں آئٹمز ہوتے ہیں، جن کی یہ خصوصیات ہیں:
  1.  `type` - خصوصیات کی ڈیٹا قسم جس میں انہیں محفوظ کیا جائے گا۔
  1.  `properties` - ان مخصوص قدروں کی فہرست جو ماڈل اپنے جواب کے لیے استعمال کرے گا۔
      1. `name` - کلید، اس خاصیت کا نام ہے جسے ماڈل اپنے فارمیٹ شدہ جواب میں استعمال کرے گا، مثلاً `product`.
      1. `type` - اس خاصیت کی ڈیٹا قسم، مثلاً `string`.
      1. `description` - مخصوص خاصیت کی وضاحت۔

ایک اختیاری خاصیت بھی ہے `required` - فنکشن کال مکمل ہونے کے لیے درکار خاصیت۔

### مرحلہ 3 - فنکشن کال کرنا

فنکشن متعین کرنے کے بعد، ہمیں اسے Responses API کی کال میں شامل کرنا ہوگا۔ ہم یہ درخواست میں `tools` شامل کر کے کرتے ہیں۔ اس صورت میں `tools=functions`.

ایک اختیار یہ بھی ہے کہ `tool_choice` کو `auto`پر سیٹ کریں۔ اس کا مطلب ہے کہ ہم LLM کو یہ فیصلہ کرنے دیں گے کہ صارف کے پیغام کی بنیاد پر کون سا فنکشن کال کیا جائے، بجائے اس کے کہ ہم خود اسے مقرر کریں۔

ذیل میں کچھ کوڈ ہے جس میں ہم `client.responses.create`کو کال کرتے ہیں۔ غور کریں کہ ہم نے `tools=functions` اور `tool_choice="auto"` کیسے مقرر کیا ہے، جس سے LLM کو یہ انتخاب کرنے کی آزادی ملتی ہے کہ فراہم کردہ فنکشنز میں سے کب کسی کو کال کرنا ہے:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

اب واپس آنے والے جواب میں ایک `function_call` آئٹم شامل ہے، جو `response.output` میں اس طرح دکھائی دیتا ہے:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

یہاں ہم دیکھ سکتے ہیں کہ فنکشن `search_courses` کو کال کیا گیا اور کن آرگیومنٹس کے ساتھ، جیسا کہ JSON جواب کی `arguments` خاصیت میں درج ہے۔

LLM نے فنکشن کے آرگیومنٹس کے مطابق ڈیٹا تلاش کر لیا، کیونکہ اس نے اسے Responses API کال میں موجود `input` پیرامیٹر کو دی گئی قدر سے اخذ کیا۔ ذیل میں `messages` قدر دوبارہ یاد دہانی کے لیے دی گئی ہے:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

جیسا کہ آپ دیکھ سکتے ہیں، `student`, `Azure` اور `beginner` کو `messages` سے اخذ کیا گیا اور فنکشن کے اِن پٹ کے طور پر مقرر کیا گیا۔ اس طرح فنکشنز استعمال کرنا پرامپٹ سے معلومات اخذ کرنے، LLM کو ساخت فراہم کرنے اور دوبارہ قابلِ استعمال فعالیت بنانے کا بہترین طریقہ ہے۔

اگلا، ہمیں دیکھنا ہے کہ اپنی ایپ میں اسے کیسے استعمال کیا جا سکتا ہے۔

## کسی ایپلیکیشن میں فنکشن کالز ضم کرنا

LLM سے موصول ہونے والے فارمیٹ شدہ جواب کی جانچ کے بعد، اب ہم اسے ایک ایپلیکیشن میں ضم کر سکتے ہیں۔

### فلو کا انتظام

اسے اپنی ایپلیکیشن میں ضم کرنے کے لیے، آئیے یہ اقدامات کرتے ہیں:

1. پہلے، OpenAI سروسز کو کال کرتے ہیں اور جواب سے فنکشن کال کے آئٹمز اخذ کرتے ہیں `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. اب ہم وہ فنکشن متعین کریں گے جو Microsoft Learn API کو کال کر کے کورسز کی فہرست حاصل کرے گا:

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

   غور کریں کہ اب ہم ایک حقیقی Python فنکشن بناتے ہیں جو `functions` متغیر میں متعارف کرائے گئے فنکشن کے ناموں سے مطابقت رکھتا ہے۔ ہم درکار ڈیٹا حاصل کرنے کے لیے حقیقی بیرونی API کالز بھی کر رہے ہیں۔ اس صورت میں، ہم تربیتی ماڈیولز تلاش کرنے کے لیے Microsoft Learn API استعمال کرتے ہیں۔

ٹھیک ہے، ہم نے `functions` متغیرات اور ان سے مطابقت رکھنے والا Python فنکشن بنا لیا؛ اب ہم LLM کو یہ کیسے بتائیں کہ ان دونوں کو کیسے منسلک کرے تاکہ ہمارا Python فنکشن کال ہو؟

1. یہ دیکھنے کے لیے کہ آیا ہمیں Python فنکشن کال کرنے کی ضرورت ہے، ہمیں LLM کے جواب میں دیکھنا ہوگا کہ آیا اس میں کوئی `function_call` آئٹم موجود ہے، اور پھر اس میں بتائے گئے فنکشن کو کال کرنا ہوگا۔ ذیل میں بتایا گیا ہے کہ یہ جانچ کیسے کرنی ہے:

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

   یہ تین سطریں ہمیں فنکشن کا نام اور آرگیومنٹس اخذ کرنے اور کال کرنے کی سہولت دیتی ہیں:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ذیل میں ہمارا کوڈ چلانے کا نتیجہ ہے:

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

1. اب ہم تازہ کردہ پیغام، `messages` کو LLM کو بھیجیں گے، تاکہ ہمیں API کے JSON فارمیٹ والے جواب کے بجائے قدرتی زبان میں جواب مل سکے۔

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

- فنکشن میں مزید پیرامیٹرز شامل کریں، جو سیکھنے والوں کو مزید کورسز تلاش کرنے میں مدد دے سکتے ہیں۔
- ایک اور فنکشن کال بنائیں جو سیکھنے والے سے مزید معلومات لے، جیسے اس کی مادری زبان
- جب فنکشن کال اور/یا API کال کوئی موزوں کورسز واپس نہ کرے تو خرابی سے نمٹنے کا طریقہ بنائیں

اشارہ: یہ دیکھنے کے لیے کہ یہ ڈیٹا کہاں اور کیسے دستیاب ہے، [Learn API کے حوالہ جاتی دستاویزات](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) کا صفحہ دیکھیں۔

## بہت خوب! اپنا سفر جاری رکھیں

یہ سبق مکمل کرنے کے بعد، اپنی جنریٹو AI کی معلومات کو مزید بہتر بنانے کے لیے ہمارا [جنریٹو AI سیکھنے کا مجموعہ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) دیکھیں!

سبق 12 پر جائیں، جہاں ہم دیکھیں گے کہ [AI ایپلیکیشنز کے لیے UX کیسے ڈیزائن کریں](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->