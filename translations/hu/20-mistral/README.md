# Fejlesztés Mistral modellekkel 

## Bevezetés 

Ebben a leckében a következőket vesszük át: 
- A különböző Mistral modellek megismerése 
- Az egyes modellek felhasználási eseteinek és forgatókönyveinek megértése 
- Az egyes modellek egyedi jellemzőit bemutató kódminták megismerése. 

## A Mistral modellek 

Ebben a leckében 3 különböző Mistral modellt mutatunk be: 
**Mistral Large**, **Mistral Small** és **Mistral Nemo**. 

A Mistral Large és a Mistral Small a [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kínálatában érhető el, a használatukért pedig utólag, az Azure-előfizetésed terhére kell fizetni. A Mistral NeMo már nem érhető el a Foundryban, ezért ebben a leckében csak a tokenizálóját használjuk, amely helyben fut, API-hívás nélkül.

> **Note:** A GitHub Modelst 2026. július végén megszüntették, ezért ez a lecke a Microsoft Foundry Modelst használja. További részleteket a [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) használatáról és az AI-modellekkel való prototípus-készítésről itt találsz. 


## Mistral Large 3
A Mistral Large 3 jelenleg a Mistral zászlóshajómodellje, amelyet vállalati használatra terveztek. A Microsoft Foundryban a `Mistral-Large-3` modellazonosítóval érhető el.

> **Note:** A lecke korábbi verziói a Mistral Large 2-t (`Mistral-large-2407`) használták. Ezt a modellt és utódját, a `Mistral-large-2411` modellt is kivezették a Microsoft Foundryból, ezért a minták most a Mistral Large 3-at használják.

A korábbi Mistral Large verziókhoz képest a modell a következőket kínálja:
-  Nagyobb kontextusablak – akár 256 ezer token
-  Nyílt súlyok az Apache 2.0 licenc alatt, ritka szakértőkeverék- (MoE-) architektúrával
-  Erős többnyelvű teljesítmény – a támogatott nyelvek közé tartozik az angol, a francia, a német, a spanyol, az olasz, a portugál, a holland, az orosz, a kínai, a japán, a koreai, az arab és a hindi.

Ezekkel a funkciókkal a Mistral Large kiválóan alkalmas a következőkre: 
- *Visszakereséssel kiegészített generálás (RAG)* – a nagyobb kontextusablaknak köszönhetően
- *Függvényhívás* – ez a modell natív függvényhívási képességgel rendelkezik, amely lehetővé teszi a külső eszközökkel és API-kkal való integrációt. Ezek a hívások párhuzamosan vagy egymás után, sorrendben is végrehajthatók. 
- *Kódgenerálás* – ez a modell kiválóan teljesít Python-, Java-, TypeScript- és C++-kód generálásában. 

### RAG-példa a Mistral Large 3 használatával 

Ebben a példában a Mistral Large 3 segítségével alkalmazunk RAG-mintát egy szöveges dokumentumon. A kérdés koreaiul van megfogalmazva, és a szerző főiskola előtti tevékenységeiről kérdez. 

A Cohere Embed v4 modellt (`embed-v-4-0`) használja a szöveges dokumentum és a kérdés beágyazásainak létrehozásához. Ez a minta a faiss Python-csomagot használja vektortárolóként. 

A minták a Microsoft Foundry Models szolgáltatást a `openai` Python-csomaggal (`pip install openai`) hívják meg, a Foundry-erőforrás OpenAI-kompatibilis `/openai/v1/` végpontján keresztül. 

A Mistral modellnek küldött prompt egyaránt tartalmazza a kérdéseket és a kérdéshez hasonló, visszakeresett szövegrészeket. A modell ezután természetes nyelvű választ ad. 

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
A Mistral Small a Mistral modellek családjának egy másik modellje, amely a prémium/vállalati kategóriába tartozik. Ahogy a neve is sugallja, ez a modell egy kis nyelvi modell (SLM). A Mistral Small használatának előnyei a következők: 
- Költségmegtakarítás a Mistral Large-hoz és a NeMo-hoz hasonló Mistral LLM-ekhez képest – 80%-os árcsökkenés
- Alacsony késleltetés – gyorsabb válaszadás a Mistral LLM-jeihez képest
- Rugalmas – kevesebb erőforrás-korlátozás mellett, különböző környezetekben telepíthető. 


A Mistral Small kiválóan alkalmas a következőkre: 
- Szöveges feladatok, például összefoglalás, hangulatelemzés és fordítás. 
- Olyan alkalmazások, amelyekben gyakran érkeznek kérések, köszönhetően a költséghatékonyságának 
- Alacsony késleltetést igénylő kódolási feladatok, például kódellenőrzés és kódjavaslatok 

> **Note:** Az eredeti `Mistral-small` modellt kivezették a Microsoft Foundryból. A minták a `mistral-small-2503` modellt (Mistral Small 3.1) használják. A modelleket idővel kivezetik, ezért ellenőrizd a [Foundry modellkivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), és használd a Foundry-katalógusodban elérhető legújabb Mistral Small modellt, ha ezt már kivezették.

## A Mistral Small és a Mistral Large összehasonlítása 

A Mistral Small és a Large késleltetése közötti különbségek bemutatásához futtasd az alábbi cellákat. 

A válaszidők között 3–5 másodperces különbséget kell tapasztalnod. Figyeld meg a válaszok hosszát és stílusát is ugyanarra a promptra.  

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

A Mistral NeMo egy Apache 2.0 licenc alatt kiadott nyílt modell. 

A Mistral korábbi nyílt forráskódú LLM-jének, a Mistral 7B-nek a továbbfejlesztett változataként tartják számon. 

A NeMo modell további jellemzői: 

- *Hatékonyabb tokenizálás:* Ez a modell a gyakrabban használt tiktoken helyett a Tekken tokenizálót használja. Ez jobb teljesítményt tesz lehetővé több nyelv és kód esetében. 

- *Finomhangolás:* Az alapmodell finomhangolásra is elérhető. Ez nagyobb rugalmasságot biztosít azokhoz a felhasználási esetekhez, amelyekben finomhangolásra lehet szükség. 

- *Natív függvényhívás* – a Mistral Large-hoz hasonlóan ezt a modellt is függvényhívásra tanították. Ez különlegessé teszi, hiszen az első nyílt forráskódú modellek egyike, amely erre képes. 


### Tokenizálók összehasonlítása 

Ebben a példában azt vizsgáljuk meg, hogyan kezeli a Mistral NeMo a tokenizálást a Mistral Large-hoz képest. 

Mindkét minta ugyanazt a promptot használja. A Mistral NeMo bevezette a Tekken tokenizálót, amely kevesebb tokent igényel, mint a korábbi Mistral Large verziókban használt régebbi SentencePiece tokenizáló. A Mistral Large 3 már szintén a Tekken tokenizálót használja, ezért mindkét mintának ugyanannyi tokent kell visszaadnia. 

> **Note:** A Mistral NeMo már nem érhető el a Microsoft Foundry modellkatalógusában. Az alábbi tokenizálóminták helyben futnak a `mistral-common` csomaggal, amely letölti az egyes modellek tokenizálófájlját a Hugging Face-ről, így nincs szükség modelltelepítésre vagy API-kulcsra.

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

## A tanulás itt nem ér véget, folytasd az utat

A lecke befejezése után látogass el a [Generatív MI-tanulási gyűjteményünkhöz](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), hogy tovább gyarapítsd a generatív MI-vel kapcsolatos ismereteidet!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->