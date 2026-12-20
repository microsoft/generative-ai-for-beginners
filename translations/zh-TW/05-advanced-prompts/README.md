# 建立進階提示詞

[![建立進階提示詞](../../../translated_images/zh-TW/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

讓我們回顧上一章學到的一些內容：

> 提示詞 _工程_ 是我們透過以下方式 <strong>引導模型產生更相關的回應</strong> 提供更有用的指示或脈絡。

撰寫提示詞也有兩個步驟：建構提示詞，提供相關脈絡；以及 _最佳化_, 也就是如何逐步改善提示詞。

目前，我們已初步了解如何撰寫提示詞，但還需要深入探討。本章將帶你從嘗試各種提示詞，進一步了解為什麼某個提示詞比另一個更好。你將學習如何依循一些適用於任何 LLM 的基本技巧來建構提示詞。

## 簡介

本章將涵蓋以下主題：

- 運用不同技巧來擴展提示工程知識，並套用到提示詞中。
- 設定提示詞，讓輸出有所變化。

## 學習目標

完成本課程後，你將能夠：

- 運用能改善提示詞結果的提示工程技巧。
- 使用能產生多樣化或具確定性結果的提示方式。

## 提示工程

提示工程是建立能產生預期結果之提示詞的過程。提示工程不只是撰寫文字提示詞而已。提示工程並非一門工程學科，而更像是一套可用來取得預期結果的技巧。

### 提示詞範例

來看看這個基本提示詞：

> 產生 10 個地理問題。

在這個提示詞中，你其實運用了多種不同的提示技巧。

讓我們來分析一下。

- <strong>脈絡</strong>, 你指定主題應為「地理」。
- <strong>限制輸出</strong>, 你希望問題不超過 10 個。

### 簡單提示的限制

你可能會得到，也可能得不到預期結果。你會得到生成的問題，但地理是個範圍很廣的主題，而以下原因可能導致結果不如預期：

- <strong>主題範圍廣</strong>, 你無法確定問題會涵蓋國家、首都、河流等等哪些內容。
- <strong>格式</strong>, 如果你希望問題以特定格式呈現呢？

如你所見，建立提示詞時有許多因素需要考量。

到目前為止，我們看過一個簡單的提示詞範例，但生成式 AI 能做到更多，協助各種職務與產業的人們。接下來讓我們探索一些基本技巧。

### 提示技巧

首先，我們需要了解提示是一種 LLM 的 _新興_ 特性，也就是說，這不是內建於模型中的功能，而是我們在使用模型時發現的現象。

我們可以運用一些基本技巧來提示 LLM。讓我們來看看。

- <strong>零樣本提示</strong>, 這是最基本的提示形式。只使用單一提示，要求 LLM 完全根據訓練資料產生回應。
- <strong>少樣本提示</strong>, 這種提示方式會提供一個或多個範例，引導 LLM 參考範例來產生回應。
- <strong>思維鏈</strong>, 這種提示方式會告訴 LLM 如何將問題拆解成多個步驟。
- <strong>生成知識</strong>, 若要改善提示詞的回應，可以在提示詞中額外提供生成的事實或知識。
- <strong>由少至多</strong>, 和思維鏈一樣，這種技巧會將問題拆解成一系列步驟，接著要求依序完成這些步驟。
- <strong>自我精煉</strong>, 這種技巧會檢視 LLM 的輸出並提出批評，接著要求它加以改善。
- <strong>產婆式提示</strong>. 這種方法的目標是確保 LLM 的回答正確，因此你會要求它解釋答案中的不同部分。這是自我精煉的一種形式。

### 零樣本提示

這種提示方式非常簡單，只包含一個提示。你開始學習 LLM 時，大概就是使用這種技巧。以下是一個範例：

- 提示詞：「什麼是代數？」
- 回答：「代數是數學的一個分支，研究數學符號以及操作這些符號的規則。」

### 少樣本提示

這種提示方式會在提出要求時一併提供幾個範例，藉此協助模型。它由一個提示和額外的特定任務資料組成。以下是一個範例：

- 提示詞：「請以莎士比亞的風格寫一首詩。以下是幾首莎士比亞風格的十四行詩範例：
  第 18 首十四行詩：「我可否將你比作夏日？你比夏日更可愛、更溫婉……」
  第 116 首十四行詩：「讓我不要阻撓真心相愛者的結合。愛若因變心而改變，就不是真愛……」
  第 132 首十四行詩：「我愛你的雙眼；它們似乎憐憫著我，明知你的心卻仍以冷漠折磨我……」
  現在，請寫一首描寫月亮之美的十四行詩。」
- 回答：「月亮在天際柔和地閃耀，銀色光芒灑下優雅的光輝……」

範例能提供所需輸出的脈絡、格式或風格，幫助模型理解特定任務，並產生更準確且相關的回應。

### 思維鏈

思維鏈是一種非常有趣的技巧，因為它會帶著 LLM 依序完成一系列步驟。這個方法的概念是以一種方式指示 LLM，讓它理解如何完成某件事。以下範例比較使用與未使用思維鏈的情況：

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 回答 5，這是不正確的。根據計算，正確答案是 1 顆蘋果 (5 -3 -2 + 1 = 1).

那麼，我們要如何教 LLM 正確完成這件事呢？

讓我們試試思維鏈。運用思維鏈的方法如下：

1. 提供 LLM 一個類似的範例。
1. 展示計算過程，以及如何正確計算。
1. 提供原始提示詞。

方法如下：

- 提示詞：「Lisa 有 7 顆蘋果，丟掉 1 顆蘋果，給 Bart 4 顆蘋果，而 Bart 還她 1 顆：
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice 有 5 顆蘋果，丟掉 3 顆蘋果，給 Bob 2 顆，而 Bob 還她 1 顆。Alice 還有幾顆蘋果？」
  回答：1

請注意，我們加入了另一個範例和計算過程，提示詞因此長了許多，接著再提出原始提示詞，最後得出正確答案 1。

如你所見，思維鏈是一種非常強大的技巧。

### 生成知識

很多時候，你會想使用自己公司的資料來建構提示詞。提示詞的一部分可以來自公司資料，另一部分則是你實際想詢問的提示內容。

例如，如果你從事保險業，提示詞可以像這樣：

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上方可以看到，提示詞是使用範本建構的。範本中有幾個變數，以 `{{variable}}`表示，這些變數會替換成公司 API 傳回的實際值。

以下是變數替換成公司內容後，提示詞可能呈現的範例：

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

將這個提示詞交給 LLM 執行後，會產生類似以下的回應：

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

如你所見，它還建議了壽險，但這不應該發生。這個結果表示我們需要最佳化提示詞，讓它更清楚說明允許的範圍。經過一些 _反覆試驗_, 後，我們得到以下提示詞：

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

請注意，加入 _類型_ 和 _費用_ 並使用關鍵字 _限制_ 有助於 LLM 理解我們的需求。

現在會得到以下回應：

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

這個範例要說明的是，即使我們使用像 _生成知識_, 這樣的基本技巧，在大多數情況下仍需要最佳化提示詞，才能得到預期結果。

### 由少至多

由少至多提示的概念，是將較大的問題拆解成子問題。這樣一來，就能引導 LLM 如何「征服」較大的問題。資料科學就是一個很好的例子，你可以要求 LLM 將問題拆解如下：

> 提示詞：如何分 5 個步驟進行資料科學？

AI 助理會回答：

1. 收集資料
1. 清理資料
1. 分析資料
1. 繪製資料圖表
1. 呈現資料

### 自我精煉、檢視結果

對於生成式 AI 和 LLM，我們不能全盤相信其輸出，必須加以查證。畢竟，LLM 只是呈現接下來最有可能說出的內容，而非正確答案。因此，一個好方法是要求 LLM 自我檢視，這就引出了自我精煉技巧。

操作方式如下，依序執行這些步驟：

1. 先提示 LLM 解決問題
1. LLM 回答
1. 你檢視答案並要求 AI 改進
1. LLM 再次回答，這次會考量你的檢視意見，並提出它想到的解決方案

你可以視需要重複這個流程。

以下是使用這項技巧的範例：

> 提示詞：「使用 Python Web API 建立 products 和 customers 路由」

AI 回答：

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

> 提示詞：請為上述程式碼提出 3 項改進建議

AI 回答：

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

如你所見，AI 透過檢視第一個答案，改善了上述程式碼的初版建議。

### 產婆式提示

產婆式提示是一種類似自我精煉的技巧，但更著重於要求 LLM 解釋自身的回答。目標是減少 LLM 輸出中的不一致之處，確保它得出正確答案。操作流程如下：

1. 要求 LLM 回答問題
1. 針對答案中的每個部分，要求 LLM 提供更深入的解釋。
1. 如果有不一致之處，捨棄不一致的部分。

重複步驟 2 和 3，直到檢視完所有部分並對答案感到滿意。

以下是一個提示詞範例：

> 提示詞：如何用 5 個步驟建立危機應變計畫，以減輕疫情的影響？
> LLM 回答：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

它列出了 5 個步驟，但我們能確定這些步驟正確嗎？讓我們要求 LLM 解釋每個步驟：

> 提示詞：詳細說明第一個步驟。疫情會帶來哪些具體風險？

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

此時，我們想確認 LLM 的回答是否正確，因此要求它更詳細地說明第一項風險，並希望說明與上述回答一致：

> 提示詞：疫情中最大的風險是什麼？為什麼？

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 疫情中最大的兩項風險是什麼？

```text
The two biggest risks are loss of life and loss of business.
```

此時，LLM 的說法一致，並指出「生命」和「商業」是最主要的兩項風險。現在我們可以繼續下一個步驟，並對答案有一定信心。不過，我們不應盲目相信 LLM，應始終查證其輸出。

## 讓輸出有所變化

LLM 本質上具有非確定性，也就是說，每次執行相同提示詞都會得到不同結果。舉例來說，試試以下提示詞：

> 「為 Python Web API 產生程式碼」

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

再次執行相同提示詞會產生略有不同的回應：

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

這取決於你想做什麼。如果你需要特定的回應，那就會是個問題。如果你能接受輸出有所變化，例如「產生任意 3 個地理問題」，那就不是問題。

### 使用 temperature 控制輸出的變化

好，我們決定限制輸出，讓結果更可預測，也就是更具確定性。該怎麼做呢？

Temperature 是介於 0 到 1 之間的值，0 代表最具確定性，1 代表變化最大。預設值是 0.7。讓我們看看同一個提示詞在 temperature 設為 0.1 時執行兩次會有什麼結果：

> 「為 Python Web API 產生程式碼」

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

再次執行提示詞後，會得到以下結果：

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

這兩個輸出之間只有極小的差異。這次讓我們反過來，把 temperature 設為 0.9：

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

第二次嘗試時，temperature 值設為 0.9：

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

> 請注意，還有其他可調整的參數能改變輸出，例如 top-k、top-p、重複懲罰、長度懲罰和多樣性懲罰，但這些不在本課程的範圍內。

## 良好實務

你可以運用許多技巧，嘗試得到自己想要的結果。隨著你越來越常使用提示詞，你會找到自己的風格。

除了我們介紹過的技巧之外，撰寫 LLM 提示詞時還有一些值得考慮的良好做法。

以下是一些值得參考的良好做法：

- <strong>說明脈絡</strong>. 脈絡很重要；你提供的資訊越具體，例如領域、主題等，效果就越好。
- 限制輸出內容。如果你想要特定數量的項目或特定長度，請明確說明。
- <strong>說明想要什麼以及如何呈現</strong>. 記得同時說明你想要什麼，以及希望如何呈現。例如：「使用 Python 建立 Web API，包含 products 和 customers 路由，並將程式拆分成 3 個檔案。」
- <strong>使用範本</strong>. 你通常會想在提示詞中加入公司的資料。可以使用範本來達成這一點。範本可以包含變數，讓你以實際資料取代。
- <strong>拼字正確</strong>. LLM 可能會提供正確的回覆，但如果你的拼字正確，得到的回覆會更好。

## 作業

在儲存庫根目錄中，安裝 Flask 作業和參考解答所需的相依套件。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

從儲存庫根目錄執行入門程式。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

以下是使用 Python 建立簡易 API 的 Flask 程式碼：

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

使用 GitHub Copilot 或 ChatGPT 等 AI 助理，並套用「自我精煉」技巧來改進程式碼。

## 解答

請嘗試在程式碼中加入合適的提示詞，完成這項作業。

> [!TIP]
> 撰寫提示詞，要求它進行改進；限制改進項目的數量會是個好主意。你也可以要求它以特定方式改進，例如改善架構、效能或安全性等。

[解答](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

停止執行入門伺服器後，使用相同的 Python 環境執行解答。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 知識檢核

為什麼要使用思維鏈提示？請提供 1 個正確回答和 2 個錯誤回答。

1. 教導 LLM 如何解決問題。
1. B，教導 LLM 找出程式碼中的錯誤。
1. C，指示 LLM 提出不同的解決方案。

A：1，因為思維鏈是透過提供一系列步驟，以及類似問題和解決方式，向 LLM 展示如何解決問題。

## 🚀 挑戰

你剛才在作業中使用了自我精煉技巧。選擇你建立過的任一程式，思考想對它進行哪些改進。接著使用自我精煉技巧套用提出的變更。你覺得結果變好了還是變差了？

## 做得好! 繼續學習

完成本課程後，請參閱我們的 [生成式 AI 學習專輯](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 以持續提升你對生成式 AI 的認識!

前往第 6 課，我們將運用提示工程的知識來 [建置文字生成應用程式](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->