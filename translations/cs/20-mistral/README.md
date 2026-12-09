# Tvorba s modely Mistral 

## Úvod 

V této lekci se budeme věnovat: 
- Prozkoumání různých modelů Mistral 
- Porozumění případům použití a scénářům pro jednotlivé modely 
- Prozkoumání ukázek kódu, které představují jedinečné funkce jednotlivých modelů. 

## Modely Mistral 

V této lekci prozkoumáme 3 různé modely Mistral: 
**Mistral Large**, **Mistral Small** a **Mistral Nemo**. 

Modely Mistral Large a Mistral Small jsou dostupné v nabídce [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a účtují se průběžně podle využití v rámci vašeho předplatného Azure. Mistral NeMo už ve Foundry není nabízen, takže tato lekce používá pouze jeho tokenizer, který běží lokálně bez volání rozhraní API.

> **Note:** GitHub Models byl na konci července 2026 vyřazen, proto tato lekce používá Microsoft Foundry Models. Další informace o používání [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) k vytváření prototypů s modely AI. 


## Mistral Large 3
Mistral Large 3 je v současnosti vlajkovým modelem společnosti Mistral a je určen pro podnikové použití. V Microsoft Foundry je dostupný s ID modelu `Mistral-Large-3`.

> **Note:** Dřívější verze této lekce používaly Mistral Large 2 (`Mistral-large-2407`). Tento model i jeho nástupce `Mistral-large-2411` byly z Microsoft Foundry vyřazeny, takže ukázky nyní používají Mistral Large 3.

Ve srovnání s dřívějšími verzemi Mistral Large model nabízí
-  Větší kontextové okno – až 256k tokenů
-  Otevřené váhy pod licencí Apache 2.0 a architekturu řídké směsi expertů (MoE)
-  Silný vícejazyčný výkon – podporované jazyky zahrnují: angličtinu, francouzštinu, němčinu, španělštinu, italštinu, portugalštinu, nizozemštinu, ruštinu, čínštinu, japonštinu, korejštinu, arabštinu a hindštinu.

Díky těmto funkcím vyniká Mistral Large v následujících oblastech: 
- *Generování s rozšířeným vyhledáváním (RAG)* – díky většímu kontextovému oknu
- *Volání funkcí* – tento model má nativní podporu volání funkcí, která umožňuje integraci s externími nástroji a rozhraními API. Tato volání lze provádět souběžně nebo postupně, jedno po druhém. 
- *Generování kódu* – tento model vyniká při generování kódu v jazycích Python, Java, TypeScript a C++. 

### Příklad RAG s použitím Mistral Large 3 

V tomto příkladu používáme Mistral Large 3 k provedení vzoru RAG nad textovým dokumentem. Otázka je napsána korejsky a ptá se na autorovy aktivity před nástupem na vysokou školu. 

K vytváření vektorových reprezentací textového dokumentu i otázky používá model Cohere Embed v4 (`embed-v-4-0`). Tato ukázka používá jako vektorové úložiště balíček Pythonu faiss. 

Ukázky volají Microsoft Foundry Models pomocí balíčku Pythonu `openai` (`pip install openai`) prostřednictvím koncového bodu `/openai/v1/` kompatibilního s OpenAI v prostředku Foundry. 

Výzva odeslaná modelu Mistral obsahuje otázky i načtené části textu, které jsou otázce podobné. Model poté poskytne odpověď v přirozeném jazyce. 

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
Mistral Small je dalším modelem z rodiny modelů Mistral v prémiové/podnikové kategorii. Jak název napovídá, jde o malý jazykový model (SLM). Výhody používání Mistral Small jsou následující: 
- Nižší náklady ve srovnání s velkými jazykovými modely Mistral, jako jsou Mistral Large a NeMo – cena je o 80 % nižší
- Nízká latence – rychlejší odpovědi ve srovnání s velkými jazykovými modely Mistral
- Flexibilita – lze nasadit v různých prostředích s menšími omezeními na požadované prostředky. 


Mistral Small se skvěle hodí pro: 
- Textové úlohy, jako je sumarizace, analýza sentimentu a překlad. 
- Aplikace s častými požadavky díky své cenové efektivitě 
- Úlohy s kódem citlivé na latenci, jako jsou revize a návrhy kódu 

> **Note:** Původní model `Mistral-small` byl z Microsoft Foundry vyřazen. Ukázky používají `mistral-small-2503` (Mistral Small 3.1). Modely se postupem času vyřazují, proto si ověřte [harmonogram vyřazování modelů Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) a použijte nejnovější model Mistral Small dostupný ve vašem katalogu Foundry, pokud byl tento model vyřazen.

## Porovnání modelů Mistral Small a Mistral Large 

Chcete-li ukázat rozdíly v latenci mezi modely Mistral Small a Large, spusťte následující buňky. 

Měli byste zaznamenat rozdíl v době odezvy 3–5 sekund. Všímejte si také délky a stylu odpovědí na stejnou výzvu.  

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

Mistral NeMo je otevřený model vydaný pod licencí Apache 2.0. 

Je považován za vylepšení dřívějšího open source velkého jazykového modelu od Mistral, Mistral 7B. 

Mezi další funkce modelu NeMo patří: 

- *Efektivnější tokenizace:* Tento model používá tokenizer Tekken namísto běžněji používaného tiktoken. Díky tomu dosahuje lepšího výkonu ve větším počtu jazyků a při práci s kódem. 

- *Doladění:* Základní model je k dispozici pro doladění. To poskytuje větší flexibilitu pro případy použití, které doladění mohou vyžadovat. 

- *Nativní volání funkcí* – stejně jako Mistral Large byl i tento model trénován na volání funkcí. Díky tomu je jedinečný jako jeden z prvních open source modelů, které tuto schopnost nabízejí. 


### Porovnání tokenizerů 

V této ukázce se podíváme, jak Mistral NeMo zpracovává tokenizaci ve srovnání s Mistral Large. 

Obě ukázky používají stejnou výzvu. Mistral NeMo představil tokenizer Tekken, který potřebuje méně tokenů než starší tokenizer SentencePiece používaný v dřívějších verzích Mistral Large. Mistral Large 3 nyní také používá Tekken, takže by obě ukázky měly vrátit stejný počet tokenů. 

> **Note:** Mistral NeMo už není nabízen v katalogu modelů Microsoft Foundry. Níže uvedené ukázky tokenizeru běží lokálně pomocí balíčku `mistral-common`, který stahuje soubor tokenizeru každého modelu z Hugging Face, takže nevyžadují nasazení modelu ani klíč API.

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

## Učení zde nekončí, pokračujte dál

Po dokončení této lekce navštivte naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->