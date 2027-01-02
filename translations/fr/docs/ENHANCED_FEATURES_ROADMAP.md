# Feuille de route des fonctionnalités et améliorations

Ce document présente les améliorations recommandées pour le programme Generative AI for Beginners, sur la base d’une analyse approfondie du code et des meilleures pratiques du secteur.

## Résumé exécutif

La base de code a été analysée sous l’angle de la sécurité, de la qualité du code et de l’efficacité pédagogique. Ce document formule des recommandations pour des corrections immédiates, des améliorations à court terme et des évolutions futures.

---

## 1. Améliorations de la sécurité (Priorité : critique)

### 1.1 Corrections immédiates (Terminées)

| Problème | Fichiers concernés | État |
|-------|----------------|--------|
| Codée en dur SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Corrigé |
| Validation des variables d’environnement manquante | Plusieurs fichiers JS/et TS | Corrigé |
| Appels de fonctions non sécurisés | `11-integrating-with-function-calling/js-githubmodels/app.js` | Corrigé |
| Fuites de descripteurs de fichiers | `08-building-search-applications/scripts/` | Corrigé |
| Délais d’expiration des requêtes manquants | `09-building-image-applications/python/` | Corrigé |

### 1.2 Autres fonctionnalités de sécurité recommandées

1. **Exemples de limitation du débit**
   - Ajouter un exemple de code montrant comment limiter le débit des appels d’API
   - Présenter les stratégies de temporisation exponentielle

2. **Rotation des clés d’API**
   - Ajouter de la documentation sur les bonnes pratiques de rotation des clés d’API
   - Inclure des exemples d’utilisation d’Azure Key Vault ou de services similaires

3. **Intégration de la sécurité du contenu**
   - Ajouter des exemples utilisant l’API Azure Content Safety
   - Présenter des modèles de modération des entrées/et des sorties

---

## 2. Améliorations de la qualité du code

### 2.1 Fichiers de configuration ajoutés

| Fichier | Objectif |
|------|---------|
| `.eslintrc.json` | JavaScript/Règles de lint pour TypeScript |
| `.prettierrc` | Normes de formatage du code |
| `pyproject.toml` | Configuration des outils Python (Black, Ruff, mypy) |

### 2.2 Utilitaires partagés créés

Nouveau `shared/python/` module avec :
- `env_utils.py` - Gestion des variables d’environnement
- `input_validation.py` - Validation et assainissement des entrées
- `api_utils.py` - Fonctions d’encapsulation sécurisées pour les requêtes d’API

### 2.3 Améliorations du code recommandées

1. **Couverture des annotations de types**
   - Ajouter des annotations de types à tous les fichiers Python
   - Activer le mode TypeScript strict dans tous les projets TS

2. **Normes de documentation**
   - Ajouter des docstrings à toutes les fonctions Python
   - Ajouter des commentaires JSDoc à toutes les fonctions JavaScript/et TypeScript

3. **Infrastructure de tests**
   - Ajouter une configuration pytest et des exemples de tests _(terminée : la configuration pytest se trouve dans `pyproject.toml`; les exemples de tests pour les utilitaires partagés se trouvent dans [`tests/`](../../../tests) et sont exécutés dans CI)_
   - Ajouter une configuration Jest pour JavaScript/et TypeScript

---

## 3. Améliorations pédagogiques

### 3.1 Nouveaux sujets de leçon

1. **Sécurité des applications d’IA** (Leçon 22 proposée)
   - Attaques par injection de prompt et défenses
   - Gestion des clés d’API
   - Modération du contenu
   - Limitation du débit et prévention des abus

2. **Déploiement en production** (Leçon 23 proposée)
   - Conteneurisation avec Docker
   - Pipelines CI/et CD
   - Surveillance et journalisation
   - Gestion des coûts

3. **Techniques avancées de RAG** (Leçon 24 proposée)
   - Recherche hybride (par mots-clés et sémantique)
   - Stratégies de reclassement
   - RAG multimodal
   - Métriques d’évaluation

### 3.2 Améliorations des leçons existantes

