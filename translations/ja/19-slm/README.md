# 初心者向け生成 AI の小規模言語モデル入門
生成 AI は、新しいコンテンツを生成できるシステムの作成に焦点を当てた、魅力的な人工知能の分野です。コンテンツは、テキストや画像から音楽、さらには仮想環境全体にまで及びます。生成 AI の最も刺激的な応用の 1 つが、言語モデルの分野です。

## 小規模言語モデルとは

小規模言語モデル (SLM) は、大規模言語モデル (LLM) の縮小版であり、LLM の多くのアーキテクチャ原則や手法を活用しながら、計算負荷を大幅に抑えています。

SLM は、人間らしいテキストを生成するために設計された言語モデルの一種です。GPT-4 などの大規模なモデルとは異なり、SLM はよりコンパクトで効率的なため、計算リソースが限られている用途に最適です。サイズは小さくても、さまざまなタスクを実行できます。通常、SLM は LLM を圧縮または蒸留して構築され、元のモデルの機能や言語能力の大部分を維持することを目指します。モデルのサイズを小さくすることで全体の複雑さが低減され、SLM はメモリ使用量と計算要件の両面でより効率的になります。こうした最適化を行っても、SLM は幅広い自然言語処理 (NLP) タスクを実行できます。

- テキスト生成: 一貫性があり、文脈に即した文や段落を作成します。
- テキスト補完: 与えられたプロンプトに基づいて文を予測し、完成させます。
- 翻訳: テキストをある言語から別の言語に変換します。
- 要約: 長いテキストを、より短く読みやすい要約にまとめます。

ただし、大規模なモデルと比べると、性能や理解の深さに多少のトレードオフがあります。

## 小規模言語モデルの仕組み
SLM は膨大な量のテキストデータを使ってトレーニングされます。トレーニング中に言語のパターンや構造を学習し、文法的に正しく、文脈に適したテキストを生成できるようになります。トレーニングのプロセスは次のとおりです。

- データ収集: さまざまなソースから大規模なテキストデータセットを集めます。
- 前処理: トレーニングに適したデータとなるよう、クリーニングして整理します。
- トレーニング: 機械学習アルゴリズムを使用して、テキストの理解と生成の方法をモデルに学習させます。
- ファインチューニング: 特定のタスクでの性能を向上させるためにモデルを調整します。

SLM の開発は、モバイルデバイスやエッジコンピューティングプラットフォームなど、リソースが限られた環境にデプロイできるモデルへのニーズの高まりに対応しています。このような環境では、リソースを大量に必要とするフルスケールの LLM は実用的でない場合があります。効率性に重点を置くことで、SLM は性能と利用しやすさのバランスを取り、さまざまな分野で幅広く活用できるようにします。

