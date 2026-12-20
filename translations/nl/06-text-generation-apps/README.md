# Toepassingen voor tekstgeneratie bouwen

[![Toepassingen voor tekstgeneratie bouwen](../../../translated_images/nl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klik op de afbeelding hierboven om de video bij deze les te bekijken)_

In deze cursus heb je tot nu toe gezien dat er kernbegrippen zijn zoals prompts en zelfs een heel vakgebied dat 'prompt engineering' wordt genoemd. Veel tools waarmee je kunt werken, zoals ChatGPT, Office 365, Microsoft Power Platform en meer, ondersteunen het gebruik van prompts om iets te bereiken.

Als je zo'n ervaring aan een app wilt toevoegen, moet je begrippen zoals prompts en completions begrijpen en een bibliotheek kiezen om mee te werken. Dat is precies wat je in dit hoofdstuk leert.

## Inleiding

In dit hoofdstuk ga je:

- meer te weten komen over de openai-bibliotheek en de belangrijkste concepten ervan.
- een app voor tekstgeneratie bouwen met openai.
- begrijpen hoe je concepten zoals prompt, temperature en tokens gebruikt om een app voor tekstgeneratie te bouwen.

## Leerdoelen

Na afloop van deze les kun je:

- uitleggen wat een app voor tekstgeneratie is.
- een app voor tekstgeneratie bouwen met openai.
- je app configureren om meer of minder tokens te gebruiken en ook de temperature aanpassen voor gevarieerde uitvoer.

## Wat is een app voor tekstgeneratie?

Wanneer je een app bouwt, heeft die meestal een soort interface, zoals de volgende:

- Opdrachtengebaseerd. Console-apps zijn typische apps waarin je een opdracht typt en de app een taak uitvoert. Bijvoorbeeld: `git` is een opdrachtengebaseerde app.
- Gebruikersinterface (UI). Sommige apps hebben een grafische gebruikersinterface (GUI's) waar je op knoppen klikt, tekst invoert, opties selecteert en meer.

### Console- en UI-apps zijn beperkt

Vergelijk dit met een opdrachtengebaseerde app waarin je een opdracht typt:

- **De mogelijkheden zijn beperkt**. Je kunt niet zomaar een willekeurige opdracht typen, alleen de opdrachten die de app ondersteunt.
- **Taalgebonden**. Sommige apps ondersteunen veel talen, maar standaard is de app gebouwd voor een specifieke taal, ook als je ondersteuning voor meer talen kunt toevoegen.

### Voordelen van apps voor tekstgeneratie

Waarin verschilt een app voor tekstgeneratie dan?

In een app voor tekstgeneratie heb je meer flexibiliteit: je bent niet beperkt tot een vaste reeks opdrachten of een specifieke invoertaal. In plaats daarvan kun je in natuurlijke taal met de app communiceren. Een ander voordeel is dat je meteen werkt met een gegevensbron die is getraind op een omvangrijk informatiecorpus, terwijl een traditionele app mogelijk beperkt is tot de informatie in een database.

### Wat kan ik bouwen met een app voor tekstgeneratie?

Je kunt veel verschillende dingen bouwen. Bijvoorbeeld:

- **Een chatbot**. Een chatbot die vragen beantwoordt over onderwerpen zoals je bedrijf en de producten ervan, kan een goede toepassing zijn.
- **Hulpmiddel**. LLM's zijn uitstekend geschikt voor zaken als tekst samenvatten, inzichten uit tekst halen en tekst produceren, zoals cv's, en meer.
- **Codeerassistent**. Afhankelijk van het taalmodel dat je gebruikt, kun je een codeerassistent bouwen die je helpt code te schrijven. Je kunt bijvoorbeeld een product als GitHub Copilot en ChatGPT gebruiken om code te schrijven.

## Hoe kan ik aan de slag?

Je moet een manier vinden om te integreren met een LLM. Meestal zijn er daarvoor de volgende twee mogelijkheden:

- Een API gebruiken. Hierbij stel je webaanvragen samen met je prompt en ontvang je gegenereerde tekst.
- Een bibliotheek gebruiken. Bibliotheken kapselen API-aanroepen in en maken ze eenvoudiger in gebruik.

Volg voor Microsoft Foundry de [instellingen voor provider en levenscyclus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
voordat je implementeert. Het [zelfstandige Python-receptvoorbeeld](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ondersteunt een toegestane resourcesleutel of [sleutelloze Microsoft Entra ID-verificatie](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Deze verificatiewissel is alleen van toepassing op dit script; de notebooks en
TypeScript-voorbeelden blijven hun gedocumenteerde, op sleutels gebaseerde configuratie gebruiken.

## Bibliotheken/SDK's

Er zijn een paar bekende bibliotheken om met LLM's te werken, zoals:

- **openai**, deze bibliotheek maakt het eenvoudig om verbinding te maken met je model en prompts te versturen.

Daarnaast zijn er bibliotheken die op een hoger niveau werken, zoals:

- **Langchain**. Langchain is bekend en ondersteunt Python.
- **Semantic Kernel**. Semantic Kernel is een bibliotheek van Microsoft die de talen C#, Python en Java ondersteunt.

## Je eerste app met openai

Laten we bekijken hoe we onze eerste app kunnen bouwen, welke bibliotheken we nodig hebben, hoeveel er nodig is, enzovoort.

### openai installeren

Er zijn veel bibliotheken beschikbaar om met OpenAI of Azure OpenAI te werken. Je kunt ook verschillende programmeertalen gebruiken, zoals C#, Python, JavaScript, Java en meer. We hebben ervoor gekozen om de `openai` Python-bibliotheek te gebruiken, dus gebruiken we `pip` om deze te installeren.

```bash
pip install openai
```

### Een resource maken

Je moet de volgende stappen uitvoeren:

- Maak een account aan bij Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Krijg toegang tot Azure OpenAI. Ga naar [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) en vraag toegang aan.

  > [!NOTE]
  > Op het moment van schrijven moet je toegang tot Azure OpenAI aanvragen.

- Installeer Python <https://www.python.org/>
- Maak een Azure OpenAI Service-resource. Raadpleeg deze handleiding voor informatie over hoe je een [resource maakt](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### De API-sleutel en het eindpunt zoeken

Op dit punt moet je je `openai` bibliotheek laten weten welke API-sleutel moet worden gebruikt. Ga naar de sectie 'Keys and Endpoint' van je Azure OpenAI-resource om je API-sleutel te vinden en kopieer de waarde 'Key 1'.

![De resourceblade Keys and Endpoint in Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nu je deze informatie hebt gekopieerd, laten we de bibliotheken vertellen dat ze deze moeten gebruiken.

> [!NOTE]
> Het is verstandig om je API-sleutel gescheiden te houden van je code. Dat kan met omgevingsvariabelen.
>
> - Stel de omgevingsvariabele in `OPENAI_API_KEY` op je API-sleutel.
>   `export OPENAI_API_KEY='sk-...'`

### De Azure-configuratie instellen

Als je Azure OpenAI gebruikt (nu onderdeel van Microsoft Foundry), lees je hier hoe je de configuratie instelt. We gebruiken de standaard `OpenAI` client die is gericht op het Azure OpenAI `/openai/v1/` eindpunt, dat werkt met de Responses API en waarvoor geen `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Hierboven stellen we het volgende in:

- `api_key`, dit is je API-sleutel, die je vindt in Azure Portal of Microsoft Foundry Portal.
- `base_url`, dit is het eindpunt van je Foundry-resource, met `/openai/v1/` eraan toegevoegd. Het stabiele v1-eindpunt werkt zowel met OpenAI als met Azure OpenAI en vereist geen `api_version` beheer.

> [!NOTE] > `os.environ` leest omgevingsvariabelen. Je kunt deze gebruiken om omgevingsvariabelen te lezen, zoals `AZURE_OPENAI_API_KEY` en `AZURE_OPENAI_ENDPOINT`. Stel deze omgevingsvariabelen in via je terminal of met een bibliotheek zoals `dotenv`.

## Tekst genereren

Je genereert tekst met de Responses API via de `responses.create` methode. Hier volgt een voorbeeld:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

In de bovenstaande code maken we een response en geven we het model op dat we willen gebruiken, samen met de prompt. Vervolgens drukken we de gegenereerde tekst af via `response.output_text`.

### Gesprekken met meerdere beurten

De Responses API is geschikt voor zowel tekstgeneratie met één beurt als chatbots met meerdere beurten: je geeft een lijst met berichten op in `input` om een gesprek op te bouwen:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

In een volgend hoofdstuk gaan we dieper in op deze functionaliteit.

## Oefening - je eerste app voor tekstgeneratie

Nu we hebben geleerd hoe we openai instellen en configureren, is het tijd om je eerste app voor tekstgeneratie te bouwen. Volg deze stappen om je app te bouwen:

1. Maak een virtuele omgeving en installeer openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Typ op Windows `venv\Scripts\activate` in plaats van `source venv/bin/activate`.

   > [!NOTE]
   > Zoek je Azure OpenAI-sleutel door naar [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) te gaan en te zoeken naar `Open AI` en selecteer de `Open AI resource` en selecteer vervolgens `Keys and Endpoint` en kopieer de waarde `Key 1` .

1. Maak een _app.py_ bestand en voeg de volgende code toe:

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
   > Als je gewone OpenAI gebruikt (en niet Azure), gebruik dan `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (geen `base_url`) en geef een modelnaam op, zoals `gpt-6-luna` in plaats van een implementatienaam. Raadpleeg de [levenscycluscontrole voor de specifieke provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure en rechtstreeks OpenAI hebben verschillende schema's.

   Je zou ongeveer de volgende uitvoer moeten zien:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Verschillende soorten prompts voor verschillende doeleinden

Je hebt nu gezien hoe je tekst kunt genereren met een prompt. Je hebt zelfs een programma dat werkt en dat je kunt aanpassen om verschillende soorten tekst te genereren.

Je kunt prompts voor allerlei taken gebruiken. Bijvoorbeeld:

- **Een bepaald soort tekst genereren**. Je kunt bijvoorbeeld een gedicht of vragen voor een quiz genereren.
- **Informatie opzoeken**. Je kunt prompts gebruiken om informatie op te zoeken, zoals in het volgende voorbeeld: 'Wat betekent CORS in webontwikkeling?'.
- **Code genereren**. Je kunt prompts gebruiken om code te genereren, bijvoorbeeld een reguliere expressie om e-mailadressen te valideren. Of waarom genereer je niet een heel programma, zoals een webapp?

## Een praktischere toepassing: een receptengenerator

Stel dat je ingrediënten in huis hebt en iets wilt koken. Daarvoor heb je een recept nodig. Je kunt recepten opzoeken met een zoekmachine, of daarvoor een LLM gebruiken.

Je zou bijvoorbeeld de volgende prompt kunnen schrijven:

> "Geef me 5 recepten voor een gerecht met de volgende ingrediënten: kip, aardappelen en wortels. Vermeld per recept alle gebruikte ingrediënten"

Op basis van de bovenstaande prompt krijg je mogelijk een vergelijkbaar antwoord als dit:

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

Dit resultaat is geweldig: ik weet wat ik kan koken. Op dit punt zijn de volgende verbeteringen mogelijk:

- Ingrediënten verwijderen die ik niet lust of waarvoor ik allergisch ben.
- Een boodschappenlijst maken voor het geval ik niet alle ingrediënten in huis heb.

Voor de bovenstaande gevallen voegen we een extra prompt toe:

> "Verwijder recepten met knoflook, omdat ik daarvoor allergisch ben, en vervang het door iets anders. Maak ook een boodschappenlijst voor de recepten, rekening houdend met het feit dat ik kip, aardappelen en wortels al in huis heb."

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

Dat zijn je vijf recepten, zonder knoflook, en je hebt ook een boodschappenlijst die rekening houdt met wat je al in huis hebt.

## Oefening - een receptengenerator bouwen

Nu we een scenario hebben uitgewerkt, gaan we code schrijven die daarbij past. Volg hiervoor deze stappen:

1. Gebruik het bestaande bestand _app.py_ als uitgangspunt
1. Zoek de `prompt` variabele en vervang de code ervan door het volgende:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Als je de code nu uitvoert, zou je ongeveer de volgende uitvoer moeten zien:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > LET OP: je LLM is niet-deterministisch, dus elke keer dat je het programma uitvoert, krijg je mogelijk een ander resultaat.

   Geweldig, laten we bekijken hoe we de zaken kunnen verbeteren. We willen de code flexibel maken, zodat we de ingrediënten en het aantal recepten kunnen aanpassen en wijzigen.

1. Wijzig de code als volgt:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Als je de code uitvoert om deze te testen, kan de uitvoer er als volgt uitzien:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Verbeteren door een filter en boodschappenlijst toe te voegen

We hebben nu een werkende app die recepten kan maken en flexibel is, omdat de invoer van de gebruiker afhankelijk is, zowel voor het aantal recepten als voor de gebruikte ingrediënten.

Om de app verder te verbeteren, willen we het volgende toevoegen:

- **Ingrediënten filteren**. We willen ingrediënten kunnen filteren die we niet lusten of waarvoor we allergisch zijn. Hiervoor kunnen we onze bestaande prompt aanpassen en aan het einde ervan een filtervoorwaarde toevoegen, zoals hier:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Hierboven voegen we `{filter}` aan het einde van de prompt toe en leggen we ook de filterwaarde van de gebruiker vast.

  Een voorbeeld van invoer bij het uitvoeren van het programma kan er nu als volgt uitzien:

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

  Zoals je ziet, zijn recepten met melk eruit gefilterd. Maar als je lactose-intolerant bent, wil je misschien ook recepten met kaas eruit filteren. Het is dus belangrijk om duidelijk te zijn.

- **Een boodschappenlijst maken**. We willen een boodschappenlijst maken die rekening houdt met wat we al in huis hebben.

  Voor deze functionaliteit kunnen we proberen alles in één prompt op te lossen, of we kunnen het opsplitsen in twee prompts. Laten we de tweede aanpak proberen. We stellen voor een extra prompt toe te voegen, maar om dat te laten werken, moeten we het resultaat van de eerste prompt als context toevoegen aan de tweede prompt.

  Zoek het gedeelte in de code dat het resultaat van de eerste prompt afdrukt en voeg de volgende code eronder toe:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Let op het volgende:

  1. We maken een nieuwe prompt door het resultaat van de eerste prompt aan de nieuwe prompt toe te voegen:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. We doen een nieuw verzoek, maar houden ook rekening met het aantal tokens waar we in de eerste prompt om vroegen. Daarom zeggen we deze keer `max_output_tokens` is 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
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

Tot nu toe hebben we werkende code, maar er zijn een paar aanpassingen die we kunnen doen om de zaken verder te verbeteren. Dit zijn enkele dingen die we zouden moeten doen:

- **Geheimen scheiden van code**, zoals de API-sleutel. Geheimen horen niet in code en moeten op een veilige plek worden opgeslagen. Om geheimen van code te scheiden, kunnen we omgevingsvariabelen gebruiken en bibliotheken zoals `python-dotenv` om ze uit een bestand te laden. Zo ziet dat er in code uit:

  1. Maak een `.env` bestand met de volgende inhoud:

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

- **Een woord over de lengte van tokens**. We moeten bedenken hoeveel tokens we nodig hebben om de gewenste tekst te genereren. Tokens kosten geld, dus waar mogelijk moeten we proberen zuinig om te gaan met het aantal tokens dat we gebruiken. Kunnen we de prompt bijvoorbeeld zo formuleren dat we minder tokens nodig hebben?

  Om het aantal gebruikte tokens te wijzigen, kun je de `max_output_tokens` parameter gebruiken. Als je bijvoorbeeld 100 tokens wilt gebruiken, doe je het volgende:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimenteren met temperatuur**. Temperatuur is iets wat we tot nu toe niet hebben genoemd, maar het is belangrijk voor de manier waarop ons programma werkt. Hoe hoger de temperatuurwaarde, hoe willekeuriger de uitvoer wordt. Omgekeerd geldt: hoe lager de temperatuurwaarde, hoe voorspelbaarder de uitvoer wordt. Bedenk of je variatie in je uitvoer wilt of niet.

  Om de temperatuur aan te passen, kun je de `temperature` parameter gebruiken. Als je bijvoorbeeld een temperatuur van 0.5 wilt gebruiken, doe je het volgende:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Let op: hoe dichter bij 1.0, hoe gevarieerder de uitvoer.

- **Sampling hangt af van het model en de redeneerinstelling**. Deze voorbeelden gebruiken `gpt-6-luna` met redeneren uitgeschakeld. De `githubmodels-*` temperatuur-notebooks en het JavaScript-voorbeeld gebruiken Chat Completions, dus stellen ze `reasoning_effort="none"` en `max_completion_tokens` in. Behoud die instelling wanneer je temperaturen vergelijkt. Oudere `gpt-5-mini` voorbeelden ondersteunden deze samplingregelaars niet, en de vorige gehoste Llama-keuze wordt uitgefaseerd vóór onze beoordelingsdeadline. Gebruik het volgende voor een model dat met redeneren ingeschakeld draait:
  - **Prompt engineering** - duidelijke instructies, voorbeelden en gestructureerde uitvoer (zie les [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) vervangen het werk dat samplingregelaars deden.
  - **Redeneerinstellingen** - parameters zoals de redeneerinspanning/en de uitvoerigheid bepalen de afweging tussen de diepgang van het redeneren, de latentie en de kosten.

  Raadpleeg de [GPT-6-richtlijnen voor parameters](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) en [ondersteuning voor redeneren in Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) voordat je van model wisselt. Een model dat kan redeneren, accepteert niet automatisch samplingregelaars. Een kleine tokenlimiet is ook inclusief redeneertokens. Daarom schakelen deze korte oefeningen redeneren uit, zodat er ruimte overblijft voor zichtbare uitvoer.

## Opdracht

Voor deze opdracht kun je zelf kiezen wat je bouwt.

Hier zijn enkele suggesties:

- Pas de app voor het genereren van recepten verder aan. Speel met temperatuurwaarden en prompts om te zien wat je kunt bedenken.
- Bouw een ‘studiebuddy’. Deze app moet vragen over een onderwerp kunnen beantwoorden, bijvoorbeeld Python. Je kunt prompts gebruiken zoals ‘Wat is een bepaald onderwerp in Python?’ of een prompt die vraagt om code voor een bepaald onderwerp te tonen.
- Geschieden bot: breng geschiedenis tot leven door de bot de rol van een bepaalde historische figuur te laten spelen en hem vragen te stellen over diens leven en tijd.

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

### Geschieden bot

Hier zijn enkele prompts die je kunt gebruiken:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Kennistest

Wat doet het concept temperatuur?

1. Het bepaalt hoe willekeurig de uitvoer is.
1. Het bepaalt hoe lang het antwoord is.
1. Het bepaalt hoeveel tokens worden gebruikt.

## 🚀 Uitdaging

Probeer tijdens het werken aan de opdracht de temperatuur te variëren. Stel deze in op 0, 0.5 en 1. Onthoud dat 0 de minste variatie geeft en 1 de meeste. Welke waarde werkt het beste voor jouw app?

## Goed gedaan! Ga verder met leren

Bekijk na het voltooien van deze les onze [collectie Generatieve AI leren](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) om je kennis van Generatieve AI verder uit te breiden!

Ga naar les 7, waar we gaan kijken hoe je [chatapplicaties bouwt](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->