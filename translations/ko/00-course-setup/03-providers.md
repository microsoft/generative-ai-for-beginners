# LLM 공급자 선택 및 구성 🔑

과제는 **필요에 따라** 하나 이상의 대규모 언어 모델 (LLM) 배포를 OpenAI, Azure 또는 Hugging Face와 같은 지원 서비스 공급자를 통해 사용하도록 설정할 수도 있습니다. 이러한 공급자는 _호스팅 엔드포인트_ (API) 를 제공하며, 적절한 자격 증명 (API 키 또는 토큰)으로 프로그래밍 방식으로 액세스할 수 있습니다. 이 과정에서는 다음 공급자를 다룹니다:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 핵심 GPT 시리즈를 비롯한 다양한 모델 제공.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 기업 환경에 중점을 둔 OpenAI 모델 제공
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft 등의 모델을 제공하며, 엔드포인트 지원 여부에 따라 Microsoft Entra ID 또는 리소스 API 키 인증 사용
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 오픈 소스 모델과 추론 서버 제공
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 또는 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 클라우드 구독 없이 자체 디바이스에서 모델을 완전히 오프라인으로 실행하려는 경우 사용

**이 실습에는 본인의 계정을 사용해야 합니다**. 과제는 선택 사항이므로 관심사에 따라 공급자를 하나, 전부 또는 하나도 설정하지 않을 수 있습니다. 가입 안내는 다음과 같습니다:

| 가입 | 비용 | API 키 | 플레이그라운드 | 참고 사항 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [가격](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [프로젝트 기반](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [코드 없이 웹에서 사용](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 여러 모델 사용 가능 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [가격](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 빠른 시작](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 빠른 시작](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [액세스를 위해 사전 신청 필요](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [가격](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [프로젝트 설정](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 플레이그라운드](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure 구독 필요; 모델/도구 요금, 체험 자격 및 할당량 확인 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [가격](https://huggingface.co/pricing) | [액세스 토큰](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat은 모델이 제한적임](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 무료 (자체 디바이스에서 실행) | 필요 없음 | [로컬 CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 완전 오프라인, OpenAI 호환 엔드포인트 |
| | | | | |

아래 지침에 따라 이 리포지토리를 여러 공급자와 함께 사용하도록 _구성_ 하세요. 특정 공급자가 필요한 과제의 파일 이름에는 다음 태그 중 하나가 포함됩니다:

- `aoai` - Azure OpenAI 엔드포인트와 키 필요
- `oai` - OpenAI 엔드포인트와 키 필요
- `hf` - Hugging Face 토큰 필요
- `githubmodels` - 이전 파일 이름 접두사; 마이그레이션된 이 샘플에는 Microsoft Foundry Models 엔드포인트와 키가 필요합니다

공급자를 하나, 전부 또는 하나도 구성하지 않을 수 있습니다. 자격 증명이 없으면 관련 과제에서 오류가 발생합니다.

## 다음 `.env` 파일 만들기

위 안내를 읽고 해당 공급자에 가입한 후 필요한 인증 자격 증명을 이미 받았다고 가정합니다 (API_KEY 또는 토큰). Azure OpenAI의 경우 채팅 완성을 위한 GPT 모델이 하나 이상 배포된 Azure OpenAI Service (엔드포인트) 를 유효하게 배포해 두었다고도 가정합니다.

다음 단계는 **로컬 환경 변수** 를 다음과 같이 구성하는 것입니다:

1. 루트 폴더에서 다음과 같은 내용이 포함된 `.env.copy` 파일을 찾습니다:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. 아래 명령을 사용하여 해당 파일을 `.env` 로 복사합니다. 이 파일은 _gitignore에 등록되어_, 비밀 정보를 안전하게 보호합니다.

   ```bash
   cp .env.copy .env
   ```

3. 다음 섹션의 설명에 따라 값을 입력합니다 (다음 항목의 오른쪽에 있는 자리 표시자를 바꿉니다 `=`) .

4. (선택 사항) GitHub Codespaces를 사용하는 경우 이 리포지토리와 연결된 환경 변수를 _Codespaces 비밀_ 로 저장할 수 있습니다. 이 경우 로컬 .env 파일을 설정할 필요가 없습니다. **다만 이 옵션은 GitHub Codespaces를 사용할 때만 작동합니다.** 대신 Docker Desktop을 사용하는 경우에는 .env 파일을 설정해야 합니다.

## 다음 `.env` 파일 채우기

변수 이름이 무엇을 나타내는지 간단히 살펴보겠습니다:

| 변수  | 설명  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 프로필에서 설정한 사용자 액세스 토큰입니다 |
| OPENAI_API_KEY | Azure가 아닌 OpenAI 엔드포인트에서 서비스를 사용하기 위한 인증 키입니다 |
| AZURE_OPENAI_API_KEY | 해당 서비스를 사용하기 위한 인증 키입니다 |
| AZURE_OPENAI_ENDPOINT | 배포된 Azure OpenAI 리소스의 엔드포인트입니다 |
| AZURE_OPENAI_DEPLOYMENT | 다음은 _텍스트 생성_ 모델 배포 엔드포인트입니다 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 다음은 _텍스트 임베딩_ 모델 배포 엔드포인트입니다 |
| AZURE_INFERENCE_ENDPOINT | Microsoft Foundry 리소스의 기본 엔드포인트입니다 (예: `https://<resource-name>.services.ai.azure.com`). Microsoft Foundry Models에 사용됩니다. 샘플은 여기에 `/openai/v1/` 를 추가합니다 |
| AZURE_INFERENCE_CREDENTIAL | Microsoft Foundry 프로젝트의 API 키입니다 |
| | |

참고: 마지막 두 Azure OpenAI 변수는 각각 채팅 완성 (텍스트 생성) 과 벡터 검색 (임베딩) 의 기본 모델을 나타냅니다. 설정 지침은 해당 과제에 나와 있습니다.

## Azure OpenAI 구성: 포털에서

> **참고:** Azure OpenAI Service는 이제 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)의 일부입니다. 리소스와 배포는 여전히 Azure Portal에 표시되지만, 일상적인 모델 관리 (배포, 플레이그라운드, 모니터링) 는 이전의 독립형 "Azure OpenAI Studio" 대신 Foundry 포털에서 이루어집니다.

Azure OpenAI 엔드포인트와 키 값은 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 에서 찾을 수 있으므로 거기서 시작하겠습니다.

1. 다음으로 이동합니다: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 사이드바 **Keys and Endpoint** 옵션을 클릭합니다 (왼쪽 메뉴).
1. 다음을 클릭합니다: **Show Keys** - KEY 1, KEY 2 및 Endpoint가 표시됩니다.
1. 다음에 KEY 1 값을 사용합니다: AZURE_OPENAI_API_KEY
1. 다음에 Endpoint 값을 사용합니다: AZURE_OPENAI_ENDPOINT

다음으로 배포한 특정 모델의 엔드포인트가 필요합니다.

1. Azure OpenAI 리소스의 사이드바 **Model deployments** 옵션을 클릭합니다 (왼쪽 메뉴) .
1. 이동한 페이지에서 다음을 클릭합니다: **Go to Microsoft Foundry portal** (또는 **Manage Deployments**, 리소스 유형에 따라 다름)

그러면 Microsoft Foundry 포털로 이동하며, 아래 설명에 따라 나머지 값을 찾을 수 있습니다.

## Azure OpenAI 구성: Microsoft Foundry 포털에서

1. 위에서 설명한 대로 [Microsoft Foundry 포털](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **로 리소스에서** 이동합니다.
1. 현재 배포된 모델을 보려면 **Deployments** 탭을 클릭합니다 (왼쪽 사이드바) .
1. 원하는 모델이 배포되어 있지 않다면 **Deploy model** 을 사용하여 다음에서 배포합니다: [모델 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 다음 모델이 필요합니다: _텍스트 생성_ 모델 - 권장 모델: **gpt-5-mini**
1. 다음 모델이 필요합니다: _텍스트 임베딩_ 모델 - 권장 모델: **text-embedding-3-small**

이제 사용된 _배포 이름_ 을 반영하도록 환경 변수를 업데이트합니다. 명시적으로 변경하지 않았다면 일반적으로 모델 이름과 같습니다. 예를 들면 다음과 같습니다:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**완료 후 .env 파일을 저장하는 것을 잊지 마세요**. 이제 파일을 닫고 노트북 실행 지침으로 돌아갈 수 있습니다.

## OpenAI 구성: 프로필에서

OpenAI API 키는 [OpenAI 계정](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)에서 찾을 수 있습니다. 계정이 없다면 가입하고 API 키를 만들 수 있습니다. 키를 받으면 이를 사용하여 `OPENAI_API_KEY` 변수를 다음 파일에서 채울 수 있습니다: `.env` .

## Hugging Face 구성: 프로필에서

Hugging Face 토큰은 프로필의 [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)에서 찾을 수 있습니다. 토큰을 공개적으로 게시하거나 공유하지 마세요. 대신 이 프로젝트에서 사용할 새 토큰을 만들어 다음 파일의 `.env` 파일에 있는 `HUGGING_FACE_API_KEY` 변수에 복사하세요. _참고:_ 엄밀히 말하면 API 키는 아니지만 인증에 사용되므로 일관성을 위해 이 명명 규칙을 유지합니다.

## Microsoft Foundry Models 구성: 포털에서

> **참고:** Microsoft Foundry Models는 여러 공급자의 모델 카탈로그를 제공합니다. 사용이 반드시 무료인 것은 아니므로 구독 청구, 모델 가격 및 할당량을 확인하세요. 기존 과정 샘플은 리소스의 `/openai/v1/` 엔드포인트를 통해 표준 OpenAI SDK를 사용합니다.

1. 다음으로 이동하여 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) Foundry 프로젝트를 만듭니다 (또는 엽니다) .
1. 다음을 살펴보고 [모델 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 모델을 배포합니다. 예를 들면 `gpt-5-mini`.
1. 프로젝트의 **Overview** 페이지에서 <strong>엔드포인트</strong> 와 **API 키를 복사합니다**.
1. 키 값을 다음에 사용하고 `AZURE_INFERENCE_CREDENTIAL` 리소스의 기본 URL을 다음에 사용합니다: `AZURE_INFERENCE_ENDPOINT` 파일에서 `.env` 다음만 사용합니다: `https://<resource-name>.services.ai.azure.com`. `/models` 또는 `/api/projects/...` 접미사를 붙이지 마세요. 샘플은 여기에 `/openai/v1/` 를 추가하고 다음을 사용합니다: `openai` SDK. 따라서 동일한 엔드포인트를 OpenAI 모델 (예: `gpt-5-mini`) 과 다른 카탈로그 모델 (예: `Llama-3.3-70B-Instruct`).

### 17과: 키 없는 에이전트 설정

[17과](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 에서는 **프로젝트
엔드포인트를 사용하며**, 위의 리소스 기본 URL은 사용하지 않습니다. Python 3.11 이상 (또는 .NET 8
SDK), 모델 배포 및 다음 역할이 있는 Entra ID가 필요합니다: **Foundry User** 역할
(이전 명칭: **Azure AI User**) . 역할은 다음 범위에 부여되어야 합니다:
적절한 범위. 리소스/배포를 만들려면 추가 권한이 필요합니다.
다음 지침을 따르세요: [Foundry 리소스 빠른 시작](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

다음을 실행하고 `az login`구독을 선택한 다음, 17과의
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 를 다음으로 복사합니다: `.env` 해당 과제 디렉터리에서:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Agent Framework를 추가하는 대신 해당 과제의 버전이 고정된 종속성을 설치하세요.
과정 전체 환경에는 추가하지 마세요. 예제는 다음을 사용합니다: `AzureCliCredential` 는 Python에서,
`DefaultAzureCredential` 는 .NET에서 사용합니다. 배포된 애플리케이션에는 관리 ID를
명시적으로 구성하세요. 모델 API 키나 GitHub 자격 증명은 필요하지 않습니다.

## 오프라인 / 로컬 공급자

클라우드 구독을 전혀 사용하고 싶지 않다면 호환되는 공개 모델을 자체 디바이스에서 직접 실행할 수 있습니다:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft의 디바이스 내 런타임입니다. 최적의 실행 공급자 (NPU, GPU 또는 CPU) 를 자동으로 선택하고 OpenAI 호환 엔드포인트를 제공하므로 이 과정의 대부분의 샘플 코드를 최소한의 변경으로 재사용할 수 있습니다. 시작하려면 다음을 참조하세요: [Foundry Local 문서](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 또는 다음 명령으로 설치하세요: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral, Gemma 등의 공개 모델을 로컬에서 실행하는 인기 있는 대안입니다.

두 옵션을 모두 사용하는 실습 예제는 [19과: SLM으로 구축하기](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) 를 참조하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->