![slm](../../../translated_images/ja/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 学習目標

このレッスンでは、SLM の知識を紹介し、Microsoft Phi-3 と組み合わせながら、テキストコンテンツ、ビジョン、MoE のさまざまなシナリオについて学びます。

このレッスンを終えると、次の質問に答えられるようになります。

- SLM とは何ですか？
- SLM と LLM の違いは何ですか？
- Microsoft Phi-3/3.5 ファミリとは何ですか？
- Microsoft Phi-3/3.5 ファミリで推論を実行するにはどうすればよいですか？

準備はいいですか？始めましょう。

## 大規模言語モデル (LLM) と小規模言語モデル (SLM) の違い

LLM と SLM はどちらも、確率的機械学習の基本原則に基づいて構築されており、アーキテクチャ設計、トレーニング手法、データ生成プロセス、モデル評価手法において類似したアプローチを採用しています。ただし、この 2 種類のモデルには、いくつかの重要な違いがあります。

## 小規模言語モデルの用途

SLM には、次のような幅広い用途があります。

- チャットボット: 顧客サポートを提供し、会話形式でユーザーとやり取りします。
- コンテンツ作成: アイデアの生成や記事全体の下書き作成を通じて、ライターを支援します。
- 教育: 学生の作文課題や新しい言語の学習を支援します。
- アクセシビリティ: テキスト読み上げシステムなど、障がいのある人向けのツールを作成します。

<strong>サイズ</strong>
  
LLM と SLM の主な違いは、モデルの規模にあります。ChatGPT (GPT-4) などの LLM は、推定 1.76 兆個のパラメーターを持つ一方、Mistral 7B のようなオープンソースの SLM は、約 70 億個と大幅に少ないパラメーター数で設計されています。この差は主に、モデルのアーキテクチャとトレーニングプロセスの違いによるものです。たとえば、ChatGPT はエンコーダー・デコーダーのフレームワーク内でセルフアテンション機構を採用していますが、Mistral 7B はスライディングウィンドウアテンションを使用するため、デコーダーのみのモデルでより効率的にトレーニングできます。このアーキテクチャの違いは、モデルの複雑さと性能に大きな影響を与えます。

<strong>理解力</strong>

SLM は通常、特定の分野での性能が最適化されているため、高度に特化していますが、複数の知識分野にわたる幅広い文脈理解能力には限界がある可能性があります。一方、LLM はより包括的なレベルで人間のような知能を再現することを目指しています。膨大で多様なデータセットを使ってトレーニングされる LLM は、さまざまな分野で優れた性能を発揮するように設計されており、より高い汎用性と適応性を備えています。そのため、LLM は自然言語処理やプログラミングなど、より幅広い下流タスクに適しています。

<strong>計算</strong>

LLM のトレーニングとデプロイには多くのリソースが必要であり、大規模な GPU クラスターなど、相当な計算インフラストラクチャが求められることがよくあります。たとえば、ChatGPT のようなモデルをゼロからトレーニングするには、数千台の GPU を長期間使用する必要がある場合があります。それに対し、パラメーター数の少ない SLM は、計算リソースの面でより利用しやすくなっています。Mistral 7B のようなモデルは、中程度の GPU 性能を備えたローカルマシンでトレーニングして実行できますが、トレーニングには複数の GPU で数時間かかります。

<strong>バイアス</strong>

バイアスは LLM における既知の課題であり、主にトレーニングデータの性質に起因します。これらのモデルは、インターネット上で公開されている未加工データに依存することが多く、特定のグループが過小評価または誤って表現される、不正確なラベルが付けられる、方言や地域による違い、文法規則に影響された言語的バイアスが反映されるといった可能性があります。さらに、LLM のアーキテクチャの複雑さが意図せずバイアスを悪化させることがあり、注意深くファインチューニングしなければ気付かない場合があります。一方、より限定的で特定分野に特化したデータセットでトレーニングされる SLM は、こうしたバイアスの影響を本質的に受けにくいものの、完全に免れるわけではありません。

<strong>推論</strong>

SLM はサイズが小さいため、推論速度の面で大きな利点があり、大規模な並列処理を必要とせずに、ローカルハードウェア上で効率よく出力を生成できます。一方、LLM はサイズと複雑さゆえに、許容できる推論時間を実現するために、相当量の並列計算リソースを必要とすることがよくあります。複数のユーザーが同時に利用すると、LLM の応答時間はさらに遅くなり、特に大規模にデプロイした場合にその傾向が顕著です。

まとめると、LLM と SLM はどちらも機械学習の基本原理に基づいていますが、モデルのサイズ、リソース要件、文脈理解、バイアスの影響の受けやすさ、推論速度に大きな違いがあります。こうした違いは、それぞれのモデルが適する用途にも反映されています。LLM はより汎用的ですが多くのリソースを必要とし、SLM は計算負荷を抑えながら、特定分野でより効率的に利用できます。

***注: このレッスンでは、Microsoft Phi-3 / 3.5 を例に SLM を紹介します。***

## Phi-3 / Phi-3.5 ファミリの紹介

Phi-3 / 3.5 ファミリは、主にテキスト、ビジョン、エージェント (MoE) のアプリケーションシナリオを対象としています。

### Phi-3 / 3.5 Instruct

主に、テキスト生成、チャット補完、コンテンツ情報の抽出などに使用されます。

**Phi-3-mini**

38 億パラメーターの言語モデルは、Microsoft Foundry、Hugging Face、Ollama で利用できます。Phi-3 モデルは、主要なベンチマークで同等またはより大規模な言語モデルを大幅に上回ります (ベンチマークの数値は以下を参照。数値が高いほど優れています)。Phi-3-mini は自身の 2 倍のサイズのモデルを上回り、Phi-3-small と Phi-3-medium は GPT-3.5 を含む、さらに大規模なモデルを上回ります。

**Phi-3-small と medium**

わずか 70 億個のパラメーターで、Phi-3-small はさまざまな言語、推論、コーディング、数学のベンチマークで GPT-3.5T を上回ります。

140 億個のパラメーターを持つ Phi-3-medium は、この傾向を引き継ぎ、Gemini 1.0 Pro を上回ります。

**Phi-3.5-mini**

Phi-3-mini のアップグレード版と考えることができます。パラメーター数は変わりませんが、多言語対応能力が向上し (アラビア語、中国語、チェコ語、デンマーク語、オランダ語、英語、フィンランド語、フランス語、ドイツ語、ヘブライ語、ハンガリー語、イタリア語、日本語、韓国語、ノルウェー語、ポーランド語、ポルトガル語、ロシア語、スペイン語、スウェーデン語、タイ語、トルコ語、ウクライナ語の 20 以上の言語に対応)、長いコンテキストへの対応も強化されています。

38 億個のパラメーターを持つ Phi-3.5-mini は、同じサイズの言語モデルを上回り、自身の 2 倍のサイズのモデルに匹敵します。

### Phi-3 / 3.5 Vision

Phi-3/3.5 の Instruct モデルは Phi の理解力を表し、Vision は Phi に世界を理解するための目を与えるものと考えることができます。


**Phi-3-Vision**

わずか 42 億個のパラメーターを持つ Phi-3-vision はこの傾向を引き継ぎ、一般的な視覚的推論タスク、OCR、表や図の理解タスクで、Claude-3 Haiku や Gemini 1.0 Pro V などのより大規模なモデルを上回ります。


**Phi-3.5-Vision**

Phi-3.5-Vision も Phi-3-Vision のアップグレード版で、複数の画像に対応しています。ビジョン機能の向上と考えることができ、画像を見るだけでなく、動画も見ることができます。

Phi-3.5-vision は OCR、表やグラフの理解タスクで Claude-3.5 Sonnet や Gemini 1.5 Flash などのより大規模なモデルを上回り、一般的な視覚知識の推論タスクでは同等の性能を発揮します。複数フレームの入力に対応しており、複数の入力画像に基づいて推論できます。


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** により、モデルをはるかに少ない計算量で事前トレーニングできます。つまり、密なモデルと同じ計算予算で、モデルやデータセットのサイズを大幅に拡大できます。特に、MoE モデルは事前トレーニング中に、密なモデルと同等の品質をはるかに短時間で実現できます。

Phi-3.5-MoE は 16 個の 38 億パラメーターのエキスパートモジュールで構成されています。アクティブパラメーターがわずか 66 億個の Phi-3.5-MoE は、はるかに大規模なモデルと同程度の推論、言語理解、数学の能力を実現します。

シナリオに応じて Phi-3/3.5 ファミリのモデルを使い分けることができます。LLM とは異なり、Phi-3/3.5-mini や Phi-3/3.5-Vision をエッジデバイスにデプロイできます。


## Phi-3/3.5 ファミリのモデルの使い方

さまざまなシナリオで Phi-3/3.5 を使用します。次に、シナリオに応じた Phi-3/3.5 の使い方を見ていきます。

![phi3](../../../translated_images/ja/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### クラウド API を使用した推論

**Microsoft Foundry Models**

> **注:** GitHub Models は 2026 年 7 月末に廃止されました。[Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) が後継サービスです。

> **注:** Phi-3/3.5 ファミリ全体 (Instruct、Vision、MoE の各バリアント) は、2025-08-30 に Microsoft Foundry Models カタログから廃止されました。代わりに、そこで `Phi-4` (Instruct) または `Phi-4-mini-instruct` を使用してください。以下の Phi-3/3.5 の例は、Hugging Face、Ollama、ONNX Runtime、NVIDIA NIM では引き続き動作します。

Microsoft Foundry Models では現在、Phi-4 の後継モデルを提供しています。クラウド API の例を実行する際、廃止された Phi-3/3.5 モデルの代わりに `Phi-4` または `Phi-4-mini-instruct` を使用してください。

- デモ: 中国語のシナリオにおける Phi-3-mini と Phi-3.5-mini の効果の比較

![phi3](../../../translated_images/ja/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/ja/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

クラウドでビジョン (マルチモーダル) モデルを使用する場合は、廃止された Phi-3/3.5 Vision モデルではなく、現在利用可能な `Phi-4-multimodal-instruct` を Microsoft Foundry 経由で使用してください。テキストタスクには `Phi-4` または `Phi-4-mini-instruct` を使用してください。Phi-3.5 MoE モデルは Microsoft Foundry から廃止されたため、試してみたい場合は、このレッスンで説明する他の方法 (Hugging Face など) を使用してください。興味がある場合は、Phi Cookbook を読んで、Microsoft Foundry 経由で Phi モデルを呼び出す方法を学ぶことができます。[このリンクをクリック](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

クラウドベースの Microsoft Foundry Models カタログに加えて、[NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) を使用して関連する呼び出しを実行することもできます。NVIDIA NIM にアクセスして、Phi-3/3.5 ファミリの API 呼び出しを実行できます。NVIDIA NIM (NVIDIA Inference Microservices) は、クラウド、データセンター、ワークステーションなど、さまざまな環境で開発者が AI モデルを効率的にデプロイできるように設計された、高速化された推論マイクロサービスのセットです。

NVIDIA NIM の主な機能は次のとおりです。

- **デプロイの容易さ:** NIMでは、単一のコマンドでAIモデルをデプロイできるため、既存のワークフローに簡単に統合できます。
- **最適化されたパフォーマンス:** TensorRTやTensorRT-LLMなど、NVIDIAが事前に最適化した推論エンジンを活用して、低レイテンシと高スループットを実現します。
- **スケーラビリティ:** NIMはKubernetesでの自動スケーリングをサポートしており、変動するワークロードを効果的に処理できます。
- **セキュリティと制御:** 組織は、自社で管理するインフラストラクチャ上でNIMマイクロサービスをセルフホストすることで、データとアプリケーションを制御できます。
- **標準API:** NIMは業界標準のAPIを提供しており、チャットボットやAIアシスタントなどのAIアプリケーションを簡単に構築、統合できます。

NIMはNVIDIA AI Enterpriseの一部であり、AIモデルのデプロイと運用を簡素化し、NVIDIA GPU上で効率的に実行できるようにすることを目指しています。

- デモ: NVIDIA NIMを使用してPhi-3.5-Vision-APIを呼び出す [[このリンクをクリック](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5をローカルで実行する
Phi-3やGPT-3のような言語モデルにおける推論とは、受け取った入力に基づいて応答や予測を生成するプロセスを指します。Phi-3にプロンプトや質問を与えると、トレーニングに使用されたデータ内のパターンや関係を分析し、学習済みのニューラルネットワークを使って、最も可能性が高く関連性のある応答を推論します。

**Hugging Face Transformer**
Hugging Face Transformersは、自然言語処理（NLP）やその他の機械学習タスク向けに設計された強力なライブラリです。主なポイントは次のとおりです。

1. <strong>事前学習済みモデル</strong>: テキスト分類、固有表現認識、質問応答、要約、翻訳、テキスト生成など、さまざまなタスクに使用できる何千もの事前学習済みモデルを提供します。

2. <strong>フレームワーク間の相互運用性</strong>: このライブラリは、PyTorch、TensorFlow、JAXなど、複数のディープラーニングフレームワークをサポートしています。これにより、あるフレームワークでモデルをトレーニングし、別のフレームワークで使用できます。

3. <strong>マルチモーダル機能</strong>: NLPに加えて、Hugging Face Transformersはコンピュータービジョン（画像分類、物体検出など）や音声処理（音声認識、音声分類など）のタスクもサポートしています。

4. <strong>使いやすさ</strong>: このライブラリはモデルのダウンロードやファインチューニングを簡単に行うためのAPIとツールを提供しており、初心者にも専門家にも使いやすくなっています。

5. <strong>コミュニティとリソース</strong>: Hugging Faceには活発なコミュニティと充実したドキュメント、チュートリアル、ガイドがあり、ユーザーが使い始め、ライブラリを最大限に活用するのに役立ちます。
[公式ドキュメント](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst)または[GitHubリポジトリ](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst)を参照してください。

これは最も一般的に使用されている方法ですが、GPUアクセラレーションも必要です。結局のところ、VisionやMoEなどのシナリオでは多くの計算が必要となるため、量子化されていない場合、CPU上では非常に遅くなります。


- デモ: Transformerを使用してPhi-3.5-Instructを呼び出す [このリンクをクリック](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- デモ: Transformerを使用してPhi-3.5-Visionを呼び出す [このリンクをクリック](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- デモ: Transformerを使用してPhi-3.5-MoEを呼び出す [このリンクをクリック](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)は、マシン上で大規模言語モデル（LLM）をローカルに実行しやすくするためのプラットフォームです。Llama 3.1、Phi 3、Mistral、Gemma 2など、さまざまなモデルをサポートしています。モデルの重み、構成、データを単一のパッケージにまとめることでプロセスを簡素化し、ユーザーがモデルをカスタマイズして独自のモデルを作成しやすくします。OllamaはmacOS、Linux、Windowsで利用できます。クラウドサービスに頼らずにLLMを試したりデプロイしたりしたい場合に最適なツールです。Ollamaは最も直接的な方法で、次のコマンドを実行するだけです。


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)は、Phiなどのモデルを完全に自分のハードウェア上で実行するための、Microsoftのオフライン対応オンデバイスランタイムです。Azureサブスクリプション、APIキー、ネットワーク接続は必要ありません。利用可能な最適な実行プロバイダー（NPU、GPU、CPU）を自動的に選択し、OpenAI互換のエンドポイントを公開するため、既存の`openai`/Azure AI Inference SDKコードから、最小限の変更で利用できます。使い始めるには、[Foundry Localのドキュメント](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst)を参照してください。

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

または、SDKをPythonで直接使用します。

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst)は、クロスプラットフォームの推論・トレーニング向け機械学習アクセラレーターです。ONNX Runtime for Generative AI（GENAI）は、さまざまなプラットフォームで生成AIモデルを効率的に実行できる強力なツールです。

## ONNX Runtimeとは？
ONNX Runtimeは、機械学習モデルの高性能な推論を可能にするオープンソースプロジェクトです。機械学習モデルを表現する標準形式であるOpen Neural Network Exchange（ONNX）形式のモデルをサポートしています。ONNX Runtimeによる推論は、より高速な顧客体験と低コストを実現でき、PyTorchやTensorFlow/Kerasなどのディープラーニングフレームワークのモデルだけでなく、scikit-learn、LightGBM、XGBoostなどの従来型機械学習ライブラリのモデルもサポートします。ONNX Runtimeは、さまざまなハードウェア、ドライバー、オペレーティングシステムに対応しており、グラフの最適化や変換とともに、利用可能な場合はハードウェアアクセラレーターを活用することで最適なパフォーマンスを提供します。

## 生成AIとは？
生成AIとは、トレーニングに使用されたデータに基づいて、テキスト、画像、音楽などの新しいコンテンツを生成できるAIシステムを指します。GPT-3のような言語モデルやStable Diffusionのような画像生成モデルがその例です。ONNX Runtime for GenAIライブラリは、ONNX Runtimeによる推論、ロジット処理、検索とサンプリング、KVキャッシュ管理など、ONNXモデル向けの生成AIループを提供します。

## ONNX Runtime for GENAI
ONNX Runtime for GENAIは、ONNX Runtimeの機能を拡張し、生成AIモデルをサポートします。主な機能は次のとおりです。

- **幅広いプラットフォームのサポート:** Windows、Linux、macOS、Android、iOSなど、さまざまなプラットフォームで動作します。
- **モデルのサポート:** LLaMA、GPT-Neo、BLOOMなど、多くの人気のある生成AIモデルをサポートします。
- **パフォーマンスの最適化:** NVIDIA GPU、AMD GPUなど、さまざまなハードウェアアクセラレーター向けの最適化が含まれています。
- **使いやすさ:** アプリケーションに簡単に統合できるAPIを提供し、最小限のコードでテキスト、画像、その他のコンテンツを生成できます
- ユーザーは高水準のgenerate()メソッドを呼び出すことも、モデルをループ内で反復実行して一度に1トークンずつ生成し、必要に応じてループ内で生成パラメーターを更新することもできます。
- ONNX Runtimeは、トークン列を生成するためのgreedy/beam searchとTopP、TopKサンプリング、および反復ペナルティなどの組み込みロジット処理もサポートしています。カスタムスコアリングも簡単に追加できます。

## はじめに
ONNX Runtime for GENAIを使い始めるには、次の手順に従ってください。

### ONNX Runtimeをインストールする:
```Python
pip install onnxruntime
```
### 生成AI拡張機能をインストールする:
```Python
pip install onnxruntime-genai
```

### モデルを実行する: Pythonでの簡単な例を紹介します。
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### デモ:ONNX Runtime GenAIを使用してPhi-3.5-Visionを呼び出す


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


<strong>その他</strong>

ONNX Runtime、Ollama、Foundry Localのリファレンス方法に加えて、各メーカーが提供するモデルのリファレンス方法に基づき、量子化モデルのリファレンスを完成させることもできます。たとえば、Apple Metalを使用するApple MLXフレームワーク、NPUを使用するQualcomm QNN、CPU/GPUを使用するIntel OpenVINOなどです。[Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)で、さらに詳しい情報を確認することもできます。


## 詳細

Phi-3/3.5ファミリーの基本を学びましたが、SLMについてさらに学ぶには、より多くの知識が必要です。答えはPhi-3 Cookbookで確認できます。さらに詳しく知りたい場合は、[Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)をご覧ください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->