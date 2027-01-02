# Byg med Mistral-modeller 

## Introduktion 

Denne lektion dækker: 
- Udforskning af de forskellige Mistral-modeller 
- Forståelse af anvendelsestilfælde og scenarier for hver model 
- Udforskning af kodeeksempler, der viser hver models unikke funktioner. 

## Mistral-modellerne 

I denne lektion udforsker vi 3 forskellige Mistral-modeller: 
**Mistral Large**, **Mistral Small** og **Mistral Nemo**. 

De hostede Mistral-øvelser nedenfor skal opdateres med hensyn til livscyklus, før de kan bruges i hele den seks måneder lange gennemgangsperiode. Som kontrolleret den **11. december 2026**, `Mistral-Large-3` er i forhåndsvisning uden offentliggjort udfasningsdato, og `mistral-small-2503` er allerede forældet og udfases den **15. februar 2027**. Se [gennemgangen af udbyderens livscyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) før udrulning.

Valgene af genereringsmodeller forbliver uændrede, indtil en kompatibel Mistral-erstatning er verificeret. Den foreslåede Small-erstatning `mistralai-mistral-small-4-119b-2603`, bruger administreret databehandling. Vejledningen til [administreret databehandling](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) beskriver den samme `/openai/v1/` anmodningsstruktur, men anmodninger skal bruge et **udrulningsnavn**, og ikke katalogets model-id. Den fælles API-struktur fastslår ikke denne bestemte models samplingadfærd eller understøttelse frem til den **11. juni 2027**.

For at få den hostede øvelse til at fungere skal en vedligeholder have godkendt en Mistral-model/version og runtime-skabelon, accelerator-kvote til administreret databehandling, et inferensbudget og dokumentation af livscyklussen for denne hostingsti. Administreret databehandling faktureres efter de tildelte acceleratorer og har andre ansvarsområder for indholdsfiltrering end det nuværende hostede tilbud. Klargør den ikke blot for at få det gamle modelnavn til at virke. `mistral-large-4-latest` er også i forhåndsvisning i den kontrollerede tidsplan og er derfor ikke et dokumenteret alternativ i seks måneder. De lokale NeMo-/Large-tokenizerøvelser er separate: Udfasning af et hostet tilbud medfører ikke, at downloadede tokenizerfiler udfases.

