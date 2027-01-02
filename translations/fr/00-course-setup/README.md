# Premiers pas avec ce cours

Nous sommes ravis que vous commenciez ce cours et de découvrir ce que vous serez inspiré à créer avec l’IA générative!

Pour vous aider à réussir, cette page présente les étapes de configuration, les exigences techniques et les ressources d’aide disponibles au besoin.

## Étapes de configuration

Pour commencer ce cours, vous devez effectuer les étapes suivantes.

Choisissez d’abord où votre **modèle** sera exécuté. Exécuter Python sur votre ordinateur portable ne
signifie pas automatiquement qu’une leçon fonctionne hors ligne : les exemples dans le cloud envoient toujours des requêtes au
fournisseur configuré. Consultez le [guide sur les fournisseurs et le cycle de vie](./03-providers.md?WT.mc_id=academic-105485-koreyst)
avant de choisir un modèle ou de payer pour un déploiement.

| Votre objectif | Point de départ |
| --- | --- |
| Utiliser des modèles cloud Microsoft Foundry | Suivez la [configuration du fournisseur cloud](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Chaque modèle nécessite un déploiement, une méthode d’authentification autorisée et une vérification de son cycle de vie. |
| Utiliser une ressource Foundry avec les clés API désactivées | Utilisez [l’exemple Python sans clé de la leçon 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) ou la configuration propre à la leçon 17. Les autres exemples qui utilisent des clés nécessitent une adaptation ; une simple connexion à l’interface de ligne de commande ne modifie pas leur authentification. |
| Examiner un modèle téléchargé sur votre propre appareil | Suivez le [diagnostic de texte Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Il s’agit d’une vérification préliminaire facultative, et non d’un remplacement approuvé pour six mois des ateliers pratiques dans le cloud. Exécutez-le nativement, en dehors de Codespaces. |

### 1. Créer un fork de ce dépôt

[Créez un fork de l’ensemble de ce dépôt](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) sur votre compte GitHub afin de pouvoir modifier le code et relever les défis. Vous pouvez également [mettre une étoile à (🌟) ce dépôt](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) pour le retrouver plus facilement, ainsi que les dépôts associés.

### 2. Créer un codespace

Pour éviter tout problème de dépendance lors de l’exécution du code, nous recommandons de suivre ce cours dans un [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Dans votre fork : **Code -> Codespaces -> Nouveau sur main**

![Boîte de dialogue présentant les boutons permettant de créer un codespace](../../../translated_images/fr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Ajouter un secret pour les exemples OpenAI

1. ⚙️ Icône d’engrenage -> Palette de commandes-> Codespaces : Gérer les secrets utilisateur -> Ajouter un nouveau secret.
2. Nom OPENAI_API_KEY, collez votre clé, puis cliquez sur Enregistrer.

Pour la [leçon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ignorez cette étape concernant la clé API. Ses exemples Python et .NET utilisent la connexion Microsoft Entra ID avec un projet Foundry. Suivez la configuration des dépendances et de l’environnement propre à la leçon, notamment Python 3.12+ (3.14.11 recommandé) ou le SDK .NET 8 ou ultérieur.

### 3. Et ensuite ?

| Je veux…          | Aller à…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Commencer la leçon 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Travailler hors ligne        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Configurer un fournisseur LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Rencontrer d’autres apprenants | [Rejoindre notre Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Dépannage


| Symptôme                                   | Solution                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| La création du conteneur est bloquée > 10 min            | **Codespaces ➜ « Reconstruire le conteneur”**                            |
| `python: command not found`               | Le terminal ne s’est pas connecté ; cliquez sur **+** ➜ *bash*                    |
| `401 Unauthorized` de OpenAI            | Incorrecte / expirée `OPENAI_API_KEY`                                |
| VS Code affiche « Montage du conteneur de développement… »   | Actualisez l’onglet du navigateur : Codespaces perd parfois la connexion   |
| Noyau du notebook manquant                   | Menu Notebook ➜ **Noyau ▸ Sélectionner un noyau ▸ Python 3**           |

   Systèmes Unix :

   ```bash
   touch .env
   ```

   Windows :

   ```cmd
   echo . > .env
   ```

3. **Modifier le `.env` fichier**: Ouvrez le `.env` fichier dans un éditeur de texte (par exemple VS Code, Notepad++ ou tout autre éditeur). Ajoutez les lignes suivantes au fichier en remplaçant les espaces réservés par l’URL de votre point de terminaison Microsoft Foundry Models et votre clé (voir [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) comment les obtenir):

   > **Remarque:** Utilisez [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) pour les modèles hébergés. [La leçon 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) utilise Microsoft Entra ID plutôt que des clés API de modèle ; suivez les instructions de configuration propres à cette leçon.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Enregistrer le fichier**: Enregistrez les modifications et fermez l’éditeur de texte.

5. **Installer `python-dotenv`**: Si ce n’est pas déjà fait, vous devez installer le `python-dotenv` package pour charger les variables d’environnement du `.env` fichier dans votre application Python. Vous pouvez l’installer à l’aide de `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Charger les variables d’environnement dans votre script Python**: Dans votre script Python, utilisez le `python-dotenv` package pour charger les variables d’environnement du `.env` fichier :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Et voilà! Vous avez créé avec succès un `.env` fichier, ajouté vos identifiants Microsoft Foundry Models et les avez chargés dans votre application Python.

## Exécution locale sur votre ordinateur

Pour exécuter les exemples Python localement, [installez Python 3.14.11](https://www.python.org/downloads/release/python-31411/) et suivez le [guide de configuration locale](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 est la version minimale requise pour le cours. La leçon 17 a ses propres dépendances ; son alternative .NET nécessite le SDK .NET 8 ou ultérieur.

Pour utiliser ensuite le dépôt, vous devez le cloner :

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Une fois que vous avez tout récupéré, vous pouvez commencer!

## Étapes facultatives

### Installation de Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) est un programme d’installation léger permettant d’installer [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ainsi que quelques packages.
Conda est lui-même un gestionnaire de packages qui facilite la configuration et le passage d’un environnement Python à un autre [**environnements virtuels**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) et d’un package à l’autre. Il est également pratique pour installer des packages qui ne sont pas disponibles via `pip`.

Vous pouvez suivre le [guide d’installation de MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) pour le configurer.

Une fois Miniconda installé, vous devez cloner le [dépôt](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (si ce n’est pas déjà fait)

Utilisez le fichier `.devcontainer/environment.yml` fourni. Il sélectionne la dernière version de Python
3.14 disponible dans le canal `defaults` de Conda :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Les versions de Conda peuvent être publiées après celles de Python.org. Pour utiliser exactement Python 3.14.11,
suivez l’option d’installation native de Python dans le [guide de configuration locale](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Pour une leçon ayant son propre fichier d’exigences, créez un environnement distinct et
installez-y ces exigences plutôt que de mélanger les piles de SDK.

Une fois cette étape terminée, vous pouvez créer votre environnement Conda en exécutant les commandes ci-dessous dans votre/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Consultez le [guide des environnements Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) si vous rencontrez des problèmes.

### Utiliser Visual Studio Code avec l’extension de prise en charge de Python

Nous recommandons d’utiliser l’éditeur [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) avec l’extension de prise en charge de Python [installée pour ce cours. Il s’agit toutefois d’une recommandation, et non d’une exigence absolue](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installée pour ce cours. Il s’agit toutefois d’une recommandation, et non d’une exigence absolue

> **Remarque**: En ouvrant le dépôt du cours dans VS Code, vous pouvez configurer le projet dans un conteneur. Cela est possible grâce au [répertoire spécial `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) présent dans le dépôt du cours. Nous y reviendrons plus tard.

> **Remarque**: Lorsque vous clonez et ouvrez le répertoire dans VS Code, une suggestion d’installation d’une extension de prise en charge de Python s’affiche automatiquement.

> **Remarque**: Si VS Code vous suggère de rouvrir le dépôt dans un conteneur, refusez afin d’utiliser la version de Python installée localement.

### Utiliser Jupyter dans le navigateur

Vous pouvez également travailler sur le projet dans l’environnement [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) directement dans votre navigateur. Jupyter classique et [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) offrent tous deux un environnement de développement très agréable, avec des fonctions telles que la saisie semi-automatique, la coloration syntaxique, etc.

Pour démarrer Jupyter localement, ouvrez le terminal/en ligne de commande, accédez au répertoire du cours et exécutez :

```bash
jupyter notebook
```

ou

```bash
jupyterhub
```

Cette commande démarre une instance Jupyter et affiche l’URL permettant d’y accéder dans la fenêtre de ligne de commande.

Une fois l’URL ouverte, vous devriez voir le plan du cours et pouvoir accéder à n’importe quel `*.ipynb` fichier. Par exemple, `08-building-search-applications/python/oai-solution.ipynb`.

### Exécution dans un conteneur

Au lieu de tout configurer sur votre ordinateur ou dans Codespace, vous pouvez également utiliser un [conteneur](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Le dossier spécial `.devcontainer` du dépôt du cours permet à VS Code de configurer le projet dans un conteneur. En dehors de Codespaces, vous devrez installer Docker ; et, pour être franc, cela demande un peu de travail. Nous le recommandons donc uniquement aux personnes ayant de l’expérience avec les conteneurs.

L’un des meilleurs moyens de sécuriser vos clés API lorsque vous utilisez GitHub Codespaces consiste à utiliser les secrets Codespace. Consultez le [guide de gestion des secrets Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) pour en savoir plus.


## Leçons et exigences techniques

Le cours comprend des leçons « Apprendre » qui expliquent les concepts de l’IA générative et des leçons « Créer » proposant des exemples pratiques de code en **Python** et en **TypeScript** lorsque cela est possible.

De nombreuses leçons de programmation utilisent Azure OpenAI dans Microsoft Foundry. Vous avez besoin d’un
abonnement Azure, d’un déploiement de modèle admissible et de la méthode d’authentification prise en charge
par l’exemple. L’accès aux modèles, la région, le quota et le cycle de vie varient. Suivez la
[configuration du fournisseur](./03-providers.md?WT.mc_id=academic-105485-koreyst) au lieu de
supposer que chaque ressource autorise les clés API ou que chaque modèle du catalogue peut être déployé.

Chaque leçon de programmation comprend également un `README.md` fichier qui vous permet de consulter le code et les résultats sans rien exécuter.

## Utiliser Azure OpenAI Service pour la première fois

Si vous utilisez Azure OpenAI Service pour la première fois, veuillez suivre ce guide pour [créer et déployer une ressource Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Utiliser l’API OpenAI pour la première fois

Si vous utilisez l’API OpenAI pour la première fois, veuillez suivre le guide expliquant comment [créer et utiliser l’interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Rencontrer d’autres apprenants

Nous avons créé des canaux sur notre serveur officiel [Discord de la communauté IA](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) pour permettre aux apprenants de se rencontrer. C’est un excellent moyen d’échanger avec d’autres entrepreneurs, créateurs, étudiants et toute personne souhaitant progresser en IA générative.

[![Rejoindre le canal Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

L’équipe du projet sera également présente sur ce serveur Discord pour aider les apprenants.

## Contribuer

Ce cours est un projet open source. Si vous constatez des possibilités d’amélioration ou des problèmes, veuillez créer une [demande de tirage](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ou signaler un [problème GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

L’équipe du projet suivra toutes les contributions. Contribuer à un projet open source est un excellent moyen de faire évoluer votre carrière dans le domaine de l’IA générative.

La plupart des contributions nécessitent que vous acceptiez un contrat de licence de contributeur (CLA) déclarant que vous avez le droit d’accorder, et que vous accordez effectivement, les droits d’utilisation de votre contribution. Pour en savoir plus, consultez le [site Web du CLA (Contributor License Agreement)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Important : lorsque vous traduisez du texte dans ce dépôt, veillez à ne pas utiliser la traduction automatique. Nous vérifierons les traductions avec la communauté ; ne proposez donc des traductions que dans les langues que vous maîtrisez.

Lorsque vous soumettez une demande de tirage, un bot CLA déterminera automatiquement si vous devez fournir un CLA et annotera la demande en conséquence (par exemple, avec une étiquette ou un commentaire). Suivez simplement les instructions fournies par le bot. Vous n’aurez besoin de le faire qu’une seule fois pour l’ensemble des dépôts utilisant notre CLA.

Ce projet a adopté le [Code de conduite Open Source de Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Pour en savoir plus, consultez la FAQ sur le Code de conduite ou contactez [l’équipe opencode par e-mail](mailto:opencode@microsoft.com) si vous avez d’autres questions ou commentaires.

## Commençons

Maintenant que vous avez effectué les étapes nécessaires pour terminer ce cours, commençons par une [introduction à l’IA générative et aux LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->