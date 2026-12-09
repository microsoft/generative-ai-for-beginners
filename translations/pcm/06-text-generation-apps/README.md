# Di Building Text Generation Applications

[![Building Text Generation Applications](../../../translated_images/pcm/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Click di image wey dey top to watch di video for dis lesson)_

As you don see so far for dis curriculum, get core concepts like prompts and even one koko discipline wey dem dey call "prompt engineering". Plenti tools wey you fit take talk to like ChatGPT, Office 365, Microsoft Power Platform and more, dem dey help you use prompts to fit do something.

To add dis kain experience for app, you go need sabi concepts like prompts, completions and choose one library to work with. Na wetin you go learn for dis chapter.

## Introduction

For dis chapter, you go:

- Learn about di openai library and di core concepts wey dey inside am.
- Build text generation app using openai.
- Understand how to take use concepts like prompt, temperature, and tokens to make text generation app.

## Di goals to learn

By di time you finish dis lesson, you go fit:

- Explain wetin text generation app be.
- Build text generation app using openai.
- Configure your app to use more or less tokens and fit change di temperature, to make di output different.

## Wetin be text generation app?

Normally when you dey build app e get one kain interface like dis one:

- Command-based. Console apps na typical apps where you type command and e go do di work. Example, `git` na command-based app.
- User interface (UI). Some apps get graphical user interfaces (GUIs) wey you fit click buttons, enter text, choose options and more.

### Console and UI apps get limits

Compare am with command-based app where you go just type command:

- **E get limit**. You no fit type any command you want, only those wey di app dey support.
- **Specific language**. Some apps fit support many languages, but by default di app dey for one specific language, even if you fit add more language.

### Why text generation apps good

So, how text generation app different?

For text generation app, you get more freedom, e no limit to set commands or one language. You fit use natural language talk with di app. One other benefit be say you dey interact with one big information base wey dem train well, while traditional app fit dey limited for wetin dey database.

### Wetin I fit build with text generation app?

Plenty things you fit build. For example:

- **Chatbot**. Chatbot wey go dey answer questions about tins like your company and di products fit work well.
- **Helper**. LLMs sabi do things like summarizing text, finding important points for text, producing text like resumes and more.
- **Code assistant**. Depending on di language model you use, you fit build code assistant wey go help you write code. For example, you fit use GitHub Copilot or ChatGPT to help you write code.

## How I fit start?

Well, you need find way to join with LLM, usually two ways dey:

- Use API. You go dey make web requests with your prompt and e go give you generated text back.
- Use library. Libraries dey wrap API calls make am easy to use.

## Libraries/SDKs

Some libraries wey people sabi dey for work with LLMs be:

- **openai**, dis library dey easy to connect to your model and send prompts.

Then some libraries dem dey operate for higher level like:

- **Langchain**. Langchain dey popular and e support Python.
- **Semantic Kernel**. Semantic Kernel na Microsoft library, e support languages like C#, Python, and Java.

## First app with openai

Make we see how to build our first app, wetin libraries we need, and how much e need and so on.

### Install openai

Plenty libraries dey for interacting with OpenAI or Azure OpenAI. You fit use many programming languages like C#, Python, JavaScript, Java and more. We pick `openai` Python library, so we go use `pip` to install am.

```bash
pip install openai
```

### Create resource

You need do dis steps:

- Create Azure account [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Get access to Azure OpenAI. Go [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) and apply for access.

  > [!NOTE]
  > As we dey write dis, you need apply for access to Azure OpenAI.

- Install Python <https://www.python.org/>
- Make Azure OpenAI Service resource don create. See dis guide for how to [create resource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Find API key and endpoint

Now you need tell your `openai` library wetin API key be. To find the key, go "Keys and Endpoint" section for your Azure OpenAI resource and copy "Key 1".

![Keys and Endpoint resource blade for Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Now wey you don copy dis info, make we tell libraries to use am.

> [!NOTE]
> E good make you separate your API key from your code. You fit do am by using environment variables.
>
> - Set environment variable `OPENAI_API_KEY` to your API key.
>   `export OPENAI_API_KEY='sk-...'`

### Setup Azure config

If you dey use Azure OpenAI (wey now be part of Microsoft Foundry), na so you go set am. We dey use `OpenAI` client wey dey point to Azure OpenAI `/openai/v1/` endpoint, e dey work with Responses API and no need `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

For top, we dey set:

- `api_key`, na your API key wey you find for Azure or Microsoft Foundry portal.
- `base_url`, na your Foundry resource endpoint plus `/openai/v1/`. This stable v1 endpoint dey work for OpenAI and Azure OpenAI with no `api_version` control.

> [!NOTE] > `os.environ` read environment variables. You fit use am to read variables like `AZURE_OPENAI_API_KEY` and `AZURE_OPENAI_ENDPOINT`. Set dis variables for terminal or use library like `dotenv`.

## Generate text

Di way to generate text na to use Responses API with `responses.create` method. Example be dis:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

For di code above, we create response and pass di model plus prompt. Then we print di generated text with `response.output_text`.

### Multi-turn conversations

Responses API dey good for single-turn text generation and multi-turn chatbots - you go provide list of messages in `input` to make conversation:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

More about dis functionality go dey for next chapter.

## Exercise - your first text generation app

Now we don learn how to setup and configure openai, time don reach to build your first text generation app. To build am, make you follow these steps:

1. Create virtual environment and install openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > If you dey use Windows, type `venv\Scripts\activate` instead of `source venv/bin/activate`.

   > [!NOTE]
   > Find your Azure OpenAI key by going to [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) and search for `Open AI` then pick `Open AI resource` and select `Keys and Endpoint` and copy `Key 1`.

1. Create _app.py_ file and put dis code:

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
   > If you dey use plain OpenAI (no Azure), use `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (no `base_url`) and pass model name like `gpt-5-mini` instead of deployment name.

   You go see output like dis:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Different types of prompts, for different tins

Now you don see how to generate text with prompt. You even get program wey dey run wey you fit change to generate different text types.

Prompts fit use for many tasks. For example:

- **Generate kind text**. E fit be poem, quiz questions and more.
- **Lookup information**. You fit use prompt find info like "Wetin CORS mean for web development?"
- **Generate code**. You fit use prompt generate code, make regular expression for email validation or whole web app.

## One practical example: recipe generator

Imagine say you get ingredients for house and you wan cook. For dat, you need recipe. One way na to use search engine or use LLM.

You fit write prompt like this:

> "Show me 5 recipes for dish with dis ingredients: chicken, potatoes, carrots. Per recipe, list all di ingredients."

With dis prompt, you fit get response like:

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

Dis outcome good, I sabi wetin to cook. Now, wetin fit improve na:

- Filter ingredients wey I no like or I dey allergic.
- Make shopping list, if i no get all ingredients.

For dis cases, make we add extra prompt:

> "Please remove recipes with garlic as I dey allergic and replace am with something else. Also, produce shopping list for recipes, considering I get chicken, potatoes and carrots for house."

Now you get new result:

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

Dis na your five recipes with no garlic and shopping list based on wetin you get for house.

## Exercise - build recipe generator

Since we don play dis scenario, make we write code for am. Follow these steps:

1. Use _app.py_ file as starting point
1. Find `prompt` variable and change im code to:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   If you run now, output fit be like:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTE, your LLM no go give same output each time as e be nondeterministic.

   Good, make we see how to improve. To improve, we wan make code flexible so ingredients and recipe number fit change.

1. Make code change like dis:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Test run fit be like dis:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Improve by filter and shopping list

Now we get app wey fit produce recipes and e flexible cos e dey take user input for recipe number and ingredients.

To make am better, we wan add:

- **Filter ingredients**. Make we fit filter ingredients we no like or we dey allergic to. To do dis, make we add filter instruction to prompt end like dis:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  For top we add `{filter}` to prompt end and we fit capture filter from user.

  For example, output fit be like dis now:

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

  As you see, any recipes wey get milk don comot. But if lactose intolerant, you fit still wan filter cheese, so make e clear.

- **Make shopping list**. We wan get shopping list based on wetin we already get.

  For dis one, we fit try solve both for one prompt or split am into two prompts. Make we try two prompts way. For that, make we add result from first prompt as context to second prompt.

  Find code part wey dey print first prompt result and add dis code below:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Note dis:

  1. We dey build new prompt by adding first prompt result to new prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. We make new request, also consider number of tokens we ask for first time, now `max_output_tokens` be 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     If you run dis code, output fit be:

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

Wetin we get so far na code wey dey work, but some small adjustments dey we for do to make am better. Some tin dem we for do be:

- **Make secrets separate from code**, like the API key. Secrets no suppose dey inside code, dem suppose dey for one secure place. To separate secrets from code, we fit use environment variables and libraries like `python-dotenv` to load dem from file. Na so e go be for code:

  1. Make `.env` file with dis kind content:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Note, for Azure OpenAI for Microsoft Foundry, you gats set dis environment variables instead:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     For code, you go load environment variables like dis:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **One word about token length**. We for reason how many tokens we need to generate di text we want. Tokens dey cost money, so where we fit, make we try spend tokens small. For example, fit we arrange di prompt so dat we go use less tokens?

  To change tokens wey you dey use, you fit use `max_output_tokens` parameter. For example, if you want use 100 tokens, you go do like dis:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **To dey experiment with temperature**. Temperature na tin we never talk before but na big context for how program go perform. The higher the temperature value, the more random output go be. The lower di temperature, di more predictable output go be. You fit dey think if you want variation for your output or no.

  To change temperature, you fit use `temperature` parameter. For example, if you want use temperature of 0.5, you go do like dis:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Note, the closer to 1.0, the more varied di output.

- **Reasoning models no dey use `temperature`**. Dis one na important change for 2026. The current non-deprecated models for Microsoft Foundry na **reasoning models** (di GPT-5 family, o-series) - and dem **no dey support `temperature` or `top_p`** (nor `max_tokens`; make you use `max_output_tokens`). If you send `temperature` to `gpt-5-mini` you go get "parameter no supported" error. So, to try the temperature example wey I yan before, point am to model wey still dey support sampling controls - like one open **Llama** model like `Llama-3.3-70B-Instruct` from [Microsoft Foundry model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), wey you fit call through Foundry Models / Azure AI Inference endpoint (di same way wey `githubmodels-*` samples dey). For reasoning models like GPT-5, you go dey control output differently:
  - **Prompt engineering** - clear instructions, examples, and structured output (check lesson [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) dey do di work wey sampling knobs use to do.
  - **Reasoning controls** - parameters like reasoning effort/verbosity dey trade depth of reasoning with latency and cost.

  In short: `temperature`/`top_p` still dey valid on plenty models (Llama, Mistral, Phi, and GPT-4.x family - but GPT-4.x dey deprecate), but di waka na prompt engineering + reasoning controls for reasoning models like GPT-5.

## Assignment

For dis assignment, you fit choose wetin you wan build.

Here are some suggestions:

- Tweak di recipe generator app make e better well. Try play with temperature values, and di prompts make you see wetin fit come out.
- Build "study buddy". Dis app suppose fit answer questions about one topic like Python, you fit get prompts like "Wetin be certain topic for Python?", or you fit get prompt wey say, show me code for certain topic etc.
- History bot, make history come alive, tell di bot to play as one historical character and ask am questions about im life and times.

## Solution

### Study buddy

Below na starter prompt, see how you fit use am and change am to your taste.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### History bot

Here na some prompts you fit dey use:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Knowledge check

Wetin temperature concept dey do?

1. E dey control how random di output be.
1. E dey control how big di response be.
1. E dey control how many tokens wey dem use.

## 🚀 Challenge

When you dey work on di assignment, try to change di temperature, try set am to 0, 0.5, and 1. Remember say 0 na di least variation, and 1 na di most. Which value dey work best for your app?

## Great Work! Continue Your Learning

After you finish dis lesson, check our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to sabi more about Generative AI!

Go Lesson 7 where we go look how to [build chat applications](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->