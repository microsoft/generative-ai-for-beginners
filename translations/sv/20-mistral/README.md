# Bygg med Mistral-modeller 

## Introduktion 

Den här lektionen går igenom: 
- Utforska de olika Mistral-modellerna 
- Förstå användningsområden och scenarier för varje modell 
- Utforska kodexempel som visar de unika funktionerna i varje modell. 

## Mistral-modellerna 

I den här lektionen utforskar vi tre olika Mistral-modeller: 
**Mistral Large**, **Mistral Small** och **Mistral Nemo**. 

De Mistral-övningar som körs via en värdtjänst nedan behöver uppdateras med avseende på livscykeln innan de kan användas under den sex månader långa granskningsperioden. Enligt kontrollen den **11 december 2026**, `Mistral-Large-3` är i förhandsversion utan publicerat slutdatum, och `mistral-small-2503` är redan föråldrad och tas ur bruk den **15 februari 2027**. Se [granskningen av leverantörens livscykel](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) innan du distribuerar.

Valen av genereringsmodell förblir oförändrade tills en kompatibel Mistral-ersättare har verifierats. Den föreslagna ersättaren för Small, `mistralai-mistral-small-4-119b-2603`, använder hanterad beräkning. I [guiden för hanterad beräkning](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) beskrivs samma `/openai/v1/` begärandeformat, men begäranden måste använda ett **distributionsnamn**, i stället för modell-ID:t i katalogen. Att API-formatet är detsamma fastställer inte det här specifika modellens samplingsbeteende eller stöd fram till **11 juni 2027**.

För att kunna genomföra övningen med den värdtjänstbaserade modellen behöver en ansvarig ha godkänt en Mistral-modell/version och körningsmall, acceleratorutrymme för hanterad beräkning, en inferensbudget och livscykelbevis för den värdtjänstvägen. Hanterad beräkning debiteras för tilldelade acceleratorer och har ett annat ansvar för innehållsfiltrering än det nuvarande värdtjänsterbjudandet. Tillhandahåll inte resurser bara för att få det gamla modellnamnet att fungera. `mistral-large-4-latest` är också i förhandsversion enligt den kontrollerade tidsplanen och är därför inte ett dokumenterat alternativ för sex månader. De lokala NeMo-/tokeniseringsövningarna för Large är separata: att ett värdtjänsterbjudande tas ur bruk innebär inte att nedladdade tokeniseringsfiler tas ur bruk.

