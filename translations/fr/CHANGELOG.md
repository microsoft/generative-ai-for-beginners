# Journal des modifications

Toutes les modifications notables apportées au programme de formation Generative AI for Beginners sont consignées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Comme il s’agit d’un
programme de formation plutôt que d’un logiciel distribué en versions, les entrées sont regroupées par date.

## [2026-12-04] — Actualisation du développement d’agents de la leçon 17

### Modifications

- Microsoft Agent Framework est devenu le framework principal de la leçon 17, remplaçant les anciens
  tutoriels sur les exécuteurs et les projets de recherche par Foundry Models, la gestion du
  cycle de vie des agents, les autorisations des outils, l’observabilité et un flux de travail pour une start-up éducative.
- Ajout d’exemples Python 3.11+ avec versions épinglées et d’un équivalent .NET utilisant Entra ID, des outils typés
  et des sessions persistantes ; mise à jour des consignes de configuration partagées et du texte alternatif des images.
- Signalement des traductions générées et des métadonnées d’image à régénérer dans le flux de travail ;
  les fichiers traduits restent inchangés.

## [2026-11-03] — Migration hors du SDK Azure AI Inference retiré

### Modifications

- Le SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) en version bêta a été
  [retiré le 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Les exemples Microsoft Foundry Models des leçons 04, 06, 07, 08, 11 et 21 (`githubmodels-*` et
  `js-githubmodels`) utilisent désormais le SDK stable `openai` avec le point de terminaison Foundry : `/openai/v1/` pour
  `client.responses.create()` , et `gpt-5-mini`pour `client.chat.completions.create()` les démonstrations
  Llama `temperature` et les modèles Llama de la leçon 21. L’exemple d’appel d’outils JS de la leçon 11 utilise désormais l’API
  Responses `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` est désormais l’URL de base de la ressource Foundry
  (`https://<resource-name>.services.ai.azure.com`, sans `/models` suffixe); les exemples ajoutent `/openai/v1/`.
- Suppression de `azure-ai-inference` de `requirements.txt`, `pyproject.toml`et de l’environnement du conteneur de développement
  et de `@azure-rest/ai-inference` / `@azure/core-auth` à la racine ainsi que des fichiers
  `js-githubmodels` `package.json` . Relèvement de la version minimale de Python à `openai` pour l’API `>=1.66.0` (Responses).

## [2026-07-16] — Validation du contenu et ressources d’image de la leçon 09

### Modifications

- **Leçon 10 (applications d’IA low-code):** mise à jour de deux liens obsolètes vers `docs.microsoft.com/powerapps/...` Dataverse
  avec les liens actuels `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (vérifiés et toujours disponibles).
- **Leçon 17 (agents d’IA):** modernisation d’un exemple de modèle obsolète (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) et d’un nom de déploiement fictif dans l’exemple Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Racine `README.md`:** ajout de l’identifiant de suivi manquant au `?WT.mc_id=academic-105485-koreyst` lien
  *Microsoft for Startups* .
- **Ressources d’image de la leçon 09** régénérées avec le modèle `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`et
  `images/startup.png` (les deux images de l’exemple de retouche ont été produites au moyen d’un véritable appel/avec un masque généré
  `client.images.edit` .).

### Validation

- Audit des fichiers README des leçons 01, 03, 05, 12, 14 et 16 : tous sont à jour et utilisent (la dénomination et les liens Microsoft Foundry corrects
  ; aucune modification nécessaire.)Exécution d’une validation complète du markdown dans les 41 fichiers markdown du dépôt
- traductions exclues (pour vérifier l’absence de) chemins de documentation obsolètes,
  régions Microsoft, noms de modèles de produits obsolètes, identifiants de suivi manquants `/en-us/` et liens relatifs ou images cassés. Seul le problème d’identifiant de suivi de/Microsoft for Startups
  nécessitait une intervention ; tous les autres signalements étaient des faux positifs avérés :/liens de traduction générés automatiquement, *espaces réservés commentés et URL structurelles tierces* .
  — Leçon 09 (Applications d’imagerie
  Réécriture pour les modèles GPT Image `/en/` Modifications).

## [2026-07-15] Réécriture de la leçon 09 « Création d’applications de génération d’images » (autour de la famille de modèles actuelle) ;

### par défaut

- **également en disponibilité générale"** , remplacement du contenu **`gpt-image`**
  DALL·E 2 (et **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 3 obsolète. Principales corrections :)les modèles renvoient l’image sous forme de
  base64/, et non sous forme d’URL. Mise à jour de tous les exemples pour utiliser
  - `gpt-image` au lieu de télécharger une **image (`b64_json`)**, avec
    `base64.b64decode(...)` . Mise à niveau de la version de l’API d’image vers `url` . `requests`.
  - Remplacement de la section fictive sur la « température » `2025-04-01-preview`.
  - les modèles d’image n’acceptent pas (, et du contenu sur les `temperature`) variations d’image
    propres à DALL·E 2 par une section sur la **retouche d’image** et le **masquage** ((inpainting)/. Mise à jour des) , des deux notebooks de devoir
  - et du notebook .NET `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`.
    Suppression de (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)l’ancien `.dib` et des exemples

### .

- Suppression des ressources d’image orphelines liées à l’ancienne section de comparaison de température `python/aoai-app-variation.py` . `python/oai-app-variation.py` Suppression de la dépendance inutile
  (`images.create_variation` des exemples Python de la leçon et du fichier requirements. `gpt-image`).
- Validation
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Exécution de bout en bout avec un modèle `requests` déployé et confirmation que le décodage de la chaîne base64

### et son enregistrement

- produisent un PNG. Les notebooks ont été confirmés comme JSON valides. `aoai-app.py` — Mise à jour du modèle par défaut et recommandations sur les modèles de raisonnement `gpt-image-1.5` Modifications
  Modèle de chat par défaut/dans les exemples exécutables du programme de formation,

## [2026-07-14] la documentation et la configuration. Cette modification est liée à l’état du cycle de vie des modèles : sur Microsoft Foundry,

### arrive en fin de vie le 2026-10-01

- **et toute la famille `gpt-4o-mini` → `gpt-5-mini`** arrivent en fin de vie le 2026-10-14
  sont en voie de dépréciation
  `gpt-4o-mini` (alors que la famille) GPT-5 `gpt-4.1` est en disponibilité générale (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`et arrive en fin de vie le 2027-02-06) . Mises à jour : **déploiement recommandé et commandes de**, déploiement **, ainsi que les README des leçons 04, 06, 07 et 15.
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) Exemples Python de la leçon 06** (et scripts de la leçon 08.)Exemples TypeScript
  - `.env.copy`, `00-course-setup/03-providers.md` (et JavaScript des leçons 06, 07 et 11, ainsi que les notebooks .NET pour les `az cognitiveservices`
    leçons 06 et 07.)Notebooks de devoir des leçons 04, 06, 07 et 11
  - cellules de code (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) , ainsi que des exemples de docstrings.
  - Conseils sur les paramètres des modèles de raisonnement / nouveau `.dib` est un modèle de
    raisonnement : il ne
  - prend pas en charge (, et utilise)les complétions de chat `shared/python/api_utils.py`
    l’API Responses
