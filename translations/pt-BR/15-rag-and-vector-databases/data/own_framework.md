# Introdução às redes neurais. Perceptron multicamadas

Na seção anterior, você aprendeu sobre o modelo de rede neural mais simples: o perceptron de uma camada, um modelo linear de classificação em duas classes.

Nesta seção, ampliaremos esse modelo para um sistema mais flexível, que nos permitirá:

* realizar **classificação multiclasse** além da classificação em duas classes
* resolver **problemas de regressão** além de classificação
* separar classes que não são linearmente separáveis

Também desenvolveremos nosso próprio sistema modular em Python, que nos permitirá construir diferentes arquiteturas de redes neurais.

## Formalização do aprendizado de máquina

Vamos começar formalizando o problema de aprendizado de máquina. Suponha que tenhamos um conjunto de dados de treinamento **X** com rótulos **Y**, e que precisemos construir um modelo *f* que faça as previsões mais precisas possíveis. A qualidade das previsões é medida pela **função de perda** &lagran;. As seguintes funções de perda são frequentemente usadas:

* Para um problema de regressão, quando precisamos prever um número, podemos usar o **erro absoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ou o **erro quadrático** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para classificação, usamos a **perda 0-1** (que é essencialmente o mesmo que a **acurácia** do modelo), ou a **perda logística**.

Para o perceptron de uma camada, a função *f* foi definida como uma função linear *f(x)=wx+b* (em que *w* é a matriz de pesos, *x* é o vetor de características de entrada, e *b* é o vetor de vieses). Em diferentes arquiteturas de redes neurais, essa função pode assumir uma forma mais complexa.

> No caso da classificação, muitas vezes é desejável obter as probabilidades das classes correspondentes como saída da rede. Para converter números arbitrários em probabilidades (por exemplo, para normalizar a saída), frequentemente usamos a função **softmax** e a função &sigma;, e a função *f* passa a ser *f(x)=&sigma;(wx+b)*

Na definição de *f* acima, *w* e *b* são chamados de **parâmetros** &theta;=⟨*w,b*⟩. Dado o conjunto de dados ⟨**X**,**Y**⟩, podemos calcular o erro total no conjunto de dados inteiro como uma função dos parâmetros &theta;.

> ✅ **O objetivo do treinamento de uma rede neural é minimizar o erro variando os parâmetros &theta;**

## Otimização por descida do gradiente

Existe um método conhecido de otimização de funções chamado **descida do gradiente**. A ideia é que podemos calcular uma derivada (chamada de **gradiente**) no caso multidimensional, da função de perda em relação aos parâmetros e variar os parâmetros de modo que o erro diminua. Isso pode ser formalizado da seguinte maneira:

* Inicialize os parâmetros com alguns valores aleatórios w<sup>(0)</sup>, b<sup>(0)</sup>
* Repita a seguinte etapa muitas vezes:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Durante o treinamento, as etapas de otimização devem ser calculadas considerando o conjunto de dados inteiro (lembre-se de que a perda é calculada como uma soma de todas as amostras de treinamento). No entanto, na prática usamos pequenas partes do conjunto de dados, chamadas de **minilotes**, e calculamos os gradientes com base em um subconjunto de dados. Como o subconjunto é selecionado aleatoriamente a cada vez, esse método é chamado de **descida estocástica do gradiente** (SGD).

## Perceptrons multicamadas e retropropagação

Uma rede de uma camada, como vimos acima, é capaz de classificar classes linearmente separáveis. Para construir um modelo mais rico, podemos combinar várias camadas da rede. Matematicamente, isso significa que a função *f* assumiria uma forma mais complexa e seria calculada em várias etapas:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Aqui, &alpha; é uma **função de ativação não linear**, &sigma; é uma função softmax, e os parâmetros &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

O algoritmo de descida do gradiente permaneceria o mesmo, mas seria mais difícil calcular os gradientes. Com a regra da cadeia da diferenciação, podemos calcular as derivadas da seguinte forma:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ A regra da cadeia da diferenciação é usada para calcular as derivadas da função de perda em relação aos parâmetros.

Observe que a parte mais à esquerda de todas essas expressões é a mesma e, portanto, podemos calcular as derivadas de forma eficiente começando pela função de perda e seguindo “para trás” pelo grafo computacional. Por isso, o método de treinamento de um perceptron multicamadas é chamado de **retropropagação**, ou “backprop”.



> TODO: citação da imagem

> ✅ Abordaremos a retropropagação com muito mais detalhes no exemplo do nosso notebook.  

## Conclusão

Nesta aula, construímos nossa própria biblioteca de redes neurais e a usamos em uma tarefa simples de classificação bidimensional.

## 🚀 Desafio

No notebook que acompanha esta aula, você implementará seu próprio sistema para construir e treinar perceptrons multicamadas. Você poderá ver em detalhes como as redes neurais modernas funcionam.

Acesse o notebook OwnFramework e trabalhe nele.



## Revisão e estudo individual

A retropropagação é um algoritmo comum usado em IA e aprendizado de máquina, e vale a pena estudá-la com mais detalhes

## Tarefa

Neste laboratório, você deverá usar o sistema que construiu nesta aula para resolver o problema de classificação de dígitos manuscritos MNIST.

* Instruções
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->