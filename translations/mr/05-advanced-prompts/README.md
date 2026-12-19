# प्रगत प्रॉम्प्ट तयार करणे

[![प्रगत प्रॉम्प्ट तयार करणे](../../../translated_images/mr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

मागील प्रकरणातील काही शिकवणींचा आढावा घेऊया:

> प्रॉम्प्ट _अभियांत्रिकी_ ही अशी प्रक्रिया आहे ज्याद्वारे आपण **अधिक उपयुक्त प्रतिसादांकडे मॉडेलला मार्गदर्शित करतो** अधिक उपयुक्त सूचना किंवा संदर्भ देऊन.

प्रॉम्प्ट लिहिण्याच्या दोन पायऱ्या आहेत: संबंधित संदर्भ देऊन प्रॉम्प्ट तयार करणे आणि _अनुकूलन_, प्रॉम्प्टमध्ये हळूहळू सुधारणा कशी करायची ते.

या टप्प्यावर, प्रॉम्प्ट कसे लिहायचे याची आपल्याला प्राथमिक समज आहे, पण आपल्याला अधिक खोलवर जाण्याची गरज आहे. या प्रकरणात, तुम्ही विविध प्रॉम्प्ट वापरून पाहण्यापासून ते एक प्रॉम्प्ट दुसऱ्यापेक्षा चांगला का आहे हे समजून घेण्यापर्यंतचा प्रवास कराल. कोणत्याही LLM ला लागू करता येतील अशा काही मूलभूत तंत्रांचा वापर करून प्रॉम्प्ट कसे तयार करायचे ते शिकाल.

## परिचय

या प्रकरणात आपण पुढील विषयांचा आढावा घेऊ:

- तुमच्या प्रॉम्प्टमध्ये वेगवेगळी तंत्रे लागू करून प्रॉम्प्ट अभियांत्रिकीचे ज्ञान वाढवा.
- आउटपुटमध्ये विविधता आणण्यासाठी तुमचे प्रॉम्प्ट कॉन्फिगर करा.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:

- तुमच्या प्रॉम्प्टचे परिणाम सुधारणारी प्रॉम्प्ट अभियांत्रिकी तंत्रे लागू करणे.
- विविधतापूर्ण किंवा निर्धारक प्रॉम्प्टिंग करणे.

## प्रॉम्प्ट अभियांत्रिकी

प्रॉम्प्ट अभियांत्रिकी ही इच्छित परिणाम देणारे प्रॉम्प्ट तयार करण्याची प्रक्रिया आहे. प्रॉम्प्ट अभियांत्रिकी म्हणजे केवळ मजकूर प्रॉम्प्ट लिहिणे नव्हे. हे अभियांत्रिकीचे शास्त्र नसून, इच्छित परिणाम मिळवण्यासाठी वापरता येणाऱ्या तंत्रांचा संच आहे.

### प्रॉम्प्टचे उदाहरण

या मूलभूत प्रॉम्प्टचे उदाहरण घेऊया:

> भूगोलावर १० प्रश्न तयार करा.

या प्रॉम्प्टमध्ये, तुम्ही प्रत्यक्षात वेगवेगळी प्रॉम्प्ट तंत्रे वापरत आहात.

हे उलगडून पाहूया.

- **संदर्भ**, तो भूगोलाबद्दल असावा, असे तुम्ही सांगता.
- **आउटपुट मर्यादित करणे**, तुम्हाला जास्तीत जास्त १० प्रश्न हवे आहेत.

### साध्या प्रॉम्प्टिंगच्या मर्यादा

तुम्हाला अपेक्षित परिणाम मिळेलही किंवा कदाचित मिळणार नाही. प्रश्न तयार होतील, पण भूगोल हा मोठा विषय आहे आणि पुढील कारणांमुळे तुम्हाला हवे तसे प्रश्न मिळतीलच असे नाही:

- **व्यापक विषय**, प्रश्न देश, राजधान्या, नद्या इत्यादींबद्दल असतील की नाही, हे तुम्हाला माहीत नसते.
- **स्वरूप**, तुम्हाला प्रश्न एका विशिष्ट स्वरूपात हवे असतील तर?

प्रॉम्प्ट तयार करताना विचारात घेण्यासारख्या अनेक गोष्टी आहेत, हे तुम्ही पाहू शकता.

आतापर्यंत आपण साध्या प्रॉम्प्टचे उदाहरण पाहिले, पण जनरेटिव्ह AI विविध भूमिका आणि उद्योगांतील लोकांना मदत करण्यासाठी याहून बरेच काही करू शकते. आता काही मूलभूत तंत्रे पाहूया.

### प्रॉम्प्टिंगची तंत्रे

सर्वप्रथम, प्रॉम्प्टिंग हा LLM चा एक _उद्भवणारा_ गुणधर्म आहे, हे समजून घेणे आवश्यक आहे. याचा अर्थ हे मॉडेलमध्ये आधीपासून समाविष्ट केलेले वैशिष्ट्य नसून, मॉडेल वापरताना आपल्याला सापडणारी गोष्ट आहे.

LLM ला प्रॉम्प्ट देण्यासाठी आपण काही मूलभूत तंत्रे वापरू शकतो. ती पाहूया.

- **झिरो-शॉट प्रॉम्प्टिंग**, हे प्रॉम्प्टिंगचे सर्वात मूलभूत स्वरूप आहे. LLM ला केवळ त्याच्या प्रशिक्षण डेटाच्या आधारे प्रतिसाद देण्याची विनंती करणारा हा एकच प्रॉम्प्ट असतो.
- **फ्यू-शॉट प्रॉम्प्टिंग**, या प्रकारच्या प्रॉम्प्टिंगमध्ये, प्रतिसाद तयार करताना आधार घेता येतील अशी एक किंवा अधिक उदाहरणे देऊन LLM ला मार्गदर्शन केले जाते.
- **विचारांची साखळी**, या प्रकारच्या प्रॉम्प्टिंगमध्ये, समस्या टप्प्यांमध्ये कशी विभागायची हे LLM ला सांगितले जाते.
- **निर्मित ज्ञान**, प्रॉम्प्टचा प्रतिसाद सुधारण्यासाठी, प्रॉम्प्टसोबत अतिरिक्त तयार केलेली तथ्ये किंवा ज्ञान देता येते.
- **सोप्यापासून कठीणाकडे**, विचारांच्या साखळीप्रमाणे, या तंत्रात समस्या टप्प्यांच्या मालिकेत विभागली जाते आणि मग ते टप्पे क्रमाने पूर्ण करण्यास सांगितले जाते.
- **स्वतःच सुधारणा**, या तंत्रात LLM च्या आउटपुटचे परीक्षण करून त्यात सुधारणा करण्यास सांगितले जाते.
- **माययूटिक प्रॉम्प्टिंग**. येथे LLM चे उत्तर योग्य आहे याची खात्री करणे आणि उत्तरातील विविध भागांचे स्पष्टीकरण मागणे हा उद्देश आहे. हे स्वतःच सुधारणा करण्याचे एक स्वरूप आहे.

### झिरो-शॉट प्रॉम्प्टिंग

प्रॉम्प्टिंगची ही शैली अतिशय सोपी असून, त्यात एकच प्रॉम्प्ट असतो. LLM बद्दल शिकायला सुरुवात करताना तुम्ही कदाचित हेच तंत्र वापरत असाल. उदाहरण पाहा:

- प्रॉम्प्ट: “बीजगणित म्हणजे काय?”
- उत्तर: “बीजगणित ही गणिताची एक शाखा आहे. ती गणिती चिन्हे आणि त्यांच्यावर क्रिया करण्याचे नियम यांचा अभ्यास करते.”

### फ्यू-शॉट प्रॉम्प्टिंग

विनंतीसोबत काही उदाहरणे देऊन प्रॉम्प्टिंगची ही शैली मॉडेलला मदत करते. यात कार्यविशिष्ट अतिरिक्त डेटा असलेला एकच प्रॉम्प्ट असतो. उदाहरण पाहा:

- प्रॉम्प्ट: “शेक्सपिअरच्या शैलीत एक कविता लिहा. शेक्सपिअरच्या सॉनेटची काही उदाहरणे येथे आहेत:
  सॉनेट १८: ‘तुझी तुलना उन्हाळ्याच्या दिवसाशी करू का? तू अधिक सुंदर आणि अधिक सौम्य आहेस...’
  सॉनेट ११६: ‘खऱ्या मनांच्या विवाहात मला अडथळे येऊ देऊ नका. बदल झाल्यावर बदलणारे प्रेम हे प्रेम नव्हे...’
  सॉनेट १३२: ‘तुझे डोळे मला प्रिय आहेत; माझी दया येऊन, तुझे हृदय तुझ्या तिरस्काराने मला कसे यातना देते हे त्यांना माहीत आहे...’
  आता चंद्राच्या सौंदर्यावर एक सॉनेट लिहा.”
- उत्तर: “आकाशात चंद्र हळुवार चमकतो, रुपेरी प्रकाशात त्याची सौम्य छटा पसरते...”

उदाहरणांमुळे इच्छित आउटपुटचा संदर्भ, स्वरूप किंवा शैली LLM ला कळते. त्यामुळे मॉडेलला विशिष्ट कार्य समजण्यास आणि अधिक अचूक व संबंधित प्रतिसाद तयार करण्यास मदत होते.

### विचारांची साखळी

विचारांची साखळी हे एक अतिशय रंजक तंत्र आहे, कारण यात LLM ला टप्प्याटप्प्याने पुढे नेले जाते. LLM ला एखादी गोष्ट कशी करायची हे समजेल अशा प्रकारे सूचना देणे, ही यामागची कल्पना आहे. विचारांची साखळी वापरून आणि न वापरता दिलेली पुढील उदाहरणे पाहा:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM चे उत्तर ५ येते, जे चुकीचे आहे. गणनेनुसार योग्य उत्तर १ सफरचंद आहे (5 -3 -2 + 1 = 1).

मग LLM ला हे योग्यरीत्या कसे शिकवता येईल?

विचारांची साखळी वापरून पाहूया. हे तंत्र वापरणे म्हणजे:

1. LLM ला तत्सम उदाहरण द्या.
1. गणना दाखवा आणि ती योग्यरीत्या कशी करायची ते समजावून सांगा.
1. मूळ प्रॉम्प्ट द्या.

हे असे करता येईल:

- प्रॉम्प्ट: “लिसाकडे ७ सफरचंद आहेत. ती १ सफरचंद फेकते, बार्टला ४ सफरचंद देते आणि बार्ट तिला एक परत देतो:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  अॅलिसकडे ५ सफरचंद आहेत. ती ३ सफरचंद फेकते, बॉबला २ देते आणि बॉब तिला एक परत देतो. अॅलिसकडे किती सफरचंद उरतात?”
  उत्तर: १

आपण दुसरे उदाहरण आणि गणना देऊन, त्यानंतर मूळ प्रॉम्प्ट विचारून अधिक मोठे प्रॉम्प्ट लिहितो आणि योग्य उत्तर १ मिळवतो, हे लक्षात घ्या.

विचारांची साखळी हे अतिशय प्रभावी तंत्र आहे, हे तुम्ही पाहू शकता.

### निर्मित ज्ञान

अनेकदा, प्रॉम्प्ट तयार करताना तुम्हाला तुमच्या कंपनीचा डेटा वापरायचा असतो. प्रॉम्प्टचा एक भाग कंपनीच्या डेटावर आधारित असावा आणि दुसरा भाग तुम्हाला हवा असलेला प्रत्यक्ष प्रॉम्प्ट असावा.

उदाहरणार्थ, तुम्ही विमा व्यवसायात असाल तर तुमचा प्रॉम्प्ट असा दिसू शकतो:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

वर, टेम्पलेट वापरून प्रॉम्प्ट कसा तयार केला आहे ते दिसते. टेम्पलेटमध्ये अनेक चल आहेत, जे `{{variable}}`ने दर्शवले आहेत आणि कंपनी API मधील वास्तविक मूल्यांनी बदलले जातील.

कंपनीतील आशयाने चल बदलल्यानंतर प्रॉम्प्ट कसा दिसू शकतो, याचे उदाहरण येथे आहे:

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

हा प्रॉम्प्ट LLM ला दिल्यावर असा प्रतिसाद मिळेल:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

तुम्ही पाहू शकता की तो जीवन विम्याचाही सल्ला देतो, जो द्यायला नको. यावरून प्रॉम्प्टचे अनुकूलन करून, त्यात काय परवानगी आहे हे अधिक स्पष्ट करणे आवश्यक आहे. काही _चाचणी आणि त्रुटींनंतर_, आपल्याला पुढील प्रॉम्प्ट मिळतो:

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

हे लक्षात घ्या की _प्रकार_ आणि _खर्च_ जोडणे तसेच _मर्यादित करा_ हा कीवर्ड वापरल्याने आपल्याला काय हवे आहे हे LLM ला समजण्यास मदत होते.

आता आपल्याला पुढील प्रतिसाद मिळतो:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

या उदाहरणाचा उद्देश हे दाखवणे होता की, _निर्मित ज्ञान_, यासारखे मूलभूत तंत्र वापरत असलो, तरी इच्छित परिणाम मिळवण्यासाठी बहुतांश वेळा प्रॉम्प्टचे अनुकूलन करावे लागते.

### सोप्यापासून कठीणाकडे

सोप्यापासून कठीणाकडे प्रॉम्प्टिंगची कल्पना म्हणजे मोठ्या समस्येचे उपसमस्यांमध्ये विभाजन करणे. त्यामुळे मोठी समस्या “जिंकण्यासाठी” LLM ला मार्गदर्शन करता येते. डेटा सायन्ससाठी हे उत्तम उदाहरण ठरू शकते; तुम्ही LLM ला समस्या पुढीलप्रमाणे विभागण्यास सांगू शकता:

> प्रॉम्प्ट: ५ टप्प्यांत डेटा सायन्स कसे करावे?

तुमचा AI सहाय्यक पुढीलप्रमाणे उत्तर देईल:

1. डेटा गोळा करा
1. डेटा स्वच्छ करा
1. डेटाचे विश्लेषण करा
1. डेटाचा आलेख तयार करा
1. डेटा सादर करा

### स्वतःच सुधारणा करा आणि परिणामांचे परीक्षण करा

जनरेटिव्ह AI आणि LLM च्या बाबतीत, त्यांच्या आउटपुटवर आंधळा विश्वास ठेवता येत नाही. त्याची पडताळणी करणे आवश्यक आहे. शेवटी, LLM तुम्हाला पुढे काय म्हणण्याची सर्वाधिक शक्यता आहे ते सांगतो, योग्य काय आहे ते नाही. त्यामुळे LLM ला स्वतःच्या उत्तराचे परीक्षण करायला सांगणे चांगले; यातून स्वतःच सुधारणा करण्याचे तंत्र समोर येते.

हे पुढील टप्प्यांनुसार कार्य करते:

1. समस्या सोडवण्याची विनंती करणारा प्रारंभिक प्रॉम्प्ट LLM ला द्या
1. LLM उत्तर देतो
1. तुम्ही उत्तराचे परीक्षण करून AI ला त्यात सुधारणा करण्यास सांगता
1. परीक्षणाचा विचार करून आणि स्वतः सुचवलेले उपाय मांडून LLM पुन्हा उत्तर देतो

ही प्रक्रिया तुम्हाला हवी तितक्या वेळा पुन्हा करता येते.

या तंत्राचे उदाहरण पाहा:

> प्रॉम्प्ट: “products आणि customers मार्गांसह Python Web API तयार करा”

AI चे उत्तर:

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

> प्रॉम्प्ट: वरील कोडमध्ये ३ सुधारणा सुचवा

AI चे उत्तर:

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

तुम्ही पाहू शकता की, पहिल्या उत्तराचे परीक्षण केल्यामुळे AI चा वरील प्रतिसाद आधी सुचवलेल्या कोडमध्ये सुधारणा करतो.

### माययूटिक प्रॉम्प्टिंग

माययूटिक प्रॉम्प्टिंग हे स्वतःच सुधारणा करण्यासारखे तंत्र आहे, पण यात LLM ला स्वतःचे स्पष्टीकरण देण्यास सांगण्यावर अधिक भर असतो. LLM च्या आउटपुटमधील विसंगती कमी करून योग्य उत्तर मिळेल याची खात्री करणे, हे याचे उद्दिष्ट आहे. यासाठी पुढील कार्यपद्धती वापरा:

1. LLM ला प्रश्नाचे उत्तर द्यायला सांगा
1. उत्तरातील प्रत्येक भागासाठी, त्याचे अधिक सखोल स्पष्टीकरण LLM कडून मागा.
1. विसंगती असल्यास, विसंगत भाग वगळा.

सर्व भाग तपासून आणि उत्तराबद्दल समाधान होईपर्यंत २ आणि ३ क्रमांकाच्या पायऱ्या पुन्हा करा.

प्रॉम्प्टचे उदाहरण येथे आहे:

> प्रॉम्प्ट: महामारीचा प्रभाव कमी करण्यासाठी ५ टप्प्यांत संकट योजना कशी तयार करू?
> LLM चे उत्तर:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

त्याने ५ टप्पे ओळखले आहेत, पण ते योग्य आहेत का हे आपण ठरवू शकतो का? प्रत्येक टप्प्याचे स्पष्टीकरण देण्यास LLM ला सांगूया:

> प्रॉम्प्ट: पहिल्या टप्प्याचे अधिक तपशीलवार स्पष्टीकरण द्या. महामारीमुळे कोणते धोके आहेत, ते सविस्तर सांगा.

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

या टप्प्यावर, LLM बरोबर आहे याची खात्री करायची आहे. म्हणून वरील उत्तराशी सुसंगत आहे का हे पाहण्यासाठी, पहिल्या धोक्याचे अधिक तपशीलवार स्पष्टीकरण देण्यास त्याला सांगूया:

> प्रॉम्प्ट: महामारीमध्ये सर्वात मोठा धोका कोणता आणि का?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> महामारीतील दोन सर्वात मोठे धोके कोणते?

```text
The two biggest risks are loss of life and loss of business.
```

या टप्प्यावर LLM चे उत्तर सुसंगत आहे आणि त्यात “जीवन” व “व्यवसाय” हे दोन सर्वात मोठे धोके म्हणून नमूद केले आहेत. आता आपण पुढील टप्प्याकडे जाऊ शकतो आणि उत्तरावर बऱ्यापैकी विश्वास ठेवू शकतो. तरीही, LLM वर आंधळा विश्वास ठेवू नये; आउटपुटची नेहमी पडताळणी करावी.

## तुमच्या आउटपुटमध्ये विविधता आणा

LLM स्वभावतः अनिर्धारक असतात, म्हणजे तोच प्रॉम्प्ट प्रत्येक वेळी चालवल्यावर वेगवेगळे परिणाम मिळतात. उदाहरणार्थ, पुढील प्रॉम्प्ट वापरून पाहा:

> “Python Web API साठी कोड तयार करा”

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

तोच प्रॉम्प्ट पुन्हा चालवल्यावर थोडा वेगळा प्रतिसाद मिळतो:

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

> मग आउटपुटमधील विविधता ही समस्या आहे का?

तुम्ही काय करण्याचा प्रयत्न करत आहात यावर ते अवलंबून आहे. तुम्हाला विशिष्ट प्रतिसाद हवा असेल तर ही समस्या आहे. “भूगोलावर कोणतेही ३ प्रश्न तयार करा” यासारखे विविधतापूर्ण आउटपुट चालत असेल, तर ती समस्या नाही.

### आउटपुटमध्ये विविधता आणण्यासाठी temperature वापरणे

ठीक आहे, म्हणजे आउटपुट अधिक अंदाज करता येण्यासारखे, म्हणजेच अधिक निर्धारक हवे आहे असे आपण ठरवले. ते कसे करायचे?

Temperature हे ० ते १ मधील मूल्य असते. ० म्हणजे सर्वाधिक निर्धारक आणि १ म्हणजे सर्वाधिक विविधतापूर्ण. डीफॉल्ट मूल्य ०.७ आहे. Temperature ०.१ वर सेट करून तोच प्रॉम्प्ट दोनदा चालवल्यास काय होते ते पाहूया:

> “Python Web API साठी कोड तयार करा”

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

प्रॉम्प्ट पुन्हा चालवल्यावर हा परिणाम मिळतो:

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

या दोन आउटपुटमध्ये फक्त अगदी थोडा फरक आहे. आता याच्या उलट करून temperature ०.९ वर सेट करूया:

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

आणि temperature चे मूल्य ०.९ ठेवून केलेला दुसरा प्रयत्न:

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

तुम्ही पाहू शकता की, परिणामांमध्ये याहून अधिक विविधता असणे शक्य नाही.

> लक्षात घ्या, आउटपुटमध्ये विविधता आणण्यासाठी top-k, top-p, repetition penalty, length penalty आणि diversity penalty यांसारखे आणखी पॅरामीटर्स बदलता येतात; मात्र ते या अभ्यासक्रमाच्या व्याप्तीबाहेर आहेत.

## चांगल्या पद्धती

तुम्हाला हवे ते मिळवण्याचा प्रयत्न करण्यासाठी अनेक पद्धती वापरता येतात. प्रॉम्प्टिंगचा अधिकाधिक वापर करताना तुम्हाला तुमची स्वतःची शैली सापडेल.

आतापर्यंत आपण पाहिलेल्या तंत्रांव्यतिरिक्त, LLM ला प्रॉम्प्ट देताना विचारात घेण्यासारख्या काही चांगल्या पद्धती आहेत.

विचारात घेण्यासारख्या काही चांगल्या पद्धती येथे दिल्या आहेत:

- **संदर्भ स्पष्ट करा**. संदर्भ महत्त्वाचा असतो. डोमेन, विषय इत्यादींबद्दल तुम्ही जितकी अधिक माहिती द्याल, तितके चांगले.
- आउटपुट मर्यादित करा. तुम्हाला वस्तूंची विशिष्ट संख्या किंवा विशिष्ट लांबी हवी असल्यास, ते स्पष्टपणे सांगा.
- **काय आणि कसे, दोन्ही स्पष्ट करा**. तुम्हाला काय हवे आहे आणि ते कसे हवे आहे, या दोन्ही गोष्टी नमूद करण्याचे लक्षात ठेवा. उदाहरणार्थ, “products आणि customers रूट्स असलेली Python Web API तयार करा आणि ती 3 फाइल्समध्ये विभागा.”
- **टेम्पलेट्स वापरा**. अनेकदा, तुम्हाला तुमच्या कंपनीतील डेटाने प्रॉम्प्ट समृद्ध करायचे असतील. हे करण्यासाठी टेम्पलेट्स वापरा. टेम्पलेट्समध्ये व्हेरिएबल्स असू शकतात, जी तुम्ही प्रत्यक्ष डेटाने बदलू शकता.
- **शुद्धलेखन योग्य ठेवा**. LLM कडून तुम्हाला योग्य उत्तर मिळू शकते, पण शुद्धलेखन योग्य ठेवल्यास अधिक चांगले उत्तर मिळेल.

## असाइनमेंट

रिपॉझिटरीच्या रूटमधून Flask असाइनमेंट आणि संदर्भ सोल्यूशनसाठी आवश्यक डिपेंडन्सीज इन्स्टॉल करा.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

रिपॉझिटरीच्या रूटमधून स्टार्टर चालवा.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flask वापरून साधी API कशी तयार करायची हे दाखवणारा Python कोड येथे आहे:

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

कोड सुधारण्यासाठी GitHub Copilot किंवा ChatGPT सारखा AI सहाय्यक वापरा आणि “self-refine” तंत्र लागू करा.

## सोल्यूशन

कोडमध्ये योग्य प्रॉम्प्ट जोडून असाइनमेंट सोडवण्याचा प्रयत्न करा.

> [!TIP]
> त्यात सुधारणा करण्यासाठी प्रॉम्प्ट तयार करा. सुधारणांची संख्या मर्यादित ठेवणे चांगले. तुम्ही एखाद्या विशिष्ट पद्धतीने सुधारणा करण्यासही सांगू शकता, उदाहरणार्थ आर्किटेक्चर, कार्यक्षमता, सुरक्षा इत्यादी.

[सोल्यूशन](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

स्टार्टर सर्व्हर थांबवल्यानंतर, त्याच Python वातावरणाचा वापर करून सोल्यूशन चालवा.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ज्ञानाची चाचणी

मी chain-of-thought prompting का वापरावे? मला 1 योग्य आणि 2 अयोग्य उत्तरे दाखवा.

1. समस्या कशी सोडवायची हे LLM ला शिकवण्यासाठी.
1. B, कोडमधील त्रुटी शोधायला LLM ला शिकवण्यासाठी.
1. C, वेगवेगळी सोल्यूशन्स तयार करण्याचे निर्देश LLM ला देण्यासाठी.

A: 1, कारण chain-of-thought मध्ये पायऱ्यांची मालिका, तसेच तत्सम समस्या आणि त्या कशा सोडवल्या हे देऊन समस्या कशी सोडवायची ते LLM ला दाखवणे अभिप्रेत आहे.

## 🚀 आव्हान

असाइनमेंटमध्ये तुम्ही नुकतेच self-refine तंत्र वापरले. तुम्ही तयार केलेला कोणताही प्रोग्राम घ्या आणि त्यात कोणत्या सुधारणा करायच्या आहेत याचा विचार करा. आता प्रस्तावित बदल लागू करण्यासाठी self-refine तंत्र वापरा. तुम्हाला निकाल कसा वाटला—चांगला की वाईट?

## छान काम! तुमचे शिक्षण सुरू ठेवा

हा धडा पूर्ण केल्यानंतर, पुढील गोष्टी पाहा: [जनरेटिव्ह AI शिक्षण संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) आणि जनरेटिव्ह AI विषयीचे तुमचे ज्ञान वाढवत राहा!

धडा 6 कडे चला. तेथे आपण प्रॉम्प्ट इंजिनिअरिंगचे ज्ञान वापरून [मजकूर निर्मिती ॲप्स तयार करू](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->