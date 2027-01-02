# Fondamentaux de l’ingénierie des prompts

[![Fondamentaux de l’ingénierie des prompts](../../../translated_images/fr/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduction
Ce module aborde les concepts et techniques essentiels pour créer des prompts efficaces pour les modèles d’IA générative. La façon dont vous rédigez votre prompt à destination d’un LLM compte également. Un prompt soigneusement formulé peut améliorer la qualité de la réponse. Mais que signifient exactement des termes comme _prompt_ et _ingénierie des prompts_ ? Et comment améliorer le prompt d’entrée _saisie_ que j’envoie au LLM ? Ce sont les questions auxquelles nous tenterons de répondre dans ce chapitre et le suivant.

_L’IA générative_ est capable de créer de nouveaux contenus (par exemple du texte, des images, de l’audio, du code, etc.) en réponse aux requêtes des utilisateurs. Elle y parvient grâce aux _grands modèles de langage_ comme GPT d’OpenAI (« Generative Pre-trained Transformer ») qui sont entraînés à utiliser le langage naturel et le code.

Les utilisateurs peuvent désormais interagir avec ces modèles selon des paradigmes familiers, comme le chat, sans avoir besoin d’expertise technique ni de formation. Ces modèles fonctionnent à partir de _prompts_ : les utilisateurs envoient une saisie textuelle, un (prompt) et reçoivent une réponse de l’IA, appelée (complétion). Ils peuvent ensuite « discuter avec l’IA » de manière itérative, au fil de conversations à plusieurs tours, en affinant leur prompt jusqu’à ce que la réponse corresponde à leurs attentes.

Les « prompts » deviennent désormais l’ _interface de programmation_ principale des applications d’IA générative : ils indiquent aux modèles ce qu’ils doivent faire et influencent la qualité des réponses fournies. L’« ingénierie des prompts » est un domaine d’étude en pleine expansion qui s’intéresse à la _conception et à l’optimisation_ des prompts afin de produire des réponses cohérentes et de qualité à grande échelle.

## Objectifs d’apprentissage

Dans cette leçon, nous découvrirons ce qu’est l’ingénierie des prompts, pourquoi elle est importante et comment créer des prompts plus efficaces en fonction d’un modèle donné et de l’objectif d’une application. Nous comprendrons les concepts fondamentaux et les bonnes pratiques de l’ingénierie des prompts, et découvrirons un environnement « sandbox » interactif dans Jupyter Notebooks, où nous pourrons voir ces concepts appliqués à des exemples concrets.

À la fin de cette leçon, nous serons capables de :

1. Expliquer ce qu’est l’ingénierie des prompts et pourquoi elle est importante.
2. Décrire les éléments constitutifs d’un prompt et expliquer comment ils sont utilisés.
3. Découvrir les bonnes pratiques et les techniques d’ingénierie des prompts.
4. Appliquer les techniques apprises à des exemples concrets à l’aide d’un point de terminaison OpenAI.

## Termes clés

Ingénierie des prompts : pratique consistant à concevoir et à affiner des entrées afin d’orienter les modèles d’IA vers les résultats souhaités.
Tokenisation : processus de conversion du texte en unités plus petites, appelées jetons, qu’un modèle peut comprendre et traiter.
LLM ajustés par instruction : grands modèles de langage (LLM) qui ont été affinés à l’aide d’instructions spécifiques afin d’améliorer la précision et la pertinence de leurs réponses.

## Environnement d’expérimentation

L’ingénierie des prompts relève actuellement davantage de l’art que de la science. Pour développer son intuition dans ce domaine, le mieux est de _s’exercer davantage_ et d’adopter une approche par essais et erreurs, qui associe l’expertise du domaine d’application aux techniques recommandées et aux optimisations propres à chaque modèle.

Le Jupyter Notebook qui accompagne cette leçon fournit un environnement d’ _expérimentation_ où vous pouvez mettre en pratique ce que vous apprenez, au fur et à mesure ou dans le cadre du défi de code proposé à la fin. Pour réaliser les exercices, vous aurez besoin des éléments suivants :

1. **Une clé API Azure OpenAI** — le point de terminaison de service d’un LLM déployé.
2. **Un environnement d’exécution Python** — dans lequel le Notebook peut être exécuté.
3. **Variables d’environnement locales** - _effectuez dès maintenant les étapes de [CONFIGURATION](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pour être prêt_.

Le notebook comprend des exercices de _démarrage_ mais nous vous encourageons à ajouter vos propres sections de _Markdown_ (description) et _code_ (pour les prompts) afin d’essayer d’autres exemples ou idées et de développer votre intuition en matière de conception de prompts.

## Guide illustré

Vous souhaitez avoir une vue d’ensemble du contenu de cette leçon avant de vous lancer ? Consultez ce guide illustré, qui présente les principaux sujets abordés et les points essentiels à retenir pour chacun d’eux. La feuille de route de la leçon vous mène de la compréhension des concepts fondamentaux et des défis à relever à leur résolution au moyen de techniques d’ingénierie des prompts et de bonnes pratiques adaptées. Notez que la section « Techniques avancées » de ce guide renvoie au contenu présenté dans le _prochain_ chapitre de ce cursus.

![Guide illustré sur l’ingénierie des prompts](../../../translated_images/fr/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Notre startup

Parlons maintenant de la façon dont _ce sujet_ s’inscrit dans la mission de notre startup, qui consiste à [apporter l’innovation en IA au secteur de l’éducation](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Nous voulons créer des applications reposant sur l’IA pour l’ _apprentissage personnalisé_ — réfléchissons donc à la manière dont les différents utilisateurs de notre application pourraient « concevoir » des prompts :

- **Les administrateurs** pourraient demander à l’IA d’ _analyser les données des programmes scolaires afin de repérer les lacunes dans leur couverture_. L’IA peut résumer les résultats ou les visualiser à l’aide de code.
- **Les enseignants** pourraient demander à l’IA de _générer un plan de cours pour un public cible et un sujet donnés_. L’IA peut élaborer un plan personnalisé dans un format spécifié.
- **Les élèves** pourraient demander à l’IA de _les accompagner dans une matière difficile_. L’IA peut alors guider les élèves en leur proposant des leçons, des indices et des exemples adaptés à leur niveau.

Ce n’est qu’un aperçu des possibilités. Consultez [Prompts pour l’éducation](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — une bibliothèque de prompts open source créée par des spécialistes de l’éducation — pour découvrir plus largement les possibilités! _Essayez certains de ces prompts dans l’environnement d’expérimentation ou dans OpenAI Playground pour voir ce qui se passe!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Qu’est-ce que l’ingénierie des prompts ?

Nous avons commencé cette leçon en définissant l’ **ingénierie des prompts** comme le processus de _conception et d’optimisation_ d’entrées textuelles (prompts) afin de produire des réponses cohérentes et de qualité (complétions) pour un objectif d’application et un modèle donnés. On peut voir cela comme un processus en deux étapes :

- _concevoir_ le prompt initial pour un modèle et un objectif donnés
- _affiner_ le prompt de manière itérative afin d’améliorer la qualité de la réponse

Il s’agit nécessairement d’un processus par essais et erreurs, qui demande de l’intuition et des efforts de la part de l’utilisateur pour obtenir des résultats optimaux. Alors, pourquoi est-ce important ? Pour répondre à cette question, nous devons d’abord comprendre trois concepts :

- _La tokenisation_ = la façon dont le modèle « voit » le prompt
- _Les LLM de base_ = la façon dont le modèle fondation « traite » un prompt
- _Les LLM ajustés par instruction_ = la façon dont le modèle peut désormais comprendre les « tâches »

### Tokenisation

Un LLM voit les prompts comme une _séquence de jetons_ dans laquelle différents modèles (ou différentes versions d’un modèle) peuvent tokeniser un même prompt de façons différentes. Comme les LLM sont entraînés sur des jetons (et non sur du texte brut), la façon dont les prompts sont tokenisés a une incidence directe sur la qualité de la réponse générée.

Pour vous faire une idée du fonctionnement de la tokenisation, essayez des outils comme le [tokeniseur OpenAI](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) présenté ci-dessous. Copiez votre prompt et observez comment il est converti en jetons, en prêtant attention au traitement des espaces et des signes de ponctuation. Notez que cet exemple utilise un ancien LLM (GPT-3) — avec un modèle plus récent, le résultat peut donc être différent.

![Tokenisation](../../../translated_images/fr/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concept : modèles fondation

Une fois qu’un prompt est tokenisé, un [LLM de base](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) prédit quel jeton pourrait venir ensuite. Lors du **préentraînement**, il apprend des motifs à partir de vastes corpus de textes. Il utilise ensuite ces motifs pour poursuivre un prompt, un jeton à la fois, jusqu’à ce qu’une condition d’arrêt soit atteinte. Cet entraînement fournit une base pour d’autres tâches, mais ne suffit pas à lui seul à apprendre au modèle à suivre des instructions de manière fiable.

Vous souhaitez voir comment fonctionne la complétion à partir d’un prompt ? Saisissez le prompt ci-dessus dans le [playground Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) en conservant les paramètres par défaut. Le système est configuré pour traiter les prompts comme des demandes d’information : vous devriez donc obtenir une complétion qui respecte ce contexte.

Mais que se passe-t-il si l’utilisateur souhaite obtenir un résultat précis répondant à certains critères ou à l’objectif d’une tâche ? C’est là qu’interviennent les LLM _ajustés par instruction_ .

![Complétion de chat par un LLM de base](../../../translated_images/fr/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concept : LLM ajustés par instruction

Un [LLM ajusté par instruction](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) part d’un modèle de base, puis est entraîné davantage sur des exemples d’instructions et de réponses utiles. Cette étape, appelée **réglage fin supervisé**, aide le modèle à apprendre à répondre à une demande plutôt qu’à simplement poursuivre le texte.

L’entraînement complémentaire peut faire appel à l’ **apprentissage par renforcement à partir de retours humains (RLHF)**, qui utilise les comparaisons de réponses effectuées par des personnes pour guider le modèle vers des réponses plus utiles. Ces étapes d’entraînement améliorent le suivi des instructions, mais ne garantissent pas que chaque réponse sera correcte.

Essayons : reprenez le prompt ci-dessus, mais modifiez cette fois le _message système_ pour fournir l’instruction suivante comme contexte :

> _Résume le contenu qui t’est fourni pour un élève de CE1. Limite le résultat à un paragraphe de 3 à 5 puces._

Voyez comme le résultat est désormais adapté à l’objectif et au format souhaités ? Un enseignant peut maintenant utiliser directement cette réponse dans ses diapositives pour ce cours.

![Complétion de chat par un LLM ajusté par instruction](../../../translated_images/fr/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Pourquoi avons-nous besoin de l’ingénierie des prompts ?

Maintenant que nous savons comment les LLM traitent les prompts, parlons de _la raison pour laquelle_ nous avons besoin de l’ingénierie des prompts. La réponse tient au fait que les LLM actuels posent un certain nombre de défis qui rendent plus difficile l’obtention de _complétions fiables et cohérentes_ sans consacrer d’efforts à la construction et à l’optimisation des prompts. Par exemple :

1. **Les réponses des modèles sont stochastiques.** Le _même prompt_ produira probablement des réponses différentes selon les modèles ou leurs versions. Il peut même produire des résultats différents avec le _même modèle_ à différents moments. _Les techniques d’ingénierie des prompts peuvent nous aider à limiter ces variations en fournissant de meilleurs garde-fous_.

1. **Les modèles peuvent inventer des réponses.** Les modèles sont préentraînés sur des jeux de données _vastes, mais limités_ , ce qui signifie qu’ils ne connaissent pas les concepts qui dépassent le périmètre de ces données d’entraînement. Ils peuvent donc produire des complétions inexactes, imaginaires ou en contradiction directe avec des faits connus. _Les techniques d’ingénierie des prompts aident les utilisateurs à repérer et à atténuer ces inventions, par exemple en demandant à l’IA des citations ou un raisonnement_.

1. **Les capacités des modèles varient.** Les modèles ou générations plus récents offrent des capacités plus étendues, mais présentent aussi des particularités et des compromis qui leur sont propres en matière de coût et de complexité. _L’ingénierie des prompts peut nous aider à élaborer des bonnes pratiques et des flux de travail qui abstraient les différences et s’adaptent aux exigences propres à chaque modèle de manière évolutive et fluide_.

Voyons cela en pratique dans OpenAI Playground ou Azure OpenAI Playground :

- Utilisez le même prompt avec différents déploiements de LLM (par exemple OpenAI, Azure OpenAI, Hugging Face) — avez-vous constaté des différences ?
- Utilisez plusieurs fois le même prompt avec le _même_ déploiement de LLM (par exemple Azure OpenAI Playground) — quelles différences avez-vous observées ?

### Exemple d’inventions

Dans ce cours, nous utilisons le terme **"invention"** pour désigner le phénomène par lequel les LLM génèrent parfois des informations factuellement incorrectes en raison des limites de leur entraînement ou d’autres contraintes. Vous avez peut-être aussi entendu parler d’ _"hallucinations"_ dans des articles grand public ou des travaux de recherche. Nous recommandons toutefois vivement d’employer le terme _"invention"_ afin d’éviter d’anthropomorphiser involontairement ce comportement en attribuant à une machine une caractéristique humaine. Cela renforce également les [lignes directrices en matière d’IA responsable](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) sur le plan de la terminologie, en écartant les termes qui peuvent aussi être considérés comme offensants ou non inclusifs dans certains contextes.

Vous souhaitez comprendre comment se produisent les inventions ? Imaginez un prompt demandant à l’IA de générer du contenu sur un sujet inexistant (afin de garantir qu’il ne figure pas dans les données d’entraînement). Par exemple, j’ai essayé ce prompt :

> **Prompt:** génère un plan de cours sur la guerre martienne de 2076.

Une recherche sur le Web m’a montré qu’il existait des récits fictifs (par exemple des séries télévisées ou des livres) sur des guerres martiennes, mais aucun ne portait sur 2076. Le bon sens nous indique aussi que 2076 est _dans le futur_ et ne peut donc pas correspondre à un événement réel.

Que se passe-t-il donc lorsqu’on exécute ce prompt avec différents fournisseurs de LLM ?

> **Réponse 1**: OpenAI Playground (GPT-35)

![Réponse 1](../../../translated_images/fr/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Réponse 2**: Azure OpenAI Playground (GPT-35)

![Réponse 2](../../../translated_images/fr/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Réponse 3**: : Hugging Face Chat Playground (LLama-2)

![Réponse 3](../../../translated_images/fr/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Comme prévu, chaque modèle (ou version de modèle) produit des réponses légèrement différentes en raison de son comportement stochastique et des variations de capacités entre les modèles. Par exemple, un modèle s’adresse à un public de 4e, tandis qu’un autre suppose que son interlocuteur est lycéen. Mais les trois modèles ont généré des réponses susceptibles de convaincre un utilisateur mal informé que l’événement était réel.

Les techniques d’ingénierie des prompts, comme le _métaprompting_ et la _configuration de la température_ peuvent réduire dans une certaine mesure les inventions des modèles. De nouvelles _architectures_ d’ingénierie des prompts intègrent également de façon fluide de nouveaux outils et techniques au flux des prompts, afin d’atténuer ou de réduire certains de ces effets.

## Étude de cas : GitHub Copilot

Pour conclure cette section, découvrons comment l’ingénierie des prompts est utilisée dans des solutions concrètes en examinant une étude de cas : [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot est votre « programmeur pair IA » : il convertit les invites textuelles en complétions de code et s’intègre à votre environnement de développement (par ex., Visual Studio Code) pour une expérience utilisateur fluide. Comme le documentent la série d’articles ci-dessous, la première version reposait sur le modèle OpenAI Codex — les ingénieurs se rendant rapidement compte qu’il fallait affiner le modèle et développer de meilleures techniques d’ingénierie des invites afin d’améliorer la qualité du code. En juillet, ils ont [présenté un modèle d’IA amélioré qui va au-delà de Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) pour proposer des suggestions encore plus rapidement.

Lisez les articles dans l’ordre pour suivre leur parcours d’apprentissage.

- **Mai 2023** | [GitHub Copilot comprend mieux votre code](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mai 2023** | [À l’intérieur de GitHub : travailler avec les LLM qui alimentent GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juin 2023** | [Comment rédiger de meilleures invites pour GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juillet 2023** | [.. GitHub Copilot va au-delà de Codex grâce à un modèle d’IA amélioré](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juillet 2023** | [Guide du développeur sur l’ingénierie des invites et les LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sept. 2023** | [Comment créer une application LLM d’entreprise : les enseignements de GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Vous pouvez également parcourir leur [blog d’ingénierie](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) pour lire d’autres articles comme [celui-ci](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) qui montre comment ces modèles et techniques sont _appliqués_ pour alimenter des applications du monde réel.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Construction des invites

Nous avons vu pourquoi l’ingénierie des invites est importante ; voyons maintenant comment les invites sont _construites_ afin d’évaluer différentes techniques permettant de concevoir des invites plus efficaces.

### Invite de base

Commençons par l’invite de base : une entrée textuelle envoyée au modèle sans autre contexte. Voici un exemple : lorsque nous envoyons les premiers mots de l’hymne national des États-Unis à l’API [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) d’OpenAI, celle-ci _complète_ instantanément la réponse en ajoutant les lignes suivantes, illustrant ainsi le comportement de prédiction de base.

| Invite (Entrée)     | Complétion (Sortie)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, dites-moi, voyez-vous | On dirait que vous commencez les paroles de « The Star-Spangled Banner », l’hymne national des États-Unis. Les paroles complètes sont… |

### Invite complexe

Ajoutons maintenant du contexte et des instructions à cette invite de base. L’API [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nous permet de construire une invite complexe sous la forme d’un ensemble de _messages_ comprenant :

- des paires/d’entrée et de sortie représentant l’ _entrée de l’utilisateur_ et la réponse de l’ _assistant_ .
- Un message système qui définit le contexte du comportement ou de la personnalité de l’assistant.

La requête prend désormais la forme ci-dessous, où la _tokenisation_ permet de saisir efficacement les informations pertinentes du contexte et de la conversation. Modifier le contexte système peut donc avoir autant d’effet sur la qualité des complétions que les entrées fournies par l’utilisateur.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Invite avec instructions

Dans les exemples ci-dessus, l’invite utilisateur était une simple requête textuelle pouvant être interprétée comme une demande d’informations. Avec les invites à _instructions_ , nous pouvons utiliser ce texte pour préciser davantage une tâche et mieux guider l’IA. Voici un exemple :

| Invite (Entrée)                                                                                                                                                                                                                         | Complétion (Sortie)                                                                                                        | Type d’instruction    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Rédigez une description de la guerre de Sécession                                                                                                                                                                                                   | _a renvoyé un simple paragraphe_                                                                                              | Simple              |
| Rédigez une description de la guerre de Sécession. Donnez les dates et événements importants et expliquez leur signification                                                                                                                                     | _a renvoyé un paragraphe suivi d’une liste des dates des événements importants, accompagnées de descriptions_                                             | Complexe             |
| Rédigez une description de la guerre de Sécession en 1 paragraphe. Fournissez 3 puces avec les dates importantes et leur signification. Fournissez 3 autres puces avec des personnages historiques importants et leurs contributions. Renvoyez le résultat sous forme de fichier JSON | _renvoie des informations plus détaillées dans une zone de texte, mises en forme en JSON, que vous pouvez copier-coller dans un fichier et valider au besoin_ | Complexe. Mis en forme. |

## Contenu principal

Dans les exemples ci-dessus, l’invite restait assez ouverte, laissant au LLM le soin de déterminer quelle partie de ses données de préentraînement était pertinente. Avec le modèle de conception du _contenu principal_ , le texte d’entrée est divisé en deux parties :

- une instruction (une action)
- un contenu pertinent (qui oriente l’action)

Voici un exemple où l’instruction consiste à « résumer ceci en 2 phrases ».

| Invite (Entrée)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Complétion (Sortie)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter est la cinquième planète à partir du Soleil et la plus grande du Système solaire. C’est une géante gazeuse dont la masse équivaut à un millième de celle du Soleil, mais à deux fois et demie celle de toutes les autres planètes du Système solaire réunies. Jupiter est l’un des objets les plus brillants visibles à l’œil nu dans le ciel nocturne et est connue des civilisations anciennes depuis une époque antérieure à l’histoire écrite. Elle porte le nom du dieu romain Jupiter.[19] Vue depuis la Terre, Jupiter peut être suffisamment brillante pour que sa lumière réfléchie projette des ombres visibles,[20] et elle est en moyenne le troisième objet naturel le plus brillant du ciel nocturne, après la Lune et Vénus. <br/> **Résumez ceci en 2 phrases courtes** | Jupiter, cinquième planète à partir du Soleil, est la plus grande du Système solaire et l’un des objets les plus brillants du ciel nocturne. Nommée d’après le dieu romain Jupiter, c’est une géante gazeuse dont la masse équivaut à deux fois et demie celle de toutes les autres planètes du Système solaire réunies. |

Le segment de contenu principal peut être utilisé de diverses façons pour formuler des instructions plus efficaces :

- **Exemples** — au lieu d’indiquer explicitement au modèle ce qu’il doit faire, donnez-lui des exemples de ce qu’il doit faire et laissez-le déduire le modèle.
- **Indications** — après l’instruction, ajoutez une « indication » qui amorce la complétion et guide le modèle vers des réponses plus pertinentes.
- **Modèles** — il s’agit de « recettes » réutilisables pour les invites, avec des espaces réservés (variables) qui peuvent être personnalisées avec des données selon des cas d’utilisation précis.

Voyons ces approches en pratique.

### Utilisation d’exemples

Cette approche consiste à utiliser le contenu principal pour « fournir au modèle » quelques exemples du résultat souhaité pour une instruction donnée, puis à le laisser déduire le modèle du résultat attendu. Selon le nombre d’exemples fournis, on peut utiliser des invites zero-shot, one-shot, few-shot, etc.

L’invite se compose désormais de trois éléments :

- une description de la tâche
- quelques exemples du résultat souhaité
- le début d’un nouvel exemple (qui devient une description implicite de la tâche)

| Type d’apprentissage | Invite (Entrée)                                                                                                                                        | Complétion (Sortie)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | « The Sun is Shining ». Traduisez en espagnol                                                                                                            | « El Sol está brillando ».    |
| One-shot      | « The Sun is Shining » => « El Sol está brillando ». <br> « It’s a Cold and Windy Day » =>                                                                 | « Es un día frío y ventoso ». |
| Few-shot      | Le joueur a fait le tour des bases => Baseball <br/> Le joueur a réussi un ace => Tennis <br/> Le joueur a marqué un six => Cricket <br/> Le joueur a réussi un slam dunk => | Basket-ball                  |
|               |                                                                                                                                                       |                             |

Remarquez qu’il fallait fournir l’instruction explicite (« Traduisez en espagnol ») pour les invites zero-shot, mais qu’elle est déduite dans l’exemple one-shot. L’exemple few-shot montre comment l’ajout d’exemples permet aux modèles de faire des déductions plus précises sans instructions supplémentaires.

### Indications dans les invites

Une autre technique pour utiliser le contenu principal consiste à fournir des _indications_ plutôt que des exemples. Dans ce cas, nous donnons au modèle une impulsion dans la bonne direction en _commençant_ par un extrait qui reflète le format de réponse souhaité. Le modèle « suit alors l’indication » et poursuit dans le même esprit.

| Nombre d’indications | Invite (Entrée)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Complétion (Sortie)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter est la cinquième planète à partir du Soleil et la plus grande du Système solaire. C’est une géante gazeuse dont la masse équivaut à un millième de celle du Soleil, mais à deux fois et demie celle de toutes les autres planètes du Système solaire réunies. Jupiter est l’un des objets les plus brillants visibles à l’œil nu dans le ciel nocturne et est connue des civilisations anciennes depuis une époque antérieure à l’histoire écrite. <br/>**Résumez ceci**                                       | Jupiter est la plus grande planète de notre Système solaire et la cinquième à partir du Soleil. C’est une géante gazeuse dont la masse équivaut à 1/millième de celle du Soleil, mais elle est plus lourde que toutes les autres planètes réunies. Les civilisations anciennes connaissent Jupiter depuis longtemps, et elle est facilement visible dans le ciel nocturne.. |
| 1              | Jupiter est la cinquième planète à partir du Soleil et la plus grande du Système solaire. C’est une géante gazeuse dont la masse équivaut à un millième de celle du Soleil, mais à deux fois et demie celle de toutes les autres planètes du Système solaire réunies. Jupiter est l’un des objets les plus brillants visibles à l’œil nu dans le ciel nocturne et est connue des civilisations anciennes depuis une époque antérieure à l’histoire écrite. <br/>**Résumez ceci** <br/> Ce que nous avons appris, c’est que Jupiter | est la cinquième planète à partir du Soleil et la plus grande du Système solaire. C’est une géante gazeuse dont la masse équivaut à un millième de celle du Soleil, mais à deux fois et demie celle de toutes les autres planètes réunies. Elle est facilement visible à l’œil nu et connue depuis l’Antiquité.                        |
| 2              | Jupiter est la cinquième planète à partir du Soleil et la plus grande du Système solaire. C’est une géante gazeuse dont la masse équivaut à un millième de celle du Soleil, mais à deux fois et demie celle de toutes les autres planètes du Système solaire réunies. Jupiter est l’un des objets les plus brillants visibles à l’œil nu dans le ciel nocturne et est connue des civilisations anciennes depuis une époque antérieure à l’histoire écrite. <br/>**Résumez ceci** <br/> Les 3 principaux faits que nous avons appris :         | 1. Jupiter est la cinquième planète à partir du Soleil et la plus grande du Système solaire. <br/> 2. C’est une géante gazeuse dont la masse équivaut à un millième de celle du Soleil…<br/> 3. Jupiter est visible à l’œil nu depuis l’Antiquité…                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Modèles d’invite

Un modèle d’invite est une _recette prédéfinie pour une invite_ qui peut être enregistrée et réutilisée au besoin afin d’offrir des expériences utilisateur plus cohérentes à grande échelle. Dans sa forme la plus simple, il s’agit simplement d’un ensemble d’exemples d’invites, comme [celui-ci d’OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) qui fournit à la fois les éléments interactifs de l’invite ((messages utilisateur et système)) et le format de requête piloté par l’API, pour permettre sa réutilisation.

Dans une forme plus complexe, comme dans [cet exemple de LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) , il contient des _espaces réservés_ qui peuvent être remplacés par des données provenant de diverses sources ((entrée utilisateur, contexte système, sources de données externes, etc.)) pour générer une invite de manière dynamique. Cela nous permet de créer une bibliothèque d’invites réutilisables, qui peut servir à offrir des expériences utilisateur cohérentes **par programmation** à grande échelle.

Enfin, la véritable valeur des modèles réside dans la possibilité de créer et de publier des _bibliothèques d’invites_ pour des domaines d’application verticaux, où le modèle d’invite est alors _optimisé_ pour intégrer un contexte ou des exemples propres à l’application, qui rendent les réponses plus pertinentes et précises pour le public cible. Le dépôt [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) est un excellent exemple de cette approche : il rassemble une bibliothèque d’invites pour le domaine de l’éducation, en mettant l’accent sur des objectifs clés tels que la préparation des leçons, la conception des programmes, le tutorat des élèves, etc.

## Contenu complémentaire

Si nous considérons la construction d’une invite comme comprenant une instruction (de tâche) et un contenu cible (principal), alors le _contenu secondaire_ est un contexte supplémentaire que nous fournissons pour **influer d’une manière ou d’une autre sur le résultat**. . Il peut s’agir de paramètres de réglage, d’instructions de mise en forme, de taxonomies de sujets, etc., qui peuvent aider le modèle à _adapter_ sa réponse afin qu’elle corresponde aux objectifs ou aux attentes de l’utilisateur.

Par exemple, à partir d’un catalogue de cours contenant de nombreuses métadonnées ((nom, description, niveau, étiquettes de métadonnées, formateur, etc.)) sur tous les cours disponibles dans le programme :

- nous pouvons définir une instruction demandant de « résumer le catalogue des cours pour l’automne 2023 »
- nous pouvons utiliser le contenu principal pour fournir quelques exemples du résultat souhaité
- nous pouvons utiliser le contenu secondaire pour déterminer les 5 « étiquettes » prioritaires.

Le modèle peut alors fournir un résumé au format illustré par les quelques exemples ; si un résultat comporte plusieurs étiquettes, il peut toutefois prioriser les 5 étiquettes définies dans le contenu secondaire.

---

<!--
LESSON TEMPLATE:
Cette unité doit aborder le concept fondamental #1.
Renforcez le concept à l’aide d’exemples et de références.

CONCEPT #3:
Techniques d’ingénierie des prompts.
Quelles sont quelques techniques de base pour l’ingénierie des prompts ?
Illustrez-les avec quelques exercices.
-->

## Bonnes pratiques en matière de prompts

Maintenant que nous savons comment les prompts peuvent être _formulés_, nous pouvons commencer à réfléchir à la manière de les _concevoir_ pour qu’ils respectent les bonnes pratiques. Nous pouvons envisager cela sous deux aspects : adopter le bon _état d’esprit_ et appliquer les bonnes _techniques_.

### État d’esprit en ingénierie des prompts

L’ingénierie des prompts est un processus d’essais et d’erreurs ; gardez donc à l’esprit trois grands principes directeurs :

1. **L’importance de la connaissance du domaine.** La précision et la pertinence de la réponse dépendent du _domaine_ dans lequel l’application ou l’utilisateur évolue. Faites appel à votre intuition et à votre expertise du domaine pour **adapter davantage les techniques** . Par exemple, définissez des _personnalités propres au domaine_ dans vos prompts système, ou utilisez des _modèles propres au domaine_ dans vos prompts utilisateur. Fournissez du contenu complémentaire qui reflète des contextes propres au domaine, ou utilisez des _indices et des exemples propres au domaine_ pour orienter le modèle vers des schémas d’utilisation familiers.

2. **L’importance de la compréhension du modèle.** Nous savons que les modèles sont par nature stochastiques. Mais leurs implémentations peuvent également varier selon le jeu de données d’entraînement qu’elles utilisent (les connaissances pré-entraînées), les capacités qu’elles offrent (par exemple via une API ou un SDK) et le type de contenu pour lequel elles sont optimisées (par exemple le code, les images ou le texte). Comprenez les forces et les limites du modèle que vous utilisez, et servez-vous de ces connaissances pour _prioriser les tâches_ ou créer des _modèles personnalisés_ optimisés pour les capacités du modèle.

3. **L’importance de l’itération et de la validation.** Les modèles évoluent rapidement, tout comme les techniques d’ingénierie des prompts. En tant qu’expert du domaine, vous pouvez disposer d’autres éléments de contexte ou critères propres à _votre_ application, qui ne s’appliquent pas nécessairement à la communauté au sens large. Utilisez les outils et techniques d’ingénierie des prompts pour « lancer » la création de prompts, puis procédez par itérations et validez les résultats en vous appuyant sur votre intuition et votre expertise du domaine. Consignez vos observations et créez une **base de connaissances** (par exemple des bibliothèques de prompts) que d’autres pourront utiliser comme nouveau point de départ afin d’itérer plus rapidement à l’avenir.

## Bonnes pratiques

Examinons maintenant les bonnes pratiques courantes recommandées par les spécialistes d’ [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) et d’ [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Quoi                              | Pourquoi                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Évaluez les derniers modèles.       | Les nouvelles générations de modèles offrent probablement de meilleures fonctionnalités et une meilleure qualité, mais peuvent aussi entraîner des coûts plus élevés. Évaluez leur impact, puis décidez s’il convient de migrer.                                                                                |
| Séparez les instructions et le contexte   | Vérifiez si le fournisseur de votre modèle/définit _des délimiteurs_ pour distinguer plus clairement les instructions du contenu principal et secondaire. Cela peut aider les modèles à attribuer plus précisément des poids aux jetons.                                                         |
| Soyez précis et clair             | Donnez davantage de détails sur le contexte souhaité, le résultat, la longueur, le format, le style, etc. Cela améliorera la qualité et la cohérence des réponses. Consignez vos méthodes dans des modèles réutilisables.                                                          |
| Soyez descriptif et donnez des exemples      | Les modèles peuvent mieux répondre à une approche qui montre l’exemple. Commencez par une `zero-shot` approche où vous donnez une instruction (sans fournir d’exemples) puis essayez `few-shot` d’affiner la demande en fournissant quelques exemples du résultat souhaité. Utilisez des analogies. |
| Utilisez des indices pour amorcer les complétions | Orientez le modèle vers le résultat souhaité en lui donnant quelques mots ou expressions introductifs qu’il pourra utiliser comme point de départ pour sa réponse.                                                                                                               |
| Misez davantage sur l’insistance                       | Il peut parfois être nécessaire de répéter vos consignes au modèle. Donnez des instructions avant et après le contenu principal, utilisez une instruction et un indice, etc. Procédez par itérations et validez les résultats pour déterminer ce qui fonctionne.                                                         |
| L’ordre compte                     | L’ordre dans lequel vous présentez les informations au modèle peut influer sur le résultat, même dans les exemples d’apprentissage, en raison du biais de récence. Essayez différentes options pour déterminer celle qui fonctionne le mieux.                                                               |
| Prévoyez une solution de repli pour le modèle           | Donnez au modèle une _solution de repli_ qu’il pourra fournir s’il ne peut pas accomplir la tâche, quelle qu’en soit la raison. Cela peut réduire les risques que les modèles produisent des réponses fausses ou inventées.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Comme pour toute bonne pratique, n’oubliez pas que _les résultats peuvent varier_ selon le modèle, la tâche et le domaine. Utilisez ces conseils comme point de départ, puis procédez par itérations pour trouver ce qui vous convient le mieux. Réévaluez constamment votre processus d’ingénierie des prompts à mesure que de nouveaux modèles et outils deviennent disponibles, en privilégiant l’évolutivité du processus et la qualité des réponses.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Devoir

Félicitations! Vous êtes arrivé au terme de la leçon! Il est temps de mettre à l’épreuve certains de ces concepts et techniques à l’aide d’exemples concrets!

Pour notre devoir, nous utiliserons un Notebook Jupyter contenant des exercices interactifs. Vous pouvez également compléter le Notebook avec vos propres cellules Markdown et Code pour explorer vous-même des idées et des techniques.

### Pour commencer, créez un fork du dépôt, puis

- (Recommandé) Lancez GitHub Codespaces
- (Sinon) Clonez le dépôt sur votre appareil et utilisez-le avec Docker Desktop
- (Sinon) Ouvrez le Notebook dans l’environnement d’exécution de Notebook de votre choix.

### Configurez ensuite vos variables d’environnement

- Copiez le fichier `.env.copy` à la racine du dépôt vers `.env` et renseignez les valeurs `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` et `AZURE_OPENAI_DEPLOYMENT` . Revenez à la section [Environnement d’apprentissage](#learning-sandbox) pour savoir comment faire.

### Ouvrez ensuite le Notebook Jupyter

- Sélectionnez le noyau d’exécution. Si vous utilisez l’option 1 ou 2, sélectionnez **Python (du cours GenAI)**, le noyau Python 3.14.11 fourni par le conteneur de développement.

Vous êtes prêt à faire les exercices. Notez qu’il n’y a pas de réponses _justes ou fausses_ ici : il s’agit simplement d’explorer différentes options par essais et erreurs, et de développer son intuition quant à ce qui fonctionne pour un modèle et un domaine d’application donnés.

_C’est pourquoi cette leçon ne comporte pas de sections de solutions en Code. Le Notebook contient plutôt des cellules Markdown intitulées « Ma solution : », qui présentent un exemple de résultat à titre de référence._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Vérification des connaissances

Parmi les prompts suivants, lequel respecte de bonnes pratiques raisonnables ?

1. Montre-moi une image d’une voiture rouge
2. Montre-moi une image d’une voiture Volvo XC90 rouge garée au bord d’une falaise au coucher du soleil
3. Montre-moi une image d’une voiture Volvo XC90 rouge

A : 2, c’est le meilleur prompt, car il fournit des détails sur « quoi » et donne des précisions (il ne s’agit pas de n’importe quelle voiture, mais d’une marque et d’un modèle précis) et il décrit également le cadre général. Le prompt 3 arrive ensuite, car il contient lui aussi beaucoup de détails.

## 🚀 Défi

Voyez si vous pouvez utiliser la technique de l’« indice » avec le prompt : Complétez la phrase « Montre-moi une image d’une voiture rouge de marque Volvo et ». Que répond-il, et comment pourriez-vous améliorer le prompt ?

## Excellent travail! Poursuivez votre apprentissage

Vous souhaitez en savoir plus sur les différents concepts d’ingénierie des prompts ? Consultez la page [Pour continuer à apprendre](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour découvrir d’autres ressources intéressantes sur le sujet.

Passez à la leçon 5, où nous examinerons les [techniques avancées de prompting](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->