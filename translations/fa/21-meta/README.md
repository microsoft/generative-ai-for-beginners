# ساخت با مدل‌های خانوادهٔ Meta 

## مقدمه 

در این درس به موارد زیر می‌پردازیم: 

- بررسی دو مدل اصلی خانوادهٔ Meta، یعنی Llama 3.1 و Llama 3.2، به‌همراه گزینه‌های جایگزینِ در دسترس که در نمونه‌های کد استفاده شده‌اند (Llama 3.3 و Llama 4) 
- آشنایی با موارد استفاده و سناریوهای هر مدل 
- نمونه‌کدی برای نمایش ویژگی‌های منحصربه‌فرد هر مدل 


## خانوادهٔ مدل‌های Meta 

در این درس، دو مدل از خانوادهٔ Meta یا «گلهٔ Llama» را بررسی می‌کنیم: Llama 3.1 و Llama 3.2. نمونه‌کدهای موجود از پیشنهادهای میزبانی‌شدهٔ Llama 3.3 و Llama 4 استفاده می‌کنند، اما در بازهٔ یادگیری شش‌ماهه‌ای که در ادامه توضیح داده شده، همچنان مسدود هستند.

این مدل‌ها در گونه‌های مختلف عرضه می‌شوند و در [فهرست مدل‌های Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **توجه:** GitHub Models در پایان ژوئیهٔ ۲۰۲۶ بازنشسته شد. در اینجا جزئیات بیشتری دربارهٔ استفاده از [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) برای نمونه‌سازی با مدل‌های هوش مصنوعی آمده است.

> **مانع چرخهٔ عمر (بررسی‌شده در ۱۱ دسامبر ۲۰۲۶):** پیشنهادهای میزبانی‌شدهٔ `Llama-3.3-70B-Instruct` و `Llama-4-Scout-17B-16E-Instruct` که در ادامه استفاده شده‌اند، در تاریخ **۳ فوریهٔ ۲۰۲۷**, و پیش از **۱۱ ژوئن ۲۰۲۷** منقضی می‌شوند. گزینه‌های تولید آن‌ها بدون تغییر می‌مانند، زیرا هیچ جایگزین سازگار از Meta که افق زمانی لازم را داشته باشد تأیید نشده است. برای جزئیات، به [بررسی چرخهٔ عمر ارائه‌دهنده](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)مراجعه کنید. این موضوع به‌معنای بازنشسته‌شدن وزن‌های قابل‌دانلود Llama نیست و همچنین به این معنا نیست که ناشر دیگری جایگزین هم‌ارزی برای این درس Meta باشد.

برای رفع مسدودیت آزمایشگاه میزبانی‌شده، یکی از مسئولان نگهداری باید مسیر میزبانیِ همان ناشر را انتخاب کند که چرخهٔ عمر مستندی دارد: استقرار تأییدشده با محاسبات مدیریت‌شده یا محیط اجرای محلیِ جداگانه‌ای که پشتیبانی می‌شود. پیش از تغییر کد، مجوز Llama، نیازمندی‌های شتاب‌دهنده یا سخت‌افزار محلی، هزینه و رفتارهای فراخوانی ابزار و ورودی تصویر را که در ادامه استفاده شده‌اند بررسی کنید. در برنامهٔ زمان‌بندیِ بررسی‌شده، جایگزینی برای این پیشنهادهای میزبانی‌شده فهرست نشده است؛ به ناشر دیگری تغییر ندهید و فرض نکنید که دانلود وزن‌ها ثابت می‌کند آزمایشگاه میزبانی‌شده همچنان کار می‌کند.

هیچ/مدخل Meta Llama در فهرست Foundry Local که برای این
بررسی شده بود پیدا نشد. هیچ جایگزین Foundry Local یا آزمایشگاه محلیِ فعال برای ابزار و/بینایی ادعا نمی‌شود.
به [ماتریس سازگاری محلی](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

گونه‌های مدل (مطابق آنچه در اصل در این درس پوشش داده شده بود): 
- Llama 3.1 - 70B Instruct (بازنشسته‌شده) 
- Llama 3.1 - 405B Instruct (بازنشسته‌شده) 
- Llama 3.2 - 11B Vision Instruct (بازنشسته‌شده) 
- Llama 3.2 - 90B Vision Instruct (بازنشسته‌شده) 

جایگزین‌های موجودی که در نمونه‌های کد استفاده شده‌اند: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*توجه: گونه‌های Llama 3 که در بالا بررسی شدند، برای حفظ پیشینه باقی مانده‌اند و دیگر در Microsoft Foundry Models موجود نیستند..*

## Llama 3.1 

Llama 3.1 با ۴۰۵ میلیارد پارامتر در دستهٔ مدل‌های زبانی بزرگ متن‌باز قرار می‌گیرد. 

این مدل با ارائهٔ موارد زیر، نسخهٔ پیشین یعنی Llama 3 را ارتقا می‌دهد: 

- پنجرهٔ زمینهٔ بزرگ‌تر؛ ۱۲۸ هزار توکن در برابر ۸ هزار توکن 
- حداکثر توکن‌های خروجی بیشتر؛ ۴۰۹۶ در برابر ۲۰۴۸ 
- پشتیبانی بهتر از زبان‌های مختلف، به‌دلیل افزایش توکن‌های آموزشی 

این ویژگی‌ها به Llama 3.1 امکان می‌دهند هنگام ساخت برنامه‌های هوش مصنوعی مولد، موارد استفادهٔ پیچیده‌تری را مدیریت کند؛ از جمله: 
- فراخوانی بومی تابع — امکان فراخوانی ابزارها و توابع خارجی خارج از گردش‌کار LLM
- عملکرد بهتر RAG — به‌دلیل پنجرهٔ زمینهٔ بزرگ‌تر 
- تولید دادهٔ مصنوعی — امکان ایجاد داده‌های مؤثر برای وظایفی مانند تنظیم دقیق 

### فراخوانی بومی تابع 

Llama 3.1 برای مؤثرترشدن در فراخوانی تابع یا ابزار تنظیم دقیق شده است. همچنین دو ابزار داخلی دارد که مدل می‌تواند بر اساس درخواست کاربر تشخیص دهد به استفاده از آن‌ها نیاز است. این ابزارها عبارت‌اند از: 

- **Brave Search** - می‌توان از آن برای دریافت اطلاعات به‌روز، مانند وضعیت آب‌وهوا، از طریق جست‌وجوی وب استفاده کرد 
- **Wolfram Alpha** - می‌توان از آن برای محاسبات ریاضی پیچیده‌تر استفاده کرد، بنابراین نیازی به نوشتن توابع خودتان نیست. 

همچنین می‌توانید ابزارهای سفارشی خودتان را بسازید تا LLM بتواند آن‌ها را فراخوانی کند. 

در نمونهٔ کد زیر: 

- ابزارهای در دسترس را تعریف می‌کنیم (brave_search, wolfram_alpha) در اعلان سیستم. 
- درخواستی از کاربر می‌فرستیم که دربارهٔ وضعیت آب‌وهوا در شهری مشخص سؤال می‌کند. 
- LLM با فراخوانی ابزار Brave Search پاسخ می‌دهد که به این شکل خواهد بود `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*توجه: این نمونه فقط فراخوانی ابزار را انجام می‌دهد؛ برای دریافت نتایج، باید در صفحهٔ Brave API یک حساب رایگان بسازید و خود تابع را تعریف کنید.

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

با وجود اینکه Llama 3.1 یک LLM است، یکی از محدودیت‌های آن نبودِ چندوجهی‌بودن است؛ یعنی نمی‌تواند از انواع مختلف ورودی، مانند تصویر، به‌عنوان درخواست استفاده کند و به آن‌ها پاسخ دهد. این توانایی یکی از ویژگی‌های اصلی Llama 3.2 است. ویژگی‌های دیگر آن عبارت‌اند از: 

- چندوجهی‌بودن — توانایی ارزیابی درخواست‌های متنی و تصویری 
- گونه‌هایی با اندازهٔ کوچک تا متوسط (11B و 90B) - این ویژگی گزینه‌های استقرار انعطاف‌پذیری فراهم می‌کند، 
- گونه‌های صرفاً متنی (1B و 3B) - این ویژگی امکان استقرار مدل در لبه را فراهم می‌کند / و تأخیر کمی را در دستگاه‌های همراه به ارمغان می‌آورد 

پشتیبانی چندوجهی گامی بزرگ در دنیای مدل‌های متن‌باز به‌شمار می‌رود. نمونه‌کد زیر هم یک تصویر و هم یک درخواست متنی را می‌گیرد تا تصویر را تحلیل کند. از آنجا که Llama 3.2 90B Vision Instruct بازنشسته شده است، در این نمونه از `Llama-4-Scout-17B-16E-Instruct`، یک جایگزین چندوجهیِ بومی و در دسترس استفاده می‌شود. 


### پشتیبانی چندوجهی (مفهوم Llama 3.2؛ نمونه از `Llama-4-Scout-17B-16E-Instruct`)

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

## یادگیری به اینجا ختم نمی‌شود؛ مسیر را ادامه دهید

پس از تکمیل این درس، نگاهی به مجموعهٔ [یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) بیندازید تا دانش خود را در زمینهٔ هوش مصنوعی مولد بیشتر کنید!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->