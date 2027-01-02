# 神经网络简介：感知机

1957 年，康奈尔航空实验室的 Frank Rosenblatt 首次尝试实现类似现代神经网络的系统。这是一种名为“Mark-1”的硬件实现，旨在识别三角形、正方形和圆形等基本几何图形。

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/zh-CN/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/zh-CN/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> 图片来自维基百科

输入图像由一个 20x20 的光电管阵列表示，因此该神经网络有 400 个输入和一个二值输出。一个简单的网络包含一个神经元，也称为 <strong>阈值逻辑单元</strong>. 神经网络的权重类似于电位器，需要在训练阶段手动调节。

> ✅ 电位器是一种允许用户调节电路电阻的设备。

> 《纽约时报》当时这样报道感知机： *电子计算机的雏形， [the Navy] 人们期待它将能够行走、说话、看见、写作、自我复制，并意识到自己的存在.*

## 感知机模型

假设模型中有 N 个特征，此时输入向量的大小为 N。感知机是一种 <strong>二元分类</strong> 模型，也就是说，它可以区分两类输入数据。我们假设，对于每个输入向量 x，感知机的输出将是 +1 或 -1，具体取决于所属类别。输出将使用以下公式计算：

y(x) = f(w<sup>T</sup>x)

其中 f 是阶跃激活函数

## 训练感知机

要训练感知机，我们需要找到一个权重向量 w，使其能够正确分类大多数值，即得到最小的 <strong>误差</strong>. 这个误差由 <strong>感知机准则</strong> 按以下方式定义：

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

其中：

* 求和范围是那些导致分类错误的训练数据点 i
* x<sub>i</sub> 是输入数据，而 t<sub>i</sub> 对于负例为 -1，对于正例为 +1。

这个准则被视为权重 w 的函数，我们需要将其最小化。通常会使用一种称为 <strong>梯度下降</strong> 的方法，从一些初始权重 w<sup>(0)</sup>开始，然后在每一步根据以下公式更新权重：

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

这里 &eta; 是所谓的 <strong>学习率</strong>, 而 &nabla;E(w) 表示 <strong>梯度</strong> E。计算梯度后，我们得到

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

该算法的 Python 代码如下：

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

## 总结

本课介绍了感知机这一二元分类模型，以及如何使用权重向量对其进行训练。

## 🚀 挑战

如果你想尝试构建自己的感知机，可以试试 Microsoft Learn 上这个使用 Azure ML 设计器的实验


## 复习与自学

若要了解如何使用感知机解决简单问题和现实问题，并继续学习，请访问 Perceptron notebook。

这里还有一篇关于感知机的有趣文章。

## 作业

本课中，我们实现了一个用于二元分类任务的感知机，并用它对两个手写数字进行分类。在这个实验中，你需要完整解决数字分类问题，也就是说，判断给定图像最可能对应哪个数字。

* 说明
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->