# Creating Advanced prompts

[![Creating Advanced Prompts](../../../translated_images/pcm/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Make we recap some tins we learn for di last chapter:

> Prompt _engineering_ na di process wey we **de guide di model make e give beta answers** by giving beta instructions or context.

E get two steps for how to write prompt dem: di construction of di prompt by providing relevant context, and _optimization_, how to improve di prompt steady steady.

Now, we get small basic idea for how to write prompt, but now we gas go deeper. For dis chapter, you go move from just dey try different prompt dem come understand why one prompt good pass another. You go learn how to build prompt dem sef with beta techniques wey you fit use for any LLM.

## Introduction

For dis chapter, we go talk about di following tin dem:

- Extend your knowledge of prompt engineering by applying different techniques to your prompts.
- Configuring your prompts to vary the output.

## Learning goals

After you finish dis lesson, you go fit:

- Use prompt engineering techniques wey go beta your prompt answers.
- Fit do prompt wey go either dey varied or deterministic.

## Prompt engineering

Prompt engineering na di process of making prompt dem wey go give di answer wey you want. E no be only to write text prompt pass. Prompt engineering no be real engineering, e be like sets of beta way dem wey you fit use make you get di correct answer.

### An example of a prompt

Make we take one simple prompt like dis:

> Generate 10 questions on geography.

For dis prompt, you dey actually use different prompt technique dem.

Make we break am down.

- **Context**, you talk say e suppose be about "geography".
- **Limiting the output**, you want make e no pass 10 questions.

### Limitations of simple prompting

You fit no get di correct answer wey you want. You go get your question dem make dem, but geography na big subject and you fit no get wetin you want cos of dis reasons:

- **Big topic**, you no sure if e go be about country dem, capital, river dem and so on.
- **Format**, how you want the questions make e look?

You see say, e plenty tins you gas consider when you dey make prompt.

For now, we don see simple prompt example, but generative AI fit do plenti things to help people for different roles and work dem. Make we check some basic techniques next.

### Techniques for prompting

First, we go understand say prompting na _emergent_ property of any LLM, wey mean say e no be normal feature wey dey inside di model but na wetin we discover as we dey use am.

Some basic technique dem dey we fit use prompt LLM. Make we check dem.

- **Zero-shot prompting**, na di simplest kind of prompting. Na one prompt wey make LLM respond based on e training data.
- **Few-shot prompting**, dis kind of prompt dey guide di LLM by giving am one or more examples wey e fit use generate e answer.
- **Chain-of-thought**, dis kind of prompt tell di LLM how to break problem into steps.
- **Generated knowledge**, to beta di answer, you fit add facts or knowledge wey you generate join your prompt.
- **Least to most**, like chain-of-thought, dis technique mean break problem into steps, then ask make e do di steps one after di oda for order.
- **Self-refine**, dis technique mean you go criticize di LLM output then ask am make e improve.
- **Maieutic prompting**. You want make sure say di LLM answer correct, then you ask am to explain tins inside di answer. Dis one na kind self-refine.

### Zero-shot prompting

Dis kind prompt na very simple, na only one prompt. E fit be di technique wey you dey use as you dey start to learn LLM. Example be dis:

- Prompt: "What is Algebra?"
- Answer: "Algebra na branch of mathematics wey dey study mathematical symbols and di rules to handle dem."

### Few-shot prompting

Dis kind prompt dey help model by giving small example join di request. E get one prompt wey get more task data. Example:

- Prompt: "Write poem for Shakespeare style. Here na some Shakespearean sonnets:
  Sonnet 18: 'Shall I compare thee to a summer's day? Thou art more lovely and more temperate...'
  Sonnet 116: 'Let me not to the marriage of true minds Admit impediments. Love no be love wey change when e change find...'
  Sonnet 132: 'Thine eyes I love, and they, as pitying me, Knowing thy heart torment me with disdain,...'
  Now, write sonnet about moon beauty."
- Answer: "Upon the sky, the moon doth softly gleam, In silv'ry light wey dey cast e gentle grace,..."

Examples dey give LLM di context, format or style wey e suppose follow. Dem help model understand di task well so e fit generate better better answers.

### Chain-of-thought

Chain-of-thought na beta technique wey about guiding di LLM through steps. Di idea na to teach di LLM how to do tins step by step. Check dis example with and without chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM answer 5, but e wrong. Correct answer na 1 apple after di calculation (5 -3 -2 + 1 = 1).

How we go take teach di LLM do am correct?

Make we try chain-of-thought. E mean:

1. Give di LLM similar example.
1. Show di calculation and how to do am correct.
1. Give di original prompt.

Dis na how e go be:

- Prompt: "Lisa get 7 apples, throw 1 apple, give Bart 4 apples and Bart return one:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice get 5 apples, throw 3 apples, give Bob 2 and Bob return one, how many apples Alice get?"
  Answer: 1

Notice say we write long prompt with example, calculation and original prompt and na so we come get correct answer 1.

Chain-of-thought na strong technique.

### Generated knowledge

Many times, when you wan build prompt, you wan use your company own data. Part of prompt go be from company, other part na the prompt you dey interested for.

Example, dis na how your prompt fit be if you dey do insurance business:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Above, you see prompt built with template. For template, e get variables like `{{variable}}` wey dem replace with values from company API.

This na example how prompt fit look after we don replace variables with company content:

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

Running dis prompt for LLM go produce answer like dis:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

You fit see say e also suggest Life insurance, which no suppose be. Dis one mean say we need optimize di prompt, make e clear wetin e fit allow. After some _trial and error_, dis na the new prompt:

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

See how adding _type_, _cost_ and using keyword _restrict_ help LLM understand wetin we want.

Now, we get answer:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Point of example be say even with basic technique like _generated knowledge_, we go still need optimize prompt for most cases to get correct answer.

### Least-to-most

Least-to-most prompt idea na to break big problem into small small parts. E help guide LLM on how e go handle big problem. Example be data science, we fit ask LLM to break problem like dis:

> Prompt: How to do data science in 5 steps?

AI assistant go answer:

1. Collect data
1. Clean data
1. Analyze data
1. Plot data
1. Present data

### Self-refine, critique the results

With generative AIs and LLMs, you no fit trust di output fully. You need check am well. LLM just dey show the next likely thing to talk, no be always wetin correct. So good idea be to ask di LLM make e self-criticize, dis be di self-refine way.

How e dey work be say you go follow dis steps:

1. First prompt wey ask LLM solve problem
1. LLM answer
1. You critic di answer, ask AI make e improve
1. LLM answer again, now e consider di critique and give better solution

You fit repeat dis process many times.

Example for dis technique:

> Prompt: "Create Python Web API with routes products and customers"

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

> Prompt: suggest 3 improvements for di code wey dey above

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

You fit see say AI improve di first code after e critique di answer.

### Maieutic prompting

Maieutic prompting be technique like self-refine but e dey ask LLM to explain itself more. Goal na to reduce contradictions for LLM output so e fit give correct answer. Work process be:

1. Ask LLM answer question
1. For each part of answer, ask LLM to explain am well well.
1. If e get contradictions, ignore di parts wey no consistent.

Repeat step 2 and 3 till you check all di parts and you happy with di answer.

Example prompt:

> prompt: How fit I make crisis plan to control pandemic in 5 steps?
> LLM answer:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

E get 5 steps but we fit check if e correct? Make we ask LLM to explain each step:

> prompt: Explain first step more, wetin be risk in detail for pandemic?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Now, we wan make sure say LLM correct so we ask am to explain first risk more and hope e match di previous answer:

> prompt: For pandemic, which one be biggest risk and why?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Wetin be di two biggest risk for pandemic?

```text
The two biggest risks are loss of life and loss of business.
```

Now, LLM dey consistent, e talk say "life" and "business" na top two risk dem. We fit continue next step and dey sure. But make we no blindly trust LLM, always check di output.

## Vary your output

LLMs no dey deterministic, e mean say if you run di same prompt many times you go see different results. Try dis prompt for example:

> "Generate code for Python Web API"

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

Running di prompt again go give different answer small:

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

> So this varied output be problem?

E depend on wetin you wan do. If you want exact answer, na problem. If you dey ok with different different answer like "Generate any 3 questions on geography", then no be problem.

### Using temperature to vary your output

Ok, we don decide say we wan limit output make e more predictable, more deterministic. How we go do am?

Temperature na value between 0 and 1, wey 0 mean e go dey very deterministic and 1 mean e go dey very varied. Default na 0.7. Make we see wetin happen if we run prompt two times with temperature 0.1:

> "Generate code for Python Web API"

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

Running di prompt again give dis output:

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

Only small difference between di two outputs. Now, make we try di opposite, temperature 0.9:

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

and di second try at 0.9 temperature:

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

You fit see say di output dem different too much.

> Note, e get plenty more parameters you fit change to vary output like top-k, top-p, repetition penalty, length penalty and diversity penalty but dem no dey inside dis curriculum.

## Good practices

Plenty tin dem dey wey you fit use try get wetin you want. You go find your own style as you dey use prompting more and more.

Plus di techniques we don already talk, some beta practice dey to keep for mind when you dey prompt LLM.

Dis na some beta practice wey you fit consider:

- **Specify context**. Context matter, di more you fit specify like domain, topic, and so on, di beta.
- Limit the output. If you want specific number of items or specific length, make you specify am.
- **Specify both what and how**. Make you still mention wetin you want and how you want am, example "Create a Python Web API with routes products and customers, divide am into 3 files".
- **Use templates**. Many times, you go wan add your own company data inside your prompt. Use templates for this. Templates fit get variables wey you go take replace wit real data.
- **Spell correctly**. LLMs fit give you correct answer, but if your spelling correct, you go get beta answer.

## Assignment

From the repository root, install di dependencies for di Flask assignment and reference solution.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Run di starter from di repository root.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Dis na code for Python wey show how to build simple API using Flask:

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

Use AI assistant like GitHub Copilot or ChatGPT and apply di "self-refine" technique to beta di code.

## Solution

Try solve di assignment by adding suitable prompts to di code.

> [!TIP]
> Phrase prompt wey go ask am to improve, na beta idea to limit how many improvements. You fit also ask make e improve am for certain way, like architecture, performance, security, etc.

[Solution](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

After you stop di starter server, run di solution using di same Python environment.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Knowledge check

Why I go use chain-of-thought prompting? Show me 1 correct response and 2 wrong responses.

1. To teach di LLM how to solve problem.
1. B, To teach di LLM to find errors for code.
1. C, To tell di LLM make e come up with different solutions.

A: 1, because chain-of-thought na to show di LLM how to solve problem by giving am steps, and similar problems and how dem solve am.

## 🚀 Challenge

You just use di self-refine technique for di assignment. Take any program wey you build and think about wetin beta improvement you go like do for am. Now use di self-refine technique to apply di changes wey you propose. How you see di result, beta or worse?

## Great Work! Continue Your Learning

After you finish dis lesson, check our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue make your Generative AI knowledge grow!

Go Lesson 6 where we go apply our Prompt Engineering knowledge by [building text generation apps](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->