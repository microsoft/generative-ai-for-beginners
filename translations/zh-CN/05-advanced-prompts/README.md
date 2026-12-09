# 创建高级提示词

[![创建高级提示词](../../../translated_images/zh-CN/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

让我们回顾一下上一章的一些收获：

> 提示词_工程_是指通过提供更有用的指令或上下文，<strong>引导模型给出更相关的回答</strong>的过程。

编写提示词也分为两个步骤：通过提供相关上下文来构建提示词，以及_优化_提示词，也就是逐步改进提示词。

到目前为止，我们已经初步了解了如何编写提示词，但还需要深入学习。在本章中，你将从尝试各种提示词，进一步理解为什么一种提示词比另一种更好。你将学习如何运用一些适用于任何 LLM 的基础技巧来构建提示词。

## 简介

本章将介绍以下主题：

- 将不同技巧应用于提示词，拓展你在提示词工程方面的知识。
- 配置提示词以改变输出。

## 学习目标

完成本课后，你将能够：

- 运用提示词工程技巧来改善提示词的效果。
- 执行能够生成多样化或确定性结果的提示。

## 提示词工程

提示词工程是创建能够产生预期结果的提示词的过程。提示词工程并不只是编写文本提示词。提示词工程并不是一门工程学科，而更像是一套可用于获得预期结果的技巧。

### 提示词示例

来看一个这样的基础提示词：

> 生成 10 道地理题。

在这个提示词中，你实际上应用了一系列不同的提示词技巧。

我们来分析一下。

- <strong>上下文</strong>，你指定主题应该是“地理”。
- <strong>限制输出</strong>，你要求最多生成 10 道题。

### 简单提示的局限性

你可能会得到，也可能得不到预期的结果。你会得到生成的题目，但地理是一个很大的主题，由于以下原因，你可能得不到自己想要的内容：

- <strong>主题宽泛</strong>，你不知道题目会涉及国家、首都、河流还是其他内容。
- <strong>格式</strong>，如果你希望题目按照特定方式格式化，该怎么办？

如你所见，创建提示词时有很多因素需要考虑。

到目前为止，我们看到了一个简单的提示词示例，但生成式 AI 能做的远不止于此，可以帮助各种职位和行业的人员。接下来，让我们探索一些基础技巧。

### 提示技巧

首先，我们需要了解，提示是一种 LLM 的_涌现_特性，这意味着它并不是内置于模型中的功能，而是我们在使用模型时发现的特性。

我们可以使用一些基础技巧来提示 LLM。让我们来看看这些技巧。

- <strong>零样本提示</strong>，这是最基础的提示形式。它是一个仅根据 LLM 的训练数据请求回答的单一提示。
- <strong>少样本提示</strong>，这种提示方式通过提供一个或多个示例来引导 LLM，使其能够据此生成回答。
- <strong>思维链</strong>，这种提示方式会告诉 LLM 如何将问题分解为多个步骤。
- <strong>生成知识</strong>，为了改善提示词的回答，你可以在提示词中额外提供生成的事实或知识。
- <strong>由少到多</strong>，与思维链类似，这种技巧是将问题分解为一系列步骤，然后要求按顺序执行这些步骤。
- <strong>自我精炼</strong>，这种技巧是对 LLM 的输出进行评议，然后要求它加以改进。
- <strong>助产式提示</strong>。这种提示的目标是确保 LLM 的回答正确，并要求它解释回答中的各个部分。这是一种自我精炼形式。

### 零样本提示

这种提示方式非常简单，只包含一个提示。这可能就是你刚开始学习 LLM 时使用的技巧。下面是一个示例：

- 提示词：“什么是代数？”
- 回答：“代数是数学的一个分支，研究数学符号以及运算这些符号的规则。”

### 少样本提示

这种提示方式通过在请求中提供几个示例来帮助模型。它由一个包含额外任务专属数据的提示组成。下面是一个示例：

- 提示词：“用莎士比亚的风格写一首诗。下面是几首莎士比亚十四行诗的示例：
  第 18 首十四行诗：‘我能否把你比作夏日？你比夏日更可爱，也更温婉……’
  第 116 首十四行诗：‘让我不阻拦两颗真心的结合。爱情不是爱情，若它因变故而改变……’
  第 132 首十四行诗：‘我爱你的双眼，它们怜悯着我，明知你的心以轻蔑折磨我，……’
  现在，写一首关于月亮之美的十四行诗。”
- 回答：“月亮在天空中柔和闪耀，银色的光芒洒下温柔的恩泽，……”

示例为 LLM 提供所需输出的上下文、格式或风格。它们帮助模型理解具体任务，并生成更准确、更相关的回答。

### 思维链

思维链是一种非常有趣的技巧，因为它会引导 LLM 经历一系列步骤。其思路是以一种能让 LLM 理解如何完成某件事的方式来编写指令。来看下面这个有无思维链的示例：

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 回答 5，这是错误的。根据计算（5 -3 -2 + 1 = 1），正确答案是 1 个苹果。

那么，我们怎样才能教会 LLM 正确完成这件事呢？

来试试思维链。应用思维链意味着：

1. 给 LLM 一个类似的示例。
1. 展示计算过程，以及如何正确计算。
1. 提供原始提示词。

方法如下：

- 提示词：“Lisa 有 7 个苹果，扔掉 1 个苹果，给 Bart 4 个苹果，Bart 又还给她 1 个：
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice 有 5 个苹果，扔掉 3 个苹果，给 Bob 2 个苹果，Bob 又还给她 1 个，Alice 还剩几个苹果？”
  回答：1

注意，我们通过加入另一个示例和计算过程，再给出原始提示词，编写了长得多的提示词，最终得到了正确答案 1。

如你所见，思维链是一种非常强大的技巧。

### 生成知识

很多时候，你希望使用自己公司的数据来构建提示词。你希望提示词的一部分来自公司，而另一部分则是你实际感兴趣的提示内容。

例如，如果你从事保险业务，你的提示词可以如下所示：

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

上面可以看到，提示词是使用模板构建的。模板中有多个变量，用 `{{variable}}` 表示，这些变量将由公司 API 提供的实际值替换。

下面是一个示例，展示了使用公司提供的内容替换变量后，提示词可能的样子：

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

将这个提示词输入 LLM，会得到如下回答：

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

如你所见，它还建议购买人寿保险，而这是不应该的。这个结果表明，我们需要优化提示词，让它更清楚地了解允许推荐的内容。经过一番_反复尝试_，我们得到以下提示词：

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

注意，添加 _type_ 和 _cost_，并使用关键词 _restrict_，有助于 LLM 理解我们的要求。

现在，我们得到以下回答：

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

这个示例想要说明的是，尽管我们使用了像_生成知识_这样的基础技巧，但在大多数情况下，我们仍然需要优化提示词，才能获得预期结果。

### 由少到多

由少到多提示的思路是将较大的问题拆解成子问题。这样，你就能引导 LLM 如何“攻克”较大的问题。数据科学就是一个很好的例子，你可以要求 LLM 像这样拆解问题：

> 提示词：如何分 5 步完成数据科学工作？

AI 助手会这样回答：

1. 收集数据
1. 清理数据
1. 分析数据
1. 绘制数据图表
1. 展示数据

### 自我精炼，评议结果

对于生成式 AI 和 LLM，你不能盲目信任输出结果，而是需要核实。毕竟，LLM 只是向你呈现最有可能接下来出现的内容，而不是正确的内容。因此，一个好办法是要求 LLM 自我评议，这就引出了自我精炼技巧。

其工作方式是遵循以下步骤：

1. 提出初始提示词，要求 LLM 解决一个问题
1. LLM 回答
1. 你评议回答，并要求 AI 加以改进
1. LLM 再次回答，这次会考虑评议内容，并提出它想到的解决方案

你可以根据需要重复这一过程任意多次。

下面是使用这种技巧的示例：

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

> 提示词：提出对上述代码的 3 项改进建议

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

如你所见，上面的 AI 回答改进了最初建议的代码，这是对第一个回答进行评议后得到的结果。

### 助产式提示

助产式提示是一种与自我精炼类似的技巧，但它更侧重于要求 LLM 解释自己的回答。其目标是减少 LLM 输出中的不一致之处，以确保它得出正确答案。遵循的工作流程如下：

1. 要求 LLM 回答一个问题
1. 对于回答中的每个部分，要求 LLM 进行更深入的解释。
1. 如果存在不一致之处，就舍弃不一致的部分。

重复第 2 步和第 3 步，直到检查完所有部分并对答案感到满意。

下面是一个提示词示例：

> 提示词：如何通过 5 个步骤制定应对疫情的危机计划？
> LLM 回答：

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

它列出了 5 个步骤，但我们能确定这些步骤正确吗？让我们要求 LLM 解释每个步骤：

> 提示词：更详细地解释第一步，具体说明疫情会带来哪些风险？

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

此时，我们希望确保 LLM 的回答正确，因此要求它更详细地解释第一项风险，并希望它与上面的回答保持一致：

> 提示词：在疫情中，最大的风险是什么，为什么？

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> 疫情中最大的两项风险是什么？

```text
The two biggest risks are loss of life and loss of business.
```

此时，LLM 的回答前后一致，并提到“生命”和“业务”是两大风险。现在我们可以继续进行下一步，并且相当有把握。不过，我们不应该盲目信任 LLM，而应该始终核实输出结果。

## 改变输出

LLM 本质上具有非确定性，这意味着每次运行相同的提示词都会得到不同的结果。例如，尝试下面的提示词：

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

再次运行相同的提示词，会生成略有不同的回答：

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

> 那么，多样化的输出会带来问题吗？

这取决于你要做什么。如果你需要特定的回答，那就会有问题。如果你能接受多样化的输出，比如“生成任意 3 道地理题”，那就不是问题。

### 使用温度参数改变输出

好，我们已经决定要限制输出，使其更可预测，也就是更具确定性。那么该怎么做呢？

温度是一个介于 0 和 1 之间的值，其中 0 表示最具确定性，1 表示最具多样性。默认值为 0.7。让我们看看将温度设为 0.1 时，两次运行相同提示词会有什么结果：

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

再次运行提示词会得到如下结果：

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

这两个输出之间只有细微差别。这次让我们反过来，将温度设为 0.9：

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

再以 0.9 作为温度值进行第二次尝试：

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

> 注意，你还可以更改其他参数来改变输出，例如 top-k、top-p、重复惩罚、长度惩罚和多样性惩罚，但这些不在本课程的讨论范围内。

## 良好实践

有许多方法可以尝试获得你想要的结果。随着你越来越多地使用提示词，你会找到自己的风格。

除了我们介绍过的技巧之外，提示 LLM 时还有一些值得考虑的良好实践。

以下是一些值得考虑的良好实践：

- <strong>指定上下文</strong>。上下文很重要，你能指定的内容越多（例如领域、主题等），效果就越好。
- 限制输出。如果你想要特定数量的项目或特定长度，请明确说明。
- <strong>同时指定内容和方式</strong>。请记住，既要说明你想要什么，也要说明你希望如何实现。例如，“创建一个包含 products 和 customers 路由的 Python Web API，并将其拆分为 3 个文件”。
- <strong>使用模板</strong>。你通常会希望在提示词中加入公司的数据。可以使用模板来实现这一点。模板可以包含一些变量，你可以用实际数据替换它们。
- <strong>正确拼写</strong>。LLM 可能会给出正确的回答，但如果你拼写正确，就能得到更好的回答。

## 作业

在仓库根目录下，为 Flask 作业和参考解决方案安装依赖项。

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

在仓库根目录下运行起始项目。

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

以下是一个展示如何使用 Flask 构建简单 API 的 Python 代码：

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

使用 GitHub Copilot 或 ChatGPT 等 AI 助手，并应用“self-refine”技巧来改进代码。

## 解决方案

请尝试通过在代码中添加合适的提示词来完成作业。

> [!TIP]
> 编写一个提示词，让它改进代码；最好限制改进的数量。你也可以要求它以某种特定方式进行改进，例如架构、性能、安全性等。

[解决方案](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

停止起始服务器后，使用相同的 Python 环境运行解决方案。

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## 知识测验

为什么要使用思维链提示？请给我 1 个正确回答和 2 个错误回答。

1. 教会 LLM 如何解决问题。
1. B，教会 LLM 在代码中查找错误。
1. C，指示 LLM 提出不同的解决方案。

A：1，因为思维链是通过向 LLM 提供一系列步骤，以及类似的问题和这些问题的解决方法，来展示如何解决问题。

## 🚀 挑战

你刚刚在作业中使用了 self-refine 技巧。选取你构建的任意程序，思考你想对它进行哪些改进。现在使用 self-refine 技巧来应用提出的更改。你觉得结果怎么样？变好了还是变差了？

## 做得好！继续学习

完成本课后，请查看我们的 [生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，继续提升你的生成式 AI 知识！

前往第 6 课，我们将通过[构建文本生成应用](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)来应用提示工程知识。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->