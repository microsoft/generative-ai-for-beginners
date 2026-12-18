# AGENTS.md

## پروجیکٹ کا جائزہ

اس ریپوزٹری میں 21 اسباق کا ایک جامع نصاب ہے جو جنریٹو AI کے بنیادی اصول اور ایپلی کیشن ڈیولپمنٹ سکھاتا ہے۔ یہ کورس مبتدیوں کے لیے بنایا گیا ہے اور بنیادی تصورات سے لے کر پروڈکشن کے لیے تیار ایپلی کیشنز بنانے تک ہر موضوع کا احاطہ کرتا ہے۔

**اہم ٹیکنالوجیز:**
- Python 3.12+ (Python 3.14.11 تجویز کردہ) لائبریریوں کے ساتھ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js اور لائبریریوں کے ساتھ JavaScript: `openai` (Azure OpenAI اور Microsoft Foundry Models، دونوں اس کے ذریعے `/openai/v1/` اینڈ پوائنٹ)
- بیٹا `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK کو 2026-08-26 کو ریٹائر کر دیا گیا؛ اسے استعمال نہ کریں—اس کے بجائے استعمال کریں `openai` Foundry کے لیے SDK `/openai/v1/` اینڈ پوائنٹ کے بجائے
- Azure OpenAI Service، OpenAI API، اور Microsoft Foundry Models (GitHub Models جولائی 2026 کے آخر میں ریٹائر کر دیا گیا)
- باہمی تعامل کے ساتھ سیکھنے کے لیے Jupyter Notebooks
- یکساں ترقیاتی ماحول کے لیے Dev Containers

**ریپوزٹری کی ساخت:**
- 21 نمبر وار اسباق کی ڈائریکٹریز (00-21) جن میں README، کوڈ کی مثالیں اور اسائنمنٹس شامل ہیں
- متعدد نفاذ: Python، TypeScript، اور کبھی کبھار .NET کی مثالیں
- 40 سے زیادہ زبانوں کے تراجم پر مشتمل ڈائریکٹری
- مرکزی کنفیگریشن بذریعہ `.env` فائل (استعمال کریں `.env.copy` بطور سانچہ)

## سیٹ اپ کمانڈز

### ریپوزٹری کا ابتدائی سیٹ اپ

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python ماحول کا سیٹ اپ

نئے ماحول کے لیے Python 3.14.11 استعمال کریں۔ Python 3.12 کم از کم معاونت یافتہ ورژن ہے۔
اسباق کے لیے اپنی requirements فائل کے ساتھ ایک الگ ماحول بنائیں۔

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript سیٹ اپ

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container سیٹ اپ (تجویز کردہ)

ریپوزٹری میں `.devcontainer` GitHub Codespaces یا VS Code Dev Containers کے لیے کنفیگریشن شامل ہے:

1. ریپوزٹری کو GitHub Codespaces میں یا Dev Containers ایکسٹینشن کے ساتھ VS Code میں کھولیں
2. Dev Container خودکار طور پر یہ کام کرے گا:
   - سے Python کی ڈیپینڈنسیز انسٹال کریں `requirements.txt`
   - پوسٹ کریئٹ اسکرپٹ چلائیں (`.devcontainer/post-create.sh`)
   - Jupyter کرنل سیٹ اپ کریں

## ڈیولپمنٹ کا طریقۂ کار

### ماحولیاتی متغیرات

API رسائی درکار رکھنے والے تمام اسباق میں، میں متعین کردہ ماحولیاتی متغیرات استعمال کیے جاتے ہیں `.env`:

- `OPENAI_API_KEY` - OpenAI API کے لیے
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry میں Azure OpenAI کے لیے (Azure OpenAI سروس اب Microsoft Foundry کا حصہ ہے: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI اینڈپوائنٹ URL (Foundry ریسورس اینڈپوائنٹ)
- `AZURE_OPENAI_DEPLOYMENT` - چیٹ تکمیل ماڈل کی تعیناتی کا نام (کورس کی طے شدہ قدر: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - ایمبیڈنگز ماڈل کی تعیناتی کا نام (کورس کی طے شدہ قدر: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API ورژن (طے شدہ قدر: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face ماڈلز کے لیے
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ریسورس کا بنیادی URL (مثلاً `https://<resource-name>.services.ai.azure.com`، بغیر کسی `/models` لاحقے کے) ملٹی پرووائیڈر ماڈل کیٹلاگ کے لیے؛ نمونے شامل کرتے ہیں `/openai/v1/` اور استعمال کرتے ہیں `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API کلید (متروک کی جگہ لیتا ہے `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - غیر استدلالی ماڈل (مثلاً `Llama-3.3-70B-Instruct`) جسے `temperature` کی مثالوں میں، کیونکہ استدلالی ماڈل سیمپلنگ کنٹرولز کو سپورٹ نہیں کرتے

