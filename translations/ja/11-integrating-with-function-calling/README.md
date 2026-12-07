# 関数呼び出しとの統合

[![関数呼び出しとの統合](../../../translated_images/ja/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

これまでのレッスンで、かなり多くのことを学んできました。しかし、さらに改善できます。たとえば、後続の処理で応答を扱いやすくするために、応答形式をより一貫させる方法があります。また、アプリケーションをさらに充実させるために、ほかのソースからデータを追加することもできます。

この章では、前述の問題に取り組みます。

## はじめに

このレッスンでは、次の内容を扱います。

- 関数呼び出しとは何か、そのユースケースを説明する。
- Azure OpenAI を使用して関数呼び出しを作成する。
- 関数呼び出しをアプリケーションに統合する方法。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- 関数呼び出しを使用する目的を説明する。
- Azure OpenAI Service を使用して関数呼び出しを設定する。
- アプリケーションのユースケースに合わせて、効果的な関数呼び出しを設計する。

## シナリオ：関数を使ってチャットボットを改善する

このレッスンでは、教育系スタートアップ向けに、ユーザーがチャットボットを使って技術講座を探せる機能を構築します。ユーザーのスキルレベル、現在の職種、関心のあるテクノロジーに合った講座をおすすめします。

このシナリオを実現するため、次のものを組み合わせて使用します。

- `Azure OpenAI` ユーザー向けのチャット体験を作成するため。
- `Microsoft Learn Catalog API` ユーザーのリクエストに基づいて講座を探せるようにするため。
- `Function Calling` ユーザーのクエリを受け取り、API リクエストを実行する関数に送信するため。

まず、そもそもなぜ関数呼び出しを使うのかを見てみましょう。

## 関数呼び出しを使う理由

関数呼び出しが登場する前は、LLM の応答は構造化されておらず、一貫性もありませんでした。開発者は、応答のあらゆるパターンを処理できるよう、複雑な検証コードを書く必要がありました。また、ユーザーは「ストックホルムの現在の天気は？」のような質問への回答を得られませんでした。これは、モデルが学習時点までのデータにしか対応できなかったためです。

Azure OpenAI Service の関数呼び出し機能は、次の制約を解消します。

- <strong>一貫した応答形式</strong>. 応答形式をより適切に制御できれば、その応答を後続のほかのシステムに簡単に統合できます。
- <strong>外部データ</strong>. チャットの文脈で、アプリケーション内のほかのデータソースを利用できる機能です。

## シナリオを通じて問題を説明する

> 以下のシナリオを実行する場合は、 [付属のノートブック](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) を使うことをおすすめします。関数を使って解決できる問題を示すための例ですので、読むだけでもかまいません。

応答形式の問題を示す例を見てみましょう。

学生データベースを作成し、それぞれに適した講座を提案したいとします。以下に、含まれるデータがよく似た2人の学生の説明を示します。

1. Azure OpenAI リソースへの接続を作成します。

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

   以下は、Azure OpenAI への接続を設定する Python コードです。v1 エンドポイントを使用するため、設定が必要なのは `api_key` と `base_url` (ありません `api_version` 必要です).

1. 変数を使って2人の学生の説明を作成する `student_1_description` と `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   上記の学生の説明を LLM に送信して、データを解析します。このデータは後でアプリケーションで使用したり、API に送信したり、データベースに保存したりできます。

1. LLM に関心のある情報を指示する、同一のプロンプトを2つ作成しましょう。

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

   上記のプロンプトでは、情報を抽出して JSON 形式で返すよう LLM に指示しています。

1. プロンプトと Azure OpenAI への接続を設定したら、次に `client.responses.create`を使ってプロンプトを LLM に送信します。プロンプトは `input` 変数に保存し、ロールを `user`に設定します。これは、ユーザーがチャットボットにメッセージを送る状況を再現するためです。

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

これで、両方のリクエストを LLM に送信し、次のようにして応答を確認できます `openai_response1.output_text`.

1. 最後に、 `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   応答1：

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   応答2：

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   プロンプトは同じで、説明も似ていますが、 `Grades` プロパティの値の形式が異なることがわかります。たとえば、形式が `3.7` または `3.7 GPA` になる場合があります。

   この結果になるのは、LLM がプロンプトの文章という非構造化データを受け取り、非構造化データを返すためです。このデータを保存したり使用したりするときに何を想定すればよいか分かるよう、構造化された形式が必要です。

では、形式の問題をどう解決すればよいでしょうか。関数呼び出しを使えば、構造化データを受け取れます。関数呼び出しを使用しても、LLM が実際に関数を呼び出したり実行したりするわけではありません。代わりに、LLM が応答時に従うための構造を作成します。そして、その構造化された応答を使って、アプリケーションで実行する関数を判断します。

![関数のフロー](../../../translated_images/ja/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

関数から返された内容を LLM に送り返すこともできます。すると LLM は、ユーザーのクエリに自然言語で回答します。

## 関数呼び出しのユースケース

関数呼び出しを使うと、次のようにさまざまなユースケースでアプリケーションを改善できます。

- <strong>外部ツールの呼び出し</strong>. チャットボットは、ユーザーの質問に答えるのが得意です。関数呼び出しを使うと、チャットボットはユーザーのメッセージをもとに特定のタスクを実行できます。たとえば、学生がチャットボットに「この科目についてもっとサポートが必要だと担当講師にメールしてください」と頼むことができます。これにより、次の関数を呼び出せます `send_email(to: string, body: string)`

- **API クエリまたはデータベースクエリの作成**. ユーザーは、自然言語を整形されたクエリや API リクエストに変換して情報を検索できます。たとえば、教師が「最後の課題を完了した学生は誰ですか」と尋ねると、次の名前の関数を呼び出せます `get_completed(student_name: string, assignment: int, current_status: string)`

- <strong>構造化データの作成</strong>. ユーザーは、テキストや CSV のブロックから LLM を使って重要な情報を抽出できます。たとえば、学生は平和協定に関する Wikipedia の記事から AI フラッシュカードを作成できます。これは、次の関数を使って実現できます `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 最初の関数呼び出しを作成する

関数呼び出しの作成は、主に次の3つの手順で行います。

1. <strong>呼び出し</strong> 関数のリストを指定して Responses API を呼び出す (ツール) とユーザーメッセージを渡します。
2. <strong>読み取り</strong> モデルの応答を読み取り、関数や API の呼び出しなどのアクションを実行します。
3. <strong>実行</strong> 関数からの応答を含めて Responses API をもう一度呼び出し、その情報を使ってユーザーへの応答を作成します。

![LLM のフロー](../../../translated_images/ja/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ステップ1 - メッセージの作成

最初の手順では、ユーザーメッセージを作成します。テキスト入力の値を使って動的に設定することも、ここで値を割り当てることもできます。Responses API を初めて使用する場合は、メッセージの `role` と `content` を定義する必要があります。

は `role` のいずれかです。 `system` (ルールを作成する), `assistant` (モデルに指示する) または `user` (エンドユーザー)です。関数呼び出しでは、これを `user` に設定し、質問の例を指定します。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

異なるロールを割り当てることで、LLM に対して、システムとユーザーのどちらが発言しているのかが明確になります。これにより、LLM が引き継いで会話を続けられる会話履歴を作成できます。

### ステップ2 - 関数の作成

次に、関数とそのパラメーターを定義します。ここでは `search_courses` という関数を1つだけ使いますが、複数の関数を作成することもできます。

> <strong>重要</strong> ：関数は LLM へのシステムメッセージに含まれるため、利用可能なトークン数を消費します。

以下では、関数を項目の配列として作成します。各項目は、フラットな Responses API 形式のツールで、プロパティとして `type`, `name`, `description` および `parameters`:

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

以下で、各関数インスタンスについて詳しく説明します。

- `name` - 呼び出す関数の名前。
- `description` - 関数の動作の説明です。ここでは、具体的で明確に記述することが重要です。
- `parameters` - モデルに応答として生成させたい値と形式のリストです。parameters 配列は項目で構成され、各項目には次のプロパティがあります。
  1.  `type` - プロパティに格納されるデータ型。
  1.  `properties` - モデルが応答に使用する具体的な値のリスト。
      1. `name` - キーは、整形された応答でモデルが使用するプロパティ名です。たとえば、 `product`.
      1. `type` - このプロパティのデータ型です。たとえば、 `string`.
      1. `description` - 個々のプロパティの説明。

また、省略可能なプロパティ `required` もあります。関数呼び出しの完了に必要なプロパティです。

### ステップ3 - 関数呼び出しの実行

関数を定義したら、Responses API の呼び出しに含める必要があります。これを行うには、リクエストに `tools` を追加します。この場合、 `tools=functions`.

を設定することもできます。 `tool_choice` を `auto`に設定します。これは、関数をこちらで指定するのではなく、ユーザーメッセージに基づいてどの関数を呼び出すかを LLM に判断させるという意味です。

以下は、 `client.responses.create`を呼び出すコードです。 `tools=functions` と `tool_choice="auto"` を設定し、LLM が提供された関数を呼び出すタイミングを選べるようにしている点に注目してください。

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

返される応答には、 `function_call` の項目が `response.output` 次のように含まれるようになります。

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ここでは、関数 `search_courses` が呼び出されたことと、その引数が JSON 応答の `arguments` プロパティに記載されていることを確認できます。

LLM は、Responses API の呼び出しで `input` パラメーターに渡された値から情報を抽出し、関数の引数に合うデータを見つけられたということです。以下に `messages` の値を再掲します。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ご覧のように、 `student`, `Azure` と `beginner` が `messages` から抽出され、関数への入力として設定されました。このように関数を使うと、プロンプトから情報を抽出できるだけでなく、LLM に構造を与え、再利用可能な機能を実現できます。

次に、これをアプリケーションでどう使うかを見ていきましょう。

## 関数呼び出しをアプリケーションに統合する

LLM からの整形された応答をテストしたら、これをアプリケーションに統合できます。

### フローの管理

これをアプリケーションに統合するため、次の手順を実行しましょう。

1. まず、OpenAI サービスを呼び出し、応答から関数呼び出しの項目を抽出します。 `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 次に、Microsoft Learn API を呼び出して講座のリストを取得する関数を定義します。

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

   ここでは、 `functions` 変数で定義した関数名に対応する、実際の Python 関数を作成していることに注目してください。また、必要なデータを取得するために、実際の外部 API を呼び出しています。この場合は、Microsoft Learn API を使ってトレーニング モジュールを検索します。

これで、 `functions` 変数と対応する Python 関数を作成できました。Python 関数が呼び出されるよう、LLM にこの2つの対応付けをどう伝えればよいでしょうか。

1. Python 関数を呼び出す必要があるかどうかを判断するには、LLM の応答を確認し、 `function_call` 項目が含まれていれば、指定された関数を呼び出します。以下に、その確認方法を示します。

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

   この3行で、関数名と引数を抽出して呼び出します。

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   以下は、コードを実行したときの出力です。

   <strong>出力</strong>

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

1. 次に、更新したメッセージ `messages` を LLM に送信し、API の JSON 形式の応答ではなく、自然言語の応答を受け取ります。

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

   <strong>出力</strong>

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## 課題

Azure OpenAI Function Calling の学習を続けるには、次のことに取り組めます。

- 学習者がさらに多くのコースを見つけるのに役立つ、関数のパラメーターを追加する。
- 学習者の母語など、さらに多くの情報を取得する別の関数呼び出しを作成する。
- 関数呼び出しや API 呼び出しで適切なコースが返されない場合のエラー処理を作成する。

ヒント: [Learn API リファレンス ドキュメント](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ページで、このデータを利用できる場所と方法を確認してください。

## よくできました！学習を続けましょう

このレッスンを完了したら、[生成 AI 学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) を確認して、生成 AI の知識をさらに深めましょう！

レッスン 12 に進み、[AI アプリケーションの UX を設計する](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) 方法を学びましょう！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->