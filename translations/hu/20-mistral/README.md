# Fejlesztés Mistral-modellekkel 

## Bevezetés 

Ebben a leckében a következőkkel foglalkozunk: 
- A különböző Mistral-modellek felfedezése 
- Az egyes modellek használati eseteinek és alkalmazási helyzeteinek megismerése 
- Az egyes modellek egyedi funkcióit bemutató kódminták áttekintése. 

## A Mistral-modellek 

Ebben a leckében 3 különböző Mistral-modellt vizsgálunk meg: 
**Mistral Large**, **Mistral Small** és **Mistral Nemo**. 

Az alábbi, üzemeltetett Mistral-feladatok csak életciklus-frissítés után használhatók a hat hónapos felülvizsgálati időszak során. A 2026. december 11-i állapot szerint **2026. december 11.**, `Mistral-Large-3` előzetes verzióban érhető el, közzétett kivezetési dátum nélkül, míg `mistral-small-2503` már elavult, és kivezetésére ekkor kerül sor: **2027. február 15.**. Nézd meg a [szolgáltatói életciklus-felülvizsgálatot](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) az éles üzembe állítás előtt.

A generálási modellre vonatkozó választási lehetőségek változatlanok maradnak, amíg nem igazoljuk egy kompatibilis Mistral-modell helyettesítőként való használhatóságát. A Small modellhez javasolt helyettesítő `mistralai-mistral-small-4-119b-2603`, felügyelt számítási erőforrásokat használ. A [felügyelt számítási útmutató](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) ugyanazt a `/openai/v1/` kérésformát dokumentálja, a kérésekben azonban a következőt kell használni: **telepítés neve**, a katalógusbeli modellazonosító helyett. Ez a közös API-formátum nem igazolja, hogy ennél a modellnél milyen mintavételezési viselkedésre vagy támogatásra számíthatunk **2027. június 11.**.

Az üzemeltetett feladat használatának engedélyezéséhez egy karbantartónak jóvá kell hagynia egy Mistral-modellt/verziót és futásidejű sablont, a felügyelt számítási erőforrások gyorsítókvótáját, egy következtetési költségkeretet, valamint az adott üzemeltetési módra vonatkozó életciklus-bizonyítékokat. A felügyelt számítási szolgáltatás a lefoglalt gyorsítók után számláz, és a tartalomszűrés tekintetében más felelősségi körökkel jár, mint a jelenlegi üzemeltetett szolgáltatás; ne rendeld hozzá csak azért, hogy működjön a régi modellnév. `mistral-large-4-latest` az ellenőrzött ütemezés szerint szintén előzetes verzióban van, így nem tekinthető dokumentált, hat hónapon át elérhető alternatívának. A helyi NeMo/Large tokenizerrel kapcsolatos feladatok különállóak: egy üzemeltetett szolgáltatás kivezetése nem jelenti a letöltött tokenizerfájlok kivezetését.

