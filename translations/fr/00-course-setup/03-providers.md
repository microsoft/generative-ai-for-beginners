# Choisir et configurer un fournisseur de LLM 🔑

Les exercices **peuvent** également être configurés pour fonctionner avec un ou plusieurs déploiements de grands modèles de langage (LLM) via un fournisseur de services pris en charge, comme OpenAI, Azure ou Hugging Face. Ceux-ci fournissent un _point de terminaison hébergé_ (API) auquel nous pouvons accéder par programmation avec les identifiants appropriés (clé API ou jeton). Dans ce cours, nous abordons les fournisseurs suivants :

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) avec différents modèles, dont la gamme GPT principale.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) pour les modèles OpenAI, avec une priorité accordée aux besoins des entreprises
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pour les modèles d’OpenAI, Meta, Mistral, Cohere, Microsoft et d’autres, avec l’authentification Microsoft Entra ID ou par clé API de ressource, selon les capacités du point de terminaison
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) pour les modèles open source et les serveurs d’inférence
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ou [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) pour l’inférence sur l’appareil après le téléchargement initial, avec des vérifications distinctes de la prise en charge par le/moteur d’exécution du modèle

**Vous devrez utiliser vos propres comptes pour ces exercices**. Les exercices sont facultatifs : vous pouvez choisir de configurer un, plusieurs ou aucun de ces fournisseurs, selon vos intérêts. Voici quelques conseils pour vous inscrire :

