# سجل التغييرات

يُوثّق هذا الملف جميع التغييرات الملحوظة في منهج الذكاء الاصطناعي التوليدي للمبتدئين.

يستند التنسيق إلى [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). وبما أن هذا
منهج تعليمي وليس حزمة برمجية ذات إصدارات، تُجمّع الإدخالات حسب التاريخ.

## [2026-12-04] — تحديث تطوير الوكلاء في الدرس 17

### التغييرات

- اعتماد Microsoft Agent Framework إطار العمل الأساسي في الدرس 17، ليحل محل
  دروس البرامج التعليمية القديمة الخاصة بالمنفذين ومشروعات الأبحاث، مع تناول Foundry Models ودورات حياة الوكلاء المُدارة
  وأذونات الأدوات وإمكانية المراقبة وسير عمل شركة ناشئة تعليمية.
- إضافة عينات مثبتة لـ Python 3.11+ ومكافئ لها في .NET باستخدام Entra ID وأدوات ذات أنواع محددة
  وجلسات مستمرة؛ وتحديث إرشادات الإعداد المشتركة والنصوص البديلة للصور.
- الإشارة إلى الترجمات المُنشأة والبيانات الوصفية للصور لإعادة إنشائها ضمن سير العمل؛
  وتظل الملفات المترجمة دون تغيير.

## [2026-11-03] — الانتقال من Azure AI Inference SDK المتوقف

### التغييرات

- أُوقف إصدار `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) التجريبي من SDK في
  [2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  أصبحت عينات Microsoft Foundry Models في الدروس 04 و06 و07 و08 و11 و21 (`githubmodels-*` و
  `js-githubmodels`) تستخدم الآن الإصدار المستقر من `openai` SDK مع نقطة نهاية Foundry `/openai/v1/` :
  `client.responses.create()` لعروض `gpt-5-mini`، و `client.chat.completions.create()` لنماذج Llama في
  Llama `temperature` وعروض الدرس 21. وتستخدم عينة استدعاء الأدوات في الدرس 11 بلغة JS الآن
  واجهة Responses API `function_call` / `function_call_output` لعناصرها.
- `AZURE_INFERENCE_ENDPOINT` أصبح الآن عنوان URL الأساسي لمورد Foundry
  (`https://<resource-name>.services.ai.azure.com`، دون `/models` لاحقة)؛ وتضيف العينات `/openai/v1/`.
- إزالة `azure-ai-inference` من `requirements.txt`, `pyproject.toml`والحاوية التطويرية
  للبيئة، و `@azure-rest/ai-inference` / `@azure/core-auth` من الملفات الجذرية وملفات
  `js-githubmodels` `package.json` رفع الحد الأدنى لإصدار Python إلى `openai` واجهة Responses API `>=1.66.0` (5.0).

## [2026-07-16] — التحقق من المحتوى وأصول صور الدرس 09

### التغييرات

- **الدرس 10 (تطبيقات الذكاء الاصطناعي منخفضة التعليمات البرمجية):** تحديث رابطين متوقفين إلى `docs.microsoft.com/powerapps/...` Dataverse
  بالروابط الحالية `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (المتحقق من صلاحيتها).
- **الدرس 17 (وكلاء الذكاء الاصطناعي):** تحديث مثال نموذج قديم (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) واسم نشر مؤقت في عينة Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **الجذر `README.md`:** إضافة معرّف التتبع المفقود `?WT.mc_id=academic-105485-koreyst` إلى رابط
  *Microsoft for Startups* .
- **أصول صور الدرس 09** أُعيد إنشاؤها باستخدام `gpt-image` النموذج: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`، كما
  `images/startup.png` (أُنتجت صورة قبل المثال التحريري/وبعده عبر
  `client.images.edit` استدعاء فعلي باستخدام قناع مُنشأ).

### التحقق

- مراجعة ملفات README للدروس 01 و03 و05 و12 و14 و16 — وجميعها محدثة وتستخدم (تسمية وروابط Microsoft Foundry الصحيحة
  على نحو صحيح)؛ ولم تكن هناك حاجة إلى تغييرات.
- إجراء تحقق كامل من Markdown على جميع ملفات Markdown البالغ عددها 41 داخل المستودع (باستثناء الترجمات) بحثًا عن
  مسارات الوثائق المتوقفة، `/en-us/` ومحليات Microsoft وأسماء المنتجات/والنماذج القديمة ومعرّفات التتبع المفقودة
  والروابط النسبية المعطلة/والصور. وكانت الفجوة الوحيدة القابلة للمعالجة هي *معرّف تتبع Microsoft for Startups* ؛ أما جميع التنبيهات الأخرى فثبت أنها إيجابيات كاذبة
  قابلة للمعالجة؛ وتبين أن جميع التنبيهات الأخرى إيجابيات كاذبة (مثل روابط الترجمات المُنشأة تلقائيًا،
  والعناصر النائبة المعلّق عليها، وعناوين URL البنيوية `/en/` الخاصة بجهات خارجية).

