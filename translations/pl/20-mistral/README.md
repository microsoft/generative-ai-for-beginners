# Tworzenie aplikacji z modelami Mistral 

## Wprowadzenie 

Ta lekcja obejmuje: 
- Poznanie różnych modeli Mistral 
- Zrozumienie zastosowań i scenariuszy użycia poszczególnych modeli 
- Poznanie przykładów kodu prezentujących wyjątkowe funkcje poszczególnych modeli. 

## Modele Mistral 

W tej lekcji przyjrzymy się trzem różnym modelom Mistral: 
**Mistral Large**, **Mistral Small** i **Mistral Nemo**. 

Poniższe ćwiczenia z hostowanymi modelami Mistral wymagają aktualizacji cyklu życia, zanim będzie można z nich korzystać przez cały sześciomiesięczny okres przeglądu. Według stanu na **11 grudnia 2026 r.**, `Mistral-Large-3` ma status wersji zapoznawczej i nie ma opublikowanej daty wycofania, a `mistral-small-2503` jest już przestarzały i zostanie wycofany **15 lutego 2027 r.**. Zobacz [przegląd cyklu życia u dostawcy](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) przed wdrożeniem.

Dostępne modele generujące pozostają bez zmian do czasu zweryfikowania zgodnego zamiennika Mistral. Sugerowany zamiennik Small, `mistralai-mistral-small-4-119b-2603`, korzysta z zarządzanych zasobów obliczeniowych. Przewodnik dotyczący [zarządzanych zasobów obliczeniowych](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) opisuje ten sam `/openai/v1/` format żądania, ale żądania muszą używać nazwy **wdrożenia**, , a nie identyfikatora modelu z katalogu. Zgodność formatu API nie potwierdza zachowania tego konkretnego modelu podczas próbkowania ani jego dostępności do **11 czerwca 2027 r.**.

Aby odblokować ćwiczenie z hostowanym modelem, opiekun musi uzyskać zatwierdzoną wersję modelu Mistral/oraz szablon środowiska uruchomieniowego, limit przydziału akceleratorów dla zarządzanych zasobów obliczeniowych, budżet na wnioskowanie i dokumentację cyklu życia dla tej ścieżki hostingu. Zarządzane zasoby obliczeniowe są rozliczane na podstawie przydzielonych akceleratorów, a odpowiedzialność za filtrowanie treści jest w ich przypadku inna niż w obecnej ofercie hostowanej; nie przydzielaj ich tylko po to, by stara nazwa modelu znów działała. `mistral-large-4-latest` Lokalne ćwiczenia z tokenizatorem NeMo/Large są odrębną kwestią: wycofanie oferty hostowanej nie oznacza wycofania pobranych plików tokenizatora.

Katalog Foundry Local zawiera `mistral-nemo-12b-instruct`. W dniu 11 grudnia 2026 r.
pobraliśmy jego wariant CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (o rozmiarze około
7 GB), i przetestowaliśmy go za pomocą Foundry Local CLI 0.14.0 oraz pakietu środowiska uruchomieniowego 2.4.1. Model
odpowiedział na krótkie polecenie i przetłumaczył wyrażenie na hiszpański. Żądanie, w którym
udostępniono modelowi narzędzie funkcyjne, zakończyło się błędem serwera, dlatego w tej wersji nie należy polegać na
lokalnym wywoływaniu narzędzi w tym wariancie. Te krótkie testy nie
weryfikują porównania Large i/Small ani całego ćwiczenia z wyszukiwaniem. Macierz
[zgodności lokalnej](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
oddzielnie opisuje te ograniczenia dotyczące funkcji i cyklu życia.

> **Uwaga:** Usługa GitHub Models została wycofana z końcem lipca 2026 r., dlatego w tej lekcji korzystamy z Microsoft Foundry Models. Więcej informacji o prototypowaniu z wykorzystaniem modeli AI znajdziesz tutaj: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) . 


## Mistral Large 3
Mistral Large 3 to obecnie flagowy model firmy Mistral, zaprojektowany z myślą o zastosowaniach korporacyjnych. W usłudze Microsoft Foundry jest dostępny pod identyfikatorem modelu `Mistral-Large-3`.

> **Uwaga:** Wcześniejsze wersje tej lekcji korzystały z modelu Mistral Large 2 (`Mistral-large-2407`). Ten model i jego następca `Mistral-large-2411` zostały wycofane z Microsoft Foundry, dlatego w przykładach używamy teraz modelu Mistral Large 3.

W porównaniu z wcześniejszymi wersjami Mistral Large model oferuje
-  Większe okno kontekstowe — do 256 tys. tokenów
-  Otwarte wagi na licencji Apache 2.0, z wykorzystaniem rzadkiej architektury mieszanki ekspertów (MoE) architektura
-  Wysoką jakość obsługi wielu języków — obejmuje między innymi angielski, francuski, niemiecki, hiszpański, włoski, portugalski, niderlandzki, rosyjski, chiński, japoński, koreański, arabski i hindi.

Dzięki tym funkcjom Mistral Large doskonale sprawdza się w 
- *generowaniu wspomaganym wyszukiwaniem (RAG)* — dzięki większemu oknu kontekstowemu
- *wywoływaniu funkcji* — model natywnie obsługuje wywoływanie funkcji, co umożliwia integrację z zewnętrznymi narzędziami i interfejsami API. Wywołania można wykonywać równolegle albo jedno po drugim, sekwencyjnie. 
- *generowaniu kodu* — model doskonale radzi sobie z generowaniem kodu w językach Python, Java, TypeScript i C++. 

### Przykład RAG z użyciem Mistral Large 3 