| Inscription | Coût | Clé API | Terrain de jeu | Commentaires |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Tarifs](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Basé sur des projets](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Sans code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Plusieurs modèles disponibles |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Tarifs](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Démarrage rapide avec le SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Démarrage rapide avec Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Accès à demander à l’avance](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Tarifs](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Configuration du projet](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Terrain de jeu Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Abonnement Azure requis ; vérifiez les frais liés aux modèles/les frais des outils, l’admissibilité aux essais et les quotas |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Tarifs](https://huggingface.co/pricing) | [Jetons d’accès](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat propose un choix limité de modèles](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | S’exécute sur votre appareil ; matériel et/espace de stockage requis | Non requis | [CLI locale](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Version préliminaire ; inférence hors ligne après téléchargement, sans équivalence avec l’API cloud |
| | | | | |

Suivez les instructions ci-dessous pour _configurer_ ce dépôt afin de l’utiliser avec différents fournisseurs. Les exercices qui nécessitent un fournisseur particulier portent l’une des étiquettes suivantes dans leur nom de fichier :

- `aoai` - requires Azure OpenAI endpoint, key
- `oai` - requires OpenAI endpoint, key
- `hf` - requires Hugging Face token
- `githubmodels` préfixe de nom de fichier hérité ; ces exemples utilisent Microsoft Foundry Models. La plupart nécessitent une clé ; le script de recette Python autonome Lesson 06 prend également en charge Entra ID.

Vous pouvez configurer un seul fournisseur, aucun ou tous. Les exercices associés renverront simplement une erreur si les identifiants sont manquants.

## Examen du cycle de vie des modèles

Avant le déploiement, vérifiez que le modèle choisi restera disponible pendant la période dont vous avez besoin. **La dépréciation** peut empêcher de nouveaux apprenants de déployer un modèle, même si les déploiements existants continuent de fonctionner ; la **mise hors service** met fin à l’inférence. Cet examen a été effectué le **11 décembre 2026** pour une période d’apprentissage se terminant le **11 juin 2027**.

Les choix ci-dessous s’appuient sur les informations actuellement publiées et ne garantissent pas que les fournisseurs ne feront aucune nouvelle annonce. Azure et OpenAI direct suivent des calendriers différents. Vérifiez la **version**, du service d’hébergement, la région et le type de déploiement (la manière dont Azure fournit votre modèle et vous le facture), plutôt que de vous fier uniquement au nom du modèle.

| Exemple de parcours | Choix ou limitation existante | Résultat de l’examen |
| --- | --- | --- |
| Azure/texte Foundry, Responses API | `gpt-6-luna`, version `2026-09-22` | **La période de cycle de vie prévue par la politique normale est prise en charge ; les vérifications de texte en direct, de portée limitée, ont réussi.** Son lancement GA vérifié le **22 septembre 2026** et la politique de douze mois d’Azure donnent une **date limite de dépréciation dérivée de la politique, fixée au 22 septembre 2027**. Par ailleurs, la mise hors service prévue est le **11 mars 2028**, Cette date est confirmée par le calendrier et l’API Models. Les deux dates sont postérieures à la date limite de l’examen ; les dates du cycle de vie ne valident pas l’ensemble d’un laboratoire. Voir ci-dessous la portée des tests de vérification rapide. |
| Exercices sur la température, leçons 04/06 | `gpt-6-luna` via Chat Completions | Définissez `reasoning_effort="none"` et utilisez `max_completion_tokens`. Les commandes d’échantillonnage font toujours partie de l’exercice ; il ne s’agit pas d’une règle générale pour tous les modèles de raisonnement. |
| Texte OpenAI direct, Responses API | `gpt-6-luna` | Actif, sans arrêt annoncé dans le calendrier vérifié ; cela seul **ne garantit pas six mois sans dépréciation**. OpenAI direct `gpt-5-mini` est mis hors service le **11 décembre 2026**, contrairement au calendrier d’Azure. |
| Modèles d’embeddings Azure, y compris la leçon 20 | `text-embedding-3-small`, version `1` | Actuellement en disponibilité générale ; mise hors service prévue le **9 février 2028** cette date couvre la période d’inférence pour les abonnements qui déploient le modèle tant qu’ils y sont admissibles. **La disponibilité pour les nouveaux abonnements pendant toute la période d’apprentissage n’est pas vérifiée.** Une date de mise hors service repoussée ne prolonge pas l’accès des nouveaux clients. Utilisez un seul déploiement et des dimensions correspondantes pour les documents et les requêtes ; reconstruisez chaque vecteur stocké et chaque index lorsque vous changez de modèle. |
| Génération d’images, leçon 09 | Python/TypeScript : `gpt-image-2.5-flare` via l’API Images v1 | **Bloqué pendant la fenêtre stricte du cycle de vie ; migration hors ligne uniquement.** Le calendrier d’Azure indique la version `2026-09-09` et son retrait **9 septembre 2027**, tandis que la référence de l’API indique l’instantané `2026-09-08`; ces éléments ne sont pas interchangeables. Aucune entrée Flare n’a été trouvée dans le catalogue régional de la ressource vérifiée. OpenAI Direct indique l’instantané `gpt-image-2.5-flare-2026-09-08` sans annoncer d’arrêt, mais les modèles d’image bénéficient d’un préavis de retrait minimum de seulement trois mois. La voie du SDK .NET n’est pas encore validée. |
| Entraînement SFT, leçon 18 | Exercice `gpt-4.1-mini` existant | **Bloqué.** La mise au point supervisée en libre-service d’OpenAI Direct prend fin le **15 décembre 2026**. Azure indique que le retrait de l’entraînement n’aura pas lieu avant le **14 avril 2027** (clients existants) et que le retrait des déploiements affinés aura lieu le **14 octobre 2027**; il s’agit de garanties différentes. Un modèle réservé à l’inférence ne remplace pas un modèle SFT. |
| Génération Mistral, leçon 20 | Exercices existants sur Mistral Small/Large | **Bloqué.** `mistral-small-2503` est obsolète et sera retiré le **15 février 2027**. `Mistral-Large-3` est en préversion, sans date de retrait publiée. Le remplacement Small suggéré utilise le calcul managé et n’est pas un remplacement direct vérifié. |
| Inférence hébergée Meta, leçon 21 | Offres existantes Llama 3.3/4 | **Bloqué.** Ces offres hébergées seront retirées le **3 février 2027**. Remplacer Meta par un autre éditeur modifierait l’objectif de la leçon. |
| Autres exemples de catalogues hébergés | Famille Phi-4 ; embeddings Cohere v3 | **Pas des alternatives pour cette période.** Les offres Phi-4 hébergées seront retirées le **17 janvier 2027**; Les offres d’embeddings Cohere v3 seront retirées le **15 février 2027**. Ces dates ne s’appliquent pas aux poids téléchargés localement. |
| Modèles téléchargés/tokenizers, leçon 19 et parties locales de la leçon 20/21 | Fichiers de poids et de tokenizer locaux | Le retrait d’une offre hébergée ne **retire pas** ces téléchargements. Vérifiez séparément la licence, le matériel et l’environnement d’exécution local ; la disponibilité continue des téléchargements n’est pas certifiée ici. |
| Diagnostic de Foundry Local, leçon 19 | CLI `0.14.0`, mis en cache `Phi-4-mini-instruct-generic-cpu:5` | Les requêtes textuelles du CLI et du SDK OpenAI ont renvoyé des réponses non vides. **L’approbation du support pendant six mois reste bloquée:** le CLI/L’API REST est en préversion et sa documentation autorise des changements incompatibles sans préavis. Cela prouve le fonctionnement actuel du parcours texte, pas un engagement sur le cycle de vie ni la validation de l’ensemble de la leçon. |

À titre de comparaison, Azure `gpt-5-mini` version `2025-08-07` est actuellement en disponibilité générale avec un
retrait de l’inférence prévu le **13 juillet 2027**. Cette date est postérieure à la date limite,
mais ne permet pas d’établir quand commence la dépréciation pour les nouveaux clients. OpenAI Direct
a annoncé la dépréciation de `gpt-5-mini` / `gpt-5-mini-2025-08-07` le **11 juin 2026**
et indique un arrêt le **11 décembre 2026**. Aucun des deux calendriers ne peut remplacer
l’autre. Les modèles généralistes actifs d’OpenAI bénéficient d’un préavis de retrait minimum de six mois, sous réserve d’exceptions liées au respect des règles de
sécurité ; il ne s’agit pas d’une garantie qu’aucune dépréciation ne sera annoncée./de conformité ; il ne s’agit pas d’une garantie
qu’aucune dépréciation ne sera annoncée.

La vérification initiale en lecture seule n’a trouvé aucun déploiement de modèle. Après approbation distincte,
**7 requêtes textuelles et 4 requêtes d’embeddings ont réussi** lors de vérifications en direct limitées, à l’aide de déploiements temporaires
Azure `gpt-6-luna` et `text-embedding-3-small` . Une **vérification rapide** est un
test réduit et limité dans le temps de certains comportements, et non une exécution complète de la leçon. Les deux
déploiements temporaires ont été supprimés après les tests.

Ces vérifications ont mis à l’épreuve la recette sans clé de la leçon 06, certains assistants de la leçon 04
et la comparaison d’embeddings de la leçon 08, ainsi que de petits tests de l’API de/fonction d’appel de chat.
Elles ne **valident pas** tous les parcours d’un exemple, les notebooks complets, les exemples TypeScript
ni l’ensemble du cours. Les vérifications des assistants de notebooks utilisaient un client d’ID Microsoft Entra
fourni par le programme d’exécution des tests, et non leurs cellules de configuration fondées sur une clé. Les configurations fondées sur une clé
restent incompatibles avec les ressources où les clés d’API sont désactivées, à moins d’être adaptées séparément.
Lorsque vous partagez les résultats, gardez confidentiels les détails réels du compte, de la ressource et du point de terminaison
.

Utilisez conjointement le [calendrier de retrait de Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [la politique du cycle de vie](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), ainsi que les [dépréciations d’OpenAI Direct](https://developers.openai.com/api/docs/deprecations) . La politique standard d’Azure commence la dépréciation au bout de 12 mois et le retrait au bout de 18 mois, avec des exceptions propres aux éditeurs. Ne calculez pas une date exacte de dépréciation à partir d’une chaîne de version de modèle et ne supposez pas qu’une date de retrait prolongée prolonge l’accès des nouveaux clients.

Pour Azure Luna, l’ [annonce officielle du lancement en disponibilité générale](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) établit le **22 septembre 2026** indépendamment de la chaîne de version. L’ajout des douze mois prévus par la politique donne le **22 septembre 2027**. Il s’agit d’une limite déduite de la politique, et non d’une date de dépréciation propre au modèle publiée séparément. Conservez séparément la date de retrait prévue du **11 mars 2028** au lieu de la recalculer. Les engagements prévus par la politique normale constituent des éléments suffisants pour planifier cet examen ; ils ne suppriment ni les limites de capacité régionales ni les retraits exceptionnels motivés par la sécurité.

Azure définit un client existant au niveau de l’ **abonnement et de la version exacte du modèle** : cet abonnement doit avoir déployé cette version auparavant. Un nouvel abonnement au sein du même locataire n’hérite pas de l’accès. Cela concerne les embeddings : déployer la version actuellement admissible permet de continuer à l’utiliser jusqu’à son retrait prévu, mais ne permet pas de déterminer quand un futur nouvel abonnement d’apprenant pourra la déployer pour la première fois.

• **Vérifiez votre déploiement**: Inspectez `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` et le SKU de chacun dans l’ `deprecationDate` API des modèles [. Les](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)mappage de l’API de la politique complète du cycle de vie [définit explicitement](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) comme étant en disponibilité générale, `GenerallyAvailable` comme étant obsolète mais toujours disponible pour les clients existants, et `Deprecating` comme étant retiré. Lisez conjointement le statut et les dates : `Deprecated` correspond à la limite de retrait de l’inférence, et non au début de la dépréciation pour les nouveaux clients. Comparez avec le calendrier actuel et distinguez les dates publiées, les limites déduites de la politique et les dates non résolues. `deprecation.inference` Vérifiez la requête
• **Confirmez que**: Responses prend en charge [les paramètres de raisonnement et d’échantillonnage](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [, ainsi que les](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)instructions de migration de GPT-6 [. Nos exemples courts, limités en jetons, désactivent le raisonnement afin que le petit budget puisse produire du texte visible. Ne remplacez pas](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)par `max_tokens` . `max_output_tokens`.
• **Testez un petit exemple**: Vérifiez des prompts représentatifs, des appels de fonctions, des intégrations et des sorties d’image sur votre propre déploiement avant de lancer un cours complet. Les tests de syntaxe locale ou de requêtes simulées ne peuvent pas prouver la disponibilité du service, la qualité des réponses ni le coût. La [fiche du modèle GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) le décrit comme une option économique ; vérifiez les prix et les quotas réels de votre fournisseur.
• **Gardez la configuration confidentielle**: Placez les clés et les points de terminaison réels uniquement dans votre fichier `.env`. Partagez des valeurs fictives dans le code source, les captures d’écran et les sorties de notebook. Vérifiez à nouveau les dates de fin de prise en charge avant chaque cours et surveillez les avis du fournisseur.

## Créer `.env` fichier

Nous supposons que vous avez déjà lu les instructions ci-dessus, créé un compte auprès du fournisseur concerné et obtenu les identifiants d’authentification requis (API_KEY ou le jeton). Dans le cas d’Azure OpenAI, nous supposons également que vous disposez d’un déploiement valide d’un service Azure OpenAI (point de terminaison) avec au moins un modèle GPT déployé pour la complétion de chat.

L’étape suivante consiste à configurer vos **variables d’environnement locales** comme suit :

1. Recherchez à la racine un `.env.copy` fichier dont le contenu devrait ressembler à ceci :

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Copiez ce fichier vers `.env` à l’aide de la commande ci-dessous. Ce fichier est _ignoré par Git_, afin de protéger les secrets.

   ```bash
   cp .env.copy .env
   ```

3. Renseignez les valeurs en (remplaçant les espaces réservés à droite de `=`) comme indiqué dans la section suivante.

4. (Option) Si vous utilisez GitHub Codespaces, vous pouvez enregistrer les variables d’environnement en tant que _secrets Codespaces_ associés à ce dépôt. Dans ce cas, vous n’aurez pas besoin de configurer un fichier .env local. **Cependant, notez que cette option ne fonctionne que si vous utilisez GitHub Codespaces.** Vous devrez tout de même configurer le fichier .env si vous utilisez Docker Desktop.

## Renseigner le `.env` fichier

Examinons rapidement les noms des variables pour comprendre ce qu’ils représentent :

| Variable  | Description  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Il s’agit du jeton d’accès utilisateur que vous avez configuré dans votre profil |
| OPENAI_API_KEY | Il s’agit de la clé d’autorisation permettant d’utiliser le service pour les points de terminaison autres qu’Azure OpenAI |
| OPENAI_IMAGE_MODEL | Remplacement facultatif de l’image instantanée pour le script OpenAI direct ; vérifiez son cycle de vie indépendamment de celui d’Azure |
| AZURE_OPENAI_API_KEY | Il s’agit de la clé d’autorisation permettant d’utiliser ce service |
| AZURE_OPENAI_ENDPOINT | Il s’agit du point de terminaison déployé d’une ressource Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Il s’agit du déploiement du modèle de _génération de texte_ point de terminaison |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Il s’agit du déploiement du modèle d’ _incorporations de texte_ point de terminaison |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Il s’agit du nom distinct du déploiement de _génération d’images_ utilisé par la leçon 09 |
| AZURE_INFERENCE_ENDPOINT | Il s’agit du point de terminaison de base de votre ressource Microsoft Foundry (par ex. `https://<resource-name>.services.ai.azure.com`), utilisé pour Microsoft Foundry Models. Les exemples y ajoutent `/openai/v1/` à la suite |
| AZURE_INFERENCE_CREDENTIAL | Clé API de ressource pour les exemples Microsoft Foundry utilisant une clé, uniquement lorsque cela est autorisé |
| AZURE_INFERENCE_AUTH | Seul l’exemple Python autonome de la leçon 06 lit ce paramètre facultatif : `key` (par défaut) ou `entra`. Cela ne modifie pas les autres notebooks ni les applications. |
| AZURE_INFERENCE_CHAT_MODEL | Nom du déploiement pour les exercices sur la température et le script de recette autonome de la leçon 06 utilisant `gpt-6-luna` avec le raisonnement désactivé |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nom du déploiement pour les incorporations de la leçon 20 ; utilisez le même modèle pour les documents et les requêtes |
| | |

Remarque : les variables de déploiement Azure OpenAI distinguent les modèles de texte, d’incorporations et d’images. Suivez les consignes relatives au modèle et au cycle de vie de chaque tâche lors de leur configuration ; un déploiement de texte ne peut pas générer d’images.

## Configurer Azure OpenAI : depuis le portail

> **Remarque:** Azure OpenAI Service fait désormais partie de [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Les ressources et les déploiements apparaissent toujours dans le portail Azure, mais la gestion quotidienne des modèles ((déploiements, environnement de test, surveillance)) se fait désormais dans le portail Foundry, et non plus dans l’ancien « Azure OpenAI Studio » autonome.

Vous trouverez les valeurs du point de terminaison et de la clé Azure OpenAI dans le [portail Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) commençons donc par là.

1. Accédez au [portail Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Cliquez sur l’option **Clés et point de terminaison** dans la barre latérale (du menu à gauche).
1. Cliquez sur **Afficher les clés** — vous devriez voir les éléments suivants : KEY 1, KEY 2 et Endpoint.
1. Utilisez la valeur KEY 1 pour AZURE_OPENAI_API_KEY
1. Utilisez la valeur Endpoint pour AZURE_OPENAI_ENDPOINT

Nous devons ensuite récupérer les points de terminaison des modèles spécifiques que nous avons déployés.

1. Cliquez sur l’option **Déploiements de modèles** dans la barre latérale (du menu de gauche) de la ressource Azure OpenAI.
1. Sur la page de destination, cliquez sur **Accéder au portail Microsoft Foundry** (ou **Gérer les déploiements**, selon le type de votre ressource)

Vous accéderez ainsi au portail Microsoft Foundry, où nous trouverons les autres valeurs décrites ci-dessous.

## Configurer Azure OpenAI : depuis le portail Microsoft Foundry

1. Accédez au [portail Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **à partir de votre ressource** comme indiqué ci-dessus.
1. Cliquez sur l’onglet **Déploiements** dans la (barre latérale à gauche) pour afficher les modèles actuellement déployés.
1. Si le modèle souhaité n’est pas déployé, utilisez **Déployer un modèle** pour le déployer depuis le [catalogue de modèles](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Vous aurez besoin d’un modèle de _génération de texte_ — utilisez **gpt-6-luna**, la version **2026-09-22**, après avoir effectué les vérifications du cycle de vie ci-dessus.
1. Vous aurez besoin d’un modèle d’ _incorporations de texte_ — nous recommandons **text-embedding-3-small**

Mettez maintenant à jour les variables d’environnement pour qu’elles indiquent le _nom du déploiement_ utilisé. Il s’agira généralement du nom du modèle, sauf si vous l’avez explicitement modifié. Par exemple, vous pourriez avoir :

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**N’oubliez pas d’enregistrer le fichier .env une fois les modifications terminées**. Vous pouvez maintenant fermer le fichier et revenir aux instructions d’exécution du notebook.

## Configurer OpenAI : depuis le profil

Vous trouverez votre clé API OpenAI dans votre [compte OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Si vous n’en avez pas, vous pouvez créer un compte et générer une clé API. Une fois la clé obtenue, vous pouvez l’utiliser pour renseigner la `OPENAI_API_KEY` variable dans le `.env` fichier.

## Configurer Hugging Face : depuis le profil

Vous trouverez votre jeton Hugging Face dans votre profil, sous [Jetons d’accès](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ne les publiez pas et ne les partagez pas publiquement. Créez plutôt un nouveau jeton pour ce projet et copiez-le dans le `.env` fichier, sous la `HUGGING_FACE_API_KEY` variable. _Remarque:_ Techniquement, il ne s’agit pas d’une clé API, mais ce jeton sert à l’authentification ; nous conservons donc cette convention de nommage par souci de cohérence.

## Configurer Microsoft Foundry Models : depuis le portail

> **Remarque:** Microsoft Foundry Models propose un catalogue de modèles de plusieurs fournisseurs. L’utilisation n’est pas nécessairement gratuite : vérifiez la facturation de l’abonnement, les tarifs des modèles et les quotas. Les exemples de cours existants utilisent le SDK OpenAI standard via le `/openai/v1/` point de terminaison

1. Accédez à [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) et créez (ou ouvrez) un projet Foundry.
1. Parcourez le [catalogue de modèles](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) et déployez `gpt-6-luna` la version `2026-09-22` dans une région et un type de déploiement pris en charge.
1. Copiez l’ **URL de base de la ressource** pour `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, sans `/models` ni `/api/projects/...`.
1. Pour un exemple utilisant une clé, obtenez la clé de la ressource uniquement si votre organisation autorise l’authentification locale par/clé, puis définissez `AZURE_INFERENCE_CREDENTIAL`. Si les clés sont désactivées, utilisez plutôt l’exemple sans clé ci-dessous au lieu de modifier les paramètres de sécurité de la ressource. Les exemples ajoutent `/openai/v1/`; chaque modèle doit toujours faire l’objet de son propre déploiement et d’une vérification de compatibilité.

### Leçon 06 : génération de texte sans clé

L’exemple autonome de [recette](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
prend en charge **Microsoft Entra ID**, qui utilise votre identité connectée au lieu d’une
clé de modèle enregistrée. Ainsi, l’exercice de recette reste utilisable sur une ressource où les clés
sont désactivées. Les autres `githubmodels-*` exemples exigent toujours les clés indiquées dans leur documentation ;
ce paramètre ne les fait pas migrer silencieusement.

Utilisez une identité autorisée à invoquer le modèle, par exemple le rôle **Cognitive Services
OpenAI User** à l’échelle de ressource appropriée, et suivez l’
[exemple de requête sans clé](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Connectez-vous avec `az login` si nécessaire, puis sélectionnez votre abonnement. Un administrateur
doit gérer tout accès manquant ; cet exemple ne crée ni rôles, ni ressources, ni
déploiements.

Dans le fichier ignoré du dépôt `.env`, définissez :

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

La première valeur sélectionne la méthode d’authentification. La deuxième est l’adresse de la ressource, et non
l’adresse du projet. La troisième est le nom d’un déploiement **existant**, qui peut être différent
du nom du modèle dans le catalogue. `AZURE_INFERENCE_CREDENTIAL` est ignoré en mode Entra.

Créez l’environnement Python distinct de la leçon 06 décrit dans le guide de configuration locale
puis exécutez ces commandes depuis la racine du dépôt :

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

L’exemple utilise `AzureCliCredential` et un fournisseur de jetons renouvelables pour l’
`https://cognitiveservices.azure.com/.default` étendue. Il effectue une seule requête
Responses facturable, avec un budget de sortie limité. Conservez la configuration par défaut avec clé si vous utilisez une configuration de clé existante et autorisée. Les choix d’authentification non valides échouent
explicitement au lieu de basculer vers une autre identité.
Les choix d’authentification non valides échouent explicitement au lieu de basculer vers une autre identité.

### Leçon 17 : configuration d’un agent sans clé

[La leçon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) utilise le point de terminaison du **projet
et non l’URL de base de la ressource indiquée ci-dessus. Elle nécessite Python 3.12+**, ou le SDK .NET 8 (SDK
ainsi qu’un déploiement de modèle et une identité Entra dotée du rôle)Foundry User **rôle** auparavant
(Azure AI User **à l’**) échelle appropriée. La création de ressources et de
déploiements/nécessite des autorisations supplémentaires.
Suivez le [guide de démarrage rapide des ressources Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Exécutez `az login`, sélectionnez votre abonnement, puis copiez le
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) de la leçon 17 vers `.env` dans le répertoire de cette leçon :

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Installez les dépendances épinglées de la leçon au lieu d’ajouter Agent Framework à l’environnement commun à tout le cours. Les exemples utilisent
en Python et `AzureCliCredential` en .NET. Pour les applications déployées, configurez explicitement une identité managée. Aucune clé API de modèle ni aucun identifiant GitHub n’est nécessaire.
`DefaultAzureCredential` une identité managée
explicitement. Aucune clé API de modèle ni aucun identifiant GitHub n’est nécessaire.

## Hors ligne / Fournisseurs locaux

L’inférence sur l’appareil signifie que le modèle traite l’invite sur votre ordinateur plutôt que de l’envoyer à une ressource cloud. Cela peut être utile pour explorer de petits
modèles de langage, mais l’installation d’un environnement d’exécution local ne rend pas toutes les tâches du cours compatibles avec celui-ci.
modèles de langage, mais l’installation d’un environnement d’exécution local ne rend pas toutes les tâches du cours compatibles avec celui-ci.
tâches du cours compatibles avec celui-ci.

Commencez par le [diagnostic de texte de la leçon 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
sur votre machine native. Foundry Local nécessite une connexion Internet pour télécharger initialement les modèles et les fournisseurs d’exécution. Son
interface CLI [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
et son [API REST](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sont encore en préversion ; aucune période de prise en charge de six mois n’a été établie.

| Objectif du cours | État de Foundry Local lors de cette vérification |
| --- | --- |
| Génération de texte élémentaire et invite simple | Le diagnostic de texte Phi mis en cache a réussi via l’interface CLI et Chat Completions d’OpenAI ; chemin facultatif en préversion uniquement. |
| Comparaisons de température dans les leçons 04/06 | Une seule réponse locale ne constitue ni un exercice de comparaison ni une validation de la qualité du modèle. Le parcours d’échantillonnage cloud GPT-6 reste distinct. |
| Incorporations et RAG dans les leçons 07/08/15/20 | Non validé localement. Vérifiez un modèle d’incorporation réel et régénérez tous les vecteurs enregistrés ; la prise en charge de la génération de texte ne suffit pas. |
| Génération d’images/et retouche dans la leçon 09 | Aucun laboratoire local équivalent de génération d’images n’a été validé. L’entrée d’images sur un modèle de vision ne signifie pas qu’il peut produire des images. |
| Outils de fonction et agents hébergés dans les leçons 11/17 | Non validé localement. Un indicateur du catalogue `supportsToolCalling` ne prouve pas que les appels d’outils fonctionnent. Lors de cette vérification, `mistral-nemo-12b-instruct-generic-cpu:1` avait cet indicateur, mais Foundry Local a renvoyé une erreur serveur lorsque la requête proposait un outil de fonction. Aucun test local de boucle d’outils, de service hébergé ou de gestion d’état n’a réussi. |
| SFT dans la leçon 18 | Non fourni par le diagnostic de texte local ; ne remplacez pas l’entraînement par l’inférence. |
| Génération Mistral dans la leçon 20 | La variante `mistral-nemo-12b-instruct-generic-cpu:1` téléchargée (d’environ 7 Go) a répondu à une courte invite et à une traduction en espagnol. Sa requête avec outil de fonction a échoué. Ces vérifications ne permettent pas de certifier la comparaison Large/Small ni l’exercice RAG. |
| Outils Meta/et vision dans la leçon 21 | Aucune entrée Meta/Llama n’a été renvoyée par le catalogue local vérifié. Aucun remplacement par Foundry Local n’est revendiqué. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) est un environnement d’exécution local distinct
abordé dans la leçon 19. La prise en charge de ses modèles et leur cycle de vie nécessitent leurs propres
vérifications ; il ne s’agit pas d’une solution de repli automatiquement approuvée pour les laboratoires Foundry bloqués.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->