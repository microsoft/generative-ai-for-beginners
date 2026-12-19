# Integração com chamadas de funções

[![Integração com chamadas de funções](../../../translated_images/pt-PT/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Já aprendeu bastante nas lições anteriores. No entanto, podemos melhorar ainda mais. Podemos, por exemplo, obter um formato de resposta mais consistente, para facilitar o seu processamento posterior. Também podemos querer adicionar dados de outras fontes para enriquecer ainda mais a nossa aplicação.

Este capítulo procura abordar os problemas mencionados acima.

## Introdução

Esta lição aborda:

- Explicar o que são chamadas de funções e quais são os seus casos de utilização.
- Criar uma chamada de função com o Azure OpenAI.
- Integrar uma chamada de função numa aplicação.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Explicar a finalidade da utilização de chamadas de funções.
- Configurar uma chamada de função com o Azure OpenAI Service.
- Conceber chamadas de funções eficazes para o caso de utilização da sua aplicação.

## Cenário: melhorar o nosso chatbot com funções

Nesta lição, queremos criar uma funcionalidade para a nossa startup na área da educação que permita aos utilizadores usar um chatbot para encontrar cursos técnicos. Recomendaremos cursos adequados ao seu nível de competências, função atual e tecnologia de interesse.

Para concluir este cenário, vamos combinar:

- `Azure OpenAI` para criar uma experiência de conversação para o utilizador.
- `Microsoft Learn Catalog API` para ajudar os utilizadores a encontrar cursos com base no pedido que fizerem.
- `Function Calling` para receber a consulta do utilizador e enviá-la para uma função que fará o pedido à API.

Para começar, vejamos por que razão quereríamos utilizar chamadas de funções:

## Porquê utilizar chamadas de funções

Antes das chamadas de funções, as respostas de um LLM não tinham estrutura e eram inconsistentes. Os programadores tinham de escrever código de validação complexo para garantir que conseguiam processar cada variação de resposta. Os utilizadores não podiam obter respostas a perguntas como «Qual é o tempo atual em Estocolmo?». Isto acontece porque os modelos estavam limitados aos dados disponíveis no momento do respetivo treino.

As chamadas de funções são uma funcionalidade do Azure OpenAI Service que permite ultrapassar as seguintes limitações:

- **Formato de resposta consistente**. Se conseguirmos controlar melhor o formato da resposta, será mais fácil integrá-la posteriormente noutros sistemas.
- **Dados externos**. Possibilidade de utilizar dados de outras fontes da aplicação num contexto de conversação.

## Ilustrar o problema através de um cenário

> Recomendamos que utilize o [bloco de notas incluído](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) se quiser executar o cenário abaixo. Também pode simplesmente acompanhar a leitura enquanto ilustramos um problema que as funções podem ajudar a resolver.

Vejamos o exemplo que ilustra o problema do formato das respostas:

Suponhamos que queremos criar uma base de dados com informações dos alunos para lhes podermos recomendar o curso certo. Abaixo temos duas descrições de alunos com dados muito semelhantes.

1. Estabeleça uma ligação ao recurso do Azure OpenAI:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   Abaixo encontra algum código Python para configurar a nossa ligação ao Azure OpenAI. Como utilizamos o ponto final v1, só precisamos de definir o `api_key` e o `base_url` (não `api_version` é necessário).

1. Criar duas descrições de alunos com variáveis `student_1_description` e `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Queremos enviar as descrições dos alunos acima para um LLM, para que analise os dados. Posteriormente, estes dados podem ser utilizados na nossa aplicação e enviados para uma API ou armazenados numa base de dados.

1. Vamos criar dois prompts idênticos, nos quais indicamos ao LLM que informações nos interessam:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Os prompts acima instruem o LLM a extrair informações e a devolver a resposta em formato JSON.

1. Depois de configurar os prompts e a ligação ao Azure OpenAI, vamos agora enviá-los ao LLM utilizando `client.responses.create`. Armazenamos o prompt na variável `input` e atribuímos-lhe a função `user`. Isto simula uma mensagem escrita por um utilizador num chatbot.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Agora podemos enviar ambos os pedidos ao LLM e analisar a resposta recebida, obtendo-a da seguinte forma `openai_response1.output_text`.

1. Por último, podemos converter a resposta para o formato JSON chamando `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Resposta 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Resposta 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Apesar de os prompts serem iguais e as descrições serem semelhantes, os valores da propriedade `Grades` apresentam formatos diferentes, pois por vezes podemos obter o formato `3.7` ou `3.7 GPA` por exemplo.

   Este resultado deve-se ao facto de o LLM receber dados sem estrutura sob a forma de um prompt escrito e também devolver dados sem estrutura. Precisamos de um formato estruturado para sabermos o que esperar ao armazenar ou utilizar estes dados

Então, como resolvemos o problema da formatação? Ao utilizar chamadas de funções, podemos garantir que recebemos dados estruturados. Quando se utilizam chamadas de funções, o LLM não chama nem executa efetivamente funções. Em vez disso, criamos uma estrutura que o LLM deve seguir nas suas respostas. Depois, utilizamos essas respostas estruturadas para determinar que função executar nas nossas aplicações.

![fluxo de funções](../../../translated_images/pt-PT/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Em seguida, podemos pegar no resultado devolvido pela função e enviá-lo ao LLM. O LLM responderá então em linguagem natural à consulta do utilizador.

## Casos de utilização das chamadas de funções

Há muitos casos de utilização em que as chamadas de funções podem melhorar a sua aplicação, por exemplo:

- **Chamar ferramentas externas**. Os chatbots são excelentes a responder às perguntas dos utilizadores. Com chamadas de funções, podem utilizar as mensagens dos utilizadores para realizar determinadas tarefas. Por exemplo, um aluno pode pedir ao chatbot: «Envie um e-mail ao meu professor a dizer que preciso de mais ajuda com esta matéria». Isto pode fazer uma chamada de função para `send_email(to: string, body: string)`

- **Criar consultas de API ou de bases de dados**. Os utilizadores podem encontrar informações utilizando linguagem natural, que é convertida numa consulta formatada ou num pedido à API. Por exemplo, um professor pode perguntar «Quais são os alunos que concluíram o último trabalho?», o que poderia chamar uma função com o nome `get_completed(student_name: string, assignment: int, current_status: string)`

- **Criar dados estruturados**. Os utilizadores podem fornecer um bloco de texto ou um ficheiro CSV e utilizar o LLM para extrair informações importantes. Por exemplo, um aluno pode converter um artigo da Wikipédia sobre acordos de paz em cartões de estudo gerados por IA. Isto pode ser feito com uma função chamada `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Criar a sua primeira chamada de função

O processo de criação de uma chamada de função inclui 3 passos principais:

1. **Fazer** uma chamada à Responses API com uma lista das suas funções (ferramentas) e uma mensagem do utilizador.
2. **Ler** a resposta do modelo para realizar uma ação, ou seja, executar uma função ou uma chamada à API.
3. **Fazer** outra chamada à Responses API com a resposta da sua função, para utilizar essa informação e criar uma resposta para o utilizador.

![Fluxo do LLM](../../../translated_images/pt-PT/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Passo 1 - criar mensagens

O primeiro passo consiste em criar uma mensagem do utilizador. Pode atribuí-la dinamicamente utilizando o valor de um campo de texto ou definir aqui um valor. Se esta for a sua primeira vez a trabalhar com a Responses API, precisamos de definir a `role` e o `content` da mensagem.

A `role` pode ser `system` (a criação de regras para), `assistant` (o modelo) ou `user` (o utilizador final). Para as chamadas de funções, vamos defini-la como `user` e incluir uma pergunta de exemplo.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Atribuir funções diferentes deixa claro para o LLM se é o sistema ou o utilizador que está a dizer algo, o que ajuda a criar um histórico de conversação que o LLM pode utilizar como contexto.

### Passo 2 - criar funções

Em seguida, vamos definir uma função e os respetivos parâmetros. Aqui vamos utilizar apenas uma função, chamada `search_courses` mas pode criar várias funções.

> **Importante** : As funções são incluídas na mensagem do sistema enviada ao LLM e contam para o limite de tokens disponíveis.

Abaixo, criamos as funções como uma matriz de elementos. Cada elemento é uma ferramenta no formato simples da Responses API, com as propriedades `type`, `name`, `description` e `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

Vejamos mais detalhadamente cada instância de função:

- `name` - O nome da função que queremos chamar.
- `description` - A descrição do funcionamento da função. É importante ser específico e claro.
- `parameters` - Uma lista de valores e formatos que queremos que o modelo produza na resposta. A matriz de parâmetros é composta por elementos com as seguintes propriedades:
  1.  `type` - O tipo de dados em que as propriedades serão armazenadas.
  1.  `properties` - Lista dos valores específicos que o modelo utilizará na resposta
      1. `name` - A chave é o nome da propriedade que o modelo utilizará na resposta formatada, por exemplo, `product`.
      1. `type` - O tipo de dados desta propriedade, por exemplo, `string`.
      1. `description` - Descrição da propriedade específica.

Existe também uma propriedade opcional `required` - propriedade obrigatória para concluir a chamada de função.

### Passo 3 - fazer a chamada de função

Depois de definir uma função, temos de a incluir na chamada à Responses API. Fazemo-lo adicionando `tools` ao pedido. Neste caso, `tools=functions`.

Também é possível definir `tool_choice` como `auto`. Isto significa que deixaremos o LLM decidir que função deve ser chamada com base na mensagem do utilizador, em vez de o decidirmos nós.

Segue-se um exemplo de código em que chamamos `client.responses.create`. Repare que definimos `tools=functions` e `tool_choice="auto"` dando assim ao LLM a possibilidade de escolher quando chamar as funções que lhe disponibilizamos:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

A resposta recebida inclui agora um elemento `function_call` em `response.output` com o seguinte aspeto:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Aqui podemos ver que a função `search_courses` foi chamada e com que argumentos, conforme indicado na propriedade `arguments` da resposta JSON.

O LLM conseguiu encontrar os dados que correspondiam aos argumentos da função ao extraí-los do valor fornecido ao `input` parâmetro na chamada à Responses API. Segue-se um lembrete do valor `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Como pode ver, `student`, `Azure` e `beginner` foram extraídos de `messages` e definidos como entrada para a função. Utilizar funções desta forma é uma ótima maneira de extrair informações de um prompt, bem como de fornecer estrutura ao LLM e disponibilizar funcionalidades reutilizáveis.

Em seguida, temos de ver como podemos utilizar isto na nossa aplicação.

## Integrar chamadas de funções numa aplicação

Depois de testarmos a resposta formatada do LLM, podemos agora integrá-la numa aplicação.

### Gerir o fluxo

Para integrar isto na nossa aplicação, vamos seguir estes passos:

1. Primeiro, vamos fazer a chamada aos serviços OpenAI e extrair os elementos de chamada de função da resposta `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Agora vamos definir a função que chamará a API do Microsoft Learn para obter uma lista de cursos:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Repare que agora criamos uma função Python real que corresponde aos nomes das funções introduzidos na variável `functions` . Também estamos a fazer chamadas reais a uma API externa para obter os dados de que precisamos. Neste caso, utilizamos a API do Microsoft Learn para pesquisar módulos de formação.

Certo, criámos as variáveis `functions` e uma função Python correspondente. Como informamos o LLM de que deve associar estas duas coisas, para que a nossa função Python seja chamada?

1. Para saber se precisamos de chamar uma função Python, temos de analisar a resposta do LLM e verificar se contém um elemento `function_call` e chamar a função indicada. Veja abaixo como pode fazer a verificação mencionada:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Estas três linhas extraem o nome da função e os argumentos e fazem a chamada:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Abaixo encontra o resultado da execução do nosso código:

   **Resultado**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Agora vamos enviar a mensagem atualizada, `messages` ao LLM, para recebermos uma resposta em linguagem natural em vez de uma resposta formatada como JSON da API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Resultado**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Tarefa

Para continuares a aprender sobre chamadas de funções no Azure OpenAI, podes criar:

- Mais parâmetros da função que possam ajudar os formandos a encontrar mais cursos.
- Outra chamada de função que recolha mais informações do formando, como a sua língua materna
- Tratamento de erros quando a chamada de função e/ou a chamada à API não devolvem cursos adequados

Sugestão: segue a [documentação de referência da API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) para veres como e onde estes dados estão disponíveis.

## Muito bem! Continua a jornada

Depois de concluíres esta lição, espreita a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuares a aprofundar os teus conhecimentos sobre IA generativa!

Avança para a Lição 12, onde veremos como [conceber a UX para aplicações de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->