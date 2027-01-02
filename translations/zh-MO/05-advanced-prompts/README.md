# 建立進階提示詞

[![建立進階提示詞](../../../translated_images/zh-MO/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

讓我們回顧上一章學到的一些內容：

> 提示詞 _工程_ 是指我們透過以下方式 <strong>引導模型提供更相關的回應</strong> 方法是提供更有用的指示或背景資料。

編寫提示詞還有兩個步驟：透過提供相關背景資料來構建提示詞，以及 _優化_, 即逐步改進提示詞。

到目前為止，我們對如何編寫提示詞已有一些基本認識，但還需要深入了解。在本章中，你將從嘗試各種提示詞，進一步了解為甚麼某個提示詞會比另一個更好。你將學習如何運用一些適用於任何 LLM 的基本技巧來構建提示詞。

## 簡介

本章將涵蓋以下主題：

- 運用不同技巧改進提示詞工程的知識。
- 設定提示詞，令輸出有所變化。

## 學習目標

完成本課後，你將能夠：

- 應用能改善提示詞效果的提示詞工程技巧。
- 進行多樣化或具確定性的提示。

## 提示詞工程

提示詞工程是建立能產生預期結果的提示詞的過程。提示詞工程不只是編寫文字提示詞。提示詞工程並非一門工程學科，而更像是一套可用來取得預期結果的技巧。

### 提示詞範例

讓我們看看這個簡單的提示詞：

> 生成 10 條地理問題。

在這個提示詞中，你實際上運用了多種不同的提示詞技巧。

讓我們逐一分析。

- <strong>背景資料</strong>, 你指定主題應為「地理」。
- <strong>限制輸出</strong>, 你要求最多只生成 10 條問題。

### 簡單提示詞的限制

你未必能得到預期結果。雖然系統會生成問題，但地理是一個範圍很大的主題，以下原因可能令你得不到想要的結果：

- <strong>主題範圍廣泛</strong>, 你不知道問題會關於國家、首都、河流，還是其他內容。
- <strong>格式</strong>, 如果你想問題以特定格式呈現，該怎麼辦？

由此可見，建立提示詞時有很多事情需要考慮。

到目前為止，我們看過簡單提示詞的範例，但生成式 AI 的能力遠不止於此，能協助不同職務和行業的人士。接下來讓我們探討一些基本技巧。

### 提示技巧

首先，我們需要明白，提示是一種 _湧現_ 的 LLM 特性，這表示它並非內置於模型的功能，而是我們在使用模型時發現的特性。

我們可以運用一些基本技巧來提示 LLM。讓我們一起看看。

- <strong>零樣本提示</strong>, 這是最基本的提示方式，只用一個提示詞，要求 LLM 完全根據其訓練資料作出回應。
- <strong>少樣本提示</strong>, 這種提示方式會提供一個或多個範例，讓 LLM 參考並據此生成回應。
- <strong>思維鏈</strong>, 這種提示方式會告訴 LLM 如何將問題分解為多個步驟。
- <strong>生成知識</strong>, 若要改善提示詞的回應，可以在提示詞中另外提供生成的事實或知識。
- <strong>由少至多</strong>, 與思維鏈相似，這種技巧會把問題分解為一系列步驟，然後要求依次執行這些步驟。
- <strong>自我精煉</strong>, 這種技巧會先評估 LLM 的輸出，再要求它作出改進。
- <strong>詰問式提示</strong>. 在這裡，你要確保 LLM 的答案正確，並要求它解釋答案的不同部分。這是一種自我精煉的形式。

### 零樣本提示

這種提示方式非常簡單，只包含一個提示詞。你剛開始學習 LLM 時，很可能正在使用這種技巧。以下是一個範例：

- 提示詞：「甚麼是代數？」
- 答案：「代數是數學的一個分支，研究數學符號及其運算規則。」

### 少樣本提示

這種提示方式會在提出要求時提供幾個範例，以協助模型完成任務。它由一個提示詞及額外的任務專用資料組成。以下是一個範例：

- 提示詞：「以莎士比亞的風格寫一首詩。以下是幾個莎士比亞十四行詩的範例：
  第 18 首十四行詩：『我可否將你比作夏日？你比夏日更可愛、更溫婉……』
  第 116 首十四行詩：『真心相愛的人啊，讓我不設障礙。愛情不是愛情，若它因變化而改變……』
  第 132 首十四行詩：『我愛你的雙眼，它們憐憫地看着我，明知你的心因鄙夷而令我痛苦……』
  現在，寫一首歌頌月亮之美的十四行詩。」
- 答案：「月亮在天空中柔和地閃耀，銀色光芒灑下溫柔的恩典……」

範例會為 LLM 提供所需輸出的背景資料、格式或風格，協助模型理解具體任務，並生成更準確、更相關的回應。

### 思維鏈

思維鏈是一種非常有趣的技巧，因為它會引導 LLM 逐步完成一系列步驟。其理念是以某種方式指示 LLM，讓它明白如何完成某件事。請看以下有使用及沒有使用思維鏈的範例：

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 得出的答案是 5，這是不正確的。根據計算，正確答案是 1 個蘋果 (5 -3 -2 + 1 = 1).

那麼，我們如何教 LLM 正確處理這個問題？

讓我們試試思維鏈。運用思維鏈的方法是：

1. 給 LLM 一個類似的範例。
1. 展示計算過程，以及正確的計算方法。
1. 提供原本的提示詞。

方法如下：

- 提示詞：「Lisa 有 7 個蘋果，丟掉 1 個蘋果，給 Bart 4 個蘋果，而 Bart 還回 1 個：
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice 有 5 個蘋果，丟掉 3 個蘋果，給 Bob 2 個，而 Bob 還回 1 個，Alice 有多少個蘋果？」
  答案：1

請留意，我們編寫的提示詞長得多，當中加入了另一個範例和計算過程，然後再列出原本的提示詞，最後得出正確答案 1。

由此可見，思維鏈是一種非常強大的技巧。

### 生成知識

很多時候，你會想使用自己公司的資料來構建提示詞。你可能希望提示詞的一部分來自公司資料，另一部分則是你實際想提出的提示詞。

例如，如果你從事保險業，提示詞可以如下所示：

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上方展示了如何使用範本構建提示詞。範本中有多個變數，以 `{{variable}}`表示，這些變數會由公司 API 提供的實際值取代。

以下是變數由公司內容取代後，提示詞可能呈現的範例：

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

由此可見，它還建議了人壽保險，這並不應該出現。這個結果顯示我們需要優化提示詞，令內容更清晰地說明允許的項目。經過一番 _反覆試驗_, 後，我們得到了以下提示詞：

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

請留意，加入 _類型_ 和 _費用_ 以及使用關鍵字 _限制_ 有助 LLM 理解我們的要求。

現在，我們得到以下回應：

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

這個範例旨在說明，即使我們使用了像 _生成知識_, 這樣的基本技巧，大多數情況下仍然需要優化提示詞，才能取得預期結果。

### 由少至多

由少至多提示的理念，是把較大的問題分解成子問題。這樣便能引導 LLM 如何「攻克」較大的問題。以資料科學為例，你可以要求 LLM 將問題分成以下步驟：

> 提示詞：如何分 5 個步驟進行資料科學工作？

你的 AI 助手會回答：

1. 收集資料
1. 清理資料
1. 分析資料
1. 繪製資料圖表
1. 呈現資料

### 自我精煉、評估結果

對於生成式 AI 和 LLM，你不能盡信其輸出，必須加以核實。畢竟，LLM 只是向你呈現最有可能接續出現的內容，而非正確內容。因此，一個好方法是要求 LLM 自我評估，這便引出了自我精煉技巧。

操作方法是依照以下步驟進行：

1. 先要求 LLM 解決問題
1. LLM 作答
1. 你評估答案，並要求 AI 作出改進
1. LLM 再次作答，這次會考慮你的評估，並提出它想到的解決方案

你可以按需要重複這個過程。

以下是運用這種技巧的範例：

> 提示詞：「建立一個包含 products 和 customers 路由的 Python Web API」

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

> 提示詞：請提出以上程式碼的 3 項改進建議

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

由此可見，透過評估第一個答案，上述 AI 回應改進了最初建議的程式碼。

### 詰問式提示

詰問式提示是一種與自我精煉相似的技巧，但重點在於要求 LLM 解釋自身的答案。目標是減少 LLM 輸出中的不一致之處，確保它得出正確答案。操作流程如下：

1. 要求 LLM 回答問題
1. 針對答案的每個部分，要求 LLM 作更深入的解釋。
1. 如果有不一致之處，便捨棄不一致的部分。

重複步驟 2 和 3，直至檢視完所有部分並對答案感到滿意。

以下是一個提示詞範例：

> 提示詞：如何用 5 個步驟制定計劃，以減輕疫情危機？
> LLM 答案：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

它列出了 5 個步驟，但我們能否判斷這些步驟是否正確？讓我們要求 LLM 解釋每個步驟：

> 提示詞：詳細解釋第一個步驟，疫情有哪些具體風險？

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

此時，我們希望確認 LLM 的答案正確，因此要求它更詳細地解釋第一項風險，並希望其解釋與上面的答案一致：

> 提示詞：在疫情中，最大的風險是甚麼，為甚麼？

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 疫情中最大的兩項風險是甚麼？

```text
The two biggest risks are loss of life and loss of business.
```

此時，LLM 的說法一致，並指出「生命」和「商業」是兩大風險。現在我們可以繼續下一個步驟，並有相當把握。不過，我們不應盲目相信 LLM，始終要核實輸出。

## 讓輸出有所變化

LLM 本質上具有非確定性，這表示每次執行相同提示詞，都會得到不同結果。以下列出的提示詞就是一個例子：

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

再次執行相同提示詞，會產生略有不同的回應：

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

> 那麼，輸出有所變化會造成問題嗎？

這取決於你想做甚麼。如果你需要特定的回應，那就會造成問題。如果你接受輸出有所變化，例如「生成任意 3 條地理問題」，那就不是問題。

### 使用 temperature 令輸出有所變化

好，假設我們決定限制輸出，令其更可預測，也就是更具確定性。該如何做到？

Temperature 是介乎 0 和 1 之間的數值；0 最具確定性，1 的變化最大。預設值為 0.7。讓我們看看使用 temperature 0.1，執行相同提示詞兩次會有甚麼結果：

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

再次執行提示詞會得到以下結果：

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

這兩個輸出只有微小差異。這次讓我們反其道而行，將 temperature 設為 0.9：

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

第二次嘗試時，temperature 值同樣設為 0.9：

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

由此可見，結果的差異非常大。

> 請注意，你還可以調整其他參數來改變輸出，例如 top-k、top-p、repetition penalty、length penalty 和 diversity penalty，但這些不在本課程的範圍之內。

## 良好做法

你可以運用許多方法，嘗試取得想要的結果。隨着提示詞使用得越來越多，你會逐漸找到自己的風格。

除了我們介紹過的技巧，撰寫大型語言模型提示詞時，還有一些值得考慮的良好做法。

以下是一些值得考慮的良好做法：

- <strong>指定背景資訊</strong>. 背景資訊十分重要；你提供的資訊越多，例如領域、主題等，效果就越好。
- 限制輸出內容。如果你想要指定數量的項目或指定長度，請明確說明。
- <strong>同時指定內容和方式</strong>. 記得同時說明你想要甚麼，以及想要如何完成；例如：「建立一個 Python Web API，包含 products 和 customers 路由，並將其分成 3 個檔案。」
- <strong>使用範本</strong>. 很多時候，你會想在提示詞中加入公司的資料。使用範本即可做到這一點。範本可以包含變數，讓你以實際資料取代這些變數。
- <strong>拼寫正確</strong>. 大型語言模型可能會提供正確的回應，但如果你的拼寫正確，便會得到更好的回應。

## 作業

在儲存庫根目錄安裝 Flask 作業及參考解答所需的相依項目。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

在儲存庫根目錄執行 starter。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

以下是使用 Python 建立簡單 Flask API 的程式碼：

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

使用 GitHub Copilot 或 ChatGPT 等 AI 助理，並運用「自我改進」技巧改善程式碼。

## 解答

請嘗試在程式碼中加入合適的提示詞，完成這項作業。

> [!TIP]
> 撰寫提示詞，要求它改善程式碼；最好限制改善項目的數量。你亦可以要求它以特定方式改善，例如改善架構、效能、安全性等。

[解答](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

停止 starter 伺服器後，使用相同的 Python 環境執行解答。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 知識測驗

為甚麼要使用思維鏈提示？請展示 1 個正確回應和 2 個錯誤回應。

1. 教大型語言模型如何解決問題。
1. B，教大型語言模型找出程式碼中的錯誤。
1. C，指示大型語言模型提出不同的解決方案。

A：1，因為思維鏈是透過提供一系列步驟，以及類似問題和解決方法，向大型語言模型展示如何解決問題。

## 🚀 挑戰

你剛才在作業中使用了自我改進技巧。挑選任何一個你建立過的程式，想想你希望對它作出哪些改進。現在使用自我改進技巧，套用建議的修改。你覺得結果變好了還是變差了？

## 做得好! 繼續學習

完成本課後，請瀏覽我們的 [生成式 AI 學習資源集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，繼續提升你對生成式 AI 的認識!

前往第 6 課，我們將運用所學的提示工程知識， [建立文字生成應用程式](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->