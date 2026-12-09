# Feuille de route des fonctionnalités améliorées et des améliorations

Ce document décrit les améliorations recommandées pour le programme d'initiation à l'IA générative, basées sur une revue complète du code et une analyse des meilleures pratiques de l'industrie.

## Résumé Exécutif

La base de code a été analysée pour la sécurité, la qualité du code et l'efficacité pédagogique. Ce document fournit des recommandations pour les corrections immédiates, les améliorations à court terme et les améliorations futures.

---

## 1. Améliorations de la sécurité (Priorité : Critique)

### 1.1 Correctifs immédiats (Complétés)

| Problème | Fichiers concernés | Statut |
|---------|--------------------|--------|
| SECRET_KEY codé en dur | `05-advanced-prompts/python/aoai-solution.py` | Corrigé |
| Validation des variables d'environnement manquante | Plusieurs fichiers JS/TS | Corrigé |
| Appels de fonctions non sécurisés | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corrigé |
| Fuites de gestionnaires de fichiers | `08-building-search-applications/scripts/` | Corrigé |
| Timeout des requêtes manquants | `09-building-image-applications/python/` | Corrigé |

### 1.2 Fonctionnalités de sécurité supplémentaires recommandées

1. **Exemples de limitation de débit**
   - Ajouter du code d'exemple montrant comment implémenter la limitation de débit pour les appels API
   - Démontrer les schémas de temporisation exponentielle (exponential backoff)

2. **Rotation des clés API**
   - Ajouter une documentation sur les bonnes pratiques de rotation des clés API
   - Inclure des exemples d'utilisation d'Azure Key Vault ou de services similaires

3. **Intégration de la sécurité du contenu**
   - Ajouter des exemples utilisant l'API Azure Content Safety
   - Démontrer des schémas de modération des entrées/sorties

---

## 2. Améliorations de la qualité du code

### 2.1 Fichiers de configuration ajoutés

| Fichier | Objectif |
|--------|----------|
| `.eslintrc.json` | Règles de linting JavaScript/TypeScript |
| `.prettierrc` | Normes de formatage du code |
| `pyproject.toml` | Configuration des outils Python (Black, Ruff, mypy) |

### 2.2 Utilitaires partagés créés

Nouveau module `shared/python/` avec :
- `env_utils.py` - Gestion des variables d'environnement
- `input_validation.py` - Validation et assainissement des entrées
- `api_utils.py` - Wrappers sécurisés pour les requêtes API

### 2.3 Améliorations de code recommandées

1. **Couverture des annotations de type**
   - Ajouter des annotations de type dans tous les fichiers Python
   - Activer le mode strict TypeScript dans tous les projets TS

2. **Normes de documentation**
   - Ajouter des docstrings à toutes les fonctions Python
   - Ajouter des commentaires JSDoc à toutes les fonctions JavaScript/TypeScript

3. **Framework de test**
   - Ajouter la configuration pytest et des tests exemples _(fait : configuration pytest dans `pyproject.toml` ; tests exemples pour les utilitaires partagés dans [`tests/`](../../../tests) exécutés en CI)_
   - Ajouter la configuration Jest pour JavaScript/TypeScript

---

## 3. Améliorations pédagogiques

### 3.1 Nouveaux thèmes de leçon

1. **Sécurité dans les applications d'IA** (Proposition de leçon 22)
   - Attaques par injection de prompt et défenses
   - Gestion des clés API
   - Modération de contenu
   - Limitation de débit et prévention des abus

2. **Déploiement en production** (Proposition de leçon 23)
   - Conteneurisation avec Docker
   - Pipelines CI/CD
   - Surveillance et journalisation
   - Gestion des coûts

3. **Techniques avancées de RAG** (Proposition de leçon 24)
   - Recherche hybride (mot-clé + sémantique)
   - Stratégies de re-ranking
   - RAG multimodal
   - Métriques d'évaluation

