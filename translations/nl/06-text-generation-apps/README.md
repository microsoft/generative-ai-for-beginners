# Applicaties voor tekstgeneratie bouwen

[![Applicaties voor tekstgeneratie bouwen](../../../translated_images/nl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

Je hebt in deze cursus tot nu toe gezien dat er kernconcepten zijn zoals prompts en zelfs een hele discipline die 'prompt engineering' heet. Veel tools waarmee je kunt communiceren, zoals ChatGPT, Office 365, Microsoft Power Platform en meer, ondersteunen het gebruik van prompts om iets te doen.

Om zo'n ervaring aan een app toe te voegen, moet je concepten zoals prompts en completions begrijpen en een bibliotheek kiezen om mee te werken. Dat is precies wat je in dit hoofdstuk leert.

## Inleiding

In dit hoofdstuk ga je:

- Meer leren over de openai-bibliotheek en de kernconcepten ervan.
- Een app voor tekstgeneratie bouwen met openai.
- Begrijpen hoe je concepten zoals prompt, temperatuur en tokens gebruikt om een app voor tekstgeneratie te bouwen.

## Leerdoelen

Aan het einde van deze les kun je:

- Uitleggen wat een app voor tekstgeneratie is.
- Een app voor tekstgeneratie bouwen met openai.
- Je app configureren om meer of minder tokens te gebruiken en ook de temperatuur aan te passen voor verschillende uitvoer.

## Wat is een app voor tekstgeneratie?

Normaal gesproken heeft een app die je bouwt een soort interface, zoals de volgende:

- Opdrachtengebaseerd. Console-apps zijn typische apps waarin je een opdracht typt en de app een taak uitvoert. `git` is bijvoorbeeld een opdrachtengebaseerde app.
- Gebruikersinterface (UI). Sommige apps hebben grafische gebruikersinterfaces (GUI's) waarin je op knoppen klikt, tekst invoert, opties selecteert en meer.

### Console- en UI-apps zijn beperkt

Vergelijk dit met een opdrachtengebaseerde app waarin je een opdracht typt:

- **Beperkt**. Je kunt niet zomaar elke opdracht typen, alleen opdrachten die de app ondersteunt.
- **Taalspecifiek**. Sommige apps ondersteunen veel talen, maar standaard is de app gebouwd voor een specifieke taal, zelfs als je ondersteuning voor meer talen kunt toevoegen.

### Voordelen van apps voor tekstgeneratie

Waarin verschilt een app voor tekstgeneratie dan?

In een app voor tekstgeneratie heb je meer flexibiliteit: je bent niet beperkt tot een reeks opdrachten of een specifieke invoertaal. In plaats daarvan kun je natuurlijke taal gebruiken om met de app te communiceren. Een ander voordeel is dat je al communiceert met een gegevensbron die is getraind op een enorme hoeveelheid informatie, terwijl een traditionele app mogelijk beperkt is tot wat er in een database staat.

### Wat kan ik bouwen met een app voor tekstgeneratie?

Je kunt veel dingen bouwen. Bijvoorbeeld:

- **Een chatbot**. Een chatbot die vragen beantwoordt over onderwerpen zoals je bedrijf en de producten ervan, kan een goede keuze zijn.
- **Hulpmiddel**. LLM's zijn erg geschikt voor zaken als het samenvatten van tekst, inzichten uit tekst halen, tekst zoals cv's produceren en meer.
- **Codeassistent**. Afhankelijk van het taalmodel dat je gebruikt, kun je een codeassistent bouwen die je helpt code te schrijven. Je kunt bijvoorbeeld een product zoals GitHub Copilot en ook ChatGPT gebruiken om code te schrijven.

## Hoe kan ik aan de slag?

Je moet een manier vinden om te integreren met een LLM. Dat houdt meestal de volgende twee benaderingen in:

- Een API gebruiken. Hierbij stel je webverzoeken samen met je prompt en krijg je gegenereerde tekst terug.
- Een bibliotheek gebruiken. Bibliotheken helpen de API-aanroepen in te kapselen en maken ze eenvoudiger te gebruiken.

## Bibliotheken/SDK's

Er zijn een paar bekende bibliotheken voor het werken met LLM's, zoals:

- **openai**. Deze bibliotheek maakt het eenvoudig om verbinding te maken met je model en prompts te versturen.

Daarnaast zijn er bibliotheken die op een hoger niveau werken, zoals:

- **Langchain**. Langchain is bekend en ondersteunt Python.
- **Semantic Kernel**. Semantic Kernel is een bibliotheek van Microsoft die de talen C#, Python en Java ondersteunt.

## Je eerste app met openai

Laten we eens kijken hoe we onze eerste app kunnen bouwen, welke bibliotheken we nodig hebben, hoeveel er nodig is, enzovoort.

### openai installeren

Er zijn veel bibliotheken beschikbaar om met OpenAI of Azure OpenAI te communiceren. Je kunt ook allerlei programmeertalen gebruiken, zoals C#, Python, JavaScript, Java en meer. We hebben ervoor gekozen de Python-bibliotheek `openai` te gebruiken, dus gebruiken we `pip` om deze te installeren.

```bash
pip install openai
```

### Een resource maken

Je moet de volgende stappen uitvoeren:

- Maak een account aan op Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Krijg toegang tot Azure OpenAI. Ga naar [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) en vraag toegang aan.

  > [!NOTE]
  > Op het moment van schrijven moet je toegang tot Azure OpenAI aanvragen.

- Installeer Python <https://www.python.org/>
- Maak een Azure OpenAI Service-resource. Raadpleeg deze handleiding voor informatie over hoe je [een resource maakt](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API-sleutel en eindpunt zoeken

Op dit punt moet je je `openai`-bibliotheek laten weten welke API-sleutel je wilt gebruiken. Ga naar de sectie 'Keys and Endpoint' van je Azure OpenAI-resource om je API-sleutel te vinden en kopieer de waarde 'Key 1'.

![Resourcevenster Keys and Endpoint in Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nu je deze informatie hebt gekopieerd, gaan we de bibliotheken instrueren om deze te gebruiken.

> [!NOTE]
> Het is verstandig om je API-sleutel gescheiden te houden van je code. Dat kun je doen met omgevingsvariabelen.
>
> - Stel de omgevingsvariabele `OPENAI_API_KEY` in op je API-sleutel.
>   `export OPENAI_API_KEY='sk-...'`

### Azure-configuratie instellen

Als je Azure OpenAI gebruikt (nu onderdeel van Microsoft Foundry), stel je de configuratie als volgt in. We gebruiken de standaardclient `OpenAI` die is gericht op het Azure OpenAI-eindpunt `/openai/v1/`. Deze werkt met de Responses API en heeft geen `api_version` nodig:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Hierboven stellen we het volgende in:

- `api_key`, dit is je API-sleutel die je vindt in Azure Portal of de Microsoft Foundry-portal.
- `base_url`, dit is het eindpunt van je Foundry-resource met `/openai/v1/` eraan toegevoegd. Het stabiele v1-eindpunt werkt met OpenAI en Azure OpenAI zonder `api_version`-beheer.

> [!NOTE] > `os.environ` leest omgevingsvariabelen. Je kunt dit gebruiken om omgevingsvariabelen zoals `AZURE_OPENAI_API_KEY` en `AZURE_OPENAI_ENDPOINT` te lezen. Stel deze omgevingsvariabelen in je terminal in of gebruik een bibliotheek zoals `dotenv`.

## Tekst genereren

Je genereert tekst met de Responses API via de methode `responses.create`. Hier volgt een voorbeeld:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

In de bovenstaande code maken we een response en geven we het model op dat we willen gebruiken, samen met de prompt. Vervolgens drukken we de gegenereerde tekst af via `response.output_text`.

### Gesprekken met meerdere beurten

De Responses API is geschikt voor zowel tekstgeneratie in één beurt als chatbots met meerdere beurten: je geeft een lijst met berichten op in `input` om een gesprek op te bouwen:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Meer over deze functionaliteit in een volgend hoofdstuk.

## Oefening - je eerste app voor tekstgeneratie

Nu we hebben geleerd hoe we openai instellen en configureren, is het tijd om je eerste app voor tekstgeneratie te bouwen. Volg deze stappen om je app te bouwen:

1. Maak een virtuele omgeving en installeer openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Als je Windows gebruikt, typ je `venv\Scripts\activate` in plaats van `source venv/bin/activate`.

   > [!NOTE]
   > Zoek je Azure OpenAI-sleutel door naar [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) te gaan en te zoeken naar `Open AI`. Selecteer vervolgens `Open AI resource`, daarna `Keys and Endpoint` en kopieer de waarde `Key 1`.

1. Maak een bestand _app.py_ en voeg de volgende code toe:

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
   > Als je gewone OpenAI gebruikt (geen Azure), gebruik je `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (geen `base_url`) en geef je een modelnaam zoals `gpt-5-mini` op in plaats van een implementatienaam.

   Je zou een uitvoer zoals de volgende moeten zien:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Verschillende soorten prompts voor verschillende doeleinden

Nu heb je gezien hoe je tekst genereert met behulp van een prompt. Je hebt zelfs een programma dat werkt en dat je kunt aanpassen om verschillende soorten tekst te genereren.

Prompts kun je voor allerlei taken gebruiken. Bijvoorbeeld:

- **Een bepaald soort tekst genereren**. Je kunt bijvoorbeeld een gedicht of vragen voor een quiz genereren.
- **Informatie opzoeken**. Je kunt prompts gebruiken om informatie op te zoeken, zoals in het volgende voorbeeld: 'Wat betekent CORS in webontwikkeling?'.
- **Code genereren**. Je kunt prompts gebruiken om code te genereren, bijvoorbeeld om een reguliere expressie te ontwikkelen waarmee e-mailadressen worden gevalideerd. Of waarom genereer je niet een heel programma, zoals een webapp?

## Een praktischer gebruiksscenario: een receptengenerator

Stel je voor dat je ingrediënten in huis hebt en iets wilt koken. Daarvoor heb je een recept nodig. Je kunt recepten zoeken met een zoekmachine, maar je kunt hiervoor ook een LLM gebruiken.

Je zou bijvoorbeeld de volgende prompt kunnen schrijven:

> "Toon me 5 recepten voor een gerecht met de volgende ingrediënten: kip, aardappelen en wortels. Vermeld per recept alle gebruikte ingrediënten."

Op basis van de bovenstaande prompt krijg je misschien een antwoord zoals dit:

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

Dit is een geweldig resultaat: ik weet wat ik kan koken. Op dit punt zouden de volgende verbeteringen nuttig kunnen zijn:

- Ingrediënten verwijderen die ik niet lust of waarvoor ik allergisch ben.
- Een boodschappenlijst maken voor het geval ik niet alle ingrediënten in huis heb.

Laten we voor de bovenstaande gevallen een extra prompt toevoegen:

> "Verwijder recepten met knoflook, want ik ben daarvoor allergisch, en vervang die door iets anders. Maak ook een boodschappenlijst voor de recepten, rekening houdend met het feit dat ik al kip, aardappelen en wortels in huis heb."

Nu heb je een nieuw resultaat, namelijk:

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

Dat zijn je vijf recepten, zonder knoflook, en je hebt ook een boodschappenlijst waarin rekening wordt gehouden met wat je al in huis hebt.

## Oefening - een receptengenerator bouwen

Nu we een scenario hebben doorlopen, gaan we code schrijven die overeenkomt met het getoonde scenario. Volg hiervoor deze stappen:

1. Gebruik het bestaande bestand _app.py_ als uitgangspunt
1. Zoek de variabele `prompt` en wijzig de code als volgt:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Als je de code nu uitvoert, zou je een uitvoer moeten zien die lijkt op:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > LET OP: je LLM is niet-deterministisch, dus je kunt elke keer dat je het programma uitvoert andere resultaten krijgen.

   Mooi, laten we eens kijken hoe we dingen kunnen verbeteren. We willen de code flexibel maken, zodat we de ingrediënten en het aantal recepten kunnen aanpassen.

1. Laten we de code als volgt aanpassen:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Een testrun met deze code kan er zo uitzien:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Verbeteren door een filter en boodschappenlijst toe te voegen

We hebben nu een werkende app die recepten kan maken en flexibel is, omdat deze invoer van de gebruiker gebruikt, zowel voor het aantal recepten als voor de gebruikte ingrediënten.

Om de app verder te verbeteren, willen we het volgende toevoegen:

- **Ingrediënten filteren**. We willen ingrediënten kunnen filteren die we niet lusten of waarvoor we allergisch zijn. Om deze wijziging door te voeren, kunnen we onze bestaande prompt aanpassen en er een filtervoorwaarde aan het einde aan toevoegen, zoals hier:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Hierboven voegen we `{filter}` toe aan het einde van de prompt en halen we ook de filterwaarde op bij de gebruiker.

  Een voorbeeld van invoer bij het uitvoeren van het programma kan er nu zo uitzien:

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

  Zoals je ziet, zijn alle recepten met melk eruit gefilterd. Maar als je lactose-intolerant bent, wil je misschien ook recepten met kaas eruit filteren. Het is dus belangrijk om duidelijk te zijn.

- **Een boodschappenlijst maken**. We willen een boodschappenlijst maken en daarbij rekening houden met wat we al in huis hebben.

  Voor deze functionaliteit kunnen we proberen alles met één prompt op te lossen, of we kunnen het opsplitsen in twee prompts. Laten we de tweede aanpak proberen. We stellen voor een extra prompt toe te voegen, maar daarvoor moeten we het resultaat van de eerste prompt als context toevoegen aan de tweede prompt.

  Zoek het deel in de code waar het resultaat van de eerste prompt wordt afgedrukt en voeg de volgende code eronder toe:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Let op het volgende:

  1. We stellen een nieuwe prompt samen door het resultaat van de eerste prompt aan de nieuwe prompt toe te voegen:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. We doen een nieuw verzoek en houden ook rekening met het aantal tokens waar we in de eerste prompt om vroegen. Daarom stellen we `max_output_tokens` deze keer in op 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Als we deze code uitproberen, krijgen we nu de volgende uitvoer:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Je configuratie verbeteren

Wat we tot nu toe hebben, is code die werkt, maar er zijn een paar aanpassingen die we moeten doen om de zaken verder te verbeteren. Enkele dingen die we moeten doen zijn:

- **Geheimen scheiden van code**, zoals de API-sleutel. Geheimen horen niet in code thuis en moeten op een veilige locatie worden opgeslagen. Om geheimen van code te scheiden, kunnen we omgevingsvariabelen en bibliotheken zoals `python-dotenv` gebruiken om ze uit een bestand te laden. Zo zou dat er in code uitzien:

  1. Maak een bestand `.env` met de volgende inhoud:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Let op: voor Azure OpenAI in Microsoft Foundry moet je in plaats daarvan de volgende omgevingsvariabelen instellen:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     In code laad je de omgevingsvariabelen als volgt:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Een woord over de tokenlengte**. We moeten bedenken hoeveel tokens we nodig hebben om de gewenste tekst te genereren. Tokens kosten geld, dus waar mogelijk moeten we proberen zuinig om te gaan met het aantal tokens dat we gebruiken. Kunnen we de prompt bijvoorbeeld zo formuleren dat we minder tokens nodig hebben?

  Om het aantal gebruikte tokens te wijzigen, kun je de parameter `max_output_tokens` gebruiken. Als je bijvoorbeeld 100 tokens wilt gebruiken, doe je het volgende:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Experimenteren met temperatuur**. Temperatuur hebben we tot nu toe nog niet genoemd, maar het is een belangrijke factor die bepaalt hoe ons programma presteert. Hoe hoger de temperatuurwaarde, hoe willekeuriger de uitvoer. Omgekeerd geldt: hoe lager de temperatuurwaarde, hoe voorspelbaarder de uitvoer. Bedenk of je variatie in je uitvoer wilt of niet.

  Om de temperatuur aan te passen, kun je de parameter `temperature` gebruiken. Als je bijvoorbeeld een temperatuur van 0.5 wilt gebruiken, doe je het volgende:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Let op: hoe dichter bij 1.0, hoe gevarieerder de uitvoer.

- **Redeneermodellen gebruiken geen `temperature`**. Dit is een belangrijke verschuiving in 2026. De huidige, niet-verouderde modellen op Microsoft Foundry zijn **redeneermodellen** (de GPT-5-familie en de o-serie) en **ondersteunen `temperature` of `top_p` niet** (en ook `max_tokens` niet; gebruik `max_output_tokens`). Als je `temperature` naar `gpt-5-mini` stuurt, krijg je de foutmelding 'parameter not supported'. Wil je dus het bovenstaande temperatuurvoorbeeld uitproberen, gebruik dan een model dat samplinginstellingen nog ondersteunt, zoals een open **Llama**-model, bijvoorbeeld `Llama-3.3-70B-Instruct` uit de [modelcatalogus van Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), aangeroepen via het Foundry Models-/Azure AI Inference-eindpunt (op dezelfde manier als de `githubmodels-*`-voorbeelden). Bij redeneermodellen zoals GPT-5 stuur je de uitvoer op een andere manier:
  - **Prompt engineering** - duidelijke instructies, voorbeelden en gestructureerde uitvoer (zie les [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) nemen de rol over van de samplinginstellingen.
  - **Redeneerinstellingen** - parameters zoals redeneerinspanning en uitvoerigheid vormen een afweging tussen de diepgang van het redeneren, de latentie en de kosten.

  Kortom: `temperature`/`top_p` zijn nog steeds geldig voor veel modellen (Llama, Mistral, Phi en de GPT-4.x-familie, hoewel GPT-4.x wordt uitgefaseerd), maar bij redeneermodellen zoals GPT-5 verschuift de focus naar prompt engineering en redeneerinstellingen.

## Opdracht

Voor deze opdracht kun je zelf kiezen wat je gaat bouwen.

Hier zijn enkele suggesties:

- Pas de app voor het genereren van recepten verder aan. Experimenteer met temperatuurwaarden en prompts om te zien wat je kunt maken.
- Bouw een 'studiebuddy'. Deze app moet vragen over een onderwerp kunnen beantwoorden, bijvoorbeeld Python. Je kunt prompts gebruiken zoals 'Wat is een bepaald onderwerp in Python?' of vragen om code voor een bepaald onderwerp te laten zien.
- Geschieden chatbot: breng geschiedenis tot leven. Geef de bot de opdracht om een bepaalde historische figuur te spelen en stel hem vragen over diens leven en tijd.

## Oplossing

### Studiebuddy

Hieronder staat een startprompt. Kijk hoe je deze kunt gebruiken en naar wens kunt aanpassen.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Geschieden chatbot

Hier zijn enkele prompts die je kunt gebruiken:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Kennisquiz

Wat doet het concept temperatuur?

1. Het bepaalt hoe willekeurig de uitvoer is.
1. Het bepaalt hoe lang het antwoord is.
1. Het bepaalt hoeveel tokens worden gebruikt.

## 🚀 Uitdaging

Probeer tijdens het werken aan de opdracht de temperatuur te variëren, bijvoorbeeld door deze in te stellen op 0, 0.5 en 1. Bedenk dat 0 de minste variatie geeft en 1 de meeste. Welke waarde werkt het best voor jouw app?

## Goed gedaan! Ga verder met leren

Bekijk na het voltooien van deze les onze [collectie over generatieve AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis over generatieve AI verder uit te breiden!

Ga naar les 7, waar we bekijken hoe je [chatapplicaties bouwt](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->