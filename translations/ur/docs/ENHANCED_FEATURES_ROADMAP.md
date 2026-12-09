# بہتر خصوصیات اور بہتری کا روڈمیپ

یہ دستاویز جامع کوڈ جائزے اور صنعتی بہترین طریقوں کے تجزیے کی بنیاد پر، Generative AI for Beginners نصاب کے لیے تجویز کردہ اضافوں اور بہتریوں کا خاکہ پیش کرتی ہے۔

## خلاصۂ انتظامی

کوڈ بیس کا سیکیورٹی، کوڈ کے معیار اور تعلیمی افادیت کے حوالے سے تجزیہ کیا گیا ہے۔ یہ دستاویز فوری اصلاحات، قریبی مدت کی بہتریوں اور مستقبل کے اضافوں کے لیے سفارشات پیش کرتی ہے۔

---

## ۱۔ سیکیورٹی میں بہتریاں (ترجیح: انتہائی اہم)

### ۱.۱ فوری اصلاحات (مکمل)

| مسئلہ | متاثرہ فائلیں | حیثیت |
|-------|----------------|--------|
| ہارڈ کوڈ شدہ SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | درست کر دیا گیا |
| ماحولیاتی متغیرات کی توثیق موجود نہیں | متعدد JS/TS فائلیں | درست کر دیا گیا |
| غیر محفوظ فنکشن کالز | `11-integrating-with-function-calling/js-githubmodels/app.js` | درست کر دیا گیا |
| فائل ہینڈل لیکس | `08-building-search-applications/scripts/` | درست کر دیا گیا |
| درخواستوں کے لیے ٹائم آؤٹ موجود نہیں | `09-building-image-applications/python/` | درست کر دیا گیا |

### ۱.۲ تجویز کردہ اضافی سیکیورٹی خصوصیات

1. **ریٹ لمیٹنگ کی مثالیں**
   - ایسا نمونہ کوڈ شامل کریں جو API کالز کے لیے ریٹ لمیٹنگ نافذ کرنے کا طریقہ دکھائے
   - ایکسپونینشل بیک آف کے طریقوں کی مثالیں دکھائیں

2. **API کلید کی تبدیلی**
   - API کلیدیں تبدیل کرنے کے بہترین طریقوں سے متعلق دستاویزات شامل کریں
   - Azure Key Vault یا اس جیسی سروسز استعمال کرنے کی مثالیں شامل کریں

3. **مواد کی حفاظت کا انضمام**
   - Azure Content Safety API استعمال کرنے کی مثالیں شامل کریں
   - ان پٹ/اور آؤٹ پٹ کی نگرانی کے طریقے دکھائیں

---

## ۲۔ کوڈ کے معیار میں بہتریاں

### ۲.۱ کنفیگریشن فائلیں شامل کی گئیں

| فائل | مقصد |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript کے لِنٹنگ قواعد |
| `.prettierrc` | کوڈ فارمیٹنگ کے معیارات |
| `pyproject.toml` | Python ٹولنگ کی کنفیگریشن (Black، Ruff، mypy) |

### ۲.۲ مشترکہ یوٹیلٹیز بنائی گئیں

نیا `shared/python/` ماڈیول، جس میں شامل ہیں:
- `env_utils.py` - ماحولیاتی متغیرات کا انتظام
- `input_validation.py` - ان پٹ کی توثیق اور صفائی
- `api_utils.py` - محفوظ API درخواست کے ریپرز

### ۲.۳ تجویز کردہ کوڈ بہتریاں

1. **ٹائپ ہنٹس کی کوریج**
   - تمام Python فائلوں میں ٹائپ ہنٹس شامل کریں
   - تمام TS پروجیکٹس میں TypeScript کا سخت موڈ فعال کریں

2. **دستاویزات کے معیارات**
   - تمام Python فنکشنز میں docstrings شامل کریں
   - تمام JavaScript فنکشنز میں JSDoc تبصرے شامل کریں/TypeScript فنکشنز

