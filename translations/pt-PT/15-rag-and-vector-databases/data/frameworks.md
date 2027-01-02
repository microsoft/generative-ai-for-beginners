# Frameworks de redes neuronais

Como já aprendemos, para conseguirmos treinar redes neuronais de forma eficiente, temos de fazer duas coisas:

* Operar sobre tensores, por exemplo, multiplicá-los, somá-los e calcular algumas funções, como a sigmoide ou a softmax
* Calcular os gradientes de todas as expressões, para realizar a otimização por descida do gradiente



Embora a `numpy` biblioteca consiga tratar da primeira parte, precisamos de algum mecanismo para calcular os gradientes. Na framework que desenvolvemos na secção anterior, tivemos de programar manualmente todas as funções derivadas dentro do método `backward` que realiza a retropropagação. Idealmente, uma framework deve permitir-nos calcular os gradientes de *qualquer expressão* que consigamos definir.

Outra coisa importante é poder realizar cálculos numa GPU ou noutras unidades de processamento especializadas, como uma TPU. O treino de redes neuronais profundas exige *muitos* cálculos, e é muito importante conseguir paralelizá-los em GPUs.

> ✅ O termo «paralelizar» significa distribuir os cálculos por vários dispositivos.

Atualmente, as duas frameworks neuronais mais populares são o TensorFlow e o PyTorch. Ambas disponibilizam uma API de baixo nível para operar com tensores, tanto na CPU como na GPU. Sobre a API de baixo nível, existe também uma API de nível superior, chamada Keras no TensorFlow e PyTorch Lightning no PyTorch.

API de baixo nível | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API de alto nível| Keras| PyTorch

**As APIs de baixo nível** de ambas as frameworks permitem criar os chamados **grafos computacionais**. Este grafo define como calcular o resultado (normalmente a função de perda) para determinados parâmetros de entrada, e pode ser enviado para processamento na GPU, se estiver disponível. Existem funções para diferenciar este grafo computacional e calcular gradientes, que podem depois ser utilizados para otimizar os parâmetros do modelo.

**As APIs de alto nível** consideram essencialmente as redes neuronais como uma **sequência de camadas**, e facilitam bastante a construção da maioria das redes neuronais. Para treinar o modelo, normalmente é necessário preparar os dados e, em seguida, chamar uma `fit` função que trata do trabalho.

A API de alto nível permite construir redes neuronais típicas muito rapidamente, sem nos preocuparmos com muitos detalhes. Ao mesmo tempo, a API de baixo nível oferece muito mais controlo sobre o processo de treino e, por isso, é bastante utilizada na investigação, quando se trabalha com novas arquiteturas de redes neuronais.

Também é importante compreender que é possível utilizar ambas as APIs em conjunto. Por exemplo, pode desenvolver a arquitetura de uma camada de rede personalizada utilizando a API de baixo nível e, depois, utilizá-la numa rede maior, construída e treinada com a API de alto nível. Ou pode definir uma rede com a API de alto nível como uma sequência de camadas e, em seguida, utilizar o seu próprio ciclo de treino de baixo nível para realizar a otimização. Ambas as APIs utilizam os mesmos conceitos fundamentais e foram concebidas para funcionar bem em conjunto.

## Aprendizagem

Neste curso, disponibilizamos a maior parte dos conteúdos tanto para PyTorch como para TensorFlow. Pode escolher a framework que prefere e consultar apenas os blocos de notas correspondentes. Se não tiver a certeza de qual framework escolher, leia algumas discussões na Internet sobre **PyTorch vs. TensorFlow**. Também pode experimentar ambas as frameworks para as compreender melhor.

Sempre que possível, utilizaremos APIs de alto nível, por uma questão de simplicidade. No entanto, acreditamos que é importante compreender como funcionam as redes neuronais desde os princípios básicos. Por isso, começamos por trabalhar com a API de baixo nível e com tensores. Ainda assim, se quiser avançar rapidamente e não quiser dedicar muito tempo à aprendizagem destes detalhes, pode saltar estas partes e passar diretamente aos blocos de notas sobre a API de alto nível.

## ✍️ Exercícios: frameworks

Continue a sua aprendizagem nos seguintes blocos de notas:

