# 고급 프롬프트 만들기

[![고급 프롬프트 만들기](../../../translated_images/ko/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

이전 장에서 배운 내용을 간단히 복습해 보겠습니다:

> 프롬프트 _엔지니어링_은 더 유용한 지침이나 맥락을 제공하여 **모델이 더 관련성 높은 응답을 하도록 유도하는** 과정입니다.

프롬프트 작성에는 두 가지 단계가 있습니다. 관련 맥락을 제공하여 프롬프트를 구성하는 것과, 프롬프트를 점진적으로 개선하는 _최적화_입니다.

이제 프롬프트 작성에 대한 기본적인 이해는 갖추었지만, 더 깊이 알아볼 필요가 있습니다. 이 장에서는 다양한 프롬프트를 시도하는 데서 나아가 어떤 프롬프트가 다른 프롬프트보다 나은 이유를 이해하게 됩니다. 모든 LLM에 적용할 수 있는 몇 가지 기본 기법을 따라 프롬프트를 구성하는 방법을 배우게 됩니다.

## 소개

이 장에서는 다음 주제를 다룹니다:

- 프롬프트에 다양한 기법을 적용하여 프롬프트 엔지니어링에 대한 지식을 넓힙니다.
- 출력을 다양하게 조정하도록 프롬프트를 구성합니다.

## 학습 목표

이 단원을 마치면 다음을 할 수 있습니다:

- 프롬프트의 결과를 개선하는 프롬프트 엔지니어링 기법을 적용합니다.
- 다양하거나 결정론적인 프롬프트를 작성합니다.

## 프롬프트 엔지니어링

프롬프트 엔지니어링은 원하는 결과를 만들어 내는 프롬프트를 작성하는 과정입니다. 프롬프트 엔지니어링은 텍스트 프롬프트를 작성하는 것만이 전부가 아닙니다. 프롬프트 엔지니어링은 공학 분야라기보다는 원하는 결과를 얻기 위해 적용할 수 있는 일련의 기법에 가깝습니다.

### 프롬프트 예시

다음과 같은 기본 프롬프트를 살펴보겠습니다:

> 지리에 관한 질문 10개를 생성하세요.

이 프롬프트에는 실제로 여러 가지 프롬프트 기법이 적용되어 있습니다.

자세히 살펴보겠습니다.

- <strong>맥락</strong>, "지리"에 관한 내용이어야 한다고 지정합니다.
- **출력 제한**, 질문을 최대 10개로 제한합니다.

### 단순한 프롬프팅의 한계

원하는 결과를 얻을 수도 있고 그렇지 않을 수도 있습니다. 질문은 생성되겠지만, 지리는 범위가 넓은 주제이므로 다음과 같은 이유로 원하는 결과를 얻지 못할 수 있습니다:

- **넓은 주제**, 국가, 수도, 강 등에 관한 질문인지 알 수 없습니다.
- <strong>형식</strong>, 질문을 특정한 형식으로 작성하고 싶다면 어떻게 해야 할까요?

보시다시피 프롬프트를 만들 때 고려할 점이 많습니다.

지금까지 간단한 프롬프트 예시를 살펴보았습니다. 하지만 생성형 AI는 다양한 역할과 산업 분야의 사람들을 돕기 위해 훨씬 더 많은 일을 할 수 있습니다. 이제 몇 가지 기본 기법을 살펴보겠습니다.

### 프롬프팅 기법

먼저, 프롬프팅은 LLM의 _창발적_ 속성이라는 점을 이해해야 합니다. 즉, 모델에 내장된 기능이 아니라 모델을 사용하면서 발견하는 것입니다.

LLM에 프롬프트를 작성할 때 사용할 수 있는 몇 가지 기본 기법이 있습니다. 살펴보겠습니다.

- **제로샷 프롬프팅**, 가장 기본적인 형태의 프롬프팅입니다. LLM의 학습 데이터만을 바탕으로 응답을 요청하는 단일 프롬프트입니다.
- **퓨샷 프롬프팅**, 응답을 생성할 때 참고할 수 있는 예시를 하나 이상 제공하여 LLM을 안내하는 프롬프팅 방식입니다.
- **사고의 연쇄**, 문제를 여러 단계로 나누는 방법을 LLM에 알려주는 프롬프팅 방식입니다.
- **생성된 지식**, 프롬프트의 응답을 개선하기 위해 생성된 사실이나 지식을 프롬프트에 추가로 제공할 수 있습니다.
- **작은 문제부터 큰 문제로**, 사고의 연쇄처럼 문제를 여러 단계로 나눈 다음 각 단계를 순서대로 수행하도록 요청하는 기법입니다.
- **자기 개선**, LLM의 출력을 비평한 다음 개선하도록 요청하는 기법입니다.
- **마이유틱 프롬프팅**. 여기서는 LLM의 답변이 정확한지 확인하고, 답변의 여러 부분을 설명하도록 요청합니다. 이는 자기 개선의 한 형태입니다.

### 제로샷 프롬프팅

이 프롬프팅 방식은 매우 간단하며 단일 프롬프트로 이루어집니다. LLM을 처음 배우기 시작할 때 아마 사용하고 있을 기법일 것입니다. 예를 들어보겠습니다:

- 프롬프트: "대수학이란 무엇인가요?"
- 답변: "대수학은 수학 기호와 이러한 기호를 다루는 규칙을 연구하는 수학의 한 분야입니다."

### 퓨샷 프롬프팅

이 프롬프팅 방식은 요청과 함께 몇 가지 예시를 제공하여 모델을 돕습니다. 작업별 데이터를 추가한 단일 프롬프트로 이루어집니다. 예를 들어보겠습니다:

- 프롬프트: "셰익스피어 스타일로 시를 쓰세요. 다음은 셰익스피어 소네트의 몇 가지 예시입니다.:
  소네트 18: '그대를 여름날에 견주어 볼까요? 그대는 더 사랑스럽고 더 온화하구나...'
  소네트 116: '진실한 마음의 결합에 장애가 있어서는 안 된다 하리. 변화를 만나 변하는 사랑은 사랑이 아니리...'
  소네트 132: '그대 눈을 사랑하오. 그대는 나를 가엾이 여기는 듯하나, 그대 마음은 경멸로 나를 괴롭히는구나,...'
  이제 달의 아름다움에 관한 소네트를 쓰세요."
- 답변: "하늘 위로 달이 부드럽게 빛나고, 은빛 광채가 고운 은혜를 드리우네,..."

예시는 원하는 출력의 맥락, 형식 또는 스타일을 LLM에 제공합니다. 이를 통해 모델이 구체적인 작업을 이해하고 더 정확하고 관련성 높은 응답을 생성할 수 있습니다.

### 사고의 연쇄

사고의 연쇄는 LLM을 일련의 단계를 거치도록 안내하는 매우 흥미로운 기법입니다. LLM이 어떤 일을 하는 방법을 이해하도록 지시하는 것이 핵심입니다. 사고의 연쇄를 적용하는 경우와 적용하지 않는 경우를 다음 예시에서 살펴보겠습니다:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM은 5라고 답하는데, 이는 틀렸습니다. 계산식 (5 -3 -2 + 1 = 1)에 따르면 정답은 사과 1개입니다.

그렇다면 LLM이 이 문제를 올바르게 풀도록 어떻게 가르칠 수 있을까요?

사고의 연쇄를 사용해 보겠습니다. 사고의 연쇄를 적용한다는 것은 다음을 의미합니다:

1. 비슷한 예시를 LLM에 제공합니다.
1. 계산식을 보여주고 올바르게 계산하는 방법을 설명합니다.
1. 원래 프롬프트를 제공합니다.

방법은 다음과 같습니다:

- 프롬프트: "Lisa는 사과 7개가 있습니다. 사과 1개를 버리고 Bart에게 사과 4개를 준 다음, Bart가 사과 1개를 돌려줍니다:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice는 사과 5개가 있습니다. 사과 3개를 버리고 Bob에게 사과 2개를 준 다음, Bob이 사과 1개를 돌려줍니다. Alice에게 사과가 몇 개 남았나요?"
  답: 1

다른 예시와 계산 과정을 제시한 다음 원래 프롬프트를 제공하는 식으로 프롬프트를 훨씬 더 길게 작성하자 정답인 1에 도달한 점에 주목하세요.

보시다시피 사고의 연쇄는 매우 강력한 기법입니다.

### 생성된 지식

프롬프트를 구성할 때 자사 데이터를 활용하고 싶은 경우가 많습니다. 프롬프트의 일부는 회사 데이터로 구성하고, 나머지 부분에는 실제로 궁금한 내용을 담고자 할 수 있습니다.

예를 들어 보험업계에 종사한다면 프롬프트는 다음과 같이 작성할 수 있습니다:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

위에서 템플릿을 사용해 프롬프트를 구성하는 방법을 볼 수 있습니다. 템플릿에는 `{{variable}}`로 표시된 여러 변수가 있으며, 이러한 변수는 회사 API의 실제 값으로 대체됩니다.

회사의 콘텐츠로 변수를 대체하면 프롬프트는 다음과 같이 작성될 수 있습니다:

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

이 프롬프트를 LLM에 입력하면 다음과 같은 응답이 생성됩니다:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

보시다시피 생명보험도 제안하는데, 이는 적절하지 않습니다. 이 결과는 허용되는 항목을 더 명확히 하도록 프롬프트를 수정해 최적화해야 한다는 뜻입니다. 약간의 _시행착오_를 거쳐 다음 프롬프트를 만들었습니다:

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

_type_과 _cost_를 추가하고 _restrict_라는 키워드를 사용하면 LLM이 원하는 바를 이해하는 데 도움이 된다는 점에 주목하세요.

그러면 다음과 같은 응답을 얻습니다:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

이 예시의 요점은 _생성된 지식_처럼 기본적인 기법을 사용하더라도 원하는 결과를 얻으려면 대부분의 경우 프롬프트를 최적화해야 한다는 점을 보여주는 것이었습니다.

### 작은 문제부터 큰 문제로

작은 문제부터 큰 문제로 프롬프팅하는 방식은 큰 문제를 하위 문제로 나누는 것입니다. 이렇게 하면 LLM이 큰 문제를 "정복"하는 방법을 안내할 수 있습니다. 예를 들어 데이터 과학 분야에서는 LLM에 다음과 같이 문제를 나누도록 요청할 수 있습니다:

> 프롬프트: 데이터 과학을 수행하는 5단계는 무엇인가요?

AI 어시스턴트는 다음과 같이 답변할 수 있습니다:

1. 데이터 수집
1. 데이터 정리
1. 데이터 분석
1. 데이터 시각화
1. 데이터 발표

### 자기 개선, 결과 비평하기

생성형 AI와 LLM의 출력을 그대로 믿어서는 안 됩니다. 반드시 검증해야 합니다. 결국 LLM은 올바른 내용을 말하는 것이 아니라 다음에 할 가능성이 가장 높은 말을 제시할 뿐입니다. 따라서 LLM에 스스로를 비평하도록 요청하는 것이 좋으며, 이로부터 자기 개선 기법이 도출됩니다.

다음 단계를 따르면 됩니다:

1. LLM에 문제를 해결하도록 요청하는 최초 프롬프트를 입력합니다.
1. LLM이 답변합니다.
1. 답변을 비평하고 AI에 개선을 요청합니다.
1. LLM이 다시 답변합니다. 이번에는 비평을 고려하고 스스로 생각해 낸 해결책을 제안합니다.

원하는 만큼 이 과정을 반복할 수 있습니다.

이 기법을 사용한 예시는 다음과 같습니다:

> 프롬프트: "products 및 customers 경로가 있는 Python Web API를 만드세요"

AI 답변:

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

> 프롬프트: 위 코드의 개선 사항 3가지를 제안하세요

AI 답변:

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

보시다시피 위의 AI 응답은 첫 번째 답변을 비평한 덕분에 처음 제안한 코드를 개선하고 있습니다.

### 마이유틱 프롬프팅

마이유틱 프롬프팅은 자기 개선과 비슷한 기법이지만, LLM에 스스로 설명하도록 요청하는 데 더 중점을 둡니다. 목표는 LLM 출력의 모순을 줄여 올바른 답변에 도달하도록 하는 것입니다. 다음 절차를 따릅니다:

1. LLM에 질문에 답하도록 요청합니다.
1. 답변의 각 부분에 대해 더 자세히 설명하도록 LLM에 요청합니다.
1. 모순이 있다면 모순된 부분을 제외합니다.

모든 부분을 검토하고 답변에 만족할 때까지 2단계와 3단계를 반복합니다.

다음은 프롬프트 예시입니다:

> 프롬프트: 팬데믹을 완화하기 위한 위기 계획을 5단계로 만들려면 어떻게 해야 하나요?
> LLM 답변:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

5단계가 제시되었지만, 이 내용이 맞는지 확인할 수 있을까요? 각 단계를 설명해 달라고 LLM에 요청해 보겠습니다:

> 프롬프트: 첫 번째 단계를 더 자세히 설명해 주세요. 팬데믹으로 인한 위험은 구체적으로 무엇인가요?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

이제 LLM의 답변이 정확한지 확인해야 합니다. 따라서 첫 번째 위험을 더 자세히 설명하도록 요청하고, 위의 답변과 일치하는지 살펴봅니다:

> 프롬프트: 팬데믹에서 가장 큰 위험은 무엇이며, 그 이유는 무엇인가요?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 팬데믹에서 가장 큰 위험 두 가지는 무엇인가요?

```text
The two biggest risks are loss of life and loss of business.
```

이제 LLM은 일관된 답변을 하며 "생명"과 "사업"을 가장 큰 두 가지 위험으로 언급합니다. 다음 단계로 넘어가도 괜찮겠다는 어느 정도의 확신을 얻을 수 있습니다. 하지만 LLM을 맹목적으로 믿어서는 안 되며, 항상 출력을 검증해야 합니다.

## 출력 다양화하기

LLM은 본질적으로 비결정론적이므로 같은 프롬프트를 실행할 때마다 서로 다른 결과를 얻습니다. 예를 들어 다음 프롬프트를 사용해 보세요:

> "Python Web API 코드를 생성하세요"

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

같은 프롬프트를 다시 실행하면 약간 다른 응답이 생성됩니다:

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

> 그렇다면 출력이 달라지는 것이 문제인가요?

하려는 작업에 따라 다릅니다. 특정한 응답을 원한다면 문제가 됩니다. "지리에 관한 질문 3개를 아무거나 생성하세요"처럼 다양한 출력을 허용한다면 문제가 되지 않습니다.

### temperature를 사용해 출력 다양화하기

좋습니다. 이제 출력을 더 예측 가능하게, 즉 더 결정론적으로 제한하기로 했습니다. 어떻게 하면 될까요?

temperature는 0에서 1 사이의 값입니다. 0은 가장 결정론적이고 1은 가장 다양합니다. 기본값은 0.7입니다. temperature를 0.1로 설정하고 같은 프롬프트를 두 번 실행하면 어떻게 되는지 살펴보겠습니다:

> "Python Web API 코드를 생성하세요"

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

프롬프트를 다시 실행하면 다음 결과를 얻습니다:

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

이 두 출력의 차이는 아주 작습니다. 이번에는 반대로 temperature를 0.9로 설정해 보겠습니다:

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

그리고 temperature 값을 0.9로 설정해 두 번째로 시도한 결과입니다:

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

보시다시피 결과가 이보다 더 다양할 수는 없을 것입니다.

> 참고로 top-k, top-p, repetition penalty, length penalty, diversity penalty처럼 출력을 다양하게 바꾸는 매개변수가 더 있지만, 이 교육 과정의 범위에는 포함되지 않습니다.

## 모범 사례

원하는 것을 얻기 위해 적용할 수 있는 방법은 많습니다. 프롬프팅을 점점 더 많이 하다 보면 자신만의 스타일을 찾게 될 것입니다.

지금까지 살펴본 기법 외에도 LLM에 프롬프트를 작성할 때 고려할 만한 좋은 방법들이 있습니다.

고려할 만한 좋은 방법은 다음과 같습니다.

- **맥락을 구체적으로 지정하세요**. 맥락은 중요합니다. 분야, 주제 등을 구체적으로 지정할수록 더 좋습니다.
- 출력을 제한하세요. 특정 개수의 항목이나 특정 길이를 원한다면 이를 지정하세요.
- **무엇을 원하는지와 어떻게 원하는지를 모두 지정하세요**. 원하는 내용과 원하는 방식을 모두 언급해야 한다는 점을 기억하세요. 예를 들어 "products와 customers 경로가 있는 Python Web API를 만들고, 파일 3개로 나누세요"라고 할 수 있습니다.
- **템플릿을 사용하세요**. 회사의 데이터를 프롬프트에 추가하고 싶을 때가 많습니다. 템플릿을 사용하면 됩니다. 템플릿에는 실제 데이터로 대체할 변수가 포함될 수 있습니다.
- **맞춤법을 정확히 지키세요**. LLM이 올바른 답변을 제공할 수도 있지만, 맞춤법을 정확히 지키면 더 나은 답변을 얻을 수 있습니다.

## 과제

저장소 루트에서 Flask 과제와 참조 솔루션의 종속성을 설치하세요.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

저장소 루트에서 스타터를 실행하세요.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

다음은 Flask를 사용해 간단한 API를 만드는 방법을 보여 주는 Python 코드입니다.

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

GitHub Copilot이나 ChatGPT 같은 AI 어시스턴트를 사용하고 "자기 개선(self-refine)" 기법을 적용해 코드를 개선하세요.

## 솔루션

코드에 적절한 프롬프트를 추가해 과제를 해결해 보세요.

> [!TIP]
> 개선을 요청하는 프롬프트를 작성하세요. 개선 사항의 개수를 제한하는 것이 좋습니다. 아키텍처, 성능, 보안 등 특정 방식으로 개선해 달라고 요청할 수도 있습니다.

[솔루션](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

스타터 서버를 중지한 후, 같은 Python 환경에서 솔루션을 실행하세요.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 지식 확인

사고의 사슬(chain-of-thought) 프롬프팅을 사용하는 이유는 무엇인가요? 올바른 답변 1개와 잘못된 답변 2개를 보여 주세요.

1. LLM에게 문제를 해결하는 방법을 가르치기 위해서.
1. B, LLM에게 코드에서 오류를 찾도록 가르치기 위해서.
1. C, LLM이 여러 가지 해결책을 생각해 내도록 지시하기 위해서.

A: 1입니다. 사고의 사슬은 LLM에 일련의 단계와 유사한 문제, 그리고 그 문제들을 해결한 방법을 제공해 문제를 해결하는 방법을 보여 주는 것이기 때문입니다.

## 🚀 도전 과제

과제에서 자기 개선 기법을 사용했습니다. 지금까지 만든 프로그램 중 아무거나 선택해 어떤 개선을 적용하고 싶은지 생각해 보세요. 이제 자기 개선 기법을 사용해 제안한 변경 사항을 적용하세요. 결과가 더 나아졌다고 생각하나요, 아니면 나빠졌다고 생각하나요?

## 잘하셨습니다! 계속 학습하세요

이 강의를 마친 후에는 [생성형 AI 학습 모음](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)을 확인하고 생성형 AI 지식을 계속 넓혀 보세요!

6강으로 이동해 [텍스트 생성 앱 만들기](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)를 통해 프롬프트 엔지니어링 지식을 적용해 보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->