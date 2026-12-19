# Meta परिवारका मोडेलहरू प्रयोग गरेर निर्माण 

## परिचय 

यस पाठमा समेटिने विषयहरू: 

- Meta परिवारका दुई मुख्य मोडेलहरू—Llama 3.1 र Llama 3.2—अन्वेषण गर्ने, साथै कोडका उदाहरणहरूमा प्रयोग गरिएका हाल उपलब्ध विकल्पहरू (Llama 3.3 र Llama 4) 
- प्रत्येक मोडेलका प्रयोगका क्षेत्र र परिदृश्यहरू बुझ्ने 
- प्रत्येक मोडेलका विशेष सुविधाहरू देखाउने कोडको उदाहरण 


## Meta परिवारका मोडेलहरू 

यस पाठमा हामी Meta परिवार अर्थात् "Llama Herd" का दुई मोडेल—Llama 3.1 र Llama 3.2—अन्वेषण गर्नेछौँ। हालका कोड उदाहरणहरूमा होस्ट गरिएका Llama 3.3 र Llama 4 प्रस्तावहरू प्रयोग गरिएका छन्, तर तल वर्णन गरिएको छ महिनाको सिकाइ अवधिका लागि ती अनुपलब्ध छन्।

यी मोडेलहरू विभिन्न संस्करणमा उपलब्ध छन् र यहाँ पाइन्छन् [Microsoft Foundry Models सूची](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **ध्यान दिनुहोस्:** GitHub Models लाई जुलाई २०२६ को अन्त्यमा बन्द गरिएको थियो। प्रयोग गर्नेबारे थप विवरण यहाँ छन् [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI मोडेलहरूबाट नमुना निर्माण गर्न।

> **जीवनचक्र अवरोध (११ डिसेम्बर २०२६ मा जाँच गरिएको):** तल प्रयोग गरिएका होस्ट गरिएका `Llama-3.3-70B-Instruct` र `Llama-4-Scout-17B-16E-Instruct` प्रस्तावहरू **३ फेब्रुअरी २०२७**, को अघि नै बन्द हुन्छन्, जुन **११ जुन २०२७** को अन्तिम मितिभन्दा अगाडि हो। उपयुक्त समयावधि पूरा गर्ने Meta को कुनै प्रतिस्थापन प्रमाणित नभएकाले तिनका उत्पादनका विकल्पहरू परिवर्तन गरिएका छैनन्। हेर्नुहोस् [प्रदायकको जीवनचक्र समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)। यसले डाउनलोड गर्न सकिने Llama का तौलहरू बन्द गर्दैन, न त अर्को प्रकाशक Meta को यो पाठका लागि समकक्ष प्रतिस्थापन हो भन्ने अर्थ दिन्छ।

होस्ट गरिएको प्रयोगशाला पुनः सञ्चालन गर्न, अनुरक्षकले दस्तावेज गरिएको जीवनचक्रसहित सोही प्रकाशकको होस्टिङ मार्ग छनोट गर्नुपर्छ: स्वीकृत व्यवस्थित-कम्प्युट तैनाथी वा छुट्टै समर्थित स्थानीय रनटाइम। कोड परिवर्तन गर्नुअघि Llama को इजाजतपत्र, एक्सेलेरेटर वा स्थानीय हार्डवेयरका आवश्यकताहरू, लागत, र तल प्रयोग गरिएका उपकरण-आह्वान तथा छवि-इनपुट व्यवहारहरू पुष्टि गर्नुहोस्। जाँच गरिएको समयतालिकामा यी होस्ट गरिएका प्रस्तावहरूका लागि कुनै प्रतिस्थापन सूचीबद्ध छैन; अर्को प्रकाशकमा नसर्नुहोस् र तौलहरू डाउनलोड गर्नाले होस्ट गरिएको प्रयोगशाला अझै काम गर्छ भन्ने प्रमाणित हुन्छ भनी नमान्नुहोस्।

कुनै पनि Meta/Llama प्रविष्टि यस समीक्षाका लागि जाँच गरिएको Foundry Local सूचीमा फेला परेन।
कुनै Foundry Local विकल्प वा काम गर्ने स्थानीय उपकरण-/दृष्टि प्रयोगशाला भएको दाबी गरिएको छैन।
हेर्नुहोस् [स्थानीय अनुकूलता तालिका](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

मोडेलका संस्करणहरू (यस पाठमा मूल रूपमा समेटिएअनुसार): 
- Llama 3.1 - 70B Instruct (बन्द गरिएको) 
- Llama 3.1 - 405B Instruct (बन्द गरिएको) 
- Llama 3.2 - 11B Vision Instruct (बन्द गरिएको) 
- Llama 3.2 - 90B Vision Instruct (बन्द गरिएको) 

कोडका उदाहरणहरूमा प्रयोग गरिएका हाल उपलब्ध विकल्पहरू: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ध्यान दिनुहोस्: माथि छलफल गरिएका Llama 3 संस्करणहरू ऐतिहासिक सन्दर्भका लागि राखिएका हुन् र Microsoft Foundry Models मा अब उपलब्ध छैनन्.*

## Llama 3.1 

४०५ अर्ब प्यारामिटर भएको Llama 3.1 खुला स्रोत LLM श्रेणीमा पर्छ। 

पहिलेको Llama 3 संस्करणको तुलनामा यस मोडेलमा यी सुधारहरू छन्: 

- ठूलो सन्दर्भ विन्डो - ८ हजारको सट्टा १२८ हजार टोकन 
- अधिकतम आउटपुट टोकनको ठूलो सङ्ख्या - २०४८ को सट्टा ४०९६ 
- टोकनहरूको प्रशिक्षण सङ्ख्या बढेकाले राम्रो बहुभाषिक समर्थन 

यी सुविधाहरूले GenAI अनुप्रयोगहरू निर्माण गर्दा Llama 3.1 लाई अझ जटिल प्रयोगका अवस्थाहरू सम्हाल्न सक्षम बनाउँछन्, जसमा समावेश छन्: 
- नेटिभ फङ्सन कलिङ - LLM कार्यप्रवाहबाहिरका बाह्य उपकरण र फङ्सनहरू बोलाउने क्षमता
- राम्रो RAG कार्यसम्पादन - ठूलो सन्दर्भ विन्डोका कारण 
- सिन्थेटिक डेटा उत्पादन - फाइन-ट्युनिङजस्ता कार्यका लागि प्रभावकारी डेटा सिर्जना गर्ने क्षमता 

### नेटिभ फङ्सन कलिङ 

फङ्सन वा उपकरण कल गर्न अझ प्रभावकारी हुन Llama 3.1 लाई फाइन-ट्युन गरिएको छ। यसमा दुईवटा अन्तर्निर्मित उपकरण पनि छन्, जसलाई प्रयोगकर्ताको प्रम्प्टका आधारमा प्रयोग गर्नुपर्ने हो भनी मोडेलले पहिचान गर्न सक्छ। ती उपकरणहरू हुन्: 

- **Brave Search** वेब खोजी गरेर मौसमजस्ता अद्यावधिक जानकारी प्राप्त गर्न प्रयोग गर्न सकिन्छ 
- **Wolfram Alpha** यसलाई जटिल गणितीय गणनाका लागि प्रयोग गर्न सकिन्छ, त्यसैले आफ्नै फङ्सन लेख्न आवश्यक पर्दैन। 

तपाईं LLM ले बोलाउन सक्ने आफ्नै अनुकूल उपकरणहरू पनि बनाउन सक्नुहुन्छ। 

तलको कोड उदाहरणमा: 

- हामी उपलब्ध उपकरणहरू परिभाषित गर्छौँ (brave_search, wolfram_alpha) सिस्टम प्रम्प्टमा। 
- निश्चित सहरको मौसमबारे सोध्ने प्रयोगकर्ता प्रम्प्ट पठाउनुहोस्। 
- LLM ले Brave Search उपकरणलाई बोलाउने उपकरण कलसहित जवाफ दिनेछ, जुन यस्तो देखिनेछ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ध्यान दिनुहोस्: यो उदाहरणले उपकरण कल मात्र गर्छ। नतिजाहरू प्राप्त गर्न Brave API पृष्ठमा नि:शुल्क खाता बनाउनुपर्नेछ र फङ्सन आफैँ परिभाषित गर्नुपर्नेछ।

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

LLM भए तापनि, Llama 3.1 को एउटा सीमितता बहुविध-मोडल क्षमता नहुनु हो। अर्थात्, प्रम्प्टका रूपमा छविजस्ता विभिन्न प्रकारका इनपुट प्रयोग गरेर जवाफ दिन नसक्नु। यो क्षमता Llama 3.2 को प्रमुख विशेषताहरूमध्ये एक हो। यसका अन्य सुविधाहरूमा समावेश छन्: 

- बहुविध-मोडल क्षमता - पाठ र छवि दुवै प्रकारका प्रम्प्ट मूल्याङ्कन गर्न सक्ने 
- सानादेखि मध्यम आकारका संस्करणहरू (11B र 90B) - यसले लचिलो तैनाथी विकल्पहरू उपलब्ध गराउँछ, 
- पाठ-मात्र संस्करणहरू (1B र 3B) - यसले मोडेललाई एज उपकरणहरूमा तैनाथ गर्न दिन्छ / मोबाइल उपकरणहरूमा र कम विलम्बता उपलब्ध गराउँछ 

बहुविध-मोडल समर्थन खुला स्रोत मोडेलहरूको क्षेत्रमा ठूलो कदम हो। तलको कोड उदाहरणले छविको विश्लेषण प्राप्त गर्न छवि र पाठ दुवै प्रम्प्टका रूपमा लिन्छ। Llama 3.2 90B Vision Instruct बन्द गरिएकाले, उदाहरणमा प्रयोग गरिएको छ `Llama-4-Scout-17B-16E-Instruct`, हाल उपलब्ध नेटिभ बहुविध-मोडल विकल्प। 


### बहुविध-मोडल समर्थन (Llama 3.2 को अवधारणा; उदाहरणमा प्रयोग गरिएको `Llama-4-Scout-17B-16E-Instruct`)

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

## सिकाइ यहाँ रोकिन्न, यात्रा जारी राख्नुहोस्

यो पाठ पूरा गरेपछि, हाम्रो [जेनेरेटिभ AI सिकाइ सङ्ग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेरेर जेनेरेटिभ AI सम्बन्धी आफ्नो ज्ञान अझ बढाउनुहोस्!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->