# Génération augmentée par récupération (RAG) et bases de données vectorielles

[![Génération augmentée par récupération (RAG) et bases de données vectorielles](../../../translated_images/fr/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Dans la leçon sur les applications de recherche, nous avons brièvement appris à intégrer vos propres données dans les grands modèles de langage (LLM). Dans cette leçon, nous approfondirons les concepts de l’ancrage de vos données dans votre application LLM, les mécanismes du processus et les méthodes de stockage des données, notamment les embeddings et le texte.

> **Vidéo bientôt disponible**

## Introduction

Dans cette leçon, nous aborderons les points suivants :

- Une introduction au RAG : ce que c’est et pourquoi il est utilisé en IA (intelligence artificielle).

- Comprendre ce que sont les bases de données vectorielles et en créer une pour notre application.

- Un exemple pratique d’intégration du RAG dans une application.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez capable de :

- Expliquer l’importance du RAG pour la récupération et le traitement des données.

- Configurer une application RAG et ancrer un LLM sur vos données

- Intégrer efficacement le RAG et les bases de données vectorielles dans les applications LLM.

## Notre scénario : enrichir nos LLM avec nos propres données

Dans cette leçon, nous voulons ajouter nos propres notes à la startup éducative, afin que le chatbot puisse obtenir davantage d’informations sur les différentes matières. Grâce aux notes dont nous disposons, les apprenants pourront mieux étudier et comprendre les différents sujets, ce qui facilitera leurs révisions en vue des examens. Pour mettre en place notre scénario, nous utiliserons :

- `Azure OpenAI:` le LLM que nous utiliserons pour créer notre chatbot

- `AI for beginners' lesson on Neural Networks`: ce seront les données sur lesquelles nous ancrerons notre LLM

- `Azure AI Search` et `Azure Cosmos DB:` une base de données vectorielle pour stocker nos données et créer un index de recherche

Les utilisateurs pourront créer des quiz d’entraînement et des fiches de révision à partir de leurs notes, ainsi que résumer celles-ci sous forme d’aperçus concis. Pour commencer, voyons ce qu’est le RAG et comment il fonctionne :

## Génération augmentée par récupération (RAG)

Un chatbot alimenté par un LLM traite les requêtes des utilisateurs pour générer des réponses. Il est conçu pour être interactif et échanger avec les utilisateurs sur un large éventail de sujets. Toutefois, ses réponses sont limitées au contexte fourni et aux données d’entraînement initiales. Par exemple, les connaissances de GPT-4 s’arrêtent en septembre 2021, ce qui signifie qu’il ne connaît pas les événements survenus après cette date. De plus, les données utilisées pour entraîner les LLM ne comprennent pas les informations confidentielles, telles que les notes personnelles ou le manuel de produits d’une entreprise.

### Comment fonctionnent les (systèmes de génération augmentée par récupération) ?

![schéma montrant le fonctionnement du RAG](../../../translated_images/fr/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Supposons que vous souhaitiez déployer un chatbot qui crée des quiz à partir de vos notes : vous devrez le connecter à une base de connaissances. C’est là que le RAG intervient. Le RAG fonctionne comme suit :

- **Base de connaissances:** Avant la récupération, ces documents doivent être ingérés et prétraités. Il s’agit généralement de découper les documents volumineux en segments plus petits, de les transformer en embeddings textuels et de les stocker dans une base de données.

- **Requête de l’utilisateur:** l’utilisateur pose une question

- **Récupération:** Lorsqu’un utilisateur pose une question, le modèle d’embedding récupère les informations pertinentes de notre base de connaissances afin de fournir davantage de contexte, qui sera intégré à la requête.

- **Génération augmentée:** le LLM enrichit sa réponse à partir des données récupérées. Ainsi, la réponse générée ne repose pas uniquement sur les données de préentraînement, mais également sur les informations pertinentes du contexte ajouté. Les données récupérées servent à enrichir les réponses du LLM. Celui-ci fournit ensuite une réponse à la question de l’utilisateur.

![schéma de l’architecture RAG](../../../translated_images/fr/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

Le RAG associe un récupérateur à un générateur : la requête est convertie en vecteur, puis comparée à l’index documentaire pour trouver les segments de texte pertinents. Ces segments sont fournis comme contexte à un LLM, qui génère la réponse. Le récupérateur et le générateur peuvent utiliser des modèles différents ; le RAG n’exige pas de transformeur encodeur-décodeur.

Deux approches de mise en œuvre du RAG selon l’article proposé : [Génération augmentée par récupération pour les tâches de traitement automatique des langues exigeant des connaissances (traitement automatique des langues) tâches](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sont :

- **_RAG-Sequence_** utiliser les documents récupérés pour prédire la meilleure réponse possible à une requête utilisateur

- **RAG-Token** utiliser les documents pour générer le jeton suivant, puis les récupérer pour répondre à la requête de l’utilisateur

### Pourquoi utiliser le RAG ? 

- **Richesse de l’information:** garantit que les réponses textuelles sont à jour. Cela améliore donc les performances pour les tâches propres à un domaine, grâce à l’accès à la base de connaissances interne.

- Réduit les réponses inventées en utilisant des **données vérifiables** de la base de connaissances pour fournir du contexte aux requêtes des utilisateurs.

- C’est **rentable** car cette approche est plus économique que le réglage fin d’un LLM

## Créer une base de connaissances

Notre application repose sur nos données personnelles, à savoir la leçon sur les réseaux de neurones du programme AI for Beginners.

### Bases de données vectorielles

Contrairement aux bases de données traditionnelles, une base de données vectorielle est spécialement conçue pour stocker, gérer et rechercher des vecteurs d’embedding. Elle stocke des représentations numériques de documents. La conversion des données en embeddings numériques permet à notre système d’IA de mieux les comprendre et les traiter.

Les LLM ont une limite quant au nombre de jetons d’entrée ; nous découpons donc les documents en segments avant de les convertir en embeddings. Lorsqu’un utilisateur pose une question, les embeddings les plus proches de la requête permettent d’identifier les segments de texte pertinents, qui sont renvoyés avec la requête. Le découpage réduit également le nombre de jetons transmis au LLM et peut donc diminuer les coûts.

Parmi les bases de données vectorielles populaires, citons Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant et DeepLake. Vous pouvez créer un modèle Azure Cosmos DB à l’aide d’Azure CLI avec la commande suivante :

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Du texte aux embeddings

Avant de stocker nos données, nous devons les convertir en embeddings vectoriels. Si vous travaillez avec des documents volumineux ou de longs textes, vous pouvez les découper en fonction des requêtes que vous prévoyez. Le découpage peut se faire au niveau de la phrase ou du paragraphe. Comme il s’appuie sur le sens des mots environnants, vous pouvez ajouter du contexte à un segment, par exemple en ajoutant le titre du document ou du texte qui le précède ou le suit. Vous pouvez découper les données comme suit :

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Une fois le texte découpé, nous pouvons le convertir en embeddings à l’aide de différents modèles. Parmi les modèles utilisables, citons word2vec, ada-002 d’OpenAI, Azure Computer Vision et bien d’autres. Le choix du modèle dépendra des langues que vous utilisez, du type de contenu encodé (texte/images/audio), de la taille de l’entrée qu’il peut encoder et de la longueur du résultat d’embedding.

Voici un exemple de texte converti en embedding à l’aide du modèle d’OpenAI `text-embedding-ada-002` :
![un embedding du mot « chat »](../../../translated_images/fr/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Récupération et recherche vectorielle

Lorsqu’un utilisateur pose une question, le récupérateur la transforme en vecteur à l’aide de l’encodeur de requête, puis recherche les vecteurs pertinents dans l’index de recherche documentaire. Une fois cette étape terminée, il convertit en texte le vecteur d’entrée et les vecteurs des documents, puis transmet le tout au LLM.

### Récupération

La récupération intervient lorsque le système cherche rapidement dans l’index les documents qui répondent aux critères de recherche. L’objectif du récupérateur est de trouver les documents qui serviront à fournir du contexte et à ancrer le LLM sur vos données.

Il existe plusieurs façons d’effectuer des recherches dans notre base de données, notamment :

- **Recherche par mots-clés** - utilisée pour les recherches textuelles

- **Recherche vectorielle** - convertit les documents textuels en représentations vectorielles à l’aide de modèles d’embedding, ce qui permet une **recherche sémantique** fondée sur le sens des mots. La récupération consiste à interroger les documents dont les représentations vectorielles sont les plus proches de la question de l’utilisateur.

- **Hybride** - combine la recherche par mots-clés et la recherche vectorielle.

La récupération pose problème lorsqu’aucune réponse similaire à la requête ne figure dans la base de données : le système renvoie alors les meilleures informations qu’il peut trouver. Vous pouvez toutefois recourir à des stratégies telles que la définition d’une distance maximale de pertinence ou la recherche hybride, qui combine les mots-clés et la recherche vectorielle. Dans cette leçon, nous utiliserons la recherche hybride, qui combine la recherche vectorielle et la recherche par mots-clés. Nous stockerons nos données dans un dataframe comprenant des colonnes contenant les segments et leurs embeddings.

### Similarité vectorielle

Le récupérateur recherchera dans la base de connaissances les embeddings proches les uns des autres — les plus proches voisins — car ils représentent des textes similaires. Dans ce scénario, lorsqu’un utilisateur envoie une requête, celle-ci est d’abord convertie en embedding, puis comparée à des embeddings similaires. La mesure la plus couramment utilisée pour comparer la similarité vectorielle est la similarité cosinus, fondée sur l’angle entre deux vecteurs.

Parmi les autres métriques de similarité, citons la distance euclidienne, qui correspond à la ligne droite entre les extrémités des vecteurs, et le produit scalaire, qui mesure la somme des produits des éléments correspondants de deux vecteurs.

### Index de recherche

Pour effectuer la récupération, nous devons créer un index de recherche pour notre base de connaissances. Cet index stockera nos embeddings et permettra de récupérer rapidement les segments les plus similaires, même dans une grande base de données. Nous pouvons créer notre index localement à l’aide de :

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Réordonnancement

Une fois la base de données interrogée, vous devrez peut-être trier les résultats selon leur pertinence. Un LLM de réordonnancement utilise l’apprentissage automatique pour améliorer la pertinence des résultats en les classant du plus pertinent au moins pertinent. Avec Azure AI Search, le réordonnancement est effectué automatiquement à l’aide d’un réordonnanceur sémantique. Voici un exemple du fonctionnement du réordonnancement avec les plus proches voisins :

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Exercice facultatif : rejeter les questions sans passages justificatifs

L’index ci-dessus utilise la distance euclidienne par défaut : **les distances les plus faibles sont préférables**. `kneighbors` renvoie tout de même les passages les plus proches, même si aucun ne répond à la question. Essayez de définir une distance maximale avant d’utiliser ces passages :

1. Créez un jeu de calibration étiqueté comprenant plusieurs questions auxquelles les données de la leçon permettent de répondre, comme « Quel type de classification un perceptron effectue-t-il ? » et « Quels frameworks de réseaux de neurones sont abordés ? », ainsi que plusieurs questions délibérément non prises en charge, comme « Quelle est la capitale du Japon ? » et « Comment faire du pain au levain ? ». Vérifiez les passages sources pour confirmer les étiquettes.
2. Convertissez chaque question en embedding avec `create_embeddings`, interrogez `nbrs.kneighbors([query_vector])`et consignez la distance la plus proche (`distances[0][0]`) avec son étiquette. Comparez les distances et choisissez une valeur maximale à partir de ces exemples étiquetés ; les résultats peuvent se chevaucher. Tenez donc compte à la fois des questions prises en charge qui sont rejetées et des questions non prises en charge qui sont acceptées.
3. Testez la valeur maximale choisie sur d’autres questions prises en charge et non prises en charge, qui n’ont pas servi à la calibration. Examinez les passages récupérés et comparez les décisions aux étiquettes. Si les résultats ne sont pas satisfaisants, revoyez le jeu de calibration et recommencez l’évaluation avec de nouvelles questions mises de côté.
4. Pour aller plus loin avec le chatbot ci-dessous, associez chaque distance renvoyée à son index et incluez uniquement les segments dont la distance est **inférieure ou égale à** votre valeur maximale. Si aucun segment ne satisfait ce critère, renvoyez un message tel que « Les documents fournis ne contiennent pas suffisamment d’éléments pour répondre à cette question. » avant d’appeler le modèle. Sinon, utilisez uniquement les segments qui satisfont le critère comme contexte.

La distance est une heuristique, et non la preuve qu’un passage répond à une question. Recalibrez la valeur maximale si le corpus ou les embeddings changent ; ne réutilisez pas un seuil défini pour une autre métrique de distance ou de similarité.

## Pour tout rassembler

La dernière étape consiste à intégrer notre LLM afin d’obtenir des réponses ancrées dans nos données. Voici comment procéder :

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Évaluer notre application

### Métriques d’évaluation

- Qualité des réponses fournies : vérifier qu’elles sont naturelles, fluides et humaines

- Ancrage dans les données : évaluer si la réponse provient des documents fournis

- Pertinence : évaluer si la réponse correspond à la question posée et s’y rapporte

- Fluidité : vérifier que la réponse est grammaticalement correcte

## Cas d’utilisation du RAG (Génération augmentée par récupération) et bases de données vectorielles

Le RAG peut améliorer votre application dans de nombreux cas d’utilisation, par exemple :

- Questions-réponses : ancrer un chatbot dans les données de votre entreprise afin que les employés puissent lui poser des questions.

- Systèmes de recommandation : créer un système qui associe les éléments les plus similaires, par exemple des films, des restaurants et bien d’autres choses.

- Services de chatbot : stocker l’historique des conversations et personnaliser les échanges en fonction des données utilisateur.

- Recherche d’images fondée sur les embeddings vectoriels, utile pour la reconnaissance d’images et la détection d’anomalies.

## Résumé

Cette leçon a présenté les principes fondamentaux du RAG, de l’ajout de données à votre application au traitement d’une requête et à la génération d’une réponse. Des frameworks tels que Semantic Kernel et LangChain peuvent faciliter l’organisation des pipelines de récupération. Si votre application a besoin d’un agent capable de choisir quand récupérer des informations ou appeler d’autres outils, poursuivez avec [Leçon 17 : Créer des agents IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), qui utilise Microsoft Agent Framework et Microsoft Foundry.

## Devoir

Pour poursuivre votre apprentissage de la génération augmentée par récupération (RAG) vous pouvez créer :

- Créer une interface frontale pour l’application à l’aide du framework de votre choix

- Utiliser un framework, LangChain ou Semantic Kernel, et recréer votre application.

Félicitations pour avoir terminé cette leçon 👏.

## L’apprentissage ne s’arrête pas là ; poursuivez votre parcours

Après avoir terminé cette leçon, découvrez notre [collection d’apprentissage sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à approfondir vos connaissances en IA générative!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->