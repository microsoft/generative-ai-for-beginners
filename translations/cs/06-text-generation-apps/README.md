# Vytváření aplikací pro generování textu

[![Vytváření aplikací pro generování textu](../../../translated_images/cs/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

V dosavadním průběhu tohoto kurzu jste se setkali se základními pojmy, jako jsou prompty, a dokonce s celou disciplínou zvanou „prompt engineering“. Mnoho nástrojů, se kterými můžete pracovat, například ChatGPT, Office 365, Microsoft Power Platform a další, vám umožňuje používat prompty k plnění úkolů.

Chcete-li takovou funkci přidat do aplikace, musíte porozumět pojmům, jako jsou prompty a doplnění, a vybrat si knihovnu, se kterou budete pracovat. Přesně to se naučíte v této kapitole.

## Úvod

V této kapitole:

- Se seznámíte s knihovnou openai a jejími základními pojmy.
- Vytvoříte aplikaci pro generování textu pomocí openai.
- Pochopíte, jak při vytváření aplikace pro generování textu používat pojmy jako prompt, teplota a tokeny.

## Cíle výuky

Na konci této lekce budete umět:

- Vysvětlit, co je aplikace pro generování textu.
- Vytvořit aplikaci pro generování textu pomocí openai.
- Nastavit aplikaci tak, aby používala více či méně tokenů, a změnit teplotu pro rozmanitější výstup.

## Co je aplikace pro generování textu?

Běžná aplikace má obvykle nějaké rozhraní, například:

- Příkazové rozhraní. Typickým příkladem jsou konzolové aplikace, do kterých zadáte příkaz a aplikace provede úkol. Například `git` je aplikace ovládaná příkazy.
- Uživatelské rozhraní (UI). Některé aplikace mají grafické uživatelské rozhraní (GUI) ve kterém klikáte na tlačítka, zadáváte text, vybíráte možnosti a podobně.

### Omezení konzolových aplikací a aplikací s uživatelským rozhraním

Porovnejte to s aplikací ovládanou příkazy, do které zadáváte příkaz:

- **Je omezená**. Nemůžete zadat libovolný příkaz, ale pouze ty, které aplikace podporuje.
- **Je vázaná na jazyk**. Některé aplikace podporují více jazyků, ale standardně je aplikace vytvořena pro konkrétní jazyk, i když lze přidat podporu dalších jazyků.

### Výhody aplikací pro generování textu

Čím se tedy aplikace pro generování textu liší?

Aplikace pro generování textu nabízí větší flexibilitu: nejste omezeni na sadu příkazů ani konkrétní vstupní jazyk. Místo toho můžete s aplikací komunikovat přirozeným jazykem. Další výhodou je, že pracujete se zdrojem dat, který byl natrénován na rozsáhlém souboru informací, zatímco tradiční aplikace může být omezena na obsah databáze.

### Co mohu pomocí aplikace pro generování textu vytvořit?

Můžete vytvořit mnoho věcí. Například:

- **Chatbot**. Vhodným příkladem může být chatbot, který odpovídá na otázky týkající se například vaší společnosti a jejích produktů.
- **Pomocník**. LLM jsou skvělé například pro shrnování textu, získávání poznatků z textu či vytváření textů, jako jsou životopisy.
- **Asistent pro psaní kódu**. V závislosti na použitém jazykovém modelu můžete vytvořit asistenta, který vám pomůže psát kód. K psaní kódu můžete využít například GitHub Copilot nebo ChatGPT.

## Jak začít?

Musíte najít způsob, jak se propojit s LLM, což obvykle zahrnuje jeden z následujících dvou přístupů:

- Použití API. Vytvoříte webové požadavky obsahující váš prompt a zpět dostanete vygenerovaný text.
- Použití knihovny. Knihovny zapouzdřují volání API a usnadňují jejich použití.

U Microsoft Foundry postupujte podle pokynů pro [nastavení poskytovatele a životního cyklu](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
před nasazením. Samostatná [ukázka receptu v Pythonu](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podporuje buď povolený klíč prostředku, nebo [ověřování pomocí Microsoft Entra ID bez klíče](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Tato změna ověřování se vztahuje pouze na tento skript; poznámkové bloky a
příklady v TypeScriptu si zachovávají zdokumentované nastavení založené na klíči.

## Knihovny/SDK

Pro práci s LLM existuje několik známých knihoven, například:

- **openai**, tato knihovna usnadňuje připojení k modelu a odesílání promptů.

Dále existují knihovny, které fungují na vyšší úrovni, například:

- **Langchain**. Langchain je dobře známá knihovna, která podporuje Python.
- **Semantic Kernel**. Semantic Kernel je knihovna společnosti Microsoft podporující jazyky C#, Python a Java.

## První aplikace s využitím openai

Podívejme se, jak můžeme vytvořit svou první aplikaci, jaké knihovny potřebujeme, kolik práce to vyžaduje a podobně.

### Instalace openai

Pro komunikaci s OpenAI nebo Azure OpenAI existuje mnoho knihoven. Použít lze také řadu programovacích jazyků, například C#, Python, JavaScript, Java a další. Vybrali jsme si knihovnu pro Python `openai` a proto k její instalaci použijeme `pip` .

```bash
pip install openai
```

### Vytvoření prostředku

Je třeba provést následující kroky:

- Vytvořte si účet v Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Získejte přístup k Azure OpenAI. Přejděte na [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) a požádejte o přístup.

  > [!NOTE]
  > V době psaní tohoto textu je nutné o přístup k Azure OpenAI požádat.

- Nainstalujte Python <https://www.python.org/>
- Vytvořte prostředek Azure OpenAI Service. V této příručce najdete postup, jak [vytvořit prostředek](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Vyhledání klíče API a koncového bodu

Nyní musíte knihovně `openai` sdělit, který klíč API má použít. Klíč API najdete v části „Keys and Endpoint“ svého prostředku Azure OpenAI, kde zkopírujte hodnotu „Key 1“.

![Panel prostředku Keys and Endpoint v Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Nyní, když máte tyto údaje zkopírované, nastavte knihovny tak, aby je používaly.

> [!NOTE]
> Klíč API je vhodné oddělit od kódu. Můžete k tomu použít proměnné prostředí.
>
> - Nastavte proměnnou prostředí `OPENAI_API_KEY` na hodnotu svého klíče API.
>   `export OPENAI_API_KEY='sk-...'`

### Nastavení konfigurace Azure

Pokud používáte Azure OpenAI (nyní součást Microsoft Foundry), nakonfigurujte jej následujícím způsobem. Používáme standardního klienta `OpenAI` nasměrovaného na koncový bod Azure OpenAI `/openai/v1/` , který funguje s Responses API a nevyžaduje `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Výše nastavujeme následující položky:

- `api_key`, toto je váš klíč API, který najdete v Azure Portal nebo na portálu Microsoft Foundry.
- `base_url`, toto je koncový bod vašeho prostředku Foundry s připojeným `/openai/v1/` . Stabilní koncový bod v1 funguje pro OpenAI i Azure OpenAI bez správy `api_version` .

> [!NOTE] > `os.environ` načítá proměnné prostředí. Můžete jej použít ke čtení proměnných prostředí, jako jsou `AZURE_OPENAI_API_KEY` a `AZURE_OPENAI_ENDPOINT`. Nastavte tyto proměnné prostředí v terminálu nebo pomocí knihovny, jako je `dotenv`.

## Generování textu

Text lze generovat pomocí Responses API prostřednictvím metody `responses.create` . Zde je příklad:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Ve výše uvedeném kódu vytvoříme odpověď a předáme model, který chceme použít, a prompt. Poté vypíšeme vygenerovaný text pomocí `response.output_text`.

### Vícekolové konverzace

Responses API se dobře hodí jak pro jednorázové generování textu, tak pro vícekolové chatboty: konverzaci sestavíte předáním seznamu zpráv v `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Více o této funkci se dozvíte v některé z následujících kapitol.

## Cvičení – vaše první aplikace pro generování textu

Nyní, když jsme se naučili instalovat a konfigurovat openai, je čas vytvořit první aplikaci pro generování textu. Postupujte podle těchto kroků:

1. Vytvořte virtuální prostředí a nainstalujte openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Pokud používáte Windows, zadejte `venv\Scripts\activate` místo `source venv/bin/activate`.

   > [!NOTE]
   > Svůj klíč Azure OpenAI najdete tak, že přejdete na [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) a vyhledáte `Open AI` a vyberete `Open AI resource` a poté vyberete `Keys and Endpoint` a zkopírujete hodnotu `Key 1` .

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
   > Pokud používáte přímo OpenAI (nikoli Azure), použijte `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (bez `base_url`) a místo názvu nasazení předejte název modelu, například `gpt-6-luna` . Prostudujte si [přehled životního cyklu pro jednotlivé poskytovatele](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure a přímé OpenAI mají odlišné harmonogramy.

   Měli byste vidět výstup podobný tomuto:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Různé typy promptů pro různé účely

Nyní jste viděli, jak pomocí promptu generovat text. Dokonce už máte spuštěný program, který můžete upravovat a generovat tak různé druhy textu.

Prompty lze používat pro nejrůznější úkoly. Například:

- **Generování určitého typu textu**. Můžete například vygenerovat báseň, otázky do kvízu a podobně.
- **Vyhledávání informací**. Pomocí promptů můžete vyhledávat informace, například otázkou „Co znamená CORS při vývoji webu?“.
- **Generování kódu**. Prompty můžete použít ke generování kódu, například k vytvoření regulárního výrazu pro ověřování e-mailových adres, nebo dokonce celého programu, třeba webové aplikace.

## Praktičtější příklad použití: generátor receptů

Představte si, že máte doma suroviny a chcete něco uvařit. Potřebujete k tomu recept. Recepty můžete najít pomocí vyhledávače nebo k tomu můžete využít LLM.

Můžete napsat například tento prompt:

> „Ukaž mi 5 receptů na jídlo z následujících surovin: kuřecí maso, brambory a mrkev. U každého receptu uveď všechny použité suroviny.“

Na základě výše uvedeného promptu můžete dostat odpověď podobnou této:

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

To je skvělý výsledek, vím, co uvařit. V tuto chvíli by mohla být užitečná tato vylepšení:

- Odfiltrovat suroviny, které nemám rád nebo na které jsem alergický.
- Vytvořit nákupní seznam pro případ, že nemám všechny suroviny doma.

Pro uvedené případy přidejme další prompt:

> „Odstraň prosím recepty s česnekem, protože jsem na něj alergický, a nahraď ho něčím jiným. Také prosím vytvoř nákupní seznam pro tyto recepty a vezmi v úvahu, že už mám doma kuřecí maso, brambory a mrkev.“

Nyní máte nový výsledek:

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

Získali jste pět receptů bez česneku a také nákupní seznam, který zohledňuje, co už máte doma.

## Cvičení – vytvoření generátoru receptů

Nyní, když jsme si prošli scénář, napišme kód, který mu odpovídá. Postupujte podle těchto kroků:

1. Jako výchozí bod použijte existující soubor _app.py_ .
1. Najděte proměnnou `prompt` a změňte její kód následovně:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Pokud nyní kód spustíte, měli byste vidět podobný výstup:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > POZNÁMKA: LLM je nedeterministický, takže při každém spuštění programu můžete dostat jiné výsledky.

   Skvělé, podívejme se, jak můžeme řešení vylepšit. Chceme zajistit, aby byl kód flexibilní a bylo možné upravovat a měnit suroviny i počet receptů.

1. Změňme kód následujícím způsobem:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Zkušební spuštění kódu může vypadat takto:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Vylepšení přidáním filtru a nákupního seznamu

Nyní máme funkční aplikaci, která dokáže vytvářet recepty a je flexibilní, protože vychází ze vstupů uživatele, a to jak pro počet receptů, tak pro použité suroviny.

Pro další vylepšení chceme přidat následující funkce:

- **Filtrování surovin**. Chceme mít možnost odfiltrovat suroviny, které nemáme rádi nebo na které jsme alergičtí. Toho dosáhneme úpravou stávajícího promptu, na jehož konec přidáme podmínku filtru:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Výše přidáváme `{filter}` na konec promptu a také získáváme hodnotu filtru od uživatele.

  Příklad vstupu při spuštění programu nyní může vypadat takto:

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

  Jak vidíte, všechny recepty obsahující mléko byly odfiltrovány. Pokud však trpíte intolerancí laktózy, možná budete chtít odfiltrovat i recepty se sýrem, takže je důležité formulovat požadavek přesně.

- **Vytvoření nákupního seznamu**. Chceme vytvořit nákupní seznam, který zohlední, co už máme doma.

  Pro tuto funkci bychom se mohli pokusit vyřešit vše v jednom promptu, nebo úkol rozdělit do dvou promptů. Zkusme druhý přístup. Navrhujeme přidat další prompt, ale aby to fungovalo, musíme do něj jako kontext přidat výsledek předchozího promptu.

  Najděte část kódu, která vypisuje výsledek prvního promptu, a pod ni přidejte následující kód:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Všimněte si následujícího:

  1. Nový prompt vytváříme tak, že do něj přidáme výsledek prvního promptu:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Vytvoříme nový požadavek, ale vezmeme v úvahu také počet tokenů, o které jsme požádali v prvním promptu, takže tentokrát řekneme `max_output_tokens` je 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Když tento kód vyzkoušíme, dostaneme následující výstup:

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

Zatím máme funkční kód, ale můžeme provést několik úprav, abychom ho ještě vylepšili. Měli bychom například:

- **Oddělit tajné údaje od kódu**, například klíč API. Tajné údaje do kódu nepatří a měly by být uloženy na bezpečném místě. K oddělení tajných údajů od kódu můžeme použít proměnné prostředí a knihovny, jako je `python-dotenv` k jejich načtení ze souboru. Takto by to vypadalo v kódu:

  1. Vytvořte `.env` soubor s následujícím obsahem:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Poznámka: pro Azure OpenAI v Microsoft Foundry je třeba místo toho nastavit následující proměnné prostředí:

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

- **Něco málo o délce výstupu v tokenech**. Měli bychom zvážit, kolik tokenů potřebujeme k vygenerování požadovaného textu. Tokeny stojí peníze, takže bychom se měli snažit používat jich co nejméně. Můžeme například formulovat prompt tak, abychom použili méně tokenů?

  Počet použitých tokenů můžete změnit pomocí `max_output_tokens` parametru. Například pokud chcete použít 100 tokenů, zadali byste:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimentování s teplotou**. O teplotě jsme se dosud nezmínili, ale je důležitá pro to, jak náš program funguje. Čím vyšší je hodnota teploty, tím náhodnější bude výstup. Naopak čím nižší je hodnota teploty, tím předvídatelnější bude výstup. Zvažte, zda chcete, aby se výstup měnil, nebo ne.

  Teplotu můžete změnit pomocí `temperature` parametru. Například pokud chcete použít teplotu 0,5, zadali byste:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Poznámka: čím blíže je hodnota 1,0, tím různorodější je výstup.

- **Vzorkování závisí na modelu a nastavení uvažování**. Tyto příklady používají `gpt-6-luna` Notebooky `githubmodels-*` a ukázka v JavaScriptu používají Chat Completions, takže nastavují `reasoning_effort="none"` a `max_completion_tokens` místo toho. Toto nastavení zachovejte při porovnávání teplot. Starší `gpt-5-mini` ukázky nepodporovaly tyto ovládací prvky vzorkování a dříve používaná hostovaná varianta Llama bude vyřazena před uzávěrkou naší recenze. U modelu spuštěného se zapnutým uvažováním použijte:
  - **Prompt engineering** – jasné pokyny, příklady a strukturovaný výstup (viz lekci [04 – Prompt engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) nahrazují to, co dříve zajišťovaly parametry vzorkování.
  - **Řízení uvažování** – parametry jako reasoning effort//verbosity představují kompromis mezi hloubkou uvažování, latencí a náklady.

  Prostudujte [pokyny k parametrům GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) a [podporu uvažování v Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) než přejdete na jiný model. Model podporující uvažování nemusí automaticky přijímat parametry vzorkování. Nízký limit tokenů zahrnuje také tokeny uvažování, proto v těchto krátkých cvičeních uvažování vypínáme, aby zbylo místo pro viditelný výstup.

## Zadání

U tohoto zadání si můžete vybrat, co vytvoříte.

Zde je několik návrhů:

- Dále vylepšete aplikaci na generování receptů. Vyzkoušejte různé hodnoty teploty a prompty a zjistěte, co se vám podaří vytvořit.
- Vytvořte „studijního parťáka“. Tato aplikace by měla umět odpovídat na otázky týkající se nějakého tématu, například Pythonu. Můžete jí zadávat prompty jako „Co je určité téma v Pythonu?“ nebo ji požádat, aby vám ukázala kód k určitému tématu.
- Historický bot: oživte historii tím, že botovi zadáte roli určité historické postavy a budete se ho ptát na její život a dobu.

## Řešení

### Studijní parťák

Níže najdete výchozí prompt. Podívejte se, jak ho můžete použít a upravit podle svých představ.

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

K čemu slouží koncept teploty?

1. Řídí, jak náhodný je výstup.
1. Řídí, jak dlouhá je odpověď.
1. Řídí, kolik se použije tokenů.

## 🚀 Výzva

Při práci na zadání zkuste měnit teplotu: nastavte ji na 0, 0,5 a 1. Nezapomeňte, že hodnota 0 znamená nejmenší variabilitu a hodnota 1 největší. Která hodnota se pro vaši aplikaci hodí nejlépe?

## Skvělá práce! Pokračujte v učení

Po dokončení této lekce se podívejte na naši [kolekci kurzů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

Přejděte k lekci 7, kde se podíváme na to, jak [vytvářet chatovací aplikace](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->