# مقامی سیٹ اپ 🖥️

**اگر آپ سب کچھ اپنے لیپ ٹاپ پر چلانا پسند کرتے ہیں تو یہ رہنما استعمال کریں.**   
آپ کے پاس دو راستے ہیں: **(A) مقامی Python + ورچوئل ماحول** یا **(B) Docker کے ساتھ VS Code Dev Container**.  
جو بھی آسان لگے، وہ منتخب کریں—دونوں سے آپ ایک ہی اسباق تک پہنچیں گے۔

## 1۔ ضروریات

| ٹول               | ورژن / نوٹس                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (یہاں سے حاصل کریں <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) اسباق 6–9 اور 11 میں TypeScript نمونوں کے لیے |
| **Git**            | تازہ ترین (Xcode کے ساتھ شامل ہے / Windows کے لیے Git / Linux کا پیکیج مینیجر)                   |
| **VS Code**        | اختیاری، مگر تجویز کردہ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *صرف* اختیار B کے لیے۔ مفت انسٹالیشن: <https://docs.docker.com/desktop/>                |

> 💡 **مشورہ** – ٹرمینل میں ٹولز کی تصدیق کریں:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript نمونوں کے لیے، انسٹال کرنے سے پہلے `node --version` چیک کریں۔ ہر نمونے کی ڈائریکٹری میں یہ چلائیں `npm ci`, `npm run build`، اور `npm start`۔ شامل TypeScript 5 کمپائلر ہی رکھیں: نمونے `ts-node`استعمال کرتے ہیں، جس کے لیے کمپائلر API درکار ہے جو TypeScript 7 فراہم نہیں کرتا۔

## 2۔ اختیار A – مقامی Python (سب سے تیز)

### مرحلہ 1: اس ریپو کو کلون کریں

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### مرحلہ 2: ورچوئل ماحول بنائیں اور فعال کریں

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ اب پرامپٹ کا آغاز (.venv)سے ہونا چاہیے—اس کا مطلب ہے کہ آپ ماحول کے اندر ہیں۔

### مرحلہ 3: انحصار انسٹال کریں

```bash
pip install -r requirements.txt
```

