# Tvorba s modelmi Mistral 

## Úvod 

Táto lekcia pokrýva: 
- Preskúmanie rôznych modelov Mistral 
- Pochopenie prípadov použitia a scenárov pre každý model 
- Preskúmanie ukážok kódu, ktoré ukazujú jedinečné vlastnosti každého modelu. 

## Modely Mistral 

V tejto lekcii preskúmame 3 rôzne modely Mistral: 
**Mistral Large**, **Mistral Small** a **Mistral Nemo**. 

Mistral Large a Mistral Small sú dostupné na [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a sú účtované podľa skutočného využitia na váš Azure predplatný. Mistral NeMo už nie je ponúkaný na Foundry, takže táto lekcia používa len jeho tokenizér, ktorý beží lokálne bez API volania.

> **Poznámka:** GitHub Models bol ukončený koncom júla 2026, takže táto lekcia používa Microsoft Foundry Models. Tu sú ďalšie detaily o používaní [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) na prototypovanie s AI modelmi. 


## Mistral Large 3
Mistral Large 3 je aktuálne vlajkový model od Mistral a je navrhnutý pre podnikové využitie. Na Microsoft Foundry je dostupný s ID modelu `Mistral-Large-3`.

> **Poznámka:** Skoršie verzie tejto lekcie používali Mistral Large 2 (`Mistral-large-2407`). Tento model a jeho nástupca `Mistral-large-2411` boli ukončení z Microsoft Foundry, takže ukážky teraz používajú Mistral Large 3.

V porovnaní so skoršími verziami Mistral Large model ponúka
- Väčšie kontextové okno - až do 256k tokenov
- Otvorené váhy pod licenciou Apache 2.0, používajúce zriedkavú architektúru Mixture-of-Experts (MoE)
- Silný výkon v mnohých jazykoch - podporované jazyky zahŕňajú: angličtinu, francúzštinu, nemčinu, španielčinu, taliančinu, portugalčinu, holandčinu, ruštinu, čínštinu, japončinu, kórejčinu, arabčinu a hindčinu.

Vďaka týmto vlastnostiam Mistral Large vyniká v 
- *Retrieval Augmented Generation (RAG)* - vďaka väčšiemu kontextovému oknu
- *Volanie funkcií* - tento model má natívne volanie funkcií, čo umožňuje integráciu s externými nástrojmi a API. Tieto volania môžu prebiehať paralelne alebo postupne po sebe.
- *Generovanie kódu* - model výborne generuje kód v jazykoch Python, Java, TypeScript a C++.

### Príklad RAG s použitím Mistral Large 3 

V tomto príklade používame Mistral Large 3 na spustenie RAG vzoru na textovom dokumente. Otázka je napísaná v kórejčine a pýta sa na autorove aktivity pred vysokou školou. 

Používa model Cohere Embed v4 (`embed-v-4-0`) na vytváranie embeddingov textového dokumentu aj otázky. Pre tento príklad používa Python balík faiss ako vektorové úložisko. 

Ukážky volajú Microsoft Foundry Models cez Python balík `openai` (`pip install openai`) prostredníctvom OpenAI-kompatibilného `/openai/v1/` endpointu Foundry zdroja. 

Prompt odoslaný modelu Mistral obsahuje otázky aj načítané časti, ktoré sú podobné otázke. Model potom poskytne odpoveď v prirodzenom jazyku. 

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
Mistral Small je ďalší model z rodiny Mistral v kategórii prémiových/podnikových modelov. Ako názov naznačuje, ide o Small Language Model (SLM). Výhody používania Mistral Small sú: 
- Úspora nákladov v porovnaní s Mistral LLM ako Mistral Large a NeMo - zníženie ceny o 80%
- Nízka latencia - rýchlejšia odpoveď v porovnaní s Mistral LLM
- Flexibilita - môže byť nasadený v rôznych prostrediach s menšími obmedzeniami na potrebné zdroje. 


Mistral Small je vhodný pre: 
- Úlohy na báze textu ako sumarizácia, sentimentálna analýza a preklad. 
- Aplikácie s častými požiadavkami vďaka jeho nákladovej efektívnosti 
- Úlohy kódu s nízkou latenciou ako kontrola a návrhy kódu 

> **Poznámka:** Pôvodný model `Mistral-small` bol z Microsoft Foundry odstránený. Ukážky používajú `mistral-small-2503` (Mistral Small 3.1). Modely sú postupne ukončované, takže si skontrolujte [plán ukončovania modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) a použite najnovší Mistral Small dostupný vo vašom Foundry katalógu, pokiaľ bol tento ukončený.

## Porovnanie Mistral Small a Mistral Large 

Na zobrazenie rozdielov v latencii medzi Mistral Small a Large spustite nasledujúce bunky. 

Mali by ste vidieť rozdiel v dobách odozvy medzi 3-5 sekundami. Tiež si všimnite dĺžky a štýlu odpovedí na rovnaký prompt.  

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

Mistral NeMo je otvorený model uvoľnený pod licenciou Apache 2.0. 

Je vnímaný ako vylepšenie skoršieho open source LLM od Mistral, Mistral 7B. 

Niektoré ďalšie vlastnosti modelu NeMo sú: 

- *Efektívnejšie tokenizovanie:* Tento model používa tokenizér Tekken namiesto bežnejšieho tiktoken. To umožňuje lepší výkon v rôznych jazykoch a kóde. 

- *Doladenie:* Základný model je dostupný na doladenie. To poskytuje väčšiu flexibilitu pre prípady, kde je doladenie potrebné. 

- *Natívne volanie funkcií* - Rovnako ako Mistral Large, aj tento model bol trénovaný na volanie funkcií. To ho robí jedinečným ako jeden z prvých open source modelov s touto vlastnosťou. 


### Porovnanie tokenizérov 

V tejto ukážke uvidíme, ako Mistral NeMo spracováva tokenizáciu v porovnaní s Mistral Large. 

Obe ukážky používajú rovnaký prompt. Mistral NeMo predstavil Tekken tokenizér, ktorý potrebuje menej tokenov ako starší SentencePiece tokenizér používaný skoršími verziami Mistral Large. Mistral Large 3 teraz používa tiež Tekken, takže by ste mali vidieť, že obe ukážky vrátia rovnaký počet tokenov. 

> **Poznámka:** Mistral NeMo už nie je ponúkaný v katalógu modelov Microsoft Foundry. Ukážky tokenizéra nižšie bežia lokálne s balíkom `mistral-common`, ktorý sťahuje tokenizér súborov každého modelu z Hugging Face, takže nepotrebujú nasadenie modelu ani API kľúč.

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

## Učenie tu nekončí, pokračujte v ceste

Po dokončení tejto lekcie si pozrite našu [kolekciu učenia o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby ste pokračovali v zdokonaľovaní svojich znalostí o generatívnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->