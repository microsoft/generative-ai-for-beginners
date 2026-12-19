# फंक्शन कॉलिंगसह एकत्रीकरण

[![फंक्शन कॉलिंगसह एकत्रीकरण](../../../translated_images/mr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

मागील धड्यांमध्ये तुम्ही आतापर्यंत बरेच काही शिकलात. मात्र, आपण यात आणखी सुधारणा करू शकतो. प्रतिसादासोबत पुढे काम करणे सोपे व्हावे यासाठी प्रतिसादाचा अधिक सुसंगत फॉरमॅट कसा मिळवता येईल, यासारख्या काही बाबी आपण हाताळू शकतो. तसेच, आपले ॲप्लिकेशन अधिक समृद्ध करण्यासाठी इतर स्रोतांमधील डेटा जोडण्याचीही आपली इच्छा असू शकते.

वर नमूद केलेल्या समस्यांवर या प्रकरणात उपाय शोधण्याचा प्रयत्न केला आहे.

## परिचय

या धड्यात पुढील गोष्टींचा समावेश असेल:

- फंक्शन कॉलिंग म्हणजे काय आणि त्याचा उपयोग कशासाठी होतो हे स्पष्ट करा.
- Azure OpenAI वापरून फंक्शन कॉल तयार करणे.
- ॲप्लिकेशनमध्ये फंक्शन कॉल समाकलित कसा करायचा.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर तुम्ही पुढील गोष्टी करू शकाल:

- फंक्शन कॉलिंग वापरण्याचा उद्देश स्पष्ट करा.
- Azure OpenAI Service वापरून फंक्शन कॉल सेटअप करा.
- तुमच्या ॲप्लिकेशनच्या वापराच्या गरजेनुसार प्रभावी फंक्शन कॉल डिझाइन करा.

## परिस्थिती: फंक्शन्सच्या मदतीने आपला चॅटबॉट सुधारणे

या धड्यासाठी, आम्हाला आमच्या शैक्षणिक स्टार्टअपसाठी असे वैशिष्ट्य तयार करायचे आहे जे वापरकर्त्यांना तांत्रिक अभ्यासक्रम शोधण्यासाठी चॅटबॉट वापरू देते. त्यांच्या कौशल्याची पातळी, सध्याची भूमिका आणि आवडीच्या तंत्रज्ञानाला अनुरूप असे अभ्यासक्रम आम्ही सुचवू.

ही परिस्थिती पूर्ण करण्यासाठी, आम्ही पुढील गोष्टी एकत्रितपणे वापरू:

- `Azure OpenAI` वापरकर्त्यासाठी चॅटचा अनुभव तयार करण्यासाठी.
- `Microsoft Learn Catalog API` वापरकर्त्याच्या विनंतीनुसार अभ्यासक्रम शोधण्यात वापरकर्त्यांना मदत करण्यासाठी.
- `Function Calling` वापरकर्त्याची क्वेरी घेऊन API विनंती करण्यासाठी ती फंक्शनकडे पाठवण्यासाठी.

सुरुवात करण्यासाठी, सर्वप्रथम आपल्याला फंक्शन कॉलिंग का वापरायचे आहे ते पाहूया:

## फंक्शन कॉलिंग का वापरावे

फंक्शन कॉलिंग येण्यापूर्वी, LLM कडून मिळणारे प्रतिसाद असंरचित आणि विसंगत असत. प्रतिसादातील प्रत्येक प्रकार हाताळता येईल याची खात्री करण्यासाठी विकासकांना गुंतागुंतीचा प्रमाणीकरण कोड लिहावा लागत असे. वापरकर्त्यांना “स्टॉकहोममध्ये सध्या हवामान कसे आहे?” यांसारख्या प्रश्नांची उत्तरे मिळू शकत नव्हती. याचे कारण असे की मॉडेल्सना प्रशिक्षणादरम्यान वापरलेल्या डेटाच्या काळापुरतीच माहिती उपलब्ध होती.

Azure OpenAI Service मधील फंक्शन कॉलिंग हे पुढील मर्यादांवर मात करणारे वैशिष्ट्य आहे:

- **सुसंगत प्रतिसाद फॉरमॅट**. प्रतिसादाचा फॉरमॅट अधिक चांगल्या प्रकारे नियंत्रित करता आला, तर तो पुढील टप्प्यातील इतर प्रणालींमध्ये अधिक सहजपणे समाकलित करू शकतो.
- **बाह्य डेटा**. चॅटच्या संदर्भात ॲप्लिकेशनच्या इतर स्रोतांमधील डेटा वापरण्याची क्षमता.

## एका परिस्थितीद्वारे समस्या स्पष्ट करणे

> आम्ही तुम्हाला [समाविष्ट केलेली नोटबुक](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) वापरण्याची शिफारस करतो. खालील परिस्थिती चालवायची असल्यास तुम्ही ती वापरू शकता. फंक्शन्स समस्येचे निराकरण करण्यात कशी मदत करू शकतात हे दाखवण्याचा आम्ही प्रयत्न करत असताना, तुम्ही फक्त वाचतही पुढे जाऊ शकता.

प्रतिसादाच्या फॉरमॅटची समस्या स्पष्ट करणारे उदाहरण पाहूया:

समजा, विद्यार्थ्यांना योग्य अभ्यासक्रम सुचवता यावा म्हणून आम्हाला विद्यार्थ्यांच्या डेटाचा डेटाबेस तयार करायचा आहे. खाली विद्यार्थ्यांची दोन वर्णने दिली आहेत, ज्यांमधील डेटा जवळजवळ सारखाच आहे.

1. आपल्या Azure OpenAI संसाधनाशी कनेक्शन तयार करा:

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

   खाली Azure OpenAI शी कनेक्शन कॉन्फिगर करण्यासाठीचा काही Python कोड दिला आहे. आम्ही v1 एंडपॉइंट वापरत असल्यामुळे, आम्हाला फक्त `api_key` आणि `base_url` (नाही `api_version` आवश्यक आहे).

1. व्हेरिएबल्स वापरून विद्यार्थ्यांची दोन वर्णने तयार करणे `student_1_description` आणि `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   वरील विद्यार्थ्यांची वर्णने डेटा विश्लेषित करण्यासाठी LLM कडे पाठवायची आहेत. हा डेटा नंतर आपल्या ॲप्लिकेशनमध्ये वापरता येईल आणि API कडे पाठवता येईल किंवा डेटाबेसमध्ये साठवता येईल.

1. LLM ला आपल्याला कोणती माहिती हवी आहे हे सांगणारे दोन सारखे प्रॉम्प्ट तयार करूया:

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

   वरील प्रॉम्प्ट्स LLM ला माहिती काढून JSON फॉरमॅटमध्ये प्रतिसाद देण्याची सूचना देतात.

1. प्रॉम्प्ट्स आणि Azure OpenAI शी कनेक्शन सेट केल्यानंतर, आता आपण `client.responses.create`वापरून प्रॉम्प्ट्स LLM कडे पाठवू. आपण प्रॉम्प्ट `input` व्हेरिएबलमध्ये साठवतो आणि भूमिका `user`ला देतो. चॅटबॉटमध्ये वापरकर्त्याने संदेश लिहिल्याचे अनुकरण करण्यासाठी हे केले आहे.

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

आता आपण दोन्ही विनंत्या LLM कडे पाठवू शकतो आणि मिळालेला प्रतिसाद पुढीलप्रमाणे शोधून तपासू शकतो `openai_response1.output_text`.

1. शेवटी, आपण `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   प्रतिसाद 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   प्रतिसाद 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   प्रॉम्प्ट्स सारखे आणि वर्णने जवळजवळ सारखी असली, तरी आपल्याला `Grades` प्रॉपर्टीची मूल्ये वेगवेगळ्या फॉरमॅटमध्ये असल्याचे दिसते; कधी कधी आपल्याला `3.7` किंवा `3.7 GPA` असा फॉरमॅट मिळू शकतो.

   LLM प्रॉम्प्टमध्ये लिहिलेला असंरचित डेटा घेतो आणि असंरचित डेटाच परत करतो, त्यामुळे हा परिणाम दिसतो. हा डेटा साठवताना किंवा वापरताना काय अपेक्षित आहे हे समजण्यासाठी आपल्याला संरचित फॉरमॅट हवा आहे

मग फॉरमॅटची समस्या कशी सोडवायची? फंक्शन कॉलिंग वापरल्याने आपल्याला संरचित डेटा परत मिळेल याची खात्री करता येते. फंक्शन कॉलिंग वापरताना, LLM प्रत्यक्षात कोणतेही फंक्शन कॉल किंवा चालवत नाही. त्याऐवजी, LLM ने प्रतिसाद देताना अनुसरायची रचना आपण तयार करतो. त्यानंतर, आपल्या ॲप्लिकेशन्समध्ये कोणते फंक्शन चालवायचे हे ठरवण्यासाठी आपण त्या संरचित प्रतिसादांचा वापर करतो.

![फंक्शनचा प्रवाह](../../../translated_images/mr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

त्यानंतर फंक्शनकडून मिळालेली माहिती आपण LLM कडे परत पाठवू शकतो. मग LLM वापरकर्त्याच्या प्रश्नाचे उत्तर देण्यासाठी नैसर्गिक भाषेत प्रतिसाद देईल.

## फंक्शन कॉल वापरण्याची उदाहरणे

फंक्शन कॉल्समुळे तुमच्या ॲपमध्ये सुधारणा होऊ शकणाऱ्या अनेक वेगवेगळ्या उपयोगाच्या परिस्थिती आहेत, जसे की:

- **बाह्य साधने कॉल करणे**. चॅटबॉट्स वापरकर्त्यांच्या प्रश्नांची उत्तरे देण्यात उत्तम असतात. फंक्शन कॉलिंग वापरल्याने, चॅटबॉट्स वापरकर्त्यांचे संदेश वापरून काही कामे पूर्ण करू शकतात. उदाहरणार्थ, एखादा विद्यार्थी चॅटबॉटला असे विचारू शकतो: “मला या विषयात अधिक मदतीची गरज आहे, असे माझ्या प्रशिक्षकाला सांगणारा ईमेल पाठवा.” यामुळे पुढील फंक्शन कॉल होऊ शकतो `send_email(to: string, body: string)`

- **API किंवा डेटाबेस क्वेरी तयार करणे**. नैसर्गिक भाषेत माहिती शोधणाऱ्या वापरकर्त्यांची विनंती रूपांतरित करून फॉरमॅट केलेली क्वेरी किंवा API विनंती तयार करता येते. उदाहरणार्थ, एखादा शिक्षक “शेवटचा असाइनमेंट पूर्ण केलेले विद्यार्थी कोण आहेत?” अशी विनंती करू शकतो, ज्यामुळे नावाचे फंक्शन कॉल होऊ शकते `get_completed(student_name: string, assignment: int, current_status: string)`

- **संरचित डेटा तयार करणे**. वापरकर्ते मजकुराचा किंवा CSV चा ब्लॉक घेऊन त्यातून महत्त्वाची माहिती काढण्यासाठी LLM वापरू शकतात. उदाहरणार्थ, एखादा विद्यार्थी शांतता करारांवरील Wikipedia लेखाचे AI फ्लॅशकार्ड्स तयार करण्यासाठी रूपांतर करू शकतो. हे नावाचे फंक्शन वापरून करता येते `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## तुमचा पहिला फंक्शन कॉल तयार करणे

फंक्शन कॉल तयार करण्याच्या प्रक्रियेत तीन मुख्य टप्पे असतात:

1. **कॉल करणे** तुमच्या फंक्शन्सच्या यादीसह Responses API ला (टूल्स) आणि वापरकर्त्याचा संदेश देऊन.
2. **वाचणे** कृती करण्यासाठी मॉडेलचा प्रतिसाद, म्हणजेच फंक्शन किंवा API कॉल चालवणे.
3. **करणे** तुमच्या फंक्शनचा प्रतिसाद Responses API ला पुन्हा पाठवून, त्या माहितीचा वापर करून वापरकर्त्यासाठी प्रतिसाद तयार करणे.

![LLM चा प्रवाह](../../../translated_images/mr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### टप्पा 1 - संदेश तयार करणे

पहिली पायरी म्हणजे वापरकर्त्याचा संदेश तयार करणे. मजकूर इनपुटचे मूल्य घेऊन तो डायनॅमिकपणे सेट करता येतो किंवा येथे तुम्ही स्वतः मूल्य देऊ शकता. Responses API वापरण्याची ही तुमची पहिलीच वेळ असल्यास, आपल्याला संदेशाचा `role` आणि `content` परिभाषित करावा लागेल.

हे `role` असू शकते `system` (नियम तयार करणारी), `assistant` (मॉडेलला) किंवा `user` (अंतिम वापरकर्त्याला)साठी. फंक्शन कॉलिंगसाठी, आपण हे `user` आणि एक उदाहरण प्रश्न म्हणून सेट करू.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

वेगवेगळ्या भूमिका दिल्याने, LLM ला प्रणाली काही सांगत आहे की वापरकर्ता हे स्पष्ट होते. यामुळे LLM पुढे विकसित करू शकेल असा संभाषणाचा इतिहास तयार करण्यास मदत होते.

### टप्पा 2 - फंक्शन्स तयार करणे

यानंतर, आपण फंक्शन आणि त्या फंक्शनचे पॅरामीटर्स परिभाषित करू. येथे आपण फक्त एक फंक्शन वापरू, ज्याचे नाव `search_courses` आहे; पण तुम्ही अनेक फंक्शन्स तयार करू शकता.

> **महत्त्वाचे** : LLM ला पाठवलेल्या सिस्टम मेसेजमध्ये फंक्शन्स समाविष्ट असतात आणि ते तुमच्याकडे उपलब्ध असलेल्या टोकन्सच्या संख्येत धरले जातील.

खाली, आपण फंक्शन्स आयटम्सचा अ‍ॅरे म्हणून तयार करतो. प्रत्येक आयटम हे flat Responses API फॉरमॅटमधील टूल असून, त्यात `type`, `name`, `description` आणि `parameters`:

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

खाली प्रत्येक फंक्शन इन्स्टन्सचे अधिक तपशीलवार वर्णन करूया:

- `name` कॉल करायच्या फंक्शनचे नाव.
- `description` फंक्शन कसे कार्य करते याचे हे वर्णन आहे. येथे विशिष्ट आणि स्पष्ट असणे महत्त्वाचे आहे.
- `parameters` मॉडेलने प्रतिसादात तयार करावयाच्या मूल्यांची आणि फॉरमॅटची यादी. parameters अ‍ॅरेमध्ये आयटम्स असतात आणि प्रत्येक आयटममध्ये पुढील प्रॉपर्टीज असतात:
  1.  `type` प्रॉपर्टीजचे डेटा प्रकार येथे साठवले जातील.
  1.  `properties` मॉडेल प्रतिसादासाठी वापरणार असलेल्या विशिष्ट मूल्यांची यादी
      1. `name` की हे मॉडेल त्याच्या फॉरमॅट केलेल्या प्रतिसादात वापरणार असलेल्या प्रॉपर्टीचे नाव असते, उदाहरणार्थ, `product`.
      1. `type` या प्रॉपर्टीचा डेटा प्रकार, उदाहरणार्थ, `string`.
      1. `description` विशिष्ट प्रॉपर्टीचे वर्णन.

याशिवाय एक ऐच्छिक प्रॉपर्टीही आहे `required` - फंक्शन कॉल पूर्ण होण्यासाठी आवश्यक असलेली प्रॉपर्टी.

### टप्पा 3 - फंक्शन कॉल करणे

फंक्शन परिभाषित केल्यानंतर, आता ते Responses API च्या कॉलमध्ये समाविष्ट करावे लागेल. हे करण्यासाठी, विनंतीमध्ये `tools` जोडतो. या प्रकरणात `tools=functions`.

सेट करण्याचा पर्यायही आहे `tool_choice` करण्यासाठी `auto`. म्हणजे, कोणते फंक्शन कॉल करायचे हे स्वतः ठरवण्याऐवजी, वापरकर्त्याच्या संदेशानुसार LLM ला ते ठरवू देऊ.

खालील कोडमध्ये आपण `client.responses.create`कॉल करतो; आपण `tools=functions` आणि `tool_choice="auto"` कसे सेट करतो ते पाहा. त्यामुळे आपण दिलेली फंक्शन्स कधी कॉल करायची हे LLM ठरवू शकते:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

आता परत आलेल्या प्रतिसादात `function_call` मधील एक आयटम समाविष्ट आहे `response.output` आणि तो पुढीलप्रमाणे दिसतो:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

येथे आपण पाहू शकतो की फंक्शन `search_courses` कॉल केले गेले आणि कोणते आर्ग्युमेंट्स दिले गेले, हे प्रतिसादातील JSON मधील `arguments` प्रॉपर्टीमध्ये सूचीबद्ध आहे.

LLM ला फंक्शनच्या आर्ग्युमेंट्सना अनुरूप डेटा सापडला. तो डेटा Responses API कॉलमधील `input` पॅरामीटरला दिलेल्या मूल्यातून काढला होता. खाली `messages` मूल्याची पुन्हा आठवण करून दिली आहे:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

तुम्ही पाहू शकता की, `student`, `Azure` आणि `beginner` हे `messages` मधून काढून फंक्शनच्या इनपुट म्हणून सेट केले गेले. अशा प्रकारे फंक्शन्स वापरणे हा प्रॉम्प्टमधून माहिती काढण्याचा, तसेच LLM ला रचना देऊन पुन्हा वापरता येणारी कार्यक्षमता मिळवण्याचा उत्तम मार्ग आहे.

पुढे, आपल्या ॲपमध्ये याचा वापर कसा करता येईल ते पाहू.

## ॲप्लिकेशनमध्ये फंक्शन कॉल समाकलित करणे

LLM कडून मिळालेल्या फॉरमॅट केलेल्या प्रतिसादाची चाचणी केल्यानंतर, आता आपण ते ॲप्लिकेशनमध्ये समाकलित करू शकतो.

### प्रवाह व्यवस्थापित करणे

हे आपल्या ॲप्लिकेशनमध्ये समाकलित करण्यासाठी, पुढील पायऱ्या घेऊया:

1. सर्वप्रथम, OpenAI सेवांना कॉल करून प्रतिसादामधून फंक्शन कॉल आयटम्स काढूया `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. आता Microsoft Learn API ला कॉल करून अभ्यासक्रमांची यादी मिळवणारे फंक्शन परिभाषित करूया:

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

   आता आपण `functions` व्हेरिएबलमध्ये नमूद केलेल्या फंक्शनच्या नावांशी जुळणारे प्रत्यक्ष Python फंक्शन तयार करत आहोत, हे लक्षात घ्या. आपल्याला आवश्यक असलेला डेटा मिळवण्यासाठी आपण खऱ्या बाह्य API कॉल्सचाही वापर करत आहोत. या प्रकरणात, प्रशिक्षण मॉड्यूल्स शोधण्यासाठी आपण Microsoft Learn API वापरतो.

ठीक आहे, आपण `functions` व्हेरिएबल्स आणि त्यांच्याशी संबंधित Python फंक्शन तयार केले. आता हे दोन्ही एकमेकांशी कसे जोडायचे हे LLM ला कसे सांगायचे, जेणेकरून आपले Python फंक्शन कॉल होईल?

1. आपल्याला Python फंक्शन कॉल करण्याची गरज आहे का हे पाहण्यासाठी, LLM चा प्रतिसाद तपासून त्यात `function_call` आयटम आहे का ते पाहावे आणि निर्देशित केलेले फंक्शन कॉल करावे लागेल. खाली नमूद केलेली तपासणी कशी करायची ते पाहा:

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

   या तीन ओळींमुळे आपण फंक्शनचे नाव आणि आर्ग्युमेंट्स काढतो आणि फंक्शन कॉल करतो:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   खाली आपला कोड चालवल्यानंतरचे आउटपुट दिले आहे:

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

1. आता आपण अद्ययावत केलेला संदेश, `messages` LLM कडे पाठवू, जेणेकरून API कडून JSON फॉरमॅटमध्ये मिळणाऱ्या प्रतिसादाऐवजी आपल्याला नैसर्गिक भाषेतील प्रतिसाद मिळेल.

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

Azure OpenAI Function Calling बद्दलचे तुमचे शिक्षण पुढे सुरू ठेवण्यासाठी, तुम्ही हे तयार करू शकता:

- शिकणाऱ्यांना आणखी अभ्यासक्रम शोधण्यात मदत करू शकणारी फंक्शनची अधिक पॅरामीटर्स.
- शिकणाऱ्याच्या मातृभाषेसारखी अधिक माहिती घेणारा आणखी एक फंक्शन कॉल तयार करा
- फंक्शन कॉल आणि/किंवा API कॉलमधून कोणतेही योग्य अभ्यासक्रम परत मिळत नसल्यास त्रुटी हाताळणी तयार करा

सूचना: [Learn API संदर्भ दस्तऐवजीकरण](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) हे डेटा कुठे आणि कसा उपलब्ध आहे हे पाहण्यासाठी पृष्ठाचे अनुसरण करा.

## उत्तम काम! पुढील प्रवास सुरू ठेवा

हा धडा पूर्ण केल्यानंतर, आमचा [जनरेटिव्ह AI शिक्षण संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) पाहून जनरेटिव्ह AI बद्दलचे तुमचे ज्ञान आणखी वाढवत राहा!

धडा 12 वर जा; तिथे आपण कसे [AI अनुप्रयोगांसाठी UX डिझाइन करायचे](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->