# मेटा फॅमिली मॉडेल्ससह बिल्डिंग 

## परिचय 

हा धडा यावर आधारित आहे: 

- दोन मुख्य मेटा कुटुंब मॉडेल्स - लामा 3.1 आणि लामा 3.2 यांचा शोध घेणे, तसेच कोड नमुन्यांमध्ये वापरल्या जाणार्‍या सध्या उपलब्ध पर्यायांचे (लामा 3.3 आणि लामा 4) 
- प्रत्येक मॉडेलसाठी वापर प्रकरणे आणि परिस्थिती समजून घेणे 
- प्रत्येक मॉडेलच्या अद्वितीय वैशिष्ट्ये दाखवण्यासाठी कोड नमुना 


## मेटा फॅमिली ऑफ मॉडेल्स 

या धड्यात, आपण मेटा कुटुंब किंवा "लामा हर्ड" मधील 2 मॉडेल्स - लामा 3.1 आणि लामा 3.2 ची माहिती घेऊ. चालवता येणाऱ्या कोड उदाहरणांमध्ये लामा 3.3 आणि लामा 4 वापरले आहेत, जे सध्या Microsoft Foundry Models कॅटलॉगमधील उपलब्ध पर्याय आहेत.

हे मॉडेल्स विविध प्रकारांमध्ये उपलब्ध आहेत आणि [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) मध्ये सापडतात.

> **टीप:** GitHub मॉडेल्स जुलै 2026 च्या अखेरीस निवृत्त करण्यात आले. AI मॉडेल्ससह प्रोटोटाइप करण्यासाठी [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) वापरण्याबद्दल अधिक तपशील येथे आहेत.

> **सूचना:** या धड्याचा मूळतः ज्या विशिष्ट मॉडेल आवृत्त्यांसाठी लेखन केले होते (Llama 3.1 70B/405B इनस्ट्रक्ट, Llama 3.2 11B/90B व्हिजन इनस्ट्रक्ट) त्या नंतर Microsoft Foundry Models कॅटलॉगमधून निवृत्त करण्यात आल्या आहेत. खालील कोड उदाहरणे सध्या Microsoft Foundry Models कॅटलॉगमधील उपलब्ध पर्याय म्हणून `Llama-3.3-70B-Instruct` आणि `Llama-4-Scout-17B-16E-Instruct` वापरतात, त्यामुळे ती आजही चालतात.

मॉडेल प्रकार (या धड्यात मूळत: समाविष्ट केलेले): 
- ल्लामा 3.1 - 70B इंस्ट्रक्ट (सेवानिवृत्त) 
- ल्लामा 3.1 - 405B इंस्ट्रक्ट (सेवानिवृत्त) 
- ल्लामा 3.2 - 11B विज़न इंस्ट्रक्ट (सेवानिवृत्त) 
- ल्लामा 3.2 - 90B विज़न इंस्ट्रक्ट (सेवानिवृत्त) 

सध्या कोड उदाहरणांमध्ये वापरल्या जाणाऱ्या उपलब्ध पर्याय: 
- ल्लामा 3.3 - 70B इन्स्ट्रक्ट (`Llama-3.3-70B-Instruct`) 
- ल्लामा 4 स्काउट - 17B 16E इन्स्ट्रक्ट (`Llama-4-Scout-17B-16E-Instruct`) 

*टीप: वरील नमूद केलेले Llama 3 प्रकार ऐतिहासिक संदर्भासाठी ठेवले आहेत आणि Microsoft Foundry मॉडेल्समध्ये ते आता उपलब्ध नाहीत.*

## ल्लामा 3.1 

405 अब्ज पॅरामीटर्ससह, ल्लामा 3.1 ओपन सोर्स LLM श्रेणीत येते. 

हे मॉडेल पूर्वीच्या ल्लामा 3 च्या तुलनेत सुधारित आहे आणि खालील गोष्टींची ऑफर देते: 

- मोठा संदर्भ विंडो - 128k टोकन्स विरुद्ध 8k टोकन्स 
- मोठे कमाल आउटपुट टोकन्स - 4096 विरुद्ध 2048 
- चांगले बहुभाषिक समर्थन - प्रशिक्षण टोकन्सच्या वाढीमुळे 

