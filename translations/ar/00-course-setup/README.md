# البدء باستخدام هذه الدورة

يسعدنا جدًا أن تبدأ هذه الدورة ونرى ما ستلهمك لبنائه باستخدام الذكاء الاصطناعي التوليدي!

لضمان نجاحك، توضح هذه الصفحة خطوات الإعداد والمتطلبات التقنية ومكان الحصول على المساعدة عند الحاجة.

## خطوات الإعداد

لبدء هذه الدورة، ستحتاج إلى إكمال الخطوات التالية.

اختر أولًا المكان الذي سيعمل فيه **النموذج** . تشغيل Python على حاسوبك المحمول لا
يجعل الدرس متاحًا دون اتصال تلقائيًا: فالعينات السحابية لا تزال ترسل الطلبات إلى
الموفر الذي تم ضبطه. راجع [دليل الموفر ودورة الحياة](./03-providers.md?WT.mc_id=academic-105485-koreyst)
قبل اختيار نموذج أو الدفع مقابل نشره.

| هدفك | نقطة البداية |
| --- | --- |
| استخدام نماذج Microsoft Foundry السحابية | اتبع [إعداد الموفر السحابي](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). يحتاج كل نموذج إلى نشر وطريقة مصادقة مسموح بها والتحقق من دورة الحياة. |
| استخدام مورد Foundry مع تعطيل مفاتيح API | استخدم [عينة Python بلا مفاتيح للدرس 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) أو إعداد الدرس 17 الخاص به. تحتاج العينات الأخرى المعتمدة على المفاتيح إلى تعديل؛ فتسجيل الدخول عبر CLI وحده لا يغيّر طريقة المصادقة فيها. |
| فحص نموذج تم تنزيله على جهازك | اتبع [تشخيص النصوص في Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). هذا فحص معاينة اختياري، وليس بديلًا معتمدًا لمدة ستة أشهر لمختبرات السحابة. شغّله مباشرةً خارج Codespaces. |

### 1. أنشئ تفرعًا لهذا المستودع

[أنشئ تفرعًا لهذا المستودع بالكامل](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) إلى حسابك على GitHub لتتمكن من تغيير أي تعليمات برمجية وإكمال التحديات. يمكنك أيضًا [إضافة نجمة إلى (🌟) هذا المستودع](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) لتسهيل العثور عليه وعلى المستودعات ذات الصلة.

### 2. أنشئ مساحة تعليمات برمجية

