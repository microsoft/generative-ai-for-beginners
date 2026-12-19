# خارطة طريق الميزات والتحسينات المعززة

توضح هذه الوثيقة التحسينات والتطويرات الموصى بها لمنهج الذكاء الاصطناعي التوليدي للمبتدئين، استنادًا إلى مراجعة شاملة للشفرة وتحليل أفضل الممارسات في المجال.

## الملخص التنفيذي

تم تحليل قاعدة الشفرة من حيث الأمان وجودة الشفرة والفعالية التعليمية. تقدم هذه الوثيقة توصيات للإصلاحات الفورية والتحسينات القريبة والتطويرات المستقبلية.

---

## 1. تحسينات الأمان (الأولوية: حرجة)

### 1.1 إصلاحات فورية (مكتمل)

| المشكلة | الملفات المتأثرة | الحالة |
|-------|----------------|--------|
| مضمّن مباشرةً في الشفرة SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | تم الإصلاح |
| غياب التحقق من متغيرات البيئة | ملفات JS متعددة/ملفات TS | تم الإصلاح |
| استدعاءات الدوال غير الآمنة | `11-integrating-with-function-calling/js-githubmodels/app.js` | تم الإصلاح |
| تسرّب مقابض الملفات | `08-building-search-applications/scripts/` | تم الإصلاح |
| غياب مهلات الطلبات | `09-building-image-applications/python/` | تم الإصلاح |

### 1.2 ميزات أمان إضافية موصى بها

1. **أمثلة على تحديد معدل الطلبات**
   - إضافة أمثلة للشفرة توضح كيفية تطبيق تحديد معدل الطلبات عند إجراء استدعاءات API
   - توضيح أنماط التراجع الأسي

2. **تدوير مفاتيح API**
   - إضافة توثيق حول أفضل الممارسات لتدوير مفاتيح API
   - تضمين أمثلة على استخدام Azure Key Vault أو خدمات مشابهة

3. **دمج سلامة المحتوى**
   - إضافة أمثلة تستخدم Azure Content Safety API
   - توضيح أنماط الإشراف على المدخلات/والمخرجات

---

## 2. تحسينات جودة الشفرة

### 2.1 إضافة ملفات التهيئة

| الملف | الغرض |
|------|---------|
| `.eslintrc.json` | JavaScript/قواعد تدقيق TypeScript |
| `.prettierrc` | معايير تنسيق الشفرة |
| `pyproject.toml` | تهيئة أدوات Python (Black وRuff وmypy) |

### 2.2 إنشاء أدوات مساعدة مشتركة

وحدة `shared/python/` جديدة تتضمن:
- `env_utils.py` - التعامل مع متغيرات البيئة
- `input_validation.py` - التحقق من المدخلات وتنقيحها
- `api_utils.py` - أغلفة آمنة لطلبات API

### 2.3 تحسينات الشفرة الموصى بها

1. **تغطية تلميحات الأنواع**
   - إضافة تلميحات الأنواع إلى جميع ملفات Python
   - تمكين الوضع الصارم في TypeScript في جميع مشاريع TS

2. **معايير التوثيق**
   - إضافة تعليقات توثيقية إلى جميع دوال Python
   - إضافة تعليقات JSDoc إلى جميع دوال/JavaScript وTypeScript

3. **إطار عمل الاختبارات**
   - إضافة تهيئة pytest واختبارات نموذجية _(تم إنجازها: تهيئة pytest في `pyproject.toml`؛ والاختبارات النموذجية للأدوات المساعدة المشتركة في [`tests/`](../../../tests) تُشغّل في CI)_
   - إضافة تهيئة Jest لـ JavaScript/وTypeScript

---

## 3. تحسينات تعليمية

### 3.1 موضوعات دروس جديدة

1. **الأمان في تطبيقات الذكاء الاصطناعي** (الدرس المقترح 22)
   - هجمات حقن المطالبات وسبل التصدي لها
   - إدارة مفاتيح API
   - الإشراف على المحتوى
   - تحديد معدل الطلبات ومنع إساءة الاستخدام

2. **النشر في بيئة الإنتاج** (الدرس المقترح 23)
   - إنشاء الحاويات باستخدام Docker
   - مسارات CI/وCD
   - المراقبة وتسجيل الأحداث
   - إدارة التكاليف

3. **تقنيات RAG المتقدمة** (الدرس المقترح 24)
   - البحث الهجين (باستخدام الكلمات المفتاحية والدلالات)
   - استراتيجيات إعادة الترتيب
   - RAG متعدد الوسائط
   - مقاييس التقييم

