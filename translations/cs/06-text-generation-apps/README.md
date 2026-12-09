# Vytváření aplikací pro generování textu

[![Vytváření aplikací pro generování textu](../../../translated_images/cs/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

V tomto kurikulu jste se už seznámili se základními pojmy, jako jsou prompty, a dokonce i s celým oborem zvaným „prompt engineering“. Mnoho nástrojů, se kterými můžete pracovat, například ChatGPT, Office 365, Microsoft Power Platform a další, podporuje používání promptů k provádění různých úkolů.

Chcete-li podobné prostředí přidat do aplikace, musíte porozumět pojmům, jako jsou prompty a vygenerované odpovědi, a vybrat si knihovnu, se kterou budete pracovat. Právě to se v této kapitole naučíte.

## Úvod

V této kapitole:

- Seznámíte se s knihovnou openai a jejími základními pojmy.
- Vytvoříte aplikaci pro generování textu pomocí knihovny openai.
- Pochopíte, jak při vytváření aplikace pro generování textu používat pojmy jako prompt, teplota a tokeny.

## Cíle výuky

Na konci této lekce budete umět:

- Vysvětlit, co je aplikace pro generování textu.
- Vytvořit aplikaci pro generování textu pomocí knihovny openai.
- Nastavit, zda má aplikace používat více, nebo méně tokenů, a také měnit teplotu pro dosažení různých výstupů.

## Co je aplikace pro generování textu?

Aplikace, které vytváříte, mají obvykle nějaké rozhraní, například toto:

- Založené na příkazech. Konzolové aplikace jsou typickým příkladem aplikací, do kterých zadáte příkaz a ony provedou úlohu. Například `git` je aplikace založená na příkazech.
- Uživatelské rozhraní (UI). Některé aplikace mají grafické uživatelské rozhraní (GUI) , ve kterém klikáte na tlačítka, zadáváte text, vybíráte možnosti a podobně.

### Konzolové aplikace a aplikace s uživatelským rozhraním mají omezení

Srovnejte to s aplikací založenou na příkazech, do které zadáváte příkaz:

- **Jsou omezené**. Nemůžete zadat libovolný příkaz, pouze ty, které aplikace podporuje.
- **Závislé na jazyce**. Některé aplikace podporují mnoho jazyků, ale ve výchozím nastavení jsou vytvořené pro konkrétní jazyk, i když lze podporu dalších jazyků doplnit.

### Výhody aplikací pro generování textu

V čem se tedy aplikace pro generování textu liší?

Aplikace pro generování textu vám poskytuje větší flexibilitu a neomezuje vás na sadu příkazů ani na konkrétní jazyk vstupu. Místo toho můžete s aplikací komunikovat přirozeným jazykem. Další výhodou je, že už pracujete se zdrojem dat natrénovaným na rozsáhlém korpusu informací, zatímco tradiční aplikace může být omezená obsahem databáze.

### Co můžu vytvořit pomocí aplikace pro generování textu?

Můžete vytvořit mnoho různých věcí. Například:

- **Chatbota**. Chatbot, který odpovídá na otázky týkající se témat, jako je vaše společnost a její produkty, může být dobrou volbou.
- **Pomocníka**. LLM jsou skvělé například při shrnování textu, získávání poznatků z textu, vytváření textů, jako jsou životopisy, a mnoha dalších úlohách.
- **Asistenta pro programování**. V závislosti na použitém jazykovém modelu můžete vytvořit asistenta pro programování, který vám pomůže psát kód. S psaním kódu vám mohou pomáhat například produkty jako GitHub Copilot nebo ChatGPT.

## Jak začít?

Nejprve musíte najít způsob, jak se integrovat s LLM. Obvykle to zahrnuje jeden z následujících dvou přístupů:

- Použijte API. Vytvoříte webové požadavky se svým promptem a získáte vygenerovaný text.
- Použijte knihovnu. Knihovny zapouzdřují volání API a usnadňují jejich používání.

## Knihovny/SDK

Pro práci s LLM existuje několik známých knihoven, například:

- **openai**, Tato knihovna usnadňuje připojení k vašemu modelu a odesílání promptů.

Pak existují knihovny, které pracují na vyšší úrovni, například:

- **Langchain**. Langchain je známá knihovna a podporuje Python.
- **Semantic Kernel**. Semantic Kernel je knihovna od společnosti Microsoft, která podporuje jazyky C#, Python a Java.

## První aplikace s openai

Podívejme se, jak vytvořit naši první aplikaci, jaké knihovny potřebujeme, co všechno je nutné a podobně.

### Instalace openai

Pro práci s OpenAI nebo Azure OpenAI je k dispozici mnoho knihoven. Lze také použít řadu programovacích jazyků, například C#, Python, JavaScript, Java a další. Rozhodli jsme se použít `openai` knihovnu pro Python, takže ji nainstalujeme pomocí `pip` .

```bash
pip install openai
```

### Vytvoření prostředku

Proveďte následující kroky:

- Vytvořte si účet v Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Získejte přístup k Azure OpenAI. Přejděte na stránku [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) a požádejte o přístup.

  > [!NOTE]
  > V době psaní tohoto textu je nutné požádat o přístup k Azure OpenAI.

- Nainstalujte Python <https://www.python.org/>
- Vytvořte prostředek Azure OpenAI Service. Jak na to, se dozvíte v tomto průvodci: [vytvořit prostředek](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Vyhledejte klíč API a koncový bod

V této chvíli musíte své knihovně `openai` sdělit, který klíč API má používat. Klíč API najdete v části „Keys and Endpoint“ prostředku Azure OpenAI. Zkopírujte hodnotu „Key 1“.

![Okno prostředku Keys and Endpoint na portálu Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Teď, když jste si tyto informace zkopírovali, nastavíme knihovny tak, aby je používaly.

> [!NOTE]
> Klíč API byste měli uchovávat odděleně od kódu. Můžete k tomu použít proměnné prostředí.
>
> - Nastavte proměnnou prostředí `OPENAI_API_KEY` na hodnotu svého klíče API.
>   `export OPENAI_API_KEY='sk-...'`

### Nastavení konfigurace Azure

Pokud používáte Azure OpenAI (nyní součást Microsoft Foundry), konfiguraci nastavíte takto. Použijeme standardního klienta `OpenAI` směřujícího na koncový bod Azure OpenAI `/openai/v1/` , který funguje s Responses API a nevyžaduje žádnou `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Výše nastavujeme následující hodnoty:

- `api_key`, což je váš klíč API, který najdete na portálu Azure Portal nebo Microsoft Foundry.
- `base_url`, což je koncový bod vašeho prostředku Foundry s připojeným `/openai/v1/` . Stabilní koncový bod v1 funguje pro OpenAI i Azure OpenAI a nevyžaduje žádnou `api_version` správu.

> [!NOTE] > `os.environ` načítá proměnné prostředí. Můžete ho použít ke čtení proměnných prostředí, jako jsou `AZURE_OPENAI_API_KEY` a `AZURE_OPENAI_ENDPOINT`. Tyto proměnné prostředí nastavte v terminálu nebo pomocí knihovny, jako je `dotenv`.

## Generování textu

Text vygenerujete pomocí Responses API prostřednictvím metody `responses.create` . Tady je příklad:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Ve výše uvedeném kódu vytvoříme odpověď a předáme jí model, který chceme použít, a prompt. Vygenerovaný text pak vypíšeme pomocí `response.output_text`.

### Víceotáčkové konverzace

Responses API se hodí jak pro jednorázové generování textu, tak pro chatboty s více koly konverzace. Seznam zpráv předáte v `input` a sestavíte tak konverzaci:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

O této funkci se více dozvíte v nadcházející kapitole.

## Cvičení – vaše první aplikace pro generování textu

Teď, když jsme se naučili nastavit a nakonfigurovat openai, je čas vytvořit první aplikaci pro generování textu. Postupujte takto:

1. Vytvořte virtuální prostředí a nainstalujte openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Pokud používáte Windows, zadejte `venv\Scripts\activate` místo `source venv/bin/activate`.

   > [!NOTE]
   > Klíč Azure OpenAI najdete tak, že přejdete na [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) a vyhledáte `Open AI` a vyberete `Open AI resource` a poté vyberete `Keys and Endpoint` a zkopírujete hodnotu `Key 1` .

1. Vytvořte soubor _app.py_ a vložte do něj následující kód:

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
   > Pokud používáte běžné OpenAI (nikoli Azure), použijte `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (žádný `base_url`) a místo názvu nasazení zadejte název modelu, například `gpt-5-mini` .

   Měli byste vidět výstup podobný tomuto:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Různé typy promptů pro různé účely

Už víte, jak generovat text pomocí promptu. Máte dokonce spuštěný program, který můžete upravovat a měnit tak, aby generoval různé typy textu.

Prompty lze použít k nejrůznějším úkolům. Například:

- **Generování určitého typu textu**. Můžete například vytvořit báseň, otázky do kvízu a podobně.
- **Vyhledávání informací**. Pomocí promptů můžete hledat informace, jako v následujícím příkladu: „Co znamená CORS při vývoji webových aplikací?“
- **Generování kódu**. Prompty můžete použít ke generování kódu, například k vytvoření regulárního výrazu pro ověřování e-mailových adres. Nebo proč rovnou nevygenerovat celý program, třeba webovou aplikaci?

## Praktičtější případ použití: generátor receptů

Představte si, že máte doma nějaké suroviny a chcete něco uvařit. Potřebujete tedy recept. Recepty můžete hledat ve vyhledávači nebo k tomu použít LLM.

Můžete napsat například takový prompt:

> „Ukaž mi 5 receptů na jídlo z následujících surovin: kuřecí maso, brambory a mrkev. U každého receptu vypiš všechny použité suroviny.“

Na uvedený prompt můžete dostat odpověď podobnou této:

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

Tohle je skvělý výsledek, už vím, co uvařit. Dále by se hodilo například:

- Vynechat suroviny, které mi nechutnají nebo na které jsem alergický.
- Vytvořit nákupní seznam pro případ, že nemám všechny suroviny doma.

Pro tyto případy přidejme další prompt:

> „Odstraň prosím recepty s česnekem, protože jsem na něj alergický, a nahraď ho něčím jiným. Vytvoř také nákupní seznam pro uvedené recepty s ohledem na to, že už mám doma kuřecí maso, brambory a mrkev.“

Teď dostanete nový výsledek, například:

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

Máte svých pět receptů bez česneku a také nákupní seznam, který zohledňuje suroviny, jež už máte doma.

## Cvičení – vytvořte generátor receptů

Teď, když jsme si vyzkoušeli scénář, vytvoříme kód, který odpovídá předvedenému příkladu. Postupujte takto:

1. Jako výchozí použijte existující soubor _app.py_ .
1. Najděte proměnnou `prompt` a nahraďte její kód následujícím:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Když teď kód spustíte, měli byste vidět výstup podobný tomuto:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > POZNÁMKA: Výsledky LLM nejsou deterministické, takže při každém spuštění programu můžete dostat jiné výsledky.

   Skvělé, podívejme se, jak můžeme aplikaci vylepšit. Chceme, aby byl kód flexibilní, a mohli jsme tak měnit suroviny i počet receptů.

1. Upravme kód následujícím způsobem:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Při zkušebním spuštění tohoto kódu můžeme dostat například tento výsledek:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Vylepšení přidáním filtru a nákupního seznamu

Máme funkční aplikaci, která umí vytvářet recepty. Je flexibilní, protože vychází ze vstupů uživatele, a to jak z počtu receptů, tak z použitých surovin.

Pro další vylepšení chceme přidat následující funkce:

- **Filtrování surovin**. Chceme mít možnost vyřadit suroviny, které nám nechutnají nebo na které jsme alergičtí. Stačí upravit stávající prompt a na jeho konec přidat podmínku filtru, například takto:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Výše přidáme `{filter}` na konec promptu a od uživatele načteme také hodnotu filtru.

  Příklad vstupu při spuštění programu teď může vypadat takto:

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

  Jak vidíte, všechny recepty obsahující mléko byly odfiltrovány. Pokud ale trpíte intolerancí laktózy, možná budete chtít vyřadit také recepty se sýrem, takže je potřeba zadání upřesnit.

- **Vytvoření nákupního seznamu**. Chceme vytvořit nákupní seznam s ohledem na suroviny, které už máme doma.

  Tuto funkci bychom mohli zkusit vyřešit jedním promptem, nebo ji rozdělit do dvou promptů. Zkusme druhý přístup. Navrhujeme přidat další prompt, ale aby to fungovalo, musíme do něj jako kontext přidat výsledek předchozího promptu.

  V kódu najděte část, která vypisuje výsledek prvního promptu, a přidejte pod ni následující kód:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Všimněte si následujícího:

  1. Nový prompt sestavíme tak, že do něj přidáme výsledek prvního promptu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vytvoříme nový požadavek a zároveň zohledníme počet tokenů, o který jsme požádali v prvním promptu. Tentokrát tedy uvedeme, že `max_output_tokens` je 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Po vyzkoušení tohoto kódu získáme následující výstup:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Vylepšení nastavení

Dosud máme kód, který funguje, ale měli bychom provést několik úprav, abychom ho ještě vylepšili. Měli bychom například:

- **Oddělit tajné údaje od kódu**, například klíč API. Tajné údaje do kódu nepatří a měly by být uloženy na zabezpečeném místě. K oddělení tajných údajů od kódu můžeme použít proměnné prostředí a knihovny jako `python-dotenv`, které je načtou ze souboru. V kódu by to vypadalo takto:

  1. Vytvořte soubor `.env` s následujícím obsahem:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Upozornění: Pro Azure OpenAI v Microsoft Foundry je třeba místo toho nastavit následující proměnné prostředí:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     V kódu byste proměnné prostředí načetli takto:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Něco málo o délce výstupu v tokenech**. Měli bychom zvážit, kolik tokenů potřebujeme k vygenerování požadovaného textu. Tokeny stojí peníze, takže bychom se měli snažit jejich počet využívat úsporně. Můžeme například formulovat prompt tak, abychom mohli použít méně tokenů?

Počet použitých tokenů můžete změnit pomocí parametru `max_output_tokens`. Chcete-li například použít 100 tokenů, zadali byste:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Experimentování s teplotou**. O teplotě jsme se dosud nezmínili, ale je důležitá pro to, jak se náš program chová. Čím vyšší je hodnota teploty, tím náhodnější bude výstup. Naopak čím nižší je hodnota teploty, tím předvídatelnější bude výstup. Zvažte, zda chcete ve výstupu variabilitu.

Teplotu můžete upravit pomocí parametru `temperature`. Chcete-li například nastavit teplotu na 0.5, zadali byste:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Upozornění: Čím blíže je hodnota k 1.0, tím různorodější je výstup.

- **Reasoning modely nepoužívají `temperature`**. Jde o důležitou změnu v roce 2026. Současné, nezastaralé modely v Microsoft Foundry jsou **reasoning modely** (rodina GPT-5 a řada o) – a **nepodporují `temperature` ani `top_p`** (ani `max_tokens`; použijte `max_output_tokens`). Pokud pošlete `temperature` do `gpt-5-mini`, zobrazí se chyba „parameter not supported“. Chcete-li tedy vyzkoušet výše uvedený příklad s teplotou, použijte model, který stále podporuje ovládání vzorkování – například otevřený model **Llama**, jako je `Llama-3.3-70B-Instruct` z [katalogu modelů Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), volaný přes koncový bod Foundry Models / Azure AI Inference (stejně jako ukázky `githubmodels-*`). Výstup reasoning modelů, jako je GPT-5, ovlivníte jinak:
  - **Prompt engineering** – jasné pokyny, příklady a strukturovaný výstup (viz lekce [04 - Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) nahrazují funkci, kterou dříve plnily ovladače vzorkování.
  - **Ovládací prvky uvažování** – parametry, jako je míra úsilí věnovaného uvažování nebo jeho podrobnost, představují kompromis mezi hloubkou uvažování, latencí a náklady.

Stručně řečeno: `temperature`/`top_p` jsou stále platné u mnoha modelů (Llama, Mistral, Phi a rodina GPT-4.x – i když GPT-4.x zastarává), ale směřujeme k prompt engineeringu a ovládacím prvkům uvažování u reasoning modelů, jako je GPT-5.

## Zadání

V tomto zadání si můžete vybrat, co vytvoříte.

Zde je několik návrhů:

- Upravte aplikaci pro generování receptů a dále ji vylepšete. Pohrajte si s hodnotami teploty a prompty a zjistěte, na co přijdete.
- Vytvořte „studijního parťáka“. Tato aplikace by měla umět odpovídat na otázky týkající se nějakého tématu, například Pythonu. Můžete použít prompty jako „Co je určité téma v Pythonu?“, případně zadat prompt, který ji požádá, aby ukázala kód pro konkrétní téma.
- Historický bot: oživte historii, dejte botovi pokyn, aby hrál určitou historickou postavu, a pokládejte mu otázky o jejím životě a době.

## Řešení

### Studijní parťák

Níže je úvodní prompt. Podívejte se, jak ho můžete použít a upravit podle svých představ.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Historický bot

Zde je několik promptů, které můžete použít:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Ověření znalostí

Co dělá parametr teplota?

1. Řídí, jak náhodný je výstup.
1. Řídí, jak dlouhá je odpověď.
1. Řídí, kolik se použije tokenů.

## 🚀 Výzva

Při práci na zadání zkuste měnit teplotu, například ji nastavte na 0, 0.5 a 1. Nezapomeňte, že 0 znamená nejmenší variabilitu a 1 největší. Jaká hodnota se pro vaši aplikaci osvědčí nejlépe?

## Skvělá práce! Pokračujte v učení

Po dokončení této lekce navštivte naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozvíjejte své znalosti generativní AI!

Přejděte k lekci 7, kde se podíváme na to, jak [vytvářet chatovací aplikace](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->