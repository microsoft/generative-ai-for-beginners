# سجل التغييرات

تُوثَّق في هذا الملف جميع التغييرات المهمة على منهج الذكاء الاصطناعي التوليدي للمبتدئين.

يستند التنسيق إلى [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). ولأن هذا
منهج تعليمي وليس حزمة برمجية ذات إصدارات، تُجمَّع الإدخالات حسب التاريخ.

## [2026-12-04] — تحديث تطوير الوكلاء في الدرس 17

### تغييرات

- اعتماد Microsoft Agent Framework إطار العمل الأساسي للدرس 17، واستبدال
  البرامج التعليمية القديمة الخاصة بـ executor ومشروع الأبحاث ببرنامج Foundry Models، ودورات حياة الوكلاء المُدارة،
  وأذونات الأدوات وقابلية الملاحظة وسير عمل شركة ناشئة تعليمية.
- إضافة أمثلة مثبتة لـ Python 3.11+ وما يعادلها في .NET باستخدام Entra ID وأدوات محددة الأنواع
  والجلسات المحفوظة؛ وتحديث إرشادات الإعداد المشتركة والنصوص البديلة للصور.
- الإشارة إلى الترجمات المُنشأة وبيانات الصور الوصفية لإعادة إنشائها ضمن سير العمل؛
  مع إبقاء الملفات المترجمة دون تغيير.

## [2026-11-03] — الترحيل بعيدًا عن Azure AI Inference SDK المتقاعد

### تغييرات

