# Metaファミリーモデルでの構築 

## はじめに 

このレッスンでは以下を取り上げます： 

- Metaファミリーの2つの主要モデル、Llama 3.1とLlama 3.2、およびコードサンプルで使用されている現在利用可能な代替モデル（Llama 3.3とLlama 4）について探る
- 各モデルのユースケースとシナリオを理解する
- 各モデルの独自の機能を示すコードサンプル 


## Metaファミリーモデルについて 

このレッスンでは、Metaファミリー、つまり「Llama Herd」の2つのモデル、Llama 3.1とLlama 3.2を見ていきます。実行可能なコード例では、現在 Microsoft Foundry Models カタログで代替モデルとして利用できる Llama 3.3 と Llama 4 を使用します。

これらのモデルは様々なバリエーションがあり、[Microsoft Foundry Modelsカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)で入手可能です。

> **注:** GitHub Models は 2026 年 7 月末に提供を終了しました。AI モデルを使ってプロトタイプを作成するために [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) を使用する方法について、詳しくはこちらをご覧ください。

> **注:** このレッスンが当初対象として書かれた特定のモデル バージョン（Llama 3.1 70B/405B Instruct、Llama 3.2 11B/90B Vision Instruct）は、Microsoft Foundry Models カタログからすでに廃止されています。以下のコード例では、Microsoft Foundry Models カタログで現在利用可能な代替モデルとして `Llama-3.3-70B-Instruct` と `Llama-4-Scout-17B-16E-Instruct` を使用しているため、現在も実行できます。

モデルのバリアント（このレッスンで当初取り上げられていたもの）: 
- Llama 3.1 - 70B Instruct（提供終了） 
- Llama 3.1 - 405B Instruct（提供終了） 
- Llama 3.2 - 11B Vision Instruct（提供終了） 
- Llama 3.2 - 90B Vision Instruct（提供終了） 

コード例で現在使用できる代替手段: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*注: 上記で説明した Llama 3 のバリアントは、歴史的な背景を示すために掲載しており、Microsoft Foundry Models ではご利用いただけなくなっています。*

## Llama 3.1 

4050億パラメーターを持つLlama 3.1はオープンソースLLMのカテゴリに属します。 

このモデルは、初期リリースのLlama 3から以下の点でアップグレードされています： 

- より大きなコンテキストウィンドウ - 8kトークンから128kトークンへ 
- 最大出力トークン数増加 - 2048から4096へ 
- トレーニングトークンの増加により多言語対応が改善 

これによりLlama 3.1は次のようなGenAIアプリケーションの複雑なユースケースに対応可能です： 
- ネイティブ関数呼び出し - LLMワークフロー外の外部ツールや関数を呼び出す機能
- RAG性能の向上 - より広いコンテキストウィンドウによる 
- 合成データ生成 - ファインチューニングなどのタスク用に効果的なデータを作成する能力 

### ネイティブ関数呼び出し 

Llama 3.1は関数やツール呼び出しをより効果的に行うようにファインチューニングされています。また、モデルがユーザープロンプトに基づいて使用すべきと識別できる2つの組み込みツールがあります。これらのツールは： 

- **Brave Search** - ウェブ検索を行い、天気など最新情報を取得可能 
- **Wolfram Alpha** - 複雑な数式計算に利用でき、自分で関数を書く必要がない 

独自のカスタムツールを作成し、LLMが呼び出せるようにすることも可能です。 

以下のコード例では： 

- 利用可能なツール（brave_search、wolfram_alpha）をシステムプロンプトで定義しています。 
- 特定の都市の天気について問い合わせるユーザープロンプトを送信。 
- LLMはBrave Searchツールの呼び出しで応答し、`<|python_tag|>brave_search.call(query="Stockholm weather")`のようになります。 

*注意: この例はツール呼び出しのみ行います。結果を取得したい場合はBrave APIページで無料アカウントを作成し、関数本体を定義する必要があります。*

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

Llama 3.1はLLMながらマルチモーダリティの欠如という制限があります。つまり、画像など異なるタイプの入力をプロンプトとして使い、応答を返すことができません。この能力はLlama 3.2の主な特徴の一つです。その他の特徴は： 

- マルチモーダリティ - テキストと画像の両方のプロンプトを評価可能 
- 小から中サイズのバリエーション (11Bと90B) - 柔軟な展開オプションを提供 
- テキストのみバリエーション (1Bと3B) - エッジ/モバイルデバイスでの展開が可能で低遅延提供 

マルチモーダルのサポートは、オープンソースモデルの世界における大きな一歩です。以下のコード例では、画像とテキストプロンプトの両方を使用して画像を分析します。Llama 3.2 90B Vision Instruct は廃止されたため、この例では現在利用可能なネイティブマルチモーダルの代替モデルである `Llama-4-Scout-17B-16E-Instruct` を使用しています。 


### マルチモーダル対応（Llama 3.2 の概念；例では `Llama-4-Scout-17B-16E-Instruct` を使用）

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

## 学びはここで終わらない、旅を続けよう

このレッスンが終わったら、[Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)でジェネレーティブAIの知識をさらにレベルアップしましょう！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->