A Foundry Local katalógusa tartalmazza a következőt: `mistral-nemo-12b-instruct`. 2026. december 11-én
letöltöttük a CPU-változatát, `mistral-nemo-12b-instruct-generic-cpu:1` (nagyjából
7 GB)méretben, és teszteltük a Foundry Local CLI 0.14.0 és a 2.4.1-es futásidejű csomag használatával. Válaszolt egy rövid kérdésre, és lefordított egy kifejezést spanyolra. Egy olyan kérés, amely
egy függvényeszközt ajánlott fel a modellnek, kiszolgálóhibával végződött, ezért ebben a kiadásban ne hagyatkozz a
helyi eszközhívásra ennél a változatnál. Ezek a rövid ellenőrzések nem
igazolják a Large és a
Small/összehasonlítást vagy a teljes keresési feladat működését. A
[helyi kompatibilitási mátrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
külön kezeli ezeket a képességbeli és életciklusbeli korlátozásokat.

> **Megjegyzés:** A GitHub Models 2026. július végén megszűnt, ezért ez a lecke a Microsoft Foundry Models szolgáltatást használja. További részletek arról, hogyan használhatod a [Microsoft Foundry Models szolgáltatást](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) AI-modellekkel való prototípus-készítéshez. 


## Mistral Large 3
A Mistral Large 3 jelenleg a Mistral zászlóshajómodellje, amelyet vállalati használatra terveztek. A Microsoft Foundry szolgáltatásban a modellazonosítóval érhető el: `Mistral-Large-3`.

> **Megjegyzés:** A lecke korábbi változatai a Mistral Large 2-t használták (`Mistral-large-2407`). Ezt a modellt és az utódját `Mistral-large-2411` kivezették a Microsoft Foundry szolgáltatásból, ezért a példák most a Mistral Large 3-at használják.

A korábbi Mistral Large-verziókhoz képest a modell a következőket kínálja:
-  Nagyobb kontextusablak – akár 256 ezer token
-  Nyílt súlyok az Apache 2.0 licenc alatt, ritka szakértőkeverék-architektúrával (MoE) architektúra
-  Erős többnyelvű teljesítmény – a támogatott nyelvek közé tartozik az angol, a francia, a német, a spanyol, az olasz, a portugál, a holland, az orosz, a kínai, a japán, a koreai, az arab és a hindi.

Ezeknek a funkcióknak köszönhetően a Mistral Large kiválóan alkalmas a következőkre: 
- *Kereséssel kiegészített generálás (RAG)* – a nagyobb kontextusablak miatt
- *Függvényhívás* – a modell natív függvényhívást támogat, amely külső eszközök és API-k integrációját teszi lehetővé. Ezek a hívások párhuzamosan vagy egymás után, sorrendben is végrehajthatók. 
- *Kódgenerálás* – a modell kiválóan teljesít Python-, Java-, TypeScript- és C++-kód generálásában. 

### RAG-példa a Mistral Large 3 használatával 

Ebben a példában a Mistral Large 3 segítségével alkalmazunk RAG-mintát egy szöveges dokumentumon. A kérdés koreai nyelven íródott, és a szerző főiskola előtti tevékenységeiről kérdez. 

A rendszer a következőt használja: `text-embedding-3-small` (Azure-verziót `1`) a dokumentum és a kérdés beágyazásainak létrehozásához. A **beágyazás** a szöveg jelentését reprezentáló számok listája; a FAISS ezek között keres hasonló szövegrészleteket. Ez váltja fel az üzemeltetett Cohere `embed-v-4-0` szolgáltatást, amelyet kivezetnek **2027. június 1-jén**, anélkül, hogy ez megváltoztatná a Mistral-generálási feladatot.

Telepítsd a beágyazási modellt ugyanabba a Foundry-erőforrásba, és állítsd be a következőt: `AZURE_INFERENCE_EMBEDDINGS_MODEL` a telepítés nevére. Futtasd újra a teljes keresési cellát a következők újbóli létrehozásához: **az összes** dokumentum- és lekérdezésvektor, valamint az index újjáépítéséhez. Még ha két modell ugyanannyi értéket is állít elő, a vektoraik nem felcserélhetők. Ez a beágyazási módosítás nem oldja meg a Mistral-generálás életciklusbeli akadályát.

A minták a Microsoft Foundry Models szolgáltatást hívják a következőn keresztül: `openai` Python-csomag (`pip install openai`) a Foundry-erőforrás OpenAI-kompatibilis `/openai/v1/` végpontja. 

A Mistral-modellnek küldött prompt a kérdéseket és a kérdéshez hasonló, visszakeresett szövegrészleteket is tartalmazza. A modell természetes nyelvű választ ad. 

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
A Mistral Small a Mistral modellcsalád másik modellje, amely a prémium/vállalati kategóriába tartozik. Nevéhez híven ez egy kis nyelvi modell (SLM). A Mistral Small használatának előnyei: 
- Költséghatékonyabb, mint a Mistral Large és a NeMo típusú Mistral LLM-ek – 80%-kal alacsonyabb ár
- Alacsony késleltetés – gyorsabb válasz, mint a Mistral LLM-jei esetében
- Rugalmas – kevesebb erőforrás-korlátozással telepíthető különböző környezetekben. 


A Mistral Small kiválóan alkalmas a következőkre: 
- Szöveges feladatok, például összefoglalás, hangulatelemzés és fordítás. 
- Gyakori kéréseket kezelő alkalmazások a költséghatékonysága miatt 
- Alacsony késleltetésű kódolási feladatok, például kódellenőrzés és kódjavaslatok 

> **Életciklusbeli akadály:** `mistral-small-2503` elavulttá vált ekkor: **2026. október 9.** és kivezetésére ekkor kerül sor: **2027. február 15.**. Ne indíts új telepítést ehhez a feladathoz. Ellenőrizd a [Foundry-modellek kivezetési ütemezését](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); a helyettesítőnek meg kell őriznie az összehasonlítás Mistral-célját, és igazolt API-szerződéssel kell rendelkeznie.

## A Mistral Small és a Mistral Large összehasonlítása 

A Mistral Small és a Large közötti késleltetési különbség bemutatásához futtasd az alábbi cellákat. 

A válaszidők között 3–5 másodperces különbséget kell látnod. Figyeld meg a válaszok hosszát és stílusát is ugyanarra a promptra.  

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

A Mistral NeMo az Apache 2.0 licenc alatt kiadott nyílt modell. 

A Mistral korábbi nyílt forráskódú LLM-je, a Mistral 7B továbbfejlesztett változatának tekintik. 

A NeMo modell további jellemzői: 

- *Hatékonyabb tokenizálás:* A modell a gyakrabban használt tiktoken helyett a Tekken tokenizert használja. Ez több nyelven és kóddal is jobb teljesítményt tesz lehetővé. 

- *Finomhangolás:* Az alapmodell finomhangolható. Ez nagyobb rugalmasságot biztosít azokban az esetekben, amikor finomhangolásra lehet szükség. 

- *Függvényhívás:* A Mistral függvényhívásra tanította be a NeMo modellt, így a modell utasíthatja a kódodat egy eszköz futtatására. A futtatókörnyezetnek is támogatnia kell az eszközhívásokat. Ebben a felülvizsgálatban a Foundry Local elutasította a NeMo CPU-változatának függvényeszközre irányuló kérését, ezért először teszteld a saját beállításaidat.


### A tokenizerek összehasonlítása 

Ebben a példában azt vizsgáljuk meg, hogyan kezeli a Mistral NeMo a tokenizálást a Mistral Large-hoz képest. 

Mindkét minta ugyanazt a promptot használja. A Mistral NeMo a Tekken tokenizert vezette be, amely kevesebb tokent igényel, mint a Mistral Large korábbi verzióiban használt régebbi SentencePiece tokenizer. A Mistral Large 3 már szintén a Tekken tokenizert használja, ezért mindkét mintának ugyanannyi tokent kell eredményeznie. 

> **Megjegyzés:** A Mistral NeMo már nem érhető el a Microsoft Foundry modellkatalógusában. Az alábbi tokenizer-minták helyben, a következő csomaggal futnak: `mistral-common` amely letölti az egyes modellek tokenizerfájlját a Hugging Face-ről, így nincs szükség modelltelepítésre vagy API-kulcsra.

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

A lecke elvégzése után nézd meg a következőt: [Generatív AI-tanulási gyűjtemény](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) hogy tovább bővítsd a generatív AI-val kapcsolatos tudásodat!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->