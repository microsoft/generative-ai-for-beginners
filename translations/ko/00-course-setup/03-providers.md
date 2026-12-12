# LLM 공급자 선택 및 구성 🔑

과제도 <strong>설정하여</strong> 하나 이상의 대규모 언어 모델 (LLM) 배포를 지원되는 서비스 공급자(예: OpenAI, Azure 또는 Hugging Face)를 통해 사용할 수 있습니다. 이러한 공급자는 _호스팅된 엔드포인트_ (API) 를 제공하며, 적절한 자격 증명 (API 키 또는 토큰)을 사용해 프로그래밍 방식으로 액세스할 수 있습니다. 이 과정에서는 다음 공급자를 다룹니다:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 핵심 GPT 시리즈를 포함한 다양한 모델을 제공합니다.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 엔터프라이즈용 기능에 중점을 둔 OpenAI 모델을 제공합니다
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) OpenAI, Meta, Mistral, Cohere, Microsoft 등의 모델을 제공하며, 엔드포인트에서 지원하는 경우 Microsoft Entra ID 또는 리소스 API 키로 인증합니다
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 오픈 소스 모델 및 추론 서버를 제공합니다
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 또는 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 클라우드 구독 없이 기기에서 완전히 오프라인으로 모델을 실행하고 싶은 경우에 사용할 수 있습니다

**이 실습에는 본인의 계정을 사용해야 합니다**. 과제는 선택 사항이므로 관심사에 따라 공급자 하나, 전부 또는 아무것도 설정하지 않아도 됩니다. 가입에 관한 몇 가지 안내는 다음과 같습니다:

