# 构建文本生成应用

[![构建文本生成应用](../../../translated_images/zh-CN/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(点击上方图片观看本课视频)_

通过本课程到目前为止的内容，你已经了解了提示词等核心概念，甚至了解了一个名为“提示词工程”的完整领域。许多可供你使用的工具，例如 ChatGPT、Office 365、Microsoft Power Platform 等，都支持你通过提示词完成任务。

要在应用中添加此类体验，你需要理解提示词、补全等概念，并选择一个库来使用。这正是你将在本章中学习的内容。

## 简介

在本章中，你将：

- 了解 openai 库及其核心概念。
- 使用 openai 构建文本生成应用。
- 了解如何使用提示词、temperature 和 tokens 等概念来构建文本生成应用。

## 学习目标

完成本课后，你将能够：

- 解释什么是文本生成应用。
- 使用 openai 构建文本生成应用。
- 配置应用使用更多或更少的 tokens，并更改 temperature，以生成不同的输出。

## 什么是文本生成应用？

通常，构建应用时会包含某种界面，例如：

- 基于命令。控制台应用是典型的应用，你输入命令后，它就会执行任务。例如， `git` 就是一个基于命令的应用。
- 用户界面 (UI)。有些应用具有图形用户界面 (GUI) ，你可以点击按钮、输入文本、选择选项等。

### 控制台应用和 UI 应用的局限

与基于命令的应用相比，你需要输入命令：

- <strong>功能有限</strong>. 你不能随意输入任何命令，只能输入应用支持的命令。
- <strong>特定语言</strong>. 有些应用支持多种语言，但默认情况下，应用是针对特定语言构建的，即使你可以添加更多语言支持。

### 文本生成应用的优势

那么，文本生成应用有何不同？

文本生成应用更加灵活，不受一组固定命令或特定输入语言的限制。相反，你可以使用自然语言与应用交互。另一个优势是，你可以直接与一个基于海量信息语料训练的数据源交互，而传统应用可能只能处理数据库中的内容。

### 我可以用文本生成应用构建什么？

你可以构建很多东西。例如：

- <strong>聊天机器人</strong>. 可以回答有关某些主题（例如你的公司及其产品）的问题的聊天机器人，可能非常适合此类场景。
- <strong>助手</strong>. LLM 非常擅长总结文本、从文本中提取见解、生成简历等文本内容。
- <strong>代码助手</strong>. 根据你使用的语言模型，你可以构建帮助你编写代码的代码助手。例如，你可以使用 GitHub Copilot 等产品以及 ChatGPT 来帮助你编写代码。

## 如何开始？

你需要找到一种与 LLM 集成的方法，通常有以下两种方式：

- 使用 API。在这种方式中，你会构造包含提示词的 Web 请求，并获取生成的文本。
- 使用库。库可以封装 API 调用，让使用变得更简单。

对于 Microsoft Foundry，请在部署前遵循 [提供程序和生命周期设置](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
。 [独立 Python 配方示例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支持使用获准的资源密钥或 [无密钥 Microsoft Entra ID 身份验证](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
此身份验证方式切换仅适用于此脚本；笔记本和
TypeScript 示例仍使用其文档中说明的基于密钥的设置。

## 库/SDK

有一些广为人知、可用于处理 LLM 的库，例如：

- **openai**, 这个库让你可以轻松连接到模型并发送提示词。

此外，还有一些更高层次的库，例如：

- **Langchain**. Langchain 广为人知，并支持 Python。
- **Semantic Kernel**. Semantic Kernel 是 Microsoft 开发的库，支持 C#、Python 和 Java。

## 使用 openai 构建第一个应用

让我们看看如何构建第一个应用、需要哪些库、需要完成多少工作等。

### 安装 openai

有许多可用于与 OpenAI 或 Azure OpenAI 交互的库。也可以使用多种编程语言，例如 C#、Python、JavaScript、Java 等。我们选择使用 `openai` Python 库，因此将使用 `pip` 来安装它。

```bash
pip install openai
```

### 创建资源

你需要完成以下步骤：

- 在 Azure 上创建帐户 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- 获取 Azure OpenAI 的访问权限。前往 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) 并申请访问权限。

  > [!NOTE]
  > 撰写本文时，你需要申请 Azure OpenAI 的访问权限。

- 安装 Python <https://www.python.org/>
- 创建 Azure OpenAI Service 资源。有关如何 [创建资源](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### 查找 API 密钥和终结点

此时，你需要告知 `openai` 库要使用哪个 API 密钥。要查找 API 密钥，请前往 Azure OpenAI 资源的“密钥和终结点”部分，并复制“密钥 1”的值。

![Azure 门户中的“密钥和终结点”资源页](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

复制这些信息后，就可以指示库使用它们了。

> [!NOTE]
> 建议将 API 密钥与代码分开。你可以使用环境变量来实现这一点。
>
> - 设置环境变量 `OPENAI_API_KEY` 为你的 API 密钥。
>   `export OPENAI_API_KEY='sk-...'`

### 配置 Azure 设置

如果你使用的是 Azure OpenAI (现在已成为 Microsoft Foundry 的一部分)，以下是配置设置的方法。我们使用标准的 `OpenAI` 客户端，并将其指向 Azure OpenAI `/openai/v1/` 终结点。它适用于 Responses API，无需 `api_version`:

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
- `base_url`，这是你的 Foundry 资源终结点，后面附加了 `/openai/v1/` 。稳定的 v1 终结点可用于 OpenAI 和 Azure OpenAI，无需进行 `api_version` 管理。

> [!NOTE] > `os.environ` 会读取环境变量。你可以使用它读取环境变量，例如 `AZURE_OPENAI_API_KEY` 和 `AZURE_OPENAI_ENDPOINT`。在终端中设置这些环境变量，或者使用诸如 `dotenv`.

## 生成文本

生成文本的方法是通过 `responses.create` 方法使用 Responses API。示例如下：

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

在上面的代码中，我们创建了一个响应，并传入要使用的模型和提示词。然后，我们通过 `response.output_text`.

### 多轮对话

Responses API 非常适合单轮文本生成和多轮聊天机器人——你可以在 `input` 中提供一组消息来构建对话：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

我们将在后续章节中进一步介绍此功能。

## 练习——你的第一个文本生成应用

现在我们已经了解了如何设置和配置 openai，是时候构建你的第一个文本生成应用了。请按照以下步骤构建应用：

1. 创建虚拟环境并安装 openai：

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > 如果你使用的是 Windows，请输入 `venv\Scripts\activate` 而不是 `source venv/bin/activate`.

   > [!NOTE]
   > 前往以下位置查找 Azure OpenAI 密钥： [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 并搜索 `Open AI` 然后选择 `Open AI resource` 接着选择 `Keys and Endpoint` 并复制 `Key 1` 值。

1. 创建一个 _app.py_ 文件，并将以下代码添加到其中：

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
   > 如果你使用的是普通 OpenAI (而不是 Azure)，请使用 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (不要使用 `base_url`) ，并传入类似 `gpt-6-luna` 的模型名称，而不是部署名称。请查看 [提供程序特定的生命周期审查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)；Azure 和直接使用 OpenAI 的计划各不相同。

   你应该会看到类似以下内容的输出：

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 针对不同任务使用不同类型的提示词

现在，你已经了解了如何使用提示词生成文本。你甚至已经运行起一个程序，可以对其进行修改，以生成不同类型的文本。

提示词可用于各种任务。例如：

- <strong>生成某种类型的文本</strong>. 例如，你可以生成一首诗、测验题等。
- <strong>查询信息</strong>. 你可以使用提示词查询信息，例如下面这个问题：“在 Web 开发中，CORS 是什么意思？”
- <strong>生成代码</strong>. 你可以使用提示词生成代码，例如开发用于验证电子邮件的正则表达式，或者生成整个程序，比如 Web 应用。

## 一个更实用的用例：食谱生成器

想象一下，你家里有一些食材，想做点什么。为此，你需要一份食谱。查找食谱的一种方式是使用搜索引擎；你也可以使用 LLM 来查找。

你可以这样编写提示词：

> “请用以下食材为我推荐 5 道菜的食谱：鸡肉、土豆和胡萝卜。请列出每道菜所用的全部食材。”

根据上面的提示词，你可能会得到类似这样的回答：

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

这个结果很不错，我知道该做什么了。此时，可以考虑进行以下改进：

- 过滤掉我不喜欢或过敏的食材。
- 如果家里没有所有食材，就生成一份购物清单。

针对上述情况，我们再添加一个提示词：

> “请删除含有大蒜的食谱，因为我对大蒜过敏，并用其他食材替代。另外，请根据我家里已经有鸡肉、土豆和胡萝卜这一情况，为这些食谱生成一份购物清单。”

现在你得到了一个新结果，即：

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

这就是你的五份食谱，其中没有大蒜，而且购物清单也考虑到了你家里已有的食材。

## 练习——构建食谱生成器

现在我们已经演示了一个使用场景，接下来编写代码来实现它。请按照以下步骤操作：

1. 使用现有的 _app.py_ 文件作为起点
1. 找到 `prompt` 变量，并将其代码更改为以下内容：

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   现在运行代码，你应该会看到类似这样的输出：

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 注意：你的 LLM 具有非确定性，因此每次运行程序时都可能得到不同的结果。

   很好，接下来看看如何改进。为了改进程序，我们希望代码更加灵活，让食材和食谱数量都可以调整。

1. 按以下方式更改代码：

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   运行代码进行测试时，可能会得到如下结果：

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 通过添加筛选条件和购物清单进行改进

现在我们有了一个能够生成食谱的可用应用，而且它很灵活，因为它会根据用户输入运行，用户既可以指定食谱数量，也可以指定所用食材。

要进一步改进，我们希望添加以下功能：

- <strong>筛选食材</strong>. 我们希望能够筛除不喜欢或会引起过敏的食材。要实现此更改，可以编辑现有提示词，并在末尾添加筛选条件，例如：

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  上面我们添加了 `{filter}` 到提示词末尾，同时也从用户那里获取筛选值。

  现在，运行程序时的输入示例可能如下所示：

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

  如你所见，所有含牛奶的食谱都被筛除了。不过，如果你有乳糖不耐症，可能还想筛除含奶酪的食谱，因此需要明确说明。

- <strong>生成购物清单</strong>. 根据我们家里已有的食材生成购物清单。

  对于此功能，我们可以尝试用一个提示词解决所有问题，也可以将其拆分为两个提示词。让我们尝试后一种方法。这里建议添加一个额外的提示词，但要让它生效，我们需要将前一个提示词的结果作为上下文传递给后一个提示词。

  找到代码中打印第一个提示词结果的部分，并在其下方添加以下代码：

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  请注意以下事项：

  1. 我们通过将第一个提示的结果添加到新提示中来构造一个新提示：

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 我们发出一个新请求，同时也考虑第一个提示中请求的令牌数，因此这次我们说 `max_output_tokens` 为 1200。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     运行这段代码后，我们现在得到以下输出：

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

到目前为止，我们有了可运行的代码，但还可以进行一些调整，进一步改进效果。我们应该做的事情包括：

- <strong>将机密与代码分离</strong>, 例如 API 密钥。机密不应放在代码中，而应存储在安全的位置。为了将机密与代码分离，我们可以使用环境变量和诸如 `python-dotenv` 之类的库从文件中加载它们。代码如下所示：

  1. 创建一个 `.env` 文件，并写入以下内容：

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > 请注意，对于 Microsoft Foundry 中的 Azure OpenAI，你需要改为设置以下环境变量：

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     在代码中，你可以像这样加载环境变量：

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- <strong>关于令牌长度</strong>. 我们应该考虑需要生成多少令牌才能得到想要的文本。令牌需要付费，因此在可能的情况下，我们应尽量节省令牌。例如，我们能否调整提示的措辞，从而减少令牌用量？

  要更改使用的令牌数，可以使用 `max_output_tokens` 参数。例如，如果你想使用 100 个令牌，可以这样做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- <strong>试验温度参数</strong>. 到目前为止，我们还没有提到温度参数，但它是影响程序表现的重要因素。温度值越高，输出就越随机；反之，温度值越低，输出就越可预测。请考虑你是否希望输出有所变化。

  要调整温度，可以使用 `temperature` 参数。例如，如果你想将温度设为 0.5，可以这样做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > 请注意，数值越接近 1.0，输出的变化越多。

- <strong>采样取决于模型和推理设置</strong>. 这些示例使用 `gpt-6-luna` 并禁用了推理。温度参数笔记本和 JavaScript 示例使用 Chat Completions，因此它们设置了 `githubmodels-*` 和 `reasoning_effort="none"` ，而不是 `max_completion_tokens` 。比较不同温度时，请保持该设置不变。较早的 `gpt-5-mini` 示例不支持这些采样控制，而之前托管的 Llama 选项会在我们的审查截止日期前停止服务。对于启用了推理的模型，请使用：
  - <strong>提示工程</strong> ——清晰的指令、示例和结构化输出 (参见课程 [04 - 提示工程](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 来完成采样参数原本负责的工作。
  - <strong>推理控制</strong> ——例如推理强度等参数/以及详细程度，会在推理深度、延迟和成本之间进行权衡。

  请查看 [GPT-6 参数指南](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) 和 [Azure 推理支持](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) 然后再切换模型。具备推理能力的模型并不一定支持采样控制。较小的令牌上限也包括推理令牌，因此这些简短练习会禁用推理，以便为可见输出留出空间。

## 作业

对于这项作业，你可以选择要构建什么。

以下是一些建议：

- 调整食谱生成器应用，进一步改进它。尝试不同的温度值和提示，看看能做出什么效果。
- 构建一个“学习伙伴”。这个应用应能够回答有关某个主题的问题，例如 Python。你可以使用“Python 中的某个主题是什么？”这样的提示，也可以让它展示某个主题的代码等。
- 历史机器人：让历史鲜活起来，指示机器人扮演某个历史人物，并向它询问其人生和所处时代的相关问题。

## 解决方案

### 学习伙伴

下面是一个起始提示，看看如何使用它，并根据自己的喜好进行调整。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 历史机器人

以下是一些你可以使用的提示：

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 知识检查

温度这个概念有什么作用？

1. 它控制输出的随机程度。
1. 它控制响应的长度。
1. 它控制使用的令牌数。

## 🚀 挑战

完成作业时，尝试改变温度，将其设为 0、0.5 和 1。请记住，0 的变化最少，1 的变化最多。哪个值最适合你的应用？

## 做得好! 继续学习

完成本课后，请查看我们的 [生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 继续提升你的生成式 AI 知识!

前往第 7 课，我们将了解如何 [构建聊天应用](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->