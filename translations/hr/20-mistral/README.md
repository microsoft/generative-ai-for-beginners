# Izrada aplikacija s modelima Mistral 

## Uvod 

U ovoj lekciji obradit ćemo: 
- Istraživanje različitih modela Mistral 
- Razumijevanje slučajeva uporabe i scenarija za svaki model 
- Istraživanje primjera koda koji prikazuju jedinstvene značajke svakog modela. 

## Modeli Mistral 

U ovoj ćemo lekciji istražiti tri različita modela Mistral: 
**Mistral Large**, **Mistral Small** i **Mistral Nemo**. 

Vježbe u nastavku koje koriste modele Mistral u usluzi hostinga zahtijevaju ažuriranje životnog ciklusa kako bi se mogle upotrebljavati tijekom šestomjesečnog razdoblja provjere. Prema provjeri od **11. prosinca 2026.**, `Mistral-Large-3` je u pretpregledu bez objavljenog datuma povlačenja, a `mistral-small-2503` već je označen kao zastario i povlači se **15. veljače 2027.**. Prije implementacije pogledajte [pregled životnog ciklusa pružatelja usluge](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

Odabir modela za generiranje ostaje nepromijenjen dok se ne potvrdi kompatibilna zamjena za model Mistral. Predložena zamjena za Small, `mistralai-mistral-small-4-119b-2603`, koristi upravljane računalne resurse. U [vodiču za upravljane računalne resurse](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) dokumentiran je isti oblik zahtjeva za `/openai/v1/` , ali zahtjevi moraju koristiti **naziv implementacije**, a ne ID modela iz kataloga. Taj zajednički oblik API-ja ne potvrđuje ponašanje uzorkovanja ni podršku za ovaj model do **11. lipnja 2027.**.

Kako bi se omogućila vježba u usluzi hostinga, održavatelju je potreban odobreni model Mistral/verzija i predložak izvođenja, kvota akceleratora za upravljane računalne resurse, proračun za inferenciju i dokaz o životnom ciklusu za taj način hostinga. Upravljani računalni resursi naplaćuju se prema dodijeljenim akceleratorima i podrazumijevaju drukčije odgovornosti za filtriranje sadržaja od trenutačne ponude hostinga; nemojte ih dodjeljivati samo kako bi stari naziv modela radio. `mistral-large-4-latest` također je u pretpregledu prema provjerenom rasporedu, pa nije dokumentirana alternativa za razdoblje od šest mjeseci. Lokalne vježbe s tokenizatorima NeMo/Large zasebne su: povlačenje ponude hostinga ne povlači preuzete datoteke tokenizatora.

Katalog alata Foundry Local sadrži `mistral-nemo-12b-instruct`. Dana 11. prosinca 2026.
preuzeli smo njegovu varijantu za CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (oko
7 GB), i testirali je pomoću Foundry Local CLI 0.14.0 i paketa za izvođenje 2.4.1. Model je
odgovorio na kratki upit i preveo izraz na španjolski. Zahtjev koji je
modelu ponudio funkcijski alat nije uspio zbog pogreške poslužitelja, stoga se nemojte oslanjati na
lokalno pozivanje alata s tom varijantom u tom izdanju. Ove kratke provjere ne
potvrđuju usporedbu modela Large/Small ni cjelovitu vježbu dohvaćanja. U
[matrici lokalne kompatibilnosti](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ta su ograničenja mogućnosti i životnog ciklusa navedena odvojeno.

> **Napomena:** GitHub Models povučen je krajem srpnja 2026., pa se u ovoj lekciji koristi Microsoft Foundry Models. Više pojedinosti o uporabi usluge [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) za izradu prototipova s modelima umjetne inteligencije. 


## Mistral Large 3
Mistral Large 3 trenutačno je vodeći model tvrtke Mistral i namijenjen je poslovnoj uporabi. U usluzi Microsoft Foundry dostupan je s ID-jem modela `Mistral-Large-3`.

> **Napomena:** Ranije verzije ove lekcije koristile su Mistral Large 2 (`Mistral-large-2407`). Taj model i njegov nasljednik `Mistral-large-2411` povučeni su iz usluge Microsoft Foundry, pa se u primjerima sada koristi Mistral Large 3.

U usporedbi s ranijim verzijama modela Mistral Large, ovaj model nudi
-  Veći kontekstni prozor – do 256 tisuća tokena
-  Otvorene težine pod licencom Apache 2.0, uz rijetku arhitekturu mješavine stručnjaka (MoE) .
-  Visoku učinkovitost na više jezika – uključujući engleski, francuski, njemački, španjolski, talijanski, portugalski, nizozemski, ruski, kineski, japanski, korejski, arapski i hindski.

Zahvaljujući tim značajkama, Mistral Large posebno je dobar u sljedećem: 
- *Generiranje potpomognuto dohvaćanjem (RAG)* – zahvaljujući većem kontekstnom prozoru
- *Pozivanje funkcija* – ovaj model izvorno podržava pozivanje funkcija, što omogućuje integraciju s vanjskim alatima i API-jima. Ti se pozivi mogu izvršavati paralelno ili jedan za drugim. 
- *Generiranje koda* – ovaj se model ističe u generiranju koda na jezicima Python, Java, TypeScript i C++. 

### Primjer RAG-a s modelom Mistral Large 3 

U ovom primjeru koristimo Mistral Large 3 za izvođenje RAG obrasca nad tekstnim dokumentom. Pitanje je napisano na korejskom i odnosi se na autorove aktivnosti prije fakulteta. 

Koristi `text-embedding-3-small` (verzija za Azure `1`) za izradu ugradnji dokumenta i pitanja. Pojam **ugradnja** označava popis brojeva koji predstavljaju značenje teksta; FAISS pretražuje te popise kako bi pronašao slične odlomke. Time se zamjenjuje ponuda hostinga za Cohere `embed-v-4-0` , koja se povlači **1. lipnja 2027.**, bez promjene vježbe generiranja s modelom Mistral.

Implementirajte model za ugradnje u istom resursu Foundry i postavite `AZURE_INFERENCE_EMBEDDINGS_MODEL` na naziv njegove implementacije. Ponovno pokrenite cijelu ćeliju za dohvaćanje kako biste ponovno generirali **sve** vektore dokumenata i upita te ponovno izgradili indeks. Čak i kada dva modela proizvode jednak broj vrijednosti, njihovi vektori nisu međusobno zamjenjivi. Ova promjena modela za ugradnje ne uklanja prepreku povezanu sa životnim ciklusom modela Mistral za generiranje.

Primjeri pozivaju Microsoft Foundry Models pomoću `openai` paketa za Python (`pip install openai`) putem krajnje točke `/openai/v1/` resursa Foundry, koja je kompatibilna s API-jem OpenAI. 

Upit poslan modelu Mistral uključuje pitanja i dohvaćene dijelove teksta koji su slični pitanju. Model zatim daje odgovor na prirodnom jeziku. 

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
Mistral Small još je jedan model iz obitelji modela Mistral u vrhunskoj/poslovnoj kategoriji. Kao što naziv sugerira, riječ je o malom jezičnom modelu (SLM). Prednosti modela Mistral Small su sljedeće: 
- Ušteda troškova u usporedbi s velikim jezičnim modelima Mistral, kao što su Mistral Large i NeMo – cijena je 80 % niža
- Niska latencija – brži odgovor u usporedbi s velikim jezičnim modelima tvrtke Mistral
- Fleksibilnost – može se implementirati u različitim okruženjima uz manje ograničenja u pogledu potrebnih resursa. 


Mistral Small izvrstan je za: 
- Tekstne zadatke kao što su sažimanje, analiza sentimenta i prevođenje. 
- Aplikacije koje šalju česte zahtjeve, zbog njegove isplativosti 
- Zadatke povezane s kodom koji zahtijevaju nisku latenciju, kao što su pregled koda i prijedlozi za kod 

> **Prepreka povezana sa životnim ciklusom:** `mistral-small-2503` označen je kao zastario **9. listopada 2026.** i povlači se **15. veljače 2027.**. Nemojte pokretati novu implementaciju za ovu vježbu. Provjerite [raspored povlačenja modela u usluzi Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); zamjena mora očuvati cilj ove usporedbe koji se odnosi na modele Mistral i imati provjeren ugovor API-ja.

## Usporedba modela Mistral Small i Mistral Large 

Kako biste vidjeli razlike u latenciji između modela Mistral Small i Large, pokrenite ćelije u nastavku. 

Trebali biste vidjeti razliku u vremenu odgovora od 3 do 5 sekundi. Obratite pozornost i na duljinu i stil odgovora na isti upit.  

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

Smatra se nadogradnjom ranijeg velikog jezičnog modela otvorenog koda tvrtke Mistral, Mistral 7B. 

Neke su od ostalih značajki modela NeMo: 

- *Učinkovitija tokenizacija:* Ovaj model koristi tokenizator Tekken umjesto češće korištenog tokenizatora tiktoken. To omogućuje bolju učinkovitost na većem broju jezika i pri obradi koda. 

- *Fino podešavanje:* Osnovni model dostupan je za fino podešavanje. To omogućuje veću fleksibilnost u slučajevima uporabe u kojima bi ono moglo biti potrebno. 

- *Pozivanje funkcija:* Mistral je trenirao NeMo za pozivanje funkcija, što znači da model može zatražiti od vašeg koda da pokrene alat. Vaše okruženje za izvođenje također mora podržavati pozive alata. U ovoj je provjeri Foundry Local odbio zahtjev za pozivanje funkcijskog alata za CPU varijantu modela NeMo, stoga najprije testirajte vlastito okruženje.


### Usporedba tokenizatora 

U ovom ćemo primjeru pogledati kako Mistral NeMo provodi tokenizaciju u usporedbi s modelom Mistral Large. 

Oba primjera koriste isti upit. Mistral NeMo uveo je tokenizator Tekken, koji zahtijeva manje tokena od starijeg tokenizatora SentencePiece koji su koristile ranije verzije modela Mistral Large. Mistral Large 3 sada također koristi Tekken, pa bi oba primjera trebala vratiti jednak broj tokena. 

> **Napomena:** Mistral NeMo više se ne nudi u katalogu modela usluge Microsoft Foundry. Primjeri tokenizatora u nastavku izvode se lokalno pomoću paketa `mistral-common` , koji preuzima datoteku tokenizatora svakog modela s platforme Hugging Face, pa im nije potrebna implementacija modela ni API ključ.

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

## Učenje ovdje ne prestaje, nastavite svoje putovanje

Nakon dovršetka ove lekcije pogledajte našu [zbirku za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i nastavite unapređivati svoje znanje o generativnoj umjetnoj inteligenciji!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->