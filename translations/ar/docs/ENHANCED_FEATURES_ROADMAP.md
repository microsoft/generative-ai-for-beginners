# خارطة طريق الميزات والتحسينات المُعزَّزة

يوضح هذا المستند التحسينات والتطويرات الموصى بها لمنهج الذكاء الاصطناعي التوليدي للمبتدئين، استنادًا إلى مراجعة شاملة للشفرة وتحليل أفضل الممارسات في المجال.

## الملخص التنفيذي

تم تحليل قاعدة الشفرة من حيث الأمان وجودة الشفرة والفعالية التعليمية. يقدم هذا المستند توصيات للإصلاحات الفورية والتحسينات قصيرة الأجل والتطويرات المستقبلية.

---

## 1. تحسينات الأمان (الأولوية: حرجة)

### 1.1 إصلاحات فورية (مكتملة)

| المشكلة | الملفات المتأثرة | الحالة |
|-------|----------------|--------|
| SECRET_KEY مُضمَّن مباشرةً في الشفرة | `05-advanced-prompts/python/aoai-solution.py` | أُصلحت |
| عدم التحقق من متغيرات البيئة | ملفات JS/TS متعددة | أُصلحت |
| استدعاءات دوال غير آمنة | `11-integrating-with-function-calling/js-githubmodels/app.js` | أُصلحت |
| تسرّب مقابض الملفات | `08-building-search-applications/scripts/` | أُصلحت |
| عدم تحديد مهلات للطلبات | `09-building-image-applications/python/` | أُصلحت |

### 1.2 ميزات أمان إضافية موصى بها

1. **أمثلة تحديد معدل الطلبات**
   - إضافة مثال للشفرة يوضح كيفية تطبيق تحديد معدل الطلبات لاستدعاءات API
   - شرح أنماط التراجع الأسي

2. **تدوير مفاتيح API**
   - إضافة وثائق حول أفضل الممارسات لتدوير مفاتيح API
   - تضمين أمثلة على استخدام Azure Key Vault أو خدمات مشابهة

3. **تكامل سلامة المحتوى**
   - إضافة أمثلة تستخدم Azure Content Safety API
   - شرح أنماط الإشراف على المدخلات والمخرجات

---

## 2. تحسينات جودة الشفرة

### 2.1 إضافة ملفات التهيئة

| الملف | الغرض |
|------|---------|
| `.eslintrc.json` | قواعد فحص JavaScript/TypeScript |
| `.prettierrc` | معايير تنسيق الشفرة |
| `pyproject.toml` | تهيئة أدوات Python (Black وRuff وmypy) |

### 2.2 إنشاء أدوات مساعدة مشتركة

وحدة `shared/python/` جديدة تتضمن:
- `env_utils.py` - التعامل مع متغيرات البيئة
- `input_validation.py` - التحقق من صحة المدخلات وتنقيتها
- `api_utils.py` - أغلفة آمنة لطلبات API

### 2.3 تحسينات الشفرة الموصى بها

1. **تغطية تلميحات الأنواع**
   - إضافة تلميحات الأنواع إلى جميع ملفات Python
   - تفعيل الوضع الصارم في TypeScript في جميع مشروعات TS

2. **معايير التوثيق**
   - إضافة سلاسل توثيق إلى جميع دوال Python
   - إضافة تعليقات JSDoc إلى جميع دوال JavaScript/TypeScript

3. **إطار عمل الاختبارات**
   - إضافة تهيئة pytest واختبارات نموذجية _(أُنجز: تهيئة pytest في `pyproject.toml`؛ وتُشغَّل الاختبارات النموذجية للأدوات المساعدة المشتركة في [`tests/`](../../../tests) ضمن CI)_
   - إضافة تهيئة Jest لـ JavaScript/TypeScript

---

## 3. التحسينات التعليمية

### 3.1 موضوعات دروس جديدة

1. **الأمان في تطبيقات الذكاء الاصطناعي** (الدرس المقترح 22)
   - هجمات حقن الموجِّهات ووسائل الدفاع عنها
   - إدارة مفاتيح API
   - الإشراف على المحتوى
   - تحديد معدل الطلبات ومنع إساءة الاستخدام

2. **النشر في بيئة الإنتاج** (الدرس المقترح 23)
   - إنشاء الحاويات باستخدام Docker
   - مسارات CI/CD
   - المراقبة والتسجيل
   - إدارة التكاليف

3. **تقنيات RAG المتقدمة** (الدرس المقترح 24)
   - البحث الهجين (بالكلمات المفتاحية + الدلالي)
   - استراتيجيات إعادة الترتيب
   - RAG متعدد الوسائط
   - مقاييس التقييم

