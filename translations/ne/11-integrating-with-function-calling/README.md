# फङ्सन कलिङ्गसँग एकीकरण

[![फङ्सन कलिङ्गसँग एकीकरण](../../../translated_images/ne/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

पूर्व पाठहरूमा तपाईंले धेरै कुरा सिक्नुभयो। यद्यपि, हामी अझ सुधार गर्न सक्दछौं। यस्ता केही कुरा छन् जुन हामीले सम्बोधन गर्न सक्छौं जस्तै कि हामी कसरी बढी सुसंगत प्रतिक्रिया ढाँचा प्राप्त गर्न सक्छौं जसले प्रतिक्रियासँग काम गर्न सजिलो बनाउँछ। साथै, हामी हाम्रो अनुप्रयोगलाई अझ समृद्ध बनाउनका लागि अन्य स्रोतहरूबाट डेटा थप्न चाहन सक्छौं।

माथि उल्लेख गरिएका समस्याहरू यस अध्यायले सम्बोधन गर्न खोजेको कुरा हुन्।

## परिचय

यस पाठले समेट्नेछ:

- फङ्सन कलिङ्ग के हो र यसको प्रयोगका केसहरू के हुन् भनेर वर्णन गर्नु।
- Azure OpenAI प्रयोग गरी फङ्सन कल कसरी सिर्जना गर्ने।
- फङ्सन कललाई अनुप्रयोगमा कसरी एकीकृत गर्ने।

## सिक्ने लक्ष्य

यस पाठको अन्त्यतिर तपाईं सक्षम हुनुहुनेछ:

- फङ्सन कलिङ्ग प्रयोग गर्ने उद्देश्य बुझाउन।
- Azure OpenAI सेवा प्रयोग गरी फङ्सन कॉल सेटअप गर्न।
- तपाईंको अनुप्रयोगको प्रयोग केसका लागि प्रभावकारी फङ्सन कलहरू डिजाइन गर्न।

## परिदृश्य: हाम्रो च्याटबटलाई फङ्सनहरूसँग सुधार गर्दै

यस पाठका लागि, हामी हाम्रो शिक्षा स्टार्टअपका लागि एउटा सुविधा निर्माण गर्न चाहन्छौं जसले प्रयोगकर्ताहरूलाई च्याटबटको माध्यमबाट प्राविधिक कोर्सहरू खोज्न अनुमति दिन्छ। हामी उनीहरूको कौशल स्तर, वर्तमान भूमिका र रुचि रहेको प्रविधि अनुसार कोर्सहरू सिफारिस गर्नेछौं।

यस परिदृश्य पूरा गर्न, हामी निम्न संयोजन प्रयोग गर्नेछौं:

- `Azure OpenAI` प्रयोग गरी प्रयोगकर्ताका लागि च्याट अनुभव सिर्जना गर्ने।
- `Microsoft Learn Catalog API` प्रयोग गरी प्रयोगकर्ताको अनुरोध अनुसार कोर्सहरू फेला पार्न मद्दत गर्ने।
- `Function Calling` प्रयोग गरी प्रयोगकर्ताको सोधपुछलाई फङ्सनमा पठाएर API अनुरोध गर्ने।

सुरु गर्नका लागि, हामी किन फङ्सन कलिङ्ग प्रयोग गर्न चाहन्छौं भनेर हेरौं:

## किन फङ्सन कलिङ्ग

फङ्सन कलिङ्गअघि, LLM बाट प्राप्त प्रतिक्रियाहरू असंरचित र अस्थिर हुन्थे। विकासकर्ताहरूले प्रत्येक प्रतिक्रियाको विविधता सम्हाल्न जटिल मान्यताको कोड लेख्नुपर्थ्यो। प्रयोगकर्ताहरूले "स्टकहोममा हालको मौसम कस्तो छ?" जस्ता प्रश्नका उत्तर पाउन सकेनन्। यसको कारण मोडेलहरू प्रशिक्षणको समयमा रहेको डाटामा सीमित थिए।

फङ्सन कलिङ्ग Azure OpenAI सेवाको एउटा सुविधा हो जुन निम्न सीमितताहरू माथि पार पाउन प्रयोग गरिन्छ:

- **सुसंगत प्रतिक्रिया ढाँचा**। यदि हामी प्रतिक्रिया ढाँचालाई राम्रोसँग नियन्त्रण गर्न सक्छौं भने हामी प्रतिक्रियालाई सजिलै अरू प्रणालीमा सुचारु रूपमा एकीकृत गर्न सक्छौं।
- **बाह्य डेटा**। एक च्याट सन्दर्भमा अनुप्रयोगका अन्य स्रोतहरूबाट डेटा प्रयोग गर्न सक्ने क्षमता।

## परिदृश्यमार्फत समस्याको चित्रण

> तल दिइएको परिदृश्य चलाउन चाहनुहुन्छ भने हामी तपाईंलाई [समावेश गरिएको नोटबुक](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) प्रयोग गर्न सिफारिस गर्छौं। तपाईंले मात्र पढेर पनि हामीले देखाउन खोजेको समस्या बुझ्न सक्नुहुन्छ जहाँ फङ्सनहरूले समस्या समाधान गर्न मद्दत गर्छन्।

हामी प्रतिक्रिया ढाँचा समस्यालाई स्पष्ट गर्ने उदाहरण हेरौं:

मानौं हामी विद्यार्थीहरूको डाटाबेस सिर्जना गर्न चाहन्छौं जसले तिनीहरूलाई उपयुक्त कोर्स सुझाव दिन सकोस्। तल दुई विद्यार्थीहरूको विवरणहरू छन् जुन डाटामा धेरै समान छन्।

1. हाम्रो Azure OpenAI स्रोतमा जडान सिर्जना गर्नुहोस्:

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

   तलको पायथन कोडले Azure OpenAI मा जडान कन्फिगर गर्दछ। किनभने हामी v1 एन्डपोइन्ट प्रयोग गर्छौं, हामीले मात्र `api_key` र `base_url` सेट गर्नु आवश्यक छ (कुनै `api_version` आवश्यक छैन)।

1. दुई विद्यार्थीको विवरणहरू створ गर्दै, `student_1_description` र `student_2_description` नामक भेरिएबल प्रयोग गरेर।

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   माथि उल्लेखित विद्यार्थी विवरणहरूलाई LLM मा पठाएर डाटा पार्स गर्ने योजना छ। यो डाटा पछि हाम्रो अनुप्रयोगमा प्रयोग गरेर API मा पठाउन वा डाटाबेसमा स्टोर गर्न सकिन्छ।

1. LLM लाई कुन विवरणमध्ये जानकारी निकाल्न र JSON ढाँचामा प्रतिक्रिया दिन निर्देशन दिने दुई समान प्रम्प्टहरू सिर्जना गर्ने:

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

   माथिका प्रम्प्टहरूले LLM लाई जानकारी निकाल्न र JSON ढाँचामा प्रतिक्रिया फर्काउन निर्देशन दिन्छ।

1. प्रम्प्टहरू र Azure OpenAI जडान सेट गरेपछि, हामीले प्रम्प्टहरू LLM लाई `client.responses.create` प्रयोग गरी पठाउनेछौं। प्रम्प्ट `input` मा भण्डारण गरिनेछ र भूमिका `user` मा असाइन गरिनेछ। यो च्याटबटमा प्रयोगकर्ताबाट सन्देश लेखिएको जस्तै अनुकरण गर्न हो।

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

अब हामी दुबै अनुरोधहरू LLM लाई पठाएर प्रतिक्रिया `openai_response1.output_text` बाट प्राप्त गर्नेछौं।

1. अन्तमा, हामी प्रतिक्रिया JSON ढाँचामा रूपान्तरण गर्न `json.loads` कल गर्नेछौं:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   प्रतिक्रिया 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   प्रतिक्रिया 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   यद्यपि प्रम्प्टहरू समान छन् र विवरणहरू मिल्दोजुल्दो छन्, हामीले देख्यौं कि `Grades` सम्पत्तिको मानहरू फरक ढाँचामा छन्, कहिलेकाहीं `3.7` वा `3.7 GPA` ढाँचा प्राप्त हुन्छ।

   यस परिणामको कारण हो कि LLM ले लिखित प्रम्प्टको रूप दिनुभन्दा असंरचित डाटा लिन्छ र असंरचित डाटा फर्काउँछ। हामीसँग संरचित ढाँचा हुनु आवश्यक छ ताकि हामी डेटा स्टोर गर्दा वा प्रयोग गर्दा के अपेक्षा गर्ने थाहा पाउन सकौं।

अब हामी कसरी ढाँचाको समस्या समाधान गर्ने? फङ्सन कलिङ्ग प्रयोग गरेर हामी सुनिश्चित गर्न सक्छौं कि हामीलाई संरचित डेटा प्राप्त हुन्छ। फङ्सन कल प्रयोग गर्दा LLM वास्तवमा कुनै फङ्सन कल गर्दैन वा चलाउँदैन। यसको सट्टा, हामीले LLM लाई जवाफहरूको लागि एउटा संरचना बनाउनेछौं। त्यसपछि ती संरचित प्रतिक्रियाहरू प्रयोग गरी हामी हाम्रो अनुप्रयोगमा कुन फङ्सन चलाउने थाहा पाउँछौं।

![function flow](../../../translated_images/ne/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

त्यसपछि हामी फङ्सनबाट प्राप्त परिणामलाई LLM लाई फिर्ता पठाउन सक्छौं। LLM तब प्रयोगकर्ताको प्रश्नको उत्तर दिन प्राकृतिक भाषामा प्रतिक्रिया दिनेछ।

## फङ्सन कलहरू प्रयोग गर्ने प्रयोग केसेसहरू

फङ्सन कलहरूले तपाईंको अनुप्रयोग सुधार गर्न सक्ने धेरै विभिन्न प्रयोग केसेसहरू छन् जस्तै:

- **बाह्य उपकरण कल गर्ने**। च्याटबटहरू प्रयोगकर्ताका प्रश्नहरूको उत्तर दिन उत्कृष्ट हुन्छन्। फङ्सन कल प्रयोग गरी, च्याटबटहरूले प्रयोगकर्ताको सन्देशबाट केही कार्य सम्पन्न गर्न सक्छन्। उदाहरणका लागि, विद्यार्थीले च्याटबटलाई भन्न सक्छन् "मेरो प्रशिक्षकलाई एक इमेल पठाउनुहोस् कि मलाई यो विषयमा थप सहयोग चाहिन्छ"। यो `send_email(to: string, body: string)` नामक फङ्सन कल गर्न सक्छ।

- **API वा डाटाबेस क्वेरीज सिर्जना गर्ने**। प्रयोगकर्ताहरू प्राकृतिक भाषामा जानकारी खोज्न सक्छन् जुन फर्मेट गरिएको क्वेरी वा API अनुरोधमा परिणत हुन्छ। उदाहरणका लागि, शिक्षकले सोध्न सक्छन् "अन्तिम असाइनमेन्ट पूरा गरेको विद्यार्थीहरू को हुन?" जसले `get_completed(student_name: string, assignment: int, current_status: string)` नामक फङ्सन कल गर्दछ।

- **संरचित डाटा सिर्जना गर्ने**। प्रयोगकर्ताहरूले एउटा ब्लक टेक्स्ट वा CSV लिन सक्छन् र महत्त्वपूर्ण जानकारी निकाल्न LLM प्रयोग गर्न सक्छन्। उदाहरणका लागि, विद्यार्थीले Wikipedia को शान्ति सम्झौताका बारेमा लेखलाई AI फ्ल्यासकार्डहरू बनाउन रूपान्तरण गर्न सक्छन्। यो `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)` नामक फङ्सन प्रयोग गरेर गर्न सकिन्छ।

## पहिलो फङ्सन कल सिर्जना गर्दै

फङ्सन कल सिर्जना गर्ने प्रक्रिया ३ मुख्य चरणहरूमा हुन्छ:

१. तपाईंका फङ्सनहरूको सूची (टुलहरू) र प्रयोगकर्ता सन्देश प्रयोग गरी Responses API कल गर्ने।
२. मोडेलको प्रतिक्रिया पढेर कार्य सम्पन्न गर्ने जस्तै फङ्सन वा API कल गर्ने।
३. तपाईंको फङ्सनबाट प्राप्त प्रतिक्रियासँग फेरि Responses API कल गरी त्यो जानकारी प्रयोगकर्ता प्रतिक्रियामा समावेश गर्ने।

![LLM Flow](../../../translated_images/ne/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### चरण १ - सन्देशहरू सिर्जना गर्दै

पहिलो चरण प्रयोगकर्ता सन्देश सिर्जना गर्नु हो। यो गतिशील रूपमा पाठ इन्पुटको मान लिएर असाइन गर्न सकिन्छ भने तपाईं यहाँ पनि मान असाइन गर्न सक्नुहुन्छ। यदि तपाईं पहिलो पटक Responses API सँग काम गर्दै हुनुहुन्छ भने, हामीले सन्देशको `role` र `content` परिभाषित गर्न आवश्यक छ।

`role` हुन सक्छ `system` (नियमहरू सिर्जना गर्दै), `assistant` (मोडेल), वा `user` (अन्तिम प्रयोगकर्ता)। फङ्सन कलिङ्गका लागि, हामी यो `user` र एउटा उदाहरण प्रश्न असाइन गर्नेछौं।

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

फरक फरक भूमिकाहरू असाइन गर्दा LLM लाई स्पष्ट हुन्छ कि केही कुरा सिस्टम भन्छ वा प्रयोगकर्ताले भन्छ, जसले अन्तरवार्ता इतिहास निर्माण गर्न मद्दत गर्दछ जुन LLM फलो गर्न सक्छ।

### चरण २ - फङ्सनहरू सिर्जना गर्दै

अर्को, हामी फङ्सन र त्यसका प्यारामीटर्स परिभाषित गर्नेछौं। यहाँ हामी एउटा मात्र फङ्सन `search_courses` प्रयोग गर्नेछौं तर तपाईं धेरै फङ्सनहरू सिर्जना गर्न सक्नुहुन्छ।

> **महत्त्वपूर्ण** : फङ्सनहरू LLM लाई पठाइने सिस्टम सन्देशमा समावेश हुन्छन् र यसले तपाईंको उपलब्ध टोकनहरूको गणनामा समावेश हुन्छ।

तल, हामी फङ्सनहरूलाई वस्तुको एरेको रूपमा सिर्जना गर्छौं। प्रत्येक वस्तु फ्ल्याट Responses API ढाँचामा एउटा टुल हो, जसका गुणहरू हुन् `type`, `name`, `description` र `parameters`:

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

तल हामी प्रत्येक फङ्सन उदाहरणलाई विस्तृत रूपमा वर्णन गर्नेछौं:

- `name` - हामी कल गराउन चाहने फङ्सनको नाम।
- `description` - फङ्सन कसरी काम गर्छ भन्ने स्पष्ट र विशेष वर्णन।
- `parameters` - मोडेलको प्रतिक्रियामा उत्पादन गर्नुपर्ने मान र ढाँचाको सूची। प्यारामीटर्स एरेको वस्तुहरूमा निम्न गुणहरू हुन्छन्:
  १. `type` - गुणहरू भण्डारण हुने डाटा प्रकार।
  २. `properties` - मोडेलले प्रतिक्रिया दिने विशेष मानहरूको सूची।
      १. `name` - कुञ्जी जसलाई मोडेलले आफ्नो प्रतिक्रिया ढाँचामा प्रयोग गर्नेछ, उदाहरणका लागि `product` ।
      २. `type` - गुणको डाटा प्रकार, उदाहरणका लागि `string`।
      ३. `description` - विशेष गुणको वर्णन।

त्यहाँ वैकल्पिक गुण `required` पनि छ - जुन फङ्सन कल पूरा गर्न आवश्यक हुन्छ।

### चरण ३ - फङ्सन कल गर्ने

फङ्सन परिभाषा गरे पछि, अब हामी यसलाई Responses API कलमा समावेश गर्नुपर्छ। हामी यो गर्न अनुरोधमा `tools` थपेर गर्छौं। यस अवस्थामा `tools=functions`।

एक विकल्प छ `tool_choice` लाई `auto` मा सेट गर्ने। यसको अर्थ हो हामी LLM लाई प्रयोगकर्ता सन्देशको आधारमा कुन फङ्सन कल गर्ने निर्णय गर्न दिनेछौं, हामी आफैं असाइन गर्दैनौं।

तलको कोडमा हामी `client.responses.create` कल गर्छौं, नोट गर्नुहोस् कसरी हामीले `tools=functions` र `tool_choice="auto"` सेट गरेका छौं र यसले LLM लाई दिइएका फङ्सनहरू कहिले कल गर्ने निर्णय दिन्छ:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

प्रतिक्रियामा अहिले `function_call` वस्तु `response.output` मा यस प्रकार देखिन्छ:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

यहाँ हामीले देख्न सक्छौं कि फङ्सन `search_courses` कल भएको थियो र कुन आर्गुमेन्टहरूसँग, जसको विवरण JSON प्रतिक्रियाको `arguments` गुणमा छ।

निष्कर्षमा, LLM ले फङ्सनका आर्गुमेन्टहरूमा डेटा मिलाउन सफल भयो किनभने यसले Responses API कलमा `input` प्यारामीटरमा दिइएको मानबाट सूचना निकालिरहेको थियो। तल `messages` मान सम्झाइरहेको छ:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

जस्तै तपाईं देख्न सक्नुहुन्छ, `student`, `Azure` र `beginner` लाई `messages` बाट निकालेर फङ्सनको इनपुटको रूपमा सेट गरियो। यसरी फङ्सनहरू प्रयोग गर्नु उपयुक्त जानकारी निकाल्न मात्र होइन, LLM लाई संरचित बनाउन र पुनःप्रयोग हुने कार्यक्षमता बनाउन पनि राम्रो माध्यम हो।

अब हामी हेरौं कि यसलाई हाम्रो अनुप्रयोगमा कसरी प्रयोग गर्ने।

## फङ्सन कलहरू अनुप्रयोगमा एकीकृत गर्दै

LLM बाट प्राप्त सुसंगत प्रतिक्रियालाई परीक्षण गरेपछि, अब हामी यसलाई अनुप्रयोगमा एकीकृत गर्न सक्छौं।

### प्रवाह व्यवस्थापन

हाम्रो अनुप्रयोगमा यसलाई एकीकृत गर्न, तलका कदमहरू लिऔं:

१. पहिलो, OpenAI सेवाहरूलाई कल गरी प्रतिक्रिया `output` बाट फङ्सन कल आइटमहरू निकाल्नुहोस्।

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

१. अब हामी Microsoft Learn API कल गर्ने फङ्सन परिभाषित गर्नेछौं जुन कोर्सहरूको सूची ल्याउनेछ:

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

   यहाँ हामीले एउटा वास्तविक पायथन फङ्सन सिर्जना गर्यौं जसले `functions` भेरिएबलमा दिइएका फङ्सन नामहरूमा मेल खान्छ। हामी वास्तवमा बाह्य API कलहरू गर्दैछौं आवश्यक डाटा ल्याउन। यस अवस्थामा हामी Microsoft Learn API सँग प्रत्यक्ष खोज गर्दैछौं।

ठीक छ, अब हामीसँग `functions` भेरिएबलहरू र सो अनुसारको पायथन फङ्सन तयार भयो, हामी LLM लाई कसरी भन्न सक्छौं यी दुईलाई मिलाएर हाम्रो पायथन फङ्सन कल होस्?

१. पायथन फङ्सन कल आवश्यक छ कि छैन भनेर हेर्न हामीले LLM को प्रतिक्रिया भित्र `function_call` वस्तु छ कि छैन भनेर जाँच गर्नुपर्छ र त्यसपछि सो फङ्सन कल गर्नुपर्छ। तल कसरी जाँच गर्ने देखाइएको छ:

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

   यी तीन लाइनहरूले फङ्सन नाम, आर्गुमेन्टहरू निकाल्ने र कल गर्ने सुनिश्चित गर्छन्:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   तलको आउटपुट हाम्रो कोड चलाउँदा आएको हो:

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

१. अब हामी अद्यावधिक सन्देश `messages` लाई LLM पठाउनेछौं ताकि प्रयोगकर्तालाई API JSON ढाँचाको सट्टा प्राकृतिक भाषा प्रतिक्रिया प्राप्त होस्।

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

## असाइनमेन्ट

Azure OpenAI Function Calling को तपाईंको सिकाइ जारी राख्न तपाईं निर्माण गर्न सक्नुहुन्छ:

- फंक्सनका थप प्यारामिटरहरू जसले सिकिरहेका व्यक्तिलाई अधिक कक्षाहरू खोज्न मद्दत गर्न सक्छ।
- अर्को फंक्सन कल सिर्जना गर्नुहोस् जसले सिक्ने व्यक्तिको मूल भाषा जस्ता थप जानकारी लिन्छ।
- फंक्सन कल र/वा API कलले उपयुक्त कक्षाहरू फिर्ता नगरेमा error handling सिर्जना गर्नुहोस्।

सुझाव: [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) पृष्ठमा जानुहोस् कि यो डेटा कसरी र कहाँ उपलब्ध छ हेर्न।

## उत्कृष्ट काम! यात्रा जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेर्नुस् र आफ्नो Generative AI ज्ञान बढाउँदै जानुहोस्!

पाठ 12 मा जानुहोस्, जहाँ हामी [AI अनुप्रयोगहरूको लागि UX डिजाइन गर्ने तरिका](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) बारे हेर्ने छौं!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->