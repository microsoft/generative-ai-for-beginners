# How to Build Apps Wey Dey Generate Text

[![How to Build Apps Wey Dey Generate Text](../../../translated_images/pcm/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Click the image wey dey top to watch video of this lesson)_

As you don see for this course so far, some important ideas dey like prompts, and even one whole field wey dem dey call "prompt engineering". Plenty tools wey you fit use, like ChatGPT, Office 365, Microsoft Power Platform and others, support prompts wey you fit use to do different things.

If you wan add this kind experience to an app, you need to understand ideas like prompts and completions, and choose one library to work with. Na exactly wetin you go learn for this chapter.

## Introduction

For this chapter, you go:

- Learn about openai library and the main ideas wey dey inside am.
- Build app wey dey generate text with openai.
- Understand how to use ideas like prompt, temperature, and tokens to build app wey dey generate text.

## Learning goals

When you finish this lesson, you go fit:

- Explain wetin text generation app be.
- Build app wey dey generate text with openai.
- Set your app to use more or fewer tokens, and change the temperature too, so the output fit vary.

## Wetin be text generation app?

Normally, when you build app, e get some kind interface like this one:

- Command-based. Console apps na common apps wey you dey type command for, and e go do one task. For example, `git` na command-based app.
- User interface (UI). Some apps get graphical user interfaces (GUIs) wey you fit click buttons, type text, choose options and do other things.

### Console and UI apps get limit

Compare am with command-based app wey you dey type command for:

- **E get limit**. You no fit just type any command; na only the commands wey the app support you fit use.
- **Language-specific**. Some apps support plenty languages, but by default dem build the app for one particular language, even if you fit add support for more languages.

### Wetin text generation apps fit do

So, wetin make text generation app different?

For text generation app, you get more freedom; no be only set of commands or one particular input language you fit use. Instead, you fit use natural language to interact with the app. Another benefit be say, you don already dey interact with data source wey dem train with plenty information, while traditional app fit get limit to wetin dey inside database.

### Wetin I fit build with text generation app?

Plenty things dey wey you fit build. For example:

- **Chatbot**. Chatbot wey dey answer questions about topics, like your company and the products wey e get, fit work well.
- **Helper**. LLMs dey very good for things like summarizing text, finding useful information inside text, creating text like CVs and more.
- **Code assistant**. E depend on the language model wey you use; you fit build code assistant wey go help you write code. For example, you fit use product like GitHub Copilot and ChatGPT to help you write code.

## How I fit start?

Well, you need find way to connect with LLM, and normally you fit do am in two ways:

- Use API. Here, you go create web requests wey get your prompt inside, then receive the generated text back.
- Use library. Libraries dey package the API calls and make dem easier to use.

For Microsoft Foundry, follow the [provider and lifecycle setup](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
before you deploy. The [standalone Python recipe sample](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
fit use either resource key wey dem allow, or [keyless Microsoft Entra ID authentication](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
That authentication change apply to this script only; the notebooks and
TypeScript examples still use the documented key-based setup.

## Libraries/SDKs

Some popular libraries dey wey you fit use to work with LLMs, like:

- **openai**, This library make am easy to connect to your model and send prompts give am.

Then some libraries dey work for higher level, like:

- **Langchain**. Langchain well known, and e support Python.
- **Semantic Kernel**. Semantic Kernel na library from Microsoft wey support languages like C#, Python, and Java.

## First app with openai

Make we see how to build our first app, which libraries we need, how much e go need, and so on.

### Install openai

Plenty libraries dey wey you fit use to interact with OpenAI or Azure OpenAI. You fit also use plenty programming languages like C#, Python, JavaScript, Java and others. We don choose to use the `openai` Python library, so we go use `pip` to install am.

```bash
pip install openai
```

### Create resource

You need do these steps:

- Create account for Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Get access to Azure OpenAI. Go to [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) and request access.

  > [!NOTE]
  > As e be when dem write this, you need apply to get access to Azure OpenAI.

- Install Python <https://www.python.org/>
- Create Azure OpenAI Service resource. See this guide to learn how to [create resource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Find API key and endpoint

For this stage, you need tell your `openai` library which API key to use. To find your API key, go to "Keys and Endpoint" section of your Azure OpenAI resource and copy the "Key 1" value.

![Keys and Endpoint resource blade for Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Now wey you don copy this information, make we tell the libraries to use am.

> [!NOTE]
> E good to keep your API key separate from your code. You fit do this by using environment variables.
>
> - Set the environment variable `OPENAI_API_KEY` to your API key.
>   `export OPENAI_API_KEY='sk-...'`

### Set up Azure configuration

If you dey use Azure OpenAI (wey don become part of Microsoft Foundry), na so you go set up the configuration. We dey use the standard `OpenAI` client wey point to the Azure OpenAI `/openai/v1/` endpoint, wey dey work with the Responses API and no need `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

For the code above, we dey set these things:

- `api_key`, na your API key wey dey Azure Portal or Microsoft Foundry portal.
- `base_url`, na your Foundry resource endpoint, with `/openai/v1/` join am. The stable v1 endpoint dey work with OpenAI and Azure OpenAI, and e no need `api_version` management.

> [!NOTE] > `os.environ` dey read environment variables. You fit use am to read environment variables like `AZURE_OPENAI_API_KEY` and `AZURE_OPENAI_ENDPOINT`. Set these environment variables for your terminal or use library like `dotenv`.

## Generate text

To generate text, use Responses API through the `responses.create` method. Here get example:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

For the code above, we create response and pass the model we wan use plus the prompt. Then we print the generated text with `response.output_text`.

### Multi-turn conversations

Responses API dey work well for both single-turn text generation and multi-turn chatbots - you go provide list of messages inside `input` to build conversation:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

You go learn more about this feature for one coming chapter.

## Exercise - your first text generation app

Now we don learn how to set up and configure openai, na time to build your first text generation app. Follow these steps to build your app:

1. Create virtual environment and install openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > If you dey use Windows, type `venv\Scripts\activate` instead of `source venv/bin/activate`.

   > [!NOTE]
   > Find your Azure OpenAI key by going to [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) and search for `Open AI` then choose the `Open AI resource` then choose `Keys and Endpoint` and copy the `Key 1` value.

1. Create _app.py_ file and put this code inside am:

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
   > If you dey use plain OpenAI (no be Azure), use `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (no `base_url`) and pass model name like `gpt-6-luna` instead of deployment name. Check the [provider-specific lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure and direct OpenAI get different schedules.

   You suppose see output like this one:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Different kinds of prompts for different things

Now you don see how to generate text with a prompt. You even get program wey dey run, and you fit change am to generate different kinds of text.

You fit use prompts for all kinds of tasks. For example:

- **Generate one kind of text**. For example, you fit generate poem, questions for quiz, and so on.
- **Find information**. You fit use prompts to find information, like this example: 'Wetin CORS mean for web development?'.
- **Generate code**. You fit use prompts to generate code. For example, you fit develop regular expression wey dey check whether email address correct, or generate whole program like web app.

## One use case wey make sense: recipe generator

Imagine say ingredients dey your house and you wan cook something. You go need recipe for that. One way to find recipes na to use search engine, or you fit use LLM.

You fit write prompt like this:

> "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"

If you use the prompt above, you fit get answer like this:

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

This result good; I don know wetin to cook. For this stage, these improvements fit help:

- Remove ingredients wey I no like or wey dey give me allergy.
- Make shopping list, in case I no get all the ingredients for house.

For these cases above, make we add one more prompt:

> "Please remove recipes with garlic as I'm allergic and replace it with something else. Also, please produce a shopping list for the recipes, considering I already have chicken, potatoes and carrots at home."

Now you get new result, wey be:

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

Na your five recipes be this, no garlic inside, and you get shopping list wey consider wetin you already get for house.

## Exercise - build recipe generator

Now we don try out one example, make we write code wey go do the same thing. Follow these steps:

1. Use the existing _app.py_ file as the starting point
1. Find the `prompt` variable and change the code to this:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   If you run the code now, you suppose see output like this:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTE, your LLM no dey always give the same result, so you fit get different results each time you run the program.

   Good, make we see how to improve things. To improve am, we wan make sure say the code fit change easily, so we fit change the ingredients and number of recipes.

1. Make we change the code like this:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   If you run this code to test am, e fit look like this:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Improve am by adding filter and shopping list

Now we get app wey dey work and fit produce recipes, and e fit change easily because e dey use wetin the user enter, both the number of recipes and the ingredients.

To improve am more, we wan add these things:

- **Filter out ingredients**. We wan fit remove ingredients wey we no like or wey dey give us allergy. To make this change, we fit edit the prompt we already get and add filter condition for the end, like this:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  For the code above, we add `{filter}` to the end of the prompt, and we also get the filter value from the user.

  Example of input when you run the program fit look like this:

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

  As you fit see, dem don remove any recipe wey get milk. But if lactose dey affect you, you fit also wan remove recipes wey get cheese, so you need make your instruction clear.

- **Make shopping list**. We wan make shopping list wey consider wetin we already get for house.

  For this feature, we fit try solve everything with one prompt, or split am into two prompts. Make we try the second way. Here, we dey suggest to add one more prompt, but for that one to work, we need add the result from the first prompt as context for the second prompt.

  Find the part of the code wey dey print the result from the first prompt, then add this code underneath:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Note this:

  1. We dey build new prompt by adding result from di first prompt join di new prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. We make new request, but we still consider di number of tokens we ask for inside di first prompt, so dis time we talk say `max_output_tokens` na 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     As we try dis code, we now get dis output:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Make your setup better

Wetin we get so far na code wey dey work, but we suppose make some small changes to improve am more. Some things we suppose do na:

- **Keep secrets separate from code**, like di API key. Secrets no suppose dey inside code; make we store dem for safe place. To keep secrets separate from code, we fit use environment variables and libraries like `python-dotenv` to load dem from file. Na so e go look inside code:

  1. Create `.env` file wey get dis content:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Note, for Azure OpenAI for Microsoft Foundry, you need set dis environment variables instead:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     For code, you go load di environment variables like dis:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Small talk about token length**. We suppose think about how many tokens we need to generate di text we want. Tokens cost money, so when we fit, make we try use as few tokens as possible. For example, we fit phrase di prompt so we go use fewer tokens?

  To change di tokens wey we use, you fit use di `max_output_tokens` parameter. For example, if you wan use 100 tokens, you go do dis:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Try different temperature settings**. We never talk about temperature before, but e dey important for how our program dey work. Di higher di temperature value, di more random di output go be. But di lower di temperature value, di more predictable di output go be. Think whether you want your output to get variations or not.

  To change di temperature, you fit use di `temperature` parameter. For example, if you wan use temperature of 0.5, you go do dis:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Note, di closer e dey to 1.0, di more variation di output go get.

- **Sampling depend on di model and reasoning setting**. Dis examples use `gpt-6-luna` with reasoning turned off. Di `githubmodels-*` temperature notebooks and JavaScript sample use Chat Completions, so dem set `reasoning_effort="none"` and `max_completion_tokens` instead. Keep dat setting when you dey compare temperatures. Older `gpt-5-mini` samples no support dis sampling controls, and dem retire di previous hosted Llama option before our review cutoff. For model wey dey run with reasoning turned on, use:
  - **Prompt engineering** - clear instructions, examples, and structured output (see lesson [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) do di work wey sampling knobs used to do.
  - **Reasoning controls** - parameters like reasoning effort/verbosity balance reasoning depth with latency and cost.

  Check di [GPT-6 parameter guidance](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) and [Azure reasoning support](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) before you change models. Model wey fit do reasoning no automatically accept sampling controls. Small token cap dey include reasoning tokens too, so dis short exercises turn reasoning off to leave space for output wey people fit see.

## Assignment

For dis assignment, you fit choose wetin you wan build.

Na some suggestions be dis:

- Change di recipe generator app to make am better. Try different temperature values and prompts to see wetin you fit come up with.
- Build one "study buddy". Dis app suppose fit answer questions about one topic, like Python. You fit use prompts like "Wetin be one particular topic for Python?", or you fit use prompt wey talk make e show you code for one particular topic.
- History bot: make history come alive. Tell di bot to act like one historical character and ask am questions about di person life and time.

## Solution

### Study buddy

Na starter prompt dey below; see how you fit use am and change am to your taste.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### History bot

Na some prompts you fit use be dis:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Check wetin you sabi

Wetin di temperature concept dey do?

1. E dey control how random di output go be.
1. E dey control how long di response go be.
1. E dey control how many tokens dem go use.

## 🚀 Challenge

As you dey work on di assignment, try change di temperature. Try set am to 0, 0.5, and 1. Remember say 0 get di least variation and 1 get di most. Which value dey work best for your app?

## You Do Well! Continue Your Learning

After you finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue improving your Generative AI knowledge!

Go to Lesson 7, where we go look at how to [build chat applications](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->