### ماڈلز سے متعلق طریقۂ کار (اہم)

- **طے شدہ چیٹ ماڈل ہے `gpt-5-mini`** - ایک موجودہ، غیر متروک **استدلالی** ماڈل۔ 2026 تک، پرانے درجۂ حرارت کی ترتیب قبول کرنے والے "mini" ماڈلز (`gpt-4o-mini`, `gpt-4.1-mini`) متروک ہو *رہے ہیں*, لہٰذا نصاب میں GPT-5 خاندان کو معیاری بنایا گیا ہے۔
- **استدلالی ماڈلز `temperature` اور `top_p`**, کو مسترد کرتے ہیں اور `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) کے بجائے استعمال کرتے ہیں `max_tokens`کو شامل نہ کریں۔ **نہیں** شامل کریں `temperature`/`top_p`/`max_tokens` ان نمونوں میں جو `gpt-5-mini`.
- **کی نمائش کے لیے `temperature`**, نمونے ایک **Llama** ماڈل استعمال کرتے ہیں (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models اینڈپوائنٹ کے ذریعے (`AZURE_INFERENCE_CHAT_MODEL`)استدلالی ماڈلز کی رہنمائی سیمپلنگ کے اختیارات کے بجائے پرامپٹ انجینئرنگ اور استدلالی کنٹرولز سے کریں۔
- **فائن ٹیوننگ (سبق 18)** میں برقرار ہے `gpt-4.1-mini`: GPT-5 صرف reinforcement fine-tuning کو سپورٹ کرتا ہے (RFT)، نہ کہ supervised fine-tuning کو (SFT) جو وہاں دکھائی گئی ہے۔
- اسباق 20 (Mistral) اور 21 (Meta) برقرار رکھتے ہیں `temperature`/`max_tokens` کیونکہ ان کا ہدف Mistral/اور Llama ماڈلز ہیں، جو ان کی معاونت کرتے ہیں۔

### Python کی مثالیں چلانا

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript کی مثالیں چلانا

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks چلانا

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### مختلف اقسام کے اسباق کے ساتھ کام کرنا

- **"سیکھیں" اسباق**: README.md دستاویزات اور تصورات پر توجہ دیں
- **"بنائیں" اسباق**: Python اور TypeScript میں قابلِ عمل کوڈ کی مثالیں شامل کریں
- ہر سبق میں نظریے، کوڈ کی وضاحت اور ویڈیو مواد کے لنکس کے ساتھ README.md موجود ہے

## کوڈ کے انداز سے متعلق رہنما اصول

### Python

- استعمال کریں `python-dotenv` ماحولیاتی متغیرات کے انتظام کے لیے
- درآمد کریں `openai` API کے ساتھ تعامل کے لیے لائبریری
- استعمال کریں `pylint` لِنٹنگ کے لیے (کچھ مثالوں میں `# pylint: disable=all` سادگی کے لیے شامل ہے)
- نام رکھنے کے لیے PEP 8 کے اصول اپنائیں
- API کی اسناد `.env` فائل میں رکھیں، کوڈ میں کبھی نہیں

