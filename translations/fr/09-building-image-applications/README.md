# Création d'applications de génération d'images

[![Création d'applications de génération d'images](../../../translated_images/fr/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

Les LLM ne se limitent pas à la génération de texte. Vous pouvez également générer des images à partir de descriptions textuelles. Les images en tant que modalité sont utiles dans divers secteurs comme la MedTech, l’architecture, le tourisme, le développement de jeux, le marketing, et plus encore. Dans cette leçon, nous examinons les modèles **GPT Image** actuels et construisons une application de génération d’images.

## Introduction

La génération d’images vous permet de transformer une invite en langage naturel en une image. Dans cette leçon, nous utilisons la famille de modèles **`gpt-image`** d’OpenAI - la génération actuelle de modèles d’images disponibles sur **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** et la plateforme OpenAI. Ces modèles remplacent les anciens modèles DALL·E (DALL·E 2/3 sont considérés comme hérités).

Tout au long de la leçon, nous utilisons une startup fictive, **Edu4All**, qui crée des outils d’apprentissage. L’équipe souhaite générer des illustrations pour les devoirs et les supports d’étude.

## Objectifs d'apprentissage

À la fin de cette leçon, vous serez capable de :

- Expliquer ce qu’est la génération d’images et dans quels cas elle est utile.
- Comprendre la famille de modèles `gpt-image` et en quoi elle diffère des modèles DALL·E hérités.
- Construire une application de génération d’images en Python (et TypeScript / .NET).
- Modifier des images et appliquer des garde-fous grâce à des métaprompts.

## Qu’est-ce que la génération d’images ?

Les modèles de génération d’images créent des images à partir d’une invite textuelle. Les modèles modernes comme `gpt-image` sont basés sur des techniques de transformateurs + diffusion : le modèle apprend la relation entre texte et images pendant l’entraînement, puis, donné une invite, il "dénoyaute" itérativement un bruit aléatoire pour produire une image correspondant à la description.

Deux familles bien connues de modèles d’images sont :

- **`gpt-image` (OpenAI)** - la génération actuelle, utilisée dans cette leçon. Elle prend en charge la génération texte-vers-image et l’édition d’images (inpainting avec masque).
- **Midjourney** - un modèle tiers populaire avec son propre service et un workflow basé sur Discord.

> Les anciens modèles d’images OpenAI - **DALL·E 2** et **DALL·E 3** - sont hérités. DALL·E 3 n’est plus disponible pour de nouveaux déploiements, et des fonctionnalités comme `create_variation` existaient uniquement dans DALL·E 2. Utilisez les modèles `gpt-image` pour les nouvelles applications.

### Quel modèle `gpt-image` devrais-je utiliser ?

**Revue du cycle de vie, 11 décembre 2026:** Les exemples Python et TypeScript utilisent désormais **`gpt-image-2.5-flare`**, avec les formats de requête de génération et de modification décrits ci-dessous. Flare est l’option d’image rapide pour un usage quotidien ; nous utilisons une qualité moyenne plutôt que le réglage maximal, plus coûteux. Cette migration supprime l’ `gpt-image-2` arrêt, mais elle ne **garantit pas l’absence de dépréciation jusqu’au 11 juin 2027**. Azure et OpenAI en direct ont des calendriers différents.

| Modèle | Remarques |
| --- | --- |
| **`gpt-image-2.5-flare`** | Nouveau choix d’exemple. Le calendrier général d’Azure indique la version `2026-09-09`, GA, avec un retrait prévu le 9 septembre 2027 ; la référence de son Images API indique le snapshot `2026-09-08`. Vérifiez la version de déploiement et le SKU exacts plutôt que de considérer ces dates comme interchangeables. Direct OpenAI utilise le snapshot `gpt-image-2.5-flare-2026-09-08`, sans arrêt annoncé dans le calendrier consulté ; cela ne constitue pas une garantie de six mois. |
| `gpt-image-2` | Choix d’exemple précédent. La version Azure `2026-04-21` est retirée le 21 octobre 2027. Direct OpenAI l’a déclarée obsolète et l’arrêtera le 10 février 2027. |
| `gpt-image-2.5-sunburst` | Une autre option Azure en disponibilité générale (GA) figure dans le calendrier. Elle n’est pas nécessaire pour cet exercice ; évaluez son coût et sa qualité avant de changer. |
| `gpt-image-1.5` | Le retrait Azure le 16 juin 2027 ne laisse que cinq jours après la date limite, et ne garantit pas l’absence de dépréciation. Direct OpenAI l’a arrêtée le 1er décembre 2026. |
| `gpt-image-1-mini` | Azure la retire le 7 avril 2027 ; Direct OpenAI l’a arrêtée le 1er décembre 2026. Ce n’est pas un remplacement adapté à cette période. |
| `gpt-image-1` | L’offre Azure en aperçu a été retirée le 28 octobre 2026. Ne la déployez pas. |

Azure documente Flare sur le point de terminaison v1 de [génération](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) et [de modification](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Les deux acceptent `1024x1024`, `quality="medium"` et `output_format="png"` et renvoient des données d’image en base64. N’envoyez pas l’ancien `response_format` paramètre. La [fiche de modèle OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) confirme la génération, la modification et l’inpainting pour l’instantané direct d’OpenAI.

Avant le provisionnement, procédez à l’ [examen du cycle de vie du fournisseur](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), notamment les dates d’obsolescence pour les nouveaux clients, la disponibilité régionale et le coût. Les formats d’API ont été vérifiés à l’aide de la documentation et de tests hors ligne, et non lors d’un déploiement d’image en direct.

**Le laboratoire en direct reste bloqué pendant cette période d’examen.** Aucune entrée Flare n’a été
renvoyée dans le catalogue régional de la ressource de test vérifiée, et aucun modèle d’image n’a été
déployé. La politique d’images de Direct OpenAI prévoit un préavis minimal de retrait de trois mois,
et non de six mois. Les instructions ci-dessous préservent l’exercice de génération et de
modification pour un déploiement approuvé séparément ; ni des octets PNG simulés
ni la génération de texte de Foundry Local ne valident ce laboratoire d’images.

> **Important :** les modèles `gpt-image` renvoient l’image générée en **base64** (`b64_json`), pas sous forme d’URL. Votre code décode la chaîne base64 en octets et la sauvegarde - il n’y a pas d’URL d’image à télécharger.

## Configuration

Vous pouvez exécuter les exemples avec **Azure OpenAI dans Microsoft Foundry** (les exemples `aoai-*`) ou la **plateforme OpenAI** (les exemples `oai-*`).

### 1. Créez et déployez un modèle

Pour Azure, sélectionnez un `gpt-image-2.5-flare` déploiement après avoir vérifié la version exacte, la région et le cycle de vie ci-dessus. Utilisez le [guide de création d’une ressource](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) si vous ne disposez pas déjà d’une ressource compatible. Pour OpenAI direct, confirmez que vous avez accès à `gpt-image-2.5-flare-2026-09-08`. Les requêtes d’image entraînent des frais ; le script OpenAI direct effectue une requête de génération et une requête de retouche.

### 2. Configurez votre fichier `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Retrouvez ces valeurs sur la **Déploiements** page de votre ressource dans le [portail Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Gardez le déploiement d’image distinct de `AZURE_OPENAI_DEPLOYMENT`, que les autres leçons utilisent pour le texte. Les scripts Azure autonomes et l’application TypeScript acceptent toujours l’ancienne variable comme solution de repli pour les configurations existantes utilisant uniquement des images.

Pour utiliser directement OpenAI, définissez `OPENAI_API_KEY`. Le script utilise par défaut l’instantané Flare daté ; définissez `OPENAI_IMAGE_MODEL` uniquement si vous choisissez intentionnellement un autre modèle d’image compatible dont le cycle de vie a été vérifié.

### 3. Installez les bibliothèques

Créez un fichier `requirements.txt` :

```text
python-dotenv
openai
pillow
```

Ensuite, créez et activez un environnement virtuel et installez :

```bash
python3 -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
```

## Construire l’application

Créez `app.py` avec le code suivant. Il génère une image et la sauvegarde en PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Exécutez-le avec `python app.py`. Vous obtiendrez un PNG sauvegardé dans `images/`.

> Chaque appel à `images.generate` produit une image différente pour la même invite - les modèles d’images ne prennent pas de paramètre `temperature` (ce contrôle est spécifique à la génération de texte). Pour obtenir de la diversité, appelez simplement l’API à nouveau ; pour réduire la diversité, rendez votre invite plus spécifique.

## Édition d’images

`gpt-image` les modèles peuvent **modifier** une image existante : fournissez l’image, éventuellement un **masque** (qui indique la zone à modifier), et une invite décrivant la modification. Comme pour la génération, les modifications sont renvoyées au format base64. Un masque doit être un PNG de moins de 4 Mo, avoir les mêmes dimensions que l’image d’entrée et utiliser des pixels transparents pour la zone à modifier.

Exécutez cet exemple depuis le répertoire de la leçon pour utiliser l’image du salon et le masque correspondant dans `images/`. Il utilise le même client et le même déploiement que l’exemple de génération. Utilisez `images.edit`, et non l’ancien DALL-E `images.create_variation` opération.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/fr/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/fr/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/fr/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Fixer des limites avec des métaprompts

Une fois que vous pouvez générer des images, vous avez besoin de garde-fous pour que votre application ne produise pas de contenu dangereux ou non conforme à la marque. Un **métaprompt** est un texte que vous préfixez à l’invite utilisateur pour restreindre la sortie du modèle.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# passer `prompt` à client.images.generate(...)
```

Chaque image est désormais générée dans les limites fixées par le métaprompt. Combinez cela avec les filtres de contenu intégrés dans Microsoft Foundry pour une défense en profondeur.

## Devoir - aidons les étudiants

Les étudiants d’Edu4All ont besoin d’images pour leurs évaluations. Construisez une application qui génère des images de **monuments** (les monuments choisis restent à votre discrétion) placés dans des contextes différents et créatifs - par exemple, un monument célèbre au coucher du soleil avec un enfant qui regarde.

Essayez par vous-même, puis comparez avec les solutions de référence :

- **Python (Azure) solution:** Comparez votre travail à [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) application:** Découvrez l’exemple complet de génération dans [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) application:** Consultez l’exemple direct OpenAI dans [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) application:** Explorez [le projet de génération d’images](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) bloc-notes:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) conserve son ancien chemin SDK. Le contrat de requête Flare et son environnement d’exécution doivent encore être validés ; utilisez l’exemple v1 Python ou TypeScript pour cette migration.

Pour vous entraîner avec un accompagnement, parcourez les notebooks dans [le dossier Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` pour Azure ou `oai-assignment.ipynb` pour OpenAI.

## Excellent travail ! Continuez votre apprentissage

Après avoir terminé cette leçon, consultez notre [collection d’apprentissage en IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour continuer à approfondir vos connaissances en IA générative !

Rendez-vous à la leçon 10 pour continuer à apprendre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->