# إنشاء مطالبات متقدمة

[![إنشاء مطالبات متقدمة](../../../translated_images/ar/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

لنراجع بعض ما تعلمناه في الفصل السابق:

> هندسة _المطالبات_ هي العملية التي **نوجّه من خلالها النموذج نحو إجابات أكثر صلة** بتقديم تعليمات أو سياق أكثر فائدة.

وهناك أيضًا خطوتان لكتابة المطالبات: إنشاء المطالبة بتقديم السياق ذي الصلة، و_التحسين_، أي كيفية تحسين المطالبة تدريجيًا.

في هذه المرحلة، أصبح لدينا فهم أساسي لكيفية كتابة المطالبات، لكننا بحاجة إلى التعمق أكثر. في هذا الفصل، ستنتقل من تجربة مطالبات مختلفة إلى فهم أسباب تفوق مطالبة على أخرى. ستتعلم كيفية إنشاء المطالبات باتباع بعض التقنيات الأساسية التي يمكن تطبيقها على أي نموذج لغوي كبير (LLM).

## مقدمة

سنتناول المواضيع التالية في هذا الفصل:

- وسّع معرفتك بهندسة المطالبات من خلال تطبيق تقنيات مختلفة على مطالباتك.
- هيّئ مطالباتك لتنويع المخرجات.

## أهداف التعلم

بعد إكمال هذا الدرس، ستتمكن من:

- تطبيق تقنيات هندسة المطالبات التي تحسّن نتائج مطالباتك.
- كتابة مطالبات تنتج مخرجات متنوعة أو حتمية.

## هندسة المطالبات

هندسة المطالبات هي عملية إنشاء مطالبات تنتج النتيجة المرغوبة. هندسة المطالبات أكثر من مجرد كتابة مطالبة نصية. فهي ليست تخصصًا هندسيًا، بل هي مجموعة من التقنيات التي يمكنك تطبيقها للحصول على النتيجة المرغوبة.

### مثال على مطالبة

لنأخذ مطالبة أساسية مثل هذه:

> أنشئ 10 أسئلة عن الجغرافيا.

في هذه المطالبة، أنت تطبّق في الواقع مجموعة من تقنيات المطالبات المختلفة.

لنحللها.

- **السياق**، تحدد أن الموضوع هو «الجغرافيا».
- **تحديد المخرجات**، فأنت تريد ألا يتجاوز عدد الأسئلة 10.

### محدودية المطالبات البسيطة

قد تحصل على النتيجة المرغوبة وقد لا تحصل عليها. ستُنشأ أسئلتك، لكن الجغرافيا موضوع واسع، وقد لا تحصل على ما تريده للأسباب التالية:

- **موضوع واسع**، فأنت لا تعرف إن كانت الأسئلة ستتناول البلدان أو العواصم أو الأنهار وما إلى ذلك.
- **التنسيق**، ماذا لو أردت تنسيق الأسئلة بطريقة معينة؟

كما ترى، هناك الكثير مما ينبغي مراعاته عند إنشاء المطالبات.

حتى الآن، رأينا مثالًا على مطالبة بسيطة، لكن الذكاء الاصطناعي التوليدي قادر على تقديم الكثير مما يساعد الأشخاص في مجموعة متنوعة من الأدوار والقطاعات. لنستكشف بعض التقنيات الأساسية.

### تقنيات كتابة المطالبات

أولًا، علينا أن نفهم أن كتابة المطالبات خاصية _ناشئة_ للنموذج اللغوي الكبير (LLM)، ما يعني أنها ليست ميزة مضمنة في النموذج، بل شيء نكتشفه أثناء استخدامه.

هناك بعض التقنيات الأساسية التي يمكننا استخدامها لكتابة مطالبات لنموذج لغوي كبير. لنستكشفها.

- **المطالبة دون أمثلة (Zero-shot prompting)**، وهي أبسط أشكال كتابة المطالبات. إنها مطالبة واحدة تطلب إجابة من النموذج اللغوي الكبير اعتمادًا على بيانات تدريبه فقط.
- **المطالبة بأمثلة قليلة (Few-shot prompting)**، يوجّه هذا النوع من المطالبات النموذج اللغوي الكبير بتقديم مثال واحد أو أكثر يمكنه الاستناد إليها لتوليد إجابته.
- **سلسلة التفكير (Chain-of-thought)**، يخبر هذا النوع من المطالبات النموذج اللغوي الكبير بكيفية تقسيم المشكلة إلى خطوات.
- **المعرفة المُولَّدة (Generated knowledge)**، لتحسين إجابة المطالبة، يمكنك إضافة حقائق أو معرفة مُولَّدة إلى مطالبتك.
- **من الأقل إلى الأكثر (Least to most)**، مثل سلسلة التفكير، تتعلق هذه التقنية بتقسيم المشكلة إلى سلسلة من الخطوات، ثم طلب تنفيذ هذه الخطوات بالترتيب.
- **التحسين الذاتي (Self-refine)**، تتعلق هذه التقنية بنقد مخرجات النموذج اللغوي الكبير ثم مطالبته بتحسينها.
- **المطالبة المايوتيقية (Maieutic prompting)**. الهدف هنا هو التأكد من صحة إجابة النموذج اللغوي الكبير، وذلك بأن تطلب منه شرح أجزاء مختلفة من الإجابة. وهذا شكل من أشكال التحسين الذاتي.

### المطالبة دون أمثلة

أسلوب المطالبة هذا بسيط جدًا، إذ يتكوّن من مطالبة واحدة. وربما تكون هذه التقنية هي ما تستخدمه عند بدء تعلّمك عن النماذج اللغوية الكبيرة. إليك مثالًا:

- المطالبة: «ما هو علم الجبر؟»
- الإجابة: «الجبر فرع من الرياضيات يدرس الرموز الرياضية والقواعد التي تحكم التعامل مع هذه الرموز.»

### المطالبة بأمثلة قليلة

يساعد أسلوب المطالبة هذا النموذج بتقديم بضعة أمثلة مع الطلب. وهو يتكوّن من مطالبة واحدة تتضمن بيانات إضافية خاصة بالمهمة. إليك مثالًا:

- المطالبة: «اكتب قصيدة بأسلوب شكسبير. إليك بعض الأمثلة على سونيتات شكسبير:
  السونيتة 18: «أأشبّهك بيوم من أيام الصيف؟ أنت أجمل وأكثر اعتدالًا...»
  السونيتة 116: «لا تدعني أعترض سبيل اتحاد العقول الصادقة. فالحب ليس حبًا إن تبدّل حين يجد ما يبدّله...»
  السونيتة 132: «عيناك أحبّهما، وهما، إذ ترثيان لحالي، تعلمان أن قلبك يعذبني بازدرائه...»
  والآن، اكتب سونيتة عن جمال القمر.»
- الإجابة: «في السماء يلمع القمر برفق، بضوء فضي ينشر سحره الرقيق...»

تزوّد الأمثلة النموذج اللغوي الكبير بسياق المخرجات المطلوبة أو تنسيقها أو أسلوبها. وتساعده على فهم المهمة المحددة وتوليد إجابات أكثر دقة وملاءمة.

### سلسلة التفكير

سلسلة التفكير تقنية شيقة جدًا، لأنها تأخذ النموذج اللغوي الكبير عبر سلسلة من الخطوات. والفكرة هي توجيه النموذج بطريقة تجعله يفهم كيفية تنفيذ شيء ما. تأمل المثال التالي، مع سلسلة التفكير ومن دونها:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

أجاب النموذج اللغوي الكبير بالرقم 5، وهي إجابة غير صحيحة. الإجابة الصحيحة هي تفاحة واحدة، وفقًا للعملية الحسابية (5 -3 -2 + 1 = 1).

فكيف يمكننا تعليم النموذج اللغوي الكبير تنفيذ ذلك بشكل صحيح؟

لنجرّب سلسلة التفكير. يتضمن تطبيق سلسلة التفكير ما يلي:

1. قدّم للنموذج اللغوي الكبير مثالًا مشابهًا.
1. وضّح العملية الحسابية وكيفية إجرائها بشكل صحيح.
1. قدّم المطالبة الأصلية.

إليك الطريقة:

- المطالبة: «لدى ليزا 7 تفاحات، ترمي تفاحة واحدة، وتعطي 4 تفاحات لبارت، ثم يعيد لها بارت تفاحة واحدة:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  لدى أليس 5 تفاحات، ترمي 3 تفاحات، وتعطي تفاحتين لبوب، ثم يعيد لها بوب تفاحة واحدة. كم تفاحة لدى أليس؟»
  الإجابة: 1

لاحظ أننا نكتب مطالبات أطول بكثير، مع مثال آخر وعملية حسابية، ثم المطالبة الأصلية، فنصل إلى الإجابة الصحيحة 1.

كما ترى، سلسلة التفكير تقنية قوية جدًا.

### المعرفة المُولَّدة

في كثير من الأحيان، عندما تريد إنشاء مطالبة، قد ترغب في استخدام بيانات شركتك الخاصة. تريد أن يكون جزء من المطالبة مستمدًا من الشركة، وأن يكون الجزء الآخر هو المطالبة الفعلية التي تهمك.

على سبيل المثال، قد تبدو مطالبتك على هذا النحو إذا كنت تعمل في مجال التأمين:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

أعلاه، ترى كيف أُنشئت المطالبة باستخدام قالب. يحتوي القالب على عدد من المتغيرات، المشار إليها بـ `{{variable}}`، والتي ستُستبدل بقيم فعلية من واجهة برمجة التطبيقات الخاصة بالشركة.

إليك مثالًا على ما قد تبدو عليه المطالبة بعد استبدال المتغيرات بمحتوى من شركتك:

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

سيؤدي تمرير هذه المطالبة إلى نموذج لغوي كبير إلى إنتاج إجابة مثل هذه:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

كما ترى، يقترح النموذج أيضًا التأمين على الحياة، وهو ما لا ينبغي له فعله. تشير هذه النتيجة إلى أننا بحاجة إلى تحسين المطالبة بجعلها أوضح بشأن ما يمكن أن تسمح به. وبعد بعض _التجربة والخطأ_، نتوصل إلى المطالبة التالية:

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

لاحظ أن إضافة _النوع_ و_التكلفة_، واستخدام الكلمة المفتاحية _قيّد_، يساعدان النموذج اللغوي الكبير على فهم ما نريده.

والآن نحصل على الإجابة التالية:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

يهدف هذا المثال إلى إظهار أننا، رغم استخدامنا تقنية أساسية مثل _المعرفة المُولَّدة_، لا نزال بحاجة إلى تحسين المطالبة في معظم الحالات للحصول على النتيجة المرغوبة.

### من الأقل إلى الأكثر

تتمثل فكرة المطالبة من الأقل إلى الأكثر في تقسيم مشكلة كبيرة إلى مشكلات فرعية. وبهذه الطريقة، تساعد في توجيه النموذج اللغوي الكبير إلى كيفية «التغلب» على المشكلة الكبيرة. ومن الأمثلة الجيدة على ذلك علم البيانات، إذ يمكنك أن تطلب من النموذج تقسيم مشكلة على النحو التالي:

> المطالبة: كيف أنفذ علم البيانات في 5 خطوات؟

وستكون إجابة مساعدك الذكي:

1. اجمع البيانات
1. نظّف البيانات
1. حلّل البيانات
1. اعرض البيانات في رسوم بيانية
1. قدّم البيانات

### التحسين الذاتي ونقد النتائج

لا يمكنك الوثوق بمخرجات الذكاء الاصطناعي التوليدي والنماذج اللغوية الكبيرة. عليك التحقق منها. ففي نهاية المطاف، لا يقدم لك النموذج اللغوي الكبير إلا ما يُرجح أن يقوله تاليًا، لا ما هو صحيح. لذلك، من الجيد أن تطلب من النموذج نقد إجابته، وهذا يقودنا إلى تقنية التحسين الذاتي.

تعمل هذه التقنية باتباع الخطوات التالية:

1. مطالبة أولية تطلب من النموذج اللغوي الكبير حل مشكلة
1. يجيب النموذج اللغوي الكبير
1. تنقد الإجابة وتطلب من الذكاء الاصطناعي تحسينها
1. يجيب النموذج اللغوي الكبير مرة أخرى، مع أخذ النقد في الاعتبار واقتراح الحلول التي توصل إليها

يمكنك تكرار هذه العملية بالقدر الذي تريده.

إليك مثال على استخدام هذه التقنية:

> المطالبة: «أنشئ واجهة برمجة تطبيقات ويب بلغة Python تتضمن مسارات للمنتجات والعملاء»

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

> المطالبة: اقترح 3 تحسينات على الشيفرة أعلاه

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

كما ترى، تحسّن إجابة الذكاء الاصطناعي أعلاه الشيفرة المقترحة أولًا، بفضل نقد الإجابة الأولى.

### المطالبة المايوتيقية

المطالبة المايوتيقية تقنية شبيهة بالتحسين الذاتي، لكنها تركز أكثر على طلب شرح الإجابة من النموذج اللغوي الكبير. والهدف هو تقليل التناقضات في مخرجاته لضمان وصوله إلى الإجابة الصحيحة. إليك سير العمل الذي ينبغي اتباعه:

1. اطلب من النموذج اللغوي الكبير الإجابة عن سؤال
1. اطلب من النموذج شرح كل جزء من الإجابة بمزيد من التفصيل.
1. إذا وُجدت تناقضات، فتجاهل الأجزاء المتناقضة.

كرر الخطوتين 2 و3 حتى تراجع كل الأجزاء وتشعر بالرضا عن الإجابة.

إليك مثال على مطالبة:

> المطالبة: كيف يمكنني إنشاء خطة أزمة للتخفيف من آثار جائحة في 5 خطوات؟
> إجابة النموذج اللغوي الكبير:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

لقد حدّد 5 خطوات، لكن هل يمكننا التحقق من صحتها؟ لنطلب من النموذج اللغوي الكبير شرح كل خطوة:

> المطالبة: اشرح الخطوة الأولى بمزيد من التفصيل، وما مخاطر الجائحة بالتفصيل؟

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

في هذه المرحلة، نريد التأكد من صحة إجابة النموذج اللغوي الكبير، لذلك نطلب منه شرح الخطر الأول بمزيد من التفصيل، ونأمل أن يكون متسقًا مع الإجابة أعلاه:

> المطالبة: ما أكبر خطر في الجائحة، ولماذا؟

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ما أكبر خطرين في الجائحة؟

```text
The two biggest risks are loss of life and loss of business.
```

في هذه المرحلة، تتسق إجابة النموذج اللغوي الكبير وتذكر «الحياة» و«الأعمال» باعتبارهما أكبر خطرين. يمكننا الآن الانتقال إلى الخطوة التالية بشيء من الثقة. ومع ذلك، ينبغي ألا نثق بالنموذج اللغوي الكبير دون تمحيص، بل يجب دائمًا التحقق من المخرجات.

## نوّع مخرجاتك

النماذج اللغوية الكبيرة غير حتمية بطبيعتها، ما يعني أنك ستحصل على نتائج مختلفة في كل مرة تنفذ فيها المطالبة نفسها. جرّب المطالبة التالية، على سبيل المثال:

> «أنشئ شيفرة لواجهة برمجة تطبيقات ويب بلغة Python»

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

يؤدي تشغيل المطالبة نفسها مرة أخرى إلى إنشاء إجابة مختلفة قليلًا:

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

> إذن، هل تنوع المخرجات مشكلة؟

يعتمد ذلك على ما تحاول فعله. إذا كنت تريد إجابة محددة، فهذه مشكلة. أما إذا كنت لا تمانع تنوع المخرجات، مثل «أنشئ أي 3 أسئلة عن الجغرافيا»، فليست مشكلة.

### استخدام درجة الحرارة لتنويع المخرجات

حسنًا، قررنا إذن أننا نريد تقييد المخرجات لتكون أكثر قابلية للتوقع، أي أكثر حتمية. كيف نفعل ذلك؟

درجة الحرارة قيمة تتراوح بين 0 و1، حيث تكون 0 الأكثر حتمية و1 الأكثر تنوعًا. القيمة الافتراضية هي 0.7. لنرَ ما يحدث عند تشغيل المطالبة نفسها مرتين بدرجة حرارة مضبوطة على 0.1:

> «أنشئ شيفرة لواجهة برمجة تطبيقات ويب بلغة Python»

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

يؤدي تشغيل المطالبة مرة أخرى إلى النتيجة التالية:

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

لا يوجد سوى اختلاف طفيف بين هاتين المخرجتين. لنجرب العكس هذه المرة، ولنضبط درجة الحرارة على 0.9:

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

والمحاولة الثانية بقيمة درجة حرارة 0.9:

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

كما ترى، لا يمكن أن تكون النتائج أكثر تنوعًا مما هي عليه.

> ملاحظة: هناك مزيد من المعلمات التي يمكنك تغييرها لتنويع المخرجات، مثل top-k وtop-p وعقوبة التكرار وعقوبة الطول وعقوبة التنوع، لكنها خارج نطاق هذا المنهج.

## الممارسات الجيدة

هناك العديد من الممارسات التي يمكنك تطبيقها لمحاولة الحصول على ما تريد. ستجد أسلوبك الخاص كلما ازداد استخدامك للتلقين.

بالإضافة إلى التقنيات التي تناولناها، هناك بعض الممارسات الجيدة التي ينبغي مراعاتها عند تلقين نموذج لغوي كبير.

إليك بعض الممارسات الجيدة التي ينبغي مراعاتها:

- **حدّد السياق**. السياق مهم، وكلما أمكنك تحديد المجال والموضوع وما إلى ذلك، كان ذلك أفضل.
- حدّد المخرجات. إذا كنت تريد عددًا محددًا من العناصر أو طولًا معينًا، فحدّده.
- **حدّد المطلوب وكيفية تنفيذه معًا**. تذكّر أن تذكر ما تريده وكيف تريده، على سبيل المثال: "أنشئ واجهة برمجة تطبيقات ويب بلغة Python تتضمن مسارات للمنتجات والعملاء، وقسّمها إلى 3 ملفات".
- **استخدم القوالب**. غالبًا ما سترغب في إثراء مطالباتك ببيانات من شركتك. استخدم القوالب لتحقيق ذلك. يمكن أن تتضمن القوالب متغيرات تستبدلها ببيانات فعلية.
- **اكتب بشكل صحيح**. قد تقدم لك النماذج اللغوية الكبيرة إجابة صحيحة، لكنك ستحصل على إجابة أفضل إذا كتبت بشكل صحيح.

## المهمة

من جذر المستودع، ثبّت التبعيات اللازمة لمهمة Flask والحل المرجعي.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

شغّل المشروع الأولي من جذر المستودع.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

إليك مثالًا برمجيًا بلغة Python يوضّح كيفية إنشاء واجهة برمجة تطبيقات بسيطة باستخدام Flask:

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

استخدم مساعدًا للذكاء الاصطناعي مثل GitHub Copilot أو ChatGPT، وطبّق تقنية «التحسين الذاتي» لتحسين الشيفرة.

## الحل

يُرجى محاولة حل المهمة بإضافة مطالبات مناسبة إلى الشيفرة.

> [!TIP]
> صغ مطالبة تطلب منه إجراء تحسينات، ومن الجيد تحديد عدد التحسينات. يمكنك أيضًا أن تطلب تحسينه بطريقة معينة، مثل تحسين البنية أو الأداء أو الأمان، وغير ذلك.

[الحل](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

بعد إيقاف خادم المشروع الأولي، شغّل الحل باستخدام بيئة Python نفسها.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## اختبار المعرفة

لماذا قد أستخدم التلقين بسلسلة الأفكار؟ اعرض لي إجابة صحيحة واحدة وإجابتين غير صحيحتين.

1. لتعليم النموذج اللغوي الكبير كيفية حل مشكلة.
1. ب، لتعليم النموذج اللغوي الكبير العثور على أخطاء في الشيفرة.
1. ج، لتوجيه النموذج اللغوي الكبير إلى ابتكار حلول مختلفة.

أ: 1، لأن التلقين بسلسلة الأفكار يتمحور حول توضيح كيفية حل مشكلة للنموذج اللغوي الكبير، وذلك بتزويده بسلسلة من الخطوات، وبمسائل مشابهة وشرح كيفية حلها.

## 🚀 تحدٍّ

لقد استخدمت للتو تقنية التحسين الذاتي في المهمة. اختر أي برنامج أنشأته وفكّر في التحسينات التي تود تطبيقها عليه. ثم استخدم تقنية التحسين الذاتي لتطبيق التغييرات المقترحة. ما رأيك في النتيجة، هل كانت أفضل أم أسوأ؟

## أحسنت! واصل تعلّمك

بعد إكمال هذا الدرس، اطّلع على [مجموعة تعلّم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة تطوير معرفتك بالذكاء الاصطناعي التوليدي!

انتقل إلى الدرس 6، حيث سنطبّق معرفتنا بهندسة المطالبات من خلال [إنشاء تطبيقات لتوليد النصوص](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->