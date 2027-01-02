# Mistral मॉडेल्ससह निर्मिती 

## परिचय 

या धड्यात आपण पाहणार आहोत: 
- वेगवेगळी Mistral मॉडेल्स जाणून घेणे 
- प्रत्येक मॉडेलसाठीचे उपयोग आणि परिस्थिती समजून घेणे 
- प्रत्येक मॉडेलची वैशिष्ट्ये दाखवणारे कोड नमुने पाहणे. 

## Mistral मॉडेल्स 

या धड्यात आपण 3 वेगवेगळी Mistral मॉडेल्स पाहणार आहोत: 
**Mistral Large**, **Mistral Small** आणि **Mistral Nemo**. 

खालील होस्ट केलेल्या Mistral सरावांचा सहा महिन्यांच्या पुनरावलोकन कालावधीत वापर करता येण्यापूर्वी त्यांच्या जीवनचक्राची अद्ययावत माहिती आवश्यक आहे. येथे तपासल्याप्रमाणे, दिनांक **11 डिसेंबर 2026**, `Mistral-Large-3` रोजी पूर्वावलोकन स्थितीत आहे आणि निवृत्तीची कोणतीही प्रकाशित तारीख नाही, तर `mistral-small-2503` आधीच अवमूल्यित झाले आहे आणि निवृत्त होईल **15 फेब्रुवारी 2027**. तैनात करण्यापूर्वी [प्रदाता जीवनचक्र पुनरावलोकन](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) पहा.

सुसंगत Mistral पर्यायाची पडताळणी होईपर्यंत जनरेशन मॉडेलचे पर्याय बदलणार नाहीत. Small साठी सुचवलेला पर्याय `mistralai-mistral-small-4-119b-2603`, व्यवस्थापित संगणकीय संसाधने वापरतो. या [व्यवस्थापित संगणकीय संसाधनांच्या मार्गदर्शिकेत](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) त्याच `/openai/v1/` विनंतीचा आकार नमूद आहे, परंतु विनंत्यांमध्ये कॅटलॉग मॉडेल ID ऐवजी **तैनातीचे नाव**, वापरणे आवश्यक आहे. API चा हा समान आकार या विशिष्ट मॉडेलचे सॅम्पलिंग वर्तन किंवा समर्थन **11 जून 2027**.

पर्यंत असल्याचे सिद्ध करत नाही. होस्ट केलेला सराव सुरू करण्यासाठी, देखभालकर्त्याला मंजूर Mistral मॉडेल आवृत्ती आणि रनटाइम टेम्पलेट, व्यवस्थापित-संगणकीय प्रवेगक कोटा, अनुमानासाठीचे बजेट आणि त्या होस्टिंग मार्गाचे जीवनचक्र पुरावे आवश्यक आहेत. व्यवस्थापित संगणकीय संसाधनांसाठी वाटप केलेल्या प्रवेगकांनुसार शुल्क आकारले जाते आणि सध्याच्या होस्ट केलेल्या सेवेपेक्षा सामग्री-फिल्टरिंगची जबाबदारी वेगळी असते; जुने मॉडेल नाव चालावे म्हणूनच त्यांची तरतूद करू नका./तपासलेल्या वेळापत्रकानुसार हे देखील पूर्वावलोकन स्थितीत आहे, त्यामुळे हा दस्तऐवजीकृत सहा महिन्यांचा पर्याय नाही. स्थानिक NeMo `mistral-large-4-latest` Large टोकनायझरचे सराव वेगळे आहेत: होस्ट केलेली सेवा निवृत्त झाली म्हणजे डाउनलोड केलेल्या टोकनायझर फाइल्स निवृत्त होत नाहीत./Foundry Local च्या कॅटलॉगमध्ये

