# اس کورس کے ساتھ آغاز

ہمیں بہت خوشی ہے کہ آپ یہ کورس شروع کر رہے ہیں، اور یہ دیکھنے کے لیے پُرجوش ہیں کہ جنریٹو AI سے متاثر ہو کر آپ کیا بناتے ہیں!

آپ کی کامیابی یقینی بنانے کے لیے، اس صفحے پر سیٹ اپ کے مراحل، تکنیکی تقاضوں اور ضرورت پڑنے پر مدد حاصل کرنے کے طریقوں کا خاکہ دیا گیا ہے۔

## سیٹ اپ کے مراحل

اس کورس کو شروع کرنے کے لیے، آپ کو درج ذیل مراحل مکمل کرنے ہوں گے۔

سب سے پہلے منتخب کریں کہ آپ کا **ماڈل** کہاں چلے گا۔ اپنے لیپ ٹاپ پر Python چلانے سے
سبق خودبخود آف لائن نہیں ہو جاتا: کلاؤڈ کے نمونے اب بھی درخواستیں بھیجتے ہیں
اپنے طے شدہ فراہم کنندہ کو۔ ماڈل منتخب کرنے یا تعیناتی کے لیے ادائیگی کرنے سے پہلے [فراہم کنندہ اور لائف سائیکل گائیڈ](./03-providers.md?WT.mc_id=academic-105485-koreyst)
دیکھ لیں۔

| آپ کا مقصد | ابتدائی طریقۂ کار |
| --- | --- |
| Microsoft Foundry کے کلاؤڈ ماڈلز استعمال کریں | اس پر عمل کریں: [کلاؤڈ فراہم کنندہ کا سیٹ اپ](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)۔ ہر ماڈل کے لیے تعیناتی، اجازت یافتہ توثیقی طریقہ اور لائف سائیکل کی جانچ درکار ہے۔ |
| API keys غیر فعال رکھنے والا Foundry وسیلہ استعمال کریں | استعمال کریں [بغیر کلید والا Lesson 06 کا Python نمونہ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) یا Lesson 17 کا اپنا سیٹ اپ۔ کلید پر مبنی دیگر نمونوں میں تبدیلی درکار ہے؛ صرف CLI میں سائن اِن کرنے سے ان کی توثیق کا طریقہ نہیں بدلتا۔ |
| ڈاؤن لوڈ کردہ ماڈل اپنے آلے پر دیکھیں | اس پر عمل کریں: [Foundry Local کا متنی تشخیصی ٹیسٹ](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)۔ یہ ایک اختیاری ابتدائی جانچ ہے، کلاؤڈ لیبز کا چھ ماہ کے لیے منظور شدہ متبادل نہیں۔ اسے Codespaces سے باہر، مقامی طور پر چلائیں۔ |

### 1. اس Repo کی فورک بنائیں

[اس پورے ریپو کی فورک بنائیں](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) اور اپنے GitHub اکاؤنٹ میں رکھیں تاکہ آپ کوڈ میں تبدیلی کر سکیں اور چیلنجز مکمل کر سکیں۔ آپ یہ بھی کر سکتے ہیں [اسے اسٹار (🌟) کریں](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) تاکہ اسے اور متعلقہ ریپوز کو آسانی سے تلاش کر سکیں۔

### 2. ایک codespace بنائیں