### 3.2 تحسينات الدروس الحالية

| الدرس | التحسين الموصى به |
|--------|------------------------|
| 06 - توليد النصوص | إضافة أمثلة على استجابات البث |
| 07 - تطبيقات المحادثة | إضافة أنماط ذاكرة المحادثة |
| 08 - تطبيقات البحث | إضافة مقارنة بين قواعد بيانات المتجهات |
| 09 - توليد الصور | إضافة أمثلة على تحرير الصور/وتنويعاتها |
| 11 - استدعاء الدوال | إضافة استدعاء متوازٍ للدوال |
| 15 - RAG | إضافة مقارنة بين استراتيجيات تقسيم النصوص |
| 17 - وكلاء الذكاء الاصطناعي | إضافة تنسيق عمل الوكلاء المتعددين |

---

## 4. تحديث API

### 4.1 أنماط API المتوقفة (اكتمل الترحيل)

جميع أمثلة Python وTypeScript **للمحادثة** تم ترحيلها من Chat Completions API إلى **Responses API** (`client.responses.create(...)` → `response.output_text`).

| النمط القديم | النمط الجديد | الحالة |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (للمحادثة) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | مكتمل |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | مكتمل |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` الحزمة `client.responses.create()` → `response.output_text` | مكتمل |
| `df.append()` (pandas) | `pd.concat()` | مكتمل |

> **ملاحظة:** تم إيقاف الإصدار التجريبي من `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) في 2026-08-26. تستخدم الآن أمثلة Microsoft Foundry Models `openai` SDK مع نقطة النهاية الخاصة بـ Foundry `/openai/v1/` : `client.responses.create()` لنماذج OpenAI مثل `gpt-5-mini`، و `client.chat.completions.create()` للنماذج غير التابعة إلى OpenAI (مثل Llama) و `temperature` العروض التوضيحية. `AzureOpenAI()` يُحتفظ به عمدًا حيثما ظل صالحًا (للتضمينات وتوليد الصور).

### 4.2 ميزات API جديدة للتوضيح

1. **المخرجات المنظّمة** (OpenAI)
   - وضع JSON
   - استدعاء الدوال باستخدام مخططات صارمة

2. **إمكانات الرؤية**
   - تحليل الصور باستخدام GPT-4o (للرؤية)
   - مطالبات متعددة الوسائط

3. **الأدوات المدمجة في Responses API** (تحل محل Assistants API القديمة)
   - مفسّر الشفرة
   - البحث في الملفات
   - البحث على الويب والأدوات المخصصة

---

## 5. تحسينات البنية التحتية

### 5.1 CI/وتحسينات CD

تم تطبيقها في [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): تدقيق Python/وتنسيقه (Ruff وBlack) مُطبّق **إلزاميًا** على وحدة الأدوات المساعدة التي تتم صيانتها `shared/` ويُشغّل **على سبيل الاسترشاد** على بقية المنهج، إلى جانب تشغيل ESLint استرشاديًا على JavaScript/وTypeScript. وكان خط الأساس التوضيحي كما يلي:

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

تم تطبيقه في [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): تحليل CodeQL لـ Python وJavaScript/وTypeScript (عند الدفع إلى المستودع وفتح طلبات السحب، ووفق جدول أسبوعي) إضافةً إلى مراجعة التبعيات في طلبات السحب. وكان خط الأساس التوضيحي كما يلي:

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

تم تطبيقها في [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) و [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): تتضمن الحاوية الآن إضافات Pylance وBlack formatter وRuff وESLint وPrettier وCopilot، وتفعّل التنسيق عند الحفظ وفق إعداد Black/وإعداد Prettier في المستودع، كما تثبّت أدوات المطور (`ruff`, `black`, `mypy`, `pytest`) بحيث يمكن [إعادة تنفيذ سير عمل جودة الشفرة](../../../.github/workflows/code-quality.yml) محليًا. وتتضمن `mcr.microsoft.com/devcontainers/universal` الصورة الأساسية Python وNode بالفعل، لذا لا حاجة إلى ميزات إضافية. وكان خط الأساس التوضيحي كما يلي:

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

### 6.2 بيئة تجريبية تفاعلية

يُنظر في إضافة:
- دفاتر Jupyter مع مفاتيح API معبأة مسبقًا (عبر البيئة)
- عروض Gradio/وStreamlit التوضيحية للمتعلمين بصريًا
- اختبارات قصيرة تفاعلية لتقييم المعرفة

---

## 7. دعم لغات متعددة

### 7.1 تغطية اللغات الحالية

