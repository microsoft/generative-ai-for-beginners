# Journal des modifications

Tous les changements notables apportés au programme Generative AI for Beginners sont documentés dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Comme il s'agit d'un
programme d'apprentissage plutôt que d'un package logiciel versionné, les entrées sont regroupées par date.

## [2026-12-04] — Mise à jour du développement de l'agent de la Leçon 17

### Modifié

- Le Microsoft Agent Framework est devenu le framework principal de la Leçon 17, remplaçant les tutoriels hérités
  sur l'exécuteur et les projets de recherche par Foundry Models, la gestion du cycle de vie des agents,
  les permissions d'outils, l'observabilité et un workflow de démarrage éducatif.
- Ajout d'échantillons Python 3.11+ épinglés et d'un équivalent .NET utilisant Entra ID, des outils typés
  et des sessions persistantes ; mise à jour des conseils d'installation partagée et du texte alternatif des images.
- Signalement des traductions générées et des métadonnées d'images pour la régénération du workflow ;
  les fichiers traduits restent inchangés.

## [2026-11-03] — Migration depuis le SDK Azure AI Inference retiré

### Changé

- Le SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) a été
  [retiré le 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Les exemples Microsoft Foundry Models dans les leçons 04, 06, 07, 08, 11, et 21 (`githubmodels-*` et
  `js-githubmodels`) utilisent maintenant le SDK stable `openai` via le endpoint Foundry `/openai/v1/` :
  `client.responses.create()` pour `gpt-5-mini`, et `client.chat.completions.create()` pour les
  démonstrations Llama `temperature` et les modèles Llama de la leçon 21. L’exemple d’appel d’outil JS de la leçon 11 utilise désormais
  les items de l’API Responses `function_call` / `function_call_output`.
- `AZURE_INFERENCE_ENDPOINT` est désormais l’URL de base des ressources Foundry
  (`https://<resource-name>.services.ai.azure.com`, sans suffixe `/models`); les exemples ajoutent `/openai/v1/`.
- Suppression de `azure-ai-inference` depuis `requirements.txt`, `pyproject.toml` et le conteneur de développement,
  ainsi que de `@azure-rest/ai-inference` / `@azure/core-auth` depuis les fichiers racine et
  `js-githubmodels` `package.json`. Le minimum de la version Python `openai` a été relevé à `>=1.66.0` (API Responses).

## [2026-07-16] — Validation du contenu + Ressources d’images de la leçon 09

### Changé

- **Leçon 10 (applications IA low-code) :** mise à jour de deux liens `docs.microsoft.com/powerapps/...` Dataverse retirés
  vers les `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro` actuels
  (vérifiés en direct).
- **Leçon 17 (agents IA) :** modernisation d’un exemple de modèle obsolète (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) et d’un nom de déploiement temporaire dans l’exemple du Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Racine `README.md` :** ajout de l’ID de suivi `?WT.mc_id=academic-105485-koreyst` manquant au
  lien *Microsoft for Startups*.
- **Images des actifs de la leçon 09** régénérées avec le modèle `gpt-image` : `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, et
  `images/startup.png` (la paire avant/après de l’exemple d’édition a été produite via un vrai
  appel `client.images.edit` avec un masque généré).

### Validé

- Audit des README pour les leçons 01, 03, 05, 12, 14 et 16 — tous actuels (noms et liens Microsoft Foundry corrects) ; aucun changement requis.
  dénomination et liens) ; aucun changement requis.
- Exécution d'une validation complète de markdown sur les 41 fichiers markdown du dépôt (traductions exclues) pour
  chemins de documentation obsolètes, `/en-us/` locales Microsoft, noms de produit/modèle dépassés, identifiants de suivi manquants,
  et liens/images relatifs cassés. Le seul écart détecté était l'identifiant de suivi *Microsoft for Startups* ;
  tous les autres avertissements ont été confirmés comme des faux positifs (liens de traduction auto-générés,
  espaces réservés mis en commentaire, et URLs structurelles tierces `/en/`).

## [2026-07-15] — Leçon 09 (Applications Image) Réécriture pour les modèles d'images GPT

### Changé

- **Réécriture de la leçon 09 "Création d'applications de génération d'images"** autour de l'actuel **`gpt-image`**
  famille de modèles (par défaut **`gpt-image-2`** ; `gpt-image-1.5` / `gpt-image-1-mini` également GA), remplaçant le
  contenu hérité de DALL·E 2/3. Corrections clés :
  - les modèles `gpt-image` renvoient l'image sous forme **base64 (`b64_json`)**, pas une URL. Mise à jour de tous les exemples pour
    `base64.b64decode(...)` au lieu de télécharger un `url` avec `requests`.
  - La version de l'API image a été portée à `2025-04-01-preview`.
  - Remplacement de la section « température » fabriquée (les modèles d'images ne prennent pas `temperature`) et du
    contenu des **variations** d'image spécifique à DALL·E-2 par une section **édition d'image** (masquage/inpainting).
  - Mise à jour des `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, à la fois
    des carnets d'exercices (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), et du carnet .NET `.dib`.

### Supprimé

- Suppression des exemples obsolètes `python/aoai-app-variation.py` et `python/oai-app-variation.py`
  (`images.create_variation` est uniquement pour DALL·E-2 et non pris en charge par `gpt-image`).
- Suppression de 4 ressources d'images orphelines liées à la section supprimée de comparaison de température
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Suppression de la dépendance inutile `requests` des exemples Python et des exigences de la leçon.

### Validé

- Exécution complète de `aoai-app.py` contre un modèle `gpt-image-1.5` déployé et confirmation que le flux de décodage/enregistrement base64
  produit un PNG. Carnets confirmés comme JSON valide.

## [2026-07-14] — Mise à jour du modèle par défaut + Orientation du modèle de raisonnement

### Changé

- **Modèle de chat par défaut `gpt-4o-mini` → `gpt-5-mini`** dans tous les exemples exécutables,
  la documentation, et la configuration du cursus. Ceci est motivé par le statut du cycle de vie des modèles : sur Microsoft Foundry,
  `gpt-4o-mini` (retrait 2026-10-01) et toute la famille `gpt-4.1` (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, retrait 2026-10-14) sont **en fin de vie**, tandis que la **famille GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) est généralement disponible** (retrait 2027-02-06). Mise à jour :
  - `.env.copy`, `00-course-setup/03-providers.md` (déploiement recommandé et commandes `az cognitiveservices`
    de déploiement), ainsi que les README pour les leçons 04, 06, 07 et 15.
  - Exemples Python dans la leçon 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) et scripts de la leçon 08.
  - Exemples TypeScript / JavaScript dans les leçons 06, 07, et 11, et les carnets .NET `.dib` pour
    les leçons 06 et 07.
  - Carnets d'exercices dans les leçons 04, 06, 07, et 11 (cellules de code), plus `shared/python/api_utils.py`
    exemples de docstring.
