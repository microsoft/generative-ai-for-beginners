# Създаване на напреднали заявки

[![Създаване на напреднали заявки](../../../translated_images/bg/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Нека обобщим някои уроци от предходната глава:

> Заявка _инженерство_ е процесът, чрез който **водим модела към по-релевантни отговори** чрез предоставяне на по-полезни инструкции или контекст.

Съществуват и две стъпки за писането на заявки: създаване на заявката чрез предоставяне на релевантен контекст и _оптимизация_, как постепенно да подобряваме заявката.

Към този момент имаме базово разбиране за това как да пишем заявки, но трябва да отидем по-надълбоко. В тази глава ще преминете от опити с различни заявки към разбиране защо една заявка е по-добра от друга. Ще научите как да структурирате заявки, следвайки някои базови техники, които могат да се приложат към всеки LLM.

## Въведение

В тази глава ще покрием следните теми:

- Разширете знанията си за инженерство на заявки, като прилагате различни техники върху вашите заявки.
- Конфигуриране на вашите заявки за вариране на изхода.

## Цели на обучението

След завършване на този урок, ще можете да:

- Прилагате техники на инженерство на заявки, които подобряват резултата от вашите заявки.
- Извършвате заявки, които са или варирани, или детерминистични.

## Инженерство на заявки

Инженерството на заявки е процесът на създаване на заявки, които ще произвеждат желания резултат. Инженерството на заявки не е само писане на текстова заявка. То не е инженерна дисциплина, а по-скоро набор от техники, които можете да приложите, за да получите желания резултат.

### Пример на заявка

Нека вземем базова заявка като тази:

> Създай 10 въпроса по география.

В тази заявка всъщност прилагате няколко различни техники за заявки.

Нека разгледаме по-подробно.

- **Контекст**, вие уточнявате, че трябва да бъде за „география“.
- **Ограничаване на изхода**, искате не повече от 10 въпроса.

### Ограничения на простите заявки

Може да получите желания резултат или да не го получите. Ще ви се генерират въпросите, но географията е широка тема и може да не получите точно това, което искате, поради следните причини:

- **Голяма тема**, не знаете дали ще бъде за страни, столици, реки и др.
- **Формат**, какво ако искате въпросите да са форматирани по определен начин?

Както виждате, има много неща за разглеждане при създаване на заявки.

До момента видяхме прост пример за заявка, но генеративните AI са способни на много повече, за да помагат на хора в различни роли и индустрии. Нека след това разгледаме някои базови техники.

### Техники за заявки

Първо, трябва да разберем, че заявяването е _емергентно_ свойство на LLM, което означава, че това не е функция вградената в модела, а нещо, което откриваме, когато използваме модела.

Има някои базови техники, които можем да използваме за заявяване към LLM. Нека ги разгледаме.

- **Zero-shot (без пример)**, това е най-простата форма на заявяване. Една единствена заявка, изискваща отговор от LLM само на базата на обучителните му данни.
- **Few-shot (с малко примери)**, този тип заявяване насочва LLM, като предоставя 1 или повече примера, на които да се осланя при генериране на отговора си.
- **Chain-of-thought (мисловна последователност)**, този тип заявка указва на LLM как да разбие даден проблем на стъпки.
- **Генерирани знания**, за да подобрите отговора на заявката, можете да предоставите допълнително генерирани факти или знания.
- **От най-малко към най-много**, като chain-of-thought, тази техника е за разбиване на проблема на поредица от стъпки и след това да поиска изпълнението им по ред.
- **Самоусъвършенстване**, тази техника е за критика на изхода на LLM и последващо искане за подобрение.
- **Майевтична заявка**. Тук искате да сте сигурни, че отговорът на LLM е правилен, и го питате да обясни различни части на отговора. Това е форма на самоусъвършенстване.

### Zero-shot (без пример)

Този начин на заявяване е много прост, състои се от една единствена заявка. Тази техника вероятно използвате, когато започвате да учите за LLM. Ето един пример:

- Заявка: "Какво е алгебра?"
- Отговор: "Алгебрата е клон на математиката, който изучава математически символи и правилата за манипулирането им."

### Few-shot (с малко примери)

Този начин на заявяване помага на модела, като предоставя няколко примера заедно с изискването. Състои се от една заявка с допълнителни данни, специфични за задачата. Ето пример:

- Заявка: "Напиши поема в стил Шекспир. Ето няколко примера на шекспирови сонети.:
  Сонет 18: 'Да те сравня с летен ден? Ти си по-красив и по-сдържан...'
  Сонет 116: 'Да не допуснем пречки на съюза на истински души. Любовта не е любов, когото се промени...'
  Сонет 132: 'Обичам твоите очи и те, като съжаляват за мен, знаят как сърцето те мъчи с пренебрежение,...'
  Сега напиши сонет за красотата на луната."
- Отговор: "По небето, луната нежно блести, В сребристата светлина, която разпръсква меката си благодат,..."

Примерите предоставят на LLM контекста, формата или стила на желания изход. Те помагат на модела да разбере конкретната задача и да генерира по-точни и релевантни отговори.

### Chain-of-thought (мисловна последователност)

Chain-of-thought е много интересна техника, тъй като е за провеждане на LLM през серия от стъпки. Идеята е да инструктирате LLM така, че да разбере как да направи нещо. Разгледайте следния пример, с и без chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM отговаря с 5, което е грешно. Правилният отговор е 1 ябълка, според изчислението (5 -3 -2 + 1 = 1).

Как можем да научим LLM да го направи правилно?

Нека опитаме chain-of-thought. Прилагането на chain-of-thought означава:

1. Дайте на LLM подобен пример.
1. Покажете изчислението и как да се изчисли правилно.
1. Предоставете оригиналната заявка.

Ето как:

- Заявка: "Лиса има 7 ябълки, хвърля 1 ябълка, дава 4 на Барт и Барт връща една:  
  7 -1 = 6  
  6 -4 = 2  
  2 +1 = 3  
  Алиса има 5 ябълки, хвърля 3, дава 2 на Боб и Боб връща една, колко ябълки има Алиса?"  
  Отговор: 1

Забележете как създаваме значително по-дълги заявки с друг пример, изчисление и след това оригиналната заявка и стигаме до правилния отговор 1.

Както виждате, chain-of-thought е много мощна техника.

### Генерирани знания

Често, когато искате да създадете заявка, искате да го направите, използвайки собствените данни на вашата фирма. Искате една част от заявката да е от фирмата, а другата част да е самата заявка, която ви интересува.

Например, това може да изглежда така, ако сте в застрахователния бизнес:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

По-горе виждате как заявката е създадена с помощта на шаблон. В шаблона има редица променливи, отбелязани с `{{variable}}`, които ще бъдат заменени с реални стойности от фирмен API.

Ето пример как би могла да изглежда заявката, след като променливите са заменени със съдържание от вашата фирма:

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

Изпращането на тази заявка към LLM ще произведе отговор като този:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Както виждате, тя предлага и Жизненозастраховка, което не би трябвало да прави. Този резултат показва, че трябва да оптимизираме заявката, като я направим по-ясна за това, какво може да бъде разрешено. След няколко _опит и грешка_ пристигаме до следната заявка:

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

Забележете как добавянето на _тип_ и _цена_ и използването на ключовата дума _ограничаване_ помагат на LLM да разбере какво искаме.

Сега получаваме следния отговор:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Посоката на този пример беше да покаже, че макар да използваме базова техника като _генерирани знания_, в повечето случаи все пак трябва да оптимизираме заявката, за да получим желания резултат.

### От най-малко към най-много

Идеята на тази техника е да разбие по-голям проблем на подпроблеми. По този начин помагате да водите LLM как да „превземе“ по-големия проблем. Един добър пример може да е за дата сайънс, където можете да помолите LLM да раздели проблема по следния начин:

> Заявка: Как да извърша дата сайънс в 5 стъпки?

Помощникът с AI отговаря с:

1. Събиране на данни
1. Почистване на данни
1. Анализиране на данни
1. Графично представяне на данни
1. Презентиране на данни

### Самоусъвършенстване, критика на резултатите

С генеративните AI и LLM не можете да се доверите безусловно на изхода. Трябва да го проверите. В крайна сметка, LLM просто ви представя следващото най-вероятно нещо за казване, а не това, което е вярно. Затова е добра идея да помолите LLM да критикува себе си, което ни води до техниката самоусъвършенстване.

Как работи: следвайте следните стъпки:

1. Първоначална заявка, която иска от LLM да реши проблем
1. LLM отговаря
1. Вие критикувате отговора и искате AI да го подобри
1. LLM отговаря отново, този път като взема предвид критиката и предлага решения, които е предложил

Можете да повтаряте този процес колкото пъти искате.

Ето пример, използвайки тази техника:

> Заявка: "Създай Python Web API с маршрути за продукти и клиенти"

Отговор на AI:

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

> Заявка: предложи 3 подобрения на горния код

Отговор на AI:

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

Както виждате, горният отговор на AI подобрява първия предложен код благодарение на критиката на първия отговор.

### Майевтична заявка

Майевтичната заявка е техника, подобна на самоусъвършенстване, но по-скоро е въпрос на това да накараш LLM да се обясни. Целта е да се намалят несъответствията в изхода на LLM и така да се гарантира, че стига до правилния отговор. Работният поток е:

1. Помолете LLM да отговори на въпрос
1. За всяка част от отговора, помолете LLM да го обясни по-подробно.
1. Ако има несъответствия, отхвърлете частите, които са противоречиви.

Повтаряйте 2 и 3, докато преминете през всички части и сте доволни от отговора.

Ето примерна заявка:

> заявка: Как мога да създам кризисен план за справяне с пандемия в 5 стъпки?
> Отговор на LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Определени са 5 стъпки, но можем ли да преценим дали това е вярно? Нека попитаме LLM да обясни всяка стъпка:

> заявка: Обясни първата стъпка по-подробно, какви са рисковете подробно при пандемия?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

В този момент искаме да сме сигурни, че LLM е правилен, затова го питаме да обясни първия риск в повече детайли и се надяваме, че е в съгласие с горния отговор:

> заявка: При пандемия, кой е най-големият риск и защо?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Кои са двата най-големи риска при пандемия?

```text
The two biggest risks are loss of life and loss of business.
```

В този момент LLM е консистентен и посочва "живота" и "бизнеса" като двата най-големи риска. Сега можем да продължим към следващата стъпка и да се чувстваме сравнително уверени. Все пак, не бива да се доверяваме на LLM сляпо, винаги трябва да проверяваме изхода.

## Варирайте вашия изход

LLM по своя характер са недетерминистични, което означава, че получавате различни резултати всеки път, когато стартирате една и съща заявка. Опитайте следната заявка, например:

> "Генерирай код за Python Web API"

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

Стартирането на същата заявка отново генерира малко различен отговор:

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

> Така че, варираният изход проблем ли е?

Зависи какво се опитвате да направите. Ако искате конкретен отговор, тогава е проблем. Ако сте съгласни с вариран изход като „Генерирай произволни 3 въпроса по география“, тогава не е проблем.

### Използване на „температура“ за вариране на изхода

Добре, решихме да ограничим изхода, за да бъде по-предсказуем, т.е. по-детерминистичен. Как го правим?

Температурата е стойност между 0 и 1, където 0 е най-детерминистичната, а 1 - най-варираната. По подразбиране е 0.7. Нека видим какво става с две стартирания на една и съща заявка при температура 0.1:

> "Генерирай код за Python Web API"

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

Стартирането на заявката отново ни дава този изход:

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

Има само малка разлика между тези два изхода. Сега направете обратното, задайте температурата на 0.9:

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

и вторият опит при 0.9 като стойност на температурата:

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

Както виждате, резултатите са много различни.

> Забележка, има още параметри, които можете да променяте за вариране на изхода, като top-k, top-p, наказание за повторение, наказание за дължина и наказание за разнообразие, но те са извън обхвата на този курс.

## Добри практики

Има много практики, които можете да приложите, за да получите това, което искате. Ще намерите свой собствен стил, докато използвате подсказване все повече и повече.

Освен техниките, които разгледахме, има някои добри практики, които трябва да вземете предвид при подсказване на LLM.

Ето някои добри практики, които да имате предвид:

- **Посочете контекст**. Контекстът е важен, колкото повече можете да уточните като домейн, тема и т.н., толкова по-добре.
- Ограничете изхода. Ако искате конкретен брой елементи или конкретна дължина, уточнете го.
- **Посочете както какво, така и как**. Не забравяйте да споменете какво искате и как го искате, например "Създайте Python Web API с маршрути продукти и клиенти, разделете го на 3 файла".
- **Използвайте шаблони**. Често ще искате да обогатите вашите подсказки с данни от вашата компания. Използвайте шаблони за това. Шаблоните могат да съдържат променливи, които заменяте с реални данни.
- **Правилно изписване**. LLM може да ви даде правилен отговор, но ако пишете правилно, ще получите по-добър отговор.

## Задача

От корена на хранилището инсталирайте зависимостите за задачата Flask и референтното решение.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Стартирайте стартера от корена на хранилището.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ето код на Python, показващ как да изградите прост API с използване на Flask:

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

Използвайте AI асистент като GitHub Copilot или ChatGPT и приложете техниката "self-refine", за да подобрите кода.

## Решение

Моля, опитайте се да решите задачата, като добавите подходящи подсказки към кода.

> [!TIP]
> Формулирайте подсказка за подобрение, добре е да ограничите колко подобрения да има. Можете също така да поискате да се подобри по определен начин, например архитектура, производителност, сигурност и др.

[Решение](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

След като спрете стартовия сървър, стартирайте решението със същата Python среда.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Проверка на знанията

Защо бих използвал подсказване с верига на мисълта? Покажете ми 1 правилен отговор и 2 неправилни отговора.

1. За да науча LLM как да решава проблем.
1. B, За да науча LLM да намира грешки в кода.
1. C, За да инструктирам LLM да предложи различни решения.

A: 1, защото верига на мисълта означава да покажеш на LLM как да реши проблем чрез предоставяне на серия от стъпки и подобни проблеми и как са били решени.

## 🚀 Предизвикателство

Току-що използвахте техниката self-refine в задачата. Вземете всяка програма, която сте изградили, и обмислете какви подобрения бихте искали да приложите върху нея. Сега използвайте техниката self-refine, за да приложите предложените промени. Как смятате, резултатът е по-добър или по-лош?

## Отлична работа! Продължете Вашето обучение

След като завършите този урок, разгледайте нашата [колекция за обучение по Генеративен AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), за да продължите да развивате знанията си по Генеративен AI!

Отправете се към Урок 6, където ще приложим знанията си по Подсказвачно инженерство, като [създаваме приложения за генериране на текст](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->