हे ल्लामा 3.1 ला अधिक कॉम्प्लेक्स वापर प्रकरणे हाताळण्यासाठी सक्षम करतात, ज्यामध्ये समाविष्ट आहे: 
- नॅटिव्ह फंक्शन कॉलिंग - LLM वर्कफ्लोच्या बाहेर बाह्य साधने आणि फंक्शन्स कॉल करण्याची क्षमता
- चांगली RAG कामगिरी - उच्च संदर्भ विंडोमुळे 
- संश्लेषित डेटा निर्मिती - कार्यांसाठी प्रभावी डेटा तयार करण्याची क्षमता जसे की फाईन-ट्युनिकिंग 

### नॅटिव्ह फंक्शन कॉलिंग 

ल्लामा 3.1 अधिक प्रभावी फंक्शन किंवा टूल कॉल करण्यासाठी फाइन-ट्यून करण्यात आला आहे. त्यामध्ये दोन अंगभूत साधने आहेत जी मॉडेल वापरकर्त्याच्या प्रॉम्प्टच्या आधारावर वापरायची गरज ओळखू शकते. ही साधने आहेत: 

- **Brave Search** - वेब सर्च करून हवामानासारखी अद्ययावत माहिती मिळवण्यासाठी वापरता येते 
- **Wolfram Alpha** - अधिक कॉम्प्लेक्स गणितीय गणनांसाठी वापरली जाऊ शकते त्यामुळे स्वतःचे फंक्शन्स लिहिण्याची गरज नाही. 

तुम्ही स्वतःची सानुकूल साधने देखील तयार करू शकता जी LLM कॉल करू शकते. 

खालील कोड उदाहरणात: 

- आम्ही सिस्टम प्रॉम्प्टमध्ये उपलब्ध साधने (brave_search, wolfram_alpha) परिभाषित करतो. 
- वापरकर्त्याकडून एका विशिष्ट शहरातील हवामानाबाबत विचारणा करणारा प्रॉम्प्ट पाठवतो. 
- LLM Brave Search साधनाला कॉल करेल जे असे दिसेल `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*टीप: हा उदाहरण केवळ साधन कॉल करतो, जर तुम्हाला निकाल हवे असतील तर तुम्हाला Brave API पेजवर एक मोफत खाते तयार करावे लागेल आणि फंक्शन स्वतः परिभाषित करावे लागेल.*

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

## ल्लामा 3.2 

LLM असतानाही, ल्लामा 3.1 ची एक मर्यादा म्हणजे मल्टीमॉडॅलिटीचा अभाव. म्हणजे, वेगवेगळ्या इनपुट प्रकारांचा उपयोग करू न शकणे जसे की प्रतिमा प्रॉम्प्ट म्हणून आणि त्यानुसार प्रतिसाद देणे. ही क्षमता ल्लामा 3.2 ची मुख्य वैशिष्ट्ये आहेत. या वैशिष्ट्यांमध्ये समाविष्ट आहेत: 

- मल्टीमॉडॅलिटी - दोन्ही टेक्स्ट आणि प्रतिमा प्रॉम्प्टचे मूल्यांकन करण्याची क्षमता 
- लहान ते मध्यम आकाराचे प्रकार (11B आणि 90B) - यामुळे लवचिक डिप्लॉयमेंट पर्याय उपलब्ध आहेत, 
- फक्त टेक्स्ट प्रकार (1B आणि 3B) - यामुळे मॉडेल एज / मोबाइल उपकरणांवर डिप्लॉय केले जाऊ शकते आणि कमी विलंब प्रदान करतो 

मल्टीमॉडल समर्थन हा मुक्त स्त्रोत मॉडेल्सच्या जगात एक मोठा टप्पा दर्शवितो. खालील कोड उदाहरणात प्रतिमा आणि मजकूर प्रांप्ट दोन्ही घेऊन प्रतिमेचे विश्लेषण प्राप्त केले जाते. कारण Llama 3.2 90B Vision Instruct सेवानिवृत्त झाले आहे, त्यामुळे उदाहरण सध्या उपलब्ध असलेल्या नैसर्गिक मल्टीमॉडल पर्याय `Llama-4-Scout-17B-16E-Instruct` वापरते. 


### मल्टिमोडल समर्थन (लामा 3.2 संकल्पना; उदाहरणे `Llama-4-Scout-17B-16E-Instruct` वापरतात)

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

## शिक्षण येथे थांबत नाही, प्रवास सुरू ठेवा

हा धडा पूर्ण केल्यानंतर, आमच्या [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) चे दर्शन करून तुमचे जेनेरेटीव्ह AI ज्ञान वाढवत राहा!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->