### TypeScript

- استعمال کریں `dotenv` ماحولیاتی متغیرات کے لیے پیکیج
- TypeScript کی ترتیب `tsconfig.json` ہر ایپ کے لیے
- استعمال کریں `openai` Azure OpenAI اور Microsoft Foundry Models دونوں کے لیے پیکیج (کلائنٹ کو `/openai/v1/` اینڈپوائنٹ). کال کریں `client.responses.create` OpenAI ماڈلز کے لیے، جیسے `gpt-5-mini`؛ استعمال کریں `client.chat.completions.create` غیر OpenAI ماڈلز کے لیے (مثلاً Llama، Mistral) اور کے لیے `temperature` ڈیموز
- استعمال کریں `nodemon` آٹو ری لوڈ کے ساتھ ڈیولپمنٹ کے لیے
- چلانے سے پہلے بنائیں: `npm run build` پھر `npm start`

### عمومی اصول

- کوڈ کی مثالیں سادہ اور تعلیمی رکھیں
- اہم تصورات کی وضاحت کرنے والے تبصرے شامل کریں
- ہر سبق کا کوڈ خود کفیل اور قابلِ اجرا ہونا چاہیے
- نام رکھنے کا یکساں طریقہ اپنائیں: `aoai-` Azure OpenAI کے لیے سابقہ `oai-` OpenAI API کے لیے `githubmodels-` Microsoft Foundry Models کے لیے (GitHub Models کے دور سے برقرار رکھا گیا پرانا سابقہ)

## دستاویزات کے رہنما اصول

### Markdown کا انداز

- وضاحتی Markdown لنکس استعمال کریں، لنک کا متن مربع قوسین میں اور URL قوسین میں لکھیں
- نسبتی لنکس کا آغاز لازماً `./` یا `../`
- Microsoft ڈومینز کے تمام لنکس میں یہ ٹریکنگ ID شامل ہونا لازمی ہے: `?WT.mc_id=academic-105485-koreyst`
- تیار کردہ `translations/` ڈائریکٹری کے لنکس کو ٹریکنگ IDs کی ضرورت نہیں؛ تاہم ان کی ہدف فائلیں موجود ہونی چاہییں
- URLs میں ملک کے لحاظ سے مخصوص لوکیلز شامل نہ کریں (سے گریز کریں `/en-us/`)
- میں محفوظ تصاویر `./images` وضاحتی ناموں والے فولڈر میں
- فائل ناموں میں انگریزی حروف، اعداد اور ڈیش استعمال کریں

### ترجمے کی معاونت

- ریپوزٹری خودکار GitHub Actions کے ذریعے 40 سے زیادہ زبانوں کی معاونت کرتی ہے
- تراجم `translations/` ڈائریکٹری میں محفوظ ہیں
- نامکمل تراجم جمع نہ کریں
- مشینی تراجم قبول نہیں کیے جاتے
- ترجمہ شدہ تصاویر `translated_images/` ڈائریکٹری میں محفوظ ہیں

## جانچ اور توثیق

### جمع کرانے سے پہلے کی پڑتال

یہ ریپوزٹری توثیق کے لیے GitHub Actions استعمال کرتی ہے۔ PR جمع کرانے سے پہلے:

1. **Markdown لنکس کی جانچ کریں**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **دستی جانچ**:
   - Python کی مثالیں آزمائیں: venv فعال کریں اور اسکرپٹس چلائیں
   - TypeScript کی مثالیں آزمائیں: `npm install`, `npm run build`, `npm start`
   - تصدیق کریں کہ ماحولیاتی متغیرات درست طور پر کنفیگر ہیں
   - جانچیں کہ API کیز کوڈ کی مثالوں کے ساتھ کام کرتی ہیں

3. **کوڈ کی مثالیں**:
   - یقینی بنائیں کہ تمام کوڈ بغیر خرابی کے چلتا ہے
   - جہاں لاگو ہو، Azure OpenAI اور OpenAI API دونوں کے ساتھ آزمائیں
   - تصدیق کریں کہ جہاں معاونت موجود ہو وہاں مثالیں Microsoft Foundry Models کے ساتھ کام کرتی ہیں

