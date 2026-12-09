# Ustvarjanje aplikacij za generiranje besedila

[![Ustvarjanje aplikacij za generiranje besedila](../../../translated_images/sl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

V tem učnem programu ste doslej spoznali osnovne pojme, kot so pozivi, in celo celotno področje, imenovano »inženiring pozivov«. Številna orodja, s katerimi lahko komunicirate, kot so ChatGPT, Office 365, Microsoft Power Platform in druga, vam omogočajo uporabo pozivov za izvedbo različnih nalog.

Če želite takšno izkušnjo dodati v aplikacijo, morate razumeti pojme, kot so pozivi in generirana besedila, ter izbrati knjižnico, s katero boste delali. Prav to se boste naučili v tem poglavju.

## Uvod

V tem poglavju boste:

- Spoznali knjižnico openai in njene osnovne pojme.
- Z uporabo knjižnice openai izdelali aplikacijo za generiranje besedila.
- Spoznali, kako uporabiti pojme, kot so poziv, temperatura in žetoni, za izdelavo aplikacije za generiranje besedila.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Pojasniti, kaj je aplikacija za generiranje besedila.
- Z uporabo knjižnice openai izdelati aplikacijo za generiranje besedila.
- Aplikacijo konfigurirati tako, da uporablja več ali manj žetonov, in spremeniti temperaturo za raznolik izhod.

## Kaj je aplikacija za generiranje besedila?

Običajno ima aplikacija, ki jo izdelate, nekakšen vmesnik, kot je naslednji:

- Na ukaze. Konzolne aplikacije so značilen primer aplikacij, v katerih vnesete ukaz, aplikacija pa izvede nalogo. Primer: `git` je aplikacija, ki deluje na ukaze.
- Uporabniški vmesnik (UI). Nekatere aplikacije imajo grafične uporabniške vmesnike (GUI) , v katerih klikate gumbe, vnašate besedilo, izbirate možnosti in drugo.

### Omejitve konzolnih aplikacij in aplikacij z uporabniškim vmesnikom

Primerjajte jo z aplikacijo, ki deluje na ukaze in v katero vnesete ukaz:

- **Je omejena**. Ne morete vnesti poljubnega ukaza, temveč samo tiste, ki jih aplikacija podpira.
- **Določen jezik**. Nekatere aplikacije podpirajo več jezikov, vendar je aplikacija privzeto izdelana za določen jezik, tudi če lahko dodate podporo za druge jezike.

### Prednosti aplikacij za generiranje besedila

V čem se torej aplikacija za generiranje besedila razlikuje?

V aplikaciji za generiranje besedila imate več prilagodljivosti; niste omejeni na nabor ukazov ali določen jezik za vnos. Namesto tega lahko z aplikacijo komunicirate v naravnem jeziku. Dodatna prednost je, da že uporabljate vir podatkov, naučen na obsežnem korpusu informacij, medtem ko je tradicionalna aplikacija morda omejena na podatke v zbirki podatkov.

### Kaj lahko izdelam z aplikacijo za generiranje besedila?

Izdelate lahko marsikaj. Na primer:

- **Klepetalni robot**. Klepetalni robot, ki odgovarja na vprašanja o temah, kot sta vaše podjetje in njegovi izdelki, je lahko dobra izbira.
- **Pomočnik**. Veliki jezikovni modeli so odlični za naloge, kot so povzemanje besedila, pridobivanje vpogledov iz besedila, ustvarjanje besedil, kot so življenjepisi, in drugo.
- **Pomočnik za programiranje**. Glede na jezikovni model, ki ga uporabljate, lahko izdelate pomočnika za programiranje, ki vam pomaga pisati kodo. Pri pisanju kode si lahko na primer pomagate z izdelkom GitHub Copilot ali ChatGPT.

## Kako lahko začnem?

Najti morate način za povezavo z velikim jezikovnim modelom, kar običajno vključuje enega od naslednjih dveh pristopov:

- Uporabite API. V tem primeru ustvarite spletne zahteve s svojim pozivom in prejmete ustvarjeno besedilo.
- Uporabite knjižnico. Knjižnice poenostavijo klice API-ja in olajšajo njihovo uporabo.

## Knjižnice/SDK-ji

Za delo z velikimi jezikovnimi modeli je na voljo nekaj znanih knjižnic, na primer:

- **openai**, ta knjižnica olajša povezavo z vašim modelom in pošiljanje pozivov.

Obstajajo tudi knjižnice, ki delujejo na višji ravni, na primer:

- **Langchain**. Langchain je dobro poznan in podpira Python.
- **Semantic Kernel**. Semantic Kernel je Microsoftova knjižnica, ki podpira jezike C#, Python in Java.

## Prva aplikacija z uporabo knjižnice openai

Poglejmo, kako izdelati prvo aplikacijo, katere knjižnice potrebujemo in koliko je potrebno ter podobno.

### Namestitev knjižnice openai

Za interakcijo z OpenAI ali Azure OpenAI je na voljo veliko knjižnic. Uporabljate lahko tudi številne programske jezike, kot so C#, Python, JavaScript, Java in drugi. Odločili smo se za uporabo knjižnice za `openai` Python, zato jo bomo namestili z ukazom `pip` .

```bash
pip install openai
```

### Ustvarjanje vira

Izvedite naslednje korake:

- Ustvarite račun v Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Pridobite dostop do Azure OpenAI. Obiščite [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) in zaprosite za dostop.

  > [!NOTE]
  > V času pisanja tega besedila je treba za dostop do Azure OpenAI oddati prijavo.

- Namestite Python <https://www.python.org/>
- Ustvarite vir Azure OpenAI Service. Navodila za [ustvarjanje vira](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### iskanje ključa API in končne točke

Zdaj morate svoji knjižnici `openai` povedati, kateri ključ API naj uporabi. Če želite poiskati ključ API, odprite razdelek »Keys and Endpoint« v viru Azure OpenAI in kopirajte vrednost »Key 1«.

![Podokno vira »Keys and Endpoint« na portalu Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Ko ste te podatke kopirali, naročimo knjižnicam, naj jih uporabijo.

> [!NOTE]
> Ključ API je priporočljivo hraniti ločeno od kode. To lahko storite z uporabo okoljskih spremenljivk.
>
> - Nastavite okoljsko spremenljivko `OPENAI_API_KEY` na vrednost svojega ključa API.
>   `export OPENAI_API_KEY='sk-...'`

### Nastavitev konfiguracije Azure

Če uporabljate Azure OpenAI (ki je zdaj del Microsoft Foundry), konfiguracijo nastavite tako. Uporabimo standardni odjemalec `OpenAI` s končno točko Azure OpenAI, ki podpira Responses API in ne potrebuje `/openai/v1/` končne točke. `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Zgornja koda nastavi naslednje:

- `api_key`, to je vaš ključ API, ki ga najdete na portalu Azure ali Microsoft Foundry.
- `base_url`, to je končna točka vašega vira Foundry z dodanim `/openai/v1/` . Stabilna končna točka v1 deluje tako z OpenAI kot Azure OpenAI, brez `api_version` upravljanja.

> [!NOTE] > `os.environ` bere okoljske spremenljivke. Z njo lahko preberete okoljske spremenljivke, kot sta `AZURE_OPENAI_API_KEY` in `AZURE_OPENAI_ENDPOINT`. Te okoljske spremenljivke nastavite v terminalu ali z uporabo knjižnice, kot je `dotenv`.

## Generiranje besedila

Besedilo ustvarimo tako, da uporabimo Responses API prek metode `responses.create` . Tukaj je primer:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

V zgornji kodi ustvarimo odgovor in podamo model, ki ga želimo uporabiti, ter poziv. Nato izpišemo ustvarjeno besedilo z uporabo `response.output_text`.

### Večstopenjski pogovori

Responses API je primeren tako za generiranje besedila v enem koraku kot za večstopenjske klepetalne robote – za vzpostavitev pogovora podate seznam sporočil v `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Več o tej funkcionalnosti boste izvedeli v prihodnjem poglavju.

## Vaja – prva aplikacija za generiranje besedila

Zdaj, ko smo se naučili nastaviti in konfigurirati openai, je čas, da izdelate svojo prvo aplikacijo za generiranje besedila. Sledite tem korakom:

1. Ustvarite navidezno okolje in namestite openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Če uporabljate Windows, vnesite `venv\Scripts\activate` namesto `source venv/bin/activate`.

   > [!NOTE]
   > Poiščite ključ Azure OpenAI tako, da odprete [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) in poiščete `Open AI` ter izberete `Open AI resource` nato pa izberete `Keys and Endpoint` in kopirate vrednost `Key 1` .

1. Ustvarite datoteko _app.py_ in vanjo vnesite to kodo:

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
   > Če uporabljate običajni OpenAI (in ne Azure), uporabite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (brez `base_url`) ter podajte ime modela, na primer `gpt-5-mini` namesto imena uvedbe.

   Prikazal bi se moral izhod, podoben naslednjemu:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Različne vrste pozivov za različne namene

Zdaj veste, kako ustvariti besedilo s pozivom. Imate tudi delujoč program, ki ga lahko spreminjate in prilagajate za ustvarjanje različnih vrst besedila.

Pozive lahko uporabite za najrazličnejše naloge. Na primer:

- **Ustvarjanje določene vrste besedila**. Ustvarite lahko na primer pesem, vprašanja za kviz in podobno.
- **Iskanje informacij**. Pozive lahko uporabite za iskanje informacij, kot v naslednjem primeru: »Kaj pomeni CORS pri spletnem razvoju?«.
- **Ustvarjanje kode**. Pozive lahko uporabite za ustvarjanje kode, na primer za razvoj regularnega izraza za preverjanje veljavnosti e-poštnih naslovov, ali pa z njimi ustvarite celoten program, denimo spletno aplikacijo.

## Bolj praktičen primer uporabe: generator receptov

Predstavljajte si, da imate doma sestavine in bi radi nekaj skuhali. Za to potrebujete recept. Recepte lahko poiščete z iskalnikom ali pa za to uporabite velik jezikovni model.

Poziv bi lahko bil takšen:

> »Predlagaj mi 5 receptov za jedi z naslednjimi sestavinami: piščanec, krompir in korenje. Za vsak recept navedi vse uporabljene sestavine.«

Na podlagi zgornjega poziva bi lahko dobili podoben odgovor:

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

To je odličen rezultat, zdaj vem, kaj bom skuhal. Koristne izboljšave bi bile:

- Izločitev sestavin, ki jih ne maram ali na katere sem alergičen.
- Ustvarjanje nakupovalnega seznama, če doma nimam vseh sestavin.

Za zgornja primera dodajmo še en poziv:

> »Odstrani recepte s česnom, ker sem nanj alergičen, in ga nadomesti z nečim drugim. Ustvari tudi nakupovalni seznam za recepte, pri čemer upoštevaj, da imam doma že piščanca, krompir in korenje.«

Zdaj dobite nov rezultat, in sicer:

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

To je vaših pet receptov, v katerih ni česna, poleg tega pa imate še nakupovalni seznam, ki upošteva, kaj že imate doma.

## Vaja – izdelava generatorja receptov

Zdaj, ko smo preizkusili ta scenarij, napišimo kodo, ki bo izvedla prikazano. Sledite tem korakom:

1. Za izhodišče uporabite obstoječo datoteko _app.py_ .
1. Poiščite spremenljivko `prompt` in njeno kodo zamenjajte z naslednjo:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Če zdaj zaženete kodo, bi morali dobiti podoben izhod:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > OPOMBA: vaš veliki jezikovni model ni determinističen, zato so lahko rezultati ob vsakem zagonu programa različni.

   Odlično, poglejmo, kako lahko stvari izboljšamo. Kodo želimo narediti prilagodljivo, tako da bomo lahko spreminjali sestavine in število receptov.

1. Kodo spremenimo tako:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Če to kodo preizkusite, je lahko izhod videti takole:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Izboljšava z dodajanjem filtra in nakupovalnega seznama

Zdaj imamo delujočo aplikacijo, ki lahko ustvarja recepte in je prilagodljiva, saj se opira na uporabnikov vnos tako glede števila receptov kot uporabljenih sestavin.

Za nadaljnjo izboljšavo želimo dodati naslednje:

- **Filtriranje sestavin**. Omogočiti želimo filtriranje sestavin, ki jih ne maramo ali na katere smo alergični. To dosežemo tako, da uredimo obstoječi poziv in mu na koncu dodamo pogoj za filtriranje, kot sledi:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Zgoraj na konec poziva dodamo `{filter}` in od uporabnika zajamemo tudi vrednost filtra.

  Primer vnosa pri zagonu programa je lahko videti takole:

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

  Kot vidite, so bili vsi recepti z mlekom izločeni. Če pa ne prenašate laktoze, boste morda želeli izločiti tudi recepte s sirom, zato morate biti natančni.

- **Ustvarjanje nakupovalnega seznama**. Ustvariti želimo nakupovalni seznam, ki upošteva, kaj že imamo doma.

  To funkcionalnost bi lahko poskusili izvesti z enim pozivom ali pa jo razdelili na dva poziva. Poskusimo z drugim pristopom. Predlagamo dodaten poziv, vendar moramo za njegovo delovanje rezultat prvega poziva dodati kot kontekst drugemu.

  V kodi poiščite del, ki izpiše rezultat prvega poziva, in pod njega dodajte naslednjo kodo:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Upoštevajte naslednje:

  1. Nov poziv sestavimo tako, da mu dodamo rezultat prvega poziva:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Pošljemo novo zahtevo, pri tem pa upoštevamo tudi število žetonov, ki smo ga zahtevali v prvem pozivu; tokrat določimo, da je `max_output_tokens` enako 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Ko preizkusimo to kodo, dobimo naslednji izhod:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Izboljšajte svojo nastavitev

To, kar imamo za zdaj, je delujoča koda, vendar bi jo lahko še nekoliko prilagodili in izboljšali. Nekaj stvari, ki bi jih morali narediti:

- **Ločite skrivnosti od kode**, na primer ključ API. Skrivnosti ne sodijo v kodo, temveč jih je treba hraniti na varnem mestu. Za ločevanje skrivnosti od kode lahko uporabimo spremenljivke okolja in knjižnice, kot je `python-dotenv`, da jih naložimo iz datoteke. Tako bi to lahko izgledalo v kodi:

  1. Ustvarite datoteko `.env` z naslednjo vsebino:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Opomba: za Azure OpenAI v Microsoft Foundry morate namesto tega nastaviti naslednje spremenljivke okolja:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     V kodi bi spremenljivke okolja naložili takole:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Nekaj o dolžini žetonov**. Premisliti moramo, koliko žetonov potrebujemo za ustvarjanje želenega besedila. Žetoni stanejo, zato si moramo, kadar je mogoče, prizadevati za gospodarno rabo žetonov. Ali lahko na primer poziv oblikujemo tako, da porabimo manj žetonov?

  Število uporabljenih žetonov lahko spremenite s parametrom `max_output_tokens`. Če želite na primer uporabiti 100 žetonov, bi zapisali:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Eksperimentiranje s temperaturo**. Temperature doslej še nismo omenili, vendar je pomemben dejavnik, ki vpliva na delovanje našega programa. Višja kot je vrednost temperature, bolj naključen bo izhod. Nasprotno pa bo izhod tem bolj predvidljiv, čim nižja bo vrednost temperature. Premislite, ali želite, da se izhod spreminja.

  Temperaturo lahko spremenite s parametrom `temperature`. Če želite na primer uporabiti temperaturo 0,5, bi zapisali:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Opomba: čim bližje je vrednost 1,0, tem bolj raznolik je izhod.

- **Modeli za sklepanje ne uporabljajo parametra `temperature`**. To je pomembna sprememba v letu 2026. Trenutni modeli v Microsoft Foundry, ki niso zastareli, so **modeli za sklepanje** (družina GPT-5 in modeli serije o) – ti pa **ne podpirajo `temperature` ali `top_p`** (niti `max_tokens`; uporabite `max_output_tokens`). Če pošljete `temperature` modelu `gpt-5-mini`, boste prejeli napako »parameter not supported«. Če želite preizkusiti zgornji primer s temperaturo, ga torej usmerite na model, ki še podpira nastavitve vzorčenja – na primer odprti model **Llama**, kot je `Llama-3.3-70B-Instruct` iz [kataloga modelov Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), ki ga pokličete prek končne točke Foundry Models / Azure AI Inference (enako kot v primerih `githubmodels-*`). Pri modelih za sklepanje, kot je GPT-5, usmerjate izhod drugače:
  - **Oblikovanje pozivov** – jasna navodila, primeri in strukturiran izhod (glejte lekcijo [04 - Oblikovanje pozivov](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) nadomestijo nastavitve vzorčenja, ki so se uporabljale prej.
  - **Nastavitve sklepanja** – parametri, kot sta zahtevnost oziroma obširnost sklepanja, predstavljajo kompromis med globino sklepanja, zakasnitvijo in stroški.

  Skratka: `temperature`/`top_p` še vedno veljata za številne modele (Llama, Mistral, Phi in družino GPT-4.x, čeprav GPT-4.x postaja zastarela), vendar se razvoj pri modelih za sklepanje, kot je GPT-5, usmerja v oblikovanje pozivov in nastavitve sklepanja.

## Naloga

Za to nalogo lahko izberete, kaj boste ustvarili.

Nekaj predlogov:

- Še izboljšajte aplikacijo za ustvarjanje receptov. Preizkusite različne vrednosti temperature in pozive ter poglejte, kaj lahko ustvarite.
- Ustvarite »študijskega pomočnika«. Ta aplikacija bi morala znati odgovarjati na vprašanja o določeni temi, na primer o Pythonu. Lahko bi uporabili pozive, kot je »Kaj je določena tema v Pythonu?«, ali pa poziv, ki zahteva, naj prikaže kodo za določeno temo.
- Zgodovinski bot: oživite zgodovino tako, da botu naročite, naj igra določeno zgodovinsko osebnost, nato pa mu postavljajte vprašanja o njenem življenju in času.

## Rešitev

### Študijski pomočnik

Spodaj je začetni poziv. Oglejte si, kako ga lahko uporabite in prilagodite po svojih željah.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Zgodovinski bot

Tukaj je nekaj pozivov, ki jih lahko uporabite:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Preverjanje znanja

Kaj počne nastavitev temperature?

1. Nadzoruje, kako naključen je izhod.
1. Nadzoruje, kako dolg je odgovor.
1. Nadzoruje, koliko žetonov se uporabi.

## 🚀 Izziv

Med delom na nalogi preizkušajte različne vrednosti temperature: nastavite jo na 0, 0,5 in 1. Ne pozabite, da je pri 0 izhod najmanj raznolik, pri 1 pa najbolj. Katera vrednost najbolje deluje za vašo aplikacijo?

## Odlično opravljeno! Nadaljujte z učenjem

Po končani lekciji si oglejte našo [zbirko učnih gradiv o generativni UI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni UI!

Nadaljujte z lekcijo 7, v kateri si bomo ogledali, kako [ustvariti aplikacije za klepet](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->