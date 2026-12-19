# Kūrimas naudojant Mistral modelius 

## Įvadas 

Šioje pamokoje: 
- Susipažinsime su skirtingais Mistral modeliais 
- Suprasime kiekvieno modelio naudojimo atvejus ir scenarijus 
- Nagrinėsime kodo pavyzdžius, kuriuose parodytos unikalios kiekvieno modelio funkcijos. 

## Mistral modeliai 

Šioje pamokoje nagrinėsime 3 skirtingus Mistral modelius: 
**Mistral Large**, **Mistral Small** ir **Mistral Nemo**. 

Toliau pateiktus pratimus su priglobtais Mistral modeliais reikia atnaujinti atsižvelgiant į jų gyvavimo ciklą, kad juos būtų galima naudoti per šešių mėnesių peržiūros laikotarpį. Patikrinus **2026 m. gruodžio 11 d.**, `Mistral-Large-3` yra peržiūros versija, kurios nutraukimo data nepaskelbta, o `mistral-small-2503` jau nebepalaikomas ir jo naudojimas nutraukiamas **2027 m. vasario 15 d.**. Žr. [teikėjo gyvavimo ciklo peržiūrą](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) prieš diegdami.

Generavimo modelių pasirinkimai lieka nepakitę, kol nepatvirtinamas suderinamas Mistral pakaitalas. Siūlomas Small pakaitalas, `mistralai-mistral-small-4-119b-2603`, naudoja valdomuosius skaičiavimo išteklius. Vadove [apie valdomuosius skaičiavimo išteklius](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) aprašoma ta pati `/openai/v1/` užklausos struktūra, tačiau užklausose reikia naudoti **diegimo pavadinimą**, o ne katalogo modelio ID. Ta pati API struktūra nereiškia, kad patvirtinta konkretaus modelio atrankos elgsena ar palaikymas iki **2027 m. birželio 11 d.**.

Kad būtų galima tęsti pratimą su priglobtu modeliu, prižiūrėtojas turi gauti patvirtintą Mistral modelio/versiją ir vykdymo aplinkos šabloną, valdomojo skaičiavimo spartintuvų kvotą, išvadų generavimo biudžetą ir įrodymų, patvirtinančių šio prieglobos būdo gyvavimo ciklą. Už valdomąjį skaičiavimą mokama už skirtus spartintuvus, o atsakomybė už turinio filtravimą skiriasi nuo dabartinio priglobto pasiūlymo; neparūpinkite išteklių vien tam, kad veiktų senasis modelio pavadinimas. `mistral-large-4-latest` taip pat yra peržiūros versija pagal patikrintą tvarkaraštį, todėl tai nėra dokumentuota alternatyva šešių mėnesių laikotarpiui. Vietiniai NeMo/Large tokenizerio pratimai yra atskiri: priglobto pasiūlymo naudojimo nutraukimas nereiškia, kad nebebus naudojami atsisiųsti tokenizerio failai.

