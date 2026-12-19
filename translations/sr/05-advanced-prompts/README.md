# Напредно креирање промптова

[![Напредно креирање промптова](../../../translated_images/sr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Подсетимо се неких сазнања из претходног поглавља:

> Промпт _инжењеринг_ је процес којим **усмеравамо модел ка релевантнијим одговорима** пружајући кориснија упутства или контекст.

Постоје и два корака у писању промптова: састављање промпта пружањем релевантног контекста и _оптимизација_, односно постепено побољшавање промпта.

До сада смо стекли основно разумевање писања промптова, али треба да идемо дубље. У овом поглављу прећи ћете са испробавања различитих промптова на разумевање зашто је један промпт бољи од другог. Научићете како да састављате промптове применом неколико основних техника које се могу применити на било који LLM.

## Увод

У овом поглављу обрадићемо следеће теме:

- Проширите знање о инжењерингу промптова применом различитих техника на своје промптове.
- Подешавање промптова ради варирања излаза.

## Циљеви учења

Након што завршите ову лекцију, моћи ћете да:

- Примените технике инжењеринга промптова које побољшавају резултате ваших промптова.
- Креирате промптове који дају разноврсне или детерминистичке резултате.

## Инжењеринг промптова

Инжењеринг промптова је поступак креирања промптова који ће произвести жељени резултат. Инжењеринг промптова подразумева више од пуког писања текстуалног промпта. То није инжењерска дисциплина, већ скуп техника које можете применити да бисте добили жељени резултат.

### Пример промпта

Узмимо једноставан промпт као што је овај:

> Напиши 10 питања из географије.

У овом промпту заправо примењујете скуп различитих техника за писање промптова.

Разложимо га.

- **Контекст**, наводите да питања треба да буду о „географији“.
- **Ограничавање излаза**, желите највише 10 питања.

### Ограничења једноставног писања промптова

Можда ћете добити жељени резултат, а можда и не. Добићете генерисана питања, али географија је широка тема и можда нећете добити оно што желите из следећих разлога:

- **Широка тема**, не знате да ли ће питања бити о државама, главним градовима, рекама и слично.
- **Формат**, шта ако желите да питања буду форматирана на одређени начин?

Као што видите, приликом креирања промптова треба узети у обзир много тога.

До сада смо видели пример једноставног промпта, али генеративна вештачка интелигенција може да уради много више како би помогла људима у разним улогама и индустријама. Затим ћемо истражити неколико основних техника.

### Технике писања промптова

Прво треба да разумемо да је писање промптова _емергентно_ својство LLM-а, што значи да то није функција уграђена у модел, већ нешто што откривамо док користимо модел.

Постоје неке основне технике које можемо да користимо за задавање промптова LLM-у. Истражимо их.

- **Писање промптова без примера**, ово је најосновнији облик писања промптова. Реч је о једном промпту којим се од LLM-а тражи одговор заснован искључиво на подацима из његовог тренирања.
- **Писање промптова са неколико примера**, овим начином писања промптова усмеравамо LLM тако што му дајемо један или више примера на које може да се ослони при генерисању одговора.
- **Ланац размишљања**, овим начином писања промптова говоримо LLM-у како да разложи проблем на кораке.
- **Генерисано знање**, да бисте побољшали одговор на промпт, уз промпт можете да наведете и генерисане чињенице или знање.
- **Од најједноставнијег ка сложенијем**, попут ланца размишљања, ова техника подразумева разлагање проблема на низ корака, а затим тражење да се ти кораци обаве редом.
- **Самопобољшавање**, ова техника подразумева критику излаза LLM-а, а затим тражење од њега да га побољша.
- **Мајеутичко писање промптова**. Овде желите да се уверите да је одговор LLM-а тачан, па тражите да објасни различите делове одговора. Ово је облик самопобољшавања.

### Писање промптова без примера

Овај начин писања промптова је веома једноставан и састоји се од једног промпта. Ову технику вероватно користите док почињете да учите о LLM-овима. Ево примера:

- Промпт: „Шта је алгебра?“
- Одговор: „Алгебра је грана математике која проучава математичке симболе и правила за манипулисање тим симболима.“

### Писање промптова са неколико примера

Овај начин писања промптова помаже моделу тако што му уз захтев пружа неколико примера. Састоји се од једног промпта са додатним подацима специфичним за задатак. Ево примера:

- Промпт: „Напиши песму у Шекспировом стилу. Ево неколико примера Шекспирових сонета:
  Сонет 18: ’Да ли да те упоредим са летњим даном? Ти си лепши и блажи…’
  Сонет 116: ’Нека не буде препрека споју истинских душа. Љубав није љубав која се мења кад наиђе на промену…’
  Сонет 132: ’Волим твоје очи, и оне ме, сажаливши ме, док знају да ми срце мучиш презиром…’
  Сада напиши сонет о лепоти месеца.“
- Одговор: „На небу месец тихо сија, у сребрном сјају што нежно обасјава…“

Примери пружају LLM-у контекст, формат или стил жељеног излаза. Они помажу моделу да разуме конкретан задатак и генерише тачније и релевантније одговоре.

### Ланац размишљања

Ланац размишљања је веома занимљива техника јер води LLM кроз низ корака. Идеја је да се LLM-у дају упутства на такав начин да разуме како нешто да уради. Размотрите следећи пример, са ланцем размишљања и без њега:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM одговара са 5, што није тачно. Тачан одговор је 1 јабука, на основу прорачуна (5 -3 -2 + 1 = 1).

Како онда можемо да научимо LLM да то уради исправно?

Испробајмо ланац размишљања. Његова примена подразумева следеће:

1. Дајте LLM-у сличан пример.
1. Прикажите прорачун и објасните како да се исправно израчуна.
1. Наведите оригинални промпт.

Ево како:

- Промпт: „Лиса има 7 јабука, баци 1 јабуку, да 4 јабуке Барту, а Барт јој једну врати:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Алиса има 5 јабука, баци 3 јабуке, да 2 Бобу, а Боб јој једну врати. Колико јабука има Алиса?“
  Одговор: 1

Приметите да пишемо знатно дуже промптове са још једним примером, прорачуном, а затим и оригиналним промптом, и добијамо тачан одговор 1.

Као што видите, ланац размишљања је веома моћна техника.

### Генерисано знање

Када састављате промпт, често желите да користите податке сопствене компаније. Желите да један део промпта потиче из компаније, а други да буде сам промпт који вас занима.

На пример, ако радите у осигуравајућој делатности, ваш промпт може да изгледа овако:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Изнад видите како се промпт саставља помоћу шаблона. У шаблону постоји неколико променљивих, означених са `{{variable}}`, које ће бити замењене стварним вредностима из API-ја компаније.

Ево примера како би промпт могао да изгледа након што се променљиве замене садржајем из ваше компаније:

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

Покретање овог промпта кроз LLM произвешће одговор попут овог:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Као што видите, предлаже се и животно осигурање, што не би требало. Овај резултат указује да треба да оптимизујемо промпт тако што ћемо га изменити да јасније наведе шта је дозвољено. После мало _испробавања и грешака_, долазимо до следећег промпта:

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

Приметите како додавање речи _врста_ и _цена_ и коришћење кључне речи _ограничи_ помаже LLM-у да разуме шта желимо.

Сада добијамо следећи одговор:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Сврха овог примера била је да покаже да чак и када користимо основну технику као што је _генерисано знање_, у већини случајева и даље морамо да оптимизујемо промпт како бисмо добили жељени резултат.

### Од најједноставнијег ка сложенијем

Идеја писања промптова од најједноставнијег ка сложенијем јесте да се већи проблем разложи на мање проблеме. Тако помажете LLM-у да схвати како да „савлада“ већи проблем. Добар пример може бити наука о подацима, где можете да тражите од LLM-а да подели проблем на следећи начин:

> Промпт: Како спровести анализу података у 5 корака?

Ваш AI асистент би одговорио:

1. Прикупите податке
1. Очистите податке
1. Анализирајте податке
1. Прикажите податке на графикону
1. Представите податке

### Самопобољшавање: критика резултата

Не можете веровати излазу генеративне вештачке интелигенције и LLM-ова. Морате га проверити. На крају крајева, LLM вам само представља оно што је следеће највероватније да ће рећи, а не оно што је тачно. Зато је добра идеја да тражите од LLM-а да сам себе критикује, што нас доводи до технике самопобољшавања.

Она функционише тако што пратите следеће кораке:

1. Почетни промпт којим се од LLM-а тражи да реши проблем
1. LLM одговара
1. Критикујете одговор и тражите од AI-ја да га побољша
1. LLM поново одговара, овог пута узимајући у обзир критику и предлажући решења до којих је дошао

Овај поступак можете да поновите колико год пута желите.

Ево примера примене ове технике:

> Промпт: „Направи Python Web API са путањама products и customers“

Одговор AI-ја:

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

> Промпт: предложи 3 побољшања горњег кода

Одговор AI-ја:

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

Као што видите, претходни одговор AI-ја побољшава првобитно предложени код захваљујући критици првог одговора.

### Мајеутичко писање промптова

Мајеутичко писање промптова је техника слична самопобољшавању, али се више заснива на тражењу од LLM-а да објасни свој одговор. Циљ је да се смање недоследности у излазу LLM-а и тако осигура да дође до тачног одговора. Потребно је пратити овај поступак:

1. Затражите од LLM-а да одговори на питање
1. За сваки део одговора затражите од LLM-а да га детаљније објасни.
1. Ако постоје недоследности, одбаците делове који нису доследни.

Понављајте кораке 2 и 3 док не прођете кроз све делове и не будете задовољни одговором.

Ево примера промпта:

> промпт: Како могу да направим план за кризне ситуације ради ублажавања последица пандемије у 5 корака?
> Одговор LLM-а:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Идентификовано је 5 корака, али можемо ли да утврдимо да ли су тачни? Затражимо од LLM-а да објасни сваки корак:

> промпт: Детаљније објасни први корак. Који су конкретни ризици током пандемије?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

У овом тренутку желимо да се уверимо да је LLM у праву, па тражимо од њега да детаљније објасни први ризик и надамо се да је то у складу са претходним одговором:

> промпт: Који је највећи ризик током пандемије и зашто?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Која су два највећа ризика током пандемије?

```text
The two biggest risks are loss of life and loss of business.
```

У овом тренутку LLM је доследан и наводи „живот“ и „пословање“ као два највећа ризика. Сада можемо да пређемо на следећи корак са приличним поверењем. Ипак, не треба слепо веровати LLM-у; увек треба проверити његов излаз.

## Варирање излаза

LLM-ови су по природи недетерминистички, што значи да ћете сваки пут када покренете исти промпт добити различите резултате. На пример, испробајте следећи промпт:

> „Генериши код за Python Web API“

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

Поновним покретањем истог промпта добија се мало другачији одговор:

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

> Да ли је онда варирање излаза проблем?

Зависи од тога шта покушавате да урадите. Ако желите конкретан одговор, онда јесте проблем. Ако вам одговара варирање излаза, као код промпта „Генериши било која 3 питања из географије“, онда то није проблем.

### Варирање излаза помоћу температуре

У реду, одлучили смо да ограничимо излаз како би био предвидљивији, односно детерминистичкији. Како то да урадимо?

Температура је вредност између 0 и 1, где је 0 најдетерминистичкија, а 1 најразноврснија вредност. Подразумевана вредност је 0,7. Погледајмо шта се дешава у два покретања истог промпта када је температура подешена на 0,1:

> „Генериши код за Python Web API“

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

Поновним покретањем промпта добијамо следећи резултат:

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

Између ова два излаза постоји само мала разлика. Овог пута урадимо супротно и подесимо температуру на 0,9:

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

а други покушај са температуром подешеном на 0,9:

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

Као што видите, резултати се више не би могли разликовати.

> Имајте на уму да постоје и други параметри које можете да промените да бисте варирали излаз, као што су top-k, top-p, казна за понављање, казна за дужину и казна за разноврсност, али они нису обухваћени овим наставним програмом.

## Добре праксе

Постоји много пракси које можете применити да бисте покушали да добијете оно што желите. Док будете све више користили формулисање упита, пронаћи ћете сопствени стил.

Поред техника које смо обрадили, постоје и добре праксе које треба имати у виду приликом формулисања упита за LLM.

Ево неколико добрих пракси које треба имати у виду:

- **Наведите контекст**. Контекст је важан. Што детаљније наведете област, тему и слично, то боље.
- Ограничите излаз. Ако желите одређени број ставки или одређену дужину, наведите то.
- **Наведите и шта желите и како**. Не заборавите да наведете и шта желите и како желите да то буде урађено, на пример: „Направи Python Web API са рутама products и customers и подели га у 3 датотеке.“
- **Користите шаблоне**. Често ћете желети да обогатите упите подацима из своје компаније. За то користите шаблоне. Шаблони могу да садрже променљиве које замените стварним подацима.
- **Правилно пишите**. LLM-ови могу да вам дају тачан одговор, али ако правилно пишете, добићете бољи одговор.

## Задатак

У кореном директоријуму репозиторијума инсталирајте зависности за Flask задатак и референтно решење.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Покрените почетну верзију из кореног директоријума репозиторијума.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ево Python кода који показује како да направите једноставан API помоћу Flask-а:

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

Користите AI помоћника као што су GitHub Copilot или ChatGPT и примените технику „self-refine“ да бисте побољшали код.

## Решење

Покушајте да решите задатак додавањем одговарајућих упита у код.

> [!TIP]
> Формулишите упит којим тражите од њега да побољша код. Добра је идеја да ограничите број побољшања. Можете и да затражите побољшање на одређени начин, на пример у погледу архитектуре, перформанси, безбедности итд.

[Решење](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Након што зауставите почетни сервер, покрените решење у истом Python окружењу.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Провера знања

Зашто бих користио формулисање упита методом ланца мисли? Прикажите 1 тачан и 2 нетачна одговора.

1. Да научим LLM како да реши проблем.
1. Б, Да научим LLM да пронађе грешке у коду.
1. В, Да упутим LLM да осмисли различита решења.

А: 1, зато што се ланац мисли односи на то да се LLM-у покаже како да реши проблем тако што му се да низ корака, као и слични проблеми и начини на које су решени.

## 🚀 Изазов

У задатку сте управо користили технику „self-refine“. Изаберите било који програм који сте направили и размислите о побољшањима која бисте желели да примените. Затим примените предложене измене техником „self-refine“. Шта мислите о резултату — да ли је бољи или лошији?

## Одличан посао! Наставите са учењем

Када завршите ову лекцију, погледајте нашу [колекцију материјала за учење о генеративној вештачкој интелигенцији](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!

Пређите на лекцију 6, где ћемо применити знање о формулисању упита тако што ћемо [правити апликације за генерисање текста](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->