- حزمة beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK تقاعدت
  [في 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  تستخدم الآن أمثلة Microsoft Foundry Models في الدروس 04 و06 و07 و08 و11 و21 (`githubmodels-*` و
  `js-githubmodels`) SDK المستقر `openai` مع نقطة نهاية Foundry `/openai/v1/` :
  `client.responses.create()` في `gpt-5-mini`، و `client.chat.completions.create()` في
  عروض Llama التوضيحية `temperature` وعروض نماذج Llama في الدرس 21. وتستخدم الآن عينة استدعاء الأدوات بـ JS في الدرس 11
  عناصر `function_call` / `function_call_output` Responses API.
- `AZURE_INFERENCE_ENDPOINT` أصبح الآن عنوان URL الأساسي لمورد Foundry
  (`https://<resource-name>.services.ai.azure.com`، دون `/models` لاحقة)؛ وتُضيف العينات `/openai/v1/`.
- إزالة `azure-ai-inference` من `requirements.txt`, `pyproject.toml`، ومن حاوية التطوير
  والبيئة، و `@azure-rest/ai-inference` / `@azure/core-auth` من ملفات الجذر و
  `js-githubmodels` `package.json` الملفات. ورفع الحد الأدنى لإصدار Python `openai` إلى `>=1.66.0` (Responses API).

## [2026-07-16] — التحقق من المحتوى + أصول الصور للدرس 09

### تغييرات

- **الدرس 10 (تطبيقات الذكاء الاصطناعي منخفضة التعليمات البرمجية):** تحديث رابطين متقاعدين لـ `docs.microsoft.com/powerapps/...` Dataverse
  إلى الرابطين الحاليين `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (اللذين تم التحقق من صلاحيتهما).
- **الدرس 17 (وكلاء الذكاء الاصطناعي):** تحديث مثال قديم لأحد النماذج (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) واسم نشر مؤقت في عينة Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **الجذر `README.md`:** إضافة معرّف التتبع المفقود `?WT.mc_id=academic-105485-koreyst` إلى رابط
  *Microsoft for Startups* .
- **أصول الصور للدرس 09** إعادة إنشائها باستخدام `gpt-image` النموذج: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`، و
  `images/startup.png` (مثال التحرير، قبل/وبعد، أُنتج عبر
  `client.images.edit` استدعاء حقيقي باستخدام قناع مُنشأ).

### تم التحقق

- مراجعة ملفات README للدروس 01 و03 و05 و12 و14 و16 — جميعها محدثة (بتسمية Microsoft Foundry الصحيحة
  والروابط الصحيحة)؛ لم تكن هناك حاجة إلى تغييرات.
- إجراء تحقق كامل من Markdown على جميع ملفات Markdown الـ41 الموجودة في المستودع (باستثناء الترجمات) للبحث عن
  مسارات التوثيق المتقادمة، `/en-us/` ومناطق Microsoft المحلية، وأسماء المنتجات/والنماذج القديمة، ومعرّفات التتبع المفقودة
  والروابط النسبية المعطوبة/والصور. وكانت الفجوة الوحيدة *في معرّف تتبع Microsoft for Startups* قابلة للمعالجة؛ أما جميع التنبيهات الأخرى فتأكد أنها إيجابيات كاذبة
  — قابلة للمعالجة؛ أما جميع التنبيهات الأخرى فتأكد أنها إيجابيات كاذبة (مثل روابط الترجمات المنشأة تلقائيًا،
  والعناصر النائبة المُعلّق عليها، وعناوين URL البنيوية `/en/` الخاصة بجهات خارجية).

## [2026-07-15] — الدرس 09 (تطبيقات الصور) إعادة كتابة لنماذج GPT Image

### تغييرات

- **إعادة كتابة الدرس 09 «إنشاء تطبيقات توليد الصور»"** باستخدام **`gpt-image`**
  عائلة النماذج الحالية (الافتراضية **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` والمتاحة عمومًا أيضًا)، مع استبدال
  محتوى DALL·E 2/و3 القديم. وأهم التصحيحات:
  - `gpt-image` تعيد النماذج الصورة بصيغة **base64 (`b64_json`)**, بدلًا من تنزيل
    `base64.b64decode(...)` باستخدام `url` مع `requests`.
  - رفع إصدار واجهة برمجة الصور إلى `2025-04-01-preview`.
  - استبدال القسم المختلق عن «temperature» (نماذج الصور لا تقبل `temperature`) ومحتوى
    الصور الخاص بـ DALL·E-2 فقط **والتنويعات** بقِسم عن **تحرير الصور** (والقناع/والإكمال داخل الصورة) .
  - تحديث `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`، وكلا
    دفتري التمارين (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)و `.dib` دفتر .NET.

### إزالة

- حذف `python/aoai-app-variation.py` و `python/oai-app-variation.py` العينات
  (`images.create_variation` خاص بـ DALL·E-2 فقط وغير مدعوم من `gpt-image`).
- حذف 4 أصول صور يتيمة مرتبطة بقسم مقارنة درجات الحرارة الذي أُزيل
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- إزالة `requests` الاعتمادية غير الضرورية من عينات Python الخاصة بالدرس وملف requirements.

### تم التحقق

- تشغيل `aoai-app.py` من البداية إلى النهاية باستخدام نموذج منشور، والتأكد من أن تدفق `gpt-image-1.5` فك الترميز
  والحفظ/ينتج ملف PNG. كما تم التأكد من صلاحية دفاتر الملاحظات بصيغة JSON.

## [2026-07-14] — تحديث النموذج الافتراضي + إرشادات نماذج الاستدلال

### تغييرات

- **نموذج المحادثة الافتراضي `gpt-4o-mini` → `gpt-5-mini`** في العينات القابلة للتشغيل ضمن المنهج،
  والوثائق والإعدادات. وجاء ذلك استجابةً لحالة دورة حياة النماذج: ففي Microsoft Foundry،
  `gpt-4o-mini` (سيتقاعد في 2026-10-01) والعائلة بأكملها `gpt-4.1` من النماذج (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`ستتقاعد في 2026-10-14) قيد **الإيقاف**, في حين أن **عائلة GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) متاحة عمومًا** (وسيتقاعد في 2027-02-06). تم تحديث:
  - `.env.copy`, `00-course-setup/03-providers.md` (النموذج الموصى به للنشر وأوامر `az cognitiveservices`
    النشر)وملفات README للدروس 04 و06 و07 و15.
  - عينات Python في الدرس 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) والبرامج النصية في الدرس 08.
  - TypeScript / عينات JavaScript في الدروس 06 و07 و11، و `.dib` دفاتر .NET الخاصة بـ
    الدروس 06 و07.
  - دفاتر التمارين في الدروس 04 و06 و07 و11 (وخلايا التعليمات البرمجية)بالإضافة إلى `shared/python/api_utils.py`
    أمثلة docstring.
- **إرشادات معاملات نماذج الاستدلال (الجديد).** `gpt-5-mini` هو نموذج *استدلال* ولا **يدعم**
  ، ويستخدم `temperature`/`top_p`، و `max_completion_tokens` (إكمالات المحادثة) /
  `max_output_tokens` (Responses API) بدلًا من `max_tokens`. وبناءً على ذلك:
  - إزالة `temperature`/`top_p`/`max_tokens` من العينات التي تستخدم الآن افتراضيًا `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`، ومن ملف README الخاص بـ RAG في الدرس 15).
  - إضافة **"لا تستخدم نماذج الاستدلال `temperature`"** ملاحظة إلى الدرس 06، توضح أن
    تُوجَّه نماذج الاستدلال باستخدام **هندسة الموجّهات + عناصر التحكم في الاستدلال** بدلًا من
    مقابض أخذ العينات، مع أن `temperature`/`top_p` تظل صالحة للنماذج غير الاستدلالية
    (GPT-4.x وMistral وLlama وPhi والنماذج المفتوحة).
