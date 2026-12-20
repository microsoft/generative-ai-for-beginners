# Introduction aux réseaux de neurones. Perceptron multicouche

Dans la section précédente, vous avez découvert le modèle de réseau de neurones le plus simple : le perceptron à une couche, un modèle linéaire de classification binaire.

Dans cette section, nous allons étendre ce modèle pour en faire un cadre plus flexible, qui nous permettra de :

* effectuer **une classification multiclasse** en plus de la classification binaire
* résoudre **des problèmes de régression** en plus des problèmes de classification
* séparer des classes qui ne sont pas linéairement séparables

Nous allons également développer notre propre cadre modulaire en Python, qui nous permettra de construire différentes architectures de réseaux de neurones.

## Formalisation de l’apprentissage automatique

Commençons par formaliser le problème d’apprentissage automatique. Supposons que nous disposions d’un jeu de données d’entraînement **X** avec les étiquettes **Y**, et que nous devions construire un modèle *f* qui produira les prédictions les plus précises possible. La qualité des prédictions est mesurée par la **fonction de perte** &lagran;. Les fonctions de perte suivantes sont souvent utilisées :

* Pour un problème de régression, lorsque nous devons prédire un nombre, nous pouvons utiliser l’ **erreur absolue** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|ou l’ **erreur quadratique** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pour la classification, nous utilisons la **perte 0-1** (qui est essentiellement équivalente à la **précision** du modèle)ou la **perte logistique**.

Pour le perceptron à une couche, la fonction *f* était définie comme une fonction linéaire *f(x)=wx+b* (où *w* est la matrice des poids, *x* est le vecteur des caractéristiques d’entrée et *b* est le vecteur de biais). Pour différentes architectures de réseaux de neurones, cette fonction peut prendre une forme plus complexe.

> Dans le cas de la classification, il est souvent souhaitable que le réseau fournisse en sortie les probabilités des classes correspondantes. Pour convertir des nombres quelconques en probabilités (par exemple, pour normaliser la sortie), nous utilisons souvent la fonction **softmax** et la fonction &sigma;, tandis que la fonction *f* devient *f(x)=&sigma;(wx+b)*

Dans la définition de *f* ci-dessus, *w* et *b* sont appelés les **paramètres** &theta;=⟨*w,b*⟩. À partir du jeu de données ⟨**X**,**Y**⟩, nous pouvons calculer l’erreur globale sur l’ensemble du jeu de données en fonction des paramètres &theta;.

> ✅ **L’objectif de l’entraînement d’un réseau de neurones est de minimiser l’erreur en faisant varier les paramètres &theta;**

## Optimisation par descente de gradient

Il existe une méthode bien connue d’optimisation de fonction appelée **descente de gradient**. L’idée est que nous pouvons calculer une dérivée (que l’on appelle, dans le cas multidimensionnel, le **gradient**) de la fonction de perte par rapport aux paramètres, puis faire varier les paramètres de façon à réduire l’erreur. Cela peut se formaliser ainsi :

* Initialiser les paramètres avec des valeurs aléatoires quelconques w<sup>(0)</sup>, b<sup>(0)</sup>
* Répéter plusieurs fois l’étape suivante :
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Pendant l’entraînement, les étapes d’optimisation sont censées être calculées en tenant compte de l’ensemble du jeu de données (rappelez-vous que la perte est calculée comme une somme sur tous les exemples d’entraînement). Cependant, dans la pratique, nous prenons de petits sous-ensembles du jeu de données, appelés **mini-lots**, , et calculons les gradients à partir d’un sous-ensemble des données. Comme ce sous-ensemble est choisi aléatoirement à chaque fois, cette méthode est appelée **descente de gradient stochastique** (SGD).

## Perceptrons multicouches et rétropropagation

Comme nous l’avons vu plus haut, un réseau à une couche peut classer des classes linéairement séparables. Pour construire un modèle plus riche, nous pouvons combiner plusieurs couches du réseau. Mathématiquement, cela signifie que la fonction *f* aurait une forme plus complexe et serait calculée en plusieurs étapes :
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Ici, &alpha; est une **fonction d’activation non linéaire**, &sigma; est une fonction softmax, et les paramètres &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

L’algorithme de descente de gradient resterait le même, mais le calcul des gradients serait plus difficile. En appliquant la règle de dérivation en chaîne, nous pouvons calculer les dérivées comme suit :

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ La règle de dérivation en chaîne sert à calculer les dérivées de la fonction de perte par rapport aux paramètres.

Notez que la partie la plus à gauche de toutes ces expressions est identique ; nous pouvons donc calculer efficacement les dérivées en partant de la fonction de perte et en remontant le graphe de calcul. C’est pourquoi la méthode d’entraînement d’un perceptron multicouche est appelée **rétropropagation**, ou « backprop ».



> À FAIRE : citation de l’image

> ✅ Nous étudierons la rétropropagation beaucoup plus en détail dans l’exemple de notre notebook.  

## Conclusion

Dans cette leçon, nous avons créé notre propre bibliothèque de réseaux de neurones et l’avons utilisée pour une tâche simple de classification en deux dimensions.

## 🚀 Défi

Dans le notebook associé, vous allez implémenter votre propre cadre pour construire et entraîner des perceptrons multicouches. Vous pourrez ainsi observer en détail le fonctionnement des réseaux de neurones modernes.

Ouvrez le notebook OwnFramework et suivez les étapes.



## Révision et étude autonome

La rétropropagation est un algorithme couramment utilisé en IA et en apprentissage automatique ; il mérite d’être étudié plus en détail.

## Devoir

Dans ce laboratoire, vous devez utiliser le cadre que vous avez construit dans cette leçon pour résoudre le problème de classification des chiffres manuscrits MNIST.

* Instructions
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->