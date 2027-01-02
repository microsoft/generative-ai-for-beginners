# اختيار موفّر نماذج اللغة الكبيرة (LLM) وإعداده 🔑

يمكن إعداد **أيضًا** للعمل مع عملية نشر واحدة أو أكثر لنموذج لغة كبير (LLM) من خلال موفّر خدمة مدعوم مثل OpenAI أو Azure أو Hugging Face. وتوفّر هذه الجهات _نقطة نهاية مستضافة_ (API) يمكننا الوصول إليها برمجيًا باستخدام بيانات الاعتماد المناسبة (مفتاح API أو رمز مميّز). نناقش في هذه الدورة موفّري الخدمة هؤلاء:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) مع مجموعة متنوعة من النماذج، بما فيها سلسلة GPT الأساسية.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) لنماذج OpenAI مع التركيز على الجاهزية للمؤسسات
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) لنماذج OpenAI وMeta وMistral وCohere وMicrosoft وغيرها، مع المصادقة عبر Microsoft Entra ID أو مفتاح API للمورد، بحسب ما تدعمه نقطة النهاية
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) للنماذج مفتوحة المصدر وخوادم الاستدلال
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) أو [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) للاستدلال على الجهاز بعد التنزيل الأولي، مع عمليات تحقق منفصلة من دعم/بيئة تشغيل النموذج

**ستحتاج إلى استخدام حساباتك الخاصة في هذه التمارين**. التمارين اختيارية، لذا يمكنك اختيار إعداد موفّر واحد أو جميع الموفّرين أو عدم إعداد أيٍّ منهم، وفقًا لاهتماماتك. إليك بعض الإرشادات للتسجيل:

