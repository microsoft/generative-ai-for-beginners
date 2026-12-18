# البدء بهذه الدورة

يسعدنا جدًا أن تبدأ هذه الدورة ونرى ما الذي ستلهمك لتبنيه باستخدام الذكاء الاصطناعي التوليدي!

لضمان نجاحك، توضح هذه الصفحة خطوات الإعداد والمتطلبات التقنية ومكان الحصول على المساعدة عند الحاجة.

## خطوات الإعداد

لبدء هذه الدورة، ستحتاج إلى إكمال الخطوات التالية.

### 1. أنشئ نسخة متفرعة من هذا المستودع

[أنشئ نسخة متفرعة من المستودع بالكامل](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) إلى حسابك على GitHub لتتمكن من تغيير أي شيفرة وإكمال التحديات. ويمكنك أيضًا [إضافة نجمة إلى (🌟) هذا المستودع](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) لتسهيل العثور عليه وعلى المستودعات المرتبطة به.

### 2. أنشئ مساحة Codespace

لتجنب أي مشكلات في التبعيات عند تشغيل الشيفرة، نوصي بتشغيل هذه الدورة في [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

في نسختك المتفرعة: **Code -> Codespaces -> New on main**

![مربع حوار يعرض أزرارًا لإنشاء مساحة Codespace](../../../translated_images/ar/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 أضف سرًا لأمثلة OpenAI

1. ⚙️ أيقونة الترس -> Command Pallete-> Codespaces : Manage user secret -> أضف سرًا جديدًا.
2. الاسم OPENAI_API_KEY، ثم الصق مفتاحك واضغط على Save.

بالنسبة إلى [الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)تخطَّ خطوة مفتاح API هذه. تستخدم عينتا Python و.NET فيه تسجيل الدخول باستخدام Microsoft Entra ID مع مشروع Foundry. اتبع إعداد التبعيات والبيئة الخاص بالدرس، بما في ذلك Python 3.12 أو إصدار أحدث (يُوصى بالإصدار 3.14.11) أو حزمة تطوير .NET 8 SDK أو إصدار أحدث.

### 3. ما الخطوة التالية؟

| أريد أن…          | انتقل إلى…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| ابدأ الدرس 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| اعمل دون اتصال        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| إعداد موفّر LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| تعرّف على متعلمين آخرين | [انضم إلى Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## استكشاف الأخطاء وإصلاحها


| العَرَض                                   | الحل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| تعطّل إنشاء الحاوية > 10 دقائق            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | لم تُرفق نافذة Terminal؛ انقر على **+** ➜ *bash*                    |
| `401 Unauthorized` من OpenAI            | خطأ / منتهي الصلاحية `OPENAI_API_KEY`                                |
| يعرض VS Code الرسالة “Dev container mounting…”   | حدّث علامة تبويب المتصفح—فقد يفقد Codespaces الاتصال أحيانًا   |
| نواة Notebook غير موجودة                   | قائمة Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   الأنظمة المستندة إلى Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **حرّر `.env` الملف**: افتح `.env` الملف في محرر نصوص (مثل VS Code أو Notepad++ أو أي محرر آخر). أضف الأسطر التالية إلى الملف، واستبدل العناصر النائبة بعنوان نقطة النهاية ومفتاح Microsoft Foundry Models الفعليين (اطّلع على [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) لمعرفة كيفية الحصول عليها):

   > **ملاحظة:** استخدم [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) للنماذج المستضافة. [الدرس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) يستخدم Microsoft Entra ID بدلًا من مفاتيح API الخاصة بالنماذج؛ اتبع تعليمات الإعداد الخاصة بالدرس.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **احفظ الملف**: احفظ التغييرات وأغلق محرر النصوص.

5. **ثبّت `python-dotenv`**: إذا لم تكن قد ثبّتَّه بعد، فستحتاج إلى تثبيت حزمة `python-dotenv` لتحميل متغيرات البيئة من الملف `.env` في تطبيق Python. يمكنك تثبيتها باستخدام `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **حمّل متغيرات البيئة في نص Python البرمجي**: في نص Python البرمجي، استخدم الحزمة `python-dotenv` لتحميل متغيرات البيئة من الملف `.env` :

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

هذا كل شيء! لقد أنشأت بنجاح ملف `.env` ، وأضفت بيانات اعتماد Microsoft Foundry Models، وحمّلتها إلى تطبيق Python.

## كيفية التشغيل محليًا على جهاز الكمبيوتر

لتشغيل أمثلة Python محليًا، [ثبّت Python 3.14.11](https://www.python.org/downloads/release/python-31411/) واتبع [دليل الإعداد المحلي](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). الحد الأدنى المطلوب للدورة هو Python 3.12. للدرس 17 تبعياته الخاصة؛ ويتطلب بديله باستخدام .NET حزمة تطوير .NET 8 SDK أو إصدارًا أحدث.

ثم لاستخدام المستودع، عليك استنساخه:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

بعد تنزيل كل شيء، يمكنك البدء!

## خطوات اختيارية

### تثبيت Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) مثبّت خفيف لتثبيت [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)وPython وبعض الحزم الأخرى.
Conda هو مدير حزم يسهّل إعداد بيئات Python مختلفة والتبديل بينها [**الافتراضية**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) والحزم. كما أنه مفيد لتثبيت الحزم غير المتاحة عبر `pip`.

يمكنك اتباع [دليل تثبيت MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) لإعداده.

بعد تثبيت Miniconda، عليك استنساخ المستودع [المستودع](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (إذا لم تكن قد فعلت ذلك بالفعل)

استخدم الملف `.devcontainer/environment.yml` المرفق. فهو يحدد أحدث إصدار من Python
3.14 متاح في قناة `defaults` Conda:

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
بالنسبة إلى درس له ملف متطلبات خاص به، أنشئ بيئة منفصلة و
ثبّت تلك المتطلبات بدلًا من خلط حزم SDK.

بعد إتمام ذلك، يمكنك إنشاء بيئة Conda بتشغيل الأوامر أدناه في سطر الأوامر/الطرفية

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ارجع إلى [دليل بيئات Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) إذا واجهت أي مشكلات.

### استخدام Visual Studio Code مع ملحق دعم Python

نوصي باستخدام محرر [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) مع تثبيت ملحق [دعم Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) لهذه الدورة. لكن هذه توصية وليست متطلبًا إلزاميًا

> **ملاحظة**: عند فتح مستودع الدورة في VS Code، سيظهر لك خيار إعداد المشروع داخل حاوية. ويرجع ذلك إلى [المجلد الخاص `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) الموجود ضمن مستودع الدورة. سنتناول ذلك لاحقًا.

> **ملاحظة**: بعد استنساخ المجلد وفتحه في VS Code، سيقترح تلقائيًا تثبيت ملحق دعم Python.

> **ملاحظة**: إذا اقترح VS Code إعادة فتح المستودع في حاوية، فارفض هذا الطلب لاستخدام إصدار Python المثبّت محليًا.

### استخدام Jupyter في المتصفح

يمكنك أيضًا العمل على المشروع باستخدام بيئة [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) مباشرةً في متصفحك. ويوفر كل من Jupyter التقليدي و [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) بيئة تطوير مريحة للغاية، بميزات مثل الإكمال التلقائي وتمييز الشيفرة وغيرها.

لبدء Jupyter محليًا، انتقل إلى الطرفية/وسطر الأوامر، وانتقل إلى مجلد الدورة، ثم نفّذ:

```bash
jupyter notebook
```

أو

```bash
jupyterhub
```

سيؤدي هذا إلى بدء نسخة من Jupyter، وسيظهر عنوان URL للوصول إليها في نافذة سطر الأوامر.

بعد فتح عنوان URL، ينبغي أن ترى مخطط الدورة وتتمكن من الانتقال إلى أي `*.ipynb` ملف. على سبيل المثال، `08-building-search-applications/python/oai-solution.ipynb`.

### التشغيل في حاوية

بديلًا عن إعداد كل شيء على جهاز الكمبيوتر أو في Codespace، يمكنك استخدام [حاوية](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). يتيح المجلد الخاص `.devcontainer` ضمن مستودع الدورة لـ VS Code إعداد المشروع داخل حاوية. ويتطلب ذلك، خارج Codespaces، تثبيت Docker، وبصراحة يتطلب الأمر بعض العمل؛ لذا نوصي به فقط لمن لديهم خبرة في العمل مع الحاويات.

من أفضل الطرق للحفاظ على أمان مفاتيح API عند استخدام GitHub Codespaces الاستعانة بأسرار Codespace. يُرجى اتباع [دليل إدارة أسرار Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) لمعرفة المزيد.


## الدروس والمتطلبات التقنية

تتضمن الدورة دروس «تعلّم» تشرح مفاهيم الذكاء الاصطناعي التوليدي، ودروس «أنشئ» تتضمن أمثلة برمجية عملية بكل من **Python** و **TypeScript** حيثما أمكن.

في دروس البرمجة، نستخدم Azure OpenAI في Microsoft Foundry. ستحتاج إلى اشتراك Azure ومفتاح API. الوصول متاح للجميع دون الحاجة إلى تقديم طلب، لذا يمكنك [إنشاء مورد Microsoft Foundry ونشر نموذج](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) للحصول على نقطة النهاية والمفتاح.

يتضمن كل درس برمجي أيضًا ملفًا `README.md` يمكنك من خلاله الاطلاع على الشيفرة والمخرجات دون تشغيل أي شيء.

## استخدام خدمة Azure OpenAI للمرة الأولى

إذا كانت هذه هي المرة الأولى التي تستخدم فيها خدمة Azure OpenAI، فيُرجى اتباع هذا الدليل لمعرفة كيفية [إنشاء مورد Azure OpenAI Service ونشره.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## استخدام OpenAI API للمرة الأولى

إذا كانت هذه هي المرة الأولى التي تستخدم فيها OpenAI API، فيُرجى اتباع الدليل لمعرفة كيفية [إنشاء الواجهة واستخدامها.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## تعرّف على متعلمين آخرين

أنشأنا قنوات في خادم Discord الرسمي الخاص بـ [مجتمع الذكاء الاصطناعي](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) للتواصل مع متعلمين آخرين. وهذه طريقة رائعة للتواصل مع رواد الأعمال والمطورين والطلاب وغيرهم ممن يسعون إلى تطوير مهاراتهم في الذكاء الاصطناعي التوليدي.

[![انضم إلى قناة Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

وسيكون فريق المشروع موجودًا أيضًا على خادم Discord هذا لمساعدة المتعلمين.

## المساهمة

هذه الدورة مبادرة مفتوحة المصدر. إذا لاحظت جوانب تحتاج إلى تحسين أو مشكلات، فيُرجى إنشاء [طلب سحب](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) أو الإبلاغ عن [مشكلة على GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

سيتابع فريق المشروع جميع المساهمات. وتُعد المساهمة في المشاريع مفتوحة المصدر طريقة رائعة لبناء مسيرتك المهنية في مجال الذكاء الاصطناعي التوليدي.

تتطلب معظم المساهمات موافقتك على اتفاقية ترخيص المساهم (CLA) التي تقرّ فيها بأن لديك الحق في منحنا حقوق استخدام مساهمتك، وأنك تمنحنا هذه الحقوق بالفعل. للتفاصيل، تفضل بزيارة [موقع اتفاقية ترخيص المساهم CLA](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

مهم: عند ترجمة نصوص هذا المستودع، يُرجى التأكد من عدم استخدام الترجمة الآلية. سنتحقق من الترجمات بمساعدة المجتمع، لذا يُرجى التطوع للترجمة إلى اللغات التي تتقنها فقط.

عند تقديم طلب سحب، سيحدد روبوت CLA تلقائيًا ما إذا كان عليك تقديم اتفاقية CLA، وسيضيف العلامات المناسبة إلى طلب السحب (مثل تسمية أو تعليق). ما عليك سوى اتباع التعليمات التي يقدمها الروبوت. لن تحتاج إلى القيام بذلك إلا مرة واحدة في جميع المستودعات التي تستخدم اتفاقية CLA الخاصة بنا.

اعتمد هذا المشروع [مدونة قواعد السلوك للمصدر المفتوح من Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). لمزيد من المعلومات، اقرأ الأسئلة الشائعة حول مدونة قواعد السلوك أو تواصل مع [راسل opencode](mailto:opencode@microsoft.com) إذا كانت لديك أسئلة أو تعليقات إضافية.

## هيا بنا نبدأ

بعد إكمال الخطوات اللازمة لهذه الدورة، لنبدأ بالتعرّف على [الذكاء الاصطناعي التوليدي ونماذج اللغة الكبيرة LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->