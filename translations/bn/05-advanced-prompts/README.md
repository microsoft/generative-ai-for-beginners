# উন্নত প্রম্পট তৈরি

[![উন্নত প্রম্পট তৈরি](../../../translated_images/bn/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

আগের অধ্যায়ের কয়েকটি বিষয় আবার মনে করি:

> প্রম্পট _ইঞ্জিনিয়ারিং_ হলো এমন একটি প্রক্রিয়া, যার মাধ্যমে আমরা **মডেলকে আরও প্রাসঙ্গিক উত্তর দিতে নির্দেশনা দিই** আরও কার্যকর নির্দেশনা বা প্রাসঙ্গিক তথ্য দিয়ে।

প্রম্পট লেখারও দুটি ধাপ রয়েছে: প্রাসঙ্গিক তথ্য দিয়ে প্রম্পট তৈরি করা এবং _অপ্টিমাইজেশন_, অর্থাৎ, কীভাবে ধীরে ধীরে প্রম্পটকে আরও উন্নত করা যায়।

এ পর্যায়ে, প্রম্পট লেখার প্রাথমিক ধারণা আমাদের আছে, তবে আরও গভীরে যেতে হবে। এই অধ্যায়ে আপনি বিভিন্ন প্রম্পট পরীক্ষা করার পাশাপাশি বুঝতে পারবেন কেন একটি প্রম্পট অন্যটির চেয়ে ভালো। যেকোনো LLM-এ প্রয়োগ করা যায় এমন কিছু মৌলিক কৌশল অনুসরণ করে কীভাবে প্রম্পট তৈরি করতে হয়, তা শিখবেন।

## ভূমিকা

এই অধ্যায়ে আমরা নিচের বিষয়গুলো আলোচনা করব:

- আপনার প্রম্পটে বিভিন্ন কৌশল প্রয়োগ করে প্রম্পট ইঞ্জিনিয়ারিং সম্পর্কে জ্ঞান বাড়ান।
- আউটপুটে বৈচিত্র্য আনার জন্য আপনার প্রম্পট কনফিগার করুন।

## শেখার লক্ষ্য

এই পাঠ শেষ করার পর আপনি পারবেন:

- প্রম্পটের ফলাফল উন্নত করে এমন প্রম্পট ইঞ্জিনিয়ারিং কৌশল প্রয়োগ করতে।
- বৈচিত্র্যময় অথবা নির্ধারিত ফলাফল পাওয়ার জন্য প্রম্পট দিতে।

## প্রম্পট ইঞ্জিনিয়ারিং

প্রম্পট ইঞ্জিনিয়ারিং হলো এমন প্রম্পট তৈরি করার প্রক্রিয়া, যা কাঙ্ক্ষিত ফলাফল তৈরি করবে। প্রম্পট ইঞ্জিনিয়ারিং শুধু একটি টেক্সট প্রম্পট লেখার চেয়ে অনেক বেশি কিছু। এটি কোনো প্রকৌশল শাস্ত্র নয়; বরং কাঙ্ক্ষিত ফলাফল পেতে প্রয়োগযোগ্য কিছু কৌশলের সমষ্টি।

### প্রম্পটের একটি উদাহরণ

এ রকম একটি সাধারণ প্রম্পট বিবেচনা করা যাক:

> ভূগোল বিষয়ে ১০টি প্রশ্ন তৈরি করুন।

এই প্রম্পটে, আসলে আপনি কয়েকটি ভিন্ন প্রম্পট কৌশল প্রয়োগ করছেন।

এটি বিশ্লেষণ করা যাক।

- **প্রাসঙ্গিক তথ্য**, আপনি উল্লেখ করেছেন যে বিষয়টি হওয়া উচিত "ভূগোল"।
- **আউটপুট সীমিত করা**, আপনি চান প্রশ্নের সংখ্যা ১০টির বেশি না হোক।

### সহজ প্রম্পটের সীমাবদ্ধতা

আপনি কাঙ্ক্ষিত ফলাফল পেতেও পারেন, নাও পারেন। প্রশ্ন তৈরি হবে ঠিকই, কিন্তু ভূগোল একটি বিস্তৃত বিষয় এবং নিচের কারণগুলোর জন্য আপনি হয়তো আপনার চাওয়া ফল পাবেন না:

- **বিস্তৃত বিষয়**, আপনি জানেন না প্রশ্নগুলো দেশ, রাজধানী, নদী ইত্যাদি নিয়ে হবে কি না।
- **বিন্যাস**, আপনি যদি প্রশ্নগুলো একটি নির্দিষ্ট বিন্যাসে চান, তাহলে কী হবে?

আপনি দেখতে পাচ্ছেন, প্রম্পট তৈরি করার সময় অনেক কিছু বিবেচনা করতে হয়।

এ পর্যন্ত আমরা একটি সাধারণ প্রম্পটের উদাহরণ দেখেছি, কিন্তু জেনারেটিভ AI মানুষকে বিভিন্ন ভূমিকা ও শিল্পক্ষেত্রে সহায়তা করার জন্য আরও অনেক কিছু করতে পারে। এবার কয়েকটি মৌলিক কৌশল দেখে নেওয়া যাক।

### প্রম্পট দেওয়ার কৌশল

প্রথমে আমাদের বুঝতে হবে যে প্রম্পট দেওয়া হলো একটি _ব্যবহার থেকে উদ্ভূত_ LLM-এর বৈশিষ্ট্য; অর্থাৎ এটি মডেলের মধ্যে তৈরি করা কোনো বৈশিষ্ট্য নয়, বরং মডেলটি ব্যবহার করতে করতে আমরা এটি আবিষ্কার করি।

LLM-কে প্রম্পট দেওয়ার জন্য আমরা কিছু মৌলিক কৌশল ব্যবহার করতে পারি। সেগুলো দেখে নেওয়া যাক।

- **জিরো-শট প্রম্পটিং**, এটি প্রম্পট দেওয়ার সবচেয়ে মৌলিক ধরন। এখানে একটিমাত্র প্রম্পটের মাধ্যমে LLM-এর প্রশিক্ষণ-তথ্যের ভিত্তিতে উত্তর চাওয়া হয়।
- **ফিউ-শট প্রম্পটিং**, এই ধরনের প্রম্পটিংয়ে এক বা একাধিক উদাহরণ দেওয়া হয়, যেগুলোর ওপর নির্ভর করে LLM উত্তর তৈরি করতে পারে।
- **চেইন-অব-থট**, এই ধরনের প্রম্পটিংয়ে LLM-কে বলা হয় কীভাবে কোনো সমস্যাকে ধাপে ধাপে ভাঙতে হবে।
- **উৎপন্ন জ্ঞান**, প্রম্পটের উত্তর উন্নত করতে, আপনি প্রম্পটের সঙ্গে অতিরিক্তভাবে তৈরি করা তথ্য বা জ্ঞান দিতে পারেন।
- **সহজ থেকে কঠিন**, চেইন-অব-থটের মতোই, এই কৌশলে একটি সমস্যাকে কয়েকটি ধাপে ভেঙে প্রতিটি ধাপ ক্রমানুসারে সম্পন্ন করতে বলা হয়।
- **স্ব-পরিমার্জন**, এই কৌশলে LLM-এর আউটপুটের সমালোচনা করে সেটিকে উন্নত করতে বলা হয়।
- **মায়েউটিক প্রম্পটিং**. এখানে আপনার লক্ষ্য হলো LLM-এর উত্তর সঠিক কি না নিশ্চিত হওয়া, তাই উত্তরের বিভিন্ন অংশ ব্যাখ্যা করতে বলা হয়। এটি স্ব-পরিমার্জনের একটি ধরন।

### জিরো-শট প্রম্পটিং

এই ধরনের প্রম্পটিং খুবই সহজ; এতে একটি মাত্র প্রম্পট থাকে। LLM সম্পর্কে শেখা শুরু করার সময় সম্ভবত আপনি এই কৌশলটিই ব্যবহার করছেন। এখানে একটি উদাহরণ রয়েছে:

- প্রম্পট: "বীজগণিত কী?"
- উত্তর: "বীজগণিত গণিতের একটি শাখা, যেখানে গাণিতিক প্রতীক এবং সেগুলো নিয়ে কাজ করার নিয়মাবলি অধ্যয়ন করা হয়।"

### ফিউ-শট প্রম্পটিং

অনুরোধের সঙ্গে কয়েকটি উদাহরণ দিয়ে এই ধরনের প্রম্পটিং মডেলকে সহায়তা করে। এতে কাজ-নির্দিষ্ট অতিরিক্ত তথ্যসহ একটি প্রম্পট থাকে। এখানে একটি উদাহরণ রয়েছে:

- প্রম্পট: "শেক্‌সপিয়ারের শৈলীতে একটি কবিতা লিখুন। শেক্‌সপিয়ারীয় সনেটের কয়েকটি উদাহরণ নিচে দেওয়া হলো:
  সনেট ১৮: 'তোমাকে কি গ্রীষ্মের দিনের সঙ্গে তুলনা করব? তুমি তার চেয়ে সুন্দর ও কোমলতর...'
  সনেট ১১৬: 'সত্যনিষ্ঠ হৃদয়ের মিলনে বাধা দিতে দিও না। প্রেম তো প্রেম নয়, যা পরিবর্তনের সঙ্গে বদলে যায়...'
  সনেট ১৩২: 'তোমার চোখ দুটিকে আমি ভালোবাসি; তারা যেন আমার প্রতি করুণাবশত, তোমার হৃদয় আমাকে অবজ্ঞা করে কষ্ট দেয়...'
  এবার চাঁদের সৌন্দর্য নিয়ে একটি সনেট লিখুন।"
- উত্তর: "আকাশে চাঁদ মৃদু আলোয় ঝলমল করে, রুপালি আভায় ছড়ায় তার কোমল মাধুর্য,..."

উদাহরণগুলো কাঙ্ক্ষিত আউটপুটের প্রাসঙ্গিক তথ্য, বিন্যাস বা শৈলী LLM-কে জানায়। এগুলো মডেলকে নির্দিষ্ট কাজটি বুঝতে এবং আরও নির্ভুল ও প্রাসঙ্গিক উত্তর তৈরি করতে সাহায্য করে।

### চেইন-অব-থট

চেইন-অব-থট একটি বেশ আকর্ষণীয় কৌশল, কারণ এতে LLM-কে ধারাবাহিক কয়েকটি ধাপের মধ্য দিয়ে পরিচালিত করা হয়। এর উদ্দেশ্য হলো LLM-কে এমনভাবে নির্দেশনা দেওয়া, যাতে এটি কোনো কাজ কীভাবে করতে হয় তা বুঝতে পারে। চেইন-অব-থট ব্যবহার করে এবং না করে নিচের উদাহরণটি বিবেচনা করুন:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

হিসাব অনুযায়ী সঠিক উত্তর ১টি আপেল হলেও LLM উত্তর দেয় ৫, যা ভুল। হিসাবটি হলো (5 -3 -2 + 1 = 1).

তাহলে LLM-কে কীভাবে সঠিকভাবে এটি করতে শেখানো যায়?

চেইন-অব-থট চেষ্টা করে দেখি। চেইন-অব-থট প্রয়োগ করার অর্থ হলো:

1. LLM-কে একই ধরনের একটি উদাহরণ দিন।
1. হিসাবটি দেখান এবং কীভাবে সঠিকভাবে হিসাব করতে হয় তা বোঝান।
1. মূল প্রম্পটটি দিন।

এভাবে করা যায়:

- প্রম্পট: "লিসার ৭টি আপেল আছে, সে ১টি আপেল ফেলে দেয়, বার্টকে ৪টি আপেল দেয় এবং বার্ট একটি ফিরিয়ে দেয়:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  অ্যালিসের ৫টি আপেল আছে, সে ৩টি আপেল ফেলে দেয়, ববকে ২টি দেয় এবং বব একটি ফিরিয়ে দেয়। অ্যালিসের কাছে কয়টি আপেল আছে?"
  উত্তর: ১

লক্ষ্য করুন, অন্য একটি উদাহরণ ও হিসাবসহ মূল প্রম্পটটি দিয়ে আমরা অনেক দীর্ঘ প্রম্পট লিখেছি, এবং সঠিক উত্তর ১ পেয়েছি।

আপনি দেখতে পাচ্ছেন, চেইন-অব-থট একটি অত্যন্ত কার্যকর কৌশল।

### উৎপন্ন জ্ঞান

অনেক সময় প্রম্পট তৈরি করার ক্ষেত্রে আপনি নিজের কোম্পানির ডেটা ব্যবহার করতে চান। প্রম্পটের একটি অংশ কোম্পানির তথ্য থেকে আসবে, আর অন্য অংশটি হবে আপনার কাঙ্ক্ষিত আসল প্রম্পট।

উদাহরণ হিসেবে, আপনি যদি বীমা ব্যবসায় থাকেন, তাহলে আপনার প্রম্পটটি এ রকম হতে পারে:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

উপরে দেখুন, টেমপ্লেট ব্যবহার করে কীভাবে প্রম্পটটি তৈরি করা হয়েছে। টেমপ্লেটে কয়েকটি ভেরিয়েবল আছে, যেগুলোকে চিহ্নিত করা হয়েছে `{{variable}}`দিয়ে; এগুলো কোম্পানির API থেকে পাওয়া প্রকৃত মান দিয়ে প্রতিস্থাপন করা হবে।

কোম্পানির তথ্য দিয়ে ভেরিয়েবলগুলো প্রতিস্থাপন করলে প্রম্পটটি কেমন হতে পারে, তার একটি উদাহরণ এখানে দেওয়া হলো:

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

এই প্রম্পটটি LLM-এ চালালে এ রকম উত্তর পাওয়া যাবে:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

আপনি দেখতে পাচ্ছেন, এটি জীবন বীমারও পরামর্শ দিচ্ছে, যা করা উচিত নয়। এই ফলাফল থেকে বোঝা যায় যে কী অনুমোদিত, সে বিষয়ে আরও স্পষ্ট করে প্রম্পটটি পরিবর্তন করে অপ্টিমাইজ করতে হবে। কিছু _পরীক্ষা-নিরীক্ষার_, পর আমরা নিচের প্রম্পটটি পাই:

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

লক্ষ্য করুন, _ধরন_ এবং _খরচ_ যোগ করার পাশাপাশি _সীমাবদ্ধ করুন_ কীওয়ার্ডটি ব্যবহার করায় LLM বুঝতে পারে আমরা কী চাই।

এখন আমরা নিচের উত্তরটি পাই:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

এই উদাহরণের উদ্দেশ্য ছিল দেখানো যে, এমনকি _উৎপন্ন জ্ঞানের_, মতো একটি মৌলিক কৌশল ব্যবহার করলেও, কাঙ্ক্ষিত ফল পেতে বেশিরভাগ ক্ষেত্রে প্রম্পট অপ্টিমাইজ করতে হয়।

### সহজ থেকে কঠিন

সহজ-থেকে-কঠিন প্রম্পটিংয়ের ধারণা হলো একটি বড় সমস্যাকে উপসমস্যায় ভাগ করা। এভাবে আপনি LLM-কে বড় সমস্যাটি কীভাবে "জয়" করতে হবে, তা বুঝিয়ে দিতে পারেন। ডেটা সায়েন্সের ক্ষেত্রে একটি ভালো উদাহরণ হতে পারে LLM-কে সমস্যাটি এভাবে ভাগ করতে বলা:

> প্রম্পট: ৫টি ধাপে কীভাবে ডেটা সায়েন্স করতে হয়?

আপনার AI সহকারীর উত্তর হবে:

1. ডেটা সংগ্রহ
1. ডেটা পরিষ্কার
1. ডেটা বিশ্লেষণ
1. ডেটা চিত্রায়ন
1. ডেটা উপস্থাপন

### স্ব-পরিমার্জন: ফলাফলের সমালোচনা

জেনারেটিভ AI ও LLM-এর ক্ষেত্রে আউটপুটকে অন্ধভাবে বিশ্বাস করা যায় না। আপনাকে তা যাচাই করতে হবে। কারণ, LLM আপনাকে সঠিক তথ্য নয়, বরং পরবর্তী সময়ে বলার সম্ভাবনা সবচেয়ে বেশি এমন কথাটিই উপস্থাপন করে। তাই LLM-কে নিজের উত্তর সমালোচনা করতে বলা ভালো ধারণা; এ থেকেই স্ব-পরিমার্জন কৌশলটি আসে।

এটি যেভাবে কাজ করে, তা হলো নিচের ধাপগুলো অনুসরণ করা:

1. LLM-কে সমস্যা সমাধানের জন্য প্রাথমিক প্রম্পট দিন
1. LLM উত্তর দেয়
1. আপনি উত্তরটির সমালোচনা করে AI-কে তা উন্নত করতে বলেন
1. LLM আবার উত্তর দেয়; এবার সমালোচনাটি বিবেচনা করে এবং নিজে যে সমাধানগুলো পেয়েছে তা প্রস্তাব করে

আপনি যতবার চান এই প্রক্রিয়াটি পুনরাবৃত্তি করতে পারেন।

এই কৌশল ব্যবহার করে একটি উদাহরণ এখানে দেওয়া হলো:

> প্রম্পট: "products এবং customers রুটসহ একটি Python Web API তৈরি করুন"

AI-এর উত্তর:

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

AI-এর উত্তর:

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

আপনি দেখতে পাচ্ছেন, প্রথম উত্তরের সমালোচনার কারণে AI-এর ওপরের উত্তরটি প্রথম প্রস্তাবিত কোডকে উন্নত করছে।

### মায়েউটিক প্রম্পটিং

মায়েউটিক প্রম্পটিং স্ব-পরিমার্জনের মতো একটি কৌশল, তবে এতে LLM-কে নিজের উত্তর ব্যাখ্যা করতে বলার ওপর বেশি জোর দেওয়া হয়। LLM-এর আউটপুটে অসংগতি কমানো, যাতে এটি সঠিক উত্তরে পৌঁছায়, এ কৌশলের লক্ষ্য। অনুসরণীয় ধাপগুলো হলো:

1. LLM-কে একটি প্রশ্নের উত্তর দিতে বলুন
1. উত্তরের প্রতিটি অংশের ক্ষেত্রে LLM-কে আরও বিস্তারিতভাবে ব্যাখ্যা করতে বলুন।
1. অসংগতি থাকলে, অসংগত অংশগুলো বাদ দিন।

সব অংশ পর্যালোচনা করে উত্তরটি নিয়ে সন্তুষ্ট না হওয়া পর্যন্ত ২ ও ৩ নম্বর ধাপ পুনরাবৃত্তি করুন।

এখানে একটি উদাহরণ প্রম্পট দেওয়া হলো:

> প্রম্পট: মহামারি মোকাবিলায় ৫টি ধাপে কীভাবে একটি সংকট পরিকল্পনা তৈরি করব?
> LLM-এর উত্তর:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

এটি ৫টি ধাপ শনাক্ত করেছে, কিন্তু এগুলো সঠিক কি না আমরা কীভাবে বুঝব? LLM-কে প্রতিটি ধাপ ব্যাখ্যা করতে বলি:

> প্রম্পট: প্রথম ধাপটি আরও বিস্তারিতভাবে ব্যাখ্যা করুন; মহামারির ঝুঁকিগুলো কী কী, বিস্তারিতভাবে বলুন।

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

এ পর্যায়ে, LLM সঠিক কি না তা নিশ্চিত হতে আমরা তাকে প্রথম ঝুঁকিটি আরও বিস্তারিতভাবে ব্যাখ্যা করতে বলি এবং আশা করি ব্যাখ্যাটি আগের উত্তরের সঙ্গে সামঞ্জস্যপূর্ণ হবে:

> প্রম্পট: মহামারিতে সবচেয়ে বড় ঝুঁকি কোনটি এবং কেন?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> মহামারিতে সবচেয়ে বড় দুটি ঝুঁকি কী?

```text
The two biggest risks are loss of life and loss of business.
```

এ পর্যায়ে, LLM-এর উত্তর সামঞ্জস্যপূর্ণ এবং এটি "জীবন" ও "ব্যবসা"কে শীর্ষ দুটি ঝুঁকি হিসেবে উল্লেখ করে। এখন আমরা পরবর্তী ধাপে যেতে পারি এবং যথেষ্ট আত্মবিশ্বাসী হতে পারি। তবে, LLM-কে অন্ধভাবে বিশ্বাস করা উচিত নয়; আউটপুট সবসময় যাচাই করা উচিত।

## আপনার আউটপুটে বৈচিত্র্য আনুন

LLM স্বভাবতই অনির্ধারিত, অর্থাৎ একই প্রম্পট প্রতিবার চালালে ভিন্ন ফলাফল পাবেন। উদাহরণ হিসেবে নিচের প্রম্পটটি চেষ্টা করুন:

> "একটি Python Web API-এর কোড তৈরি করুন"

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

একই প্রম্পট আবার চালালে সামান্য ভিন্ন উত্তর তৈরি হয়:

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

> তাহলে আউটপুটের এই বৈচিত্র্য কি সমস্যা?

আপনি কী করতে চাইছেন, তার ওপর নির্ভর করে। আপনি যদি নির্দিষ্ট উত্তর চান, তাহলে এটি সমস্যা। কিন্তু "ভূগোল বিষয়ে যেকোনো ৩টি প্রশ্ন তৈরি করুন"-এর মতো বৈচিত্র্যময় আউটপুটে আপনার আপত্তি না থাকলে, এটি সমস্যা নয়।

### আউটপুটে বৈচিত্র্য আনতে তাপমাত্রা ব্যবহার

আচ্ছা, আমরা ঠিক করেছি আউটপুটকে আরও পূর্বানুমানযোগ্য, অর্থাৎ আরও নির্ধারিত করতে চাই। কীভাবে তা করব?

তাপমাত্রা হলো ০ থেকে ১-এর মধ্যে একটি মান; ০ সবচেয়ে নির্ধারিত এবং ১ সবচেয়ে বৈচিত্র্যময়। ডিফল্ট মান ০.৭। তাপমাত্রা ০.১ সেট করে একই প্রম্পট দুবার চালালে কী হয়, দেখা যাক:

> "একটি Python Web API-এর কোড তৈরি করুন"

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

প্রম্পটটি আবার চালালে এই ফলাফল পাওয়া যায়:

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

এই দুটি আউটপুটের মধ্যে সামান্যই পার্থক্য আছে। এবার উল্টোটা করি, তাপমাত্রা ০.৯ সেট করি:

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

এবং তাপমাত্রার মান ০.৯ রেখে দ্বিতীয়বার চেষ্টা করি:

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

আপনি দেখতে পাচ্ছেন, ফলাফলগুলো এর চেয়ে বেশি বৈচিত্র্যময় হতে পারত না।

> মনে রাখবেন, আউটপুটে বৈচিত্র্য আনতে আরও কিছু প্যারামিটার পরিবর্তন করা যায়, যেমন top-k, top-p, repetition penalty, length penalty এবং diversity penalty; তবে এগুলো এই পাঠ্যক্রমের আওতার বাইরে।

## ভালো অনুশীলন

আপনি যা চান তা পাওয়ার চেষ্টা করতে অনেক ধরনের পদ্ধতি প্রয়োগ করতে পারেন। প্রম্পট ব্যবহার করতে করতে আপনি নিজের ধরন খুঁজে পাবেন।

এ পর্যন্ত আলোচনা করা কৌশলগুলোর পাশাপাশি, LLM-কে প্রম্পট দেওয়ার সময় বিবেচনা করার মতো কিছু ভালো অভ্যাস রয়েছে।

বিবেচনা করার মতো কিছু ভালো অভ্যাস হলো:

- **প্রসঙ্গ নির্দিষ্ট করুন**. প্রসঙ্গ গুরুত্বপূর্ণ। ডোমেইন, বিষয় ইত্যাদি যত বেশি নির্দিষ্ট করবেন, তত ভালো।
- আউটপুট সীমিত করুন। নির্দিষ্ট সংখ্যক আইটেম বা নির্দিষ্ট দৈর্ঘ্য চাইলে তা উল্লেখ করুন।
- **কী চান এবং কীভাবে চান—দুটিই উল্লেখ করুন**. আপনি কী চান এবং কীভাবে চান, দুটিই উল্লেখ করতে মনে রাখবেন। উদাহরণস্বরূপ, পণ্য ও গ্রাহকদের জন্য রুটসহ একটি Python Web API তৈরি করুন এবং সেটিকে ৩টি ফাইলে ভাগ করুন।
- **টেমপ্লেট ব্যবহার করুন**. প্রায়ই আপনি আপনার কোম্পানির ডেটা দিয়ে প্রম্পটকে সমৃদ্ধ করতে চাইবেন। এটি করতে টেমপ্লেট ব্যবহার করুন। টেমপ্লেটে এমন ভেরিয়েবল থাকতে পারে, যেগুলো আপনি প্রকৃত ডেটা দিয়ে প্রতিস্থাপন করবেন।
- **বানান সঠিক রাখুন**. LLM হয়তো আপনাকে সঠিক উত্তর দেবে, তবে বানান সঠিক রাখলে আরও ভালো উত্তর পাবেন।

## অ্যাসাইনমেন্ট

রিপোজিটরির মূল ডিরেক্টরি থেকে Flask অ্যাসাইনমেন্ট এবং রেফারেন্স সমাধানের নির্ভরতাগুলো ইনস্টল করুন।

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

রিপোজিটরির মূল ডিরেক্টরি থেকে স্টার্টারটি চালান।

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flask ব্যবহার করে কীভাবে একটি সাধারণ API তৈরি করতে হয়, তার Python কোড এখানে দেওয়া হলো:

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

কোডটি উন্নত করতে GitHub Copilot বা ChatGPT-এর মতো কোনো AI সহকারী ব্যবহার করুন এবং self-refine কৌশলটি প্রয়োগ করুন।

## সমাধান

কোডে উপযুক্ত প্রম্পট যোগ করে অ্যাসাইনমেন্টটি সমাধান করার চেষ্টা করুন।

> [!TIP]
> কোডটি উন্নত করতে বলার জন্য একটি প্রম্পট লিখুন। কতগুলো উন্নতি চাইছেন, তা সীমিত রাখা ভালো। নির্দিষ্ট কোনো দিক—যেমন আর্কিটেকচার, পারফরম্যান্স, নিরাপত্তা ইত্যাদি—উন্নত করতেও বলতে পারেন।

[সমাধান](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

স্টার্টার সার্ভার বন্ধ করার পর, একই Python পরিবেশ ব্যবহার করে সমাধানটি চালান।

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## জ্ঞান যাচাই

আমি কেন chain-of-thought প্রম্পটিং ব্যবহার করব? আমাকে ১টি সঠিক উত্তর এবং ২টি ভুল উত্তর দেখান।

1. সমস্যা সমাধান করতে LLM-কে শেখানোর জন্য।
1. B, কোডের ত্রুটি খুঁজে বের করতে LLM-কে শেখানোর জন্য।
1. C, LLM-কে বিভিন্ন সমাধান বের করতে নির্দেশ দেওয়ার জন্য।

A: 1, কারণ chain-of-thought-এর উদ্দেশ্য হলো একাধিক ধাপ এবং একই ধরনের সমস্যা কীভাবে সমাধান করা হয়েছে তা দেখিয়ে LLM-কে সমস্যা সমাধান শেখানো।

## 🚀 চ্যালেঞ্জ

অ্যাসাইনমেন্টে আপনি刚ই self-refine কৌশলটি ব্যবহার করেছেন। আপনার তৈরি যেকোনো একটি প্রোগ্রাম নিয়ে ভাবুন—এতে কী কী উন্নতি করতে চান? এবার প্রস্তাবিত পরিবর্তনগুলো প্রয়োগ করতে self-refine কৌশলটি ব্যবহার করুন। ফলাফলটি কেমন মনে হলো—আগের চেয়ে ভালো, নাকি খারাপ?

## দারুণ কাজ! শেখা চালিয়ে যান

এই পাঠটি শেষ করার পর, আমাদের [জেনারেটিভ এআই লার্নিং কালেকশন](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) দেখে জেনারেটিভ এআই সম্পর্কে আপনার জ্ঞান আরও বাড়িয়ে তুলুন!

পাঠ ৬-এ যান, যেখানে আমরা প্রম্পট ইঞ্জিনিয়ারিংয়ের জ্ঞান কাজে লাগাব [টেক্সট জেনারেশন অ্যাপ তৈরি করতে](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->