# 関数呼び出しとの統合

[![関数呼び出しとの統合](../../../translated_images/ja/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

これまでのレッスンで、かなり多くのことを学んできました。しかし、さらに改善できます。たとえば、応答を後続の処理で扱いやすくするために、より一貫した形式で応答を得る方法を考えられます。また、アプリケーションをさらに充実させるため、ほかのソースからデータを追加することもできます。

この章では、上記の課題に取り組みます。

## はじめに

このレッスンでは、次の内容を扱います。

- 関数呼び出しとは何か、そのユースケースを説明する。
- Azure OpenAIを使用して関数呼び出しを作成する。
- 関数呼び出しをアプリケーションに統合する方法。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- 関数呼び出しを使用する目的を説明する。
- Azure OpenAI Serviceを使用して関数呼び出しを設定する。
- アプリケーションのユースケースに適した関数呼び出しを設計する。

## シナリオ：関数を使ってチャットボットを改善する

このレッスンでは、教育系スタートアップ向けに、ユーザーがチャットボットを使って技術系コースを見つけられる機能を構築します。ユーザーのスキルレベル、現在の職務、関心のあるテクノロジーに合ったコースをおすすめします。

このシナリオを実現するため、次のものを組み合わせて使用します。

- `Azure OpenAI` ユーザーとのチャット体験を作成するため。
- `Microsoft Learn Catalog API` ユーザーのリクエストに基づいてコースを見つけられるよう支援するため。
- `Function Calling` ユーザーのクエリを受け取り、APIリクエストを行う関数に送信するため。

まず、そもそも関数呼び出しを使用する理由を見ていきましょう。

## 関数呼び出しとは

関数呼び出しが登場する以前、LLMの応答は構造化されておらず、一貫性もありませんでした。開発者は、応答のあらゆるバリエーションに対応できるよう、複雑な検証コードを書く必要がありました。また、ユーザーは「ストックホルムの現在の天気は？」のような質問への回答を得られませんでした。これは、モデルが学習データの対象期間に制限されていたためです。

Azure OpenAI Serviceの関数呼び出し機能は、次の制約を克服するためのものです。

- <strong>一貫した応答形式</strong>. 応答形式をより適切に制御できれば、後続のシステムに応答をより簡単に統合できます。
- <strong>外部データ</strong>. チャットの文脈で、アプリケーションのほかのデータソースを利用できます。

## シナリオを通じて課題を説明する

> 次のものを使用することをおすすめします： [付属のノートブック](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) 以下のシナリオを実行したい場合は、こちらをご利用ください。関数を使って解決できる課題を説明していくので、読むだけでも構いません。

応答形式の課題を示す例を見てみましょう。

生徒に適切なコースを提案できるよう、生徒のデータベースを作成するとします。以下に示す2人の生徒の説明には、非常によく似たデータが含まれています。

1. Azure OpenAIリソースへの接続を作成します。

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

   以下は、Azure OpenAIへの接続を設定するPythonコードです。v1エンドポイントを使用するため、設定する必要があるのは `api_key` と `base_url` (不要な `api_version` です).

1. 変数を使って2人の生徒の説明を作成する `student_1_description` と `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   上記の生徒の説明をLLMに送信し、データを解析してもらいます。このデータは後でアプリケーションで使用し、APIに送信したり、データベースに保存したりできます。

1. 関心のある情報をLLMに指示する、同一のプロンプトを2つ作成しましょう。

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

   上記のプロンプトは、情報を抽出し、JSON形式で応答を返すようLLMに指示しています。

1. プロンプトとAzure OpenAIへの接続を設定したら、次に `client.responses.create`を使用してプロンプトをLLMに送信します。プロンプトは `input` 変数に格納し、ロールを `user`に設定します。これは、ユーザーがチャットボットにメッセージを入力する状況を再現するためです。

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

これで両方のリクエストをLLMに送信し、次のように応答を取得して確認できます `openai_response1.output_text`.

1. 最後に、次を呼び出して応答をJSON形式に変換できます。 `json.loads`:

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

   プロンプトは同じで説明も似ていますが、 `Grades` プロパティの値の形式が異なっています。場合によっては、次の形式で返されることがあります。 `3.7` または `3.7 GPA` などです。

   この結果になるのは、LLMがプロンプトに書かれた非構造化データを受け取り、非構造化データを返すためです。このデータを保存したり使用したりする際に何が得られるかを把握できるよう、構造化された形式が必要です。

では、形式に関する課題をどう解決すればよいでしょうか。関数呼び出しを使えば、構造化データを確実に受け取れます。関数呼び出しを使用しても、LLMが実際に関数を呼び出したり実行したりするわけではありません。その代わりに、LLMが応答を作成する際に従う構造を用意します。そして、その構造化された応答を使って、アプリケーションで実行する関数を判断します。

![関数のフロー](../../../translated_images/ja/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

関数から返された内容をLLMに送り返すことができます。するとLLMは、自然言語を使ってユーザーのクエリに回答します。

## 関数呼び出しのユースケース

関数呼び出しによってアプリを改善できるユースケースは数多くあります。たとえば次のとおりです。

- <strong>外部ツールの呼び出し</strong>. チャットボットは、ユーザーの質問に回答するのが得意です。関数呼び出しを使うと、ユーザーからのメッセージをもとに、チャットボットで特定のタスクを実行できます。たとえば生徒が「この科目について、もっとサポートが必要だと担当講師にメールで伝えて」と依頼できます。これにより、次の関数呼び出しを行えます。 `send_email(to: string, body: string)`

- **APIまたはデータベースのクエリを作成する**. ユーザーは、自然言語を整形済みのクエリやAPIリクエストに変換して、情報を検索できます。たとえば教師が「最後の課題を完了した生徒は誰ですか？」と依頼すると、次の名前の関数を呼び出せます。 `get_completed(student_name: string, assignment: int, current_status: string)`

- <strong>構造化データの作成</strong>. ユーザーはテキストやCSVのまとまりを渡し、LLMを使って重要な情報を抽出できます。たとえば生徒は、平和協定に関するWikipediaの記事を、AIフラッシュカードの作成に利用できます。これは、次の関数を使用して実現できます。 `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 初めての関数呼び出しを作成する

関数呼び出しの作成は、主に次の3つのステップで行います。

1. <strong>呼び出す</strong> 関数のリストを含むResponses API (ツール) とユーザーメッセージを指定します。
2. <strong>読み取る</strong> モデルの応答に基づいて、関数やAPI呼び出しなどのアクションを実行します。
3. <strong>行う</strong> 関数からの応答を含めてResponses APIをもう一度呼び出し、その情報を使ってユーザーへの応答を作成します。

![LLMのフロー](../../../translated_images/ja/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ステップ1 - メッセージの作成

最初のステップは、ユーザーメッセージを作成することです。テキスト入力の値を使って動的に設定することも、ここで値を割り当てることもできます。Responses APIを使うのが初めての場合は、メッセージの `role` と `content` を定義する必要があります。

は `role` のいずれかです。 `system` (ルールを作成する), `assistant` (モデルに対するものか、) または `user` (エンドユーザーに対するものです。)。関数呼び出しでは、これを `user` と、質問の例に設定します。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

異なるロールを割り当てると、システムとユーザーのどちらが発言しているのかが明確になります。これにより、LLMが引き継いで会話を続けられる会話履歴を構築できます。

### ステップ2 - 関数の作成

次に、関数とそのパラメーターを定義します。ここでは `search_courses` という関数を1つだけ使用しますが、複数の関数を作成することもできます。

> <strong>重要</strong> ：関数はLLMへのシステムメッセージに含まれ、利用可能なトークン数を消費します。

以下では、関数を項目の配列として作成します。各項目は、フラットなResponses API形式のツールで、次のプロパティを持ちます。 `type`, `name`, `description` および `parameters`:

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

以下で、それぞれの関数インスタンスについて詳しく説明します。

- `name` - 呼び出す関数の名前。
- `description` - 関数の動作に関する説明です。ここでは、具体的かつ明確に記述することが重要です。
- `parameters` - モデルに応答で出力させる値と形式のリストです。parameters配列は項目で構成され、各項目は次のプロパティを持ちます。
  1.  `type` - プロパティに格納するデータ型。
  1.  `properties` - モデルが応答に使用する具体的な値のリスト。
      1. `name` - キーは、モデルが整形済みの応答で使用するプロパティの名前です。たとえば、 `product`.
      1. `type` - このプロパティのデータ型。たとえば、 `string`.
      1. `description` - 個々のプロパティに関する説明。

さらに、次の省略可能なプロパティがあります。 `required` - 関数呼び出しの完了に必須のプロパティ。

### ステップ3 - 関数呼び出しの実行

関数を定義したら、Responses APIの呼び出しに含める必要があります。そのために、リクエストに `tools` を追加します。この場合、 `tools=functions`.

を設定することもできます。 `tool_choice` は `auto`です。つまり、自分で関数を割り当てるのではなく、ユーザーメッセージに基づいてLLMに呼び出す関数を決めてもらいます。

以下は、 `client.responses.create`を呼び出すコードです。 `tools=functions` と `tool_choice="auto"` を設定し、LLMが渡された関数を呼び出すタイミングを選べるようにしている点に注目してください。

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ここで返される応答には、 `function_call` 内の `response.output` 項目が含まれており、次のようになっています。

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ここでは、関数 `search_courses` がどの引数で呼び出されたかを、JSON応答の `arguments` プロパティで確認できます。

結論として、LLMは `input` パラメーターとして渡された値から情報を抽出し、関数の引数に合うデータを見つけることができました。次に、 `messages` の値を再確認しましょう。

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ご覧のとおり、 `student`, `Azure` と `beginner` から抽出され、 `messages` に入力として設定されました。このように関数を使うと、プロンプトから情報を抽出できるだけでなく、LLMに構造を与え、再利用可能な機能を用意できます。

次に、これをアプリでどのように使うかを見ていきましょう。

## 関数呼び出しをアプリケーションに統合する

LLMからの整形済み応答をテストしたら、これをアプリケーションに統合できます。

### フローの管理

これをアプリケーションに統合するため、次の手順で進めましょう。

1. まず、OpenAIサービスを呼び出し、応答から関数呼び出し項目を抽出します。 `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 次に、Microsoft Learn APIを呼び出してコース一覧を取得する関数を定義します。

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

   ここでは、 `functions` 変数で導入した関数名に対応する実際のPython関数を作成しています。また、必要なデータを取得するため、外部APIも実際に呼び出しています。この場合は、Microsoft Learn APIを使ってトレーニングモジュールを検索します。

では、 `functions` 変数と、それに対応するPython関数を作成しました。Python関数が呼び出されるよう、これら2つをどのように対応付けるかをLLMに伝えるにはどうすればよいでしょうか。

1. Python関数を呼び出す必要があるかを確認するには、LLMの応答を調べて、 `function_call` 項目が含まれているかを確認し、指定された関数を呼び出す必要があります。以下に示すように、確認処理を実装できます。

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

   この3行で関数名と引数を抽出し、呼び出しを行います。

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

1. 次に、更新されたメッセージである `messages` をLLMに送信し、APIからのJSON形式の応答ではなく、自然言語での応答を受け取ります。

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

Azure OpenAI の関数呼び出しについてさらに学ぶために、次のことに取り組めます。

- 学習者がさらに多くのコースを見つけるのに役立つ、関数のパラメーターを追加する。
- 学習者の母語など、より多くの情報を受け取る別の関数呼び出しを作成する。
- 関数呼び出しおよび/または API 呼び出しで適切なコースが返されない場合のエラー処理を作成する。

ヒント： [Learn API のリファレンス ドキュメント](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ページで、このデータが利用できる場所と方法を確認してください。

## よくできました! 学びを続けましょう

このレッスンを完了したら、 [生成 AI 学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) も確認して、生成 AI の知識をさらに深めましょう!

レッスン 12 に進み、 [AI アプリケーションの UX を設計する方法を見ていきましょう](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->