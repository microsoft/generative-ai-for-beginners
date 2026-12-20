# Créer avec les modèles Mistral 

## Introduction 

Cette leçon abordera les points suivants : 
- Découvrir les différents modèles Mistral 
- Comprendre les cas d’utilisation et les scénarios associés à chaque modèle 
- Découvrir des exemples de code qui montrent les caractéristiques propres à chaque modèle. 

## Les modèles Mistral 

Dans cette leçon, nous allons découvrir trois modèles Mistral différents : 
**Mistral Large**, **Mistral Small** et **Mistral Nemo**. 

Les exercices Mistral hébergés ci-dessous nécessitent une mise à jour de leur cycle de vie avant de pouvoir être utilisés pendant la période de révision de six mois. Selon les vérifications effectuées le **11 décembre 2026**, `Mistral-Large-3` est en préversion, sans date de retrait publiée, et `mistral-small-2503` est déjà obsolète et sera retiré le **15 février 2027**. Consultez la [revue du cycle de vie du fournisseur](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) avant le déploiement.

Les choix du modèle de génération restent inchangés jusqu’à ce qu’un remplacement Mistral compatible soit vérifié. Le remplacement Small suggéré, `mistralai-mistral-small-4-119b-2603`, utilise le calcul managé. Le [guide du calcul managé](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) documente la même `/openai/v1/` structure de requête, mais les requêtes doivent utiliser un **nom de déploiement**, et non l’ID du modèle dans le catalogue. Cette structure d’API commune ne permet pas d’établir le comportement d’échantillonnage ni la prise en charge de ce modèle en particulier jusqu’au **11 juin 2027**.

Pour débloquer l’exercice hébergé, un responsable de maintenance doit disposer d’un modèle Mistral approuvé, d’une/version et d’un modèle d’exécution, d’un quota d’accélérateurs de calcul managé, d’un budget d’inférence et de preuves concernant le cycle de vie pour ce chemin d’hébergement. Le calcul managé facture les accélérateurs alloués et implique des responsabilités différentes en matière de filtrage du contenu par rapport à l’offre hébergée actuelle ; ne le provisionnez pas simplement pour faire fonctionner l’ancien nom de modèle. `mistral-large-4-latest` est également en préversion selon le calendrier vérifié et ne constitue donc pas une solution de remplacement documentée pour six mois. Les exercices locaux de NeMo/avec le tokenizer Large sont distincts : le retrait d’une offre hébergée n’entraîne pas le retrait des fichiers de tokenizer téléchargés.

