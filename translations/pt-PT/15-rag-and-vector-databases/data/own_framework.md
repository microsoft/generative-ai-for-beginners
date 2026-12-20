# Introdução às redes neuronais. Perceptrão multicamada

Na secção anterior, aprendeu o modelo de rede neuronal mais simples: o perceptrão de uma camada, um modelo linear de classificação em duas classes.

Nesta secção, vamos alargar este modelo a uma estrutura mais flexível, que nos permitirá:

* realizar **classificação multiclasse** além da classificação em duas classes
* resolver **problemas de regressão** além dos problemas de classificação
* separar classes que não são linearmente separáveis

Também vamos desenvolver a nossa própria estrutura modular em Python, que nos permitirá construir diferentes arquiteturas de redes neuronais.

## Formalização da aprendizagem automática

Comecemos por formalizar o problema da aprendizagem automática. Suponhamos que temos um conjunto de dados de treino **X** com rótulos **Y**, e precisamos de construir um modelo *f* que faça previsões tão precisas quanto possível. A qualidade das previsões é medida pela **função de perda** &lagran;. São frequentemente utilizadas as seguintes funções de perda:

* Para um problema de regressão, em que precisamos de prever um número, podemos usar o **erro absoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ou o **erro quadrático** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para a classificação, usamos a **perda 0-1** (que é essencialmente o mesmo que a **exatidão** do modelo), ou a **perda logística**.

No perceptrão de uma camada, a função *f* era definida como uma função linear *f(x)=wx+b* (aqui, *w* é a matriz de pesos, *x* é o vetor das características de entrada e *b* é o vetor de enviesamento). Para diferentes arquiteturas de redes neuronais, esta função pode assumir uma forma mais complexa.

> No caso da classificação, é muitas vezes desejável obter as probabilidades das classes correspondentes como saída da rede. Para converter números arbitrários em probabilidades (por exemplo, para normalizar a saída), usamos frequentemente a função **softmax** , e a função &sigma;, *f* passa a ser *f(x)=&sigma;(wx+b)*

Na definição de *f* acima, *w* e *b* são designados **parâmetros** &theta;=⟨*w,b*⟩. Dado o conjunto de dados ⟨**X**,**Y**⟩, podemos calcular o erro global em todo o conjunto de dados em função dos parâmetros &theta;.

> ✅ **O objetivo do treino de uma rede neuronal é minimizar o erro, variando os parâmetros &theta;**

## Otimização por descida do gradiente

Existe um método bem conhecido de otimização de funções chamado **descida do gradiente**. A ideia é que podemos calcular uma derivada (designada, no caso multidimensional, por **gradiente**) da função de perda em relação aos parâmetros e variá-los de forma a diminuir o erro. Isto pode ser formalizado da seguinte forma:

* Inicialize os parâmetros com valores aleatórios<sup>(0)</sup>, b<sup>(0)</sup>
* Repita o passo seguinte muitas vezes:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Durante o treino, os passos de otimização devem ser calculados tendo em conta todo o conjunto de dados (lembre-se de que a perda é calculada como uma soma sobre todas as amostras de treino). No entanto, na prática, usamos pequenas porções do conjunto de dados, chamadas **minilotes**, e calculamos os gradientes com base num subconjunto de dados. Como o subconjunto é escolhido aleatoriamente de cada vez, este método é denominado **descida estocástica do gradiente** (SGD).

## Perceptrões multicamada e retropropagação

Uma rede de uma camada, como vimos acima, é capaz de classificar classes linearmente separáveis. Para construir um modelo mais rico, podemos combinar várias camadas da rede. Matematicamente, isso significaria que a função *f* teria uma forma mais complexa e seria calculada em várias etapas:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Aqui, &alpha; é uma **função de ativação não linear**, &sigma; é uma função softmax, e os parâmetros &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

O algoritmo de descida do gradiente manter-se-ia igual, mas seria mais difícil calcular os gradientes. Aplicando a regra da cadeia, podemos calcular as derivadas da seguinte forma:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ A regra da cadeia é utilizada para calcular as derivadas da função de perda em relação aos parâmetros.

Repare que a parte mais à esquerda de todas estas expressões é igual e, por isso, podemos calcular eficazmente as derivadas começando na função de perda e percorrendo «para trás» o grafo computacional. Assim, o método de treino de um perceptrão multicamada é chamado **retropropagação**, ou «backprop».



> A FAZER: citação da imagem

> ✅ Vamos abordar a retropropagação com muito mais detalhe no exemplo do nosso notebook.  

## Conclusão

Nesta lição, criámos a nossa própria biblioteca de redes neuronais e utilizámo-la numa tarefa simples de classificação bidimensional.

## 🚀 Desafio

No notebook que acompanha esta lição, irá implementar a sua própria estrutura para construir e treinar perceptrões multicamada. Poderá ver em detalhe como funcionam as redes neuronais modernas.

Avance para o notebook OwnFramework e trabalhe nele.



## Revisão e estudo autónomo

A retropropagação é um algoritmo comum em IA e aprendizagem automática, que vale a pena estudar com mais detalhe

## Trabalho prático

Neste trabalho prático, terá de utilizar a estrutura que construiu nesta lição para resolver a tarefa de classificação de dígitos manuscritos MNIST.

* Instruções
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->