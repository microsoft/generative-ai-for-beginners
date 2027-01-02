# उन्नत प्रॉम्प्ट बनाना

[![उन्नत प्रॉम्प्ट बनाना](../../../translated_images/hi/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

आइए पिछले अध्याय की कुछ सीखों को दोहराएँ:

> प्रॉम्प्ट _इंजीनियरिंग_ वह प्रक्रिया है जिसके द्वारा हम **मॉडल को अधिक प्रासंगिक जवाबों की ओर निर्देशित करते हैं** अधिक उपयोगी निर्देश या संदर्भ देकर।

प्रॉम्प्ट लिखने के भी दो चरण होते हैं: प्रासंगिक संदर्भ देकर प्रॉम्प्ट बनाना, और _अनुकूलन_, प्रॉम्प्ट को धीरे-धीरे बेहतर बनाने का तरीका।

अब तक हमें प्रॉम्प्ट लिखने की कुछ बुनियादी समझ हो गई है, लेकिन हमें इसे और गहराई से समझना होगा। इस अध्याय में, आप अलग-अलग प्रॉम्प्ट आज़माने से आगे बढ़कर यह समझेंगे कि एक प्रॉम्प्ट दूसरे से बेहतर क्यों होता है। आप कुछ बुनियादी तकनीकों का पालन करते हुए प्रॉम्प्ट बनाना सीखेंगे, जिन्हें किसी भी LLM पर लागू किया जा सकता है।

## परिचय

इस अध्याय में, हम इन विषयों को कवर करेंगे:

- अपने प्रॉम्प्ट में अलग-अलग तकनीकें लागू करके प्रॉम्प्ट इंजीनियरिंग के बारे में अपना ज्ञान बढ़ाएँ।
- आउटपुट में विविधता लाने के लिए अपने प्रॉम्प्ट कॉन्फ़िगर करना।

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप यह कर सकेंगे:

- ऐसी प्रॉम्प्ट इंजीनियरिंग तकनीकें लागू करना जो आपके प्रॉम्प्ट के परिणाम को बेहतर बनाती हैं।
- ऐसे प्रॉम्प्ट देना जिनके परिणाम विविध हों या नियतात्मक हों।

## प्रॉम्प्ट इंजीनियरिंग

प्रॉम्प्ट इंजीनियरिंग ऐसे प्रॉम्प्ट बनाने की प्रक्रिया है जो इच्छित परिणाम देते हैं। प्रॉम्प्ट इंजीनियरिंग में केवल टेक्स्ट प्रॉम्प्ट लिखना ही शामिल नहीं है। प्रॉम्प्ट इंजीनियरिंग कोई इंजीनियरिंग विधा नहीं है, बल्कि यह उन तकनीकों का एक समूह है जिन्हें इच्छित परिणाम पाने के लिए लागू किया जा सकता है।

### प्रॉम्प्ट का एक उदाहरण

आइए इस तरह के एक बुनियादी प्रॉम्प्ट को देखें:

> भूगोल पर 10 प्रश्न बनाएँ।

इस प्रॉम्प्ट में, आप वास्तव में अलग-अलग प्रॉम्प्ट तकनीकों का उपयोग कर रहे हैं।

आइए इसे विस्तार से समझें।

- **संदर्भ**, आप बताते हैं कि विषय "भूगोल" होना चाहिए।
- **आउटपुट को सीमित करना**, आप अधिकतम 10 प्रश्न चाहते हैं।

### साधारण प्रॉम्प्टिंग की सीमाएँ

हो सकता है कि आपको इच्छित परिणाम मिले या न मिले। आपके लिए प्रश्न बनाए जाएँगे, लेकिन भूगोल एक बड़ा विषय है और हो सकता है कि आपको निम्नलिखित कारणों से मनचाहा परिणाम न मिले:

- **विस्तृत विषय**, आपको पता नहीं कि प्रश्न देशों, राजधानियों, नदियों आदि के बारे में होंगे।
- **फ़ॉर्मैट**, क्या होगा अगर आप प्रश्नों को किसी खास फ़ॉर्मैट में चाहते हों?

जैसा कि आप देख सकते हैं, प्रॉम्प्ट बनाते समय कई बातों पर विचार करना होता है।

अब तक हमने एक साधारण प्रॉम्प्ट का उदाहरण देखा है, लेकिन जनरेटिव AI लोगों को कई तरह की भूमिकाओं और उद्योगों में मदद करने के लिए इससे कहीं अधिक सक्षम है। आइए आगे कुछ बुनियादी तकनीकों को देखें।

### प्रॉम्प्टिंग की तकनीकें

सबसे पहले, हमें यह समझना होगा कि प्रॉम्प्टिंग एक _उद्भवशील_ LLM का गुण है। इसका मतलब है कि यह मॉडल में पहले से निर्मित कोई सुविधा नहीं है, बल्कि ऐसी चीज़ है जिसे हम मॉडल का उपयोग करते समय खोजते हैं।

LLM को प्रॉम्प्ट देने के लिए हम कुछ बुनियादी तकनीकों का उपयोग कर सकते हैं। आइए उन्हें देखें।

- **ज़ीरो-शॉट प्रॉम्प्टिंग**, यह प्रॉम्प्टिंग का सबसे बुनियादी रूप है। इसमें एक ही प्रॉम्प्ट के ज़रिए LLM से केवल उसके प्रशिक्षण डेटा के आधार पर जवाब माँगा जाता है।
- **फ़्यू-शॉट प्रॉम्प्टिंग**, इस प्रकार की प्रॉम्प्टिंग में, जवाब बनाने के लिए LLM को एक या अधिक ऐसे उदाहरण दिए जाते हैं जिनका वह सहारा ले सकता है।
- **चेन-ऑफ़-थॉट**, इस प्रकार की प्रॉम्प्टिंग LLM को बताती है कि किसी समस्या को चरणों में कैसे बाँटना है।
- **ज्ञान निर्माण**, किसी प्रॉम्प्ट के जवाब को बेहतर बनाने के लिए, आप प्रॉम्प्ट के साथ अतिरिक्त रूप से निर्मित तथ्य या ज्ञान दे सकते हैं।
- **सरल से जटिल की ओर**, चेन-ऑफ़-थॉट की तरह, इस तकनीक में समस्या को कई चरणों में बाँटा जाता है और फिर उन चरणों को क्रम से पूरा करने के लिए कहा जाता है।
- **स्वयं परिष्करण**, इस तकनीक में LLM के आउटपुट की समीक्षा करना और फिर उसे बेहतर बनाने के लिए कहना शामिल है।
- **मैएयूटिक प्रॉम्प्टिंग**. यहाँ आपका उद्देश्य यह सुनिश्चित करना है कि LLM का जवाब सही हो, और आप उससे जवाब के विभिन्न हिस्सों को समझाने के लिए कहते हैं। यह स्वयं परिष्करण का एक रूप है।

### ज़ीरो-शॉट प्रॉम्प्टिंग

प्रॉम्प्टिंग की यह शैली बहुत सरल है और इसमें केवल एक प्रॉम्प्ट होता है। LLM के बारे में सीखना शुरू करते समय संभवतः आप इसी तकनीक का उपयोग कर रहे हैं। यहाँ एक उदाहरण है:

- प्रॉम्प्ट: "बीजगणित क्या है?"
- जवाब: "बीजगणित गणित की एक शाखा है जो गणितीय प्रतीकों और इन प्रतीकों के साथ काम करने के नियमों का अध्ययन करती है।"

### फ़्यू-शॉट प्रॉम्प्टिंग

प्रॉम्प्टिंग की यह शैली अनुरोध के साथ कुछ उदाहरण देकर मॉडल की मदद करती है। इसमें एक ही प्रॉम्प्ट के साथ कार्य-विशिष्ट अतिरिक्त डेटा शामिल होता है। यहाँ एक उदाहरण है:

- प्रॉम्प्ट: "शेक्सपियर की शैली में एक कविता लिखें। यहाँ शेक्सपियर के कुछ सॉनेट के उदाहरण हैं:
  सॉनेट 18: 'क्या तुम्हारी तुलना गर्मी के किसी दिन से करूँ? तुम उससे अधिक सुंदर और अधिक सौम्य हो...'
  सॉनेट 116: 'मुझे सच्चे मनों के मिलन में बाधाएँ डालने न दो। प्रेम प्रेम नहीं, जो बदलाव आने पर बदल जाए...'
  सॉनेट 132: 'तुम्हारी आँखों से मुझे प्रेम है, और वे, मुझ पर दया करते हुए, तुम्हारे हृदय को तिरस्कार से मुझे पीड़ा देते हुए जानती हैं,...'
  अब चाँद की सुंदरता पर एक सॉनेट लिखें।"
- जवाब: "आकाश में चाँद धीरे से चमकता है, चाँदी-सी रोशनी में अपनी कोमल छटा बिखेरता है,..."

उदाहरण LLM को इच्छित आउटपुट का संदर्भ, फ़ॉर्मैट या शैली देते हैं। वे मॉडल को विशिष्ट कार्य समझने और अधिक सटीक तथा प्रासंगिक जवाब बनाने में मदद करते हैं।

### चेन-ऑफ़-थॉट

चेन-ऑफ़-थॉट एक बहुत दिलचस्प तकनीक है, क्योंकि इसमें LLM को कई चरणों से गुज़ारा जाता है। इसका उद्देश्य LLM को इस तरह निर्देश देना है कि वह समझ सके कि कोई काम कैसे करना है। चेन-ऑफ़-थॉट के साथ और उसके बिना, नीचे दिए गए उदाहरण पर विचार करें:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM का जवाब 5 है, जो गलत है। गणना के अनुसार सही जवाब 1 सेब है (5 -3 -2 + 1 = 1).

तो हम LLM को यह सही तरीके से करना कैसे सिखा सकते हैं?

आइए चेन-ऑफ़-थॉट आज़माएँ। चेन-ऑफ़-थॉट लागू करने का मतलब है:

1. LLM को एक मिलता-जुलता उदाहरण दें।
1. गणना दिखाएँ और बताएँ कि उसे सही तरीके से कैसे करना है।
1. मूल प्रॉम्प्ट दें।

यहाँ तरीका है:

- प्रॉम्प्ट: "लिसा के पास 7 सेब हैं, वह 1 सेब फेंक देती है, बार्ट को 4 सेब देती है और बार्ट उसे एक वापस देता है:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ऐलिस के पास 5 सेब हैं, वह 3 सेब फेंक देती है, बॉब को 2 देती है और बॉब उसे एक वापस देता है। ऐलिस के पास कितने सेब हैं?"
  जवाब: 1

ध्यान दें कि हम एक अन्य उदाहरण और गणना के साथ काफ़ी लंबा प्रॉम्प्ट लिखते हैं, फिर मूल प्रॉम्प्ट देते हैं और सही जवाब 1 तक पहुँचते हैं।

जैसा कि आप देख सकते हैं, चेन-ऑफ़-थॉट एक बहुत शक्तिशाली तकनीक है।

### ज्ञान निर्माण

अक्सर जब आप कोई प्रॉम्प्ट बनाना चाहते हैं, तो आप उसे अपनी कंपनी के डेटा का उपयोग करके बनाना चाहते हैं। आप चाहते हैं कि प्रॉम्प्ट का एक हिस्सा कंपनी से आए और दूसरा हिस्सा वह वास्तविक प्रॉम्प्ट हो जिसमें आपकी रुचि है।

उदाहरण के लिए, अगर आप बीमा व्यवसाय में हैं, तो आपका प्रॉम्प्ट कुछ ऐसा दिख सकता है:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

ऊपर, आप देख सकते हैं कि प्रॉम्प्ट एक टेम्पलेट का उपयोग करके बनाया गया है। टेम्पलेट में कई वैरिएबल हैं, जिन्हें `{{variable}}`से दर्शाया गया है। इन्हें कंपनी API से मिले वास्तविक मानों से बदला जाएगा।

यहाँ एक उदाहरण है कि कंपनी की सामग्री से वैरिएबल बदलने के बाद प्रॉम्प्ट कैसा दिख सकता है:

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

इस प्रॉम्प्ट को LLM में चलाने पर ऐसा जवाब मिलेगा:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

जैसा कि आप देख सकते हैं, यह जीवन बीमा का सुझाव भी देता है, जबकि ऐसा नहीं करना चाहिए। यह नतीजा बताता है कि हमें प्रॉम्प्ट को बदलकर और स्पष्ट करना होगा कि वह किन चीज़ों की अनुमति दे सकता है। कुछ _आजमाइश और गलती_, के बाद हमें यह प्रॉम्प्ट मिलता है:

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

ध्यान दें कि _प्रकार_ और _लागत_ जोड़ने के साथ-साथ कीवर्ड _प्रतिबंधित करें_ का उपयोग करने से LLM को यह समझने में मदद मिलती है कि हम क्या चाहते हैं।

अब हमें यह जवाब मिलता है:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

इस उदाहरण का उद्देश्य यह दिखाना था कि भले ही हम _निर्मित ज्ञान_, जैसी बुनियादी तकनीक का उपयोग कर रहे हों, फिर भी इच्छित परिणाम पाने के लिए अधिकांश मामलों में हमें प्रॉम्प्ट को अनुकूलित करना पड़ता है।

### सरल से जटिल की ओर

सरल से जटिल की ओर प्रॉम्प्टिंग का उद्देश्य किसी बड़ी समस्या को छोटी समस्याओं में बाँटना है। इस तरह, आप LLM को बड़ी समस्या पर "विजय पाने" का तरीका बताने में मदद करते हैं। डेटा साइंस इसका एक अच्छा उदाहरण है, जहाँ आप LLM से किसी समस्या को इस तरह बाँटने के लिए कह सकते हैं:

> प्रॉम्प्ट: 5 चरणों में डेटा साइंस कैसे करें?

आपका AI सहायक इस तरह जवाब देता है:

1. डेटा इकट्ठा करें
1. डेटा साफ़ करें
1. डेटा का विश्लेषण करें
1. डेटा का प्लॉट बनाएँ
1. डेटा प्रस्तुत करें

### स्वयं परिष्करण: परिणामों की समीक्षा करें

जनरेटिव AI और LLM के आउटपुट पर भरोसा नहीं किया जा सकता। आपको उसे सत्यापित करना होगा। आखिरकार, LLM आपको यह बताता है कि अगली सबसे संभावित बात क्या कही जा सकती है, न कि क्या सही है। इसलिए, LLM से अपने जवाब की समीक्षा करने के लिए कहना अच्छा विचार है, और इसी से स्वयं परिष्करण तकनीक आती है।

यह इस तरह काम करता है कि आप इन चरणों का पालन करते हैं:

1. LLM से समस्या हल करने के लिए शुरुआती प्रॉम्प्ट पूछें
1. LLM जवाब देता है
1. आप जवाब की समीक्षा करते हैं और AI से उसे बेहतर बनाने के लिए कहते हैं
1. LLM फिर से जवाब देता है, इस बार समीक्षा पर विचार करके और अपने सुझाए गए समाधान बताकर

आप इस प्रक्रिया को जितनी बार चाहें दोहरा सकते हैं।

इस तकनीक का उपयोग करने वाला एक उदाहरण यहाँ है:

> प्रॉम्प्ट: "products और customers रूट वाली Python Web API बनाएँ"

AI का जवाब:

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

> प्रॉम्प्ट: ऊपर दिए गए कोड में 3 सुधार सुझाएँ

AI का जवाब:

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

जैसा कि आप देख सकते हैं, AI का उपरोक्त जवाब पहले जवाब की समीक्षा करने के कारण पहले सुझाए गए कोड को बेहतर बनाता है।

### मैएयूटिक प्रॉम्प्टिंग

मैएयूटिक प्रॉम्प्टिंग स्वयं परिष्करण जैसी तकनीक है, लेकिन इसमें LLM से अपने जवाब की व्याख्या करने के लिए कहना अधिक महत्वपूर्ण है। इसका उद्देश्य LLM के आउटपुट में विसंगतियाँ कम करना है, ताकि यह सुनिश्चित हो सके कि वह सही जवाब तक पहुँचे। अपनाई जाने वाली प्रक्रिया यह है:

1. LLM से किसी प्रश्न का जवाब देने के लिए कहें
1. जवाब के हर हिस्से के लिए, LLM से उसकी अधिक गहराई से व्याख्या करने के लिए कहें।
1. अगर कोई विसंगति हो, तो उस हिस्से को हटा दें जिसमें विसंगति है।

चरण 2 और 3 तब तक दोहराएँ, जब तक आप सभी हिस्सों की जाँच न कर लें और जवाब से संतुष्ट न हों।

यहाँ एक उदाहरण प्रॉम्प्ट है:

> प्रॉम्प्ट: महामारी को रोकने के लिए 5 चरणों में संकट योजना कैसे बना सकता हूँ?
> LLM का जवाब:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

इसने 5 चरण बताए हैं, लेकिन क्या हम पता लगा सकते हैं कि यह सही है? आइए LLM से हर चरण समझाने के लिए कहें:

> प्रॉम्प्ट: पहले चरण को अधिक विस्तार से समझाएँ। महामारी में जोखिम क्या-क्या हैं?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

इस बिंदु पर, हम यह सुनिश्चित करना चाहते हैं कि LLM सही है। इसलिए हम उससे पहले जोखिम को अधिक विस्तार से समझाने के लिए कहते हैं और आशा करते हैं कि उसका जवाब ऊपर दिए जवाब से मेल खाएगा:

> प्रॉम्प्ट: महामारी में सबसे बड़ा जोखिम कौन-सा है और क्यों?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> महामारी में दो सबसे बड़े जोखिम कौन-से हैं?

```text
The two biggest risks are loss of life and loss of business.
```

इस बिंदु पर, LLM के जवाब में कोई विसंगति नहीं है और वह "जीवन" तथा "व्यवसाय" को दो सबसे बड़े जोखिम बताता है। अब हम अगले चरण पर आगे बढ़ सकते हैं और काफी आश्वस्त हो सकते हैं। हालाँकि, हमें LLM पर आँख मूँदकर भरोसा नहीं करना चाहिए; हमें हमेशा आउटपुट सत्यापित करना चाहिए।

## अपने आउटपुट में विविधता लाएँ

LLM स्वभाव से अनियतात्मक होते हैं, यानी हर बार एक ही प्रॉम्प्ट चलाने पर आपको अलग-अलग परिणाम मिलेंगे। उदाहरण के लिए, यह प्रॉम्प्ट आज़माएँ:

> "Python Web API के लिए कोड बनाएँ"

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

उसी प्रॉम्प्ट को फिर से चलाने पर थोड़ा अलग जवाब मिलता है:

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

> तो क्या आउटपुट में विविधता होना समस्या है?

यह इस बात पर निर्भर करता है कि आप क्या करना चाहते हैं। अगर आपको कोई विशिष्ट जवाब चाहिए, तो यह समस्या है। अगर आप "भूगोल पर कोई भी 3 प्रश्न बनाएँ" जैसे विविध आउटपुट से सहमत हैं, तो यह समस्या नहीं है।

### आउटपुट में विविधता लाने के लिए तापमान का उपयोग

ठीक है, हमने तय किया है कि हम आउटपुट को अधिक पूर्वानुमेय, यानी अधिक नियतात्मक बनाना चाहते हैं। हम यह कैसे करें?

तापमान 0 और 1 के बीच का मान है, जहाँ 0 सबसे अधिक नियतात्मक और 1 सबसे अधिक विविध होता है। डिफ़ॉल्ट मान 0.7 है। आइए देखें कि तापमान 0.1 पर सेट करके एक ही प्रॉम्प्ट को दो बार चलाने पर क्या होता है:

> "Python Web API के लिए कोड बनाएँ"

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

प्रॉम्प्ट को फिर से चलाने पर हमें यह परिणाम मिलता है:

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

इन दोनों आउटपुट में केवल थोड़ा-सा अंतर है। इस बार इसका उलटा करते हैं और तापमान 0.9 पर सेट करते हैं:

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

और तापमान का मान 0.9 रखते हुए दूसरा प्रयास:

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

जैसा कि आप देख सकते हैं, परिणामों में इससे अधिक विविधता हो ही नहीं सकती।

> ध्यान दें कि आउटपुट में विविधता लाने के लिए आप और भी पैरामीटर बदल सकते हैं, जैसे top-k, top-p, repetition penalty, length penalty और diversity penalty, लेकिन ये इस पाठ्यक्रम के दायरे से बाहर हैं।

## अच्छी कार्यप्रणालियाँ

ऐसी कई प्रक्रियाएँ हैं जिन्हें आप अपनी मनचाही चीज़ पाने की कोशिश में अपना सकते हैं। जैसे-जैसे आप प्रॉम्प्टिंग का अधिक उपयोग करेंगे, आपको अपनी शैली मिल जाएगी।

हमने जिन तकनीकों पर चर्चा की है, उनके अलावा LLM को प्रॉम्प्ट देते समय कुछ अच्छी प्रथाओं पर भी विचार करना चाहिए।

विचार करने योग्य कुछ अच्छी प्रथाएँ यहाँ दी गई हैं:

- **संदर्भ स्पष्ट करें**. संदर्भ मायने रखता है। आप क्षेत्र, विषय आदि के बारे में जितना अधिक बता सकेंगे, उतना ही बेहतर होगा।
- आउटपुट सीमित रखें। अगर आपको आइटम की कोई निश्चित संख्या या कोई निश्चित लंबाई चाहिए, तो उसे स्पष्ट रूप से बताएँ।
- **क्या और कैसे—दोनों स्पष्ट करें**. याद रखें कि आप क्या चाहते हैं और किस तरह चाहते हैं—दोनों का उल्लेख करें। उदाहरण के लिए, "products और customers रूट वाला Python Web API बनाएँ और उसे 3 फ़ाइलों में बाँटें।"
- **टेम्पलेट का उपयोग करें**. अक्सर, आप अपनी कंपनी के डेटा से प्रॉम्प्ट को बेहतर बनाना चाहेंगे। ऐसा करने के लिए टेम्पलेट का उपयोग करें। टेम्पलेट में ऐसे चर हो सकते हैं जिन्हें आप वास्तविक डेटा से बदलते हैं।
- **वर्तनी सही रखें**. LLM आपको सही जवाब दे सकते हैं, लेकिन अगर आप वर्तनी सही रखेंगे, तो आपको बेहतर जवाब मिलेगा।

## असाइनमेंट

रिपॉज़िटरी के रूट से Flask असाइनमेंट और संदर्भ समाधान के लिए निर्भरताएँ इंस्टॉल करें।

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

रिपॉज़िटरी के रूट से स्टार्टर चलाएँ।

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

यहाँ Python में Flask का उपयोग करके एक सरल API बनाने का कोड दिया गया है:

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

कोड को बेहतर बनाने के लिए "self-refine" तकनीक लागू करते हुए GitHub Copilot या ChatGPT जैसे AI सहायक का उपयोग करें।

## समाधान

कृपया कोड में उपयुक्त प्रॉम्प्ट जोड़कर असाइनमेंट हल करने की कोशिश करें।

> [!TIP]
> इसे बेहतर बनाने के लिए एक प्रॉम्प्ट लिखें। सुधारों की संख्या सीमित रखना अच्छा विचार है। आप इसे किसी खास तरीके से बेहतर बनाने के लिए भी कह सकते हैं, उदाहरण के लिए आर्किटेक्चर, परफ़ॉर्मेंस, सुरक्षा आदि के लिहाज़ से।

[समाधान](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

स्टार्टर सर्वर बंद करने के बाद, उसी Python परिवेश का उपयोग करके समाधान चलाएँ।

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ज्ञान-जाँच

मैं चेन-ऑफ़-थॉट प्रॉम्प्टिंग का उपयोग क्यों करूँगा? मुझे 1 सही जवाब और 2 गलत जवाब दिखाएँ।

1. LLM को यह सिखाने के लिए कि किसी समस्या को कैसे हल किया जाए।
1. B, LLM को कोड में त्रुटियाँ ढूँढ़ना सिखाने के लिए।
1. C, LLM को अलग-अलग समाधान सुझाने का निर्देश देने के लिए।

A: 1, क्योंकि चेन-ऑफ़-थॉट का उद्देश्य चरणों की एक शृंखला, और मिलती-जुलती समस्याओं तथा उनके समाधानों के उदाहरण देकर LLM को यह दिखाना है कि किसी समस्या को कैसे हल किया जाए।

## 🚀 चुनौती

असाइनमेंट में आपने अभी self-refine तकनीक का उपयोग किया। आपके बनाए किसी भी प्रोग्राम को लें और सोचें कि उसमें आप कौन-से सुधार करना चाहेंगे। अब प्रस्तावित बदलाव लागू करने के लिए self-refine तकनीक का उपयोग करें। आपको नतीजा कैसा लगा—बेहतर या बदतर?

## बहुत बढ़िया काम! अपनी सीख जारी रखें

इस पाठ को पूरा करने के बाद, आगे बढ़ने के लिए हमारा [जनरेटिव AI लर्निंग संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें और जनरेटिव AI के बारे में अपना ज्ञान बढ़ाते रहें!

पाठ 6 पर जाएँ, जहाँ हम प्रॉम्प्ट इंजीनियरिंग के अपने ज्ञान को [टेक्स्ट जनरेशन ऐप बनाकर लागू करेंगे](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->