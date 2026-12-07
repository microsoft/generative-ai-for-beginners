# Skapa textgenereringsprogram

[![Skapa textgenereringsprogram](../../../translated_images/sv/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

Hittills i den här kursplanen har du sett att det finns grundläggande begrepp som prompter och till och med en hel disciplin som kallas ”prompt engineering”. Många verktyg som du kan interagera med, som ChatGPT, Office 365, Microsoft Power Platform med flera, låter dig använda prompter för att utföra olika uppgifter.

Om du vill lägga till en sådan upplevelse i en app behöver du förstå begrepp som prompter och kompletteringar och välja ett bibliotek att arbeta med. Det är precis vad du får lära dig i det här kapitlet.

## Introduktion

I det här kapitlet kommer du att:

- Lära dig mer om biblioteket openai och dess grundläggande begrepp.
- Skapa ett textgenereringsprogram med openai.
- Förstå hur du använder begrepp som prompt, temperatur och token för att skapa ett textgenereringsprogram.

## Lärandemål

När du har slutfört den här lektionen kan du:

- Förklara vad ett textgenereringsprogram är.
- Skapa ett textgenereringsprogram med openai.
- Konfigurera programmet så att det använder fler eller färre token och även ändra temperaturen för att variera resultatet.

## Vad är ett textgenereringsprogram?

Vanligtvis har ett program någon form av gränssnitt, till exempel:

- Kommandobaserat. Konsolprogram är typiska program där du skriver ett kommando och programmet utför en uppgift. Exempelvis är `git` ett kommandobaserat program.
- Användargränssnitt (UI). Vissa program har grafiska användargränssnitt (GUI) där du klickar på knappar, skriver in text, väljer alternativ med mera.

### Konsol- och UI-program är begränsade

Jämför det med ett kommandobaserat program där du skriver ett kommando:

- **Det är begränsat**. Du kan inte skriva vilket kommando som helst, utan bara de kommandon som programmet stöder.
- **Språkspecifikt**. Vissa program stöder många språk, men som standard är programmet byggt för ett visst språk, även om du kan lägga till stöd för fler språk.

### Fördelar med textgenereringsprogram

Så vad skiljer ett textgenereringsprogram från andra program?

Med ett textgenereringsprogram har du större flexibilitet. Du är inte begränsad till en uppsättning kommandon eller ett visst inmatningsspråk. I stället kan du använda naturligt språk för att interagera med programmet. En annan fördel är att du redan interagerar med en datakälla som har tränats på en enorm informationsmängd, medan ett traditionellt program kan vara begränsat till innehållet i en databas.

### Vad kan jag skapa med ett textgenereringsprogram?

Det finns mycket du kan skapa. Till exempel:

- **En chatbot**. En chatbot som besvarar frågor om ämnen som ditt företag och dess produkter kan passa bra.
- **Hjälpreda**. LLM:er är utmärkta på sådant som att sammanfatta text, få fram insikter ur text och skapa text, till exempel meritförteckningar.
- **Kodassistent**. Beroende på vilken språkmodell du använder kan du skapa en kodassistent som hjälper dig att skriva kod. Du kan till exempel använda en produkt som GitHub Copilot eller ChatGPT för att få hjälp med att skriva kod.

## Hur kommer jag igång?

Du behöver hitta ett sätt att integrera med en LLM, vilket vanligtvis innebär att använda någon av följande två metoder:

- Använd ett API. Här skapar du webbförfrågningar med din prompt och får tillbaka genererad text.
- Använd ett bibliotek. Bibliotek kapslar in API-anropen och gör dem enklare att använda.

## Bibliotek/SDK:er

Det finns några välkända bibliotek för att arbeta med LLM:er, till exempel:

- **openai**. Det här biblioteket gör det enkelt att ansluta till din modell och skicka in prompter.

Det finns också bibliotek på en högre abstraktionsnivå, till exempel:

- **Langchain**. Langchain är välkänt och stöder Python.
- **Semantic Kernel**. Semantic Kernel är ett bibliotek från Microsoft som stöder språken C#, Python och Java.

## Första programmet med openai

Nu ska vi se hur vi kan skapa vårt första program, vilka bibliotek vi behöver, hur mycket arbete som krävs och så vidare.

### Installera openai

Det finns många bibliotek för att interagera med OpenAI eller Azure OpenAI. Det går också att använda flera olika programmeringsspråk, till exempel C#, Python, JavaScript och Java. Vi har valt att använda Python-biblioteket `openai`, så vi använder `pip` för att installera det.

```bash
pip install openai
```

### Skapa en resurs

Du behöver utföra följande steg:

- Skapa ett konto på Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Få åtkomst till Azure OpenAI. Gå till [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) och begär åtkomst.

  > [!NOTE]
  > När detta skrivs måste du ansöka om åtkomst till Azure OpenAI.

- Installera Python <https://www.python.org/>
- Skapa en Azure OpenAI Service-resurs. Läs den här guiden om hur du [skapar en resurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Hitta API-nyckeln och slutpunkten

Nu behöver du ange för biblioteket `openai` vilken API-nyckel som ska användas. Om du vill hitta API-nyckeln går du till avsnittet ”Keys and Endpoint” i din Azure OpenAI-resurs och kopierar värdet för ”Key 1”.

![Resursfönstret Keys and Endpoint i Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

När du har kopierat den här informationen kan vi tala om för biblioteken att använda den.

> [!NOTE]
> Det är en bra idé att hålla API-nyckeln åtskild från koden. Det kan du göra med hjälp av miljövariabler.
>
> - Ange miljövariabeln `OPENAI_API_KEY` till din API-nyckel.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurera Azure

Om du använder Azure OpenAI (som nu ingår i Microsoft Foundry) gör du så här för att konfigurera det. Vi använder standardklienten `OpenAI` riktad mot slutpunkten `/openai/v1/` för Azure OpenAI. Den fungerar med Responses API och kräver ingen `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ovan ställer vi in följande:

- `api_key` är din API-nyckel, som du hittar i Azure Portal eller Microsoft Foundry-portalen.
- `base_url` är din Foundry-resursslutpunkt med `/openai/v1/` tillagt. Den stabila v1-slutpunkten fungerar med både OpenAI och Azure OpenAI utan hantering av `api_version`.

> [!NOTE] > `os.environ` läser miljövariabler. Du kan använda den för att läsa miljövariabler som `AZURE_OPENAI_API_KEY` och `AZURE_OPENAI_ENDPOINT`. Ange dessa miljövariabler i terminalen eller med hjälp av ett bibliotek som `dotenv`.

## Generera text

Så här genererar du text: använd Responses API via metoden `responses.create`. Här är ett exempel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

I koden ovan skapar vi ett svar och skickar med den modell vi vill använda samt prompten. Sedan skriver vi ut den genererade texten via `response.output_text`.

### Flerturnskonversationer

Responses API passar bra för både textgenerering med en enda tur och chatbottar med flera turer – du anger en lista med meddelanden i `input` för att bygga upp en konversation:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Mer om den här funktionen i ett kommande kapitel.

## Övning – ditt första textgenereringsprogram

Nu när vi har lärt oss att konfigurera openai är det dags att skapa ditt första textgenereringsprogram. Följ dessa steg för att skapa programmet:

1. Skapa en virtuell miljö och installera openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Om du använder Windows skriver du `venv\Scripts\activate` i stället för `source venv/bin/activate`.

   > [!NOTE]
   > Hitta din Azure OpenAI-nyckel genom att gå till [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) och söka efter `Open AI`. Välj sedan `Open AI resource` och därefter `Keys and Endpoint`, och kopiera värdet `Key 1`.

1. Skapa en fil med namnet _app.py_ och lägg till följande kod:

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
   > Om du använder vanlig OpenAI (inte Azure) använder du `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (utan `base_url`) och anger ett modellnamn som `gpt-5-mini` i stället för ett distributionsnamn.

   Du bör se ett resultat som liknar följande:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Olika typer av prompter för olika ändamål

Nu har du sett hur man genererar text med hjälp av en prompt. Du har till och med ett program som körs och som du kan ändra och anpassa för att generera olika typer av text.

Prompter kan användas till alla möjliga uppgifter. Till exempel:

- **Generera en viss typ av text**. Du kan till exempel generera en dikt, frågor till ett quiz och så vidare.
- **Hitta information**. Du kan använda prompter för att söka efter information, som i följande exempel: ”Vad betyder CORS inom webbutveckling?”
- **Generera kod**. Du kan använda prompter för att generera kod, till exempel för att ta fram ett reguljärt uttryck som används för att validera e-postadresser. Eller varför inte generera ett helt program, som en webbapp?

## Ett mer praktiskt användningsfall: en receptgenerator

Föreställ dig att du har ingredienser hemma och vill laga något. Då behöver du ett recept. Du kan hitta recept med hjälp av en sökmotor, eller använda en LLM.

Du kan skriva en prompt så här:

> ”Visa mig 5 recept på en maträtt med följande ingredienser: kyckling, potatis och morötter. Lista alla ingredienser som används i varje recept”

Med prompten ovan kan du få ett svar som liknar:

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

Det här resultatet är utmärkt, nu vet jag vad jag ska laga. I det här läget skulle följande förbättringar kunna vara användbara:

- Filtrera bort ingredienser som jag inte tycker om eller är allergisk mot.
- Skapa en inköpslista om jag inte har alla ingredienser hemma.

För ovanstående fall kan vi lägga till en prompt:

> ”Ta bort recept med vitlök eftersom jag är allergisk och ersätt den med något annat. Skapa också en inköpslista för recepten, med hänsyn till att jag redan har kyckling, potatis och morötter hemma.”

Nu har du ett nytt resultat, nämligen:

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

Där har du dina fem recept utan vitlök, och du har också en inköpslista som tar hänsyn till det du redan har hemma.

## Övning – skapa en receptgenerator

Nu när vi har gått igenom ett scenario kan vi skriva kod som motsvarar det vi demonstrerade. Följ dessa steg:

1. Använd den befintliga filen _app.py_ som utgångspunkt
1. Leta upp variabeln `prompt` och ändra koden till följande:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Om du kör koden nu bör du se ett resultat som liknar:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > OBS! Din LLM är icke-deterministisk, så du kan få olika resultat varje gång du kör programmet.

   Nu ska vi se hur vi kan förbättra resultatet. För att förbättra det vill vi se till att koden är flexibel, så att ingredienserna och antalet recept kan justeras och ändras.

1. Låt oss ändra koden på följande sätt:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   När du testar koden kan resultatet se ut så här:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Förbättra genom att lägga till filter och inköpslista

Nu har vi ett fungerande program som kan skapa recept och är flexibelt eftersom det bygger på användarens indata, både när det gäller antalet recept och vilka ingredienser som används.

För att förbättra det ytterligare vill vi lägga till följande:

- **Filtrera bort ingredienser**. Vi vill kunna filtrera bort ingredienser som vi inte tycker om eller är allergiska mot. För att genomföra den här ändringen kan vi redigera den befintliga prompten och lägga till ett filtervillkor i slutet, så här:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ovan lägger vi till `{filter}` i slutet av prompten och hämtar även filtrets värde från användaren.

  Ett exempel på indata när du kör programmet kan nu se ut så här:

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

  Som du ser har alla recept med mjölk filtrerats bort. Men om du är laktosintolerant kanske du också vill filtrera bort recept med ost, så det är viktigt att vara tydlig.

- **Skapa en inköpslista**. Vi vill skapa en inköpslista som tar hänsyn till det vi redan har hemma.

  För den här funktionen kan vi antingen försöka lösa allt i en prompt eller dela upp det i två prompter. Vi ska prova det senare alternativet. Här föreslår vi att lägga till en prompt, men för att det ska fungera behöver vi lägga till resultatet från den första prompten som kontext till den andra prompten.

  Leta upp den del av koden som skriver ut resultatet från den första prompten och lägg till följande kod nedanför:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Observera följande:

  1. Vi skapar en ny prompt genom att lägga till resultatet från den första prompten i den nya prompten:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vi gör en ny förfrågan, men tar även hänsyn till antalet token vi begärde i den första prompten, så den här gången anger vi `max_output_tokens` till 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     När vi testar den här koden får vi följande resultat:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Förbättra konfigurationen

Det vi har hittills är kod som fungerar, men det finns några justeringar vi bör göra för att förbättra den ytterligare. Några saker vi bör göra är:

- **Separera hemligheter från kod**, till exempel API-nyckeln. Hemligheter hör inte hemma i kod och bör lagras på en säker plats. För att separera hemligheter från kod kan vi använda miljövariabler och bibliotek som `python-dotenv` för att läsa in dem från en fil. Så här skulle det kunna se ut i koden:

  1. Skapa en `.env`-fil med följande innehåll:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Observera att du för Azure OpenAI i Microsoft Foundry behöver ange följande miljövariabler i stället:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     I koden läser du in miljövariablerna så här:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Några ord om tokenlängd**. Vi bör fundera över hur många token vi behöver för att generera den text vi vill ha. Token kostar pengar, så när det är möjligt bör vi försöka vara sparsamma med antalet token vi använder. Kan vi till exempel formulera prompten så att vi kan använda färre token?

  Om du vill ändra antalet token kan du använda parametern `max_output_tokens`. Om du till exempel vill använda 100 token gör du så här:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Experimentera med temperatur**. Temperatur är något vi inte har nämnt hittills, men det är en viktig faktor för hur vårt program presterar. Ju högre temperaturvärde, desto mer slumpmässigt blir resultatet. Omvänt gäller att ju lägre temperaturvärde, desto mer förutsägbart blir resultatet. Fundera över om du vill ha variation i resultatet eller inte.

  Om du vill ändra temperaturen kan du använda parametern `temperature`. Om du till exempel vill använda temperaturen 0.5 gör du så här:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Observera att resultatet blir mer varierat ju närmare 1.0 värdet ligger.

- **Resonerande modeller använder inte `temperature`**. Det här är en viktig förändring under 2026. De aktuella modellerna på Microsoft Foundry som inte är utfasade är **resonerande modeller** (GPT-5-familjen, o-serien) – och de **stöder inte `temperature` eller `top_p`** (inte heller `max_tokens`; använd `max_output_tokens`). Om du skickar `temperature` till `gpt-5-mini` får du ett felmeddelande om att parametern inte stöds. Om du vill testa temperaturexemplet ovan kan du alltså använda en modell som fortfarande stöder samplingskontroller – till exempel en öppen **Llama**-modell som `Llama-3.3-70B-Instruct` från [Microsoft Foundrys modellkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), anropad via Foundry Models / Azure AI Inference-slutpunkten (på samma sätt som i `githubmodels-*`-exemplen). För resonerande modeller som GPT-5 styr du resultatet på andra sätt:
  - **Prompt engineering** – tydliga instruktioner, exempel och strukturerat resultat (se lektion [04 – Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) gör det jobb som samplingsinställningarna tidigare gjorde.
  - **Resoneringskontroller** – parametrar som resonemangets djup/utförlighet väger av resonemangets djup mot svarstid och kostnad.

Kort sagt: `temperature`/`top_p` fungerar fortfarande med många modeller (Llama, Mistral, Phi och GPT-4.x-familjen – även om GPT-4.x håller på att fasas ut), men utvecklingen går mot prompt engineering och resoneringskontroller för resonerande modeller som GPT-5.

## Uppgift

För den här uppgiften kan du välja vad du vill bygga.

Här är några förslag:

- Justera appen som genererar recept för att förbättra den ytterligare. Testa olika temperaturvärden och prompter för att se vad du kan åstadkomma.
- Bygg en ”studiekompis”. Den här appen ska kunna svara på frågor om ett ämne, till exempel Python. Du kan ha prompter som ”Vad är ett visst ämne i Python?” eller en prompt som säger ”visa mig kod för ett visst ämne” och så vidare.
- Historiebot: ge historien liv genom att instruera boten att spela en viss historisk person och ställa frågor om personens liv och samtid.

## Lösning

### Studiekompis

Nedan finns en startprompt. Se hur du kan använda den och anpassa den efter eget tycke.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Historiebot

Här är några prompter du kan använda:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Kunskapskontroll

Vad gör begreppet temperatur?

1. Den styr hur slumpmässigt resultatet är.
1. Den styr hur långt svaret är.
1. Den styr hur många token som används.

## 🚀 Utmaning

När du arbetar med uppgiften kan du prova olika temperaturer, till exempel 0, 0.5 och 1. Kom ihåg att 0 ger minst variation och 1 ger mest. Vilket värde fungerar bäst för din app?

## Bra jobbat! Fortsätt lära dig

När du har slutfört den här lektionen kan du besöka vår [samling med utbildningsmaterial om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta fördjupa dina kunskaper om generativ AI!

Gå vidare till lektion 7, där vi tittar på hur man kan [bygga chattapplikationer](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->