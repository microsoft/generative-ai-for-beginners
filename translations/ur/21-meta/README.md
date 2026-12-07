# میٹا فیملی ماڈلز کے ساتھ تعمیر 

## تعارف 

یہ سبق درج ذیل موضوعات کا احاطہ کرے گا: 

- میٹا فیملی کے دو اہم ماڈلز — Llama 3.1 اور Llama 3.2 — اور کوڈ کے نمونوں میں استعمال ہونے والے فی الحال دستیاب متبادل ماڈلز (Llama 3.3 اور Llama 4) کا جائزہ
- ہر ماڈل کے استعمال کے طریقوں اور منظرناموں کو سمجھنا
- ہر ماڈل کی منفرد خصوصیات دکھانے کے لیے کوڈ کا نمونہ 


## میٹا فیملی آف ماڈلز 

اس سبق میں، ہم Meta خاندان یا "Llama Herd" کے 2 ماڈلز کا جائزہ لیں گے—Llama 3.1 اور Llama 3.2۔ قابلِ اجرا کوڈ کی مثالوں میں Llama 3.3 اور Llama 4 استعمال کیے گئے ہیں، جو فی الحال Microsoft Foundry Models کیٹلاگ میں دستیاب متبادل ہیں۔

یہ ماڈلز مختلف اقسام میں دستیاب ہیں اور [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) میں دستیاب ہیں۔

> **Note:** GitHub Models جولائی 2026 کے آخر میں ریٹائر ہو گیا تھا۔ AI ماڈلز کے ساتھ پروٹوٹائپ بنانے کے لیے [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) استعمال کرنے کے بارے میں مزید تفصیلات یہاں ہیں۔

> **نوٹ:** ماڈل کے وہ مخصوص ورژن جن کے لیے یہ سبق اصل میں لکھا گیا تھا (Llama 3.1 70B/405B Instruct، Llama 3.2 11B/90B Vision Instruct) اب Microsoft Foundry Models کیٹلاگ سے ریٹائر ہو چکے ہیں۔ ذیل میں کوڈ کی مثالوں میں `Llama-3.3-70B-Instruct` اور `Llama-4-Scout-17B-16E-Instruct` کو Microsoft Foundry Models کیٹلاگ میں فی الحال دستیاب متبادلات کے طور پر استعمال کیا گیا ہے، اس لیے یہ آج بھی چلتی ہیں۔

ماڈل کی اقسام (جیسا کہ اصل میں اس سبق میں شامل تھیں): 
- Llama 3.1 - 70B Instruct (ریٹائرڈ) 
- Llama 3.1 - 405B Instruct (ریٹائرڈ) 
- Llama 3.2 - 11B Vision Instruct (ریٹائرڈ) 
- Llama 3.2 - 90B Vision Instruct (ریٹائرڈ) 

فی الحال کوڈ کی مثالوں میں استعمال ہونے والے دستیاب متبادل: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*نوٹ: اوپر زیرِ بحث Llama 3 کے مختلف ورژنز تاریخی تناظر کے لیے برقرار رکھے گئے ہیں اور اب Microsoft Foundry Models میں دستیاب نہیں ہیں۔*

## لاما 3.1 

405 ارب پیرامیٹرز کے ساتھ، لاما 3.1 اوپن سورس LLM زمرے میں آتا ہے۔ 

یہ ماڈل پہلے کے ورژن لاما 3 کی اپگریڈ ہے اور یہ خصوصیات پیش کرتا ہے: 

- بڑا کانٹیکسٹ ونڈو - 128k ٹوکنز بمقابلہ 8k ٹوکنز 
- زیادہ زیادہ آؤٹ پٹ ٹوکنز - 4096 بمقابلہ 2048 
- بہتر کثیرالزبانی سپورٹ - تربیتی ٹوکنز میں اضافے کی بدولت 

یہ لاما 3.1 کو زیادہ پیچیدہ استعمال کے کیسز سنبھالنے کے قابل بناتے ہیں، جن میں شامل ہیں: 
- نیٹو فنکشن کالنگ - LLM ورک فلو کے باہر بیرونی ٹولز اور فنکشن بلانے کی صلاحیت
- بہتر RAG کارکردگی - زیادہ کانٹیکسٹ ونڈو کی وجہ سے 
- مصنوعی ڈیٹا کی تیاری - جیسے کہ فائن ٹیوننگ کے کام کے لیے موثر ڈیٹا بنانا 

