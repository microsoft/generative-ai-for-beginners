# మిస్ట్రాల్ నమూనాలు తో నిర్మాణం

## పరిచయం

ఈ పాఠం కవర్ చేస్తుంది:
- వివిధ మిస్ట్రాల్ నమూనాలను అన్వేషించడం
- ప్రతి నమూనా కోసం వినియోగ సందర్భాలు మరియు పరిస్థితులను అవగాహన చేసుకోవడం
- ప్రతి నమూనా యొక్క ప్రత్యేక లక్షణాలను చూపించే కోడ్ నమూనాలను అన్వేషించడం.

## మిస్ట్రాల్ నమూనాలు

ఈ పాఠంలో, మేము మూడు వేర్వేర్వు మిస్ట్రాల్ నమూనాలను అన్వేషిస్తాము:
**మిస్ట్రాల్ లార్జ్**, **మిస్ట్రాల్ స్మాల్** మరియు **మిస్ట్రాల్ నేమో**.

Mistral Large మరియు Mistral Small [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)లో అందుబాటులో ఉన్నాయి మరియు అవి మీ Azure సబ్‌స్క్రిప్షన్‌కు pay-as-you-go విధానంలో బిల్లు చేస్తారు. Mistral NeMo ఇప్పుడు Foundryలో అందుబాటులో లేదు, కాబట్టి ఈ పాఠం దాని టోకనైజర్‌ను మాత్రమే వాడుతుంది, ఇది API కాల్ లేకుండా స్థానికంగా నడుస్తుంది.

