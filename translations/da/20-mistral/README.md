# Bygning med Mistral-modeller 

## Introduktion 

Denne lektion vil dække: 
- Udforskning af de forskellige Mistral-modeller 
- Forståelse af anvendelsestilfælde og scenarier for hver model 
- Udforskning af kodeeksempler, der viser de unikke egenskaber ved hver model. 

## Mistral-modellerne 

I denne lektion vil vi udforske 3 forskellige Mistral-modeller: 
**Mistral Large**, **Mistral Small** og **Mistral Nemo**. 

Mistral Large og Mistral Small er tilgængelige på [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) og faktureres efter forbrug på dit Azure-abonnement. Mistral NeMo tilbydes ikke længere på Foundry, så denne lektion bruger kun dens tokenizer, som kører lokalt uden et API-kald.

> **Bemærk:** GitHub Models blev udfaset ved udgangen af juli 2026, så denne lektion bruger Microsoft Foundry Models. Her er flere oplysninger om brugen af [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) til at udvikle prototyper med AI-modeller. 


## Mistral Large 3
Mistral Large 3 er i øjeblikket flagskibsmodellen fra Mistral og er designet til virksomhedsbrug. På Microsoft Foundry er den tilgængelig med model-id'et `Mistral-Large-3`.

> **Bemærk:** Tidligere versioner af denne lektion brugte Mistral Large 2 (`Mistral-large-2407`). Den model og dens efterfølger `Mistral-large-2411` er blevet udfaset fra Microsoft Foundry, så eksemplerne bruger nu Mistral Large 3.

Sammenlignet med tidligere versioner af Mistral Large tilbyder modellen
-  Større kontekstvindue - op til 256k tokens
-  Åbne vægte under Apache 2.0-licensen, der bruger en sparse Mixture-of-Experts-arkitektur (MoE)
-  Stærk flersproget ydeevne - sprog omfatter: engelsk, fransk, tysk, spansk, italiensk, portugisisk, hollandsk, russisk, kinesisk, japansk, koreansk, arabisk og hindi.

Med disse funktioner excellerer Mistral Large i 
- *Retrieval Augmented Generation (RAG)* - på grund af det større kontekstvindue
- *Funktionsopkald* - denne model har indbygget funktionsopkald, som tillader integration med eksterne værktøjer og API'er. Disse opkald kan foretages både parallelt eller sekventielt i rækkefølge. 
- *Kodegenerering* - denne model excellerer i generering af Python, Java, TypeScript og C++. 

### RAG-eksempel med Mistral Large 3 

I dette eksempel bruger vi Mistral Large 3 til at køre et RAG-mønster over et tekstdokument. Spørgsmålet er skrevet på koreansk og spørger om forfatterens aktiviteter, før vedkommende begyndte på universitetet. 

Den bruger Cohere Embed v4-modellen (`embed-v-4-0`) til at oprette indlejringer af tekstdokumentet såvel som spørgsmålet. I dette eksempel bruger den Python-pakken faiss som vektorlager. 

Eksemplerne kalder Microsoft Foundry Models med Python-pakken `openai` (`pip install openai`) via Foundry-ressourcens OpenAI-kompatible `/openai/v1/`-endepunkt. 

Prompet sendt til Mistral-modellen inkluderer både spørgsmålene og de hentede klumper, der ligner spørgsmålet. Modellen giver derefter et natur-sprogs svar. 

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
Mistral Small er en anden model i Mistral-familien under premier/erhvervskategorien. Som navnet antyder, er denne model en lille sprogmodel (SLM). Fordelene ved at bruge Mistral Small er, at den er: 
- Omkostningsbesparende sammenlignet med Mistral LLM'er som Mistral Large og NeMo - 80% prisfald
- Lav latenstid - hurtigere responstid sammenlignet med mistrals LLM'er
- Fleksibel - kan implementeres på forskellige miljøer med færre begrænsninger på nødvendige ressourcer. 


Mistral Small er fremragende til: 
- Tekstbaserede opgaver såsom opsummering, sentimentanalyse og oversættelse. 
- Applikationer hvor hyppige forespørgsler foretages på grund af den omkostningseffektivitet 
- Lav latenstid kodeopgaver som gennemgang og kodesuggestioner 

> **Bemærk:** Den oprindelige `Mistral-small`-model er blevet udfaset fra Microsoft Foundry. Eksemplerne bruger `mistral-small-2503` (Mistral Small 3.1). Modeller udfases over tid, så tjek [planen for udfasning af Foundry-modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), og brug den nyeste tilgængelige Mistral Small i dit Foundry-katalog, hvis denne model er blevet udfaset.

## Sammenligning af Mistral Small og Mistral Large 

For at vise forskelle i latenstid mellem Mistral Small og Large, kør nedenstående celler. 

Du bør se en forskel i svartider på 3-5 sekunder. Bemærk også svarlængder og stil over det samme prompt.  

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

Mistral NeMo er en åben model udgivet under Apache 2.0-licensen. 

Det betragtes som en opgradering af den tidligere open source LLM fra Mistral, Mistral 7B. 

Nogle andre funktioner ved NeMo-modellen er: 

- *Mere effektiv tokenisering:* Denne model bruger Tekken-tokenizeren i stedet for den mere almindeligt anvendte tiktoken. Dette giver bedre ydeevne over flere sprog og kode. 

- *Finjustering:* Basismodellen er tilgængelig for finjustering. Dette giver større fleksibilitet til anvendelsestilfælde, hvor finjustering kan være nødvendig. 

- *Indbygget funktionsopkald* - Som Mistral Large er denne model trænet til funktionsopkald. Dette gør den unik som en af de første open source modeller til at gøre det. 


### Sammenligning af tokenizerere 

I dette eksempel vil vi se på, hvordan Mistral NeMo håndterer tokenisering sammenlignet med Mistral Large. 

Begge eksempler bruger den samme prompt. Mistral NeMo introducerede Tekken-tokenizeren, som kræver færre tokens end den ældre SentencePiece-tokenizer, der blev brugt af tidligere versioner af Mistral Large. Mistral Large 3 bruger nu også Tekken, så du bør se, at begge eksempler returnerer det samme antal tokens. 

> **Bemærk:** Mistral NeMo tilbydes ikke længere i Microsoft Foundry-modelkataloget. Tokenizer-eksemplerne nedenfor køres lokalt med pakken `mistral-common`, som downloader hver models tokenizerfil fra Hugging Face, så de ikke kræver en modeludrulning eller API-nøgle.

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

## Læringen stopper ikke her, fortsæt rejsen

Efter at have gennemført denne lektion, tjek vores [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at fortsætte med at opgradere din viden om Generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->