# Teksti genereerimise rakenduste loomine

[![Teksti genereerimise rakenduste loomine](../../../translated_images/et/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Klõpsa ülaloleval pildil, et vaadata selle õppetunni videot)_

Siiani oled selle õppekava jooksul näinud, et on olemas põhimõisted nagu promptid ja isegi terve distsipliin nimega "promptide inseneriteadus". Paljud tööriistad, millega saad suhelda, nagu ChatGPT, Office 365, Microsoft Power Platform ja rohkem, toetavad sind promptide kasutamisel midagi saavutamaks.

Selleks, et lisada selline kogemus rakendusse, pead mõistma mõisteid nagu prompt, lõpetused ja valima raamistiku, millega töötada. Just seda sa õpidki selles peatükis.

## Sissejuhatus

Selles peatükis sa:

- Õpid openai raamatukogu ja selle põhimõisted.
- Ehitasid teksti genereerimise rakenduse kasutades openai.
- Saad teada, kuidas kasutada mõisteid nagu prompt, temperatuur ja tokenid teksti genereerimise rakenduse loomiseks.

## Õpieesmärgid

Selle õppetunni lõpus suudad:

- Selgitada, mis on teksti genereerimise rakendus.
- Ehita teksti genereerimise rakendus kasutades openai.
- Konfigureerida oma rakendust kasutama rohkem või vähem tokeneid ning muuta ka temperatuuri, et saada varieeruv väljund.

## Mis on teksti genereerimise rakendus?

Tavaliselt, kui sa ehitad rakenduse, siis on sellel mingi kasutajaliides nagu näiteks:

- Käskluspõhine. Konsoolirakendused on tüüpilised rakendused, kus sa sisestad käsu ja see täidab ülesande. Näiteks on `git` käskluspõhine rakendus.
- Kasutajaliides (UI). Mõnel rakendusel on graafiline kasutajaliides (GUI), kus sa klikid nuppe, sisestad teksti, valid valikuid ja rohkem.

### Konsooli- ja kasutajaliidese rakendused on piiratud

Võrdle seda käskluspõhise rakendusega, kus sa sisestad käsu:

- **See on piiratud**. Sa ei saa lihtsalt sisestada suvalist käsku, vaid ainult neid, mida rakendus toetab.
- **Keelespetsiifiline**. Mõned rakendused toetavad mitut keelt, kuid vaikimisi on rakendus ehitatud konkreetsele keelele, isegi kui saad lisada rohkem keeletoetust.

### Teksti genereerimise rakenduse eelised

Mis siis on teksti genereerimise rakendus erinev?

Teksti genereerimise rakenduses on sul suurem paindlikkus, sa ei ole piiratud kindlate käskude või mõne konkreetse sisendkeelega. Selle asemel saad kasutada loomulikku keelt rakendusega suhtlemiseks. Teine eelis on see, et sa juba suhtled andmeallikaga, mis on treenitud tohutu hulga info peal, samas kui traditsiooniline rakendus võib olla andmebaasis oleva sisuga piiratud.

### Mida saan ehitada teksti genereerimise rakendusega?

On palju asju, mida sa saad ehitada. Näiteks:

- **Vestlusrobot (chatbot)**. Vestlusrobot, mis vastab küsimustele teemadel, nagu sinu ettevõte ja selle tooted, võiks olla hea valik.
- **Abiline**. Suured keelemudelid sobivad hästi tekstide kokkuvõtmisel, tekstist arvamuste saamisel, tekstide nagu CV-de loomisel ja rohkem.
- **Koodiabiline**. Sõltuvalt kasutatavast keelemudelist saad ehitada koodiabilise, mis aitab sul koodi kirjutada. Näiteks võid kasutada tooteid nagu GitHub Copilot ning ka ChatGPT-d, et aidata koodi kirjutamisel.

## Kuidas alustada?

Pead leidma viisi, kuidas integreeruda suure keelemudeliga, mis tavaliselt tähendab kahte lähenemist:

- Kasuta API-t. Siin ehitad veebipäringuid oma promptidega ja saad genereeritud teksti tagasi.
- Kasuta raamatukogu. Raamatukogud aitavad kapseldada API kutsed ja teevad nende kasutamise lihtsamaks.

## Raamatukogud/SDK-d

On mõned tuntud raamatukogud suure keelemudeliga töötamiseks, näiteks:

- **openai**, see raamatukogu teeb lihtsaks ühenduse loomise mudeliga ja promptide saatmise.

Siis on ka kõrgemas kihis töötavaid raamatukogusid nagu:

- **Langchain**. Langchain on tuntud ja toetab Pythoni.
- **Semantic Kernel**. Semantic Kernel on Microsofti raamatukogu, mis toetab keeli C#, Python ja Java.

## Esimene rakendus openai abil

Vaatame, kuidas me saame luua oma esimese rakenduse, mida raamatukogusid meil vaja on, kui palju on vaja ja rohkem.

### paigalda openai

On palju raamatukogusid OpenAI või Azure OpenAI-ga suhtlemiseks. Võimalik on kasutada erinevaid programmeerimiskeeli nagu C#, Python, JavaScript, Java ja rohkem. Me valisime kasutada `openai` Python raamatukogu, seega kasutame `pip` selle paigaldamiseks.

```bash
pip install openai
```

### Loo ressurss

Pead täitma järgmised sammud:

- Loo konto Azure'is [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Saa ligipääs Azure OpenAI-le. Mine [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ja taotle juurdepääsu.

  > [!NOTE]
  > Kirjutamise hetkel pead saotma Azure OpenAI kasutamiseks taotluse.

- Paigalda Python <https://www.python.org/>
- Loo Azure OpenAI teenuse ressurss. Vaata juhtnööre, kuidas [luua ressurssi](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Leia API võti ja lõpp-punkt

Nüüd pead sa ütlema oma `openai` raamatukogule, millist API võtit kasutada. API võtme leidmiseks mine oma Azure OpenAI ressursi jaotisse "Keys and Endpoint" ja kopeeri sealt "Key 1" väärtus.

![Keys and Endpoint ressurss Azure portaalis](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nüüd, kui sul on see info kopeeritud, juhendame raamatukogusid selle kasutamiseks.

> [!NOTE]
> Tasub hoida oma API võti eraldi koodist. Seda saab teha keskkonnamuutujate abil.
>
> - Sea keskkonnamuutuja `OPENAI_API_KEY` oma API võtmele.
>   `export OPENAI_API_KEY='sk-...'`

### Azure konfiguratsiooni seadistamine

Kui kasutad Azure OpenAI-d (nüüd osa Microsoft Foundryst), siis nii seadistad konfiguratsiooni. Kasutame standardset `OpenAI` klienti, mis osutab Azure OpenAI `/openai/v1/` lõpp-punktile, mis töötab Responses API-ga ja mis ei vaja `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ülal seadistame järgmist:

- `api_key`, see on sinu API võti, mida leiad Azure Portaalist või Microsoft Foundry portaalist.
- `base_url`, see on sinu Foundry ressursi lõpp-punkt, mille lõpus on `/openai/v1/`. Stabiilne v1 lõpp-punkt töötab nii OpenAI kui Azure OpenAI puhul ilma `api_version` halduseta.

> [!NOTE] > `os.environ` loeb keskkonnamuutujad. Sa võid seda kasutada keskkonnamuutujate nagu `AZURE_OPENAI_API_KEY` ja `AZURE_OPENAI_ENDPOINT` lugemiseks. Sea need keskkonnamuutujad oma terminalis või kasuta raamatukogu nagu `dotenv`.

## Teksti genereerimine

Teksti genereerimise viis on kasutada Responses API-d meetodi `responses.create` kaudu. Näide:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Ülaltoodud koodis loome vastuse ja edastame mudeli, mida soovime kasutada ja prompti. Siis trükime genereeritud teksti läbi `response.output_text`.

### Mitme sammuga vestlused

Responses API sobib hästi nii ühe sammuga teksti genereerimiseks kui mitme sammuga vestlusrobotiteks - sa annad sõnumite nimekirja `input`, et üles ehitada vestlus:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Selle funktsionaalsuse kohta rohkem tulevases peatükis.

## Harjutus - sinu esimene teksti genereerimise rakendus

Nüüd, kui oleme õppinud openai seadistamist ja konfigureerimist, on aeg ehitada oma esimene teksti genereerimise rakendus. Rakenduse ehitamiseks järgi neid samme:

1. Loo virtuaalne keskkond ja paigalda openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Kui kasutad Windowsi, kirjuta `venv\Scripts\activate` asemel `source venv/bin/activate`.

   > [!NOTE]
   > Leia oma Azure OpenAI võti, minnes [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ja otsides `Open AI`, vali `Open AI resource` ja seejärel vali `Keys and Endpoint` ning kopeeri `Key 1` väärtus.

1. Loo fail _app.py_ ja pane sinna järgmine kood:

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
   > Kui kasutad puhtalt OpenAI-d (mitte Azure), kasuta `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ilma `base_url`) ja edasta mudeli nimi nagu `gpt-5-mini` mitte paigutuse nimi.

   Sa peaksid nägema väljundit nagu allpool:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Erinevat tüüpi promptid, erinevate asjade jaoks

Nüüd, kui nägid, kuidas genereerida teksti prompti abil. Sul on isegi programm käimas, mida saad muuta ja kohandada, et genereerida erinevat tüüpi tekste.

Promptid sobivad kõiksugu ülesanneteks. Näiteks:

- **Genereeri tekstiliik**. Näiteks võid genereerida luuletust, viktoriiniküsimusi jne.
- **Otsi infot**. Kasuta prompti info otsimiseks, nagu näiteks 'Mida tähendab CORS veebiarenduses?'.
- **Genereeri koodi**. Kasuta prompti koodi genereerimiseks, näiteks regulaaravaldiste juurde e-kirjade valideerimiseks või miks mitte kogu programmi genereerimiseks, nagu veebirakendus?

## Praktilisem näide: retseptide generaator

Kujuta ette, et sul on kodus koostisosad ja tahad midagi süüa teha. Selleks vajad retsepti. Retseptide leidmiseks võid kasutada otsingumootorit või kasutada suure keelemudeli abi.

Sa võid kirjutada prompti nii:

> "Näita mulle 5 retsepti roale järgmiste koostisosadega: kana, kartulid ja porgandid. Iga retsepti kohta loetle kõik kasutatud koostisosad."

Selle prompti sisendi põhjal võid saada vastuse, mis on sarnane:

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

Selle tulemusega on suurepärane, ma tean, mida süüa teha. Sellel hetkel, mis võiks olla kasulikud täiustused, on:

- Filtreerida välja koostisosad, mida ma ei armasta või millele olen allergiline.
- Genereerida ostunimekiri juhuks, kui mul ei ole kõiki koostisosi kodus.

Nende juhtumite jaoks lisame järgmise prompti:

> "Palun eemalda retseptid, mis sisaldavad küüslauku, kuna olen selle suhtes allergiline, asenda see millegi muuga. Samuti palun genereeri ostunimekiri retseptide jaoks, arvestades, et mul on juba kana, kartulid ja porgandid kodus olemas."

Nüüd on sul uus tulemus, nimelt:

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

Need on sinu viis retsepti, kuhu ei sisaldu küüslauk ja sul on ka ostunimekiri lähtudes sellest, mis sul juba kodus olemas on.

## Harjutus - ehita retseptide generaator

Nüüd, kui mängisime läbi stsenaariumi, kirjutame koodi, mis vastab demonstreeritud situatsioonile. Selleks järgi neid samme:

1. Kasuta olemasolevat _app.py_ faili lähtepunktina
1. Leia muutuja `prompt` ja muuda selle koodi järgmiselt:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Kui nüüd koodi jooksutad, peaksid nägema väljundit, mis on umbes selline:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > MÄRKUS, sinu LLM on mittedeterministlik, seega võid saada iga programmi jooksmisega erinevaid tulemusi.

   Suurepärane, vaatame, kuidas saame asju parandada. Asjade parandamiseks tahame, et kood oleks paindlik, nii et koostisosade ja retseptide arv oleks muudetav.

1. Muudame koodi järgmiselt:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Koodi testimiseks võiks see välja näha nii:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Täienda lisades filtrit ja ostunimekirja

Nüüd on sul töötav rakendus, mis suudab retsepte koostada ning on paindlik, kuna tugineb kasutaja sisendile nii retseptide arvu kui kasutatud koostisosade kohta.

Edasiseks täiustamiseks tahame lisada järgmist:

- **Filtreeri välja koostisosad**. Tahame olla võimelised välja filtreerima koostisosad, mida me ei armasta või mille suhtes oleme allergilised. Selle muudatuse saavutamiseks saame oma olemasolevat prompti redigeerida ja lisada lõpule filtritingimuse järgmiselt:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ülal lisame prompti lõppu `{filter}` ja võtame ka kasutaja filtriväärtuse.

  Selle programmi käivitamise näidis sisend võib nüüd välja näha selline:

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

  Nagu näha, kõik retseptid, mis sisaldasid piima, on välja filtreeritud. Kui oled laktoosi talumatu, võid tahtagi filtreerida ka juustu sisaldavad retseptid, seega on tähtis olla konkreetne.

- **Genereeri ostunimekiri**. Tahame genereerida ostunimekirja, võttes arvesse, mis meil juba kodus olemas on.

  Selle funktsionaalsuse jaoks võime kas proovida lahendada see kõik ühes promptis või jagada kaheks promptiks. Proovime teist lähenemist. Siin soovitame lisada lisaprompti, kuid selleks, et see töötaks, peame esimese prompti tulemuse lisama kontekstina teise prompti juurde.

  Leia koodist osa, mis trükib välja esimese prompti tulemuse ja lisa järgmine kood sellele alla:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Pane tähele järgmist:

  1. Ehitasime uue prompti, lisades esimese prompti tulemus uue prompti sisse:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Teeme uue päringu, võttes arvesse ka esimese prompti puhul soovitud tokenite arvu, sel korral ütleme, et `max_output_tokens` on 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Selle koodi proovides jõuame nüüd järgmise väljundini:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Paranda oma seadistust

Seni oleme teinud koodi, mis töötab, kuid on mõned parandused, mida peaksime tegema, et asju veelgi paremini muuta. Mõned asjad, mida peaksime tegema, on:

- **Saladuste eraldamine koodist**, nagu API võti. Saladused ei kuulu koodi ja neid peaks hoidma turvalises kohas. Saladuste eraldamiseks koodist saame kasutada keskkonnamuutujaid ja teeke nagu `python-dotenv`, et laadida neid failist. Siin on, kuidas see koodis välja näeks:

  1. Loo `.env` fail järgmise sisuga:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Märkus, Azure OpenAI puhul Microsoft Foundrys peate selle asemel seadistama järgmised keskkonnamuutujad:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Koodis laadiksite keskkonnamuutujad niimoodi:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Sõna tokenite pikkusest**. Peaksime arvestama, kui palju tokeneid vajame teksti genereerimiseks, mida soovime. Tokendid maksavad raha, seega peaksime võimalikult vähe tokeneid kasutama. Näiteks, kas saame prompti nii sõnastada, et kasutada vähem tokeneid?

  Tokside arvu muutmiseks võite kasutada parameetrit `max_output_tokens`. Näiteks, kui soovite kasutada 100 tokenit, teeksite nii:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Temperatuuri katsetamine**. Temperatuur on asi, millest me pole seni rääkinud, kuid see on oluline meie programmi töö kontekstis. Kõrgem temperatuur teeb väljundi juhuslikumaks. Vastupidi, madalam temperatuur teeb väljundi ettearvamatumaks. Mõelge, kas soovite, et väljund varieeruks või mitte.

  Temperatuuri muutmiseks võite kasutada parameetrit `temperature`. Näiteks, kui soovite kasutada temperatuuri 0.5, teeksite nii:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Märkus, mida lähemal 1.0, seda varieeruvam on väljund.

- **Loogikamudelid ei kasuta `temperature`**. See on oluline 2026. aasta muudatus. Praegused, mittepõhjendatud mudelid Microsoft Foundry's on **loogikamudelid** (GPT-5 perekond, o-seeria) - ja need **ei toeta `temperature` ega `top_p`** (ega ka `max_tokens`; kasuta `max_output_tokens`). Kui sa saadad `temperature` aadressile `gpt-5-mini`, saad veateate "parameeter ei ole toetatud". Nii et selleks, et proovida ülaltoodud temperatuuri näidet, suuna see mudelile, mis toetab ikka veel proovivõtu juhtnuppe - näiteks avatud **Llama** mudel nagu `Llama-3.3-70B-Instruct` Microsoft Foundry mudeli kataloogist [Microsoft Foundry model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), kasutades Foundry Models / Azure AI Inference lõpp-punkti (samal viisil nagu `githubmodels-*` näidised). Loogikamudelite puhul nagu GPT-5 juhid väljundit teistmoodi:
  - **Käsu konstrueerimine** - selged juhised, näited ja struktureeritud väljund (vt õppetund [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) täidavad töö, mida proovivõtu nupud varem tegid.
  - **Loogikajuhid** - parameetrid nagu arutluspüüe/volüümsus tasakaalustavad mõtlemise sügavust latentsuse ja kulu vastu.

  Lühidalt: `temperature`/`top_p` on endiselt kehtivad paljudel mudelitel (Llama, Mistral, Phi ja GPT-4.x perekond - kuigi GPT-4.x on vananemas), kuid suund on käsu konstrueerimine + loogikajuhid loogikamudelitele nagu GPT-5.

## Ülesanne

Selle ülesande jaoks võid valida, mida ehitada.

Siin on mõned soovitused:

- Täienda retseptide generaatori rakendust, et seda veelgi paremaks teha. Mängi temperatuuriga ja promptidega, et näha, mida saad luua.
- Ehita "õppekaaslane". Selle rakenduse peaks suutma vastata küsimustele teema kohta, näiteks Python, võid kasutada prompt'e nagu "Mis on teatud teema Pythoni keeles?", või võid lisada prompti, mis ütleb, näita mulle koodi teatud teema kohta jne.
- Ajaloo bot, too ajalugu ellu, palu botil mängida teatud ajaloolist tegelast ja esita talle küsimusi tema elu ja aja kohta.

## Lahendus

### Õppekaaslane

Allpool on stardiprompt, vaata, kuidas saad seda kasutada ja kohandada vastavalt oma soovile.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Ajaloo bot

Siin on mõned prompt'id, mida sa võiksid kasutada:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Teadmiste kontroll

Mida teeb mõiste temperatuur?

1. See kontrollib, kui juhuslik väljund on.
1. See kontrollib, kui pikk vastus on.
1. See kontrollib, kui palju tokeneid kasutatakse.

## 🚀 Väljakutse

Töö käigus proovi temperatuuri varieerida, seadista see 0, 0.5 ja 1 peale. Pea meeles, et 0 on kõige vähem varieeruv ja 1 kõige rohkem. Milline väärtus töötab sinu rakenduse puhul kõige paremini?

## Väga hea töö! Jätka õppimist

Pärast selle õppetunni lõpetamist vaata meie [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), et jätkata oma Generatiivse AI teadmiste täiustamist!

Mine üle õppetund 7 juurde, kus vaatame, kuidas [ehitada vestlusrakendusi](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->