3. **ٹیسٹنگ فریم ورک**
   - pytest کنفیگریشن اور نمونہ ٹیسٹس شامل کریں _(مکمل: pytest کنفیگریشن `pyproject.toml`میں؛ مشترکہ یوٹیلٹیز کے لیے نمونہ ٹیسٹس [`tests/`](../../../tests) CI میں چلتے ہیں)_
   - JavaScript کے لیے Jest کنفیگریشن شامل کریں/TypeScript

---

## ۳۔ تعلیمی اضافے

### ۳.۱ اسباق کے نئے موضوعات

1. **AI ایپلی کیشنز میں سیکیورٹی** (مجوزہ سبق ۲۲)
   - پرامپٹ انجیکشن کے حملے اور دفاع
   - API کلیدوں کا انتظام
   - مواد کی نگرانی
   - ریٹ لمیٹنگ اور غلط استعمال کی روک تھام

2. **پروڈکشن میں تعیناتی** (مجوزہ سبق ۲۳)
   - Docker کے ساتھ کنٹینرائزیشن
   - CI/CD پائپ لائنز
   - نگرانی اور لاگنگ
   - لاگت کا انتظام

3. **RAG کی جدید تکنیکیں** (مجوزہ سبق ۲۴)
   - ہائبرڈ تلاش (کلیدی لفظ + معنوی)
   - درجہ بندی دوبارہ کرنے کی حکمتِ عملیاں
   - ملٹی موڈل RAG
   - جانچ کے میٹرکس

### ۳.۲ موجودہ اسباق میں بہتریاں

| سبق | تجویز کردہ بہتری |
|--------|------------------------|
| 06 - متن کی تخلیق | اسٹریمنگ جوابات کی مثالیں شامل کریں |
| 07 - چیٹ ایپلی کیشنز | گفتگو کی یادداشت کے طریقے شامل کریں |
| 08 - تلاش کی ایپلی کیشنز | ویکٹر ڈیٹا بیس کا موازنہ شامل کریں |
| 09 - تصویر کی تخلیق | تصویر کی تدوین/اور مختلف صورتیں بنانے کی مثالیں شامل کریں |
| 11 - فنکشن کالنگ | متوازی فنکشن کالنگ شامل کریں |
| 15 - RAG | چنکنگ کی حکمتِ عملیوں کا موازنہ شامل کریں |
| 17 - AI ایجنٹس | متعدد ایجنٹس کی آرکیسٹریشن شامل کریں |

---

## ۴۔ API کی جدید کاری

### ۴.۱ فرسودہ API طریقے (منتقلی مکمل)

تمام Python اور TypeScript **چیٹ** نمونوں کو Chat Completions API سے منتقل کر کے **Responses API پر منتقل کر دیا گیا ہے** (`client.responses.create(...)` → `response.output_text`).

| پرانا طریقہ | نیا طریقہ | حیثیت |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (چیٹ) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | مکمل |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | مکمل |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` پیکیج `client.responses.create()` → `response.output_text` | مکمل |
| `df.append()` (pandas) | `pd.concat()` | مکمل |

> **نوٹ:** بیٹا `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) کو 2026-08-26 کو ریٹائر کر دیا گیا تھا۔ Microsoft Foundry Models کے نمونے اب Foundry `openai` اینڈپوائنٹ کے ساتھ `/openai/v1/` اینڈپوائنٹ: `client.responses.create()` OpenAI ماڈلز کے لیے، مثلاً `gpt-5-mini`، اور `client.chat.completions.create()` غیر OpenAI ماڈلز کے لیے (مثلاً Llama) اور `temperature` ڈیموز استعمال کرتے ہیں۔ `AzureOpenAI()` جہاں اب بھی موزوں ہے، اسے جان بوجھ کر برقرار رکھا گیا ہے (ایمبیڈنگز اور تصویر کی تخلیق).

### ۴.۲ دکھانے کے لیے API کی نئی خصوصیات

1. **ساختی آؤٹ پٹس** (OpenAI)
   - JSON موڈ
   - سخت اسکیما کے ساتھ فنکشن کالنگ

2. **وژن کی صلاحیتیں**
   - GPT-4o کے ساتھ تصویر کا تجزیہ (ویژن)
   - ملٹی موڈل پرامپٹس

3. **Responses API کے اندرونی ٹولز** (پرانے Assistants API کی جگہ لیتا ہے)
   - کوڈ انٹرپریٹر
   - فائل سرچ
   - ویب سرچ اور حسبِ ضرورت ٹولز

