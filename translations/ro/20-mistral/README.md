# Dezvoltarea cu modelele Mistral 

## Introducere 

În această lecție vom aborda: 
- Explorarea diferitelor modele Mistral 
- Înțelegerea cazurilor de utilizare și a scenariilor pentru fiecare model 
- Explorarea exemplelor de cod care ilustrează caracteristicile unice ale fiecărui model. 

## Modelele Mistral 

În această lecție, vom explora 3 modele Mistral diferite: 
**Mistral Large**, **Mistral Small** și **Mistral Nemo**. 

Exercițiile găzduite Mistral de mai jos necesită o actualizare a ciclului de viață înainte de a putea fi folosite pe parcursul perioadei de revizuire de șase luni. Conform verificării din **11 decembrie 2026**, `Mistral-Large-3` este în previzualizare, fără o dată de retragere publicată, iar `mistral-small-2503` este deja depreciat și se retrage la **15 februarie 2027**. Consultați [revizuirea ciclului de viață al furnizorului](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) înainte de implementare.

Opțiunile modelului de generare rămân neschimbate până când este verificat un înlocuitor Mistral compatibil. Înlocuitorul Small sugerat `mistralai-mistral-small-4-119b-2603`, folosește resurse de calcul gestionate. Ghidul pentru calcul gestionat [pentru resurse de calcul gestionate](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) documentează aceeași `/openai/v1/` structură a solicitării, dar solicitările trebuie să utilizeze un **nume de implementare**, și nu ID-ul modelului din catalog. Această structură API comună nu confirmă comportamentul de eșantionare sau disponibilitatea acestui model anume până la **11 iunie 2027**.

Pentru a debloca exercițiul găzduit, un responsabil de întreținere trebuie să obțină aprobarea pentru o versiune de model Mistral/și un șablon de execuție, o cotă de acceleratoare pentru calculul gestionat, un buget de inferență și dovezi privind ciclul de viață pentru acea cale de găzduire. Calculul gestionat facturează acceleratoarele alocate și implică responsabilități diferite privind filtrarea conținutului față de oferta găzduită actuală; nu îl configurați doar pentru a face să funcționeze numele vechi al modelului. `mistral-large-4-latest` este, de asemenea, în previzualizare în programul verificat, deci nu este o alternativă documentată pentru șase luni. Exercițiile locale cu tokenizatorul NeMo/Large sunt separate: retragerea unei oferte găzduite nu retrage fișierele de tokenizator descărcate.