اگلے حصے 3 پر جائیں [API keys](#3-add-your-api-keys)

## 2۔ اختیار B – VS Code Dev Container (Docker)

ہم نے اس ریپوزٹری اور کورس کو ایک [ڈویلپمنٹ کنٹینر](https://containers.dev?WT.mc_id=academic-105485-koreyst) کے ساتھ ترتیب دیا ہے، جس میں ایک یونیورسل رن ٹائم ہے جو Python3، .NET، Node.js اور Java کی ڈیولپمنٹ کو سپورٹ کر سکتا ہے۔ متعلقہ کنفیگریشن اس `devcontainer.json` فائل میں متعین ہے، جو اس ریپوزٹری کے روٹ میں موجود `.devcontainer/` فولڈر

>**اسے کیوں منتخب کریں؟?**
>Codespaces جیسا یکساں ماحول؛ انحصار میں کوئی فرق نہیں۔

### مرحلہ 0: اضافی چیزیں انسٹال کریں

Docker Desktop – تصدیق کریں کہ ```docker --version``` کام کرتا ہے۔
VS Code Remote – Containers ایکسٹینشن (ID: ms-vscode-remote.remote-containers).

### مرحلہ 1: VS Code میں ریپو کھولیں

File ▸ Open Folder… → generative-ai-for-beginners

VS Code کو .devcontainer نظر آتا ہے/ اور ایک پرامپٹ ظاہر ہوتا ہے۔

### مرحلہ 2: کنٹینر میں دوبارہ کھولیں

“Reopen in Container” پر کلک کریں۔ Docker امیج بناتا ہے (پہلی بار تقریباً 3 منٹ).
جب ٹرمینل پرامپٹ ظاہر ہو، تو آپ کنٹینر کے اندر ہیں۔

## 2۔ اختیار C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) انسٹال کرنے کا ایک ہلکا پھلکا انسٹالر ہے [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python، اور چند پیکیجز
Conda خود ایک پیکیج مینیجر ہے، جو مختلف Python [**ورچوئل ماحول**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) اور پیکیجز کے درمیان سیٹ اپ اور سوئچ کرنا آسان بناتا ہے۔ یہ ایسے پیکیجز انسٹال کرنے کے لیے بھی کارآمد ہے جو ان ذرائع کے ذریعے دستیاب نہیں ہیں `pip`.

### مرحلہ 0: Miniconda انسٹال کریں

اس پر عمل کریں [MiniConda کی انسٹالیشن گائیڈ](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) تاکہ اسے سیٹ اپ کر سکیں۔

```bash
conda --version
```

### مرحلہ 1: ورچوئل ماحول بنائیں

ایک نئی ماحول فائل بنائیں (*environment.yml*)۔ اگر آپ Codespaces استعمال کرتے ہوئے ساتھ ساتھ کام کر رہے ہیں، تو اسے `.devcontainer` ڈائریکٹری کے اندر بنائیں، یعنی `.devcontainer/environment.yml`.

### مرحلہ 2: اپنی ماحول فائل پُر کریں

اپنی  `environment.yml`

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

### میں درج ذیل کوڈ شامل کریں

مرحلہ 3: اپنا Conda ماحول بنائیں/کمانڈ لائن

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

میں نیچے دی گئی کمانڈز چلائیں [اگر کوئی مسئلہ پیش آئے تو](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) سے رجوع کریں۔

## 2۔ اختیار D – روایتی Jupyter / Jupyter Lab (آپ کے براؤزر میں)

> **یہ کس کے لیے ہے؟?**  
> ان تمام لوگوں کے لیے جو روایتی Jupyter انٹرفیس پسند کرتے ہیں یا VS Code کے بغیر نوٹ بکس چلانا چاہتے ہیں۔  

### مرحلہ 1: یقینی بنائیں کہ Jupyter انسٹال ہے

Jupyter مقامی طور پر شروع کرنے کے لیے، ٹرمینل کھولیں/کمانڈ لائن میں کورس ڈائریکٹری پر جائیں، پھر یہ چلائیں:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

اس سے Jupyter کا ایک انسٹنس شروع ہوگا، اور اس تک رسائی کا URL کمانڈ لائن ونڈو میں دکھایا جائے گا۔

URL کھولنے کے بعد، آپ کو کورس کا خاکہ نظر آنا چاہیے اور آپ کسی بھی `*.ipynb` فائل پر جا سکیں گے۔ مثال کے طور پر، `08-building-search-applications/python/oai-solution.ipynb`.

## 3۔ اپنی API keys شامل کریں

کسی بھی قسم کی ایپلیکیشن بناتے وقت اپنی API keys کو محفوظ رکھنا اہم ہے۔ ہمارا مشورہ ہے کہ API keys کو اپنے کوڈ میں براہِ راست محفوظ نہ کریں۔ ان تفصیلات کو کسی عوامی ریپوزٹری میں جمع کرنے سے سیکیورٹی کے مسائل پیدا ہو سکتے ہیں، اور اگر کوئی بدنیت شخص انہیں استعمال کرے تو غیر متوقع اخراجات بھی ہو سکتے ہیں۔
یہاں ایک مرحلہ وار رہنما ہے کہ کیسے بنائیں `.env` فائل اور اپنے Microsoft Foundry Models کی اسناد شامل کریں:

> **نوٹ:** اس رہنما میں استعمال کیا گیا ہے [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [سبق 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) کے لیے Python 3.11 یا اس کے بعد کا ورژن درکار ہے اور یہ ماڈل API keys کے بجائے Microsoft Entra ID توثیق استعمال کرتا ہے؛ اس سبق میں دی گئی مقامی سیٹ اپ ہدایات پر عمل کریں۔ مکمل طور پر آف لائن کام کرنا پسند ہے؟ دیکھیں [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **اپنے پروجیکٹ کی ڈائریکٹری پر جائیں**: اپنا ٹرمینل یا کمانڈ پرامپٹ کھولیں اور اپنے پروجیکٹ کی روٹ ڈائریکٹری پر جائیں، جہاں آپ `.env` فائل بنانا چاہتے ہیں۔

   ```bash
   cd path/to/your/project
   ```

2. **بنائیں `.env` فائل**: اپنے پسندیدہ ٹیکسٹ ایڈیٹر سے اس نام کی نئی فائل بنائیں `.env`۔ اگر آپ کمانڈ لائن استعمال کر رہے ہیں، تو یہ استعمال کر سکتے ہیں `touch` (Unix پر مبنی سسٹمز میں) یا `echo` (Windows میں):

   Unix پر مبنی سسٹمز:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ترمیم کریں `.env` فائل**: کھولیں `.env` فائل کو ٹیکسٹ ایڈیٹر میں (مثلاً VS Code، Notepad++ یا کسی دوسرے ایڈیٹر میں)۔ فائل میں درج ذیل سطریں شامل کریں اور خالی جگہوں کی جگہ اپنے Microsoft Foundry پروجیکٹ کا اینڈ پوائنٹ اور API key درج کریں:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فائل محفوظ کریں**: تبدیلیاں محفوظ کریں اور ٹیکسٹ ایڈیٹر بند کریں۔

5. **انسٹال کریں `python-dotenv`**: اگر آپ نے ابھی تک انسٹال نہیں کیا، تو آپ کو `python-dotenv` پیکیج انسٹال کرنا ہوگا تاکہ ماحول کے متغیرات کو `.env` فائل سے اپنی Python ایپلیکیشن میں لوڈ کیا جا سکے۔ آپ اسے اس طرح انسٹال کر سکتے ہیں `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **اپنی Python اسکرپٹ میں ماحول کے متغیرات لوڈ کریں**: اپنی Python اسکرپٹ میں `python-dotenv` پیکیج استعمال کریں تاکہ ماحول کے متغیرات `.env` فائل سے لوڈ ہوں:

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

بس، ہو گیا! آپ نے کامیابی سے ایک `.env` فائل بنائی، اس میں اپنے Microsoft Foundry Models کی اسناد شامل کیں، اور انہیں اپنی Python ایپلیکیشن میں لوڈ کیا۔

🔐 .env کو کبھی commit نہ کریں—یہ پہلے ہی .gitignore میں شامل ہے۔
فراہم کنندہ کی مکمل ہدایات یہاں موجود ہیں [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4۔ آگے کیا؟

| میں چاہتا/چاہتی ہوں…          | یہاں جائیں…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| سبق 1 شروع کریں      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM فراہم کنندہ سیٹ اپ کریں | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| دوسرے سیکھنے والوں سے ملیں | [ہمارے Discord میں شامل ہوں](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5۔ مسائل کا حل

| علامت                                   | حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python کو PATH میں شامل کریں یا انسٹالیشن کے بعد ٹرمینل دوبارہ کھولیں            |
| `pip` wheels نہیں بن سکتے (Windows)       | `pip install --upgrade pip setuptools wheel` پھر دوبارہ کوشش کریں۔        |
| `ModuleNotFoundError: dotenv`             | چلائیں `pip install -r requirements.txt` (env انسٹال نہیں ہوا).   |
| Docker کی تعمیر ناکام ہو گئی *جگہ ختم ہو گئی*        | Docker Desktop ▸ *ترتیبات* ▸ *وسائل* → ڈسک کا سائز بڑھائیں۔ |
| VS Code بار بار دوبارہ کھولنے کا کہتا ہے         | ممکن ہے دونوں اختیارات فعال ہوں؛ ان میں سے ایک منتخب کریں (venv **یا** کنٹینر)|
| OpenAI 401 / 429 کی خرابیاں                   | جانچیں `OPENAI_API_KEY` قدر / درخواست کی شرح کی حدود۔             |
| Conda استعمال کرتے ہوئے خرابیاں                        | Microsoft AI لائبریریاں انسٹال کریں `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->