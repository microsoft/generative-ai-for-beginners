# Tvorba aplikácií na generovanie textu

[![Tvorba aplikácií na generovanie textu](../../../translated_images/sk/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknutím na obrázok vyššie si pozrite video tejto lekcie)_

V tomto učebnom pláne ste sa už stretli so základnými pojmami, ako sú prompty, a dokonca s celým odborom nazývaným „prompt engineering“. Mnohé nástroje, s ktorými môžete pracovať, napríklad ChatGPT, Office 365, Microsoft Power Platform a ďalšie, podporujú používanie promptov na dosiahnutie rôznych cieľov.

Ak chcete pridať takúto skúsenosť do aplikácie, musíte porozumieť pojmom, ako sú prompty a dokončenia, a vybrať si knižnicu, s ktorou budete pracovať. Presne to sa naučíte v tejto kapitole.

## Úvod

V tejto kapitole:

- Oboznámite sa s knižnicou openai a jej základnými pojmami.
- Vytvoríte aplikáciu na generovanie textu pomocou knižnice openai.
- Pochopíte, ako používať pojmy ako prompt, teplota a tokeny pri tvorbe aplikácie na generovanie textu.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Vysvetliť, čo je aplikácia na generovanie textu.
- Vytvoriť aplikáciu na generovanie textu pomocou knižnice openai.
- Nakonfigurovať aplikáciu tak, aby používala viac alebo menej tokenov, a tiež zmeniť teplotu na dosiahnutie rôznorodých výstupov.

## Čo je aplikácia na generovanie textu?

Aplikácia, ktorú vytvárate, má zvyčajne nejaké rozhranie, napríklad:

- Založené na príkazoch. Konzolové aplikácie sú typickým príkladom aplikácií, v ktorých zadáte príkaz a aplikácia vykoná úlohu. Napríklad aplikácia `git` je založená na príkazoch.
- Používateľské rozhranie (používateľské rozhranie). Niektoré aplikácie majú grafické používateľské rozhrania (grafické používateľské rozhrania) , v ktorých klikáte na tlačidlá, zadávate text, vyberáte možnosti a podobne.

### Konzolové aplikácie a aplikácie s používateľským rozhraním sú obmedzené

Porovnajte to s aplikáciou založenou na príkazoch, v ktorej zadávate príkaz:

- **Má obmedzenia**. Nemôžete zadať ľubovoľný príkaz, iba tie, ktoré aplikácia podporuje.
- **Závislosť od jazyka**. Niektoré aplikácie podporujú mnoho jazykov, ale predvolene sú vytvorené pre konkrétny jazyk, aj keď možno pridať podporu ďalších jazykov.

### Výhody aplikácií na generovanie textu

V čom sa teda aplikácia na generovanie textu líši?

V aplikácii na generovanie textu máte väčšiu flexibilitu a neobmedzuje vás pevne stanovená množina príkazov ani konkrétny jazyk vstupu. Namiesto toho môžete s aplikáciou komunikovať prirodzeným jazykom. Ďalšou výhodou je, že už pracujete so zdrojom údajov natrénovaným na rozsiahlom korpuse informácií, zatiaľ čo tradičná aplikácia môže byť obmedzená obsahom databázy.

### Čo môžem vytvoriť pomocou aplikácie na generovanie textu?

Môžete vytvoriť mnoho vecí. Napríklad:

- **Chatbot**. Chatbot odpovedajúci na otázky o témach, ako je vaša spoločnosť a jej produkty, môže byť vhodným riešením.
- **Pomocník**. Veľké jazykové modely sú skvelé na úlohy, ako je sumarizácia textu, získavanie poznatkov z textu, tvorba textov, napríklad životopisov, a ďalšie.
- **Asistent na programovanie**. V závislosti od použitého jazykového modelu môžete vytvoriť asistenta na programovanie, ktorý vám pomáha písať kód. Môžete napríklad použiť produkt, ako je GitHub Copilot, alebo ChatGPT.

## Ako začať?

Najprv si musíte nájsť spôsob, ako integrovať veľký jazykový model (LLM), čo zvyčajne zahŕňa tieto dva prístupy:

- Použite rozhranie API. Vytvárate webové požiadavky s promptom a získavate vygenerovaný text.
- Použite knižnicu. Knižnice zapuzdrujú volania rozhrania API a uľahčujú ich používanie.

V prípade Microsoft Foundry postupujte podľa pokynov na [nastavenie poskytovateľa a životného cyklu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
pred nasadením. Ukážka [samostatného receptu v Pythone](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podporuje buď povolený kľúč zdroja, alebo [bezklúčové overovanie Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Toto prepnutie spôsobu overovania sa vzťahuje iba na tento skript; zápisníky a
príklady v TypeScripte si zachovávajú zdokumentované nastavenie založené na kľúči.

## Knižnice/Súpravy SDK

Existuje niekoľko známych knižníc na prácu s veľkými jazykovými modelmi, napríklad:

- **openai**, Táto knižnica uľahčuje pripojenie k modelu a odosielanie promptov.

Existujú aj knižnice, ktoré fungujú na vyššej úrovni, napríklad:

- **Langchain**. Langchain je známa knižnica s podporou jazyka Python.
- **Semantic Kernel**. Semantic Kernel je knižnica od spoločnosti Microsoft, ktorá podporuje jazyky C#, Python a Java.

## Prvá aplikácia pomocou openai

Pozrime sa, ako vytvoriť našu prvú aplikáciu, aké knižnice potrebujeme, koľko práce to vyžaduje a podobne.

### Inštalácia openai

Existuje mnoho knižníc na prácu s OpenAI alebo Azure OpenAI. Použiť možno aj množstvo programovacích jazykov, napríklad C#, Python, JavaScript, Java a ďalšie. Rozhodli sme sa použiť `openai` knižnicu Python, takže na jej inštaláciu použijeme `pip` .

```bash
pip install openai
```

### Vytvorenie zdroja

Vykonajte nasledujúce kroky:

- Vytvorte si konto v Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Získajte prístup k Azure OpenAI. Prejdite na stránku [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) a požiadajte o prístup.

  > [!NOTE]
  > V čase písania tohto textu je potrebné požiadať o prístup k Azure OpenAI.

- Nainštalujte Python <https://www.python.org/>
- Vytvorte zdroj Azure OpenAI Service. Informácie o vytvorení zdroja nájdete v tejto príručke: [vytvorenie zdroja](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Vyhľadanie kľúča rozhrania API a koncového bodu

V tomto bode musíte svojej knižnici `openai` povedať, ktorý kľúč rozhrania API má používať. Kľúč nájdete v časti „Keys and Endpoint“ svojho zdroja Azure OpenAI a skopírujte hodnotu „Key 1“.

![Panel zdroja Keys and Endpoint na portáli Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Keď máte tieto informácie skopírované, nastavme knižnice tak, aby ich používali.

> [!NOTE]
> Kľúč rozhrania API je vhodné oddeliť od kódu. Môžete to urobiť pomocou premenných prostredia.
>
> - Nastavte premennú prostredia `OPENAI_API_KEY` na hodnotu svojho kľúča rozhrania API.
>   `export OPENAI_API_KEY='sk-...'`

### Nastavenie konfigurácie Azure

Ak používate Azure OpenAI (teraz súčasť Microsoft Foundry), konfiguráciu nastavíte takto. Používame štandardného klienta `OpenAI` smerovaného na koncový bod Azure OpenAI `/openai/v1/` , ktorý funguje s rozhraním Responses API a nevyžaduje žiadnu `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Vyššie nastavujeme nasledujúce hodnoty:

- `api_key`, váš kľúč rozhrania API, ktorý nájdete na portáli Azure alebo Microsoft Foundry.
- `base_url`, koncový bod vášho zdroja Foundry s pridaným `/openai/v1/` . Stabilný koncový bod v1 funguje v OpenAI aj Azure OpenAI bez potreby `api_version` správy.

> [!NOTE] > `os.environ` číta premenné prostredia. Môžete ho použiť na čítanie premenných prostredia, ako sú `AZURE_OPENAI_API_KEY` a `AZURE_OPENAI_ENDPOINT`. Tieto premenné prostredia nastavte v termináli alebo pomocou knižnice, ako je `dotenv`.

## Generovanie textu

Text sa generuje pomocou rozhrania Responses API prostredníctvom metódy `responses.create` . Tu je príklad:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Vo vyššie uvedenom kóde vytvoríme odpoveď a odovzdáme model, ktorý chceme použiť, spolu s promptom. Vygenerovaný text potom vypíšeme pomocou `response.output_text`.

### Viacnásobné konverzácie

Rozhranie Responses API sa hodí na generovanie textu v jednom kroku aj na chatboty s viacerými krokmi – poskytnutím zoznamu správ v `input` môžete vytvoriť konverzáciu:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Viac o tejto funkcii v nadchádzajúcej kapitole.

## Cvičenie – vaša prvá aplikácia na generovanie textu

Teraz, keď už vieme, ako nastaviť a nakonfigurovať openai, je čas vytvoriť vašu prvú aplikáciu na generovanie textu. Postupujte takto:

1. Vytvorte virtuálne prostredie a nainštalujte openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > V systéme Windows zadajte `venv\Scripts\activate` namiesto `source venv/bin/activate`.

   > [!NOTE]
   > Vyhľadajte svoj kľúč Azure OpenAI tak, že prejdete na [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) a vyhľadáte `Open AI` a vyberiete položku `Open AI resource` a potom vyberiete položku `Keys and Endpoint` a skopírujete hodnotu `Key 1` .

1. Vytvorte súbor _app.py_ a vložte doň nasledujúci kód:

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
   > Ak používate bežné OpenAI (a nie Azure), použite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (a nie `base_url`) a odovzdajte názov modelu, napríklad `gpt-6-luna` namiesto názvu nasadenia. Skontrolujte [kontrolu životného cyklu špecifickú pre poskytovateľa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure a priame OpenAI majú odlišné plány.

   Mali by ste vidieť výstup podobný tomuto:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Rôzne typy promptov na rôzne účely

Teraz už viete, ako generovať text pomocou promptu. Máte spustený program, ktorý môžete upravovať a meniť tak, aby generoval rôzne typy textu.

Prompty možno použiť na najrôznejšie úlohy. Napríklad:

- **Generovanie určitého typu textu**. Môžete napríklad generovať báseň, otázky do kvízu a podobne.
- **Vyhľadávanie informácií**. Pomocou promptov môžete vyhľadávať informácie, napríklad ako v tomto príklade: „Čo znamená CORS pri vývoji webových aplikácií?“
- **Generovanie kódu**. Pomocou promptov môžete generovať kód, napríklad vytvoriť regulárny výraz na overovanie e-mailových adries alebo dokonca celý program, napríklad webovú aplikáciu.

## Praktickejší prípad použitia: generátor receptov

Predstavte si, že máte doma suroviny a chcete niečo uvariť. Potrebujete teda recept. Recepty môžete hľadať vo vyhľadávači alebo na to môžete použiť veľký jazykový model.

Môžete napísať napríklad takýto prompt:

> „Ukáž mi 5 receptov na jedlo z týchto surovín: kuracie mäso, zemiaky a mrkva. Pri každom recepte uveď všetky použité suroviny.“

Na základe uvedeného promptu môžete dostať odpoveď podobnú tejto:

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

Výsledok je skvelý, už viem, čo uvariť. V tejto chvíli by sa dali užitočne doplniť tieto vylepšenia:

- Vynechať suroviny, ktoré mi nechutia alebo na ktoré som alergický.
- Vytvoriť nákupný zoznam pre prípad, že nemám doma všetky suroviny.

V uvedených prípadoch pridajme ďalší prompt:

> „Odstráň, prosím, recepty s cesnakom, pretože som naň alergický, a nahraď ho niečím iným. Vytvor tiež nákupný zoznam surovín pre recepty a zohľadni, že kuracie mäso, zemiaky a mrkvu už mám doma.“

Teraz máte nový výsledok, a to:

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

Tu je vašich päť receptov bez cesnaku a tiež nákupný zoznam, ktorý zohľadňuje suroviny, ktoré už máte doma.

## Cvičenie – vytvorte generátor receptov

Teraz, keď sme si prešli jeden scenár, napíšme kód, ktorý ho uskutoční. Postupujte takto:

1. Použite existujúci súbor _app.py_ ako východiskový bod
1. Nájdite premennú `prompt` a nahraďte jej kód nasledujúcim:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ak teraz spustíte kód, mali by ste vidieť podobný výstup:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > POZNÁMKA: Výsledky vášho veľkého jazykového modelu nie sú deterministické, takže pri každom spustení programu môžete dostať iné výsledky.

   Výborne, pozrime sa, ako to môžeme vylepšiť. Chceme, aby bol kód flexibilný, a preto by sa mali dať meniť suroviny aj počet receptov.

1. Upravme kód takto:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Skúšobné spustenie kódu môže vyzerať takto:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Vylepšenie pomocou filtrovania a nákupného zoznamu

Teraz máme funkčnú aplikáciu, ktorá dokáže vytvárať recepty a je flexibilná, pretože vychádza zo vstupov používateľa, a to z počtu receptov aj z použitých surovín.

Ďalším vylepšením bude doplnenie týchto funkcií:

- **Filtrovanie surovín**. Chceme mať možnosť vynechať suroviny, ktoré nám nechutia alebo na ktoré sme alergickí. Na dosiahnutie tejto zmeny môžeme upraviť existujúci prompt a pridať na jeho koniec podmienku filtrovania, napríklad takto:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Vyššie pridávame `{filter}` na koniec promptu a tiež načítame hodnotu filtra od používateľa.

  Ukážkový vstup pri spustení programu teraz môže vyzerať takto:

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

  Ako vidíte, všetky recepty s mliekom boli odfiltrované. Ak však trpíte neznášanlivosťou laktózy, možno budete chcieť filtrovať aj recepty so syrom, preto musíte zadanie spresniť.

- **Vytvorenie nákupného zoznamu**. Chceme vytvoriť nákupný zoznam, ktorý zohľadní suroviny, ktoré už máme doma.

  Túto funkciu môžeme skúsiť vyriešiť jedným promptom alebo požiadavku rozdeliť na dva prompty. Vyskúšajme druhý prístup. Navrhujeme pridať ďalší prompt, no aby to fungovalo, musíme do druhého promptu ako kontext pridať výsledok prvého promptu.

  Nájdite v kóde časť, ktorá vypisuje výsledok prvého promptu, a pridajte pod ňu nasledujúci kód:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Všimnite si nasledujúce:

  1. Vytvoríme nový prompt tak, že výsledok prvého promptu pridáme do nového promptu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vytvoríme novú požiadavku, pričom zohľadníme aj počet tokenov, o ktoré sme požiadali v prvom prompte, takže tentoraz uvedieme `max_output_tokens` je 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Keď tento kód vyskúšame, dostaneme nasledujúci výstup:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Vylepšenie nastavenia

Zatiaľ máme funkčný kód, ale môžeme urobiť niekoľko úprav a ešte ho vylepšiť. Mali by sme napríklad:

- **Oddeliť tajné údaje od kódu**, napríklad kľúč API. Tajné údaje nepatria do kódu a mali by sa ukladať na bezpečnom mieste. Na oddelenie tajných údajov od kódu môžeme použiť premenné prostredia a knižnice, ako je `python-dotenv` načítanie z nich zo súboru. Takto by to vyzeralo v kóde:

  1. Vytvorte súbor `.env` s nasledujúcim obsahom:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Upozorňujeme, že pre Azure OpenAI v Microsoft Foundry musíte namiesto toho nastaviť tieto premenné prostredia:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Premenné prostredia načítate v kóde takto:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Niečo o dĺžke odpovede v tokenoch**. Mali by sme zvážiť, koľko tokenov potrebujeme na vygenerovanie požadovaného textu. Tokeny stoja peniaze, preto by sme sa mali snažiť používať ich čo najúspornejšie. Môžeme napríklad formulovať prompt tak, aby sme potrebovali menej tokenov?

  Počet použitých tokenov môžete zmeniť pomocou parametra `max_output_tokens` . Ak chcete napríklad použiť 100 tokenov, urobíte to takto:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimentovanie s teplotou**. Teplotu sme doteraz nespomenuli, no je dôležitým faktorom ovplyvňujúcim fungovanie nášho programu. Čím vyššia je hodnota teploty, tým náhodnejší bude výstup. Naopak, čím nižšia je hodnota teploty, tým predvídateľnejší bude výstup. Zvážte, či chcete, aby sa výstupy líšili.

  Teplotu môžete zmeniť pomocou parametra `temperature` . Ak chcete napríklad použiť teplotu 0,5, urobíte to takto:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Upozorňujeme, že čím bližšie je hodnota k 1,0, tým rozmanitejší je výstup.

- **Vzorkovanie závisí od modelu a nastavenia uvažovania**. Tieto príklady používajú `gpt-6-luna` s vypnutým uvažovaním. Poznámkové bloky o teplote a ukážka v JavaScripte používajú rozhranie Chat Completions, preto nastavia `githubmodels-*` a `reasoning_effort="none"` namiesto toho. Pri porovnávaní teplôt ponechajte toto nastavenie. Staršie `max_completion_tokens` ukážky tieto ovládacie prvky vzorkovania nepodporovali a predchádzajúci hosťovaný model Llama bude vyradený ešte pred termínom našej kontroly. Pri modeli so zapnutým uvažovaním použite: `gpt-5-mini` Tvorba promptov
  - **– jasné pokyny, príklady a štruktúrovaný výstup** pozrite si lekciu (04 – Tvorba promptov [nahrádzajú funkcie, ktoré predtým plnili parametre vzorkovania.](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) Ovládacie prvky uvažovania
  - **– parametre ako úsilie pri uvažovaní** a výrečnosť predstavujú kompromis medzi hĺbkou uvažovania, latenciou a nákladmi./Pred zmenou modelu si pozrite

  pokyny k parametrom GPT-6 [a](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) podporu uvažovania v Azure [. Model podporujúci uvažovanie nemusí automaticky podporovať aj ovládacie prvky vzorkovania. Nízky limit tokenov zahŕňa aj tokeny uvažovania, preto tieto krátke cvičenia vypínajú uvažovanie, aby zostalo dosť priestoru na viditeľný výstup.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) Zadanie

## V tomto zadaní si môžete vybrať, čo vytvoríte.

Tu je niekoľko návrhov:

Ďalej vylepšite aplikáciu na generovanie receptov. Pohrajte sa s hodnotami teploty a promptmi a zistite, čo dokážete vytvoriť.

- Vytvorte „študijného parťáka“. Táto aplikácia by mala vedieť odpovedať na otázky o nejakej téme, napríklad o Pythone. Môžete použiť prompty ako „Čo je určitá téma v Pythone?“ alebo prompt, ktorý žiada ukážku kódu k určitej téme.
- Historický chatbot: oživte dejiny. Dajte chatbotovi pokyn, aby stvárnil konkrétnu historickú postavu, a pýtajte sa ho na jej život a dobu.
- Riešenie

## Študijný parťák

### Nižšie je úvodný prompt. Pozrite sa, ako ho môžete použiť a upraviť podľa svojich predstáv.

Historický chatbot

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Tu je niekoľko promptov, ktoré môžete použiť:

Overenie vedomostí

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Čo robí parameter teplota?

Určuje, nakoľko náhodný bude výstup.

1. Určuje, aká dlhá bude odpoveď.
1. Určuje, koľko tokenov sa použije.
1. 🚀 Výzva

## Pri práci na zadaní skúste meniť teplotu a nastaviť ju na 0, 0,5 a 1. Pamätajte, že hodnota 0 prináša najmenšiu variabilitu a hodnota 1 najväčšiu. Ktorá hodnota sa najviac hodí pre vašu aplikáciu?

Výborne

## Pokračujte v učení! Po dokončení tejto lekcie si pozrite našu

kolekciu kurzov o generatívnej AI [a ďalej rozvíjajte svoje znalosti generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Prejdite na lekciu 7, v ktorej sa pozrieme na to, ako!

vytvárať chatovacie aplikácie [vytvárať chatovacie aplikácie](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->