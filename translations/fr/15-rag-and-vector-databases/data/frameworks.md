# Frameworks de réseaux de neurones

Comme nous l’avons déjà appris, pour pouvoir entraîner efficacement des réseaux de neurones, nous devons faire deux choses :

* Effectuer des opérations sur les tenseurs, par exemple les multiplier, les additionner et calculer certaines fonctions telles que sigmoid ou softmax
* Calculer les gradients de toutes les expressions afin d’effectuer une optimisation par descente de gradient



Bien que la `numpy` bibliothèque puisse effectuer la première partie, nous avons besoin d’un mécanisme pour calculer les gradients. Dans le framework que nous avons développé dans la section précédente, nous devions programmer manuellement toutes les fonctions dérivées dans la `backward` méthode, qui effectue la rétropropagation. Idéalement, un framework devrait nous permettre de calculer les gradients de *n’importe quelle expression* que nous pouvons définir.

Un autre aspect important est de pouvoir effectuer des calculs sur GPU ou sur toute autre unité de calcul spécialisée, telle qu’un TPU. L’entraînement des réseaux de neurones profonds nécessite *beaucoup* de calculs, et il est très important de pouvoir les paralléliser sur des GPU.

> ✅ Le terme « paralléliser » signifie répartir les calculs sur plusieurs appareils.

Actuellement, les deux frameworks de réseaux neuronaux les plus populaires sont TensorFlow et PyTorch. Tous deux fournissent une API de bas niveau permettant d’effectuer des opérations sur des tenseurs aussi bien sur CPU que sur GPU. Au-dessus de cette API de bas niveau se trouve également une API de plus haut niveau, appelée respectivement Keras et PyTorch Lightning.

API de bas niveau | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API de haut niveau| Keras| Pytorch

**Les API de bas niveau** des deux frameworks vous permettent de créer ce que l’on appelle des **graphes de calcul**. Ce graphe définit la manière de calculer la sortie (généralement la fonction de perte) à partir des paramètres d’entrée fournis. Il peut être transmis au GPU pour être calculé, si celui-ci est disponible. Il existe des fonctions permettant de dériver ce graphe de calcul et de calculer les gradients, qui peuvent ensuite servir à optimiser les paramètres du modèle.

**Les API de haut niveau** considèrent plutôt les réseaux de neurones comme une **suite de couches**, et facilitent grandement la construction de la plupart des réseaux de neurones. L’entraînement du modèle nécessite généralement de préparer les données, puis d’appeler une `fit` fonction qui s’en charge.

L’API de haut niveau permet de construire très rapidement des réseaux de neurones classiques sans se soucier d’un grand nombre de détails. Dans le même temps, l’API de bas niveau offre un bien meilleur contrôle du processus d’entraînement et est donc très utilisée en recherche, lorsqu’on travaille sur de nouvelles architectures de réseaux de neurones.

Il est également important de comprendre que vous pouvez utiliser les deux API conjointement. Par exemple, vous pouvez développer votre propre architecture de couche de réseau à l’aide de l’API de bas niveau, puis l’utiliser au sein d’un réseau plus vaste construit et entraîné avec l’API de haut niveau. Ou encore, vous pouvez définir un réseau à l’aide de l’API de haut niveau sous la forme d’une suite de couches, puis utiliser votre propre boucle d’entraînement de bas niveau pour effectuer l’optimisation. Les deux API reposent sur les mêmes concepts fondamentaux et sont conçues pour fonctionner efficacement ensemble.

## Apprentissage

Dans ce cours, nous proposons la plupart des contenus à la fois pour PyTorch et TensorFlow. Vous pouvez choisir le framework que vous préférez et ne suivre que les notebooks correspondants. Si vous ne savez pas quel framework choisir, consultez les discussions en ligne sur le sujet **PyTorch ou TensorFlow**. Vous pouvez également essayer les deux frameworks pour mieux les comprendre.

Dans la mesure du possible, nous utiliserons des API de haut niveau par souci de simplicité. Cependant, nous pensons qu’il est important de comprendre le fonctionnement des réseaux de neurones depuis les bases. C’est pourquoi nous commencerons par travailler avec l’API de bas niveau et les tenseurs. Toutefois, si vous souhaitez avancer rapidement sans consacrer beaucoup de temps à l’apprentissage de ces détails, vous pouvez les ignorer et passer directement aux notebooks consacrés aux API de haut niveau.