لتجنب أي مشكلات في التبعيات عند تشغيل التعليمات البرمجية، نوصي بتشغيل هذه الدورة في [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

في التفرع الخاص بك: **Code -> Codespaces -> New on main**

![مربع حوار يعرض أزرارًا لإنشاء مساحة تعليمات برمجية](../../../translated_images/ar/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 أضف سرًا لأمثلة OpenAI

1. ⚙️ أيقونة الترس -> Command Pallete-> Codespaces : Manage user secret -> أضف سرًا جديدًا.
2. الاسم OPENAI_API_KEY، ألصق مفتاحك، ثم احفظ.

بالنسبة إلى [الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)، تخطَّ خطوة مفتاح API هذه. تستخدم عينتا Python و.NET فيه تسجيل الدخول باستخدام Microsoft Entra ID ومشروع Foundry. اتبع إعداد التبعيات والبيئة الخاص بالدرس، بما في ذلك Python 3.12 أو إصدار أحدث (يوصى بالإصدار 3.14.11) أو .NET 8 SDK أو إصدار أحدث.

### 3. ما الخطوة التالية؟

| أريد أن…          | انتقل إلى…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ابدأ الدرس 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| اعمل دون اتصال        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| إعداد موفر LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| التعرّف إلى متعلمين آخرين | [انضم إلى Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## استكشاف الأخطاء وإصلاحها


| العَرَض                                   | الحل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| توقف إنشاء الحاوية > 10 دقائق            | **Codespaces ➜ «إعادة إنشاء الحاوية”**                            |
| `python: command not found`               | لم يتم إرفاق Terminal؛ انقر على **+** ➜ *bash*                    |
| `401 Unauthorized` من OpenAI            | خطأ / منتهي الصلاحية `OPENAI_API_KEY`                                |
| يعرض VS Code «جارٍ تحميل الحاوية التطويرية…»   | حدّث علامة تبويب المتصفح — تفقد Codespaces الاتصال أحيانًا   |
| نواة Notebook مفقودة                   | قائمة Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   الأنظمة المستندة إلى Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **حرّر `.env` الملف**: افتح `.env` الملف في محرر نصوص (مثل VS Code أو Notepad++ أو أي محرر آخر). أضف الأسطر التالية إلى الملف، واستبدل العناصر النائبة بعنوان نقطة نهاية Microsoft Foundry Models ومفتاحه الفعليين (راجع [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) لمعرفة كيفية الحصول عليهما):

   > **ملاحظة:** استخدم [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) للنماذج المستضافة. [الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) يستخدم Microsoft Entra ID بدلًا من مفاتيح API الخاصة بالنموذج؛ اتبع خطوات الإعداد الخاصة بالدرس.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **احفظ الملف**: احفظ التغييرات وأغلق محرر النصوص.

5. **ثبّت `python-dotenv`**: إذا لم تكن قد فعلت ذلك من قبل، فستحتاج إلى تثبيت حزمة `python-dotenv` لتحميل متغيرات البيئة من ملف `.env` إلى تطبيق Python. يمكنك تثبيتها باستخدام `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **تحميل متغيرات البيئة في برنامج Python النصي**: في برنامج Python النصي، استخدم حزمة `python-dotenv` لتحميل متغيرات البيئة من ملف `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

هذا كل شيء! لقد أنشأت بنجاح ملف `.env` وأضفت بيانات اعتماد Microsoft Foundry Models وحمّلتها إلى تطبيق Python.

## كيفية التشغيل محليًا على حاسوبك

لتشغيل أمثلة Python محليًا، [ثبّت Python 3.14.11](https://www.python.org/downloads/release/python-31411/) واتبع [دليل الإعداد المحلي](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). الحد الأدنى المطلوب للدورة هو Python 3.12. للدرس 17 تبعياته الخاصة؛ ويتطلب بديله باستخدام .NET الإصدار 8 من .NET SDK أو إصدارًا أحدث.

ثم لاستخدام المستودع، عليك استنساخه:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

بعد تنزيل كل شيء، يمكنك البدء!

## خطوات اختيارية

### تثبيت Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) هو مثبّت خفيف لتثبيت [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)وPython وبعض الحزم أيضًا.
Conda هو مدير حزم يسهّل إعداد بيئات Python [**الافتراضية**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) والتبديل بينها وبين الحزم. كما أنه مفيد لتثبيت الحزم غير المتاحة عبر `pip`.

يمكنك اتباع [دليل تثبيت MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) لإعداده.

بعد تثبيت Miniconda، عليك استنساخ المستودع [المستودع](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (إذا لم تكن قد فعلت ذلك من قبل)

استخدم ملف `.devcontainer/environment.yml` المرفق. فهو يختار أحدث إصدار من Python
3.14 المتاح في قناة `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

قد تتأخر إصدارات Conda عن Python.org. لاستخدام إصدار Python 3.14.11 المحدد،
اتبع خيار Python الأصلي في [دليل الإعداد المحلي](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
بالنسبة إلى الدرس الذي له ملف متطلبات خاص به، أنشئ بيئة منفصلة و
ثبّت تلك المتطلبات بدلًا من خلط حزم SDK.

بعد ذلك، يمكنك إنشاء بيئة Conda بتشغيل الأوامر أدناه في سطر الأوامر/Terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

راجع [دليل بيئات Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) إذا واجهت أي مشكلات.

### استخدام Visual Studio Code مع امتداد دعم Python

نوصي باستخدام محرر [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) مع تثبيت [امتداد دعم Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) لهذه الدورة. لكن ذلك توصية أكثر منه متطلبًا أساسيًا

> **ملاحظة**: عند فتح مستودع الدورة في VS Code، يمكنك إعداد المشروع داخل حاوية. ويرجع ذلك إلى [الدليل الخاص `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) الموجود في مستودع الدورة. سنتناول ذلك لاحقًا.

> **ملاحظة**: بمجرد استنساخ الدليل وفتحه في VS Code، سيقترح تلقائيًا تثبيت امتداد دعم Python.

> **ملاحظة**: إذا اقترح VS Code إعادة فتح المستودع في حاوية، فارفض الطلب لاستخدام إصدار Python المثبّت محليًا.

### استخدام Jupyter في المتصفح

يمكنك أيضًا العمل على المشروع باستخدام بيئة [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) مباشرةً في متصفحك. يوفر كل من Jupyter التقليدي و [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) بيئة تطوير مريحة جدًا تتضمن ميزات مثل الإكمال التلقائي وتمييز التعليمات البرمجية وغيرها.

لبدء Jupyter محليًا، انتقل إلى/سطر الأوامر، وانتقل إلى دليل الدورة، ثم نفّذ:

```bash
jupyter notebook
```

أو

```bash
jupyterhub
```

سيؤدي ذلك إلى بدء مثيل Jupyter، وسيظهر عنوان URL للوصول إليه في نافذة سطر الأوامر.

بعد الوصول إلى عنوان URL، ستظهر لك خطة الدورة وستتمكن من الانتقال إلى أي `*.ipynb` ملف. على سبيل المثال، `08-building-search-applications/python/oai-solution.ipynb`.

### التشغيل في حاوية

بديلًا عن إعداد كل شيء على حاسوبك أو في Codespace، يمكنك استخدام [حاوية](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). يتيح الدليل الخاص `.devcontainer` الموجود في مستودع الدورة لـ VS Code إعداد المشروع داخل حاوية. ويتطلب ذلك، خارج Codespaces، تثبيت Docker، وبصراحة يتطلب بعض الجهد؛ لذا نوصي به فقط لمن لديهم خبرة في العمل مع الحاويات.

من أفضل الطرق للحفاظ على أمان مفاتيح API عند استخدام GitHub Codespaces هي استخدام أسرار Codespace. يُرجى اتباع [دليل إدارة أسرار Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) لمعرفة المزيد.


## الدروس والمتطلبات التقنية

تتضمن الدورة دروس «تعلّم» تشرح مفاهيم الذكاء الاصطناعي التوليدي ودروس «أنشئ» تتضمن أمثلة عملية للتعليمات البرمجية بكل من **Python** و **TypeScript** حيثما أمكن.

تستخدم دروس برمجية كثيرة Azure OpenAI في Microsoft Foundry. تحتاج إلى
اشتراك Azure، ونشر نموذج مؤهل، وطريقة المصادقة التي تدعمها
العينة. يختلف الوصول إلى النماذج والمنطقة والحصة ودورة الحياة. اتبع
[إعداد الموفر](./03-providers.md?WT.mc_id=academic-105485-koreyst) بدلًا من
افتراض أن كل مورد يسمح بمفاتيح API أو أن كل نموذج في الكتالوج قابل للنشر.

يتضمن كل درس برمجي أيضًا ملف `README.md` يمكنك من خلاله مشاهدة التعليمات البرمجية والمخرجات دون تشغيل أي شيء.

## استخدام خدمة Azure OpenAI لأول مرة

إذا كانت هذه أول مرة تستخدم فيها خدمة Azure OpenAI، فيُرجى اتباع هذا الدليل لمعرفة كيفية [إنشاء مورد Azure OpenAI Service ونشره.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## استخدام OpenAI API لأول مرة

إذا كانت هذه أول مرة تستخدم فيها OpenAI API، فيُرجى اتباع الدليل لمعرفة كيفية [إنشاء الواجهة واستخدامها.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## تعرّف إلى متعلمين آخرين

أنشأنا قنوات في خادم [مجتمع AI الرسمي على Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) للتعرّف إلى متعلمين آخرين. وهذه طريقة رائعة للتواصل مع رواد الأعمال والبنّائين والطلاب ذوي الاهتمامات المشتركة، وكل من يسعى إلى تطوير مهاراته في الذكاء الاصطناعي التوليدي.

[![انضم إلى قناة Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

سيكون فريق المشروع أيضًا على خادم Discord هذا لمساعدة المتعلمين.

## ساهم

هذه الدورة مبادرة مفتوحة المصدر. إذا لاحظت مجالات للتحسين أو مشكلات، فيُرجى إنشاء [طلب سحب](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) أو تسجيل [مشكلة على GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

سيتابع فريق المشروع جميع المساهمات. إن المساهمة في المشاريع مفتوحة المصدر طريقة رائعة لبناء مسيرتك المهنية في مجال الذكاء الاصطناعي التوليدي.

تتطلب معظم المساهمات موافقتك على اتفاقية ترخيص المساهمين (CLA) التي تقرّ فيها بأن لديك الحق في منحنا حقوق استخدام مساهمتك، وأنك تمنحنا هذه الحقوق فعلًا. للتفاصيل، تفضّل بزيارة [موقع CLA، اتفاقية ترخيص المساهمين](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

مهم: عند ترجمة نصوص هذا المستودع، يُرجى عدم استخدام الترجمة الآلية. سنتحقق من الترجمات عبر المجتمع، لذا لا تتطوع للترجمة إلا إلى اللغات التي تتقنها.

عند إرسال طلب سحب، سيحدد روبوت CLA تلقائيًا ما إذا كان عليك تقديم اتفاقية CLA، وسيضع علامة مناسبة على طلب السحب (مثلًا، تسمية أو تعليق). ما عليك سوى اتباع التعليمات التي يقدمها الروبوت. ستحتاج إلى فعل ذلك مرة واحدة فقط في جميع المستودعات التي تستخدم اتفاقية CLA الخاصة بنا.

اعتمد هذا المشروع [مدونة قواعد السلوك للمصدر المفتوح من Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). لمزيد من المعلومات، اقرأ الأسئلة الشائعة حول مدونة قواعد السلوك أو تواصل مع [راسل opencode عبر البريد الإلكتروني](mailto:opencode@microsoft.com) لطرح أي أسئلة أو تعليقات إضافية.

## هيا نبدأ

والآن بعد أن أكملت الخطوات اللازمة لإتمام هذه الدورة، فلنبدأ بالحصول على [مقدمة عن الذكاء الاصطناعي التوليدي ونماذج اللغة الكبيرة](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->