# Erstellen mit Mistral-Modellen 

## Einführung 

In dieser Lektion behandeln wir: 
- Die verschiedenen Mistral-Modelle erkunden 
- Die Anwendungsfälle und Szenarien für jedes Modell verstehen 
- Codebeispiele erkunden, die die einzigartigen Funktionen der einzelnen Modelle zeigen. 

## Die Mistral-Modelle 

In dieser Lektion erkunden wir drei verschiedene Mistral-Modelle: 
**Mistral Large**, **Mistral Small** und **Mistral Nemo**. 

Die unten aufgeführten Übungen mit gehosteten Mistral-Modellen müssen hinsichtlich ihres Lebenszyklus aktualisiert werden, bevor sie während des sechsmonatigen Prüfzeitraums verwendet werden können. Laut Prüfung am **11. Dezember 2026**, `Mistral-Large-3` befindet sich in der Vorschau und hat kein veröffentlichtes Einstellungsdatum, und `mistral-small-2503` ist bereits veraltet und wird am **15. Februar 2027**. Siehe die [Überprüfung des Anbieter-Lebenszyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) vor der Bereitstellung.

Die Optionen für das Generierungsmodell bleiben unverändert, bis ein kompatibler Mistral-Ersatz verifiziert wurde. Der vorgeschlagene Small-Ersatz `mistralai-mistral-small-4-119b-2603`, verwendet verwaltete Compute-Ressourcen. Der Leitfaden für [verwaltete Compute-Ressourcen](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) dokumentiert dieselbe `/openai/v1/` Anfrageform, aber Anfragen müssen einen **Bereitstellungsnamen**, und nicht die Katalogmodell-ID verwenden. Diese gemeinsame API-Form belegt nicht das Sampling-Verhalten oder die Unterstützung dieses bestimmten Modells bis zum **11. Juni 2027**.

Um die gehostete Übung zu ermöglichen, benötigt eine zuständige Person ein genehmigtes Mistral-Modell/Version und Laufzeitvorlage, ein Kontingent für Beschleuniger bei verwalteten Compute-Ressourcen, ein Inferenzbudget und Nachweise zum Lebenszyklus für diesen Hostingpfad. Bei verwalteten Compute-Ressourcen werden die zugewiesenen Beschleuniger abgerechnet, und die Verantwortung für Inhaltsfilter unterscheidet sich vom aktuellen gehosteten Angebot. Stellen Sie diese Ressourcen nicht nur bereit, damit der alte Modellname funktioniert. `mistral-large-4-latest` befindet sich laut geprüftem Zeitplan ebenfalls in der Vorschau und ist daher keine dokumentierte Alternative für sechs Monate. Die lokalen NeMo-/Large-Tokenizer-Übungen sind davon unabhängig: Die Einstellung eines gehosteten Angebots bedeutet nicht, dass heruntergeladene Tokenizer-Dateien eingestellt werden.

