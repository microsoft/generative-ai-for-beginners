# Bygning af tekstgenereringsapplikationer

[![Bygning af tekstgenereringsapplikationer](../../../translated_images/da/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

Som du har set indtil nu i dette pensum, findes der grundlæggende begreber som prompts og endda en hel disciplin, der kaldes "prompt engineering". Mange værktøjer, du kan bruge, såsom ChatGPT, Office 365, Microsoft Power Platform og flere, understøtter brugen af prompts til at få noget gjort.

Hvis du vil tilføje en sådan oplevelse til en app, skal du forstå begreber som prompts og completions samt vælge et bibliotek at arbejde med. Det er præcis det, du lærer i dette kapitel.

## Introduktion

I dette kapitel vil du:

- Lære om openai-biblioteket og dets grundlæggende begreber.
- Bygge en tekstgenereringsapp ved hjælp af openai.
- Forstå, hvordan du bruger begreber som prompt, temperatur og tokens til at bygge en tekstgenereringsapp.

## Læringsmål

Når du er færdig med denne lektion, vil du kunne:

- Forklare, hvad en tekstgenereringsapp er.
- Bygge en tekstgenereringsapp ved hjælp af openai.
- Konfigurere din app til at bruge flere eller færre tokens og også ændre temperaturen for at få varierede resultater.

## Hvad er en tekstgenereringsapp?

Når du normalt bygger en app, har den en eller anden form for grænseflade, såsom følgende:

- Kommandobaseret. Konsolapps er typiske apps, hvor du skriver en kommando, som udfører en opgave. For eksempel er `git` en kommandobaseret app.
- Brugergrænseflade (UI). Nogle apps har grafiske brugergrænseflader (GUI'er), hvor du klikker på knapper, indtaster tekst, vælger indstillinger og meget mere.

### Konsol- og UI-apps er begrænsede

Sammenlign det med en kommandobaseret app, hvor du skriver en kommando:

- **Den er begrænset**. Du kan ikke bare skrive en hvilken som helst kommando, kun dem, som appen understøtter.
- **Sprogspecifik**. Nogle apps understøtter mange sprog, men som standard er appen bygget til et bestemt sprog, selvom du kan tilføje understøttelse af flere sprog.

### Fordele ved tekstgenereringsapps

Så hvordan adskiller en tekstgenereringsapp sig?

I en tekstgenereringsapp har du større fleksibilitet; du er ikke begrænset til et sæt kommandoer eller et bestemt input-sprog. I stedet kan du bruge naturligt sprog til at interagere med appen. En anden fordel er, at du allerede interagerer med en datakilde, der er blevet trænet på et omfattende informationskorpus, hvorimod en traditionel app kan være begrænset til det, der findes i en database.

### Hvad kan jeg bygge med en tekstgenereringsapp?

Der er mange ting, du kan bygge. For eksempel:

- **En chatbot**. En chatbot, der besvarer spørgsmål om emner som din virksomhed og dens produkter, kan være et godt valg.
- **Hjælper**. LLM'er er gode til ting som at opsummere tekst, finde indsigter i tekst, producere tekst som CV'er og meget mere.
- **Kodeassistent**. Afhængigt af den sprogmodel, du bruger, kan du bygge en kodeassistent, der hjælper dig med at skrive kode. Du kan for eksempel bruge et produkt som GitHub Copilot såvel som ChatGPT til at hjælpe dig med at skrive kode.

## Hvordan kommer jeg i gang?

Du skal finde en måde at integrere med en LLM på, hvilket normalt indebærer følgende to tilgange:

- Brug et API. Her opretter du webanmodninger med din prompt og får genereret tekst tilbage.
- Brug et bibliotek. Biblioteker hjælper med at indkapsle API-kaldene og gør dem nemmere at bruge.

## Biblioteker/SDK'er

Der er nogle velkendte biblioteker til at arbejde med LLM'er, såsom:

- **openai**, dette bibliotek gør det nemt at oprette forbindelse til din model og sende prompts.

Der findes også biblioteker, der arbejder på et højere niveau, såsom:

- **Langchain**. Langchain er velkendt og understøtter Python.
- **Semantic Kernel**. Semantic Kernel er et bibliotek fra Microsoft, der understøtter sprogene C#, Python og Java.

## Første app med openai

Lad os se, hvordan vi kan bygge vores første app, hvilke biblioteker vi har brug for, hvor meget der kræves og så videre.

### Installer openai

Der findes mange biblioteker til at interagere med OpenAI eller Azure OpenAI. Det er også muligt at bruge adskillige programmeringssprog, såsom C#, Python, JavaScript, Java og flere. Vi har valgt at bruge Python-biblioteket `openai`, så vi bruger `pip` til at installere det.

```bash
pip install openai
```

### Opret en ressource

Du skal udføre følgende trin:

- Opret en konto på Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Få adgang til Azure OpenAI. Gå til [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) og anmod om adgang.

  > [!NOTE]
  > På tidspunktet for skrivningen skal du ansøge om adgang til Azure OpenAI.

- Installer Python <https://www.python.org/>
- Opret en Azure OpenAI Service-ressource. Se denne vejledning for at [oprette en ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Find API-nøgle og slutpunkt

På dette tidspunkt skal du fortælle dit `openai`-bibliotek, hvilken API-nøgle det skal bruge. Du kan finde din API-nøgle ved at gå til sektionen "Nøgler og slutpunkt" i din Azure OpenAI-ressource og kopiere værdien for "Nøgle 1".

![Ressourcebladet Nøgler og slutpunkt i Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nu hvor du har kopieret disse oplysninger, kan vi instruere bibliotekerne i at bruge dem.

> [!NOTE]
> Det er en god idé at holde din API-nøgle adskilt fra din kode. Det kan du gøre ved at bruge miljøvariabler.
>
> - Indstil miljøvariablen `OPENAI_API_KEY` til din API-nøgle.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurer Azure

Hvis du bruger Azure OpenAI (nu en del af Microsoft Foundry), kan du konfigurere det sådan her. Vi bruger standardklienten `OpenAI`, der er rettet mod Azure OpenAI-`/openai/v1/`-slutpunktet, som fungerer med Responses API og ikke kræver `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ovenfor indstiller vi følgende:

- `api_key`, dette er din API-nøgle, som du finder i Azure Portal eller Microsoft Foundry-portalen.
- `base_url`, dette er dit Foundry-ressourceslutpunkt med `/openai/v1/` tilføjet. Det stabile v1-slutpunkt fungerer på tværs af OpenAI og Azure OpenAI uden administration af `api_version`.

> [!NOTE] > `os.environ` læser miljøvariabler. Du kan bruge den til at læse miljøvariabler som `AZURE_OPENAI_API_KEY` og `AZURE_OPENAI_ENDPOINT`. Indstil disse miljøvariabler i din terminal eller ved hjælp af et bibliotek som `dotenv`.

## Generer tekst

Måden at generere tekst på er at bruge Responses API via metoden `responses.create`. Her er et eksempel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

I koden ovenfor opretter vi et svar og angiver den model, vi vil bruge, samt prompten. Derefter udskriver vi den genererede tekst via `response.output_text`.

### Samtaler med flere ture

Responses API egner sig både til tekstgenerering med én tur og chatbots med flere ture - du angiver en liste med meddelelser i `input` for at opbygge en samtale:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Mere om denne funktionalitet i et kommende kapitel.

## Øvelse - din første tekstgenereringsapp

Nu hvor vi har lært at konfigurere openai, er det tid til at bygge din første tekstgenereringsapp. Følg disse trin for at bygge din app:

1. Opret et virtuelt miljø, og installer openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Hvis du bruger Windows, skal du skrive `venv\Scripts\activate` i stedet for `source venv/bin/activate`.

   > [!NOTE]
   > Find din Azure OpenAI-nøgle ved at gå til [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) og søge efter `Open AI`, vælge `Open AI resource` og derefter vælge `Keys and Endpoint` og kopiere værdien for `Key 1`.

1. Opret en _app.py_-fil, og giv den følgende kode:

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
   > Hvis du bruger almindelig OpenAI (ikke Azure), skal du bruge `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (uden `base_url`) og angive et modelnavn som `gpt-5-mini` i stedet for et deploymentnavn.

   Du bør se et output som følgende:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Forskellige typer prompts til forskellige formål

Nu har du set, hvordan man genererer tekst ved hjælp af en prompt. Du har endda et program, der kører, og som du kan ændre for at generere forskellige typer tekst.

Prompts kan bruges til alle slags opgaver. For eksempel:

- **Generer en teksttype**. Du kan for eksempel generere et digt, spørgsmål til en quiz osv.
- **Find oplysninger**. Du kan bruge prompts til at søge efter oplysninger, som i følgende eksempel: 'Hvad betyder CORS inden for webudvikling?'.
- **Generer kode**. Du kan bruge prompts til at generere kode, for eksempel til at udvikle et regulært udtryk, der bruges til at validere e-mailadresser, eller hvorfor ikke generere et helt program, såsom en webapp?

## Et mere praktisk anvendelsestilfælde: en opskriftsgenerator

Forestil dig, at du har ingredienser derhjemme og gerne vil lave noget mad. Til det skal du bruge en opskrift. Du kan finde opskrifter ved at bruge en søgemaskine, eller du kan bruge en LLM.

Du kunne skrive en prompt som denne:

> "Vis mig 5 opskrifter på en ret med følgende ingredienser: kylling, kartofler og gulerødder. Angiv alle ingredienserne i hver opskrift"

Med ovenstående prompt får du muligvis et svar i stil med:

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

Dette resultat er fantastisk; nu ved jeg, hvad jeg skal lave. På dette tidspunkt kunne følgende forbedringer være nyttige:

- Udelukke ingredienser, jeg ikke kan lide eller er allergisk over for.
- Lave en indkøbsliste, hvis jeg ikke har alle ingredienserne derhjemme.

Til ovenstående tilfælde kan vi tilføje en ekstra prompt:

> "Fjern venligst opskrifter med hvidløg, da jeg er allergisk, og erstat det med noget andet. Lav også en indkøbsliste til opskrifterne, hvor du tager højde for, at jeg allerede har kylling, kartofler og gulerødder derhjemme."

Nu har du et nyt resultat, nemlig:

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

Det er dine fem opskrifter uden hvidløg, og du har også en indkøbsliste, der tager højde for, hvad du allerede har derhjemme.

## Øvelse - byg en opskriftsgenerator

Nu hvor vi har gennemgået et scenarie, kan vi skrive kode, der svarer til det viste scenarie. Følg disse trin for at gøre det:

1. Brug den eksisterende _app.py_-fil som udgangspunkt
1. Find variablen `prompt`, og ændr dens kode til følgende:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Hvis du nu kører koden, bør du se et output, der ligner:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > BEMÆRK: Din LLM er ikke-deterministisk, så du får muligvis forskellige resultater, hver gang du kører programmet.

   Godt, lad os se, hvordan vi kan forbedre tingene. For at forbedre tingene vil vi sikre, at koden er fleksibel, så ingredienser og antal opskrifter kan ændres.

1. Lad os ændre koden på følgende måde:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   En testkørsel af koden kunne se sådan ud:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Forbedr med filter og indkøbsliste

Vi har nu en fungerende app, der kan generere opskrifter, og den er fleksibel, fordi den bygger på input fra brugeren, både hvad angår antallet af opskrifter og de anvendte ingredienser.

For at forbedre den yderligere vil vi tilføje følgende:

- **Filtrer ingredienser fra**. Vi vil kunne filtrere ingredienser fra, som vi ikke kan lide eller er allergiske over for. For at foretage denne ændring kan vi redigere vores eksisterende prompt og tilføje en filterbetingelse til sidst på denne måde:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ovenfor tilføjer vi `{filter}` til slutningen af prompten, og vi henter også filterværdien fra brugeren.

  Et eksempel på input, når programmet køres, kan nu se sådan ud:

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

  Som du kan se, er alle opskrifter med mælk blevet filtreret fra. Men hvis du er laktoseintolerant, vil du måske også filtrere opskrifter med ost fra, så det er nødvendigt at være tydelig.

- **Lav en indkøbsliste**. Vi vil lave en indkøbsliste, der tager højde for, hvad vi allerede har derhjemme.

  Til denne funktionalitet kan vi enten forsøge at løse alt i én prompt eller dele det op i to prompts. Lad os prøve den sidstnævnte tilgang. Her foreslår vi at tilføje en ekstra prompt, men for at det kan fungere, skal vi tilføje resultatet fra den første prompt som kontekst til den næste prompt.

  Find den del af koden, der udskriver resultatet fra den første prompt, og tilføj følgende kode nedenunder:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Bemærk følgende:

  1. Vi opretter en ny prompt ved at føje resultatet fra den første prompt til den nye prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vi sender en ny anmodning, men tager også højde for antallet af tokens, vi bad om i den første prompt, så denne gang siger vi, at `max_output_tokens` er 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Når vi prøvekører denne kode, får vi nu følgende output:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Forbedr din opsætning

Det, vi har indtil videre, er kode, der virker, men der er nogle justeringer, vi bør foretage for at forbedre tingene yderligere. Her er nogle ting, vi bør gøre:

- **Adskil hemmeligheder fra kode**, såsom API-nøglen. Hemmeligheder hører ikke hjemme i kode og bør opbevares et sikkert sted. For at adskille hemmeligheder fra kode kan vi bruge miljøvariabler og biblioteker som `python-dotenv` til at indlæse dem fra en fil. Sådan kan det se ud i kode:

  1. Opret en fil med navnet `.env` med følgende indhold:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Bemærk, at du for Azure OpenAI i Microsoft Foundry i stedet skal angive følgende miljøvariabler:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     I kode kan du indlæse miljøvariablerne sådan her:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Et ord om tokenlængde**. Vi bør overveje, hvor mange tokens vi skal bruge for at generere den tekst, vi ønsker. Tokens koster penge, så vi bør så vidt muligt forsøge at bruge så få tokens som muligt. Kan vi for eksempel formulere prompten, så vi kan bruge færre tokens?

  For at ændre antallet af tokens kan du bruge parameteren `max_output_tokens`. Hvis du for eksempel vil bruge 100 tokens, skal du gøre sådan:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Eksperimentér med temperature**. Temperature er noget, vi ikke har nævnt indtil nu, men det er vigtigt for, hvordan vores program fungerer. Jo højere temperature-værdi, desto mere tilfældigt bliver outputtet. Omvendt bliver outputtet mere forudsigeligt, jo lavere temperature-værdien er. Overvej, om du ønsker variation i dit output eller ej.

  Du kan ændre temperature ved at bruge parameteren `temperature`. Hvis du for eksempel vil bruge en temperature på 0.5, skal du gøre sådan:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Bemærk, at outputtet varierer mere, jo tættere værdien er på 1.0.

- **Reasoning-modeller bruger ikke `temperature`**. Dette er en vigtig ændring i 2026. De aktuelle modeller på Microsoft Foundry, som ikke er udfaset, er **reasoning-modeller** (GPT-5-familien, o-serien) – og de **understøtter ikke `temperature` eller `top_p`** (heller ikke `max_tokens`; brug `max_output_tokens`). Hvis du sender `temperature` til `gpt-5-mini`, får du en fejlmeddelelse om, at parameteren ikke understøttes. Så hvis du vil prøve temperature-eksemplet ovenfor, skal du bruge en model, der stadig understøtter sampling-kontroller – for eksempel en åben **Llama**-model som `Llama-3.3-70B-Instruct` fra [Microsoft Foundrys modelkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), via Foundry Models / Azure AI Inference-endpointet (på samme måde som `githubmodels-*`-eksemplerne). For reasoning-modeller som GPT-5 styrer du outputtet på en anden måde:
  - **Prompt engineering** – klare instruktioner, eksempler og struktureret output (se lektionen [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) gør det arbejde, som sampling-parametrene tidligere klarede.
  - **Reasoning-kontroller** – parametre som reasoning-indsats/-detaljegrad afvejer reasoning-dybde mod svartid og omkostninger.

  Kort sagt: `temperature`/`top_p` er stadig gyldige for mange modeller (Llama, Mistral, Phi og GPT-4.x-familien – selvom GPT-4.x er ved at blive udfaset), men udviklingen går i retning af prompt engineering og reasoning-kontroller for reasoning-modeller som GPT-5.

## Opgave

Til denne opgave kan du selv vælge, hvad du vil bygge.

Her er nogle forslag:

- Justér appen til opskriftsgenerering for at forbedre den yderligere. Eksperimentér med temperature-værdier og prompts for at se, hvad du kan finde på.
- Byg en "studiekammerat". Denne app skal kunne besvare spørgsmål om et emne, for eksempel Python. Du kan bruge prompts som "Hvad er et bestemt emne i Python?", eller du kan bruge en prompt, der siger, at appen skal vise dig kode om et bestemt emne osv.
- Historiebot: Gør historien levende ved at instruere botten i at spille en bestemt historisk person og stille den spørgsmål om personens liv og samtid.

## Løsning

### Studiekammerat

Nedenfor er en startprompt. Se, hvordan du kan bruge den og tilpasse den efter dine ønsker.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Historiebot

Her er nogle prompts, du kan bruge:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Videnstest

Hvad gør begrebet temperature?

1. Det styrer, hvor tilfældigt outputtet er.
1. Det styrer, hvor langt svaret er.
1. Det styrer, hvor mange tokens der bruges.

## 🚀 Udfordring

Når du arbejder med opgaven, kan du prøve at variere temperature og indstille den til 0, 0.5 og 1. Husk, at 0 giver mindst variation, og 1 giver mest. Hvilken værdi fungerer bedst til din app?

## Godt arbejde! Fortsæt med at lære

Når du har gennemført denne lektion, kan du besøge vores [samling af læringsmateriale om generativ AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at udvide din viden om generativ AI yderligere!

Gå videre til lektion 7, hvor vi ser på, hvordan man kan [bygge chatapplikationer](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->