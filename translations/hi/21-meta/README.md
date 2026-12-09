# मेटा फैमिली मॉडल के साथ निर्माण  

## परिचय  

इस पाठ में कवर किया जाएगा:  

- Meta परिवार के दो मुख्य मॉडल—Llama 3.1 और Llama 3.2—के साथ-साथ कोड नमूनों में उपयोग किए गए वर्तमान में उपलब्ध विकल्पों (Llama 3.3 और Llama 4) का अन्वेषण
- प्रत्येक मॉडल के उपयोग के मामलों और परिदृश्यों को समझना
- प्रत्येक मॉडल की विशिष्ट विशेषताओं को दिखाने वाला कोड नमूना 


## मेटा मॉडल परिवार  

इस पाठ में, हम Meta परिवार या "Llama Herd" के 2 मॉडल—Llama 3.1 और Llama 3.2—का अन्वेषण करेंगे। चलाए जा सकने वाले कोड उदाहरणों में Llama 3.3 और Llama 4 का उपयोग किया गया है, जो वर्तमान में Microsoft Foundry Models कैटलॉग में उपलब्ध विकल्प हैं।

ये मॉडल विभिन्न वैरिएंट्स में उपलब्ध हैं और [Microsoft Foundry Models कैटलॉग](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) में उपलब्ध हैं।  

> **Note:** GitHub Models को जुलाई 2026 के अंत में बंद कर दिया गया था। AI मॉडल के साथ प्रोटोटाइप बनाने के लिए [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) का उपयोग करने के बारे में अधिक जानकारी यहाँ दी गई है।

> **ध्यान दें:** जिन विशिष्ट मॉडल संस्करणों (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) के लिए यह पाठ मूल रूप से लिखा गया था, उन्हें तब से Microsoft Foundry Models कैटलॉग से हटा दिया गया है। नीचे दिए गए कोड उदाहरण Microsoft Foundry Models कैटलॉग में वर्तमान में उपलब्ध विकल्पों के रूप में `Llama-3.3-70B-Instruct` और `Llama-4-Scout-17B-16E-Instruct` का उपयोग करते हैं, इसलिए वे आज भी चलते हैं।

मॉडल के प्रकार (जैसा कि मूल रूप से इस पाठ में शामिल किया गया था): 
- Llama 3.1 - 70B Instruct (सेवानिवृत्त) 
- Llama 3.1 - 405B Instruct (सेवानिवृत्त) 
- Llama 3.2 - 11B Vision Instruct (सेवानिवृत्त) 
- Llama 3.2 - 90B Vision Instruct (सेवानिवृत्त) 

कोड उदाहरणों में वर्तमान में उपयोग किए गए उपलब्ध विकल्प: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*नोट: ऊपर चर्चा किए गए Llama 3 वेरिएंट ऐतिहासिक संदर्भ के लिए रखे गए हैं और अब Microsoft Foundry Models में उपलब्ध नहीं हैं।*

## Llama 3.1  

405 अरब पैरामीटर्स के साथ, Llama 3.1 ओपन सोर्स LLM श्रेणी में आता है।  

यह मॉडल पहले रिलीज़ Llama 3 के अपग्रेड के रूप में निम्नलिखित विशेषताएं प्रदान करता है:  

- बड़ा कॉन्टेक्स्ट विंडो - 128k टोकन बनाम 8k टोकन  
- अधिकतम आउटपुट टोकन अधिक - 4096 बनाम 2048  
- बेहतर बहुभाषी समर्थन - प्रशिक्षण टोकन में वृद्धि के कारण  

ये सुविधाएं Llama 3.1 को जेनएआई अनुप्रयोगों को बनाते समय अधिक जटिल उपयोग मामलों को संभालने में सक्षम बनाती हैं जिनमें शामिल हैं:  
- नेटिव फंक्शन कॉलिंग - बाहरी टूल और फंक्शन को LLM वर्कफ़्लो के बाहर कॉल करने की क्षमता  
- बेहतर RAG प्रदर्शन - अधिक कॉन्टेक्स्ट विंडो के कारण  
- सिंथेटिक डेटा जनरेशन - फाइन-ट्यूनिंग जैसे कार्यों के लिए प्रभावी डेटा बनाने की क्षमता  

