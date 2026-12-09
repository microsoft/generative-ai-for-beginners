# Criando aplicativos de geração de texto

[![Criando aplicativos de geração de texto](../../../translated_images/pt-BR/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Clique na imagem acima para assistir ao vídeo desta aula)_

Até agora, ao longo deste currículo, você viu que existem conceitos fundamentais, como prompts, e até mesmo uma disciplina inteira chamada "engenharia de prompts". Muitas ferramentas com as quais você pode interagir, como ChatGPT, Office 365, Microsoft Power Platform e outras, permitem que você use prompts para realizar tarefas.

Para adicionar essa experiência a um aplicativo, você precisa entender conceitos como prompts e conclusões, e escolher uma biblioteca para trabalhar. É exatamente isso que você aprenderá neste capítulo.

## Introdução

Neste capítulo, você vai:

- Aprender sobre a biblioteca openai e seus conceitos fundamentais.
- Criar um aplicativo de geração de texto usando openai.
- Entender como usar conceitos como prompt, temperatura e tokens para criar um aplicativo de geração de texto.

## Objetivos de aprendizagem

Ao final desta aula, você será capaz de:

- Explicar o que é um aplicativo de geração de texto.
- Criar um aplicativo de geração de texto usando openai.
- Configurar seu aplicativo para usar mais ou menos tokens e também alterar a temperatura, para obter resultados variados.

## O que é um aplicativo de geração de texto?

Normalmente, quando você cria um aplicativo, ele tem algum tipo de interface, como as seguintes:

- Baseado em comandos. Aplicativos de console são exemplos típicos de aplicativos nos quais você digita um comando e ele executa uma tarefa. Por exemplo, `git` é um aplicativo baseado em comandos.
- Interface do usuário (UI). Alguns aplicativos têm interfaces gráficas do usuário (GUIs), nas quais você clica em botões, insere texto, seleciona opções e muito mais.

### Aplicativos de console e com interface do usuário são limitados

Compare isso a um aplicativo baseado em comandos, no qual você digita um comando:

- **É limitado**. Você não pode simplesmente digitar qualquer comando, apenas aqueles compatíveis com o aplicativo.
- **Específico para um idioma**. Alguns aplicativos são compatíveis com vários idiomas, mas, por padrão, o aplicativo é criado para um idioma específico, mesmo que seja possível adicionar suporte a outros idiomas.

### Benefícios dos aplicativos de geração de texto

Então, o que diferencia um aplicativo de geração de texto?

Em um aplicativo de geração de texto, você tem mais flexibilidade: não fica limitado a um conjunto de comandos ou a um idioma de entrada específico. Em vez disso, você pode usar linguagem natural para interagir com o aplicativo. Outro benefício é que você já está interagindo com uma fonte de dados treinada em um vasto corpus de informações, enquanto um aplicativo tradicional pode ter limitações relacionadas ao conteúdo de um banco de dados.

### O que posso criar com um aplicativo de geração de texto?

Há muitas coisas que você pode criar. Por exemplo:

- **Um chatbot**. Um chatbot que responda a perguntas sobre assuntos como sua empresa e seus produtos pode ser uma boa opção.
- **Assistente**. Os LLMs são ótimos para tarefas como resumir textos, extrair informações de textos, produzir textos como currículos e muito mais.
- **Assistente de código**. Dependendo do modelo de linguagem usado, você pode criar um assistente de código que ajuda a escrever código. Por exemplo, você pode usar um produto como GitHub Copilot, assim como o ChatGPT, para ajudar a escrever código.

## Como posso começar?

Bem, você precisa encontrar uma maneira de integrar um LLM, o que geralmente envolve as duas abordagens a seguir:

- Usar uma API. Nesse caso, você cria solicitações da Web com seu prompt e recebe o texto gerado.
- Usar uma biblioteca. As bibliotecas ajudam a encapsular as chamadas de API e facilitam o uso.

## Bibliotecas/SDKs

Há algumas bibliotecas conhecidas para trabalhar com LLMs, como:

- **openai**, esta biblioteca facilita a conexão com seu modelo e o envio de prompts.

Também existem bibliotecas que operam em um nível mais alto, como:

- **Langchain**. Langchain é conhecida e oferece suporte a Python.
- **Semantic Kernel**. Semantic Kernel é uma biblioteca da Microsoft com suporte às linguagens C#, Python e Java.

## Primeiro aplicativo usando openai

Vamos ver como criar nosso primeiro aplicativo, quais bibliotecas precisamos, quanto é necessário e assim por diante.

### Instalar openai

Há muitas bibliotecas para interagir com o OpenAI ou o Azure OpenAI. Também é possível usar várias linguagens de programação, como C#, Python, JavaScript, Java e outras. Escolhemos usar a biblioteca Python `openai`, então usaremos `pip` para instalá-la.

```bash
pip install openai
```

### Criar um recurso

Você precisa seguir estas etapas:

- Criar uma conta no Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obter acesso ao Azure OpenAI. Acesse [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) e solicite acesso.

  > [!NOTE]
  > No momento da redação deste conteúdo, é necessário solicitar acesso ao Azure OpenAI.

- Instalar Python <https://www.python.org/>
- Criar um recurso do Azure OpenAI Service. Consulte este guia para saber como [criar um recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Localizar a chave de API e o ponto de extremidade

Neste ponto, você precisa informar à biblioteca `openai` qual chave de API usar. Para encontrar sua chave de API, acesse a seção "Keys and Endpoint" do seu recurso do Azure OpenAI e copie o valor de "Key 1".

![Painel de recurso "Keys and Endpoint" no Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Agora que você copiou essas informações, vamos instruir as bibliotecas a usá-las.

> [!NOTE]
> Vale a pena manter sua chave de API separada do código. Você pode fazer isso usando variáveis de ambiente.
>
> - Defina a variável de ambiente `OPENAI_API_KEY` como sua chave de API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurar o Azure

Se estiver usando o Azure OpenAI (agora parte do Microsoft Foundry), veja como configurar. Usamos o cliente padrão `OpenAI` apontado para o ponto de extremidade `/openai/v1/` do Azure OpenAI, que funciona com a Responses API e não precisa de `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Acima, estamos definindo o seguinte:

- `api_key`, esta é sua chave de API, encontrada no Azure Portal ou no portal do Microsoft Foundry.
- `base_url`, este é o ponto de extremidade do recurso do Foundry com `/openai/v1/` acrescentado. O ponto de extremidade v1 estável funciona com OpenAI e Azure OpenAI sem gerenciamento de `api_version`.

> [!NOTE] > `os.environ` lê variáveis de ambiente. Você pode usá-lo para ler variáveis de ambiente como `AZURE_OPENAI_API_KEY` e `AZURE_OPENAI_ENDPOINT`. Defina essas variáveis de ambiente no terminal ou usando uma biblioteca como `dotenv`.

## Gerar texto

Para gerar texto, use a Responses API por meio do método `responses.create`. Veja um exemplo:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

No código acima, criamos uma resposta e informamos o modelo que queremos usar e o prompt. Em seguida, imprimimos o texto gerado por meio de `response.output_text`.

### Conversas com várias interações

A Responses API é adequada tanto para a geração de texto em uma única interação quanto para chatbots com várias interações — você fornece uma lista de mensagens em `input` para construir uma conversa:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

Saiba mais sobre essa funcionalidade em um próximo capítulo.

## Exercício - seu primeiro aplicativo de geração de texto

Agora que aprendemos a configurar e preparar o openai, é hora de criar seu primeiro aplicativo de geração de texto. Para criar seu aplicativo, siga estas etapas:

1. Crie um ambiente virtual e instale openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Se estiver usando Windows, digite `venv\Scripts\activate` em vez de `source venv/bin/activate`.

   > [!NOTE]
   > Localize sua chave do Azure OpenAI acessando [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst), pesquise `Open AI`, selecione `Open AI resource`, depois selecione `Keys and Endpoint` e copie o valor de `Key 1`.

1. Crie um arquivo _app.py_ e adicione o seguinte código:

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
   > Se estiver usando o OpenAI diretamente (não o Azure), use `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (sem `base_url`) e passe um nome de modelo como `gpt-5-mini` em vez de um nome de implantação.

   Você deverá ver um resultado como o seguinte:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Diferentes tipos de prompts para diferentes tarefas

Agora você já viu como gerar texto usando um prompt. Você também tem um programa funcionando que pode modificar e alterar para gerar diferentes tipos de texto.

Os prompts podem ser usados para todos os tipos de tarefas. Por exemplo:

- **Gerar um tipo de texto**. Por exemplo, você pode gerar um poema, perguntas para um quiz etc.
- **Buscar informações**. Você pode usar prompts para procurar informações, como no exemplo a seguir: "O que significa CORS no desenvolvimento para a Web?".
- **Gerar código**. Você pode usar prompts para gerar código, por exemplo, para desenvolver uma expressão regular que valide endereços de e-mail. Ou que tal gerar um programa inteiro, como um aplicativo Web?

## Um caso de uso mais prático: um gerador de receitas

Imagine que você tem ingredientes em casa e quer cozinhar alguma coisa. Para isso, precisa de uma receita. Uma maneira de encontrar receitas é usar um mecanismo de busca; outra é usar um LLM.

Você poderia escrever um prompt assim:

> "Mostre 5 receitas de pratos com os seguintes ingredientes: frango, batatas e cenouras. Liste todos os ingredientes usados em cada receita"

Dado o prompt acima, você pode receber uma resposta semelhante a:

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

Esse resultado é ótimo, já sei o que cozinhar. Neste ponto, algumas melhorias úteis seriam:

- Remover os ingredientes de que não gosto ou aos quais sou alérgico.
- Criar uma lista de compras, caso eu não tenha todos os ingredientes em casa.

Para os casos acima, vamos adicionar outro prompt:

> "Remova as receitas com alho, pois sou alérgico, e substitua-o por outra coisa. Além disso, crie uma lista de compras para as receitas, considerando que já tenho frango, batatas e cenouras em casa."

Agora você tem um novo resultado, a saber:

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

Essas são suas cinco receitas, sem alho mencionado, e você também tem uma lista de compras que considera o que já tem em casa.

## Exercício - criar um gerador de receitas

Agora que simulamos um cenário, vamos escrever o código correspondente. Para fazer isso, siga estas etapas:

1. Use o arquivo _app.py_ existente como ponto de partida
1. Localize a variável `prompt` e altere o código para o seguinte:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Se você executar o código agora, deverá ver um resultado semelhante a:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > OBSERVAÇÃO: seu LLM é não determinístico, então você pode obter resultados diferentes sempre que executar o programa.

   Ótimo, vamos ver como podemos melhorar. Para isso, queremos garantir que o código seja flexível, permitindo alterar e ajustar os ingredientes e o número de receitas.

1. Vamos alterar o código da seguinte maneira:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Um teste de execução do código poderia ser assim:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Aprimorar adicionando um filtro e uma lista de compras

Agora temos um aplicativo funcional capaz de produzir receitas, e ele é flexível, pois depende das entradas do usuário, tanto do número de receitas quanto dos ingredientes usados.

Para aprimorá-lo ainda mais, queremos adicionar o seguinte:

- **Filtrar ingredientes**. Queremos poder filtrar os ingredientes de que não gostamos ou aos quais somos alérgicos. Para fazer essa alteração, podemos editar nosso prompt existente e adicionar uma condição de filtro ao final, assim:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Acima, adicionamos `{filter}` ao final do prompt e também capturamos o valor do filtro fornecido pelo usuário.

  Uma entrada de exemplo ao executar o programa poderia ser assim:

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

  Como você pode ver, todas as receitas que contêm leite foram filtradas. Mas, se você tem intolerância à lactose, talvez também queira filtrar as receitas que contêm queijo, por isso é necessário ser claro.

- **Criar uma lista de compras**. Queremos criar uma lista de compras considerando o que já temos em casa.

  Para essa funcionalidade, podemos tentar resolver tudo em um único prompt ou dividi-lo em dois prompts. Vamos tentar a segunda abordagem. Aqui sugerimos adicionar outro prompt, mas, para isso funcionar, precisamos adicionar o resultado do primeiro prompt como contexto para o segundo.

  Localize a parte do código que imprime o resultado do primeiro prompt e adicione o código a seguir abaixo:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Observe o seguinte:

  1. Estamos criando um novo prompt ao adicionar o resultado do primeiro prompt ao novo prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Fazemos uma nova solicitação, considerando também o número de tokens solicitado no primeiro prompt; desta vez, definimos `max_output_tokens` como 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     Executando esse código, obtemos o seguinte resultado:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Aprimore sua configuração

O que temos até agora é um código que funciona, mas há alguns ajustes que devemos fazer para melhorar ainda mais. Algumas coisas que devemos fazer são:

- **Separar os segredos do código**, como a chave de API. Segredos não devem fazer parte do código e devem ser armazenados em um local seguro. Para separar os segredos do código, podemos usar variáveis de ambiente e bibliotecas como `python-dotenv` para carregá-las de um arquivo. Veja como isso ficaria no código:

  1. Crie um arquivo `.env` com o seguinte conteúdo:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Observação: para o Azure OpenAI no Microsoft Foundry, você precisa definir as seguintes variáveis de ambiente:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     No código, você carregaria as variáveis de ambiente assim:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Uma observação sobre o tamanho do token**. Devemos considerar quantos tokens precisamos para gerar o texto desejado. Tokens custam dinheiro, então, sempre que possível, devemos tentar ser econômicos com a quantidade de tokens que usamos. Por exemplo, podemos formular o prompt de modo a usar menos tokens?

  Para alterar os tokens usados, você pode usar o parâmetro `max_output_tokens`. Por exemplo, se quiser usar 100 tokens, faça o seguinte:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **Experimente com a temperatura**. A temperatura é algo que ainda não mencionamos, mas é um contexto importante para o desempenho do nosso programa. Quanto maior o valor da temperatura, mais aleatória será a saída. Por outro lado, quanto menor o valor da temperatura, mais previsível será a saída. Considere se você deseja ou não variação na saída.

  Para alterar a temperatura, você pode usar o parâmetro `temperature`. Por exemplo, se quiser usar uma temperatura de 0.5, faça o seguinte:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > Observação: quanto mais próximo de 1.0, mais variada será a saída.

- **Modelos de raciocínio não usam `temperature`**. Esta é uma mudança importante em 2026. Os modelos atuais, não obsoletos, no Microsoft Foundry são **modelos de raciocínio** (a família GPT-5, série o) — e **não oferecem suporte a `temperature` ou `top_p`** (nem a `max_tokens`; use `max_output_tokens`). Se você enviar `temperature` para `gpt-5-mini`, receberá um erro "parameter not supported". Portanto, para testar o exemplo de temperatura acima, direcione-o a um modelo que ainda ofereça suporte a controles de amostragem — por exemplo, um modelo **Llama** aberto, como `Llama-3.3-70B-Instruct`, do [catálogo de modelos do Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst), chamado por meio do endpoint Foundry Models / Azure AI Inference (da mesma forma que os exemplos de `githubmodels-*`). Para modelos de raciocínio como o GPT-5, você direciona a saída de outra forma:
  - **Engenharia de prompt** — instruções claras, exemplos e saída estruturada (veja a lição [04 - Engenharia de Prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) fazem o trabalho que antes era feito pelos controles de amostragem.
  - **Controles de raciocínio** — parâmetros como esforço de raciocínio/verbosidade equilibram a profundidade do raciocínio com a latência e o custo.

  Resumindo: `temperature`/`top_p` ainda são válidos em muitos modelos (Llama, Mistral, Phi e a família GPT-4.x — embora o GPT-4.x esteja sendo descontinuado), mas a tendência é usar engenharia de prompt + controles de raciocínio em modelos de raciocínio como o GPT-5.

## Tarefa

Para esta tarefa, você pode escolher o que criar.

Aqui estão algumas sugestões:

- Ajuste o aplicativo gerador de receitas para melhorá-lo ainda mais. Experimente diferentes valores de temperatura e prompts para ver o que consegue criar.
- Crie um "parceiro de estudos". Esse aplicativo deve ser capaz de responder a perguntas sobre um tópico, como Python. Você poderia usar prompts como "O que é determinado tópico em Python?" ou um prompt que peça para mostrar código sobre determinado tópico etc.
- Bot de história: dê vida à história, instruindo o bot a interpretar uma determinada figura histórica e faça perguntas sobre sua vida e época.

## Solução

### Parceiro de estudos

Abaixo está um prompt inicial; veja como você pode usá-lo e ajustá-lo de acordo com sua preferência.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot de história

Aqui estão alguns prompts que você poderia usar:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Teste de conhecimentos

O que o conceito de temperatura faz?

1. Ele controla o grau de aleatoriedade da saída.
1. Ele controla o tamanho da resposta.
1. Ele controla quantos tokens são usados.

## 🚀 Desafio

Ao trabalhar na tarefa, tente variar a temperatura: defina-a como 0, 0.5 e 1. Lembre-se de que 0 é o menor grau de variação e 1 é o maior. Qual valor funciona melhor para seu aplicativo?

## Muito bem! Continue aprendendo

Depois de concluir esta lição, confira nossa [coleção de aprendizado de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para continuar ampliando seus conhecimentos sobre IA generativa!

Vá para a Lição 7, onde veremos como [criar aplicativos de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->