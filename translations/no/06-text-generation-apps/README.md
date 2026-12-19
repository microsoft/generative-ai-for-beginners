# Bygge applikasjoner for tekstgenerering

[![Bygge applikasjoner for tekstgenerering](../../../translated_images/no/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klikk på bildet over for å se videoen til denne leksjonen)_

Så langt i dette kurset har du sett at det finnes grunnleggende konsepter som prompter og til og med en hel disiplin kalt «prompt engineering». Mange verktøy du kan bruke, som ChatGPT, Office 365 og Microsoft Power Platform, lar deg bruke prompter til å utføre oppgaver.

For å legge til en slik funksjon i en app må du forstå konsepter som prompter og fullføringer, og velge et bibliotek å jobbe med. Det er nettopp dette du skal lære i dette kapittelet.

## Introduksjon

I dette kapittelet skal du:

- Lære om openai-biblioteket og dets grunnleggende konsepter.
- Bygge en tekstgenereringsapp med openai.
- Forstå hvordan du kan bruke konsepter som prompt, temperatur og tokens til å bygge en tekstgenereringsapp.

## Læringsmål

Etter denne leksjonen skal du kunne:

- Forklare hva en tekstgenereringsapp er.
- Bygge en tekstgenereringsapp med openai.
- Konfigurere appen til å bruke flere eller færre tokens og endre temperaturen for å få variert utdata.

## Hva er en tekstgenereringsapp?

Når du bygger en app, har den vanligvis en form for grensesnitt, for eksempel:

- Kommandobasert. Konsollapper er typiske apper der du skriver inn en kommando, og appen utfører en oppgave. For eksempel er `git` en kommandobasert app.
- Brukergrensesnitt (UI). Noen apper har grafiske brukergrensesnitt (GUI-er) der du kan klikke på knapper, skrive inn tekst, velge alternativer og mer.

### Konsollapper og apper med brukergrensesnitt er begrenset

Sammenlign med en kommandobasert app der du skriver inn en kommando:

- **Den er begrenset**. Du kan ikke skrive inn hvilken som helst kommando, bare dem appen støtter.
- **Språkspesifikk**. Noen apper støtter mange språk, men som standard er appen laget for et bestemt språk, selv om du kan legge til støtte for flere.

### Fordeler med tekstgenereringsapper

Så hvordan skiller en tekstgenereringsapp seg ut?

I en tekstgenereringsapp har du større fleksibilitet. Du er ikke begrenset til et sett med kommandoer eller et bestemt inndataspråk. I stedet kan du bruke naturlig språk til å samhandle med appen. En annen fordel er at du samhandler med en datakilde som er trent på et enormt korpus av informasjon, mens en tradisjonell app kan være begrenset til innholdet i en database.

### Hva kan jeg bygge med en tekstgenereringsapp?

Det er mye du kan bygge. For eksempel:

- **En chatbot**. En chatbot som svarer på spørsmål om emner som bedriften din og produktene dens, kan passe godt.
- **Hjelpeverktøy**. LLM-er er gode til blant annet å oppsummere tekst, hente ut innsikt fra tekst og produsere tekst som CV-er.
- **Kodeassistent**. Avhengig av hvilken språkmodell du bruker, kan du bygge en kodeassistent som hjelper deg med å skrive kode. Du kan for eksempel bruke et produkt som GitHub Copilot eller ChatGPT til dette.

## Hvordan kommer jeg i gang?

Du må finne en måte å integrere med en LLM på. Det innebærer vanligvis én av to tilnærminger:

- Bruk et API. Her lager du nettforespørsler med prompten din og får generert tekst tilbake.
- Bruk et bibliotek. Biblioteker bidrar til å kapsle inn API-kallene og gjøre dem enklere å bruke.

For Microsoft Foundry, følg veiledningen for [oppsett av leverandør og livssyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
før utrulling. Eksemplet med [en frittstående Python-oppskrift](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
støtter enten en tillatt ressursnøkkel eller [nøkkelfri Microsoft Entra ID-autentisering](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Dette valget av autentisering gjelder bare dette skriptet. Notatbøkene og
TypeScript-eksemplene beholder det dokumenterte nøkkelbaserte oppsettet.

## Biblioteker/SDK-er

Det finnes flere kjente biblioteker for å jobbe med LLM-er, for eksempel:

- **openai**, dette biblioteket gjør det enkelt å koble til modellen og sende inn prompter.

Det finnes også biblioteker som opererer på et høyere nivå, for eksempel:

- **Langchain**. Langchain er godt kjent og støtter Python.
- **Semantic Kernel**. Semantic Kernel er et bibliotek fra Microsoft som støtter språkene C#, Python og Java.

## Første app med openai

La oss se på hvordan vi kan bygge vår første app, hvilke biblioteker vi trenger, hvor mye arbeid som kreves og så videre.

### Installer openai

Det finnes mange biblioteker for å samhandle med OpenAI eller Azure OpenAI. Det er også mulig å bruke en rekke programmeringsspråk, som C#, Python, JavaScript, Java og flere. Vi har valgt å bruke `openai` Python-biblioteket, så vi bruker `pip` til å installere det.

```bash
pip install openai
```

### Opprett en ressurs

Du må utføre følgende trinn:

- Opprett en konto på Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Få tilgang til Azure OpenAI. Gå til [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) og be om tilgang.

  > [!NOTE]
  > I skrivende stund må du søke om tilgang til Azure OpenAI.

- Installer Python <https://www.python.org/>
- Opprett en Azure OpenAI Service-ressurs. Se denne veiledningen for hvordan du kan [opprette en ressurs](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Finn API-nøkkel og endepunkt

Nå må du fortelle `openai` -biblioteket hvilken API-nøkkel det skal bruke. For å finne API-nøkkelen går du til delen «Keys and Endpoint» i Azure OpenAI-ressursen og kopierer verdien «Key 1».

![Ressurssiden Keys and Endpoint i Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nå som du har kopiert denne informasjonen, kan vi be bibliotekene om å bruke den.

> [!NOTE]
> Det er lurt å holde API-nøkkelen atskilt fra koden. Det kan du gjøre ved å bruke miljøvariabler.
>
> - Sett miljøvariabelen `OPENAI_API_KEY` til API-nøkkelen din.
>   `export OPENAI_API_KEY='sk-...'`

### Konfigurer Azure

Hvis du bruker Azure OpenAI (nå en del av Microsoft Foundry), gjør du følgende for å konfigurere det. Vi bruker standardklienten `OpenAI` rettet mot Azure OpenAI-endepunktet `/openai/v1/` , som fungerer med Responses API og ikke krever `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ovenfor setter vi følgende:

- `api_key`, dette er API-nøkkelen du finner i Azure Portal eller Microsoft Foundry-portalen.
- `base_url`, dette er endepunktet for Foundry-ressursen din, med `/openai/v1/` lagt til på slutten. Det stabile v1-endepunktet fungerer på tvers av OpenAI og Azure OpenAI uten `api_version` -håndtering.

> [!NOTE] > `os.environ` leser miljøvariabler. Du kan bruke det til å lese miljøvariabler som `AZURE_OPENAI_API_KEY` og `AZURE_OPENAI_ENDPOINT`. Sett disse miljøvariablene i terminalen eller ved å bruke et bibliotek som `dotenv`.

## Generer tekst

For å generere tekst bruker du Responses API via metoden `responses.create` . Her er et eksempel:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

I koden over oppretter vi et svar og sender inn modellen vi vil bruke, og prompten. Deretter skriver vi ut den genererte teksten via `response.output_text`.

### Samtaler med flere meldingsutvekslinger

Responses API egner seg godt både til tekstgenerering med én meldingsutveksling og til chatboter med flere meldingsutvekslinger. Du oppgir en liste med meldinger i `input` for å bygge opp en samtale:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Mer om denne funksjonaliteten i et senere kapittel.

## Øvelse – din første tekstgenereringsapp

Nå som vi har lært å sette opp og konfigurere openai, er det på tide å bygge din første tekstgenereringsapp. Følg disse trinnene:

1. Opprett et virtuelt miljø og installer openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Hvis du bruker Windows, skriver du `venv\Scripts\activate` i stedet for `source venv/bin/activate`.

   > [!NOTE]
   > Finn Azure OpenAI-nøkkelen din ved å gå til [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) og søke etter `Open AI` og velge `Open AI resource` og deretter velge `Keys and Endpoint` og kopiere verdien `Key 1` .

1. Opprett en _app.py_ fil og gi den følgende kode:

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
   > Hvis du bruker vanlig OpenAI (ikke Azure), bruker du `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ingen `base_url`) og sender inn et modellnavn som `gpt-6-luna` i stedet for et utrullingsnavn. Se [den leverandørspesifikke gjennomgangen av livssyklusen](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure og direkte bruk av OpenAI har ulike tidsplaner.

   Du bør se utdata som ligner på dette:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Ulike typer prompter for ulike formål

Nå har du sett hvordan du genererer tekst med en prompt. Du har til og med et program som kjører, og som du kan tilpasse for å generere ulike typer tekst.

Prompter kan brukes til alle slags oppgaver. For eksempel:

- **Generer en type tekst**. Du kan for eksempel generere et dikt, spørsmål til en quiz og så videre.
- **Slå opp informasjon**. Du kan bruke prompter til å finne informasjon, som i dette eksemplet: «Hva betyr CORS i webutvikling?»
- **Generer kode**. Du kan bruke prompter til å generere kode, for eksempel til å lage et regulært uttrykk som validerer e-postadresser. Eller hvorfor ikke generere et helt program, som en webapp?

## Et mer praktisk bruksområde: en oppskriftsgenerator

Tenk deg at du har ingredienser hjemme og vil lage noe. Da trenger du en oppskrift. Du kan finne oppskrifter ved å bruke en søkemotor, eller du kan bruke en LLM.

Du kan skrive en prompt som denne:

> «Vis meg 5 oppskrifter på en rett med følgende ingredienser: kylling, poteter og gulrøtter. List opp alle ingrediensene som brukes i hver oppskrift.»

Med prompten over kan du få et svar som ligner på dette:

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

Dette resultatet er flott, nå vet jeg hva jeg skal lage. Nyttige forbedringer på dette tidspunktet kan være:

- Å filtrere bort ingredienser jeg ikke liker eller er allergisk mot.
- Å lage en handleliste i tilfelle jeg ikke har alle ingrediensene hjemme.

For tilfellene over legger vi til en ekstra prompt:

> «Fjern oppskrifter med hvitløk, siden jeg er allergisk, og erstatt hvitløk med noe annet. Lag også en handleliste for oppskriftene, med tanke på at jeg allerede har kylling, poteter og gulrøtter hjemme.»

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

Her er de fem oppskriftene uten hvitløk, og du har også en handleliste som tar hensyn til det du allerede har hjemme.

## Øvelse – bygg en oppskriftsgenerator

Nå som vi har gjennomgått et scenario, skal vi skrive kode som passer til det. Følg disse trinnene:

1. Bruk den eksisterende _app.py_ filen som utgangspunkt
1. Finn `prompt` -variabelen og endre koden til følgende:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Hvis du nå kjører koden, bør du se utdata som ligner på dette:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > MERK: LLM-en din er ikke-deterministisk, så du kan få ulike resultater hver gang du kjører programmet.

   Flott, la oss se hvordan vi kan forbedre dette. Vi ønsker å gjøre koden fleksibel, slik at ingrediensene og antallet oppskrifter kan tilpasses og endres.

1. La oss endre koden på følgende måte:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   En testkjøring av koden kan se slik ut:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Forbedre med filter og handleliste

Vi har nå en fungerende app som kan lage oppskrifter, og den er fleksibel fordi den baserer seg på inndata fra brukeren, både når det gjelder antall oppskrifter og ingrediensene som brukes.

For å forbedre den ytterligere vil vi legge til følgende:

- **Filtrer bort ingredienser**. Vi vil kunne filtrere bort ingredienser vi ikke liker eller er allergiske mot. For å få til dette kan vi redigere den eksisterende prompten og legge til en filterbetingelse på slutten, slik:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Over legger vi til `{filter}` på slutten av prompten, og vi henter også filterverdien fra brukeren.

  Et eksempel på inndata ved kjøring av programmet kan nå se slik ut:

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

  Som du ser, er alle oppskrifter med melk filtrert bort. Men hvis du er laktoseintolerant, vil du kanskje også filtrere bort oppskrifter med ost, så det er viktig å være tydelig.

- **Lag en handleliste**. Vi vil lage en handleliste som tar hensyn til det vi allerede har hjemme.

  For denne funksjonen kan vi enten prøve å løse alt i én prompt eller dele det opp i to prompter. La oss prøve den siste tilnærmingen. Vi foreslår å legge til en ekstra prompt, men for at det skal fungere, må vi legge til resultatet fra den første prompten som kontekst for den andre.

  Finn delen av koden som skriver ut resultatet fra den første prompten, og legg til følgende kode nedenfor:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Merk deg følgende:

  1. Vi lager en ny prompt ved å legge til resultatet fra den første prompten i den nye prompten:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vi sender en ny forespørsel, men tar også hensyn til antallet tokener vi ba om i den første prompten, så denne gangen sier vi `max_output_tokens` er 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Når vi prøver ut denne koden, får vi nå følgende resultat:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Forbedre oppsettet ditt

Så langt har vi kode som fungerer, men det er noen justeringer vi bør gjøre for å forbedre den ytterligere. Noen ting vi bør gjøre, er:

- **Skill hemmeligheter fra kode**, som API-nøkkelen. Hemmeligheter hører ikke hjemme i kode, og bør lagres på et sikkert sted. For å skille hemmeligheter fra kode kan vi bruke miljøvariabler og biblioteker som `python-dotenv` for å laste dem inn fra en fil. Slik kan det se ut i kode:

  1. Opprett en `.env` fil med følgende innhold:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Merk at du for Azure OpenAI i Microsoft Foundry må angi følgende miljøvariabler i stedet:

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

- **Litt om tokenlengde**. Vi bør vurdere hvor mange tokener vi trenger for å generere teksten vi ønsker. Tokener koster penger, så når det er mulig, bør vi prøve å være sparsomme med antallet tokener vi bruker. Kan vi for eksempel formulere prompten slik at vi kan bruke færre tokener?

  Hvis du vil endre antallet tokener som brukes, kan du bruke `max_output_tokens` -parameteren. Hvis du for eksempel vil bruke 100 tokener, gjør du slik:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Eksperimentering med temperatur**. Temperatur er noe vi ikke har nevnt så langt, men det er en viktig faktor for hvordan programmet vårt fungerer. Jo høyere temperaturverdi, desto mer tilfeldig blir resultatet. Omvendt blir resultatet mer forutsigbart jo lavere temperaturverdien er. Tenk over om du ønsker variasjon i resultatet eller ikke.

  Hvis du vil endre temperaturen, kan du bruke `temperature` -parameteren. Hvis du for eksempel vil bruke en temperatur på 0,5, gjør du slik:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Merk at resultatet blir mer variert jo nærmere verdien er 1,0.

- **Sampling avhenger av modellen og innstillingen for resonnering**. Disse eksemplene bruker `gpt-6-luna` med resonnering deaktivert. Temperatur-notatbøkene og JavaScript-eksemplet bruker Chat Completions, så der angis `githubmodels-*` og `reasoning_effort="none"` i stedet. Behold denne innstillingen når du sammenligner temperaturer. Eldre `max_completion_tokens` eksempler støttet ikke disse samplingskontrollene, og det tidligere Llama-valget for vertsdrift fases ut før skjæringsdatoen for gjennomgangen vår. For en modell som kjører med resonnering aktivert, bruk: `gpt-5-mini` Promptutforming
  - **Tydelige instruksjoner, eksempler og strukturert resultat** gjør jobben som samplingsinnstillingene tidligere gjorde. (se leksjon [04 – Promptutforming](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) Resonneringskontroller
  - **Parametere som resonneringsinnsats** og detaljnivå veier dybden på resonneringen opp mot forsinkelse og kostnader./Se

  veiledningen for GPT-6-parametere [og](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) støtte for Azure-resonnering [før du bytter modell. En modell som støtter resonnering, godtar ikke automatisk samplingskontroller. En lav tokenbegrensning omfatter også resonneringstokener, så disse korte øvelsene deaktiverer resonnering for å gi plass til synlig resultat.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) Oppgave

## I denne oppgaven kan du velge hva du vil bygge.

Her er noen forslag:

Juster oppskriftsgenerator-appen for å forbedre den ytterligere. Prøv ulike temperaturverdier og promptene for å se hva du kan finne på.

- Bygg en «studiepartner». Denne appen skal kunne svare på spørsmål om et emne, for eksempel Python. Du kan bruke prompter som «Hva er et bestemt emne i Python?», eller en prompt som ber den vise kode for et bestemt emne.
- Historiebot: Gjør historien levende ved å instruere boten til å spille en bestemt historisk person, og still den spørsmål om livet og samtiden til denne personen.
- Løsning

## Studiepartner

### Nedenfor finner du en startprompt. Se hvordan du kan bruke den og tilpasse den slik du ønsker.

Historiebot

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Her er noen prompter du kan bruke:

Kunnskapssjekk

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Hva gjør konseptet temperatur?

Det styrer hvor tilfeldig resultatet er.

1. Det styrer hvor langt svaret er.
1. Det styrer hvor mange tokener som brukes.
1. 🚀 Utfordring

## Når du jobber med oppgaven, kan du prøve ulike temperaturer, for eksempel 0, 0,5 og 1. Husk at 0 gir minst variasjon, mens 1 gir mest. Hvilken verdi fungerer best for appen din?

Godt jobbet

## Fortsett læringen! Når du har fullført denne leksjonen, kan du ta en titt på

samlingen vår for læring om generativ KI [for å fortsette å utvide kunnskapen din om generativ KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Gå videre til leksjon 7, der vi skal se på hvordan du kan!

bygge chatteapplikasjoner [bygge chatteapplikasjoner](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->