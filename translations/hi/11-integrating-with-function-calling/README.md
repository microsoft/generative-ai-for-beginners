# फ़ंक्शन कॉलिंग के साथ एकीकरण

[![फ़ंक्शन कॉलिंग के साथ एकीकरण](../../../translated_images/hi/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

पिछले पाठों में आपने अब तक काफ़ी कुछ सीखा है। हालाँकि, हम इसे और बेहतर बना सकते हैं। कुछ ऐसी चीज़ें हैं जिन पर हम काम कर सकते हैं—जैसे कि जवाब का फ़ॉर्मैट अधिक सुसंगत बनाना, ताकि बाद के चरणों में उस जवाब के साथ काम करना आसान हो। साथ ही, हम अपने ऐप्लिकेशन को और बेहतर बनाने के लिए अन्य स्रोतों से डेटा जोड़ना चाह सकते हैं।

इस अध्याय में ऊपर बताई गई समस्याओं का समाधान किया जाएगा।

## परिचय

इस पाठ में हम इन विषयों पर चर्चा करेंगे:

- बताएँ कि फ़ंक्शन कॉलिंग क्या है और इसका उपयोग किन कामों में किया जाता है।
- Azure OpenAI का उपयोग करके फ़ंक्शन कॉल बनाना।
- किसी ऐप्लिकेशन में फ़ंक्शन कॉल को एकीकृत करने का तरीका।

## सीखने के लक्ष्य

इस पाठ के अंत तक, आप यह कर पाएँगे:

- फ़ंक्शन कॉलिंग का उपयोग करने का उद्देश्य समझाना।
- Azure OpenAI Service का उपयोग करके फ़ंक्शन कॉल सेट अप करना।
- अपने ऐप्लिकेशन के उपयोग के मामले के लिए प्रभावी फ़ंक्शन कॉल डिज़ाइन करना।

## परिदृश्य: फ़ंक्शंस की मदद से हमारे चैटबॉट को बेहतर बनाना

इस पाठ में, हम अपने शिक्षा स्टार्टअप के लिए एक ऐसी सुविधा बनाना चाहते हैं जिससे उपयोगकर्ता चैटबॉट की मदद से तकनीकी पाठ्यक्रम खोज सकें। हम ऐसे पाठ्यक्रम सुझाएँगे जो उनके कौशल स्तर, मौजूदा भूमिका और रुचि की तकनीक के अनुकूल हों।

इस परिदृश्य को पूरा करने के लिए, हम इनका संयोजन उपयोग करेंगे:

- `Azure OpenAI` उपयोगकर्ता के लिए चैट अनुभव बनाने के लिए।
- `Microsoft Learn Catalog API` उपयोगकर्ता के अनुरोध के आधार पर पाठ्यक्रम खोजने में उनकी मदद करने के लिए।
- `Function Calling` उपयोगकर्ता की क्वेरी लेकर API अनुरोध करने के लिए उसे किसी फ़ंक्शन को भेजने के लिए।

शुरू करने के लिए, आइए पहले देखें कि हम फ़ंक्शन कॉलिंग का उपयोग क्यों करना चाहेंगे:

## फ़ंक्शन कॉलिंग क्यों

फ़ंक्शन कॉलिंग से पहले, LLM के जवाब असंरचित और असंगत होते थे। डेवलपर को यह सुनिश्चित करने के लिए जटिल सत्यापन कोड लिखना पड़ता था कि वे जवाब के हर रूप को संभाल सकें। उपयोगकर्ता यह नहीं पूछ सकते थे, “स्टॉकहोम में अभी मौसम कैसा है?” ऐसा इसलिए था क्योंकि मॉडल केवल उस समय तक के डेटा पर आधारित होते थे जिस समय उन्हें प्रशिक्षित किया गया था।

Azure OpenAI Service की फ़ंक्शन कॉलिंग सुविधा इन सीमाओं को दूर करती है:

- **सुसंगत जवाब का फ़ॉर्मैट**. अगर हम जवाब के फ़ॉर्मैट को बेहतर ढंग से नियंत्रित कर सकें, तो बाद के चरणों में उसे अन्य सिस्टम के साथ एकीकृत करना आसान हो जाएगा।
- **बाहरी डेटा**. चैट के संदर्भ में किसी ऐप्लिकेशन के अन्य स्रोतों से डेटा इस्तेमाल करने की क्षमता।

## एक परिदृश्य के ज़रिए समस्या को समझना

> हम आपको इस्तेमाल करने की सलाह देते हैं [शामिल नोटबुक](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) अगर आप नीचे दिया गया परिदृश्य चलाना चाहते हैं। आप इसे पढ़कर भी समझ सकते हैं—हम यह दिखाने की कोशिश कर रहे हैं कि फ़ंक्शंस किस तरह इस समस्या का समाधान करने में मदद कर सकते हैं।

आइए, उस उदाहरण को देखें जो जवाब के फ़ॉर्मैट से जुड़ी समस्या को स्पष्ट करता है:

मान लीजिए कि हम छात्रों का एक डेटाबेस बनाना चाहते हैं, ताकि उन्हें सही पाठ्यक्रम सुझा सकें। नीचे छात्रों के दो विवरण दिए गए हैं जिनमें मौजूद डेटा काफ़ी हद तक एक जैसा है।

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

   नीचे Azure OpenAI से कनेक्शन कॉन्फ़िगर करने के लिए कुछ Python कोड दिया गया है। चूँकि हम v1 endpoint का उपयोग करते हैं, इसलिए हमें केवल यह सेट करना होगा `api_key` और `base_url` (नहीं `api_version` ज़रूरी है).

1. वेरिएबल का उपयोग करके छात्रों के दो विवरण बनाना `student_1_description` और `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   हम ऊपर दिए गए छात्रों के विवरणों को पार्स करने के लिए LLM को भेजना चाहते हैं। इस डेटा का उपयोग बाद में हमारे ऐप्लिकेशन में किया जा सकता है और इसे API को भेजा या डेटाबेस में संग्रहीत किया जा सकता है।

1. आइए, दो एक जैसे प्रॉम्प्ट बनाएँ, जिनमें हम LLM को बताएँ कि हमें कौन-सी जानकारी चाहिए:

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

   ऊपर दिए गए प्रॉम्प्ट LLM को जानकारी निकालने और जवाब को JSON फ़ॉर्मैट में लौटाने का निर्देश देते हैं।

1. प्रॉम्प्ट और Azure OpenAI से कनेक्शन सेट अप करने के बाद, अब हम LLM को प्रॉम्प्ट भेजेंगे। इसके लिए हम इस्तेमाल करेंगे `client.responses.create`। हम प्रॉम्प्ट को इसमें संग्रहीत करते हैं `input` वेरिएबल और भूमिका असाइन करते हैं `user`। ऐसा इसलिए है ताकि चैटबॉट पर उपयोगकर्ता द्वारा लिखा गया संदेश दर्शाया जा सके।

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

अब हम दोनों अनुरोध LLM को भेज सकते हैं और इस तरह जवाब ढूँढ़कर प्राप्त उत्तर की जाँच कर सकते हैं `openai_response1.output_text`.

1. अंत में, हम कॉल करके जवाब को JSON फ़ॉर्मैट में बदल सकते हैं `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   जवाब 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   जवाब 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   हालाँकि प्रॉम्प्ट एक जैसे हैं और विवरण भी मिलते-जुलते हैं, फिर भी हम देखते हैं कि इस प्रॉपर्टी के मान `Grades` अलग-अलग फ़ॉर्मैट में हैं; कभी-कभी हमें फ़ॉर्मैट `3.7` या `3.7 GPA` भी मिल सकता है।

   ऐसा इसलिए होता है क्योंकि LLM लिखित प्रॉम्प्ट के रूप में असंरचित डेटा लेता है और असंरचित डेटा ही लौटाता है। हमें एक संरचित फ़ॉर्मैट चाहिए, ताकि डेटा संग्रहीत या इस्तेमाल करते समय हमें पता हो कि क्या अपेक्षा करनी है।

तो हम फ़ॉर्मैट की इस समस्या को कैसे हल करें? फ़ंक्शन कॉलिंग का उपयोग करके हम यह सुनिश्चित कर सकते हैं कि हमें संरचित डेटा मिले। फ़ंक्शन कॉलिंग का उपयोग करते समय, LLM वास्तव में किसी फ़ंक्शन को कॉल या चलाता नहीं है। इसके बजाय, हम LLM के जवाबों के लिए एक संरचना बनाते हैं जिसका उसे पालन करना होता है। फिर हम उन संरचित जवाबों के आधार पर तय करते हैं कि अपने ऐप्लिकेशन में कौन-सा फ़ंक्शन चलाना है।

![फ़ंक्शन का प्रवाह](../../../translated_images/hi/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

इसके बाद, हम फ़ंक्शन से लौटाए गए परिणाम को लेकर LLM को वापस भेज सकते हैं। फिर LLM उपयोगकर्ता की क्वेरी का जवाब देने के लिए स्वाभाविक भाषा में उत्तर देगा।

## फ़ंक्शन कॉल के उपयोग के मामले

ऐसे कई उपयोग के मामले हैं जहाँ फ़ंक्शन कॉल आपके ऐप को बेहतर बना सकते हैं, जैसे:

- **बाहरी टूल कॉल करना**. चैटबॉट उपयोगकर्ताओं के सवालों के जवाब देने में बहुत अच्छे होते हैं। फ़ंक्शन कॉलिंग की मदद से, चैटबॉट उपयोगकर्ताओं के संदेशों का इस्तेमाल करके कुछ काम पूरे कर सकते हैं। उदाहरण के लिए, कोई छात्र चैटबॉट से कह सकता है, “मेरे प्रशिक्षक को ईमेल भेजकर बताएँ कि मुझे इस विषय में और मदद चाहिए।” इससे यह फ़ंक्शन कॉल किया जा सकता है `send_email(to: string, body: string)`

- **API या डेटाबेस क्वेरी बनाना**. उपयोगकर्ता स्वाभाविक भाषा में जानकारी खोज सकते हैं, जिसे फ़ॉर्मैट की गई क्वेरी या API अनुरोध में बदला जाता है। उदाहरण के लिए, कोई शिक्षक पूछ सकता है, “किन छात्रों ने पिछला असाइनमेंट पूरा किया?” इससे इस नाम वाला फ़ंक्शन कॉल किया जा सकता है `get_completed(student_name: string, assignment: int, current_status: string)`

- **संरचित डेटा बनाना**. उपयोगकर्ता टेक्स्ट के किसी हिस्से या CSV का उपयोग करके LLM से महत्वपूर्ण जानकारी निकलवा सकते हैं। उदाहरण के लिए, कोई छात्र शांति समझौतों पर लिखे विकिपीडिया लेख को AI फ़्लैशकार्ड बनाने के लिए बदल सकता है। यह इस नाम के फ़ंक्शन का उपयोग करके किया जा सकता है `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## अपना पहला फ़ंक्शन कॉल बनाना

फ़ंक्शन कॉल बनाने की प्रक्रिया में तीन मुख्य चरण शामिल हैं:

1. **कॉल करना** अपने फ़ंक्शंस की सूची के साथ Responses API को (टूल्स) और उपयोगकर्ता के संदेश के साथ।
2. **पढ़ना** कोई कार्रवाई करने के लिए मॉडल का जवाब—यानी कोई फ़ंक्शन या API कॉल चलाने के लिए।
3. **करना** अपने फ़ंक्शन से मिले जवाब के साथ Responses API को एक और कॉल, ताकि उस जानकारी का उपयोग करके उपयोगकर्ता के लिए जवाब बनाया जा सके।

![LLM का प्रवाह](../../../translated_images/hi/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### चरण 1 - संदेश बनाना

पहला चरण उपयोगकर्ता का संदेश बनाना है। इसे टेक्स्ट इनपुट का मान लेकर गतिशील रूप से सेट किया जा सकता है, या आप यहाँ कोई मान दे सकते हैं। अगर आप पहली बार Responses API का उपयोग कर रहे हैं, तो हमें यह तय करना होगा `role` और `content` संदेश का।

यह `role` हो सकता है `system` (नियम बनाना), `assistant` (मॉडल के लिए) या `user` (अंतिम उपयोगकर्ता के लिए). फ़ंक्शन कॉलिंग के लिए, हम इसे इस तरह सेट करेंगे `user` और एक उदाहरण प्रश्न।

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

अलग-अलग भूमिकाएँ देने से LLM को स्पष्ट हो जाता है कि कौन-सी बात सिस्टम कह रहा है और कौन-सी उपयोगकर्ता। इससे बातचीत का ऐसा इतिहास बनाने में मदद मिलती है जिस पर LLM आगे काम कर सकता है।

### चरण 2 - फ़ंक्शन बनाना

इसके बाद, हम एक फ़ंक्शन और उसके पैरामीटर तय करेंगे। यहाँ हम केवल एक फ़ंक्शन का उपयोग करेंगे, जिसका नाम है `search_courses` लेकिन आप कई फ़ंक्शन बना सकते हैं।

> **महत्वपूर्ण** : फ़ंक्शंस को LLM के सिस्टम संदेश में शामिल किया जाता है और वे आपके लिए उपलब्ध टोकन की संख्या में गिने जाएँगे।

नीचे, हम फ़ंक्शंस को आइटम की एक ऐरे के रूप में बनाते हैं। Responses API के फ़्लैट फ़ॉर्मैट में हर आइटम एक टूल है, जिसमें ये प्रॉपर्टीज़ होती हैं `type`, `name`, `description` और `parameters`:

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

आइए, नीचे हर फ़ंक्शन इंस्टेंस का विस्तार से वर्णन करें:

- `name` - उस फ़ंक्शन का नाम जिसे हम कॉल करवाना चाहते हैं।
- `description` - यह बताता है कि फ़ंक्शन कैसे काम करता है। यहाँ विशिष्ट और स्पष्ट होना ज़रूरी है।
- `parameters` - उन मानों और फ़ॉर्मैट की सूची जिन्हें आप चाहते हैं कि मॉडल अपने जवाब में दे। पैरामीटर ऐरे में आइटम होते हैं, जिनकी निम्नलिखित प्रॉपर्टीज़ होती हैं:
  1.  `type` - प्रॉपर्टीज़ का डेटा प्रकार, जिसमें मान संग्रहीत किए जाएँगे।
  1.  `properties` - उन विशिष्ट मानों की सूची जिनका उपयोग मॉडल अपने जवाब में करेगा।
      1. `name` - कुंजी, उस प्रॉपर्टी का नाम है जिसका उपयोग मॉडल अपने फ़ॉर्मैट किए गए जवाब में करेगा; उदाहरण के लिए, `product`.
      1. `type` - इस प्रॉपर्टी का डेटा प्रकार; उदाहरण के लिए, `string`.
      1. `description` - इस विशिष्ट प्रॉपर्टी का विवरण।

एक वैकल्पिक प्रॉपर्टी भी है `required` - फ़ंक्शन कॉल पूरा करने के लिए आवश्यक प्रॉपर्टी।

### चरण 3 - फ़ंक्शन कॉल करना

फ़ंक्शन तय करने के बाद, हमें उसे Responses API कॉल में शामिल करना होगा। हम ऐसा अनुरोध में जोड़कर करते हैं `tools` । इस मामले में `tools=functions`.

इसे सेट करने का विकल्प भी है `tool_choice` पर `auto`। इसका अर्थ है कि उपयोगकर्ता के संदेश के आधार पर हम LLM को यह तय करने देंगे कि कौन-सा फ़ंक्शन कॉल किया जाना चाहिए, बजाय इसके कि हम स्वयं उसे चुनें।

नीचे कुछ कोड दिया गया है जिसमें हम कॉल करते हैं `client.responses.create`। ध्यान दें कि हम कैसे सेट करते हैं `tools=functions` और `tool_choice="auto"` इस तरह LLM को यह चुनने का विकल्प देते हैं कि हमारे दिए गए फ़ंक्शंस को कब कॉल करना है:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

अब लौटाए गए जवाब में एक `function_call` आइटम शामिल है `response.output` जो कुछ इस तरह दिखता है:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

यहाँ हम देख सकते हैं कि फ़ंक्शन `search_courses` को कॉल किया गया और उसे कौन-से आर्ग्युमेंट दिए गए; ये JSON जवाब की इस प्रॉपर्टी में सूचीबद्ध हैं `arguments` .

LLM ने फ़ंक्शन के आर्ग्युमेंट के अनुरूप डेटा ढूँढ़ लिया। उसने यह डेटा Responses API कॉल में दिए गए मान से निकाला `input` पैरामीटर में। नीचे इसकी याद दिलाने के लिए `messages` मान दिया गया है:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

जैसा कि आप देख सकते हैं, `student`, `Azure` और `beginner` से निकाला गया था `messages` और फ़ंक्शन के इनपुट के रूप में सेट किया गया। इस तरह फ़ंक्शंस का उपयोग करना प्रॉम्प्ट से जानकारी निकालने का एक बढ़िया तरीका है। इससे LLM को संरचना भी मिलती है और ऐसी कार्यक्षमता मिलती है जिसका दोबारा उपयोग किया जा सकता है।

अब हमें देखना है कि अपने ऐप में इसका उपयोग कैसे कर सकते हैं।

## किसी ऐप्लिकेशन में फ़ंक्शन कॉल एकीकृत करना

LLM से मिले फ़ॉर्मैट किए गए जवाब का परीक्षण करने के बाद, अब हम इसे किसी ऐप्लिकेशन में एकीकृत कर सकते हैं।

### प्रवाह को प्रबंधित करना

इसे अपने ऐप्लिकेशन में एकीकृत करने के लिए, आइए ये चरण अपनाएँ:

1. सबसे पहले, OpenAI सेवाओं को कॉल करें और जवाब से फ़ंक्शन कॉल आइटम निकालें `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. अब हम ऐसा फ़ंक्शन तय करेंगे जो पाठ्यक्रमों की सूची पाने के लिए Microsoft Learn API को कॉल करेगा:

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

   ध्यान दें कि अब हम एक वास्तविक Python फ़ंक्शन बना रहे हैं, जो इसमें दिए गए फ़ंक्शन नामों से मेल खाता है `functions` वेरिएबल। हम अपनी ज़रूरत का डेटा लाने के लिए वास्तविक बाहरी API कॉल भी कर रहे हैं। इस मामले में, हम प्रशिक्षण मॉड्यूल खोजने के लिए Microsoft Learn API का उपयोग करते हैं।

ठीक है, हमने `functions` वेरिएबल और उनसे मेल खाता Python फ़ंक्शन बना लिया है। अब हम LLM को यह कैसे बताएँ कि इन दोनों को एक-दूसरे से कैसे जोड़ना है, ताकि हमारा Python फ़ंक्शन कॉल हो?

1. यह देखने के लिए कि क्या हमें Python फ़ंक्शन कॉल करना है, हमें LLM के जवाब की जाँच करनी होगी कि उसमें कोई `function_call` आइटम है या नहीं। अगर है, तो बताए गए फ़ंक्शन को कॉल करें। नीचे बताया गया है कि यह जाँच कैसे करें:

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

   कोड की ये तीन पंक्तियाँ फ़ंक्शन का नाम और आर्ग्युमेंट निकालती हैं और फिर फ़ंक्शन कॉल करती हैं:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   नीचे हमारा कोड चलाने पर मिलने वाला आउटपुट दिया गया है:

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

1. अब हम अपडेट किया गया संदेश, `messages` LLM को भेजेंगे, ताकि API के JSON फ़ॉर्मैट वाले जवाब के बजाय हमें स्वाभाविक भाषा में जवाब मिल सके।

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

- फ़ंक्शन के और पैरामीटर, जो शिक्षार्थियों को अधिक पाठ्यक्रम ढूँढ़ने में मदद कर सकते हैं।
- एक और फ़ंक्शन कॉल बनाएँ, जो शिक्षार्थी से उसकी मातृभाषा जैसी अधिक जानकारी ले
- फ़ंक्शन कॉल और/या API कॉल से कोई उपयुक्त पाठ्यक्रम न मिलने पर त्रुटि प्रबंधन बनाएँ

संकेत: यह देखने के लिए कि यह डेटा कहाँ और कैसे उपलब्ध है, [Learn API संदर्भ दस्तावेज़](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) पृष्ठ देखें।

## बहुत बढ़िया! अपनी यात्रा जारी रखें

यह पाठ पूरा करने के बाद, अपने Generative AI ज्ञान को और बढ़ाने के लिए हमारा [Generative AI Learning संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें!

पाठ 12 पर जाएँ, जहाँ हम देखेंगे कि [AI अनुप्रयोगों के लिए UX कैसे डिज़ाइन करें](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->