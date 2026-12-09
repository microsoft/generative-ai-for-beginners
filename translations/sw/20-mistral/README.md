# Kujenga kwa kutumia Modeli za Mistral 

## Utangulizi 

Somo hili litashughulikia: 
- Kuchunguza Modeli mbalimbali za Mistral 
- Kuelewa matumizi na hali za matumizi kwa kila modeli 
- Kuchunguza sampuli za msimbo zinazoonyesha vipengele vya kipekee vya kila modeli. 

## Modeli za Mistral 

Katika somo hili, tutachunguza modeli 3 tofauti za Mistral: 
**Mistral Large**, **Mistral Small** na **Mistral Nemo**. 

Mistral Large na Mistral Small zinapatikana kwenye [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) na hutozwa kwa matumizi kulingana na matumizi kwenye usajili wako wa Azure. Mistral NeMo haitolewi tena kwenye Foundry, kwa hiyo somo hili linatumia tu tokeniza yake, inayoendeshwa ndani ya kifaa bila kupiga simu ya API.

> **Kumbuka:** GitHub Models ilisitishwa mwishoni mwa Julai 2026, kwa hiyo somo hili linatumia Microsoft Foundry Models. Haya hapa maelezo zaidi kuhusu kutumia [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kutengeneza mifano ya majaribio kwa kutumia modeli za AI. 


## Mistral Large 3
Mistral Large 3 ndiyo modeli kuu ya Mistral kwa sasa na imeundwa kwa matumizi ya biashara. Kwenye Microsoft Foundry inapatikana kwa kitambulisho cha modeli `Mistral-Large-3`.

> **Kumbuka:** Matoleo ya awali ya somo hili yalitumia Mistral Large 2 (`Mistral-large-2407`). Modeli hiyo na mrithi wake `Mistral-large-2411` zimeondolewa kwenye Microsoft Foundry, kwa hiyo sampuli sasa zinatumia Mistral Large 3.

Ikilinganishwa na matoleo ya awali ya Mistral Large, modeli hii inatoa
-  Dirisha kubwa zaidi la muktadha - hadi tokeni 256k
-  Uzani ulio wazi chini ya Leseni ya Apache 2.0, unaotumia usanifu wa Sparse Mixture-of-Experts (MoE)
-  Utendaji imara katika lugha nyingi - lugha zake ni pamoja na: Kiingereza, Kifaransa, Kijerumani, Kihispania, Kiitaliano, Kireno, Kiholanzi, Kirusi, Kichina, Kijapani, Kikorea, Kiarabu na Kihindi.

Kwa vipengele hivi, Mistral Large hufanya vizuri katika 
- *Uzalishaji Ulioimarishwa kwa Urejeshaji (RAG)* - kutokana na dirisha kubwa zaidi la muktadha
- *Kuita Vitendaji* - modeli hii ina uwezo asilia wa kuita vitendaji unaowezesha muunganisho na zana na API za nje. Miito hii inaweza kufanywa sambamba au mmoja baada ya mwingine kwa mfuatano. 
- *Uzalishaji wa Msimbo* - modeli hii hufanya vizuri katika uzalishaji wa msimbo wa Python, Java, TypeScript na C++. 

### Mfano wa RAG unaotumia Mistral Large 3 

Katika mfano huu, tunatumia Mistral Large 3 kutekeleza muundo wa RAG kwenye hati ya maandishi. Swali limeandikwa kwa Kikorea na linauliza kuhusu shughuli za mwandishi kabla ya chuo kikuu. 

Inatumia modeli ya Cohere Embed v4 (`embed-v-4-0`) kuunda vekta za upachikaji za hati ya maandishi pamoja na swali. Kwa sampuli hii, inatumia kifurushi cha Python cha faiss kama hifadhi ya vekta. 

Sampuli zinaita Microsoft Foundry Models kwa kutumia kifurushi cha Python cha `openai` (`pip install openai`) kupitia kituo cha mwisho cha `/openai/v1/` kinachooana na OpenAI cha rasilimali ya Foundry. 

Kidokezo kinachotumwa kwa modeli ya Mistral kinajumuisha maswali pamoja na vipande vilivyorejeshwa vinavyofanana na swali. Kisha Modeli hutoa jibu la lugha ya kawaida. 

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
Mistral Small ni modeli nyingine katika familia ya modeli za Mistral zilizo katika kundi la kwanza/biashara. Kama jina lake linavyodokeza, modeli hii ni Modeli Ndogo ya Lugha (SLM). Faida za kutumia Mistral Small ni kwamba: 
- Huokoa Gharama ikilinganishwa na modeli za LLM za Mistral kama Mistral Large na NeMo - punguzo la bei la 80%
- Muda mfupi wa kusubiri - majibu ya haraka ikilinganishwa na modeli za LLM za Mistral
- Inayoweza kubadilika - inaweza kutekelezwa katika mazingira tofauti bila vizuizi vingi kuhusu rasilimali zinazohitajika. 


Mistral Small inafaa sana kwa: 
- Kazi zinazotegemea maandishi kama vile kufupisha, kuchanganua hisia na kutafsiri. 
- Programu zinazopokea maombi ya mara kwa mara kutokana na gharama yake nafuu 
- Kazi za msimbo zenye muda mfupi wa kusubiri kama vile ukaguzi na mapendekezo ya msimbo 

> **Kumbuka:** Modeli asilia ya `Mistral-small` imeondolewa kwenye Microsoft Foundry. Sampuli zinatumia `mistral-small-2503` (Mistral Small 3.1). Modeli huondolewa kadri muda unavyopita, kwa hiyo angalia [ratiba ya kuondolewa kwa modeli za Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) na utumie Mistral Small mpya zaidi inayopatikana kwenye katalogi yako ya Foundry ikiwa hii imeondolewa.

## Kulinganisha Mistral Small na Mistral Large 

Ili kuonyesha tofauti ya muda wa kusubiri kati ya Mistral Small na Large, endesha seli zilizo hapa chini. 

Unapaswa kuona tofauti ya nyakati za majibu ya sekunde 3-5. Pia zingatia urefu na mtindo wa majibu kwa kidokezo kilekile.  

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

Mistral NeMo ni modeli huria iliyotolewa chini ya Leseni ya Apache 2.0. 

Inachukuliwa kuwa toleo lililoboreshwa la LLM huria ya awali kutoka Mistral, Mistral 7B. 

Baadhi ya vipengele vingine vya modeli ya NeMo ni: 

- *Uwekaji tokeni wenye ufanisi zaidi:* Modeli hii hutumia tokeniza ya Tekken badala ya tiktoken inayotumika zaidi. Hii huwezesha utendaji bora zaidi katika lugha na msimbo zaidi. 

- *Urekebishaji-faini:* Modeli msingi inapatikana kwa ajili ya urekebishaji-faini. Hii huleta unyumbufu zaidi kwa hali za matumizi zinazoweza kuhitaji urekebishaji-faini. 

- *Uwezo Asilia wa Kuita Vitendaji* - Kama Mistral Large, modeli hii imefunzwa kutumia kuita vitendaji. Hii huifanya kuwa ya kipekee kama mojawapo ya modeli huria za kwanza kufanya hivyo. 


### Kulinganisha Tokeniza 

Katika sampuli hii, tutaangalia jinsi Mistral NeMo inavyoshughulikia uwekaji tokeni ikilinganishwa na Mistral Large. 

Sampuli zote mbili hutumia kidokezo kilekile. Mistral NeMo ilianzisha tokeniza ya Tekken, ambayo huhitaji tokeni chache kuliko tokeniza ya zamani ya SentencePiece iliyotumiwa na matoleo ya awali ya Mistral Large. Mistral Large 3 sasa pia hutumia Tekken, kwa hiyo unapaswa kuona sampuli zote mbili zikirejesha idadi sawa ya tokeni. 

> **Kumbuka:** Mistral NeMo haitolewi tena katika katalogi ya modeli za Microsoft Foundry. Sampuli za tokeniza zilizo hapa chini huendeshwa ndani ya kifaa kwa kutumia kifurushi cha `mistral-common`, ambacho hupakua faili ya tokeniza ya kila modeli kutoka Hugging Face, kwa hiyo hazihitaji utumiaji wa modeli wala ufunguo wa API.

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

## Kujifunza hakuishii hapa, endelea na safari

Baada ya kukamilisha somo hili, tembelea [mkusanyiko wetu wa Mafunzo ya AI Zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili kuendelea kukuza maarifa yako kuhusu AI Zalishi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->