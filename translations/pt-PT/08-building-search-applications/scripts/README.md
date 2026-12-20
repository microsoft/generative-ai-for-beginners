# Preparação dos dados de transcrição

Os scripts de preparação dos dados de transcrição transferem transcrições de vídeos do YouTube e preparam-nas para utilização com o exemplo Semantic Search with OpenAI Embeddings and Functions.

Os scripts de preparação dos dados de transcrição foram testados nas versões mais recentes do Windows 11, macOS Ventura e Ubuntu 22.04 (e posteriores).

## Criar os recursos necessários do Azure OpenAI Service

> [!IMPORTANT]
> Sugerimos que atualize a CLI do Azure para a versão mais recente, para garantir a compatibilidade com o OpenAI
> Consulte [a documentação](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Criar um grupo de recursos

> [!NOTE]
> Para estas instruções, estamos a utilizar o grupo de recursos denominado "semantic-video-search" na região East US.
> Pode alterar o nome do grupo de recursos, mas, ao alterar a localização dos recursos, 
> consulte a [tabela de disponibilidade dos modelos](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Criar um recurso do Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Obter o ponto final e as chaves para utilização nesta aplicação

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Implementar os seguintes modelos:
   - `text-embedding-3-small` versão `1`, com o nome `text-embedding-3-small`
   - `gpt-6-luna` versão `2026-09-22`, com o nome `gpt-6-luna`; consulte a [análise do ciclo de vida do fornecedor](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) e a disponibilidade regional antes de avançar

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

- [Python 3.12 ou posterior](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); recomenda-se Python 3.14.11 para um novo ambiente.

## Variáveis de ambiente

As seguintes variáveis de ambiente são necessárias para executar os scripts de preparação dos dados de transcrição do YouTube.

### No Windows

Recomenda-se adicionar as variáveis às `user` variáveis de ambiente.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` para [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### No Linux e macOS

Recomenda-se adicionar os seguintes comandos export ao seu `~/.bashrc` ou `~/.zshrc` ficheiro.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instalar as bibliotecas Python necessárias

Os scripts de preparação de dados estão incluídos neste repositório; não é necessário clonar um repositório de exemplo separado. Na raiz do repositório, entre na pasta scripts e crie um ambiente virtual.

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

Execute o comando correspondente ao seu sistema operativo a partir da `08-building-search-applications/scripts` pasta. Os scripts chamam a API do YouTube Data e o Azure OpenAI, o que poderá implicar custos.

### No Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### No macOS e Linux

```bash
./prepare_transcripts_ai_show.sh
```

O índice de pesquisa de três minutos é escrito em `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->