# Costruire con i Modelli Mistral 

## Introduzione 

Questa lezione tratterà: 
- Esplorazione dei diversi Modelli Mistral 
- Comprensione dei casi d'uso e degli scenari per ciascun modello 
- Esplorazione di esempi di codice che mostrano le caratteristiche uniche di ciascun modello. 

## I Modelli Mistral 

In questa lezione, esploreremo 3 diversi modelli Mistral: 
**Mistral Large**, **Mistral Small** e **Mistral Nemo**. 

Mistral Large e Mistral Small sono disponibili su [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) e vengono fatturati a consumo sul tuo abbonamento Azure. Mistral NeMo non è più offerto su Foundry, quindi questa lezione usa solo il suo tokenizer, che viene eseguito localmente senza chiamate API.

> **Nota:** GitHub Models è stato ritirato alla fine di luglio 2026, quindi questa lezione utilizza Microsoft Foundry Models. Ecco maggiori dettagli su come usare [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) per creare prototipi con modelli di IA. 


## Mistral Large 3
Mistral Large 3 è attualmente il modello di punta di Mistral ed è progettato per l'uso aziendale. Su Microsoft Foundry è disponibile con l'ID modello `Mistral-Large-3`.

> **Nota:** Le versioni precedenti di questa lezione usavano Mistral Large 2 (`Mistral-large-2407`). Quel modello e il suo successore `Mistral-large-2411` sono stati ritirati da Microsoft Foundry, quindi gli esempi ora usano Mistral Large 3.

Rispetto alle versioni precedenti di Mistral Large, il modello offre
-  Finestra di contesto più ampia - fino a 256k token
-  Pesi aperti sotto la licenza Apache 2.0, con un'architettura Mixture-of-Experts (MoE) sparsa
-  Ottime prestazioni multilingue - lingue incluse: inglese, francese, tedesco, spagnolo, italiano, portoghese, olandese, russo, cinese, giapponese, coreano, arabo e hindi.

Con queste caratteristiche, Mistral Large eccelle in 
- *Generazione aumentata da recupero (RAG)* - grazie alla finestra di contesto più ampia
- *Chiamata di funzione* - questo modello supporta la chiamata di funzione nativa che consente l'integrazione con strumenti esterni e API. Queste chiamate possono essere effettuate sia in parallelo che una dopo l'altra in ordine sequenziale. 
- *Generazione di codice* - questo modello eccelle nella generazione di Python, Java, TypeScript e C++. 

### Esempio RAG con Mistral Large 3 

In questo esempio, utilizziamo Mistral Large 3 per eseguire un pattern RAG su un documento di testo. La domanda è scritta in coreano e chiede informazioni sulle attività dell'autore prima dell'università. 

Utilizza il modello Cohere Embed v4 (`embed-v-4-0`) per creare gli embedding del documento di testo e della domanda. Per questo esempio, utilizza il pacchetto Python faiss come archivio vettoriale. 

Gli esempi chiamano Microsoft Foundry Models con il pacchetto Python `openai` (`pip install openai`) tramite l'endpoint `/openai/v1/` compatibile con OpenAI della risorsa Foundry. 

Il prompt inviato al modello Mistral include sia la domanda sia i chunk recuperati che sono simili alla domanda. Il modello poi fornisce una risposta in linguaggio naturale. 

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
Mistral Small è un altro modello della famiglia Mistral sotto la categoria premier/enterprise. Come suggerisce il nome, questo modello è un Small Language Model (SLM). I vantaggi nell'usare Mistral Small sono: 
- Risparmio sui costi rispetto ai LLM Mistral come Mistral Large e NeMo - calo del prezzo del 80%
- Bassa latenza - risposta più veloce rispetto agli LLM di Mistral
- Flessibile - può essere distribuito in diversi ambienti con minori restrizioni sulle risorse richieste. 


Mistral Small è ottimo per: 
- Compiti basati su testo come riassunti, analisi del sentimento e traduzione. 
- Applicazioni con richieste frequenti grazie all'efficacia nei costi 
- Compiti di codice a bassa latenza come revisione e suggerimenti di codice 

> **Nota:** Il modello `Mistral-small` originale è stato ritirato da Microsoft Foundry. Gli esempi utilizzano `mistral-small-2503` (Mistral Small 3.1). I modelli vengono ritirati col passare del tempo, quindi consulta il [calendario dei ritiri dei modelli di Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) e usa il modello Mistral Small più recente disponibile nel catalogo Foundry, se questo è stato ritirato.

## Confronto tra Mistral Small e Mistral Large 

Per mostrare le differenze di latenza tra Mistral Small e Large, eseguite le celle sottostanti. 

Dovreste vedere una differenza nei tempi di risposta tra 3-5 secondi. Notate anche le lunghezze e lo stile delle risposte con lo stesso prompt.  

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

Mistral NeMo è un modello aperto rilasciato con licenza Apache 2.0. 

È considerato un aggiornamento del precedente LLM open source di Mistral, Mistral 7B. 

Alcune altre caratteristiche del modello NeMo sono: 

- *Tokenizzazione più efficiente:* Questo modello utilizza il tokenizer Tekken anziché il più comune tiktoken. Questo permette migliori performance su più lingue e codice. 

- *Finetuning:* Il modello base è disponibile per il finetuning. Questo consente maggiore flessibilità per casi d'uso che richiedono il finetuning. 

- *Chiamata di funzione nativa* - Come Mistral Large, questo modello è stato addestrato sulla chiamata di funzioni. Questo lo rende unico come uno dei primi modelli open source a farlo. 


### Confronto tra Tokenizer 

In questo esempio, vedremo come Mistral NeMo gestisce la tokenizzazione rispetto a Mistral Large. 

Entrambi gli esempi usano lo stesso prompt. Mistral NeMo ha introdotto il tokenizzatore Tekken, che richiede meno token rispetto al precedente tokenizzatore SentencePiece usato nelle versioni precedenti di Mistral Large. Anche Mistral Large 3 ora usa Tekken, quindi dovresti vedere entrambi gli esempi restituire lo stesso numero di token. 

> **Nota:** Mistral NeMo non è più disponibile nel catalogo dei modelli di Microsoft Foundry. Gli esempi di tokenizer riportati di seguito vengono eseguiti localmente con il pacchetto `mistral-common`, che scarica da Hugging Face il file del tokenizer di ciascun modello, quindi non richiedono un deployment del modello né una chiave API.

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

## L'apprendimento non si ferma qui, continua il viaggio

Dopo aver completato questa lezione, dai un'occhiata alla nostra [collezione sull'Apprendimento AI Generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad aumentare le tue conoscenze sull'AI Generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->