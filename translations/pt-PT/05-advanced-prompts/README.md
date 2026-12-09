# Criar prompts avançados

[![Criar prompts avançados](../../../translated_images/pt-PT/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Vamos recapitular algumas aprendizagens do capítulo anterior:

> A _engenharia_ de prompts é o processo através do qual **orientamos o modelo para respostas mais relevantes**, fornecendo instruções ou contexto mais úteis.

Há também duas etapas na escrita de prompts: construir o prompt, fornecendo contexto relevante, e a _otimização_, ou seja, melhorar gradualmente o prompt.

Nesta fase, já temos uma compreensão básica de como escrever prompts, mas precisamos de aprofundar o tema. Neste capítulo, vais passar da experimentação com vários prompts à compreensão das razões pelas quais um prompt é melhor do que outro. Vais aprender a construir prompts seguindo algumas técnicas básicas que podem ser aplicadas a qualquer LLM.

## Introdução

Neste capítulo, abordaremos os seguintes tópicos:

- Aprofundar os teus conhecimentos de engenharia de prompts aplicando diferentes técnicas aos teus prompts.
- Configurar os teus prompts para variar o resultado.

## Objetivos de aprendizagem

Depois de concluíres esta lição, serás capaz de:

- Aplicar técnicas de engenharia de prompts que melhoram os resultados dos teus prompts.
- Criar prompts com resultados variados ou determinísticos.

## Engenharia de prompts

A engenharia de prompts é o processo de criação de prompts que produzem o resultado pretendido. A engenharia de prompts é mais do que simplesmente escrever um prompt de texto. Não é uma disciplina de engenharia; é antes um conjunto de técnicas que podes aplicar para obter o resultado pretendido.

### Um exemplo de prompt

Vejamos um prompt básico como este:

> Gera 10 perguntas sobre geografia.

Neste prompt, estás na realidade a aplicar um conjunto de técnicas diferentes de criação de prompts.

Vamos analisar isto.

- **Contexto**, especificas que deve ser sobre «geografia».
- **Limitação do resultado**, pretendes obter no máximo 10 perguntas.

### Limitações dos prompts simples

Podes ou não obter o resultado pretendido. As perguntas serão geradas, mas a geografia é um tema vasto e talvez não obtenhas o que pretendes pelas seguintes razões:

- **Tema vasto**, não sabes se será sobre países, capitais, rios, entre outros.
- **Formato**, e se quisesses que as perguntas fossem formatadas de uma determinada maneira?

Como podes ver, há muito a considerar ao criar prompts.

Até agora, vimos um exemplo de prompt simples, mas a IA generativa é capaz de fazer muito mais para ajudar pessoas em várias funções e setores. Vamos explorar algumas técnicas básicas.

### Técnicas de criação de prompts

Primeiro, precisamos de compreender que a criação de prompts é uma propriedade _emergente_ de um LLM, o que significa que não é uma funcionalidade incorporada no modelo, mas algo que descobrimos à medida que o utilizamos.

Existem algumas técnicas básicas que podemos utilizar para criar prompts para um LLM. Vamos explorá-las.

- **Criação de prompts zero-shot**, esta é a forma mais básica de criar prompts. Consiste num único prompt que pede uma resposta ao LLM com base exclusivamente nos seus dados de treino.
- **Criação de prompts few-shot**, este tipo de criação de prompts orienta o LLM fornecendo um ou mais exemplos nos quais se pode basear para gerar a resposta.
- **Cadeia de pensamento**, este tipo de criação de prompts indica ao LLM como decompor um problema em etapas.
- **Conhecimento gerado**, para melhorar a resposta a um prompt, podes fornecer factos ou conhecimentos gerados juntamente com o teu prompt.
- **Do mais simples para o mais complexo**, tal como a cadeia de pensamento, esta técnica consiste em decompor um problema numa série de etapas e, em seguida, pedir que sejam executadas por ordem.
- **Autoaperfeiçoamento**, esta técnica consiste em criticar o resultado do LLM e, em seguida, pedir-lhe que o melhore.
- **Criação de prompts maiêutica**. O objetivo é garantir que a resposta do LLM está correta, pedindo-lhe que explique várias partes da resposta. É uma forma de autoaperfeiçoamento.

### Criação de prompts zero-shot

Este estilo de criação de prompts é muito simples e consiste num único prompt. É provavelmente a técnica que estás a utilizar enquanto começas a aprender sobre LLMs. Eis um exemplo:

- Prompt: «O que é a álgebra?»
- Resposta: «A álgebra é um ramo da matemática que estuda símbolos matemáticos e as regras para manipular esses símbolos.»

### Criação de prompts few-shot

Este estilo de criação de prompts ajuda o modelo ao fornecer alguns exemplos juntamente com o pedido. Consiste num único prompt com dados adicionais específicos da tarefa. Eis um exemplo:

- Prompt: «Escreve um poema ao estilo de Shakespeare. Eis alguns exemplos de sonetos de Shakespeare.:
  Soneto 18: 'Devo comparar-te a um dia de verão? Tu és mais adorável e mais temperada...'
  Soneto 116: 'Não me oponha impedimentos ao casamento de almas verdadeiras. O amor não é amor se muda quando encontra mudança...'
  Soneto 132: 'Amo os teus olhos, e eles, apiedando-se de mim, sabendo que o teu coração me atormenta com desdém,...'
  Agora, escreve um soneto sobre a beleza da lua.»
- Resposta: «No céu, a lua brilha suavemente, em luz prateada que espalha a sua terna graça,...»

Os exemplos fornecem ao LLM o contexto, o formato ou o estilo do resultado pretendido. Ajudam o modelo a compreender a tarefa específica e a gerar respostas mais precisas e relevantes.

### Cadeia de pensamento

A cadeia de pensamento é uma técnica muito interessante, pois consiste em conduzir o LLM por uma série de etapas. A ideia é instruir o LLM de forma a que compreenda como fazer algo. Considera o seguinte exemplo, com e sem cadeia de pensamento:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

O LLM responde 5, o que está incorreto. A resposta correta é 1 maçã, de acordo com o cálculo (5 -3 -2 + 1 = 1).

Como podemos ensinar o LLM a fazer isto corretamente?

Vamos experimentar a cadeia de pensamento. Aplicar a cadeia de pensamento significa:

1. Dar ao LLM um exemplo semelhante.
1. Mostrar o cálculo e como o calcular corretamente.
1. Fornecer o prompt original.

Eis como:

- Prompt: «A Lisa tem 7 maçãs, atira 1 maçã, dá 4 maçãs ao Bart e o Bart devolve uma:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  A Alice tem 5 maçãs, atira 3 maçãs, dá 2 ao Bob e o Bob devolve uma. Quantas maçãs tem a Alice?»
  Resposta: 1

Repara que escrevemos prompts substancialmente mais longos, com outro exemplo, um cálculo e, em seguida, o prompt original, e chegamos à resposta correta: 1.

Como podes ver, a cadeia de pensamento é uma técnica muito poderosa.

### Conhecimento gerado

Muitas vezes, quando pretendes construir um prompt, queres fazê-lo utilizando os dados da tua própria empresa. Queres que parte do prompt provenha da empresa e que a outra parte seja o prompt propriamente dito que te interessa.

Por exemplo, se trabalhas no setor dos seguros, o teu prompt poderia ter o seguinte aspeto:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Acima, podes ver como o prompt é construído utilizando um modelo. No modelo existem várias variáveis, indicadas por `{{variable}}`, que serão substituídas por valores reais provenientes de uma API da empresa.

Eis um exemplo do aspeto que o prompt poderia ter depois de as variáveis serem substituídas por conteúdo da tua empresa:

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

Executar este prompt num LLM produzirá uma resposta semelhante a esta:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Como podes ver, também sugere o seguro de vida, o que não deveria acontecer. Este resultado indica que precisamos de otimizar o prompt, tornando-o mais claro quanto ao que pode permitir. Após alguma _tentativa e erro_, chegamos ao seguinte prompt:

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

Repara que acrescentar _tipo_ e _custo_, bem como utilizar a palavra-chave _restringir_, ajuda o LLM a compreender o que pretendemos.

Agora obtemos a seguinte resposta:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

O objetivo deste exemplo era mostrar que, embora estejamos a utilizar uma técnica básica como o _conhecimento gerado_, na maioria dos casos continuamos a precisar de otimizar o prompt para obter o resultado pretendido.

### Do mais simples para o mais complexo

A ideia da criação de prompts do mais simples para o mais complexo é decompor um problema maior em subproblemas. Desta forma, ajudas a orientar o LLM sobre como «conquistar» o problema maior. Um bom exemplo poderia ser a ciência de dados, em que podes pedir ao LLM para dividir um problema da seguinte forma:

> Prompt: Como fazer ciência de dados em 5 etapas?

Com o teu assistente de IA a responder:

1. Recolher dados
1. Limpar os dados
1. Analisar os dados
1. Representar graficamente os dados
1. Apresentar os dados

### Autoaperfeiçoamento: criticar os resultados

Com as IAs generativas e os LLMs, não podes confiar no resultado. Tens de o verificar. Afinal, o LLM limita-se a apresentar aquilo que é mais provável dizer a seguir, não aquilo que está correto. Por isso, uma boa ideia é pedir ao LLM que se critique a si próprio, o que nos leva à técnica de autoaperfeiçoamento.

Funciona da seguinte forma:

1. Prompt inicial a pedir ao LLM que resolva um problema
1. O LLM responde
1. Criticas a resposta e pedes à IA que a melhore
1. O LLM volta a responder, desta vez tendo em conta a crítica e sugerindo soluções que encontrou

Podes repetir este processo as vezes que quiseres.

Eis um exemplo da utilização desta técnica:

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

Como podes ver, a resposta da IA acima melhora o primeiro código sugerido graças à crítica da primeira resposta.

### Criação de prompts maiêutica

A criação de prompts maiêutica é uma técnica semelhante ao autoaperfeiçoamento, mas consiste mais em pedir ao LLM que se explique. O objetivo é reduzir as inconsistências no resultado do LLM para garantir que chega à resposta correta. O processo a seguir é:

1. Pedir ao LLM que responda a uma pergunta
1. Para cada parte da resposta, pedir ao LLM que a explique com mais detalhe.
1. Se existirem inconsistências, descartar as partes inconsistentes.

Repetir os passos 2 e 3 até teres analisado todas as partes e ficares satisfeito com a resposta.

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

Foram identificadas 5 etapas, mas podemos determinar se estão corretas? Vamos pedir ao LLM que explique cada etapa:

> prompt: Explica a primeira etapa com mais detalhe. Quais são os riscos de uma pandemia, em detalhe?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Nesta fase, queremos certificar-nos de que o LLM está correto, por isso pedimos-lhe que explique o primeiro risco com mais detalhe e esperamos que seja consistente com a resposta acima:

> prompt: Numa pandemia, qual é o maior risco e porquê?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Quais são os dois maiores riscos numa pandemia?

```text
The two biggest risks are loss of life and loss of business.
```

Nesta fase, o LLM é consistente e indica a «vida» e os «negócios» como os dois principais riscos. Podemos agora avançar para a etapa seguinte com bastante confiança. No entanto, não devemos confiar cegamente no LLM; devemos sempre verificar o resultado.

## Variar o resultado

Os LLMs são, por natureza, não determinísticos, o que significa que obterás resultados diferentes sempre que executares o mesmo prompt. Experimenta, por exemplo, o seguinte prompt:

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

Executar novamente o mesmo prompt gera uma resposta ligeiramente diferente:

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

Depende do que estás a tentar fazer. Se pretendes uma resposta específica, então é um problema. Se não te importares com resultados variados, como «Gera 3 perguntas quaisquer sobre geografia», então não é um problema.

### Utilizar a temperatura para variar o resultado

Certo, decidimos que queremos limitar o resultado para ser mais previsível, ou seja, mais determinístico. Como fazemos isso?

A temperatura é um valor entre 0 e 1, em que 0 é o mais determinístico e 1 o mais variado. O valor predefinido é 0.7. Vejamos o que acontece com duas execuções do mesmo prompt, com a temperatura definida para 0.1:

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

Executar novamente o prompt dá-nos este resultado:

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

Há apenas uma pequena diferença entre estes dois resultados. Desta vez, vamos fazer o contrário e definir a temperatura como 0.9:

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

e a segunda tentativa com a temperatura definida como 0.9:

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

Como podes ver, os resultados não podiam ser mais diferentes.

> Nota: existem mais parâmetros que podes alterar para variar o resultado, como top-k, top-p, penalização de repetição, penalização de comprimento e penalização de diversidade, mas estão fora do âmbito deste currículo.

## Boas práticas

Há muitas práticas que pode aplicar para tentar obter o que pretende. Irá encontrar o seu próprio estilo à medida que utilizar cada vez mais a criação de prompts.

Além das técnicas que abordámos, existem algumas boas práticas a considerar ao criar prompts para um LLM.

Eis algumas boas práticas a considerar:

- **Especifique o contexto**. O contexto é importante; quanto mais especificar, por exemplo, o domínio, o tópico, etc., melhor.
- Limite o resultado. Se pretender um número específico de itens ou um comprimento específico, especifique-o.
- **Especifique tanto o que pretende como a forma**. Lembre-se de mencionar tanto o que pretende como a forma como o pretende; por exemplo, "Crie uma API Web em Python com as rotas products e customers e divida-a em 3 ficheiros".
- **Utilize modelos**. Muitas vezes, poderá querer enriquecer os seus prompts com dados da sua empresa. Utilize modelos para o fazer. Os modelos podem conter variáveis que substitui por dados reais.
- **Escreva corretamente**. Os LLM podem dar-lhe uma resposta correta, mas se escrever corretamente, obterá uma resposta melhor.

## Exercício

A partir da raiz do repositório, instale as dependências do exercício Flask e da solução de referência.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Execute o projeto inicial a partir da raiz do repositório.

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

Utilize um assistente de IA, como o GitHub Copilot ou o ChatGPT, e aplique a técnica "self-refine" para melhorar o código.

## Solução

Tente resolver o exercício adicionando prompts adequados ao código.

> [!TIP]
> Formule um prompt para pedir que o melhore; é boa ideia limitar o número de melhorias. Também pode pedir-lhe que o melhore de uma determinada forma, por exemplo, em termos de arquitetura, desempenho, segurança, etc.

[Solução](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Depois de parar o servidor inicial, execute a solução utilizando o mesmo ambiente Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Teste de conhecimentos

Porque utilizaria a técnica de prompting de cadeia de pensamento? Mostre-me 1 resposta correta e 2 respostas incorretas.

1. Para ensinar o LLM a resolver um problema.
1. B, Para ensinar o LLM a encontrar erros no código.
1. C, Para instruir o LLM a propor diferentes soluções.

A: 1, porque a cadeia de pensamento consiste em mostrar ao LLM como resolver um problema, fornecendo-lhe uma série de passos, bem como problemas semelhantes e a forma como foram resolvidos.

## 🚀 Desafio

Acabou de utilizar a técnica self-refine no exercício. Pegue em qualquer programa que tenha criado e pense nas melhorias que gostaria de implementar. Agora, utilize a técnica self-refine para aplicar as alterações propostas. O que achou do resultado? Ficou melhor ou pior?

## Muito bem! Continue a aprender

Depois de concluir esta lição, consulte a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprofundar os seus conhecimentos sobre IA generativa!

Avance para a Lição 6, onde aplicaremos os nossos conhecimentos de engenharia de prompts [criando aplicações de geração de texto](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->