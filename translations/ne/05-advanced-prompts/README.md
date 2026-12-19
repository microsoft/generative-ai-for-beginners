# उन्नत प्रम्प्टहरू सिर्जना गर्दै

[![उन्नत प्रम्प्टहरू सिर्जना गर्दै](../../../translated_images/ne/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

अघिल्लो अध्यायका केही सिकाइहरू दोहोर्‍याऔँ:

> प्रम्प्ट _इन्जिनियरिङ_ त्यो प्रक्रिया हो जसद्वारा हामी **मोडेललाई अझ सान्दर्भिक जवाफतर्फ मार्गदर्शन गर्छौँ** थप उपयोगी निर्देशन वा सन्दर्भ दिएर।

प्रम्प्ट लेख्ने दुई चरण पनि छन्: सान्दर्भिक सन्दर्भ दिएर प्रम्प्ट तयार गर्नु र _अनुकूलन_, प्रम्प्टलाई क्रमिक रूपमा कसरी सुधार्ने भन्ने।

यस बिन्दुमा, प्रम्प्ट कसरी लेख्ने भन्नेबारे हामीलाई केही आधारभूत बुझाइ छ, तर हामी अझ गहिराइमा जानुपर्छ। यस अध्यायमा, तपाईं विभिन्न प्रम्प्टहरू प्रयोग गरेर हेर्नेदेखि एउटा प्रम्प्ट अर्कोभन्दा किन राम्रो हुन्छ भन्ने बुझ्नेसम्म पुग्नुहुनेछ। कुनै पनि LLM मा लागू गर्न सकिने केही आधारभूत प्रविधिहरू अपनाएर प्रम्प्ट कसरी तयार गर्ने भनेर सिक्नुहुनेछ।

## परिचय

यस अध्यायमा हामी निम्न विषयहरू समेट्नेछौँ:

- आफ्ना प्रम्प्टहरूमा विभिन्न प्रविधिहरू लागू गरेर प्रम्प्ट इन्जिनियरिङसम्बन्धी आफ्नो ज्ञान बढाउनुहोस्।
- आउटपुटलाई फरक बनाउन आफ्ना प्रम्प्टहरू कन्फिगर गर्नुहोस्।

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईं सक्षम हुनुहुनेछ:

- आफ्ना प्रम्प्टको नतिजा सुधार्ने प्रम्प्ट इन्जिनियरिङ प्रविधिहरू लागू गर्न।
- फरक वा निश्चित नतिजा दिने गरी प्रम्प्ट गर्न।

## प्रम्प्ट इन्जिनियरिङ

प्रम्प्ट इन्जिनियरिङ भनेको इच्छित नतिजा दिने प्रम्प्टहरू तयार गर्ने प्रक्रिया हो। प्रम्प्ट इन्जिनियरिङ भनेको केवल पाठ्य प्रम्प्ट लेख्नु मात्र होइन। प्रम्प्ट इन्जिनियरिङ इन्जिनियरिङको कुनै विधा होइन; बरु इच्छित नतिजा प्राप्त गर्न लागू गर्न सकिने प्रविधिहरूको एउटा समूह हो।

### प्रम्प्टको एउटा उदाहरण

यो जस्तो एउटा आधारभूत प्रम्प्ट लिऔँ:

> भूगोलसम्बन्धी १० वटा प्रश्न बनाउनुहोस्।

यस प्रम्प्टमा, तपाईं वास्तवमा विभिन्न प्रम्प्ट प्रविधिहरूको एउटा समूह लागू गरिरहनुभएको छ।

यसलाई विस्तारमा हेरौँ।

- **सन्दर्भ**, तपाईंले यो “भूगोल” सम्बन्धी हुनुपर्छ भनेर निर्दिष्ट गर्नुहुन्छ।
- **आउटपुट सीमित गर्ने**, तपाईं १० भन्दा बढी प्रश्न चाहनुहुन्न।

### सरल प्रम्प्टिङका सीमितताहरू

तपाईंले चाहेको नतिजा पाउन पनि सक्नुहुन्छ, नपाउन पनि सक्नुहुन्छ। तपाईंका प्रश्नहरू तयार हुनेछन्, तर भूगोल एउटा ठूलो विषय हो र निम्न कारणले तपाईंले चाहेको कुरा नपाउन सक्नुहुन्छ:

- **ठूलो विषय**, यो देशहरू, राजधानीहरू, नदीहरू आदि बारे हुनेछ कि भनेर तपाईंलाई थाहा हुँदैन।
- **ढाँचा**, यदि तपाईं प्रश्नहरू कुनै निश्चित ढाँचामा प्रस्तुत गर्न चाहनुहुन्थ्यो भने के हुन्थ्यो?

देख्नुभएझैँ, प्रम्प्टहरू सिर्जना गर्दा विचार गर्नुपर्ने धेरै कुरा छन्।

अहिलेसम्म हामीले सरल प्रम्प्टको एउटा उदाहरण हेर्‍यौँ, तर जेनेरेटिभ AI ले विभिन्न भूमिका र उद्योगका मानिसहरूलाई मद्दत गर्न अझ धेरै गर्न सक्छ। अब केही आधारभूत प्रविधिहरू हेरौँ।

### प्रम्प्ट गर्ने प्रविधिहरू

पहिले, हामीले बुझ्नुपर्ने कुरा के हो भने प्रम्प्टिङ भनेको LLM को एउटा _उद्भवशील_ विशेषता हो। यसको अर्थ यो मोडेलभित्र पहिल्यै समावेश गरिएको सुविधा होइन, बरु मोडेल प्रयोग गर्दै जाँदा हामीले पत्ता लगाउने कुरा हो।

LLM लाई प्रम्प्ट गर्न हामीले प्रयोग गर्न सक्ने केही आधारभूत प्रविधिहरू छन्। तिनलाई हेरौँ।

- **शून्य-उदाहरण प्रम्प्टिङ**, यो प्रम्प्टिङको सबैभन्दा आधारभूत रूप हो। यसमा LLM लाई केवल यसको प्रशिक्षण डाटाका आधारमा जवाफ दिन अनुरोध गर्ने एउटा मात्रै प्रम्प्ट हुन्छ।
- **थोरै-उदाहरण प्रम्प्टिङ**, यस प्रकारको प्रम्प्टिङमा, LLM ले जवाफ तयार गर्दा भर पर्न सक्ने एक वा बढी उदाहरण दिएर त्यसलाई मार्गदर्शन गरिन्छ।
- **विचार-शृङ्खला**, यस प्रकारको प्रम्प्टिङले LLM लाई समस्या चरणहरूमा कसरी विभाजन गर्ने भनेर बताउँछ।
- **उत्पन्न ज्ञान**, प्रम्प्टको जवाफ सुधार्न, प्रम्प्टसँगै तपाईंले थप रूपमा उत्पन्न गरिएका तथ्य वा ज्ञान दिन सक्नुहुन्छ।
- **कमबाट बढीतर्फ**, विचार-शृङ्खलाजस्तै, यो प्रविधिमा समस्या चरणहरूको शृङ्खलामा विभाजन गरिन्छ र त्यसपछि ती चरणहरू क्रमशः पूरा गर्न भनिन्छ।
- **आत्म-सुधार**, यस प्रविधिमा LLM को आउटपुटको समीक्षा गरेर त्यसलाई सुधार गर्न भनिन्छ।
- **माययुटिक प्रम्प्टिङ**. यहाँ तपाईं LLM को जवाफ सही छ भन्ने सुनिश्चित गर्न चाहनुहुन्छ र त्यसलाई जवाफका विभिन्न भागहरू व्याख्या गर्न भन्नुहुन्छ। यो आत्म-सुधारको एउटा रूप हो।

### शून्य-उदाहरण प्रम्प्टिङ

यो प्रम्प्टिङ शैली निकै सरल छ; यसमा एउटा मात्रै प्रम्प्ट हुन्छ। LLM बारे सिक्न थाल्दा तपाईंले सायद यही प्रविधि प्रयोग गरिरहनुभएको हुन्छ। यहाँ एउटा उदाहरण छ:

- प्रम्प्ट: “बीजगणित के हो?”
- जवाफ: “बीजगणित गणितको एउटा शाखा हो जसले गणितीय प्रतीकहरू र ती प्रतीकहरूलाई चलाउने नियमहरूको अध्ययन गर्छ।”

### थोरै-उदाहरण प्रम्प्टिङ

यो प्रम्प्टिङ शैलीले अनुरोधसँगै केही उदाहरण दिएर मोडेललाई मद्दत गर्छ। यसमा कार्यअनुसारका थप डेटा भएको एउटा मात्रै प्रम्प्ट हुन्छ। यहाँ एउटा उदाहरण छ:

- प्रम्प्ट: “शेक्सपियरको शैलीमा एउटा कविता लेख्नुहोस्। यहाँ शेक्सपियरका सनेटका केही उदाहरण छन्:
  सनेट १८: ‘के तिम्रो तुलना गर्मीको दिनसँग गरूँ? तिमी अझ सुन्दर र सौम्य छौ...’
  सनेट ११६: ‘सच्चा मनहरूको मिलनमा बाधा नआओस्, मलाई भन्न नदेऊ। प्रेम प्रेम होइन, यदि परिवर्तन हुँदा त्यो पनि बदलिन्छ भने...’
  सनेट १३२: ‘म तिम्रा आँखालाई प्रेम गर्छु, जसले ममाथि दया गर्दै, तिम्रो हृदयले मलाई तिरस्कारले सताएको जान्दछन्,...’
  अब चन्द्रमाको सुन्दरताबारे एउटा सनेट लेख्नुहोस्।”
- जवाफ: “आकाशमा चन्द्रमा मधुर रूपमा चम्किन्छ, चाँदीजस्तो प्रकाशले आफ्नो कोमल सौन्दर्य छर्छ,...”

उदाहरणहरूले LLM लाई इच्छित आउटपुटको सन्दर्भ, ढाँचा वा शैली दिन्छन्। तिनले मोडेललाई विशेष कार्य बुझ्न र अझ सही तथा सान्दर्भिक जवाफ तयार गर्न मद्दत गर्छन्।

### विचार-शृङ्खला

विचार-शृङ्खला निकै रोचक प्रविधि हो, किनकि यसले LLM लाई चरणहरूको शृङ्खलामार्फत अघि बढाउँछ। यसको उद्देश्य LLM लाई कुनै काम कसरी गर्ने भनेर बुझ्ने गरी निर्देशन दिनु हो। विचार-शृङ्खलासहित र त्यसबिनाको निम्न उदाहरण विचार गर्नुहोस्:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM ले ५ भनेर जवाफ दिन्छ, जुन गलत हो। हिसाबअनुसार सही जवाफ १ वटा स्याउ हो (5 -3 -2 + 1 = 1).

त्यसो भए LLM लाई यो सही तरिकाले गर्न कसरी सिकाउन सक्छौँ?

विचार-शृङ्खला प्रयोग गरेर हेरौँ। विचार-शृङ्खला लागू गर्नु भनेको:

1. LLM लाई यस्तै एउटा उदाहरण दिनुहोस्।
1. हिसाब देखाउनुहोस् र सही हिसाब कसरी गर्ने भनेर बुझाउनुहोस्।
1. मूल प्रम्प्ट दिनुहोस्।

यसरी गर्नुहोस्:

- प्रम्प्ट: “लिसासँग ७ वटा स्याउ छन्, उनले १ वटा फाल्छिन्, बार्टलाई ४ वटा दिन्छिन् र बार्टले एउटा फिर्ता दिन्छ:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  एलिससँग ५ वटा स्याउ छन्, उनले ३ वटा फाल्छिन्, बबलाई २ वटा दिन्छिन् र बबले एउटा फिर्ता दिन्छ। एलिससँग कति वटा स्याउ छन्?”
  जवाफ: १

ध्यान दिनुहोस्, हामी अर्को उदाहरण, हिसाब र त्यसपछि मूल प्रम्प्ट समेटेर निकै लामो प्रम्प्ट लेख्छौँ, र सही जवाफ १ मा पुग्छौँ।

देख्नुभएझैँ, विचार-शृङ्खला निकै शक्तिशाली प्रविधि हो।

### उत्पन्न ज्ञान

धेरै पटक प्रम्प्ट तयार गर्दा तपाईं आफ्नै कम्पनीको डेटा प्रयोग गर्न चाहनुहुन्छ। प्रम्प्टको एउटा भाग कम्पनीबाट आउनुपर्छ र अर्को भाग तपाईंले चाहेको वास्तविक प्रम्प्ट हुनुपर्छ।

उदाहरणका लागि, यदि तपाईं बीमा व्यवसायमा हुनुहुन्छ भने तपाईंको प्रम्प्ट यस्तो देखिन सक्छ:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

माथि, टेम्प्लेट प्रयोग गरेर प्रम्प्ट कसरी तयार गरिएको छ भन्ने देख्नुहुन्छ। टेम्प्लेटमा केही भेरिएबलहरू छन्, जसलाई `{{variable}}`ले देखाइएको छ; तिनलाई कम्पनीको API बाट प्राप्त वास्तविक मानहरूले प्रतिस्थापन गरिनेछ।

कम्पनीको सामग्रीले भेरिएबलहरू प्रतिस्थापन गरेपछि प्रम्प्ट कस्तो देखिन सक्छ भन्ने एउटा उदाहरण यहाँ छ:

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

यो प्रम्प्ट LLM मा चलाउँदा यस्तो जवाफ प्राप्त हुन्छ:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

देख्नुभएझैँ, यसले जीवन बीमाको पनि सुझाव दिन्छ, जबकि दिनु हुँदैन। यो नतिजाले के अनुमति दिन सकिन्छ भन्ने कुरा स्पष्ट पार्न प्रम्प्ट परिवर्तन गरेर त्यसलाई अनुकूलन गर्नुपर्छ भन्ने देखाउँछ। केही _प्रयास र गल्तीपछि_, हामी निम्न प्रम्प्टमा पुग्छौँ:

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

थप्दा _प्रकार_ र _लागत_ साथै _सीमित गर्नुहोस्_ भन्ने कुञ्जीशब्द प्रयोग गर्दा LLM लाई हामीले के चाहेका हौँ भन्ने बुझ्न मद्दत गर्छ भन्ने कुरा ध्यान दिनुहोस्।

अब हामीले निम्न जवाफ पाउँछौँ:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

यो उदाहरणको उद्देश्य, हामीले _उत्पन्न ज्ञान_, जस्तो आधारभूत प्रविधि प्रयोग गरे पनि, चाहेको नतिजा पाउन प्रायः प्रम्प्टलाई अनुकूलन गर्नुपर्ने हुन्छ भन्ने देखाउनु थियो।

### कमबाट बढीतर्फ

कमबाट बढीतर्फ प्रम्प्टिङको उद्देश्य ठूलो समस्यालाई उपसमस्याहरूमा विभाजन गर्नु हो। यसरी, ठूलो समस्या कसरी “जित्ने” भनेर LLM लाई मार्गदर्शन गर्न मद्दत गर्नुहुन्छ। एउटा राम्रो उदाहरण डेटा विज्ञानको हुन सक्छ, जहाँ तपाईं LLM लाई समस्यालाई यसरी विभाजन गर्न भन्न सक्नुहुन्छ:

> प्रम्प्ट: ५ चरणमा डेटा विज्ञान कसरी गर्ने?

तपाईंको AI सहायकले यसरी जवाफ दिन्छ:

1. डेटा सङ्कलन गर्नुहोस्
1. डेटा सफा गर्नुहोस्
1. डेटाको विश्लेषण गर्नुहोस्
1. डेटाको आलेख बनाउनुहोस्
1. डेटा प्रस्तुत गर्नुहोस्

### आत्म-सुधार, नतिजाको समीक्षा

जेनेरेटिभ AI र LLM का आउटपुटमा तपाईं भर पर्न सक्नुहुन्न। तपाईंले तिनको प्रमाणीकरण गर्नुपर्छ। आखिर, LLM ले तपाईंलाई सही कुरा होइन, बरु त्यसपछि भन्न सकिने सबैभन्दा सम्भावित कुरा मात्र प्रस्तुत गरिरहेको हुन्छ। त्यसैले LLM लाई आफैँले समीक्षा गर्न लगाउनु राम्रो उपाय हो, जसले हामीलाई आत्म-सुधार प्रविधितर्फ लैजान्छ।

यो यसरी काम गर्छ: तपाईं निम्न चरणहरू पालना गर्नुहुन्छ:

1. समस्या समाधान गर्न LLM लाई अनुरोध गर्ने प्रारम्भिक प्रम्प्ट
1. LLM ले जवाफ दिन्छ
1. तपाईं जवाफको समीक्षा गरेर AI लाई सुधार गर्न भन्नुहुन्छ
1. LLM ले फेरि जवाफ दिन्छ; यस पटक समीक्षालाई विचार गरेर आफूले निकालेका समाधानहरू सुझाउँछ

तपाईं चाहेजति पटक यो प्रक्रिया दोहोर्‍याउन सक्नुहुन्छ।

यो प्रविधि प्रयोग गरिएको एउटा उदाहरण यहाँ छ:

> प्रम्प्ट: “products र customers रुटहरूसहित Python Web API बनाउनुहोस्”

AI को जवाफ:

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

> प्रम्प्ट: माथिको कोडका ३ वटा सुधार सुझाउनुहोस्

AI को जवाफ:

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

देख्नुभएझैँ, पहिलो जवाफको समीक्षा गर्दा प्राप्त सहयोगका कारण माथिको AI जवाफले पहिलो सुझाइएको कोडलाई सुधार गरिरहेको छ।

### माययुटिक प्रम्प्टिङ

माययुटिक प्रम्प्टिङ आत्म-सुधारजस्तै प्रविधि हो, तर यसमा LLM लाई आफैँलाई व्याख्या गर्न लगाइन्छ। LLM को आउटपुटमा असङ्गति घटाएर सही जवाफमा पुगेको सुनिश्चित गर्नु यसको लक्ष्य हो। पालना गर्नुपर्ने कार्यप्रवाह यस्तो छ:

1. LLM लाई प्रश्नको जवाफ दिन भन्नुहोस्
1. जवाफको प्रत्येक भागका लागि, त्यसलाई अझ विस्तृत रूपमा व्याख्या गर्न LLM लाई भन्नुहोस्।
1. असङ्गति छन् भने, असङ्गत भागहरू हटाउनुहोस्।

सबै भागहरू हेरिसकिएर जवाफमा सन्तुष्ट नभएसम्म २ र ३ दोहोर्‍याउनुहोस्।

यहाँ एउटा उदाहरण प्रम्प्ट छ:

> प्रम्प्ट: महामारीको असर कम गर्न ५ चरणमा सङ्कट योजना कसरी बनाउन सक्छु?
> LLM को जवाफ:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

यसले ५ चरण पहिचान गरेको छ, तर के यी सही हुन् भनेर निर्धारण गर्न सक्छौँ? LLM लाई प्रत्येक चरण व्याख्या गर्न भनौँ:

> प्रम्प्ट: पहिलो चरणलाई अझ विस्तृत रूपमा व्याख्या गर्नुहोस्। महामारीका जोखिमहरू के-के हुन्, विस्तृत रूपमा बताउनुहोस्।

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

यस बिन्दुमा, LLM सही छ भन्ने सुनिश्चित गर्न हामी पहिलो जोखिमलाई अझ विस्तृत रूपमा व्याख्या गर्न भन्छौँ र त्यो माथिको जवाफसँग मेल खान्छ भन्ने आशा गर्छौँ:

> प्रम्प्ट: महामारीमा सबैभन्दा ठूलो जोखिम कुन हो र किन?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> महामारीमा सबैभन्दा ठूला दुई जोखिम के हुन्?

```text
The two biggest risks are loss of life and loss of business.
```

यस बिन्दुमा, LLM को जवाफ सुसङ्गत छ र यसले “जीवन” र “व्यवसाय” लाई दुई प्रमुख जोखिमका रूपमा उल्लेख गर्छ। अब हामी अर्को चरणमा अघि बढ्न सक्छौँ र त्यसबारे पर्याप्त विश्वस्त हुन सक्छौँ। तर, हामीले LLM लाई अन्धाधुन्ध विश्वास गर्नु हुँदैन; सधैँ आउटपुटको प्रमाणीकरण गर्नुपर्छ।

## आउटपुटमा विविधता ल्याउनुहोस्

LLM हरू स्वभावैले अनिर्धारित हुन्छन्, अर्थात् एउटै प्रम्प्ट चलाउँदा हरेक पटक फरक नतिजा पाउनुहुन्छ। उदाहरणका लागि, निम्न प्रम्प्ट प्रयोग गरेर हेर्नुहोस्:

> “Python Web API का लागि कोड बनाउनुहोस्”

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

उही प्रम्प्ट फेरि चलाउँदा अलि फरक जवाफ प्राप्त हुन्छ:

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

> त्यसो भए आउटपुटमा विविधता आउनु समस्या हो?

तपाईं के गर्न खोज्दै हुनुहुन्छ भन्नेमा निर्भर गर्छ। तपाईंलाई निश्चित जवाफ चाहिएको हो भने यो समस्या हो। “भूगोलसम्बन्धी कुनै पनि ३ वटा प्रश्न बनाउनुहोस्” जस्तो फरक आउटपुट तपाईंलाई ठीक लाग्छ भने समस्या होइन।

### आउटपुटमा विविधता ल्याउन तापक्रम प्रयोग गर्ने

ठीक छ, हामीले आउटपुटलाई थप अनुमानयोग्य, अर्थात् थप निश्चित बनाउने निर्णय गर्‍यौँ। त्यो कसरी गर्ने?

तापक्रम ० र १ बीचको मान हो; ० सबैभन्दा निश्चित हुन्छ र १ मा सबैभन्दा धेरै विविधता हुन्छ। पूर्वनिर्धारित मान ०.७ हो। तापक्रम ०.१ मा राखेर एउटै प्रम्प्ट दुई पटक चलाउँदा के हुन्छ हेरौँ:

> “Python Web API का लागि कोड बनाउनुहोस्”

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

प्रम्प्ट फेरि चलाउँदा यस्तो नतिजा प्राप्त हुन्छ:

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

यी दुई आउटपुटबीच निकै सानो फरक मात्र छ। अब यसको उल्टो गरेर तापक्रम ०.९ मा राखौँ:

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

र तापक्रमको मान ०.९ राखेर दोस्रो प्रयास:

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

देख्नुभएझैँ, नतिजाहरूमा योभन्दा बढी विविधता हुनै सक्दैन।

> ध्यान दिनुहोस्, आउटपुटमा विविधता ल्याउन तपाईंले परिवर्तन गर्न सक्ने अन्य प्यारामिटरहरू पनि छन्, जस्तै top-k, top-p, repetition penalty, length penalty र diversity penalty; तर यी यस पाठ्यक्रमको दायराभन्दा बाहिर छन्।

## राम्रो अभ्यासहरू

तपाईंले आफूले चाहेको कुरा प्राप्त गर्न प्रयास गर्दा अपनाउन सक्ने धेरै अभ्यासहरू छन्। प्रॉम्प्टिङको प्रयोग बढ्दै जाँदा तपाईंले आफ्नो शैली आफैँ पत्ता लगाउनुहुनेछ।

हामीले समेटेका प्रविधिहरूका अतिरिक्त, LLM लाई प्रॉम्प्ट गर्दा विचार गर्नुपर्ने केही राम्रा अभ्यासहरू पनि छन्।

विचार गर्नुपर्ने केही राम्रा अभ्यासहरू यहाँ छन्:

- **सन्दर्भ स्पष्ट पार्नुहोस्**. सन्दर्भ महत्त्वपूर्ण हुन्छ। क्षेत्र, विषय आदि जति धेरै स्पष्ट पार्न सक्नुहुन्छ, त्यति नै राम्रो हुन्छ।
- आउटपुट सीमित गर्नुहोस्। तपाईंलाई वस्तुहरूको निश्चित सङ्ख्या वा निश्चित लम्बाइ चाहिएको छ भने त्यो स्पष्ट पार्नुहोस्।
- **के चाहनुहुन्छ र कसरी चाहनुहुन्छ, दुवै स्पष्ट पार्नुहोस्**. तपाईंलाई के चाहिएको हो र कसरी चाहिएको हो, दुवै उल्लेख गर्न नबिर्सनुहोस्। उदाहरणका लागि, “products र customers का routes भएको Python Web API बनाउनुहोस् र यसलाई ३ वटा फाइलमा विभाजन गर्नुहोस्।”
- **टेम्प्लेट प्रयोग गर्नुहोस्**. धेरैजसो अवस्थामा, तपाईं आफ्नै कम्पनीको डेटा राखेर प्रॉम्प्टलाई थप सान्दर्भिक बनाउन चाहनुहुन्छ। यसका लागि टेम्प्लेट प्रयोग गर्नुहोस्। टेम्प्लेटमा चरहरू राख्न सकिन्छ, जसलाई तपाईं वास्तविक डेटाले प्रतिस्थापन गर्नुहुन्छ।
- **हिज्जे सही राख्नुहोस्**. LLM ले तपाईंलाई सही जवाफ दिन सक्छ, तर हिज्जे सही राख्नुभयो भने अझ राम्रो जवाफ पाउनुहुनेछ।

## असाइनमेन्ट

रिपोजिटरीको मूल डाइरेक्टरीबाट Flask असाइनमेन्ट र सन्दर्भ समाधानका निर्भरताहरू स्थापना गर्नुहोस्।

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

रिपोजिटरीको मूल डाइरेक्टरीबाट स्टार्टर चलाउनुहोस्।

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flask प्रयोग गरेर साधारण API कसरी बनाउने भन्ने देखाउने Python कोड यहाँ छ:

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

कोड सुधार गर्न “self-refine” प्रविधि प्रयोग गर्नुहोस्। यसका लागि GitHub Copilot वा ChatGPT जस्ता AI सहायक प्रयोग गर्नुहोस्।

## समाधान

कोडमा उपयुक्त प्रॉम्प्टहरू थपेर असाइनमेन्ट समाधान गर्ने प्रयास गर्नुहोस्।

> [!TIP]
> यसलाई सुधार गर्न अनुरोध गर्ने प्रॉम्प्ट लेख्नुहोस्। सुधारहरूको सङ्ख्या सीमित गर्नु राम्रो हुन्छ। तपाईंले वास्तुकला, कार्यसम्पादन, सुरक्षा आदि कुनै निश्चित तरिकाले सुधार गर्न पनि अनुरोध गर्न सक्नुहुन्छ।

[समाधान](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

स्टार्टर सर्भर बन्द गरेपछि, उही Python वातावरण प्रयोग गरेर समाधान चलाउनुहोस्।

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ज्ञान जाँच

म किन chain-of-thought prompting प्रयोग गर्ने? मलाई १ वटा सही जवाफ र २ वटा गलत जवाफ देखाउनुहोस्।

1. LLM लाई समस्या कसरी समाधान गर्ने भनेर सिकाउन।
1. B, LLM लाई कोडका त्रुटिहरू पत्ता लगाउन सिकाउन।
1. C, LLM लाई विभिन्न समाधानहरू प्रस्तुत गर्न निर्देशन दिन।

A: 1, किनकि chain-of-thought भनेको चरणहरूको शृङ्खला, साथै मिल्दोजुल्दो समस्याहरू र तिनलाई समाधान गर्ने तरिका उपलब्ध गराएर LLM लाई समस्या कसरी समाधान गर्ने भनेर देखाउनु हो।

## 🚀 चुनौती

तपाईंले भर्खरै असाइनमेन्टमा self-refine प्रविधि प्रयोग गर्नुभयो। आफूले बनाएको कुनै पनि प्रोग्राम छान्नुहोस् र त्यसमा के-कस्ता सुधार गर्न चाहनुहुन्छ विचार गर्नुहोस्। त्यसपछि प्रस्तावित परिवर्तनहरू लागू गर्न self-refine प्रविधि प्रयोग गर्नुहोस्। नतिजा कस्तो लाग्यो—राम्रो कि नराम्रो?

## शानदार काम! आफ्नो सिकाइ जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो [Generative AI Learning संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेर्नुहोस् र Generative AI सम्बन्धी आफ्नो ज्ञान अझ बढाउनुहोस्!

पाठ ६ मा जानुहोस्, जहाँ हामी [पाठ उत्पादन गर्ने एपहरू बनाएर](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->