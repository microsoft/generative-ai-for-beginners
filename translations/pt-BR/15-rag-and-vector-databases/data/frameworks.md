# Frameworks de redes neurais

Como já aprendemos, para conseguir treinar redes neurais com eficiência, precisamos fazer duas coisas:

* Operar em tensores, por exemplo, multiplicar, somar e calcular algumas funções, como sigmoide ou softmax
* Calcular os gradientes de todas as expressões para realizar a otimização por descida do gradiente



Embora a `numpy` biblioteca possa fazer a primeira parte, precisamos de algum mecanismo para calcular gradientes. Em nosso framework, que desenvolvemos na seção anterior, tivemos que programar manualmente todas as funções derivadas dentro do `backward` método, que faz a retropropagação. Idealmente, um framework deveria nos dar a possibilidade de calcular os gradientes de *qualquer expressão* que possamos definir.

Outra coisa importante é poder realizar cálculos na GPU ou em outras unidades de processamento especializadas, como TPU. O treinamento de redes neurais profundas exige *muitas* operações, e poder paralelizá-las em GPUs é muito importante.

> ✅ O termo 'paralelizar' significa distribuir os cálculos entre vários dispositivos.

Atualmente, os dois frameworks de redes neurais mais populares são TensorFlow e PyTorch. Ambos oferecem uma API de baixo nível para operar com tensores tanto na CPU quanto na GPU. Além da API de baixo nível, também há uma API de nível mais alto, chamada Keras e PyTorch Lightning, respectivamente.

API de baixo nível | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API de alto nível| Keras| PyTorch

**As APIs de baixo nível** em ambos os frameworks permitem criar os chamados **grafos computacionais**. Esse grafo define como calcular a saída (geralmente a função de perda) com os parâmetros de entrada fornecidos, e pode ser enviado para processamento na GPU, se disponível. Há funções para diferenciar esse grafo computacional e calcular gradientes, que podem então ser usados para otimizar os parâmetros do modelo.

**As APIs de alto nível** consideram as redes neurais basicamente como uma **sequência de camadas**, e facilitam muito a construção da maioria das redes neurais. Para treinar o modelo, geralmente é preciso preparar os dados e, em seguida, chamar uma `fit` função para fazer o trabalho.

A API de alto nível permite construir redes neurais típicas muito rapidamente, sem se preocupar com muitos detalhes. Ao mesmo tempo, a API de baixo nível oferece muito mais controle sobre o processo de treinamento e, por isso, é bastante usada em pesquisas, quando se trabalha com novas arquiteturas de redes neurais.

Também é importante entender que você pode usar as duas APIs em conjunto. Por exemplo, é possível desenvolver a arquitetura de uma camada de rede própria usando a API de baixo nível e, depois, usá-la dentro de uma rede maior, construída e treinada com a API de alto nível. Ou você pode definir uma rede usando a API de alto nível como uma sequência de camadas e, em seguida, usar seu próprio ciclo de treinamento de baixo nível para realizar a otimização. As duas APIs usam os mesmos conceitos básicos subjacentes e foram projetadas para funcionar bem em conjunto.

## Aprendizagem

Neste curso, oferecemos a maior parte do conteúdo tanto para PyTorch quanto para TensorFlow. Você pode escolher o framework de sua preferência e estudar apenas os notebooks correspondentes. Se não tiver certeza de qual framework escolher, leia algumas discussões na internet sobre **PyTorch versus TensorFlow**. Você também pode conhecer os dois frameworks para entendê-los melhor.

Sempre que possível, usaremos APIs de alto nível para simplificar. No entanto, acreditamos que é importante entender como as redes neurais funcionam desde os fundamentos; por isso, no início, começaremos trabalhando com a API de baixo nível e tensores. Porém, se quiser avançar rapidamente e não quiser dedicar muito tempo ao aprendizado desses detalhes, você pode pular essa parte e ir direto para os notebooks sobre a API de alto nível.

## ✍️ Exercícios: frameworks

Continue seus estudos nos seguintes notebooks:

