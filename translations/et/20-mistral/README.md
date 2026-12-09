# Mistral mudelite kasutamine  

## Sissejuhatus 

See õppetund hõlmab: 
- Erinevate Mistral mudelite uurimist 
- Iga mudeli kasutusjuhtude ja stsenaariumide mõistmist 
- Koodinäidete uurimist, mis näitavad iga mudeli ainulaadseid omadusi. 

## Mistral mudelid 

Selles õppetunnis uurime kolme erinevat Mistral mudelit: 
**Mistral Large**, **Mistral Small** ja **Mistral Nemo**. 

Mistral Large ja Mistral Small on saadaval [Microsoft Foundry mudelites](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ning neid arveldatakse vastavalt kasutusele teie Azure tellimuses. Mistral NeMo enam Foundrys ei pakuta, seega kasutab see õppetund ainult selle tokenisaatorit, mis töötab kohapeal ilma API-kõneta.

> **Märkus:** GitHub mudelid lõpetati 2026. aasta juulil, seega kasutab see õppetund Microsoft Foundry mudelite põhjal. Siin on lisateavet [Microsoft Foundry mudelite](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kasutamise kohta AI mudelite prototüüpimiseks. 


## Mistral Large 3
Mistral Large 3 on hetkel Mistrali lipulaevmudel ja see on mõeldud ettevõtte kasutuseks. Microsoft Foundrys on see saadaval mudeli ID-ga `Mistral-Large-3`.

> **Märkus:** Varem kasutas see õppetund Mistral Large 2 mudelit (`Mistral-large-2407`). See mudel ja selle järeltulija `Mistral-large-2411` on Microsoft Foundryst eemaldatud, nii et näited kasutavad praegu Mistral Large 3. 

Võrreldes varasemate Mistral Large versioonidega pakub mudel:
- Suuremat kontekstakent – kuni 256k tokenit
- Avatud kaalusid Apache 2.0 litsentsi all, kasutades harvendatud ekspertide segu (Mixture-of-Experts, MoE) arhitektuuri
- Tugevat mitmekeelset jõudlust – keeled hõlmavad: inglise, prantsuse, saksa, hispaania, itaalia, portugali, hollandi, vene, hiina, jaapani, korea, araabia ja hindi keelt.

Nende omadustega paistab Mistral Large silma järgmistes tegevustes: 
- *Taastuspõhine täiustatud genereerimine (RAG)* – tänu suuremale kontekstiaknale
- *Funktsioonide kutsumine* – see mudel omab sisseehitatud funktsioonide kutsumist, mis võimaldab integreerimist väliste tööriistade ja API-dega. Kutsed saab teha nii paralleelselt kui ka ükshaaval järjestikuses järjekorras. 
- *Koodi genereerimine* – see mudel on tugev Pythonis, Java, TypeScripti ja C++ genereerimises. 

### RAG näide Mistral Large 3 abil 

Selles näites kasutame Mistral Large 3, et käivitada RAG muster tekstidokumendi peal. Küsimus on kirjutatud korea keeles ja küsib autori tegevuste kohta enne ülikooli. 

Kasutatakse Cohere Embed v4 mudelit (`embed-v-4-0`), et luua tekstidokumendi ja küsimuse sisutudengud. Selle näite puhul kasutatakse vektorpoodina faiss Python paketti. 

Näited kutsuvad Microsoft Foundry mudelid ära `openai` Python paketiga (`pip install openai`) läbi Foundry ressursi OpenAI-kompatible `/openai/v1/` lõpp-punkti. 

Mudelile saadetud prompt sisaldab nii küsimusi kui ka küsimusega sarnaseid leitud tekstipalke. Mudel seejärel annab loomuliku keele vastuse. 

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
Mistral Small on teine mudel Mistrali mudelite perekonnas, mis kuulub premium/ettevõtte kategooriasse. Nimi räägib enda eest – tegemist on väikese keelemudeliga (SLM). Mistral Smalli kasutamise eelised on: 
- Kulude kokkuhoid võrreldes Mistral suurte LLMidega nagu Mistral Large ja NeMo – 80% soodsam
- Madal latentsus – vastused on kiirem võrreldes Mistrali LLMidega
- Paindlik – saab paigaldada erinevatesse keskkondadesse väiksemate ressurstinõuetega. 


Mistral Small sobib hästi: 
- Tekstipõhisteks ülesanneteks nagu kokkuvõtete tegemine, meeleoluanalüüs ja tõlkimine. 
- Rakendustesse, kus tehakse palju päringuid, tänu kulutõhususele 
- Madala latentsusega kooditöödeks nagu läbivaatus ja koodisoovitused 

> **Märkus:** Originaal `Mistral-small` mudel on Microsoft Foundryst eemaldatud. Näited kasutavad `mistral-small-2503` (Mistral Small 3.1). Mudelite aegumisel kontrollige [Foundry mudelite eemaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) ja kasutage kataloogist uusimat Mistral Small mudelit, kui see praegune on eemaldatud.

## Mistral Small ja Mistral Large võrdlus 

Latentsuse erinevuste demonstreerimiseks käivitage alljärgnevad lahtrid. 

Peaksite nägema vastuste ajavahemiku erinevust 3-5 sekundi vahel. Pöörake ka tähelepanu vastuse pikkusele ja stiilile sama prompti korral.  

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

Mistral NeMo on avatud mudel, mis on vabastatud Apache 2.0 litsentsi all. 

Seda peetakse varasema Mistrali avatud lähtekoodiga LLM-i – Mistral 7B – täiustuseks. 

Mõned muud NeMo mudeli omadused on: 

- *Tõhusam tokeniseerimine:* See mudel kasutab Tekkeni tokenisaatorit, mis on efektiivsem kui sagedamini kasutatav tiktoken. See võimaldab paremat jõudlust mitmes keeles ja koodis. 

- *Täpsustamine:* Baasmudel on olemas täpsustamiseks. See annab rohkem paindlikkust kasutusjuhtudel, kus täpsustamine võib olla vajalik. 

- *Sisemine funktsioonikutsumine* – Nagu Mistral Large, on ka sellele mudelile õpetatud funktsioonide kutsumist. See teeb sellest ühe esimesi avatud lähtekoodiga mudeleid, mis seda toetab. 


### Tokenisaatorite võrdlus 

Selles näites vaatleme, kuidas Mistral NeMo tokeniseerib võrreldes Mistral Large’iga. 

Mõlemad näited kasutavad sama prompti. Mistral NeMo tutvustas Tekken tokenisaatorit, mis vajab vähem tokeneid kui vanem SentencePiece tokenisaator, mida kasutasid varasemad Mistral Large versioonid. Mistral Large 3 kasutab nüüd samuti Tekkenit, seega peaks mõlema näite tagastus olema sama arv tokenid. 

> **Märkus:** Mistral NeMo ei ole enam saadaval Microsoft Foundry mudelikataloogis. Alljärgnevad tokenisaatori näited töötavad kohapeal `mistral-common` paketiga, mis laadib alla iga mudeli tokenisaatori faili Hugging Face’ist, nii et mudeli juurutus või API võti ei ole vajalik.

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

## Õppimine ei peatu siin, jätka teekonda

Õppetunni lõpetamisel vaata meie [Generatiivse AI õppimise kollektsiooni](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et jätkata oma generatiivse AI teadmiste taseme tõstmist!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->