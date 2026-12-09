# Construirea cu Modelele Mistral 

## Introducere 

Această lecție va acoperi: 
- Explorarea diferitelor modele Mistral 
- Înțelegerea cazurilor de utilizare și a scenariilor pentru fiecare model 
- Explorarea exemplelor de cod care arată caracteristicile unice ale fiecărui model. 

## Modelele Mistral 

În această lecție, vom explora 3 modele Mistral diferite: 
**Mistral Large**, **Mistral Small** și **Mistral Nemo**. 

Mistral Large și Mistral Small sunt disponibile pe [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) și sunt facturate pay-as-you-go pe abonamentul tău Azure. Mistral NeMo nu mai este oferit pe Foundry, deci această lecție folosește doar tokenizerul său, care rulează local fără o apelare API.

> **Notă:** GitHub Models a fost retras la sfârșitul lunii iulie 2026, așa că această lecție folosește Microsoft Foundry Models. Iată mai multe detalii despre utilizarea [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) pentru a prototipa cu modele AI. 


## Mistral Large 3
Mistral Large 3 este în prezent modelul principal de la Mistral și este conceput pentru utilizare în mediul enterprise. Pe Microsoft Foundry este disponibil cu ID-ul modelului `Mistral-Large-3`.

> **Notă:** Versiunile anterioare ale acestei lecții foloseau Mistral Large 2 (`Mistral-large-2407`). Acest model și succesorul său `Mistral-large-2411` au fost retrași din Microsoft Foundry, astfel încât exemplele folosesc acum Mistral Large 3.

În comparație cu versiunile anterioare ale Mistral Large, modelul oferă
- Fereastră de context mai mare - până la 256k tokeni
- Greutăți open sub licența Apache 2.0, utilizând o arhitectură Mixture-of-Experts (MoE) rară
- Performanță multilingvă puternică - limbile includ: Engleză, Franceză, Germană, Spaniolă, Italiană, Portugheză, Olandeză, Rusă, Chineză, Japoneză, Coreeană, Arabă și Hindi.

Cu aceste caracteristici, Mistral Large excela la 
- *Generare augmentată prin recuperare (RAG)* - datorită ferestrei mari de context
- *Apelarea funcțiilor* - acest model are apelarea funcțiilor nativă, ceea ce permite integrarea cu instrumente și API-uri externe. Aceste apeluri se pot face atât în paralel, cât și unul după altul, într-o ordine secvențială. 
- *Generare de cod* - acest model excelează în generarea de cod Python, Java, TypeScript și C++. 

### Exemplu RAG folosind Mistral Large 3 

În acest exemplu, folosim Mistral Large 3 pentru a rula un model RAG pe un document text. Întrebarea este scrisă în coreeană și întreabă despre activitățile autorului înainte de facultate. 

Folosește modelul Cohere Embed v4 (`embed-v-4-0`) pentru a crea embeddinguri ale documentului text și ale întrebării. Pentru acest exemplu, folosește pachetul Python faiss ca stocare vectorială. 

Exemplele apelează Microsoft Foundry Models cu pachetul Python `openai` (`pip install openai`) prin endpoint-ul compatibil OpenAI `/openai/v1/` al resursei Foundry. 

Promptul trimis modelului Mistral include atât întrebările, cât și fragmentările recuperate care sunt similare cu întrebarea. Modelul oferă apoi un răspuns în limbaj natural. 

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
Mistral Small este un alt model din familia Mistral din categoria premier/enterprise. După cum sugerează numele, acest model este un Model de Limbaj Mic (SLM). Avantajele utilizării Mistral Small sunt că este: 
- Reducere de costuri comparativ cu LLM-urile Mistral precum Mistral Large și NeMo - scădere de preț de 80%
- Latenta scăzută - răspuns mai rapid față de LLM-urile Mistral
- Flexibil - poate fi implementat în diferite medii cu mai puține restricții legate de resursele necesare. 


Mistral Small este excelent pentru: 
- Sarcini bazate pe text precum sumarizare, analiză de sentiment și traducere. 
- Aplicații unde se fac cereri frecvente datorită eficienței costurilor
- Sarcini de cod cu latență scăzută precum revizuirea și sugestiile de cod 

> **Notă:** Modelul original `Mistral-small` a fost retras din Microsoft Foundry. Exemplele folosesc `mistral-small-2503` (Mistral Small 3.1). Modelele sunt retrase în timp, deci verifică [programul de retragere a modelelor Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) și folosește cel mai nou Mistral Small disponibil în catalogul Foundry dacă acesta a fost retras.

## Comparând Mistral Small și Mistral Large 

Pentru a arăta diferențele în latență între Mistral Small și Large, rulează celulele de mai jos. 

Ar trebui să vezi o diferență în timpii de răspuns între 3-5 secunde. De asemenea, observă lungimile răspunsurilor și stilul peste același prompt.  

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

Mistral NeMo este un model deschis lansat sub licența Apache 2.0. 

Este considerat un upgrade al modelului open source anterior de la Mistral, Mistral 7B. 

Alte caracteristici ale modelului NeMo sunt: 

- *Tokenizare mai eficientă:* Acest model folosește tokenizerul Tekken în locul mai folositului tiktoken. Acest lucru permite performanțe mai bune pe mai multe limbi și cod. 

- *Finetuning:* Modelul de bază este disponibil pentru finetuning. Aceasta permite mai multă flexibilitate pentru cazuri de utilizare unde finetuning-ul poate fi necesar. 

- *Apelarea funcțiilor nativă* - La fel ca Mistral Large, acest model a fost antrenat cu apelare de funcții. Aceasta îl face unic ca fiind unul dintre primele modele open source care o fac. 


### Compararea tokenizerelor 

În acest exemplu, vom vedea cum Mistral NeMo gestionează tokenizarea comparativ cu Mistral Large. 

Ambele exemple iau același prompt. Mistral NeMo a introdus tokenizerul Tekken, care are nevoie de mai puțini tokeni decât tokenizerul mai vechi SentencePiece folosit de versiunile anterioare Mistral Large. Mistral Large 3 folosește acum și Tekken, deci ar trebui să vezi că ambele exemple returnează același număr de tokeni. 

> **Notă:** Mistral NeMo nu mai este oferit în catalogul de modele Microsoft Foundry. Exemplele de tokenizer de mai jos rulează local cu pachetul `mistral-common`, care descarcă fișierul tokenizerului pentru fiecare model de pe Hugging Face, deci nu necesită implementarea modelului sau o cheie API.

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

## Învățarea nu se oprește aici, continuă călătoria

După finalizarea acestei lecții, consultă colecția noastră [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a continua să-ți crești cunoștințele despre AI Generativ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->