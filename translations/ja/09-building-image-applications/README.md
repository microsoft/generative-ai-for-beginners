# 画像生成アプリケーションの構築

[![画像生成アプリケーションの構築](../../../translated_images/ja/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMはテキスト生成だけではありません。テキストの説明から画像を生成することもできます。画像というモダリティはMedTech、建築、観光、ゲーム開発、マーケティングなど幅広い分野で役立ちます。このレッスンでは最新の<strong>GPT Image</strong>モデルを見て、画像生成アプリを作成します。

## はじめに

画像生成は自然言語のプロンプトを画像に変換します。このレッスンではOpenAIの**`gpt-image`**ファミリーを扱います。これは**[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)**とOpenAIプラットフォームで利用可能な最新世代の画像モデルです。これらのモデルは旧来のDALL·Eモデル（DALL·E 2/3はレガシー）に代わります。

レッスンを通じて、架空のスタートアップである<strong>Edu4All</strong>が学習ツールを作っており、課題や学習資料のイラストを生成したいという設定で進めます。

## 学習目標

このレッスンの終わりには以下ができるようになります：

- 画像生成とは何か、その活用場面の説明。
- `gpt-image`モデルファミリーの理解と、レガシーDALL·Eモデルとの違いの把握。
- Python（およびTypeScript / .NET）で画像生成アプリを構築。
- メタプロンプトを用いた画像編集と安全ガードレールの適用。

## 画像生成とは？

画像生成モデルはテキストプロンプトから画像を生成します。最新の`gpt-image`モデルはトランスフォーマーと拡散（diffusion）技術を組み合わせて構築されており、訓練時にテキストと画像の関係を学び、与えられたプロンプトに基づきランダムノイズを段階的に「ノイズ除去」して説明に合う画像を生成します。

よく知られた画像モデルファミリーには以下があります：

- **`gpt-image`（OpenAI）** - 今回のレッスンで使う最新世代モデル。テキストから画像生成やマスクを用いた編集（インペインティング）に対応。
- **Midjourney** - 独自サービスとDiscordワークフローを持つ人気のサードパーティモデル。

> 旧OpenAI画像モデルである<strong>DALL·E 2</strong>および<strong>DALL·E 3</strong>はレガシーです。DALL·E 3は新規展開に使えず、`create_variation`機能はDALL·E 2のみ存在しました。新規アプリには`gpt-image`モデルを使ってください。

### どの`gpt-image`モデルを使うべき？

**ライフサイクルレビュー、2026年12月11日:** Python と TypeScript のサンプルでは、現在 **`gpt-image-2.5-flare`**, を使用し、以下で説明する生成および編集リクエスト形式に従っています。Flare は高速で日常使いに適した画像生成オプションです。より高価な最高設定ではなく、中品質を使用しています。この移行により、OpenAI の直接利用における `gpt-image-2` の停止を回避しますが、 **2027年6月11日までに非推奨化されないことを保証するものではありません**. Azure と OpenAI の直接利用では、スケジュールが異なります。

| モデル | 備考 |
| --- | --- |
| **`gpt-image-2.5-flare`** | 新しいサンプルの選択肢。Azureの一般的なスケジュールでは、バージョン `2026-09-09`、GA、2027年9月9日に廃止予定と記載されています。Images APIのリファレンスにはスナップショット `2026-09-08`。これらの日付を同じものとして扱わず、正確なデプロイバージョンとSKUを確認してください。Direct OpenAIではスナップショット `gpt-image-2.5-flare-2026-09-08`で、確認したスケジュールには提供終了の発表はありません。ただし、6か月間の保証ではありません。 |
| `gpt-image-2` | 以前のサンプルの選択肢。Azureのバージョン `2026-04-21` は2027年10月21日に廃止されます。Direct OpenAIでは非推奨となっており、2027年2月10日に提供終了します。 |
| `gpt-image-2.5-sunburst` | スケジュールに記載されている、Azureのもう1つのGAオプションです。この演習には不要です。切り替える前に、コストと品質を評価してください。 |
| `gpt-image-1.5` | Azureでの廃止日は2027年6月16日で、締め切りから5日後にすぎず、非推奨にならない保証ではありません。Direct OpenAIでは2026年12月1日に提供終了しました。 |
| `gpt-image-1-mini` | Azureでは2027年4月7日に廃止されます。Direct OpenAIでは2026年12月1日に提供終了しました。この期間の代替にはなりません。 |
| `gpt-image-1` | Azureのプレビュー提供は2026年10月28日に終了しました。デプロイしないでください。 |

Azure のドキュメントでは Flare の v1 [生成エンドポイント](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) および [編集エンドポイントが説明されています](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)。どちらも受け付けます `1024x1024`, `quality="medium"` および `output_format="png"` を受け付け、base64 画像データを返します。従来の `response_format` パラメーターは送信しないでください。 [OpenAI モデルカード](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) では、OpenAI の直接スナップショットで生成、編集、インペインティングが可能であることが確認されています。

プロビジョニングの前に、 [プロバイダーのライフサイクルレビュー](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)を完了してください。これには、新規顧客向けの提供終了日、地域ごとの提供状況とコストの確認も含まれます。APIの形式は、ライブのイメージデプロイではなく、ドキュメントとオフラインテストに照らして確認しました。

**このレビュー期間中、ライブラボは引き続き利用できません.** Flareのエントリは
確認したテストリソースのリージョンカタログに見つからず、画像モデルも
デプロイされていません。OpenAIの画像ポリシーが定めている廃止通知期間の最低要件は3か月であり、6か月ではありません。
以下の手順では、別途承認されたデプロイ向けに生成と編集の演習を残しています。
モックのPNGデータもFoundry Localのテキスト生成も、
この画像ラボの検証にはなりません。

> **重要：** `gpt-image`モデルは生成された画像をURLではなく、**base64**（`b64_json`）で返します。コード側でbase64文字列をバイトにデコードして保存してください。画像のダウンロード用URLはありません。

## セットアップ

サンプルは<strong>Microsoft FoundryのAzure OpenAI</strong>（`aoai-*`サンプル）か<strong>OpenAIプラットフォーム</strong>（`oai-*`サンプル）で実行できます。

### 1. モデルを作成しデプロイする

Azure の場合は、 `gpt-image-2.5-flare` のデプロイを選択してください。上記で正確なバージョン、リージョン、ライフサイクルを確認したうえで、 [リソース作成ガイド](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 互換性のあるリソースがまだない場合は、OpenAI を直接利用する場合は `gpt-image-2.5-flare-2026-09-08`へのアクセスを確認してください。画像リクエストには料金が発生します。OpenAI 直接利用のスクリプトでは、生成リクエストと編集リクエストをそれぞれ 1 回ずつ実行します。

### 2. `.env`を設定する

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

これらの値は、 <strong>デプロイ</strong> ページ（リソースの [Foundry ポータル](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)）で確認できます。画像のデプロイは `AZURE_OPENAI_DEPLOYMENT`とは別にしてください。他のレッスンではテキスト用にこちらを使用します。スタンドアロンの Azure スクリプトと TypeScript アプリでは、既存の画像専用セットアップ向けに、引き続き古い変数をフォールバックとして受け入れます。

OpenAIを直接利用する場合は、次を設定します `OPENAI_API_KEY`。スクリプトでは日付付きのFlareスナップショットがデフォルトです。設定するのは `OPENAI_IMAGE_MODEL` 別の互換性があり、ライフサイクルレビュー済みの画像モデルを意図的に選ぶ場合に限ります。

### 3. ライブラリをインストールする

`requirements.txt`を作成：

```text
python-dotenv
openai
pillow
```

そして仮想環境を作成・有効化し、インストール：

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## アプリを構築する

以下のコードで`app.py`を作成します。画像を生成しPNGとして保存します。

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

`python app.py`で実行してください。`images/`にPNGファイルが保存されます。

> `images.generate`を呼ぶたびに同じプロンプトでも異なる画像が生成されます。画像モデルは`temperature`パラメーターを使いません（それはテキスト生成用の制御です）。バリエーションを増やしたいならAPIを再度呼び、減らしたいならプロンプトをより具体的にしてください。

## 画像編集

`gpt-image` モデルを使って <strong>編集するには</strong> 既存の画像を指定します。画像と任意の <strong>マスク</strong> (変更する領域を示すもの)、および変更内容を説明するプロンプトを指定します。生成と同様に、編集結果は base64 で返されます。マスクは 4 MB 未満の PNG で、入力画像と同じ寸法であり、変更する領域に透明ピクセルを使用する必要があります。

ラウンジ画像と対応するマスクが入った `images/`。生成例と同じクライアントとデプロイメントを使用します。使用するのは `images.edit`であり、廃止された DALL-E の `images.create_variation` 操作ではありません。

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/ja/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ja/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ja/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## メタプロンプトで境界線を設定する

画像を生成できるようになったら、アプリで安全でない内容やブランドに合わない内容が出ないようガードレールが必要です。<strong>メタプロンプト</strong>はユーザーのプロンプトに先置きしてモデルの出力を制限するテキストです。

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt`をclient.images.generate(...)に渡す
```

すべての画像はメタプロンプトで設定された境界内で生成されます。Microsoft Foundryに組み込まれたコンテンツフィルターと組み合わせて多層防御を実現します。

## 課題 - 学生に使わせてみよう

Edu4Allの学生はアセスメントに画像が必要です。<strong>記念碑</strong>（どの記念碑かは自由）を、異なる創造的な文脈に配置した画像を生成するアプリを作ってみてください。例えば、有名なランドマークの夕暮れ時と見つめる子どもなど。

自分で試してみて、参照解答と比較してください：

- **Python (Azure) ソリューション:** 作業内容を次と比較してください [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) アプリ:** 生成の全例については [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) アプリ:** OpenAIを直接利用する例は [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) アプリ:** 次の [画像生成プロジェクトを確認してください](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) ノートブック:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) 古いSDKのパスを引き続き使用しています。このFlareのリクエスト仕様とランタイムは、まだ検証が必要です。この移行では、PythonまたはTypeScriptのv1の例を使用してください。

ガイド付きの練習を行うには、 [Python フォルダー](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure 用または `oai-assignment.ipynb` OpenAI 用です。

## お疲れさまでした！学習を続けましょう

このレッスンを終えたら[Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)をチェックして、生成AIの知識をさらに高めてください！

レッスン10に進んで学習を続けましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->