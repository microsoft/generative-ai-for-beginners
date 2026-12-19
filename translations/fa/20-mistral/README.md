# ساخت با مدل‌های Mistral 

## مقدمه 

در این درس به این موارد می‌پردازیم: 
- بررسی مدل‌های مختلف Mistral 
- آشنایی با موارد استفاده و سناریوهای هر مدل 
- بررسی نمونه‌کدهایی که ویژگی‌های منحصربه‌فرد هر مدل را نشان می‌دهند. 

## مدل‌های Mistral 

در این درس، ۳ مدل مختلف Mistral را بررسی می‌کنیم: 
**Mistral Large**, **Mistral Small** و **Mistral Nemo**. 

تمرین‌های میزبانی‌شدهٔ Mistral در ادامه، پیش از آنکه بتوان از آن‌ها در بازهٔ بازبینی شش‌ماهه استفاده کرد، به به‌روزرسانی چرخهٔ عمر نیاز دارند. بر اساس بررسی انجام‌شده در **۱۱ دسامبر ۲۰۲۶**, `Mistral-Large-3` در وضعیت پیش‌نمایش است و تاریخ بازنشستگی اعلام‌شده‌ای ندارد، و `mistral-small-2503` از رده خارج شده و در **۱۵ فوریهٔ ۲۰۲۷**. پیش از استقرار، [بازبینی چرخهٔ عمر ارائه‌دهنده](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) را ببینید.

گزینه‌های مدل تولید تا زمانی که جایگزینی سازگار برای Mistral تأیید نشود، بدون تغییر می‌مانند. جایگزین پیشنهادی برای Small، `mistralai-mistral-small-4-119b-2603`، [راهنمای محاسبات مدیریت‌شده](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) همان `/openai/v1/` ساختار درخواست را مستند می‌کند، اما درخواست‌ها باید از یک **نام استقرار**, به‌جای شناسهٔ مدل در کاتالوگ استفاده کنند. یکسان بودن ساختار API، رفتار نمونه‌گیری یا پشتیبانی از این مدل خاص را تا **۱۱ ژوئن ۲۰۲۷**.

برای رفع مانع تمرین میزبانی‌شده، یکی از نگه‌دارندگان باید نسخهٔ مدل Mistral/و الگوی زمان اجرای تأییدشده، سهمیهٔ شتاب‌دهنده برای محاسبات مدیریت‌شده، بودجهٔ استنتاج و شواهد چرخهٔ عمر مربوط به این مسیر میزبانی را فراهم کند. محاسبات مدیریت‌شده بر اساس شتاب‌دهنده‌های تخصیص‌یافته هزینه دارد و مسئولیت‌های فیلترکردن محتوا در آن با پیشنهاد میزبانی‌شدهٔ کنونی متفاوت است؛ فقط برای آنکه نام مدل قدیمی کار کند، آن را راه‌اندازی نکنید. `mistral-large-4-latest` نیز طبق برنامهٔ بررسی‌شده در وضعیت پیش‌نمایش است، بنابراین جایگزینی مستند برای دورهٔ شش‌ماهه محسوب نمی‌شود. تمرین‌های توکن‌ساز NeMo به‌صورت محلی/جدا هستند: بازنشسته‌شدن یک پیشنهاد میزبانی‌شده، فایل‌های توکن‌ساز دانلودشده را بازنشسته نمی‌کند.

