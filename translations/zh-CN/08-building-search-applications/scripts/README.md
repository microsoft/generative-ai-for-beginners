# 转录数据准备

转录数据准备脚本会下载 YouTube 视频字幕，并为 Semantic Search with OpenAI Embeddings and Functions 示例准备数据。

转录数据准备脚本已在最新版本的 Windows 11、macOS Ventura 和 Ubuntu 22.04 (及更高版本上进行测试).

## 创建所需的 Azure OpenAI Service 资源

> [!IMPORTANT]
> 我们建议将 Azure CLI 更新到最新版本，以确保与 OpenAI 兼容
> 请参阅 [文档](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. 创建资源组

> [!NOTE]
> 本说明使用的是位于美国东部的名为“semantic-video-search”的资源组。
> 你可以更改资源组的名称，但如果更改资源的位置， 
> 请查看 [模型可用性表](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. 创建 Azure OpenAI Service 资源。

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. 获取此应用程序所需的终结点和密钥

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. 部署以下模型：
   - `text-embedding-3-small` 版本 `1`，名称为 `text-embedding-3-small`
   - `gpt-5-mini` 名称为 `gpt-5-mini`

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
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## 所需软件

- [Python 3.12 或更高版本](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)；建议在新环境中使用 Python 3.14.11。

## 环境变量

运行 YouTube 转录数据准备脚本需要以下环境变量。

### 在 Windows 上

建议将变量添加到你的 `user` 环境变量中。
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` 对于 [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### 在 Linux 和 macOS 上

建议将以下导出命令添加到你的 `~/.bashrc` 或 `~/.zshrc` 文件中。

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## 安装所需的 Python 库

数据准备脚本已包含在此存储库中；无需克隆单独的示例存储库。从存储库根目录进入 scripts 文件夹并创建虚拟环境。

在 Windows 上：

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 和 Linux 上：

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 运行 YouTube 转录数据准备脚本

在 `08-building-search-applications/scripts` 文件夹中运行适用于你的操作系统的命令。这些脚本会调用 YouTube Data API 和 Azure OpenAI，可能会产生费用。

### 在 Windows 上

```powershell
.\prepare_transcripts_ai_show.ps1
```

### 在 macOS 和 Linux 上

```bash
./prepare_transcripts_ai_show.sh
```

三分钟搜索索引会写入到 `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->