- **`gpt-5-mini` لا يُستخدم في البرنامج التعليمي للضبط الدقيق (الدرس 18).** يدعم GPT-5 الضبط الدقيق بالتعزيز
  RFT (فقط؛)أما شرح الضبط الدقيق الخاضع للإشراف في الدرس 18 (SFT) فيحتفظ بـ
  `gpt-4.1-mini`، التي تدعم SFT/وDPO.
- **تستخدم عروض temperature نموذج Llama.** للحفاظ على تعليم `temperature` (ما ترفضه نماذج الاستدلال
  ،)يُستخدم نموذج `Llama-3.3-70B-Instruct` عبر نقطة نهاية Foundry Models. أُضيف متغير جديد
  `AZURE_INFERENCE_CHAT_MODEL` إلى `.env.copy`؛ وقرأته دفاتر الدرس 04/06 `githubmodels` وعينة
  الـ `06` `js-githubmodels` مع الرجوع إلى (إذا لم يتوفر `Llama-3.3-70B-Instruct`) والاحتفاظ بعروضها
  `temperature`/`top_p`/`max_tokens` .
- **عينات JS / و.NET محدّثة لاستخدام GPT-5.** إزالة `temperature`/`top_p`/`max_tokens` من عينات GPT-5
  في عينات (`06` `recipe-app` TypeScript و `06` `.dib` و.NET، وهو ما يرفع أيضًا `MaxOutputTokenCount`
  كي لا يُقتطع ناتج الاستدلال). وتستخدم عينة `06` `js-githubmodels` الآن Llama للحفاظ على عرض
  temperature. وتوضح `.dib` الملاحظات أن `Azure.AI.Inference` + نموذج Llama هما الطريقة لـ
  عرض `Temperature` في .NET.
- الإبقاء على `gpt-4o-mini` / `gpt-5-mini` حيثما ظلت دقيقة: `tiktoken` ترميز الرموز
  والمتاحة في كتالوج النماذج، ونماذج الكلام في الدرس 02 (`gpt-4o-transcribe`).
- عينات الدرس 20 الخاصة بـ (Mistral) والدرس 21 الخاصة بـ (Meta) تحتفظ بـ `temperature`/`max_tokens` لأنها تستهدف
  نماذج Mistral/وLlama التي تدعم تلك المعاملات.

## [2026-07-06] — تحديث شامل لتحديث المحتوى

تحديث شامل للحفاظ على دقة المنهج لعام 2026: واجهات برمجة تطبيقات حديثة، وأسماء منتجات وأسماء
نماذج حالية، وإرشادات محدّثة لموفري الخدمات، وأدوات جديدة لتحسين تجربة المطورين.

### أُضيف

- **قسم Microsoft Agent Framework** في الدرس `17-ai-agents` يتناول وكلاء المحادثة الفرديين،
  والأدوات،/واستدعاء الدوال، وAzure OpenAI (وMicrosoft Foundry) وإدارة تنسيق سير عمل الوكلاء المتعددين.
  تنسيق سير عمل (`SequentialBuilder` / `ConcurrentBuilder`).
- **وُثّق Foundry Local** كموفّر يعمل دون اتصال / على الجهاز (إلى جانب Ollama) في
  `00-course-setup/03-providers.md` والدرس `19-slm`.
- **سير عمل التكامل المستمر**:
  - `.github/workflows/code-quality.yml` — فُرض استخدام Ruff + Black (على `shared/`
    الوحدة التي تتم صيانتها، وتقديم توصيات لبقية المنهج)، مع تشغيل ESLint استشاري واختبار pytest.
  - `.github/workflows/security.yml` — تحليل CodeQL (لـ Python وJavaScript/وTypeScript) و
    مراجعة الاعتماديات عند فتح طلبات السحب.
- **مجموعة الاختبارات** ضمن `tests/` — 41 اختبارًا باستخدام pytest تغطي وحدة الأدوات المساعدة المشتركة.
- **مهارة الترحيل من Azure OpenAI → Responses API** ضمن
  `.github/skills/azure-openai-to-responses/` استُخدمت لتوجيه عملية ترحيل واجهة برمجة التطبيقات.

### تغييرات