### 3.2 Améliorations des leçons existantes

| Leçon | Amélioration recommandée |
|-------|------------------------|
| 06 - Génération de texte | Ajouter des exemples de réponses en streaming |
| 07 - Applications de chat | Ajouter des schémas de mémoire de conversation |
| 08 - Applications de recherche | Ajouter une comparaison des bases de données vectorielles |
| 09 - Génération d'images | Ajouter des exemples d'édition/variation d’images |
| 11 - Appels de fonctions | Ajouter les appels de fonctions parallèles |
| 15 - RAG | Ajouter une comparaison de stratégies de découpage |
| 17 - Agents IA | Ajouter l'orchestration multi-agents |

---

## 4. Modernisation de l'API

### 4.1 Modèles d'API dépréciés (Migration terminée)

Tous les exemples Python et TypeScript **chat** ont été migrés de l'API Chat Completions vers l'**API Responses** (`client.responses.create(...)` → `response.output_text`).

| Ancien modèle | Nouveau modèle | Statut |
|--------------|---------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Terminé |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Terminé |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | Package `openai` `client.responses.create()` → `response.output_text` | Terminé |
| `df.append()` (pandas) | `pd.concat()` | Terminé |

> **Note :** Le SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) a été retiré le 26-08-2026. Les exemples des modèles Microsoft Foundry utilisent désormais le SDK `openai` avec le point de terminaison Foundry `/openai/v1/` : `client.responses.create()` pour les modèles OpenAI tels que `gpt-5-mini`, et `client.chat.completions.create()` pour les modèles non-OpenAI (ex. Llama) et les démos `temperature`. `AzureOpenAI()` est volontairement conservé là où il reste valide (embeddings et génération d'images).

### 4.2 Nouvelles fonctionnalités API à démontrer

1. **Sorties structurées** (OpenAI)
   - Mode JSON
   - Appels de fonction avec schémas stricts

2. **Capacités vision**
   - Analyse d'images avec GPT-4o (vision)
   - Prompts multimodaux

3. **Outils intégrés de l'API Responses** (remplace l'ancienne API Assistants)
   - Interpréteur de code
   - Recherche de fichiers
   - Recherche Web et outils personnalisés

---

## 5. Améliorations de l'infrastructure

### 5.1 Améliorations CI/CD

Mis en œuvre dans [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml) : Le linting/formatage Python (Ruff + Black) est **exigé** sur le module d'utilitaires maintenu `shared/` et fonctionne **de manière consultative** sur le reste du programme, avec un passage ESLint consultatif pour JavaScript/TypeScript. La base illustrative était :

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Analyse de sécurité

Mis en œuvre dans [`.github/workflows/security.yml`](../../../.github/workflows/security.yml) : analyse CodeQL pour Python et JavaScript/TypeScript (au push, pull request, et selon un planning hebdomadaire) plus une revue des dépendances sur les pull requests. La base illustrative était :

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Améliorations de l'expérience développeur

### 6.1 Améliorations du DevContainer

Mis en œuvre dans [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) et [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh) : le conteneur intègre désormais Pylance, le formateur Black, Ruff, ESLint, Prettier, et les extensions Copilot, active le formatage à la sauvegarde configuré selon Black/Prettier du dépôt, et installe les outils de développement (`ruff`, `black`, `mypy`, `pytest`) afin que le [workflow de qualité de code](../../../.github/workflows/code-quality.yml) puisse être reproduit localement. L’image de base `mcr.microsoft.com/devcontainers/universal` inclut déjà Python et Node, donc aucune fonctionnalité supplémentaire n’est requise. La base illustrative était :

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Terrain de jeu interactif

Envisagez d’ajouter :
- Des notebooks Jupyter avec clés API préremplies (via l’environnement)
- Des démos Gradio/Streamlit pour les apprenants visuels
- Des quiz interactifs pour l’évaluation des connaissances

---

## 7. Support Multilingue

