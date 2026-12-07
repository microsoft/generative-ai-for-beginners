# 建立進階提示詞

[![建立進階提示詞](../../../translated_images/zh-HK/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

讓我們回顧上一章的一些學習重點：

> 提示詞_工程_是透過提供更有用的指示或背景資料，來<strong>引導模型提供更相關回應</strong>的過程。

編寫提示詞也有兩個步驟：提供相關背景資料來建構提示詞，以及逐步改善提示詞的_最佳化_。

到目前為止，我們已經對如何編寫提示詞有一些基本認識，但還需要更深入地探討。在本章中，你將從嘗試各種提示詞，進而了解為甚麼某個提示詞比另一個更好。你將學習如何運用一些適用於任何 LLM 的基本技巧來建構提示詞。

## 簡介

本章將涵蓋以下主題：

- 將不同技巧應用於提示詞，擴展你對提示工程的認識。
- 設定提示詞，令輸出有所變化。

## 學習目標

完成本課後，你將能夠：

- 應用提示工程技巧，改善提示詞的結果。
- 使用提示詞，產生多變或確定性的結果。

## 提示工程

提示工程是建立提示詞以產生預期結果的過程。提示工程不只是編寫文字提示詞。提示工程並非工程學科，而是你可以應用的一套技巧，協助你達到預期結果。

### 提示詞示例

讓我們看看這個簡單的提示詞：

> 生成 10 條地理問題。

在這個提示詞中，你其實應用了多種不同的提示技巧。

讓我們逐項分析。

- <strong>背景資料</strong>，你指定內容應與「地理」有關。
- <strong>限制輸出</strong>，你希望問題不超過 10 條。

### 簡單提示詞的限制

你可能會得到，也可能得不到預期結果。你會得到生成的問題，但地理是一個很大的主題，你可能無法如願，原因如下：

- <strong>主題廣泛</strong>，你不知道問題會涉及國家、首都、河流等等。
- <strong>格式</strong>，如果你希望問題按照特定方式排版呢？

如你所見，建立提示詞時有很多事情需要考慮。

到目前為止，我們看過一個簡單的提示詞示例，但生成式 AI 能做的遠不止於此，還可以在不同職位和行業中協助人們。接下來讓我們探索一些基本技巧。

### 提示技巧

首先，我們需要了解提示是一種 LLM 的_湧現_特性，這表示它並非內建於模型中的功能，而是我們使用模型時發現的特性。

我們可以使用一些基本技巧來提示 LLM。讓我們來看看。

- <strong>零樣本提示</strong>，這是最基本的提示方式。它只使用單一提示詞，要求 LLM 純粹根據訓練資料作出回應。
- <strong>少樣本提示</strong>，這種提示方式會提供一個或多個示例，讓 LLM 參考並生成回應。
- <strong>思維鏈</strong>，這種提示方式會告訴 LLM 如何將問題分解為多個步驟。
- <strong>生成知識</strong>，為了改善提示詞的回應，你可以在提示詞中額外提供生成的事實或知識。
- <strong>由少至多</strong>，與思維鏈類似，這種技巧會將問題分解為一系列步驟，然後要求依次執行這些步驟。
- <strong>自我精煉</strong>，這種技巧會先批判 LLM 的輸出，再要求它加以改善。
- <strong>助產式提示</strong>。這種提示方式旨在確保 LLM 的答案正確，並要求它解釋答案的不同部分。這是自我精煉的一種形式。

### 零樣本提示

這種提示方式非常簡單，只包含單一提示詞。你開始認識 LLM 時，可能就是在使用這種技巧。以下是一個示例：

- 提示詞：「甚麼是代數？」
- 答案：「代數是數學的一個分支，研究數學符號及其運算規則。」

### 少樣本提示

這種提示方式會在要求中提供一些示例，協助模型作答。它包含一個附有任務專屬資料的單一提示詞。以下是一個示例：

- 提示詞：「以莎士比亞的風格寫一首詩。以下是一些莎士比亞十四行詩的示例：
  十八行詩：『我可否將你比作夏日？你比夏日更可愛、更溫婉……』
  一百一十六行詩：『真心相愛的人，不容許任何阻礙。愛不是愛，若它會因轉變而改變……』
  一百三十二行詩：『我愛你的雙眼，它們憐憫地看着我，明白你的心如何以輕蔑折磨我……』
  現在，寫一首歌頌月亮之美的十四行詩。」
- 答案：「月亮在天際柔柔閃耀，銀色光芒灑下溫柔恩澤……」

示例會向 LLM 提供所需輸出的背景資料、格式或風格，協助模型理解特定任務，並生成更準確、更切題的回應。

### 思維鏈

思維鏈是一種非常有趣的技巧，因為它會引導 LLM 經歷一系列步驟。這個想法是以某種方式指示 LLM，讓它理解如何完成某件事。請看以下示例，比較使用和不使用思維鏈的情況：

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 的答案是 5，這是不正確的。根據計算式（5 -3 -2 + 1 = 1），正確答案是 1 個蘋果。

那麼，我們如何教 LLM 正確完成這項運算？

讓我們試試思維鏈。應用思維鏈的方法如下：

1. 提供一個類似的示例給 LLM。
1. 展示計算過程，以及如何正確計算。
1. 提供原來的提示詞。

做法如下：

- 提示詞：「Lisa 有 7 個蘋果，丟掉 1 個，給 Bart 4 個，而 Bart 還回 1 個：
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice 有 5 個蘋果，丟掉 3 個，給 Bob 2 個，而 Bob 還回 1 個，Alice 有多少個蘋果？」
  答案：1

請注意，我們加入另一個示例和計算過程，再提供原來的提示詞，令提示詞大幅加長，最後得出正確答案 1。

如你所見，思維鏈是一種非常強大的技巧。

### 生成知識

很多時候，當你想要建構提示詞時，會希望使用自己公司的資料。你會希望提示詞的一部分來自公司，另一部分則是你感興趣的實際提示內容。

例如，如果你從事保險業務，提示詞可以如下所示：

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

以上可見，提示詞是使用範本建構的。範本中有多個變數，以 `{{variable}}` 表示，它們會由公司 API 提供的實際值取代。

以下是變數替換成公司內容後，提示詞可能呈現的樣子：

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

將此提示詞輸入 LLM，會產生類似以下的回應：

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

如你所見，它還建議了人壽保險，但這不應該出現。這個結果顯示我們需要最佳化提示詞，讓它更清楚說明允許的內容。經過一些_反覆試驗_後，我們得出以下提示詞：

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

請注意，加入 _type_ 和 _cost_，並使用關鍵字 _restrict_，有助 LLM 理解我們的要求。

現在我們得到以下回應：

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

這個示例旨在說明，即使我們使用像_生成知識_這樣的基本技巧，在大多數情況下仍需要最佳化提示詞，才能達到預期結果。

### 由少至多

由少至多提示的想法，是將較大的問題分解成子問題。這樣一來，你就能引導 LLM 如何「攻克」較大的問題。數據科學便是一個很好的例子，你可以要求 LLM 將問題分解如下：

> 提示詞：如何分 5 個步驟進行數據科學？

AI 助手會如此回答：

1. 收集數據
1. 清理數據
1. 分析數據
1. 繪製數據圖表
1. 展示數據

### 自我精煉：批判結果

使用生成式 AI 和 LLM 時，你不能盡信輸出，必須加以核實。畢竟，LLM 只會向你呈現最有可能接着說的內容，而非正確答案。因此，一個好方法是要求 LLM 自我批判，這就引出了自我精煉技巧。

其運作方式是依照以下步驟進行：

1. 提示 LLM 解決問題
1. LLM 作答
1. 你批判答案，並要求 AI 加以改善
1. LLM 再次作答，這次會考慮批判意見，並提出它想到的解決方案

你可以按需要重複這個過程。

以下是使用這項技巧的示例：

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

> 提示詞：建議 3 項改善上述程式碼的方法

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

如你所見，上述 AI 回應透過批判第一個答案，改善了最初建議的程式碼。

### 助產式提示

助產式提示是一種與自我精煉相似的技巧，但重點在於要求 LLM 解釋自己的答案。目標是減少 LLM 輸出中的矛盾，確保它得出正確答案。操作流程如下：

1. 要求 LLM 回答問題
1. 針對答案的每個部分，要求 LLM 作更深入的解釋。
1. 如果有矛盾，就捨棄互相矛盾的部分。

重複步驟 2 和 3，直到檢視完所有部分，並對答案感到滿意為止。

以下是一個提示詞示例：

> 提示詞：我如何用 5 個步驟制定計劃，以減輕疫情危機？
> LLM 答案：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

它列出了 5 個步驟，但我們能確定這些步驟是否正確嗎？讓我們要求 LLM 解釋每個步驟：

> 提示詞：更詳細地解釋第一個步驟，詳細說明疫情帶來的風險有哪些？

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

此時，我們希望確保 LLM 的答案正確，因此要求它更詳細地解釋第一項風險，並希望與上述答案保持一致：

> 提示詞：在疫情中，最大的風險是甚麼？為甚麼？

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 疫情中最大的兩項風險是甚麼？

```text
The two biggest risks are loss of life and loss of business.
```

此時，LLM 的說法一致，並指出「生命」和「業務」是最大的兩項風險。現在我們可以繼續下一步，並有相當把握。不過，我們不應盲目相信 LLM，應該時刻核實輸出。

## 改變輸出

LLM 本質上具有非確定性，意思是每次執行相同的提示詞，都會得到不同結果。試試以下提示詞：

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

> 那麼，輸出有所變化是問題嗎？

這取決於你想做甚麼。如果你想要特定回應，那就是問題。如果你接受輸出有所變化，例如「生成任何 3 條地理問題」，那就不是問題。

### 使用 temperature 改變輸出

好，我們決定限制輸出，讓結果更可預測，也就是更具確定性。該如何做到？

temperature 是介乎 0 和 1 之間的數值，0 代表最具確定性，1 代表變化最大。預設值是 0.7。讓我們看看同一提示詞在 temperature 設為 0.1 時執行兩次會有甚麼結果：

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

這兩個輸出只有極微小的差異。這次讓我們反過來，把 temperature 設為 0.9：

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

而第二次嘗試則將 temperature 設為 0.9：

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

> 請注意，你還可以更改其他參數來改變輸出，例如 top-k、top-p、repetition penalty、length penalty 和 diversity penalty，但這些內容超出本課程的範圍。

## 良好做法

你可以採用許多做法，嘗試取得想要的結果。隨着愈來愈常使用提示詞，你會找到自己的風格。

除了我們已介紹的技巧外，撰寫 LLM 提示詞時還有一些值得考慮的好做法。

以下是一些值得考慮的好做法：

- <strong>指定背景資訊</strong>。背景資訊很重要，你提供的資訊愈具體，例如範疇、主題等，效果就愈好。
- 限制輸出內容。如果你想要特定數量的項目或特定長度，請明確說明。
- <strong>同時指定內容和方式</strong>。請記得同時說明你想要甚麼，以及希望如何呈現，例如「建立一個 Python Web API，包含 products 和 customers 路由，並將程式碼分成 3 個檔案」。
- <strong>使用範本</strong>。你通常會想在提示詞中加入公司的資料。可以使用範本來達成這一點。範本可以包含變數，讓你以實際資料取代。
- <strong>拼寫正確</strong>。LLM 可能會提供正確的回應，但如果你拼寫正確，就會得到更好的回應。

## 作業

在儲存庫根目錄中，安裝 Flask 作業和參考解答所需的相依項目。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

在儲存庫根目錄中執行起始程式。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

以下是使用 Python 示範如何透過 Flask 建立簡單 API 的程式碼：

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

使用 GitHub Copilot 或 ChatGPT 等 AI 助理，並運用「自我精煉」（self-refine）技巧改良程式碼。

## 解答

請嘗試在程式碼中加入合適的提示詞，完成這項作業。

> [!TIP]
> 撰寫提示詞，要求它進行改良；限制改良項目的數量會是個好做法。你也可以要求它以特定方式改良，例如架構、效能、安全性等。

[解答](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

停止起始伺服器後，使用相同的 Python 環境執行解答。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 知識測驗

為甚麼要使用鏈式思維提示？請展示 1 個正確答案和 2 個錯誤答案。

1. 教授 LLM 如何解決問題。
1. B，教 LLM 找出程式碼中的錯誤。
1. C，指示 LLM 提出不同的解決方案。

答：1，因為鏈式思維是透過提供一系列步驟，以及相似的問題和解決方法，向 LLM 展示如何解決問題。

## 🚀 挑戰

你剛才在作業中使用了自我精煉技巧。選擇任何一個你建立的程式，思考你希望對它作出哪些改良。現在使用自我精煉技巧套用建議的修改。你認為結果是變好了還是變差了？

## 做得好！繼續學習

完成本課後，請查看我們的[生成式 AI 學習合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，繼續提升你的生成式 AI 知識！

前往第 6 課，我們將運用提示工程的知識來[建立文字生成應用程式](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->