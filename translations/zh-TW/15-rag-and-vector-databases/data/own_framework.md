# 神經網路簡介：多層感知器

在上一節中，你學到了最簡單的神經網路模型——單層感知器，也就是線性的二元分類模型。

在本節中，我們將把這個模型擴展成更具彈性的架構，讓我們能夠：

* 進行 <strong>多類別分類</strong> 以及二元分類
* 解決 <strong>迴歸問題</strong> 以及分類問題
* 區分無法線性分離的類別

我們也會在 Python 中自行開發一個模組化架構，讓我們能建構不同的神經網路架構。

## 機器學習的形式化

首先，讓我們將機器學習問題形式化。假設我們有一個訓練資料集 **X** 及其標籤 **Y**, 而且我們需要建立一個模型 *f* 以做出盡可能準確的預測。預測品質是以 <strong>損失函數</strong> &lagran;衡量。以下是常用的損失函數：

* 對於迴歸問題，也就是需要預測數值時，我們可以使用 <strong>絕對誤差</strong> &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|或是 <strong>平方誤差</strong> &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* 對於分類問題，我們使用 **0-1 損失** (它本質上與模型的 <strong>準確率</strong> 相同)或是使用 <strong>邏輯損失</strong>.

對於單層感知器，函數 *f* 被定義為線性函數 *f(x)=wx+b* (其中 *w* 是權重矩陣， *x* 是輸入特徵向量，而 *b* 是偏差向量)。對於不同的神經網路架構，這個函數可以有更複雜的形式。

> 在分類問題中，通常會希望網路輸出對應類別的機率。若要將任意數值轉換成機率 (例如將輸出正規化)，我們通常會使用 **softmax** 函數 &sigma;，而函數 *f* 會變成 *f(x)=&sigma;(wx+b)*

在上述 *f* 的定義中， *w* 和 *b* 稱為 <strong>參數</strong> &theta;=⟨*w,b*⟩. 給定資料集 ⟨**X**,**Y**⟩, 我們可以將整個資料集上的整體誤差表示為參數的函數 &theta;.

> ✅ **神經網路訓練的目標是透過調整參數來最小化誤差 &theta;**

## 梯度下降最佳化

有一種知名的函數最佳化方法，稱為 <strong>梯度下降</strong>. 其概念是我們可以計算導數 (在多維情況下稱為 <strong>梯度</strong>) 也就是損失函數相對於參數的梯度，並以能降低誤差的方式調整參數。這可以形式化如下：

* 以一些隨機值初始化參數 w<sup>(0)</sup>, b<sup>(0)</sup>
* 重複執行下列步驟多次：
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

訓練期間，最佳化步驟應該根據整個資料集計算 (請記得，損失是所有訓練樣本的總和)。然而，實際上我們會取出資料集中的小部分，稱為 <strong>小批次</strong>, 並根據資料子集計算梯度。由於每次都是隨機取出子集，因此這種方法稱為 <strong>隨機梯度下降</strong> (SGD).

## 多層感知器與反向傳播

如上所述，單層網路能夠分類線性可分的類別。若要建立更豐富的模型，我們可以結合多個網路層。從數學上來說，這表示函數 *f* 會有更複雜的形式，並分成幾個步驟計算：
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

其中， &alpha; 是 <strong>非線性活化函數</strong>, &sigma; 是 softmax 函數，而參數 &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

梯度下降演算法維持不變，但計算梯度會變得更加困難。根據鏈式微分法則，我們可以如下計算導數：

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ 鏈式微分法則用於計算損失函數相對於參數的導數。

請注意，這些式子的最左側部分都相同，因此我們可以從損失函數開始，沿著計算圖「反向」計算導數。多層感知器的訓練方法因此稱為 <strong>反向傳播</strong>, 或稱「backprop」。



> 待辦事項：圖片引用

> ✅ 我們會在筆記本範例中更詳細地介紹反向傳播。  

## 結論

在本課程中，我們建立了自己的神經網路程式庫，並將它用於簡單的二維分類任務。

## 🚀 挑戰

在隨附的筆記本中，你將實作自己的架構，以建構和訓練多層感知器。你將能詳細了解現代神經網路的運作方式。

前往 OwnFramework 筆記本並完成其中的內容。



## 複習與自學

反向傳播是 AI 和 ML 中常用的演算法，值得進一步深入學習

## 作業

在本實驗中，你需要使用本課程中建構的架構，解決 MNIST 手寫數字分類問題。

* 操作說明
* 筆記本

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->