## [2026-07-15] — الدرس 09 (تطبيقات الصور) إعادة كتابة لنماذج GPT Image

### التغييرات

- **إعادة كتابة الدرس 09 «إنشاء تطبيقات توليد الصور»"** استنادًا إلى عائلة النماذج الحالية **`gpt-image`**
  لعائلة النماذج (الافتراضي **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` والمتاح عمومًا أيضًا)، مع استبدال
  محتوى DALL·E 2 و3 القديم. وتشمل التصحيحات الأساسية:/محتوى DALL·E 2 و3 القديم. وتشمل التصحيحات الأساسية:
  - `gpt-image` تعيد النماذج الصورة بصيغة **base64 (`b64_json`)**, لا كرابط URL. تحديث جميع العينات لاستخدام
    `base64.b64decode(...)` بدلًا من تنزيل `url` باستخدام `requests`.
  - رفع إصدار واجهة الصور API إلى `2025-04-01-preview`.
  - استبدال قسم «درجة الحرارة» المختلق (لا تقبل نماذج الصور `temperature`) وقسم محتوى
    الصور الخاص بـ DALL·E-2 فقط **وتغييرات** بقسم **تحرير الصور** (باستخدام قناع/والملء التوليدي) .
  - تحديث `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`، وكلا
    دفتري الواجبات (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)، ودفتر .NET `.dib` .

### الإزالة

- حذف `python/aoai-app-variation.py` و `python/oai-app-variation.py` العينات
  (`images.create_variation` يقتصر على DALL·E-2 وغير مدعوم بواسطة `gpt-image`).
- حذف 4 أصول صور يتيمة مرتبطة بقسم مقارنة درجات الحرارة الذي أُزيل
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- إزالة التبعية غير الضرورية `requests` من عينات Python الخاصة بالدرس وملف المتطلبات.

### التحقق

- إجراء اختبار `aoai-app.py` من البداية إلى النهاية باستخدام نموذج منشور، والتأكد من أن تدفق فك ترميز base64 `gpt-image-1.5` يُنتج صورة PNG
  وفك الترميز/وحفظها يُنتج صورة PNG. والتأكد من صلاحية دفاتر الملاحظات بصيغة JSON.

## [2026-07-14] — تحديث النموذج الافتراضي وإرشادات نماذج الاستدلال

### التغييرات

- **نموذج المحادثة الافتراضي `gpt-4o-mini` → `gpt-5-mini`** في جميع العينات القابلة للتشغيل ضمن المنهج،
  والوثائق والإعدادات. وجاء هذا التغيير استجابةً لحالة دورة حياة النماذج: في Microsoft Foundry،
  `gpt-4o-mini` (يتوقف في 2026-10-01) وعائلة `gpt-4.1` بأكملها (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`تتوقف في 2026-10-14) قيد **الإيقاف التدريجي**, في حين أن **عائلة GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) متاحة عمومًا** (ويتوقف في 2027-02-06). جرى تحديث ما يلي:
  - `.env.copy`, `00-course-setup/03-providers.md` (النشر الموصى به وأوامر `az cognitiveservices`
    النشر)، وملفات README للدروس 04 و06 و07 و15.
  - عينات Python في الدرس 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) وبرامج الدرس 08 النصية.
  - عينات TypeScript / وعينات JavaScript في الدروس 06 و07 و11، ودفاتر `.dib` .NET الخاصة
    بالدرسين 06 و07.
  - دفاتر الواجبات في الدروس 04 و06 و07 و11 (وخلايا التعليمات البرمجية)بالإضافة إلى `shared/python/api_utils.py`
    أمثلة سلاسل التوثيق.
- **إرشادات معلمات نماذج الاستدلال (الجديد).** `gpt-5-mini` هو نموذج *استدلال* : فهو لا **يدعم**
  ؛ ويستخدم `temperature`/`top_p`، ويستخدم `max_completion_tokens` (إكمالات المحادثة) /
  `max_output_tokens` (واجهة Responses API) بدلًا من `max_tokens`. وبناءً على ذلك:
  - إزالة `temperature`/`top_p`/`max_tokens` من العينات التي تستخدم الآن افتراضيًا `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`، وملف README الخاص باسترجاع المعلومات المعزز في الدرس 15).
  - إضافة **"لا تستخدم نماذج الاستدلال `temperature`"** ملاحظة إلى الدرس 06، توضح أن
    تُوجَّه نماذج الاستدلال باستخدام **هندسة المطالبات وعناصر التحكم في الاستدلال** بدلًا من
    مقابض أخذ العينات، مع أن `temperature`/`top_p` تظل صالحة للنماذج غير الاستدلالية
    (مثل GPT-4.x وMistral وLlama وPhi والنماذج المفتوحة).
