# ایجاد پرامپت‌های پیشرفته

[![ایجاد پرامپت‌های پیشرفته](../../../translated_images/fa/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

بیایید برخی از آموخته‌های فصل قبل را مرور کنیم:

> مهندسی _پرامپت_ فرایندی است که طی آن **مدل را به‌سوی پاسخ‌های مرتبط‌تر هدایت می‌کنیم** و این کار را با ارائهٔ دستورالعمل‌ها یا زمینهٔ مفیدتر انجام می‌دهیم.

نوشتن پرامپت‌ها نیز دو مرحله دارد: ساخت پرامپت با ارائهٔ زمینهٔ مرتبط و _بهینه‌سازی_, برای بهبود تدریجی پرامپت.

تا اینجا درک مقدماتی‌ای از چگونگی نوشتن پرامپت‌ها به دست آورده‌ایم، اما باید عمیق‌تر شویم. در این فصل، از آزمودن پرامپت‌های گوناگون به درک این موضوع می‌رسید که چرا یک پرامپت از پرامپت دیگر بهتر است. یاد می‌گیرید چگونه با پیروی از چند تکنیک پایه که برای هر LLM قابل استفاده‌اند، پرامپت بسازید.

## مقدمه

در این فصل، موضوعات زیر را بررسی می‌کنیم:

- دانش خود را در زمینهٔ مهندسی پرامپت گسترش دهید و تکنیک‌های مختلف را روی پرامپت‌هایتان به کار ببرید.
- پیکربندی پرامپت‌ها برای تغییر خروجی.

## اهداف یادگیری

پس از تکمیل این درس، می‌توانید:

- تکنیک‌های مهندسی پرامپت را به کار ببرید که نتیجهٔ پرامپت‌هایتان را بهبود می‌دهند.
- پرامپت‌دهی با خروجی‌های متنوع یا قطعی انجام دهید.

## مهندسی پرامپت

مهندسی پرامپت فرایند ساخت پرامپت‌هایی است که نتیجهٔ دلخواه را تولید می‌کنند. مهندسی پرامپت چیزی فراتر از صرفاً نوشتن یک پرامپت متنی است. مهندسی پرامپت یک رشتهٔ مهندسی نیست؛ بلکه مجموعه‌ای از تکنیک‌هاست که می‌توانید برای دستیابی به نتیجهٔ دلخواه به کار ببرید.

### نمونه‌ای از یک پرامپت

یک پرامپت ساده مانند این را در نظر بگیریم:

> ۱۰ پرسش دربارهٔ جغرافیا تولید کن.

در این پرامپت، در واقع مجموعه‌ای از تکنیک‌های مختلف پرامپت‌دهی را به کار می‌برید.

بیایید آن را تجزیه‌وتحلیل کنیم.

- **زمینه**, مشخص می‌کنید که موضوع باید «جغرافیا» باشد.
- **محدود کردن خروجی**, می‌خواهید حداکثر ۱۰ پرسش داشته باشید.

### محدودیت‌های پرامپت‌دهی ساده

ممکن است به نتیجهٔ دلخواه برسید یا نرسید. پرسش‌ها تولید می‌شوند، اما جغرافیا موضوع گسترده‌ای است و ممکن است به دلایل زیر چیزی را که می‌خواهید دریافت نکنید:

- **موضوع گسترده**, نمی‌دانید پرسش‌ها دربارهٔ کشورها، پایتخت‌ها، رودخانه‌ها و مانند آن خواهند بود یا نه.
- **قالب**, اگر می‌خواستید پرسش‌ها قالب‌بندی خاصی داشته باشند چه؟

همان‌طور که می‌بینید، هنگام ساخت پرامپت‌ها باید نکات زیادی را در نظر گرفت.

تا اینجا نمونه‌ای از یک پرامپت ساده دیدیم، اما هوش مصنوعی مولد توانایی‌های بسیار بیشتری دارد که می‌تواند به افراد در نقش‌ها و صنایع گوناگون کمک کند. در ادامه چند تکنیک پایه را بررسی می‌کنیم.

### تکنیک‌های پرامپت‌دهی

نخست باید بدانیم که پرامپت‌دهی یک ویژگی _پدیدارشونده_ در LLM است؛ یعنی این قابلیتی نیست که درون مدل تعبیه شده باشد، بلکه چیزی است که هنگام استفاده از مدل کشف می‌کنیم.

چند تکنیک پایه وجود دارد که می‌توانیم برای پرامپت‌دهی به یک LLM به کار ببریم. بیایید آن‌ها را بررسی کنیم.

- **پرامپت‌دهی بدون نمونه**, این ابتدایی‌ترین شکل پرامپت‌دهی است. یک پرامپت منفرد است که بر اساس داده‌های آموزشی مدل، از LLM پاسخ می‌خواهد.
- **پرامپت‌دهی چندنمونه‌ای**, در این نوع پرامپت‌دهی، با ارائهٔ یک یا چند نمونه، LLM را راهنمایی می‌کنید تا برای تولید پاسخ خود به آن‌ها اتکا کند.
- **زنجیرهٔ تفکر**, در این نوع پرامپت‌دهی، به LLM می‌گویید چگونه مسئله را به گام‌هایی تقسیم کند.
- **دانش تولیدشده**, برای بهبود پاسخ پرامپت، می‌توانید علاوه بر خود پرامپت، واقعیت‌ها یا دانش تولیدشده‌ای نیز ارائه کنید.
- **از ساده به پیچیده**, این تکنیک نیز مانند زنجیرهٔ تفکر، مسئله را به مجموعه‌ای از گام‌ها تقسیم می‌کند و سپس از مدل می‌خواهد این گام‌ها را به‌ترتیب انجام دهد.
- **بازبینی و اصلاح خود**, در این تکنیک، از LLM می‌خواهید خروجی خود را نقد کند و سپس آن را بهبود دهد.
- **پرامپت‌دهی مایوتیک**. در اینجا می‌خواهید از درست بودن پاسخ LLM مطمئن شوید و از آن می‌خواهید بخش‌های مختلف پاسخ را توضیح دهد. این نوعی بازبینی و اصلاح خود است.

### پرامپت‌دهی بدون نمونه

این شیوهٔ پرامپت‌دهی بسیار ساده است و از یک پرامپت منفرد تشکیل می‌شود. احتمالاً هنگام شروع یادگیری دربارهٔ LLMها از همین تکنیک استفاده می‌کنید. نمونه‌ای از آن:

- پرامپت: «جبر چیست؟»
- پاسخ: «جبر شاخه‌ای از ریاضیات است که نمادهای ریاضی و قواعد دست‌کاری این نمادها را بررسی می‌کند.»

### پرامپت‌دهی چندنمونه‌ای

این شیوه با ارائهٔ چند نمونه در کنار درخواست، به مدل کمک می‌کند. این روش از یک پرامپت منفرد به‌همراه داده‌های اضافیِ مختصِ وظیفه تشکیل می‌شود. نمونه‌ای از آن:

- پرامپت: «شعری به سبک شکسپیر بنویس. در اینجا چند نمونه از غزل‌های شکسپیر را می‌بینی:
  غزل ۱۸: «آیا تو را به یک روز تابستانی تشبیه کنم؟ تو دل‌انگیزتر و دلپذیرتری...»
  غزل ۱۱۶: «مبادا میان پیوند دل‌های راستین مانعی قرار دهم. عشق، عشق نیست اگر با دگرگونی دگرگون شود...»
  غزل ۱۳۲: «چشمانت را دوست دارم، و آن‌ها، گویی به من ترحم می‌کنند، می‌دانند که قلبت با بی‌مهری عذابم می‌دهد...»
  حالا غزلی دربارهٔ زیبایی ماه بنویس.»
- پاسخ: «ماه در آسمان به‌آرامی می‌درخشد، با نوری نقره‌فام که لطافت دل‌انگیزش را می‌گستراند...»

نمونه‌ها زمینه، قالب یا سبک خروجی دلخواه را در اختیار LLM قرار می‌دهند. آن‌ها به مدل کمک می‌کنند وظیفهٔ مشخص را بفهمد و پاسخ‌های دقیق‌تر و مرتبط‌تری تولید کند.

### زنجیرهٔ تفکر

زنجیرهٔ تفکر تکنیکی بسیار جالب است، زیرا LLM را از میان مجموعه‌ای از گام‌ها عبور می‌دهد. ایده این است که LLM را به‌گونه‌ای راهنمایی کنیم که بفهمد چگونه کاری را انجام دهد. نمونهٔ زیر را با زنجیرهٔ تفکر و بدون آن در نظر بگیرید:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM پاسخ ۵ را می‌دهد که نادرست است. با توجه به محاسبه، پاسخ درست ۱ سیب است (5 -3 -2 + 1 = 1).

پس چگونه می‌توانیم به LLM یاد بدهیم این کار را درست انجام دهد؟

بیایید زنجیرهٔ تفکر را امتحان کنیم. به‌کارگیری زنجیرهٔ تفکر یعنی:

1. نمونه‌ای مشابه به LLM بدهید.
1. محاسبه و روش درست انجام آن را نشان دهید.
1. پرامپت اصلی را ارائه کنید.

روش کار چنین است:

- پرامپت: «لیزا ۷ سیب دارد، ۱ سیب را دور می‌اندازد، ۴ سیب به بارت می‌دهد و بارت یکی را پس می‌دهد:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  آلیس ۵ سیب دارد، ۳ سیب را دور می‌اندازد، ۲ سیب به باب می‌دهد و باب یکی را پس می‌دهد. آلیس چند سیب دارد؟»
  پاسخ: ۱

توجه کنید که چگونه با یک نمونهٔ دیگر، یک محاسبه و سپس پرامپت اصلی، پرامپت‌های بسیار طولانی‌تری می‌نویسیم و به پاسخ درست یعنی ۱ می‌رسیم.

همان‌طور که می‌بینید، زنجیرهٔ تفکر تکنیکی بسیار قدرتمند است.

### دانش تولیدشده

در بسیاری از مواقع هنگام ساخت پرامپت می‌خواهید از داده‌های شرکت خود استفاده کنید. بخشی از پرامپت باید از شرکت باشد و بخش دیگر باید همان پرامپت واقعی‌ای باشد که به آن نیاز دارید.

برای نمونه، اگر در حوزهٔ بیمه فعالیت می‌کنید، پرامپت شما می‌تواند چنین شکلی داشته باشد:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

در بالا می‌بینید که پرامپت با استفاده از یک الگو ساخته شده است. در این الگو تعدادی متغیر وجود دارد که با `{{variable}}`نشان داده شده‌اند و با مقادیر واقعیِ یک API شرکت جایگزین می‌شوند.

نمونه‌ای از شکل پرامپت پس از جایگزینی متغیرها با محتوای شرکتتان:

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

همان‌طور که می‌بینید، بیمهٔ عمر را نیز پیشنهاد می‌دهد، درحالی‌که نباید این کار را بکند. این نتیجه نشان می‌دهد که باید پرامپت را بهینه کنیم و آن را طوری تغییر دهیم که موارد مجاز را روشن‌تر بیان کند. پس از کمی _آزمون‌وخطا_, به پرامپت زیر می‌رسیم:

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

توجه کنید که افزودن واژهٔ _نوع_ و _هزینه_ و همچنین استفاده از کلیدواژهٔ _محدود کردن_ به LLM کمک می‌کند تا خواستهٔ ما را بفهمد.

اکنون پاسخ زیر را دریافت می‌کنیم:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

هدف از این نمونه نشان دادن این نکته بود که با وجود استفاده از تکنیکی پایه مانند _دانش تولیدشده_, در بیشتر موارد همچنان باید پرامپت را بهینه کنیم تا به نتیجهٔ دلخواه برسیم.

### از ساده به پیچیده

ایدهٔ پرامپت‌دهی از ساده به پیچیده، تقسیم یک مسئلهٔ بزرگ‌تر به زیرمسئله‌هاست. به این ترتیب، به LLM کمک می‌کنید تا مسئلهٔ بزرگ‌تر را «حل» کند. نمونهٔ خوبی از این روش می‌تواند علم داده باشد؛ می‌توانید از LLM بخواهید مسئله را به این شکل تقسیم کند:

> پرامپت: علم داده را چگونه می‌توان در ۵ گام انجام داد؟

دستیار هوش مصنوعی شما چنین پاسخی می‌دهد:

1. گردآوری داده‌ها
1. پاک‌سازی داده‌ها
1. تحلیل داده‌ها
1. ترسیم نمودار داده‌ها
1. ارائهٔ داده‌ها

### بازبینی و اصلاح خود، و نقد نتایج

در هوش مصنوعی مولد و LLMها نمی‌توان به خروجی اعتماد کرد؛ باید آن را بررسی کنید. به‌هرحال، LLM فقط محتمل‌ترین چیزی را که باید در ادامه گفته شود ارائه می‌دهد، نه لزوماً چیزی را که درست است. بنابراین بهتر است از LLM بخواهید پاسخ خودش را نقد کند؛ این ما را به تکنیک بازبینی و اصلاح خود می‌رساند.

روش کار به این صورت است که گام‌های زیر را دنبال می‌کنید:

1. پرامپت اولیه برای درخواست حل یک مسئله از LLM
1. پاسخ LLM
1. پاسخ را نقد می‌کنید و از هوش مصنوعی می‌خواهید آن را بهبود دهد
1. LLM دوباره پاسخ می‌دهد؛ این بار با در نظر گرفتن نقد، راه‌حل‌هایی را که یافته پیشنهاد می‌کند

می‌توانید این فرایند را هر چند بار که خواستید تکرار کنید.

نمونه‌ای از به‌کارگیری این تکنیک:

> پرامپت: «یک Web API پایتون با مسیرهای products و customers ایجاد کن»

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

> پرامپت: سه بهبود برای کد بالا پیشنهاد کن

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

همان‌طور که می‌بینید، پاسخ هوش مصنوعی بالا کد پیشنهادی نخست را به کمک نقد پاسخ اول بهبود می‌دهد.

### پرامپت‌دهی مایوتیک

پرامپت‌دهی مایوتیک تکنیکی مشابه بازبینی و اصلاح خود است، اما بیشتر بر درخواست از LLM برای توضیح دادن پاسخ خودش تمرکز دارد. هدف، کاهش ناسازگاری‌ها در خروجی LLM و اطمینان از رسیدن آن به پاسخ درست است. روند کار چنین است:

1. از LLM بخواهید به یک پرسش پاسخ دهد
1. از LLM بخواهید هر بخش از پاسخ را با جزئیات بیشتری توضیح دهد.
1. اگر ناسازگاری‌هایی وجود داشت، بخش‌های ناسازگار را کنار بگذارید.

گام‌های ۲ و ۳ را تکرار کنید تا همهٔ بخش‌ها را بررسی کرده و از پاسخ رضایت داشته باشید.

نمونه‌ای از پرامپت:

> پرامپت: چگونه می‌توانم در ۵ گام یک طرح بحران برای کاهش پیامدهای همه‌گیری ایجاد کنم؟
> پاسخ LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

پنج گام شناسایی شده است، اما آیا می‌توانیم درستی آن را تعیین کنیم؟ از LLM بخواهیم هر گام را توضیح دهد:

> پرامپت: گام اول را با جزئیات بیشتری توضیح بده؛ خطرهای همه‌گیری دقیقاً چیست؟

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

در این مرحله، می‌خواهیم از درست بودن پاسخ LLM مطمئن شویم؛ بنابراین از آن می‌خواهیم نخستین خطر را با جزئیات بیشتری توضیح دهد و امیدواریم توضیحش با پاسخ بالا سازگار باشد:

> پرامپت: در یک همه‌گیری، بزرگ‌ترین خطر کدام است و چرا؟

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> دو خطر بزرگ در یک همه‌گیری کدام‌اند؟

```text
The two biggest risks are loss of life and loss of business.
```

در این مرحله، پاسخ LLM سازگار است و «زندگی» و «کسب‌وکار» را به‌عنوان دو خطر اصلی مطرح می‌کند. اکنون می‌توانیم به گام بعدی برویم و تا حد زیادی مطمئن باشیم. بااین‌حال، نباید کورکورانه به LLM اعتماد کنیم و همیشه باید خروجی را بررسی کنیم.

## خروجی خود را متنوع کنید

LLMها ذاتاً غیردترمینستیک هستند؛ یعنی هر بار که یک پرامپت یکسان را اجرا کنید، نتایج متفاوتی می‌گیرید. برای نمونه، پرامپت زیر را امتحان کنید:

> «برای یک Web API پایتون کد تولید کن»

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

اجرای دوبارهٔ همان پرامپت پاسخی اندکی متفاوت تولید می‌کند:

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

> پس آیا متنوع بودن خروجی مشکل‌ساز است؟

به کاری که می‌خواهید انجام دهید بستگی دارد. اگر پاسخ مشخصی می‌خواهید، مشکل‌ساز است. اگر با خروجی متنوعی مانند «هر ۳ پرسشی دربارهٔ جغرافیا تولید کن» مشکلی ندارید، مسئله‌ای نیست.

### استفاده از دما برای تغییر تنوع خروجی

خب، تصمیم گرفته‌ایم خروجی را محدود کنیم تا پیش‌بینی‌پذیرتر، یعنی دترمینستیک‌تر باشد. چطور این کار را انجام دهیم؟

دما مقداری بین ۰ و ۱ است؛ ۰ دترمینستیک‌ترین حالت و ۱ متنوع‌ترین حالت است. مقدار پیش‌فرض ۰٫۷ است. ببینیم با تنظیم دما روی ۰٫۱، اجرای یک پرامپت یکسان در دو نوبت چه نتیجه‌ای دارد:

> «برای یک Web API پایتون کد تولید کن»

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

اجرای دوبارهٔ پرامپت این نتیجه را به دست می‌دهد:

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

بین این دو خروجی فقط تفاوت اندکی وجود دارد. این بار برعکس عمل کنیم و دما را روی ۰٫۹ بگذاریم:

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

و تلاش دوم با مقدار دمای ۰٫۹:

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

همان‌طور که می‌بینید، نتایج تا این اندازه متفاوت نمی‌توانستند باشند.

> توجه داشته باشید که پارامترهای دیگری هم هستند که می‌توانید برای تغییر خروجی تنظیم کنید؛ مانند top-k، top-p، جریمهٔ تکرار، جریمهٔ طول و جریمهٔ تنوع، اما بررسی آن‌ها خارج از محدودهٔ این دوره است.

## روش‌های پیشنهادی

روش‌های زیادی وجود دارد که می‌توانید برای رسیدن به خواسته‌تان به کار بگیرید. هرچه بیشتر از پرامپت‌نویسی استفاده کنید، سبک خودتان را پیدا خواهید کرد.

علاوه بر تکنیک‌هایی که بررسی کردیم، هنگام نوشتن پرامپت برای یک LLM چند روش خوب هم وجود دارد که باید در نظر بگیرید.

در ادامه، چند روش خوب را می‌بینید که باید در نظر بگیرید:

- **زمینه را مشخص کنید**. زمینه اهمیت دارد؛ هرچه بیشتر بتوانید مواردی مانند حوزه، موضوع و غیره را مشخص کنید، بهتر است.
- خروجی را محدود کنید. اگر تعداد مشخصی مورد یا طول مشخصی می‌خواهید، آن را مشخص کنید.
- **هم خواسته‌تان را مشخص کنید و هم چگونگی آن را**. یادتان باشد هم بگویید چه چیزی می‌خواهید و هم بگویید آن را چگونه می‌خواهید؛ برای مثال، «یک Web API در Python با مسیرهای products و customers بساز و آن را به ۳ فایل تقسیم کن».
- **از قالب‌ها استفاده کنید**. اغلب می‌خواهید پرامپت‌هایتان را با داده‌های شرکت خود غنی‌تر کنید. برای این کار از قالب‌ها استفاده کنید. قالب‌ها می‌توانند متغیرهایی داشته باشند که آن‌ها را با داده‌های واقعی جایگزین می‌کنید.
- **درست بنویسید**. ممکن است LLMها پاسخ درستی به شما بدهند، اما اگر درست بنویسید، پاسخ بهتری دریافت خواهید کرد.

## تمرین

از ریشهٔ مخزن، وابستگی‌های تمرین Flask و راهکار مرجع را نصب کنید.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

برنامهٔ آغازین را از ریشهٔ مخزن اجرا کنید.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

در ادامه، کدی به زبان Python می‌بینید که نحوهٔ ساخت یک API ساده با Flask را نشان می‌دهد:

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

از یک دستیار هوش مصنوعی مانند GitHub Copilot یا ChatGPT استفاده کنید و برای بهبود کد، تکنیک «self-refine» را به کار بگیرید.

## راهکار

لطفاً با افزودن پرامپت‌های مناسب به کد، تلاش کنید تمرین را حل کنید.

> [!TIP]
> پرامپتی بنویسید و از آن بخواهید کد را بهبود دهد؛ بهتر است تعداد بهبودها را محدود کنید. همچنین می‌توانید بخواهید آن را از جنبه‌ای مشخص، مانند معماری، کارایی، امنیت و غیره، بهبود دهد.

[راهکار](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

پس از متوقف‌کردن سرور برنامهٔ آغازین، راهکار را با استفاده از همان محیط Python اجرا کنید.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## آزمون دانش

چرا باید از پرامپت‌نویسی زنجیرهٔ تفکر استفاده کنم؟ یک پاسخ درست و دو پاسخ نادرست نشانم دهید.

1. برای آموزش به LLM دربارهٔ نحوهٔ حل یک مسئله.
1. B، برای آموزش به LLM دربارهٔ پیدا کردن خطاها در کد.
1. C، برای دستور دادن به LLM تا راه‌حل‌های مختلفی ارائه کند.

A: 1، چون زنجیرهٔ تفکر دربارهٔ نشان‌دادن نحوهٔ حل یک مسئله به LLM است؛ این کار با ارائهٔ مجموعه‌ای از مراحل، و مسئله‌های مشابه و روش حل آن‌ها انجام می‌شود.

## 🚀 چالش

در تمرین، از تکنیک self-refine استفاده کردید. هر برنامه‌ای را که ساخته‌اید انتخاب کنید و به بهبودهایی که می‌خواهید در آن اعمال کنید فکر کنید. حالا با استفاده از تکنیک self-refine، تغییرات پیشنهادی را اعمال کنید. به نظرتان نتیجه بهتر شد یا بدتر؟

## آفرین! یادگیری‌تان را ادامه دهید

پس از تکمیل این درس، برای ادامهٔ یادگیری به [مجموعهٔ یادگیری هوش مصنوعی مولد](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) سر بزنید تا دانش خود را دربارهٔ هوش مصنوعی مولد بیشتر ارتقا دهید!!

به درس ۶ بروید؛ در آنجا با استفاده از دانش خود دربارهٔ مهندسی پرامپت، به سراغ [ساخت برنامه‌های تولید متن می‌رویم](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->