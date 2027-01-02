# Metaファミリーモデルを使った開発 

## はじめに 

このレッスンでは、次の内容を扱います。 

- Metaファミリーの主な2つのモデル、Llama 3.1とLlama 3.2、およびコード例で使用されている現在利用可能な代替モデルを確認する (Llama 3.3とLlama 4) 
- 各モデルのユースケースと利用シナリオを理解する 
- 各モデル固有の機能を示すコード例 


## Metaファミリーのモデル 

このレッスンでは、Metaファミリー、つまり「Llama Herd」の2つのモデル、Llama 3.1とLlama 3.2を見ていきます。既存のコード例では、ホスト型のLlama 3.3とLlama 4の提供モデルを使用していますが、以下で説明する6か月の学習期間中は引き続きブロックされています。

これらのモデルにはさまざまなバリエーションがあり、次の [Microsoft Foundry Modelsカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **注記:** GitHub Modelsは2026年7月末に提供終了となりました。以下では、 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) を使ってAIモデルでプロトタイプを作成する方法を詳しく説明します。

> **ライフサイクル上の障害 (2026年12月11日確認):** 以下で使用されているホスト型の `Llama-3.3-70B-Instruct` および `Llama-4-Scout-17B-16E-Instruct` 提供モデルは **2027年2月3日**, に、 **2027年6月11日** の期限より前に提供終了となります。必要な期間に対応できるMetaの代替モデルが確認されていないため、生成時の選択肢は変更されていません。詳しくは、 [プロバイダーのライフサイクルレビュー](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)をご覧ください。これはダウンロード可能なLlamaの重みデータが提供終了になることを意味せず、また別の提供元がこのMetaのレッスンに相当する代替となることを意味するものでもありません。

ホスト型ラボのブロックを解除するには、保守担当者が、ライフサイクルが文書化された同一提供元のホスティング方法を選ぶ必要があります。承認済みのマネージドコンピューティングへのデプロイ、または別途サポートされるローカルランタイムが候補です。コードを変更する前に、Llamaライセンス、アクセラレーターまたはローカルハードウェアの要件、コスト、および以下で使用するツール呼び出しと画像入力の動作を確認してください。確認済みのスケジュールには、これらのホスト型提供モデルの代替は記載されていません。別の提供元に切り替えたり、重みデータをダウンロードすればホスト型ラボが引き続き動作すると想定したりしないでください。

Meta/Llamaのエントリは、このレビューで確認したFoundry Localカタログに掲載されていませんでした
レビュー時点で、Foundry Localの代替モデルも、動作するローカルのツール・/ビジョンラボも確認されていません。
詳しくは、 [ローカル互換性マトリックス](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

モデルのバリエーション (このレッスンで当初取り上げていた内容): 
- Llama 3.1 - 70B Instruct (提供終了) 
- Llama 3.1 - 405B Instruct (提供終了) 
- Llama 3.2 - 11B Vision Instruct (提供終了) 
- Llama 3.2 - 90B Vision Instruct (提供終了) 

コード例で使用されている現在利用可能な代替モデル： 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注：上記で説明したLlama 3のバリエーションは、歴史的な背景のために残していますが、Microsoft Foundry Modelsでは利用できなくなっています.*

## Llama 3.1 

4050億のパラメーターを持つLlama 3.1は、オープンソースLLMのカテゴリに属します。 

このモデルは、以前にリリースされたLlama 3を次の点で強化したものです。 

- より大きなコンテキストウィンドウ - 8kトークンから128kトークンへ 
- 最大出力トークン数の増加 - 2048から4096へ 
- 多言語サポートの向上 - 学習トークンの増加によるもの 

これにより、Llama 3.1は、GenAIアプリケーションの構築における次のような、より複雑なユースケースに対応できます。 
- ネイティブな関数呼び出し - LLMのワークフロー外にある外部ツールや関数を呼び出す機能
- RAG性能の向上 - コンテキストウィンドウの拡大によるもの 
- 合成データの生成 - ファインチューニングなどのタスクに有効なデータを作成する機能 

### ネイティブな関数呼び出し 

Llama 3.1は、関数やツールの呼び出しをより効果的に行えるようファインチューニングされています。また、ユーザーのプロンプトに基づき、使用が必要だとモデルが判断できる組み込みツールが2つあります。これらのツールは次のとおりです。 

- **Brave Search** - Web検索を実行して、天気などの最新情報を取得できます 
- **Wolfram Alpha** - より複雑な数学計算に使用できるため、独自の関数を記述する必要がありません。 

LLMが呼び出せる独自のカスタムツールを作成することもできます。 

以下のコード例では、 

- 利用可能なツールを定義し、 (brave_search, wolfram_alpha) システムプロンプトで指定します。 
- 特定の都市の天気について尋ねるユーザープロンプトを送信します。 
- LLMは、次のような形式でBrave Searchツールを呼び出します。 `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*注：この例ではツールを呼び出すだけです。結果を取得するには、Brave APIのページで無料アカウントを作成し、関数自体を定義する必要があります。

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

LLMであるLlama 3.1の限界の1つは、マルチモーダルではないことです。つまり、画像などさまざまな種類の入力をプロンプトとして使用し、それに応じた応答を返すことができません。この機能はLlama 3.2の主な特長の1つです。さらに、次のような特長があります。 

- マルチモーダル - テキストと画像の両方のプロンプトを評価できます 
- 小型から中型までのサイズのバリエーション (11Bと90B) - これにより、柔軟なデプロイオプションが可能になります。 
- テキスト専用のバリエーション (1Bと3B) - エッジデバイスへのデプロイが可能になり、 / モバイルデバイスでも低レイテンシーを実現します 

マルチモーダル対応は、オープンソースモデルの世界における大きな進歩です。以下のコード例では、画像を分析するために画像とテキストの両方をプロンプトとして渡します。Llama 3.2 90B Vision Instructは提供終了となったため、この例では `Llama-4-Scout-17B-16E-Instruct`を使用します。これは現在利用可能な、ネイティブのマルチモーダル対応の代替モデルです。 


### マルチモーダル対応 (Llama 3.2のコンセプト。例では `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## 学習はここで終わりではありません。引き続き学びを深めましょう

このレッスンを終えたら、ぜひ [生成AI学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) をチェックして、生成AIの知識をさらに深めてください！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->