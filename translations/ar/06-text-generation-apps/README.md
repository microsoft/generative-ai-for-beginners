# بناء تطبيقات توليد النصوص

[![بناء تطبيقات توليد النصوص](../../../translated_images/ar/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(انقر على الصورة أعلاه لمشاهدة فيديو هذا الدرس)_

رأيتَ حتى الآن في هذا المنهج مفاهيم أساسية مثل المطالبات، بل وحتى تخصصًا كاملًا يُسمى «هندسة المطالبات». وتدعم العديد من الأدوات التي يمكنك التفاعل معها، مثل ChatGPT وOffice 365 وMicrosoft Power Platform وغيرها، استخدامك للمطالبات لإنجاز المهام.

لكي تضيف تجربة كهذه إلى تطبيق، تحتاج إلى فهم مفاهيم مثل المطالبات والإكمالات واختيار مكتبة للعمل معها. وهذا بالضبط ما ستتعلمه في هذا الفصل.

## مقدمة

في هذا الفصل، ستتعلم:

- معلومات عن مكتبة openai ومفاهيمها الأساسية.
- بناء تطبيق لتوليد النصوص باستخدام openai.
- كيفية استخدام مفاهيم مثل المطالبة ودرجة الحرارة والرموز لبناء تطبيق لتوليد النصوص.

## أهداف التعلم

في نهاية هذا الدرس، ستكون قادرًا على:

- شرح ماهية تطبيق توليد النصوص.
- بناء تطبيق لتوليد النصوص باستخدام openai.
- إعداد تطبيقك لاستخدام عدد أكبر أو أقل من الرموز، وكذلك تغيير درجة الحرارة للحصول على مخرجات متنوعة.

## ما تطبيق توليد النصوص؟

عادةً، عند بناء تطبيق، يكون له نوع من الواجهات، مثل ما يلي:

- قائم على الأوامر. تطبيقات وحدة التحكم هي تطبيقات نموذجية تكتب فيها أمرًا فينفذ مهمة. على سبيل المثال، `git` تطبيق قائم على الأوامر.
- واجهة المستخدم (UI). تحتوي بعض التطبيقات على واجهات مستخدم رسومية (GUIs)، حيث تنقر على الأزرار وتُدخل النصوص وتحدد الخيارات وغير ذلك.

### إمكانيات تطبيقات وحدة التحكم والواجهات محدودة

قارن ذلك بتطبيق قائم على الأوامر تكتب فيه أمرًا:

- **إمكانياته محدودة**. لا يمكنك كتابة أي أمر تريده، بل الأوامر التي يدعمها التطبيق فقط.
- **خاص بلغة محددة**. تدعم بعض التطبيقات لغات عديدة، لكن التطبيق مصمم افتراضيًا للغة معينة، حتى لو أمكنك إضافة دعم للغات أخرى.

### مزايا تطبيقات توليد النصوص

إذًا، ما الذي يميز تطبيق توليد النصوص؟

يمنحك تطبيق توليد النصوص مرونة أكبر، فلا يقتصر استخدامك على مجموعة من الأوامر أو لغة إدخال محددة. بدلًا من ذلك، يمكنك استخدام اللغة الطبيعية للتفاعل مع التطبيق. ومن المزايا الأخرى أنك تتفاعل بالفعل مع مصدر بيانات دُرّب على مجموعة ضخمة من المعلومات، بينما قد تقتصر إمكانيات التطبيق التقليدي على ما يوجد في قاعدة البيانات.

### ما الذي يمكنني بناؤه باستخدام تطبيق لتوليد النصوص؟

هناك أشياء كثيرة يمكنك بناؤها. على سبيل المثال:

- **روبوت محادثة**. قد يكون روبوت محادثة يجيب عن أسئلة حول مواضيع مثل شركتك ومنتجاتها خيارًا مناسبًا.
- **مساعد**. تتميز نماذج اللغة الكبيرة (LLMs) بقدرتها على إنجاز مهام مثل تلخيص النصوص واستخلاص الرؤى منها وإنتاج نصوص مثل السير الذاتية وغيرها.
- **مساعد برمجي**. بحسب نموذج اللغة الذي تستخدمه، يمكنك بناء مساعد برمجي يساعدك على كتابة التعليمات البرمجية. على سبيل المثال، يمكنك استخدام منتج مثل GitHub Copilot بالإضافة إلى ChatGPT لمساعدتك في كتابة التعليمات البرمجية.

## كيف أبدأ؟

حسنًا، تحتاج إلى إيجاد طريقة للتكامل مع نموذج لغة كبير (LLM)، ويتضمن ذلك عادةً النهجين التاليين:

- استخدام واجهة برمجة التطبيقات (API). هنا تنشئ طلبات ويب تتضمن مطالبتك وتتلقى النص المُنشأ.
- استخدام مكتبة. تساعد المكتبات على تغليف استدعاءات واجهة برمجة التطبيقات وتجعل استخدامها أسهل.

## المكتبات/حزم تطوير البرامج (SDKs)

هناك بعض المكتبات المعروفة للعمل مع نماذج اللغة الكبيرة، مثل:

- **openai**، تسهّل هذه المكتبة الاتصال بنموذجك وإرسال المطالبات إليه.

وهناك مكتبات تعمل على مستوى أعلى، مثل:

- **Langchain**. تشتهر Langchain وتدعم Python.
- **Semantic Kernel**. Semantic Kernel مكتبة من Microsoft تدعم لغات C# وPython وJava.

## أول تطبيق باستخدام openai

لنرَ كيف يمكننا بناء تطبيقنا الأول، وما المكتبات التي نحتاج إليها، وما المطلوب، وغير ذلك.

### تثبيت openai

توجد مكتبات كثيرة للتفاعل مع OpenAI أو Azure OpenAI. كما يمكن استخدام لغات برمجة عديدة، مثل C# وPython وJavaScript وJava وغيرها. اخترنا استخدام مكتبة Python المسماة `openai`، لذا سنستخدم `pip` لتثبيتها.

```bash
pip install openai
```

### إنشاء مورد

عليك تنفيذ الخطوات التالية:

- إنشاء حساب على Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- الحصول على حق الوصول إلى Azure OpenAI. انتقل إلى [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) واطلب الوصول.

  > [!NOTE]
  > وقت كتابة هذا المحتوى، يلزم تقديم طلب للحصول على حق الوصول إلى Azure OpenAI.

- تثبيت Python <https://www.python.org/>
- إنشاء مورد Azure OpenAI Service. راجع هذا الدليل لمعرفة كيفية [إنشاء مورد](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### العثور على مفتاح API ونقطة النهاية

في هذه المرحلة، عليك إخبار مكتبة `openai` بمفتاح API الذي تريد استخدامه. للعثور على مفتاح API، انتقل إلى قسم "Keys and Endpoint" في مورد Azure OpenAI وانسخ قيمة "Key 1".

![لوحة مورد Keys and Endpoint في مدخل Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

بعد نسخ هذه المعلومات، لنُعِد المكتبات لاستخدامها.

> [!NOTE]
> يُستحسن فصل مفتاح API عن التعليمات البرمجية. يمكنك فعل ذلك باستخدام متغيرات البيئة.
>
> - عيّن متغير البيئة `OPENAI_API_KEY` ليكون مفتاح API الخاص بك.
>   `export OPENAI_API_KEY='sk-...'`

### إعداد تكوين Azure

إذا كنت تستخدم Azure OpenAI (الذي أصبح الآن جزءًا من Microsoft Foundry)، فإليك طريقة إعداد التكوين. نستخدم العميل القياسي `OpenAI` ونوجّهه إلى نقطة نهاية Azure OpenAI `/openai/v1/`، وهو يعمل مع Responses API ولا يحتاج إلى `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

فيما سبق، نضبط ما يلي:

- `api_key`، هذا هو مفتاح API الذي تجده في مدخل Azure أو مدخل Microsoft Foundry.
- `base_url`، هذه نقطة نهاية مورد Foundry الخاصة بك مع إضافة `/openai/v1/`. تعمل نقطة النهاية المستقرة v1 مع OpenAI وAzure OpenAI من دون إدارة `api_version`.

> [!NOTE] > يقرأ `os.environ` متغيرات البيئة. يمكنك استخدامه لقراءة متغيرات بيئة مثل `AZURE_OPENAI_API_KEY` و`AZURE_OPENAI_ENDPOINT`. عيّن متغيرات البيئة هذه في المحطة الطرفية أو باستخدام مكتبة مثل `dotenv`.

## توليد النص

لتوليد النص، استخدم Responses API عبر الطريقة `responses.create`. إليك مثالًا:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

في التعليمات البرمجية أعلاه، ننشئ استجابة ونمرر النموذج الذي نريد استخدامه والمطالبة. ثم نطبع النص المُنشأ عبر `response.output_text`.

### المحادثات متعددة الأدوار

تناسب Responses API كلًا من توليد النصوص في دور واحد وروبوتات المحادثة متعددة الأدوار؛ إذ تمرر قائمة بالرسائل في `input` لبناء محادثة:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

سنتناول المزيد عن هذه الوظيفة في فصل قادم.

## تمرين - أول تطبيق لك لتوليد النصوص

بعد أن تعلمنا كيفية إعداد openai وتهيئته، حان وقت بناء أول تطبيق لك لتوليد النصوص. لبناء تطبيقك، اتبع الخطوات التالية:

1. أنشئ بيئة افتراضية وثبّت openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > إذا كنت تستخدم Windows، فاكتب `venv\Scripts\activate` بدلًا من `source venv/bin/activate`.

   > [!NOTE]
   > اعثر على مفتاح Azure OpenAI بالانتقال إلى [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) وابحث عن `Open AI` وحدد `Open AI resource`، ثم حدد `Keys and Endpoint` وانسخ القيمة `Key 1`.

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
   > إذا كنت تستخدم OpenAI العادي (وليس Azure)، فاستخدم `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (من دون `base_url`) ومرر اسم نموذج مثل `gpt-5-mini` بدلًا من اسم نشر.

   ينبغي أن ترى مخرجات شبيهة بما يلي:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## أنواع مختلفة من المطالبات لمهام مختلفة

لقد رأيت الآن كيفية توليد النص باستخدام مطالبة. كما أن لديك برنامجًا يعمل ويمكنك تعديله وتغييره لتوليد أنواع مختلفة من النصوص.

يمكن استخدام المطالبات لمهام متنوعة. على سبيل المثال:

- **توليد نوع معين من النصوص**. على سبيل المثال، يمكنك توليد قصيدة أو أسئلة لاختبار قصير وما إلى ذلك.
- **البحث عن المعلومات**. يمكنك استخدام المطالبات للبحث عن معلومات، مثل السؤال التالي: «ماذا تعني CORS في تطوير الويب؟».
- **توليد التعليمات البرمجية**. يمكنك استخدام المطالبات لتوليد التعليمات البرمجية، مثل تطوير تعبير نمطي للتحقق من صحة عناوين البريد الإلكتروني، أو حتى توليد برنامج كامل، كتطبيق ويب.

## حالة استخدام عملية أكثر: منشئ وصفات

تخيل أن لديك مكونات في المنزل وترغب في إعداد شيء ما. ستحتاج لذلك إلى وصفة. ومن طرق العثور على الوصفات استخدام محرك بحث، أو يمكنك الاستعانة بنموذج لغة كبير (LLM).

يمكنك كتابة مطالبة على النحو التالي:

> "اعرض لي 5 وصفات لأطباق تحتوي على المكونات التالية: الدجاج والبطاطس والجزر. اذكر جميع المكونات المستخدمة في كل وصفة"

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

هذه نتيجة رائعة، فقد عرفت ما سأطبخه. ومن التحسينات المفيدة التي يمكن إجراؤها الآن:

- استبعاد المكونات التي لا أحبها أو لدي حساسية منها.
- إعداد قائمة تسوق في حال لم تكن جميع المكونات متوفرة لدي في المنزل.

للحالات المذكورة أعلاه، لنضف مطالبة إضافية:

> "يرجى حذف الوصفات التي تحتوي على الثوم لأن لدي حساسية منه واستبداله بشيء آخر. ويرجى أيضًا إعداد قائمة تسوق للوصفات، مع مراعاة أن لدي الدجاج والبطاطس والجزر في المنزل بالفعل."

أصبح لديك الآن نتيجة جديدة، وهي:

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

هذه وصفاتك الخمس، من دون ذكر الثوم، ولديك أيضًا قائمة تسوق تأخذ في الحسبان ما لديك بالفعل في المنزل.

## تمرين - بناء منشئ وصفات

بعد تجربة سيناريو، لنكتب تعليمات برمجية تحاكيه. للقيام بذلك، اتبع الخطوات التالية:

1. استخدم ملف _app.py_ الحالي نقطةً للانطلاق
1. اعثر على المتغير `prompt` وغيّر التعليمات البرمجية فيه إلى ما يلي:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   إذا شغّلت التعليمات البرمجية الآن، فسترى مخرجات مشابهة لما يلي:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ملاحظة: نموذج اللغة الكبير (LLM) غير حتمي، لذا قد تحصل على نتائج مختلفة في كل مرة تشغّل فيها البرنامج.

   رائع، لنرَ كيف يمكننا تحسين الأمور. لتحسينها، نريد التأكد من مرونة التعليمات البرمجية، بحيث يمكن تغيير المكونات وعدد الوصفات.

1. لنغيّر التعليمات البرمجية بالطريقة التالية:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   قد تبدو التعليمات البرمجية عند تشغيلها للاختبار كما يلي:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### التحسين بإضافة عامل تصفية وقائمة تسوق

أصبح لدينا الآن تطبيق يعمل وقادر على إنتاج الوصفات، وهو مرن لاعتماده على مدخلات المستخدم، سواء لعدد الوصفات أو للمكونات المستخدمة.

لمزيد من التحسين، نريد إضافة ما يلي:

- **تصفية المكونات**. نريد أن نتمكن من استبعاد المكونات التي لا نحبها أو لدينا حساسية منها. لإجراء هذا التغيير، يمكننا تعديل المطالبة الحالية وإضافة شرط تصفية إلى نهايتها، كما يلي:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  أعلاه، نضيف `{filter}` إلى نهاية المطالبة، ونلتقط أيضًا قيمة عامل التصفية من المستخدم.

  قد يبدو إدخال نموذجي عند تشغيل البرنامج الآن كما يلي:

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

  كما ترى، تمت تصفية أي وصفات تحتوي على الحليب. ولكن إذا كنت تعاني من عدم تحمل اللاكتوز، فقد ترغب أيضًا في تصفية الوصفات التي تحتوي على الجبن، لذا من الضروري توضيح ذلك.

- **إعداد قائمة تسوق**. نريد إعداد قائمة تسوق تأخذ في الحسبان ما لدينا بالفعل في المنزل.

  لهذه الوظيفة، يمكننا إما محاولة حل كل شيء في مطالبة واحدة أو تقسيمه إلى مطالبتين. لنجرب الخيار الثاني. نقترح هنا إضافة مطالبة أخرى، ولكن لكي ينجح ذلك، نحتاج إلى إضافة نتيجة المطالبة الأولى كسياق للمطالبة الثانية.

  اعثر على الجزء في التعليمات البرمجية الذي يطبع نتيجة المطالبة الأولى، وأضف التعليمات البرمجية التالية أسفله:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  لاحظ ما يلي:

  1. ننشئ مطالبة جديدة بإضافة نتيجة المطالبة الأولى إلى المطالبة الجديدة:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ننشئ طلبًا جديدًا، مع مراعاة عدد الرموز التي طلبناها في المطالبة الأولى أيضًا، لذا نحدد هذه المرة `max_output_tokens` على 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     عند تجربة هذه التعليمات البرمجية، سنحصل الآن على المخرجات التالية:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## تحسين الإعداد

ما لدينا حتى الآن هو شيفرة تعمل، لكن هناك بعض التعديلات التي ينبغي إجراؤها لتحسين الأمور أكثر. من الأمور التي ينبغي أن نفعلها:

- **فصل الأسرار عن الشيفرة**، مثل مفتاح واجهة API. لا مكان للأسرار في الشيفرة، وينبغي تخزينها في موقع آمن. لفصل الأسرار عن الشيفرة، يمكننا استخدام متغيرات البيئة ومكتبات مثل `python-dotenv` لتحميلها من ملف. إليك كيف سيبدو ذلك في الشيفرة:

  1. أنشئ ملف `.env` بالمحتوى التالي:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ملاحظة: بالنسبة إلى Azure OpenAI في Microsoft Foundry، عليك تعيين متغيرات البيئة التالية بدلاً من ذلك:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     في الشيفرة، يمكنك تحميل متغيرات البيئة كما يلي:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **كلمة عن طول الرموز**. ينبغي أن نفكر في عدد الرموز التي نحتاج إليها لإنشاء النص الذي نريده. تكلف الرموز مالاً، لذا ينبغي أن نحاول، حيثما أمكن، الاقتصاد في عدد الرموز التي نستخدمها. على سبيل المثال، هل يمكننا صياغة الموجّه بحيث نستخدم رموزاً أقل؟

  لتغيير الرموز المستخدمة، يمكنك استخدام المعامل `max_output_tokens`. على سبيل المثال، إذا أردت استخدام 100 رمز، فستكتب:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **تجربة درجة الحرارة**. درجة الحرارة أمر لم نذكره حتى الآن، لكنها سياق مهم لأداء برنامجنا. كلما ارتفعت قيمة درجة الحرارة، زادت عشوائية المخرجات. وعلى العكس، كلما انخفضت قيمة درجة الحرارة، أصبحت المخرجات أكثر قابلية للتنبؤ. فكّر فيما إذا كنت تريد تنوعاً في مخرجاتك أم لا.

  لتغيير درجة الحرارة، يمكنك استخدام المعامل `temperature`. على سبيل المثال، إذا أردت استخدام درجة حرارة مقدارها 0.5، فستكتب:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > ملاحظة: كلما اقتربت القيمة من 1.0، زاد تنوع المخرجات.

- **نماذج الاستدلال لا تستخدم `temperature`**. هذا تحول مهم في عام 2026. النماذج الحالية غير المتوقفة في Microsoft Foundry هي **نماذج استدلال** (عائلة GPT-5 وسلسلة o) - وهي **لا تدعم `temperature` أو `top_p`** (ولا `max_tokens`؛ استخدم `max_output_tokens`). إذا أرسلت `temperature` إلى `gpt-5-mini` فستتلقى خطأ «المعامل غير مدعوم». لذا لتجربة مثال درجة الحرارة أعلاه، وجّهه إلى نموذج ما زال يدعم عناصر التحكم في أخذ العينات - مثل نموذج **Llama** مفتوح، مثل `Llama-3.3-70B-Instruct` من [كتالوج نماذج Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)، واستدعِه عبر نقطة نهاية Foundry Models / Azure AI Inference (بالطريقة نفسها المستخدمة في الأمثلة `githubmodels-*`). أما نماذج الاستدلال مثل GPT-5، فتوجّه مخرجاتها بطريقة مختلفة:
  - **هندسة الموجّهات** - تؤدي التعليمات الواضحة والأمثلة والمخرجات المنظّمة (راجع الدرس [04 - هندسة الموجّهات](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) الدور الذي كانت تؤديه عناصر التحكم في أخذ العينات.
  - **عناصر التحكم في الاستدلال** - توازن المعاملات، مثل مستوى جهد الاستدلال أو الإسهاب، بين عمق الاستدلال ووقت الاستجابة والتكلفة.

  باختصار: لا يزال `temperature`/`top_p` صالحين في كثير من النماذج (Llama وMistral وPhi وعائلة GPT-4.x - مع العلم أن GPT-4.x في طريقه إلى التوقف)، لكن التوجه العام هو هندسة الموجّهات + عناصر التحكم في الاستدلال في نماذج الاستدلال مثل GPT-5.

## المهمة

في هذه المهمة، يمكنك اختيار ما تريد بناءه.

إليك بعض الاقتراحات:

- عدّل تطبيق إنشاء الوصفات لتحسينه أكثر. جرّب قيم درجات حرارة مختلفة وموجّهات مختلفة لترى ما يمكنك ابتكاره.
- ابنِ «رفيقاً للدراسة». ينبغي أن يكون هذا التطبيق قادراً على الإجابة عن أسئلة حول موضوع ما، مثل Python. يمكنك استخدام موجّهات مثل «ما موضوع معيّن في Python؟»، أو موجّه يطلب مني أن أريني شيفرة لموضوع معيّن، وما إلى ذلك.
- روبوت تاريخي: اجعل التاريخ ينبض بالحياة، ووجّه الروبوت لتمثيل شخصية تاريخية معيّنة واطرح عليه أسئلة عن حياتها وعصرها.

## الحل

### رفيق الدراسة

فيما يلي موجّه أولي، جرّب استخدامه وتعديله حسب رغبتك.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### الروبوت التاريخي

إليك بعض الموجّهات التي يمكنك استخدامها:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## اختبار المعرفة

ما وظيفة مفهوم درجة الحرارة؟

1. يتحكم في مدى عشوائية المخرجات.
1. يتحكم في حجم الاستجابة.
1. يتحكم في عدد الرموز المستخدمة.

## 🚀 التحدي

أثناء العمل على المهمة، حاول تغيير درجة الحرارة، وجرّب تعيينها إلى 0 و0.5 و1. تذكّر أن 0 هي الأقل تنوعاً و1 هي الأكثر تنوعاً. ما القيمة الأنسب لتطبيقك؟

## أحسنت! واصل التعلّم

بعد إكمال هذا الدرس، اطّلع على [مجموعة التعلّم حول الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة تطوير معرفتك بالذكاء الاصطناعي التوليدي!

انتقل إلى الدرس 7، حيث سنتعرف على كيفية [إنشاء تطبيقات المحادثة](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->