Catalogul Foundry Local include `mistral-nemo-12b-instruct`. La 11 decembrie 2026,
i-am descărcat varianta pentru CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (de aproximativ
7 GB), și am testat-o cu Foundry Local CLI 0.14.0 și pachetul de execuție 2.4.1. A
a răspuns la o solicitare scurtă și a tradus o expresie în spaniolă. O solicitare care
i-a oferit modelului un instrument funcțional a eșuat cu o eroare de server, așa că nu vă bazați pe
utilizarea locală a instrumentelor cu această variantă în acea versiune. Aceste verificări scurte nu
validează comparația dintre Large și/Small sau exercițiul complet de regăsire. Matricea
[de compatibilitate locală](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
menține separate aceste limitări de capabilitate și de ciclu de viață.

> **Notă:** GitHub Models a fost retras la sfârșitul lunii iulie 2026, așa că această lecție folosește Microsoft Foundry Models. Iată mai multe detalii despre utilizarea [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) pentru prototipuri cu modele AI. 


## Mistral Large 3
Mistral Large 3 este în prezent modelul emblematic de la Mistral și este conceput pentru utilizarea în companii. În Microsoft Foundry este disponibil cu ID-ul de model `Mistral-Large-3`.

> **Notă:** Versiunile anterioare ale acestei lecții foloseau Mistral Large 2 (`Mistral-large-2407`). Atât acel model, cât și succesorul său `Mistral-large-2411` au fost retrase din Microsoft Foundry, așa că exemplele folosesc acum Mistral Large 3.

Comparativ cu versiunile anterioare Mistral Large, modelul oferă
-  O fereastră de context mai mare – până la 256k de tokeni
-  Greutăți deschise sub licența Apache 2.0, folosind o arhitectură rară de tip Mixture-of-Experts (MoE) arhitectură
-  Performanță multilingvă ridicată – limbile includ: engleză, franceză, germană, spaniolă, italiană, portugheză, olandeză, rusă, chineză, japoneză, coreeană, arabă și hindi.

Datorită acestor caracteristici, Mistral Large excelează în 
- *generarea augmentată prin regăsire (RAG)* – datorită ferestrei de context mai mari
- *Apelarea funcțiilor* – acest model acceptă nativ apelarea funcțiilor, ceea ce permite integrarea cu instrumente și API-uri externe. Aceste apeluri pot fi efectuate atât în paralel, cât și unul după altul, în ordine secvențială. 
- *Generarea de cod* – acest model excelează la generarea de cod Python, Java, TypeScript și C++. 

### Exemplu RAG folosind Mistral Large 3 

În acest exemplu, folosim Mistral Large 3 pentru a aplica un tipar RAG unui document text. Întrebarea este scrisă în coreeană și întreabă despre activitățile autorului dinainte de facultate. 

Folosește `text-embedding-3-small` (versiunea Azure `1`) pentru a crea reprezentări vectoriale atât pentru document, cât și pentru întrebare. O **reprezentare vectorială** este o listă de numere care reprezintă semnificația unui text; FAISS caută în aceste liste pasaje similare. Aceasta înlocuiește oferta găzduită Cohere `embed-v-4-0` , care se retrage la **1 iunie 2027**, fără a modifica exercițiul de generare Mistral.

Implementați modelul de reprezentări vectoriale în aceeași resursă Foundry și setați `AZURE_INFERENCE_EMBEDDINGS_MODEL` la numele implementării sale. Rulați din nou întreaga celulă de regăsire pentru a regenera **toți** vectorii documentului și ai interogării și pentru a reconstrui indexul. Chiar și atunci când două modele produc același număr de valori, vectorii lor nu sunt interschimbabili. Această schimbare a modelului de reprezentări vectoriale nu rezolvă blocajul privind ciclul de viață al generării Mistral.

Exemplele apelează Microsoft Foundry Models folosind pachetul `openai` Python (`pip install openai`) prin punctul final compatibil cu OpenAI al resursei Foundry. `/openai/v1/` punct final. 

Solicitarea trimisă modelului Mistral include atât întrebările, cât și fragmentele regăsite care sunt similare cu întrebarea. Apoi, modelul oferă un răspuns în limbaj natural. 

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
Mistral Small este un alt model din familia de modele Mistral, din categoria premium pentru/companii. După cum sugerează și numele, acest model este un model lingvistic mic (SLM). Avantajele utilizării Mistral Small sunt: 
- Cost redus în comparație cu modelele LLM Mistral precum Mistral Large și NeMo – preț cu 80% mai mic
- Latență redusă – răspuns mai rapid în comparație cu modelele LLM Mistral
- Flexibil – poate fi implementat în medii diferite, cu mai puține restricții privind resursele necesare. 


Mistral Small este potrivit pentru: 
- Sarcini bazate pe text, precum rezumarea, analiza sentimentelor și traducerea. 
- Aplicații cu solicitări frecvente, datorită costului redus 
- Sarcini de cod cu latență redusă, precum revizuirea și sugestiile de cod 

> **Blocaj privind ciclul de viață:** `mistral-small-2503` a fost depreciat la data de **9 octombrie 2026** și se retrage la **15 februarie 2027**. Nu începeți o implementare nouă pentru acest exercițiu. Consultați [programul de retragere a modelelor Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); un înlocuitor trebuie să păstreze obiectivul Mistral al acestei comparații și să aibă un contract API verificat.

## Compararea Mistral Small și Mistral Large 

Pentru a evidenția diferențele de latență dintre Mistral Small și Large, rulați celulele de mai jos. 

Ar trebui să observați o diferență în timpii de răspuns de 3–5 secunde. Observați și lungimea răspunsurilor și stilul lor pentru aceeași solicitare.  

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

Mistral NeMo este un model deschis lansat sub licența Apache 2.0. 

Este considerat o îmbunătățire față de modelul LLM open-source anterior de la Mistral, Mistral 7B. 

Alte caracteristici ale modelului NeMo sunt: 

- *Tokenizare mai eficientă:* Acest model folosește tokenizatorul Tekken în locul celui mai răspândit tiktoken. Acest lucru oferă performanțe mai bune pentru mai multe limbi și pentru cod. 

- *Ajustare fină:* Modelul de bază este disponibil pentru ajustare fină. Aceasta oferă mai multă flexibilitate pentru cazurile de utilizare în care poate fi necesară ajustarea fină. 

- *Apelarea funcțiilor:* Mistral a antrenat NeMo pentru apelarea funcțiilor, ceea ce înseamnă că modelul poate solicita codului dvs. să ruleze un instrument. Și mediul de execuție trebuie să accepte apelurile instrumentelor. În această revizuire, Foundry Local a respins o solicitare de instrument funcțional pentru varianta NeMo pentru CPU, așa că testați mai întâi propria configurație.


### Compararea tokenizatoarelor 

În acest exemplu, vom analiza modul în care Mistral NeMo gestionează tokenizarea în comparație cu Mistral Large. 

Ambele exemple folosesc aceeași solicitare. Mistral NeMo a introdus tokenizatorul Tekken, care necesită mai puțini tokeni decât vechiul tokenizator SentencePiece utilizat de versiunile anterioare Mistral Large. Mistral Large 3 folosește acum și el Tekken, așa că ar trebui ca ambele exemple să returneze același număr de tokeni. 

> **Notă:** Mistral NeMo nu mai este oferit în catalogul de modele Microsoft Foundry. Exemplele de tokenizator de mai jos rulează local cu pachetul `mistral-common` , care descarcă fișierul de tokenizator al fiecărui model de pe Hugging Face, așa că nu au nevoie de o implementare a modelului sau de o cheie API.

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

## Procesul de învățare nu se oprește aici; continuați parcursul

După ce terminați această lecție, consultați [colecția de învățare despre IA generativă](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pentru a vă aprofunda în continuare cunoștințele despre IA generativă!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->