Foundry Locals katalog innehåller `mistral-nemo-12b-instruct`. Den 11 december 2026
hämtade vi dess CPU-variant, `mistral-nemo-12b-instruct-generic-cpu:1` (cirka
7 GB), och testade den med Foundry Local CLI 0.14.0 och körningspaket 2.4.1. Den
besvarade en kort fråga och översatte en fras till spanska. En begäran som
erbjöd modellen ett funktionsverktyg misslyckades med ett serverfel, så förlita dig inte på
lokala verktygsanrop med den här varianten i den versionen. Dessa korta kontroller
validerar inte jämförelsen mellan Large och/Small eller hela hämtningsövningen. Den
[lokala kompatibilitetsmatrisen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
håller dessa funktions- och livscykelbegränsningar åtskilda.

> **Obs:** GitHub Models lades ned i slutet av juli 2026, så den här lektionen använder Microsoft Foundry Models. Här finns mer information om hur du använder [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) för att skapa prototyper med AI-modeller. 


## Mistral Large 3
Mistral Large 3 är för närvarande Mistrals flaggskeppsmodell och är utformad för företagsanvändning. På Microsoft Foundry är den tillgänglig med modell-ID:t `Mistral-Large-3`.

> **Obs:** Tidigare versioner av den här lektionen använde Mistral Large 2 (`Mistral-large-2407`). Den modellen och dess efterföljare `Mistral-large-2411` har tagits bort från Microsoft Foundry, så exemplen använder nu Mistral Large 3.

Jämfört med tidigare Mistral Large-versioner erbjuder modellen
-  Större kontextfönster – upp till 256k token
-  Öppna vikter under Apache 2.0-licensen med en gles blandning av experter (MoE) arkitektur
-  Stark flerspråkig prestanda – språk som stöds är engelska, franska, tyska, spanska, italienska, portugisiska, nederländska, ryska, kinesiska, japanska, koreanska, arabiska och hindi.

Med de här funktionerna är Mistral Large särskilt bra på 
- *generering med förstärkt hämtning (RAG)* – tack vare det större kontextfönstret
- *funktionsanrop* – modellen har inbyggt stöd för funktionsanrop, vilket möjliggör integrering med externa verktyg och API:er. Dessa anrop kan göras parallellt eller ett i taget i sekvens. 
- *kodgenerering* – modellen är särskilt bra på att generera Python, Java, TypeScript och C++. 

### RAG-exempel med Mistral Large 3 

I det här exemplet använder vi Mistral Large 3 för att köra ett RAG-mönster över ett textdokument. Frågan är skriven på koreanska och handlar om vad författaren gjorde innan hen började på college. 

Den använder `text-embedding-3-small` (Azure-versionen `1`) för att skapa inbäddningar av både dokumentet och frågan. En **inbäddning** är en lista med tal som representerar textens innebörd; FAISS söker igenom listorna efter liknande avsnitt. Detta ersätter Cohere-erbjudandet via värdtjänsten `embed-v-4-0` som tas ur bruk **1 juni 2027**, utan att ändra Mistral-genereringsövningen.

Distribuera inbäddningsmodellen i samma Foundry-resurs och ange `AZURE_INFERENCE_EMBEDDINGS_MODEL` dess distributionsnamn. Kör om hela hämtningscellen för att återskapa **alla** dokument- och frågevektorer och bygga om indexet. Även om två modeller ger samma antal värden är deras vektorer inte utbytbara. Den här ändringen av inbäddningsmodellen löser inte hindret för Mistral-genereringens livscykel.

Exemplen anropar Microsoft Foundry Models med `openai` Python-paketet (`pip install openai`) via Foundry-resursens OpenAI-kompatibla `/openai/v1/` slutpunkt. 

Prompten som skickas till Mistral-modellen innehåller både frågorna och de hämtade textavsnitt som liknar frågan. Modellen ger sedan ett svar på naturligt språk. 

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
Mistral Small är en annan modell i Mistrals modellfamilj och tillhör premium-/företagskategorin. Som namnet antyder är det här en liten språkmodell (SLM). Fördelarna med att använda Mistral Small är att den är: 
- Kostnadsbesparande jämfört med Mistrals LLM-modeller som Mistral Large och NeMo – 80 % lägre pris
- Låg latens – snabbare svar jämfört med Mistrals LLM-modeller
- Flexibel – kan distribueras i olika miljöer med färre begränsningar vad gäller nödvändiga resurser. 


Mistral Small passar utmärkt för: 
- Textbaserade uppgifter som sammanfattning, sentimentanalys och översättning. 
- Program där många förfrågningar görs, tack vare modellens kostnadseffektivitet 
- Koduppgifter med låg latens, som granskning och kodförslag 

> **Hinder för livscykeln:** `mistral-small-2503` blev föråldrad den **9 oktober 2026** och tas ur bruk den **15 februari 2027**. Starta inte en ny distribution för den här övningen. Kontrollera [Foundrys tidsplan för när modeller tas ur bruk](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); en ersättare måste uppfylla Mistral-målet med den här jämförelsen och ha ett verifierat API-kontrakt.

## Jämförelse mellan Mistral Small och Mistral Large 

Kör cellerna nedan för att visa skillnader i latens mellan Mistral Small och Large. 

Du bör se en skillnad i svarstider på 3–5 sekunder. Notera också svarens längd och stil för samma prompt.  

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

Mistral NeMo är en öppen modell som släppts under Apache 2.0-licensen. 

Den ses som en uppgradering av Mistrals tidigare LLM med öppen källkod, Mistral 7B. 

Några andra funktioner i NeMo-modellen är: 

- *Effektivare tokenisering:* Modellen använder tokeniseraren Tekken i stället för den vanligare tiktoken. Det ger bättre prestanda för fler språk och kod. 

- *Finjustering:* Basmodellen kan finjusteras. Det ger större flexibilitet för användningsområden där finjustering kan behövas. 

- *Funktionsanrop:* Mistral tränade NeMo för funktionsanrop, vilket innebär att modellen kan be din kod att köra ett verktyg. Även din körningsmiljö måste stödja verktygsanrop. I den här granskningen avvisade Foundry Local en begäran om ett funktionsverktyg för NeMo-varianten för CPU, så testa din egen konfiguration först.


### Jämförelse av tokeniserare 

I det här exemplet undersöker vi hur Mistral NeMo hanterar tokenisering jämfört med Mistral Large. 

Båda exemplen använder samma prompt. Mistral NeMo introducerade tokeniseraren Tekken, som kräver färre token än den äldre tokeniseraren SentencePiece som användes i tidigare versioner av Mistral Large. Mistral Large 3 använder nu också Tekken, så båda exemplen bör ge samma antal token. 

> **Obs:** Mistral NeMo erbjuds inte längre i Microsoft Foundrys modellkatalog. Tokeniseringsexemplen nedan körs lokalt med `mistral-common` paketet, som hämtar varje modells tokeniseringsfil från Hugging Face, så de kräver ingen modelldistribution eller API-nyckel.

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

## Lärandet slutar inte här – fortsätt resan

När du har slutfört den här lektionen kan du utforska vår [samling med utbildningsmaterial om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta fördjupa dina kunskaper om generativ AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->