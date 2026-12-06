# Créer des prompts avancés

[![Créer des prompts avancés](../../../translated_images/fr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Récapitulons certaines leçons du chapitre précédent :

> L’_ingénierie_ des prompts est le processus par lequel nous **guidons le modèle vers des réponses plus pertinentes** en fournissant des instructions ou un contexte plus utiles.

Il y a aussi deux étapes pour écrire des prompts : construire le prompt, en fournissant un contexte pertinent, et _l’optimisation_, comment améliorer progressivement le prompt.

À ce stade, nous avons une compréhension basique de la manière d’écrire des prompts, mais nous devons aller plus loin. Dans ce chapitre, vous passerez de l’essai de divers prompts à la compréhension des raisons pour lesquelles un prompt est meilleur qu’un autre. Vous apprendrez comment construire des prompts en suivant quelques techniques de base applicables à tout LLM.

## Introduction

Dans ce chapitre, nous aborderons les sujets suivants :

- Approfondir vos connaissances en ingénierie des prompts en appliquant différentes techniques à vos prompts.
- Configurer vos prompts pour varier la sortie.

## Objectifs d'apprentissage

Après avoir terminé cette leçon, vous serez capable de :

- Appliquer des techniques d'ingénierie des prompts qui améliorent le résultat de vos prompts.
- Effectuer des sollicitations soit variées soit déterministes.

## Ingénierie des prompts

L’ingénierie des prompts est le processus de création de prompts qui produiront le résultat souhaité. Il y a plus dans l’ingénierie des prompts que simplement écrire un prompt texte. L’ingénierie des prompts n’est pas une discipline d’ingénierie, c’est plutôt un ensemble de techniques que vous pouvez appliquer pour obtenir le résultat désiré.

### Un exemple de prompt

Prenons un prompt basique comme celui-ci :

> Génère 10 questions sur la géographie.

Dans ce prompt, vous appliquez en fait un ensemble de différentes techniques de prompt.

Décomposons cela.

- **Contexte**, vous spécifiez que cela doit porter sur la "géographie".
- **Limiter la sortie**, vous voulez pas plus de 10 questions.

### Limites du prompt simple

Vous obtiendrez peut-être ou non le résultat souhaité. Vos questions seront générées, mais la géographie est un vaste sujet et vous n’obtiendrez peut-être pas ce que vous voulez pour les raisons suivantes :

- **Sujet vaste**, vous ne savez pas si ce sera à propos des pays, capitales, rivières, etc.
- **Format**, que faire si vous vouliez que les questions soient formatées d’une certaine manière ?

Comme vous pouvez le voir, il y a beaucoup à prendre en compte lors de la création de prompts.

Jusqu’à présent, nous avons vu un exemple simple de prompt, mais l'IA générative est capable de bien plus pour aider des personnes dans divers rôles et industries. Explorons maintenant quelques techniques de base.

### Techniques pour le prompting

D’abord, il faut comprendre que le prompting est une propriété _émergente_ d’un LLM, ce qui signifie que ce n’est pas une fonctionnalité intégrée au modèle mais plutôt quelque chose que nous découvrons en l’utilisant.

Il existe quelques techniques de base que nous pouvons utiliser pour solliciter un LLM. Explorons-les.

- **Zero-shot prompting**, c’est la forme la plus basique de prompting. Il s’agit d’un prompt unique demandant une réponse au LLM basée uniquement sur ses données d’entraînement.
- **Few-shot prompting**, ce type de prompting guide le LLM en fournissant un ou plusieurs exemples sur lesquels il peut s’appuyer pour générer sa réponse.
- **Chain-of-thought**, ce type de prompting indique au LLM comment décomposer un problème en étapes.
- **Savoir généré**, pour améliorer la réponse à un prompt, vous pouvez fournir des faits ou connaissances générés en plus de votre prompt.
- **Moins au plus**, comme chain-of-thought, cette technique consiste à décomposer un problème en une série d’étapes et à demander que ces étapes soient effectuées dans l’ordre.
- **Auto-affinage**, cette technique consiste à critiquer la sortie du LLM puis à lui demander de s’améliorer.
- **Prompting maïeutique**. Ce que vous voulez ici, c’est garantir que la réponse du LLM est correcte et lui demander d’expliquer diverses parties de la réponse. C’est une forme d’auto-affinage.

### Zero-shot prompting

Ce style de prompting est très simple, il consiste en un prompt unique. Cette technique est probablement celle que vous utilisez en commençant à apprendre sur les LLMs. Voici un exemple :

- Prompt : "Qu’est-ce que l’algèbre ?"
- Réponse : "L’algèbre est une branche des mathématiques qui étudie les symboles mathématiques et les règles pour manipuler ces symboles."

### Few-shot prompting

Ce style de prompting aide le modèle en fournissant quelques exemples avec la demande. Il consiste en un prompt unique avec des données spécifiques à la tâche. Voici un exemple :

- Prompt : "Écris un poème dans le style de Shakespeare. Voici quelques exemples de sonnets shakespearien :
  Sonnet 18 : 'Dois-je te comparer à un jour d'été ? Tu es plus charmant et plus tempéré...'
  Sonnet 116 : 'Ne permets pas au mariage des esprits vrais D'admettre des obstacles. L'amour n'est pas amour Qui change en découvrant un changement...'
  Sonnet 132 : 'Tes yeux j’aime, et eux, compatissants envers moi, Sachant que ton cœur me tourmente avec mépris,...'
  Maintenant, écris un sonnet sur la beauté de la lune."
- Réponse : "Dans le ciel, la lune brille doucement, Dans une lumière argentée qui projette sa douce grâce,..."

Les exemples fournissent au LLM le contexte, le format ou le style de la sortie désirée. Ils aident le modèle à comprendre la tâche spécifique et à générer des réponses plus précises et pertinentes.

### Chain-of-thought

Chain-of-thought est une technique très intéressante car il s’agit de faire passer le LLM par une série d’étapes. L’idée est d’instruire le LLM de manière à ce qu’il comprenne comment faire quelque chose. Considérez l’exemple suivant, avec et sans chain-of-thought :

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Le LLM répond 5, ce qui est incorrect. La réponse correcte est 1 pomme, donné le calcul (5 - 3 - 2 + 1 = 1).

Alors, comment pouvons-nous apprendre au LLM à faire cela correctement ?

Essayons chain-of-thought. Appliquer chain-of-thought signifie :

1. Donner au LLM un exemple similaire.
1. Montrer le calcul, et comment le calculer correctement.
1. Fournir le prompt original.

Voici comment :

- Prompt : "Lisa a 7 pommes, jette 1 pomme, donne 4 pommes à Bart et Bart en rend une :
  7 - 1 = 6
  6 - 4 = 2
  2 + 1 = 3  
  Alice a 5 pommes, jette 3 pommes, donne 2 à Bob et Bob en rend une, combien de pommes Alice a-t-elle ?"
  Réponse : 1

Notez comment nous écrivons des prompts sensiblement plus longs avec un autre exemple, un calcul, puis le prompt original et nous obtenons la bonne réponse 1.

Comme vous pouvez le voir, chain-of-thought est une technique très puissante.

### Savoir généré

Souvent, lorsque vous voulez construire un prompt, vous souhaitez le faire en utilisant les données de votre propre entreprise. Vous souhaitez qu’une partie du prompt provienne de l’entreprise et l’autre partie soit le prompt réel qui vous intéresse.

Par exemple, voici à quoi pourrait ressembler votre prompt si vous êtes dans le secteur de l’assurance :

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ci-dessus, vous voyez comment le prompt est construit en utilisant un modèle. Dans le modèle, il y a un certain nombre de variables, notées `{{variable}}`, qui seront remplacées par des valeurs réelles provenant d’une API d’entreprise.

Voici un exemple de ce à quoi pourrait ressembler le prompt une fois les variables remplacées par du contenu provenant de votre entreprise :

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

Envoyer ce prompt à un LLM produira une réponse comme celle-ci :

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Comme vous pouvez le voir, il suggère également l’assurance vie, ce qu’il ne devrait pas faire. Ce résultat indique que nous devons optimiser le prompt en le rendant plus clair sur ce qui est autorisé. Après quelques _essais et erreurs_, nous parvenons au prompt suivant :

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

Notez comment ajouter _type_ et _cost_ et aussi utiliser le mot-clé _restrict_ aide le LLM à comprendre ce que nous voulons.

Maintenant nous obtenons la réponse suivante :

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

L’objectif de cet exemple était de montrer que même en utilisant une technique basique comme le _savoir généré_, il faut quand même optimiser le prompt dans la plupart des cas pour obtenir le résultat souhaité.

### Moins au plus

L’idée du prompt Moins-au-plus est de décomposer un problème plus grand en sous-problèmes. De cette façon, vous aidez à guider le LLM sur la manière de "conquérir" le problème plus grand. Un bon exemple pourrait être en science des données où vous pouvez demander au LLM de diviser un problème ainsi :

> Prompt : Comment réaliser une data science en 5 étapes ?

Avec votre assistant IA répondant :

1. Collecter les données
1. Nettoyer les données
1. Analyser les données
1. Tracer les données
1. Présenter les données

### Auto-affinage, critique des résultats

Avec les IA génératives et les LLM, vous ne pouvez pas faire totalement confiance à la sortie. Vous devez la vérifier. Après tout, le LLM ne vous présente que la chose la plus probable à dire ensuite, pas ce qui est correct. Donc, une bonne idée est de demander au LLM de se critiquer lui-même, ce qui nous mène à la technique d’auto-affinage.

Le fonctionnement est le suivant :

1. Demande initiale demandant au LLM de résoudre un problème
1. Réponse du LLM
1. Vous critiquez la réponse et demandez à l’IA de s’améliorer
1. Le LLM répond à nouveau, cette fois en tenant compte de la critique et suggère des solutions qu’il a imaginées

Vous pouvez répéter ce processus autant de fois que vous le souhaitez.

Voici un exemple utilisant cette technique :

> Prompt : "Créer une API Web Python avec les routes produits et clients"

Réponse IA :

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> Prompt : suggérer 3 améliorations du code ci-dessus

Réponse IA :

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

Comme vous pouvez le voir, la réponse IA ci-dessus améliore le premier code suggéré grâce à la critique de la première réponse.

### Prompting maïeutique

Le prompting maïeutique est une technique similaire à l’auto-affinage mais qui consiste plutôt à demander au LLM de s’expliquer. Le but est de réduire les incohérences dans la sortie du LLM afin de s’assurer qu’il arrive à la bonne réponse. Le flux de travail à suivre est :

1. Demander au LLM de répondre à une question
1. Pour chaque partie de la réponse, demander au LLM de l’expliquer plus en détail.
1. Si des incohérences existent, écarter les parties incohérentes.

Répétez 2 et 3 jusqu’à ce que vous ayez parcouru toutes les parties et que vous soyez satisfait de la réponse.

Voici un exemple de prompt :

> prompt : Comment puis-je créer un plan de crise pour atténuer une pandémie en 5 étapes ?
> Réponse du LLM :

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Il identifie 5 étapes, mais pouvons-nous déterminer si c’est correct ? Demandons au LLM d’expliquer chaque étape :

> prompt : Explique la première étape plus en détail, quels sont les risques en détail avec une pandémie ?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

À ce stade, nous voulons nous assurer que le LLM est correct, alors nous lui demandons d’expliquer le premier risque plus en détail et espérons que ce soit cohérent avec la réponse ci-dessus :

> prompt : Dans une pandémie, quel est le risque le plus important et pourquoi ?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quels sont les deux plus grands risques dans une pandémie ?

```text
The two biggest risks are loss of life and loss of business.
```

À ce stade, le LLM est cohérent et mentionne "vie" et "entreprises" comme les deux plus grands risques. Nous pouvons maintenant passer à l’étape suivante et avoir assez confiance. Cependant, nous ne devons pas faire confiance aveuglément au LLM, il faut toujours vérifier la sortie.

## Varier votre sortie

Les LLM sont non déterministes par nature, ce qui signifie que vous obtenez des résultats différents à chaque fois que vous lancez le même prompt. Essayez par exemple le prompt suivant :

> "Génère du code pour une API Web Python"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

Relancer le même prompt génère une réponse légèrement différente :

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> Alors la sortie variée est-elle un problème ?

Cela dépend de ce que vous essayez de faire. Si vous voulez une réponse spécifique, alors c’est un problème. Si une sortie variée comme "Générer n’importe quelles 3 questions sur la géographie" vous convient, alors ce n’est pas un problème.

### Utiliser la température pour varier votre sortie

Ok, nous avons décidé que nous voulons limiter la sortie pour qu’elle soit plus prévisible, c’est-à-dire plus déterministe. Comment faire cela ?

La température est une valeur comprise entre 0 et 1, où 0 est la plus déterministe et 1 la plus variée. La valeur par défaut est 0,7. Voyons ce qui se passe avec deux exécutions du même prompt avec la température réglée à 0,1 :

> "Génère du code pour une API Web Python"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

Relancer ce prompt nous donne ce résultat :

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

Il y a seulement une toute petite différence entre ces deux sorties. Faisons l’inverse cette fois, réglons la température à 0,9 :

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

et la deuxième tentative avec la température à 0,9 :

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

Comme vous le voyez, les résultats ne pourraient pas être plus variés.

> Notez qu’il existe plus de paramètres que vous pouvez modifier pour varier la sortie, comme top-k, top-p, pénalité de répétition, pénalité de longueur et pénalité de diversité mais ils sont hors du cadre de ce curriculum.

## Bonnes pratiques

Il existe de nombreuses pratiques que vous pouvez appliquer pour essayer d’obtenir ce que vous voulez. Vous trouverez votre propre style à mesure que vous utiliserez de plus en plus le prompting.

En plus des techniques que nous avons abordées, il y a quelques bonnes pratiques à considérer lors du prompting d’un LLM.

Voici quelques bonnes pratiques à prendre en compte :

- **Spécifiez le contexte**. Le contexte est important, plus vous pouvez spécifier comme le domaine, le sujet, etc., mieux c’est.
- Limitez la sortie. Si vous voulez un nombre spécifique d’éléments ou une longueur précise, précisez-le.
- **Spécifiez à la fois quoi et comment**. N’oubliez pas de mentionner à la fois ce que vous voulez et comment vous le voulez, par exemple « Créez une API Web Python avec les routes produits et clients, divisez-la en 3 fichiers ».
- **Utilisez des modèles**. Souvent, vous voudrez enrichir vos prompts avec des données de votre entreprise. Utilisez des modèles pour cela. Les modèles peuvent contenir des variables que vous remplacerez par des données réelles.
- **Orthographiez correctement**. Les LLM peuvent vous fournir une réponse correcte, mais si vous orthographiez correctement, vous obtiendrez une meilleure réponse.

## Exercice

Depuis la racine du dépôt, installez les dépendances pour l’exercice Flask et la solution de référence.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Lancez le starter depuis la racine du dépôt.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Voici un code en Python montrant comment construire une API simple avec Flask :

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

Utilisez un assistant IA comme GitHub Copilot ou ChatGPT et appliquez la technique de « self-refine » pour améliorer le code.

## Solution

Veuillez essayer de résoudre l’exercice en ajoutant des prompts appropriés dans le code.

> [!TIP]
> Formulez un prompt pour demander une amélioration, il est judicieux de limiter le nombre d’améliorations. Vous pouvez aussi demander d’améliorer d’une certaine manière, par exemple l’architecture, la performance, la sécurité, etc.

[Solution](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Après avoir arrêté le serveur starter, lancez la solution avec le même environnement Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Vérification des connaissances

Pourquoi utiliserais-je le chain-of-thought prompting ? Montrez-moi 1 réponse correcte et 2 réponses incorrectes.

1. Pour apprendre au LLM comment résoudre un problème.
1. B, Pour apprendre au LLM à trouver des erreurs dans le code.
1. C, Pour instruire le LLM à proposer différentes solutions.

A : 1, parce que le chain-of-thought consiste à montrer au LLM comment résoudre un problème en lui fournissant une série d’étapes, ainsi que des problèmes similaires et comment ils ont été résolus.

## 🚀 Défi

Vous venez d’utiliser la technique de self-refine dans l’exercice. Prenez un programme que vous avez créé et réfléchissez aux améliorations que vous souhaiteriez lui appliquer. Maintenant, utilisez la technique de self-refine pour appliquer les changements proposés. Que pensez-vous du résultat, meilleur ou pire ?

## Excellent travail ! Continuez votre apprentissage

Après avoir terminé cette leçon, consultez notre [collection d’apprentissage sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à renforcer vos connaissances sur l’IA générative !

Rendez-vous à la Leçon 6 où nous appliquerons nos connaissances en Prompt Engineering en [créant des applications de génération de texte](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->