# Bouwen met Mistral-modellen 

## Inleiding 

In deze les behandelen we: 
- De verschillende Mistral-modellen verkennen 
- De toepassingen en scenario's voor elk model begrijpen 
- Codevoorbeelden bekijken die de unieke functies van elk model laten zien. 

## De Mistral-modellen 

In deze les verkennen we 3 verschillende Mistral-modellen: 
**Mistral Large**, **Mistral Small** en **Mistral Nemo**. 

De onderstaande gehoste Mistral-oefeningen moeten worden bijgewerkt wat betreft hun levenscyclus voordat ze gedurende de beoordelingsperiode van zes maanden kunnen worden gebruikt. Volgens de controle op **11 december 2026**, `Mistral-Large-3` is in preview en heeft geen gepubliceerde uitfaseringsdatum, en `mistral-small-2503` is al afgeschaft en wordt uitgefaseerd op **15 februari 2027**. Zie de [beoordeling van de levenscyclus van de provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) voordat u implementeert.

De keuzes voor het generatiemodel blijven ongewijzigd totdat een compatibele Mistral-vervanger is geverifieerd. De voorgestelde vervanger voor Small, `mistralai-mistral-small-4-119b-2603`, gebruikt beheerde rekenkracht. De [handleiding voor beheerde rekenkracht](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) beschrijft dezelfde `/openai/v1/` aanvraagstructuur, maar aanvragen moeten een **implementatienaam**, gebruiken in plaats van de catalogusmodel-ID. Die gedeelde API-structuur bevestigt niet het specifieke samplinggedrag of de ondersteuning van dit model tot **11 juni 2027**.

Om de gehoste oefening weer bruikbaar te maken, heeft een beheerder een goedgekeurd Mistral-model nodig/versie en runtimesjabloon, acceleratorquota voor beheerde rekenkracht, een inferentiebudget en bewijs van de levenscyclus voor dat hostingtraject. Beheerde rekenkracht brengt kosten in rekening voor toegewezen accelerators en heeft andere verantwoordelijkheden voor contentfiltering dan het huidige gehoste aanbod; richt dit niet in alleen om de oude modelnaam te laten werken. `mistral-large-4-latest` is ook in preview volgens het gecontroleerde schema en is dus geen gedocumenteerd alternatief voor zes maanden. De lokale NeMo/Large-tokenizeroefeningen staan hier los van: het uitfaseren van een gehost aanbod betekent niet dat gedownloade tokenizerbestanden worden uitgefaseerd.

