# मिस्ट्राल मोडेलहरू सँग निर्माण 

## परिचय 

यस पाठमा समेटिनेछ: 
- विभिन्न मिस्ट्राल मोडेलहरूको अन्वेषण 
- प्रत्येक मोडेलका प्रयोग केसहरू र परिदृश्यहरूको बुझाइ 
- प्रत्येक मोडेलका अनौठा विशेषताहरू प्रदर्शन गर्ने कोड नमूनाहरूको अन्वेषण। 

## मिस्ट्राल मोडेलहरू 

यस पाठमा हामी ३ विभिन्न मिस्ट्राल मोडेलहरूको अन्वेषण गर्नेछौं: 
**मिस्ट्राल ठूलो**, **मिस्ट्राल सानो** र **मिस्ट्राल नेमो**। 

Mistral Large र Mistral Small [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) मा उपलब्ध छन् र तपाईंको Azure सदस्यतामा pay-as-you-go अनुसार बिल गरिन्छ। Mistral NeMo अब Foundry मा उपलब्ध छैन, त्यसैले यो पाठले केवल यसको टोकनाइजर मात्र प्रयोग गर्दछ, जुन स्थानीय रूपमा API कल बिना चल्छ।

> **सूचना:** GitHub मोडेलहरू जुलाई २०२६ को अन्त्यमा बन्द गरियो, त्यसैले यो पाठ Microsoft Foundry मोडेलहरू प्रयोग गर्दछ। AI मोडेलहरूसँग प्रोटोटाइप बनाउन [Microsoft Foundry मोडेलहरू](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) प्रयोग गर्ने बारे थप विवरण यहाँ छन्। 


## मिस्ट्राल ठूलो ३
Mistral Large 3 हाल Mistral बाट मुख्य मोडेल हो र यसलाई उद्यम प्रयोगको लागि डिजाइन गरिएको छ। Microsoft Foundry मा यो मोडेल ID `Mistral-Large-3` सहित उपलब्ध छ।

> **नोट:** यस पाठको पहिलेका संस्करणहरूले Mistral Large 2 (`Mistral-large-2407`) प्रयोग गर्थे। त्यो मोडेल र यसको उत्तराधिकारी `Mistral-large-2411` लाई Microsoft Foundry बाट अवकाश दिइएको छ, त्यसैले नमूनाहरू अहिले Mistral Large 3 प्रयोग गर्छन्।

पहिलेका Mistral Large संस्करणहरूको तुलनामा, मोडेलले प्रदान गर्दछ
-  ठूलो सन्दर्भ विन्डो - २५६k टोकन्ससम्म
-  अपाचे २.० लाइसेन्स अन्तर्गत खुला तौलहरू, स्पार्स मिक्सचर-अफ-एक्सपर्ट्स (MoE) आर्किटेक्चर प्रयोग गर्दै
-  बलियो बहुभाषिक प्रदर्शन - भाषाहरूमा समावेश छन्: अंग्रेजी, फ्रेन्च, जर्मन, स्पेनिश, इटालियन, पोर्चुगिज, डच, रुसी, चिनियाँ, जापानी, कोरियन, अरबी, र हिन्दी।

यी विशेषताहरूका साथ, मिस्ट्राल ठूलो मा उत्कृष्टता छ 
- *रेकभरी अग्मेन्टेड जेनेरेसन (RAG)* - ठूलो कन्टेक्स्ट विन्डोका कारण
- *फंक्शन कलिङ* - यस मोडेलमा नेटिभ फंक्शन कलिङ छ जसले बाह्य उपकरण र API हरूसँग एकीकरण अनुमति दिन्छ। यी कलहरू समानान्तर वा अनुक्रमिक रूपमा क्रमशः गर्न सकिन्छ। 
- *कोड जेनेरेसन* - यो मोडेल पाइथन, जाभा, टाइपस्क्रिप्ट र C++ जेनेरेशनमा उत्कृष्ट छ। 

### Mistral Large 3 प्रयोग गरेर RAG उदाहरण 

यस उदाहरणमा, हामी Mistral Large 3 प्रयोग गर्दैछौं एउटा पाठ दस्तावेजमा RAG ढाँचा चलाउन। प्रश्न कोरियन भाषामा लेखिएको छ र लेखकको कलेजअघि गरेका गतिविधिहरू बारे सोध्छ। 

यसले पाठ दस्तावेज र प्रश्नको लागि एम्बेडिङहरू सिर्जना गर्न Cohere Embed v4 मोडेल (`embed-v-4-0`) प्रयोग गर्छ। यस उदाहरणको लागि, यसले भेक्टर स्टोरको रूपमा faiss Python प्याकेज प्रयोग गर्छ। 

नमूनाहरूले Microsoft Foundry मोडेलहरूलाई `openai` Python प्याकेज (`pip install openai`) मार्फत Foundry स्रोतको OpenAI-समर्थित `/openai/v1/` अन्त बिन्दुसँग कल गर्छ। 

मिस्ट्राल मोडेलमा पठाइएको प्राँप्तमा प्रश्न र प्रश्नसँग समान chunks दुवै समावेश हुन्छन्। मोडेलले त्यसपछि प्राकृतिक भाषा प्रतिक्रिया प्रदान गर्दछ। 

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

