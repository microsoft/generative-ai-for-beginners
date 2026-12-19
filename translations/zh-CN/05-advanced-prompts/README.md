# 创建高级提示词

[![创建高级提示词](../../../translated_images/zh-CN/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

让我们回顾一下上一章学到的一些内容：

> 提示词 _工程_ 是一个 <strong>引导模型给出更相关回答</strong> 的过程，方法是提供更有用的指令或上下文。

编写提示词也分为两个步骤：通过提供相关上下文来构建提示词，以及 _优化_, 提示词，即逐步改进提示词。

到目前为止，我们对如何编写提示词有了一些基本了解，但还需要深入学习。在本章中，你将从尝试各种提示词，逐步理解为什么某个提示词比另一个更好。你将学习如何遵循一些可应用于任何 LLM 的基本技巧来构建提示词。

## 简介

本章将介绍以下主题：

- 通过在提示词中应用不同技巧，扩展你对提示词工程的了解。
- 配置提示词以改变输出。

## 学习目标

完成本课后，你将能够：

- 应用能改善提示词结果的提示词工程技巧。
- 使用能够产生多样化或确定性结果的提示方式。

## 提示词工程

提示词工程是创建能够产生预期结果的提示词的过程。提示词工程不仅仅是编写文本提示词。提示词工程并非一门工程学科，而更像是一套可用于获得预期结果的技巧。

### 提示词示例

我们来看一个简单的提示词：

> 生成 10 个有关地理的问题。

实际上，在这个提示词中，你应用了多种不同的提示技巧。

让我们来分析一下。

- <strong>上下文</strong>, 你指定主题应为“地理”。
- <strong>限制输出</strong>, 你希望问题不超过 10 个。

### 简单提示的局限性

你可能会得到，也可能得不到预期结果。虽然会生成问题，但地理是一个范围很大的主题，由于以下原因，你可能得不到想要的结果：

- <strong>主题范围大</strong>, 你不知道问题会涉及国家、首都、河流等哪方面内容。
- <strong>格式</strong>, 如果你希望问题按照某种特定格式呈现呢？

如你所见，创建提示词时有很多因素需要考虑。

到目前为止，我们看到了一个简单提示词的示例，但生成式 AI 能够发挥更大作用，帮助不同职位和行业的人们。接下来让我们了解一些基本技巧。

### 提示技巧

首先，我们需要了解，提示是一种 _涌现_ 的 LLM 特性，这意味着它并非模型内置的功能，而是我们在使用模型时发现的某种能力。

我们可以使用一些基本技巧来提示 LLM。下面来了解一下。

- <strong>零样本提示</strong>, 这是最基本的提示形式。它通过单个提示词请求 LLM 仅依据其训练数据作出回答。
- <strong>少样本提示</strong>, 这种提示方式会提供一个或多个示例来引导 LLM，供它参考并据此生成回答。
- <strong>思维链</strong>, 这种提示方式会告诉 LLM 如何将问题拆解为多个步骤。
- <strong>生成知识</strong>, 若要改进提示词的回答，可以在提示词中额外提供生成的事实或知识。
- <strong>由少到多</strong>, 与思维链类似，这种技巧是将问题拆解为一系列步骤，然后要求按顺序完成这些步骤。
- <strong>自我精炼</strong>, 这种技巧是对 LLM 的输出进行批判，然后要求它加以改进。
- <strong>助产式提示</strong>. 这里的目标是确保 LLM 的回答正确，并要求它解释答案的不同部分。这是一种自我精炼形式。

### 零样本提示

这种提示方式非常简单，只包含一个提示词。你刚开始了解 LLM 时，很可能就在使用这种技巧。以下是一个示例：

- 提示词：“什么是代数？”
- 回答：“代数是数学的一个分支，研究数学符号以及运用这些符号的规则。”

### 少样本提示

这种提示方式通过在请求中提供一些示例来帮助模型。它由一个提示词和额外的任务专属数据组成。以下是一个示例：

- 提示词：“以莎士比亚的风格写一首诗。以下是几首莎士比亚十四行诗的示例：
  第 18 首十四行诗：“我能否将你比作夏日？你比夏日更可爱、更温婉……”
  第 116 首十四行诗：“让我不在真心相爱的婚姻中承认阻碍。爱就不是爱，若它会因变化而改变……”
  第 132 首十四行诗：“我爱你的双眼，它们怜悯着我，明知你的心却以轻蔑折磨我……”
  现在，写一首赞美月亮之美的十四行诗。”
- 回答：“月亮在天空中温柔闪耀，银色的光芒洒下轻柔的恩泽……”

示例为 LLM 提供所需输出的上下文、格式或风格。它们能帮助模型理解具体任务，并生成更准确、更相关的回答。

### 思维链

思维链是一种非常有趣的技巧，因为它会引导 LLM 逐步完成一系列步骤。其理念是以一种让 LLM 理解如何完成某件事的方式向它发出指令。来看下面这个使用和不使用思维链的示例：

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 回答 5，这是错误的。根据计算，正确答案是 1 个苹果 (5 -3 -2 + 1 = 1).

那么，我们如何教会 LLM 正确完成这件事呢？

我们来试试思维链。应用思维链意味着：

1. 给 LLM 一个类似的示例。
1. 展示计算过程，以及如何正确计算。
1. 提供原始提示词。

具体如下：

- 提示词：“Lisa 有 7 个苹果，扔掉 1 个苹果，给 Bart 4 个苹果，而 Bart 还回来 1 个：
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice 有 5 个苹果，扔掉 3 个苹果，给 Bob 2 个苹果，而 Bob 还回来 1 个。Alice 有几个苹果？”
  回答：1

请注意，我们编写的提示词明显更长，其中包含另一个示例、一次计算，然后是原始提示词，最终得到了正确答案 1。

如你所见，思维链是一种非常强大的技巧。

### 生成知识

很多时候，你构建提示词时会想要使用自己公司的数据。你可能希望提示词的一部分来自公司数据，另一部分则是你实际想要询问的内容。

例如，如果你从事保险业务，提示词可以如下所示：

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上面可以看到，提示词是使用模板构建的。模板中有一些变量，用 `{{variable}}`表示，它们会被公司 API 返回的实际值替换。

以下是一个示例，展示了变量被公司内容替换后，提示词可能呈现的样子：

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

将此提示词输入 LLM 后，会得到如下回答：

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

如你所见，它还建议了人寿保险，而这是不应该出现的。这个结果表明我们需要优化提示词，让提示词更清楚地说明允许的内容。经过一番 _反复试验_, 后，我们得到了以下提示词：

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

请注意，添加了 _类型_ 和 _费用_ 并且还使用了关键词 _限制_ 有助于 LLM 理解我们的需求。

现在我们得到如下回答：

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

这个示例旨在说明，尽管我们使用了诸如 _生成知识_, 这样的基本技巧，在大多数情况下，我们仍然需要优化提示词才能得到预期结果。

### 由少到多

由少到多提示的理念是将一个较大的问题拆解为多个子问题。这样，你就能引导 LLM 如何“征服”这个大问题。数据科学就是一个很好的例子，你可以要求 LLM 将问题拆分成以下步骤：

> 提示词：如何分 5 个步骤开展数据科学工作？

你的 AI 助手会这样回答：

1. 收集数据
1. 清理数据
1. 分析数据
1. 绘制数据图表
1. 展示数据

### 自我精炼，批判结果

对于生成式 AI 和 LLM，你不能轻信其输出，需要进行核实。毕竟，LLM 只是向你呈现最有可能接着说什么，而不一定是正确答案。因此，一个好办法是要求 LLM 批判自己的回答，由此便引出了自我精炼技巧。

其运作方式是按照以下步骤进行：

1. 先用初始提示词要求 LLM 解决问题
1. LLM 作答
1. 你对答案进行批判，并要求 AI 改进
1. LLM 再次作答，这次会考虑你的批判意见，并提出它想到的解决方案

你可以根据需要重复这个过程任意多次。

以下是使用这种技巧的示例：

> 提示词：“创建一个包含 products 和 customers 路由的 Python Web API”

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

> 提示词：请为上面的代码提出 3 项改进建议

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

如你所见，通过批判第一个回答，上述 AI 回答改进了最初建议的代码。

### 助产式提示

助产式提示与自我精炼类似，但更侧重于要求 LLM 解释自己的回答。其目标是减少 LLM 输出中的不一致，从而确保它得出正确答案。操作流程如下：

1. 要求 LLM 回答一个问题
1. 针对答案的每个部分，要求 LLM 进行更深入的解释。
1. 如果存在不一致，就舍弃不一致的部分。

重复步骤 2 和 3，直到检查完所有部分并对答案感到满意。

以下是一个提示词示例：

> 提示词：如何用 5 个步骤制定计划，以减轻疫情造成的危害？
> LLM 回答：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

它列出了 5 个步骤，但我们能否确定这些步骤是否正确？让我们要求 LLM 解释每个步骤：

> 提示词：更详细地解释第一步，疫情具体会带来哪些风险？

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

此时，我们希望确认 LLM 的回答正确，因此要求它更详细地解释第一个风险，并希望它的解释与上述回答一致：

> 提示词：在疫情中，最大的风险是什么？为什么？

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 疫情中最大的两个风险是什么？

```text
The two biggest risks are loss of life and loss of business.
```

此时，LLM 的回答前后一致，并提到“生命”和“业务”是最大的两项风险。现在我们可以继续下一步，并相对有信心。不过，我们不应该盲目相信 LLM，始终都应核实其输出。

## 改变输出

LLM 本质上具有非确定性，这意味着每次运行相同的提示词，都会得到不同的结果。比如试试下面的提示词：

> “为 Python Web API 生成代码”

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

再次运行相同的提示词会生成略有不同的回答：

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

> 那么，输出有所变化是个问题吗？

这取决于你想做什么。如果你想要特定的回答，那就是个问题。如果你能接受多样化的输出，比如“生成任意 3 个有关地理的问题”，那就不是问题。

### 使用 temperature 改变输出

好的，我们决定限制输出，使其更可预测，也就是更具确定性。该怎么做呢？

Temperature 是一个介于 0 和 1 之间的值，其中 0 的确定性最高，1 的多样性最高。默认值为 0.7。我们来看看将 temperature 设为 0.1 时，两次运行相同提示词会发生什么：

> “为 Python Web API 生成代码”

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

再次运行该提示词会得到以下结果：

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

这两个输出之间只有很小的差异。这次我们来试试相反的做法，将 temperature 设为 0.9：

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

第二次尝试时，temperature 值也设为 0.9：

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

如你所见，结果的差异非常大。

> 请注意，还有其他可以调整以改变输出的参数，例如 top-k、top-p、repetition penalty、length penalty 和 diversity penalty，但这些内容不在本课程的范围内。

## 良好实践

你可以采用许多方法来尝试获得自己想要的结果。随着你越来越多地使用提示词，你会找到自己的风格。

除了我们介绍过的技术之外，使用提示词与 LLM 交互时，还有一些值得考虑的良好实践。

以下是一些值得考虑的良好实践：

- <strong>明确指定上下文</strong>. 上下文很重要；你提供的领域、主题等信息越具体，效果就越好。
- 限制输出内容。如果你希望获得特定数量的项目或特定长度的内容，请明确说明。
- <strong>明确说明要做什么以及如何做</strong>. 记得同时说明你想要什么，以及希望如何实现。例如：“使用 Python 创建一个 Web API，包含 products 和 customers 路由，并将其拆分为 3 个文件。”
- <strong>使用模板</strong>. 通常，你会希望在提示词中加入公司的数据。可以使用模板来实现这一点。模板中可以包含变量，你可以用实际数据替换这些变量。
- <strong>正确拼写</strong>. LLM 可能会给出正确的回答，但如果你拼写正确，就会得到更好的回答。

## 作业

在仓库根目录下，为 Flask 作业和参考解决方案安装依赖项。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

在仓库根目录下运行入门项目。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

以下是使用 Python 构建简单 Flask API 的示例代码：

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

使用 GitHub Copilot 或 ChatGPT 等 AI 助手，并应用“self-refine”技术来改进代码。

## 解决方案

请尝试通过在代码中添加合适的提示词来完成作业。

> [!TIP]
> 编写提示词，请求它进行改进。最好限制改进的数量。你也可以要求它从特定方面进行改进，例如架构、性能、安全性等。

[解决方案](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

停止入门服务器后，使用相同的 Python 环境运行解决方案。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 知识检查

为什么要使用思维链提示？请给出 1 个正确回答和 2 个错误回答。

1. 教 LLM 如何解决问题。
1. B，教 LLM 查找代码中的错误。
1. C，指示 LLM 提出不同的解决方案。

A：1，因为思维链是通过提供一系列步骤以及类似问题及其解决方法，向 LLM 展示如何解决问题。

## 🚀 挑战

你刚刚在作业中使用了 self-refine 技术。选择你构建过的任意程序，想想你希望对它进行哪些改进。然后使用 self-refine 技术来实现这些改动。你觉得结果怎么样，是变好了还是变差了？

## 做得好! 继续学习

完成本课后，请查看我们的 [生成式 AI 学习专题](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 继续提升你的生成式 AI 知识!

前往第 6 课，我们将在其中运用所学的提示工程知识来 [构建文本生成应用](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->