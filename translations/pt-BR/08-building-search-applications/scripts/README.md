# Preparação dos dados de transcrição

Os scripts de preparação dos dados de transcrição baixam transcrições de vídeos do YouTube e as preparam para uso com o exemplo de Pesquisa Semântica com Embeddings e Funções da OpenAI.

Os scripts de preparação dos dados de transcrição foram testados nas versões mais recentes do Windows 11, macOS Ventura e Ubuntu 22.04 (e posteriores).

## Criar os recursos necessários do Azure OpenAI Service

> [!IMPORTANT]
> Recomendamos atualizar a CLI do Azure para a versão mais recente para garantir a compatibilidade com a OpenAI
> Consulte a [documentação](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Crie um grupo de recursos

> [!NOTE]
> Nestas instruções, usamos o grupo de recursos chamado "semantic-video-search" na região Leste dos EUA.
> Você pode alterar o nome do grupo de recursos, mas, ao alterar a localização dos recursos, 
> consulte a [tabela de disponibilidade de modelos](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Crie um recurso do Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Obtenha o endpoint e as chaves para usar neste aplicativo

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Implante os seguintes modelos:
   - `text-embedding-3-small` versão `1`, chamado `text-embedding-3-small`
   - `gpt-6-luna` versão `2026-09-22`, chamado `gpt-6-luna`; verifique primeiro a [revisão do ciclo de vida do provedor](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) e a disponibilidade regional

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

## Software necessário

- [Python 3.12 ou posterior](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); recomenda-se o Python 3.14.11 para um ambiente novo.

## Variáveis de ambiente

As seguintes variáveis de ambiente são necessárias para executar os scripts de preparação dos dados de transcrição do YouTube.

### No Windows

Recomendamos adicionar as variáveis às `user` variáveis de ambiente.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` para [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### No Linux e macOS

Recomendamos adicionar as seguintes exportações ao `~/.bashrc` ou `~/.zshrc` arquivo.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instalar as bibliotecas Python necessárias

Os scripts de preparação de dados estão incluídos neste repositório; não é necessário clonar um repositório de exemplo separado. Na raiz do repositório, acesse a pasta scripts e crie um ambiente virtual.

No Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS e Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Executar os scripts de preparação dos dados de transcrição do YouTube

Execute o comando correspondente ao seu sistema operacional na pasta `08-building-search-applications/scripts` . Os scripts chamam a API de Dados do YouTube e o Azure OpenAI, o que pode gerar cobranças.

### No Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### No macOS e Linux

```bash
./prepare_transcripts_ai_show.sh
```

O índice de pesquisa de três minutos é gravado em `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->