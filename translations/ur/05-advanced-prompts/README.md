# اعلیٰ درجے کے پرامپٹس بنانا

[![اعلیٰ درجے کے پرامپٹس بنانا](../../../translated_images/ur/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

آئیے پچھلے باب سے سیکھی گئی کچھ باتوں کا اعادہ کرتے ہیں:

> پرامپٹ _انجینئرنگ_ وہ عمل ہے جس کے ذریعے مزید مفید ہدایات یا سیاق و سباق فراہم کرکے ہم **ماڈل کی رہنمائی کرتے ہیں تاکہ اس کے جوابات زیادہ متعلقہ ہوں**۔

پرامپٹس لکھنے کے بھی دو مراحل ہیں: متعلقہ سیاق و سباق فراہم کرکے پرامپٹ بنانا، اور _بہتری_ یعنی پرامپٹ کو بتدریج بہتر بنانے کا طریقہ۔

اس مرحلے پر، ہمیں پرامپٹس لکھنے کے طریقے کی کچھ بنیادی سمجھ حاصل ہے، لیکن ہمیں مزید گہرائی میں جانے کی ضرورت ہے۔ اس باب میں، آپ مختلف پرامپٹس آزمانے سے لے کر یہ سمجھنے تک جائیں گے کہ ایک پرامپٹ دوسرے سے بہتر کیوں ہے۔ آپ کچھ بنیادی تکنیکوں کی پیروی کرتے ہوئے پرامپٹس بنانا سیکھیں گے جن کا اطلاق کسی بھی LLM پر کیا جا سکتا ہے۔

## تعارف

اس باب میں، ہم درج ذیل موضوعات کا احاطہ کریں گے:

- اپنی پرامپٹس پر مختلف تکنیکوں کا اطلاق کرکے پرامپٹ انجینئرنگ کے علم میں اضافہ کریں۔
- نتائج میں تنوع پیدا کرنے کے لیے اپنے پرامپٹس ترتیب دیں۔

## سیکھنے کے مقاصد

اس سبق کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

- ایسی پرامپٹ انجینئرنگ تکنیکوں کا اطلاق کریں جو آپ کے پرامپٹس کے نتائج کو بہتر بنائیں۔
- متنوع یا متعین نتائج کے لیے پرامپٹنگ کریں۔

## پرامپٹ انجینئرنگ

پرامپٹ انجینئرنگ ایسے پرامپٹس بنانے کا عمل ہے جو مطلوبہ نتیجہ پیدا کریں۔ پرامپٹ انجینئرنگ صرف متنی پرامپٹ لکھنے سے بڑھ کر ہے۔ پرامپٹ انجینئرنگ کوئی انجینئرنگ کا شعبہ نہیں، بلکہ یہ زیادہ تر تکنیکوں کا ایک مجموعہ ہے جنہیں آپ مطلوبہ نتیجہ حاصل کرنے کے لیے اپنا سکتے ہیں۔

### پرامپٹ کی ایک مثال

آئیے اس سادہ پرامپٹ کو دیکھتے ہیں:

> جغرافیے پر 10 سوالات بنائیں۔

اس پرامپٹ میں، آپ دراصل مختلف پرامپٹ تکنیکوں کا ایک مجموعہ استعمال کر رہے ہیں۔

آئیے اسے کھول کر دیکھتے ہیں۔

- **سیاق و سباق**، آپ بتاتے ہیں کہ یہ "جغرافیے" کے بارے میں ہونا چاہیے۔
- **نتیجے کو محدود کرنا**، آپ چاہتے ہیں کہ 10 سے زیادہ سوالات نہ ہوں۔

### سادہ پرامپٹنگ کی حدود

ممکن ہے آپ کو مطلوبہ نتیجہ ملے، یا نہ ملے۔ آپ کے سوالات تیار ہو جائیں گے، لیکن جغرافیہ ایک وسیع موضوع ہے اور درج ذیل وجوہات کی بنا پر ممکن ہے آپ کو مطلوبہ چیز نہ ملے:

- **وسیع موضوع**، آپ نہیں جانتے کہ یہ ممالک، دارالحکومتوں، دریاؤں وغیرہ کے بارے میں ہوں گے یا نہیں۔
- **فارمیٹ**، اگر آپ چاہتے ہوں کہ سوالات کسی خاص انداز میں فارمیٹ کیے جائیں تو؟

جیسا کہ آپ دیکھ سکتے ہیں، پرامپٹس بناتے وقت بہت سی باتوں پر غور کرنا ہوتا ہے۔

اب تک، ہم نے ایک سادہ پرامپٹ کی مثال دیکھی ہے، لیکن تخلیقی AI لوگوں کی مختلف کرداروں اور صنعتوں میں مدد کرنے کے لیے اس سے کہیں زیادہ صلاحیت رکھتا ہے۔ آئیے اب کچھ بنیادی تکنیکیں دریافت کرتے ہیں۔

### پرامپٹنگ کی تکنیکیں

سب سے پہلے، ہمیں یہ سمجھنے کی ضرورت ہے کہ پرامپٹنگ LLM کی ایک _ابھرتی ہوئی_ خاصیت ہے، یعنی یہ کوئی ایسی خصوصیت نہیں جو ماڈل میں پہلے سے شامل ہو، بلکہ ایسی چیز ہے جسے ہم ماڈل استعمال کرتے ہوئے دریافت کرتے ہیں۔

کچھ بنیادی تکنیکیں ہیں جن کے ذریعے ہم LLM کو پرامپٹ دے سکتے ہیں۔ آئیے انہیں دریافت کرتے ہیں۔

- **زیرو شاٹ پرامپٹنگ**، یہ پرامپٹنگ کی سب سے بنیادی شکل ہے۔ یہ ایک واحد پرامپٹ ہوتا ہے جو LLM سے صرف اس کے تربیتی ڈیٹا کی بنیاد پر جواب طلب کرتا ہے۔
- **فیوشاٹ پرامپٹنگ**، اس قسم کی پرامپٹنگ LLM کو ایک یا زیادہ مثالیں دے کر رہنمائی کرتی ہے جن پر وہ اپنا جواب تیار کرنے کے لیے انحصار کر سکتا ہے۔
- **چین آف تھاٹ**، اس قسم کی پرامپٹنگ LLM کو بتاتی ہے کہ کسی مسئلے کو مراحل میں کیسے تقسیم کرنا ہے۔
- **تیار کردہ علم**، پرامپٹ کے جواب کو بہتر بنانے کے لیے، آپ اپنے پرامپٹ کے ساتھ اضافی طور پر تیار کردہ حقائق یا علم فراہم کر سکتے ہیں۔
- **کم سے زیادہ کی جانب**، چین آف تھاٹ کی طرح، یہ تکنیک کسی مسئلے کو کئی مراحل میں تقسیم کرنے اور پھر ان مراحل کو ترتیب سے انجام دینے کے لیے کہنے سے متعلق ہے۔
- **خود اصلاح**، اس تکنیک میں LLM کے نتیجے پر تنقید کرکے پھر اسے بہتر بنانے کے لیے کہنا شامل ہے۔
- **مائیوٹک پرامپٹنگ**۔ یہاں آپ یہ یقینی بنانا چاہتے ہیں کہ LLM کا جواب درست ہو، اور آپ اس سے جواب کے مختلف حصوں کی وضاحت کرنے کو کہتے ہیں۔ یہ خود اصلاح کی ایک شکل ہے۔

### زیرو شاٹ پرامپٹنگ

پرامپٹنگ کا یہ انداز بہت سادہ ہے، اس میں ایک ہی پرامپٹ ہوتا ہے۔ جب آپ LLMs کے بارے میں سیکھنا شروع کرتے ہیں تو غالباً آپ یہی تکنیک استعمال کرتے ہیں۔ یہ رہی ایک مثال:

- پرامپٹ: "الجبرا کیا ہے؟"
- جواب: "الجبرا ریاضی کی ایک شاخ ہے جو ریاضیاتی علامات اور ان علامات میں ردوبدل کے قواعد کا مطالعہ کرتی ہے۔"

### فیوشاٹ پرامپٹنگ

پرامپٹنگ کا یہ انداز درخواست کے ساتھ چند مثالیں فراہم کرکے ماڈل کی مدد کرتا ہے۔ اس میں ایک واحد پرامپٹ ہوتا ہے جس کے ساتھ کام سے متعلق اضافی ڈیٹا شامل ہوتا ہے۔ یہ رہی ایک مثال:

- پرامپٹ: "شیکسپیئر کے انداز میں نظم لکھیں۔ یہاں شیکسپیئر کے چند سانیٹ کی مثالیں ہیں۔:
  سانیٹ 18: 'کیا تمہارا موازنہ گرمیوں کے دن سے کروں؟ تم اس سے زیادہ حسین اور معتدل ہو...'
  سانیٹ 116: 'مجھے سچے دلوں کے ملاپ میں رکاوٹیں نہ ڈالنے دو۔ محبت محبت نہیں رہتی اگر حالات بدلنے پر وہ بھی بدل جائے...'
  سانیٹ 132: 'مجھے تمہاری آنکھیں عزیز ہیں، اور وہ، جیسے مجھ پر ترس کھاتی ہوں، تمہارے دل کا علم رکھتے ہوئے مجھے بے اعتنائی سے اذیت دیتی ہیں،...'
  اب چاند کے حسن پر ایک سانیٹ لکھیں۔"
- جواب: "آسمان پر چاند نرم روشنی میں چمکے، چاندی سی کرنیں، نزاکت اور حسن بکھیرتی ہوئیں،..."

مثالیں LLM کو مطلوبہ نتیجے کا سیاق و سباق، فارمیٹ یا انداز فراہم کرتی ہیں۔ یہ ماڈل کو مخصوص کام سمجھنے اور زیادہ درست اور متعلقہ جوابات تیار کرنے میں مدد دیتی ہیں۔

### چین آف تھاٹ

چین آف تھاٹ ایک نہایت دلچسپ تکنیک ہے کیونکہ اس میں LLM کو مراحل کی ایک سیریز سے گزارا جاتا ہے۔ خیال یہ ہے کہ LLM کو اس طرح ہدایت دی جائے کہ وہ سمجھ سکے کہ کوئی کام کیسے کرنا ہے۔ چین آف تھاٹ کے ساتھ اور اس کے بغیر درج ذیل مثال پر غور کریں:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM جواب میں 5 بتاتا ہے، جو غلط ہے۔ درست جواب 1 سیب ہے، جیسا کہ حساب سے معلوم ہوتا ہے (5 -3 -2 + 1 = 1)۔

تو ہم LLM کو یہ کام درست طریقے سے کیسے سکھا سکتے ہیں؟

آئیے چین آف تھاٹ آزماتے ہیں۔ چین آف تھاٹ استعمال کرنے کا مطلب ہے:

1. LLM کو اسی طرح کی ایک مثال دیں۔
1. حساب دکھائیں، اور یہ کہ اسے درست طریقے سے کیسے کرنا ہے۔
1. اصل پرامپٹ فراہم کریں۔

یہ اس طرح ہے:

- پرامپٹ: "لیزا کے پاس 7 سیب ہیں، وہ 1 سیب پھینک دیتی ہے، بارٹ کو 4 سیب دیتی ہے اور بارٹ ایک سیب واپس کر دیتا ہے:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ایلس کے پاس 5 سیب ہیں، وہ 3 سیب پھینک دیتی ہے، باب کو 2 سیب دیتی ہے اور باب ایک سیب واپس کر دیتا ہے، تو ایلس کے پاس کتنے سیب ہیں؟"
  جواب: 1

غور کریں کہ ہم ایک اور مثال اور حساب کے ساتھ خاصے طویل پرامپٹس لکھتے ہیں، اور پھر اصل پرامپٹ دیتے ہیں، جس کے نتیجے میں ہمیں درست جواب 1 ملتا ہے۔

جیسا کہ آپ دیکھ سکتے ہیں، چین آف تھاٹ ایک نہایت طاقتور تکنیک ہے۔

### تیار کردہ علم

اکثر جب آپ پرامپٹ بنانا چاہتے ہیں تو آپ یہ کام اپنی کمپنی کے ڈیٹا کا استعمال کرکے کرنا چاہتے ہیں۔ آپ چاہتے ہیں کہ پرامپٹ کا ایک حصہ کمپنی کی جانب سے ہو اور دوسرا حصہ اصل پرامپٹ ہو جس میں آپ کی دلچسپی ہے۔

مثال کے طور پر، اگر آپ انشورنس کے کاروبار میں ہیں تو آپ کا پرامپٹ کچھ اس طرح دکھائی دے سکتا ہے:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

اوپر، آپ دیکھ سکتے ہیں کہ پرامپٹ ایک سانچے کا استعمال کرکے بنایا گیا ہے۔ سانچے میں کئی متغیرات ہیں، جن کی نشاندہی `{{variable}}` سے کی گئی ہے، اور جنہیں کمپنی کے API کی اصل قدروں سے بدل دیا جائے گا۔

یہاں ایک مثال ہے کہ آپ کی کمپنی کے مواد سے متغیرات بدلنے کے بعد پرامپٹ کیسا دکھائی دے سکتا ہے:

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

جیسا کہ آپ دیکھ سکتے ہیں، اس میں لائف انشورنس بھی تجویز کی گئی ہے، حالانکہ ایسا نہیں ہونا چاہیے۔ یہ نتیجہ اس بات کی نشاندہی کرتا ہے کہ ہمیں پرامپٹ کو تبدیل کرکے واضح کرنا ہوگا کہ اس میں کن چیزوں کی اجازت ہے۔ کچھ _آزمائش اور غلطی_ کے بعد، ہم اس پرامپٹ تک پہنچتے ہیں:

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

غور کریں کہ _قسم_ اور _لاگت_ شامل کرنے اور _پابندی لگائیں_ کا کلیدی لفظ استعمال کرنے سے LLM کو یہ سمجھنے میں مدد ملتی ہے کہ ہم کیا چاہتے ہیں۔

اب ہمیں درج ذیل جواب ملتا ہے:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

اس مثال کا مقصد یہ دکھانا تھا کہ اگرچہ ہم _تیار کردہ علم_ جیسی بنیادی تکنیک استعمال کر رہے ہیں، پھر بھی مطلوبہ نتیجہ حاصل کرنے کے لیے اکثر ہمیں پرامپٹ کو بہتر بنانے کی ضرورت ہوتی ہے۔

### کم سے زیادہ کی جانب

کم سے زیادہ کی جانب پرامپٹنگ کا خیال یہ ہے کہ ایک بڑے مسئلے کو ذیلی مسائل میں تقسیم کیا جائے۔ اس طرح، آپ LLM کی رہنمائی کرتے ہیں کہ بڑے مسئلے پر "قابو" کیسے پانا ہے۔ ڈیٹا سائنس اس کی ایک اچھی مثال ہو سکتی ہے، جہاں آپ LLM سے کسی مسئلے کو اس طرح تقسیم کرنے کے لیے کہہ سکتے ہیں:

> پرامپٹ: 5 مراحل میں ڈیٹا سائنس کیسے انجام دیں؟

اور آپ کا AI اسسٹنٹ یہ جواب دیتا ہے:

1. ڈیٹا جمع کریں
1. ڈیٹا صاف کریں
1. ڈیٹا کا تجزیہ کریں
1. ڈیٹا کا چارٹ بنائیں
1. ڈیٹا پیش کریں

### خود اصلاح، نتائج پر تنقید

تخلیقی AI اور LLMs کے ساتھ، آپ نتیجے پر بھروسا نہیں کر سکتے۔ آپ کو اس کی تصدیق کرنی ہوگی۔ آخرکار، LLM آپ کو وہی بتاتا ہے جو اگلا سب سے زیادہ ممکنہ جواب ہو سکتا ہے، نہ کہ وہ جو درست ہو۔ اس لیے اچھا خیال یہ ہے کہ LLM سے خود پر تنقید کرنے کو کہیں، جس سے ہمیں خود اصلاح کی تکنیک تک رسائی ملتی ہے۔

یہ اس طرح کام کرتی ہے کہ آپ درج ذیل مراحل پر عمل کرتے ہیں:

1. LLM سے مسئلہ حل کرنے کے لیے ابتدائی پرامپٹ
1. LLM جواب دیتا ہے
1. آپ جواب پر تنقید کرتے ہیں اور AI سے اسے بہتر بنانے کو کہتے ہیں
1. LLM دوبارہ جواب دیتا ہے، اس بار تنقید کو مدنظر رکھتے ہوئے اور اپنے تجویز کردہ حل پیش کرتے ہوئے

آپ اس عمل کو جتنی بار چاہیں دہرا سکتے ہیں۔

اس تکنیک کے استعمال کی ایک مثال یہ ہے:

> پرامپٹ: "products اور customers روٹس کے ساتھ ایک Python Web API بنائیں"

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

جیسا کہ آپ دیکھ سکتے ہیں، اوپر دیا گیا AI کا جواب پہلے تجویز کردہ کوڈ کو بہتر بناتا ہے، جس کی وجہ پہلے جواب پر تنقید کرنا ہے۔

### مائیوٹک پرامپٹنگ

مائیوٹک پرامپٹنگ خود اصلاح سے ملتی جلتی ایک تکنیک ہے، لیکن اس میں LLM سے اپنی وضاحت کرنے کو کہا جاتا ہے۔ اس کا مقصد LLM کے نتیجے میں تضادات کم کرنا ہے تاکہ یہ یقینی بنایا جا سکے کہ وہ درست جواب تک پہنچے۔ اس پر عمل کرنے کا طریقۂ کار یہ ہے:

1. LLM سے کسی سوال کا جواب دینے کو کہیں
1. جواب کے ہر حصے کے لیے، LLM سے کہیں کہ وہ اس کی مزید تفصیل سے وضاحت کرے۔
1. اگر تضادات ہوں تو ان حصوں کو مسترد کریں جو متضاد ہیں۔

مرحلہ 2 اور 3 کو اس وقت تک دہرائیں جب تک آپ تمام حصوں کا جائزہ نہ لے لیں اور جواب سے مطمئن نہ ہو جائیں۔

پرامپٹ کی ایک مثال یہ ہے:

> پرامپٹ: میں وبا کو کم کرنے کے لیے 5 مراحل میں بحرانی منصوبہ کیسے بنا سکتا ہوں؟
> LLM کا جواب:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

اس نے 5 مراحل کی نشاندہی کی ہے، لیکن کیا ہم معلوم کر سکتے ہیں کہ یہ درست ہے؟ آئیے LLM سے ہر مرحلے کی وضاحت کرنے کو کہتے ہیں:

> پرامپٹ: پہلے مرحلے کی مزید تفصیل سے وضاحت کریں، وبا کے ساتھ کون سے خطرات وابستہ ہیں؟

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

اس مرحلے پر، ہم یہ یقینی بنانا چاہتے ہیں کہ LLM درست ہے، اس لیے ہم اس سے پہلے خطرے کی مزید تفصیل سے وضاحت کرنے کو کہتے ہیں اور امید کرتے ہیں کہ یہ اوپر دیے گئے جواب سے مطابقت رکھے گا:

> پرامپٹ: کسی وبا میں سب سے بڑا خطرہ کون سا ہے اور کیوں؟

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> وبا کے دو سب سے بڑے خطرات کیا ہیں؟

```text
The two biggest risks are loss of life and loss of business.
```

اس مرحلے پر، LLM کے جوابات مطابقت رکھتے ہیں اور وہ "زندگی" اور "کاروبار" کو دو سب سے بڑے خطرات بتاتا ہے۔ اب ہم اگلے مرحلے پر جا سکتے ہیں اور کافی حد تک پُراعتماد ہو سکتے ہیں۔ تاہم، ہمیں LLM پر اندھا دھند بھروسا نہیں کرنا چاہیے، ہمیں ہمیشہ نتیجے کی تصدیق کرنی چاہیے۔

## اپنے نتائج میں تنوع پیدا کریں

LLMs فطری طور پر غیر قطعی ہوتے ہیں، یعنی جب بھی آپ ایک ہی پرامپٹ چلاتے ہیں تو آپ کو مختلف نتائج ملیں گے۔ مثال کے طور پر، یہ پرامپٹ آزمائیں:

> "Python Web API کے لیے کوڈ بنائیں"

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

اسی پرامپٹ کو دوبارہ چلانے سے قدرے مختلف جواب تیار ہوتا ہے:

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

یہ اس بات پر منحصر ہے کہ آپ کیا کرنے کی کوشش کر رہے ہیں۔ اگر آپ کوئی مخصوص جواب چاہتے ہیں تو یہ ایک مسئلہ ہے۔ اگر آپ "جغرافیے پر کوئی بھی 3 سوالات بنائیں" جیسے متنوع نتیجے سے مطمئن ہیں، تو یہ کوئی مسئلہ نہیں۔

### نتائج میں تنوع کے لیے ٹمپریچر کا استعمال

اچھا، تو ہم نے فیصلہ کیا ہے کہ نتیجے کو زیادہ قابلِ پیش گوئی، یعنی زیادہ متعین بنانا چاہتے ہیں۔ ہم یہ کیسے کریں؟

ٹمپریچر کی قدر 0 اور 1 کے درمیان ہوتی ہے، جہاں 0 سب سے زیادہ متعین اور 1 سب سے زیادہ متنوع ہوتا ہے۔ پہلے سے طے شدہ قدر 0.7 ہے۔ آئیے دیکھتے ہیں کہ ٹمپریچر 0.1 پر سیٹ کرکے ایک ہی پرامپٹ دو بار چلانے سے کیا ہوتا ہے:

> "Python Web API کے لیے کوڈ بنائیں"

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

ان دونوں نتائج میں صرف معمولی سا فرق ہے۔ اب اس کے برعکس کرتے ہیں، اس بار ٹمپریچر کو 0.9 پر سیٹ کرتے ہیں:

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

اور ٹمپریچر کی قدر 0.9 رکھ کر دوسری کوشش:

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

جیسا کہ آپ دیکھ سکتے ہیں، نتائج میں اس سے زیادہ تنوع ممکن نہیں ہو سکتا۔

> نوٹ کریں کہ نتائج میں تنوع لانے کے لیے آپ مزید پیرامیٹرز تبدیل کر سکتے ہیں، جیسے top-k، top-p، repetition penalty، length penalty اور diversity penalty، لیکن یہ اس نصاب کے دائرۂ کار سے باہر ہیں۔

## اچھے طریقے

بہت سے ایسے طریقے ہیں جنہیں آپ اپنی مطلوبہ چیز حاصل کرنے کی کوشش کے لیے اپنا سکتے ہیں۔ جیسے جیسے آپ پرامپٹنگ کا زیادہ سے زیادہ استعمال کریں گے، آپ کو اپنا انداز مل جائے گا۔

ہم نے جن تکنیکوں کا احاطہ کیا ہے، ان کے علاوہ LLM کو پرامپٹ دیتے وقت کچھ اچھی باتوں پر غور کرنا چاہیے۔

غور کرنے کے لیے کچھ اچھی باتیں یہ ہیں:

- **سیاق و سباق واضح کریں**۔ سیاق و سباق اہم ہے؛ آپ جتنا زیادہ واضح کر سکیں، مثلاً شعبہ، موضوع وغیرہ، اتنا ہی بہتر ہے۔
- آؤٹ پٹ کو محدود کریں۔ اگر آپ کو اشیا کی کوئی مخصوص تعداد یا کوئی مخصوص طوالت چاہیے، تو اسے واضح کریں۔
- **کیا اور کیسے، دونوں واضح کریں**۔ یاد رکھیں کہ آپ کیا چاہتے ہیں اور کس طرح چاہتے ہیں، دونوں کا ذکر کریں۔ مثال کے طور پر: "مصنوعات اور صارفین کے روٹس کے ساتھ Python Web API بنائیں، اور اسے 3 فائلوں میں تقسیم کریں"۔
- **ٹیمپلیٹس استعمال کریں**۔ اکثر آپ اپنی کمپنی کے ڈیٹا سے اپنے پرامپٹس کو مزید بہتر بنانا چاہیں گے۔ اس کے لیے ٹیمپلیٹس استعمال کریں۔ ٹیمپلیٹس میں ایسے متغیرات ہو سکتے ہیں جنہیں آپ اصل ڈیٹا سے بدل سکتے ہیں۔
- **درست املا لکھیں**۔ LLMs آپ کو درست جواب دے سکتے ہیں، لیکن اگر آپ درست املا لکھیں گے تو آپ کو بہتر جواب ملے گا۔

## اسائنمنٹ

ریپوزٹری کی جڑ سے، Flask اسائنمنٹ اور حوالہ جاتی حل کے لیے انحصارات انسٹال کریں۔

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

ریپوزٹری کی جڑ سے اسٹارٹر چلائیں۔

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

ذیل میں Python میں کوڈ دیا گیا ہے جو دکھاتا ہے کہ Flask استعمال کرکے ایک سادہ API کیسے بنائی جائے:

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

GitHub Copilot یا ChatGPT جیسے AI اسسٹنٹ کا استعمال کریں اور کوڈ کو بہتر بنانے کے لیے "self-refine" تکنیک اپنائیں۔

## حل

براہِ کرم کوڈ میں مناسب پرامپٹس شامل کرکے اسائنمنٹ حل کرنے کی کوشش کریں۔

> [!TIP]
> ایسا پرامپٹ لکھیں جس میں اسے بہتری لانے کو کہا جائے؛ بہتریوں کی تعداد محدود رکھنا اچھا خیال ہے۔ آپ اسے کسی خاص پہلو، مثلاً آرکیٹیکچر، کارکردگی، سیکیورٹی وغیرہ، کے لحاظ سے بہتر بنانے کے لیے بھی کہہ سکتے ہیں۔

[حل](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

اسٹارٹر سرور روکنے کے بعد، اسی Python ماحول کا استعمال کرتے ہوئے حل چلائیں۔

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## معلومات کی جانچ

میں چین آف تھاٹ پرامپٹنگ کیوں استعمال کروں گا؟ مجھے 1 درست جواب اور 2 غلط جواب دکھائیں۔

1. LLM کو یہ سکھانے کے لیے کہ مسئلہ کیسے حل کیا جائے۔
1. B، LLM کو کوڈ میں غلطیاں تلاش کرنا سکھانے کے لیے۔
1. C، LLM کو مختلف حل پیش کرنے کی ہدایت دینے کے لیے۔

A: 1، کیونکہ چین آف تھاٹ میں LLM کو مسئلہ حل کرنے کا طریقہ بتانے کے لیے اسے مراحل کا ایک سلسلہ، اور ملتے جلتے مسائل اور ان کے حل دکھائے جاتے ہیں۔

## 🚀 چیلنج

آپ نے ابھی اسائنمنٹ میں self-refine تکنیک استعمال کی ہے۔ اپنے بنائے ہوئے کسی بھی پروگرام کو لیں اور غور کریں کہ آپ اس میں کون سی بہتریاں لانا چاہیں گے۔ اب تجویز کردہ تبدیلیاں لاگو کرنے کے لیے self-refine تکنیک استعمال کریں۔ آپ کے خیال میں نتیجہ بہتر تھا یا بدتر؟

## بہت خوب! اپنا سیکھنا جاری رکھیں

یہ سبق مکمل کرنے کے بعد، جنریٹو AI کے بارے میں اپنا علم مزید بڑھانے کے لیے ہمارا [جنریٹو AI سیکھنے کا مجموعہ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) دیکھیں!

سبق 6 پر جائیں، جہاں ہم [ٹیکسٹ تیار کرنے والی ایپس بنا کر](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) پرامپٹ انجینئرنگ کے اپنے علم کو استعمال کریں گے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->