API de baixo nível | Bloco de notas de TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API de alto nível| Keras | *PyTorch Lightning*

Depois de dominar as frameworks, vamos rever o conceito de sobreajustamento.

# Sobreajustamento

O sobreajustamento é um conceito extremamente importante em aprendizagem automática, e é muito importante compreendê-lo corretamente!

Considere o seguinte problema de aproximação de 5 pontos (representados por `x` nos gráficos abaixo):

!linear | sobreajustado
-------------------------|--------------------------
**Modelo linear, 2 parâmetros** | **Modelo não linear, 7 parâmetros**
Erro de treino = 5,3 | Erro de treino = 0
Erro de validação = 5,1 | Erro de validação = 20

* À esquerda, vemos uma boa aproximação por uma linha reta. Como o número de parâmetros é adequado, o modelo capta corretamente a distribuição dos pontos.
* À direita, o modelo é demasiado poderoso. Como temos apenas 5 pontos e o modelo tem 7 parâmetros, consegue ajustar-se de modo a passar por todos os pontos, fazendo com que o erro de treino seja 0. No entanto, isso impede o modelo de compreender o padrão correto subjacente aos dados, pelo que o erro de validação é muito elevado.

É muito importante encontrar o equilíbrio certo entre a complexidade do modelo (número de parâmetros) e o número de amostras de treino.

## Porque ocorre o sobreajustamento

  * Dados de treino insuficientes
  * Modelo demasiado poderoso
  * Demasiado ruído nos dados de entrada

## Como detetar o sobreajustamento

Como pode ver no gráfico acima, é possível detetar o sobreajustamento quando o erro de treino é muito baixo e o erro de validação é elevado. Normalmente, durante o treino, vemos os erros de treino e de validação começarem a diminuir e, a certa altura, o erro de validação pode deixar de diminuir e começar a aumentar. Isso é um sinal de sobreajustamento e indica que provavelmente devemos parar o treino nesse momento (ou, pelo menos, guardar uma cópia do modelo).

sobreajustamento

## Como evitar o sobreajustamento

Se verificar que está a ocorrer sobreajustamento, pode fazer uma das seguintes coisas:

 * Aumentar a quantidade de dados de treino
 * Diminuir a complexidade do modelo
 * Utilizar uma técnica de regularização, como o Dropout, que abordaremos mais adiante.

## Sobreajustamento e compromisso entre viés e variância

O sobreajustamento é, na realidade, um caso de um problema mais genérico da estatística, chamado compromisso entre viés e variância. Se considerarmos as possíveis fontes de erro no nosso modelo, podemos identificar dois tipos de erros:

* **Erros de viés** são causados pela incapacidade do nosso algoritmo para captar corretamente a relação entre os dados de treino. Podem resultar do facto de o nosso modelo não ser suficientemente poderoso (**subajustamento**).
* **Erros de variância**, são causados pelo modelo aproximar o ruído dos dados de entrada em vez de uma relação significativa (**sobreajustamento**).

Durante o treino, o erro de viés diminui (à medida que o nosso modelo aprende a aproximar os dados), e o erro de variância aumenta. É importante parar o treino, manualmente (quando detetamos sobreajustamento) ou automaticamente (introduzindo regularização) para evitar o sobreajustamento.

## Conclusão

Nesta lição, aprendeu as diferenças entre as várias APIs das duas frameworks de IA mais populares, TensorFlow e PyTorch. Além disso, aprendeu sobre um tema muito importante: o sobreajustamento.

## 🚀 Desafio

Nos blocos de notas que acompanham este conteúdo, encontrará «tarefas» no final; percorra os blocos de notas e conclua as tarefas.

## Revisão e estudo autónomo

Pesquise os seguintes temas:

- TensorFlow
- PyTorch
- Sobreajustamento

Faça a si próprio as seguintes perguntas:

- Qual é a diferença entre TensorFlow e PyTorch?
- Qual é a diferença entre sobreajustamento e subajustamento?

## Trabalho prático

Neste trabalho prático, terá de resolver dois problemas de classificação utilizando redes totalmente ligadas, com uma ou várias camadas, em PyTorch ou TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->