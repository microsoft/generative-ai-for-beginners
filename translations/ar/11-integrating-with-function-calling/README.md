# التكامل مع استدعاء الدوال

[![التكامل مع استدعاء الدوال](../../../translated_images/ar/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

لقد تعلمت الكثير حتى الآن في الدروس السابقة. ومع ذلك، يمكننا تحسين الأمور أكثر. من الأمور التي يمكننا معالجتها كيفية الحصول على تنسيق أكثر اتساقًا للاستجابة، لتسهيل التعامل معها لاحقًا. وقد نرغب أيضًا في إضافة بيانات من مصادر أخرى لإثراء تطبيقنا أكثر.

تهدف هذه الوحدة إلى معالجة المشكلات المذكورة أعلاه.

## مقدمة

سيتناول هذا الدرس ما يلي:

- شرح ماهية استدعاء الدوال وحالات استخدامه.
- إنشاء استدعاء دالة باستخدام Azure OpenAI.
- كيفية دمج استدعاء دالة في تطبيق.

## أهداف التعلم

بنهاية هذا الدرس، ستكون قادرًا على:

- شرح الغرض من استخدام استدعاء الدوال.
- إعداد استدعاء دالة باستخدام خدمة Azure OpenAI.
- تصميم استدعاءات دوال فعّالة لتناسب حالة استخدام تطبيقك.

## السيناريو: تحسين روبوت المحادثة باستخدام الدوال

في هذا الدرس، نريد إنشاء ميزة لشركتنا الناشئة في مجال التعليم، تتيح للمستخدمين استخدام روبوت محادثة للعثور على دورات تقنية. سنوصي بدورات تناسب مستوى مهاراتهم ودورهم الحالي والتقنية التي يهتمون بها.

لإكمال هذا السيناريو، سنستخدم مزيجًا من:

- `Azure OpenAI` لإنشاء تجربة محادثة للمستخدم.
- `Microsoft Learn Catalog API` لمساعدة المستخدمين في العثور على دورات بناءً على طلبهم.
- `Function Calling` لتمرير استعلام المستخدم إلى دالة لإجراء طلب API.

للبدء، دعونا نلقِ نظرة على سبب رغبتنا في استخدام استدعاء الدوال من الأساس:

## لماذا نستخدم استدعاء الدوال؟

قبل ظهور استدعاء الدوال، كانت استجابات نماذج اللغة الكبيرة (LLM) غير منظمة وغير متسقة. وكان على المطورين كتابة تعليمات برمجية معقدة للتحقق من صحة الاستجابات، للتأكد من إمكانية التعامل مع كل صيغة مختلفة للاستجابة. ولم يكن بإمكان المستخدمين الحصول على إجابات عن أسئلة مثل «ما حالة الطقس الحالية في ستوكهولم؟»، لأن النماذج كانت مقيدة بالبيانات التي دُرّبت عليها.

استدعاء الدوال ميزة في خدمة Azure OpenAI تهدف إلى تجاوز القيود التالية:

- **تنسيق متسق للاستجابة**. إذا تمكّنا من التحكم في تنسيق الاستجابة بشكل أفضل، فسيكون من الأسهل دمجها لاحقًا مع أنظمة أخرى.
- **البيانات الخارجية**. إمكانية استخدام بيانات من مصادر أخرى في التطبيق ضمن سياق المحادثة.

## توضيح المشكلة من خلال سيناريو

> نوصيك باستخدام [دفتر الملاحظات المضمّن](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) إذا أردت تشغيل السيناريو أدناه. ويمكنك أيضًا الاكتفاء بالقراءة بينما نحاول توضيح مشكلة يمكن للدوال المساعدة في معالجتها.

دعونا نلقِ نظرة على المثال الذي يوضح مشكلة تنسيق الاستجابة:

لنفترض أننا نريد إنشاء قاعدة بيانات لبيانات الطلاب كي نتمكن من اقتراح الدورة المناسبة لهم. فيما يلي وصفان لطالبين متشابهان جدًا من حيث البيانات التي يتضمنانها.

1. أنشئ اتصالًا بمورد Azure OpenAI الخاص بنا:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   فيما يلي بعض تعليمات Python البرمجية لإعداد اتصالنا بـ Azure OpenAI. نظرًا إلى أننا نستخدم نقطة النهاية v1، لا نحتاج إلا إلى تعيين `api_key` و `base_url` (لا `api_version` مطلوب).

1. إنشاء وصفي طالبين باستخدام المتغيرات `student_1_description` و `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   نريد إرسال أوصاف الطلاب أعلاه إلى نموذج لغة كبير لتحليل البيانات. ويمكن استخدام هذه البيانات لاحقًا في تطبيقنا وإرسالها إلى API أو تخزينها في قاعدة بيانات.

1. لننشئ موجّهين متطابقين نوضح فيهما لنموذج اللغة الكبير المعلومات التي نريدها:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   تطلب الموجّهات أعلاه من نموذج اللغة الكبير استخراج المعلومات وإرجاع الاستجابة بتنسيق JSON.

1. بعد إعداد الموجّهات والاتصال بخدمة Azure OpenAI، سنرسل الموجّهات الآن إلى نموذج اللغة الكبير باستخدام `client.responses.create`. ونخزن الموجّه في المتغير `input` ونعيّن الدور إلى `user`. وهذا يحاكي كتابة المستخدم رسالة إلى روبوت محادثة.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

يمكننا الآن إرسال كلا الطلبين إلى نموذج اللغة الكبير وفحص الاستجابة التي نتلقاها بالعثور عليها كما يلي `openai_response1.output_text`.

1. وأخيرًا، يمكننا تحويل الاستجابة إلى تنسيق JSON عن طريق استدعاء `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   الاستجابة 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   الاستجابة 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   على الرغم من تطابق الموجّهات وتشابه الوصفين، نلاحظ أن قيم الخاصية `Grades` منسّقة بشكل مختلف، إذ قد نحصل أحيانًا على التنسيق `3.7` أو `3.7 GPA` على سبيل المثال.

   تحدث هذه النتيجة لأن نموذج اللغة الكبير يتلقى بيانات غير منظمة على شكل الموجّه المكتوب، ويُرجع بدوره بيانات غير منظمة. نحتاج إلى تنسيق منظم كي نعرف ما المتوقع عند تخزين هذه البيانات أو استخدامها

فكيف نعالج مشكلة التنسيق إذن؟ باستخدام استدعاء الدوال، يمكننا ضمان تلقي بيانات منظمة. عند استخدام استدعاء الدوال، لا يستدعي نموذج اللغة الكبير أي دوال ولا ينفذها فعليًا. بدلًا من ذلك، ننشئ بنية يتبعها النموذج في استجاباته. ثم نستخدم تلك الاستجابات المنظمة لمعرفة الدالة التي ينبغي تشغيلها في تطبيقاتنا.

![تدفق الدوال](../../../translated_images/ar/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

يمكننا بعد ذلك أخذ ما تعيده الدالة وإرساله إلى نموذج اللغة الكبير. ثم يجيب النموذج باستخدام لغة طبيعية للرد على استعلام المستخدم.

## حالات استخدام استدعاءات الدوال

هناك العديد من حالات الاستخدام المختلفة التي يمكن فيها لاستدعاءات الدوال تحسين تطبيقك، مثل:

- **استدعاء الأدوات الخارجية**. تتفوق روبوتات المحادثة في الإجابة عن أسئلة المستخدمين. وباستخدام استدعاء الدوال، يمكن لروبوتات المحادثة استخدام رسائل المستخدمين لإنجاز مهام محددة. على سبيل المثال، يمكن لطالب أن يطلب من روبوت المحادثة: «أرسل بريدًا إلكترونيًا إلى مدرّسي وأخبره أنني بحاجة إلى مزيد من المساعدة في هذا الموضوع». ويمكن أن يؤدي ذلك إلى استدعاء دالة `send_email(to: string, body: string)`

- **إنشاء استعلامات API أو قاعدة بيانات**. يمكن للمستخدمين العثور على المعلومات باستخدام اللغة الطبيعية التي تُحوّل إلى استعلام منسق أو طلب API. ومن الأمثلة على ذلك أن يطلب معلّم معرفة «من هم الطلاب الذين أكملوا الواجب الأخير؟»، ما قد يؤدي إلى استدعاء دالة باسم `get_completed(student_name: string, assignment: int, current_status: string)`

- **إنشاء بيانات منظمة**. يمكن للمستخدمين أخذ كتلة نصية أو ملف CSV واستخدام نموذج اللغة الكبير لاستخراج المعلومات المهمة منها. على سبيل المثال، يمكن لطالب تحويل مقالة من ويكيبيديا عن اتفاقيات السلام إلى بطاقات تعليمية مدعومة بالذكاء الاصطناعي. ويمكن تنفيذ ذلك باستخدام دالة باسم `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## إنشاء أول استدعاء للدوال

تتضمن عملية إنشاء استدعاء دالة ثلاث خطوات رئيسية:

1. **استدعاء** واجهة Responses API مع قائمة بدوالك (الأدوات) ورسالة من المستخدم.
2. **قراءة** استجابة النموذج لتنفيذ إجراء، أي تنفيذ دالة أو استدعاء API.
3. **إجراء** استدعاء آخر لواجهة Responses API يتضمن استجابة دالتك، لاستخدام تلك المعلومات في إنشاء استجابة للمستخدم.

![تدفق نموذج اللغة الكبير](../../../translated_images/ar/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### الخطوة 1 - إنشاء الرسائل

الخطوة الأولى هي إنشاء رسالة للمستخدم. ويمكن تعيينها ديناميكيًا بأخذ قيمة من إدخال نصي، أو يمكنك تعيين قيمة هنا. إذا كانت هذه المرة الأولى التي تعمل فيها مع Responses API، فنحتاج إلى تحديد `role` و `content` للرسالة.

يمكن أن يكون `role` إما `system` (وضع القواعد), `assistant` (للنموذج) أو `user` (للمستخدم النهائي). وفي استدعاء الدوال، سنعيّنه على أنه `user` وسؤال نموذجي.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

من خلال تعيين أدوار مختلفة، يتضح لنموذج اللغة الكبير ما إذا كان النظام هو من يقول شيئًا أم المستخدم، وهذا يساعد في إنشاء سجل محادثة يمكن للنموذج البناء عليه.

### الخطوة 2 - إنشاء الدوال

بعد ذلك، سنعرّف دالة ومعلماتها. سنستخدم هنا دالة واحدة فقط باسم `search_courses` ولكن يمكنك إنشاء عدة دوال.

> **مهم** : تُضمَّن الدوال في رسالة النظام المرسلة إلى نموذج اللغة الكبير، وتُحتسب ضمن عدد الرموز المتاحة لديك.

فيما يلي، ننشئ الدوال على شكل مصفوفة من العناصر. كل عنصر أداة بتنسيق Responses API المسطح، وتتضمن خصائص `type`, `name`, `description` و `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

لنصف كل مثيل من الدوال بمزيد من التفصيل أدناه:

- `name` - اسم الدالة التي نريد استدعاءها.
- `description` - وصف طريقة عمل الدالة. من المهم هنا أن يكون الوصف محددًا وواضحًا.
- `parameters` - قائمة بالقيم والتنسيقات التي نريد من النموذج إنتاجها في استجابته. وتتكون مصفوفة المعلمات من عناصر لها الخصائص التالية:
  1.  `type` - نوع البيانات الذي ستُخزَّن به الخصائص.
  1.  `properties` - قائمة بالقيم المحددة التي سيستخدمها النموذج في استجابته.
      1. `name` - المفتاح هو اسم الخاصية التي سيستخدمها النموذج في استجابته المنسقة، على سبيل المثال، `product`.
      1. `type` - نوع بيانات هذه الخاصية، على سبيل المثال، `string`.
      1. `description` - وصف الخاصية المحددة.

هناك أيضًا خاصية اختيارية `required` - خاصية مطلوبة لإكمال استدعاء الدالة.

### الخطوة 3 - إجراء استدعاء الدالة

بعد تعريف دالة، نحتاج الآن إلى تضمينها في طلب واجهة Responses API. ونفعل ذلك بإضافة `tools` إلى الطلب. في هذه الحالة `tools=functions`.

يتوفر أيضًا خيار تعيين `tool_choice` إلى `auto`. وهذا يعني أننا سنترك لنموذج اللغة الكبير تحديد الدالة التي ينبغي استدعاؤها بناءً على رسالة المستخدم، بدلًا من تعيينها بأنفسنا.

فيما يلي بعض التعليمات البرمجية التي نستدعي فيها `client.responses.create`، ولاحظ كيف نعيّن `tools=functions` و `tool_choice="auto"` وبذلك نمنح نموذج اللغة الكبير خيار تحديد وقت استدعاء الدوال التي نوفرها له:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

تتضمن الاستجابة التي تصل الآن عنصرًا من نوع `function_call` ضمن `response.output` ويبدو على النحو التالي:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

يمكننا هنا رؤية كيفية استدعاء الدالة `search_courses` والوسيطات التي استُخدمت معها، كما هو موضح في الخاصية `arguments` في استجابة JSON.

تمكن نموذج اللغة الكبير من العثور على البيانات التي تلائم وسيطات الدالة، إذ استخرجها من القيمة المقدمة إلى المعلمة `input` في استدعاء Responses API. وفيما يلي تذكير بالقيمة `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

كما ترى، تم استخراج `student`, `Azure` و `beginner` من `messages` وتعيينهما كمدخلات للدالة. يُعد استخدام الدوال بهذه الطريقة وسيلة رائعة لاستخراج المعلومات من الموجّه، فضلًا عن توفير بنية لنموذج اللغة الكبير وإتاحة وظائف قابلة لإعادة الاستخدام.

بعد ذلك، نحتاج إلى معرفة كيفية استخدام هذا في تطبيقنا.

## دمج استدعاءات الدوال في تطبيق

بعد اختبار الاستجابة المنسقة من نموذج اللغة الكبير، يمكننا الآن دمجها في تطبيق.

### إدارة التدفق

لدمج هذا في تطبيقنا، لننفذ الخطوات التالية:

1. أولًا، لنستدعِ خدمات OpenAI ونستخرج عناصر استدعاء الدوال من الاستجابة `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. سنعرّف الآن الدالة التي ستستدعي Microsoft Learn API للحصول على قائمة بالدورات:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   لاحظ أننا ننشئ الآن دالة Python فعلية تقابل أسماء الدوال المقدمة في المتغير `functions` . ونجري أيضًا استدعاءات فعلية لواجهات API خارجية لجلب البيانات التي نحتاج إليها. في هذه الحالة، نستخدم Microsoft Learn API للبحث عن وحدات تدريبية.

حسنًا، أنشأنا متغيرات `functions` ودالة Python مقابلة، فكيف نخبر نموذج اللغة الكبير بكيفية ربطهما كي تُستدعى دالة Python؟

1. لمعرفة ما إذا كنا بحاجة إلى استدعاء دالة Python، نحتاج إلى الاطلاع على استجابة نموذج اللغة الكبير والتحقق مما إذا كان هناك عنصر `function_call` ضمنها، ثم استدعاء الدالة المشار إليها. إليك كيفية إجراء التحقق المذكور أدناه:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   تضمن هذه الأسطر الثلاثة استخراج اسم الدالة والوسيطات، ثم إجراء الاستدعاء:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   فيما يلي المخرجات الناتجة عن تشغيل التعليمات البرمجية:

   **المخرجات**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. سنرسل الآن الرسالة المحدّثة، `messages` إلى نموذج اللغة الكبير كي نتلقى استجابة بلغة طبيعية بدلًا من استجابة منسقة بصيغة JSON من API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **المخرجات**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## المهمة

لمواصلة تعلّمك حول استدعاء الدوال في Azure OpenAI، يمكنك إنشاء ما يلي:

- المزيد من معلمات الدالة التي قد تساعد المتعلمين في العثور على دورات إضافية.
- أنشئ استدعاءً آخر للدالة يطلب معلومات إضافية من المتعلم، مثل لغته الأم
- أنشئ معالجة للأخطاء عندما لا يُرجع استدعاء الدالة و/أو استدعاء واجهة برمجة التطبيقات أي دورات مناسبة

تلميح: اتبع [الوثائق المرجعية لواجهة Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) للاطّلاع على كيفية إتاحة هذه البيانات ومكانها.

## عمل رائع! تابع الرحلة

بعد إكمال هذا الدرس، اطّلع على [مجموعة تعلّم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة تطوير معرفتك بالذكاء الاصطناعي التوليدي!

انتقل إلى الدرس 12، حيث سنتعرّف على كيفية [تصميم تجربة المستخدم لتطبيقات الذكاء الاصطناعي](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->