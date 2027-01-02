# फ़ंक्शन कॉलिंग के साथ एकीकरण

[![फ़ंक्शन कॉलिंग के साथ एकीकरण](../../../translated_images/hi/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

पिछले पाठों में आपने अब तक काफ़ी कुछ सीखा है। हालाँकि, हम इसमें और सुधार कर सकते हैं। हम कुछ चीज़ों पर काम कर सकते हैं, जैसे प्रतिक्रिया के फ़ॉर्मैट को अधिक सुसंगत बनाना, ताकि बाद में उसके साथ काम करना आसान हो। साथ ही, हम अपने ऐप्लिकेशन को और बेहतर बनाने के लिए अन्य स्रोतों से डेटा जोड़ना चाह सकते हैं।

ऊपर बताई गई समस्याओं का समाधान इस अध्याय में किया जाएगा।

## परिचय

इस पाठ में शामिल होगा:

- बताएँ कि फ़ंक्शन कॉलिंग क्या है और इसका उपयोग किन मामलों में होता है।
- Azure OpenAI का उपयोग करके फ़ंक्शन कॉल बनाना।
- ऐप्लिकेशन में फ़ंक्शन कॉल को एकीकृत करना।

## सीखने के लक्ष्य

इस पाठ के अंत तक, आप यह कर सकेंगे:

- फ़ंक्शन कॉलिंग के उपयोग का उद्देश्य समझाना।
- Azure OpenAI सेवा का उपयोग करके फ़ंक्शन कॉल सेट अप करना।
- अपने ऐप्लिकेशन के उपयोग के मामले के लिए प्रभावी फ़ंक्शन कॉल डिज़ाइन करना।

## परिदृश्य: फ़ंक्शंस की मदद से हमारे चैटबॉट को बेहतर बनाना

इस पाठ में, हम अपने शिक्षा स्टार्टअप के लिए एक ऐसी सुविधा बनाना चाहते हैं जो उपयोगकर्ताओं को चैटबॉट के ज़रिए तकनीकी पाठ्यक्रम खोजने की सुविधा दे। हम ऐसे पाठ्यक्रम सुझाएँगे जो उनके कौशल स्तर, मौजूदा भूमिका और रुचि की तकनीक के अनुरूप हों।

इस परिदृश्य को पूरा करने के लिए, हम इनका संयोजन इस्तेमाल करेंगे:

- `Azure OpenAI` उपयोगकर्ता के लिए चैट अनुभव बनाने के लिए।
- `Microsoft Learn Catalog API` उपयोगकर्ताओं के अनुरोध के आधार पर पाठ्यक्रम खोजने में उनकी मदद करने के लिए।
- `Function Calling` उपयोगकर्ता की क्वेरी लेकर API अनुरोध करने के लिए उसे किसी फ़ंक्शन को भेजने के लिए।

शुरू करने के लिए, आइए पहले देखें कि हम फ़ंक्शन कॉलिंग का उपयोग क्यों करना चाहेंगे:

## फ़ंक्शन कॉलिंग क्यों

फ़ंक्शन कॉलिंग से पहले, LLM की प्रतिक्रियाएँ असंरचित और असंगत होती थीं। डेवलपर को यह सुनिश्चित करने के लिए जटिल सत्यापन कोड लिखना पड़ता था कि वे प्रतिक्रिया के हर रूप को संभाल सकें। उपयोगकर्ताओं को “स्टॉकहोम में अभी मौसम कैसा है?” जैसे सवालों के जवाब नहीं मिल सकते थे। ऐसा इसलिए था क्योंकि मॉडल उस समय तक सीमित थे जिस समय तक के डेटा पर उन्हें प्रशिक्षित किया गया था।

Azure OpenAI सेवा की फ़ंक्शन कॉलिंग सुविधा इन सीमाओं को दूर करती है:

- **प्रतिक्रिया का सुसंगत फ़ॉर्मैट**. अगर हम प्रतिक्रिया के फ़ॉर्मैट को बेहतर ढंग से नियंत्रित कर सकें, तो हम प्रतिक्रिया को बाद में अन्य सिस्टम के साथ अधिक आसानी से एकीकृत कर सकते हैं।
- **बाहरी डेटा**. चैट के संदर्भ में ऐप्लिकेशन के अन्य स्रोतों से डेटा इस्तेमाल करने की क्षमता।

## एक परिदृश्य के ज़रिए समस्या को समझना

> हम सुझाव देते हैं कि आप [शामिल नोटबुक](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) का उपयोग करें, अगर आप नीचे दिया गया परिदृश्य चलाना चाहते हैं। आप इसे बस पढ़ भी सकते हैं; हम यह दिखाने की कोशिश कर रहे हैं कि फ़ंक्शंस किस तरह समस्या का समाधान करने में मदद कर सकते हैं।

आइए उस उदाहरण को देखें जो प्रतिक्रिया के फ़ॉर्मैट की समस्या को दर्शाता है:

मान लीजिए कि हम विद्यार्थियों के डेटा का डेटाबेस बनाना चाहते हैं, ताकि हम उन्हें सही पाठ्यक्रम सुझा सकें। नीचे हमारे पास विद्यार्थियों के दो विवरण हैं, जिनमें मौजूद डेटा काफ़ी समान है।

1. अपने Azure OpenAI संसाधन से कनेक्शन बनाएँ:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   नीचे Azure OpenAI से हमारा कनेक्शन कॉन्फ़िगर करने के लिए कुछ Python कोड दिया गया है। चूँकि हम v1 एंडपॉइंट का उपयोग करते हैं, इसलिए हमें केवल `api_key` और `base_url` (की आवश्यकता नहीं `api_version` है).

1. वैरिएबल का उपयोग करके विद्यार्थियों के दो विवरण बनाना `student_1_description` और `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   हम ऊपर दिए गए विद्यार्थी विवरणों को डेटा पार्स करने के लिए LLM को भेजना चाहते हैं। बाद में इस डेटा का उपयोग हमारे ऐप्लिकेशन में किया जा सकता है और इसे API को भेजा जा सकता है या डेटाबेस में संग्रहीत किया जा सकता है।

1. आइए दो एक जैसे प्रॉम्प्ट बनाएँ, जिनमें हम LLM को बताएँगे कि हमें कौन-सी जानकारी चाहिए:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   ऊपर दिए गए प्रॉम्प्ट LLM को जानकारी निकालने और प्रतिक्रिया JSON फ़ॉर्मैट में लौटाने का निर्देश देते हैं।

1. प्रॉम्प्ट और Azure OpenAI से कनेक्शन सेट अप करने के बाद, अब हम `client.responses.create`का उपयोग करके प्रॉम्प्ट को LLM को भेजेंगे। हम प्रॉम्प्ट को `input` वैरिएबल में संग्रहीत करते हैं और भूमिका को `user`पर सेट करते हैं। यह ऐसा दिखाने के लिए है मानो किसी उपयोगकर्ता ने चैटबॉट को संदेश लिखा हो।

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

अब हम दोनों अनुरोध LLM को भेज सकते हैं और इस तरह प्रतिक्रिया ढूँढ़कर प्राप्त उत्तर की जाँच कर सकते हैं `openai_response1.output_text`.

1. अंत में, हम `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   को कॉल करके प्रतिक्रिया को JSON फ़ॉर्मैट में बदल सकते हैं।

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   प्रतिक्रिया 1:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   प्रतिक्रिया 2: `Grades` हालाँकि प्रॉम्प्ट एक जैसे हैं और विवरण भी समान हैं, फिर भी हम देखते हैं कि `3.7` प्रॉपर्टी के मान अलग-अलग फ़ॉर्मैट में दिए गए हैं, क्योंकि कभी-कभी हमें `3.7 GPA` या

   जैसा फ़ॉर्मैट मिल सकता है।

यह परिणाम इसलिए आता है क्योंकि LLM लिखित प्रॉम्प्ट के रूप में असंरचित डेटा लेता है और असंरचित डेटा ही लौटाता है। हमें एक संरचित फ़ॉर्मैट चाहिए, ताकि हमें पता हो कि इस डेटा को संग्रहीत या इस्तेमाल करते समय क्या अपेक्षा करनी है।

![फ़ंक्शन का प्रवाह](../../../translated_images/hi/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

इसके बाद हम फ़ंक्शन से लौटाई गई जानकारी लेकर उसे LLM को वापस भेज सकते हैं। फिर LLM उपयोगकर्ता की क्वेरी का उत्तर देने के लिए प्राकृतिक भाषा में जवाब देगा।

## फ़ंक्शन कॉल के उपयोग के मामले

ऐसे कई अलग-अलग उपयोग के मामले हैं जिनमें फ़ंक्शन कॉल आपके ऐप को बेहतर बना सकते हैं, जैसे:

- **बाहरी टूल कॉल करना**. चैटबॉट उपयोगकर्ताओं के सवालों के जवाब देने में अच्छे होते हैं। फ़ंक्शन कॉलिंग का उपयोग करके, चैटबॉट उपयोगकर्ताओं के संदेशों के आधार पर कुछ खास काम पूरे कर सकते हैं। उदाहरण के लिए, कोई विद्यार्थी चैटबॉट से कह सकता है, “मेरे प्रशिक्षक को ईमेल भेजें और कहें कि मुझे इस विषय में और मदद चाहिए।” इससे `send_email(to: string, body: string)`

- **API या डेटाबेस क्वेरी बनाना**. उपयोगकर्ता प्राकृतिक भाषा में जानकारी माँग सकते हैं, जिसे फ़ॉर्मैट की गई क्वेरी या API अनुरोध में बदला जा सकता है। इसका एक उदाहरण ऐसा शिक्षक हो सकता है जो पूछता है, “वे विद्यार्थी कौन हैं जिन्होंने पिछला असाइनमेंट पूरा किया?” इससे नाम का फ़ंक्शन कॉल किया जा सकता है `get_completed(student_name: string, assignment: int, current_status: string)`

- **संरचित डेटा बनाना**. उपयोगकर्ता टेक्स्ट के किसी अंश या CSV से महत्वपूर्ण जानकारी निकालने के लिए LLM का उपयोग कर सकते हैं। उदाहरण के लिए, कोई विद्यार्थी शांति समझौतों के बारे में Wikipedia लेख से AI फ़्लैशकार्ड बना सकता है। यह नाम के फ़ंक्शन का उपयोग करके किया जा सकता है `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## अपना पहला फ़ंक्शन कॉल बनाना

फ़ंक्शन कॉल बनाने की प्रक्रिया में 3 मुख्य चरण शामिल हैं:

1. **कॉल करना** अपने फ़ंक्शंस की सूची के साथ Responses API को (टूल्स) और उपयोगकर्ता का संदेश।
2. **पढ़ना** कोई कार्रवाई करने के लिए मॉडल की प्रतिक्रिया, यानी फ़ंक्शन या API कॉल निष्पादित करना।
3. **करना** फ़ंक्शन से मिली प्रतिक्रिया के साथ Responses API को एक और कॉल, ताकि उस जानकारी का उपयोग करके उपयोगकर्ता के लिए जवाब बनाया जा सके।

![LLM का प्रवाह](../../../translated_images/hi/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### चरण 1 - संदेश बनाना

पहला चरण उपयोगकर्ता का संदेश बनाना है। इसे टेक्स्ट इनपुट का मान लेकर गतिशील रूप से निर्धारित किया जा सकता है या आप यहाँ कोई मान दे सकते हैं। अगर आप पहली बार Responses API के साथ काम कर रहे हैं, तो हमें यह निर्धारित करना होगा `role` और `content` संदेश का।

संदेश का `role` हो सकता है `system` (नियम बनाना), `assistant` (मॉडल के लिए) या `user` (अंतिम उपयोगकर्ता के लिए). फ़ंक्शन कॉलिंग के लिए, हम इसे `user` और एक उदाहरण प्रश्न के रूप में निर्धारित करेंगे।

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

अलग-अलग भूमिकाएँ निर्धारित करने से LLM के लिए यह स्पष्ट हो जाता है कि कुछ सिस्टम कह रहा है या उपयोगकर्ता। इससे बातचीत का इतिहास बनाने में मदद मिलती है, जिसे LLM आगे बढ़ा सकता है।

### चरण 2 - फ़ंक्शंस बनाना

इसके बाद, हम एक फ़ंक्शन और उसके पैरामीटर निर्धारित करेंगे। यहाँ हम केवल एक फ़ंक्शन का उपयोग करेंगे, जिसका नाम है `search_courses` लेकिन आप कई फ़ंक्शंस बना सकते हैं।

> **महत्वपूर्ण** : फ़ंक्शंस को LLM के सिस्टम संदेश में शामिल किया जाता है और वे आपके लिए उपलब्ध टोकन की संख्या में गिने जाते हैं।

नीचे, हम फ़ंक्शंस को आइटम की एक ऐरे के रूप में बनाते हैं। प्रत्येक आइटम flat Responses API फ़ॉर्मैट में एक टूल है, जिसमें ये प्रॉपर्टीज़ हैं `type`, `name`, `description` और `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

आइए नीचे हर फ़ंक्शन इंस्टेंस का अधिक विस्तार से वर्णन करें:

- `name` - उस फ़ंक्शन का नाम जिसे हम कॉल करवाना चाहते हैं।
- `description` - यह फ़ंक्शन के काम करने के तरीके का विवरण है। यहाँ विशिष्ट और स्पष्ट होना महत्वपूर्ण है।
- `parameters` - उन मानों और फ़ॉर्मैट की सूची जिन्हें आप चाहते हैं कि मॉडल अपनी प्रतिक्रिया में तैयार करे। पैरामीटर ऐरे में आइटम होते हैं, जिनमें ये प्रॉपर्टीज़ होती हैं:
  1.  `type` - प्रॉपर्टीज़ का डेटा प्रकार, जिसमें उन्हें संग्रहीत किया जाएगा।
  1.  `properties` - उन विशिष्ट मानों की सूची जिन्हें मॉडल अपनी प्रतिक्रिया के लिए इस्तेमाल करेगा
      1. `name` - कुंजी उस प्रॉपर्टी का नाम है जिसका उपयोग मॉडल अपनी फ़ॉर्मैट की गई प्रतिक्रिया में करेगा, उदाहरण के लिए, `product`.
      1. `type` - इस प्रॉपर्टी का डेटा प्रकार, उदाहरण के लिए, `string`.
      1. `description` - इस विशिष्ट प्रॉपर्टी का विवरण।

एक वैकल्पिक प्रॉपर्टी भी है `required` - फ़ंक्शन कॉल पूरा करने के लिए आवश्यक प्रॉपर्टी।

### चरण 3 - फ़ंक्शन कॉल करना

फ़ंक्शन निर्धारित करने के बाद, अब हमें इसे Responses API के कॉल में शामिल करना होगा। हम अनुरोध में `tools` जोड़कर ऐसा करते हैं। इस मामले में `tools=functions`.

इसे सेट करने का एक विकल्प यह भी है `tool_choice` पर `auto`. इसका मतलब है कि हम खुद फ़ंक्शन निर्धारित करने के बजाय, उपयोगकर्ता के संदेश के आधार पर LLM को यह तय करने देंगे कि किस फ़ंक्शन को कॉल किया जाना चाहिए।

नीचे कुछ कोड दिया गया है, जहाँ हम `client.responses.create`को कॉल करते हैं। ध्यान दें कि हमने `tools=functions` और `tool_choice="auto"` कैसे सेट किया है, जिससे LLM को यह चुनने की सुविधा मिलती है कि दिए गए फ़ंक्शंस को कब कॉल करना है:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

अब लौटाई गई प्रतिक्रिया में एक `function_call` आइटम शामिल है `response.output` जो इस तरह दिखता है:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

यहाँ हम देख सकते हैं कि फ़ंक्शन `search_courses` को कॉल किया गया और किन आर्ग्युमेंट्स के साथ, जैसा कि JSON प्रतिक्रिया की `arguments` प्रॉपर्टी में सूचीबद्ध है।

LLM इस नतीजे पर पहुँचा कि फ़ंक्शन के आर्ग्युमेंट्स के अनुरूप डेटा वही है जो उसे Responses API कॉल में दिए गए मान से निकाला गया था `input` पैरामीटर में। नीचे `messages` मान याद दिलाने के लिए दिया गया है:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

जैसा कि आप देख सकते हैं, `student`, `Azure` और `beginner` को इससे निकाला गया `messages` और फ़ंक्शन के इनपुट के रूप में सेट किया गया। इस तरह फ़ंक्शंस का उपयोग करना प्रॉम्प्ट से जानकारी निकालने के साथ-साथ LLM को संरचना देने और दोबारा इस्तेमाल की जा सकने वाली कार्यक्षमता उपलब्ध कराने का एक बेहतरीन तरीका है।

अब हमें देखना होगा कि हम इसे अपने ऐप में कैसे इस्तेमाल कर सकते हैं।

## ऐप्लिकेशन में फ़ंक्शन कॉल एकीकृत करना

LLM से फ़ॉर्मैट की गई प्रतिक्रिया की जाँच करने के बाद, अब हम इसे किसी ऐप्लिकेशन में एकीकृत कर सकते हैं।

### प्रवाह को प्रबंधित करना

इसे अपने ऐप्लिकेशन में एकीकृत करने के लिए, आइए ये चरण अपनाएँ:

1. सबसे पहले, OpenAI सेवाओं को कॉल करें और प्रतिक्रिया से फ़ंक्शन कॉल आइटम निकालें। `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. अब हम Microsoft Learn API को कॉल करके पाठ्यक्रमों की सूची प्राप्त करने वाला फ़ंक्शन परिभाषित करेंगे:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   ध्यान दें कि अब हम एक वास्तविक Python फ़ंक्शन बनाते हैं, जो `functions` वैरिएबल में दिए गए फ़ंक्शन नामों से मेल खाता है। हम आवश्यक डेटा प्राप्त करने के लिए वास्तविक बाहरी API कॉल भी कर रहे हैं। इस मामले में, हम प्रशिक्षण मॉड्यूल खोजने के लिए Microsoft Learn API का उपयोग करते हैं।

ठीक है, हमने `functions` वैरिएबल और उनसे संबंधित Python फ़ंक्शन बना लिए। हम LLM को कैसे बताएँ कि इन दोनों को एक-दूसरे से कैसे जोड़ा जाए, ताकि हमारा Python फ़ंक्शन कॉल हो?

1. यह देखने के लिए कि क्या हमें Python फ़ंक्शन कॉल करने की आवश्यकता है, हमें LLM की प्रतिक्रिया में देखना होगा कि क्या उसमें `function_call` आइटम मौजूद है और बताए गए फ़ंक्शन को कॉल करना होगा। नीचे बताया गया जाँच करने का तरीका देखें:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   कोड की ये तीन पंक्तियाँ फ़ंक्शन का नाम और आर्ग्युमेंट्स निकालकर कॉल करती हैं:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   नीचे हमारा कोड चलाने से प्राप्त आउटपुट दिया गया है:

   **आउटपुट**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. अब हम अपडेट किया गया संदेश, `messages` LLM को भेजेंगे, ताकि हमें API के JSON फ़ॉर्मैट वाली प्रतिक्रिया के बजाय प्राकृतिक भाषा में जवाब मिल सके।

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **आउटपुट**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## असाइनमेंट

Azure OpenAI Function Calling के बारे में अपनी सीख जारी रखने के लिए, आप ये बना सकते हैं:

- फ़ंक्शन के और पैरामीटर, जो शिक्षार्थियों को अधिक पाठ्यक्रम खोजने में मदद कर सकते हैं।
- एक और फ़ंक्शन कॉल बनाएँ, जो शिक्षार्थी से उसकी मातृभाषा जैसी अधिक जानकारी ले
- फ़ंक्शन कॉल और/या API कॉल से कोई उपयुक्त पाठ्यक्रम न मिलने पर त्रुटि प्रबंधन बनाएँ

संकेत: [Learn API संदर्भ दस्तावेज़](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) पृष्ठ देखें कि यह डेटा कहाँ और कैसे उपलब्ध है।

## बहुत बढ़िया काम! अपनी यात्रा जारी रखें

इस पाठ को पूरा करने के बाद, हमारा [जनरेटिव AI लर्निंग संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें, ताकि जनरेटिव AI के अपने ज्ञान को और बेहतर बना सकें!

पाठ 12 पर जाएँ, जहाँ हम देखेंगे कि कैसे [AI अनुप्रयोगों के लिए UX डिज़ाइन करें](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->