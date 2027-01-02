# Meta فیملی ماڈلز کے ساتھ تعمیر 

## تعارف 

اس سبق میں یہ موضوعات شامل ہوں گے: 

- Meta فیملی کے دو اہم ماڈلز—Llama 3.1 اور Llama 3.2—اور کوڈ کے نمونوں میں استعمال ہونے والے فی الحال دستیاب متبادل ماڈلز کا جائزہ لینا (Llama 3.3 اور Llama 4) 
- ہر ماڈل کے استعمالات اور منظرناموں کو سمجھنا 
- ہر ماڈل کی منفرد خصوصیات دکھانے کے لیے کوڈ کا نمونہ 


## Meta ماڈلز کی فیملی 

اس سبق میں، ہم Meta فیملی یا ”Llama Herd“ کے 2 ماڈلز—Llama 3.1 اور Llama 3.2—کا جائزہ لیں گے۔ موجودہ کوڈ مثالوں میں ہوسٹ کردہ Llama 3.3 اور Llama 4 کی پیشکشیں استعمال کی گئی ہیں، لیکن یہ ذیل میں بیان کردہ چھ ماہ کی سیکھنے کی مدت کے دوران دستیاب نہیں ہوں گی۔

یہ ماڈلز مختلف اقسام میں دستیاب ہیں اور یہاں ملتے ہیں: [Microsoft Foundry Models کی کیٹلاگ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **نوٹ:** GitHub Models کو جولائی 2026 کے اختتام پر بند کر دیا گیا تھا۔ استعمال کے بارے میں مزید تفصیلات یہاں ہیں: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) کے ذریعے AI ماڈلز کے ساتھ پروٹوٹائپ بنانے کے لیے۔

> **لائف سائیکل کی رکاوٹ (11 دسمبر 2026 کو جانچ کی گئی):** ذیل میں استعمال ہونے والی ہوسٹ کردہ `Llama-3.3-70B-Instruct` اور `Llama-4-Scout-17B-16E-Instruct` پیشکشیں بند ہو جائیں گی **3 فروری 2027 کو**, اس سے پہلے کہ **11 جون 2027 کی** آخری تاریخ آئے۔ ان کے جنریشن کے انتخاب بدستور تبدیل نہیں ہوں گے، کیونکہ مطلوبہ مدت تک دستیابی رکھنے والے کسی موافق Meta متبادل کی تصدیق نہیں ہوئی۔ مزید معلومات کے لیے [فراہم کنندہ کے لائف سائیکل کا جائزہ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)دیکھیں۔ اس کا مطلب یہ نہیں کہ ڈاؤن لوڈ کے قابل Llama ویٹس بند ہو جائیں گے، اور نہ ہی یہ کہ کوئی دوسرا ناشر اس Meta سبق کے مساوی متبادل ہے۔

ہوسٹ کردہ لیب کو دوبارہ فعال کرنے کے لیے، کسی نگران کو دستاویزی لائف سائیکل کے ساتھ اسی ناشر کی میزبانی کا طریقہ منتخب کرنا ہوگا: منظور شدہ منظم کمپیوٹ ڈیپلائمنٹ یا الگ سے معاونت یافتہ مقامی رن ٹائم۔ کوڈ تبدیل کرنے سے پہلے Llama لائسنس، ایکسیلیریٹر یا مقامی ہارڈویئر کی ضروریات، لاگت، اور ذیل میں استعمال ہونے والے ٹول کالنگ اور امیج اِن پٹ کے رویوں کی تصدیق کریں۔ جانچے گئے شیڈول میں ان ہوسٹ کردہ پیشکشوں کا کوئی متبادل درج نہیں؛ کسی دوسرے ناشر پر منتقل نہ ہوں اور یہ فرض نہ کریں کہ ویٹس ڈاؤن لوڈ کرنے سے ہوسٹ کردہ لیب کام کرتی رہے گی۔