> **గమనిక:** జూలై 2026 చివరలో GitHub మోడల్స్ అప్రచలితం చేయబడ్డాయి, కాబట్టి ఈ పాఠం Microsoft Foundry మోడల్స్‌ను ఉపయోగిస్తుంది. AI మోడల్స్‌తో ప్రోటోటైప్ చేయడానికి [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ను ఉపయోగించే మరిన్ని వివరాలు ఇక్కడ ఉన్నాయి. 


## మిస్ట్రల్ లార్జ్ 3
Mistral Large 3 ప్రస్తుతానికి Mistral నుండి ప్రధాన మోడల్ మరియు ఇది సంస్థా ఉపయోగానికి రూపొందించబడింది. Microsoft Foundryలో ఇది మోడల్ ID `Mistral-Large-3`తో అందుబాటులో ఉంటుంది.

> **గమనిక:** ఈ పాఠం ముందు సంచికల్లో Mistral Large 2 (`Mistral-large-2407`) ఉపయోగించబడింది. ఆ మోడల్ మరియు దాని అనంతరం రాబోయే `Mistral-large-2411` ను Microsoft Foundry నుండి తప్పించారు, కాబట్టి ఇప్పుడు ఉదాహరణలు Mistral Large 3 ఉపయోగిస్తాయి.

మొదటి మిస్ట్రాల్ లార్జ్ వెర్షన్లతో పోలిస్తే, మోడల్ అందిస్తుంది
-  పెద్ద పరిధి విండో - గరిష్ఠంగా 256k టోకెన్లు
-  అపాచే 2.0 లైసెన్స్ కింద ఓపెన్ వెయిట్‌లు, స్పార్స్ మిశ్రమ నిపుణుల (MoE) వాస్తవికరణను ఉపయోగించి
-  బలమైన బహుభాషా పనితనం - భాషలు ఉంటాయి: ఆంగ్లం, ఫ్రెంచ్, జర్మన్, స్పానిష్, ఇటాలియన్, పోర్చుగీస్, డచ్, రష్యన్, చైనీస్, జపనీస్, కొరియన్, అరబిక్, మరియు హిందీ.

ఈ లక్షణాలతో, మిస్ట్రాల్ లార్జ్ క్రింది విషయాలలో మెరుగ్గా పనిచేస్తుంది:
- *రిట్రీవల్ ఆగ్మెంటెడ్ జనరేషన్ (RAG)* - పెద్ద కాంటెక్స్ట్ విండో కారణంగా
- *ఫంక్షన్ కాలింగ్* - ఈ నమూనాకు స్వదేశీ ఫంక్షన్ కాలింగ్ ఉంది, ఇది బాహ్య సాధనాలు మరియు API లతో ఇంటిగ్రేషన్‌ను అనుమతిస్తుంది. ఈ కాల్స్ సమాంతరంగా లేదా క్రమం తప్పకుండా నిర్వహించవచ్చు.
- *కోడ్ జనరేషన్* - ఈ నమూనా Python, Java, TypeScript మరియు C++ జనరేషన్‌లో మెరుగ్గా పనిచేస్తుంది.

### మిస్ట్రల్ లార్జ్ 3 ఉపయోగించి RAG ఉదాహరణ 

ఈ ఉదాహరణలో, మేము ఒక పాఠ్య డాక్యుమెంట్ మీద RAG ప్యాటర్న్ నడపడానికి Mistral Large 3 ఉపయోగిస్తున్నాము. ప్రశ్న కొరియన్ భాషలో వ్రాయబడింది మరియు రచయిత కళాశాలకు మొదటి చేసిన కార్యకలాపాల గురించి అడుగుతుంది. 

ఇది Cohere Embed v4 మోడల్ (`embed-v-4-0`) ను ఉపయోగించి వచన డాక్యుమెంట్ మరియు ప్రశ్న యొక్క embeddings తయారు చేస్తుంది. ఈ నమూనా కోసం, ఇది వెక్టర్ స్టోర్‌గా faiss Python ప్యాకేజీని ఉపయోగిస్తుంది. 

శాంపిళ్లు మైక్రోసాఫ్ట్ ఫౌన్డ్రీ మోడల్స్‌ను `openai` పైథాన్ ప్యాకేజ్ (`pip install openai`) ద్వారా ఫౌన్డ్రీ వనరులోని OpenAI- అనుకూలమైన `/openai/v1/` ఎండ్‌పాయింట్ ద్వారా పిలుస్తాయి. 

మిస్ట్రాల్ నమూనాకు పంపబడిన ప్రాంప్ట్ లో ప్రశ్నలు మరియు ప్రశ్నకు సాదృశ్యమైన రిట్రీవ్ చేసిన చంక్‌లు ఉన్నాయి. నమూనా సహజ భాషా సమాధానం అందిస్తుంది.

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

## మిస్ట్రాల్ స్మాల్
మిస్ట్రాల్ స్మాల్ మిస్ట్రాల్ కుటుంబంలోని మరో నమూనా, ప్రీమియర్/ఎంటర్ప్రైజ్ వర్గంలో ఉంది. పేరుసారంగా, ఇది ఒక చిన్న భాషా నమూనా (SLM). మిస్ట్రాల్ స్మాల్ ఉపయోగించే లాభాలు ఉన్నాయి:
- మిస్ట్రాల్ LLM లాంటివి (మిస్ట్రాల్ లార్జ్, NeMo) కంటే ఖర్చు ఆదా - 80% ధర తగ్గింపు
- తక్కువ లేటెన్సీ - మిస్ట్రాల్ యొక్క LLMలతో పోల్చితే వేగవంతమైన ప్రతిస్పందన
- అనుకూలం - తక్కువ వనరుల అవసరాలతో విభిన్న వాతావరణాల్లో అమలు చేయవచ్చు.


మిస్ట్రాల్ స్మాల్ ఈ పనులకెక్కినది:
- సారాంశం, భావ విశ్లేషణ మరియు అనువాదం వంటి టెక్స్ట్ ఆధారిత పనులు
- తరచుగా అభ్యర్థనలు వస్తున్న అనువర్తనాలు దీని ఖర్చు సమర్థత కారణంగా
- సమీక్ష మరియు కోడ్ సూచనల వంటి తక్కువ లేటెన్సీ కోడ్ పనులు

> **గమనిక:** మైక్రోసాఫ్ట్ ఫౌండ్రి నుండి ఒరిజినల్ `Mistral-small` మోడల్ విరమించబడింది. ఉదాహరణలు `mistral-small-2503` (మిస్ట్రల్ స్మాల 3.1) ఉపయోగిస్తాయి. మోడల్స్ కాలక్రమంలో విరమింపజేయబడతాయి, కాబట్టి [Foundry మోడల్ విరమింపు షెడ్యూల్](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ను చూడండి మరియు మీ ఫౌండ్రి క్యాటలాగ్‌లో ఈ మోడల్ విరమించబడ్డట్లయితే తాజా మిస్ట్రల్ స్మాల‌ను ఉపయోగించండి.

## మిస్ట్రాల్ స్మాల్ మరియు మిస్ట్రాల్ లార్జ్ ను పోల్చడం

మిస్ట్రాల్ స్మాల్ మరియు లార్జ్ మధ్య లేటెన్సీ తేడాలను చూపించడానికి క్రింది సెల్స్ నడపండి.

మీరు 3-5 సెకన్ల మధ్య ప్రతిస్పందన సమయాలలో తేడా చూడగలరు. అలాగే అదే ప్రాంప్ట్ పై ప్రతిస్పందన పొడవులు మరియు శైలిని గమనించండి.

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

## మిస్ట్రాల్ נేమో

మిస్ట్రాల్ నేమో అనేది అపాచే 2.0 లైసెన్స్ క్రింద విడుదలైన ఓపెన్ మోడల్. 

ఇది మిస్ట్రాల్ నుండి పూర్వం ఉన్న ఓపెన్ సోర్సు LLM మిస్ట్రాల్ 7B కి అప్‌గ్రేడ్ గా వీక్షించబడుతుంది.

నేమో నమూనా యొక్క కొన్ని ఇతర లక్షణాలు:

- *మరుగైన టోకనైజేషన్:* ఈ నమూనా ఎక్కువగా ఉపయోగించే tiktoken పై టెక్కెన్ టోకనైజర్ ఉపయోగిస్తుంది. ఇది మరిన్ని భాషలు మరియు కోడ్ పై మెరుగైన ప్రదర్శన అందిస్తుంది.

- *ఫైన్ట్యూనింగ్:* బేస్ నమూనా ఫైన్ట్యూనింగ్ కోసం అందుబాటులో ఉంది. అవసరమైన సందర్భాలలో ఫైన్ట్యూనింగ్ కు ఇది ఎక్కువ అనుకూలత ఇస్తుంది.

- *స్థానిక ఫంక్షన్ కాలింగ్* - మిస్ట్రాల్ లార్జ్ లాగే, ఈ నమూనా ఫంక్షన్ కాలింగ్ పై శిక్షణ పొందింది. ఇది ఓపెన్ సోర్సు నమూనాలలో మొదటిదిగా ఉండటంలో ప్రత్యేకమైనది.


### టోకనైజర్లను పోల్చడం

ఈ ఉదాహరణలో, మేము మిస్ట్రాల్ నేమో టోకనైజేషన్ ను మిస్ట్రాల్ లార్జ్ తో పోల్చి చూస్తాము.

రెండు నమూనాలు ఇంతకుముందు ఇచ్చిన ఇన్‌పుట్‌ను తీసుకుంటాయి. Mistral NeMo Tekken టోకనైజర్‌ను పరిచయం చేసింది, ఇది పాత SentencePiece టోకనైజర్ కంటే తక్కువ టోకెన్లను అవసరం పడుతుంది, ఇది ముందరి Mistral Large వెర్షన్లు ఉపయోగించాయి. Mistral Large 3 ఇప్పుడు Tekken ను కూడా ఉపయోగిస్తుంది, అందుచేత మీరు రెండు నమూనాలు కూడా ఒకే సంఖ్యలో టోకెన్లు వాపసు ఇస్తున్నాయని చూడవచ్చు. 

> **గమనిక:** మిస్ట్రాల్ నీమో మైక్రోసాఫ్ట్ ఫౌండ్రి మోడల్ క్యాటలాగులో ఇక అందుబాటులో ఉండదు. కింది టోకనైజర్ నమూనాలు `mistral-common` ప్యాకేజీతో స్థానికంగా నడుస్తాయి, ఇది ప్రతి మోడల్ యొక్క టోకనైజర్ ఫైల్ ను హగ్గింగ్ ఫేస్ నుండి డౌన్లోడ్ చేస్తుంది, కాబట్టి వారికి మోడల్ డిప్లాయ్‌మెంట్ లేదా API కీ అవసరం లేదు.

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

## నేర్చుకునే ప్రక్రియ ఇక్కడ ముగియదు, ప్రయాణం కొనసాగించండి

ఈ పాఠం పూర్తి చేసిన తర్వాత, మా [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ను పరిశీలించి మీ జెనరేటివ్ AI జ్ఞానాన్ని మెరుగుపరచండి!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->