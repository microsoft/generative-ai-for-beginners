# Pagbuo gamit ang mga Modelo ng Mistral 

## Panimula 

Tatalakayin sa araling ito ang: 
- Pagtuklas sa iba't ibang Modelo ng Mistral 
- Pag-unawa sa mga gamit at sitwasyon para sa bawat modelo 
- Pagtuklas sa mga sample ng code na nagpapakita ng mga natatanging feature ng bawat modelo. 

## Ang mga Modelo ng Mistral 

Sa araling ito, tutuklasin natin ang 3 magkakaibang modelo ng Mistral: 
**Mistral Large**, **Mistral Small** at **Mistral Nemo**. 

Kailangang i-update ang lifecycle ng mga naka-host na Mistral exercise sa ibaba bago magamit ang mga ito sa buong anim na buwang panahon ng pagsusuri. Batay sa pagsuri noong **11 Disyembre 2026**, `Mistral-Large-3` ay nasa preview at wala pang inilalathalang petsa ng pagreretiro, samantalang `mistral-small-2503` ay hindi na ginagamit at magreretiro sa **15 Pebrero 2027**. Tingnan ang [pagsusuri sa lifecycle ng provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) bago mag-deploy.

Hindi magbabago ang mga pagpipilian sa generation model hangga't hindi nabeberipika ang isang katugmang pamalit na Mistral. Gumagamit ng managed compute ang iminungkahing pamalit na Small `mistralai-mistral-small-4-119b-2603`, . Ang [gabay sa managed compute](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) ay nagdodokumento ng kaparehong `/openai/v1/` hugis ng request, ngunit dapat gumamit ang mga request ng **pangalan ng deployment**, sa halip na catalog model ID. Hindi pinatutunayan ng magkakaparehong hugis ng API na ganito rin ang sampling behavior o suporta ng partikular na modelong ito hanggang **11 Hunyo 2027**.

Para maipagpatuloy ang naka-host na exercise, kailangang mag-apruba ang isang tagapangasiwa ng Mistral model/bersyon at runtime template, quota para sa accelerator ng managed compute, badyet para sa inference, at ebidensiya ng lifecycle para sa path ng pagho-host na iyon. Sinisingil ng managed compute ang mga nakalaang accelerator at iba ang mga responsibilidad nito sa pag-filter ng content kumpara sa kasalukuyang naka-host na alok; huwag itong i-provision para lamang gumana ang lumang pangalan ng modelo. `mistral-large-4-latest` ay preview rin sa iskedyul na sinuri, kaya hindi ito dokumentadong alternatibo para sa anim na buwan. Magkahiwalay ang mga exercise ng lokal na NeMo/Large tokenizer: hindi nangangahulugang magreretiro ang mga na-download na tokenizer file kapag nagretiro ang isang naka-host na alok.

