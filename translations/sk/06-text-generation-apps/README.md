# Vytváranie aplikácií na generovanie textu

[![Vytváranie aplikácií na generovanie textu](../../../translated_images/sk/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknite na obrázok vyššie pre zobrazenie videa tejto lekcie)_

Doteraz ste v tomto kurze videli základné koncepty ako promptovanie a dokonca celú disciplínu nazývanú "prompt engineering". Mnohé nástroje, s ktorými môžete komunikovať ako ChatGPT, Office 365, Microsoft Power Platform a ďalšie, podporujú použitie promptov na dosiahnutie určitého cieľa.

Ak chcete do aplikácie pridať takúto skúsenosť, musíte rozumieť konceptom ako prompty, dokončenia a vybrať knižnicu na prácu s nimi. Práve to sa naučíte v tejto kapitole.

## Úvod

V tejto kapitole:

- Naučíte sa o knižnici openai a jej základných konceptoch.
- Vytvoríte aplikáciu na generovanie textu pomocou openai.
- Pochopíte, ako používať koncepty ako prompt, teplota a tokeny na vytvorenie aplikácie na generovanie textu.

## Ciele učenia

Na konci tejto lekcie budete vedieť:

- Vysvetliť, čo je to aplikácia na generovanie textu.
- Vytvoriť aplikáciu na generovanie textu pomocou openai.
- Konfigurovať svoju aplikáciu tak, aby používala viac alebo menej tokenov a tiež meniť teplotu pre rôznorodý výstup.

## Čo je to aplikácia na generovanie textu?

Normálne, keď vytvárate aplikáciu, má nejaké rozhranie ako napríklad:

- Príkazová. Konzolové aplikácie sú typické aplikácie, kde zadáte príkaz a vykoná sa nejaká úloha. Napríklad `git` je príkazová aplikácia.
- Užívateľské rozhranie (UI). Niektoré aplikácie majú grafické užívateľské rozhranie (GUI), kde klikáte na tlačidlá, zadávate text, vyberáte možnosti a podobne.

### Konzolové a UI aplikácie majú obmedzenia

Porovnajte to s príkazovou aplikáciou, kde píšete príkaz:

- **Je to obmedzené**. Nemôžete zadať hocijaký príkaz, iba tie, ktoré aplikácia podporuje.
- **Je to špecifické pre jazyk**. Niektoré aplikácie podporujú viac jazykov, ale štandardne sú vytvorené pre konkrétny jazyk, aj keď môžete pridať podporu viacerých jazykov.

### Výhody aplikácií na generovanie textu

Ako sa teda aplikácia na generovanie textu líši?

V aplikácii na generovanie textu máte väčšiu flexibilitu, nie ste obmedzený na súbor príkazov alebo konkrétny vstupný jazyk. Namiesto toho môžete použiť prirodzený jazyk na komunikáciu s aplikáciou. Ďalšou výhodou je, že už pracujete so zdrojom dát, ktorý bol trénovaný na obrovskom korpuse informácií, zatiaľ čo tradičná aplikácia môže byť obmedzená na to, čo je v databáze.

### Čo môžem vytvoriť s aplikáciou na generovanie textu?

Existuje mnoho vecí, ktoré môžete vytvoriť. Napríklad:

- **Chatbota**. Chatbot odpovedajúci na otázky o témach, ako je vaša firma a jej produkty, môže byť dobrým riešením.
- **Pomocníka**. LLM sú skvelé na veci ako zhrnutie textu, získavanie poznatkov z textu, tvorbu textov ako životopisy a ďalšie.
- **Asistenta na kódovanie**. Podľa použitého jazykového modelu môžete vytvoriť asistenta na písanie kódu. Napríklad môžete použiť produkty ako GitHub Copilot alebo ChatGPT na pomoc pri písaní kódu.

## Ako začať?

Potrebujete nájsť spôsob, ako sa integrovať s LLM, čo zvyčajne zahŕňa tieto dva prístupy:

- Použiť API. Tu konštruujete webové požiadavky so svojím promptom a získavate späť generovaný text.
- Použiť knižnicu. Knižnice pomáhajú zapuzdriť volania API a zjednodušujú ich používanie.

## Knižnice/SDK

Existuje niekoľko známych knižníc na prácu s LLM, ako napríklad:

- **openai**, táto knižnica uľahčuje pripojenie k vášmu modelu a odosielanie promptov.

Potom sú knižnice, ktoré pracujú na vyššej úrovni, ako napríklad:

- **Langchain**. Langchain je dobre známy a podporuje Python.
- **Semantic Kernel**. Semantic Kernel je knižnica od Microsoftu podporujúca jazyky C#, Python a Java.

## Prvá aplikácia s openai

Pozrime sa, ako môžeme vytvoriť prvú aplikáciu, ktoré knižnice potrebujeme, koľko je potrebné a tak ďalej.

### Inštalácia openai

Existuje mnoho knižníc na interakciu s OpenAI alebo Azure OpenAI. Je možné používať aj rôzne programovacie jazyky ako C#, Python, JavaScript, Java a ďalšie. My sme si vybrali použiť Python knižnicu `openai`, takže použijeme `pip` na jej inštaláciu.

```bash
pip install openai
```

### Vytvorenie zdroja

Musíte vykonať nasledovné kroky:

- Vytvorte si účet na Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Získajte prístup k Azure OpenAI. Choďte na [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) a požiadajte o prístup.

  > [!NOTE]
  > V čase písania tohto textu je potrebné požiadať o prístup k Azure OpenAI.

- Nainštalujte Python <https://www.python.org/>
- Vytvorte si zdroj Azure OpenAI Service. Pozrite si tento návod, ako [vytvoriť zdroj](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Nájdite API kľúč a endpoint

V tomto bode musíte knižnici `openai` povedať, ktorý API kľúč má použiť. Aby ste našli svoj API kľúč, choďte do sekcie "Kľúče a Endpoint" vášho zdroja Azure OpenAI a skopírujte hodnotu "Key 1".

![Kľúče a endpoint zdroja v Azure Porte](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Keď máte tieto informácie skopírované, pričom nasmerujeme knižnicu, aby ich použila.

> [!NOTE]
> Je dobré oddeliť váš API kľúč od vášho kódu. Môžete to urobiť použitím premenných prostredia.
>
> - Nastavte premennú prostredia `OPENAI_API_KEY` na váš API kľúč.
>   `export OPENAI_API_KEY='sk-...'`

### Nastavenie konfigurácie Azure

Ak používate Azure OpenAI (teraz súčasť Microsoft Foundry), takto nastavíte konfiguráciu. Používame štandardného klienta `OpenAI` nasmerovaného na endpoint Azure OpenAI `/openai/v1/`, ktorý pracuje s Responses API a nevyžaduje `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Vyššie nastavujeme nasledovné:

- `api_key`, to je váš API kľúč nájdený v Azure Portal alebo Microsoft Foundry portáli.
- `base_url`, to je endpoint vášho Foundry zdroja s pripojením `/openai/v1/`. Stabilný v1 endpoint funguje naprieč OpenAI a Azure OpenAI bez správy `api_version`.

> [!NOTE] > `os.environ` číta premenné prostredia. Môžete ho použiť na čítanie premenných prostredia ako `AZURE_OPENAI_API_KEY` a `AZURE_OPENAI_ENDPOINT`. Nastavte tieto premenné prostredia vo vašom termináli alebo pomocou knižnice ako `dotenv`.

## Generovanie textu

Spôsob generovania textu je použitie Responses API prostredníctvom metódy `responses.create`. Tu je príklad:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

V uvedenom kóde vytvárame odpoveď a zadávame model, ktorý chceme použiť, a prompt. Potom vytlačíme generovaný text cez `response.output_text`.

### Viackolové konverzácie

Responses API je dobre prispôsobené na jedno-vstupné generovanie textu i viackolové chatboty - poskytujete zoznam správ v `input` na vybudovanie konverzácie:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

O tejto funkcii sa dozviete viac v nadchádzajúcej kapitole.

## Cvičenie - vaša prvá aplikácia na generovanie textu

Teraz, keď sme sa naučili nastaviť a konfigurovať openai, je čas vytvoriť vašu prvú aplikáciu na generovanie textu. Postupujte podľa týchto krokov:

1. Vytvorte virtuálne prostredie a nainštalujte openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ak používate Windows, napíšte `venv\Scripts\activate` namiesto `source venv/bin/activate`.

   > [!NOTE]
   > Nájdite svoj Azure OpenAI kľúč tým, že pôjdete na [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), vyhľadáte `Open AI` a vyberiete `Open AI resource`, potom vyberiete `Keys and Endpoint` a skopírujete hodnotu `Key 1`.

1. Vytvorte súbor _app.py_ a vložte tento kód:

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
   > Ak používate čisté OpenAI (nie Azure), použite `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bez `base_url`) a zadajte názov modelu ako `gpt-5-mini` namiesto mena deploymentu.

   Mali by ste vidieť výstup podobný tomuto:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Rôzne typy promptov pre rôzne veci

Teraz ste videli, ako generovať text pomocou promptu. Dokonca máte program spustený, ktorý môžete upravovať a meniť, aby generoval rôzne typy textu.

Prompty sa dajú použiť na rôzne úlohy. Napríklad:

- **Generovať typ textu**. Napríklad môžete generovať báseň, otázky do kvízu a podobne.
- **Hľadať informácie**. Pomocou promptov môžete hľadať informácie, napríklad "Čo znamená CORS vo webovom vývoji?".
- **Generovať kód**. Pomocou promptov môžete generovať kód, napríklad vytvoriť regulárny výraz na validáciu emailov alebo dokonca celý program, ako napríklad webovú aplikáciu.

## Praktickejší príklad: generátor receptov

Predstavte si, že máte doma suroviny a chcete niečo uvariť. Na to potrebujete recept. Recepty môžete hľadať vo vyhľadávači alebo použiť LLM.

Môžete napísať prompt takto:

> "Ukáž mi 5 receptov na jedlo s týmito ingredienciami: kuracie mäso, zemiaky a mrkva. Pre každý recept vypíš všetky použité ingrediencie."

Na základe tohto promptu môžete dostať odpoveď ako:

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

Tento výsledok je super, viem, čo variť. V tomto bode by mohli byť užitočné tieto zlepšenia:

- Filtrovanie ingrediencií, ktoré nemám rád alebo na ktoré som alergický.
- Vygenerovanie nákupného zoznamu, ak doma nemám všetky ingrediencie.

Pre tieto prípady pridajme ďalší prompt:

> "Prosím odstráň recepty s cesnakom, pretože som alergický, a nahraď ich niečím iným. Tiež prosím vygeneruj nákupný zoznam pre recepty, berúc do úvahy, že doma už mám kuracie mäso, zemiaky a mrkvu."

Teraz máte nový výsledok, konkrétne:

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

Toto sú vaše päť receptov bez použitia cesnaku a tiež máte nákupný zoznam podľa toho, čo už doma máte.

## Cvičenie - vytvorte generátor receptov

Teraz, keď sme si predstavil scenár, napíšme kód na jeho zodpovedanie. Postupujte podľa týchto krokov:

1. Použite existujúci súbor _app.py_ ako východiskový bod
1. Nájdite premennú `prompt` a zmeňte jej kód na nasledujúci:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ak teraz spustíte kód, mali by ste vidieť výstup podobný tomuto:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > POZNÁMKA: váš LLM je nedeterministický, takže každý beh programu môže dať rôzne výsledky.

   Výborne, poďme sa pozrieť, ako veci vylepšiť. Chceme, aby bol kód flexibilný, aby sme mohli meniť ingrediencie a počet receptov.

1. Zmeňme kód nasledujúcim spôsobom:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Testovacie spustenie kódu môže vyzerať takto:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Vylepšenie pridaním filtra a nákupného zoznamu

Teraz máme fungujúcu aplikáciu, ktorá dokáže produkovať recepty a je flexibilná, keďže závisí od vstupov používateľa, ako je počet receptov a použité ingrediencie.

Pre ďalšie zlepšenie chceme pridať nasledovné:

- **Filtrovanie ingrediencií**. Chceme vedieť filtrovať ingrediencie, ktoré nemáme radi alebo na ktoré sme alergickí. Na dosiahnutie tohto zmeníme existujúci prompt a pridáme filter na koniec promptu takto:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Tu pridávame `{filter}` na koniec promptu a zároveň zachytávame hodnotu filtra od používateľa.

  Príklad vstupu pri spustení programu môže teraz vyzerať takto:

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

  Ako vidíte, recepty obsahujúce mlieko boli odstránené. Ak ste však laktózovo intolerantný, možno budete chcieť filtrovať aj recepty s syrom, takže musí byť filter jasný.

- **Vytvorenie nákupného zoznamu**. Chceme vygenerovať nákupný zoznam, berúc do úvahy, čo už doma máme.

  Pre túto funkciu môžeme skúsiť vyriešiť všetko v jednom prompte alebo rozdeliť do dvoch promptov. Skúsme druhý prístup. Navrhujeme pridať ďalší prompt, ale aby to fungovalo, musíme pridať výsledok prvého promptu ako kontext k druhému promptu.

  Nájdite časť kódu, ktorá tlačí výsledok z prvého promptu a pod ňu pridajte nasledujúci kód:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Všímajte si nasledujúce:

  1. Konštruujeme nový prompt pridaním výsledku z prvého promptu k novému promptu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vykonáme novú požiadavku, pričom berieme do úvahy počet tokenov z prvého promptu, takže tentoraz hovoríme, že `max_output_tokens` je 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Po spustení tohto kódu dostaneme nasledovný výstup:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Vylepšenie vašej konfigurácie

Čo máme zatiaľ je kód, ktorý funguje, ale mali by sme urobiť niekoľko úprav, aby sme veci ešte zlepšili. Niektoré veci, ktoré by sme mali urobiť, sú:

- **Oddeliť tajomstvá od kódu**, ako je napríklad API kľúč. Tajomstvá nepatria do kódu a mali by byť uložené na bezpečnom mieste. Na oddelenie tajomstiev od kódu môžeme použiť environmentálne premenné a knižnice ako `python-dotenv` na ich načítanie zo súboru. Takto by to vyzeralo v kóde:

  1. Vytvorte súbor `.env` s nasledujúcim obsahom:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Poznámka, pre Azure OpenAI v Microsoft Foundry je potrebné namiesto toho nastaviť tieto environmentálne premenné:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     V kóde by ste environmentálne premenné načítali takto:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Slovo k dĺžke tokenov**. Mali by sme zvážiť, koľko tokenov potrebujeme na vygenerovanie textu, ktorý chceme. Tokeny stoja peniaze, takže by sme sa mali snažiť byť, kde to je možné, úsporní s počtom použitých tokenov. Napríklad, môžeme prompt formulovať tak, aby sme mohli použiť menej tokenov?

  Na zmenu počtu použitých tokenov môžete použiť parameter `max_output_tokens`. Napríklad, ak chcete použiť 100 tokenov, urobili by ste:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Experimentovanie s teplotou**. Teplota je niečo, o čom sme zatiaľ nespomínali, ale je to dôležitý kontext pre výkon nášho programu. Čím vyššia je hodnota teploty, tým náhodnejší bude výstup. Naopak, čím nižšia je hodnota teploty, tým predvídateľnejší bude výstup. Zvážte, či chcete mať vo svojom výstupe variabilitu, alebo nie.

  Na zmenu teploty môžete použiť parameter `temperature`. Napríklad, ak chcete použiť teplotu 0,5, urobili by ste:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Poznámka, čím bližšie k 1,0, tým rozmanitejší výstup.

- **Modely na uvažovanie nepoužívajú `temperature`**. Je to dôležitý posun v roku 2026. Súčasné, neodporúčané modely na Microsoft Foundry sú **modely na uvažovanie** (rodina GPT-5, o-séria) - a **nepodporujú `temperature` ani `top_p`** (ani `max_tokens`; použite `max_output_tokens`). Ak pošlete `temperature` do `gpt-5-mini`, dostanete chybu "parameter not supported". Takže pre vyskúšanie príkladu s teplotou vyššie, zamerajte sa na model, ktorý stále podporuje ovládanie vzorkovania - napríklad otvorený **Llama** model ako `Llama-3.3-70B-Instruct` z [katalógu modelov Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), volaný cez Foundry Models / Azure AI Inference endpoint (rovnakým spôsobom ako `githubmodels-*` príklady). Pre modely na uvažovanie ako GPT-5, ovládate výstup inak:
  - **Prompt engineering** - jasné pokyny, príklady a štruktúrovaný výstup (pozri lekciu [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) robia prácu, ktorú kedysi robili ovládače vzorkovania.
  - **Ovládanie uvažovania** - parametre ako úsilie o uvažovanie/verbálnosť vyvažujú hĺbku uvažovania oproti latencii a nákladom.

  V skratke: `temperature`/`top_p` sú stále platné na mnohých modeloch (Llama, Mistral, Phi a rodina GPT-4.x - hoci GPT-4.x sa postupne vyraďuje), ale smerom vývoja je prompt engineering + riadenie uvažovania na modeloch uvažovania ako GPT-5.

## Zadanie

Pre toto zadanie si môžete vybrať, čo chcete vytvoriť.

Tu je niekoľko návrhov:

- Vylepšite aplikáciu generátora receptov. Experimentujte s hodnotami teploty a promptami, aby ste videli, čo dokážete vytvoriť.
- Vytvorte "študijného kamaráta". Táto aplikácia by mala vedieť odpovedať na otázky o nejakej téme, napríklad Python, môžete mať prompty ako "Čo je určitá téma v Pythone?", alebo prompt, ktorý povie, ukáž mi kód pre určitú tému atď.
- História bot, oživte históriu, prikážte botovi hrať určitú historickú postavu a kláste mu otázky o jej živote a dobe.

## Riešenie

### Študijný kamarát

Nižšie je štartovací prompt, pozrite sa, ako ho môžete použiť a upraviť podľa vlastnej chuti.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### História bot

Tu je niekoľko promptov, ktoré môžete použiť:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Kontrola vedomostí

Čo robí koncept teploty?

1. Riadi, aké náhodné je výstup.
1. Riadi, aká veľká je odpoveď.
1. Riadi, koľko tokenov sa použije.

## 🚀 Výzva

Pri práci na úlohe skúste meniť teplotu, nastavte ju na 0, 0.5 a 1. Pamätajte, že 0 znamená najmenej rozmanitý výstup a 1 najviac. Ktorá hodnota najlepšie funguje pre vašu aplikáciu?

## Skvelá práca! Pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [kolekciu Generatívneho AI učenia](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby ste si ďalej zvyšovali svoje znalosti o Generatívnom AI!

Prejdite k Lekcii 7, kde sa pozrieme na to, ako [vytvárať chatové aplikácie](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->