### 3.2 تحسينات الدروس الحالية

| الدرس | التحسين الموصى به |
|--------|------------------------|
| 06 - توليد النصوص | إضافة أمثلة لاستجابات البث |
| 07 - تطبيقات المحادثة | إضافة أنماط ذاكرة المحادثة |
| 08 - تطبيقات البحث | إضافة مقارنة بين قواعد البيانات المتجهية |
| 09 - توليد الصور | إضافة أمثلة لتحرير الصور وإنشاء تنويعات منها |
| 11 - استدعاء الدوال | إضافة استدعاء متوازٍ للدوال |
| 15 - RAG | إضافة مقارنة بين استراتيجيات تقسيم النصوص إلى مقاطع |
| 17 - وكلاء الذكاء الاصطناعي | إضافة تنسيق عمل متعدد الوكلاء |

---

## 4. تحديث واجهات API

### 4.1 أنماط API المتوقفة (اكتمل الترحيل)

تم ترحيل جميع نماذج **المحادثة** المكتوبة بـ Python وTypeScript من Chat Completions API إلى **Responses API** (`client.responses.create(...)` → `response.output_text`).

| النمط القديم | النمط الجديد | الحالة |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (محادثة) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | مكتمل |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | مكتمل |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | حزمة `openai` ‏`client.responses.create()` → `response.output_text` | مكتمل |
| `df.append()` (pandas) | `pd.concat()` | مكتمل |

> **ملاحظة:** أُوقِفت حزمة SDK التجريبية `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) في 2026-08-26. تستخدم نماذج Microsoft Foundry Models الآن حزمة SDK `openai` مع نقطة النهاية `/openai/v1/` في Foundry: ‏`client.responses.create()` لنماذج OpenAI مثل `gpt-5-mini`، و`client.chat.completions.create()` للنماذج غير التابعة لـ OpenAI (مثل Llama) والعروض التوضيحية `temperature`. وقد أُبقي على `AzureOpenAI()` عمدًا في المواضع التي لا يزال صالحًا فيها (التضمينات وتوليد الصور).

### 4.2 ميزات API جديدة لعرضها

1. **المخرجات المنظَّمة** (OpenAI)
   - وضع JSON
   - استدعاء الدوال باستخدام مخططات صارمة

2. **إمكانات الرؤية**
   - تحليل الصور باستخدام GPT-4o (الرؤية)
   - موجِّهات متعددة الوسائط

3. **الأدوات المضمنة في Responses API** (تحل محل Assistants API القديمة)
   - مفسر الشفرة
   - البحث في الملفات
   - البحث على الويب والأدوات المخصصة

---

## 5. تحسينات البنية التحتية

### 5.1 تحسينات CI/CD

تم التنفيذ في [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): يُطبَّق فحص الشفرة وتنسيقها بلغة Python (Ruff + Black) **إلزاميًا** على وحدة الأدوات المساعدة `shared/` المُعتمدة، ويُجرى **للاسترشاد** على بقية المنهج، إلى جانب تمرير ESLint استرشادي على JavaScript/TypeScript. وكان خط الأساس التوضيحي كما يلي:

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

### 5.2 فحص الأمان

تم التنفيذ في [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): تحليل CodeQL للغتي Python وJavaScript/TypeScript (عند الدفع إلى المستودع، وطلبات السحب، ووفق جدول أسبوعي) إلى جانب مراجعة التبعيات في طلبات السحب. وكان خط الأساس التوضيحي كما يلي:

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

## 6. تحسينات تجربة المطور

### 6.1 تحسينات DevContainer

تم التنفيذ في [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) و[`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): تتضمن الحاوية الآن إضافات Pylance وBlack formatter وRuff وESLint وPrettier وCopilot، وتفعّل التنسيق عند الحفظ وفق إعدادات Black/Prettier في المستودع، كما تثبّت أدوات المطور (`ruff` و`black` و`mypy` و`pytest`) لإتاحة إعادة إنتاج [سير عمل جودة الشفرة](../../../.github/workflows/code-quality.yml) محليًا. وتضم صورة الأساس `mcr.microsoft.com/devcontainers/universal` Python وNode بالفعل، لذا لا حاجة إلى ميزات إضافية. وكان خط الأساس التوضيحي كما يلي:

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

### 6.2 ساحة تجارب تفاعلية

يُنصح بإضافة:
- دفاتر Jupyter تتضمن مفاتيح API مُعبأة مسبقًا (عبر البيئة)
- عروض Gradio/Streamlit التوضيحية للمتعلمين بصريًا
- اختبارات قصيرة تفاعلية لتقييم المعرفة

---

