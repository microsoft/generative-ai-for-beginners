# مقامی سیٹ اپ 🖥️

**اگر آپ ہر چیز اپنے لیپ ٹاپ پر چلانا چاہتے ہیں تو یہ رہنما استعمال کریں.**   
آپ کے پاس دو راستے ہیں: **(A) مقامی Python + ورچوئل ماحول** یا **(B) Docker کے ساتھ VS Code Dev Container**.  
جو راستہ آسان لگے اسے منتخب کریں—دونوں ایک ہی اسباق تک لے جاتے ہیں۔

**مقامی کوڈ اور مقامی inference الگ چیزیں ہیں.** نیچے دیے گئے اختیارات کورس کے
ٹولز آپ کی مشین پر انسٹال کرتے ہیں؛ کلاؤڈ مثالوں کے لیے اب بھی متعلقہ فراہم کنندہ درکار ہے۔ ڈیوائس پر
inference کے لیے مقامی ماحول اور [Foundry Local تشخیصی ٹول](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
استعمال کریں۔ Codespaces آپ کے لیپ ٹاپ کے loopback پتے تک نہیں پہنچ سکتے، اور کنٹینر میں
`localhost` سے مراد وہ کنٹینر ہے، میزبان مشین نہیں۔

## 1۔ پیشگی تقاضے

| ٹول               | ورژن / نوٹس                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) تجویز کردہ؛ کم از کم Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) اسباق 6-9 اور 11 کے TypeScript نمونوں کے لیے |
| **Git**            | تازہ ترین (Xcode کے ساتھ شامل ہوتا ہے / Windows کے لیے Git / Linux پیکیج مینیجر)                   |
| **VS Code**        | اختیاری، لیکن تجویز کردہ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *صرف* اختیار B کے لیے۔ مفت انسٹالیشن: <https://docs.docker.com/desktop/>                |

> 💡 **مشورہ** – ٹرمینل میں ٹولز کی تصدیق کریں:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript نمونوں کے لیے، انحصار انسٹال کرنے سے پہلے `node --version` کی جانچ کریں۔ ہر نمونے کی ڈائریکٹری میں یہ چلائیں `npm ci`, `npm run build`، اور `npm start`۔ شامل کردہ TypeScript 5 کمپائلر برقرار رکھیں: نمونوں میں `ts-node`استعمال ہوتا ہے، جس کے لیے ایسے کمپائلر API کی ضرورت ہے جو TypeScript 7 فراہم نہیں کرتا۔

