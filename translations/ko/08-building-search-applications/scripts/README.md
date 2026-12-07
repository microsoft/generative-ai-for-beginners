# 전사 데이터 준비

전사 데이터 준비 스크립트는 YouTube 동영상의 트랜스크립트를 다운로드하고 OpenAI 임베딩 및 함수와 함께하는 의미 검색 샘플에서 사용할 수 있도록 준비합니다.

전사 데이터 준비 스크립트는 최신 버전의 Windows 11, macOS Ventura 및 Ubuntu 22.04(이상)에서 테스트되었습니다.

## 필요한 Azure OpenAI Service 리소스 만들기

> [!IMPORTANT]
> OpenAI와의 호환성을 보장하려면 Azure CLI를 최신 버전으로 업데이트하는 것이 좋습니다.
> [설명서](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst) 참조

1. 리소스 그룹 만들기

> [!NOTE]
> 이 지침에서는 미국 동부에 있는 "semantic-video-search"라는 리소스 그룹을 사용합니다.
> 리소스 그룹 이름은 변경할 수 있지만, 리소스 위치를 변경할 때는
> [모델 가용성 표](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst)를 확인하세요.

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service 리소스를 만듭니다.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. 이 애플리케이션에서 사용할 엔드포인트와 키를 가져옵니다.

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. 다음 모델을 배포합니다.
   - `text-embedding-3-small` 버전 `1`, 이름은 `text-embedding-3-small`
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

### Windows

변수를 `user` 환경 변수에 추가하는 것이 좋습니다.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### Linux 및 macOS

다음 export 문을 `~/.bashrc` 또는 `~/.zshrc` 파일에 추가하는 것이 좋습니다.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## 필요한 Python 라이브러리 설치

1. 아직 설치하지 않았다면 [git 클라이언트](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst)를 설치합니다.
1. `Terminal` 창에서 샘플을 원하는 리포지토리 폴더에 복제합니다.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. `data_prep` 폴더로 이동합니다.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Python 가상 환경을 만듭니다.

    Windows:

    ```powershell
    python -m venv .venv
    ```

    macOS 및 Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Python 가상 환경을 활성화합니다.

   Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS 및 Linux:

   ```bash
   source .venv/bin/activate
   ```

1. 필요한 라이브러리를 설치합니다.

   Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   macOS 및 Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## YouTube 전사 데이터 준비 스크립트 실행

### Windows

```powershell
.\transcripts_prepare.ps1
```

### macOS 및 Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->