# 整合函式呼叫

[![整合函式呼叫](../../../translated_images/zh-TW/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

在前幾堂課中，你已經學到不少內容。不過，我們還可以做得更好。我們可以改善一些地方，例如如何讓回應格式更一致，以便在後續處理回應時更輕鬆。此外，我們可能也想加入其他來源的資料，進一步豐富應用程式。

本章將探討如何解決上述問題。

## 簡介

本課程將涵蓋：

- 說明函式呼叫的用途及其使用案例。
- 使用 Azure OpenAI 建立函式呼叫。
- 如何將函式呼叫整合至應用程式。

## 學習目標

完成本課程後，你將能夠：

- 說明使用函式呼叫的目的。
- 使用 Azure OpenAI Service 設定函式呼叫。
- 根據應用程式的使用案例設計有效的函式呼叫。

## 情境：透過函式改善聊天機器人

在本課程中，我們要為教育新創公司打造一項功能，讓使用者能透過聊天機器人尋找技術課程。我們會根據使用者的技能程度、目前職務及感興趣的技術，推薦合適的課程。

若要完成此情境，我們會結合使用：

- `Azure OpenAI` 為使用者打造聊天體驗。
- `Microsoft Learn Catalog API` 根據使用者的要求協助尋找課程。
- `Function Calling` 接收使用者的查詢並傳送至函式，以提出 API 要求。

首先，讓我們看看為什麼一開始會想使用函式呼叫：

## 為什麼要使用函式呼叫

在函式呼叫出現之前，LLM 的回應缺乏結構且不一致。開發人員必須撰寫複雜的驗證程式碼，確保能處理回應的各種變化。使用者無法取得「斯德哥爾摩目前的天氣如何？」這類答案，因為模型受限於訓練資料的時間範圍。

Azure OpenAI Service 的函式呼叫功能可克服以下限制：

- <strong>一致的回應格式</strong>. 如果能更妥善地控制回應格式，就能更輕鬆地將回應整合至下游的其他系統。
- <strong>外部資料</strong>. 能夠在聊天情境中使用應用程式其他來源的資料。

## 透過情境說明問題

> 我們建議你使用 [隨附的筆記本](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) 來執行以下情境。你也可以直接閱讀內容；我們將說明函式如何協助解決問題。

讓我們看看這個說明回應格式問題的範例：

假設我們想建立學生資料庫，以便為學生推薦合適的課程。以下是兩份學生資料描述，所包含的資料非常相似。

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

   以下是用來設定 Azure OpenAI 連線的 Python 程式碼。由於我們使用 v1 端點，因此只需要設定 `api_key` 和 `base_url` (不需要 `api_version` 即可).

1. 使用變數建立兩份學生資料描述 `student_1_description` 和 `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   我們想將上述學生資料描述傳送給 LLM 來剖析資料。這些資料之後可以在應用程式中使用，也可以傳送至 API 或儲存在資料庫中。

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

1. 設定好提示和 Azure OpenAI 連線後，我們現在要使用 `client.responses.create`傳送提示給 LLM。我們會將提示存放在 `input` 變數中，並將角色指定為 `user`。這是為了模擬使用者向聊天機器人傳送訊息。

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

現在，我們可以將兩個要求傳送給 LLM，並以下列方式找出收到的回應來檢視結果 `openai_response1.output_text`.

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

   儘管提示相同，且資料描述也很相似，但我們可以看到 `Grades` 屬性的值格式各異，有時會得到 `3.7` 或 `3.7 GPA` 這類格式。

   這是因為 LLM 會接收以文字提示形式提供的非結構化資料，並同樣傳回非結構化資料。我們需要結構化格式，才能確切知道儲存或使用這些資料時會收到什麼內容

那麼該如何解決格式問題呢？使用函式呼叫即可確保收到結構化資料。使用函式呼叫時，LLM 並不會實際呼叫或執行任何函式。相反地，我們會建立一套結構，讓 LLM 依循此結構產生回應。接著，我們會利用這些結構化回應，判斷應在應用程式中執行哪個函式。

![函式流程](../../../translated_images/zh-TW/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

接著，我們可以取得函式傳回的內容，並將其傳送回 LLM。之後，LLM 會使用自然語言回應，以回答使用者的查詢。

## 函式呼叫的使用案例

函式呼叫有許多不同的使用案例，可以改善你的應用程式，例如：

- <strong>呼叫外部工具</strong>. 聊天機器人很擅長回答使用者的問題。透過函式呼叫，聊天機器人可以利用使用者傳送的訊息來完成特定工作。例如，學生可以要求聊天機器人「寄電子郵件給我的講師，告訴他我需要在這個科目上獲得更多協助」。這可以呼叫函式來 `send_email(to: string, body: string)`

- **建立 API 或資料庫查詢**. 使用者可以用自然語言尋找資訊，並將其轉換為格式化查詢或 API 要求。例如，教師可以詢問「哪些學生完成了上一次作業？」這時就可以呼叫名為 `get_completed(student_name: string, assignment: int, current_status: string)`

- <strong>建立結構化資料</strong>. 使用者可以提供一段文字或 CSV，並使用 LLM 從中提取重要資訊。例如，學生可以將維基百科上的和平協議文章轉換成 AI 記憶卡。這可以透過名為 `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 建立你的第一個函式呼叫

建立函式呼叫包含 3 個主要步驟：

1. <strong>呼叫</strong> Responses API，並傳入函式清單 (工具) 以及使用者訊息。
2. <strong>讀取</strong> 模型的回應，以執行動作，例如執行函式或 API 呼叫。
3. <strong>再次</strong> 呼叫 Responses API，並傳入函式的回應，以利用該資訊產生回覆給使用者。

![LLM 流程](../../../translated_images/zh-TW/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 步驟 1 - 建立訊息

第一個步驟是建立使用者訊息。你可以動態指定訊息內容，例如取得文字輸入欄位的值；也可以在此指定一個值。如果你是第一次使用 Responses API，我們需要定義訊息的 `role` 和 `content` 。

可以是 `role` 其中之一： `system` (建立規則), `assistant` (給模型，) 或 `user` (給終端使用者)。在函式呼叫中，我們會將其指定為 `user` ，並提供範例問題。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

透過指定不同的角色，可以清楚告知 LLM 是系統或使用者在發言，這有助於建立 LLM 可依據的對話歷程。

### 步驟 2 - 建立函式

接著，我們會定義函式及其參數。此處只使用一個名為 `search_courses` 的函式，但你可以建立多個函式。

> <strong>重要</strong> ：函式會包含在傳送給 LLM 的系統訊息中，並佔用可用的 Token 數量。

以下我們會將函式建立為項目陣列。每個項目都是符合 Responses API 精簡格式的工具，具有 `type`, `name`, `description` 和 `parameters`:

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

以下詳細說明每個函式執行個體：

- `name` - 想要呼叫的函式名稱。
- `description` - 這是函式運作方式的描述。請務必具體且清楚。
- `parameters` - 希望模型在回應中產生的值清單及其格式。參數陣列由多個項目組成，每個項目具有以下屬性：
  1.  `type` - 屬性所儲存資料的類型。
  1.  `properties` - 模型在回應中會使用的特定值清單
      1. `name` - 索引鍵是模型在格式化回應中使用的屬性名稱，例如 `product`.
      1. `type` - 此屬性的資料類型，例如 `string`.
      1. `description` - 特定屬性的描述。

此外，還有一個選用屬性 `required` - 函式呼叫完成所需的屬性。

### 步驟 3 - 呼叫函式

定義函式後，現在需要在呼叫 Responses API 時將其納入。我們會在要求中加入 `tools` 。在此案例中， `tools=functions`.

也可以設定 `tool_choice` 為 `auto`。這表示我們會讓 LLM 根據使用者訊息決定要呼叫哪個函式，而不是自行指定。

以下是呼叫 `client.responses.create`的程式碼。請注意我們如何設定 `tools=functions` 和 `tool_choice="auto"` ，讓 LLM 可以自行決定何時呼叫我們提供的函式：

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

現在，傳回的回應會包含一個 `function_call` 項目，位於 `response.output` 中，內容如下：

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

在此可以看到函式 `search_courses` 是以哪些引數呼叫的，如 JSON 回應中的 `arguments` 屬性所列。

LLM 能夠找出符合函式引數的資料，因為它是從 Responses API 呼叫中提供給 `input` 參數的值提取資料。以下再次列出 `messages` 的值：

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

如你所見， `student`, `Azure` 和 `beginner` 是從 `messages` 中提取並設為函式的輸入。以這種方式使用函式，是從提示中提取資訊的好方法，也能為 LLM 提供結構，並實現可重複使用的功能。

接下來，我們要看看如何在應用程式中使用這項功能。

## 將函式呼叫整合至應用程式

測試完 LLM 的格式化回應後，我們現在可以將其整合至應用程式。

### 管理流程

若要將這項功能整合至應用程式，請依照以下步驟操作：

1. 首先，呼叫 OpenAI 服務，並從回應中提取函式呼叫項目 `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 現在，我們要定義一個函式，呼叫 Microsoft Learn API 以取得課程清單：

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

   請注意，我們現在建立了實際的 Python 函式，對應至在 `functions` 變數中引入的函式名稱。我們也會實際呼叫外部 API，以擷取所需資料。在此案例中，我們會呼叫 Microsoft Learn API 來搜尋訓練模組。

好，我們已建立 `functions` 變數和對應的 Python 函式；要如何告訴 LLM 將兩者對應起來，讓它呼叫我們的 Python 函式呢？

1. 若要確認是否需要呼叫 Python 函式，我們需要檢查 LLM 回應，看看其中是否包含 `function_call` 項目，並呼叫其中指定的函式。以下說明如何執行上述檢查：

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

   這三行程式碼可確保我們提取函式名稱和引數，並呼叫該函式：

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

1. 現在，我們要將更新後的訊息 `messages` 傳送給 LLM，以便收到自然語言回應，而不是以 API JSON 格式呈現的回應。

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

若要繼續學習 Azure OpenAI 函式呼叫，您可以建立：

- 更多可能有助於學習者尋找其他課程的函式參數。
- 建立另一個函式呼叫，向學習者收集更多資訊，例如他們的母語
- 在函式呼叫和/或 API 呼叫未傳回任何合適課程時，建立錯誤處理

提示：請參閱 [Learn API 參考文件](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) 頁面，了解這些資料可在哪裡取得，以及如何取得。

## 做得好! 繼續這段旅程

完成本課程後，請查看我們的 [生成式 AI 學習系列](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 以持續提升您對生成式 AI 的認識!

前往第 12 課，我們將探討如何 [為 AI 應用程式設計 UX](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->