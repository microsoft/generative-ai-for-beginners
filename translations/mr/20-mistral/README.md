# मिस्ट्रल मॉडेलसह बांधकाम 

## परिचय 

हा धडा खालील गोष्टी कव्हर करेल: 
- विविध मिस्ट्रल मॉडेल्सचा शोध 
- प्रत्येक मॉडेलसाठी वापर-केस आणि परिस्थिती समजून घेणे 
- प्रत्येक मॉडेलच्या विशेष वैशिष्ट्यांचे कोड नमुने पाहणे. 

## मिस्ट्रल मॉडेल्स 

या धड्यात आपण 3 वेगवेगळ्या मिस्ट्रल मॉडेल्सचा शोध घेणार आहोत: 
**मिस्ट्रल लार्ज**, **मिस्ट्रल स्मॉल** आणि **मिस्ट्रल नेमो**. 

Mistral Large आणि Mistral Small [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) वर उपलब्ध आहेत आणि ते तुमच्या Azure सदस्यत्वावर pay-as-you-go मोडमध्ये बिल केले जातात. Foundry वर Mistral NeMo आता उपलब्ध नाही, त्यामुळे हा धडा फक्त त्याच्या tokenizer वापरतो, जो API कॉलशिवाय स्थानिकरित्या चालतो.

> **टीप:** GitHub Models जुलै 2026 च्या अखेरीस निवृत्त करण्यात आले, म्हणून हा धडा Microsoft Foundry Models वापरतो. AI मॉडेलसह प्रोटोटाइप बनवण्यासाठी [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) वापरण्याबाबत अधिक तपशील येथे आहेत. 


## मिस्ट्राल लार्ज 3
Mistral Large 3 सध्या Mistral कडून प्रमुख मॉडेल आहे आणि ते एंटरप्राइझ वापरासाठी डिझाइन केले आहे. Microsoft Foundry वर ते मॉडेल आयडी `Mistral-Large-3` सह उपलब्ध आहे.

> **टीप:** या धड्याच्या आधीच्या आवृत्त्यांनी Mistral Large 2 (`Mistral-large-2407`) वापरला होता. तो मॉडेल आणि त्याचा उतराधिकारी `Mistral-large-2411` Microsoft Foundry कडून निवृत्त करण्यात आले आहेत, त्यामुळे आता नमुने Mistral Large 3 वापरतात.

पूर्वीच्या मिस्ट्रल लार्ज आवृत्त्यांच्या तुलनेत, हा मॉडेल देते
-  मोठ्या संदर्भ विंडो - 256k टोकनपर्यंत
-  Apache 2.0 परवान्याअंतर्गत खुले वजन, विरळ मिश्रित-तज्ञ (MoE) स्थापत्य वापरून
-  मजबूत बहुभाषिक कार्यक्षमता - भाषांमध्ये समाविष्ट आहेत: इंग्रजी, फ्रेंच, जर्मन, स्पॅनिश, इटालियन, पोर्तुगीज, डच, रशियन, चिनी, जपानी, कोरियन, अरबी, आणि हिंदी.

या वैशिष्ट्यांमुळे, मिस्ट्रल लार्ज मध्ये उत्कृष्ट कार्यक्षमता आहे 
- *रिट्रीव्हल ऑगमेंटेड जनरेशन (RAG)* - मोठ्या संदर्भ विंडोमुळे
- *फंक्शन कॉलिंग* - या मॉडेलमध्ये नैसर्गिक फंक्शन कॉलिंग आहे जे बाह्य साधने आणि API सह एकत्रीकरणाची परवानगी देते. हे कॉल्स समांतर किंवा अनुक्रमे एका नंतर एक करता येतात. 
- *कोड जनरेशन* - या मॉडेलमध्ये Python, Java, TypeScript आणि C++ जनरेशनमध्ये उत्कृष्ट आहे. 

### मिस्ट्रल लार्ज 3 वापरून RAG उदाहरण 

या उदाहरणात, आम्ही Mistral Large 3 वापरत आहोत एका मजकूर दस्तऐवजावर RAG पॅटर्न चालवण्यासाठी. प्रश्न कोरियन भाषेत लिहिला आहे आणि लेखकाने कॉलेजमध्ये प्रवेश घेण्यापूर्वी केलेल्या क्रियाकलापांबाबत विचारतो आहे. 

तो टेक्स्ट दस्तऐवज तसेच प्रश्न यांचे एम्बेडिंग तयार करण्यासाठी Cohere Embed v4 मॉडेल (`embed-v-4-0`) वापरतो. या नमुन्यासाठी, तो वेक्टर स्टोर म्हणून faiss Python पॅकेज वापरतो. 

नमुने Microsoft Foundry मॉडेल्सना `openai` Python पॅकेज (`pip install openai`) वापरून Foundry संसाधनाच्या OpenAI-सुसंगत `/openai/v1/` एंडपॉइंटद्वारे कॉल करतात. 

मिस्ट्रल मॉडेलकडे पाठवलेला प्रॉम्प्टमध्ये प्रश्न आणि प्रश्नाशी मिळत-जुळत असलेल्या रिट्रीव्ह करून आलेल्या तुकड्यांचा समावेश आहे. मॉडेल नंतर नैसर्गिक भाषा प्रतिसाद प्रदान करते. 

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

