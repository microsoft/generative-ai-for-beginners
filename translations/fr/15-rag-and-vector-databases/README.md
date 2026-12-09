# Génération augmentée par récupération (RAG) et bases de données vectorielles

[![Génération augmentée par récupération (RAG) et bases de données vectorielles](../../../translated_images/fr/15-lesson-banner.ac49e59506175d4f.webp)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Dans la leçon sur les applications de recherche, nous avons brièvement appris comment intégrer vos propres données dans les grands modèles de langage (LLM). Dans cette leçon, nous approfondirons les concepts d'ancrage de vos données dans votre application LLM, les mécanismes du processus et les méthodes de stockage des données, incluant à la fois les embeddings et le texte.

> **Vidéo à venir bientôt**

## Introduction

Dans cette leçon, nous aborderons les points suivants :

- Une introduction à RAG, ce que c'est et pourquoi il est utilisé en IA (intelligence artificielle).

- Comprendre ce que sont les bases de données vectorielles et en créer une pour notre application.

- Un exemple pratique sur la façon d'intégrer RAG dans une application.

## Objectifs d'apprentissage

Après avoir terminé cette leçon, vous serez capable de :

- Expliquer l’importance du RAG dans la récupération et le traitement des données.

- Configurer une application RAG et ancrer un LLM avec vos données

- Intégrer efficacement le RAG et les bases de données vectorielles dans les applications LLM.

## Notre scénario : enrichir nos LLMs avec nos propres données

Pour cette leçon, nous souhaitons ajouter nos propres notes dans la startup éducative, ce qui permet au chatbot d'obtenir plus d'informations sur les différents sujets. En utilisant les notes que nous avons, les apprenants pourront mieux étudier et comprendre les différents thèmes, facilitant ainsi la révision pour leurs examens. Pour créer notre scénario, nous utiliserons :

- `Azure OpenAI :` le LLM que nous utiliserons pour créer notre chatbot

- `Leçon « IA pour débutants » sur les réseaux neuronaux` : ce sera la base de données sur laquelle nous ancrerons notre LLM

- `Azure AI Search` et `Azure Cosmos DB :` base de données vectorielle pour stocker nos données et créer un index de recherche

Les utilisateurs pourront créer des quiz d’entraînement et des cartes mémoire de révision à partir de leurs notes, et résumer ces notes sous forme de synthèses concises. Pour commencer, voyons ce qu’est le RAG et comment il fonctionne :

## Génération augmentée par récupération (RAG)

Un chatbot alimenté par un LLM traite les prompts des utilisateurs pour générer des réponses. Il est conçu pour être interactif et engage les utilisateurs sur une large gamme de sujets. Cependant, ses réponses sont limitées au contexte fourni et aux données d'entraînement de base. Par exemple, la limite de connaissance de GPT-4 est septembre 2021, ce qui signifie qu'il ne connaît pas les événements survenus après cette période. De plus, les données utilisées pour entraîner les LLM excluent les informations confidentielles telles que les notes personnelles ou le manuel produit d'une entreprise.

### Comment fonctionnent les RAG (Génération augmentée par récupération)

![dessin montrant comment fonctionnent les RAG](../../../translated_images/fr/how-rag-works.f5d0ff63942bd3a6.webp)

Supposons que vous souhaitez déployer un chatbot qui crée des quiz à partir de vos notes, vous aurez besoin d'une connexion à la base de connaissances. C'est là que RAG intervient. Les RAG fonctionnent comme suit :

- **Base de connaissances :** Avant la récupération, ces documents doivent être ingérés et prétraités, typiquement en découpant les documents volumineux en morceaux plus petits, en les transformant en embeddings textuels et en les stockant dans une base de données.

- **Question utilisateur :** l'utilisateur pose une question

- **Récupération :** Lorsqu'un utilisateur pose une question, le modèle d'embedding récupère des informations pertinentes de notre base de connaissances pour fournir plus de contexte qui sera intégré dans le prompt.

- **Génération augmentée :** le LLM améliore sa réponse en fonction des données récupérées. Cela permet à la réponse générée de ne pas seulement être basée sur les données pré-entraînées, mais aussi sur les informations pertinentes du contexte ajouté. Les données récupérées sont utilisées pour augmenter les réponses du LLM. Le LLM renvoie alors une réponse à la question de l'utilisateur.

![Schéma montrant l’architecture RAG](../../../translated_images/fr/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG associe un récupérateur à un générateur : la requête est convertie en vecteur, comparée à l’index de documents afin de trouver des segments de texte pertinents, puis ces segments sont fournis comme contexte à un LLM, qui génère la réponse. Le récupérateur et le générateur peuvent utiliser des modèles différents ; RAG n’exige pas de transformeur encodeur-décodeur.

Deux approches pour implémenter RAG selon l'article proposé : [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sont :

- **_RAG-Sequence_** utilisant les documents récupérés pour prédire la meilleure réponse possible à une requête utilisateur

- **RAG-Token** utilisant les documents pour générer le prochain token, puis les récupérer pour répondre à la requête de l'utilisateur

### Pourquoi utiliser les RAG ? 

- **Richesse de l'information :** garantit que les réponses textuelles sont à jour et actuelles. Cela améliore donc les performances sur les tâches spécifiques au domaine en accédant à la base de connaissances interne.

- Réduit la fabrication en utilisant des **données vérifiables** dans la base de connaissances pour fournir un contexte aux requêtes des utilisateurs.

- C'est **rentable** car ils sont plus économiques comparés à un ajustement fin d'un LLM

## Création d'une base de connaissances

Notre application est basée sur nos données personnelles, c’est-à-dire la leçon sur les réseaux neuronaux du programme L’IA pour les débutants.

### Bases de données vectorielles

Une base de données vectorielle, contrairement aux bases de données traditionnelles, est une base spécialisée conçue pour stocker, gérer et rechercher des vecteurs embarqués. Elle stocke des représentations numériques des documents. Décomposer les données en embeddings numériques facilite la compréhension et le traitement des données par notre système IA.

Comme les LLM ont une limite quant au nombre de jetons d’entrée, nous divisons les documents en segments avant de les intégrer. Lorsqu’un utilisateur pose une question, les représentations vectorielles les plus proches de la requête permettent d’identifier les segments de texte pertinents, qui sont renvoyés avec l’invite. Le découpage en segments réduit également le nombre de jetons transmis au LLM et peut donc réduire les coûts.

Certaines bases de données vectorielles populaires incluent Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant et DeepLake. Vous pouvez créer un modèle Azure Cosmos DB en utilisant Azure CLI avec la commande suivante :

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Du texte aux embeddings

Avant de stocker nos données, nous devons les convertir en embeddings vectoriels avant qu'elles ne soient stockées dans la base de données. Si vous travaillez avec de gros documents ou des textes longs, vous pouvez les découper selon les requêtes que vous prévoyez. Le découpage peut se faire au niveau de la phrase ou au niveau du paragraphe. Comme le découpage dérive le sens des mots qui l'entourent, vous pouvez ajouter un autre contexte à un morceau, par exemple en ajoutant le titre du document ou en incluant un peu de texte avant ou après le morceau. Vous pouvez découper les données comme suit :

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

    # Si le dernier morceau n'a pas atteint la longueur minimale, ajoutez-le quand même
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Une fois découpés, nous pouvons ensuite embarquer notre texte en utilisant différents modèles d'embedding. Certains modèles que vous pouvez utiliser incluent : word2vec, ada-002 d'OpenAI, Azure Computer Vision et bien d'autres. Le choix du modèle dépendra des langues utilisées, du type de contenu encodé (texte/images/audio), de la taille de l'entrée qu'il peut encoder et de la longueur de l'embedding produit.

Un exemple de texte embarqué utilisant le modèle `text-embedding-ada-002` d'OpenAI est :
![un embedding du mot chat](../../../translated_images/fr/cat.74cbd7946bc9ca38.webp)

## Récupération et recherche vectorielle

Lorsqu'un utilisateur pose une question, le récupérateur la transforme en vecteur à l'aide de l'encodeur de requête, puis il cherche dans notre index de recherche des documents les vecteurs pertinents liés à l'entrée. Une fois fait, il convertit à la fois le vecteur d'entrée et les vecteurs de documents en texte et les transmet au LLM.

### Récupération

La récupération se produit lorsque le système essaie de trouver rapidement les documents de l'index qui satisfont les critères de recherche. L'objectif du récupérateur est d'obtenir des documents qui seront utilisés pour fournir du contexte et ancrer le LLM sur vos données.

Il existe plusieurs façons d'effectuer la recherche dans notre base de données, telles que :

- **Recherche par mot-clé** - utilisée pour les recherches textuelles

- **Recherche vectorielle** - convertit les documents du texte aux représentations vectorielles à l'aide de modèles d'embedding, permettant une **recherche sémantique** basée sur le sens des mots. La récupération se fera en interrogeant les documents dont les représentations vectorielles sont les plus proches de la question utilisateur.

- **Hybride** - une combinaison des recherches par mot-clé et vectorielle.

Un défi avec la récupération survient quand il n'y a pas de réponse similaire à la requête dans la base de données, le système retournera alors les meilleures informations qu’il peut obtenir. Cependant, vous pouvez utiliser des tactiques comme définir la distance maximale pour la pertinence ou utiliser une recherche hybride qui combine la recherche par mots-clés et vectorielle. Dans cette leçon, nous utiliserons la recherche hybride, une combinaison des recherches vectorielle et par mots-clés. Nous stockerons nos données dans un dataframe avec des colonnes contenant les morceaux ainsi que leurs embeddings.

### Similarité vectorielle

Le récupérateur recherchera dans la base de connaissances des plongements proches les uns des autres — les plus proches voisins — car ils représentent des textes similaires. Dans ce scénario, lorsqu’un utilisateur soumet une requête, celle-ci est d’abord transformée en plongement, puis mise en correspondance avec des plongements similaires. La mesure la plus couramment utilisée pour comparer la similarité des vecteurs est la similarité cosinus, qui repose sur l’angle entre deux vecteurs.

Parmi les autres métriques que nous pouvons utiliser pour mesurer la similarité figurent la distance euclidienne, qui correspond à la ligne droite entre les extrémités des vecteurs, et le produit scalaire, qui mesure la somme des produits des éléments correspondants de deux vecteurs.

### Index de recherche

Lors de la récupération, nous devrons construire un index de recherche pour notre base de connaissances avant d'effectuer la recherche. Un index stockera nos embeddings et pourra rapidement récupérer les morceaux les plus similaires même dans une base de données volumineuse. Nous pouvons créer notre index localement à l'aide de :

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Créer l'index de recherche
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# Pour interroger l'index, vous pouvez utiliser la méthode kneighbors
distances, indices = nbrs.kneighbors(embeddings)
```

### Réordonnancement (Re-ranking)

Une fois que vous avez interrogé la base de données, vous pourriez avoir besoin de trier les résultats selon leur pertinence. Un LLM de réordonnancement utilise l'apprentissage automatique pour améliorer la pertinence des résultats de recherche en les ordonnant de la plus pertinente à la moins pertinente. Avec Azure AI Search, le réordonnancement est fait automatiquement pour vous à l'aide d'un reranker sémantique. Un exemple de fonctionnement du réordonnancement utilisant les plus proches voisins :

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

L’index ci-dessus utilise la distance euclidienne par défaut : **les distances plus petites sont meilleures**. `kneighbors` renvoie tout de même les passages les plus proches même lorsqu’aucun ne répond à la question. Essayez de définir une distance maximale avant d’utiliser ces passages :

1. Créez un jeu d’étalonnage étiqueté comprenant plusieurs questions auxquelles les données de la leçon permettent de répondre, comme « Quel type de classification un perceptron effectue-t-il ? » et « Quels frameworks de réseaux de neurones sont abordés ? », ainsi que plusieurs questions délibérément sans réponse dans les données, comme « Quelle est la capitale du Japon ? » et « Comment faire du pain au levain ? » Vérifiez les passages sources pour confirmer les étiquettes.
2. Vectorisez chaque question avec `create_embeddings`, interrogez `nbrs.kneighbors([query_vector])` et consignez la distance la plus proche (`distances[0][0]`) avec son étiquette. Comparez les distances et choisissez un maximum parmi ces exemples étiquetés ; il peut y avoir un chevauchement, alors tenez compte à la fois des questions auxquelles les données permettent de répondre mais qui sont rejetées et des questions sans réponse dans les données qui sont acceptées.
3. Testez le maximum choisi sur des questions distinctes, avec et sans réponse dans les données, qui n’ont pas été utilisées pour l’étalonnage. Examinez les passages récupérés et comparez les décisions aux étiquettes. Si les résultats sont mauvais, revoyez le jeu d’étalonnage et recommencez l’évaluation avec de nouvelles questions mises de côté.
4. Pour étendre le chatbot ci-dessous, associez chaque distance renvoyée à son indice et incluez uniquement les segments dont la distance est **inférieure ou égale à** votre maximum. Si aucun segment ne satisfait ce critère, renvoyez un message tel que « Les documents fournis ne contiennent pas suffisamment d’éléments pour répondre à cette question. » avant d’appeler le modèle. Sinon, utilisez uniquement les segments retenus comme contexte.

La distance est une heuristique, et non une preuve qu’un passage répond à une question. Réétalonnez la valeur maximale si le corpus ou les embeddings changent ; ne réutilisez pas un seuil associé à une autre métrique de distance ou de similarité.

## Tout assembler

La dernière étape est d'ajouter notre LLM dans le mix pour pouvoir obtenir des réponses ancrées dans nos données. Nous pouvons l'implémenter comme suit :

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convertir la question en vecteur de requête
    query_vector = create_embeddings(user_input)

    # Trouver les documents les plus similaires
    distances, indices = nbrs.kneighbors([query_vector])

    # ajouter des documents à la requête pour fournir du contexte
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combiner l'historique et l'entrée de l'utilisateur
    history.append(user_input)

    # créer un objet message
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # utiliser l'API Responses pour générer une réponse
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Évaluation de notre application

### Métriques d'évaluation

- Qualité des réponses fournies, assurant qu'elles sonnent naturelles, fluides et humaines

- Ancrage des données : évaluer si la réponse provient bien des documents fournis

- Pertinence : évaluer que la réponse correspond et est liée à la question posée

- Fluidité - vérifier si la réponse est grammaticalement correcte

## Cas d'utilisation pour RAG (Génération augmentée par récupération) et bases de données vectorielles

Il existe de nombreux cas d’utilisation différents où le RAG peut améliorer votre application, tels que :

- Questions-réponses : ancrer les données de votre entreprise dans un chat que les employés peuvent utiliser pour poser des questions.

- Systèmes de recommandation : vous pouvez créer un système qui fait correspondre les valeurs les plus similaires, par exemple des films, restaurants et bien plus.

- Services chatbot : vous pouvez stocker l'historique des conversations et personnaliser la discussion en fonction des données utilisateur.

- Recherche d'images basée sur les embeddings vectoriels, utile pour la reconnaissance d'images et la détection d'anomalies.

## Résumé

Cette leçon a abordé les principes fondamentaux du RAG, de l’ajout de données à votre application au traitement d’une requête et à la génération d’une réponse. Des frameworks tels que Semantic Kernel et LangChain peuvent vous aider à organiser les pipelines de récupération. Si votre application a besoin d’un agent qui choisit quand récupérer des informations ou appeler d’autres outils, poursuivez avec [Leçon 17 : Créer des agents d’IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), qui utilise Microsoft Agent Framework et Microsoft Foundry.

## Exercice

Pour poursuivre votre apprentissage de la Génération augmentée par récupération (RAG), vous pouvez construire :

- Construire une interface frontale pour l'application en utilisant le framework de votre choix

- Utiliser un framework, soit LangChain ou Semantic Kernel, et recréer votre application.

Félicitations pour avoir terminé la leçon 👏.

## L'apprentissage ne s'arrête pas ici, continuez le voyage

Après avoir terminé cette leçon, consultez notre [collection d'apprentissage sur l'IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à approfondir vos connaissances sur l'IA générative !

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->