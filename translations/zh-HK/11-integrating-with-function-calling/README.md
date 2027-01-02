# 整合函式呼叫

[![整合函式呼叫](../../../translated_images/zh-HK/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

在之前的課堂中，你已經學到不少內容。不過，我們還可以進一步改進。當中可以處理的問題包括，如何讓回應格式更一致，令後續處理回應更容易。此外，我們或許也想加入其他來源的資料，進一步豐富應用程式。

本章旨在解決上述問題。

## 簡介

本課堂將涵蓋：

- 解釋甚麼是函式呼叫及其用途。
- 使用 Azure OpenAI 建立函式呼叫。
- 如何將函式呼叫整合至應用程式。

## 學習目標

完成本課堂後，你將能夠：

- 解釋使用函式呼叫的目的。
- 使用 Azure OpenAI Service 設定函式呼叫。
- 為應用程式的使用情境設計有效的函式呼叫。

## 情境：透過函式改進聊天機械人

在本課堂中，我們想為教育初創公司建立一項功能，讓使用者可以透過聊天機械人尋找技術課程。我們會根據使用者的技能水平、目前職位，以及感興趣的技術，推薦合適的課程。

要完成這個情境，我們會結合使用：

- `Azure OpenAI` 為使用者建立聊天體驗。
- `Microsoft Learn Catalog API` 根據使用者的要求協助他們尋找課程。
- `Function Calling` 接收使用者的查詢，並傳送至函式以提出 API 要求。

首先，讓我們看看為甚麼要使用函式呼叫：

## 為甚麼要使用函式呼叫

在函式呼叫出現之前，LLM 的回應並無結構，而且不一致。開發人員必須編寫複雜的驗證程式碼，確保能夠處理回應中的各種變化。使用者無法取得「斯德哥爾摩目前的天氣如何？」之類的答案，因為模型所能提供的資料只限於訓練資料的時間範圍。

Azure OpenAI Service 的函式呼叫功能可克服以下限制：

- <strong>一致的回應格式</strong>. 如果我們能更有效地控制回應格式，就能更輕易地將回應整合至其他下游系統。
- <strong>外部資料</strong>. 在聊天情境中使用應用程式其他來源資料的能力。

## 透過情境說明問題

> 我們建議你使用 [隨附的筆記本](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) 來執行以下情境。你也可以只閱讀內容，了解我們如何透過函式解決問題。

讓我們看看這個說明回應格式問題的例子：

假設我們想建立學生資料庫，讓我們可以向學生推薦合適的課程。以下是兩份學生資料描述，所包含的資料非常相似。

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

   以下是用來設定 Azure OpenAI 連線的一些 Python 程式碼。由於我們使用 v1 端點，因此只需要設定 `api_key` 和 `base_url` (毋須設定 `api_version` 是必需的).

1. 使用變數建立兩份學生資料描述 `student_1_description` 和 `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   我們想將上述學生資料描述傳送至 LLM，以解析當中的資料。這些資料日後可在應用程式中使用，並傳送至 API 或儲存在資料庫中。

1. 讓我們建立兩個相同的提示，指示 LLM 提取我們感興趣的資料：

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

   上述提示會指示 LLM 提取資料，並以 JSON 格式傳回回應。

1. 設定提示和 Azure OpenAI 連線後，我們現在會使用 `client.responses.create`將提示傳送至 LLM。我們會將提示儲存在 `input` 變數中，並將角色指定為 `user`。這是為了模擬使用者向聊天機械人傳送訊息。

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

現在，我們可以將兩個要求傳送至 LLM，並透過以下方式取得及檢視收到的回應 `openai_response1.output_text`.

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

   雖然提示相同，而且資料描述也很相似，但我們發現 `Grades` 屬性的值格式各異，因為有時會得到 `3.7` 或 `3.7 GPA` 之類的格式。

   這是因為 LLM 會接收以提示文字形式提供的非結構化資料，並同樣傳回非結構化資料。我們需要採用結構化格式，才能知道儲存或使用這些資料時會遇到甚麼內容。

那麼，我們如何解決格式問題？透過使用函式呼叫，我們可以確保收到結構化資料。使用函式呼叫時，LLM 並不會實際呼叫或執行任何函式。相反，我們會建立一個結構，讓 LLM 依照它來產生回應。然後，我們便可根據這些結構化回應，判斷應在應用程式中執行哪個函式。

![函式流程](../../../translated_images/zh-HK/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

然後，我們可以取得函式傳回的內容，並將它傳回給 LLM。接着，LLM 會使用自然語言回應使用者的查詢。

## 函式呼叫的使用情境

函式呼叫有很多不同的使用情境，可以改進你的應用程式，例如：

- <strong>呼叫外部工具</strong>. 聊天機械人擅長回答使用者的問題。透過使用函式呼叫，聊天機械人可以根據使用者的訊息完成特定工作。例如，學生可以要求聊天機械人「傳送電郵給我的導師，說我需要在這個科目上獲得更多協助」。這可以呼叫一個函式來 `send_email(to: string, body: string)`

- **建立 API 或資料庫查詢**. 使用者可以用自然語言尋找資訊，並將其轉換為格式化的查詢或 API 要求。例如，教師可以詢問「哪些學生完成了上一份作業？」，這便可以呼叫名為 `get_completed(student_name: string, assignment: int, current_status: string)`

- <strong>建立結構化資料</strong>. 使用者可以提供一段文字或 CSV，並使用 LLM 從中提取重要資訊。例如，學生可以將一篇有關和平協議的 Wikipedia 文章轉換為 AI 閃卡。這可以透過使用名為 `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 建立你的第一個函式呼叫

建立函式呼叫的流程包括 3 個主要步驟：

1. <strong>呼叫</strong> Responses API，並提供你的函式清單 (工具) 和使用者訊息。
2. <strong>讀取</strong> 模型的回應，以執行動作，即執行函式或 API 呼叫。
3. <strong>再次</strong> 呼叫 Responses API，並提供函式的回應，以利用該資訊向使用者產生回應。

![LLM 流程](../../../translated_images/zh-HK/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 步驟 1 - 建立訊息

第一步是建立使用者訊息。你可以動態地從文字輸入欄取得值，也可以在此指定值。如果你是首次使用 Responses API，我們需要定義訊息的 `role` 和 `content` 。

可以是 `role` 可以是 `system` (建立規則), `assistant` (模型) 或 `user` (終端使用者)。就函式呼叫而言，我們會將它指定為 `user` ，並提供一個範例問題。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

指定不同角色，可以清楚地告訴 LLM 誰在說話（系統或使用者），有助建立 LLM 可據以延續的對話記錄。

### 步驟 2 - 建立函式

接着，我們會定義函式及其參數。這裏只會使用一個名為 `search_courses` 的函式，但你可以建立多個函式。

> <strong>重要</strong> ：函式會包含在傳送給 LLM 的系統訊息中，並佔用可用的 token 數量。

以下會將函式建立為項目陣列。每個項目都是採用扁平化 Responses API 格式的工具，並具有 `type`, `name`, `description` 和 `parameters`:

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

以下會詳細說明每個函式實例：

- `name` - 我們希望呼叫的函式名稱。
- `description` - 這是函式運作方式的描述。此處的描述必須具體清晰。
- `parameters` - 你希望模型在回應中產生的值和格式清單。參數陣列由多個項目組成，每個項目都具有以下屬性：
  1.  `type` - 屬性所儲存的資料類型。
  1.  `properties` - 模型在回應中會使用的特定值清單
      1. `name` - 這個鍵是模型在格式化回應中使用的屬性名稱，例如 `product`.
      1. `type` - 此屬性的資料類型，例如 `string`.
      1. `description` - 特定屬性的描述。

另外還有一個選用屬性 `required` - 完成函式呼叫所需的屬性。

### 步驟 3 - 呼叫函式

定義函式後，我們需要在呼叫 Responses API 時加入該函式。我們會透過在要求中加入 `tools` 來完成。在這個例子中 `tools=functions`.

亦可選擇設定 `tool_choice` 為 `auto`。這表示我們會讓 LLM 根據使用者訊息自行決定要呼叫哪個函式，而不是由我們指定。

以下是呼叫 `client.responses.create`的程式碼，留意我們如何設定 `tools=functions` 和 `tool_choice="auto"` ，讓 LLM 可以選擇何時呼叫我們提供的函式：

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

現在傳回的回應包含一個 `function_call` 項目，位於 `response.output` 之中，內容如下：

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

在這裏，我們可以看到函式 `search_courses` 已被呼叫，以及所使用的引數；這些資料列於 JSON 回應的 `arguments` 屬性中。

LLM 能夠從提供給 Responses API 呼叫的 `input` 參數值中提取資料，並找出符合函式引數的內容。以下重列 `messages` 的值：

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

如你所見， `student`, `Azure` 和 `beginner` 是從 `messages` 中提取，並設為函式的輸入。以這種方式使用函式，是從提示中提取資訊的好方法，同時亦可為 LLM 提供結構化內容及可重用的功能。

接下來，我們要看看如何在應用程式中使用這項功能。

## 將函式呼叫整合至應用程式

測試完 LLM 的格式化回應後，我們現在可以將其整合至應用程式。

### 管理流程

要將這項功能整合至應用程式，請按以下步驟進行：

1. 首先，呼叫 OpenAI 服務，並從回應中提取函式呼叫項目 `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 現在，我們會定義一個函式，呼叫 Microsoft Learn API 以取得課程清單：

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

   留意我們現在建立了一個實際的 Python 函式，對應至 `functions` 變數中引入的函式名稱。我們亦會實際呼叫外部 API，以取得所需資料。在這個例子中，我們會使用 Microsoft Learn API 搜尋培訓模組。

好，我們已建立 `functions` 變數和相應的 Python 函式；那麼，我們如何告訴 LLM 如何將兩者配對，令它呼叫我們的 Python 函式？

1. 要判斷是否需要呼叫 Python 函式，我們需要檢查 LLM 回應，看看當中是否有 `function_call` 項目，然後呼叫指定的函式。以下示範如何進行上述檢查：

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

   這三行程式碼會提取函式名稱和引數，並呼叫該函式：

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

1. 現在，我們會將更新後的訊息 `messages` 傳送至 LLM，這樣便能收到自然語言回應，而非採用 API JSON 格式的回應。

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

要繼續學習 Azure OpenAI Function Calling，你可以建立：

- 更多函式參數，或許可協助學習者找到更多課程。
- 建立另一個函式呼叫，向學習者收集更多資料，例如其母語
- 在函式呼叫及/或 API 呼叫未能傳回任何合適課程時，建立錯誤處理機制

提示：請參閱 [Learn API 參考文件](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) 頁面，了解可在哪裡以及如何取得這些資料。

## 做得好! 繼續探索之旅

完成本課程後，請看看我們的 [生成式 AI 學習系列](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 以繼續提升你對生成式 AI 的認識!

前往第 12 課，我們會探討如何 [為 AI 應用程式設計 UX](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->