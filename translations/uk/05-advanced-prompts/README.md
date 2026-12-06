# Створення складних підказок

[![Створення складних підказок](../../../translated_images/uk/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Давайте підсумуємо деякі висновки з попередньої глави:

> Проєктування підказок — це процес, за допомогою якого ми **керуємо моделлю для отримання більш доречних відповідей** шляхом надання корисніших інструкцій або контексту.

Існують також два етапи у написанні підказок: конструювання підказки, шляхом надання відповідного контексту, та _оптимізація_, як поступово покращувати підказку.

На цьому етапі ми маємо базове розуміння того, як писати підказки, але потрібно заглибитися. У цій главі ви перейдете від випробування різних підказок до розуміння, чому одна підказка краща за іншу. Ви навчитеся конструювати підказки, дотримуючись основних технік, які можна застосувати до будь-якої LLM.

## Вступ

У цій главі ми розглянемо такі теми:

- Розширення ваших знань про проєктування підказок за допомогою застосування різних технік до ваших підказок.
- Налаштування ваших підказок для варіацій виводу.

## Цілі навчання

Після завершення цього уроку ви зможете:

- Застосовувати техніки проєктування підказок, що покращують результат підказок.
- Виконувати підказки, що дають варіативний або детермінований результат.

## Проєктування підказок

Проєктування підказок — це процес створення підказок, які дають потрібний результат. Проєктування підказок — це не просто написання текстової підказки. Це не інженерна дисципліна, це радше набор технік, які ви застосовуєте, щоб отримати бажаний результат.

### Приклад підказки

Візьмемо базову підказку:

> Згенеруй 10 питань з географії.

У цій підказці ви фактично застосовуєте набір різних технік створення підказок.

Розберімо це детальніше.

- **Контекст**, ви вказуєте, що це має бути про "географію".
- **Обмеження виводу**, ви хочете не більше ніж 10 питань.

### Обмеження простих підказок

Ви можете отримати або не отримати бажаний результат. Питання будуть створені, але географія — це велика тема, і ви можете не отримати те, що хочете з таких причин:

- **Велика тема**, ви не знаєте, чи це буде про країни, столиці, річки тощо.
- **Формат**, що якби ви хотіли, щоб питання були оформлені певним чином?

Як бачите, при створенні підказок варто багато враховувати.

Дотепер ми бачили простий приклад підказки, але генеративний ШІ здатен на набагато більше, щоб допомагати людям у різних ролях та галузях. Далі розглянемо базові техніки.

### Техніки створення підказок

Спершу потрібно зрозуміти, що підказування — це _виникаюча_ властивість LLM, тобто це не функція, вбудована в модель, а швидше те, що ми відкриваємо під час її використання.

Існує кілька базових технік для підказування LLM. Розглянемо їх.

- **Zero-shot prompting** (підказування без прикладів) — найпростіша форма підказування. Це одинарна підказка, що просить модель відповісти, ґрунтуючись лише на навчальних даних.
- **Few-shot prompting** (підказування з кількома прикладами) — цей тип підказування направляє модель, надаючи один або декілька прикладів, на яких вона може спиратися для формування відповіді.
- **Chain-of-thought** (ланцюг мислення) — підказка, що вказує моделі розбивати проблему на кроки.
- **Generated knowledge** (створене знання) — щоб покращити відповідь на підказку, можна надати згенеровані факти або знання, доповнюючи підказку.
- **Least to most** (від простого до складного) — подібно до ланцюга мислення, ця техніка полягає у розбитті проблеми на послідовність кроків і виконанні їх по черзі.
- **Self-refine** (самовдосконалення) — ця техніка полягає в тому, що модель самокритично оцінює свій вихід і потім покращує його.
- **Maieutic prompting** (майєвтичне підказування) — мета тут переконатися, що відповідь моделі правильна, і попросити її пояснити різні частини відповіді. Це різновид самовдосконалення.

### Zero-shot prompting

Цей стиль підказування дуже простий, він складається з однієї підказки. Цю техніку, напевно, ви використовуєте, починаючи знайомство з LLM. Ось приклад:

- Підказка: "Що таке алгебра?"
- Відповідь: "Алгебра — це розділ математики, який вивчає математичні символи та правила оперування ними."

### Few-shot prompting

Цей стиль підказування допомагає моделі, надаючи кілька прикладів разом із запитом. Він складається з однієї підказки з додатковими даними, специфічними для завдання. Ось приклад:

- Підказка: "Напиши вірш у стилі Шекспіра. Ось кілька прикладів шекспірівських сонетів.:
  Сонет 18: 'Чи порівняю тебе з літнім днем? Ти миліша й помірніша...'
  Сонет 116: 'Нехай не завадять шлюбу двох сердець Препони. Любов — це не любов, Яка змінюється, коли зміни знаходить...'
  Сонет 132: 'Твої очі я люблю, і вони, жаліючи мене, Знають твоє серце, мучать мене зневагою,...'
  Тепер напиши сонет про красу місяця."
- Відповідь: "На небі місяць ніжно сяє, В сріблястім світлі, що дає ласку,..."

Приклади дають моделі контекст, формат або стиль бажаного результату. Вони допомагають моделі краще зрозуміти конкретне завдання і генерувати точніші та доречніші відповіді.

### Chain-of-thought

Chain-of-thought — дуже цікава техніка, бо полягає в тому, щоб провести модель через серію кроків. Ідея — дати інструкції моделі таким чином, щоб вона зрозуміла, як щось зробити. Розглянемо приклад із і без chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

Модель відповідає 5, що є неправильним. Правильна відповідь — 1 яблуко, враховуючи обчислення (5 -3 -2 + 1 = 1).

То як же навчити модель робити це правильно?

Спробуймо chain-of-thought. Застосування chain-of-thought означає:

1. Надати моделі схожий приклад.
1. Показати обчислення і як його правильно провести.
1. Надайте оригінальну підказку.

Ось як це виглядає:

- Підказка: "У Лізи 7 яблук, вона викидає 1, дає 4 яблука Барту, а Барт дає одне назад:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  В Аліси 5 яблук, вона викидає 3, дає 2 Бобу, а Боб дає одне назад, скільки яблук в Аліси?"
  Відповідь: 1

Зауважте, як ми пишемо значно довші підказки з іншим прикладом, обчисленням і потім оригінальною підказкою, і отримуємо правильну відповідь 1.

Як бачите, chain-of-thought — дуже потужна техніка.

### Згенеровані знання

Часто, коли будують підказку, хочуть робити це, використовуючи дані власної компанії. Частина підказки має бути зі сторони компанії, а інша — безпосередньо та підказка, яка вас цікавить.

Наприклад, ось як може виглядати ваша підказка, якщо ви працюєте в страховій сфері:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Вище ви бачите, як підказка створюється за допомогою шаблону. У шаблоні є кілька змінних, позначених `{{variable}}`, які будуть замінені конкретними значеннями із API компанії.

Ось приклад того, як підказка може виглядати після заміни змінних на контент вашої компанії:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

Запуск такої підказки в LLM дасть таку відповідь:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Як бачите, вона пропонує також страхування життя, чого не повинно бути. Це означає, що нам потрібно оптимізувати підказку, зробивши її чіткішою щодо дозволеного. Після деяких _спроб і помилок_ ми отримуємо таку підказку:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

Зауважте, додавання _типу_ та _вартості_ і використання ключового слова _restrict_ допомагає моделі зрозуміти, що ми хочемо.

Тепер отримуємо таку відповідь:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Пункт цього прикладу був показати, що навіть використовуючи базову техніку _згенерованих знань_, в більшості випадків необхідно оптимізувати підказку, щоб отримати бажаний результат.

### Least-to-most (від простого до складного)

Ідея техніки Least-to-most — розбити велику проблему на підпроблеми. Так ви направляєте модель, як "подолати" велику проблему. Добрий приклад — для data science, де можна попросити модель поділити задачу так:

> Підказка: Як виконати data science у 5 кроків?

Допоміжна відповідь вашого AI:

1. Збір даних
1. Очищення даних
1. Аналіз даних
1. Візуалізація даних
1. Представлення даних

### Self-refine, критика результатів

У генеративних ШІ та LLM не можна повністю довіряти результатам. Їх потрібно перевіряти. Адже модель просто представляє найбільш імовірну наступну відповідь, а не те, що є правильно. Тому хороша ідея — просити модель критично оцінити сама себе, тобто техніка self-refine.

Як це працює? Виконуйте такі кроки:

1. Початкова підказка, що просить модель розв’язати проблему
1. Відповідь моделі
1. Ви критикуєте відповідь і просите ШІ покращити її
1. Модель відповідає знову, враховуючи критику, і пропонує рішення

Цей процес можна повторювати скільки завгодно разів.

Ось приклад застосування цієї техніки:

> Підказка: "Створити Python Web API з маршрутами products і customers"

Відповідь ШІ:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> Підказка: запропонуй 3 покращення для наведеного вище коду

Відповідь ШІ:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

Як бачите, ця відповідь ШІ покращує початковий код, завдяки критиці першої відповіді.

### Maieutic prompting

Майєвтичне підказування схоже на self-refine, але більше направлено на те, щоб модель сама пояснювала себе. Мета — знизити суперечності у відповідях моделі і забезпечити правильну відповідь. Порядок дій:

1. Попросити модель відповісти на запитання
1. Для кожної частини відповіді попросити модель пояснити її докладніше.
1. Якщо є суперечності, відкидати частини, що суперечать.

Повторювати кроки 2 і 3 доти, доки не переглянете всі частини і не будете задоволені відповіддю.

Ось приклад підказки:

> Підказка: Як створити кризовий план для пом’якшення наслідків пандемії у 5 кроків?
> Відповідь моделі:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Визначено 5 кроків, але чи можемо ми впевнитися, що це правильно? Попросимо модель пояснити кожен крок:

> Підказка: Поясни детальніше перший крок, які ризики у пандемії детально?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Зараз ми хочемо впевнитися, що модель правильна, тому просимо пояснити перший ризик детальніше і сподіваємося, що це відповідає вищенаведеній відповіді:

> Підказка: У пандемії, який найбільший ризик і чому?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Які два найбільші ризики у пандемії?

```text
The two biggest risks are loss of life and loss of business.
```

Зараз модель послідовна і називає "життя" і "бізнес" як два головні ризики. Тепер можна переходити до наступного кроку і почуватися досить впевнено. Однак не варто сліпо довіряти моделі, завжди перевіряйте результати.

## Варіюйте ваш вивід

LLM за своєю природою недетерміновані, тобто ви отримуватимете різні результати кожного разу при запуску однієї й тієї ж підказки. Спробуйте таку підказку, наприклад:

> "Згенеруй код для Python Web API"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

Повторний запуск тієї ж підказки дає трохи іншу відповідь:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> Отже, чи є варіативність виводу проблемою?

Залежить від того, що ви хочете зробити. Якщо вам потрібна конкретна відповідь — це проблема. Якщо ж вас влаштовує варіативність, наприклад "Згенеруй будь-які 3 питання з географії", то це не проблема.

### Використання температури для варіативності виводу

Отже, ми вирішили обмежити вивід, щоб він був більш передбачуваним, тобто більш детермінованим. Як це зробити?

Температура — це значення від 0 до 1, де 0 — найдетермінованіше, а 1 — найбільш варіативне. Значення за замовчуванням — 0.7. Подивимося, що станеться під час двох запусків тієї ж підказки з температурою, встановленою на 0.1:

> "Згенеруй код для Python Web API"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

Повторний запуск підказки дає такий результат:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

Різниця між цими двома відповідями дуже мала. Зробимо навпаки цього разу — поставимо температуру 0.9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

і друга спроба з температурою 0.9:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

Як бачите, результати набагато різноманітніші.

> Зауважте, що існують й інші параметри, які можна змінювати для варіативності виводу, такі як top-k, top-p, покарання за повтор, покарання за довжину і покарання за різноманітність, але ці параметри знаходяться поза межами цієї навчальної програми.

## Хороші практики

Існує багато практик, які ви можете застосувати, щоб спробувати отримати те, що хочете. Ви знайдете свій стиль, використовуючи промпти все більше і більше.

На додаток до технік, які ми розглянули, існують деякі хороші практики, які варто враховувати при створенні промптів для LLM.

Ось деякі хороші практики, які варто враховувати:

- **Уточнюйте контекст**. Контекст має значення, чим більше ви можете уточнити, наприклад домен, тему тощо — тим краще.
- Обмежуйте вихідні дані. Якщо вам потрібна певна кількість пунктів або конкретна довжина, вкажіть це.
- **Вказуйте і що, і як**. Не забувайте згадувати і що саме ви хочете, і як саме, наприклад "Створи Python Web API з маршрутами products та customers, розділіть його на 3 файли".
- **Використовуйте шаблони**. Часто ви захочете збагатити свої промпти даними вашої компанії. Для цього використовуйте шаблони. Шаблони можуть містити змінні, які ви замінюєте на фактичні дані.
- **Правильно пишіть**. LLM можуть надати правильну відповідь, але якщо ви правильно пишете, отримана відповідь буде кращою.

## Завдання

Від кореневої папки репозиторію встановіть залежності для завдання Flask та еталонного рішення.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Запустіть стартер із кореня репозиторію.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ось код на Python, що показує, як побудувати простий API за допомогою Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

Використайте AI-помічника, наприклад GitHub Copilot або ChatGPT, і застосуйте техніку "self-refine" для покращення коду.

## Рішення

Будь ласка, спробуйте розв’язати завдання, додавши відповідні промпти до коду.

> [!TIP]
> Сформулюйте промпт із проханням покращити, добре обмежити кількість покращень. Можна також попросити покращити в певному аспекті, наприклад архітектура, продуктивність, безпека тощо.

[Рішення](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Після зупинки стартового сервера запустіть рішення, використовуючи те саме середовище Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Перевірка знань

Чому варто використовувати промпти типу chain-of-thought? Покажіть 1 правильну відповідь і 2 неправильні.

1. Для навчання LLM розв’язувати проблему.
1. B, Для навчання LLM знаходити помилки у коді.
1. C, Для інструктування LLM знаходити різні рішення.

A: 1, тому що chain-of-thought показує LLM, як розв’язувати проблему, надаючи серію кроків, а також подібні проблеми і їх рішення.

## 🚀 Виклик

Ви щойно використали техніку self-refine у завданні. Візьміть будь-яку програму, яку ви створили, і подумайте, які покращення ви б хотіли в ній застосувати. Тепер застосуйте техніку self-refine, щоб втілити запропоновані зміни. Як ви вважаєте, результат покращився чи погіршився?

## Чудова робота! Продовжуйте навчання

Після завершення цього уроку перегляньте нашу [колекцію з навчання Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), щоб продовжити підвищувати свої знання з Generative AI!

Перейдіть до Уроку 6, де ми застосуємо знання з Prompt Engineering, [створюючи додатки з генерації тексту](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->