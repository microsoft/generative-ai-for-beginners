# Preparazione dei dati di trascrizione

Gli script di preparazione dei dati di trascrizione scaricano le trascrizioni dei video di YouTube e le preparano per l'uso con l'esempio Semantic Search with OpenAI Embeddings and Functions.

Gli script di preparazione dei dati di trascrizione sono stati testati sulle versioni più recenti di Windows 11, macOS Ventura e Ubuntu 22.04 (e versioni successive).

## Creare le risorse necessarie di Azure OpenAI Service

> [!IMPORTANT]
> Ti consigliamo di aggiornare Azure CLI alla versione più recente per garantire la compatibilità con OpenAI
> Consulta la [documentazione](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Crea un gruppo di risorse

> [!NOTE]
> Per queste istruzioni usiamo il gruppo di risorse denominato "semantic-video-search" in East US.
> Puoi modificare il nome del gruppo di risorse, ma se cambi la località delle risorse, 
> consulta la [tabella di disponibilità dei modelli](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Crea una risorsa di Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Recupera l'endpoint e le chiavi da usare in questa applicazione

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Distribuisci i seguenti modelli:
   - `text-embedding-3-small` versione `1`, denominato `text-embedding-3-small`
   - `gpt-6-luna` versione `2026-09-22`, denominato `gpt-6-luna`; consulta prima la [revisione del ciclo di vita del provider](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) e la disponibilità regionale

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

## Software necessario

- [Python 3.12 o versioni successive](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); per un nuovo ambiente si consiglia Python 3.14.11.

## Variabili d'ambiente

Per eseguire gli script di preparazione dei dati di trascrizione di YouTube sono necessarie le seguenti variabili d'ambiente.

### Su Windows

Si consiglia di aggiungere le variabili alle `user` variabili d'ambiente.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` per [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Su Linux e macOS

Si consiglia di aggiungere le seguenti istruzioni export al proprio `~/.bashrc` o `~/.zshrc` file.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Installare le librerie Python necessarie

Gli script di preparazione dei dati sono inclusi in questo repository; non è necessario clonare un repository di esempio separato. Dalla radice del repository, accedi alla cartella degli script e crea un ambiente virtuale.

Su Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS e Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Eseguire gli script di preparazione dei dati di trascrizione di YouTube

Esegui il comando relativo al tuo sistema operativo dalla `08-building-search-applications/scripts` cartella. Gli script chiamano l'API di YouTube Data e Azure OpenAI, il cui utilizzo può comportare dei costi.

### Su Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Su macOS e Linux

```bash
./prepare_transcripts_ai_show.sh
```

L'indice di ricerca di tre minuti viene scritto in `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->