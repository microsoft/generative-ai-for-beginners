# مقامی سیٹ اپ 🖥️

**اگر آپ سب کچھ اپنے لیپ ٹاپ پر چلانا چاہتے ہیں تو یہ رہنما استعمال کریں.**   
آپ کے پاس دو راستے ہیں: **(A) مقامی Python + ورچوئل ماحول** یا **(B) Docker کے ساتھ VS Code Dev Container**.  
جو بھی آپ کو آسان لگے، منتخب کریں—دونوں سے آپ ایک ہی اسباق تک پہنچیں گے۔

## 1۔ پیشگی تقاضے

| ٹول               | ورژن / نوٹس                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) تجویز کردہ؛ کم از کم Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) اسباق 6-9 اور 11 میں TypeScript نمونوں کے لیے |
| **Git**            | تازہ ترین (Xcode کے ساتھ شامل ہے / Windows کے لیے Git / Linux پیکیج مینیجر)                   |
| **VS Code**        | اختیاری، لیکن تجویز کردہ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *صرف* Option B کے لیے۔ مفت انسٹال کریں: <https://docs.docker.com/desktop/>                |

> 💡 **مشورہ** – ٹرمینل میں ٹولز کی تصدیق کریں:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript نمونوں کے لیے، انسٹال کرنے سے پہلے `node --version` چیک کریں۔ ہر نمونے کی ڈائریکٹری میں یہ چلائیں `npm ci`, `npm run build`، اور `npm start`۔ شامل TypeScript 5 کمپائلر برقرار رکھیں: نمونے `ts-node`استعمال کرتے ہیں، جس کے لیے ایسی کمپائلر API درکار ہے جو TypeScript 7 فراہم نہیں کرتا۔

