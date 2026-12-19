# Introduction to Neural Networks: Perceptron

One of di first tries to make something wey resemble modern neural network happen for 1957, na Frank Rosenblatt from Cornell Aeronautical Laboratory do am. Na hardware implementation wey dem call "Mark-1", dem design am to sabi simple geometric shapes, like triangle, square and circle.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/pcm/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/pcm/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Pictures from Wikipedia

Dem represent input image with 20x20 photocell array, so di neural network get 400 inputs and one binary output. Simple network get one neuron, wey dem still dey call **threshold logic unit**. Weights for di neural network work like potentiometers wey need person adjust by hand during di training stage.

> ✅ Potentiometer na device wey dey allow user adjust di resistance for circuit.

> New York Times write about perceptron for dat time: *di embryo of an electronic computer wey [the Navy] dem expect say go fit waka, talk, see, write, reproduce itself and sabi say e dey exist.*

## Perceptron Model

Make we assume say our model get N features; for dat case, di input vector go be vector wey size na N. Perceptron na **binary classification** model, meaning say e fit separate input data into two classes. We go assume say for every input vector x, di output of our perceptron go be either +1 or -1, depending on di class. Dem go calculate di output with dis formula:

y(x) = f(w<sup>T</sup>x)

where f na step activation function

## Training the Perceptron

To train perceptron, we need find weights vector w wey go classify most values correctly, meaning say e go produce di smallest **error**. Dem define dis error with **perceptron criterion** in dis way:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

where:

* Dem take di sum over di training data points i wey cause wrong classification
* x<sub>i</sub> na di input data, and t<sub>i</sub> na either -1 or +1 for negative and positive examples, as e fit.

Dem treat dis criterion as function of weights w, and we need minimize am. Dem dey often use method wey dem call **gradient descent** Dem dey use am by starting with some initial weights w<sup>(0)</sup>, then for every step dem update di weights according to dis formula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

For here &eta; na wetin dem dey call **learning rate**, and &nabla;E(w) mean **gradient** of E. After we calculate di gradient, we end up with

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Di algorithm for Python be like dis:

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

## Conclusion

For dis lesson, you learn about perceptron, wey be binary classification model, and how to train am by using weights vector.

## 🚀 Challenge

If you wan try build your own perceptron, try dis lab for Microsoft Learn wey dey use Azure ML designer


## Review & Self Study

To see how we fit use perceptron solve small toy problem plus real-life problems, and continue to learn, go to Perceptron notebook.

Dis article about perceptrons dey interesting too.

## Assignment

For dis lesson, we don implement perceptron for binary classification task, and we don use am classify between two handwritten digits. For dis lab, dem ask you solve di whole digit classification problem, meaning say determine which digit most likely match one given image.

* Instructions
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->