- **واجهة Completions API → Responses API** في جميع عينات المحادثة بـ Python وTypeScript
  (`client.responses.create(...)` → `response.output_text`)، بما فيها الدروس 04 و06 و07 و11،
  و15 و18، بالإضافة إلى ملفات README الخاصة بها.
- **GitHub Models → Microsoft Foundry Models** في النصوص والروابط والأمثلة. GitHub Models
  ستنتهي صلاحية GitHub Models في نهاية يوليو 2026؛ وتشير الأمثلة الآن إلى كتالوج نماذج Microsoft Foundry وتستخدم
  الـ `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` متغيرات البيئة.
- **`.env.copy`, `AGENTS.md`، ووثائق الموفّرين** حُدّثت لتعكس أن Azure OpenAI أصبح الآن جزءًا
  من Microsoft Foundry، ورُفع إصدار API الافتراضي إلى `2024-10-21`.
- **أمثلة TypeScript** (الدروس 06 و07 و08 و11) رُحّلت بعيدًا عن `@azure/openai`
  حزمة SDK التجريبية المهملة إلى الحزمة `openai` الجديدة (تستخدم تطبيقات الدردشة Responses API؛ ويستخدم تطبيق البحث
  عميل التضمينات).
- **..NET دفاتر** (`dotnet/*.dib`) وُحّدت معاييرها على `Azure.AI.OpenAI` **2.1.0**: الدرسين 06 و07
  يستخدمان `ChatClient` API، ويستخدم الدرس 08 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)، بينما
  يستخدم الدرس 09 `ImageClient` (`GenerateImage`) مع `gpt-image-1`، مستبدلًا
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` بـ `1.0.0-beta.9`.
- **تحديث أسماء المنتجات**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (الدروس 14 و16 و17) و«Bing» → **Microsoft Copilot** (الدرس 12)، حيث كانت تلك الأسماء تشير إلى
  المنتجات الحالية.
- **بيئة التطوير داخل الحاوية DevContainer** (`.devcontainer/`) تتضمن الآن Pylance وBlack وRuff وESLint وPrettier وCopilot
  والإضافات، وتفعّل التنسيق عند الحفظ، وتثبّت `ruff`, `black`, `mypy`، كما أن `pytest` ذلك يتيح إعادة تشغيل
  فحوصات CI محليًا.
- **توليد الصور** (الدرس 09) يوصي بـ `gpt-image-1` لـ Azure (بعد إزالة كتالوج Azure
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** حُدّثت لتعكس الأعمال المكتملة (ترحيل API وCI، وبيئة التطوير داخل الحاوية DevContainer، والاختبارات
  ، والحقائق الحالية) والترجمات (يُنتجها تلقائيًا
  مترجم Azure Co-op؛ وقد حلّت Responses API محل Assistants API).

### ثابتة

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` تعيد الآن
  سلسلة فارغة عند إدخال نص لا يحتوي إلا على مسافات بيضاء بدلًا من إصدار خطأ «قصير جدًا» (بما يتوافق مع
  `None` الحالة). اكتُشفت هذه الحالة وعالجتها مجموعة الاختبارات الجديدة.
- **أمثلة الصور في الدرس 09** — صُححت فيها أخطاء فعلية: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ومتغير كان يحجب `openai` الوحدة.
- **دفتر RAG في الدرس 15** — أُصلح إعداد العميل، واستُبدل `DataFrame.append`
  بـ `pd.concat`، وحُدّث استخدام SDK القديم.
- أسماء النماذج المهملة / المتوقفة (`gpt-3.5-turbo`, `gpt-35-turbo`) استُبدلت بـ `gpt-4o-mini`
  في الأمثلة النشطة؛ أما مخرجات الضبط الدقيق التاريخية في الدرس 18 فأُبقيت وأُضيفت إليها تعليقات توضيحية
  بدلًا من إعادة كتابتها.

### المهملة / ملاحظات

- **أمثلة نماذج Microsoft Foundry** التي تستخدم `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — فإن `githubmodels-*` وأمثلة `js-githubmodels` والدروس 19 و20،
  والدرس 21 — ما تزال تستخدم Model Inference API، التي لا **تدعم** Responses API. وقد
  أُبقيت عمدًا على SDK تلك.
- `AzureOpenAI()` يُحتفَظ به عمدًا حيثما ظل مناسبًا (التضمينات وتوليد الصور),
  لأن مسارات العمل هذه ليست جزءًا من ترحيل Responses API.
- `text-embedding-ada-002` تُبقى الإشارات حيثما كان فهرس تضمينات مُعدّ مسبقًا يعتمد عليها.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->