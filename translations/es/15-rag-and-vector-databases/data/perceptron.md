# Introducción a las redes neuronales: perceptrón

Uno de los primeros intentos de implementar algo parecido a una red neuronal moderna fue realizado por Frank Rosenblatt, del Laboratorio Aeronáutico de Cornell, en 1957. Se trataba de una implementación de hardware llamada «Mark-1», diseñada para reconocer figuras geométricas primitivas, como triángulos, cuadrados y círculos.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/es/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/es/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Imágenes de Wikipedia

Una imagen de entrada se representaba mediante una matriz de fotocélulas de 20 × 20, por lo que la red neuronal tenía 400 entradas y una salida binaria. Una red sencilla contenía una neurona, también llamada **unidad lógica de umbral**. Los pesos de la red neuronal actuaban como potenciómetros que requerían un ajuste manual durante la fase de entrenamiento.

> ✅ Un potenciómetro es un dispositivo que permite al usuario ajustar la resistencia de un circuito.

> The New York Times escribió sobre el perceptrón en aquella época: *el embrión de una computadora electrónica que [the Navy] se espera que pueda caminar, hablar, ver, escribir, reproducirse y ser consciente de su existencia.*

## Modelo de perceptrón

Supongamos que tenemos N características en nuestro modelo, en cuyo caso el vector de entrada sería un vector de tamaño N. Un perceptrón es un modelo de **clasificación binaria** , es decir, puede distinguir entre dos clases de datos de entrada. Supondremos que para cada vector de entrada x, la salida de nuestro perceptrón sería +1 o -1, según la clase. La salida se calculará con la fórmula:

y(x) = f(w<sup>T</sup>x)

donde f es una función de activación escalón

## Entrenamiento del perceptrón

Para entrenar un perceptrón, necesitamos encontrar un vector de pesos w que clasifique correctamente la mayoría de los valores, es decir, que dé como resultado el menor **error**. Este error se define mediante el **criterio del perceptrón** de la siguiente manera:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

donde:

* la suma se toma sobre aquellos puntos de datos de entrenamiento i que dan como resultado una clasificación incorrecta
* x<sub>i</sub> es el dato de entrada, y t<sub>i</sub> es -1 o +1 para los ejemplos negativos y positivos, respectivamente.

Este criterio se considera una función de los pesos w, y necesitamos minimizarlo. A menudo se utiliza un método llamado **descenso del gradiente** , en el que comenzamos con unos pesos iniciales w<sup>(0)</sup>, y luego, en cada paso, actualizamos los pesos según la fórmula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Aquí &eta; es la llamada **tasa de aprendizaje**, y &nabla;E(w) denota el **gradiente** de E. Después de calcular el gradiente, obtenemos

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

El algoritmo en Python es así:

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

## Conclusión

En esta lección, aprendiste sobre el perceptrón, que es un modelo de clasificación binaria, y sobre cómo entrenarlo mediante un vector de pesos.

## 🚀 Desafío

Si quieres intentar crear tu propio perceptrón, prueba este laboratorio de Microsoft Learn, que utiliza el diseñador de Azure ML


## Repaso y estudio autónomo

Para ver cómo podemos usar el perceptrón para resolver un problema sencillo y también problemas de la vida real, y continuar aprendiendo, ve al cuaderno sobre perceptrones.

Aquí tienes también un artículo interesante sobre los perceptrones.

## Tarea

En esta lección, implementamos un perceptrón para una tarea de clasificación binaria y lo usamos para clasificar dos dígitos escritos a mano. En este laboratorio, se te pide resolver por completo el problema de clasificación de dígitos, es decir, determinar qué dígito es más probable que corresponda a una imagen dada.

* Instrucciones
* Cuaderno

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->