W tym przykładzie wykorzystujemy Mistral Large 3 do zastosowania wzorca RAG do dokumentu tekstowego. Pytanie jest napisane po koreańsku i dotyczy zajęć autora przed rozpoczęciem studiów. 

Wykorzystuje on `text-embedding-3-small` (wersję Azure `1`) do tworzenia osadzeń zarówno dokumentu, jak i pytania. Osadzenie **wektorowe** to lista liczb reprezentujących znaczenie tekstu; FAISS wyszukuje w tych listach podobne fragmenty. Zastępuje to hostowaną `embed-v-4-0` ofertę Cohere, która zostanie wycofana **1 czerwca 2027 r.**, bez zmian w ćwiczeniu dotyczącym generowania przez Mistral.

Wdróż model osadzający w tym samym zasobie Foundry i ustaw wartość `AZURE_INFERENCE_EMBEDDINGS_MODEL` na nazwę jego wdrożenia. Uruchom ponownie całą komórkę wyszukiwania, aby ponownie wygenerować **wszystkie** wektory dokumentów i zapytań oraz odbudować indeks. Nawet jeśli dwa modele generują taką samą liczbę wartości, ich wektory nie są wymienne. Zmiana modelu osadzającego nie rozwiązuje problemu cyklu życia modelu generującego Mistral.

Przykłady wywołują Microsoft Foundry Models za pomocą pakietu `openai` Python (`pip install openai`) przez zgodny z OpenAI `/openai/v1/` punkt końcowy zasobu Foundry. 

Polecenie wysyłane do modelu Mistral zawiera zarówno pytania, jak i fragmenty pobrane ze względu na ich podobieństwo do pytania. Model generuje następnie odpowiedź w języku naturalnym. 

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
Mistral Small to kolejny model z rodziny Mistral, należący do kategorii modeli klasy premium dla/przedsiębiorstw. Jak sugeruje nazwa, jest to mały model językowy (SLM). Zaletami korzystania z Mistral Small są: 
- Niższy koszt w porównaniu z dużymi modelami językowymi Mistral, takimi jak Mistral Large i NeMo — cena niższa o 80%
- Niskie opóźnienie — szybsze odpowiedzi w porównaniu z dużymi modelami językowymi Mistral
- Elastyczność — możliwość wdrażania w różnych środowiskach przy mniejszych wymaganiach dotyczących zasobów. 


Mistral Small doskonale nadaje się do: 
- zadań związanych z tekstem, takich jak podsumowywanie, analiza nastrojów i tłumaczenie. 
- aplikacji, w których często wysyła się żądania, dzięki niskiemu kosztowi 
- zadań związanych z kodem, wymagających niskiego opóźnienia, takich jak przegląd kodu i sugerowanie poprawek 

> **Blokada związana z cyklem życia:** `mistral-small-2503` został uznany za przestarzały **9 października 2026 r.** i zostanie wycofany **15 lutego 2027 r.**. Nie rozpoczynaj nowego wdrożenia na potrzeby tego ćwiczenia. Sprawdź [harmonogram wycofywania modeli Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); zamiennik musi zachować cel tego porównania dotyczący Mistral i mieć zweryfikowaną umowę API.

## Porównanie Mistral Small i Mistral Large 

Aby zobaczyć różnice w opóźnieniu między Mistral Small i Large, uruchom poniższe komórki. 

Powinna być widoczna różnica w czasie odpowiedzi wynosząca 3–5 sekund. Zwróć też uwagę na długość i styl odpowiedzi dla tego samego polecenia.  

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

Mistral NeMo to otwarty model opublikowany na licencji Apache 2.0. 

Jest uznawany za ulepszenie wcześniejszego otwartoźródłowego dużego modelu językowego firmy Mistral — Mistral 7B. 

Inne cechy modelu NeMo to: 

- *Wydajniejsza tokenizacja:* Model używa tokenizatora Tekken zamiast powszechniej stosowanego tiktoken. Zapewnia to lepszą obsługę większej liczby języków i kodu. 

- *Dostrajanie:* Dostępny jest model bazowy, który można dostrajać. Daje to większą elastyczność w zastosowaniach, w których dostrajanie może być potrzebne. 

- *Wywoływanie funkcji:* Firma Mistral trenowała model NeMo pod kątem wywoływania funkcji, dzięki czemu model może zlecać kodowi uruchomienie narzędzia. Środowisko uruchomieniowe również musi obsługiwać wywołania narzędzi. W ramach tego przeglądu Foundry Local odrzuciło żądanie użycia narzędzia funkcyjnego przez wariant NeMo CPU, dlatego najpierw przetestuj własną konfigurację.


### Porównanie tokenizatorów 

W tym przykładzie sprawdzimy, jak Mistral NeMo obsługuje tokenizację w porównaniu z Mistral Large. 

Oba przykłady używają tego samego polecenia. W Mistral NeMo wprowadzono tokenizator Tekken, który wymaga mniej tokenów niż starszy tokenizator SentencePiece używany we wcześniejszych wersjach Mistral Large. Mistral Large 3 również korzysta teraz z Tekken, więc oba przykłady powinny zwrócić tę samą liczbę tokenów. 

> **Uwaga:** Model Mistral NeMo nie jest już dostępny w katalogu modeli Microsoft Foundry. Poniższe przykłady tokenizatora działają lokalnie z użyciem pakietu `mistral-common` , który pobiera plik tokenizatora każdego modelu z Hugging Face, więc nie wymagają wdrożenia modelu ani klucza API.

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

## Nauka na tym się nie kończy — kontynuuj swoją podróż

Po ukończeniu tej lekcji zapoznaj się z naszą kolekcją [materiałów do nauki generatywnej sztucznej inteligencji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , aby dalej rozwijać swoją wiedzę na temat generatywnej sztucznej inteligencji!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->