| Leçon | Amélioration recommandée |
|--------|------------------------|
| 06 - Génération de texte | Ajouter des exemples de réponse en continu |
| 07 - Applications de clavardage | Ajouter des modèles de mémoire conversationnelle |
| 08 - Applications de recherche | Ajouter une comparaison des bases de données vectorielles |
| 09 - Génération d’images | Ajouter des exemples de retouche/et de variation d’images |
| 11 - Appel de fonctions | Ajouter des appels de fonctions parallèles |
| 15 - RAG | Ajouter une comparaison des stratégies de segmentation |
| 17 - Agents d’IA | Ajouter l’orchestration multi-agents |

---

## 4. Modernisation des API

### 4.1 Modèles d’API obsolètes (Migration terminée)

Tous les exemples Python et TypeScript **chat** ont été migrés de l’API Chat Completions vers l’API **Responses** (`client.responses.create(...)` → `response.output_text`).

| Ancien modèle | Nouveau modèle | État |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (API Responses) | Terminé |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Terminé |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` package `client.responses.create()` → `response.output_text` | Terminé |
| `df.append()` (pandas) | `pd.concat()` | Terminé |

> **Remarque:** La version bêta du `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) a été retirée le 2026-08-26. Les exemples Microsoft Foundry Models utilisent désormais le `openai` SDK avec le point de terminaison Foundry `/openai/v1/` : `client.responses.create()` pour les modèles OpenAI comme `gpt-5-mini`, et `client.chat.completions.create()` pour les modèles non-OpenAI (par exemple Llama) et les `temperature` démos. `AzureOpenAI()` est volontairement conservé lorsqu’il reste valide (pour les embeddings et la génération d’images).

### 4.2 Nouvelles fonctionnalités d’API à présenter

1. **Sorties structurées** (OpenAI)
   - Mode JSON
   - Appel de fonctions avec des schémas stricts

2. **Fonctionnalités de vision**
   - Analyse d’images avec GPT-4o (vision)
   - Invites multimodales

3. **Outils intégrés de l’API Responses** (remplace l’ancienne API Assistants)
   - Interpréteur de code
   - Recherche de fichiers
   - Recherche Web et outils personnalisés

---

## 5. Améliorations de l’infrastructure

### 5.1 CI/et améliorations du CD

