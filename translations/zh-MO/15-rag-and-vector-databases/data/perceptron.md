# 神經網絡簡介：感知器

1957 年，康奈爾航空實驗室的 Frank Rosenblatt 首次嘗試實作類似現代神經網絡的系統。這是一種名為「Mark-1」的硬件實作，旨在識別三角形、正方形和圓形等基本幾何圖形。

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/zh-MO/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/zh-MO/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> 圖片來自維基百科

輸入圖像由 20x20 的光電池陣列表示，因此神經網絡有 400 個輸入和一個二元輸出。簡單的網絡包含一個神經元，也稱為 <strong>閾值邏輯單元</strong>. 神經網絡的權重就像電位器一樣，需要在訓練階段手動調整。

> ✅ 電位器是一種讓使用者調節電路電阻的裝置。

> 當時《紐約時報》這樣報道感知器： *一台電子計算機的雛形， [the Navy] 人們期望它將能夠行走、說話、看見、書寫、自我複製，並意識到自身的存在.*

## 感知器模型

假設我們的模型有 N 個特徵，此時輸入向量的大小為 N。感知器是一種 <strong>二元分類</strong> 模型，即能夠區分兩類輸入資料。我們假設對於每個輸入向量 x，感知器的輸出會是 +1 或 -1，視乎所屬的類別。輸出會按以下公式計算：

y(x) = f(w<sup>T</sup>x)

其中 f 是階躍激活函數

## 訓練感知器

要訓練感知器，我們需要找出一個權重向量 w，使其能正確分類大部分數值，亦即令 <strong>誤差</strong>. 最小。此誤差定義為 <strong>感知器準則</strong> 如下：

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

其中：

* 總和只計算那些導致錯誤分類的訓練資料點 i
* x<sub>i</sub> 是輸入資料，而 t<sub>i</sub> 對於負面和正面樣本，分別為 -1 或 +1。

這項準則視為權重 w 的函數，我們需要將其最小化。通常會使用一種稱為 <strong>梯度下降</strong> 的方法，先設定一些初始權重 w<sup>(0)</sup>，然後在每一步根據以下公式更新權重：

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

此處 &eta; η 是所謂的 <strong>學習率</strong>, ，而 &nabla;E(w) 表示 <strong>梯度</strong> E。計算出梯度後，我們便會得到

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Python 中的算法如下：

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

## 總結

本課介紹了感知器這種二元分類模型，以及如何使用權重向量訓練它。

## 🚀 挑戰

如果你想嘗試建立自己的感知器，可以試試這個使用 Azure ML 設計器的 Microsoft Learn 實驗


## 複習與自學

如欲了解如何使用感知器解決簡單問題和現實生活中的問題，並繼續學習，請前往 Perceptron notebook。

這裡還有一篇有關感知器的有趣文章。

## 作業

本課中，我們實作了用於二元分類任務的感知器，並用它來區分兩個手寫數字。在這個實驗中，你需要完整解決數字分類問題，即判斷哪個數字最有可能對應指定圖像。

* 說明
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->