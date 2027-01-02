# متن تیار کرنے والی ایپلیکیشنز بنانا

[![متن تیار کرنے والی ایپلیکیشنز بنانا](../../../translated_images/ur/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

اب تک اس نصاب میں آپ نے دیکھا ہے کہ پرامپٹس جیسے بنیادی تصورات موجود ہیں، اور یہاں تک کہ ایک پورا شعبہ ہے جسے "پرامپٹ انجینئرنگ" کہا جاتا ہے۔ ChatGPT، Office 365، Microsoft Power Platform اور دیگر بہت سے ایسے ٹولز جن کے ساتھ آپ تعامل کر سکتے ہیں، کسی کام کو انجام دینے کے لیے پرامپٹس استعمال کرنے کی سہولت دیتے ہیں۔

اپنی ایپ میں ایسا تجربہ شامل کرنے کے لیے، آپ کو پرامپٹس اور تکمیلات جیسے تصورات سمجھنے اور کام کرنے کے لیے ایک لائبریری منتخب کرنے کی ضرورت ہے۔ اسی بارے میں آپ اس باب میں سیکھیں گے۔

## تعارف

اس باب میں آپ:

- openai لائبریری اور اس کے بنیادی تصورات کے بارے میں سیکھیں گے۔
- openai استعمال کرتے ہوئے متن تیار کرنے والی ایپ بنائیں گے۔
- متن تیار کرنے والی ایپ بنانے کے لیے پرامپٹ، درجۂ حرارت اور ٹوکنز جیسے تصورات کو استعمال کرنے کا طریقہ سمجھیں گے۔

## سیکھنے کے اہداف

اس سبق کے اختتام پر، آپ یہ کر سکیں گے:

- وضاحت کریں گے کہ متن تیار کرنے والی ایپ کیا ہوتی ہے۔
- openai استعمال کرتے ہوئے متن تیار کرنے والی ایپ بنائیں گے۔
- اپنی ایپ کو کم یا زیادہ ٹوکنز استعمال کرنے کے لیے ترتیب دیں گے اور متنوع نتائج کے لیے درجۂ حرارت بھی تبدیل کریں گے۔

## متن تیار کرنے والی ایپ کیا ہے؟

عام طور پر جب آپ کوئی ایپ بناتے ہیں تو اس میں درج ذیل جیسا کوئی نہ کوئی انٹرفیس ہوتا ہے:

- کمانڈ پر مبنی۔ کنسول ایپس عام ایپس ہوتی ہیں جن میں آپ کمانڈ ٹائپ کرتے ہیں اور وہ کوئی کام انجام دیتی ہیں۔ مثال کے طور پر، `git` ایک کمانڈ پر مبنی ایپ ہے۔
- صارف انٹرفیس (UI)۔ کچھ ایپس میں گرافیکل صارف انٹرفیس ہوتے ہیں (GUIs) جن میں آپ بٹنوں پر کلک کرتے ہیں، متن درج کرتے ہیں، اختیارات منتخب کرتے ہیں اور بہت کچھ کرتے ہیں۔

### کنسول اور UI ایپس محدود ہوتی ہیں

اس کا موازنہ کمانڈ پر مبنی ایپ سے کریں، جس میں آپ کمانڈ ٹائپ کرتے ہیں:

- **یہ محدود ہے**. آپ کوئی بھی کمانڈ ٹائپ نہیں کر سکتے، صرف وہی کمانڈز جن کی ایپ حمایت کرتی ہے۔
- **مخصوص زبان**. کچھ ایپس بہت سی زبانوں کی حمایت کرتی ہیں، لیکن طے شدہ طور پر ایپ ایک مخصوص زبان کے لیے بنائی جاتی ہے، چاہے آپ بعد میں مزید زبانوں کی حمایت شامل کر سکیں۔

### متن تیار کرنے والی ایپس کے فوائد

تو متن تیار کرنے والی ایپ کس طرح مختلف ہوتی ہے؟

متن تیار کرنے والی ایپ میں آپ کو زیادہ لچک حاصل ہوتی ہے؛ آپ کمانڈز کے کسی مجموعے یا کسی مخصوص ان پٹ زبان تک محدود نہیں ہوتے۔ اس کے بجائے، آپ ایپ کے ساتھ تعامل کے لیے فطری زبان استعمال کر سکتے ہیں۔ ایک اور فائدہ یہ ہے کہ آپ پہلے ہی ایسی ڈیٹا سورس کے ساتھ تعامل کر رہے ہوتے ہیں جسے معلومات کے ایک وسیع ذخیرے پر تربیت دی گئی ہے، جبکہ روایتی ایپ شاید ڈیٹا بیس میں موجود معلومات تک محدود ہو۔

### متن تیار کرنے والی ایپ سے میں کیا بنا سکتا ہوں؟

آپ بہت سی چیزیں بنا سکتے ہیں۔ مثال کے طور پر:

- **چیٹ بوٹ**. ایسا چیٹ بوٹ جو آپ کی کمپنی اور اس کی مصنوعات جیسے موضوعات کے بارے میں سوالات کے جواب دے، ایک اچھا انتخاب ہو سکتا ہے۔
- **مددگار**. LLMs متن کا خلاصہ بنانے، متن سے بصیرت حاصل کرنے، ریزیومے جیسا متن تیار کرنے اور اس طرح کے دیگر کاموں میں بہترین ہیں۔
- **کوڈ اسسٹنٹ**. آپ جو زبان کا ماڈل استعمال کرتے ہیں، اس کے مطابق آپ ایسا کوڈ اسسٹنٹ بنا سکتے ہیں جو کوڈ لکھنے میں آپ کی مدد کرے۔ مثال کے طور پر، آپ کوڈ لکھنے میں مدد کے لیے GitHub Copilot جیسی پروڈکٹ کے ساتھ ساتھ ChatGPT بھی استعمال کر سکتے ہیں۔

## میں شروعات کیسے کر سکتا ہوں؟

اس کے لیے آپ کو LLM کے ساتھ انضمام کا طریقہ تلاش کرنا ہوگا، جس کے عموماً درج ذیل دو طریقے ہوتے ہیں:

- API استعمال کریں۔ اس طریقے میں آپ اپنے پرامپٹ کے ساتھ ویب درخواستیں تیار کرتے ہیں اور جواب میں تیار شدہ متن حاصل کرتے ہیں۔
- لائبریری استعمال کریں۔ لائبریریاں API کالز کو سمیٹ کر انہیں استعمال کرنا آسان بناتی ہیں۔

Microsoft Foundry کے لیے، ان ہدایات پر عمل کریں: [پرووائیڈر اور لائف سائیکل کی ترتیب](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
تعیناتی سے پہلے۔ [علیحدہ Python ترکیب کا نمونہ](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
یا تو مجاز ریسورس کلید یا یہ استعمال کرنے کی سہولت دیتا ہے: [بغیر کلید کے Microsoft Entra ID کی توثیق](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
توثیق کی یہ تبدیلی صرف اسی اسکرپٹ پر لاگو ہوتی ہے؛ نوٹ بکس اور
TypeScript کی مثالیں اپنی دستاویزی کلید پر مبنی ترتیب برقرار رکھتی ہیں۔

## لائبریریاں/SDKs

LLMs کے ساتھ کام کرنے کے لیے چند معروف لائبریریاں ہیں، مثلاً:

- **openai**, یہ لائبریری آپ کے ماڈل سے جڑنا اور اسے پرامپٹس بھیجنا آسان بناتی ہے۔

اس کے علاوہ کچھ لائبریریاں زیادہ اعلیٰ سطح پر کام کرتی ہیں، مثلاً:

- **Langchain**. Langchain معروف ہے اور Python کو سپورٹ کرتی ہے۔
- **Semantic Kernel**. Semantic Kernel، Microsoft کی ایک لائبریری ہے جو C#، Python اور Java زبانوں کو سپورٹ کرتی ہے۔

## openai استعمال کرتے ہوئے پہلی ایپ

آئیے دیکھتے ہیں کہ ہم اپنی پہلی ایپ کیسے بنا سکتے ہیں، ہمیں کن لائبریریوں کی ضرورت ہے، کتنی محنت درکار ہے وغیرہ۔

### openai انسٹال کریں

OpenAI یا Azure OpenAI کے ساتھ رابطے کے لیے بہت سی لائبریریاں دستیاب ہیں۔ متعدد پروگرامنگ زبانیں بھی استعمال کی جا سکتی ہیں، جیسے C#، Python، JavaScript، Java اور دیگر۔ ہم نے منتخب کی ہے `openai` Python لائبریری، لہٰذا ہم `pip` کو اسے انسٹال کرنے کے لیے استعمال کریں گے۔

```bash
pip install openai
```

### ریسورس بنائیں

آپ کو درج ذیل مراحل انجام دینے کی ضرورت ہے:

- Azure پر اکاؤنٹ بنائیں [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI تک رسائی حاصل کریں۔ یہاں جائیں: [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) اور رسائی کی درخواست کریں۔

  > [!NOTE]
  > تحریر کے وقت، آپ کو Azure OpenAI تک رسائی کے لیے درخواست دینا ہوتی ہے۔

- Python انسٹال کریں <https://www.python.org/>
- Azure OpenAI Service کا ریسورس بنائیں۔ یہ گائیڈ دیکھیں کہ کیسے [ریسورس بنایا جائے](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API کلید اور اینڈ پوائنٹ تلاش کریں

اس مرحلے پر، آپ کو اپنی `openai` لائبریری کو بتانا ہوگا کہ کون سی API کلید استعمال کرنی ہے۔ اپنی API کلید تلاش کرنے کے لیے، اپنے Azure OpenAI ریسورس کے "Keys and Endpoint" سیکشن میں جائیں اور "Key 1" کی قدر کاپی کریں۔

![Azure Portal میں Keys and Endpoint ریسورس بلیڈ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

اب جب آپ نے یہ معلومات کاپی کر لی ہیں، آئیے لائبریریوں کو انہیں استعمال کرنے کی ہدایت دیں۔

> [!NOTE]
> اپنی API کلید کو اپنے کوڈ سے الگ رکھنا بہتر ہے۔ آپ انوائرنمنٹ ویری ایبلز استعمال کر کے ایسا کر سکتے ہیں۔
>
> - انوائرنمنٹ ویری ایبل `OPENAI_API_KEY` کو اپنی API کلید پر سیٹ کریں۔
>   `export OPENAI_API_KEY='sk-...'`

### Azure کی ترتیب بنائیں

اگر آپ Azure OpenAI استعمال کر رہے ہیں (اب Microsoft Foundry کا حصہ)، تو ترتیب اس طرح بنائیں۔ ہم معیاری `OpenAI` کلائنٹ استعمال کرتے ہیں، جس کا رخ Azure OpenAI کے `/openai/v1/` اینڈ پوائنٹ کی طرف ہے، جو Responses API کے ساتھ کام کرتا ہے اور اسے اس کی ضرورت نہیں: `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

اوپر ہم درج ذیل سیٹ کر رہے ہیں:

- `api_key`، یہ آپ کی API کلید ہے جو Azure Portal یا Microsoft Foundry پورٹل میں ملتی ہے۔
- `base_url`، یہ آپ کا Foundry resource endpoint ہے جس کے ساتھ `/openai/v1/` شامل کیا گیا ہے۔ مستحکم v1 endpoint، OpenAI اور Azure OpenAI دونوں پر بغیر `api_version` انتظام کاری کے۔

> [!NOTE] > `os.environ` ماحولیاتی متغیرات پڑھتا ہے۔ آپ اسے ایسے ماحولیاتی متغیرات پڑھنے کے لیے استعمال کر سکتے ہیں جیسے `AZURE_OPENAI_API_KEY` اور `AZURE_OPENAI_ENDPOINT`. یہ ماحولیاتی متغیرات اپنے ٹرمینل میں یا کسی ایسی لائبریری کے ذریعے سیٹ کریں جیسے `dotenv`.

## متن تخلیق کریں

متن تخلیق کرنے کا طریقہ Responses API استعمال کرنا ہے، بذریعہ `responses.create` طریقہ۔ یہ ایک مثال ہے:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

اوپر دیے گئے کوڈ میں، ہم ایک response تخلیق کرتے ہیں اور اس میں وہ model اور prompt دیتے ہیں جسے ہم استعمال کرنا چاہتے ہیں۔ پھر ہم تخلیق کردہ متن کو `response.output_text`.

### متعدد موڑ والی گفتگو

Responses API ایک ہی موڑ میں متن تخلیق کرنے اور متعدد موڑ والے چیٹ بوٹس، دونوں کے لیے موزوں ہے — گفتگو کو آگے بڑھانے کے لیے آپ `input` میں پیغامات کی ایک فہرست فراہم کرتے ہیں:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

اس فعالیت کے بارے میں مزید معلومات آئندہ باب میں۔

## مشق — اپنی پہلی متن تخلیق کرنے والی ایپ

اب جبکہ ہم نے openai کو ترتیب دینے اور کنفیگر کرنے کا طریقہ سیکھ لیا ہے، تو اب اپنی پہلی متن تخلیق کرنے والی ایپ بنانے کا وقت ہے۔ اپنی ایپ بنانے کے لیے یہ مراحل اختیار کریں:

1. ایک ورچوئل ماحول بنائیں اور openai انسٹال کریں:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > اگر آپ Windows استعمال کر رہے ہیں تو یہ لکھیں `venv\Scripts\activate` کے بجائے `source venv/bin/activate`.

   > [!NOTE]
   > Azure OpenAI کی اپنی کلید حاصل کرنے کے لیے یہاں جائیں [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) اور تلاش کریں `Open AI` اور منتخب کریں `Open AI resource` اور پھر منتخب کریں `Keys and Endpoint` اور کاپی کریں `Key 1` قدر۔

1. ایک _app.py_ فائل بنائیں اور اس میں درج ذیل کوڈ لکھیں:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > اگر آپ عام OpenAI استعمال کر رہے ہیں (Azure نہیں)تو استعمال کریں `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (نہیں `base_url`) اور deployment کے نام کے بجائے ایسا model name دیں جیسے `gpt-6-luna` ۔ [فراہم کنندہ کے لحاظ سے لائف سائیکل کا جائزہ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)؛ Azure اور براہِ راست OpenAI کے شیڈول مختلف ہیں۔

   آپ کو درج ذیل جیسا آؤٹ پٹ نظر آنا چاہیے:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## مختلف مقاصد کے لیے مختلف قسم کے پرامپٹس

اب آپ نے دیکھا ہے کہ پرامپٹ استعمال کرکے متن کیسے تخلیق کیا جاتا ہے۔ آپ کے پاس ایک چلتا ہوا پروگرام بھی ہے جس میں ترمیم کرکے مختلف قسم کا متن تخلیق کیا جا سکتا ہے۔

پرامپٹس ہر طرح کے کاموں کے لیے استعمال کیے جا سکتے ہیں۔ مثال کے طور پر:

- **کسی قسم کا متن تخلیق کریں**. مثال کے طور پر، آپ نظم، کوئز کے سوالات وغیرہ تخلیق کر سکتے ہیں۔
- **معلومات تلاش کریں**. آپ معلومات تلاش کرنے کے لیے پرامپٹس استعمال کر سکتے ہیں، جیسا کہ اس مثال میں: 'ویب ڈیولپمنٹ میں CORS کا کیا مطلب ہے؟'
- **کوڈ تخلیق کریں**. آپ کوڈ تخلیق کرنے کے لیے پرامپٹس استعمال کر سکتے ہیں، مثلاً ای میلز کی توثیق کے لیے باقاعدہ اظہار تیار کرنا، یا کیوں نہ ایک پورا پروگرام، مثلاً ویب ایپ، تخلیق کریں؟

## زیادہ عملی استعمال: ترکیب بنانے والا جنریٹر

تصور کریں کہ آپ کے گھر میں کچھ اجزا موجود ہیں اور آپ کچھ پکانا چاہتے ہیں۔ اس کے لیے آپ کو ایک ترکیب درکار ہے۔ ترکیبیں تلاش کرنے کا ایک طریقہ سرچ انجن استعمال کرنا ہے، یا آپ یہ کام LLM سے بھی کروا سکتے ہیں۔

آپ اس طرح کا پرامپٹ لکھ سکتے ہیں:

> "مجھے درج ذیل اجزا سے بننے والی ڈش کی 5 ترکیبیں دکھائیں: چکن، آلو اور گاجریں۔ ہر ترکیب میں استعمال ہونے والے تمام اجزا کی فہرست دیں"

اوپر دیے گئے پرامپٹ کے جواب میں آپ کو اس سے ملتا جلتا جواب مل سکتا ہے:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

یہ نتیجہ بہت اچھا ہے، اب مجھے معلوم ہے کہ کیا پکانا ہے۔ اس مرحلے پر، درج ذیل بہتریاں مفید ہو سکتی ہیں:

- ایسے اجزا نکال دیں جو مجھے پسند نہیں یا جن سے مجھے الرجی ہے۔
- خریداری کی فہرست بنائیں، اگر گھر میں میرے پاس تمام اجزا موجود نہ ہوں۔

اوپر دی گئی صورتوں کے لیے، آئیے ایک اضافی پرامپٹ شامل کرتے ہیں:

> "براہِ کرم لہسن والی ترکیبیں ہٹا دیں کیونکہ مجھے اس سے الرجی ہے، اور اس کی جگہ کوئی اور چیز استعمال کریں۔ نیز، ترکیبوں کے لیے خریداری کی فہرست بنائیں، اس بات کو مدنظر رکھتے ہوئے کہ میرے گھر میں پہلے ہی چکن، آلو اور گاجریں موجود ہیں۔"

اب آپ کے پاس ایک نیا نتیجہ ہے، یعنی:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

یہ آپ کی پانچ ترکیبیں ہیں؛ ان میں لہسن کا ذکر نہیں، اور آپ کے پاس خریداری کی فہرست بھی ہے جس میں گھر میں پہلے سے موجود چیزوں کا لحاظ رکھا گیا ہے۔

## مشق — ترکیب بنانے والا جنریٹر بنائیں

اب جبکہ ہم نے ایک منظرنامہ آزما لیا ہے، آئیے اس کے مطابق کوڈ لکھتے ہیں۔ ایسا کرنے کے لیے یہ مراحل اختیار کریں:

1. موجودہ _app.py_ فائل کو نقطۂ آغاز کے طور پر استعمال کریں
1. تلاش کریں `prompt` متغیر اور اس کے کوڈ کو درج ذیل میں تبدیل کریں:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   اگر آپ اب کوڈ چلاتے ہیں، تو آپ کو اس سے ملتا جلتا آؤٹ پٹ نظر آنا چاہیے:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > نوٹ، آپ کا LLM غیر تعیّناتی ہے، اس لیے پروگرام چلانے پر ہر بار مختلف نتائج مل سکتے ہیں۔

   بہت خوب، آئیے دیکھتے ہیں کہ ہم چیزوں کو کیسے بہتر بنا سکتے ہیں۔ بہتری کے لیے، ہم کوڈ کو لچکدار بنانا چاہتے ہیں تاکہ اجزا اور ترکیبوں کی تعداد کو تبدیل کیا جا سکے۔

1. آئیے کوڈ کو اس طرح تبدیل کریں:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   کوڈ کو آزمانے کے لیے چلانے پر نتیجہ کچھ اس طرح نظر آ سکتا ہے:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### فلٹر اور خریداری کی فہرست شامل کرکے بہتری لائیں

اب ہمارے پاس ایک فعال ایپ ہے جو ترکیبیں بنا سکتی ہے، اور یہ لچکدار بھی ہے کیونکہ یہ صارف کی فراہم کردہ معلومات، یعنی ترکیبوں کی تعداد اور استعمال ہونے والے اجزا، پر انحصار کرتی ہے۔

اسے مزید بہتر بنانے کے لیے، ہم درج ذیل چیزیں شامل کرنا چاہتے ہیں:

- **اجزا فلٹر کریں**. ہم ایسے اجزا کو فلٹر کرنے کے قابل ہونا چاہتے ہیں جو ہمیں پسند نہیں یا جن سے ہمیں الرجی ہے۔ اس تبدیلی کے لیے، ہم اپنے موجودہ پرامپٹ میں ترمیم کرکے اس کے آخر میں ایک فلٹر کی شرط شامل کر سکتے ہیں، مثلاً:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  اوپر ہم شامل کرتے ہیں `{filter}` پرامپٹ کے آخر میں، اور صارف سے فلٹر کی قدر بھی حاصل کرتے ہیں۔

  اب پروگرام چلانے کے لیے ایک نمونہ اِن پٹ کچھ اس طرح ہو سکتا ہے:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  جیسا کہ آپ دیکھ سکتے ہیں، دودھ والی تمام ترکیبیں فلٹر ہو گئی ہیں۔ لیکن اگر آپ کو لیکٹوز سے عدم برداشت ہے، تو آپ پنیر والی ترکیبیں بھی فلٹر کرنا چاہیں گے، اس لیے واضح طور پر بتانا ضروری ہے۔

- **خریداری کی فہرست بنائیں**. ہم گھر میں پہلے سے موجود چیزوں کو مدنظر رکھتے ہوئے خریداری کی فہرست بنانا چاہتے ہیں۔

  اس فعالیت کے لیے، ہم یا تو ایک ہی پرامپٹ میں سب کچھ حل کرنے کی کوشش کر سکتے ہیں، یا اسے دو پرامپٹس میں تقسیم کر سکتے ہیں۔ آئیے دوسرا طریقہ آزماتے ہیں۔ یہاں ہم ایک اضافی پرامپٹ شامل کرنے کی تجویز دے رہے ہیں، لیکن اسے کام کرنے کے لیے ہمیں پہلے پرامپٹ کا نتیجہ دوسرے پرامپٹ کے سیاق و سباق کے طور پر شامل کرنا ہوگا۔

  کوڈ میں وہ حصہ تلاش کریں جو پہلے پرامپٹ کا نتیجہ دکھاتا ہے اور اس کے نیچے درج ذیل کوڈ شامل کریں:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  درج ذیل بات نوٹ کریں:

  1. ہم پہلے پرامپٹ سے حاصل شدہ نتیجہ نئے پرامپٹ میں شامل کرکے ایک نیا پرامپٹ بنا رہے ہیں:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ہم ایک نئی درخواست کرتے ہیں، لیکن پہلے پرامپٹ میں مانگے گئے ٹوکنز کی تعداد کو بھی مدِنظر رکھتے ہیں، اس لیے اس بار ہم کہتے ہیں `max_output_tokens` 1200 ہے۔

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     اس کوڈ کو آزمانے کے بعد اب ہمیں یہ نتیجہ ملتا ہے:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## اپنی سیٹ اپ کو بہتر بنائیں

اب تک ہمارے پاس ایسا کوڈ ہے جو کام کرتا ہے، لیکن مزید بہتری کے لیے ہمیں کچھ تبدیلیاں کرنی چاہییں۔ ہمیں یہ کام کرنے چاہییں:

- **خفیہ معلومات کو کوڈ سے الگ رکھیں**, جیسے API key۔ خفیہ معلومات کو کوڈ میں نہیں ہونا چاہیے بلکہ انہیں کسی محفوظ جگہ پر محفوظ کیا جانا چاہیے۔ خفیہ معلومات کو کوڈ سے الگ رکھنے کے لیے، ہم ماحول کے متغیرات اور ایسی لائبریریاں استعمال کر سکتے ہیں جیسے `python-dotenv` تاکہ انہیں ایک فائل سے لوڈ کیا جا سکے۔ کوڈ میں یہ کچھ یوں دکھائی دے گا:

  1. ایک `.env` فائل بنائیں جس میں یہ مواد ہو:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > نوٹ کریں کہ Microsoft Foundry میں Azure OpenAI کے لیے، آپ کو اس کے بجائے درج ذیل ماحول کے متغیرات سیٹ کرنے ہوں گے:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     کوڈ میں آپ ماحول کے متغیرات کو یوں لوڈ کریں گے:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ٹوکنز کی تعداد کے بارے میں**. ہمیں یہ سوچنا چاہیے کہ مطلوبہ متن بنانے کے لیے کتنے ٹوکنز درکار ہیں۔ ٹوکنز پر پیسے خرچ ہوتے ہیں، اس لیے جہاں ممکن ہو، ہمیں ٹوکنز کا استعمال کفایت شعاری سے کرنا چاہیے۔ مثال کے طور پر، کیا ہم پرامپٹ کو اس طرح لکھ سکتے ہیں کہ کم ٹوکنز استعمال ہوں؟

  استعمال ہونے والے ٹوکنز کی تعداد بدلنے کے لیے، آپ `max_output_tokens` پیرامیٹر استعمال کر سکتے ہیں۔ مثال کے طور پر، اگر آپ 100 ٹوکنز استعمال کرنا چاہتے ہیں، تو یوں کریں:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **درجۂ حرارت کے ساتھ تجربہ کرنا**. ابھی تک ہم نے درجۂ حرارت کا ذکر نہیں کیا، لیکن یہ ہمارے پروگرام کی کارکردگی کے تناظر میں اہم ہے۔ درجۂ حرارت کی قدر جتنی زیادہ ہوگی، نتیجہ اتنا ہی زیادہ بے ترتیب ہوگا۔ اس کے برعکس، درجۂ حرارت کی قدر جتنی کم ہوگی، نتیجہ اتنا ہی زیادہ قابلِ پیش گوئی ہوگا۔ غور کریں کہ آپ اپنے نتیجے میں تنوع چاہتے ہیں یا نہیں۔

  درجۂ حرارت بدلنے کے لیے، آپ `temperature` پیرامیٹر استعمال کر سکتے ہیں۔ مثال کے طور پر، اگر آپ درجۂ حرارت 0.5 رکھنا چاہتے ہیں، تو یوں کریں:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > نوٹ کریں، قدر جتنی 1.0 کے قریب ہوگی، نتیجے میں اتنا ہی زیادہ تنوع ہوگا۔

- **نمونہ سازی کا انحصار ماڈل اور استدلال کی ترتیب پر ہوتا ہے**. ان مثالوں میں `gpt-6-luna` کو reasoning غیر فعال کرکے استعمال کیا گیا ہے۔ `githubmodels-*` درجۂ حرارت والی نوٹ بکس اور JavaScript نمونہ Chat Completions استعمال کرتے ہیں، اس لیے ان میں `reasoning_effort="none"` اور `max_completion_tokens` اس کے بجائے سیٹ کیے جاتے ہیں۔ درجۂ حرارت کا موازنہ کرتے وقت یہی ترتیب برقرار رکھیں۔ پرانے `gpt-5-mini` نمونوں میں یہ نمونہ سازی کے کنٹرولز دستیاب نہیں تھے، اور ہمارے جائزے کی آخری تاریخ سے پہلے Llama کا سابقہ ہوسٹڈ انتخاب ریٹائر ہو جائے گا۔ reasoning فعال کرکے چلنے والے ماڈل کے لیے، یہ استعمال کریں:
  - **پرامپٹ انجینئرنگ** - واضح ہدایات، مثالیں، اور منظم آؤٹ پٹ (سبق دیکھیں [04 - پرامپٹ انجینئرنگ](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) وہ کام کرتے ہیں جو پہلے نمونہ سازی کے کنٹرولز کرتے تھے۔
  - **استدلال کے کنٹرولز** - reasoning effort جیسے پیرامیٹرز/اور verbosity استدلال کی گہرائی کو تاخیر اور لاگت کے مقابلے میں متوازن کرتے ہیں۔

  ماڈل تبدیل کرنے سے پہلے [GPT-6 کے پیرامیٹرز سے متعلق رہنمائی](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) اور [Azure میں استدلال کی معاونت](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) دیکھیں۔ استدلال کی صلاحیت رکھنے والا ماڈل لازماً نمونہ سازی کے کنٹرولز قبول نہیں کرتا۔ ٹوکنز کی کم حد میں استدلال کے ٹوکنز بھی شامل ہوتے ہیں، اس لیے ان مختصر مشقوں میں reasoning غیر فعال رکھا گیا ہے تاکہ نظر آنے والے آؤٹ پٹ کے لیے گنجائش رہے۔

## اسائنمنٹ

اس اسائنمنٹ کے لیے، آپ اپنی پسند کی چیز بنا سکتے ہیں۔

یہاں چند تجاویز ہیں:

- ترکیبیں بنانے والی ایپ میں مزید بہتری کے لیے تبدیلیاں کریں۔ درجۂ حرارت کی مختلف قدروں اور پرامپٹس کے ساتھ تجربہ کریں تاکہ دیکھ سکیں کہ آپ کیا بنا سکتے ہیں۔
- ایک ”اسٹڈی بڈی“ بنائیں۔ یہ ایپ کسی موضوع، مثلاً Python، کے بارے میں سوالات کے جواب دے سکے۔ آپ ایسے پرامپٹس دے سکتے ہیں: ”Python میں فلاں موضوع کیا ہے؟“ یا ایسا پرامپٹ دے سکتے ہیں جس میں کسی موضوع کے لیے کوڈ دکھانے کو کہا جائے۔
- تاریخ کا بوٹ بنائیں تاکہ تاریخ جیتی جاگتی محسوس ہو۔ بوٹ کو کسی تاریخی شخصیت کا کردار ادا کرنے کی ہدایت دیں اور اس کی زندگی اور زمانے کے بارے میں سوالات پوچھیں۔

## حل

### اسٹڈی بڈی

ذیل میں ایک ابتدائی پرامپٹ دیا گیا ہے؛ دیکھیں کہ آپ اسے کیسے استعمال کرکے اپنی پسند کے مطابق تبدیل کر سکتے ہیں۔

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### تاریخ کا بوٹ

یہاں کچھ ایسے پرامپٹس ہیں جنہیں آپ استعمال کر سکتے ہیں:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## علم کی جانچ

درجۂ حرارت کا تصور کیا کرتا ہے؟

1. یہ کنٹرول کرتا ہے کہ آؤٹ پٹ کتنا بے ترتیب ہو۔
1. یہ کنٹرول کرتا ہے کہ جواب کتنا بڑا ہو۔
1. یہ کنٹرول کرتا ہے کہ کتنے ٹوکنز استعمال ہوں۔

## 🚀 چیلنج

اسائنمنٹ پر کام کرتے ہوئے درجۂ حرارت میں تبدیلی کرکے دیکھیں؛ اسے 0، 0.5 اور 1 پر سیٹ کریں۔ یاد رکھیں کہ 0 میں سب سے کم اور 1 میں سب سے زیادہ تنوع ہوتا ہے۔ آپ کی ایپ کے لیے کون سی قدر بہترین کام کرتی ہے؟

## بہت خوب! اپنی تعلیم جاری رکھیں

یہ سبق مکمل کرنے کے بعد، ہمارا [جنریٹو AI سیکھنے کا مجموعہ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) دیکھیں تاکہ جنریٹو AI کے بارے میں اپنے علم کو مزید بڑھا سکیں!

سبق 7 پر جائیں، جہاں ہم دیکھیں گے کہ کیسے [چیٹ ایپلیکیشنز بنائی جاتی ہیں](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->