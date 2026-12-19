# फङ्सन कलिङसँग एकीकरण

[![फङ्सन कलिङसँग एकीकरण](../../../translated_images/ne/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

अघिल्ला पाठहरूमा तपाईंले अहिलेसम्म धेरै कुरा सिक्नुभएको छ। तर हामी यसलाई अझ सुधार्न सक्छौँ। सम्बोधन गर्न सकिने केही कुराहरूमा प्रतिक्रिया ढाँचालाई अझ सुसंगत बनाउने तरिका समावेश छ, जसले गर्दा प्रतिक्रियालाई पछि प्रयोग गर्न सजिलो हुन्छ। साथै, हाम्रो अनुप्रयोगलाई अझ उपयोगी बनाउन अन्य स्रोतहरूबाट डेटा थप्न पनि सकिन्छ।

माथि उल्लेख गरिएका समस्याहरू नै यस अध्यायले सम्बोधन गर्न खोजेका विषय हुन्।

## परिचय

यस पाठमा समेटिने विषयहरू:

- फङ्सन कलिङ के हो र यसको प्रयोग कहाँ हुन्छ भनेर व्याख्या गर्ने।
- Azure OpenAI प्रयोग गरी फङ्सन कल सिर्जना गर्ने।
- अनुप्रयोगमा फङ्सन कल एकीकृत गर्ने।

## सिकाइका लक्ष्यहरू

यस पाठको अन्त्यसम्ममा, तपाईंले निम्न कार्य गर्न सक्नुहुनेछ:

- फङ्सन कलिङ प्रयोग गर्नुको उद्देश्य व्याख्या गर्ने।
- Azure OpenAI Service प्रयोग गरी फङ्सन कल सेटअप गर्ने।
- तपाईंको अनुप्रयोगको प्रयोग अवस्थाका लागि प्रभावकारी फङ्सन कलहरू डिजाइन गर्ने।

## परिदृश्य: फङ्सनहरू प्रयोग गरी हाम्रो च्याटबोट सुधार गर्ने

यस पाठमा, हामी हाम्रो शैक्षिक स्टार्टअपका लागि एउटा यस्तो सुविधा बनाउन चाहन्छौँ जसले प्रयोगकर्ताहरूलाई च्याटबोटमार्फत प्राविधिक पाठ्यक्रमहरू खोज्न दिन्छ। हामी प्रयोगकर्ताको सीप स्तर, हालको भूमिका र रुचिको प्रविधिसँग मिल्ने पाठ्यक्रमहरू सिफारिस गर्नेछौँ।

यो परिदृश्य पूरा गर्न, हामी निम्न कुराहरूको संयोजन प्रयोग गर्नेछौँ:

- `Azure OpenAI` प्रयोगकर्ताका लागि च्याट अनुभव सिर्जना गर्न।
- `Microsoft Learn Catalog API` प्रयोगकर्ताको अनुरोधका आधारमा पाठ्यक्रमहरू खोज्न प्रयोगकर्ताहरूलाई मद्दत गर्न।
- `Function Calling` प्रयोगकर्ताको प्रश्न लिएर API अनुरोध गर्न फङ्सनमा पठाउन।

सुरु गर्नुअघि, सबैभन्दा पहिले हामीले फङ्सन कलिङ किन प्रयोग गर्न चाहन्छौँ भन्ने कुरा हेरौँ:

## फङ्सन कलिङ किन प्रयोग गर्ने

फङ्सन कलिङ आउनुअघि, LLM का प्रतिक्रियाहरू असंरचित र असंगत हुन्थे। प्रतिक्रियाका हरेक भिन्नतालाई सम्हाल्न सकिन्छ भन्ने सुनिश्चित गर्न विकासकर्ताहरूले जटिल प्रमाणीकरण कोड लेख्नुपर्थ्यो। प्रयोगकर्ताहरूले “स्टकहोमको हालको मौसम कस्तो छ?” जस्ता प्रश्नको जवाफ पाउन सक्दैनथे। किनभने मोडेलहरूलाई तिनको डेटा तालिम दिइएको समयसम्मको जानकारीमा मात्र सीमित गरिएको थियो।

Azure OpenAI Service मा रहेको फङ्सन कलिङ सुविधा निम्न सीमितताहरू पार गर्न उपयोगी छ:

- **सुसंगत प्रतिक्रिया ढाँचा**. यदि हामीले प्रतिक्रिया ढाँचालाई अझ राम्रोसँग नियन्त्रण गर्न सक्यौँ भने, प्रतिक्रियालाई अन्य प्रणालीहरूमा पछि एकीकृत गर्न सजिलो हुन्छ।
- **बाह्य डेटा**. च्याटको सन्दर्भमा अनुप्रयोगका अन्य स्रोतहरूको डेटा प्रयोग गर्ने क्षमता।

## परिदृश्यमार्फत समस्या देखाउने

> हामी तपाईंलाई [समावेश गरिएको नोटबुक](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) प्रयोग गर्न सुझाव दिन्छौँ। यदि तपाईं तलको परिदृश्य चलाउन चाहनुहुन्छ भने यो प्रयोग गर्नुहोस्। फङ्सनले समाधान गर्न मद्दत गर्न सक्ने समस्या देखाउने प्रयास गर्दा तपाईं यससँगै पढ्न पनि सक्नुहुन्छ।

प्रतिक्रिया ढाँचासम्बन्धी समस्या देखाउने उदाहरण हेरौँ:

मानौँ, हामी विद्यार्थीहरूको डेटा राख्ने डेटाबेस बनाउन चाहन्छौँ, ताकि उनीहरूलाई उपयुक्त पाठ्यक्रम सिफारिस गर्न सकौँ। तल हामीसँग विद्यार्थीका दुई विवरण छन्, जसमा समावेश डेटा निकै मिल्दोजुल्दो छ।

1. हाम्रो Azure OpenAI स्रोतसँग जडान गर्नुहोस्:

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

   तल Azure OpenAI सँगको हाम्रो जडान कन्फिगर गर्ने केही Python कोड छ। हामी v1 endpoint प्रयोग गर्ने भएकाले, हामीले केवल `api_key` र `base_url` (आवश्यक पर्दैन `api_version` सेट गर्नुपर्छ।).

1. भेरिएबलहरू प्रयोग गरी विद्यार्थीका दुई विवरण सिर्जना गर्ने `student_1_description` र `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   हामी माथिका विद्यार्थीका विवरणहरू डेटा विश्लेषण गर्न LLM मा पठाउन चाहन्छौँ। यो डेटा पछि हाम्रो अनुप्रयोगमा प्रयोग गर्न, API मा पठाउन वा डेटाबेसमा भण्डारण गर्न सकिन्छ।

1. हामीलाई आवश्यक जानकारीबारे LLM लाई निर्देशन दिने दुई उस्तै prompt सिर्जना गरौँ:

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

   माथिका prompt हरूले LLM लाई जानकारी निकालेर प्रतिक्रिया JSON ढाँचामा फर्काउन निर्देशन दिन्छन्।

1. Prompt हरू र Azure OpenAI सँगको जडान सेटअप गरेपछि, अब हामी `client.responses.create`प्रयोग गरेर prompt हरू LLM मा पठाउनेछौँ। हामी prompt लाई `input` भेरिएबलमा भण्डारण गर्छौँ र भूमिका `user`लाई दिन्छौँ। यो च्याटबोटमा प्रयोगकर्ताले लेखेको सन्देशको नक्कल गर्नका लागि हो।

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

अब हामी दुवै अनुरोध LLM मा पठाउन सक्छौँ र यसरी प्रतिक्रिया खोजेर प्राप्त जवाफ जाँच्न सक्छौँ `openai_response1.output_text`.

1. अन्त्यमा, हामी `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   प्रतिक्रिया १:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   प्रतिक्रिया २:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Prompt हरू उस्तै र विवरणहरू मिल्दोजुल्दो भए पनि, हामीले `Grades` गुणका मानहरू फरक ढाँचामा देखिन्छन्, किनभने कहिलेकाहीँ हामीले `3.7` वा `3.7 GPA` जस्तो ढाँचा पाउन सक्छौँ।

   यो परिणाम आउनुको कारण LLM ले लेखिएको prompt को रूपमा असंरचित डेटा लिन्छ र असंरचित डेटा नै फर्काउँछ। यो डेटा भण्डारण गर्दा वा प्रयोग गर्दा के अपेक्षा गर्ने भन्ने थाहा पाउन हामीलाई संरचित ढाँचा चाहिन्छ।

त्यसो भए ढाँचासम्बन्धी समस्या कसरी समाधान गर्ने? फङ्सन कलिङ प्रयोग गरेर हामीले संरचित डेटा प्राप्त गर्ने सुनिश्चित गर्न सक्छौँ। फङ्सन कलिङ प्रयोग गर्दा LLM ले वास्तवमा कुनै फङ्सन कल वा चलाउँदैन। यसको सट्टा, हामी LLM ले प्रतिक्रियाका लागि पालना गर्ने संरचना बनाउँछौँ। त्यसपछि हाम्रो अनुप्रयोगमा कुन फङ्सन चलाउने भन्ने थाहा पाउन ती संरचित प्रतिक्रियाहरू प्रयोग गर्छौँ।

![फङ्सन प्रवाह](../../../translated_images/ne/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

त्यसपछि फङ्सनबाट फर्केको कुरा LLM मा पठाउन सक्छौँ। त्यसपछि LLM ले प्रयोगकर्ताको प्रश्नको जवाफ दिन प्राकृतिक भाषा प्रयोग गरेर प्रतिक्रिया दिनेछ।

## फङ्सन कलका प्रयोग अवस्थाहरू

फङ्सन कलले तपाईंको अनुप्रयोगलाई सुधार्न सक्ने धेरै किसिमका प्रयोग अवस्थाहरू छन्, जस्तै:

- **बाह्य उपकरणहरू कल गर्ने**. च्याटबोटहरू प्रयोगकर्ताका प्रश्नहरूको जवाफ दिन निकै उपयोगी हुन्छन्। फङ्सन कलिङ प्रयोग गरेर, च्याटबोटहरूले प्रयोगकर्ताका सन्देशमार्फत केही काम पूरा गर्न सक्छन्। उदाहरणका लागि, विद्यार्थीले च्याटबोटलाई “यो विषयमा मलाई थप सहयोग चाहिएको छ भनेर मेरो प्रशिक्षकलाई इमेल पठाउनुहोस्” भन्न सक्छ। यसले `send_email(to: string, body: string)`

- **API वा डेटाबेस क्वेरीहरू सिर्जना गर्ने**. प्रयोगकर्ताहरूले प्राकृतिक भाषामार्फत जानकारी खोज्न सक्छन्, जसलाई ढाँचाबद्ध क्वेरी वा API अनुरोधमा रूपान्तरण गरिन्छ। उदाहरणका लागि, कुनै शिक्षकले “अन्तिम असाइनमेन्ट पूरा गर्ने विद्यार्थीहरू को हुन्?” भनेर सोध्दा `get_completed(student_name: string, assignment: int, current_status: string)`

- **संरचित डेटा सिर्जना गर्ने**. प्रयोगकर्ताहरूले पाठको अंश वा CSV लिएर त्यसबाट महत्त्वपूर्ण जानकारी निकाल्न LLM प्रयोग गर्न सक्छन्। उदाहरणका लागि, विद्यार्थीले शान्ति सम्झौतासम्बन्धी Wikipedia लेखलाई AI फ्ल्यासकार्ड बनाउन रूपान्तरण गर्न सक्छ। यो `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## तपाईंको पहिलो फङ्सन कल सिर्जना गर्ने

फङ्सन कल सिर्जना गर्ने प्रक्रियामा तीन मुख्य चरणहरू छन्:

1. **कल गर्ने** तपाईंका फङ्सनहरूको सूचीसहित Responses API (उपकरणहरू) र प्रयोगकर्ताको सन्देश।
2. **पढ्ने** कुनै कार्य गर्न, अर्थात् फङ्सन वा API कल कार्यान्वयन गर्न, मोडेलको प्रतिक्रिया।
3. **गर्ने** तपाईंको फङ्सनबाट प्राप्त प्रतिक्रियासहित Responses API मा अर्को कल, ताकि त्यो जानकारी प्रयोगकर्तालाई जवाफ दिन प्रयोग गर्न सकियोस्।

![LLM प्रवाह](../../../translated_images/ne/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### चरण १ - सन्देशहरू सिर्जना गर्ने

पहिलो चरण प्रयोगकर्ताको सन्देश सिर्जना गर्नु हो। पाठ इनपुटको मान लिएर यसलाई गतिशील रूपमा तोक्न सक्नुहुन्छ वा यहाँ मान तोक्न सक्नुहुन्छ। यदि तपाईं Responses API पहिलोपटक प्रयोग गर्दै हुनुहुन्छ भने, हामीले परिभाषित गर्नुपर्छ `role` र `content` सन्देशको।

यो `role` हुन सक्छ `system` (नियमहरू सिर्जना गर्ने), `assistant` (मोडेलका लागि) वा `user` (अन्तिम प्रयोगकर्ताका लागि). फङ्सन कलिङका लागि, हामी यसलाई `user` र एउटा उदाहरण प्रश्नका रूपमा तोक्नेछौँ।

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

विभिन्न भूमिका तोक्दा LLM लाई प्रणालीले केही भनिरहेको हो वा प्रयोगकर्ताले भन्ने कुरा स्पष्ट हुन्छ। यसले संवादको इतिहास बनाउन मद्दत गर्छ, जसमा आधारित भएर LLM ले थप कुरा गर्न सक्छ।

### चरण २ - फङ्सनहरू सिर्जना गर्ने

त्यसपछि, हामी एउटा फङ्सन र त्यसका प्यारामिटरहरू परिभाषित गर्नेछौँ। यहाँ हामी `search_courses` भनिने एउटा मात्र फङ्सन प्रयोग गर्नेछौँ, तर तपाईंले धेरै फङ्सन सिर्जना गर्न सक्नुहुन्छ।

> **महत्त्वपूर्ण** : फङ्सनहरू LLM मा पठाइने system message मा समावेश हुन्छन् र तपाईंसँग उपलब्ध कुल टोकन सङ्ख्यामा गनिन्छन्।

तल, हामी फङ्सनहरूलाई वस्तुहरूको array का रूपमा सिर्जना गर्छौँ। प्रत्येक वस्तु flat Responses API ढाँचाको एउटा उपकरण हो, जसमा `type`, `name`, `description` र `parameters`:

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

तल प्रत्येक फङ्सनको उदाहरणलाई थप विस्तारमा वर्णन गरौँ:

- `name` - हामीले चलाउन चाहेको फङ्सनको नाम।
- `description` - यसले फङ्सनले कसरी काम गर्छ भन्ने विवरण दिन्छ। यहाँ स्पष्ट र विशिष्ट हुनु महत्त्वपूर्ण छ।
- `parameters` - मोडेलले आफ्नो प्रतिक्रियामा तयार गरेको चाहने मानहरू र ढाँचाको सूची। parameters array मा यस्ता वस्तुहरू हुन्छन्, जसमा निम्न गुणहरू हुन्छन्:
  1.  `type` - गुणहरूको डेटा प्रकार यसमा भण्डारण हुनेछ।
  1.  `properties` - मोडेलले आफ्नो प्रतिक्रियाका लागि प्रयोग गर्ने विशिष्ट मानहरूको सूची
      1. `name` - कुञ्जी भनेको मोडेलले ढाँचाबद्ध प्रतिक्रियामा प्रयोग गर्ने गुणको नाम हो, उदाहरणका लागि, `product`.
      1. `type` - यो गुणको डेटा प्रकार, उदाहरणका लागि, `string`.
      1. `description` - विशिष्ट गुणको विवरण।

एउटा वैकल्पिक गुण पनि छ `required` - फङ्सन कल पूरा गर्न आवश्यक पर्ने गुण।

### चरण ३ - फङ्सन कल गर्ने

फङ्सन परिभाषित गरेपछि, अब यसलाई Responses API मा गरिने कलमा समावेश गर्नुपर्छ। हामी अनुरोधमा `tools` थपेर यो गर्छौँ। यस अवस्थामा `tools=functions`.

यसलाई सेट गर्ने विकल्प पनि छ `tool_choice` मा `auto`. यसको अर्थ, हामी आफैँले तोक्नुको सट्टा प्रयोगकर्ताको सन्देशका आधारमा कुन फङ्सन कल गर्ने भनेर LLM लाई निर्णय गर्न दिनेछौँ।

तल `client.responses.create`कल गर्ने केही कोड छ। हामीले कसरी `tools=functions` र `tool_choice="auto"` तोक्यौँ भन्ने कुरामा ध्यान दिनुहोस्; यसरी हामीले LLM लाई उपलब्ध गराएका फङ्सनहरू कहिले कल गर्ने भन्ने छनोट दिन्छौँ:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

अब फर्किएको प्रतिक्रियामा एउटा `function_call` वस्तु समावेश हुन्छ `response.output` जुन यस्तो देखिन्छ:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

यहाँ हामी फङ्सन `search_courses` कल गरिएको र कुन आर्गुमेन्टहरू प्रयोग गरिएको देख्न सक्छौँ, जुन JSON प्रतिक्रियाको `arguments` गुणमा सूचीकृत छन्।

निष्कर्ष: Responses API कलको `input` प्यारामिटरमा दिइएको मानबाट जानकारी निकाल्दै LLM ले फङ्सनका आर्गुमेन्टहरू मिल्ने डेटा पत्ता लगाउन सक्यो। तल `messages` मान पुनः देखाइएको छ:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

तपाईंले देख्न सक्नुहुन्छ, `student`, `Azure` र `beginner` बाट निकालिएको थियो `messages` र फङ्सनमा इनपुटका रूपमा सेट गरिएको थियो। यसरी फङ्सन प्रयोग गर्नु prompt बाट जानकारी निकाल्ने राम्रो तरिका हो; यसले LLM लाई संरचना दिनुका साथै पुनःप्रयोग गर्न मिल्ने कार्यक्षमता पनि उपलब्ध गराउँछ।

अब हामीले यसलाई हाम्रो अनुप्रयोगमा कसरी प्रयोग गर्ने भनेर हेर्नुपर्छ।

## अनुप्रयोगमा फङ्सन कलहरू एकीकृत गर्ने

LLM बाट प्राप्त ढाँचाबद्ध प्रतिक्रियाको परीक्षण गरिसकेपछि, अब हामी यसलाई अनुप्रयोगमा एकीकृत गर्न सक्छौँ।

### प्रवाह व्यवस्थापन गर्ने

यसलाई हाम्रो अनुप्रयोगमा एकीकृत गर्न, निम्न चरणहरू अपनाऔँ:

1. पहिले, OpenAI सेवाहरूमा कल गरौँ र प्रतिक्रियाबाट फङ्सन कलका वस्तुहरू निकालौँ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. अब पाठ्यक्रमहरूको सूची प्राप्त गर्न Microsoft Learn API कल गर्ने फङ्सन परिभाषित गरौँ:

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

   हामीले अब `functions` भेरिएबलमा प्रस्तुत गरिएका फङ्सनका नामसँग मेल खाने वास्तविक Python फङ्सन सिर्जना गरेको कुरामा ध्यान दिनुहोस्। आवश्यक डेटा प्राप्त गर्न हामी वास्तविक बाह्य API कलहरू पनि गर्दैछौँ। यस अवस्थामा, तालिम मोड्युलहरू खोज्न Microsoft Learn API प्रयोग गर्छौँ।

ठीक छ, हामीले `functions` भेरिएबलहरू र त्यससँग सम्बन्धित Python फङ्सन सिर्जना गर्‍यौँ। अब हाम्रो Python फङ्सन कल होस् भनेर यी दुईलाई कसरी मिलाउने भन्ने कुरा LLM लाई कसरी बताउने?

1. हामीले Python फङ्सन कल गर्नुपर्छ कि पर्दैन भन्ने थाहा पाउन, LLM को प्रतिक्रिया जाँचेर त्यसमा `function_call` वस्तु छ कि छैन हेर्नुपर्छ र उल्लेख गरिएको फङ्सन कल गर्नुपर्छ। तल उल्लेख गरिएको जाँच गर्ने तरिका छ:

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

   यी तीन पङ्क्तिले फङ्सनको नाम र आर्गुमेन्टहरू निकालेर कल गर्न सुनिश्चित गर्छन्:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   तल हाम्रो कोड चलाउँदा प्राप्त भएको आउटपुट छ:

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

1. अब हामी अद्यावधिक गरिएको सन्देश, `messages` LLM मा पठाउनेछौँ, ताकि API को JSON ढाँचामा प्रतिक्रिया आउनुको सट्टा प्राकृतिक भाषा प्रतिक्रिया प्राप्त गर्न सकियोस्।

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

Azure OpenAI Function Calling सम्बन्धी आफ्नो सिकाइलाई जारी राख्न, तपाईंले यी बनाउन सक्नुहुन्छ:

- सिक्नेहरूलाई थप पाठ्यक्रमहरू फेला पार्न मद्दत गर्न सक्ने फङ्सनका थप प्यारामिटरहरू।
- सिक्ने व्यक्तिको मातृभाषाजस्ता थप जानकारी लिने अर्को फङ्सन कल सिर्जना गर्नुहोस्
- फङ्सन कल र/वा API कलले कुनै उपयुक्त पाठ्यक्रम फर्काउँदैन भने त्रुटि ह्यान्डलिङ सिर्जना गर्नुहोस्

सङ्केत: [Learn API सन्दर्भ दस्तावेज](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) यो डेटा कहाँ र कसरी उपलब्ध छ भनेर हेर्न पृष्ठमा जानुहोस्।

## उत्कृष्ट काम! यात्रा जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो [जेनेरेटिभ AI सिकाइ संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेर्नुहोस् र जेनेरेटिभ AI सम्बन्धी आफ्नो ज्ञानलाई अझ बढाउनुहोस्!

पाठ १२ मा जानुहोस्, जहाँ हामी कसरी [AI अनुप्रयोगहरूका लागि UX डिजाइन गर्ने भन्नेबारे हेर्नेछौँ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->