Kasama sa catalog ng Foundry Local ang `mistral-nemo-12b-instruct`. Noong 11 Disyembre 2026,
na-download namin ang CPU variant nito, `mistral-nemo-12b-instruct-generic-cpu:1` (na may sukat na humigit-kumulang
7 GB), at sinubukan ito gamit ang Foundry Local CLI 0.14.0 at runtime package 2.4.1. Sumagot ito
sa isang maikling prompt at nagsalin ng isang parirala sa Spanish. Nabigo dahil sa error ng server ang isang request na
nag-alok sa modelo ng function tool, kaya huwag umasa sa
lokal na pagtawag ng tool gamit ang variant na ito sa release na iyon. Hindi
bineberipika ng mga maikling pagsusuring ito ang paghahambing ng Large at/Small o ang buong retrieval exercise. Hiwalay na inililista ng
[lokal na compatibility matrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ang mga limitasyong ito sa capability at lifecycle.

> **Tandaan:** Nagretiro ang GitHub Models sa katapusan ng Hulyo 2026, kaya Microsoft Foundry Models ang ginagamit sa araling ito. Narito ang higit pang detalye tungkol sa paggamit ng [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para gumawa ng mga prototype gamit ang mga AI model. 


## Mistral Large 3
Kasalukuyang pangunahing modelo ng Mistral ang Mistral Large 3 at idinisenyo ito para sa paggamit ng mga negosyo. Sa Microsoft Foundry, makukuha ito gamit ang model ID na `Mistral-Large-3`.

> **Tandaan:** Ginamit sa mga naunang bersyon ng araling ito ang Mistral Large 2 (`Mistral-large-2407`). Nagretiro na ang modelong iyon at ang sumunod dito `Mistral-large-2411` sa Microsoft Foundry, kaya Mistral Large 3 na ang ginagamit ngayon sa mga sample.

Kung ihahambing sa mga naunang bersyon ng Mistral Large, nag-aalok ang modelong ito ng
-  Mas malaking context window — hanggang 256k token
-  Mga open weight sa ilalim ng Apache 2.0 License, gamit ang sparse Mixture-of-Experts (MoE) architecture
-  Mahusay na multilingual performance — kabilang sa mga wika ang English, French, German, Spanish, Italian, Portuguese, Dutch, Russian, Chinese, Japanese, Korean, Arabic, at Hindi.

Dahil sa mga feature na ito, mahusay ang Mistral Large sa 
- *Retrieval Augmented Generation (RAG)* — dahil sa mas malaking context window
- *Pagtawag ng Function* — may native na function calling ang modelong ito, na nagbibigay-daan sa pagsasama nito sa mga panlabas na tool at API. Maaaring isagawa ang mga pagtawag na ito nang sabay-sabay o sunod-sunod. 
- *Pagbuo ng Code* — mahusay ang modelong ito sa pagbuo ng Python, Java, TypeScript at C++. 

### Halimbawa ng RAG gamit ang Mistral Large 3 

Sa halimbawang ito, gagamitin natin ang Mistral Large 3 para magpatakbo ng pattern na RAG sa isang tekstuwal na dokumento. Nakasulat sa Korean ang tanong at itinatanong nito kung ano ang mga ginagawa ng may-akda bago magkolehiyo. 

Ginagamit nito ang `text-embedding-3-small` (bersyon ng Azure `1`) para gumawa ng mga embedding ng dokumento at ng tanong. Ang isang **embedding** ay isang listahan ng mga numerong kumakatawan sa kahulugan ng teksto; hinahanap ng FAISS ang magkakatulad na sipi sa mga listahang ito. Pamalit ito sa naka-host na alok ng Cohere `embed-v-4-0` na magreretiro sa **1 Hunyo 2027**, nang hindi binabago ang Mistral generation exercise.

I-deploy ang embedding model sa parehong Foundry resource at itakda ang `AZURE_INFERENCE_EMBEDDINGS_MODEL` sa pangalan ng deployment nito. Patakbuhin muli ang buong retrieval cell para muling bumuo ng **lahat ng** vector ng dokumento at query at muling buuin ang index. Kahit magkapareho ang bilang ng mga value na inilalabas ng dalawang modelo, hindi puwedeng pagpalitin ang mga vector ng mga ito. Hindi nalulutas ng pagbabagong ito sa embedding ang hadlang sa lifecycle ng Mistral generation.

Tinatawag ng mga sample ang Microsoft Foundry Models gamit ang `openai` Python package (`pip install openai`) sa pamamagitan ng OpenAI-compatible `/openai/v1/` endpoint ng Foundry resource. 

Kasama sa prompt na ipinapadala sa Mistral model ang mga tanong at ang mga nakuha na chunk na kahawig ng tanong. Pagkatapos, nagbibigay ang Modelo ng tugon sa natural na wika. 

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
Isa pang modelo sa pamilya ng Mistral ang Mistral Small, na kabilang sa pangunahing/kategorya ng mga enterprise. Gaya ng ipinahihiwatig ng pangalan nito, isa itong Small Language Model (SLM). Kabilang sa mga bentahe ng paggamit ng Mistral Small ang: 
- Mas matipid kumpara sa mga Mistral LLM gaya ng Mistral Large at NeMo — 80% mas mababa ang presyo
- Mababang latency — mas mabilis sumagot kumpara sa mga LLM ng Mistral
- Flexible — maaaring i-deploy sa iba't ibang environment at mas kaunti ang mga paghihigpit sa kinakailangang resource. 


Mahusay gamitin ang Mistral Small para sa: 
- Mga gawaing nakabatay sa teksto gaya ng pagbubuod, pagsusuri ng damdamin at pagsasalin. 
- Mga application na madalas makatanggap ng request dahil matipid itong gamitin 
- Mga gawaing may code na nangangailangan ng mababang latency, gaya ng pagsusuri at mga mungkahi sa code 

> **Hadlang sa lifecycle:** `mistral-small-2503` hindi na ginagamit mula noong **9 Oktubre 2026** at magreretiro sa **15 Pebrero 2027**. Huwag magsimula ng bagong deployment para sa exercise na ito. Tingnan ang [iskedyul ng pagreretiro ng modelo sa Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); kailangang mapanatili ng pamalit ang layunin ng paghahambing na ito tungkol sa Mistral at may beripikadong API contract.

## Paghahambing sa Mistral Small at Mistral Large 

Para ipakita ang pagkakaiba sa latency ng Mistral Small at Large, patakbuhin ang mga cell sa ibaba. 

Dapat kang makakita ng pagkakaiba sa oras ng pagtugon na 3–5 segundo. Pansinin din ang haba at estilo ng mga tugon gamit ang parehong prompt.  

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

Isa itong open model na inilabas sa ilalim ng Apache 2.0 License ang Mistral NeMo. 

Itinuturing itong pag-upgrade sa naunang open source LLM ng Mistral, ang Mistral 7B. 

Ilan pa sa mga feature ng modelong NeMo ang: 

- *Mas mahusay na tokenization:* Ginagamit ng modelong ito ang Tekken tokenizer sa halip na ang mas karaniwang ginagamit na tiktoken. Nagbibigay-daan ito sa mas mahusay na performance sa mas maraming wika at code. 

- *Fine-tuning:* Available ang base model para sa fine-tuning. Nagbibigay ito ng higit na flexibility para sa mga gamit na nangangailangan ng fine-tuning. 

- *Pagtawag ng function:* Sinanay ng Mistral ang NeMo para sa function calling; ibig sabihin, maaaring hilingin ng modelo sa iyong code na magpatakbo ng tool. Dapat ding suportahan ng iyong runtime ang mga pagtawag sa tool. Sa pagsusuring ito, tinanggihan ng Foundry Local ang request na gumamit ng function tool para sa NeMo CPU variant, kaya subukan muna ang sarili mong setup.


### Paghahambing ng mga Tokenizer 

Sa sample na ito, titingnan natin kung paano pinangangasiwaan ng Mistral NeMo ang tokenization kumpara sa Mistral Large. 

Iisang prompt ang ginagamit ng dalawang sample. Ipinakilala ng Mistral NeMo ang Tekken tokenizer, na nangangailangan ng mas kaunting token kaysa sa mas lumang SentencePiece tokenizer na ginamit ng mga naunang bersyon ng Mistral Large. Tekken na rin ang ginagamit ng Mistral Large 3, kaya dapat magkapareho ang bilang ng mga token na ibinabalik ng dalawang sample. 

> **Tandaan:** Hindi na iniaalok ang Mistral NeMo sa catalog ng modelo ng Microsoft Foundry. Tumatakbo nang lokal ang mga tokenizer sample sa ibaba gamit ang `mistral-common` package, na nagda-download ng tokenizer file ng bawat modelo mula sa Hugging Face, kaya hindi kailangan ng model deployment o API key ang mga ito.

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

## Hindi dito nagtatapos ang pagkatuto; ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapahusay ang iyong kaalaman sa Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->