| التقنية | الدروس المشمولة | الحالة |
|------------|-----------------|--------|
| Python | الكل | مكتمل |
| TypeScript | 06-09, 11 | جزئي |
| JavaScript | 06-08, 11 | جزئي |
| .NET/C## | بعضها | جزئي |

### 7.2 الإضافات الموصى بها

1. **Go** - تزايد استخدامه في أدوات الذكاء الاصطناعي/والتعلم الآلي
2. **Rust** - التطبيقات الحساسة للأداء
3. **Java/Kotlin** - تطبيقات المؤسسات

---

## 8. تحسينات الأداء

### 8.1 تحسينات على مستوى الشفرة

1. **أنماط Async/وAwait**
   - إضافة أمثلة غير متزامنة لمعالجة الدُفعات
   - توضيح استدعاءات API المتزامنة

2. **استراتيجيات التخزين المؤقت**
   - إضافة أمثلة على التخزين المؤقت للتضمينات
   - توضيح أنماط التخزين المؤقت للاستجابات

3. **تحسين استخدام الرموز**
   - إضافة أمثلة على استخدام tiktoken
   - توضيح تقنيات ضغط المطالبات

### 8.2 أمثلة على تحسين التكلفة

إضافة أمثلة توضح:
- اختيار النموذج بناءً على مدى تعقيد المهمة
- هندسة المطالبات لتحقيق كفاءة استخدام الرموز
- معالجة الدُفعات للعمليات واسعة النطاق

---

## 9. إمكانية الوصول والتدويل

### 9.1 حالة الترجمة الحالية

جميع الترجمات **مكتملة** ويتم إنشاؤها تلقائيًا بواسطة [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)، الذي ينتج نسخ المنهج بأكثر من 50 لغة ويحافظ على تزامنها مع المصدر الإنجليزي. يوجد المحتوى المترجم ضمن `translations/` والصور المعرّبة ضمن `translated_images/`؛ وتُنشر القائمة الكاملة باللغات المتاحة أعلى ملف README في المستودع.

| الجانب | الحالة |
|--------|--------|
| تغطية الترجمة | مكتملة — أكثر من 50 لغة، وجميع الدروس |
| طريقة الترجمة | مؤتمتة باستخدام [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| متزامنة مع المصدر الإنجليزي | نعم — يُعاد إنشاؤها تلقائيًا |

### 9.2 تحسينات إمكانية الوصول

1. إضافة نص بديل إلى جميع الصور
2. ضمان تمييز بناء الجملة على نحو مناسب في نماذج الشفرة
3. إضافة نصوص مكتوبة لجميع محتويات الفيديو
4. ضمان توافق تباين الألوان مع إرشادات WCAG

---

## 10. أولوية التنفيذ

### المرحلة 1: فورية (الأسبوع 1-2)
- [x] إصلاح مشكلات الأمان الحرجة
- [x] إضافة تهيئة جودة الشفرة
- [x] إنشاء أدوات مساعدة مشتركة
- [x] توثيق إرشادات الأمان

### المرحلة 2: قصيرة الأجل (الأسبوع 3-4)
- [x] تحديث أنماط API المتوقفة (Chat Completions → Responses API، في Python وTypeScript)
- [ ] إضافة تلميحات الأنواع إلى جميع ملفات Python (أُنجز ذلك في `shared/` الوحدة التي تتم صيانتها؛ وأُبقيت أمثلة الدروس بسيطة)
- [x] إضافة مسارات CI/وCD لجودة الشفرة
- [x] إنشاء مسار عمل لفحص الأمان

### المرحلة 3: متوسطة الأجل (الشهر 2-3)
- [ ] إضافة درس جديد عن الأمان
- [ ] إضافة درس عن النشر في بيئة الإنتاج
- [x] تحسين إعداد DevContainer
- [ ] إضافة عروض توضيحية تفاعلية

### المرحلة 4: طويلة الأجل (الشهر 4 فما بعد)
- [ ] إضافة درس متقدم عن RAG
- [ ] توسيع نطاق دعم اللغات
- [ ] إضافة مجموعة اختبارات شاملة
- [ ] إنشاء برنامج اعتماد

---

## الخلاصة

توفر خارطة الطريق هذه نهجًا منظمًا لتحسين منهج الذكاء الاصطناعي التوليدي للمبتدئين. ومن خلال معالجة المخاوف الأمنية وتحديث واجهات API وإضافة محتوى تعليمي، ستُعد الدورة الطلاب على نحو أفضل لتطوير تطبيقات الذكاء الاصطناعي في العالم الواقعي.

للاستفسارات أو المساهمات، يُرجى فتح بلاغ في مستودع GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->