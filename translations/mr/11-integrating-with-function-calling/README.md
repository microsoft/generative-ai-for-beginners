# फंक्शन कॉलिंगसह समाकलन

[![फंक्शन कॉलिंगसह समाकलन](../../../translated_images/mr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

तुम्ही आधीच्या धड्यात बरेच काही शिकलात. तथापि, आपण आणखी सुधारणा करू शकतो. काही बाबी ज्या आपण सोडवू शकतो त्या म्हणजे प्रतिसाद स्वरूप अधिक सुसंगत कसे मिळवायचे जेणेकरून प्रतिसादासोबत नंतर काम करणे सोपे होईल. तसेच, कदाचित आपण आमच्या अनुप्रयोगाला आणखी समृद्ध करण्यासाठी इतर स्रोतांमधून डेटा जोडू इच्छित असू.

वरील नमूद केलेल्या समस्या या प्रकरणात आपण सोडवण्याचा प्रयत्न करत आहोत.

## परिचय

हा धडा खालील बाबींचा समावेश करेल:

- फंक्शन कॉलिंग म्हणजे काय आणि त्याचे वापर प्रकरणे काय आहेत हे समजावणे.
- Azure OpenAI वापरून फंक्शन कॉल तयार करणे.
- अनुप्रयोगात फंक्शन कॉल कसे समाकलित करायचे.

## शिक्षणाचे उद्दिष्टे

या धड्याच्या शेवटी, तुम्ही हे करू शकाल:

- फंक्शन कॉलिंगचा उद्देश काय आहे हे समजावणे.
- Azure OpenAI सेवेसह फंक्शन कॉल सेटअप करणे.
- तुमच्या अनुप्रयोगाच्या वापर प्रकरणासाठी प्रभावी फंक्शन कॉल डिझाइन करणे.

## संकल्पना: आमच्या चॅटबॉटमध्ये फंक्शन्सने सुधारणा करणे

या धड्यासाठी, आपण आमच्या शिक्षण स्टार्टअपसाठी एक अशी वैशिष्ट्ये तयार करू इच्छितो जी वापरकर्त्यांना तांत्रिक कोर्सेस शोधण्यासाठी चॅटबॉट वापरण्याची परवानगी देते. आम्ही त्यांच्या कौशल्य पातळी, वर्तमान भूमिका आणि तंत्रज्ञान आवडीशी जुळणारे कोर्सेस शिफारस करू.

या संकल्पनेची पूर्तता करण्यासाठी, आपण खालील संयोजन वापरणार आहोत:

- वापरकर्त्यासाठी चॅट अनुभव तयार करण्यासाठी `Azure OpenAI`.
- वापरकर्त्याच्या विनंतीनुसार कोर्सेस शोधण्यासाठी मदत करण्यासाठी `Microsoft Learn Catalog API`.
- वापरकर्त्याचा विचार घेऊन तो API विनंतीसाठी फंक्शनवर पाठविण्यासाठी `Function Calling`.

सुरुवात करण्यासाठी, पाहूया की आपण फंक्शन कॉलिंग का वापरू इच्छितो:

## फंक्शन कॉलिंग का?

फंक्शन कॉलिंगपूर्वी, LLM कडून मिळणारे प्रतिसाद संरचित नव्हते आणि विसंगत होते. विकासकांनी प्रत्येक प्रतिसादाच्या भिन्नतेस हाताळण्यासाठी कठीण प्रमाणीकरण कोड लिहावा लागायचा. वापरकर्त्यांना "स्टॉकहोममध्ये सध्याचे हवामान काय आहे?" सारखे प्रश्नांची उत्तरे मिळू शकत नव्हती. हे कारण आहे की मॉडेलना त्याच्या प्रशिक्षण डेटाच्या काळापुरते मर्यादित होते.

फंक्शन कॉलिंग हे Azure OpenAI सेवेची अशी वैशिष्ट्य आहे ज्यामुळे खालील मर्यादा दूर करता येतात:

- **सुसंगत प्रतिसाद स्वरूप**. जर आपण प्रतिसादाचा स्वरूप चांगल्या प्रकारे नियंत्रित करू शकलो तर प्रतिसाद पुढील प्रणालींशी सहज समाकलित करता येतो.
- **बाह्य डेटा**. अनुप्रयोगाच्या इतर स्रोतांमधून डेटा वापरण्याची क्षमता चॅट संदर्भात.

## एका उदाहरणाव्दारे समस्येचे वर्णन करणे

> आपण खालील संकल्पना चालवायची असल्यास [संपूर्ण नोटबुक](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) वापरण्याचा सल्ला दिला जातो. आम्ही येथे एक समस्या स्पष्ट करण्याचा प्रयत्न करत आहोत जी फंक्शन्स वापरून सोडवता येऊ शकते.

पाहूया एक उदाहरण ज्यात प्रतिसाद स्वरूप समस्येचे वर्णन केले आहे:

समजा आपण विद्यार्थी डेटाचा डेटाबेस तयार करू इच्छितो जेणेकरून आम्ही त्यांना योग्य कोर्स शिफारस करू शकू. खाली दोन विद्यार्थ्यांचे वर्णन आहेत जे त्यातील डेटाशी फारस जुळतात.

1. आमच्या Azure OpenAI संसाधनाशी जोडणी तयार करा:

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

   खाली काही Python कोड आहे जे आमच्या Azure OpenAI जोडणीसाठी आहे. आपण v1 endpoint वापरतो म्हणून केवळ `api_key` आणि `base_url` सेट करणे आवश्यक आहे (कोणत्याही `api_version` ची गरज नाही).

1. दोन विद्यार्थी वर्णने `student_1_description` आणि `student_2_description` च्या माध्यमातून तयार करणे.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   आम्ही वरील विद्यार्थी वर्णने LLM कडे पाठवू इच्छितो जेणेकरून डेटा पार्स करता येईल. ही माहिती नंतर आमच्या अनुप्रयोगात वापरली जाऊ शकते किंवा API कडे पाठवली जाऊ शकते किंवा डेटाबेसमध्ये संग्रहित केली जाऊ शकते.

1. दोन एकसारखे प्रॉम्प्ट तयार करा ज्यांच्या माध्यमातून आपण LLM ला काय माहिती हवी आहे ते सांगतो:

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

   वरील प्रॉम्प्ट LLM ला माहिती काढण्याचे आणि JSON स्वरूपात प्रतिसाद देण्याचे निर्देश देतात.

1. प्रॉम्प्ट आणि Azure OpenAI संसाधनाशी जोडणी सेट केल्यानंतर, आम्ही आता `client.responses.create` वापरून प्रॉम्प्ट LLM कडे पाठवू. आम्ही प्रॉम्प्टला `input` या चलनामध्ये साठवतो आणि भूमिका `user` ठरवतो. हे वापरकर्त्याद्वारे चॅटबॉटमध्ये लिहिले गेलेल्या संदेशाची नक्कल करायचे आहे.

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

आता आपण दोन्ही विनंत्या LLM कडे पाठवू शकतो आणि प्रतिसादाकडे पाहू शकतो जे `openai_response1.output_text` ने शोधता येते.

1. शेवटी, आम्ही प्रतिसाद JSON स्वरूपात रूपांतरित करू किंवा `json.loads` कॉल करून:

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

   जरी प्रॉम्प्ट सारखेच असले आणि वर्णने समान असली तरी आपण `Grades` गुणधर्माच्या मूल्यांचे वेगळ्या स्वरूपात पाहतो, उदाहरणार्थ, कधीकधी आम्हाला `3.7` किंवा `3.7 GPA` सारखे स्वरूप मिळते.

   हा परिणाम हा आहे की LLM अनस्ट्रक्चर्ड डेटाचा वापर करतो जो लिहिलेल्या प्रॉम्प्टच्या स्वरूपात असतो आणि तोही अनस्ट्रक्चर्ड डेटा परत करतो. आपण सुसंगत स्वरूप पाहिजे जेणेकरून जेव्हा आपण हा डेटा संग्रहित करू किंवा वापरू तेव्हा काय अपेक्षा करायची ते कळेल.

मग आपण स्वरूप समस्या कशी सोडवणार? फंक्शन कॉलिंग वापरून, आपण सुनिश्चित करू शकतो की आपल्याला संरचित डेटा मिळेल. फंक्शन कॉलिंगचा वापर करताना LLM खरं तर कोणतेही फंक्शन कॉल किंवा चालवत नाही. त्याऐवजी, आपण LLM ला अनुसरण्यासाठी प्रतिसादांसाठी एक रचना तयार करतो. मग आपण ते संरचित प्रतिसाद वापरतो ज्याच्या आधारे कोणते फंक्शन आमच्या अनुप्रयोगात चालवायचे ते ठरवतो.

![function flow](../../../translated_images/mr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

आपण मग फंक्शनकडून परत आलेले वापरून ते LLM कडे परत पाठवू शकतो. LLM नंतर नैसर्गिक भाषेने प्रतिसाद देईल जेणेकरून वापरकर्त्याच्या प्रश्नाचे उत्तर मिळेल.

## फंक्शन कॉल्स वापरण्याची वापर प्रकरणे

फंक्शन कॉल्स तुमच्या अॅपमध्ये सुधारणा करू शकतात अशा अनेक वापर प्रकरणे आहेत:

- **बाह्य साधने कॉल करणे**. चॅटबॉट्स वापरकर्त्यांच्या प्रश्नांना उत्तरे देण्यात महान आहेत. फंक्शन कॉलिंग वापरून, चॅटबॉट्स वापरकर्त्यांच्या संदेशांचा वापर विशिष्ट कार्ये पूर्ण करण्यासाठी करू शकतात. उदाहरणार्थ, विद्यार्थी चॅटबॉटला म्हणू शकतो "माझ्या प्रशिक्षकाला ईमेल पाठवा की मला या विषयात अधिक मदत हवी आहे". यासाठी तो `send_email(to: string, body: string)` हे फंक्शन कॉल करू शकतो.

- **API किंवा डेटाबेस क्वेरीज तयार करणे**. वापरकर्ते नैसर्गिक भाषा वापरून माहिती शोधू शकतात जी नंतर फॉरमॅटेड क्वेरी किंवा API विनंतीत रूपांतरित केली जाऊ शकते. उदाहरणार्थ, शिक्षक "ज्यांनी शेवटच्या असाइनमेंट पूर्ण केली आहेत ते विद्यार्थी कोण आहेत?" असे विचारू शकतो, ज्यासाठी `get_completed(student_name: string, assignment: int, current_status: string)` नावाचे फंक्शन कॉल केला जाऊ शकतो.

- **संरचित डेटा तयार करणे**. वापरकर्ते मजकूराचा एक ब्लॉक किंवा CSV घेऊन LLM चा वापर करून त्यातून महत्त्वाची माहिती काढू शकतात. उदाहरणार्थ, विद्यार्थी Wikipedia चा एखादा लेख शांतता समझोत्यांबद्दल AI फ्लॅशकार्ड्स तयार करण्यासाठी रूपांतरित करू शकतो. हे `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)` नावाचा फंक्शन वापरून करता येऊ शकते.

## तुमचा पहिला फंक्शन कॉल तयार करणे

फंक्शन कॉल तयार करण्याची प्रक्रिया तीन मुख्य टप्प्यांमध्ये आहे:

1. तुमच्या फंक्शन्स (टूल्स) ची यादी आणि वापरकर्ता संदेशासह Responses API कॉल करणे.
2. मॉडेलच्या प्रतिसादाचे वाचन करणे आणि एखादा क्रिया करणे म्हणजे फंक्शन किंवा API कॉल पार पडणे.
3. तुमच्या फंक्शनकडून प्रतिसाद घेऊन पुन्हा Responses API कडे कॉल करणे जेणेकरून वापरकर्त्याला प्रतिसाद तयार करता येईल.

![LLM Flow](../../../translated_images/mr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### टप्पा 1 - संदेश तयार करणे

प्रथम, वापरकर्त्याचा संदेश तयार करणे गरजेचे आहे. हा मूल्य डायनॅमिकली टेक्स्ट इनपुटमधून घेऊ शकतो किंवा येथे मूल्य निर्दिष्ट करू शकता. Responses API सह प्रथम काम करत असल्यास, आम्हाला संदेशाचा `role` आणि `content` असे निश्चित करणे आवश्यक आहे.

`role` हा `system` (निर्मिती नियम), `assistant` (मॉडेल) किंवा `user` (अंत वापरकर्ता) पैकी कोणताही असू शकतो. फंक्शन कॉलिंगसाठी, आपण त्यास `user` म्हणून निर्दिष्ट करू आणि एक उदाहरण प्रश्न द्याल.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

भिन्न भूमिका निर्दिष्ट करून, LLM ला स्पष्ट होते की तो सिस्टमकडून असलेले काहीतरी आहे किंवा वापरकर्त्याने दिलेले असून, ज्यामुळे संवादाचा इतिहास तयार करणे शक्य होते ज्यावर LLM वाढ करू शकतो.

### टप्पा 2 - फंक्शन्स तयार करणे

पुढे, आपण फंक्शन आणि त्याच्या पॅरामीटर्सची व्याख्या करू. येथे आम्ही एक फंक्शनच वापरणार आहोत जे `search_courses` नावाचे आहे पण तुम्ही अनेक फंक्शन्स तयार करू शकता.

> **महत्त्वाचे:** फंक्शन्स सिस्टम संदेशामध्ये LLM कडे समाविष्ट केल्या जातात आणि त्या तुमच्याकडे उपलब्ध टोकनमध्ये गणल्या जातात.

खाली, आपण फंक्शन्स आयटम्सच्या अर्रे म्हणून तयार करत आहोत. प्रत्येक आयटम flat Responses API फॉर्मॅटमधील टूल आहे, ज्यात प्रॉपर्टीज आहेत `type`, `name`, `description` आणि `parameters`:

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

चला प्रत्येक फंक्शन इंस्टन्सची तपशीलवार माहिती पाहू:

- `name` - फंक्शनचे नाव जे कॉल करायचे आहे.
- `description` - फंक्शन कसे कार्य करतो याचे वर्णन. येथे स्पष्ट आणि ठोस असणे आवश्यक आहे.
- `parameters` - मूल्ये आणि फॉरमॅट ज्यात मॉडेल प्रतिसाद द्यावे. parameters अर्रे आयटम्सची यादी आहे जिथे आयटम्समध्ये खालील प्रॉपर्टीज आहेत:
  1.  `type` - डेटा प्रकार जिथे गुणधर्म संग्रहित केला जाईल.
  1.  `properties` - विशिष्ट मूल्यांची यादी जी मॉडेल आपल्या प्रतिसादासाठी वापरेल
      1. `name` - कळ ही प्रॉपर्टीचे नाव आहे जी मॉडेल आपल्या फॉरमॅटेड प्रतिसादात वापरेल, उदाहरणार्थ `product`.
      1. `type` - या प्रॉपर्टीचा डेटा प्रकार, उदाहरणार्थ `string`.
      1. `description` - विशिष्ट प्रॉपर्टीचे वर्णन.

तसंच एक ऐच्छिक प्रॉपर्टी आहे `required` जी फंक्शन कॉल पूर्ण होण्यासाठी आवश्यक असू शकते.

### टप्पा 3 - फंक्शन कॉल करणे

फंक्शन परिभाषित केल्यानंतर, आपण आता ते Responses API कॉलमध्ये समाविष्ट करणार आहोत. आपण हे विनंतीत `tools` जोडून करतो. या प्रकरणात `tools=functions`.

एक पर्याय आहे ज्यात आपण `tool_choice` ला `auto` सेट करू शकतो. याचा अर्थ आपण वापरकर्त्याच्या संदेशावरून कोणते फंक्शन कॉल करायचे ते LLM ला ठरवू देतो आपल्याऐवजी.

खालील कोडमध्ये आपण `client.responses.create` कॉल कसा करतो ते दाखवले आहे, लक्षात घ्या आपण `tools=functions` आणि `tool_choice="auto"` कसे सेट केले जेणेकरून LLM ला दिलेल्या फंक्शन्स कोणत्या वेळी कॉल करायच्या आहेत हे निवडण्याची मुभा मिळेल:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

प्रतिसाद आता `function_call` आयटमसह `response.output` मध्ये परत मिळतो, जे अशा प्रकारे दिसते:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

येथे आपण पाहू शकतो की `search_courses` फंक्शन कसे कॉल झाले आणि कोणत्या आर्ग्युमेंट्ससह, जे `arguments` प्रॉपर्टीमध्ये JSON प्रतिसादात दिलेले आहे.

निष्कर्ष असा की LLMला त्या फंक्शनच्या आर्ग्युमेंट्समध्ये बसवायचा डेटा सापडला कारण तो Responses API कॉलमधील `input` पॅरामीटरला दिलेल्या मूल्यापासून काढत होता. खाली `messages` चे स्मरण आहे:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

तुम्ही पाहू शकता की `student`, `Azure` आणि `beginner` हे `messages` कडून काढले गेले आणि फंक्शनल इनपुट म्हणून सेट केले गेले. अशा प्रकारे फंक्शन्स वापरणे म्हणजे प्रॉम्प्टमधून माहिती काढण्यासाठी आणि LLM ला संरचना देण्यासाठी आणि पुनर्वापरयोग्य कार्यक्षमता देण्यासाठी एक उत्तम मार्ग आहे.

पुढे, आपण पाहूया की हे आमच्या अॅपमध्ये कसे वापरायचे.

## अनुप्रयोगात फंक्शन कॉल्सचे समाकलन

LLM कडून स्वरूपित प्रतिसाद तपासल्यानंतर, आपण आता हे अनुप्रयोगात समाकलित करू शकतो.

### प्रवाह व्यवस्थापन

हे आमच्या अनुप्रयोगात समाकलित करण्यासाठी, आम्ही पुढील टप्पे घेऊ:

1. प्रथम, OpenAI सेवांना कॉल करा आणि Responses API मध्ये प्रतिसादातून फंक्शन कॉल आयटम्स काढा `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. आता आपण Microsoft Learn API कॉल करण्यासाठी एक फंक्शन परिभाषित करू जे कोर्सेसची यादी प्राप्त करेल:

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

   लक्षात घ्या की आपण आता वास्तविक Python फंक्शन तयार केले आहे जे `functions` चलनामध्ये दिलेल्या फंक्शन नावाशी जुळते. आम्ही खऱ्या API कॉल्स देखील करत आहोत डेटा मिळविण्यासाठी. या प्रकरणात, Microsoft Learn API कडे प्रशिक्षण मॉड्यूल शोधण्यासाठी कॉल केला जात आहे.

ठीक आहे, आपण `functions` चलनामधे दोन विद्यार्थी वर्णने तयार केली आणि संबंधित Python फंक्शन तयार केले, आता LLM ला कसे कळवायचे की या दोघांचा नकाशा कसा करायचा जेणेकरून आमचे Python फंक्शन कॉल होईल?

1. Python फंक्शन कॉल करायचा आहे का नाही हे पाहण्यासाठी, आपण LLM च्या प्रतिसादात `function_call` आयटम आहे का ते शोधतो आणि त्या फंक्शनला कॉल करतो. खाली नमूद केलेली तपासणी कशी करावी ते दिले आहे:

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

   या तीन ओळी फंक्शनचे नाव, आर्ग्युमेंट्स काढणे आणि कॉल करणे सुनिश्चित करतात:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   खाली आमच्या कोडचा आउटपुट आहे:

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

1. आता अद्ययावत संदेश, `messages` LLM कडे पाठवू जेणेकरून आम्हाला API JSON स्वरूपाचा प्रतिसाद न देता नैसर्गिक भाषेतील प्रतिसाद मिळू शकेल.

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

## नियोजने

Azure OpenAI फंक्शन कॉलिंगचे तुमचे शिक्षण चालू ठेवण्यासाठी तुम्ही तयार करू शकता:

- फंक्शनचे अधिक पॅरामीटर्स जे शिकणाऱ्यांना अधिक कोर्सेस शोधण्यात मदत करू शकतात.
- आणखी एक फंक्शन कॉल तयार करा जे शिकणाऱ्यांकडून त्यांची मातृभाषा यांसारखी अधिक माहिती घेतो
- जेव्हा फंक्शन कॉल आणि/किंवा API कॉल योग्य कोर्सेस परत करत नाही तेव्हा त्रुटी हाताळणी तयार करा

संकेतः [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) पृष्ठाचे अनुसरण करा ज्यामुळे ही माहिती कशी आणि कुठे उपलब्ध आहे हे पाहू शकता.

## उत्कृष्ट काम! प्रवास सुरू ठेवा

हा धडा पूर्ण केल्यानंतर आमच्या [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) येथे जा आणि तुमचे Generative AI ज्ञान वाढवत रहा!

धडा 12 कडे जा, जिथे आपण पाहणार आहोत की [AI ऍप्लिकेशन्ससाठी UX कसे डिझाइन करायचे](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->