### नेटिव फंक्शन कॉलिंग  

Llama 3.1 को फंक्शन या टूल कॉल करने में अधिक प्रभावी बनने के लिए फाइन-ट्यून किया गया है। इसमें दो बिल्ट-इन टूल्स भी शामिल हैं जिन्हें मॉडल उपयोगकर्ता के प्रॉम्प्ट के आधार पर उपयोग करने की आवश्यकता पहचान सकता है। ये टूल हैं:  

- **ब्रेव सर्च** - वेब सर्च करके नवीनतम जानकारी जैसे मौसम प्राप्त करने के लिए इस्तेमाल किया जा सकता है  
- **वोल्फ्राम अल्फा** - और अधिक जटिल गणितीय गणनाओं के लिए इस्तेमाल किया जा सकता है, इसलिए अपनी स्वयं की फंक्शन लिखने की जरूरत नहीं है।  

आप अपने स्वयं के कस्टम टूल भी बना सकते हैं जिन्हें LLM कॉल कर सकता है।  

नीचे दिए गए कोड उदाहरण में:  

- सिस्टम प्रॉम्प्ट में उपलब्ध टूल्स (brave_search, wolfram_alpha) परिभाषित किए गए हैं।  
- एक उपयोगकर्ता प्रॉम्प्ट भेजा जाता है जो किसी विशेष शहर के मौसम के बारे में पूछता है।  
- LLM ब्रेव सर्च टूल को कॉल के साथ जवाब देगा जो इस प्रकार दिखेगा `<|python_tag|>brave_search.call(query="Stockholm weather")`  

*नोट: यह उदाहरण केवल टूल कॉल करता है, यदि आप परिणाम प्राप्त करना चाहते हैं, तो आपको ब्रेव API पेज पर एक मुफ्त खाता बनाना होगा और फंक्शन को परिभाषित करना होगा।  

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

LLM होते हुए भी, Llama 3.1 की एक सीमा इसकी मल्टीमॉडलिटी की कमी है। अर्थात्, यह इमेज जैसे विभिन्न प्रकार के इनपुट को प्रॉम्प्ट के रूप में उपयोग करने और प्रतिक्रिया प्रदान करने में सक्षम नहीं है। यह क्षमता Llama 3.2 की मुख्य विशेषताओं में से एक है। ये विशेषताएं भी शामिल हैं:  

- मल्टीमॉडलिटी - टेक्स्ट और इमेज दोनों प्रॉम्प्ट का मूल्यांकन करने की क्षमता  
- छोटे से मध्यम आकार के वैरिएंट्स (11B और 90B) - जिससे लचीली डिप्लॉयमेंट विकल्प मिलते हैं,  
- केवल टेक्स्ट वैरिएंट्स (1B और 3B) - यह मॉडल को एज / मोबाइल उपकरणों पर डिप्लॉय करने की अनुमति देता है और कम लेटेंसी प्रदान करता है  

बहु-मोडल समर्थन ओपन सोर्स मॉडल की दुनिया में एक बड़ा कदम है। नीचे दिया गया कोड उदाहरण छवि का विश्लेषण प्राप्त करने के लिए छवि और टेक्स्ट प्रॉम्प्ट, दोनों का उपयोग करता है। चूँकि Llama 3.2 90B Vision Instruct को रिटायर कर दिया गया है, इसलिए इस उदाहरण में `Llama-4-Scout-17B-16E-Instruct` का उपयोग किया गया है, जो वर्तमान में उपलब्ध एक नेटिव बहु-मोडल विकल्प है। 


### बहु-मोडल समर्थन (Llama 3.2 की अवधारणा; उदाहरण में `Llama-4-Scout-17B-16E-Instruct` का उपयोग किया गया है)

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

## सीखना यहीं खत्म नहीं होता, यात्रा जारी रखें  

इस पाठ को पूरा करने के बाद, हमारी [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें ताकि आपके Generative AI ज्ञान को और बढ़ाया जा सके!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->