समाविष्ट आहे. 11 डिसेंबर 2026 रोजी, `mistral-nemo-12b-instruct`आम्ही त्याची CPU आवृत्ती डाउनलोड केली,
सुमारे `mistral-nemo-12b-instruct-generic-cpu:1` (7 GB
आणि Foundry Local CLI 0.14.0 व रनटाइम पॅकेज 2.4.1 वापरून तिची चाचणी केली. तिने)एका छोट्या प्रॉम्प्टला उत्तर दिले आणि एका वाक्यांशाचे स्पॅनिशमध्ये भाषांतर केले. मॉडेलला फंक्शन टूल
वापरण्याची परवानगी दिलेल्या विनंतीला सर्व्हर त्रुटी आली; त्यामुळे त्या आवृत्तीतील त्या रिलीझमध्ये स्थानिक टूल कॉलिंगवर विसंबून राहू नका. या छोट्या चाचण्यांमधून
Large आणि
Small यांची तुलना किंवा संपूर्ण पुनर्प्राप्ती सरावाची पडताळणी होत नाही. ही
स्थानिक सुसंगतता मॅट्रिक्स/क्षमता आणि जीवनचक्राच्या या मर्यादा वेगवेगळ्या दाखवते.
[टीप](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
GitHub Models जुलै 2026 च्या अखेरीस निवृत्त झाले, त्यामुळे या धड्यात Microsoft Foundry Models वापरले आहेत. AI मॉडेल्ससह प्रोटोटाइप तयार करण्यासाठी

> **Microsoft Foundry Models:** वापरण्याबद्दल अधिक तपशील येथे आहेत. [Mistral Large 3](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) Mistral Large 3 हे सध्या Mistral चे प्रमुख मॉडेल आहे आणि ते एंटरप्राइझ वापरासाठी तयार केले आहे. Microsoft Foundry वर ते या मॉडेल ID सह उपलब्ध आहे 


## टीप
या धड्याच्या आधीच्या आवृत्त्यांमध्ये Mistral Large 2 वापरले होते `Mistral-Large-3`.

> **. ते मॉडेल आणि त्याचा उत्तराधिकारी:** Microsoft Foundry मधून निवृत्त झाले आहेत, त्यामुळे नमुन्यांमध्ये आता Mistral Large 3 वापरले आहे. (`Mistral-large-2407`)आधीच्या Mistral Large आवृत्त्यांच्या तुलनेत, हे मॉडेल पुढील सुविधा देते `Mistral-large-2411` मोठी कॉन्टेक्स्ट विंडो — 256k टोकनपर्यंत

Apache 2.0 परवान्याअंतर्गत ओपन वेट्स आणि विरळ Mixture-of-Experts वापरणारी
-  MoE
-  आर्किटेक्चर (उत्कृष्ट बहुभाषिक कामगिरी — यात इंग्रजी, फ्रेंच, जर्मन, स्पॅनिश, इटालियन, पोर्तुगीज, डच, रशियन, चिनी, जपानी, कोरियन, अरबी आणि हिंदी भाषांचा समावेश आहे.) या वैशिष्ट्यांमुळे Mistral Large पुढील कामांसाठी उत्तम आहे
-  रिट्रीव्हल ऑगमेंटेड जनरेशन

RAG 
- *— मोठ्या कॉन्टेक्स्ट विंडोमुळे (फंक्शन कॉलिंग)* — या मॉडेलमध्ये अंगभूत फंक्शन कॉलिंग आहे, ज्यामुळे बाह्य साधने आणि API सह एकत्रीकरण करता येते. हे कॉल समांतरपणे किंवा क्रमाने एकामागोमाग करता येतात.
- *कोड निर्मिती* — हे मॉडेल Python, Java, TypeScript आणि C++ कोड निर्मितीत उत्कृष्ट आहे. 
- *Mistral Large 3 वापरून RAG चे उदाहरण* या उदाहरणात, मजकूर दस्तऐवजावर RAG पॅटर्न चालवण्यासाठी आम्ही Mistral Large 3 वापरत आहोत. प्रश्न कोरियन भाषेत लिहिला असून, महाविद्यालयात जाण्यापूर्वी लेखक काय करत होता, असे विचारतो. 

### हे वापरते 

Azure आवृत्ती 

दस्तऐवज आणि प्रश्न या दोन्हींचे एम्बेडिंग तयार करण्यासाठी. एक `text-embedding-3-small` (एम्बेडिंग `1`) म्हणजे मजकुराचा अर्थ दर्शवणाऱ्या संख्यांची यादी; FAISS समान उतारे शोधण्यासाठी या याद्या शोधते. यामुळे होस्ट केलेली Cohere **सेवा बदलली जाते; ती निवृत्त होईल** 1 जून 2027 `embed-v-4-0` आणि Mistral जनरेशन सरावात बदल करण्याची गरज नाही. **एम्बेडिंग मॉडेल त्याच Foundry संसाधनामध्ये तैनात करा आणि**, त्याचे तैनातीचे नाव म्हणून सेट करा. सर्व दस्तऐवज आणि क्वेरी व्हेक्टर पुन्हा तयार करण्यासाठी आणि इंडेक्स पुन्हा बनवण्यासाठी संपूर्ण रिट्रीव्हल सेल पुन्हा चालवा. दोन मॉडेल्समधून समान संख्येने मूल्ये मिळाली तरी त्यांचे व्हेक्टर एकमेकांच्या जागी वापरता येत नाहीत. एम्बेडिंगमधील हा बदल Mistral जनरेशनच्या जीवनचक्रातील अडथळा दूर करत नाही.

नमुने Microsoft Foundry Models ला `AZURE_INFERENCE_EMBEDDINGS_MODEL` Python पॅकेज **वापरून, Foundry संसाधनाच्या OpenAI-सुसंगत** एंडपॉइंटद्वारे कॉल करतात.

Mistral मॉडेलला पाठवलेल्या प्रॉम्प्टमध्ये प्रश्न आणि प्रश्नाशी मिळतेजुळते पुनर्प्राप्त केलेले भाग, दोन्ही असतात. त्यानंतर मॉडेल नैसर्गिक भाषेत उत्तर देते. `openai` Mistral Small (`pip install openai`) Mistral Small हे Mistral मॉडेल परिवारातील आणखी एक मॉडेल असून ते प्रीमियर `/openai/v1/` एंटरप्राइझ श्रेणीत आहे. नावाप्रमाणेच, हे एक Small Language Model 

SLM 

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

## आहे. Mistral Small वापरण्याचे फायदे असे आहेत: 
Mistral Large आणि NeMo सारख्या Mistral LLM च्या तुलनेत कमी खर्च — किंमतीत 80% घट/कमी लेटन्सी — Mistral च्या LLM च्या तुलनेत जलद प्रतिसाद (लवचिक — आवश्यक संसाधनांवरील कमी निर्बंधांसह वेगवेगळ्या वातावरणांत तैनात करता येते.)Mistral Small पुढील गोष्टींसाठी उत्तम आहे: 
- मजकूर-आधारित कामे, जसे की सारांश तयार करणे, भावना विश्लेषण आणि भाषांतर.
- कमी खर्चामुळे वारंवार विनंत्या येणारी अनुप्रयोगे
- पुनरावलोकन आणि कोड सूचना यांसारखी कमी लेटन्सीची कोड कामे 


जीवनचक्रातील अडथळा 
- चे अवमूल्यन 
- 9 ऑक्टोबर 2026 
- रोजी झाले आणि ते निवृत्त होईल 

> **15 फेब्रुवारी 2027:** `mistral-small-2503` या सरावासाठी नवीन तैनाती सुरू करू नका. Foundry मॉडेल निवृत्तीचे वेळापत्रक **तपासा** ; पर्यायी मॉडेलने या तुलनेचा Mistral उद्देश कायम ठेवला पाहिजे आणि त्याच्या API कराराची पडताळणी झालेली असली पाहिजे. **Mistral Small आणि Mistral Large यांची तुलना**. Mistral Small आणि Large मधील लेटन्सीतील फरक दाखवण्यासाठी खालील सेल चालवा. [प्रतिसाद वेळांमध्ये 3-5 सेकंदांचा फरक दिसेल. तसेच, तोच प्रॉम्प्ट वापरून प्रतिसादांची लांबी आणि शैलीही लक्षात घ्या.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)Mistral NeMo

## Mistral NeMo हे Apache 2.0 परवान्याअंतर्गत प्रकाशित केलेले ओपन मॉडेल आहे. 

हे Mistral च्या आधीच्या ओपन सोर्स LLM, Mistral 7B चे सुधारित रूप मानले जाते. 

NeMo मॉडेलची आणखी काही वैशिष्ट्ये अशी आहेत:  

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

## अधिक कार्यक्षम टोकनायझेशन

हे मॉडेल अधिक सामान्यपणे वापरल्या जाणाऱ्या tiktoken ऐवजी Tekken टोकनायझर वापरते. यामुळे अधिक भाषा आणि कोडमध्ये चांगली कामगिरी मिळते. 

फाइन-ट्यूनिंग 

मूळ मॉडेल फाइन-ट्यूनिंगसाठी उपलब्ध आहे. ज्या वापरप्रकारांसाठी फाइन-ट्यूनिंग आवश्यक असू शकते, त्यांच्यासाठी यामुळे अधिक लवचिकता मिळते. 

- *फंक्शन कॉलिंग:* Mistral ने NeMo ला फंक्शन कॉलिंगसाठी प्रशिक्षित केले आहे; याचा अर्थ मॉडेल तुमच्या कोडला एखादे टूल चालवण्यास सांगू शकते. तुमच्या रनटाइमनेही टूल कॉल्सना समर्थन देणे आवश्यक आहे. या पुनरावलोकनात Foundry Local ने NeMo च्या CPU आवृत्तीसाठीची फंक्शन-टूल विनंती नाकारली, त्यामुळे आधी तुमच्या सेटअपची चाचणी करा. 

- *टोकनायझरची तुलना:* या नमुन्यात, Mistral Large च्या तुलनेत Mistral NeMo टोकनायझेशन कसे हाताळते ते पाहू. 

- *दोन्ही नमुने समान प्रॉम्प्ट घेतात. Mistral NeMo मध्ये Tekken टोकनायझर आणले गेले, ज्याला आधीच्या Mistral Large आवृत्त्यांमध्ये वापरल्या जाणाऱ्या जुन्या SentencePiece टोकनायझरपेक्षा कमी टोकन लागतात. Mistral Large 3 आता Tekken वापरते, त्यामुळे दोन्ही नमुन्यांमधून समान संख्येने टोकन मिळायला हवे.:* टीप


### Mistral NeMo आता Microsoft Foundry मॉडेल कॅटलॉगमध्ये उपलब्ध नाही. खालील टोकनायझर नमुने स्थानिक पातळीवर 

पॅकेज 

वापरून चालतात. हे पॅकेज Hugging Face वरून प्रत्येक मॉडेलची टोकनायझर फाइल डाउनलोड करते, त्यामुळे मॉडेल तैनाती किंवा API कीची गरज नाही. 

> **शिकणे इथे थांबत नाही; पुढचा प्रवास सुरू ठेवा:** हा धडा पूर्ण केल्यानंतर, आमचा `mistral-common` जनरेटिव्ह AI शिक्षण संग्रह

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

## पहा आणि जनरेटिव्ह AI बद्दलचे तुमचे ज्ञान अधिक वाढवत राहा!

तुमचे शिक्षण सुरू ठेवण्यासाठी [जनरेटिव्ह AI शिक्षण संग्रह](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) हा धडा पूर्ण केल्यानंतर, आमचा पाहा!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->