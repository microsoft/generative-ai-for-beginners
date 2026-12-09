# 与函数调用集成

[![与函数调用集成](../../../translated_images/zh-CN/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

在前面的课程中，您已经学到了不少内容。不过，我们还可以进一步改进。有些方面值得改进，例如如何获得格式更一致的响应，以便在下游处理中更轻松地使用响应。此外，我们可能还想添加来自其他来源的数据，进一步丰富我们的应用程序。

本章旨在解决上述问题。

## 简介

本课将介绍：

- 解释什么是函数调用及其用例。
- 使用 Azure OpenAI 创建函数调用。
- 如何将函数调用集成到应用程序中。

## 学习目标

完成本课后，您将能够：

- 解释使用函数调用的目的。
- 使用 Azure OpenAI 服务设置函数调用。
- 针对应用程序的用例设计有效的函数调用。

## 场景：使用函数改进我们的聊天机器人

本课中，我们想为教育初创公司构建一项功能，让用户能够使用聊天机器人查找技术课程。我们将推荐符合用户技能水平、当前职位和感兴趣技术的课程。

要完成此场景，我们将结合使用：

- `Azure OpenAI` 为用户创建聊天体验。
- `Microsoft Learn Catalog API` 帮助用户根据自己的请求查找课程。
- `Function Calling` 获取用户的查询并将其发送给函数，以发出 API 请求。

首先，我们来看看为什么要使用函数调用：

## 为什么要使用函数调用

在函数调用出现之前，LLM 的响应缺乏结构且不一致。开发人员必须编写复杂的验证代码，才能确保能够处理各种不同的响应。用户无法询问“斯德哥尔摩当前的天气怎么样？”之类的问题。这是因为模型受限于其训练数据所涵盖的时间范围。

函数调用是 Azure OpenAI 服务的一项功能，可克服以下限制：

- <strong>一致的响应格式</strong>. 如果能够更好地控制响应格式，我们就能更轻松地将响应集成到下游的其他系统中。
- <strong>外部数据</strong>. 能够在聊天场景中使用应用程序其他来源的数据。

## 通过场景说明问题

> 我们建议您使用 [随附的笔记本](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) 来运行下面的场景。您也可以只阅读内容，因为我们将通过示例说明函数如何帮助解决问题。

我们来看一个说明响应格式问题的示例：

假设我们想创建一个学生数据库，以便为学生推荐合适的课程。下面是两份学生描述，其中包含的数据非常相似。

1. 连接到 Azure OpenAI 资源：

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

   下面是用于配置 Azure OpenAI 连接的 Python 代码。由于我们使用的是 v1 终结点，因此只需设置 `api_key` 和 `base_url` (无需设置 `api_version` 即可).

1. 使用变量创建两份学生描述 `student_1_description` 和 `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   我们想将上述学生描述发送给 LLM 来解析数据。这些数据之后可以在应用程序中使用，也可以发送到 API 或存储在数据库中。

1. 我们来创建两个相同的提示，指示 LLM 提取我们感兴趣的信息：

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

   上述提示指示 LLM 提取信息，并以 JSON 格式返回响应。

1. 设置好提示和 Azure OpenAI 连接后，我们现在将使用 `client.responses.create`来向 LLM 发送提示。我们将提示存储在 `input` 变量中，并将角色设置为 `user`。这样做是为了模拟用户向聊天机器人发送消息。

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

现在，我们可以向 LLM 发送这两个请求，并通过如下方式查看收到的响应 `openai_response1.output_text`.

1. 最后，我们可以调用 `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   响应 1：

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   响应 2：

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   尽管提示相同，描述也相似，但我们发现 `Grades` 属性的值格式各不相同，有时会得到 `3.7` 或 `3.7 GPA` 等格式。

   出现这种结果，是因为 LLM 接收的是书面提示中的非结构化数据，返回的也同样是非结构化数据。我们需要一种结构化格式，以便在存储或使用这些数据时知道该如何处理

那么，如何解决格式问题呢？通过使用函数调用，我们可以确保收到结构化数据。使用函数调用时，LLM 实际上并不会调用或运行任何函数。相反，我们会创建一种结构，让 LLM 按照它来生成响应。然后，我们利用这些结构化响应来确定应用程序中要运行的函数。

![函数调用流程](../../../translated_images/zh-CN/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

然后，我们可以获取函数返回的内容并将其发送回 LLM。接着，LLM 会使用自然语言响应，以回答用户的查询。

## 函数调用的用例

函数调用有许多不同的用例，可以改进您的应用，例如：

- <strong>调用外部工具</strong>. 聊天机器人非常擅长回答用户的问题。借助函数调用，聊天机器人可以利用用户的消息完成某些任务。例如，学生可以向聊天机器人提出请求：“给我的讲师发一封电子邮件，说我需要在这门课程上获得更多帮助。”这可以调用一个函数来 `send_email(to: string, body: string)`

- **创建 API 或数据库查询**. 用户可以使用自然语言查找信息，这些语言会转换成格式化的查询或 API 请求。例如，教师可以询问“哪些学生完成了上一次作业？”，这可以调用一个名为 `get_completed(student_name: string, assignment: int, current_status: string)`

- <strong>创建结构化数据</strong>. 用户可以使用 LLM 从一段文本或 CSV 中提取重要信息。例如，学生可以将一篇关于和平协议的维基百科文章转换为 AI 闪卡。这可以通过调用一个名为 `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 创建您的第一个函数调用

创建函数调用包括 3 个主要步骤：

1. <strong>调用</strong> Responses API，并传入函数列表 (工具) 以及用户消息。
2. <strong>读取</strong> 模型的响应，以执行某项操作，例如运行函数或发出 API 调用。
3. <strong>发起</strong> 另一次 Responses API 调用，并传入函数的响应，以利用该信息生成给用户的回复。

![LLM 流程](../../../translated_images/zh-CN/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 步骤 1 - 创建消息

第一步是创建一条用户消息。您可以通过文本输入动态赋值，也可以在此处指定一个值。如果这是您第一次使用 Responses API，我们需要定义消息的 `role` 和 `content` 。

消息的 `role` 可以是 `system` (制定规则), `assistant` (模型) ，也可以是 `user` (最终用户)。对于函数调用，我们将其设置为 `user` ，并提供一个示例问题。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

通过分配不同的角色，可以明确告知 LLM 当前是系统还是用户在发言，这有助于构建对话历史，供 LLM 继续生成内容。

### 步骤 2 - 创建函数

接下来，我们将定义一个函数及其参数。这里我们只使用一个名为 `search_courses` 的函数，但您可以创建多个函数。

> <strong>重要</strong> ：函数会包含在发给 LLM 的系统消息中，并占用可用令牌数。

下面，我们将函数创建为一个数组，其中包含多个项目。每个项目都是采用扁平 Responses API 格式的一个工具，具有以下属性 `type`, `name`, `description` 和 `parameters`:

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

下面来更详细地说明每个函数实例：

- `name` - 我们希望调用的函数名称。
- `description` - 函数工作方式的描述。这里务必具体、清晰。
- `parameters` - 您希望模型在响应中生成的一组值及其格式。参数数组由多个项目组成，每个项目具有以下属性：
  1.  `type` - 属性值将以何种数据类型存储。
  1.  `properties` - 模型将在响应中使用的具体值列表
      1. `name` - 键是模型在格式化响应中使用的属性名称，例如 `product`.
      1. `type` - 此属性的数据类型，例如 `string`.
      1. `description` - 对该特定属性的描述。

此外，还有一个可选属性 `required` - 用于完成函数调用的必需属性。

### 步骤 3 - 发起函数调用

定义函数后，我们现在需要在对 Responses API 的调用中包含该函数。我们通过将 `tools` 添加到请求中来实现。在本例中 `tools=functions`.

此外，还可以将 `tool_choice` 设置为 `auto`。这意味着我们将让 LLM 根据用户消息决定应该调用哪个函数，而不是由我们指定。

下面的代码展示了如何调用 `client.responses.create`，请注意我们如何设置 `tools=functions` 和 `tool_choice="auto"` ，从而让 LLM 自行决定何时调用我们提供的函数：

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

现在，返回的响应中包含一个 `function_call` 项，位于 `response.output` ，内容如下：

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

在这里可以看到函数 `search_courses` 被调用，以及传入了哪些参数，这些都列在 JSON 响应的 `arguments` 属性中。

LLM 从提供给 `input` 参数的值中提取信息，并据此找到符合函数参数的数据。下面再次列出该 `messages` 值：

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

如您所见， `student`, `Azure` 和 `beginner` 是从 `messages` 中提取出来的，并作为输入传给函数。以这种方式使用函数，是从提示中提取信息的好方法，同时也能为 LLM 提供结构，并实现可重复使用的功能。

接下来，我们需要了解如何在应用程序中使用这一功能。

## 将函数调用集成到应用程序中

在测试了 LLM 返回的格式化响应后，现在可以将其集成到应用程序中。

### 管理流程

要将其集成到应用程序中，请按以下步骤操作：

1. 首先，调用 OpenAI 服务，并从响应中提取函数调用项 `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 现在，我们将定义一个函数，用于调用 Microsoft Learn API 获取课程列表：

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

   请注意，我们现在创建了一个实际的 Python 函数，它与 `functions` 变量中定义的函数名称相对应。我们还会发起真正的外部 API 调用来获取所需数据。在本例中，我们将调用 Microsoft Learn API 来搜索培训模块。

好了，我们已经创建了 `functions` 变量及对应的 Python 函数；那么，该如何告知 LLM 如何将两者对应起来，以便调用我们的 Python 函数呢？

1. 要判断是否需要调用 Python 函数，我们需要查看 LLM 响应，确认其中是否包含 `function_call` 项，然后调用指定的函数。下面展示了如何进行上述检查：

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

   这三行代码确保我们提取函数名称和参数，并发起调用：

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   下面是运行代码后的输出：

   <strong>输出</strong>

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

1. 现在，我们将更新后的消息 `messages` 发送给 LLM，以便收到自然语言回复，而不是采用 API JSON 格式的响应。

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

   <strong>输出</strong>

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## 作业

为了继续学习 Azure OpenAI 函数调用，你可以：

- 为函数添加更多参数，帮助学习者找到更多课程。
- 创建另一个函数调用，从学习者那里获取更多信息，例如他们的母语
- 当函数调用和/或 API 调用未返回任何合适的课程时，创建错误处理机制

提示：参阅 [Learn API 参考文档](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst)页面，了解这些数据的可用位置和获取方式。

## 做得好！继续探索

完成本课程后，请查看我们的[生成式 AI 学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，继续提升你的生成式 AI 知识！

前往第 12 课，我们将了解如何[为 AI 应用设计 UX](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->