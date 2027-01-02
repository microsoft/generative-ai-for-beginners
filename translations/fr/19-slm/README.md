# Introduction aux petits modèles de langage pour l’IA générative : guide pour les débutants
L’IA générative est un domaine fascinant de l’intelligence artificielle qui se concentre sur la création de systèmes capables de générer de nouveaux contenus. Ceux-ci peuvent aller du texte et des images à la musique, voire à des environnements virtuels entiers. L’une des applications les plus passionnantes de l’IA générative se trouve dans le domaine des modèles de langage.

## Que sont les petits modèles de langage ?

Un petit modèle de langage (SLM) est une variante réduite d’un grand modèle de langage (LLM), qui reprend bon nombre des principes et techniques architecturaux des LLM, tout en nécessitant nettement moins de ressources informatiques. 

Les SLM constituent un sous-ensemble de modèles de langage conçus pour générer du texte semblable à celui d’un humain. Contrairement à leurs équivalents de plus grande taille, comme GPT-4, les SLM sont plus compacts et plus efficaces, ce qui les rend idéaux pour les applications où les ressources informatiques sont limitées. Malgré leur petite taille, ils peuvent tout de même effectuer diverses tâches. En général, les SLM sont construits en comprimant ou en distillant des LLM, dans le but de conserver une grande partie des fonctionnalités et des capacités linguistiques du modèle d’origine. Cette réduction de la taille du modèle diminue sa complexité globale et rend les SLM plus efficaces en matière d’utilisation de la mémoire et de besoins en calcul. Malgré ces optimisations, les SLM peuvent encore effectuer un large éventail de tâches de traitement du langage naturel (NLP) :

- Génération de texte : créer des phrases ou des paragraphes cohérents et pertinents dans leur contexte.
- Complétion de texte : prédire et compléter des phrases à partir d’une invite donnée.
- Traduction : convertir du texte d’une langue à une autre.
- Résumé : condenser de longs textes en résumés plus courts et plus faciles à assimiler.

Bien que cela implique certains compromis en matière de performances ou de profondeur de compréhension par rapport à leurs équivalents de plus grande taille. 

## Comment fonctionnent les petits modèles de langage ?
Les SLM sont entraînés sur d’immenses volumes de données textuelles. Au cours de l’entraînement, ils apprennent les schémas et les structures de la langue, ce qui leur permet de générer du texte à la fois grammaticalement correct et adapté au contexte. Le processus d’entraînement comprend :

- Collecte des données : réunir de grands jeux de données textuelles provenant de diverses sources.
- Prétraitement : nettoyer et organiser les données afin de les rendre adaptées à l’entraînement.
- Entraînement : utiliser des algorithmes d’apprentissage automatique pour apprendre au modèle à comprendre et à générer du texte.
- Ajustement fin : ajuster le modèle pour améliorer ses performances sur des tâches précises.

Le développement des SLM répond au besoin croissant de modèles déployables dans des environnements aux ressources limitées, tels que les appareils mobiles ou les plateformes d’informatique en périphérie, où les LLM à grande échelle peuvent se révéler peu pratiques en raison de leurs besoins élevés en ressources. En privilégiant l’efficacité, les SLM trouvent un équilibre entre performances et accessibilité, ce qui permet leur utilisation dans davantage de domaines.

