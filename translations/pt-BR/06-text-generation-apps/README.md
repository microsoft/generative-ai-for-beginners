# Criando aplicativos de geração de texto

[![Criando aplicativos de geração de texto](../../../translated_images/pt-BR/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

Até aqui, ao longo deste currículo, você viu que existem conceitos fundamentais, como prompts, e até mesmo uma disciplina inteira chamada "engenharia de prompts". Muitas ferramentas com as quais você pode interagir, como ChatGPT, Office 365, Microsoft Power Platform e outras, permitem usar prompts para realizar tarefas.

Para adicionar uma experiência assim a um aplicativo, você precisa entender conceitos como prompts e conclusões, além de escolher uma biblioteca com a qual trabalhar. É exatamente isso que você aprenderá neste capítulo.

## Introdução

Neste capítulo, você vai:

- Aprender sobre a biblioteca openai e seus conceitos fundamentais.
- Criar um aplicativo de geração de texto usando openai.
- Entender como usar conceitos como prompt, temperatura e tokens para criar um aplicativo de geração de texto.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Explicar o que é um aplicativo de geração de texto.
- Criar um aplicativo de geração de texto usando openai.
- Configurar o aplicativo para usar mais ou menos tokens e também alterar a temperatura, para obter resultados variados.

## O que é um aplicativo de geração de texto?

Normalmente, ao criar um aplicativo, ele tem algum tipo de interface, como a seguinte:

- Baseado em comandos. Aplicativos de console são exemplos típicos de aplicativos nos quais você digita um comando e ele executa uma tarefa. Por exemplo, `git` é um aplicativo baseado em comandos.
- Interface do usuário (IU). Alguns aplicativos têm interfaces gráficas do usuário (IGUs) nas quais você clica em botões, insere texto, seleciona opções e muito mais.

### Aplicativos de console e com interface do usuário são limitados

Compare com um aplicativo baseado em comandos, no qual você digita um comando:

- **É limitado**. Você não pode simplesmente digitar qualquer comando, apenas os que o aplicativo aceita.
- **Específico de um idioma**. Alguns aplicativos aceitam vários idiomas, mas, por padrão, são criados para um idioma específico, mesmo que seja possível adicionar suporte a outros idiomas.

### Benefícios dos aplicativos de geração de texto

Então, como um aplicativo de geração de texto é diferente?

Em um aplicativo de geração de texto, você tem mais flexibilidade: não fica limitado a um conjunto de comandos ou a um idioma de entrada específico. Em vez disso, pode usar linguagem natural para interagir com o aplicativo. Outro benefício é que você já está interagindo com uma fonte de dados treinada com um vasto corpus de informações, enquanto um aplicativo tradicional pode estar limitado ao conteúdo de um banco de dados.

### O que posso criar com um aplicativo de geração de texto?

Há muitas coisas que você pode criar. Por exemplo:

- **Um chatbot**. Um chatbot que responde a perguntas sobre assuntos como sua empresa e seus produtos pode ser uma boa opção.
- **Assistente**. Os LLMs são ótimos para tarefas como resumir textos, extrair informações de textos, produzir textos como currículos e muito mais.
- **Assistente de código**. Dependendo do modelo de linguagem que você usar, você pode criar um assistente de código que ajude a escrever código. Por exemplo, você pode usar um produto como o GitHub Copilot, bem como o ChatGPT, para ajudar a escrever código.

## Como posso começar?

Bem, você precisa encontrar uma maneira de integrar um LLM, o que geralmente envolve as duas abordagens a seguir:

- Usar uma API. Nesse caso, você cria solicitações Web com seu prompt e recebe o texto gerado.
- Usar uma biblioteca. As bibliotecas encapsulam as chamadas de API e facilitam o uso.

Para o Microsoft Foundry, siga as instruções de [configuração do provedor e do ciclo de vida](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
antes de implantar. O exemplo de receita [independente em Python](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
aceita uma chave de recurso permitida ou a [autenticação sem chave do Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Essa opção de autenticação se aplica somente a este script; os notebooks e os exemplos em
TypeScript mantêm a configuração documentada baseada em chave.

## Bibliotecas/SDKs

Há algumas bibliotecas conhecidas para trabalhar com LLMs, como:

- **openai**, essa biblioteca facilita a conexão com seu modelo e o envio de prompts.

Também existem bibliotecas que operam em um nível mais alto, como:

- **Langchain**. Langchain é bastante conhecida e oferece suporte a Python.
- **Semantic Kernel**. Semantic Kernel é uma biblioteca da Microsoft que oferece suporte às linguagens C#, Python e Java.

## Primeiro aplicativo usando openai

Vamos ver como criar nosso primeiro aplicativo, quais bibliotecas precisamos, quanto é necessário e assim por diante.

### Instalar openai

Há muitas bibliotecas para interagir com o OpenAI ou o Azure OpenAI. Também é possível usar várias linguagens de programação, como C#, Python, JavaScript, Java e outras. Escolhemos usar a biblioteca de `openai` Python, então vamos usá-la `pip` para instalá-la.

```bash
pip install openai
```

### Criar um recurso

Você precisa seguir estas etapas:

- Criar uma conta no Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Obter acesso ao Azure OpenAI. Acesse [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) e solicite acesso.

  > [!NOTE]
  > No momento da redação deste texto, é necessário solicitar acesso ao Azure OpenAI.

- Instalar Python <https://www.python.org/>
- Criar um recurso do Azure OpenAI Service. Consulte este guia para saber como [criar um recurso](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Localizar a chave de API e o endpoint

Neste ponto, você precisa informar à sua biblioteca `openai` qual chave de API usar. Para encontrar sua chave de API, acesse a seção "Keys and Endpoint" do seu recurso do Azure OpenAI e copie o valor de "Key 1".

![Painel Keys and Endpoint do recurso no Portal do Azure](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Agora que você copiou essas informações, vamos instruir as bibliotecas a usá-las.

> [!NOTE]
> Vale a pena manter sua chave de API separada do código. Você pode fazer isso usando variáveis de ambiente.
>
> - Defina a variável de ambiente `OPENAI_API_KEY` com sua chave de API.
>   `export OPENAI_API_KEY='sk-...'`

### Configurar o Azure

Se você estiver usando o Azure OpenAI (agora parte do Microsoft Foundry), veja como configurar. Usamos o cliente padrão `OpenAI` direcionado ao endpoint do Azure OpenAI `/openai/v1/` , compatível com a API Responses e que não precisa de `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

No código acima, estamos definindo o seguinte:

- `api_key`, esta é sua chave de API, encontrada no Portal do Azure ou no portal do Microsoft Foundry.
- `base_url`, este é o endpoint do seu recurso do Foundry, com `/openai/v1/` anexado. O endpoint v1 estável funciona tanto com OpenAI quanto com Azure OpenAI, sem `api_version` gerenciamento.

> [!NOTE] > `os.environ` lê variáveis de ambiente. Você pode usá-lo para ler variáveis de ambiente como `AZURE_OPENAI_API_KEY` e `AZURE_OPENAI_ENDPOINT`. Defina essas variáveis de ambiente no seu terminal ou usando uma biblioteca como `dotenv`.

## Gerar texto

A maneira de gerar texto é usar a API Responses por meio do método `responses.create` . Veja um exemplo:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

No código acima, criamos uma resposta e informamos o modelo que queremos usar e o prompt. Em seguida, imprimimos o texto gerado usando `response.output_text`.

### Conversas com várias interações

A API Responses é adequada tanto para a geração de texto em uma única interação quanto para chatbots com várias interações: você fornece uma lista de mensagens em `input` para construir uma conversa:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Falaremos mais sobre essa funcionalidade em um próximo capítulo.

## Exercício — seu primeiro aplicativo de geração de texto

Agora que aprendemos a configurar a openai, é hora de criar seu primeiro aplicativo de geração de texto. Para criar seu aplicativo, siga estas etapas:

1. Crie um ambiente virtual e instale openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Se estiver usando Windows, digite `venv\Scripts\activate` em vez de `source venv/bin/activate`.

   > [!NOTE]
   > Localize sua chave do Azure OpenAI acessando [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) e pesquise por `Open AI` e selecione `Open AI resource` e, em seguida, selecione `Keys and Endpoint` e copie o valor de `Key 1` .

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
   > Se estiver usando o OpenAI comum (e não o Azure), use `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (sem `base_url`) e passe um nome de modelo, como `gpt-6-luna` em vez de um nome de implantação. Consulte a [revisão do ciclo de vida específica do provedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); o Azure e o OpenAI direto têm cronogramas diferentes.

   Você deverá ver um resultado semelhante ao seguinte:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Diferentes tipos de prompts para diferentes finalidades

Agora você já viu como gerar texto usando um prompt. Você também tem um programa funcionando que pode modificar e alterar para gerar diferentes tipos de texto.

Os prompts podem ser usados para todos os tipos de tarefas. Por exemplo:

- **Gerar um tipo de texto**. Por exemplo, você pode gerar um poema, perguntas para um quiz etc.
- **Buscar informações**. Você pode usar prompts para buscar informações, como no exemplo a seguir: "O que significa CORS no desenvolvimento Web?".
- **Gerar código**. Você pode usar prompts para gerar código, por exemplo, para desenvolver uma expressão regular que valide endereços de e-mail ou até mesmo gerar um programa inteiro, como um aplicativo Web.

## Um caso de uso mais prático: um gerador de receitas

Imagine que você tem ingredientes em casa e quer preparar algo. Para isso, precisa de uma receita. Uma maneira de encontrar receitas é usar um mecanismo de pesquisa; outra é usar um LLM.

Você poderia escrever um prompt assim:

> "Mostre-me 5 receitas de pratos com os seguintes ingredientes: frango, batatas e cenouras. Para cada receita, liste todos os ingredientes usados"

Com o prompt acima, você poderia receber uma resposta semelhante a:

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

Esse resultado é ótimo; já sei o que cozinhar. Neste ponto, algumas melhorias úteis poderiam ser:

- Filtrar os ingredientes de que não gosto ou aos quais sou alérgico.
- Criar uma lista de compras, caso eu não tenha todos os ingredientes em casa.

Para os casos acima, vamos adicionar mais um prompt:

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

Essas são suas cinco receitas, sem alho, e você também tem uma lista de compras que considera o que já tem em casa.

## Exercício — criar um gerador de receitas

Agora que simulamos um cenário, vamos escrever um código que corresponda ao cenário demonstrado. Para isso, siga estas etapas:

1. Use o arquivo _app.py_ existente como ponto de partida
1. Localize a variável `prompt` e altere seu código para o seguinte:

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

   > OBSERVAÇÃO: seu LLM é não determinístico, então você poderá obter resultados diferentes sempre que executar o programa.

   Ótimo, vamos ver como podemos melhorar. Para isso, queremos garantir que o código seja flexível, de modo que os ingredientes e o número de receitas possam ser ajustados e alterados.

1. Vamos alterar o código da seguinte maneira:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Uma execução de teste do código poderia resultar em algo assim:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Melhorar adicionando um filtro e uma lista de compras

Agora temos um aplicativo funcional, capaz de produzir receitas e flexível, pois se baseia nas informações fornecidas pelo usuário, tanto sobre o número de receitas quanto sobre os ingredientes usados.

Para melhorá-lo ainda mais, queremos adicionar o seguinte:

- **Filtrar ingredientes**. Queremos poder filtrar os ingredientes de que não gostamos ou aos quais somos alérgicos. Para fazer essa alteração, podemos editar nosso prompt atual e adicionar uma condição de filtro ao final, assim:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Acima, adicionamos `{filter}` ao final do prompt e também capturamos o valor do filtro informado pelo usuário.

  Agora, uma entrada de exemplo para executar o programa poderia ser assim:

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

  Como você pode ver, todas as receitas que continham leite foram filtradas. Mas, se você tem intolerância à lactose, talvez também queira filtrar receitas com queijo; por isso, é necessário ser claro.

- **Criar uma lista de compras**. Queremos criar uma lista de compras que leve em conta o que já temos em casa.

  Para essa funcionalidade, poderíamos tentar resolver tudo em um único prompt ou dividi-lo em dois prompts. Vamos tentar a segunda abordagem. Aqui, sugerimos adicionar mais um prompt, mas, para que isso funcione, precisamos adicionar o resultado do prompt anterior como contexto para o próximo.

  Localize no código a parte que imprime o resultado do primeiro prompt e adicione o seguinte código abaixo:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Observe o seguinte:

  1. Estamos criando um novo prompt adicionando o resultado do primeiro prompt ao novo prompt:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Criamos uma nova solicitação, mas também levamos em conta o número de tokens que pedimos no primeiro prompt; desta vez, dizemos `max_output_tokens` é 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Testando este código, chegamos à seguinte saída:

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

Até agora, temos um código que funciona, mas há alguns ajustes que devemos fazer para aprimorá-lo ainda mais. Algumas coisas que devemos fazer são:

- **Separe os segredos do código**, como a chave da API. Segredos não devem ficar no código e devem ser armazenados em um local seguro. Para separar os segredos do código, podemos usar variáveis de ambiente e bibliotecas como `python-dotenv` para carregá-los de um arquivo. Veja como isso ficaria no código:

  1. Crie um `.env` arquivo com o seguinte conteúdo:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Observe que, para o Azure OpenAI no Microsoft Foundry, você precisa definir as seguintes variáveis de ambiente:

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

- **Uma observação sobre o comprimento dos tokens**. Devemos considerar quantos tokens precisamos gerar para obter o texto desejado. Tokens custam dinheiro; portanto, sempre que possível, devemos tentar economizar na quantidade de tokens usada. Por exemplo, será que podemos formular o prompt de modo a usar menos tokens?

  Para alterar a quantidade de tokens usada, você pode usar o `max_output_tokens` parâmetro. Por exemplo, se quiser usar 100 tokens, faça assim:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Experimentando a temperatura**. Ainda não mencionamos a temperatura, mas ela é um contexto importante para o desempenho do nosso programa. Quanto maior o valor da temperatura, mais aleatória será a saída. Por outro lado, quanto menor o valor da temperatura, mais previsível será a saída. Pense se você quer ou não que a saída varie.

  Para alterar a temperatura, você pode usar o `temperature` parâmetro. Por exemplo, se quiser usar uma temperatura de 0,5, faça assim:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Observe que, quanto mais próximo de 1,0, mais variada será a saída.

- **A amostragem depende do modelo e da configuração de raciocínio**. Estes exemplos usam `gpt-6-luna` com o raciocínio desativado. Os notebooks de temperatura e o exemplo em JavaScript usam Chat Completions, então definem `githubmodels-*` e `reasoning_effort="none"` em vez disso. Mantenha essa configuração ao comparar temperaturas. As amostras mais antigas `max_completion_tokens` não ofereciam suporte a esses controles de amostragem, e a opção anterior de Llama hospedado será descontinuada antes da data limite da nossa revisão. Para um modelo executado com o raciocínio ativado, use: `gpt-5-mini` Engenharia de prompts
  - **- instruções claras, exemplos e saída estruturada** consulte a lição (04 - Engenharia de prompts [fazem o trabalho que os controles de amostragem costumavam fazer.](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) Controles de raciocínio
  - **- parâmetros como esforço de raciocínio** verbosidade equilibram a profundidade do raciocínio com a latência e o custo./Consulte as

  orientações sobre parâmetros do GPT-6 [e o](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) suporte a raciocínio do Azure [antes de trocar de modelo. Um modelo capaz de raciocinar não aceita automaticamente controles de amostragem. Um limite baixo de tokens também inclui tokens de raciocínio, então estes exercícios curtos desativam o raciocínio para deixar espaço para a saída visível.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) Tarefa

## Para esta tarefa, você pode escolher o que criar.

Aqui estão algumas sugestões:

Ajuste ainda mais o aplicativo gerador de receitas. Experimente valores de temperatura e prompts para ver o que consegue criar.

- Crie um “parceiro de estudos”. Esse aplicativo deve ser capaz de responder a perguntas sobre um tema, por exemplo, Python. Você poderia usar prompts como “O que é determinado tema em Python?” ou um prompt que diga: mostre um código sobre determinado tema etc.
- Bot de história: dê vida à história, instruindo o bot a interpretar uma personagem histórica específica e faça perguntas sobre sua vida e época.
- Solução

## Parceiro de estudos

### Abaixo está um prompt inicial; veja como você pode usá-lo e ajustá-lo ao seu gosto.

Bot de história

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Aqui estão alguns prompts que você poderia usar:

Verificação de conhecimento

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## O que o conceito de temperatura faz?

Ele controla o quanto a saída é aleatória.

1. Ele controla o tamanho da resposta.
1. Ele controla quantos tokens são usados.
1. 🚀 Desafio

## Ao trabalhar na tarefa, tente variar a temperatura: defina-a como 0, 0,5 e 1. Lembre-se de que 0 é o menos variado e 1, o mais variado. Qual valor funciona melhor no seu aplicativo?

Muito bem

## Continue aprendendo! Depois de concluir esta lição, confira nossa

coleção de aprendizado de IA generativa [para continuar aprimorando seus conhecimentos sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Acesse a Lição 7, onde veremos como!

criar aplicativos de chat [criar aplicativos de chat](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->