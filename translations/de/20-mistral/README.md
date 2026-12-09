# Arbeiten mit Mistral-Modellen

## Einführung

Diese Lektion behandelt:
- Erkundung der verschiedenen Mistral-Modelle
- Verständnis der Anwendungsfälle und Szenarien für jedes Modell
- Untersuchung von Codebeispielen, die die einzigartigen Funktionen jedes Modells zeigen.

## Die Mistral-Modelle

In dieser Lektion werden wir 3 verschiedene Mistral-Modelle untersuchen:
**Mistral Large**, **Mistral Small** und **Mistral Nemo**.

Mistral Large und Mistral Small sind auf [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) verfügbar und werden nutzungsbasiert über Ihr Azure-Abonnement abgerechnet. Mistral NeMo wird auf Foundry nicht mehr angeboten. Daher verwendet diese Lektion nur dessen Tokenizer, der lokal ohne API-Aufruf ausgeführt wird.

> **Hinweis:** GitHub Models wurde Ende Juli 2026 eingestellt. Daher verwendet diese Lektion Microsoft Foundry Models. Hier findest du weitere Informationen zur Verwendung von [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst), um Prototypen mit KI-Modellen zu erstellen. 


## Mistral Large 3
Mistral Large 3 ist derzeit das Flaggschiffmodell von Mistral und für den Einsatz in Unternehmen konzipiert. Auf Microsoft Foundry ist es mit der Modell-ID `Mistral-Large-3` verfügbar.

> **Hinweis:** Frühere Versionen dieser Lektion verwendeten Mistral Large 2 (`Mistral-large-2407`). Dieses Modell und sein Nachfolger `Mistral-large-2411` wurden aus Microsoft Foundry zurückgezogen, daher verwenden die Beispiele jetzt Mistral Large 3.

Im Vergleich zu früheren Versionen von Mistral Large bietet das Modell
-  Größeres Kontextfenster – bis zu 256k Tokens
-  Offene Gewichte unter der Apache-2.0-Lizenz, mit einer sparsamen Mixture-of-Experts-(MoE)-Architektur
-  Starke mehrsprachige Leistung – unterstützte Sprachen: Englisch, Französisch, Deutsch, Spanisch, Italienisch, Portugiesisch, Niederländisch, Russisch, Chinesisch, Japanisch, Koreanisch, Arabisch und Hindi.

Mit diesen Eigenschaften glänzt Mistral Large bei
- *Retrieval Augmented Generation (RAG)* - dank des größeren Kontextfensters
- *Function Calling* - dieses Modell verfügt über native Funktionsaufrufe, die die Integration mit externen Tools und APIs ermöglichen. Diese Aufrufe können sowohl parallel als auch sequenziell ausgeführt werden.
- *Codegenerierung* - dieses Modell ist hervorragend in der Generierung von Python, Java, TypeScript und C++.

### RAG-Beispiel mit Mistral Large 3 

In diesem Beispiel verwenden wir Mistral Large 3, um ein RAG-Muster auf ein Textdokument anzuwenden. Die Frage ist auf Koreanisch verfasst und fragt nach den Aktivitäten des Autors vor dem Studium. 

Es verwendet das Cohere-Embed-v4-Modell (`embed-v-4-0`), um Embeddings sowohl des Textdokuments als auch der Frage zu erstellen. Für dieses Beispiel wird das Python-Paket faiss als Vektorspeicher verwendet. 

Die Beispiele rufen Microsoft Foundry Models mit dem `openai` Python-Paket (`pip install openai`) über den OpenAI-kompatiblen `/openai/v1/` Endpunkt der Foundry-Ressource auf. 

