# Construire avec les modèles Mistral 

## Introduction 

Cette leçon couvrira : 
- Exploration des différents modèles Mistral 
- Compréhension des cas d'utilisation et des scénarios pour chaque modèle 
- Exploration d'exemples de code montrant les fonctionnalités uniques de chaque modèle. 

## Les modèles Mistral 

Dans cette leçon, nous explorerons 3 modèles Mistral différents : 
**Mistral Large**, **Mistral Small** et **Mistral Nemo**. 

Mistral Large et Mistral Small sont disponibles sur [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) et sont facturés à l'utilisation sur votre abonnement Azure. Mistral NeMo n'est plus proposé sur Foundry, donc cette leçon utilise uniquement son tokenizer, qui s'exécute localement sans appel à une API.

> **Note :** GitHub Models a été retiré fin juillet 2026, donc cette leçon utilise les Microsoft Foundry Models. Voici plus de détails sur l'utilisation des [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) pour prototyper avec des modèles d'IA. 


## Mistral Large 3
Mistral Large 3 est actuellement le modèle phare de Mistral et est conçu pour une utilisation en entreprise. Sur Microsoft Foundry, il est disponible avec l’ID de modèle `Mistral-Large-3`.

> **Note :** Les versions antérieures de cette leçon utilisaient Mistral Large 2 (`Mistral-large-2407`). Ce modèle et son successeur `Mistral-large-2411` ont été retirés de Microsoft Foundry, donc les exemples utilisent désormais Mistral Large 3.

Comparé aux versions antérieures de Mistral Large, le modèle offre
-  Fenêtre de contexte plus grande - jusqu'à 256k tokens
-  Poids ouverts sous la licence Apache 2.0, utilisant une architecture par Mélange d'Experts clairsemé (MoE)
-  Forte performance multilingue - langues incluant : anglais, français, allemand, espagnol, italien, portugais, néerlandais, russe, chinois, japonais, coréen, arabe et hindi.

Avec ces fonctionnalités, Mistral Large excelle dans 
- *Génération augmentée par récupération (RAG)* - grâce à la plus grande fenêtre contextuelle
- *Appel de fonction* - ce modèle dispose d'appels de fonction natifs permettant l'intégration avec des outils externes et des APIs. Ces appels peuvent être faits en parallèle ou séquentiellement. 
- *Génération de code* - ce modèle excelle dans la génération de Python, Java, TypeScript et C++. 

### Exemple RAG utilisant Mistral Large 3 

Dans cet exemple, nous utilisons Mistral Large 3 pour exécuter un schéma RAG sur un document textuel. La question est écrite en coréen et demande quelles étaient les activités de l'auteur avant l'université. 

Il utilise le modèle Cohere Embed v4 (`embed-v-4-0`) pour créer des embeddings du document texte ainsi que de la question. Pour cet exemple, il utilise le package Python faiss comme magasin vectoriel. 

Les exemples appellent Microsoft Foundry Models avec le package Python `openai` (`pip install openai`) via le point de terminaison `/openai/v1/` compatible OpenAI de la ressource Foundry. 

L'invite envoyée au modèle Mistral inclut à la fois la question et les extraits récupérés similaires à la question. Le modèle fournit ensuite une réponse en langage naturel. 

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
Mistral Small est un autre modèle de la famille Mistral dans la catégorie premier/entreprise. Comme son nom l'indique, ce modèle est un petit modèle de langage (SLM). Les avantages de Mistral Small sont : 
- Économies par rapport aux LLM Mistral comme Mistral Large et NeMo - réduction de prix de 80 %
- Faible latence - réponse plus rapide comparée aux LLM de Mistral
- Flexible - peut être déployé dans différents environnements avec moins de restrictions sur les ressources requises. 


Mistral Small est idéal pour : 
- Les tâches basées sur le texte comme la synthèse, l’analyse de sentiment et la traduction. 
- Les applications où des requêtes fréquentes sont faites en raison de son rapport coût-efficacité 
- Les tâches de code à faible latence comme la relecture et les suggestions de code 

> **Note :** Le modèle original `Mistral-small` a été retiré de Microsoft Foundry. Les exemples utilisent `mistral-small-2503` (Mistral Small 3.1). Les modèles sont retirés au fil du temps, alors vérifiez le [calendrier de retrait des modèles Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) et utilisez le dernier Mistral Small disponible dans votre catalogue Foundry si celui-ci a été retiré.

## Comparaison entre Mistral Small et Mistral Large 

Pour montrer les différences de latence entre Mistral Small et Large, exécutez les cellules ci-dessous. 

Vous devriez voir une différence dans les temps de réponse de 3 à 5 secondes. Notez également les longueurs et le style des réponses sur la même invite.  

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

Mistral NeMo est un modèle open source publié sous la licence Apache 2.0. 

Il est considéré comme une évolution du précédent LLM open source de Mistral, Mistral 7B. 

Certaines autres caractéristiques du modèle NeMo sont : 

- *Tokenisation plus efficace :* Ce modèle utilise le tokenizer Tekken au lieu du tiktoken plus communément utilisé. Cela permet de meilleures performances sur davantage de langues et de code. 

- *Affinage :* Le modèle de base est disponible pour un affinage. Cela permet plus de flexibilité pour les cas d'utilisation nécessitant un affinage. 

- *Appel de fonction natif* - Comme Mistral Large, ce modèle a été entraîné sur l'appel de fonction. Cela le rend unique en tant que l'un des premiers modèles open source à le faire. 


### Comparaison des tokenizers 

Dans cet exemple, nous verrons comment Mistral NeMo gère la tokenisation comparé à Mistral Large. 

Les deux échantillons prennent la même invite. Mistral NeMo a introduit le tokenizer Tekken, qui nécessite moins de jetons que l'ancien tokenizer SentencePiece utilisé par les versions antérieures de Mistral Large. Mistral Large 3 utilise désormais également Tekken, vous devriez donc voir les deux échantillons retourner le même nombre de jetons. 

> **Note :** Mistral NeMo n'est plus proposé dans le catalogue des modèles Microsoft Foundry. Les exemples de tokenizers ci-dessous s'exécutent localement avec le package `mistral-common`, qui télécharge le fichier de tokenizer de chaque modèle depuis Hugging Face, il n'est donc pas nécessaire d'avoir un déploiement de modèle ou une clé API.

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

## L'apprentissage ne s'arrête pas ici, continuez le voyage

Après avoir terminé cette leçon, consultez notre [collection d'apprentissage de l'IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à renforcer vos connaissances en IA générative !

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->