API de baixo nível | Notebook de TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API de alto nível| Keras | *PyTorch Lightning*

Depois de dominar os frameworks, vamos revisar o conceito de sobreajuste.

# Sobreajuste

O sobreajuste é um conceito extremamente importante em aprendizado de máquina, e é muito importante entendê-lo corretamente!

Considere o seguinte problema de aproximação de 5 pontos (representados por `x` nos gráficos abaixo):

!linear | sobreajustado
-------------------------|--------------------------
**Modelo linear, 2 parâmetros** | **Modelo não linear, 7 parâmetros**
Erro de treinamento = 5.3 | Erro de treinamento = 0
Erro de validação = 5.1 | Erro de validação = 20

* À esquerda, vemos uma boa aproximação por uma linha reta. Como o número de parâmetros é adequado, o modelo consegue captar corretamente a ideia por trás da distribuição dos pontos.
* À direita, o modelo é poderoso demais. Como temos apenas 5 pontos e o modelo tem 7 parâmetros, ele pode se ajustar de modo a passar por todos os pontos, fazendo com que o erro de treinamento seja 0. No entanto, isso impede o modelo de entender o padrão correto por trás dos dados; por isso, o erro de validação é muito alto.

É muito importante encontrar o equilíbrio certo entre a complexidade do modelo (número de parâmetros) e o número de amostras de treinamento.

## Por que ocorre o sobreajuste

  * Poucos dados de treinamento
  * Modelo poderoso demais
  * Muito ruído nos dados de entrada

## Como detectar o sobreajuste

Como você pode ver no gráfico acima, é possível detectar o sobreajuste quando o erro de treinamento é muito baixo e o erro de validação é alto. Normalmente, durante o treinamento, vemos os erros de treinamento e de validação começarem a diminuir; em determinado momento, o erro de validação pode parar de diminuir e começar a aumentar. Isso será um sinal de sobreajuste e um indicativo de que provavelmente devemos parar o treinamento nesse momento (ou pelo menos salvar uma cópia do modelo).

sobreajuste

## Como evitar o sobreajuste

Se você perceber que está ocorrendo sobreajuste, pode fazer uma das seguintes coisas:

 * Aumentar a quantidade de dados de treinamento
 * Diminuir a complexidade do modelo
 * Usar alguma técnica de regularização, como Dropout, que veremos mais adiante.

## Sobreajuste e compromisso viés-variância

Na verdade, o sobreajuste é um caso de um problema mais geral da estatística chamado compromisso viés-variância. Se considerarmos as possíveis fontes de erro em nosso modelo, veremos dois tipos de erro:

* **Erros de viés** são causados pela incapacidade do nosso algoritmo de captar corretamente a relação entre os dados de treinamento. Isso pode ocorrer porque nosso modelo não é poderoso o suficiente (**subajuste**).
* **Erros de variância**, são causados pelo modelo aproximar o ruído nos dados de entrada em vez de uma relação significativa (**sobreajuste**).

Durante o treinamento, o erro de viés diminui (à medida que nosso modelo aprende a aproximar os dados), enquanto o erro de variância aumenta. É importante parar o treinamento — manualmente (quando detectamos o sobreajuste) ou automaticamente (introduzindo regularização) — para evitar o sobreajuste.

## Conclusão

Nesta lição, você aprendeu sobre as diferenças entre as várias APIs dos dois frameworks de IA mais populares, TensorFlow e PyTorch. Além disso, aprendeu sobre um tópico muito importante: o sobreajuste.

## 🚀 Desafio

Nos notebooks que acompanham o curso, você encontrará 'tarefas' no final; percorra os notebooks e conclua as tarefas.

## Revisão e estudo individual

Pesquise os seguintes tópicos:

- TensorFlow
- PyTorch
- Sobreajuste

Faça a si mesmo as seguintes perguntas:

- Qual é a diferença entre TensorFlow e PyTorch?
- Qual é a diferença entre sobreajuste e subajuste?

## Tarefa

Neste laboratório, você deverá resolver dois problemas de classificação usando redes totalmente conectadas de uma e várias camadas com PyTorch ou TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->