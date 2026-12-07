# प्रगत प्रॉम्प्ट तयार करणे

[![प्रगत प्रॉम्प्ट तयार करणे](../../../translated_images/mr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

मागील अध्यायातून झालेल्या काही शिकवणींचा सारांश करूया:

> प्रॉम्प्ट _इंजिनिअरिंग_ हा असा प्रक्रिया आहे ज्याद्वारे आपण **मॉडेलला अधिक संबंधित प्रतिसादांकडे मार्गदर्शन करतो** उपयुक्त सूचना किंवा संदर्भ देऊन.

प्रॉम्प्ट लिहिण्याचे देखील दोन टप्पे आहेत: प्रॉम्प्ट तयार करणे, संबंधित संदर्भ देऊन, आणि _सुधारणा_, प्रॉम्प्ट हळूहळू कसा सुधारायचा ते.

या टप्प्यावर, आपल्याला प्रॉम्प्ट लिहिण्याची काही मूलभूत समज आहे, पण आपल्याला अधिक खोलात जावे लागेल. या अध्यायात, तुम्ही विविध प्रॉम्प्ट वापरण्यापासून एक प्रॉम्प्ट का दुसऱ्या पेक्षा चांगला आहे हे समजून घेण्यापर्यंत जाल. तुम्ही काही मूलभूत तंत्रे शिकाल जी कुठल्याही LLM वर लागू केली जाऊ शकतात.

## परिचय

या अध्यायात आपण खालील विषयांवर चर्चा करू:

- प्रॉम्प्ट इंजिनिअरिंगची तुमची माहिती विस्तार करा, विविध तंत्रे तुमच्या प्रॉम्प्टवर लागू करून.
- तुमच्या प्रॉम्प्टची संरचना करा ज्यामुळे आउटपुटमध्ये विविधता येईल.

## शिकण्याचे उद्दिष्टे

हा धडा पूर्ण केल्यावर, तुम्ही सक्षम असाल:

- प्रॉम्प्ट इंजिनिअरिंग तंत्रे वापरणे जी तुमच्या प्रॉम्प्टचे परिणाम सुधारतात.
- वेगवेगळे किंवा निश्चित उत्तर देणारे प्रॉम्प्टिंग करणे.

## प्रॉम्प्ट इंजिनिअरिंग

प्रॉम्प्ट इंजिनिअरिंग म्हणजे अशी प्रक्रिया ज्यात आपल्याला हवे असलेले परिणाम देणारे प्रॉम्प्ट तयार केले जातात. प्रॉम्प्ट इंजिनिअरिंग म्हणजे फक्त टेक्स्ट प्रॉम्प्ट लिहिण्यापेक्षा अधिक काही आहे. ती इंजिनिअरिंग शास्त्र नाही, तर हवी ती परिणाम मिळवण्यासाठी वापरली जाणारी तंत्रंच आहेत.

### प्रॉम्प्टचे एक उदाहरण

आपण या उदाहरणासारखा एक मूलभूत प्रॉम्प्ट घेऊया:

> भूगोलावरील 10 प्रश्न तयार करा.

या प्रॉम्प्टमध्ये, तुम्ही प्रत्यक्षात विविध प्रॉम्प्ट तंत्रांचा वापर करत आहात.

आपण हे तपासून पाहूया.

- **संदर्भ**, तुम्ही सांगितले की ते "भूगोल" या विषयावर आहे.
- **आउटपुट मर्यादा**, तुम्हाला 10 पेक्षा जास्त प्रश्न नकोत.

### साध्या प्रॉम्प्टिंगची मर्यादा

कदाचित तुम्हाला अपेक्षित उत्तर मिळेल किंवा नसेल. प्रश्न तयार होतील पण भूगोल हा मोठा विषय असल्यामुळे तुम्हाला हवे तसे निकाल मिळण्याचा काही कारणे असू शकतात:

- **मोठा विषय**, तुम्हाला माहीत नाही की हा देशांबद्दल, राजधानींविषयी, नद्या इत्यादीबद्दल असेल की नाही.
- **फॉर्मॅट**, तुम्हाला प्रश्न विशिष्ट पद्धतीने फॉरमॅट केलेले हवेत तर काय?

तुम्ही पाहू शकता, प्रॉम्प्ट तयार करताना बरेच बाबी विचारात घ्याव्या लागतात.

आतापर्यंत आपण साधा प्रॉम्प्टचा एक उदाहरण पाहिले आहे, परंतु जनरेटिव्ह AI लोकांना विविध भूमिका आणि उद्योगांमध्ये मदत करण्यासाठी बरेच काही करू शकते. चला काही मूलभूत तंत्रे पुढे पाहूया.

### प्रॉम्प्टिंगसाठी तंत्रे

पहिले, आपल्याला समजून घ्यावे लागेल की प्रॉम्प्टिंग हा LLM चा एक _उभारलेला_ गुणधर्म आहे म्हणजे तो मॉडेलमध्ये अंगभूत वैशिष्ट्य नाही तर वापरत असताना आपल्याला कळणारा गुणधर्म आहे.

काही मूलभूत तंत्रे आहेत ज्यांचा वापर करून आपण LLM ला प्रॉम्प्ट करू शकतो. चला ते पाहूया.

- **झिरो-शॉट प्रॉम्प्टिंग**, हा सर्वात मूलभूत प्रकार आहे. हे एकच प्रॉम्प्ट आहे जे फक्त त्याच्या प्रशिक्षण डेटावर आधारित उत्तर मागते.
- **फ्यु-शॉट प्रॉम्प्टिंग**, या प्रकारात LLM ला एक किंवा अधिक उदाहरणे दिली जातात ज्यावर ती आपले उत्तर तयार करू शकते.
- **चेन-ऑफ़-थॉट**, या प्रकारात LLM ला समस्या टप्प्याटप्प्याने कशी सोडवायची ते सांगितले जाते.
- **जनरेटेड नॉलेज**, उत्तम उत्तरासाठी तुम्ही तुमच्या प्रॉम्प्टसोबत तयार केलेली तथ्ये किंवा ज्ञान देखील देऊ शकता.
- **लीस्ट टू मोस्ट**, चेन-ऑफ़-थॉटसारखे, ह्या तंत्रात मोठी समस्या टप्प्यांमध्ये विभागून नंतर त्या टप्प्यांनुसार उत्तर तयार करणे असते.
- **सेल्फ-रिफाईन**, या तंत्रात LLM चा प्रतिसाद तपासून त्याला सुधारण्यास सांगितले जाते.
- **मैयूटिक प्रॉम्प्टिंग**. येथे तुम्हाला हवे आहे की LLM चा उत्तर बरोबर आहे याची खात्री करा आणि तुम्ही त्याला उत्तराचे विविध भाग समजावून सांगायला विचारा. हे सेल्फ-रिफाईनचा एक प्रकार आहे.

### झिरो-शॉट प्रॉम्प्टिंग

हा प्रॉम्प्टिंग प्रकार खूप सोपा आहे, तो एका प्रॉम्प्टवर आधारित आहे. तुम्ही LLM बद्दल शिकत असताना कदाचित हाच तंत्र वापरत आहात. उदाहरणः

- प्रॉम्प्ट: "अल्जेब्रा म्हणजे काय?"
- उत्तर: "अल्जेब्रा ही गणिताची शाखा आहे जी गणितीय चिन्हे आणि त्या चिन्हांची हाताळणी कोणत्या नियमांनुसार करायची हे अभ्यासते."

### फ्यु-शॉट प्रॉम्प्टिंग

ह्या प्रकारात, मॉडेलला विनंतीसोबत काही उदाहरणे दिली जातात. एका प्रॉम्प्ट मध्ये अतिरिक्त कार्य-विशिष्ट डेटा असतो. उदाहरण:

- प्रॉम्प्ट: "शेक्सपियरच्या शैलीत एक कविता लिहा. येथे शेक्सपियरच्या शेक्सपियरियन सॉनेटचे काही उदाहरणे आहेत:
  सॉनेट 18: 'शक्य आहे का तुला उन्हाळ्याच्या दिवसाशी तुलना करावी? तू अधिक सुंदर आणि अधिक सौम्य आहेस...'
  सॉनेट 116: 'सत्य समजुतींच्या लग्नास अडथळे मानू नका. प्रेम ते बदलत नाही जेव्हा ते बदलते...'
  सॉनेट 132: 'माझे डोळे तुला प्रेम करतात, आणि ते मला दया करतात, जाणून की तुझा मन प्रसन्न नाही,...'
  आता, चंद्राच्या सौंदर्याबद्दल एक सॉनेट लिहा."
- उत्तर: "आकाशात, चंद्र हळू प्रकाश देतो, रजतमय प्रकाशात जो सौम्य तेज वागवतो,..."

उदाहरणे LLM ला संदर्भ, फॉर्मॅट किंवा हवे असलेले शैली देते. त्यामुळे मॉडेल विशिष्ट कार्य समजून अधिक अचूक आणि संबंधित प्रतिसाद तयार करू शकते.

### चेन-ऑफ़-थॉट

चेन-ऑफ़-थॉट ही खूप रोमांचक तंत्र आहे कारण यात LLM ला टप्प्याटप्प्याने दंडवत करून शिकवले जाते. कल्पना अशी की LLM ला असे निर्देश द्यायचे की तो कोणतेही काम कसे करायचे हे समजावे. खालील उदाहरण पहा, चेन-ऑफ़-थॉटसह आणि शिवाय:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM ची उत्तरे 5 आहेत, जे चुकीचे आहे. योग्य उत्तर आहे 1 सफरचंद, गणितानुसार (5 -3 -2 + 1 = 1).

मग आपण LLM ला हे बरोबर कसे शिकवू?

चला चेन-ऑफ़-थॉट वापरून पाहूया. चेन-ऑफ़-थॉट वापरण्याचा अर्थ:

1. LLM ला एक समान उदाहरण द्या.
1. गणित दाखवा, आणि ते कसे बरोबर करायचे ते समजवा.
1. मूळ प्रॉम्प्ट द्या.

अशा प्रकारे:

- प्रॉम्प्ट: "लीसा कडे 7 सफरचंद आहेत, ती 1 फेकते, 4 बार्टला देते आणि बार्ट एक परत करतो:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  एलिस कडे 5 सफरचंद आहेत, ती 3 फेकते, 2 बॉबस देतो आणि बॉब एक परत करतो, एलिस कडे किती सफरचंद आहेत?"
  उत्तर: 1

पाहा कसे आपण अधिक लांब प्रॉम्प्ट लिहितो दुसऱ्या उदाहरणासह, गणितासह, आणि मग मूळ प्रॉम्प्ट देतो आणि आपल्याला बरोबर उत्तर 1 मिळते.

तुम्ही पाहू शकता की चेन-ऑफ़-थॉट एक अतिशय प्रभावी तंत्र आहे.

### जनरेटेड नॉलेज

अनेक वेळा जेव्हा तुम्ही प्रॉम्प्ट तयार करताना तुमच्या कंपनीचा डेटा वापरू इच्छिता. प्रॉम्प्टचा एक भाग कंपनीचा आणि दुसरा भाग तुमचा मूळ प्रॉम्प्ट असतो.

उदाहरणार्थ, जर तुम्ही विमा व्यवसायात असाल, तर तुमचा प्रॉम्प्ट असा काहीसा दिसू शकतो:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

वर पाहा कसा प्रॉम्प्ट एक टेम्प्लेट वापरून तयार केला जातो. टेम्प्लेटमध्ये अनेक व्हरिएबल्स आहेत, जे `{{variable}}` ने दर्शवले आहेत, जे कंपनी API कडून खऱ्या मूल्यांनी बदलले जातील.

तुम्हाला व्हरिएबल्स बदलेले की प्रॉम्प्ट कसा दिसू शकतो याचे एक उदाहरण येथे आहे:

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

हा प्रॉम्प्ट LLM मध्ये चालवल्यास असा प्रतिसाद येईल:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

तुम्ही पाहता आलंय, ते जीवन विमा देखील सुचवते, जो सुचवू नये होता. हा परिणाम दाखवतो की आपण प्रॉम्प्ट सुधारायला हवे आहे, अधिक स्पष्ट कसे करायचे ते निर्देश देऊन. काही _प्रयत्न आणि चुका_ नंतर हे प्रॉम्प्ट तयार केले:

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

लक्षात घ्या कसे _type_ आणि _cost_ समाविष्ट करणे तसेच _restrict_ कीवर्ड वापरणे LLM ला आपण काय हवंय हे समजण्यास मदत करते.

आता आपल्याला पुढील प्रतिसाद मिळतो:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

या उदाहरणाचा मुद्दा होता की जरी आपण _जनरेटेड नॉलेज_ सारख्या मूलभूत तंत्राचा वापर करत असलो, तरी बहुतेक वेळा प्रॉम्प्ट ऑप्टिमाइझ करायला हवे जेणेकरून हवे ते परिणाम मिळेल.

### लीस्ट-टू-मोस्ट

लीस्ट-टू-मोस्ट प्रॉम्प्टिंगचे उद्दिष्ट मोठी समस्या उपसमस्यांमध्ये विभागणे आहे. ह्यामुळे तुम्ही LLM ला कसे "मोठी समस्या जिंकायची" ते मार्गदर्शन करता. डेटा सायन्ससाठी हे चांगले उदाहरण असू शकते, जिथे तुम्ही LLM ला असे विचारू शकता:

> प्रॉम्प्ट: 5 चरणांमध्ये डेटा सायन्स कशी करायची?

तुमचा AI सहाय्यक पुढीलप्रमाणे उत्तर देईल:

1. डेटा गोळा करा
1. डेटा स्वच्छ करा
1. डेटा विश्लेषण करा
1. डेटा प्लॉट करा
1. डेटा सादर करा

### सेल्फ-रिफाईन, निकालांचे समिक्षा करणे

जनरेटिव्ह AI आणि LLM मध्ये, आउटपुटवर पूर्ण विश्वास ठेवू शकत नाही. तुम्हाला ते पडताळायला लागेल. शेवटी, LLM फक्त पुढील सर्वात संभाव्य वाक्य सादर करत आहे, बरोबर काय ते नाही. म्हणून, चांगली कल्पना म्हणजे LLM ला स्वतःचे विश्लेषण करायला सांगणे, जेसे सेल्फ-रिफाईन तंत्र आहे.

हे कसे काम करते ते खालील टप्प्यांमध्ये आहे:

1. सुरुवातीचा प्रॉम्प्ट LLM ला समस्या सोडवायला देणे
1. LLM उत्तर देते
1. तुम्ही उत्तराचा समिक्षा करता आणि AI ला सुधारायला म्हणता
1. LLM पुन्हा उत्तर देते, या वेळेस समिक्षा लक्षात घेऊन आणि उपाय सुचवून

तुम्ही ही प्रक्रिया कितीही वेळा पुनरावृत्ती करू शकता.

या तंत्राचा एक उदाहरण येथे आहे:

> प्रॉम्प्ट: "रूट्स प्रॉडक्ट्स आणि कस्टमर्स असलेला पायथन वेब API तयार करा"

AI उत्तर:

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

> प्रॉम्प्ट: वरील कोडमध्ये 3 सुधारणांचा प्रस्ताव द्या

AI उत्तर:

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

तुम्ही पाहू शकता, वरील AI प्रतिसाद पहिल्या उत्तरावर केलेल्या समिक्षेमुळे पहिल्या कोडमध्ये सुधारणा करत आहे.

### मैयूटिक प्रॉम्प्टिंग

मैयूटिक प्रॉम्प्टिंग सेल्फ-रिफाईनसारखे आहे परंतु त्यात LLM ला स्वतःचे स्पष्टीकरण देण्यास सांगितले जाते. उद्दिष्ट म्हणजे LLM च्या प्रतिसादातील विसंगती कमी करणे जेणेकरून बरोबर उत्तर मिळेल. हे कार्यप्रवाह आहे:

1. LLM ला प्रश्नाचे उत्तर देण्यास सांगा
1. उत्तराच्या प्रत्येक भागासाठी LLM ला त्याचे सविस्तर स्पष्टीकरण देण्यास सांगा.
1. जर विसंगती असतील, तर विसंगत भाग वगळा.

2 आणि 3 टप्पे पुन्हा करा जोपर्यंत तुम्ही सर्व भाग तपासून समाधानी नाही.

येथे एक उदाहरण प्रॉम्प्ट आहे:

> प्रॉम्प्ट: पँडेमिक टाळण्यासाठी संकट व्यवस्थापन योजना 5 टप्प्यांमध्ये कशी तयार करावी?
> LLM उत्तर:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

5 टप्पे ओळखले आहेत, पण ते बरोबर आहेत का? चला प्रत्येक टप्प्याचे एलएलएमला स्पष्टीकरण देण्यास विचारू:

> प्रॉम्प्ट: पहिल्या टप्प्याचा अधिक सविस्तर विवरण द्या, पँडेमिकशी संबंधित धोके काय आहेत? 

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

या टप्प्यावर, आपल्याला खात्री करायची आहे की LLM बरोबर आहे म्हणून पहिले धोका अधिक सविस्तर समजावून सांगा आणि आशा आहे की वरच्या उत्तराशी सुसंगत असेल:

> प्रॉम्प्ट: पँडेमिकमध्ये सर्वात मोठा धोका कोणता आहे आणि का?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> पँडेमिकमध्ये दोन प्रमुख धोके कोणते आहेत?

```text
The two biggest risks are loss of life and loss of business.
```

या टप्प्यावर, LLM सुसंगत आहे आणि "जीवन" आणि "व्यवसाय" हे टॉप दोन धोके सांगते. आता आपण पुढील टप्प्याकडे जाऊ शकतो आणि तुलनेने आत्मविश्वासाने पुढे जाऊ शकतो. तथापि, आपल्याला LLM वर पूर्ण विश्वास ठेवू नये, आउटपुट नेहमी तपासा.

## तुमचा आउटपुट बदलवा

LLM नैसर्गिकरित्या अनिश्चित असतो, म्हणजेच तुम्ही एकाच प्रॉम्प्ट चालविल्यावर दरवेळी वेगवेगळे निकाल मिळतील. खालील प्रॉम्प्ट वापरून पहा:

> "पायथन वेब API साठी कोड जनरेट करा"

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

एकच प्रॉम्प्ट पुन्हा चालवल्यास किंचित वेगळा प्रतिसाद मिळतो:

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

> तर वेगवेगळा आउटपुट हा प्रश्न आहे का?

हे तुमच्या उद्दिष्टावर अवलंबून आहे. तुम्हाला विशिष्ट उत्तर हवे असल्यास, मग होय. पण तुम्हाला "भूगोलावरील कोणतेही 3 प्रश्न तयार करा" यासारखा वेगवेगळा आउटपुट चालेल तर समस्या नाही.

### आउटपुट वेगळा करण्यासाठी तापमान वापरून पाहा

ठीक आहे, तर आपण ठरवले की आउटपुट अधिक पूर्वानुमानित असावे, म्हणजे अधिक निश्चित असावे. त्यासाठी काय कराल?

तापमान ही 0 ते 1 दरम्यानची किंमत आहे, जिथे 0 सर्वाधिक निश्चित असलेले आणि 1 सर्वाधिक विविध असलेले आहे. डीफॉल्ट किंमत 0.7 आहे. चला 0.1 तापमानावर एकाच प्रॉम्प्टचे दोन वेळा परिणाम पहा:

> "पायथन वेब API साठी कोड जनरेट करा"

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

पुन्हा प्रॉम्प्ट चालवल्यास हा परिणाम येतो:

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

या दोन आउटपुटमध्ये फारसा फरक नाही. आता उलट करा, तापमान 0.9 करा:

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

आणि 0.9 तापमानाने दुसऱ्या प्रयत्नाचा आउटपुट:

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

तुम्हाला दिसत आहे, निकाल अधिकाधिक विविध झाले आहेत.

> लक्षात ठेवा, आउटपुट बदलण्यासाठी तुम्ही अनेक इतर पॅरामीटर्स देखील बदलू शकता, जसे top-k, top-p, repetition penalty, length penalty आणि diversity penalty, पण हे या अभ्यासक्रमाच्या क्षेत्राबाहेर आहेत.

## चांगल्या पद्धती

आपण जे हवे ते मिळवण्यासाठी आपण अनेक पद्धती वापरू शकता. आपण जितका जास्त प्रवचन वापराल तितका आपला स्वतःचा पद्धतशीर शैली बनवाल.

आम्ही ज्या तंत्रांवर चर्चा केली आहे त्याशिवाय, LLM ला प्रवचन करताना काही चांगल्या पद्धतींचा विचार करणे आवश्यक आहे.

विचार करण्यासाठी काही चांगल्या पद्धती येथे आहेत:

- **संदर्भ निर्दिष्ट करा**. संदर्भ महत्वाचा आहे, जितक्या जास्त डोमेन, विषय इत्यादी सारखे तपशील आपण निर्दिष्ट करू शकता तितकेच चांगले.
- आऊटपुट मर्यादित करा. जर आपल्याला विशिष्ट वस्तूंची संख्या हवी असेल किंवा विशिष्ट लांबी हवी असेल तर ती स्पष्ट करा.
- **काय आणि कसे हे दोन्ही निर्दिष्ट करा**. आपण काय हवे आहे आणि ते कसे हवे आहे हे दोन्ही लक्षात ठेवा, उदाहरणार्थ "Create a Python Web API with routes products and customers, divide it into 3 files".
- **टेम्पलेट्स वापरा**. अनेकदा, आपण आपली कंपनीतील डेटाने आपले प्रवचन समृद्ध करू इच्छिता. यासाठी टेम्पलेट्स वापरा. टेम्पलेट्समध्ये अशा व्हेरिएबल्स असू शकतात ज्यांना आपण खऱ्या डेटा ने बदलेल.
- **योग्य स्पेलिंग वापरा**. LLM कदाचित तुम्हाला योग्य प्रतिसाद देतील, पण जर तुम्ही चांगली स्पेलिंग वापरली तर तुम्हाला अधिक चांगला प्रतिसाद मिळेल.

## कार्य

रेपॉझिटरी रूटपासून Flask कार्य आणि संदर्भ समाधानासाठी डिपेंडंसिस इंस्टॉल करा.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

रेपॉझिटरी रूटमधून स्टार्टर चालवा.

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

GitHub Copilot किंवा ChatGPT सारख्या AI सहाय्यकाचा वापर करा आणि "self-refine" तंत्र वापरून कोड सुधारित करा.

## समाधान

कृपया योग्य प्रवचन कोडमध्ये जोडून कार्य सोडवण्याचा प्रयत्न करा.

> [!TIP]
> प्रवचन असे मांडावे की त्याने सुधारणा करावी, सुधारण्यांची संख्या मर्यादित ठेवणे चांगले आहे. आपण त्याला विशिष्ट प्रकारे सुधारणा करण्यासदेखील विचारू शकता, उदाहरणार्थ आर्किटेक्चर, कार्यक्षमता, सुरक्षा, इत्यादी.

[समाधान](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

स्टार्टर सर्व्हर थांबवल्यानंतर, समान Python वातावरण वापरून समाधान चालवा.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ज्ञान तपासणी

मी chain-of-thought प्रवचन का वापरेल? मला 1 बरोबर उत्तर आणि 2 चुकिची उत्तरे दाखवा.

1. LLM ला एखाद्या समस्येचे निराकरण कसे करायचे ते शिकवण्यासाठी.
1. बी, LLM ला कोडमधील चुका शोधण्यासाठी शिकवण्यासाठी.
1. सी, LLM ला वेगवेगळ्या उपाय सुचवण्यासाठी निर्देश देण्यासाठी.

A: 1, कारण chain-of-thought हे LLM ला समस्या कशी सोडवायची हे पायऱ्यांनुसार दाखवण्याबद्दल आहे, आणि समान समस्या कशा सोडविल्या गेल्या त्याबद्दल आहे.

## 🚀 आव्हान

आपण कार्यात self-refine तंत्र वापरले आहे. आपण तयार केलेल्या कोणत्याही प्रोग्रामबद्दल विचार करा की त्यात कोणत्या सुधारणा आपण करू इच्छिता. आता self-refine तंत्र वापरून त्या सुचवलेल्या बदलांना लागू करा. आपल्याला परिणाम कसा वाटला, चांगला की वाईट?

## छान काम! आपले शिक्षण सुरू ठेवा

हा धडा पूर्ण केल्यानंतर, आमची [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) तपासा जेणेकरून आपले Generative AI ज्ञान वाढत राहील!

लेसन 6 कडे जा जिथे आपण प्रॉम्प्ट इंजिनिअरिंगचे ज्ञान वापरून [माहिती निर्मिती अॅप्स तयार करू](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->