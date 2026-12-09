# Pagbuo gamit ang mga Mistral Model 

## Panimula 

Tatalakayin sa araling ito ang: 
- Pagtuklas sa iba't ibang Mistral Model 
- Pag-unawa sa mga gamit at sitwasyon para sa bawat modelo 
- Pagtuklas sa mga halimbawa ng code na nagpapakita ng mga natatanging feature ng bawat modelo. 

## Ang mga Mistral Model 

Sa araling ito, tutuklasin natin ang 3 magkakaibang Mistral model: 
**Mistral Large**, **Mistral Small** at **Mistral Nemo**. 

Available ang Mistral Large at Mistral Small sa [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), at binabayaran ang paggamit ng mga ito ayon sa aktuwal na gamit sa iyong Azure subscription. Hindi na inaalok ang Mistral NeMo sa Foundry, kaya tokenizer lang nito ang ginagamit sa araling ito, at lokal itong tumatakbo nang walang API call.

> **Tandaan:** Itinigil ang GitHub Models sa katapusan ng Hulyo 2026, kaya Microsoft Foundry Models ang ginagamit sa araling ito. Narito ang higit pang detalye tungkol sa paggamit ng [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para gumawa ng mga prototype gamit ang mga AI model. 


## Mistral Large 3
Ang Mistral Large 3 ang kasalukuyang pangunahing modelo ng Mistral at idinisenyo ito para sa paggamit ng mga negosyo. Sa Microsoft Foundry, available ito gamit ang model ID `Mistral-Large-3`.

> **Tandaan:** Mistral Large 2 (`Mistral-large-2407`) ang ginamit sa mga naunang bersyon ng araling ito. Inalis na ang modelong iyon at ang kahalili nito na `Mistral-large-2411` sa Microsoft Foundry, kaya Mistral Large 3 na ang ginagamit sa mga halimbawa.

Kung ihahambing sa mga naunang bersyon ng Mistral Large, nag-aalok ang modelo ng
-  Mas malaking Context Window - hanggang 256k token
-  Mga open weight sa ilalim ng Apache 2.0 License, gamit ang arkitekturang sparse Mixture-of-Experts (MoE)
-  Mahusay na performance sa maraming wika - kabilang sa mga wika ang: English, French, German, Spanish, Italian, Portuguese, Dutch, Russian, Chinese, Japanese, Korean, Arabic, at Hindi.

Dahil sa mga feature na ito, mahusay ang Mistral Large sa 
- *Retrieval Augmented Generation (RAG)* - dahil sa mas malaking context window
- *Function Calling* - may native function calling ang modelong ito na nagbibigay-daan sa pagsasama nito sa mga external na tool at API. Maaaring isagawa ang mga call na ito nang sabay-sabay o sunod-sunod. 
- *Pagbuo ng Code* - mahusay ang modelong ito sa pagbuo ng Python, Java, TypeScript at C++. 

### Halimbawa ng RAG gamit ang Mistral Large 3 

Sa halimbawang ito, ginagamit natin ang Mistral Large 3 para magpatakbo ng RAG pattern sa isang tekstong dokumento. Nakasulat sa Korean ang tanong at itinatanong nito kung ano ang mga ginawa ng may-akda bago magkolehiyo. 

Ginagamit nito ang Cohere Embed v4 model (`embed-v-4-0`) para gumawa ng mga embedding ng tekstong dokumento at ng tanong. Para sa halimbawang ito, ginagamit nito ang Python package na faiss bilang vector store. 

Tumatawag ang mga halimbawa sa Microsoft Foundry Models gamit ang Python package na `openai` (`pip install openai`) sa pamamagitan ng endpoint na `/openai/v1/` na compatible sa OpenAI ng Foundry resource. 

Kasama sa prompt na ipinapadala sa Mistral model ang mga tanong at ang mga kinuhang bahagi ng teksto na kahawig ng tanong. Pagkatapos, nagbibigay ang modelo ng tugon sa natural na wika. 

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
Isa pang modelo sa pamilya ng Mistral model sa kategoryang premier/enterprise ang Mistral Small. Gaya ng ipinahihiwatig ng pangalan nito, Small Language Model (SLM) ang modelong ito. Kabilang sa mga bentahe ng paggamit sa Mistral Small ang mga sumusunod: 
- Mas matipid kumpara sa mga Mistral LLM gaya ng Mistral Large at NeMo - 80% na pagbaba ng presyo
- Mababang latency - mas mabilis tumugon kumpara sa mga LLM ng Mistral
- Flexible - maaaring i-deploy sa iba't ibang kapaligiran na may mas kaunting limitasyon sa mga kinakailangang resource. 


Mainam ang Mistral Small para sa: 
- Mga gawaing batay sa teksto gaya ng pagbubuod, pagsusuri ng damdamin at pagsasalin. 
- Mga application na madalas makatanggap ng mga request dahil matipid itong gamitin 
- Mga gawaing may kinalaman sa code na nangangailangan ng mababang latency, gaya ng pagsusuri at mga mungkahi sa code 

> **Tandaan:** Inalis na ang orihinal na modelong `Mistral-small` sa Microsoft Foundry. Ginagamit ng mga halimbawa ang `mistral-small-2503` (Mistral Small 3.1). Sa paglipas ng panahon, inaalis ang mga modelo, kaya tingnan ang [iskedyul ng pagreretiro ng modelo ng Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) at gamitin ang pinakabagong Mistral Small na available sa iyong Foundry catalog kung inalis na ang modelong ito.

## Paghahambing sa Mistral Small at Mistral Large 

Para makita ang mga pagkakaiba sa latency ng Mistral Small at Large, patakbuhin ang mga cell sa ibaba. 

Dapat kang makakita ng pagkakaiba sa mga oras ng pagtugon na 3-5 segundo. Pansinin din ang haba at estilo ng mga tugon gamit ang parehong prompt.  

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

Open model ang Mistral NeMo na inilabas sa ilalim ng Apache 2.0 License. 

Itinuturing itong pag-upgrade sa naunang open source na LLM mula sa Mistral, ang Mistral 7B. 

Narito ang ilan pang feature ng NeMo model: 

- *Mas mahusay na tokenization:* Ginagamit ng modelong ito ang Tekken tokenizer sa halip na ang mas karaniwang ginagamit na tiktoken. Nagbibigay-daan ito sa mas mahusay na performance sa mas maraming wika at code. 

- *Finetuning:* Available ang base model para sa finetuning. Nagbibigay ito ng higit na flexibility para sa mga gamit na maaaring mangailangan ng finetuning. 

- *Native Function Calling* - Gaya ng Mistral Large, sinanay ang modelong ito sa function calling. Dahil dito, natatangi ito bilang isa sa mga unang open source na modelong may ganitong kakayahan. 


### Paghahambing ng mga Tokenizer 

Sa halimbawang ito, titingnan natin kung paano hinahawakan ng Mistral NeMo ang tokenization kumpara sa Mistral Large. 

Gumagamit ng parehong prompt ang dalawang halimbawa. Ipinakilala ng Mistral NeMo ang Tekken tokenizer, na nangangailangan ng mas kaunting token kaysa sa mas lumang SentencePiece tokenizer na ginamit ng mga naunang bersyon ng Mistral Large. Tekken na rin ang ginagamit ngayon ng Mistral Large 3, kaya dapat magbalik ng parehong bilang ng token ang dalawang halimbawa. 

> **Tandaan:** Hindi na inaalok ang Mistral NeMo sa catalog ng modelo ng Microsoft Foundry. Lokal na tumatakbo ang mga halimbawa ng tokenizer sa ibaba gamit ang package na `mistral-common`, na nagda-download ng tokenizer file ng bawat modelo mula sa Hugging Face, kaya hindi kailangan ang deployment ng modelo o API key.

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

## Hindi dito nagtatapos ang pag-aaral, ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalawak ang iyong kaalaman sa Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->