De catalogus van Foundry Local bevat `mistral-nemo-12b-instruct`. Op 11 december 2026
hebben we de CPU-variant gedownload, `mistral-nemo-12b-instruct-generic-cpu:1` (ongeveer
7 GB), en deze getest met Foundry Local CLI 0.14.0 en runtimepakket 2.4.1. Het
beantwoordde een korte prompt en vertaalde een zin naar het Spaans. Een aanvraag die
het model een functietool aanbood, mislukte met een serverfout. Vertrouw dus niet op
lokaal gebruik van tools met deze variant in die release. Deze korte controles
valideren niet de vergelijking tussen Large en/Small of de volledige ophaaloefening. De
[lokale compatibiliteitsmatrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
houdt deze beperkingen voor mogelijkheden en levenscyclus gescheiden.

> **Opmerking:** GitHub Models is eind juli 2026 uitgefaseerd; daarom gebruikt deze les Microsoft Foundry Models. Hier vindt u meer informatie over het gebruik van [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) om AI-modellen als prototype uit te proberen. 


## Mistral Large 3
Mistral Large 3 is momenteel het vlaggenschipmodel van Mistral en is ontworpen voor zakelijk gebruik. Op Microsoft Foundry is het beschikbaar met de model-ID `Mistral-Large-3`.

> **Opmerking:** In eerdere versies van deze les werd Mistral Large 2 gebruikt (`Mistral-large-2407`). Dat model en zijn opvolger `Mistral-large-2411` zijn uit Microsoft Foundry verwijderd; daarom gebruiken de voorbeelden nu Mistral Large 3.

Vergeleken met eerdere versies van Mistral Large biedt het model
-  Een groter contextvenster: maximaal 256k tokens
-  Open gewichten onder de Apache 2.0-licentie, met een sparse Mixture-of-Experts-architectuur (MoE) architectuur
-  Sterke meertalige prestaties: talen zijn onder andere Engels, Frans, Duits, Spaans, Italiaans, Portugees, Nederlands, Russisch, Chinees, Japans, Koreaans, Arabisch en Hindi.

Dankzij deze functies blinkt Mistral Large uit in 
- *Retrieval Augmented Generation (RAG)* – dankzij het grotere contextvenster
- *Functieaanroepen* – dit model heeft ingebouwde ondersteuning voor functieaanroepen, waardoor integratie met externe tools en API's mogelijk is. Deze aanroepen kunnen parallel of na elkaar in een reeks worden uitgevoerd. 
- *Codegeneratie* – dit model blinkt uit in het genereren van Python, Java, TypeScript en C++. 

### RAG-voorbeeld met Mistral Large 3 

In dit voorbeeld gebruiken we Mistral Large 3 om een RAG-patroon toe te passen op een tekstdocument. De vraag is in het Koreaans geschreven en gaat over de activiteiten van de auteur vóór diens studie aan de universiteit. 

Het gebruikt de `text-embedding-3-small` (Azure-versie `1`) om embeddings van zowel het document als de vraag te maken. Een **embedding** is een lijst getallen die de betekenis van tekst weergeven; FAISS doorzoekt die lijsten om vergelijkbare passages te vinden. Dit vervangt het gehoste Cohere `embed-v-4-0` aanbod, dat wordt uitgefaseerd op **1 juni 2027**, zonder de Mistral-generatieoefening te wijzigen.

Implementeer het embeddingmodel in dezelfde Foundry-resource en stel `AZURE_INFERENCE_EMBEDDINGS_MODEL` in op de implementatienaam ervan. Voer de volledige ophaalcel opnieuw uit om **alle** document- en queryvectoren opnieuw te genereren en de index opnieuw op te bouwen. Zelfs wanneer twee modellen hetzelfde aantal waarden produceren, zijn hun vectoren niet onderling uitwisselbaar. Deze wijziging van het embeddingmodel lost de blokkade rond de levenscyclus van Mistral-generatie niet op.

De voorbeelden roepen Microsoft Foundry Models aan met het `openai` Python-pakket (`pip install openai`) via het OpenAI-compatibele `/openai/v1/` eindpunt van de Foundry-resource. 

De prompt die naar het Mistral-model wordt gestuurd, bevat zowel de vragen als de opgehaalde fragmenten die op de vraag lijken. Het model geeft vervolgens een antwoord in natuurlijke taal. 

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
Mistral Small is een ander model uit de Mistral-familie, binnen de eersteklas/zakelijke categorie. Zoals de naam al aangeeft, is dit een klein taalmodel (SLM). De voordelen van Mistral Small zijn: 
- Kostenbesparing ten opzichte van Mistral-LLM's zoals Mistral Large en NeMo: 80% lagere prijs
- Lage latentie: sneller antwoord dan bij de LLM's van Mistral
- Flexibel: kan met minder beperkingen voor de vereiste resources in verschillende omgevingen worden geïmplementeerd. 


Mistral Small is zeer geschikt voor: 
- Teksttaken zoals samenvatten, sentimentanalyse en vertalen. 
- Toepassingen met veel aanvragen, dankzij de kosteneffectiviteit 
- Codeertaken met lage latentie, zoals codebeoordeling en codesuggesties 

> **Blokkade vanwege de levenscyclus:** `mistral-small-2503` is afgeschaft op **9 oktober 2026** en wordt uitgefaseerd op **15 februari 2027**. Start geen nieuwe implementatie voor deze oefening. Raadpleeg het [schema voor het uitfaseren van Foundry-modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); een vervanger moet het Mistral-doel van deze vergelijking behouden en een geverifieerd API-contract hebben.

## Mistral Small en Mistral Large vergelijken 

Voer de onderstaande cellen uit om de verschillen in latentie tussen Mistral Small en Large te zien. 

U zou een verschil in reactietijd van 3-5 seconden moeten zien. Let ook op de antwoordlengte en stijl bij dezelfde prompt.  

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

Het wordt beschouwd als een upgrade van het eerdere open-sourcetaalmodel van Mistral, Mistral 7B. 

Enkele andere functies van het NeMo-model zijn: 

- *Efficiëntere tokenisatie:* Dit model gebruikt de Tekken-tokenizer in plaats van de vaker gebruikte tiktoken. Hierdoor presteert het beter voor meer talen en code. 

- *Fijn afstemmen:* Het basismodel kan fijn worden afgestemd. Dit biedt meer flexibiliteit voor toepassingen waarvoor mogelijk fijnafstemming nodig is. 

- *Functieaanroepen:* Mistral heeft NeMo getraind voor functieaanroepen. Dat betekent dat het model uw code kan vragen om een tool uit te voeren. Uw runtime moet ook toolaanroepen ondersteunen. Tijdens deze beoordeling wees Foundry Local een aanvraag voor een functietool af voor de NeMo CPU-variant; test daarom eerst uw eigen configuratie.


### Tokenizers vergelijken 

In dit voorbeeld bekijken we hoe Mistral NeMo tokeniseert in vergelijking met Mistral Large. 

Beide voorbeelden gebruiken dezelfde prompt. Mistral NeMo introduceerde de Tekken-tokenizer, die minder tokens nodig heeft dan de oudere SentencePiece-tokenizer die eerdere versies van Mistral Large gebruikten. Mistral Large 3 gebruikt nu ook Tekken, dus beide voorbeelden zouden hetzelfde aantal tokens moeten opleveren. 

> **Opmerking:** Mistral NeMo wordt niet langer aangeboden in de Microsoft Foundry-modelcatalogus. De tokenizer-voorbeelden hieronder worden lokaal uitgevoerd met het `mistral-common` pakket, dat het tokenizerbestand van elk model downloadt van Hugging Face. Daarom zijn hiervoor geen modelimplementatie of API-sleutel nodig.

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

## Het leren stopt hier niet; zet uw reis voort

Bekijk na het voltooien van deze les onze [leercollectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om uw kennis van generatieve AI verder te verdiepen!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->