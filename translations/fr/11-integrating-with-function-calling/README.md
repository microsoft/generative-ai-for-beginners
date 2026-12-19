# Intégration de l’appel de fonctions

[![Intégration de l’appel de fonctions](../../../translated_images/fr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Vous avez déjà appris pas mal de choses dans les leçons précédentes. Cependant, nous pouvons encore nous améliorer. Nous pouvons notamment obtenir un format de réponse plus cohérent, afin de faciliter son traitement en aval. Nous pouvons également ajouter des données provenant d’autres sources pour enrichir davantage notre application.

Ce chapitre vise à résoudre les problèmes mentionnés ci-dessus.

## Introduction

Cette leçon abordera les points suivants :

- Expliquer ce qu’est l’appel de fonctions et quels sont ses cas d’utilisation.
- Créer un appel de fonction à l’aide d’Azure OpenAI.
- Intégrer un appel de fonction dans une application.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Expliquer l’objectif de l’appel de fonctions.
- Configurer un appel de fonction à l’aide du service Azure OpenAI.
- Concevoir des appels de fonction adaptés au cas d’utilisation de votre application.

## Scénario : améliorer notre chatbot à l’aide de fonctions

Dans cette leçon, nous voulons créer une fonctionnalité pour notre start-up dans le domaine de l’éducation, qui permet aux utilisateurs de trouver des cours techniques à l’aide d’un chatbot. Nous recommanderons des cours adaptés à leur niveau de compétence, à leur poste actuel et aux technologies qui les intéressent.

Pour réaliser ce scénario, nous utiliserons une combinaison de :

- `Azure OpenAI` pour créer une expérience de chat pour l’utilisateur.
- `Microsoft Learn Catalog API` pour aider les utilisateurs à trouver des cours en fonction de leur demande.
- `Function Calling` pour transmettre la requête de l’utilisateur à une fonction afin d’effectuer la requête API.

Pour commencer, voyons pourquoi nous voudrions utiliser l’appel de fonctions :

## Pourquoi utiliser l’appel de fonctions

Avant l’appel de fonctions, les réponses d’un LLM étaient non structurées et incohérentes. Les développeurs devaient écrire un code de validation complexe pour s’assurer de pouvoir gérer chaque variante de réponse. Les utilisateurs ne pouvaient pas obtenir de réponses à des questions telles que « Quel temps fait-il actuellement à Stockholm ? ». En effet, les modèles étaient limités aux données disponibles au moment de leur entraînement.

L’appel de fonctions est une fonctionnalité du service Azure OpenAI qui permet de surmonter les limitations suivantes :

- **Format de réponse cohérent**. En contrôlant mieux le format de réponse, nous pouvons intégrer plus facilement celle-ci en aval à d’autres systèmes.
- **Données externes**. Possibilité d’utiliser des données provenant d’autres sources d’une application dans un contexte de chat.

## Illustrer le problème à l’aide d’un scénario

> Nous vous recommandons d’utiliser le [notebook inclus](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) si vous souhaitez exécuter le scénario ci-dessous. Vous pouvez aussi simplement lire la suite : nous allons illustrer un problème que les fonctions peuvent aider à résoudre.

Examinons l’exemple qui illustre le problème du format de réponse :

Imaginons que nous voulions créer une base de données contenant des données sur les étudiants afin de leur suggérer le cours qui leur convient. Ci-dessous figurent deux descriptions d’étudiants qui contiennent des données très similaires.

1. Établissez une connexion à votre ressource Azure OpenAI :

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   Voici du code Python permettant de configurer notre connexion à Azure OpenAI. Comme nous utilisons le point de terminaison v1, il suffit de définir `api_key` et `base_url` (aucun `api_version` n’est nécessaire).

1. Créer deux descriptions d’étudiants à l’aide de variables `student_1_description` et `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Nous voulons envoyer les descriptions des étudiants ci-dessus à un LLM pour analyser les données. Ces données pourront ensuite être utilisées dans notre application, envoyées à une API ou stockées dans une base de données.

1. Créons deux invites identiques dans lesquelles nous indiquons au LLM quelles informations nous intéressent :

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Les invites ci-dessus demandent au LLM d’extraire des informations et de renvoyer la réponse au format JSON.

1. Après avoir configuré les invites et la connexion à Azure OpenAI, nous allons maintenant envoyer les invites au LLM à l’aide de `client.responses.create`. Nous stockons l’invite dans la `input` variable et attribuons le rôle à `user`. Cela permet de simuler un message rédigé par un utilisateur dans un chatbot.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Nous pouvons maintenant envoyer les deux requêtes au LLM et examiner la réponse reçue en la récupérant comme suit `openai_response1.output_text`.

1. Enfin, nous pouvons convertir la réponse au format JSON en appelant `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Réponse 1 :

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Réponse 2 :

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Même si les invites sont identiques et que les descriptions sont similaires, nous constatons que les valeurs de la propriété `Grades` sont mises en forme différemment, car nous pouvons parfois obtenir le format `3.7` ou `3.7 GPA` par exemple.

   Cela s’explique par le fait que le LLM reçoit des données non structurées sous la forme d’une invite rédigée en texte et renvoie lui aussi des données non structurées. Nous avons besoin d’un format structuré pour savoir à quoi nous attendre lorsque nous stockons ou utilisons ces données.

Alors, comment résoudre le problème de mise en forme ? En utilisant l’appel de fonctions, nous pouvons nous assurer de recevoir des données structurées. Lorsqu’on utilise l’appel de fonctions, le LLM n’appelle ni n’exécute réellement aucune fonction. À la place, nous créons une structure que le LLM doit respecter dans ses réponses. Nous utilisons ensuite ces réponses structurées pour savoir quelle fonction exécuter dans nos applications.

![flux de fonctions](../../../translated_images/fr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Nous pouvons ensuite prendre le résultat renvoyé par la fonction et le renvoyer au LLM. Celui-ci répondra alors en langage naturel pour répondre à la requête de l’utilisateur.

## Cas d’utilisation de l’appel de fonctions

Les appels de fonctions peuvent améliorer votre application dans de nombreux cas d’utilisation, par exemple :

- **Appel d’outils externes**. Les chatbots sont très utiles pour répondre aux questions des utilisateurs. Grâce à l’appel de fonctions, ils peuvent exploiter les messages des utilisateurs pour effectuer certaines tâches. Par exemple, un étudiant peut demander au chatbot : « Envoyez un e-mail à mon enseignant pour lui dire que j’ai besoin de plus d’aide dans cette matière. » Cela peut déclencher un appel de fonction pour `send_email(to: string, body: string)`

- **Créer des requêtes d’API ou de base de données**. Les utilisateurs peuvent trouver des informations en langage naturel, qui est converti en une requête mise en forme ou en une demande d’API. Par exemple, un enseignant peut demander : « Quels sont les étudiants qui ont terminé le dernier devoir ? », ce qui pourrait appeler une fonction nommée `get_completed(student_name: string, assignment: int, current_status: string)`

- **Créer des données structurées**. Les utilisateurs peuvent fournir un bloc de texte ou un fichier CSV et utiliser le LLM pour en extraire des informations importantes. Par exemple, un étudiant peut transformer un article de Wikipédia sur les accords de paix en cartes mémoire générées par l’IA. Pour cela, il peut utiliser une fonction appelée `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Créer votre premier appel de fonction

La création d’un appel de fonction comprend trois étapes principales :

1. **Appeler** l’API Responses avec une liste de vos fonctions (outils) et un message utilisateur.
2. **Lire** la réponse du modèle pour effectuer une action, c’est-à-dire exécuter une fonction ou un appel d’API.
3. **Effectuer** un autre appel à l’API Responses avec la réponse de votre fonction, afin d’utiliser ces informations pour générer une réponse à l’utilisateur.

![Flux du LLM](../../../translated_images/fr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Étape 1 : créer des messages

La première étape consiste à créer un message utilisateur. Vous pouvez lui attribuer une valeur de manière dynamique en utilisant le contenu d’un champ de texte, ou lui attribuer une valeur ici. Si vous n’avez encore jamais utilisé l’API Responses, nous devons définir le `role` et le `content` du message.

Le `role` peut être soit `system` (qui définit des règles), `assistant` (le modèle) ou `user` (l’utilisateur final). Pour l’appel de fonctions, nous lui attribuerons le rôle `user` et une question à titre d’exemple.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

L’attribution de rôles différents indique clairement au LLM si c’est le système ou l’utilisateur qui s’exprime, ce qui permet de créer un historique de conversation sur lequel le LLM peut s’appuyer.

### Étape 2 : créer des fonctions

Ensuite, nous allons définir une fonction et ses paramètres. Nous n’utiliserons ici qu’une seule fonction, appelée `search_courses` mais vous pouvez en créer plusieurs.

> **Important** : les fonctions sont incluses dans le message système envoyé au LLM et comptent dans le nombre de jetons disponibles.

Ci-dessous, nous créons les fonctions sous forme de tableau d’éléments. Chaque élément est un outil au format plat de l’API Responses, avec les propriétés `type`, `name`, `description` et `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

Décrivons plus en détail chaque instance de fonction ci-dessous :

- `name` - Le nom de la fonction que nous voulons faire appeler.
- `description` - Description du fonctionnement de la fonction. Il est important ici d’être précis et clair.
- `parameters` - Liste des valeurs et du format que vous souhaitez que le modèle produise dans sa réponse. Le tableau des paramètres comprend des éléments dotés des propriétés suivantes :
  1.  `type` - Le type de données dans lequel les valeurs des propriétés seront stockées.
  1.  `properties` - Liste des valeurs spécifiques que le modèle utilisera dans sa réponse
      1. `name` - La clé correspond au nom de la propriété que le modèle utilisera dans sa réponse mise en forme, par exemple `product`.
      1. `type` - Le type de données de cette propriété, par exemple `string`.
      1. `description` - Description de la propriété spécifique.

Il existe également une propriété facultative `required` - propriété obligatoire pour que l’appel de fonction puisse être effectué.

### Étape 3 : effectuer l’appel de fonction

Après avoir défini une fonction, nous devons maintenant l’inclure dans l’appel à l’API Responses. Pour cela, nous ajoutons `tools` à la requête. Dans ce cas, `tools=functions`.

Il est également possible de définir `tool_choice` sur `auto`. Cela signifie que nous laissons le LLM décider quelle fonction appeler en fonction du message de l’utilisateur, plutôt que de faire ce choix nous-mêmes.

Voici du code dans lequel nous appelons `client.responses.create`, remarquez que nous définissons `tools=functions` et `tool_choice="auto"` laissons ainsi au LLM le choix du moment où appeler les fonctions que nous lui fournissons :

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

La réponse renvoyée contient maintenant un élément `function_call` dans `response.output` qui ressemble à ceci :

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Nous pouvons voir ici que la fonction `search_courses` a été appelée avec les arguments indiqués dans la propriété `arguments` de la réponse JSON.

Le LLM a pu déterminer les données correspondant aux arguments de la fonction en les extrayant de la valeur fournie au paramètre `input` dans l’appel à l’API Responses. Voici un rappel de la valeur `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Comme vous pouvez le voir, `student`, `Azure` et `beginner` ont été extraits de `messages` et définis comme entrées de la fonction. L’utilisation des fonctions de cette manière est un excellent moyen d’extraire des informations d’une invite, mais aussi de structurer les réponses du LLM et de disposer de fonctionnalités réutilisables.

Nous devons maintenant voir comment utiliser cela dans notre application.

## Intégrer les appels de fonctions dans une application

Après avoir testé la réponse mise en forme du LLM, nous pouvons maintenant l’intégrer à une application.

### Gérer le flux

Pour intégrer cela à notre application, suivons les étapes suivantes :

1. Tout d’abord, appelons les services OpenAI et extrayons les éléments d’appel de fonction de la réponse `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Nous allons maintenant définir la fonction qui appellera l’API Microsoft Learn pour obtenir une liste de cours :

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Remarquez que nous créons maintenant une véritable fonction Python correspondant aux noms de fonction introduits dans la `functions` variable. Nous effectuons également de véritables appels à une API externe pour récupérer les données nécessaires. Dans ce cas, nous interrogeons l’API Microsoft Learn pour rechercher des modules de formation.

Bon, nous avons créé des `functions` variables et une fonction Python correspondante. Comment indiquer au LLM comment les associer pour que notre fonction Python soit appelée ?

1. Pour savoir si nous devons appeler une fonction Python, nous devons examiner la réponse du LLM et vérifier si elle contient un élément `function_call` puis appeler la fonction indiquée. Voici comment effectuer cette vérification :

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Ces trois lignes nous permettent d’extraire le nom de la fonction et ses arguments, puis de l’appeler :

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Voici la sortie obtenue lors de l’exécution de notre code :

   **Sortie**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Nous allons maintenant envoyer le message mis à jour, `messages` au LLM afin de recevoir une réponse en langage naturel plutôt qu’une réponse au format JSON d’API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Sortie**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Devoir

Pour poursuivre votre apprentissage de l’appel de fonctions avec Azure OpenAI, vous pouvez créer :

- D’autres paramètres de la fonction qui pourraient aider les apprenants à trouver davantage de cours.
- Un autre appel de fonction qui recueille plus d’informations auprès de l’apprenant, comme sa langue maternelle
- Une gestion des erreurs lorsque l’appel de fonction et/ou l’appel d’API ne renvoient aucun cours adapté

Conseil : consultez la [documentation de référence de l’API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) pour découvrir si et où ces données sont disponibles.

## Excellent travail! Poursuivez votre parcours

Après avoir terminé cette leçon, découvrez notre [collection de ressources d’apprentissage sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour approfondir vos connaissances en IA générative!

Passez à la leçon 12, où nous verrons comment [concevoir l’UX des applications d’IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->