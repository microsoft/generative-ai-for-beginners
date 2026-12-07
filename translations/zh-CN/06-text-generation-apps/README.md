# 构建文本生成应用

[![构建文本生成应用](../../../translated_images/zh-CN/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(点击上方图片观看本课视频)_

通过本课程的学习，你已经了解了提示词等核心概念，甚至了解了一门完整的学科——“提示词工程”。许多你可以使用的工具，例如 ChatGPT、Office 365、Microsoft Power Platform 等，都支持你通过提示词完成任务。

要在应用中加入这样的体验，你需要了解提示词、补全等概念，并选择一个库来使用。本章将带你学习这些内容。

## 简介

在本章中，你将：

- 了解 openai 库及其核心概念。
- 使用 openai 构建文本生成应用。
- 了解如何使用提示词、temperature 和 tokens 等概念来构建文本生成应用。

## 学习目标

完成本课后，你将能够：

- 解释什么是文本生成应用。
- 使用 openai 构建文本生成应用。
- 配置应用使用更多或更少的 tokens，并调整 temperature，以获得不同的输出。

## 什么是文本生成应用？

通常，构建应用时会包含某种界面，例如：

- 命令式。控制台应用是典型的命令式应用，你可以输入命令，应用会执行相应任务。例如， `git` 就是一款命令式应用。
- 用户界面 (UI)。有些应用具有图形用户界面 (GUI) ，你可以在其中点击按钮、输入文本、选择选项等。

### 控制台应用和 UI 应用的局限

以命令式应用为例，你需要输入命令：

- <strong>功能有限</strong>. 你不能随意输入命令，只能输入应用支持的命令。
- <strong>特定语言</strong>. 有些应用支持多种语言，但默认情况下，应用是针对某种特定语言构建的，即使你可以添加对其他语言的支持。

### 文本生成应用的优势

那么，文本生成应用有什么不同？

文本生成应用更加灵活，不受一组固定命令或特定输入语言的限制。相反，你可以使用自然语言与应用交互。另一个优势是，你可以直接使用一个经过海量信息训练的数据源，而传统应用可能受限于数据库中的内容。

### 可以用文本生成应用构建什么？

你可以构建很多东西。例如：

- <strong>聊天机器人</strong>. 能够回答有关公司及其产品等主题问题的聊天机器人，可能非常适合这一场景。
- <strong>助手</strong>. LLM 非常擅长总结文本、从文本中获取见解、生成简历等文本。
- <strong>代码助手</strong>. 根据所使用的语言模型，你可以构建一个帮助你编写代码的代码助手。例如，你可以使用 GitHub Copilot 等产品，也可以使用 ChatGPT 来帮助你编写代码。

## 如何开始？

你需要找到与 LLM 集成的方式，通常有以下两种方法：

- 使用 API。在这里，你可以通过提示词构造 Web 请求，并获取生成的文本。
- 使用库。库可以封装 API 调用，让调用更加简单。

## 库/SDK

有一些知名的库可用于使用 LLM，例如：

- **openai**, 这个库能让你轻松连接模型并发送提示词。

还有一些更高层次的库，例如：

- **Langchain**. Langchain 知名度很高，并支持 Python。
- **Semantic Kernel**. Semantic Kernel 是 Microsoft 开发的库，支持 C#、Python 和 Java。

## 使用 openai 构建第一个应用

接下来，我们来看看如何构建第一个应用、需要哪些库、需要做多少工作等。

### 安装 openai

有许多库可用于与 OpenAI 或 Azure OpenAI 交互。你也可以使用多种编程语言，例如 C#、Python、JavaScript、Java 等。我们选择使用 `openai` Python 库，因此我们将使用 `pip` 来安装它。

```bash
pip install openai
```

### 创建资源

你需要完成以下步骤：

- 在 Azure 上创建帐户 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- 获取 Azure OpenAI 的访问权限。请前往 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) 并申请访问权限。

  > [!NOTE]
  > 撰写本文时，你需要申请 Azure OpenAI 的访问权限。

- 安装 Python <https://www.python.org/>
- 创建 Azure OpenAI Service 资源。请参阅本指南，了解如何 [创建资源](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### 查找 API 密钥和终结点

此时，你需要告知 `openai` 库要使用哪个 API 密钥。要查找 API 密钥，请前往 Azure OpenAI 资源中的“Keys and Endpoint”部分，并复制“Key 1”的值。

![Azure 门户中的 Keys and Endpoint 资源边栏](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

复制好这些信息后，我们来配置库以使用它们。

> [!NOTE]
> 最好将 API 密钥与代码分开。你可以使用环境变量来实现这一点。
>
> - 将环境变量 `OPENAI_API_KEY` 设置为你的 API 密钥。
>   `export OPENAI_API_KEY='sk-...'`

### 配置 Azure

如果你使用的是 Azure OpenAI (现已并入 Microsoft Foundry)，以下是配置方法。我们使用标准的 `OpenAI` 客户端，并将其指向 Azure OpenAI `/openai/v1/` 终结点；它适用于 Responses API，无需 `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

上面的代码设置了以下内容：

- `api_key`，这是你在 Azure 门户或 Microsoft Foundry 门户中找到的 API 密钥。
- `base_url`，这是你的 Foundry 资源终结点，后面附加了 `/openai/v1/` 。稳定的 v1 终结点适用于 OpenAI 和 Azure OpenAI，无需进行 `api_version` 管理。

> [!NOTE] > `os.environ` 会读取环境变量。你可以使用它来读取诸如 `AZURE_OPENAI_API_KEY` 和 `AZURE_OPENAI_ENDPOINT`之类的环境变量。请在终端中设置这些环境变量，或使用诸如 `dotenv`.

## 生成文本

要生成文本，可以通过 `responses.create` 方法使用 Responses API。示例如下：

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

在上述代码中，我们创建了一个响应，并传入要使用的模型和提示词。然后，我们通过 `response.output_text`.

### 多轮对话

Responses API 适用于单轮文本生成和多轮聊天机器人——你可以在 `input` 中提供消息列表来构建对话：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

本系列后续章节将进一步介绍此功能。

## 练习——你的第一个文本生成应用

现在我们已经了解如何设置和配置 openai，是时候构建你的第一个文本生成应用了。请按照以下步骤构建应用：

1. 创建虚拟环境并安装 openai：

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > 如果你使用 Windows，请输入 `venv\Scripts\activate` 而不是 `source venv/bin/activate`.

   > [!NOTE]
   > 前往以下位置查找 Azure OpenAI 密钥： [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 并搜索 `Open AI` 然后选择 `Open AI resource` 接着选择 `Keys and Endpoint` 并复制 `Key 1` 值。

1. 创建一个 _app.py_ 文件，并填入以下代码：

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
   > 如果你使用的是普通的 OpenAI (而不是 Azure)，请使用 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (不需要 `base_url`) ，并传入模型名称，例如 `gpt-5-mini` 而不是部署名称。

   你应该会看到类似下面的输出：

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 针对不同用途的不同提示词

现在你已经了解如何使用提示词生成文本。你甚至已经有了一个正在运行的程序，可以修改它来生成不同类型的文本。

提示词可以用于各种任务。例如：

- <strong>生成某种类型的文本</strong>. 例如，你可以生成诗歌、测验题等。
- <strong>查找信息</strong>. 你可以使用提示词查找信息，例如下面的问题：“在 Web 开发中，CORS 是什么意思？”
- <strong>生成代码</strong>. 你可以使用提示词生成代码，例如开发用于验证电子邮件的正则表达式，或者生成整个程序，比如 Web 应用。

## 更实用的用例：食谱生成器

想象一下，你家里有一些食材，想用它们做点东西。这时你需要一份食谱。你可以使用搜索引擎查找食谱，也可以让 LLM 帮你查找。

你可以这样编写提示词：

> “请给我推荐 5 道使用以下食材制作的菜：鸡肉、土豆和胡萝卜。请列出每道菜所用的所有食材。”

根据上述提示词，你可能会得到类似这样的回复：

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

这个结果很不错，我知道要做什么了。此时可以考虑进行以下改进：

- 过滤掉我不喜欢或会让我过敏的食材。
- 生成购物清单，以便我在家里缺少食材时参考。

针对上述情况，我们来添加一个补充提示词：

> “请去掉含大蒜的食谱，因为我对大蒜过敏，并用其他食材替代。另外，请根据我家里已有的鸡肉、土豆和胡萝卜，为这些食谱生成一份购物清单。”

现在你得到了新的结果：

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

这就是推荐的五道食谱，没有提到大蒜，而且还根据你家里已有的食材生成了购物清单。

## 练习——构建食谱生成器

现在我们已经演示了一个场景，接下来编写代码来实现它。请按照以下步骤操作：

1. 使用现有的 _app.py_ 文件作为起点
1. 找到 `prompt` 变量，并将其代码更改为以下内容：

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   现在运行代码，你应该会看到类似下面的输出：

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 注意：你的 LLM 具有非确定性，因此每次运行程序时都可能得到不同的结果。

   很好，接下来看看如何改进。为了改进程序，我们希望代码更灵活，可以调整和更改食材及食谱数量。

1. 我们按以下方式更改代码：

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   试运行这段代码，可能会得到如下结果：

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 通过添加筛选条件和购物清单进行改进

现在我们有了一个能够生成食谱的应用，而且它依赖用户输入，因此非常灵活；用户既可以指定食谱数量，也可以指定所用食材。

要进一步改进，我们希望添加以下功能：

- <strong>筛选食材</strong>. 我们希望能够筛除不喜欢或会引起过敏的食材。为此，可以编辑现有提示词，并在末尾添加筛选条件，如下所示：

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  上面，我们添加了 `{filter}` 到提示词末尾，并从用户那里获取筛选值。

  现在运行程序时，输入示例如下：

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

  如你所见，所有含牛奶的食谱都被筛除了。但是，如果你有乳糖不耐症，可能还想筛除含奶酪的食谱，因此需要明确说明。

- <strong>生成购物清单</strong>. 我们希望根据家里已有的食材生成购物清单。

  对于这一功能，我们可以尝试用一个提示词解决所有问题，也可以将其拆分成两个提示词。我们来尝试后一种方法。这里我们建议添加一个补充提示词，但要让它生效，需要将前一个提示词的结果作为上下文传递给后一个提示词。

  找到代码中输出第一个提示词结果的部分，并在其下方添加以下代码：

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  请注意以下内容：

  1. 我们通过将第一个提示词的结果添加到新提示词中，来构造一个新的提示词：

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 我们会发起一个新的请求，同时考虑第一个提示词请求的 tokens 数量，因此这次我们设置 `max_output_tokens` 为 1200。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     试运行这段代码，现在会得到以下输出：

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## 改进你的设置

到目前为止，我们写出的代码可以正常运行，但还有一些地方可以调整，以进一步改进效果。我们应该做的事情包括：

- <strong>将机密信息与代码分开</strong>, 例如 API 密钥。机密信息不应写在代码中，而应存储在安全的位置。要将机密信息与代码分开，我们可以使用环境变量和诸如 `python-dotenv` 这样的库从文件中加载它们。代码看起来会是这样：

  1. 创建一个 `.env` 文件，内容如下：

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > 请注意，对于 Microsoft Foundry 中的 Azure OpenAI，需要改为设置以下环境变量：

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     在代码中，可以像这样加载环境变量：

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **关于 token 长度**. 我们应该考虑需要生成多少个 token 才能得到想要的文本。Token 需要花钱，因此在可能的情况下，我们应该尽量节省使用的 token 数量。例如，我们能否调整提示词的措辞，以减少 token 的使用？

  若要更改使用的 token 数量，可以使用 `max_output_tokens` 参数。例如，如果想使用 100 个 token，可以这样写：

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- <strong>尝试不同的温度值</strong>. 到目前为止，我们还没有提到温度，但它是影响程序表现的重要因素。温度值越高，输出就越随机；反之，温度值越低，输出就越可预测。请考虑你是否希望输出有所变化。

  若要调整温度，可以使用 `temperature` 参数。例如，如果想将温度设为 0.5，可以这样写：

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > 请注意，越接近 1.0，输出的变化就越大。

- **推理模型不使用 `temperature`**. 这是 2026 年的一个重要变化。目前 Microsoft Foundry 上未弃用的模型是 <strong>推理模型</strong> (GPT-5 系列、o 系列) ——它们 **不支持 `temperature` 或 `top_p`** (也不支持 `max_tokens`；请使用 `max_output_tokens`)。如果将 `temperature` 发送给 `gpt-5-mini` ，就会收到“参数不受支持”的错误。因此，要尝试上面的温度示例，请指定一个仍支持采样控制的模型——例如开放的 **Llama** 模型，例如 `Llama-3.3-70B-Instruct` 来自 [Microsoft Foundry 模型目录](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)，通过 Foundry Models / Azure AI Inference 终结点调用 (方式与 `githubmodels-*` 示例相同)。对于 GPT-5 这类推理模型，你需要以不同方式引导输出：
  - <strong>提示词工程</strong> ——清晰的指令、示例和结构化输出 (请参阅课程 [04 - 提示词工程](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 可以完成过去由采样参数控制的工作。
  - <strong>推理控制</strong> ——推理力度等参数/以及详细程度可以在推理深度、延迟和成本之间进行权衡。

  简而言之： `temperature`/`top_p` 在许多模型上仍然有效 (例如 Llama、Mistral、Phi 和 GPT-4.x 系列——不过 GPT-4.x 正在弃用)，但发展方向是：对 GPT-5 这类推理模型使用提示词工程和推理控制。

## 作业

这项作业中，你可以自行选择要构建什么。

以下是一些建议：

- 调整食谱生成器应用，进一步改进它。试着改变温度值和提示词，看看能做出什么效果。
- 构建一个“学习伙伴”。这个应用应能够回答有关某个主题的问题，例如 Python。你可以使用“Python 中的某个主题是什么？”这类提示词，也可以让它展示某个主题的代码，等等。
- 历史机器人：让历史鲜活起来，指示机器人扮演某位历史人物，并向它询问其生平和所处时代。

## 解决方案

### 学习伙伴

下面是一个入门提示词，看看如何使用它，并根据自己的喜好进行调整。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 历史机器人

以下是一些你可以使用的提示词：

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 知识检查

温度这个概念有什么作用？

1. 它控制输出的随机程度。
1. 它控制响应的长度。
1. 它控制使用的 token 数量。

## 🚀 挑战

完成作业时，试着改变温度值，将它分别设为 0、0.5 和 1。记住，0 表示变化最小，1 表示变化最大。哪个值最适合你的应用？

## 做得很好! 继续学习

完成本课后，请查看我们的 [生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 继续提升你的生成式 AI 知识!

前往第 7 课，我们将了解如何 [构建聊天应用](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->