# Criar prompts avançados

[![Criar prompts avançados](../../../translated_images/pt-PT/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Vamos recapitular algumas aprendizagens do capítulo anterior:

> A _engenharia de prompts_ é o processo pelo qual **orientamos o modelo para obter respostas mais relevantes** fornecendo instruções ou contexto mais úteis.

Há também duas etapas na criação de prompts: construir o prompt, fornecendo contexto relevante, e _otimizá-lo_, para o melhorar gradualmente.

Nesta fase, já temos algumas noções básicas sobre como escrever prompts, mas precisamos de aprofundar o tema. Neste capítulo, vai passar da experimentação com vários prompts à compreensão do motivo por que um prompt é melhor do que outro. Vai aprender a construir prompts seguindo algumas técnicas básicas que podem ser aplicadas a qualquer LLM.

## Introdução

Neste capítulo, vamos abordar os seguintes tópicos:

- Aprofundar os seus conhecimentos sobre engenharia de prompts, aplicando diferentes técnicas aos seus prompts.
- Configurar os seus prompts para variar o resultado.

## Objetivos de aprendizagem

Depois de concluir esta lição, será capaz de:

- Aplicar técnicas de engenharia de prompts que melhoram os resultados dos seus prompts.
- Criar prompts que produzam resultados variados ou determinísticos.

## Engenharia de prompts

A engenharia de prompts é o processo de criar prompts que produzem o resultado pretendido. A engenharia de prompts é mais do que simplesmente escrever um prompt de texto. Não é uma disciplina de engenharia; é antes um conjunto de técnicas que pode aplicar para obter o resultado pretendido.

### Um exemplo de prompt

Vejamos um prompt básico, como este:

> Gera 10 perguntas sobre geografia.

Neste prompt, está, na verdade, a aplicar um conjunto de diferentes técnicas de prompting.

Vamos analisar isto.

- **Contexto**, especifica que deve ser sobre «geografia».
- **Limitar o resultado**, pretende obter, no máximo, 10 perguntas.

### Limitações do prompting simples

Pode ou não obter o resultado pretendido. As perguntas serão geradas, mas a geografia é um tema vasto e talvez não obtenha aquilo que pretende pelas seguintes razões:

- **Tema vasto**, não sabe se as perguntas serão sobre países, capitais, rios, etc.
- **Formato**, e se quisesse que as perguntas fossem formatadas de uma determinada maneira?

Como pode ver, há muito a considerar ao criar prompts.

Até agora, vimos um exemplo de um prompt simples, mas a IA generativa é capaz de fazer muito mais para ajudar pessoas em diversas funções e setores. Vamos explorar a seguir algumas técnicas básicas.

### Técnicas de prompting

Em primeiro lugar, precisamos de compreender que o prompting é uma _propriedade emergente_ de um LLM, o que significa que não se trata de uma funcionalidade incorporada no modelo, mas sim de algo que descobrimos ao utilizá-lo.

Há algumas técnicas básicas que podemos utilizar para criar prompts para um LLM. Vamos explorá-las.

- **Prompting zero-shot**, esta é a forma mais básica de prompting. Consiste num único prompt que pede uma resposta ao LLM, com base exclusivamente nos dados de treino do modelo.
- **Prompting few-shot**, este tipo de prompting orienta o LLM, fornecendo um ou mais exemplos em que se pode basear para gerar a resposta.
- **Cadeia de pensamento**, este tipo de prompting indica ao LLM como decompor um problema em etapas.
- **Conhecimento gerado**, para melhorar a resposta a um prompt, pode fornecer factos ou conhecimentos gerados, para além do próprio prompt.
- **Do mais simples ao mais complexo**, à semelhança da cadeia de pensamento, esta técnica consiste em decompor um problema numa série de etapas e, em seguida, pedir que sejam executadas pela ordem indicada.
- **Autorrefinamento**, esta técnica consiste em criticar o resultado do LLM e, depois, pedir-lhe que o melhore.
- **Prompting maiêutico**. O objetivo é garantir que a resposta do LLM está correta, pedindo-lhe que explique várias partes da resposta. Esta é uma forma de autorrefinamento.

### Prompting zero-shot

Este estilo de prompting é muito simples: consiste num único prompt. É provavelmente a técnica que está a utilizar ao começar a aprender sobre LLMs. Eis um exemplo:

- Prompt: «O que é álgebra?»
- Resposta: «A álgebra é um ramo da matemática que estuda símbolos matemáticos e as regras para manipular esses símbolos.»

### Prompting few-shot

Este estilo de prompting ajuda o modelo ao fornecer-lhe alguns exemplos juntamente com o pedido. Consiste num único prompt com dados adicionais específicos da tarefa. Eis um exemplo:

- Prompt: «Escreve um poema ao estilo de Shakespeare. Aqui estão alguns exemplos de sonetos de Shakespeare:
  Soneto 18: “Devo comparar-te a um dia de verão? Tu és mais belo e mais temperado...”
  Soneto 116: “Que não haja impedimentos à união de almas sinceras. Amor não é amor se muda quando encontra mudança...”
  Soneto 132: “Amo os teus olhos, que, condoídos de mim, sabendo que o teu coração me atormenta com desdém, ...”
  Agora, escreve um soneto sobre a beleza da lua.»
- Resposta: «No céu, a lua brilha suavemente, numa luz prateada que espalha a sua graça gentil...»

Os exemplos fornecem ao LLM o contexto, o formato ou o estilo do resultado pretendido. Ajudam o modelo a compreender a tarefa específica e a gerar respostas mais precisas e relevantes.

### Cadeia de pensamento

A cadeia de pensamento é uma técnica muito interessante, pois consiste em conduzir o LLM ao longo de uma série de etapas. A ideia é instruir o LLM de forma a que compreenda como fazer algo. Considere o exemplo seguinte, com e sem cadeia de pensamento:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

O LLM responde 5, o que está incorreto. A resposta correta é 1 maçã, de acordo com o cálculo (5 -3 -2 + 1 = 1).

Então, como podemos ensinar o LLM a fazer isto corretamente?

Vamos experimentar a cadeia de pensamento. Aplicá-la significa:

1. Dar ao LLM um exemplo semelhante.
1. Mostrar o cálculo e explicar como o fazer corretamente.
1. Fornecer o prompt original.

Eis como:

- Prompt: «A Lisa tem 7 maçãs, deita fora 1 maçã, dá 4 maçãs ao Bart e o Bart devolve-lhe uma:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  A Alice tem 5 maçãs, deita fora 3 maçãs, dá 2 ao Bob e o Bob devolve-lhe uma. Quantas maçãs tem a Alice?»
  Resposta: 1

Repare como escrevemos prompts substancialmente mais longos, com outro exemplo, um cálculo e, em seguida, o prompt original, e chegamos à resposta correta: 1.

Como pode ver, a cadeia de pensamento é uma técnica muito poderosa.

### Conhecimento gerado

Muitas vezes, ao criar um prompt, vai querer fazê-lo com base nos dados da sua própria empresa. Uma parte do prompt deve vir da empresa e a outra deve ser o prompt propriamente dito que pretende utilizar.

Por exemplo, se trabalhar no setor dos seguros, o seu prompt poderá ter o seguinte aspeto:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Acima, pode ver como o prompt é construído com um modelo. O modelo contém várias variáveis, assinaladas por `{{variable}}`, que serão substituídas por valores reais provenientes de uma API da empresa.

Eis um exemplo de como poderá ficar o prompt depois de as variáveis serem substituídas por conteúdo da sua empresa:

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

A execução deste prompt num LLM produzirá uma resposta semelhante a esta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Como pode ver, também sugere o seguro de vida, o que não devia acontecer. Este resultado indica que precisamos de otimizar o prompt, tornando mais claro aquilo que pode permitir. Depois de alguma _tentativa e erro_, chegamos ao seguinte prompt:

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

Repare que acrescentar _tipo_ e _custo_ e utilizar também a palavra-chave _restringir_ ajuda o LLM a compreender o que pretendemos.

Agora, obtemos a seguinte resposta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

O objetivo deste exemplo era mostrar que, apesar de utilizarmos uma técnica básica, como o _conhecimento gerado_, na maioria dos casos, ainda precisamos de otimizar o prompt para obter o resultado pretendido.

### Do mais simples ao mais complexo

A ideia do prompting do mais simples ao mais complexo consiste em decompor um problema maior em subproblemas. Assim, ajuda a orientar o LLM sobre como «conquistar» o problema maior. Um bom exemplo seria a ciência de dados, em que pode pedir ao LLM para dividir um problema da seguinte forma:

> Prompt: Como fazer ciência de dados em 5 etapas?

E o seu assistente de IA responde:

1. Recolher dados
1. Limpar dados
1. Analisar dados
1. Representar dados graficamente
1. Apresentar dados

### Autorrefinamento: criticar os resultados

Não se pode confiar nos resultados de IAs generativas e LLMs. É preciso verificá-los. Afinal, o LLM limita-se a apresentar aquilo que tem maior probabilidade de dizer a seguir, não aquilo que está correto. Por isso, uma boa ideia é pedir ao LLM que se critique a si próprio, o que nos leva à técnica de autorrefinamento.

O processo consiste em seguir estas etapas:

1. Prompt inicial que pede ao LLM para resolver um problema
1. O LLM responde
1. Critica a resposta e pede à IA que a melhore
1. O LLM volta a responder, desta vez tendo em conta a crítica e sugerindo soluções que encontrou

Pode repetir este processo as vezes que quiser.

Eis um exemplo que utiliza esta técnica:

> Prompt: «Cria uma API Web em Python com rotas para produtos e clientes»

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

> Prompt: sugere 3 melhorias para o código acima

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

Como pode ver, a resposta da IA acima melhora o primeiro código sugerido graças à crítica da primeira resposta.

### Prompting maiêutico

O prompting maiêutico é uma técnica semelhante ao autorrefinamento, mas consiste mais em pedir ao LLM que se explique. O objetivo é reduzir as inconsistências nos resultados do LLM, para garantir que chega à resposta correta. O fluxo de trabalho a seguir é:

1. Pedir ao LLM que responda a uma pergunta
1. Para cada parte da resposta, pedir ao LLM que a explique com mais pormenor.
1. Se houver inconsistências, descartar as partes inconsistentes.

Repetir as etapas 2 e 3 até analisar todas as partes e ficar satisfeito com a resposta.

Eis um exemplo de prompt:

> prompt: Como posso criar um plano de crise para mitigar uma pandemia em 5 etapas?
> Resposta do LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Foram identificadas 5 etapas, mas será que podemos determinar se estão corretas? Vamos pedir ao LLM que explique cada etapa:

> prompt: Explica a primeira etapa com mais pormenor. Quais são os riscos específicos de uma pandemia?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Nesta fase, queremos garantir que o LLM está correto. Por isso, pedimos-lhe que explique o primeiro risco com mais pormenor e esperamos que seja coerente com a resposta anterior:

> prompt: Numa pandemia, qual é o maior risco e porquê?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quais são os dois maiores riscos de uma pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

Nesta fase, o LLM é coerente e identifica a «vida» e os «negócios» como os dois principais riscos. Podemos agora avançar para a etapa seguinte com alguma confiança. No entanto, não devemos confiar cegamente no LLM; devemos verificar sempre os resultados.

## Varie os seus resultados

Os LLMs são, por natureza, não determinísticos, o que significa que obterá resultados diferentes sempre que executar o mesmo prompt. Experimente, por exemplo, o seguinte prompt:

> «Gera código para uma API Web em Python»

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

A execução do mesmo prompt novamente gera uma resposta ligeiramente diferente:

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

> Então, os resultados variados são um problema?

Depende do que está a tentar fazer. Se pretende uma resposta específica, então é um problema. Se não se importa com resultados variados, como em «Gera 3 perguntas quaisquer sobre geografia», então não é um problema.

### Utilizar a temperatura para variar os resultados

Certo, decidimos que queremos limitar os resultados para os tornar mais previsíveis, ou seja, mais determinísticos. Como podemos fazê-lo?

A temperatura é um valor entre 0 e 1, em que 0 é o mais determinístico e 1 é o mais variado. O valor predefinido é 0,7. Vejamos o que acontece em duas execuções do mesmo prompt com a temperatura definida como 0,1:

> «Gera código para uma API Web em Python»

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

Ao executar novamente o prompt, obtemos este resultado:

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

Há apenas uma diferença mínima entre estes dois resultados. Desta vez, vamos fazer o contrário e definir a temperatura como 0,9:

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

e a segunda tentativa com o valor da temperatura definido como 0,9:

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

Como pode ver, os resultados não podiam ser mais diferentes.

> Note que há mais parâmetros que pode alterar para variar os resultados, como top-k, top-p, penalização de repetição, penalização de comprimento e penalização de diversidade, mas estes estão fora do âmbito deste currículo.

## Boas práticas

Há muitas práticas que podes aplicar para tentares obter o que pretendes. À medida que usares cada vez mais a engenharia de prompts, encontrarás o teu próprio estilo.

Além das técnicas que abordámos, há algumas boas práticas a ter em conta ao criar prompts para um LLM.

Eis algumas boas práticas a ter em conta:

- **Especifica o contexto**. O contexto é importante; quanto mais detalhes especificares, como o domínio, o tema, etc., melhor.
- Limita a resposta. Se pretenderes um número específico de itens ou uma extensão específica, indica-o.
- **Especifica tanto o que pretendes como a forma**. Não te esqueças de indicar tanto o que pretendes como a forma como o pretendes. Por exemplo: "Cria uma API Web em Python com as rotas products e customers e divide-a em 3 ficheiros".
- **Usa modelos**. Muitas vezes, vais querer enriquecer os teus prompts com dados da tua empresa. Usa modelos para o fazer. Os modelos podem ter variáveis que substituis por dados reais.
- **Escreve corretamente**. Os LLM podem dar-te uma resposta correta, mas, se escreveres corretamente, obterás uma resposta melhor.

## Exercício

A partir da raiz do repositório, instala as dependências do exercício e da solução de referência em Flask.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Executa o projeto inicial a partir da raiz do repositório.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Eis código em Python que mostra como criar uma API simples com Flask:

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

Usa um assistente de IA, como o GitHub Copilot ou o ChatGPT, e aplica a técnica «self-refine» para melhorar o código.

## Solução

Tenta resolver o exercício adicionando prompts adequados ao código.

> [!TIP]
> Formula um prompt para pedir que o melhore. É boa ideia limitar o número de melhorias. Também podes pedir para o melhorar de uma forma específica, por exemplo, em termos de arquitetura, desempenho, segurança, etc.

[Solução](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Depois de parares o servidor do projeto inicial, executa a solução usando o mesmo ambiente Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Verifica os teus conhecimentos

Porque usaria prompts de cadeia de pensamento? Mostra-me 1 resposta correta e 2 respostas incorretas.

1. Para ensinar o LLM a resolver um problema.
1. B, para ensinar o LLM a encontrar erros no código.
1. C, para instruir o LLM a apresentar diferentes soluções.

A: 1, porque a cadeia de pensamento consiste em mostrar ao LLM como resolver um problema, fornecendo-lhe uma série de passos e exemplos de problemas semelhantes e da forma como foram resolvidos.

## 🚀 Desafio

Acabaste de usar a técnica «self-refine» no exercício. Escolhe qualquer programa que tenhas criado e pensa nas melhorias que gostarias de aplicar. Agora, usa a técnica «self-refine» para aplicar as alterações propostas. O que achaste do resultado: melhor ou pior?

## Excelente trabalho! Continua a aprender

Depois de concluíres esta lição, consulta a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuares a aprofundar os teus conhecimentos de IA generativa!

Avança para a Lição 6, onde aplicaremos os nossos conhecimentos de engenharia de prompts através da [criação de aplicações de geração de texto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->