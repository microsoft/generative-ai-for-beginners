# Mistrali mudelitega arendamine 

## Sissejuhatus 

Selles õppetunnis käsitleme järgmist: 
- Tutvume erinevate Mistrali mudelitega 
- Mõistame iga mudeli kasutusjuhtumeid ja stsenaariume 
- Uurime koodinäiteid, mis tutvustavad iga mudeli ainulaadseid võimalusi. 

## Mistrali mudelid 

Selles õppetunnis tutvume kolme erineva Mistrali mudeliga: 
**Mistral Large**, **Mistral Small** ja **Mistral Nemo**. 

Allolevad majutatud Mistrali harjutused vajavad elutsükli ajakohastamist, enne kui neid saab kasutada kuuekuulise ülevaatusperioodi jooksul. 11. detsembri 2026 seisuga **11. detsembril 2026**, `Mistral-Large-3` on eelversioon, mille kasutuselt kõrvaldamise kuupäeva pole avaldatud, ja `mistral-small-2503` on juba aegunud ning kõrvaldatakse kasutuselt **15. veebruaril 2027**. Enne juurutamist vaadake [teenusepakkuja elutsükli ülevaadet](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

Genereerimismudeli valikud jäävad muutumatuks, kuni on kontrollitud, et Mistrali asendusmudel ühildub. Soovitatud Smalli asendusmudel `mistralai-mistral-small-4-119b-2603`, kasutab hallatavat arvutusvõimsust. Juhend [hallatava arvutusvõimsuse kohta](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) kirjeldab sama `/openai/v1/` päringu struktuuri, kuid päringutes tuleb kasutada **juurutuse nime**, mitte kataloogis oleva mudeli ID-d. See ühine API struktuur ei tõesta, et selle konkreetse mudeli proovivõtukäitumist või tuge jätkatakse kuni **11. juunini 2027**.

Majutatud harjutuse kasutamise võimaldamiseks vajab hooldaja heakskiidetud Mistrali mudeli/versiooni ja käitusaja malli, hallatava arvutusvõimsuse kiirendite kvooti, järelduseelarvet ning tõendeid selle majutamisviisi elutsükli kohta. Hallatava arvutusvõimsuse eest esitatakse arve eraldatud kiirendite alusel ning sisu filtreerimise vastutus erineb praeguse majutatud teenuse omast; ärge eraldage seda lihtsalt selleks, et vana mudelinimi töötaks. `mistral-large-4-latest` on samuti kontrollitud ajakava järgi eelversioon, seega ei ole see dokumenteeritud kuue kuu jooksul saadaval oleva alternatiivina. Kohalikud NeMo/Large'i tokeniseerimisharjutused on eraldi: majutatud teenuse kasutuselt kõrvaldamine ei tähenda allalaaditud tokeniseerijafailide kasutuselt kõrvaldamist.

Foundry Locali kataloogis on `mistral-nemo-12b-instruct`. 11. detsembril 2026
laadisime alla selle CPU variandi, mille suurus oli `mistral-nemo-12b-instruct-generic-cpu:1` (umbes
7 GB), ja katsetasime seda Foundry Local CLI 0.14.0 ning käitusajapaketiga 2.4.1. See
vastas lühikesele päringule ja tõlkis fraasi hispaania keelde. Päring, mis
pakkus mudelile funktsioonitööriista, ebaõnnestus serveriveaga, seega ärge lootke
selle versiooni kohaliku tööriistakutse võimalusele selles väljalaskes. Need lühikesed kontrollid ei
kinnita Large'i ja/Smalli võrdlust ega kogu otsingu täiendamise harjutust. Fail
[kohaliku ühilduvuse maatriks](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
eristab need võimaluste ja elutsükli piirangud.

> **Märkus:** GitHub Models suleti 2026. aasta juuli lõpus, seega kasutab see õppetund Microsoft Foundry Modelsi. Lisateavet tehisintellekti mudelite prototüüpimisel kasutatava [Microsoft Foundry Modelsi](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kohta leiate siit. 


## Mistral Large 3
Mistral Large 3 on praegu Mistrali lipulaevmudel, mis on loodud ettevõtete vajadusi silmas pidades. Microsoft Foundrys on see saadaval mudeli ID-ga `Mistral-Large-3`.

> **Märkus:** Selle õppetunni varasemates versioonides kasutati Mistral Large 2 mudelit (`Mistral-large-2407`). See mudel ja selle järglane `Mistral-large-2411` on Microsoft Foundryst kasutuselt kõrvaldatud, seega kasutavad näited nüüd Mistral Large 3 mudelit.

Võrreldes Mistral Large'i varasemate versioonidega pakub mudel järgmist:
-  Suurem kontekstiaken – kuni 256k tokenit
-  Avatud kaalud Apache 2.0 litsentsi alusel, kasutab hõredat ekspertide segu arhitektuuri (MoE) arhitektuur
-  Tugev mitmekeelne jõudlus – toetatud keeled on inglise, prantsuse, saksa, hispaania, itaalia, portugali, hollandi, vene, hiina, jaapani, korea, araabia ja hindi keel.

Nende võimaluste tõttu sobib Mistral Large suurepäraselt järgmisteks ülesanneteks: 
- *Otsinguga täiendatud genereerimine (RAG)* – tänu suuremale kontekstiaknalle
- *Funktsioonikutsed* – mudel toetab natiivseid funktsioonikutseid, mis võimaldavad integreerimist väliste tööriistade ja API-dega. Kutseid saab teha nii paralleelselt kui ka järjestikku, ükshaaval. 
- *Koodi genereerimine* – mudel sobib suurepäraselt Pythoni, Java, TypeScripti ja C++ koodi genereerimiseks. 

### RAG-i näide Mistral Large 3 abil 

Selles näites kasutame Mistral Large 3 mudelit RAG-mustri rakendamiseks tekstidokumendile. Küsimus on kirjutatud korea keeles ja küsib autori tegevuste kohta enne ülikooli astumist. 

See kasutab `text-embedding-3-small` (Azure'i versiooni `1`) dokumendi ja küsimuse manuste loomiseks. Manus **on** tekstijada tähendust esindavate arvude loend; FAISS otsib nende loendite põhjal sarnaseid lõike. See asendab majutatud Cohere'i `embed-v-4-0` pakkumise, mis kõrvaldatakse kasutuselt **1. juunil 2027**, ilma Mistrali genereerimisharjutust muutmata.

Juurutage manusemudel samas Foundry ressursis ja määrake `AZURE_INFERENCE_EMBEDDINGS_MODEL` selle juurutuse nimeks. Käivitage kogu otsingulahter uuesti, et luua uuesti **kõik** dokumendi- ja päringuvektorid ning koostada indeks uuesti. Isegi kui kaks mudelit annavad sama arvu väärtusi, ei saa nende vektoreid omavahel asendada. See manusemuudatus ei lahenda Mistrali genereerimise elutsükliga seotud takistust.

Näidetes kutsutakse Microsoft Foundry Modelsi teenust `openai` Pythoni paketi (`pip install openai`) kaudu, kasutades Foundry ressursi OpenAI-ga ühilduvat `/openai/v1/` lõpp-punkti. 

Mistrali mudelile saadetav viip sisaldab nii küsimusi kui ka nendega sarnaseid otsingust saadud tekstilõike. Seejärel koostab mudel loomulikus keeles vastuse. 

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
Mistral Small on Mistrali mudeliperekonna teine mudel, mis kuulub esmaklassilisse/ettevõtete kategooriasse. Nagu nimigi ütleb, on see väike keelemudel (SLM). Mistral Smalli eelised on järgmised: 
- Säästlikum kui Mistrali suured keelemudelid, nagu Mistral Large ja NeMo – hind on 80% madalam
- Väike viivitus – vastab kiiremini kui Mistrali suured keelemudelid
- Paindlik – seda saab juurutada eri keskkondades, kusjuures nõuded vajalikele ressurssidele on leebemad. 


Mistral Small sobib suurepäraselt järgmisteks ülesanneteks: 
- Tekstipõhised ülesanded, näiteks kokkuvõtete tegemine, sentimentanalüüs ja tõlkimine. 
- Rakendused, kus tehakse sageli päringuid, tänu mudeli kulutõhususele 
- Väikese viivitusega koodiülesanded, näiteks koodi ülevaatus ja koodisoovitused 

> **Elutsükliga seotud takistus:** `mistral-small-2503` muudeti aegunuks **9. oktoobril 2026** ja see kõrvaldatakse kasutuselt **15. veebruaril 2027**. Ärge alustage selle harjutuse jaoks uut juurutust. Vaadake Foundry [mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); asendusmudel peab säilitama selle võrdluse Mistrali-eesmärgi ning selle API leping peab olema kontrollitud.

## Mistral Smalli ja Mistral Large'i võrdlus 

Mistral Smalli ja Large'i viivituse erinevuste nägemiseks käivitage allolevad lahtrid. 

Peaksite märkama 3–5-sekundilist erinevust vastamisajas. Pange tähele ka vastuste pikkust ja stiili sama viiba korral.  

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

Mistral NeMo on Apache 2.0 litsentsi alusel välja antud avatud mudel. 

Seda peetakse Mistrali varasema avatud lähtekoodiga suure keelemudeli Mistral 7B edasiarenduseks. 

NeMo mudeli mõned muud omadused on järgmised: 

- *Tõhusam tokeniseerimine:* See mudel kasutab levinuma tiktokeni asemel Tekkeni tokeniseerijat. See tagab parema jõudluse rohkemates keeltes ja koodis. 

- *Peenhäälestus:* Baasmudel on saadaval peenhäälestamiseks. See annab rohkem paindlikkust kasutusjuhtumite jaoks, kus peenhäälestus võib vajalik olla. 

- *Funktsioonikutsed:* Mistral treenis NeMo mudeli funktsioonikutseid tegema, mis tähendab, et mudel võib paluda teie koodil tööriista käivitada. Ka teie käituskeskkond peab tööriistakutseid toetama. Selle ülevaatuse käigus lükkas Foundry Local NeMo CPU variandi funktsioonitööriista päringu tagasi, seega katsetage kõigepealt oma seadistust.


### Tokeniseerijate võrdlus 

Selles näites vaatleme, kuidas Mistral NeMo tokeniseerib teksti võrreldes Mistral Large'iga. 

Mõlemas näites kasutatakse sama viipa. Mistral NeMo kasutab Tekkeni tokeniseerijat, mis vajab vähem tokeneid kui vanem SentencePiece'i tokeniseerija, mida kasutasid Mistral Large'i varasemad versioonid. Mistral Large 3 kasutab nüüd samuti Tekkenit, seega peaksid mõlemad näited tagastama sama arvu tokeneid. 

> **Märkus:** Mistral NeMo pole Microsoft Foundry mudelikataloogis enam saadaval. Allolevad tokeniseerimisnäited töötavad kohapeal, kasutades `mistral-common` paketti, mis laadib iga mudeli tokeniseerijafaili alla Hugging Face'ist, seega pole mudeli juurutust ega API-võtit vaja.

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

## Õppimine ei lõpe siin – jätka teekonda

Pärast selle õppetunni läbimist tutvu meie [generatiivse tehisintellekti õppekoguga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ja jätka oma generatiivse tehisintellekti alaste teadmiste täiendamist!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->