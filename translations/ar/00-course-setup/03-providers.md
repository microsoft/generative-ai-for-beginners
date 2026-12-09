# اختيار وتكوين مزود نموذج اللغة الكبير 🔑

يمكن أيضًا إعداد المهام للعمل مع نشر نموذج أو أكثر من نماذج اللغة الكبيرة (LLM) من خلال مزود خدمة مدعوم مثل OpenAI أو Azure أو Hugging Face. توفر هذه نقطة نهاية مستضافة (API) يمكننا الوصول إليها برمجيًا باستخدام بيانات الاعتماد المناسبة (مفتاح API أو رمز توكن). في هذه الدورة، نناقش هؤلاء المزودين:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) مع مجموعة متنوعة من النماذج، بما في ذلك سلسلة GPT الأساسية.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) لنماذج OpenAI مع التركيز على الجاهزية للمؤسسات
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) لنماذج OpenAI وMeta وMistral وCohere وMicrosoft وغيرها، مع المصادقة باستخدام Microsoft Entra ID أو مفتاح API للمورد، حسبما تدعمه نقطة النهاية
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) للنماذج مفتوحة المصدر وخادم الاستدلال
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) أو [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) إذا كنت تفضل تشغيل النماذج بالكامل دون اتصال بالإنترنت على جهازك، دون الحاجة إلى اشتراك سحابي

**ستحتاج إلى استخدام حساباتك الخاصة لهذه التمارين**. المهام اختيارية لذا يمكنك اختيار إعداد واحد أو جميع المزودين أو لا شيء حسب اهتماماتك. بعض التوجيهات للتسجيل:

