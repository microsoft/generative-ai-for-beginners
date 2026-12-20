# Bygg med Mistral-modeller 

## Introduksjon 

Denne leksjonen tar for seg: 
- Utforsking av de ulike Mistral-modellene 
- Forstå bruksområdene og scenarioene for hver modell 
- Utforsking av kodeeksempler som viser de unike funksjonene til hver modell. 

## Mistral-modellene 

I denne leksjonen skal vi utforske tre forskjellige Mistral-modeller: 
**Mistral Large**, **Mistral Small** og **Mistral Nemo**. 

De vertsbaserte Mistral-øvelsene nedenfor trenger en oppdatering av livssyklusen før de kan brukes gjennom den seks måneder lange gjennomgangsperioden. Slik status var **11. desember 2026**, `Mistral-Large-3` er i forhåndsversjon uten noen publisert dato for avvikling, og `mistral-small-2503` er allerede avviklet og tas ut av bruk **15. februar 2027**. Se gjennom [gjennomgangen av leverandørens livssyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) før distribusjon.

Valgene av genereringsmodell forblir uendret til en kompatibel Mistral-erstatning er verifisert. Den foreslåtte erstatningen for Small, `mistralai-mistral-small-4-119b-2603`, bruker administrert databehandling. Veiledningen for [administrert databehandling](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) beskriver samme `/openai/v1/` forespørselsformat, men forespørsler må bruke et **distribusjonsnavn**, og ikke modell-ID-en fra katalogen. Det at API-formatet er det samme, dokumenterer ikke denne bestemte modellens samplingatferd eller støtte frem til **11. juni 2027**.

For å få den vertsbaserte øvelsen i gang trenger en vedlikeholder en godkjent Mistral-modell/versjon og kjøretidsmal, akseleratorkvote for administrert databehandling, et inferensbudsjett og dokumentasjon av livssyklusen for denne vertstjenesten. Administrert databehandling faktureres for tildelte akseleratorer og har andre ansvarsforhold for innholdsfiltrering enn det nåværende vertstilbudet. Ikke klargjør dette bare for å få det gamle modellnavnet til å fungere. `mistral-large-4-latest` er også i forhåndsversjon i den gjennomgåtte planen, så den er ikke et dokumentert alternativ for seks måneder. De lokale NeMo-/Large-tokeniseringsøvelsene er separate: at et vertstilbud avvikles, betyr ikke at nedlastede tokeniseringsfiler avvikles.

