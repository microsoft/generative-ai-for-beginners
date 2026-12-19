# AGENTS.md

## نظرة عامة على المشروع

يحتوي هذا المستودع على منهج شامل من 21 درسًا يعلّم أساسيات الذكاء الاصطناعي التوليدي وتطوير التطبيقات. صُممت الدورة للمبتدئين وتغطي كل شيء بدءًا من المفاهيم الأساسية وصولًا إلى إنشاء تطبيقات جاهزة للاستخدام الإنتاجي.

**التقنيات الأساسية:**
- Python 3.12+ (يُوصى باستخدام Python 3.14.11) مع المكتبات: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript مع Node.js والمكتبات: `openai` (Azure OpenAI وMicrosoft Foundry Models، وكلاهما عبر `/openai/v1/` نقطة النهاية)
- الإصدار التجريبي من `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) تم إيقاف SDK في 2026-08-26؛ لا تستخدمه - استخدم `openai` SDK مع Foundry `/openai/v1/` بدلًا من ذلك
- Azure OpenAI Service وOpenAI API وMicrosoft Foundry Models (تم إيقاف GitHub Models في نهاية يوليو 2026)
- دفاتر Jupyter للتعلّم التفاعلي
- حاويات Dev Containers لبيئة تطوير متسقة

**بنية المستودع:**
- مجلدات الدروس الـ21 المرقمة (00-21) التي تحتوي على ملفات README وأمثلة برمجية وتكليفات
- تطبيقات متعددة: أمثلة Python وTypeScript وأحيانًا .NET
- دليل الترجمات الذي يضم إصدارات بأكثر من 40 لغة
- إعداد مركزي عبر `.env` ملف (استخدم `.env.copy` كنموذج)

## أوامر الإعداد

### إعداد المستودع الأولي

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### إعداد بيئة Python

استخدم Python 3.14.11 للبيئات الجديدة. الحد الأدنى للإصدار المدعوم هو Python 3.12.
أنشئ بيئة منفصلة للدروس التي لديها ملف متطلبات خاص بها.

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

### Node.js/إعداد TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### إعداد Dev Container (موصى به)

يتضمن المستودع `.devcontainer` إعدادًا لـ GitHub Codespaces أو VS Code Dev Containers:

1. افتح المستودع في GitHub Codespaces أو VS Code مع إضافة Dev Containers
2. سيقوم Dev Container تلقائيًا بما يلي:
   - تثبيت تبعيات Python من `requirements.txt`
   - تشغيل برنامج ما بعد الإنشاء (`.devcontainer/post-create.sh`)
   - إعداد نواة Jupyter

## سير عمل التطوير

### متغيرات البيئة

تستخدم جميع الدروس التي تتطلب الوصول إلى واجهة API متغيرات البيئة المحددة في `.env`:

- `OPENAI_API_KEY` - لواجهة OpenAI API
- `OPENAI_IMAGE_MODEL` - تجاوز اختياري مباشر للقطة صورة OpenAI (الافتراضي: `gpt-image-2.5-flare-2026-09-08`؛ تظل بوابة دورة الحياة مفتوحة)
- `AZURE_OPENAI_API_KEY` - لـ Azure OpenAI في Microsoft Foundry (أصبح Azure OpenAI Service الآن جزءًا من Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` عنوان URL لنقطة نهاية Azure OpenAI (نقطة نهاية مورد Foundry)
- `AZURE_OPENAI_DEPLOYMENT` اسم نشر نموذج النصوص (المرشح المقترح للدورة: `gpt-6-luna`، إصدار Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` اسم نشر نموذج التضمينات (الإعداد الافتراضي للدورة: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - نشر صورة منفصل للدرس 09؛ لا تستخدم مطلقًا نشر النصوص
- `AZURE_OPENAI_API_VERSION` - إصدار واجهة API (الافتراضي: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - لنماذج Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - عنوان URL الأساسي لمورد Microsoft Foundry (مثلًا `https://<resource-name>.services.ai.azure.com`، دون لاحقة `/models` لاحقة) لفهرس النماذج متعدد المزوّدين؛ تُضيف الأمثلة `/openai/v1/` وتستخدم SDK `openai` - مفتاح API لـ Microsoft Foundry Models
- `AZURE_INFERENCE_CREDENTIAL` يحل محل (الذي تم إيقافه `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - نموذج وصفة Python مستقل للدرس 06 فقط: `key` (الافتراضي) أو `entra` باستخدام بيانات اعتماد Azure CLI. لا تقرأ الأمثلة الأخرى المعتمدة على المفاتيح هذا المفتاح.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` النشر المستخدم في الوصفة المستقلة للدرس 06 و `temperature` أمثلة مع تعطيل الاستدلال
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` النشر المستخدم لكل من تضمينات المستندات والاستعلامات في الدرس 20

### اصطلاحات النماذج (مهم)

- **راجع الإهمال والإيقاف كلًّا على حدة.** تستهدف المراجعة المؤرخة في **2026-12-11** الموعد **2027-06-11**. سجّل المزوّد ومسار الاستضافة والإصدار الدقيق ونوع النشر ومرحلة دورة الحياة والتواريخ. لا يُعد وصف GA أو غياب التاريخ ضمانًا للدعم. راجع [قائمة التحقق من دورة حياة المزوّد](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **المرشح المقترح لترحيل النصوص هو `gpt-6-luna`**, باستخدام Responses API. تاريخ إطلاقه المؤكد كتوافر عام على Azure هو `2026-09-22` وبإضافة السياسة المعتادة لمدة اثني عشر شهرًا، يكون الحد الفاصل للإهمال المستنتج من السياسة هو `2027-09-22`؛ أما الإيقاف المقرر فهو منفصلًا `2028-03-11`يدعم هذا نافذة المراجعة، لا اكتمال المختبر المباشر. لا تستنتج التواريخ من سلاسل الإصدارات وحدها. لا يثبت تاريخ إيقاف الإصدار 1 من التضمينات توفره للاشتراكات الجديدة طوال النافذة. لدى OpenAI المباشر دورة حياة منفصلة.
- **يختلف دعم أخذ العينات حسب النموذج.** تمرينَا الدرسين 04/و06 يستخدمان `gpt-6-luna` عبر Chat Completions مع `reasoning_effort="none"`, `temperature`/`top_p` و `max_completion_tokens`. لا ترسل `max_tokens` ولا تفترض أن نماذج الاستدلال الأخرى تقبل هذه الإعدادات.
- **اجعل حدود المخرجات الصغيرة قابلة للاستخدام.** تعطّل تمارين النصوص البسيطة ذات حدود الرموز الضيقة الاستدلال (`reasoning={"effort": "none"}` في Responses). وفي التمارين التي تتطلب الاستدلال، خصص ميزانية لرموز الاستدلال إلى جانب المخرجات الظاهرة. احتفظ بجميع عناصر الاستجابة عند إرجاع نتائج الدوال.
- **أبقِ الأهداف المحظورة كما هي.** يظل تمرين SFT في الدرس 18 والدرسان 20/و21 الخاصان بتوليد Mistral/وMeta محظورين خلال نافذة المراجعة. دعم الاستدلال أو RFT ليس بديلًا عن SFT؛ كما أن ناشرًا آخر ليس بديلًا مكافئًا لمختبر Mistral/وMeta. يعيد الدرس 20 إنشاء جميع متجهات المستندات/والاستعلامات وفهرس FAISS باستخدام نشر التضمينات نفسه.
- **تستخدم الصور نشرًا وواجهة API منفصلين.** يستخدم مرشح Python للدرس 09/وترحيل TypeScript `gpt-image-2.5-flare` مع Images API v1 وجودة متوسطة ومخرجات PNG/بترميز base64، دون إصدار API مؤرخ أو واجهة `response_format`قديمة. يظل التحقق الدقيق من دورة الحياة والتحقق من الصور المباشرة محظورين؛ ولم يتم التحقق من مسار .NET.
- **إن Foundry Local ليس نقطة نهاية سحابية بديلة مباشرة.** يستخدم تشخيص النصوص المؤكد في CLI 0.14.0 `/v1/chat/completions`، وليس `/openai/v1/responses`. لم يُحسم أفق دعم الإصدار التجريبي. لا تثبت استجابة Phi النصية المخزنة مؤقتًا صلاحية التضمينات أو الصور أو الوكلاء المستضافين أو SFT أو Mistral أو Meta. لا تطبق مطلقًا تواريخ الإيقاف الخاصة بالاستضافة على Azure على الأوزان التي تم تنزيلها.
- **أبقِ التشخيصات المحلية محدودة.** `19-slm/python/foundrylocal-chat.py` يكتشف المنفذ الديناميكي للخادم الحالي ومعرّف نموذج مخزنًا مؤقتًا دون بدء خادم أو تنزيل نماذج. استخدم المضيف الأصلي، لا واجهة الاسترجاع المحلية لـ Codespace أو الحاوية.

### تشغيل أمثلة Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### تشغيل أمثلة TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### تشغيل دفاتر Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### التعامل مع أنواع الدروس المختلفة

- **"دروس «التعلّم»**: التركيز على توثيق README.md والمفاهيم
- **"دروس «البناء»**: تضمين أمثلة برمجية عملية بلغة Python وTypeScript
- يحتوي كل درس على README.md يتضمن النظرية وشرحًا تفصيليًا للكود وروابط لمحتوى الفيديو

## إرشادات تنسيق الكود

### Python

- استخدم `python-dotenv` لإدارة متغيرات البيئة
- استورد مكتبة `openai` للتفاعل مع واجهات API
- استخدم `pylint` للتدقيق (تتضمن بعض الأمثلة `# pylint: disable=all` للتبسيط)
- اتبع اصطلاحات التسمية في PEP 8
- احفظ بيانات اعتماد API في ملف `.env` ولا تضعها مطلقًا في الكود

### TypeScript

- استخدم حزمة `dotenv` لمتغيرات البيئة
- إعداد TypeScript في `tsconfig.json` لكل تطبيق
- استخدم حزمة `openai` لـ Azure OpenAI وMicrosoft Foundry Models (وجّه العميل إلى `/openai/v1/` نقطة النهاية). استدعِ `client.responses.create` لأمثلة النصوص واستدعاء الدوال باستخدام `gpt-6-luna`؛ واستخدم `client.chat.completions.create` للنماذج الخاصة بالمزوّد وعروض الحرارة المُعدّة صراحةً
- استخدم `nodemon` للتطوير مع إعادة التحميل التلقائي
- أنشئ البناء قبل التشغيل: `npm run build` ثم `npm start`

### اصطلاحات عامة

- اجعل أمثلة الكود بسيطة وتعليمية
- أضف تعليقات تشرح المفاهيم الأساسية
- ينبغي أن يكون كود كل درس مستقلًا وقابلًا للتشغيل
- استخدم أسماء متسقة: `aoai-` بادئة لـ Azure OpenAI، `oai-` ولـ OpenAI API، `githubmodels-` ولـ Microsoft Foundry Models (بادئة قديمة محتفظ بها من حقبة GitHub Models)

## إرشادات التوثيق

### تنسيق Markdown

- استخدم روابط Markdown وصفية، مع نص الرابط بين أقواس مربعة وعنوان URL بين أقواس دائرية
- يجب أن تبدأ الروابط النسبية بـ `./` أو `../`
- يجب أن تتضمن جميع الروابط إلى نطاقات Microsoft معرّف تتبّع: `?WT.mc_id=academic-105485-koreyst`
- لا تحتاج الروابط المؤدية إلى دليل `translations/` المُنشأ إلى معرّفات تتبّع؛ لكن يجب أن تظل الملفات المستهدفة موجودة
- لا تستخدم رموز اللغات المحلية الخاصة ببلدان معينة في عناوين URL (تجنّب `/en-us/`)
- تُخزّن الصور في مجلد `./images` بأسماء وصفية
- استخدم الأحرف الإنجليزية والأرقام والشرطات في أسماء الملفات

### دعم الترجمة

- يدعم المستودع أكثر من 40 لغة عبر GitHub Actions الآلية
- تُخزّن الترجمات في دليل `translations/` مجلد
- لا ترسل ترجمات جزئية
- لا تُقبل الترجمات الآلية
- تُخزّن الصور المترجمة في دليل `translated_images/` مجلد

## الاختبار والتحقق

### فحوصات ما قبل الإرسال

يستخدم هذا المستودع GitHub Actions للتحقق. قبل إرسال طلبات السحب:

1. **تحقق من روابط Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **الاختبار اليدوي**:
   - اختبر أمثلة Python: فعّل البيئة الافتراضية وشغّل البرامج النصية
   - اختبر أمثلة TypeScript: `npm install`, `npm run build`, `npm start`
   - تحقق من إعداد متغيرات البيئة بشكل صحيح
   - تحقق من أن مفاتيح API تعمل مع أمثلة الكود

3. **أمثلة الكود**:
   - تأكد من تشغيل كل الأكواد دون أخطاء
   - اختبر باستخدام Azure OpenAI وOpenAI API كلما أمكن
   - تحقق من عمل الأمثلة مع Microsoft Foundry Models حيثما كان ذلك مدعومًا

### الاختبارات الآلية

شغّل اختبارات الأدوات المساعدة المشتركة وفحوصات تراجع العينات العلمية من جذر المستودع:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

تشغّل الفحوصات العلمية كود دفاتر الملاحظات باستخدام مكتبات عددية فعلية واستجابات اصطناعية من
المزوّد. وهي لا تتحقق من توفر النماذج المباشرة أو بيانات الاعتماد أو
سلوك الخدمة. أبقِ فحوصات المزوّدين المباشرة منفصلة ولا تودع أسرارها مطلقًا.
تستخدم اختبارات طلبات النماذج OpenAI SDK الفعلي لـ Python مع وسيط نقل HTTP وهمي؛
وهي تتحقق من تسلسل الطلبات ومعالجة الاستجابات، لا من الاستدلال المستضاف.

## إرشادات طلبات السحب

### قبل الإرسال

1. اختبر تغييرات الكود في Python وTypeScript كلما أمكن
2. شغّل التحقق من Markdown (يُشغّل تلقائيًا عند طلب السحب)
3. تأكد من وجود معرّفات التتبّع في جميع عناوين URL الخاصة بـ Microsoft
4. تحقق من صلاحية الروابط النسبية
5. تحقق من الإشارة إلى الصور بشكل صحيح

### تنسيق عنوان طلب السحب

- استخدم عناوين وصفية: `[Lesson 06] Fix Python example typo` أو `Update README for lesson 08`
- أشر إلى أرقام المشكلات عند الاقتضاء: `Fixes #123`

### وصف طلب السحب

- اشرح ما الذي تغيّر ولماذا
- أضف روابط إلى المشكلات ذات الصلة
- عند إجراء تغييرات على الكود، حدّد الأمثلة التي اختُبرت
- في طلبات سحب الترجمة، أدرج جميع الملفات لإكمال الترجمة

### متطلبات المساهمة

- وقّع على اتفاقية Microsoft CLA (تلقائي عند أول طلب سحب)
- انسخ المستودع إلى حسابك قبل إجراء التغييرات
- طلب سحب واحد لكل تغيير منطقي (لا تجمع إصلاحات غير مترابطة)
- اجعل طلبات السحب مركّزة وصغيرة قدر الإمكان

## سير العمل الشائعة

### إضافة مثال برمجي جديد

1. انتقل إلى دليل الدرس المناسب
2. أنشئ المثال في `python/` أو `typescript/` الدليل الفرعي
3. اتبع اصطلاح التسمية: `{provider}-{example-name}.{py|ts|js}`
4. اختبر باستخدام بيانات اعتماد API فعلية
5. وثّق أي متغيرات بيئة جديدة في ملف README الخاص بالدرس

### تحديث التوثيق

1. عدّل README.md في دليل الدرس
2. اتبع إرشادات Markdown (معرّفات التتبّع والروابط النسبية)
3. تتولى GitHub Actions تحديث الترجمات (لا تعدّلها يدويًا)
4. تحقق من صلاحية جميع الروابط

### العمل مع Dev Containers

1. يتضمن المستودع `.devcontainer/devcontainer.json`
2. يثبّت برنامج ما بعد الإنشاء تبعيات Python تلقائيًا
3. إضافتا Python وJupyter معدّتان مسبقًا
4. تعتمد البيئة على `mcr.microsoft.com/devcontainers/universal:2.13`، مع تحديد Python 3.14.11 بواسطة ميزة Python

## النشر وإتاحة المحتوى

هذا مستودع تعليمي - لا توجد عملية نشر. يستفيد من المنهج:

1. **مستودع GitHub**: الوصول المباشر إلى الكود والتوثيق
2. **GitHub Codespaces**: بيئة تطوير فورية بإعداد مسبق
3. **Microsoft Learn**: قد يُعاد نشر المحتوى على منصة التعلّم الرسمية
4. **docsify**: موقع توثيق مُنشأ باستخدام Markdown (اطّلع على `docsifytopdf.js` و `package.json`)

### إنشاء موقع للتوثيق

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## استكشاف الأخطاء وإصلاحها

### المشكلات الشائعة

**أخطاء استيراد Python**:
- تأكد من تفعيل البيئة الافتراضية
- شغّل `pip install -r requirements.txt`
- تحقق من أن إصدار Python هو 3.12 أو أحدث (يُوصى بالإصدار 3.14.11)

**أخطاء إنشاء TypeScript**:
- شغّل `npm install` في دليل التطبيق المحدد
- تحقق من توافق إصدار Node.js
- امسح `node_modules` وأعِد التثبيت عند الحاجة

**أخطاء مصادقة API**:
- تحقق من أن ملف `.env` موجود ويحتوي على القيم الصحيحة
- تحقق من صلاحية مفاتيح API وعدم انتهاء صلاحيتها
- تأكد من صحة عناوين URL لنقاط النهاية في منطقتك

**متغيرات البيئة المفقودة**:
- انسخ `.env.copy` إلى `.env`
- أدخِل جميع القيم المطلوبة للدرس الذي تعمل عليه
- أعِد تشغيل تطبيقك بعد التحديث `.env`

## موارد إضافية

- [دليل إعداد الدورة التدريبية](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [إرشادات المساهمة](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [مدونة قواعد السلوك](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [سياسة الأمان](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [مجموعة من أمثلة التعليمات البرمجية المتقدمة](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## ملاحظات خاصة بالمشروع

- هذا **مستودع تعليمي** يركز على التعلّم، وليس على كتابة تعليمات برمجية للإنتاج
- الأمثلة بسيطة عمدًا وتركز على تعليم المفاهيم
- توازن جودة التعليمات البرمجية مع الوضوح التعليمي
- كل درس مستقل بذاته ويمكن إكماله على حدة
- يدعم المستودع موفري API متعددين: Azure OpenAI وOpenAI وMicrosoft Foundry Models، وموفري الخدمات دون اتصال مثل Foundry Local وOllama
- المحتوى متعدد اللغات مع إجراءات عمل آلية للترجمة
- مجتمع نشط على Discord للأسئلة والدعم

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->