کاتالوگ Foundry Local شامل `mistral-nemo-12b-instruct`است. در ۱۱ دسامبر ۲۰۲۶،
نسخهٔ CPU آن را دانلود کردیم، `mistral-nemo-12b-instruct-generic-cpu:1` (حدود
۷ گیگابایت)، و آن را با Foundry Local CLI 0.14.0 و بستهٔ زمان اجرای 2.4.1 آزمایش کردیم. این مدل
به یک درخواست کوتاه پاسخ داد و عبارتی را به اسپانیایی ترجمه کرد. درخواستی که
یک ابزار تابعی را در اختیار مدل گذاشت، با خطای سرور شکست خورد؛ بنابراین در آن نسخه، روی
فراخوانی ابزار به‌صورت محلی با این گونه حساب نکنید. این بررسی‌های کوتاه،
مقایسهٔ Large با/Small یا تمرین کامل بازیابی را تأیید نمی‌کنند. ماتریس
[سازگاری محلی](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
این محدودیت‌های قابلیت و چرخهٔ عمر را جداگانه مشخص می‌کند.

> **توجه:** GitHub Models در پایان ژوئیهٔ ۲۰۲۶ بازنشسته شد؛ بنابراین این درس از Microsoft Foundry Models استفاده می‌کند. در اینجا جزئیات بیشتری دربارهٔ استفاده از [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) برای نمونه‌سازی با مدل‌های هوش مصنوعی آمده است. 


## Mistral Large 3
Mistral Large 3 در حال حاضر مدل پرچم‌دار Mistral است و برای استفادهٔ سازمانی طراحی شده است. در Microsoft Foundry، این مدل با شناسهٔ مدل `Mistral-Large-3`.

> **توجه:** در نسخه‌های پیشین این درس از Mistral Large 2 استفاده می‌شد (`Mistral-large-2407`). آن مدل و جانشینش `Mistral-large-2411` از Microsoft Foundry بازنشسته شده‌اند؛ بنابراین اکنون در نمونه‌ها از Mistral Large 3 استفاده می‌شود.

در مقایسه با نسخه‌های پیشین Mistral Large، این مدل ویژگی‌های زیر را دارد:
-  پنجرهٔ زمینهٔ بزرگ‌تر؛ تا ۲۵۶ هزار توکن
-  وزن‌های باز تحت مجوز Apache 2.0، با استفاده از معماری تنکِ ترکیب متخصصان (MoE) معماری
-  عملکرد قوی چندزبانه؛ زبان‌ها شامل انگلیسی، فرانسوی، آلمانی، اسپانیایی، ایتالیایی، پرتغالی، هلندی، روسی، چینی، ژاپنی، کره‌ای، عربی و هندی هستند.

با این قابلیت‌ها، Mistral Large در این موارد بسیار خوب عمل می‌کند: 
- *تولید افزوده‌شده با بازیابی (RAG)* — به‌دلیل پنجرهٔ زمینهٔ بزرگ‌تر
- *فراخوانی تابع* — این مدل به‌طور بومی از فراخوانی تابع پشتیبانی می‌کند و امکان یکپارچه‌سازی با ابزارها و APIهای خارجی را فراهم می‌سازد. این فراخوانی‌ها را می‌توان هم‌زمان یا یکی پس از دیگری و به‌ترتیب انجام داد. 
- *تولید کد* — این مدل در تولید کد Python، Java، TypeScript و C++ عملکرد خوبی دارد. 

### نمونهٔ RAG با استفاده از Mistral Large 3 

در این نمونه، از Mistral Large 3 برای اجرای الگوی RAG روی یک سند متنی استفاده می‌کنیم. پرسش به زبان کره‌ای نوشته شده و دربارهٔ فعالیت‌های نویسنده پیش از ورود به دانشگاه است. 

این نمونه از نسخهٔ `text-embedding-3-small` (Azure `1`) برای ایجاد embeddingهای سند و پرسش استفاده می‌کند. یک **embedding** فهرستی از اعداد است که معنای متن را بازنمایی می‌کند؛ FAISS این فهرست‌ها را برای یافتن بخش‌های مشابه جست‌وجو می‌کند. این کار جایگزین پیشنهاد میزبانی‌شدهٔ Cohere `embed-v-4-0` می‌شود که در **۱ ژوئن ۲۰۲۷**, بازنشسته می‌شود، بی‌آنکه تمرین تولید با Mistral تغییر کند.

مدل embedding را در همان منبع Foundry مستقر کنید و مقدار `AZURE_INFERENCE_EMBEDDINGS_MODEL` را روی نام استقرار آن تنظیم کنید. کل سلول بازیابی را دوباره اجرا کنید تا **همهٔ** بردارهای سند و پرس‌وجو دوباره تولید و نمایه بازسازی شود. حتی اگر دو مدل تعداد مقادیر یکسانی تولید کنند، بردارهای آن‌ها جایگزین‌پذیر نیستند. این تغییر embedding مانع چرخهٔ عمر مدل تولید Mistral را برطرف نمی‌کند.

نمونه‌ها با استفاده از `openai` بستهٔ Python (`pip install openai`) از طریق نقطهٔ پایانی سازگار با OpenAI در منبع Foundry، با Microsoft Foundry Models فراخوانی انجام می‌دهند `/openai/v1/` . 

درخواست ارسالی به مدل Mistral هم پرسش‌ها و هم بخش‌های بازیابی‌شده‌ای را در بر می‌گیرد که به پرسش شباهت دارند. سپس مدل پاسخی به زبان طبیعی ارائه می‌کند. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small مدل دیگری از خانوادهٔ مدل‌های Mistral در ردهٔ برتر/سازمانی است. همان‌طور که از نامش پیداست، این مدل یک مدل زبانی کوچک (SLM)است. مزیت‌های استفاده از Mistral Small عبارت‌اند از: 
- صرفه‌جویی در هزینه در مقایسه با مدل‌های زبانی بزرگ Mistral مانند Mistral Large و NeMo — کاهش قیمت ۸۰درصدی
- تأخیر کم — پاسخ‌گویی سریع‌تر در مقایسه با مدل‌های زبانی بزرگ Mistral
- انعطاف‌پذیری — امکان استقرار در محیط‌های مختلف با محدودیت کمتر در منابع موردنیاز. 


Mistral Small برای این موارد بسیار مناسب است: 
- کارهای متنی مانند خلاصه‌سازی، تحلیل احساسات و ترجمه. 
- برنامه‌هایی که به‌دلیل مقرون‌به‌صرفه‌بودن آن، درخواست‌های مکرری دریافت می‌کنند 
- کارهای کدنویسی کم‌تأخیر مانند بازبینی و پیشنهاد کد 

> **مانع چرخهٔ عمر:** `mistral-small-2503` در **۹ اکتبر ۲۰۲۶** منسوخ شد و در **۱۵ فوریهٔ ۲۰۲۷**. بازنشسته می‌شود. برای این تمرین استقرار جدیدی را آغاز نکنید. برنامهٔ [بازنشستگی مدل‌های Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)را بررسی کنید؛ جایگزین باید هدف این مقایسه دربارهٔ Mistral را حفظ کند و قرارداد API آن تأیید شده باشد.

## مقایسهٔ Mistral Small و Mistral Large 

برای نشان‌دادن تفاوت تأخیر بین Mistral Small و Large، سلول‌های زیر را اجرا کنید. 

باید تفاوتی در زمان پاسخ‌گویی، حدود ۳ تا ۵ ثانیه، ببینید. همچنین به طول و سبک پاسخ‌ها برای یک درخواست یکسان توجه کنید.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo مدلی باز است که تحت مجوز Apache 2.0 منتشر شده است. 

این مدل نسخهٔ بهبودیافته‌ای از مدل زبانی بزرگ متن‌باز پیشین Mistral، یعنی Mistral 7B، به‌شمار می‌رود. 

برخی دیگر از ویژگی‌های مدل NeMo عبارت‌اند از: 

- *توکن‌سازی کارآمدتر:* این مدل به‌جای tiktoken که کاربرد رایج‌تری دارد، از توکن‌ساز Tekken استفاده می‌کند. این کار عملکرد بهتری را برای زبان‌ها و کدهای بیشتری فراهم می‌کند. 

- *تنظیم دقیق:* مدل پایه برای تنظیم دقیق در دسترس است. این امکان برای موارد استفاده‌ای که ممکن است به تنظیم دقیق نیاز داشته باشند، انعطاف‌پذیری بیشتری فراهم می‌کند. 

- *فراخوانی تابع:* Mistral، NeMo را برای فراخوانی تابع آموزش داده است؛ یعنی مدل می‌تواند از کد شما بخواهد ابزاری را اجرا کند. زمان اجرای شما نیز باید از فراخوانی ابزار پشتیبانی کند. در این بازبینی، Foundry Local درخواست استفاده از ابزار تابعی را برای گونهٔ CPU مدل NeMo رد کرد؛ پس ابتدا پیکربندی خودتان را آزمایش کنید.


### مقایسهٔ توکن‌سازها 

در این نمونه بررسی می‌کنیم که Mistral NeMo در مقایسه با Mistral Large چگونه توکن‌سازی را انجام می‌دهد. 

هر دو نمونه از یک درخواست استفاده می‌کنند. Mistral NeMo توکن‌ساز Tekken را معرفی کرد که در مقایسه با توکن‌ساز قدیمی‌تر SentencePiece، مورد استفاده در نسخه‌های پیشین Mistral Large، به توکن‌های کمتری نیاز دارد. Mistral Large 3 نیز اکنون از Tekken استفاده می‌کند؛ بنابراین باید ببینید که هر دو نمونه تعداد توکن یکسانی برمی‌گردانند. 

> **توجه:** دیگر مدل Mistral NeMo در کاتالوگ مدل Microsoft Foundry ارائه نمی‌شود. نمونه‌های توکن‌سازی زیر به‌صورت محلی با `mistral-common` بسته اجرا می‌شوند؛ این بسته فایل توکن‌ساز هر مدل را از Hugging Face دانلود می‌کند، بنابراین به استقرار مدل یا کلید API نیاز ندارند.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## یادگیری اینجا متوقف نمی‌شود؛ مسیر را ادامه دهید

پس از اتمام این درس، مجموعهٔ [یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ما را ببینید تا دانش خود را دربارهٔ هوش مصنوعی مولد بیشتر کنید!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->