# Создание приложений для генерации текста

[![Создание приложений для генерации текста](../../../translated_images/ru/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Нажмите на изображение выше, чтобы посмотреть видео этого урока)_

В этой учебной программе вы уже познакомились с такими основными понятиями, как промпты, и даже с целой дисциплиной под названием «промпт-инжиниринг». Многие инструменты, с которыми вы можете взаимодействовать, например ChatGPT, Office 365, Microsoft Power Platform и другие, позволяют использовать промпты для выполнения различных задач.

Чтобы добавить подобный опыт взаимодействия в приложение, нужно разобраться в таких понятиях, как промпты и генерация ответов, а также выбрать библиотеку для работы. Именно этому вы научитесь в этой главе.

## Введение

В этой главе вы:

- Узнаете о библиотеке openai и её основных понятиях.
- Создадите приложение для генерации текста с помощью openai.
- Разберётесь, как использовать такие понятия, как промпт, температура и токены, для создания приложения для генерации текста.

## Цели обучения

В конце этого урока вы сможете:

- Объяснить, что такое приложение для генерации текста.
- Создать приложение для генерации текста с помощью openai.
- Настроить приложение на использование большего или меньшего количества токенов, а также менять температуру для получения разнообразных результатов.

## Что такое приложение для генерации текста?

Обычно у приложения есть интерфейс, например:

- Командный интерфейс. Консольные приложения — типичный пример приложений, в которых вы вводите команду, а приложение выполняет задачу. Например, `git` — это приложение с командным интерфейсом.
- Пользовательский интерфейс (UI). Некоторые приложения имеют графический пользовательский интерфейс (GUI), в котором можно нажимать кнопки, вводить текст, выбирать параметры и выполнять другие действия.

### Возможности консольных приложений и приложений с пользовательским интерфейсом ограничены

Сравните это с приложением с командным интерфейсом, в котором вы вводите команду:

- **Возможности ограничены**. Вы не можете ввести любую команду, а только те, которые поддерживает приложение.
- **Зависимость от языка**. Некоторые приложения поддерживают много языков, но по умолчанию приложение создаётся для конкретного языка, даже если можно добавить поддержку других языков.

### Преимущества приложений для генерации текста

Чем же приложение для генерации текста отличается от других?

В приложении для генерации текста у вас больше гибкости: вы не ограничены набором команд или определённым языком ввода. Вместо этого вы можете взаимодействовать с приложением на естественном языке. Ещё одно преимущество — вы уже взаимодействуете с источником данных, обученным на обширном массиве информации, тогда как традиционное приложение может быть ограничено данными из базы.

### Что можно создать с помощью приложения для генерации текста?

Можно создать множество разных приложений. Например:

- **Чат-бот**. Чат-бот, который отвечает на вопросы о таких темах, как ваша компания и её продукты, может стать хорошим вариантом.
- **Помощник**. Большие языковые модели отлично справляются с такими задачами, как обобщение текста, извлечение из него полезной информации, создание текстов, например резюме, и многим другим.
- **Помощник по программированию**. В зависимости от используемой языковой модели вы можете создать помощника, который поможет писать код. Например, для этого можно использовать такой продукт, как GitHub Copilot, или ChatGPT.

## С чего начать?

Для начала нужно найти способ интеграции с большой языковой моделью. Обычно для этого используют один из двух подходов:

- Использовать API. В этом случае вы формируете веб-запросы со своим промптом и получаете сгенерированный текст.
- Использовать библиотеку. Библиотеки упрощают работу с вызовами API и делают их удобнее.

## Библиотеки и SDK

Существует несколько известных библиотек для работы с большими языковыми моделями, например:

- **openai** — эта библиотека упрощает подключение к модели и отправку промптов.

Есть и библиотеки более высокого уровня, например:

- **Langchain**. Langchain хорошо известна и поддерживает Python.
- **Semantic Kernel**. Semantic Kernel — это библиотека Microsoft, поддерживающая языки C#, Python и Java.

## Первое приложение с openai

Давайте посмотрим, как создать первое приложение, какие библиотеки нам понадобятся и сколько для этого потребуется усилий.

### Установка openai

Существует множество библиотек для взаимодействия с OpenAI или Azure OpenAI. Также можно использовать разные языки программирования, например C#, Python, JavaScript, Java и другие. Мы решили использовать библиотеку Python `openai`, поэтому для её установки воспользуемся `pip`.

```bash
pip install openai
```

### Создание ресурса

Выполните следующие действия:

- Создайте учётную запись Azure: [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Получите доступ к Azure OpenAI. Перейдите на [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) и запросите доступ.

  > [!NOTE]
  > На момент написания этого материала для доступа к Azure OpenAI необходимо подать заявку.

- Установите Python <https://www.python.org/>
- Создайте ресурс Azure OpenAI Service. Инструкции по [созданию ресурса](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst) см. в этом руководстве.

### Поиск ключа API и конечной точки

Теперь нужно указать библиотеке `openai`, какой ключ API использовать. Чтобы найти ключ API, перейдите в раздел «Keys and Endpoint» своего ресурса Azure OpenAI и скопируйте значение «Key 1».

![Панель ресурса «Keys and Endpoint» на портале Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Скопировав эти данные, сообщим библиотекам, что их нужно использовать.

> [!NOTE]
> Рекомендуется хранить ключ API отдельно от кода. Это можно сделать с помощью переменных среды.
>
> - Задайте переменной среды `OPENAI_API_KEY` значение своего ключа API.
>   `export OPENAI_API_KEY='sk-...'`

### Настройка Azure

Если вы используете Azure OpenAI (теперь это часть Microsoft Foundry), настройте конфигурацию следующим образом. Мы используем стандартный клиент `OpenAI`, указав ему конечную точку Azure OpenAI `/openai/v1/`. Он работает с Responses API и не требует `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Здесь мы задаём следующее:

- `api_key` — это ключ API, который можно найти на портале Azure или Microsoft Foundry.
- `base_url` — это конечная точка ресурса Foundry с добавленным `/openai/v1/`. Стабильная конечная точка v1 работает как с OpenAI, так и с Azure OpenAI и не требует управления `api_version`.

> [!NOTE] > `os.environ` считывает переменные среды. С его помощью можно считывать такие переменные среды, как `AZURE_OPENAI_API_KEY` и `AZURE_OPENAI_ENDPOINT`. Задайте эти переменные среды в терминале или с помощью библиотеки, например `dotenv`.

## Генерация текста

Чтобы сгенерировать текст, используйте метод `responses.create` API Responses. Вот пример:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

В приведённом выше коде мы создаём ответ и передаём модель, которую хотим использовать, и промпт. Затем выводим сгенерированный текст с помощью `response.output_text`.

### Диалоги с несколькими обменами репликами

API Responses подходит как для генерации текста с одним обменом репликами, так и для чат-ботов с несколькими обменами репликами: чтобы построить диалог, передайте список сообщений в `input`:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Подробнее об этой функциональности — в одной из следующих глав.

## Упражнение — ваше первое приложение для генерации текста

Теперь, когда мы узнали, как настроить openai, пора создать первое приложение для генерации текста. Выполните следующие действия:

1. Создайте виртуальное окружение и установите openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Если вы используете Windows, введите `venv\Scripts\activate` вместо `source venv/bin/activate`.

   > [!NOTE]
   > Найдите ключ Azure OpenAI: перейдите на [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), найдите `Open AI` и выберите `Open AI resource`, затем выберите `Keys and Endpoint` и скопируйте значение `Key 1`.

1. Создайте файл _app.py_ и добавьте в него следующий код:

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
   > Если вы используете обычный OpenAI (не Azure), укажите `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (без `base_url`) и передайте имя модели, например `gpt-5-mini`, вместо имени развёртывания.

   Вы должны увидеть примерно такой результат:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Разные типы промптов для разных задач

Теперь вы знаете, как генерировать текст с помощью промпта. У вас даже есть работающая программа, которую можно изменить, чтобы генерировать разные типы текста.

Промпты можно использовать для самых разных задач. Например:

- **Создание определённого типа текста**. Например, можно сгенерировать стихотворение, вопросы для викторины и так далее.
- **Поиск информации**. С помощью промптов можно искать информацию, например задать такой вопрос: «Что означает CORS в веб-разработке?»
- **Генерация кода**. С помощью промптов можно генерировать код, например создать регулярное выражение для проверки адресов электронной почты. Или почему бы не сгенерировать целую программу, например веб-приложение?

## Более практический пример: генератор рецептов

Представьте, что у вас дома есть ингредиенты, и вы хотите что-нибудь приготовить. Для этого нужен рецепт. Его можно найти в поисковой системе или попросить большую языковую модель.

Например, можно написать такой промпт:

> «Покажи мне 5 рецептов блюд со следующими ингредиентами: курица, картофель и морковь. Для каждого рецепта перечисли все используемые ингредиенты»

На такой промпт вы можете получить ответ, похожий на этот:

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

Отличный результат — теперь я знаю, что приготовить. На этом этапе полезно было бы:

- Исключить ингредиенты, которые мне не нравятся или на которые у меня аллергия.
- Составить список покупок на случай, если у меня дома нет всех ингредиентов.

Для этого добавим ещё один промпт:

> «Пожалуйста, исключи рецепты с чесноком, так как у меня на него аллергия, и замени его чем-нибудь другим. Также составь список покупок для этих рецептов, учитывая, что курица, картофель и морковь у меня уже есть дома».

Теперь вы получите новый результат, а именно:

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

Вот ваши пять рецептов: в них нет чеснока, а также есть список покупок с учётом того, что уже есть у вас дома.

## Упражнение — создайте генератор рецептов

Теперь, когда мы рассмотрели пример, напишем код для реализации описанного сценария. Для этого выполните следующие действия:

1. Используйте существующий файл _app.py_ в качестве отправной точки.
1. Найдите переменную `prompt` и замените её код следующим:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Если теперь запустить код, результат будет примерно таким:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ПРИМЕЧАНИЕ. Ваша большая языковая модель работает недетерминированно, поэтому при каждом запуске программы результаты могут отличаться.

   Отлично, давайте посмотрим, как можно улучшить приложение. Для этого нужно сделать код гибким, чтобы можно было менять ингредиенты и количество рецептов.

1. Изменим код следующим образом:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Пробный запуск этого кода может выглядеть так:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Улучшение: добавление фильтра и списка покупок

Теперь у нас есть работающее приложение, которое может создавать рецепты и при этом остаётся гибким, поскольку использует данные, введённые пользователем: как количество рецептов, так и ингредиенты.

Чтобы улучшить приложение, добавим следующие возможности:

- **Фильтрация ингредиентов**. Мы хотим иметь возможность исключать ингредиенты, которые нам не нравятся или на которые у нас аллергия. Для этого можно изменить существующий промпт и добавить в конце условие фильтрации, например:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Выше мы добавляем `{filter}` в конец промпта и также получаем значение фильтра от пользователя.

  Теперь пример ввода при запуске программы может выглядеть так:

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

  Как видите, все рецепты с молоком были отфильтрованы. Но если у вас непереносимость лактозы, возможно, стоит исключить и рецепты с сыром — об этом нужно указать явно.

- **Составление списка покупок**. Мы хотим составить список покупок с учётом того, что уже есть у нас дома.

  Эту задачу можно попробовать решить одним промптом или разделить её на два промпта. Попробуем второй вариант. Мы предлагаем добавить ещё один промпт, но для этого нужно передать результат первого промпта во второй в качестве контекста.

  Найдите в коде часть, которая выводит результат первого промпта, и добавьте ниже следующий код:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Обратите внимание на следующее:

  1. Мы создаём новый промпт, добавляя к нему результат первого промпта:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Мы отправляем новый запрос, учитывая также количество токенов, запрошенное в первом промпте, поэтому на этот раз задаём `max_output_tokens` равным 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     После пробного запуска этого кода мы получим следующий результат:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Улучшение настройки

Пока у нас есть работающий код, но есть несколько вещей, которые стоит изменить, чтобы улучшить его. Вот что можно сделать:

- **Отделяйте секреты от кода**, например ключ API. Секретам не место в коде, их следует хранить в безопасном месте. Чтобы отделить секреты от кода, можно использовать переменные окружения и библиотеки, например `python-dotenv`, чтобы загружать их из файла. Вот как это будет выглядеть в коде:

  1. Создайте файл `.env` со следующим содержимым:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Примечание. Для Azure OpenAI в Microsoft Foundry вместо этого нужно задать следующие переменные окружения:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     В коде переменные окружения можно загрузить так:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Несколько слов о длине токенов**. Следует учитывать, сколько токенов потребуется для генерации нужного нам текста. Токены стоят денег, поэтому по возможности стоит стараться экономно расходовать их. Например, можно ли сформулировать запрос так, чтобы использовать меньше токенов?

  Чтобы изменить число используемых токенов, можно воспользоваться параметром `max_output_tokens`. Например, чтобы использовать 100 токенов, сделайте следующее:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Эксперименты с температурой**. До сих пор мы не упоминали температуру, но это важный параметр, влияющий на работу программы. Чем выше значение температуры, тем случайнее будет результат. И наоборот: чем ниже значение температуры, тем предсказуемее будет результат. Подумайте, нужна ли вам вариативность результата.

  Чтобы изменить температуру, можно воспользоваться параметром `temperature`. Например, чтобы задать температуру 0.5, сделайте следующее:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Примечание. Чем ближе значение к 1.0, тем более разнообразным будет результат.

- **В моделях рассуждения не используется `temperature`**. Это важное изменение, произошедшее в 2026 году. Текущие модели Microsoft Foundry, которые не объявлены устаревшими, — это **модели рассуждения** (семейство GPT-5, серия o), и они **не поддерживают `temperature` или `top_p`** (как и `max_tokens`; используйте `max_output_tokens`). Если отправить `temperature` в `gpt-5-mini`, вы получите ошибку «параметр не поддерживается». Поэтому, чтобы попробовать пример с температурой выше, укажите модель, которая по-прежнему поддерживает управление сэмплированием, например открытую модель **Llama**, такую как `Llama-3.3-70B-Instruct` из [каталога моделей Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), вызываемую через конечную точку Foundry Models / Azure AI Inference (так же, как в примерах `githubmodels-*`). Для управления выводом моделей рассуждения, таких как GPT-5, используются другие способы:
  - **Промпт-инжиниринг** — четкие инструкции, примеры и структурированный вывод (см. урок [04 - Промпт-инжиниринг](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) выполняют ту же функцию, что раньше выполняли параметры сэмплирования.
  - **Настройки рассуждения** — такие параметры, как глубина рассуждения и многословность, позволяют сбалансировать глубину рассуждения, задержку и стоимость.

  Короче говоря: `temperature`/`top_p` по-прежнему подходят для многих моделей (Llama, Mistral, Phi и семейства GPT-4.x, хотя GPT-4.x выводится из эксплуатации), но направление развития моделей рассуждения, таких как GPT-5, — это промпт-инжиниринг и настройки рассуждения.

## Задание

Для этого задания вы можете выбрать, что создать.

Вот несколько идей:

- Улучшите приложение для создания рецептов. Поэкспериментируйте со значениями температуры и запросами, чтобы посмотреть, что у вас получится.
- Создайте «помощника по учебе». Это приложение должно уметь отвечать на вопросы по какой-либо теме, например Python. Можно использовать запросы вроде «Что такое [определенная тема] в Python?» или попросить показать код по какой-либо теме.
- Создайте исторического бота, который оживит историю: попросите бота сыграть роль определенного исторического персонажа и задавайте ему вопросы о его жизни и эпохе.

## Решение

### Помощник по учебе

Ниже приведен начальный вариант запроса. Посмотрите, как его можно использовать и изменить по своему вкусу.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Исторический бот

Вот несколько запросов, которые можно использовать:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Проверка знаний

На что влияет параметр температуры?

1. Он определяет степень случайности результата.
1. Он определяет размер ответа.
1. Он определяет количество используемых токенов.

## 🚀 Задание со звездочкой

Выполняя задание, попробуйте менять температуру: установите значения 0, 0.5 и 1. Помните, что 0 — самое низкое значение вариативности, а 1 — самое высокое. Какое значение лучше всего подходит для вашего приложения?

## Отличная работа! Продолжайте учиться

После завершения этого урока загляните в нашу [подборку материалов по генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), чтобы продолжить углублять свои знания о генеративном ИИ!

Перейдите к уроку 7, где мы рассмотрим, как [создавать приложения для общения](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->