اس جائزے کے لیے جانچے گئے/Foundry Local کیٹلاگ میں کوئی Meta
Llama اندراج نہیں ملا۔ Foundry Local کا کوئی متبادل یا کام کرنے والی مقامی ٹول/اور ویژن لیب دستیاب ہونے کا دعویٰ نہیں کیا جا رہا۔
دیکھیں: [مقامی مطابقت کی میٹرکس](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

ماڈل کی اقسام (جیسا کہ اس سبق میں اصل میں شامل کیا گیا تھا): 
- Llama 3.1 - 70B Instruct (بند کر دیا گیا) 
- Llama 3.1 - 405B Instruct (بند کر دیا گیا) 
- Llama 3.2 - 11B Vision Instruct (بند کر دیا گیا) 
- Llama 3.2 - 90B Vision Instruct (بند کر دیا گیا) 

کوڈ کی مثالوں میں استعمال ہونے والے فی الحال دستیاب متبادل: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*نوٹ: اوپر زیرِ بحث Llama 3 کی اقسام تاریخی سیاق و سباق کے لیے شامل ہیں اور اب Microsoft Foundry Models میں دستیاب نہیں ہیں.*

## Llama 3.1 

405 ارب پیرامیٹرز کے ساتھ، Llama 3.1 اوپن سورس LLM کے زمرے میں آتا ہے۔ 

یہ ماڈل پہلے جاری کیے گئے Llama 3 کا بہتر ورژن ہے، جس میں یہ خصوصیات شامل ہیں: 

- زیادہ بڑا کانٹیکسٹ ونڈو—8k کے مقابلے میں 128k ٹوکن 
- زیادہ سے زیادہ آؤٹ پٹ ٹوکنز—2048 کے مقابلے میں 4096 
- بہتر کثیر لسانی معاونت—تربیتی ٹوکنز میں اضافے کی بدولت 

ان خصوصیات کی بدولت Llama 3.1، GenAI ایپلیکیشنز بناتے وقت زیادہ پیچیدہ استعمالات کو سنبھال سکتا ہے، مثلاً: 
- مقامی فنکشن کالنگ—LLM کے ورک فلو سے باہر کے ٹولز اور فنکشنز کو کال کرنے کی صلاحیت
- بہتر RAG کارکردگی—زیادہ بڑے کانٹیکسٹ ونڈو کی بدولت 
- مصنوعی ڈیٹا کی تیاری—فائن ٹیوننگ جیسے کاموں کے لیے مؤثر ڈیٹا بنانے کی صلاحیت 

### مقامی فنکشن کالنگ 

Llama 3.1 کو فنکشن یا ٹول کالز کرنے میں زیادہ مؤثر ہونے کے لیے فائن ٹیون کیا گیا ہے۔ اس میں دو بلٹ اِن ٹولز بھی ہیں جنہیں ماڈل صارف کے پرامپٹ کی بنیاد پر استعمال کیے جانے کے لیے ضروری شناخت کر سکتا ہے۔ یہ ٹولز ہیں: 

- **Brave Search** ویب سرچ کے ذریعے تازہ ترین معلومات، مثلاً موسم، حاصل کرنے کے لیے استعمال کیا جا سکتا ہے 
- **Wolfram Alpha** زیادہ پیچیدہ ریاضیاتی حسابات کے لیے استعمال کیا جا سکتا ہے، تاکہ اپنے فنکشنز لکھنے کی ضرورت نہ پڑے۔ 

آپ اپنے حسبِ ضرورت ٹولز بھی بنا سکتے ہیں جنہیں LLM کال کر سکے۔ 

ذیل کی کوڈ مثال میں: 

- ہم دستیاب ٹولز کی وضاحت کرتے ہیں (brave_search, wolfram_alpha) سسٹم پرامپٹ میں۔ 
- ایسا صارف پرامپٹ بھیجیں جو کسی مخصوص شہر کے موسم کے بارے میں پوچھتا ہو۔ 
- LLM، Brave Search ٹول کو کال کرنے کے لیے جواب دے گا، جو کچھ اس طرح دکھائی دے گا `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*نوٹ: یہ مثال صرف ٹول کال کرتی ہے؛ نتائج حاصل کرنے کے لیے آپ کو Brave API صفحے پر مفت اکاؤنٹ بنانا ہوگا اور خود فنکشن کی وضاحت کرنا ہوگی۔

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

LLM ہونے کے باوجود، Llama 3.1 کی ایک حد اس کی کثیر الوسائطی صلاحیت کا نہ ہونا ہے۔ یعنی یہ پرامپٹ کے طور پر تصاویر جیسے مختلف قسم کے اِن پٹ استعمال نہیں کر سکتا اور ان کے جواب نہیں دے سکتا۔ یہ صلاحیت Llama 3.2 کی اہم خصوصیات میں سے ایک ہے۔ اس کی دیگر خصوصیات میں شامل ہیں: 

- کثیر الوسائطی صلاحیت—متنی اور تصویری دونوں پرامپٹس کا جائزہ لینے کی صلاحیت 
- چھوٹے سے درمیانے سائز کی اقسام (11B اور 90B) — اس سے ڈیپلائمنٹ کے لچکدار اختیارات ملتے ہیں، 
- صرف متن والی اقسام (1B اور 3B) — اس سے ماڈل کو ایج پر ڈیپلائے کیا جا سکتا ہے / اور موبائل آلات پر کم تاخیر فراہم ہوتی ہے 

کثیر الوسائطی معاونت اوپن سورس ماڈلز کی دنیا میں ایک بڑا قدم ہے۔ ذیل کی کوڈ مثال تصویر کا تجزیہ حاصل کرنے کے لیے تصویر اور متنی پرامپٹ، دونوں لیتی ہے۔ چونکہ Llama 3.2 90B Vision Instruct بند ہو چکا ہے، اس لیے مثال میں `Llama-4-Scout-17B-16E-Instruct`، جو اس وقت دستیاب مقامی کثیر الوسائطی متبادل ہے، استعمال کیا گیا ہے۔ 


### کثیر الوسائطی معاونت (Llama 3.2 کا تصور؛ مثال میں استعمال ہوتا ہے `Llama-4-Scout-17B-16E-Instruct`)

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

## سیکھنے کا سفر یہیں ختم نہیں ہوتا، اسے جاری رکھیں

یہ سبق مکمل کرنے کے بعد، ہمارا یہ مجموعہ دیکھیں: [جنریٹو AI سیکھنے کا مجموعہ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) تاکہ جنریٹو AI کے بارے میں اپنے علم کو مزید بہتر بنا سکیں!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->