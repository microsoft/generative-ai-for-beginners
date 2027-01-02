# Mistral मॉडल के साथ निर्माण 

## परिचय 

इस पाठ में शामिल होगा: 
- अलग-अलग Mistral मॉडल का अन्वेषण 
- प्रत्येक मॉडल के उपयोग के मामलों और परिदृश्यों को समझना 
- प्रत्येक मॉडल की विशिष्ट विशेषताओं को दर्शाने वाले कोड नमूनों का अन्वेषण। 

## Mistral मॉडल 

इस पाठ में, हम 3 अलग-अलग Mistral मॉडल का अन्वेषण करेंगे: 
**Mistral Large**, **Mistral Small** और **Mistral Nemo**. 

नीचे दिए गए होस्ट किए गए Mistral अभ्यासों को छह महीने की समीक्षा अवधि में इस्तेमाल करने से पहले उनके जीवनचक्र को अपडेट करना आवश्यक है। जाँच के अनुसार, **11 दिसंबर 2026**, `Mistral-Large-3` पूर्वावलोकन में है और इसकी सेवानिवृत्ति की कोई प्रकाशित तारीख नहीं है, जबकि `mistral-small-2503` पहले ही अप्रचलित हो चुका है और इसकी सेवानिवृत्ति की तारीख **15 फ़रवरी 2027**. परिनियोजन से पहले [प्रदाता के जीवनचक्र की समीक्षा](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) देखें।

जब तक किसी संगत Mistral प्रतिस्थापन की पुष्टि नहीं हो जाती, तब तक जनरेशन मॉडल के विकल्प अपरिवर्तित रहेंगे। सुझाया गया Small प्रतिस्थापन, `mistralai-mistral-small-4-119b-2603`, प्रबंधित कंप्यूट का उपयोग करता है। [प्रबंधित कंप्यूट मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) इसी `/openai/v1/` अनुरोध संरचना का दस्तावेज़ीकरण करती है, लेकिन अनुरोधों में **परिनियोजन नाम**, का उपयोग होना चाहिए, कैटलॉग मॉडल ID का नहीं। API की समान संरचना से इस विशिष्ट मॉडल के सैंपलिंग व्यवहार या इसके समर्थन की पुष्टि नहीं होती, जो **11 जून 2027**.

होस्ट किए गए अभ्यास को फिर से शुरू करने के लिए, किसी अनुरक्षक को स्वीकृत Mistral मॉडल/संस्करण और रनटाइम टेम्पलेट, प्रबंधित-कंप्यूट एक्सेलरेटर कोटा, अनुमान बजट और उस होस्टिंग पथ के लिए जीवनचक्र संबंधी प्रमाण चाहिए। प्रबंधित कंप्यूट में आवंटित एक्सेलरेटर के लिए बिल आता है और मौजूदा होस्टेड ऑफ़र से अलग सामग्री-फ़िल्टरिंग ज़िम्मेदारियाँ होती हैं; पुराने मॉडल नाम को चलाने के लिए ही इसे प्रावधान न करें। `mistral-large-4-latest` जाँची गई अनुसूची में यह भी पूर्वावलोकन में है, इसलिए यह दस्तावेज़ीकृत छह-महीने का विकल्प नहीं है। स्थानीय NeMo/Large टोकनाइज़र अभ्यास अलग हैं: होस्टेड ऑफ़र की सेवानिवृत्ति से डाउनलोड की गई टोकनाइज़र फ़ाइलें सेवानिवृत्त नहीं होतीं।

