# मेटा कुटुंबातील मॉडेल्ससह निर्मिती 

## परिचय 

या धड्यात आपण पाहणार आहोत: 

- मेटा कुटुंबातील दोन मुख्य मॉडेल्स—Llama 3.1 आणि Llama 3.2—तसेच कोड नमुन्यांमध्ये वापरलेले सध्या उपलब्ध पर्याय जाणून घेणे (Llama 3.3 आणि Llama 4) 
- प्रत्येक मॉडेलसाठी वापराच्या शक्यता आणि परिस्थिती समजून घेणे 
- प्रत्येक मॉडेलची वैशिष्ट्ये दाखवणारा कोड नमुना 


## मेटा मॉडेल कुटुंब 

या धड्यात आपण मेटा कुटुंबातील किंवा “Llama Herd” मधील दोन मॉडेल्स—Llama 3.1 आणि Llama 3.2—यांचा अभ्यास करू. सध्याच्या कोड उदाहरणांमध्ये होस्ट केलेल्या Llama 3.3 आणि Llama 4 ऑफर्स वापरल्या आहेत; मात्र खाली वर्णन केलेल्या सहा महिन्यांच्या शिकण्याच्या कालावधीत त्या उपलब्ध नसतील.

ही मॉडेल्स वेगवेगळ्या प्रकारांत उपलब्ध आहेत आणि [Microsoft Foundry Models कॅटलॉगमध्ये](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **टीप:** GitHub Models जुलै 2026 च्या अखेरीस बंद करण्यात आले. वापरण्याबद्दल अधिक तपशील येथे आहेत [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI मॉडेल्ससह प्रोटोटाइप तयार करण्यासाठी.

> **जीवनचक्रातील अडथळा (11 डिसेंबर 2026 रोजी तपासले):** खाली वापरलेल्या होस्ट केलेल्या `Llama-3.3-70B-Instruct` आणि `Llama-4-Scout-17B-16E-Instruct` ऑफर्सची सेवा बंद होईल **3 फेब्रुवारी 2027 रोजी**, या तारखेच्या आधी **11 जून 2027** या अंतिम तारखेच्या आधी. आवश्यक कालावधीसाठी योग्य अशी मेटाची कोणतीही पर्यायी मॉडेल्स पडताळलेली नसल्यामुळे, त्यांचे जनरेशन पर्याय बदललेले नाहीत. पहा [प्रदाता जीवनचक्राचा आढावा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). यामुळे डाउनलोड करता येणाऱ्या Llama वेट्सची सेवा बंद होत नाही, तसेच दुसरा प्रकाशक या मेटा धड्यासाठी समतुल्य पर्याय आहे असाही याचा अर्थ होत नाही.

होस्ट केलेली लॅब पुन्हा उपलब्ध करण्यासाठी, देखभालकर्त्याने दस्तऐवजीकरण केलेल्या जीवनचक्रासह त्याच प्रकाशकाचा होस्टिंग मार्ग निवडणे आवश्यक आहे: मंजूर व्यवस्थापित-कंप्यूट डिप्लॉयमेंट किंवा स्वतंत्रपणे समर्थित स्थानिक रनटाइम. कोड बदलण्यापूर्वी Llama परवाना, अॅक्सेलरेटर किंवा स्थानिक हार्डवेअरच्या आवश्यकता, खर्च, तसेच खाली वापरलेले टूल-कॉलिंग आणि इमेज-इनपुट वर्तन यांची पुष्टी करा. तपासलेल्या वेळापत्रकात या होस्ट केलेल्या ऑफर्ससाठी कोणताही पर्याय दिलेला नाही; दुसऱ्या प्रकाशकाकडे बदल करू नका किंवा वेट्स डाउनलोड केल्याने होस्ट केलेली लॅब अद्याप कार्यरत असल्याचे सिद्ध होते असे गृहीत धरू नका.

मेटाची कोणतीही/Llama नोंद या पुनरावलोकनासाठी तपासलेल्या Foundry Local कॅटलॉगमध्ये आढळली नाही. Foundry Local पर्याय किंवा कार्यरत स्थानिक टूल
पुनरावलोकनात आढळली नाही. Foundry Local पर्याय किंवा कार्यरत स्थानिक टूल/व्हिजन लॅब असल्याचा दावा केलेला नाही.
पहा [स्थानिक सुसंगतता मॅट्रिक्स](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

मॉडेलचे प्रकार (या धड्यात मूळतः समाविष्ट केल्याप्रमाणे): 
- Llama 3.1 - 70B Instruct (सेवा बंद) 
- Llama 3.1 - 405B Instruct (सेवा बंद) 
- Llama 3.2 - 11B Vision Instruct (सेवा बंद) 
- Llama 3.2 - 90B Vision Instruct (सेवा बंद) 

कोड उदाहरणांमध्ये वापरलेले सध्या उपलब्ध पर्याय: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*टीप: वर चर्चा केलेले Llama 3 प्रकार ऐतिहासिक संदर्भासाठी ठेवले आहेत आणि Microsoft Foundry Models मध्ये आता उपलब्ध नाहीत.*

## Llama 3.1 

405 अब्ज पॅरामीटर्स असलेले Llama 3.1 हे ओपन सोर्स LLM श्रेणीत मोडते. 

आधीच्या Llama 3 आवृत्तीपेक्षा हे मॉडेल पुढील सुधारणा देते: 

- मोठी संदर्भ विंडो - 8k टोकनच्या तुलनेत 128k टोकन 
- कमाल आउटपुट टोकन्सची संख्या अधिक - 2048 च्या तुलनेत 4096 
- बहुभाषिक समर्थन अधिक चांगले - प्रशिक्षण टोकन्सची संख्या वाढवल्यामुळे 

यामुळे GenAI अनुप्रयोग तयार करताना Llama 3.1 अधिक गुंतागुंतीच्या वापराच्या परिस्थिती हाताळू शकते, ज्यात पुढील गोष्टींचा समावेश आहे: 
- मूळतः उपलब्ध फंक्शन कॉलिंग - LLM कार्यप्रवाहाबाहेरील बाह्य टूल्स आणि फंक्शन्सना कॉल करण्याची क्षमता
- RAG ची कामगिरी अधिक चांगली - मोठ्या संदर्भ विंडोमुळे 
- कृत्रिम डेटा निर्मिती - फाइन-ट्यूनिंगसारख्या कामांसाठी प्रभावी डेटा तयार करण्याची क्षमता 

### मूळतः उपलब्ध फंक्शन कॉलिंग 

फंक्शन किंवा टूल कॉल अधिक प्रभावीपणे करण्यासाठी Llama 3.1 ला फाइन-ट्यून केले आहे. त्यात दोन अंगभूत टूल्सही आहेत; वापरकर्त्याच्या प्रॉम्प्टनुसार कोणती टूल्स वापरायची हे मॉडेल ओळखू शकते. ही टूल्स आहेत: 

- **Brave Search** - वेब शोध घेऊन हवामानासारखी अद्ययावत माहिती मिळवण्यासाठी वापरता येते 
- **Wolfram Alpha** - स्वतःची फंक्शन्स लिहिण्याची गरज न पडता अधिक गुंतागुंतीची गणिती गणिते करण्यासाठी वापरता येते. 

LLM कॉल करू शकेल अशी स्वतःची सानुकूल टूल्सही तुम्ही तयार करू शकता. 

खालील कोड उदाहरणात: 

- उपलब्ध टूल्स परिभाषित करतो (brave_search, wolfram_alpha) सिस्टम प्रॉम्प्टमध्ये. 
- एका विशिष्ट शहरातील हवामानाबद्दल विचारणारा वापरकर्ता प्रॉम्प्ट पाठवतो. 
- LLM Brave Search टूलला टूल कॉल देऊन प्रतिसाद देईल; तो असा दिसेल `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*टीप: हे उदाहरण केवळ टूल कॉल करते. परिणाम मिळवायचे असल्यास, Brave API पेजवर मोफत खाते तयार करून फंक्शन स्वतः परिभाषित करावे लागेल.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

LLM असूनही, Llama 3.1 ची एक मर्यादा म्हणजे त्यात मल्टिमोडल क्षमता नाही. म्हणजेच, प्रॉम्प्ट म्हणून प्रतिमांसारखे विविध प्रकारचे इनपुट वापरून प्रतिसाद देण्याची क्षमता त्यात नाही. ही क्षमता Llama 3.2 च्या मुख्य वैशिष्ट्यांपैकी एक आहे. या वैशिष्ट्यांमध्ये पुढील गोष्टीही समाविष्ट आहेत: 

- मल्टिमोडल क्षमता - मजकूर आणि प्रतिमा अशा दोन्ही प्रकारच्या प्रॉम्प्टचे मूल्यांकन करण्याची क्षमता 
- लहान ते मध्यम आकाराचे प्रकार (11B आणि 90B) - यामुळे डिप्लॉयमेंटचे लवचिक पर्याय मिळतात, 
- केवळ मजकूरावर आधारित प्रकार (1B आणि 3B) - यामुळे मॉडेल एज डिव्हाइसेसवर डिप्लॉय करता येते / आणि मोबाइल डिव्हाइसेसवर कमी विलंब मिळतो 

मल्टिमोडल समर्थनामुळे ओपन सोर्स मॉडेल्सच्या जगात मोठी प्रगती झाली आहे. खालील कोड उदाहरणात प्रतिमेचे विश्लेषण मिळवण्यासाठी प्रतिमा आणि मजकूर प्रॉम्प्ट दोन्ही वापरले आहेत. Llama 3.2 90B Vision Instruct ची सेवा बंद झाल्यामुळे, उदाहरणात `Llama-4-Scout-17B-16E-Instruct`, सध्या उपलब्ध असलेला मूळ मल्टिमोडल पर्याय वापरला आहे. 


### मल्टिमोडल समर्थन (Llama 3.2 ही संकल्पना; उदाहरणात वापरले आहे `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## शिकणे इथे थांबत नाही; पुढील प्रवास सुरू ठेवा

हा धडा पूर्ण केल्यानंतर, आमचा [जनरेटिव्ह AI शिक्षण संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) पहा आणि जनरेटिव्ह AI विषयीचे तुमचे ज्ञान अधिक वाढवत राहा!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->