- **à la place de (. En conséquence :).** `gpt-5-mini` Suppression de *des exemples qui utilisent désormais par défaut* ; README RAG de la leçon 15 **.**
  Ajout d’une note à la leçon 06 : les modèles de raisonnement n’utilisent pas `temperature`/`top_p`les modèles de raisonnement sont orientés par `max_completion_tokens` (l’ingénierie des prompts et les contrôles de raisonnement) /
  `max_output_tokens` (plutôt que par les) paramètres d’échantillonnage, qui restent valides pour les modèles sans raisonnement `max_tokens`(GPT-4.x, Mistral, Llama, Phi et modèles ouverts)
  - . `temperature`/`top_p`/`max_tokens` n’est pas utilisé pour le tutoriel de réglage fin `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`(leçon 18).).
  - GPT-5 ne prend en charge que le réglage fin par renforcement **"(RFT) `temperature`"** ; le parcours de réglage fin supervisé de la leçon 18
    (SFT) **conserve** , qui prend en charge le SFT et le
    DPO `temperature`/`top_p` .
    (Les démonstrations de température utilisent un modèle Llama).
- **`gpt-5-mini` Pour continuer à enseigner (quels modèles de raisonnement).** rejettent
  , un modèle (est utilisé via le point de terminaison Foundry Models. Ajout d’une nouvelle variable)à (; les notebooks de la leçon 04 et) l’exemple
  `gpt-4.1-mini`la lisent/avec comme valeur de repli
