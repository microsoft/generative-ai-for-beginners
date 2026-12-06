# Introduction aux petits modèles de langage pour l'IA générative pour débutants
L'IA générative est un domaine fascinant de l'intelligence artificielle qui se concentre sur la création de systèmes capables de générer de nouveaux contenus. Ces contenus peuvent aller du texte et des images à la musique et même à des environnements virtuels entiers. L'une des applications les plus passionnantes de l'IA générative se trouve dans le domaine des modèles de langage.

## Qu'est-ce que les petits modèles de langage ?

Un petit modèle de langage (SLM) représente une variante réduite d'un grand modèle de langage (LLM), exploitant de nombreux principes architecturaux et techniques des LLM, tout en présentant une empreinte computationnelle considérablement réduite.

Les SLM sont un sous-ensemble de modèles de langage conçus pour générer un texte ressemblant à celui des humains. Contrairement à leurs grands homologues, tels que GPT-4, les SLM sont plus compacts et efficaces, ce qui les rend idéaux pour les applications où les ressources informatiques sont limitées. Malgré leur taille plus réduite, ils peuvent encore accomplir une variété de tâches. Typiquement, les SLM sont construits en comprimant ou en distillant des LLM, visant à conserver une part substantielle des fonctionnalités et capacités linguistiques du modèle original. Cette réduction de la taille du modèle diminue la complexité globale, rendant les SLM plus efficaces en termes d'utilisation mémoire et de besoins computationnels. Malgré ces optimisations, les SLM peuvent encore effectuer un large éventail de tâches de traitement du langage naturel (NLP) :

- Génération de texte : Création de phrases ou paragraphes cohérents et contextuellement pertinents.
- Complétion de texte : Prédiction et complétion de phrases à partir d'une invite donnée.
- Traduction : Conversion de texte d'une langue à une autre.
- Résumé : Condensation de textes longs en résumés plus courts et digestes.

Toutefois avec certains compromis en termes de performance ou de profondeur de compréhension comparé à leurs homologues plus grands.

## Comment fonctionnent les petits modèles de langage ?
Les SLM sont entraînés sur d'énormes quantités de données textuelles. Pendant l'entraînement, ils apprennent les motifs et structures du langage, ce qui leur permet de générer un texte à la fois grammaticalement correct et contextuellement approprié. Le processus d'entraînement comprend :

- Collecte de données : Rassembler de grands ensembles de textes provenant de diverses sources.
- Prétraitement : Nettoyer et organiser les données pour les rendre adaptées à l'entraînement.
- Entraînement : Utiliser des algorithmes d'apprentissage automatique pour apprendre au modèle comment comprendre et générer du texte.
- Ajustement fin : Affiner le modèle pour améliorer ses performances sur des tâches spécifiques.

Le développement des SLM répond à un besoin croissant de modèles pouvant être déployés dans des environnements à ressources limitées, tels que les appareils mobiles ou les plateformes d'informatique en périphérie, où l'utilisation de LLM à grande échelle peut être impratique en raison de leurs lourdes exigences en ressources. En se concentrant sur l'efficacité, les SLM équilibrent performance et accessibilité, permettant une application plus large dans divers domaines.