## ✍️ Exercices : frameworks

Poursuivez votre apprentissage dans les notebooks suivants :

API de bas niveau | Notebook TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API de haut niveau| Keras | *PyTorch Lightning*

Après avoir maîtrisé les frameworks, revenons sur la notion de surapprentissage.

# Surapprentissage

Le surapprentissage est un concept extrêmement important en apprentissage automatique, et il est essentiel de bien le comprendre!

Considérons le problème suivant : approximer 5 points (représentés par `x` sur les graphiques ci-dessous):

!linéaire | surajusté
-------------------------|--------------------------
**Modèle linéaire, 2 paramètres** | **Modèle non linéaire, 7 paramètres**
Erreur d’entraînement = 5.3 | Erreur d’entraînement = 0
Erreur de validation = 5.1 | Erreur de validation = 20

* À gauche, on voit une bonne approximation par une droite. Le nombre de paramètres étant adéquat, le modèle saisit correctement la répartition des points.
* À droite, le modèle est trop puissant. Comme nous n’avons que 5 points et que le modèle possède 7 paramètres, il peut s’ajuster de manière à passer par tous les points, ce qui donne une erreur d’entraînement égale à 0. Cependant, cela empêche le modèle de comprendre le véritable motif présent dans les données ; l’erreur de validation est donc très élevée.

Il est très important de trouver le juste équilibre entre la complexité du modèle (le nombre de paramètres) et le nombre d’exemples d’entraînement.

## Pourquoi le surapprentissage se produit

  * Pas assez de données d’entraînement
  * Modèle trop puissant
  * Trop de bruit dans les données d’entrée

## Comment détecter le surapprentissage

Comme vous pouvez le voir sur le graphique ci-dessus, on peut détecter le surapprentissage lorsque l’erreur d’entraînement est très faible et l’erreur de validation élevée. En général, pendant l’entraînement, les erreurs d’entraînement et de validation commencent toutes deux à diminuer, puis, à un moment donné, l’erreur de validation peut cesser de diminuer et commencer à augmenter. Cela indique un surapprentissage et signifie qu’il faudrait probablement arrêter l’entraînement à ce stade (ou au moins enregistrer un instantané du modèle).

surapprentissage

## Comment prévenir le surapprentissage

Si vous constatez un surapprentissage, vous pouvez faire l’une des choses suivantes :

 * Augmenter la quantité de données d’entraînement
 * Réduire la complexité du modèle
 * Utiliser une technique de régularisation, telle que Dropout, que nous étudierons plus tard.

## Surapprentissage et compromis biais-variance

Le surapprentissage est en réalité un cas particulier d’un problème plus général en statistique appelé compromis biais-variance. Si nous examinons les sources possibles d’erreur dans notre modèle, nous pouvons distinguer deux types d’erreurs :

* **Les erreurs de biais** sont dues au fait que notre algorithme ne parvient pas à saisir correctement la relation entre les données d’entraînement. Cela peut s’expliquer par le fait que notre modèle n’est pas assez puissant (**sous-apprentissage**).
* **Les erreurs de variance**, sont dues au fait que le modèle approxime le bruit présent dans les données d’entrée plutôt qu’une relation significative (**surapprentissage**).

Pendant l’entraînement, l’erreur de biais diminue (à mesure que notre modèle apprend à approximer les données), tandis que l’erreur de variance augmente. Il est important d’arrêter l’entraînement, soit manuellement (lorsque nous détectons un surapprentissage) soit automatiquement (en introduisant une régularisation) - afin de prévenir le surapprentissage.

## Conclusion

Dans cette leçon, vous avez découvert les différences entre les diverses API des deux frameworks d’IA les plus populaires, TensorFlow et PyTorch. Vous avez également étudié un sujet très important : le surapprentissage.

## 🚀 Défi

Dans les notebooks associés, vous trouverez des « tâches » en bas de page ; parcourez les notebooks et effectuez ces tâches.

## Révision et étude autonome

Faites des recherches sur les sujets suivants :

- TensorFlow
- PyTorch
- Surapprentissage

Posez-vous les questions suivantes :

- Quelle est la différence entre TensorFlow et PyTorch ?
- Quelle est la différence entre le surapprentissage et le sous-apprentissage ?

## Devoir

Dans ce laboratoire, vous devez résoudre deux problèmes de classification à l’aide de réseaux entièrement connectés à une ou plusieurs couches, avec PyTorch ou TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->