| التسجيل | التكلفة | مفتاح API | ساحة التجربة | ملاحظات |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [الأسعار](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [قائم على المشروع](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [بدون برمجة، ويب](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | تتوفر نماذج متعددة |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [الأسعار](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [بدء سريع لـ SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [بدء سريع لـ Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [يجب التقديم مسبقًا للحصول على إمكانية الوصول](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [الأسعار](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [إعداد المشروع](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [ساحة تجربة Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | يتطلب اشتراك Azure؛ تحقّق من رسوم النماذج والأدوات، وأهلية الفترة التجريبية والحصص |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [الأسعار](https://huggingface.co/pricing) | [رموز الوصول](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [تتوفر في Hugging Chat نماذج محدودة](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | مجاني (يعمل على جهازك) | غير مطلوب | [CLI/SDK محلي](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | يعمل بالكامل دون اتصال، ونقطة نهاية متوافقة مع OpenAI |
| | | | | |

اتبع التعليمات أدناه لـ _تكوين_ هذا المستودع لاستخدامه مع المزودين المختلفين. ستحتوي المهام التي تتطلب مزودًا معينًا على واحدة من هذه العلامات في اسم الملف:

- `aoai` - يتطلب نقطة نهاية Azure OpenAI ومفتاحًا
- `oai` - يتطلب نقطة نهاية OpenAI ومفتاحًا
- `hf` - يتطلب رمز Hugging Face
- `githubmodels` - بادئة اسم ملف قديمة؛ تتطلب هذه العينات المُرحّلة نقطة نهاية Microsoft Foundry Models ومفتاحًا

يمكنك تكوين واحد، لا شيء، أو جميع المزودين. ستتسبب المهام ذات الصلة في ظهور خطأ في حالة عدم وجود بيانات اعتماد.

## إنشاء ملف `.env`

نفترض أنك قد قرأت التوجيه أعلاه وسجلت مع المزود المناسب، وحصلت على بيانات اعتماد المصادقة المطلوبة (API_KEY أو الرمز). في حالة Azure OpenAI، نفترض أيضًا أن لديك نشرًا صالحًا لخدمة Azure OpenAI (نقطة نهاية) مع نشر نموذج GPT واحد على الأقل لإكمال المحادثة.

الخطوة التالية هي تكوين **متغيرات البيئة المحلية** كما يلي:

1. ابحث في المجلد الجذر عن ملف `.env.copy` الذي ينبغي أن يحتوي على شيء مثل هذا:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. انسخ هذا الملف إلى `.env` باستخدام الأمر أدناه. هذا الملف _مستثنى من Git_، مما يحافظ على أمان الأسرار.

   ```bash
   cp .env.copy .env
   ```

3. أدخل القيم (استبدل العناصر النائبة على الجانب الأيمن من `=`) كما هو موضح في القسم التالي.

4. (اختياري) إذا كنت تستخدم GitHub Codespaces، فلديك خيار حفظ متغيرات البيئة كـ _أسرار Codespaces_ مرتبطة بهذا المستودع. في هذه الحالة، لن تحتاج إلى إعداد ملف .env محلي. **لكن لاحظ أن هذا الخيار يعمل فقط إذا كنت تستخدم GitHub Codespaces.** وستظل بحاجة إلى إعداد ملف .env إذا كنت تستخدم Docker Desktop بدلاً من ذلك.

## تعبئة ملف `.env`

لنلق نظرة سريعة على أسماء المتغيرات لفهم ما تمثله:

| المتغير  | الوصف  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | هذا هو رمز وصول المستخدم الذي أعددته في ملفك الشخصي |
| OPENAI_API_KEY | هذا هو مفتاح التفويض لاستخدام الخدمة مع نقاط نهاية OpenAI غير التابعة لـ Azure |
| AZURE_OPENAI_API_KEY | هذا هو مفتاح التفويض لاستخدام هذه الخدمة |
| AZURE_OPENAI_ENDPOINT | هذه هي نقطة النهاية المنشورة لمورد Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | هذه هي نقطة نهاية نشر نموذج _توليد النصوص_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | هذه هي نقطة نهاية نشر نموذج _تضمينات النصوص_ |
| AZURE_INFERENCE_ENDPOINT | هذه هي نقطة النهاية الأساسية لمورد Microsoft Foundry الخاص بك (مثل `https://<resource-name>.services.ai.azure.com`)، وتُستخدم مع نماذج Microsoft Foundry. تُضاف إليها `/openai/v1/` في الأمثلة |
| AZURE_INFERENCE_CREDENTIAL | هذا هو مفتاح API لمشروع Microsoft Foundry الخاص بك |
| | |

ملاحظة: يعكس المتغيران الأخيران في Azure OpenAI نموذجًا افتراضيًا لإكمال المحادثة (توليد النص) والبحث المتجه (التضمينات) على التوالي. ستُحدد التعليمات الخاصة بضبطها في التمارين ذات الصلة.

## تكوين Azure OpenAI: من البوابة الإلكترونية

> **ملاحظة:** خدمة Azure OpenAI أصبحت الآن جزءًا من [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). ما زالت الموارد والنشرات تظهر في بوابة Azure، لكن إدارة النماذج اليومية (النشرات، ساحة اللعب، المراقبة) تتم الآن في بوابة Foundry بدلاً من "استوديو Azure OpenAI" المستقل القديم.

ستجد قيم نقطة النهاية والمفتاح في [بوابة Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) فلنبدأ من هناك.

1. اذهب إلى [بوابة Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. انقر على خيار **المفاتيح ونقطة النهاية** في الشريط الجانبي (القائمة على اليسار).
1. انقر على **عرض المفاتيح** - يجب أن ترى التالي: المفتاح 1، المفتاح 2 ونقطة النهاية.
1. استخدم قيمة المفتاح 1 لـ AZURE_OPENAI_API_KEY
1. استخدم قيمة نقطة النهاية لـ AZURE_OPENAI_ENDPOINT

بعد ذلك، نحتاج نقاط النهاية للنماذج المحددة التي نشرناها.

1. انقر على خيار **نشرات النماذج** في الشريط الجانبي (القائمة اليسرى) لمورد Azure OpenAI.
1. في الصفحة الوجهة، انقر على **الانتقال إلى بوابة Microsoft Foundry** (أو **إدارة النشرات**، حسب نوع المورد لديك)

سيأخذك هذا إلى بوابة Microsoft Foundry، حيث سنجد القيم الأخرى كما هو موضح أدناه.

## تكوين Azure OpenAI: من بوابة Microsoft Foundry

1. انتقل إلى [بوابة Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **من موردك** كما هو موضح أعلاه.
1. انقر على تبويب **النشرات** (الشريط الجانبي، اليسار) لعرض النماذج المنشورة حاليًا.
1. إذا لم يكن النموذج الذي تريده منشورًا، استخدم **نشر نموذج** لنشره من [كتالوج النماذج](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. ستحتاج إلى نموذج _توليد النص_ - نوصي بـ: **gpt-5-mini**
1. ستحتاج إلى نموذج _تضمين النصوص_ - نوصي بـ **text-embedding-3-small**

عيّن الآن متغيرات البيئة لتعكس _اسم النشر_ المستخدم. عادة ما يكون نفس اسم النموذج ما لم تقم بتغييره صراحة. على سبيل المثال، قد يكون لديك:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**لا تنسَ حفظ ملف .env عند الانتهاء**. يمكنك الخروج من الملف الآن والعودة إلى تعليمات تشغيل الدفتر.

## تكوين OpenAI: من ملف التعريف

يمكنك العثور على مفتاح API الخاص بـ OpenAI في [حساب OpenAI الخاص بك](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). إذا لم يكن لديك، يمكنك التسجيل للحصول على حساب وإنشاء مفتاح API. بمجرد حصولك على المفتاح، يمكنك استخدامه لتعبئة متغير `OPENAI_API_KEY` في ملف `.env`.

## تكوين Hugging Face: من ملف التعريف

يمكنك العثور على رمز توكن Hugging Face في ملفك الشخصي تحت [رموز الوصول](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). لا تقم بنشر هذه أو مشاركتها علنًا. بدلاً من ذلك، أنشئ رمز توكن جديد لهذا المشروع وانسخه إلى ملف `.env` تحت متغير `HUGGING_FACE_API_KEY`. _ملاحظة:_ هذه تقنيًا ليست مفتاح API لكنها تستخدم للمصادقة لذا نحتفظ بهذا التسمية للاتساق.

## تكوين نماذج Microsoft Foundry: من البوابة

> **ملاحظة:** يوفّر Microsoft Foundry Models كتالوجًا للنماذج من مزوّدين متعددين. لا يكون الاستخدام مجانيًا بالضرورة: تحقّق من فوترة الاشتراك وأسعار النماذج والحصص. تستخدم أمثلة الدورة التدريبية الحالية حزمة OpenAI SDK القياسية عبر نقطة النهاية `/openai/v1/` لأحد الموارد.

1. انتقل إلى [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) وأنشئ مشروع Foundry (أو افتح مشروعًا موجودًا).
1. تصفح [كتالوج النماذج](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) وانشر نموذجًا، مثل `gpt-5-mini`.
1. في صفحة **نظرة عامة** للمشروع، انسخ **نقطة النهاية** و**مفتاح API**.
1. استخدم قيمة المفتاح لـ `AZURE_INFERENCE_CREDENTIAL` وعنوان URL الأساسي للمورد لـ `AZURE_INFERENCE_ENDPOINT` في ملف `.env` - أي `https://<resource-name>.services.ai.azure.com` فقط، من دون أي لاحقة `/models` أو `/api/projects/...`. تضيف الأمثلة `/openai/v1/` إليه وتستخدم SDK `openai`، لذا تعمل نقطة النهاية نفسها مع نماذج OpenAI (مثل `gpt-5-mini`) ونماذج الكتالوج الأخرى (مثل `Llama-3.3-70B-Instruct`).

### الدرس 17: إعداد وكيل بلا مفاتيح

[الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) يستخدم **نقطة نهاية المشروع
**، وليس عنوان URL الأساسي للمورد أعلاه. ويتطلب Python 3.11+ (أو حزمة تطوير البرامج .NET 8
SDK)، ونشر نموذج، وهوية Entra ذات دور **Foundry User**
(المعروف سابقًا باسم **Azure AI User**) ضمن
النطاق المناسب. يتطلب إنشاء الموارد وعمليات النشر أذونات إضافية.
اتبع [البدء السريع لمورد Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

شغّل `az login`، وحدّد اشتراكك، ثم انسخ ما يخص الدرس 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) إلى `.env` في مجلد ذلك الدرس:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ثبّت المتطلبات المحددة للدرس بدلاً من إضافة Agent Framework إلى
بيئة المقرر بأكمله. تستخدم الأمثلة `AzureCliCredential` في Python و
`DefaultAzureCredential` في .NET. بالنسبة إلى التطبيقات المنشورة، اضبط هوية مُدارة
صراحةً. لا حاجة إلى مفتاح API للنموذج أو بيانات اعتماد GitHub.

## المزودون المحليون / دون اتصال

إذا كنت تفضل عدم استخدام اشتراك سحابي على الإطلاق، يمكنك تشغيل نماذج مفتوحة متوافقة مباشرة على جهازك:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - وقت تشغيل مايكروسوفت على الجهاز. يختار تلقائيًا أفضل مزود تنفيذ (NPU، GPU، أو CPU) ويعرض نقطة نهاية متوافقة مع OpenAI، لذا يمكنك إعادة استخدام معظم الكود النموذجي في هذه الدورة مع تغييرات قليلة. انظر [وثائق Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) للبدء، أو قم بالتثبيت بواسطة `winget install Microsoft.FoundryLocal` (ويندوز) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - بديل شائع لتشغيل نماذج مفتوحة مثل Llama وPhi وMistral وGemma محليًا.


انظر [الدرس 19: البناء باستخدام SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) لأمثلة عملية باستخدام كلا الخيارين.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->