| التسجيل | التكلفة | مفتاح API | مساحة التجربة | تعليقات |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [الأسعار](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [قائم على المشاريع](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [بلا تعليمات برمجية، عبر الويب](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | تتوفر نماذج متعددة |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [الأسعار](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [بدء سريع باستخدام SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [بدء سريع في Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [يجب تقديم طلب مسبق للحصول على إمكانية الوصول](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [الأسعار](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [إعداد المشروع](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [مساحة تجربة Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | يلزم اشتراك Azure؛ تحقّق من/رسوم استخدام النموذج وأهلية التجربة والحصص |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [الأسعار](https://huggingface.co/pricing) | [رموز الوصول](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [تتوفر في Hugging Chat نماذج محدودة](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | يعمل على جهازك؛/يلزم توفر مساحة تخزين للأجهزة | غير مطلوب | [CLI محلي](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | إصدار أولي؛ استدلال دون اتصال بعد التنزيل، ولا يطابق واجهة API السحابية |
| | | | | |

اتبع الإرشادات أدناه من أجل _تهيئة_ هذا المستودع لاستخدامه مع موفّرين مختلفين. ستتضمن أسماء ملفات التمارين التي تتطلب موفّرًا محددًا إحدى هذه العلامات:

- `aoai` - يتطلب نقطة نهاية Azure OpenAI ومفتاحًا
- `oai` - يتطلب نقطة نهاية OpenAI ومفتاحًا
- `hf` - يتطلب رمز Hugging Face
- `githubmodels` - بادئة اسم ملف قديمة؛ تستخدم هذه الأمثلة Microsoft Foundry Models. تتطلب معظمها مفتاحًا؛ كما يدعم برنامج وصفة Python المستقل للدرس 06 أيضًا Entra ID.

يمكنك إعداد موفّر واحد أو لا شيء أو جميع الموفّرين. وستُظهر التمارين ذات الصلة خطأً ببساطة عند غياب بيانات الاعتماد.

## مراجعة دورة حياة النموذج

قبل النشر، تحقّق من بقاء النموذج الذي اخترته متاحًا طوال الفترة التي تحتاج إليه. **الإيقاف التدريجي** قد يمنع المتعلمين الجدد من نشر نموذج، حتى عندما تظل عمليات النشر الحالية تعمل؛ أما **الإحالة إلى التقاعد** فتوقف الاستدلال. أُجريت هذه المراجعة في **11 ديسمبر 2026** لفترة تعلّم تنتهي في **11 يونيو 2027**.

تستند الخيارات أدناه إلى المعلومات المنشورة حاليًا، ولا تمثل وعدًا بعدم صدور إعلانات جديدة من الموفّرين. ولدى Azure وOpenAI المباشر جداول زمنية مختلفة. تحقّق من **إصدار**, خدمة الاستضافة والمنطقة ونوع النشر بالتحديد (طريقة تقديم Azure للنموذج واحتساب تكلفته)بدلًا من الاعتماد على اسم النموذج وحده.

| مسار العينة | الخيار أو القيود الحالية | نتيجة المراجعة |
| --- | --- | --- |
| Azure/نص Foundry، وواجهة Responses API | `gpt-6-luna`، الإصدار `2026-09-22` | **مدعوم ضمن دورة حياة السياسة العادية؛ واجتازت اختبارات النص المباشر المحدودة.** إن إطلاقه المعتمد للتوافر العام في **22 سبتمبر 2026** إضافةً إلى سياسة Azure التي مدتها اثنا عشر شهرًا، يحددان **حدًا للإيقاف التدريجي مستندًا إلى السياسة في 22 سبتمبر 2027**. وبشكل منفصل، موعد التقاعد المقرر هو **11 مارس 2028**, وهو مؤكد في الجدول الزمني وواجهة Models API. وكلا الموعدين يتجاوزان تاريخ انتهاء المراجعة؛ ولا تثبت تواريخ دورة الحياة صلاحية مختبر كامل. راجع نطاق اختبار التحقق السريع أدناه. |
| تمارين Temperature، الدروس 04/06 | `gpt-6-luna` عبر Chat Completions | اضبط `reasoning_effort="none"` واستخدم `max_completion_tokens`. تظل عناصر التحكم في أخذ العينات جزءًا من التمرين؛ وهذه ليست قاعدة عامة لكل نماذج الاستدلال. |
| نص OpenAI المباشر، وواجهة Responses API | `gpt-6-luna` | نشط، ولا يوجد إيقاف معلن في الجدول الذي جرى التحقق منه؛ وهذا وحده **لا يضمن عدم الإيقاف التدريجي خلال ستة أشهر**. OpenAI المباشر `gpt-5-mini` يتوقف في **11 ديسمبر 2026**, على خلاف الجدول الزمني لـAzure. |
| تضمينات Azure، بما فيها الدرس 20 | `text-embedding-3-small`، الإصدار `1` | متاح حاليًا عمومًا؛ والتقاعد المقرر في **9 فبراير 2028** يدعم فترة الاستدلال للاشتراكات التي تنشره أثناء أهلية النشر. **لم يتم التحقق من استمرارية إتاحته للاشتراكات الجديدة طوال فترة التعلّم.** لا يعني تمديد موعد التقاعد تمديد إمكانية وصول العملاء الجدد. استخدم عملية نشر واحدة وأبعادًا متطابقة للمستندات والاستعلامات؛ وأعِد إنشاء كل متجه مخزّن وفهرس عند تغيير النموذج. |
| إنشاء الصور، الدرس 09 | Python/TypeScript: `gpt-image-2.5-flare` عبر واجهة Images API v1 | **غير مدعوم ضمن فترة دورة الحياة الصارمة؛ الترحيل دون اتصال فقط.** يسرد جدول Azure الإصدار `2026-09-09` وموعد التقاعد **9 سبتمبر 2027**, بينما تشير وثائق API المرجعية إلى اللقطة `2026-09-08`؛ وهما ليسا قابلين للاستبدال. ولم يظهر إدخال Flare في الفهرس الإقليمي للمورد الذي جرى التحقق منه. ويذكر OpenAI المباشر اللقطة `gpt-image-2.5-flare-2026-09-08` من دون إعلان عن موعد إيقاف، لكن الحد الأدنى لمهلة التقاعد لنماذج الصور ثلاثة أشهر فقط. ولم يتم التحقق من مسار .NET SDK. |
| تدريب SFT، الدرس 18 | التمرين `gpt-4.1-mini` الحالي | **غير مدعوم.** ينتهي الضبط الدقيق للخدمة الذاتية في OpenAI المباشر في **15 ديسمبر 2026**. وتذكر Azure أن تقاعد التدريب لن يكون قبل **14 أبريل 2027** (للعملاء الحاليين) وأن تقاعد نشر النموذج المضبوط بدقة سيكون في **14 أكتوبر 2027**; وهذان ضمانان مختلفان. لا يُعد نموذج الاستدلال فقط بديلًا عن SFT. |
| إنشاء Mistral، الدرس 20 | تمارين Mistral Small/وLarge الحالية | **غير مدعوم.** `mistral-small-2503` مهمل وسيحال إلى التقاعد في **15 فبراير 2027**. `Mistral-Large-3` إصدار أولي بلا تاريخ تقاعد منشور. ويستخدم البديل المقترح Small حوسبة مُدارة، ولم يتم التحقق من كونه بديلًا مطابقًا مباشرةً. |
| استدلال Meta المستضاف، الدرس 21 | عروض Llama 3.3 الحالية/4 | **غير مدعوم.** ستنتهي عروض الاستضافة هذه في **3 فبراير 2027**. وسيؤدي استبدال Meta بناشر آخر إلى تغيير هدف الدرس. |
| أمثلة أخرى من فهرس النماذج المستضافة | عائلة Phi-4؛ وتضمينات Cohere v3 | **ليست بدائل مناسبة لهذه الفترة.** ستنتهي عروض Phi-4 المستضافة في **17 يناير 2027**; وستنتهي عروض تضمينات Cohere v3 في **15 فبراير 2027**. لا تنطبق هذه التواريخ على الأوزان التي تم تنزيلها محليًا. |
| النماذج التي تم تنزيلها/ملفات الرموز، الدرس 19 والأجزاء المحلية من 20/21 | الأوزان المحلية وملفات الرموز | لا يؤدي تقاعد عرض مستضاف إلى **تقاعد** هذه التنزيلات. تحقّق بشكل منفصل من الترخيص والأجهزة وبيئة التشغيل المحلية؛ ولا نضمن هنا استمرار إتاحة التنزيل. |
| تشخيص Foundry Local، الدرس 19 | CLI `0.14.0`، مخزّن مؤقتًا `Phi-4-mini-instruct-generic-cpu:5` | أعادت طلبات النص عبر CLI وOpenAI SDK استجابات غير فارغة. **ما زالت الموافقة على الدعم لستة أشهر غير متاحة:** واجهة CLI/وواجهة REST API إصداران أوليان، وتسمح وثائقهما بتغييرات غير متوافقة دون إشعار. وهذا دليل على مسار النص الحالي، وليس وعدًا بشأن دورة الحياة أو تحققًا من الدرس كاملًا. |

للمقارنة، فإن إصدار Azure `gpt-5-mini` الإصدار `2025-08-07` متاح حاليًا عمومًا، وموعد
تقاعد الاستدلال المقرر هو **13 يوليو 2027**. يتجاوز هذا التاريخ الموعد النهائي،
لكنه لا يحدد موعد بدء الإيقاف التدريجي للعملاء الجدد. وقد أعلن OpenAI المباشر عن إيقاف تدريجي لـ
الإيقاف التدريجي لـ `gpt-5-mini` / `gpt-5-mini-2025-08-07` في **11 يونيو 2026**
ويحدد موعد الإيقاف في **11 ديسمبر 2026**. ولا يمكن استبدال أحد الجدولين الزمنيّين بالآخر. تتمتع نماذج OpenAI العامة النشطة بمهلة تقاعد دنيا مدتها ستة أشهر،
مع مراعاة استثناءات الامتثال للسلامة؛ وهذا ليس وعدًا
بشأن الامتثال/بعدم الإعلان عن إيقاف تدريجي.
لم يعثر الفحص الأولي للقراءة فقط على أي عمليات نشر للنماذج. وبعد موافقة منفصلة،

اجتازت 7 طلبات نصية و4 طلبات تضمين الاختبارات
**في اختبارات مباشرة محدودة باستخدام عمليات نشر مؤقتة** لـ
Azure `gpt-6-luna` و `text-embedding-3-small` عمليات نشر. وكان **اختبار التحقق السريع** هو
اختبارًا صغيرًا محدود المدة لسلوكيات مختارة، وليس تشغيلًا كاملًا للدرس. وحُذفت عمليتا
النشر المؤقتتان بعد الاختبار.

اختبرت هذه الفحوص وصفة الدرس 06 التي لا تحتاج إلى مفتاح، ووظائف مساعدة مختارة من الدرس 04، ومقارنة التضمينات في الدرس 08، واستقصاءات صغيرة لواجهة API الخاصة بالمحادثة
والدوال./لكنها
لا **تتحقق من جميع المسارات في عينة أو دفاتر ملاحظات كاملة أو أمثلة TypeScript** أو الدورة كاملة. واستخدمت فحوص الوظائف المساعدة في دفتر الملاحظات عميل Entra ID
قدّمه مشغّل الاختبار، لا خلايا الإعداد المعتمدة على المفاتيح. وتظل الإعدادات
المعتمدة على المفاتيح غير متوافقة مع الموارد التي تُعطّل مفاتيح API ما لم تُكيّف
على نحو منفصل. احرص على إبقاء تفاصيل الحساب والمورد ونقطة النهاية الحقيقية خاصة عند مشاركة
النتائج.
استخدم

جدول التقاعد في Foundry [وساسة دورة الحياة](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [، وعمليات الإيقاف التدريجي لدى OpenAI المباشر](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)معًا. تبدأ السياسة القياسية لـAzure الإيقاف التدريجي بعد 12 شهرًا والتقاعد بعد 18 شهرًا، مع استثناءات خاصة بالناشر. لا تحسب تاريخًا دقيقًا للإيقاف التدريجي من سلسلة إصدار النموذج، ولا تفترض أن تمديد موعد التقاعد يمدد إمكانية وصول العملاء الجدد. [بالنسبة إلى Azure Luna، يثبت](https://developers.openai.com/api/docs/deprecations) إعلان الإطلاق الرسمي للتوافر العام

موعد [22 سبتمبر 2026](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) بصرف النظر عن سلسلة الإصدار. وإضافة اثني عشر شهرًا وفق السياسة تعطي **22 سبتمبر 2027** هذا حد مستند إلى السياسة، وليس تاريخ إيقاف تدريجي خاصًا بالنموذج ومنشورًا بشكل مستقل. أبقِ موعد التقاعد المقرر **11 مارس 2028**. منفصلًا بدلًا من إعادة حسابه. وتكفي التزامات السياسة العادية كدليل للتخطيط في هذه المراجعة؛ لكنها لا تلغي قيود السعة الإقليمية أو حالات التقاعد الاستثنائية المدفوعة بأسباب أمنية. **تعرّف Azure العميل الحالي على مستوى** الاشتراك وإصدار النموذج المحدد

إذ يجب أن يكون ذلك الاشتراك قد نشر الإصدار من قبل. ولا يرث الاشتراك الجديد في المستأجر نفسه إمكانية الوصول. وهذا مهم للتضمينات: فنشر الإصدار المؤهل حاليًا يدعم استمرار استخدامه حتى موعد تقاعده المقرر، لكنه لا يحدد متى يمكن لمشترك جديد لمتعلم مستقبلي نشره للمرة الأولى. **تحقّق من عملية النشر** افحص

• **وكل وحدة SKU عبر**: في `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` واجهة Models API `deprecationDate` . وتحدد [مطابقة واجهة API لسياسة دورة الحياة الكاملة](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)صراحةً أن الحالة [متاح عمومًا، وأن الحالة](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) مهمل لكنه يواصل خدمة العملاء الحاليين، وأن الحالة `GenerallyAvailable` متقاعد. اقرأ الحالة والتواريخ معًا: `Deprecating` هو الحد الفاصل لتقاعد الاستدلال، وليس بداية الإيقاف التدريجي للعملاء الجدد. قارن ذلك بالجدول الحالي، وميّز بين التواريخ المنشورة والحدود المستندة إلى السياسة والتواريخ التي لم تُحسم. `Deprecated` تحقّق من الطلب `deprecation.inference` تأكّد من دعم Responses
• **لمعاملات الاستدلال وأخذ العينات**: ، ومن [إرشادات الترحيل إلى GPT-6](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [. تعطّل أمثلتنا القصيرة المحدودة بعدد الرموز الاستدلالَ كي تسمح الميزانية الصغيرة بإنتاج نص ظاهر. لا تستبدل](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)بـ [جرّب مثالًا صغيرًا](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)اختبر مطالبات تمثيلية واستدعاءات الدوال والتضمينات ومخرجات الصور على عملية النشر الخاصة بك قبل تشغيل درس كامل. ولا تثبت اختبارات الصياغة المحلية أو الطلبات الوهمية توافر الخدمة أو جودة الإجابات أو التكلفة. وتصف `max_tokens` بطاقة نموذج GPT-6 Luna `max_output_tokens`.
• **النموذج بأنه خيار فعّال من حيث التكلفة؛ تحقّق من الأسعار والحصص الفعلية لدى موفّر الخدمة.**: حافظ على خصوصية الإعدادات [ضع المفاتيح ونقاط النهاية الحقيقية في ملفاتك المستثناة فقط](https://developers.openai.com/api/docs/models/gpt-6-luna) . استخدم عناصر نائبة في المصدر ولقطات الشاشة ومخرجات دفاتر الملاحظات. أعد التحقق من تواريخ دورة الحياة قبل كل تشغيل للدورة، وتابع إشعارات موفّري الخدمة.
• **أنشئ**: ملف `.env`.

## ملف `.env` إنشاء

نفترض أنك قرأت الإرشادات أعلاه بالفعل، وأنشأت حسابًا لدى الموفّر المعني، وحصلت على بيانات اعتماد المصادقة المطلوبة (API_KEY أو الرمز المميز). وفي حالة Azure OpenAI، نفترض أيضًا أن لديك نشرًا صالحًا لخدمة Azure OpenAI (نقطة نهاية) مع نشر نموذج GPT واحد على الأقل لإكمال المحادثات.

الخطوة التالية هي إعداد **متغيرات البيئة المحلية** كما يلي:

1. ابحث في المجلد الجذر عن ملف `.env.copy` من المفترض أن يحتوي على ما يلي:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. انسخ هذا الملف إلى `.env` باستخدام الأمر أدناه. هذا الملف مستثنى من _تتبع Git_, للحفاظ على أمان الأسرار.

   ```bash
   cp .env.copy .env
   ```

3. املأ القيم (استبدل العناصر النائبة على الجانب الأيمن من `=`) وفقًا لما هو موضح في القسم التالي.

4. (الخيار) إذا كنت تستخدم GitHub Codespaces، فلديك خيار حفظ متغيرات البيئة كـ _أسرار Codespaces_ مرتبطة بهذا المستودع. في هذه الحالة، لن تحتاج إلى إعداد ملف .env محلي. **لكن لاحظ أن هذا الخيار يعمل فقط عند استخدام GitHub Codespaces.** وسيظل عليك إعداد ملف .env إذا كنت تستخدم Docker Desktop بدلًا من ذلك.

## املأ ملف `.env` الملف

دعنا نلقِ نظرة سريعة على أسماء المتغيرات لفهم ما تشير إليه:

| المتغير  | الوصف  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | هذا هو رمز الوصول الخاص بالمستخدم الذي أعددته في ملفك الشخصي |
| OPENAI_API_KEY | هذا هو مفتاح التفويض لاستخدام الخدمة مع نقاط النهاية غير التابعة لـ Azure OpenAI |
| OPENAI_IMAGE_MODEL | تجاوز اختياري لصورة لقطة لمخطط OpenAI المباشر؛ راجع دورة حياته بصورة مستقلة عن Azure |
| AZURE_OPENAI_API_KEY | هذا هو مفتاح التفويض لاستخدام تلك الخدمة |
| AZURE_OPENAI_ENDPOINT | هذه هي نقطة النهاية المنشورة لمورد Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | هذا هو نشر نموذج _إنشاء النصوص_ الخاص بنقطة نهاية النشر |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | هذا هو نشر نموذج _تضمينات النصوص_ الخاص بنقطة نهاية النشر |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | هذا هو اسم نشر منفصل لـ _إنشاء الصور_ يستخدمه الدرس 09 |
| AZURE_INFERENCE_ENDPOINT | هذه هي نقطة النهاية الأساسية لمورد Microsoft Foundry (مثلًا `https://<resource-name>.services.ai.azure.com`)، وتُستخدم مع نماذج Microsoft Foundry. وتُضاف إليها في الأمثلة `/openai/v1/` في نهايتها |
| AZURE_INFERENCE_CREDENTIAL | مفتاح API للمورد في أمثلة Microsoft Foundry القائمة على المفتاح، حيثما كان ذلك مسموحًا فقط |
| AZURE_INFERENCE_AUTH | يقرأ مثال Python المستقل للدرس 06 هذا المفتاح الاختياري فقط: `key` (افتراضي) أو `entra`. ولا يغيّر ذلك دفاتر الملاحظات أو التطبيقات الأخرى. |
| AZURE_INFERENCE_CHAT_MODEL | اسم النشر لتمارين درجة الحرارة وللنص البرمجي المستقل للوصفة في الدرس 06 باستخدام `gpt-6-luna` مع تعطيل الاستدلال |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | اسم نشر التضمينات للدرس 20؛ استخدم النموذج نفسه للمستندات والاستعلامات |
| | |

ملاحظة: تفصل متغيرات نشر Azure OpenAI بين نماذج النصوص والتضمينات والصور. اتبع إرشادات النموذج ودورة حياته الخاصة بكل مهمة عند إعدادها؛ إذ لا يمكن لنشر نصي إنشاء الصور.

## إعداد Azure OpenAI: من المدخل

> **ملاحظة:** أصبحت خدمة Azure OpenAI الآن جزءًا من [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). لا تزال الموارد وعمليات النشر تظهر في مدخل Azure، لكن إدارة النماذج اليومية (مثل عمليات النشر وبيئة الاختبار والمراقبة) تتم الآن في مدخل Foundry بدلًا من «Azure OpenAI Studio» المستقل القديم.

ستجد قيم نقطة نهاية Azure OpenAI ومفتاحه في [مدخل Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) فلنبدأ من هناك.

1. انتقل إلى [مدخل Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. انقر على خيار **المفاتيح ونقطة النهاية** في الشريط الجانبي (في القائمة الموجودة على اليسار).
1. انقر على **إظهار المفاتيح** - من المفترض أن تظهر لك العناصر التالية: KEY 1 وKEY 2 وEndpoint.
1. استخدم قيمة KEY 1 لـ AZURE_OPENAI_API_KEY
1. استخدم قيمة Endpoint لـ AZURE_OPENAI_ENDPOINT

بعد ذلك، نحتاج إلى نقاط نهاية النماذج المحددة التي نشرناها.

1. انقر على خيار **عمليات نشر النماذج** في الشريط الجانبي (في القائمة اليسرى) لمورد Azure OpenAI.
1. في الصفحة الوجهة، انقر على **الانتقال إلى مدخل Microsoft Foundry** (أو **إدارة عمليات النشر**, وفقًا لنوع المورد لديك)

سينقلك هذا إلى مدخل Microsoft Foundry، حيث سنجد القيم الأخرى كما هو موضح أدناه.

## إعداد Azure OpenAI: من مدخل Microsoft Foundry

1. انتقل إلى [مدخل Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **من موردك** كما هو موضح أعلاه.
1. انقر على علامة تبويب **عمليات النشر** في (الشريط الجانبي الأيسر) لعرض النماذج المنشورة حاليًا.
1. إذا لم يكن النموذج المطلوب منشورًا، فاستخدم **نشر نموذج** لنشره من [كتالوج النماذج](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. ستحتاج إلى نموذج _لتوليد النصوص_ استخدم **gpt-6-luna**, الإصدار **2026-09-22**, بعد إكمال فحوصات دورة الحياة أعلاه.
1. ستحتاج إلى نموذج _لتضمين النصوص_ ونوصي باستخدام **text-embedding-3-small**

حدّث الآن متغيرات البيئة لتعكس _اسم النشر_ المستخدم. سيكون عادةً مماثلًا لاسم النموذج، إلا إذا غيّرته صراحةً. لذا، قد يكون لديك مثلًا:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**لا تنسَ حفظ ملف .env عند الانتهاء**. يمكنك الآن الخروج من الملف والعودة إلى إرشادات تشغيل دفتر الملاحظات.

## إعداد OpenAI: من الملف الشخصي

يمكنك العثور على مفتاح OpenAI API في [حساب OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). إذا لم يكن لديك حساب، يمكنك التسجيل وإنشاء مفتاح API. بعد حصولك على المفتاح، يمكنك استخدامه لتعبئة المتغير `OPENAI_API_KEY` في `.env` الملف.

## إعداد Hugging Face: من الملف الشخصي

يمكنك العثور على رمز Hugging Face في ملفك الشخصي ضمن [رموز الوصول](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). لا تنشر هذه الرموز أو تشاركها علنًا. بدلًا من ذلك، أنشئ رمزًا جديدًا لاستخدامه في هذا المشروع وانسخه إلى `.env` الملف ضمن المتغير `HUGGING_FACE_API_KEY` . _ملاحظة:_ من الناحية التقنية، هذا ليس مفتاح API، لكنه يُستخدم للمصادقة؛ لذا نحافظ على اصطلاح التسمية هذا لضمان الاتساق.

## إعداد نماذج Microsoft Foundry: من المدخل

> **ملاحظة:** يوفّر Microsoft Foundry Models كتالوج نماذج متعدد الموفّرين. وقد لا يكون الاستخدام مجانيًا بالضرورة: تحقّق من فوترة الاشتراك وأسعار النماذج والحصص. تستخدم أمثلة الدورة الحالية حزمة OpenAI SDK القياسية عبر نقطة نهاية المورد `/openai/v1/` .

1. انتقل إلى [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) وأنشئ (أو افتح) مشروع Foundry.
1. استعرض [كتالوج النماذج](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) وانشر `gpt-6-luna` الإصدار `2026-09-22` في منطقة ونوع نشر مدعومين.
1. انسخ **عنوان URL الأساسي للمورد** لـ `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`، من دون `/models` أو `/api/projects/...`.
1. للعينة القائمة على مفتاح، احصل على مفتاح المورد فقط إذا كانت مؤسستك تسمح بالمصادقة المحلية باستخدام/المفتاح، واضبط `AZURE_INFERENCE_CREDENTIAL`. إذا كانت المفاتيح معطّلة، فاستخدم العينة أدناه التي لا تتطلب مفتاحًا بدلًا من تغيير إعدادات أمان المورد. وتُضاف في الأمثلة `/openai/v1/`؛ إذ لا يزال كل نموذج يحتاج إلى عملية نشر خاصة به وفحص التوافق.

### الدرس 06: توليد نصوص دون مفتاح

تدعم [عينة الوصفة المستقلة](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
استخدام **Microsoft Entra ID**, الذي يستخدم هويتك بعد تسجيل الدخول بدلًا من مفتاح نموذج
مخزّن. وهذا يتيح متابعة تمرين الوصفة على مورد تكون مفاتيحه
معطّلة. أما `githubmodels-*` العينات الأخرى فلا تزال تتطلب المفاتيح المحددة في توثيقها؛
ولا يؤدي هذا المفتاح إلى نقلها تلقائيًا.

استخدم هوية لديها صلاحية استدعاء النموذج، مثل دور **Cognitive Services
OpenAI User** في نطاق المورد المناسب، واتبع
[مثال الطلب دون مفتاح](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
سجّل الدخول باستخدام `az login` عند الحاجة، ثم حدد اشتراكك. ويجب على المسؤول
معالجة أي نقص في صلاحيات الوصول؛ فهذه العينة لا تنشئ أدوارًا أو موارد أو
عمليات نشر.

في الملف المستثنى من التتبع في المستودع `.env`، اضبط:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

تحدد القيمة الأولى طريقة المصادقة. أما الثانية فعنوان المورد، وليس
عنوان المشروع. والثالثة اسم **نشر موجود**, قد يختلف
عن اسم النموذج في الكتالوج. `AZURE_INFERENCE_CREDENTIAL` يتم تجاهل هذا المتغير في وضع Entra.

أنشئ بيئة Python منفصلة للدرس 06 كما هو موضح في
دليل الإعداد المحلي، ثم نفّذ هذه الأوامر من جذر المستودع:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

تستخدم العينة `AzureCliCredential` وموفّرًا للرموز المميزة القابلة للتجديد من أجل النطاق
`https://cognitiveservices.azure.com/.default` . وتُجري طلبًا واحدًا قابلًا للفوترة إلى
Responses مع حد أقصى مضبوط للمخرجات. أبقِ الإعداد الافتراضي القائم على المفتاح عند استخدام إعداد مفاتيح موجود ومسموح به. وتفشل خيارات المصادقة غير الصالحة
بوضوح بدلًا من الرجوع إلى هوية أخرى.
بشكل صريح بدلًا من الرجوع إلى هوية أخرى.

### الدرس 17: إعداد وكيل دون مفتاح

[الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) يستخدم **نقطة نهاية
المشروع**, وليس عنوان URL الأساسي للمورد المذكور أعلاه. ويتطلب Python 3.12 أو إصدارًا أحدث (أو حزمة .NET 8
SDK)، ونشر نموذج، وهوية Entra لها دور **Foundry User** ،
(أو دور **Azure AI User**) في
النطاق المناسب. ويتطلب إنشاء المورد/والنشر أذونات إضافية.
اتبع [دليل البدء السريع لمورد Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

شغّل `az login`، وحدد اشتراكك، ثم انسخ قيمة
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) الخاصة بالدرس 17 إلى `.env` في مجلد ذلك الدرس:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

ثبّت المتطلبات ذات الإصدارات المحددة للدرس بدلًا من إضافة Agent Framework إلى بيئة الدورة بأكملها. تستخدم الأمثلة
في Python و `AzureCliCredential` في .NET. وبالنسبة إلى التطبيقات المنشورة، أعدّ
`DefaultAzureCredential` هوية مُدارة
بشكل صريح. لا حاجة إلى مفتاح API للنموذج أو بيانات اعتماد GitHub.

## محلية / دون اتصال

يعني الاستدلال على الجهاز أن النموذج يعالج الطلب على حاسوبك بدلًا من إرساله
إلى مورد سحابي. وقد يكون ذلك مفيدًا لاستكشاف نماذج لغوية صغيرة،
لكن تثبيت بيئة تشغيل محلية لا يجعل جميع مهام الدورة
متوافقة معها.

ابدأ بـ [فحص النص للدرس 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
على جهازك المحلي. يحتاج Foundry Local إلى اتصال بالإنترنت لتنزيل النموذج وموفّر
التنفيذ لأول مرة. أما [واجهة سطر الأوامر](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
و [واجهة REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
فما زالتا في مرحلة المعاينة؛ ولم تُحدّد لهما فترة دعم مدتها ستة أشهر.

| هدف الدورة | حالة Foundry Local وفقًا لهذه المراجعة |
| --- | --- |
| توليد نصوص أساسي ومطالبة بسيطة | اجتاز فحص Phi النصي المخزّن مؤقتًا الاختبار عبر واجهة سطر الأوامر وOpenAI Chat Completions؛ وهو مسار اختياري في مرحلة المعاينة فقط. |
| مقارنات درجة الحرارة في الدروس 04/06 | الاستجابة المحلية الواحدة ليست تمرين مقارنة ولا تحققًا من جودة النموذج. ويظل مسار أخذ العينات السحابي GPT-6 منفصلًا. |
| التضمينات وRAG في الدروس 07/08/15/20 | لم يتم التحقق منها محليًا. تحقّق من نموذج تضمين فعلي وأعِد إنشاء جميع المتجهات المخزنة؛ فدعم توليد النصوص غير كافٍ. |
| توليد الصور/وتحريرها في الدرس 09 | لم يتم التحقق من مختبر مكافئ لتوليد الصور محليًا. إن إدخال صورة إلى نموذج للرؤية لا يعني توليد صورة. |
| أدوات الدوال والوكلاء المستضافون في الدروس 11/17 | لم يتم التحقق منها محليًا. إن علامة `supportsToolCalling` في الكتالوج `mistral-nemo-12b-instruct-generic-cpu:1` لا تثبت أن استدعاءات الأدوات تعمل. في هذه المراجعة، كانت تلك العلامة موجودة، لكن Foundry Local أعاد خطأ في الخادم عندما تضمّن الطلب أداة دالة. ولم ينجح أي اختبار لحلقة أدوات محلية أو خدمة مستضافة أو إدارة حالة. |
| الضبط الدقيق الخاضع للإشراف (SFT) في الدرس 18 | لا يتوفر في فحص النص المحلي؛ فلا تستبدل التدريب بالاستدلال. |
| توليد Mistral في الدرس 20 | أجاب الإصدار `mistral-nemo-12b-instruct-generic-cpu:1` الذي تم تنزيله (بحجم 7 GB تقريبًا) عن مطالبة قصيرة واحدة وترجمة إسبانية واحدة. وفشل طلب استخدام أداة الدالة. ولا يمكن لهذه الفحوصات اعتماد مقارنة Large/وSmall أو تمرين RAG. |
| أدوات Meta/والرؤية في الدرس 21 | لم يُعثر على أي إدخال لـ Meta/Llama في كتالوج Foundry Local الذي تم فحصه. ولا ندّعي وجود بديل في Foundry Local. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) هي بيئة تشغيل محلية منفصلة
نوقشت في الدرس 19. ويلزم التحقق من دعم نماذجها ودورة حياتها بصورة مستقلة
؛ فهي ليست بديلًا معتمدًا تلقائيًا لمختبرات Foundry المحظورة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->