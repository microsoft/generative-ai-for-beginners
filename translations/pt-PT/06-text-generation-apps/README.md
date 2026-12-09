# Criar aplicações de geração de texto

[![Criar aplicações de geração de texto](../../../translated_images/pt-PT/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Clique na imagem acima para ver o vídeo desta aula)_

Ao longo deste currículo, já viu que existem conceitos fundamentais, como os prompts, e até uma disciplina inteira chamada «engenharia de prompts». Muitas ferramentas com as quais pode interagir, como o ChatGPT, o Office 365, o Microsoft Power Platform e outras, permitem-lhe utilizar prompts para realizar tarefas.

Para adicionar uma experiência deste tipo a uma aplicação, precisa de compreender conceitos como prompts e conclusões, e de escolher uma biblioteca com que trabalhar. É exatamente isso que vai aprender neste capítulo.

## Introdução

Neste capítulo, irá:

- Aprender sobre a biblioteca openai e os seus conceitos fundamentais.
- Criar uma aplicação de geração de texto utilizando openai.
- Compreender como utilizar conceitos como prompt, temperatura e tokens para criar uma aplicação de geração de texto.

## Objetivos de aprendizagem

No final desta aula, será capaz de:

- Explicar o que é uma aplicação de geração de texto.
- Criar uma aplicação de geração de texto utilizando openai.
- Configurar a aplicação para utilizar mais ou menos tokens e também alterar a temperatura, para obter resultados variados.

## O que é uma aplicação de geração de texto?

Normalmente, quando cria uma aplicação, esta tem algum tipo de interface, como as seguintes:

- Baseada em comandos. As aplicações de consola são aplicações típicas nas quais escreve um comando e este executa uma tarefa. Por exemplo, `git` é uma aplicação baseada em comandos.
- Interface de utilizador (UI). Algumas aplicações têm interfaces gráficas de utilizador (GUIs), nas quais clica em botões, introduz texto, seleciona opções e muito mais.

### As aplicações de consola e de UI são limitadas

Compare com uma aplicação baseada em comandos, na qual escreve um comando:

- **É limitada**. Não pode escrever qualquer comando, apenas os que a aplicação suporta.
- **Específica de um idioma**. Algumas aplicações suportam vários idiomas, mas, por predefinição, a aplicação é criada para um idioma específico, mesmo que possa adicionar suporte para outros idiomas.

### Vantagens das aplicações de geração de texto

Então, em que difere uma aplicação de geração de texto?

Numa aplicação de geração de texto, tem mais flexibilidade: não está limitado a um conjunto de comandos ou a um idioma de entrada específico. Em vez disso, pode utilizar linguagem natural para interagir com a aplicação. Outra vantagem é que já está a interagir com uma fonte de dados treinada com um vasto conjunto de informações, ao passo que uma aplicação tradicional pode estar limitada ao que existe numa base de dados.

### O que posso criar com uma aplicação de geração de texto?

Há muitas coisas que pode criar. Por exemplo:

- **Um chatbot**. Um chatbot que responda a perguntas sobre temas como a sua empresa e os respetivos produtos pode ser uma boa opção.
- **Assistente**. Os LLM são excelentes em tarefas como resumir texto, obter informações a partir de texto, produzir textos como currículos e muito mais.
- **Assistente de programação**. Consoante o modelo de linguagem que utilizar, pode criar um assistente de programação que o ajude a escrever código. Por exemplo, pode utilizar um produto como o GitHub Copilot, bem como o ChatGPT, para o ajudar a escrever código.

## Como posso começar?

Bem, precisa de encontrar uma forma de integrar um LLM, o que normalmente implica as duas abordagens seguintes:

- Utilizar uma API. Neste caso, cria pedidos Web com o seu prompt e recebe o texto gerado.
- Utilizar uma biblioteca. As bibliotecas ajudam a encapsular as chamadas à API e facilitam a sua utilização.

## Bibliotecas/SDKs

Existem algumas bibliotecas conhecidas para trabalhar com LLM, como:

- **openai**: esta biblioteca facilita a ligação ao seu modelo e o envio de prompts.

Também existem bibliotecas que operam a um nível superior, como:

- **Langchain**. Langchain é bem conhecida e suporta Python.
- **Semantic Kernel**. Semantic Kernel é uma biblioteca da Microsoft que suporta as linguagens C#, Python e Java.

## Primeira aplicação com openai

Vamos ver como podemos criar a nossa primeira aplicação, de que bibliotecas precisamos, o que é necessário e assim por diante.

### Instalar openai

Existem muitas bibliotecas para interagir com o OpenAI ou o Azure OpenAI. Também é possível utilizar várias linguagens de programação, como C#, Python, JavaScript, Java e outras. Escolhemos utilizar a biblioteca Python `openai`, por isso vamos utilizar `pip` para a instalar.

```bash
pip install openai
```

### Criar um recurso

Tem de executar os passos seguintes:

- Criar uma conta no Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obter acesso ao Azure OpenAI. Aceda a [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) e peça acesso.

  > [!NOTE]
  > No momento da redação deste texto, é necessário pedir acesso ao Azure OpenAI.

- Instalar o Python <https://www.python.org/>
- Criar um recurso do Azure OpenAI Service. Consulte este guia para saber como [criar um recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Localizar a chave da API e o ponto final

Nesta fase, tem de indicar à biblioteca `openai` que chave da API deve utilizar. Para encontrar a sua chave da API, aceda à secção «Keys and Endpoint» do seu recurso do Azure OpenAI e copie o valor de «Key 1».

![Painel do recurso Keys and Endpoint no Portal do Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Agora que copiou estas informações, vamos indicar às bibliotecas que as devem utilizar.

> [!NOTE]
> Convém separar a chave da API do código. Pode fazê-lo utilizando variáveis de ambiente.
>
> - Defina a variável de ambiente `OPENAI_API_KEY` com a sua chave da API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurar o Azure

Se estiver a utilizar o Azure OpenAI (agora parte do Microsoft Foundry), eis como configurar a configuração. Utilizamos o cliente padrão `OpenAI` apontado para o ponto final `/openai/v1/` do Azure OpenAI, que funciona com a API Responses e não precisa de `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Acima, estamos a definir o seguinte:

- `api_key`: esta é a sua chave da API, que se encontra no Portal do Azure ou no portal do Microsoft Foundry.
- `base_url`: este é o ponto final do seu recurso Foundry com `/openai/v1/` acrescentado. O ponto final v1 estável funciona com OpenAI e Azure OpenAI sem gestão de `api_version`.

> [!NOTE] > `os.environ` lê variáveis de ambiente. Pode utilizá-lo para ler variáveis de ambiente como `AZURE_OPENAI_API_KEY` e `AZURE_OPENAI_ENDPOINT`. Defina estas variáveis de ambiente no seu terminal ou utilizando uma biblioteca como `dotenv`.

## Gerar texto

Para gerar texto, utilize a API Responses através do método `responses.create`. Eis um exemplo:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

No código acima, criamos uma resposta e indicamos o modelo que queremos utilizar e o prompt. Em seguida, imprimimos o texto gerado através de `response.output_text`.

### Conversas com várias interações

A API Responses é adequada tanto para a geração de texto com uma única interação como para chatbots com várias interações: fornece uma lista de mensagens em `input` para construir uma conversa:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Verá mais sobre esta funcionalidade num próximo capítulo.

## Exercício - a sua primeira aplicação de geração de texto

Agora que aprendemos a configurar o openai, está na altura de criar a sua primeira aplicação de geração de texto. Para criar a aplicação, siga estes passos:

1. Crie um ambiente virtual e instale o openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Se estiver a utilizar o Windows, escreva `venv\Scripts\activate` em vez de `source venv/bin/activate`.

   > [!NOTE]
   > Localize a sua chave do Azure OpenAI acedendo a [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) e procurando `Open AI`; selecione `Open AI resource`, depois `Keys and Endpoint` e copie o valor `Key 1`.

1. Crie um ficheiro _app.py_ e adicione-lhe o código seguinte:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Se estiver a utilizar o OpenAI normal (não o Azure), utilize `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (sem `base_url`) e indique um nome de modelo, como `gpt-5-mini`, em vez de um nome de implementação.

   Deverá ver um resultado semelhante ao seguinte:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Diferentes tipos de prompts para diferentes tarefas

Agora já viu como gerar texto utilizando um prompt. Tem até um programa em execução que pode modificar e alterar para gerar diferentes tipos de texto.

Os prompts podem ser utilizados para todo o tipo de tarefas. Por exemplo:

- **Gerar um tipo de texto**. Por exemplo, pode gerar um poema, perguntas para um questionário, etc.
- **Consultar informações**. Pode utilizar prompts para procurar informações, como no exemplo seguinte: «O que significa CORS no desenvolvimento Web?».
- **Gerar código**. Pode utilizar prompts para gerar código, por exemplo, para desenvolver uma expressão regular que valide endereços de e-mail ou, porque não, gerar um programa inteiro, como uma aplicação Web?

## Um caso de utilização mais prático: um gerador de receitas

Imagine que tem ingredientes em casa e quer cozinhar alguma coisa. Para isso, precisa de uma receita. Uma forma de encontrar receitas é utilizar um motor de pesquisa ou recorrer a um LLM.

Poderia escrever um prompt como este:

> «Mostre-me 5 receitas de pratos com os seguintes ingredientes: frango, batatas e cenouras. Indique todos os ingredientes utilizados em cada receita.»

Dado o prompt acima, poderá obter uma resposta semelhante a:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

Este resultado é ótimo: já sei o que cozinhar. Nesta fase, algumas melhorias úteis poderiam ser:

- Excluir ingredientes de que não gosto ou aos quais sou alérgico.
- Criar uma lista de compras, caso não tenha todos os ingredientes em casa.

Para os casos acima, vamos adicionar um prompt adicional:

> «Remova as receitas com alho, pois sou alérgico, e substitua-o por outra coisa. Além disso, crie uma lista de compras para as receitas, tendo em conta que já tenho frango, batatas e cenouras em casa.»

Agora tem um novo resultado, nomeadamente:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Estas são as suas cinco receitas, sem qualquer menção ao alho, e também tem uma lista de compras que tem em conta o que já tem em casa.

## Exercício - criar um gerador de receitas

Agora que simulámos um cenário, vamos escrever código que reproduza o cenário demonstrado. Para isso, siga estes passos:

1. Utilize o ficheiro _app.py_ existente como ponto de partida
1. Localize a variável `prompt` e altere o respetivo código para o seguinte:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Se executar agora o código, deverá ver um resultado semelhante a:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTA: o seu LLM é não determinístico, por isso poderá obter resultados diferentes sempre que executar o programa.

   Ótimo, vamos ver como podemos melhorar as coisas. Para isso, queremos garantir que o código é flexível, de modo que os ingredientes e o número de receitas possam ser alterados e ajustados.

1. Vamos alterar o código da seguinte forma:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Uma execução de teste com este código poderia ser assim:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Melhorar adicionando um filtro e uma lista de compras

Temos agora uma aplicação funcional, capaz de produzir receitas e flexível, uma vez que depende das entradas do utilizador, tanto em relação ao número de receitas como aos ingredientes utilizados.

Para a melhorar ainda mais, queremos adicionar o seguinte:

- **Filtrar ingredientes**. Queremos poder excluir ingredientes de que não gostamos ou aos quais somos alérgicos. Para fazer esta alteração, podemos editar o prompt existente e adicionar-lhe uma condição de filtragem no final, da seguinte forma:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Acima, adicionamos `{filter}` ao final do prompt e também obtemos o valor do filtro do utilizador.

  Um exemplo de entrada ao executar o programa poderia ser:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Como pode ver, todas as receitas que continham leite foram excluídas. No entanto, se for intolerante à lactose, talvez também queira excluir receitas com queijo, pelo que é necessário ser claro.

- **Criar uma lista de compras**. Queremos criar uma lista de compras, tendo em conta o que já temos em casa.

  Para esta funcionalidade, poderíamos tentar resolver tudo num único prompt ou dividi-lo em dois prompts. Vamos experimentar a segunda abordagem. Aqui, sugerimos adicionar um prompt adicional, mas, para isso funcionar, temos de adicionar o resultado do primeiro prompt como contexto ao segundo.

  Localize no código a parte que apresenta o resultado do primeiro prompt e adicione o código seguinte abaixo:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Tenha em atenção o seguinte:

  1. Construímos um novo prompt adicionando o resultado do primeiro prompt ao novo prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Fazemos um novo pedido, tendo também em conta o número de tokens que pedimos no primeiro prompt, por isso, desta vez, definimos `max_output_tokens` como 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Ao experimentar este código, obtemos agora o seguinte resultado:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Melhorar a configuração

Até agora, temos código que funciona, mas há alguns ajustes que devemos fazer para melhorar ainda mais as coisas. Algumas coisas que devemos fazer são:

- **Separar os segredos do código**, como a chave da API. Os segredos não pertencem ao código e devem ser armazenados num local seguro. Para separar os segredos do código, podemos usar variáveis de ambiente e bibliotecas como `python-dotenv` para os carregar a partir de um ficheiro. Veja como ficaria no código:

  1. Crie um ficheiro `.env` com o seguinte conteúdo:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Nota: para Azure OpenAI no Microsoft Foundry, tem de definir as seguintes variáveis de ambiente:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     No código, carregaria as variáveis de ambiente da seguinte forma:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Uma palavra sobre o comprimento dos tokens**. Devemos considerar de quantos tokens precisamos para gerar o texto que queremos. Os tokens custam dinheiro, pelo que, sempre que possível, devemos tentar ser económicos com o número de tokens que usamos. Por exemplo, será que podemos formular o prompt de modo a usar menos tokens?

  Para alterar os tokens utilizados, pode usar o parâmetro `max_output_tokens`. Por exemplo, se quiser usar 100 tokens, faria o seguinte:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Experimentar com a temperatura**. Ainda não falámos da temperatura, mas é um contexto importante para o desempenho do nosso programa. Quanto maior for o valor da temperatura, mais aleatório será o resultado. Por outro lado, quanto menor for o valor da temperatura, mais previsível será o resultado. Considere se pretende ou não alguma variação no resultado.

  Para alterar a temperatura, pode usar o parâmetro `temperature`. Por exemplo, se quiser usar uma temperatura de 0.5, faria o seguinte:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Nota: quanto mais próximo de 1.0, mais variado será o resultado.

- **Os modelos de raciocínio não usam `temperature`**. Esta é uma mudança importante em 2026. Os modelos atuais, não obsoletos, no Microsoft Foundry são **modelos de raciocínio** (a família GPT-5 e a série o) — e **não suportam `temperature` nem `top_p`** (nem `max_tokens`; use `max_output_tokens`). Se enviar `temperature` para `gpt-5-mini`, receberá um erro «parâmetro não suportado». Por isso, para experimentar o exemplo de temperatura acima, use um modelo que ainda suporte controlos de amostragem — por exemplo, um modelo **Llama** aberto, como `Llama-3.3-70B-Instruct`, do [catálogo de modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), chamado através do ponto final Foundry Models / Azure AI Inference (da mesma forma que os exemplos `githubmodels-*`). Para modelos de raciocínio como o GPT-5, controla-se o resultado de outra forma:
  - **Engenharia de prompts** — instruções claras, exemplos e resultados estruturados (consulte a lição [04 - Engenharia de prompts](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) fazem o trabalho que antes era feito pelos parâmetros de amostragem.
  - **Controlos de raciocínio** — parâmetros como o esforço de raciocínio e a verbosidade equilibram a profundidade do raciocínio com a latência e o custo.

  Em suma: `temperature`/`top_p` continuam a ser válidos em muitos modelos (Llama, Mistral, Phi e a família GPT-4.x — embora o GPT-4.x esteja a ser descontinuado), mas a tendência é recorrer à engenharia de prompts e aos controlos de raciocínio em modelos de raciocínio como o GPT-5.

## Tarefa

Para esta tarefa, pode escolher o que pretende criar.

Eis algumas sugestões:

- Ajuste a aplicação geradora de receitas para a melhorar ainda mais. Experimente diferentes valores de temperatura e prompts para ver o que consegue criar.
- Crie um «companheiro de estudo». Esta aplicação deve ser capaz de responder a perguntas sobre um tema, por exemplo Python. Poderia ter prompts como «O que é determinado tema em Python?» ou um prompt que peça para mostrar código sobre determinado tema, etc.
- Bot de história: dê vida à história, instruindo o bot a representar determinada personagem histórica e fazendo-lhe perguntas sobre a sua vida e a sua época.

## Solução

### Companheiro de estudo

Segue-se um prompt inicial; veja como o pode usar e adaptar ao seu gosto.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot de história

Eis alguns prompts que poderia usar:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Verificação de conhecimentos

O que faz o conceito de temperatura?

1. Controla o grau de aleatoriedade do resultado.
1. Controla o tamanho da resposta.
1. Controla quantos tokens são usados.

## 🚀 Desafio

Ao trabalhar na tarefa, experimente variar a temperatura: defina-a como 0, 0.5 e 1. Lembre-se de que 0 corresponde à menor variação e 1 à maior. Que valor funciona melhor para a sua aplicação?

## Excelente trabalho! Continue a aprender

Depois de concluir esta lição, consulte a nossa [coleção de aprendizagem sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar a aprofundar os seus conhecimentos sobre IA generativa!

Avance para a Lição 7, onde veremos como [criar aplicações de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->