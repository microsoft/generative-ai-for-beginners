# Създаване на приложения за генериране на текст

[![Създаване на приложения за генериране на текст](../../../translated_images/bg/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Щракнете върху изображението по-горе, за да гледате видеоклип към този урок)_

Досега в тази учебна програма видяхте, че има основни понятия като подканите и дори цяла дисциплина, наречена „инженеринг на подканите“. Много инструменти, с които можете да взаимодействате, като ChatGPT, Office 365, Microsoft Power Platform и други, ви позволяват да използвате подканите, за да постигате определени цели.

За да добавите подобно изживяване към приложение, трябва да разбирате понятия като подканите и генерираните отговори и да изберете библиотека, с която да работите. Точно това ще научите в тази глава.

## Въведение

В тази глава ще:

- Научите за библиотеката openai и основните ѝ понятия.
- Създадете приложение за генериране на текст с помощта на openai.
- Разберете как да използвате понятия като подкана, температура и токени, за да създадете приложение за генериране на текст.

## Цели на обучението

В края на този урок ще можете да:

- Обясните какво представлява приложение за генериране на текст.
- Създадете приложение за генериране на текст с помощта на openai.
- Конфигурирате приложението си да използва повече или по-малко токени и да променяте температурата за разнообразен резултат.

## Какво представлява приложението за генериране на текст?

Обикновено, когато създавате приложение, то има някакъв вид интерфейс, като например:

- Управление чрез команди. Конзолните приложения са типични приложения, в които въвеждате команда и тя изпълнява задача. Например `git` е приложение, управлявано чрез команди.
- Потребителски интерфейс (UI). Някои приложения имат графични потребителски интерфейси (GUI), в които щраквате върху бутони, въвеждате текст, избирате опции и други.

### Конзолните приложения и приложенията с потребителски интерфейс са ограничени

Сравнете го с приложение, управлявано чрез команди, в което въвеждате команда:

- **Ограничено е**. Не можете просто да въведете произволна команда, а само поддържаните от приложението команди.
- **Специфично за език**. Някои приложения поддържат много езици, но по подразбиране приложението е създадено за конкретен език, дори ако можете да добавите поддръжка и за други езици.

### Предимства на приложенията за генериране на текст

С какво се различава приложението за генериране на текст?

В приложение за генериране на текст имате повече гъвкавост и не сте ограничени до набор от команди или конкретен език за въвеждане. Вместо това можете да използвате естествен език, за да взаимодействате с приложението. Друго предимство е, че вече взаимодействате с източник на данни, обучен върху огромен корпус от информация, докато традиционното приложение може да е ограничено до съдържанието на база данни.

### Какво мога да създам с приложение за генериране на текст?

Има много неща, които можете да създадете. Например:

- **Чатбот**. Чатбот, който отговаря на въпроси по различни теми, например за вашата компания и нейните продукти, може да е добър избор.
- **Помощник**. Големите езикови модели (LLM) са чудесни за задачи като обобщаване на текст, извличане на полезна информация от текст, създаване на текстове като автобиографии и други.
- **Асистент за програмиране**. В зависимост от използвания езиков модел можете да създадете асистент за програмиране, който ви помага да пишете код. Например, можете да използвате продукт като GitHub Copilot, както и ChatGPT, за да ви помагат да пишете код.

## Как да започна?

Трябва да намерите начин да се интегрирате с LLM, което обикновено включва следните два подхода:

- Използвайте API. Тук създавате уеб заявки с вашата подкана и получавате генериран текст в отговор.
- Използвайте библиотека. Библиотеките капсулират извикванията към API и ги правят по-лесни за използване.

## Библиотеки/SDK

Има няколко добре познати библиотеки за работа с LLM, като например:

- **openai** — тази библиотека улеснява свързването с вашия модел и изпращането на подканите.

Съществуват и библиотеки, които работят на по-високо ниво, като например:

- **Langchain**. Langchain е добре позната библиотека с поддръжка на Python.
- **Semantic Kernel**. Semantic Kernel е библиотека на Microsoft с поддръжка на езиците C#, Python и Java.

## Първо приложение с openai

Нека видим как можем да създадем първото си приложение, от какви библиотеки се нуждаем, колко е необходимо и т.н.

### Инсталиране на openai

Има много библиотеки за взаимодействие с OpenAI или Azure OpenAI. Можете да използвате и множество езици за програмиране, например C#, Python, JavaScript, Java и други. Избрахме да използваме библиотеката `openai` за Python, затова ще използваме `pip`, за да я инсталираме.

```bash
pip install openai
```

### Създаване на ресурс

Трябва да изпълните следните стъпки:

- Създайте акаунт в Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Получете достъп до Azure OpenAI. Отидете на [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) и поискайте достъп.

  > [!NOTE]
  > Към момента на писане трябва да подадете заявление за достъп до Azure OpenAI.

- Инсталирайте Python <https://www.python.org/>
- Създайте ресурс на Azure OpenAI Service. В това ръководство вижте как да [създадете ресурс](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Намиране на API ключа и крайната точка

На този етап трябва да укажете на библиотеката `openai` кой API ключ да използва. За да намерите API ключа си, отидете в раздела „Keys and Endpoint“ на ресурса си в Azure OpenAI и копирайте стойността „Key 1“.

![Екранът с ресурса Keys and Endpoint в Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

След като копирате тази информация, нека настроим библиотеките да я използват.

> [!NOTE]
> Препоръчително е API ключът да е отделен от кода. Можете да го направите с помощта на променливи на средата.
>
> - Задайте променливата на средата `OPENAI_API_KEY` да съдържа вашия API ключ.
>   `export OPENAI_API_KEY='sk-...'`

### Настройване на конфигурацията на Azure

Ако използвате Azure OpenAI (сега част от Microsoft Foundry), ето как да настроите конфигурацията. Използваме стандартния клиент `OpenAI`, насочен към крайната точка `/openai/v1/` на Azure OpenAI. Той работи с Responses API и не изисква `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

По-горе задаваме следното:

- `api_key` — това е вашият API ключ, който можете да намерите в Azure Portal или портала Microsoft Foundry.
- `base_url` — това е крайната точка на вашия ресурс във Foundry, към която е добавено `/openai/v1/`. Стабилната крайна точка v1 работи както с OpenAI, така и с Azure OpenAI, без управление на `api_version`.

> [!NOTE] > `os.environ` чете променливите на средата. Можете да го използвате за четене на променливи на средата като `AZURE_OPENAI_API_KEY` и `AZURE_OPENAI_ENDPOINT`. Задайте тези променливи на средата в терминала си или с помощта на библиотека като `dotenv`.

## Генериране на текст

За да генерирате текст, използвайте Responses API чрез метода `responses.create`. Ето пример:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

В горния код създаваме отговор и предаваме модела, който искаме да използваме, както и подканата. След това отпечатваме генерирания текст чрез `response.output_text`.

### Разговори с множество ходове

Responses API е подходящ както за генериране на текст с един ход, така и за чатботове с множество ходове — предоставяте списък със съобщения в `input`, за да изградите разговор:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Повече за тази функционалност ще научите в следваща глава.

## Упражнение — първото ви приложение за генериране на текст

След като научихме как да настроим и конфигурираме openai, е време да създадем първото си приложение за генериране на текст. За да създадете приложението си, изпълнете следните стъпки:

1. Създайте виртуална среда и инсталирайте openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Ако използвате Windows, въведете `venv\Scripts\activate` вместо `source venv/bin/activate`.

   > [!NOTE]
   > Намерете ключа си за Azure OpenAI, като отидете на [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), потърсите `Open AI` и го изберете, след това изберете `Open AI resource`, после `Keys and Endpoint` и копирайте стойността `Key 1`.

1. Създайте файл _app.py_ и добавете следния код:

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
   > Ако използвате обикновен OpenAI (а не Azure), използвайте `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (без `base_url`) и предайте име на модел като `gpt-5-mini` вместо име на внедряване.

   Трябва да видите резултат, подобен на следния:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Различни видове подканите за различни задачи

Сега вече видяхте как да генерирате текст с помощта на подкана. Вече имате и работеща програма, която можете да променяте, за да генерирате различни видове текст.

Подканите могат да се използват за всякакви задачи. Например:

- **Генериране на определен вид текст**. Например можете да генерирате стихотворение, въпроси за викторина и т.н.
- **Търсене на информация**. Можете да използвате подканите, за да търсите информация, например: „Какво означава CORS в уеб разработката?“.
- **Генериране на код**. Можете да използвате подканите за генериране на код, например за създаване на регулярни изрази за проверка на имейл адреси, или дори за генериране на цяла програма, например уеб приложение.

## По-практичен пример: генератор на рецепти

Представете си, че имате съставки вкъщи и искате да сготвите нещо. За целта ви е необходима рецепта. Един от начините да намерите рецепти е да използвате търсачка, но можете да използвате и LLM.

Можете да напишете подкана като тази:

> „Покажи ми 5 рецепти за ястие със следните съставки: пилешко месо, картофи и моркови. Изброй всички съставки, използвани във всяка рецепта.“

При такава подкана може да получите отговор, подобен на:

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

Резултатът е чудесен — знам какво да сготвя. На този етап полезни подобрения биха били:

- Премахване на съставките, които не харесвам или към които съм алергичен.
- Създаване на списък за пазаруване, в случай че нямам всички съставки вкъщи.

За горните случаи нека добавим допълнителна подкана:

> „Моля, премахни рецептите с чесън, тъй като съм алергичен към него, и го замени с нещо друго. Освен това, моля, състави списък за пазаруване за рецептите, като имаш предвид, че вече имам пилешко месо, картофи и моркови вкъщи.“

Сега получавате нов резултат, а именно:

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

Това са петте ви рецепти без чесън, както и списък за пазаруване, в който са отчетени продуктите, които вече имате вкъщи.

## Упражнение — създайте генератор на рецепти

След като разгледахме един сценарий, нека напишем код, който да го изпълни. За целта следвайте следните стъпки:

1. Използвайте съществуващия файл _app.py_ като отправна точка
1. Намерете променливата `prompt` и променете кода ѝ на следния:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Ако сега стартирате кода, трябва да видите резултат, подобен на:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ЗАБЕЛЕЖКА: вашият LLM е недетерминистичен, затова е възможно да получавате различни резултати всеки път, когато стартирате програмата.

   Чудесно, нека видим как можем да подобрим нещата. За да ги подобрим, искаме кодът да е гъвкав, така че да можем да променяме съставките и броя на рецептите.

1. Нека променим кода по следния начин:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   При пробно стартиране кодът може да изглежда така:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Подобряване чрез добавяне на филтър и списък за пазаруване

Вече имаме работещо приложение, способно да генерира рецепти, и то е гъвкаво, тъй като разчита на въведеното от потребителя — както за броя на рецептите, така и за използваните съставки.

За да го подобрим още повече, искаме да добавим следното:

- **Филтриране на съставки**. Искаме да можем да филтрираме съставки, които не харесваме или към които сме алергични. За да направим тази промяна, можем да редактираме съществуващата подкана и да добавим условие за филтриране в края ѝ, например така:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  По-горе добавяме `{filter}` в края на подканата и също така улавяме стойността на филтъра, въведена от потребителя.

  Примерният вход при стартиране на програмата може да изглежда така:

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

  Както виждате, всички рецепти, съдържащи мляко, са филтрирани. Но ако имате непоносимост към лактоза, може да поискате да филтрирате и рецептите със сирене, затова трябва да сте точни.

- **Създаване на списък за пазаруване**. Искаме да създадем списък за пазаруване, като отчетем какво вече имаме вкъщи.

  За тази функционалност можем да опитаме да решим всичко с една подкана или да разделим задачата на две подканяния. Нека опитаме втория подход. Тук предлагаме да добавим допълнителна подкана, но за да работи това, трябва да добавим резултата от първата подкана като контекст към втората.

  Намерете частта от кода, която отпечатва резултата от първата подкана, и добавете следния код под нея:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Обърнете внимание на следното:

  1. Създаваме нова подкана, като добавяме към нея резултата от първата подкана:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Изпращаме нова заявка, като отчитаме и броя на токените, които сме поискали в първата подкана, затова този път задаваме `max_output_tokens` на 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     След като изпробваме този код, получаваме следния резултат:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Подобряване на настройките

Дотук имаме код, който работи, но има някои корекции, които трябва да направим, за да подобрим нещата още повече. Ето някои неща, които трябва да направим:

- **Отделете тайните от кода**, например API ключа. Тайните не принадлежат в кода и трябва да се съхраняват на сигурно място. За да отделим тайните от кода, можем да използваме променливи на средата и библиотеки като `python-dotenv`, за да ги заредим от файл. Ето как би изглеждало това в кода:

  1. Създайте файл `.env` със следното съдържание:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Забележка: за Azure OpenAI в Microsoft Foundry трябва вместо това да зададете следните променливи на средата:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     В кода бихте заредили променливите на средата така:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Няколко думи за дължината в токени**. Трябва да преценим колко токена са ни необходими, за да генерираме желания текст. Токените струват пари, затова, когато е възможно, трябва да се стремим да използваме възможно най-малко токени. Например, можем ли да формулираме подканата така, че да използваме по-малко токени?

  За да промените броя на използваните токени, можете да използвате параметъра `max_output_tokens`. Например, ако искате да използвате 100 токена, направете следното:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Експериментиране с температурата**. Досега не сме споменавали температурата, но тя е важен фактор за работата на програмата ни. Колкото по-висока е стойността на температурата, толкова по-случаен ще бъде резултатът. Обратно, колкото по-ниска е стойността на температурата, толкова по-предвидим ще бъде резултатът. Помислете дали искате разнообразие в резултатите си.

  За да промените температурата, можете да използвате параметъра `temperature`. Например, ако искате да използвате температура 0.5, направете следното:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Забележка: колкото по-близо е стойността до 1.0, толкова по-разнообразен е резултатът.

- **Моделите за разсъждение не използват `temperature`**. Това е важна промяна през 2026 г. Текущите модели в Microsoft Foundry, които не са обявени за остарели, са **модели за разсъждение** (семейството GPT-5, моделите от серията o) — и те **не поддържат `temperature` или `top_p`** (нито `max_tokens`; използвайте `max_output_tokens`). Ако изпратите `temperature` на `gpt-5-mini`, ще получите грешка „параметърът не се поддържа“. Затова, за да изпробвате примера с температурата по-горе, насочете заявката към модел, който все още поддържа контролите за семплиране — например отворен модел **Llama**, като `Llama-3.3-70B-Instruct` от [каталога с модели на Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), извикан чрез крайната точка Foundry Models / Azure AI Inference (по същия начин като примерите с `githubmodels-*`). При модели за разсъждение като GPT-5 насочвате резултата по различен начин:
  - **Проектиране на подканите** — ясните инструкции, примерите и структурираните резултати (вижте урока [04 - Проектиране на подканите](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) вършат работата, за която преди се използваха контролите за семплиране.
  - **Контроли за разсъждение** — параметри като степен на разсъждение/подробност представляват компромис между дълбочината на разсъждението, латентността и разходите.

Накратко: `temperature`/`top_p` все още са валидни за много модели (Llama, Mistral, Phi и семейството GPT-4.x — въпреки че GPT-4.x постепенно се извежда от употреба), но тенденцията е при моделите за разсъждение като GPT-5 да се използват проектиране на подканите и контроли за разсъждение.

## Задание

За това задание можете да изберете какво да създадете.

Ето няколко предложения:

- Подобрете приложението за генериране на рецепти. Експериментирайте със стойностите на температурата и с подканите, за да видите какво можете да постигнете.
- Създайте „помощник за учене“. Това приложение трябва да може да отговаря на въпроси по дадена тема, например Python. Можете да използвате подканите „Какво представлява дадена тема в Python?“ или да поискате да ви покаже код по дадена тема и т.н.
- Бот за история — вдъхнете живот на историята, като инструктирате бота да влезе в ролята на историческа личност и му задавате въпроси за живота и времето ѝ.

## Решение

### Помощник за учене

По-долу е дадена примерна подканва. Вижте как можете да я използвате и промените според предпочитанията си.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Бот за история

Ето няколко подканва, които бихте могли да използвате:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Проверка на знанията

Какво прави параметърът temperature?

1. Той контролира колко случаен е резултатът.
1. Той контролира колко дълъг е отговорът.
1. Той контролира колко токена се използват.

## 🚀 Предизвикателство

Докато работите по заданието, опитайте различни стойности на температурата — задайте я на 0, 0.5 и 1. Не забравяйте, че 0 означава най-малко разнообразие, а 1 — най-много. Коя стойност работи най-добре за приложението ви?

## Браво! Продължете обучението си

След като завършите този урок, разгледайте нашата [колекция за обучение по генеративен ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), за да продължите да задълбочавате знанията си за генеративния ИИ!

Преминете към урок 7, където ще разгледаме как да [създавате приложения за чат](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->