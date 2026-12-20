# Frameworks de redes neuronales

Como ya hemos aprendido, para poder entrenar redes neuronales de forma eficiente necesitamos hacer dos cosas:

* Operar con tensores, por ejemplo, multiplicarlos, sumarlos y calcular algunas funciones como sigmoid o softmax
* Calcular los gradientes de todas las expresiones para realizar la optimización por descenso de gradiente



Aunque la `numpy` biblioteca puede encargarse de la primera parte, necesitamos algún mecanismo para calcular los gradientes. En el framework que desarrollamos en la sección anterior, tuvimos que programar manualmente todas las funciones derivadas dentro del `backward` método, que realiza la retropropagación. Lo ideal sería que un framework nos diera la posibilidad de calcular los gradientes de *cualquier expresión* que podamos definir.

Otro aspecto importante es poder realizar cálculos en una GPU o en cualquier otra unidad de cálculo especializada, como una TPU. El entrenamiento de redes neuronales profundas requiere *muchos* cálculos, y poder paralelizarlos en GPU es muy importante.

> ✅ El término «paralelizar» significa distribuir los cálculos entre varios dispositivos.

Actualmente, los dos frameworks de redes neuronales más populares son TensorFlow y PyTorch. Ambos ofrecen una API de bajo nivel para operar con tensores tanto en CPU como en GPU. Además de la API de bajo nivel, también hay API de nivel superior, llamadas Keras y PyTorch Lightning, respectivamente.

API de bajo nivel | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API de nivel superior| Keras| Pytorch

**Las API de bajo nivel** de ambos frameworks permiten crear los llamados **grafos computacionales**. Este grafo define cómo calcular la salida (normalmente, la función de pérdida) a partir de los parámetros de entrada dados, y se puede enviar para que se calcule en la GPU, si está disponible. Hay funciones para derivar este grafo computacional y calcular los gradientes, que luego pueden usarse para optimizar los parámetros del modelo.

**Las API de nivel superior** consideran las redes neuronales, en gran medida, como una **secuencia de capas**, y facilitan mucho la construcción de la mayoría de las redes neuronales. Para entrenar el modelo, normalmente hay que preparar los datos y luego llamar a una `fit` función que haga el trabajo.

La API de nivel superior permite construir redes neuronales típicas muy rápidamente, sin preocuparse por muchos detalles. Al mismo tiempo, la API de bajo nivel ofrece mucho más control sobre el proceso de entrenamiento, por lo que se usa mucho en investigación, cuando se trabaja con arquitecturas nuevas de redes neuronales.

También es importante entender que se pueden usar ambas API en conjunto; por ejemplo, puedes desarrollar la arquitectura de una capa de red propia usando la API de bajo nivel y luego usarla dentro de una red más grande construida y entrenada con la API de nivel superior. O puedes definir una red con la API de nivel superior como una secuencia de capas y luego usar tu propio bucle de entrenamiento de bajo nivel para realizar la optimización. Ambas API utilizan los mismos conceptos básicos subyacentes y están diseñadas para funcionar bien juntas.

## Aprendizaje

En este curso, ofrecemos la mayor parte del contenido tanto para PyTorch como para TensorFlow. Puedes elegir el framework que prefieras y consultar solo los cuadernos correspondientes. Si no tienes claro qué framework elegir, lee algunos debates en Internet sobre **PyTorch frente a TensorFlow**. También puedes echar un vistazo a ambos frameworks para comprenderlos mejor.

Siempre que sea posible, usaremos API de nivel superior por simplicidad. Sin embargo, creemos que es importante entender cómo funcionan las redes neuronales desde sus fundamentos, así que al principio empezaremos trabajando con la API de bajo nivel y con tensores. No obstante, si quieres avanzar rápidamente y no quieres dedicar mucho tiempo a aprender estos detalles, puedes omitirlos e ir directamente a los cuadernos sobre API de nivel superior.

## ✍️ Ejercicios: frameworks

Continúa aprendiendo con los siguientes cuadernos:

API de bajo nivel | Cuaderno de TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API de nivel superior| Keras | *PyTorch Lightning*