Foundry Local kataloge yra `mistral-nemo-12b-instruct`. 2026 m. gruodžio 11 d.
atsisiuntėme jo CPU variantą, kurio dydis – `mistral-nemo-12b-instruct-generic-cpu:1` (apie
7 GB), ir išbandėme jį su Foundry Local CLI 0.14.0 bei vykdymo aplinkos paketu 2.4.1. Jis atsakė į trumpą užklausą ir išvertė frazę į ispanų kalbą. Užklausa, kuri
leido modeliui naudoti funkcijos įrankį, baigėsi serverio klaida, todėl šioje versijoje nepasikliaukite
vietiniu įrankių iškvietimu su šiuo variantu. Šiais trumpais bandymais nepatvirtinamas
Large ir
Small palyginimas ar visas informacijos paieškos pratimas. Matricoje/apie vietinį suderinamumą
[atskirai nurodyti šie funkcionalumo ir gyvavimo ciklo apribojimai.](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
Pastaba

> **Pastaba:** 2026 m. liepos pabaigoje „GitHub Models“ naudojimas buvo nutrauktas, todėl šioje pamokoje naudojami Microsoft Foundry Models. Daugiau informacijos apie naudojimą rasite [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) prototipams kurti naudojant DI modelius. 


## Mistral Large 3
Mistral Large 3 šiuo metu yra pagrindinis Mistral modelis, skirtas įmonėms. Microsoft Foundry jis pasiekiamas su modelio ID `Mistral-Large-3`.

> **Pastaba:** Ankstesnėse šios pamokos versijose buvo naudojamas Mistral Large 2 (`Mistral-large-2407`). Šio modelio ir jo įpėdinio `Mistral-large-2411` Microsoft Foundry nebeteikia, todėl pavyzdžiuose dabar naudojamas Mistral Large 3.

Palyginti su ankstesnėmis Mistral Large versijomis, šis modelis siūlo
-  didesnį konteksto langą – iki 256 tūkst. žetonų
-  atvirus svorius pagal Apache 2.0 licenciją, naudojant retą ekspertų mišinio architektūrą (MoE) architektūrą
-  puikų daugiakalbį našumą – palaikomos kalbos: anglų, prancūzų, vokiečių, ispanų, italų, portugalų, olandų, rusų, kinų, japonų, korėjiečių, arabų ir hindi.

Dėl šių funkcijų Mistral Large ypač tinka 
- *paieška papildytam generavimui (RAG)* – dėl didesnio konteksto lango
- *funkcijų iškvietimui* – šiame modelyje įdiegtas funkcijų iškvietimas, leidžiantis integruoti išorinius įrankius ir API. Šiuos iškvietimus galima atlikti lygiagrečiai arba vieną po kito nuosekliai. 
- *kodo generavimui* – šis modelis puikiai generuoja Python, Java, TypeScript ir C++ kodą. 

### RAG pavyzdys naudojant Mistral Large 3 

Šiame pavyzdyje naudojame Mistral Large 3, kad tekstiniam dokumentui pritaikytume RAG šabloną. Klausimas parašytas korėjiečių kalba ir jame klausiama apie autoriaus veiklą prieš studijas koledže. 

Jis naudoja `text-embedding-3-small` (Azure versiją `1`) dokumentui ir klausimui įterpiniams sukurti. Įterpinys – tai **įterpinys** skaičių sąrašas, vaizduojantis teksto prasmę; FAISS ieško panašių ištraukų šiuose sąrašuose. Taip pakeičiamas priglobtas Cohere `embed-v-4-0` pasiūlymas, kurio teikimas nutraukiamas **2027 m. birželio 1 d.**, nekeičiant Mistral generavimo pratimo.

Įdiekite įterpinių modelį tame pačiame Foundry ištekliuje ir nustatykite `AZURE_INFERENCE_EMBEDDINGS_MODEL` jo diegimo pavadinimą. Iš naujo paleiskite visą informacijos paieškos langelį, kad būtų sugeneruoti iš naujo **visi** dokumento ir užklausos vektoriai bei atkurtas indeksas. Net jei du modeliai pateikia tiek pat reikšmių, jų vektoriai nėra tarpusavyje pakeičiami. Šis įterpinių modelio pakeitimas neišsprendžia Mistral generavimo modelio gyvavimo ciklo kliūties.

Pavyzdžiuose Microsoft Foundry Models iškviečiami naudojant `openai` Python paketą (`pip install openai`) per Foundry ištekliaus su OpenAI suderinamą `/openai/v1/` galinį punktą. 

Mistral modeliui siunčiamoje užklausoje pateikiami klausimai ir rasti panašūs teksto fragmentai. Tada modelis pateikia atsakymą natūralia kalba. 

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
Mistral Small yra dar vienas Mistral šeimos modelis, priskiriamas aukščiausios klasės/įmonių kategorijai. Kaip sufleruoja pavadinimas, tai mažasis kalbos modelis (SLM). Mistral Small pranašumai: 
- mažesnė kaina nei Mistral LLM, pavyzdžiui, Mistral Large ir NeMo – kaina mažesnė 80 %
- maža delsa – atsako greičiau nei Mistral LLM modeliai
- lankstumas – galima diegti skirtingose aplinkose, taikant mažiau reikalavimų ištekliams. 


Mistral Small puikiai tinka: 
- tekstinėms užduotims, pavyzdžiui, apibendrinimui, nuotaikų analizei ir vertimui. 
- programoms, kuriose dėl mažos kainos dažnai siunčiamos užklausos 
- mažos delsos kodo užduotims, pavyzdžiui, kodo peržiūrai ir pasiūlymams 

> **Gyvavimo ciklo kliūtis:** `mistral-small-2503` nebepalaikomas nuo **2026 m. spalio 9 d.** ir jo naudojimas nutraukiamas **2027 m. vasario 15 d.**. Nepradėkite naujo diegimo šiam pratimui. Patikrinkite [Foundry modelių naudojimo nutraukimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); pakaitalas turi išlaikyti šio palyginimo Mistral tikslą ir turėti patvirtintą API sutartį.

## Mistral Small ir Mistral Large palyginimas 

Norėdami pamatyti Mistral Small ir Large delsos skirtumus, paleiskite toliau pateiktus langelius. 

Turėtumėte pastebėti 3–5 sekundžių atsako laiko skirtumą. Taip pat atkreipkite dėmesį į atsakymų ilgį ir stilių naudojant tą pačią užklausą.  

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

Mistral NeMo yra atvirasis modelis, išleistas pagal Apache 2.0 licenciją. 

Jis laikomas ankstesnio Mistral atvirojo kodo LLM modelio Mistral 7B patobulinimu. 

Kitos NeMo modelio funkcijos: 

- *efektyvesnis tokenizavimas:* Šiame modelyje naudojamas Tekken tokenizeris, o ne dažniau naudojamas tiktoken. Tai užtikrina geresnį našumą dirbant su daugiau kalbų ir kodu. 

- *tikslinis derinimas:* Bazinis modelis pasiekiamas tiksliniam derinimui. Tai suteikia daugiau lankstumo tais atvejais, kai jo gali prireikti. 

- *funkcijų iškvietimas:* Mistral išmokė NeMo iškviesti funkcijas, todėl modelis gali paprašyti jūsų kodo paleisti įrankį. Vykdymo aplinka taip pat turi palaikyti įrankių iškvietimus. Šios peržiūros metu Foundry Local atmetė NeMo CPU varianto užklausą naudoti funkcijos įrankį, todėl pirmiausia išbandykite savo konfigūraciją.


### Tokenizerių palyginimas 

Šiame pavyzdyje palyginsime, kaip Mistral NeMo apdoroja žetonus, palyginti su Mistral Large. 

Abiejuose pavyzdžiuose naudojama ta pati užklausa. Mistral NeMo pristatė Tekken tokenizerį, kuriam reikia mažiau žetonų nei senesniam SentencePiece tokenizeriui, naudotam ankstesnėse Mistral Large versijose. Mistral Large 3 dabar taip pat naudoja Tekken, todėl abiejuose pavyzdžiuose turėtumėte matyti tą patį žetonų skaičių. 

> **Pastaba:** Microsoft Foundry modelių kataloge Mistral NeMo nebeteikiamas. Toliau pateikti tokenizerio pavyzdžiai vykdomi vietoje naudojant `mistral-common` paketą, kuris atsisiunčia kiekvieno modelio tokenizerio failą iš Hugging Face, todėl modelio diegimo ar API rakto jiems nereikia.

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

## Mokymasis čia nesibaigia – tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite žinias apie generatyvinį DI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->