- **et conservent leurs démonstrations..** Exemples JS et .NET mis à jour pour GPT-5 `temperature` (Suppression de
  des exemples GPT-5)TypeScript et .NET, ce qui relève également `Llama-3.3-70B-Instruct` pour que la sortie de raisonnement ne soit pas tronquée
  `AZURE_INFERENCE_CHAT_MODEL` . L’exemple `.env.copy`utilise désormais Llama pour conserver sa démonstration de température. La leçon/06 `githubmodels` indique que
  et un modèle Llama permettent de `06` `js-githubmodels` faire une démonstration (dans .NET. `Llama-3.3-70B-Instruct`) Conservation de
  `temperature`/`top_p`/`max_tokens` là où ils restent exacts : les références à l’encodage des jetons, les listes de disponibilité du catalogue de modèles et les modèles vocaux de la leçon 02
- **. / Les exemples Mistral de la leçon 20.** et Meta de la leçon 21 `temperature`/`top_p`/`max_tokens` conservent
  les modèles Mistral (`06` `recipe-app` et Llama, qui prennent en charge ces paramètres. `06` `.dib` — Actualisation et modernisation du contenu `MaxOutputTokenCount`
  Une vaste mise à jour pour maintenir le programme de formation à jour en 2026 : API modernes, noms de produits et)noms de modèles actuels, consignes actualisées sur les fournisseurs et nouveaux outils pour améliorer l’expérience des développeurs. `06` `js-githubmodels` Ajout
  d’une section Microsoft Agent Framework dans la leçon `.dib` sur les agents de chat individuels, les `Azure.AI.Inference` outils,
  les appels de fonctions, Azure OpenAI, `Temperature` Microsoft Foundry,
- la configuration et l’orchestration de flux de travail multi-agents. `gpt-4o-mini` / `gpt-5-mini` Foundry Local `tiktoken` documenté comme fournisseur hors ligne
  et sur appareil (`gpt-4o-transcribe`).
- aux côtés d’Ollama (dans) et la leçon (.) Flux de travail d’intégration continue `temperature`/`max_tokens` — Ruff + Black
  appliqués au module maintenu/et recommandés pour le reste du programme de formation, avec une vérification ESLint recommandée et une tâche pytest.

## [2026-07-06] — Analyse CodeQL

Python + JavaScript,
TypeScript

### et analyse des dépendances sur les demandes de tirage.

- **Suite de tests** sous `17-ai-agents` — 41 tests pytest couvrant le module d’utilitaires partagé.
  Compétence de migration de l’API Azure OpenAI → Responses API/sous (utilisée pour guider la migration de l’API.) Modifications
  API Chat Completions → API Responses (`SequentialBuilder` / `ConcurrentBuilder`).
- **dans tous les exemples de chat Python et TypeScript** , notamment dans les leçons 04, 06, 07, 11, / 15 et 18, ainsi que dans leurs fichiers README. (—) —
  `00-course-setup/03-providers.md` — `19-slm`.
- **—**:
  - `.github/workflows/code-quality.yml` — (— `shared/`
    —)—
  - `.github/workflows/security.yml` — (—/—) —
    —