Le catalogue de Foundry Local comprend `mistral-nemo-12b-instruct`. Le 11 décembre 2026,
nous avons téléchargé sa variante CPU, d’environ `mistral-nemo-12b-instruct-generic-cpu:1` (environ
7 Go), et l’avons testée avec Foundry Local CLI 0.14.0 et le package d’exécution 2.4.1. Elle
a répondu à une courte invite et traduit une expression en espagnol. Une requête qui
proposait un outil de fonction au modèle a échoué avec une erreur de serveur ; ne comptez donc pas sur
l’appel d’outils local avec cette variante dans cette version. Ces vérifications rapides ne
valident pas la comparaison entre Large et/Small ni l’exercice complet de récupération. La
[matrice de compatibilité locale](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
distingue ces limites de capacité et de cycle de vie.

> **Remarque:** GitHub Models a été retiré à la fin du mois de juillet 2026 ; cette leçon utilise donc Microsoft Foundry Models. Pour en savoir plus sur le prototypage avec des modèles d’IA, consultez [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) . 


## Mistral Large 3
Mistral Large 3 est actuellement le modèle phare de Mistral et est conçu pour les entreprises. Dans Microsoft Foundry, il est disponible sous l’ID de modèle `Mistral-Large-3`.

> **Remarque:** Les versions précédentes de cette leçon utilisaient Mistral Large 2 (`Mistral-large-2407`). Ce modèle et son successeur `Mistral-large-2411` ont été retirés de Microsoft Foundry ; les exemples utilisent donc désormais Mistral Large 3.

Par rapport aux versions précédentes de Mistral Large, le modèle offre
-  Une fenêtre de contexte plus grande, jusqu’à 256 k jetons
-  Des poids ouverts sous licence Apache 2.0, avec un mélange d’experts parcimonieux (MoE) architecture
-  De solides performances multilingues — les langues prises en charge comprennent : l’anglais, le français, l’allemand, l’espagnol, l’italien, le portugais, le néerlandais, le russe, le chinois, le japonais, le coréen, l’arabe et l’hindi.

Grâce à ces caractéristiques, Mistral Large excelle dans 
- *la génération augmentée par récupération (RAG)* — grâce à sa fenêtre de contexte plus grande
- *l’appel de fonctions* — ce modèle prend nativement en charge l’appel de fonctions, ce qui permet l’intégration d’outils et d’API externes. Ces appels peuvent être effectués en parallèle ou l’un après l’autre, de manière séquentielle. 
- *la génération de code* — ce modèle excelle dans la génération de code Python, Java, TypeScript et C++. 

### Exemple de RAG avec Mistral Large 3 

Dans cet exemple, nous utilisons Mistral Large 3 pour exécuter un processus RAG sur un document texte. La question, rédigée en coréen, porte sur les activités de l’auteur avant l’université. 

Il utilise `text-embedding-3-small` (la version Azure `1`) pour créer des plongements du document et de la question. Un **plongement** est une liste de nombres qui représente le sens d’un texte ; FAISS recherche dans ces listes les passages similaires. Cela remplace l’offre Cohere hébergée, `embed-v-4-0` qui sera retirée **le 1er juin 2027**, sans modifier l’exercice de génération avec Mistral.

Déployez le modèle de plongement dans la même ressource Foundry et définissez `AZURE_INFERENCE_EMBEDDINGS_MODEL` sur son nom de déploiement. Réexécutez toute la cellule de récupération pour régénérer **tous les** vecteurs des documents et des requêtes et reconstruire l’index. Même si deux modèles produisent le même nombre de valeurs, leurs vecteurs ne sont pas interchangeables. Ce changement de modèle de plongement ne résout pas le problème lié au cycle de vie de la génération Mistral.

Les exemples font appel à Microsoft Foundry Models au moyen du `openai` package Python (`pip install openai`) via le point de terminaison compatible avec OpenAI de la ressource Foundry. `/openai/v1/` point de terminaison. 

L’invite envoyée au modèle Mistral comprend à la fois les questions et les segments récupérés qui sont similaires à la question. Le modèle fournit ensuite une réponse en langage naturel. 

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
Mistral Small est un autre modèle de la famille Mistral, dans la catégorie/entreprise haut de gamme. Comme son nom l’indique, il s’agit d’un petit modèle de langage (SLM). Mistral Small présente les avantages suivants : 
- Économique par rapport aux grands modèles de langage de Mistral, comme Mistral Large et NeMo : baisse de prix de 80 %
- Faible latence : réponses plus rapides que celles des grands modèles de langage de Mistral
- Flexible : peut être déployé dans différents environnements avec moins de restrictions concernant les ressources requises. 


Mistral Small est idéal pour : 
- Les tâches liées au texte, comme le résumé, l’analyse des sentiments et la traduction. 
- Les applications qui envoient fréquemment des requêtes, grâce à son faible coût 
- Les tâches de codage à faible latence, comme la révision et les suggestions de code 

> **Blocage lié au cycle de vie:** `mistral-small-2503` est devenu obsolète le **9 octobre 2026** et sera retiré le **15 février 2027**. Ne lancez pas de nouveau déploiement pour cet exercice. Consultez le [calendrier de retrait des modèles Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); un remplacement doit préserver l’objectif de cette comparaison Mistral et disposer d’un contrat d’API vérifié.

## Comparaison entre Mistral Small et Mistral Large 

Pour observer les différences de latence entre Mistral Small et Large, exécutez les cellules ci-dessous. 

Vous devriez constater une différence de temps de réponse de 3 à 5 secondes. Notez également la longueur et le style des réponses pour une même invite.  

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

Mistral NeMo est un modèle ouvert publié sous licence Apache 2.0. 

Il est considéré comme une version améliorée du précédent grand modèle de langage open source de Mistral, Mistral 7B. 

Voici d’autres caractéristiques du modèle NeMo : 

- *Tokenisation plus efficace:* Ce modèle utilise le tokenizer Tekken plutôt que le plus courant tiktoken. Cela améliore les performances dans davantage de langues et pour le code. 

- *Ajustement fin:* Le modèle de base est disponible pour l’ajustement fin. Cela offre davantage de flexibilité pour les cas d’utilisation qui en ont besoin. 

- *Appel de fonctions:* Mistral a entraîné NeMo à appeler des fonctions, ce qui signifie que le modèle peut demander à votre code d’exécuter un outil. Votre environnement d’exécution doit également prendre en charge les appels d’outils. Lors de cette vérification, Foundry Local a rejeté une requête faisant appel à un outil de fonction pour la variante CPU de NeMo ; testez donc d’abord votre propre configuration.


### Comparaison des tokenizers 

Dans cet exemple, nous allons examiner la tokenisation de Mistral NeMo par rapport à celle de Mistral Large. 

Les deux exemples utilisent la même invite. Mistral NeMo a introduit le tokenizer Tekken, qui nécessite moins de jetons que l’ancien tokenizer SentencePiece utilisé par les versions précédentes de Mistral Large. Mistral Large 3 utilise désormais lui aussi Tekken ; les deux exemples devraient donc renvoyer le même nombre de jetons. 

> **Remarque:** Mistral NeMo n’est plus proposé dans le catalogue de modèles Microsoft Foundry. Les exemples de tokenizer ci-dessous s’exécutent localement avec le `mistral-common` package, qui télécharge le fichier de tokenizer de chaque modèle depuis Hugging Face ; aucun déploiement de modèle ni aucune clé d’API ne sont donc nécessaires.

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

## La formation ne s’arrête pas là, poursuivez votre parcours

Une fois cette leçon terminée, découvrez notre [collection de formation sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à approfondir vos connaissances en IA générative!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->