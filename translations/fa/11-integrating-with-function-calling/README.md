# ادغام با فراخوانی تابع

[![ادغام با فراخوانی تابع](../../../translated_images/fa/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

تا اینجا در درس‌های قبلی مطالب زیادی آموخته‌اید. بااین‌حال، می‌توانیم باز هم بهتر عمل کنیم. از جمله مواردی که می‌توانیم بهبود دهیم، داشتن قالبی سازگارتر برای پاسخ است تا کار با آن در مراحل بعد آسان‌تر شود. همچنین ممکن است بخواهیم داده‌هایی از منابع دیگر اضافه کنیم تا برنامه‌مان را غنی‌تر کنیم.

این فصل به بررسی مشکلاتی می‌پردازد که در بالا به آن‌ها اشاره شد.

## مقدمه

در این درس موارد زیر را بررسی می‌کنیم:

- توضیح می‌دهیم فراخوانی تابع چیست و چه کاربردهایی دارد.
- ایجاد یک فراخوانی تابع با استفاده از Azure OpenAI.
- نحوه ادغام فراخوانی تابع در یک برنامه.

## اهداف یادگیری

در پایان این درس می‌توانید:

- هدف از استفاده از فراخوانی تابع را توضیح دهید.
- فراخوانی تابع را با استفاده از سرویس Azure OpenAI راه‌اندازی کنید.
- برای کاربرد موردنظر برنامه‌تان، فراخوانی‌های تابع مؤثری طراحی کنید.

## سناریو: بهبود چت‌باتمان با توابع

در این درس می‌خواهیم برای استارتاپ آموزشی‌مان قابلیتی بسازیم که به کاربران اجازه می‌دهد با استفاده از یک چت‌بات، دوره‌های فنی را پیدا کنند. دوره‌هایی را پیشنهاد می‌کنیم که با سطح مهارت، نقش فعلی و فناوری موردعلاقهٔ کاربران تناسب داشته باشند.

برای تکمیل این سناریو، ترکیبی از موارد زیر را به کار می‌گیریم:

- `Azure OpenAI` برای ایجاد تجربهٔ گفت‌وگو برای کاربر.
- `Microsoft Learn Catalog API` برای کمک به کاربران در یافتن دوره‌ها بر اساس درخواستشان.
- `Function Calling` برای دریافت پرس‌وجوی کاربر و ارسال آن به یک تابع جهت انجام درخواست API.

برای شروع، بیایید ابتدا ببینیم چرا باید از فراخوانی تابع استفاده کنیم:

## چرا فراخوانی تابع؟

پیش از فراخوانی تابع، پاسخ‌های یک LLM ساختارمند و سازگار نبودند. توسعه‌دهندگان مجبور بودند کدهای اعتبارسنجی پیچیده‌ای بنویسند تا مطمئن شوند می‌توانند هر نوع پاسخ را مدیریت کنند. کاربران نمی‌توانستند پاسخ پرسش‌هایی مانند «آب‌وهوای فعلی استکهلم چطور است؟» را دریافت کنند. دلیلش این بود که مدل‌ها به داده‌هایی محدود بودند که تا زمان آموزش در اختیارشان قرار داشت.

فراخوانی تابع قابلیتی در سرویس Azure OpenAI است که محدودیت‌های زیر را برطرف می‌کند:

- **قالب پاسخ سازگار**. اگر بتوانیم قالب پاسخ را بهتر کنترل کنیم، می‌توانیم آن را آسان‌تر به سامانه‌های دیگر در مراحل بعدی متصل کنیم.
- **داده‌های خارجی**. امکان استفاده از داده‌های منابع دیگر برنامه در بستر گفت‌وگو.

## نمایش مشکل از طریق یک سناریو

> پیشنهاد می‌کنیم از [دفترچهٔ یادداشتِ همراه](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) استفاده کنید، اگر می‌خواهید سناریوی زیر را اجرا کنید. همچنین می‌توانید فقط مطالب را دنبال کنید؛ در اینجا می‌خواهیم مشکلی را نشان دهیم که توابع می‌توانند به حل آن کمک کنند.

بیایید نمونه‌ای را ببینیم که مشکل قالب پاسخ را نشان می‌دهد:

فرض کنید می‌خواهیم پایگاهی از داده‌های دانش‌آموزان ایجاد کنیم تا بتوانیم دورهٔ مناسب را به آن‌ها پیشنهاد دهیم. در ادامه دو توصیف از دانش‌آموزانی داریم که داده‌های بسیار مشابهی در آن‌ها آمده است.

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

   در ادامه کدی به زبان Python برای پیکربندی اتصال به Azure OpenAI آمده است. از آنجا که از نقطهٔ پایانی v1 استفاده می‌کنیم، فقط کافی است `api_key` و `base_url` (نیازی نیست `api_version` لازم است).

1. ایجاد دو توصیف دانش‌آموز با استفاده از متغیرها `student_1_description` و `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   می‌خواهیم توصیف‌های دانش‌آموزان بالا را برای تجزیه‌وتحلیل داده‌ها به یک LLM ارسال کنیم. بعداً می‌توان از این داده‌ها در برنامه‌مان استفاده کرد و آن‌ها را به یک API فرستاد یا در پایگاه داده ذخیره کرد.

1. بیایید دو پرامپت یکسان ایجاد کنیم که در آن‌ها به LLM می‌گوییم به چه اطلاعاتی علاقه‌مندیم:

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

   پرامپت‌های بالا به LLM دستور می‌دهند اطلاعات را استخراج کند و پاسخ را در قالب JSON برگرداند.

1. پس از تنظیم پرامپت‌ها و اتصال به Azure OpenAI، اکنون پرامپت‌ها را با استفاده از `client.responses.create`ارسال می‌کنیم. پرامپت را در `input` متغیر ذخیره می‌کنیم و نقش را به `user`اختصاص می‌دهیم. این کار برای شبیه‌سازی پیامی است که کاربر در حال نوشتن آن برای یک چت‌بات است.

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

اکنون می‌توانیم هر دو درخواست را به LLM بفرستیم و پاسخ دریافتی را به این شکل پیدا و بررسی کنیم `openai_response1.output_text`.

1. در نهایت، می‌توانیم با فراخوانی `json.loads`:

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

   با وجود یکسان بودن پرامپت‌ها و شباهت توصیف‌ها، می‌بینیم که مقادیر ویژگی `Grades` با قالب‌های متفاوتی ارائه می‌شوند؛ برای نمونه گاهی قالب `3.7` یا `3.7 GPA` را دریافت می‌کنیم.

   این نتیجه به این دلیل است که LLM داده‌های بدون ساختار را در قالب پرامپت نوشتاری دریافت می‌کند و خودش نیز داده‌هایی بدون ساختار برمی‌گرداند. باید قالبی ساختارمند داشته باشیم تا بدانیم هنگام ذخیره‌سازی یا استفاده از این داده‌ها، چه چیزی را انتظار داشته باشیم.

پس چگونه مشکل قالب‌بندی را حل کنیم؟ با استفاده از فراخوانی تابع می‌توانیم مطمئن شویم که داده‌هایی ساختارمند دریافت می‌کنیم. هنگام استفاده از فراخوانی تابع، LLM در واقع هیچ تابعی را فراخوانی یا اجرا نمی‌کند. در عوض، ساختاری ایجاد می‌کنیم تا LLM در پاسخ‌هایش از آن پیروی کند. سپس از آن پاسخ‌های ساختارمند استفاده می‌کنیم تا بدانیم در برنامه‌هایمان کدام تابع را اجرا کنیم.

![جریان تابع](../../../translated_images/fa/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

سپس می‌توانیم خروجی تابع را بگیریم و دوباره برای LLM بفرستیم. پس از آن، LLM با استفاده از زبان طبیعی به پرس‌وجوی کاربر پاسخ می‌دهد.

## موارد استفاده از فراخوانی تابع

موارد استفادهٔ گوناگونی وجود دارد که در آن‌ها فراخوانی تابع می‌تواند برنامه‌تان را بهبود دهد، از جمله:

- **فراخوانی ابزارهای خارجی**. چت‌بات‌ها در پاسخ‌گویی به پرسش‌های کاربران بسیار خوب عمل می‌کنند. با استفاده از فراخوانی تابع، چت‌بات‌ها می‌توانند پیام‌های کاربران را برای انجام کارهای مشخص به کار بگیرند. برای مثال، دانش‌آموزی می‌تواند از چت‌بات بخواهد: «برای استاد من ایمیلی بفرست و بگو که برای این موضوع به کمک بیشتری نیاز دارم». این کار می‌تواند تابعی را فراخوانی کند که `send_email(to: string, body: string)`

- **ایجاد پرس‌وجوهای API یا پایگاه داده**. کاربران می‌توانند با زبان طبیعی اطلاعاتی پیدا کنند که به یک پرس‌وجو یا درخواست API با قالب‌بندی مناسب تبدیل می‌شود. برای مثال، معلمی می‌تواند بپرسد: «کدام دانش‌آموزان تکلیف قبلی را انجام داده‌اند؟» و این درخواست می‌تواند تابعی با نام `get_completed(student_name: string, assignment: int, current_status: string)`

- **ایجاد داده‌های ساختارمند**. کاربران می‌توانند بلوکی از متن یا CSV را به LLM بدهند تا اطلاعات مهم آن را استخراج کند. برای مثال، دانش‌آموزی می‌تواند مقاله‌ای از ویکی‌پدیا دربارهٔ توافق‌نامه‌های صلح را به فلش‌کارت‌های هوش مصنوعی تبدیل کند. این کار را می‌توان با استفاده از تابعی به نام `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## ایجاد نخستین فراخوانی تابع

فرایند ایجاد فراخوانی تابع شامل ۳ مرحلهٔ اصلی است:

1. **فراخوانی** Responses API با فهرستی از توابع شما، (ابزارها) و یک پیام از کاربر.
2. **خواندن** پاسخ مدل برای انجام یک کار؛ یعنی اجرای تابع یا فراخوانی API.
3. **ارسال** درخواستی دیگر به Responses API، همراه با پاسخ تابع، تا از آن اطلاعات برای ایجاد پاسخی به کاربر استفاده شود.

![جریان LLM](../../../translated_images/fa/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### مرحلهٔ ۱ - ایجاد پیام‌ها

نخستین گام، ایجاد پیام کاربر است. می‌توان این پیام را به‌صورت پویا از مقدار یک ورودی متنی گرفت یا در اینجا مقداری برایش تعیین کرد. اگر نخستین بار است که با Responses API کار می‌کنید، باید `role` و `content` پیام را تعریف کنیم.

مقدار `role` می‌تواند یکی از این‌ها باشد: `system` (تعریف قوانین), `assistant` (برای مدل،) یا `user` (برای کاربر نهایی)باشد. برای فراخوانی تابع، آن را به‌صورت `user` و یک پرسش نمونه تعیین می‌کنیم.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

با تعیین نقش‌های مختلف، برای LLM روشن می‌شود که آیا سیستم چیزی می‌گوید یا کاربر؛ این کار به ساخت سابقهٔ گفت‌وگویی کمک می‌کند که LLM بتواند بر اساس آن ادامه دهد.

### مرحلهٔ ۲ - ایجاد توابع

در مرحلهٔ بعد، یک تابع و پارامترهای آن را تعریف می‌کنیم. در اینجا فقط از یک تابع به نام `search_courses` استفاده می‌کنیم، اما می‌توانید چندین تابع ایجاد کنید.

> **مهم** : توابع در پیام سیستم به LLM گنجانده می‌شوند و بخشی از تعداد توکن‌های در دسترس شما را مصرف می‌کنند.

در ادامه، توابع را به‌صورت آرایه‌ای از موارد ایجاد می‌کنیم. هر مورد، ابزاری با قالب تخت Responses API است که ویژگی‌های `type`, `name`, `description` و `parameters`:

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

در ادامه هر نمونه از تابع را با جزئیات بیشتری شرح می‌دهیم:

- `name` - نام تابعی که می‌خواهیم فراخوانی شود.
- `description` - این توضیحی است دربارهٔ نحوهٔ کار تابع. در اینجا مهم است که دقیق و روشن باشید.
- `parameters` - فهرستی از مقادیر و قالبی که می‌خواهید مدل در پاسخ خود تولید کند. آرایهٔ پارامترها از مواردی تشکیل شده که هرکدام ویژگی‌های زیر را دارند:
  1.  `type` - نوع داده‌ای که ویژگی‌ها با آن ذخیره می‌شوند.
  1.  `properties` - فهرستی از مقادیر مشخصی که مدل در پاسخ خود به کار می‌گیرد.
      1. `name` - کلید، نام ویژگی‌ای است که مدل در پاسخ قالب‌بندی‌شدهٔ خود به کار می‌برد؛ برای مثال، `product`.
      1. `type` - نوع دادهٔ این ویژگی؛ برای مثال، `string`.
      1. `description` - توضیحی دربارهٔ ویژگی مشخص.

همچنین ویژگی اختیاری `required` وجود دارد؛ ویژگی required برای تکمیل فراخوانی تابع لازم است.

### مرحلهٔ ۳ - انجام فراخوانی تابع

پس از تعریف تابع، باید آن را در فراخوانی Responses API بگنجانیم. این کار را با افزودن `tools` به درخواست انجام می‌دهیم. در این مورد `tools=functions`.

همچنین می‌توان `tool_choice` را روی `auto`تنظیم کرد. یعنی اجازه می‌دهیم LLM بر اساس پیام کاربر تصمیم بگیرد کدام تابع فراخوانی شود، به‌جای اینکه خودمان آن را تعیین کنیم.

در ادامه کدی آمده است که در آن `client.responses.create`را فراخوانی می‌کنیم؛ توجه کنید که چگونه `tools=functions` و `tool_choice="auto"` را تنظیم می‌کنیم و به این ترتیب به LLM اجازه می‌دهیم هنگام فراخوانی توابعی که در اختیارش می‌گذاریم، خودش انتخاب کند:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

اکنون پاسخ دریافتی شامل یک مورد `function_call` در `response.output` است که به این شکل است:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

در اینجا می‌بینیم که تابع `search_courses` فراخوانی شده و با چه آرگومان‌هایی، همان‌طور که در ویژگی `arguments` در پاسخ JSON آمده است.

نتیجه این است که LLM توانسته هنگام استخراج داده از مقداری که به پارامتر `input` در فراخوانی Responses API داده شده، اطلاعاتی را پیدا کند که با آرگومان‌های تابع مطابقت دارند. در ادامه یادآوری‌ای از مقدار `messages` می‌بینید:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

همان‌طور که می‌بینید، `student`, `Azure` و `beginner` از `messages` استخراج و به‌عنوان ورودی تابع تنظیم شدند. استفاده از توابع به این شکل، راهی عالی برای استخراج اطلاعات از یک پرامپت است و در عین حال به LLM ساختار می‌دهد و قابلیت‌های قابل‌استفادهٔ مجدد فراهم می‌کند.

در مرحلهٔ بعد باید ببینیم چگونه می‌توانیم از این قابلیت در برنامه‌مان استفاده کنیم.

## ادغام فراخوانی تابع در یک برنامه

پس از آزمایش پاسخ قالب‌بندی‌شده از LLM، اکنون می‌توانیم آن را در یک برنامه ادغام کنیم.

### مدیریت جریان کار

برای ادغام این قابلیت در برنامه‌مان، مراحل زیر را دنبال می‌کنیم:

1. ابتدا، بیایید درخواستی را به سرویس‌های OpenAI بفرستیم و موارد فراخوانی تابع را از پاسخ استخراج کنیم `output`.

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

   توجه کنید که اکنون یک تابع واقعی در Python ایجاد می‌کنیم که با نام‌های تابع معرفی‌شده در متغیر `functions` مطابقت دارد. همچنین برای دریافت داده‌های موردنیازمان، درخواست‌های واقعی به APIهای خارجی می‌فرستیم. در این مورد، برای جست‌وجوی ماژول‌های آموزشی از Microsoft Learn API استفاده می‌کنیم.

خب، پس `functions` متغیرها و یک تابع متناظر در Python را ایجاد کردیم؛ چگونه به LLM بگوییم این دو را به هم مرتبط کند تا تابع Python ما فراخوانی شود؟

1. برای بررسی اینکه آیا باید تابعی در Python فراخوانی کنیم، باید پاسخ LLM را بررسی کنیم و ببینیم آیا یک مورد `function_call` در آن وجود دارد یا نه؛ سپس تابع مشخص‌شده را فراخوانی کنیم. در ادامه می‌بینید که چگونه بررسی یادشده را انجام دهید:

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

   با این سه خط، نام تابع و آرگومان‌ها را استخراج و تابع را فراخوانی می‌کنیم:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   در ادامه خروجی اجرای کد ما آمده است:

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

1. اکنون پیام به‌روزشدهٔ `messages` را به LLM می‌فرستیم تا به‌جای پاسخی با قالب JSON مربوط به API، پاسخی به زبان طبیعی دریافت کنیم.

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

- پارامترهای بیشتری برای تابع که شاید به یادگیرندگان کمک کند دوره‌های بیشتری پیدا کنند.
- فراخوانی تابع دیگری بسازید که اطلاعات بیشتری از یادگیرنده، مانند زبان مادری او، دریافت کند
- مدیریت خطا را ایجاد کنید تا وقتی فراخوانی تابع و/یا فراخوانی API هیچ دوره مناسبی را برنمی‌گرداند، خطا مدیریت شود

راهنمایی: صفحه [مستندات مرجع Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) را دنبال کنید تا ببینید این داده‌ها کجا و چگونه در دسترس هستند.

## آفرین! سفر را ادامه دهید

پس از تکمیل این درس، نگاهی به مجموعه [یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) بیندازید تا دانش خود را درباره هوش مصنوعی مولد بیشتر ارتقا دهید!

به درس ۱۲ بروید؛ در آنجا بررسی می‌کنیم که چگونه [تجربه کاربری برنامه‌های هوش مصنوعی را طراحی کنیم](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->