# Креирање напредних упита

[![Креирање напредних упита](../../../translated_images/sr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Подсетимо се неких сазнања из претходног поглавља:

> _Инжењеринг_ упита је процес којим **усмеравамо модел ка релевантнијим одговорима** пружајући кориснија упутства или контекст.

Постоје и два корака у писању упита: састављање упита пружањем релевантног контекста и _оптимизација_ — постепено побољшавање упита.

У овом тренутку имамо основно разумевање писања упита, али треба да идемо дубље. У овом поглављу прећи ћете од испробавања различитих упита до разумевања зашто је један упит бољи од другог. Научићете како да састављате упите пратећи неке основне технике које се могу применити на било који LLM.

## Увод

У овом поглављу обрадићемо следеће теме:

- Проширите своје знање о инжењерингу упита применом различитих техника на своје упите.
- Подешавање упита ради варирања излаза.

## Циљеви учења

По завршетку ове лекције моћи ћете да:

- Примените технике инжењеринга упита које побољшавају резултате ваших упита.
- Креирате упите који дају разнолике или детерминистичке резултате.

## Инжењеринг упита

Инжењеринг упита је процес креирања упита који ће произвести жељени резултат. Инжењеринг упита подразумева више од пуког писања текстуалног упита. То није инжењерска дисциплина, већ скуп техника које можете применити да бисте добили жељени резултат.

### Пример упита

Узмимо овакав једноставан упит:

> Генериши 10 питања из географије.

У овом упиту заправо примењујете скуп различитих техника за писање упита.

Хајде да то разложимо.

- **Контекст**, наводите да треба да буде о „географији“.
- **Ограничавање излаза**, желите највише 10 питања.

### Ограничења једноставних упита

Можете, али и не морате, добити жељени резултат. Добићете генерисана питања, али географија је широка тема и можда нећете добити оно што желите из следећих разлога:

- **Широка тема**, не знате да ли ће питања бити о земљама, главним градовима, рекама и тако даље.
- **Формат**, шта ако желите да питања буду форматирана на одређени начин?

Као што видите, приликом креирања упита треба узети у обзир много тога.

До сада смо видели пример једноставног упита, али генеративна вештачка интелигенција може да уради много више како би помогла људима у разним улогама и индустријама. Хајде да истражимо неке основне технике.

### Технике писања упита

Прво треба да разумемо да је писање упита _емергентно_ својство LLM-а, што значи да то није функција уграђена у модел, већ нешто што откривамо док користимо модел.

Постоје неке основне технике које можемо користити за задавање упита LLM-у. Хајде да их истражимо.

- **Zero-shot prompting**, ово је најосновнији облик писања упита. То је један упит којим се од LLM-а тражи одговор заснован искључиво на подацима за обуку.
- **Few-shot prompting**, овај тип упита усмерава LLM пружањем једног или више примера на које се може ослонити при генерисању одговора.
- **Ланац размишљања**, овај тип упита говори LLM-у како да разложи проблем на кораке.
- **Генерисано знање**, да бисте побољшали одговор на упит, уз сам упит можете пружити и генерисане чињенице или знање.
- **Од најмањег ка највећем**, попут ланца размишљања, ова техника подразумева разлагање проблема на низ корака и затим тражење да се ти кораци изврше редом.
- **Самопобољшавање**, ова техника подразумева критику излаза LLM-а и затим тражење од њега да га побољша.
- **Мајевтичко задавање упита**. Овде желите да се уверите да је одговор LLM-а тачан и тражите од њега да објасни различите делове одговора. Ово је облик самопобољшавања.

### Zero-shot prompting

Овај стил писања упита је веома једноставан и састоји се од једног упита. Ово је вероватно техника коју користите док тек почињете да учите о LLM-овима. Ево примера:

- Упит: „Шта је алгебра?“
- Одговор: „Алгебра је грана математике која проучава математичке симболе и правила за манипулисање тим симболима.“

### Few-shot prompting

Овај стил писања упита помаже моделу тако што уз захтев пружа неколико примера. Састоји се од једног упита са додатним подацима специфичним за задатак. Ево примера:

- Упит: „Напиши песму у Шекспировом стилу. Ево неколико примера Шекспирових сонета:
  Сонет 18: „Да ли да те упоредим са летњим даном? Лепша си и блажа...“
  Сонет 116: „Нека не буде препрека споју верних душа. Љубав није љубав ако се мења кад наиђе на промену...“
  Сонет 132: „Волим твоје очи, а оне, као да ме жале, знајући да ме твоје срце мучи презиром,...“
  Сада напиши сонет о лепоти месеца.“
- Одговор: „На небу месец благо блиста, у сребрној светлости што нежну чар разлива,...“

Примери пружају LLM-у контекст, формат или стил жељеног излаза. Помажу моделу да разуме конкретан задатак и генерише тачније и релевантније одговоре.

### Ланац размишљања

Ланац размишљања је веома занимљива техника јер води LLM кроз низ корака. Идеја је да се LLM-у дају упутства на такав начин да разуме како да нешто уради. Размотрите следећи пример, са ланцем размишљања и без њега:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM одговара са 5, што није тачно. Тачан одговор је 1 јабука, према прорачуну (5 -3 -2 + 1 = 1).

Како онда можемо научити LLM да то уради исправно?

Хајде да испробамо ланац размишљања. Примена ланца размишљања значи:

1. Дати LLM-у сличан пример.
1. Приказати прорачун и објаснити како га исправно израчунати.
1. Навести оригинални упит.

Ево како:

- Упит: „Лиза има 7 јабука, баца 1 јабуку, даје 4 јабуке Барту, а Барт јој враћа једну:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Алиса има 5 јабука, баца 3 јабуке, даје 2 Бобу, а Боб јој враћа једну. Колико јабука има Алиса?“
  Одговор: 1

Обратите пажњу на то да пишемо знатно дужи упит са још једним примером, прорачуном и затим оригиналним упитом, па тако долазимо до тачног одговора 1.

Као што видите, ланац размишљања је веома моћна техника.

### Генерисано знање

Често, када желите да саставите упит, желите да користите податке сопствене компаније. Желите да један део упита потиче из компаније, а други да буде стварни упит који вас занима.

На пример, овако би могао да изгледа ваш упит ако послујете у области осигурања:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Изнад видите како се упит саставља помоћу шаблона. Шаблон садржи одређени број променљивих, означених са `{{variable}}`, које ће бити замењене стварним вредностима из API-ја компаније.

Ево примера како би упит могао да изгледа када се променљиве замене садржајем из ваше компаније:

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

Извршавање овог упита помоћу LLM-а произвешће одговор попут овог:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Као што видите, предлаже и животно осигурање, што не би требало. Овај резултат указује на то да треба да оптимизујемо упит тако што ћемо га променити како би јасније одређивао шта је дозвољено. После мало _покушаја и грешака_, добијамо следећи упит:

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

Обратите пажњу на то како додавање речи _type_ и _cost_, као и употреба кључне речи _restrict_, помажу LLM-у да разуме шта желимо.

Сада добијамо следећи одговор:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Сврха овог примера била је да покаже да чак и када користимо основну технику попут _генерисаног знања_, у већини случајева ипак треба да оптимизујемо упит да бисмо добили жељени резултат.

### Од најмањег ка највећем

Идеја задавања упита од најмањег ка највећем јесте да се већи проблем разложи на потпроблеме. Тако помажете у усмеравању LLM-а да „савлада“ већи проблем. Добар пример може бити наука о подацима, где можете тражити од LLM-а да подели проблем на следећи начин:

> Упит: Како спровести анализу података у 5 корака?

Ваш AI помоћник одговара:

1. Прикупљање података
1. Чишћење података
1. Анализа података
1. Приказивање података графиконима
1. Представљање података

### Самопобољшавање, критика резултата

Код генеративне вештачке интелигенције и LLM-ова не можете веровати излазу. Морате га проверити. На крају крајева, LLM вам само представља шта је следеће највероватније да каже, а не шта је тачно. Зато је добро затражити од LLM-а да сам себе критикује, што нас доводи до технике самопобољшавања.

Она функционише тако што пратите следеће кораке:

1. Почетни упит којим се од LLM-а тражи да реши проблем
1. LLM одговара
1. Критички процењујете одговор и тражите од AI-ја да га побољша
1. LLM поново одговара, овог пута узимајући у обзир критику и предлажући решења до којих је дошао

Овај поступак можете понављати колико год пута желите.

Ево примера примене ове технике:

> Упит: „Направи Python Web API са рутама за производе и купце“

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

> Упит: предложи 3 побољшања горњег кода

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

Као што видите, горњи одговор AI-ја побољшава првобитно предложени код захваљујући критици првог одговора.

### Мајевтичко задавање упита

Мајевтичко задавање упита је техника слична самопобољшавању, али се више заснива на тражењу од LLM-а да објасни сопствени одговор. Циљ је да се смање недоследности у излазу LLM-а и осигура да дође до тачног одговора. Пратите следећи поступак:

1. Затражите од LLM-а да одговори на питање
1. За сваки део одговора затражите од LLM-а да га детаљније објасни.
1. Ако постоје недоследности, одбаците делове који нису доследни.

Понављајте кораке 2 и 3 док не прођете кроз све делове и не будете задовољни одговором.

Ево примера упита:

> упит: Како да направим план за кризне ситуације који ублажава последице пандемије у 5 корака?
> Одговор LLM-а:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Идентификовано је 5 корака, али можемо ли да утврдимо да ли су тачни? Затражимо од LLM-а да објасни сваки корак:

> упит: Објасни први корак детаљније; који су ризици пандемије, детаљно?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

У овом тренутку желимо да се уверимо да је LLM у праву, па тражимо од њега да детаљније објасни први ризик и надамо се да је доследан горњем одговору:

> упит: У пандемији, који је највећи ризик и зашто?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Која су два највећа ризика у пандемији?

```text
The two biggest risks are loss of life and loss of business.
```

У овом тренутку LLM је доследан и наводи „живот“ и „пословање“ као два највећа ризика. Сада можемо прећи на следећи корак са приличним самопоуздањем. Ипак, не треба слепо веровати LLM-у; увек треба проверити излаз.

## Варирање излаза

LLM-ови су по природи недетерминистички, што значи да ћете добијати различите резултате сваки пут када покренете исти упит. На пример, испробајте следећи упит:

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

Поновним покретањем истог упита добија се мало другачији одговор:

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

> Дакле, да ли је варирање излаза проблем?

Зависи од тога шта покушавате да урадите. Ако желите одређени одговор, онда јесте проблем. Ако вам одговара разнолик излаз, као код упита „Генериши било која 3 питања из географије“, онда није проблем.

### Коришћење температуре за варирање излаза

У реду, одлучили смо да ограничимо излаз како би био предвидљивији, односно детерминистичкији. Како то да урадимо?

Температура је вредност између 0 и 1, где је 0 најдетерминистичкија, а 1 најразноврснија. Подразумевана вредност је 0.7. Погледајмо шта се дешава при два покретања истог упита са температуром подешеном на 0.1:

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

Поновним покретањем упита добијамо следећи резултат:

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

Између ова два излаза постоји само незнатна разлика. Овог пута урадимо супротно и подесимо температуру на 0.9:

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

а затим и други покушај са температуром 0.9:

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

Као што видите, резултати не могу бити разноврснији.

> Напомена: постоје и други параметри које можете променити да бисте варирали излаз, као што су top-k, top-p, казна за понављање, казна за дужину и казна за разноврсност, али они нису обухваћени овим наставним програмом.

## Добре праксе

Постоји много пракси које можете применити да бисте покушали да добијете оно што желите. Пронаћи ћете сопствени стил како будете све више користили промптовање.

Поред техника које смо обрадили, постоје и неке добре праксе које треба имати на уму приликом слања промптова LLM-у.

Ево неких добрих пракси које треба имати на уму:

- **Наведите контекст**. Контекст је важан; што више можете да наведете, попут области, теме итд., то боље.
- Ограничите излаз. Ако желите одређени број ставки или одређену дужину, наведите то.
- **Наведите и шта и како**. Не заборавите да наведете и шта желите и како то желите, на пример: „Направи Python Web API са рутама за производе и купце, подели га у 3 датотеке“.
- **Користите шаблоне**. Често ћете желети да обогатите промптове подацима из своје компаније. Користите шаблоне за то. Шаблони могу да садрже променљиве које замењујете стварним подацима.
- **Правилно пишите**. LLM-ови вам могу дати тачан одговор, али ако правилно пишете, добићете бољи одговор.

## Задатак

Из корена репозиторијума инсталирајте зависности за задатак са Flask-ом и референтно решење.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Покрените почетну верзију из корена репозиторијума.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Ево кода у Python-у који показује како да направите једноставан API користећи Flask:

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

Користите AI асистента као што су GitHub Copilot или ChatGPT и примените технику „самоусавршавања“ да бисте побољшали код.

## Решење

Покушајте да решите задатак тако што ћете додати одговарајуће промптове у код.

> [!TIP]
> Формулишите промпт тако да затражите од њега да побољша код; добро је ограничити број побољшања. Такође можете затражити побољшање на одређени начин, на пример у погледу архитектуре, перформанси, безбедности итд.

[Решење](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Након што зауставите почетни сервер, покрените решење користећи исто Python окружење.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Провера знања

Зашто бих користио промптовање ланцем размишљања? Наведите 1 тачан и 2 нетачна одговора.

1. Да научим LLM како да решава проблем.
1. B, Да научим LLM да пронађе грешке у коду.
1. C, Да упутим LLM да осмисли различита решења.

A: 1, јер се ланац размишљања односи на то да се LLM-у покаже како да решава проблем тако што му се пружи низ корака и слични проблеми, као и начин на који су решени.

## 🚀 Изазов

Управо сте користили технику самоусавршавања у задатку. Изаберите било који програм који сте направили и размислите о побољшањима која бисте желели да примените. Сада употребите технику самоусавршавања да примените предложене измене. Шта мислите о резултату, да ли је бољи или лошији?

## Одличан посао! Наставите са учењем

Када завршите ову лекцију, погледајте нашу [колекцију материјала за учење о генеративној вештачкој интелигенцији](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) да бисте наставили да унапређујете своје знање о генеративној вештачкој интелигенцији!

Пређите на лекцију 6, где ћемо применити знање о инжењерингу промптова [прављењем апликација за генерисање текста](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->