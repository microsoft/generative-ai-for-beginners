# Bygga applikationer för textgenerering

[![Bygga applikationer för textgenerering](../../../translated_images/sv/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klicka på bilden ovan för att se videon till den här lektionen)_

Hittills i kursen har du sett att det finns grundläggande begrepp som promptar och till och med en hel disciplin som kallas ”prompt engineering”. Många verktyg som du kan använda, till exempel ChatGPT, Office 365 och Microsoft Power Platform, låter dig använda promptar för att åstadkomma något.

För att lägga till en sådan funktion i en app behöver du förstå begrepp som promptar och completions samt välja ett bibliotek att arbeta med. Det är precis vad du kommer att lära dig i det här kapitlet.

## Introduktion

I det här kapitlet kommer du att:

- Lära dig om biblioteket openai och dess grundläggande begrepp.
- Bygga en textgenereringsapp med openai.
- Förstå hur du använder begrepp som prompt, temperatur och token för att bygga en textgenereringsapp.

## Lärandemål

Efter den här lektionen kommer du att kunna:

- Förklara vad en textgenereringsapp är.
- Bygga en textgenereringsapp med openai.
- Konfigurera din app så att den använder fler eller färre token och ändra temperaturen för att få varierade resultat.

## Vad är en textgenereringsapp?

När du bygger en app har den vanligtvis någon form av gränssnitt, till exempel:

- Kommandobaserat. Konsolappar är typiska exempel på appar där du skriver ett kommando och appen utför en uppgift. Till exempel är `git` en kommandobaserad app.
- Användargränssnitt (UI). Vissa appar har grafiska användargränssnitt (GUI) där du klickar på knappar, skriver in text, väljer alternativ med mera.

### Konsolappar och appar med användargränssnitt är begränsade

Jämför med en kommandobaserad app där du skriver ett kommando:

- **Den är begränsad**. Du kan inte skriva vilket kommando som helst, utan bara de kommandon som appen stöder.
- **Språkspecifik**. Vissa appar stöder många språk, men appen är från början byggd för ett visst språk, även om du kan lägga till stöd för fler språk.

### Fördelar med textgenereringsappar

Så vad skiljer en textgenereringsapp från andra appar?

I en textgenereringsapp har du större flexibilitet och är inte begränsad till en uppsättning kommandon eller ett visst inmatningsspråk. I stället kan du använda naturligt språk för att interagera med appen. En annan fördel är att du interagerar med en datakälla som har tränats på en omfattande informationsmängd, medan en traditionell app kan vara begränsad till innehållet i en databas.

### Vad kan jag bygga med en textgenereringsapp?

Det finns mycket du kan bygga. Till exempel:

- **En chattbot**. En chattbot som svarar på frågor om exempelvis ditt företag och dess produkter kan vara ett bra användningsområde.
- **Hjälpreda**. LLM:er är bra på att sammanfatta text, utvinna insikter ur text, skapa texter som meritförteckningar med mera.
- **Kodassistent**. Beroende på vilken språkmodell du använder kan du bygga en kodassistent som hjälper dig att skriva kod. Du kan till exempel använda en produkt som GitHub Copilot eller ChatGPT för att få hjälp med att skriva kod.

## Hur kommer jag igång?

Du behöver hitta ett sätt att integrera med en LLM, vilket vanligtvis innebär något av följande två tillvägagångssätt:

- Använd ett API. Då skapar du webbförfrågningar med din prompt och får genererad text tillbaka.
- Använd ett bibliotek. Bibliotek hjälper till att kapsla in API-anropen och göra dem enklare att använda.

För Microsoft Foundry, följ anvisningarna för [konfiguration av leverantör och livscykel](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
före driftsättning. Det [fristående Python-receptexemplet](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
stöder antingen en tillåten resursnyckel eller [nyckellös autentisering med Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Ändringen av autentiseringsmetod gäller endast detta skript; notebook-filerna och
TypeScript-exemplen behåller sin dokumenterade nyckelbaserade konfiguration.

## Bibliotek/SDK:er

Det finns flera välkända bibliotek för att arbeta med LLM:er, till exempel:

- **openai**, det här biblioteket gör det enkelt att ansluta till din modell och skicka promptar.

Det finns också bibliotek som arbetar på en högre nivå, till exempel:

- **Langchain**. Langchain är välkänt och stöder Python.
- **Semantic Kernel**. Semantic Kernel är ett bibliotek från Microsoft som stöder språken C#, Python och Java.

## Första appen med openai

Låt oss se hur vi kan bygga vår första app, vilka bibliotek vi behöver, hur mycket som krävs och så vidare.

### Installera openai

Det finns många bibliotek för att interagera med OpenAI eller Azure OpenAI. Det går också att använda många programmeringsspråk, till exempel C#, Python, JavaScript, Java med flera. Vi har valt att använda `openai` Python-biblioteket, så vi använder `pip` för att installera det.

```bash
pip install openai
```

### Skapa en resurs

Du behöver utföra följande steg:

- Skapa ett konto i Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Skaffa åtkomst till Azure OpenAI. Gå till [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) och begär åtkomst.

  > [!NOTE]
  > När detta skrivs behöver du ansöka om åtkomst till Azure OpenAI.

- Installera Python <https://www.python.org/>
- Skapa en Azure OpenAI Service-resurs. Se den här guiden för hur du [skapar en resurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Hitta API-nyckeln och slutpunkten

Nu behöver du tala om för ditt `openai` bibliotek vilken API-nyckel som ska användas. För att hitta din API-nyckel går du till avsnittet ”Keys and Endpoint” för din Azure OpenAI-resurs och kopierar värdet för ”Key 1”.

![Resursvyn Keys and Endpoint i Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nu när du har kopierat informationen ska vi tala om för biblioteken att använda den.

> [!NOTE]
> Det är bra att hålla API-nyckeln åtskild från koden. Det kan du göra med hjälp av miljövariabler.
>
> - Sätt miljövariabeln `OPENAI_API_KEY` till din API-nyckel.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurera Azure

Om du använder Azure OpenAI (som nu ingår i Microsoft Foundry)kan du konfigurera det så här. Vi använder standardklienten `OpenAI` riktad mot Azure OpenAI-slutpunkten `/openai/v1/` som fungerar med Responses API och inte behöver `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ovan ställer vi in följande:

- `api_key`, detta är din API-nyckel som du hittar i Azure Portal eller Microsoft Foundry-portalen.
- `base_url`, detta är slutpunkten för din Foundry-resurs med `/openai/v1/` tillagt. Den stabila v1-slutpunkten fungerar med både OpenAI och Azure OpenAI utan hantering av `api_version` .

> [!NOTE] > `os.environ` läser miljövariabler. Du kan använda det för att läsa miljövariabler som `AZURE_OPENAI_API_KEY` och `AZURE_OPENAI_ENDPOINT`. Ställ in dessa miljövariabler i terminalen eller med hjälp av ett bibliotek som `dotenv`.

## Generera text

För att generera text använder du Responses API via metoden `responses.create` . Här är ett exempel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

I koden ovan skapar vi ett svar och skickar in den modell vi vill använda och prompten. Sedan skriver vi ut den genererade texten via `response.output_text`.

### Konversationer med flera turer

Responses API lämpar sig väl för både textgenerering i en enda tur och chattbottar med flera turer – du skickar en lista med meddelanden i `input` för att bygga upp en konversation:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Mer om den här funktionen i ett kommande kapitel.

## Övning – din första textgenereringsapp

Nu när vi har lärt oss att installera och konfigurera openai är det dags att bygga din första textgenereringsapp. Följ dessa steg för att bygga appen:

1. Skapa en virtuell miljö och installera openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Om du använder Windows skriver du `venv\Scripts\activate` i stället för `source venv/bin/activate`.

   > [!NOTE]
   > Hitta din Azure OpenAI-nyckel genom att gå till [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) och söka efter `Open AI` och välj `Open AI resource` och välj sedan `Keys and Endpoint` och kopiera värdet för `Key 1` .

1. Skapa en _app.py_ -fil och ge den följande kod:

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
   > Om du använder OpenAI direkt (inte Azure)använder du `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (utan `base_url`) och anger ett modellnamn som `gpt-6-luna` i stället för ett distributionsnamn. Läs [den leverantörsspecifika livscykelöversikten](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure och OpenAI direkt har olika tidsplaner.

   Du bör se ett resultat som liknar följande:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Olika typer av promptar för olika ändamål

Nu har du sett hur du genererar text med hjälp av en prompt. Du har till och med ett fungerande program som du kan modifiera och ändra för att generera olika typer av text.

Promptar kan användas för alla möjliga uppgifter. Till exempel:

- **Generera en viss typ av text**. Du kan till exempel generera en dikt, frågor till ett frågesport eller liknande.
- **Söka efter information**. Du kan använda promptar för att söka efter information, till exempel: ”Vad betyder CORS inom webbutveckling?”
- **Generera kod**. Du kan använda promptar för att generera kod, till exempel för att utveckla ett reguljärt uttryck som validerar e-postadresser. Eller varför inte generera ett helt program, som en webbapp?

## Ett mer praktiskt användningsfall: en receptgenerator

Tänk dig att du har ingredienser hemma och vill laga något. Då behöver du ett recept. Ett sätt att hitta recept är att använda en sökmotor, men du kan också använda en LLM.

Du skulle kunna skriva en prompt så här:

> ”Visa mig 5 recept på en rätt med följande ingredienser: kyckling, potatis och morötter. Lista alla ingredienser som används för varje recept.”

Med prompten ovan kan du få ett svar som liknar detta:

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

Det här resultatet är bra, nu vet jag vad jag ska laga. Förbättringar som skulle kunna vara användbara är:

- Filtrera bort ingredienser som jag inte tycker om eller är allergisk mot.
- Skapa en inköpslista om jag inte har alla ingredienser hemma.

För fallen ovan lägger vi till ytterligare en prompt:

> ”Ta bort recept med vitlök eftersom jag är allergisk och ersätt den med något annat. Skapa också en inköpslista för recepten och ta hänsyn till att jag redan har kyckling, potatis och morötter hemma.”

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

Där har du dina fem recept, utan vitlök, och du har också en inköpslista som tar hänsyn till vad du redan har hemma.

## Övning – bygg en receptgenerator

Nu när vi har gått igenom ett scenario ska vi skriva kod som motsvarar det. Följ dessa steg:

1. Använd den befintliga filen _app.py_ som utgångspunkt
1. Hitta variabeln `prompt` och ändra dess kod till följande:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Om du nu kör koden bör du se ett resultat som liknar detta:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > OBS! Din LLM är icke-deterministisk, så du kan få olika resultat varje gång du kör programmet.

   Bra, låt oss se hur vi kan förbättra det. Vi vill göra koden flexibel så att ingredienserna och antalet recept kan anpassas och ändras.

1. Låt oss ändra koden på följande sätt:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   En provkörning av koden skulle kunna se ut så här:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Förbättra genom att lägga till filter och inköpslista

Vi har nu en fungerande app som kan skapa recept, och den är flexibel eftersom den bygger på användarens inmatning av både antalet recept och de ingredienser som används.

För att förbättra den ytterligare vill vi lägga till följande:

- **Filtrera bort ingredienser**. Vi vill kunna filtrera bort ingredienser som vi inte tycker om eller är allergiska mot. För att göra det kan vi redigera vår befintliga prompt och lägga till ett filtervillkor i slutet av den så här:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ovan lägger vi till `{filter}` i slutet av prompten och hämtar också filtervärdet från användaren.

  Ett exempel på inmatning när programmet körs kan nu se ut så här:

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

- **Skapa en inköpslista**. Vi vill skapa en inköpslista som tar hänsyn till vad vi redan har hemma.

  För den här funktionen kan vi antingen försöka lösa allt i en prompt eller dela upp det i två promptar. Låt oss prova det senare. Vi föreslår att lägga till ytterligare en prompt, men för att det ska fungera behöver vi lägga till resultatet från den första prompten som kontext till den andra.

  Hitta den del av koden som skriver ut resultatet från den första prompten och lägg till följande kod nedanför:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Observera följande:

  1. Vi skapar en ny prompt genom att lägga till resultatet från den första prompten i den nya prompten:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vi gör en ny begäran, men tar också hänsyn till antalet token vi bad om i den första prompten, så den här gången säger vi att `max_output_tokens` är 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     När vi testar koden får vi följande utdata:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Förbättra din konfiguration

Hittills har vi kod som fungerar, men det finns några justeringar vi bör göra för att förbättra den ytterligare:

- **Separera hemligheter från kod**, till exempel API-nyckeln. Hemligheter hör inte hemma i kod och bör lagras på en säker plats. För att separera hemligheter från kod kan vi använda miljövariabler och bibliotek som `python-dotenv` för att läsa in dem från en fil. Så här kan det se ut i kod:

  1. Skapa en `.env` fil med följande innehåll:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Observera att du för Azure OpenAI i Microsoft Foundry behöver ställa in följande miljövariabler i stället:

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

- **Några ord om antal token**. Vi bör fundera på hur många token som behövs för att generera den text vi vill ha. Token kostar pengar, så vi bör försöka vara sparsamma med antalet där det är möjligt. Kan vi till exempel formulera prompten så att vi kan använda färre token?

  För att ändra antalet token som används kan du använda parametern `max_output_tokens` . Om du till exempel vill använda 100 token gör du så här:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimentera med temperatur**. Temperatur är något vi inte har nämnt hittills, men den är viktig för hur programmet fungerar. Ju högre temperaturvärdet är, desto mer slumpmässiga blir utdata. Omvänt blir utdata mer förutsägbara ju lägre temperaturvärdet är. Fundera på om du vill ha variation i dina utdata eller inte.

  För att ändra temperaturen kan du använda parametern `temperature` . Om du till exempel vill använda temperaturen 0,5 gör du så här:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Observera att ju närmare 1,0 temperaturen är, desto mer varierade blir utdata.

- **Sampling beror på modellen och resonemangsinställningen**. Dessa exempel använder `gpt-6-luna` med resonemang inaktiverat. Temperaturanteckningsböckerna `githubmodels-*` och JavaScript-exemplet använder Chat Completions och ställer därför in `reasoning_effort="none"` och `max_completion_tokens` i stället. Behåll den inställningen när du jämför temperaturer. Äldre `gpt-5-mini` -exempel hade inte stöd för dessa samplingkontroller, och det tidigare värdbaserade Llama-alternativet tas ur bruk före vår granskningsgräns. För en modell som körs med resonemang aktiverat, använd:
  - **Promptutformning** – tydliga instruktioner, exempel och strukturerade utdata (se lektion [04 - Promptutformning](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) gör det arbete som samplinginställningarna tidigare gjorde.
  - **Resonemangskontroller** – parametrar som reasoning effort/verbosity väger resonemangets djup mot svarstid och kostnad.

  Läs [parametervägledningen för GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) och [informationen om resonemangsstöd i Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) innan du byter modell. En modell med resonemangsförmåga accepterar inte automatiskt samplingkontroller. En låg tokengräns omfattar också resonemangstoken, så i dessa korta övningar inaktiveras resonemang för att lämna utrymme för synliga utdata.

## Uppgift

I den här uppgiften får du välja vad du vill bygga.

Här är några förslag:

- Justera receptgeneratorn för att förbättra den ytterligare. Prova olika temperaturvärden och promptar för att se vad du kan få fram.
- Bygg en studiekompis. Appen ska kunna svara på frågor om ett ämne, till exempel Python. Du kan ha promptar som ”Vad är ett visst ämne i Python?” eller en prompt som ber appen visa kod för ett visst ämne.
- Historiebott: gör historien levande genom att instruera botten att spela en viss historisk person och ställa frågor om personens liv och samtid.

## Lösning

### Studiekompis

Nedan finns en startprompt. Se hur du kan använda och anpassa den efter dina önskemål.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Historiebott

Här är några promptar som du kan använda:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Kunskapskontroll

Vad gör begreppet temperatur?

1. Det styr hur slumpmässiga utdata är.
1. Det styr hur stort svaret är.
1. Det styr hur många token som används.

## 🚀 Utmaning

När du arbetar med uppgiften, prova att variera temperaturen genom att ställa in den på 0, 0,5 och 1. Kom ihåg att 0 ger minst variation och 1 ger mest. Vilket värde fungerar bäst för din app?

## Bra jobbat! Fortsätt lära dig

När du har avslutat den här lektionen kan du ta en titt på vår [lärresurssamling om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) för att fortsätta utveckla dina kunskaper om generativ AI!

Gå vidare till lektion 7 där vi tittar på hur man [bygger chattapplikationer](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->