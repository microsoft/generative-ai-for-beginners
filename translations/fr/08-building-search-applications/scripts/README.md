# Préparation des données de transcription

Les scripts de préparation des données de transcription téléchargent les transcriptions de vidéos YouTube et les préparent pour les utiliser avec l’exemple Semantic Search with OpenAI Embeddings and Functions.

Les scripts de préparation des données de transcription ont été testés sur les dernières versions de Windows 11, macOS Ventura et Ubuntu 22.04 (et versions ultérieures).

## Créer les ressources Azure OpenAI Service requises

> [!IMPORTANT]
> Nous vous recommandons de mettre à jour Azure CLI vers la dernière version afin de garantir la compatibilité avec OpenAI
> Consultez la [documentation](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Créer un groupe de ressources

> [!NOTE]
> Pour ces instructions, nous utilisons le groupe de ressources nommé « semantic-video-search » dans la région USA Est.
> Vous pouvez modifier le nom du groupe de ressources, mais si vous changez l’emplacement des ressources, 
> consultez le [tableau de disponibilité des modèles](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Créer une ressource Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Récupérer le point de terminaison et les clés à utiliser dans cette application

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Déployez les modèles suivants :
   - `text-embedding-3-small` version `1`, nommé `text-embedding-3-small`
   - `gpt-6-luna` version `2026-09-22`, nommé `gpt-6-luna`; consultez d’abord la [revue du cycle de vie du fournisseur](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) et la disponibilité régionale

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## Logiciels requis

- [Python 3.12 ou version ultérieure](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 est recommandé pour un nouvel environnement.

## Variables d’environnement

Les variables d’environnement suivantes sont nécessaires pour exécuter les scripts de préparation des données de transcription YouTube.

### Sous Windows

Il est recommandé d’ajouter les variables à vos `user` variables d’environnement.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` pour [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Sous Linux et macOS

Il est recommandé d’ajouter les exportations suivantes à votre `~/.bashrc` ou `~/.zshrc` fichier.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Installer les bibliothèques Python requises

Les scripts de préparation des données sont inclus dans ce dépôt ; vous n’avez pas besoin de cloner un dépôt d’exemple distinct. Depuis la racine du dépôt, accédez au dossier des scripts et créez un environnement virtuel.

Sous Windows :

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sous macOS et Linux :

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Exécuter les scripts de préparation des données de transcription YouTube

Exécutez la commande correspondant à votre système d’exploitation depuis le `08-building-search-applications/scripts` dossier. Les scripts appellent l’API YouTube Data et Azure OpenAI, ce qui peut entraîner des frais.

### Sous Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Sous macOS et Linux

```bash
./prepare_transcripts_ai_show.sh
```

L’index de recherche de trois minutes est écrit dans `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->