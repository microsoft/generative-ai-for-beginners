# Израда апликација за генерисање текста

[![Израда апликација за генерисање текста](../../../translated_images/sr/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Кликните на слику изнад да бисте погледали видео о овој лекцији)_

До сада сте у овом наставном програму видели да постоје основни концепти као што су упити, па чак и читаво поље које се зове „инжењеринг упита“. Многи алати са којима можете да комуницирате, као што су ChatGPT, Office 365, Microsoft Power Platform и други, подржавају употребу упита за обављање различитих задатака.

Да бисте такво искуство додали у апликацију, треба да разумете концепте као што су упити и довршавања и да изаберете библиотеку са којом ћете радити. Управо то ћете научити у овом поглављу.

## Увод

У овом поглављу ћете:

- Сазнати више о библиотеци openai и њеним основним концептима.
- Направити апликацију за генерисање текста помоћу библиотеке openai.
- Научити како да користите концепте као што су упит, температура и токени за израду апликације за генерисање текста.

## Циљеви учења

На крају ове лекције моћи ћете да:

- Објасните шта је апликација за генерисање текста.
- Направите апликацију за генерисање текста помоћу библиотеке openai.
- Конфигуришете апликацију тако да користи више или мање токена, као и да промените температуру ради разноврснијег резултата.

## Шта је апликација за генерисање текста?

Обично апликација коју правите има неку врсту интерфејса, као што је приказано у наставку:

- Засноване на командама. Конзолне апликације су типичне апликације у којима унесете команду, а она изврши задатак. На пример, `git` је апликација заснована на командама.
- Кориснички интерфејс (КИ). Неке апликације имају графичке корисничке интерфејсе (ГКИ) у којима кликћете на дугмад, уносите текст, бирате опције и друго.

### Конзолне апликације и апликације са корисничким интерфејсом су ограничене

Упоредите то са апликацијом заснованом на командама, у којој уносите команду:

- **Ограничена је**. Не можете да унесете било коју команду, већ само оне које апликација подржава.
- **Специфичне за језик**. Неке апликације подржавају више језика, али је апликација подразумевано направљена за одређени језик, чак и ако можете да додате подршку за друге језике.

### Предности апликација за генерисање текста

По чему се апликација за генерисање текста разликује?

У апликацији за генерисање текста имате већу флексибилност и нисте ограничени на скуп команди или одређени језик уноса. Уместо тога, са апликацијом можете да комуницирате природним језиком. Још једна предност је то што већ комуницирате са извором података обученим на огромном корпусу информација, док традиционална апликација може бити ограничена садржајем базе података.

### Шта могу да направим помоћу апликације за генерисање текста?

Можете да направите много тога. На пример:

- **Четбот**. Четбот који одговара на питања о темама као што су ваша компанија и њени производи може бити добар избор.
- **Помоћник**. Велики језички модели су одлични за задатке као што су сажимање текста, извлачење увида из текста, писање текстова попут биографија и друго.
- **Помоћник за програмирање**. У зависности од језичког модела који користите, можете да направите помоћника за програмирање који вам помаже да пишете код. На пример, можете да користите производ као што је GitHub Copilot, као и ChatGPT, да би вам помогли у писању кода.

## Како да почнем?

Потребно је да пронађете начин да се интегришете са великим језичким моделом, што обично подразумева два следећа приступа:

- Користите API. Овде састављате веб-захтеве са својим упитом и добијате генерисани текст.
- Користите библиотеку. Библиотеке обједињују API позиве и олакшавају њихову употребу.

За Microsoft Foundry пратите упутства за [подешавање добављача и животног циклуса](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
пре примене. Самостални [пример рецепта за Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
подржава или дозвољени кључ ресурса или [потврду идентитета без кључа помоћу Microsoft Entra ID-а](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Ова промена начина потврде идентитета односи се само на ову скрипту; бележнице и
примери за TypeScript задржавају документовано подешавање засновано на кључу.

## Библиотеке/SDK-ови

Постоји неколико познатих библиотека за рад са великим језичким моделима, као што су:

- **openai**, ова библиотека олакшава повезивање са вашим моделом и слање упита.

Постоје и библиотеке које раде на вишем нивоу, као што су:

- **Langchain**. Langchain је познат и подржава Python.
- **Semantic Kernel**. Semantic Kernel је Microsoft-ова библиотека која подржава језике C#, Python и Java.

## Прва апликација помоћу библиотеке openai

Погледајмо како можемо да направимо прву апликацију, које су нам библиотеке потребне, колико је посла потребно и слично.

### Инсталирање библиотеке openai

Постоје многе библиотеке за интеракцију са OpenAI-јем или Azure OpenAI-јем. Могуће је користити и бројне програмске језике, као што су C#, Python, JavaScript, Java и други. Одлучили смо да користимо `openai` Python библиотеку, па ћемо је инсталирати помоћу `pip` .

```bash
pip install openai
```

### Креирање ресурса

Потребно је да обавите следеће кораке:

- Направите налог на Azure-у [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Остварите приступ услузи Azure OpenAI. Идите на [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) и затражите приступ.

  > [!NOTE]
  > У време писања овог текста, потребно је да поднесете захтев за приступ услузи Azure OpenAI.

- Инсталирајте Python <https://www.python.org/>
- Направите ресурс услуге Azure OpenAI. У овом водичу погледајте како да [направите ресурс](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Проналажење API кључа и крајње тачке

У овом тренутку треба да наведете својој `openai` библиотеци који API кључ да користи. Да бисте пронашли API кључ, идите у одељак „Keys and Endpoint“ свог ресурса Azure OpenAI и копирајте вредност „Key 1“.

![Окно ресурса Keys and Endpoint на порталу Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Сада када сте копирали ове информације, подесимо библиотеке да их користе.

> [!NOTE]
> Препоручује се да API кључ одвојите од кода. То можете да урадите помоћу променљивих окружења.
>
> - Подесите променљиву окружења `OPENAI_API_KEY` на вредност свог API кључа.
>   `export OPENAI_API_KEY='sk-...'`

### Подешавање конфигурације за Azure

Ако користите Azure OpenAI (који је сада део услуге Microsoft Foundry), ево како да подесите конфигурацију. Користимо стандардни `OpenAI` клијент усмерен на крајњу тачку услуге Azure OpenAI `/openai/v1/` , који ради са API-јем Responses и не захтева `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

У горњем примеру подешавамо следеће:

- `api_key`, ово је ваш API кључ који можете да пронађете на порталу Azure или Microsoft Foundry.
- `base_url`, ово је крајња тачка вашег ресурса Foundry са додатим `/openai/v1/` . Стабилна крајња тачка v1 ради и са OpenAI-јем и са Azure OpenAI-јем без `api_version` управљања.

> [!NOTE] > `os.environ` чита променљиве окружења. Можете да га користите за читање променљивих окружења као што су `AZURE_OPENAI_API_KEY` и `AZURE_OPENAI_ENDPOINT`. Подесите ове променљиве окружења у терминалу или помоћу библиотеке као што је `dotenv`.

## Генерисање текста

Текст се генерише коришћењем API-ја Responses преко методе `responses.create` . Ево примера:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

У горњем коду креирамо одговор и прослеђујемо модел који желимо да користимо и упит. Затим исписујемо генерисани текст помоћу `response.output_text`.

### Разговори са више порука

API Responses је погодан и за генерисање текста у једном кораку и за четботове са више порука — проследите листу порука у `input` да бисте изградили разговор:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Више о овој функционалности у наредном поглављу.

## Вежба — ваша прва апликација за генерисање текста

Сада када смо научили како да подесимо и конфигуришемо библиотеку openai, време је да направите своју прву апликацију за генерисање текста. Пратите следеће кораке:

1. Направите виртуелно окружење и инсталирајте библиотеку openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ако користите Windows, унесите `venv\Scripts\activate` уместо `source venv/bin/activate`.

   > [!NOTE]
   > Пронађите свој Azure OpenAI кључ тако што ћете отићи на [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) и потражити `Open AI` и изабрати `Open AI resource` а затим изабрати `Keys and Endpoint` и копирати вредност `Key 1` .

1. Направите датотеку _app.py_ и у њу унесите следећи код:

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
   > Ако користите обични OpenAI (а не Azure), користите `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (без `base_url`) и проследите назив модела, као што је `gpt-6-luna` уместо назива примене. Погледајте [преглед животног циклуса специфичан за добављача](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure и директни OpenAI имају различите распореде.

   Требало би да видите резултат сличан следећем:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Различите врсте упита за различите потребе

Сада сте видели како се текст генерише помоћу упита. Имате и покренут програм који можете да измените и прилагодите за генерисање различитих врста текста.

Упити се могу користити за разне задатке. На пример:

- **Генерисање врсте текста**. На пример, можете да генеришете песму, питања за квиз и слично.
- **Проналажење информација**. Упите можете да користите за тражење информација, као у следећем примеру: „Шта значи CORS у развоју веб-апликација?“
- **Генерисање кода**. Упите можете да користите за генерисање кода, на пример за прављење регуларног израза који служи за проверу адреса е-поште, или чак за генерисање целог програма, као што је веб-апликација.

## Практичнији пример употребе: генератор рецепата

Замислите да имате састојке код куће и желите нешто да скувате. За то вам је потребан рецепт. Рецепте можете да потражите помоћу претраживача или да за то употребите велики језички модел.

Можете да напишете упит, на пример:

> „Прикажи ми 5 рецепата за јело са следећим састојцима: пилетина, кромпир и шаргарепа. За сваки рецепт наведи све употребљене састојке.“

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

Ово је одличан резултат, сада знам шта да скувам. У овом тренутку корисна побољшања би могла бити:

- Избацивање састојака које не волим или на које сам алергичан.
- Прављење списка за куповину у случају да код куће немам све састојке.

За наведене случајеве додајмо још један упит:

> „Уклони рецепте са белим луком јер сам алергичан на њега и замени га нечим другим. Такође, направи списак за куповину за рецепте, узимајући у обзир да већ имам пилетину, кромпир и шаргарепу.“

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

То је ваших пет рецепата, без белог лука, а имате и списак за куповину који узима у обзир оно што већ имате код куће.

## Вежба — направите генератор рецепата

Сада када смо разрадили један сценарио, напишимо код који одговара приказаном сценарију. Урадите следеће:

1. Користите постојећу датотеку _app.py_ као почетну тачку
1. Пронађите променљиву `prompt` и замените њен код следећим:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ако сада покренете код, требало би да видите резултат сличан следећем:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > НАПОМЕНА: ваш велики језички модел је недетерминистички, па можете да добијете различите резултате сваки пут када покренете програм.

   Одлично, погледајмо како можемо да побољшамо ствари. Желимо да се уверимо да је код флексибилан, тако да се састојци и број рецепата могу прилагођавати и мењати.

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

### Побољшање додавањем филтера и списка за куповину

Сада имамо функционалну апликацију која може да прави рецепте и флексибилна је јер се ослања на унос корисника — и за број рецепата и за употребљене састојке.

Да бисмо је додатно побољшали, желимо да додамо следеће:

- **Филтрирање састојака**. Желимо да можемо да избацимо састојке које не волимо или на које смо алергични. Да бисмо то постигли, можемо да изменимо постојећи упит и на његов крај додамо услов за филтрирање, овако:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Изнад додајемо `{filter}` на крај упита, а од корисника преузимамо и вредност филтера.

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

  Као што видите, сви рецепти који садрже млеко су филтрирани. Међутим, ако не подносите лактозу, можда ћете желети да филтрирате и рецепте са сиром, па је потребно да то јасно наведете.

- **Прављење списка за куповину**. Желимо да направимо списак за куповину узимајући у обзир оно што већ имамо код куће.

  За ову функционалност могли бисмо да покушамо да све решимо једним упитом или да то поделимо на два упита. Испробајмо други приступ. Предлажемо да додате још један упит, али да би то функционисало, резултат првог упита треба додати као контекст другом упиту.

  Пронађите део кода који исписује резултат првог упита и испод њега додајте следећи код:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Обратите пажњу на следеће:

  1. Pravimo novi prompt tako što rezultat prvog prompta dodajemo u novi prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Pravimo novi zahtev, ali uzimamo u obzir i broj tokena koje smo tražili u prvom promptu, pa ovog puta kažemo `max_output_tokens` iznosi 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Isprobajmo ovaj kod; sada dobijamo sledeći izlaz:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Poboljšajte svoje podešavanje

Do sada imamo kod koji radi, ali trebalo bi da napravimo nekoliko izmena kako bismo ga dodatno poboljšali. Neke od stvari koje bi trebalo da uradimo su:

- **Odvojite tajne od koda**, kao što je API ključ. Tajne ne treba da budu deo koda i treba ih čuvati na bezbednom mestu. Da bismo odvojili tajne od koda, možemo da koristimo promenljive okruženja i biblioteke kao što je `python-dotenv` da bismo ih učitali iz datoteke. Evo kako bi to izgledalo u kodu:

  1. Napravite datoteku `.env` sa sledećim sadržajem:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Imajte na umu da za Azure OpenAI u Microsoft Foundry-ju umesto toga treba da podesite sledeće promenljive okruženja:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     U kodu biste učitali promenljive okruženja ovako:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **O dužini odgovora**. Treba da razmislimo o tome koliko nam je tokena potrebno da bismo generisali željeni tekst. Tokeni koštaju, pa bi trebalo da se trudimo da ih koristimo štedljivo kad god je to moguće. Na primer, možemo li drugačije da formulišemo prompt kako bismo koristili manje tokena?

  Da biste promenili broj korišćenih tokena, možete da upotrebite parametar `max_output_tokens` . Na primer, ako želite da koristite 100 tokena, uradili biste sledeće:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Eksperimentisanje s temperaturom**. Temperaturu do sada nismo pominjali, ali ona je važan faktor u tome kako se naš program ponaša. Što je vrednost temperature viša, izlaz će biti nasumičniji. Obrnuto, što je vrednost temperature niža, izlaz će biti predvidljiviji. Razmislite o tome da li želite varijacije u izlazu.

  Da biste promenili temperaturu, možete da upotrebite parametar `temperature` . Na primer, ako želite da koristite temperaturu 0,5, uradili biste sledeće:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Imajte na umu da su rezultati raznovrsniji što je vrednost bliža 1,0.

- **Uzorkovanje zavisi od modela i podešavanja rezonovanja**. U ovim primerima koristi se `gpt-6-luna` uz isključeno rezonovanje. Sveske o temperaturi i JavaScript primer koriste Chat Completions, pa podešavaju `githubmodels-*` i `reasoning_effort="none"` umesto toga. Zadržite to podešavanje kada upoređujete temperature. Stariji `max_completion_tokens` primeri nisu podržavali ove kontrole uzorkovanja, a prethodni izbor hostovanog modela Llama povlači se pre krajnjeg datuma naše provere. Za model koji radi uz uključeno rezonovanje, koristite: `gpt-5-mini` Prompt inženjering
  - **— jasna uputstva, primeri i strukturisani izlaz** pogledajte lekciju (04 – Prompt inženjering [obavljaju posao koji su ranije obavljala podešavanja uzorkovanja.](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) Kontrole rezonovanja
  - **— parametri poput intenziteta rezonovanja** i opširnosti predstavljaju kompromis između dubine rezonovanja, kašnjenja i cene./Pogledajte smernice za parametre

  GPT-6 [i](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) podršku za rezonovanje u Azure-u [pre nego što promenite model. Model koji podržava rezonovanje ne prihvata automatski kontrole uzorkovanja. I mali ograničeni broj tokena obuhvata tokene za rezonovanje, pa je u ovim kratkim vežbama rezonovanje isključeno kako bi ostalo prostora za vidljiv izlaz.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) Zadatak

## Za ovaj zadatak možete da izaberete šta ćete napraviti.

Evo nekoliko predloga:

Dodatno doradite aplikaciju za generisanje recepata. Isprobajte različite vrednosti temperature i promptove da biste videli šta možete da napravite.

- Napravite „drugara za učenje“. Ova aplikacija treba da odgovara na pitanja o nekoj temi, na primer o Pythonu. Možete da koristite promptove poput „Šta je određeni pojam u Pythonu?“ ili prompt koji traži da prikaže kod za određenu temu i slično.
- Bot za istoriju: oživite istoriju tako što ćete botu zadati da glumi određenu istorijsku ličnost, pa mu postavljajte pitanja o njenom životu i vremenu u kom je živela.
- Rešenje

## Drug za učenje

### U nastavku je početni prompt. Pogledajte kako možete da ga upotrebite i prilagodite svojim željama.

Bot za istoriju

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Evo nekoliko promptova koje biste mogli da koristite:

Provera znanja

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Šta radi koncept temperature?

Kontroliše koliko je izlaz nasumičan.

1. Kontroliše koliko je odgovor dugačak.
1. Kontroliše koliko se tokena koristi.
1. 🚀 Izazov

## Dok radite na zadatku, pokušajte da menjate temperaturu: postavite je na 0, 0,5 i 1. Imajte na umu da je 0 najmanje, a 1 najviše raznovrsna vrednost. Koja vrednost najbolje odgovara vašoj aplikaciji?

Odlično urađeno

## Nastavite učenje! Kada završite ovu lekciju, pogledajte našu kolekciju

za učenje generativne veštačke inteligencije [da biste nastavili da unapređujete svoje znanje o generativnoj veštačkoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Pređite na lekciju 7, gde ćemo pogledati kako da!

pravite aplikacije za ćaskanje [!](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->