# 建立進階提示詞

[![建立進階提示詞](../../../translated_images/zh-TW/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

讓我們回顧一下前一章學到的內容：

> 提示詞_工程_是透過提供更有用的指示或脈絡，來<strong>引導模型產生更相關回應</strong>的過程。

撰寫提示詞也有兩個步驟：提供相關脈絡來建構提示詞，以及逐步改善提示詞的_最佳化_。

到目前為止，我們對如何撰寫提示詞已有一些基本認識，但還需要更深入了解。在本章中，你將從嘗試各種提示詞，進一步理解為什麼某個提示詞會比另一個更好。你將學習如何運用一些可套用於任何 LLM 的基本技巧來建構提示詞。

## 簡介

本章將涵蓋以下主題：

- 將不同技巧套用到提示詞中，拓展你對提示詞工程的認識。
- 設定提示詞，讓輸出有所變化。

## 學習目標

完成本課程後，你將能夠：

- 套用能改善提示詞結果的提示詞工程技巧。
- 執行可產生多樣化或具確定性的提示。

## 提示詞工程

提示詞工程是建立能產生預期結果的提示詞的過程。提示詞工程不只是撰寫文字提示。提示詞工程並非一門工程學科，它更像是一組可套用來取得預期結果的技巧。

### 提示詞範例

我們來看看像這樣的基本提示詞：

> 產生 10 個地理問題。

在這個提示詞中，你其實運用了一組不同的提示詞技巧。

讓我們拆解一下。

- <strong>脈絡</strong>，你指定內容應與「地理」有關。
- <strong>限制輸出</strong>，你要求問題數量不超過 10 個。

### 簡單提示詞的限制

你不一定能得到預期的結果。你會得到生成的問題，但地理是一個很大的主題，以下原因可能會使你無法得到想要的內容：

- <strong>主題廣泛</strong>，你不知道內容會是關於國家、首都、河流等等。
- <strong>格式</strong>，如果你想要問題依特定方式編排呢？

如你所見，建立提示詞時有許多因素需要考量。

到目前為止，我們看過一個簡單提示詞範例，但生成式 AI 能做的遠不止如此，可以協助不同職務和產業的人們。接下來讓我們探索一些基本技巧。

### 提示技巧

首先，我們需要了解提示是一種 LLM 的_湧現_特性，這表示它不是內建於模型中的功能，而是我們在使用模型時發現的現象。

我們可以使用一些基本技巧來提示 LLM。讓我們來探索這些技巧。

- <strong>零樣本提示</strong>，這是最基本的提示形式。它是單一提示，要求 LLM 完全根據其訓練資料提供回應。
- <strong>少樣本提示</strong>，這種提示方式會提供一個或多個範例，讓 LLM 依據範例產生回應。
- <strong>思維鏈</strong>，這種提示方式會告訴 LLM 如何將問題拆解成多個步驟。
- <strong>生成知識</strong>，若要改善提示詞的回應，你可以在提示詞中額外提供生成的事實或知識。
- <strong>由少到多</strong>，和思維鏈一樣，這項技巧會將問題拆解成一系列步驟，然後要求依序執行這些步驟。
- <strong>自我精煉</strong>，這項技巧會評論 LLM 的輸出，然後要求它進行改進。
- <strong>助產式提示</strong>。這種方法是確保 LLM 的回答正確，並要求它解釋答案中的各個部分。這是自我精煉的一種形式。

### 零樣本提示

這種提示方式非常簡單，由單一提示組成。當你開始認識 LLM 時，可能就在使用這項技巧。以下是一個範例：

- 提示詞：「什麼是代數？」
- 回答：「代數是數學的一個分支，研究數學符號以及操作這些符號的規則。」

### 少樣本提示

這種提示方式會在提出要求時提供一些範例，協助模型完成任務。它由一個附有任務專屬資料的單一提示組成。以下是一個範例：

- 提示詞：「以莎士比亞的風格寫一首詩。以下是幾首莎士比亞十四行詩的範例：
  第 18 首十四行詩：『我能否將你比作夏日？你比夏日更可愛、更溫婉……』
  第 116 首十四行詩：『真心相愛的人啊，莫讓阻礙介入。若愛情會因變故而改變，那便不是真愛……』
  第 132 首十四行詩：『我愛你的雙眼，它們憐憫地凝望著我，明知你的心以蔑視折磨著我……』
  現在，寫一首歌頌月亮之美的十四行詩。」
- 回答：「月亮在天際柔柔閃耀，銀色光輝灑落，溫柔而優雅……」

範例能為 LLM 提供預期輸出的脈絡、格式或風格。這有助於模型理解特定任務，並產生更準確且相關的回應。

### 思維鏈

思維鏈是一項非常有趣的技巧，因為它會帶著 LLM 逐步完成一系列步驟。這個想法是以某種方式指示 LLM，讓它理解如何完成某件事。請看以下有無使用思維鏈的範例：

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 回答 5，這是錯誤的。正確答案是 1 顆蘋果，計算方式如下（5 -3 -2 + 1 = 1）。

那麼，我們要如何教 LLM 正確處理這個問題？

試試思維鏈。套用思維鏈表示：

1. 給 LLM 一個類似的範例。
1. 展示計算方式，以及如何正確計算。
1. 提供原始提示詞。

方法如下：

- 提示詞：「Lisa 有 7 顆蘋果，丟掉 1 顆蘋果，給 Bart 4 顆蘋果，而 Bart 還回 1 顆：
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice 有 5 顆蘋果，丟掉 3 顆蘋果，給 Bob 2 顆，而 Bob 還回 1 顆，Alice 還有幾顆蘋果？」
  回答：1

請注意，我們如何藉由加入另一個範例和計算過程，再提供原始提示詞，撰寫出長得多的提示詞，並得到正確答案 1。

如你所見，思維鏈是一項非常強大的技巧。

### 生成知識

很多時候，當你想要建構提示詞時，會希望使用自己公司的資料。你會希望提示詞的一部分來自公司，而另一部分則是你真正感興趣的提示詞。

舉例來說，如果你從事保險業務，提示詞可能會像這樣：

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上方的提示詞是使用範本建構而成。範本中有一些變數，以 `{{variable}}` 表示，這些變數會由公司的 API 提供實際值來取代。

以下是範例，展示提示詞中的變數被公司的內容取代後會呈現的樣子：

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

將這個提示詞交給 LLM 執行，會產生如下回應：

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

如你所見，它也建議了人壽保險，但這不應該出現。這個結果表示我們需要最佳化提示詞，讓提示詞更清楚地說明允許的內容。經過一些_反覆嘗試_後，我們得到以下提示詞：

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

請注意，加入_類型_和_費用_，並使用關鍵字_限制_，有助於 LLM 理解我們的需求。

現在我們得到以下回應：

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

這個範例想要說明的是，即使我們使用像_生成知識_這樣的基本技巧，在大多數情況下仍需要最佳化提示詞，才能得到預期的結果。

### 由少到多

由少到多提示的概念是將較大的問題拆解成子問題。如此一來，你就能協助引導 LLM 如何「征服」較大的問題。資料科學就是一個很好的例子，你可以要求 LLM 將問題拆解如下：

> 提示詞：如何用 5 個步驟進行資料科學？

你的 AI 助理會回答：

1. 收集資料
1. 清理資料
1. 分析資料
1. 繪製資料圖表
1. 呈現資料

### 自我精煉：評論結果

使用生成式 AI 和 LLM 時，你不能全盤相信輸出內容，必須加以驗證。畢竟，LLM 只是向你呈現下一個最可能說出的內容，而非正確答案。因此，一個好方法是要求 LLM 自我評論，這就帶出了自我精煉技巧。

其運作方式是依照以下步驟進行：

1. 提供初始提示詞，要求 LLM 解決問題
1. LLM 回答
1. 你評論答案，並要求 AI 改進
1. LLM 再次回答，這次會考量評論內容，並提出它想到的解決方案

你可以依需求重複這個流程任意次。

以下是使用這項技巧的範例：

> 提示詞：「使用 Python 建立一個 Web API，並設定 products 和 customers 路由」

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

> 提示詞：針對上述程式碼提出 3 項改進建議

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

如你所見，由於評論了第一個答案，上述 AI 回應改進了第一份建議程式碼。

### 助產式提示

助產式提示是一項與自我精煉相似的技巧，但更著重於要求 LLM 解釋自身。目標是減少 LLM 輸出中的矛盾，確保它得出正確答案。操作流程如下：

1. 要求 LLM 回答問題
1. 針對答案中的每個部分，要求 LLM 更深入地解釋。
1. 如果有不一致之處，捨棄不一致的部分。

重複步驟 2 和 3，直到檢視完所有部分，並且你對答案感到滿意。

以下是提示詞範例：

> 提示詞：如何用 5 個步驟建立疫情危機應變計畫？
> LLM 回答：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

它列出了 5 個步驟，但我們能確認這些步驟是否正確嗎？讓我們要求 LLM 解釋每個步驟：

> 提示詞：更詳細地解釋第一個步驟，疫情有哪些詳細的風險？

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

此時，我們想確認 LLM 是否正確，因此要求它更詳細地解釋第一項風險，並希望它與上面的答案一致：

> 提示詞：在疫情期間，最大的風險是什麼？為什麼？

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 疫情期間最大的兩項風險是什麼？

```text
The two biggest risks are loss of life and loss of business.
```

此時，LLM 的回答前後一致，並指出「生命」和「企業」是最重要的兩項風險。現在我們可以繼續下一個步驟，並且有相當程度的信心。然而，我們不應盲目相信 LLM，應該一律驗證輸出內容。

## 改變輸出

LLM 本質上具有非確定性，表示每次執行相同的提示詞，都會得到不同的結果。舉例來說，試試以下提示詞：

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

再次執行相同的提示詞，會產生略有不同的回應：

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

> 那麼，多樣化的輸出會是問題嗎？

這取決於你想做什麼。如果你想要特定的回應，那就會是個問題。如果你能接受多樣化的輸出，例如「產生任意 3 個地理問題」，那就不是問題。

### 使用 temperature 改變輸出

好，我們已決定限制輸出，讓結果更可預測，也就是更具確定性。該怎麼做呢？

temperature 是介於 0 和 1 之間的值，其中 0 的確定性最高，1 的變化最大。預設值是 0.7。讓我們看看將 temperature 設為 0.1，對相同提示詞執行兩次會發生什麼事：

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

這兩個輸出只有一點點差異。這次我們來試試相反的做法，將 temperature 設為 0.9：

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

> 注意，你還能變更其他參數來改變輸出，例如 top-k、top-p、repetition penalty、length penalty 和 diversity penalty，但這些內容不在本課程的範圍內。

## 良好實務

有許多做法可以嘗試，幫助你得到想要的結果。隨著你越來越常使用提示詞，你會找到自己的風格。

除了我們已介紹的技巧之外，使用提示詞向 LLM 提問時，還有一些值得考慮的良好做法。

以下是一些值得考慮的良好做法：

- <strong>指定情境</strong>。情境很重要；你提供的資訊越詳細，例如領域、主題等，效果就越好。
- 限制輸出內容。如果你想要特定數量的項目或特定長度，請明確說明。
- <strong>同時指定內容和方式</strong>。記得同時說明你想要什麼，以及希望如何完成。例如：「建立一個具有 products 和 customers 路由的 Python Web API，並將其分成 3 個檔案」。
- <strong>使用範本</strong>。你通常會想在提示詞中加入公司的資料。使用範本即可做到這一點。範本可以包含變數，讓你以實際資料取代。
- <strong>拼字正確</strong>。LLM 可能會提供正確的回應，但如果你拼字正確，就能得到更好的回應。

## 作業

從存放庫根目錄安裝 Flask 作業和參考解答的相依套件。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

從存放庫根目錄執行入門範例。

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

請嘗試在程式碼中加入適當的提示詞，完成這項作業。

> [!TIP]
> 撰寫提示詞，請它進行改進；建議限制改進的項目數量。你也可以要求它以特定方式改進，例如架構、效能、安全性等。

[解答](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

停止入門範例伺服器後，使用相同的 Python 環境執行解答。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 知識測驗

為什麼要使用思維鏈提示？請提供 1 個正確的回答和 2 個錯誤的回答。

1. 教導 LLM 如何解決問題。
1. B，教導 LLM 在程式碼中找出錯誤。
1. C，指示 LLM 提出不同的解決方案。

A：1，因為思維鏈的目的，是透過提供一系列步驟，以及類似的問題和解決方式，向 LLM 示範如何解決問題。

## 🚀 挑戰

你剛剛在作業中使用了自我精煉技巧。選擇你建立過的任何程式，思考你想對它進行哪些改進。現在使用自我精煉技巧套用提出的變更。你認為結果如何？變好了還是變差了？

## 做得好！繼續學習

完成本課後，請查看我們的[生成式 AI 學習專輯](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續精進你的生成式 AI 知識！

前往第 6 課，我們將運用提示工程的知識來[建立文字生成應用程式](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->