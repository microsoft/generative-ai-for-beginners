# Mistralモデルを使った構築 

## はじめに 

このレッスンでは、以下を扱います： 
- さまざまな Mistral モデルを見ていく 
- 各モデルのユースケースとシナリオを理解する 
- 各モデル独自の機能を示すコードサンプルを見ていく。 

## Mistral モデル 

このレッスンでは、3種類の Mistral モデルを見ていきます： 
**Mistral Large**, **Mistral Small** および **Mistral Nemo**. 

以下のホスト型 Mistral 演習は、6か月間のレビュー期間を通じて利用できるようにする前に、ライフサイクルの更新が必要です。2026年12月11日時点で確認したところ、 **2026年12月11日**, `Mistral-Large-3` はプレビュー段階で、公開された提供終了日はなく、 `mistral-small-2503` はすでに非推奨となっており、提供終了日は **2027年2月15日**. デプロイする前に、 [プロバイダーのライフサイクルレビュー](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) を確認してください。

互換性のある Mistral の代替モデルが検証されるまで、生成モデルの選択肢は変更しません。推奨する Small の代替モデルである `mistralai-mistral-small-4-119b-2603`はマネージド コンピューティングを使用します。 [マネージド コンピューティングのガイド](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) には同じ `/openai/v1/` リクエスト形式が記載されていますが、リクエストでは次を使用する必要があります： <strong>デプロイ名</strong>, カタログのモデル ID ではありません。この共通の API 形式から、この特定のモデルのサンプリング動作や、 **2027年6月11日**.

ホスト型演習を再開するには、メンテナーが承認済みの Mistral モデル/のバージョンとランタイム テンプレート、マネージド コンピューティング用アクセラレーターのクォータ、推論予算、およびそのホスティング経路のライフサイクルを裏付ける情報を用意する必要があります。マネージド コンピューティングは割り当てたアクセラレーターに対して課金され、現在のホスト型サービスとはコンテンツ フィルタリングの責任も異なります。古いモデル名を動作させるためだけにプロビジョニングしないでください。 `mistral-large-4-latest` も確認済みのスケジュールではプレビュー段階であり、文書化された6か月間の代替手段ではありません。ローカルの NeMo/Large のトークナイザー演習は別のものです。ホスト型サービスの終了によって、ダウンロード済みのトークナイザー ファイルが使えなくなるわけではありません。

