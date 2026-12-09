# ساخت پرامپت‌های پیشرفته

[![ساخت پرامپت‌های پیشرفته](../../../translated_images/fa/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

بیایید برخی از آموخته‌های فصل قبل را مرور کنیم:

> _مهندسی_ پرامپت فرایندی است که از طریق آن، با ارائه دستورالعمل‌ها یا زمینه‌ای مفیدتر، **مدل را به‌سمت پاسخ‌های مرتبط‌تر هدایت می‌کنیم**.

نوشتن پرامپت‌ها دو مرحله هم دارد: ساخت پرامپت با ارائه زمینه مرتبط، و _بهینه‌سازی_ آن؛ یعنی بهبود تدریجی پرامپت.

در این مرحله، درک مقدماتی‌ای از نحوه نوشتن پرامپت‌ها داریم، اما باید عمیق‌تر شویم. در این فصل، از آزمودن پرامپت‌های گوناگون به درک این موضوع می‌رسید که چرا یک پرامپت از پرامپت دیگر بهتر است. یاد می‌گیرید چگونه با پیروی از چند تکنیک پایه که برای هر LLM قابل‌استفاده‌اند، پرامپت بسازید.

## مقدمه

در این فصل، موضوعات زیر را پوشش می‌دهیم:

- با به‌کارگیری تکنیک‌های گوناگون در پرامپت‌هایتان، دانش خود را در زمینه مهندسی پرامپت گسترش دهید.
- پیکربندی پرامپت‌هایتان برای تغییر خروجی.

## اهداف یادگیری

پس از تکمیل این درس، می‌توانید:

- تکنیک‌های مهندسی پرامپت را که نتیجه پرامپت‌هایتان را بهبود می‌دهند، به‌کار ببرید.
- پرامپت‌دهی‌ای انجام دهید که خروجی متنوع یا قطعی تولید کند.

## مهندسی پرامپت

مهندسی پرامپت فرایند ساخت پرامپت‌هایی است که نتیجه دلخواه را تولید می‌کنند. مهندسی پرامپت چیزی فراتر از نوشتن یک پرامپت متنی است. مهندسی پرامپت یک رشته مهندسی نیست؛ بیشتر مجموعه‌ای از تکنیک‌هاست که می‌توانید برای رسیدن به نتیجه دلخواه به‌کار ببرید.

### نمونه‌ای از یک پرامپت

بیایید یک پرامپت ساده مانند این را در نظر بگیریم:

> 10 پرسش درباره جغرافیا ایجاد کن.

در این پرامپت، در واقع مجموعه‌ای از تکنیک‌های مختلف پرامپت را به‌کار می‌برید.

بیایید آن را تجزیه کنیم.

- **زمینه**، مشخص می‌کنید که موضوع باید «جغرافیا» باشد.
- **محدود کردن خروجی**، می‌خواهید تعداد پرسش‌ها از 10 بیشتر نشود.

### محدودیت‌های پرامپت‌دهی ساده

ممکن است به نتیجه دلخواه برسید یا نرسید. پرسش‌هایتان تولید می‌شوند، اما جغرافیا موضوع گسترده‌ای است و به‌دلایل زیر ممکن است آنچه را می‌خواهید دریافت نکنید:

- **موضوع گسترده**، نمی‌دانید پرسش‌ها درباره کشورها، پایتخت‌ها، رودخانه‌ها و مانند آن خواهند بود یا نه.
- **قالب**، اگر می‌خواستید پرسش‌ها قالب‌بندی مشخصی داشته باشند چه؟

همان‌طور که می‌بینید، هنگام ساخت پرامپت‌ها باید موارد زیادی را در نظر گرفت.

تا اینجا نمونه‌ای از یک پرامپت ساده را دیدیم، اما هوش مصنوعی مولد توانایی‌های بسیار بیشتری دارد و می‌تواند به افراد در نقش‌ها و صنایع گوناگون کمک کند. در ادامه چند تکنیک پایه را بررسی می‌کنیم.

### تکنیک‌های پرامپت‌دهی

ابتدا باید بدانیم که پرامپت‌دهی خاصیتی _برآمده_ از یک LLM است؛ یعنی این قابلیتی نیست که در مدل تعبیه شده باشد، بلکه چیزی است که با استفاده از مدل کشف می‌کنیم.

چند تکنیک پایه وجود دارد که می‌توانیم برای پرامپت‌دهی به یک LLM به‌کار ببریم. بیایید آن‌ها را بررسی کنیم.

- **پرامپت‌دهی صفرنمونه‌ای**، این ابتدایی‌ترین شکل پرامپت‌دهی است. این روش شامل یک پرامپت منفرد است که صرفاً بر اساس داده‌های آموزشی LLM درخواست پاسخ می‌کند.
- **پرامپت‌دهی چندنمونه‌ای**، این نوع پرامپت‌دهی با ارائه یک یا چند نمونه که LLM می‌تواند برای تولید پاسخ خود از آن‌ها کمک بگیرد، آن را هدایت می‌کند.
- **زنجیره‌فکر**، این نوع پرامپت‌دهی به LLM می‌گوید چگونه مسئله را به چند مرحله تقسیم کند.
- **دانش تولیدشده**، برای بهبود پاسخ یک پرامپت، می‌توانید علاوه بر پرامپت، واقعیت‌ها یا دانش تولیدشده‌ای نیز ارائه دهید.
- **از کم به زیاد**، مانند زنجیره‌فکر، این تکنیک به تقسیم مسئله به مجموعه‌ای از مراحل می‌پردازد و سپس می‌خواهد این مراحل به‌ترتیب انجام شوند.
- **خوداصلاحی**، این تکنیک شامل نقد خروجی LLM و سپس درخواست بهبود آن است.
- **پرامپت‌دهی مایوتیک**. در این روش می‌خواهید مطمئن شوید پاسخ LLM درست است و از آن می‌خواهید بخش‌های گوناگون پاسخ را توضیح دهد. این نوعی خوداصلاحی است.

### پرامپت‌دهی صفرنمونه‌ای

این شیوه پرامپت‌دهی بسیار ساده است و از یک پرامپت منفرد تشکیل می‌شود. احتمالاً هنگام شروع یادگیری درباره LLMها از همین تکنیک استفاده می‌کنید. نمونه‌ای از آن:

- پرامپت: «جبر چیست؟»
- پاسخ: «جبر شاخه‌ای از ریاضیات است که نمادهای ریاضی و قواعد دست‌کاری این نمادها را بررسی می‌کند.»

### پرامپت‌دهی چندنمونه‌ای

این شیوه پرامپت‌دهی با ارائه چند نمونه همراه درخواست، به مدل کمک می‌کند. این روش شامل یک پرامپت منفرد به‌همراه داده‌های اضافیِ ویژه وظیفه است. نمونه‌ای از آن:

- پرامپت: «شعری به سبک شکسپیر بنویس. در ادامه چند نمونه از غزل‌های شکسپیر آمده است:
  غزل 18: «آیا تو را به روزی تابستانی مانند کنم؟ تو از آن دل‌انگیزتر و معتدل‌تری...»
  غزل 116: «مگذار میان پیوند دو جانِ راستین مانعی قرار گیرد. عشق، عشق نیست اگر با دگرگونی دگرگون شود...»
  غزل 132: «چشمانت را دوست دارم، و آن‌ها، چون بر من دل می‌سوزانند، می‌دانند که قلبت با بی‌اعتنایی عذابم می‌دهد...»
  حالا غزلی درباره زیبایی ماه بنویس.»
- پاسخ: «ماه در آسمان نرم و آرام می‌درخشد، با نوری سیمین که لطافتی دلنشین می‌افشاند...»

نمونه‌ها زمینه، قالب یا سبک خروجی دلخواه را در اختیار LLM می‌گذارند. آن‌ها کمک می‌کنند مدل وظیفه مشخص را درک کند و پاسخ‌هایی دقیق‌تر و مرتبط‌تر تولید کند.

### زنجیره‌فکر

زنجیره‌فکر تکنیکی بسیار جالب است، زیرا LLM را از مجموعه‌ای از مراحل عبور می‌دهد. ایده این است که LLM را به‌گونه‌ای راهنمایی کنیم که بفهمد چگونه کاری را انجام دهد. نمونه زیر را با زنجیره‌فکر و بدون آن در نظر بگیرید:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM پاسخ 5 را می‌دهد که نادرست است. پاسخ درست 1 سیب است، با توجه به محاسبه (5 -3 -2 + 1 = 1).

پس چطور می‌توانیم به LLM یاد بدهیم این کار را درست انجام دهد؟

بیایید زنجیره‌فکر را امتحان کنیم. به‌کارگیری زنجیره‌فکر یعنی:

1. یک نمونه مشابه به LLM بدهید.
1. محاسبه و روش انجام درست آن را نشان دهید.
1. پرامپت اصلی را ارائه دهید.

روش کار:

- پرامپت: «لیسا 7 سیب دارد، 1 سیب را دور می‌اندازد، 4 سیب به بارت می‌دهد و بارت یکی را پس می‌دهد:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  آلیس 5 سیب دارد، 3 سیب را دور می‌اندازد، 2 سیب به باب می‌دهد و باب یکی را پس می‌دهد. آلیس چند سیب دارد؟»
  پاسخ: 1

توجه کنید که با نوشتن پرامپت‌هایی بسیار طولانی‌تر و افزودن یک نمونه دیگر، یک محاسبه و سپس پرامپت اصلی، به پاسخ درست 1 می‌رسیم.

همان‌طور که می‌بینید، زنجیره‌فکر تکنیکی بسیار قدرتمند است.

### دانش تولیدشده

اغلب هنگام ساخت پرامپت می‌خواهید از داده‌های شرکت خودتان استفاده کنید. می‌خواهید بخشی از پرامپت از شرکت گرفته شود و بخش دیگر همان پرامپتی باشد که به آن نیاز دارید.

برای نمونه، اگر در صنعت بیمه باشید، پرامپتتان می‌تواند چنین شکلی داشته باشد:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

در بالا می‌بینید که پرامپت با استفاده از یک الگو ساخته شده است. در این الگو چند متغیر وجود دارد که با `{{variable}}` مشخص شده‌اند و با مقادیر واقعیِ دریافتی از API شرکت جایگزین می‌شوند.

نمونه‌ای از شکل پرامپت پس از جایگزینی متغیرها با محتوای شرکت شما:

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

اجرای این پرامپت از طریق یک LLM پاسخی مانند این تولید می‌کند:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

همان‌طور که می‌بینید، بیمه عمر را هم پیشنهاد می‌کند؛ درحالی‌که نباید چنین کند. این نتیجه نشان می‌دهد که باید با روشن‌تر کردن آنچه پرامپت مجاز می‌داند، آن را بهینه کنیم. پس از کمی _آزمون‌وخطا_، به پرامپت زیر می‌رسیم:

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

توجه کنید که افزودن _نوع_ و _هزینه_ و همچنین استفاده از کلیدواژه _محدود کردن_ به LLM کمک می‌کند خواسته ما را درک کند.

اکنون پاسخ زیر را دریافت می‌کنیم:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

هدف این نمونه نشان دادن این بود که با وجود استفاده از تکنیکی پایه مانند _دانش تولیدشده_، در بیشتر موارد همچنان باید پرامپت را بهینه کنیم تا به نتیجه دلخواه برسیم.

### از کم به زیاد

ایده پرامپت‌دهی از کم به زیاد، تقسیم یک مسئله بزرگ‌تر به مسائل فرعی است. به این ترتیب، به هدایت LLM کمک می‌کنید تا مسئله بزرگ‌تر را «حل‌وفصل» کند. علم داده نمونه خوبی است؛ می‌توانید از LLM بخواهید مسئله را به این شکل تقسیم کند:

> پرامپت: علم داده را چگونه می‌توان در 5 مرحله انجام داد؟

دستیار هوش مصنوعی شما این‌گونه پاسخ می‌دهد:

1. گردآوری داده‌ها
1. پاک‌سازی داده‌ها
1. تحلیل داده‌ها
1. ترسیم داده‌ها
1. ارائه داده‌ها

### خوداصلاحی، نقد نتایج

در هوش مصنوعی مولد و LLMها، نمی‌توانید به خروجی اعتماد کنید. باید آن را بررسی کنید. در نهایت، LLM فقط چیزی را به شما ارائه می‌کند که به‌احتمال زیاد بعدی گفته می‌شود، نه چیزی را که درست است. بنابراین بهتر است از LLM بخواهید خودش را نقد کند؛ این ما را به تکنیک خوداصلاحی می‌رساند.

روش کار به این صورت است که مراحل زیر را دنبال می‌کنید:

1. پرامپت اولیه برای درخواست حل یک مسئله از LLM
1. پاسخ LLM
1. پاسخ را نقد می‌کنید و از هوش مصنوعی می‌خواهید آن را بهبود دهد
1. LLM دوباره پاسخ می‌دهد؛ این بار با در نظر گرفتن نقد و پیشنهاد راه‌حل‌هایی که به آن‌ها رسیده است

می‌توانید این فرایند را هر چند بار که می‌خواهید تکرار کنید.

نمونه‌ای از به‌کارگیری این تکنیک:

> پرامپت: «یک Web API در Python با مسیرهای محصولات و مشتریان ایجاد کن»

پاسخ هوش مصنوعی:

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

> پرامپت: 3 بهبود برای کد بالا پیشنهاد بده

پاسخ هوش مصنوعی:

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

همان‌طور که می‌بینید، پاسخ هوش مصنوعی بالا با نقد پاسخ نخست، کدی را که در ابتدا پیشنهاد شده بود بهبود می‌دهد.

### پرامپت‌دهی مایوتیک

پرامپت‌دهی مایوتیک تکنیکی شبیه به خوداصلاحی است، اما بیشتر بر درخواست از LLM برای توضیح دادن پاسخ خود تمرکز دارد. هدف، کاهش ناسازگاری‌ها در خروجی LLM است تا مطمئن شویم به پاسخ درست می‌رسد. روند کار به این صورت است:

1. از LLM بخواهید به یک پرسش پاسخ دهد
1. برای هر بخش از پاسخ، از LLM بخواهید آن را با جزئیات بیشتری توضیح دهد.
1. اگر ناسازگاری‌هایی وجود داشت، بخش‌های ناسازگار را کنار بگذارید.

مراحل 2 و 3 را تکرار کنید تا همه بخش‌ها را بررسی کرده باشید و از پاسخ رضایت داشته باشید.

نمونه‌ای از یک پرامپت:

> پرامپت: چگونه می‌توانم در 5 مرحله برنامه‌ای برای مهار یک همه‌گیری ایجاد کنم؟
> پاسخ LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

پنج مرحله شناسایی شده است، اما آیا می‌توانیم درستی آن را تعیین کنیم؟ از LLM بخواهیم هر مرحله را توضیح دهد:

> پرامپت: مرحله نخست را با جزئیات بیشتری توضیح بده؛ خطرهای همه‌گیری چیستند؟

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

در این مرحله می‌خواهیم مطمئن شویم که LLM درست می‌گوید؛ بنابراین از آن می‌خواهیم نخستین خطر را با جزئیات بیشتری توضیح دهد و امیدواریم پاسخ با توضیحات بالا سازگار باشد:

> پرامپت: در یک همه‌گیری، بزرگ‌ترین خطر کدام است و چرا؟

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> دو خطر بزرگ در یک همه‌گیری کدام‌اند؟

```text
The two biggest risks are loss of life and loss of business.
```

در این مرحله، LLM پاسخ‌های سازگاری می‌دهد و «زندگی» و «کسب‌وکار» را به‌عنوان دو خطر اصلی نام می‌برد. اکنون می‌توانیم با اطمینان نسبتاً خوبی به مرحله بعد برویم. بااین‌حال، نباید کورکورانه به LLM اعتماد کنیم؛ همیشه باید خروجی را بررسی کنیم.

## تنوع در خروجی

LLMها ذاتاً غیردترمینستیک هستند؛ یعنی هر بار که همان پرامپت را اجرا کنید، نتایج متفاوتی می‌گیرید. برای نمونه، پرامپت زیر را امتحان کنید:

> «برای یک Web API در Python کد تولید کن»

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

اجرای دوباره همان پرامپت پاسخی کمی متفاوت تولید می‌کند:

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

> پس آیا تنوع در خروجی مشکل‌ساز است؟

بستگی دارد می‌خواهید چه کاری انجام دهید. اگر پاسخ مشخصی می‌خواهید، بله، مشکل‌ساز است. اگر با خروجی متنوعی مانند «هر 3 پرسشی که درباره جغرافیا خواستی تولید کن» مشکلی ندارید، مسئله‌ای نیست.

### استفاده از دما برای تغییر خروجی

بسیار خب، تصمیم گرفته‌ایم خروجی را محدود کنیم تا قابل‌پیش‌بینی‌تر، یعنی قطعی‌تر شود. چطور این کار را انجام دهیم؟

دما مقداری بین 0 و 1 است؛ 0 قطعی‌ترین و 1 متنوع‌ترین حالت را نشان می‌دهد. مقدار پیش‌فرض 0.7 است. ببینیم با دو بار اجرای یک پرامپت یکسان و دمای تنظیم‌شده روی 0.1 چه اتفاقی می‌افتد:

> «برای یک Web API در Python کد تولید کن»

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

اجرای دوباره پرامپت، این نتیجه را به ما می‌دهد:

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

تفاوت این دو خروجی بسیار ناچیز است. این بار برعکس عمل کنیم و دما را روی 0.9 تنظیم کنیم:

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

و تلاش دوم با مقدار دمای 0.9:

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

همان‌طور که می‌بینید، نتایج نمی‌توانند متنوع‌تر از این باشند.

> توجه کنید که پارامترهای دیگری هم وجود دارند که می‌توانید برای تغییر خروجی تنظیم کنید، مانند top-k، top-p، جریمه تکرار، جریمه طول و جریمه تنوع؛ اما این موارد خارج از محدوده این برنامه آموزشی هستند.

## رویه‌های خوب

روش‌های زیادی وجود دارد که می‌توانید برای تلاش در جهت رسیدن به خواسته‌تان به کار ببرید. هرچه بیشتر از پرامپت‌نویسی استفاده کنید، سبک خودتان را پیدا خواهید کرد.

علاوه بر تکنیک‌هایی که بررسی کردیم، هنگام پرامپت‌نویسی برای یک LLM، چند روش خوب دیگر هم هست که باید در نظر بگیرید.

در ادامه چند روش خوب برای در نظر گرفتن آمده است:

- **زمینه را مشخص کنید**. زمینه اهمیت دارد؛ هرچه مواردی مثل حوزه، موضوع و غیره را دقیق‌تر مشخص کنید، نتیجه بهتر خواهد بود.
- خروجی را محدود کنید. اگر تعداد مشخصی مورد یا طول مشخصی می‌خواهید، آن را بیان کنید.
- **هم خواسته‌تان را مشخص کنید و هم شیوه را**. یادتان باشد هم بگویید چه می‌خواهید و هم بگویید آن را چطور می‌خواهید؛ برای مثال «یک Web API با Python و مسیرهای products و customers بساز و آن را به ۳ فایل تقسیم کن».
- **از قالب‌ها استفاده کنید**. اغلب می‌خواهید پرامپت‌هایتان را با داده‌های شرکتتان غنی کنید. برای این کار از قالب‌ها استفاده کنید. قالب‌ها می‌توانند متغیرهایی داشته باشند که آن‌ها را با داده‌های واقعی جایگزین می‌کنید.
- **درست بنویسید**. ممکن است LLMها پاسخ درستی به شما بدهند، اما اگر درست بنویسید، پاسخ بهتری دریافت خواهید کرد.

## تمرین

از ریشهٔ مخزن، وابستگی‌های تمرین Flask و راه‌حل مرجع را نصب کنید.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

برنامهٔ آغازین را از ریشهٔ مخزن اجرا کنید.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

در اینجا کدی به زبان Python آمده است که نحوهٔ ساخت یک API ساده با استفاده از Flask را نشان می‌دهد:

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

از یک دستیار هوش مصنوعی مانند GitHub Copilot یا ChatGPT استفاده کنید و تکنیک «خودبازبینی» (self-refine) را برای بهبود کد به کار ببرید.

## راه‌حل

لطفاً تلاش کنید با افزودن پرامپت‌های مناسب به کد، تمرین را حل کنید.

> [!TIP]
> پرامپتی بنویسید که از آن بخواهد کد را بهبود دهد؛ بهتر است تعداد بهبودها را محدود کنید. همچنین می‌توانید بخواهید آن را به شیوه‌ای خاص، مثلاً از نظر معماری، کارایی، امنیت و غیره، بهبود دهد.

[راه‌حل](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

پس از متوقف کردن سرور برنامهٔ آغازین، راه‌حل را با استفاده از همان محیط Python اجرا کنید.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## سنجش دانش

چرا باید از پرامپت‌نویسی زنجیرهٔ تفکر استفاده کنم؟ یک پاسخ درست و ۲ پاسخ نادرست نشان بده.

1. برای آموزش نحوهٔ حل مسئله به LLM.
1. B، برای آموزش یافتن خطاهای کد به LLM.
1. C، برای دستور دادن به LLM تا راه‌حل‌های مختلفی ارائه دهد.

پاسخ: ۱، چون زنجیرهٔ تفکر یعنی نشان دادن نحوهٔ حل مسئله به LLM از طریق ارائهٔ مجموعه‌ای از گام‌ها، و مسائل مشابه و چگونگی حل آن‌ها.

## 🚀 چالش

در تمرین، همین الان از تکنیک خودبازبینی استفاده کردید. یکی از برنامه‌هایی را که ساخته‌اید انتخاب کنید و به این فکر کنید که دوست دارید چه بهبودهایی روی آن اعمال کنید. حالا از تکنیک خودبازبینی برای اعمال تغییرات پیشنهادی استفاده کنید. نتیجه را چطور دیدید؛ بهتر بود یا بدتر؟

## آفرین! یادگیری‌تان را ادامه دهید

پس از تکمیل این درس، برای ادامهٔ افزایش دانش خود در زمینهٔ هوش مصنوعی مولد، مجموعهٔ [یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ما را ببینید!

به درس ۶ بروید؛ در آنجا دانش خود دربارهٔ مهندسی پرامپت را با [ساخت برنامه‌های تولید متن](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) به کار خواهیم گرفت.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->