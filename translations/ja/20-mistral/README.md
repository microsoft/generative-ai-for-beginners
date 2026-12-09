# Mistralモデルを使った構築

## はじめに

このレッスンでは以下をカバーします：
- さまざまなMistralモデルの探索
- 各モデルのユースケースやシナリオの理解
- 各モデルの固有の特徴を示すコードサンプルの探索

## Mistralモデル

このレッスンでは、3つの異なるMistralモデルを探ります：
**Mistral Large**、**Mistral Small**、および **Mistral Nemo**。

Mistral Large と Mistral Small は [Microsoft Foundry モデル](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) で利用でき、従量課金制で Azure サブスクリプションに請求されます。Mistral NeMo は Foundry で提供されなくなったため、このレッスンでは API 呼び出しなしでローカル実行されるトークナイザーのみを使用します。

> **注:** GitHub Models は 2026 年 7 月末に廃止されたため、このレッスンでは Microsoft Foundry Models を使用します。AI モデルを使ってプロトタイプを作成するための [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) の利用方法について、詳しくはこちらをご覧ください。 


## Mistral Large 3
Mistral Large 3 は現在 Mistral のフラッグシップモデルであり、エンタープライズでの使用を想定して設計されています。Microsoft Foundry では、モデル ID `Mistral-Large-3` で利用できます。

> **注:** このレッスンの以前のバージョンでは、Mistral Large 2 (`Mistral-large-2407`) を使用していました。このモデルとその後継モデル `Mistral-large-2411` は Microsoft Foundry から提供終了となったため、サンプルでは現在 Mistral Large 3 を使用しています。

以前のMistral Largeバージョンと比較して、このモデルは提供します
-  より大きなコンテキストウィンドウ - 最大256kトークン
-  Apache 2.0 License の下で公開された重み、スパースな Mixture-of-Experts (MoE) アーキテクチャを採用
-  優れた多言語性能 - 対応言語: 英語、フランス語、ドイツ語、スペイン語、イタリア語、ポルトガル語、オランダ語、ロシア語、中国語、日本語、韓国語、アラビア語、ヒンディー語。

これらの特徴により、Mistral Largeは以下に優れています：
- *Retrieval Augmented Generation (RAG)* - より大きなコンテキストウィンドウのため
- <em>関数呼び出し</em> - このモデルはネイティブの関数呼び出しをサポートし、外部ツールやAPIとの統合が可能です。これらの呼び出しは並列または順次行うことができます。
- <em>コード生成</em> - Python、Java、TypeScript、C++の生成に優れています。

### Mistral Large 3 を使用した RAG の例 

この例では、テキストドキュメントに対してRAGパターンを実行するためにMistral Large 3を使用しています。質問は韓国語で書かれており、著者が大学入学前に行っていた活動について尋ねています。 

Cohere Embed v4 モデル (`embed-v-4-0`) を使用して、テキスト文書と質問の埋め込みを作成します。このサンプルでは、ベクトルストアとして faiss Python パッケージを使用します。 

サンプルは、`openai` Python パッケージ（`pip install openai`）を使用して、Foundry リソースの OpenAI 互換 `/openai/v1/` エンドポイント経由で Microsoft Foundry Models を呼び出します。 

Mistralモデルに送られるプロンプトには質問と、質問に類似した取得済みチャンクの両方が含まれています。モデルはそれらをもとに自然言語で応答を生成します。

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Mistral SmallはMistralファミリーの中でもプレミアム／エンタープライズカテゴリーに属する別のモデルです。名前が示す通り、小型の言語モデル（SLM）です。Mistral Smallを使う利点は：
- Mistral LargeやNeMoのようなMistralの大規模言語モデルに比べてコスト削減 - 価格が約80%ダウン
- 低遅延 - Mistralの大規模言語モデルより高速な応答
- 柔軟性 - 必要なリソースの制限が少なく、異なる環境に展開可能


Mistral Smallは以下に最適です：
- 要約、感情分析、翻訳といったテキストベースのタスク
- コスト効率の良さから頻繁にリクエストがあるアプリケーション
- レビューやコード提案など低遅延を要するコード関連タスク

> **注:** 元の `Mistral-small` モデルは Microsoft Foundry で廃止されました。サンプルでは `mistral-small-2503` (Mistral Small 3.1) を使用しています。モデルは順次廃止されるため、[Foundry モデルの廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)を確認し、このモデルが廃止されている場合は、Foundry カタログで利用可能な最新の Mistral Small を使用してください。

## Mistral SmallとMistral Largeの比較

Mistral SmallとLargeの遅延差を示すため、以下のセルを実行してください。

応答時間に3〜5秒の差が見られるはずです。同じプロンプトに対する応答の長さやスタイルの違いにも注目してください。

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

Mistral NeMoはApache 2.0ライセンスの下で公開されたオープンモデルです。 

以前のオープンソースLLMであるMistral 7Bのアップグレード版と見なされています。

NeMoモデルのその他の特徴は：

- <em>より効率的なトークナイゼーション</em>：このモデルはより一般的なtiktokenではなくTekkenトークナイザーを使用しています。これにより、より多くの言語やコードでの性能が向上します。

- <em>ファインチューニング</em>：ベースモデルはファインチューニング可能です。これにより、ファインチューニングが必要なユースケースへの柔軟性が高まります。

- <em>ネイティブ関数呼び出し</em> - Mistral Largeと同様にこのモデルは関数呼び出しのトレーニングがされています。これはオープンソースモデルとしては初期の例のひとつとしてユニークです。


### トークナイザーの比較

このサンプルでは、Mistral NeMoがMistral Largeと比べてどのようにトークナイゼーションを処理するかを見ていきます。

どちらのサンプルも同じプロンプトを使用しています。Mistral NeMo では Tekken トークナイザーが導入されました。これは、以前の Mistral Large のバージョンで使用されていた旧 SentencePiece トークナイザーよりも少ないトークン数で処理できます。Mistral Large 3 も現在 Tekken を使用しているため、どちらのサンプルでも同じトークン数が返されるはずです。 

> **注:** Mistral NeMo は Microsoft Foundry モデル カタログで提供されなくなりました。以下のトークナイザーのサンプルは、各モデルのトークナイザー ファイルを Hugging Face からダウンロードする `mistral-common` パッケージを使用してローカルで実行されるため、モデルのデプロイや API キーは必要ありません。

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

## 学習はここで終わりません、旅を続けましょう

このレッスンを終えたら、[Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) をチェックして、ジェネレーティブAIの知識をさらに深めましょう！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->