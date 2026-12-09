# Bygg apper for tekstgenerering

[![Bygg apper for tekstgenerering](../../../translated_images/no/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klikk på bildet over for å se videoen av denne leksjonen)_

Så langt i dette pensumet har du sett at det finnes grunnleggende konsepter som ledetekster, og til og med et helt fagfelt som kalles «prompt engineering». Mange verktøy du kan bruke, som ChatGPT, Office 365, Microsoft Power Platform og flere, støtter bruk av ledetekster for å utføre oppgaver.

For å legge til en slik opplevelse i en app må du forstå konsepter som ledetekster og fullføringer, og velge et bibliotek å jobbe med. Det er nettopp dette du skal lære i dette kapitlet.

## Introduksjon

I dette kapitlet skal du:

- Lære om openai-biblioteket og de grunnleggende konseptene det bygger på.
- Bygge en app for tekstgenerering med openai.
- Forstå hvordan du kan bruke konsepter som ledetekst, temperatur og tokens for å bygge en app for tekstgenerering.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Forklare hva en app for tekstgenerering er.
- Bygge en app for tekstgenerering med openai.
- Konfigurere appen slik at den bruker flere eller færre tokens, og også endre temperaturen for å få varierte resultater.

## Hva er en app for tekstgenerering?

Vanligvis har en app du bygger, en eller annen form for grensesnitt, for eksempel:

- Kommandobasert. Konsollapper er typiske apper der du skriver inn en kommando, og appen utfører en oppgave. For eksempel er `git` en kommandobasert app.
- Brukergrensesnitt (UI). Noen apper har grafiske brukergrensesnitt (GUI-er) der du klikker på knapper, skriver inn tekst, velger alternativer og mer.

### Konsoll- og UI-apper har begrensninger

Sammenlign dette med en kommandobasert app der du skriver inn en kommando:

- **Begrenset**. Du kan ikke bare skrive inn en hvilken som helst kommando, bare de som appen støtter.
- **Språkspesifikk**. Noen apper støtter mange språk, men som standard er appen laget for et bestemt språk, selv om du kan legge til støtte for flere språk.

### Fordeler med apper for tekstgenerering

Så hva er annerledes med en app for tekstgenerering?

I en app for tekstgenerering har du større fleksibilitet; du er ikke begrenset til et sett med kommandoer eller et bestemt inndataspråk. I stedet kan du bruke naturlig språk til å samhandle med appen. En annen fordel er at du allerede samhandler med en datakilde som er trent på et omfattende informasjonskorpus, mens en tradisjonell app kan være begrenset til det som finnes i en database.

### Hva kan jeg bygge med en app for tekstgenerering?

Det er mye du kan bygge. For eksempel:

- **En chatbot**. En chatbot som svarer på spørsmål om emner som firmaet ditt og produktene det tilbyr, kan være et godt valg.
- **Hjelpeverktøy**. LLM-er er gode til oppgaver som å oppsummere tekst, hente ut innsikt fra tekst, lage tekst som CV-er og mye mer.
- **Kodeassistent**. Avhengig av språkmodellen du bruker, kan du bygge en kodeassistent som hjelper deg med å skrive kode. Du kan for eksempel bruke et produkt som GitHub Copilot, eller ChatGPT, til å hjelpe deg med å skrive kode.

## Hvordan kommer jeg i gang?

Du må finne en måte å integrere med en LLM på, noe som vanligvis innebærer følgende to tilnærminger:

- Bruk et API. Her lager du webforespørsler med ledeteksten din og får generert tekst tilbake.
- Bruk et bibliotek. Biblioteker kapsler inn API-kallene og gjør dem enklere å bruke.

## Biblioteker/SDK-er

Det finnes noen velkjente biblioteker for arbeid med LLM-er, for eksempel:

- **openai**, dette biblioteket gjør det enkelt å koble til modellen din og sende inn ledetekster.

Det finnes også biblioteker som opererer på et høyere nivå, for eksempel:

- **Langchain**. Langchain er velkjent og støtter Python.
- **Semantic Kernel**. Semantic Kernel er et bibliotek fra Microsoft som støtter språkene C#, Python og Java.

## Første app med openai

La oss se hvordan vi kan bygge den første appen vår, hvilke biblioteker vi trenger, hvor mye som kreves og så videre.

### Installer openai

Det finnes mange biblioteker for samhandling med OpenAI eller Azure OpenAI. Det er også mulig å bruke en rekke programmeringsspråk, som C#, Python, JavaScript, Java og flere. Vi har valgt å bruke Python-biblioteket `openai`, så vi bruker `pip` til å installere det.

```bash
pip install openai
```

### Opprett en ressurs

Du må utføre følgende trinn:

- Opprett en konto på Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Få tilgang til Azure OpenAI. Gå til [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) og be om tilgang.

  > [!NOTE]
  > Når dette skrives, må du søke om tilgang til Azure OpenAI.

- Installer Python <https://www.python.org/>
- Opprett en Azure OpenAI Service-ressurs. Se denne veiledningen for hvordan du [oppretter en ressurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Finn API-nøkkel og endepunkt

Nå må du fortelle `openai`-biblioteket hvilken API-nøkkel det skal bruke. Finn API-nøkkelen ved å gå til delen «Keys and Endpoint» i Azure OpenAI-ressursen din, og kopier verdien «Key 1».

![Ressursbladet Keys and Endpoint i Azure-portalen](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nå som du har kopiert denne informasjonen, skal vi instruere bibliotekene til å bruke den.

> [!NOTE]
> Det er lurt å holde API-nøkkelen atskilt fra koden. Du kan gjøre dette ved å bruke miljøvariabler.
>
> - Sett miljøvariabelen `OPENAI_API_KEY` til API-nøkkelen din.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurer Azure

Hvis du bruker Azure OpenAI (nå en del av Microsoft Foundry), konfigurerer du det slik. Vi bruker den standardiserte `OpenAI`-klienten rettet mot Azure OpenAI `/openai/v1/`-endepunktet, som fungerer med Responses API og ikke trenger `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ovenfor setter vi følgende:

- `api_key`, dette er API-nøkkelen din, som du finner i Azure-portalen eller Microsoft Foundry-portalen.
- `base_url`, dette er Foundry-ressursendepunktet ditt med `/openai/v1/` lagt til. Det stabile v1-endepunktet fungerer på tvers av OpenAI og Azure OpenAI uten administrasjon av `api_version`.

> [!NOTE] > `os.environ` leser miljøvariabler. Du kan bruke den til å lese miljøvariabler som `AZURE_OPENAI_API_KEY` og `AZURE_OPENAI_ENDPOINT`. Angi disse miljøvariablene i terminalen eller ved å bruke et bibliotek som `dotenv`.

## Generer tekst

Måten å generere tekst på er å bruke Responses API via metoden `responses.create`. Her er et eksempel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

I koden ovenfor oppretter vi et svar og sender inn modellen vi vil bruke, samt ledeteksten. Deretter skriver vi ut den genererte teksten via `response.output_text`.

### Samtaler med flere turer

Responses API egner seg godt både til tekstgenerering med én tur og til chatboter med flere turer – du oppgir en liste med meldinger i `input` for å bygge opp en samtale:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Mer om denne funksjonaliteten i et kommende kapittel.

## Øvelse – din første app for tekstgenerering

Nå som vi har lært hvordan vi konfigurerer openai, er det på tide å bygge din første app for tekstgenerering. Følg disse trinnene for å bygge appen:

1. Opprett et virtuelt miljø og installer openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Hvis du bruker Windows, skriver du `venv\Scripts\activate` i stedet for `source venv/bin/activate`.

   > [!NOTE]
   > Finn Azure OpenAI-nøkkelen ved å gå til [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), søke etter `Open AI`, velge `Open AI resource`, deretter velge `Keys and Endpoint` og kopiere verdien `Key 1`.

1. Opprett en _app.py_-fil og legg inn følgende kode:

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
   > Hvis du bruker vanlig OpenAI (ikke Azure), bruker du `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (uten `base_url`) og oppgir et modellnavn som `gpt-5-mini` i stedet for et distribusjonsnavn.

   Du skal se noe som ligner på følgende:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Ulike typer ledetekster for ulike formål

Nå har du sett hvordan du genererer tekst ved hjelp av en ledetekst. Du har også et program som kjører, og som du kan endre og tilpasse for å generere ulike typer tekst.

Ledetekster kan brukes til alle slags oppgaver. For eksempel:

- **Generer en type tekst**. Du kan for eksempel generere et dikt, spørsmål til en quiz og så videre.
- **Slå opp informasjon**. Du kan bruke ledetekster til å finne informasjon, som i følgende eksempel: «Hva betyr CORS innen webutvikling?».
- **Generer kode**. Du kan bruke ledetekster til å generere kode, for eksempel til å utvikle et regulært uttrykk for å validere e-postadresser. Eller hvorfor ikke generere et helt program, som en webapp?

## Et mer praktisk bruksområde: en oppskriftsgenerator

Tenk deg at du har ingredienser hjemme og vil lage noe. Da trenger du en oppskrift. Du kan finne oppskrifter ved å bruke en søkemotor, eller du kan bruke en LLM.

Du kan skrive en ledetekst som denne:

> «Vis meg 5 oppskrifter på retter med følgende ingredienser: kylling, poteter og gulrøtter. List opp alle ingrediensene som brukes i hver oppskrift»

Med ledeteksten ovenfor kan du få et svar som ligner på:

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

Dette resultatet er flott, jeg vet hva jeg skal lage. På dette tidspunktet kan følgende forbedringer være nyttige:

- Filtrere bort ingredienser jeg ikke liker eller er allergisk mot.
- Lage en handleliste, hvis jeg ikke har alle ingrediensene hjemme.

For tilfellene ovenfor kan vi legge til en ekstra ledetekst:

> «Fjern oppskrifter med hvitløk, siden jeg er allergisk, og erstatt det med noe annet. Lag også en handleliste for oppskriftene, med tanke på at jeg allerede har kylling, poteter og gulrøtter hjemme.»

Nå får du et nytt resultat, nemlig:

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

Det er de fem oppskriftene dine, uten hvitløk, og du har også en handleliste som tar hensyn til det du allerede har hjemme.

## Øvelse – bygg en oppskriftsgenerator

Nå som vi har gått gjennom et scenario, skal vi skrive kode som gjenskaper det demonstrerte scenarioet. Følg disse trinnene:

1. Bruk den eksisterende _app.py_-filen som utgangspunkt
1. Finn variabelen `prompt`, og endre koden til følgende:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Hvis du nå kjører koden, skal du se et resultat som ligner på:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > MERK: LLM-en din er ikke-deterministisk, så du kan få ulike resultater hver gang du kjører programmet.

   Flott, la oss se hvordan vi kan forbedre dette. For å forbedre det ønsker vi at koden skal være fleksibel, slik at ingrediensene og antallet oppskrifter kan justeres og endres.

1. La oss endre koden på følgende måte:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Hvis vi prøverkjører koden, kan det se slik ut:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Forbedre ved å legge til filter og handleliste

Nå har vi en fungerende app som kan lage oppskrifter, og den er fleksibel fordi den bruker inndata fra brukeren – både antallet oppskrifter og ingrediensene som brukes.

For å forbedre den ytterligere vil vi legge til følgende:

- **Filtrer bort ingredienser**. Vi vil kunne filtrere bort ingredienser vi ikke liker eller er allergiske mot. For å gjøre denne endringen kan vi redigere den eksisterende ledeteksten og legge til et filtervilkår på slutten, slik:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ovenfor legger vi til `{filter}` på slutten av ledeteksten, og vi henter også inn filterverdien fra brukeren.

  Et eksempel på inndata når programmet kjøres, kan nå se slik ut:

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

  Som du ser, er alle oppskrifter med melk filtrert bort. Men hvis du har laktoseintoleranse, vil du kanskje også filtrere bort oppskrifter med ost, så det er viktig å være tydelig.

- **Lag en handleliste**. Vi vil lage en handleliste som tar hensyn til det vi allerede har hjemme.

  For denne funksjonaliteten kan vi enten prøve å løse alt i én ledetekst, eller dele det opp i to ledetekster. La oss prøve den siste tilnærmingen. Her foreslår vi å legge til en ekstra ledetekst, men for at det skal fungere, må vi legge til resultatet fra den første ledeteksten som kontekst i den andre.

  Finn delen av koden som skriver ut resultatet fra den første ledeteksten, og legg til følgende kode under:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Legg merke til følgende:

  1. Vi lager en ny ledetekst ved å legge til resultatet fra den første ledeteksten i den nye ledeteksten:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vi sender en ny forespørsel, men tar også hensyn til antallet tokens vi ba om i den første ledeteksten. Denne gangen angir vi derfor at `max_output_tokens` er 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Når vi prøverkjører denne koden, får vi nå følgende resultat:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Forbedre oppsettet

Det vi har så langt, er kode som fungerer, men det er noen justeringer vi bør gjøre for å forbedre ting ytterligere. Noen ting vi bør gjøre, er:

- **Skill hemmeligheter fra kode**, som API-nøkkelen. Hemmeligheter hører ikke hjemme i kode og bør lagres på et sikkert sted. For å skille hemmeligheter fra kode kan vi bruke miljøvariabler og biblioteker som `python-dotenv` for å laste dem fra en fil. Slik ville det sett ut i kode:

  1. Opprett en `.env`-fil med følgende innhold:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Merk at for Azure OpenAI i Microsoft Foundry må du angi følgende miljøvariabler i stedet:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     I kode laster du inn miljøvariablene slik:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Litt om tokenlengde**. Vi bør vurdere hvor mange tokens vi trenger for å generere teksten vi ønsker. Tokens koster penger, så der det er mulig, bør vi prøve å være økonomiske med antallet tokens vi bruker. Kan vi for eksempel formulere prompten slik at vi kan bruke færre tokens?

  For å endre antallet tokens som brukes, kan du bruke parameteren `max_output_tokens`. Hvis du for eksempel vil bruke 100 tokens, gjør du følgende:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Eksperimentering med temperatur**. Temperatur er noe vi ikke har nevnt så langt, men det er en viktig faktor for hvordan programmet vårt fungerer. Jo høyere temperaturverdi, desto mer tilfeldig blir resultatet. Omvendt blir resultatet mer forutsigbart jo lavere temperaturverdien er. Vurder om du ønsker variasjon i resultatet eller ikke.

  For å endre temperaturen kan du bruke parameteren `temperature`. Hvis du for eksempel vil bruke en temperatur på 0.5, gjør du følgende:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Merk at resultatet blir mer variert jo nærmere 1.0 du kommer.

- **Resonneringsmodeller bruker ikke `temperature`**. Dette er en viktig endring i 2026. De nåværende, ikke-utgåtte modellene på Microsoft Foundry er **resonneringsmodeller** (GPT-5-familien, o-serien) – og de **støtter ikke `temperature` eller `top_p`** (heller ikke `max_tokens`; bruk `max_output_tokens`). Hvis du sender `temperature` til `gpt-5-mini`, får du feilen «parameter not supported». Så for å prøve temperatureksempelet ovenfor må du bruke en modell som fortsatt støtter samplingskontroller – for eksempel en åpen **Llama**-modell som `Llama-3.3-70B-Instruct` fra [Microsoft Foundrys modellkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), kalt via Foundry Models-/Azure AI Inference-endepunktet (på samme måte som `githubmodels-*`-eksemplene). For resonneringsmodeller som GPT-5 styrer du resultatet på en annen måte:
  - **Promptutforming** – tydelige instruksjoner, eksempler og strukturert resultat (se leksjon [04 – Promptutforming](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) gjør jobben som samplingsinnstillingene tidligere gjorde.
  - **Resonneringskontroller** – parametere som resonneringsinnsats og detaljnivå balanserer dybden på resonneringen mot forsinkelse og kostnad.

  Kort sagt: `temperature`/`top_p` er fortsatt gyldige for mange modeller (Llama, Mistral, Phi og GPT-4.x-familien – selv om GPT-4.x er på vei ut), men utviklingen går i retning av promptutforming og resonneringskontroller for resonneringsmodeller som GPT-5.

## Oppgave

I denne oppgaven kan du velge hva du vil bygge.

Her er noen forslag:

- Juster appen som genererer oppskrifter, og forbedre den ytterligere. Lek deg med temperaturverdier og prompter for å se hva du kan få til.
- Bygg en «studiepartner». Denne appen bør kunne svare på spørsmål om et tema, for eksempel Python. Du kan bruke prompter som «Hva er et bestemt tema i Python?» eller en prompt som sier «Vis meg kode for et bestemt tema» osv.
- Historiebot: Gjør historien levende ved å be boten spille en bestemt historisk person, og still den spørsmål om livet og tiden deres.

## Løsning

### Studiepartner

Nedenfor finner du en startprompt. Se hvordan du kan bruke den og tilpasse den etter eget ønske.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Historiebot

Her er noen prompter du kan bruke:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Kunnskapstest

Hva gjør temperaturbegrepet?

1. Det styrer hvor tilfeldig resultatet er.
1. Det styrer hvor langt svaret er.
1. Det styrer hvor mange tokens som brukes.

## 🚀 Utfordring

Når du arbeider med oppgaven, kan du prøve å variere temperaturen og sette den til 0, 0.5 og 1. Husk at 0 gir minst variasjon, og 1 gir mest. Hvilken verdi fungerer best for appen din?

## Bra jobbet! Fortsett læringen

Når du har fullført denne leksjonen, kan du ta en titt på samlingen vår [Læring om generativ KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) for å fortsette å utvide kunnskapen din om generativ KI!

Gå videre til leksjon 7, der vi ser på hvordan du kan [bygge chatapplikasjoner](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->