![slm](../../../translated_images/fr/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objectifs pédagogiques

Dans cette leçon, nous souhaitons présenter les connaissances relatives aux SLM et les associer à Microsoft Phi-3 afin d’étudier différents scénarios portant sur le contenu textuel, la vision et MoE.

À la fin de cette leçon, vous devriez être en mesure de répondre aux questions suivantes :

- Qu’est-ce qu’un SLM ?
- Quelle est la différence entre un SLM et un LLM ?
- Qu’est-ce que la famille Microsoft Phi-3/3.5 ?
- Comment exécuter l’inférence avec la famille Microsoft Phi-3/3.5 ?

Prêts ? Commençons. Les comparaisons de Phi-3/3.5 ci-dessous restent les objectifs pédagogiques de la leçon
. Les [diagnostic textuel de Foundry Local](#foundry-local-text-diagnostic)
vérifie un modèle Phi mis en cache distinct ; il ne permet pas de réaliser les exercices sur la vision ni sur le
mélange d’experts.

## Différences entre les grands modèles de langage (LLM) et les petits modèles de langage (SLM)

Les LLM et les SLM reposent tous deux sur les principes fondamentaux de l’apprentissage automatique probabiliste et suivent des approches similaires en matière de conception architecturale, de méthodes d’entraînement, de génération de données et d’évaluation des modèles. Plusieurs facteurs clés distinguent toutefois ces deux types de modèles.

## Applications des petits modèles de langage

Les SLM ont de nombreuses applications, notamment :

- Assistants conversationnels : assurer l’assistance à la clientèle et échanger avec les utilisateurs de manière conversationnelle.
- Création de contenu : aider les rédacteurs en générant des idées, voire en rédigeant des articles entiers.
- Éducation : aider les élèves dans leurs travaux d’écriture ou dans l’apprentissage de nouvelles langues.
- Accessibilité : créer des outils destinés aux personnes en situation de handicap, comme des systèmes de synthèse vocale.

**Taille**
  
La taille des modèles constitue l’une des principales différences entre les LLM et les SLM. Les LLM, tels que ChatGPT (GPT-4), peuvent compter environ 1,76 billion de paramètres, tandis que les SLM open source, comme Mistral 7B, sont conçus avec beaucoup moins de paramètres — environ 7 milliards. Cet écart s’explique principalement par les différences d’architecture et de processus d’entraînement des modèles. Par exemple, ChatGPT utilise un mécanisme d’auto-attention dans une architecture encodeur-décodeur, tandis que Mistral 7B utilise une attention à fenêtre glissante, qui permet un entraînement plus efficace dans un modèle uniquement décodeur. Ces différences architecturales ont des conséquences importantes sur la complexité et les performances de ces modèles.

**Compréhension**

Les SLM sont généralement optimisés pour fonctionner dans des domaines précis. Ils sont ainsi très spécialisés, mais peuvent avoir une capacité limitée à fournir une compréhension contextuelle étendue dans plusieurs domaines de connaissance. À l’inverse, les LLM visent à simuler une intelligence de type humain de manière plus globale. Entraînés sur de vastes jeux de données variés, ils sont conçus pour bien fonctionner dans divers domaines et offrent davantage de polyvalence et d’adaptabilité. Les LLM conviennent donc mieux à un éventail plus large de tâches en aval, comme le traitement du langage naturel et la programmation.

**Calcul**

L’entraînement et le déploiement des LLM mobilisent beaucoup de ressources et nécessitent souvent une infrastructure informatique importante, notamment de grands clusters de GPU. Par exemple, entraîner un modèle comme ChatGPT à partir de zéro peut nécessiter des milliers de GPU pendant de longues périodes. En revanche, les SLM, qui comptent moins de paramètres, sont plus accessibles en matière de ressources informatiques. Des modèles comme Mistral 7B peuvent être entraînés et exécutés sur des ordinateurs locaux dotés de capacités GPU modérées, même si leur entraînement nécessite encore plusieurs heures sur plusieurs GPU.

**Biais**

Les biais constituent un problème connu des LLM, principalement en raison de la nature de leurs données d’entraînement. Ces modèles s’appuient souvent sur des données brutes disponibles librement sur Internet, qui peuvent sous-représenter ou déformer certaines catégories de personnes, comporter des étiquettes erronées ou refléter des biais linguistiques liés aux dialectes, aux variations géographiques et aux règles grammaticales. De plus, la complexité des architectures des LLM peut involontairement accentuer les biais, qui risquent de passer inaperçus sans ajustement fin minutieux. À l’inverse, les SLM, entraînés sur des jeux de données plus restreints et propres à un domaine, sont par nature moins susceptibles de présenter de tels biais, sans en être pour autant exempts.

**Inférence**

La taille réduite des SLM leur confère un avantage considérable en matière de vitesse d’inférence : ils peuvent générer efficacement des résultats sur du matériel local sans nécessiter un traitement parallèle étendu. En revanche, en raison de leur taille et de leur complexité, les LLM ont souvent besoin de ressources informatiques parallèles importantes pour atteindre des temps d’inférence acceptables. La présence de plusieurs utilisateurs simultanés ralentit encore davantage les temps de réponse des LLM, en particulier lors d’un déploiement à grande échelle.

En résumé, bien que les LLM et les SLM reposent tous deux sur les principes fondamentaux de l’apprentissage automatique, ils diffèrent considérablement par la taille du modèle, les ressources nécessaires, la compréhension contextuelle, la sensibilité aux biais et la vitesse d’inférence. Ces différences déterminent les cas d’usage auxquels ils conviennent : les LLM sont plus polyvalents, mais gourmands en ressources, tandis que les SLM offrent une efficacité accrue dans des domaines spécifiques et nécessitent moins de ressources informatiques.

***Remarque : dans cette leçon, nous présenterons les SLM à l’aide de Microsoft Phi-3 / 3.5 comme exemple.***

## Présentation de Phi-3 / Famille Phi-3.5

Phi-3 / 3.5 Family cible principalement les scénarios liés au texte, à la vision et aux agents (MoE) :

### Phi-3 / 3.5 Instruct

Principalement destiné à la génération de texte, à la complétion de conversations et à l’extraction d’informations dans du contenu, entre autres.

**Phi-3-mini**

Ce modèle de langage de 3,8B était proposé sur Microsoft Foundry et distribué par Hugging Face et Ollama. Son offre hébergée par Microsoft est désormais retirée ; la disponibilité des poids téléchargeables et des environnements d’exécution locaux doit être vérifiée séparément. Les modèles Phi-3 surpassent nettement les modèles de langage de taille égale ou supérieure sur des tests de référence clés (voir les résultats des tests de référence ci-dessous ; les résultats les plus élevés sont les meilleurs). Phi-3-mini surpasse des modèles deux fois plus grands que lui, tandis que Phi-3-small et Phi-3-medium surpassent des modèles plus grands, notamment GPT-3.5.

**Phi-3-small et medium**

Avec seulement 7B paramètres, Phi-3-small surpasse GPT-3.5T sur divers tests de référence en langage, raisonnement, programmation et mathématiques.

Phi-3-medium, avec ses 14B paramètres, poursuit cette tendance et surpasse Gemini 1.0 Pro.

**Phi-3.5-mini**

On peut le considérer comme une version améliorée de Phi-3-mini. Le nombre de paramètres reste inchangé, mais le modèle prend mieux en charge plusieurs langues (plus de 20 langues prises en charge : arabe, chinois, tchèque, danois, néerlandais, anglais, finnois, français, allemand, hébreu, hongrois, italien, japonais, coréen, norvégien, polonais, portugais, russe, espagnol, suédois, thaï, turc et ukrainien) ​​et offre une meilleure prise en charge des contextes longs.

Phi-3.5-mini, avec ses 3,8B paramètres, surpasse les modèles de langage de même taille et rivalise avec des modèles deux fois plus grands que lui.

### Phi-3 / 3.5 Vision

On peut considérer le modèle Instruct de Phi-3/3.5 comme la capacité de compréhension de Phi ; Vision donne à Phi des yeux pour comprendre le monde.


**Phi-3-Vision**

Avec seulement 4,2B paramètres, Phi-3-vision poursuit cette tendance et surpasse des modèles plus grands comme Claude-3 Haiku et Gemini 1.0 Pro V dans les tâches générales de raisonnement visuel, d’OCR et de compréhension de tableaux et de diagrammes.


**Phi-3.5-Vision**

Phi-3.5-Vision est également une version améliorée de Phi-3-Vision, qui prend en charge plusieurs images. On peut y voir une amélioration des capacités visuelles : le modèle peut non seulement voir des images, mais aussi des vidéos.

Phi-3.5-vision surpasse des modèles plus grands comme Claude-3.5 Sonnet et Gemini 1.5 Flash dans les tâches d’OCR et de compréhension de tableaux et de graphiques, et rivalise avec eux dans les tâches générales de raisonnement sur des connaissances visuelles. Il prend en charge les entrées mult images, c’est-à-dire le raisonnement sur plusieurs images fournies en entrée


### Phi-3.5-MoE

***Mélange d’experts(MoE)*** permet de préentraîner des modèles en utilisant beaucoup moins de ressources informatiques, ce qui signifie qu’il est possible d’augmenter considérablement la taille du modèle ou du jeu de données avec le même budget de calcul qu’un modèle dense. En particulier, un modèle MoE devrait atteindre la même qualité que son équivalent dense beaucoup plus rapidement lors du préentraînement.

Phi-3.5-MoE comprend 16 modules experts de 3,8B chacun. Avec seulement 6,6B paramètres actifs, Phi-3.5-MoE atteint un niveau similaire à des modèles beaucoup plus grands en matière de raisonnement, de compréhension du langage et de mathématiques

Nous pouvons utiliser le modèle de la famille Phi-3/3.5 en fonction de différents scénarios. Contrairement aux LLM, vous pouvez déployer Phi-3/3.5-mini ou Phi-3/3.5-Vision sur des appareils en périphérie.


## Comment utiliser les modèles de la famille Phi-3/3.5

Nous souhaitons utiliser Phi-3/3.5 dans différents scénarios. Nous allons ensuite utiliser Phi-3/3.5 dans différents scénarios.

![phi3](../../../translated_images/fr/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inférence via des API cloud

**Modèles Microsoft Foundry**

> **Remarque:** GitHub Models a été retiré à la fin du mois de juillet 2026. [Modèles Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) est la solution qui le remplace directement.

> **Blocage lié au cycle de vie (vérifié le 11 décembre 2026):** Les offres hébergées de Phi-3/3.5 ont été retirées de Microsoft Foundry. Les offres hébergées de leurs successeurs Phi-4 seront retirées le **17 janvier 2027**, ; elles ne respectent donc pas la date limite de révision du cours, fixée au **11 juin 2027** . Ne les déployez pas comme solutions de remplacement pour six mois. Consultez l’ [analyse du cycle de vie des fournisseurs](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Les comparaisons ci-dessous présentent les scénarios pédagogiques d’origine, et non une recommandation de déploiement actuelle. Les poids téléchargeables, les environnements d’exécution locaux et l’hébergement par des tiers
ont des licences et des politiques de prise en charge distinctes ; aucun d’eux n’est certifié par la
date de retrait d’une offre hébergée par Microsoft.
La date de retrait d’une offre hébergée par Microsoft.

- Démo : comparaison des effets de Phi-3-mini et Phi-3.5-mini dans des scénarios en chinois

![phi3](../../../translated_images/fr/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/fr/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Les exercices cloud sur le texte, la vision et MoE restent bloqués tant qu’un mode d’hébergement Phi pris en charge
n’a pas été vérifié pour la période de formation requise. Un modèle limité au texte
ne peut pas remplacer un modèle de vision, et l’inférence sur un modèle dense ne démontre pas
MoE. Le [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
fournit des informations générales sur la mise en œuvre, mais ses exemples nécessitent également les vérifications concernant le cycle de vie
et les capacités mentionnées ci-dessus.


**NVIDIA NIM**

En plus du catalogue de modèles cloud Microsoft Foundry, vous pouvez également utiliser [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) pour effectuer les appels correspondants. Vous pouvez vous rendre sur NVIDIA NIM pour effectuer les appels API de la famille Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) est un ensemble de microservices d’inférence accélérés conçus pour aider les développeurs à déployer efficacement des modèles d’IA dans divers environnements, notamment les clouds, les centres de données et les stations de travail.

Voici quelques fonctionnalités clés de NVIDIA NIM :

- **Facilité de déploiement:** NIM permet de déployer des modèles d’IA à l’aide d’une seule commande, ce qui facilite leur intégration dans les flux de travail existants.
- **Performances optimisées:** Il exploite les moteurs d’inférence préoptimisés de NVIDIA, tels que TensorRT et TensorRT-LLM, afin de garantir une faible latence et un débit élevé.
- **Évolutivité:** NIM prend en charge la mise à l’échelle automatique sur Kubernetes, ce qui lui permet de gérer efficacement des charges de travail variables.
- **Sécurité et contrôle:** Les organisations peuvent garder le contrôle de leurs données et de leurs applications en hébergeant elles-mêmes les microservices NIM sur leur propre infrastructure gérée.
- **API standard:** NIM fournit des API conformes aux normes du secteur, ce qui facilite la création et l’intégration d’applications d’IA telles que des chatbots, des assistants IA et bien plus encore.

NIM fait partie de NVIDIA AI Enterprise, qui vise à simplifier le déploiement et la mise en exploitation des modèles d’IA, afin de garantir leur exécution efficace sur les GPU NVIDIA.

- Démo : utiliser NVIDIA NIM pour appeler Phi-3.5-Vision-API  [[Cliquez sur ce lien](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Exécuter Phi-3/3.5 en local
L’inférence, dans le cas de Phi-3 ou de tout autre modèle de langage comme GPT-3, désigne le processus de génération de réponses ou de prédictions à partir des données reçues en entrée. Lorsque vous fournissez une invite ou une question à Phi-3, le modèle utilise son réseau neuronal entraîné pour déduire la réponse la plus probable et la plus pertinente, en analysant les motifs et les relations présents dans les données sur lesquelles il a été entraîné.

**Transformers de Hugging Face**
Hugging Face Transformers est une bibliothèque puissante conçue pour le traitement automatique du langage naturel (TALN) et d’autres tâches d’apprentissage automatique. Voici quelques points clés à son sujet :

1. **Modèles préentraînés**: Elle propose des milliers de modèles préentraînés qui peuvent être utilisés pour diverses tâches, telles que la classification de texte, la reconnaissance d’entités nommées, la réponse aux questions, le résumé, la traduction et la génération de texte.

2. **Interopérabilité des frameworks**: La bibliothèque prend en charge plusieurs frameworks d’apprentissage profond, notamment PyTorch, TensorFlow et JAX. Cela vous permet d’entraîner un modèle avec un framework et de l’utiliser avec un autre.

3. **Capacités multimodales**: Outre le TALN, Hugging Face Transformers prend également en charge des tâches de vision par ordinateur (par exemple, la classification d’images et la détection d’objets) ainsi que le traitement audio (par exemple, la reconnaissance vocale et la classification audio).

4. **Facilité d’utilisation**: La bibliothèque propose des API et des outils permettant de télécharger et d’affiner facilement des modèles, ce qui la rend accessible aux débutants comme aux experts.

5. **Communauté et ressources**: Hugging Face dispose d’une communauté dynamique et d’une documentation, de tutoriels et de guides très complets pour aider les utilisateurs à se lancer et à tirer le meilleur parti de la bibliothèque.
[documentation officielle](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ou leur [dépôt GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

C’est la méthode la plus couramment utilisée, mais elle nécessite également une accélération GPU. Après tout, des scénarios tels que Vision et MoE impliquent de nombreux calculs, qui seront très lents sur un CPU s’ils ne sont pas quantifiés.


- Démo : utiliser Transformer pour appeler Phi-3.5-Instruct [Cliquez sur ce lien](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Démo : utiliser Transformer pour appeler Phi-3.5-Vision [Cliquez sur ce lien](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Démo : utiliser Transformer pour appeler Phi-3.5-MoE [Cliquez sur ce lien](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) est une plateforme conçue pour faciliter l’exécution de grands modèles de langage (GML) localement sur votre machine. Elle prend en charge divers modèles, tels que Llama 3.1, Phi 3, Mistral et Gemma 2, entre autres. La plateforme simplifie le processus en regroupant les poids du modèle, sa configuration et ses données dans un seul package, ce qui permet aux utilisateurs de personnaliser et de créer plus facilement leurs propres modèles. Ollama est disponible pour macOS, Linux et Windows. C’est un excellent outil si vous souhaitez expérimenter avec des GML ou les déployer sans dépendre de services cloud. Ollama est la méthode la plus directe : il vous suffit d’exécuter la commande suivante.


```bash

ollama run phi3.5

```

### Diagnostic de texte avec Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) exécute
l’inférence sur votre propre matériel, sans abonnement cloud ni clé d’API de modèle.
L’installation initiale, le téléchargement des modèles et celui des fournisseurs d’exécution nécessitent
une connexion réseau et suffisamment d’espace disque. Un **fournisseur d’exécution** est le
composant d’exécution qui fait fonctionner le modèle sur un CPU, un GPU ou un NPU.

Ce diagnostic facultatif a été vérifié avec la CLI **0.14.0** et la version CPU mise en cache
variante **`Phi-4-mini-instruct-generic-cpu:5`**. Les requêtes de la CLI et du SDK OpenAI
ont renvoyé du texte. La [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
et l’ [API REST](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sont en version préliminaire : leur documentation indique que des modifications incompatibles peuvent être apportées sans préavis.
**Une période de prise en charge de six mois n’est pas vérifiée.** Considérez ceci comme un diagnostic textuel actuel
et non comme l’achèvement de cette leçon ni comme un remplacement des laboratoires cloud.

Installez l’environnement d’exécution en suivant le [guide de configuration de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Exécutez les commandes suivantes sur votre machine native, et non dans Codespaces ou dans un conteneur de développement
Dans la CLI 0.14.0, vérifiez le serveur existant et le modèle sélectionné :

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Si aucun serveur n’est en cours d’exécution, démarrez-le avec `foundry server start`. Si le modèle sélectionné
n’est pas mis en cache, vérifiez d’abord sa licence, sa taille de téléchargement et le matériel pris en charge. Le téléchargement est une opération distincte et explicite :
Une fois le modèle mis en cache, essayez une courte requête. Cela vérifie la génération, mais pas la précision du modèle ni sa durée de prise en charge :

```shell
foundry model download phi-4-mini
```

Une fois le modèle mis en cache, essayez une courte requête. Cela vérifie la génération, mais pas la précision du modèle ni sa durée de prise en charge :
la durée de prise en charge du modèle :

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Ensuite, utilisez l’environnement Python du cours avec le package `openai` installé.
Depuis la racine du dépôt, exécutez le [diagnostic Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Le script lit l’adresse de bouclage actuelle du serveur et l’ID réel du modèle
sélectionné par la CLI. Il ne télécharge pas de modèle, ne démarre pas de serveur et n’utilise pas d’identifiants cloud.
Le port peut changer d’une exécution à l’autre : ne réutilisez donc pas une ancienne adresse.
Si le modèle sélectionné n’est pas mis en cache ou si le serveur n’est pas prêt, le script s’arrête avec une
explication.

Foundry Local utilise `/v1/chat/completions` ici, et non la voie cloud
`/openai/v1/responses` . La clé fictive n’est requise que par l’interface du client OpenAI ; ce n’est pas un secret Azure.
Remplacer uniquement le point de terminaison ne permet pas de transposer l’historique Responses du cours, les embeddings, les images, les agents hébergés ni les exercices de réglage fin.
Aucun exercice local portant sur la vision, MoE ou l’exécution d’outils n’a été validé
dans ce diagnostic.
dans ce diagnostic.

**ONNX Runtime pour GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) est un accélérateur multiplateforme pour l’inférence et l’entraînement en apprentissage automatique. ONNX Runtime pour l’IA générative (IA générative) est un outil puissant qui vous aide à exécuter efficacement des modèles d’IA générative sur différentes plateformes. 

## Qu’est-ce qu’ONNX Runtime ?
ONNX Runtime est un projet open source qui permet d’effectuer une inférence hautes performances sur des modèles d’apprentissage automatique. Il prend en charge les modèles au format Open Neural Network Exchange (ONNX) , une norme de représentation des modèles d’apprentissage automatique. L’inférence avec ONNX Runtime peut accélérer les expériences client et réduire les coûts. Elle prend en charge des modèles issus de frameworks d’apprentissage profond tels que PyTorch et TensorFlow,/Keras, ainsi que de bibliothèques classiques d’apprentissage automatique telles que scikit-learn, LightGBM, XGBoost, etc. ONNX Runtime est compatible avec différents matériels, pilotes et systèmes d’exploitation, et fournit des performances optimales en tirant parti des accélérateurs matériels, le cas échéant, ainsi que des optimisations et transformations de graphes.

## Qu’est-ce que l’IA générative ?
L’IA générative désigne des systèmes d’IA capables de créer de nouveaux contenus, tels que du texte, des images ou de la musique, à partir des données sur lesquelles ils ont été entraînés. Les modèles de langage comme GPT-3 et les modèles de génération d’images comme Stable Diffusion en sont des exemples. La bibliothèque ONNX Runtime for GenAI fournit la boucle d’IA générative pour les modèles ONNX, notamment l’inférence avec ONNX Runtime, le traitement des logits, la recherche et l’échantillonnage, ainsi que la gestion du cache KV.

## ONNX Runtime pour l’IA générative
ONNX Runtime pour l’IA générative étend les capacités d’ONNX Runtime afin de prendre en charge les modèles d’IA générative. Voici quelques fonctionnalités clés :

- **Large prise en charge des plateformes:** Il fonctionne sur diverses plateformes, notamment Windows, Linux, macOS, Android et iOS.
- **Prise en charge des modèles:** Il prend en charge de nombreux modèles d’IA générative populaires, tels que LLaMA, GPT-Neo, BLOOM et d’autres.
- **Optimisation des performances:** Il comprend des optimisations pour différents accélérateurs matériels, tels que les GPU NVIDIA, les GPU AMD et d’autres2.
- **Facilité d’utilisation:** Il fournit des API facilitant l’intégration dans les applications et permettant de générer du texte, des images et d’autres contenus avec un minimum de code
- Les utilisateurs peuvent appeler une méthode generate de haut niveau() ou exécuter chaque itération du modèle dans une boucle, en générant un jeton à la fois et, éventuellement, en mettant à jour les paramètres de génération dans la boucle.
- ONNX Runtime prend également en charge la recherche gloutonne/la recherche par faisceau et l’échantillonnage TopP et TopK pour générer des séquences de jetons, ainsi que le traitement intégré des logits, par exemple les pénalités de répétition. Vous pouvez également ajouter facilement un score personnalisé.

## Prise en main
Pour commencer avec ONNX Runtime pour l’IA générative, vous pouvez suivre ces étapes :

### Installer ONNX Runtime :
```Python
pip install onnxruntime
```
### Installer les extensions d’IA générative :
```Python
pip install onnxruntime-genai
```

### Exécuter un modèle : voici un exemple simple en Python :
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Démo : utiliser ONNX Runtime GenAI pour appeler Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Autres**

Outre les méthodes de référence ONNX Runtime, Ollama et Foundry Local, nous pouvons également effectuer des inférences sur des modèles quantifiés en nous appuyant sur les méthodes de référence fournies par différents fabricants, par exemple le framework Apple MLX avec Apple Metal, Qualcomm QNN avec un NPU, ou Intel OpenVINO avec un CPU/ou un GPU, etc. Vous pouvez également trouver davantage de contenu dans le [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Pour aller plus loin

Nous avons appris les bases de la famille Phi-3/3.5, mais pour en apprendre davantage sur les SLM, nous avons besoin de connaissances supplémentaires. Vous trouverez les réponses dans le Phi-3 Cookbook. Pour en savoir plus, consultez le [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->