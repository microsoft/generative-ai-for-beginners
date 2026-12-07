# یکپارچه‌سازی با فراخوانی تابع

[![یکپارچه‌سازی با فراخوانی تابع](../../../translated_images/fa/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

تا اینجا و در درس‌های قبلی، مطالب زیادی آموخته‌اید. بااین‌حال، می‌توانیم باز هم پیشرفت کنیم. از جمله مواردی که می‌توانیم بهبود دهیم، نحوه دریافت قالب پاسخ یکدست‌تر است تا کار با پاسخ در مراحل بعدی آسان‌تر شود. همچنین ممکن است بخواهیم داده‌هایی از منابع دیگر اضافه کنیم تا برنامه‌مان را غنی‌تر کنیم.

این فصل به مشکلاتی می‌پردازد که در بالا به آن‌ها اشاره شد.

## مقدمه

در این درس به موارد زیر می‌پردازیم:

- توضیح می‌دهیم فراخوانی تابع چیست و چه کاربردهایی دارد.
- با استفاده از Azure OpenAI یک فراخوانی تابع ایجاد می‌کنیم.
- نحوه ادغام یک فراخوانی تابع در برنامه را بررسی می‌کنیم.

## اهداف یادگیری

در پایان این درس، می‌توانید:

- هدف استفاده از فراخوانی تابع را توضیح دهید.
- با استفاده از سرویس Azure OpenAI یک فراخوانی تابع راه‌اندازی کنید.
- برای مورد استفاده برنامه‌تان، فراخوانی‌های تابع مؤثری طراحی کنید.

## سناریو: بهبود چت‌بات با توابع

در این درس، می‌خواهیم برای استارتاپ آموزشی‌مان قابلیتی بسازیم که به کاربران اجازه می‌دهد از یک چت‌بات برای یافتن دوره‌های فنی استفاده کنند. دوره‌هایی را پیشنهاد می‌کنیم که با سطح مهارت، نقش فعلی و فناوری موردعلاقهٔ آن‌ها مطابقت داشته باشند.

برای تکمیل این سناریو، از ترکیبی از موارد زیر استفاده می‌کنیم:

- `Azure OpenAI` برای ایجاد تجربهٔ گفت‌وگو برای کاربر.
- `Microsoft Learn Catalog API` برای کمک به کاربران در یافتن دوره‌ها بر اساس درخواستشان.
- `Function Calling` برای دریافت پرس‌وجوی کاربر و ارسال آن به یک تابع جهت انجام درخواست API.

برای شروع، بیایید ببینیم اصلاً چرا می‌خواهیم از فراخوانی تابع استفاده کنیم:

## چرا از فراخوانی تابع استفاده کنیم

پیش از فراخوانی تابع، پاسخ‌های یک LLM ساختارمند و یکدست نبودند. توسعه‌دهندگان باید کدهای اعتبارسنجی پیچیده‌ای می‌نوشتند تا مطمئن شوند می‌توانند هر نوع پاسخ را مدیریت کنند. کاربران نمی‌توانستند پاسخ پرسش‌هایی مانند «آب‌وهوای فعلی استکهلم چگونه است؟» را دریافت کنند. دلیلش این بود که مدل‌ها به داده‌هایی محدود بودند که تا زمان آموزش در اختیارشان بود.

فراخوانی تابع قابلیتی در سرویس Azure OpenAI است که محدودیت‌های زیر را برطرف می‌کند:

- **قالب پاسخ یکدست**. اگر بتوانیم قالب پاسخ را بهتر کنترل کنیم، می‌توانیم پاسخ را آسان‌تر در مراحل بعدی با سامانه‌های دیگر یکپارچه کنیم.
- **داده‌های خارجی**. امکان استفاده از داده‌های منابع دیگر برنامه در بستر گفت‌وگو.

## نمایش مشکل در قالب یک سناریو

> اگر می‌خواهید سناریوی زیر را اجرا کنید، پیشنهاد می‌کنیم از [دفترچهٔ یادداشت پیوست‌شده](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) استفاده کنید. همچنین می‌توانید فقط متن را دنبال کنید؛ هدف ما نمایش مشکلی است که توابع می‌توانند به رفع آن کمک کنند.

بیایید مثالی را بررسی کنیم که مشکل قالب پاسخ را نشان می‌دهد:

فرض کنیم می‌خواهیم پایگاه داده‌ای از اطلاعات دانشجویان ایجاد کنیم تا بتوانیم دورهٔ مناسب را به آن‌ها پیشنهاد دهیم. در ادامه، دو توصیف از دانشجویان داریم که داده‌های بسیار مشابهی دربردارند.

1. اتصالی به منبع Azure OpenAI خود ایجاد کنید:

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

   در ادامه، کدی به زبان Python برای پیکربندی اتصالمان به Azure OpenAI آمده است. ازآنجاکه از نقطهٔ پایانی v1 استفاده می‌کنیم، فقط باید `api_key` و `base_url` را تنظیم کنیم (نیازی به `api_version` نیست).

1. با استفاده از متغیرهای `student_1_description` و `student_2_description` دو توصیف دانشجو ایجاد کنید.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   می‌خواهیم توصیف‌های دانشجویان بالا را برای تجزیهٔ داده‌ها به یک LLM بفرستیم. بعداً می‌توان از این داده‌ها در برنامه استفاده کرد و آن‌ها را به یک API فرستاد یا در پایگاه داده ذخیره کرد.

1. بیایید دو درخواست یکسان ایجاد کنیم که در آن‌ها به LLM دستور می‌دهیم چه اطلاعاتی مدنظرمان است:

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

   درخواست‌های بالا به LLM دستور می‌دهند اطلاعات را استخراج کند و پاسخ را در قالب JSON برگرداند.

1. پس از تنظیم درخواست‌ها و اتصال به Azure OpenAI، اکنون با استفاده از `client.responses.create` درخواست‌ها را به LLM می‌فرستیم. درخواست را در متغیر `input` ذخیره می‌کنیم و نقش را به `user` اختصاص می‌دهیم. به این ترتیب، پیام کاربری را شبیه‌سازی می‌کنیم که در چت‌بات نوشته شده است.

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

اکنون می‌توانیم هر دو درخواست را به LLM بفرستیم و با پیدا کردن پاسخ به این شکل، آن را بررسی کنیم: `openai_response1.output_text`.

1. در نهایت، می‌توانیم با فراخوانی `json.loads` پاسخ را به قالب JSON تبدیل کنیم:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   پاسخ ۱:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   پاسخ ۲:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   با اینکه درخواست‌ها یکسان و توصیف‌ها مشابه هستند، می‌بینیم که مقادیر ویژگی `Grades` قالب‌بندی متفاوتی دارند؛ برای مثال، گاهی قالب `3.7` یا `3.7 GPA` را دریافت می‌کنیم.

   دلیل این نتیجه آن است که LLM داده‌های غیرساختارمند را در قالب درخواست نوشتاری دریافت می‌کند و داده‌های غیرساختارمند نیز برمی‌گرداند. باید قالبی ساختارمند داشته باشیم تا هنگام ذخیره‌سازی یا استفاده از این داده‌ها بدانیم چه چیزی را انتظار داشته باشیم.

پس چطور مشکل قالب‌بندی را حل کنیم؟ با استفاده از فراخوانی تابع می‌توانیم مطمئن شویم که داده‌های ساختارمند دریافت می‌کنیم. هنگام استفاده از فراخوانی تابع، LLM در واقع هیچ تابعی را فراخوانی یا اجرا نمی‌کند. در عوض، ساختاری ایجاد می‌کنیم که LLM در پاسخ‌هایش از آن پیروی کند. سپس از این پاسخ‌های ساختارمند استفاده می‌کنیم تا بدانیم کدام تابع را در برنامه‌هایمان اجرا کنیم.

![جریان تابع](../../../translated_images/fa/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

سپس می‌توانیم خروجی تابع را دریافت کنیم و دوباره به LLM بفرستیم. در ادامه، LLM با استفاده از زبان طبیعی به پرس‌وجوی کاربر پاسخ می‌دهد.

## موارد استفاده از فراخوانی تابع

موارد استفادهٔ گوناگونی وجود دارند که در آن‌ها فراخوانی توابع می‌تواند برنامه‌تان را بهبود دهد، از جمله:

- **فراخوانی ابزارهای خارجی**. چت‌بات‌ها در پاسخ‌گویی به پرسش‌های کاربران بسیار خوب عمل می‌کنند. چت‌بات‌ها با استفاده از فراخوانی تابع می‌توانند از پیام‌های کاربران برای انجام کارهای مشخص استفاده کنند. برای مثال، دانشجویی می‌تواند از چت‌بات بخواهد «به مدرسم ایمیل بزن و بگو برای این درس به کمک بیشتری نیاز دارم». این کار می‌تواند تابعی را فراخوانی کند که `send_email(to: string, body: string)`

- **ایجاد پرس‌وجوهای API یا پایگاه داده**. کاربران می‌توانند با استفاده از زبان طبیعی اطلاعاتی پیدا کنند که به یک پرس‌وجو یا درخواست API قالب‌بندی‌شده تبدیل می‌شود. برای نمونه، معلمی درخواست می‌کند «کدام دانشجویان تکلیف قبلی را انجام داده‌اند؟» و این درخواست می‌تواند تابعی به نام `get_completed(student_name: string, assignment: int, current_status: string)` را فراخوانی کند.

- **ایجاد داده‌های ساختارمند**. کاربران می‌توانند یک بلوک متن یا فایل CSV را به LLM بدهند تا اطلاعات مهم آن را استخراج کند. برای مثال، دانشجویی می‌تواند مقاله‌ای از ویکی‌پدیا دربارهٔ توافق‌های صلح را به فلش‌کارت‌های هوش مصنوعی تبدیل کند. این کار را می‌توان با استفاده از تابعی به نام `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)` انجام داد.

## ایجاد نخستین فراخوانی تابع

فرایند ایجاد فراخوانی تابع شامل ۳ مرحلهٔ اصلی است:

1. **فراخوانی** Responses API با فهرستی از توابع (ابزارها) و یک پیام کاربر.
2. **خواندن** پاسخ مدل برای انجام یک کار؛ مثلاً اجرای یک تابع یا فراخوانی API.
3. **انجام** فراخوانی دیگری به Responses API با پاسخ تابع خود تا از آن اطلاعات برای ایجاد پاسخ به کاربر استفاده کنید.

![جریان LLM](../../../translated_images/fa/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### گام ۱ - ایجاد پیام‌ها

نخستین گام، ایجاد پیام کاربر است. می‌توانید این پیام را با گرفتن مقدار ورودی متنی به‌صورت پویا تعیین کنید یا در اینجا مقداری به آن اختصاص دهید. اگر نخستین بار است که با Responses API کار می‌کنید، باید `role` و `content` پیام را تعریف کنیم.

`role` می‌تواند `system` (برای ایجاد قوانین)، `assistant` (مدل) یا `user` (کاربر نهایی) باشد. برای فراخوانی تابع، آن را به `user` و یک پرسش نمونه اختصاص می‌دهیم.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

اختصاص دادن نقش‌های مختلف مشخص می‌کند که آیا گویندهٔ پیام در LLM سامانه است یا کاربر؛ این کار به ایجاد سابقهٔ گفت‌وگویی کمک می‌کند که LLM می‌تواند بر اساس آن ادامه دهد.

### گام ۲ - ایجاد توابع

در مرحلهٔ بعد، یک تابع و پارامترهای آن را تعریف می‌کنیم. در اینجا فقط از یک تابع به نام `search_courses` استفاده می‌کنیم، اما می‌توانید چندین تابع ایجاد کنید.

> **مهم** : توابع در پیام سامانه به LLM گنجانده می‌شوند و بخشی از تعداد توکن‌های در دسترس شما را مصرف می‌کنند.

در ادامه، توابع را به‌صورت آرایه‌ای از موارد ایجاد می‌کنیم. هر مورد، ابزاری در قالب تخت Responses API است و ویژگی‌های `type`، `name`، `description` و `parameters` را دارد:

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

در ادامه، هر نمونهٔ تابع را با جزئیات بیشتری شرح می‌دهیم:

- `name` - نام تابعی که می‌خواهیم فراخوانی شود.
- `description` - شرح نحوهٔ کار تابع. در اینجا مهم است که دقیق و روشن باشید.
- `parameters` - فهرستی از مقادیر و قالبی که می‌خواهید مدل در پاسخ خود تولید کند. آرایهٔ پارامترها از مواردی تشکیل شده است که ویژگی‌های زیر را دارند:
  1.  `type` - نوع داده‌ای که ویژگی‌ها در آن ذخیره می‌شوند.
  1.  `properties` - فهرستی از مقادیر مشخصی که مدل برای پاسخ خود استفاده می‌کند.
      1. `name` - کلید، نام ویژگی‌ای است که مدل در پاسخ قالب‌بندی‌شدهٔ خود استفاده می‌کند؛ برای مثال، `product`.
      1. `type` - نوع دادهٔ این ویژگی؛ برای مثال، `string`.
      1. `description` - شرح ویژگی مشخص.

همچنین یک ویژگی اختیاری به نام `required` وجود دارد که مشخص می‌کند آیا تکمیل فراخوانی تابع به آن ویژگی نیاز دارد یا نه.

### گام ۳ - انجام فراخوانی تابع

پس از تعریف تابع، باید آن را در فراخوانی Responses API بگنجانیم. این کار را با افزودن `tools` به درخواست انجام می‌دهیم. در این مورد، `tools=functions`.

همچنین می‌توان `tool_choice` را روی `auto` تنظیم کرد. یعنی به LLM اجازه می‌دهیم بر اساس پیام کاربر تصمیم بگیرد کدام تابع فراخوانی شود، به‌جای اینکه خودمان آن را تعیین کنیم.

در ادامه، کدی را می‌بینید که در آن `client.responses.create` را فراخوانی می‌کنیم. توجه کنید که چگونه `tools=functions` و `tool_choice="auto"` را تنظیم می‌کنیم تا به LLM اجازه دهیم انتخاب کند چه زمانی توابعی را که در اختیارش گذاشته‌ایم فراخوانی کند:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

پاسخ دریافتی اکنون شامل موردی از نوع `function_call` در `response.output` است که به این شکل دیده می‌شود:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

در اینجا می‌توانیم ببینیم تابع `search_courses` با چه آرگومان‌هایی فراخوانی شده است؛ این آرگومان‌ها در ویژگی `arguments` در پاسخ JSON فهرست شده‌اند.

LLM توانست داده‌هایی را پیدا کند که با آرگومان‌های تابع مطابقت دارند؛ زیرا آن‌ها را از مقداری استخراج کرد که در پارامتر `input` در فراخوانی Responses API ارائه شده بود. در ادامه، مقدار `messages` را یادآوری می‌کنیم:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

همان‌طور که می‌بینید، `student`، `Azure` و `beginner` از `messages` استخراج شدند و به‌عنوان ورودی تابع تعیین شدند. استفاده از توابع به این شکل، راهی عالی برای استخراج اطلاعات از یک درخواست و همچنین ایجاد ساختار برای LLM و فراهم‌کردن قابلیت‌های قابل‌استفادهٔ مجدد است.

در مرحلهٔ بعد، باید ببینیم چطور می‌توانیم از این قابلیت در برنامه‌مان استفاده کنیم.

## ادغام فراخوانی‌های تابع در یک برنامه

پس از آزمایش پاسخ قالب‌بندی‌شده از LLM، می‌توانیم آن را در یک برنامه ادغام کنیم.

### مدیریت جریان

برای ادغام این قابلیت در برنامه‌مان، مراحل زیر را دنبال می‌کنیم:

1. ابتدا، سرویس‌های OpenAI را فراخوانی می‌کنیم و موارد فراخوانی تابع را از پاسخ استخراج می‌کنیم `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. اکنون تابعی را تعریف می‌کنیم که برای دریافت فهرستی از دوره‌ها، Microsoft Learn API را فراخوانی می‌کند:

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

   توجه کنید که اکنون یک تابع واقعی Python ایجاد می‌کنیم که با نام‌های توابع معرفی‌شده در متغیر `functions` مطابقت دارد. همچنین برای دریافت داده‌های موردنیازمان، فراخوانی‌های واقعی به APIهای خارجی انجام می‌دهیم. در این مورد، از Microsoft Learn API برای جست‌وجوی ماژول‌های آموزشی استفاده می‌کنیم.

بسیار خب، متغیرهای `functions` و یک تابع Python متناظر را ایجاد کردیم؛ چطور به LLM بگوییم این دو را به هم نگاشت کند تا تابع Python ما فراخوانی شود؟

1. برای بررسی اینکه آیا باید تابعی در Python فراخوانی کنیم، باید پاسخ LLM را بررسی کنیم و ببینیم آیا موردی از نوع `function_call` در آن وجود دارد یا نه؛ سپس تابع مشخص‌شده را فراخوانی کنیم. در ادامه، روش انجام این بررسی را می‌بینید:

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

   این سه خط تضمین می‌کنند که نام تابع و آرگومان‌ها را استخراج و تابع را فراخوانی کنیم:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   خروجی اجرای کد ما در ادامه آمده است:

   **خروجی**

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

1. اکنون پیام به‌روزشدهٔ `messages` را به LLM می‌فرستیم تا به‌جای پاسخ قالب‌بندی‌شدهٔ JSON از API، پاسخی به زبان طبیعی دریافت کنیم.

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

   **خروجی**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## تکلیف

برای ادامه یادگیری فراخوانی تابع در Azure OpenAI، می‌توانید موارد زیر را بسازید:

- پارامترهای بیشتری برای تابع که ممکن است به یادگیرندگان کمک کند دوره‌های بیشتری پیدا کنند.
- یک فراخوانی تابع دیگر بسازید که اطلاعات بیشتری از یادگیرنده، مانند زبان مادری او، دریافت کند
- مدیریت خطا ایجاد کنید تا وقتی فراخوانی تابع و/یا فراخوانی API هیچ دوره مناسبی را برنمی‌گرداند

راهنمایی: برای دیدن اینکه این داده‌ها در دسترس هستند و از چه طریقی می‌توان به آن‌ها دسترسی داشت، صفحه [مستندات مرجع API یادگیری](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) را دنبال کنید.

## آفرین! مسیر را ادامه دهید

پس از اتمام این درس، برای ادامه ارتقای دانش هوش مصنوعی مولد خود، مجموعه [یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ما را بررسی کنید!

به درس ۱۲ بروید؛ در آنجا بررسی می‌کنیم چگونه [تجربه کاربری را برای برنامه‌های هوش مصنوعی طراحی کنیم](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->