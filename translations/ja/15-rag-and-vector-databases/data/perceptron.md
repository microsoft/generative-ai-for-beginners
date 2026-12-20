# ニューラルネットワーク入門：パーセプトロン

現代のニューラルネットワークに似たものを実装しようとした初期の試みの一つは、1957年にコーネル航空研究所のフランク・ローゼンブラットによって行われました。「Mark-1」と呼ばれるハードウェア実装で、三角形、四角形、円などの基本的な幾何学図形を認識するよう設計されていました。

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/ja/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/ja/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> 画像の出典：Wikipedia

入力画像は20×20の光電池アレイで表現されていたため、ニューラルネットワークには400個の入力と1つの2値出力がありました。単純なネットワークは1つのニューロンで構成され、これは <strong>しきい値論理ユニット</strong>. とも呼ばれていました。ニューラルネットワークの重みはポテンショメーターのように機能し、学習段階で手動調整する必要がありました。

> ✅ ポテンショメーターは、回路の抵抗をユーザーが調整できるようにする装置です。

> 当時、ニューヨーク・タイムズ紙はパーセプトロンについて次のように報じました。 *電子計算機の胚であり、 [the Navy] が期待するように、歩き、話し、見て、書き、自らを複製し、自分の存在を意識できるようになるもの.*

## パーセプトロンモデル

モデルにN個の特徴量があるとすると、入力ベクトルのサイズはNになります。パーセプトロンは <strong>二値分類</strong> モデルです。つまり、2つのクラスの入力データを区別できます。各入力ベクトルxに対するパーセプトロンの出力は、クラスに応じて+1または-1になると仮定します。出力は次の式で計算されます。

y(x) = f(w<sup>T</sup>x)

ここで、fはステップ活性化関数です。

## パーセプトロンの学習

パーセプトロンを学習させるには、ほとんどの値を正しく分類し、すなわち誤差が最小となるような重みベクトルwを求める必要があります。この <strong>誤差</strong>. は、次のように定義されます。 <strong>パーセプトロン基準</strong> は次のとおりです。

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

ここで、

* 合計は、誤分類となる訓練データ点iについて取ります
* x<sub>i</sub> は入力データであり、t<sub>i</sub> は、負例と正例に応じて-1または+1のいずれかです。

この基準は重みwの関数とみなされ、これを最小化する必要があります。よく使われる手法として、 <strong>勾配降下法</strong> があり、初期重みw<sup>(0)</sup>から開始し、各ステップで次の式に従って重みを更新します。

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

ここで、 &eta; は、いわゆる <strong>学習率</strong>, であり、 &nabla;E(w) は <strong>勾配</strong> を表します。勾配を計算すると、次のようになります。

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Pythonでのアルゴリズムは次のようになります。

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## まとめ

このレッスンでは、二値分類モデルであるパーセプトロンと、重みベクトルを使って学習させる方法を学びました。

## 🚀 チャレンジ

独自のパーセプトロンを作ってみたい場合は、Azure MLデザイナーを使うMicrosoft Learnのこのラボに挑戦してみてください。


## 復習と自主学習

パーセプトロンを使って、簡単な問題や実社会の問題を解く方法を確認し、さらに学習を続けるには、Perceptron notebookに進んでください。

パーセプトロンに関する興味深い記事もあります。

## 課題

このレッスンでは、二値分類タスク用のパーセプトロンを実装し、手書きの2つの数字を分類するために使用しました。このラボでは、数字の分類問題全体を解くこと、つまり、与えられた画像がどの数字に対応する可能性が最も高いかを判定することに取り組みます。

* 手順
* ノートブック

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->