# اختيار موفّر نموذج لغوي كبير وإعداده 🔑

التكليفات **يمكن** إعدادها أيضًا للعمل مع عملية نشر واحدة أو أكثر لنموذج لغوي كبير (LLM) عبر موفّر خدمة مدعوم مثل OpenAI أو Azure أو Hugging Face. وتوفّر هذه الخدمات _نقطة نهاية مستضافة_ (API) يمكننا الوصول إليها برمجيًا باستخدام بيانات الاعتماد المناسبة (مفتاح API أو رمز). في هذه الدورة، سنتناول موفّري الخدمات التالية:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) مع نماذج متنوعة، بما فيها سلسلة GPT الأساسية.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) لنماذج OpenAI مع التركيز على جاهزيتها للمؤسسات
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) لنماذج من OpenAI وMeta وMistral وCohere وMicrosoft وغيرها، مع المصادقة باستخدام Microsoft Entra ID أو مفتاح API للمورد، بحسب ما تدعمه نقطة النهاية
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) للنماذج مفتوحة المصدر وخادم الاستدلال
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) أو [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) إذا كنت تفضّل تشغيل النماذج بالكامل دون اتصال بالإنترنت على جهازك، دون الحاجة إلى اشتراك سحابي

**ستحتاج إلى استخدام حساباتك الخاصة لهذه التمارين**. التكليفات اختيارية، لذا يمكنك إعداد موفّر واحد أو جميع الموفّرين أو عدم إعداد أيٍّ منها، وفقًا لاهتماماتك. إليك بعض الإرشادات للتسجيل:

