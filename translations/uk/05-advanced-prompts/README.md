# Створення просунутих промптів

[![Створення просунутих промптів](../../../translated_images/uk/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Пригадаймо деякі висновки з попереднього розділу:

> Розроблення _промптів_ — це процес, за допомогою якого ми **спрямовуємо модель до доречніших відповідей** надаючи корисніші інструкції або контекст.

Є також два етапи написання промптів: створення промпту шляхом надання доречного контексту та _оптимізація_, — поступове вдосконалення промпту.

На цьому етапі ми вже маємо базове розуміння того, як писати промпти, але нам потрібно заглибитися в тему. У цьому розділі ви перейдете від випробування різних промптів до розуміння того, чому один промпт кращий за інший. Ви навчитеся створювати промпти за допомогою кількох базових методик, які можна застосовувати до будь-якої LLM.

## Вступ

У цьому розділі ми розглянемо такі теми:

- Розширте свої знання про розроблення промптів, застосовуючи до них різні методики.
- Налаштування промптів для варіювання результату.

## Навчальні цілі

Після завершення цього уроку ви зможете:

- Застосовувати методики розроблення промптів, які покращують їхні результати.
- Створювати промпти з варіативними або детермінованими результатами.

## Розроблення промптів

Розроблення промптів — це процес створення промптів, які дають бажаний результат. Воно полягає не лише в написанні текстового промпту. Розроблення промптів — це не інженерна дисципліна, а радше набір методик, які можна застосовувати для отримання бажаного результату.

### Приклад промпту

Розгляньмо такий простий промпт:

> Склади 10 запитань із географії.

У цьому промпті ви фактично застосовуєте набір різних методик створення промптів.

Розберімо його.

- **Контекст**, ви вказуєте, що запитання мають бути про «географію».
- **Обмеження результату**, ви хочете отримати не більше ніж 10 запитань.

### Обмеження простих промптів

Ви можете отримати бажаний результат, а можете й ні. Запитання буде створено, але географія — велика тема, тож результат може не відповідати вашим очікуванням з таких причин:

- **Широка тема**, невідомо, чи йтиметься про країни, столиці, річки тощо.
- **Формат**, а що, якби ви хотіли, щоб запитання були оформлені певним чином?

Як бачите, під час створення промптів потрібно врахувати багато чинників.

Досі ми розглянули приклад простого промпту, але генеративний ШІ здатен на набагато більше й може допомагати людям у різних професіях і галузях. Тепер розгляньмо кілька базових методик.

### Методики створення промптів

Для початку потрібно зрозуміти, що створення промптів — це _емерджентна_ властивість LLM: це не вбудована в модель функція, а радше те, що ми відкриваємо, користуючись моделлю.

Існує кілька базових методик, які можна застосовувати для створення промптів для LLM. Розгляньмо їх.

- **Промптинг без прикладів**, це найпростіша форма промптингу. Це один промпт із запитом на відповідь від LLM, що ґрунтується виключно на даних її навчання.
- **Промптинг із кількома прикладами**, цей тип промптингу спрямовує LLM, надаючи один або кілька прикладів, на які вона може спиратися під час створення відповіді.
- **Ланцюжок міркувань**, цей тип промптингу пояснює LLM, як розбити задачу на кроки.
- **Згенеровані знання**, щоб покращити відповідь на промпт, можна додати до нього згенеровані факти або знання.
- **Від простого до складного**, як і в ланцюжку міркувань, ця методика передбачає розбиття задачі на низку кроків і послідовне виконання цих кроків.
- **Самовдосконалення**, ця методика полягає в критиці результату LLM із подальшим проханням його покращити.
- **Маєвтичний промптинг**. Тут потрібно переконатися, що відповідь LLM правильна, попросивши її пояснити різні частини відповіді. Це різновид самовдосконалення.

### Промптинг без прикладів

Цей стиль промптингу дуже простий і складається з одного промпту. Імовірно, саме його ви використовуєте, починаючи вивчати LLM. Ось приклад:

- Промпт: «Що таке алгебра?»
- Відповідь: «Алгебра — це розділ математики, що вивчає математичні символи та правила дій із ними».

### Промптинг із кількома прикладами

Цей стиль промптингу допомагає моделі, надаючи кілька прикладів разом із запитом. Він складається з одного промпту з додатковими даними, специфічними для завдання. Ось приклад:

- Промпт: «Напиши вірш у стилі Шекспіра. Ось кілька прикладів сонетів Шекспіра:
  Сонет 18: «Чи порівняти тебе з літнім днем? Ти гарніша й лагідніша...»
  Сонет 116: «Не станьмо на заваді шлюбові двох щирих душ. Любов — не любов, якщо вона змінюється, коли знаходить зміни...»
  Сонет 132: «Твої очі я люблю, і вони, зглянувшись на мене, знаючи, як твоє серце мучить мене зневагою...»
  А тепер напиши сонет про красу місяця».
- Відповідь: «На небі місяць ніжно мерехтить, сріблясте світло лагідно навкруг лягає...»

Приклади надають LLM контекст, формат або стиль бажаного результату. Вони допомагають моделі зрозуміти конкретне завдання й генерувати точніші та доречніші відповіді.

### Ланцюжок міркувань

Ланцюжок міркувань — дуже цікава методика, адже вона проводить LLM через низку кроків. Ідея полягає в тому, щоб дати LLM такі інструкції, аби вона зрозуміла, як щось зробити. Розгляньмо приклад із ланцюжком міркувань і без нього:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM відповідає 5, але це неправильно. Правильна відповідь — 1 яблуко, згідно з обчисленням (5 -3 -2 + 1 = 1).

Як же навчити LLM правильно це робити?

Спробуймо ланцюжок міркувань. Його застосування означає, що потрібно:

1. Надати LLM подібний приклад.
1. Показати обчислення та як виконати його правильно.
1. Надати початковий промпт.

Ось як це зробити:

- Промпт: «У Лізи було 7 яблук, вона викинула 1 яблуко, віддала 4 яблука Барту, а Барт повернув одне:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  У Аліси було 5 яблук, вона викинула 3 яблука, віддала 2 Бобу, а Боб повернув одне. Скільки яблук залишилося в Аліси?»
  Відповідь: 1

Зверніть увагу, що ми написали значно довший промпт із додатковим прикладом, обчисленням і початковим запитом — і отримали правильну відповідь: 1.

Як бачите, ланцюжок міркувань — дуже потужна методика.

### Згенеровані знання

Часто, створюючи промпт, ви захочете використати дані власної компанії. Частина промпту має містити дані компанії, а інша — власне запит, який вас цікавить.

Наприклад, якщо ви працюєте у сфері страхування, ваш промпт може мати такий вигляд:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Вище видно, як промпт створюється за допомогою шаблону. У шаблоні є низка змінних, позначених як `{{variable}}`, які буде замінено фактичними значеннями з API компанії.

Ось приклад того, як може виглядати промпт після заміни змінних даними вашої компанії:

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

Якщо передати цей промпт до LLM, вона згенерує відповідь приблизно такого вигляду:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Як бачите, модель також пропонує страхування життя, хоча не повинна цього робити. Це свідчить про потребу оптимізувати промпт і чіткіше вказати, що саме він може пропонувати. Після певних _спроб і помилок_, ми отримуємо такий промпт:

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

Зверніть увагу, що додавання слів _тип_ і _вартість_ а також використання ключового слова _обмежити_ допомагає LLM зрозуміти, чого ми хочемо.

Тепер ми отримуємо таку відповідь:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Цей приклад мав показати, що навіть коли ми використовуємо базову методику, як-от _згенеровані знання,_, у більшості випадків нам усе одно потрібно оптимізувати промпт, щоб отримати бажаний результат.

### Від простого до складного

Ідея промптингу від простого до складного полягає в тому, щоб розбити складну задачу на підзадачі. Так ви допомагаєте LLM зрозуміти, як «подолати» складнішу задачу. Гарним прикладом може бути наука про дані: можна попросити LLM розбити задачу, наприклад, так:

> Промпт: Як займатися наукою про дані за 5 кроків?

ШІ-помічник може відповісти так:

1. Зібрати дані
1. Очистити дані
1. Проаналізувати дані
1. Візуалізувати дані
1. Презентувати дані

### Самовдосконалення: критика результатів

Результатам генеративного ШІ та LLM не можна довіряти беззастережно — їх потрібно перевіряти. Зрештою, LLM лише пропонує найімовірніше продовження, а не обов’язково правильну відповідь. Тому варто попросити LLM покритикувати саму себе. Так ми переходимо до методики самовдосконалення.

Вона працює так:

1. Початковий промпт із проханням до LLM розв’язати задачу
1. LLM відповідає
1. Ви критикуєте відповідь і просите ШІ її покращити
1. LLM відповідає знову, цього разу враховуючи критику та пропонуючи знайдені нею рішення

Цей процес можна повторювати скільки завгодно разів.

Ось приклад застосування цієї методики:

> Промпт: «Створи веб-API на Python із маршрутами products і customers»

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

> Промпт: запропонуй 3 покращення наведеного вище коду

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

Як бачите, наведена вище відповідь ШІ покращує перший запропонований варіант коду завдяки критиці першої відповіді.

### Маєвтичний промптинг

Маєвтичний промптинг подібний до самовдосконалення, але більше зосереджений на проханні пояснити власну відповідь. Мета — зменшити суперечності в результатах LLM і забезпечити правильну відповідь. Робочий процес такий:

1. Попросіть LLM відповісти на запитання.
1. Для кожної частини відповіді попросіть LLM надати докладніше пояснення.
1. Якщо є суперечності, відкиньте суперечливі частини.

Повторюйте кроки 2 і 3, доки не розглянете всі частини й не будете задоволені відповіддю.

Ось приклад промпту:

> промпт: Як створити план реагування на кризу, щоб пом’якшити наслідки пандемії, за 5 кроків?
> відповідь LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Визначено 5 кроків, але чи можна перевірити, чи вони правильні? Попросімо LLM пояснити кожен крок:

> промпт: Поясни докладніше перший крок. Які ризики пандемії? Опиши їх детально.

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Тепер потрібно переконатися, що LLM має рацію, тож попросімо її докладніше пояснити перший ризик і перевіримо, чи узгоджується він із наведеною вище відповіддю:

> промпт: Який ризик під час пандемії найбільший і чому?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Які два найбільші ризики під час пандемії?

```text
The two biggest risks are loss of life and loss of business.
```

На цьому етапі LLM не суперечить сама собі й називає «життя» та «бізнес» двома найбільшими ризиками. Тепер можна перейти до наступного кроку й почуватися досить упевнено. Однак не слід сліпо довіряти LLM — результат завжди потрібно перевіряти.

## Варіювання результату

LLM за своєю природою є недетермінованими, тобто щоразу під час виконання того самого промпту ви отримуватимете різні результати. Наприклад, спробуйте такий промпт:

> «Згенеруй код для веб-API на Python»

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

Повторне виконання того самого промпту дає трохи іншу відповідь:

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

> То чи є варіативність результатів проблемою?

Це залежить від того, що ви намагаєтеся зробити. Якщо вам потрібна конкретна відповідь, це проблема. Якщо ж вас влаштовує варіативний результат, наприклад для запиту «Склади будь-які 3 запитання з географії», — проблеми немає.

### Варіювання результату за допомогою температури

Отже, ми вирішили обмежити результат, щоб зробити його передбачуванішим, тобто детермінованішим. Як цього досягти?

Температура — це значення від 0 до 1: 0 означає найбільш детермінований результат, а 1 — найбільш варіативний. Значення за замовчуванням — 0,7. Подивімося, що станеться, якщо двічі виконати той самий промпт із температурою 0,1:

> «Згенеруй код для веб-API на Python»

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

Повторне виконання промпту дає такий результат:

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

Ці два результати відрізняються лише трохи. Цього разу зробімо навпаки й установімо температуру 0,9:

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

а ось друга спроба зі значенням температури 0,9:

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

Як бачите, результати дуже різняться.

> Зверніть увагу: є й інші параметри, які можна змінювати, щоб варіювати результат, наприклад top-k, top-p, штраф за повторення, штраф за довжину та штраф за різноманітність, але вони виходять за межі цієї навчальної програми.

## Рекомендації

Існує багато практик, які можна застосовувати, щоб досягти бажаного результату. У міру того як ви дедалі частіше використовуватимете промпти, ви знайдете власний стиль.

Окрім розглянутих технік, під час створення промптів для LLM варто враховувати кілька корисних практик.

Ось кілька корисних практик, які варто врахувати:

- **Укажіть контекст**. Контекст має значення: що більше ви вкажете деталей, як-от галузь, тема тощо, то краще.
- Обмежте обсяг відповіді. Якщо вам потрібна певна кількість елементів або конкретна довжина, зазначте це.
- **Укажіть і що, і як**. Не забудьте зазначити і що саме ви хочете, і як це потрібно зробити. Наприклад: «Створи веб-API на Python із маршрутами products і customers та розділи його на 3 файли».
- **Використовуйте шаблони**. Часто вам потрібно буде доповнювати промпти даними вашої компанії. Для цього використовуйте шаблони. У шаблонах можуть бути змінні, які ви замінюєте фактичними даними.
- **Пишіть без помилок**. LLM може надати правильну відповідь, але якщо ви писатимете без помилок, відповідь буде кращою.

## Завдання

У корені репозиторію встановіть залежності для завдання Flask і еталонного розв’язання.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Запустіть початковий проєкт із кореня репозиторію.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ось приклад коду Python, який показує, як створити простий API за допомогою Flask:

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

Скористайтеся AI-помічником, як-от GitHub Copilot або ChatGPT, і застосуйте техніку «self-refine», щоб покращити код.

## Розв’язання

Спробуйте виконати завдання, додавши до коду відповідні промпти.

> [!TIP]
> Сформулюйте промпт із проханням покращити його. Радимо обмежити кількість покращень. Також можна попросити про покращення в певному аспекті, наприклад в архітектурі, продуктивності, безпеці тощо.

[Розв’язання](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Зупинивши початковий сервер, запустіть розв’язання в тому самому середовищі Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Перевірка знань

Навіщо використовувати промптинг із ланцюжком міркувань? Покажи мені 1 правильну й 2 неправильні відповіді.

1. Щоб навчити LLM розв’язувати задачу.
1. Б. Щоб навчити LLM знаходити помилки в коді.
1. В. Щоб дати LLM вказівку запропонувати різні розв’язання.

А: 1, адже ланцюжок міркувань допомагає показати LLM, як розв’язати задачу, надавши низку кроків, а також схожі задачі та способи їх розв’язання.

## 🚀 Випробування

У завданні ви щойно застосували техніку self-refine. Візьміть будь-яку створену вами програму й подумайте, які покращення хотіли б у неї внести. Тепер застосуйте техніку self-refine, щоб утілити запропоновані зміни. Як вам результат: він став кращим чи гіршим?

## Чудова робота! Продовжуйте навчання

Після завершення цього уроку перегляньте нашу [добірку матеріалів для вивчення генеративного ШІ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) щоб і далі поглиблювати свої знання про генеративний ШІ!

Перейдіть до уроку 6, де ми застосуємо знання з промпт-інжинірингу, створюючи [застосунки для генерації тексту](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->