Foundry Local のカタログには `mistral-nemo-12b-instruct`が含まれています。2026年12月11日に、
その CPU 版をダウンロードし、 `mistral-nemo-12b-instruct-generic-cpu:1` (約
7 GB)であることを確認して、Foundry Local CLI 0.14.0 とランタイム パッケージ 2.4.1 でテストしました。
短いプロンプトに応答し、フレーズをスペイン語に翻訳しました。モデルに関数ツールを
提示するリクエストはサーバー エラーで失敗したため、このリリースのこのバリアントでのローカル ツール呼び出しはあてにしないでください。
これらの短い確認では、Large と
Small の比較や、検索拡張生成の演習全体を検証したわけではありません。/The
[ローカル互換性マトリックス](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
では、これらの機能とライフサイクル上の制限を個別に示しています。

> **注:** GitHub Models は2026年7月末に提供終了したため、このレッスンでは Microsoft Foundry Models を使用します。AI モデルを使ったプロトタイプ作成に [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) を利用する方法について、詳しくはこちらをご覧ください。 


## Mistral Large 3
Mistral Large 3 は現在 Mistral のフラッグシップ モデルであり、エンタープライズ向けに設計されています。Microsoft Foundry では、モデル ID `Mistral-Large-3`.

> **注:** このレッスンの以前のバージョンでは Mistral Large 2 を使用していました (`Mistral-large-2407`)。このモデルと後継モデルは `Mistral-large-2411` Microsoft Foundry で提供終了したため、サンプルでは Mistral Large 3 を使用するようになりました。

以前の Mistral Large バージョンと比べて、このモデルには次の特長があります：
-  より大きなコンテキスト ウィンドウ（最大256kトークン）
-  疎な Mixture-of-Experts を採用し、Apache 2.0 ライセンスの下で公開されたオープンウェイト (MoE) アーキテクチャ
-  高い多言語性能：英語、フランス語、ドイツ語、スペイン語、イタリア語、ポルトガル語、オランダ語、ロシア語、中国語、日本語、韓国語、アラビア語、ヒンディー語に対応。

こうした特長により、Mistral Large は次の用途に優れています： 
- *検索拡張生成 (RAG)* —コンテキスト ウィンドウが大きいため
- <em>関数呼び出し</em> —このモデルはネイティブの関数呼び出しに対応しており、外部ツールや API と連携できます。呼び出しは並列にも、順番に実行する逐次方式にもできます。 
- <em>コード生成</em> —Python、Java、TypeScript、C++ のコード生成に優れています。 

### Mistral Large 3 を使った RAG の例 

この例では、Mistral Large 3 を使ってテキスト文書に対する RAG パターンを実行します。質問は韓国語で書かれており、著者が大学入学前に何をしていたかを尋ねています。 

これを使って `text-embedding-3-small` (Azure バージョン `1`) で文書と質問の両方の埋め込みを作成します。 <strong>埋め込み</strong> とは、テキストの意味を表す数値のリストです。FAISS はそれらのリストを検索して、類似する文章を見つけます。これは、ホスト型 Cohere の `embed-v-4-0` サービスに置き換わるもので、同サービスは提供終了します **2027年6月1日**, が、Mistral の生成演習には変更を加えません。

埋め込みモデルを同じ Foundry リソースにデプロイし、 `AZURE_INFERENCE_EMBEDDINGS_MODEL` にそのデプロイ名を設定します。検索セル全体を再実行して、 <strong>すべての</strong> 文書とクエリのベクトルを再生成し、インデックスを再構築してください。2つのモデルが同じ数の値を生成しても、それぞれのベクトルを相互に置き換えることはできません。この埋め込みモデルの変更によって、Mistral の生成モデルに関するライフサイクル上の問題が解決するわけではありません。

サンプルでは Microsoft Foundry Models を `openai` Python パッケージ (`pip install openai`) と、Foundry リソースの OpenAI 互換 `/openai/v1/` エンドポイントを介して呼び出します。 

Mistral モデルに送信されるプロンプトには、質問と、質問に類似する取得済みのチャンクの両方が含まれます。その後、モデルが自然言語で回答します。 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small も Mistral ファミリーのモデルの1つで、最上位の/エンタープライズ カテゴリーに属します。名前が示すとおり、このモデルは小規模言語モデルです (SLM)。Mistral Small を使用する利点は次のとおりです： 
- Mistral Large や NeMo などの Mistral LLM と比べて低コスト（価格が80%低下）
- 低レイテンシ：Mistral の LLM より応答が高速
- 柔軟性：必要なリソースの制約が少なく、さまざまな環境にデプロイ可能。 


Mistral Small は次の用途に適しています： 
- 要約、感情分析、翻訳などのテキストベースのタスク。 
- 費用対効果が高いため、頻繁にリクエストが発生するアプリケーション 
- レビューやコード提案など、低レイテンシが求められるコーディング タスク 

> **ライフサイクル上の利用不可:** `mistral-small-2503` は2026年10月9日に非推奨となり、 **2026年10月9日** 提供終了日は **2027年2月15日**. この演習のために新しいデプロイを開始しないでください。次を確認してください： [Foundry モデルの提供終了スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)。代替モデルは、この比較における Mistral の目的を維持し、API コントラクトが検証済みである必要があります。

## Mistral Small と Mistral Large の比較 

Mistral Small と Large のレイテンシの違いを示すには、以下のセルを実行します。 

応答時間に3～5秒の差が見られるはずです。同じプロンプトで、応答の長さやスタイルにも注目してください。  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo は Apache 2.0 ライセンスの下で公開されたオープンモデルです。 

Mistral の以前のオープンソース LLM である Mistral 7B をアップグレードしたモデルと見なされています。 

NeMo モデルのその他の特長は次のとおりです： 

- *より効率的なトークナイズ:* このモデルは、より一般的に使われている tiktoken ではなく Tekken トークナイザーを使用します。これにより、より多くの言語やコードで優れた性能を発揮できます。 

- *ファインチューニング:* ベースモデルはファインチューニングに利用できます。そのため、ファインチューニングが必要なユースケースにも柔軟に対応できます。 

- *関数呼び出し:* Mistral は関数呼び出しができるよう NeMo を学習させているため、モデルからコードにツールの実行を要求できます。ランタイムもツール呼び出しに対応している必要があります。今回のレビューでは、Foundry Local が NeMo の CPU バリアントによる関数ツールのリクエストを拒否したため、まずご自身の環境でテストしてください。


### トークナイザーの比較 

このサンプルでは、Mistral NeMo が Mistral Large と比べてどのようにトークナイズするかを見ていきます。 

どちらのサンプルにも同じプロンプトを使用します。Mistral NeMo では Tekken トークナイザーが導入され、以前の Mistral Large バージョンで使用されていた旧式の SentencePiece トークナイザーよりも少ないトークン数で処理できます。現在、Mistral Large 3 も Tekken を使用しているため、両方のサンプルで同じトークン数が返されるはずです。 

> **注:** Mistral NeMo は Microsoft Foundry のモデル カタログでは提供されなくなりました。以下のトークナイザーのサンプルは、各モデルのトークナイザー ファイルを Hugging Face からダウンロードする `mistral-common` パッケージを使ってローカルで実行するため、モデルのデプロイや API キーは必要ありません。

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## 学びはここで終わりません。学習を続けましょう

このレッスンを終えたら、次もご覧ください： [生成 AI 学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 生成 AI の知識をさらに高めていきましょう！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->