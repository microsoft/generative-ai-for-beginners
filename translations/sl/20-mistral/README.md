# Gradnja z modeli Mistral 

## Uvod 

V tej lekciji bomo obravnavali: 
- Raziskovanje različnih modelov Mistral 
- Razumevanje primerov uporabe in scenarijev za vsak model 
- Raziskovanje vzorcev kode, ki prikazujejo edinstvene funkcije vsakega modela. 

## Modeli Mistral 

V tej lekciji bomo raziskali 3 različne modele Mistral: 
**Mistral Large**, **Mistral Small** in **Mistral Nemo**. 

Mistral Large in Mistral Small sta na voljo v storitvi [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) in se obračunavata sproti v okviru vaše naročnine Azure. Mistral NeMo v storitvi Foundry ni več na voljo, zato ta lekcija uporablja samo njegov tokenizer, ki deluje lokalno brez klica API-ja.

> **Opomba:** GitHub Models je bil umaknjen konec julija 2026, zato ta lekcija uporablja Microsoft Foundry Models. Tukaj najdete več podrobnosti o uporabi [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) za izdelavo prototipov z modeli umetne inteligence. 


## Mistral Large 3
Mistral Large 3 je trenutno vodilni model podjetja Mistral in je zasnovan za poslovno uporabo. V storitvi Microsoft Foundry je na voljo z ID-jem modela `Mistral-Large-3`.

> **Opomba:** V prejšnjih različicah te lekcije je bil uporabljen Mistral Large 2 (`Mistral-large-2407`). Ta model in njegov naslednik `Mistral-large-2411` sta bila umaknjena iz storitve Microsoft Foundry, zato vzorci zdaj uporabljajo Mistral Large 3.

V primerjavi s prejšnjimi različicami Mistral Large model ponuja
-  večje kontekstno okno – do 256k žetonov
-  odprte uteži pod licenco Apache 2.0 z arhitekturo redke mešanice strokovnjakov (MoE)
-  zmogljivo večjezično delovanje – med podprtimi jeziki so angleščina, francoščina, nemščina, španščina, italijanščina, portugalščina, nizozemščina, ruščina, kitajščina, japonščina, korejščina, arabščina in hindijščina.

Zaradi teh funkcij je Mistral Large odličen za 
- *generiranje, podprto z iskanjem (RAG)* – zaradi večjega kontekstnega okna
- *klicanje funkcij* – ta model ima vgrajeno podporo za klicanje funkcij, kar omogoča integracijo z zunanjimi orodji in API-ji. Te klice je mogoče izvesti vzporedno ali enega za drugim v zaporednem vrstnem redu. 
- *generiranje kode* – ta model je odličen pri generiranju kode v jezikih Python, Java, TypeScript in C++. 

### Primer RAG z modelom Mistral Large 3 

V tem primeru uporabljamo Mistral Large 3 za izvedbo vzorca RAG nad besedilnim dokumentom. Vprašanje je zapisano v korejščini in sprašuje o avtorjevih dejavnostih pred študijem na fakulteti. 

Za ustvarjanje vektorskih predstavitev besedilnega dokumenta in vprašanja uporablja model Cohere Embed v4 (`embed-v-4-0`). V tem vzorcu kot vektorsko zbirko uporablja paket Python faiss. 

Vzorci kličejo Microsoft Foundry Models s paketom Python `openai` (`pip install openai`) prek končne točke `/openai/v1/` vira Foundry, združljive z OpenAI. 

Poziv, poslan modelu Mistral, vključuje tako vprašanja kot pridobljene odlomke, ki so podobni vprašanju. Model nato poda odgovor v naravnem jeziku. 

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
Mistral Small je še en model iz družine modelov Mistral v kategoriji premium/za podjetja. Kot pove že ime, je ta model majhen jezikovni model (SLM). Prednosti uporabe modela Mistral Small so: 
- prihranek pri stroških v primerjavi z velikimi jezikovnimi modeli Mistral, kot sta Mistral Large in NeMo – 80-odstotno znižanje cene
- nizka zakasnitev – hitrejši odziv v primerjavi z velikimi jezikovnimi modeli Mistral
- prilagodljivost – mogoče ga je uvesti v različnih okoljih z manj omejitvami glede zahtevanih virov. 


Mistral Small je odličen za: 
- besedilna opravila, kot so povzemanje, analiza sentimenta in prevajanje. 
- aplikacije, v katerih se zaradi stroškovne učinkovitosti pogosto pošiljajo zahteve 
- programska opravila z nizko zakasnitvijo, kot sta pregledovanje kode in predlaganje kode 

> **Opomba:** Prvotni model `Mistral-small` je bil umaknjen iz storitve Microsoft Foundry. Vzorci uporabljajo `mistral-small-2503` (Mistral Small 3.1). Modele sčasoma umaknejo, zato preverite [urnik umika modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) in uporabite najnovejši model Mistral Small, ki je na voljo v vašem katalogu Foundry, če je bil ta umaknjen.

## Primerjava modelov Mistral Small in Mistral Large 

Če želite prikazati razlike v zakasnitvi med modeloma Mistral Small in Large, zaženite spodnje celice. 

Opaziti bi morali razliko v odzivnem času od 3 do 5 sekund. Bodite pozorni tudi na dolžino in slog odgovorov pri istem pozivu.  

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

Mistral NeMo je odprti model, izdan pod licenco Apache 2.0. 

Velja za nadgradnjo prejšnjega odprtokodnega velikega jezikovnega modela podjetja Mistral, Mistral 7B. 

Nekatere druge funkcije modela NeMo so: 

- *učinkovitejša tokenizacija:* ta model uporablja tokenizer Tekken namesto pogosteje uporabljenega tiktoken. To omogoča boljše delovanje pri več jezikih in kodi. 

- *dodatno učenje:* osnovni model je na voljo za dodatno učenje. To omogoča večjo prilagodljivost pri primerih uporabe, kjer je dodatno učenje morda potrebno. 

- *vgrajeno klicanje funkcij* – tako kot Mistral Large je bil tudi ta model naučen za klicanje funkcij. Zaradi tega je edinstven, saj je eden prvih odprtokodnih modelov s to zmožnostjo. 


### Primerjava tokenizerjev 

V tem vzorcu bomo preverili, kako Mistral NeMo obravnava tokenizacijo v primerjavi z modelom Mistral Large. 

Oba vzorca uporabljata isti poziv. Mistral NeMo je predstavil tokenizer Tekken, ki potrebuje manj žetonov kot starejši tokenizer SentencePiece, uporabljen v prejšnjih različicah Mistral Large. Mistral Large 3 zdaj uporablja tudi Tekken, zato bi morala oba vzorca vrniti enako število žetonov. 

> **Opomba:** Mistral NeMo ni več na voljo v katalogu modelov Microsoft Foundry. Spodnji vzorci tokenizerja se izvajajo lokalno s paketom `mistral-common`, ki prenese datoteko tokenizerja vsakega modela s Hugging Face, zato ne potrebujejo uvedbe modela ali ključa API.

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

## Učenje se tu ne konča; nadaljujte svojo pot

Ko končate to lekcijo, obiščite našo [zbirko za učenje generativne umetne inteligence](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej nadgrajujte svoje znanje o generativni umetni inteligenci!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->