# اس کورس کا آغاز

ہم بہت پرجوش ہیں کہ آپ یہ کورس شروع کر رہے ہیں اور دیکھیں گے کہ Generative AI سے آپ کو کیا بنانے کی ترغیب ملتی ہے!

آپ کی کامیابی یقینی بنانے کے لیے، اس صفحے پر سیٹ اپ کے مراحل، تکنیکی تقاضے اور ضرورت پڑنے پر مدد حاصل کرنے کے طریقے درج ہیں۔

## سیٹ اپ کے مراحل

یہ کورس شروع کرنے کے لیے آپ کو درج ذیل مراحل مکمل کرنا ہوں گے۔

### 1. اس ریپوزٹری کو فورک کریں

[اس پوری ریپوزٹری کو فورک کریں](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) اپنے GitHub اکاؤنٹ میں، تاکہ آپ کسی بھی کوڈ کو تبدیل کر سکیں اور چیلنجز مکمل کر سکیں۔ آپ [اسٹار بھی کر سکتے ہیں (🌟) اس ریپوزٹری کو](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) تاکہ اسے اور متعلقہ ریپوزٹریز کو آسانی سے تلاش کر سکیں۔

### 2. ایک codespace بنائیں

کوڈ چلاتے وقت dependencies کے مسائل سے بچنے کے لیے، ہم تجویز کرتے ہیں کہ یہ کورس چلائیں [GitHub Codespaces میں](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

اپنی فورک کردہ ریپوزٹری میں: **Code -> Codespaces -> New on main**

![codespace بنانے کے بٹن دکھانے والا ڈائیلاگ](../../../translated_images/ur/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI کی مثالوں کے لیے ایک secret شامل کریں

1. ⚙️ گیئر آئیکن -> Command Pallete-> Codespaces : Manage user secret -> ایک نیا secret شامل کریں۔
2. نام رکھیں OPENAI_API_KEY، اپنی کلید پیسٹ کریں، پھر محفوظ کریں۔

کے لیے [سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)، API کلید کا یہ مرحلہ چھوڑ دیں۔ اس کی Python اور .NET مثالیں Foundry پروجیکٹ کے ساتھ Microsoft Entra ID سائن اِن استعمال کرتی ہیں۔ سبق میں دی گئی dependencies اور ماحول کے سیٹ اپ کی ہدایات پر عمل کریں، جن میں Python 3.11+ یا .NET 8 SDK یا اس کا نیا ورژن شامل ہے۔

### 3. آگے کیا ہے؟

| میں چاہتا ہوں کہ…          | یہاں جائیں…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| سبق 1 شروع کریں      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| آف لائن کام کریں        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM فراہم کنندہ سیٹ اپ کریں | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| دوسرے سیکھنے والوں سے ملیں | [ہمارے Discord میں شامل ہوں](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## مسائل کا حل


| مسئلے کی علامت                                   | حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| کنٹینر کی تعمیر رکی ہوئی ہے > 10 منٹ            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | ٹرمینل منسلک نہیں ہوا؛ کلک کریں **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI سے            | غلط / میعاد ختم شدہ `OPENAI_API_KEY`                                |
| VS Code میں “Dev container mounting…” دکھائی دیتا ہے   | براؤزر کا ٹیب ریفریش کریں—Codespaces کا کنکشن کبھی کبھی منقطع ہو جاتا ہے   |
| نوٹ بک کا kernel موجود نہیں                   | نوٹ بک مینو ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix پر مبنی سسٹمز:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ترمیم کریں `.env` فائل میں**: کھولیں `.env` فائل کو کسی ٹیکسٹ ایڈیٹر میں (مثلاً VS Code، Notepad++ یا کسی دوسرے ایڈیٹر میں)۔ فائل میں درج ذیل سطریں شامل کریں اور متبادل نشانوں کی جگہ اپنا اصل Microsoft Foundry Models endpoint اور کلید درج کریں (دیکھیں [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) یہ جاننے کے لیے کہ انہیں کیسے حاصل کیا جائے):

   > **نوٹ:** استعمال کریں [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) میزبان ماڈلز کے لیے۔ [سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ماڈل کی API کلیدوں کے بجائے Microsoft Entra ID استعمال کرتا ہے؛ اس سبق میں دی گئی سیٹ اپ ہدایات پر عمل کریں۔

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فائل محفوظ کریں**: تبدیلیاں محفوظ کریں اور ٹیکسٹ ایڈیٹر بند کر دیں۔

5. **انسٹال کریں `python-dotenv`**: اگر آپ نے پہلے سے انسٹال نہیں کیا تو آپ کو انسٹال کرنا ہوگا `python-dotenv` پیکیج، تاکہ ماحول کے متغیرات لوڈ کیے جا سکیں `.env` فائل سے اپنی Python ایپلیکیشن میں۔ آپ اسے اس طرح انسٹال کر سکتے ہیں `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **اپنی Python اسکرپٹ میں ماحول کے متغیرات لوڈ کریں**: اپنی Python اسکرپٹ میں استعمال کریں `python-dotenv` پیکیج، تاکہ ماحول کے متغیرات لوڈ کیے جا سکیں `.env` فائل سے:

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

بس اتنا ہی! آپ نے کامیابی سے بنائی ہے ایک `.env` فائل، اس میں اپنے Microsoft Foundry Models کی اسناد شامل کی ہیں، اور انہیں اپنی Python ایپلیکیشن میں لوڈ کیا ہے۔

## اپنے کمپیوٹر پر مقامی طور پر کیسے چلائیں

Python کی مثالیں مقامی طور پر چلانے کے لیے، [Python انسٹال کریں](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) اور اپنے سبق کے تقاضے چیک کریں۔ سبق 17 کے لیے Python 3.11+ اور اس کی اپنی dependencies درکار ہیں؛ اس کے .NET متبادل کے لیے .NET 8 SDK یا اس کا نیا ورژن درکار ہے۔

اس کے بعد ریپوزٹری استعمال کرنے کے لیے آپ کو اسے کلون کرنا ہوگا:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

جب آپ سب کچھ چیک آؤٹ کر لیں تو آغاز کر سکتے ہیں!

## اختیاری مراحل

### Miniconda انسٹال کرنا

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ایک ہلکا پھلکا انسٹالر ہے جس کی مدد سے انسٹال کیا جا سکتا ہے [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python اور چند پیکیجز بھی۔
Conda خود ایک پیکیج مینیجر ہے، جو Python کے مختلف [**ورچوئل ماحول**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) اور پیکیجز سیٹ اپ کرنے اور ان کے درمیان تبدیلی کو آسان بناتا ہے۔ یہ ان پیکیجز کو انسٹال کرنے میں بھی مفید ہے جو دستیاب نہیں ہیں `pip`.

آپ پیروی کر سکتے ہیں [MiniConda انسٹالیشن گائیڈ کی](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) اسے سیٹ اپ کرنے کے لیے۔

Miniconda انسٹال ہونے کے بعد، آپ کو کلون کرنا ہوگا [ریپوزٹری کو](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (اگر آپ نے پہلے سے ایسا نہیں کیا)

اس کے بعد آپ کو ایک ورچوئل ماحول بنانا ہوگا۔ Conda کے ساتھ ایسا کرنے کے لیے ماحول کی ایک نئی فائل بنائیں (_environment.yml_)۔ اگر آپ Codespaces استعمال کرتے ہوئے ساتھ ساتھ کام کر رہے ہیں تو اسے بنائیں `.devcontainer` ڈائریکٹری میں، یعنی `.devcontainer/environment.yml`.

اب اپنی ماحول کی فائل میں ذیل کا کوڈ شامل کریں:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

اگر conda استعمال کرتے ہوئے آپ کو غلطیوں کا سامنا ہو تو آپ ٹرمینل میں درج ذیل کمانڈ استعمال کر کے Microsoft AI Libraries دستی طور پر انسٹال کر سکتے ہیں۔

```
conda install -c microsoft azure-ai-ml
```

ماحول کی فائل ہماری مطلوبہ dependencies بتاتی ہے۔ `<environment-name>` سے مراد وہ نام ہے جو آپ اپنے Conda ماحول کے لیے استعمال کرنا چاہتے ہیں، اور `<python-version>` Python کا وہ ورژن ہے جسے آپ استعمال کرنا چاہتے ہیں۔ سبق 17 کے لیے منتخب کریں `3.11` یا اس کے بعد کا ورژن، اور صرف اس عمومی ماحول پر انحصار کرنے کے بجائے اس سبق کے مخصوص تقاضے انسٹال کریں۔

یہ کرنے کے بعد آپ کمانڈ لائن میں درج ذیل کمانڈز چلا کر اپنا Conda ماحول بنا سکتے ہیں/ٹرمینل

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

رجوع کریں [Conda ماحول کی گائیڈ سے](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) اگر آپ کو کوئی مسئلہ پیش آئے۔

### Python سپورٹ ایکسٹینشن کے ساتھ Visual Studio Code استعمال کرنا

ہم تجویز کرتے ہیں کہ آپ استعمال کریں [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ایڈیٹر، جس میں [Python سپورٹ ایکسٹینشن](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) اس کورس کے لیے انسٹال ہو۔ تاہم یہ صرف ایک تجویز ہے، لازمی تقاضا نہیں۔

> **نوٹ**: VS Code میں کورس کی ریپوزٹری کھولنے پر آپ کے پاس پروجیکٹ کو کنٹینر میں سیٹ اپ کرنے کا اختیار ہوتا ہے۔ اس کی وجہ ہے [خصوصی `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ڈائریکٹری جو کورس کی ریپوزٹری میں موجود ہے۔ اس پر مزید بات آگے آئے گی۔

> **نوٹ**: جب آپ ڈائریکٹری کو کلون کر کے VS Code میں کھولیں گے تو یہ خودکار طور پر Python سپورٹ ایکسٹینشن انسٹال کرنے کی تجویز دے گا۔

> **نوٹ**: اگر VS Code ریپوزٹری کو کنٹینر میں دوبارہ کھولنے کی تجویز دے تو مقامی طور پر انسٹال کردہ Python ورژن استعمال کرنے کے لیے اس درخواست کو مسترد کر دیں۔

### براؤزر میں Jupyter استعمال کرنا

آپ پروجیکٹ پر کام کر سکتے ہیں [Jupyter ماحول](https://jupyter.org?WT.mc_id=academic-105485-koreyst) استعمال کرتے ہوئے براہ راست اپنے براؤزر میں بھی۔ کلاسک Jupyter اور [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) دونوں خودکار تکمیل، کوڈ ہائی لائٹنگ وغیرہ جیسی خصوصیات کے ساتھ ایک عمدہ ترقیاتی ماحول فراہم کرتے ہیں۔

Jupyter کو مقامی طور پر شروع کرنے کے لیے ٹرمینل/کمانڈ لائن پر جائیں، کورس کی ڈائریکٹری میں پہنچیں اور چلائیں:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

اس سے Jupyter کا ایک انسٹینس شروع ہوگا اور اس تک رسائی کا URL کمانڈ لائن ونڈو میں دکھایا جائے گا۔

URL کھولنے پر آپ کو کورس کا خاکہ نظر آنا چاہیے اور آپ کسی بھی `*.ipynb` فائل تک جا سکیں گے۔ مثلاً، `08-building-search-applications/python/oai-solution.ipynb`.

### کنٹینر میں چلانا

اپنے کمپیوٹر یا Codespace پر سب کچھ سیٹ اپ کرنے کا ایک متبادل استعمال کرنا ہے [کنٹینر](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)۔ خصوصی `.devcontainer` فولڈر، جو کورس کی ریپوزٹری میں موجود ہے، VS Code کو پروجیکٹ کنٹینر میں سیٹ اپ کرنے کے قابل بناتا ہے۔ Codespaces سے باہر اس کے لیے Docker انسٹال کرنا ہوگا اور صاف بات یہ ہے کہ اس میں کچھ محنت لگتی ہے، اس لیے ہم یہ صرف ان لوگوں کو تجویز کرتے ہیں جنہیں کنٹینرز کے ساتھ کام کرنے کا تجربہ ہو۔

GitHub Codespaces استعمال کرتے وقت اپنی API کلیدیں محفوظ رکھنے کا ایک بہترین طریقہ Codespace Secrets استعمال کرنا ہے۔ مزید جاننے کے لیے [Codespaces secrets management](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) گائیڈ پر عمل کریں۔


## اسباق اور تکنیکی تقاضے

اس کورس میں Generative AI کے تصورات کی وضاحت کرنے والے "Learn" اسباق اور عملی کوڈ مثالوں والے "Build" اسباق شامل ہیں، جن میں جہاں ممکن ہو **Python** اور **TypeScript** دونوں استعمال کیے گئے ہیں۔

کوڈنگ کے اسباق میں ہم Microsoft Foundry کے اندر Azure OpenAI استعمال کرتے ہیں۔ آپ کو Azure سبسکرپشن اور ایک API کلید درکار ہوگی۔ رسائی سب کے لیے کھلی ہے اور درخواست دینے کی ضرورت نہیں، اس لیے آپ [Microsoft Foundry کا ایک وسیلہ بنا کر ماڈل تعینات کر سکتے ہیں](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) تاکہ اپنا endpoint اور کلید حاصل کریں۔

ہر کوڈنگ سبق میں ایک `README.md` فائل بھی شامل ہے جہاں آپ کچھ چلائے بغیر کوڈ اور نتائج دیکھ سکتے ہیں۔

## پہلی بار Azure OpenAI Service استعمال کرنا

اگر آپ پہلی بار Azure OpenAI سروس کے ساتھ کام کر رہے ہیں تو اس گائیڈ پر عمل کریں کہ کیسے [Azure OpenAI Service کا وسیلہ بنایا اور تعینات کیا جائے۔](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## پہلی بار OpenAI API استعمال کرنا

اگر آپ پہلی بار OpenAI API کے ساتھ کام کر رہے ہیں تو اس گائیڈ پر عمل کریں کہ کیسے [انٹرفیس بنایا اور استعمال کیا جائے۔](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## دوسرے سیکھنے والوں سے ملیں

ہم نے اپنے سرکاری [AI Community Discord سرور](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) میں دوسرے سیکھنے والوں سے ملنے کے لیے چینلز بنائے ہیں۔ یہ ہم خیال کاروباری افراد، تخلیق کاروں، طلبہ اور Generative AI میں اپنی صلاحیت بڑھانے کے خواہش مند افراد سے رابطے بنانے کا بہترین طریقہ ہے۔

[![Discord چینل میں شامل ہوں](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

پروجیکٹ کی ٹیم بھی اس Discord سرور پر سیکھنے والوں کی مدد کے لیے موجود ہوگی۔

## تعاون کریں

یہ کورس ایک اوپن سورس اقدام ہے۔ اگر آپ کو بہتری کی گنجائش یا کوئی مسئلہ نظر آئے تو براہ کرم بنائیں [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) یا درج کریں [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

پروجیکٹ کی ٹیم تمام تعاون پر نظر رکھے گی۔ اوپن سورس میں تعاون کرنا Generative AI میں اپنا کیریئر بنانے کا ایک بہترین طریقہ ہے۔

زیادہ تر تعاون کے لیے آپ کو Contributor License Agreement سے اتفاق کرنا ہوگا (CLA) جس میں آپ یہ اقرار کرتے ہیں کہ آپ کو ہمیں اپنی شراکت استعمال کرنے کے حقوق دینے کا اختیار ہے اور آپ واقعی یہ حقوق دیتے ہیں۔ تفصیلات کے لیے ملاحظہ کریں [CLA، Contributor License Agreement کی ویب سائٹ](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

اہم: اس ریپوزٹری میں متن کا ترجمہ کرتے وقت یقینی بنائیں کہ آپ مشینی ترجمہ استعمال نہ کریں۔ ہم کمیونٹی کے ذریعے تراجم کی تصدیق کریں گے، اس لیے صرف ان زبانوں میں ترجمے کے لیے رضاکار بنیں جن پر آپ کو عبور ہے۔

جب آپ pull request جمع کرائیں گے تو CLA-bot خودکار طور پر طے کرے گا کہ آیا آپ کو CLA فراہم کرنے کی ضرورت ہے اور PR پر مناسب نشان لگائے گا (مثلاً لیبل، تبصرہ)۔ بس bot کی فراہم کردہ ہدایات پر عمل کریں۔ ہمارا CLA استعمال کرنے والی تمام ریپوزٹریز میں آپ کو یہ عمل صرف ایک بار کرنا ہوگا۔

اس پروجیکٹ نے اپنایا ہے [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)۔ مزید معلومات کے لیے ضابطۂ اخلاق کے اکثر پوچھے گئے سوالات پڑھیں یا رابطہ کریں [opencode کو ای میل کریں](mailto:opencode@microsoft.com) کسی بھی اضافی سوال یا تبصرے کے لیے۔

## آئیے آغاز کریں

اب جبکہ آپ نے اس کورس کو مکمل کرنے کے لیے ضروری مراحل پورے کر لیے ہیں، آئیے آغاز کرتے ہیں [Generative AI اور LLMs کے تعارف سے](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->