Después de dominar los frameworks, repasemos el concepto de sobreajuste.

# Sobreajuste

El sobreajuste es un concepto extremadamente importante en el aprendizaje automático, y es muy importante entenderlo bien!

Considera el siguiente problema de aproximar 5 puntos (representados por `x` en los gráficos de abajo):

!lineal | sobreajustado
-------------------------|--------------------------
**Modelo lineal, 2 parámetros** | **Modelo no lineal, 7 parámetros**
Error de entrenamiento = 5.3 | Error de entrenamiento = 0
Error de validación = 5.1 | Error de validación = 20

* A la izquierda vemos una buena aproximación con una línea recta. Como el número de parámetros es adecuado, el modelo capta correctamente la idea que subyace a la distribución de los puntos.
* A la derecha, el modelo es demasiado potente. Como solo tenemos 5 puntos y el modelo tiene 7 parámetros, puede ajustarse de tal manera que pase por todos los puntos, haciendo que el error de entrenamiento sea 0. Sin embargo, esto impide que el modelo comprenda el patrón correcto que subyace a los datos, por lo que el error de validación es muy alto.

Es muy importante encontrar el equilibrio adecuado entre la complejidad del modelo (número de parámetros) y el número de muestras de entrenamiento.

## Por qué se produce el sobreajuste

  * No hay suficientes datos de entrenamiento
  * Modelo demasiado potente
  * Demasiado ruido en los datos de entrada

## Cómo detectar el sobreajuste

Como puedes ver en el gráfico anterior, el sobreajuste se puede detectar cuando el error de entrenamiento es muy bajo y el error de validación es alto. Normalmente, durante el entrenamiento veremos que tanto el error de entrenamiento como el de validación empiezan a disminuir; luego, en algún momento, el error de validación podría dejar de disminuir y empezar a aumentar. Esto será una señal de sobreajuste e indicará que probablemente deberíamos detener el entrenamiento en ese momento (o, al menos, guardar una instantánea del modelo).

sobreajuste

## Cómo evitar el sobreajuste

Si observas que se produce sobreajuste, puedes hacer una de las siguientes cosas:

 * Aumentar la cantidad de datos de entrenamiento
 * Reducir la complejidad del modelo
 * Usar alguna técnica de regularización, como Dropout, que veremos más adelante.

## Sobreajuste y equilibrio entre sesgo y varianza

En realidad, el sobreajuste es un caso de un problema más general de estadística llamado equilibrio entre sesgo y varianza. Si consideramos las posibles fuentes de error de nuestro modelo, podemos ver dos tipos de errores:

* **Errores de sesgo** se deben a que nuestro algoritmo no es capaz de captar correctamente la relación entre los datos de entrenamiento. Esto puede deberse a que nuestro modelo no es lo bastante potente (**subajuste**).
* **Errores de varianza**, que se producen cuando el modelo aproxima el ruido de los datos de entrada en lugar de una relación significativa (**sobreajuste**).

Durante el entrenamiento, el error de sesgo disminuye (a medida que nuestro modelo aprende a aproximar los datos), y el error de varianza aumenta. Es importante detener el entrenamiento, ya sea manualmente (cuando detectamos sobreajuste) o automáticamente (al introducir regularización) para evitar el sobreajuste.

## Conclusión

En esta lección, aprendiste las diferencias entre las distintas API de los dos frameworks de IA más populares, TensorFlow y PyTorch. Además, aprendiste sobre un tema muy importante: el sobreajuste.

## 🚀 Desafío

En los cuadernos adjuntos encontrarás «tareas» al final; completa los cuadernos y resuelve las tareas.

## Repaso y estudio autónomo

Investiga los siguientes temas:

- TensorFlow
- PyTorch
- Sobreajuste

Hazte las siguientes preguntas:

- ¿Cuál es la diferencia entre TensorFlow y PyTorch?
- ¿Cuál es la diferencia entre el sobreajuste y el subajuste?

## Tarea

En este laboratorio, se te pide resolver dos problemas de clasificación usando redes totalmente conectadas de una o varias capas con PyTorch o TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->