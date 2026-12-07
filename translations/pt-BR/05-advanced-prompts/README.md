# Criando prompts avançados

[![Criando prompts avançados](../../../translated_images/pt-BR/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Vamos recapitular alguns aprendizados do capítulo anterior:

> A _engenharia_ de prompts é o processo pelo qual **orientamos o modelo para gerar respostas mais relevantes** ao fornecer instruções ou contexto mais úteis.

Há também duas etapas para escrever prompts: construir o prompt, fornecendo contexto relevante, e a _otimização_, que consiste em aprimorar o prompt gradualmente.

Neste ponto, já temos uma compreensão básica de como escrever prompts, mas precisamos nos aprofundar. Neste capítulo, você passará de experimentar vários prompts a entender por que um prompt é melhor do que outro. Você aprenderá a construir prompts seguindo algumas técnicas básicas que podem ser aplicadas a qualquer LLM.

## Introdução

Neste capítulo, abordaremos os seguintes tópicos:

- Amplie seus conhecimentos sobre engenharia de prompts aplicando diferentes técnicas aos seus prompts.
- Configure seus prompts para variar a saída.

## Objetivos de aprendizagem

Ao concluir esta lição, você será capaz de:

- Aplicar técnicas de engenharia de prompts que melhoram os resultados dos seus prompts.
- Fazer prompting que produza resultados variados ou determinísticos.

## Engenharia de prompts

Engenharia de prompts é o processo de criar prompts que produzirão o resultado desejado. A engenharia de prompts vai além de simplesmente escrever um prompt de texto. Não se trata de uma disciplina de engenharia, mas sim de um conjunto de técnicas que você pode aplicar para obter o resultado desejado.

### Um exemplo de prompt

Vamos considerar um prompt básico como este:

> Gere 10 perguntas sobre geografia.

Nesse prompt, você está, na verdade, aplicando um conjunto de técnicas diferentes de prompting.

Vamos analisar isso.

- **Contexto**, você especifica que o tema deve ser "geografia".
- **Limitação da saída**, você quer no máximo 10 perguntas.

### Limitações de prompts simples

Você pode obter ou não o resultado desejado. As perguntas serão geradas, mas geografia é um tema amplo, e talvez você não obtenha o que deseja pelos seguintes motivos:

- **Tema amplo**, você não sabe se as perguntas serão sobre países, capitais, rios e assim por diante.
- **Formato**, e se você quisesse que as perguntas fossem formatadas de uma determinada maneira?

Como você pode ver, há muito a considerar ao criar prompts.

Até agora, vimos um exemplo de prompt simples, mas a IA generativa é capaz de muito mais para ajudar pessoas em diversas funções e setores. Vamos explorar algumas técnicas básicas a seguir.

### Técnicas de prompting

Primeiro, precisamos entender que o prompting é uma propriedade _emergente_ de um LLM, o que significa que esse não é um recurso integrado ao modelo, mas algo que descobrimos à medida que o usamos.

Há algumas técnicas básicas que podemos usar para criar prompts para um LLM. Vamos explorá-las.

- **Prompting zero-shot**, esta é a forma mais básica de prompting. É um único prompt que solicita uma resposta do LLM com base exclusivamente nos dados de treinamento dele.
- **Prompting few-shot**, esse tipo de prompting orienta o LLM fornecendo um ou mais exemplos nos quais ele pode se apoiar para gerar a resposta.
- **Cadeia de pensamento**, esse tipo de prompting diz ao LLM como dividir um problema em etapas.
- **Conhecimento gerado**, para melhorar a resposta a um prompt, você pode fornecer fatos ou conhecimentos gerados além do próprio prompt.
- **Do mais simples ao mais complexo**, assim como a cadeia de pensamento, essa técnica consiste em dividir um problema em uma série de etapas e, em seguida, pedir que elas sejam executadas em ordem.
- **Autorrefinamento**, essa técnica consiste em criticar a saída do LLM e, em seguida, pedir que ele a melhore.
- **Prompting maiêutico**. O objetivo aqui é garantir que a resposta do LLM esteja correta, pedindo que ele explique várias partes da resposta. Essa é uma forma de autorrefinamento.

### Prompting zero-shot

Esse estilo de prompting é muito simples: consiste em um único prompt. Essa técnica provavelmente é a que você está usando ao começar a aprender sobre LLMs. Veja um exemplo:

- Prompt: "O que é álgebra?"
- Resposta: "Álgebra é um ramo da matemática que estuda símbolos matemáticos e as regras para manipular esses símbolos."

### Prompting few-shot

Esse estilo de prompting ajuda o modelo fornecendo alguns exemplos junto com a solicitação. Consiste em um único prompt com dados adicionais específicos para a tarefa. Veja um exemplo:

- Prompt: "Escreva um poema no estilo de Shakespeare. Aqui estão alguns exemplos de sonetos de Shakespeare:
  Soneto 18: 'Devo comparar-te a um dia de verão? És mais adorável e mais amena...'
  Soneto 116: 'Não permita que eu impeça a união de mentes sinceras. O amor não é amor quando se altera ao encontrar alterações...'
  Soneto 132: 'Teus olhos amo, e eles, compadecidos de mim, sabendo que teu coração me atormenta com desdém,...'
  Agora, escreva um soneto sobre a beleza da lua."
- Resposta: "No céu, a lua brilha suavemente, em luz prateada que espalha sua graça gentil,..."

Os exemplos fornecem ao LLM o contexto, o formato ou o estilo da saída desejada. Eles ajudam o modelo a entender a tarefa específica e a gerar respostas mais precisas e relevantes.

### Cadeia de pensamento

A cadeia de pensamento é uma técnica muito interessante, pois consiste em conduzir o LLM por uma série de etapas. A ideia é instruir o LLM de modo que ele entenda como fazer algo. Considere o exemplo a seguir, com e sem cadeia de pensamento:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

O LLM responde 5, o que está incorreto. A resposta correta é 1 maçã, de acordo com o cálculo (5 -3 -2 + 1 = 1).

Então, como podemos ensinar o LLM a fazer isso corretamente?

Vamos tentar a cadeia de pensamento. Aplicá-la significa:

1. Dar ao LLM um exemplo semelhante.
1. Mostrar o cálculo e como calculá-lo corretamente.
1. Fornecer o prompt original.

Veja como:

- Prompt: "Lisa tem 7 maçãs, joga 1 maçã fora, dá 4 maçãs a Bart e Bart devolve uma:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice tem 5 maçãs, joga 3 maçãs fora, dá 2 para Bob e Bob devolve uma. Quantas maçãs Alice tem?"
  Resposta: 1

Observe como escrevemos prompts consideravelmente mais longos, com outro exemplo, um cálculo e, depois, o prompt original, chegando à resposta correta: 1.

Como você pode ver, a cadeia de pensamento é uma técnica muito poderosa.

### Conhecimento gerado

Muitas vezes, ao construir um prompt, você quer usar dados da sua própria empresa. Você quer que parte do prompt venha da empresa e que a outra parte seja o prompt propriamente dito, que lhe interessa.

Por exemplo, veja como seu prompt poderia ser se você trabalhasse no setor de seguros:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Acima, você pode ver como o prompt é construído usando um modelo. Nesse modelo, há diversas variáveis, indicadas por `{{variable}}`, que serão substituídas por valores reais provenientes de uma API da empresa.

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

Executar esse prompt em um LLM produzirá uma resposta como esta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Como você pode ver, ele também sugere o seguro de vida, o que não deveria. Esse resultado indica que precisamos otimizar o prompt, deixando mais claro o que ele pode permitir. Depois de algumas _tentativas e erros_, chegamos ao seguinte prompt:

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

Observe como adicionar _tipo_ e _custo_, além de usar a palavra-chave _restringir_, ajuda o LLM a entender o que queremos.

Agora, obtemos a seguinte resposta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

O objetivo deste exemplo era mostrar que, embora estejamos usando uma técnica básica como _conhecimento gerado_, na maioria dos casos ainda precisamos otimizar o prompt para obter o resultado desejado.

### Do mais simples ao mais complexo

A ideia do prompting do mais simples ao mais complexo é dividir um problema maior em subproblemas. Assim, você ajuda a orientar o LLM sobre como "conquistar" o problema maior. Um bom exemplo seria a ciência de dados, em que você pode pedir ao LLM que divida um problema da seguinte forma:

> Prompt: Como fazer ciência de dados em 5 etapas?

Com seu assistente de IA respondendo:

1. Coletar dados
1. Limpar dados
1. Analisar dados
1. Plotar dados
1. Apresentar dados

### Autorrefinamento: critique os resultados

Com IAs generativas e LLMs, não dá para confiar na saída. É preciso verificá-la. Afinal, o LLM simplesmente apresenta o que tem maior probabilidade de dizer em seguida, não o que está correto. Portanto, uma boa ideia é pedir ao LLM que critique a si mesmo, o que nos leva à técnica de autorrefinamento.

O processo funciona seguindo estas etapas:

1. Prompt inicial pedindo ao LLM que resolva um problema
1. O LLM responde
1. Você critica a resposta e pede à IA que a melhore
1. O LLM responde novamente, desta vez considerando a crítica e sugerindo soluções que encontrou

Você pode repetir esse processo quantas vezes quiser.

Veja um exemplo que usa essa técnica:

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

Como você pode ver, a resposta da IA acima melhora o código sugerido inicialmente graças à crítica da primeira resposta.

### Prompting maiêutico

O prompting maiêutico é uma técnica semelhante ao autorrefinamento, mas se concentra mais em pedir ao LLM que explique a si mesmo. O objetivo é reduzir inconsistências na saída do LLM e garantir que ele chegue à resposta correta. O fluxo de trabalho é:

1. Peça ao LLM que responda a uma pergunta
1. Para cada parte da resposta, peça ao LLM que a explique com mais detalhes.
1. Se houver inconsistências, descarte as partes inconsistentes.

Repita as etapas 2 e 3 até analisar todas as partes e ficar satisfeito com a resposta.

Veja um exemplo de prompt:

> prompt: Como posso criar um plano de crise para mitigar uma pandemia em 5 etapas?
> resposta do LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Foram identificadas 5 etapas, mas podemos determinar se estão corretas? Vamos pedir ao LLM que explique cada etapa:

> prompt: Explique a primeira etapa com mais detalhes. Quais são os riscos de uma pandemia, em detalhes?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Neste ponto, queremos garantir que o LLM esteja correto, então pedimos que explique o primeiro risco com mais detalhes e esperamos que a explicação seja consistente com a resposta acima:

> prompt: Em uma pandemia, qual é o maior risco e por quê?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quais são os dois maiores riscos de uma pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

Neste ponto, o LLM é consistente e menciona "vida" e "negócios" como os dois principais riscos. Agora podemos prosseguir para a próxima etapa com bastante confiança. No entanto, não devemos confiar cegamente no LLM; devemos sempre verificar a saída.

## Varie sua saída

Os LLMs são não determinísticos por natureza, o que significa que você obterá resultados diferentes sempre que executar o mesmo prompt. Experimente o seguinte prompt, por exemplo:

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

Executar o mesmo prompt novamente gera uma resposta um pouco diferente:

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

> Então, a variação da saída é um problema?

Depende do que você está tentando fazer. Se quiser uma resposta específica, então é um problema. Se estiver tudo bem obter uma saída variada, como "Gere quaisquer 3 perguntas sobre geografia", então não é um problema.

### Usando a temperatura para variar sua saída

Certo, decidimos que queremos limitar a saída para que seja mais previsível, ou seja, mais determinística. Como fazemos isso?

A temperatura é um valor entre 0 e 1, em que 0 é o mais determinístico e 1 é o mais variado. O valor padrão é 0.7. Vamos ver o que acontece em duas execuções do mesmo prompt com a temperatura definida como 0.1:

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

Executar o prompt novamente nos dá este resultado:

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

Há apenas uma pequena diferença entre essas duas saídas. Vamos fazer o oposto desta vez e definir a temperatura como 0.9:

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

e a segunda tentativa com o valor de temperatura 0.9:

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

Como você pode ver, os resultados não poderiam ser mais diferentes.

> Observação: há mais parâmetros que você pode alterar para variar a saída, como top-k, top-p, penalidade de repetição, penalidade de comprimento e penalidade de diversidade, mas eles estão fora do escopo deste currículo.

## Boas práticas

Há muitas práticas que você pode aplicar para tentar obter o que deseja. Você encontrará seu próprio estilo à medida que usar cada vez mais a criação de prompts.

Além das técnicas que abordamos, há algumas boas práticas a considerar ao criar prompts para um LLM.

Aqui estão algumas boas práticas a considerar:

- **Especifique o contexto**. O contexto é importante; quanto mais detalhes você especificar, como domínio, tópico etc., melhor.
- Limite a saída. Se quiser um número específico de itens ou um comprimento específico, especifique isso.
- **Especifique tanto o que quanto o como**. Lembre-se de mencionar tanto o que você quer quanto como quer isso. Por exemplo: "Crie uma API Web em Python com rotas para produtos e clientes e divida-a em 3 arquivos".
- **Use modelos**. Muitas vezes, você vai querer enriquecer seus prompts com dados da sua empresa. Use modelos para fazer isso. Os modelos podem ter variáveis que você substitui por dados reais.
- **Escreva corretamente**. Os LLMs podem fornecer uma resposta correta, mas, se você escrever corretamente, obterá uma resposta melhor.

## Tarefa

Na raiz do repositório, instale as dependências da tarefa do Flask e da solução de referência.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Execute o projeto inicial a partir da raiz do repositório.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Veja um código em Python que mostra como criar uma API simples usando Flask:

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

Tente resolver a tarefa adicionando prompts adequados ao código.

> [!TIP]
> Formule um prompt pedindo para ele fazer melhorias. É uma boa ideia limitar o número de melhorias. Você também pode pedir para melhorar de uma determinada forma, por exemplo, em relação à arquitetura, ao desempenho, à segurança etc.

[Solução](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Depois de parar o servidor do projeto inicial, execute a solução usando o mesmo ambiente Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Teste de conhecimentos

Por que eu usaria a criação de prompts com cadeia de pensamento? Mostre-me 1 resposta correta e 2 respostas incorretas.

1. Para ensinar o LLM a resolver um problema.
1. B, Para ensinar o LLM a encontrar erros no código.
1. C, Para instruir o LLM a propor diferentes soluções.

A: 1, porque a cadeia de pensamento consiste em mostrar ao LLM como resolver um problema, fornecendo uma série de etapas e problemas semelhantes, além de explicar como eles foram resolvidos.

## 🚀 Desafio

Você acabou de usar a técnica "self-refine" na tarefa. Escolha qualquer programa que você criou e pense nas melhorias que gostaria de implementar. Agora, use a técnica "self-refine" para aplicar as mudanças propostas. O que você achou do resultado: melhor ou pior?

## Muito bem! Continue aprendendo

Depois de concluir esta lição, confira nossa [coleção de aprendizado de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar aprofundando seus conhecimentos sobre IA generativa!

Acesse a Lição 6, na qual aplicaremos nossos conhecimentos de Engenharia de Prompts [criando aplicativos de geração de texto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->