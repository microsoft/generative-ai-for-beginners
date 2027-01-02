# 高度なプロンプトの作成

[![高度なプロンプトの作成](../../../translated_images/ja/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

前の章で学んだことを振り返ってみましょう。

> プロンプト _エンジニアリング_ とは、次のようにして <strong>より関連性の高い応答をモデルから引き出す</strong> プロセスです。より有用な指示やコンテキストを与えることで実現します。

プロンプトの作成には、関連するコンテキストを与えてプロンプトを組み立てることと、 _最適化_, プロンプトを段階的に改善すること、という2つのステップがあります。

ここまでで、プロンプトの書き方について基本的な理解は得られましたが、さらに深く学ぶ必要があります。この章では、さまざまなプロンプトを試すだけでなく、あるプロンプトが別のプロンプトより優れている理由も理解していきます。あらゆるLLMに応用できる基本的なテクニックに従って、プロンプトを作成する方法を学びます。

## はじめに

この章では、次のトピックを取り上げます。

- さまざまなテクニックをプロンプトに適用して、プロンプトエンジニアリングの知識を深める。
- 出力に変化をつけるためのプロンプトの設定。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- プロンプトの結果を改善するプロンプトエンジニアリングのテクニックを適用する。
- 変化のある出力、または決定論的な出力を得るためにプロンプトを作成する。

## プロンプトエンジニアリング

プロンプトエンジニアリングとは、望ましい結果を生み出すプロンプトを作成することです。プロンプトエンジニアリングは、単にテキストプロンプトを書くことだけではありません。プロンプトエンジニアリングは工学分野というより、望む結果を得るために応用できる一連のテクニックです。

### プロンプトの例

次のような基本的なプロンプトを考えてみましょう。

> 地理に関する質問を10個作成してください。

このプロンプトでは、実際にはさまざまなプロンプトテクニックを適用しています。

詳しく見てみましょう。

- <strong>コンテキスト</strong>, 「地理」に関する内容にするよう指定しています。
- <strong>出力の制限</strong>, 質問を10個以内にするよう求めています。

### 単純なプロンプトの限界

望む結果が得られるとは限りません。質問は生成されますが、地理は幅広いテーマであり、次のような理由から、求める内容にならないことがあります。

- <strong>幅広いテーマ</strong>, 国、首都、川など、どの内容になるか分かりません。
- <strong>形式</strong>, 質問を特定の形式で出力したい場合はどうでしょうか？

ご覧のように、プロンプトを作成する際には考慮すべきことがたくさんあります。

これまでは単純なプロンプトの例を見てきましたが、生成AIには、さまざまな職種や業界の人々を支援するために、さらに多くのことができます。次に、基本的なテクニックをいくつか見ていきましょう。

### プロンプト作成のテクニック

まず、プロンプト作成はLLMの _創発的な_ 特性であることを理解する必要があります。つまり、モデルに組み込まれた機能ではなく、モデルを使う中で見いだされるものです。

LLMにプロンプトを与えるために使える基本的なテクニックがあります。見ていきましょう。

- <strong>ゼロショットプロンプティング</strong>, これは最も基本的なプロンプト作成方法です。LLMの学習データだけに基づいて応答を求める、単一のプロンプトを使います。
- <strong>少数ショットプロンプティング</strong>, この方法では、1つ以上の例を提示してLLMを導き、その例を参考にして応答を生成させます。
- <strong>思考の連鎖</strong>, この方法では、問題をどのように段階に分けて解くかをLLMに指示します。
- <strong>生成知識</strong>, プロンプトへの応答を改善するために、生成した事実や知識をプロンプトに追加できます。
- <strong>簡単な問題から難しい問題へ</strong>, 思考の連鎖と同様に、このテクニックでは問題を一連のステップに分解し、それらを順番に実行するよう求めます。
- <strong>自己改善</strong>, このテクニックでは、LLMの出力を批評し、改善するよう求めます。
- <strong>問答法プロンプティング</strong>. ここで目指すのは、LLMの回答が正しいことを確かめるため、回答のさまざまな部分について説明を求めることです。これは自己改善の一種です。

### ゼロショットプロンプティング

このプロンプト作成方法はとてもシンプルで、単一のプロンプトだけで構成されます。LLMについて学び始めたときに使うのは、おそらくこの方法でしょう。例を見てみましょう。

- プロンプト：「代数とは何ですか？」
- 回答：「代数は、数学記号とそれらの記号を操作する規則を研究する数学の一分野です。」

### 少数ショットプロンプティング

このプロンプト作成方法では、依頼とともにいくつかの例を提示してモデルを助けます。タスク固有のデータを追加した単一のプロンプトで構成されます。例を見てみましょう。

- プロンプト：「シェイクスピア風の詩を書いてください。シェイクスピア風のソネットの例をいくつか示します。
  ソネット18番：「君を夏の日にたとえようか。君はそれよりも美しく、穏やかだ……」
  ソネット116番：「真実の心と心との結婚に、障害を認めるな。変化によって変わるものは、愛ではない……」
  ソネット132番：「君の目を愛している。君の目は私を哀れむように、君の心が私を苦しめていると知りながら、軽蔑の眼差しを向ける……」
  では、月の美しさについてソネットを書いてください。」
- 回答：「空には月が柔らかく輝き、銀色の光が優雅な輝きを放つ……」

例は、望ましい出力のコンテキスト、形式、またはスタイルをLLMに伝えます。モデルが特定のタスクを理解し、より正確で関連性の高い応答を生成するのに役立ちます。

### 思考の連鎖

思考の連鎖は、LLMを一連のステップに沿って導く、とても興味深いテクニックです。何かのやり方をLLMが理解できるように指示するのが狙いです。思考の連鎖を使う場合と使わない場合の例を見てみましょう。

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLMは5と答えますが、これは誤りです。計算すると正解はリンゴ1個です (5 -3 -2 + 1 = 1).

では、LLMに正しく解かせるにはどうすればよいでしょうか？

思考の連鎖を試してみましょう。思考の連鎖を適用するには、次のようにします。

1. LLMに似た例を提示する。
1. 計算過程と、正しい計算方法を示す。
1. 元のプロンプトを提示する。

次のようにします。

- プロンプト：「リサはリンゴを7個持っています。1個を捨て、バートに4個あげると、バートが1個返してくれます。
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  アリスはリンゴを5個持っています。3個を捨て、ボブに2個あげると、ボブが1個返してくれます。アリスのリンゴは何個ですか？」
  回答：1

別の例と計算過程を加えてから元のプロンプトを提示することで、プロンプトが大幅に長くなっていますが、正解の1にたどり着いている点に注目してください。

ご覧のように、思考の連鎖は非常に強力なテクニックです。

### 生成知識

プロンプトを作成するとき、自社のデータを使いたい場合はよくあります。プロンプトの一部には会社の情報を含め、残りの部分には実際に尋ねたい内容を含めます。

たとえば、保険業界で使うプロンプトは次のようになります。

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上の例では、テンプレートを使ってプロンプトを作成しています。テンプレートには複数の変数があり、 `{{variable}}`で表されます。これらの変数は、会社のAPIから取得した実際の値に置き換えられます。

会社のコンテンツで変数を置き換えると、プロンプトは次のようになります。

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

このプロンプトをLLMに入力すると、次のような応答が生成されます。

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

ご覧のように、本来挙げるべきではない生命保険も提案されています。この結果から、許可する内容をより明確にするようプロンプトを変更し、最適化する必要があると分かります。何度か _試行錯誤した結果_, 次のプロンプトにたどり着きます。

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

を追加したこと、 _種類_ と _費用_ 、さらにキーワード _制限する_ を使ったことで、LLMは求めている内容を理解しやすくなっています。

すると、次の応答が得られます。

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

この例で示したかったのは、 _生成知識_, のような基本的なテクニックを使っていても、望む結果を得るには多くの場合、プロンプトを最適化する必要があるということです。

### 簡単な問題から難しい問題へ

簡単な問題から難しい問題へ進むプロンプト作成の考え方は、大きな問題を小さな問題に分解することです。そうすることで、大きな問題を「攻略」する方法をLLMに導けます。たとえばデータサイエンスでは、LLMに問題を次のように分解させるとよいでしょう。

> プロンプト：データサイエンスを5つのステップで実行するには？

AIアシスタントは次のように回答します。

1. データを収集する
1. データをクレンジングする
1. データを分析する
1. データを図表化する
1. データを発表する

### 自己改善と結果の批評

生成AIやLLMの出力をそのまま信頼することはできません。検証する必要があります。結局のところ、LLMが提示しているのは、正しい内容ではなく、次に続く可能性が最も高い内容にすぎません。そのため、LLM自身に批評させるのがよい方法であり、これが自己改善のテクニックにつながります。

この方法では、次のステップに従います。

1. 問題を解くようLLMに依頼する最初のプロンプト
1. LLMが回答する
1. 回答を批評し、AIに改善を求める
1. LLMが再度回答する。このときは批評を考慮し、自ら考えた解決策を提案する

このプロセスは、必要なだけ繰り返すことができます。

このテクニックを使った例を見てみましょう。

> プロンプト：「productsとcustomersのルートを持つPython Web APIを作成してください」

AIの回答：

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

> プロンプト：上記のコードの改善点を3つ提案してください

AIの回答：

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

ご覧のように、最初の回答を批評したことで、上記のAIの応答は最初に提案されたコードを改善しています。

### 問答法プロンプティング

問答法プロンプティングは自己改善に似たテクニックですが、LLMに自分の回答を説明させることに重点を置いています。目的は、LLMの出力における矛盾を減らし、正しい回答にたどり着けるようにすることです。次の手順に従います。

1. LLMに質問への回答を求める
1. 回答の各部分について、詳しい説明をLLMに求める
1. 矛盾がある場合は、矛盾している部分を取り除く

すべての部分を確認し、回答に納得できるまで、2と3を繰り返す

プロンプトの例を見てみましょう。

> プロンプト：パンデミックを軽減するための危機対応計画を5つのステップで作成するには？
> LLMの回答：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

5つのステップが示されていますが、正しいかどうか確認できるでしょうか？各ステップについてLLMに説明を求めてみましょう。

> プロンプト：最初のステップを詳しく説明してください。パンデミックのリスクを詳しく教えてください。

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

この時点では、LLMの回答が正しいか確認するため、最初のリスクについて詳しい説明を求め、先ほどの回答と矛盾しないことを期待します。

> プロンプト：パンデミックでは、最大のリスクは何ですか？その理由も教えてください。

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> パンデミックにおける最大のリスクを2つ挙げてください。

```text
The two biggest risks are loss of life and loss of business.
```

この時点で、LLMの回答には一貫性があり、最大のリスクとして「命」と「ビジネス」を挙げています。次のステップに進み、ある程度の確信を持つことができます。ただし、LLMを盲目的に信頼すべきではありません。出力は必ず検証しましょう。

## 出力に変化をつける

LLMは本質的に非決定的であり、同じプロンプトを実行するたびに異なる結果が得られます。たとえば、次のプロンプトを試してみてください。

> 「Python Web APIのコードを生成してください」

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

> では、出力に変化があることは問題なのでしょうか？

何をしようとしているかによります。特定の応答が必要なら問題です。「地理に関する質問を何でも3つ生成してください」のように、出力に変化があってもよい場合は問題ありません。

### 温度を使って出力に変化をつける

では、出力をより予測しやすく、つまりより決定論的にするために、制限を設けたいとします。どうすればよいでしょうか？

温度は0から1までの値で、0が最も決定論的、1が最も変化に富む出力になります。既定値は0.7です。温度を0.1に設定し、同じプロンプトを2回実行するとどうなるか見てみましょう。

> 「Python Web APIのコードを生成してください」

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

この2つの出力には、ごくわずかな違いしかありません。今度は逆に、温度を0.9に設定してみましょう。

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

そして、温度の値を0.9にして2回目の試行を行います。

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

ご覧のように、結果は大きく異なっています。

> 出力を変化させるために変更できるパラメーターはほかにもあります。top-k、top-p、反復ペナルティ、長さペナルティ、多様性ペナルティなどですが、これらはこのカリキュラムの対象範囲外です。

## ベストプラクティス

望む結果を得るために試せる手法はたくさんあります。プロンプトを使い続けるうちに、自分なりのスタイルが見つかるでしょう。

これまでに取り上げたテクニックに加えて、LLMにプロンプトを入力する際に考慮すべき、いくつかの優れた実践方法があります。

考慮すべき優れた実践方法をいくつか紹介します。

- <strong>コンテキストを指定する</strong>. コンテキストは重要です。分野やトピックなどを詳しく指定するほど、より良い結果が得られます。
- 出力を制限する。項目数や文字数を指定したい場合は、その条件を明記しましょう。
- **何を、どのようにするかを指定する**. 何をしてほしいかだけでなく、どのようにしてほしいかも伝えましょう。たとえば、「productsとcustomersのルートを持つPython Web APIを作成し、3つのファイルに分割してください」のように指定します。
- <strong>テンプレートを使う</strong>. 多くの場合、会社のデータをプロンプトに組み込みたいでしょう。そのためにテンプレートを使います。テンプレートには、実際のデータに置き換える変数を含めることができます。
- <strong>正しいスペルを使う</strong>. スペルが間違っていてもLLMは正しい回答を返すことがありますが、正しいスペルを使えば、より良い回答が得られます。

## 課題

リポジトリのルートから、Flaskの課題と参考解答に必要な依存関係をインストールしてください。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

リポジトリのルートからスターターを実行してください。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flaskを使ってシンプルなAPIを構築するPythonコードを紹介します。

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

GitHub CopilotやChatGPTのようなAIアシスタントを使い、「self-refine」テクニックを適用してコードを改善しましょう。

## 解答

コードに適切なプロンプトを追加して、課題に取り組んでみてください。

> [!TIP]
> コードの改善を依頼するプロンプトを作成しましょう。改善点の数を制限するとよいでしょう。また、アーキテクチャ、パフォーマンス、セキュリティなど、特定の観点から改善するよう依頼することもできます。

[解答](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

スターターサーバーを停止した後、同じPython環境を使って解答を実行してください。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 理解度チェック

chain-of-thoughtプロンプトを使うのはなぜですか？正しい回答を1つと、誤った回答を2つ示してください。

1. LLMに問題の解き方を教えるため。
1. B、LLMにコードのエラーを見つける方法を教えるため。
1. C、LLMにさまざまな解決策を考えさせるため。

A：1。chain-of-thoughtは、一連の手順と、類似した問題およびその解決方法を示すことで、問題の解き方をLLMに教えることだからです。

## 🚀 チャレンジ

課題ではself-refineテクニックを使いました。これまでに作成したプログラムを1つ選び、どのような改善を加えたいか考えてみましょう。次に、self-refineテクニックを使って、提案した変更を適用してください。結果はどうでしたか？良くなりましたか、それとも悪くなりましたか？

## よくできました! 学習を続けましょう

このレッスンを終えたら、ぜひこちらをご覧ください： [生成AI学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 生成AIに関する知識をさらに深めるために!

レッスン6に進み、プロンプトエンジニアリングの知識を活用して [テキスト生成アプリを構築しましょう](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->