Mis en œuvre dans [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lint Python/et formatage (Ruff + Black) est **appliqué** aux utilitaires maintenus `shared/` et s’exécute à titre indicatif sur le reste du programme, avec également une passe ESLint indicative pour JavaScript **à titre indicatif** dans l’ensemble du programme, ainsi qu’une passe ESLint indicative pour JavaScript et/TypeScript. La configuration de référence illustrative était la suivante :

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

Mis en œuvre dans [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analyse CodeQL pour Python et JavaScript/et TypeScript (à chaque push, pull request et selon un calendrier hebdomadaire) ainsi qu’un examen des dépendances lors des pull requests. La configuration de référence illustrative était la suivante :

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

## 6. Amélioration de l’expérience des développeurs

### 6.1 Améliorations du DevContainer

Mis en œuvre dans [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) et [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): le conteneur inclut désormais les extensions Pylance, Black Formatter, Ruff, ESLint, Prettier et Copilot, active le formatage à l’enregistrement conformément à la configuration Black/et Prettier du dépôt, et installe les outils de développement (`ruff`, `black`, `mypy`, `pytest`) afin que le [flux de travail de qualité du code](../../../.github/workflows/code-quality.yml) puisse être reproduit localement. L’image de base `mcr.microsoft.com/devcontainers/universal` inclut déjà Python et Node ; aucune fonctionnalité supplémentaire n’est donc nécessaire. La configuration de référence illustrative était la suivante :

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

### 6.2 Environnement interactif

Envisager d’ajouter :
- Des notebooks Jupyter avec des clés d’API préremplies (par l’intermédiaire de l’environnement)
- Des démos Gradio/et Streamlit pour les personnes qui apprennent de manière visuelle
- Des quiz interactifs pour évaluer les connaissances

---

## 7. Prise en charge de plusieurs langages

### 7.1 Couverture actuelle des langages

| Technologie | Leçons couvertes | État |
|------------|-----------------|--------|
| Python | Toutes | Complet |
| TypeScript | 06-09, 11 | Partiel |
| JavaScript | 06-08, 11 | Partiel |
| .NET/C# | Quelques-unes | Partiel |

### 7.2 Ajouts recommandés

1. **Go** - Écosystème croissant d’outils d’IA/et de ML
2. **Rust** - Applications exigeant des performances élevées
3. **Java/Kotlin** - Applications d’entreprise

---

## 8. Optimisations des performances

### 8.1 Optimisations au niveau du code

1. **Modèles async/et await**
   - Ajouter des exemples asynchrones pour le traitement par lots
   - Présenter les appels d’API concurrents

2. **Stratégies de mise en cache**
   - Ajouter des exemples de mise en cache des embeddings
   - Présenter des modèles de mise en cache des réponses

3. **Optimisation des jetons**
   - Ajouter des exemples d’utilisation de tiktoken
   - Présenter des techniques de compression des prompts

### 8.2 Exemples d’optimisation des coûts

Ajouter des exemples présentant :
- La sélection du modèle en fonction de la complexité de la tâche
- L’ingénierie des prompts pour optimiser l’utilisation des jetons
- Le traitement par lots pour les opérations en masse

---

## 9. Accessibilité et internationalisation

### 9.1 État actuel des traductions

Toutes les traductions sont **terminées** et générées automatiquement par le [traducteur Azure Co-op](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), qui produit et maintient synchronisées avec la source anglaise plus de 50 versions linguistiques du programme. Le contenu traduit se trouve dans `translations/` et les images localisées dans `translated_images/`; la liste complète des langues disponibles est publiée en haut du fichier README du dépôt.

| Aspect | État |
|--------|--------|
| Couverture des traductions | Complète — plus de 50 langues, toutes les leçons |
| Méthode de traduction | Automatisée par [le traducteur Azure Co-op](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Synchronisées avec la source anglaise | Oui — régénérées automatiquement |

### 9.2 Améliorations de l’accessibilité

1. Ajouter un texte de remplacement à toutes les images
2. Veiller à ce que les exemples de code bénéficient d’une coloration syntaxique appropriée
3. Ajouter des transcriptions pour toutes les vidéos
4. Veiller à ce que le contraste des couleurs respecte les recommandations WCAG

---

## 10. Priorités de mise en œuvre

### Phase 1 : immédiat (Semaines 1 à 2)
- [x] Corriger les problèmes de sécurité critiques
- [x] Ajouter une configuration de qualité du code
- [x] Créer des utilitaires partagés
- [x] Documenter les consignes de sécurité

### Phase 2 : court terme (Semaines 3 à 4)
- [x] Mettre à jour les modèles d’API obsolètes (Chat Completions → Responses API, Python + TypeScript)
- [ ] Ajouter des annotations de types à tous les fichiers Python (terminé pour le module `shared/` maintenu ; les exemples de leçons restent simples)
- [x] Ajouter des flux de travail CI/et CD pour la qualité du code
- [x] Créer un flux de travail d’analyse de sécurité

### Phase 3 : moyen terme (Mois 2 à 3)
- [ ] Ajouter une nouvelle leçon sur la sécurité
- [ ] Ajouter une leçon sur le déploiement en production
- [x] Améliorer la configuration du DevContainer
- [ ] Ajouter des démonstrations interactives

### Phase 4 : long terme (À partir du quatrième mois)
- [ ] Ajouter une leçon avancée sur le RAG
- [ ] Élargir la couverture des langages
- [ ] Ajouter une suite complète de tests
- [ ] Créer un programme de certification

---

## Conclusion

Cette feuille de route propose une approche structurée pour améliorer le programme Generative AI for Beginners. En répondant aux préoccupations de sécurité, en modernisant les API et en ajoutant du contenu pédagogique, le cours préparera mieux les étudiants au développement d’applications d’IA dans le monde réel.

Pour toute question ou contribution, veuillez ouvrir une issue dans le dépôt GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->