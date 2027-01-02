# إنشاء تطبيقات توليد النصوص

[![إنشاء تطبيقات توليد النصوص](../../../translated_images/ar/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

لقد رأيت حتى الآن في هذا المنهج مفاهيم أساسية مثل المطالبات، بل وتخصصًا كاملًا يُسمى «هندسة المطالبات». تدعم العديد من الأدوات التي يمكنك التفاعل معها، مثل ChatGPT وOffice 365 وMicrosoft Power Platform وغيرها، استخدام المطالبات لإنجاز المهام.

لكي تضيف تجربة كهذه إلى تطبيق، عليك فهم مفاهيم مثل المطالبات والإكمالات، واختيار مكتبة للعمل بها. وهذا بالضبط ما ستتعلمه في هذا الفصل.

## مقدمة

في هذا الفصل، ستتعلم ما يلي:

- التعرف على مكتبة openai ومفاهيمها الأساسية.
- إنشاء تطبيق لتوليد النصوص باستخدام openai.
- فهم كيفية استخدام مفاهيم مثل المطالبة ودرجة الحرارة والرموز لإنشاء تطبيق لتوليد النصوص.

## أهداف التعلم

في نهاية هذا الدرس، ستكون قادرًا على:

- شرح ماهية تطبيق توليد النصوص.
- إنشاء تطبيق لتوليد النصوص باستخدام openai.
- تهيئة تطبيقك لاستخدام عدد أكبر أو أقل من الرموز، وكذلك تغيير درجة الحرارة للحصول على مخرجات متنوعة.

## ما تطبيق توليد النصوص؟

عادةً ما يكون للتطبيق الذي تنشئه نوع من الواجهات، مثل ما يلي:

- قائمة على الأوامر. تطبيقات وحدة التحكم هي تطبيقات نموذجية تكتب فيها أمرًا فينفذ مهمة. على سبيل المثال، `git` هو تطبيق قائم على الأوامر.
- واجهة المستخدم (UI). تحتوي بعض التطبيقات على واجهات مستخدم رسومية (GUIs) حيث تنقر على الأزرار، وتدخل النصوص، وتحدد الخيارات، وغير ذلك.

### محدودية تطبيقات وحدة التحكم وتطبيقات واجهة المستخدم

قارن ذلك بتطبيق قائم على الأوامر تكتب فيه أمرًا:

- **محدود**. لا يمكنك كتابة أي أمر تريده، بل الأوامر التي يدعمها التطبيق فقط.
- **خاص بلغة معينة**. تدعم بعض التطبيقات لغات عديدة، لكن التطبيق يُبنى افتراضيًا بلغة محددة، حتى إن أمكنك إضافة دعم لغات أخرى.

### فوائد تطبيقات توليد النصوص

فما الذي يميز تطبيق توليد النصوص؟

في تطبيق توليد النصوص، تتمتع بمرونة أكبر، إذ لا تقتصر على مجموعة من الأوامر أو لغة إدخال محددة. وبدلًا من ذلك، يمكنك التفاعل مع التطبيق باستخدام اللغة الطبيعية. ومن الفوائد الأخرى أنك تتفاعل بالفعل مع مصدر بيانات دُرّب على مجموعة ضخمة من المعلومات، في حين قد يقتصر التطبيق التقليدي على ما يوجد في قاعدة البيانات.

### ما الذي يمكنني إنشاؤه باستخدام تطبيق لتوليد النصوص؟

هناك أشياء كثيرة يمكنك إنشاؤها. على سبيل المثال:

- **روبوت محادثة**. قد يكون روبوت المحادثة الذي يجيب عن أسئلة حول موضوعات مثل شركتك ومنتجاتها خيارًا مناسبًا.
- **مساعد**. تتفوق نماذج اللغة الكبيرة (LLMs) في مهام مثل تلخيص النصوص واستخلاص الرؤى منها وإنشاء نصوص مثل السير الذاتية وغيرها.
- **مساعد برمجي**. بحسب نموذج اللغة الذي تستخدمه، يمكنك إنشاء مساعد برمجي يساعدك على كتابة التعليمات البرمجية. على سبيل المثال، يمكنك استخدام منتج مثل GitHub Copilot وكذلك ChatGPT لمساعدتك في كتابة التعليمات البرمجية.

## كيف أبدأ؟

حسنًا، عليك إيجاد طريقة للتكامل مع نموذج لغة كبير (LLM)، وهو ما يتضمن عادةً النهجين التاليين:

- استخدام API. هنا تنشئ طلبات ويب تتضمن مطالبتك وتتلقى النص المُنشأ.
- استخدام مكتبة. تساعد المكتبات على تغليف استدعاءات API وتسهيل استخدامها.

بالنسبة إلى Microsoft Foundry، اتبع [إعداد الموفّر ودورة الحياة](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
قبل النشر. وتدعم [عيّنة الوصفة المستقلة لـ Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
استخدام مفتاح مورد مسموح به أو [المصادقة بدون مفتاح باستخدام Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
ينطبق تبديل المصادقة هذا على هذا البرنامج النصي فقط؛ أما دفاتر الملاحظات وأمثلة
TypeScript فتحتفظ بإعدادها الموثّق المعتمد على المفتاح.

## المكتبات/SDKs

توجد بعض المكتبات المعروفة للعمل مع نماذج اللغة الكبيرة (LLMs)، مثل:

- **openai**, تسهّل هذه المكتبة الاتصال بنموذجك وإرسال المطالبات إليه.

وهناك أيضًا مكتبات تعمل على مستوى أعلى، مثل:

- **Langchain**. تُعد Langchain معروفة وتدعم Python.
- **Semantic Kernel**. Semantic Kernel مكتبة من Microsoft تدعم اللغات C#, وPython، وJava.

## أول تطبيق باستخدام openai

لنرَ كيف يمكننا إنشاء أول تطبيق لنا، وما المكتبات التي نحتاج إليها، وما المقدار المطلوب، وما إلى ذلك.

### تثبيت openai

توجد العديد من المكتبات للتفاعل مع OpenAI أو Azure OpenAI. ويمكن أيضًا استخدام لغات برمجة عديدة مثل C#, وPython، وJavaScript، وJava، وغيرها. اخترنا استخدام مكتبة `openai` Python، لذا سنستخدم `pip` لتثبيتها.

```bash
pip install openai
```

### إنشاء مورد

عليك تنفيذ الخطوات التالية:

- إنشاء حساب على Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- الحصول على إمكانية الوصول إلى Azure OpenAI. انتقل إلى [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) واطلب الوصول.

  > [!NOTE]
  > وقت كتابة هذا المحتوى، يلزمك التقدم بطلب للحصول على إمكانية الوصول إلى Azure OpenAI.

- تثبيت Python <https://www.python.org/>
- إنشاء مورد Azure OpenAI Service. راجع هذا الدليل لمعرفة كيفية [إنشاء مورد](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### تحديد مفتاح API ونقطة النهاية

في هذه المرحلة، عليك إخبار مكتبة `openai` بمفتاح API الذي ستستخدمه. للعثور على مفتاح API، انتقل إلى قسم «Keys and Endpoint» في مورد Azure OpenAI وانسخ قيمة «Key 1».

![شفرة مورد Keys and Endpoint في مدخل Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

بعد نسخ هذه المعلومات، لنوجّه المكتبات إلى استخدامها.

> [!NOTE]
> من الأفضل فصل مفتاح API عن التعليمات البرمجية. ويمكنك فعل ذلك باستخدام متغيرات البيئة.
>
> - اضبط متغير البيئة `OPENAI_API_KEY` على قيمة مفتاح API.
>   `export OPENAI_API_KEY='sk-...'`

### إعداد تهيئة Azure

إذا كنت تستخدم Azure OpenAI (الذي أصبح الآن جزءًا من Microsoft Foundry)، فإليك كيفية إعداد التهيئة. نستخدم عميل `OpenAI` القياسي الموجّه إلى نقطة نهاية Azure OpenAI `/openai/v1/` ، وهو يعمل مع Responses API ولا يحتاج إلى `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

في الأعلى، نضبط ما يلي:

- `api_key`، وهو مفتاح API الذي تجده في مدخل Azure أو مدخل Microsoft Foundry.
- `base_url`، وهي نقطة نهاية مورد Foundry مع إضافة `/openai/v1/` إليها. تعمل نقطة النهاية المستقرة v1 مع OpenAI وAzure OpenAI دون الحاجة إلى `api_version` الإدارة.

> [!NOTE] > `os.environ` يقرأ متغيرات البيئة. ويمكنك استخدامه لقراءة متغيرات بيئة مثل `AZURE_OPENAI_API_KEY` و `AZURE_OPENAI_ENDPOINT`. اضبط متغيرات البيئة هذه في الوحدة الطرفية أو باستخدام مكتبة مثل `dotenv`.

## توليد النص

تتمثل طريقة توليد النص في استخدام Responses API عبر الطريقة `responses.create` . إليك مثالًا:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

في التعليمات البرمجية أعلاه، ننشئ استجابة ونمرر النموذج الذي نريد استخدامه والمطالبة. ثم نطبع النص المُنشأ باستخدام `response.output_text`.

### المحادثات متعددة الأدوار

تناسب Responses API توليد النص في دور واحد وروبوتات المحادثة متعددة الأدوار، إذ تقدم قائمة بالرسائل في `input` لبناء محادثة:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

سنتناول المزيد من هذه الوظيفة في فصل قادم.

## تمرين - أول تطبيق لك لتوليد النصوص

بعد أن تعلمنا إعداد openai وتهيئته، حان وقت إنشاء أول تطبيق لك لتوليد النصوص. لإنشاء تطبيقك، اتبع الخطوات التالية:

1. أنشئ بيئة افتراضية وثبّت openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > إذا كنت تستخدم Windows، فاكتب `venv\Scripts\activate` بدلًا من `source venv/bin/activate`.

   > [!NOTE]
   > اعثر على مفتاح Azure OpenAI بالانتقال إلى [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) وابحث عن `Open AI` وحدد `Open AI resource` ثم حدد `Keys and Endpoint` وانسخ قيمة `Key 1` .

1. أنشئ ملف _app.py_ وأضف إليه التعليمات البرمجية التالية:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > إذا كنت تستخدم OpenAI العادي (وليس Azure)، فاستخدم `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (دون `base_url`) ومرّر اسم نموذج مثل `gpt-6-luna` بدلًا من اسم عملية نشر. راجع [مراجعة دورة الحياة الخاصة بالموفّر](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)؛ فلدى Azure وOpenAI المباشر جداول زمنية مختلفة.

   من المفترض أن ترى مخرجات مثل التالية:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## أنواع مختلفة من المطالبات لأغراض مختلفة

لقد رأيت الآن كيفية توليد النص باستخدام مطالبة. لديك أيضًا برنامج يعمل ويمكنك تعديله وتغييره لتوليد أنواع مختلفة من النصوص.

يمكن استخدام المطالبات في شتى أنواع المهام. على سبيل المثال:

- **توليد نوع من النصوص**. على سبيل المثال، يمكنك توليد قصيدة أو أسئلة لاختبار قصير، وغير ذلك.
- **البحث عن المعلومات**. يمكنك استخدام المطالبات للبحث عن معلومات، كما في المثال التالي: «ما معنى CORS في تطوير الويب؟».
- **توليد التعليمات البرمجية**. يمكنك استخدام المطالبات لتوليد التعليمات البرمجية، مثل تطوير تعبير نمطي للتحقق من صحة عناوين البريد الإلكتروني، أو حتى إنشاء برنامج كامل مثل تطبيق ويب.

## حالة استخدام أكثر عملية: مولّد وصفات

تخيّل أن لديك مكونات في المنزل وتريد طهي شيء ما. ستحتاج إلى وصفة لذلك. ومن طرق العثور على الوصفات استخدام محرك بحث، أو يمكنك الاستعانة بنموذج لغة كبير (LLM).

يمكنك كتابة مطالبة مثل التالية:

> «اعرض لي 5 وصفات لأطباق تحتوي على المكونات التالية: الدجاج والبطاطس والجزر. اذكر جميع المكونات المستخدمة في كل وصفة»

استنادًا إلى المطالبة أعلاه، قد تحصل على استجابة مشابهة لما يلي:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

هذه نتيجة رائعة، فأنا أعرف ما سأطبخه. وفي هذه المرحلة، قد تكون التحسينات التالية مفيدة:

- استبعاد المكونات التي لا أحبها أو التي لدي حساسية منها.
- إعداد قائمة تسوق في حال لم تكن جميع المكونات متوفرة في المنزل.

للتعامل مع الحالات أعلاه، لنضف مطالبة أخرى:

> «يُرجى حذف الوصفات التي تحتوي على الثوم لأن لدي حساسية منه، واستبداله بشيء آخر. ويُرجى أيضًا إعداد قائمة تسوق للوصفات، مع مراعاة أن لدي بالفعل الدجاج والبطاطس والجزر في المنزل.»

والآن لديك نتيجة جديدة، وهي:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

هذه هي وصفاتك الخمس، من دون ذكر الثوم، ولديك أيضًا قائمة تسوق تأخذ في الحسبان ما لديك بالفعل في المنزل.

## تمرين - إنشاء مولّد وصفات

بعد تجربة سيناريو، لنكتب تعليمات برمجية تطابق السيناريو الموضّح. للقيام بذلك، اتبع الخطوات التالية:

1. استخدم الملف الموجود _app.py_ كنقطة بداية
1. اعثر على المتغير `prompt` وغيّر التعليمات البرمجية فيه إلى ما يلي:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   إذا شغّلت التعليمات البرمجية الآن، فمن المفترض أن ترى مخرجات مشابهة لما يلي:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ملاحظة: نتائج نموذج اللغة الكبير (LLM) غير حتمية، لذا قد تحصل على نتائج مختلفة في كل مرة تشغّل فيها البرنامج.

   رائع، لنرَ كيف يمكننا تحسين الأمور. نريد أن تكون التعليمات البرمجية مرنة، بحيث يمكن تغيير المكونات وعدد الوصفات وتعديلهُما.

1. لنغيّر التعليمات البرمجية بالطريقة التالية:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   قد يبدو اختبار التعليمات البرمجية كما يلي:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### التحسين بإضافة عامل تصفية وقائمة تسوق

لدينا الآن تطبيق يعمل ويمكنه إنشاء وصفات، وهو مرن لأنه يعتمد على مدخلات المستخدم، سواء عدد الوصفات أو المكونات المستخدمة.

ولتحسينه أكثر، نريد إضافة ما يلي:

- **استبعاد المكونات**. نريد أن نتمكن من استبعاد المكونات التي لا نحبها أو التي لدينا حساسية منها. لإجراء هذا التغيير، يمكننا تعديل مطالبتنا الحالية وإضافة شرط تصفية إلى نهايتها، كما يلي:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  في الأعلى، نضيف `{filter}` إلى نهاية المطالبة، ونلتقط أيضًا قيمة عامل التصفية من المستخدم.

  يمكن أن يبدو مثال على إدخال البرنامج وتشغيله الآن كما يلي:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  كما ترى، استُبعدت أي وصفات تحتوي على الحليب. لكن إذا كنت تعاني من عدم تحمّل اللاكتوز، فقد ترغب أيضًا في استبعاد الوصفات التي تحتوي على الجبن، لذا ينبغي أن تكون واضحًا.

- **إعداد قائمة تسوق**. نريد إعداد قائمة تسوق تأخذ في الحسبان ما لدينا بالفعل في المنزل.

  لتحقيق هذه الوظيفة، يمكننا محاولة حل كل شيء في مطالبة واحدة، أو تقسيمه إلى مطالبتين. لنجرب النهج الأخير. نقترح هنا إضافة مطالبة أخرى، لكن لكي ينجح ذلك، علينا إضافة نتيجة المطالبة الأولى كسياق للمطالبة الثانية.

  اعثر على الجزء من التعليمات البرمجية الذي يطبع نتيجة المطالبة الأولى وأضف التعليمات البرمجية التالية أدناه:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  لاحظ ما يلي:

  1. ننشئ مطالبة جديدة بإضافة نتيجة المطالبة الأولى إلى المطالبة الجديدة:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. نُجري طلبًا جديدًا، مع مراعاة عدد الرموز التي طلبناها في المطالبة الأولى، لذا نقول هذه المرة `max_output_tokens` يساوي 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     بعد تجربة هذا الرمز، نحصل الآن على المخرجات التالية:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## حسّن إعدادك

لدينا حتى الآن رمز يعمل، لكن توجد بعض التعديلات التي ينبغي إجراؤها لتحسين الأمور أكثر. من الأمور التي ينبغي فعلها:

- **افصل الأسرار عن الرمز البرمجي**, مثل مفتاح API. لا مكان للأسرار في الرمز البرمجي، وينبغي تخزينها في مكان آمن. لفصل الأسرار عن الرمز البرمجي، يمكننا استخدام متغيرات البيئة ومكتبات مثل `python-dotenv` لتحميلها من ملف. إليك كيف سيبدو ذلك في الرمز البرمجي:

  1. أنشئ ملف `.env` بالمحتوى التالي:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ملاحظة: بالنسبة إلى Azure OpenAI في Microsoft Foundry، عليك تعيين متغيرات البيئة التالية بدلًا من ذلك:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     في الرمز البرمجي، يمكنك تحميل متغيرات البيئة كما يلي:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **كلمة عن طول الرموز**. ينبغي أن نأخذ في الحسبان عدد الرموز اللازمة لإنشاء النص الذي نريده. فالرموز تكلّف مالًا، لذا ينبغي أن نحاول، متى أمكن، ترشيد عدد الرموز التي نستخدمها. مثلًا، هل يمكننا صياغة المطالبة بطريقة تتيح لنا استخدام رموز أقل؟

  لتغيير عدد الرموز المستخدمة، يمكنك استخدام `max_output_tokens` المعامل. مثلًا، إذا أردت استخدام 100 رمز، فستكتب:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **تجربة درجة الحرارة**. لم نتطرق إلى درجة الحرارة حتى الآن، لكنها عامل مهم في سياق أداء برنامجنا. فكلما ارتفعت قيمة درجة الحرارة، ازدادت عشوائية المخرجات. وعلى العكس، كلما انخفضت قيمة درجة الحرارة، أصبحت المخرجات أكثر قابلية للتنبؤ. فكّر فيما إذا كنت تريد تنوعًا في مخرجاتك أم لا.

  لتغيير درجة الحرارة، يمكنك استخدام `temperature` المعامل. مثلًا، إذا أردت أن تكون درجة الحرارة 0.5، فستكتب:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > ملاحظة: كلما اقتربت القيمة من 1.0، زاد تنوع المخرجات.

- **يعتمد أخذ العينات على النموذج وإعداد الاستدلال**. تستخدم هذه الأمثلة `gpt-6-luna` مع تعطيل الاستدلال. تستخدم دفاتر ملاحظات `githubmodels-*` درجة الحرارة وعينة JavaScript واجهة إكمال المحادثات، لذا تضبط `reasoning_effort="none"` و `max_completion_tokens` بدلًا من ذلك. استخدم هذا الإعداد عند مقارنة درجات الحرارة. لم تكن `gpt-5-mini` العينات الأقدم تدعم عناصر التحكم هذه لأخذ العينات، كما أن خيار Llama المستضاف السابق سيتوقف قبل الموعد النهائي لمراجعتنا. بالنسبة إلى نموذج يعمل مع تفعيل الاستدلال، استخدم:
  - **هندسة المطالبات** - تعليمات واضحة وأمثلة ومخرجات منظّمة (راجع الدرس [04 - هندسة المطالبات](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) تؤدي الدور الذي كانت تؤديه مقابض أخذ العينات.
  - **عناصر التحكم في الاستدلال** - معاملات مثل جهد الاستدلال/توازن المفاضلة بين عمق الاستدلال وزمن الاستجابة والتكلفة.

  راجع [إرشادات معاملات GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) و [دعم Azure للاستدلال](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) قبل التبديل بين النماذج. فالنموذج القادر على الاستدلال لا يقبل تلقائيًا عناصر التحكم في أخذ العينات. كما يشمل الحد الصغير للرموز رموز الاستدلال، لذا تعطّل هذه التمارين القصيرة الاستدلال لإفساح المجال للمخرجات الظاهرة.

## المهمة

في هذه المهمة، يمكنك اختيار ما تريد إنشاءه.

إليك بعض الاقتراحات:

- عدّل تطبيق إنشاء الوصفات لتحسينه أكثر. جرّب قيمًا مختلفة لدرجة الحرارة ومطالبات متنوعة لترى ما يمكنك ابتكاره.
- أنشئ «رفيقًا للدراسة». ينبغي لهذا التطبيق أن يتمكن من الإجابة عن أسئلة حول موضوع ما، مثل Python. يمكنك استخدام مطالبات مثل «ما موضوع معيّن في Python؟»، أو مطالبة تطلب عرض رمز برمجي لموضوع معيّن، وما إلى ذلك.
- روبوت للتاريخ: اجعل التاريخ ينبض بالحياة، ووجّه الروبوت ليتقمص شخصية تاريخية معيّنة، ثم اطرح عليه أسئلة عن حياته وعصره.

## الحل

### رفيق الدراسة

فيما يلي مطالبة أولية؛ اطّلع على كيفية استخدامها وتعديلها بما يناسبك.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### روبوت التاريخ

إليك بعض المطالبات التي يمكنك استخدامها:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## اختبار المعرفة

ما وظيفة مفهوم درجة الحرارة؟

1. إنها تتحكم في مدى عشوائية المخرجات.
1. إنها تتحكم في طول الاستجابة.
1. إنها تتحكم في عدد الرموز المستخدمة.

## 🚀 تحدٍّ

أثناء تنفيذ المهمة، جرّب تغيير درجة الحرارة، واضبطها على 0 و0.5 و1. تذكّر أن 0 تعني أقل قدر من التنوع، و1 تعني أكبر قدر منه. ما القيمة الأنسب لتطبيقك؟

## عمل رائع! واصل تعلّمك

بعد إكمال هذا الدرس، اطّلع على [مجموعة تعلّم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة تطوير معرفتك بالذكاء الاصطناعي التوليدي!

انتقل إلى الدرس 7، حيث سنتعرّف على كيفية [إنشاء تطبيقات المحادثة](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->