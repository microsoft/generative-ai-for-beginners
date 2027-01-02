# How to Create Advanced Prompts

[![How to Create Advanced Prompts](../../../translated_images/pcm/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Make we recap wetin we learn for di chapter wey pass:

> Prompt _engineering_ na di process wey we dey use to **guide di model make e give answers wey relate pass** by giving am better instructions or context.

Two steps dey to write prompts: build di prompt by giving relevant context, and _optimization_, how to gradually make di prompt better.

By now, we don get small understanding of how to write prompts, but we need to go deeper. For dis chapter, you go move from trying different prompts to understanding why one prompt better pass another one. You go learn how to build prompts with some basic techniques wey you fit use for any LLM.

## Introduction

For dis chapter, we go cover dese topics:

- Use different techniques for your prompts to build your prompt engineering knowledge.
- Set your prompts so di output fit change.

## Learning goals

After you finish dis lesson, you go fit:

- Use prompt engineering techniques wey go improve wetin your prompts produce.
- Use prompting wey either dey change or dey give consistent result.

## Prompt engineering

Prompt engineering na di process of creating prompts wey go produce di result wey you want. Prompt engineering no be only to write text prompts. E no be engineering discipline; na more like set of techniques wey you fit use to get di result wey you want.

### Example of a prompt

Make we look one simple prompt like dis:

> Generate 10 questions about geography.

For dis prompt, you dey actually use different prompt techniques together.

Make we break am down.

- **Context**, you specify say e suppose be about "geography".
- **Limiting di output**, you no want pass 10 questions.

### Wetin simple prompting no fit do

You fit get di result wey you want, or you fit no get am. You go get your questions, but geography na big topic, and you fit no get wetin you want because of dese reasons:

- **Big topic**, you no know whether na about countries, capitals, rivers, and so on e go be.
- **Format**, wetin if you want make dem format di questions one particular way?

As you fit see, plenty tins dey to consider when you dey create prompts.

So far, we don see one simple prompt example, but generative AI fit do plenty more to help people for different jobs and industries. Make we check some basic techniques next.

### Techniques for prompting

First, we need understand say prompting na one _emergent_ property of an LLM. Dis mean say e no be feature wey dey built inside di model; na something we discover as we dey use di model.

Some basic techniques dey wey we fit use to prompt an LLM. Make we look dem.

- **Zero-shot prompting**, na di most basic kind of prompting. Na one prompt wey ask di LLM for answer based only on di data wey e use train.
- **Few-shot prompting**, dis kind of prompting dey guide di LLM by giving am one or more examples wey e fit use to generate answer.
- **Chain-of-thought**, dis kind of prompting dey tell di LLM how to break problem into steps.
- **Generated knowledge**, to improve di answer to a prompt, you fit add generated facts or knowledge to your prompt.
- **Least to most**, like chain-of-thought, dis technique dey break problem into series of steps, then ask make dem do di steps one by one in order.
- **Self-refine**, dis technique na to check di LLM output, then ask am to improve am.
- **Maieutic prompting**. Wetin you want here na to make sure say di LLM answer correct, and you ask am to explain different parts of di answer. Dis na one kind of self-refine.

### Zero-shot prompting

Dis prompting style simple well-well; e get only one prompt. Na probably dis technique you dey use as you dey start to learn about LLMs. See one example:

- Prompt: "Wetin be Algebra?"
- Answer: "Algebra na branch of mathematics wey dey study mathematical symbols and di rules for how to use and change dese symbols."

### Few-shot prompting

Dis prompting style dey help di model by giving am small number of examples together with di request. E get one prompt plus extra data wey relate to di task. See one example:

- Prompt: "Write poem in Shakespeare style. Here get some examples of Shakespeare sonnets.:
  Sonnet 18: 'Make I compare you to one summer day? You fine pass and more gentle...'
  Sonnet 116: 'Make I no block di joining of true minds. Love no be love if e change when e find change...'
  Sonnet 132: 'I love your eyes, and dem, as if dem dey pity me, know say your heart dey torment me with disdain,...'
  Now, write sonnet about di beauty of di moon."
- Answer: "Up for sky, di moon dey shine softly, with silver light wey dey spread gentle grace,..."

Examples dey give di LLM context, format, or style of di output wey you want. Dem dey help di model understand di exact task and generate answers wey accurate and relevant pass.

### Chain-of-thought

Chain-of-thought na one very interesting technique because e dey take di LLM through series of steps. Di idea na to give di LLM instructions in a way wey go make am understand how to do something. Consider dis example, with and without chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM answer 5, and dat one no correct. Di correct answer na 1 apple, based on dis calculation (5 -3 -2 + 1 = 1).

So how we fit teach di LLM to do am correctly?

Make we try chain-of-thought. To use chain-of-thought mean say:

1. Give di LLM similar example.
1. Show di calculation, and how to calculate am correctly.
1. Give di original prompt.

Na so:

- Prompt: "Lisa get 7 apples, throw away 1 apple, give 4 apples to Bart, and Bart give one back:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice get 5 apples, throw away 3 apples, give 2 to Bob, and Bob give one back. How many apples Alice get?"
  Answer: 1

Notice say we write prompt wey long well-well, with another example, one calculation, and then di original prompt, and we get di correct answer, 1.

As you fit see, chain-of-thought na powerful technique well-well.

### Generated knowledge

Plenty times when you want to build prompt, you go want use data from your own company. You go want make part of di prompt come from di company, and di other part be di actual prompt wey you dey interested in.

For example, if you dey work for insurance business, your prompt fit look like dis:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Up here, you fit see how dem build di prompt with template. Inside di template, some variables dey, and dem show dem with `{{variable}}`, wey company API go replace with actual values.

See one example of how di prompt fit look after dem don replace di variables with content from your company:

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

If you run dis prompt through an LLM, e go produce answer like dis:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

As you fit see, e still suggest Life insurance, wey e suppose no do. Dis result show say we need optimize di prompt by changing am to make clear wetin e fit allow. After some _trial and error_, we get dis prompt:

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

Notice say when we add _type_ and _cost_ and we also use di keyword _restrict_ e dey help di LLM understand wetin we want.

Now we get dis answer:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Di point of dis example na to show say even though we dey use basic technique like _generated knowledge_, for plenty cases, we still need optimize di prompt to get di result we want.

### Least-to-most

Di idea behind Least-to-most prompting na to break big problem into smaller problems. Dat way, you dey guide di LLM on how to "conquer" di big problem. Data science fit be one good example, where you fit ask di LLM to divide problem like dis:

> Prompt: How to do data science in 5 steps?

Your AI assistant fit answer like dis:

1. Collect data
1. Clean data
1. Analyze data
1. Plot data
1. Present data

### Self-refine: check di results

You no fit trust wetin generative AIs and LLMs produce. You need to verify am. After all, di LLM dey only show you wetin e most likely go talk next, no be wetin correct. So e good to ask di LLM to check itself, and dis one lead us to di self-refine technique.

E dey work like dis: you follow dese steps:

1. First prompt wey ask di LLM to solve problem
1. LLM answer
1. You check di answer and ask di AI to improve am
1. LLM answer again, dis time e consider di feedback and suggest solutions wey e come up with

You fit repeat dis process as many times as you want.

See one example wey use dis technique:

> Prompt: "Create one Python Web API with routes for products and customers"

AI Answer:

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

> Prompt: suggest 3 improvements to di code wey dey above

AI Answer:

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

As you fit see, di AI answer above don improve di first code wey e suggest, because we check di first answer and give feedback.

### Maieutic prompting

Maieutic prompting na technique wey similar to self-refine, but e focus more on asking di LLM to explain itself. Di goal na to reduce inconsistencies for di LLM output so e go give correct answer. Follow dis workflow:

1. Ask di LLM to answer question
1. For each part of di answer, ask di LLM to explain am with more detail.
1. If some parts no agree with each other, leave out di parts wey no agree.

Repeat steps 2 and 3 until you don go through all di parts and you dey satisfied with di answer.

See one example prompt:

> prompt: How I fit create crisis plan to reduce di impact of pandemic in 5 steps?
> LLM answer:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

E don identify 5 steps, but we fit know whether dem correct? Make we ask di LLM to explain each step:

> prompt: Explain di first step with more detail. Wetin be di risks of pandemic, with details?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

For dis point, we want make sure say di LLM correct, so we ask am to explain di first risk with more detail and hope say e go agree with di answer wey dey above:

> prompt: During pandemic, wetin be di biggest risk and why?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Wetin be di two biggest risks during pandemic?

```text
The two biggest risks are loss of life and loss of business.
```

For dis point, di LLM answer dey consistent and e mention "life" and "business" as di two biggest risks. We fit continue to di next step now and feel fairly sure. But make we no trust di LLM without question; we suppose always verify wetin e produce.

## Make your output dey change

LLMs no dey give exactly di same result every time by nature, so you go get different results each time you run di same prompt. Try dis prompt, for example:

> "Generate code for a Python Web API"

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

If you run di same prompt again, e go generate answer wey small different:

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

> So, di output wey dey change na problem?

E depend on wetin you dey try to do. If you want one specific answer, then e be problem. If you no mind output wey fit change, like "Generate any 3 questions about geography", then e no be problem.

### Use temperature to make your output dey change

Okay, we don decide say we want limit di output so e go predictable pass, dat is, more deterministic. How we go do am?

Temperature na value between 0 and 1. Zero mean say di result go dey most consistent, and 1 mean say e go dey change pass. Di default value na 0.7. Make we see wetin go happen if we run di same prompt two times with temperature set to 0.1:

> "Generate code for a Python Web API"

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

If we run di prompt again, we get dis result:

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

Small difference dey between dese two outputs. Dis time, make we do di opposite and set temperature to 0.9:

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

and di second try with 0.9 as di temperature value:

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

As you fit see, di results dey different well-well.

> Note say more parameters dey wey you fit change to make di output vary, like top-k, top-p, repetition penalty, length penalty, and diversity penalty, but dem no dey inside wetin dis curriculum cover.

## Good practices

Plenty practices dey wey you fit use try get wetin you want. As you dey use prompting more and more, you go find your own style.

Apart from the techniques we don cover, some good practices dey wey you fit consider when you dey prompt an LLM.

Na some good practices be these wey you fit consider:

- **Specify context**. Context matter; the more details you fit give, like domain, topic, etc., the better.
- Limit the output. If you want a particular number of items or a particular length, talk am.
- **Specify both wetin and how**. Remember to mention both wetin you want and how you want am, for example "Create a Python Web API with routes products and customers, divide it into 3 files".
- **Use templates**. Many times, you go want add data from your company join your prompts. Use templates do am. Templates fit get variables wey you go replace with real data.
- **Spell correctly**. LLMs fit give you correct response, but if your spelling correct, you go get better response.

## Assignment

From the repository root, install the dependencies for the Flask assignment and reference solution.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Run the starter from the repository root.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Na so this Python code fit build simple API using Flask:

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

Use AI assistant like GitHub Copilot or ChatGPT and apply the "self-refine" technique to improve the code.

## Solution

Abeg try solve the assignment by adding suitable prompts to the code.

> [!TIP]
> Put prompt wey go ask am to improve. E good make you limit how many improvements. You fit also ask am to improve am in one particular way, like architecture, performance, security, etc.

[Solution](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

After you stop the starter server, run the solution using the same Python environment.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Test your knowledge

Why I go use chain-of-thought prompting? Show me 1 correct response and 2 incorrect responses.

1. To teach the LLM how to solve one problem.
1. B, To teach the LLM how to find errors for code.
1. C, To tell the LLM make e come up with different solutions.

A: 1, because chain-of-thought na about showing the LLM how to solve one problem by giving am series of steps, and similar problems and how dem solve am.

## 🚀 Challenge

You just use the self-refine technique for the assignment. Pick any program wey you build and think about the improvements wey you go like make to am. Now use the self-refine technique apply the changes wey you propose. Wetin you think of the result, e better or worse?

## Good work! Continue your learning

After you finish this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your knowledge of Generative AI!

Go to Lesson 6, where we go use wetin we don learn about Prompt Engineering by [building apps wey dey generate text](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->