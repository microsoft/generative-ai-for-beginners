# Ustvarjanje aplikacij za generiranje besedila

[![Ustvarjanje aplikacij za generiranje besedila](../../../translated_images/sl/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

V tem učnem načrtu ste doslej spoznali temeljne koncepte, kot so pozivi, in celo celotno področje, imenovano »inženirstvo pozivov«. Številna orodja, s katerimi lahko komunicirate, kot so ChatGPT, Office 365, Microsoft Power Platform in druga, podpirajo uporabo pozivov za izvajanje različnih nalog.

Če želite takšno izkušnjo dodati v aplikacijo, morate razumeti koncepte, kot so pozivi in dokončanja, ter izbrati knjižnico, s katero boste delali. Prav to se boste naučili v tem poglavju.

## Uvod

V tem poglavju boste:

- Spoznali knjižnico openai in njene temeljne koncepte.
- Z uporabo knjižnice openai izdelali aplikacijo za generiranje besedila.
- Razumeli, kako uporabiti koncepte, kot so poziv, temperatura in žetoni, za izdelavo aplikacije za generiranje besedila.

## Cilji učenja

Ob koncu te lekcije boste znali:

- Pojasniti, kaj je aplikacija za generiranje besedila.
- Z uporabo knjižnice openai izdelati aplikacijo za generiranje besedila.
- Aplikacijo nastaviti tako, da uporablja več ali manj žetonov, ter spremeniti temperaturo za raznolikejše rezultate.

## Kaj je aplikacija za generiranje besedila?

Običajno ima aplikacija, ki jo izdelate, nekakšen vmesnik, na primer:

- Na podlagi ukazov. Konzolne aplikacije so značilne aplikacije, v katerih vnesete ukaz, aplikacija pa izvede nalogo. Primer je `git` je aplikacija, ki deluje na podlagi ukazov.
- Uporabniški vmesnik (UI). Nekatere aplikacije imajo grafični uporabniški vmesnik (GUI) , v katerem klikate gumbe, vnašate besedilo, izbirate možnosti in podobno.

### Omejitve konzolnih aplikacij in aplikacij z uporabniškim vmesnikom

Primerjajte jo z aplikacijo, ki deluje na podlagi ukazov in v kateri vnesete ukaz:

- **Je omejena**. Ne morete vnesti poljubnega ukaza, temveč samo tiste, ki jih aplikacija podpira.
- **Omejena na jezik**. Nekatere aplikacije podpirajo več jezikov, vendar je aplikacija privzeto izdelana za določen jezik, čeprav ji lahko dodate podporo za druge jezike.

### Prednosti aplikacij za generiranje besedila

V čem se torej aplikacija za generiranje besedila razlikuje?

Aplikacija za generiranje besedila je prilagodljivejša, saj niste omejeni na določen nabor ukazov ali določen jezik vnosa. Z aplikacijo lahko namesto tega komunicirate v naravnem jeziku. Dodatna prednost je, da že komunicirate z virom podatkov, naučenim na obsežnem korpusu informacij, medtem ko je tradicionalna aplikacija lahko omejena na vsebino podatkovne zbirke.

### Kaj lahko izdelam z aplikacijo za generiranje besedila?

Izdelate lahko marsikaj. Na primer:

- **Klepetalni robot**. Klepetalni robot, ki odgovarja na vprašanja o temah, kot sta vaše podjetje in njegovi izdelki, je lahko dobra izbira.
- **Pomočnik**. Veliki jezikovni modeli so odlični za naloge, kot so povzemanje besedila, pridobivanje vpogledov iz besedila ter ustvarjanje besedil, kot so življenjepisi, in še veliko več.
- **Pomočnik za kodo**. Glede na jezikovni model, ki ga uporabljate, lahko izdelate pomočnika za kodo, ki vam pomaga pisati kodo. Pri pisanju kode si lahko na primer pomagate z izdelkom, kot je GitHub Copilot, pa tudi s ChatGPT.

## Kako začeti?

Poiskati morate način za povezavo z velikim jezikovnim modelom (LLM), kar običajno vključuje enega od naslednjih dveh pristopov:

- Uporaba API-ja. V tem primeru sestavite spletne zahteve s svojim pozivom in prejmete ustvarjeno besedilo.
- Uporaba knjižnice. Knjižnice poenostavijo klice API-ja in olajšajo njihovo uporabo.

Za Microsoft Foundry upoštevajte [nastavitve ponudnika in življenjskega cikla](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
pred uvedbo. Vzorec [samostojnega recepta za Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podpira uporabo dovoljenega ključa vira ali [preverjanje pristnosti Microsoft Entra ID brez ključa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Ta preklop načina preverjanja pristnosti velja samo za ta skript; zvezki in
primeri v TypeScriptu ohranjajo dokumentirano nastavitev na podlagi ključa.

## Knjižnice/SDK-ji

Za delo z velikimi jezikovnimi modeli je na voljo nekaj znanih knjižnic, kot so:

- **openai**, ta knjižnica omogoča preprosto povezavo z vašim modelom in pošiljanje pozivov.

Obstajajo tudi knjižnice na višji ravni, kot sta:

- **Langchain**. Langchain je dobro poznan in podpira Python.
- **Semantic Kernel**. Semantic Kernel je Microsoftova knjižnica, ki podpira jezike C#, Python in Java.

## Prva aplikacija z uporabo knjižnice openai

Oglejmo si, kako izdelati prvo aplikacijo, katere knjižnice potrebujemo, koliko je treba narediti in podobno.

### Namestitev knjižnice openai

Za interakcijo z OpenAI ali Azure OpenAI je na voljo veliko knjižnic. Uporabljate lahko tudi številne programske jezike, na primer C#, Python, JavaScript, Java in druge. Odločili smo se za uporabo `openai` knjižnice Python, zato jo bomo namestili z ukazom `pip` .

```bash
pip install openai
```

### Ustvarjanje vira

Izvesti morate naslednje korake:

- Ustvarite račun Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Pridobite dostop do Azure OpenAI. Obiščite [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) in zaprosite za dostop.

  > [!NOTE]
  > V času pisanja tega besedila morate zaprositi za dostop do Azure OpenAI.

- Namestite Python <https://www.python.org/>
- Ustvarite vir storitve Azure OpenAI. Navodila za [ustvarjanje vira](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Iskanje ključa API-ja in končne točke

Na tej točki morate knjižnici `openai` povedati, kateri ključ API-ja naj uporabi. Če želite poiskati ključ API-ja, v viru Azure OpenAI odprite razdelek »Keys and Endpoint« in kopirajte vrednost »Key 1«.

![Podokno vira Keys and Endpoint na portalu Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Ko kopirate te podatke, naročimo knjižnicam, naj jih uporabijo.

> [!NOTE]
> Priporočljivo je, da ključ API-ja hranite ločeno od kode. To lahko storite z uporabo spremenljivk okolja.
>
> - Nastavite spremenljivko okolja `OPENAI_API_KEY` na svoj ključ API-ja.
>   `export OPENAI_API_KEY='sk-...'`

### Nastavitev konfiguracije za Azure

Če uporabljate Azure OpenAI (ki je zdaj del Microsoft Foundry), konfiguracijo nastavite tako. Uporabljamo standardni odjemalec `OpenAI` za Azure OpenAI, usmerjen na končno točko `/openai/v1/` , ki deluje z API-jem Responses in ne potrebuje `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Zgornja koda nastavi naslednje:

- `api_key`, to je vaš ključ API-ja, ki ga najdete na portalu Azure ali Microsoft Foundry.
- `base_url`, to je končna točka vašega vira Foundry z dodanim `/openai/v1/` . Stabilna končna točka v1 deluje tako z OpenAI kot z Azure OpenAI in ne potrebuje `api_version` upravljanja.

> [!NOTE] > `os.environ` prebere spremenljivke okolja. Z njo lahko preberete spremenljivke okolja, kot sta `AZURE_OPENAI_API_KEY` in `AZURE_OPENAI_ENDPOINT`. Te spremenljivke okolja nastavite v terminalu ali z uporabo knjižnice, kot je `dotenv`.

## Ustvarjanje besedila

Besedilo ustvarimo tako, da uporabimo API Responses prek metode `responses.create` . Tukaj je primer:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

V zgornji kodi ustvarimo odgovor ter podamo model, ki ga želimo uporabiti, in poziv. Nato ustvarjeno besedilo izpišemo z uporabo `response.output_text`.

### Večkratni pogovori

API Responses je primeren tako za generiranje besedila v enem koraku kot za klepetalne robote z več koraki – navedete seznam sporočil v `input` , da sestavite pogovor:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Več o tej funkcionalnosti v prihodnjem poglavju.

## Vaja – vaša prva aplikacija za generiranje besedila

Zdaj, ko smo se naučili nastaviti in konfigurirati knjižnico openai, je čas, da izdelate svojo prvo aplikacijo za generiranje besedila. Sledite tem korakom:

1. Ustvarite navidezno okolje in namestite knjižnico openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Če uporabljate Windows, vnesite `venv\Scripts\activate` namesto `source venv/bin/activate`.

   > [!NOTE]
   > Poiščite ključ Azure OpenAI tako, da obiščete [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) in poiščete `Open AI` ter izberete `Open AI resource` nato pa izberete `Keys and Endpoint` in kopirate vrednost `Key 1` .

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
   > Če uporabljate običajni OpenAI (in ne Azure), uporabite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ne `base_url`) in namesto imena uvedbe podajte ime modela, kot je `gpt-6-luna` . Preverite [pregled življenjskega cikla za posameznega ponudnika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure in neposredna uporaba OpenAI imata različna časovna načrta.

   Prikazati bi se moral približno takšen rezultat:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Različne vrste pozivov za različne namene

Zdaj ste videli, kako ustvariti besedilo s pozivom. Imate tudi delujoč program, ki ga lahko spreminjate in prilagajate za ustvarjanje različnih vrst besedila.

Pozive lahko uporabite za najrazličnejše naloge. Na primer:

- **Ustvarjanje določene vrste besedila**. Ustvarite lahko na primer pesem, vprašanja za kviz itd.
- **Iskanje informacij**. Pozive lahko uporabite za iskanje informacij, kot v naslednjem primeru: »Kaj pomeni CORS pri spletnem razvoju?«
- **Ustvarjanje kode**. Pozive lahko uporabite za ustvarjanje kode, na primer za razvoj regularnega izraza za preverjanje e-poštnih naslovov. Zakaj ne bi ustvarili kar celotnega programa, kot je spletna aplikacija?

## Praktičnejši primer uporabe: generator receptov

Predstavljajte si, da imate doma sestavine in želite nekaj skuhati. Za to potrebujete recept. Recept lahko poiščete z iskalnikom ali pa za to uporabite veliki jezikovni model.

Poziv bi lahko zapisali takole:

> »Pokaži mi 5 receptov za jed z naslednjimi sestavinami: piščanec, krompir in korenje. Za vsak recept navedi vse uporabljene sestavine.«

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

Ta rezultat je odličen, saj vem, kaj skuhati. Na tej točki bi bile koristne naslednje izboljšave:

- Izločanje sestavin, ki jih ne maram ali na katere sem alergičen.
- Priprava nakupovalnega seznama, če doma nimam vseh sestavin.

Za zgornja primera dodajmo še en poziv:

> »Prosim, odstrani recepte s česnom, ker sem nanj alergičen, in ga nadomesti z nečim drugim. Pripravi tudi nakupovalni seznam za recepte, pri čemer upoštevaj, da imam piščanca, krompir in korenje že doma.«

Zdaj imate nov rezultat, in sicer:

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

To je vaših pet receptov brez česna in nakupovalni seznam, ki upošteva sestavine, ki jih že imate doma.

## Vaja – izdelava generatorja receptov

Zdaj, ko smo preizkusili scenarij, napišimo kodo, ki ustreza prikazanemu primeru. Sledite tem korakom:

1. Za izhodišče uporabite obstoječo datoteko _app.py_ .
1. Poiščite spremenljivko `prompt` in spremenite njeno kodo takole:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Če zdaj zaženete kodo, bi morali dobiti podoben rezultat:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > OPOMBA: vaš LLM je nedeterminističen, zato lahko ob vsakem zagonu programa dobite drugačne rezultate.

   Odlično, poglejmo, kako lahko zadeve izboljšamo. Kodo želimo narediti prilagodljivo, tako da lahko spreminjamo sestavine in število receptov.

1. Kodo spremenimo takole:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Preizkusni zagon kode bi lahko bil videti takole:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Izboljšava z dodajanjem filtra in nakupovalnega seznama

Zdaj imamo delujočo aplikacijo, ki lahko ustvari recepte in je prilagodljiva, saj upošteva uporabnikove vnose glede števila receptov in uporabljenih sestavin.

Za nadaljnjo izboljšavo želimo dodati naslednje:

- **Filtriranje sestavin**. Želimo imeti možnost izločiti sestavine, ki jih ne maramo ali na katere smo alergični. To spremembo lahko izvedemo tako, da uredimo obstoječi poziv in mu na koncu dodamo pogoj za filtriranje, kot je prikazano:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Zgoraj dodamo `{filter}` na konec poziva, vrednost filtra pa zajamemo tudi od uporabnika.

  Primer vnosa ob zagonu programa je lahko videti takole:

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

  Kot lahko vidite, so bili izločeni vsi recepti, ki vsebujejo mleko. Če pa ne prenašate laktoze, boste morda želeli izločiti tudi recepte s sirom, zato morate biti natančni.

- **Priprava nakupovalnega seznama**. Želimo pripraviti nakupovalni seznam, ki upošteva, kaj že imamo doma.

  To funkcionalnost bi lahko poskusili rešiti z enim samim pozivom ali pa jo razdelili na dva poziva. Poskusimo z drugim pristopom. Predlagamo dodajanje novega poziva, vendar moramo za to, da bo deloval, rezultat prvega poziva dodati kot kontekst drugega.

  V kodi poiščite del, ki izpiše rezultat prvega poziva, in pod njega dodajte naslednjo kodo:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Upoštevajte naslednje:

  1. Nov poziv sestavimo tako, da rezultatu prvega poziva dodamo nov poziv:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Ustvarimo novo zahtevo, pri tem pa upoštevamo tudi število žetonov, ki smo jih zahtevali v prvem pozivu, zato tokrat določimo `max_output_tokens` je 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Preizkusimo to kodo; rezultat je naslednji:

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

Za zdaj imamo delujočo kodo, vendar bi morali narediti nekaj prilagoditev, da bi stvari še izboljšali. Med drugim bi morali:

- **Ločiti skrivnosti od kode**, kot je ključ API-ja. Skrivnosti ne sodijo v kodo in shranjene morajo biti na varnem mestu. Za ločevanje skrivnosti od kode lahko uporabimo spremenljivke okolja in knjižnice, kot je `python-dotenv` za nalaganje iz datoteke. Tako bi bilo to videti v kodi:

  1. Ustvarite `.env` datoteko z naslednjo vsebino:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Upoštevajte, da morate za Azure OpenAI v okolju Microsoft Foundry namesto tega nastaviti naslednje spremenljivke okolja:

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

- **Nekaj besed o dolžini poziva**. Premisliti moramo, koliko žetonov potrebujemo za ustvarjanje želenega besedila. Žetoni stanejo, zato si moramo prizadevati, da jih porabimo čim manj. Ali lahko na primer poziv oblikujemo tako, da porabimo manj žetonov?

  Če želite spremeniti število uporabljenih žetonov, lahko uporabite `max_output_tokens` parameter. Če želite na primer uporabiti 100 žetonov, bi zapisali:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Eksperimentiranje s temperaturo**. Temperature doslej še nismo omenili, vendar je pomemben dejavnik, ki vpliva na delovanje našega programa. Višja kot je vrednost temperature, bolj naključen bo rezultat. Nasprotno pa je pri nižji vrednosti temperature rezultat bolj predvidljiv. Premislite, ali želite, da se vaši rezultati razlikujejo ali ne.

  Če želite spremeniti temperaturo, lahko uporabite `temperature` parameter. Če želite na primer uporabiti temperaturo 0,5, bi zapisali:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Upoštevajte, da so rezultati tem bolj raznoliki, čim bližje je vrednost 1,0.

- **Vzorčenje je odvisno od modela in nastavitve sklepanja**. Ti primeri uporabljajo `gpt-6-luna` z onemogočenim sklepanjem. Beležnice za `githubmodels-*` in vzorec JavaScript uporabljata Chat Completions, zato nastavita `reasoning_effort="none"` in `max_completion_tokens` namesto tega. To nastavitev ohranite pri primerjavi temperatur. Starejši `gpt-5-mini` vzorci niso podpirali teh kontrol vzorčenja, prejšnji izbor gostovanega modela Llama pa bo ukinjen pred rokom za naš pregled. Za model z omogočenim sklepanjem uporabite:
  - **Oblikovanje pozivov** – jasna navodila, primeri in strukturiran izhod (glejte lekcijo [04 – Oblikovanje pozivov](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) opravijo delo, ki so ga prej opravljali parametri vzorčenja.
  - **Kontrole sklepanja** – parametri, kot sta intenzivnost sklepanja/jedrnatost odgovora uravnotežita globino sklepanja z zakasnitvijo in stroški.

  Oglejte si [navodila za parametre GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) in [podporo za sklepanje v Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) pred zamenjavo modelov. Model, ki podpira sklepanje, ne sprejema samodejno tudi kontrol vzorčenja. Majhna omejitev števila žetonov vključuje tudi žetone za sklepanje, zato je v teh kratkih vajah sklepanje onemogočeno, da ostane dovolj prostora za vidni izhod.

## Naloga

Pri tej nalogi lahko izberete, kaj boste ustvarili.

Nekaj predlogov:

- Nadgradite aplikacijo za ustvarjanje receptov. Preizkušajte različne vrednosti temperature in pozive ter odkrijte, kaj lahko ustvarite.
- Ustvarite »učnega pomočnika«. Ta aplikacija bi morala znati odgovarjati na vprašanja o določeni temi, na primer o Pythonu. Uporabite lahko pozive, kot je »Kaj je določena tema v Pythonu?«, ali pa poziv, ki zahteva prikaz kode za določeno temo.
- Zgodovinski bot: oživite zgodovino tako, da botu naročite, naj igra določeno zgodovinsko osebnost, nato pa mu postavljajte vprašanja o njenem življenju in času.

## Rešitev

### Učni pomočnik

Spodaj je začetni poziv. Oglejte si, kako ga lahko uporabite in prilagodite svojim željam.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Zgodovinski bot

Uporabite lahko naslednje pozive:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Preverjanje znanja

Kaj počne nastavitev temperature?

1. Določa, kako naključen je rezultat.
1. Določa, kako dolg je odgovor.
1. Določa, koliko žetonov se uporabi.

## 🚀 Izziv

Pri delu na nalogi preizkusite različne vrednosti temperature: 0, 0,5 in 1. Ne pozabite, da je 0 najmanj raznolika vrednost, 1 pa najbolj. Katera vrednost se najbolje obnese v vaši aplikaciji?

## Odlično opravljeno! Nadaljujte z učenjem

Ko končate to lekcijo, si oglejte našo [zbirko gradiv za učenje generativne UI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni UI!

Pojdite na lekcijo 7, kjer si bomo ogledali, kako [ustvarjati klepetalne aplikacije](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->