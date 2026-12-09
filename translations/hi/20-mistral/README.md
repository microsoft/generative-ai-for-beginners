# Mistral मॉडल्स के साथ निर्माण 

## परिचय 

इस पाठ में शामिल होंगे: 
- अलग-अलग Mistral मॉडल्स को जानना 
- हर मॉडल के उपयोग के मामलों और परिदृश्यों को समझना 
- हर मॉडल की अनूठी विशेषताओं को दर्शाने वाले कोड नमूनों को देखना। 

## Mistral मॉडल्स 

इस पाठ में, हम 3 अलग-अलग Mistral मॉडल्स के बारे में जानेंगे: 
**Mistral Large**, **Mistral Small** और **Mistral Nemo**. 

Mistral Large और Mistral Small, [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) पर उपलब्ध हैं और इनके लिए आपके Azure सब्सक्रिप्शन पर उपयोग के अनुसार भुगतान लिया जाता है। Mistral NeMo अब Foundry पर उपलब्ध नहीं है, इसलिए इस पाठ में केवल इसके टोकनाइज़र का उपयोग किया गया है, जो बिना API कॉल के स्थानीय रूप से चलता है।

> **ध्यान दें:** GitHub Models को जुलाई 2026 के अंत में बंद कर दिया गया था, इसलिए इस पाठ में Microsoft Foundry Models का उपयोग किया गया है। AI मॉडल्स के साथ प्रोटोटाइप बनाने के लिए [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) का उपयोग करने के बारे में यहाँ अधिक जानकारी दी गई है। 


## Mistral Large 3
Mistral Large 3, वर्तमान में Mistral का प्रमुख मॉडल है और इसे एंटरप्राइज़ उपयोग के लिए डिज़ाइन किया गया है। Microsoft Foundry पर यह इस मॉडल ID के साथ उपलब्ध है `Mistral-Large-3`.

> **ध्यान दें:** इस पाठ के पुराने संस्करणों में Mistral Large 2 का उपयोग किया गया था (`Mistral-large-2407`). वह मॉडल और उसका उत्तराधिकारी `Mistral-large-2411` Microsoft Foundry से हटा दिए गए हैं, इसलिए अब नमूनों में Mistral Large 3 का उपयोग किया जाता है।

पहले के Mistral Large संस्करणों की तुलना में, यह मॉडल ये सुविधाएँ देता है
-  बड़ी कॉन्टेक्स्ट विंडो — 256k टोकन तक
-  Apache 2.0 लाइसेंस के तहत खुले वेट्स, जिसमें sparse Mixture-of-Experts का उपयोग किया गया है (MoE) आर्किटेक्चर
-  बहुभाषी कार्यों में उत्कृष्ट प्रदर्शन — समर्थित भाषाओं में अंग्रेज़ी, फ़्रेंच, जर्मन, स्पैनिश, इतालवी, पुर्तगाली, डच, रूसी, चीनी, जापानी, कोरियाई, अरबी और हिंदी शामिल हैं।

इन सुविधाओं के कारण, Mistral Large इन कार्यों में उत्कृष्ट है 
- *पुनर्प्राप्ति-संवर्धित जनरेशन (RAG)* — बड़ी कॉन्टेक्स्ट विंडो के कारण
- *फ़ंक्शन कॉलिंग* — इस मॉडल में नेटिव फ़ंक्शन कॉलिंग की सुविधा है, जिससे बाहरी टूल्स और APIs के साथ इंटीग्रेशन संभव होता है। ये कॉल समानांतर रूप से या क्रमवार, एक के बाद एक, किए जा सकते हैं। 
- *कोड जनरेशन* — यह मॉडल Python, Java, TypeScript और C++ कोड जनरेट करने में उत्कृष्ट है। 

### Mistral Large 3 का उपयोग करके RAG का उदाहरण 

इस उदाहरण में, हम एक टेक्स्ट दस्तावेज़ पर RAG पैटर्न चलाने के लिए Mistral Large 3 का उपयोग कर रहे हैं। सवाल कोरियाई भाषा में लिखा गया है और लेखक की कॉलेज से पहले की गतिविधियों के बारे में पूछता है। 

यह Cohere Embed v4 मॉडल का उपयोग करता है (`embed-v-4-0`) टेक्स्ट दस्तावेज़ और सवाल, दोनों के एम्बेडिंग बनाने के लिए। इस नमूने में, वेक्टर स्टोर के रूप में faiss Python पैकेज का उपयोग किया गया है। 

नमूने Microsoft Foundry Models को `openai` Python पैकेज (`pip install openai`) के माध्यम से Foundry रिसोर्स के OpenAI-संगत `/openai/v1/` एंडपॉइंट पर कॉल करते हैं। 