### نیٹو فنکشن کالنگ 

لاما 3.1 کو فنکشن یا ٹول کالز کرنے کے لیے زیادہ مؤثر بنانے کے لیے فائن ٹیون کیا گیا ہے۔ اس میں دو بلٹ ان ٹولز بھی شامل ہیں جنہیں ماڈل صارف کے پرامپٹ کی بنیاد پر استعمال کرنے کی ضرورت کو پہچان سکتا ہے۔ یہ ٹولز یہ ہیں: 

- **Brave Search** - تازہ ترین معلومات حاصل کرنے کے لیے ویب سرچ انجام دینے کے قابل، مثلاً موسم وغیرہ 
- **Wolfram Alpha** - زیادہ پیچیدہ ریاضیاتی حسابات کے لیے استعمال کیا جا سکتا ہے تاکہ اپنے فنکشنز لکھنے کی ضرورت نہ ہو۔ 

آپ اپنے خود کے کسٹم ٹولز بھی بنا سکتے ہیں جنہیں LLM کال کر سکتا ہے۔ 

نیچے دیے گئے کوڈ مثال میں: 

- ہم دستیاب ٹولز (brave_search، wolfram_alpha) کو سسٹم پرامپٹ میں تعریف کرتے ہیں۔ 
- ایک صارف کا پرامپٹ بھیجیں جو کسی مخصوص شہر کے موسم کے بارے میں سوال کرتا ہے۔ 
- LLM Brave Search ٹول کے لیے ایک ٹول کال کے ساتھ جواب دے گا جو اس طرح نظر آئے گا `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*نوٹ: یہ مثال صرف ٹول کال کرتی ہے، اگر آپ نتائج حاصل کرنا چاہتے ہیں تو آپکو Brave API صفحہ پر ایک مفت اکاؤنٹ بنانا اور فنکشن خود تعریف کرنا ہوگا۔*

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

## لاما 3.2 

لاما 3.1 ایک LLM ہونے کے باوجود، اس کی ایک حد اس کی کثیر النوعیت کی کمی ہے۔ یعنی، مختلف اقسام کی ان پٹ جیسے تصاویر کو پرامپٹ کے طور پر استعمال کرنے اور جوابات فراہم کرنے کی صلاحیت نہ ہونا۔ یہ صلاحیت لاما 3.2 کی ایک اہم خصوصیت ہے۔ ان خصوصیات میں شامل ہیں: 

- کثیر النوعیت - ٹیکسٹ اور تصویر دونوں کو پرامپٹ کے طور پر پرکھنے کی صلاحیت 
- چھوٹے سے درمیانے سائز کے مختلف ورژن (11B اور 90B) - یہ لچکدار تعیناتی کے اختیارات فراہم کرتا ہے، 
- صرف ٹیکسٹ والے ورژن (1B اور 3B) - یہ ماڈل کو ایج/موبائل ڈیوائسز پر تعینات کرنے اور کم تاخیر فراہم کرنے کی اجازت دیتا ہے 

ملٹی موڈل سپورٹ اوپن سورس ماڈلز کی دنیا میں ایک بڑا قدم ہے۔ ذیل میں دیا گیا کوڈ کی مثال تصویر کا تجزیہ حاصل کرنے کے لیے تصویر اور متنی پرامپٹ دونوں استعمال کرتی ہے۔ چونکہ Llama 3.2 90B Vision Instruct کو ریٹائر کر دیا گیا ہے، اس لیے مثال میں `Llama-4-Scout-17B-16E-Instruct` استعمال کیا گیا ہے، جو اس وقت دستیاب ایک مقامی طور پر ملٹی موڈل متبادل ہے۔ 


### کثیر الوسائط معاونت (Llama 3.2 کا تصور؛ مثال میں `Llama-4-Scout-17B-16E-Instruct` استعمال ہوتا ہے)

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

## سیکھنا یہاں نہیں رکتا، سفر جاری رکھیں

اس سبق کو مکمل کرنے کے بعد، ہماری [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) دیکھیں تاکہ اپنی جنریٹیو AI کی معلومات میں مزید بہتری لائیں!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->