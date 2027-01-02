# Introdução às redes neurais: Perceptron

Uma das primeiras tentativas de implementar algo semelhante a uma rede neural moderna foi realizada por Frank Rosenblatt, do Cornell Aeronautical Laboratory, em 1957. Era uma implementação em hardware chamada "Mark-1", projetada para reconhecer figuras geométricas primitivas, como triângulos, quadrados e círculos.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/pt-BR/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/pt-BR/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Imagens da Wikipédia

Uma imagem de entrada era representada por uma matriz de fotocélulas de 20x20, então a rede neural tinha 400 entradas e uma saída binária. Uma rede simples continha um neurônio, também chamado de uma **unidade lógica de limiar**. Os pesos da rede neural funcionavam como potenciômetros que precisavam ser ajustados manualmente durante a fase de treinamento.

> ✅ Um potenciômetro é um dispositivo que permite ao usuário ajustar a resistência de um circuito.

> O The New York Times escreveu sobre o perceptron naquela época: *o embrião de um computador eletrônico que [the Navy] espera-se que seja capaz de andar, falar, ver, escrever, reproduzir a si mesmo e ter consciência de sua existência.*

## Modelo do perceptron

Suponha que tenhamos N características em nosso modelo; nesse caso, o vetor de entrada teria tamanho N. Um perceptron é um modelo de **classificação binária** , ou seja, ele consegue distinguir entre duas classes de dados de entrada. Vamos supor que, para cada vetor de entrada x, a saída do nosso perceptron seja +1 ou -1, dependendo da classe. A saída será calculada usando a fórmula:

y(x) = f(w<sup>T</sup>x)

em que f é uma função de ativação em degrau

## Treinando o perceptron

Para treinar um perceptron, precisamos encontrar um vetor de pesos w que classifique corretamente a maioria dos valores, ou seja, que resulte no menor **erro**. Esse erro é definido pelo **critério do perceptron** da seguinte maneira:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

em que:

* a soma é calculada sobre os pontos de dados de treinamento i que resultam em uma classificação incorreta
* x<sub>i</sub> é o dado de entrada, e t<sub>i</sub> é -1 ou +1 para exemplos negativos e positivos, respectivamente.

Esse critério é considerado uma função dos pesos w, e precisamos minimizá-lo. Muitas vezes, usa-se um método chamado **descida do gradiente** ; nele, começamos com alguns pesos iniciais w<sup>(0)</sup>, e então, em cada etapa, atualizamos os pesos de acordo com a fórmula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Aqui &eta; é a chamada **taxa de aprendizado**, e &nabla;E(w) denota o **gradiente** de E. Depois de calcularmos o gradiente, obtemos

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

O algoritmo em Python fica assim:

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

## Conclusão

Nesta lição, você aprendeu sobre o perceptron, um modelo de classificação binária, e como treiná-lo usando um vetor de pesos.

## 🚀 Desafio

Se quiser tentar criar seu próprio perceptron, experimente este laboratório no Microsoft Learn, que usa o designer do Azure ML


## Revisão e estudo autodirigido

Para ver como podemos usar o perceptron para resolver um problema simples e também problemas do mundo real, e continuar aprendendo, acesse o notebook sobre perceptron.

Aqui está também um artigo interessante sobre perceptrons.

## Tarefa

Nesta lição, implementamos um perceptron para uma tarefa de classificação binária e o usamos para classificar dois dígitos manuscritos. Neste laboratório, você deverá resolver por completo o problema de classificação de dígitos, ou seja, determinar qual dígito provavelmente corresponde a uma determinada imagem.

* Instruções
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->