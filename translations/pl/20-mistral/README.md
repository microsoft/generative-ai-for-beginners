# Budowanie z modelami Mistral

## Wprowadzenie

Ta lekcja obejmie:
- Eksplorację różnych modeli Mistral
- Zrozumienie zastosowań i scenariuszy dla każdego modelu
- Przegląd przykładów kodu pokazujących unikalne cechy każdego modelu.

## Modele Mistral

W tej lekcji zapoznamy się z 3 różnymi modelami Mistral:
**Mistral Large**, **Mistral Small** oraz **Mistral Nemo**.

Mistral Large i Mistral Small są dostępne w usłudze [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) i są rozliczane w modelu płatności za użycie na Twojej subskrypcji Azure. Mistral NeMo nie jest już oferowany w Foundry, dlatego w tej lekcji używany jest wyłącznie jego tokenizator, który działa lokalnie bez wywołania API.

> **Uwaga:** Usługa GitHub Models została wycofana pod koniec lipca 2026 r., dlatego w tej lekcji korzystamy z Microsoft Foundry Models. Więcej informacji o korzystaniu z [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) do tworzenia prototypów z użyciem modeli AI znajdziesz tutaj. 


## Mistral Large 3
Mistral Large 3 jest obecnie flagowym modelem firmy Mistral i został zaprojektowany z myślą o zastosowaniach korporacyjnych. W usłudze Microsoft Foundry jest dostępny pod identyfikatorem modelu `Mistral-Large-3`.

> **Uwaga:** We wcześniejszych wersjach tej lekcji używano modelu Mistral Large 2 (`Mistral-large-2407`). Ten model i jego następca `Mistral-large-2411` zostały wycofane z Microsoft Foundry, dlatego w przykładach używany jest teraz Mistral Large 3.

W porównaniu z wcześniejszymi wersjami Mistral Large model oferuje
-  Większe okno kontekstu — do 256 tys. tokenów
-  Otwarte wagi na licencji Apache 2.0, architektura z rzadką mieszanką ekspertów (MoE)
-  Wysoka skuteczność w wielu językach — obsługiwane języki: angielski, francuski, niemiecki, hiszpański, włoski, portugalski, niderlandzki, rosyjski, chiński, japoński, koreański, arabski i hindi.

Dzięki tym cechom Mistral Large wyróżnia się w:
- *Retrieval Augmented Generation (RAG)* – dzięki większemu oknu kontekstu
- *Wywoływanie funkcji* – ten model posiada natywne wywoływanie funkcji, które umożliwia integrację z narzędziami i API zewnętrznymi. Wywołania te mogą być wykonywane równolegle lub kolejno, jedno po drugim.
- *Generowanie kodu* – model świetnie radzi sobie z generowaniem w Pythonie, Javie, TypeScript i C++.

### Przykład RAG z użyciem Mistral Large 3 

W tym przykładzie używamy Mistral Large 3 do zastosowania wzorca RAG do dokumentu tekstowego. Pytanie jest napisane po koreańsku i dotyczy aktywności autora przed rozpoczęciem studiów. 

Używa modelu Cohere Embed v4 (`embed-v-4-0`) do tworzenia osadzeń dokumentu tekstowego, a także pytania. W tym przykładzie używa pakietu Python faiss jako magazynu wektorów. 

Przykłady wywołują modele Microsoft Foundry za pomocą pakietu Python `openai` (`pip install openai`) przez zgodny z OpenAI punkt końcowy `/openai/v1/` zasobu Foundry. 

Podpowiedź wysłana do modelu Mistral zawiera zarówno pytania, jak i pobrane fragmenty podobne do pytania. Model następnie udziela odpowiedzi w języku naturalnym.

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
Mistral Small to kolejny model z rodziny Mistral, należący do kategorii premier/enterprise. Jak sama nazwa wskazuje, jest to mały model językowy (SLM). Zalety korzystania z Mistral Small to:
- Oszczędność kosztów w porównaniu z dużymi modelami Mistral, takimi jak Mistral Large i NeMo – spadek ceny o 80%
- Niskie opóźnienia – szybsza odpowiedź w porównaniu z dużymi modelami LLM Mistral
- Elastyczność – może być wdrażany w różnych środowiskach z mniejszymi wymaganiami dotyczącymi zasobów.


Mistral Small sprawdza się znakomicie do:
- Zadań opartych na tekście, takich jak streszczanie, analiza sentymentu i tłumaczenie.
- Aplikacji, w których są często składane żądania ze względu na opłacalność
- Zadań kodowania o niskich opóźnieniach, takich jak przeglądanie i sugestie kodu

> **Uwaga:** Oryginalny model `Mistral-small` został wycofany z Microsoft Foundry. W przykładach użyto `mistral-small-2503` (Mistral Small 3.1). Modele są z czasem wycofywane, dlatego sprawdź [harmonogram wycofywania modeli Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) i użyj najnowszego modelu Mistral Small dostępnego w katalogu Foundry, jeśli ten model został już wycofany.

## Porównanie Mistral Small i Mistral Large

Aby pokazać różnice w opóźnieniach między Mistral Small a Large, uruchom poniższe komórki.

Powinieneś zauważyć różnicę w czasach odpowiedzi od 3 do 5 sekund. Zwróć także uwagę na długość i styl odpowiedzi na ten sam prompt.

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

Mistral NeMo to otwarty model udostępniony na licencji Apache 2.0. 

Jest traktowany jako ulepszenie wcześniejszego otwartego modelu LLM Mistral, Mistral 7B.

Niektóre inne cechy modelu NeMo to:

- *Wydajniejsza tokenizacja:* Ten model używa tokenizera Tekken zamiast częściej stosowanego tiktoken. Pozwala to na lepszą wydajność w większej liczbie języków i kodu.

- *Dostrajanie:* Model bazowy jest dostępny do dostrajania. Pozwala to na większą elastyczność w zastosowaniach, gdzie może być potrzebne dostrajanie.

- *Natywne wywoływanie funkcji* – podobnie jak Mistral Large, ten model był trenowany na wywoływaniu funkcji. Czyni go to wyjątkowym jako jeden z pierwszych otwartych modeli, który to umożliwia.


### Porównanie tokenizatorów

W tym przykładzie zobaczymy, jak Mistral NeMo radzi sobie z tokenizacją w porównaniu do Mistral Large.

Obie próbki otrzymują ten sam prompt. Mistral NeMo wprowadził tokenizer Tekken, który wymaga mniejszej liczby tokenów niż starszy tokenizer SentencePiece używany we wcześniejszych wersjach Mistral Large. Mistral Large 3 również korzysta teraz z Tekken, więc obie próbki powinny zwrócić tę samą liczbę tokenów. 

> **Uwaga:** Mistral NeMo nie jest już dostępny w katalogu modeli Microsoft Foundry. Poniższe przykłady tokenizera działają lokalnie z pakietem `mistral-common`, który pobiera plik tokenizera każdego modelu z Hugging Face, więc nie wymagają wdrożenia modelu ani klucza API.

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

## Nauka na tym się nie kończy, kontynuuj podróż

Po ukończeniu tej lekcji sprawdź naszą [kolekcję nauki Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby dalej rozwijać swoją wiedzę o Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->