### خودکار ٹیسٹ

ریپوزٹری کی جڑ سے مشترکہ یوٹیلیٹی ٹیسٹ اور سائنسی نمونوں کے ریگریشن چیکس چلائیں:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

سائنسی جانچیں حقیقی عددی لائبریریوں کے ساتھ نوٹ بک کا کوڈ چلاتی ہیں اور مصنوعی
فراہم کنندہ کے جوابات۔ یہ لائیو ماڈل کی دستیابی، اسناد، یا
سروس کے رویے کی توثیق نہیں کرتیں۔ لائیو فراہم کنندہ کی جانچ الگ رکھیں اور ان کے راز کبھی commit نہ کریں۔

## Pull Request کے رہنما اصول

### جمع کرانے سے پہلے

1. جہاں لاگو ہو، کوڈ کی تبدیلیاں Python اور TypeScript دونوں میں آزمائیں
2. Markdown کی توثیق چلائیں (یہ PR پر خودکار طور پر شروع ہوتی ہے)
3. یقینی بنائیں کہ تمام Microsoft URLs میں ٹریکنگ IDs موجود ہیں
4. جانچیں کہ نسبتی لنکس درست ہیں
5. تصدیق کریں کہ تصاویر کے حوالہ جات درست ہیں

### PR کے عنوان کا فارمیٹ

- وضاحتی عنوانات استعمال کریں: `[Lesson 06] Fix Python example typo` یا `Update README for lesson 08`
- جہاں لاگو ہو، مسئلے کے نمبر کا حوالہ دیں: `Fixes #123`

### PR کی تفصیل

- وضاحت کریں کہ کیا تبدیل کیا گیا اور کیوں
- متعلقہ مسائل کے لنکس دیں
- کوڈ کی تبدیلیوں کے لیے بتائیں کہ کون سی مثالیں آزمائی گئیں
- ترجمے کے PR کے لیے، مکمل ترجمے کی تمام فائلیں شامل کریں

### حصہ لینے کے تقاضے

- Microsoft CLA پر دستخط کریں (یہ پہلے PR پر خودکار ہے)
- تبدیلیاں کرنے سے پہلے ریپوزٹری کو اپنے اکاؤنٹ میں فورک کریں
- ہر منطقی تبدیلی کے لیے ایک PR (غیر متعلقہ اصلاحات کو یکجا نہ کریں)
- جہاں ممکن ہو، PR کو محدود دائرے اور مختصر رکھیں

## عام طریقۂ کار

### کوڈ کی نئی مثال شامل کرنا

1. مناسب سبق کی ڈائریکٹری پر جائیں
2. میں مثال بنائیں `python/` یا `typescript/` ذیلی ڈائریکٹری
3. نام رکھنے کے اصول پر عمل کریں: `{provider}-{example-name}.{py|ts|js}`
4. اصل API اسناد کے ساتھ آزمائیں
5. سبق کے README میں کسی بھی نئے ماحولیاتی متغیر کی دستاویز بنائیں

### دستاویزات کو اپ ڈیٹ کرنا

1. سبق کی ڈائریکٹری میں README.md میں ترمیم کریں
2. Markdown کے رہنما اصولوں پر عمل کریں (ٹریکنگ IDs، نسبتی لنکس)
3. تراجم کی تازہ کاری GitHub Actions کے ذریعے سنبھالی جاتی ہے (دستی طور پر ترمیم نہ کریں)
4. تمام لنکس کے درست ہونے کی جانچ کریں

### Dev Containers کے ساتھ کام کرنا