Der Katalog von Foundry Local umfasst `mistral-nemo-12b-instruct`. Am 11. Dezember 2026
haben wir dessen CPU-Variante heruntergeladen, `mistral-nemo-12b-instruct-generic-cpu:1` (etwa
7 GB)und mit Foundry Local CLI 0.14.0 und dem Laufzeitpaket 2.4.1 getestet. Es
beantwortete eine kurze Eingabeaufforderung und übersetzte eine Formulierung ins Spanische. Eine Anfrage, die dem Modell
ein Funktionstool anbot, schlug mit einem Serverfehler fehl. Verlassen Sie sich daher
bei dieser Variante in dieser Version nicht auf lokale Tool-Aufrufe. Diese kurzen Prüfungen
bestätigen weder den Vergleich zwischen Large und/Small noch die vollständige Abrufübung. Die
[lokale Kompatibilitätsmatrix](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
führt diese Funktions- und Lebenszyklusbeschränkungen getrennt auf.

> **Hinweis:** GitHub Models wurde Ende Juli 2026 eingestellt. Daher verwendet diese Lektion Microsoft Foundry Models. Weitere Informationen zur Verwendung von [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) für das Prototyping mit KI-Modellen finden Sie hier. 


## Mistral Large 3
Mistral Large 3 ist derzeit das Flaggschiffmodell von Mistral und für den Einsatz in Unternehmen konzipiert. In Microsoft Foundry ist es unter der Modell-ID verfügbar `Mistral-Large-3`.

> **Hinweis:** Frühere Versionen dieser Lektion verwendeten Mistral Large 2 (`Mistral-large-2407`). Dieses Modell und sein Nachfolger `Mistral-large-2411` wurden aus Microsoft Foundry entfernt. Daher verwenden die Beispiele nun Mistral Large 3.

Im Vergleich zu früheren Mistral-Large-Versionen bietet das Modell
-  ein größeres Kontextfenster – bis zu 256.000 Token
-  offene Gewichte unter der Apache-2.0-Lizenz und eine spärliche Mixture-of-Experts- (MoE) Architektur
-  starke mehrsprachige Leistung – unterstützte Sprachen sind unter anderem Englisch, Französisch, Deutsch, Spanisch, Italienisch, Portugiesisch, Niederländisch, Russisch, Chinesisch, Japanisch, Koreanisch, Arabisch und Hindi.

Mit diesen Funktionen eignet sich Mistral Large besonders für 
- *Retrieval-Augmented Generation (RAG)* – dank des größeren Kontextfensters
- *Funktionsaufrufe* – dieses Modell unterstützt native Funktionsaufrufe und lässt sich dadurch in externe Tools und APIs integrieren. Diese Aufrufe können parallel oder nacheinander in einer sequenziellen Reihenfolge erfolgen. 
- *Codegenerierung* – dieses Modell eignet sich besonders für die Generierung von Python-, Java-, TypeScript- und C++-Code. 

### RAG-Beispiel mit Mistral Large 3 

In diesem Beispiel verwenden wir Mistral Large 3, um ein RAG-Muster auf ein Textdokument anzuwenden. Die Frage ist auf Koreanisch verfasst und fragt nach den Aktivitäten des Autors vor dem Studium. 

Es verwendet `text-embedding-3-small` (die Azure-Version `1`) zum Erstellen von Embeddings für das Dokument und die Frage. Ein **Embedding** ist eine Zahlenliste, die die Bedeutung eines Textes darstellt; FAISS durchsucht diese Listen nach ähnlichen Passagen. Damit wird das gehostete Cohere- `embed-v-4-0` Angebot ersetzt, das am **1. Juni 2027**, eingestellt wird, ohne die Mistral-Generierungsübung zu ändern.

Stellen Sie das Embedding-Modell in derselben Foundry-Ressource bereit und legen Sie `AZURE_INFERENCE_EMBEDDINGS_MODEL` auf dessen Bereitstellungsnamen fest. Führen Sie die gesamte Abrufzelle erneut aus, um **alle** Dokument- und Abfragevektoren neu zu erzeugen und den Index neu aufzubauen. Selbst wenn zwei Modelle dieselbe Anzahl von Werten erzeugen, sind ihre Vektoren nicht austauschbar. Diese Änderung des Embedding-Modells behebt nicht das Problem mit dem Lebenszyklus der Mistral-Generierung.

Die Beispiele rufen Microsoft Foundry Models mit dem `openai` Python-Paket (`pip install openai`) über den OpenAI-kompatiblen Endpunkt der Foundry-Ressource auf `/openai/v1/` . 

Die an das Mistral-Modell gesendete Eingabeaufforderung enthält sowohl die Fragen als auch die abgerufenen Textabschnitte, die der Frage ähneln. Das Modell gibt anschließend eine Antwort in natürlicher Sprache aus. 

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
Mistral Small ist ein weiteres Modell aus der Mistral-Modellfamilie in der erstklassigen/Unternehmenskategorie. Wie der Name schon sagt, handelt es sich um ein Small Language Model (SLM). Die Vorteile von Mistral Small sind: 
- Kosteneinsparungen gegenüber Mistral-LLMs wie Mistral Large und NeMo – 80 % Preisnachlass
- Geringe Latenz – schnellere Antworten als bei Mistrals LLMs
- Flexibilität – lässt sich mit geringeren Einschränkungen hinsichtlich der erforderlichen Ressourcen in verschiedenen Umgebungen bereitstellen. 


Mistral Small eignet sich hervorragend für: 
- Textbasierte Aufgaben wie Zusammenfassungen, Stimmungsanalysen und Übersetzungen. 
- Anwendungen mit häufigen Anfragen dank seiner Kosteneffizienz 
- Codeaufgaben mit geringer Latenz, etwa Codeüberprüfungen und Codevorschläge 

> **Lebenszyklusproblem:** `mistral-small-2503` wurde am **9. Oktober 2026** als veraltet eingestuft und wird am **15. Februar 2027**. eingestellt. Beginnen Sie für diese Übung keine neue Bereitstellung. Prüfen Sie den [Zeitplan für die Einstellung von Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); ein Ersatz muss das Mistral-Ziel dieses Vergleichs erfüllen und über einen verifizierten API-Vertrag verfügen.

## Vergleich von Mistral Small und Mistral Large 

Führen Sie die folgenden Zellen aus, um die Latenzunterschiede zwischen Mistral Small und Large zu sehen. 

Sie sollten einen Unterschied bei den Antwortzeiten von 3 bis 5 Sekunden feststellen. Achten Sie außerdem auf die Länge und den Stil der Antworten bei derselben Eingabeaufforderung.  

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

Es gilt als Weiterentwicklung des früheren Open-Source-LLM von Mistral, Mistral 7B. 

Weitere Merkmale des NeMo-Modells sind: 

- *Effizientere Tokenisierung:* Dieses Modell verwendet den Tekken-Tokenizer anstelle des häufiger verwendeten tiktoken. Dadurch wird eine bessere Leistung bei mehr Sprachen und Code erzielt. 

- *Feinabstimmung:* Das Basismodell ist zur Feinabstimmung verfügbar. Dies ermöglicht mehr Flexibilität für Anwendungsfälle, in denen eine Feinabstimmung erforderlich sein kann. 

- *Funktionsaufrufe:* Mistral hat NeMo für Funktionsaufrufe trainiert. Das bedeutet, dass das Modell Ihren Code auffordern kann, ein Tool auszuführen. Ihre Laufzeitumgebung muss Tool-Aufrufe ebenfalls unterstützen. Bei dieser Überprüfung lehnte Foundry Local eine Anfrage für ein Funktionstool mit der NeMo-CPU-Variante ab. Testen Sie daher zuerst Ihre eigene Konfiguration.


### Tokenizer vergleichen 

In diesem Beispiel sehen wir uns an, wie Mistral NeMo die Tokenisierung im Vergleich zu Mistral Large verarbeitet. 

Beide Beispiele verwenden dieselbe Eingabeaufforderung. Mistral NeMo führte den Tekken-Tokenizer ein, der weniger Token benötigt als der ältere SentencePiece-Tokenizer, der in früheren Versionen von Mistral Large zum Einsatz kam. Mistral Large 3 verwendet jetzt ebenfalls Tekken. Daher sollten beide Beispiele dieselbe Anzahl von Token ausgeben. 

> **Hinweis:** Mistral NeMo wird im Modellkatalog von Microsoft Foundry nicht mehr angeboten. Die folgenden Tokenizer-Beispiele werden lokal mit dem `mistral-common` Paket ausgeführt. Es lädt die Tokenizer-Datei jedes Modells von Hugging Face herunter, sodass dafür weder eine Modellbereitstellung noch ein API-Schlüssel erforderlich ist.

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

## Das Lernen endet hier nicht – setzen Sie Ihre Reise fort

Nachdem Sie diese Lektion abgeschlossen haben, sehen Sie sich unsere [Sammlung zum Lernen generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um Ihre Kenntnisse im Bereich generative KI weiter auszubauen.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->