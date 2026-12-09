# ٹیکسٹ جنریشن ایپلیکیشنز بنانا

[![ٹیکسٹ جنریشن ایپلیکیشنز بنانا](../../../translated_images/ur/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(اس سبق کی ویڈیو دیکھنے کے لیے اوپر دی گئی تصویر پر کلک کریں)_

اب تک آپ نے اس نصاب میں دیکھا ہے کہ بنیادی تصورات، جیسے پرامپٹس، اور یہاں تک کہ پرامپٹ انجینئرنگ نامی ایک مکمل شعبہ بھی موجود ہے۔ بہت سے ایسے ٹولز جن کے ساتھ آپ تعامل کر سکتے ہیں، جیسے ChatGPT، Office 365، Microsoft Power Platform اور دیگر، آپ کو کسی کام کی تکمیل کے لیے پرامپٹس استعمال کرنے کی سہولت دیتے ہیں۔

اپنی ایپ میں ایسا تجربہ شامل کرنے کے لیے، آپ کو پرامپٹس اور تکمیل جیسے تصورات سمجھنے اور کام کے لیے کوئی لائبریری منتخب کرنے کی ضرورت ہے۔ آپ اسی باب میں یہ سب سیکھیں گے۔

## تعارف

اس باب میں آپ:

- openai لائبریری اور اس کے بنیادی تصورات کے بارے میں سیکھیں گے۔
- openai استعمال کرتے ہوئے ٹیکسٹ جنریشن ایپ بنائیں گے۔
- سمجھیں گے کہ ٹیکسٹ جنریشن ایپ بنانے کے لیے پرامپٹ، درجۂ حرارت اور ٹوکن جیسے تصورات کیسے استعمال کیے جاتے ہیں۔

## سیکھنے کے اہداف

اس سبق کے اختتام پر آپ یہ کر سکیں گے:

- وضاحت کریں گے کہ ٹیکسٹ جنریشن ایپ کیا ہوتی ہے۔
- openai استعمال کرتے ہوئے ٹیکسٹ جنریشن ایپ بنائیں گے۔
- اپنی ایپ کو اس طرح ترتیب دیں گے کہ کم یا زیادہ ٹوکن استعمال ہوں، اور مختلف نتائج کے لیے درجۂ حرارت بھی تبدیل کریں گے۔

## ٹیکسٹ جنریشن ایپ کیا ہوتی ہے؟

عام طور پر جب آپ کوئی ایپ بناتے ہیں تو اس کا کوئی نہ کوئی انٹرفیس ہوتا ہے، جیسا کہ درج ذیل:

- کمانڈ پر مبنی۔ کنسول ایپس عام ایپس ہوتی ہیں جن میں آپ کمانڈ ٹائپ کرتے ہیں اور وہ کوئی کام انجام دیتی ہیں۔ مثال کے طور پر، `git` کمانڈ پر مبنی ایپ ہے۔
- یوزر انٹرفیس (UI)۔ کچھ ایپس میں گرافیکل یوزر انٹرفیس (GUIs) ہوتے ہیں، جہاں آپ بٹنوں پر کلک کرتے، متن درج کرتے، اختیارات منتخب کرتے اور بہت کچھ کرتے ہیں۔

### کنسول اور UI ایپس محدود ہوتی ہیں

اس کا موازنہ کمانڈ پر مبنی ایپ سے کریں، جس میں آپ کوئی کمانڈ ٹائپ کرتے ہیں:

- **یہ محدود ہے**. آپ کوئی بھی کمانڈ ٹائپ نہیں کر سکتے، صرف وہی کمانڈز جو ایپ سپورٹ کرتی ہے۔
- **زبان کے لیے مخصوص**. کچھ ایپس کئی زبانیں سپورٹ کرتی ہیں، لیکن بطورِ طے شدہ ایپ ایک مخصوص زبان کے لیے بنائی جاتی ہے، چاہے آپ اس میں مزید زبانوں کی سپورٹ شامل کر سکتے ہوں۔

### ٹیکسٹ جنریشن ایپس کے فوائد

تو ٹیکسٹ جنریشن ایپ کس طرح مختلف ہے؟

ٹیکسٹ جنریشن ایپ میں آپ کو زیادہ لچک ملتی ہے؛ آپ کمانڈز کے کسی مقررہ مجموعے یا کسی مخصوص ان پٹ زبان تک محدود نہیں ہوتے۔ اس کے بجائے، آپ ایپ کے ساتھ تعامل کے لیے قدرتی زبان استعمال کر سکتے ہیں۔ ایک اور فائدہ یہ ہے کہ آپ پہلے ہی ایسے ڈیٹا ماخذ کے ساتھ تعامل کر رہے ہوتے ہیں جسے معلومات کے ایک وسیع ذخیرے پر تربیت دی گئی ہے، جبکہ روایتی ایپ شاید ڈیٹابیس میں موجود معلومات تک محدود ہو۔

### میں ٹیکسٹ جنریشن ایپ سے کیا بنا سکتا ہوں؟

آپ بہت سی چیزیں بنا سکتے ہیں۔ مثال کے طور پر:

- **چیٹ بوٹ**. آپ کی کمپنی اور اس کی مصنوعات جیسے موضوعات کے بارے میں سوالات کے جواب دینے والا چیٹ بوٹ ایک اچھا انتخاب ہو سکتا ہے۔
- **مددگار**. LLMs متن کا خلاصہ کرنے، متن سے بصیرت حاصل کرنے، ریزیومے جیسا متن تیار کرنے اور اس طرح کے دیگر کاموں میں بہت اچھے ہیں۔
- **کوڈ اسسٹنٹ**. آپ جو لینگویج ماڈل استعمال کرتے ہیں اس کے لحاظ سے، آپ کوڈ لکھنے میں مدد دینے والا کوڈ اسسٹنٹ بنا سکتے ہیں۔ مثال کے طور پر، آپ کوڈ لکھنے میں مدد کے لیے GitHub Copilot جیسی پروڈکٹ کے ساتھ ChatGPT بھی استعمال کر سکتے ہیں۔

## میں کیسے شروع کر سکتا ہوں؟

آپ کو LLM کے ساتھ انضمام کا کوئی طریقہ تلاش کرنا ہوگا، جس کے لیے عموماً درج ذیل دو طریقوں میں سے ایک اپنایا جاتا ہے:

- ایک API استعمال کریں۔ اس طریقے میں آپ اپنے پرامپٹ کے ساتھ ویب درخواستیں تیار کرتے ہیں اور جواب میں تیار شدہ متن حاصل کرتے ہیں۔
- ایک لائبریری استعمال کریں۔ لائبریریاں API کالز کو سمیٹتی ہیں اور انہیں استعمال کرنا آسان بناتی ہیں۔

## لائبریریاں/SDKs

LLMs کے ساتھ کام کرنے کے لیے چند معروف لائبریریاں یہ ہیں:

- **openai**, یہ لائبریری آپ کے ماڈل سے جڑنا اور اسے پرامپٹس بھیجنا آسان بناتی ہے۔

اس کے بعد ایسی لائبریریاں ہیں جو اعلیٰ سطح پر کام کرتی ہیں، مثلاً:

- **Langchain**. Langchain معروف ہے اور Python کو سپورٹ کرتا ہے۔
- **Semantic Kernel**. Semantic Kernel، Microsoft کی ایک لائبریری ہے جو C#، Python اور Java زبانوں کو سپورٹ کرتی ہے۔

## openai استعمال کرتے ہوئے پہلی ایپ

آئیے دیکھتے ہیں کہ اپنی پہلی ایپ کیسے بنائی جائے، ہمیں کن لائبریریوں کی ضرورت ہے، کتنا کام درکار ہے، وغیرہ۔

### openai انسٹال کریں

OpenAI یا Azure OpenAI کے ساتھ تعامل کے لیے بہت سی لائبریریاں دستیاب ہیں۔ C#، Python، JavaScript، Java اور دیگر جیسی متعدد پروگرامنگ زبانیں بھی استعمال کی جا سکتی ہیں۔ ہم نے `openai` Python لائبریری استعمال کرنے کا انتخاب کیا ہے، اس لیے اسے انسٹال کرنے کے لیے `pip` استعمال کریں گے۔

```bash
pip install openai
```

### ایک ریسورس بنائیں

آپ کو درج ذیل مراحل مکمل کرنے ہوں گے:

- Azure پر ایک اکاؤنٹ بنائیں [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI تک رسائی حاصل کریں۔ یہاں جائیں [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) اور رسائی کی درخواست کریں۔

  > [!NOTE]
  > یہ مضمون لکھتے وقت، Azure OpenAI تک رسائی کے لیے درخواست دینا ضروری ہے۔

- Python انسٹال کریں <https://www.python.org/>
- Azure OpenAI Service کا ایک ریسورس بنایا ہو۔ ریسورس بنانے کا طریقہ جاننے کے لیے یہ رہنما دیکھیں [ریسورس بنائیں](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API کی اور اینڈ پوائنٹ تلاش کریں

اس مرحلے پر، آپ کو اپنی `openai` لائبریری کو بتانا ہوگا کہ کون سی API کی استعمال کرنی ہے۔ اپنی API کی تلاشنے کے لیے، اپنے Azure OpenAI ریسورس کے Keys and Endpoint حصے میں جائیں اور Key 1 کی قدر کاپی کریں۔

![Azure Portal میں Keys and Endpoint ریسورس پینل](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

اب جب کہ آپ نے یہ معلومات کاپی کر لی ہیں، آئیے لائبریریوں کو اسے استعمال کرنے کی ہدایت دیتے ہیں۔

> [!NOTE]
> یہ بہتر ہے کہ آپ اپنی API کی کوڈ سے الگ رکھیں۔ آپ یہ کام ماحول کے متغیرات استعمال کرکے کر سکتے ہیں۔
>
> - ماحول کا متغیر `OPENAI_API_KEY` اپنی API کی پر سیٹ کریں۔
>   `export OPENAI_API_KEY='sk-...'`

### Azure کی ترتیب سیٹ اپ کریں

اگر آپ Azure OpenAI استعمال کر رہے ہیں (جو اب Microsoft Foundry کا حصہ ہے), تو ترتیب سیٹ اپ کرنے کا طریقہ یہ ہے۔ ہم معیاری `OpenAI` کلائنٹ استعمال کرتے ہیں جو Azure OpenAI کے `/openai/v1/` اینڈ پوائنٹ سے منسلک ہے؛ یہ Responses API کے ساتھ کام کرتا ہے اور اسے کسی `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

کی ضرورت نہیں۔ اوپر ہم درج ذیل سیٹ کر رہے ہیں:

- `api_key`، یہ آپ کی API کی ہے جو Azure Portal یا Microsoft Foundry پورٹل میں ملتی ہے۔
- `base_url`، یہ آپ کے Foundry ریسورس کا اینڈ پوائنٹ ہے جس کے ساتھ `/openai/v1/` شامل کیا گیا ہے۔ مستحکم v1 اینڈ پوائنٹ OpenAI اور Azure OpenAI دونوں کے ساتھ کام کرتا ہے اور اسے کسی `api_version` مینجمنٹ کی ضرورت نہیں۔

> [!NOTE] > `os.environ` ماحول کے متغیرات پڑھتا ہے۔ آپ اسے ماحول کے متغیرات، مثلاً `AZURE_OPENAI_API_KEY` اور `AZURE_OPENAI_ENDPOINT`پڑھنے کے لیے استعمال کر سکتے ہیں۔ ان ماحول کے متغیرات کو اپنے ٹرمینل میں یا کسی لائبریری، مثلاً `dotenv`.

## متن تیار کریں

متن تیار کرنے کے لیے، Responses API کو `responses.create` میتھڈ کے ذریعے استعمال کریں۔ اس کی ایک مثال یہ ہے:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

اوپر کے کوڈ میں، ہم ایک جواب بناتے ہیں اور وہ ماڈل اور پرامپٹ فراہم کرتے ہیں جسے ہم استعمال کرنا چاہتے ہیں۔ پھر ہم تیار شدہ متن کو `response.output_text`.

### متعدد مراحل پر مشتمل گفتگو

Responses API ایک مرحلے پر مشتمل ٹیکسٹ جنریشن اور متعدد مراحل والے چیٹ بوٹس، دونوں کے لیے موزوں ہے۔ گفتگو تشکیل دینے کے لیے آپ `input` میں پیغامات کی فہرست فراہم کرتے ہیں:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

اس فعالیت کے بارے میں مزید معلومات آنے والے باب میں دی جائیں گی۔

## مشق — اپنی پہلی ٹیکسٹ جنریشن ایپ

اب جب کہ ہم openai سیٹ اپ اور ترتیب دینے کا طریقہ سیکھ چکے ہیں، تو اپنی پہلی ٹیکسٹ جنریشن ایپ بنانے کا وقت ہے۔ اپنی ایپ بنانے کے لیے، یہ مراحل مکمل کریں:

1. ورچوئل ماحول بنائیں اور openai انسٹال کریں:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > اگر آپ Windows استعمال کر رہے ہیں تو یہ ٹائپ کریں `venv\Scripts\activate` کے بجائے `source venv/bin/activate`.

   > [!NOTE]
   > اپنی Azure OpenAI کی تلاشنے کے لیے یہاں جائیں [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) اور تلاش کریں `Open AI` اور منتخب کریں `Open AI resource` پھر منتخب کریں `Keys and Endpoint` اور یہ کاپی کریں `Key 1` قدر۔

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
   > اگر آپ Azure کے بجائے (سادہ OpenAI)استعمال کر رہے ہیں تو `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (استعمال نہ کریں `base_url`) اور ماڈل کا نام، مثلاً `gpt-5-mini` ڈیپلائمنٹ نام کے بجائے، فراہم کریں۔

   آپ کو اس طرح کا نتیجہ نظر آنا چاہیے:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## مختلف کاموں کے لیے مختلف اقسام کے پرامپٹس

اب آپ پرامپٹ استعمال کرکے متن تیار کرنا سیکھ چکے ہیں۔ آپ کے پاس ایک چلتا ہوا پروگرام بھی ہے جس میں ترمیم کرکے مختلف اقسام کا متن تیار کیا جا سکتا ہے۔

پرامپٹس ہر طرح کے کاموں کے لیے استعمال کیے جا سکتے ہیں۔ مثال کے طور پر:

- **کسی قسم کا متن تیار کریں**. مثال کے طور پر، آپ نظم یا کوئز کے سوالات وغیرہ تیار کر سکتے ہیں۔
- **معلومات تلاش کریں**. آپ معلومات تلاش کرنے کے لیے پرامپٹس استعمال کر سکتے ہیں، مثلاً یہ سوال: ویب ڈیولپمنٹ میں CORS کا کیا مطلب ہے؟
- **کوڈ تیار کریں**. آپ کوڈ تیار کرنے کے لیے پرامپٹس استعمال کر سکتے ہیں، مثلاً ای میلز کی توثیق کے لیے ریگولر ایکسپریشن بنانا، یا پھر پورا پروگرام، جیسے ویب ایپ، تیار کرنا۔

## زیادہ عملی استعمال: ترکیب بنانے والا

تصور کریں کہ آپ کے گھر میں کچھ اجزا موجود ہیں اور آپ کچھ پکانا چاہتے ہیں۔ اس کے لیے آپ کو ترکیب درکار ہے۔ ترکیبیں تلاش کرنے کا ایک طریقہ سرچ انجن استعمال کرنا ہے، یا آپ اس کام کے لیے LLM استعمال کر سکتے ہیں۔

آپ اس طرح کا پرامپٹ لکھ سکتے ہیں:

> مجھے درج ذیل اجزا سے بننے والی ڈش کی 5 تراکیب دکھائیں: چکن، آلو اور گاجریں۔ ہر ترکیب کے لیے استعمال ہونے والے تمام اجزا کی فہرست دیں

مندرجہ بالا پرامپٹ پر آپ کو اس سے ملتا جلتا جواب مل سکتا ہے:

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

یہ نتیجہ بہت اچھا ہے، اب مجھے معلوم ہے کہ کیا پکانا ہے۔ اس موقع پر، درج ذیل بہتریاں مفید ہو سکتی ہیں:

- وہ اجزا نکال دیں جو مجھے پسند نہیں یا جن سے مجھے الرجی ہے۔
- خریداری کی فہرست بنائیں، اگر گھر میں تمام اجزا موجود نہ ہوں۔

مندرجہ بالا صورتوں کے لیے، آئیے ایک اضافی پرامپٹ شامل کرتے ہیں:

> براہِ کرم لہسن والی تراکیب نکال دیں کیونکہ مجھے اس سے الرجی ہے، اور اس کی جگہ کوئی اور چیز شامل کریں۔ اس کے علاوہ، تراکیب کے لیے خریداری کی فہرست بنائیں، یہ مدِنظر رکھتے ہوئے کہ میرے گھر میں پہلے ہی چکن، آلو اور گاجریں موجود ہیں۔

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

یہ آپ کی پانچ تراکیب ہیں، ان میں لہسن شامل نہیں، اور آپ کے پاس پہلے سے گھر میں موجود چیزوں کو مدِنظر رکھتے ہوئے خریداری کی فہرست بھی ہے۔

## مشق — ترکیب بنانے والا بنائیں

اب جب کہ ہم نے ایک صورتِ حال کا جائزہ لے لیا ہے، تو آئیے اس صورتِ حال کے مطابق کوڈ لکھتے ہیں۔ ایسا کرنے کے لیے، یہ مراحل مکمل کریں:

1. موجودہ _app.py_ فائل کو ابتدائی نقطے کے طور پر استعمال کریں
1. یہ تلاش کریں `prompt` متغیر اور اس کے کوڈ کو درج ذیل سے تبدیل کریں:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   اگر آپ اب کوڈ چلاتے ہیں، تو آپ کو اس سے ملتا جلتا نتیجہ نظر آنا چاہیے:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > نوٹ: آپ کا LLM غیر متعین نتائج دیتا ہے، اس لیے ممکن ہے کہ پروگرام چلانے پر ہر بار مختلف نتائج ملیں۔

   اچھا، آئیے دیکھتے ہیں کہ ہم اسے کیسے بہتر بنا سکتے ہیں۔ بہتری کے لیے، ہم چاہتے ہیں کہ کوڈ لچکدار ہو تاکہ اجزا اور تراکیب کی تعداد کو تبدیل اور بہتر کیا جا سکے۔

1. آئیے کوڈ کو اس طرح تبدیل کرتے ہیں:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   آزمائشی طور پر کوڈ چلانے پر نتیجہ کچھ اس طرح نظر آ سکتا ہے:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### فلٹر اور خریداری کی فہرست شامل کرکے بہتری

اب ہمارے پاس ایک ایسی فعال ایپ ہے جو تراکیب تیار کر سکتی ہے اور لچکدار بھی ہے، کیونکہ یہ صارف کے ان پٹس پر منحصر ہے—تراکیب کی تعداد اور استعمال ہونے والے اجزا، دونوں پر۔

اسے مزید بہتر بنانے کے لیے، ہم درج ذیل شامل کرنا چاہتے ہیں:

- **اجزا فلٹر کریں**. ہم ایسے اجزا کو فلٹر کر سکنے کے قابل ہونا چاہتے ہیں جو ہمیں پسند نہیں یا جن سے ہمیں الرجی ہے۔ یہ تبدیلی کرنے کے لیے، ہم اپنے موجودہ پرامپٹ میں ترمیم کرکے اس کے آخر میں فلٹر کی شرط شامل کر سکتے ہیں، جیسے کہ:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  اوپر ہم `{filter}` کو پرامپٹ کے آخر میں شامل کرتے ہیں، اور صارف سے فلٹر کی قدر بھی حاصل کرتے ہیں۔

  اب پروگرام چلانے کے لیے ایک نمونہ ان پٹ کچھ یوں ہو سکتا ہے:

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

  جیسا کہ آپ دیکھ سکتے ہیں، دودھ والی تمام تراکیب فلٹر ہو گئی ہیں۔ لیکن اگر آپ کو لیکٹوز سے عدم برداشت ہے تو آپ پنیر والی تراکیب بھی فلٹر کرنا چاہیں گے، اس لیے واضح ہدایات دینا ضروری ہے۔

- **خریداری کی فہرست بنائیں**. ہم پہلے سے گھر میں موجود چیزوں کو مدِنظر رکھتے ہوئے خریداری کی فہرست بنانا چاہتے ہیں۔

  اس فعالیت کے لیے، ہم یا تو ایک ہی پرامپٹ میں سب کچھ حل کرنے کی کوشش کر سکتے ہیں یا اسے دو پرامپٹس میں تقسیم کر سکتے ہیں۔ آئیے دوسرا طریقہ آزماتے ہیں۔ یہاں ہم ایک اضافی پرامپٹ شامل کرنے کی تجویز دے رہے ہیں، لیکن اس کے کام کرنے کے لیے ہمیں پہلے پرامپٹ کا نتیجہ دوسرے پرامپٹ کے سیاق و سباق کے طور پر شامل کرنا ہوگا۔

  کوڈ میں وہ حصہ تلاش کریں جو پہلے پرامپٹ کا نتیجہ دکھاتا ہے، اور اس کے نیچے درج ذیل کوڈ شامل کریں:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  یہ بات نوٹ کریں:

  1. ہم پہلے پرامپٹ کے نتیجے کو نئے پرامپٹ میں شامل کرکے ایک نیا پرامپٹ بنا رہے ہیں:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ہم ایک نئی درخواست کرتے ہیں، لیکن پہلے پرامپٹ کے لیے مانگے گئے ٹوکنز کی تعداد کو بھی مدِنظر رکھتے ہیں، اس لیے اس بار ہم کہتے ہیں کہ `max_output_tokens` 1200 ہے۔

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     اس کوڈ کو آزمانے پر، اب ہمیں درج ذیل نتیجہ ملتا ہے:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## اپنے سیٹ اپ کو بہتر بنائیں

اب تک ہمارے پاس ایسا کوڈ ہے جو کام کرتا ہے، لیکن اسے مزید بہتر بنانے کے لیے کچھ تبدیلیاں کرنی چاہییں۔ ان میں سے کچھ یہ ہیں:

- **خفیہ معلومات کو کوڈ سے الگ رکھیں**, مثلاً API key۔ خفیہ معلومات کوڈ میں نہیں ہونی چاہییں، بلکہ انہیں کسی محفوظ جگہ پر رکھنا چاہیے۔ انہیں کوڈ سے الگ کرنے کے لیے ہم environment variables اور ایسی لائبریریاں استعمال کر سکتے ہیں جیسے `python-dotenv` تاکہ انہیں کسی فائل سے لوڈ کیا جا سکے۔ کوڈ میں یہ کچھ اس طرح نظر آئے گا:

  1. ایک فائل بنائیں جس کا نام ہو `.env` اور اس میں درج ذیل مواد رکھیں:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > نوٹ کریں کہ Microsoft Foundry میں Azure OpenAI کے لیے آپ کو اس کے بجائے درج ذیل environment variables سیٹ کرنے ہوں گے:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     کوڈ میں آپ environment variables کو اس طرح لوڈ کریں گے:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ٹوکنز کی تعداد کے بارے میں ایک بات**. ہمیں غور کرنا چاہیے کہ مطلوبہ متن بنانے کے لیے کتنے ٹوکنز درکار ہیں۔ ٹوکنز پر لاگت آتی ہے، اس لیے جہاں ممکن ہو ہمیں ان کے استعمال میں کفایت کرنی چاہیے۔ مثال کے طور پر، کیا ہم پرامپٹ کو اس طرح لکھ سکتے ہیں کہ کم ٹوکنز استعمال ہوں؟

  استعمال ہونے والے ٹوکنز کی تعداد بدلنے کے لیے آپ یہ پیرامیٹر استعمال کر سکتے ہیں: `max_output_tokens` مثلاً اگر آپ 100 ٹوکنز استعمال کرنا چاہتے ہیں، تو یہ کریں:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **temperature کے ساتھ تجربہ کرنا**. Temperature کا ہم نے اب تک ذکر نہیں کیا، لیکن یہ ہمارے پروگرام کی کارکردگی کو سمجھنے کے لیے اہم ہے۔ temperature کی قدر جتنی زیادہ ہوگی، آؤٹ پٹ اتنا ہی زیادہ بے ترتیب ہوگا۔ اس کے برعکس، قدر جتنی کم ہوگی، آؤٹ پٹ اتنا ہی زیادہ قابلِ پیش گوئی ہوگا۔ غور کریں کہ آیا آپ اپنے آؤٹ پٹ میں تنوع چاہتے ہیں یا نہیں۔

  temperature بدلنے کے لیے آپ یہ پیرامیٹر استعمال کر سکتے ہیں: `temperature` مثلاً اگر آپ temperature کو 0.5 پر سیٹ کرنا چاہتے ہیں، تو یہ کریں:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > نوٹ کریں کہ قدر 1.0 کے جتنی قریب ہوگی، آؤٹ پٹ میں اتنا ہی زیادہ تنوع ہوگا۔

- **Reasoning ماڈلز یہ استعمال نہیں کرتے: `temperature`**. یہ 2026 میں ایک اہم تبدیلی ہے۔ Microsoft Foundry پر موجود موجودہ ماڈلز جنہیں فرسودہ قرار نہیں دیا گیا، وہ ہیں **reasoning ماڈلز** (GPT-5 فیملی، o-series) اور وہ **سپورٹ نہیں کرتے `temperature` یا `top_p`** (اور نہ ہی `max_tokens`؛ استعمال کریں `max_output_tokens`)۔ اگر آپ بھیجیں `temperature` اس کو: `gpt-5-mini` تو آپ کو "پیرامیٹر سپورٹ نہیں کیا جاتا" کی خرابی ملے گی۔ اس لیے اوپر دی گئی temperature کی مثال آزمانے کے لیے اسے کسی ایسے ماڈل کی طرف بھیجیں جو اب بھی sampling controls سپورٹ کرتا ہو، مثلاً ایک اوپن **Llama** ماڈل، جیسے `Llama-3.3-70B-Instruct` جو لیا گیا ہو [Microsoft Foundry ماڈل کیٹلاگ سے](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)اور جسے Foundry Models کے ذریعے کال کیا جائے / Azure AI Inference endpoint (اسی طرح جیسے `githubmodels-*` کی مثالیں)۔ GPT-5 جیسے reasoning ماڈلز میں آپ آؤٹ پٹ کو مختلف طریقے سے ہدایت دیتے ہیں:
  - **پرامپٹ انجینئرنگ** واضح ہدایات، مثالیں، اور ساختہ آؤٹ پٹ (سبق دیکھیں [04 - پرامپٹ انجینئرنگ](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) وہ کام کرتے ہیں جو پہلے sampling controls کرتے تھے۔
  - **Reasoning controls** reasoning effort جیسے پیرامیٹرز/verbosity کے ساتھ مل کر reasoning کی گہرائی، تاخیر اور لاگت کے درمیان توازن قائم کرتے ہیں۔

  مختصراً: `temperature`/`top_p` اب بھی بہت سے ماڈلز پر قابلِ استعمال ہیں (Llama، Mistral، Phi، اور GPT-4.x فیملی، اگرچہ GPT-4.x کو فرسودہ قرار دیا جا رہا ہے)لیکن رجحان GPT-5 جیسے reasoning ماڈلز میں پرامپٹ انجینئرنگ اور reasoning controls کی طرف ہے۔

## اسائنمنٹ

اس اسائنمنٹ کے لیے آپ خود منتخب کر سکتے ہیں کہ کیا بنانا ہے۔

یہاں چند تجاویز ہیں:

- ریسپی جنریٹر ایپ کو مزید بہتر بنانے کے لیے اس میں تبدیلیاں کریں۔ temperature کی مختلف قدروں اور پرامپٹس کے ساتھ تجربہ کریں اور دیکھیں کہ آپ کیا بنا سکتے ہیں۔
- ایک "اسٹڈی بڈی" بنائیں۔ یہ ایپ کسی موضوع، مثلاً Python، کے بارے میں سوالات کے جواب دے سکے۔ آپ ایسے پرامپٹس استعمال کر سکتے ہیں جیسے "Python میں فلاں موضوع کیا ہے؟" یا ایسا پرامپٹ دے سکتے ہیں جس میں کسی موضوع کے لیے کوڈ دکھانے کو کہا جائے۔
- ایک ہسٹری بوٹ بنائیں جو تاریخ کو زندہ کر دے۔ بوٹ کو کسی تاریخی شخصیت کا کردار ادا کرنے کی ہدایت دیں اور اس سے اس کی زندگی اور دور کے بارے میں سوالات پوچھیں۔

## حل

### اسٹڈی بڈی

نیچے ایک ابتدائی پرامپٹ دیا گیا ہے؛ دیکھیں کہ آپ اسے کیسے استعمال کر سکتے ہیں اور اپنی پسند کے مطابق بدل سکتے ہیں۔

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ہسٹری بوٹ

یہاں کچھ پرامپٹس ہیں جو آپ استعمال کر سکتے ہیں:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## علم کی جانچ

temperature کا تصور کیا کرتا ہے؟

1. یہ طے کرتا ہے کہ آؤٹ پٹ کتنا بے ترتیب ہوگا۔
1. یہ جواب کا حجم طے کرتا ہے۔
1. یہ طے کرتا ہے کہ کتنے ٹوکنز استعمال ہوں گے۔

## 🚀 چیلنج

اسائنمنٹ پر کام کرتے ہوئے temperature کی قدر بدل کر دیکھیں؛ اسے 0، 0.5 اور 1 پر سیٹ کرنے کی کوشش کریں۔ یاد رکھیں کہ 0 پر تنوع سب سے کم اور 1 پر سب سے زیادہ ہوتا ہے۔ آپ کی ایپ کے لیے کون سی قدر بہترین ہے؟

## بہت خوب! اپنا سیکھنے کا سفر جاری رکھیں

یہ سبق مکمل کرنے کے بعد ہمارا [Generative AI سیکھنے کا مجموعہ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) دیکھیں تاکہ آپ Generative AI کے اپنے علم کو مزید بہتر بناتے رہیں!

سبق 7 پر جائیں، جہاں ہم دیکھیں گے کہ کیسے [چیٹ ایپلی کیشنز بنائی جائیں](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->