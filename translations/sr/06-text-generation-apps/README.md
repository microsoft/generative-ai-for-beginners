# Израда апликација за генерисање текста

[![Израда апликација за генерисање текста](../../../translated_images/sr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Кликните на слику изнад да бисте погледали видео о овој лекцији)_

До сада сте током овог наставног програма видели да постоје кључни концепти као што су упити, па чак и цела област која се зове „инжењеринг упита“. Многи алати са којима можете да ступите у интеракцију, као што су ChatGPT, Office 365, Microsoft Power Platform и други, омогућавају вам да помоћу упита обавите неки задатак.

Да бисте такво искуство додали у апликацију, треба да разумете концепте као што су упити и довршавања и да изаберете библиотеку са којом ћете радити. Управо то ћете научити у овом поглављу.

## Увод

У овом поглављу ћете:

- Сазнати више о библиотеци openai и њеним кључним концептима.
- Направити апликацију за генерисање текста користећи openai.
- Разумети како да користите концепте као што су упит, температура и токени за израду апликације за генерисање текста.

## Циљеви учења

На крају ове лекције моћи ћете да:

- Објасните шта је апликација за генерисање текста.
- Направите апликацију за генерисање текста користећи openai.
- Конфигуришете апликацију тако да користи више или мање токена, а такође и промените температуру ради добијања разноврснијег излаза.

## Шта је апликација за генерисање текста?

Апликација коју направите обично има неку врсту интерфејса, као што је следећи:

- Заснован на командама. Апликације за конзолу су типичне апликације у којима уносите команду, а она обавља задатак. На пример, `git` је апликација заснована на командама.
- Кориснички интерфејс (UI). Неке апликације имају графичке корисничке интерфејсе (GUI) у којима кликћете на дугмад, уносите текст, бирате опције и друго.

### Апликације за конзолу и кориснички интерфејс су ограничене

Упоредите то са апликацијом заснованом на командама у коју уносите команду:

- **Ограничена је**. Не можете да унесете било коју команду, већ само оне које апликација подржава.
- **Зависи од језика**. Неке апликације подржавају много језика, али је апликација подразумевано направљена за одређени језик, чак и ако можете да додате подршку за још језика.

### Предности апликација за генерисање текста

По чему се онда апликација за генерисање текста разликује?

У апликацији за генерисање текста имате већу флексибилност и нисте ограничени на скуп команди или одређени језик уноса. Уместо тога, за интеракцију са апликацијом можете да користите природни језик. Још једна предност је то што већ ступате у интеракцију са извором података обученим на огромном корпусу информација, док традиционална апликација може бити ограничена на податке који се налазе у бази података.

### Шта могу да направим помоћу апликације за генерисање текста?

Много тога. На пример:

- **Четбот**. Четбот који одговара на питања о темама као што су ваша компанија и њени производи могао би бити добар избор.
- **Помоћник**. LLM-ови су одлични за задатке као што су сажимање текста, проналажење увида у тексту, писање текстова попут биографија и друго.
- **Помоћник за програмирање**. У зависности од језичког модела који користите, можете да направите помоћника за програмирање који вам помаже да пишете код. На пример, можете да користите производ као што је GitHub Copilot, као и ChatGPT, да вам помогне у писању кода.

## Како да почнем?

Потребно је да пронађете начин да се интегришете са LLM-ом, што обично подразумева следећа два приступа:

- Користите API. Овде састављате веб-захтеве са својим упитом и добијате генерисани текст.
- Користите библиотеку. Библиотеке обухватају API позиве и олакшавају њихово коришћење.

## Библиотеке/SDK-ови

Постоји неколико познатих библиотека за рад са LLM-овима, као што су:

- **openai**, ова библиотека олакшава повезивање са вашим моделом и слање упита.

Затим постоје библиотеке вишег нивоа, као што су:

- **Langchain**. Langchain је добро познат и подржава Python.
- **Semantic Kernel**. Semantic Kernel је библиотека компаније Microsoft која подржава језике C#, Python и Java.

## Прва апликација помоћу openai

Хајде да видимо како можемо да направимо прву апликацију, које су нам библиотеке потребне, колико је тога потребно и слично.

### Инсталирање openai

Постоји много библиотека за интеракцију са OpenAI-јем или Azure OpenAI-јем. Могуће је користити и бројне програмске језике, као што су C#, Python, JavaScript, Java и други. Изабрали смо да користимо Python библиотеку `openai`, па ћемо је инсталирати помоћу `pip`.

```bash
pip install openai
```

### Креирање ресурса

Треба да обавите следеће кораке:

- Креирајте налог на Azure-у [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Добијте приступ Azure OpenAI-ју. Идите на [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) и затражите приступ.

  > [!NOTE]
  > У време писања овог текста, потребно је да поднесете захтев за приступ Azure OpenAI-ју.

- Инсталирајте Python <https://www.python.org/>
- Креирајте ресурс Azure OpenAI Service. Погледајте овај водич да бисте сазнали како да [креирате ресурс](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Проналажење API кључа и крајње тачке

У овом тренутку треба да кажете библиотеци `openai` који API кључ да користи. Да бисте пронашли API кључ, идите у одељак „Keys and Endpoint“ ресурса Azure OpenAI и копирајте вредност „Key 1“.

![Окно ресурса „Keys and Endpoint“ на порталу Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Када копирате ове информације, рецимо библиотекама да их користе.

> [!NOTE]
> Препоручљиво је да API кључ држите одвојено од кода. То можете да урадите помоћу променљивих окружења.
>
> - Подесите променљиву окружења `OPENAI_API_KEY` на вредност вашег API кључа.
>   `export OPENAI_API_KEY='sk-...'`

### Подешавање конфигурације за Azure

Ако користите Azure OpenAI (сада део Microsoft Foundry-ја), ево како да подесите конфигурацију. Користимо стандардног клијента `OpenAI` усмереног на крајњу тачку `/openai/v1/` услуге Azure OpenAI, који ради са Responses API-јем и не захтева `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Изнад подешавамо следеће:

- `api_key`, ово је ваш API кључ који можете пронаћи на порталу Azure или Microsoft Foundry.
- `base_url`, ово је крајња тачка вашег ресурса Foundry са додатим суфиксом `/openai/v1/`. Стабилна v1 крајња тачка ради и са OpenAI-јем и са Azure OpenAI-јем, без управљања `api_version`.

> [!NOTE] > `os.environ` чита променљиве окружења. Можете да га користите за читање променљивих окружења као што су `AZURE_OPENAI_API_KEY` и `AZURE_OPENAI_ENDPOINT`. Подесите ове променљиве окружења у терминалу или помоћу библиотеке као што је `dotenv`.

## Генерисање текста

Текст се генерише помоћу Responses API-ја преко методе `responses.create`. Ево примера:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

У горњем коду креирамо одговор и прослеђујемо модел који желимо да користимо и упит. Затим штампамо генерисани текст помоћу `response.output_text`.

### Разговори са више размена

Responses API је погодан и за генерисање текста у једној размени и за четботове са више размена — прослеђујете листу порука у `input` да бисте изградили разговор:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Више о овој функционалности у наредном поглављу.

## Вежба — ваша прва апликација за генерисање текста

Сада када смо научили како да подесимо и конфигуришемо openai, време је да направите прву апликацију за генерисање текста. Да бисте направили апликацију, пратите ове кораке:

1. Креирајте виртуелно окружење и инсталирајте openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ако користите Windows, унесите `venv\Scripts\activate` уместо `source venv/bin/activate`.

   > [!NOTE]
   > Пронађите Azure OpenAI кључ тако што ћете отићи на [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) и потражити `Open AI`, изабрати `Open AI resource`, затим изабрати `Keys and Endpoint` и копирати вредност `Key 1`.

1. Креирајте датотеку _app.py_ и унесите следећи код:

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
   > Ако користите обичан OpenAI (не Azure), употребите `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (без `base_url`) и проследите назив модела као што је `gpt-5-mini` уместо назива примене.

   Требало би да видите излаз сличан следећем:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Различите врсте упита за различите задатке

Сада сте видели како да генеришете текст помоћу упита. Имате чак и програм који ради и који можете да измените како бисте генерисали различите врсте текста.

Упити се могу користити за разне задатке. На пример:

- **Генерисање одређене врсте текста**. На пример, можете да генеришете песму, питања за квиз итд.
- **Проналажење информација**. Упите можете да користите за тражење информација, као у следећем примеру: „Шта значи CORS у веб-развоју?“.
- **Генерисање кода**. Упите можете да користите за генерисање кода, на пример за прављење регуларног израза који служи за проверу имејлова. Или зашто не бисте генерисали цео програм, као што је веб-апликација?

## Практичнији пример: генератор рецепата

Замислите да код куће имате састојке и желите нешто да скувате. За то вам је потребан рецепт. Рецепте можете да пронађете помоћу претраживача или да у ту сврху употребите LLM.

Можете да напишете упит као што је овај:

> „Прикажи ми 5 рецепата за јело са следећим састојцима: пилетином, кромпиром и шаргарепом. За сваки рецепт наведи све употребљене састојке.“

На основу горњег упита могли бисте да добијете одговор сличан следећем:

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

Ово је одличан резултат, сада знам шта да кувам. У овом тренутку корисна би могла бити следећа побољшања:

- Избацивање састојака које не волим или на које сам алергичан.
- Прављење листе за куповину, ако немам све састојке код куће.

За горе наведене случајеве додајмо још један упит:

> „Уклоните рецепте са белим луком јер сам алергичан на њега и замените га нечим другим. Такође, направите листу за куповину за ове рецепте, узимајући у обзир да већ имам пилетину, кромпир и шаргарепу код куће.“

Сада имате нови резултат, и то:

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

То је ваших пет рецепата, у којима се не помиње бели лук, а имате и листу за куповину која узима у обзир оно што већ имате код куће.

## Вежба — направите генератор рецепата

Сада када смо разрадили један сценарио, напишимо код који одговара приказаном сценарију. Да бисте то урадили, пратите ове кораке:

1. За почетак користите постојећу датотеку _app.py_
1. Пронађите променљиву `prompt` и замените њен код следећим:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ако сада покренете код, требало би да видите излаз сличан овом:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > НАПОМЕНА: ваш LLM није детерминистички, па сваки пут када покренете програм можете добити различите резултате.

   Одлично, хајде да видимо како можемо да побољшамо ствари. Да бисмо то урадили, желимо да код буде флексибилан, тако да састојци и број рецепата могу да се прилагођавају и мењају.

1. Изменимо код на следећи начин:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Пробно покретање овог кода могло би да изгледа овако:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Побољшање додавањем филтера и листе за куповину

Сада имамо функционалну апликацију која може да прави рецепте и флексибилна је јер се ослања на унос корисника, како у погледу броја рецепата тако и у погледу употребљених састојака.

Да бисмо је додатно побољшали, желимо да додамо следеће:

- **Избацивање састојака помоћу филтера**. Желимо да можемо да избацимо састојке које не волимо или на које смо алергични. Да бисмо то постигли, можемо да изменимо постојећи упит и на његов крај додамо услов филтера, као што је приказано:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Изнад додајемо `{filter}` на крај упита и такође преузимамо вредност филтера од корисника.

  Пример уноса при покретању програма сада може да изгледа овако:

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

  Као што видите, сви рецепти који садрже млеко су изостављени. Али ако не подносите лактозу, можда ћете желети да изоставите и рецепте који садрже сир, па је важно да будете прецизни.

- **Прављење листе за куповину**. Желимо да направимо листу за куповину која узима у обзир оно што већ имамо код куће.

  За ову функционалност могли бисмо да покушамо да све решимо једним упитом или да поделимо задатак на два упита. Хајде да испробамо овај други приступ. Предлажемо да додамо још један упит, али да би то функционисало, резултат првог упита треба да додамо као контекст другом упиту.

  Пронађите део кода који исписује резултат првог упита и испод њега додајте следећи код:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Обратите пажњу на следеће:

  1. Састављамо нови упит додавањем резултата првог упита у нови упит:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  Шаљемо нови захтев, али узимамо у обзир и број токена који смо затражили у првом упиту, па овог пута постављамо `max_output_tokens` на 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Када испробамо овај код, добићемо следећи излаз:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Побољшајте своје подешавање

Оно што до сада имамо је код који ради, али постоје неке измене које би требало да унесемо како бисмо га додатно побољшали. Ево неких ствари које би требало да урадимо:

- **Одвојите тајне од кода**, попут API кључа. Тајне не треба да буду у коду и треба их чувати на безбедном месту. Да бисмо одвојили тајне од кода, можемо да користимо променљиве окружења и библиотеке попут `python-dotenv` да бисмо их учитали из датотеке. Ево како би то изгледало у коду:

  1. Направите датотеку `.env` са следећим садржајем:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Напомена: за Azure OpenAI у Microsoft Foundry-ју, уместо тога треба да поставите следеће променљиве окружења:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     У коду бисте учитали променљиве окружења овако:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Неколико речи о дужини токена**. Требало би да размотримо колико нам је токена потребно да генеришемо жељени текст. Токени коштају, па би, кад год је то могуће, требало да настојимо да их користимо штедљиво. На пример, можемо ли да формулишемо упит тако да користимо мање токена?

  Да бисте променили број коришћених токена, можете да користите параметар `max_output_tokens`. На пример, ако желите да користите 100 токена, урадили бисте следеће:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Експериментисање са температуром**. Температуру до сада нисмо спомињали, али она је важна за то како се наш програм понаша. Што је вредност температуре виша, излаз ће бити насумичнији. Супротно томе, што је вредност температуре нижа, излаз ће бити предвидљивији. Размислите да ли желите варијације у излазу.

  Да бисте променили температуру, можете да користите параметар `temperature`. На пример, ако желите да користите температуру 0.5, урадили бисте следеће:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Напомена: што је вредност ближа 1.0, излаз ће бити разноврснији.

- **Модели за резоновање не користе `temperature`**. Ово је важна промена у 2026. години. Тренутни модели на Microsoft Foundry-ју који нису застарели јесу **модели за резоновање** (породица GPT-5, серија o) — и они **не подржавају `temperature` нити `top_p`** (нити `max_tokens`; користите `max_output_tokens`). Ако пошаљете `temperature` у `gpt-5-mini`, добићете грешку „параметар није подржан“. Дакле, да бисте испробали пример са температуром изнад, изаберите модел који и даље подржава контроле узорковања — на пример, отворени модел **Llama**, као што је `Llama-3.3-70B-Instruct` из [каталога модела Microsoft Foundry-ја](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), који се позива преко крајње тачке Foundry Models / Azure AI Inference (на исти начин као у примерима за `githubmodels-*`). За моделе за резоновање попут GPT-5, излаз се усмерава на другачији начин:
  - **Инжењеринг упита** — јасна упутства, примери и структурисани излаз (погледајте лекцију [04 - Инжењеринг упита](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) обављају посао који су раније обављала подешавања узорковања.
  - **Контроле резоновања** — параметри попут нивоа резоновања и опширности представљају компромис између дубине резоновања, кашњења и цене.

  Укратко: `temperature`/`top_p` су и даље важећи за многе моделе (Llama, Mistral, Phi и породицу GPT-4.x — мада GPT-4.x постаје застарео), али се развој усмерава ка инжењерингу упита и контролама резоновања за моделе за резоновање попут GPT-5.

## Задатак

За овај задатак можете да изаберете шта ћете направити.

Ево неколико предлога:

- Дорађивањем апликације за генерисање рецепата покушајте да је додатно побољшате. Играјте се вредностима температуре и упитима да бисте видели шта можете да смислите.
- Направите „помоћника за учење“. Ова апликација треба да може да одговара на питања о некој теми, на пример о Пајтону. Можете да користите упите попут „Шта је одређена тема у Пајтону?“ или упит у ком тражите да вам прикаже код за одређену тему итд.
- Направите историјског бота који оживљава историју тако што ћете му задати да глуми одређену историјску личност и постављати му питања о њеном животу и времену у ком је живела.

## Решење

### Помоћник за учење

У наставку је почетни упит. Погледајте како можете да га користите и прилагодите својим потребама.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Историјски бот

Ево неколико упита које бисте могли да користите:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Провера знања

Шта ради концепт температуре?

1. Контролише колико је излаз насумичан.
1. Контролише колико је одговор дугачак.
1. Контролише колико се токена користи.

## 🚀 Изазов

Док радите на задатку, испробајте различите вредности температуре: 0, 0.5 и 1. Имајте на уму да 0 доноси најмање варијација, а 1 највише. Која вредност најбоље одговара вашој апликацији?

## Одличан посао! Наставите са учењем

Када завршите ову лекцију, погледајте нашу [колекцију материјала за учење о генеративној вештачкој интелигенцији](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!

Пређите на лекцију 7, у којој ћемо погледати како да [направите апликације за ћаскање](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->