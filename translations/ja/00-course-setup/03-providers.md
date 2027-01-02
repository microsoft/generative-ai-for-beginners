# LLM プロバイダーの選択と設定 🔑

課題 <strong>も</strong> 1つ以上の大規模言語モデルとの連携を設定できます (LLM) OpenAI、Azure、Hugging Face などの対応サービスプロバイダーを通じたデプロイ。これらのプロバイダーは、 _ホスト型エンドポイント_ (API) を提供しており、適切な認証情報があればプログラムからアクセスできます (API キーまたはトークン)。このコースでは、次のプロバイダーを取り上げます。

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 主要な GPT シリーズを含む多様なモデルを提供。
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) エンタープライズ対応を重視した OpenAI モデル向け
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI、Meta、Mistral、Cohere、Microsoft などのモデル向け。エンドポイントが対応している場合、Microsoft Entra ID またはリソース API キーで認証
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) オープンソースモデルおよび推論サーバー向け
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) または [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 初回ダウンロード後、デバイス上で推論するためのもの。モデルごとに別途/ランタイムの対応確認が必要

**これらの演習では、ご自身のアカウントを使用する必要があります**. 課題は任意なので、関心に応じて、プロバイダーを1つ、すべて、またはどれも設定しないことを選べます。登録に関する参考情報は次のとおりです。

| 登録 | 費用 | API キー | プレイグラウンド | コメント |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [料金](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [プロジェクトベース](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ノーコード、ウェブ](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 複数のモデルを利用可能 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [料金](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK クイックスタート](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio クイックスタート](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [事前にアクセス申請が必要](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [料金](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [プロジェクトの設定](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry プレイグラウンド](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure サブスクリプションが必要。モデルの/ツール料金、トライアルの利用資格、クォータを確認 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [料金](https://huggingface.co/pricing) | [アクセストークン](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat で利用できるモデルは限られています](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | デバイス上で実行。ハードウェアと/ストレージが必要 | 不要 | [ローカル CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | プレビュー版。ダウンロード後はオフライン推論が可能。クラウド API と同等ではありません |
| | | | | |

以下の手順に従って、このリポジトリを異なるプロバイダーで使用できるよう _設定_ してください。特定のプロバイダーが必要な課題は、ファイル名に次のいずれかのタグが含まれます。

- `aoai` - Azure OpenAI エンドポイントとキーが必要
- `oai` - OpenAI エンドポイントとキーが必要
- `hf` - Hugging Face トークンが必要
- `githubmodels` - 以前のファイル名プレフィックス。このサンプルでは Microsoft Foundry Models を使用します。ほとんどはキーが必要ですが、単独の Lesson 06 Python レシピスクリプトは Entra ID にも対応しています。

プロバイダーは1つ、なし、またはすべてを設定できます。関連する課題は、認証情報がない場合にエラーになるだけです。

## モデルのライフサイクル確認

デプロイする前に、選択したモデルが必要な期間にわたって利用可能かどうかを確認してください。 <strong>非推奨化</strong> は、既存のデプロイが引き続き動作していても、新しい学習者がモデルをデプロイできなくなることがあります。一方、 <strong>提供終了</strong> になると推論できなくなります。この確認は、学習期間の終了日である **2026年12月11日** から **2027年6月11日**.

までとして、2026年12月11日に行いました。以下の選択肢は、現在公開されている情報に基づくもので、プロバイダーが新たな発表を行わないことを保証するものではありません。Azure と OpenAI 直接利用ではスケジュールが異なります。モデル名だけに頼らず、正確なモデル <strong>バージョン</strong>, ホスティングサービス、リージョン、デプロイの種類 (（Azure がモデルを提供し、料金を請求する方法）)を確認してください。

| サンプルのパス | 選択肢または既知の制限 | 確認結果 |
| --- | --- | --- |
| Azure/Foundry のテキスト、Responses API | `gpt-6-luna`、バージョン `2026-09-22` | **通常ポリシーのライフサイクル期間をサポート。限定的な実機テキスト確認に合格.** 検証済みの一般提供（GA）開始日は **2026年9月22日** で、Azure の12か月ポリシーに基づく **非推奨化の境界日は2027年9月22日**. これとは別に、予定されている提供終了日は **2028年3月11日**, で、スケジュールと Models API で確認済みです。どちらも確認基準日より後ですが、ライフサイクルの日付だけでラボ全体が検証されたことにはなりません。以下のスモークチェックの範囲を参照してください。 |
| 温度パラメーターの演習、Lesson 04/06 | `gpt-6-luna` から Chat Completions 経由 | 設定 `reasoning_effort="none"` を使用 `max_completion_tokens`。サンプリング制御は演習の一部です。これはすべての推論モデルに一律に適用される規則ではありません。 |
| OpenAI 直接利用のテキスト、Responses API | `gpt-6-luna` | 確認したスケジュールでは稼働中で、終了の発表はありません。ただし、これだけでは **6か月間非推奨化されないことを証明できません**. OpenAI 直接利用 `gpt-5-mini` は **2026年12月11日**, に提供終了します。Azure のスケジュールとは異なります。 |
| Lesson 20 を含む Azure の埋め込み | `text-embedding-3-small`、バージョン `1` | 現在 GA。予定されている提供終了日は **2028年2月9日** であり、利用資格のあるサブスクリプションがデプロイした場合の推論期間をサポートします。 **学習期間を通して新規サブスクリプションから利用できるかどうかは未確認です.** 提供終了日の延長によって、新規顧客のアクセス期間が延びるわけではありません。ドキュメントとクエリには、1つのデプロイと同じ次元数を使用してください。モデルを変更する場合は、保存済みのベクトルとインデックスをすべて再構築してください。 |
| 画像生成、Lesson 09 | Python/TypeScript： `gpt-image-2.5-flare` v1 Images API 経由 | **厳格なライフサイクル期間の要件を満たさないため不可。オフラインでの移行のみ可能.** Azure のスケジュールにはバージョン `2026-09-09` と提供終了日 **2027年9月9日**, が記載されていますが、API リファレンスにはスナップショット `2026-09-08`と記載されており、これらは同じものではありません。確認したリソースのリージョン別カタログに Flare の項目はありませんでした。OpenAI 直接利用ではスナップショット `gpt-image-2.5-flare-2026-09-08` が記載されており、提供終了の発表はありませんが、画像モデルの提供終了通知期間は最低3か月です。.NET SDK の経路は未検証です。 |
| SFT トレーニング、Lesson 18 | 既存の `gpt-4.1-mini` 演習 | **不可.** OpenAI 直接利用のセルフサービスによるファインチューニングは **2026年12月15日**. に終了します。Azure では、トレーニングの提供終了は **2027年4月14日** (より前には行わない) とされ、ファインチューニング済みデプロイの提供終了は **2027年10月14日**; です。これらは別々の保証です。推論専用モデルは SFT の代替にはなりません。 |
| Mistral による生成、Lesson 20 | 既存の Mistral Small/および Large の演習 | **不可.** `mistral-small-2503` は非推奨化され、提供終了日は **2027年2月15日**. `Mistral-Large-3` です。こちらはプレビュー版で、公開された提供終了日はありません。提案されている Small の代替モデルはマネージドコンピューティングを使用しており、確実なドロップイン代替ではありません。 |
| Meta のホスト型推論、Lesson 21 | 既存の Llama 3.3/4 のオファー | **不可.** これらのホスト型オファーは **2027年2月3日**. に提供終了します。Meta を別の提供元に置き換えると、レッスンの目的が変わります。 |
| その他のホスト型カタログの例 | Phi-4 ファミリー、Cohere v3 の埋め込み | **この期間の代替にはなりません.** ホスト型 Phi-4 のオファーは **2027年1月17日**; に提供終了します。Cohere v3 の埋め込みオファーは **2027年2月15日**. に提供終了します。これらの日付は、ローカルにダウンロードした重みには適用されません。 |
| ダウンロード済みモデル/およびトークナイザーのファイル、Lesson 19 と Lesson 20 のローカル部分/21 | ローカルの重みとトークナイザーファイル | ホスト型オファーの提供終了によって、これらのダウンロードが <strong>終了する</strong> わけではありません。ライセンス、ハードウェア、ローカルランタイムは別途確認してください。ダウンロードを継続できることは、ここでは保証されていません。 |
| Foundry Local、Lesson 19 の診断 | CLI `0.14.0`、キャッシュ済み `Phi-4-mini-instruct-generic-cpu:5` | CLI と OpenAI SDK によるテキストリクエストで、空でない応答が返されました。 **6か月のサポート承認は引き続き得られていません:** CLI/REST API はプレビュー版であり、ドキュメントでは予告なく重大な変更が行われる可能性が認められています。これは現在のテキスト処理経路を示す証拠であり、ライフサイクルの保証でも、レッスン全体の検証でもありません。 |

比較として、Azure の `gpt-5-mini` バージョン `2025-08-07` は現在 GA で、
推論の予定提供終了日は **2027年7月13日**. です。この日付は確認基準日より後ですが、
新規顧客向けの非推奨化がいつ始まるかは示していません。OpenAI 直接利用では、
の非推奨化を発表し、 `gpt-5-mini` / `gpt-5-mini-2025-08-07` 2026年6月11日 <strong>に</strong>
2026年12月11日 **の提供終了を記載しています。**. 一方のスケジュールを他方に当てはめることはできません。OpenAI の現行の汎用モデルでは、最低6か月の
提供終了通知期間が定められていますが、安全性や
コンプライアンス上の例外があります。これは、非推奨化が発表されないという/保証ではありません。
最初の読み取り専用確認では、モデルのデプロイは見つかりませんでした。別途承認を得た後、

一時的な
**Azure** デプロイを使用した限定的な実機確認で、テキストリクエスト7件と埋め込みリクエスト4件が成功しました。
スモークチェック `gpt-6-luna` は、選択した挙動を対象とする短期間の小規模テストであり、レッスン全体の実行ではありません。テスト後、一時デプロイは両方とも削除しました。 `text-embedding-3-small` これらの確認では、キーを使わない Lesson 06 のレシピ、Lesson 04 の一部の **ヘルパー、Lesson 08 の埋め込み比較、小規模なチャット** 関数 API のプローブを実施しました。
サンプル内のすべての経路、ノートブック全体、TypeScript
サンプル、またはコース全体を検証したものではありません。ノートブックのヘルパー確認では、キーによる設定セルではなく、テストランナーから提供された Entra ID クライアントを使用しました。キーが無効になっているリソースでは、別途

調整しない限り、キーを使った設定は引き続き利用できません。結果を共有する際は、実際のアカウント、リソース、エンドポイントの詳細を公開しないでください。
Azure の/提供終了スケジュール
と <strong>ライフサイクルポリシー</strong> 、および OpenAI 直接利用の
非推奨化情報
を併せて確認してください。Azure の標準ポリシーでは、非推奨化は12か月後、提供終了は18か月後に開始しますが、提供元ごとの例外があります。モデルのバージョン文字列から正確な非推奨化日を計算したり、提供終了日の延長によって新規顧客のアクセス期間も延びると想定したりしないでください。
Azure Luna については、
公式の GA 発表
によって、バージョン文字列とは独立して

2026年9月22日 [が確認できます。ポリシーの12か月を加えると、](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [2027年9月22日](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)となります。これはポリシーから算出した境界日であり、モデル固有の非推奨化日として別途公表されたものではありません。予定されている提供終了日である [2028年3月11日](https://developers.openai.com/api/docs/deprecations) は再計算せず、別の日付として扱ってください。通常ポリシーに基づく確約は、この確認における計画策定の根拠として十分ですが、リージョンの容量制限や、セキュリティ上の理由による例外的な提供終了をなくすものではありません。

Azure では、既存顧客は [サブスクリプションと正確なモデルバージョン](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) の組み合わせで定義されます。そのサブスクリプションで、以前にそのバージョンをデプロイしている必要があります。同じテナント内の新しいサブスクリプションにアクセス権が引き継がれることはありません。これは埋め込みモデルで重要です。現在利用資格のあるバージョンをデプロイすれば、予定された提供終了日まで継続利用できますが、将来の学習者が新しいサブスクリプションでいつ初めてデプロイできるかはわかりません。 <strong>デプロイを確認する</strong> 各 SKU の <strong>と</strong>. Models API **を確認してください。** ライフサイクルポリシーの API 対応表

では、 **が GA、** が非推奨だが既存顧客への提供は継続中、

• **が提供終了済みであると明確に定義されています。ステータスと日付は併せて確認してください。**: は推論の提供終了日であり、新規顧客向けの非推奨化開始日ではありません。最新のスケジュールと照合し、公表済みの日付、ポリシーに基づく境界日、未確定の日付を区別してください。 `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` リクエストを確認する `deprecationDate` Responses が [推論とサンプリングのパラメーター](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)に対応していること、および [GPT-6 の移行ガイダンス](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) を確認してください。短く、トークン数を制限したサンプルでは、小さな予算でもテキストが出力されるよう、推論を無効にしています。 `GenerallyAvailable` を `Deprecating` の代わりに使用しないでください。 `Deprecated` 小さなサンプルを試す `deprecation.inference` レッスン全体を実行する前に、ご自身のデプロイで代表的なプロンプト、関数呼び出し、埋め込み、画像出力を確認してください。ローカルでの構文チェックやモックリクエストのテストでは、サービスの利用可能性、回答品質、費用を証明できません。
• **GPT-6 Luna のモデルカード**: では、コスト効率の高い選択肢として説明されています。実際の料金とクォータは、ご利用のプロバイダーで確認してください。 [設定情報を非公開にする](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [実際のキーとエンドポイントは、無視対象に設定した](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)ファイル [にのみ記載してください。ソース、スクリーンショット、ノートブックの出力を共有する際は、プレースホルダーを使用してください。コースを実施する前にライフサイクルの日付を再確認し、プロバイダーからのお知らせを監視してください。](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)作成 `max_tokens` ファイル `max_output_tokens`.
• **（ファイル名を作成）**: ファイルを作成する [実際のキーとエンドポイントを記載するファイルは、無視対象として扱ってください。ソース、スクリーンショット、ノートブックの出力を共有するときは、プレースホルダーを使用してください。コースを実施する前にライフサイクルの日付を再確認し、プロバイダーからのお知らせを監視してください。](https://developers.openai.com/api/docs/models/gpt-6-luna) 設定を非公開にする
• **実際のキーとエンドポイントは、無視対象に設定した**: . ソース、スクリーンショット、ノートブックの出力を共有する際は、プレースホルダーを使用してください。コースを実施する前にライフサイクルの日付を再確認し、プロバイダーからのお知らせを監視してください。 `.env`ファイル

## 作成 `.env` ファイル

上記のガイダンスをすでに読み、該当するプロバイダーに登録して、必要な認証情報を取得済みであることを前提とします (API_KEY またはトークン)。Azure OpenAI の場合は、チャット補完用の GPT モデルを少なくとも 1 つデプロイした、有効な Azure OpenAI Service デプロイもあることを前提とします (エンドポイント) を用意してください。

次に、 <strong>ローカル環境変数</strong> を次のように設定します。

1. ルートフォルダーにある `.env.copy` ファイルを確認してください。内容は次のようになっています。

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. そのファイルを `.env` 以下のコマンドを使ってコピーします。このファイルは _gitignore の対象になっており_, シークレットを安全に保ちます。

   ```bash
   cp .env.copy .env
   ```

3. 値を入力します (右辺のプレースホルダーを `=`) 次のセクションの説明に従って置き換えてください。

4. (オプション) GitHub Codespaces を使用する場合は、環境変数を _Codespaces のシークレット_ としてこのリポジトリに関連付けて保存できます。その場合、ローカルの .env ファイルを設定する必要はありません。 **ただし、このオプションが利用できるのは GitHub Codespaces を使用する場合のみです.** 代わりに Docker Desktop を使用する場合は、引き続き .env ファイルを設定する必要があります。

## 入力する `.env` ファイル

変数名が何を表すのか、簡単に確認してみましょう。

| 変数  | 説明  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | これは、プロフィールで設定したユーザーアクセストークンです |
| OPENAI_API_KEY | これは、Azure OpenAI 以外のエンドポイントでサービスを使用するための認証キーです |
| OPENAI_IMAGE_MODEL | 直接 OpenAI を使うスクリプトの画像スナップショットを上書きする任意の設定です。Azure とは別に、そのライフサイクルを確認してください |
| AZURE_OPENAI_API_KEY | これは、そのサービスを使用するための認証キーです |
| AZURE_OPENAI_ENDPOINT | これは、Azure OpenAI リソースにデプロイされたエンドポイントです |
| AZURE_OPENAI_DEPLOYMENT | これは _テキスト生成_ モデルのデプロイエンドポイントです |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | これは _テキスト埋め込み_ モデルのデプロイエンドポイントです |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | これは、レッスン 09 で使用する個別の _画像生成_ デプロイ名です |
| AZURE_INFERENCE_ENDPOINT | これは、Microsoft Foundry リソースのベースエンドポイントです (例： `https://<resource-name>.services.ai.azure.com`)Microsoft Foundry Models で使用します。サンプルでは末尾に `/openai/v1/` を追加します |
| AZURE_INFERENCE_CREDENTIAL | キー認証方式の Microsoft Foundry サンプル用リソース API キーです。許可されている場合にのみ使用します |
| AZURE_INFERENCE_AUTH | この任意の切り替えを読み取るのは、単独の Lesson 06 Python サンプルのみです。 `key` (既定) または `entra`。他のノートブックやアプリには影響しません。 |
| AZURE_INFERENCE_CHAT_MODEL | 温度演習と単独の Lesson 06 レシピスクリプトで使用するデプロイ名です。 `gpt-6-luna` 推論を無効にして使用します |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Lesson 20 の埋め込み用デプロイ名です。文書とクエリには同じモデルを使用してください |
| | |

注：Azure OpenAI のデプロイ変数では、テキスト、埋め込み、画像の各モデルが分かれています。設定時は、それぞれの課題に記載されたモデルとライフサイクルのガイダンスに従ってください。テキストのデプロイでは画像を生成できません。

## Azure OpenAI の設定：ポータルから

> **注:** Azure OpenAI Service は現在、 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)の一部です。リソースとデプロイは引き続き Azure Portal に表示されますが、日常的なモデル管理（ (デプロイ、プレイグラウンド、監視) ）は、従来の単独の「Azure OpenAI Studio」ではなく、Foundry ポータルで行うようになりました。

Azure OpenAI のエンドポイントとキーの値は、 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) で確認できるので、そこから始めましょう。

1. に移動します [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. をクリックします **Keys and Endpoint** をサイドバーで選択します (左側のメニューにある).
1. をクリックします **Show Keys** —次の情報が表示されます。KEY 1、KEY 2、Endpoint。
1. KEY 1 の値を次に使用します AZURE_OPENAI_API_KEY
1. Endpoint の値を次に使用します AZURE_OPENAI_ENDPOINT

次に、デプロイした各モデル固有のエンドポイントが必要です。

1. をクリックします **Model deployments** をサイドバーで選択します (左側のメニューにある) Azure OpenAI リソースの
1. 遷移先のページで、 **Go to Microsoft Foundry portal** (または **Manage Deployments**, をクリックします。選択肢はリソースの種類によって異なります)

Microsoft Foundry ポータルに移動します。以下の説明に従って、残りの値を確認します。

## Azure OpenAI の設定：Microsoft Foundry ポータルから

1. に移動します [Microsoft Foundry ポータル](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) <strong>リソースから</strong> 上記の説明に従ってください。
1. をクリックします **Deployments** タブ (左側のサイドバーにある) 現在デプロイされているモデルを表示します。
1. 使用したいモデルがデプロイされていない場合は、 **Deploy model** を使って、 [モデルカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. からデプロイします。 _テキスト生成_ モデルが必要です。 **gpt-6-luna**, バージョンを使用し **2026-09-22**, 上記のライフサイクル確認を完了してから使用してください。
1. 必要なのは _テキスト埋め込み_ モデルです。推奨は **text-embedding-3-small**

次に、使用した _デプロイ名_ を反映するように環境変数を更新します。明示的に変更していない限り、通常はモデル名と同じです。たとえば、次のようになります。

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env ファイルを編集したら、忘れずに保存してください**. これでファイルを閉じ、ノートブックの実行手順に戻れます。

## OpenAI の設定：プロフィールから

OpenAI API キーは、 [OpenAI アカウント](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)で確認できます。アカウントをお持ちでない場合は、登録して API キーを作成できます。キーを取得したら、それを使って `OPENAI_API_KEY` 変数を `.env` ファイルに設定できます。

## Hugging Face の設定：プロフィールから

Hugging Face トークンは、プロフィールの [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)で確認できます。公開したり、他の人と共有したりしないでください。代わりに、このプロジェクト用の新しいトークンを作成し、 `.env` ファイル内の `HUGGING_FACE_API_KEY` 変数に設定してください。 _注:_ 厳密には API キーではありませんが、認証に使われるため、表記を統一する目的でこの命名規則を採用しています。

## Microsoft Foundry Models の設定：ポータルから

> **注:** Microsoft Foundry Models では、複数プロバイダーのモデルカタログを利用できます。利用は必ずしも無料ではありません。サブスクリプションの請求、モデル料金、クォータを確認してください。既存のコースサンプルでは、リソースの `/openai/v1/` エンドポイントを通じて標準の OpenAI SDK を使用します。

1. に移動し [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) を作成します (または既存の) Foundry プロジェクトを開きます。
1. を参照します [モデルカタログ](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) からデプロイします `gpt-6-luna` バージョンを `2026-09-22` サポートされているリージョンとデプロイの種類で。
1. をコピーします **リソースのベース URL** については `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`を含めず `/models` も含めないでください `/api/projects/...`.
1. キー認証方式のサンプルでは、組織でローカルキー認証が許可されている場合に限り、リソースキーを取得し/を設定します `AZURE_INFERENCE_CREDENTIAL`。キー認証が無効になっている場合は、リソースのセキュリティ設定を変更せず、以下のキー不要サンプルを使用してください。サンプルでは末尾に `/openai/v1/`を追加します。モデルごとにデプロイと互換性の確認が必要です。

### Lesson 06：キー不要のテキスト生成

この [単独のレシピサンプル](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
は **Microsoft Entra ID**, に対応しています。保存されたモデルキーの代わりに、サインイン済みの ID を使用し
ます。これにより、キーが無効化されたリソースでもレシピ演習をそのまま実行できます。他の
サンプルでは引き続き、文書化されたキーが必要です。 `githubmodels-*` この切り替えによって、それらのサンプルが
暗黙のうちに移行されることはありません。

次のような、モデルの呼び出し権限を持つ ID を使用します。 **Cognitive Services
OpenAI User** 適切なリソーススコープで付与し、
[キー不要のリクエスト例](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
に従ってください。必要に応じて `az login` でサインインし、サブスクリプションを選択します。管理者が
不足しているアクセス権に対処する必要があります。このサンプルではロール、リソース、
デプロイは作成しません。

リポジトリ内の、Git に無視される `.env`に次を設定します。

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

最初の値は認証方式を選択します。2 番目はリソースアドレスであり、
プロジェクトアドレスではありません。3 番目は <strong>既存のデプロイ名</strong>, です。これは
カタログのモデル名と異なる場合があります。 `AZURE_INFERENCE_CREDENTIAL` Entra モードでは無視されます。

ローカルセットアップガイドに記載された Lesson 06 専用の Python 環境を作成し
、リポジトリのルートから次のコマンドを実行します。

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

このサンプルでは `AzureCliCredential` と、更新可能なトークンプロバイダーを
`https://cognitiveservices.azure.com/.default` スコープに使用します。出力上限を設けた、課金対象となる
Responses リクエストを 1 回実行します。既存の許可済みキー設定を使用する場合は、キー認証方式の既定設定をそのまま使用してください。
認証方式が無効な場合は、別の ID にフォールバックせず、
明示的にエラーになります。

### Lesson 17：キー不要のエージェント設定

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) では、上記のリソースベース URL ではなく、 **プロジェクト
エンドポイントを使用します。Python 3.12 以降、**, または .NET 8 が必要です (SDK
、モデルのデプロイ、そして)を持つ Entra ID が必要です。 **Foundry User** ロール
(以前は **Azure AI User**) が必要でした。
適切なスコープです。リソースや/デプロイの作成には、追加の権限が必要です。
次の手順に従ってください [Foundry リソースのクイックスタート](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

を実行し `az login`、サブスクリプションを選択してから、Lesson 17 の
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) を `.env` そのレッスンのディレクトリにコピーします。

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

コース全体の環境に Agent Framework を追加するのではなく、そのレッスンで固定されている要件をインストールしてください。サンプルでは
Python で `AzureCliCredential` を、.NET で
`DefaultAzureCredential` を使用します。デプロイ済みアプリケーションでは、マネージド
ID を明示的に設定してください。モデル API キーや GitHub 認証情報は必要ありません。

## オフライン / ローカルプロバイダー

オンデバイス推論では、プロンプトをクラウドリソースに送信せず、コンピューター上でモデルが処理します。小規模な
言語モデルを試すのに役立ちますが、ローカルランタイムをインストールしても、コースのすべての
課題がその環境で動作するようになるわけではありません。
まずは

から始めてください [Lesson 19 のテキスト診断](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
をネイティブマシンで実行します。Foundry Local では、初回のモデルと実行プロバイダーのダウンロードにインターネット接続が必要です。
その [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
と [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
は引き続きプレビュー段階で、6 か月のサポート期間も確立されていません。

| コースの目標 | 今回のレビューにおける Foundry Local の状況 |
| --- | --- |
| 基本的なテキスト生成と簡単なプロンプト | キャッシュ済みの Phi テキスト診断は、CLI と OpenAI Chat Completions で合格。任意のプレビュー経路のみ。 |
| レッスン 04 の温度比較/06 | ローカルでの単一の応答は、比較演習でもモデル品質の検証でもありません。クラウドの GPT-6 サンプリング経路は別のままです。 |
| レッスン 07 の埋め込みと RAG/08/15/20 | ローカルでは未検証です。実際の埋め込みモデルを確認し、保存済みのベクトルをすべて再生成してください。テキスト生成への対応だけでは不十分です。 |
| 画像生成/レッスン 09 の編集 | 同等のローカル画像生成演習は検証されていません。ビジョンモデルへの画像入力は画像出力ではありません。 |
| レッスン 11 の関数ツールとホスト型エージェント/17 | ローカルでは未検証です。カタログの `supportsToolCalling` フラグがあるだけでは、ツール呼び出しが機能する証明にはなりません。今回のレビューでは、 `mistral-nemo-12b-instruct-generic-cpu:1` にはそのフラグがありましたが、リクエストに関数ツールを指定すると Foundry Local はサーバーエラーを返しました。ローカルのツールループ、ホスト型サービス、状態管理のテストはいずれも合格していません。 |
| レッスン 18 の SFT | ローカルのテキスト診断では提供されていません。推論でトレーニングを代替しないでください。 |
| レッスン 20 の Mistral 生成 | ダウンロードした `mistral-nemo-12b-instruct-generic-cpu:1` バリアント (は約 7 GB で) 、短いプロンプト 1 件とスペイン語翻訳 1 件に応答しました。関数ツールのリクエストは失敗しました。これらの確認だけでは、Large と/Small の比較や RAG 演習を保証できません。 |
| Meta ツール/レッスン 21 のビジョン | Meta の/Llama エントリーは、確認したローカルカタログにありませんでした。Foundry Local による代替手段があるとはしていません。 |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) は、Lesson 19 で説明されている別のローカル
ランタイムです。対応モデルとライフサイクルはそれぞれ個別に
確認する必要があります。Foundry のラボがブロックされた場合に、自動的に承認済みの代替手段となるわけではありません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->