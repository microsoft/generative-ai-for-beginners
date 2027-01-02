# Introdução às redes neuronais: perceptrão

Uma das primeiras tentativas de implementar algo semelhante a uma rede neuronal moderna foi feita por Frank Rosenblatt, do Cornell Aeronautical Laboratory, em 1957. Tratava-se de uma implementação em hardware chamada «Mark-1», concebida para reconhecer figuras geométricas primitivas, como triângulos, quadrados e círculos.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/pt-PT/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/pt-PT/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Imagens da Wikipédia

Uma imagem de entrada era representada por uma matriz de células fotoelétricas de 20 × 20, pelo que a rede neuronal tinha 400 entradas e uma saída binária. Uma rede simples continha um neurónio, também chamado **unidade lógica de limiar**. Os pesos da rede neuronal funcionavam como potenciómetros que exigiam ajuste manual durante a fase de treino.

> ✅ Um potenciómetro é um dispositivo que permite ao utilizador ajustar a resistência de um circuito.

> O The New York Times escreveu na altura sobre o perceptrão: *o embrião de um computador eletrónico que [the Navy] espera que seja capaz de andar, falar, ver, escrever, reproduzir-se e ter consciência da sua existência.*

## Modelo do perceptrão

Suponhamos que temos N características no nosso modelo; nesse caso, o vetor de entrada seria um vetor de dimensão N. Um perceptrão é um modelo de **classificação binária** , ou seja, consegue distinguir entre duas classes de dados de entrada. Vamos assumir que, para cada vetor de entrada x, a saída do nosso perceptrão será +1 ou -1, dependendo da classe. A saída será calculada através da fórmula:

y(x) = f(w<sup>T</sup>x)

em que f é uma função de ativação em degrau

## Treinar o perceptrão

Para treinar um perceptrão, temos de encontrar um vetor de pesos w que classifique corretamente a maioria dos valores, ou seja, que resulte no menor **erro**. Este erro é definido pelo **critério do perceptrão** da seguinte forma:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

em que:

* a soma é calculada sobre os pontos de dados de treino i que resultam numa classificação incorreta
* x<sub>i</sub> são os dados de entrada, e t<sub>i</sub> é -1 ou +1 para exemplos negativos e positivos, respetivamente.

Este critério é considerado uma função dos pesos w, e temos de o minimizar. É frequente utilizar um método chamado **descida do gradiente** , em que começamos com alguns pesos iniciais w<sup>(0)</sup>, e depois, em cada passo, atualizamos os pesos de acordo com a fórmula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Aqui &eta; é a chamada **taxa de aprendizagem**, e &nabla;E(w) representa o **gradiente** de E. Depois de calcularmos o gradiente, obtemos

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

O algoritmo em Python é o seguinte:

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

Nesta lição, aprendeu o que é um perceptrão, um modelo de classificação binária, e como treiná-lo utilizando um vetor de pesos.

## 🚀 Desafio

Se quiser experimentar construir o seu próprio perceptrão, experimente este laboratório do Microsoft Learn, que utiliza o estruturador do Azure ML


## Revisão e estudo autónomo

Para ver como podemos utilizar o perceptrão para resolver um problema simples e problemas da vida real, e continuar a aprender, consulte o bloco de notas sobre o perceptrão.

Eis também um artigo interessante sobre perceptrões.

## Tarefa

Nesta lição, implementámos um perceptrão para uma tarefa de classificação binária e utilizámo-lo para classificar dois algarismos manuscritos. Neste laboratório, terá de resolver o problema da classificação de algarismos na sua totalidade, ou seja, determinar qual o algarismo que tem maior probabilidade de corresponder a uma determinada imagem.

* Instruções
* Bloco de notas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->