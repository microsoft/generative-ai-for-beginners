# Создание продвинутых промптов

[![Создание продвинутых промптов](../../../translated_images/ru/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Давайте вспомним некоторые выводы из предыдущей главы:

> Промпт _-инжиниринг_ — это процесс, с помощью которого мы **направляем модель к более релевантным ответам** предоставляя более полезные инструкции или контекст.

Есть также два этапа написания промптов: составление промпта с предоставлением релевантного контекста и _оптимизация_, — постепенное улучшение промпта.

На этом этапе мы уже имеем базовое представление о том, как писать промпты, но нам нужно разобраться глубже. В этой главе вы перейдёте от экспериментов с разными промптами к пониманию того, почему один промпт лучше другого. Вы научитесь составлять промпты, применяя несколько базовых техник, которые подходят для любых LLM.

## Введение

В этой главе мы рассмотрим следующие темы:

- Расширьте свои знания о промпт-инжиниринге, применяя к промптам различные техники.
- Настройка промптов для получения различных результатов.

## Цели обучения

После завершения этого урока вы сможете:

- Применять техники промпт-инжиниринга, улучшающие результаты работы промптов.
- Создавать промпты, дающие различные или детерминированные результаты.

## Промпт-инжиниринг

Промпт-инжиниринг — это процесс создания промптов, которые дают желаемый результат. Он не ограничивается простым написанием текста промпта. Промпт-инжиниринг — это не инженерная дисциплина, а скорее набор техник, которые можно применять для получения желаемого результата.

### Пример промпта

Возьмём простой промпт:

> Составь 10 вопросов по географии.

В этом промпте вы фактически применяете несколько разных техник промпт-инжиниринга.

Давайте разберём его.

- **Контекст**, вы указываете, что вопросы должны быть о «географии».
- **Ограничение результата**, вы хотите получить не более 10 вопросов.

### Ограничения простых промптов

Результат может быть как желаемым, так и нет. Вопросы будут сгенерированы, но география — обширная тема, поэтому результат может оказаться не таким, как вы хотите, по следующим причинам:

- **Обширная тема**, неизвестно, будут ли вопросы о странах, столицах, реках и так далее.
- **Формат**, а что, если вы хотите, чтобы вопросы были оформлены определённым образом?

Как видите, при создании промптов нужно учитывать многое.

До сих пор мы рассмотрели простой пример промпта, но генеративный ИИ способен на гораздо большее и может помогать людям в самых разных профессиях и отраслях. Далее рассмотрим несколько базовых техник.

### Техники промптинга

Прежде всего нужно понять, что промптинг — это _эмерджентное_ свойство LLM: оно не встроено в модель, а скорее обнаруживается в процессе её использования.

Существует несколько базовых техник, которые можно использовать для создания промптов для LLM. Давайте рассмотрим их.

- **Промптинг с нулевым примером**, это самая простая форма промптинга. Это один промпт, который запрашивает ответ у LLM, опираясь исключительно на обучающие данные модели.
- **Промптинг с несколькими примерами**, этот вид промптинга помогает направлять LLM, предоставляя ей один или несколько примеров, на которые она может опереться при формировании ответа.
- **Цепочка рассуждений**, этот вид промптинга указывает LLM, как разбить задачу на этапы.
- **Генерация знаний**, чтобы улучшить результат промпта, можно дополнительно предоставить в нём сгенерированные факты или знания.
- **От простого к сложному**, как и цепочка рассуждений, эта техника предполагает разбиение задачи на ряд этапов с последующим выполнением этих этапов по порядку.
- **Самокоррекция**, эта техника заключается в критической оценке результата LLM с последующей просьбой улучшить его.
- **Майевтический промптинг**. В этом случае нужно убедиться, что ответ LLM верен, попросив её объяснить различные его части. Это разновидность самокоррекции.

### Промптинг с нулевым примером

Этот стиль промптинга очень прост: он состоит из одного промпта. Вероятно, именно эту технику вы используете, когда только начинаете знакомиться с LLM. Вот пример:

- Промпт: «Что такое алгебра?»
- Ответ: «Алгебра — это раздел математики, изучающий математические символы и правила преобразования этих символов».

### Промптинг с несколькими примерами

Этот стиль промптинга помогает модели, предоставляя ей несколько примеров вместе с запросом. Он состоит из одного промпта с дополнительными данными, относящимися к задаче. Вот пример:

- Промпт: «Напиши стихотворение в стиле Шекспира. Вот несколько примеров сонетов Шекспира:
  Сонет 18: „Сравнить ли мне тебя с летним днём? Ты так нежна, умеренна и краше…“
  Сонет 116: „Пусть не чинят преград соединенью душ, чья верность истинна. Любовь — не любовь, коль изменяется, когда находит перемену…“
  Сонет 132: „Твои глаза люблю, и им, жалеющим меня, известно, что твоё презренье мучит сердце…“
  А теперь напиши сонет о красоте луны».
- Ответ: «На небосклоне мягко светит луна, серебряным светом нежно всё озаряя…»

Примеры дают LLM контекст, формат или стиль желаемого результата. Они помогают модели понять конкретную задачу и генерировать более точные и релевантные ответы.

### Цепочка рассуждений

Цепочка рассуждений — очень интересная техника: она проводит LLM через последовательность этапов. Идея в том, чтобы дать LLM такие инструкции, которые помогут ей понять, как выполнить задачу. Рассмотрим следующий пример — с цепочкой рассуждений и без неё:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM отвечает 5, что неверно. Правильный ответ — 1 яблоко, как показывает вычисление (5 -3 -2 + 1 = 1).

Как же научить LLM выполнять это правильно?

Попробуем использовать цепочку рассуждений. Для этого нужно:

1. Предоставить LLM похожий пример.
1. Показать вычисление и объяснить, как выполнить его правильно.
1. Предоставить исходный промпт.

Вот как это сделать:

- Промпт: «У Лизы было 7 яблок. Она выбросила 1 яблоко, отдала 4 яблока Барту, а Барт вернул одно:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  У Алисы было 5 яблок. Она выбросила 3 яблока, отдала 2 Бобу, а Боб вернул одно. Сколько яблок осталось у Алисы?»
  Ответ: 1

Обратите внимание, что мы составили значительно более длинный промпт: добавили пример, вычисление, а затем исходный промпт — и получили правильный ответ: 1.

Как видите, цепочка рассуждений — очень мощная техника.

### Генерация знаний

Часто при составлении промпта вы захотите использовать данные собственной компании. Часть промпта будет содержать информацию компании, а другая часть — собственно интересующий вас запрос.

Например, если вы работаете в сфере страхования, промпт может выглядеть так:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Выше показано, как промпт составляется с помощью шаблона. В шаблоне есть несколько переменных, обозначенных как `{{variable}}`, которые будут заменены фактическими значениями из API компании.

Вот пример того, как может выглядеть промпт после замены переменных содержимым из данных вашей компании:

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

При обработке этого промпта с помощью LLM получится примерно такой ответ:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Как видите, модель также предлагает страхование жизни, чего делать не должна. Этот результат показывает, что нужно оптимизировать промпт и яснее указать, что допустимо. После нескольких попыток _методом проб и ошибок_, мы получаем следующий промпт:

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

Обратите внимание, что добавление слов _тип_ и _стоимость_ а также использование ключевого слова _ограничить_ помогают LLM понять, чего мы хотим.

Теперь получаем следующий ответ:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Этот пример показывает, что даже при использовании такой базовой техники, как _генерация знаний,_, в большинстве случаев нам всё равно нужно оптимизировать промпт, чтобы получить желаемый результат.

### От простого к сложному

Идея промптинга «от простого к сложному» заключается в том, чтобы разбить большую задачу на подзадачи. Так вы поможете LLM понять, как «покорить» большую задачу. Хороший пример — наука о данных: можно попросить LLM разбить задачу следующим образом:

> Промпт: как заниматься наукой о данных за 5 шагов?

ИИ-помощник может ответить так:

1. Собрать данные
1. Очистить данные
1. Проанализировать данные
1. Построить графики
1. Представить данные

### Самокоррекция: критическая оценка результатов

Результат генеративного ИИ и LLM нельзя принимать на веру — его нужно проверять. Ведь LLM лишь выдаёт наиболее вероятное продолжение, а не обязательно правильный ответ. Поэтому полезно попросить LLM критически оценить собственный ответ. Это подводит нас к технике самокоррекции.

Она работает следующим образом:

1. Сначала попросите LLM решить задачу.
1. LLM отвечает.
1. Вы критикуете ответ и просите ИИ улучшить его.
1. LLM отвечает снова, на этот раз учитывая критику и предлагая найденные решения.

Этот процесс можно повторять сколько угодно раз.

Вот пример использования этой техники:

> Промпт: «Создай веб-API на Python с маршрутами products и customers»

Ответ ИИ:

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

> Промпт: предложи 3 улучшения приведённого выше кода

Ответ ИИ:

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

Как видите, приведённый выше ответ ИИ улучшает код из первого предложения благодаря критической оценке первоначального ответа.

### Майевтический промптинг

Майевтический промптинг похож на самокоррекцию, но в большей степени заключается в просьбе к LLM объяснить свои ответы. Цель — уменьшить несогласованность в результатах LLM и убедиться, что она пришла к правильному ответу. Рабочий процесс выглядит так:

1. Попросите LLM ответить на вопрос.
1. Для каждой части ответа попросите LLM дать более подробное объяснение.
1. Если есть несогласованные части, отбросьте их.

Повторяйте шаги 2 и 3, пока не рассмотрите все части и не будете удовлетворены ответом.

Вот пример промпта:

> Промпт: как составить план действий для смягчения последствий пандемии за 5 шагов?
> Ответ LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Она определила 5 шагов, но можно ли считать их правильными? Попросим LLM объяснить каждый шаг:

> Промпт: подробнее объясни первый шаг. Какие риски связаны с пандемией?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Теперь нужно убедиться, что LLM права, поэтому попросим её подробнее объяснить первый риск и проверим, согласуется ли объяснение с ответом выше:

> Промпт: какой риск пандемии самый серьёзный и почему?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Каковы два самых серьёзных риска во время пандемии?

```text
The two biggest risks are loss of life and loss of business.
```

На этом этапе ответы LLM согласуются между собой: в качестве двух главных рисков она упоминает «жизнь» и «бизнес». Теперь можно перейти к следующему шагу с достаточной уверенностью. Однако не стоит слепо доверять LLM — результат всегда нужно проверять.

## Вариативность результатов

LLM по своей природе недетерминированы, то есть при каждом запуске одного и того же промпта вы будете получать разные результаты. Например, попробуйте следующий промпт:

> «Сгенерируй код для веб-API на Python»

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

Повторный запуск того же промпта даёт немного другой результат:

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

> Так является ли вариативность результатов проблемой?

Это зависит от вашей задачи. Если вам нужен конкретный ответ, то это проблема. Если вас устраивает вариативный результат, например «Составь любые 3 вопроса по географии», то проблемы нет.

### Использование параметра temperature для вариативности результатов

Итак, мы решили ограничить вариативность результатов, чтобы они были более предсказуемыми, то есть детерминированными. Как это сделать?

Temperature — это значение от 0 до 1: при 0 результат наиболее детерминированный, а при 1 — наиболее вариативный. Значение по умолчанию — 0,7. Посмотрим, что получится при двух запусках одного и того же промпта со значением temperature 0,1:

> «Сгенерируй код для веб-API на Python»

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

Повторный запуск промпта даёт такой результат:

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

Эти два результата отличаются лишь немного. Теперь поступим наоборот и установим temperature равным 0,9:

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

а вот вторая попытка со значением temperature 0,9:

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

Как видите, результаты получились совершенно разными.

> Обратите внимание: существуют и другие параметры, влияющие на вариативность результатов, например top-k, top-p, штраф за повторы, штраф за длину и штраф за разнообразие, но они выходят за рамки этой программы обучения.

## Рекомендации

Вы можете применять множество практик, чтобы добиваться желаемого. По мере того как вы будете чаще писать промпты, вы выработаете собственный стиль.

Помимо рассмотренных техник, при составлении промптов для LLM стоит учитывать несколько полезных рекомендаций.

Вот несколько полезных рекомендаций:

- **Указывайте контекст**. Контекст важен: чем точнее вы укажете область, тему и другие детали, тем лучше.
- Ограничивайте объём ответа. Если вам нужно определённое количество пунктов или текст заданной длины, укажите это.
- **Указывайте и что, и как**. Не забудьте указать и что именно вы хотите получить, и каким образом, например: «Создай веб-API на Python с маршрутами products и customers и раздели его на 3 файла».
- **Используйте шаблоны**. Часто в промпты нужно добавлять данные вашей компании. Для этого используйте шаблоны. В шаблонах могут быть переменные, которые вы заменяете фактическими данными.
- **Пишите без ошибок**. LLM может дать правильный ответ, но если вы будете писать без ошибок, ответ будет лучше.

## Задание

В корне репозитория установите зависимости для задания на Flask и эталонного решения.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Запустите стартовый проект из корня репозитория.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Вот пример кода на Python, показывающий, как создать простой API с помощью Flask:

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

Используйте ИИ-ассистента, например GitHub Copilot или ChatGPT, и примените технику «self-refine», чтобы улучшить код.

## Решение

Попробуйте выполнить задание, добавив в код подходящие промпты.

> [!TIP]
> Составьте промпт с просьбой улучшить результат; полезно указать, сколько улучшений нужно внести. Также можно попросить улучшить что-то конкретное, например архитектуру, производительность или безопасность.

[Решение](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Остановив стартовый сервер, запустите решение в той же среде Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Проверьте знания

Зачем использовать промпты с цепочкой рассуждений? Покажите один правильный и два неправильных ответа.

1. Чтобы научить LLM решать задачу.
1. B. Чтобы научить LLM находить ошибки в коде.
1. C. Чтобы указать LLM придумать разные решения.

A: 1, потому что цепочка рассуждений показывает LLM, как решить задачу, предоставляя последовательность шагов, а также похожие задачи и способы их решения.

## 🚀 Задание повышенной сложности

В задании вы применили технику self-refine. Возьмите любую созданную вами программу и подумайте, какие улучшения хотели бы внести. Теперь примените предложенные изменения с помощью техники self-refine. Как вам результат — стал лучше или хуже?

## Отличная работа! Продолжайте обучение

Завершив этот урок, ознакомьтесь с нашей [подборкой материалов по генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) чтобы продолжить углублять свои знания в области генеративного ИИ!

Перейдите к уроку 6, где мы применим наши знания о разработке промптов, создавая [приложения для генерации текста](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->