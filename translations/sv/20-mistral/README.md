# Bygga med Mistral-modeller 

## Introduktion 

Den här lektionen täcker: 
- Utforska de olika Mistral-modellerna 
- Förstå användningsfall och scenarier för varje modell 
- Utforska kodexempel som visar varje modells unika funktioner. 

## Mistral-modellerna 

I denna lektion kommer vi att utforska 3 olika Mistral-modeller: 
**Mistral Large**, **Mistral Small** och **Mistral Nemo**. 

Mistral Large och Mistral Small är tillgängliga på [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) och debiteras enligt användning på din Azure-prenumeration. Mistral NeMo erbjuds inte längre på Foundry, så den här lektionen använder endast dess tokeniserare, som körs lokalt utan ett API-anrop.

> **Obs:** GitHub Models avvecklades i slutet av juli 2026, så den här lektionen använder Microsoft Foundry Models. Här hittar du mer information om hur du använder [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) för att skapa prototyper med AI-modeller. 


## Mistral Large 3
Mistral Large 3 är för närvarande flaggskeppsmodellen från Mistral och är utformad för företagsanvändning. På Microsoft Foundry är den tillgänglig med modell-ID:t `Mistral-Large-3`.

> **Obs:** Tidigare versioner av den här lektionen använde Mistral Large 2 (`Mistral-large-2407`). Den modellen och dess efterföljare `Mistral-large-2411` har tagits bort från Microsoft Foundry, så exemplen använder nu Mistral Large 3.

Jämfört med tidigare versioner av Mistral Large erbjuder modellen
-  Större kontextfönster – upp till 256k token
-  Öppna vikter under Apache 2.0-licensen, med en gles blandning-av-experter-arkitektur (MoE)
-  Stark flerspråkig prestanda – språken omfattar: engelska, franska, tyska, spanska, italienska, portugisiska, nederländska, ryska, kinesiska, japanska, koreanska, arabiska och hindi.

Med dessa funktioner utmärker sig Mistral Large vid 
- *Retrieval Augmented Generation (RAG)* - tack vare det större kontextfönstret
- *Funktionanrop* - denna modell har inbyggda funktionanrop som möjliggör integration med externa verktyg och API:er. Dessa anrop kan göras parallellt eller i följd.
- *Kodgenerering* - denna modell är skicklig på Python, Java, TypeScript och C++ generering. 

### RAG-exempel med Mistral Large 3 

I det här exemplet använder vi Mistral Large 3 för att köra ett RAG-mönster över ett textdokument. Frågan är skriven på koreanska och handlar om vad författaren gjorde innan hen började på college. 

Den använder Cohere Embed v4-modellen (`embed-v-4-0`) för att skapa inbäddningar av textdokumentet såväl som frågan. I det här exemplet används Python-paketet faiss som vektordatabas. 

Exemplen anropar Microsoft Foundry Models med Python-paketet `openai` (`pip install openai`) via Foundry-resursens OpenAI-kompatibla `/openai/v1/`-slutpunkt. 

Prompen som skickas till Mistral-modellen inkluderar både frågorna och de hämtade textavsnitten som är liknande frågan. Modellen ger sedan ett svar på naturligt språk. 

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
Mistral Small är en annan modell i Mistral-familjen inom premiär-/företagskategorin. Som namnet antyder är detta en Small Language Model (SLM). Fördelarna med att använda Mistral Small är att den är: 
- Kostnadseffektiv jämfört med Mistral LLMs som Mistral Large och NeMo - 80% prisminskning
- Låg latens - snabbare respons jämfört med Mistrals LLMs
- Flexibel - kan distribueras över olika miljöer med färre begränsningar på resurser. 


Mistral Small är utmärkt för: 
- Textbaserade uppgifter såsom sammanfattning, sentimentanalys och översättning. 
- Applikationer där frekventa förfrågningar görs tack vare dess kostnadseffektivitet 
- Låg latens koduppgifter som granskning och kodförslag 

> **Obs:** Den ursprungliga `Mistral-small`-modellen har avvecklats i Microsoft Foundry. Exemplen använder `mistral-small-2503` (Mistral Small 3.1). Modeller avvecklas med tiden, så kontrollera [Foundrys schema för modellavveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) och använd den senaste tillgängliga Mistral Small-modellen i din Foundry-katalog om den här har avvecklats.

## Jämförelse mellan Mistral Small och Mistral Large 

För att visa skillnader i latens mellan Mistral Small och Large, kör cellerna nedan. 

Du bör se en skillnad i svarstider på 3-5 sekunder. Notera också skillnaden i svarens längd och stil på samma prompt.  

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

Den ses som en uppgradering av den tidigare öppen källkodens LLM från Mistral, Mistral 7B. 

Några andra funktioner hos NeMo-modellen är: 

- *Mer effektiv tokenisering:* Denna modell använder Tekken-tokenizer istället för den mer vanliga tiktoken. Detta ger bättre prestanda för fler språk och kod. 

- *Fintuning:* Basmodellen är tillgänglig för fintuning. Detta möjliggör större flexibilitet för användningsfall där fintuning kan behövas. 

- *Inbyggda funktionanrop* - Liksom Mistral Large har denna modell tränats på funktionanrop. Detta gör den unik som en av de första öppna källkodsmodellerna att göra det. 


### Jämförelse av tokenizers 

I detta exempel ska vi se hur Mistral NeMo hanterar tokenisering jämfört med Mistral Large. 

Båda exemplen använder samma prompt. Mistral NeMo introducerade Tekken-tokenizern, som behöver färre token än den äldre SentencePiece-tokenizern som användes i tidigare versioner av Mistral Large. Mistral Large 3 använder nu också Tekken, så du bör se att båda exemplen returnerar samma antal token. 

> **Obs:** Mistral NeMo erbjuds inte längre i Microsoft Foundrys modellkatalog. Tokenizerexemplen nedan körs lokalt med paketet `mistral-common`, som laddar ned varje modells tokenizerfil från Hugging Face, så de behöver ingen modelldistribution eller API-nyckel.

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

## Lärandet slutar inte här, fortsätt resan

Efter att ha avslutat denna lektion, kolla in vår [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta utveckla dina kunskaper inom Generativ AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->