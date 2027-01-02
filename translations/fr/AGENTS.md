# AGENTS.md

## Aperçu du projet

Ce dépôt contient un cursus complet de 21 leçons enseignant les fondamentaux de l'IA générative et le développement d'applications. Le cours est conçu pour les débutants et couvre tout, des concepts de base à la création d'applications prêtes pour la production.

**Technologies clés :**
- Python 3.12+ (Python 3.14.11 recommandé) avec les bibliothèques : `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript avec Node.js et les bibliothèques : `openai` (Azure OpenAI et Microsoft Foundry Models, tous deux via le `/openai/v1/` point de terminaison)
- La version bêta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK a été retiré le 2026-08-26 ; ne l’utilisez pas : utilisez le `openai` SDK avec Foundry `/openai/v1/` point de terminaison à la place
- Azure OpenAI Service, OpenAI API et Microsoft Foundry Models (GitHub Models a été retiré à la fin du mois de juillet 2026)
- Notebooks Jupyter pour l’apprentissage interactif
- Dev Containers pour un environnement de développement cohérent

**Structure du dépôt :**
- 21 répertoires de leçons numérotés (00-21) contenant des README, des exemples de code et des devoirs
- Multiples implémentations : exemples en Python, TypeScript, et parfois .NET
- Répertoire de traductions avec plus de 40 versions linguistiques
- Configuration centralisée via fichier `.env` (utiliser `.env.copy` comme modèle)

## Commandes d'installation

### Initialisation du dépôt

```bash
# Cloner le dépôt
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copier le modèle d'environnement
cp .env.copy .env
# Modifier .env avec vos clés API et points de terminaison
```

### Configuration de l’environnement Python

Utilisez Python 3.14.11 pour les nouveaux environnements. Python 3.12 est la version minimale prise en charge.
Créez un environnement distinct pour les leçons, avec leur propre fichier de dépendances.

```bash
# Créer un environnement virtuel
python3 -m venv venv

# Activer l'environnement virtuel
# Sur macOS/Linux :
source venv/bin/activate
# Sur Windows :
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

### Configuration Node.js/TypeScript

