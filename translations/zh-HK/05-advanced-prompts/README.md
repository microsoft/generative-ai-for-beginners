# 建立進階提示詞

[![建立進階提示詞](../../../translated_images/zh-HK/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

讓我們重溫上一章的一些學習內容：

> 提示詞 _工程_ 是我們透過以下方式 <strong>引導模型提供更切合需要的回應</strong> 方法是提供更有用的指示或背景資訊。

編寫提示詞亦有兩個步驟：透過提供相關背景資訊來構建提示詞，以及 _最佳化_, 即逐步改善提示詞。

到目前為止，我們對如何編寫提示詞已有一些基本認識，但還需要深入探討。在本章中，你將從嘗試各種提示詞，進而了解為何某個提示詞比另一個更好。你會學習如何運用一些基本技巧來構建提示詞，而這些技巧適用於任何 LLM。

## 簡介

本章將涵蓋以下主題：

- 運用不同技巧套用到提示詞中，擴展你對提示詞工程的認識。
- 設定提示詞，令輸出內容有所變化。

## 學習目標

完成本課後，你將能夠：

- 運用提示詞工程技巧，改善提示詞的結果。
- 執行可產生不同結果或確定性結果的提示。

## 提示詞工程

提示詞工程是建立能產生預期結果的提示詞的過程。提示詞工程不只是撰寫文字提示詞。提示詞工程並非一門工程學科，而更像是一套可用來取得預期結果的技巧。

### 提示詞範例

以這個基本提示詞為例：

> 生成 10 條有關地理的問題。

在這個提示詞中，你其實運用了一套不同的提示技巧。

讓我們逐一分析。

- <strong>背景資訊</strong>, 你指定了主題應為「地理」。
- <strong>限制輸出</strong>, 你希望最多只生成 10 條問題。

### 簡單提示的限制

你未必會得到預期結果。雖然會生成問題，但地理是一個涵蓋範圍很廣的主題，由於以下原因，你可能得不到想要的結果：

- <strong>範圍廣泛的主題</strong>, 你不知道問題會否涉及國家、首都、河流等內容。
- <strong>格式</strong>, 如果你想以特定格式呈現問題呢？

如你所見，建立提示詞時有很多事項需要考慮。

到目前為止，我們看過一個簡單提示詞的例子，但生成式 AI 能為不同職位和行業的人士提供更多協助。接下來讓我們探索一些基本技巧。

### 提示技巧

首先，我們需要明白，提示是一種 _湧現_ 現象，亦即這並非內置於模型的功能，而是我們在使用模型時發現的特性。

我們可以運用一些基本技巧來提示 LLM。讓我們來看看這些技巧。

- <strong>零樣本提示</strong>, 這是最基本的提示形式。它只使用一個提示，要求 LLM 單憑其訓練資料作出回應。
- <strong>少樣本提示</strong>, 這種提示方式會提供一個或多個範例，讓 LLM 參考並生成回應。
- <strong>思維鏈</strong>, 這種提示方式會告訴 LLM 如何將問題分解成多個步驟。
- <strong>生成知識</strong>, 若要改善提示詞的回應，你可以在提示詞中額外提供生成的事實或知識。
- <strong>由少至多</strong>, 與思維鏈相似，這種技巧會把問題分解成一連串步驟，然後要求按順序完成這些步驟。
- <strong>自我精煉</strong>, 這種技巧會先批判 LLM 的輸出，然後要求它作出改善。
- <strong>助產式提示</strong>. 這種技巧旨在確保 LLM 的答案正確，並要求它解釋答案的不同部分。這是一種自我精煉。

### 零樣本提示

這種提示方式非常簡單，只包含一個提示。你剛開始認識 LLM 時，很可能就是使用這種技巧。以下是一個例子：

- 提示詞：「甚麼是代數？」
- 答案：「代數是數學的一個分支，研究數學符號及運算這些符號的規則。」

### 少樣本提示

這種提示方式會在要求中提供一些範例，協助模型完成任務。它只包含一個提示，並附有特定任務的資料。以下是一個例子：

- 提示詞：「以莎士比亞的風格寫一首詩。以下是幾首莎士比亞十四行詩的例子：
  第 18 首十四行詩：「我可否把你比作夏日？你比夏日更可愛、更溫婉……」
  第 116 首十四行詩：「讓我不要阻撓真心相愛的人結合。愛情不是愛情，若它遇到變故便改變……」
  第 132 首十四行詩：「我愛你的眼睛，它們憐惜地看着我，明白你的心如何以冷漠令我痛苦……」
  現在，寫一首歌頌月亮之美的十四行詩。」
- 答案：「月亮在天空中柔和地閃耀，銀色光芒灑下溫柔的恩澤……」

範例能為 LLM 提供所需輸出的背景資訊、格式或風格，協助模型理解特定任務，並生成更準確、更切合需要的回應。

### 思維鏈

思維鏈是一種很有趣的技巧，因為它會引導 LLM 逐步推理。其理念是以某種方式指示 LLM，讓它明白如何完成某件事。請看以下有沒有使用思維鏈的例子：

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 回答 5，這是不正確的。根據以下計算，正確答案是 1 個蘋果 (5 -3 -2 + 1 = 1).

那麼，我們可以如何教 LLM 正確地完成這件事？

讓我們試試思維鏈。運用思維鏈的方法是：

1. 給 LLM 一個類似的例子。
1. 展示計算方式，以及如何正確計算。
1. 提供原本的提示詞。

做法如下：

- 提示詞：「Lisa 有 7 個蘋果，丟掉 1 個蘋果，給 Bart 4 個蘋果，而 Bart 還給她 1 個：
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice 有 5 個蘋果，丟掉 3 個蘋果，給 Bob 2 個，而 Bob 還給她 1 個。Alice 有多少個蘋果？」
  答案：1

留意我們如何加入另一個例子和計算方式，大幅延長提示詞，然後再提供原本的提示詞，最後得出正確答案 1。

如你所見，思維鏈是一種非常強大的技巧。

### 生成知識

很多時候，構建提示詞時，你會想使用自己公司的資料。提示詞的一部分來自公司，另一部分則是你實際想提出的提示。

例如，如果你在保險業工作，提示詞可以寫成這樣：

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上方可見提示詞是使用範本構建的。範本中有多個變數，以 `{{variable}}`表示，這些變數會由公司 API 提供的實際值取代。

以下是以公司的內容取代變數後，提示詞可能呈現的樣子：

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

將這個提示詞輸入 LLM 後，會得到類似以下的回應：

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

如你所見，它也建議了人壽保險，但這並非應有的結果。這表示我們需要最佳化提示詞，令它更清楚說明可接受的內容。經過一番 _反覆試驗_, 後，我們得出以下提示詞：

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

留意加入了 _類型_ 和 _成本_ 並使用關鍵字 _限制_ 有助 LLM 理解我們的要求。

現在我們得到以下回應：

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

這個例子的重點是，即使我們使用像 _生成知識_, 這樣的基本技巧，大多數情況下仍需要最佳化提示詞，才能取得預期結果。

### 由少至多

由少至多提示的理念是將較大的問題分解成多個子問題。這樣便能引導 LLM 如何「征服」較大的問題。數據科學就是一個很好的例子，你可以要求 LLM 如下將問題分解：

> 提示詞：如何用 5 個步驟進行數據科學？

AI 助手會回答：

1. 收集數據
1. 清理數據
1. 分析數據
1. 繪製數據圖表
1. 展示數據

### 自我精煉，批判結果

使用生成式 AI 和 LLM 時，不能盡信其輸出，必須加以核實。畢竟，LLM 只是提供最有可能接續的內容，而不一定是正確答案。因此，一個好方法是要求 LLM 自我批判，這就帶出了自我精煉技巧。

方法是依照以下步驟進行：

1. 先提示 LLM 解決問題
1. LLM 作答
1. 你批判答案，並要求 AI 作出改善
1. LLM 再次作答，這次會考慮批判意見，並提出它想到的解決方案

你可以按需要重複這個過程。

以下是一個運用這種技巧的例子：

> 提示詞：「建立一個設有 products 和 customers 路由的 Python Web API」

AI 答案：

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

> 提示詞：建議以上程式碼的 3 個改善之處

AI 答案：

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

如你所見，透過批判第一個答案，上述 AI 回應改善了第一段建議的程式碼。

### 助產式提示

助產式提示與自我精煉相似，但更着重要求 LLM 解釋自己的答案。其目標是減少 LLM 輸出中的矛盾，以確保它得出正確答案。步驟如下：

1. 要求 LLM 回答問題
1. 針對答案的每個部分，要求 LLM 作更深入的解釋。
1. 如有矛盾，便捨棄互相矛盾的部分。

重複步驟 2 和 3，直至檢視完所有部分並對答案感到滿意。

以下是一個提示詞範例：

> 提示詞：如何用 5 個步驟制定計劃，以減輕疫情帶來的影響？
> LLM 答案：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

它列出了 5 個步驟，但我們能否判斷這些步驟是否正確？讓我們要求 LLM 解釋每個步驟：

> 提示詞：詳細解釋第一個步驟，疫情會帶來哪些具體風險？

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

此時，我們想確保 LLM 的答案正確，因此要求它更詳細地解釋第一個風險，並希望它的說法與上述答案一致：

> 提示詞：在疫情期間，最大的風險是甚麼？為甚麼？

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 疫情期間最大的兩項風險是甚麼？

```text
The two biggest risks are loss of life and loss of business.
```

此時，LLM 的說法一致，並指出「生命」和「業務」是最大的兩項風險。我們現在可以繼續下一個步驟，並對答案有一定信心。然而，我們不應盲目相信 LLM，必須時刻核實輸出。

## 令輸出有所變化

LLM 本質上具有非確定性，也就是說，每次執行相同的提示詞，都會得到不同結果。以下面的提示詞為例：

> 「為 Python Web API 生成程式碼」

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

再次執行相同的提示詞，會生成稍有不同的回應：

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

> 那麼，輸出有所變化是問題嗎？

這取決於你想做甚麼。如果你需要特定回應，這就是問題。如果你接受輸出有所變化，例如「生成任何 3 條有關地理的問題」，那就不是問題。

### 使用 temperature 令輸出有所變化

好，我們決定限制輸出，令結果更可預測，也就是更具確定性。該怎樣做？

Temperature 是一個介乎 0 和 1 之間的值，0 代表最具確定性，1 則代表變化最大。預設值是 0.7。讓我們看看將 temperature 設為 0.1 時，兩次執行相同提示詞會有甚麼結果：

> 「為 Python Web API 生成程式碼」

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

再次執行提示詞，會得到以下結果：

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

這兩個輸出只有極細微的差異。這次讓我們反其道而行，將 temperature 設為 0.9：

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

以及將 temperature 設為 0.9 時的第二次嘗試：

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

如你所見，結果的差異非常大。

> 請注意，還有其他參數可以調整，令輸出有所變化，例如 top-k、top-p、repetition penalty、length penalty 和 diversity penalty，但這些不在本課程範圍之內。

## 良好做法

你可以採用許多做法，嘗試取得想要的結果。隨着你愈來愈常使用提示詞，你會逐漸找到自己的風格。

除了我們已介紹的技巧外，向大型語言模型（LLM）撰寫提示詞時，還有一些值得考慮的良好做法。

以下是一些值得考慮的良好做法：

- <strong>指定背景資訊</strong>. 背景資訊很重要；你提供的資訊愈具體，例如領域、主題等，效果就愈好。
- 限制輸出內容。如果你想要特定數量的項目或特定長度，請清楚說明。
- <strong>同時說明要求的內容和方式</strong>. 記得同時說明你想要甚麼，以及希望如何完成。例如：「使用 Python 建立一個 Web API，包含 products 和 customers 路由，並將它分成 3 個檔案。」
- <strong>使用範本</strong>. 你通常會想在提示詞中加入公司的資料。使用範本即可做到這一點。範本可以包含變數，讓你以實際資料取代。
- <strong>拼寫正確</strong>. 即使拼寫有誤，LLM 也可能提供正確的回覆，但如果拼寫正確，回覆會更好。

## 作業

在儲存庫根目錄中，為 Flask 作業和參考解答安裝相依套件。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

在儲存庫根目錄中執行 starter。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

以下是以 Python 編寫的程式碼，示範如何使用 Flask 建立簡單的 API：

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

使用 GitHub Copilot 或 ChatGPT 等 AI 助理，並套用「自我改進」技巧來改善程式碼。

## 解答

請嘗試在程式碼中加入合適的提示詞，完成這項作業。

> [!TIP]
> 撰寫提示詞，要求它改善程式碼；最好限制改善項目的數量。你也可以指定改善方向，例如架構、效能、安全性等。

[解答](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

停止 starter 伺服器後，使用相同的 Python 環境執行解答。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 知識測驗

為甚麼要使用思維鏈提示？請展示 1 個正確答案和 2 個錯誤答案。

1. 教導 LLM 如何解決問題。
1. B，教導 LLM 找出程式碼中的錯誤。
1. C，指示 LLM 提出不同的解決方案。

A：1，因為思維鏈是透過提供一系列步驟，以及類似問題和解決方法，向 LLM 展示如何解決問題。

## 🚀 挑戰

你剛才在作業中使用了自我改進技巧。選擇你編寫的任何程式，想想你希望作出哪些改善。現在使用自我改進技巧套用建議的修改。你覺得結果變好了還是變差了？

## 做得好! 繼續學習

完成本課後，請查看我們的 [生成式 AI 學習系列](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 以繼續提升你對生成式 AI 的認識!

前往第 6 課，我們將透過以下方式應用提示工程的知識： [建立文字生成應用程式](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->