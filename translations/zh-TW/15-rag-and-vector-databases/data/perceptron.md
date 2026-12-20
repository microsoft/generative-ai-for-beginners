# 神經網路簡介：感知器

1957 年，康乃爾航空實驗室的 Frank Rosenblatt 首次嘗試實作類似現代神經網路的系統。這是一種名為「Mark-1」的硬體實作，設計用途是辨識三角形、正方形和圓形等基本幾何圖形。

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/zh-TW/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/zh-TW/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> 圖片取自維基百科

輸入影像以 20x20 的光電池陣列表示，因此神經網路有 400 個輸入和一個二元輸出。簡單的網路包含一個神經元，也稱為 <strong>閾值邏輯單元</strong>. 神經網路的權重就像電位器，必須在訓練階段手動調整。

> ✅ 電位器是一種裝置，可讓使用者調整電路的電阻。

> 《紐約時報》當時如此報導感知器： *電子計算機的雛形， [the Navy] 預計它將能夠行走、說話、觀看、書寫、自我複製，並意識到自身的存在.*

## 感知器模型

假設模型中有 N 個特徵，此時輸入向量的大小為 N。感知器是一種 <strong>二元分類</strong> 模型，也就是說，它可以區分兩類輸入資料。我們假設對每個輸入向量 x，感知器的輸出會是 +1 或 -1，視其類別而定。輸出會使用以下公式計算：

y(x) = f(w<sup>T</sup>x)

其中 f 是階梯啟動函數

## 訓練感知器

若要訓練感知器，我們需要找到一個權重向量 w，讓大多數值都能正確分類，也就是使 <strong>誤差</strong>. 此誤差採用 <strong>感知器準則</strong> 以下列方式定義：

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

其中：

* 總和涵蓋那些導致分類錯誤的訓練資料點 i
* x<sub>i</sub> 是輸入資料，而 t<sub>i</sub> 則依據負例或正例分別為 -1 或 +1。

我們將此準則視為權重 w 的函數，並需要將其最小化。通常會使用稱為 <strong>梯度下降法</strong> 的方法，從某個初始權重 w<sup>(0)</sup>開始，接著在每一步依照以下公式更新權重：

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

此處 &eta; 為所謂的 <strong>學習率</strong>, 而 &nabla;E(w) 表示 <strong>梯度</strong> E。計算出梯度後，我們會得到

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

這個演算法的 Python 程式碼如下：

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

## 結論

在本課程中，你學習了感知器這種二元分類模型，以及如何使用權重向量訓練它。

## 🚀 挑戰

如果你想嘗試自行建構感知器，可以試試 Microsoft Learn 上這個使用 Azure ML 設計工具的實驗室


## 複習與自學

若要了解如何使用感知器解決簡單問題和實際問題，並繼續學習，請前往 Perceptron 筆記本。

這篇關於感知器的文章也很有意思。

## 作業

在本課程中，我們為二元分類任務實作了感知器，並用它來區分兩個手寫數字。在這個實驗室中，你需要完整解決數字分類問題，也就是判斷給定影像最有可能對應哪個數字。

* 操作說明
* 筆記本

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->