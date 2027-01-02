# 與函數呼叫整合

[![與函數呼叫整合](../../../translated_images/zh-MO/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

在之前的課堂中，你已學到不少內容。不過，我們仍可進一步改進。我們可以處理一些問題，例如如何讓回應格式更一致，方便在下游處理回應。此外，我們或許也想加入其他來源的資料，進一步豐富應用程式。

本章旨在處理上述問題。

## 簡介

本課將涵蓋：

- 說明甚麼是函數呼叫及其使用情境。
- 使用 Azure OpenAI 建立函數呼叫。
- 如何將函數呼叫整合至應用程式。

## 學習目標

完成本課後，你將能夠：

- 說明使用函數呼叫的目的。
- 使用 Azure OpenAI 服務設定函數呼叫。
- 為應用程式的使用情境設計有效的函數呼叫。

## 情境：透過函數改進聊天機械人

本課中，我們想為教育初創企業建立一項功能，讓使用者透過聊天機械人尋找技術課程。我們會推薦符合其技能水平、目前職位及感興趣技術的課程。

為完成此情境，我們會結合使用：

- `Azure OpenAI` 為使用者建立聊天體驗。
- `Microsoft Learn Catalog API` 根據使用者的要求協助尋找課程。
- `Function Calling` 接收使用者的查詢，並將其傳送至函數以提出 API 要求。

首先，讓我們看看為何一開始會想使用函數呼叫：

## 為何使用函數呼叫

在有函數呼叫之前，LLM 的回應並沒有結構，而且不一致。開發人員需要編寫複雜的驗證程式碼，確保能處理回應的各種變化。使用者無法取得「斯德哥爾摩目前的天氣如何？」之類的答案，因為模型受限於訓練資料所涵蓋的時期。

函數呼叫是 Azure OpenAI 服務的一項功能，可克服以下限制：

- <strong>一致的回應格式</strong>. 如果能更有效地控制回應格式，就能更輕鬆地將回應整合至其他下游系統。
- <strong>外部資料</strong>. 在聊天情境中使用應用程式其他來源資料的能力。

## 透過情境說明問題

> 我們建議你使用 [隨附的筆記本](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) 來執行以下情境。你也可以只閱讀內容，因為我們正嘗試說明函數如何協助解決問題。

讓我們看看說明回應格式問題的例子：

假設我們想建立一個學生資料庫，以便向學生推薦合適的課程。以下是兩個學生的描述，當中包含的資料非常相似。

1. 連線至 Azure OpenAI 資源：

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

   以下是設定 Azure OpenAI 連線的 Python 程式碼。由於我們使用 v1 端點，因此只需設定 `api_key` 及 `base_url` (不 `api_version` 則為必需).

1. 使用變數建立兩個學生描述 `student_1_description` 及 `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   我們想將上述學生描述傳送至 LLM 以剖析資料。這些資料之後可在應用程式中使用，並傳送至 API 或儲存於資料庫。

1. 讓我們建立兩個相同的提示，指示 LLM 提取我們感興趣的資訊：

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

   上述提示會指示 LLM 提取資訊，並以 JSON 格式傳回回應。

1. 設定好提示和 Azure OpenAI 連線後，我們現在會使用 `client.responses.create`將提示傳送至 LLM。我們將提示儲存在 `input` 變數中，並將角色指定為 `user`。這是為了模擬使用者向聊天機械人發送訊息。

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

現在，我們可以將兩個要求傳送至 LLM，並透過以下方式查看收到的回應 `openai_response1.output_text`.

1. 最後，我們可以呼叫 `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   回應 1：

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   回應 2：

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   雖然提示相同，描述也相似，但我們發現 `Grades` 屬性的值格式各有不同，因為有時會得到 `3.7` 或 `3.7 GPA` 等格式。

   這是因為 LLM 會接收以提示文字形式呈現的非結構化資料，並同樣傳回非結構化資料。我們需要結構化格式，才能知道儲存或使用資料時會遇到甚麼內容

那麼如何解決格式問題？透過使用函數呼叫，我們可以確保收到結構化資料。使用函數呼叫時，LLM 不會實際呼叫或執行任何函數。相反，我們會建立一種結構，讓 LLM 按照此結構回應。然後，我們會使用這些結構化回應，判斷應用程式中要執行哪個函數。

![函數流程](../../../translated_images/zh-MO/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

然後，我們可以取得函數傳回的內容，並將其傳回給 LLM。接着，LLM 會使用自然語言回應，回答使用者的查詢。

## 函數呼叫的使用情境

函數呼叫可在許多不同情境下改進應用程式，例如：

- <strong>呼叫外部工具</strong>. 聊天機械人非常擅長回答使用者的問題。透過使用函數呼叫，聊天機械人可以利用使用者的訊息完成特定工作。例如，學生可以要求聊天機械人「發送電郵給我的導師，說我需要在這個科目上獲得更多協助」。這可以呼叫一個函數來 `send_email(to: string, body: string)`

- **建立 API 或資料庫查詢**. 使用者可以透過自然語言尋找資訊，並將其轉換為格式化查詢或 API 要求。例如，教師可以詢問「哪些學生完成了上一份作業？」，這便可以呼叫名為 `get_completed(student_name: string, assignment: int, current_status: string)`

- <strong>建立結構化資料</strong>. 使用者可以提供一段文字或 CSV，並使用 LLM 從中提取重要資訊。例如，學生可以將一篇關於和平協議的維基百科文章轉換成 AI 抽認卡。這可以透過名為 `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 建立你的第一個函數呼叫

建立函數呼叫包含 3 個主要步驟：

1. <strong>呼叫</strong> Responses API，並提供函數清單 (工具) 以及使用者訊息。
2. <strong>讀取</strong> 模型的回應，以執行動作，例如執行函數或 API 呼叫。
3. <strong>再次</strong> 呼叫 Responses API，並提供函數的回應，以使用該資訊建立給使用者的回應。

![LLM 流程](../../../translated_images/zh-MO/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 步驟 1 - 建立訊息

第一步是建立使用者訊息。你可以動態指定訊息，例如取得文字輸入的值；亦可以在此指定一個值。如果你是首次使用 Responses API，我們需要定義訊息的 `role` 及 `content` 。

此 `role` 可以是 `system` (制定規則), `assistant` (模型) 或 `user` (最終使用者)。對於函數呼叫，我們會將其指定為 `user` 並提供一個示例問題。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

指定不同角色有助清楚告知 LLM 是系統還是使用者在發言，從而建立 LLM 可延續的對話記錄。

### 步驟 2 - 建立函數

接着，我們會定義一個函數及其參數。此處只會使用一個名為 `search_courses` 的函數，但你可以建立多個函數。

> <strong>重要</strong> ：函數會包含在發送給 LLM 的系統訊息中，並會佔用可用的 token 數量。

以下會將函數建立為一個項目陣列。每個項目都是採用扁平 Responses API 格式的工具，包含屬性 `type`, `name`, `description` 及 `parameters`:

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

以下會詳細說明每個函數實例：

- `name` - 我們希望呼叫的函數名稱。
- `description` - 函數運作方式的描述。此處務必具體清晰。
- `parameters` - 希望模型在回應中產生的值及格式清單。參數陣列由多個項目組成，各項目具有以下屬性：
  1.  `type` - 屬性所儲存的資料類型。
  1.  `properties` - 模型在回應中會使用的特定值清單
      1. `name` - 此鍵是模型在格式化回應中使用的屬性名稱，例如 `product`.
      1. `type` - 此屬性的資料類型，例如 `string`.
      1. `description` - 特定屬性的描述。

另外還有一個可選屬性 `required` - 函數呼叫完成所需的屬性。

### 步驟 3 - 發出函數呼叫

定義函數後，我們現在需要在 Responses API 呼叫中加入該函數。我們會將 `tools` 加入要求中。在此情況下 `tools=functions`.

亦可選擇將 `tool_choice` 設為 `auto`。這表示我們會讓 LLM 根據使用者訊息決定應呼叫哪個函數，而不是由我們自行指定。

以下是呼叫 `client.responses.create`的程式碼，請留意我們如何設定 `tools=functions` 及 `tool_choice="auto"` ，從而讓 LLM 自行決定何時呼叫我們提供的函數：

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

現在傳回的回應包含一個 `function_call` 項目，位於 `response.output` ，內容如下：

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

在此可看到函數 `search_courses` 已被呼叫，以及傳入的引數；這些內容列於 JSON 回應的 `arguments` 屬性中。

LLM 得出的結論是，它能從提供給 `input` 參數的值中提取資料，並填入函數引數。以下是 Responses API 呼叫中 `messages` 值的摘要：

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

如你所見， `student`, `Azure` 及 `beginner` 是從 `messages` 中提取，並設為函數的輸入。以這種方式使用函數，是從提示中提取資訊的好方法，同時亦可為 LLM 提供結構，並實現可重用的功能。

接着，我們需要了解如何在應用程式中使用此功能。

## 將函數呼叫整合至應用程式

測試過 LLM 傳回的格式化回應後，我們現在可以將其整合至應用程式。

### 管理流程

要將此功能整合至應用程式，請按以下步驟進行：

1. 首先，呼叫 OpenAI 服務，並從回應中提取函數呼叫項目 `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 現在，我們會定義一個函數，呼叫 Microsoft Learn API 以取得課程清單：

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

   請留意，我們現在建立了一個實際的 Python 函數，對應至 `functions` 變數中引入的函數名稱。我們亦會發出實際的外部 API 呼叫，以取得所需資料。在此情況下，我們會呼叫 Microsoft Learn API 搜尋培訓模組。

好，我們已建立 `functions` 變數及相應的 Python 函數；那麼如何告訴 LLM 將兩者對應起來，以便呼叫我們的 Python 函數？

1. 要判斷是否需要呼叫 Python 函數，我們需要檢查 LLM 回應，看看其中是否包含 `function_call` 項目，然後呼叫指定的函數。以下說明如何進行上述檢查：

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

   這三行程式碼會提取函數名稱和引數，並呼叫該函數：

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   以下是執行程式碼後的輸出：

   <strong>輸出</strong>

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

1. 現在，我們會將更新後的訊息 `messages` 傳送至 LLM，以便收到自然語言回應，而不是採用 API JSON 格式的回應。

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

   <strong>輸出</strong>

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## 作業

為繼續學習 Azure OpenAI Function Calling，您可以建立：

- 加入更多函式參數，協助學習者找到更多課程。
- 建立另一個函式呼叫，向學習者收集更多資料，例如其母語
- 當函式呼叫及/或 API 呼叫未能傳回任何合適課程時，建立錯誤處理機制

提示：請參閱 [Learn API 參考文件](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) 頁面，以了解這些資料可在哪裡及如何取得。

## 做得好! 繼續探索之旅

完成本課後，請查看我們的 [生成式 AI 學習系列](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 以繼續提升您對生成式 AI 的認識!

前往第 12 課，我們將探討如何 [為 AI 應用程式設計使用者體驗](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->