Mistral मॉडल को भेजे गए प्रॉम्प्ट में सवालों के साथ-साथ उनसे मिलते-जुलते पुनर्प्राप्त किए गए अंश भी शामिल होते हैं। फिर मॉडल स्वाभाविक भाषा में जवाब देता है। 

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Mistral Small, Mistral मॉडल परिवार का एक और मॉडल है, जो प्रीमियर/एंटरप्राइज़ श्रेणी में आता है। नाम से स्पष्ट है कि यह एक छोटा भाषा मॉडल (SLM)है। Mistral Small का उपयोग करने के ये फ़ायदे हैं: 
- Mistral Large और NeMo जैसे Mistral LLMs की तुलना में कम लागत — कीमत में 80% की कमी
- कम लेटेंसी — Mistral के LLMs की तुलना में तेज़ जवाब
- लचीला — संसाधनों की आवश्यकताओं पर कम पाबंदियों के साथ, इसे अलग-अलग परिवेशों में डिप्लॉय किया जा सकता है। 


Mistral Small इन कामों के लिए बेहतरीन है: 
- टेक्स्ट-आधारित कार्य, जैसे सारांश बनाना, भावनाओं का विश्लेषण और अनुवाद। 
- कम लागत के कारण, बार-बार अनुरोध किए जाने वाले एप्लिकेशन 
- कम लेटेंसी वाले कोड कार्य, जैसे कोड की समीक्षा और कोड सुझाव 

> **ध्यान दें:** मूल `Mistral-small` मॉडल को Microsoft Foundry से हटा दिया गया है। नमूनों में `mistral-small-2503` (Mistral Small 3.1)का उपयोग किया गया है। मॉडल समय के साथ हटाए जाते हैं, इसलिए [Foundry मॉडल हटाने का शेड्यूल](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) देखें और अगर यह मॉडल हटा दिया गया हो, तो अपने Foundry कैटलॉग में उपलब्ध नवीनतम Mistral Small का उपयोग करें।

## Mistral Small और Mistral Large की तुलना 

Mistral Small और Large की लेटेंसी में अंतर दिखाने के लिए, नीचे दिए गए सेल चलाएँ। 

आपको जवाब मिलने के समय में 3-5 सेकंड का अंतर दिखना चाहिए। एक ही प्रॉम्प्ट पर जवाबों की लंबाई और शैली पर भी ध्यान दें।  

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

Mistral NeMo, Apache 2.0 लाइसेंस के तहत जारी किया गया एक ओपन मॉडल है। 

इसे Mistral के पहले के ओपन-सोर्स LLM, Mistral 7B का उन्नत संस्करण माना जाता है। 

NeMo मॉडल की कुछ अन्य विशेषताएँ हैं: 

- *अधिक कुशल टोकनाइज़ेशन:* यह मॉडल आमतौर पर उपयोग किए जाने वाले tiktoken के बजाय Tekken टोकनाइज़र का उपयोग करता है। इससे कई भाषाओं और कोड में बेहतर प्रदर्शन मिलता है। 

- *फ़ाइन-ट्यूनिंग:* फ़ाइन-ट्यूनिंग के लिए बेस मॉडल उपलब्ध है। इससे उन उपयोग के मामलों में अधिक लचीलापन मिलता है जहाँ फ़ाइन-ट्यूनिंग की आवश्यकता हो सकती है। 

- *नेटिव फ़ंक्शन कॉलिंग* — Mistral Large की तरह, इस मॉडल को भी फ़ंक्शन कॉलिंग के लिए प्रशिक्षित किया गया है। इस कारण यह ऐसा करने वाले शुरुआती ओपन-सोर्स मॉडल्स में से एक है। 


### टोकनाइज़र्स की तुलना 

इस नमूने में, हम देखेंगे कि Mistral NeMo, Mistral Large की तुलना में टोकनाइज़ेशन कैसे करता है। 

दोनों नमूनों में एक ही प्रॉम्प्ट का उपयोग किया गया है। Mistral NeMo में Tekken टोकनाइज़र पेश किया गया, जिसे पहले के Mistral Large संस्करणों में उपयोग किए जाने वाले पुराने SentencePiece टोकनाइज़र की तुलना में कम टोकन चाहिए। Mistral Large 3 भी अब Tekken का उपयोग करता है, इसलिए दोनों नमूनों से टोकन की समान संख्या मिलनी चाहिए। 

> **ध्यान दें:** Mistral NeMo अब Microsoft Foundry मॉडल कैटलॉग में उपलब्ध नहीं है। नीचे दिए गए टोकनाइज़र नमूने स्थानीय रूप से इस `mistral-common` पैकेज के साथ चलते हैं। यह पैकेज Hugging Face से हर मॉडल की टोकनाइज़र फ़ाइल डाउनलोड करता है, इसलिए मॉडल डिप्लॉयमेंट या API कुंजी की ज़रूरत नहीं होती।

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

इस पाठ को पूरा करने के बाद, अपनी [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) देखें और Generative AI के बारे में अपना ज्ञान बढ़ाते रहें!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->