- **Conseils pour les paramètres des modèles de raisonnement (nouveau).** `gpt-5-mini` est un modèle de *raisonnement* : il ne prend **pas**
  en charge `temperature`/`top_p`, et utilise `max_completion_tokens` (chat completions) /
  `max_output_tokens` (API Réponses) au lieu de `max_tokens`. En conséquence :
  - Suppression de `temperature`/`top_p`/`max_tokens` des exemples qui utilisent désormais par défaut `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, leçon 15 RAG README).
  - Ajout d'une note **"Les modèles de raisonnement n'utilisent pas `temperature`"** à la leçon 06, expliquant que
    les modèles de raisonnement sont pilotés par **l'ingénierie des prompts + contrôles de raisonnement** plutôt que
    par des réglages d'échantillonnage, tandis que `temperature`/`top_p` restent valides sur les modèles non-raisonnement
    (GPT-4.x, Mistral, Llama, Phi, modèles ouverts).
- **`gpt-5-mini` n'est pas utilisé pour le tutoriel de fine-tuning (leçon 18).** GPT-5 prend uniquement en charge
  le fine-tuning par renforcement (RFT) ; le tutoriel de fine-tuning supervisé (SFT) de la leçon 18 conserve
  `gpt-4.1-mini`, qui prend en charge SFT/DPO.
- **Les démonstrations de température utilisent un modèle Llama.** Pour continuer à enseigner `temperature` (que les modèles de raisonnement
  rejettent), un modèle `Llama-3.3-70B-Instruct` est utilisé via le point de terminaison Foundry Models. Ajout d'une nouvelle
  variable `AZURE_INFERENCE_CHAT_MODEL` à `.env.copy` ; les notebooks `githubmodels` des leçons 04/06 et
  l'exemple `06` `js-githubmodels` la lisent (retombant sur `Llama-3.3-70B-Instruct`) et conservent leurs
  démonstrations `temperature`/`top_p`/`max_tokens`.
- **Exemples JS / .NET mis à jour pour GPT-5.** Suppression de `temperature`/`top_p`/`max_tokens` des
  exemples GPT-5 (`06` `recipe-app` TypeScript, `06` `.dib` .NET - qui active aussi `MaxOutputTokenCount`
  pour que la sortie de raisonnement ne soit pas tronquée). L'exemple `06` `js-githubmodels` utilise désormais Llama pour conserver sa
  démonstration de température. La `.dib` note que `Azure.AI.Inference` + un modèle Llama est la voie à
  suivre pour démontrer `Temperature` en .NET.
- `gpt-4o-mini` / `gpt-5-mini` laissés en place là où ils restent exacts : références d'encodage de tokens `tiktoken`,
  listes de disponibilité des catalogues de modèles, et modèles vocaux de la leçon 02 (`gpt-4o-transcribe`).
- Les exemples des leçons 20 (Mistral) et 21 (Meta) conservent `temperature`/`max_tokens` car ils ciblent
  des modèles Mistral/Llama, qui prennent en charge ces paramètres.

## [2026-07-06] — Actualisation de la modernisation du contenu

Un rafraîchissement large pour maintenir le programme exact pour 2026 : API modernes, noms actuels des produits et
modèles, directives mises à jour pour les fournisseurs, et nouveaux outils pour l'expérience développeur.

### Ajouté

- section **Microsoft Agent Framework** dans la leçon `17-ai-agents` couvrant les agents de chat uniques,
  appels de fonctions outils, configuration Azure OpenAI (Microsoft Foundry) et orchestration
  des flux de travail multi-agents (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** documenté en tant que fournisseur hors ligne / sur appareil (aux côtés d'Ollama) dans
  `00-course-setup/03-providers.md` et la leçon `19-slm`.
- **Flux de travail d'intégration continue** :
  - `.github/workflows/code-quality.yml` — Ruff + Black (appliqués sur le module `shared/` maintenu,
    conseils sur le reste du programme), une passe ESLint conseillée, et un travail pytest.
  - `.github/workflows/security.yml` — Analyse CodeQL (Python + JavaScript/TypeScript) et
    revue des dépendances sur les pull requests.
- **Suite de tests** sous `tests/` — 41 tests pytest couvrant le module utilitaire partagé.
- **Compétence migration Azure OpenAI → Responses API** sous
  `.github/skills/azure-openai-to-responses/` utilisée pour guider la migration de l'API.

### Changé

- **API Chat Completions → API Responses** dans tous les exemples de chat Python et TypeScript
  (`client.responses.create(...)` → `response.output_text`), y compris les leçons 04, 06, 07, 11,
  15, et 18, ainsi que leurs READMEs.
- **GitHub Models → Microsoft Foundry Models** dans le texte, les liens et les exemples. GitHub Models
  sera retiré fin juillet 2026 ; les exemples pointent désormais vers le catalogue des modèles Microsoft Foundry et utilisent
  les variables d’environnement `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL`.
- **`.env.copy`, `AGENTS.md` et documentation du fournisseur** mis à jour pour refléter que Azure OpenAI fait désormais partie
  de Microsoft Foundry, et la version API par défaut a été mise à jour vers `2024-10-21`.
- **Exemples TypeScript** (leçons 06, 07, 08, 11) migrés depuis le SDK bêta obsolète `@azure/openai`
  vers le paquet `openai` (les applications de chat utilisent l’API Responses ; l’application de recherche utilise le
  client embeddings).
- **Carnets .NET** (`dotnet/*.dib`) standardisés sur `Azure.AI.OpenAI` **2.1.0** : les leçons 06 et 07
  utilisent l’API `ChatClient`, la leçon 08 utilise `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), et
  la leçon 09 utilise `ImageClient` (`GenerateImage`) avec `gpt-image-1`, remplaçant l’ancienne
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` de `1.0.0-beta.9`.
- **Modernisation des noms de produit** : "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (leçons 14, 16, 17) et "Bing" → **Microsoft Copilot** (leçon 12), là où ils faisaient référence aux
  produits actuels.
- **DevContainer** (`.devcontainer/`) inclut désormais les extensions Pylance, Black, Ruff, ESLint, Prettier et Copilot,
  active le formatage automatique à l’enregistrement, et installe `ruff`, `black`, `mypy` et `pytest` pour que les vérifications CI
  puissent être reproduites localement.
- **Génération d’images** (leçon 09) recommande `gpt-image-1` pour Azure (le catalogue Azure a supprimé
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** mis à jour pour refléter les travaux terminés (migration API, CI,
  DevContainer, tests) et les faits actuels (les traductions sont produites automatiquement par le
  Azure Co-op Translator ; l’API Assistants est remplacée par l’API Responses).

### Corrigé

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` renvoie désormais une
  chaîne vide pour une entrée ne contenant que des espaces blancs au lieu de déclencher une erreur « trop court » (cohérent avec le
  cas `None`). Détecté et couvert par la nouvelle suite de tests.
- **Exemples d’images de la leçon 09** — correction de bugs réels : `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  et une variable qui masquait le module `openai`.
- **Carnet RAG de la leçon 15** — réparation de la configuration cliente, remplacement de `DataFrame.append` supprimé
  par `pd.concat`, et modernisation de l’usage du SDK legacy.
- Noms de modèles obsolètes / retirés (`gpt-3.5-turbo`, `gpt-35-turbo`) remplacés par `gpt-4o-mini`
  dans les exemples actifs ; les résultats historiques de réglage fin en leçon 18 ont été conservés et annotés
  plutôt que réécrits.

### Obsolète / Notes

- **Exemples Microsoft Foundry Models** qui utilisent les `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — les exemples `githubmodels-*` et `js-githubmodels` ainsi que les leçons 19, 20,
  et 21 — restent sur l’API Model Inference, qui ne supporte **pas** l’API Responses. Ceux-ci sont
  intentionnellement laissés sur ce SDK.
- `AzureOpenAI()` est intentionnellement conservé là où approprié (embeddings et génération d’images),
  car ces workflows ne font pas partie de la migration de l’API Responses.
- Les références `text-embedding-ada-002` sont maintenues là où un index d’embedding pré-calculé en dépend.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->