| التسجيل | التكلفة | مفتاح API | بيئة التجربة | التعليقات |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [الأسعار](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [يعتمد على المشروع](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [دون برمجة، عبر الويب](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | تتوفر نماذج متعددة |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [الأسعار](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [بدء سريع باستخدام SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [بدء سريع باستخدام Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [يجب التقدّم بطلب مسبق للحصول على الوصول](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [الأسعار](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [إعداد المشروع](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [بيئة تجربة Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | يلزم اشتراك Azure؛ تحقّق من/رسوم استخدام أداة النموذج، وأهلية الفترة التجريبية والحصص |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [الأسعار](https://huggingface.co/pricing) | [رموز الوصول](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [يتوفر في Hugging Chat عدد محدود من النماذج](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | مجاني (يعمل على جهازك) | غير مطلوب | [واجهة سطر الأوامر المحلية/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | يعمل بالكامل دون اتصال بالإنترنت، بنقطة نهاية متوافقة مع OpenAI |
| | | | | |

اتبع الإرشادات أدناه من أجل _إعداد_ هذا المستودع للاستخدام مع موفّرين مختلفين. وستتضمن التكليفات التي تتطلب موفّرًا محددًا إحدى هذه العلامات في اسم الملف:

- `aoai` - يتطلب نقطة نهاية Azure OpenAI ومفتاحًا
- `oai` - يتطلب نقطة نهاية OpenAI ومفتاحًا
- `hf` - يتطلب رمز Hugging Face
- `githubmodels` - بادئة اسم ملف قديمة؛ تتطلب هذه الأمثلة المُرحّلة نقطة نهاية ومفتاحًا لـ Microsoft Foundry Models

يمكنك إعداد موفّر واحد أو عدم إعداد أيٍّ منها أو إعدادها جميعًا. وستُظهر التكليفات ذات الصلة خطأً ببساطة عند غياب بيانات الاعتماد.

## إنشاء `.env` ملف

نفترض أنك قرأت الإرشادات أعلاه بالفعل وسجّلت لدى الموفّر المعني وحصلت على بيانات اعتماد المصادقة المطلوبة (API_KEY أو الرمز). وفي حالة Azure OpenAI، نفترض أيضًا أن لديك عملية نشر صالحة لخدمة Azure OpenAI (نقطة نهاية) مع نشر نموذج GPT واحد على الأقل لإكمال المحادثات.

الخطوة التالية هي إعداد **متغيرات البيئة المحلية** على النحو التالي:

1. ابحث في المجلد الجذر عن `.env.copy` ملف ينبغي أن يحتوي على ما يلي:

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

2. انسخ ذلك الملف إلى `.env` باستخدام الأمر أدناه. هذا الملف _مستثنى من Git_, للحفاظ على سرية البيانات.

   ```bash
   cp .env.copy .env
   ```

3. أدخل القيم (واستبدل العناصر النائبة في الجهة اليمنى من `=`) وفقًا لما هو موضح في القسم التالي.

4. (الخيار) إذا كنت تستخدم GitHub Codespaces، فلديك خيار حفظ متغيرات البيئة باعتبارها _أسرار Codespaces_ مرتبطة بهذا المستودع. في هذه الحالة، لن تحتاج إلى إعداد ملف .env محليًا. **لكن لاحظ أن هذا الخيار لا يعمل إلا عند استخدام GitHub Codespaces.** ستظل بحاجة إلى إعداد ملف .env إذا كنت تستخدم Docker Desktop بدلًا من ذلك.

## تعبئة `.env` الملف

دعنا نلقِ نظرة سريعة على أسماء المتغيرات لفهم ما تمثّله:

| المتغير  | الوصف  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | رمز وصول المستخدم الذي أعددته في ملفك الشخصي |
| OPENAI_API_KEY | مفتاح التفويض لاستخدام الخدمة لنقاط نهاية OpenAI غير المستضافة على Azure |
| AZURE_OPENAI_API_KEY | مفتاح التفويض لاستخدام تلك الخدمة |
| AZURE_OPENAI_ENDPOINT | نقطة النهاية المنشورة لمورد Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | هذا هو _توليد النصوص_ لنقطة نهاية نشر النموذج |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | هذا هو _تضمين النصوص_ لنقطة نهاية نشر النموذج |
| AZURE_INFERENCE_ENDPOINT | نقطة النهاية الأساسية لمورد Microsoft Foundry الخاص بك (مثلًا `https://<resource-name>.services.ai.azure.com`)، وتُستخدم مع Microsoft Foundry Models. وتضيف الأمثلة إليها `/openai/v1/` في نهايتها |
| AZURE_INFERENCE_CREDENTIAL | مفتاح API لمشروع Microsoft Foundry الخاص بك |
| | |

ملاحظة: يعكس متغيرا Azure OpenAI الأخيران نموذجًا افتراضيًا لإكمال المحادثات (توليد النصوص) والبحث المتجهي (والتضمينات) على التوالي. وسترد تعليمات إعدادها ضمن التكليفات ذات الصلة.

## إعداد Azure OpenAI: من المدخل

> **ملاحظة:** أصبحت خدمة Azure OpenAI الآن جزءًا من [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). لا تزال الموارد وعمليات النشر تظهر في مدخل Azure، لكن إدارة النماذج اليومية (مثل عمليات النشر وبيئة التجربة والمراقبة) تتم الآن في مدخل Foundry بدلًا من «Azure OpenAI Studio» المستقل القديم.

ستجد قيم نقطة نهاية Azure OpenAI ومفتاحه في [مدخل Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) فلنبدأ من هناك.

1. انتقل إلى [مدخل Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. انقر على خيار **المفاتيح ونقطة النهاية** في الشريط الجانبي (في القائمة على اليسار).
1. انقر على **إظهار المفاتيح** - ينبغي أن ترى ما يلي: KEY 1 وKEY 2 وEndpoint.
1. استخدم قيمة KEY 1 في AZURE_OPENAI_API_KEY
1. استخدم قيمة Endpoint في AZURE_OPENAI_ENDPOINT

بعد ذلك، نحتاج إلى نقاط نهاية النماذج المحددة التي نشرناها.

1. انقر على خيار **عمليات نشر النماذج** في الشريط الجانبي (القائمة على اليسار) لمورد Azure OpenAI.
1. في الصفحة التي تظهر، انقر على **الانتقال إلى مدخل Microsoft Foundry** (أو **إدارة عمليات النشر**, بحسب نوع المورد لديك)

سينقلك هذا إلى مدخل Microsoft Foundry، حيث سنجد القيم الأخرى كما هو موضح أدناه.

## إعداد Azure OpenAI: من مدخل Microsoft Foundry

1. انتقل إلى [مدخل Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **من موردك** كما هو موضح أعلاه.
1. انقر على علامة تبويب **عمليات النشر** في (الشريط الجانبي على اليسار) لعرض النماذج المنشورة حاليًا.
1. إذا لم يكن النموذج الذي تريده منشورًا، فاستخدم **نشر نموذج** لنشره من [كتالوج النماذج](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. ستحتاج إلى نموذج _لتوليد النصوص_ ونوصي بـ: **gpt-5-mini**
1. ستحتاج إلى نموذج _لتضمين النصوص_ ونوصي بـ **text-embedding-3-small**

حدّث الآن متغيرات البيئة لتعكس _اسم النشر_ المستخدم. وسيكون عادةً اسم النموذج نفسه ما لم تغيّره صراحةً. لذلك، على سبيل المثال، قد يكون لديك:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**لا تنسَ حفظ ملف .env عند الانتهاء**. يمكنك الآن الخروج من الملف والعودة إلى تعليمات تشغيل دفتر الملاحظات.

## إعداد OpenAI: من الملف الشخصي

يمكنك العثور على مفتاح OpenAI API في [حساب OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). إذا لم يكن لديك حساب، يمكنك إنشاء حساب والحصول على مفتاح API. بعد الحصول على المفتاح، يمكنك استخدامه لتعبئة `OPENAI_API_KEY` المتغير في `.env` الملف.

## إعداد Hugging Face: من الملف الشخصي

يمكنك العثور على رمز Hugging Face في ملفك الشخصي ضمن قسم [رموز الوصول](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). لا تنشر هذه الرموز أو تشاركها علنًا. بدلًا من ذلك، أنشئ رمزًا جديدًا لاستخدام هذا المشروع وانسخه إلى `.env` الملف ضمن المتغير `HUGGING_FACE_API_KEY` . _ملاحظة:_ من الناحية التقنية، هذا ليس مفتاح API، لكنه يُستخدم للمصادقة؛ لذا أبقينا على تسمية المفتاح هذه اتساقًا.

## إعداد Microsoft Foundry Models: من المدخل

> **ملاحظة:** يوفّر Microsoft Foundry Models كتالوجًا لنماذج متعددة الموفّرين. وقد لا يكون الاستخدام مجانيًا بالضرورة: تحقّق من فوترة الاشتراك وأسعار النماذج والحصص. وتستخدم أمثلة الدورة الحالية حزمة OpenAI SDK القياسية عبر `/openai/v1/` نقطة نهاية المورد.

1. انتقل إلى [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) وأنشئ (أو افتح) مشروع Foundry.
1. استعرض [كتالوج النماذج](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) وانشر نموذجًا، مثلًا `gpt-5-mini`.
1. في صفحة **نظرة عامة** للمشروع، انسخ **نقطة النهاية** و **مفتاح API**.
1. استخدم قيمة المفتاح في `AZURE_INFERENCE_CREDENTIAL` وعنوان URL الأساسي للمورد في `AZURE_INFERENCE_ENDPOINT` ضمن `.env` الملف - `https://<resource-name>.services.ai.azure.com`فقط `/models` دون أي لاحقة من `/api/projects/...` أو `/openai/v1/` ستضيف إليه الأمثلة هذا النص وتستخدم `openai` SDK، لذا تعمل نقطة النهاية نفسها مع نماذج OpenAI (مثلًا `gpt-5-mini`) ومع نماذج أخرى في الكتالوج (مثلًا `Llama-3.3-70B-Instruct`).

### الدرس 17: إعداد وكيل بلا مفتاح

[الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) يستخدم **نقطة نهاية
المشروع**, وليس عنوان URL الأساسي للمورد المذكور أعلاه. ويتطلب Python 3.12 أو إصدارًا أحدث (أو SDK لـ .NET 8
، ونشر نموذج، وهوية Entra لها دور)مستخدم Foundry **، وهو الدور** المعيّن
(سابقًا باسم **مستخدم Azure AI**) ضمن
نطاق مناسب. يتطلب إنشاء عمليات نشر الموارد أذونات إضافية./اتبع
دليل البدء السريع لمورد Foundry [لتشغيل](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

، حدّد اشتراكك، ثم انسخ قيمة `az login`الخاصة بالدرس 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) إلى `.env` في مجلد ذلك الدرس:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ثبّت المتطلبات المحددة للدرس بدلًا من إضافة Agent Framework إلى بيئة الدورة بأكملها. تستخدم الأمثلة
في Python و `AzureCliCredential` في .NET. وللتطبيقات المنشورة، أعدّ هوية مُدارة
`DefaultAzureCredential` صراحةً. لا حاجة إلى مفتاح API للنموذج أو بيانات اعتماد GitHub.
دون اتصال بالإنترنت

## موفّرو الخدمات المحلية / إذا كنت تفضّل عدم استخدام اشتراك سحابي إطلاقًا، يمكنك تشغيل نماذج مفتوحة متوافقة مباشرةً على جهازك:

Foundry Local

- **[- بيئة تشغيل من Microsoft على الجهاز. تختار تلقائيًا موفّر التنفيذ الأمثل](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** وحدة معالجة عصبية أو وحدة معالجة رسومات أو وحدة معالجة مركزية (وتوفّر نقطة نهاية متوافقة مع OpenAI، لتتمكن من إعادة استخدام معظم نماذج التعليمات البرمجية في هذه الدورة مع تغييرات طفيفة. راجع) وثائق Foundry Local [للبدء، أو ثبّته باستخدام](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) Windows `winget install Microsoft.FoundryLocal` (macOS) / `brew install microsoft/foundrylocal/foundrylocal` (Ollama).
- **[- بديل شائع لتشغيل النماذج المفتوحة محليًا، مثل Llama وPhi وMistral وGemma.](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** اطّلع على

الدرس 19: الإنشاء باستخدام SLMs [للاطلاع على أمثلة تطبيقية باستخدام الخيارين كليهما.](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) من

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->