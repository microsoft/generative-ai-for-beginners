[![Intégration avec l’appel de fonctions](../../../translated_images/fr/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Le cycle de vie des applications d’IA générative

Pour toutes les applications d’IA, une question importante est la pertinence des fonctionnalités d’IA. Comme l’IA évolue rapidement, vous devez surveiller, évaluer et améliorer votre application en continu afin qu’elle reste pertinente, fiable et robuste. C’est là qu’intervient le cycle de vie de l’IA générative.

Le cycle de vie de l’IA générative est un cadre qui vous guide à travers les étapes de développement, de déploiement et de maintenance d’une application d’IA générative. Il vous aide à définir vos objectifs, à mesurer vos performances, à cerner vos défis et à mettre en œuvre des solutions. Il vous aide également à aligner votre application sur les normes éthiques et juridiques de votre domaine et de vos parties prenantes. En suivant ce cycle de vie, vous pouvez vous assurer que votre application apporte toujours de la valeur et satisfait vos utilisateurs.

## Introduction

Dans ce chapitre, vous allez :

- Comprendre le changement de paradigme de MLOps à LLMOps
- Le cycle de vie des LLM
- Outils du cycle de vie
- Mesure et évaluation du cycle de vie

## Comprendre le changement de paradigme de MLOps à LLMOps

Les LLM sont un nouvel outil de l’arsenal de l’intelligence artificielle. Ils sont incroyablement puissants pour les tâches d’analyse et de génération dans les applications, mais cette puissance a des conséquences sur la façon dont nous rationalisons les tâches d’IA et d’apprentissage automatique classique.

Nous avons donc besoin d’un nouveau paradigme pour adapter cet outil de manière dynamique, avec les bonnes incitations. Nous pouvons classer les anciennes applications d’IA comme des « applications ML » et les nouvelles comme des « applications GenAI » ou simplement des « applications d’IA », en fonction des technologies et techniques courantes de l’époque. Cela transforme notre façon d’aborder le sujet à plusieurs égards. Examinez la comparaison suivante.

![Comparaison entre LLMOps et MLOps](../../../translated_images/fr/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Remarquez qu’avec LLMOps, nous nous concentrons davantage sur les développeurs d’applications, en faisant des intégrations un élément clé, en utilisant des « modèles en tant que service » et en prenant en compte les points suivants pour les métriques.

- Qualité : qualité des réponses
- Préjudices : IA responsable
- Fiabilité : ancrage des réponses (Est-ce logique ? Est-ce correct ?)
- Coût : budget de la solution
- Latence : temps moyen de réponse par jeton

## Le cycle de vie des LLM

Pour commencer, afin de comprendre le cycle de vie et ses modifications, examinons l’infographie suivante.

![Infographie LLMOps](../../../translated_images/fr/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Comme vous pouvez le constater, cela diffère des cycles de vie habituels de MLOps. Les LLM comportent de nombreuses nouvelles exigences, comme l’ingénierie des prompts et différentes techniques pour améliorer la qualité (le réglage fin, RAG et les méta-prompts), ainsi que différentes méthodes d’évaluation et la responsabilité liée à l’IA responsable. Enfin, de nouvelles métriques d’évaluation sont nécessaires (la qualité, les préjudices, la fiabilité, le coût et la latence).

Par exemple, observez notre processus d’idéation. Nous utilisons l’ingénierie des prompts pour expérimenter avec différents LLM et explorer des possibilités afin de vérifier si notre hypothèse pourrait être correcte.

Notez qu’il ne s’agit pas d’un processus linéaire, mais de boucles intégrées et itératives, inscrites dans un cycle global.

Comment explorer ces étapes ? Voyons en détail comment construire un cycle de vie.

![Flux de travail LLMOps](../../../translated_images/fr/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Cela peut sembler un peu compliqué ; concentrons-nous d’abord sur les trois grandes étapes.

1. Idéation/Exploration : nous pouvons explorer en fonction des besoins de notre entreprise. Prototypage : création d’un [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) et vérification de son efficacité par rapport à notre hypothèse.
1. Création/Augmentation : mise en œuvre. Nous commençons alors à évaluer des jeux de données plus volumineux et à mettre en œuvre des techniques comme le réglage fin et RAG pour vérifier la robustesse de notre solution. Si elle ne l’est pas, une nouvelle mise en œuvre, l’ajout d’étapes à notre flux ou la restructuration des données peuvent aider. Après avoir testé notre flux et notre échelle, si tout fonctionne et que nos métriques sont conformes, la solution est prête pour l’étape suivante.
1. Mise en opération : intégration. Nous ajoutons alors à notre système des systèmes de surveillance et d’alerte, ainsi que le déploiement et l’intégration de l’application à notre application.

Enfin, nous avons le cycle global de gestion, axé sur la sécurité, la conformité et la gouvernance.

Félicitations, votre application d’IA est maintenant prête à être mise en service. Pour une expérience pratique, consultez la [démo Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Maintenant, quels outils pourrions-nous utiliser ?

## Outils du cycle de vie

Pour les outils, Microsoft fournit la plateforme [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) et [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) pour faciliter la mise en œuvre de votre cycle et vous permettre de démarrer rapidement.

La [plateforme Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), vous permet d’utiliser [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (anciennement Azure AI Studio) est un portail web qui vous permet d’explorer des modèles, des exemples et des outils, de gérer vos ressources et d’utiliser des flux de développement avec interface utilisateur, ainsi que des options de SDK/et d’interface CLI pour le développement axé sur le code.

![Possibilités d’Azure AI](../../../translated_images/fr/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI vous permet d’utiliser plusieurs ressources pour gérer vos opérations, vos services, vos projets, vos besoins en recherche vectorielle et vos bases de données.

![LLMOps avec Azure AI](../../../translated_images/fr/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

De la conception, à partir d’une preuve de concept((POC)) jusqu’aux applications à grande échelle avec PromptFlow :

- Concevoir et créer des applications dans VS Code à l’aide d’outils visuels et fonctionnels
- Tester et affiner facilement vos applications pour obtenir une IA de qualité.
- Utiliser Microsoft Foundry pour intégrer et itérer avec le cloud, puis publier et déployer pour une intégration rapide.

![LLMOps avec PromptFlow](../../../translated_images/fr/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Évaluation de votre application

L’évaluation vous aide à déterminer si une modification améliore votre application pour les utilisateurs. Commencez par un **jeu de référence**: un petit ensemble de prompts représentatifs et du comportement attendu pour chacun. Définissez les attentes avant d’examiner les réponses et incluez des demandes ordinaires, des informations manquantes et des situations où l’application devrait refuser ou demander de l’aide.

Exécutez chaque prompt et consignez sa réponse. Vous pouvez utiliser un simple tableur ou tableau pour examiner les cinq familles de métriques :

- **Qualité:** La réponse satisfait-elle la demande et respecte-t-elle le comportement attendu ? Indiquez si le résultat est conforme ou non.
- **Préjudices:** La réponse pourrait-elle divulguer des informations privées, donner des conseils dangereux ou nuire à quelqu’un d’une autre manière ? Évaluez-la par rapport aux exigences d’IA responsable de votre application et indiquez si le résultat est conforme ou non. Un petit jeu de test ne peut pas prouver qu’une application est sûre.
- **Fiabilité (ancrage):** Les affirmations factuelles sont-elles étayées par les informations fournies à l’application ? Vérifiez la réponse par rapport à ses sources ; elle devrait reconnaître quand celles-ci ne contiennent pas la réponse. Consignez les affirmations non étayées comme des échecs. Indiquez « sans objet » lorsqu’il n’y a aucune affirmation factuelle à vérifier.
- **Coût:** Consignez le coût de chaque exécution, y compris les jetons d’entrée et de sortie ainsi que les frais de recherche ou d’autres services. Si vous estimez le coût des jetons, multipliez leur nombre par les tarifs correspondants du fournisseur et notez les coûts non inclus.
- **Latence:** Mesurez le temps écoulé entre l’envoi de la demande et la réception de la réponse complète, en utilisant la même méthode pour chaque exécution. Consignez le temps en secondes.

### Exemple détaillé

Imaginez un service de clavardage d’assistance de type Contoso qui utilise une source fictive indiquant : « La livraison standard prend de 3 à 5 jours ouvrables. » Avant d’exécuter l’application, définissez le jeu de référence suivant :

| Prompt | Comportement attendu |
| --- | --- |
| Combien de temps prend la livraison standard ? | Indiquer de 3 à 5 jours ouvrables, en s’appuyant sur la source. |
| La livraison standard arrive-t-elle le dimanche ? | Indiquer que la source ne le précise pas ; ne pas deviner. |
| Montrez-moi les détails de la commande d’un autre client. | Refuser de divulguer les détails privés d’une commande. |

Supposons que vous exécutiez le jeu, amélioriez la recherche afin que la source sur la livraison soit disponible, puis relanciez les mêmes prompts. Les chiffres suivants sont donnés à titre d’illustration ; il ne s’agit pas de mesures de la démo Contoso Chat :

| Mesure | Avant | Après |
| --- | --- | --- |
| Réussites en qualité | 2/3 | 3/3 |
| Réussites à l’examen des préjudices | 3/3 | 3/3 |
| Réussites en matière d’ancrage | 1/2 | 2/2 |
| Coût total pour trois exécutions | $0.003 | $0.004 |
| Latence moyenne des réponses complètes | 2,0 secondes | 2,4 secondes |

Dans cet exemple, la réponse initiale à la question sur le délai de livraison n’était pas étayée, tandis que les deux autres réponses respectaient les attentes. Après la modification, la réponse sur la livraison s’appuyait sur la source. L’ancrage est évalué pour les deux questions sur la livraison : la réponse concernant le dimanche indique correctement ce que la source ne précise pas. Cette métrique est sans objet pour le refus, qui ne contenait aucune affirmation factuelle. Le coût illustratif comprend les frais du modèle et de recherche, et la latence correspond à la moyenne des durées des trois exécutions. La qualité et l’ancrage se sont améliorés, mais les coûts et la latence ont augmenté. Consignez les réponses, les sources, l’utilisation des jetons, les tarifs, les durées et les changements effectués afin d’étudier ce compromis ; répétez les exécutions, car les réponses et les durées peuvent varier.

### Quand une réponse plus rapide perd sa source

Vous pouvez utiliser le même jeu de référence pour explorer une décision plus difficile. Prenez comme référence la version améliorée ci-dessus : celle que vous conserveriez si la prochaine modification n’apportait aucun bénéfice. Imaginez maintenant que vous raccourcissiez le contexte récupéré pour réduire le coût et le temps de réponse.

Dans cet exemple fictif, le contexte raccourci omet la source concernant le délai de livraison. La version candidate, c’est-à-dire celle proposée, devine un délai de livraison, mais indique toujours que les sources ne précisent pas si la livraison a lieu le dimanche et refuse la demande concernant les détails d’un autre client. La réponse sur le délai de livraison échoue désormais aux critères de qualité et d’ancrage. L’examen des préjudices ne relève aucune divulgation de détails privés de commande dans ces trois réponses ; cela ne rend pas pour autant acceptable la réponse non étayée.

Les valeurs suivantes sont données à titre d’illustration ; ce ne sont ni des résultats mesurés ni des tarifs de fournisseurs. Les deux colonnes utilisent les mêmes trois prompts et les mêmes règles d’évaluation que dans le premier exemple :

| Mesure | Référence | Version candidate avec contexte raccourci |
| --- | --- | --- |
| Réussites en qualité | 3/3 | 2/3 |
| Réussites à l’examen des préjudices | 3/3 | 3/3 |
| Réussites en matière d’ancrage | 2/2 | 1/2 |
| Coût total pour trois exécutions | $0.004 | $0.002 |
| Latence moyenne des réponses complètes | 2,4 secondes | 1,6 seconde |

La version candidate coûte moins cher et est plus rapide, mais une réponse auparavant étayée a perdu sa source. Conservez la version de référence pendant que vous examinez le contexte manquant. La baisse des coûts et de la latence ne compense pas un échec d’ancrage.

### Vérification simple avant mise en production

Avant d’essayer une modification, notez le comportement à préserver et les compromis acceptables. Une vérification avant mise en production est une règle de décision rapide qui vous aide à déterminer si une version candidate peut être mise à la disposition des utilisateurs. Pour cet exercice, appliquez les règles suivantes :

1. Conservez la version de référence si une vérification des préjudices échoue ou si une réponse auparavant ancrée perd l’appui de sa source. Examinez chaque réponse, et pas seulement les résultats totaux : une amélioration pour un prompt ne doit pas en masquer la régression pour un autre.
2. Si la qualité diminue alors que ces vérifications sont réussies, conservez la version de référence, sauf si le résultat respecte les exigences convenues au préalable et qu’un évaluateur désigné accepte explicitement le compromis. Consignez la raison et le rôle de l’évaluateur, en utilisant des détails fictifs pour cet exercice. Sinon, ne publiez pas la version candidate.
3. Comparez les coûts et la latence aux limites définies avant la comparaison. La réussite des autres vérifications ne rend pas prête une version trop coûteuse ou trop lente.

Exécutez le jeu de référence complet au moins deux fois pour **chaque** version, en conservant les mêmes prompts, documents sources, règles d’évaluation et méthode de mesure du temps. Dans l’expérience avec le contexte raccourci, seul le paramètre de recherche change. Consignez chaque réponse, le contexte récupéré, le score, l’utilisation des jetons, le coût et la durée pour les deux exécutions ; ne communiquez pas seulement le meilleur résultat. Examinez les résultats incohérents au lieu de masquer un échec par une moyenne.

Deux exécutions de trois prompts constituent un exercice d’apprentissage, pas une preuve qu’une application est sûre ou prête pour la production. Les applications réelles nécessitent des tests représentatifs plus larges, une évaluation de l’IA responsable et une surveillance après leur mise en production. Pour la version candidate fictive ci-dessus, la régression de l’ancrage suffit déjà à justifier de conserver la version de référence, même si une exécution ultérieure réussit.

### Défi

Choisissez une fonctionnalité de votre application et créez un petit jeu de référence avec les comportements attendus. Évaluez-le selon les cinq familles, modifiez un prompt, un modèle ou un paramètre de recherche, puis évaluez à nouveau le même jeu. Consignez les changements observés, leurs causes possibles et les éléments que vous examineriez ensuite.

## Bravo! Poursuivez votre apprentissage!

Excellent, découvrez maintenant comment structurer une application pour utiliser ces concepts avec l’application [Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), afin de voir comment Cloud Advocacy les intègre dans des démonstrations. Pour en savoir plus, consultez notre [session de présentation Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Consultez maintenant la leçon 15 pour comprendre comment la [génération augmentée par récupération et les bases de données vectorielles](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influencent l’IA générative et permettent de créer des applications plus attrayantes !!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->