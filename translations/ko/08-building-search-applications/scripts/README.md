# 전사 데이터 준비

전사 데이터 준비 스크립트는 YouTube 동영상의 전사 내용을 다운로드하고, OpenAI 임베딩 및 함수를 사용한 시맨틱 검색 샘플에 사용할 수 있도록 준비합니다.

전사 데이터 준비 스크립트는 최신 버전의 Windows 11, macOS Ventura 및 Ubuntu 22.04 (이상에서 테스트되었습니다).

## 필요한 Azure OpenAI Service 리소스 만들기

> [!IMPORTANT]
> OpenAI와의 호환성을 보장하려면 Azure CLI를 최신 버전으로 업데이트하는 것이 좋습니다
> 참조 [설명서](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. 리소스 그룹 만들기

> [!NOTE]
> 이 안내에서는 미국 동부에 있는 "semantic-video-search"라는 리소스 그룹을 사용합니다.
> 리소스 그룹 이름은 변경할 수 있지만 리소스 위치를 변경하는 경우 
> 다음을 확인하세요 [모델 가용성 표](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service 리소스를 만듭니다.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. 이 애플리케이션에서 사용할 엔드포인트와 키를 가져옵니다

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. 다음 모델을 배포합니다:
   - `text-embedding-3-small` 버전 `1`이라는 이름의 `text-embedding-3-small`
   - `gpt-5-mini` 이름은 `gpt-5-mini`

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

## 필수 소프트웨어

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) 이상

## 환경 변수

YouTube 전사 데이터 준비 스크립트를 실행하려면 다음 환경 변수가 필요합니다.

### Windows에서

변수를 다음에 추가하는 것을 권장합니다 `user` 환경 변수.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` 용 [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux 및 macOS에서

다음 export 명령을 다음에 추가하는 것을 권장합니다 `~/.bashrc` 또는 `~/.zshrc` 파일.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## 필요한 Python 라이브러리 설치

데이터 준비 스크립트는 이 리포지토리에 포함되어 있으므로 별도의 샘플 리포지토리를 복제할 필요가 없습니다. 리포지토리 루트에서 scripts 폴더로 이동한 다음 가상 환경을 만듭니다.

Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS 및 Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube 전사 데이터 준비 스크립트 실행

사용 중인 운영 체제에 맞는 명령을 다음 폴더에서 실행합니다 `08-building-search-applications/scripts` 폴더. 스크립트는 YouTube Data API와 Azure OpenAI를 호출하며, 이에 따라 요금이 부과될 수 있습니다.

### Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS 및 Linux

```bash
./prepare_transcripts_ai_show.sh
```

3분 검색 인덱스는 다음 위치에 기록됩니다 `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->