- **—** — `tests/` —
- **—** —
  `.github/skills/azure-openai-to-responses/` —

### —

- **—** —
  (`client.responses.create(...)` → `response.output_text`)—
  —
- **GitHub Models → Microsoft Foundry Models** dans le texte, les liens et les exemples. GitHub Models
  sera retiré à la fin juillet 2026 ; les exemples pointent désormais vers le catalogue de modèles Microsoft Foundry et utilisent
  les `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` variables d’environnement.
- **`.env.copy`, `AGENTS.md`, et la documentation des fournisseurs** a été mise à jour pour tenir compte du fait qu’Azure OpenAI fait désormais partie
  de Microsoft Foundry, et que la version d’API par défaut a été mise à niveau vers `2024-10-21`.
- **Exemples TypeScript** (leçons 06, 07, 08, 11) ont été migrés depuis le SDK `@azure/openai`
  bêta vers le package `openai` package (les applications de chat utilisent l’API Responses ; l’application de recherche utilise le client
  d’embeddings).
- **.Notebooks .NET** (`dotnet/*.dib`) ont été standardisés sur `Azure.AI.OpenAI` **2.1.0**: les leçons 06 et 07
  utilisent l’API `ChatClient` API, la leçon 08 utilise `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), et
  la leçon 09 utilise `ImageClient` (`GenerateImage`) avec `gpt-image-1`, en remplacement de l’ancien
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernisation des noms de produits**: "Azure AI Studio » / « Azure AI Foundry » → **Microsoft Foundry**
  (les leçons 14, 16, 17) et « Bing » → **Microsoft Copilot** (la leçon 12), lorsque ces noms désignaient les produits
  actuels.
- **DevContainer** (`.devcontainer/`) inclut désormais Pylance, Black, Ruff, ESLint, Prettier et Copilot
  extensions, active le formatage à l’enregistrement et installe `ruff`, `black`, `mypy`, et `pytest` afin que les vérifications d’intégration continue
  puissent être reproduites localement.
- **Génération d’images** (la leçon 09) recommande `gpt-image-1` pour Azure (le catalogue Azure a supprimé
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** mis à jour pour refléter le travail effectué (migration de l’API, intégration continue,
  DevContainer, tests) et informations actuelles (les traductions sont produites automatiquement par Azure Co-op Translator ; l’API Assistants est remplacée par l’API Responses
  l’API Assistants est remplacée par l’API Responses).

### Correctifs

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` renvoie désormais une
  chaîne vide pour une entrée ne contenant que des espaces, au lieu de générer une erreur « trop courte » (conforme au
  `None` cas). Ce problème a été détecté et couvert par la nouvelle suite de tests.
- **Exemples d’images de la leçon 09** — corrections de véritables bogues : `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  et une variable qui masquait le `openai` module.
- **Notebook RAG de la leçon 15** — configuration du client réparée, remplacement de l’élément supprimé `DataFrame.append`
  par `pd.concat`, et modernisation de l’utilisation de l’ancien SDK.
- Noms de modèles obsolètes / noms de modèles retirés (`gpt-3.5-turbo`, `gpt-35-turbo`) remplacés par `gpt-4o-mini`
  dans les exemples actifs ; les sorties historiques de réglage fin de la leçon 18 ont été conservées et annotées
  au lieu d’être réécrites.

### Obsolète / Notes

- **Exemples Microsoft Foundry Models** qui utilisent le SDK `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — le `githubmodels-*` et les `js-githubmodels` exemples et les leçons 19, 20,
  et 21 — restent sur l’API Model Inference, qui ne **prend pas en charge** l’API Responses. Ils sont
  volontairement conservés avec ce SDK.
- `AzureOpenAI()` est volontairement conservé lorsqu’il reste approprié (les embeddings et la génération d’images),
  car ces flux de travail ne font pas partie de la migration vers l’API Responses.
- `text-embedding-ada-002` les références sont conservées lorsqu’un index d’embeddings précalculé en dépend.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->