Foundry Locals katalog omfatter `mistral-nemo-12b-instruct`. Den 11. december 2026
downloadede vi dens CPU-variant, `mistral-nemo-12b-instruct-generic-cpu:1` (på cirka
7 GB), og testede den med Foundry Local CLI 0.14.0 og runtime-pakke 2.4.1. Den
besvarede en kort prompt og oversatte en sætning til spansk. En anmodning, der
tilbød modellen et funktionsværktøj, mislykkedes med en serverfejl, så stol ikke på
lokalt værktøjskald med denne variant i den version. Disse korte kontroller
validerer ikke Large-/Small-sammenligningen eller hele hentningsøvelsen. Den
[lokale kompatibilitetsmatrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
holder disse begrænsninger for funktioner og livscyklus adskilt.

> **Bemærk:** GitHub Models blev udfaset i slutningen af juli 2026, så denne lektion bruger Microsoft Foundry Models. Her kan du læse mere om, hvordan du bruger [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) til at lave prototyper med AI-modeller. 


## Mistral Large 3
Mistral Large 3 er i øjeblikket flagskibsmodellen fra Mistral og er udviklet til virksomheder. På Microsoft Foundry er den tilgængelig med model-id'et `Mistral-Large-3`.

> **Bemærk:** Tidligere versioner af denne lektion brugte Mistral Large 2 (`Mistral-large-2407`). Denne model og dens efterfølger `Mistral-large-2411` er blevet udfaset fra Microsoft Foundry, så eksemplerne bruger nu Mistral Large 3.

Sammenlignet med tidligere versioner af Mistral Large tilbyder modellen
-  Større kontekstvindue – op til 256.000 tokens
-  Åbne vægte under Apache 2.0-licensen med en sparsom blanding af eksperter (MoE) -arkitektur
-  Stærke flersprogede egenskaber – understøttede sprog omfatter engelsk, fransk, tysk, spansk, italiensk, portugisisk, hollandsk, russisk, kinesisk, japansk, koreansk, arabisk og hindi.

Med disse funktioner er Mistral Large særligt god til 
- *generering med augmentering via informationssøgning (RAG)* – takket være det større kontekstvindue
- *funktionskald* – modellen har indbygget understøttelse af funktionskald, hvilket gør det muligt at integrere eksterne værktøjer og API'er. Disse kald kan udføres både parallelt og efter hinanden i en sekvens. 
- *kodegenerering* – modellen er særligt god til generering af Python, Java, TypeScript og C++. 

### RAG-eksempel med Mistral Large 3 

I dette eksempel bruger vi Mistral Large 3 til at køre et RAG-mønster på et tekstdokument. Spørgsmålet er skrevet på koreansk og handler om forfatterens aktiviteter før college. 

Den bruger `text-embedding-3-small` (Azure-versionen `1`) til at oprette indlejringer af både dokumentet og spørgsmålet. En **indlejring** er en liste med tal, der repræsenterer tekstens betydning; FAISS søger i disse lister efter lignende tekststykker. Dette erstatter Cohere- `embed-v-4-0` tilbuddet, som udfases den **1. juni 2027**, uden at ændre Mistral-genereringsøvelsen.

Udrul indlejringsmodellen i den samme Foundry-ressource, og angiv `AZURE_INFERENCE_EMBEDDINGS_MODEL` dens udrulningsnavn. Kør hele hentningscellen igen for at generere **alle** dokument- og forespørgselsvektorerne på ny og genopbygge indekset. Selv når to modeller producerer det samme antal værdier, kan deres vektorer ikke bruges i flæng. Denne ændring af indlejringsmodellen løser ikke blokeringen af Mistral-genereringsmodellens livscyklus.

Eksemplerne kalder Microsoft Foundry Models med `openai` Python-pakken (`pip install openai`) via Foundry-ressourcens OpenAI-kompatible `/openai/v1/` slutpunkt. 

Prompten, der sendes til Mistral-modellen, indeholder både spørgsmålene og de hentede tekststykker, der ligner spørgsmålet. Modellen giver derefter et svar i naturligt sprog. 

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
Mistral Small er en anden model i Mistral-modelfamilien inden for premium-/virksomhedskategorien. Som navnet antyder, er denne model en lille sprogmodel (SLM). Fordelene ved at bruge Mistral Small er, at den er: 
- Omkostningsbesparende sammenlignet med Mistrals LLM'er som Mistral Large og NeMo – 80 % lavere pris
- Lav latenstid – hurtigere svar end Mistrals LLM'er
- Fleksibel – kan udrulles på tværs af forskellige miljøer med færre begrænsninger i forhold til de nødvendige ressourcer. 


Mistral Small er velegnet til: 
- Tekstbaserede opgaver som opsummering, sentimentanalyse og oversættelse. 
- Programmer, hvor der foretages hyppige anmodninger, takket være modellens omkostningseffektivitet 
- Kodeopgaver med lav latenstid, f.eks. gennemgang og kodeforslag 

> **Blokering af livscyklus:** `mistral-small-2503` blev forældet den **9. oktober 2026** og udfases den **15. februar 2027**. Start ikke en ny udrulning til denne øvelse. Se [Foundrys tidsplan for modeludfasning](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); en erstatning skal bevare Mistral-formålet med denne sammenligning og have en verificeret API-kontrakt.

## Sammenligning af Mistral Small og Mistral Large 

Kør cellerne nedenfor for at vise forskellene i latenstid mellem Mistral Small og Large. 

Du bør kunne se en forskel i svartider på 3-5 sekunder. Bemærk også svarenes længde og stil med den samme prompt.  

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

Mistral NeMo er en åben model, der er udgivet under Apache 2.0-licensen. 

Den betragtes som en opgradering af den tidligere open source-LLM fra Mistral, Mistral 7B. 

Nogle andre funktioner i NeMo-modellen er: 

- *Mere effektiv tokenisering:* Denne model bruger Tekken-tokenizeren i stedet for den mere udbredte tiktoken. Det giver bedre ydeevne på flere sprog og med kode. 

- *Finjustering:* Grundmodellen er tilgængelig til finjustering. Det giver større fleksibilitet til anvendelsestilfælde, hvor finjustering kan være nødvendig. 

- *Funktionskald:* Mistral trænede NeMo til funktionskald, hvilket betyder, at modellen kan bede din kode om at køre et værktøj. Dit runtime-miljø skal også understøtte værktøjskald. I denne gennemgang afviste Foundry Local en anmodning om et funktionsværktøj for NeMos CPU-variant, så test din egen opsætning først.


### Sammenligning af tokenizere 

I dette eksempel ser vi på, hvordan Mistral NeMo håndterer tokenisering sammenlignet med Mistral Large. 

Begge eksempler bruger den samme prompt. Mistral NeMo introducerede Tekken-tokenizeren, som kræver færre tokens end den ældre SentencePiece-tokenizer, der blev brugt i tidligere versioner af Mistral Large. Mistral Large 3 bruger nu også Tekken, så begge eksempler bør returnere det samme antal tokens. 

> **Bemærk:** Mistral NeMo tilbydes ikke længere i Microsoft Foundrys modelkatalog. Tokenizereksemplerne nedenfor køres lokalt med `mistral-common` pakken, som downloader hver models tokenizerfil fra Hugging Face, så de ikke kræver en modeludrulning eller API-nøgle.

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

## Læringen stopper ikke her – fortsæt rejsen

Når du har gennemført denne lektion, kan du se vores [samling af læringsmateriale om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at fortsætte med at udvide din viden om generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->