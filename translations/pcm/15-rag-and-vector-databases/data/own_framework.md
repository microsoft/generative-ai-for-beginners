# Introduction to Neural Networks. Multi-Layered Perceptron

For di section wey don pass, you learn about di simplest neural network model - one-layered perceptron, wey be linear two-class classification model.

For dis section, we go make dis model more flexible, so e go fit:

* do **multi-class classification** join two-class classification
* solve **regression problems** join classification
* separate classes wey no fit separate with linear boundary

We go still build our own modular framework for Python wey go let us create different neural network architectures.

## Formalization of Machine Learning

Make we start by formalizing di Machine Learning problem. Suppose say we get training dataset **X** wey get labels **Y**, and we need build model *f* wey go make predictions wey accurate pass. We dey measure how good di predictions be with **Loss function** &lagran;. Na dis loss functions dem dey use often:

* For regression problem, wen we need predict number, we fit use **absolute error** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, or **squared error** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* For classification, we dey use **0-1 loss** (wey almost be di same thing as **accuracy** of di model), or **logistic loss**.

For one-level perceptron, dem define function *f* as linear function *f(x)=wx+b* (for here *w* na di weight matrix, *x* na di vector of input features, and *b* na bias vector). For different neural network architectures, dis function fit get more complex form.

> For classification, e dey good make di network output probabilities for di different classes. To change any numbers to probabilities (for example, to normalize di output), we dey often use **softmax** function &sigma;, and di function *f* go turn to *f(x)=&sigma;(wx+b)*

For di definition of *f* wey dey up, *w* and *b* na dem dey call **parameters** &theta;=⟨*w,b*⟩. With di dataset ⟨**X**,**Y**⟩, we fit calculate total error for di whole dataset as function of parameters &theta;.

> ✅ **Di aim of neural network training na to reduce di error by changing parameters &theta;**

## Gradient Descent Optimization

One well-known method wey dem dey use to optimize function na **gradient descent**. Di idea be say we fit calculate derivative (wey dem dey call **gradient**) for multi-dimensional case, of di loss function with respect to parameters, then change di parameters so di error go reduce. We fit write am like dis:

* Set parameters to some random values for w<sup>(0)</sup>, b<sup>(0)</sup>
* Repeat dis step plenty times:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

During training, dem suppose calculate optimization steps by considering di whole dataset (remember say dem dey calculate loss as sum across all training samples). But for real life, we dey take small parts of di dataset wey dem dey call **minibatches**, and calculate gradients from one subset of di data. Since dem dey pick di subset randomly each time, dem dey call dis method **stochastic gradient descent** (SGD).

## Multi-Layered Perceptrons and Backpropagation

As we don see above, one-layer network fit classify classes wey linear boundary fit separate. To build richer model, we fit join plenty network layers. For mathematics, dis mean say function *f* go get more complex form, and dem go calculate am in several steps:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

For here, &alpha; na **non-linear activation function**, &sigma; na softmax function, and parameters &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Di gradient descent algorithm go still be di same, but e go hard pass to calculate gradients. We fit use di chain differentiation rule calculate derivatives like dis:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Dem dey use chain differentiation rule calculate derivatives of di loss function with respect to parameters.

Notice say di left-most part of all dis expressions na di same thing, so we fit calculate derivatives well by starting from di loss function and going "backwards" through di computational graph. Na why dem dey call di training method for multi-layered perceptron **backpropagation**, or 'backprop'.



> TODO: image citation

> ✅ We go explain backprop plenty more inside our notebook example.  

## Conclusion

For dis lesson, we build our own neural network library, and we use am for one simple two-dimensional classification task.

## 🚀 Challenge

For di notebook wey come with am, you go build your own framework to create and train multi-layered perceptrons. You go see well-well how modern neural networks dey work.

Go to di OwnFramework notebook and work through am.



## Review & Self Study

Backpropagation na common algorithm wey dem dey use for AI and ML, and e worth studying am well-well

## Assignment

For dis lab, dem ask you to use di framework wey you build for dis lesson solve MNIST handwritten digit classification.

* Instructions
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->