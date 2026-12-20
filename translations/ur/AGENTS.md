# AGENTS.md

## پروجیکٹ کا جائزہ

اس ریپوزٹری میں 21 اسباق پر مشتمل ایک جامع نصاب ہے، جو جنریٹو AI کی بنیادی باتیں اور ایپلیکیشن ڈیولپمنٹ سکھاتا ہے۔ یہ کورس ابتدائی افراد کے لیے تیار کیا گیا ہے اور بنیادی تصورات سے لے کر پروڈکشن کے لیے تیار ایپلیکیشنز بنانے تک ہر موضوع کا احاطہ کرتا ہے۔

**اہم ٹیکنالوجیز:**
- Python 3.12+ (Python 3.14.11 تجویز کردہ) لائبریریوں کے ساتھ: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js اور لائبریریوں کے ساتھ JavaScript: `openai` (Azure OpenAI اور Microsoft Foundry Models، دونوں کے ذریعے `/openai/v1/` اینڈپوائنٹ)
- بیٹا `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK کو 2026-08-26 کو ریٹائر کر دیا گیا؛ اسے استعمال نہ کریں—اس کے بجائے `openai` SDK کو Foundry `/openai/v1/` اینڈپوائنٹ کے ساتھ استعمال کریں
- Azure OpenAI Service، OpenAI API، اور Microsoft Foundry Models (GitHub Models کو جولائی 2026 کے آخر میں ریٹائر کر دیا گیا)
- انٹرایکٹو سیکھنے کے لیے Jupyter Notebooks
- یکساں ڈیولپمنٹ ماحول کے لیے Dev Containers

**ریپوزٹری کی ساخت:**
- 21 نمبر والے سبق کے ڈائریکٹریز (00-21) جن میں README فائلیں، کوڈ کی مثالیں، اور اسائنمنٹس شامل ہیں
- متعدد نفاذ: Python، TypeScript، اور بعض اوقات .NET کی مثالیں
- 40 سے زیادہ زبانوں کے تراجم والی ڈائریکٹری
- مرکزی کنفیگریشن بذریعہ `.env` فائل (استعمال کریں `.env.copy` بطور ٹیمپلیٹ)

## سیٹ اپ کے کمانڈز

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

نئے ماحول کے لیے Python 3.14.11 استعمال کریں۔ Python 3.12 کم از کم معاون ورژن ہے۔
جن اسباق کی اپنی requirements فائل ہو، ان کے لیے الگ ماحول بنائیں۔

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
2. Dev Container خودکار طور پر:
   - سے Python کی انحصاریاں انسٹال کرے گا `requirements.txt`
   - بعد از تخلیق اسکرپٹ چلائے گا (`.devcontainer/post-create.sh`)
   - Jupyter کرنل سیٹ اپ کرے گا

## ڈیولپمنٹ کا طریقۂ کار

### ماحولیاتی متغیرات

API تک رسائی درکار رکھنے والے تمام اسباق میں ماحولیاتی متغیرات استعمال ہوتے ہیں، جن کی تعریف `.env`:

- `OPENAI_API_KEY` - OpenAI API کے لیے
- `OPENAI_IMAGE_MODEL` - اختیاری براہِ راست OpenAI امیج اسنیپ شاٹ اووررائیڈ (طے شدہ: `gpt-image-2.5-flare-2026-09-08`؛ لائف سائیکل گیٹ کھلا رہتا ہے)
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry میں Azure OpenAI کے لیے (Azure OpenAI Service اب Microsoft Foundry کا حصہ ہے: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI اینڈپوائنٹ URL (Foundry ریسورس اینڈپوائنٹ)
- `AZURE_OPENAI_DEPLOYMENT` - ٹیکسٹ ماڈل ڈیپلائمنٹ کا نام (کورس کا امیدوار: `gpt-6-luna`، Azure ورژن `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - ایمبیڈنگز ماڈل ڈیپلائمنٹ کا نام (کورس کی طے شدہ ترتیب: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - سبق 09 کے لیے الگ امیج ڈیپلائمنٹ؛ ٹیکسٹ ڈیپلائمنٹ کبھی استعمال نہ کریں
- `AZURE_OPENAI_API_VERSION` - API ورژن (طے شدہ: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face ماڈلز کے لیے
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry ریسورس کا بنیادی URL (مثلاً `https://<resource-name>.services.ai.azure.com`، بغیر `/models` لاحقے کے) ملٹی پرووائیڈر ماڈل کیٹلاگ کے لیے؛ نمونے `/openai/v1/` شامل کرتے ہیں اور `openai` SDK استعمال کرتے ہیں
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API کلید (ریٹائر کیے گئے `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` کی جگہ استعمال ہوتا ہے۔ صرف سبق 06 کے اسٹینڈ ایلون Python ریسیپی نمونے کے لیے: `key` (طے شدہ) یا `entra` Azure CLI کی اسناد استعمال کرتے ہوئے۔ دوسرے کلید پر مبنی نمونے اس سوئچ کو نہیں پڑھتے۔
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` اسٹینڈ ایلون سبق 06 کی ریسیپی میں استعمال ہونے والی ڈیپلائمنٹ اور `temperature` وہ مثالیں جن میں reasoning غیر فعال ہے
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` سبق 20 میں دستاویز اور استفسار، دونوں کی ایمبیڈنگز کے لیے استعمال ہونے والی ڈیپلائمنٹ

### ماڈلز سے متعلق ضوابط (اہم)

- **فرسودگی اور ریٹائرمنٹ کا الگ الگ جائزہ لیں.** مورخہ جائزہ **2026-12-11** کا ہدف ہے **2027-06-11**. پرووائیڈر، ہوسٹنگ کا راستہ، عین ورژن، ڈیپلائمنٹ کی قسم، لائف سائیکل کا مرحلہ اور تاریخیں درج کریں۔ GA کا لیبل یا تاریخ کی عدم موجودگی معاونت کی ضمانت نہیں۔ دیکھیں [پرووائیڈر کی لائف سائیکل چیک لسٹ](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **ٹیکسٹ کی منتقلی کے لیے امیدوار `gpt-6-luna`**, Responses API استعمال کرتا ہے۔ اس کی تصدیق شدہ Azure GA لانچ کی تاریخ `2026-09-22` اور معمول کی بارہ ماہ کی پالیسی کے مطابق، پالیسی کی بنیاد پر اخذ کردہ فرسودگی کی حد `2027-09-22`ہے؛ طے شدہ ریٹائرمنٹ الگ سے `2028-03-11`ہے۔ یہ جائزے کی مدت کی تائید کرتا ہے، لائیو لیب کی تکمیل کی نہیں۔ صرف ورژن اسٹرنگز سے تاریخوں کا اندازہ نہ لگائیں۔ ایمبیڈنگ ورژن 1 کی ریٹائرمنٹ کی تاریخ اس مدت کے دوران نئی سبسکرپشنز کے لیے دستیابی ثابت نہیں کرتی۔ براہِ راست OpenAI کا لائف سائیکل الگ ہے۔
- **نمونے لینے کی معاونت ہر ماڈل کے لیے مخصوص ہے.** سبق 04/06 کی مشقوں میں `gpt-6-luna` Chat Completions کے ذریعے استعمال ہوتا ہے، جس میں `reasoning_effort="none"`, `temperature`/`top_p` اور `max_completion_tokens`شامل ہیں۔ `max_tokens` نہ بھیجیں، اور نہ یہ فرض کریں کہ دوسرے reasoning ماڈلز ان ترتیبات کو قبول کرتے ہیں۔
- **آؤٹ پٹ کی چھوٹی حدود کو قابلِ استعمال رکھیں.** کم ٹوکن حد والی سادہ ٹیکسٹ مشقوں میں reasoning غیر فعال کریں (`reasoning={"effort": "none"}` Responses کے لیے)۔ جن مشقوں میں reasoning درکار ہو، ان میں نظر آنے والے آؤٹ پٹ کے ساتھ reasoning ٹوکنز کا بجٹ بھی رکھیں۔ فنکشن کے نتائج واپس کرتے وقت تمام response output items محفوظ رکھیں۔
- **مسدود مقاصد برقرار رکھیں.** سبق 18 کی SFT مشق اور اسباق 20/21 کی Mistral/Meta جنریشن جائزے کی مدت کے لیے مسدود رہیں گے۔ Inference سپورٹ یا RFT، SFT کا متبادل نہیں؛ کوئی دوسرا پبلشر مساوی Mistral/Meta لیب نہیں ہے۔ سبق 20 تمام دستاویز/استفسار ویکٹرز اور اس کا FAISS انڈیکس ایک ہی ایمبیڈنگ ڈیپلائمنٹ سے دوبارہ تیار کرتا ہے۔
- **امیجز کے لیے الگ ڈیپلائمنٹ اور API استعمال ہوتی ہے.** سبق 09 کا امیدوار Python/TypeScript منتقلی استعمال کرتی ہے `gpt-image-2.5-flare` v1 Images API کے ساتھ، درمیانے معیار اور PNG/بیس 64 آؤٹ پٹ کے ساتھ، تاریخ والے API ورژن یا پرانے `response_format`کے بغیر۔ عین لائف سائیکل اور لائیو امیج کی توثیق ابھی مسدود ہیں؛ .NET کا راستہ توثیق شدہ نہیں۔
- **Foundry Local کلاؤڈ اینڈپوائنٹ کا براہِ راست متبادل نہیں ہے.** تصدیق شدہ CLI 0.14.0 ٹیکسٹ تشخیص میں `/v1/chat/completions`استعمال ہوتا ہے، کلاؤڈ `/openai/v1/responses`نہیں۔ اس کے پری ویو کی معاونت کی مدت غیر طے شدہ ہے۔ Phi کا کیش شدہ ٹیکسٹ جواب ایمبیڈنگز، امیجز، ہوسٹڈ ایجنٹس، SFT، Mistral یا Meta کی توثیق نہیں کرتا۔ ڈاؤن لوڈ کیے گئے weights پر Azure ہوسٹڈ ریٹائرمنٹ کی تاریخیں کبھی لاگو نہ کریں۔
- **مقامی تشخیص کو محدود رکھیں.** `19-slm/python/foundrylocal-chat.py` موجودہ سرور کا متحرک پورٹ اور کیش شدہ ماڈل ID دریافت کرتا ہے، بغیر سرور شروع کیے یا ماڈلز ڈاؤن لوڈ کیے۔ Codespace یا کنٹینر کے لوپ بیک انٹرفیس کے بجائے مقامی میزبان استعمال کریں۔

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

### مختلف قسم کے اسباق کے ساتھ کام کرنا

- **"Learn" اسباق**: README.md دستاویزات اور تصورات پر توجہ دیں
- **"Build" اسباق**: Python اور TypeScript میں قابلِ عمل کوڈ کی مثالیں شامل کریں
- ہر سبق میں نظریے، کوڈ کی وضاحت، اور ویڈیو مواد کے لنکس کے ساتھ README.md موجود ہے

## کوڈ اسٹائل کے رہنما اصول

### Python

- استعمال کریں `python-dotenv` ماحولیاتی متغیرات کے نظم کے لیے
- درآمد کریں `openai` API کے ساتھ تعامل کے لیے لائبریری
- استعمال کریں `pylint` linting کے لیے (سادگی کی خاطر بعض مثالوں میں `# pylint: disable=all` شامل ہے)
- PEP 8 کے نام رکھنے کے طریقوں پر عمل کریں
- API اسناد محفوظ کریں `.env` فائل میں، کوڈ میں کبھی نہیں

### TypeScript

- استعمال کریں `dotenv` ماحولیاتی متغیرات کے لیے پیکیج
- ہر ایپ کے لیے TypeScript کنفیگریشن `tsconfig.json` میں
- استعمال کریں `openai` Azure OpenAI اور Microsoft Foundry Models کے لیے پیکیج (کلائنٹ کو `/openai/v1/` اینڈپوائنٹ پر بھیجیں)استعمال کریں `client.responses.create` کے ساتھ ٹیکسٹ اور فنکشن کالنگ کے نمونوں کے لیے `gpt-6-luna`؛ پرووائیڈر کے مخصوص ماڈلز اور واضح طور پر کنفیگر کیے گئے temperature ڈیموز کے لیے `client.chat.completions.create` استعمال کریں
- استعمال کریں `nodemon` خودکار ری لوڈ کے ساتھ ڈیولپمنٹ کے لیے
- چلانے سے پہلے build کریں: `npm run build` پھر `npm start`

### عمومی ضوابط

- کوڈ کی مثالیں سادہ اور تعلیمی رکھیں
- اہم تصورات کی وضاحت کرنے والے تبصرے شامل کریں
- ہر سبق کا کوڈ خودکفیل اور قابلِ اجرا ہونا چاہیے
- نام رکھنے میں یکسانیت رکھیں: `aoai-` Azure OpenAI کے لیے سابقہ، `oai-` OpenAI API کے لیے، `githubmodels-` Microsoft Foundry Models کے لیے (پرانا سابقہ، جو GitHub Models کے دور سے برقرار ہے)

## دستاویزات کے رہنما اصول

### Markdown کا انداز

- وضاحتی Markdown لنکس استعمال کریں؛ لنک کا متن مربع قوسین میں اور URL قوسین میں ہو
- نسبتی لنکس کا آغاز اس سے ہونا چاہیے `./` یا `../`
- Microsoft ڈومینز کے تمام لنکس میں یہ tracking ID شامل ہونی چاہیے: `?WT.mc_id=academic-105485-koreyst`
- تخلیق کردہ `translations/` ڈائریکٹری کے لنکس کے لیے tracking IDs درکار نہیں؛ تاہم ان کی ہدف فائلیں موجود ہونی چاہییں
- URLs میں کسی مخصوص ملک کے locale استعمال نہ کریں (سے گریز کریں `/en-us/`)
- امیجز اس میں محفوظ کریں `./images` وضاحتی ناموں والے فولڈر میں
- فائل ناموں میں انگریزی حروف، اعداد اور ڈیش استعمال کریں

### ترجمے کی معاونت

- ریپوزٹری GitHub Actions کے ذریعے 40 سے زیادہ زبانوں کی معاونت کرتی ہے
- تراجم محفوظ ہیں `translations/` ڈائریکٹری میں
- جزوی تراجم جمع نہ کرائیں
- مشینی تراجم قبول نہیں کیے جاتے
- ترجمہ شدہ امیجز محفوظ ہیں `translated_images/` ڈائریکٹری میں

## ٹیسٹنگ اور توثیق

### جمع کرانے سے پہلے کی جانچ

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

2. **دستی ٹیسٹنگ**:
   - Python کی مثالیں آزمائیں: venv فعال کریں اور اسکرپٹس چلائیں
   - TypeScript کی مثالیں آزمائیں: `npm install`, `npm run build`, `npm start`
   - تصدیق کریں کہ ماحولیاتی متغیرات درست طور پر کنفیگر ہیں
   - جانچیں کہ API کلیدیں کوڈ کی مثالوں کے ساتھ کام کرتی ہیں

3. **کوڈ کی مثالیں**:
   - یقینی بنائیں کہ تمام کوڈ بغیر خرابی کے چلتا ہے
   - جہاں قابلِ اطلاق ہو، Azure OpenAI اور OpenAI API دونوں کے ساتھ آزمائیں
   - جہاں معاونت موجود ہو، Microsoft Foundry Models کے ساتھ مثالوں کی کارکردگی کی تصدیق کریں

### خودکار ٹیسٹس

ریپوزٹری کی جڑ سے مشترکہ یوٹیلٹی ٹیسٹس اور سائنسی نمونوں کی ریگریشن جانچ چلائیں:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

سائنسی جانچ نوٹ بک کا کوڈ حقیقی عددی لائبریریوں اور مصنوعی
پرووائیڈر جوابات کے ساتھ چلاتی ہے۔ یہ لائیو ماڈل کی دستیابی، اسناد یا
سروس کے رویے کی توثیق نہیں کرتی۔ لائیو پرووائیڈر کی جانچ الگ رکھیں اور ان کے راز کبھی commit نہ کریں۔
ماڈل کی درخواستوں کے ٹیسٹس فرضی HTTP ٹرانسپورٹ کے ساتھ حقیقی Python OpenAI SDK استعمال کرتے ہیں؛
یہ درخواست کی سیریلائزیشن اور جوابات کو سنبھالنے کی توثیق کرتے ہیں، ہوسٹڈ inference کی نہیں۔

## Pull Request کے رہنما اصول

### جمع کرانے سے پہلے

1. جہاں قابلِ اطلاق ہو، کوڈ کی تبدیلیاں Python اور TypeScript دونوں میں آزمائیں
2. Markdown کی توثیق چلائیں (PR پر خودکار طور پر شروع ہوتی ہے)
3. یقینی بنائیں کہ تمام Microsoft URLs میں tracking IDs موجود ہیں
4. جانچیں کہ نسبتی لنکس درست ہیں
5. تصدیق کریں کہ امیجز کے حوالے درست ہیں

### PR کے عنوان کی شکل

- وضاحتی عنوانات استعمال کریں: `[Lesson 06] Fix Python example typo` یا `Update README for lesson 08`
- جہاں قابلِ اطلاق ہو، ایشو نمبرز کا حوالہ دیں: `Fixes #123`

### PR کی تفصیل

- وضاحت کریں کہ کیا تبدیل کیا گیا اور کیوں
- متعلقہ ایشوز کے لنکس دیں
- کوڈ کی تبدیلیوں کے لیے بتائیں کہ کون سی مثالیں آزمائی گئیں
- ترجمے کے PR کے لیے مکمل ترجمے کی تمام فائلیں شامل کریں

### شراکت کے تقاضے

- Microsoft CLA پر دستخط کریں (پہلے PR پر خودکار طور پر)
- تبدیلیاں کرنے سے پہلے ریپوزٹری کو اپنے اکاؤنٹ میں fork کریں
- ہر منطقی تبدیلی کے لیے ایک PR (غیر متعلقہ اصلاحات کو اکٹھا نہ کریں)
- جہاں ممکن ہو PR کو محدود اور مختصر رکھیں

## عام طریقۂ کار

### کوڈ کی نئی مثال شامل کرنا

1. مناسب سبق کی ڈائریکٹری پر جائیں
2. مثال بنائیں `python/` یا `typescript/` ذیلی ڈائریکٹری
3. نام رکھنے کے طریقے پر عمل کریں: `{provider}-{example-name}.{py|ts|js}`
4. حقیقی API اسناد کے ساتھ آزمائیں
5. سبق کی README میں کسی بھی نئے ماحولیاتی متغیر کی دستاویز بنائیں

### دستاویزات کو اپ ڈیٹ کرنا

1. سبق کی ڈائریکٹری میں README.md میں ترمیم کریں
2. Markdown کے رہنما اصولوں پر عمل کریں (tracking IDs، نسبتی لنکس)
3. تراجم کی تازہ کاری GitHub Actions کے ذریعے ہوتی ہے (دستی طور پر ترمیم نہ کریں)
4. جانچیں کہ تمام لنکس درست ہیں

### Dev Containers کے ساتھ کام کرنا

1. ریپوزٹری میں شامل ہے `.devcontainer/devcontainer.json`
2. بعد از تخلیق اسکرپٹ Python کی انحصاریاں خودکار طور پر انسٹال کرتا ہے
3. Python اور Jupyter کی ایکسٹینشنز پہلے سے کنفیگر ہیں
4. ماحول اس پر مبنی ہے `mcr.microsoft.com/devcontainers/universal:2.13`، اور Python فیچر کے ذریعے Python 3.14.11 منتخب کیا گیا ہے

## ڈیپلائمنٹ اور اشاعت

یہ سیکھنے کی ریپوزٹری ہے—اس میں ڈیپلائمنٹ کا کوئی عمل نہیں۔ نصاب تک رسائی ان ذرائع سے حاصل کی جاتی ہے:

1. **GitHub ریپوزٹری**: کوڈ اور دستاویزات تک براہِ راست رسائی
2. **GitHub Codespaces**: پہلے سے ترتیب شدہ سیٹ اپ کے ساتھ فوری ڈویلپمنٹ ماحول
3. **Microsoft Learn**: مواد کو باضابطہ تعلیمی پلیٹ فارم پر دوبارہ شائع کیا جا سکتا ہے
4. **docsify**: Markdown سے بنائی گئی دستاویزی ویب سائٹ (دیکھیں `docsifytopdf.js` اور `package.json`)

### دستاویزی ویب سائٹ بنانا

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## مسائل کا حل

### عام مسائل

**Python درآمد کرنے میں خرابی**:
- یقینی بنائیں کہ ورچوئل ماحول فعال ہے
- چلائیں `pip install -r requirements.txt`
- یقینی بنائیں کہ Python کا ورژن 3.12 یا اس کے بعد کا ہے (3.14.11 تجویز کردہ ہے)

**TypeScript کی تعمیر میں خرابیاں**:
- چلائیں `npm install` مخصوص ایپ ڈائریکٹری میں
- یقینی بنائیں کہ Node.js کا ورژن مطابقت رکھتا ہے
- صاف کریں `node_modules` اور ضرورت پڑنے پر دوبارہ انسٹال کریں

**API کی توثیق میں خرابیاں**:
- تصدیق کریں کہ `.env` فائل موجود ہے اور اس میں درست اقدار ہیں
- یقینی بنائیں کہ API کیز درست اور میعاد ختم ہونے سے محفوظ ہیں
- یقینی بنائیں کہ آپ کے علاقے کے لیے اینڈپوائنٹ URLs درست ہیں

**ماحول کے متغیرات موجود نہیں ہیں**:
- کاپی کریں `.env.copy` کو `.env`
- جس سبق پر آپ کام کر رہے ہیں، اس کی تمام مطلوبہ اقدار درج کریں
- اپ ڈیٹ کرنے کے بعد اپنی ایپلیکیشن دوبارہ شروع کریں `.env`

## اضافی وسائل

- [کورس سیٹ اپ گائیڈ](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [تعاون کے رہنما اصول](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [ضابطۂ اخلاق](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [سیکیورٹی پالیسی](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [جدید کوڈ نمونوں کا مجموعہ](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## پروجیکٹ کے لیے مخصوص نوٹس

- یہ ایک **تعلیمی ریپوزٹری** ہے جو پروڈکشن کوڈ کے بجائے سیکھنے پر مرکوز ہے
- مثالیں جان بوجھ کر سادہ رکھی گئی ہیں اور تصورات سکھانے پر مرکوز ہیں
- کوڈ کے معیار اور تعلیمی وضاحت کے درمیان توازن رکھا گیا ہے
- ہر سبق خود کفیل ہے اور اسے الگ سے مکمل کیا جا سکتا ہے
- یہ ریپوزٹری متعدد API فراہم کنندگان کو سپورٹ کرتی ہے: Azure OpenAI، OpenAI، Microsoft Foundry Models، اور آف لائن فراہم کنندگان جیسے Foundry Local اور Ollama
- مواد متعدد زبانوں میں ہے اور اس کے ترجمے کے لیے خودکار ورک فلو استعمال کیے جاتے ہیں
- سوالات اور معاونت کے لیے Discord پر فعال کمیونٹی

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->