- **`gpt-5-mini` لا يُستخدم في البرنامج التعليمي للضبط الدقيق (الدرس 18).** يدعم GPT-5 الضبط الدقيق بالتعزيز فقط
  الضبط الدقيق بالتعزيز (RFT)؛ ويحتفظ شرح الضبط الدقيق الخاضع للإشراف في الدرس 18 (الضبط الدقيق الخاضع للإشراف) بـ
  `gpt-4.1-mini`، الذي يدعم الضبط الدقيق الخاضع للإشراف/والمواءمة المباشرة للتفضيلات.
- **تستخدم عروض درجة الحرارة نموذج Llama.** للاستمرار في تعليم `temperature` (نماذج الاستدلال
  التي ترفض)، يُستخدم نموذج `Llama-3.3-70B-Instruct` عبر نقطة نهاية Foundry Models. وإضافة متغير جديد
  `AZURE_INFERENCE_CHAT_MODEL` إلى `.env.copy`دفاتر الدرس 04/06 `githubmodels` و
  العينة `06` `js-githubmodels` تقرأه (مع الرجوع إلى `Llama-3.3-70B-Instruct`) والإبقاء على عروضها
  `temperature`/`top_p`/`max_tokens` .
- **عينات JS / تحديث عينات .NET لتستخدم GPT-5.** إزالة `temperature`/`top_p`/`max_tokens` من عينات GPT-5
  عينات (`06` `recipe-app` TypeScript، `06` `.dib` .NET — ما يرفع أيضًا `MaxOutputTokenCount`
  حتى لا يُقتطع ناتج الاستدلال). أما عينة `06` `js-githubmodels` فتستخدم الآن Llama للإبقاء على عرض
  درجة الحرارة. وتشير `.dib` الملاحظات إلى أن `Azure.AI.Inference` مع نموذج Llama هو السبيل إلى
  عرض `Temperature` في .NET.
- الإبقاء على `gpt-4o-mini` / `gpt-5-mini` حيثما تظل دقيقة: `tiktoken` مراجع ترميز الرموز
  وقوائم توفر النماذج في الكتالوج، ونماذج الكلام في الدرس 02 (`gpt-4o-transcribe`).
- يحتفظ نموذجا (Mistral) و21 (Meta) بعينات `temperature`/`max_tokens` لأنها تستهدف نماذج
  Mistral/وLlama التي تدعم تلك المعلمات.

## [2026-07-06] — تحديث شامل لمحتوى المنهج

تحديث شامل لضمان دقة المنهج في عام 2026: واجهات API حديثة، وأسماء المنتجات والنماذج الحالية،
وإرشادات محدثة لموفري الخدمات، وأدوات جديدة لتحسين تجربة المطورين.

### الإضافات