Foundry Local के कैटलॉग में शामिल है `mistral-nemo-12b-instruct`। 11 दिसंबर 2026 को,
हमने इसका CPU वेरिएंट डाउनलोड किया, जिसका आकार `mistral-nemo-12b-instruct-generic-cpu:1` (लगभग
7 GB)था, और Foundry Local CLI 0.14.0 तथा रनटाइम पैकेज 2.4.1 के साथ इसका परीक्षण किया। इसने
एक छोटे प्रॉम्प्ट का जवाब दिया और एक वाक्यांश का स्पैनिश में अनुवाद किया। एक अनुरोध में
मॉडल को फ़ंक्शन टूल देने पर सर्वर त्रुटि आई, इसलिए इस रिलीज़ में इस वेरिएंट के साथ
स्थानीय टूल कॉलिंग पर निर्भर न रहें। ये छोटे परीक्षण
Large और/Small की तुलना या संपूर्ण रिट्रीवल अभ्यास की पुष्टि नहीं करते।
[स्थानीय संगतता मैट्रिक्स](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
इन क्षमताओं और जीवनचक्र सीमाओं को अलग-अलग रखता है।

> **ध्यान दें:** GitHub Models को जुलाई 2026 के अंत में बंद कर दिया गया था, इसलिए इस पाठ में Microsoft Foundry Models का उपयोग किया गया है। AI मॉडल के साथ प्रोटोटाइप बनाने के लिए [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) का उपयोग करने के बारे में अधिक जानकारी यहाँ दी गई है। 


## Mistral Large 3
Mistral Large 3 इस समय Mistral का प्रमुख मॉडल है और इसे एंटरप्राइज़ उपयोग के लिए डिज़ाइन किया गया है। Microsoft Foundry पर यह इस मॉडल ID के साथ उपलब्ध है `Mistral-Large-3`.

> **ध्यान दें:** इस पाठ के पुराने संस्करणों में Mistral Large 2 का उपयोग किया गया था (`Mistral-large-2407`)। वह मॉडल और उसका उत्तराधिकारी `Mistral-large-2411` Microsoft Foundry से सेवानिवृत्त हो चुके हैं, इसलिए अब नमूनों में Mistral Large 3 का उपयोग किया जाता है।

पहले के Mistral Large संस्करणों की तुलना में, यह मॉडल ये सुविधाएँ देता है
-  बड़ी संदर्भ विंडो - 256k टोकन तक
-  Apache 2.0 License के अंतर्गत ओपन वेट्स, जिनमें स्पार्स Mixture-of-Experts (MoE) आर्किटेक्चर का उपयोग किया गया है
-  बहुभाषी कार्यों में दमदार प्रदर्शन - भाषाओं में अंग्रेज़ी, फ़्रेंच, जर्मन, स्पैनिश, इतालवी, पुर्तगाली, डच, रूसी, चीनी, जापानी, कोरियाई, अरबी और हिंदी शामिल हैं।

इन सुविधाओं के कारण, Mistral Large इन कार्यों में उत्कृष्ट है 
- *रिट्रीवल ऑगमेंटेड जनरेशन (RAG)* - बड़ी संदर्भ विंडो के कारण
- *फ़ंक्शन कॉलिंग* - इस मॉडल में अंतर्निहित फ़ंक्शन कॉलिंग है, जिससे बाहरी टूल और API के साथ एकीकरण संभव होता है। ये कॉल समानांतर रूप से या क्रम में एक के बाद एक की जा सकती हैं। 
- *कोड जनरेशन* - यह मॉडल Python, Java, TypeScript और C++ जनरेशन में उत्कृष्ट है। 

### Mistral Large 3 का उपयोग करके RAG का उदाहरण 

इस उदाहरण में, हम एक टेक्स्ट दस्तावेज़ पर RAG पैटर्न चलाने के लिए Mistral Large 3 का उपयोग कर रहे हैं। प्रश्न कोरियाई भाषा में लिखा गया है और लेखक की कॉलेज से पहले की गतिविधियों के बारे में पूछता है। 

यह उपयोग करता है `text-embedding-3-small` (Azure संस्करण `1`) दस्तावेज़ और प्रश्न, दोनों के एम्बेडिंग बनाने के लिए। एक **एम्बेडिंग** संख्याओं की एक सूची होती है, जो टेक्स्ट का अर्थ दर्शाती है; FAISS इन सूचियों में मिलते-जुलते अंश खोजता है। यह होस्टेड Cohere `embed-v-4-0` ऑफ़र की जगह लेता है, जिसकी सेवानिवृत्ति **1 जून 2027**, को है, और Mistral जनरेशन अभ्यास में कोई बदलाव नहीं करता।

एम्बेडिंग मॉडल को उसी Foundry संसाधन में परिनियोजित करें और सेट करें `AZURE_INFERENCE_EMBEDDINGS_MODEL` को उसके परिनियोजन नाम पर। सभी **दस्तावेज़ और क्वेरी वेक्टर फिर से बनाने और इंडेक्स को पुनर्निर्मित करने के लिए, पूरा रिट्रीवल सेल दोबारा चलाएँ।** भले ही दो मॉडल समान संख्या में मान उत्पन्न करें, उनके वेक्टर एक-दूसरे के स्थान पर इस्तेमाल नहीं किए जा सकते। एम्बेडिंग में यह बदलाव Mistral जनरेशन के जीवनचक्र अवरोध को दूर नहीं करता।

नमूने Microsoft Foundry Models को `openai` Python पैकेज (`pip install openai`) के ज़रिए, Foundry संसाधन के OpenAI-संगत `/openai/v1/` एंडपॉइंट पर कॉल करते हैं। 

Mistral मॉडल को भेजे गए प्रॉम्प्ट में प्रश्न और उससे मिलते-जुलते प्राप्त अंश, दोनों शामिल होते हैं। इसके बाद मॉडल प्राकृतिक भाषा में जवाब देता है। 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small, Mistral मॉडल परिवार का एक अन्य मॉडल है, जो प्रीमियर/एंटरप्राइज़ श्रेणी में आता है। नाम से ज़ाहिर है कि यह एक छोटा भाषा मॉडल है (SLM)। Mistral Small का उपयोग करने के फ़ायदे हैं: 
- Mistral Large और NeMo जैसे Mistral LLM की तुलना में कम लागत - कीमत में 80% की कमी
- कम लेटेंसी - Mistral के LLM की तुलना में तेज़ जवाब
- लचीला - आवश्यक संसाधनों पर कम पाबंदियों के साथ इसे अलग-अलग परिवेशों में परिनियोजित किया जा सकता है। 


Mistral Small इन कामों के लिए बढ़िया है: 
- टेक्स्ट-आधारित कार्य, जैसे सारांश बनाना, भाव विश्लेषण और अनुवाद। 
- लागत-प्रभावशीलता के कारण बार-बार अनुरोध किए जाने वाले एप्लिकेशन 
- समीक्षा और कोड सुझाव जैसे कम-लेटेंसी वाले कोड कार्य 

> **जीवनचक्र अवरोध:** `mistral-small-2503` को **9 अक्टूबर 2026** को अप्रचलित घोषित किया गया था और इसकी सेवानिवृत्ति की तारीख **15 फ़रवरी 2027**. है। इस अभ्यास के लिए नया परिनियोजन शुरू न करें। [Foundry मॉडल सेवानिवृत्ति अनुसूची](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)देखें; प्रतिस्थापन में इस तुलना का Mistral उद्देश्य बरकरार रहना चाहिए और उसके API अनुबंध की पुष्टि होनी चाहिए।

## Mistral Small और Mistral Large की तुलना 

Mistral Small और Large के बीच लेटेंसी का अंतर दिखाने के लिए, नीचे दिए गए सेल चलाएँ। 

आपको प्रतिक्रिया समय में 3-5 सेकंड का अंतर दिखना चाहिए। एक ही प्रॉम्प्ट पर जवाबों की लंबाई और शैली पर भी ध्यान दें।  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo, Apache 2.0 License के अंतर्गत जारी किया गया एक ओपन मॉडल है। 

इसे Mistral के पहले के ओपन-सोर्स LLM, Mistral 7B, का उन्नत संस्करण माना जाता है। 

NeMo मॉडल की कुछ अन्य विशेषताएँ हैं: 

- *अधिक कुशल टोकनीकरण:* यह मॉडल अधिक प्रचलित tiktoken के बजाय Tekken टोकनाइज़र का उपयोग करता है। इससे कई भाषाओं और कोड में बेहतर प्रदर्शन मिलता है। 

- *फ़ाइन-ट्यूनिंग:* बेस मॉडल फ़ाइन-ट्यूनिंग के लिए उपलब्ध है। इससे उन उपयोग के मामलों में अधिक लचीलापन मिलता है जहाँ फ़ाइन-ट्यूनिंग की आवश्यकता हो सकती है। 

- *फ़ंक्शन कॉलिंग:* Mistral ने NeMo को फ़ंक्शन कॉलिंग के लिए प्रशिक्षित किया है, यानी मॉडल आपके कोड से कोई टूल चलाने का अनुरोध कर सकता है। आपके रनटाइम को भी टूल कॉल का समर्थन करना चाहिए। इस समीक्षा में, Foundry Local ने NeMo के CPU वेरिएंट के लिए फ़ंक्शन-टूल अनुरोध अस्वीकार कर दिया, इसलिए पहले अपने सेटअप का परीक्षण करें।


### टोकनाइज़र की तुलना 

इस नमूने में, हम देखेंगे कि Mistral NeMo, Mistral Large की तुलना में टोकनीकरण को कैसे संभालता है। 

दोनों नमूनों में एक ही प्रॉम्प्ट दिया जाता है। Mistral NeMo में Tekken टोकनाइज़र आया, जिसे पहले के Mistral Large संस्करणों में इस्तेमाल किए गए पुराने SentencePiece टोकनाइज़र की तुलना में कम टोकन चाहिए। Mistral Large 3 भी अब Tekken का उपयोग करता है, इसलिए दोनों नमूनों में टोकन की संख्या समान होनी चाहिए। 

> **ध्यान दें:** Microsoft Foundry मॉडल कैटलॉग में अब Mistral NeMo उपलब्ध नहीं है। नीचे दिए गए टोकनाइज़र नमूने स्थानीय रूप से `mistral-common` पैकेज के साथ चलते हैं, जो Hugging Face से प्रत्येक मॉडल की टोकनाइज़र फ़ाइल डाउनलोड करता है; इसलिए उन्हें मॉडल परिनियोजन या API कुंजी की आवश्यकता नहीं होती।

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## सीखना यहीं नहीं रुकता, अपनी यात्रा जारी रखें

यह पाठ पूरा करने के बाद, हमारा [Generative AI Learning संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें और Generative AI के बारे में अपना ज्ञान बढ़ाते रहें!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->