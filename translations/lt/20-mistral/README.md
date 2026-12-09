# Kurimas su Mistral modeliais

## Įvadas

Šioje pamokoje aptarsime:
- Skirtingų Mistral modelių tyrinėjimą
- Kiekvieno modelio naudojimo atvejų ir scenarijų supratimą
- Kodo pavyzdžių tyrinėjimą, kurie atskleidžia kiekvieno modelio unikalius bruožus.

## Mistral modeliai

Šioje pamokoje išnagrinėsime 3 skirtingus Mistral modelius:
**Mistral Large**, **Mistral Small** ir **Mistral NeMo**.

Mistral Large ir Mistral Small yra prieinami [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ir yra apmokestinami pagal faktinį naudojimą jūsų Azure prenumeratai. Mistral NeMo nebėra siūlomas Foundry, todėl ši pamoka naudoja tik jo ženklinimo įrankį, kuris veikia lokaliai be API kvietimo.

> **Pastaba:** GitHub Models buvo nutrauktas 2026 m. liepos pabaigoje, todėl ši pamoka naudoja Microsoft Foundry Models. Čia pateikiamos išsamios instrukcijos, kaip naudoti [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) dirbant su AI modeliais.


## Mistral Large 3
Mistral Large 3 šiuo metu yra pagrindinis Mistral modelis ir yra sukurtas verslo naudojimui. Microsoft Foundry jį galima rasti modelio ID `Mistral-Large-3` pavadinimu.

> **Pastaba:** Ankstesnės šios pamokos versijos naudojo Mistral Large 2 (`Mistral-large-2407`). Šis modelis ir jo įpėdinis `Mistral-large-2411` buvo nutraukti iš Microsoft Foundry, todėl pavyzdžiai dabar naudoja Mistral Large 3.

Palyginti su ankstesnėmis Mistral Large versijomis, modelis siūlo:
- Didesnę konteksto sritį – iki 256 tūkstančių žetonų
- Atvirus svorius pagal Apache 2.0 licenciją, naudojant sparsų Mixture-of-Experts (MoE) architektūrą
- Stiprią daugiakalbystės palaikymą – kalbos apima: anglų, prancūzų, vokiečių, ispanų, italų, portugalų, olandų, rusų, kinų, japonų, korėjiečių, arabų ir hindi.

Su šiomis savybėmis, Mistral Large ypač tinka:
- *Paieškos palaikon AI generavimui (RAG)* – dėl didesnės konteksto srities
- *Funkcijų kvietimui* – šis modelis turi natyvų funkcijų kvietimą, leidžiantį integruoti su išoriniais įrankiais ir API. Kvietimai gali būti atliekami lygiagrečiai arba sekančiai.
- *Kodo generavimui* – šis modelis puikiai generuoja Python, Java, TypeScript ir C++ kalbų kodą.

### RAG pavyzdys naudojant Mistral Large 3

Šiame pavyzdyje naudojame Mistral Large 3, kad įvykdytume RAG modelį teksto dokumentui. Klausimas parašytas korėjiečių kalba ir klausia apie autoriaus veiklas prieš kolegiją.

Naudojamas Cohere Embed v4 modelis (`embed-v-4-0`), kuris sukuria įterpimus tiek dokumentui, tiek klausimui. Šiame pavyzdyje kaip vektorinė saugykla naudojama faiss Python paketo funkcija.

Pavyzdžiai kviečia Microsoft Foundry Models per `openai` Python paketą (`pip install openai`) per Foundry išteklių OpenAI suderinamą `/openai/v1/` galinį tašką.

Mistral modeliui siunčiamas prašymas apima tiek klausimus, tiek rastus panašius su klausimu įrašus. Modelis tada pateikia natūralios kalbos atsakymą.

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
Mistral Small yra dar vienas Mistral modelių šeimos modelis, esantis premier/enterprise kategorijoje. Kaip rodo pavadinimas, tai Mažo kalbos modelio (SLM) klasė. Mistral Small privalumai yra:
- Kaina – taupoma daug, palyginti su Mistral didelio masto LLM, pvz., Mistral Large ir NeMo – kainos sumažėjimas 80%
- Mažas vėlavimas – greitesnė reakcija, palyginti su Mistral LLM
- Lankstus – gali būti diegiamas įvairiose aplinkose, reikalaujant mažiau resursų


Mistral Small puikiai tinka:
- Teksto pagrindu atliekamoms užduotims, tokioms kaip santrauka, nuotaikų analizė ir vertimas.
- Programėlėms, kur dažnai užklausos daromos dėl jos kašto efektyvumo
- Žemo vėlavimo kodų užduotims, tokioms kaip peržiūra ir kodo pasiūlymai

> **Pastaba:** Originalus `Mistral-small` modelis buvo nutrauktas Microsoft Foundry. Pavyzdžiai naudoja `mistral-small-2503` (Mistral Small 3.1). Modeliai yra palaipsniui nutraukiami, todėl peržiūrėkite [Foundry modelių nutraukimo grafiką](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ir naudokite naujausią Mistral Small modelį savo Foundry kataloge, jei šis jau nutrauktas.

## Mistral Small ir Mistral Large palyginimas

Norėdami pamatyti vėlavimo skirtumus tarp Mistral Small ir Large, paleiskite žemiau esančias ląsteles.

Turėtumėte pastebėti atsakymo laiko skirtumą nuo 3 iki 5 sekundžių. Taip pat atkreipkite dėmesį į atsakymų ilgius ir stilių, naudojant tą patį prašymą.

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

Mistral NeMo yra atviras modelis, išleistas pagal Apache 2.0 licenciją.

Jis laikomas ankstesnio atvirojo šaltinio Mistral 7B LLM atnaujinimu.

Kitos NeMo modelio savybės yra:

- *Efektyvesnė žetonizacija:* Šis modelis naudoja Tekken ženklinimo įrankį, o ne dažniau naudojamą tiktoken. Tai leidžia geresnį našumą daugelyje kalbų ir kodų.

- *Baigiamasis derinimas:* Bazinis modelis yra prieinamas baigiamajam derinimui. Tai suteikia lankstumo atvejams, kai reikia baigiamojo derinimo.

- *Natyvus funkcijų kvietimas* – Kaip ir Mistral Large, šis modelis buvo apmokytas funkcijų kvietimui. Tai unikalus bruožas, nes tai vienas iš pirmųjų atvirojo kodo modelių, taip besielgiančių.


### Žetonizatorių palyginimas

Šiame pavyzdyje pažiūrėsime, kaip Mistral NeMo atlieka žetonizaciją, palyginti su Mistral Large.

Abu pavyzdžiai naudoja tą patį prašymą. Mistral NeMo įdiegė Tekken ženklinimo įrankį, kuriam reikia mažiau žetonų nei senesniam SentencePiece žetonizatoriui, naudotam ankstesnėse Mistral Large versijose. Mistral Large 3 dabar taip pat naudoja Tekken, todėl turėtumėte matyti, kad abu pavyzdžiai grąžina tą patį žetonų skaičių.

> **Pastaba:** Mistral NeMo nebeprieinamas Microsoft Foundry modelių kataloge. Žetonizatoriaus pavyzdžiai žemiau veikia lokaliai su `mistral-common` paketu, kuris atsisiunčia kiekvieno modelio žetonizatoriaus failą iš Hugging Face, todėl nereikia diegti modelio ar naudoti API rakto.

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

## Mokymasis čia nesibaigia, tęskite kelionę

Baigus šią pamoką, peržiūrėkite mūsų [Generatyvios AI mokymosi kolekciją](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau kelkite savo žinias apie generatyviąją AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->