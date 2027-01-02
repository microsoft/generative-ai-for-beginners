# Opbygning af tekstgenereringsapplikationer

[![Opbygning af tekstgenereringsapplikationer](../../../translated_images/da/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

I løbet af dette pensum har du indtil nu set, at der er grundlæggende begreber som prompts og endda en hel disciplin kaldet "prompt engineering". Mange værktøjer, du kan interagere med, såsom ChatGPT, Office 365, Microsoft Power Platform og flere, understøtter brugen af prompts til at udføre opgaver.

Hvis du vil tilføje en sådan oplevelse til en app, skal du forstå begreber som prompts og fuldførelser og vælge et bibliotek at arbejde med. Det er præcis, hvad du lærer i dette kapitel.

## Introduktion

I dette kapitel vil du:

- Lære om openai-biblioteket og dets grundlæggende begreber.
- Bygge en tekstgenereringsapp ved hjælp af openai.
- Forstå, hvordan du bruger begreber som prompt, temperatur og tokens til at bygge en tekstgenereringsapp.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Forklare, hvad en tekstgenereringsapp er.
- Bygge en tekstgenereringsapp ved hjælp af openai.
- Konfigurere din app til at bruge flere eller færre tokens og også ændre temperaturen for at få varierede resultater.

## Hvad er en tekstgenereringsapp?

Normalt har en app en eller anden form for brugergrænseflade, når du bygger den, som følgende:

- Kommandobaseret. Konsolapps er typiske apps, hvor du skriver en kommando, og den udfører en opgave. For eksempel er `git` en kommandobaseret app.
- Brugergrænseflade (UI). Nogle apps har grafiske brugergrænseflader (GUI'er) , hvor du klikker på knapper, indtaster tekst, vælger indstillinger og meget mere.

### Konsol- og UI-apps er begrænsede

Sammenlign det med en kommandobaseret app, hvor du skriver en kommando:

- **Den er begrænset**. Du kan ikke bare skrive en hvilken som helst kommando, kun dem, som appen understøtter.
- **Sprogspecifik**. Nogle apps understøtter mange sprog, men som standard er appen bygget til et bestemt sprog, selvom du kan tilføje understøttelse af flere sprog.

### Fordele ved tekstgenereringsapps

Hvordan adskiller en tekstgenereringsapp sig så?

I en tekstgenereringsapp har du større fleksibilitet; du er ikke begrænset til et sæt kommandoer eller et bestemt input-sprog. I stedet kan du bruge naturligt sprog til at interagere med appen. En anden fordel er, at du allerede interagerer med en datakilde, der er trænet på et omfattende informationskorpus, hvorimod en traditionel app kan være begrænset til indholdet i en database.

### Hvad kan jeg bygge med en tekstgenereringsapp?

Der er mange ting, du kan bygge. For eksempel:

- **En chatbot**. En chatbot, der besvarer spørgsmål om emner som din virksomhed og dens produkter, kan være et godt valg.
- **Hjælpeværktøj**. LLM'er er gode til ting som at opsummere tekst, udlede indsigter fra tekst, skrive tekster som CV'er og meget mere.
- **Kodeassistent**. Afhængigt af den sprogmodel, du bruger, kan du bygge en kodeassistent, der hjælper dig med at skrive kode. Du kan for eksempel bruge et produkt som GitHub Copilot sammen med ChatGPT til at hjælpe dig med at skrive kode.

## Hvordan kommer jeg i gang?

Du skal finde en måde at integrere med en LLM på, hvilket normalt indebærer følgende to tilgange:

- Brug et API. Her opretter du webanmodninger med din prompt og får genereret tekst retur.
- Brug et bibliotek. Biblioteker hjælper med at indkapsle API-kaldene og gør dem nemmere at bruge.

Følg for Microsoft Foundry [udbyder- og livscyklusopsætningen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
før udrulning. Den [selvstændige Python-opskriftseksempel](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
understøtter enten en tilladt ressourcenøgle eller [nøglefri Microsoft Entra ID-godkendelse](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Dette skift af godkendelsesmetode gælder kun for dette script; notesbøgerne og
TypeScript-eksemplerne bevarer den dokumenterede nøglebaserede opsætning.

## Biblioteker/SDK'er

Der findes nogle velkendte biblioteker til at arbejde med LLM'er, såsom:

- **openai**, Dette bibliotek gør det nemt at oprette forbindelse til din model og sende prompts.

Der findes også biblioteker, der arbejder på et højere niveau, såsom:

- **Langchain**. Langchain er velkendt og understøtter Python.
- **Semantic Kernel**. Semantic Kernel er et bibliotek fra Microsoft, der understøtter sprogene C#, Python og Java.

## Første app med openai

Lad os se, hvordan vi kan bygge vores første app, hvilke biblioteker vi har brug for, hvor meget der kræves og så videre.

### Installér openai

Der findes mange biblioteker til at interagere med OpenAI eller Azure OpenAI. Det er også muligt at bruge adskillige programmeringssprog som C#, Python, JavaScript, Java og flere. Vi har valgt at bruge `openai` Python-biblioteket, så vi bruger `pip` til at installere det.

```bash
pip install openai
```

### Opret en ressource

Du skal udføre følgende trin:

- Opret en konto på Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Få adgang til Azure OpenAI. Gå til [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) og anmod om adgang.

  > [!NOTE]
  > På tidspunktet for skrivningen skal du ansøge om adgang til Azure OpenAI.

- Installér Python <https://www.python.org/>
- Opret en Azure OpenAI Service-ressource. Se denne vejledning for at få oplysninger om, hvordan du [opretter en ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Find API-nøgle og slutpunkt

På dette tidspunkt skal du fortælle dit `openai` bibliotek, hvilken API-nøgle det skal bruge. Gå til sektionen "Keys and Endpoint" for din Azure OpenAI-ressource, og kopiér værdien "Key 1" for at finde din API-nøgle.

![Ressourcebladet Keys and Endpoint i Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nu, hvor du har kopieret disse oplysninger, skal vi instruere bibliotekerne i at bruge dem.

> [!NOTE]
> Det er en god idé at holde din API-nøgle adskilt fra din kode. Det kan du gøre ved at bruge miljøvariabler.
>
> - Angiv miljøvariablen `OPENAI_API_KEY` til din API-nøgle.
>   `export OPENAI_API_KEY='sk-...'`

### Konfiguration af Azure

Hvis du bruger Azure OpenAI (som nu er en del af Microsoft Foundry), kan du konfigurere det sådan. Vi bruger standard `OpenAI` klienten, der er rettet mod Azure OpenAI- `/openai/v1/` slutpunktet, som fungerer med Responses API og ikke kræver nogen `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ovenfor angiver vi følgende:

- `api_key`, dette er din API-nøgle, som du finder i Azure Portal eller Microsoft Foundry-portalen.
- `base_url`, dette er dit Foundry-ressourceslutpunkt med `/openai/v1/` tilføjet. Det stabile v1-slutpunkt fungerer på tværs af OpenAI og Azure OpenAI uden `api_version` administration.

> [!NOTE] > `os.environ` læser miljøvariabler. Du kan bruge det til at læse miljøvariabler som `AZURE_OPENAI_API_KEY` og `AZURE_OPENAI_ENDPOINT`. Angiv disse miljøvariabler i din terminal eller ved hjælp af et bibliotek som `dotenv`.

## Generér tekst

Du genererer tekst ved at bruge Responses API via `responses.create` metoden. Her er et eksempel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

I koden ovenfor opretter vi et svar og angiver den model, vi vil bruge, samt prompten. Derefter udskriver vi den genererede tekst via `response.output_text`.

### Samtaler med flere ture

Responses API egner sig godt til både tekstgenerering med én tur og chatbots med flere ture – du angiver en liste over meddelelser i `input` for at opbygge en samtale:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Mere om denne funktionalitet i et kommende kapitel.

## Øvelse – din første tekstgenereringsapp

Nu, hvor vi har lært, hvordan man konfigurerer openai, er det tid til at bygge din første tekstgenereringsapp. Følg disse trin for at bygge din app:

1. Opret et virtuelt miljø, og installér openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Hvis du bruger Windows, skal du skrive `venv\Scripts\activate` i stedet for `source venv/bin/activate`.

   > [!NOTE]
   > Find din Azure OpenAI-nøgle ved at gå til [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) og søge efter `Open AI` og vælge `Open AI resource` og derefter vælge `Keys and Endpoint` og kopiere værdien `Key 1` .

1. Opret en _app.py_ fil, og indsæt følgende kode i den:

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
   > Hvis du bruger almindelig OpenAI (og ikke Azure), skal du bruge `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ingen `base_url`) og angive et modelnavn som `gpt-6-luna` i stedet for et udrulningsnavn. Se den [livscyklusgennemgang for den specifikke udbyder](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure og direkte OpenAI har forskellige tidsplaner.

   Du bør se et output, der ligner følgende:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Forskellige typer prompts til forskellige formål

Nu har du set, hvordan man genererer tekst ved hjælp af en prompt. Du har endda et program, der kører, og som du kan ændre for at generere forskellige typer tekst.

Prompts kan bruges til alle mulige opgaver. For eksempel:

- **Generér en teksttype**. Du kan for eksempel generere et digt, spørgsmål til en quiz osv.
- **Slå oplysninger op**. Du kan bruge prompts til at finde oplysninger, som i følgende eksempel: 'Hvad betyder CORS i webudvikling?'.
- **Generér kode**. Du kan bruge prompts til at generere kode, for eksempel til at udvikle et regulært udtryk, der bruges til at validere e-mails, eller hvorfor ikke generere et helt program, såsom en webapp?

## Et mere praktisk anvendelsestilfælde: en opskriftsgenerator

Forestil dig, at du har ingredienser derhjemme og gerne vil lave noget mad. Til det skal du bruge en opskrift. Du kan finde opskrifter med en søgemaskine, eller du kan bruge en LLM.

Du kunne skrive en prompt som denne:

> "Vis mig 5 opskrifter på en ret med følgende ingredienser: kylling, kartofler og gulerødder. Angiv alle de ingredienser, der bruges, for hver opskrift"

Med prompten ovenfor kan du få et svar, der ligner:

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

Det er et godt resultat; nu ved jeg, hvad jeg skal lave. På dette tidspunkt kunne det være nyttigt at forbedre følgende:

- Filtrere ingredienser fra, som jeg ikke kan lide eller er allergisk over for.
- Lave en indkøbsliste, hvis jeg ikke har alle ingredienserne derhjemme.

Til ovenstående tilfælde kan vi tilføje en ekstra prompt:

> "Fjern opskrifter med hvidløg, da jeg er allergisk, og erstat det med noget andet. Lav også en indkøbsliste til opskrifterne, når der tages højde for, at jeg allerede har kylling, kartofler og gulerødder derhjemme."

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

Det er dine fem opskrifter uden hvidløg, og du har også en indkøbsliste, der tager højde for det, du allerede har derhjemme.

## Øvelse – byg en opskriftsgenerator

Nu, hvor vi har gennemgået et scenarie, skal vi skrive kode, der svarer til det viste scenarie. Følg disse trin:

1. Brug den eksisterende _app.py_ fil som udgangspunkt
1. Find `prompt` variablen, og ændr dens kode til følgende:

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

   > BEMÆRK: Din LLM er ikke-deterministisk, så du kan få forskellige resultater, hver gang du kører programmet.

   Lad os se, hvordan vi kan forbedre tingene. Vi vil gøre koden fleksibel, så ingredienserne og antallet af opskrifter kan justeres og ændres.

1. Lad os ændre koden på følgende måde:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Hvis du kører koden som en test, kan det se sådan ud:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Forbedring med filter og indkøbsliste

Nu har vi en fungerende app, der kan lave opskrifter, og den er fleksibel, da den tager brugerens input i betragtning, både hvad angår antallet af opskrifter og de anvendte ingredienser.

For at forbedre den yderligere vil vi tilføje følgende:

- **Filtrér ingredienser fra**. Vi vil kunne filtrere ingredienser fra, som vi ikke kan lide eller er allergiske over for. For at gøre denne ændring kan vi redigere vores eksisterende prompt og tilføje en filterbetingelse til sidst, sådan her:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ovenfor tilføjer vi `{filter}` til sidst i prompten, og vi henter også filterværdien fra brugeren.

  Et eksempel på et input, når programmet køres, kan nu se sådan ud:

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

- **Lav en indkøbsliste**. Vi vil lave en indkøbsliste, der tager højde for det, vi allerede har derhjemme.

  Til denne funktionalitet kan vi enten forsøge at løse alt i én prompt eller dele det op i to prompts. Lad os prøve den sidste tilgang. Her foreslår vi at tilføje en ekstra prompt, men for at det kan fungere, skal vi tilføje resultatet fra den første prompt som kontekst til den næste prompt.

  Find den del af koden, der udskriver resultatet fra den første prompt, og tilføj følgende kode nedenunder:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Bemærk følgende:

  1. Vi konstruerer en ny prompt ved at føje resultatet fra den første prompt til den nye prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vi laver en ny anmodning, men tager også højde for antallet af tokens, vi bad om i den første prompt, så denne gang siger vi `max_output_tokens` er 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Når vi afprøver denne kode, får vi nu følgende output:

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

Indtil videre har vi kode, der fungerer, men der er nogle justeringer, vi bør foretage for at forbedre tingene yderligere. Her er nogle ting, vi bør gøre:

- **Adskil hemmeligheder fra kode**, som API-nøglen. Hemmeligheder hører ikke hjemme i kode og bør opbevares et sikkert sted. For at adskille hemmeligheder fra kode kan vi bruge miljøvariabler og biblioteker som `python-dotenv` til at indlæse dem fra en fil. Sådan kunne det se ud i koden:

  1. Opret en `.env` fil med følgende indhold:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Bemærk, at du for Azure OpenAI i Microsoft Foundry i stedet skal angive følgende miljøvariabler:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     I koden indlæser du miljøvariablerne sådan her:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Lidt om tokenlængde**. Vi bør overveje, hvor mange tokens vi skal bruge for at generere den ønskede tekst. Tokens koster penge, så hvor det er muligt, bør vi forsøge at være økonomiske med antallet af tokens, vi bruger. Kan vi for eksempel formulere prompten, så vi kan bruge færre tokens?

  Hvis du vil ændre antallet af brugte tokens, kan du bruge parameteren `max_output_tokens` . Hvis du for eksempel vil bruge 100 tokens, gør du sådan:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Eksperimenter med temperatur**. Temperatur er noget, vi ikke har nævnt indtil nu, men det er en vigtig faktor for, hvordan vores program fungerer. Jo højere temperaturværdien er, desto mere tilfældigt bliver outputtet. Omvendt bliver outputtet mere forudsigeligt, jo lavere temperaturværdien er. Overvej, om du ønsker variation i dit output.

  Hvis du vil ændre temperaturen, kan du bruge parameteren `temperature` . Hvis du for eksempel vil bruge en temperatur på 0,5, gør du sådan:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Bemærk, at outputtet varierer mere, jo tættere værdien er på 1,0.

- **Sampling afhænger af modellen og indstillingen for ræsonnering**. Disse eksempler bruger `gpt-6-luna` med ræsonnering deaktiveret. Temperatur-notesbøgerne og JavaScript-eksemplet bruger Chat Completions, så de angiver `githubmodels-*` og `reasoning_effort="none"` i stedet. Behold denne indstilling, når du sammenligner temperaturer. Ældre `max_completion_tokens` eksempler understøttede ikke disse samplingindstillinger, og den tidligere Llama-model, der blev hostet, udfases inden vores skæringsdato for gennemgangen. Brug følgende for en model, der kører med ræsonnering aktiveret: `gpt-5-mini` Prompt engineering
  - **- tydelige instruktioner, eksempler og struktureret output** - parametre som ræsonneringsindsats (Se lektion [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) udfører det arbejde, som samplingindstillingerne tidligere stod for.
  - **Kontrol af ræsonnering** - parametre som ræsonneringsindsats/og detaljeringsgrad afvejer ræsonneringens dybde mod svartid og omkostninger.

  Se [vejledningen til GPT-6-parametre](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) og [understøttelse af ræsonnering i Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) inden du skifter model. En model, der understøtter ræsonnering, accepterer ikke automatisk samplingindstillinger. En lav tokenbegrænsning omfatter også ræsonneringstokens, så ræsonnering er deaktiveret i disse korte øvelser, så der er plads til synligt output.

## Opgave

Til denne opgave kan du selv vælge, hvad du vil bygge.

Her er nogle forslag:

- Tilpas opskriftsgenerator-appen for at forbedre den yderligere. Eksperimentér med temperaturværdier og prompts for at se, hvad du kan finde på.
- Byg en "studiekammerat". Denne app skal kunne besvare spørgsmål om et emne, for eksempel Python. Du kan bruge prompts som "Hvad er et bestemt emne i Python?" eller en prompt, der beder den om at vise kode til et bestemt emne osv.
- Historiebot: Få historien til at blive levende ved at instruere botten i at spille en bestemt historisk person, og stil den spørgsmål om personens liv og samtid.

## Løsning

### Studiekammerat

Nedenfor er en startprompt. Se, hvordan du kan bruge den og tilpasse den efter din smag.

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

Hvad gør begrebet temperatur?

1. Det styrer, hvor tilfældigt outputtet er.
1. Det styrer, hvor langt svaret er.
1. Det styrer, hvor mange tokens der bruges.

## 🚀 Udfordring

Når du arbejder på opgaven, kan du prøve at variere temperaturen og indstille den til 0, 0,5 og 1. Husk, at 0 giver mindst variation, og 1 giver mest. Hvilken værdi fungerer bedst til din app?

## Godt arbejde! Fortsæt din læring

Når du har gennemført denne lektion, kan du se vores [samling om generativ AI-læring](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for at fortsætte med at udvide din viden om generativ AI!

Gå videre til lektion 7, hvor vi ser på, hvordan man [bygger chatapplikationer](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->