## 7. دعم لغات متعددة

### 7.1 تغطية اللغات الحالية

| التقنية | الدروس المشمولة | الحالة |
|------------|-----------------|--------|
| Python | الكل | مكتمل |
| TypeScript | 06-09، 11 | جزئي |
| JavaScript | 06-08، 11 | جزئي |
| .NET/C# | بعض الدروس | جزئي |

### 7.2 إضافات موصى بها

1. **Go** - تزداد شعبيتها في أدوات AI/ML
2. **Rust** - للتطبيقات الحساسة للأداء
3. **Java/Kotlin** - لتطبيقات المؤسسات

---

## 8. تحسينات الأداء

### 8.1 تحسينات على مستوى الشفرة

1. **أنماط Async/Await**
   - إضافة أمثلة غير متزامنة لمعالجة الدُفعات
   - توضيح استدعاءات API المتزامنة

2. **استراتيجيات التخزين المؤقت**
   - إضافة أمثلة للتخزين المؤقت للتضمينات
   - توضيح أنماط التخزين المؤقت للاستجابات

3. **تحسين استخدام الرموز**
   - إضافة أمثلة على استخدام tiktoken
   - توضيح تقنيات ضغط الموجِّهات

### 8.2 أمثلة تحسين التكلفة

إضافة أمثلة توضح:
- اختيار النموذج بناءً على تعقيد المهمة
- هندسة الموجِّهات لاستخدام الرموز بكفاءة
- معالجة الدُفعات للعمليات المجمعة

---

## 9. إمكانية الوصول والتدويل

### 9.1 حالة الترجمة الحالية

اكتملت **جميع الترجمات**، ويُنشئها تلقائيًا [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)، الذي ينتج أكثر من 50 نسخة لغوية من المنهج ويحافظ على تزامنها مع المصدر الإنجليزي. يوجد المحتوى المترجم ضمن `translations/`، والصور الموطّنة ضمن `translated_images/`؛ وتُنشر القائمة الكاملة باللغات المتاحة في أعلى ملف README للمستودع.

| الجانب | الحالة |
|--------|--------|
| تغطية الترجمة | مكتملة — أكثر من 50 لغة، وجميع الدروس |
| طريقة الترجمة | آلية عبر [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| الحفاظ على التزامن مع المصدر الإنجليزي | نعم — يُعاد إنشاؤها تلقائيًا |

### 9.2 تحسينات إمكانية الوصول

1. إضافة نص بديل إلى جميع الصور
2. التأكد من إبراز صياغة الشفرة في العينات بشكل مناسب
3. إضافة نصوص مفرغة لجميع محتويات الفيديو
4. التأكد من استيفاء تباين الألوان لإرشادات WCAG

---

## 10. أولوية التنفيذ

### المرحلة 1: فورية (الأسبوع 1-2)
- [x] إصلاح مشكلات الأمان الحرجة
- [x] إضافة تهيئة جودة الشفرة
- [x] إنشاء أدوات مساعدة مشتركة
- [x] توثيق إرشادات الأمان

### المرحلة 2: قصيرة الأجل (الأسبوع 3-4)
- [x] تحديث أنماط API المتوقفة (Chat Completions → Responses API، Python + TypeScript)
- [ ] إضافة تلميحات الأنواع إلى جميع ملفات Python (أُنجز ذلك لوحدة `shared/` المعتمدة؛ وأُبقيت عينات الدروس بسيطة)
- [x] إضافة مسارات عمل CI/CD لجودة الشفرة
- [x] إنشاء مسار عمل لفحص الأمان

### المرحلة 3: متوسطة الأجل (الشهر 2-3)
- [ ] إضافة درس جديد عن الأمان
- [ ] إضافة درس عن النشر في بيئة الإنتاج
- [x] تحسين إعداد DevContainer
- [ ] إضافة عروض توضيحية تفاعلية

### المرحلة 4: طويلة الأجل (الشهر 4+)
- [ ] إضافة درس متقدم عن RAG
- [ ] توسيع تغطية اللغات
- [ ] إضافة مجموعة اختبارات شاملة
- [ ] إنشاء برنامج اعتماد

---

## الخلاصة

تقدم خارطة الطريق هذه نهجًا منظمًا لتحسين منهج الذكاء الاصطناعي التوليدي للمبتدئين. ومن خلال معالجة المخاوف الأمنية وتحديث واجهات API وإضافة محتوى تعليمي، ستُعد الدورة الطلاب بشكل أفضل لتطوير تطبيقات الذكاء الاصطناعي في العالم الحقيقي.

للأسئلة أو المساهمات، يُرجى فتح مسألة في مستودع GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->