کوڈ چلاتے وقت انحصار سے متعلق مسائل سے بچنے کے لیے، ہم تجویز کرتے ہیں کہ یہ کورس [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

میں اپنی فورک کھولیں: **Code -> Codespaces -> main پر نیا**

![Codespace بنانے کے بٹن دکھانے والا ڈائیلاگ](../../../translated_images/ur/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI کی مثالوں کے لیے ایک secret شامل کریں

1. ⚙️ گیئر کا آئیکن -> Command Pallete-> Codespaces : Manage user secret -> ایک نیا secret شامل کریں۔
2. نام OPENAI_API_KEY, اپنی کلید چسپاں کریں، پھر Save دبائیں۔

کے لیے [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), API key والا یہ مرحلہ چھوڑ دیں۔ اس کے Python اور .NET نمونے Foundry پروجیکٹ کے ساتھ Microsoft Entra ID سائن اِن استعمال کرتے ہیں۔ سبق کے اپنے انحصار اور ماحول کے سیٹ اپ پر عمل کریں، بشمول Python 3.12+ (3.14.11 تجویز کردہ) یا .NET 8 SDK یا اس کے بعد کا ورژن۔

### 3. آگے کیا؟

| میں چاہتا/چاہتی ہوں کہ…          | یہاں جائیں…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| سبق 1 شروع کریں      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| آف لائن کام کریں        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ایک LLM فراہم کنندہ سیٹ اپ کریں | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| دوسرے سیکھنے والوں سے ملیں | [ہمارے Discord میں شامل ہوں](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## مسائل کا حل


| علامت                                   | حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| کنٹینر کی تعمیر اٹکی ہوئی ہے > 10 منٹ            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | ٹرمینل منسلک نہیں ہوا؛ کلک کریں **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI سے            | غلط / میعاد ختم `OPENAI_API_KEY`                                |
| VS Code میں “Dev container mounting…” دکھائی دے رہا ہے   | براؤزر ٹیب تازہ کریں—کبھی کبھار Codespaces کا کنکشن منقطع ہو جاتا ہے   |
| نوٹ بک کرنل غائب ہے                   | نوٹ بک مینو ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix پر مبنی نظام:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ترمیم کریں `.env` فائل**: کھولیں `.env` فائل کو متن کے ایڈیٹر میں (مثلاً VS Code، Notepad++ یا کوئی اور ایڈیٹر)کھولیں۔ فائل میں درج ذیل سطریں شامل کریں اور پلیس ہولڈرز کی جگہ اپنے Microsoft Foundry Models endpoint اور key درج کریں (ملاحظہ کریں [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) یہ معلومات حاصل کرنے کا طریقہ:):

   > **نوٹ:** استعمال کریں [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) میزبانی شدہ ماڈلز کے لیے۔ [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ماڈل API keys کے بجائے Microsoft Entra ID استعمال کرتا ہے؛ سبق میں دیے گئے سیٹ اپ پر عمل کریں۔

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فائل محفوظ کریں**: تبدیلیاں محفوظ کریں اور متن کا ایڈیٹر بند کریں۔

5. **انسٹال کریں `python-dotenv`**: اگر آپ نے پہلے سے انسٹال نہیں کیا تو، آپ کو `python-dotenv` پیکیج انسٹال کرنا ہوگا تاکہ ماحول کے متغیرات `.env` فائل سے آپ کی Python ایپلیکیشن میں لوڈ کیے جا سکیں۔ اسے آپ اس طرح انسٹال کر سکتے ہیں `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **اپنی Python اسکرپٹ میں ماحول کے متغیرات لوڈ کریں**: اپنی Python اسکرپٹ میں استعمال کریں `python-dotenv` پیکیج تاکہ ماحول کے متغیرات `.env` فائل سے لوڈ کیے جا سکیں:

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

بس، اتنا ہی!! آپ نے کامیابی سے `.env` فائل بنائی، اپنے Microsoft Foundry Models کی اسناد شامل کیں، اور انہیں اپنی Python ایپلیکیشن میں لوڈ کیا۔

## اپنے کمپیوٹر پر مقامی طور پر کیسے چلائیں

Python کی مثالیں مقامی طور پر چلانے کے لیے، [Python 3.14.11 انسٹال کریں](https://www.python.org/downloads/release/python-31411/) اور [مقامی سیٹ اپ گائیڈ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)پر عمل کریں۔ کورس کے لیے Python 3.12 کم از کم درکار ہے۔ Lesson 17 کے انحصار الگ ہیں؛ اس کے .NET متبادل کے لیے .NET 8 SDK یا اس کے بعد کا ورژن درکار ہے۔

اس کے بعد ریپوزٹری استعمال کرنے کے لیے، آپ کو اسے کلون کرنا ہوگا:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

جب آپ تمام فائلیں حاصل کر لیں، تو آپ شروع کر سکتے ہیں!

## اختیاری مراحل

### Miniconda انسٹال کرنا

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ایک ہلکا پھلکا انسٹالر ہے جو انسٹال کرنے کے لیے استعمال ہوتا ہے [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python اور چند پیکیجز بھی۔
Conda خود ایک پیکیج مینیجر ہے، جو Python کے مختلف [**ورچوئل ماحول**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) اور پیکیجز ترتیب دینا اور ان کے درمیان تبدیلی آسان بناتا ہے۔ یہ ان پیکیجز کو انسٹال کرنے میں بھی کارآمد ہے جو دستیاب نہیں ہوتے `pip`.

آپ پیروی کر سکتے ہیں [MiniConda انسٹالیشن گائیڈ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) اور اسے سیٹ اپ کر سکتے ہیں۔

Miniconda انسٹال کرنے کے بعد، آپ کو [ریپوزٹری](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (کلون کرنی ہوگی، اگر آپ نے پہلے سے ایسا نہیں کیا۔)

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

Conda کی ریلیزز Python.org سے آنے والی ریلیزز سے پیچھے رہ سکتی ہیں۔ Python 3.14.11 کا عین ورژن استعمال کرنے کے لیے،
مقامی Python والے طریقے پر عمل کریں [مقامی سیٹ اپ گائیڈ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
کسی ایسے سبق کے لیے جس کی اپنی requirements فائل ہو، الگ ماحول بنائیں اور
ان requirements کو انسٹال کریں، بجائے اس کے کہ SDK کے مختلف مجموعے آپس میں ملائیں۔

یہ مکمل ہو جانے کے بعد، آپ اپنی کمانڈ لائن میں نیچے دیے گئے کمانڈز چلا کر اپنا Conda ماحول بنا سکتے ہیں/ٹرمینل

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

رجوع کریں [Conda ماحول کی گائیڈ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) اگر آپ کو کوئی مسئلہ پیش آئے۔

### Python سپورٹ ایکسٹینشن کے ساتھ Visual Studio Code استعمال کرنا

ہم تجویز کرتے ہیں کہ آپ استعمال کریں [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ایڈیٹر، جس میں [Python سپورٹ ایکسٹینشن](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) اس کورس کے لیے انسٹال ہو۔ تاہم، یہ محض ایک تجویز ہے، لازمی شرط نہیں۔

> **نوٹ**: کورس کی ریپوزٹری VS Code میں کھولنے سے آپ کو پروجیکٹ کو کنٹینر کے اندر سیٹ اپ کرنے کا اختیار ملتا ہے۔ اس کی وجہ کورس ریپوزٹری میں موجود [خصوصی `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ڈائریکٹری ہے۔ اس بارے میں مزید آگے بتایا گیا ہے۔

> **نوٹ**: ریپوزٹری کلون کرکے VS Code میں کھولنے کے بعد، یہ خودکار طور پر آپ کو Python سپورٹ ایکسٹینشن انسٹال کرنے کا مشورہ دے گا۔

> **نوٹ**: اگر VS Code آپ کو ریپوزٹری کنٹینر میں دوبارہ کھولنے کا مشورہ دے، تو یہ درخواست مسترد کریں تاکہ مقامی طور پر انسٹال شدہ Python استعمال کر سکیں۔

### براؤزر میں Jupyter استعمال کرنا

آپ اس پروجیکٹ پر کام بھی کر سکتے ہیں [Jupyter ماحول](https://jupyter.org?WT.mc_id=academic-105485-koreyst) براہِ راست اپنے براؤزر میں۔ روایتی Jupyter اور [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) خودکار تکمیل، کوڈ کی نمایاں کاری وغیرہ جیسی خصوصیات کے ساتھ کافی خوشگوار ڈیولپمنٹ ماحول فراہم کرتے ہیں۔

Jupyter مقامی طور پر شروع کرنے کے لیے، ٹرمینل کھولیں/کمانڈ لائن میں کورس کی ڈائریکٹری پر جائیں اور یہ چلائیں:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

اس سے Jupyter کا ایک انسٹینس شروع ہوگا اور اس تک رسائی کا URL کمانڈ لائن ونڈو میں دکھایا جائے گا۔

URL کھولنے کے بعد، آپ کو کورس کا خاکہ نظر آنا چاہیے اور کسی بھی `*.ipynb` فائل پر جا سکنا چاہیے۔ مثلاً، `08-building-search-applications/python/oai-solution.ipynb`.

### کنٹینر میں چلانا

اپنے کمپیوٹر یا Codespace پر ہر چیز سیٹ اپ کرنے کا ایک متبادل یہ ہے کہ [کنٹینر](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)استعمال کریں۔ خصوصی `.devcontainer` کورس ریپوزٹری میں موجود فولڈر VS Code کے لیے پروجیکٹ کو کنٹینر میں سیٹ اپ کرنا ممکن بناتا ہے۔ Codespaces سے باہر اس کے لیے Docker انسٹال کرنا ہوگا اور سچ پوچھیں تو اس میں کچھ محنت لگتی ہے، اس لیے ہم اسے صرف ان لوگوں کے لیے تجویز کرتے ہیں جنہیں کنٹینرز کے ساتھ کام کرنے کا تجربہ ہو۔

GitHub Codespaces استعمال کرتے وقت اپنی API keys محفوظ رکھنے کے بہترین طریقوں میں سے ایک Codespace Secrets استعمال کرنا ہے۔ براہِ کرم اس [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) گائیڈ پر عمل کریں تاکہ مزید جان سکیں۔


## اسباق اور تکنیکی تقاضے

اس کورس میں ایسے ”سیکھیں“ اسباق ہیں جو جنریٹو AI کے تصورات سمجھاتے ہیں، اور ایسے ”بنائیں“ اسباق ہیں جن میں عملی کوڈ کی مثالیں دونوں میں شامل ہیں **Python** اور **TypeScript** جہاں ممکن ہو۔

کوڈنگ کے بہت سے اسباق Microsoft Foundry میں Azure OpenAI استعمال کرتے ہیں۔ آپ کو Azure
سبسکرپشن، اہل ماڈل کی تعیناتی اور اس نمونے کے ذریعے معاونت یافتہ توثیقی طریقہ درکار ہے۔ ماڈل تک رسائی، ریجن، کوٹا اور لائف سائیکل مختلف ہو سکتے ہیں۔
اس پر عمل کریں
[فراہم کنندہ کا سیٹ اپ](./03-providers.md?WT.mc_id=academic-105485-koreyst) بجائے اس کے کہ
یہ فرض کیا جائے کہ ہر وسیلہ API keys کی اجازت دیتا ہے یا کیٹلاگ کا ہر ماڈل تعینات کیا جا سکتا ہے۔

ہر کوڈنگ سبق میں ایک `README.md` فائل بھی شامل ہے جس میں آپ کوڈ اور نتائج دیکھ سکتے ہیں، بغیر کچھ چلائے۔

## پہلی بار Azure OpenAI سروس استعمال کرنا

اگر آپ پہلی بار Azure OpenAI سروس استعمال کر رہے ہیں، تو اس گائیڈ پر عمل کریں کہ کیسے [Azure OpenAI سروس کا وسیلہ بنائیں اور تعینات کریں۔](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## پہلی بار OpenAI API استعمال کرنا

اگر آپ پہلی بار OpenAI API استعمال کر رہے ہیں، تو یہ گائیڈ دیکھیں کہ کیسے [انٹرفیس بنائیں اور استعمال کریں۔](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## دوسرے سیکھنے والوں سے ملیں

ہم نے اپنے سرکاری [AI Community Discord سرور](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) میں دوسرے سیکھنے والوں سے ملنے کے لیے چینلز بنائے ہیں۔ ہم خیال کاروباری افراد، تخلیق کاروں، طلبہ اور جنریٹو AI میں اپنی مہارت بڑھانے کے خواہش مند ہر فرد سے رابطے کا یہ بہترین طریقہ ہے۔

[![Discord چینل میں شامل ہوں](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

پروجیکٹ ٹیم بھی اس Discord سرور پر موجود ہوگی تاکہ سیکھنے والوں کی مدد کر سکے۔

## حصہ ڈالیں

یہ کورس ایک اوپن سورس اقدام ہے۔ اگر آپ کو بہتری کی گنجائش یا مسائل نظر آئیں، تو براہِ کرم بنائیں [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) یا درج کریں [GitHub کا مسئلہ](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

پروجیکٹ ٹیم تمام شراکتوں پر نظر رکھے گی۔ اوپن سورس میں حصہ ڈالنا جنریٹو AI میں اپنا کیریئر بنانے کا ایک بہترین طریقہ ہے۔

زیادہ تر شراکتوں کے لیے آپ کو شراکت دار کے لائسنس کے معاہدے سے اتفاق کرنا ہوگا (CLA) جس میں آپ اعلان کرتے ہیں کہ آپ کو اپنی شراکت کے استعمال کے حقوق دینے کا اختیار حاصل ہے اور آپ حقیقتاً ہمیں یہ حقوق دیتے ہیں۔ تفصیلات کے لیے ملاحظہ کریں [CLA، Contributor License Agreement کی ویب سائٹ](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

اہم: اس ریپوزٹری میں متن کا ترجمہ کرتے وقت، براہِ کرم مشینی ترجمہ استعمال نہ کریں۔ ہم کمیونٹی کے ذریعے ترجموں کی تصدیق کریں گے، لہٰذا صرف ان زبانوں کے ترجمے کے لیے رضاکار بنیں جن میں آپ مہارت رکھتے ہیں۔

جب آپ pull request جمع کرائیں گے، تو CLA-bot خودکار طور پر تعین کرے گا کہ آیا آپ کو CLA فراہم کرنا ہے، اور PR کو مناسب طور پر نشان زد کرے گا (مثلاً، لیبل یا تبصرہ)۔ بس بوٹ کی دی گئی ہدایات پر عمل کریں۔ ہمارے CLA استعمال کرنے والی تمام ریپوزٹریز میں آپ کو یہ صرف ایک بار کرنا ہوگا۔

اس پروجیکٹ نے اختیار کیا ہے [Microsoft کا Open Source ضابطۂ اخلاق](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)۔ مزید معلومات کے لیے ضابطۂ اخلاق کے اکثر پوچھے گئے سوالات پڑھیں یا رابطہ کریں [Email opencode](mailto:opencode@microsoft.com) مزید سوالات یا تبصروں کے لیے۔

## آئیے شروع کرتے ہیں

اب جبکہ آپ اس کورس کو مکمل کرنے کے لیے ضروری مراحل مکمل کر چکے ہیں، آئیے ایک [جنریٹو اے آئی اور ایل ایل ایمز کا تعارف](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->