Python 3.14 کو Python پروجیکٹ سے بگ فکسز اور سیکیورٹی فکسز ملتی ہیں۔ Python
3.12 اور 3.13 کو سیکیورٹی فکسز کے لیے معاونت حاصل رہتی ہے، لیکن یہ نئے ماحول کے لیے
تجویز کردہ نقطۂ آغاز نہیں ہیں۔ انتخاب کرتے وقت [Python ورژن کی حیثیت](https://devguide.python.org/versions/)
دیکھیں۔

یہ فرض کرنے کے بجائے کہ Python کی ہر نئی ریلیز کے لیے
ہر سبق کے پیکیجز دستیاب ہوں گے، تجویز کردہ ورژن سے آغاز کریں۔ خاص طور پر، سبق 20 میں استعمال ہونے والی FAISS لائبریری
کے لیے آپ کے Python ورژن اور آپریٹنگ سسٹم کے مطابق بلڈ درکار ہے۔

## 2۔ Option A – مقامی Python (تیز ترین)

### مرحلہ 1: اس ریپو کو کلون کریں

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### مرحلہ 2: ورچوئل ماحول بنائیں اور فعال کریں

پہلے یہ چلائیں `python --version` تاکہ معلوم ہو سکے کہ آپ کا ٹرمینل کون سا انٹرپریٹر استعمال کر رہا ہے۔
اگر آپ کسی موجودہ ماحول کو اپ گریڈ کر رہے ہیں، تو پرانے ماحول کی نقل کرنے کے بجائے نئی
Python انسٹالیشن کے ساتھ ایک نیا ماحول بنائیں۔ ورچوئل ماحول
اس کورس کے پیکیجز کو دوسرے پروجیکٹس سے الگ رکھتا ہے۔

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ اب پرامپٹ کا آغاز (.venv)سے ہونا چاہیے—اس کا مطلب ہے کہ آپ ماحول کے اندر ہیں۔

### مرحلہ 3: انحصارات انسٹال کریں

```bash
python -m pip install -r requirements.txt
python -m pip check
```

اگر کسی سبق کی اپنی `requirements.txt`فائل ہو، تو اس سبق کے لیے الگ ورچوئل ماحول بنائیں
اور اس کے بجائے وہ فائل انسٹال کریں۔ اس طرح اس کے SDK ورژنز ایک ساتھ رہتے ہیں؛
مثلاً، سبق 17 میں الگ سے پن کیا گیا Agent Framework اسٹیک استعمال ہوتا ہے۔

API keys پر [سیکشن 3 پر جائیں](#3-add-your-api-keys)

## 2۔ Option B – VS Code Dev Container (Docker)

ہم نے اس ریپوزٹری اور کورس کو ایک [ڈیولپمنٹ کنٹینر](https://containers.dev?WT.mc_id=academic-105485-koreyst) کے ساتھ ترتیب دیا ہے جو Universal image کے .NET، Node.js، اور Java ٹولز برقرار رکھتا ہے اور Python 3.14.11 منتخب کرتا ہے۔ کنفیگریشن یہاں ہے `.devcontainer/devcontainer.json`۔ نوٹ بک کھولتے وقت **Python (GenAI course)** کرنل منتخب کریں۔

>**اسے کیوں منتخب کریں?**
>Codespaces جیسا ہی ماحول؛ انحصارات کے ورژنز میں کوئی غیر متوقع تبدیلی نہیں۔

### مرحلہ 0: اضافی چیزیں انسٹال کریں

Docker Desktop کی تصدیق کریں کہ ```docker --version``` کام کر رہا ہے۔
VS Code Remote – Containers ایکسٹینشن (ID: ms-vscode-remote.remote-containers).

### مرحلہ 1: ریپو کو VS Code میں کھولیں

File ▸ Open Folder… → generative-ai-for-beginners

VS Code کو .devcontainer کا پتا چل جاتا ہے/ اور ایک پرامپٹ دکھائی دیتا ہے۔

### مرحلہ 2: کنٹینر میں دوبارہ کھولیں

“Reopen in Container” پر کلک کریں۔ پہلی بار بلڈ ہونے میں کئی منٹ لگ سکتے ہیں، کیونکہ Python اور کورس کے پیکیجز انسٹال ہوتے ہیں۔
ٹرمینل پرامپٹ ظاہر ہونے پر، آپ کنٹینر کے اندر ہوں گے۔

## 2۔ Option C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) انسٹال کرنے کے لیے ایک ہلکا پھلکا انسٹالر ہے [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python، اور چند پیکیجز بھی۔
Conda خود ایک پیکیج مینیجر ہے، جو مختلف Python ورچوئل ماحول [**کے درمیان سیٹ اپ کرنا اور سوئچ کرنا آسان بناتا ہے**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) اور ایسے پیکیجز انسٹال کرنے کے لیے بھی کارآمد ہے جو اس کے ذریعے دستیاب نہیں ہیں `pip`.

### مرحلہ 0: Miniconda انسٹال کریں

اس پر عمل کریں [MiniConda کی انسٹالیشن گائیڈ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) تاکہ اسے سیٹ اپ کیا جا سکے۔

```bash
conda --version
```

### مرحلہ 1: ورچوئل ماحول بنائیں

ریپوزٹری کی روٹ ڈائریکٹری سے فراہم کردہ `.devcontainer/environment.yml` فائل استعمال کریں۔

### مرحلہ 2: اپنے ماحول کی فائل بھریں

یہ فائل Conda کے `defaults`
چینل میں دستیاب Python 3.14 کا تازہ ترین پیچ ورژن منتخب کرتی ہے۔ Conda پیکیجز Python.org کی ریلیز کے بعد دستیاب ہو سکتے ہیں؛ اگر آپ کو فوراً بالکل Python 3.14.11 انٹرپریٹر چاہیے تو
Option A استعمال کریں۔

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### مرحلہ 3: اپنا Conda ماحول بنائیں

اپنی کمانڈ لائن/ٹرمینل میں نیچے دی گئی کمانڈز چلائیں

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

اگر کوئی مسئلہ پیش آئے تو [Conda ماحول کی گائیڈ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) دیکھیں۔

## 2۔ Option D – کلاسیکی Jupyter / Jupyter Lab (آپ کے براؤزر میں)

> **یہ کس کے لیے ہے؟?**  
> ہر اس شخص کے لیے جو کلاسیکی Jupyter انٹرفیس پسند کرتا ہو یا VS Code کے بغیر نوٹ بکس چلانا چاہتا ہو۔  

### مرحلہ 1: یقینی بنائیں کہ Jupyter انسٹال ہے

Jupyter مقامی طور پر شروع کرنے کے لیے، ٹرمینل پر جائیں/کمانڈ لائن میں کورس کی ڈائریکٹری تک جائیں اور یہ چلائیں:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

اس سے Jupyter انسٹنس شروع ہوگا اور اس تک رسائی کا URL کمانڈ لائن ونڈو میں دکھایا جائے گا۔

URL کھولنے کے بعد، آپ کو کورس کا خاکہ نظر آنا چاہیے اور کسی بھی `*.ipynb` فائل تک جا سکنا چاہیے۔ مثال کے طور پر، `08-building-search-applications/python/oai-solution.ipynb`.

## 3۔ اپنی API keys شامل کریں

کسی بھی قسم کی ایپلیکیشن بناتے وقت اپنی API keys کو محفوظ رکھنا اہم ہے۔ ہم تجویز کرتے ہیں کہ API keys کو براہِ راست اپنے کوڈ میں محفوظ نہ کریں۔ ان تفصیلات کو عوامی ریپوزٹری میں جمع کرنے سے سیکیورٹی کے مسائل پیدا ہو سکتے ہیں، اور کسی بدنیت شخص کے استعمال کرنے پر غیر مطلوبہ اخراجات بھی ہو سکتے ہیں۔
یہاں ایک مرحلہ وار رہنما ہے کہ Python کے لیے `.env` فائل کیسے بنائیں اور اپنے Microsoft Foundry Models کی اسناد کیسے شامل کریں:

> **نوٹ:** اس رہنما میں [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [استعمال کیے گئے ہیں۔ سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) اسی کم از کم Python ورژن اور ماڈل API keys کے بجائے Microsoft Entra ID کی توثیق کا استعمال کرتا ہے؛ اس کے سبق میں دیے گئے مقامی سیٹ اپ پر عمل کریں۔ مکمل طور پر آف لائن کام کرنا پسند ہے؟ دیکھیں [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **اپنے پروجیکٹ کی ڈائریکٹری پر جائیں**: اپنا ٹرمینل یا کمانڈ پرامپٹ کھولیں اور اپنے پروجیکٹ کی روٹ ڈائریکٹری پر جائیں، جہاں آپ `.env` فائل بنانا چاہتے ہیں۔

   ```bash
   cd path/to/your/project
   ```

2. **فائل `.env` بنائیں**: اپنے پسندیدہ ٹیکسٹ ایڈیٹر میں ایک نئی فائل بنائیں، جس کا نام `.env`ہو۔ اگر آپ کمانڈ لائن استعمال کر رہے ہیں تو `touch` (Unix پر مبنی سسٹمز پر) یا `echo` (Windows پر):

   استعمال کیا جا سکتا ہے:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **فائل `.env` میں ترمیم کریں**: فائل `.env` کو کسی ٹیکسٹ ایڈیٹر میں کھولیں (مثلاً VS Code، Notepad++ یا کوئی اور ایڈیٹر)۔ فائل میں درج ذیل سطریں شامل کریں اور جگہ دار الفاظ کی جگہ اپنے Microsoft Foundry پروجیکٹ کا اصل اینڈپوائنٹ اور API key درج کریں:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فائل محفوظ کریں**: تبدیلیاں محفوظ کریں اور ٹیکسٹ ایڈیٹر بند کریں۔

5. **انسٹال کریں `python-dotenv`**: اگر آپ نے ابھی تک یہ پیکیج انسٹال نہیں کیا، تو آپ کو `python-dotenv` پیکیج درکار ہوگا تاکہ ماحول کے متغیرات کو `.env` فائل سے اپنی Python ایپلیکیشن میں لوڈ کیا جا سکے۔ اسے آپ اس طرح انسٹال کر سکتے ہیں `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **اپنی Python اسکرپٹ میں ماحول کے متغیرات لوڈ کریں**: اپنی Python اسکرپٹ میں `python-dotenv` پیکیج استعمال کریں تاکہ ماحول کے متغیرات `.env` فائل سے لوڈ کیے جا سکیں:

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

بس، ہو گیا! آپ نے کامیابی سے ایک `.env` فائل بنائی، اس میں اپنے Microsoft Foundry Models کی اسناد شامل کیں اور انہیں اپنی Python ایپلیکیشن میں لوڈ کیا۔

🔐 .env کو کبھی commit نہ کریں—یہ پہلے ہی .gitignore میں شامل ہے۔
فراہم کنندگان کے لیے مکمل ہدایات یہاں ہیں [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4۔ آگے کیا؟

| میں چاہتا/چاہتی ہوں کہ…          | یہاں جائیں…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| سبق 1 شروع کریں      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM فراہم کنندہ سیٹ اپ کریں | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| دوسرے سیکھنے والوں سے ملیں | [ہمارے Discord میں شامل ہوں](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5۔ مسائل کا حل

| علامت                                   | حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python کو PATH میں شامل کریں یا انسٹال کرنے کے بعد ٹرمینل دوبارہ کھولیں            |
| `pip` wheels نہیں بنائے جا سکتے (Windows)       | `pip install --upgrade pip setuptools wheel` پھر دوبارہ کوشش کریں۔        |
| `ModuleNotFoundError: dotenv`             | چلائیں `pip install -r requirements.txt` (ماحول انسٹال نہیں تھا).   |
| Docker بلڈ ناکام ہو جاتا ہے *جگہ باقی نہیں*        | Docker Desktop ▸ *Settings* ▸ *Resources* → ڈسک کا سائز بڑھائیں۔ |
| VS Code بار بار دوبارہ کھولنے کا کہتا ہے         | ممکن ہے دونوں Options فعال ہوں؛ ان میں سے ایک منتخب کریں (venv **یا** کنٹینر)|
| OpenAI 401 / 429 کی غلطیاں                   | جانچیں `OPENAI_API_KEY` قدر / درخواست کی شرح کی حدود۔             |
| Conda کو مطلوبہ Python نہیں مل رہا    | منتخب چینل میں دستیاب ورژنز دیکھیں، یا Python.org کی ریلیز کے لیے Option A استعمال کریں۔ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->