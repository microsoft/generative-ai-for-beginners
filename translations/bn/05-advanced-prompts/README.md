# উন্নত প্রম্পট তৈরি করা

[![Creating Advanced Prompts](../../../translated_images/bn/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

চলুন আগের অধ্যায় থেকে কিছু শিখন পুনরায় দেখে নিই:

> প্রম্পট _ইঞ্জিনিয়ারিং_ হল একটি প্রক্রিয়া যার মাধ্যমে আমরা **মডেলকে আরও প্রাসঙ্গিক প্রতিক্রিয়ার দিকে পরিচালিত করি** আরও ব্যবহারযোগ্য নির্দেশনা বা প্রসঙ্গ প্রদান করে।

প্রম্পট লেখা দুইটি ধাপ রয়েছে: প্রম্পট তৈরি, অর্থাৎ প্রাসঙ্গিক প্রসঙ্গ প্রদান করা, এবং _অপ্টিমাইজেশন_, ধীরে ধীরে প্রম্পট উন্নত করার পদ্ধতি।

এই পর্যায়ে, আমরা প্রম্পট লেখার কিছু প্রাথমিক ধারণা পেয়েছি, কিন্তু আমাদের আরও গভীরে যেতে হবে। এই অধ্যায়ে, আপনি বিভিন্ন প্রম্পট ট্রাই করা থেকে বুঝতে পারবেন কেন একটি প্রম্পট অন্যটির চেয়ে ভাল। আপনি শিখবেন কীভাবে বেসিক টেকনিক অনুসরণ করে প্রম্পট তৈরি করতে হয় যা যে কোনও LLM-এ প্রয়োগ করা যায়।

## ভূমিকা

এই অধ্যায়ে আমরা নিম্নলিখিত বিষয়গুলো আলোচনা করব:

- আপনার প্রম্পট ইঞ্জিনিয়ারিং জ্ঞান বাড়ান বিভিন্ন টেকনিক প্রয়োগ করে।
- আপনার প্রম্পট কনফিগার করে আউটপুট পরিবর্তন করা।

## শেখার লক্ষ্য

এই পাঠ শেষ করার পরে, আপনি সক্ষম হবেন:

- প্রম্পটের ফলাফল উন্নত করার জন্য প্রম্পট ইঞ্জিনিয়ারিং টেকনিক প্রয়োগ করা।
- বিভিন্ন বা নির্দিষ্ট আউটপুটের জন্য প্রম্পটিং করা।

## প্রম্পট ইঞ্জিনিয়ারিং

প্রম্পট ইঞ্জিনিয়ারিং হল এমন একটি প্রক্রিয়া যা প্রম্পট তৈরি করে কাঙ্ক্ষিত ফলাফল দেয়। প্রম্পট ইঞ্জিনিয়ারিং মানে শুধু একটি টেক্সট প্রম্পট লেখা নয়। এটি একটি প্রকৌশল শৃঙ্খলা নয়, বরং কিছু টেকনিকের সমষ্টি যা আপনি কাঙ্ক্ষিত ফলাফল পেতে ব্যবহার করতে পারেন।

### একটি প্রম্পটের উদাহরণ

চলুন একটি সাধারণ প্রম্পট নিই:

> ভূগোল সম্পর্কে ১০টি প্রশ্ন তৈরি করুন।

এই প্রম্পটে, আপনি প্রকৃতপক্ষে বিভিন্ন প্রম্পট টেকনিক ব্যবহার করছেন।

চলুন এটি ভেঙে দেখি।

- **প্রসঙ্গ**, আপনি উল্লেখ করেছেন এটি "ভূগোল" সম্পর্কিত।
- **আউটপুট সীমাবদ্ধকরণ**, আপনি চাইছেন ১০টির বেশি প্রশ্ন না।

### সাধারণ প্রম্পটের সীমাবদ্ধতা

হয়তো আপনি কাঙ্ক্ষিত ফলাফল পাবেন বা নাও পেতে পারেন। প্রশ্ন তৈরি হয়ে যাবে, কিন্তু ভূগোল একটি বিশাল বিষয়, এবং আপনি যা চান তা নাও পেতে পারেন নিম্নলিখিত কারণে:

- **বড় বিষয়**, আপনি জানেন না এটি দেশ, রাজধানী, নদী ইত্যাদি সম্পর্কে হবে কিনা।
- **ফরম্যাট**, আপনি যদি প্রশ্নগুলো নির্দিষ্ট ফরম্যাটে চান তাহলে কী হবে?

যেমন আপনি দেখতে পাচ্ছেন, প্রম্পট তৈরি করার সময় অনেক কিছু বিবেচনা করতে হয়।

এখন পর্যন্ত, আমরা একটি সাধারণ প্রম্পটের উদাহরণ দেখেছি, কিন্তু জেনারেটিভ AI অনেক বেশি কাজ করতে পারে বিভিন্ন ভূমিকা এবং শিল্পে মানুষকে সাহায্য করার জন্য। চলুন কিছু বেসিক টেকনিক পরীক্ষা করি।

### প্রম্পটিং টেকনিকসমূহ

প্রথমে, আমাদের বুঝতে হবে যে প্রম্পটিং হল একটি _উদীয়মান_ বৈশিষ্ট্য LLM এর অর্থ এটি মডেলের একটি বিল্ট-ইন ফিচার নয় বরং আমরা মডেল ব্যবহার করার সময় আবিষ্কার করি।

কিছু বেসিক টেকনিক আছে যা আমরা LLM প্রম্পট করার জন্য ব্যবহার করতে পারি। চলুন সেগুলো দেখি।

- **জিরো-শট প্রম্পটিং**, এটি সবচেয়ে সাধারণ প্রম্পটিং পদ্ধতি। এটি একটি একক প্রম্পট যা LLM থেকে তার প্রশিক্ষণ ডেটার ওপর নির্ভর করে উত্তর চায়।
- **ফিউ-শট প্রম্পটিং**, এই ধরনের প্রম্পটিং LLMকে ১ বা বেশী উদাহরণ দেয় যা দেখে সে প্রতিক্রিয়া তৈরি করে।
- **চেইন-অফ-থট**, এই ধরনের প্রম্পটিং LLMকে নির্দেশ দেয় কিভাবে একটি সমস্যা ধাপে ধাপে বিশ্লেষণ করতে হয়।
- **জেনারেটেড নলেজ**, একটি প্রম্পটের উত্তর উন্নত করতে আপনি প্রম্পটের সাথে অতিরিক্ত কিছু তৈরি করা তথ্য বা জ্ঞান দিতে পারেন।
- **লিস্ট টু মোস্ট**, চেইন-অফ-থটের মতো, এই টেকনিক সমস্যাটিকে ধাপে ভাগ করে এবং প্রতিটি ধাপ ক্রমান্বয়ে সম্পাদনের অনুরোধ করে।
- **স্ব-মূল্যায়ন**, এই টেকনিক LLM এর আউটপুটের সমালোচনা করে সেটিকে উন্নত করার জন্য অনুরোধ করে।
- **মাইইউটিক প্রম্পটিং**, এখানে আপনি চান LLM এর উত্তর সঠিক হোক এবং তার বিভিন্ন অংশ ব্যাখ্যা করতে বলবেন। এটি স্ব-মূল্যায়নের একটি রূপ।

### জিরো-শট প্রম্পটিং

এই ধরনের প্রম্পটিং খুবই সহজ, এটি একটি একক প্রম্পট নিয়ে গঠিত। সম্ভবত আপনি যখন LLM সম্পর্কে শিখতে শুরু করছেন তখন এটা ব্যবহার করছেন। উদাহরণ:

- প্রম্পট: "আলজেবরা কী?"
- উত্তর: "আলজেবরা গণিতের একটি শাখা যা গাণিতিক প্রতীক এবং এই প্রতীক গুলোর নিয়ম নিয়ে কাজ করে।"

### ফিউ-শট প্রম্পটিং

এই ধরনের প্রম্পটিং মডেলকে কিছু উদাহরণ দিয়ে সাহায্য করে, যাতে এটি নির্দিষ্ট কাজের জন্য আরও ভালো উত্তর দিতে পারে। একটি একক প্রম্পটের সাথে অতিরিক্ত টাস্ক-স্পেসিফিক ডেটা থাকে। উদাহরণ:

- প্রম্পট: "শেক্সপিয়ারের স্টাইলে একটি কবিতা লেখো। এখানে কিছু শেক্সপিয়ারীয় সনেটের উদাহরণ:
  সনেট ১৮: 'তোমাকে কি গ্রীষ্মের দিনে তুলনা করব? তুমি আরো সুন্দর ও মনোরম...'
  সনেট ১১৬: 'সত্য মনের মিলনে বাধা আমি মেনে নেব না। ভালবাসা সেই নয় যা পরিবর্তিত হয়...'
  সনেট ১৩২: 'তোমার চোখ আমি ভালোবাসি, তারা, আমার প্রতি করুণা জানিয়ে, তোমার হৃদয় আমার প্রতি ঘৃণা প্রকাশ করে,...'
  এখন, চাঁদের সৌন্দর্য নিয়ে একটি সনেট লিখো।"
- উত্তর: "আকাশের ওপর, চাঁদ নরম ঝলমলে, রূপালী আলো যা তার কোমল করুণা ফেলে,..."

উদাহরণগুলো LLM-কে কাঙ্ক্ষিত আউটপুটের প্রসঙ্গ, ফরম্যাট বা স্টাইল দেয়। এগুলো মডেলকে নির্দিষ্ট কাজ বুঝতে সাহায্য করে এবং আরও সঠিক ও প্রাসঙ্গিক উত্তর তৈরি করে।

### চেইন-অফ-থট

চেইন-অফ-থট একটি খুবই আকর্ষণীয় টেকনিক কারণ এটি LLMকে ধাপে ধাপে নিয়ে যাওয়ার বিষয়ে। ধারণা হল LLMকে এমনভাবে নির্দেশ দেওয়া যাতে এটি কোন কাজ কীভাবে করতে হয় বুঝতে পারে। নিচের উদাহরণ দেখুন, চেইন-অফ-থটসহ এবং ছাড়া:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM উত্তর দেয় ৫, যা ভুল। সঠিক উত্তর ১, কারণ গণনা (৫ -৩ -২ + ১ = ১)।

তাহলে কিভাবে আমরা LLMকে সঠিকভাবে এটি করতে শিখাবো?

চলুন চেইন-অফ-থট চেষ্টা করি। চেইন-অফ-থট প্রয়োগ মানে:

1. LLMকে একটি অনুরূপ উদাহরণ দিন।
1. গণনা দেখান এবং কিভাবে এটি সঠিকভাবে করতে হয় তা বলুন।
1. মূল প্রম্পট দিন।

এভাবে:

- প্রম্পট: "লিসার কাছে ৭টি আপেল আছে, সে ১টি ফেলে দেয়, ৪টি বার্টকে দেয় এবং বার্ট ১টি ফেরত দেয়:
  ৭ -১ = ৬
  ৬ -৪ = ২
  ২ +১ = ৩  
  অ্যালিসার কাছে ৫টি আপেল আছে, সে ৩টি ফেলে দেয়, ২টি ববকে দেয় এবং বব ১টি ফেরত দেয়, তাহলে অ্যালিসার কাছে কত আপেল আছে?"
  উত্তর: ১

লক্ষ্য করুন আমরা কীভাবে দীর্ঘ প্রম্পট লিখেছি আরেকটি উদাহরণ, গণনা এবং তারপর মূল প্রম্পট দিয়ে, এবং সঠিক উত্তর ১ পাই।

আপনি দেখতে পাচ্ছেন চেইন-অফ-থট একটি শক্তিশালী টেকনিক।

### জেনারেটেড নলেজ

অনেক সময় আপনি আপনার নিজের কোম্পানির ডেটা ব্যবহার করে প্রম্পট তৈরি করতে চান। প্রম্পটের একটা অংশ কোম্পানির তথ্য থেকে হবে, আর অন্য অংশ হবে প্রকৃত প্রম্পট যা আপনাকে চান।

উদাহরণ হিসেবে, যদি আপনি ইনস্যুরেন্স ব্যবসায় থাকেন, আপনার প্রম্পট এমন হবে:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

উপরে, আপনি দেখবেন কীভাবে একটি টেমপ্লেট ব্যবহার করে প্রম্পট তৈরি করা হয়েছে। টেমপ্লেটে বেশ কিছু ভ্যারিয়েবল আছে, যা উপস্থাপিত হয়েছে `{{variable}}` দ্বারা, যেগুলো কোম্পানির API থেকে আসা মান দ্বারা বদলানো হবে।

এখানে একটি উদাহরণ যা প্রম্পটের ভ্যারিয়েবলগুলো কোম্পানির ডেটা দ্বারা বদলানোর পর দেখতে পারে:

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

এই প্রম্পট একটি LLM এর মাধ্যমে চালানো হলে এই রকম একটি উত্তর পাওয়া যায়:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

আপনি দেখতে পাচ্ছেন, এটি লাইফ ইনস্যুরেন্সও সাজেস্ট করেছে, যা উচিত নয়। এই ফলাফল ইঙ্গিত দেয় যে প্রম্পটটি স্পষ্ট করার জন্য অপ্টিমাইজেশন প্রয়োজন। কিছু _পরীক্ষা এবং ত্রুটি_ এর পর, আমরা নিম্নলিখিত প্রম্পটে পৌঁছেছি:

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

লক্ষ্য করুন কীভাবে _টাইপ_ এবং _কস্ট_ যুক্ত এবং কিওয়ার্ড _রেস্ট্রিক্ট_ ব্যবহার LLM কে বুঝতে সাহায্য করে আমরা কী চাই।

এখন আমরা নিম্নলিখিত উত্তর পাই:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

এই উদাহরণের উদ্দেশ্য ছিল দেখানো যে যদিও আমরা একটি বেসিক টেকনিক যেমন _জেনারেটেড নলেজ_ ব্যবহার করছি, তবুও বেশি ক্ষেত্রে প্রম্পট অপ্টিমাইজ করতে হয় কাঙ্ক্ষিত ফলাফল পেতে।

### লিস্ট-টু-মোস্ট

লিস্ট-টু-মোস্ট প্রম্পটিং আইডিয়া হল বড় একটি সমস্যাকে ছোট সমস্যায় ভাগ করা। এইভাবে আপনি LLM কে নির্দেশ দেন কিভাবে বড় সমস্যাটি "জয়" করতে হয়। ডাটা সায়েন্সে এর একটি ভালো উদাহরণ হতে পারে যেখানে আপনি LLM কে বলতে পারেন সমস্যা এভাবে ভাগ করতে:

> প্রম্পট: ৫ ধাপে ডাটা সায়েন্স কিভাবে করবেন?

আপনার AI সহকারী নিম্নরূপ উত্তর দিবে:

1. ডাটা সংগ্রহ করা
1. ডাটা পরিষ্কার করা
1. ডাটা বিশ্লেষণ করা
1. ডাটা প্লট করা
1. ডাটা উপস্থাপন করা

### স্ব-মূল্যায়ন, ফলাফল সমালোচনা

জেনারেটিভ AI এবং LLM এর ক্ষেত্রে, আপনি আউটপুটের উপর বিশ্বাস করতে পারবেন না। আপনাকে তা যাচাই করতে হবে। শেষ পর্যন্ত, LLM শুধু পরবর্তী সম্ভাব্য কথাটি বলছে, সঠিক কিছু বলছে না। তাই ভাল আইডিয়া হলো LLM কে নিজেরই সমালোচনা করতে বলা, যা আমাদের স্ব-মূল্যায়ন টেকনিকের দিকে নিয়ে যায়।

কাজের ধাপগুলো হলো:

1. প্রাথমিক প্রম্পট দিয়ে LLM কে সমাধান করতে বলা
1. LLM উত্তর দেয়
1. আপনি উত্তর সমালোচনা করেন এবং AI কে উন্নত করতে বলেন
1. LLM আবারো উত্তর দেয়, এবার সমালোচনা বিবেচনা করে এবং সে যে সমাধানগুলো চিন্তা করেছে তা সাজেস্ট করে

আপনি যতবার খুশি এই প্রক্রিয়া পুনরাবৃত্তি করতে পারেন।

এই টেকনিক ব্যবহার করে একটি উদাহরণ:

> প্রম্পট: "Python ওয়েব API তৈরি করুন যার রুটস প্রোডাক্টস এবং কাস্টমারস"

AI উত্তর:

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

> প্রম্পট: উপরের কোডের ৩টি উন্নতির পরামর্শ দিন

AI উত্তর:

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

যেমন আপনি দেখছেন, প্রথম উত্তরের সমালোচনার মাধ্যমে AI প্রথম দেওয়া কোড উন্নত করছে।

### মাইইউটিক প্রম্পটিং

মাইইউটিক প্রম্পটিং একটি টেকনিক যা স্ব-মূল্যায়নের মতো, তবে এটি LLM কে নিজেকে ব্যাখ্যা করতে বলে। উদ্দেশ্য হল LLM-এর আউটপুটে সামঞ্জস্যহীনতা কমানো যাতে এটি সঠিক উত্তরে পৌঁছে। কাজের ধাপগুলো:

1. LLM কে একটি প্রশ্নের উত্তর দিতে বলুন
1. উত্তরের প্রতিটি অংশের জন্য LLM কে আরও বিস্তারিত ব্যাখ্যা করতে বলুন
1. যদি সামঞ্জস্যহীনতা থাকে, তাহলে অসামঞ্জস্যপূর্ণ অংশগুলো বাতিল করুন

২ ও ৩ পুনরাবৃত্তি করুন যতক্ষণ পর্যন্ত আপনি সকল অংশ পর্যালোচনা করে সন্তুষ্ট না হন।

একটি উদাহরণ প্রম্পট:

> প্রম্পট: মহামারী মোকাবিলায় ৫ ধাপে সঙ্কট পরিকল্পনা কিভাবে তৈরি করবেন?
> LLM উত্তর:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

এটি ৫ ধাপ নির্ধারণ করেছে, কিন্তু আমরা কী এটি সঠিক কিনা নির্ধারণ করতে পারি? LLM কে প্রতিটি ধাপ ব্যাখ্যা করতে বলি:

> প্রম্পট: প্রথম ধাপের বিস্তারিত ব্যাখ্যা দিন, মহামারীর ঝুঁকিগুলো বিস্তারিত কী কী?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

এই পর্যায়ে, আমরা নিশ্চিত হতে চাই LLM সঠিক আছে, তাই প্রথম ঝুঁকির বিস্তারিত ব্যাখ্যা জানতে চাই এবং আশা করি এটি উপরের উত্তরের সাথে সামঞ্জস্যপূর্ণ:

> প্রম্পট: মহামারীতে সবচেয়ে বড় ঝুঁকি কোনটি এবং কেন?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> মহামারীতে সবচেয়ে বড় দুটি ঝুঁকি কী কী?

```text
The two biggest risks are loss of life and loss of business.
```

এই পর্যায়ে, LLM সামঞ্জস্যপূর্ণ এবং "জীবন" ও "ব্যবসা"কে শীর্ষ দুটি ঝুঁকি হিসেবে উল্লেখ করেছে। এখন আমরা পরবর্তী ধাপে এগোতে পারি এবং বেশ আত্মবিশ্বাসী হতে পারি। তবে, অন্ধভাবে LLM উপর বিশ্বাস না করে সবসময় আউটপুট যাচাই করা উচিত।

## আপনার আউটপুট পরিবর্তন করুন

LLM গুলো স্বাভাবিকভাবেই অ-নির্ধারক, অর্থাৎ একই প্রম্পট বার বার দিলে ভিন্ন ফলাফল পাবেন। নিচের প্রম্পটটি চেষ্টা করুন:

> "Python ওয়েব API এর জন্য কোড জেনারেট করুন"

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

একই প্রম্পট আবার চালালে সামান্য ভিন্ন উত্তর আসে:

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

> তাহলে ভিন্ন আউটপুট কি সমস্যা?

আপনার কাজের উপর নির্ভর করে। যদি আপনি নির্দিষ্ট উত্তর চান তাহলে সমস্যা। যদি আপনি "ভূগোলের যেকোন ৩টি প্রশ্ন তৈরি করুন" এর মতো বৈচিত্রপূর্ণ আউটপুট চান, তাহলে সমস্যা নয়।

### আউটপুট বৈচিত্র্যের জন্য টেম্পারেচার ব্যবহার

ঠিক আছে, আমরা সিদ্ধান্ত নিয়েছি আউটপুটকে আরও পূর্বানুমানযোগ্য বা নির্দিষ্ট করতে চাই। এটা কীভাবে করব?

টেম্পারেচার একটি ০ থেকে ১ এর মধ্যে মান, যেখানে ০ সবচেয়ে নির্দিষ্ট এবং ১ সবচেয়ে বৈচিত্র্যময়। ডিফল্ট মান ০.৭। চলুন দেখি ০.১ টেম্পারেচারে একই প্রম্পটের দুইটি ফলাফল:

> "Python ওয়েব API এর জন্য কোড তৈরি করুন"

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

প্রম্পট আবার চালালে ফলাফল:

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

এই দুই আউটপুটে খুব সামান্য পার্থক্য। এবার বিপরীত করি, টেম্পারেচার ০.৯ সেট করি:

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

এবং ০.৯ টেম্পারেচারে দ্বিতীয় প্রচেষ্টা:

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

আপনি দেখতে পাচ্ছেন, ফলাফল অনেক বেশি ভিন্ন।

> উল্লেখ্য, আরও অনেক প্যারামিটার আছে যা আপনি আউটপুট পরিবর্তনের জন্য পরিবর্তন করতে পারেন, যেমন টপ-ক, টপ-প, রিপিটিশন পেনাল্টি, দৈর্ঘ্য পেনাল্টি এবং ডাইভার্সিটি পেনাল্টি তবে এগুলো এই পাঠ্যক্রমের বাইরে।

## ভাল অনুশীলনসমূহ

আপনি যা চান তা পাওয়ার জন্য আপনি অনেক অনুশীলন প্রয়োগ করতে পারেন। আপনি যত বেশি প্রম্পট ব্যবহার করবেন, তত বেশি আপনি আপনার নিজস্বশৈলী খুঁজে পাবেন। 

আমরা যে প্রযুক্তিগুলো কভার করেছি তা ছাড়াও, এলএলএম প্রম্পট করার সময় বিবেচনা করার জন্য কিছু ভাল অনুশীলন রয়েছে।

বিবেচনা করার জন্য কিছু ভাল অনুশীলন এখানে দেওয়া হলো:

- **প্রসঙ্গ নির্দিষ্ট করুন**। প্রসঙ্গ গুরুত্বপূর্ণ, আপনি যত বেশি নির্দিষ্ট করতে পারেন যেমন ডোমেইন, বিষয় ইত্যাদি ততই ভালো।
- আউটপুট সীমাবদ্ধ করুন। আপনি যদি নির্দিষ্ট সংখ্যক আইটেম বা নির্দিষ্ট দৈর্ঘ্যের কিছু চান, তবে তা নির্দিষ্ট করুন।
- **কি এবং কিভাবে উভয়ই নির্দিষ্ট করুন**। মনে রাখবেন আপনি কোন কিছুর চাই এবং কিভাবে চান তা উভয়ই উল্লেখ করুন, যেমন "রাউটস products এবং customers সহ Python Web API তৈরি করুন, এটি ৩টি ফাইলে ভাগ করুন"।
- **টেমপ্লেট ব্যবহার করুন**। প্রায়ই, আপনি আপনার কোম্পানির ডেটা দিয়ে আপনার প্রম্পটগুলি সমৃদ্ধ করতে চান। এটি করার জন্য টেমপ্লেট ব্যবহার করুন। টেমপ্লেটে এমন ভেরিয়েবল থাকতে পারে যা আপনি আসল ডেটা দিয়ে প্রতিস্থাপন করবেন।
- **সঠিক বানান ব্যবহার করুন**। এলএলএমগুলি হয়তো সঠিক উত্তর দিতে পারে, কিন্তু আপনি যদি সঠিক বানান করেন, তাহলে আপনি আরও ভাল উত্তর পাবেন।

## অ্যাসাইনমেন্ট

রেপোজিটরি রুট থেকে Flask অ্যাসাইনমেন্ট এবং রেফারেন্স সলিউশনের জন্য ডিপেনডেন্সি ইনস্টল করুন।

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

রেপোজিটরি রুট থেকে স্টার্টার চালান।

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

এখানে Python-এ Flask ব্যবহার করে কিভাবে একটি সাধারণ API তৈরি করা যায় তার কোড রয়েছে:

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

GitHub Copilot বা ChatGPT মতো AI সহকারী ব্যবহার করুন এবং কোড উন্নত করতে "self-refine" প্রযুক্তি প্রয়োগ করুন।

## সমাধান

কোডে যথাযথ প্রম্পট যোগ করে অ্যাসাইনমেন্ট সমাধানের চেষ্টা করুন।

> [!TIP]
> উন্নতির জন্য একটি প্রম্পট তৈরি করুন, কতগুলি উন্নতি করতে চান তা সীমাবদ্ধ রাখা ভাল। আপনি নির্দিষ্টভাবে কিভাবে উন্নতি করবেন সেটিও চাইতে পারেন, যেমন আর্কিটেকচার, পারফরম্যান্স, সিকিউরিটি ইত্যাদি।

[সমাধান](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

স্টার্টার সার্ভার বন্ধ করার পর একই Python পরিবেশ ব্যবহার করে সমাধান চালান।

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## জ্ঞান পরীক্ষা

আমি কেন chain-of-thought প্রম্পটিং ব্যবহার করব? আমাকে ১টি সঠিক উত্তর এবং ২টি ভুল উত্তর দেখাও।

১। এলএলএমকে শেখাতে কিভাবে সমস্যা সমাধান করতে হয়।
১। বি, এলএলএমকে কোডে ভুল খুঁজে বের করতে শেখাতে।
১। সি, এলএলএমকে বিভিন্ন সমাধান নিয়ে আসতে নির্দেশ করতে।

উত্তর: ১, কারণ chain-of-thought হলো এলএলএমকে একটি সমস্যা সমাধানের ধাপ এবং সমাধানপ্রাপ্ত সাদৃশ্য সমস্যাগুলোর মাধ্যমে শেখানো।

## 🚀 চ্যালেঞ্জ

আপনি অ্যাসাইনমেন্টে self-refine প্রযুক্তি ব্যবহার করেছেন। আপনি যে কোন প্রোগ্রাম তৈরি করেছেন সেটি বিবেচনা করুন এবং কোন কোন উন্নতি আপনি প্রয়োগ করতে চান তা ভাবুন। এখন প্রস্তাবিত পরিবর্তনগুলি প্রয়োগ করতে self-refine প্রযুক্তি ব্যবহার করুন। আপনার মনে হলো ফলাফল কেমন, ভালো না খারাপ?

## অসাধারণ কাজ! আপনার শেখা চালিয়ে যান

এই পাঠ শেষ করার পর, আমাদের [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) দেখুন যাতে আপনি আপনার Generative AI জ্ঞান আরও বাড়াতে পারেন!

পরবর্তী লেসন ৬ এ যান যেখানে আমরা Prompt Engineering এর জ্ঞান প্রয়োগ করে [text generation apps তৈরি করব](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->