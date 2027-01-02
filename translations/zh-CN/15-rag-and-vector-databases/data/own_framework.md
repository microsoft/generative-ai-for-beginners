# 神经网络简介：多层感知机

在上一节中，你了解了最简单的神经网络模型——单层感知机，它是一种用于二分类的线性模型。

在本节中，我们将把这个模型扩展为一个更灵活的框架，使我们能够：

* 执行 <strong>多分类</strong> 而不仅仅是二分类
* 解决 <strong>回归问题</strong> 而不仅仅是分类
* 区分线性不可分的类别

我们还将用 Python 开发自己的模块化框架，以便构建不同的神经网络架构。

## 机器学习的形式化

让我们先形式化机器学习问题。假设我们有一个训练数据集 **X** 及其标签 **Y**, 并且需要构建一个模型 *f* 以尽可能准确地进行预测。预测质量由 <strong>损失函数</strong> &lagran;来衡量。以下是常用的损失函数：

* 对于需要预测一个数值的回归问题，我们可以使用 <strong>绝对误差</strong> &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|，或者 <strong>平方误差</strong> &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* 对于分类问题，我们使用 **0-1 损失** (它本质上与模型的 <strong>准确率</strong> 相同)，或者使用 <strong>逻辑损失</strong>.

对于单层感知机，函数 *f* 被定义为线性函数 *f(x)=wx+b* (其中， *w* 是权重矩阵， *x* 是输入特征向量，而 *b* 是偏置向量)。对于不同的神经网络架构，这个函数可以具有更复杂的形式。

> 在分类问题中，通常希望网络输出对应类别的概率。为了将任意数值转换为概率 (例如，对输出进行归一化)，我们通常使用 **softmax** 函数 &sigma;，于是函数 *f* 变为 *f(x)=&sigma;(wx+b)*

在上述 *f* 的定义中， *w* 和 *b* 称为 <strong>参数</strong> &theta;=⟨*w,b*⟩. 给定数据集 ⟨**X**,**Y**⟩, 我们可以将整个数据集上的总误差计算为参数的函数 &theta;.

> ✅ **神经网络训练的目标是通过改变参数来最小化误差 &theta;**

## 梯度下降优化

有一种广为人知的函数优化方法，称为 <strong>梯度下降</strong>. 其思路是计算导数 (在多维情况下称为 <strong>梯度</strong>) 即损失函数关于参数的导数，并以使误差减小的方式调整参数。具体过程如下：

* 用一些随机值初始化参数 w<sup>(0)</sup>, b<sup>(0)</sup>
* 多次重复以下步骤：
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

训练期间，优化步骤应基于整个数据集计算 (请记住，损失是对所有训练样本求和计算的)。然而，在实际应用中，我们会取数据集的一小部分，称为 <strong>小批量</strong>, 并基于这部分数据计算梯度。由于每次都是随机选取子集，因此这种方法称为 <strong>随机梯度下降</strong> (SGD).

## 多层感知机与反向传播

如上所述，单层网络能够对线性可分的类别进行分类。要构建更丰富的模型，我们可以将网络的多个层组合起来。从数学上说，这意味着函数 *f* 具有更复杂的形式，并且会分多个步骤计算：
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

其中， &alpha; 是一个 <strong>非线性激活函数</strong>, &sigma; 是一个 softmax 函数，而参数 &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

梯度下降算法保持不变，但计算梯度会更加困难。根据链式求导法则，我们可以计算导数：

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ 链式求导法则用于计算损失函数关于参数的导数。

请注意，所有这些表达式最左侧的部分都相同，因此我们可以从损失函数开始，沿着计算图“反向”计算导数，从而有效地完成计算。因此，多层感知机的训练方法称为 <strong>反向传播</strong>, 或“反传”。



> TODO：图像引用

> ✅ 我们将在笔记本示例中更详细地介绍反向传播。  

## 结论

在本课中，我们构建了自己的神经网络库，并将其用于一个简单的二维分类任务。

## 🚀 挑战

在配套的笔记本中，你将实现自己的框架，用于构建和训练多层感知机。你可以详细了解现代神经网络的运作方式。

打开 OwnFramework 笔记本并完成其中的练习。



## 复习与自学

反向传播是 AI 和 ML 中常用的算法，值得深入学习。

## 作业

在本实验中，你需要使用本课构建的框架，完成 MNIST 手写数字分类。

* 说明
* 笔记本

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->