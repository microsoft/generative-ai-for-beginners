# إنشاء موجّهات متقدمة

[![إنشاء موجّهات متقدمة](../../../translated_images/ar/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

لنراجع بعض ما تعلمناه في الفصل السابق:

> هندسة _الموجّهات_ هي العملية التي **نوجّه بها النموذج نحو استجابات أكثر صلة** من خلال تقديم تعليمات أو سياق أكثر فائدة.

هناك أيضًا خطوتان لكتابة الموجّهات: إنشاء الموجّه بتوفير سياق ذي صلة، و _تحسينه_, أي كيفية تحسين الموجّه تدريجيًا.

في هذه المرحلة، لدينا فهم أساسي لكيفية كتابة الموجّهات، لكننا بحاجة إلى التعمق أكثر. في هذا الفصل، ستنتقل من تجربة موجّهات مختلفة إلى فهم سبب تفوق أحد الموجّهات على آخر. ستتعلم كيفية إنشاء الموجّهات باتباع بعض التقنيات الأساسية التي يمكن تطبيقها على أي نموذج لغوي كبير.

## مقدمة

سنتناول في هذا الفصل الموضوعات التالية:

- وسّع معرفتك بهندسة الموجّهات بتطبيق تقنيات مختلفة على موجّهاتك.
- تهيئة موجّهاتك لتنويع المخرجات.

## أهداف التعلم

بعد إكمال هذا الدرس، ستتمكن من:

- تطبيق تقنيات هندسة الموجّهات التي تحسّن نتائجها.
- استخدام التلقين للحصول على مخرجات متنوعة أو حتمية.

## هندسة الموجّهات

هندسة الموجّهات هي عملية إنشاء موجّهات تنتج النتيجة المطلوبة. وهندسة الموجّهات لا تقتصر على كتابة موجّه نصي فحسب. فهي ليست تخصصًا هندسيًا، بل مجموعة من التقنيات التي يمكنك تطبيقها للحصول على النتيجة المطلوبة.

### مثال على موجّه

لنأخذ موجّهًا أساسيًا مثل هذا:

> أنشئ 10 أسئلة عن الجغرافيا.

في هذا الموجّه، أنت تطبّق فعليًا مجموعة من تقنيات التلقين المختلفة.

لنحلل ذلك.

- **السياق**, تحدد أن الموضوع ينبغي أن يكون عن «الجغرافيا».
- **تقييد المخرجات**, فأنت تريد ألا يتجاوز عدد الأسئلة 10.

### محدودية التلقين البسيط

قد تحصل على النتيجة المطلوبة وقد لا تحصل عليها. ستحصل على أسئلتك، لكن الجغرافيا موضوع واسع، وقد لا تحصل على ما تريده للأسباب التالية:

- **اتساع الموضوع**, فأنت لا تعرف إن كانت الأسئلة ستتناول البلدان أو العواصم أو الأنهار وما إلى ذلك.
- **التنسيق**, ماذا لو أردت تنسيق الأسئلة بطريقة معينة؟

كما ترى، هناك الكثير مما ينبغي مراعاته عند إنشاء الموجّهات.

حتى الآن، رأينا مثالًا على موجّه بسيط، لكن الذكاء الاصطناعي التوليدي قادر على تقديم المزيد لمساعدة الأشخاص في مجموعة متنوعة من الأدوار والقطاعات. لنستكشف بعض التقنيات الأساسية الآن.

### تقنيات التلقين

أولًا، علينا أن نفهم أن التلقين خاصية _ناشئة_ للنموذج اللغوي الكبير، أي إنها ليست ميزة مدمجة في النموذج، بل أمر نكتشفه أثناء استخدامنا له.

هناك بعض التقنيات الأساسية التي يمكننا استخدامها لتلقين نموذج لغوي كبير. لنستكشفها.

- **التلقين دون أمثلة**, هذا أبسط أشكال التلقين. وهو موجّه واحد يطلب استجابة من النموذج اللغوي الكبير اعتمادًا على بيانات تدريبه وحدها.
- **التلقين بأمثلة قليلة**, يوجّه هذا النوع من التلقين النموذج اللغوي الكبير بتقديم مثال واحد أو أكثر يمكنه الاستناد إليها لإنشاء استجابته.
- **سلسلة الأفكار**, يخبر هذا النوع من التلقين النموذج اللغوي الكبير بكيفية تقسيم المشكلة إلى خطوات.
- **المعرفة المُولَّدة**, لتحسين الاستجابة لموجّه ما، يمكنك إضافة حقائق أو معارف مُولَّدة إلى الموجّه.
- **من الأبسط إلى الأعقد**, مثل سلسلة الأفكار، تعتمد هذه التقنية على تقسيم المشكلة إلى سلسلة من الخطوات، ثم مطالبة النموذج بتنفيذ هذه الخطوات بالترتيب.
- **التحسين الذاتي**, تعتمد هذه التقنية على نقد مخرجات النموذج اللغوي الكبير ثم مطالبته بتحسينها.
- **التلقين المايوتيكي**. الهدف هنا هو التأكد من صحة إجابة النموذج اللغوي الكبير، وذلك بأن تطلب منه شرح جوانب مختلفة من الإجابة. وهذا شكل من أشكال التحسين الذاتي.

### التلقين دون أمثلة

هذا الأسلوب في التلقين بسيط جدًا، إذ يتألف من موجّه واحد. ربما تكون هذه هي التقنية التي تستخدمها الآن مع بدء تعلّمك عن النماذج اللغوية الكبيرة. إليك مثالًا:

- الموجّه: «ما الجبر؟»
- الإجابة: «الجبر فرع من الرياضيات يدرس الرموز الرياضية والقواعد التي تحكم التعامل مع هذه الرموز.»

### التلقين بأمثلة قليلة

يساعد هذا الأسلوب النموذج من خلال تقديم بضعة أمثلة إلى جانب الطلب. وهو يتألف من موجّه واحد يتضمن بيانات إضافية خاصة بالمهمة. إليك مثالًا:

- الموجّه: «اكتب قصيدة بأسلوب شكسبير. إليك بعض الأمثلة على سونيتات شكسبير:
  السونيتة 18: «أأقارنك بيوم صيفي؟ أنتِ أروع وألطف...»
  السونيتة 116: «لا تدعني أعترض على زواج الأرواح الصادقة. فالحب ليس حبًا إن تغيّر حين يجد التغيير...»
  السونيتة 132: «عيناك أحبّهما، وهما، إذ تشفقان عليّ، تعلمان أن قلبك يعذبني بازدراء...»
  والآن، اكتب سونيتة عن جمال القمر.»
- الإجابة: «في السماء يتلألأ القمر برفق، في ضوء فضي يضفي سحره اللطيف...»

تزوّد الأمثلة النموذج اللغوي الكبير بسياق المخرجات المطلوبة أو تنسيقها أو أسلوبها. وهي تساعد النموذج على فهم المهمة المحددة وإنشاء استجابات أدق وأكثر صلة.

### سلسلة الأفكار

سلسلة الأفكار تقنية مثيرة للاهتمام جدًا، إذ تعتمد على توجيه النموذج اللغوي الكبير عبر سلسلة من الخطوات. والفكرة هي إعطاء النموذج تعليمات تساعده على فهم كيفية تنفيذ أمر ما. تأمل المثال التالي، مع استخدام سلسلة الأفكار ومن دونها:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

أجاب النموذج اللغوي الكبير بـ 5، وهي إجابة غير صحيحة. الإجابة الصحيحة هي تفاحة واحدة، وفقًا للحساب (5 -3 -2 + 1 = 1).

إذًا، كيف يمكننا تعليم النموذج اللغوي الكبير تنفيذ ذلك على نحو صحيح؟

لنجرب سلسلة الأفكار. ويعني تطبيق سلسلة الأفكار ما يلي:

1. قدّم للنموذج اللغوي الكبير مثالًا مشابهًا.
1. اعرض العملية الحسابية وكيفية إجرائها بشكل صحيح.
1. قدّم الموجّه الأصلي.

إليك الطريقة:

- الموجّه: «لدى ليزا 7 تفاحات، ترمي تفاحة واحدة، وتعطي 4 تفاحات لبارت، ثم يعيد بارت إليها تفاحة واحدة:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  لدى أليس 5 تفاحات، ترمي 3 تفاحات، وتعطي تفاحتين لبوب، ثم يعيد بوب إليها تفاحة واحدة. كم تفاحة لدى أليس؟»
  الإجابة: 1

لاحظ أننا نكتب موجّهات أطول بكثير، تتضمن مثالًا آخر وعملية حسابية، ثم الموجّه الأصلي، وبذلك نصل إلى الإجابة الصحيحة، وهي 1.

كما ترى، سلسلة الأفكار تقنية قوية جدًا.

### المعرفة المُولَّدة

كثيرًا ما تريد إنشاء موجّه باستخدام بيانات شركتك. وتريد أن يأتي جزء من الموجّه من الشركة، بينما يكون الجزء الآخر هو الموجّه الفعلي الذي تهتم به.

على سبيل المثال، قد يبدو موجّهك هكذا إذا كنت تعمل في مجال التأمين:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

أعلاه، ترى كيفية إنشاء الموجّه باستخدام قالب. يحتوي القالب على عدد من المتغيرات، يُشار إليها بالرمز `{{variable}}`،

والتي ستُستبدل بقيم فعلية من واجهة API الخاصة بالشركة.

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

إليك مثالًا على الشكل الذي قد يبدو عليه الموجّه بعد استبدال المتغيرات بمحتوى من شركتك:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

كما ترى، يقترح أيضًا التأمين على الحياة، وهو ما لا ينبغي أن يفعله. تشير هذه النتيجة إلى ضرورة تحسين الموجّه وتوضيحه بشأن ما يُسمح له باقتراحه. وبعد بعض _التجربة والخطأ_, نتوصل إلى الموجّه التالي:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

لاحظ أن إضافة _النوع_ و _التكلفة_ واستخدام الكلمة المفتاحية _تقييد_ يساعدان النموذج اللغوي الكبير على فهم ما نريده.

والآن نحصل على الاستجابة التالية:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

الغرض من هذا المثال هو توضيح أنه رغم استخدامنا تقنية أساسية مثل _المعرفة المُولَّدة_, فلا نزال بحاجة، في معظم الحالات، إلى تحسين الموجّه للحصول على النتيجة المطلوبة.

### من الأبسط إلى الأعقد

تعتمد فكرة التلقين من الأبسط إلى الأعقد على تقسيم مشكلة أكبر إلى مشكلات فرعية. بهذه الطريقة، تساعد على توجيه النموذج اللغوي الكبير بشأن كيفية «التغلب» على المشكلة الأكبر. ومن الأمثلة الجيدة على ذلك علم البيانات، حيث يمكنك أن تطلب من النموذج تقسيم مشكلة كما يلي:

> الموجّه: كيف أنفذ علم البيانات في 5 خطوات؟

وتكون إجابة مساعد الذكاء الاصطناعي:

1. جمع البيانات
1. تنظيف البيانات
1. تحليل البيانات
1. رسم البيانات
1. عرض البيانات

### التحسين الذاتي ونقد النتائج

لا يمكنك الوثوق بمخرجات الذكاء الاصطناعي التوليدي والنماذج اللغوية الكبيرة، وعليك التحقق منها. ففي نهاية المطاف، لا يقدم لك النموذج اللغوي الكبير إلا ما يُرجح أن يقوله تاليًا، وليس بالضرورة ما هو صحيح. لذا، من الأفضل أن تطلب من النموذج أن ينتقد نفسه، وهذا يقودنا إلى تقنية التحسين الذاتي.

تعمل هذه التقنية باتباع الخطوات التالية:

1. موجّه أولي يطلب من النموذج اللغوي الكبير حل مشكلة
1. يجيب النموذج اللغوي الكبير
1. تنتقد الإجابة وتطلب من الذكاء الاصطناعي تحسينها
1. يجيب النموذج اللغوي الكبير مجددًا، آخذًا هذه المرة بالنقد ومقترحًا الحلول التي توصل إليها

يمكنك تكرار هذه العملية بالعدد الذي تريده من المرات.

إليك مثالًا على استخدام هذه التقنية:

> الموجّه: «أنشئ واجهة API للويب بلغة Python تتضمن مسارات للمنتجات والعملاء»

إجابة الذكاء الاصطناعي:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> الموجّه: اقترح 3 تحسينات على الشيفرة أعلاه

إجابة الذكاء الاصطناعي:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

كما ترى، تحسّن استجابة الذكاء الاصطناعي أعلاه الشيفرة المقترحة الأولى بفضل نقد الإجابة الأولى.

### التلقين المايوتيكي

التلقين المايوتيكي تقنية تشبه التحسين الذاتي، لكنها تركز أكثر على مطالبة النموذج اللغوي الكبير بشرح إجاباته. والهدف هو تقليل التناقضات في مخرجات النموذج لضمان التوصل إلى الإجابة الصحيحة. وسير العمل المتبع هو:

1. اطلب من النموذج اللغوي الكبير الإجابة عن سؤال
1. اطلب من النموذج اللغوي الكبير شرح كل جزء من الإجابة بمزيد من التفصيل.
1. إذا وُجدت تناقضات، فتجاهل الأجزاء المتناقضة.

كرر الخطوتين 2 و3 حتى تراجع جميع الأجزاء وترضى عن الإجابة.

إليك مثالًا على موجّه:

> الموجّه: كيف يمكنني وضع خطة لمواجهة أزمة والحد من آثار جائحة في 5 خطوات؟
> إجابة النموذج اللغوي الكبير:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

لقد حدد 5 خطوات، لكن هل يمكننا معرفة ما إذا كانت صحيحة؟ لنطلب من النموذج اللغوي الكبير شرح كل خطوة:

> الموجّه: اشرح الخطوة الأولى بمزيد من التفصيل. ما المخاطر المرتبطة بالجائحة بالتفصيل؟

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

في هذه المرحلة، نريد التأكد من صحة إجابة النموذج اللغوي الكبير، لذا نطلب منه شرح الخطر الأول بمزيد من التفصيل ونأمل أن يكون متسقًا مع الإجابة أعلاه:

> الموجّه: ما أكبر خطر في أثناء الجائحة، ولماذا؟

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ما أكبر خطرين في أثناء الجائحة؟

```text
The two biggest risks are loss of life and loss of business.
```

في هذه المرحلة، يتسق النموذج اللغوي الكبير في إجابته ويذكر «الحياة» و«الأعمال» بوصفهما الخطرين الأكبر. يمكننا الآن الانتقال إلى الخطوة التالية مع قدر معقول من الثقة. ومع ذلك، ينبغي ألا نثق بالنموذج اللغوي الكبير ثقة عمياء، بل علينا دائمًا التحقق من المخرجات.

## نوّع مخرجاتك

النماذج اللغوية الكبيرة غير حتمية بطبيعتها، ما يعني أنك ستحصل على نتائج مختلفة في كل مرة تستخدم فيها الموجّه نفسه. جرّب الموجّه التالي مثلًا:

> «أنشئ شيفرة لواجهة API للويب بلغة Python»

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

يؤدي تشغيل الموجّه نفسه مرة أخرى إلى إنشاء استجابة مختلفة قليلًا:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> فهل تمثل المخرجات المتنوعة مشكلة؟

يعتمد ذلك على ما تحاول فعله. إذا كنت تريد استجابة محددة، فهذه مشكلة. أما إذا كنت لا تمانع تنوع المخرجات، مثل «أنشئ أي 3 أسئلة عن الجغرافيا»، فلا مشكلة في ذلك.

### استخدام درجة الحرارة لتنويع مخرجاتك

حسنًا، قررنا أننا نريد تقييد المخرجات لتكون أكثر قابلية للتوقع، أي أكثر حتمية. فكيف نفعل ذلك؟

درجة الحرارة قيمة بين 0 و1، حيث تمثل 0 أعلى مستوى من الحتمية، وتمثل 1 أعلى مستوى من التنوع. والقيمة الافتراضية هي 0.7. لنرَ ما يحدث عند تشغيل الموجّه نفسه مرتين مع ضبط درجة الحرارة على 0.1:

> «أنشئ شيفرة لواجهة API للويب بلغة Python»

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

عند تشغيل الموجّه مرة أخرى، نحصل على النتيجة التالية:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

لا يوجد سوى اختلاف طفيف بين هاتين النتيجتين. لنفعل العكس هذه المرة ونضبط درجة الحرارة على 0.9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

وفي المحاولة الثانية، تكون قيمة درجة الحرارة 0.9:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

كما ترى، يصعب تخيل نتائج أكثر تنوعًا من هذه.

> لاحظ أن هناك معلمات أخرى يمكنك تغييرها لتنويع المخرجات، مثل top-k وtop-p وعقوبة التكرار وعقوبة الطول وعقوبة التنوع، لكنها خارج نطاق هذا المنهج.

## الممارسات الجيدة

هناك العديد من الممارسات التي يمكنك تطبيقها لمحاولة الحصول على ما تريد. ستكتشف أسلوبك الخاص كلما زاد استخدامك للتلقين.

إضافةً إلى التقنيات التي تناولناها، هناك بعض الممارسات الجيدة التي يجدر مراعاتها عند تلقين نموذج لغوي كبير (LLM).

إليك بعض الممارسات الجيدة التي يجدر مراعاتها:

- **حدّد السياق**. السياق مهم؛ فكلما زادت التفاصيل التي تحددها، مثل المجال والموضوع وما إلى ذلك، كان ذلك أفضل.
- حدّد طول المخرجات. إذا كنت تريد عددًا محددًا من العناصر أو طولًا معينًا، فاذكره.
- **حدّد المطلوب وطريقة تنفيذه**. تذكّر أن تذكر ما تريده وكيف تريده، مثلًا: «أنشئ واجهة برمجة تطبيقات ويب بلغة Python، تتضمن مسارات للمنتجات والعملاء، وقسّمها إلى 3 ملفات».
- **استخدم القوالب**. غالبًا ما سترغب في إثراء التلقينات ببيانات من شركتك. استخدم القوالب لهذا الغرض. يمكن أن تتضمن القوالب متغيرات تستبدلها ببيانات فعلية.
- **اكتب إملائيًا بشكل صحيح**. قد تقدم لك النماذج اللغوية الكبيرة (LLMs) إجابة صحيحة، لكنك ستحصل على إجابة أفضل إذا كتبت إملائيًا بشكل صحيح.

## المهمة

من جذر المستودع، ثبّت التبعيات اللازمة لمهمة Flask والحل المرجعي.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

شغّل المشروع الابتدائي من جذر المستودع.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

إليك مثالًا برمجيًا بلغة Python يوضح كيفية إنشاء واجهة برمجة تطبيقات بسيطة باستخدام Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

استخدم مساعدًا للذكاء الاصطناعي مثل GitHub Copilot أو ChatGPT، وطبّق تقنية «self-refine» لتحسين الشيفرة.

## الحل

يرجى محاولة حل المهمة بإضافة تلقينات مناسبة إلى الشيفرة.

> [!TIP]
> صغ تلقينًا تطلب فيه تحسينها؛ ومن الجيد تحديد عدد التحسينات. ويمكنك أيضًا أن تطلب تحسينها بطريقة معينة، مثل تحسين البنية أو الأداء أو الأمان، وغير ذلك.

[الحل](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

بعد إيقاف الخادم الابتدائي، شغّل الحل باستخدام بيئة Python نفسها.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## اختبار المعرفة

لماذا أستخدم التلقين بسلسلة الأفكار؟ أعطني إجابة صحيحة واحدة وإجابتين غير صحيحتين.

1. لتعليم النموذج اللغوي الكبير كيفية حل مشكلة.
1. B، لتعليم النموذج اللغوي الكبير العثور على الأخطاء في الشيفرة.
1. C، لتوجيه النموذج اللغوي الكبير إلى ابتكار حلول مختلفة.

A: 1، لأن سلسلة الأفكار تعني توضيح كيفية حل المشكلة للنموذج اللغوي الكبير، وذلك بتزويده بسلسلة من الخطوات وبمسائل مشابهة وشرح كيفية حلها.

## 🚀 تحدٍّ

لقد استخدمت للتو تقنية self-refine في المهمة. اختر أي برنامج أنشأته وفكّر في التحسينات التي ترغب في تطبيقها عليه. ثم استخدم تقنية self-refine لتطبيق التغييرات المقترحة. ما رأيك في النتيجة؟ هل كانت أفضل أم أسوأ؟

## عمل رائع! واصل التعلّم

بعد إكمال هذا الدرس، اطّلع على [مجموعة تعلّم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة تطوير معرفتك بالذكاء الاصطناعي التوليدي!

انتقل إلى الدرس 6، حيث سنطبّق معرفتنا بهندسة التلقين من خلال [إنشاء تطبيقات لتوليد النصوص](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->