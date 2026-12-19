# Creare con i modelli Mistral 

## Introduzione 

Questa lezione tratterà: 
- Esplorazione dei diversi modelli Mistral 
- Comprensione dei casi d'uso e degli scenari di ciascun modello 
- Esplorazione di esempi di codice che mostrano le funzionalità esclusive di ciascun modello. 

## I modelli Mistral 

In questa lezione esploreremo 3 diversi modelli Mistral: 
**Mistral Large**, **Mistral Small** e **Mistral Nemo**. 

Gli esercizi seguenti con i modelli Mistral ospitati richiedono un aggiornamento del ciclo di vita prima di poter essere utilizzati durante il periodo di revisione di sei mesi. Come verificato il **11 dicembre 2026**, `Mistral-Large-3` è in anteprima e non ha una data di ritiro pubblicata, mentre `mistral-small-2503` è già deprecato e verrà ritirato il **15 febbraio 2027**. Consulta la [revisione del ciclo di vita del provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) prima della distribuzione.

Le scelte del modello di generazione restano invariate finché non viene verificato un sostituto Mistral compatibile. Il sostituto Small suggerito, `mistralai-mistral-small-4-119b-2603`, usa il calcolo gestito. La [guida al calcolo gestito](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) documenta la stessa `/openai/v1/` struttura della richiesta, ma le richieste devono usare un **nome di distribuzione**, e non l'ID del modello nel catalogo. La stessa struttura API non garantisce il comportamento di campionamento né il supporto di questo specifico modello fino all' **11 giugno 2027**.

Per sbloccare l'esercizio ospitato, un responsabile deve disporre di una versione approvata del modello Mistral/e di un modello di runtime, una quota di acceleratori per il calcolo gestito, un budget di inferenza e prove relative al ciclo di vita per quel percorso di hosting. Il calcolo gestito addebita gli acceleratori allocati e comporta responsabilità diverse per il filtraggio dei contenuti rispetto all'offerta ospitata attuale; non effettuare il provisioning solo per far funzionare il vecchio nome del modello. `mistral-large-4-latest` è anch'esso in anteprima nel programma verificato, quindi non costituisce un'alternativa documentata per sei mesi. Gli esercizi locali con il tokenizer NeMo/Large sono distinti: il ritiro di un'offerta ospitata non comporta il ritiro dei file del tokenizer scaricati.

