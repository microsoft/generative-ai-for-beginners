# Создание приложений для генерации текста

[![Создание приложений для генерации текста](../../../translated_images/ru/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Нажмите на изображение выше, чтобы посмотреть видео этого урока)_

В ходе обучения вы уже познакомились с основными понятиями, такими как промпты, и даже с целой дисциплиной под названием «промпт-инжиниринг». Многие инструменты, с которыми вы можете взаимодействовать, такие как ChatGPT, Office 365, Microsoft Power Platform и другие, позволяют использовать промпты для решения задач.

Чтобы добавить такую возможность в приложение, необходимо разобраться в таких понятиях, как промпты и дополнения, а также выбрать библиотеку для работы. Именно этому вы и научитесь в этой главе.

## Введение

В этой главе вы:

- Узнаете о библиотеке openai и её основных понятиях.
- Создадите приложение для генерации текста с помощью openai.
- Узнаете, как использовать промпты, температуру и токены при создании приложения для генерации текста.

## Цели обучения

К концу этого урока вы сможете:

- Объяснить, что такое приложение для генерации текста.
- Создать приложение для генерации текста с помощью openai.
- Настроить приложение на использование большего или меньшего числа токенов, а также изменить температуру для получения разнообразных результатов.

## Что такое приложение для генерации текста?

Обычно приложение имеет какой-либо интерфейс, например:

- Командный интерфейс. Консольные приложения — типичный пример: вы вводите команду, и приложение выполняет задачу. Например, `git` — приложение с командным интерфейсом.
- Пользовательский интерфейс (UI). Некоторые приложения имеют графический пользовательский интерфейс (GUI) в котором можно нажимать кнопки, вводить текст, выбирать параметры и выполнять другие действия.

### Ограничения консольных приложений и приложений с графическим интерфейсом

Рассмотрим для сравнения приложение с командным интерфейсом, в котором вы вводите команды:

- **Ограниченный набор команд**. Вы не можете ввести любую команду, а только те, которые поддерживает приложение.
- **Привязка к языку**. Некоторые приложения поддерживают множество языков, но по умолчанию приложение создаётся для определённого языка, даже если в него можно добавить поддержку других языков.

### Преимущества приложений для генерации текста

Чем же отличается приложение для генерации текста?

Приложение для генерации текста предоставляет больше гибкости: вы не ограничены набором команд или определённым языком ввода. Вместо этого для взаимодействия с приложением можно использовать естественный язык. Ещё одно преимущество заключается в том, что вы взаимодействуете с источником данных, обученным на огромном корпусе информации, тогда как традиционное приложение может быть ограничено содержимым базы данных.

### Что можно создать с помощью приложения для генерации текста?

Возможностей много. Например:

- **Чат-бот**. Хорошим вариантом может стать чат-бот, отвечающий на вопросы, например о вашей компании и её продуктах.
- **Помощник**. LLM отлично справляются с такими задачами, как краткое изложение текста, извлечение из него полезной информации, составление резюме и многое другое.
- **Помощник по программированию**. В зависимости от используемой языковой модели вы можете создать помощника, который будет помогать писать код. Например, для этого можно использовать GitHub Copilot или ChatGPT.

## Как начать?

Необходимо найти способ интеграции с LLM. Обычно для этого используют один из двух подходов:

- Использовать API. Вы создаёте веб-запросы с промптом и получаете в ответ сгенерированный текст.
- Использовать библиотеку. Библиотеки инкапсулируют вызовы API и упрощают их использование.

Перед развёртыванием в Microsoft Foundry выполните [настройку поставщика и жизненного цикла](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
. [Автономный пример генератора рецептов на Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
поддерживает использование разрешённого ключа ресурса или [бесключевой аутентификации Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Этот выбор способа аутентификации относится только к данному скрипту; в блокнотах и
примерах на TypeScript сохраняется описанная в документации настройка с использованием ключей.

## Библиотеки/SDK

Существует несколько известных библиотек для работы с LLM, например:

- **openai**, эта библиотека упрощает подключение к модели и отправку промптов.

Также существуют библиотеки, работающие на более высоком уровне, например:

- **Langchain**. Langchain широко известна и поддерживает Python.
- **Semantic Kernel**. Semantic Kernel — библиотека Microsoft, поддерживающая языки C#, Python и Java.

## Первое приложение с использованием openai

Посмотрим, как создать первое приложение, какие библиотеки для этого понадобятся, сколько усилий потребуется и так далее.

### Установка openai

Существует множество библиотек для взаимодействия с OpenAI или Azure OpenAI. Также можно использовать различные языки программирования, например C#, Python, JavaScript, Java и другие. Мы выбрали библиотеку `openai` для Python, поэтому для её установки воспользуемся `pip` .

```bash
pip install openai
```

### Создание ресурса

Необходимо выполнить следующие действия:

- Создайте учётную запись Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Получите доступ к Azure OpenAI. Перейдите на [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) и запросите доступ.

  > [!NOTE]
  > На момент написания для получения доступа к Azure OpenAI необходимо подать заявку.

- Установите Python <https://www.python.org/>
- Создайте ресурс Azure OpenAI Service. Инструкции см. в руководстве о том, как [создать ресурс](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Поиск ключа API и конечной точки

Теперь необходимо указать библиотеке `openai` , какой ключ API использовать. Чтобы найти ключ API, перейдите в раздел «Keys and Endpoint» вашего ресурса Azure OpenAI и скопируйте значение «Key 1».

![Панель ресурса Keys and Endpoint на портале Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Теперь, когда вы скопировали эту информацию, укажем библиотекам, как её использовать.

> [!NOTE]
> Ключ API стоит хранить отдельно от кода. Для этого можно использовать переменные окружения.
>
> - Установите переменную окружения `OPENAI_API_KEY` равной вашему ключу API.
>   `export OPENAI_API_KEY='sk-...'`

### Настройка конфигурации Azure

Если вы используете Azure OpenAI (теперь входит в состав Microsoft Foundry), настройте конфигурацию следующим образом. Мы используем стандартный клиент `OpenAI` , указывающий на конечную точку `/openai/v1/` Azure OpenAI, которая работает с Responses API и не требует `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Выше мы задаём следующие параметры:

- `api_key`— ваш ключ API, который можно найти на портале Azure или Microsoft Foundry.
- `base_url`— конечная точка вашего ресурса Foundry с добавленным `/openai/v1/` . Стабильная конечная точка v1 работает как с OpenAI, так и с Azure OpenAI без управления `api_version` .

> [!NOTE] > `os.environ` считывает переменные окружения. С её помощью можно считывать такие переменные, как `AZURE_OPENAI_API_KEY` и `AZURE_OPENAI_ENDPOINT`. Установите эти переменные окружения в терминале или с помощью библиотеки, например `dotenv`.

## Генерация текста

Для генерации текста используется Responses API через метод `responses.create` . Вот пример:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

В приведённом выше коде мы создаём ответ, передавая модель, которую хотим использовать, и промпт. Затем мы выводим сгенерированный текст с помощью `response.output_text`.

### Многоходовые диалоги

Responses API подходит как для генерации текста за один запрос, так и для многоходовых диалогов с чат-ботами: чтобы построить диалог, передайте список сообщений в `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Подробнее об этой возможности — в одной из следующих глав.

## Упражнение: первое приложение для генерации текста

Теперь, когда мы узнали, как установить и настроить openai, пора создать ваше первое приложение для генерации текста. Выполните следующие шаги:

1. Создайте виртуальное окружение и установите openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Если вы используете Windows, введите `venv\Scripts\activate` вместо `source venv/bin/activate`.

   > [!NOTE]
   > Чтобы найти ключ Azure OpenAI, перейдите на [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) и найдите `Open AI` , выберите `Open AI resource` , затем выберите `Keys and Endpoint` и скопируйте значение `Key 1` .

1. Создайте файл _app.py_ со следующим кодом:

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
   > Если вы используете обычный OpenAI (не Azure), используйте `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (без `base_url`) и передайте имя модели, например `gpt-6-luna` , вместо имени развёртывания. Ознакомьтесь с [обзором жизненного цикла для конкретного поставщика](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); у Azure и прямого доступа к OpenAI разные графики.

   Вы должны увидеть примерно такой результат:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Разные типы промптов для разных задач

Теперь вы знаете, как генерировать текст с помощью промпта. У вас даже есть работающее приложение, которое можно изменять для генерации разных типов текста.

Промпты можно использовать для самых разных задач. Например:

- **Генерация определённого типа текста**. Например, можно сгенерировать стихотворение, вопросы для викторины и т. д.
- **Поиск информации**. Для поиска информации можно использовать промпты, например: «Что означает CORS в веб-разработке?»
- **Генерация кода**. С помощью промптов можно генерировать код, например создать регулярное выражение для проверки адресов электронной почты или даже целую программу, такую как веб-приложение.

## Более практический пример: генератор рецептов

Представьте, что у вас дома есть продукты и вы хотите что-нибудь приготовить. Для этого вам нужен рецепт. Найти рецепты можно с помощью поисковой системы или LLM.

Можно написать такой промпт:

> «Покажи мне 5 рецептов блюд со следующими ингредиентами: курица, картофель и морковь. Для каждого рецепта перечисли все используемые ингредиенты».

На приведённый выше промпт вы можете получить примерно такой ответ:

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

Отличный результат, теперь я знаю, что приготовить. На этом этапе можно было бы внести следующие улучшения:

- Исключить ингредиенты, которые мне не нравятся или на которые у меня аллергия.
- Составить список покупок на случай, если у меня дома есть не все ингредиенты.

Для этого добавим ещё один промпт:

> «Пожалуйста, убери рецепты с чесноком, так как у меня на него аллергия, и замени его чем-нибудь другим. Также составь список покупок для этих рецептов, учитывая, что у меня дома уже есть курица, картофель и морковь».

Теперь вы получили новый результат:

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

Перед вами пять рецептов без чеснока и список покупок, составленный с учётом продуктов, которые уже есть у вас дома.

## Упражнение: создание генератора рецептов

Теперь, когда мы рассмотрели сценарий, напишем соответствующий ему код. Для этого выполните следующие действия:

1. Используйте существующий файл _app.py_ в качестве отправной точки
1. Найдите переменную `prompt` и измените её код следующим образом:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Если теперь запустить код, вы увидите примерно такой результат:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ПРИМЕЧАНИЕ. Ваша LLM недетерминирована, поэтому при каждом запуске программы результаты могут отличаться.

   Отлично, посмотрим, как можно улучшить приложение. Нам нужно сделать код гибким, чтобы можно было изменять ингредиенты и количество рецептов.

1. Изменим код следующим образом:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Результат пробного запуска кода может выглядеть так:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Добавление фильтра и списка покупок

Теперь у нас есть работающее приложение, которое генерирует рецепты и отличается гибкостью: оно использует введённые пользователем данные о количестве рецептов и ингредиентах.

Чтобы улучшить его ещё больше, добавим следующие возможности:

- **Фильтрация ингредиентов**. Нам нужна возможность исключать ингредиенты, которые нам не нравятся или на которые у нас аллергия. Для этого можно изменить существующий промпт, добавив в его конец условие фильтрации:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Выше мы добавляем `{filter}` в конец промпта, а также получаем значение фильтра от пользователя.

  Пример ввода при запуске программы теперь может выглядеть так:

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

  Как видите, все рецепты с молоком были исключены. Но при непереносимости лактозы вы, возможно, захотите исключить и рецепты с сыром, поэтому условие нужно формулировать чётко.

- **Создание списка покупок**. Мы хотим составить список покупок с учётом того, что уже есть дома.

  Для этого можно попробовать решить задачу одним промптом или разделить её на два промпта. Попробуем второй подход. Мы предлагаем добавить ещё один промпт, но для его работы нужно передать результат первого промпта в качестве контекста для второго.

  Найдите в коде часть, которая выводит результат первого промпта, и добавьте под ней следующий код:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Обратите внимание на следующее:

  1. Мы создаём новый промпт, добавляя к нему результат выполнения первого промпта:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Мы отправляем новый запрос, учитывая также количество токенов, запрошенных в первом промпте, поэтому на этот раз указываем, что `max_output_tokens` равен 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Запустив этот код, мы получим следующий результат:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Улучшение конфигурации

У нас уже есть работающий код, но его можно доработать. Вот что стоит сделать:

- **Отделить секреты от кода**, например ключ API. Секретам не место в коде, их следует хранить в безопасном месте. Чтобы отделить секреты от кода, можно использовать переменные окружения и библиотеки, такие как `python-dotenv` для их загрузки из файла. Вот как это будет выглядеть в коде:

  1. Создайте файл `.env` со следующим содержимым:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Обратите внимание: для Azure OpenAI в Microsoft Foundry вместо этого нужно задать следующие переменные окружения:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     В коде переменные окружения загружаются следующим образом:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Несколько слов о количестве токенов**. Следует учитывать, сколько токенов нужно для генерации требуемого текста. Токены стоят денег, поэтому по возможности нужно использовать их экономно. Например, можно ли сформулировать промпт так, чтобы потребовалось меньше токенов?

  Чтобы изменить количество используемых токенов, можно воспользоваться параметром `max_output_tokens` . Например, чтобы использовать 100 токенов, укажите:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Эксперименты с температурой**. Мы ещё не упоминали температуру, но она играет важную роль в работе программы. Чем выше значение температуры, тем более случайным будет результат. И наоборот, чем ниже температура, тем более предсказуемым будет результат. Подумайте, нужна ли вам вариативность в результатах.

  Чтобы изменить температуру, можно воспользоваться параметром `temperature` . Например, чтобы установить температуру 0.5, укажите:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Обратите внимание: чем ближе значение к 1.0, тем разнообразнее результат.

- **Сэмплирование зависит от модели и настройки рассуждений**. В этих примерах используется `gpt-6-luna` с отключёнными рассуждениями. В `githubmodels-*` блокнотах о температуре и примере на JavaScript используется Chat Completions, поэтому в них задаются `reasoning_effort="none"` и `max_completion_tokens` вместо этого. Сохраняйте эту настройку при сравнении температур. Более старые примеры `gpt-5-mini` не поддерживали эти параметры сэмплирования, а прежняя размещённая модель Llama будет выведена из эксплуатации до даты окончания нашего обзора. Для модели с включёнными рассуждениями используйте:
  - **Промпт-инжиниринг** — чёткие инструкции, примеры и структурированный вывод (см. урок [04 — Промпт-инжиниринг](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) выполняют задачи, которые раньше решались настройками сэмплирования.
  - **Параметры рассуждений** — такие параметры, как reasoning effort/verbosity позволяют найти баланс между глубиной рассуждений, задержкой и стоимостью.

  Перед сменой модели ознакомьтесь с [рекомендациями по параметрам GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) и [информацией о поддержке рассуждений в Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) . Модель, способная рассуждать, не обязательно поддерживает параметры сэмплирования. Небольшой лимит токенов также включает токены рассуждений, поэтому в этих коротких упражнениях рассуждения отключены, чтобы оставить место для видимого вывода.

## Задание

В этом задании вы можете сами выбрать, что создать.

Вот несколько предложений:

- Доработайте приложение для генерации рецептов. Поэкспериментируйте со значениями температуры и промптами и посмотрите, что получится.
- Создайте «помощника в учёбе». Это приложение должно уметь отвечать на вопросы по определённой теме, например Python. Можно использовать промпты вроде «Что представляет собой определённая тема в Python?» или попросить показать код по определённой теме.
- Создайте исторического бота, который оживит историю: попросите его сыграть роль исторического персонажа и задавайте ему вопросы о его жизни и эпохе.

## Решение

### Помощник в учёбе

Ниже приведён начальный промпт. Попробуйте его использовать и изменить по своему вкусу.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Исторический бот

Вот несколько промптов, которые можно использовать:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Проверка знаний

За что отвечает температура?

1. Она определяет степень случайности результата.
1. Она определяет размер ответа.
1. Она определяет количество используемых токенов.

## 🚀 Испытание

При выполнении задания попробуйте изменить температуру, установив её на 0, 0.5 и 1. Помните, что при 0 результат наименее разнообразен, а при 1 — наиболее. Какое значение лучше всего подходит для вашего приложения?

## Отличная работа! Продолжайте обучение

После завершения этого урока ознакомьтесь с нашей [подборкой учебных материалов по генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) чтобы продолжить углублять свои знания о генеративном ИИ!

Переходите к уроку 7, где мы рассмотрим, как [создавать чат-приложения](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->