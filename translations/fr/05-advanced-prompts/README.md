# Créer des prompts avancés

[![Créer des prompts avancés](../../../translated_images/fr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Récapitulons quelques enseignements du chapitre précédent :

> Le _prompt engineering_ est le processus par lequel nous **guidons le modèle vers des réponses plus pertinentes** en lui fournissant des instructions ou un contexte plus utiles.

La rédaction des prompts comporte également deux étapes : construire le prompt en fournissant un contexte pertinent, puis _l’optimiser_, pour l’améliorer progressivement.

À ce stade, nous comprenons les bases de la rédaction des prompts, mais nous devons approfondir le sujet. Dans ce chapitre, vous passerez de l’essai de différents prompts à la compréhension des raisons pour lesquelles certains sont meilleurs que d’autres. Vous apprendrez à construire des prompts en suivant quelques techniques de base applicables à n’importe quel LLM.

## Introduction

Dans ce chapitre, nous aborderons les sujets suivants :

- Approfondir vos connaissances en prompt engineering en appliquant différentes techniques à vos prompts.
- Configurer vos prompts pour faire varier le résultat.

## Objectifs d’apprentissage

À l’issue de cette leçon, vous serez capable de :

- Appliquer des techniques de prompt engineering qui améliorent les résultats de vos prompts.
- Rédiger des prompts dont les résultats sont variables ou déterministes.

## Prompt engineering

Le prompt engineering consiste à créer des prompts qui produiront le résultat souhaité. Il ne se résume pas à la rédaction d’un texte servant de prompt. Ce n’est pas une discipline d’ingénierie à proprement parler, mais plutôt un ensemble de techniques que vous pouvez appliquer pour obtenir le résultat souhaité.

### Exemple de prompt

Prenons un prompt de base comme celui-ci :

> Génère 10 questions de géographie.

Dans ce prompt, vous appliquez en réalité un ensemble de techniques différentes.

Décomposons-le.

- **Contexte**, vous précisez qu’il doit porter sur la « géographie ».
- **Limitation du résultat**, vous ne voulez pas plus de 10 questions.

### Limites d’un prompt simple

Vous obtiendrez peut-être le résultat souhaité, ou peut-être pas. Les questions seront générées, mais la géographie est un vaste sujet et le résultat risque de ne pas vous convenir pour les raisons suivantes :

- **Sujet vaste**, vous ne savez pas si les questions porteront sur les pays, les capitales, les fleuves, etc.
- **Format**, et si vous souhaitiez que les questions soient mises en forme d’une certaine manière ?

Comme vous pouvez le constater, de nombreux éléments sont à prendre en compte lors de la création de prompts.

Jusqu’à présent, nous avons vu un exemple simple de prompt. Mais l’IA générative peut faire bien plus pour aider les personnes dans divers métiers et secteurs. Découvrons maintenant quelques techniques de base.

### Techniques de prompting

Tout d’abord, nous devons comprendre que le prompting est une propriété _émergente_ d’un LLM, ce qui signifie qu’il ne s’agit pas d’une fonctionnalité intégrée au modèle, mais plutôt de quelque chose que nous découvrons en l’utilisant.

Il existe quelques techniques de base que nous pouvons utiliser pour interroger un LLM. Découvrons-les.

- **Prompting zero-shot**, il s’agit de la forme la plus élémentaire de prompting. Un seul prompt demande une réponse au LLM, qui s’appuie uniquement sur ses données d’entraînement.
- **Prompting few-shot**, ce type de prompting guide le LLM en lui fournissant un ou plusieurs exemples sur lesquels il peut s’appuyer pour générer sa réponse.
- **Chaîne de pensée**, ce type de prompting indique au LLM comment décomposer un problème en plusieurs étapes.
- **Connaissances générées**, pour améliorer la réponse à un prompt, vous pouvez y ajouter des faits ou des connaissances générés.
- **Du plus simple au plus complexe**, comme la chaîne de pensée, cette technique consiste à décomposer un problème en une série d’étapes, puis à demander de les exécuter dans l’ordre.
- **Auto-amélioration**, cette technique consiste à demander au LLM de critiquer son résultat, puis de l’améliorer.
- **Prompting maïeutique**. L’objectif est ici de vous assurer que la réponse du LLM est correcte en lui demandant d’expliquer différentes parties de sa réponse. Il s’agit d’une forme d’auto-amélioration.

### Prompting zero-shot

Ce style de prompting est très simple : il consiste en un seul prompt. C’est probablement la technique que vous utilisez lorsque vous commencez à découvrir les LLM. Voici un exemple :

- Prompt : « Qu’est-ce que l’algèbre ? »
- Réponse : « L’algèbre est une branche des mathématiques qui étudie les symboles mathématiques et les règles permettant de les manipuler. »

### Prompting few-shot

Ce style de prompting aide le modèle en lui fournissant quelques exemples avec la demande. Il consiste en un seul prompt accompagné de données supplémentaires propres à la tâche. Voici un exemple :

- Prompt : « Écris un poème dans le style de Shakespeare. Voici quelques exemples de sonnets de Shakespeare :
  Sonnnet 18 : “Dois-je te comparer à un jour d’été ? Tu es plus ravissante et plus tempérée…”
  Sonnet 116 : “Ne m’opposez aucun obstacle à l’union des âmes fidèles. L’amour n’est pas l’amour s’il change lorsqu’il voit un changement…”
  Sonnet 132 : “J’aime tes yeux, et eux, par pitié pour moi, sachant que ton cœur me tourmente avec dédain…”
  Maintenant, écris un sonnet sur la beauté de la lune. »
- Réponse : « Dans le ciel, la lune luit doucement, sa lumière argentée répand une douce grâce… »

Les exemples fournissent au LLM le contexte, le format ou le style du résultat souhaité. Ils aident le modèle à comprendre la tâche précise et à générer des réponses plus exactes et pertinentes.

### Chaîne de pensée

La chaîne de pensée est une technique très intéressante, car elle consiste à guider le LLM à travers une série d’étapes. L’idée est de lui donner des instructions de manière à ce qu’il comprenne comment faire quelque chose. Considérez l’exemple suivant, avec et sans chaîne de pensée :

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Le LLM répond 5, ce qui est incorrect. Le bon résultat est 1 pomme, selon le calcul (5 -3 -2 + 1 = 1).

Alors, comment apprendre au LLM à effectuer correctement ce calcul ?

Essayons la chaîne de pensée. L’appliquer consiste à :

1. Donner au LLM un exemple similaire.
1. Montrer le calcul et expliquer comment le faire correctement.
1. Fournir le prompt d’origine.

Voici comment procéder :

- Prompt : « Lisa a 7 pommes, en jette 1, en donne 4 à Bart, puis Bart lui en rend une :
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice a 5 pommes, en jette 3, en donne 2 à Bob, puis Bob lui en rend une. Combien de pommes Alice a-t-elle ? »
  Réponse : 1

Remarquez que nous rédigeons des prompts nettement plus longs, avec un autre exemple et un calcul, avant de fournir le prompt d’origine, et que nous obtenons ainsi la bonne réponse : 1.

Comme vous pouvez le constater, la chaîne de pensée est une technique très puissante.

### Connaissances générées

Souvent, lorsque vous souhaitez construire un prompt, vous voulez le faire à partir des données de votre entreprise. Une partie du prompt doit provenir de l’entreprise, tandis que l’autre doit correspondre au prompt qui vous intéresse.

Par exemple, voici à quoi pourrait ressembler votre prompt si vous travaillez dans le secteur de l’assurance :

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ci-dessus, vous voyez comment le prompt est construit à partir d’un modèle. Dans ce modèle, plusieurs variables, représentées par `{{variable}}`, seront remplacées par des valeurs réelles provenant de l’API de l’entreprise.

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

L’exécution de ce prompt dans un LLM produira une réponse comme celle-ci :

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Comme vous pouvez le constater, la réponse suggère également une assurance vie, ce qu’elle ne devrait pas faire. Ce résultat indique que nous devons optimiser le prompt en le reformulant pour préciser plus clairement ce qui est autorisé. Après quelques _essais et erreurs_, nous obtenons le prompt suivant :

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

Remarquez qu’ajouter _type_ et _coût_ et utiliser également le mot-clé _restreindre_ aide le LLM à comprendre ce que nous voulons.

Nous obtenons maintenant la réponse suivante :

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Cet exemple visait à montrer que, même lorsque nous utilisons une technique de base comme les _connaissances générées_, nous devons malgré tout, dans la plupart des cas, optimiser le prompt pour obtenir le résultat souhaité.

### Du plus simple au plus complexe

L’idée du prompting « du plus simple au plus complexe » est de décomposer un problème plus vaste en sous-problèmes. Cela permet de guider le LLM afin qu’il sache comment « venir à bout » du problème général. Un bon exemple pourrait concerner la science des données : vous pouvez demander au LLM de décomposer un problème comme suit :

> Prompt : Comment effectuer une analyse de données en 5 étapes ?

Votre assistant IA répond :

1. Collecter les données
1. Nettoyer les données
1. Analyser les données
1. Représenter les données
1. Présenter les données

### Auto-amélioration : critiquer les résultats

Avec les IA génératives et les LLM, vous ne pouvez pas faire confiance aux résultats sans les vérifier. Après tout, le LLM vous présente simplement ce qu’il est le plus susceptible de dire ensuite, et non ce qui est correct. Il est donc judicieux de lui demander de se critiquer lui-même, ce qui nous amène à la technique d’auto-amélioration.

Voici comment procéder, en suivant ces étapes :

1. Prompt initial demandant au LLM de résoudre un problème
1. Le LLM répond
1. Vous critiquez la réponse et demandez à l’IA de l’améliorer
1. Le LLM répond de nouveau, en tenant compte cette fois de la critique et en proposant des solutions qu’il a trouvées

Vous pouvez répéter ce processus autant de fois que vous le souhaitez.

Voici un exemple utilisant cette technique :

> Prompt : « Crée une API Web Python avec des routes pour les produits et les clients »

Réponse de l’IA :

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

> Prompt : propose 3 améliorations du code ci-dessus

Réponse de l’IA :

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

Comme vous pouvez le constater, la réponse de l’IA améliore le premier code proposé grâce à la critique de la première réponse.

### Prompting maïeutique

Le prompting maïeutique est une technique similaire à l’auto-amélioration, mais qui consiste plutôt à demander au LLM de s’expliquer. L’objectif est de réduire les incohérences dans les résultats du LLM afin de s’assurer qu’il parvient à la bonne réponse. Voici le processus à suivre :

1. Demander au LLM de répondre à une question
1. Pour chaque partie de la réponse, demander au LLM de l’expliquer plus en détail.
1. En cas d’incohérences, écarter les parties incohérentes.

Répéter les étapes 2 et 3 jusqu’à avoir examiné toutes les parties et être satisfait de la réponse.

Voici un exemple de prompt :

> prompt : Comment créer un plan de crise en 5 étapes pour atténuer une pandémie ?
> Réponse du LLM :

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Il a défini 5 étapes, mais pouvons-nous vérifier si elles sont correctes ? Demandons au LLM d’expliquer chaque étape :

> prompt : Explique plus en détail la première étape. Quels sont les risques liés à une pandémie ?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

À ce stade, nous voulons nous assurer que le LLM a raison. Nous lui demandons donc d’expliquer plus en détail le premier risque et espérons que son explication concordera avec la réponse ci-dessus :

> prompt : En cas de pandémie, quel est le risque le plus important et pourquoi ?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quels sont les deux risques les plus importants lors d’une pandémie ?

```text
The two biggest risks are loss of life and loss of business.
```

À ce stade, le LLM est cohérent et cite « la vie » et « les entreprises » comme les deux principaux risques. Nous pouvons maintenant passer à l’étape suivante avec une confiance raisonnable. Toutefois, nous ne devons pas faire aveuglément confiance au LLM : nous devons toujours vérifier les résultats.

## Faire varier vos résultats

Les LLM sont par nature non déterministes, ce qui signifie que vous obtiendrez des résultats différents à chaque exécution du même prompt. Essayez par exemple le prompt suivant :

> « Génère le code d’une API Web Python »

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

La réexécution du même prompt génère une réponse légèrement différente :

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

> La variabilité des résultats pose-t-elle donc un problème ?

Cela dépend de ce que vous cherchez à faire. Si vous voulez une réponse précise, c’est un problème. Si un résultat variable vous convient, comme avec « Génère trois questions de géographie quelconques », ce n’en est pas un.

### Utiliser la température pour faire varier vos résultats

D’accord, nous avons décidé de limiter les résultats pour les rendre plus prévisibles, c’est-à-dire plus déterministes. Comment faire ?

La température est une valeur comprise entre 0 et 1 : 0 correspond au résultat le plus déterministe et 1 au résultat le plus variable. La valeur par défaut est 0,7. Voyons ce qui se passe lors de deux exécutions du même prompt avec une température réglée sur 0,1 :

> « Génère le code d’une API Web Python »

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

La réexécution du prompt donne le résultat suivant :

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

Il n’y a qu’une infime différence entre ces deux résultats. Faisons l’inverse cette fois et réglons la température sur 0,9 :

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

et la deuxième tentative avec une température de 0,9 :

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

Comme vous pouvez le constater, les résultats ne pourraient pas être plus différents.

> Notez qu’il existe d’autres paramètres que vous pouvez modifier pour faire varier les résultats, comme top-k, top-p, la pénalité de répétition, la pénalité de longueur et la pénalité de diversité, mais ils ne sont pas abordés dans ce programme.

## Bonnes pratiques

Il existe de nombreuses pratiques que vous pouvez appliquer pour essayer d’obtenir ce que vous voulez. Vous trouverez votre propre style à mesure que vous utiliserez de plus en plus les prompts.

En plus des techniques que nous avons abordées, voici quelques bonnes pratiques à prendre en compte lorsque vous rédigez des prompts pour un LLM.

Voici quelques bonnes pratiques à prendre en compte :

- **Précisez le contexte**. Le contexte est important : plus vous pouvez préciser des éléments comme le domaine, le sujet, etc., meilleurs seront les résultats.
- Limitez la sortie. Si vous souhaitez un nombre précis d’éléments ou une longueur précise, indiquez-le.
- **Précisez à la fois le quoi et le comment**. N’oubliez pas de préciser à la fois ce que vous souhaitez et la manière dont vous le souhaitez. Par exemple : « Crée une API Web Python avec les routes products et customers, et répartis-la en 3 fichiers. »
- **Utilisez des modèles**. Souvent, vous souhaiterez enrichir vos prompts avec des données de votre entreprise. Pour cela, utilisez des modèles. Ceux-ci peuvent contenir des variables que vous remplacez par des données réelles.
- **Soignez l’orthographe**. Les LLM peuvent vous fournir une réponse correcte, mais si vous soignez l’orthographe, vous obtiendrez une meilleure réponse.

## Exercice

À la racine du dépôt, installez les dépendances de l’exercice Flask et de la solution de référence.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Lancez le projet de démarrage depuis la racine du dépôt.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Voici du code Python qui montre comment créer une API simple avec Flask :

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

Utilisez un assistant IA comme GitHub Copilot ou ChatGPT et appliquez la technique « self-refine » pour améliorer le code.

## Solution

Essayez de résoudre l’exercice en ajoutant des prompts appropriés au code.

> [!TIP]
> Formulez un prompt pour lui demander d’améliorer le code. Il est préférable de limiter le nombre d’améliorations. Vous pouvez également demander des améliorations d’un type particulier, par exemple en matière d’architecture, de performances ou de sécurité.

[Solution](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Après avoir arrêté le serveur de démarrage, exécutez la solution dans le même environnement Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Vérification des connaissances

Pourquoi utiliserais-je le prompting en chaîne de pensée ? Montrez-moi une réponse correcte et deux réponses incorrectes.

1. Pour apprendre au LLM à résoudre un problème.
1. B, pour apprendre au LLM à trouver des erreurs dans le code.
1. C, pour demander au LLM de proposer différentes solutions.

A : 1, car la chaîne de pensée consiste à montrer au LLM comment résoudre un problème en lui fournissant une série d’étapes, ainsi que des problèmes similaires et la façon dont ils ont été résolus.

## 🚀 Défi

Vous venez d’utiliser la technique self-refine dans l’exercice. Choisissez un programme que vous avez créé et réfléchissez aux améliorations que vous aimeriez y apporter. Utilisez ensuite la technique self-refine pour appliquer les changements proposés. Que pensez-vous du résultat : est-il meilleur ou pire ?

## Excellent travail! Poursuivez votre apprentissage

Après avoir terminé cette leçon, découvrez notre [collection d’apprentissage sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à approfondir vos connaissances en IA générative!

Passez à la leçon 6, où nous mettrons en pratique nos connaissances en ingénierie des prompts en [créant des applications de génération de texte](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->