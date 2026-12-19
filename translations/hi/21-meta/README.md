# Meta परिवार के मॉडल्स के साथ निर्माण 

## परिचय 

इस पाठ में शामिल होंगे: 

- Meta परिवार के दो मुख्य मॉडल—Llama 3.1 और Llama 3.2—और साथ ही कोड उदाहरणों में उपयोग किए गए वर्तमान में उपलब्ध विकल्पों का परिचय (Llama 3.3 और Llama 4) 
- प्रत्येक मॉडल के उपयोग के मामलों और परिदृश्यों को समझना 
- प्रत्येक मॉडल की अनूठी विशेषताओं को दिखाने वाला कोड उदाहरण 


## Meta परिवार के मॉडल 

इस पाठ में हम Meta परिवार या "Llama Herd" के 2 मॉडल—Llama 3.1 और Llama 3.2—के बारे में जानेंगे। मौजूदा कोड उदाहरण होस्ट किए गए Llama 3.3 और Llama 4 ऑफ़र का उपयोग करते हैं, लेकिन नीचे बताई गई छह महीने की सीखने की अवधि के दौरान वे उपलब्ध नहीं होंगे।

ये मॉडल अलग-अलग रूपों में आते हैं और यहाँ उपलब्ध हैं [Microsoft Foundry Models कैटलॉग में](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **ध्यान दें:** GitHub Models को जुलाई 2026 के अंत में बंद कर दिया गया था। इनके उपयोग के बारे में अधिक जानकारी यहाँ है [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) के साथ AI मॉडल का प्रोटोटाइप बनाने के लिए।

> **जीवनचक्र संबंधी बाधा (11 दिसंबर 2026 को जाँचा गया):** नीचे होस्ट किए गए `Llama-3.3-70B-Instruct` और `Llama-4-Scout-17B-16E-Instruct` ऑफ़र की सेवा समाप्त हो जाएगी **3 फ़रवरी 2027 को**, से पहले **11 जून 2027 की** अंतिम तिथि। आवश्यक अवधि तक समर्थित होने वाले किसी संगत Meta विकल्प की पुष्टि नहीं हुई है, इसलिए जनरेशन के विकल्पों में कोई बदलाव नहीं किया गया है। देखें [प्रदाता के जीवनचक्र की समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)। इससे डाउनलोड किए जा सकने वाले Llama वेट बंद नहीं होते और न ही इसका अर्थ है कि कोई अन्य प्रकाशक इस Meta पाठ का समकक्ष विकल्प है।

होस्ट की गई लैब को फिर से उपलब्ध कराने के लिए, किसी अनुरक्षक को दस्तावेज़ित जीवनचक्र वाला, उसी प्रकाशक का होस्टिंग विकल्प चुनना होगा: स्वीकृत प्रबंधित-कंप्यूट परिनियोजन या अलग से समर्थित स्थानीय रनटाइम। कोड बदलने से पहले Llama लाइसेंस, एक्सेलरेटर या स्थानीय हार्डवेयर की आवश्यकताओं, लागत, और नीचे उपयोग किए गए टूल-कॉलिंग तथा इमेज-इनपुट व्यवहार की पुष्टि करें। जाँचे गए शेड्यूल में इन होस्ट किए गए ऑफ़र के लिए कोई विकल्प सूचीबद्ध नहीं है; किसी अन्य प्रकाशक पर स्विच न करें और न ही यह मानें कि वेट डाउनलोड करने से होस्ट की गई लैब काम करती रहेगी।

कोई Meta/Llama प्रविष्टि Foundry Local कैटलॉग में नहीं मिली, जिसे इस
समीक्षा के लिए जाँचा गया था। Foundry Local का कोई विकल्प या काम करने वाली स्थानीय टूल/और विज़न लैब होने का दावा नहीं किया गया है।
देखें [स्थानीय संगतता मैट्रिक्स](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

मॉडल के प्रकार (जैसा कि मूल रूप से इस पाठ में शामिल किया गया था): 
- Llama 3.1 - 70B Instruct (बंद) 
- Llama 3.1 - 405B Instruct (बंद) 
- Llama 3.2 - 11B Vision Instruct (बंद) 
- Llama 3.2 - 90B Vision Instruct (बंद) 

कोड उदाहरणों में उपयोग किए गए वर्तमान में उपलब्ध विकल्प: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ध्यान दें: ऊपर बताए गए Llama 3 के रूप ऐतिहासिक संदर्भ के लिए रखे गए हैं और अब Microsoft Foundry Models में उपलब्ध नहीं हैं.*

## Llama 3.1 

405 अरब पैरामीटर के साथ, Llama 3.1 ओपन सोर्स LLM श्रेणी में आता है। 

यह मॉडल पहले के Llama 3 संस्करण का उन्नत रूप है, जो ये सुविधाएँ देता है: 

- बड़ी संदर्भ विंडो—8k टोकन की तुलना में 128k टोकन 
- अधिकतम आउटपुट टोकन की संख्या अधिक—2048 की तुलना में 4096 
- बेहतर बहुभाषी समर्थन—प्रशिक्षण टोकन की संख्या बढ़ने के कारण 

इनकी मदद से Llama 3.1, GenAI एप्लिकेशन बनाते समय अधिक जटिल उपयोग के मामलों को संभाल सकता है, जिनमें शामिल हैं: 
- नेटिव फ़ंक्शन कॉलिंग—LLM वर्कफ़्लो के बाहर बाहरी टूल और फ़ंक्शन को कॉल करने की क्षमता
- बेहतर RAG प्रदर्शन—अधिक बड़ी संदर्भ विंडो के कारण 
- सिंथेटिक डेटा जनरेशन—फ़ाइन-ट्यूनिंग जैसे कार्यों के लिए प्रभावी डेटा बनाने की क्षमता 

### नेटिव फ़ंक्शन कॉलिंग 

Llama 3.1 को फ़ंक्शन या टूल कॉल करने में अधिक प्रभावी बनाने के लिए फ़ाइन-ट्यून किया गया है। इसमें दो अंतर्निहित टूल भी हैं, जिन्हें मॉडल उपयोगकर्ता के प्रॉम्प्ट के आधार पर इस्तेमाल किए जाने की आवश्यकता पहचान सकता है। ये टूल हैं: 

- **Brave Search** - वेब खोज करके मौसम जैसी नवीनतम जानकारी प्राप्त करने के लिए इसका उपयोग किया जा सकता है 
- **Wolfram Alpha** - अधिक जटिल गणितीय गणनाओं के लिए इसका उपयोग किया जा सकता है, जिससे अपने फ़ंक्शन लिखने की आवश्यकता नहीं होती। 

आप अपने कस्टम टूल भी बना सकते हैं, जिन्हें LLM कॉल कर सकता है। 

नीचे दिए गए कोड उदाहरण में: 

- हम उपलब्ध टूल परिभाषित करते हैं (brave_search, wolfram_alpha) सिस्टम प्रॉम्प्ट में। 
- ऐसा उपयोगकर्ता प्रॉम्प्ट भेजें जिसमें किसी शहर के मौसम के बारे में पूछा गया हो। 
- LLM, Brave Search टूल के लिए एक टूल कॉल के साथ जवाब देगा, जो कुछ इस तरह दिखेगा `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ध्यान दें: यह उदाहरण केवल टूल कॉल करता है। यदि आप परिणाम प्राप्त करना चाहते हैं, तो आपको Brave API पेज पर एक मुफ़्त खाता बनाना होगा और फ़ंक्शन को स्वयं परिभाषित करना होगा।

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

LLM होने के बावजूद, Llama 3.1 की एक सीमा यह है कि इसमें मल्टीमॉडल क्षमता नहीं है। यानी, यह प्रॉम्प्ट के रूप में इमेज जैसे अलग-अलग प्रकार के इनपुट का उपयोग करके जवाब नहीं दे सकता। यह क्षमता Llama 3.2 की मुख्य विशेषताओं में से एक है। इसकी अन्य विशेषताएँ भी हैं: 

- मल्टीमॉडल क्षमता—टेक्स्ट और इमेज, दोनों प्रकार के प्रॉम्प्ट का मूल्यांकन करने की क्षमता 
- छोटे से मध्यम आकार के विकल्प (11B और 90B) - इससे परिनियोजन के लचीले विकल्प मिलते हैं, 
- केवल टेक्स्ट वाले विकल्प (1B और 3B) - इससे मॉडल को एज डिवाइसों पर परिनियोजित किया जा सकता है / मोबाइल डिवाइसों पर, और विलंबता कम रहती है 

मल्टीमॉडल समर्थन ओपन सोर्स मॉडल की दुनिया में एक बड़ा कदम है। नीचे दिया गया कोड उदाहरण इमेज का विश्लेषण पाने के लिए इमेज और टेक्स्ट प्रॉम्प्ट, दोनों का उपयोग करता है। चूँकि Llama 3.2 90B Vision Instruct बंद हो चुका है, इसलिए उदाहरण में उपयोग किया गया है `Llama-4-Scout-17B-16E-Instruct`, जो वर्तमान में उपलब्ध एक नेटिव मल्टीमॉडल विकल्प है। 


### मल्टीमॉडल समर्थन (Llama 3.2 की अवधारणा; उदाहरण में उपयोग किया गया है `Llama-4-Scout-17B-16E-Instruct`)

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

## सीखना यहीं नहीं रुकता, अपनी यात्रा जारी रखें

यह पाठ पूरा करने के बाद, देखें [Generative AI Learning संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ताकि Generative AI के अपने ज्ञान को और बेहतर बना सकें!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->