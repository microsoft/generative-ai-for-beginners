# Bouwen met Mistral-modellen 

## Inleiding 

In deze les behandelen we: 
- De verschillende Mistral-modellen verkennen 
- De gebruiksscenario's en toepassingen voor elk model begrijpen 
- Codevoorbeelden verkennen die de unieke functies van elk model laten zien. 

## De Mistral-modellen 

In deze les verkennen we 3 verschillende Mistral-modellen: 
**Mistral Large**, **Mistral Small** en **Mistral Nemo**. 

Mistral Large en Mistral Small zijn beschikbaar op [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) en worden op basis van gebruik gefactureerd aan je Azure-abonnement. Mistral NeMo wordt niet langer aangeboden op Foundry, dus gebruikt deze les alleen de tokenizer ervan, die lokaal wordt uitgevoerd zonder een API-aanroep.

> **Opmerking:** GitHub Models is eind juli 2026 buiten gebruik gesteld, dus gebruikt deze les Microsoft Foundry Models. Hier vind je meer informatie over het gebruik van [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) om prototypes te maken met AI-modellen. 


## Mistral Large 3
Mistral Large 3 is momenteel het vlaggenschipmodel van Mistral en is ontworpen voor zakelijk gebruik. In Microsoft Foundry is het beschikbaar met de model-ID `Mistral-Large-3`.

> **Opmerking:** In eerdere versies van deze les werd Mistral Large 2 (`Mistral-large-2407`) gebruikt. Dat model en zijn opvolger `Mistral-large-2411` zijn buiten gebruik gesteld in Microsoft Foundry, dus gebruiken de voorbeelden nu Mistral Large 3.

Vergeleken met eerdere versies van Mistral Large biedt het model
-  Een groter contextvenster - tot 256k tokens
-  Open gewichten onder de Apache 2.0-licentie, met een schaarse Mixture-of-Experts-architectuur (MoE)
-  Sterke meertalige prestaties - de talen omvatten: Engels, Frans, Duits, Spaans, Italiaans, Portugees, Nederlands, Russisch, Chinees, Japans, Koreaans, Arabisch en Hindi.

Dankzij deze functies blinkt Mistral Large uit in 
- *Retrieval Augmented Generation (RAG)* - dankzij het grotere contextvenster
- *Functieaanroepen* - dit model heeft ingebouwde ondersteuning voor functieaanroepen, waardoor integratie met externe tools en API's mogelijk is. Deze aanroepen kunnen parallel of na elkaar in een bepaalde volgorde worden uitgevoerd. 
- *Codegeneratie* - dit model blinkt uit in het genereren van Python, Java, TypeScript en C++. 

### RAG-voorbeeld met Mistral Large 3 

In dit voorbeeld gebruiken we Mistral Large 3 om een RAG-patroon toe te passen op een tekstdocument. De vraag is in het Koreaans geschreven en gaat over de activiteiten van de auteur voordat die naar de universiteit ging. 

Het gebruikt het Cohere Embed v4-model (`embed-v-4-0`) om embeddings te maken van zowel het tekstdocument als de vraag. Voor dit voorbeeld wordt het Python-pakket faiss gebruikt als vectorstore. 

De voorbeelden roepen Microsoft Foundry Models aan met het Python-pakket `openai` (`pip install openai`) via het OpenAI-compatibele eindpunt `/openai/v1/` van de Foundry-resource. 

De prompt die naar het Mistral-model wordt gestuurd, bevat zowel de vragen als de opgehaalde fragmenten die overeenkomen met de vraag. Het model geeft vervolgens een antwoord in natuurlijke taal. 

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
Mistral Small is een ander model in de Mistral-modelfamilie, in de categorie premium/zakelijk. Zoals de naam al aangeeft, is dit model een Small Language Model (SLM). De voordelen van Mistral Small zijn: 
- Kostenbesparend vergeleken met Mistral-LLM's zoals Mistral Large en NeMo - 80% lagere prijs
- Lage latentie - snellere reacties vergeleken met de LLM's van Mistral
- Flexibel - kan in verschillende omgevingen worden geïmplementeerd, met minder beperkingen wat betreft de vereiste resources. 


Mistral Small is zeer geschikt voor: 
- Teksttaken zoals samenvatten, sentimentanalyse en vertalen. 
- Toepassingen waarbij vaak verzoeken worden gedaan, dankzij de kosteneffectiviteit 
- Codetaken met lage latentie, zoals codebeoordeling en codesuggesties 

> **Opmerking:** Het oorspronkelijke model `Mistral-small` is buiten gebruik gesteld in Microsoft Foundry. De voorbeelden gebruiken `mistral-small-2503` (Mistral Small 3.1). Modellen worden na verloop van tijd buiten gebruik gesteld, dus raadpleeg het [schema voor het buiten gebruik stellen van Foundry-modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) en gebruik het nieuwste beschikbare Mistral Small-model in je Foundry-catalogus als dit model buiten gebruik is gesteld.

## Mistral Small en Mistral Large vergelijken 

Voer de onderstaande cellen uit om de verschillen in latentie tussen Mistral Small en Large te zien. 

Je zou een verschil in reactietijd van 3-5 seconden moeten zien. Let ook op de lengte en stijl van de reacties op dezelfde prompt.  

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

Mistral NeMo is een open model dat is uitgebracht onder de Apache 2.0-licentie. 

Het wordt beschouwd als een upgrade van het eerdere open-sourcemodel van Mistral, Mistral 7B. 

Enkele andere kenmerken van het NeMo-model zijn: 

- *Efficiëntere tokenisatie:* Dit model gebruikt de Tekken-tokenizer in plaats van het vaker gebruikte tiktoken. Dit zorgt voor betere prestaties bij meer talen en code. 

- *Finetuning:* Het basismodel is beschikbaar voor finetuning. Dit biedt meer flexibiliteit voor gebruiksscenario's waarvoor finetuning nodig kan zijn. 

- *Ingebouwde functieaanroepen* - Net als Mistral Large is dit model getraind op functieaanroepen. Hierdoor is het uniek: het is een van de eerste opensourcemodellen die dit kunnen. 


### Tokenizers vergelijken 

In dit voorbeeld bekijken we hoe Mistral NeMo tokenisatie verwerkt in vergelijking met Mistral Large. 

Beide voorbeelden gebruiken dezelfde prompt. Mistral NeMo introduceerde de Tekken-tokenizer, die minder tokens nodig heeft dan de oudere SentencePiece-tokenizer die in eerdere versies van Mistral Large werd gebruikt. Mistral Large 3 gebruikt nu ook Tekken, dus zouden beide voorbeelden hetzelfde aantal tokens moeten opleveren. 

> **Opmerking:** Mistral NeMo wordt niet langer aangeboden in de Microsoft Foundry-modelcatalogus. De tokenizer-voorbeelden hieronder worden lokaal uitgevoerd met het pakket `mistral-common`, dat het tokenizerbestand van elk model downloadt van Hugging Face. Er is dus geen modelimplementatie of API-sleutel nodig.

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

## Leren houdt hier niet op, vervolg je leertraject

Bekijk na het voltooien van deze les onze [Generative AI Learning-collectie](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van generatieve AI verder uit te breiden!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->