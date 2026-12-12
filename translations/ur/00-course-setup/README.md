# اس کورس کے ساتھ آغاز کریں

ہمیں بہت خوشی ہے کہ آپ یہ کورس شروع کر رہے ہیں، اور یہ دیکھنے کے لیے بے تاب ہیں کہ جنریٹو AI سے متاثر ہو کر آپ کیا بناتے ہیں!

آپ کی کامیابی یقینی بنانے کے لیے، اس صفحے پر سیٹ اپ کے مراحل، تکنیکی تقاضے، اور ضرورت پڑنے پر مدد حاصل کرنے کے طریقے بیان کیے گئے ہیں۔

## سیٹ اپ کے مراحل

یہ کورس شروع کرنے کے لیے، آپ کو درج ذیل مراحل مکمل کرنے ہوں گے۔

### 1. اس ریپو کی فورک بنائیں

[اس پورے ریپو کی فورک بنائیں](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) اپنے GitHub اکاؤنٹ میں، تاکہ آپ کوڈ میں تبدیلی کر سکیں اور چیلنجز مکمل کر سکیں۔ آپ اس ریپو کو [اسٹار (🌟) بھی کر سکتے ہیں](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) تاکہ اسے اور اس سے متعلقہ ریپوز کو آسانی سے ڈھونڈ سکیں۔

### 2. ایک codespace بنائیں

