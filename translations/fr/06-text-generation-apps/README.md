# Création d’applications de génération de texte

[![Création d’applications de génération de texte](../../../translated_images/fr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Cliquez sur l’image ci-dessus pour visionner la vidéo de cette leçon)_

Vous avez découvert jusqu’à présent dans ce programme qu’il existe des concepts fondamentaux comme les prompts, ainsi qu’une discipline entière appelée « ingénierie des prompts ». De nombreux outils avec lesquels vous pouvez interagir, comme ChatGPT, Office 365, Microsoft Power Platform et bien d’autres, vous permettent d’utiliser des prompts pour accomplir une tâche.

Pour ajouter une telle expérience à une application, vous devez comprendre des concepts comme les prompts et les complétions, puis choisir une bibliothèque avec laquelle travailler. C’est exactement ce que vous apprendrez dans ce chapitre.

## Introduction

Dans ce chapitre, vous allez :

- Découvrir la bibliothèque openai et ses concepts fondamentaux.
- Créer une application de génération de texte à l’aide d’openai.
- Comprendre comment utiliser des concepts comme le prompt, la température et les jetons pour créer une application de génération de texte.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez capable de :

- Expliquer ce qu’est une application de génération de texte.
- Créer une application de génération de texte à l’aide d’openai.
- Configurer votre application pour utiliser plus ou moins de jetons et également modifier la température afin d’obtenir des résultats variés.

## Qu’est-ce qu’une application de génération de texte ?

Normalement, lorsque vous créez une application, elle possède une interface comme celle-ci :

- Basée sur des commandes. Les applications console sont des applications typiques dans lesquelles vous saisissez une commande qui exécute une tâche. Par exemple, `git` est une application basée sur des commandes.
- Interface utilisateur (UI). Certaines applications possèdent une interface utilisateur graphique (GUI), dans laquelle vous cliquez sur des boutons, saisissez du texte, sélectionnez des options et bien plus encore.

### Les applications console et les interfaces utilisateur sont limitées

Comparez cela à une application basée sur des commandes dans laquelle vous saisissez une commande :

- **Elle est limitée**. Vous ne pouvez pas saisir n’importe quelle commande, seulement celles prises en charge par l’application.
- **Spécifique à une langue**. Certaines applications prennent en charge de nombreuses langues, mais par défaut, l’application est conçue pour une langue spécifique, même si vous pouvez ajouter la prise en charge d’autres langues.

### Avantages des applications de génération de texte

Alors, en quoi une application de génération de texte est-elle différente ?

Dans une application de génération de texte, vous disposez de plus de flexibilité : vous n’êtes pas limité à un ensemble de commandes ou à une langue de saisie spécifique. À la place, vous pouvez utiliser le langage naturel pour interagir avec l’application. Autre avantage : vous interagissez déjà avec une source de données entraînée sur un vaste corpus d’informations, alors qu’une application traditionnelle peut être limitée aux données présentes dans une base de données.

### Que puis-je créer avec une application de génération de texte ?

Vous pouvez créer de nombreuses choses. Par exemple :

- **Un chatbot**. Un chatbot qui répond aux questions sur des sujets comme votre entreprise et ses produits peut être une bonne option.
- **Un assistant**. Les LLM sont très performants pour des tâches comme résumer du texte, en extraire des informations, produire du texte comme des CV et bien plus encore.
- **Un assistant de programmation**. Selon le modèle de langage que vous utilisez, vous pouvez créer un assistant de programmation qui vous aide à écrire du code. Par exemple, vous pouvez utiliser un produit comme GitHub Copilot ou ChatGPT pour vous aider à écrire du code.

## Comment commencer ?

Eh bien, vous devez trouver un moyen d’intégrer un LLM, ce qui implique généralement les deux approches suivantes :

- Utiliser une API. Ici, vous construisez des requêtes web contenant votre prompt et récupérez le texte généré.
- Utiliser une bibliothèque. Les bibliothèques permettent d’encapsuler les appels d’API et de les rendre plus faciles à utiliser.

## Bibliothèques/SDK

Il existe quelques bibliothèques bien connues pour travailler avec les LLM, comme :

- **openai**, cette bibliothèque facilite la connexion à votre modèle et l’envoi de prompts.

Il existe également des bibliothèques de plus haut niveau, comme :

- **Langchain**. Langchain est bien connu et prend en charge Python.
- **Semantic Kernel**. Semantic Kernel est une bibliothèque de Microsoft qui prend en charge les langages C#, Python et Java.

## Première application avec openai

Voyons comment créer notre première application, quelles bibliothèques nous devons utiliser, quelle quantité est nécessaire, et ainsi de suite.

### Installer openai

Il existe de nombreuses bibliothèques pour interagir avec OpenAI ou Azure OpenAI. Plusieurs langages de programmation sont également disponibles, comme C#, Python, JavaScript, Java et bien d’autres. Nous avons choisi d’utiliser la bibliothèque Python `openai` ; nous allons donc utiliser `pip` pour l’installer.

```bash
pip install openai
```

### Créer une ressource

Vous devez effectuer les étapes suivantes :

- Créez un compte sur Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obtenez l’accès à Azure OpenAI. Accédez à [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) et demandez l’accès.

  > [!NOTE]
  > Au moment de la rédaction de ce document, vous devez demander l’accès à Azure OpenAI.

- Installez Python <https://www.python.org/>
- Créez une ressource Azure OpenAI Service. Consultez ce guide pour savoir comment [créer une ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Trouver la clé API et le point de terminaison

À ce stade, vous devez indiquer à votre bibliothèque `openai` quelle clé API utiliser. Pour trouver votre clé API, accédez à la section « Keys and Endpoint » de votre ressource Azure OpenAI et copiez la valeur « Key 1 ».

![Volet de ressource Keys and Endpoint dans le portail Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Maintenant que vous avez copié ces informations, indiquons aux bibliothèques de les utiliser.

> [!NOTE]
> Il est préférable de séparer votre clé API de votre code. Pour ce faire, vous pouvez utiliser des variables d’environnement.
>
> - Définissez la variable d’environnement `OPENAI_API_KEY` sur votre clé API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurer Azure

Si vous utilisez Azure OpenAI (qui fait maintenant partie de Microsoft Foundry), voici comment configurer les paramètres. Nous utilisons le client standard `OpenAI` configuré avec le point de terminaison `/openai/v1/` d’Azure OpenAI, qui fonctionne avec l’API Responses et ne nécessite aucun `api_version` :

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Nous définissons ci-dessus les éléments suivants :

- `api_key`, il s’agit de votre clé API, disponible dans le portail Azure ou le portail Microsoft Foundry.
- `base_url`, il s’agit du point de terminaison de votre ressource Foundry auquel est ajouté `/openai/v1/`. Le point de terminaison v1 stable fonctionne avec OpenAI et Azure OpenAI sans gestion de `api_version`.

> [!NOTE] > `os.environ` lit les variables d’environnement. Vous pouvez l’utiliser pour lire des variables d’environnement comme `AZURE_OPENAI_API_KEY` et `AZURE_OPENAI_ENDPOINT`. Définissez ces variables d’environnement dans votre terminal ou à l’aide d’une bibliothèque comme `dotenv`.

## Générer du texte

Pour générer du texte, utilisez l’API Responses via la méthode `responses.create`. Voici un exemple :

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Dans le code ci-dessus, nous créons une réponse et transmettons le modèle que nous voulons utiliser ainsi que le prompt. Nous affichons ensuite le texte généré avec `response.output_text`.

### Conversations à plusieurs tours

L’API Responses convient aussi bien à la génération de texte en un seul tour qu’aux chatbots à plusieurs tours : vous fournissez une liste de messages dans `input` pour construire une conversation :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Nous reviendrons plus en détail sur cette fonctionnalité dans un prochain chapitre.

## Exercice - votre première application de génération de texte

Maintenant que nous avons appris à installer et à configurer openai, il est temps de créer votre première application de génération de texte. Pour créer votre application, suivez ces étapes :

1. Créez un environnement virtuel et installez openai :

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Si vous utilisez Windows, saisissez `venv\Scripts\activate` au lieu de `source venv/bin/activate`.

   > [!NOTE]
   > Trouvez votre clé Azure OpenAI en accédant à [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), puis recherchez `Open AI` et sélectionnez `Open AI resource`, puis sélectionnez `Keys and Endpoint` et copiez la valeur `Key 1`.

1. Créez un fichier _app.py_ et ajoutez-y le code suivant :

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Si vous utilisez OpenAI standard (et non Azure), utilisez `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (sans `base_url`) et transmettez un nom de modèle comme `gpt-5-mini` au lieu d’un nom de déploiement.

   Vous devriez obtenir un résultat similaire à celui-ci :

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Différents types de prompts pour différentes tâches

Vous avez maintenant vu comment générer du texte à l’aide d’un prompt. Vous avez même un programme opérationnel que vous pouvez modifier pour générer différents types de texte.

Les prompts peuvent servir à toutes sortes de tâches. Par exemple :

- **Générer un type de texte**. Par exemple, vous pouvez générer un poème, des questions pour un quiz, etc.
- **Rechercher des informations**. Vous pouvez utiliser des prompts pour rechercher des informations, comme dans l’exemple suivant : « Que signifie CORS dans le développement web ? ».
- **Générer du code**. Vous pouvez utiliser des prompts pour générer du code, par exemple pour créer une expression régulière servant à valider des adresses e-mail, ou pourquoi pas générer un programme entier, comme une application web ?

## Un cas d’utilisation plus pratique : un générateur de recettes

Imaginez que vous avez des ingrédients chez vous et que vous voulez cuisiner quelque chose. Pour cela, vous avez besoin d’une recette. Vous pouvez trouver des recettes à l’aide d’un moteur de recherche ou demander à un LLM de le faire.

Vous pourriez rédiger un prompt comme celui-ci :

> « Propose-moi 5 recettes pour un plat préparé avec les ingrédients suivants : poulet, pommes de terre et carottes. Pour chaque recette, indique tous les ingrédients utilisés. »

Avec le prompt ci-dessus, vous pourriez obtenir une réponse similaire à celle-ci :

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

Ce résultat est excellent : je sais quoi cuisiner. À ce stade, voici quelques améliorations utiles :

- Exclure les ingrédients que je n’aime pas ou auxquels je suis allergique.
- Produire une liste de courses au cas où je n’aurais pas tous les ingrédients chez moi.

Pour répondre aux besoins ci-dessus, ajoutons un prompt supplémentaire :

> « Veuillez supprimer les recettes contenant de l’ail, car j’y suis allergique, et le remplacer par autre chose. Veuillez également produire une liste de courses pour les recettes, en tenant compte du fait que j’ai déjà du poulet, des pommes de terre et des carottes chez moi. »

Vous obtenez maintenant un nouveau résultat, à savoir :

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Vous avez ainsi vos cinq recettes, sans aucune mention d’ail, ainsi qu’une liste de courses qui tient compte de ce que vous avez déjà chez vous.

## Exercice - créer un générateur de recettes

Maintenant que nous avons parcouru un scénario, écrivons du code pour reproduire celui-ci. Pour ce faire, suivez ces étapes :

1. Utilisez le fichier _app.py_ existant comme point de départ
1. Repérez la variable `prompt` et remplacez son code par ce qui suit :

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Si vous exécutez le code maintenant, vous devriez obtenir un résultat similaire à celui-ci :

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > REMARQUE : votre LLM est non déterministe ; vous pourriez donc obtenir des résultats différents à chaque exécution du programme.

   Très bien, voyons comment améliorer les choses. Nous voulons rendre le code flexible afin de pouvoir modifier les ingrédients et le nombre de recettes.

1. Modifions le code de la manière suivante :

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Voici à quoi pourrait ressembler un essai de ce code :

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Améliorer l’application en ajoutant un filtre et une liste de courses

Nous avons maintenant une application fonctionnelle capable de produire des recettes. Elle est flexible, car elle repose sur les entrées de l’utilisateur, tant pour le nombre de recettes que pour les ingrédients utilisés.

Pour l’améliorer davantage, nous voulons ajouter les éléments suivants :

- **Exclure des ingrédients**. Nous voulons pouvoir exclure les ingrédients que nous n’aimons pas ou auxquels nous sommes allergiques. Pour ce faire, nous pouvons modifier notre prompt existant et y ajouter une condition de filtrage à la fin, comme ceci :

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ci-dessus, nous ajoutons `{filter}` à la fin du prompt et récupérons également la valeur du filtre auprès de l’utilisateur.

  Voici à quoi peut ressembler une saisie lors de l’exécution du programme :

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Comme vous pouvez le constater, toutes les recettes contenant du lait ont été exclues. Cependant, si vous êtes intolérant au lactose, vous voudrez peut-être également exclure les recettes contenant du fromage ; il faut donc être précis.

- **Produire une liste de courses**. Nous voulons produire une liste de courses qui tient compte de ce que nous avons déjà chez nous.

  Pour cette fonctionnalité, nous pourrions essayer de tout résoudre dans un seul prompt ou diviser le tout en deux prompts. Essayons la deuxième approche. Nous proposons ici d’ajouter un prompt supplémentaire, mais pour que cela fonctionne, nous devons ajouter le résultat du premier prompt en tant que contexte au deuxième prompt.

  Repérez dans le code la partie qui affiche le résultat du premier prompt et ajoutez le code suivant en dessous :

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Notez les points suivants :

  1. Nous construisons un nouveau prompt en ajoutant le résultat du premier prompt au nouveau prompt :

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Nous faisons une nouvelle requête, en tenant également compte du nombre de jetons demandé dans le premier prompt ; cette fois, nous définissons donc `max_output_tokens` sur 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     En exécutant ce code, nous obtenons le résultat suivant :

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Améliorer votre configuration

Jusqu'à présent, nous avons du code qui fonctionne, mais quelques ajustements permettraient d'améliorer encore les choses. Voici quelques améliorations à apporter :

- **Séparer les secrets du code**, comme la clé API. Les secrets n'ont pas leur place dans le code et doivent être stockés dans un endroit sécurisé. Pour séparer les secrets du code, nous pouvons utiliser des variables d'environnement et des bibliothèques comme `python-dotenv` pour les charger à partir d'un fichier. Voici à quoi cela ressemblerait dans le code :

  1. Créez un fichier `.env` avec le contenu suivant :

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Remarque : pour Azure OpenAI dans Microsoft Foundry, vous devez définir les variables d'environnement suivantes à la place :

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Dans le code, vous chargeriez les variables d'environnement comme ceci :

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Quelques mots sur la longueur des jetons**. Nous devrions réfléchir au nombre de jetons nécessaires pour générer le texte souhaité. Les jetons coûtent de l'argent ; dans la mesure du possible, nous devrions donc essayer de réduire leur nombre. Par exemple, pouvons-nous formuler l'invite de manière à utiliser moins de jetons ?

  Pour modifier le nombre de jetons utilisés, vous pouvez utiliser le paramètre `max_output_tokens`. Par exemple, si vous souhaitez utiliser 100 jetons, vous feriez ceci :

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Expérimenter avec la température**. Nous n'avons pas encore parlé de la température, mais c'est un élément important qui influe sur le fonctionnement de notre programme. Plus la valeur de température est élevée, plus la sortie sera aléatoire. À l'inverse, plus la valeur de température est basse, plus la sortie sera prévisible. Déterminez si vous souhaitez ou non de la variation dans votre sortie.

  Pour modifier la température, vous pouvez utiliser le paramètre `temperature`. Par exemple, si vous souhaitez utiliser une température de 0,5, vous feriez ceci :

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Remarque : plus la valeur se rapproche de 1.0, plus la sortie varie.

- **Les modèles de raisonnement n'utilisent pas `temperature`**. Il s'agit d'un changement important en 2026. Les modèles actuels non obsolètes sur Microsoft Foundry sont des **modèles de raisonnement** (la famille GPT-5, les modèles de la série o) et **ne prennent pas en charge `temperature` ni `top_p`** (ni `max_tokens` ; utilisez `max_output_tokens`). Si vous envoyez `temperature` à `gpt-5-mini`, vous obtiendrez une erreur « paramètre non pris en charge ». Pour essayer l'exemple de température ci-dessus, utilisez un modèle qui prend encore en charge les contrôles d'échantillonnage, par exemple un modèle **Llama** ouvert tel que `Llama-3.3-70B-Instruct` du [catalogue de modèles Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), appelé via le point de terminaison Foundry Models / Azure AI Inference (comme pour les exemples `githubmodels-*`). Pour les modèles de raisonnement comme GPT-5, vous orienterez différemment la sortie :
  - **Ingénierie des invites** - des instructions claires, des exemples et une sortie structurée (voir la leçon [04 - Ingénierie des invites](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) remplacent les paramètres d'échantillonnage.
  - **Contrôles du raisonnement** - des paramètres comme l'effort de raisonnement et le niveau de détail permettent de trouver un compromis entre la profondeur du raisonnement, la latence et le coût.

  En résumé : `temperature`/`top_p` restent valides sur de nombreux modèles (Llama, Mistral, Phi et la famille GPT-4.x, bien que GPT-4.x soit en cours de dépréciation), mais la tendance est à l'ingénierie des invites et aux contrôles du raisonnement pour les modèles de raisonnement comme GPT-5.

## Devoir

Pour ce devoir, vous pouvez choisir ce que vous voulez créer.

Voici quelques suggestions :

- Améliorez encore l'application de génération de recettes. Essayez différentes valeurs de température et différentes invites pour voir ce que vous pouvez obtenir.
- Créez un « compagnon d'étude ». Cette application devrait pouvoir répondre à des questions sur un sujet, par exemple Python. Vous pourriez lui demander « Qu'est-ce qu'un sujet donné en Python ? », ou lui demander de montrer du code sur un sujet donné, etc.
- Un robot d'histoire : donnez vie à l'histoire en demandant au robot d'incarner un personnage historique et posez-lui des questions sur sa vie et son époque.

## Solution

### Compagnon d'étude

Voici une invite de départ. Voyez comment vous pouvez l'utiliser et l'adapter à vos préférences.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Robot d'histoire

Voici quelques invites que vous pourriez utiliser :

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Vérification des connaissances

Que fait le concept de température ?

1. Il contrôle le degré d'aléatoire de la sortie.
1. Il contrôle la taille de la réponse.
1. Il contrôle le nombre de jetons utilisés.

## 🚀 Défi

Lorsque vous travaillez sur le devoir, essayez de faire varier la température en la réglant sur 0, 0,5 et 1. N'oubliez pas que 0 correspond à la variation minimale et 1 à la variation maximale. Quelle valeur convient le mieux à votre application ?

## Excellent travail ! Poursuivez votre apprentissage

Après avoir terminé cette leçon, consultez notre [collection d'apprentissage sur l'IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à approfondir vos connaissances sur l'IA générative !

Passez à la leçon 7, où nous verrons comment [créer des applications de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst) !

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->