---

## ۵۔ انفراسٹرکچر میں بہتریاں

### ۵.۱ CI/CD میں بہتریاں

نافذ کیا گیا [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python لِنٹنگ/فارمیٹنگ (Ruff + Black) لاگو **کیا جاتا ہے** برقرار رکھے گئے `shared/` یوٹیلٹیز ماڈیول پر اور چلتا ہے **مشاورتی** باقی نصاب میں، نیز JavaScript/TypeScript کے لیے مشاورتی ESLint مرحلے کے ساتھ۔ مثالی بنیادی ترتیب یہ تھی:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### ۵.۲ سیکیورٹی اسکیننگ

نافذ کیا گیا [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): Python اور JavaScript کے لیے CodeQL تجزیہ/TypeScript (پش، پل ریکوئسٹ اور ہفتہ وار شیڈول پر) نیز پل ریکوئسٹس پر انحصار کا جائزہ۔ مثالی بنیادی ترتیب یہ تھی:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## ۶۔ ڈویلپر کے تجربے میں بہتریاں

### ۶.۱ DevContainer میں بہتریاں

نافذ کیا گیا [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) اور [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): کنٹینر میں اب Pylance، Black فارمیٹر، Ruff، ESLint، Prettier اور Copilot ایکسٹینشنز شامل ہیں، سیو کرتے وقت فارمیٹنگ فعال ہے جو ریپو کی Black/اور Prettier کنفیگریشن سے منسلک ہے، اور ڈویلپر ٹولنگ انسٹال کرتا ہے (`ruff`, `black`, `mypy`, `pytest`) تاکہ [کوڈ کے معیار کا ورک فلو](../../../.github/workflows/code-quality.yml) مقامی طور پر دہرایا جا سکے۔ `mcr.microsoft.com/devcontainers/universal` بیس امیج میں پہلے ہی Python اور Node شامل ہیں، اس لیے کسی اضافی خصوصیت کی ضرورت نہیں۔ مثالی بنیادی ترتیب یہ تھی:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### ۶.۲ انٹرایکٹو پلے گراؤنڈ

شامل کرنے پر غور کریں:
- پہلے سے بھری ہوئی API کلیدوں والی Jupyter نوٹ بکس (ماحولیاتی متغیرات کے ذریعے)
- Gradio/بصری انداز میں سیکھنے والوں کے لیے Streamlit ڈیموز
- علم کی جانچ کے لیے انٹرایکٹو کوئزز

---

## ۷۔ متعدد زبانوں کی معاونت

### ۷.۱ موجودہ زبانوں کی کوریج

| ٹیکنالوجی | شامل اسباق | حیثیت |
|------------|-----------------|--------|
| Python | تمام | مکمل |
| TypeScript | 06-09, 11 | جزوی |
| JavaScript | 06-08, 11 | جزوی |
| .NET/C# | کچھ | جزوی |

### ۷.۲ تجویز کردہ اضافے

1. **Go** - AI میں بڑھتا ہوا/اور ML ٹولنگ
2. **Rust** - کارکردگی کے لحاظ سے حساس ایپلی کیشنز
3. **Java/Kotlin** - انٹرپرائز ایپلی کیشنز

---

## ۸۔ کارکردگی کی بہتری

### ۸.۱ کوڈ کی سطح پر بہتری

1. **Async/Await کے طریقے**
   - بیچ پروسیسنگ کے لیے async مثالیں شامل کریں
   - متوازی API کالز دکھائیں

2. **کیشنگ کی حکمتِ عملیاں**
   - ایمبیڈنگ کیشنگ کی مثالیں شامل کریں
   - جوابات کی کیشنگ کے طریقے دکھائیں

3. **ٹوکن کی بہتری**
   - tiktoken کے استعمال کی مثالیں شامل کریں
   - پرامپٹ کو مختصر کرنے کی تکنیکیں دکھائیں

### ۸.۲ لاگت کم کرنے کی مثالیں

ایسی مثالیں شامل کریں جو دکھائیں:
- کام کی پیچیدگی کے مطابق ماڈل کا انتخاب
- ٹوکن کی بچت کے لیے پرامپٹ انجینئرنگ
- زیادہ مقدار کے آپریشنز کے لیے بیچ پروسیسنگ

---

## ۹۔ رسائی پذیری اور بین الاقوامی کاری

### ۹.۱ ترجمے کی موجودہ صورتِ حال

تمام تراجم **مکمل ہیں** اور خودکار طور پر تیار کیے جاتے ہیں [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)، جو نصاب کے 50 سے زیادہ زبانوں کے نسخوں کو انگریزی ماخذ کے ساتھ ہم آہنگ رکھتا اور تازہ کرتا ہے۔ ترجمہ شدہ مواد اس ڈائریکٹری کے تحت موجود ہے `translations/` اور مقامی بنائی گئی تصاویر اس ڈائریکٹری کے تحت `translated_images/`؛ دستیاب زبانوں کی مکمل فہرست ریپوزٹری کے README کے آغاز میں شائع کی گئی ہے۔

| پہلو | حیثیت |
|--------|--------|
| ترجمے کی کوریج | مکمل — 50 سے زیادہ زبانیں، تمام اسباق |
| ترجمے کا طریقہ | خودکار، بذریعہ [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| انگریزی ماخذ کے ساتھ ہم آہنگ رکھا جاتا ہے | ہاں — خودکار طور پر دوبارہ تیار کیا جاتا ہے |

### ۹.۲ رسائی پذیری میں بہتریاں

1. تمام تصاویر کے لیے متبادل متن شامل کریں
2. یقینی بنائیں کہ کوڈ کے نمونوں میں درست نحوی نمایاں کاری ہو
3. تمام ویڈیو مواد کے لیے ویڈیو ٹرانسکرپٹس شامل کریں
4. یقینی بنائیں کہ رنگوں کا تضاد WCAG رہنما اصولوں کے مطابق ہو

---

## ۱۰۔ نفاذ کی ترجیحات

### مرحلہ ۱: فوری (ہفتہ ۱-۲)
- [x] انتہائی اہم سیکیورٹی مسائل درست کریں
- [x] کوڈ کے معیار کی کنفیگریشن شامل کریں
- [x] مشترکہ یوٹیلٹیز بنائیں
- [x] سیکیورٹی رہنما اصولوں کی دستاویز بنائیں

### مرحلہ ۲: قلیل مدتی (ہفتہ ۳-۴)
- [x] فرسودہ API طریقوں کو اپ ڈیٹ کریں (Chat Completions → Responses API، Python + TypeScript)
- [ ] تمام Python فائلوں میں ٹائپ ہنٹس شامل کریں (برقرار رکھے گئے `shared/` ماڈیول میں مکمل؛ سبق کے نمونے سادہ رکھے گئے)
- [x] CI/کوڈ کے معیار کے لیے CD ورک فلو شامل کریں
- [x] سیکیورٹی اسکیننگ کا ورک فلو بنائیں

### مرحلہ ۳: درمیانی مدت (مہینہ ۲-۳)
- [ ] سیکیورٹی کا نیا سبق شامل کریں
- [ ] پروڈکشن میں تعیناتی کا سبق شامل کریں
- [x] DevContainer کی ترتیب بہتر بنائیں
- [ ] انٹرایکٹو ڈیموز شامل کریں

### مرحلہ ۴: طویل مدتی (مہینہ ۴+)
- [ ] RAG کا جدید سبق شامل کریں
- [ ] زبانوں کی کوریج بڑھائیں
- [ ] جامع ٹیسٹ سوٹ شامل کریں
- [ ] سرٹیفکیشن پروگرام بنائیں

---

## نتیجہ

یہ روڈمیپ Generative AI for Beginners نصاب کو بہتر بنانے کے لیے ایک منظم طریقۂ کار پیش کرتا ہے۔ سیکیورٹی کے خدشات دور کرنے، APIs کو جدید بنانے اور تعلیمی مواد شامل کرنے سے یہ کورس طلبہ کو حقیقی دنیا میں AI ایپلی کیشنز کی تیاری کے لیے بہتر طور پر تیار کرے گا۔

سوالات یا تعاون کے لیے، براہِ کرم GitHub ریپوزٹری میں ایک ایشو کھولیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->