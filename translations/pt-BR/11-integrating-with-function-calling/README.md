# Integração com chamadas de função

[![Integração com chamadas de função](../../../translated_images/pt-BR/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Você já aprendeu bastante nas lições anteriores. No entanto, podemos melhorar ainda mais. Alguns pontos que podemos abordar são como obter um formato de resposta mais consistente para facilitar o trabalho com a resposta posteriormente. Além disso, talvez queiramos adicionar dados de outras fontes para enriquecer ainda mais nossa aplicação.

Este capítulo busca abordar os problemas mencionados acima.

## Introdução

Esta lição abordará:

- Explicar o que são chamadas de função e seus casos de uso.
- Criar uma chamada de função usando o Azure OpenAI.
- Como integrar uma chamada de função a uma aplicação.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Explicar o propósito do uso de chamadas de função.
- Configurar uma chamada de função usando o Azure OpenAI Service.
- Projetar chamadas de função eficazes para o caso de uso da sua aplicação.

## Cenário: aprimorando nosso chatbot com funções

Nesta lição, queremos criar um recurso para nossa startup de educação que permita aos usuários usar um chatbot para encontrar cursos técnicos. Vamos recomendar cursos adequados ao nível de habilidade, cargo atual e tecnologia de interesse de cada pessoa.

Para concluir este cenário, usaremos uma combinação de:

- `Azure OpenAI` para criar uma experiência de chat para o usuário.
- `Microsoft Learn Catalog API` para ajudar os usuários a encontrar cursos com base na solicitação do usuário.
- `Function Calling` para receber a consulta do usuário e enviá-la a uma função para fazer a solicitação à API.

Para começar, vamos analisar por que gostaríamos de usar chamadas de função:

## Por que usar chamadas de função

Antes das chamadas de função, as respostas de um LLM não tinham estrutura e eram inconsistentes. Os desenvolvedores precisavam escrever códigos complexos de validação para garantir que pudessem lidar com cada variação de uma resposta. Os usuários não conseguiam obter respostas para perguntas como "Como está o tempo em Estocolmo agora?". Isso acontece porque os modelos eram limitados ao período em que os dados foram usados no treinamento.

As chamadas de função são um recurso do Azure OpenAI Service que supera as seguintes limitações:

- **Formato de resposta consistente**. Se pudermos controlar melhor o formato da resposta, poderemos integrá-la com mais facilidade a outros sistemas posteriormente.
- **Dados externos**. Capacidade de usar dados de outras fontes de uma aplicação em um contexto de chat.

## Ilustrando o problema por meio de um cenário

> Recomendamos usar o [notebook incluído](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) se quiser executar o cenário abaixo. Você também pode apenas acompanhar a leitura enquanto tentamos ilustrar um problema que pode ser resolvido com funções.

Vamos analisar o exemplo que ilustra o problema do formato de resposta:

Digamos que queremos criar um banco de dados de informações dos estudantes para que possamos sugerir a eles o curso adequado. Abaixo, temos duas descrições de estudantes muito semelhantes em relação aos dados que contêm.

1. Crie uma conexão com nosso recurso do Azure OpenAI:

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

   Abaixo está um código Python para configurar nossa conexão com o Azure OpenAI. Como usamos o endpoint v1, só precisamos definir `api_key` e `base_url` (não é necessário `api_version`).

1. Crie duas descrições de estudantes usando as variáveis `student_1_description` e `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Queremos enviar as descrições dos estudantes acima a um LLM para analisar os dados. Esses dados poderão ser usados posteriormente em nossa aplicação e enviados a uma API ou armazenados em um banco de dados.

1. Vamos criar dois prompts idênticos nos quais instruímos o LLM sobre as informações que nos interessam:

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

   Os prompts acima instruem o LLM a extrair informações e retornar a resposta no formato JSON.

1. Depois de configurar os prompts e a conexão com o Azure OpenAI, agora enviaremos os prompts ao LLM usando `client.responses.create`. Armazenamos o prompt na variável `input` e atribuímos a função `user`. Isso simula uma mensagem escrita por um usuário em um chatbot.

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

Agora podemos enviar as duas solicitações ao LLM e examinar a resposta recebida, encontrando-a desta forma: `openai_response1.output_text`.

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

   Embora os prompts sejam iguais e as descrições sejam semelhantes, vemos que os valores da propriedade `Grades` estão formatados de maneiras diferentes, pois às vezes podemos obter formatos como `3.7` ou `3.7 GPA`, por exemplo.

   Esse resultado ocorre porque o LLM recebe dados sem estrutura na forma do prompt escrito e também retorna dados sem estrutura. Precisamos de um formato estruturado para saber o que esperar ao armazenar ou usar esses dados.

Então, como resolvemos o problema de formatação? Usando chamadas de função, podemos garantir que receberemos dados estruturados. Ao usar chamadas de função, o LLM não chama nem executa funções de fato. Em vez disso, criamos uma estrutura que o LLM deve seguir em suas respostas. Depois, usamos essas respostas estruturadas para saber qual função executar em nossas aplicações.

![fluxo da função](../../../translated_images/pt-BR/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Em seguida, podemos pegar o que foi retornado pela função e enviar isso de volta ao LLM. Então, o LLM responderá usando linguagem natural para responder à consulta do usuário.

## Casos de uso de chamadas de função

Há muitos casos de uso diferentes em que as chamadas de função podem aprimorar sua aplicação, como:

- **Chamar ferramentas externas**. Chatbots são ótimos para fornecer respostas às perguntas dos usuários. Com o uso de chamadas de função, os chatbots podem usar mensagens dos usuários para realizar determinadas tarefas. Por exemplo, um estudante pode pedir ao chatbot: "Envie um e-mail ao meu instrutor dizendo que preciso de mais ajuda com esta matéria". Isso pode fazer uma chamada de função para `send_email(to: string, body: string)`

- **Criar consultas de API ou de banco de dados**. Os usuários podem encontrar informações usando linguagem natural, que é convertida em uma consulta formatada ou solicitação de API. Um exemplo disso seria um professor que pergunta: "Quem são os estudantes que concluíram a última tarefa?", o que poderia chamar uma função chamada `get_completed(student_name: string, assignment: int, current_status: string)`

- **Criar dados estruturados**. Os usuários podem usar um bloco de texto ou CSV e utilizar o LLM para extrair informações importantes dele. Por exemplo, um estudante pode converter um artigo da Wikipédia sobre acordos de paz para criar cartões de estudo com IA. Isso pode ser feito usando uma função chamada `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Criando sua primeira chamada de função

O processo de criação de uma chamada de função inclui 3 etapas principais:

1. **Chamar** a API Responses com uma lista das suas funções (ferramentas) e uma mensagem do usuário.
2. **Ler** a resposta do modelo para executar uma ação, ou seja, executar uma função ou chamada de API.
3. **Fazer** outra chamada à API Responses com a resposta da sua função para usar essas informações e criar uma resposta para o usuário.

![Fluxo do LLM](../../../translated_images/pt-BR/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Etapa 1 - criando mensagens

A primeira etapa é criar uma mensagem do usuário. Ela pode ser atribuída dinamicamente usando o valor de uma entrada de texto, ou você pode atribuir um valor aqui. Se esta for sua primeira vez trabalhando com a API Responses, precisamos definir `role` e `content` da mensagem.

`role` pode ser `system` (criando regras), `assistant` (o modelo) ou `user` (o usuário final). Para chamadas de função, vamos atribuir `user` e uma pergunta de exemplo.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Ao atribuir funções diferentes, fica claro para o LLM se é o sistema ou o usuário que está dizendo algo, o que ajuda a criar um histórico de conversa que o LLM pode usar como base.

### Etapa 2 - criando funções

Em seguida, definiremos uma função e seus parâmetros. Usaremos apenas uma função aqui, chamada `search_courses`, mas você pode criar várias funções.

> **Importante** : As funções são incluídas na mensagem do sistema enviada ao LLM e serão contabilizadas no total de tokens disponíveis.

Abaixo, criamos as funções como uma matriz de itens. Cada item é uma ferramenta no formato simples da API Responses, com as propriedades `type`, `name`, `description` e `parameters`:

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

Vamos descrever cada instância de função com mais detalhes abaixo:

- `name` - O nome da função que queremos chamar.
- `description` - Esta é a descrição de como a função funciona. Aqui, é importante ser específico e claro.
- `parameters` - Uma lista de valores e formatos que você quer que o modelo produza em sua resposta. A matriz de parâmetros consiste em itens com as seguintes propriedades:
  1.  `type` - O tipo de dado no qual as propriedades serão armazenadas.
  1.  `properties` - Lista dos valores específicos que o modelo usará em sua resposta
      1. `name` - A chave é o nome da propriedade que o modelo usará em sua resposta formatada, por exemplo, `product`.
      1. `type` - O tipo de dado desta propriedade, por exemplo, `string`.
      1. `description` - Descrição da propriedade específica.

Há também uma propriedade opcional `required` - propriedade obrigatória para que a chamada de função seja concluída.

### Etapa 3 - Fazendo a chamada de função

Depois de definir uma função, precisamos incluí-la na chamada à API Responses. Fazemos isso adicionando `tools` à solicitação. Neste caso, `tools=functions`.

Também é possível definir `tool_choice` como `auto`. Isso significa que deixaremos o LLM decidir qual função deve ser chamada com base na mensagem do usuário, em vez de atribuí-la nós mesmos.

Abaixo está um trecho de código que chama `client.responses.create`. Observe como definimos `tools=functions` e `tool_choice="auto"`, permitindo assim que o LLM escolha quando chamar as funções que fornecemos:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

A resposta recebida agora inclui um item `function_call` em `response.output`, que se parece com isto:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Aqui podemos ver que a função `search_courses` foi chamada e com quais argumentos, listados na propriedade `arguments` da resposta JSON.

A conclusão é que o LLM conseguiu encontrar os dados que correspondiam aos argumentos da função ao extraí-los do valor fornecido ao parâmetro `input` na chamada à API Responses. Abaixo está um lembrete do valor de `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Como você pode ver, `student`, `Azure` e `beginner` foram extraídos de `messages` e definidos como entrada da função. Usar funções dessa maneira é uma ótima forma de extrair informações de um prompt, além de fornecer estrutura ao LLM e oferecer funcionalidades reutilizáveis.

Em seguida, precisamos ver como podemos usar isso em nossa aplicação.

## Integrando chamadas de função a uma aplicação

Depois de testar a resposta formatada do LLM, podemos integrá-la a uma aplicação.

### Gerenciando o fluxo

Para integrar isso à nossa aplicação, vamos seguir estas etapas:

1. Primeiro, vamos fazer a chamada aos serviços da OpenAI e extrair os itens de chamada de função da resposta `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Agora definiremos a função que chamará a API Microsoft Learn para obter uma lista de cursos:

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

   Observe como agora criamos uma função Python real que corresponde aos nomes de função apresentados na variável `functions`. Também estamos fazendo chamadas reais a uma API externa para buscar os dados de que precisamos. Neste caso, consultamos a API Microsoft Learn para pesquisar módulos de treinamento.

Certo, criamos variáveis `functions` e uma função Python correspondente. Como informamos ao LLM como associar essas duas coisas para que nossa função Python seja chamada?

1. Para saber se precisamos chamar uma função Python, devemos examinar a resposta do LLM e verificar se ela contém um item `function_call` e chamar a função indicada. Veja abaixo como fazer essa verificação:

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

   Estas três linhas garantem que extraímos o nome da função e os argumentos, e fazemos a chamada:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Abaixo está a saída da execução do nosso código:

   **Saída**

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

1. Agora enviaremos a mensagem atualizada, `messages`, ao LLM para receber uma resposta em linguagem natural em vez de uma resposta formatada como JSON de uma API.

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

   **Saída**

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

Para continuar aprendendo sobre chamadas de função do Azure OpenAI, você pode criar:

- Mais parâmetros para a função que possam ajudar os alunos a encontrar mais cursos.
- Criar outra chamada de função que obtenha mais informações do aluno, como seu idioma nativo
- Criar tratamento de erros para quando a chamada de função e/ou a chamada à API não retornar cursos adequados

Dica: consulte a página [Documentação de referência da API Learn](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) para ver como e onde esses dados estão disponíveis.

## Muito bem! Continue a jornada

Depois de concluir esta lição, confira nossa [coleção de aprendizado de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar ampliando seus conhecimentos sobre IA generativa!

Acesse a Lição 12, onde veremos como [projetar a UX para aplicativos de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->