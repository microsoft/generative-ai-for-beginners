# Criar aplicações de geração de texto

[![Criar aplicações de geração de texto](../../../translated_images/pt-PT/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Clique na imagem acima para ver o vídeo desta lição)_

Ao longo deste currículo, já viu que existem conceitos fundamentais, como os prompts, e até uma disciplina completa chamada «engenharia de prompts». Muitas ferramentas com as quais pode interagir, como o ChatGPT, o Office 365, o Microsoft Power Platform e outras, permitem-lhe usar prompts para realizar tarefas.

Para adicionar uma experiência deste tipo a uma aplicação, precisa de compreender conceitos como prompts e conclusões, e de escolher uma biblioteca com que trabalhar. É exatamente isso que vai aprender neste capítulo.

## Introdução

Neste capítulo, vai:

- Aprender sobre a biblioteca openai e os seus conceitos fundamentais.
- Criar uma aplicação de geração de texto com openai.
- Compreender como usar conceitos como prompt, temperatura e tokens para criar uma aplicação de geração de texto.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Explicar o que é uma aplicação de geração de texto.
- Criar uma aplicação de geração de texto com openai.
- Configurar a aplicação para usar mais ou menos tokens e também alterar a temperatura, de modo a obter resultados variados.

## O que é uma aplicação de geração de texto?

Normalmente, ao criar uma aplicação, esta tem algum tipo de interface, como a seguinte:

- Baseadas em comandos. As aplicações de consola são aplicações típicas em que escreve um comando e este executa uma tarefa. Por exemplo, `git` é uma aplicação baseada em comandos.
- Interface de utilizador (IU). Algumas aplicações têm interfaces gráficas de utilizador (IGU) em que clica em botões, introduz texto, seleciona opções e muito mais.

### As aplicações de consola e com interface de utilizador são limitadas

Compare com uma aplicação baseada em comandos, na qual escreve um comando:

- **É limitada**. Não pode escrever qualquer comando, apenas os que a aplicação suporta.
- **Específicas de um idioma**. Algumas aplicações suportam vários idiomas, mas, por predefinição, são criadas para um idioma específico, mesmo que seja possível adicionar suporte para outros idiomas.

### Vantagens das aplicações de geração de texto

Então, em que difere uma aplicação de geração de texto?

Numa aplicação de geração de texto, tem mais flexibilidade e não está limitado a um conjunto de comandos ou a um idioma de entrada específico. Em vez disso, pode usar linguagem natural para interagir com a aplicação. Outra vantagem é que já está a interagir com uma fonte de dados treinada com um vasto conjunto de informações, enquanto uma aplicação tradicional pode estar limitada ao conteúdo de uma base de dados.

### O que posso criar com uma aplicação de geração de texto?

Há muitas coisas que pode criar. Por exemplo:

- **Um chatbot**. Um chatbot que responda a perguntas sobre temas como a sua empresa e os respetivos produtos pode ser uma boa opção.
- **Assistente**. Os LLM são ótimos para tarefas como resumir texto, obter informações a partir de texto, produzir textos como currículos e muito mais.
- **Assistente de código**. Consoante o modelo de linguagem que usar, pode criar um assistente de código que o ajude a escrever código. Por exemplo, pode usar um produto como o GitHub Copilot, bem como o ChatGPT, para o ajudar a escrever código.

## Como posso começar?

Bem, precisa de encontrar uma forma de integrar um LLM, o que normalmente implica uma das seguintes duas abordagens:

- Usar uma API. Neste caso, cria pedidos Web com o seu prompt e recebe o texto gerado.
- Usar uma biblioteca. As bibliotecas encapsulam as chamadas à API e tornam-nas mais fáceis de usar.

Para o Microsoft Foundry, siga as instruções de [configuração do fornecedor e do ciclo de vida](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
antes de implementar. O [exemplo autónomo de receita em Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
suporta uma chave de recurso permitida ou a [autenticação sem chave do Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Esta opção de autenticação aplica-se apenas a este script; os blocos de notas e os
exemplos de TypeScript mantêm a configuração documentada baseada em chaves.

## Bibliotecas/SDKs

Existem algumas bibliotecas conhecidas para trabalhar com LLM, como:

- **openai**, esta biblioteca facilita a ligação ao seu modelo e o envio de prompts.

Também existem bibliotecas que funcionam num nível mais elevado, como:

- **Langchain**. O Langchain é conhecido e suporta Python.
- **Semantic Kernel**. O Semantic Kernel é uma biblioteca da Microsoft que suporta as linguagens C#, Python e Java.

## Primeira aplicação com openai

Vamos ver como podemos criar a nossa primeira aplicação, de que bibliotecas precisamos, o que é necessário e assim por diante.

### Instalar openai

Existem muitas bibliotecas para interagir com o OpenAI ou o Azure OpenAI. Também é possível usar várias linguagens de programação, como C#, Python, JavaScript, Java e outras. Optámos por usar a `openai` biblioteca de Python, por isso vamos usar `pip` para a instalar.

```bash
pip install openai
```

### Criar um recurso

Tem de seguir os passos seguintes:

- Criar uma conta no Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obter acesso ao Azure OpenAI. Aceda a [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) e peça acesso.

  > [!NOTE]
  > À data da redação, é necessário pedir acesso ao Azure OpenAI.

- Instalar Python <https://www.python.org/>
- Ter criado um recurso do Azure OpenAI Service. Consulte este guia para saber como [criar um recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Localizar a chave da API e o ponto final

Nesta fase, tem de indicar à sua `openai` biblioteca que chave da API deve usar. Para encontrar a chave da API, aceda à secção «Keys and Endpoint» do recurso do Azure OpenAI e copie o valor «Key 1».

![Painel do recurso Keys and Endpoint no portal do Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Agora que copiou estas informações, vamos indicar às bibliotecas que as usem.

> [!NOTE]
> Convém manter a chave da API separada do código. Pode fazê-lo recorrendo a variáveis de ambiente.
>
> - Defina a variável de ambiente `OPENAI_API_KEY` com o valor da sua chave da API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurar o Azure

Se estiver a usar o Azure OpenAI (agora parte do Microsoft Foundry), veja como configurar. Usamos o `OpenAI` cliente padrão apontado para o ponto final do Azure OpenAI `/openai/v1/` , que funciona com a API Responses e não precisa de `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Acima, estamos a definir o seguinte:

- `api_key`, esta é a sua chave da API, disponível no portal do Azure ou no portal do Microsoft Foundry.
- `base_url`, este é o ponto final do seu recurso do Foundry, com `/openai/v1/` acrescentado. O ponto final estável v1 funciona com o OpenAI e o Azure OpenAI sem necessidade de `api_version` gestão.

> [!NOTE] > `os.environ` lê variáveis de ambiente. Pode usá-lo para ler variáveis de ambiente, como `AZURE_OPENAI_API_KEY` e `AZURE_OPENAI_ENDPOINT`. Defina estas variáveis de ambiente no terminal ou através de uma biblioteca como `dotenv`.

## Gerar texto

Para gerar texto, use a API Responses através do método `responses.create` . Eis um exemplo:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

No código acima, criamos uma resposta e indicamos o modelo que queremos usar e o prompt. Em seguida, imprimimos o texto gerado através de `response.output_text`.

### Conversas com vários turnos

A API Responses é adequada tanto para a geração de texto num único turno como para chatbots com vários turnos — basta fornecer uma lista de mensagens em `input` para construir uma conversa:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Falaremos mais sobre esta funcionalidade num próximo capítulo.

## Exercício — a sua primeira aplicação de geração de texto

Agora que aprendemos a configurar e preparar o openai, está na altura de criar a sua primeira aplicação de geração de texto. Para criar a aplicação, siga estes passos:

1. Crie um ambiente virtual e instale openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Se estiver a usar Windows, escreva `venv\Scripts\activate` em vez de `source venv/bin/activate`.

   > [!NOTE]
   > Localize a chave do Azure OpenAI acedendo a [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) e procure `Open AI` e selecione `Open AI resource` e, em seguida, selecione `Keys and Endpoint` e copie o valor `Key 1` .

1. Crie um ficheiro _app.py_ e adicione-lhe o seguinte código:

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
   > Se estiver a usar o OpenAI normal (e não o Azure), use `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (sem `base_url`) e indique um nome de modelo, como `gpt-6-luna` em vez de um nome de implementação. Consulte a [análise do ciclo de vida específica do fornecedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); o Azure e o OpenAI direto têm calendários diferentes.

   Deverá ver um resultado semelhante ao seguinte:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Diferentes tipos de prompts para diferentes finalidades

Agora já viu como gerar texto usando um prompt. Até tem um programa a funcionar que pode modificar e alterar para gerar diferentes tipos de texto.

Os prompts podem ser usados para todo o tipo de tarefas. Por exemplo:

- **Gerar um tipo de texto**. Por exemplo, pode gerar um poema, perguntas para um questionário, etc.
- **Procurar informações**. Pode usar prompts para procurar informações, como no exemplo seguinte: «O que significa CORS no desenvolvimento Web?»
- **Gerar código**. Pode usar prompts para gerar código, por exemplo, para desenvolver uma expressão regular que valide endereços de e-mail ou até para gerar um programa completo, como uma aplicação Web.

## Um caso de utilização mais prático: um gerador de receitas

Imagine que tem ingredientes em casa e quer cozinhar alguma coisa. Para isso, precisa de uma receita. Pode procurar receitas num motor de pesquisa ou usar um LLM para o fazer.

Poderia escrever um prompt como este:

> «Mostra-me 5 receitas de pratos com os seguintes ingredientes: frango, batatas e cenouras. Indica todos os ingredientes usados em cada receita»

Com base no prompt acima, poderá obter uma resposta semelhante à seguinte:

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

Este resultado é ótimo, já sei o que cozinhar. Nesta fase, algumas melhorias úteis poderiam ser:

- Excluir os ingredientes de que não gosto ou a que sou alérgico.
- Criar uma lista de compras, caso não tenha todos os ingredientes em casa.

Para os casos acima, vamos adicionar mais um prompt:

> «Remove as receitas com alho, pois sou alérgico, e substitui-o por outra coisa. Além disso, cria uma lista de compras para as receitas, tendo em conta que já tenho frango, batatas e cenouras em casa.»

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

Aí estão as suas cinco receitas, sem alho, e também tem uma lista de compras que tem em conta o que já tem em casa.

## Exercício — criar um gerador de receitas

Agora que explorámos um cenário, vamos escrever código que corresponda ao cenário demonstrado. Para isso, siga estes passos:

1. Use o ficheiro _app.py_ existente como ponto de partida
1. Localize a variável `prompt` e altere o respetivo código da seguinte forma:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Se executar o código agora, deverá ver um resultado semelhante ao seguinte:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > NOTA: o seu LLM não é determinístico, por isso poderá obter resultados diferentes de cada vez que executar o programa.

   Ótimo, vamos ver como podemos melhorar as coisas. Para isso, queremos garantir que o código é flexível, para que os ingredientes e o número de receitas possam ser ajustados e alterados.

1. Vamos alterar o código da seguinte forma:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Uma execução de teste do código poderá ter este aspeto:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Melhorar adicionando um filtro e uma lista de compras

Já temos uma aplicação funcional capaz de criar receitas e flexível, uma vez que depende de dados fornecidos pelo utilizador, tanto quanto ao número de receitas como aos ingredientes usados.

Para a melhorar ainda mais, queremos adicionar o seguinte:

- **Excluir ingredientes**. Queremos poder excluir os ingredientes de que não gostamos ou a que somos alérgicos. Para fazer esta alteração, podemos editar o prompt existente e adicionar-lhe uma condição de filtro no final, como esta:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Acima, adicionamos `{filter}` ao final do prompt e também recolhemos o valor do filtro junto do utilizador.

  Um exemplo de entrada ao executar o programa poderá ser o seguinte:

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

  Como pode ver, todas as receitas com leite foram excluídas. No entanto, se for intolerante à lactose, poderá querer excluir também as receitas com queijo, pelo que é necessário ser explícito.

- **Criar uma lista de compras**. Queremos criar uma lista de compras, tendo em conta o que já temos em casa.

  Para esta funcionalidade, poderíamos tentar resolver tudo num único prompt ou dividi-la em dois prompts. Vamos experimentar a segunda abordagem. Sugerimos adicionar um prompt, mas, para que funcione, temos de adicionar o resultado do primeiro prompt como contexto ao segundo.

  Localize no código a parte que apresenta o resultado do primeiro prompt e adicione o seguinte código abaixo:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Tenha em atenção o seguinte:

  1. Estamos a construir um novo prompt, acrescentando o resultado do primeiro prompt ao novo prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Criamos um novo pedido, mas também temos em conta o número de tokens que pedimos no primeiro prompt, por isso, desta vez, indicamos que `max_output_tokens` é 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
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

## Melhore a sua configuração

Até agora, temos código que funciona, mas há alguns ajustes que devemos fazer para melhorar ainda mais as coisas. Algumas coisas que devemos fazer são:

- **Separar os segredos do código**, como a chave da API. Os segredos não devem fazer parte do código e devem ser guardados num local seguro. Para separar os segredos do código, podemos usar variáveis de ambiente e bibliotecas como `python-dotenv` para os carregar a partir de um ficheiro. Eis como isso ficaria no código:

  1. Crie um ficheiro `.env` com o seguinte conteúdo:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Nota: para o Azure OpenAI no Microsoft Foundry, tem de definir as seguintes variáveis de ambiente:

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

- **Uma nota sobre o comprimento dos tokens**. Devemos ter em conta quantos tokens precisamos para gerar o texto que queremos. Os tokens custam dinheiro, por isso, sempre que possível, devemos tentar ser económicos com o número de tokens que usamos. Por exemplo, será que podemos formular o prompt de modo a usar menos tokens?

  Para alterar os tokens usados, pode utilizar o parâmetro `max_output_tokens` . Por exemplo, se quiser usar 100 tokens, faria o seguinte:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimentar com a temperatura**. Ainda não falámos da temperatura, mas é um fator importante para o desempenho do nosso programa. Quanto mais elevado for o valor da temperatura, mais aleatório será o resultado. Por outro lado, quanto mais baixo for o valor da temperatura, mais previsível será o resultado. Pense se quer ou não alguma variação no resultado.

  Para alterar a temperatura, pode utilizar o parâmetro `temperature` . Por exemplo, se quiser usar uma temperatura de 0,5, faria o seguinte:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Nota: quanto mais próximo de 1,0, mais variado será o resultado.

- **A amostragem depende do modelo e da configuração de raciocínio**. Estes exemplos usam `gpt-6-luna` com o raciocínio desativado. Os cadernos de temperatura e o exemplo de JavaScript usam Chat Completions, por isso definem `githubmodels-*` e `reasoning_effort="none"` em vez disso. Mantenha essa configuração ao comparar temperaturas. Os exemplos mais antigos `max_completion_tokens` não suportavam estes controlos de amostragem, e a opção Llama alojada anteriormente disponível será descontinuada antes da data-limite da nossa revisão. Para um modelo com o raciocínio ativado, use: `gpt-5-mini` Engenharia de prompts
  - **- instruções claras, exemplos e resultados estruturados** consulte a lição (04 - Engenharia de prompts [fazem o trabalho que os controlos de amostragem costumavam fazer.](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) Controlos de raciocínio
  - **- parâmetros como o esforço de raciocínio** o nível de detalhe equilibram a profundidade do raciocínio com a latência e o custo./Consulte as

  orientações sobre os parâmetros do GPT-6 [e o](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) suporte do Azure para raciocínio [antes de mudar de modelo. Um modelo capaz de raciocinar não aceita automaticamente controlos de amostragem. Um limite baixo de tokens inclui também tokens de raciocínio, pelo que estes exercícios curtos desativam o raciocínio para deixar espaço para resultados visíveis.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) Tarefa

## Para esta tarefa, pode escolher o que pretende criar.

Eis algumas sugestões:

Ajuste ainda mais a aplicação de geração de receitas. Experimente diferentes valores de temperatura e prompts para ver o que consegue criar.

- Crie um «companheiro de estudo». Esta aplicação deve ser capaz de responder a perguntas sobre um tema, por exemplo Python. Pode usar prompts como «O que é determinado tema em Python?» ou um prompt que peça para mostrar código sobre determinado tema, etc.
- Bot de História: dê vida à História, instruindo o bot a representar uma determinada figura histórica e fazendo-lhe perguntas sobre a sua vida e a sua época.
- Solução

## Companheiro de estudo

### Segue-se um prompt inicial; veja como o pode usar e adaptar ao seu gosto.

Bot de História

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Eis alguns prompts que poderia usar:

Teste de conhecimentos

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## O que faz o conceito de temperatura?

Controla o grau de aleatoriedade do resultado.

1. Controla o tamanho da resposta.
1. Controla o número de tokens usados.
1. 🚀 Desafio

## Ao trabalhar na tarefa, experimente variar a temperatura: defina-a como 0, 0,5 e 1. Lembre-se de que 0 corresponde à menor variação e 1 à maior. Que valor funciona melhor na sua aplicação?

Excelente trabalho

## Continue a aprender! Depois de concluir esta lição, consulte a nossa

coleção de aprendizagem sobre IA generativa [para continuar a aprofundar os seus conhecimentos de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Avance para a Lição 7, onde veremos como!

criar aplicações de chat [.](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->