# Introducción a las redes neuronales. Perceptrón multicapa

En la sección anterior, aprendiste sobre el modelo de red neuronal más sencillo: el perceptrón de una capa, un modelo lineal de clasificación en dos clases.

En esta sección ampliaremos este modelo para convertirlo en un marco más flexible que nos permita:

* realizar **clasificación multiclase** además de la clasificación en dos clases
* resolver **problemas de regresión** además de los de clasificación
* separar clases que no son linealmente separables

También desarrollaremos nuestro propio marco modular en Python que nos permitirá construir diferentes arquitecturas de redes neuronales.

## Formalización del aprendizaje automático

Empecemos por formalizar el problema del aprendizaje automático. Supongamos que tenemos un conjunto de datos de entrenamiento **X** con etiquetas **Y**, y que necesitamos construir un modelo *f* que haga las predicciones más precisas. La calidad de las predicciones se mide mediante la **función de pérdida** &lagran;. A menudo se utilizan las siguientes funciones de pérdida:

* Para un problema de regresión, cuando necesitamos predecir un número, podemos usar el **error absoluto** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, o el **error cuadrático** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para la clasificación, usamos la **pérdida 0-1** (que es esencialmente lo mismo que la **exactitud** del modelo), o la **pérdida logística**.

Para el perceptrón de una capa, la función *f* se definía como una función lineal *f(x)=wx+b* (aquí *w* es la matriz de pesos, *x* es el vector de características de entrada y *b* es el vector de sesgo). En distintas arquitecturas de redes neuronales, esta función puede tener una forma más compleja.

> En el caso de la clasificación, a menudo es conveniente que la salida de la red sean las probabilidades de las clases correspondientes. Para convertir números arbitrarios en probabilidades ((p. ej., para normalizar la salida)), a menudo usamos la función **softmax** y la función &sigma;, y la función *f* se convierte en *f(x)=&sigma;(wx+b)*

En la definición de *f* anterior, *w* y *b* se denominan **parámetros** &theta;=⟨*w,b*⟩. Dado el conjunto de datos ⟨**X**,**Y**⟩, podemos calcular el error total en todo el conjunto de datos como una función de los parámetros &theta;.

> ✅ **El objetivo del entrenamiento de una red neuronal es minimizar el error variando los parámetros &theta;**

## Optimización mediante descenso del gradiente

Existe un método bien conocido para la optimización de funciones llamado **descenso del gradiente**. La idea es que podemos calcular una derivada (que en el caso multidimensional se llama **gradiente**) de la función de pérdida con respecto a los parámetros, y variarlos de tal manera que el error disminuya. Esto se puede formalizar de la siguiente manera:

* Inicializar los parámetros con algunos valores aleatorios w<sup>(0)</sup>, b<sup>(0)</sup>
* Repetir el siguiente paso muchas veces:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Durante el entrenamiento, se supone que los pasos de optimización se calculan teniendo en cuenta todo el conjunto de datos (recuerda que la pérdida se calcula como una suma sobre todas las muestras de entrenamiento). Sin embargo, en la práctica tomamos pequeñas porciones del conjunto de datos llamadas **minilotes**, y calculamos los gradientes a partir de un subconjunto de datos. Como el subconjunto se elige aleatoriamente cada vez, este método se llama **descenso estocástico del gradiente** (SGD).

## Perceptrones multicapa y retropropagación

Como hemos visto, una red de una capa puede clasificar clases linealmente separables. Para construir un modelo más expresivo, podemos combinar varias capas de la red. Matemáticamente, esto significaría que la función *f* tendría una forma más compleja y se calcularía en varios pasos:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Aquí, &alpha; es una **función de activación no lineal**, &sigma; es una función softmax, y los parámetros &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

El algoritmo de descenso del gradiente seguiría siendo el mismo, pero sería más difícil calcular los gradientes. Aplicando la regla de la cadena, podemos calcular las derivadas de la siguiente manera:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ La regla de la cadena se utiliza para calcular las derivadas de la función de pérdida con respecto a los parámetros.

Observa que la parte situada más a la izquierda de todas esas expresiones es la misma, por lo que podemos calcular eficazmente las derivadas empezando por la función de pérdida y avanzando «hacia atrás» por el grafo computacional. Por eso, el método de entrenamiento de un perceptrón multicapa se llama **retropropagación**, o «backprop».



> POR HACER: cita de la imagen

> ✅ En nuestro ejemplo de cuaderno veremos la retropropagación con mucho más detalle.  

## Conclusión

En esta lección, hemos creado nuestra propia biblioteca de redes neuronales y la hemos utilizado para una sencilla tarea de clasificación bidimensional.

## 🚀 Reto

En el cuaderno adjunto, implementarás tu propio marco para construir y entrenar perceptrones multicapa. Podrás ver en detalle cómo funcionan las redes neuronales modernas.

Continúa con el cuaderno OwnFramework y complétalo.



## Repaso y estudio autónomo

La retropropagación es un algoritmo común utilizado en IA y aprendizaje automático que vale la pena estudiar con más detalle

## Tarea

En este laboratorio, se te pide que utilices el marco que construiste en esta lección para resolver la clasificación de dígitos manuscritos MNIST.

* Instrucciones
* Cuaderno

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->