## मिस्ट्राल सानो 
मिस्ट्राल सानो मिस्ट्राल परिवारको अर्को मोडेल हो जुन प्रिमियर/उद्यम वर्ग अन्तर्गत छ। नामले जनाउँछ, यो एउटा सानो भाषा मोडेल (SLM) हो। मिस्ट्राल सानो प्रयोग गर्ने फाइदाहरू हुन्: 
- मिस्ट्राल LLMs जस्तै मिस्ट्राल ठूलो र नेमो भन्दा लागत बचत - ८०% मूल्य कटौती
- कम विलम्बता - मिस्ट्रालका LLMs भन्दा छिटो प्रतिक्रिया
- लचिलो - कम आवश्यक स्रोतहरूका साथ विभिन्न वातावरणमा तैनाथ गर्न सकिन्छ। 


मिस्ट्राल सानो उपयुक्त छ: 
- पाठ आधारित कार्यहरू जस्तै सारांश, भावना विश्लेषण र अनुवाद। 
- बारम्बार अनुरोध गरिने अनुप्रयोगहरू जहाँ लागत प्रभावशीलता आवश्यक छ 
- कम विलम्बता कोड कार्यहरू जस्तै समीक्षा र कोड सुझावहरू 

> **ध्यान दिनुहोस्:** मौलिक `Mistral-small` मोडेल माइक्रोसफ्ट फाउन्ड्रीबाट अवकाश प्राप्त भइसकेको छ। नमूनाहरूले `mistral-small-2503` (मिस्ट्रल सानो ३.१) प्रयोग गर्छन्। मोडेलहरू समयसँगै अवकाश प्राप्त हुन्छन्, त्यसैले [फाउन्ड्री मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) जाँच गर्नुहोस् र यदि यसलाई अवकाश दिइएको छ भने आफ्नो फाउन्ड्री क्याटलगमा उपलब्ध नयाँतम मिस्ट्रल सानो प्रयोग गर्नुहोस्।

## मिस्ट्राल सानो र मिस्ट्राल ठूलो तुलना 

मिस्ट्राल सानो र ठूलो बीच विलम्बता भिन्नता देखाउन, तलका सेलहरू चलाउनुहोस्। 

तपाईंले प्रतिक्रियाको समय ३-५ सेकेण्ड फरक देख्नुहुनेछ। त्यस्तै, सोही प्राँप्तमा प्रतिक्रिया लामो र शैलीमा पनि भिन्नता हुनेछ।  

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

## मिस्ट्राल नेमो

Mistral NeMo एक खुला मोडेल हो जुन Apache 2.0 लाइसेन्स अन्तर्गत रिलिज गरिएको छ। 

यो मिस्ट्रालको पुरानो खुला स्रोत LLM, मिस्ट्राल 7B, को एक अपग्रेडको रूपमा हेरिन्छ। 

नेमो मोडेलका केही अन्य विशेषताहरू यस्ता छन्: 

- *अधिक प्रभावकारी टोकनाइजेसन:* यो मोडेलले सामान्यतया प्रयोग हुने tiktoken भन्दा Tekken टोकनाइजर प्रयोग गर्दछ। यसले बढी भाषाहरू र कोडमा राम्रो प्रदर्शन दिन्छ। 

- *फिनेट्युनिङ:* आधार मोडेल फिनेट्युनिङका लागि उपलब्ध छ। यसले आवश्यक परेका प्रयोग केसहरूमा बढी लचिलोपन दिन्छ। 

- *नेटिभ फंक्शन कलिङ* - मिस्ट्राल ठूलो जस्तै, यो मोडेल फंक्शन कलिङमा प्रशिक्षित छ। यसले यसलाई पहिलो खुला स्रोत मोडेलहरू मध्ये एकको रूपमा विशिष्ट बनाउँछ। 


### टोकनाइजर्सको तुलना 

यस नमूनामा, हामी मिस्ट्राल नेमोले टोकनाइजेसन कसरी गर्छ भनी मिस्ट्राल ठूूलोसँग तुलना गर्नेछौं। 

दुवै नमूनाले एउटै प्रॉम्प्ट लिन्छन्। Mistral NeMo ले Tekken tokenizer परिचय गराएको छ, जसलाई पुरानो SentencePiece tokenizer भन्दा कम टोकनहरू आवश्यक पर्छ जुन पहिलेका Mistral Large भर्सनहरूले प्रयोग गर्थे। Mistral Large 3 अब Tekken प्रयोग गर्छ, त्यसैले तपाईँले दुवै नमूनाहरूले उस्तै सङ्ख्यामा टोकनहरू फर्काएको देख्नुपर्छ। 

> **नोट:** Mistral NeMo अब Microsoft Foundry मोडल कयाटलगमा उपलब्ध छैन। तलका टोकनाइजर नमुनाहरू स्थानीय रूपमा `mistral-common` प्याकेजसँग सञ्चालन हुन्छन्, जसले हरेक मोडलको टोकनाइजर फाइल Hugging Face बाट डाउनलोड गर्छ, त्यसैले तिनीहरूलाई मोडल डिप्लोयमेन्ट वा API कुञ्जी आवश्यक पर्दैन।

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

## सिक्ने क्रम यहीँ बन्द हुँदैन, यात्रा जारी राख्नुहोस्

यस पाठ पूरा गरेपछि, हाम्रो [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हेर्नुहोस् र आफ्नो जनरेटिभ AI ज्ञानलाई अझ उचाइमा पुर्‍याउनुहोस्!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->