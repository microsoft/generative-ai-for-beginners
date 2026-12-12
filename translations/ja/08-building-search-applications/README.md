# 検索アプリケーションの構築

[![生成AIと大規模言語モデルの概要](../../../translated_images/ja/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _上の画像をクリックして、このレッスンの動画を視聴してください_

LLMの用途はチャットボットやテキスト生成だけではありません。埋め込みを使用して検索アプリケーションを構築することもできます。埋め込みは、ベクトルとも呼ばれるデータの数値表現であり、データのセマンティック検索に使用できます。

このレッスンでは、教育分野のスタートアップ向けの検索アプリケーションを構築します。このスタートアップは、開発途上国の学生に無料の教育を提供する非営利団体です。学生がAIについて学ぶために利用できるYouTube動画を多数保有しています。学生が質問を入力することでYouTube動画を検索できるアプリケーションの構築を目指しています。

例えば、学生が「Jupyter Notebooksとは何ですか？」や「Azure MLとは何ですか？」と入力すると、検索アプリケーションは質問に関連するYouTube動画の一覧を返します。さらに、質問の答えがある動画内の位置へのリンクも返します。

## はじめに

このレッスンでは、以下の内容を扱います。

- セマンティック検索とキーワード検索の比較
- テキスト埋め込みとは何か
- テキスト埋め込みインデックスの作成
- テキスト埋め込みインデックスの検索

## 学習目標

このレッスンを修了すると、次のことができるようになります。

- セマンティック検索とキーワード検索の違いを説明する。
- テキスト埋め込みとは何かを説明する。
- 埋め込みを使用してデータを検索するアプリケーションを作成する。

## なぜ検索アプリケーションを構築するのか

検索アプリケーションを作成することで、埋め込みを使用してデータを検索する方法を理解できます。また、学生が情報を素早く見つけるために利用できる検索アプリケーションの構築方法も学べます。

このレッスンには、Microsoftの [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTubeチャンネルの動画の書き起こしを使った埋め込みインデックスが含まれています。AI Showは、AIと機械学習について学べるYouTubeチャンネルです。埋め込みインデックスには、2023年10月までの各YouTube動画の書き起こしの埋め込みが含まれています。このインデックスを使用して、スタートアップ向けの検索アプリケーションを構築します。検索アプリケーションは、質問の答えがある動画内の位置へのリンクを返します。これは、学生が必要な情報を素早く見つけるための優れた方法です。

以下は、「can you use rstudio with azure ml?」という質問に対するセマンティッククエリの例です。YouTubeのURLを見ると、質問の答えがある動画内の位置に移動するためのタイムスタンプが含まれていることがわかります。

![「can you use rstudio with Azure ML」という質問に対するセマンティッククエリ](../../../translated_images/ja/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## セマンティック検索とは

では、セマンティック検索とは何でしょうか。セマンティック検索は、クエリ内の単語の意味を利用して関連する結果を返す検索手法です。

セマンティック検索の例を見てみましょう。車を購入したいときに「my dream car」と検索したとします。セマンティック検索は、あなたが次のことをしているのではなく、 `dreaming` 車についてではなく、むしろ自分の次の車を購入しようとしていると理解します。 `ideal` セマンティック検索は意図を理解し、関連する結果を返します。別の方法として次の検索があります。 `keyword search` これは文字どおり車に関する夢を検索するため、関連性の低い結果が返されることがよくあります。

## テキスト埋め込みとは

[テキスト埋め込み](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) は、次の分野で使用されるテキスト表現技術です。 [自然言語処理](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst)。テキスト埋め込みは、テキストの意味を数値で表現したものです。埋め込みは、機械が理解しやすい形でデータを表現するために使用されます。テキスト埋め込みを構築するモデルは数多くありますが、このレッスンではOpenAI Embedding Modelを使用した埋め込みの生成に焦点を当てます。

例として、AI Show YouTubeチャンネルのあるエピソードの書き起こしに、次のテキストが含まれているとします。

```text
Today we are going to learn about Azure Machine Learning.
```

このテキストをOpenAI Embedding APIに渡すと、1536個の数値からなる次の埋め込み、つまりベクトルが返されます。ベクトル内の各数値は、テキストの異なる側面を表します。簡潔にするため、ベクトルの最初の10個の数値を示します。

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## 埋め込みインデックスはどのように作成されるか

このレッスンの埋め込みインデックスは、一連のPythonスクリプトを使って作成されました。スクリプトと手順は、次の [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) にあります。場所は、このレッスンの'scripts` フォルダーです。埋め込みインデックスは提供されているため、このレッスンを完了するためにこれらのスクリプトを実行する必要はありません。

スクリプトは以下の処理を行います。

1. 次の [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) プレイリストにある各YouTube動画の書き起こしをダウンロードします。
2. 次の機能を使用して、 [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)YouTube動画の書き起こしの最初の3分間から話者名の抽出を試みます。各動画の話者名は、次の名前の埋め込みインデックスに保存されます。 `embedding_index_3m.json`.
3. 次に、書き起こしのテキストを次の単位に分割します。 **3分間のテキストセグメント**. 各セグメントには、次のセグメントの約20語が重複して含まれます。これにより、セグメントの埋め込みが途中で切れるのを防ぎ、検索に適した文脈を確保します。
4. 次に、各テキストセグメントをOpenAI Chat APIに渡し、テキストを60語に要約します。要約も次の埋め込みインデックスに保存されます。 `embedding_index_3m.json`.
5. 最後に、セグメントのテキストをOpenAI Embedding APIに渡します。Embedding APIは、セグメントの意味を表す1536個の数値からなるベクトルを返します。セグメントはOpenAI Embeddingのベクトルとともに、次の埋め込みインデックスに保存されます。 `embedding_index_3m.json`.

### ベクトルデータベース

レッスンを簡単にするため、埋め込みインデックスは次の名前のJSONファイルに保存され、 `embedding_index_3m.json` Pandas DataFrameに読み込まれます。ただし、本番環境では、埋め込みインデックスは次のようなベクトルデータベースに保存します。 [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst)などがあります。

## コサイン類似度を理解する

テキスト埋め込みについて学んだので、次はテキスト埋め込みを使用してデータを検索する方法、特にコサイン類似度を使用して指定されたクエリに最も類似する埋め込みを見つける方法を学びます。

### コサイン類似度とは

コサイン類似度は2つのベクトル間の類似性を表す尺度で、次のようにも呼ばれます。 `nearest neighbor search`。コサイン類似度検索を行うには、次の処理が必要です。 _ベクトル化_ 対象は次の _クエリ_ のテキストで、OpenAI Embedding APIを使用します。次に、以下を計算します。 _コサイン類似度_ クエリベクトルと埋め込みインデックス内の各ベクトルとの間で計算します。埋め込みインデックスには、YouTube動画の書き起こしの各テキストセグメントに対応するベクトルがあることを思い出してください。最後に、結果をコサイン類似度で並べ替えます。コサイン類似度が最も高いテキストセグメントが、クエリに最も類似しています。

数学的には、コサイン類似度は多次元空間に投影された2つのベクトルのなす角のコサインを測定します。この尺度は、2つの文書が大きさの違いによってユークリッド距離では離れていても、なす角は小さく、コサイン類似度が高い場合があるため有用です。コサイン類似度の計算式について詳しくは、次を参照してください。 [コサイン類似度](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## 最初の検索アプリケーションを構築する

次に、埋め込みを使用して検索アプリケーションを構築する方法を学びます。このアプリケーションでは、学生が質問を入力して動画を検索できます。アプリケーションは質問に関連する動画の一覧を返し、質問の答えがある動画内の位置へのリンクも返します。

この解決策では Python 3.12 以降を使用してください。新しい環境には Python 3.14.11 を推奨します。以下の [ローカルセットアップガイド](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) に従い、Windows、macOS、または Linux で、このレッスンの依存関係を別の環境にインストールしてください。

## 課題 - 学生を支援する検索アプリケーションの構築

このレッスンの冒頭でスタートアップを紹介しました。今度は、学生が学習評価に向けて利用できる検索アプリケーションを構築しましょう。

この課題では、検索アプリケーションの構築に使用するAzure OpenAI Servicesを作成します。以下のAzure OpenAI Servicesを作成します。この課題を完了するにはAzureサブスクリプションが必要です。

### Azure Cloud Shellを起動する

1. 次のサイトにサインインします。 [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Azure portalの右上にあるCloud Shellアイコンを選択します。
3. 環境の種類として次を選択します。 **Bash** を環境の種類として選択します。

#### リソースグループを作成する

> この手順では、米国東部の「semantic-video-search」という名前のリソースグループを使用します。
> リソースグループの名前は変更できますが、リソースの場所を変更する場合は、
> 次を確認してください。 [モデルの提供状況の表](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Serviceリソースを作成する

Azure Cloud Shellで次のコマンドを実行して、Azure OpenAI Serviceリソースを作成します。

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### このアプリケーションで使用するエンドポイントとキーを取得する

Azure Cloud Shellで次のコマンドを実行して、Azure OpenAI Serviceリソースのエンドポイントとキーを取得します。

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI Embeddingモデルをデプロイする

Azure Cloud Shellで次のコマンドを実行して、OpenAI Embeddingモデルをデプロイします。

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## ソリューション

次の [ソリューションノートブック](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) をGitHub Codespacesで開き、Jupyter Notebookの指示に従ってください。

ノートブックを実行すると、クエリの入力を求められます。入力ボックスは次のように表示されます。

![ユーザーがクエリを入力するための入力ボックス](../../../translated_images/ja/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## お疲れさまでした! 学習を続けましょう

このレッスンを修了したら、次の [生成AI学習コレクション](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) を確認し、生成AIに関する知識をさらに深めましょう!

レッスン9に進み、次の方法を学びましょう。 [画像生成アプリケーションの構築](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->