![slm](../../../translated_images/fr/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Objectifs d'apprentissage

Dans cette leçon, nous espérons introduire les connaissances sur les SLM et les combiner avec Microsoft Phi-3 pour apprendre différents scénarios dans le contenu textuel, la vision et MoE.

À la fin de cette leçon, vous devriez être capable de répondre aux questions suivantes :

- Qu'est-ce que le SLM ?
- Quelle est la différence entre SLM et LLM ?
- Qu'est-ce que la famille Microsoft Phi-3/3.5 ?
- Comment exécuter une inférence avec la famille Microsoft Phi-3/3.5 ?

Prêt ? Commençons.

## Les distinctions entre les grands modèles de langage (LLM) et les petits modèles de langage (SLM)

Les LLM et les SLM sont tous deux construits sur des principes fondamentaux d'apprentissage automatique probabiliste, suivant des approches similaires dans leur conception architecturale, leurs méthodologies d'entraînement, leurs processus de génération de données et leurs techniques d'évaluation des modèles. Cependant, plusieurs facteurs clés distinguent ces deux types de modèles.

## Applications des petits modèles de langage

Les SLM ont un large éventail d'applications, y compris :

- Chatbots : Fournir un support client et interagir avec les utilisateurs de manière conversationnelle.
- Création de contenu : Aider les écrivains en générant des idées ou même en rédigeant des articles entiers.
- Éducation : Aider les étudiants avec les devoirs d'écriture ou l'apprentissage de nouvelles langues.
- Accessibilité : Créer des outils pour les personnes handicapées, tels que les systèmes de synthèse vocale.

**Taille**
  
Une distinction principale entre les LLM et les SLM réside dans l'échelle des modèles. Les LLM, tels que ChatGPT (GPT-4), peuvent comprendre environ 1,76 trillion de paramètres, tandis que les SLM open source comme Mistral 7B sont conçus avec beaucoup moins de paramètres — environ 7 milliards. Cette disparité est principalement due à des différences dans l'architecture du modèle et les processus d'entraînement. Par exemple, ChatGPT utilise un mécanisme d'attention auto-régressive dans un cadre encodeur-décodeur, tandis que Mistral 7B utilise une attention à fenêtre glissante, ce qui permet un entraînement plus efficace dans un modèle uniquement décodeur. Cette différence architecturale a des implications profondes pour la complexité et la performance de ces modèles.

**Compréhension**

Les SLM sont généralement optimisés pour des performances dans des domaines spécifiques, les rendant très spécialisés mais potentiellement limités dans leur capacité à fournir une compréhension contextuelle large à travers plusieurs champs de connaissance. En revanche, les LLM visent à simuler une intelligence semblable à celle des humains à un niveau plus complet. Entraînés sur d'immenses ensembles de données diversifiées, les LLM sont conçus pour bien performer dans une variété de domaines, offrant plus de polyvalence et d'adaptabilité. Par conséquent, les LLM conviennent mieux à une gamme plus large de tâches en aval, telles que le traitement du langage naturel et la programmation.

**Calcul**

L'entraînement et le déploiement des LLM sont des processus gourmands en ressources, nécessitant souvent une infrastructure informatique importante, y compris de grands clusters GPU. Par exemple, entraîner un modèle comme ChatGPT depuis zéro peut nécessiter des milliers de GPU sur de longues périodes. En revanche, les SLM, avec leur nombre de paramètres plus faible, sont plus accessibles en termes de ressources informatiques. Des modèles comme Mistral 7B peuvent être entraînés et exécutés sur des machines locales équipées de capacités GPU modérées, bien que l'entraînement exige encore plusieurs heures sur plusieurs GPU.

**Biais**

Le biais est un problème connu des LLM, principalement dû à la nature des données d'entraînement. Ces modèles s'appuient souvent sur des données brutes, disponibles ouvertement sur Internet, lesquelles peuvent sous-représenter ou mal représenter certains groupes, introduire des étiquetages erronés ou refléter des biais linguistiques influencés par des dialectes, des variations géographiques et des règles grammaticales. De plus, la complexité des architectures LLM peut involontairement amplifier ces biais, qui peuvent passer inaperçus sans un ajustement fin minutieux. En revanche, les SLM, étant entraînés sur des ensembles de données plus restreints et spécifiques à un domaine, sont intrinsèquement moins susceptibles à ces biais, bien qu'ils n'en soient pas exempts.

**Inférence**

La taille réduite des SLM leur confère un avantage significatif en termes de vitesse d'inférence, leur permettant de générer des résultats efficacement sur du matériel local sans besoin de traitement parallèle intensif. En revanche, les LLM, du fait de leur taille et de leur complexité, requièrent souvent d'importantes ressources computationnelles parallèles pour atteindre des temps d'inférence acceptables. La présence de nombreux utilisateurs simultanés ralentit encore les temps de réponse des LLM, surtout lors d'un déploiement à grande échelle.

En résumé, bien que les LLM et les SLM partagent une base fondamentale en apprentissage automatique, ils diffèrent significativement en termes de taille de modèle, besoins en ressources, compréhension contextuelle, susceptibilité aux biais, et vitesse d'inférence. Ces distinctions reflètent leur adéquation respectives à différents cas d'usage, les LLM étant plus polyvalents mais gourmands en ressources, tandis que les SLM offrent une efficacité plus ciblée avec des demandes computationnelles réduites.

***Note : Dans cette leçon, nous introduirons les SLM en utilisant Microsoft Phi-3 / 3.5 comme exemple.***

## Présentation de la famille Phi-3 / Phi-3.5

La famille Phi-3 / 3.5 cible principalement les scénarios d'applications texte, vision et Agent (MoE) :

### Phi-3 / 3.5 Instruct

Principalement pour la génération de texte, la complétion de chat et l'extraction d'information de contenu, etc.

**Phi-3-mini**

Le modèle de langage de 3,8 milliards de paramètres est disponible sur Microsoft Foundry, Hugging Face, et Ollama. Les modèles Phi-3 surpassent significativement les modèles de langage de taille égale et supérieure sur des benchmarks clés (voir les chiffres des benchmarks ci-dessous, plus les chiffres sont élevés, mieux c'est). Phi-3-mini surpasse des modèles deux fois plus grands, tandis que Phi-3-small et Phi-3-medium surpassent les modèles plus grands, y compris GPT-3.5.

**Phi-3-small & medium**

Avec seulement 7 milliards de paramètres, Phi-3-small bat GPT-3.5T sur une variété de benchmarks en langage, raisonnement, codage, et mathématiques.

Le Phi-3-medium avec 14 milliards de paramètres continue cette tendance et surpasse le Gemini 1.0 Pro.

**Phi-3.5-mini**

On peut le considérer comme une mise à jour de Phi-3-mini. Bien que les paramètres restent inchangés, il améliore la capacité à supporter plusieurs langues (prise en charge de plus de 20 langues : arabe, chinois, tchèque, danois, néerlandais, anglais, finnois, français, allemand, hébreu, hongrois, italien, japonais, coréen, norvégien, polonais, portugais, russe, espagnol, suédois, thaï, turc, ukrainien) et ajoute un meilleur support pour les contextes longs.

Phi-3.5-mini avec 3,8 milliards de paramètres surpasse les modèles de taille équivalente et est au niveau de modèles deux fois plus grands.

### Phi-3 / 3.5 Vision

On peut voir le modèle Instruct de Phi-3/3.5 comme la capacité de Phi à comprendre, et Vision est ce qui donne à Phi des yeux pour comprendre le monde.


**Phi-3-Vision**

Phi-3-vision, avec seulement 4,2 milliards de paramètres, poursuit cette tendance et surpasse des modèles plus grands comme Claude-3 Haiku et Gemini 1.0 Pro V sur des tâches générales de raisonnement visuel, OCR, ainsi que sur la compréhension de tableaux et diagrammes.


**Phi-3.5-Vision**

Phi-3.5-Vision est également une mise à jour de Phi-3-Vision, ajoutant le support pour plusieurs images. On peut le considérer comme une amélioration en vision, non seulement vous pouvez voir des images, mais aussi des vidéos.

Phi-3.5-vision surpasse des modèles plus grands comme Claude-3.5 Sonnet et Gemini 1.5 Flash sur les tâches d'OCR, la compréhension de tableaux et graphiques, et est équivalent sur les tâches générales de raisonnement en connaissances visuelles. Supporte l'entrée multi-cadres, c’est-à-dire effectuer du raisonnement sur plusieurs images en entrée.


### Phi-3.5-MoE

***Mixture of Experts (MoE)*** permet aux modèles d'être pré-entraînés avec beaucoup moins de calcul, ce qui signifie que vous pouvez augmenter considérablement la taille du modèle ou du jeu de données avec le même budget de calcul qu'un modèle dense. En particulier, un modèle MoE devrait atteindre la même qualité que son homologue dense beaucoup plus rapidement lors du pré-entraînement.

Phi-3.5-MoE comprend 16 modules experts de 3,8 milliards chacun. Phi-3.5-MoE, avec seulement 6,6 milliards de paramètres actifs, atteint un niveau similaire de raisonnement, compréhension du langage et mathématiques que des modèles beaucoup plus grands.

Nous pouvons utiliser le modèle de la famille Phi-3/3.5 selon différents scénarios. Contrairement aux LLM, vous pouvez déployer Phi-3/3.5-mini ou Phi-3/3.5-Vision sur des appareils en périphérie.


## Comment utiliser les modèles de la famille Phi-3/3.5

Nous espérons utiliser Phi-3/3.5 dans différents scénarios. Ensuite, nous allons utiliser Phi-3/3.5 selon différents scénarios.

![phi3](../../../translated_images/fr/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inférence via les API Cloud

**Microsoft Foundry Models**

> **Note :** GitHub Models a été retiré fin juillet 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) est le remplacement direct.

> **Note :** Toute la famille Phi-3/3.5 (variantes Instruct, Vision, et MoE) a été retirée du catalogue Microsoft Foundry Models le 30-08-2025. Utilisez `Phi-4` (Instruct) ou `Phi-4-mini-instruct` à la place — les exemples Phi-3/3.5 ci-dessous fonctionnent toujours via Hugging Face, Ollama, ONNX Runtime, et NVIDIA NIM.

Microsoft Foundry Models propose désormais les successeurs Phi-4. Utilisez `Phi-4` ou `Phi-4-mini-instruct` au lieu des modèles Phi-3/3.5 retirés lors du suivi des exemples API cloud.

- Démo : Comparaison des effets de Phi-3-mini et Phi-3.5-mini dans des scénarios chinois

![phi3](../../../translated_images/fr/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/fr/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Si vous souhaitez utiliser des modèles vision (multimodaux) dans le cloud, utilisez les `Phi-4-multimodal-instruct` actuellement disponibles via Microsoft Foundry au lieu des modèles Phi-3/3.5 Vision retirés ; pour les tâches textuelles, utilisez `Phi-4` ou `Phi-4-mini-instruct`. Le modèle Phi-3.5 MoE a été retiré de Microsoft Foundry, donc utilisez les autres options décrites dans cette leçon (par exemple Hugging Face) si vous souhaitez l'expérimenter. Si cela vous intéresse, vous pouvez lire le Phi Cookbook pour apprendre à appeler les modèles Phi via Microsoft Foundry [Cliquez sur ce lien](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

En plus du catalogue Microsoft Foundry Models basé sur le cloud, vous pouvez également utiliser [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) pour effectuer les appels associés. Vous pouvez visiter NVIDIA NIM pour réaliser les appels API de la famille Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) est un ensemble de microservices d'inférence accélérés destinés à aider les développeurs à déployer efficacement des modèles d'IA dans divers environnements, y compris les clouds, centres de données, et postes de travail.

Voici quelques caractéristiques clés de NVIDIA NIM :

- **Simplicité de déploiement :** NIM permet le déploiement de modèles d'IA avec une seule commande, ce qui facilite son intégration dans les flux de travail existants.
- **Performance optimisée :** Il exploite les moteurs d'inférence pré-optimisés de NVIDIA, tels que TensorRT et TensorRT-LLM, pour garantir une faible latence et un débit élevé.
- **Scalabilité :** NIM prend en charge l'autoscaling sur Kubernetes, ce qui lui permet de gérer efficacement des charges de travail variables.
- **Sécurité et contrôle :** Les organisations peuvent conserver le contrôle de leurs données et applications en auto-hébergeant les microservices NIM sur leur propre infrastructure gérée.
- **API standard :** NIM fournit des API standard de l'industrie, facilitant la création et l'intégration d'applications d'IA telles que les chatbots, assistants IA, et plus encore.

NIM fait partie de NVIDIA AI Enterprise, qui vise à simplifier le déploiement et l'opérationnalisation des modèles d'IA, en s'assurant qu'ils fonctionnent efficacement sur les GPU NVIDIA.

- Démo : Utilisation de NVIDIA NIM pour appeler Phi-3.5-Vision-API  [[Cliquez sur ce lien](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Exécution locale de Phi-3/3.5
L'inférence concernant Phi-3, ou tout modèle de langage comme GPT-3, fait référence au processus de génération de réponses ou de prédictions basées sur les entrées reçues. Lorsque vous fournissez une invite ou une question à Phi-3, il utilise son réseau neuronal entraîné pour déduire la réponse la plus probable et pertinente en analysant les motifs et relations dans les données sur lesquelles il a été entraîné.

**Hugging Face Transformer**
Hugging Face Transformers est une bibliothèque puissante conçue pour le traitement du langage naturel (NLP) et d'autres tâches d'apprentissage automatique. Voici quelques points clés à son sujet :

1. **Modèles pré-entraînés** : Elle fournit des milliers de modèles pré-entraînés pouvant être utilisés pour diverses tâches comme la classification de texte, la reconnaissance d'entités nommées, la réponse à des questions, le résumé, la traduction, et la génération de texte.

2. **Interopérabilité des frameworks :** La bibliothèque supporte plusieurs frameworks d'apprentissage profond, notamment PyTorch, TensorFlow et JAX. Cela vous permet d'entraîner un modèle dans un framework et de l'utiliser dans un autre.

3. **Capacités multimodales :** Outre le NLP, Hugging Face Transformers prend en charge des tâches en vision par ordinateur (ex. classification d'images, détection d'objets) et traitement audio (ex. reconnaissance vocale, classification audio).

4. **Facilité d'utilisation :** La bibliothèque offre des API et des outils pour télécharger et affiner facilement les modèles, la rendant accessible aussi bien aux débutants qu'aux experts.

5. **Communauté et ressources :** Hugging Face dispose d'une communauté dynamique ainsi que d'une documentation étendue, de tutoriels et de guides pour aider les utilisateurs à démarrer et tirer le meilleur parti de la bibliothèque.
[documentation officielle](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ou leur [dépôt GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

C’est la méthode la plus couramment utilisée, mais elle nécessite également une accélération GPU. En effet, des scénarios tels que Vision et MoE exigent beaucoup de calculs, ce qui sera très lent sur CPU si les modèles ne sont pas quantifiés.


- Démo : Utilisation de Transformer pour appeler Phi-3.5-Instruct [Cliquez sur ce lien](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Démo : Utilisation de Transformer pour appeler Phi-3.5-Vision [Cliquez sur ce lien](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Démo : Utilisation de Transformer pour appeler Phi-3.5-MoE [Cliquez sur ce lien](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) est une plateforme conçue pour faciliter l'exécution locale de grands modèles de langage (LLM) sur votre machine. Elle supporte divers modèles comme Llama 3.1, Phi 3, Mistral et Gemma 2, entre autres. La plateforme simplifie le processus en regroupant les poids du modèle, la configuration et les données dans un seul paquet, rendant plus accessible la personnalisation et la création de vos propres modèles. Ollama est disponible pour macOS, Linux et Windows. C’est un excellent outil si vous souhaitez expérimenter ou déployer des LLM sans dépendre des services cloud. Ollama est la méthode la plus directe, il suffit d’exécuter la commande suivante.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) est l'environnement d'exécution hors ligne de Microsoft, fonctionnant sur appareil, pour exécuter des modèles comme Phi entièrement sur votre propre matériel - aucune souscription Azure, clé API ou connexion réseau requise. Il sélectionne automatiquement le meilleur fournisseur d'exécution disponible (NPU, GPU ou CPU) et expose un point de terminaison compatible OpenAI, permettant au code existant `openai`/Azure AI Inference SDK de s'y connecter avec un minimum de modifications. Consultez la [documentation Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) pour commencer.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Ou utilisez le SDK directement en Python :

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime pour GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) est un accélérateur multiplateforme pour l'inférence et l'entraînement en apprentissage automatique. ONNX Runtime pour l'IA générative (GENAI) est un outil puissant qui vous aide à exécuter efficacement des modèles d'IA générative sur diverses plateformes.

## Qu'est-ce que ONNX Runtime ?
ONNX Runtime est un projet open-source qui permet une inférence haute performance des modèles d'apprentissage automatique. Il prend en charge les modèles au format Open Neural Network Exchange (ONNX), qui est une norme pour représenter les modèles d'apprentissage automatique. L'inférence avec ONNX Runtime peut accélérer les expériences client et réduire les coûts, en supportant des modèles issus de frameworks profonds tels que PyTorch et TensorFlow/Keras ainsi que des bibliothèques classiques d'apprentissage automatique comme scikit-learn, LightGBM, XGBoost, etc. ONNX Runtime est compatible avec différents matériels, pilotes et systèmes d'exploitation, et offre des performances optimales en profitant des accélérateurs matériels là où c'est possible, en plus des optimisations et transformations de graphes.

## Qu'est-ce que l'IA Générative ?
L'IA générative désigne des systèmes d'intelligence artificielle capable de générer du contenu nouveau, comme du texte, des images ou de la musique, basé sur les données sur lesquelles ils ont été entraînés. Les exemples incluent des modèles de langage comme GPT-3 et des modèles de génération d'images comme Stable Diffusion. La bibliothèque ONNX Runtime pour GenAI fournit la boucle d'IA générative pour les modèles ONNX, incluant l'inférence avec ONNX Runtime, le traitement des logits, la recherche et l'échantillonnage, ainsi que la gestion du cache KV.

## ONNX Runtime pour GENAI
ONNX Runtime pour GENAI étend les capacités d'ONNX Runtime afin de prendre en charge les modèles d'IA générative. Voici quelques fonctionnalités clés :

- **Support large de plateformes :** Il fonctionne sur diverses plateformes, notamment Windows, Linux, macOS, Android et iOS.
- **Support des modèles :** Il prend en charge de nombreux modèles populaires d'IA générative, tels que LLaMA, GPT-Neo, BLOOM, et plus encore.
- **Optimisation des performances :** Il inclut des optimisations pour différents accélérateurs matériels comme les GPU NVIDIA, les GPU AMD, et d’autres2.
- **Facilité d'utilisation :** Il fournit des API pour une intégration aisée dans les applications, vous permettant de générer du texte, des images et d'autres contenus avec un minimum de code.
- Les utilisateurs peuvent appeler une méthode generate() de haut niveau, ou exécuter chaque itération du modèle dans une boucle, générant un token à la fois, et optionnellement mettre à jour les paramètres de génération à l’intérieur de la boucle.
- ONNX runtime prend aussi en charge la recherche gloutonne/de faisceau et l’échantillonnage TopP, TopK pour générer des séquences de tokens ainsi que le traitement intégré des logits comme les pénalités de répétition. Vous pouvez également ajouter facilement une évaluation personnalisée.

## Pour commencer
Pour démarrer avec ONNX Runtime pour GENAI, vous pouvez suivre ces étapes :

### Installer ONNX Runtime :
```Python
pip install onnxruntime
```
### Installer les extensions IA générative :
```Python
pip install onnxruntime-genai
```

### Exécuter un modèle : Voici un exemple simple en Python :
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
### Démo : Utilisation de ONNX Runtime GenAI pour appeler Phi-3.5-Vision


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

En plus de ONNX Runtime, Ollama, et Foundry Local, nous pouvons également compléter la référence des modèles quantitatifs basés sur les méthodes de référence fournies par différents fabricants. Par exemple le framework Apple MLX avec Apple Metal, Qualcomm QNN avec NPU, Intel OpenVINO avec CPU/GPU, etc. Vous pouvez aussi obtenir plus de contenu dans le [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Plus

Nous avons appris les bases de la famille Phi-3/3.5, mais pour en savoir plus sur SLM, nous avons besoin de connaissances supplémentaires. Vous trouverez les réponses dans le Phi-3 Cookbook. Si vous souhaitez en apprendre davantage, veuillez visiter le [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->