## मिस्ट्रल स्मॉल 
मिस्ट्रल स्मॉल हे मिस्ट्रल कुटुंबातील आणखी एक मॉडेल आहे जे प्रीमियर/एंटरप्राइझ वर्गातील आहे. नावाप्रमाणे, हे एक स्मॉल भाषा मॉडेल (SLM) आहे. मिस्ट्रल स्मॉल वापरण्याचे फायदे आहेत: 
- मिस्ट्रल LLMs सारख्या मिस्ट्रल लार्ज आणि नेमोच्या तुलनेत खर्च बचत - 80% किंमत कपात
- कमी विलंब - मिस्ट्रलच्या LLMs च्या तुलनेत जलद प्रतिसाद
- लवचिक - वेगळ्या वातावरणांमध्ये कमी संसाधनांच्या मर्यादांमध्येही लागू शकतो. 


मिस्ट्रल स्मॉल उत्तम आहे: 
- मजकूर आधारित कामांसाठी जसे की सारांश, भावना विश्लेषण आणि भाषांतर. 
- जिथे वारंवार विनंत्या केल्या जातात अशा अनुप्रयोगांसाठी खर्च कार्यक्षमतेमुळे 
- कमी विलंब असलेल्या कोड कामांसाठी जसे पुनरावलोकन आणि कोड सूचना 

> **टीप:** मूळ `Mistral-small` मॉडेल मायक्रोसॉफ्ट फाउंड्रीमधून निवृत्त झाले आहे. नमुने `mistral-small-2503` (मिस्ट्रल स्मॉल 3.1) वापरतात. मॉडेल्स कालांतराने निवृत्त होतात, त्यामुळे [फाउंड्री मॉडेल निवृत्ती वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) तपासा आणि जर हा मॉडेल निवृत्त झाला असेल तर तुमच्या फाउंड्री कॅटलॉगमधील सर्वात नवीन मिस्ट्रल स्मॉल वापरा.

## मिस्ट्रल स्मॉल आणि मिस्ट्रल लार्ज यांची तुलना 

मिस्ट्रल स्मॉल आणि लार्ज यांच्यातील विलंबातील फरक दाखवण्यासाठी खालील सेल्स चालवा. 

आपण 3-5 सेकंदांमध्ये प्रतिसाद वेळांतील फरक पाहू शकता. त्याच प्रॉम्प्टवर प्रतिसादांची लांबी आणि शैली याकाही लक्षात ठेवा.  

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

## मिस्ट्रल नेमो

Mistral NeMo हे Apache 2.0 परवाना अंतर्गत जारी केलेले एक खुल्या मॉडेल आहे. 

हा पूर्वीच्या open source LLM, मिस्ट्रल 7B चा अपग्रेड मानला जातो. 

नेमो मॉडेलची काही इतर वैशिष्ट्ये आहेत: 

- *अधिक कार्यक्षम टोकनायझेशन:* हा मॉडेल tiktoken पेक्षा Tekken टोकनायझर वापरतो. यामुळे अधिक भाषा आणि कोडवर सुधारित कार्यक्षमतेस मदत होते. 

- *फाइनट्यूनिंग:* बेस मॉडेल फाइनट्यूनिंगसाठी उपलब्ध आहे. हे वापराचे लवचिकपण वाढवते जेथे फाइनट्यूनिंगची गरज असू शकते. 

- *नेटिव्ह फंक्शन कॉलिंग* - मिस्ट्रल लार्ज प्रमाणे, या मॉडेलमध्ये फंक्शन कॉलिंगचे प्रशिक्षण झाले आहे. हे त्याला पहिले ओपन सोर्स मॉडेल्सपैकी एक बनवते जे असे करते. 


### टोकनायझर्सची तुलना 

या नमुन्यात, आपण मिस्ट्रल नेमो टोकनायझेशन कसे हाताळतो हे मिस्ट्रल लार्जच्या तुलनेत पाहणार आहोत. 

दोन्ही नमुने एकसारखा प्रॉम्प्ट घेतात. Mistral NeMo ने Tekken टोकनायझर सादर केला, ज्याला जुन्या SentencePiece टोकनायझरच्या तुलनेत कमी टोकनची गरज आहे, जो आधीच्या Mistral Large आवृत्त्यांमध्ये वापरला जात असे. Mistral Large 3 आता Tekken वापरतो, त्यामुळे तुम्हाला दोन्ही नमुने तंतोतंत तितक्या टोकनसह परत येताना दिसतील. 

> **टीप:** Mistral NeMo आता Microsoft Foundry मॉडेल कॅटलॉगमध्ये उपलब्ध नाही. खालील टोकनायझर नमुने स्थानिक पद्धतीने `mistral-common` पॅकेजसह चालवले जातात, जे प्रत्येक मॉडेलचा टोकनायझर फाइल Hugging Face वरून डाउनलोड करतात, त्यामुळे त्यांना मॉडेल तैनाती किंवा API कीची आवश्यकता नाही.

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

## शिकणे येथे थांबत नाही, प्रवास सुरू ठेवा

हा धडा पूर्ण केल्यावर, आमचा [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) पहा आणि तुमचे Generative AI ज्ञान अजून वाढवा!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->