Foundry Locals katalog inneholder `mistral-nemo-12b-instruct`. Den 11. desember 2026
lastet vi ned CPU-varianten av den, `mistral-nemo-12b-instruct-generic-cpu:1` (omtrent
7 GB), og testet den med Foundry Local CLI 0.14.0 og kjøretidspakken 2.4.1. Den
besvarte en kort instruks og oversatte en frase til spansk. En forespørsel som
ba modellen om å bruke et funksjonsverktøy, mislyktes med en serverfeil, så ikke stol på
lokalt verktøykall med denne varianten i den versjonen. Disse korte testene
validerer ikke sammenligningen mellom Large og/Small eller hele søkeøvelsen. Den
[lokale kompatibilitetsmatrisen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
holder disse begrensningene for funksjoner og livssyklus atskilt.

> **Merk:** GitHub Models ble avviklet i slutten av juli 2026, så denne leksjonen bruker Microsoft Foundry Models. Her finner du mer informasjon om hvordan du bruker [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) til å lage prototyper med AI-modeller. 


## Mistral Large 3
Mistral Large 3 er for øyeblikket flaggskipmodellen fra Mistral og er utviklet for bedriftsbruk. På Microsoft Foundry er den tilgjengelig med modell-ID-en `Mistral-Large-3`.

> **Merk:** Tidligere versjoner av denne leksjonen brukte Mistral Large 2 (`Mistral-large-2407`). Denne modellen og etterfølgeren `Mistral-large-2411` er blitt fjernet fra Microsoft Foundry, så eksemplene bruker nå Mistral Large 3.

Sammenlignet med tidligere Mistral Large-versjoner tilbyr modellen
-  større kontekstvindu – opptil 256k tokener
-  åpne vekter under Apache 2.0-lisensen, med en sparsom blanding av eksperter (MoE) -arkitektur
-  sterk flerspråklig ytelse – språkene omfatter engelsk, fransk, tysk, spansk, italiensk, portugisisk, nederlandsk, russisk, kinesisk, japansk, koreansk, arabisk og hindi.

Med disse funksjonene er Mistral Large svært god til 
- *generering med utvidet innhenting (RAG)* – takket være det større kontekstvinduet
- *funksjonskall* – denne modellen har innebygd støtte for funksjonskall, som gjør det mulig å integrere eksterne verktøy og API-er. Disse kallene kan utføres parallelt eller etter hverandre i en sekvens. 
- *kodegenerering* – denne modellen er svært god til å generere Python, Java, TypeScript og C++. 

### RAG-eksempel med Mistral Large 3 

I dette eksemplet bruker vi Mistral Large 3 til å kjøre et RAG-mønster over et tekstdokument. Spørsmålet er skrevet på koreansk og spør om hva forfatteren gjorde før college. 

Den bruker `text-embedding-3-small` (Azure-versjonen `1`) til å lage embedding-er av både dokumentet og spørsmålet. En **embedding** er en liste med tall som representerer betydningen av tekst; FAISS søker gjennom listene etter lignende tekstpassasjer. Dette erstatter Cohere- `embed-v-4-0` tilbudet, som avvikles **1. juni 2027**, uten å endre Mistral-genereringseksemplet.

Distribuer embedding-modellen i den samme Foundry-ressursen, og angi `AZURE_INFERENCE_EMBEDDINGS_MODEL` som distribusjonsnavnet. Kjør hele cellen for informasjonsinnhenting på nytt for å regenerere **alle** dokument- og spørrevektorene og bygge opp indeksen på nytt. Selv når to modeller produserer samme antall verdier, kan ikke vektorene brukes om hverandre. Denne endringen av embedding-modell løser ikke hindringen knyttet til livssyklusen for Mistral-generering.

Eksemplene kaller Microsoft Foundry Models med `openai` Python-pakken (`pip install openai`) via det OpenAI-kompatible `/openai/v1/` endepunktet til Foundry-ressursen. 

Instruksen som sendes til Mistral-modellen, inneholder både spørsmålene og tekstutdragene som ble hentet fordi de ligner på spørsmålet. Modellen gir deretter et svar på naturlig språk. 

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
Mistral Small er en annen modell i Mistral-modellfamilien, i premium-/bedriftskategorien. Som navnet antyder, er denne modellen en liten språkmodell (SLM). Fordelene ved å bruke Mistral Small er at den er: 
- kostnadsbesparende sammenlignet med Mistrals LLM-er, som Mistral Large og NeMo – 80 % lavere pris
- lav latenstid – raskere svar enn Mistrals LLM-er
- fleksibel – kan distribueres på tvers av ulike miljøer med færre begrensninger på nødvendige ressurser. 


Mistral Small passer godt til: 
- tekstbaserte oppgaver som oppsummering, sentimentanalyse og oversettelse. 
- applikasjoner med hyppige forespørsler, takket være kostnadseffektiviteten 
- kodeoppgaver med lav latenstid, som kodegjennomgang og kodeforslag 

> **Hindring knyttet til livssyklusen:** `mistral-small-2503` ble avviklet **9. oktober 2026** og tas ut av bruk **15. februar 2027**. Ikke start en ny distribusjon for denne øvelsen. Sjekk [planen for avvikling av Foundry-modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); en erstatning må ivareta målet med Mistral-sammenligningen og ha en verifisert API-kontrakt.

## Sammenligning av Mistral Small og Mistral Large 

Kjør cellene nedenfor for å vise forskjellene i latenstid mellom Mistral Small og Large. 

Du bør se en forskjell i svartid på 3–5 sekunder. Legg også merke til svarlengden og stilen med samme instruks.  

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

Mistral NeMo er en åpen modell utgitt under Apache 2.0-lisensen. 

Den regnes som en oppgradering av den tidligere åpen kildekode-LLM-en fra Mistral, Mistral 7B. 

Noen andre funksjoner ved NeMo-modellen er: 

- *mer effektiv tokenisering:* Denne modellen bruker Tekken-tokenizeren i stedet for den vanligere tiktoken. Dette gir bedre ytelse på flere språk og for kode. 

- *finjustering:* Grunnmodellen er tilgjengelig for finjustering. Dette gir større fleksibilitet for bruksområder der finjustering kan være nødvendig. 

- *funksjonskall:* Mistral trente NeMo for funksjonskall, noe som betyr at modellen kan be koden din om å kjøre et verktøy. Kjøretidsmiljøet ditt må også støtte verktøykall. I denne gjennomgangen avviste Foundry Local en forespørsel om et funksjonsverktøy for NeMo CPU-varianten, så test ditt eget oppsett først.


### Sammenligning av tokenizere 

I dette eksemplet skal vi se på hvordan Mistral NeMo håndterer tokenisering sammenlignet med Mistral Large. 

Begge eksemplene bruker samme instruks. Mistral NeMo introduserte Tekken-tokenizeren, som trenger færre tokener enn den eldre SentencePiece-tokenizeren som ble brukt i tidligere versjoner av Mistral Large. Mistral Large 3 bruker nå også Tekken, så du bør se at begge eksemplene returnerer samme antall tokener. 

> **Merk:** Mistral NeMo tilbys ikke lenger i Microsoft Foundry-modellkatalogen. Tokeniseringseksemplene nedenfor kjøres lokalt med `mistral-common` pakken, som laster ned hver modells tokeniseringsfil fra Hugging Face, så de trenger ikke en modelldistribusjon eller API-nøkkel.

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

## Læringen stopper ikke her – fortsett reisen

Når du har fullført denne leksjonen, kan du ta en titt på vår [læringssamling om generativ KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å utvide kunnskapen din om generativ KI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->