### 7.1 Couverture actuelle des langages

| Technologie | Leçons couvertes | Statut |
|------------|-----------------|--------|
| Python | Toutes | Complète |
| TypeScript | 06-09, 11 | Partielle |
| JavaScript | 06-08, 11 | Partielle |
| .NET/C# | Certaines | Partielle |

### 7.2 Ajouts recommandés

1. **Go** - Croissance des outils AI/ML
2. **Rust** - Applications à haute performance
3. **Java/Kotlin** - Applications d’entreprise

---

## 8. Optimisations de performances

### 8.1 Optimisations au niveau du code

1. **Patterns Async/Await**
   - Ajouter des exemples asynchrones pour le traitement par lots
   - Démontrer des appels API concurrents

2. **Stratégies de mise en cache**
   - Ajouter des exemples de mise en cache des embeddings
   - Démontrer des schémas de mise en cache des réponses

3. **Optimisation des tokens**
   - Ajouter des exemples d’utilisation de tiktoken
   - Démontrer des techniques de compression de prompt

### 8.2 Exemples d’optimisation des coûts

Ajouter des exemples démontrant :
- Sélection de modèle selon la complexité de la tâche
- Ingénierie des prompts pour l’efficacité en tokens
- Traitement par lots pour opérations en masse

---

## 9. Accessibilité et Internationalisation

### 9.1 État actuel de la traduction

Toutes les traductions sont **complètes** et générées automatiquement par le [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), qui produit et maintient plus de 50 versions linguistiques du curriculum synchronisées avec la source anglaise. Le contenu traduit est situé sous `translations/` et les images localisées sous `translated_images/` ; la liste complète des langues disponibles est publiée en haut du README du dépôt.

| Aspect | Statut |
|--------|--------|
| Couverture de la traduction | Complète — plus de 50 langues, toutes les leçons |
| Méthode de traduction | Automatisée via [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Maintien synchronisé avec la source anglaise | Oui — régénérée automatiquement |

### 9.2 Améliorations d’accessibilité

1. Ajouter des textes alternatifs à toutes les images
2. Assurer une coloration syntaxique correcte des exemples de code
3. Ajouter des transcriptions aux vidéos
4. Assurer un contraste de couleurs conforme aux directives WCAG

---

## 10. Priorités de mise en œuvre

### Phase 1 : Immédiat (Semaine 1-2)
- [x] Corriger les problèmes de sécurité critiques
- [x] Ajouter la configuration qualité du code
- [x] Créer des utilitaires partagés
- [x] Documenter les lignes directrices de sécurité

### Phase 2 : Court terme (Semaine 3-4)
- [x] Mettre à jour les patterns API dépréciés (Chat Completions → Responses API, Python + TypeScript)
- [ ] Ajouter les annotations de type à tous les fichiers Python (fait pour le module `shared/` maintenu ; les exemples des leçons restent simples)
- [x] Ajouter des workflows CI/CD pour la qualité du code
- [x] Créer un workflow d’analyse de sécurité

### Phase 3 : Moyen terme (Mois 2-3)
- [ ] Ajouter une nouvelle leçon sur la sécurité
- [ ] Ajouter une leçon sur le déploiement en production
- [x] Améliorer la configuration du DevContainer
- [ ] Ajouter des démonstrations interactives

### Phase 4 : Long terme (Mois 4+)
- [ ] Ajouter une leçon avancée sur RAG
- [ ] Étendre la couverture des langages
- [ ] Ajouter une suite de tests complète
- [ ] Créer un programme de certification

---

## Conclusion

Cette feuille de route fournit une approche structurée pour améliorer le curriculum Generative AI for Beginners. En traitant les problèmes de sécurité, en modernisant les API, et en ajoutant du contenu pédagogique, le cours préparera mieux les étudiants au développement d’applications IA en conditions réelles.

Pour toute question ou contribution, veuillez ouvrir un issue sur le dépôt GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->