```bash
# Installer les dépendances au niveau root (pour les outils de documentation)
npm install

# Pour les exemples TypeScript de chaque leçon, naviguez vers la leçon spécifique :
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Configuration du Dev Container (recommandé)

Le dépôt inclut une configuration `.devcontainer` pour GitHub Codespaces ou les Dev Containers VS Code :

1. Ouvrir le dépôt dans GitHub Codespaces ou VS Code avec l’extension Dev Containers
2. Le Dev Container va automatiquement :
   - Installer les dépendances Python depuis `requirements.txt`
   - Exécuter le script post-création (`.devcontainer/post-create.sh`)
   - Configurer le kernel Jupyter

## Flux de développement

### Variables d'environnement

Toutes les leçons nécessitant un accès API utilisent des variables d'environnement définies dans `.env` :

- `OPENAI_API_KEY` - Pour l’API OpenAI
- `OPENAI_IMAGE_MODEL` - Remplacement facultatif de l’instantané d’image OpenAI direct (par défaut : `gpt-image-2.5-flare-2026-09-08`; la condition de cycle de vie reste ouverte)
- `AZURE_OPENAI_API_KEY` - Pour Azure OpenAI dans Microsoft Foundry (Azure OpenAI Service fait désormais partie de Microsoft Foundry : https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL du point de terminaison Azure OpenAI (Point de terminaison de la ressource Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nom du déploiement du modèle de texte (valeur candidate du cours : `gpt-6-luna`, version Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nom du déploiement du modèle d’embeddings (valeur par défaut du cours : `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Déploiement d’image distinct pour la leçon 09 ; n’utilisez jamais le déploiement de texte
- `AZURE_OPENAI_API_VERSION` - Version de l’API (par défaut : `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Pour les modèles Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL de base de la ressource Microsoft Foundry (par ex. `https://<resource-name>.services.ai.azure.com`, sans `/models` suffixe) pour le catalogue de modèles multi-fournisseurs ; les exemples ajoutent `/openai/v1/` et utilisent le `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Clé API Microsoft Foundry Models (remplace l’ancienne `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Échantillon de recette Python autonome de la leçon 06 uniquement : `key` (par défaut) ou `entra` avec les identifiants Azure CLI. Les autres exemples utilisant une clé ne lisent pas ce commutateur.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` déploiement utilisé par la recette autonome de la leçon 06 et les `temperature` exemples avec le raisonnement désactivé
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` déploiement utilisé pour les embeddings de documents et de requêtes dans la leçon 20

### Conventions des modèles (important)

- **Revoir séparément la dépréciation et le retrait.** La revue datée du **2026-12-11** vise le **2027-06-11**. Consignez le fournisseur, le mode d’hébergement, la version exacte, le type de déploiement, l’étape du cycle de vie et les dates. Une étiquette GA ou l’absence de date ne garantit pas la prise en charge. Voir [la liste de contrôle du cycle de vie du fournisseur](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Le candidat à la migration du texte est `gpt-6-luna`**, avec l’API Responses. Son lancement GA vérifié sur Azure le `2026-09-22` plus la politique habituelle de douze mois donnent une limite de dépréciation déduite de la politique au `2027-09-22`; le retrait planifié est distinctement fixé au `2028-03-11`. Cela étaye la période d’examen, mais ne confirme pas l’achèvement des tests en laboratoire en direct. Ne déduisez pas les dates des seules chaînes de version. La date de retrait d’Embedding version 1 ne prouve pas sa disponibilité pour les nouveaux abonnements pendant toute la période. OpenAI direct a un cycle de vie distinct.
- **La prise en charge de l’échantillonnage dépend du modèle.** Les exercices de la leçon 04/06 utilisent `gpt-6-luna` via Chat Completions avec `reasoning_effort="none"`, `temperature`/`top_p` et `max_completion_tokens`. Ne transmettez pas `max_tokens` ni ne supposez que les autres modèles de raisonnement acceptent ces paramètres.
- **Conserver de petits budgets de sortie utilisables.** Les exercices simples de texte avec des limites de jetons strictes désactivent le raisonnement (`reasoning={"effort": "none"}` pour Responses). Pour les exercices qui nécessitent un raisonnement, prévoyez un budget pour les jetons de raisonnement ainsi que pour la sortie visible. Préservez tous les éléments de réponse lorsque vous renvoyez les résultats de fonction.
- **Préserver les objectifs bloqués.** L’exercice SFT de la leçon 18 et les objectifs des leçons 20/21 de génération Mistral/Meta restent bloqués pendant la période d’examen. La prise en charge de l’inférence ou le RFT ne remplace pas le SFT ; un autre éditeur n’équivaut pas à un laboratoire Mistral/Meta. La leçon 20 régénère tous les vecteurs de requêtes de documents/et son index FAISS avec le même déploiement d’embedding.
- **Les images nécessitent un déploiement et une API distincts.** La migration candidate Python/TypeScript utilise `gpt-image-2.5-flare` avec l’API Images v1, une qualité moyenne et une sortie PNG/sortie base64, sans version d’API datée ni endpoint hérité `response_format`. Le cycle de vie exact et la validation d’images en direct restent bloqués ; la voie .NET n’est pas validée.
- **Foundry Local n’est pas un endpoint cloud prêt à l’emploi.** Le diagnostic textuel vérifié de la CLI 0.14.0 utilise `/v1/chat/completions`, et non le cloud `/openai/v1/responses`. Son horizon de prise en charge en préversion n’est pas résolu. Une réponse textuelle Phi mise en cache ne valide ni les embeddings, ni les images, ni les agents hébergés, ni le SFT, ni Mistral, ni Meta. N’appliquez jamais les dates de retrait de l’hébergement Azure aux poids téléchargés.
- **Limiter les diagnostics locaux.** `19-slm/python/foundrylocal-chat.py` découvre le port dynamique du serveur existant et un identifiant de modèle mis en cache sans démarrer de serveur ni télécharger de modèles. Utilisez l’hôte natif, et non l’interface de bouclage d’un Codespace ou d’un conteneur.

### Exécution des exemples Python

```bash
# Naviguez vers le répertoire de la leçon
cd 06-text-generation-apps/python

# Exécutez un script Python
python aoai-app.py
```

### Exécution des exemples TypeScript

```bash
# Naviguer vers le répertoire de l'application TypeScript
cd 06-text-generation-apps/typescript/recipe-app

# Compiler le code TypeScript
npm run build

# Exécuter l'application
npm start
```

### Exécution des Jupyter Notebooks

```bash
# Démarrer Jupyter à la racine du dépôt
jupyter notebook

# Ou utiliser VS Code avec l'extension Jupyter
```

### Travail avec différents types de leçons

- **Leçons “Learn”** : Focus sur la documentation README.md et les concepts
- **Leçons “Build”** : Incluent des exemples de code fonctionnel en Python et TypeScript
- Chaque leçon possède un README.md avec théorie, parcours du code, et liens vers du contenu vidéo

## Lignes directrices pour le style de code

### Python

- Utiliser `python-dotenv` pour la gestion des variables d’environnement
- Importer la bibliothèque `openai` pour l’interaction avec l’API
- Utiliser `pylint` pour le linting (certains exemples incluent `# pylint: disable=all` pour simplifier)
- Suivre les conventions de nommage PEP 8
- Stocker les identifiants API dans un fichier `.env`, jamais dans le code

### TypeScript

- Utilisez `dotenv` package pour les variables d’environnement
- Configuration TypeScript dans `tsconfig.json` pour chaque application
- Utilisez le `openai` package pour Azure OpenAI et les modèles Microsoft Foundry (diriger le client vers le `/openai/v1/` point de terminaison). Appelez `client.responses.create` pour les exemples de texte et d’appel de fonctions utilisant `gpt-6-luna`; utilisez `client.chat.completions.create` pour les modèles propres au fournisseur et les démonstrations avec température explicitement configurée
- Utilisez `nodemon` pour le développement avec rechargement automatique
- Compilez avant l’exécution : `npm run build` puis `npm start`

### Conventions générales

- Garder les exemples de code simples et pédagogiques
- Inclure des commentaires expliquant les concepts clés
- Le code de chaque leçon doit être autonome et exécutable
- Utiliser une nomenclature cohérente : préfixe `aoai-` pour Azure OpenAI, `oai-` pour OpenAI API, `githubmodels-` pour Microsoft Foundry Models (préfixe hérité de l’ère GitHub Models)

## Directives de documentation

### Style Markdown

- Utilisez des liens Markdown descriptifs, avec le texte du lien entre crochets et l’URL entre parenthèses
- Les liens relatifs doivent commencer par `./` ou `../`
- Tous les liens vers des domaines Microsoft doivent inclure l’identifiant de suivi : `?WT.mc_id=academic-105485-koreyst`
- Les liens vers le répertoire généré `translations/` n’ont pas besoin d’identifiants de suivi ; leurs fichiers cibles doivent tout de même exister
- Pas de paramètres régionaux propres à un pays dans les URL (évitez `/en-us/`)
- Images stockées dans le dossier `./images` avec des noms descriptifs
- Utilisez des caractères anglais, des chiffres et des tirets dans les noms de fichiers

### Support des traductions

- Le dépôt supporte plus de 40 langues via des GitHub Actions automatisées
- Les traductions sont stockées dans le répertoire `translations/`
- Ne pas soumettre de traductions partielles
- Les traductions automatiques ne sont pas acceptées
- Les images traduites sont stockées dans le répertoire `translated_images/`

## Tests et validation

### Vérifications pré-soumission

Ce dépôt utilise GitHub Actions pour la validation. Avant de soumettre des PR :

1. **Vérifier les liens Markdown** :
   ```bash
   # Le workflow validate-markdown.yml vérifie :
   # - Chemins relatifs cassés
   # - Identifiants de suivi manquants sur les chemins
   # - Identifiants de suivi manquants sur les URL
   # - URL avec localisateur de pays
   # - URL externes cassées
   ```

2. **Tests manuels** :
   - Tester les exemples Python : activer venv et exécuter les scripts
   - Tester les exemples TypeScript : `npm install`, `npm run build`, `npm start`
   - Vérifier que les variables d’environnement sont correctement configurées
   - Contrôler que les clés API fonctionnent avec les exemples de code

3. **Exemples de code** :
   - S’assurer que tout le code s’exécute sans erreurs
   - Tester avec Azure OpenAI et OpenAI API lorsque c’est applicable
   - Vérifier que les exemples fonctionnent avec Microsoft Foundry Models quand c’est supporté

### Tests automatisés

Exécutez les tests des utilitaires partagés et les vérifications de régression des échantillons scientifiques depuis la racine du dépôt :

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Les vérifications scientifiques exécutent le code des notebooks avec de vraies bibliothèques numériques et des réponses synthétiques de
fournisseurs. Elles ne valident ni la disponibilité des modèles en direct, ni les identifiants, ni le
comportement du service. Effectuez les vérifications auprès des fournisseurs en direct séparément et ne divulguez jamais leurs secrets.
Les tests de requêtes de modèle utilisent le véritable SDK OpenAI pour Python avec un transport HTTP simulé ;
ils valident la sérialisation des requêtes et le traitement des réponses, pas l’inférence hébergée.

## Directives pour les demandes de tirage (Pull Requests)

### Avant de soumettre

1. Tester les modifications de code en Python et TypeScript lorsque possible
2. Exécuter la validation Markdown (déclenchée automatiquement sur PR)
3. S’assurer que les ID de suivi sont présents sur toutes les URLs Microsoft
4. Vérifier que les liens relatifs sont valides
5. Contrôler que les images sont correctement référencées

### Format du titre de PR

- Utiliser des titres descriptifs : `[Leçon 06] Correction d’une faute dans l’exemple Python` ou `Mise à jour du README pour la leçon 08`
- Référencer les numéros de tickets quand applicables : `Fixes #123`

### Description de PR

- Expliquer ce qui a été changé et pourquoi
- Lier les tickets liés
- Pour les changements de code, spécifier les exemples testés
- Pour les PR de traduction, inclure tous les fichiers pour une traduction complète

### Conditions de contribution

- Signer la CLA Microsoft (automatique lors de la première PR)
- Forker le dépôt sur votre compte avant de faire des modifications
- Une PR par changement logique (ne pas combiner des corrections non liées)
- Garder les PR ciblées et petites quand c’est possible

## Flux de travail courants

### Ajouter un nouvel exemple de code

1. Se rendre dans le répertoire de la leçon concernée
2. Créer l’exemple dans le sous-répertoire `python/` ou `typescript/`
3. Suivre la convention de nommage : `{provider}-{example-name}.{py|ts|js}`
4. Tester avec de véritables identifiants API
5. Documenter toutes nouvelles variables d’environnement dans le README de la leçon

### Mise à jour de la documentation

1. Modifier le README.md dans le répertoire de la leçon
2. Suivre les directives Markdown (ID de suivi, liens relatifs)
3. Les traductions sont gérées par GitHub Actions (ne pas éditer manuellement)
4. Tester que tous les liens sont valides

### Travail avec les Dev Containers

1. Le dépôt inclut `.devcontainer/devcontainer.json`
2. Le script de post-création installe automatiquement les dépendances Python
3. Les extensions Python et Jupyter sont préconfigurées
4. L’environnement est basé sur `mcr.microsoft.com/devcontainers/universal:2.13`, avec Python 3.14.11 sélectionné par la fonctionnalité Python

## Déploiement et publication

Il s’agit d’un dépôt d’apprentissage - il n’existe pas de processus de déploiement. Le cursus est consommé via :

1. **Dépôt GitHub** : accès direct au code et à la documentation
2. **GitHub Codespaces** : environnement dev instantané avec configuration préétablie
3. **Microsoft Learn** : le contenu peut être syndiqué sur la plateforme d’apprentissage officielle
4. **docsify** : site de documentation généré à partir du Markdown (voir `docsifytopdf.js` et `package.json`)

### Construction du site de documentation

```bash
# Générer un PDF à partir de la documentation (si nécessaire)
npm run convert
```

## Résolution des problèmes

### Problèmes courants

**Erreurs d’import Python** :
- Assurez-vous que l’environnement virtuel est activé
- Exécutez `pip install -r requirements.txt`
- Vérifiez que la version de Python est 3.12 ou ultérieure (3.14.11 recommandé)

**Erreurs de compilation TypeScript** :
- Exécuter `npm install` dans le répertoire de l’application spécifique
- Vérifier que la version de Node.js est compatible
- Supprimer `node_modules` et réinstaller si nécessaire

**Erreurs d’authentification API** :
- Vérifier que le fichier `.env` existe et contient les bonnes valeurs
- Contrôler que les clés API sont valides et non expirées
- S’assurer que les URLs des endpoints sont correctes pour votre région

**Variables d’environnement manquantes** :
- Copier `.env.copy` en `.env`
- Remplir toutes les valeurs requises pour la leçon sur laquelle vous travaillez
- Redémarrer votre application après mise à jour de `.env`

## Ressources supplémentaires

- [Guide de configuration du cours](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Directives de contribution](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Code de conduite](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Politique de sécurité](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Collection d’exemples de code avancés](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Notes spécifiques au projet

- Il s’agit d’un **dépôt éducatif** centré sur l’apprentissage, pas sur un code de production
- Les exemples sont volontairement simples et focalisés pour enseigner des concepts
- La qualité du code est équilibrée avec la clarté pédagogique
- Chaque leçon est autonome et peut être complétée indépendamment
- Le dépôt supporte plusieurs fournisseurs d’API : Azure OpenAI, OpenAI, Microsoft Foundry Models, et fournisseurs hors ligne comme Foundry Local et Ollama
- Le contenu est multilingue avec des workflows de traduction automatisés
- Communauté active sur Discord pour questions et support

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->