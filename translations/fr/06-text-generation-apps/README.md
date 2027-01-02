# Créer des applications de génération de texte

[![Créer des applications de génération de texte](../../../translated_images/fr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon)_

Jusqu’à présent, dans ce cursus, vous avez découvert des concepts fondamentaux comme les prompts, ainsi qu’une discipline à part entière appelée « ingénierie des prompts ». De nombreux outils avec lesquels vous pouvez interagir, comme ChatGPT, Office 365, Microsoft Power Platform et bien d’autres, vous permettent d’utiliser des prompts pour accomplir certaines tâches.

Pour ajouter une telle expérience à une application, vous devez comprendre des concepts comme les prompts et les complétions, et choisir une bibliothèque avec laquelle travailler. C’est précisément ce que vous allez apprendre dans ce chapitre.

## Introduction

Dans ce chapitre, vous allez :

- Découvrir la bibliothèque openai et ses concepts fondamentaux.
- Créer une application de génération de texte à l’aide d’openai.
- Comprendre comment utiliser des concepts comme le prompt, la température et les jetons pour créer une application de génération de texte.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Expliquer ce qu’est une application de génération de texte.
- Créer une application de génération de texte à l’aide d’openai.
- Configurer votre application pour utiliser plus ou moins de jetons et modifier également la température afin de varier les résultats.

## Qu’est-ce qu’une application de génération de texte ?

En général, lorsqu’on crée une application, elle dispose d’une interface d’un certain type, comme celle-ci :

- Basées sur des commandes. Les applications de console sont des applications typiques dans lesquelles vous saisissez une commande et l’application exécute une tâche. Par exemple, `git` est une application basée sur des commandes.
- Interface utilisateur (IU). Certaines applications disposent d’interfaces utilisateur graphiques (IUG) dans lesquelles vous cliquez sur des boutons, saisissez du texte, sélectionnez des options, et bien plus encore.

### Les applications de console et à IU sont limitées

Comparez cela à une application basée sur des commandes, dans laquelle vous saisissez une commande :

- **C’est limité**. Vous ne pouvez pas saisir n’importe quelle commande, seulement celles prises en charge par l’application.
- **Spécifique à une langue**. Certaines applications prennent en charge de nombreuses langues, mais par défaut, l’application est conçue pour une langue spécifique, même si vous pouvez ajouter la prise en charge d’autres langues.

### Avantages des applications de génération de texte

En quoi une application de génération de texte est-elle différente ?

Dans une application de génération de texte, vous disposez d’une plus grande souplesse : vous n’êtes limité ni à un ensemble de commandes ni à une langue de saisie spécifique. Vous pouvez plutôt interagir avec l’application en langage naturel. Autre avantage : vous interagissez déjà avec une source de données entraînée sur un vaste corpus d’informations, tandis qu’une application traditionnelle peut être limitée aux informations contenues dans une base de données.

### Que peut-on créer avec une application de génération de texte ?

Vous pouvez créer de nombreuses choses. Par exemple :

- **Un chatbot**. Un chatbot qui répond à des questions sur des sujets comme votre entreprise et ses produits pourrait convenir.
- **Assistant**. Les LLM sont particulièrement efficaces pour des tâches comme résumer du texte, en extraire des informations, produire des textes comme des CV, et bien plus encore.
- **Assistant de programmation**. Selon le modèle de langage que vous utilisez, vous pouvez créer un assistant de programmation qui vous aide à écrire du code. Par exemple, vous pouvez utiliser un produit comme GitHub Copilot ainsi que ChatGPT pour vous aider à écrire du code.

## Comment commencer ?

Vous devez trouver un moyen d’intégrer un LLM, ce qui implique généralement les deux approches suivantes :

- Utiliser une API. Vous créez alors des requêtes web contenant votre prompt et recevez le texte généré en retour.
- Utiliser une bibliothèque. Les bibliothèques encapsulent les appels d’API et les rendent plus faciles à utiliser.

Pour Microsoft Foundry, suivez les étapes de [configuration du fournisseur et de son cycle de vie](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
avant le déploiement. L’exemple de recette Python [autonome](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
prend en charge une clé de ressource autorisée ou [l’authentification sans clé avec Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Ce changement de méthode d’authentification ne s’applique qu’à ce script ; les notebooks et les exemples
TypeScript conservent la configuration documentée basée sur une clé.

## Bibliothèques/SDK

Il existe quelques bibliothèques bien connues pour travailler avec les LLM, comme :

- **openai**, cette bibliothèque facilite la connexion à votre modèle et l’envoi de prompts.

Il existe également des bibliothèques de plus haut niveau, comme :

- **Langchain**. Langchain est bien connu et prend en charge Python.
- **Semantic Kernel**. Semantic Kernel est une bibliothèque de Microsoft prenant en charge les langages C#, Python et Java.

## Première application avec openai

Voyons comment créer notre première application, quelles bibliothèques sont nécessaires, ce qu’il faut prévoir, et ainsi de suite.

### Installer openai

Il existe de nombreuses bibliothèques permettant d’interagir avec OpenAI ou Azure OpenAI. Il est également possible d’utiliser de nombreux langages de programmation, comme C#, Python, JavaScript, Java, et bien d’autres. Nous avons choisi d’utiliser la bibliothèque `openai` Python ; nous allons donc utiliser `pip` pour l’installer.

```bash
pip install openai
```

### Créer une ressource

Vous devez effectuer les étapes suivantes :

- Créer un compte Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obtenir l’accès à Azure OpenAI. Accédez à [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) et demandez l’accès.

  > [!NOTE]
  > Au moment de la rédaction de ce document, vous devez demander l’accès à Azure OpenAI.

- Installer Python <https://www.python.org/>
- Avoir créé une ressource Azure OpenAI Service. Consultez ce guide pour savoir comment [créer une ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Trouver la clé API et le point de terminaison

À ce stade, vous devez indiquer à votre bibliothèque `openai` quelle clé API utiliser. Pour trouver votre clé API, accédez à la section « Clés et point de terminaison » de votre ressource Azure OpenAI et copiez la valeur « Clé 1 ».

![Volet de ressource Clés et point de terminaison dans le portail Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Maintenant que vous avez copié ces informations, indiquons aux bibliothèques de les utiliser.

> [!NOTE]
> Il est préférable de séparer votre clé API de votre code. Pour cela, vous pouvez utiliser des variables d’environnement.
>
> - Définissez la variable d’environnement `OPENAI_API_KEY` sur votre clé API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurer Azure

Si vous utilisez Azure OpenAI (désormais intégré à Microsoft Foundry), voici comment configurer votre application. Nous utilisons le client standard `OpenAI` pointant vers le point de terminaison Azure OpenAI `/openai/v1/` , qui fonctionne avec l’API Responses et ne nécessite aucune `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Dans le code ci-dessus, nous définissons les éléments suivants :

- `api_key`, votre clé API trouvée dans le portail Azure ou le portail Microsoft Foundry.
- `base_url`, le point de terminaison de votre ressource Foundry, avec `/openai/v1/` ajouté à la fin. Le point de terminaison v1 stable fonctionne avec OpenAI et Azure OpenAI sans `api_version` gestion.

> [!NOTE] > `os.environ` lit les variables d’environnement. Vous pouvez l’utiliser pour lire des variables d’environnement comme `AZURE_OPENAI_API_KEY` et `AZURE_OPENAI_ENDPOINT`. Définissez ces variables d’environnement dans votre terminal ou à l’aide d’une bibliothèque comme `dotenv`.

## Générer du texte

Pour générer du texte, utilisez l’API Responses via la méthode `responses.create` . Voici un exemple :

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Dans le code ci-dessus, nous créons une réponse et transmettons le modèle à utiliser ainsi que le prompt. Nous affichons ensuite le texte généré avec `response.output_text`.

### Conversations à plusieurs tours

L’API Responses convient aussi bien à la génération de texte à un seul tour qu’aux chatbots à plusieurs tours : vous fournissez une liste de messages dans `input` pour construire une conversation :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Nous reviendrons plus en détail sur cette fonctionnalité dans un prochain chapitre.

## Exercice – votre première application de génération de texte

Maintenant que nous avons appris à configurer openai, il est temps de créer votre première application de génération de texte. Pour créer votre application, suivez ces étapes :

1. Créez un environnement virtuel et installez openai :

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Si vous utilisez Windows, saisissez `venv\Scripts\activate` à la place de `source venv/bin/activate`.

   > [!NOTE]
   > Trouvez votre clé Azure OpenAI en accédant à [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) et recherchez `Open AI` puis sélectionnez `Open AI resource` puis sélectionnez `Keys and Endpoint` et copiez la valeur `Key 1` .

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
   > Si vous utilisez OpenAI directement (et non Azure), utilisez `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (pas `base_url`) et transmettez un nom de modèle comme `gpt-6-luna` à la place d’un nom de déploiement. Consultez la [revue du cycle de vie spécifique au fournisseur](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure et OpenAI directement ont des calendriers différents.

   Vous devriez obtenir un résultat semblable à celui-ci :

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Différents types de prompts pour différents usages

Vous avez maintenant vu comment générer du texte à l’aide d’un prompt. Vous disposez même d’un programme opérationnel que vous pouvez modifier pour générer différents types de texte.

Les prompts peuvent servir à toutes sortes de tâches. Par exemple :

- **Générer un type de texte**. Vous pouvez, par exemple, générer un poème, des questions pour un quiz, etc.
- **Rechercher des informations**. Vous pouvez utiliser des prompts pour rechercher des informations, comme dans l’exemple suivant : « Que signifie CORS dans le développement web ? »
- **Générer du code**. Vous pouvez utiliser des prompts pour générer du code, par exemple pour créer une expression régulière permettant de valider des adresses e-mail, ou même générer un programme entier, comme une application web.

## Un cas d’utilisation plus pratique : un générateur de recettes

Imaginez que vous avez des ingrédients chez vous et que vous voulez cuisiner quelque chose. Pour cela, il vous faut une recette. Vous pouvez chercher des recettes à l’aide d’un moteur de recherche, ou demander à un LLM de le faire.

Vous pourriez écrire un prompt comme celui-ci :

> « Donne-moi 5 recettes de plats préparés avec les ingrédients suivants : poulet, pommes de terre et carottes. Pour chaque recette, indique tous les ingrédients utilisés. »

Avec le prompt ci-dessus, vous pourriez obtenir une réponse semblable à celle-ci :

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

C’est un excellent résultat : je sais quoi cuisiner. À ce stade, voici quelques améliorations utiles :

- Écarter les ingrédients que je n’aime pas ou auxquels je suis allergique.
- Créer une liste de courses si je n’ai pas tous les ingrédients à la maison.

Pour répondre à ces besoins, ajoutons un prompt supplémentaire :

> « Veuillez supprimer les recettes contenant de l’ail, car j’y suis allergique, et le remplacer par autre chose. Veuillez également créer une liste de courses pour les recettes, en tenant compte du fait que j’ai déjà du poulet, des pommes de terre et des carottes à la maison. »

Vous obtenez alors un nouveau résultat, à savoir :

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

Vous avez vos cinq recettes, sans ail, ainsi qu’une liste de courses tenant compte de ce que vous avez déjà chez vous.

## Exercice – créer un générateur de recettes

Maintenant que nous avons parcouru un scénario, écrivons du code correspondant à celui-ci. Pour ce faire, suivez ces étapes :

1. Utilisez le fichier _app.py_ existant comme point de départ
1. Repérez la variable `prompt` et remplacez son code par ce qui suit :

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Si vous exécutez maintenant le code, vous devriez obtenir un résultat semblable à celui-ci :

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > REMARQUE : votre LLM est non déterministe, vous pourriez donc obtenir des résultats différents à chaque exécution du programme.

   Très bien, voyons comment améliorer les choses. Nous voulons rendre le code flexible, afin de pouvoir modifier les ingrédients et le nombre de recettes.

1. Modifions le code comme suit :

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Lors d’un essai, le code pourrait produire un résultat comme celui-ci :

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Améliorer l’application en ajoutant un filtre et une liste de courses

Nous disposons maintenant d’une application fonctionnelle capable de produire des recettes et flexible, puisqu’elle prend en compte les saisies de l’utilisateur concernant à la fois le nombre de recettes et les ingrédients utilisés.

Pour l’améliorer davantage, nous voulons ajouter les éléments suivants :

- **Filtrer les ingrédients**. Nous voulons pouvoir écarter les ingrédients que nous n’aimons pas ou auxquels nous sommes allergiques. Pour cela, nous pouvons modifier notre prompt existant et ajouter une condition de filtrage à la fin, comme ceci :

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ci-dessus, nous ajoutons `{filter}` à la fin du prompt et nous récupérons également la valeur du filtre auprès de l’utilisateur.

  Une saisie lors de l’exécution du programme peut maintenant ressembler à ceci :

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

  Comme vous pouvez le constater, toutes les recettes contenant du lait ont été écartées. Cependant, si vous êtes intolérant au lactose, vous voudrez peut-être également écarter les recettes contenant du fromage. Il faut donc préciser les choses.

- **Créer une liste de courses**. Nous voulons créer une liste de courses en tenant compte de ce que nous avons déjà à la maison.

  Pour cette fonctionnalité, nous pourrions essayer de tout résoudre avec un seul prompt ou diviser le travail en deux prompts. Essayons la deuxième approche. Nous proposons ici d’ajouter un prompt supplémentaire, mais pour que cela fonctionne, nous devons fournir le résultat du premier prompt comme contexte au second.

  Repérez la partie du code qui affiche le résultat du premier prompt et ajoutez le code suivant en dessous :

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Notez ce qui suit :

  1. Nous construisons un nouveau prompt en ajoutant le résultat du premier prompt au nouveau prompt :

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Nous formulons une nouvelle requête, tout en tenant compte du nombre de jetons demandé dans le premier prompt. Cette fois, nous indiquons que `max_output_tokens` est de 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     En testant ce code, nous obtenons maintenant le résultat suivant :

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Améliorez votre configuration

Jusqu’ici, nous avons du code qui fonctionne, mais nous pouvons apporter quelques ajustements pour l’améliorer encore. Voici quelques pistes :

- **Séparer les secrets du code**, comme la clé API. Les secrets n’ont pas leur place dans le code et doivent être stockés dans un emplacement sécurisé. Pour séparer les secrets du code, nous pouvons utiliser des variables d’environnement et des bibliothèques comme `python-dotenv` pour les charger depuis un fichier. Voici à quoi cela pourrait ressembler dans le code :

  1. Créez un fichier `.env` avec le contenu suivant :

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Remarque : pour Azure OpenAI dans Microsoft Foundry, vous devez définir les variables d’environnement suivantes à la place :

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Dans le code, vous pouvez charger les variables d’environnement comme ceci :

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Quelques mots sur la longueur des jetons**. Nous devons réfléchir au nombre de jetons nécessaires pour générer le texte souhaité. Les jetons coûtent de l’argent ; nous devons donc essayer, dans la mesure du possible, de limiter leur nombre. Par exemple, pouvons-nous formuler le prompt de façon à utiliser moins de jetons ?

  Pour modifier le nombre de jetons utilisés, vous pouvez utiliser le paramètre `max_output_tokens` . Par exemple, pour utiliser 100 jetons, procédez ainsi :

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Expérimenter avec la température**. Nous n’avons pas encore parlé de la température, mais c’est un paramètre important qui influe sur le fonctionnement de notre programme. Plus la valeur de température est élevée, plus le résultat est aléatoire. À l’inverse, plus elle est basse, plus le résultat est prévisible. Demandez-vous si vous souhaitez que vos résultats varient ou non.

  Pour modifier la température, vous pouvez utiliser le paramètre `temperature` . Par exemple, pour définir une température de 0,5, procédez ainsi :

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Remarque : plus la valeur se rapproche de 1,0, plus le résultat varie.

- **L’échantillonnage dépend du modèle et des paramètres de raisonnement**. Ces exemples utilisent `gpt-6-luna` avec le raisonnement désactivé. Les notebooks sur la température et l’exemple JavaScript utilisent Chat Completions ; ils définissent donc `githubmodels-*` et `reasoning_effort="none"` à la place. Conservez ce réglage lorsque vous comparez les températures. Les anciens `max_completion_tokens` exemples ne prenaient pas en charge ces paramètres d’échantillonnage, et l’ancien modèle Llama hébergé sera retiré avant la date limite de notre analyse. Pour un modèle dont le raisonnement est activé, utilisez : `gpt-5-mini` L’ingénierie des prompts
  - **- des instructions claires, des exemples et une sortie structurée** - des instructions claires, des exemples et une sortie structurée (consultez la leçon [04 - Ingénierie des prompts](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) remplacent les réglages d’échantillonnage.
  - **Paramètres de raisonnement** - des paramètres comme l’effort de raisonnement/et le niveau de détail établissent un compromis entre la profondeur du raisonnement, la latence et le coût.

  Consultez les [recommandations sur les paramètres de GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) et la [prise en charge du raisonnement dans Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) avant de changer de modèle. Un modèle capable de raisonner n’accepte pas automatiquement les paramètres d’échantillonnage. Une limite basse de jetons inclut également les jetons de raisonnement ; ces exercices courts désactivent donc le raisonnement afin de laisser de la place à une sortie visible.

## Exercice

Pour cet exercice, vous pouvez choisir ce que vous souhaitez créer.

Voici quelques suggestions :

- Améliorez encore l’application de génération de recettes. Essayez différentes valeurs de température et différents prompts pour voir ce que vous pouvez obtenir.
- Créez un « compagnon d’étude ». Cette application doit pouvoir répondre à des questions sur un sujet, par exemple Python. Vous pouvez utiliser des prompts comme « Qu’est-ce qu’un sujet donné en Python ? » ou demander à l’application d’afficher du code sur un sujet donné, etc.
- Bot historique : faites revivre l’histoire en demandant au bot d’incarner un personnage historique et en lui posant des questions sur sa vie et son époque.

## Solution

### Compagnon d’étude

Voici un prompt de départ. Voyez comment vous pouvez l’utiliser et le modifier à votre goût.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot historique

Voici quelques prompts que vous pourriez utiliser :

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Vérification des connaissances

À quoi sert le concept de température ?

1. Il contrôle le degré d’aléatoire du résultat.
1. Il contrôle la longueur de la réponse.
1. Il contrôle le nombre de jetons utilisés.

## 🚀 Défi

Pour réaliser l’exercice, essayez de faire varier la température en la réglant sur 0, 0,5 et 1. N’oubliez pas que 0 correspond au résultat le moins variable et 1 au plus variable. Quelle valeur convient le mieux à votre application ?

## Excellent travail! Poursuivez votre apprentissage

Après avoir terminé cette leçon, découvrez notre [collection de formations sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à approfondir vos connaissances en IA générative!

Passez à la leçon 7, où nous verrons comment [créer des applications de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->