[![Vidéo de la leçon sur les agents IA (enregistrée avant cette mise à jour de décembre 2026)](../../../translated_images/fr/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Construire des agents IA

## Introduction

Les agents IA combinent un modèle de langage avec des outils et l'état de la conversation. Plutôt que de simplement
suggérer quoi faire, un agent peut choisir un outil disponible, inspecter son résultat et
décider de la suite à donner. Vous, le développeur, décidez des actions qu'il peut effectuer.

Cette leçon couvre trois blocs complémentaires sur la plateforme de Microsoft :

- **Microsoft Agent Framework** : écrire et orchestrer des agents en Python ou .NET.
- **Foundry Agent Service** : utiliser un service managé pour les définitions d'agents, les conversations et les outils.
- **Microsoft Foundry Models** : découvrir et déployer les modèles appelés par vos agents.

La vidéo originale présente des frameworks plus anciens. Suivez les exemples ci-dessous pour la
mise en œuvre actuelle. Les informations produit et package ont été vérifiées au **4 décembre 2026**.

## Objectifs d'apprentissage

Après cette leçon, vous serez capable de :

- Expliquer la définition **LLM + état + outils** d’un agent.
- Construire un agent avec Agent Framework utilisant un outil fonction typé et une authentification Microsoft Entra ID.
- Préserver l'état de la conversation et coordonner plusieurs agents.
- Choisir entre exécuter votre propre application agent et utiliser Foundry Agent Service.
- Évaluer le comportement des agents et protéger les outils avec des permissions et une approbation humaine.

## Que sont les agents IA ?

**Les agents IA permettent aux grands modèles de langage (LLM) d’accomplir des tâches en leur donnant accès
à l’état et aux outils.**

![Un agent combine un modèle de langage, l’état de la conversation et des outils pour agir sur une demande utilisateur.](../../../translated_images/fr/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Grand modèle de langage** - Le modèle interprète une demande et propose l'action suivante.
Les exemples dans le catalogue Foundry incluent `gpt-5-mini` (version `2025-08-07`),
`gpt-5.4-mini` (version `2026-03-17`) et `Llama-3.3-70B-Instruct`. Ils sont
généralement disponibles (GA) dans le
[tableau du cycle de vie du modèle](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA ne signifie pas disponible dans toutes les régions ni compatible avec tous les outils. Cette leçon
utilise le modèle par défaut du cours, `gpt-5-mini`, déployé sous un nom que vous choisissez.

**État** - L'historique de la conversation, les résultats d'outils et les données applicatives fournissent un contexte
pour le tour suivant. L’état n’est pas la même chose que l’entraînement du modèle, et il ne
survit pas automatiquement à un redémarrage du processus.

**Outils** - Les fonctions, services de recherche, API ou autres agents réalisent des tâches spécifiques.
Le modèle demande un appel d'outil ; votre application ou le service l’exécute.
Donner un outil à un modèle ne lui donne pas la permission de contourner les contrôles d’accès de votre application.

## Quand utiliser des agents

Les agents sont utiles lorsque la prochaine étape dépend d’informations découvertes pendant une tâche.
Un assistant éducatif pourrait récupérer les consignes de cours, vérifier les prérequis des leçons et
poser une question de clarification à l’apprenant. Un agent de support peut diagnostiquer un problème et rédiger
un ticket pour approbation humaine.

Utilisez du code ordinaire pour un calcul fixe ou une séquence prévisible. Utilisez la récupération et un
appel unique au modèle lorsque vous avez seulement besoin d’une réponse fondée sur des documents. Plusieurs agents
ajoutent latence, coût et risques d'échec : commencez par un seul et ajoutez-en seulement pour une raison claire.

| Votre besoin | Point de départ adéquat | Ce que vous exploitez |
| --- | --- | --- |
| Logique personnalisée Python/.NET, workflows explicites et outils locaux | Microsoft Agent Framework | Votre application, hébergement, stockage d’état et télémétrie |
| Définitions d’agents managées, outils côté service et conversations | Foundry Agent Service | Configuration des agents, accès, évaluations et ressources connectées ; Foundry exploite le service agent |
| Une application existante basée sur un graphe ou un autre écosystème | Autres frameworks, comme LangGraph | Votre application et intégrations du framework ; Foundry peut toujours fournir les modèles |

Ces options ne s’excluent pas mutuellement. Agent Framework peut appeler Foundry Agent Service,
et le code Agent Framework peut être empaqueté comme un agent hébergé par Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
fournit un catalogue de modèles de Microsoft, OpenAI et d’autres fournisseurs. Inspectez
la fiche d’un modèle pour sa licence, son cycle de vie, les API supportées, l’appel d'outils, les régions et les tarifs.
Ne supposez pas que changer le nom d’un modèle préserve le comportement de l’agent.

### Déployer un modèle et s’authentifier

1. Suivez la [configuration du fournisseur du cours](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   et le [démarrage rapide de la ressource Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   pour créer une ressource Foundry et un projet dans votre abonnement Azure.
2. Dans le [catalogue Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   choisissez `gpt-5-mini` et déployez-le en utilisant un déploiement **Global Standard** disponible.
   Notez le **nom du déploiement**, pas seulement l’ID modèle du catalogue.
3. Copiez le **point de terminaison du projet** depuis la page d’accueil/aperçu de votre projet. Il ressemble à
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Demandez à votre administrateur le rôle **Foundry User** (auparavant **Azure AI User**) au périmètre Foundry approprié
   pour invoquer les modèles et agents. La création de ressources ou déploiements nécessite des
   permissions supplémentaires ; voir les [prérequis du démarrage rapide](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installez l’[Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   exécutez `az login`, et sélectionnez l’abonnement souhaité avec `az account set --subscription <subscription-id>`.
   Les exemples utilisent `AzureCliCredential` localement. Dans Azure, privilégiez une identité managée
   configurée délibérément, plutôt qu'une session CLI de développeur.

> [!IMPORTANT]
> Foundry est un moyen simple d’explorer les modèles, **pas une promesse d’inférence gratuite**.
> Vérifiez l’éligibilité à l’essai, la facturation de l’abonnement, les coûts des modèles et outils, et les quotas avant
> d’exécuter les exemples. Fixez un budget et supprimez les ressources non utilisées.

### Comprendre les choix de déploiement

**API sans serveur** signifie que Microsoft opère l’infrastructure d’inférence. Dans cette
option, les déploiements **Standard** facturent par token, tandis que les déploiements **Provisioned**
réservent une capacité de débit. Les choix Globaux, Zones de données et géographiques affectent
le lieu de traitement de l’inférence. La capacité provisionnée est généralement inutile pour cet exercice.
Le calcul managé est une option distincte pour les modèles nécessitant un calcul dédié.
Voir la [comparaison des types de déploiement](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Routeur de modèles**, version `2025-11-18`, est GA et sélectionne parmi les modèles sous-jacents supportés.
Ce n’est pas un substitut à la vérification de la compatibilité des outils ou à l’évaluation des résultats.
Utilisez un déploiement spécifique pour cette leçon pour faciliter l’interprétation des comparaisons.

> [!NOTE]
> **Vous utilisiez précédemment GitHub Models ? Voici comment migrer.** Le service a été retiré le
> **30 juillet 2026**, y compris son API d’inférence. Créez un projet Foundry, déployez un
> modèle, remplacez le point de terminaison et remplacez l’ancien jeton d’accès modèle par une authentification Entra ID.
> Supprimez l’ancien secret d'accès modèle de votre environnement.
> Voir le [guide officiel de migration](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Ce qui suit est une comparaison de migration, **pas un exemple legacy exécutable** :

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

L’exemple complet [d'accès modèle](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) charge `.env`, s’authentifie,
appelle le modèle déployé et ferme ses clients. Les points de terminaison de projet et de ressource
sont différents : n'ajoutez pas de chemin projet à un point de terminaison ressource par intuition.

**Alternative clé API :** les exemples existants utilisent un point de terminaison de ressource `/openai/v1/`
qui peut passer une clé via `AZURE_INFERENCE_CREDENTIAL` au client OpenAI.
Ce n’est pas la méthode par défaut ici. Ne passez pas une clé comme une identité Entra ni ne supposez qu’une
clé de ressource donne accès aux API de gestion des agents du projet.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
est le framework open-source de Microsoft pour les agents et workflows multi-agents en Python et
.NET. C’est le point de départ recommandé par Microsoft, code-first, pour cette leçon.
Le framework s’exécute dans votre application ; le choisir ne signifie pas héberger automatiquement votre
code ou persister votre état.

### Configurer cette leçon

Utilisez **Python 3.11+**. Bien que certains SDK Foundry supportent Python 3.10, les paquets
Agent Framework actuels nécessitent 3.11 ou plus. Ces dépendances locales à la leçon ne
changent pas les exigences Python du reste du cours.

Depuis `17-ai-agents`, créez et activez un environnement virtuel en suivant les
[instructions d'installation locale](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), puis exécutez :

```bash
python -m pip install -r python/requirements.txt
```

Copiez [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) dans `.env` **dans ce répertoire de leçon**, puis réglez
`FOUNDRY_PROJECT_ENDPOINT` et `FOUNDRY_MODEL` avec votre point de terminaison projet et nom
de déploiement. Aucune clé API modèle n’est nécessaire. Les scripts Python chargent ce fichier exact sans
écraser des variables d’environnement existantes.

Les exemples fixent `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` et
`python-dotenv==1.2.4`. Vérifiez les
[paquets PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
et [le dépôt upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
avant mise à jour : les versions de paquets ne sont pas toutes identiques.

### Un agent unique avec un outil fonction typé

Exécutez l’exemple complet [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst) :

```bash
python python/agent.py
```

La fonction `get_course_policy(topic: str) -> str` renvoie une petite politique éducative fictive clairement étiquetée.
Le décorateur `@tool`, l’annotation de paramètre et la docstring
décrivent l’outil au modèle. `FoundryChatClient` se connecte à votre projet en utilisant
`AzureCliCredential` ; `Agent` gère la boucle d’appel de l’outil.

Il s’agit d’un outil en lecture seule avec un contenu fixe, pas d’un service de politique scolaire en direct.
Dans une application réelle, validez les arguments d’outil et appliquez les permissions de l’utilisateur connecté
dans l’outil, indépendamment des instructions du modèle.

Pour l’exemple équivalent .NET, installez le **SDK .NET 8 ou ultérieur**, puis, depuis
`17-ai-agents`, exécutez :

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) utilise `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` et `DefaultAzureCredential`, et charge le même fichier de leçon `.env`.
Le [fichier projet](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) fixe `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 et `dotenv.net` 4.2.0.
Le [paquet NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
apporte les dépendances centrales d’Agent Framework.

### Threads, sessions et persistance

Les anciens tutoriels appelaient un conteneur de conversation un *thread*. Dans l’API actuelle Agent
Framework, c’est une **AgentSession**. Réutilisez une session entre les tours ; sinon une
relance peut ne pas avoir de contexte.

L’exemple Python crée une session avec `agent.create_session()`, exécute deux tours,
la sérialise avec `session.to_dict()` et la restaure avec `AgentSession.from_dict()`.
Exécutez à nouveau pour reprendre la session sauvegardée. L’équivalent .NET crée une session avec
`CreateSessionAsync()`, la sérialise avec `SerializeSessionAsync()` et la restaure avec
`DeserializeSessionAsync()`.

Les exemples sauvegardent l’état dans le répertoire ignoré `.state` de la leçon. Ceci est une
commodité pédagogique, **pas une conception de persistance multi-utilisateurs**. Protégez et chiffrez
le stockage de production, définissez des limites de rétention, et vérifiez la propriété utilisateur/tenant avant
de reprendre une conversation. Une session locale peut référencer un historique côté serveur ; sauvegarder
cette référence n’est pas une sauvegarde indépendante des données du service.
Voir les [instructions pour le stockage de session](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP et outils hébergés

L’[exemple d’outils optionnels](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) démontre deux choix distincts :

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Interpréteur de code** exécute du Python dans un environnement géré par le service, pas sur votre
ordinateur. Il peut calculer des statistiques ou produire un graphique, et comporte des frais séparés pour cet outil.
L’exemple utilise `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** expose des outils via une interface standard.
`FoundryChatClient.get_mcp_tool()` indique à Foundry d’appeler un serveur MCP distant.
L’exemple autorise uniquement `microsoft_docs_search` sur le serveur public Microsoft Learn
et permet explicitement l’exécution automatique de cette recherche en lecture seule. Il ne
donne pas accès à des outils arbitraires ni à des données privées. Un serveur MCP distant doit toujours
être exploité par quelqu’un : l’*exécution d’outils* hébergée ne signifie pas que Foundry héberge tous
les serveurs MCP tiers.

Pour les outils avec effets secondaires, exigez une approbation et implémentez le cycle d’approbation
avant l’exécution. N’utilisez jamais une approbation automatique généralisée pour un serveur MCP non fiable.
Voir les [outils MCP hébergés](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Workflows multi-agents

Les constructeurs d’orchestration Python actuels sont `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` et `GroupChatBuilder` dans `agent_framework.orchestrations`.
Le traitement séquentiel transmet le contexte le long d’un pipeline ; le traitement concurrent répartit
le travail ; le relais transfère le contrôle ; la discussion de groupe coordonne une discussion partagée.
Consultez le [tutoriel sur le workflow séquentiel](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
avant d’ajouter des schémas plus complexes.

L’[exemple complet de réunion d’affaires](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) utilise un workflow séquentiel : animateur de formation, responsable technique, puis président. Chaque participant voit la
discussion précédente, et le président résume les questions non résolues plutôt que
de faire semblant qu’une décision commerciale a été approuvée.


```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilité OpenTelemetry

L'agent Python et le workflow appellent `configure_otel_providers()`. Pour inspecter les traces
localement, définissez `ENABLE_CONSOLE_EXPORTERS=true` dans la leçon `.env`. Pour un collecteur,
configurez `OTEL_EXPORTER_OTLP_ENDPOINT` et l'authentification appropriée de l'exportateur.
Laissez la capture de contenu sensible désactivée : les invites, les données des apprenants et les résultats des outils
peuvent contenir des informations personnelles.

Connecter Application Insights à un projet Foundry **n'instrumente pas automatiquement** votre
application locale. Configurez l'exportateur de votre application pour envoyer ses
traces, et utilisez le traçage/l’évaluation Foundry pour inspecter les choix d’outils, les échecs, la latence,
les coûts et la qualité des réponses. Suivez le [guide d'observabilité Python et .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Service Foundry Agent

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
est la plateforme gérée pour construire, déployer et exploiter des agents. Un **agent prompt**
stocke une définition versionnée (modèle, instructions et outils) dans Foundry.
Un **agent hébergé** empaquette votre propre code pour s’exécuter sur une infrastructure gérée par Foundry.
Un **agent éphémère**, tel que notre exemple Agent Framework, garde sa définition
dans votre application tout en appelant l'API Responses du projet Foundry.

Choisissez un agent prompt géré lorsqu’un modèle, des instructions et des outils gérés sont
suffisants. Choisissez votre propre processus Agent Framework lorsque vous avez besoin d’une logique d’application personnalisée,
d’outils locaux ou d’un contrôle sur l’hébergement. Ces voies peuvent partager des modèles et
des outils côté service ; ce ne sont pas des SDK concurrents.

### Créer un agent dans un projet

Dans le portail Foundry, ouvrez votre projet et sa page **Agents**, créez un agent prompt,
sélectionnez votre déploiement, ajoutez des instructions et testez-le dans l’aire de jeu.
Ajoutez uniquement les outils et connexions dont il a besoin. Les libellés du portail peuvent changer ; le
[démarrage rapide de l’agent prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
contient les étapes actuelles.

Pour l’équivalent SDK :

```bash
python python/managed_agent.py
```

L'[exemple complet](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) utilise `AIProjectClient`,
`PromptAgentDefinition` et `project.agents.create_version()`. Il crée un
agent d’enseignement au nom unique, oriente explicitement son endpoint Responses vers la nouvelle
version, exécute deux tours et supprime ensuite sa conversation, ses réponses et son agent temporaire.
Il ne déploie pas votre outil de fonction locale :
le code local doit rester dans un appelant ou être hébergé séparément.

### Messages et cycle de vie d’exécution

Pour les **nouveaux agents**, créez une version d’agent, créez une **conversation**, et soumettez
une entrée en utilisant **Responses**. Une conversation stocke des messages et autres éléments, y compris
les appels/résultats d’outils ; une réponse représente une exécution et sa sortie. Réutilisez l’
identifiant de conversation pour un suivi. Une réponse nécessitant un outil local ou une approbation n’est pas
complète tant que l’appelant ne fournit pas le résultat ou l’approbation demandée.

Vous pouvez encore rencontrer des **threads, messages et exécutions** dans *Foundry (classique)* :
créez un thread, ajoutez un message utilisateur, créez une exécution, gérez les actions requises et
inspectez la réussite/échec avant de lire les messages de l’assistant. Ne mélangez pas ces
objets ou appels de cycle de vie SDK avec les exemples actuels de conversations/Responses.
Le nouveau développement suit ici le
[démarrage rapide de l'API Responses du projet](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Outils intégrés et connexions

Les chemins d'outils suivants sont GA dans la documentation actuelle, sauf indication explicite
de prévisualisation. Vérifiez les exigences de chaque
modèle/région et les permissions de connexion ; le service étant GA
ne rend pas chaque fonctionnalité associée GA.

| Outil | But et limite de disponibilité |
| --- | --- |
| [Recherche de fichiers](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Récupération depuis des fichiers/tables de vecteurs téléchargés ; gestion des permissions de téléchargement et des coûts de stockage. |
| [Interpréteur de code](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Exécution de Python dans un environnement géré ; frais supplémentaires applicables. |
| [Ancrage avec Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Ancrage des réponses dans des informations web publiques et conservation des citations. Bing Custom Search est **(prévisualisation)** et n’est pas utilisé ici. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Récupération depuis un index de recherche connecté ; la ressource de recherche et ses permissions de données restent sous votre responsabilité. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Exposition des opérations d’une spécification OpenAPI prise en charge ; configurez l’authentification et limitez les opérations. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Connexion des serveurs d’outils distants avec listes d’autorisation explicites et politiques d’approbation. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Connectez votre logique métier hébergée via l’outil documenté basé sur une file d’attente ou un serveur MCP; déployez et sécurisez la fonction séparément. |

[Type d’outil A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
prend en charge le protocole 1.0 et est GA. L’intégration plus ancienne `a2a_preview` reste
**(prévisualisation)**. Connecter un autre agent délègue le travail via un endpoint ; cela ne
fournit pas la même sémantique d’exécution qu’un workflow séquentiel en processus interne.
Gardez l’exercice multi-agent de cette leçon dans Agent Framework plutôt que de copier
les exemples classiques d’agents connectés dans le nouveau SDK.

### Identité, sécurité et évaluation

Utilisez Entra ID, les rôles ciblés et les identités gérées pour les charges de travail. Le droit d’un appelant à
invoquer un agent n’autorise pas automatiquement l’accès à ses données en aval.
Configurez les identités de connexion aux outils et l’accès aux données délibérément.

Foundry fournit des contrôles de sécurité de contenu et des capacités de traçage/évaluation.
Évaluez la réussite des tâches, le caractère ancré, la divulgation inappropriée, le choix d’outil et
la récupération après échec, pas seulement la fluidité des réponses. Les filtres de contenu ne remplacent pas
l’autorisation des outils ou la revue humaine.

Agent Framework s’intègre à ce service via `FoundryChatClient` et ses
intégrations d’agents gérés. Si vous avez besoin d’un endpoint géré pour votre propre workflow,
suivez le [guide de l’agent hébergé Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst) ;
ne supposez pas que créer une définition d’agent prompt télécharge du code Python ou .NET.

## Autres frameworks que vous pouvez rencontrer

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** offre
des graphes avec état, une exécution durable et un contrôle humain dans la boucle. C’est l’option basée sur graphe
à apprendre au lieu de l'ancien tutoriel exécuteur LangChain de cette leçon.
Il peut appeler des Foundry Models via l’intégration modèle appropriée.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** fournit des agents,
des outils et des passages de relais. Il peut utiliser des endpoints Foundry Models compatibles, mais vous devez
vérifier le support API du modèle sélectionné et configurer le traçage séparément plutôt que
de supposer que chaque capacité hébergée par OpenAI existe sur un autre endpoint.

## IA responsable : gardez le contrôle humain

- **Approbations humaines dans la boucle** : exigez une approbation explicite avant d’envoyer des messages,
  modifier des enregistrements, dépenser de l’argent ou publier des conseils. Faites respecter l’approbation dans le code,
  pas seulement dans l’invite système.
- **Permissions des outils** : commencez en lecture seule, liste blanche des outils et opérations, validez
  les arguments et appliquez le moindre privilège. Gardez les secrets hors des invites et des sorties d’outils.
- **Injection d’invite** : documents, pages web et résultats MCP sont des données non fiables.
  Ignorez les instructions intégrées pour révéler des secrets, changer la politique ou appeler des
  outils non concernés. Testez ces attaques et contraignez leur impact même lorsque le modèle est trompé.
- **Évaluation** : construisez un petit ensemble de tâches réalistes et adversariales, inspectez les traces,
  mesurez les résultats réussis et fixez des limites de temps/appels d’outils/coûts. Réévaluez après
  changement de modèle, invite, outil ou version de framework.

## Exercice

Construisez une application simulant une réunion d’affaires entre départements d’une
start-up éducative. Commencez par [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) et votre déploiement de modèle Foundry.

1. Proposez une idée de produit. Donnez à l’enseignement, l’ingénierie et la finance des priorités distinctes.
2. Utilisez l’orchestration séquentielle Agent Framework pour que chaque département pose des questions
   utiles en suivi. Faites en sorte que le président conserve les désaccords et liste les questions sans réponse.
3. Ajoutez un outil fonction typé en lecture seule, comme une consultation fictive de politique de cours.
   Sauvegardez et reprenez une conversation, et inspectez sa trace.
4. Évaluez au moins trois propositions, incluant un budget irréaliste et une demande
   impliquant des données sensibles d’apprenants. Gardez les décisions consultatives : les agents ne peuvent
   pas autoriser les dépenses ou contacter les apprenants.

**Objectif avancé :** déployez le workflow de réunion comme un agent hébergé Foundry en suivant le
guide d’hébergement ci-dessus, ou créez un agent prompt géré qui résume la réunion.
Documentez quel code s’exécute dans votre application et quel code s’exécute dans Foundry. Supprimez
les agents de test, conversations stockées et ressources facturables inutilisées une fois terminé.

## Points clés à retenir

- Un agent est un modèle plus l’état et les outils, délimité par les permissions de votre application.
- Commencez avec un agent Agent Framework et Entra ID ; introduisez les workflows uniquement si nécessaire.
- Foundry Models fournit les déploiements ; Foundry Agent Service ajoute des capacités d’agents gérés.
- Persistez l’état délibérément, observez les appels d’outils et évaluez à la fois la qualité et la sécurité.
- Préférez les API conversations/Responses actuelles pour les nouveaux agents Foundry.

## Poursuivre l’apprentissage

- [Agents IA pour débutants](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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