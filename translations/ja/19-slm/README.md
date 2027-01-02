# 生成AI初心者のための小規模言語モデル入門
生成AIは、新しいコンテンツを生成できるシステムの構築に焦点を当てた、魅力的な人工知能の分野です。生成されるコンテンツは、テキストや画像から音楽、さらには仮想環境全体にまで及びます。生成AIの最も注目すべき応用分野の一つが、言語モデルです。

## 小規模言語モデルとは？

小規模言語モデル (SLM) は、大規模言語モデルを縮小したものであり、 (LLM)のアーキテクチャ原則や技術の多くを活用しながら、計算リソースの使用量を大幅に抑えています。 

SLMは、人間らしいテキストを生成するために設計された言語モデルの一種です。GPT-4のような大規模なモデルとは異なり、SLMはよりコンパクトで効率的なため、計算リソースが限られた用途に最適です。サイズは小さくても、さまざまなタスクを実行できます。一般に、SLMはLLMを圧縮または蒸留して構築され、元のモデルの機能や言語能力をかなりの程度維持することを目指します。モデルサイズを小さくすることで全体的な複雑さが軽減され、メモリ使用量と計算要件の両面で効率が向上します。こうした最適化を施しても、SLMは幅広い自然言語処理 (NLP) タスクを実行できます。

- テキスト生成：一貫性があり、文脈に即した文や段落を作成する。
- テキスト補完：与えられたプロンプトに基づいて、文を予測し補完する。
- 翻訳：テキストをある言語から別の言語に変換する。
- 要約：長いテキストを、より短く読みやすい要約にまとめる。

ただし、大規模なモデルと比べると、性能や理解の深さが多少犠牲になる場合があります。 

## 小規模言語モデルの仕組み
SLMは大量のテキストデータを使って学習します。学習を通じて言語のパターンや構造を習得し、文法的に正しく文脈に即したテキストを生成できるようになります。学習プロセスには、次の工程があります。

- データ収集：さまざまなソースから大規模なテキストデータセットを集める。
- 前処理：学習に適した形になるよう、データをクリーニングして整理する。
- 学習：機械学習アルゴリズムを使って、テキストの理解と生成の方法をモデルに学習させる。
- ファインチューニング：特定のタスクでの性能を向上させるためにモデルを調整する。

SLMの開発は、モバイルデバイスやエッジコンピューティングプラットフォームなど、リソースに制約のある環境で展開できるモデルへの需要の高まりに応えるものです。リソース要件の大きいフルサイズのLLMは、こうした環境では実用的でない場合があります。効率性を重視することで、SLMは性能と利用しやすさのバランスを取り、さまざまな分野でより幅広く活用できるようにします。

