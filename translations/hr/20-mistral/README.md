# Razvoj uz Mistral modele 

## Uvod 

U ovoj ćete lekciji naučiti: 
- Istražiti različite modele Mistral 
- Razumjeti slučajeve upotrebe i scenarije za svaki model 
- Istražiti primjere koda koji prikazuju jedinstvene značajke svakog modela. 

## Modeli Mistral 

U ovoj ćemo lekciji istražiti 3 različita modela Mistral: 
**Mistral Large**, **Mistral Small** i **Mistral Nemo**. 

Mistral Large i Mistral Small dostupni su na platformi [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i naplaćuju se prema potrošnji na vašu pretplatu na Azure. Mistral NeMo više nije dostupan na Foundryju, stoga se u ovoj lekciji koristi samo njegov tokenizer, koji se pokreće lokalno bez API poziva.

> **Napomena:** GitHub Models povučen je iz upotrebe krajem srpnja 2026., stoga se u ovoj lekciji koristi Microsoft Foundry Models. Ovdje možete pronaći više pojedinosti o korištenju platforme [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) za izradu prototipova s modelima umjetne inteligencije. 


## Mistral Large 3
Mistral Large 3 trenutačno je vodeći model tvrtke Mistral i namijenjen je za upotrebu u poduzećima. Na platformi Microsoft Foundry dostupan je s ID-jem modela `Mistral-Large-3`.

> **Napomena:** U ranijim verzijama ove lekcije koristio se Mistral Large 2 (`Mistral-large-2407`). Taj model i njegov nasljednik `Mistral-large-2411` povučeni su s platforme Microsoft Foundry, stoga se u primjerima sada koristi Mistral Large 3.

U usporedbi s ranijim verzijama modela Mistral Large, ovaj model nudi
-  Veći kontekstni prozor – do 256k tokena
-  Otvorene težine pod licencom Apache 2.0, uz arhitekturu rijetke mješavine stručnjaka (MoE)
-  Snažne višejezične performanse – podržani jezici uključuju: engleski, francuski, njemački, španjolski, talijanski, portugalski, nizozemski, ruski, kineski, japanski, korejski, arapski i hindi.

Zahvaljujući tim značajkama, Mistral Large izvrstan je za 
- *Generiranje potpomognuto dohvaćanjem (RAG)* – zahvaljujući većem kontekstnom prozoru
- *Pozivanje funkcija* – ovaj model ima izvorno ugrađenu mogućnost pozivanja funkcija, što omogućuje integraciju s vanjskim alatima i API-jima. Ti se pozivi mogu izvršavati paralelno ili jedan za drugim, sekvencijalno. 
- *Generiranje koda* – ovaj je model izvrstan u generiranju koda u jezicima Python, Java, TypeScript i C++. 

### Primjer RAG-a pomoću modela Mistral Large 3 

U ovom primjeru koristimo Mistral Large 3 za izvođenje obrasca RAG nad tekstualnim dokumentom. Pitanje je napisano na korejskom i odnosi se na aktivnosti autora prije fakulteta. 

Model Cohere Embed v4 (`embed-v-4-0`) upotrebljava se za stvaranje ugradnji tekstualnog dokumenta i pitanja. U ovom se primjeru kao spremište vektora koristi Pythonov paket faiss. 

Primjeri pozivaju Microsoft Foundry Models pomoću paketa za Python `openai` (`pip install openai`) putem krajnje točke `/openai/v1/` resursa Foundryja, kompatibilne s OpenAI-jem. 

Uputa poslana modelu Mistral sadrži pitanja i dohvaćene odsječke slične pitanju. Model zatim generira odgovor na prirodnom jeziku. 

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
Mistral Small još je jedan model iz obitelji modela Mistral u kategoriji premium/enterprise. Kao što mu ime govori, riječ je o malom jezičnom modelu (SLM). Prednosti upotrebe modela Mistral Small su sljedeće: 
- Ušteda troškova u usporedbi s modelima Mistral LLM kao što su Mistral Large i NeMo – 80 % niža cijena
- Malo kašnjenje – brži odgovor u usporedbi s Mistralovim modelima LLM
- Fleksibilnost – može se implementirati u različitim okruženjima uz manje ograničenja u pogledu potrebnih resursa. 


Mistral Small izvrstan je za: 
- Tekstualne zadatke kao što su sažimanje, analiza sentimenta i prevođenje. 
- Aplikacije u kojima se često šalju zahtjevi, zahvaljujući isplativosti 
- Zadatke kodiranja s malim kašnjenjem, kao što su pregled koda i prijedlozi koda 

> **Napomena:** Izvorni model `Mistral-small` povučen je s platforme Microsoft Foundry. U primjerima se koristi `mistral-small-2503` (Mistral Small 3.1). Modeli se s vremenom povlače iz upotrebe, stoga provjerite [raspored povlačenja modela Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) i upotrijebite najnoviji model Mistral Small dostupan u katalogu Foundry ako je ovaj model povučen.

## Usporedba modela Mistral Small i Mistral Large 

Da biste vidjeli razlike u kašnjenju između modela Mistral Small i Large, pokrenite ćelije u nastavku. 

Trebali biste primijetiti razliku u vremenu odgovora od 3 do 5 sekundi. Obratite pozornost i na duljinu i stil odgovora za isti upit.  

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

Mistral NeMo otvoreni je model objavljen pod licencom Apache 2.0. 

Smatra se nadogradnjom ranijeg Mistralova otvorenog modela LLM, Mistral 7B. 

Neke su od ostalih značajki modela NeMo: 

- *Učinkovitija tokenizacija:* Ovaj model koristi tokenizer Tekken umjesto češće korištenog tokenizatora tiktoken. Time se postižu bolje performanse za više jezika i koda. 

- *Fino podešavanje:* Osnovni model dostupan je za fino podešavanje. To omogućuje veću fleksibilnost u slučajevima upotrebe u kojima je potrebno fino podešavanje. 

- *Izvorno pozivanje funkcija* – Poput modela Mistral Large, ovaj je model treniran za pozivanje funkcija. To ga čini jedinstvenim jer je jedan od prvih otvorenih modela koji to mogu. 


### Usporedba tokenizatora 

U ovom ćemo primjeru pogledati kako Mistral NeMo obrađuje tokenizaciju u usporedbi s modelom Mistral Large. 

U oba se primjera koristi isti upit. Mistral NeMo uveo je tokenizer Tekken, kojemu je potrebno manje tokena nego starijem tokenizatoru SentencePiece koji su koristile ranije verzije modela Mistral Large. Mistral Large 3 sada također koristi Tekken, pa bi oba primjera trebala vratiti isti broj tokena. 

> **Napomena:** Mistral NeMo više nije dostupan u katalogu modela Microsoft Foundry. Primjeri tokenizatora u nastavku pokreću se lokalno pomoću paketa `mistral-common`, koji preuzima datoteku tokenizatora svakog modela s platforme Hugging Face, pa nije potrebno implementirati model ni koristiti API ključ.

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

## Učenje ne staje ovdje, nastavite svoje putovanje

Nakon što završite ovu lekciju, posjetite našu [zbirku za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i nastavite produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->