- **Microsoft Agent Framework** قسم في الدرس `17-ai-agents` يتناول وكلاء المحادثة الفرديين،
  والأدوات/واستدعاء الدوال وAzure OpenAI (وMicrosoft Foundry) والتنسيق لسير عمل متعدد الوكلاء
  وتنسيق سير العمل (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** موثّق كمزوّد يعمل دون اتصال / على الجهاز (إلى جانب Ollama) في
  `00-course-setup/03-providers.md` والدرس `19-slm`.
- **سير عمل التكامل المستمر**:
  - `.github/workflows/code-quality.yml` — فرض استخدام Ruff وBlack (على الوحدة التي تتم صيانتها `shared/`
    وتطبيقهما استشاريًا على بقية المنهج)، وفحص ESLint استشاري، ومهمة pytest.
  - `.github/workflows/security.yml` — تحليل CodeQL (Python وJavaScript/وTypeScript) مع
    مراجعة التبعيات على طلبات السحب.
- **مجموعة الاختبارات** تحت `tests/` — 41 اختبارًا باستخدام pytest تغطي وحدة الأدوات المساعدة المشتركة.
- **مهارة الترحيل من Azure OpenAI إلى Responses API** تحت
  `.github/skills/azure-openai-to-responses/` استُخدمت لتوجيه عملية ترحيل واجهة API.

### التغييرات

- **واجهة Chat Completions API ← واجهة Responses API** في جميع عينات المحادثة بلغتي Python وTypeScript
  (`client.responses.create(...)` → `response.output_text`)، بما فيها الدروس 04 و06 و07 و11،
  و15 و18، بالإضافة إلى ملفات README الخاصة بها.
- **GitHub Models → Microsoft Foundry Models** في النصوص والروابط والعينات. ستتوقف GitHub Models
  في نهاية يوليو 2026؛ وتشير العينات الآن إلى كتالوج نماذج Microsoft Foundry وتستخدم
  الـ `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` متغيرات البيئة.
- **`.env.copy`, `AGENTS.md`، ووثائق المزوّد** عُدّلت لتعكس أن Azure OpenAI أصبحت الآن جزءًا من Microsoft Foundry، وأن إصدار API الافتراضي ارتفع إلى
  من Microsoft Foundry، وأن إصدار API الافتراضي ارتفع إلى `2024-10-21`.
- **عينات TypeScript** (الدروس 06 و07 و08 و11) انتقلت بعيدًا عن حزمة SDK التجريبية المتقادمة `@azure/openai`
  إلى الحزمة `openai` ؛ وتستخدم تطبيقات الدردشة واجهة Responses API، بينما يستخدم تطبيق البحث عميل (تستخدم تطبيقات الدردشة واجهة Responses API؛ ويستخدم تطبيق البحث
  التضمينات).
- **.دفاتر .NET** (`dotnet/*.dib`) وحّدت استخدام `Azure.AI.OpenAI` **2.1.0**: الدرسين 06 و07
  يستخدمان `ChatClient` واجهة API، ويستخدم الدرس 08 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)، بينما
  يستخدم الدرس 09 `ImageClient` (`GenerateImage`) مع `gpt-image-1`، مستبدلًا
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` الواجهة القديمة من `1.0.0-beta.9`.
- **تحديث أسماء المنتجات**: "Azure AI Studio» / «Azure AI Foundry» → **Microsoft Foundry**
  (الدروس 14 و16 و17) و«Bing» → **Microsoft Copilot** (الدرس 12)، حيث كانت تلك الأسماء تشير إلى
  المنتجات الحالية.
- **بيئة التطوير DevContainer** (`.devcontainer/`) تتضمن الآن Pylance وBlack وRuff وESLint وPrettier وCopilot
  والإضافات، وتفعّل التنسيق عند الحفظ، وتثبّت `ruff`, `black`, `mypy`، و `pytest` بحيث يمكن إعادة تنفيذ
  فحوصات CI محليًا.
- **إنشاء الصور** (الدرس 09) يوصي بـ `gpt-image-1` لـ Azure (أزال كتالوج Azure
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** عُدّلت لتعكس الأعمال المكتملة (ترحيل API وCI و
  بيئة التطوير DevContainer والاختبارات) والحقائق الحالية (تُنتَج الترجمات تلقائيًا بواسطة
  Azure Co-op Translator؛ وقد حلت Responses API محل Assistants API).

### إصلاحات

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` تُرجع الآن
  سلسلة فارغة عند إدخال نص لا يحتوي إلا على مسافات بيضاء بدلًا من إظهار خطأ «أقصر من اللازم» (بما يتوافق مع حالة
  `None` حالة). وقد اكتُشفت هذه المشكلة وعولجت في مجموعة الاختبارات الجديدة.
- **عينات الصور في الدرس 09** — صُححت فيها أخطاء فعلية: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ومتغيرًا حجب `openai` الوحدة النمطية.
- **دفتر RAG في الدرس 15** — أُصلح إعداد العميل، واستُبدلت الحزمة المحذوفة `DataFrame.append`
  بـ `pd.concat`، وحُدّث استخدام SDK القديم.
- المتقادمة / أسماء النماذج المتوقفة (`gpt-3.5-turbo`, `gpt-35-turbo`) استُبدلت بـ `gpt-4o-mini`
  في العينات النشطة؛ وأُبقيت مخرجات الضبط الدقيق التاريخية في الدرس 18 مع إضافة توضيحات إليها
  بدلًا من إعادة كتابتها.

### المتقادمة / ملاحظات

- **عينات نماذج Microsoft Foundry** التي تستخدم `azure-ai-inference` / `@azure-rest/ai-inference`
  حزمة SDK (`client.complete()`) فإن `githubmodels-*` و `js-githubmodels` العينات والدروس 19 و20 و
  والدرس 21 — تظل تستخدم Model Inference API، والتي لا **تدعم** Responses API. وقد
  أُبقيت عمدًا على حزمة SDK تلك.
- `AzureOpenAI()` يُحتفَظ به عمدًا حيثما ظل مناسبًا (التضمينات وإنشاء الصور),
  لأن مسارات العمل هذه ليست جزءًا من ترحيل Responses API.
- `text-embedding-ada-002` يُحتفَظ بالمراجع عندما يعتمد فهرس تضمينات مُسبق الحساب عليها.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->