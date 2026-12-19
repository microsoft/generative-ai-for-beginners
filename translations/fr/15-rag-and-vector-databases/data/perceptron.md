# Introduction aux réseaux de neurones : perceptron

L’une des premières tentatives de mise en œuvre d’un système semblable à un réseau de neurones moderne a été réalisée par Frank Rosenblatt, du Cornell Aeronautical Laboratory, en 1957. Il s’agissait d’une mise en œuvre matérielle appelée « Mark-1 », conçue pour reconnaître des formes géométriques élémentaires, telles que des triangles, des carrés et des cercles.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/fr/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/fr/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Images provenant de Wikipédia

Une image d’entrée était représentée par un réseau de 20 × 20 cellules photoélectriques ; le réseau de neurones avait donc 400 entrées et une sortie binaire. Un réseau simple contenait un neurone, également appelé une **unité logique à seuil**. Les poids du réseau de neurones agissaient comme des potentiomètres qui devaient être réglés manuellement pendant la phase d’entraînement.

> ✅ Un potentiomètre est un dispositif qui permet à l’utilisateur de régler la résistance d’un circuit.

> À l’époque, le New York Times écrivait à propos du perceptron : *l’embryon d’un ordinateur électronique qui [the Navy] devrait pouvoir marcher, parler, voir, écrire, se reproduire et être conscient de son existence.*

## Modèle du perceptron

Supposons que notre modèle comporte N caractéristiques, auquel cas le vecteur d’entrée serait de taille N. Un perceptron est un **modèle de classification binaire** , c’est-à-dire qu’il peut distinguer deux classes de données d’entrée. Nous supposerons que, pour chaque vecteur d’entrée x, la sortie de notre perceptron sera soit +1, soit -1, selon la classe. La sortie sera calculée à l’aide de la formule :

y(x) = f(w<sup>T</sup>x)

où f est une fonction d’activation à seuil

## Entraînement du perceptron

Pour entraîner un perceptron, nous devons trouver un vecteur de poids w qui classe correctement la plupart des valeurs, c’est-à-dire qui donne la plus petite **erreur**. Cette erreur est définie par le **critère du perceptron** de la manière suivante :

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

où :

* la somme porte sur les points de données d’entraînement i qui sont mal classés
* x<sub>i</sub> est la donnée d’entrée, et t<sub>i</sub> vaut soit -1, soit +1 pour les exemples négatifs et positifs, respectivement.

Ce critère est considéré comme une fonction des poids w, et nous devons le minimiser. Souvent, on utilise une méthode appelée **descente de gradient** est utilisée, où l’on commence avec des poids initiaux w<sup>(0)</sup>, puis, à chaque étape, on met à jour les poids selon la formule :

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Ici &eta; est le **taux d’apprentissage**, et &nabla;E(w) désigne le **gradient** de E. Après avoir calculé le gradient, on obtient

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

L’algorithme en Python se présente ainsi :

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

Dans cette leçon, vous avez découvert le perceptron, un modèle de classification binaire, ainsi que la manière de l’entraîner à l’aide d’un vecteur de poids.

## 🚀 Défi

Si vous souhaitez essayer de créer votre propre perceptron, testez ce labo sur Microsoft Learn, qui utilise le concepteur Azure ML.


## Révision et étude autonome

Pour voir comment utiliser le perceptron afin de résoudre un problème simple ainsi que des problèmes du monde réel, et pour poursuivre votre apprentissage, consultez le notebook Perceptron.

Voici également un article intéressant sur les perceptrons.

## Devoir

Dans cette leçon, nous avons mis en œuvre un perceptron pour une tâche de classification binaire, puis nous l’avons utilisé pour distinguer deux chiffres manuscrits. Dans ce labo, vous devez résoudre entièrement le problème de classification des chiffres, c’est-à-dire déterminer quel chiffre correspond le plus probablement à une image donnée.

* Instructions
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->