# Gradnja z modeli Mistral 

## Uvod 

V tej lekciji bomo obravnavali: 
- raziskovanje različnih modelov Mistral 
- razumevanje primerov uporabe in scenarijev za posamezen model 
- raziskovanje vzorcev kode, ki prikazujejo edinstvene funkcije posameznih modelov. 

## Modeli Mistral 

V tej lekciji bomo raziskali tri različne modele Mistral: 
**Mistral Large**, **Mistral Small** in **Mistral Nemo**. 

Spodnje vaje z gostovanimi modeli Mistral je treba posodobiti glede na njihov življenjski cikel, preden jih bo mogoče uporabljati v šestmesečnem obdobju pregleda. Kot je bilo preverjeno dne **11. decembra 2026**, `Mistral-Large-3` je v predogledu in nima objavljenega datuma umika, medtem ko je `mistral-small-2503` že zastarel in bo umaknjen **15. februarja 2027**. Pred uvedbo si oglejte [pregled življenjskega cikla ponudnika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

Izbire generacijskih modelov ostanejo nespremenjene, dokler ne preverimo združljive zamenjave za Mistral. Predlagana zamenjava za Small, `mistralai-mistral-small-4-119b-2603`, uporablja upravljano računsko infrastrukturo. V [vodniku za upravljano računsko infrastrukturo](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) je dokumentirana enaka `/openai/v1/` oblika zahteve, vendar morajo zahteve uporabljati **ime uvedbe**, in ne ID-ja modela iz kataloga. Enaka oblika API-ja ne potrjuje vedenja tega modela pri vzorčenju ali podpore do **11. junija 2027**.

Za omogočanje vaje z gostovanim modelom mora skrbnik odobriti različico modela Mistral/in predlogo izvajalnega okolja, kvoto pospeševalnikov za upravljano računsko infrastrukturo, proračun za sklepanje ter dokaze o življenjskem ciklu za to pot gostovanja. Upravljana računska infrastruktura zaračunava dodeljene pospeševalnike, odgovornosti glede filtriranja vsebine pa se razlikujejo od tistih pri trenutni gostovani ponudbi; ne vzpostavljajte je zgolj zato, da bi delovalo staro ime modela. `mistral-large-4-latest` je v preverjenem razporedu prav tako v predogledu, zato ni dokumentirana šestmesečna alternativa. Lokalne vaje z NeMo/Large in Small so ločene: umik gostovane ponudbe ne pomeni umika prenesenih datotek tokenizatorja.

Katalog Foundry Local vključuje `mistral-nemo-12b-instruct`. 11. decembra 2026 smo
prenesli njegovo različico za CPE, veliko `mistral-nemo-12b-instruct-generic-cpu:1` (približno
7 GB), in jo preizkusili z Foundry Local CLI 0.14.0 in paketom izvajalnega okolja 2.4.1. Model je
odgovoril na kratek poziv in prevedel besedno zvezo v španščino. Zahteva, ki mu je
ponudila funkcijsko orodje, se je končala z napako strežnika, zato se v tej izdaji ne zanašajte na
lokalno klicanje orodij s to različico. Ti kratki preizkusi ne
potrjujejo primerjave Large in/Small ali celotne vaje za pridobivanje podatkov. V
[matriki lokalne združljivosti](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
so te omejitve glede zmožnosti in življenjskega cikla navedene ločeno.

> **Opomba:** GitHub Models je bil umaknjen konec julija 2026, zato ta lekcija uporablja Microsoft Foundry Models. Več podrobnosti o uporabi [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) za prototipiranje z modeli umetne inteligence najdete tukaj. 


## Mistral Large 3
Mistral Large 3 je trenutno vodilni model podjetja Mistral, zasnovan za uporabo v podjetjih. V storitvi Microsoft Foundry je na voljo z ID-jem modela `Mistral-Large-3`.

> **Opomba:** V prejšnjih različicah te lekcije je bil uporabljen Mistral Large 2 (`Mistral-large-2407`). Ta model in njegov naslednik `Mistral-large-2411` sta bila umaknjena iz storitve Microsoft Foundry, zato vzorci zdaj uporabljajo Mistral Large 3.

V primerjavi s prejšnjimi različicami Mistral Large model ponuja
-  večje kontekstno okno – do 256 tisoč žetonov
-  odprte uteži pod licenco Apache 2.0 z redko mešanico strokovnjakov (MoE) arhitekturo
-  visoko zmogljivost v več jezikih – med podprtimi jeziki so angleščina, francoščina, nemščina, španščina, italijanščina, portugalščina, nizozemščina, ruščina, kitajščina, japonščina, korejščina, arabščina in hindijščina.

Zaradi teh funkcij je Mistral Large odličen za 
- *generiranje z razširitvijo s pridobivanjem podatkov (RAG)* – zaradi večjega kontekstnega okna
- *klicanje funkcij* – ta model izvorno podpira klicanje funkcij, kar omogoča integracijo z zunanjimi orodji in API-ji. Klice je mogoče izvajati vzporedno ali enega za drugim v zaporedju. 
- *generiranje kode* – model je odličen pri generiranju kode v Pythonu, Javi, TypeScriptu in C++. 

### Primer RAG z uporabo Mistral Large 3 

V tem primeru uporabljamo Mistral Large 3 za izvedbo vzorca RAG nad besedilnim dokumentom. Vprašanje je zapisano v korejščini in sprašuje o avtorjevih dejavnostih pred študijem na fakulteti. 

Uporablja `text-embedding-3-small` (različico Azure `1`) za ustvarjanje vektorskih predstavitev dokumenta in vprašanja. Ena **vektorska predstavitev** je seznam števil, ki predstavlja pomen besedila; FAISS na teh seznamih išče podobne odlomke. To nadomešča gostovano ponudbo Cohere `embed-v-4-0` , ki bo umaknjena **1. junija 2027**, , ne da bi se spremenila vaja generiranja z modelom Mistral.

Uvedite model vektorskih predstavitev v istem viru Foundry in nastavite `AZURE_INFERENCE_EMBEDDINGS_MODEL` na njegovo ime uvedbe. Znova zaženite celotno celico za pridobivanje podatkov, da ustvarite nove **vse** vektorje dokumenta in poizvedbe ter znova zgradite indeks. Tudi če dva modela ustvarita enako število vrednosti, njuni vektorji niso zamenljivi. Ta sprememba modela vektorskih predstavitev ne odpravi ovire, povezane z življenjskim ciklom generiranja z Mistral.

Vzorci kličejo Microsoft Foundry Models s paketom `openai` Python (`pip install openai`) prek končne točke, združljive z OpenAI, v viru Foundry `/openai/v1/` . 

Poziv, poslan modelu Mistral, vključuje vprašanja in pridobljene odlomke, ki so podobni vprašanju. Model nato pripravi odgovor v naravnem jeziku. 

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
Mistral Small je še en model iz družine Mistral, ki spada v vrhunsko/kategorijo za podjetja. Kot pove že ime, je ta model majhen jezikovni model (SLM). Prednosti uporabe modela Mistral Small so: 
- nižji stroški v primerjavi z velikimi jezikovnimi modeli Mistral, kot sta Mistral Large in NeMo – cena je nižja za 80 %
- majhna zakasnitev – odziv je hitrejši kot pri velikih jezikovnih modelih Mistral
- prilagodljivost – uvedba je mogoča v različnih okoljih z manj omejitvami glede potrebnih virov. 


Mistral Small je primeren za: 
- besedilna opravila, kot so povzemanje, analiza sentimenta in prevajanje. 
- aplikacije, ki pogosto prejemajo zahteve, saj je uporaba stroškovno učinkovita 
- programerska opravila z majhno zakasnitvijo, kot sta pregled kode in predlaganje kode 

> **Ovira, povezana z življenjskim ciklom:** `mistral-small-2503` je bil zastarel dne **9. oktobra 2026** in bo umaknjen **15. februarja 2027**. Za to vajo ne začnite nove uvedbe. Preverite [razpored umikov modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); zamenjava mora ohraniti namen te primerjave z modelom Mistral in imeti preverjeno pogodbo API.

## Primerjava modelov Mistral Small in Mistral Large 

Če želite prikazati razlike v zakasnitvi med modeloma Mistral Small in Large, zaženite spodnje celice. 

Opaziti bi morali razliko v odzivnih časih, ki znaša od 3 do 5 sekund. Bodite pozorni tudi na dolžino in slog odgovorov pri istem pozivu.  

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

Mistral NeMo je odprti model, izdan pod licenco Apache 2.0. 

Velja za nadgradnjo prejšnjega odprtokodnega velikega jezikovnega modela podjetja Mistral, Mistral 7B. 

Druge funkcije modela NeMo so: 

- *učinkovitejša tokenizacija:* Ta model uporablja tokenizator Tekken namesto pogosteje uporabljenega tiktoken. To omogoča boljšo zmogljivost pri več jezikih in kodi. 

- *dodatno prilagajanje:* Osnovni model je na voljo za dodatno prilagajanje. To omogoča večjo prilagodljivost pri primerih uporabe, kjer je dodatno prilagajanje potrebno. 

- *klicanje funkcij:* Mistral je model NeMo naučil klicanja funkcij, kar pomeni, da lahko model od vaše kode zahteva zagon orodja. Tudi vaše izvajalno okolje mora podpirati klice orodij. V tem pregledu je Foundry Local zavrnil zahtevo za funkcijsko orodje za različico NeMo za CPE, zato najprej preizkusite lastno nastavitev.


### Primerjava tokenizatorjev 

V tem vzorcu si bomo ogledali, kako Mistral NeMo obravnava tokenizacijo v primerjavi z modelom Mistral Large. 

Oba vzorca uporabljata isti poziv. Mistral NeMo je uvedel tokenizator Tekken, ki potrebuje manj žetonov kot starejši tokenizator SentencePiece, ki so ga uporabljale prejšnje različice Mistral Large. Mistral Large 3 zdaj prav tako uporablja Tekken, zato bi morala oba vzorca vrniti enako število žetonov. 

> **Opomba:** Mistral NeMo ni več na voljo v katalogu modelov Microsoft Foundry. Spodnji vzorci tokenizatorjev se izvajajo lokalno s paketom `mistral-common` , ki prenese datoteko tokenizatorja vsakega modela iz Hugging Face, zato ne potrebujejo uvedbe modela ali ključa API.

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

## Učenje se tu ne konča – nadaljujte svojo pot

Po končani lekciji si oglejte našo zbirko [učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni umetni inteligenci!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->