کوڈ چلاتے وقت انحصار سے متعلق مسائل سے بچنے کے لیے، ہم تجویز کرتے ہیں کہ یہ کورس [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

اپنی فورک میں: **Code -> Codespaces -> New on main**

![ایک ڈائیلاگ جس میں codespace بنانے کے بٹن دکھائے گئے ہیں](../../../translated_images/ur/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI کی مثالوں کے لیے ایک سیکرٹ شامل کریں

1. ⚙️ گیئر آئیکن -> کمانڈ پیلیٹ-> Codespaces : صارف کے سیکرٹس کا نظم کریں -> ایک نیا سیکرٹ شامل کریں۔
2. نام OPENAI_API_KEY، اپنی کلید پیسٹ کریں، اور Save پر کلک کریں۔

کے لیے [سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)، API کلید والا یہ مرحلہ چھوڑ دیں۔ اس کے Python اور .NET نمونے Foundry پروجیکٹ میں سائن ان کرنے کے لیے Microsoft Entra ID استعمال کرتے ہیں۔ سبق کے اپنے انحصار اور ماحول کے سیٹ اپ کی ہدایات پر عمل کریں، بشمول Python 3.12 یا اس کے بعد کا ورژن (تجویز کردہ ورژن 3.14.11 ہے) یا .NET 8 SDK یا اس کے بعد کا ورژن۔

### 3. آگے کیا کریں؟

| میں چاہتا/چاہتی ہوں…          | یہاں جائیں…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| سبق 1 شروع کریں      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| آف لائن کام کریں        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ایک LLM فراہم کنندہ سیٹ اپ کریں | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| دوسرے سیکھنے والوں سے ملیں | [ہمارے Discord میں شامل ہوں](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## مسائل کا حل


| علامت                                   | حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| کنٹینر کی تعمیر اٹک گئی ہے > 10 منٹ            | **Codespaces ➜ “کنٹینر دوبارہ بنائیں”**                            |
| `python: command not found`               | ٹرمینل منسلک نہیں ہوا؛ کلک کریں **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI سے            | غلط / میعاد ختم `OPENAI_API_KEY`                                |
| VS Code میں “Dev container mounting…” دکھائی دیتا ہے   | براؤزر ٹیب ریفریش کریں—کبھی کبھی Codespaces کا کنکشن منقطع ہو جاتا ہے   |
| نوٹ بک کرنل غائب ہے                   | نوٹ بک مینو ➜ **کرنل ▸ کرنل منتخب کریں ▸ Python 3**           |

   Unix پر مبنی سسٹمز:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **فائل میں ترمیم کریں `.env` فائل**: کھولیں `.env` فائل کسی ٹیکسٹ ایڈیٹر میں (مثلاً VS Code، Notepad++، یا کوئی اور ایڈیٹر)کھولیں۔ فائل میں درج ذیل لائنیں شامل کریں، اور پلیس ہولڈرز کی جگہ اپنے Microsoft Foundry Models کے اصل اینڈپوائنٹ اور کلید درج کریں (دیکھیں [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) یہ معلومات حاصل کرنے کا طریقہ جاننے کے لیے):

   > **نوٹ:** استعمال کریں [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) میزبانی شدہ ماڈلز کے لیے۔ [سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ماڈل API کلیدوں کے بجائے Microsoft Entra ID استعمال کرتا ہے؛ اس سبق کے اندر دی گئی سیٹ اپ ہدایات پر عمل کریں۔

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فائل محفوظ کریں**: تبدیلیاں محفوظ کریں اور ٹیکسٹ ایڈیٹر بند کریں۔

5. **انسٹال کریں `python-dotenv`**: اگر آپ نے ابھی تک انسٹال نہیں کیا، تو آپ کو یہ انسٹال کرنا ہوگا `python-dotenv` پیکیج، تاکہ ماحول کے متغیرات کو `.env` فائل سے اپنی Python ایپلیکیشن میں لوڈ کیا جا سکے۔ آپ اسے اس طرح انسٹال کر سکتے ہیں `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **اپنی Python اسکرپٹ میں ماحول کے متغیرات لوڈ کریں**: اپنی Python اسکرپٹ میں `python-dotenv` پیکیج استعمال کریں، تاکہ ماحول کے متغیرات `.env` فائل سے لوڈ کیے جا سکیں:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

بس، ہوگیا! آپ نے کامیابی سے ایک `.env` فائل بنائی، اس میں اپنے Microsoft Foundry Models کی اسناد شامل کیں، اور انہیں اپنی Python ایپلیکیشن میں لوڈ کیا۔

## اپنے کمپیوٹر پر مقامی طور پر کیسے چلائیں

Python کی مثالیں مقامی طور پر چلانے کے لیے، [Python 3.14.11 انسٹال کریں](https://www.python.org/downloads/release/python-31411/) اور [مقامی سیٹ اپ گائیڈ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)پر عمل کریں۔ کورس کے لیے Python 3.12 کم از کم درکار ہے۔ سبق 17 کے اپنے انحصار ہیں؛ اس کے .NET متبادل کے لیے .NET 8 SDK یا اس کے بعد کا ورژن درکار ہے۔

اس کے بعد ریپوزٹری استعمال کرنے کے لیے، آپ کو اسے کلون کرنا ہوگا:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

جب آپ تمام فائلیں حاصل کر لیں، تو آپ شروع کر سکتے ہیں!

## اختیاری مراحل

### Miniconda انسٹال کرنا

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) انسٹال کرنے کا ایک ہلکا پھلکا پروگرام ہے [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python، اور کچھ پیکیجز۔
Conda بذاتِ خود ایک پیکیج مینیجر ہے، جو مختلف Python [**ورچوئل ماحول**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) اور پیکیجز کے درمیان سیٹ اپ اور تبدیلی کو آسان بناتا ہے۔ یہ ایسے پیکیجز انسٹال کرنے کے لیے بھی مفید ہے جو `pip`.

آپ [MiniConda کی انسٹالیشن گائیڈ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) پر عمل کرکے اسے سیٹ اپ کر سکتے ہیں۔

Miniconda انسٹال کرنے کے بعد، آپ کو [ریپوزٹری](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (کلون کرنی ہوگی، اگر آپ نے پہلے سے ایسا نہیں کیا ہے)

فراہم کردہ `.devcontainer/environment.yml` فائل استعمال کریں۔ یہ Conda کے
چینل میں دستیاب Python کا تازہ ترین `defaults` 3.14 پیچ ورژن منتخب کرتی ہے:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda کی ریلیز Python.org کے مقابلے میں تاخیر سے دستیاب ہو سکتی ہیں۔ Python 3.14.11 کا بالکل یہی ورژن استعمال کرنے کے لیے،
میں Python کے مقامی آپشن [مقامی سیٹ اپ گائیڈ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
پر عمل کریں۔ ایسے سبق کے لیے جس کی اپنی requirements فائل ہو، ایک علیحدہ ماحول بنائیں اور
ان requirements کو انسٹال کریں، بجائے اس کے کہ مختلف SDK اسٹیکس کو ایک ساتھ ملائیں۔

یہ کام مکمل ہونے کے بعد، آپ اپنی کمانڈ لائن/ٹرمینل

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

میں نیچے دیے گئے کمانڈز چلا کر اپنا Conda ماحول بنا سکتے ہیں۔ اگر کسی مسئلے کا سامنا ہو تو [Conda ماحول سے متعلق گائیڈ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) دیکھیں۔

### Python سپورٹ ایکسٹینشن کے ساتھ Visual Studio Code استعمال کرنا

ہم تجویز کرتے ہیں کہ اس کورس کے لیے [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ایڈیٹر میں [Python سپورٹ ایکسٹینشن](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) انسٹال کرکے استعمال کریں۔ تاہم، یہ محض ایک تجویز ہے، لازمی شرط نہیں۔

> **نوٹ**: کورس ریپوزٹری کو VS Code میں کھولنے سے آپ کو پروجیکٹ کنٹینر کے اندر سیٹ اپ کرنے کا اختیار ملتا ہے۔ اس کی وجہ یہ ہے کہ کورس ریپوزٹری میں ایک [خصوصی `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ڈائریکٹری موجود ہے۔ اس بارے میں آگے مزید بتایا جائے گا۔

> **نوٹ**: ریپوزٹری کلون کرکے VS Code میں کھولنے کے بعد، یہ خود بخود آپ کو Python سپورٹ ایکسٹینشن انسٹال کرنے کی تجویز دے گا۔

> **نوٹ**: اگر VS Code آپ کو ریپوزٹری کنٹینر میں دوبارہ کھولنے کی تجویز دے، تو مقامی طور پر انسٹال کردہ Python ورژن استعمال کرنے کے لیے اس درخواست کو مسترد کر دیں۔

### براؤزر میں Jupyter استعمال کرنا

آپ اس پروجیکٹ پر کام کرنے کے لیے [Jupyter ماحول](https://jupyter.org?WT.mc_id=academic-105485-koreyst) براہِ راست اپنے براؤزر میں بھی استعمال کر سکتے ہیں۔ کلاسک Jupyter اور [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) دونوں آٹو کمپلیشن، کوڈ ہائی لائٹنگ وغیرہ جیسی سہولتوں کے ساتھ کام کرنے کا ایک خوشگوار ماحول فراہم کرتے ہیں۔

Jupyter کو مقامی طور پر شروع کرنے کے لیے، ٹرمینل/کمانڈ لائن میں کورس کی ڈائریکٹری پر جائیں اور یہ کمانڈ چلائیں:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

اس سے Jupyter شروع ہو جائے گا، اور اس تک رسائی کا URL کمانڈ لائن ونڈو میں دکھایا جائے گا۔

URL کھولنے کے بعد، آپ کو کورس کا خاکہ دکھائی دینا چاہیے اور آپ کسی بھی `*.ipynb` فائل پر جا سکیں گے۔ مثال کے طور پر، `08-building-search-applications/python/oai-solution.ipynb`.

### کنٹینر میں چلانا

اپنے کمپیوٹر یا Codespace پر ہر چیز سیٹ اپ کرنے کا ایک متبادل یہ ہے کہ [کنٹینر](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)استعمال کریں۔ کورس ریپوزٹری میں موجود خصوصی `.devcontainer` فولڈر VS Code کو پروجیکٹ کنٹینر کے اندر سیٹ اپ کرنے کے قابل بناتا ہے۔ Codespaces کے علاوہ، اس کے لیے Docker انسٹال کرنا ہوگا اور سچ پوچھیں تو اس میں کچھ محنت لگتی ہے، اس لیے ہم صرف انہی لوگوں کو اس کی تجویز دیتے ہیں جنہیں کنٹینرز کے ساتھ کام کرنے کا تجربہ ہو۔

GitHub Codespaces استعمال کرتے وقت اپنی API کلیدوں کو محفوظ رکھنے کے بہترین طریقوں میں سے ایک Codespace Secrets استعمال کرنا ہے۔ مزید جاننے کے لیے براہِ کرم [Codespaces سیکرٹس کے انتظام سے متعلق گائیڈ](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) پر عمل کریں۔


## اسباق اور تکنیکی تقاضے

اس کورس میں "Learn" اسباق جنریٹو AI کے تصورات کی وضاحت کرتے ہیں، جبکہ "Build" اسباق میں عملی کوڈ کی مثالیں موجود ہیں، جہاں ممکن ہو **Python** اور **TypeScript** میں۔

کوڈنگ کے اسباق کے لیے، ہم Microsoft Foundry میں Azure OpenAI استعمال کرتے ہیں۔ آپ کو Azure سبسکرپشن اور ایک API کلید درکار ہوگی۔ رسائی کھلی ہے—درخواست دینے کی ضرورت نہیں—لہٰذا آپ [Microsoft Foundry ریسورس بنا کر ایک ماڈل ڈیپلائے کر سکتے ہیں](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) تاکہ اپنا اینڈپوائنٹ اور کلید حاصل کر سکیں۔

ہر کوڈنگ سبق میں ایک `README.md` فائل بھی شامل ہے، جس میں آپ کچھ بھی چلائے بغیر کوڈ اور نتائج دیکھ سکتے ہیں۔

## پہلی بار Azure OpenAI سروس استعمال کرنا

اگر آپ پہلی بار Azure OpenAI سروس استعمال کر رہے ہیں، تو یہ گائیڈ دیکھیں کہ کیسے [Azure OpenAI سروس کا ریسورس بنائیں اور ڈیپلائے کریں۔](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## پہلی بار OpenAI API استعمال کرنا

اگر آپ پہلی بار OpenAI API استعمال کر رہے ہیں، تو یہ گائیڈ دیکھیں کہ کیسے [انٹرفیس بنائیں اور استعمال کریں۔](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## دوسرے سیکھنے والوں سے ملیں

ہم نے اپنے آفیشل [AI Community Discord سرور](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) میں دوسرے سیکھنے والوں سے ملنے کے لیے چینلز بنائے ہیں۔ یہ ہم خیال کاروباری افراد، تخلیق کاروں، طلبہ اور جنریٹو AI میں اپنی مہارت بڑھانے کے خواہش مند ہر شخص سے رابطے کا بہترین طریقہ ہے۔

[![Discord چینل میں شامل ہوں](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

پروجیکٹ ٹیم بھی اس Discord سرور پر موجود ہوگی تاکہ سیکھنے والوں کی مدد کر سکے۔

## تعاون کریں

یہ کورس ایک اوپن سورس اقدام ہے۔ اگر آپ کو بہتری کی گنجائش یا کوئی مسئلہ نظر آئے، تو براہِ کرم ایک [پُل ریکویسٹ](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) بنائیں یا ایک [GitHub ایشو](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

درج کریں۔ پروجیکٹ ٹیم تمام تعاون کا جائزہ لے گی۔ اوپن سورس میں تعاون کرنا جنریٹو AI میں اپنا کیریئر بنانے کا ایک شاندار طریقہ ہے۔

زیادہ تر تعاون کے لیے آپ کو Contributor License Agreement سے اتفاق کرنا ہوگا (CLA) جس میں آپ اقرار کرتے ہیں کہ آپ کو اپنے تعاون کو استعمال کرنے کے حقوق ہمیں دینے کا حق حاصل ہے، اور آپ واقعی یہ حقوق ہمیں دیتے ہیں۔ تفصیلات کے لیے ملاحظہ کریں [CLA، Contributor License Agreement کی ویب سائٹ](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

اہم: اس ریپوزٹری میں متن کا ترجمہ کرتے وقت، براہِ کرم مشینی ترجمہ استعمال نہ کریں۔ ہم کمیونٹی کے ذریعے تراجم کی تصدیق کریں گے، اس لیے صرف انہی زبانوں میں ترجمے کے لیے رضاکار بنیں جن پر آپ کو عبور حاصل ہو۔

جب آپ پُل ریکویسٹ جمع کرائیں گے، تو CLA-bot خودکار طور پر تعین کرے گا کہ آیا آپ کو CLA فراہم کرنا ہے، اور PR کو مناسب طریقے سے نشان زد کرے گا (مثلاً لیبل، تبصرہ)۔ بس بوٹ کی فراہم کردہ ہدایات پر عمل کریں۔ CLA استعمال کرنے والی تمام ریپوزٹریز میں آپ کو یہ کام صرف ایک بار کرنا ہوگا۔

اس پروجیکٹ نے [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)اپنایا ہے۔ مزید معلومات کے لیے Code of Conduct کے اکثر پوچھے گئے سوالات پڑھیں یا رابطہ کریں [Email opencode](mailto:opencode@microsoft.com) اگر آپ کے مزید سوالات یا تبصرے ہوں۔

## آئیے شروع کریں

اب جب کہ آپ نے اس کورس کو مکمل کرنے کے لیے درکار مراحل پورے کر لیے ہیں، تو آئیے اس [جنریٹو AI اور LLMs کے تعارف](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->