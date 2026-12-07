# Integração com a chamada de funções

[![Integração com a chamada de funções](../../../translated_images/pt-PT/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Até agora, aprendeu bastante nas lições anteriores. No entanto, podemos melhorar ainda mais. Algumas das questões que podemos abordar são como obter um formato de resposta mais consistente, para facilitar o trabalho posterior com a resposta. Além disso, talvez queiramos adicionar dados de outras fontes para enriquecer ainda mais a nossa aplicação.

Este capítulo pretende abordar os problemas mencionados acima.

## Introdução

Esta lição irá abordar:

- Explicar o que é a chamada de funções e os respetivos casos de utilização.
- Criar uma chamada de função com o Azure OpenAI.
- Como integrar uma chamada de função numa aplicação.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Explicar a finalidade da utilização da chamada de funções.
- Configurar a chamada de funções com o serviço Azure OpenAI.
- Conceber chamadas de função eficazes para o caso de utilização da sua aplicação.

## Cenário: melhorar o nosso chatbot com funções

Nesta lição, queremos criar uma funcionalidade para a nossa startup de educação que permita aos utilizadores encontrar cursos técnicos através de um chatbot. Iremos recomendar cursos adequados ao seu nível de competências, função atual e tecnologia de interesse.

Para concluir este cenário, iremos utilizar uma combinação de:

- `Azure OpenAI` para criar uma experiência de chat para o utilizador.
- `Microsoft Learn Catalog API` para ajudar os utilizadores a encontrar cursos com base no pedido do utilizador.
- `Function Calling` para receber a consulta do utilizador e enviá-la para uma função que fará o pedido à API.

Para começar, vamos analisar por que razão gostaríamos de utilizar a chamada de funções:

## Porquê utilizar a chamada de funções

Antes da chamada de funções, as respostas de um LLM não eram estruturadas nem consistentes. Os programadores tinham de escrever código de validação complexo para garantir que conseguiam lidar com cada variação de uma resposta. Os utilizadores não podiam obter respostas a perguntas como «Qual é a meteorologia atual em Estocolmo?». Isto acontece porque os modelos estavam limitados ao período em que os dados utilizados no respetivo treino foram recolhidos.

A chamada de funções é uma funcionalidade do serviço Azure OpenAI que permite ultrapassar as seguintes limitações:

- **Formato de resposta consistente**. Se conseguirmos controlar melhor o formato da resposta, poderemos integrá-la mais facilmente noutros sistemas.
- **Dados externos**. Possibilidade de utilizar dados de outras fontes da aplicação num contexto de chat.

## Ilustrar o problema através de um cenário

> Recomendamos que utilize o [bloco de notas incluído](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) se quiser executar o cenário abaixo. Também pode simplesmente acompanhar a explicação, pois vamos ilustrar um problema que as funções podem ajudar a resolver.

Vamos analisar o exemplo que ilustra o problema do formato da resposta:

Digamos que queremos criar uma base de dados com informações sobre estudantes, para lhes podermos sugerir o curso adequado. Abaixo temos duas descrições de estudantes com dados muito semelhantes.

1. Criar uma ligação ao nosso recurso Azure OpenAI:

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

   Abaixo encontra algum código Python para configurar a nossa ligação ao Azure OpenAI. Como utilizamos o ponto final v1, só precisamos de definir `api_key` e `base_url` (não é necessário `api_version`).

1. Criar duas descrições de estudantes utilizando as variáveis `student_1_description` e `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Queremos enviar as descrições dos estudantes acima para um LLM, para analisar os dados. Estes dados poderão ser utilizados mais tarde na nossa aplicação e enviados para uma API ou armazenados numa base de dados.

1. Vamos criar dois pedidos idênticos, nos quais damos instruções ao LLM sobre as informações que nos interessam:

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

   Os pedidos acima dão instruções ao LLM para extrair informações e devolver a resposta em formato JSON.

1. Depois de configurarmos os pedidos e a ligação ao Azure OpenAI, iremos agora enviá-los ao LLM utilizando `client.responses.create`. Armazenamos o pedido na variável `input` e atribuímos-lhe a função `user`. Isto serve para imitar uma mensagem escrita por um utilizador num chatbot.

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

Agora podemos enviar ambos os pedidos ao LLM e examinar a resposta recebida, procurando-a desta forma: `openai_response1.output_text`.

1. Por fim, podemos converter a resposta para o formato JSON chamando `json.loads`:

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

   Apesar de os pedidos serem iguais e as descrições serem semelhantes, vemos que os valores da propriedade `Grades` têm formatos diferentes. Por vezes, podemos obter, por exemplo, o formato `3.7` ou `3.7 GPA`.

   Isto acontece porque o LLM recebe dados não estruturados sob a forma do pedido escrito e também devolve dados não estruturados. Precisamos de um formato estruturado para sabermos o que esperar ao armazenar ou utilizar estes dados.

Então, como resolvemos o problema da formatação? Com a chamada de funções, podemos garantir que recebemos dados estruturados. Ao utilizar a chamada de funções, o LLM não chama nem executa realmente quaisquer funções. Em vez disso, criamos uma estrutura que o LLM deve seguir nas respetivas respostas. Utilizamos depois essas respostas estruturadas para saber que função executar nas nossas aplicações.

![fluxo de funções](../../../translated_images/pt-PT/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Podemos então pegar no que é devolvido pela função e enviar essa informação de volta ao LLM. O LLM responderá depois em linguagem natural à consulta do utilizador.

## Casos de utilização da chamada de funções

Existem muitos casos de utilização diferentes em que as chamadas de função podem melhorar a sua aplicação, como:

- **Chamar ferramentas externas**. Os chatbots são excelentes a responder às perguntas dos utilizadores. Com a chamada de funções, os chatbots podem utilizar as mensagens dos utilizadores para concluir determinadas tarefas. Por exemplo, um estudante pode pedir ao chatbot: «Envia um e-mail ao meu professor a dizer que preciso de mais ajuda com esta matéria». Isto pode gerar uma chamada de função para `send_email(to: string, body: string)`

- **Criar consultas a APIs ou bases de dados**. Os utilizadores podem encontrar informações utilizando linguagem natural, que é convertida numa consulta formatada ou num pedido à API. Um exemplo seria um professor que pergunta «Quais foram os estudantes que concluíram a última tarefa?», o que poderia chamar uma função denominada `get_completed(student_name: string, assignment: int, current_status: string)`

- **Criar dados estruturados**. Os utilizadores podem utilizar o LLM para extrair informações importantes de um bloco de texto ou de um ficheiro CSV. Por exemplo, um estudante pode transformar um artigo da Wikipédia sobre acordos de paz em cartões de estudo com IA. Isto pode ser feito através de uma função denominada `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Criar a sua primeira chamada de função

O processo de criação de uma chamada de função inclui 3 passos principais:

1. **Chamar** a API Responses com uma lista das suas funções (ferramentas) e uma mensagem do utilizador.
2. **Ler** a resposta do modelo para executar uma ação, ou seja, executar uma função ou fazer uma chamada à API.
3. **Fazer** outra chamada à API Responses com a resposta da sua função, para utilizar essas informações na criação de uma resposta ao utilizador.

![Fluxo do LLM](../../../translated_images/pt-PT/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Passo 1 - criar mensagens

O primeiro passo é criar uma mensagem do utilizador. Pode atribuir-lhe um valor dinamicamente, utilizando o valor de uma entrada de texto, ou pode atribuir-lhe um valor aqui. Se for a primeira vez que trabalha com a API Responses, temos de definir `role` e `content` da mensagem.

`role` pode ser `system` (para criar regras), `assistant` (o modelo) ou `user` (o utilizador final). Para a chamada de funções, vamos atribuir-lhe `user` e uma pergunta de exemplo.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

A atribuição de funções diferentes deixa claro para o LLM se é o sistema ou o utilizador a dizer algo, o que ajuda a construir um histórico de conversação que o LLM pode utilizar como base.

### Passo 2 - criar funções

Em seguida, iremos definir uma função e os respetivos parâmetros. Vamos utilizar apenas uma função, denominada `search_courses`, mas pode criar várias funções.

> **Importante** : As funções são incluídas na mensagem do sistema enviada ao LLM e contam para o número de tokens disponíveis.

Abaixo, criamos as funções como uma matriz de elementos. Cada elemento é uma ferramenta no formato simples da API Responses, com as propriedades `type`, `name`, `description` e `parameters`:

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

Vamos descrever cada instância de função com mais detalhe:

- `name` - O nome da função que queremos chamar.
- `description` - A descrição do funcionamento da função. É importante ser específico e claro.
- `parameters` - Uma lista dos valores e formatos que pretende que o modelo produza na resposta. A matriz de parâmetros é composta por elementos com as seguintes propriedades:
  1.  `type` - O tipo de dados em que serão armazenados os valores das propriedades.
  1.  `properties` - A lista dos valores específicos que o modelo irá utilizar na resposta.
      1. `name` - A chave é o nome da propriedade que o modelo irá utilizar na resposta formatada, por exemplo, `product`.
      1. `type` - O tipo de dados desta propriedade, por exemplo, `string`.
      1. `description` - Descrição da propriedade específica.

Existe também uma propriedade opcional `required` - propriedade obrigatória para concluir a chamada de função.

### Passo 3 - fazer a chamada de função

Depois de definir uma função, temos de a incluir na chamada à API Responses. Fazemo-lo adicionando `tools` ao pedido. Neste caso, `tools=functions`.

Também é possível definir `tool_choice` como `auto`. Isto significa que deixaremos o LLM decidir que função deve ser chamada com base na mensagem do utilizador, em vez de a escolhermos nós.

Segue-se algum código que chama `client.responses.create`. Repare que definimos `tools=functions` e `tool_choice="auto"`, dando assim ao LLM a possibilidade de escolher quando chamar as funções que lhe fornecemos:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

A resposta recebida inclui agora um elemento `function_call` em `response.output`, que se apresenta da seguinte forma:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Aqui podemos ver que a função `search_courses` foi chamada e com que argumentos, indicados na propriedade `arguments` da resposta JSON.

O LLM conseguiu encontrar os dados adequados aos argumentos da função, extraindo-os do valor fornecido ao parâmetro `input` na chamada à API Responses. Abaixo, recordamos o valor de `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Como pode ver, `student`, `Azure` e `beginner` foram extraídos de `messages` e definidos como entrada da função. Utilizar funções desta forma é uma excelente maneira de extrair informações de um pedido, bem como de fornecer estrutura ao LLM e disponibilizar funcionalidades reutilizáveis.

Em seguida, temos de ver como podemos utilizar isto na nossa aplicação.

## Integrar chamadas de função numa aplicação

Depois de testarmos a resposta formatada do LLM, podemos integrá-la numa aplicação.

### Gerir o fluxo

Para integrar isto na nossa aplicação, vamos seguir estes passos:

1. Primeiro, vamos fazer a chamada aos serviços OpenAI e extrair da resposta os elementos de chamada de função `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Agora, vamos definir a função que chamará a API Microsoft Learn para obter uma lista de cursos:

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

   Repare que agora criamos uma função Python efetiva que corresponde aos nomes de funções introduzidos na variável `functions`. Também estamos a fazer chamadas reais a uma API externa para obter os dados de que precisamos. Neste caso, utilizamos a API Microsoft Learn para pesquisar módulos de formação.

Muito bem, criámos variáveis `functions` e uma função Python correspondente. Como dizemos ao LLM como associar estas duas coisas para que a nossa função Python seja chamada?

1. Para saber se precisamos de chamar uma função Python, temos de analisar a resposta do LLM, verificar se inclui um elemento `function_call` e chamar a função indicada. Veja abaixo como fazer essa verificação:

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

   Estas três linhas garantem que extraímos o nome da função e os argumentos e fazemos a chamada:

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

1. Agora enviaremos a mensagem atualizada, `messages`, ao LLM para receber uma resposta em linguagem natural em vez de uma resposta formatada em JSON da API.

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

Para continuar a aprender sobre a chamada de funções do Azure OpenAI, pode criar:

- Mais parâmetros para a função que possam ajudar os alunos a encontrar mais cursos.
- Criar outra chamada de função que recolha mais informações do aluno, como a sua língua materna
- Criar tratamento de erros para quando a chamada de função e/ou a chamada à API não devolver cursos adequados

Sugestão: consulte a página da [documentação de referência da API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) para ver como e onde estes dados estão disponíveis.

## Excelente trabalho! Continue a jornada

Depois de concluir esta lição, consulte a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprofundar os seus conhecimentos sobre IA generativa!

Aceda à Lição 12, onde veremos como [conceber a experiência do utilizador para aplicações de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->