![小規模言語モデル](../../../translated_images/ja/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 学習目標

このレッスンでは、SLMの知識を紹介し、Microsoft Phi-3と組み合わせて、テキストコンテンツ、ビジョン、MoEにおけるさまざまなシナリオを学びます。

このレッスンを終えると、次の質問に答えられるようになります。

- SLMとは何ですか？
- SLMとLLMの違いは何ですか？
- Microsoft Phi-3/3.5ファミリーとは何ですか？
- Microsoft Phi-3/3.5ファミリーを使って推論を実行するにはどうすればよいですか？

準備はいいですか？さっそく始めましょう。以下のPhi-3/3.5の比較は、引き続きこのレッスンの
学習目標です。 [Foundry Localのテキスト診断](#foundry-local-text-diagnostic)
では、別のキャッシュ済みPhiモデルを確認します。ビジョンや
混合エキスパートの演習を完了するものではありません。

## 大規模言語モデル (LLM) と小規模言語モデル (SLM)

LLMもSLMも、確率的機械学習の基本原則に基づいて構築されており、アーキテクチャ設計、学習手法、データ生成プロセス、モデル評価手法において、同様のアプローチに従っています。しかし、この2種類のモデルには、いくつかの重要な違いがあります。

## 小規模言語モデルの用途

SLMには、次のような幅広い用途があります。

- チャットボット：会話形式でユーザーとやり取りし、カスタマーサポートを提供する。
- コンテンツ作成：アイデアを生み出したり、記事全体の下書きを作成したりして、執筆者を支援する。
- 教育：学生の作文課題や外国語学習を支援する。
- アクセシビリティ：テキスト読み上げシステムなど、障害のある人向けのツールを作成する。

<strong>サイズ</strong>
  
LLMとSLMの主な違いは、モデルの規模です。ChatGPTのようなLLMは、 (GPT-4)の場合、推定1.76兆個のパラメーターを持つ一方、Mistral 7BのようなオープンソースSLMは、約70億個と大幅に少ないパラメーター数で設計されています。この差は主に、モデルのアーキテクチャと学習プロセスの違いによるものです。たとえば、ChatGPTはエンコーダー・デコーダーのフレームワークで自己注意機構を採用していますが、Mistral 7Bはスライディングウィンドウ注意機構を使用しており、デコーダーのみのモデルでより効率的な学習を可能にしています。こうしたアーキテクチャの違いは、モデルの複雑さと性能に大きな影響を及ぼします。

<strong>理解力</strong>

SLMは通常、特定の分野で性能を発揮するよう最適化されているため、高度に専門化されている一方、複数の知識分野にわたる幅広い文脈理解には限界がある場合があります。これに対し、LLMはより包括的なレベルで人間のような知能を再現することを目指します。多様で膨大なデータセットを使って学習するLLMは、さまざまな分野で優れた性能を発揮するよう設計されており、より高い汎用性と適応性を備えています。そのため、LLMは自然言語処理やプログラミングなど、幅広い下流タスクに適しています。

<strong>計算</strong>

LLMの学習と展開には多くのリソースが必要であり、大規模なGPUクラスターを含む、相当規模の計算インフラストラクチャが求められることがよくあります。たとえば、ChatGPTのようなモデルをゼロから学習させるには、数千台のGPUを長期間稼働させる必要があるかもしれません。一方、パラメーター数が少ないSLMは、計算リソースの面でより利用しやすくなっています。Mistral 7Bのようなモデルは、中程度のGPU性能を備えたローカルマシンで学習・実行できます。ただし、学習には複数のGPUを使って数時間かかります。

<strong>バイアス</strong>

バイアスはLLMで知られている問題で、主に学習データの性質に起因します。これらのモデルは、インターネット上で公開されている生データに依存することが多く、特定の集団が十分に代表されなかったり、誤って表現されたり、誤ったラベルが付けられたりする可能性があります。また、方言、地域差、文法規則の影響を受けた言語的バイアスが反映されることもあります。さらに、LLMのアーキテクチャは複雑なため、慎重なファインチューニングを行わないと、意図せずバイアスが増幅されるおそれがあります。一方、より限定されたドメイン固有のデータセットで学習されるSLMは、こうしたバイアスの影響を本質的に受けにくいものの、完全に免れているわけではありません。

<strong>推論</strong>

SLMはサイズが小さいため、推論速度に大きな利点があります。大規模な並列処理を必要とせず、ローカルハードウェア上で効率的に出力を生成できます。これに対してLLMは、サイズと複雑さゆえに、許容できる推論時間を実現するために大規模な並列計算リソースを必要とすることがよくあります。同時に利用するユーザーが増えると、特に大規模に展開した場合、LLMの応答時間はさらに遅くなります。

要するに、LLMとSLMはいずれも機械学習の基本原理に基づいていますが、モデルサイズ、必要なリソース、文脈理解、バイアスの受けやすさ、推論速度の点で大きく異なります。こうした違いは、それぞれの用途への適性に表れており、LLMはより汎用的ですが多くのリソースを必要とし、SLMは計算要件を抑えながら、特定の分野で効率性を発揮します。

***注：このレッスンでは、Microsoft Phi-3を例にSLMを紹介します。 / 3.5を例として使用します.***

## Phi-3の紹介 / Phi-3.5ファミリー

Phi-3 / 3.5ファミリーは主に、テキスト、ビジョン、エージェント (MoE) の用途を対象としています。

### Phi-3 / 3.5 Instruct

主にテキスト生成、チャットの補完、コンテンツ情報の抽出などに使われます。

**Phi-3-mini**

3.8Bの言語モデルはMicrosoft Foundryで提供され、Hugging FaceとOllamaを通じて配布されていました。Microsoftがホストする提供形態は現在終了しており、ダウンロード可能な重みとローカルランタイムについては、別途確認が必要です。Phi-3モデルは、主要なベンチマークにおいて、同等およびそれ以上のサイズの言語モデルを大幅に上回ります。 (ベンチマークの数値は以下を参照してください。数値が高いほど優れています。)。Phi-3-miniは自身の2倍のサイズのモデルを上回り、Phi-3-smallとPhi-3-mediumはGPT-3.5を含む、より大規模なモデルを上回ります。

**Phi-3-smallとmedium**

わずか7Bのパラメーター数で、Phi-3-smallはさまざまな言語、推論、コーディング、数学のベンチマークにおいてGPT-3.5Tを上回ります。

14Bのパラメーターを持つPhi-3-mediumもこの傾向を引き継ぎ、Gemini 1.0 Proを上回ります。

**Phi-3.5-mini**

Phi-3-miniのアップグレード版と考えることができます。パラメーター数は変わらないものの、複数言語への対応能力が向上しています。 (20以上の言語に対応：アラビア語、中国語、チェコ語、デンマーク語、オランダ語、英語、フィンランド語、フランス語、ドイツ語、ヘブライ語、ハンガリー語、イタリア語、日本語、韓国語、ノルウェー語、ポーランド語、ポルトガル語、ロシア語、スペイン語、スウェーデン語、タイ語、トルコ語、ウクライナ語) さらに、長いコンテキストへの対応も強化されています。

3.8Bのパラメーターを持つPhi-3.5-miniは、同サイズの言語モデルを上回り、2倍のサイズのモデルと同等の性能を発揮します。

### Phi-3 / 3.5 Vision

Phi-3/3.5のInstructモデルをPhiの理解力と考えるなら、Visionは世界を理解するための目にあたります。


**Phi-3-Vision**

わずか4.2Bのパラメーターを持つPhi-3-visionはこの傾向を引き継ぎ、一般的な視覚推論、OCR、表や図の理解タスクにおいて、Claude-3 HaikuやGemini 1.0 Pro Vなどのより大規模なモデルを上回ります。


**Phi-3.5-Vision**

Phi-3.5-VisionもPhi-3-Visionのアップグレード版で、複数の画像に対応しています。視覚機能の向上と考えることができます。画像を見るだけでなく、動画も見られるようになりました。

Phi-3.5-visionは、OCR、表やグラフの理解タスクでClaude-3.5 SonnetやGemini 1.5 Flashなどのより大規模なモデルを上回り、一般的な視覚知識の推論タスクでは同等の性能を発揮します。複数フレームの入力に対応しており、複数の入力画像を使って推論できます。


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** により、モデルははるかに少ない計算量で事前学習できます。つまり、密なモデルと同じ計算予算で、モデルやデータセットのサイズを大幅に拡大できます。特にMoEモデルは、事前学習において、密なモデルと同等の品質をより短時間で実現できるはずです。

Phi-3.5-MoEは、16個の3.8Bエキスパートモジュールで構成されています。アクティブなパラメーター数がわずか6.6BのPhi-3.5-MoEは、はるかに大規模なモデルと同程度の推論、言語理解、数学の性能を実現します。

さまざまなシナリオに応じて、Phi-3/3.5ファミリーモデルを利用できます。LLMとは異なり、Phi-3/3.5-miniやPhi-3/3.5-Visionをエッジデバイスに展開できます。


## Phi-3の使い方/3.5ファミリーモデル

Phi-3を/3.5をさまざまなシナリオで使います。次に、シナリオに応じてPhi-3/3.5を使う方法を説明します。

![phi3](../../../translated_images/ja/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### クラウドAPIを介した推論

**Microsoft Foundry Models**

> **注:** GitHub Modelsは2026年7月末に提供終了しました。 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) が直接の後継サービスです。

> **ライフサイクル上の制約 (2026年12月11日確認):** Phi-3/3.5のホスト版はMicrosoft Foundryでの提供を終了しました。ホスト版の後継であるPhi-4も提供終了日は **2027年1月17日**, であるため、コースの **2027年6月11日** の確認期限を満たしません。6か月間の代替手段としてプロビジョニングしないでください。詳細は、 [プロバイダーのライフサイクルに関するレビュー](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

以下の比較は、現在の
展開の推奨ではなく、当初の学習シナリオを示しています。ダウンロード可能な重み、ローカルランタイム、サードパーティによる
ホスティングには、それぞれ別個のライセンスとサポートポリシーが適用されます。いずれも、Microsoftがホストするサービスの
提供終了日によって認定されるものではありません。

- デモ：中国語のシナリオにおけるPhi-3-miniとPhi-3.5-miniの効果を比較

![phi3](../../../translated_images/ja/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/ja/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

クラウドでのテキスト、ビジョン、MoEの演習は、必要な学習期間にわたってサポートされるPhiの
ホスティング方法が確認されるまで実施できません。テキスト専用モデルは
ビジョンモデルの代わりにはならず、密なモデルの推論で
MoEを実証することもできません。 [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
には実装に関する背景情報がありますが、掲載例についても、上記のライフサイクルと機能の確認が
必要です。


**NVIDIA NIM**

クラウドベースのMicrosoft Foundry Modelsカタログに加えて、関連する呼び出しを完了するために [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) も利用できます。NVIDIA NIMを使ってPhi-3/3.5ファミリーのAPI呼び出しを実行できます。NVIDIA NIMは、 (NVIDIA Inference Microservices) クラウド、データセンター、ワークステーションなど、さまざまな環境で開発者がAIモデルを効率的に展開できるよう支援する、高速化された推論マイクロサービス群です。

NVIDIA NIM の主な機能をいくつかご紹介します。

- **導入の容易さ:** NIM では、1 つのコマンドで AI モデルをデプロイできるため、既存のワークフローに簡単に統合できます。
- **パフォーマンスの最適化:** TensorRT や TensorRT-LLM など、NVIDIA が事前に最適化した推論エンジンを活用し、低レイテンシと高スループットを実現します。
- **スケーラビリティ:** NIM は Kubernetes 上での自動スケーリングに対応しており、変動するワークロードを効果的に処理できます。
- **セキュリティと制御:** 組織は、自社で管理するインフラストラクチャ上に NIM マイクロサービスをセルフホストすることで、データやアプリケーションを管理できます。
- **標準 API:** NIM は業界標準の API を提供するため、チャットボットや AI アシスタントなどの AI アプリケーションを簡単に構築、統合できます。

NIM は NVIDIA AI Enterprise の一部であり、AI モデルのデプロイと運用を簡素化し、NVIDIA GPU 上で効率的に実行できるようにすることを目指しています。

- デモ：NVIDIA NIM を使用して Phi-3.5-Vision-API を呼び出す  [[このリンクをクリック](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3 の実行/3.5 をローカルで
Phi-3 や GPT-3 のようなあらゆる言語モデルにおける推論とは、受け取った入力に基づいて応答や予測を生成するプロセスを指します。Phi-3 にプロンプトや質問を入力すると、学習に使用したデータ内のパターンや関係を分析し、最も可能性が高く関連性のある応答を推定するために、学習済みのニューラルネットワークを使用します。

**Hugging Face Transformers**
Hugging Face Transformers は、自然言語処理向けに設計された強力なライブラリです (NLP) やその他の機械学習タスクにも対応しています。主なポイントをいくつかご紹介します。

1. <strong>事前学習済みモデル</strong>: テキスト分類、固有表現認識、質問応答、要約、翻訳、テキスト生成など、さまざまなタスクに利用できる事前学習済みモデルを数千種類提供しています。

2. <strong>フレームワーク間の相互運用性</strong>: このライブラリは、PyTorch、TensorFlow、JAX など、複数のディープラーニングフレームワークに対応しています。そのため、あるフレームワークでモデルを学習させ、別のフレームワークで使用できます。

3. <strong>マルチモーダル機能</strong>: NLP に加えて、Hugging Face Transformers はコンピュータービジョンのタスクにも対応しています (例：画像分類、物体検出) また、音声処理にも対応しています (例：音声認識、音声分類).

4. <strong>使いやすさ</strong>: モデルを簡単にダウンロードしてファインチューニングできる API とツールを備えており、初心者から専門家まで利用できます。

5. <strong>コミュニティとリソース</strong>: Hugging Face には活発なコミュニティがあり、利用者が使い始めてライブラリを最大限に活用できるよう、充実したドキュメント、チュートリアル、ガイドを提供しています。
[公式ドキュメント](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) または [GitHub リポジトリ](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

これは最も一般的に使われる方法ですが、GPU アクセラレーションも必要です。結局のところ、Vision や MoE などのシナリオでは多くの計算が必要となるため、量子化しない場合、CPU では非常に遅くなります。


- デモ：Transformer を使用して Phi-3.5-Instruct を呼び出す [このリンクをクリック](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- デモ：Transformer を使用して Phi-3.5-Vision を呼び出す [このリンクをクリック](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- デモ：Transformer を使用して Phi-3.5-MoE を呼び出す [このリンクをクリック](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) は、大規模言語モデルをお使いのマシン上で簡単に実行できるように設計されたプラットフォームです (LLM) をローカルで実行できます。Llama 3.1、Phi 3、Mistral、Gemma 2 など、さまざまなモデルに対応しています。モデルの重み、構成、データを単一のパッケージにまとめることでプロセスを簡素化し、利用者が独自のモデルをカスタマイズして作成しやすくします。Ollama は macOS、Linux、Windows で利用できます。クラウドサービスに頼らずに LLM を試したりデプロイしたりしたい場合に便利なツールです。Ollama は最も直接的な方法で、次のコマンドを実行するだけです。


```bash

ollama run phi3.5

```

### Foundry Local のテキスト診断

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) は
クラウドサブスクリプションやモデル API キーを使わずに、お使いのハードウェア上で推論を実行します。
初期インストール、モデルのダウンロード、実行プロバイダーのダウンロードには、
ネットワーク接続と十分なディスク容量が必要です。 <strong>実行プロバイダー</strong> とは、
CPU、GPU、NPU 上でモデルを実行するランタイムコンポーネントです。

この任意の診断では、CLI を使用して確認したのは **0.14.0** およびキャッシュ済みの CPU
バリアントです **`Phi-4-mini-instruct-generic-cpu:5`**. CLI と OpenAI SDK の両方からのリクエストで
テキストが返されました。 [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
および [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
はプレビュー版です。ドキュメントでは、予告なしに破壊的変更が行われる可能性があるとされています。
**6 か月間のサポート期間は確認されていません.** これは現時点でのテキスト
診断として扱ってください。このレッスンを完了するものでも、クラウドラボの代わりとなるものでもありません。

ランタイムをインストールするには、 [Foundry Local セットアップガイド](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
を使用してください。次の操作は、Codespaces や開発
コンテナー内ではなく、ネイティブマシン上で実行してください。CLI 0.14.0 では、既存のサーバーと選択中のモデルを確認します。

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

サーバーが実行されていない場合は、次のコマンドで起動します `foundry server start`。選択した
モデルがキャッシュされていない場合は、まずライセンス、ダウンロードサイズ、対応ハードウェアを確認してください。
ダウンロードは独立した明示的な操作です。

```shell
foundry model download phi-4-mini
```

モデルがキャッシュされたら、短いリクエストを試してみましょう。これは生成を確認するものであり、
モデルの精度やサポート期間を確認するものではありません。

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

次に、コースの Python 環境で `openai` パッケージをインストールして使用します。
リポジトリのルートから、 [Python 診断スクリプト](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

を実行します。このスクリプトは、サーバーの現在のループバックアドレスと、CLI で実際に選択されたモデル ID を読み取ります。
モデルのダウンロード、サーバーの起動、クラウド認証情報の使用は行いません。
ポートは実行ごとに変わる可能性があるため、以前のアドレスをコピーしないでください。
選択したモデルがキャッシュされていない場合や、サーバーの準備ができていない場合は、
説明を表示して終了します。

Foundry Local は `/v1/chat/completions` を使用し、ここではクラウド
`/openai/v1/responses` ではなくローカルの経路を使います。プレースホルダーキーは OpenAI
クライアントインターフェースでのみ必要であり、Azure のシークレットではありません。エンドポイントを置き換えるだけでは、コースの Responses 履歴、埋め込み、画像、ホスト型エージェント、ファインチューニングの演習を移植できません。
この診断では、コースの Responses 履歴、埋め込み、画像、ホスト型エージェント、
ファインチューニングの演習を移植できません。ローカルでのビジョン、MoE、ツール実行の演習は、
この診断では検証されていません。

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) は、クロスプラットフォームの推論・学習用機械学習アクセラレーターです。ONNX Runtime for Generative AI (GENAI) は、さまざまなプラットフォームで生成 AI モデルを効率的に実行できる強力なツールです。 

## ONNX Runtime とは？
ONNX Runtime は、機械学習モデルの高性能な推論を可能にするオープンソースプロジェクトです。Open Neural Network Exchange (ONNX) 形式のモデルに対応しています。これは機械学習モデルを表現するための標準規格です。ONNX Runtime による推論は、PyTorch や TensorFlow などのディープラーニングフレームワークのモデルや、scikit-learn、LightGBM、XGBoost などの従来型機械学習ライブラリのモデルに対応し、顧客体験の向上とコスト削減につながる高速化を実現できます。/Keras に加え、従来型機械学習ライブラリのモデルにも対応しています。ONNX Runtime はさまざまなハードウェア、ドライバー、オペレーティングシステムと互換性があり、該当する場合はハードウェアアクセラレーターを活用するとともに、グラフの最適化や変換を行うことで最適なパフォーマンスを提供します。

## 生成 AI とは？
生成 AI とは、学習データに基づいてテキスト、画像、音楽などの新しいコンテンツを生成できる AI システムを指します。GPT-3 のような言語モデルや、Stable Diffusion のような画像生成モデルがその例です。ONNX Runtime for GenAI ライブラリは、ONNX モデル向けの生成 AI ループを提供します。これには、ONNX Runtime による推論、ロジット処理、検索とサンプリング、KV キャッシュ管理が含まれます。

## ONNX Runtime for GENAI
ONNX Runtime for GENAI は、生成 AI モデルに対応するために ONNX Runtime の機能を拡張します。主な機能をいくつかご紹介します。

- **幅広いプラットフォームへの対応:** Windows、Linux、macOS、Android、iOS など、さまざまなプラットフォームで動作します。
- **モデル対応:** LLaMA、GPT-Neo、BLOOM など、多くの人気のある生成 AI モデルに対応しています。
- **パフォーマンスの最適化:** NVIDIA GPU、AMD GPU など、さまざまなハードウェアアクセラレーター向けの最適化が含まれています2。
- **使いやすさ:** アプリケーションに簡単に統合できる API を提供しており、最小限のコードでテキスト、画像、その他のコンテンツを生成できます
- ユーザーは高水準の generate() メソッドを呼び出すか、ループ内でモデルを反復実行し、1 回に 1 トークンずつ生成できます。また、必要に応じてループ内で生成パラメーターを更新することもできます。
- ONNX Runtime は greedy/beam search と TopP、TopK サンプリングにも対応しており、トークン列の生成や、反復ペナルティなどの組み込みロジット処理を行えます。また、カスタムスコアリングも簡単に追加できます。

## 始め方
ONNX Runtime for GENAI を使い始めるには、次の手順に従ってください。

### ONNX Runtime をインストールする：
```Python
pip install onnxruntime
```
### Generative AI Extensions をインストールする：
```Python
pip install onnxruntime-genai
```

### モデルを実行する：Python での簡単な例を示します。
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
### デモ：ONNX Runtime GenAI を使用して Phi-3.5-Vision を呼び出す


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

ONNX Runtime、Ollama、Foundry Local のリファレンス手法に加えて、各メーカーが提供するモデルのリファレンス手法に基づき、量子化モデルのリファレンスも実施できます。たとえば、Apple Metal を使用する Apple MLX フレームワーク、NPU を使用する Qualcomm QNN、CPU/や GPU などです。さらに詳しい情報は、 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## 詳細

Phi-3 の基礎を学びました/3.5 Family について学びましたが、SLM をさらに学ぶには、より多くの知識が必要です。答えは Phi-3 Cookbook で見つけることができます。さらに学びたい場合は、 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->