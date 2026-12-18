[![AI 에이전트 강의 동영상 (2026년 12월 업데이트 전에 녹화됨)](../../../translated_images/ko/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# AI 에이전트 구축

## 소개

AI 에이전트는 언어 모델에 도구와 대화 상태를 결합합니다. 에이전트는 단순히
해야 할 일을 제안하는 데 그치지 않고, 사용 가능한 도구를 선택해 결과를 살펴본 다음
다음에 할 일을 결정할 수 있습니다. 개발자는 에이전트가 수행할 수 있는 작업을 결정합니다.

이 강의에서는 Microsoft 플랫폼의 상호 보완적인 세 가지 구성 요소를 다룹니다.

- **Microsoft Agent Framework**: Python 또는 .NET에서 에이전트를 작성하고 오케스트레이션합니다.
- **Foundry Agent Service**: 에이전트 정의, 대화 및 도구에 관리형 서비스를 사용합니다.
- **Microsoft Foundry Models**: 에이전트가 호출하는 모델을 검색하고 배포합니다.

원본 동영상은 이전 프레임워크를 소개합니다. 아래 예제를 따라
현재 구현을 살펴보세요. 제품 및 패키지 정보는 다음 날짜에 확인했습니다. **2026년 12월 4일**.

## 학습 목표

이 강의를 마치면 다음을 수행할 수 있습니다.

- 에이전트의 **LLM + 상태 + 도구** 정의를 설명합니다.
- 형식이 지정된 함수 도구와 Microsoft Entra ID 인증을 사용해 Agent Framework 에이전트를 빌드합니다.
- 대화 상태를 유지하고 여러 에이전트를 조정합니다.
- 직접 에이전트 애플리케이션을 실행할지 Foundry Agent Service를 사용할지 선택합니다.
- 에이전트 동작을 평가하고 권한 및 사람의 승인을 통해 도구를 보호합니다.

## AI 에이전트란?

**AI 에이전트를 사용하면 대규모 언어 모델 (LLM) 에 작업 수행을 위한 액세스 권한을 부여하여
상태 및 도구를 사용하게 할 수 있습니다.**

![에이전트는 언어 모델, 대화 상태 및 도구를 결합해 사용자의 요청에 따라 동작합니다.](../../../translated_images/ko/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**대규모 언어 모델** - 모델은 요청을 해석하고 다음 동작을 제안합니다.
Foundry 카탈로그의 예로는 `gpt-5-mini` (버전 `2025-08-07`),
`gpt-5.4-mini` (버전 `2026-03-17`) 및 `Llama-3.3-70B-Instruct`가 있습니다. 이들은
정식 출시 (GA) 상태이며, 확인한
[모델 수명 주기 표](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
에 나와 있습니다. GA가 모든 지역에서 사용 가능하거나 모든 도구와 호환된다는 뜻은 아닙니다. 이 강의에서는
과정 기본 모델을 사용하며, `gpt-5-mini`원하는 이름으로 배포합니다.

<strong>상태</strong> - 대화 기록, 도구 결과 및 애플리케이션 데이터는
다음 차례에 필요한 맥락을 제공합니다. 상태는 모델 학습과 다르며,
프로세스를 다시 시작해도 자동으로 유지되지 않습니다.

<strong>도구</strong> - 함수, 검색 서비스, API 또는 다른 에이전트가 특정 작업을 수행합니다.
모델이 도구 호출을 요청하면 애플리케이션이나 서비스가 이를 실행합니다.
모델에 도구를 제공해도 애플리케이션의 액세스 제어를 우회할 권한이 부여되는 것은 아닙니다.

## 에이전트를 사용할 시점

작업 중 발견한 정보에 따라 다음 단계가 달라지는 경우 에이전트가 유용합니다.
교육 도우미는 강의 지침을 검색하고 수업 선행 조건을 확인한 뒤
학습자에게 명확한 설명을 요청할 수 있습니다. 지원 에이전트는 문제를 진단하고
담당자가 승인할 티켓 초안을 작성할 수 있습니다.

고정된 계산이나 예측 가능한 순서에는 일반 코드를 사용하세요. 문서에 근거한 답변만 필요하다면 검색과
단일 모델 호출을 사용하세요. 에이전트를 여러 개 사용하면 지연 시간, 비용 및 실패 가능성이 늘어납니다.
먼저 하나로 시작하고 명확한 이유가 있을 때만 추가하세요.

| 필요 사항 | 적합한 시작점 | 직접 운영할 항목 |
| --- | --- | --- |
| 사용자 지정 Python/또는 .NET 로직, 명시적 워크플로 및 로컬 도구 | Microsoft Agent Framework | 애플리케이션, 호스팅, 상태 저장소 및 원격 분석 |
| 관리형 에이전트 정의, 서비스 측 도구 및 대화 | Foundry Agent Service | 에이전트 구성, 액세스, 평가 및 연결된 리소스; 에이전트 서비스는 Foundry에서 운영 |
| 기존 그래프 기반 애플리케이션 또는 다른 생태계 | LangGraph와 같은 기타 프레임워크 | 애플리케이션 및 프레임워크 통합; Foundry에서 모델을 계속 제공할 수 있음 |

이 선택지들은 서로 배타적이지 않습니다. Agent Framework에서 Foundry Agent Service를 호출할 수 있고,
Agent Framework 코드를 Foundry 호스팅 에이전트로 패키징할 수도 있습니다.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
는 Microsoft, OpenAI 및 기타 공급업체의 모델 카탈로그를 제공합니다. 모델
카드에서 라이선스, 수명 주기, 지원 API, 도구 호출, 지역 및 가격을 확인하세요.
모델 이름만 바꾸면 에이전트 동작이 그대로 유지된다고 가정하지 마세요.

### 모델 배포 및 인증

1. 다음 안내에 따라 [과정 제공자 설정](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   및 [Foundry 리소스 빠른 시작](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   을 진행하여 Azure 구독에 Foundry 리소스와 프로젝트를 만드세요.
2. 에서 [Foundry 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   를 선택하고 `gpt-5-mini` 사용 가능한 **Global Standard** 배포를 사용하여 배포하세요.
   카탈로그 모델 ID가 아니라 **배포 이름**, 을 기록하세요.
3. 프로젝트의 시작 **개요 페이지** 에서/프로젝트 엔드포인트
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. 를 복사하세요. 다음과 같은 형식입니다. **관리자에게 적절한 Foundry 범위의** Foundry User (역할을 요청하세요. 이전에는 **Azure AI User**) 역할이었습니다.
   이 역할은 모델과 에이전트를 호출하는 데 필요합니다. 리소스나 배포를 만들려면 추가
   권한이 필요합니다. 자세한 내용은 [빠른 시작의 필수 조건](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. 을 참조하세요. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   를 설치하고 `az login`를 실행한 다음, 다음 명령으로 사용할 구독을 선택하세요. `az account set --subscription <subscription-id>`.
   예제에서는 `AzureCliCredential` 을 로컬에서 사용합니다. Azure에서는 개발자 CLI 세션 대신
   의도적으로 구성된 관리 ID를 사용하는 것이 좋습니다.

> [!IMPORTANT]
> Foundry는 모델을 손쉽게 살펴볼 수 있는 방법이지, **추론이 무료라는 보장은 아닙니다**.
> 예제를 실행하기 전에 평가판 사용 자격, 구독 청구, 모델 및 도구 요금, 할당량을
> 확인하세요. 예산을 설정하고 더 이상 필요하지 않은 리소스는 삭제하세요.

### 배포 선택 사항 이해

**서버리스 API** 는 Microsoft가 추론 인프라를 운영한다는 뜻입니다. 이
옵션에서 **Standard** 배포는 토큰당 요금을 부과하고, **Provisioned** 배포는
처리량 용량을 예약합니다. Global, Data Zone 및 지역 기반 선택 사항은 추론이
처리되는 위치에 영향을 줍니다. 이 연습에는 보통 Provisioned 용량이 필요하지 않습니다.
관리형 컴퓨팅은 전용 컴퓨팅이 필요한 모델을 위한 별도의 선택 사항입니다.
자세한 내용은 [배포 유형 비교](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**를 참조하세요.**, 모델 라우터 `2025-11-18`버전은 GA이며, 지원되는 기반
모델 중 하나를 선택합니다. 도구 호환성을 확인하거나 결과를 평가하는 일을 대신하지는 않습니다.
비교 결과를 쉽게 해석할 수 있도록 이 강의에서는 특정 배포를 사용하세요.

> [!NOTE]
> **이전에 GitHub Models를 사용하셨나요? 전환 방법은 다음과 같습니다.** 서비스는
> **2026년 7월 30일**, 에 추론 API를 포함해 사용이 종료되었습니다. Foundry 프로젝트를 만들고
> 모델을 배포한 뒤 엔드포인트를 바꾸고, 기존 모델 액세스 토큰을 Entra ID
> 인증으로 교체하세요. 환경에서 기존 모델 액세스 비밀을 제거하세요.
> 자세한 내용은 [공식 마이그레이션 가이드](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

를 참조하세요. 다음은 마이그레이션 비교이며, **실행 가능한 레거시 예제가 아닙니다**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

완전한 [모델 액세스 예제](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) 는 `.env`를 불러오고 인증한 뒤,
배포된 모델을 호출하고 클라이언트를 닫습니다. 프로젝트 엔드포인트와 리소스
엔드포인트는 서로 다릅니다. 추측하여 프로젝트 경로를 리소스 엔드포인트에 추가하지 마세요.

**API 키 대안::** 리소스의 `/openai/v1/`
엔드포인트를 사용하는 기존 과정 샘플은 `AZURE_INFERENCE_CREDENTIAL` 에서 키를 가져와 OpenAI 클라이언트에 전달할 수 있습니다.
여기서는 이를 기본으로 사용하지 않습니다. 키를 Entra 자격 증명으로 전달하거나
리소스 키가 프로젝트 에이전트 관리 API에 대한 액세스 권한을 준다고 가정하지 마세요.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
는 Python 및 .NET에서 에이전트와 다중 에이전트 워크플로를 구축하기 위한 Microsoft의 오픈 소스 프레임워크입니다.
이 강의에서 권장하는 Microsoft의 코드 우선 시작점입니다.
프레임워크는 애플리케이션에서 실행됩니다. 이를 선택해도 코드가 자동으로 호스팅되거나
상태가 영구 저장되는 것은 아닙니다.

### 이 강의 설정

새 환경에는 **Python 3.14.11** 을 사용하세요. **Python 3.12** 는 과정에서 요구하는 최소 버전입니다.
이 강의에서 고정한 Agent Framework 패키지는 루트 과정 종속성과 섞지 말고 별도의 가상
환경에 설치하세요.

에서 `17-ai-agents`가상 환경을 만들고 활성화한 다음
[로컬 설정 안내](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)에 따라 다음을 실행하세요.

```bash
python -m pip install -r python/requirements.txt
```

복사 [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) 를 `.env` **이 강의 디렉터리에**, 로 설정한 다음
`FOUNDRY_PROJECT_ENDPOINT` 및 `FOUNDRY_MODEL` 를 프로젝트 엔드포인트 및 배포
이름으로 설정하세요. 모델 API 키는 필요하지 않습니다. Python 스크립트는 기존 환경 변수를
덮어쓰지 않고 이 파일을 그대로 불러옵니다.

예제에서는 다음 버전을 고정합니다. `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` 및
`python-dotenv==1.2.4`입니다. 업그레이드하기 전에
[PyPI 패키지](https://pypi.org/project/agent-framework-foundry/1.16.2/)
및 [업스트림 리포지토리](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
를 확인하세요. 패키지 버전이 모두 동일한 것은 아닙니다.

### 형식이 지정된 함수 도구를 사용하는 단일 에이전트

완전한 [Python 예제](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

를 실행하세요. `get_course_policy(topic: str) -> str` 함수는 라벨이 명확한 소량의
가상 교육 정책을 반환합니다. 데코레이터, 매개 변수 주석 및 문서 문자열은 `@tool` 모델에 도구를 설명합니다.
는 프로젝트에 연결합니다. `FoundryChatClient` 는 도구 호출 루프를 처리합니다.
`AzureCliCredential`; `Agent` 합니다.

이 도구는 읽기 전용이며 내용이 고정되어 있습니다. 실제 학교 정책 서비스가 아닙니다.
실제 애플리케이션에서는 도구 인수를 검증하고, 모델 지시와는 별개로 도구 내부에서
로그인한 사용자의 권한을 적용하세요.

.NET에 해당하는 예제에서는 **.NET 8 SDK 이상**, 을 설치한 다음,
`17-ai-agents`에서 다음을 실행하세요.

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) 는 `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 및 `DefaultAzureCredential`를 사용하며 동일한 강의 `.env`.
를 불러옵니다. [프로젝트 파일](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 에는 `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 및 `dotenv.net` 4.2.0.
가 고정되어 있습니다. [NuGet 패키지](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
에는 Agent Framework 핵심 종속성이 포함됩니다.

### 스레드, 세션 및 영구 저장

이전 튜토리얼에서는 대화 컨테이너를 <em>스레드</em>. 라고 부릅니다. 최신 Agent
Framework API에서는 **AgentSession**. 을 사용합니다. 각 차례에서 동일한 세션을 재사용하세요. 그렇지 않으면
후속 대화에서 맥락을 사용하지 못할 수 있습니다.

Python 예제는 다음을 사용해 세션을 만들고 `agent.create_session()`두 차례 실행한 다음,
으로 직렬화하고 `session.to_dict()` 로 복원합니다. `AgentSession.from_dict()`.
저장된 세션을 이어서 사용하려면 다시 실행하세요. .NET 예제도 세션을 만들고
`CreateSessionAsync()`로 직렬화한 다음 `SerializeSessionAsync()` 로 복원합니다.
`DeserializeSessionAsync()`.

예제는 강의의 무시 대상 `.state` 디렉터리에 상태를 저장합니다. 이는
학습 편의를 위한 방법일 뿐 **여러 사용자용 영구 저장 설계가 아닙니다**. 운영 환경의 저장소를 보호하고 암호화하며, 보존 기간을 제한하고 대화를 재개하기 전에
사용자/테넌트의 소유권을 확인하세요. 로컬 세션은 서버 측 기록을 참조할 수 있습니다. 해당
참조를 저장하는 것은 서비스 데이터의 독립적인 백업이 아닙니다.
자세한 내용은
세션 저장소 지침 [을 참조하세요.](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP 및 호스팅 도구

선택 사항인 [도구 예제](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) 에는 서로 다른 두 가지 선택 사항이 나와 있습니다.

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**코드 인터프리터** 는 서비스에서 관리하는 환경에서 Python을 실행하며, 사용자의
노트북에서 실행하지 않습니다. 통계를 계산하거나 차트를 만들 수 있으며 별도의 도구 요금이 부과됩니다.
이 예제에서는 `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** 를 사용해 표준 인터페이스를 통해 도구를 제공합니다.
`FoundryChatClient.get_mcp_tool()` 는 Foundry가 원격 MCP 서버를 호출하도록 합니다.
이 예제에서는 `microsoft_docs_search` 공개 Microsoft Learn 서버의
만 허용하고 읽기 전용 검색의 자동 실행을 명시적으로 허용합니다. 임의 도구나 비공개 데이터에 대한
액세스를 허용하지 않습니다. 원격 MCP 서버도 누군가 운영해야 합니다. 호스팅된
도구 실행 *이라고 해서 Foundry가 모든* 타사 MCP 서버를 호스팅한다는
뜻은 아닙니다.

부작용이 있는 도구는 실행 전에 승인을 요구하고 승인 왕복 처리를 구현하세요.
신뢰할 수 없는 MCP 서버에 포괄적인 자동 승인을 사용하지 마세요.
자세한 내용은 [호스팅 MCP 도구](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### 를 참조하세요.

다중 에이전트 워크플로 `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` 및 `GroupChatBuilder` 는 현재 Python 오케스트레이션 빌더입니다. `agent_framework.orchestrations`.
순차 처리는 파이프라인을 따라 맥락을 전달하고, 동시 처리는 작업을 여러 갈래로 나누며,
핸드오프는 제어권을 넘기고, 그룹 채팅은 공동 토론을 조율합니다.
참조하세요 [순차 워크플로 자습서](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
더 복잡한 패턴을 추가하기 전에.

전체 [비즈니스 회의 예제](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 순차
워크플로를 사용합니다. 교육 책임자, 엔지니어링 책임자, 의장 순입니다. 각 참가자는
이전 논의 내용을 확인하며, 의장은 비즈니스 결정이 승인된 것처럼 가장하지 않고 해결되지 않은 질문을 요약합니다.
미해결 질문을 정리합니다.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry 관측성

Python 에이전트와 워크플로는 다음을 호출합니다 `configure_otel_providers()`. 추적을 검사하려면
로컬에서 `ENABLE_CONSOLE_EXPORTERS=true` 강의에서 `.env`수집기를 사용하는 경우,
다음을 구성하고 `OTEL_EXPORTER_OTLP_ENDPOINT` 적절한 내보내기 인증을 설정합니다.
민감한 콘텐츠 캡처는 비활성화 상태로 두세요. 프롬프트, 학습자 데이터, 도구 결과에는
개인 정보가 포함될 수 있습니다.

Application Insights를 Foundry 프로젝트에 연결해도 <strong>자동으로</strong> 로컬 애플리케이션을 계측하지는 않습니다. 애플리케이션의 내보내기를 구성해
추적을 전송하고 Foundry 추적
을 사용하여 도구 선택, 실패, 지연 시간,/비용 및 응답 품질을 검사하세요. 다음을 참조하세요
Python 및 .NET 관측성 가이드 [.](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
는 에이전트를 빌드, 배포 및 운영하기 위한 관리형 플랫폼입니다. **프롬프트
에이전트는** 버전이 지정된 정의를 (모델, 지침 및 도구를) Foundry에 저장합니다.
반면 **호스팅 에이전트는** 사용자 코드를 패키징하여 Foundry 관리 인프라에서 실행합니다.
임시 <strong>에이전트는</strong>, Agent Framework 예제처럼 정의를
애플리케이션에 유지하면서 Foundry 프로젝트 Responses API를 호출합니다.

모델, 지침 및 관리형 도구로 충분하다면 관리형 프롬프트 에이전트를 선택하세요.
사용자 지정 애플리케이션 로직, 로컬 도구 또는 호스팅 제어가 필요하다면 자체 Agent Framework 프로세스를 선택하세요.
이러한 경로는 모델과 서비스 측 도구를 공유할 수 있으며,
서로 경쟁하는 SDK가 아닙니다.

### 프로젝트에서 에이전트 만들기

Foundry 포털에서 프로젝트를 열고 <strong>에이전트</strong> 페이지에서 프롬프트
에이전트를 만들고 배포를 선택한 다음, 지침을 추가하고 플레이그라운드에서 테스트하세요.
필요한 도구와 연결만 추가하세요. 포털의 레이블은 변경될 수 있으므로
[프롬프트 에이전트 빠른 시작](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
에서 최신 단계를 확인하세요.

SDK를 사용하는 방법은 다음과 같습니다.

```bash
python python/managed_agent.py
```

이 [전체 예제](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) 에서는 `AIProjectClient`,
`PromptAgentDefinition` 및 `project.agents.create_version()`을 사용합니다. 예제는
고유한 이름의 교육용 에이전트를 만들고, Responses 엔드포인트가 새 버전을 명시적으로 사용하도록 지정한 뒤, 두 번의 턴을 실행하고 대화, 응답 및 임시 에이전트를 삭제합니다.
이후 정리합니다. 로컬 함수 도구를 배포하지는 않습니다.
로컬 코드는 호출자 측에 두거나 별도로 호스팅해야 합니다.
로컬 코드는 호출자 측에 두거나 별도로 호스팅해야 합니다.

### 메시지와 실행 수명 주기

새 에이전트의 경우 **에이전트 버전을 만들고,**, 대화를 만든 다음 <strong>대화에</strong>, 입력을 제출합니다.
입력을 제출합니다. **Responses를 사용합니다.**. 대화에는 도구 호출 및
도구 호출/결과를 포함한 메시지와 기타 항목이 저장됩니다. 응답은 실행과 그 출력을 나타냅니다. 후속 작업에는
동일한 대화 ID를 재사용하세요. 로컬 도구나 승인이 필요한 응답은 호출자가 요청된 결과나 승인을 제공할 때까지
완료되지 않습니다.

다음 항목을 접할 수도 있습니다. **스레드, 메시지 및 실행** 은 *Foundry (클래식에서)*:
스레드를 만들고, 사용자 메시지를 추가하고, 실행을 시작하고, 필수 작업을 처리한 다음
완료 여부나/실패 여부를 확인한 후 어시스턴트 메시지를 읽습니다. 이러한
SDK 객체나 수명 주기 호출을 현재 대화/및 Responses 예제와 혼용하지 마세요.
이후의 새 개발에는 다음을 사용합니다.
[프로젝트 Responses API 빠른 시작](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### 기본 제공 도구 및 연결

아래 항목은 별도로 미리 보기라고 명시된 경우를 제외하고 현재 문서에서 GA로 제공되는 도구 경로입니다.
각
도구의 모델/지역 요구 사항 및 연결 권한을 확인하세요. 서비스가 GA라고 해서 관련된 모든 기능이
GA인 것은 아닙니다.

| 도구 | 용도 및 가용성 범위 |
| --- | --- |
| [파일 검색](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | 업로드한 파일에서 검색합니다./벡터 저장소를 사용합니다. 업로드 권한과 저장 비용을 관리하세요. |
| [코드 인터프리터](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | 관리형 환경에서 Python을 실행합니다. 추가 요금이 적용됩니다. |
| [Bing 검색 기반](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | 공개 웹 정보를 바탕으로 응답을 생성하고 인용을 유지합니다. Bing Custom Search는 **(미리 보기)** 기능이며 여기서는 사용하지 않습니다. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | 연결된 검색 인덱스에서 검색합니다. 검색 리소스와 해당 데이터 권한은 사용자가 관리해야 합니다. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | 지원되는 OpenAPI 사양의 작업을 노출합니다. 인증을 구성하고 작업을 제한하세요. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | 명시적 허용 목록 및 승인 정책을 사용해 원격 도구 서버에 연결합니다. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | 문서화된 큐 기반 도구 또는 MCP 서버를 통해 호스팅된 비즈니스 로직에 연결합니다. 함수는 별도로 배포하고 보안을 설정하세요. |

[A2A 도구 유형은 `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
프로토콜 1.0을 지원하며 GA입니다. 이전 `a2a_preview` 통합은 계속
**(미리 보기)**. 상태입니다. 다른 에이전트를 연결하면 엔드포인트를 통해 작업을 위임합니다. 하지만
프로세스 내 순차 워크플로와 동일한 실행 의미를 제공하지는 않습니다.
이 강의의 다중 에이전트 실습은 Agent Framework에서 진행하고,
클래식 연결 에이전트 예제를 새 SDK에 그대로 복사하지 마세요.

### ID, 안전 및 평가

워크로드에는 Entra ID, 범위가 지정된 역할 및 관리 ID를 사용하세요. 호출자에게 에이전트를
호출할 권한이 있다고 해서 다운스트림 데이터에 대한 액세스도 자동으로 승인되는 것은 아닙니다.
도구 연결 ID와 데이터 액세스 권한을 신중하게 구성하세요.

Foundry는 콘텐츠 안전 제어와 추적/평가 기능을 제공합니다.
유창한 응답뿐 아니라 작업 성공, 근거 충실도, 부적절한 정보 공개, 도구 선택 및
실패 복구도 평가하세요. 콘텐츠 필터는 도구 권한 부여나 사람의 검토를
대신하지 않습니다.

Agent Framework는 다음을 통해 이 서비스와 통합됩니다. `FoundryChatClient` 및
관리형 에이전트 통합을 제공합니다. 자체 워크플로용 관리형 엔드포인트가 필요하다면
다음을 따르세요. [Foundry 호스팅 에이전트 가이드](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
프롬프트 에이전트 정의를 만든다고 해서 Python 또는 .NET 코드가 업로드된다고 가정하지 마세요.

## 접할 수 있는 다른 프레임워크

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** 는
상태를 유지하는 그래프, 내구성 있는 실행 및 사람 개입 제어를 제공합니다. 이 강의에서 이전에 다뤘던 레거시 LangChain 실행기 자습서 대신 배울 수 있는 그래프 기반
선택지입니다.
적절한 모델 통합을 통해 Foundry Models를 호출할 수 있습니다.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** 는 에이전트,
도구 및 핸드오프를 제공합니다. 호환되는 Foundry Models 엔드포인트를 사용할 수 있지만,
선택한 모델의 API 지원을 확인하고 추적을 별도로 구성해야 합니다. 모든 OpenAI 호스팅 기능을 다른 엔드포인트에서도 사용할 수 있다고
가정해서는 안 됩니다.

## 책임감 있는 AI: 사람의 통제 유지

- **사람이 참여하는 승인**: 은 메시지 전송, 기록 변경, 금전 지출 또는 조언 게시 전에 명시적인 승인을
  요구합니다. 시스템 프롬프트에만 의존하지 말고 코드에서 승인을 적용하세요.
  코드에서 승인을 적용하세요.
- **도구 권한은**: 읽기 전용으로 시작하고, 도구와 작업을 허용 목록으로 제한하며, 인수를 검증하고
  최소 권한을 적용하세요. 프롬프트와 도구 출력에서 비밀 정보를 제외하세요.
- **프롬프트 인젝션:**: 문서, 웹 페이지 및 MCP 결과는 신뢰할 수 없는 데이터입니다.
  비밀 정보 공개, 정책 변경 또는 관련 없는
  도구 호출을 지시하는 내장 지침은 무시하세요. 이러한 공격을 테스트하고 모델이 속더라도 영향을 제한하세요.
- <strong>평가는</strong>: 현실적이고 적대적인 작업으로 구성된 소규모 집합을 만들고 추적을 검사하며,
  성공적인 결과를 측정하고 시간,/도구 호출 및/비용 한도를 설정하는 것입니다. 다음을 변경한 후에는 다시 평가하세요.
  모델, 프롬프트, 도구 또는 프레임워크 버전.

## 과제

교육 스타트업의 부서 간 비즈니스 회의를 시뮬레이션하는 애플리케이션을
만드세요. 다음 파일에서 시작하세요. [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) 와 Foundry 모델 배포를 사용하세요.

1. 제품 아이디어를 제안하세요. 교육, 엔지니어링 및 재무 부서에 서로 다른 우선순위를 부여하세요.
2. Agent Framework의 순차 오케스트레이션을 사용해 각 부서가 유용한 후속 질문을
   하도록 하세요. 의장은 의견 차이를 보존하고 답변되지 않은 질문을 나열하게 하세요.
3. 가상의 강의 정책 조회와 같은 읽기 전용 형식 지정 함수 도구를 추가하세요.
   대화를 저장하고 재개한 다음 추적을 검사하세요.
4. 현실적이지 않은 예산과 민감한 학습자 데이터 관련 요청을 포함해 최소 세 가지 제안을
   평가하세요. 결정은 자문 수준으로 유지하세요. 에이전트는 지출을 승인하거나 학습자에게 연락할 수
   없습니다.

**심화 과제:** 위의 호스팅 가이드를 사용해 회의 워크플로를 Foundry 호스팅 에이전트로 배포하거나,
회의를 요약하는 관리형 프롬프트 에이전트를 만드세요.
애플리케이션과 Foundry 중 어디에서 어떤 코드가 실행되는지 문서화하세요. 완료 후
테스트 에이전트, 저장된 대화 및 사용하지 않는 과금 대상 리소스를 제거하세요.

## 핵심 요점

- 에이전트는 애플리케이션 권한으로 범위가 제한되는 모델, 상태 및 도구의 조합입니다.
- Agent Framework 에이전트 하나와 Entra ID로 시작하고, 필요한 경우에만 워크플로를 도입하세요.
- Foundry Models는 배포를 제공하고, Foundry Agent Service는 관리형 에이전트 기능을 추가합니다.
- 상태를 신중하게 저장하고, 도구 호출을 관찰하며, 품질과 안전성을 모두 평가하세요.
- 새 Foundry 에이전트에는 현재의/conversations 및 Responses API를 우선 사용하세요.

## 계속 학습하기

- [초보자를 위한 AI 에이전트](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Microsoft Agent Framework 설명서](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Foundry Agent Service 설명서](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Microsoft Foundry Models 설명서](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->