Python 3.14 کو Python پروجیکٹ سے بگ فکسز اور سکیورٹی فکسز ملتی ہیں۔ Python
3.12 اور 3.13 کو سکیورٹی فکسز کے لیے معاونت حاصل رہے گی، لیکن نئے ماحول کے لیے یہ تجویز کردہ
ابتدائی انتخاب نہیں ہیں۔ مفسر منتخب کرتے وقت [Python ورژن کی حالت](https://devguide.python.org/versions/)
دیکھیں۔

یہ فرض کرنے کے بجائے کہ ہر سبق کے لیے Python کا نیا تر ریلیز پیکیجز رکھتا ہے، تجویز کردہ ورژن سے آغاز کریں۔
خصوصاً سبق 20 میں استعمال ہونے والی FAISS لائبریری کے لیے آپ کے Python ورژن اور آپریٹنگ سسٹم کے مطابق
build درکار ہے۔

## 2۔ اختیار A – مقامی Python (تیز ترین)

### مرحلہ 1: اس ریپو کو کلون کریں

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### مرحلہ 2: ورچوئل ماحول بنائیں اور فعال کریں

پہلے یہ چلائیں `python --version` تاکہ معلوم ہو سکے کہ آپ کا ٹرمینل کون سا مفسر استعمال کر رہا ہے۔
اگر آپ موجودہ ماحول کو اپ گریڈ کر رہے ہیں، تو پرانا ماحول نقل کرنے کے بجائے
Python کی نئی انسٹالیشن کے ساتھ نیا ماحول بنائیں۔ ورچوئل ماحول
اس کورس کے پیکیجز کو دوسرے پروجیکٹس سے الگ رکھتا ہے۔

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ پرامپٹ اب (.venv)سے شروع ہونا چاہیے—اس کا مطلب ہے کہ آپ ماحول کے اندر ہیں۔

### مرحلہ 3: انحصار انسٹال کریں

```bash
python -m pip install -r requirements.txt
python -m pip check
```

اگر کسی سبق کی اپنی `requirements.txt`فائل ہو، تو اس سبق کے لیے الگ ورچوئل ماحول بنائیں
اور اس کے بجائے وہ فائل انسٹال کریں۔ اس طرح اس کے SDK ورژنز ایک ساتھ رہتے ہیں؛
مثلاً، سبق 17 ایک الگ سے متعین Agent Framework اسٹیک استعمال کرتا ہے۔

API keys کے لیے [سیکشن 3 پر جائیں](#3-add-your-api-keys)

## 2۔ اختیار B – VS Code Dev Container (Docker)

ہم نے اس ریپوزٹری اور کورس کو ایک [ڈیولپمنٹ کنٹینر](https://containers.dev?WT.mc_id=academic-105485-koreyst) کے ساتھ ترتیب دیا ہے جو Universal image کے .NET، Node.js اور Java ٹولز برقرار رکھتا ہے اور Python 3.14.11 منتخب کرتا ہے۔ اس کی ترتیب `.devcontainer/devcontainer.json`میں ہے۔ نوٹ بک کھولتے وقت **Python (GenAI کورس)** کرنل منتخب کریں۔

>**یہ کیوں منتخب کریں?**
>Codespaces جیسا یکساں ماحول؛ انحصار کے ورژنز میں کوئی غیر متوقع فرق نہیں۔

### مرحلہ 0: اضافی چیزیں انسٹال کریں

Docker Desktop کی تصدیق کریں کہ ```docker --version``` کام کر رہا ہے۔
VS Code کی Remote – Containers ایکسٹینشن (ID: ms-vscode-remote.remote-containers).

### مرحلہ 1: ریپو کو VS Code میں کھولیں

File ▸ Open Folder… → generative-ai-for-beginners

VS Code کو .devcontainer مل جاتا ہے/ اور ایک پرامپٹ ظاہر ہوتا ہے۔

### مرحلہ 2: کنٹینر میں دوبارہ کھولیں

“Reopen in Container” پر کلک کریں۔ پہلی build میں کئی منٹ لگ سکتے ہیں، کیونکہ اس دوران Python اور کورس کے پیکیجز انسٹال ہوتے ہیں۔
ٹرمینل کا پرامپٹ ظاہر ہونے پر، آپ کنٹینر کے اندر ہوں گے۔

## 2۔ اختیار C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) انسٹال کرنے کے لیے ایک ہلکا پھلکا انسٹالر [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python اور چند پیکیجز
انسٹال کرتا ہے۔ Conda خود ایک پیکیج مینیجر ہے، جو مختلف Python [**ورچوئل ماحول**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) اور پیکیجز کے درمیان سیٹ اپ اور تبدیلی کو آسان بناتا ہے۔ یہ ایسے پیکیجز انسٹال کرنے میں بھی کارآمد ہے جو `pip`.

### مرحلہ 0: Miniconda انسٹال کریں

Miniconda کی [انسٹالیشن گائیڈ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) پر عمل کر کے اسے سیٹ اپ کریں۔

```bash
conda --version
```

### مرحلہ 1: ورچوئل ماحول بنائیں

فراہم کردہ `.devcontainer/environment.yml` فائل کو ریپوزٹری کے روٹ سے استعمال کریں۔

### مرحلہ 2: اپنے ماحول کی فائل تیار کریں

یہ فائل Conda کے `defaults`
چینل میں دستیاب Python 3.14 کا تازہ ترین پیچ ورژن منتخب کرتی ہے۔ Conda پیکیجز، Python.org کے ریلیز کے بعد دستیاب ہو سکتے ہیں؛ اگر آپ کو فوراً عین Python 3.14.11 مفسر درکار ہو تو اختیار A استعمال کریں۔
اگر آپ کو فوراً عین Python 3.14.11 مفسر درکار ہو تو اختیار A استعمال کریں۔

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### مرحلہ 3: اپنا Conda ماحول بنائیں

نیچے دیے گئے کمانڈز اپنی کمانڈ لائن/ٹرمینل

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

میں چلائیں۔ اگر کوئی مسئلہ پیش آئے تو [Conda ماحول کی گائیڈ](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) دیکھیں۔

## 2۔ اختیار D – کلاسیکی Jupyter / Jupyter Lab (آپ کے براؤزر میں)

> **یہ کس کے لیے ہے?**  
> ہر اس شخص کے لیے جسے کلاسیکی Jupyter انٹرفیس پسند ہو یا جو VS Code کے بغیر نوٹ بکس چلانا چاہتا ہو۔  

### مرحلہ 1: یقینی بنائیں کہ Jupyter انسٹال ہے

Jupyter مقامی طور پر شروع کرنے کے لیے، ٹرمینل/کمانڈ لائن پر جائیں، کورس کی ڈائریکٹری کھولیں اور یہ کمانڈ چلائیں:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

اس سے Jupyter کا ایک سیشن شروع ہوگا اور اس تک رسائی کا URL کمانڈ لائن ونڈو میں دکھایا جائے گا۔

URL کھولنے کے بعد، آپ کو کورس کا خاکہ نظر آنا چاہیے اور آپ کسی بھی `*.ipynb` فائل پر جا سکیں گے۔ مثال کے طور پر، `08-building-search-applications/python/oai-solution.ipynb`.

## 3۔ اپنی API Keys شامل کریں

کسی بھی قسم کی ایپلیکیشن بناتے وقت اپنی API keys کو محفوظ رکھنا اہم ہے۔ ہمارا مشورہ ہے کہ API keys کو براہِ راست اپنے کوڈ میں محفوظ نہ کریں۔ ان تفصیلات کو عوامی ریپوزٹری میں شامل کرنے سے سکیورٹی کے مسائل پیدا ہو سکتے ہیں، اور اگر کوئی بدنیت شخص انہیں استعمال کرے تو غیر متوقع اخراجات بھی ہو سکتے ہیں۔
یہاں ایک مرحلہ وار گائیڈ ہے کہ Python کے لیے `.env` فائل کیسے بنائیں اور اپنے Microsoft Foundry Models کی اسناد کیسے شامل کریں:

> **نوٹ:** یہ سیکشن key-based [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) کی مثالیں ترتیب دیتا ہے۔ اگر آپ کا ریسورس API keys کو غیر فعال کرتا ہے، تو صرف کورس کے لیے keys فعال نہ کریں: اس کے بجائے [بغیر key والا سبق 06 کا سیٹ اپ](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) یا [سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)استعمال کریں۔ Foundry Local کو کلاؤڈ key درکار نہیں، لیکن ابتدائی ماڈل/رن ٹائم ڈاؤن لوڈز کے لیے نیٹ ورک کنکشن درکار ہے، اور اس کی preview معاونت کی مدت کی تصدیق نہیں ہوئی۔

1. **اپنی پروجیکٹ ڈائریکٹری پر جائیں**: ٹرمینل یا کمانڈ پرامپٹ کھولیں اور اپنے پروجیکٹ کی روٹ ڈائریکٹری پر جائیں، جہاں آپ `.env` فائل بنانا چاہتے ہیں۔

   ```bash
   cd path/to/your/project
   ```

2. **فائل `.env` بنائیں**: اپنی پسند کا ٹیکسٹ ایڈیٹر استعمال کرتے ہوئے `.env`نام کی نئی فائل بنائیں۔ اگر آپ کمانڈ لائن استعمال کر رہے ہیں تو `touch` (Unix پر مبنی سسٹمز میں) یا `echo` (Windows میں):

   استعمال کر سکتے ہیں:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **فائل `.env` میں ترمیم کریں**: فائل `.env` کو کسی ٹیکسٹ ایڈیٹر میں کھولیں (مثلاً VS Code، Notepad++ یا کوئی اور ایڈیٹر)۔ فائل میں درج ذیل سطریں شامل کریں اور placeholders کی جگہ اپنے Microsoft Foundry پروجیکٹ کا اصل endpoint اور API key درج کریں:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فائل محفوظ کریں**: تبدیلیاں محفوظ کریں اور ٹیکسٹ ایڈیٹر بند کریں۔

5. **انسٹال کریں `python-dotenv`**: اگر آپ نے ابھی تک انسٹال نہیں کیا، تو ماحول کے متغیرات کو `python-dotenv` فائل سے اپنی Python ایپلیکیشن میں لوڈ کرنے کے لیے آپ کو `.env` پیکیج انسٹال کرنا ہوگا۔ آپ اسے اس طرح انسٹال کر سکتے ہیں: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **اپنے Python اسکرپٹ میں ماحول کے متغیرات لوڈ کریں**: اپنے Python اسکرپٹ میں `python-dotenv` پیکیج استعمال کرتے ہوئے ماحول کے متغیرات `.env` فائل سے لوڈ کریں:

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

بس، ہوگیا! آپ نے کامیابی سے ایک `.env` فائل بنائی، اپنے Microsoft Foundry Models کی اسناد شامل کیں اور انہیں اپنی Python ایپلیکیشن میں لوڈ کیا۔

🔐 .env کو کبھی commit نہ کریں—یہ پہلے ہی .gitignore میں شامل ہے۔
فراہم کنندہ سے متعلق مکمل ہدایات یہاں موجود ہیں [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4۔ آگے کیا ہے؟

| میں چاہتا ہوں کہ…          | یہاں جائیں…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| سبق 1 شروع کریں      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM فراہم کنندہ سیٹ اپ کریں | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| دوسرے سیکھنے والوں سے ملیں | [ہمارے Discord میں شامل ہوں](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5۔ مسائل کا حل

| علامت                                   | حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python کو PATH میں شامل کریں یا انسٹالیشن کے بعد ٹرمینل دوبارہ کھولیں            |
| `pip` wheels نہیں بن پا رہے (Windows)       | `pip install --upgrade pip setuptools wheel` اور پھر دوبارہ کوشش کریں۔        |
| `ModuleNotFoundError: dotenv`             | چلائیں `pip install -r requirements.txt` (env انسٹال نہیں تھا).   |
| Docker build ناکام ہو جاتی ہے *جگہ باقی نہیں*        | Docker Desktop ▸ *ترتیبات* ▸ *وسائل* → ڈسک کا سائز بڑھائیں۔ |
| VS Code بار بار دوبارہ کھولنے کا کہتا ہے         | ممکن ہے دونوں اختیارات فعال ہوں؛ ان میں سے ایک منتخب کریں (venv **یا** کنٹینر)|
| OpenAI 401 / 429 کی غلطیاں                   | چیک کریں `OPENAI_API_KEY` value / درخواست کی رفتار کی حدود۔             |
| Conda کو مطلوبہ Python ورژن نہیں مل رہا    | منتخب کردہ چینل میں دستیاب ورژنز دیکھیں، یا Python.org کے ریلیز کے لیے اختیار A استعمال کریں۔ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->