Il catalogo di Foundry Local include `mistral-nemo-12b-instruct`. L'11 dicembre 2026,
ne abbiamo scaricato la variante CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (di circa
7 GB), e l'abbiamo testata con Foundry Local CLI 0.14.0 e il pacchetto runtime 2.4.1. Ha
risposto a un breve prompt e tradotto una frase in spagnolo. Una richiesta che
proponeva al modello uno strumento funzione ha restituito un errore del server, quindi non fare affidamento
sull'uso locale degli strumenti con questa variante in quella versione. Questi brevi controlli non
convalidano il confronto tra Large e/Small né l'intero esercizio di recupero. La
[matrice di compatibilità locale](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
tiene separate queste limitazioni di funzionalità e ciclo di vita.

> **Nota:** GitHub Models è stato ritirato alla fine di luglio 2026, quindi questa lezione usa Microsoft Foundry Models. Ecco ulteriori dettagli su come usare [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) per creare prototipi con modelli di IA. 


## Mistral Large 3
Mistral Large 3 è attualmente il modello di punta di Mistral ed è progettato per l'uso aziendale. In Microsoft Foundry è disponibile con l'ID modello `Mistral-Large-3`.

> **Nota:** Le versioni precedenti di questa lezione usavano Mistral Large 2 (`Mistral-large-2407`). Quel modello e il suo successore `Mistral-large-2411` sono stati ritirati da Microsoft Foundry, quindi gli esempi ora usano Mistral Large 3.

Rispetto alle versioni precedenti di Mistral Large, il modello offre
-  Finestra di contesto più ampia: fino a 256k token
-  Pesi aperti con licenza Apache 2.0, basati su una Mixture-of-Experts sparsa (MoE) architettura
-  Ottime prestazioni multilingue: le lingue includono inglese, francese, tedesco, spagnolo, italiano, portoghese, olandese, russo, cinese, giapponese, coreano, arabo e hindi.

Grazie a queste funzionalità, Mistral Large eccelle in 
- *Generazione aumentata dal recupero (RAG)* - grazie alla finestra di contesto più ampia
- *Chiamata di funzioni* - questo modello dispone di chiamata di funzioni nativa, che consente l'integrazione con strumenti e API esterni. Queste chiamate possono essere effettuate in parallelo o una dopo l'altra, in sequenza. 
- *Generazione di codice* - questo modello eccelle nella generazione di Python, Java, TypeScript e C++. 

### Esempio di RAG con Mistral Large 3 

In questo esempio usiamo Mistral Large 3 per applicare uno schema RAG a un documento di testo. La domanda è scritta in coreano e chiede quali attività svolgesse l'autore prima dell'università. 

Usa la versione `text-embedding-3-small` (di Azure `1`) per creare gli embedding del documento e della domanda. Un **embedding** è un elenco di numeri che rappresentano il significato del testo; FAISS cerca in questi elenchi i passaggi simili. Questo sostituisce l'offerta Cohere ospitata, che verrà ritirata il `embed-v-4-0` e verrà ritirata il **1 giugno 2027**, senza modificare l'esercizio di generazione Mistral.

Distribuisci il modello di embedding nella stessa risorsa Foundry e imposta `AZURE_INFERENCE_EMBEDDINGS_MODEL` sul nome della relativa distribuzione. Esegui di nuovo l'intera cella di recupero per rigenerare **tutti i** vettori del documento e della query e ricostruire l'indice. Anche quando due modelli producono lo stesso numero di valori, i loro vettori non sono intercambiabili. Questa modifica dell'embedding non risolve il blocco relativo al ciclo di vita della generazione Mistral.

Gli esempi chiamano Microsoft Foundry Models usando il `openai` pacchetto Python (`pip install openai`) tramite l'endpoint compatibile con OpenAI della risorsa Foundry `/openai/v1/` . 

Il prompt inviato al modello Mistral include sia le domande sia i blocchi recuperati che sono simili alla domanda. Il modello fornisce quindi una risposta in linguaggio naturale. 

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
Mistral Small è un altro modello della famiglia Mistral, appartenente alla categoria/aziendale premium. Come suggerisce il nome, questo modello è un modello linguistico di piccole dimensioni (SLM). I vantaggi dell'uso di Mistral Small sono: 
- Risparmio sui costi rispetto agli LLM Mistral come Mistral Large e NeMo: prezzo ridotto dell'80%
- Latenza ridotta: risposte più rapide rispetto agli LLM di Mistral
- Flessibilità: può essere distribuito in ambienti diversi con minori restrizioni sulle risorse necessarie. 


Mistral Small è ideale per: 
- Attività basate sul testo, come riepilogo, analisi del sentiment e traduzione. 
- Applicazioni con richieste frequenti, grazie alla sua convenienza 
- Attività di programmazione a bassa latenza, come revisione e suggerimenti sul codice 

> **Blocco relativo al ciclo di vita:** `mistral-small-2503` è stato deprecato il **9 ottobre 2026** e verrà ritirato il **15 febbraio 2027**. Non avviare una nuova distribuzione per questo esercizio. Consulta il [programma di ritiro dei modelli Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); un sostituto deve mantenere l'obiettivo Mistral di questo confronto e disporre di un contratto API verificato.

## Confronto tra Mistral Small e Mistral Large 

Per mostrare le differenze di latenza tra Mistral Small e Large, esegui le celle seguenti. 

Dovresti notare una differenza nei tempi di risposta di 3-5 secondi. Osserva anche la lunghezza e lo stile delle risposte a parità di prompt.  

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

Altre caratteristiche del modello NeMo sono: 

- *Tokenizzazione più efficiente:* Questo modello usa il tokenizer Tekken al posto del più comunemente usato tiktoken. Ciò consente prestazioni migliori con un maggior numero di lingue e con il codice. 

- *Ottimizzazione fine:* Il modello di base è disponibile per l'ottimizzazione fine. Ciò offre maggiore flessibilità per i casi d'uso che potrebbero richiederla. 

- *Chiamata di funzioni:* Mistral ha addestrato NeMo per la chiamata di funzioni, il che significa che il modello può chiedere al tuo codice di eseguire uno strumento. Anche il tuo runtime deve supportare le chiamate agli strumenti. In questa revisione, Foundry Local ha rifiutato una richiesta con uno strumento funzione per la variante CPU di NeMo, quindi verifica prima la tua configurazione.


### Confronto tra tokenizer 

In questo esempio vedremo come Mistral NeMo gestisce la tokenizzazione rispetto a Mistral Large. 

Entrambi gli esempi usano lo stesso prompt. Mistral NeMo ha introdotto il tokenizer Tekken, che richiede meno token rispetto al precedente tokenizer SentencePiece usato dalle versioni precedenti di Mistral Large. Anche Mistral Large 3 ora usa Tekken, quindi dovresti ottenere lo stesso numero di token da entrambi gli esempi. 

> **Nota:** Mistral NeMo non è più disponibile nel catalogo dei modelli di Microsoft Foundry. Gli esempi di tokenizzazione seguenti vengono eseguiti localmente con il `mistral-common` pacchetto, che scarica da Hugging Face il file del tokenizer di ciascun modello; non è quindi necessaria una distribuzione del modello né una chiave API.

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

## Il percorso di apprendimento non finisce qui: continua il viaggio

Dopo aver completato questa lezione, dai un'occhiata alla nostra [raccolta di contenuti didattici sull'IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) per continuare ad approfondire le tue conoscenze sull'IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->