Der an das Mistral-Modell gesendete Prompt enthält sowohl die Fragen als auch die abgerufenen Abschnitte, die der Frage ähnlich sind. Das Modell liefert dann eine Antwort in natürlicher Sprache.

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
Mistral Small ist ein weiteres Modell aus der Mistral-Familie im Premier/Enterprise-Bereich. Wie der Name schon sagt, handelt es sich hierbei um ein Small Language Model (SLM). Die Vorteile von Mistral Small sind:
- Kostenersparnis im Vergleich zu Mistral LLMs wie Mistral Large und NeMo - 80 % Preisersparnis
- Niedrige Latenz - schnellere Reaktionszeit im Vergleich zu Mistrals LLMs
- Flexibel - kann in unterschiedlichen Umgebungen mit weniger Einschränkungen bei den benötigten Ressourcen eingesetzt werden.


Mistral Small eignet sich hervorragend für:
- Textbasierte Aufgaben wie Zusammenfassung, Sentiment-Analyse und Übersetzung.
- Anwendungen, bei denen häufig Anfragen gestellt werden, aufgrund seiner Kosteneffizienz
- Niedriglatenz-Codeaufgaben wie Codeüberprüfung und Codevorschläge

> **Hinweis:** Das ursprüngliche Modell `Mistral-small` wurde aus Microsoft Foundry genommen. In den Beispielen wird `mistral-small-2503` (Mistral Small 3.1) verwendet. Modelle werden im Laufe der Zeit ausgemustert. Prüfen Sie daher den [Zeitplan für die Ausmusterung von Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) und verwenden Sie das neueste verfügbare Mistral-Modell in Ihrem Foundry-Katalog, falls dieses Modell ausgemustert wurde.

## Vergleich Mistral Small und Mistral Large

Um die Latenzunterschiede zwischen Mistral Small und Large zu zeigen, führen Sie die folgenden Zellen aus.

Sie sollten einen Unterschied in den Antwortzeiten von 3-5 Sekunden sehen. Beachten Sie auch die Antwortenlängen und den Stil beim gleichen Prompt.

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

Mistral NeMo ist ein offenes Modell, das unter der Apache-2.0-Lizenz veröffentlicht wurde. 

Es wird als Upgrade des früheren Open-Source-LLM von Mistral, Mistral 7B, angesehen.

Einige weitere Merkmale des NeMo-Modells sind:

- *Effizientere Tokenisierung:* Dieses Modell verwendet den Tekken-Tokenizer anstelle des häufiger genutzten tiktoken. Dies ermöglicht eine bessere Leistung über mehr Sprachen und Code.

- *Feinabstimmung:* Das Basismodell ist für Feinabstimmungen verfügbar. Dies ermöglicht mehr Flexibilität für Anwendungsfälle, bei denen eine Feinabstimmung notwendig sein kann.

- *Native Function Calling* - Wie Mistral Large wurde dieses Modell auf Funktionsaufruf trainiert. Dies macht es einzigartig, als eines der ersten Open-Source-Modelle diese Fähigkeit zu besitzen.


### Vergleich der Tokenizer

In diesem Beispiel betrachten wir, wie Mistral NeMo die Tokenisierung im Vergleich zu Mistral Large handhabt.

Beide Beispiele verwenden denselben Prompt. Mistral NeMo führte den Tekken-Tokenizer ein, der weniger Token benötigt als der ältere SentencePiece-Tokenizer, der in früheren Versionen von Mistral Large verwendet wurde. Mistral Large 3 verwendet jetzt ebenfalls Tekken, daher sollten beide Beispiele dieselbe Anzahl an Token zurückgeben. 

> **Hinweis:** Mistral NeMo wird im Microsoft Foundry-Modellkatalog nicht mehr angeboten. Die Tokenizer-Beispiele unten werden lokal mit dem Paket `mistral-common` ausgeführt, das die Tokenizer-Datei jedes Modells von Hugging Face herunterlädt. Daher ist weder eine Modelbereitstellung noch ein API-Schlüssel erforderlich.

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

## Lernen hört hier nicht auf, setze die Reise fort

Nach Abschluss dieser Lektion sehen Sie sich unsere [Generative AI Learning Collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um Ihr Wissen über Generative KI weiter auszubauen!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->