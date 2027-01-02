# اعلیٰ درجے کے پرامپٹس بنانا

[![اعلیٰ درجے کے پرامپٹس بنانا](../../../translated_images/ur/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

آئیے پچھلے باب میں سیکھی گئی چند باتوں کا خلاصہ کرتے ہیں:

> پرامپٹ _انجینئرنگ_ وہ عمل ہے جس کے ذریعے ہم **ماڈل کی رہنمائی کرتے ہیں تاکہ وہ زیادہ موزوں جوابات دے** اور اس کے لیے زیادہ مفید ہدایات یا سیاق و سباق فراہم کرتے ہیں۔

پرامپٹس لکھنے کے دو مراحل بھی ہیں: متعلقہ سیاق و سباق فراہم کرکے پرامپٹ تیار کرنا، اور _بہتری_, یعنی پرامپٹ کو بتدریج بہتر بنانے کا طریقہ۔

اب تک ہمیں پرامپٹس لکھنے کی کچھ بنیادی سمجھ آ چکی ہے، لیکن ہمیں مزید گہرائی میں جانے کی ضرورت ہے۔ اس باب میں آپ مختلف پرامپٹس آزمانے سے آگے بڑھ کر یہ سمجھیں گے کہ ایک پرامپٹ دوسرے سے بہتر کیوں ہوتا ہے۔ آپ چند بنیادی تکنیکوں کے مطابق پرامپٹس بنانا سیکھیں گے جن کا اطلاق کسی بھی LLM پر کیا جا سکتا ہے۔

## تعارف

اس باب میں ہم درج ذیل موضوعات کا احاطہ کریں گے:

- اپنے پرامپٹس پر مختلف تکنیکیں لاگو کرکے پرامپٹ انجینئرنگ کے علم میں اضافہ کریں۔
- اپنے پرامپٹس کو اس طرح ترتیب دیں کہ نتائج میں تنوع پیدا ہو۔

## سیکھنے کے اہداف

اس سبق کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- ایسی پرامپٹ انجینئرنگ تکنیکیں لاگو کرنا جو آپ کے پرامپٹس کے نتائج کو بہتر بنائیں۔
- ایسے پرامپٹس دینا جن کے نتائج متنوع یا متعین ہوں۔

## پرامپٹ انجینئرنگ

پرامپٹ انجینئرنگ ایسے پرامپٹس بنانے کا عمل ہے جو مطلوبہ نتیجہ پیدا کریں۔ پرامپٹ انجینئرنگ صرف متنی پرامپٹ لکھنے تک محدود نہیں۔ یہ انجینئرنگ کا باقاعدہ شعبہ نہیں بلکہ تکنیکوں کا ایک مجموعہ ہے جنہیں مطلوبہ نتیجہ حاصل کرنے کے لیے استعمال کیا جا سکتا ہے۔

### پرامپٹ کی ایک مثال

آئیے اس جیسے ایک سادہ پرامپٹ کو دیکھتے ہیں:

> جغرافیے پر 10 سوالات تیار کریں۔

اس پرامپٹ میں، دراصل آپ مختلف پرامپٹ تکنیکوں کا مجموعہ استعمال کر رہے ہیں۔

آئیے اسے الگ الگ سمجھتے ہیں۔

- **سیاق و سباق**, آپ بتاتے ہیں کہ موضوع جغرافیہ ہونا چاہیے۔
- **نتیجے کو محدود کرنا**, آپ زیادہ سے زیادہ 10 سوالات چاہتے ہیں۔

### سادہ پرامپٹنگ کی حدود

ممکن ہے کہ آپ کو مطلوبہ نتیجہ ملے یا نہ ملے۔ آپ کے لیے سوالات تیار تو ہو جائیں گے، لیکن جغرافیہ ایک وسیع موضوع ہے اور درج ذیل وجوہات کی بنا پر شاید آپ کو مطلوبہ چیز نہ ملے:

- **وسیع موضوع**, آپ کو معلوم نہیں ہوگا کہ سوالات ممالک، دارالحکومتوں، دریاؤں وغیرہ کے بارے میں ہوں گے یا نہیں۔
- **فارمیٹ**, اگر آپ چاہتے ہوں کہ سوالات ایک مخصوص انداز میں فارمیٹ کیے جائیں تو؟

جیسا کہ آپ دیکھ سکتے ہیں، پرامپٹس بناتے وقت بہت سی باتوں پر غور کرنا ہوتا ہے۔

اب تک ہم نے ایک سادہ پرامپٹ کی مثال دیکھی ہے، لیکن جنریٹو AI میں مختلف کرداروں اور صنعتوں سے تعلق رکھنے والے لوگوں کی مدد کرنے کی کہیں زیادہ صلاحیت ہے۔ آئیے اگلی بار چند بنیادی تکنیکیں دیکھتے ہیں۔

### پرامپٹنگ کی تکنیکیں

سب سے پہلے ہمیں سمجھنا ہوگا کہ پرامپٹنگ ایک _ابھرتی ہوئی_ LLM کی خاصیت ہے۔ اس کا مطلب ہے کہ یہ ماڈل میں شامل کوئی خصوصیت نہیں، بلکہ ایسی چیز ہے جسے ہم ماڈل استعمال کرتے ہوئے دریافت کرتے ہیں۔

کچھ بنیادی تکنیکیں ہیں جن سے ہم LLM کو پرامپٹ دے سکتے ہیں۔ آئیے انہیں دیکھتے ہیں۔

- **زیرو شاٹ پرامپٹنگ**, یہ پرامپٹنگ کی سب سے بنیادی شکل ہے۔ اس میں ایک ہی پرامپٹ کے ذریعے LLM سے صرف اس کے تربیتی ڈیٹا کی بنیاد پر جواب مانگا جاتا ہے۔
- **فیوشاٹ پرامپٹنگ**, اس قسم کی پرامپٹنگ میں ایک یا زیادہ مثالیں فراہم کرکے LLM کی رہنمائی کی جاتی ہے، جن کی مدد سے وہ جواب تیار کرتا ہے۔
- **چین آف تھاٹ**, اس قسم کی پرامپٹنگ میں LLM کو بتایا جاتا ہے کہ کسی مسئلے کو مراحل میں کیسے تقسیم کرنا ہے۔
- **تخلیق کردہ علم**, پرامپٹ کے جواب کو بہتر بنانے کے لیے، آپ پرامپٹ کے ساتھ مزید تخلیق کردہ حقائق یا علم فراہم کر سکتے ہیں۔
- **آسان سے مشکل کی طرف**, چین آف تھاٹ کی طرح، اس تکنیک میں مسئلے کو مراحل کی ایک ترتیب میں تقسیم کیا جاتا ہے، پھر ان مراحل کو باری باری مکمل کرنے کے لیے کہا جاتا ہے۔
- **خود اصلاح**, اس تکنیک میں LLM کے نتیجے پر تنقید کرکے پھر اس سے اسے بہتر بنانے کے لیے کہا جاتا ہے۔
- **مائیوٹک پرامپٹنگ**. یہاں آپ چاہتے ہیں کہ LLM کا جواب درست ہو، اس لیے آپ اس سے جواب کے مختلف حصوں کی وضاحت کرنے کو کہتے ہیں۔ یہ خود اصلاح کی ایک صورت ہے۔

### زیرو شاٹ پرامپٹنگ

پرامپٹنگ کا یہ انداز بہت سادہ ہے اور ایک ہی پرامپٹ پر مشتمل ہوتا ہے۔ LLMs کے بارے میں سیکھنا شروع کرتے وقت غالباً آپ یہی تکنیک استعمال کر رہے ہوتے ہیں۔ یہ ایک مثال ہے:

- پرامپٹ: الجبرا کیا ہے؟
- جواب: الجبرا ریاضی کی ایک شاخ ہے جو ریاضیاتی علامتوں اور ان علامتوں کو استعمال کرنے کے قواعد کا مطالعہ کرتی ہے۔

### فیوشاٹ پرامپٹنگ

پرامپٹنگ کا یہ انداز درخواست کے ساتھ چند مثالیں دے کر ماڈل کی مدد کرتا ہے۔ اس میں ایک ہی پرامپٹ کے ساتھ کام سے متعلق اضافی ڈیٹا شامل ہوتا ہے۔ یہ ایک مثال ہے:

- پرامپٹ: شیکسپیئر کے انداز میں ایک نظم لکھیں۔ یہاں شیکسپیئر کے چند سانیٹ کی مثالیں ہیں:
  سونٹ 18: کیا میں تمہارا موازنہ گرمیوں کے دن سے کروں؟ تم اس سے زیادہ دلکش اور معتدل ہو...
  سونٹ 116: مجھے سچے دلوں کے ملاپ میں رکاوٹیں ڈالنے نہ دو۔ محبت محبت نہیں، اگر بدلنے پر بدل جائے...
  سونٹ 132: تمہاری آنکھیں مجھے عزیز ہیں، اور وہ، مجھ پر ترس کھا کر، تمہارے دل کے عذاب کو حقارت سے ظاہر کرتی ہیں...
  اب چاند کے حسن پر ایک سانیٹ لکھیں۔
- جواب: آسمان پر چاند نرمی سے دمکتا ہے، چاندی جیسی روشنی میں اس کا لطیف حسن بکھرتا ہے...

مثالیں LLM کو مطلوبہ نتیجے کا سیاق و سباق، فارمیٹ یا انداز فراہم کرتی ہیں۔ ان سے ماڈل کو مخصوص کام سمجھنے اور زیادہ درست اور موزوں جوابات تیار کرنے میں مدد ملتی ہے۔

### چین آف تھاٹ

چین آف تھاٹ ایک نہایت دلچسپ تکنیک ہے، کیونکہ اس میں LLM کو مراحل کی ایک ترتیب سے گزارا جاتا ہے۔ خیال یہ ہے کہ LLM کو ایسی ہدایات دی جائیں کہ وہ سمجھ سکے کہ کوئی کام کیسے کرنا ہے۔ چین آف تھاٹ کے ساتھ اور اس کے بغیر درج ذیل مثال دیکھیں:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM کا جواب 5 ہے، جو غلط ہے۔ حساب کے مطابق درست جواب 1 سیب ہے (5 -3 -2 + 1 = 1).

تو ہم LLM کو یہ کام درست طریقے سے کرنا کیسے سکھا سکتے ہیں؟

آئیے چین آف تھاٹ آزماتے ہیں۔ چین آف تھاٹ لاگو کرنے کا مطلب ہے:

1. LLM کو اس سے ملتی جلتی مثال دیں۔
1. حساب دکھائیں، اور بتائیں کہ اسے درست طریقے سے کیسے کرنا ہے۔
1. اصل پرامپٹ فراہم کریں۔

یہ طریقہ ہے:

- پرامپٹ: لیزا کے پاس 7 سیب ہیں، وہ 1 سیب پھینک دیتی ہے، بارٹ کو 4 سیب دیتی ہے اور بارٹ ایک سیب واپس کر دیتا ہے:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ایلس کے پاس 5 سیب ہیں، وہ 3 سیب پھینک دیتی ہے، باب کو 2 دیتی ہے اور باب ایک سیب واپس کر دیتا ہے۔ ایلس کے پاس کتنے سیب ہیں؟
  جواب: 1

غور کریں کہ ہم ایک اور مثال اور حساب کے ساتھ خاصا طویل پرامپٹ لکھتے ہیں، پھر اصل پرامپٹ دیتے ہیں، اور یوں درست جواب 1 تک پہنچتے ہیں۔

جیسا کہ آپ دیکھ سکتے ہیں، چین آف تھاٹ ایک نہایت طاقتور تکنیک ہے۔

### تخلیق کردہ علم

اکثر جب آپ پرامپٹ بنانا چاہتے ہیں تو اپنی کمپنی کا ڈیٹا استعمال کرنا چاہتے ہیں۔ آپ چاہتے ہیں کہ پرامپٹ کا ایک حصہ کمپنی سے متعلق ہو اور دوسرا حصہ وہ اصل پرامپٹ ہو جس میں آپ کی دلچسپی ہے۔

مثال کے طور پر، اگر آپ بیمہ کے کاروبار میں ہیں تو آپ کا پرامپٹ کچھ اس طرح دکھائی دے سکتا ہے:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

اوپر آپ دیکھ سکتے ہیں کہ پرامپٹ ایک ٹیمپلیٹ کے ذریعے بنایا گیا ہے۔ ٹیمپلیٹ میں متعدد متغیرات ہیں، جن کی نشاندہی `{{variable}}`سے کی گئی ہے، اور انہیں کمپنی کے API سے حاصل کردہ اصل اقدار سے بدل دیا جائے گا۔

یہ ایک مثال ہے کہ کمپنی کے مواد سے متغیرات بدلنے کے بعد پرامپٹ کیسا دکھائی دے سکتا ہے:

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

اس پرامپٹ کو LLM میں چلانے سے اس طرح کا جواب ملے گا:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

جیسا کہ آپ دیکھ سکتے ہیں، یہ لائف انشورنس کی تجویز بھی دیتا ہے، جو اسے نہیں دینی چاہیے۔ اس نتیجے سے ظاہر ہوتا ہے کہ ہمیں پرامپٹ کو بہتر بنانا ہوگا اور اسے زیادہ واضح کرنا ہوگا کہ وہ کن چیزوں کی اجازت دے سکتا ہے۔ کچھ _آزمائش اور غلطی_, کے بعد ہم درج ذیل پرامپٹ تک پہنچتے ہیں:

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

غور کریں کہ _قسم_ اور _لاگت_ شامل کرنے کے ساتھ ساتھ کلیدی لفظ _محدود کریں_ استعمال کرنے سے LLM کو یہ سمجھنے میں مدد ملتی ہے کہ ہم کیا چاہتے ہیں۔

اب ہمیں درج ذیل جواب ملتا ہے:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

اس مثال کا مقصد یہ دکھانا تھا کہ اگرچہ ہم ایک بنیادی تکنیک جیسے _تخلیق کردہ علم_, استعمال کر رہے ہیں، تب بھی مطلوبہ نتیجہ حاصل کرنے کے لیے زیادہ تر صورتوں میں ہمیں پرامپٹ بہتر بنانے کی ضرورت ہوتی ہے۔

### آسان سے مشکل کی طرف

آسان سے مشکل کی طرف پرامپٹنگ کا مقصد ایک بڑے مسئلے کو ذیلی مسائل میں تقسیم کرنا ہے۔ اس طرح آپ بڑے مسئلے کو حل کرنے میں LLM کی رہنمائی کرتے ہیں۔ ڈیٹا سائنس اس کی ایک اچھی مثال ہے، جہاں آپ LLM سے مسئلے کو یوں تقسیم کرنے کے لیے کہہ سکتے ہیں:

> پرامپٹ: 5 مراحل میں ڈیٹا سائنس کیسے انجام دیں؟

آپ کا AI معاون اس طرح جواب دے گا:

1. ڈیٹا جمع کریں
1. ڈیٹا صاف کریں
1. ڈیٹا کا تجزیہ کریں
1. ڈیٹا کا خاکہ بنائیں
1. نتائج پیش کریں

### خود اصلاح، نتائج پر تنقید

جنریٹو AI اور LLMs کے نتائج پر بھروسا نہیں کیا جا سکتا؛ آپ کو ان کی تصدیق کرنا ہوگی۔ آخرکار، LLM آپ کو صرف یہ بتاتا ہے کہ اگلا سب سے زیادہ ممکنہ جملہ کیا ہے، نہ کہ کیا درست ہے۔ اس لیے اچھا طریقہ یہ ہے کہ LLM سے خود اپنے جواب پر تنقید کرنے کو کہیں، جس سے ہم خود اصلاح کی تکنیک تک پہنچتے ہیں۔

اس طریقے میں آپ درج ذیل مراحل پر عمل کرتے ہیں:

1. LLM سے مسئلہ حل کرنے کے لیے ابتدائی پرامپٹ پوچھیں
1. LLM جواب دیتا ہے
1. آپ جواب پر تنقید کرتے ہیں اور AI سے اسے بہتر بنانے کو کہتے ہیں
1. LLM دوبارہ جواب دیتا ہے، اس بار تنقید کو مدنظر رکھتے ہوئے اور اپنے تجویز کردہ حل پیش کرتے ہوئے

آپ اس عمل کو جتنی بار چاہیں دہرا سکتے ہیں۔

اس تکنیک کی ایک مثال یہ ہے:

> پرامپٹ: مصنوعات اور صارفین کے لیے روٹس کے ساتھ ایک Python Web API بنائیں

AI کا جواب:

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

> پرامپٹ: اوپر دیے گئے کوڈ میں 3 بہتریاں تجویز کریں

AI کا جواب:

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

جیسا کہ آپ دیکھ سکتے ہیں، AI کا اوپر دیا گیا جواب پہلی تجویز کردہ کوڈ کو بہتر بناتا ہے، جس کی وجہ پہلے جواب پر تنقید کرنا ہے۔

### مائیوٹک پرامپٹنگ

مائیوٹک پرامپٹنگ خود اصلاح سے ملتی جلتی تکنیک ہے، لیکن اس میں LLM سے اپنی وضاحت کرنے کو کہا جاتا ہے۔ مقصد LLM کے نتیجے میں تضادات کم کرنا ہے تاکہ یہ یقینی ہو کہ وہ درست جواب تک پہنچے۔ اس طریقے میں درج ذیل مراحل پر عمل کریں:

1. LLM سے سوال کا جواب دینے کو کہیں
1. جواب کے ہر حصے کے لیے LLM سے مزید تفصیل سے وضاحت کرنے کو کہیں۔
1. اگر کوئی تضادات ہوں تو متضاد حصوں کو مسترد کر دیں۔

مراحل 2 اور 3 کو اس وقت تک دہرائیں جب تک آپ تمام حصوں کا جائزہ نہ لے لیں اور جواب سے مطمئن نہ ہو جائیں۔

یہ ایک پرامپٹ کی مثال ہے:

> پرامپٹ: وبائی مرض کو روکنے کے لیے میں 5 مراحل میں بحرانی منصوبہ کیسے بنا سکتا ہوں؟
> LLM کا جواب:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

اس نے 5 مراحل کی نشاندہی کی ہے، لیکن کیا ہم طے کر سکتے ہیں کہ یہ درست ہے؟ آئیے LLM سے ہر مرحلے کی وضاحت کرنے کو کہتے ہیں:

> پرامپٹ: پہلے مرحلے کی مزید تفصیل سے وضاحت کریں۔ وبائی مرض کے دوران خطرات کیا ہیں؟

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

اس مرحلے پر ہم یہ یقینی بنانا چاہتے ہیں کہ LLM درست ہے، اس لیے ہم اس سے پہلے خطرے کی مزید تفصیل بیان کرنے کو کہتے ہیں اور امید کرتے ہیں کہ یہ اوپر دیے گئے جواب سے مطابقت رکھے گا:

> پرامپٹ: وبائی مرض میں سب سے بڑا خطرہ کون سا ہے اور کیوں؟

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> وبائی مرض میں دو سب سے بڑے خطرات کیا ہیں؟

```text
The two biggest risks are loss of life and loss of business.
```

اس مرحلے پر LLM کا جواب یکساں ہے اور وہ زندگی اور کاروبار کو دو بڑے خطرات قرار دیتا ہے۔ اب ہم اگلے مرحلے پر جا سکتے ہیں اور کافی حد تک پُراعتماد ہو سکتے ہیں۔ تاہم، ہمیں LLM پر آنکھیں بند کرکے بھروسا نہیں کرنا چاہیے؛ ہمیں نتائج کی ہمیشہ تصدیق کرنی چاہیے۔

## اپنے نتائج میں تنوع پیدا کریں

LLMs فطری طور پر غیر متعین ہوتے ہیں، یعنی ایک ہی پرامپٹ ہر بار چلانے پر آپ کو مختلف نتائج ملیں گے۔ مثال کے طور پر درج ذیل پرامپٹ آزمائیں:

> Python Web API کے لیے کوڈ تیار کریں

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

اسی پرامپٹ کو دوبارہ چلانے سے قدرے مختلف جواب ملتا ہے:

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

> تو کیا نتائج میں تنوع ایک مسئلہ ہے؟

یہ اس بات پر منحصر ہے کہ آپ کیا کرنا چاہتے ہیں۔ اگر آپ ایک مخصوص جواب چاہتے ہیں تو یہ مسئلہ ہے۔ اگر آپ متنوع نتیجے سے مطمئن ہیں، مثلاً جغرافیے پر کوئی بھی 3 سوالات تیار کریں، تو یہ مسئلہ نہیں۔

### نتائج میں تنوع پیدا کرنے کے لیے temperature استعمال کرنا

اچھا، تو ہم نے فیصلہ کیا ہے کہ نتائج کو زیادہ قابلِ پیش گوئی، یعنی زیادہ متعین بنانا چاہتے ہیں۔ ہم یہ کیسے کریں؟

Temperature کی قدر 0 اور 1 کے درمیان ہوتی ہے، جہاں 0 سب سے زیادہ متعین اور 1 سب سے زیادہ متنوع نتیجہ دیتا ہے۔ طے شدہ قدر 0.7 ہے۔ آئیے دیکھتے ہیں کہ temperature کو 0.1 پر رکھ کر ایک ہی پرامپٹ دو بار چلانے سے کیا ہوتا ہے:

> Python Web API کے لیے کوڈ تیار کریں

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

پرامپٹ دوبارہ چلانے سے ہمیں یہ نتیجہ ملتا ہے:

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

ان دونوں نتائج میں صرف معمولی سا فرق ہے۔ اب اس کے برعکس کرتے ہیں اور temperature کو 0.9 پر رکھتے ہیں:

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

اور temperature کی قدر 0.9 رکھ کر دوسری کوشش:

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

جیسا کہ آپ دیکھ سکتے ہیں، نتائج اس سے زیادہ مختلف نہیں ہو سکتے۔

> نوٹ کریں کہ نتائج میں تنوع پیدا کرنے کے لیے آپ مزید پیرامیٹرز تبدیل کر سکتے ہیں، مثلاً top-k، top-p، repetition penalty، length penalty اور diversity penalty، لیکن یہ اس نصاب کے دائرۂ کار سے باہر ہیں۔

## اچھے طریقے

بہت سے ایسے طریقے ہیں جنہیں اپنا کر آپ اپنی مطلوبہ چیز حاصل کرنے کی کوشش کر سکتے ہیں۔ جیسے جیسے آپ پرامپٹنگ کا زیادہ استعمال کریں گے، آپ کو اپنا انداز مل جائے گا۔

ہماری زیرِ بحث تکنیکوں کے علاوہ، LLM کو پرامپٹ دیتے وقت کچھ اچھے طریقوں پر غور کرنا بھی مفید ہے۔

غور کرنے کے لیے چند اچھے طریقے یہ ہیں:

- **سیاق و سباق واضح کریں**. سیاق و سباق اہم ہے؛ آپ جتنا زیادہ واضح کریں گے، مثلاً ڈومین، موضوع وغیرہ، اتنا ہی بہتر ہوگا۔
- آؤٹ پٹ محدود رکھیں۔ اگر آپ کو مخصوص تعداد میں آئٹمز یا مخصوص طوالت درکار ہو تو اس کی وضاحت کریں۔
- **کیا چاہیے اور کیسے چاہیے، دونوں واضح کریں**. یاد رکھیں کہ آپ کو یہ بھی بتانا ہے کہ آپ کیا چاہتے ہیں اور یہ بھی کہ کس طرح چاہتے ہیں۔ مثال کے طور پر، ”products اور customers روٹس کے ساتھ Python Web API بنائیں اور اسے 3 فائلوں میں تقسیم کریں۔“
- **ٹیمپلیٹس استعمال کریں**. اکثر آپ اپنی کمپنی کے ڈیٹا سے اپنے پرامپٹس کو مزید بہتر بنانا چاہیں گے۔ اس کے لیے ٹیمپلیٹس استعمال کریں۔ ٹیمپلیٹس میں متغیرات ہو سکتے ہیں جنہیں آپ اصل ڈیٹا سے بدل سکتے ہیں۔
- **ہجے درست لکھیں**. LLM آپ کو درست جواب دے سکتے ہیں، لیکن اگر آپ کے ہجے درست ہوں گے تو آپ کو بہتر جواب ملے گا۔

## اسائنمنٹ

ریپوزٹری کے روٹ سے، Flask اسائنمنٹ اور حوالہ حل کے لیے انحصار انسٹال کریں۔

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

ریپوزٹری کے روٹ سے اسٹارٹر چلائیں۔

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

یہاں Python میں لکھا ہوا کوڈ ہے جو دکھاتا ہے کہ Flask استعمال کرتے ہوئے ایک سادہ API کیسے بنائی جائے:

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

کوڈ کو بہتر بنانے کے لیے GitHub Copilot یا ChatGPT جیسے AI معاون کا استعمال کریں اور ”self-refine“ تکنیک اپنائیں۔

## حل

براہِ کرم کوڈ میں موزوں پرامپٹس شامل کرکے اسائنمنٹ حل کرنے کی کوشش کریں۔

> [!TIP]
> اسے بہتر بنانے کے لیے پرامپٹ لکھیں؛ بہتریوں کی تعداد محدود رکھنا اچھا خیال ہے۔ آپ اسے کسی خاص پہلو، مثلاً آرکیٹیکچر، کارکردگی، سیکیورٹی وغیرہ کے حوالے سے بہتر بنانے کو بھی کہہ سکتے ہیں۔

[حل](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

اسٹارٹر سرور بند کرنے کے بعد، اسی Python ماحول کو استعمال کرتے ہوئے حل چلائیں۔

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## علم کی جانچ

میں چین آف تھاٹ پرامپٹنگ کیوں استعمال کروں گا؟ مجھے 1 درست جواب اور 2 غلط جواب دکھائیں۔

1. LLM کو یہ سکھانے کے لیے کہ کوئی مسئلہ کیسے حل کیا جائے۔
1. B، LLM کو کوڈ میں غلطیاں تلاش کرنا سکھانے کے لیے۔
1. C، LLM کو مختلف حل پیش کرنے کی ہدایت دینے کے لیے۔

A: 1، کیونکہ چین آف تھاٹ کا مقصد LLM کو مراحل کی ایک ترتیب، اور اسی طرح کے مسائل اور ان کے حل دکھا کر یہ سکھانا ہے کہ مسئلہ کیسے حل کیا جائے۔

## 🚀 چیلنج

آپ نے ابھی اسائنمنٹ میں self-refine تکنیک استعمال کی ہے۔ اپنے بنائے ہوئے کسی بھی پروگرام کو لیں اور غور کریں کہ آپ اس میں کون سی بہتریاں کرنا چاہیں گے۔ اب تجویز کردہ تبدیلیاں لاگو کرنے کے لیے self-refine تکنیک استعمال کریں۔ آپ کے خیال میں نتیجہ بہتر تھا یا بدتر؟

## بہت خوب! اپنی سیکھنے کا سلسلہ جاری رکھیں

یہ سبق مکمل کرنے کے بعد، ہماری [جنریٹو AI سیکھنے کی کلیکشن](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) دیکھیں تاکہ جنریٹو AI کے بارے میں اپنا علم مزید بڑھا سکیں!

سبق 6 پر جائیں، جہاں ہم پرامپٹ انجینئرنگ کے اپنے علم کو لاگو کریں گے، [متن تیار کرنے والی ایپس بنا کر](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->