| 가입 | 비용 | API 키 | 플레이그라운드 | 설명 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [요금](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [프로젝트 기반](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [노코드, 웹](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 다양한 모델 이용 가능 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [요금](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 빠른 시작](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 빠른 시작](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [사전에 액세스를 신청해야 함](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [요금](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [프로젝트 설정](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 플레이그라운드](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure 구독 필요; 모델/도구 요금, 체험판 자격 및 할당량 확인 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [요금](https://huggingface.co/pricing) | [액세스 토큰](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat에서는 이용할 수 있는 모델이 제한적입니다](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 무료 (기기에서 실행) | 필요 없음 | [로컬 CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | 완전히 오프라인이며 OpenAI 호환 엔드포인트 제공 |
| | | | | |

아래 안내에 따라 _구성_ 하여 이 리포지토리를 여러 공급자와 함께 사용할 수 있도록 설정하세요. 특정 공급자가 필요한 과제는 파일 이름에 다음 태그 중 하나가 포함됩니다:

- `aoai` - Azure OpenAI 엔드포인트 및 키 필요
- `oai` - OpenAI 엔드포인트 및 키 필요
- `hf` - Hugging Face 토큰 필요
- `githubmodels` - 레거시 파일 이름 접두사; 마이그레이션된 이 샘플에는 Microsoft Foundry Models 엔드포인트와 키가 필요합니다

공급자를 하나, 전부 또는 아무것도 구성하지 않아도 됩니다. 관련 과제는 자격 증명이 없으면 오류가 발생할 뿐입니다.

## 만들기 `.env` 파일

위의 안내를 이미 읽고 관련 공급자에 가입했으며 필요한 인증 자격 증명을 받았다고 가정합니다 (API_KEY 또는 토큰)Azure OpenAI의 경우, 유효한 Azure OpenAI Service 배포도 있다고 가정합니다 (엔드포인트) 에 채팅 완성용 GPT 모델이 하나 이상 배포되어 있어야 합니다.

다음 단계는 **로컬 환경 변수** 를 다음과 같이 구성하는 것입니다:

1. 루트 폴더에서 다음 파일을 찾으세요 `.env.copy` 파일의 내용은 다음과 비슷해야 합니다:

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

2. 이 파일을 다음 경로로 복사하세요 `.env` 아래 명령을 사용합니다. 이 파일은 _gitignore에 등록되어_, 비밀 정보를 안전하게 보호합니다.

   ```bash
   cp .env.copy .env
   ```

3. 값을 입력하세요 (오른쪽의 자리 표시자를 바꾸세요 `=`) 다음 섹션의 설명을 참조하세요.

4. (옵션) GitHub Codespaces를 사용하는 경우 환경 변수를 다음 항목으로 저장할 수 있습니다 _Codespaces 비밀_ 이 리포지토리와 연결된 항목으로 설정할 수 있습니다. 이 경우 로컬 .env 파일을 설정할 필요가 없습니다. **단, 이 옵션은 GitHub Codespaces를 사용하는 경우에만 작동합니다.** 대신 Docker Desktop을 사용하는 경우에는 .env 파일을 설정해야 합니다.

## 채우기 `.env` 파일

변수 이름이 무엇을 나타내는지 간단히 살펴보겠습니다:

| 변수  | 설명  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 프로필에서 설정한 사용자 액세스 토큰입니다 |
| OPENAI_API_KEY | Azure가 아닌 OpenAI 엔드포인트에서 서비스를 사용하는 데 필요한 인증 키입니다 |
| AZURE_OPENAI_API_KEY | 해당 서비스를 사용하는 데 필요한 인증 키입니다 |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI 리소스의 배포된 엔드포인트입니다 |
| AZURE_OPENAI_DEPLOYMENT | 이것은 _텍스트 생성_ 모델 배포 엔드포인트입니다 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 이것은 _텍스트 임베딩_ 모델 배포 엔드포인트입니다 |
| AZURE_INFERENCE_ENDPOINT | Microsoft Foundry 리소스의 기본 엔드포인트입니다 (예: `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models에 사용됩니다. 샘플에서는 여기에 `/openai/v1/` 를 덧붙입니다 |
| AZURE_INFERENCE_CREDENTIAL | Microsoft Foundry 프로젝트의 API 키입니다 |
| | |

참고: 마지막 두 Azure OpenAI 변수는 다음의 기본 모델을 나타냅니다 (텍스트 생성) 및 벡터 검색 (임베딩) 각각에 해당합니다. 이 값을 설정하는 방법은 관련 과제에서 설명합니다.

## Azure OpenAI 구성: 포털에서 설정

> **참고:** Azure OpenAI Service는 이제 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)의 일부입니다. 리소스와 배포는 여전히 Azure Portal에 표시되지만, 일상적인 모델 관리는 (배포, 플레이그라운드, 모니터링) 이제 기존 독립 실행형 "Azure OpenAI Studio"가 아닌 Foundry 포털에서 이루어집니다.

Azure OpenAI 엔드포인트와 키 값은 다음에서 확인할 수 있습니다 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 이므로 여기서 시작하겠습니다.

1. 다음으로 이동하세요 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 클릭하세요 **키 및 엔드포인트** 사이드바에서 해당 옵션을 선택합니다 (왼쪽 메뉴에서).
1. 클릭하세요 **키 표시** 그러면 KEY 1, KEY 2, Endpoint가 표시됩니다.
1. KEY 1 값을 사용하세요 AZURE_OPENAI_API_KEY
1. Endpoint 값을 사용하세요 AZURE_OPENAI_ENDPOINT

다음으로, 배포한 특정 모델의 엔드포인트가 필요합니다.

1. 클릭하세요 **모델 배포** 사이드바에서 해당 옵션을 선택합니다 (왼쪽 메뉴에서) Azure OpenAI 리소스를 선택합니다.
1. 대상 페이지에서 클릭하세요 **Microsoft Foundry 포털로 이동** (또는 **배포 관리**, 리소스 유형에 따라 선택합니다)

그러면 Microsoft Foundry 포털로 이동하며, 아래 설명과 같이 나머지 값을 확인할 수 있습니다.

## Azure OpenAI 구성: Microsoft Foundry 포털에서 설정

1. 다음으로 이동하세요 [Microsoft Foundry 포털](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) <strong>리소스에서</strong> 위에서 설명한 방법을 참조하세요.
1. 클릭하세요 <strong>배포</strong> 탭 (왼쪽 사이드바에서) 현재 배포된 모델을 확인합니다.
1. 원하는 모델이 배포되어 있지 않다면 다음을 사용하세요 **모델 배포** 에서 모델을 배포합니다 [모델 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 다음이 필요합니다 _텍스트 생성_ 모델 - 다음 모델을 권장합니다: **gpt-5-mini**
1. 다음이 필요합니다 _텍스트 임베딩_ 모델 - 다음 모델을 권장합니다 **text-embedding-3-small**

이제 환경 변수를 다음과 같이 업데이트하세요 _배포 이름_ 사용되는 이름입니다. 이름을 직접 변경하지 않았다면 일반적으로 모델 이름과 같습니다. 예를 들어 다음과 같이 설정할 수 있습니다:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**작업을 마치면 .env 파일을 저장하는 것을 잊지 마세요**. 이제 파일을 닫고 노트북 실행 안내로 돌아가도 됩니다.

## OpenAI 구성: 프로필에서 설정

OpenAI API 키는 다음에서 찾을 수 있습니다 [OpenAI 계정](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)에 있습니다. 계정이 없다면 가입한 뒤 API 키를 만들 수 있습니다. 키를 받으면 이를 사용해 다음 항목을 설정할 수 있습니다 `OPENAI_API_KEY` 변수를 `.env` 파일에서 설정합니다.

## Hugging Face 구성: 프로필에서 설정

Hugging Face 토큰은 프로필의 다음 항목에서 찾을 수 있습니다 [액세스 토큰](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)입니다. 이를 공개적으로 게시하거나 공유하지 마세요. 대신 이 프로젝트용 새 토큰을 만든 다음 복사하여 다음 위치에 입력하세요 `.env` 파일의 다음 변수 `HUGGING_FACE_API_KEY` 에 입력합니다. _참고:_ 엄밀히 말해 API 키는 아니지만 인증에 사용되므로 일관성을 위해 같은 명명 규칙을 유지합니다.

## Microsoft Foundry Models 구성: 포털에서 설정

> **참고:** Microsoft Foundry Models는 여러 공급자의 모델 카탈로그를 제공합니다. 사용이 반드시 무료인 것은 아닙니다. 구독 요금, 모델 가격 및 할당량을 확인하세요. 기존 과정 샘플은 리소스의 `/openai/v1/` 엔드포인트를 통해 표준 OpenAI SDK를 사용합니다.

1. 다음으로 이동하세요 [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 에서 만들거나 (열기) Foundry 프로젝트를 엽니다.
1. 둘러보기 [모델 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 에서 모델을 배포합니다. 예를 들면 `gpt-5-mini`.
1. 프로젝트의 <strong>개요</strong> 페이지에서 다음을 복사합니다 <strong>엔드포인트</strong> 및 **API 키**.
1. 키 값을 사용하세요 `AZURE_INFERENCE_CREDENTIAL` 리소스의 기본 URL을 사용하세요 `AZURE_INFERENCE_ENDPOINT` 를 `.env` 파일에 입력하세요. 단, `https://<resource-name>.services.ai.azure.com`만 입력하고 `/models` 또는 `/api/projects/...` 접미사는 입력하지 마세요. 샘플에서는 여기에 `/openai/v1/` 를 덧붙여 `openai` SDK를 사용하므로 OpenAI 모델에서 같은 엔드포인트를 사용할 수 있습니다 (예: `gpt-5-mini`) 및 다른 카탈로그 모델 (예: `Llama-3.3-70B-Instruct`).

### 레슨 17: 키 없는 에이전트 설정

[레슨 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 에서는 다음을 사용합니다 **프로젝트
엔드포인트**, 위의 리소스 기본 URL이 아닙니다. Python 3.12 이상이 필요합니다 (또는 .NET 8
SDK)와 모델 배포, 그리고 다음 역할이 부여된 Entra ID가 필요합니다 **Foundry 사용자** 역할
(이전 명칭은 **Azure AI 사용자**) 이며
적절한 범위에 적용됩니다. 리소스/배포를 만들려면 추가 권한이 필요합니다.
다음을 참조하세요 [Foundry 리소스 빠른 시작](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

실행 `az login`하고 구독을 선택한 다음 레슨 17의 항목을 복사하세요
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 를 `.env` 해당 레슨 디렉터리에 입력합니다:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

과정 전체 환경에 Agent Framework를 추가하는 대신 레슨에 고정된 요구 사항을 설치하세요.
예제에서는 Python의 `AzureCliCredential` 및 .NET의
`DefaultAzureCredential` 를 사용합니다. 배포된 애플리케이션에서는 관리형
ID를 명시적으로 구성하세요. 모델 API 키나 GitHub 자격 증명은 필요하지 않습니다.

## 오프라인 / 로컬 공급자

클라우드 구독을 전혀 사용하고 싶지 않다면, 호환되는 오픈 모델을 기기에서 직접 실행할 수 있습니다:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - Microsoft의 온디바이스 런타임입니다. 가장 적합한 실행 공급자를 자동으로 선택합니다 (NPU, GPU 또는 CPU) 를 사용하며 OpenAI 호환 엔드포인트를 제공하므로, 변경을 최소화하여 이 과정의 대부분 샘플 코드를 재사용할 수 있습니다. 시작 방법은 다음을 참조하세요 [Foundry Local 설명서](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) 또는 다음을 사용해 설치하세요 `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - Llama, Phi, Mistral, Gemma와 같은 오픈 모델을 로컬에서 실행할 수 있는 인기 있는 대안입니다.

다음을 참조하세요 [레슨 19: SLM으로 빌드하기](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) 두 옵션을 사용한 실습 예제가 제공됩니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->