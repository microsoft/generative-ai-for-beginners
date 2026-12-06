# 高度なプロンプトの作成

[![高度なプロンプトの作成](../../../translated_images/ja/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

前の章で学んだことを振り返ってみましょう。

> プロンプト _エンジニアリング_ とは、より役立つ指示やコンテキストを提供して、<strong>より関連性の高い応答をモデルから引き出す</strong>プロセスです。

プロンプトを書くには、関連するコンテキストを提供してプロンプトを構成することと、プロンプトを徐々に改善する方法である _最適化_ の2つのステップがあります。

ここまでで、プロンプトの書き方について基本的な理解が得られましたが、さらに深く掘り下げていく必要があります。この章では、さまざまなプロンプトを試すことから、あるプロンプトが別のプロンプトより優れている理由の理解へと進みます。あらゆる LLM に適用できる基本的なテクニックに従ってプロンプトを構成する方法を学びます。

## はじめに

この章では、次のトピックを取り上げます。

- さまざまなテクニックをプロンプトに適用して、プロンプトエンジニアリングの知識を深める。
- 出力を変化させるためにプロンプトを設定する。

## 学習目標

このレッスンを修了すると、次のことができるようになります。

- プロンプトの結果を改善するプロンプトエンジニアリングのテクニックを適用する。
- 多様な出力、または決定論的な出力を得るためのプロンプトを作成する。

## プロンプトエンジニアリング

プロンプトエンジニアリングとは、望ましい結果を生み出すプロンプトを作成するプロセスです。プロンプトエンジニアリングは、単にテキストプロンプトを書くことにとどまりません。プロンプトエンジニアリングは工学分野というより、望ましい結果を得るために適用できる一連のテクニックです。

### プロンプトの例

次のような基本的なプロンプトを考えてみましょう。

> 地理に関する質問を10個生成してください。

このプロンプトでは、実際にはさまざまなプロンプトテクニックを適用しています。

これを分解してみましょう。

- <strong>コンテキスト</strong>。「地理」に関する内容であることを指定しています。
- <strong>出力の制限</strong>。質問を10個以内にするよう求めています。

### シンプルなプロンプトの限界

望ましい結果が得られる場合もあれば、得られない場合もあります。質問は生成されますが、地理は大きなトピックであり、次の理由から求めているものが得られない可能性があります。

- <strong>大きなトピック</strong>。国、首都、川など、どの分野についての質問になるか分かりません。
- <strong>形式</strong>。質問を特定の形式で出力してほしい場合はどうでしょうか。

ご覧のとおり、プロンプトを作成する際には考慮すべきことがたくさんあります。

ここまではシンプルなプロンプトの例を見てきましたが、生成 AI は、さまざまな役割や業界の人々を支援するために、さらに多くのことができます。次に、いくつかの基本的なテクニックを見ていきましょう。

### プロンプト作成のテクニック

まず、プロンプト作成は LLM の _創発的_ な特性であり、モデルに組み込まれた機能ではなく、モデルを使う中で発見するものだと理解する必要があります。

LLM にプロンプトを与える際に使える基本的なテクニックがいくつかあります。それらを見ていきましょう。

- <strong>ゼロショットプロンプティング</strong>。これは最も基本的な形式のプロンプト作成です。LLM の学習データのみに基づいた応答を求める、単一のプロンプトです。
- <strong>フューショットプロンプティング</strong>。この形式のプロンプト作成では、1つ以上の例を提示して LLM を導き、それを参考にして応答を生成させます。
- <strong>思考の連鎖</strong>。この形式のプロンプト作成では、問題を手順に分解する方法を LLM に指示します。
- <strong>生成知識</strong>。プロンプトの応答を改善するために、プロンプトに加えて生成された事実や知識を提供できます。
- <strong>簡単な問題から難しい問題へ</strong>。思考の連鎖と同様に、このテクニックでは問題を一連の手順に分解し、その後、それらの手順を順番に実行するよう求めます。
- <strong>自己改善</strong>。このテクニックでは、LLM の出力を批評した後、改善するよう求めます。
- <strong>マイエウティックプロンプティング</strong>。ここでは、LLM の回答が正しいことを確かめるために、回答のさまざまな部分について説明するよう求めます。これは自己改善の一形態です。

### ゼロショットプロンプティング

この形式のプロンプト作成はとてもシンプルで、単一のプロンプトで構成されます。LLM について学び始めたときに、おそらく使っているテクニックでしょう。例を見てみましょう。

- プロンプト: "代数学とは何ですか？"
- 回答: "代数学は、数学記号とその記号を操作する規則を研究する数学の一分野です。"

### フューショットプロンプティング

この形式のプロンプト作成では、依頼とともにいくつかの例を示すことでモデルを支援します。タスク固有のデータを追加した単一のプロンプトで構成されます。例を見てみましょう。

- プロンプト: "シェイクスピアの作風で詩を書いてください。シェイクスピアのソネットの例をいくつか示します。:
  ソネット18番: 'あなたを夏の一日にたとえようか。あなたはより美しく、より穏やかだ...'
  ソネット116番: '真実の心の結びつきに障害などあってはならない。変化を見れば変わってしまう愛は、愛ではない...'
  ソネット132番: 'あなたの目を愛している。そして私を哀れむようなその目は、あなたの心が私を軽蔑して苦しめていると知っている...'
  では、月の美しさについてソネットを書いてください。"
- 回答: "空に月がそっと輝き、銀色の光が優雅な恵みを投げかける..."

例を示すことで、望ましい出力のコンテキスト、形式、またはスタイルを LLM に伝えられます。例は、モデルが特定のタスクを理解し、より正確で関連性の高い応答を生成するのに役立ちます。

### 思考の連鎖

思考の連鎖は、LLM に一連の手順を踏ませるテクニックであり、とても興味深いものです。何かのやり方を理解できるような方法で LLM に指示することが目的です。思考の連鎖を使う場合と使わない場合の次の例を考えてみましょう。

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM は 5 と回答しますが、これは正しくありません。計算式 (5 -3 -2 + 1 = 1) から、正解はリンゴ1個です。

では、LLM に正しく実行する方法をどのように教えればよいでしょうか。

思考の連鎖を試してみましょう。思考の連鎖を適用する手順は次のとおりです。

1. LLM に類似した例を提示する。
1. 計算と、正しく計算する方法を示す。
1. 元のプロンプトを提示する。

次のようにします。

- プロンプト: "リサはリンゴを7個持っています。リンゴを1個投げ、バー​​トにリンゴを4個渡し、バートから1個返してもらいます。
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  アリスはリンゴを5個持っています。リンゴを3個投げ、ボブに2個渡し、ボブから1個返してもらいます。アリスのリンゴは何個になりますか？"
  回答: 1

別の例と計算を示してから元のプロンプトを提示するため、プロンプトが大幅に長くなっていることに注目してください。そして、正解の1にたどり着きます。

ご覧のとおり、思考の連鎖は非常に強力なテクニックです。

### 生成知識

多くの場合、プロンプトを構成するときは、自社のデータを使いたいと考えるでしょう。プロンプトの一部を会社の情報にし、もう一方の部分を関心のある実際のプロンプトにしたい場合があります。

例として、保険業界にいる場合、プロンプトは次のようになります。

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上の例では、テンプレートを使ってプロンプトを構成する方法が示されています。テンプレートには `{{variable}}` で示される複数の変数があり、会社の API から取得した実際の値に置き換えられます。

会社のコンテンツで変数を置き換えた後のプロンプトの例を示します。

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

このプロンプトを LLM に入力すると、次のような応答が生成されます。

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

ご覧のとおり、本来は提案すべきではない生命保険も提案しています。この結果は、何が許可されるのかをより明確にするためにプロンプトを変更し、最適化する必要があることを示しています。何度か _試行錯誤_ した結果、次のプロンプトにたどり着きます。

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

_type_ と _cost_ を追加し、キーワード _restrict_ も使用することで、LLM がこちらの意図を理解しやすくなることに注目してください。

すると、次の応答が得られます。

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

この例の目的は、_生成知識_ のような基本的なテクニックを使っていても、望ましい結果を得るためには、ほとんどの場合プロンプトを最適化する必要があることを示すことでした。

### 簡単な問題から難しい問題へ

簡単な問題から難しい問題へと進むプロンプティングの考え方は、大きな問題を小さな問題に分解することです。そうすることで、大きな問題を「解決」する方法を LLM に導くことができます。データサイエンスは良い例で、LLM に次のように問題を分解させることができます。

> プロンプト: データサイエンスを5つのステップで実行するには？

AI アシスタントは次のように回答します。

1. データを収集する
1. データをクリーンアップする
1. データを分析する
1. データをプロットする
1. データを提示する

### 自己改善、結果の批評

生成 AI や LLM の出力は、うのみにできません。検証する必要があります。結局のところ、LLM は正しいことではなく、次に言う可能性が最も高いことを提示しているにすぎません。そのため、LLM に自らを批評させるのがよい方法です。これが自己改善のテクニックにつながります。

このテクニックは、次の手順で進めます。

1. LLM に問題を解決するよう求める初期プロンプトを入力する
1. LLM が回答する
1. 回答を批評し、改善するよう AI に求める
1. LLM が再び回答する。このとき、批評を考慮し、自ら考案した解決策を提示する

このプロセスは、好きなだけ繰り返すことができます。

このテクニックを使った例を示します。

> プロンプト: "products と customers のルートを持つ Python Web API を作成してください"

AI の回答:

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

> プロンプト: 上記のコードの改善点を3つ提案してください

AI の回答:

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

ご覧のとおり、最初の回答を批評したことで、上記の AI の応答は最初に提案されたコードを改善しています。

### マイエウティックプロンプティング

マイエウティックプロンプティングは自己改善に似たテクニックですが、LLM に自分自身について説明させることに重点を置いています。目的は、LLM の出力における矛盾を減らし、正しい回答にたどり着けるようにすることです。次の手順で進めます。

1. LLM に質問への回答を求める
1. 回答の各部分について、より詳しく説明するよう LLM に求める
1. 矛盾がある場合は、矛盾している部分を除外する

すべての部分を確認し、回答に納得するまで手順2と3を繰り返します。

プロンプトの例を示します。

> プロンプト: パンデミックを緩和するための危機対応計画を5つのステップで作成するにはどうすればよいですか？
> LLM の回答:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

5つのステップが特定されましたが、これが正しいかどうか判断できるでしょうか。各ステップについて説明するよう LLM に求めてみましょう。

> プロンプト: 最初のステップをより詳しく説明してください。パンデミックにおけるリスクを詳しく教えてください。

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

この時点で、LLM の回答が正しいか確認するために、最初のリスクについてより詳しく説明するよう求め、上記の回答と矛盾しないことを期待します。

> プロンプト: パンデミックで最大のリスクは何ですか？その理由も教えてください。

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> パンデミックにおける最大のリスクを2つ挙げてください。

```text
The two biggest risks are loss of life and loss of business.
```

この時点で、LLM の回答に矛盾はなく、上位2つのリスクとして「生命」と「ビジネス」を挙げています。次のステップに進んでも、かなり自信を持てるでしょう。ただし、LLM を盲目的に信頼してはいけません。必ず出力を検証する必要があります。

## 出力を変化させる

LLM は本質的に非決定論的であり、同じプロンプトを実行しても毎回異なる結果が得られます。たとえば、次のプロンプトを試してみてください。

> "Python Web API のコードを生成してください"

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

同じプロンプトをもう一度実行すると、少し異なる応答が生成されます。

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

> では、出力が変化することは問題でしょうか？

何をしようとしているかによります。特定の応答が必要な場合は問題です。「地理に関する質問を任意に3つ生成してください」のように、出力が変化してもよい場合は問題ありません。

### 温度を使って出力を変化させる

では、出力を制限してより予測しやすく、つまり、より決定論的にしたいとします。それにはどうすればよいでしょうか？

温度は0から1までの値で、0が最も決定論的で、1が最も多様な出力になります。既定値は0.7です。温度を0.1に設定して同じプロンプトを2回実行すると、どうなるか見てみましょう。

> "Python Web API のコードを生成してください"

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

プロンプトをもう一度実行すると、次の結果が得られます。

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

この2つの出力には、わずかな違いしかありません。今度は逆に、温度を0.9に設定してみましょう。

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

そして、温度を0.9に設定した2回目の試行結果です。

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

ご覧のとおり、結果は非常に多様です。

> 注: top-k、top-p、反復ペナルティ、長さペナルティ、多様性ペナルティなど、出力を変化させるために変更できるパラメーターは他にもありますが、これらはこのカリキュラムの対象外です。

## ベストプラクティス

望むものを得るために試せる手法はたくさんあります。プロンプトを使えば使うほど、自分なりのスタイルが見つかるでしょう。

これまでに取り上げたテクニックに加えて、LLMにプロンプトを与える際に考慮すべき、いくつかの優れた実践方法があります。

考慮すべき優れた実践方法をいくつか紹介します。

- <strong>コンテキストを指定する</strong>。コンテキストは重要です。分野やトピックなどを詳しく指定するほど、より良い結果が得られます。
- 出力を制限する。項目数や長さを指定したい場合は、それを明記してください。
- **何を、どのようにするかを両方指定する**。何を望むかだけでなく、どのようにしてほしいかも忘れずに伝えましょう。たとえば、「products と customers のルートを持つ Python Web API を作成し、3 つのファイルに分割してください」のように指定します。
- <strong>テンプレートを使う</strong>。自社のデータをプロンプトに含めたい場合がよくあります。その際はテンプレートを使いましょう。テンプレートには、実際のデータに置き換える変数を含めることができます。
- <strong>正しく綴る</strong>。LLMは正しい回答を返してくれるかもしれませんが、正しい綴りで入力すれば、より良い回答が得られます。

## 課題

リポジトリのルートから、Flaskの課題と参考解答の依存関係をインストールしてください。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

リポジトリのルートからスターターを実行してください。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flaskを使ってシンプルなAPIを構築する方法を示すPythonコードを紹介します。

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

GitHub CopilotやChatGPTのようなAIアシスタントを使い、「自己改善」テクニックを適用してコードを改善してください。

## 解答

コードに適切なプロンプトを追加して、課題を解いてみてください。

> [!TIP]
> 改善を依頼するプロンプトを作成しましょう。改善の数を制限するのがおすすめです。また、アーキテクチャ、パフォーマンス、セキュリティなど、特定の観点から改善するよう依頼することもできます。

[解答](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

スターターサーバーを停止した後、同じPython環境を使って解答を実行してください。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 理解度チェック

なぜ思考の連鎖を促すプロンプトを使うのでしょうか？正しい回答を1つ、誤った回答を2つ示してください。

1. 問題の解き方をLLMに教えるため。
1. B、コード内のエラーを見つけるようLLMに教えるため。
1. C、さまざまな解決策を考え出すようLLMに指示するため。

A: 1。思考の連鎖とは、一連の手順や類似した問題とその解決方法を示すことで、問題の解き方をLLMに教えることだからです。

## 🚀 チャレンジ

課題では、自己改善テクニックを使いました。これまでに作成したプログラムをどれでも1つ選び、どのような改善を加えたいか考えてみましょう。次に、自己改善テクニックを使って、提案した変更を適用してください。結果についてどう思いましたか？良くなりましたか、それとも悪くなりましたか？

## よくできました！学習を続けましょう

このレッスンを終えたら、[生成AI学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)を確認して、生成AIに関する知識をさらに深めましょう！

レッスン6に進み、[テキスト生成アプリを構築する](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)ことで、プロンプトエンジニアリングの知識を活用しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->