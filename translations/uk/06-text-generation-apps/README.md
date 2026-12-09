# Створення застосунків для генерації тексту

[![Створення застосунків для генерації тексту](../../../translated_images/uk/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Клацніть зображення вище, щоб переглянути відео цього уроку)_

У цьому курсі ви вже ознайомилися з такими основними поняттями, як промпти, і навіть із цілою дисципліною, що називається «інженерія промптів». Багато інструментів, з якими ви можете взаємодіяти, як-от ChatGPT, Office 365, Microsoft Power Platform та інші, підтримують використання промптів для виконання певних завдань.

Щоб додати такий досвід у застосунок, потрібно розуміти такі поняття, як промпти й завершення, а також вибрати бібліотеку для роботи. Саме про це ви дізнаєтеся в цьому розділі.

## Вступ

У цьому розділі ви:

- Дізнаєтеся про бібліотеку openai та її основні поняття.
- Створите застосунок для генерації тексту за допомогою openai.
- Зрозумієте, як використовувати такі поняття, як промпт, температура й токени, для створення застосунку для генерації тексту.

## Цілі навчання

Після завершення цього уроку ви зможете:

- Пояснити, що таке застосунок для генерації тексту.
- Створити застосунок для генерації тексту за допомогою openai.
- Налаштувати застосунок на використання більшої чи меншої кількості токенів, а також змінювати температуру, щоб отримувати різні результати.

## Що таке застосунок для генерації тексту?

Зазвичай застосунок, який ви створюєте, має певний інтерфейс, наприклад:

- На основі команд. Консольні застосунки — типові застосунки, у яких ви вводите команду, і вона виконує завдання. Наприклад, `git` — це застосунок на основі команд.
- Інтерфейс користувача (UI). Деякі застосунки мають графічні інтерфейси користувача (GUI), у яких можна натискати кнопки, вводити текст, вибирати параметри тощо.

### Можливості консольних застосунків і застосунків з інтерфейсом користувача обмежені

Порівняйте це із застосунком на основі команд, у якому ви вводите команду:

- **Можливості обмежені**. Не можна просто ввести будь-яку команду — лише ті, які підтримує застосунок.
- **Залежність від мови**. Деякі застосунки підтримують багато мов, але за замовчуванням застосунок створений для певної мови, навіть якщо можна додати підтримку інших мов.

### Переваги застосунків для генерації тексту

Чим же відрізняється застосунок для генерації тексту?

У застосунку для генерації тексту ви маєте більше свободи дій і не обмежені набором команд або певною мовою введення. Натомість ви можете взаємодіяти із застосунком природною мовою. Ще одна перевага полягає в тому, що ви вже взаємодієте з джерелом даних, навченим на величезному корпусі інформації, тоді як традиційний застосунок може бути обмежений даними, що містяться в базі даних.

### Що можна створити за допомогою застосунку для генерації тексту?

Можна створити багато різних речей. Наприклад:

- **Чат-бот**. Чат-бот, який відповідає на запитання про певні теми, як-от вашу компанію та її продукти, може стати в пригоді.
- **Помічник**. Великі мовні моделі добре справляються з такими завданнями, як підсумовування тексту, отримання висновків із тексту, створення таких текстів, як резюме, та іншими.
- **Помічник із написання коду**. Залежно від використовуваної мовної моделі можна створити помічника з написання коду, який допоможе вам писати код. Наприклад, для цього можна використовувати такий продукт, як GitHub Copilot, а також ChatGPT.

## З чого почати?

Вам потрібно знайти спосіб інтеграції з великою мовною моделлю (LLM), що зазвичай передбачає два підходи:

- Використати API. Тут ви створюєте вебзапити з промптом і отримуєте згенерований текст у відповідь.
- Використати бібліотеку. Бібліотеки дають змогу інкапсулювати виклики API та спрощують їх використання.

## Бібліотеки/SDK

Є кілька відомих бібліотек для роботи з великими мовними моделями, наприклад:

- **openai** — ця бібліотека спрощує підключення до моделі та передавання їй промптів.

Також є бібліотеки вищого рівня, наприклад:

- **Langchain**. Langchain — відома бібліотека з підтримкою Python.
- **Semantic Kernel**. Semantic Kernel — бібліотека від Microsoft із підтримкою мов C#, Python і Java.

## Перший застосунок із використанням openai

Подивімося, як створити наш перший застосунок, які бібліотеки нам потрібні, скільки це коштує тощо.

### Установлення openai

Існує багато бібліотек для взаємодії з OpenAI або Azure OpenAI. Також можна використовувати численні мови програмування, як-от C#, Python, JavaScript, Java та інші. Ми вирішили використовувати бібліотеку Python `openai`, тож для її встановлення скористаємося `pip`.

```bash
pip install openai
```

### Створення ресурсу

Виконайте наведені нижче дії:

- Створіть обліковий запис Azure: [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Отримайте доступ до Azure OpenAI. Перейдіть на [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) і надішліть запит на доступ.

  > [!NOTE]
  > На момент написання цього матеріалу потрібно подати заявку на доступ до Azure OpenAI.

- Установіть Python <https://www.python.org/>
- Створіть ресурс Azure OpenAI Service. Дізнайтеся, як [створити ресурс](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst), у цьому посібнику.

### Пошук ключа API й кінцевої точки

На цьому етапі потрібно вказати бібліотеці `openai`, який ключ API використовувати. Щоб знайти ключ API, перейдіть до розділу «Keys and Endpoint» свого ресурсу Azure OpenAI та скопіюйте значення «Key 1».

![Панель ресурсу Keys and Endpoint на порталі Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Тепер, коли ви скопіювали цю інформацію, вкажімо бібліотекам використовувати її.

> [!NOTE]
> Краще зберігати ключ API окремо від коду. Для цього можна використовувати змінні середовища.
>
> - Задайте для змінної середовища `OPENAI_API_KEY` значення свого ключа API.
>   `export OPENAI_API_KEY='sk-...'`

### Налаштування конфігурації Azure

Якщо ви використовуєте Azure OpenAI (тепер частину Microsoft Foundry), ось як налаштувати конфігурацію. Ми використовуємо стандартний клієнт `OpenAI`, спрямований на кінцеву точку Azure OpenAI `/openai/v1/`, який працює з Responses API і не потребує `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Вище ми задаємо таке:

- `api_key` — це ваш ключ API, який можна знайти на порталі Azure або порталі Microsoft Foundry.
- `base_url` — це кінцева точка вашого ресурсу Foundry із доданим `/openai/v1/`. Стабільна кінцева точка v1 працює з OpenAI та Azure OpenAI і не потребує керування `api_version`.

> [!NOTE] > `os.environ` зчитує змінні середовища. Його можна використовувати для зчитування таких змінних середовища, як `AZURE_OPENAI_API_KEY` і `AZURE_OPENAI_ENDPOINT`. Задайте ці змінні середовища в терміналі або за допомогою бібліотеки, як-от `dotenv`.

## Генерація тексту

Щоб згенерувати текст, скористайтеся Responses API через метод `responses.create`. Ось приклад:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

У наведеному вище коді ми створюємо відповідь і передаємо модель, яку хочемо використовувати, та промпт. Потім виводимо згенерований текст за допомогою `response.output_text`.

### Багатокрокові розмови

Responses API добре підходить як для одноразової генерації тексту, так і для багатокрокових чат-ботів — ви передаєте список повідомлень у `input`, щоб сформувати розмову:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Докладніше про цю функціональність — в одному з наступних розділів.

## Вправа — ваш перший застосунок для генерації тексту

Тепер, коли ми навчилися налаштовувати openai, час створити ваш перший застосунок для генерації тексту. Щоб створити застосунок, виконайте наведені нижче дії:

1. Створіть віртуальне середовище та встановіть openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Якщо ви використовуєте Windows, введіть `venv\Scripts\activate` замість `source venv/bin/activate`.

   > [!NOTE]
   > Щоб знайти ключ Azure OpenAI, перейдіть на [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), знайдіть `Open AI`, виберіть `Open AI resource`, потім виберіть `Keys and Endpoint` і скопіюйте значення `Key 1`.

1. Створіть файл _app.py_ і додайте в нього наведений нижче код:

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
   > Якщо ви використовуєте звичайний OpenAI (не Azure), використовуйте `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (без `base_url`) і передайте назву моделі, наприклад `gpt-5-mini`, замість назви розгортання.

   Ви маєте побачити приблизно такий результат:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Різні типи промптів для різних завдань

Тепер ви побачили, як генерувати текст за допомогою промпту. У вас навіть є готова програма, яку можна змінювати, щоб генерувати різні типи тексту.

Промпти можна використовувати для найрізноманітніших завдань. Наприклад:

- **Генерація певного типу тексту**. Наприклад, можна згенерувати вірш, запитання для вікторини тощо.
- **Пошук інформації**. За допомогою промптів можна шукати інформацію, як у наведеному нижче прикладі: «Що означає CORS у веброзробці?».
- **Генерація коду**. За допомогою промптів можна генерувати код, наприклад, створити регулярний вираз для перевірки адрес електронної пошти. Або чому б не згенерувати цілу програму, як-от вебзастосунок?

## Практичніший сценарій використання: генератор рецептів

Уявіть, що у вас удома є інгредієнти й ви хочете щось приготувати. Для цього потрібен рецепт. Рецепти можна шукати в пошуковій системі або скористатися для цього великою мовною моделлю.

Наприклад, можна написати такий промпт:

> «Покажи 5 рецептів страви з такими інгредієнтами: курка, картопля та морква. Для кожного рецепта переліч усі використані інгредієнти»

На наведений вище промпт можна отримати відповідь, подібну до цієї:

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

Це чудовий результат — тепер я знаю, що приготувати. На цьому етапі можна було б додати такі корисні вдосконалення:

- Відфільтрувати інгредієнти, які мені не подобаються або на які в мене алергія.
- Скласти список покупок на випадок, якщо вдома немає всіх потрібних інгредієнтів.

Для наведених вище випадків додаймо ще один промпт:

> «Будь ласка, вилучи рецепти з часником, оскільки в мене на нього алергія, і заміни його чимось іншим. Також склади список покупок для цих рецептів, з огляду на те, що курка, картопля та морква в мене вже є вдома».

Тепер у вас є новий результат, а саме:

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

Ось ваші п’ять рецептів — у них немає часнику, а також є список покупок з урахуванням того, що вже є вдома.

## Вправа — створіть генератор рецептів

Тепер, коли ми розглянули сценарій, напишімо код, що реалізує продемонстрований сценарій. Для цього виконайте такі дії:

1. Візьміть наявний файл _app.py_ за основу.
1. Знайдіть змінну `prompt` і замініть її код на такий:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Якщо запустити код, ви маєте побачити результат, подібний до цього:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ПРИМІТКА: велика мовна модель працює недетерміновано, тому щоразу під час запуску програми можна отримати різні результати.

   Чудово, подивімося, як можна все вдосконалити. Щоб зробити програму кращою, потрібно забезпечити гнучкість коду, щоб можна було змінювати інгредієнти та кількість рецептів.

1. Змінимо код таким чином:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Під час тестового запуску цей код може виглядати так:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Удосконалення: додавання фільтра та списку покупок

Тепер у нас є робочий застосунок, здатний генерувати рецепти. Він гнучкий, оскільки використовує дані, введені користувачем, — і кількість рецептів, і інгредієнти.

Щоб удосконалити його, потрібно додати таке:

- **Відфільтрувати інгредієнти**. Потрібно мати змогу відфільтрувати інгредієнти, які нам не подобаються або на які в нас алергія. Для цього можна змінити наявний промпт і додати в кінці умову фільтрації, наприклад таку:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Вище ми додаємо `{filter}` у кінець промпту, а також отримуємо від користувача значення фільтра.

  Тепер приклад введення даних під час запуску програми може виглядати так:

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

  Як бачите, усі рецепти з молоком відфільтровано. Але якщо у вас непереносимість лактози, можливо, варто відфільтрувати також рецепти із сиром, тож потрібно чітко сформулювати умову.

- **Скласти список покупок**. Потрібно скласти список покупок з урахуванням того, що вже є вдома.

  Для цієї функціональності можна спробувати розв’язати все за допомогою одного промпту або розбити завдання на два промпти. Спробуймо другий підхід. Ми пропонуємо додати ще один промпт, але для цього потрібно передати результат першого промпту як контекст для другого.

  Знайдіть у коді частину, яка виводить результат першого промпту, і додайте нижче такий код:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Зверніть увагу на таке:

  1. Ми створюємо новий промпт, додаючи до нього результат першого промпту:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Ми надсилаємо новий запит і враховуємо кількість токенів, указану для першого промпту, тому цього разу задаємо для `max_output_tokens` значення 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Запустивши цей код, отримаємо такий результат:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Удосконалення налаштування

Наразі ми маємо код, який працює, але є деякі речі, які варто підправити, щоб іще покращити його. Ось що можна зробити:

- **Відокремте секрети від коду**, наприклад ключ API. Секретам не місце в коді, їх слід зберігати в безпечному місці. Щоб відокремити секрети від коду, можна використовувати змінні середовища та бібліотеки на кшталт `python-dotenv` для їх завантаження з файлу. Ось як це може виглядати в коді:

  1. Створіть файл `.env` із таким вмістом:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Зверніть увагу: для Azure OpenAI у Microsoft Foundry потрібно натомість задати такі змінні середовища:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     У коді змінні середовища можна завантажити ось так:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Кілька слів про довжину токенів**. Варто враховувати, скільки токенів потрібно, щоб згенерувати потрібний нам текст. Токени коштують грошей, тож, де це можливо, слід намагатися економно використовувати їх. Наприклад, чи можна сформулювати запит так, щоб використовувати менше токенів?

  Щоб змінити кількість використовуваних токенів, можна скористатися параметром `max_output_tokens`. Наприклад, щоб використати 100 токенів, потрібно зробити так:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Експерименти з температурою**. Досі ми не згадували температуру, але вона важливо впливає на роботу нашої програми. Що вище значення температури, то випадковішим буде результат. І навпаки, що нижче значення температури, то передбачуванішим буде результат. Подумайте, чи потрібна вам різноманітність результатів.

  Щоб змінити температуру, можна скористатися параметром `temperature`. Наприклад, щоб задати температуру 0.5, потрібно зробити так:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Зверніть увагу: що ближче значення до 1.0, то різноманітнішим буде результат.

- **Моделі міркування не використовують `temperature`**. Це важлива зміна, що відбулася у 2026 році. Наразі моделі Microsoft Foundry, які не є застарілими, — це **моделі міркування** (сімейство GPT-5, серія o), і вони **не підтримують `temperature` або `top_p`** (а також `max_tokens`; використовуйте `max_output_tokens`). Якщо передати `temperature` у `gpt-5-mini`, ви отримаєте помилку «параметр не підтримується». Тож, щоб випробувати наведений вище приклад із температурою, використайте модель, яка досі підтримує параметри семплювання, наприклад відкриту модель **Llama**, таку як `Llama-3.3-70B-Instruct`, із [каталогу моделей Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), викликавши її через кінцеву точку Foundry Models / Azure AI Inference (так само, як у прикладах із `githubmodels-*`). Для моделей міркування, таких як GPT-5, керуйте результатом інакше:
  - **Промпт-інжиніринг** — чіткі інструкції, приклади та структурований формат виводу (див. урок [04 — Промпт-інжиніринг](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) виконують роботу, яку раніше робили параметри семплювання.
  - **Керування міркуваннями** — параметри на кшталт рівня міркувань/багатослівності дають змогу балансувати між глибиною міркувань, затримкою та вартістю.

  Коротко кажучи: `temperature`/`top_p` досі працюють із багатьма моделями (Llama, Mistral, Phi та сімейством GPT-4.x, хоча GPT-4.x поступово виводять з експлуатації), але для моделей міркування, як-от GPT-5, напрям розвитку — це промпт-інжиніринг і керування міркуваннями.

## Завдання

У цьому завданні ви можете самі обрати, що створити.

Ось кілька ідей:

- Удоскональте застосунок для генерації рецептів. Поекспериментуйте зі значеннями температури та запитами, щоб побачити, що можна отримати.
- Створіть «навчального напарника». Цей застосунок має вміти відповідати на запитання про певну тему, наприклад Python. Можна використовувати запити на кшталт «Що таке певна тема в Python?» або попросити показати код для певної теми тощо.
- Створіть історичного бота, який оживлятиме історію: дайте боту вказівку зіграти певного історичного персонажа й поставте йому запитання про його життя та епоху.

## Рішення

### Навчальний напарник

Нижче наведено початковий запит. Подивіться, як його можна використати та змінити на свій смак.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Історичний бот

Ось кілька запитів, які можна використати:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Перевірка знань

На що впливає поняття температури?

1. Воно визначає, наскільки випадковим буде результат.
1. Воно визначає розмір відповіді.
1. Воно визначає кількість використаних токенів.

## 🚀 Виклик

Виконуючи завдання, спробуйте змінювати температуру: задайте значення 0, 0.5 і 1. Пам’ятайте, що 0 означає найменшу різноманітність, а 1 — найбільшу. Яке значення найкраще підходить для вашого застосунку?

## Чудова робота! Продовжуйте навчання

Після завершення цього уроку перегляньте нашу [колекцію навчальних матеріалів із генеративного ШІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), щоб і далі поглиблювати свої знання про генеративний ШІ!

Перейдіть до уроку 7, де ми розглянемо, як [створювати чат-застосунки](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->