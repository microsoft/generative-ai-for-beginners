# Створення застосунків для генерації тексту

[![Створення застосунків для генерації тексту](../../../translated_images/uk/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Натисніть зображення вище, щоб переглянути відео цього уроку)_

У цій навчальній програмі ви вже ознайомилися з основними поняттями, як-от промпти, і навіть із цілою дисципліною під назвою «інжиніринг промптів». Багато інструментів, з якими можна взаємодіяти, як-от ChatGPT, Office 365, Microsoft Power Platform та інші, дають змогу використовувати промпти для виконання завдань.

Щоб додати такий функціонал до застосунку, потрібно розуміти такі поняття, як промпти й завершення, а також вибрати бібліотеку для роботи. Саме про це ви дізнаєтеся в цьому розділі.

## Вступ

У цьому розділі ви:

- Дізнаєтеся про бібліотеку openai та її основні поняття.
- Створите застосунок для генерації тексту за допомогою openai.
- Зрозумієте, як використовувати такі поняття, як промпт, температура й токени, для створення застосунку для генерації тексту.

## Цілі навчання

Після завершення цього уроку ви зможете:

- Пояснити, що таке застосунок для генерації тексту.
- Створити застосунок для генерації тексту за допомогою openai.
- Налаштувати застосунок на використання більшої чи меншої кількості токенів, а також змінювати температуру, щоб урізноманітнити результат.

## Що таке застосунок для генерації тексту?

Зазвичай застосунок має певний інтерфейс, наприклад такий:

- На основі команд. Консольні застосунки — типові приклади застосунків, у яких ви вводите команду, а програма виконує завдання. Наприклад, `git` — це застосунок на основі команд.
- Інтерфейс користувача (UI). У деяких застосунків є графічні інтерфейси користувача (GUI) де можна натискати кнопки, вводити текст, вибирати параметри тощо.

### Обмеження консольних застосунків і застосунків з інтерфейсом користувача

Порівняймо їх із застосунком на основі команд, у якому ви вводите команду:

- **Вони обмежені**. Ви не можете вводити будь-які команди — лише ті, які підтримує застосунок.
- **Залежність від мови**. Деякі застосунки підтримують багато мов, але за замовчуванням застосунок створено для певної мови, навіть якщо можна додати підтримку інших мов.

### Переваги застосунків для генерації тексту

Чим відрізняється застосунок для генерації тексту?

У застосунку для генерації тексту у вас більше свободи: ви не обмежені набором команд чи певною мовою введення. Натомість можна взаємодіяти із застосунком природною мовою. Ще одна перевага полягає в тому, що ви взаємодієте з джерелом даних, навченим на величезному корпусі інформації, тоді як традиційний застосунок може бути обмежений вмістом бази даних.

### Що можна створити за допомогою застосунку для генерації тексту?

Можна створити багато різного. Наприклад:

- **Чатбот**. Чатбот, який відповідає на запитання про такі теми, як ваша компанія та її продукти, може бути вдалим рішенням.
- **Помічник**. Великі мовні моделі чудово справляються з такими завданнями, як підсумовування тексту, отримання висновків із тексту, створення тексту, наприклад резюме, тощо.
- **Помічник із програмування**. Залежно від мовної моделі, яку ви використовуєте, можна створити помічника з програмування, який допомагатиме писати код. Наприклад, для цього можна використовувати GitHub Copilot, а також ChatGPT.

## З чого почати?

Потрібно знайти спосіб інтеграції з великою мовною моделлю. Зазвичай для цього використовують один із двох підходів:

- Використати API. У цьому разі ви формуєте вебзапити з промптом і отримуєте згенерований текст.
- Використати бібліотеку. Бібліотеки приховують деталі викликів API та спрощують їх використання.

Для Microsoft Foundry дотримуйтеся інструкцій щодо [налаштування постачальника та життєвого циклу](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
перед розгортанням. Зразок [рецепта для окремого Python-скрипту](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
підтримує використання дозволеного ключа ресурсу або [автентифікацію Microsoft Entra ID без ключа](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Цей спосіб автентифікації застосовується лише до цього скрипту; у блокнотах і
прикладах TypeScript залишається описане налаштування на основі ключа.

## Бібліотеки/SDK

Є кілька відомих бібліотек для роботи з великими мовними моделями, наприклад:

- **openai**, ця бібліотека спрощує підключення до вашої моделі та надсилання їй промптів.

Також є бібліотеки вищого рівня, як-от:

- **Langchain**. Langchain — відома бібліотека з підтримкою Python.
- **Semantic Kernel**. Semantic Kernel — бібліотека Microsoft із підтримкою мов C#, Python і Java.

## Перший застосунок з openai

Дізнаймося, як створити перший застосунок, які бібліотеки нам потрібні, скільки всього для цього треба тощо.

### Встановлення openai

Існує багато бібліотек для взаємодії з OpenAI або Azure OpenAI. Також можна використовувати численні мови програмування, як-от C#, Python, JavaScript, Java та інші. Ми вирішили використовувати `openai` бібліотеку Python, тож скористаємося `pip` для її встановлення.

```bash
pip install openai
```

### Створення ресурсу

Виконайте наведені нижче дії:

- Створіть обліковий запис Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Отримайте доступ до Azure OpenAI. Перейдіть на [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) і надішліть запит на доступ.

  > [!NOTE]
  > На момент написання цього матеріалу, щоб отримати доступ до Azure OpenAI, потрібно подати заявку.

- Установіть Python <https://www.python.org/>
- Створіть ресурс Azure OpenAI Service. Інструкції зі [створення ресурсу](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Пошук ключа API та кінцевої точки

На цьому етапі потрібно вказати бібліотеці `openai` який ключ API використовувати. Щоб знайти ключ API, перейдіть до розділу «Ключі та кінцева точка» свого ресурсу Azure OpenAI і скопіюйте значення «Ключ 1».

![Панель ресурсу «Ключі та кінцева точка» на порталі Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Тепер, коли цю інформацію скопійовано, налаштуймо бібліотеки на її використання.

> [!NOTE]
> Рекомендуємо зберігати ключ API окремо від коду. Для цього можна використовувати змінні середовища.
>
> - Задайте змінну середовища `OPENAI_API_KEY` значенням вашого ключа API.
>   `export OPENAI_API_KEY='sk-...'`

### Налаштування конфігурації Azure

Якщо ви використовуєте Azure OpenAI (який тепер є частиною Microsoft Foundry), ось як налаштувати конфігурацію. Ми використовуємо стандартний `OpenAI` клієнт, спрямований на кінцеву точку Azure OpenAI `/openai/v1/` яка працює з Responses API і не потребує `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

У коді вище ми задаємо такі параметри:

- `api_key`, це ваш ключ API, який можна знайти на порталі Azure або порталі Microsoft Foundry.
- `base_url`, це кінцева точка вашого ресурсу Foundry із доданим `/openai/v1/` . Стабільна кінцева точка v1 працює з OpenAI та Azure OpenAI без керування `api_version` .

> [!NOTE] > `os.environ` зчитує змінні середовища. За його допомогою можна зчитувати такі змінні середовища, як `AZURE_OPENAI_API_KEY` і `AZURE_OPENAI_ENDPOINT`. Задайте ці змінні середовища в терміналі або за допомогою бібліотеки, як-от `dotenv`.

## Генерація тексту

Для генерації тексту використовуйте Responses API через метод `responses.create` . Ось приклад:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

У наведеному вище коді ми створюємо відповідь і передаємо модель, яку хочемо використовувати, та промпт. Потім виводимо згенерований текст за допомогою `response.output_text`.

### Багатокрокові розмови

Responses API добре підходить як для одноразової генерації тексту, так і для багатокрокових чатботів — щоб побудувати розмову, передайте список повідомлень у `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Докладніше про цю функцію — в одному з наступних розділів.

## Вправа — ваш перший застосунок для генерації тексту

Тепер, коли ми навчилися налаштовувати openai, час створити перший застосунок для генерації тексту. Щоб створити застосунок, виконайте наведені нижче дії:

1. Створіть віртуальне середовище та встановіть openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Якщо ви використовуєте Windows, введіть `venv\Scripts\activate` замість `source venv/bin/activate`.

   > [!NOTE]
   > Знайдіть ключ Azure OpenAI, перейшовши до [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) і виконавши пошук за запитом `Open AI` та виберіть `Open AI resource` а потім виберіть `Keys and Endpoint` і скопіюйте значення `Key 1` .

1. Створіть файл _app.py_ і додайте до нього такий код:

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
   > Якщо ви використовуєте звичайний OpenAI (а не Azure), використовуйте `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (без `base_url`) і передайте назву моделі, наприклад `gpt-6-luna` , а не назву розгортання. Перевірте [перевірку життєвого циклу для конкретного постачальника](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure та безпосередній OpenAI мають різні графіки.

   Ви маєте побачити приблизно такий результат:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Різні типи промптів для різних завдань

Тепер ви знаєте, як генерувати текст за допомогою промпту. У вас навіть є готова до роботи програма, яку можна змінювати, щоб генерувати різні типи тексту.

Промпти можна використовувати для найрізноманітніших завдань. Наприклад:

- **Генерувати текст певного типу**. Наприклад, можна згенерувати вірш, запитання для вікторини тощо.
- **Шукати інформацію**. За допомогою промптів можна шукати інформацію, наприклад: «Що означає CORS у веброзробці?».
- **Генерувати код**. За допомогою промптів можна генерувати код, наприклад створити регулярний вираз для перевірки адрес електронної пошти або навіть цілу програму, як-от вебзастосунок.

## Практичніший приклад: генератор рецептів

Уявімо, що у вас є продукти вдома й ви хочете щось приготувати. Для цього потрібен рецепт. Знайти рецепти можна за допомогою пошукової системи або великої мовної моделі.

Наприклад, можна написати такий промпт:

> «Запропонуй 5 рецептів страви з таких інгредієнтів: курка, картопля й морква. Для кожного рецепта переліч усі використані інгредієнти»

На такий промпт ви можете отримати відповідь, схожу на цю:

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

Це чудовий результат: тепер я знаю, що приготувати. На цьому етапі можна було б додати такі корисні вдосконалення:

- Вилучати інгредієнти, які мені не подобаються або на які в мене алергія.
- Складати список покупок, якщо вдома немає всіх потрібних інгредієнтів.

Щоб реалізувати ці можливості, додаймо ще один промпт:

> «Будь ласка, вилучи рецепти з часником, бо в мене на нього алергія, і заміни його чимось іншим. Також склади список покупок для рецептів, враховуючи, що курка, картопля й морква в мене вже є вдома».

Тепер маємо новий результат, а саме:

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

Ось ваші п’ять рецептів без часнику, а також список покупок з урахуванням продуктів, які вже є вдома.

## Вправа — створення генератора рецептів

Тепер, коли ми розглянули приклад, напишімо код для реалізації цього сценарію. Для цього виконайте наведені нижче дії:

1. Використайте наявний файл _app.py_ як основу
1. Знайдіть змінну `prompt` і замініть її код таким:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Якщо тепер запустити код, ви побачите приблизно такий результат:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ЗВЕРНІТЬ УВАГУ: ваша велика мовна модель недетермінована, тому щоразу під час запуску програми ви можете отримувати різні результати.

   Чудово, подивімося, як можна це вдосконалити. Щоб зробити програму гнучкішою, потрібно передбачити можливість змінювати інгредієнти та кількість рецептів.

1. Змінимо код таким чином:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Під час тестового запуску коду можна отримати такий результат:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Вдосконалення: додавання фільтра та списку покупок

Тепер у нас є робочий застосунок, здатний генерувати рецепти. Він гнучкий, оскільки враховує введені користувачем дані — і кількість рецептів, і інгредієнти.

Щоб іще його вдосконалити, додаймо такі можливості:

- **Вилучення інгредієнтів**. Потрібно мати змогу вилучати інгредієнти, які нам не подобаються або на які в нас алергія. Для цього можна змінити наявний промпт і додати в кінці умову фільтрації, наприклад:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Вище ми додаємо `{filter}` в кінець промпту, а також отримуємо від користувача значення фільтра.

  Тепер введення даних для запуску програми може виглядати так:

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

  Як бачите, усі рецепти з молоком вилучено. Але якщо у вас непереносимість лактози, можливо, ви захочете вилучити й рецепти із сиром, тож потрібно чітко зазначити це.

- **Створення списку покупок**. Потрібно створити список покупок з урахуванням того, що вже є вдома.

  Щоб реалізувати цю функцію, можна спробувати розв’язати все одним промптом або розділити завдання на два промпти. Спробуймо другий варіант. Тут пропонується додати ще один промпт, але для цього потрібно передати результат першого промпту як контекст для другого.

  Знайдіть у коді місце, де виводиться результат першого промпту, і додайте нижче такий код:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Зверніть увагу:

  1. Ми створюємо новий запит, додаючи результат першого запиту до нового запиту:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Ми створюємо новий запит, але також враховуємо кількість токенів, яку запросили в першому запиті, тож цього разу вказуємо `max_output_tokens` становить 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Запустивши цей код, ми отримуємо такий результат:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Покращення налаштувань

Поки що ми маємо код, який працює, але його можна дещо вдосконалити. Ось що варто зробити:

- **Відокремити секрети від коду**, наприклад ключ API. Секретам не місце в коді — їх слід зберігати в безпечному місці. Щоб відокремити секрети від коду, можна використовувати змінні середовища та бібліотеки на кшталт `python-dotenv` для завантаження значень із файлу. Ось як це може виглядати в коді:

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

- **Кілька слів про кількість токенів**. Варто подумати, скільки токенів потрібно для створення бажаного тексту. Токени коштують грошей, тож за можливості слід економно їх використовувати. Наприклад, чи можна сформулювати запит так, щоб використати менше токенів?

  Щоб змінити кількість використовуваних токенів, можна скористатися параметром `max_output_tokens` . Наприклад, щоб використати 100 токенів, потрібно зробити так:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Експерименти з температурою**. Ми ще не згадували температуру, але вона важлива для розуміння роботи програми. Що вище значення температури, то випадковішим буде результат. І навпаки, що нижче значення температури, то передбачуванішим буде результат. Подумайте, чи потрібна вам варіативність результату.

  Щоб змінити температуру, можна скористатися параметром `temperature` . Наприклад, щоб встановити температуру 0,5, потрібно зробити так:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Зверніть увагу: що ближче значення до 1,0, то варіативніший результат.

- **Вибірка залежить від моделі та параметрів міркування**. У цих прикладах використовується `gpt-6-luna` із вимкненим режимом міркування. У зошитах із прикладами для `githubmodels-*` температури та зразку JavaScript використовується Chat Completions, тож там установлено `reasoning_effort="none"` і `max_completion_tokens` замість цього. Залиште ці налаштування без змін, порівнюючи значення температури. У старіших `gpt-5-mini` прикладах ці параметри вибірки не підтримувалися, а попередня розміщена модель Llama виводиться з експлуатації до завершення нашого періоду перевірки. Для моделі з увімкненим режимом міркування використовуйте:
  - **Промпт-інжиніринг** — чіткі інструкції, приклади та структурований вивід (див. урок [04 — Промпт-інжиніринг](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) виконують ту роботу, яку раніше виконували параметри вибірки.
  - **Параметри міркування** — такі параметри, як зусилля на міркування/і багатослівність, визначають компроміс між глибиною міркування, затримкою та вартістю.

  Перш ніж перемикати моделі, ознайомтеся з [рекомендаціями щодо параметрів GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) та [підтримкою міркування в Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) . Модель, здатна до міркування, не обов’язково підтримує параметри вибірки. Невелике обмеження кількості токенів також охоплює токени міркування, тому в цих коротких вправах міркування вимкнено, щоб залишити місце для видимого виводу.

## Завдання

Для цього завдання ви можете створити будь-що на власний вибір.

Ось кілька ідей:

- Удоскональте застосунок для створення рецептів. Поекспериментуйте зі значеннями температури та запитами й подивіться, що вийде.
- Створіть «помічника для навчання». Цей застосунок має відповідати на запитання про певну тему, наприклад Python. Можна використовувати запити на кшталт «Що таке певна тема в Python?» або попросити показати код для певної теми тощо.
- Бот-історик: оживіть історію, доручивши боту зіграти певного історичного персонажа, і ставте йому запитання про його життя та епоху.

## Рішення

### Помічник для навчання

Нижче наведено початковий запит. Подивіться, як його можна використати та налаштувати на власний смак.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Бот-історик

Ось кілька запитів, які можна використати:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Перевірка знань

Що робить параметр температури?

1. Він визначає, наскільки випадковим буде результат.
1. Він визначає розмір відповіді.
1. Він визначає кількість використаних токенів.

## 🚀 Завдання підвищеної складності

Під час виконання завдання спробуйте змінювати температуру: установіть значення 0, 0,5 і 1. Пам’ятайте: 0 означає найменшу варіативність, а 1 — найбільшу. Яке значення найкраще підходить для вашого застосунку?

## Чудова робота! Продовжуйте навчання

Після завершення цього уроку перегляньте нашу [добірку навчальних матеріалів із генеративного ШІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) і продовжуйте поглиблювати свої знання з генеративного ШІ!

Перейдіть до уроку 7, де ми розглянемо, як [створювати чат-застосунки](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->