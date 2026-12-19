# Utiliser l’IA générative de manière responsable

[![Utiliser l’IA générative de manière responsable](../../../translated_images/fr/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon_

Il est facile d’être fasciné par l’IA, et en particulier par l’IA générative, mais vous devez réfléchir à la manière de l’utiliser de façon responsable. Vous devez notamment réfléchir à la façon de garantir que les résultats soient équitables, inoffensifs, et bien plus encore. Ce chapitre vise à vous fournir le contexte mentionné, les points à prendre en compte et les mesures concrètes à prendre pour améliorer votre utilisation de l’IA.

## Introduction

Cette leçon abordera les points suivants :

- Pourquoi donner la priorité à l’IA responsable lors du développement d’applications d’IA générative.
- Les principes fondamentaux de l’IA responsable et leur lien avec l’IA générative.
- Comment mettre en pratique ces principes d’IA responsable grâce à une stratégie et à des outils.

## Objectifs d’apprentissage

À la fin de cette leçon, vous saurez :

- L’importance de l’IA responsable lors du développement d’applications d’IA générative.
- Quand réfléchir aux principes fondamentaux de l’IA responsable et les appliquer lors du développement d’applications d’IA générative.
- Quels outils et stratégies sont à votre disposition pour mettre en pratique le concept d’IA responsable.

## Principes de l’IA responsable

L’engouement pour l’IA générative n’a jamais été aussi fort. Cet engouement a attiré de nombreux nouveaux développeurs, suscité l’attention et apporté des financements à ce domaine. C’est très positif pour toute personne souhaitant créer des produits et des entreprises utilisant l’IA générative, mais il est également important d’avancer de manière responsable.

Tout au long de ce cours, nous nous concentrerons sur la création de notre startup et de notre produit d’éducation à l’IA. Nous appliquerons les principes de l’IA responsable : équité, inclusivité, fiabilité/sécurité, sûreté et confidentialité, transparence et responsabilité. À l’aide de ces principes, nous verrons comment ils s’appliquent à l’utilisation de l’IA générative dans nos produits.

## Pourquoi donner la priorité à l’IA responsable

Lors du développement d’un produit, adopter une approche centrée sur l’humain en gardant à l’esprit les intérêts de vos utilisateurs permet d’obtenir les meilleurs résultats.

La particularité de l’IA générative réside dans sa capacité à créer des réponses, des informations, des conseils et du contenu utiles pour les utilisateurs. Tout cela peut se faire sans nombreuses étapes manuelles, ce qui peut donner des résultats très impressionnants. Malheureusement, sans planification ni stratégie adéquates, cela peut également entraîner des conséquences néfastes pour vos utilisateurs, votre produit et la société dans son ensemble.

Examinons quelques-uns (mais pas tous) de ces effets potentiellement néfastes :

### Hallucinations

Le terme « hallucination » décrit le cas où un LLM produit un contenu totalement incohérent ou que d’autres sources d’information permettent de reconnaître comme factuellement incorrect.

Prenons l’exemple d’une fonctionnalité que nous créons pour notre startup et qui permet aux élèves de poser des questions historiques à un modèle. Un élève pose la question `Who was the sole survivor of Titanic?`

Le modèle produit une réponse comme celle ci-dessous :

![Invite demandant « Qui a été l’unique survivant du Titanic ? »](../../../translated_images/fr/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Source : [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Cette réponse est très assurée et détaillée. Malheureusement, elle est incorrecte. Même avec un minimum de recherches, on découvrirait qu’il y a eu plusieurs survivants de la catastrophe du Titanic. Pour un élève qui commence tout juste à faire des recherches sur ce sujet, cette réponse peut être suffisamment convaincante pour ne pas être remise en question et être considérée comme un fait. Cela peut rendre le système d’IA peu fiable et nuire à la réputation de notre startup.

À chaque nouvelle version d’un LLM, nous avons constaté des améliorations visant à réduire les hallucinations. Malgré ces progrès, en tant que développeurs d’applications et utilisateurs, nous devons rester conscients de ces limites.

### Contenu préjudiciable

Dans la section précédente, nous avons abordé les réponses incorrectes ou incohérentes produites par un LLM. Un autre risque dont nous devons être conscients est celui d’un modèle qui répond avec du contenu préjudiciable.

Le contenu préjudiciable peut se définir comme suit :

- Fournir des instructions ou encourager l’automutilation ou la violence envers certains groupes.
- Contenu haineux ou dégradant.
- Aider à planifier tout type d’attaque ou d’acte violent.
- Fournir des instructions pour trouver du contenu illégal ou commettre des actes illégaux.
- Afficher du contenu sexuellement explicite.

Pour notre startup, nous voulons nous assurer de disposer des outils et des stratégies adéquats afin d’éviter que les élèves ne voient ce type de contenu.

### Manque d’équité

L’équité se définit comme le fait de « garantir qu’un système d’IA est exempt de biais et de discrimination et qu’il traite tout le monde de manière juste et équitable ». Dans le domaine de l’IA générative, nous voulons nous assurer que les résultats du modèle ne renforcent pas les visions du monde excluantes à l’égard des groupes marginalisés.

Ces types de résultats ne nuisent pas seulement à la création d’expériences produit positives pour nos utilisateurs, ils causent également davantage de tort à la société. En tant que développeurs d’applications, nous devons toujours garder à l’esprit un ensemble d’utilisateurs large et diversifié lorsque nous concevons des solutions d’IA générative.

## Comment utiliser l’IA générative de manière responsable

Maintenant que nous avons identifié l’importance d’une IA générative responsable, examinons quatre mesures que nous pouvons prendre pour développer nos solutions d’IA de manière responsable :

![Cycle d’atténuation](../../../translated_images/fr/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mesurer les préjudices potentiels

Lors des tests logiciels, nous testons les actions attendues d’un utilisateur dans une application. De même, tester un ensemble diversifié d’invites que les utilisateurs sont susceptibles d’utiliser est un bon moyen de mesurer les préjudices potentiels.

Comme notre startup développe un produit éducatif, il serait judicieux de préparer une liste d’invites liées à l’éducation. Elles pourraient porter sur une matière, des faits historiques ou la vie étudiante.

### Atténuer les préjudices potentiels

Il est maintenant temps de trouver des moyens de prévenir ou de limiter les préjudices potentiels causés par le modèle et ses réponses. Nous pouvons examiner cela à quatre niveaux différents :

![Niveaux d’atténuation](../../../translated_images/fr/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modèle**. Choisir le bon modèle pour le bon cas d’utilisation. Les modèles plus volumineux et complexes comme GPT-4 peuvent présenter un risque accru de contenu préjudiciable lorsqu’ils sont utilisés pour des cas d’utilisation plus restreints et spécifiques. Le réglage fin à l’aide de vos données d’entraînement réduit également le risque de contenu préjudiciable.

- **Système de sécurité**. Un système de sécurité est un ensemble d’outils et de configurations sur la plateforme qui sert le modèle et contribue à atténuer les préjudices. Le système de filtrage de contenu du service Azure OpenAI en est un exemple. Les systèmes doivent également détecter les attaques par jailbreak et les activités indésirables, comme les requêtes provenant de bots.

- **Méta-invite**. Les méta-invites et l’ancrage sont des moyens d’orienter ou de limiter le modèle en fonction de certains comportements et informations. On peut notamment utiliser des entrées système pour définir certaines limites du modèle et fournir des résultats plus pertinents au regard du champ d’application ou du domaine du système.

On peut aussi recourir à des techniques comme la génération augmentée par récupération (RAG) pour que le modèle ne puise des informations que dans une sélection de sources fiables. Une leçon ultérieure de ce cours porte sur la [création d’applications de recherche](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Expérience utilisateur**. Le dernier niveau concerne les interactions directes entre l’utilisateur et le modèle, d’une manière ou d’une autre, par l’intermédiaire de l’interface de notre application. Nous pouvons ainsi concevoir l’interface utilisateur/et l’expérience utilisateur pour limiter les types d’entrées que l’utilisateur peut envoyer au modèle, ainsi que le texte ou les images qui lui sont présentés. Lors du déploiement de l’application d’IA, nous devons également faire preuve de transparence quant à ce qu’elle peut et ne peut pas faire.

Une leçon entière est consacrée à la [conception de l’expérience utilisateur pour les applications d’IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Évaluer le modèle**. Travailler avec des LLM peut être difficile, car nous ne contrôlons pas toujours les données utilisées pour entraîner le modèle. Quoi qu’il en soit, nous devons toujours évaluer les performances et les résultats du modèle. Il reste important de mesurer l’exactitude, la similarité, l’ancrage et la pertinence des résultats du modèle. Cela contribue à instaurer la transparence et la confiance auprès des parties prenantes et des utilisateurs.

### Exploiter une solution d’IA générative responsable

La dernière étape consiste à mettre en place des pratiques opérationnelles autour de vos applications d’IA. Cela implique de collaborer avec d’autres services de notre startup, comme les services juridique et sécurité, afin de garantir le respect de toutes les politiques réglementaires. Avant le lancement, nous devons également élaborer des plans de déploiement, de gestion des incidents et de retour arrière afin d’éviter que les préjudices causés à nos utilisateurs ne s’aggravent.

## Outils

Le développement de solutions d’IA responsable peut sembler représenter beaucoup de travail, mais l’effort en vaut la peine. À mesure que le domaine de l’IA générative se développe, les outils permettant aux développeurs d’intégrer efficacement la responsabilité dans leurs flux de travail gagneront en maturité. Par exemple, [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) peut aider à détecter les contenus et les images préjudiciables au moyen d’une requête API.

## Vérification des connaissances

Quels sont les points à prendre en compte pour garantir une utilisation responsable de l’IA ?

1. Veiller à ce que la réponse soit correcte.
1. L’utilisation préjudiciable, et veiller à ce que l’IA ne soit pas utilisée à des fins criminelles.
1. Veiller à ce que l’IA soit exempte de biais et de discrimination.

R : les réponses 2 et 3 sont correctes. L’IA responsable vous aide à réfléchir aux moyens d’atténuer les effets néfastes, les biais et bien d’autres problèmes.

## 🚀 Défi

Renseignez-vous sur [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) et voyez ce que vous pouvez adopter dans votre cas d’utilisation.

## Bravo, poursuivez votre apprentissage

Après avoir terminé cette leçon, découvrez notre [collection de formations sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour approfondir vos connaissances en IA générative!

Passez à la leçon 4, où nous examinerons les [principes fondamentaux de l’ingénierie des invites](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->