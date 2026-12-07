# उन्नत प्रॉम्प्टहरू सिर्जना गर्दै

[![Creating Advanced Prompts](../../../translated_images/ne/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

आउनुहोस् अघिल्लो अध्यायबाट केही सिकाइहरू पुनरावलोकन गरौं:

> प्रॉम्प्ट _इन्जिनियरिङ_ त्यो प्रक्रिया हो जसबाट हामी **मोडेललाई बढी सान्दर्भिक प्रतिक्रियातर्फ मार्गनिर्देशन गर्छौं** उपयोगी निर्देशन वा सन्दर्भ प्रदान गरेर।

प्रॉम्प्ट लेख्न दुई चरणहरू पनि छन्: सान्दर्भिक सन्दर्भ प्रदान गरेर प्रॉम्प्ट बनाउने, र _अनुकूलन_, जसले कसरी बिस्तारै प्रॉम्प्ट सुधार गर्ने हो।

यस बिन्दुमा, हामीसँग प्रॉम्प्ट कसरी लेख्ने बारे आधारभूत बुझाइ छ, तर हामीलाई अझ गहिरो जान आवश्यक छ। यस अध्यायमा, तपाईं विभिन्न प्रॉम्प्टहरू प्रयास गर्ने बाट प्रॉम्प्टहरू किन फरक हुन्छन् भन्ने बुझ्न जानुहुनेछ। तपाईं कसरी कुनै पनि LLMमा लागू गर्न सकिने आधारभूत प्रविधिहरू अनुसरण गर्दै प्रॉम्प्ट निर्माण गर्ने सिक्नुहुनेछ।

## परिचय

यस अध्यायमा, हामी निम्न विषयहरू कभर गर्नेछौं:

- प्रॉम्प्ट इन्जिनियरिङको आफ्नो ज्ञान फराकिलो बनाउने विभिन्न प्रविधिहरू प्रॉम्प्टहरूमा लागू गरेर।
- आउटपुट फरक बनाउन प्रॉम्प्टहरू कसरी कन्फिगर गर्ने।

## सिकाइका लक्ष्यहरू

यो पाठ पूरा गरेपछि, तपाईं सक्षम हुनुहुनेछ:

- प्रॉम्प्ट इन्जिनियरिङका प्रविधिहरू लागू गर्ने जसले प्रॉम्प्टको परिणाम सुधार्छ।
- वा त फरक-फरक वा निर्धारणात्मक प्रकारका प्रॉम्प्टिङ गर्ने।

## प्रॉम्प्ट इन्जिनियरिङ

प्रॉम्प्ट इन्जिनियरिङ भनेको त्यस्ता प्रॉम्प्टहरू सिर्जना गर्ने प्रक्रिया हो जुन इच्छित परिणाम दिनेछ। प्रॉम्प्ट इन्जिनियरिङ केवल टेक्स्ट प्रॉम्प्ट लेख्ने भन्दा बढी हो। यो कुनै इन्जिनियरिङ अनुशासन होइन, यो केही प्रविधिहरूको सेट हो जुन तपाईंले इच्छित परिणाम प्राप्त गर्न लागू गर्न सक्नुहुन्छ।

### प्रॉम्प्टको उदाहरण

यस्तो आधारभूत प्रॉम्प्ट लिनुहोस्:

> भौगोलिक विषयमा १० प्रश्नहरू उत्पादन गर्नुहोस्।

यस प्रॉम्प्टमा, तपाईं वास्तवमा विभिन्न प्रॉम्प्ट प्रविधिहरू लागू गर्दै हुनुहुन्छ।

यसलाई विश्लेषण गरौं।

- **सन्दर्भ**, तपाईंले "भूगोल" सम्बन्धी हुनुपर्ने निर्दिष्ट गर्नु भएको छ।
- **आउटपुट सिमा** , तपाईंले १० भन्दा बढी प्रश्न नचाहनु भएको छ।

### साधारण प्रॉम्प्टिङका सीमाहरू

तपाईंले इच्छित परिणाम पाउनु वा नपाउनु हुन सक्छ। तपाईंले प्रश्नहरू प्राप्त गर्नुहुनेछ, तर भूगोल ठूलो विषय हो र तपाईंले चाहेको नपाउन सक्नुहुन्छ यसका निम्न कारणहरूका लागि:

- **ठूलो विषय**, तपाईंलाई थाहा छैन के यो देशहरू, राजधानीहरू, नदीहरू आदि सम्बन्धी हुनेछ।
- **ढाँचा**, के तपाईं चाहनुहुन्छ प्रश्न निश्चित विधिमा तयार होस् भने?

जस्तो तपाईं देख्न सक्नुहुन्छ, प्रॉम्प्ट सिर्जना गर्दा धेरै कुरा विचार गर्नुपर्छ।

अहिलेसम्म हामीले साधारण प्रॉम्प्ट उदाहरण देख्यौं, तर उत्पादनशील AI धेरै भूमिका र उद्योगहरूमा मानिसहरूलाई सहयोग गर्न सक्षम छ। अब केही आधारभूत प्रविधिहरू अन्वेषण गरौं।

### प्रॉम्प्टिङका प्रविधिहरू

पहिले, हामी बुझ्नुपर्छ कि प्रॉम्प्टिङ LLM को _उदाउँदो_ गुण हो जसको अर्थ यो मोडेलभित्र निर्मित सुविधा होइन तर हामीले मोडेल प्रयोग गर्दा पत्ता लगाउने कुरा हो।

केही आधारभूत प्रविधिहरू छन् जसलाई हामी LLM प्रॉम्प्ट गर्न प्रयोग गर्न सक्छौं। यीलाई अन्वेषण गरौं।

- **शुन्य-शट प्रॉम्प्टिङ**, यो प्रॉम्प्टिङको सबैभन्दा आधारभूत रूप हो। यो एकल प्रॉम्प्ट हो जुन LLM लाई यसको प्रशिक्षण डाटाबाट प्रतिध्वनित प्रतिक्रिया चाहिन्छ।
- **थोरै-शट प्रॉम्प्टिङ**, यस प्रकारको प्रॉम्प्टले LLM लाई १ वा बढी उदाहरणहरू प्रदान गरेर यसको प्रतिक्रिया उत्पन्न गर्न मार्गदर्शन गर्छ।
- **चेन-अप्चार**, यसले LLM लाई कसरी कुनै समस्या चरणहरूमा विभाजन गर्ने भनी बताउँछ।
- **उत्पन्न ज्ञान**, प्रॉम्प्टको प्रतिक्रिया सुधार्न तपाईंले उत्पन्न गरेका तथ्यहरू वा ज्ञान थप्न सक्नुहुन्छ।
- **कमदेखि धेरै**, चेन-अप्चार जस्तै, यो प्रविधि समस्या चरणहरूमा विभाजन गर्ने र ती चरणहरू क्रमबद्ध रूपमा गर्न आग्रह गर्ने हो।
- **स्वयं-सुधार**, यस प्रविधि अन्तर्गत LLM को उत्पादनको आलोचना गरेर त्यसलाई सुधार्न अनुरोध गरिन्छ।
- **मैएउटिक प्रॉम्प्टिङ**। तपाईं चाहनुहुन्छ LLM को जवाफ सही होस् र यसलाई जवाफका विभिन्न भागहरू स्पष्ट गर्न भन्नुहोस्। यो स्वयं-सुधारको एक रूप हो।

### शुन्य-शट प्रॉम्प्टिङ

यो प्रकारको प्रॉम्प्टिङ धेरै सरल छ, यो एकल प्रॉम्प्ट हुन्छ। सम्भवतः तपाईं त्यही प्रयोग गर्दै हुनुहुन्छ जस्तै तपाईं LLM सिक्दै हुनुहुन्छ। यहाँ उदाहरण छ:

- प्रॉम्प्ट: "अल्जेब्रा के हो?"
- उत्तर: "अल्जेब्रा गणितको शाखा हो जसले गणितीय चिन्हहरू र ती चिन्हहरूलाई कसरी हेरचाह गर्ने नियमहरूको अध्यन्न गर्छ।"

### थोरै-शट प्रॉम्प्टिङ

यो प्रकारको प्रॉम्प्टले मोडेललाई अनुरोधसँगै केही उदाहरणहरू प्रदान गरेर मद्दत गर्छ। यो एकल प्रॉम्प्ट हो जसमा अतिरिक्त कार्य-विशेष डाटा हुन्छ। उदाहरण यहाँ छ:

- प्रॉम्प्ट: "शेक्सपियरको शैलीमा कविता लेख्नुहोस्। यहाँ केही शेक्सपियरियन सोननेटहरू छन्:
  सोननेट १८: 'के म तपाईंलाई गर्मीयामको दिनसँग तुलना गरूँ? तपाईं बढी सुन्दर र मधुर हुनुहुन्छ...'
  सोननेट ११६: 'साँचो मस्तिष्कहरूको विवाहमा बाधा नआओस्। माया त्यो होइन जुन परिवर्तन देख्दा बदलिन्छ...'
  सोननेट १३२: 'म तिमीलाई माया गर्छु, र तिनीहरू पनि, मलाई करुणा गरेर तिमीले मेरो मन पीडित पार्छौ,...'
  अब, चन्द्रमाको सौन्दर्य बारे सोननेट लेख्नुहोस्।"
- उत्तर: "आकाशमा चन्द्रमा मृदु प्रकाशमा चम्कन्छ, चाँदी चम्किलो कि जसले आफ्नो कोमल अनुग्रह फैलाउँछ,..."

उदाहरणहरूले LLM लाई प्रसंग, ढाँचा वा शैली दिन्छन् जसले चाहिएको आउटपुटलाई बुझ्न मद्दत गर्छ र थप सही र सान्दर्भिक प्रतिक्रिया उत्पादन गर्न सक्षम बनाउँछ।

### चेन-अप्चार

चेन-अप्चार धेरै रोचक प्रविधि हो किनकि यो LLM लाई चरणबद्ध रूपमा लैजान्छ। विचार यो हो कि LLM लाई यस्तो निर्देश दिइन्छ जसले यसलाई कुनै कुरा कसरी गर्ने जान्न सहयोग मिल्छ। तलको उदाहरण सोच्नुहोस्, चेन-अप्चारको साथ र बिना:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM ले ५ जवाफ दिन्छ, जुन गलत हो। सही उत्तर १ अप्पल हो, जाँचेको हिसाबले (५ -3 -2 + १ = १)।

हामी LLM लाई यो ठिक तरिकाले गर्न कसरी सिकाऊँ?

आउनुहोस् चेन-अप्चार प्रयास गरौं। चेन-अप्चार लागू गर्न अर्थ छ:

१। LLM लाई समान उदाहरण दिनुहोस्।
१। हिसाब देखाउनुहोस् र कसरी सही हिसाब गर्ने भनेर देखाउनुहोस्।
१। मूल प्रॉम्प्ट प्रदान गर्नुहोस्।

यहाँ कसरी:

- प्रॉम्प्ट: "लिसाले ७ वटा स्याउ छ, १ स्याउ फ्याँकिन्छ, ४ स्याउ बार्टलाई दिन्छ र बार्टले एउटा फिर्ता दिन्छ:
  ७ -१ = ६
  ६ -४ = २
  २ +१ = ३  
  एलिसालाई ५ स्याउ छ, ३ फ्याँकिन्छ, २ बोबलाई दिन्छ र बोबले एउटा फिर्ता दिन्छ, एलिसासँग कति स्याउ छ?"
  उत्तर: १

हामी कसरी धेरै लामो प्रॉम्प्टहरू लेख्छौं अर्को उदाहरण, हिसाब सहित र त्यसपछि मूल प्रॉम्प्ट राखेर सही उत्तर १ सम्म पुग्छौं।

तपाईं देख्न सक्नुहुन्छ चेन-अप्चार धेरै शक्तिशाली प्रविधि हो।

### उत्पन्न ज्ञान

धेरै पटक जब तपाईं प्रॉम्प्ट बनाउँदै हुनुहुन्छ तपाईं आफ्नै कम्पनीको डाटा प्रयोग गर्न चाहनुहुन्छ। प्रॉम्प्टको एक भाग कम्पनीबाट र अर्का भाग वास्तविक प्रॉम्प्ट जुन तपाईं इच्छुक हुनुहुन्छ भनेर हुनु पर्छ।

उदाहरणको रूपमा, यदि तपाईं बीमा व्यवसायमा हुनुहुन्छ भने तपाईंको प्रॉम्प्ट यस्तो देखिन सक्छ:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

माथि, तपाईंले कसरी टेम्प्लेट प्रयोग गरेर प्रॉम्प्ट निर्माण गरिएको देख्नुहुन्छ। टेम्प्लेटमा कतिपय भेरिएबलहरू छन्, जुन `{{variable}}` द्वारा जनाइएको छ, जसलाई कम्पनी API बाट वास्तविक मानले प्रतिस्थापन गरिनेछ।

यहाँ एउटा उदाहरण छ जसरी प्रॉम्प्ट भेरिएबलहरू प्रतिस्थापनपछि देखिन सक्छ:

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

LLM मा यो प्रॉम्प्ट पठाउँदा यस्तो प्रतिक्रिया आउँछ:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

तपाईंले देख्न सक्नुहुन्छ, यो जीवन बीमाको सुझाव पनि दिन्छ जुन दिनु हुँदैन। यो नतिजाले संकेत दिन्छ कि हामीलाई प्रॉम्प्ट अनुकूलन गर्न आवश्यक छ स्पष्ट गर्न कि के के अनुमति छ। केही _Trial and error_ पछि हामीले तलको प्रॉम्प्टमा पुग्यौं:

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

कसरी _प्रकार_ र _लागत_ थप्नु र _प्रतिबन्ध_ शब्द प्रयोग गर्दा LLM लाई बुझ्न मद्दत गर्छ के हामी चाहन्छौं।

अहिले हामीले यस्तो प्रतिक्रिया पाउँछौं:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

यस उदाहरणले देखाउन खोजेको विषय यो हो कि आधारभूत प्रविधि जस्तै _उत्पन्न ज्ञान_ प्रयोग गर्दा पनि हामीले प्रायः प्रॉम्प्ट अनुकूलन गर्न आवश्यक पर्छ इच्छित परिणाम पाउन।

### कमदेखि धेरै

कमदेखि धेरै प्रॉम्प्टिङको विचार ठूलो समस्यालाई साना उप-समस्याहरूमा विभाजन गर्ने हो। यसले LLM लाई ठूलो समस्या कसरी "विजय" गर्ने भन्ने मार्गनिर्देशन गर्न मद्दत गर्छ। राम्रो उदाहरण डाटा साइन्सको हुन सक्छ जहाँ तपाईं LLM लाई यसरी समस्या विभाजन गर्न भन्न सक्नुहुन्छ:

> प्रॉम्प्ट: ५ चरणमा डाटा साइन्स कसरी गर्ने?

तपाईंको AI सहायक यसरी जवाफ दिन्छ:

१। डाटा सङ्कलन गर्नुहोस्
१। डाटा सफा गर्नुहोस्
१। डाटा विश्लेषण गर्नुहोस्
१। डाटा प्रक्षेपण गर्नुहोस्
१। डाटा प्रस्तुत गर्नुहोस्

### स्वयं सुधार, नतिजाको आलोचना

उत्पादनशील AI र LLM मा तपाईंले नतिजामा भरोसा गर्न सक्नुहुन्न। तपाईंले यसलाई प्रमाणित गर्नै पर्छ। आखिर, LLM केवल अर्को सम्भावित कुरा भन्न खोज्छ, सत्य होइन। त्यसैले राम्रो विचार हो LLM लाई आफ्नै आलोचना गर्न भन्नु, जसले स्वयं-सुधार प्रविधिमा पुर्‍याउँछ।

यसले यसरी काम गर्छ:

१। प्रारम्भिक प्रॉम्प्टले LLM लाई समस्या समाधान गर्न भन्नुहोस्
१। LLM जवाफ दिन्छ
१। तपाईं जवाफको आलोचना गर्नुहुन्छ र AI लाई सुधार गर्न भन्नुहुन्छ
१। LLM पुनः जवाफ दिन्छ, आलोचनालाई ध्यानमा राख्दै र समाधान सुझाउँछ

तपाईं यो प्रक्रिया धेरै पटक दोहोर्याउन सक्नुहुन्छ।

यो प्रविधि प्रयोग गरेर उदाहरण यहाँ छ:

> प्रॉम्प्ट: "Python वेब API सिर्जना गर्नुहोस् जसमा routes products र customers छन्"

AI जवाफ:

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

> प्रॉम्प्ट: माथिको कोडमा ३ सुधारहरूको सुझाव दिनुहोस्

AI जवाफ:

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

तपाईं देख्न सक्नुहुन्छ माथिको AI प्रतिक्रिया पहिलो सुझाव गरिएको कोडलाई सुधार्दैछ पहिलो जवाफको आलोचनाको कारण।

### मैएउटिक प्रॉम्प्टिङ

मैएउटिक प्रॉम्प्टिङ स्वयं-सुधार जस्तै छ तर यो LLM लाई आफूलाई स्पष्ट गर्न भन्नेबारे बढी हो। लक्ष्य LLM को जवाफमा विरोधाभास कम गर्नु हो ताकि सही उत्तरमा पुग्न सकियोस्। यो कार्यप्रवाह यसरी हो:

१। प्रश्नको जवाफ दिन LLM लाई भनौं
१। उत्तरका प्रत्येक भागलाई गहिराइमा व्याख्या गर्न LLM लाई भनौं
१। यदि विरोधाभास छ भने, विरोधाभासी भागहरू अस्वीकार गरौं

२ र ३ दोहोर्याउँदै सबै भागहरू पुगेको र उत्तरसँग सन्तुष्ट हुँदा सम्म।

उदाहरण प्रॉम्प्ट यस्तो छ:

> प्रॉम्प्ट: महामारीलाई न्यूनीकरण गर्न ५ चरणमा संकट योजना कसरी तयार गर्ने?
> LLM को जवाफ:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

यसले ५ चरणहरू पहिचान गरेको छ, तर के यो सही हो? हामी प्रत्येक चरण व्याख्या गर्न LLM लाई भनौं:

> प्रॉम्प्ट: पहिलो चरण विस्तारमा व्याख्या गर्नुहोस्, महामारीसँगै जोखिमहरू के के छन्?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

यस बिन्दुमा, हामी सुनिश्चित गर्न चाहन्छौं कि LLM सही छ त्यसैले पहिलो जोखिम विस्तारमा व्याख्या गर्न भन्छौं र आशा गर्छौं माथिको उत्तरसँग मेल खान्छ:

> प्रॉम्प्ट: महामारीमा सबैभन्दा ठूलो जोखिम के हो र किन?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> महामारीमा दुई सबैभन्दा ठूलो जोखिम के के छन्?

```text
The two biggest risks are loss of life and loss of business.
```

यस बिन्दुमा, LLM सुसंगत छ र "जीवन" र "व्यापार" लाई शीर्ष दुई जोखिमको रूपमा उल्लेख गर्छ। अब हामी अर्को चरणमा जान सक्छौं र विश्वास महसुस गर्न सक्छौं। तर हामीले LLM लाई अन्धो भएर विश्वास गर्नु हुँदैन, सधैं नतिजा प्रमाणित गर्नुपर्छ।

## आफ्नो आउटपुट फरक पार्नुहोस्

LLM हरु स्वभावमा अनिश्चयात्मक छन्, यसको अर्थ तपाईंले एउटै प्रॉम्प्ट चलाउँदा फरक-फरक नतिजा पाउनु हुनेछ। यो प्रॉम्प्ट प्रयास गर्नुहोस्:

> "Python वेब API कोड उत्पादन गर्नुहोस्"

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

एउटै प्रॉम्प्ट फेरि चलाउँदा थोरै फरक प्रतिक्रिया प्राप्त हुन्छ:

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

> के फरक-फरक आउटपुट समस्या हो?

तपाईं के गर्न खोज्दै हुनुहुन्छमा निर्भर गर्छ। यदि तपाईं निश्चित प्रतिक्रिया चाहनुहुन्छ भने यो समस्या हो। यदि तपाईंलाई फरक-फरक प्रतिक्रिया ठीक छ जस्तै "भूगोलका कुनै पनि ३ प्रश्नहरू सिर्जना गर्नुहोस्", भने यो समस्या होइन।

### आउटपुट फरक बनाउन तापक्रम प्रयोग गर्दै

ठिक छ, हामीले सीमित र बढी निर्धारणात्मक आउटपुट चाहन्छौं भनेर निर्णय गर्यौं। यो कसरी गर्ने?

तापक्रम ० देखि १ को मान हो, जहाँ ० सबैभन्दा निर्धारणात्मक र १ सबैभन्दा फरक फरक हुन्छ। डिफल्ट मान ०.७ हो। तापक्रम ०.१ मा सेट गरेर एउटै प्रॉम्प्ट दुई पल्ट चलाउँदा के हुन्छ हेर्नुहोस्:

> "Python वेब API कोड उत्पादन गर्नुहोस्"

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

फेरि प्रॉम्प्ट चलाउँदा यस्तो नतिजा आउँछ:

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

यी दुई नतिजा बीच सानो मात्र फरक छ। अब विपरीत गरौं, तापक्रम ०.९ मा सेट गरौं:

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

र तापक्रम ०.९ मा दोस्रो प्रयास यस्तो छ:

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

तपाईं देख्न सक्नुहुन्छ, नतिजाहरू धेरै फरक-फरक छन्।

> नोट गर्नुहोस्, तपाईं आउटपुट फरक बनाउन थप प्यारामिटरहरू परिवर्तन गर्न सक्नुहुन्छ जस्तै top-k, top-p, repetition penalty, length penalty, र diversity penalty तर ती यस पाठ्यक्रमको क्षेत्र बाहिर छन्।

## राम्रो अभ्यासहरू

तपाईले चाहेको प्राप्त गर्न प्रयास गर्न सक्ने धेरै अभ्यासहरू छन्। तपाईंले प्रोत्साहन अधिक र अधिक प्रयोग गर्दा तपाईं आफ्नो शैली पत्ता लगाउनुहुनेछ।

हामीले समेटेका प्रविधिहरू बाहेक, LLM लाई प्रম्ट गर्दा विचार गर्न केहि राम्रो अभ्यासहरू छन्।

विचार गर्नका लागि केहि राम्रो अभ्यासहरू यहाँ छन्:

- **सन्दर्भ निर्दिष्ट गर्नुहोस्**। सन्दर्भ महत्त्वपूर्ण छ, तपाईंले डोमेन, विषय आदि जति धेरै निर्दिष्ट गर्न सक्नुहुन्छ उत्तम हुन्छ।
- आउटपुट सीमित गर्नुहोस्। यदि तपाईं निश्चित संख्या वा निश्चित लम्बाइ चाहनुहुन्छ भने, त्यो निर्दिष्ट गर्नुहोस्।
- **के चाहिन्छ र कसरी चाहिन्छ दुवै निर्दिष्ट गर्नुहोस्**। के चाहिन्छ र कसरी चाहिन्छ दुबै उल्लेख गर्न याद गर्नुहोस्, जस्तै "routes products र customers सहित Python Web API सिर्जना गर्नुहोस्, यसलाई ३ फाइलमा विभाजन गर्नुहोस्"।
- **टेम्प्लेटहरू प्रयोग गर्नुहोस्**। प्रायः तपाईं आफ्ना कम्पनीको डाटासँग आफ्नो प्रॉम्प्टहरू समृद्ध बनाउन चाहानुहुन्छ। यसका लागि टेम्प्लेटहरू प्रयोग गर्नुहोस्। टेम्प्लेटमा तपाईंले वास्तविक डाटासँग प्रतिस्थापन गर्ने भेरिएबलहरू हुन सक्छन्।
- **सही वर्तनी प्रयोग गर्नुहोस्**। LLMs ले तपाईंलाई सही प्रतिक्रिया दिन सक्छन्, तर यदि तपाईंले सही वर्तनी प्रयोग गर्नुभयो भने, तपाईंलाई अझ राम्रो प्रतिक्रिया प्राप्त हुनेछ।

## असाइनमेन्ट

रिपोजिटरी मूलबाट Flask असाइनमेन्ट र सन्दर्भ समाधानका लागि निर्भरताहरू स्थापना गर्नुहोस्।

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

रिपोजिटरी मूलबाट स्टाटर चलाउनुहोस्।

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

यहाँ Python कोड छ जसले Flask प्रयोग गरी सरल API कसरी बनाउने देखाउँछ:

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

GitHub Copilot वा ChatGPT जस्ता AI सहयोगी प्रयोग गर्नुहोस् र कोड सुधार गर्न "सेल्फ-रिफाइन" प्रविधि लागू गर्नुहोस्।

## समाधान

कृपया कोडमा उचित प्रॉम्प्टहरू थपेर असाइनमेन्ट समाधान गर्ने प्रयास गर्नुहोस्।

> [!TIP]
> सुधार गर्न प्रॉम्प्ट पारफ्रेज गर्नुहोस्, कति सुधारहरू चाहिन्छ सीमित गर्नु राम्रो विचार हो। तपाईं विशेष रूपमा कसरी सुधार गर्न चाहानुहुन्छ जस्तै वास्तुकला, प्रदर्शन, सुरक्षा आदि पनि सोध्न सक्नुहुन्छ।

[समाधान](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

स्टाटर सर्भर रोकिसकेपछि, उही Python वातावरण प्रयोग गरी समाधान चलाउनुहोस्।

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ज्ञान जाँच

म किन chain-of-thought prompting प्रयोग गर्ने? मलाई १ सही प्रतिक्रिया र २ गलत प्रतिक्रियाहरू देखाउनुहोस्।

१। LLM लाई समस्या समाधान गर्न सिकाउन।
१। B, LLM लाई कोडका त्रुटि फेला पार्न सिकाउन।
१। C, LLM लाई विभिन्न समाधानहरू सोच्न निर्देशन दिन।

A: १, किनभने chain-of-thought भनेको LLM लाई समस्या कसरी समाधान गर्ने देखाउने हो, यसले कदमहरूको श्रृंखला, समान समस्याहरू र तिनलाई कसरी समाधान गरियो बताउँछ।

## 🚀 चुनौती

तपाईंले असाइनमेन्टमा सेल्फ-रिफाइन प्रविधि उपयोग गर्नुभएको छ। तपाईंले बनाउनु भएको कुनै पनि प्रोग्राममा कस्ता सुधारहरू लागू गर्ने सोचेको हुनुहुन्छ विचार गर्नुहोस्। अब प्रस्तावित परिवर्तनहरू लागू गर्न सेल्फ-रिफाइन प्रविधि प्रयोग गर्नुहोस्। तपाईंको सोच अनुसार नतिजा राम्रो भयो वा नराम्रो?

## उत्कृष्ट काम! आफ्नो सिकाइ जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) मा हेर्नुहोस् र तपाईंको Generative AI ज्ञान अझ उचाइमा पुर्याउन जारी राख्नुहोस्!

पाठ ६ तर्फ जानुहोस् जहाँ हामीले प्रॉम्प्ट इन्जिनियरिङको हाम्रो ज्ञानलाई लागू गर्नेछौं [टेक्स्ट जेनेरेशन अनुप्रयोगहरू बनाउँदै](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->