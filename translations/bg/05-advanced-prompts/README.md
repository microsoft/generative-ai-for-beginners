# Създаване на усъвършенствани подкани

[![Създаване на усъвършенствани подкани](../../../translated_images/bg/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Нека обобщим наученото в предишната глава:

> Инженерингът на _подканите_ е процесът, чрез който **насочваме модела към по-релевантни отговори** като предоставяме по-полезни инструкции или контекст.

Съставянето на подкани включва и две стъпки: изграждане на подканата чрез предоставяне на подходящ контекст и _оптимизиране_, — постепенното подобряване на подканата.

Вече разбираме основите на съставянето на подкани, но трябва да навлезем по-дълбоко. В тази глава ще преминете от изпробване на различни подкани към разбиране защо една подканa е по-добра от друга. Ще научите как да съставяте подкани, като следвате някои основни техники, приложими към всеки LLM.

## Въведение

В тази глава ще разгледаме следните теми:

- Разширете знанията си за инженеринг на подканите, като прилагате различни техники към своите подкани.
- Настройване на подканите за получаване на разнообразни резултати.

## Цели на обучението

След като завършите този урок, ще можете да:

- Прилагате техники за инженеринг на подканите, които подобряват резултатите от тях.
- Съставяте подкани, които дават разнообразни или детерминистични резултати.

## Инженеринг на подканите

Инженерингът на подканите е процесът на създаване на подкани, които водят до желания резултат. Той не се изчерпва с написването на текстова подкана. Инженерингът на подканите не е инженерна дисциплина, а по-скоро набор от техники, които можете да прилагате, за да постигнете желания резултат.

### Пример за подкана

Да разгледаме една проста подкана:

> Състави 10 въпроса по география.

С тази подкана всъщност прилагате набор от различни техники за съставяне на подкани.

Нека я разгледаме по-подробно.

- **Контекст**, посочвате, че въпросите трябва да са по „география“.
- **Ограничаване на резултата**, искате не повече от 10 въпроса.

### Ограничения на простите подкани

Може да получите желания резултат, а може и да не го получите. Ще получите генерирани въпроси, но географията е обширна тема и може да не получите това, което искате, поради следните причини:

- **Широка тема**, не знаете дали въпросите ще са за държави, столици, реки и т.н.
- **Формат**, ами ако искате въпросите да бъдат форматирани по определен начин?

Както виждате, при съставянето на подкани трябва да се вземат предвид много неща.

Досега разгледахме пример с проста подкана, но генеративният ИИ може да направи много повече, за да помогне на хората в различни професии и индустрии. Нека разгледаме някои основни техники.

### Техники за съставяне на подкани

Първо трябва да разберем, че съставянето на подкани е _възникващо_ свойство на LLM, което означава, че не е функционалност, заложена в модела, а по-скоро нещо, което откриваме, докато го използваме.

Има някои основни техники, които можем да използваме, за да подаваме подкани към LLM. Нека ги разгледаме.

- **Подканване с нулев пример**, това е най-основната форма на подканване. Това е единична подкана, която изисква отговор от LLM, основаващ се единствено на данните, с които моделът е обучен.
- **Подканване с няколко примера**, при този вид подканване насочваме LLM, като му предоставяме един или повече примери, на които може да се опре при генерирането на отговора си.
- **Верига на мисълта**, при този вид подканване указваме на LLM как да раздели даден проблем на стъпки.
- **Генерирани знания**, за да подобрите отговора на дадена подкана, можете да добавите към нея генерирани факти или знания.
- **От простото към сложното**, подобно на веригата на мисълта, тази техника включва разделяне на проблема на поредица от стъпки и задаване на тези стъпки за изпълнение в правилния ред.
- **Самоусъвършенстване**, тази техника включва критика на резултата от LLM и последваща заявка той да бъде подобрен.
- **Майевтично подканване**. Тук целта е да се уверите, че отговорът на LLM е правилен, като го помолите да обясни различни части от него. Това е форма на самоусъвършенстване.

### Подканване с нулев пример

Този стил на подканване е много прост и се състои от една-единствена подкана. Вероятно именно тази техника използвате, докато започвате да се запознавате с LLM. Ето пример:

- Подкана: „Какво е алгебра?“
- Отговор: „Алгебрата е дял от математиката, който изучава математическите символи и правилата за преобразуването им.“

### Подканване с няколко примера

Този стил на подканване помага на модела, като предоставя няколко примера заедно със заявката. Състои се от една подкана с допълнителни данни, специфични за задачата. Ето пример:

- Подкана: „Напиши стихотворение в стил Шекспир. Ето няколко примера за сонети на Шекспир:
  Сонет 18: „Да те сравня ли с летен ден? По-нежен си и по-умерен...“
  Сонет 116: „Нека не срещат прегради съюзите на верни сърца. Любовта не е любов, щом се променя, когато промяна срещне...“
  Сонет 132: „Очите ти обичам — те, съжалявайки ме, знаят, че сърцето ти ме измъчва с презрение...“
  А сега напиши сонет за красотата на луната.“
- Отговор: „По небето луната нежно сияе, в сребриста светлина, която разлива своята благодат...“

Примерите осигуряват на LLM контекста, формата или стила на желания резултат. Те помагат на модела да разбере конкретната задача и да генерира по-точни и релевантни отговори.

### Верига на мисълта

Веригата на мисълта е много интересна техника, при която превеждаме LLM през поредица от стъпки. Идеята е да инструктираме LLM така, че да разбере как да направи нещо. Разгледайте следващия пример със и без верига на мисълта:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM отговаря с 5, което е неправилно. Правилният отговор е 1 ябълка, според изчислението (5 -3 -2 + 1 = 1).

Как тогава можем да научим LLM да прави това правилно?

Да опитаме с верига на мисълта. Прилагането на верига на мисълта означава:

1. Да дадем на LLM подобен пример.
1. Да покажем изчислението и как да го направим правилно.
1. Да предоставим първоначалната подкана.

Ето как:

- Подкана: „Лиса има 7 ябълки, изхвърля 1 ябълка, дава 4 ябълки на Барт, а Барт ѝ връща една:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Алис има 5 ябълки, изхвърля 3 ябълки, дава 2 на Боб, а Боб ѝ връща една. Колко ябълки има Алис?“
  Отговор: 1

Забележете, че пишем значително по-дълги подкани с друг пример и изчисление, след което задаваме първоначалната подкана и получаваме правилния отговор — 1.

Както виждате, веригата на мисълта е много мощна техника.

### Генерирани знания

Често, когато искате да съставите подкана, ще искате да използвате данните на собствената си компания. Една част от подканата трябва да идва от компанията, а другата — да бъде самата подкана, която ви интересува.

Например, ако работите в застрахователния бранш, подкана може да изглежда така:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

По-горе виждате как подканата е съставена с помощта на шаблон. В шаблона има няколко променливи, обозначени с `{{variable}}`, които ще бъдат заменени с действителни стойности от API на компанията.

Ето пример как може да изглежда подканата, след като променливите бъдат заменени със съдържание от вашата компания:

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

Изпълнението на тази подкана през LLM ще даде отговор като този:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Както виждате, той предлага и застраховка „Живот“, което не би трябвало да прави. Този резултат показва, че трябва да оптимизираме подканата и да я формулираме по-ясно по отношение на допустимите възможности. След известни _опити и грешки_, получаваме следната подкана:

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

Обърнете внимание как добавянето на _вид_ и _цена_ както и използването на ключовата дума _ограничи_ помага на LLM да разбере какво искаме.

Сега получаваме следния отговор:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Целта на този пример беше да покаже, че макар да използваме основна техника като _генерираните знания,_, в повечето случаи пак трябва да оптимизираме подканата, за да получим желания резултат.

### От простото към сложното

Идеята на подканването от простото към сложното е да разделим по-голям проблем на подпроблеми. Така помагаме на LLM да разбере как да „покори“ по-големия проблем. Добър пример е науката за данните, където можете да помолите LLM да раздели задачата по следния начин:

> Подкана: Как да се занимаваме с наука за данните в 5 стъпки?

Вашият ИИ асистент отговаря:

1. Съберете данни
1. Почистете данните
1. Анализирайте данните
1. Начертайте графики на данните
1. Представете данните

### Самоусъвършенстване: критика на резултатите

Не можете да се доверявате на резултатите от генеративния ИИ и LLM. Трябва да ги проверявате. В крайна сметка LLM просто ви показва какво е най-вероятно да бъде казано следващо, а не кое е вярно. Затова е добра идея да помолите LLM да се самокритикува, което ни води до техниката на самоусъвършенстване.

Тя работи по следния начин:

1. Първоначална подкана, с която молите LLM да реши даден проблем
1. LLM отговаря
1. Критикувате отговора и молите ИИ да го подобри
1. LLM отговаря отново, този път като взема предвид критиката и предлага намерените решения

Можете да повтаряте този процес колкото пъти пожелаете.

Ето пример за тази техника:

> Подкана: „Създай Python Web API с маршрути за продукти и клиенти“

Отговор на ИИ:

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

> Подкана: предложи 3 подобрения на горния код

Отговор на ИИ:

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

Както виждате, горният отговор на ИИ подобрява първоначално предложеното парче код благодарение на критиката към първия отговор.

### Майевтично подканване

Майевтичното подканване е техника, подобна на самоусъвършенстването, но при нея основно молим LLM да обясни себе си. Целта е да се намалят несъответствията в резултата на LLM и така да се гарантира, че ще стигне до правилния отговор. Работният процес е следният:

1. Помолете LLM да отговори на въпрос.
1. За всяка част от отговора помолете LLM да я обясни по-подробно.
1. Ако има несъответствия, отхвърлете несъответстващите части.

Повтаряйте стъпки 2 и 3, докато прегледате всички части и не останете доволни от отговора.

Ето пример за подкана:

> подкана: Как мога да създам план за действие при криза, за да смекча последиците от пандемия, в 5 стъпки?
> отговор на LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Посочени са 5 стъпки, но можем ли да установим дали са правилни? Нека помолим LLM да обясни всяка стъпка:

> подкана: Обясни по-подробно първата стъпка. Какви са рисковете при пандемия?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

На този етап искаме да сме сигурни, че LLM е прав, затова молим да обясни по-подробно първия риск и се надяваме обяснението да съответства на горния отговор:

> подкана: Кой е най-големият риск при пандемия и защо?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Кои са двата най-големи риска при пандемия?

```text
The two biggest risks are loss of life and loss of business.
```

На този етап LLM е последователен и посочва „живота“ и „бизнеса“ като двата основни риска. Сега можем да преминем към следващата стъпка с относителна увереност. Не бива обаче да се доверяваме сляпо на LLM — винаги трябва да проверяваме резултата.

## Променяйте разнообразието на резултата

LLM по природа са недетерминистични, което означава, че ще получавате различни резултати при всяко изпълнение на една и съща подкана. Опитайте например следната подкана:

> „Генерирай код за Python Web API“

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

Повторното изпълнение на същата подкана генерира малко по-различен отговор:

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

> Проблем ли е тогава разнообразието на резултатите?

Зависи какво се опитвате да постигнете. Ако искате конкретен отговор, това е проблем. Ако сте доволни от разнообразен резултат, например „Генерирай произволни 3 въпроса по география“, проблем няма.

### Използване на температурата за промяна на разнообразието на резултата

Добре, решихме, че искаме да ограничим резултата, за да е по-предвидим, тоест по-детерминистичен. Как да го направим?

Температурата е стойност между 0 и 1, където 0 е най-детерминистичната, а 1 — най-разнообразната. Стойността по подразбиране е 0,7. Нека видим какво ще се случи при две изпълнения на една и съща подкана с температура 0,1:

> „Генерирай код за Python Web API“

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

Повторното изпълнение на подканата дава следния резултат:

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

Между тези два резултата има само малка разлика. Нека този път направим обратното и зададем температура 0,9:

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

а вторият опит със стойност на температурата 0,9:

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

Както виждате, резултатите са изключително разнообразни.

> Имайте предвид, че има и други параметри, които можете да променяте, за да разнообразите резултата, например top-k, top-p, repetition penalty, length penalty и diversity penalty, но те са извън обхвата на тази учебна програма.

## Добри практики

Има много практики, които можете да приложите, за да се опитате да получите желаното. Ще откриете своя собствен стил, докато все повече използвате промптове.

Освен техниките, които разгледахме, има и някои добри практики, които е добре да имате предвид, когато създавате промптове за LLM.

Ето някои добри практики, които е добре да имате предвид:

- **Посочвайте контекста**. Контекстът е важен. Колкото повече подробности посочите, например за областта, темата и т.н., толкова по-добре.
- Ограничете изхода. Ако искате определен брой елементи или конкретна дължина, посочете го.
- **Посочвайте и какво, и как**. Не забравяйте да посочите както какво искате, така и как искате да бъде направено. Например: „Създай уеб API на Python с маршрути за продукти и клиенти и го раздели в 3 файла“.
- **Използвайте шаблони**. Често ще искате да обогатите промптовете си с данни от вашата компания. Използвайте шаблони за тази цел. Шаблоните могат да съдържат променливи, които заменяте с реални данни.
- **Пишете правилно**. LLM може да ви даде правилен отговор, но ако пишете правилно, ще получите по-добър отговор.

## Задание

От основната директория на хранилището инсталирайте зависимостите за заданието във Flask и примерното решение.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Стартирайте началния вариант от основната директория на хранилището.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ето код на Python, който показва как да създадете прост API с Flask:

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

Използвайте AI асистент като GitHub Copilot или ChatGPT и приложете техниката „self-refine“, за да подобрите кода.

## Решение

Опитайте да решите заданието, като добавите подходящи промптове към кода.

> [!TIP]
> Формулирайте промпт, с който да поискате подобрение. Добре е да ограничите броя на подобренията. Можете също така да поискате подобрение в конкретен аспект, например архитектура, производителност, сигурност и т.н.

[Решение](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

След като спрете началния сървър, стартирайте решението в същата среда на Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Проверка на знанията

Защо бих използвал промпт с верига от разсъждения? Покажи ми 1 правилен и 2 неправилни отговора.

1. За да науча LLM как да решава задача.
1. Б, За да науча LLM да открива грешки в кода.
1. В, За да инструктирам LLM да предложи различни решения.

А: 1, защото веригата от разсъждения показва на LLM как да реши задача, като му предоставя поредица от стъпки, както и подобни задачи и начините, по които са били решени.

## 🚀 Предизвикателство

Току-що използвахте техниката self-refine в заданието. Изберете която и да е програма, която сте създали, и помислете какви подобрения бихте искали да приложите. След това използвайте техниката self-refine, за да приложите предложените промени. Как ви се стори резултатът — по-добър или по-лош?

## Чудесна работа! Продължете обучението си

След като завършите този урок, разгледайте нашата [колекция за обучение по генеративен AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , за да продължите да задълбочавате знанията си за генеративния AI!

Преминете към урок 6, където ще приложим знанията си за инженерство на промптове, като [създаваме приложения за генериране на текст](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->