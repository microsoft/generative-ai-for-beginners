# Criando prompts avançados

[![Criando prompts avançados](../../../translated_images/pt-BR/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Vamos recapitular alguns aprendizados do capítulo anterior:

> A engenharia _de prompts_ é o processo pelo qual **orientamos o modelo a fornecer respostas mais relevantes** fornecendo instruções ou contexto mais úteis.

Também há duas etapas para escrever prompts: construir o prompt, fornecendo contexto relevante, e _otimizá-lo_, gradualmente.

Neste ponto, já temos uma compreensão básica de como escrever prompts, mas precisamos nos aprofundar. Neste capítulo, você deixará de apenas experimentar vários prompts e passará a entender por que um prompt é melhor do que outro. Você aprenderá a construir prompts seguindo algumas técnicas básicas que podem ser aplicadas a qualquer LLM.

## Introdução

Neste capítulo, abordaremos os seguintes tópicos:

- Amplie seus conhecimentos sobre engenharia de prompts aplicando diferentes técnicas aos seus prompts.
- Configure seus prompts para variar a saída.

## Objetivos de aprendizagem

Ao concluir esta lição, você será capaz de:

- Aplicar técnicas de engenharia de prompts que aprimoram os resultados dos seus prompts.
- Criar prompts que produzam resultados variados ou determinísticos.

## Engenharia de prompts

A engenharia de prompts é o processo de criar prompts que produzirão o resultado desejado. Ela envolve mais do que simplesmente escrever um texto como prompt. A engenharia de prompts não é uma disciplina de engenharia; é, na verdade, um conjunto de técnicas que você pode aplicar para obter o resultado desejado.

### Um exemplo de prompt

Vamos considerar um prompt básico como este:

> Gere 10 perguntas sobre geografia.

Nesse prompt, você está aplicando, na verdade, um conjunto de diferentes técnicas de prompting.

Vamos analisar isso.

- **Contexto**, você especifica que o assunto deve ser "geografia".
- **Limitação da saída**, você quer no máximo 10 perguntas.

### Limitações de prompts simples

Talvez você obtenha o resultado desejado, talvez não. Você receberá perguntas geradas, mas geografia é um tema amplo e talvez não obtenha o que deseja pelos seguintes motivos:

- **Tema amplo**, você não sabe se as perguntas serão sobre países, capitais, rios e assim por diante.
- **Formato**, e se você quisesse que as perguntas fossem formatadas de uma maneira específica?

Como você pode ver, há muito a considerar ao criar prompts.

Até agora, vimos um exemplo de prompt simples, mas a IA generativa é capaz de fazer muito mais para ajudar pessoas em diversas funções e setores. Vamos explorar algumas técnicas básicas.

### Técnicas de prompting

Primeiro, precisamos entender que o prompting é uma _propriedade emergente_ de um LLM, o que significa que não é um recurso incorporado ao modelo, mas algo que descobrimos ao usá-lo.

Há algumas técnicas básicas que podemos usar para criar prompts para um LLM. Vamos explorá-las.

- **Prompting zero-shot**, esta é a forma mais básica de prompting. É um único prompt que solicita uma resposta ao LLM com base exclusivamente nos dados de treinamento dele.
- **Prompting few-shot**, esse tipo de prompting orienta o LLM fornecendo um ou mais exemplos nos quais ele pode se basear para gerar a resposta.
- **Cadeia de pensamento**, esse tipo de prompting indica ao LLM como dividir um problema em etapas.
- **Conhecimento gerado**, para melhorar a resposta a um prompt, você pode fornecer fatos ou conhecimentos gerados junto com o prompt.
- **Do mais simples ao mais complexo**, assim como a cadeia de pensamento, essa técnica consiste em dividir um problema em uma série de etapas e, em seguida, pedir que elas sejam executadas em ordem.
- **Autorrefinamento**, essa técnica consiste em criticar a saída do LLM e, em seguida, pedir que ele a aprimore.
- **Prompting maiêutico**. O objetivo aqui é garantir que a resposta do LLM esteja correta, pedindo que ele explique várias partes dela. Essa é uma forma de autorrefinamento.

### Prompting zero-shot

Este estilo de prompting é muito simples: consiste em um único prompt. Provavelmente é a técnica que você está usando ao começar a aprender sobre LLMs. Veja um exemplo:

- Prompt: "O que é álgebra?"
- Resposta: "A álgebra é um ramo da matemática que estuda símbolos matemáticos e as regras para manipulá-los."

### Prompting few-shot

Este estilo de prompting ajuda o modelo fornecendo alguns exemplos junto com a solicitação. Consiste em um único prompt com dados adicionais específicos da tarefa. Veja um exemplo:

- Prompt: "Escreva um poema no estilo de Shakespeare. Aqui estão alguns exemplos de sonetos de Shakespeare:
  Soneto 18: 'Devo comparar-te a um dia de verão? Tu és mais adorável e mais amena...'
  Soneto 116: 'Que eu não impeça a união de almas verdadeiras. Amor não é amor se muda quando encontra mudança...'
  Soneto 132: 'Amo teus olhos, que, compadecidos de mim, sabendo que teu coração me atormenta com desdém,...'
  Agora, escreva um soneto sobre a beleza da lua."
- Resposta: "No céu, a lua brilha suavemente, em luz prateada que espalha sua graça gentil,..."

Os exemplos fornecem ao LLM o contexto, o formato ou o estilo da saída desejada. Eles ajudam o modelo a entender a tarefa específica e a gerar respostas mais precisas e relevantes.

### Cadeia de pensamento

A cadeia de pensamento é uma técnica muito interessante, pois conduz o LLM por uma série de etapas. A ideia é instruir o LLM de modo que ele entenda como fazer algo. Considere o exemplo a seguir, com e sem cadeia de pensamento:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

O LLM responde 5, o que está incorreto. A resposta correta é 1 maçã, de acordo com o cálculo (5 -3 -2 + 1 = 1).

Então, como podemos ensinar o LLM a fazer isso corretamente?

Vamos experimentar a cadeia de pensamento. Aplicar a cadeia de pensamento significa:

1. Dar ao LLM um exemplo semelhante.
1. Mostrar o cálculo e como fazê-lo corretamente.
1. Fornecer o prompt original.

Veja como:

- Prompt: "Lisa tem 7 maçãs, joga 1 fora, dá 4 maçãs para Bart e Bart devolve uma:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice tem 5 maçãs, joga 3 fora, dá 2 para Bob e Bob devolve uma. Quantas maçãs Alice tem?"
  Resposta: 1

Observe como escrevemos prompts consideravelmente mais longos, com outro exemplo, um cálculo e, em seguida, o prompt original, e chegamos à resposta correta: 1.

Como você pode ver, a cadeia de pensamento é uma técnica muito poderosa.

### Conhecimento gerado

Muitas vezes, ao criar um prompt, você vai querer usar dados da sua própria empresa. Uma parte do prompt deve vir da empresa, e a outra deve ser o prompt propriamente dito, que é o que você quer consultar.

Por exemplo, se você trabalha no setor de seguros, seu prompt poderia ser assim:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Acima, você vê como o prompt é construído usando um modelo. Nesse modelo, há diversas variáveis, indicadas por `{{variable}}`, que serão substituídas por valores reais provenientes de uma API da empresa.

Veja um exemplo de como o prompt poderia ficar depois que as variáveis fossem substituídas por conteúdo da sua empresa:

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

Ao executar esse prompt em um LLM, você obterá uma resposta como esta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Como você pode ver, ele também sugere o seguro de vida, o que não deveria fazer. Esse resultado indica que precisamos otimizar o prompt, deixando mais claro o que ele pode permitir. Depois de algumas tentativas e erros, _tentativas e erros_, chegamos ao seguinte prompt:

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

Observe que adicionar _tipo_ e _custo_ e também usar a palavra-chave _restringir_ ajuda o LLM a entender o que queremos.

Agora, obtemos a seguinte resposta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

O objetivo deste exemplo era mostrar que, mesmo usando uma técnica básica como _conhecimento gerado_, ainda precisamos otimizar o prompt na maioria dos casos para obter o resultado desejado.

### Do mais simples ao mais complexo

A ideia do prompting do mais simples ao mais complexo é dividir um problema maior em subproblemas. Assim, você ajuda a orientar o LLM sobre como "conquistar" o problema maior. Um bom exemplo seria a ciência de dados, em que você pode pedir ao LLM para dividir um problema desta forma:

> Prompt: Como fazer ciência de dados em 5 etapas?

O assistente de IA responderia:

1. Coletar dados
1. Limpar os dados
1. Analisar os dados
1. Plotar os dados
1. Apresentar os dados

### Autorrefinamento: criticar os resultados

Não se pode confiar na saída de IAs generativas e LLMs. É preciso verificá-la. Afinal, o LLM apenas apresenta o que provavelmente viria a seguir, não o que está correto. Portanto, uma boa ideia é pedir ao LLM que critique a si mesmo, o que nos leva à técnica de autorrefinamento.

O processo funciona da seguinte maneira:

1. Prompt inicial pedindo ao LLM para resolver um problema
1. O LLM responde
1. Você critica a resposta e pede à IA que a aprimore
1. O LLM responde novamente, desta vez considerando a crítica e sugerindo soluções que encontrou

Você pode repetir esse processo quantas vezes quiser.

Veja um exemplo usando essa técnica:

> Prompt: "Crie uma API Web em Python com rotas para produtos e clientes"

Resposta da IA:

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

> Prompt: sugira 3 melhorias para o código acima

Resposta da IA:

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

Como você pode ver, a resposta da IA acima aprimora o primeiro código sugerido graças à crítica da primeira resposta.

### Prompting maiêutico

O prompting maiêutico é uma técnica semelhante ao autorrefinamento, mas consiste mais em pedir ao LLM que explique seu raciocínio. O objetivo é reduzir inconsistências na saída do LLM e garantir que ele chegue à resposta correta. O fluxo de trabalho a seguir é:

1. Peça ao LLM que responda a uma pergunta
1. Para cada parte da resposta, peça ao LLM que a explique com mais detalhes.
1. Se houver inconsistências, descarte as partes inconsistentes.

Repita as etapas 2 e 3 até analisar todas as partes e ficar satisfeito com a resposta.

Veja um exemplo de prompt:

> prompt: Como posso criar um plano de crise para mitigar uma pandemia em 5 etapas?
> Resposta do LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Ele identificou 5 etapas, mas podemos determinar se estão corretas? Vamos pedir ao LLM que explique cada etapa:

> prompt: Explique a primeira etapa com mais detalhes. Quais são os riscos de uma pandemia, em detalhes?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Neste ponto, queremos garantir que o LLM esteja correto. Por isso, pedimos que explique o primeiro risco com mais detalhes e esperamos que a explicação seja coerente com a resposta acima:

> prompt: Em uma pandemia, qual é o maior risco e por quê?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quais são os dois maiores riscos de uma pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

Neste ponto, o LLM é coerente e menciona "vida" e "negócios" como os dois principais riscos. Agora podemos passar à próxima etapa com razoável confiança. No entanto, não devemos confiar cegamente no LLM; devemos sempre verificar a saída.

## Varie sua saída

Os LLMs são não determinísticos por natureza, ou seja, você obterá resultados diferentes sempre que executar o mesmo prompt. Por exemplo, experimente o seguinte prompt:

> "Gere código para uma API Web em Python"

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

Executar o mesmo prompt novamente gera uma resposta ligeiramente diferente:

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

> Então, uma saída variável é um problema?

Depende do que você está tentando fazer. Se quiser uma resposta específica, é um problema. Se não se importar com uma saída variável, como "Gere quaisquer 3 perguntas sobre geografia", então não é um problema.

### Usando a temperatura para variar sua saída

Certo, decidimos que queremos limitar a saída para torná-la mais previsível, ou seja, mais determinística. Como fazemos isso?

A temperatura é um valor entre 0 e 1: 0 é o valor mais determinístico e 1, o mais variável. O valor padrão é 0,7. Vamos ver o que acontece em duas execuções do mesmo prompt com a temperatura definida como 0,1:

> "Gere código para uma API Web em Python"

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

Executar o prompt novamente produz este resultado:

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

Há apenas uma pequena diferença entre essas duas saídas. Agora vamos fazer o oposto: definir a temperatura como 0,9.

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

e a segunda tentativa com o valor da temperatura em 0,9:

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

Como você pode ver, os resultados são muito diferentes entre si.

> Observe que há outros parâmetros que você pode alterar para variar a saída, como top-k, top-p, penalidade de repetição, penalidade de comprimento e penalidade de diversidade, mas eles estão fora do escopo deste currículo.

## Boas práticas

Há muitas práticas que você pode aplicar para tentar obter o que deseja. Você encontrará seu próprio estilo à medida que usar cada vez mais a engenharia de prompts.

Além das técnicas que abordamos, há algumas boas práticas a considerar ao criar prompts para um LLM.

Aqui estão algumas boas práticas a considerar:

- **Especifique o contexto**. O contexto é importante: quanto mais detalhes você especificar, como domínio, tópico etc., melhor.
- Limite a saída. Se quiser um número específico de itens ou um tamanho específico, especifique isso.
- **Especifique o que e como**. Lembre-se de mencionar tanto o que você quer quanto como quer, por exemplo: "Crie uma API Web em Python com as rotas products e customers e divida-a em 3 arquivos".
- **Use modelos**. Muitas vezes, você vai querer enriquecer seus prompts com dados da sua empresa. Use modelos para isso. Os modelos podem ter variáveis que você substitui por dados reais.
- **Escreva corretamente**. Os LLMs podem fornecer uma resposta correta, mas, se você escrever corretamente, obterá uma resposta melhor.

## Atividade

Na raiz do repositório, instale as dependências da atividade do Flask e da solução de referência.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Execute o projeto inicial a partir da raiz do repositório.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Este é um código em Python que mostra como criar uma API simples usando Flask:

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

Use um assistente de IA, como o GitHub Copilot ou o ChatGPT, e aplique a técnica "self-refine" para melhorar o código.

## Solução

Tente resolver a atividade adicionando prompts adequados ao código.

> [!TIP]
> Formule um prompt pedindo para melhorar o código; é uma boa ideia limitar o número de melhorias. Você também pode pedir para melhorá-lo de uma maneira específica, por exemplo, em relação à arquitetura, ao desempenho, à segurança etc.

[Solução](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Depois de parar o servidor do projeto inicial, execute a solução usando o mesmo ambiente Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Verificação de conhecimentos

Por que eu usaria a técnica de prompting chain-of-thought? Mostre-me 1 resposta correta e 2 respostas incorretas.

1. Para ensinar o LLM a resolver um problema.
1. B, Para ensinar o LLM a encontrar erros no código.
1. C, Para instruir o LLM a propor soluções diferentes.

A: 1, porque chain-of-thought consiste em mostrar ao LLM como resolver um problema, fornecendo uma série de etapas, além de problemas semelhantes e as respectivas soluções.

## 🚀 Desafio

Você acabou de usar a técnica self-refine na atividade. Escolha qualquer programa que tenha criado e pense nas melhorias que gostaria de aplicar a ele. Agora, use a técnica self-refine para aplicar as mudanças propostas. O que achou do resultado: ficou melhor ou pior?

## Muito bem! Continue aprendendo

Depois de concluir esta lição, confira nossa [coleção de aprendizado sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprofundando seus conhecimentos sobre IA generativa!

Acesse a Lição 6, na qual aplicaremos nossos conhecimentos de engenharia de prompts [para criar aplicativos de geração de texto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->