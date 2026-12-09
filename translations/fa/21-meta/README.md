# ساخت با مدل‌های خانواده Meta

## مقدمه

این درس موارد زیر را پوشش می‌دهد:

- بررسی دو مدل اصلی خانوادهٔ Meta یعنی Llama 3.1 و Llama 3.2، به‌علاوهٔ گزینه‌های جایگزینِ در حال حاضر موجود که در نمونه‌کدها استفاده شده‌اند (Llama 3.3 و Llama 4) 
- درک موارد استفاده و سناریوهای هر مدل 
- نمونه‌کد برای نمایش ویژگی‌های منحصربه‌فرد هر مدل 


## خانواده مدل‌های Meta

در این درس، ۲ مدل از خانوادهٔ Meta یا «گلهٔ Llama» را بررسی می‌کنیم: Llama 3.1 و Llama 3.2. نمونه‌کدهای قابل اجرا از Llama 3.3 و Llama 4 استفاده می‌کنند که در حال حاضر گزینه‌های جایگزین موجود در کاتالوگ Microsoft Foundry Models هستند.

این مدل‌ها در نسخه‌های مختلف عرضه شده و در [کاتالوگ مدل‌های Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) در دسترس هستند.

> **توجه:** GitHub Models در پایان ژوئیهٔ ۲۰۲۶ بازنشسته شد. در اینجا جزئیات بیشتری دربارهٔ استفاده از [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) برای نمونه‌سازی با مدل‌های هوش مصنوعی آمده است.

> **توجه:** نسخه‌های مشخص مدل‌هایی که این درس در ابتدا بر مبنای آن‌ها نوشته شده بود (Llama 3.1 70B/405B Instruct، Llama 3.2 11B/90B Vision Instruct) از آن زمان از فهرست مدل‌های Microsoft Foundry Models بازنشسته شده‌اند. مثال‌های کد زیر از `Llama-3.3-70B-Instruct` و `Llama-4-Scout-17B-16E-Instruct` به‌عنوان جایگزین‌های موجود در حال حاضر در فهرست مدل‌های Microsoft Foundry Models استفاده می‌کنند، بنابراین هنوز هم امروز اجرا می‌شوند.

گونه‌های مدل (همان‌طور که در اصل در این درس پوشش داده شده‌اند): 
- Llama 3.1 - 70B Instruct (بازنشسته) 
- Llama 3.1 - 405B Instruct (بازنشسته) 
- Llama 3.2 - 11B Vision Instruct (بازنشسته) 
- Llama 3.2 - 90B Vision Instruct (بازنشسته) 

گزینه‌های جایگزینِ موجود در حال حاضر که در مثال‌های کد استفاده شده‌اند: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*نکته: گونه‌های Llama 3 که در بالا درباره‌شان بحث شد، برای زمینهٔ تاریخی نگه داشته شده‌اند و دیگر در Microsoft Foundry Models در دسترس نیستند.*

## Llama 3.1

با ۴۰۵ میلیارد پارامتر، Llama 3.1 در دسته مدل‌های منبع‌باز زبان قرار می‌گیرد.

این مدل به‌روزرسانی مدل قبلی Llama 3 است و امکانات زیر را ارائه می‌دهد:

- پنجره متنی بزرگ‌تر - ۱۲۸ هزار توکن در مقابل ۸ هزار توکن
- حداکثر توکن‌های خروجی بزرگ‌تر - ۴۰۹۶ در مقابل ۲۰۴۸
- پشتیبانی چندزبانه بهتر - به دلیل افزایش تعداد توکن‌های آموزش

این‌ها به Llama 3.1 اجازه می‌دهند در ساخت برنامه‌های GenAI کاربردهای پیچیده‌تری را مدیریت کند، شامل:
- فراخوانی تابع بومی - توانایی فراخوانی ابزارها و توابع خارجی خارج از روند LLM
- عملکرد بهتر در RAG - به علت پنجره متنی بزرگ‌تر
- تولید داده‌های مصنوعی - توانایی ایجاد داده‌های مؤثر برای کارهایی مانند تنظیم دقیق مدل

### فراخوانی تابع بومی

Llama 3.1 برای فراخوانی توابع یا ابزارها تنظیم دقیق شده تا مؤثرتر باشد. همچنین دو ابزار داخلی دارد که مدل بر اساس درخواست کاربر تشخیص می‌دهد باید استفاده شوند. این ابزارها عبارتند از:

- **Brave Search** - می‌توان از آن برای دریافت اطلاعات به‌روز مانند وضعیت هوا با انجام جستجوی وب استفاده کرد
- **Wolfram Alpha** - می‌توان برای محاسبات ریاضی پیچیده‌تر از آن استفاده کرد بنابراین نیاز به نوشتن توابع خودتان نیست

همچنین شما می‌توانید ابزارهای سفارشی خود را ایجاد کنید که LLM بتواند آنها را فراخوانی کند.

در نمونه کد زیر:

- ابزارهای در دسترس (brave_search, wolfram_alpha) را در درخواست سیستم تعریف می‌کنیم.
- درخواست کاربر را می‌فرستیم که درباره وضعیت هوا در یک شهر خاص سوال می‌کند.
- LLM با فراخوانی ابزار Brave Search پاسخ خواهد داد که شبیه این است `<|python_tag|>brave_search.call(query="Stockholm weather")`

*توجه: این مثال فقط فراخوانی ابزار را نشان می‌دهد، اگر می‌خواهید نتایج را دریافت کنید باید حساب رایگان در صفحه API Brave ایجاد کرده و خود تابع را تعریف کنید.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2

علیرغم اینکه یک مدل LLM است، یکی از محدودیت‌های Llama 3.1 عدم چندرسانه‌ای بودن آن است. به عبارت دیگر، ناتوانی در استفاده از انواع ورودی مانند تصاویر به‌عنوان درخواست و ارائه پاسخ است. این قابلیت یکی از ویژگی‌های اصلی Llama 3.2 است. این ویژگی‌ها همچنین شامل موارد زیر است:

- چندرسانه‌ای بودن - توانایی ارزیابی همزمان درخواست‌های متنی و تصویری
- نسخه‌های اندازه کوچک تا متوسط (11B و 90B) - این ارائه گزینه‌های استقرار منعطف را فراهم می‌کند،
- نسخه‌های فقط متنی (1B و 3B) - این امکان مدل را برای استقرار روی دستگاه‌های لبه‌ای / موبایل با تأخیر کم فراهم می‌کند

پشتیبانی چندوجهی گامی بزرگ در دنیای مدل‌های متن‌باز به‌شمار می‌رود. نمونه‌کد زیر هم تصویر و هم یک پرامپت متنی را دریافت می‌کند تا تصویری را تحلیل کند. ازآنجاکه Llama 3.2 90B Vision Instruct بازنشسته شده است، این نمونه از `Llama-4-Scout-17B-16E-Instruct` استفاده می‌کند؛ جایگزینی چندوجهی که در حال حاضر به‌صورت بومی در دسترس است. 


### پشتیبانی چندوجهی (مفهوم Llama 3.2؛ مثال از `Llama-4-Scout-17B-16E-Instruct` استفاده می‌کند)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## یادگیری اینجا پایان نمی‌یابد، مسیر را ادامه دهید

پس از اتمام این درس، مجموعه [یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ما را بررسی کنید تا دانش خود را در حوزه هوش مصنوعی مولد ارتقا دهید!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->