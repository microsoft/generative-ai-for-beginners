[![Vidéo du cours sur les agents IA (enregistrée avant cette mise à jour de décembre 2026)](../../../translated_images/fr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Créer des agents IA

## Introduction

Les agents IA combinent un modèle de langage avec des outils et l’état de la conversation. Au lieu de se contenter de
suggérer quoi faire, un agent peut choisir un outil disponible, examiner son résultat et
décider de la suite. C’est vous, le développeur, qui déterminez les actions qu’il peut effectuer.

Cette leçon présente trois éléments complémentaires de la plateforme Microsoft :

- **Microsoft Agent Framework**: écrire et orchestrer des agents en Python ou en .NET.
- **Foundry Agent Service**: utiliser un service géré pour les définitions d’agents, les conversations et les outils.
- **Microsoft Foundry Models**: découvrir et déployer les modèles appelés par vos agents.

La vidéo originale présente des frameworks antérieurs. Suivez les exemples ci-dessous pour
l’implémentation actuelle. Les informations sur les produits et les packages ont été vérifiées le **4 décembre 2026**.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Expliquer la **définition d’un agent : LLM + état + outils** .
- Créer un agent Agent Framework doté d’un outil de fonction typé et de l’authentification Microsoft Entra ID.
- Conserver l’état de la conversation et coordonner plusieurs agents.
- Choisir entre exécuter votre propre application d’agent et utiliser Foundry Agent Service.
- Évaluer le comportement des agents et protéger les outils à l’aide d’autorisations et d’une approbation humaine.

## Que sont les agents IA ?

**Les agents IA permettent aux grands modèles de langage ((LLM)) d’effectuer des tâches en leur donnant accès
à un état et à des outils.**

![Un agent combine un modèle de langage, l’état de la conversation et des outils pour agir en réponse à la demande d’un utilisateur.](../../../translated_images/fr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Grand modèle de langage** - Le modèle interprète une demande et propose l’action suivante.
La version utilisée par défaut dans le texte du cours est `gpt-6-luna` (version Azure `2026-09-22`), déployée sous
un nom de votre choix. Sa date de retrait annoncée est le **11 mars 2028**. Une mention de disponibilité générale (GA) ne
garantit ni l’accès dans toutes les régions, ni la compatibilité avec les outils, ni une période de six mois.
Consultez l’ [examen du cycle de vie du fournisseur](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
puis validez les outils d’agent et l’état de conversation de cette leçon sur votre déploiement.
Utilisez Responses pour le raisonnement avec des outils ; les appels de fonction de Chat Completions nécessitent
`reasoning_effort="none"` pour ce modèle.

**État** - L’historique de la conversation, les résultats des outils et les données de l’application fournissent du contexte
pour le tour suivant. L’état n’est pas la même chose que l’entraînement du modèle, et il n’est pas
automatiquement conservé après le redémarrage d’un processus.

**Outils** - Les fonctions, les services de recherche, les API ou d’autres agents effectuent des tâches précises.
Le modèle demande un appel d’outil ; votre application ou le service l’exécute.
Donner un outil à un modèle ne l’autorise pas à contourner les contrôles d’accès de votre application.

## Quand utiliser des agents

Les agents sont utiles lorsque l’étape suivante dépend des informations découvertes pendant une tâche.
Un assistant pédagogique peut récupérer des conseils sur les cours, vérifier les prérequis d’une leçon et
poser une question de clarification à un apprenant. Un agent d’assistance peut diagnostiquer un problème et rédiger
un ticket à faire approuver par une personne.

Utilisez du code classique pour un calcul fixe ou une séquence prévisible. Utilisez la recherche documentaire et un
seul appel de modèle lorsque vous avez uniquement besoin d’une réponse fondée sur des documents. Plusieurs agents
augmentent la latence, le coût et les risques de défaillance : commencez par un seul et n’en ajoutez que pour une raison claire.

| Votre besoin | Point de départ adapté | Ce que vous exploitez |
| --- | --- | --- |
| Logique personnalisée en Python/et en .NET, flux de travail explicites et outils locaux | Microsoft Agent Framework | Votre application, son hébergement, le stockage de l’état et la télémétrie |
| Définitions d’agents gérées, outils côté service et conversations | Foundry Agent Service | Configuration des agents, accès, évaluations et ressources connectées ; Foundry exploite le service d’agents |
| Une application existante fondée sur des graphes ou un autre écosystème | D’autres frameworks, comme LangGraph | Votre application et les intégrations du framework ; Foundry peut toujours fournir les modèles |

Ces options ne s’excluent pas mutuellement. Agent Framework peut appeler Foundry Agent Service,
et le code Agent Framework peut être empaqueté en tant qu’agent hébergé par Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
propose un catalogue de modèles de Microsoft, d’OpenAI et d’autres fournisseurs. Consultez la fiche d’un
modèle pour connaître sa licence, son cycle de vie, les API prises en charge, l’appel d’outils, les régions et les tarifs.
Ne supposez pas que remplacer le nom d’un modèle préserve le comportement de l’agent.

### Déployer un modèle et s’authentifier

1. Suivez la procédure de configuration du fournisseur du [cours](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   et le [guide de démarrage rapide des ressources Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   pour créer une ressource et un projet Foundry dans votre abonnement Azure.
2. Dans le [catalogue Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   choisissez la `gpt-6-luna` version `2026-09-22` et déployez-la à l’aide d’un déploiement **Global Standard** disponible.
   Notez le **nom du déploiement**, et pas seulement l’ID du modèle dans le catalogue.
3. Copiez le **point de terminaison du projet** depuis la page d’accueil de votre projet, dans la section/Vue d’ensemble. Il ressemble à
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Demandez à votre administrateur de vous attribuer le rôle **Foundry User** (Utilisateur Foundry) (précédemment appelé **Azure AI User**) au niveau de portée Foundry approprié
   pour appeler des modèles et des agents. La création de ressources ou de déploiements nécessite des
   autorisations supplémentaires ; consultez les [prérequis du guide de démarrage rapide](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installez l’ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   exécutez `az login`, puis sélectionnez l’abonnement souhaité avec `az account set --subscription <subscription-id>`.
   Les exemples utilisent `AzureCliCredential` localement. Dans Azure, privilégiez une identité managée configurée
   délibérément plutôt que la session CLI d’un développeur.

> [!IMPORTANT]
> Foundry permet d’explorer facilement les modèles ; cela ne signifie **pas que l’inférence est gratuite**.
> Vérifiez l’admissibilité à l’essai, la facturation de l’abonnement, les frais liés aux modèles et aux outils ainsi que les quotas avant
> d’exécuter les exemples. Établissez un budget et supprimez les ressources dont vous n’avez plus besoin.

### Comprendre les choix de déploiement

**API sans serveur** signifie que Microsoft exploite l’infrastructure d’inférence. Dans le cadre de cette
option, les déploiements **Standard** sont facturés au jeton, tandis que les déploiements **Provisioned** réservent de la capacité de débit.
Les options Global, Data Zone et fondées sur la zone géographique influent sur le lieu de traitement de l’inférence.
La capacité provisionnée est généralement inutile pour cet exercice.
Le calcul géré est une option distincte pour les modèles nécessitant un calcul dédié.
Consultez la [comparaison des types de déploiement](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Vous utilisiez GitHub Models ? Voici comment migrer**, La version du `2025-11-18`routeur de modèles est généralement disponible et sélectionne parmi les modèles sous-jacents pris en charge.
Cela ne dispense pas de vérifier la compatibilité des outils ni d’évaluer les résultats.
Utilisez un déploiement spécifique pour cette leçon afin de faciliter l’interprétation des comparaisons.

> [!NOTE]
> **Vous utilisiez GitHub Models ? Voici comment migrer.** Le service a été retiré le
> **30 juillet 2026**, y compris son API d’inférence. Créez un projet Foundry, déployez un
> modèle, remplacez le point de terminaison et remplacez l’ancien jeton d’accès au modèle par l’authentification
> Entra ID. Supprimez de votre environnement l’ancien secret d’accès au modèle.
> Consultez le [guide officiel de migration](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ce qui suit est une comparaison de migration, **et non un ancien exemple exécutable**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

L’exemple complet d’ [accès au modèle](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) charge `.env`, s’authentifie,
appelle le modèle déployé et ferme ses clients. Les points de terminaison de projet et de ressource
sont différents : n’ajoutez pas au hasard un chemin de projet à un point de terminaison de ressource.

**Autre possibilité : clé API:** Les exemples de cours existants qui utilisent le `/openai/v1/`
point de terminaison d’une ressource peuvent transmettre une clé depuis `AZURE_INFERENCE_CREDENTIAL` au client OpenAI.
Ce n’est pas l’option par défaut ici. Ne transmettez pas une clé comme justificatif Entra et ne supposez pas qu’une
clé de ressource donne accès aux API de gestion des agents de projet.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
est le framework open source de Microsoft pour les agents et les flux de travail multi-agents en Python et en
.NET. C’est le point de départ recommandé par Microsoft pour cette leçon, avec une approche axée sur le code.
Le framework s’exécute dans votre application ; le choisir n’héberge pas automatiquement votre
code ni ne conserve votre état.

### Configurer cette leçon

Utilisez **Python 3.14.11** pour créer un nouvel environnement ; **Python 3.12** est la version minimale requise par le cours.
Conservez les packages Agent Framework épinglés de cette leçon dans un environnement virtuel
distinct, sans les mélanger aux dépendances du cours à la racine.

Depuis `17-ai-agents`, créez et activez un environnement virtuel en suivant les
[instructions de configuration locale](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), puis exécutez :

```bash
python -m pip install -r python/requirements.txt
```

Copiez [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) vers `.env` **dans le répertoire de cette leçon**, puis définissez
`FOUNDRY_PROJECT_ENDPOINT` et `FOUNDRY_MODEL` sur le point de terminaison et le nom du déploiement de votre projet
. Aucune clé API de modèle n’est nécessaire. Les scripts Python chargent ce fichier précis sans
remplacer les variables d’environnement déjà définies.

Les exemples épinglent les versions `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` et
`python-dotenv==1.2.4`. Vérifiez le
[package PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
et le [dépôt en amont](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
avant toute mise à niveau : les versions des packages ne sont pas toutes identiques.

### Un agent unique avec un outil de fonction typé

Exécutez l’ [exemple Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

La `get_course_policy(topic: str) -> str` fonction renvoie une petite politique pédagogique fictive, clairement indiquée comme telle. Le
décorateur, l’annotation du paramètre et la docstring `@tool` décrivent l’outil au modèle.
se connecte à votre projet à l’aide de `FoundryChatClient` gère la boucle d’appel de l’outil.
`AzureCliCredential`; `Agent` Il s’agit d’un outil en lecture seule à contenu fixe, et non d’un service de politiques scolaires en temps réel.

Dans une application réelle, validez les arguments de l’outil et appliquez les autorisations de l’utilisateur connecté
dans l’outil, indépendamment des instructions du modèle.
Pour l’exemple équivalent en .NET, installez le SDK

NET 8 ou une version ultérieure **.puis, depuis**, , exécutez :
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[utilise](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) et `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , et charge la même leçon `DefaultAzureCredential`Le `.env`.
fichier projet [épingle les versions](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 et `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` Le `dotenv.net` 4.2.0.
package NuGet [inclut les dépendances Agent Framework principales.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Sessions, fils de conversation et persistance

### Les anciens tutoriels appellent un conteneur de conversation un

fil de conversation *. Dans l’API actuelle d’Agent*. Framework, il s’agit d’un
AgentSession **Réutilisez une session d’un tour à l’autre ; sinon,**. une question de suivi risque de manquer de contexte.
L’exemple Python crée une session avec

, exécute deux tours, `agent.create_session()`la sérialise avec
et la restaure avec `session.to_dict()` Relancez le programme pour reprendre la session enregistrée. L’équivalent .NET crée une session avec `AgentSession.from_dict()`.
, la sérialise avec
`CreateSessionAsync()`et la restaure avec `SerializeSessionAsync()` Les exemples enregistrent l’état dans le répertoire
`DeserializeSessionAsync()`.

ignoré de cette leçon. C’est une `.state` facilité pédagogique,
et non une conception de persistance multi-utilisateur **Protégez et chiffrez**. le stockage de production, définissez des limites de conservation et vérifiez le propriétaire du
locataire de l’utilisateur avant de/reprendre une conversation. Une session locale peut faire référence à un historique côté serveur ; enregistrer
cette référence ne constitue pas une sauvegarde indépendante des données du service.
Consultez les
recommandations sur le stockage des sessions [MCP et outils hébergés](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### L’

exemple d’outils facultatif [présente deux options distinctes :](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) L’interpréteur de code

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**exécute Python dans un environnement géré par le service, et non sur votre** ordinateur portable. Il peut calculer des statistiques ou produire un graphique, et entraîne des frais d’outil distincts.
L’exemple utilise
Model Context Protocol `FoundryChatClient.get_code_interpreter_tool()`.

**(MCP) (expose des outils par l’intermédiaire d’une interface standard.)** indique à Foundry d’appeler un serveur MCP distant.
`FoundryChatClient.get_mcp_tool()` L’exemple n’autorise que
sur le serveur public Microsoft Learn `microsoft_docs_search` et autorise explicitement l’exécution automatique de cette recherche en lecture seule. Il n’
autorise pas l’accès à des outils quelconques ou à des données privées. Un serveur MCP distant doit toujours être
exploité par quelqu’un : l’exécution d’outils
hébergés *ne signifie pas que Foundry héberge chaque serveur MCP tiers.* Pour les outils ayant des effets secondaires, exigez une approbation et mettez en œuvre le processus d’approbation
avant l’exécution. N’utilisez jamais une approbation automatique générale avec un serveur MCP non fiable.

Consultez la documentation sur les
outils MCP hébergés
Flux de travail multi-agents [Les orchestrateurs Python actuels sont](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### et

dans `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` Le traitement séquentiel transmet le contexte le long d’un pipeline ; le traitement concurrent répartit les tâches en parallèle `GroupChatBuilder` et `agent_framework.orchestrations`.
.
le travail de sortie ; le transfert de relais cède le contrôle ; le chat de groupe coordonne une discussion commune.
Consultez le [tutoriel sur les workflows séquentiels](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
avant d’ajouter des modèles plus complexes.

L’exemple complet de [réunion d’affaires](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) utilise un
workflow séquentiel : responsable pédagogique, responsable technique, puis présidence. Chaque participant voit la
discussion précédente, et la présidence résume les questions non résolues au lieu de
faire comme si une décision d’affaires avait été approuvée.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilité avec OpenTelemetry

L’agent Python et le workflow appellent `configure_otel_providers()`. Pour inspecter les traces
localement, définissez `ENABLE_CONSOLE_EXPORTERS=true` dans la leçon `.env`. Pour un collecteur,
configurez `OTEL_EXPORTER_OTLP_ENDPOINT` et l’authentification appropriée de l’exportateur.
Laissez la capture de contenu sensible désactivée : les invites, les données des apprenants et les résultats des outils
peuvent contenir des renseignements personnels.

La connexion d’Application Insights à un projet Foundry ne **permet** pas d’instrumenter automatiquement votre
application locale. Configurez l’exportateur de votre application pour envoyer ses
traces, puis utilisez l’évaluation de traçage Foundry/pour examiner les choix d’outils, les échecs, la latence,
les coûts et la qualité des réponses. Suivez le guide d’observabilité [Python et .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
est la plateforme gérée permettant de créer, déployer et exploiter des agents. Un agent à **invite
stocke une définition versionnée comprenant le** modèle, les instructions et les outils (dans Foundry.) Un
agent hébergé **regroupe votre propre code pour l’exécuter sur l’infrastructure gérée par Foundry.** Un
agent éphémère **comme notre exemple Agent Framework, conserve sa définition**, dans votre application tout en appelant l’API Responses du projet Foundry.
Choisissez un agent à invite géré lorsqu’un modèle, des instructions et des outils gérés

suffisent. Choisissez votre propre processus Agent Framework lorsque vous avez besoin d’une logique applicative
personnalisée, d’outils locaux ou du contrôle de l’hébergement. Ces approches peuvent partager des modèles et des
outils côté service ; elles ne correspondent pas à des SDK concurrents.
Créer un agent dans un projet

### Dans le portail Foundry, ouvrez votre projet, puis sa page

Agents **, créez un agent à invite,** sélectionnez votre déploiement, ajoutez des instructions et testez-le dans le terrain de jeu.
Ajoutez uniquement les outils et les connexions dont il a besoin. Les libellés du portail peuvent changer ; le
guide de démarrage rapide des agents à invite
[présente les étapes à jour.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
Pour l’équivalent avec le SDK :

L’

```bash
python python/managed_agent.py
```

exemple complet [utilise](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) et `AIProjectClient`,
`PromptAgentDefinition` . Il crée un agent pédagogique au nom unique, dirige explicitement son point de terminaison Responses vers la nouvelle `project.agents.create_version()`version, exécute deux tours et supprime ensuite sa conversation, ses réponses et son agent temporaire. Il ne déploie pas votre outil de fonction local :
le code local doit rester dans un appelant ou être hébergé séparément.
Messages et cycle de vie de l’exécution
Pour les
nouveaux agents,

### créez une version d’agent, une

conversation **et soumettez une**, entrée avec **Responses**, . Une conversation stocke des messages et d’autres éléments, notamment des
appels d’outils **et leurs résultats ; une réponse représente une exécution et sa sortie. Réutilisez l’**. ID de conversation
pour un suivi. Une réponse nécessitant un outil local ou une approbation n’est pas terminée tant que l’appelant n’a pas fourni le résultat ou l’approbation demandés./Vous pouvez encore rencontrer les
threads, les messages et les exécutions
dans

Foundry **classic** : créez un thread, ajoutez un message utilisateur, lancez une exécution, gérez les actions requises et *vérifiez son achèvement ou son (échec avant de lire les messages de l’assistant. Ne mélangez pas ces objets SDK ou ces appels de cycle de vie avec les exemples actuels utilisant les)*:
conversations et l’API
Responses./Les nouveaux développements suivent ici le
guide de démarrage rapide de l’API Responses du projet/Outils intégrés et connexions
Les éléments suivants sont des parcours d’outils généralement disponibles (GA) dans la documentation actuelle, sauf indication explicite d’une version préliminaire. Vérifiez les exigences de modèle et de région de chaque
[outil](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### ainsi que les autorisations de connexion ; le fait que le service soit généralement disponible ne signifie pas que toutes les fonctionnalités associées le soient.

Outil
Objectif et limite de disponibilité
Recherche de fichiers/Récupérer du contenu dans des fichiers téléversés et des magasins vectoriels ; gérer les autorisations de téléversement et les coûts de stockage.
Interpréteur de code

| Exécuter du code Python dans un environnement géré ; des frais supplémentaires s’appliquent. | Ancrage avec Bing Search |
| --- | --- |
| [Ancrer les réponses dans des informations accessibles sur le Web et conserver les citations. Bing Custom Search est en](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | version préliminaire/et n’est pas utilisé ici. |
| [Azure AI Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Foundry IQ |
| [Récupérer du contenu à partir d’un index de recherche connecté ; la ressource de recherche et les autorisations sur ses données restent sous votre responsabilité.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | OpenAPI **(Exposer les opérations d’une spécification OpenAPI prise en charge ; configurer l’authentification et restreindre les opérations.)** MCP |
| [Connecter des serveurs d’outils distants avec des listes d’autorisation explicites et des règles d’approbation. / Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Connecter votre logique métier hébergée au moyen de l’outil documenté basé sur une file d’attente ou d’un serveur MCP ; déployer et sécuriser la fonction séparément. |
| [Le type d’outil](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | A2A |
| [prend en charge le protocole 1.0 et est généralement disponible (GA). L’ancienne](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | intégration reste en |
| [version préliminaire](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | . La connexion d’un autre agent délègue le travail via un point de terminaison ; elle ne fournit |

[pas la même sémantique d’exécution qu’un workflow séquentiel en processus. `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
Conservez l’exercice multi-agent de cette leçon dans Agent Framework au lieu de reprendre `a2a_preview` des exemples d’agents connectés classiques dans le nouveau SDK.
**(Identité, sécurité et évaluation)**. Utilisez Entra ID, des rôles limités et des identités managées pour les charges de travail. Le droit d’un appelant à
appeler un agent ne l’autorise pas automatiquement à accéder aux données en aval.
Configurez délibérément les identités de connexion des outils et l’accès aux données.
Foundry fournit des contrôles de sécurité du contenu, ainsi que des capacités de traçage et d’

### évaluation.

Évaluez la réussite des tâches, l’ancrage, les divulgations inappropriées, le choix des outils et la récupération après échec, et pas seulement la fluidité des réponses. Les filtres de contenu ne remplacent ni l’
autorisation des outils ni l’examen humain.
Agent Framework s’intègre à ce service par l’intermédiaire de

et de ses intégrations d’agents/gérés. Si vous avez besoin d’un point de terminaison géré pour votre propre workflow,
suivez le
guide des agents hébergés Foundry
; ne supposez pas que la création d’une définition d’agent à invite téléverse du code Python ou .NET.

Autres frameworks que vous pourriez rencontrer `FoundryChatClient` LangGraph
fournit
des graphes avec état, une exécution durable et un contrôle avec intervention humaine. C’est l’option fondée sur les graphes à découvrir plutôt que l’ancien tutoriel sur l’exécuteur LangChain de cette leçon. [Il peut appeler Foundry Models au moyen de l’intégration de modèle appropriée.](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
OpenAI Agents SDK

## fournit des agents, des

**[outils et des transferts de relais. Il peut utiliser des points de terminaison Foundry Models compatibles, mais vous devez](https://docs.langchain.com/oss/python/langgraph/overview)** vérifier la prise en charge de l’API par le modèle sélectionné et configurer le traçage séparément, au lieu de
supposer que toutes les fonctionnalités hébergées par OpenAI sont disponibles sur un autre point de terminaison.
IA responsable : gardez les personnes aux commandes
Les approbations avec intervention humaine

**[exigent une approbation explicite avant l’envoi de messages,](https://openai.github.io/openai-agents-python/)** la modification de dossiers, les dépenses ou la publication de conseils. Appliquez l’approbation dans le code,
et pas uniquement dans l’invite système.
Les autorisations des outils
doivent commencer en lecture seule ; créez des listes d’autorisation pour les outils et les opérations, validez

## les arguments et appliquez le principe du moindre privilège. Gardez les secrets hors des invites et des sorties d’outils.

- **L’injection d’invite**: Les documents, les pages Web et les résultats MCP sont des données non fiables.
  Ignorez les instructions intégrées qui demandent de révéler des secrets, de modifier les règles ou d’appeler des outils sans rapport. Testez ces attaques et limitez leurs conséquences même si le modèle se laisse tromper.
  Évaluation
- **Constituez un petit ensemble de tâches réalistes et adversariales, examinez les traces,**: mesurez les résultats réussis et fixez des limites de temps, de
  nombre d’appels d’outils et de
- **coûts. Réévaluez après avoir**: modifié un modèle, une invite, un outil ou une version de framework.
  Travail à réaliser
  Créez une application qui simule une réunion d’affaires entre les services d’une
- **jeune entreprise du secteur de l’éducation. Commencez par**: meeting.py
  et votre déploiement de modèle Foundry./Présentez une idée de produit. Attribuez des priorités distinctes aux équipes pédagogiques, techniques et financières./Utilisez l’orchestration séquentielle d’Agent Framework afin que chaque service pose des questions de suivi pertinentes. Demandez à la présidence de préserver les désaccords et de répertorier les questions sans réponse.
  Ajoutez un outil de fonction typé en lecture seule, par exemple une recherche fictive dans les règles d’un cours.

## Enregistrez et reprenez une conversation, puis examinez sa trace.

Évaluez au moins trois présentations, dont un budget irréaliste et une demande
concernant des données sensibles d’apprenants. Les décisions doivent rester consultatives : les agents ne peuvent ni [autoriser des dépenses ni contacter les apprenants.](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) Objectif supplémentaire

1. Déployez le workflow de réunion sous forme d’agent hébergé Foundry en suivant le
2. guide d’hébergement ci-dessus, ou créez un agent à invite géré qui résume la réunion.
   Précisez quelle partie du code s’exécute dans votre application et laquelle s’exécute dans Foundry. Supprimez
3. les agents de test, les conversations stockées et les ressources facturables inutilisées une fois terminé.
   Points clés à retenir
4. Un agent est un modèle auquel s’ajoutent un état et des outils, limités par les autorisations de votre application.
   Commencez par un agent Agent Framework et Entra ID ; n’introduisez des workflows qu’en cas de besoin.
   Foundry Models fournit les déploiements ; Foundry Agent Service ajoute des fonctionnalités d’agents gérés.

**Enregistrez l’état de manière réfléchie, observez les appels d’outils et évaluez la qualité comme la sécurité.:** Pour les nouveaux agents Foundry, privilégiez les API Conversations et
Responses actuelles.
Poursuivre l’apprentissage
AI Agents for Beginners

## Documentation Microsoft Agent Framework

- Documentation Foundry Agent Service
- Documentation Microsoft Foundry Models
- Les approbations avec intervention humaine
- Les autorisations des outils
- L’injection d’invite/Évaluation

## Travail à réaliser

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Documentation Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Documentation Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Documentation Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->