1. ریپوزٹری میں شامل ہیں `.devcontainer/devcontainer.json`
2. پوسٹ کریئیٹ اسکرپٹ Python کی انحصاریاں خودکار طور پر انسٹال کرتی ہے
3. Python اور Jupyter کی ایکسٹینشنز پہلے سے ترتیب دی گئی ہیں
4. ماحول اس پر مبنی ہے `mcr.microsoft.com/devcontainers/universal:2.13`، جس میں Python فیچر کے ذریعے Python 3.14.11 منتخب کیا گیا ہے

## ڈیپلائمنٹ اور اشاعت

یہ سیکھنے کے لیے ریپوزٹری ہے — اس میں ڈیپلائمنٹ کا کوئی عمل نہیں ہے۔ نصاب ان ذرائع سے استعمال کیا جاتا ہے:

1. **GitHub ریپوزٹری**: کوڈ اور دستاویزات تک براہِ راست رسائی
2. **GitHub Codespaces**: پہلے سے کنفیگر شدہ سیٹ اپ کے ساتھ فوری ڈیولپمنٹ ماحول
3. **Microsoft Learn**: مواد کو باضابطہ تعلیمی پلیٹ فارم پر بھی شائع کیا جا سکتا ہے
4. **docsify**: Markdown سے تیار کردہ دستاویزی ویب سائٹ (دیکھیں `docsifytopdf.js` اور `package.json`)

### دستاویزی ویب سائٹ بنانا

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## مسائل کا حل

### عام مسائل

**Python امپورٹ کی خرابیاں**:
- یقینی بنائیں کہ ورچوئل انوائرنمنٹ فعال ہے
- چلائیں `pip install -r requirements.txt`
- تصدیق کریں کہ Python کا ورژن 3.12 یا اس سے جدید ہے (3.14.11 کی سفارش کی جاتی ہے)

**TypeScript کی تعمیر میں خرابیاں**:
- چلائیں `npm install` مخصوص ایپ ڈائریکٹری میں
- جانچیں کہ Node.js کا ورژن مطابقت رکھتا ہے
- صاف کریں `node_modules` اور ضرورت پڑنے پر دوبارہ انسٹال کریں

**API کی توثیق کی خرابیاں**:
- تصدیق کریں کہ `.env` فائل موجود ہے اور اس میں درست قدریں ہیں
- جانچیں کہ API کیز درست اور میعاد ختم ہونے سے محفوظ ہیں
- یقینی بنائیں کہ آپ کے خطے کے لیے اینڈپوائنٹ URLs درست ہیں

**ماحولیاتی متغیرات موجود نہیں**:
- کاپی کریں `.env.copy` کو `.env`
- جس سبق پر آپ کام کر رہے ہیں اس کی تمام مطلوبہ قدریں پُر کریں
- تبدیلی کے بعد اپنی ایپلیکیشن دوبارہ شروع کریں `.env`

## مزید وسائل

- [کورس سیٹ اپ گائیڈ](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [تعاون کے رہنما اصول](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [ضابطۂ اخلاق](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [سیکیورٹی پالیسی](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI ڈسکارڈ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [جدید کوڈ نمونوں کا مجموعہ](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## پروجیکٹ سے متعلق خصوصی نوٹس

- یہ ایک **تعلیمی ریپوزٹری ہے** جس کی توجہ پروڈکشن کوڈ کے بجائے سیکھنے پر ہے
- مثالیں جان بوجھ کر سادہ رکھی گئی ہیں اور تصورات سکھانے پر مرکوز ہیں
- کوڈ کے معیار اور تعلیمی وضاحت میں توازن رکھا گیا ہے
- ہر سبق خود کفیل ہے اور اسے الگ سے مکمل کیا جا سکتا ہے
- یہ ریپوزٹری متعدد API فراہم کنندگان کی معاونت کرتی ہے: Azure OpenAI، OpenAI، Microsoft Foundry Models، اور آف لائن فراہم کنندگان جیسے Foundry Local اور Ollama
- مواد متعدد زبانوں میں ہے اور اس کے ترجمے کا عمل خودکار ہے
- سوالات اور مدد کے لیے Discord پر سرگرم کمیونٹی

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->