# उन्नत प्रॉम्प्ट बनाना

[![उन्नत प्रॉम्प्ट बनाना](../../../translated_images/hi/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

पिछले अध्याय से कुछ सीखों को दोहरा लेते हैं:

> प्रॉम्प्ट _इंजीनियरिंग_ वह प्रक्रिया है जिसके ज़रिए अधिक उपयोगी निर्देश या संदर्भ देकर हम **मॉडल को अधिक प्रासंगिक जवाब देने के लिए मार्गदर्शन** करते हैं।

प्रॉम्प्ट लिखने के भी दो चरण हैं: प्रासंगिक संदर्भ देकर प्रॉम्प्ट बनाना, और _ऑप्टिमाइज़ेशन_ यानी प्रॉम्प्ट को धीरे-धीरे बेहतर बनाना।

इस बिंदु पर, हमें प्रॉम्प्ट लिखने की कुछ बुनियादी समझ है, लेकिन हमें और गहराई में जाने की ज़रूरत है। इस अध्याय में, आप अलग-अलग प्रॉम्प्ट आज़माने से आगे बढ़कर यह समझेंगे कि एक प्रॉम्प्ट दूसरे से बेहतर क्यों है। आप कुछ बुनियादी तकनीकों का पालन करते हुए प्रॉम्प्ट बनाना सीखेंगे जिन्हें किसी भी LLM पर लागू किया जा सकता है।

## परिचय

इस अध्याय में, हम निम्नलिखित विषयों को शामिल करेंगे:

- अपने प्रॉम्प्ट पर अलग-अलग तकनीकें लागू करके प्रॉम्प्ट इंजीनियरिंग का अपना ज्ञान बढ़ाएँ।
- आउटपुट में बदलाव लाने के लिए अपने प्रॉम्प्ट कॉन्फ़िगर करें।

## सीखने के लक्ष्य

इस पाठ को पूरा करने के बाद, आप यह कर पाएँगे:

- ऐसी प्रॉम्प्ट इंजीनियरिंग तकनीकें लागू करना जो आपके प्रॉम्प्ट के परिणाम को बेहतर बनाती हैं।
- ऐसा प्रॉम्प्टिंग करना जिसका आउटपुट या तो विविध हो या नियतात्मक।

## प्रॉम्प्ट इंजीनियरिंग

प्रॉम्प्ट इंजीनियरिंग ऐसे प्रॉम्प्ट बनाने की प्रक्रिया है जो वांछित परिणाम देते हैं। प्रॉम्प्ट इंजीनियरिंग में सिर्फ़ टेक्स्ट प्रॉम्प्ट लिखने से कहीं ज़्यादा शामिल है। प्रॉम्प्ट इंजीनियरिंग कोई इंजीनियरिंग विषय नहीं है, बल्कि यह तकनीकों का एक समूह है जिन्हें आप वांछित परिणाम पाने के लिए लागू कर सकते हैं।

### प्रॉम्प्ट का एक उदाहरण

आइए इस तरह के एक बुनियादी प्रॉम्प्ट पर नज़र डालें:

> भूगोल पर 10 प्रश्न बनाएँ।

इस प्रॉम्प्ट में, आप वास्तव में कई अलग-अलग प्रॉम्प्ट तकनीकों का उपयोग कर रहे हैं।

आइए इसे समझते हैं।

- **संदर्भ**, आप निर्दिष्ट करते हैं कि यह "भूगोल" के बारे में होना चाहिए।
- **आउटपुट सीमित करना**, आप चाहते हैं कि प्रश्नों की संख्या 10 से अधिक न हो।

### सरल प्रॉम्प्टिंग की सीमाएँ

हो सकता है कि आपको वांछित परिणाम मिले या न मिले। आपके लिए प्रश्न तो बनाए जाएँगे, लेकिन भूगोल एक बड़ा विषय है और नीचे दिए गए कारणों से हो सकता है कि आपको मनचाहा परिणाम न मिले:

- **बड़ा विषय**, आपको नहीं पता कि प्रश्न देशों, राजधानियों, नदियों वगैरह के बारे में होंगे या नहीं।
- **फ़ॉर्मैट**, अगर आप चाहते हों कि प्रश्न किसी खास तरीके से फ़ॉर्मैट किए जाएँ तो?

जैसा कि आप देख सकते हैं, प्रॉम्प्ट बनाते समय कई बातों पर विचार करना होता है।

अब तक, हमने एक सरल प्रॉम्प्ट का उदाहरण देखा है, लेकिन जनरेटिव AI लोगों की अलग-अलग भूमिकाओं और उद्योगों में उनकी मदद करने के लिए बहुत कुछ कर सकता है। आइए आगे कुछ बुनियादी तकनीकों को समझें।

### प्रॉम्प्टिंग की तकनीकें

सबसे पहले, हमें यह समझने की ज़रूरत है कि प्रॉम्प्टिंग, LLM का एक _उद्भवशील_ गुण है। इसका अर्थ है कि यह मॉडल में पहले से मौजूद कोई सुविधा नहीं है, बल्कि यह ऐसी चीज़ है जिसे हम मॉडल का उपयोग करते हुए खोजते हैं।

कुछ बुनियादी तकनीकें हैं जिनका उपयोग हम LLM को प्रॉम्प्ट देने के लिए कर सकते हैं। आइए उन्हें समझें।

- **ज़ीरो-शॉट प्रॉम्प्टिंग**, यह प्रॉम्प्टिंग का सबसे बुनियादी रूप है। इसमें एक ही प्रॉम्प्ट के ज़रिए LLM से ऐसा जवाब माँगा जाता है जो पूरी तरह उसके प्रशिक्षण डेटा पर आधारित हो।
- **फ़्यू-शॉट प्रॉम्प्टिंग**, इस प्रकार की प्रॉम्प्टिंग में LLM को एक या उससे अधिक उदाहरण दिए जाते हैं जिनका उपयोग वह जवाब बनाने के लिए कर सकता है।
- **चेन-ऑफ़-थॉट**, इस प्रकार की प्रॉम्प्टिंग LLM को बताती है कि किसी समस्या को चरणों में कैसे बाँटना है।
- **जनरेटेड ज्ञान**, किसी प्रॉम्प्ट के जवाब को बेहतर बनाने के लिए, आप अपने प्रॉम्प्ट के साथ अतिरिक्त रूप से जनरेट किए गए तथ्य या ज्ञान दे सकते हैं।
- **कम से ज़्यादा**, चेन-ऑफ़-थॉट की तरह, इस तकनीक में किसी समस्या को चरणों की शृंखला में बाँटा जाता है और फिर उन चरणों को क्रम से पूरा करने के लिए कहा जाता है।
- **सेल्फ़-रिफ़ाइन**, इस तकनीक में LLM के आउटपुट की आलोचनात्मक समीक्षा की जाती है और फिर उसे बेहतर बनाने के लिए कहा जाता है।
- **मैइयूटिक प्रॉम्प्टिंग**। यहाँ आपका लक्ष्य यह सुनिश्चित करना है कि LLM का जवाब सही हो और आप उससे जवाब के विभिन्न हिस्सों को समझाने के लिए कहें। यह सेल्फ़-रिफ़ाइन का एक रूप है।

### ज़ीरो-शॉट प्रॉम्प्टिंग

प्रॉम्प्टिंग की यह शैली बहुत सरल है, इसमें केवल एक प्रॉम्प्ट होता है। जब आप LLM के बारे में सीखना शुरू करते हैं, तो शायद आप इसी तकनीक का उपयोग कर रहे होते हैं। इसका एक उदाहरण है:

- प्रॉम्प्ट: "बीजगणित क्या है?"
- जवाब: "बीजगणित गणित की वह शाखा है जो गणितीय प्रतीकों और इन प्रतीकों में हेरफेर करने के नियमों का अध्ययन करती है।"

### फ़्यू-शॉट प्रॉम्प्टिंग

प्रॉम्प्टिंग की यह शैली अनुरोध के साथ कुछ उदाहरण देकर मॉडल की मदद करती है। इसमें एक ही प्रॉम्प्ट के साथ कार्य-विशिष्ट अतिरिक्त डेटा दिया जाता है। इसका एक उदाहरण है:

- प्रॉम्प्ट: "शेक्सपियर की शैली में एक कविता लिखें। यहाँ शेक्सपियर के कुछ सॉनेट के उदाहरण दिए गए हैं।:
  सॉनेट 18: 'क्या तुम्हारी तुलना गर्मी के किसी दिन से करूँ? तुम उससे अधिक सुंदर और सौम्य हो...'
  सॉनेट 116: 'मुझे सच्चे मनों के मिलन में बाधाएँ डालने की बात न कहने दो। प्रेम प्रेम नहीं है, जो बदल जाता है जब उसे बदलाव नज़र आता है...'
  सॉनेट 132: 'तुम्हारी आँखों से मुझे प्रेम है, और वे, मुझ पर दया करते हुए, जानती हैं कि तुम्हारा हृदय मुझे तिरस्कार से पीड़ा देता है,...'
  अब, चाँद की सुंदरता पर एक सॉनेट लिखें।"
- जवाब: "आसमान में चाँद धीरे से दमकता है, चाँदी सी रोशनी अपनी कोमल छटा बिखेरती है,..."

उदाहरण LLM को वांछित आउटपुट का संदर्भ, फ़ॉर्मैट या शैली देते हैं। वे मॉडल को विशिष्ट कार्य समझने और अधिक सटीक तथा प्रासंगिक जवाब जनरेट करने में मदद करते हैं।

### चेन-ऑफ़-थॉट

चेन-ऑफ़-थॉट एक बहुत दिलचस्प तकनीक है, क्योंकि इसमें LLM को चरणों की शृंखला से गुज़ारा जाता है। इसका विचार LLM को इस तरह निर्देश देना है कि वह समझ सके कि कोई काम कैसे करना है। चेन-ऑफ़-थॉट के साथ और उसके बिना, नीचे दिया गया उदाहरण देखें:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM जवाब में 5 बताता है, जो ग़लत है। सही जवाब 1 सेब है, जैसा कि इस गणना से पता चलता है (5 -3 -2 + 1 = 1)।

तो हम LLM को यह काम सही तरीके से करना कैसे सिखा सकते हैं?

आइए चेन-ऑफ़-थॉट आज़माएँ। चेन-ऑफ़-थॉट लागू करने का अर्थ है:

1. LLM को मिलता-जुलता उदाहरण दें।
1. गणना दिखाएँ, और यह बताएँ कि इसकी सही गणना कैसे करें।
1. मूल प्रॉम्प्ट दें।

यह इस तरह होगा:

- प्रॉम्प्ट: "लिसा के पास 7 सेब हैं, वह 1 सेब फेंक देती है, बार्ट को 4 सेब देती है और बार्ट उसे एक वापस देता है:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  ऐलिस के पास 5 सेब हैं, वह 3 सेब फेंक देती है, बॉब को 2 देती है और बॉब उसे एक वापस देता है, तो ऐलिस के पास कितने सेब हैं?"
  जवाब: 1

ध्यान दें कि हम एक और उदाहरण, एक गणना और फिर मूल प्रॉम्प्ट के साथ काफ़ी लंबा प्रॉम्प्ट लिखते हैं और हमें सही जवाब 1 मिलता है।

जैसा कि आप देख सकते हैं, चेन-ऑफ़-थॉट एक बहुत प्रभावशाली तकनीक है।

### जनरेटेड ज्ञान

कई बार जब आप कोई प्रॉम्प्ट बनाना चाहते हैं, तो आप अपनी कंपनी के डेटा का उपयोग करके ऐसा करना चाहते हैं। आप चाहते हैं कि प्रॉम्प्ट का एक हिस्सा कंपनी से आए और दूसरा हिस्सा वह वास्तविक प्रॉम्प्ट हो जिसमें आपकी रुचि है।

उदाहरण के लिए, अगर आप बीमा कारोबार में हैं, तो आपका प्रॉम्प्ट इस तरह दिख सकता है:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

ऊपर, आप देख सकते हैं कि प्रॉम्प्ट एक टेम्पलेट का उपयोग करके बनाया गया है। टेम्पलेट में कई वैरिएबल हैं, जिन्हें `{{variable}}` से दर्शाया गया है और जिन्हें कंपनी API से मिले वास्तविक मानों से बदला जाएगा।

कंपनी की सामग्री से वैरिएबल बदलने के बाद, प्रॉम्प्ट कैसा दिख सकता है, इसका एक उदाहरण यहाँ है:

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

इस प्रॉम्प्ट को LLM के ज़रिए चलाने पर ऐसा जवाब मिलेगा:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

जैसा कि आप देख सकते हैं, यह जीवन बीमा का भी सुझाव देता है, जबकि ऐसा नहीं करना चाहिए। यह परिणाम बताता है कि हमें प्रॉम्प्ट को बदलकर और स्पष्ट करना होगा कि वह क्या अनुमति दे सकता है। थोड़े _प्रयोग और भूल_ के बाद, हम इस प्रॉम्प्ट तक पहुँचते हैं:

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

ध्यान दें कि _type_ और _cost_ जोड़ने के साथ-साथ _restrict_ कीवर्ड का उपयोग करने से LLM को यह समझने में मदद मिलती है कि हम क्या चाहते हैं।

अब हमें यह जवाब मिलता है:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

इस उदाहरण का उद्देश्य यह दिखाना था कि _जनरेटेड ज्ञान_ जैसी बुनियादी तकनीक का उपयोग करने पर भी, वांछित परिणाम पाने के लिए हमें ज़्यादातर मामलों में प्रॉम्प्ट को ऑप्टिमाइज़ करने की ज़रूरत होती है।

### कम से ज़्यादा

कम-से-ज़्यादा प्रॉम्प्टिंग का विचार किसी बड़ी समस्या को उप-समस्याओं में बाँटना है। इस तरह, आप LLM को बड़ी समस्या पर "विजय पाने" के लिए मार्गदर्शन करने में मदद करते हैं। डेटा साइंस के लिए इसका एक अच्छा उदाहरण यह हो सकता है कि आप LLM से किसी समस्या को इस तरह बाँटने के लिए कहें:

> प्रॉम्प्ट: 5 चरणों में डेटा साइंस कैसे करें?

आपके AI सहायक का जवाब:

1. डेटा इकट्ठा करें
1. डेटा साफ़ करें
1. डेटा का विश्लेषण करें
1. डेटा का प्लॉट बनाएँ
1. डेटा प्रस्तुत करें

### सेल्फ़-रिफ़ाइन, परिणामों की आलोचनात्मक समीक्षा करें

जनरेटिव AI और LLM के आउटपुट पर आप भरोसा नहीं कर सकते। आपको इसे सत्यापित करना होगा। आखिरकार, LLM आपको सिर्फ़ वह बताता है जिसके कहे जाने की संभावना सबसे अधिक है, न कि वह जो सही है। इसलिए, LLM से स्वयं की आलोचनात्मक समीक्षा करने के लिए कहना अच्छा विचार है, जिससे हमें सेल्फ़-रिफ़ाइन तकनीक मिलती है।

यह इस तरह काम करता है कि आप नीचे दिए गए चरणों का पालन करते हैं:

1. LLM से किसी समस्या को हल करने के लिए कहने वाला शुरुआती प्रॉम्प्ट
1. LLM जवाब देता है
1. आप जवाब की आलोचनात्मक समीक्षा करते हैं और AI से उसे बेहतर बनाने के लिए कहते हैं
1. LLM फिर से जवाब देता है, इस बार आलोचना पर विचार करके और अपने सुझाए गए समाधान देकर

आप चाहें तो इस प्रक्रिया को जितनी बार चाहें दोहरा सकते हैं।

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

जैसा कि आप देख सकते हैं, ऊपर दिया गया AI का जवाब पहले जवाब की आलोचनात्मक समीक्षा करने के कारण पहले सुझाए गए कोड को बेहतर बनाता है।

### मैइयूटिक प्रॉम्प्टिंग

मैइयूटिक प्रॉम्प्टिंग, सेल्फ़-रिफ़ाइन से मिलती-जुलती तकनीक है, लेकिन इसमें LLM से स्वयं को समझाने के लिए कहना अधिक महत्वपूर्ण है। इसका लक्ष्य LLM के आउटपुट में असंगतियों को कम करना है, ताकि यह सुनिश्चित हो सके कि वह सही जवाब तक पहुँचे। अपनाई जाने वाली कार्यप्रणाली यह है:

1. LLM से किसी सवाल का जवाब देने के लिए कहें
1. जवाब के हर हिस्से के लिए, LLM से उसे और विस्तार से समझाने के लिए कहें।
1. अगर कोई असंगतियाँ हों, तो उन हिस्सों को हटा दें जो असंगत हैं।

चरण 2 और 3 को तब तक दोहराएँ जब तक आप सभी हिस्सों को देख न लें और जवाब से संतुष्ट न हो जाएँ।

यहाँ एक उदाहरण प्रॉम्प्ट है:

> प्रॉम्प्ट: महामारी को कम करने के लिए मैं 5 चरणों में संकट योजना कैसे बना सकता हूँ?
> LLM का जवाब:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

इसने 5 चरणों की पहचान की है, लेकिन क्या हम तय कर सकते हैं कि यह सही है? आइए LLM से हर चरण समझाने के लिए कहें:

> प्रॉम्प्ट: पहले चरण को और विस्तार से समझाएँ, महामारी के दौरान जोखिम क्या-क्या हैं?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

इस बिंदु पर, हम यह सुनिश्चित करना चाहते हैं कि LLM सही है, इसलिए हम उससे पहले जोखिम को और विस्तार से समझाने के लिए कहते हैं और उम्मीद करते हैं कि यह ऊपर दिए गए जवाब के अनुरूप होगा:

> प्रॉम्प्ट: महामारी में सबसे बड़ा जोखिम कौन-सा है और क्यों?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> महामारी में दो सबसे बड़े जोखिम क्या हैं?

```text
The two biggest risks are loss of life and loss of business.
```

इस बिंदु पर, LLM एकसमान जवाब देता है और "जीवन" तथा "व्यवसाय" को दो सबसे बड़े जोखिम बताता है। अब हम अगले चरण पर जा सकते हैं और काफ़ी आश्वस्त महसूस कर सकते हैं। हालाँकि, हमें आँख मूँदकर LLM पर भरोसा नहीं करना चाहिए, हमें हमेशा आउटपुट सत्यापित करना चाहिए।

## अपने आउटपुट में बदलाव लाएँ

LLM स्वभाव से अनियतात्मक होते हैं, यानी हर बार एक ही प्रॉम्प्ट चलाने पर आपको अलग-अलग परिणाम मिलेंगे। उदाहरण के लिए, यह प्रॉम्प्ट आज़माएँ:

> "Python Web API के लिए कोड जनरेट करें"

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

> तो क्या अलग-अलग आउटपुट होना समस्या है?

यह इस पर निर्भर करता है कि आप क्या करना चाहते हैं। अगर आपको कोई विशिष्ट जवाब चाहिए, तो यह समस्या है। अगर आपको "भूगोल पर कोई भी 3 प्रश्न बनाएँ" जैसे अलग-अलग आउटपुट से कोई आपत्ति नहीं है, तो यह समस्या नहीं है।

### आउटपुट में बदलाव लाने के लिए तापमान का उपयोग

ठीक है, हमने तय किया है कि हम आउटपुट को अधिक अनुमानित, यानी अधिक नियतात्मक बनाना चाहते हैं। हम यह कैसे करें?

तापमान 0 और 1 के बीच का मान होता है, जहाँ 0 सबसे अधिक नियतात्मक और 1 सबसे अधिक विविध होता है। डिफ़ॉल्ट मान 0.7 है। आइए देखें कि तापमान 0.1 पर सेट करके एक ही प्रॉम्प्ट को दो बार चलाने पर क्या होता है:

> "Python Web API के लिए कोड जनरेट करें"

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

इन दोनों आउटपुट के बीच केवल थोड़ा-सा अंतर है। इस बार इसका उलटा करते हैं, तापमान को 0.9 पर सेट करते हैं:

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

और तापमान मान 0.9 पर दूसरी कोशिश:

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

जैसा कि आप देख सकते हैं, परिणाम इससे ज़्यादा अलग-अलग नहीं हो सकते।

> ध्यान दें कि आउटपुट में बदलाव लाने के लिए आप और भी पैरामीटर बदल सकते हैं, जैसे top-k, top-p, repetition penalty, length penalty और diversity penalty, लेकिन ये इस पाठ्यक्रम के दायरे से बाहर हैं।

## अच्छे अभ्यास

आप जो चाहते हैं उसे पाने की कोशिश करने के लिए कई तरीके अपना सकते हैं। जैसे-जैसे आप प्रॉम्प्टिंग का अधिकाधिक उपयोग करेंगे, आप अपनी शैली स्वयं खोज लेंगे।

हमने जिन तकनीकों पर चर्चा की है, उनके अलावा LLM को प्रॉम्प्ट देते समय कुछ अच्छे तरीकों पर विचार करना चाहिए।

विचार करने के लिए कुछ अच्छे तरीके यहाँ दिए गए हैं:

- **संदर्भ निर्दिष्ट करें**। संदर्भ मायने रखता है। आप जितना अधिक संदर्भ निर्दिष्ट कर सकते हैं, जैसे कि डोमेन, विषय आदि, उतना ही बेहतर है।
- आउटपुट सीमित रखें। यदि आप वस्तुओं की कोई विशिष्ट संख्या या कोई विशिष्ट लंबाई चाहते हैं, तो उसे निर्दिष्ट करें।
- **क्या और कैसे, दोनों निर्दिष्ट करें**। याद रखें कि आप क्या चाहते हैं और कैसे चाहते हैं, दोनों का उल्लेख करें। उदाहरण के लिए, "products और customers रूट वाला Python Web API बनाएँ, और उसे 3 फ़ाइलों में बाँटें"।
- **टेम्पलेट का उपयोग करें**। अक्सर, आप अपनी कंपनी के डेटा से अपने प्रॉम्प्ट को समृद्ध करना चाहेंगे। ऐसा करने के लिए टेम्पलेट का उपयोग करें। टेम्पलेट में ऐसे वेरिएबल हो सकते हैं जिन्हें आप वास्तविक डेटा से बदलते हैं।
- **वर्तनी सही रखें**। LLM आपको सही जवाब दे सकते हैं, लेकिन यदि आपकी वर्तनी सही होगी, तो आपको बेहतर जवाब मिलेगा।

## असाइनमेंट

रिपॉज़िटरी रूट से, Flask असाइनमेंट और संदर्भ समाधान के लिए निर्भरताएँ इंस्टॉल करें।

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

रिपॉज़िटरी रूट से स्टार्टर चलाएँ।

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

यहाँ Python में कोड दिया गया है, जो दिखाता है कि Flask का उपयोग करके एक सरल API कैसे बनाई जाती है:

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

GitHub Copilot या ChatGPT जैसे AI असिस्टेंट का उपयोग करें और कोड को बेहतर बनाने के लिए "self-refine" तकनीक अपनाएँ।

## समाधान

कृपया कोड में उपयुक्त प्रॉम्प्ट जोड़कर असाइनमेंट हल करने का प्रयास करें।

> [!TIP]
> इसे बेहतर बनाने के लिए कहने वाला प्रॉम्प्ट लिखें। सुधारों की संख्या सीमित रखना अच्छा विचार है। आप इसे किसी खास तरीके से बेहतर बनाने के लिए भी कह सकते हैं, उदाहरण के लिए, आर्किटेक्चर, प्रदर्शन, सुरक्षा आदि।

[समाधान](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

स्टार्टर सर्वर बंद करने के बाद, उसी Python परिवेश का उपयोग करके समाधान चलाएँ।

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ज्ञान जाँच

मैं chain-of-thought प्रॉम्प्टिंग का उपयोग क्यों करूँगा? मुझे 1 सही जवाब और 2 गलत जवाब दिखाएँ।

1. LLM को समस्या हल करना सिखाने के लिए।
1. B, LLM को कोड में त्रुटियाँ ढूँढ़ना सिखाने के लिए।
1. C, LLM को अलग-अलग समाधान सुझाने का निर्देश देने के लिए।

A: 1, क्योंकि chain-of-thought का उद्देश्य LLM को चरणों की एक शृंखला देकर यह दिखाना है कि समस्या कैसे हल की जाती है, साथ ही ऐसी ही समस्याएँ और उन्हें कैसे हल किया गया, यह बताना है।

## 🚀 चुनौती

आपने अभी असाइनमेंट में self-refine तकनीक का उपयोग किया। आपके द्वारा बनाए गए किसी भी प्रोग्राम को लें और विचार करें कि आप उसमें कौन-से सुधार करना चाहेंगे। अब प्रस्तावित बदलाव लागू करने के लिए self-refine तकनीक का उपयोग करें। आपको परिणाम कैसा लगा—बेहतर या बदतर?

## बहुत बढ़िया काम! अपनी सीख जारी रखें

इस पाठ को पूरा करने के बाद, Generative AI के अपने ज्ञान को और बेहतर बनाने के लिए हमारी [Generative AI Learning संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें!

पाठ 6 पर जाएँ, जहाँ हम [टेक्स्ट जनरेशन ऐप बनाएँगे](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) और Prompt Engineering के अपने ज्ञान का उपयोग करेंगे।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->