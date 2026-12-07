# Создание продвинутых промптов

[![Создание продвинутых промптов](../../../translated_images/ru/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Давайте вспомним некоторые выводы из предыдущей главы:

> _Инжиниринг_ промптов — это процесс, с помощью которого мы **направляем модель к более релевантным ответам**, предоставляя более полезные инструкции или контекст.

При написании промптов есть два этапа: составление промпта с предоставлением релевантного контекста и _оптимизация_ — постепенное улучшение промпта.

Теперь мы имеем некоторое базовое представление о том, как писать промпты, но нам нужно углубить знания. В этой главе вы перейдёте от экспериментов с различными промптами к пониманию того, почему один промпт лучше другого. Вы узнаете, как составлять промпты, следуя некоторым базовым методам, которые можно применять к любой LLM.

## Введение

В этой главе мы рассмотрим следующие темы:

- Расширение знаний об инжиниринге промптов с помощью различных методов.
- Настройка промптов для получения разных результатов.

## Цели обучения

После завершения этого урока вы сможете:

- Применять методы инжиниринга промптов, улучшающие результаты промптов.
- Использовать промпты для получения разнообразных или детерминированных результатов.

## Инжиниринг промптов

Инжиниринг промптов — это процесс создания промптов, которые дают желаемый результат. Инжиниринг промптов — это не просто написание текстового промпта. Это не инженерная дисциплина, а скорее набор методов, которые можно применять для получения желаемого результата.

### Пример промпта

Возьмём такой простой промпт:

> Сгенерируй 10 вопросов по географии.

В этом промпте вы на самом деле применяете несколько различных методов составления промптов.

Давайте разберём его.

- **Контекст**: вы указываете, что вопросы должны быть о «географии».
- **Ограничение результата**: вы хотите получить не более 10 вопросов.

### Ограничения простых промптов

Желаемый результат может быть получен, а может и нет. Вы получите сгенерированные вопросы, но география — обширная тема, и по следующим причинам результат может оказаться не таким, как вам нужно:

- **Обширная тема**: неизвестно, будут ли вопросы о странах, столицах, реках и так далее.
- **Формат**: что, если вы хотели, чтобы вопросы были оформлены определённым образом?

Как видите, при создании промптов нужно учитывать многое.

До сих пор мы рассмотрели пример простого промпта, но генеративный ИИ способен на гораздо большее и может помогать людям в самых разных профессиях и отраслях. Теперь рассмотрим несколько базовых методов.

### Методы составления промптов

Прежде всего нужно понимать, что составление промптов — это _эмерджентное_ свойство LLM: это не встроенная в модель функция, а нечто, что мы обнаруживаем по мере её использования.

Существует несколько базовых методов составления промптов для LLM. Давайте рассмотрим их.

- **Промптинг с нулевым числом примеров (zero-shot prompting)** — самая простая форма составления промптов. Это один запрос, требующий от LLM ответа исключительно на основе обучающих данных.
- **Промптинг с несколькими примерами (few-shot prompting)** — этот метод направляет LLM, предоставляя один или несколько примеров, на которые она может опираться при создании ответа.
- **Цепочка рассуждений (chain-of-thought)** — этот метод указывает LLM, как разбить задачу на этапы.
- **Генерация знаний (generated knowledge)** — чтобы улучшить ответ на промпт, можно дополнительно предоставить сгенерированные факты или знания.
- **От простого к сложному (least to most)** — как и в цепочке рассуждений, этот метод заключается в разбиении задачи на последовательность этапов с последующим запросом на их выполнение по порядку.
- **Самокритика и доработка (self-refine)** — этот метод заключается в критической оценке результата LLM с последующим запросом на его улучшение.
- **Майевтический промптинг (maieutic prompting)**. Здесь нужно убедиться в правильности ответа LLM, попросив её объяснить различные его части. Это разновидность самокритики и доработки.

### Промптинг с нулевым числом примеров

Этот способ составления промптов очень прост: он состоит из одного запроса. Вероятно, именно его вы используете, когда только начинаете знакомиться с LLM. Вот пример:

- Промпт: «Что такое алгебра?»
- Ответ: «Алгебра — это раздел математики, изучающий математические символы и правила выполнения действий с этими символами».

### Промптинг с несколькими примерами

Этот способ помогает модели, предоставляя несколько примеров вместе с запросом. Он состоит из одного промпта с дополнительными данными, относящимися к задаче. Вот пример:

- Промпт: «Напиши стихотворение в стиле Шекспира. Вот несколько примеров сонетов Шекспира.:
  Сонет 18: „Сравнить ли мне тебя с летним днём? Ты так нежнее, так умереннее...“
  Сонет 116: „Пусть не чинят препятствий браку душ, что верны; Любовь — не та любовь, что изменяется, когда находит перемену...“
  Сонет 132: „Люблю глаза твои, и, сострадая мне, Они, как сердце, мучат презреньем,...“
  А теперь напиши сонет о красоте луны».
- Ответ: «В небесной вышине луна мерцает, Её серебряный свет нежно озаряет,...»

Примеры предоставляют LLM контекст, формат или стиль желаемого результата. Они помогают модели понять конкретную задачу и генерировать более точные и релевантные ответы.

### Цепочка рассуждений

Цепочка рассуждений — очень интересный метод, поскольку он проводит LLM через последовательность этапов. Идея заключается в том, чтобы дать LLM инструкции таким образом, чтобы она поняла, как выполнить задачу. Рассмотрим следующий пример с цепочкой рассуждений и без неё:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM отвечает 5, что неверно. Правильный ответ — 1 яблоко, согласно расчёту (5 -3 -2 + 1 = 1).

Как же научить LLM правильно выполнять эту задачу?

Попробуем использовать цепочку рассуждений. Для этого нужно:

1. Привести LLM похожий пример.
1. Показать вычисление и объяснить, как выполнить его правильно.
1. Предоставить исходный промпт.

Вот как это сделать:

- Промпт: «У Лизы было 7 яблок, она выбросила 1 яблоко, отдала 4 яблока Барту, а Барт вернул одно:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  У Алисы было 5 яблок, она выбросила 3 яблока, отдала 2 Бобу, а Боб вернул одно. Сколько яблок осталось у Алисы?»
  Ответ: 1

Обратите внимание, что мы составляем значительно более длинные промпты: приводим ещё один пример, показываем вычисление, а затем задаём исходный вопрос — и получаем правильный ответ: 1.

Как видите, цепочка рассуждений — очень мощный метод.

### Генерация знаний

Часто, когда вы хотите составить промпт, вам нужно использовать данные собственной компании. Часть промпта должна содержать информацию компании, а другая часть — сам запрос, который вас интересует.

Например, если вы работаете в сфере страхования, ваш промпт может выглядеть так:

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

При обработке этого промпта LLM выдаст примерно такой ответ:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Как видите, модель также рекомендует страхование жизни, чего делать не следовало. Это говорит о том, что нужно оптимизировать промпт и яснее указать, что допускается. После нескольких _проб и ошибок_ мы получаем следующий промпт:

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

Обратите внимание: добавление слов _тип_ и _стоимость_, а также использование ключевого слова _ограничить_ помогают LLM понять, чего мы хотим.

Теперь получаем следующий ответ:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Этот пример показывает, что даже при использовании базового метода, такого как _генерация знаний_, в большинстве случаев всё равно нужно оптимизировать промпт, чтобы получить желаемый результат.

### От простого к сложному

Идея промптинга «от простого к сложному» заключается в разбиении большой задачи на подзадачи. Так вы помогаете направить LLM и «покорить» большую задачу. Например, в области науки о данных можно попросить LLM разбить задачу следующим образом:

> Промпт: Как заниматься наукой о данных в 5 шагов?

ИИ-ассистент может ответить:

1. Собрать данные
1. Очистить данные
1. Проанализировать данные
1. Построить графики
1. Представить данные

### Самокритика и доработка: критическая оценка результатов

Результатам генеративного ИИ и LLM нельзя доверять без проверки. В конце концов, LLM просто предлагает наиболее вероятное продолжение, а не обязательно правильный ответ. Поэтому стоит попросить LLM критически оценить собственный ответ — именно на этом основан метод самокритики и доработки.

Он работает следующим образом:

1. Начальный промпт с просьбой к LLM решить задачу
1. LLM отвечает
1. Вы критикуете ответ и просите ИИ его улучшить
1. LLM отвечает снова, на этот раз учитывая критику и предлагая найденные решения

Этот процесс можно повторять сколько угодно раз.

Вот пример использования этого метода:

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

Как видите, приведённый выше ответ ИИ улучшает первоначально предложенный код благодаря критической оценке первого ответа.

### Майевтический промптинг

Майевтический промптинг похож на самокритику и доработку, но его суть в том, чтобы попросить LLM объяснить свои рассуждения. Цель — уменьшить несогласованность в результатах LLM и тем самым убедиться, что она пришла к правильному ответу. Рабочий процесс выглядит так:

1. Попросить LLM ответить на вопрос
1. Для каждой части ответа попросить LLM дать более подробное объяснение.
1. При наличии несогласованностей отбросить противоречивые части.

Повторяйте шаги 2 и 3, пока не разберёте все части и не будете удовлетворены ответом.

Вот пример промпта:

> промпт: Как составить план реагирования на кризис, чтобы смягчить последствия пандемии, в 5 шагов?
> Ответ LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Выявлено 5 шагов, но можно ли определить, верны ли они? Попросим LLM объяснить каждый шаг:

> промпт: Объясни подробнее первый шаг: каковы риски пандемии?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Теперь нужно убедиться, что LLM права, поэтому попросим её подробнее объяснить первый риск и проверим, согласуется ли это с ответом выше:

> промпт: Какой риск пандемии самый большой и почему?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Каковы два самых больших риска пандемии?

```text
The two biggest risks are loss of life and loss of business.
```

Теперь LLM не противоречит себе и называет «жизнь» и «бизнес» двумя главными рисками. Можно перейти к следующему шагу с достаточной уверенностью. Однако не следует слепо доверять LLM — всегда нужно проверять результат.

## Изменение результатов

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

Повторный запуск того же промпта даёт немного другой ответ:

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

> Разве разнообразие результатов — это проблема?

Это зависит от вашей задачи. Если вам нужен конкретный ответ, то это проблема. Если вас устраивает разнообразие, например «Сгенерируй любые 3 вопроса по географии», то проблемы нет.

### Использование температуры для изменения результатов

Хорошо, мы решили ограничить вариативность результатов и сделать их более предсказуемыми, то есть детерминированными. Как этого добиться?

Температура — это значение от 0 до 1, где 0 обеспечивает наибольшую детерминированность, а 1 — наибольшую вариативность. По умолчанию используется значение 0.7. Посмотрим, что получится при двух запусках одного и того же промпта с температурой 0.1:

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

Повторный запуск промпта даёт следующий результат:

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

Эти два результата отличаются совсем немного. Теперь поступим наоборот и установим температуру 0.9:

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

А вот вторая попытка со значением температуры 0.9:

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

Как видите, результаты совершенно разные.

> Обратите внимание: есть и другие параметры, которые можно менять для получения разных результатов, например top-k, top-p, штраф за повторения, штраф за длину и штраф за разнообразие, но они выходят за рамки этой учебной программы.

## Рекомендации

Существует множество практик, которые можно применять, чтобы добиться желаемого. Чем чаще вы будете использовать промпты, тем скорее найдёте свой собственный стиль.

Помимо рассмотренных нами техник, есть несколько хороших практик, которые стоит учитывать при составлении промптов для LLM.

Вот несколько хороших практик, которые стоит учитывать:

- **Указывайте контекст**. Контекст важен: чем точнее вы его укажете — область, тему и т. д., — тем лучше.
- Ограничивайте вывод. Если вам нужно определённое количество элементов или определённая длина, укажите это.
- **Указывайте и что, и как**. Не забудьте указать и то, что вам нужно, и то, как это должно быть сделано. Например: «Создай веб-API на Python с маршрутами products и customers, раздели его на 3 файла».
- **Используйте шаблоны**. Часто вам может понадобиться обогатить промпты данными вашей компании. Для этого используйте шаблоны. В шаблонах могут быть переменные, которые вы заменяете реальными данными.
- **Пишите без ошибок**. LLM может дать правильный ответ, но если вы будете писать грамотно, ответ будет лучше.

## Задание

В корневой папке репозитория установите зависимости для задания на Flask и эталонного решения.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Запустите стартовый проект из корневой папки репозитория.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ниже приведён код на Python, показывающий, как создать простой API с помощью Flask:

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

Используйте ИИ-помощника, например GitHub Copilot или ChatGPT, и примените технику «самоулучшения» (self-refine), чтобы улучшить код.

## Решение

Попробуйте выполнить задание, добавив в код подходящие промпты.

> [!TIP]
> Сформулируйте промпт с просьбой улучшить код. Лучше ограничить количество улучшений. Также можно попросить улучшить его определённым образом, например, с точки зрения архитектуры, производительности, безопасности и т. д.

[Решение](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Остановив стартовый сервер, запустите решение в той же среде Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Проверка знаний

Зачем использовать промптинг с цепочкой рассуждений? Покажите 1 правильный и 2 неправильных ответа.

1. Чтобы научить LLM решать задачу.
1. B, Чтобы научить LLM находить ошибки в коде.
1. C, Чтобы попросить LLM предложить разные решения.

A: 1, потому что цепочка рассуждений показывает LLM, как решить задачу, предоставляя ей последовательность шагов, а также примеры похожих задач и способы их решения.

## 🚀 Испытание

В задании вы только что использовали технику самоулучшения. Возьмите любую созданную вами программу и подумайте, какие улучшения вы хотели бы в неё внести. Теперь примените предложенные изменения с помощью техники самоулучшения. Как вы считаете, результат стал лучше или хуже?

## Отличная работа! Продолжайте учиться

После прохождения этого урока загляните в нашу [подборку материалов по генеративному ИИ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), чтобы продолжить углублять свои знания о генеративном ИИ!

Перейдите к уроку 6, где мы применим полученные знания о разработке промптов, [создавая приложения для генерации текста](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->