# Framework dem for Neural Network

As we don learn already, to fit train neural network well, we need do two things:

* To work with tensors, for example to multiply, add, and calculate some functions like sigmoid or softmax
* To calculate gradients for all expressions, so we fit use gradient descent optimization



Even though di `numpy` library fit do the first part, we need some way to calculate gradients. For the framework we develop for the previous section, we need write all the derivative functions by hand inside the `backward` method, wey dey do backpropagation. Ideally, framework suppose give us chance to calculate gradients for *any expression* wey we fit define.

Another important thing na to fit do calculations for GPU, or any other special compute unit like TPU. Training deep neural network need *plenty* calculations, and e important well-well to fit run those calculations at the same time for GPUs.

> ✅ The word 'parallelize' mean to spread the calculations across plenty devices.

For now, the two neural frameworks wey people use pass na TensorFlow and PyTorch. Both get low-level API to work with tensors for CPU and GPU. Apart from the low-level API, dem also get higher-level API, wey dem call Keras and PyTorch Lightning respectively.

Low-Level API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
High-level API| Keras| Pytorch

**Low-level APIs** for both frameworks let you build wetin dem call **computational graphs**. This graph show how to calculate the output (wey na usually the loss function) with the input parameters wey dem give, and you fit run am for GPU if e dey available. Some functions fit differentiate this computational graph and calculate gradients, wey you fit use later to optimize model parameters.

**High-level APIs** more or less see neural networks as **sequence of layers**, and dem make am much easier to build most neural networks. To train the model, you usually need prepare the data, then call one `fit` function to do the work.

The high-level API let you build the kind neural networks wey people dey use quickly, without worrying about plenty details. At the same time, low-level API give you much more control over the training process, so people dey use am plenty for research when dem dey work with new neural network designs.

E important too to understand say you fit use both APIs together. For example, you fit use low-level API develop your own network layer design, then use am inside the bigger network wey you build and train with high-level API. Or you fit define network as sequence of layers with high-level API, then use your own low-level training loop to do optimization. Both APIs use the same basic ideas underneath, and dem design am to work well together.

## Learning

For this course, we provide most of the content for both PyTorch and TensorFlow. You fit choose the framework wey you prefer and go through only the notebooks for am. If you no sure which framework to choose, read some discussions for internet about **PyTorch vs. TensorFlow**. You fit also check both frameworks to understand dem better.

Where we fit, we go use High-Level APIs to make things simple. But we believe say e important to understand how neural networks work from the beginning, so we go start by working with low-level API and tensors. But if you wan start quickly and no wan spend plenty time learning these details, you fit skip dem and go straight to the high-level API notebooks.

## ✍️ Exercises: Frameworks

Continue your learning with these notebooks:

Low-Level API | TensorFlow+Keras Notebook | PyTorch
--------------|-------------------------------------|--------------------------------
High-level API| Keras | *PyTorch Lightning*

After you don sabi the frameworks, make we recap wetin overfitting mean.

# Overfitting

Overfitting na very important idea for machine learning, and e important well-well to understand am correctly!

Make we look this problem of approximating 5 dots (wey dem represent with `x` for the graphs wey dey below):

!linear | overfit
-------------------------|--------------------------
**Linear model, 2 parameters** | **Non-linear model, 7 parameters**
Training error = 5.3 | Training error = 0
Validation error = 5.1 | Validation error = 20

* For the left side, we see one good straight line approximation. Because the number of parameters dey okay, the model understand the pattern of how the points spread.
* For the right side, the model too powerful. Because we get only 5 points and the model get 7 parameters, e fit adjust so e go pass through all the points, making the training error zero. But this one stop the model from understanding the correct pattern inside the data, so the validation error high well-well.

E important well-well to find the right balance between how complex the model be (number of parameters) and how many training samples dey.

## Why overfitting dey happen

  * Training data no plenty enough
  * Model too powerful
  * Too much noise for input data

## How to detect overfitting

As you fit see for the graph above, you fit detect overfitting when training error low well-well but validation error high. Normally as we dey train, both training and validation errors go start to reduce, then at some point validation error fit stop reducing and begin to rise. This one show say overfitting dey happen, and e mean say we suppose probably stop training at this point (or at least save one snapshot of the model).

overfitting

## How to prevent overfitting

If you see say overfitting dey happen, you fit do one of these things:

 * Increase the amount of training data
 * Reduce how complex the model be
 * Use some regularization method, like Dropout, wey we go look later.

## Overfitting and Bias-Variance Tradeoff

Overfitting na one example of a more general problem for statistics wey dem call Bias-Variance Tradeoff. If we look the possible things wey dey cause error for our model, we go see two kinds of errors:

* **Bias errors** dey happen when our algorithm no fit capture the relationship between training data correctly. E fit happen because our model no powerful enough (**underfitting**).
* **Variance errors**, wey dey happen when the model dey approximate noise inside the input data instead of meaningful relationship (**overfitting**).

As we dey train, bias error dey reduce (as our model dey learn how to approximate the data), and variance error dey increase. E important to stop training—either by hand (when we detect overfitting) or automatically (by adding regularization) —to prevent overfitting.

## Conclusion

For this lesson, you learn about the differences between the different APIs for the two neural frameworks wey people use pass, TensorFlow and PyTorch. You also learn about one very important topic, overfitting.

## 🚀 Challenge

For the notebooks wey come with this, you go find 'tasks' for the bottom; work through the notebooks and complete the tasks.

## Review & Self Study

Do some research on these topics:

- TensorFlow
- PyTorch
- Overfitting

Ask yourself these questions:

- Wetin be the difference between TensorFlow and PyTorch?
- Wetin be the difference between overfitting and underfitting?

## Assignment

For this lab, dem ask you to solve two classification problems with single- and multi-layered fully-connected networks, using PyTorch or TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->