# LLM 제공자 선택 및 구성 🔑

과제 <strong>은</strong> 하나 이상의 대규모 언어 모델 (LLM) 배포를 대상으로 OpenAI, Azure 또는 Hugging Face와 같은 지원 서비스 제공자를 통해 설정할 수도 있습니다. 이러한 제공자는 _호스팅 엔드포인트_ (API) 를 제공하며, 적절한 자격 증명 (API 키 또는 토큰)을 사용해 프로그래밍 방식으로 액세스할 수 있습니다. 이 과정에서는 다음 제공자를 다룹니다:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) 핵심 GPT 시리즈를 포함한 다양한 모델을 제공합니다.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) 엔터프라이즈 환경에 적합한 OpenAI 모델을 제공합니다
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 엔드포인트가 지원하는 경우 Microsoft Entra ID 또는 리소스 API 키 인증을 사용해 OpenAI, Meta, Mistral, Cohere, Microsoft 등의 모델을 제공합니다
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) 오픈 소스 모델 및 추론 서버를 제공합니다
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 또는 [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 최초 다운로드 후 장치에서 추론을 수행하며, 별도의 모델/런타임 지원 확인이 필요합니다

**이 실습에는 본인 계정을 사용해야 합니다**. 과제는 선택 사항이므로 관심사에 따라 제공자 하나, 모두 또는 아무것도 설정하지 않아도 됩니다. 가입 관련 안내:

| 가입 | 비용 | API 키 | 플레이그라운드 | 설명 |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [가격](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [프로젝트 기반](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [노코드, 웹](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | 다양한 모델 사용 가능 |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [가격](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK 빠른 시작](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio 빠른 시작](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [사전에 액세스 신청 필요](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [가격](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [프로젝트 설정](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry 플레이그라운드](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure 구독 필요; 모델/도구 요금, 체험 자격 및 할당량 확인 |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [가격](https://huggingface.co/pricing) | [액세스 토큰](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat에서 사용할 수 있는 모델은 제한적입니다](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | 장치에서 실행; 하드웨어/저장 공간 필요 | 필요 없음 | [로컬 CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | 미리 보기; 다운로드 후 오프라인 추론 가능하며 클라우드 API와 동등하지 않음 |
| | | | | |

아래 안내에 따라 이 저장소를 _구성_ 하여 다른 제공자와 함께 사용하세요. 특정 제공자가 필요한 과제는 파일 이름에 다음 태그 중 하나가 포함됩니다:

- `aoai` - Azure OpenAI 엔드포인트 및 키 필요
- `oai` - OpenAI 엔드포인트 및 키 필요
- `hf` - Hugging Face 토큰 필요
- `githubmodels` - 이전 파일 이름 접두사입니다. 이 샘플에서는 Microsoft Foundry Models를 사용합니다. 대부분 키가 필요하지만, 독립 실행형 Lesson 06 Python 레시피 스크립트는 Entra ID도 지원합니다.

제공자는 하나, 전부 또는 아무것도 구성하지 않아도 됩니다. 관련 과제는 자격 증명이 없으면 오류가 발생할 뿐입니다.

## 모델 수명 주기 검토

배포하기 전에 선택한 모델이 필요한 기간 동안 계속 제공되는지 확인하세요. **사용 중단** 은 기존 배포가 계속 작동하더라도 신규 학습자가 모델을 배포하지 못하게 할 수 있습니다. 반면 <strong>은퇴</strong> 는 추론을 중단시킵니다. 이 검토는 학습 기간이 **2026년 12월 11일** 부터 **2027년 6월 11일**.

까지인 경우를 기준으로 2026년 12월 11일에 확인했습니다. 아래 선택 사항은 현재 공개된 정보를 바탕으로 하며, 제공자가 새로운 공지를 내지 않을 것이라는 보장은 아닙니다. Azure와 OpenAI 직접 제공 모델은 일정이 다릅니다. 모델 이름만 믿지 말고 정확한 모델 **버전,**, 호스팅 서비스, 지역 및 배포 유형 ((Azure에서 모델을 제공하고 요금을 청구하는 방식))을 확인하세요.

| 샘플 경로 | 선택 사항 또는 기존 제약 | 검토 결과 |
| --- | --- | --- |
| Azure/Foundry 텍스트, Responses API | `gpt-6-luna`, 버전 `2026-09-22` | **일반 정책의 수명 주기 기간을 지원합니다. 제한된 실시간 텍스트 검사도 통과했습니다.** 확인된 GA 출시일인 **2026년 9월 22일** 과 Azure의 12개월 정책을 바탕으로 계산한 **정책 기준 사용 중단일은 2027년 9월 22일입니다**. 별도로 예정된 은퇴일은 **2028년 3월 11일**, 이며 일정과 Models API에서 확인했습니다. 두 날짜 모두 검토 기준일 이후입니다. 수명 주기 날짜만으로 전체 실습이 검증되는 것은 아닙니다. 아래 간이 검사 범위를 참조하세요. |
| Temperature 실습, Lesson 04/06 | `gpt-6-luna` 부터 Chat Completions까지 | 설정 `reasoning_effort="none"` 을 사용하세요 `max_completion_tokens`. 샘플링 제어는 여전히 실습의 일부이며, 모든 추론 모델에 적용되는 일괄 규칙은 아닙니다. |
| OpenAI 직접 제공 텍스트, Responses API | `gpt-6-luna` | 확인한 일정에는 종료 공지가 없으며 활성 상태입니다. 그러나 이것만으로 **6개월 동안 사용 중단이 없다고 보장할 수는 없습니다**. OpenAI 직접 제공 모델은 `gpt-5-mini` 2026년 12월 11일에 종료됩니다 **Azure의 일정과는 다릅니다.**, Azure 임베딩, Lesson 20 포함 |
| , 버전 | `text-embedding-3-small`현재 GA 상태이며 예정된 은퇴일인 `1` | 2028년 2월 9일 **까지 추론 기간을 지원합니다** 해당 기간 동안 배포 자격이 있는 구독에 한해 지원됩니다. **학습 기간 내내 신규 구독에서 사용 가능한지는 확인되지 않았습니다.** 은퇴일 연장으로 신규 고객의 액세스 기간까지 연장되는 것은 아닙니다. 문서와 쿼리에는 하나의 배포와 이에 맞는 차원을 사용하세요. 모델을 변경할 때는 저장된 모든 벡터와 인덱스를 다시 생성해야 합니다. |
| 이미지 생성, Lesson 09 | Python/TypeScript: `gpt-image-2.5-flare` v1 Images API를 통해 | **엄격한 수명 주기 기간 조건을 충족하지 못해 차단됨; 오프라인 마이그레이션만 가능.** Azure 일정에는 버전 `2026-09-09` 과 은퇴일 **2027년 9월 9일**, 이 기재되어 있고, API 참조에는 스냅샷 `2026-09-08`이 기재되어 있습니다. 둘은 서로 바꿔 쓸 수 없습니다. 확인한 리소스의 지역 카탈로그에는 Flare 항목이 없었습니다. OpenAI 직접 제공 목록에는 종료 공지가 없는 스냅샷이 있지만 이미지 모델의 은퇴 최소 사전 통지는 3개월뿐입니다. .NET SDK 경로는 아직 검증되지 않았습니다. `gpt-image-2.5-flare-2026-09-08` SFT 학습, Lesson 18 |
| 기존 | 실습 `gpt-4.1-mini` 차단됨 | **OpenAI 직접 제공 서비스의 셀프 서비스 파인튜닝은.** 2026년 12월 15일에 종료됩니다 **Azure는 학습 기능의 은퇴일을 최소**. 2027년 4월 14일 **로 안내하고 있으며** (기존 고객) 의 파인튜닝 배포 은퇴일은 **2027년 10월 14일**; 입니다. 이는 서로 다른 보장입니다. 추론 전용 모델은 SFT를 대체할 수 없습니다. |
| Mistral 생성, Lesson 20 | 기존 Mistral Small/및 Large 실습 | **차단됨.** `mistral-small-2503` 은 사용 중단되었으며 은퇴일은 **2027년 2월 15일**. `Mistral-Large-3` 입니다. 미리 보기 상태이며 공개된 은퇴일은 없습니다. 제안된 Small 대체 모델은 관리형 컴퓨팅을 사용하며, 검증된 즉시 대체 모델이 아닙니다. |
| Meta 호스팅 추론, Lesson 21 | 기존 Llama 3.3/4개 제공 항목 | **차단됨.** 이 호스팅 제공 항목은 **2027년 2월 3일에 은퇴합니다**. Meta를 다른 게시자의 모델로 대체하면 실습의 목표가 달라집니다. |
| 기타 호스팅 카탈로그 예시 | Phi-4 계열; Cohere v3 임베딩 | **이 기간에 사용할 대안이 아닙니다.** 호스팅 Phi-4 제공 항목은 **2027년 1월 17일에 은퇴합니다**; Cohere v3 임베딩 제공 항목은 **2027년 2월 15일에 은퇴합니다**. 이 날짜는 로컬로 다운로드한 가중치에 적용되지 않습니다. |
| 다운로드한 모델/토크나이저, Lesson 19 및 20의 로컬 부분/21 | 로컬 가중치 및 토크나이저 파일 | 호스팅 제공 항목의 은퇴가 이러한 다운로드 항목을 <strong>은</strong> 은퇴시키지는 않습니다. 라이선스, 하드웨어 및 로컬 런타임은 별도로 확인하세요. 여기서는 다운로드를 계속할 수 있다고 보장하지 않습니다. |
| Foundry Local, Lesson 19 진단 | CLI `0.14.0`, 캐시된 `Phi-4-mini-instruct-generic-cpu:5` | CLI 및 OpenAI SDK 텍스트 요청은 비어 있지 않은 응답을 반환했습니다. **6개월 지원 승인 조건은 여전히 충족되지 않습니다::** CLI/REST API는 미리 보기 상태이며, 설명서에 따르면 사전 통지 없이 호환성이 깨지는 변경이 있을 수 있습니다. 이는 현재 텍스트 경로의 증거이지, 수명 주기 보장이나 전체 실습 검증이 아닙니다. |

비교를 위해 Azure `gpt-5-mini` 버전 `2025-08-07` 은 현재 GA 상태이며
추론 은퇴 예정일은 **2027년 7월 13일**. 입니다. 이 날짜는 기준일 이후이지만, 신규 고객 대상 사용 중단이 언제 시작되는지는 알 수 없습니다. OpenAI 직접 제공 모델은
의 사용 중단을
2026년 6월 11일에 공지했으며 `gpt-5-mini` / `gpt-5-mini-2025-08-07` 종료일은 **2026년 12월 11일**
로 기재되어 있습니다 **한쪽 일정을 다른 쪽에 대신 적용할 수는 없습니다**. . OpenAI의 활성 범용 모델은 최소 6개월의
은퇴 사전 통지 기간을 두지만, 안전 및
규정 준수 예외가 있을 수 있습니다. 이는 사용 중단 공지가 전혀 없을 것이라는/보장이 아닙니다
입니다.

최초 읽기 전용 확인에서는 모델 배포를 찾지 못했습니다. 별도 승인 후 임시
**배포를 사용한 제한된 실시간 검사에서 텍스트 요청 7건과 임베딩 요청 4건이 통과했습니다** Azure
및 `gpt-6-luna` 배포를 사용했습니다. 간이 `text-embedding-3-small` 검사는 **선택한 동작을 대상으로 한 소규모의 제한 시간 테스트이지 전체 실습 실행이 아닙니다. 테스트 후 두 임시 배포를 모두 삭제했습니다.** 이
검사에서는 키가 필요 없는 Lesson 06 레시피, 일부 Lesson 04
도우미, Lesson 08 임베딩 비교 및 소규모 채팅

함수 API 탐침을 실행했습니다.
이 검사는 샘플의 모든 경로, 전체 노트북, TypeScript/샘플 또는 전체 과정을
검증 <strong>하지</strong> 않습니다. 노트북 도우미 검사는 키 기반 설정 셀이 아닌, 테스트 실행기가 제공한 Entra ID 클라이언트를 사용했습니다. 키 기반 설정은 별도로 조정하지 않는 한 API 키가 비활성화된 리소스와 호환되지 않습니다. 결과를 공유할 때 실제 계정, 리소스 및 엔드포인트 정보는 비공개로 유지하세요.
다음 항목을 함께 확인하세요:
Foundry 은퇴 일정
수명 주기 정책
및
OpenAI 직접 제공 모델의 사용 중단 공지

. Azure 표준 정책은 12개월 후 사용 중단, 18개월 후 은퇴를 시작하며 게시자별 예외가 있습니다. 모델 버전 문자열에서 정확한 사용 중단일을 계산하거나, 은퇴일이 연장되면 신규 고객의 액세스도 연장된다고 가정하지 마세요. [Azure Luna의 경우](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [공식 GA 출시 공지를 통해](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)모델 버전 문자열과 무관하게 [2026년 9월 22일](https://developers.openai.com/api/docs/deprecations) 이 확인됩니다. 정책의 12개월을 더하면

2027년 9월 22일 [이 됩니다. 이는 정책을 바탕으로 계산한 기준일이지, 모델별로 별도 공지된 사용 중단일은 아닙니다. 예정된 은퇴일인](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) 2028년 3월 11일 **은 다시 계산하지 말고 별도로 유지하세요. 일반 정책 약정은 이 검토의 계획 수립 근거로 충분하지만, 지역별 용량 제한이나 보안상 예외적인 은퇴를 없애지는 않습니다.** Azure는 기존 고객을 **구독 및 정확한 모델 버전**. 수준에서 정의합니다. 해당 구독은 그 전에 해당 버전을 배포했어야 합니다. 같은 테넌트의 새 구독은 액세스 권한을 이어받지 않습니다. 이는 임베딩에 중요합니다. 현재 배포 자격이 있는 버전을 배포하면 예정된 은퇴일까지 계속 사용할 수 있지만, 미래 학습자의 새 구독이 언제부터 배포할 수 있는지는 알 수 없습니다. **배포를 확인하려면** 각 SKU의

및 **Models API** 를 살펴보세요. 전체 수명 주기 정책의 API 매핑은

• **을 GA,**: 을 사용 중단되었으나 기존 고객에게 계속 제공되는 상태, `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` 을 은퇴로 명시적으로 정의합니다. 상태와 날짜를 함께 읽으세요: `deprecationDate` 은 추론 은퇴 기준일이지 신규 고객 대상 사용 중단의 시작일이 아닙니다. 최신 일정과 비교하고 공개된 날짜, 정책을 바탕으로 계산한 기준일 및 아직 확정되지 않은 날짜를 구분하세요. [요청을 확인하세요](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)Responses 지원 여부, [추론 및 샘플링 매개변수](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) 와 `GenerallyAvailable` GPT-6 마이그레이션 안내 `Deprecating` 를 확인하세요. 짧고 토큰 수를 제한한 예제에서는 작은 예산으로도 텍스트가 표시되도록 추론을 비활성화합니다. 다음을 대체 용도로 사용하지 마세요: `Deprecated` 대신 `deprecation.inference` 작은 예제를 실행해 보세요
• **전체 실습을 실행하기 전에 자체 배포에서 대표적인 프롬프트, 함수 호출, 임베딩 및 이미지 출력을 확인하세요. 로컬 구문 검사나 모의 요청 테스트로는 서비스 사용 가능 여부, 응답 품질 또는 비용을 입증할 수 없습니다.**: GPT-6 Luna 모델 카드 [는 비용 효율적인 선택지라고 설명합니다. 실제 가격과 할당량은 제공자에게 확인하세요.](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [설정을 비공개로 유지하세요](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)실제 키와 엔드포인트는 무시 목록에 포함된 [파일에만 입력하세요. 소스 코드, 스크린샷 및 노트북 출력에는 자리 표시자를 사용하세요. 과정을 실행할 때마다 수명 주기 날짜를 다시 확인하고 제공자 공지를 살펴보세요.](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)파일 만들기 `max_tokens` . `max_output_tokens`.
• **.**: . [.](https://developers.openai.com/api/docs/models/gpt-6-luna) .
• **.**: . `.env`.

## . `.env` .

위의 안내를 이미 읽고 관련 제공업체에 가입했으며 필요한 인증 자격 증명을 발급받았다고 가정합니다 (API_KEY 또는 토큰을)의 경우 Azure OpenAI Service에 유효한 배포도 있다고 가정합니다 (엔드포인트) 에 채팅 완성을 위한 GPT 모델이 하나 이상 배포되어 있습니다.

다음 단계는 다음과 같이 **로컬 환경 변수** 를 설정하는 것입니다:

1. 루트 폴더에서 다음과 같은 내용이 있어야 하는 `.env.copy` 파일을 찾습니다:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. 아래 명령을 사용하여 해당 파일을 `.env` 에 복사합니다. 이 파일은 _gitignore에 포함되어_, 비밀 정보를 안전하게 보호합니다.

   ```bash
   cp .env.copy .env
   ```

3. 값을 입력하여 (오른쪽의 자리 표시자를 `=`) 다음 섹션에 설명된 대로 바꿉니다.

4. (옵션) GitHub Codespaces를 사용하는 경우, 환경 변수를 _Codespaces 비밀로_ 이 저장소에 연결하여 저장할 수 있습니다. 이 경우 로컬 .env 파일을 설정할 필요가 없습니다. **단, 이 옵션은 GitHub Codespaces를 사용하는 경우에만 작동합니다.** 대신 Docker Desktop을 사용하는 경우에는 여전히 .env 파일을 설정해야 합니다.

## 파일을 `.env` 채웁니다

변수 이름이 무엇을 뜻하는지 간단히 살펴보겠습니다:

| 변수  | 설명  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | 프로필에서 설정한 사용자 액세스 토큰입니다 |
| OPENAI_API_KEY | Azure OpenAI가 아닌 엔드포인트에서 서비스를 사용하기 위한 인증 키입니다 |
| OPENAI_IMAGE_MODEL | 직접 OpenAI 스크립트의 이미지 스냅샷을 선택적으로 재정의합니다. Azure와는 별도로 수명 주기를 확인하세요 |
| AZURE_OPENAI_API_KEY | 해당 서비스를 사용하기 위한 인증 키입니다 |
| AZURE_OPENAI_ENDPOINT | Azure OpenAI 리소스에 배포된 엔드포인트입니다 |
| AZURE_OPENAI_DEPLOYMENT | 다음의 _텍스트 생성_ 모델 배포 엔드포인트입니다 |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | 다음의 _텍스트 임베딩_ 모델 배포 엔드포인트입니다 |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | 별도의 _이미지 생성_ 배포 이름으로, lesson 09에서 사용합니다 |
| AZURE_INFERENCE_ENDPOINT | Microsoft Foundry 리소스의 기본 엔드포인트입니다 (예: `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models에 사용됩니다. 샘플은 여기에 `/openai/v1/` 을 추가합니다 |
| AZURE_INFERENCE_CREDENTIAL | 키 기반 Microsoft Foundry 샘플에서 허용되는 경우에만 사용하는 리소스 API 키 |
| AZURE_INFERENCE_AUTH | 독립형 Lesson 06 Python 샘플만 이 선택적 전환 값을 읽습니다: `key` (기본값) 또는 `entra`. 다른 노트북이나 앱에는 영향을 주지 않습니다. |
| AZURE_INFERENCE_CHAT_MODEL | 온도 실습 및 독립형 Lesson 06 레시피 스크립트에 사용할 배포 이름입니다. 이 스크립트는 `gpt-6-luna` 추론을 사용하지 않도록 설정하여 실행됩니다 |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | lesson 20 임베딩용 배포 이름입니다. 문서와 쿼리에 같은 모델을 사용하세요 |
| | |

참고: Azure OpenAI 배포 변수는 텍스트, 임베딩, 이미지 모델을 각각 분리합니다. 변수를 설정할 때 각 과제의 모델 및 수명 주기 지침을 따르세요. 텍스트 배포로는 이미지를 생성할 수 없습니다.

## Azure OpenAI 구성: 포털 사용

> **참고:** Azure OpenAI Service는 이제 [Microsoft Foundry의 일부입니다](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). 리소스와 배포는 여전히 Azure Portal에 표시되지만, 일상적인 모델 관리( (배포, 플레이그라운드, 모니터링)는) 이제 기존의 독립형 "Azure OpenAI Studio"가 아니라 Foundry 포털에서 이루어집니다.

Azure OpenAI 엔드포인트와 키 값은 [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) 에서 찾을 수 있으므로 여기서 시작하겠습니다.

1. 다음으로 이동합니다: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. 왼쪽 사이드바 메뉴에서 **Keys and Endpoint** 옵션을 (클릭합니다).
1. 를 클릭하고 **Show Keys** 를 선택합니다. 다음이 표시되어야 합니다: KEY 1, KEY 2 및 Endpoint.
1. KEY 1 값을 다음에 사용합니다: AZURE_OPENAI_API_KEY
1. Endpoint 값을 다음에 사용합니다: AZURE_OPENAI_ENDPOINT

이제 배포한 특정 모델의 엔드포인트가 필요합니다.

1. 왼쪽 사이드바 **Model deployments** 옵션을 (왼쪽 메뉴에서) Azure OpenAI 리소스에 대해 클릭합니다.
1. 대상 페이지에서 **Go to Microsoft Foundry portal** (또는 **Manage Deployments**, 를 클릭합니다. 리소스 유형에 따라 표시되는 항목이 다릅니다)

그러면 아래 설명된 다른 값을 찾을 Microsoft Foundry 포털로 이동합니다.

## Azure OpenAI 구성: Microsoft Foundry 포털 사용

1. 위에서 설명한 대로 리소스에서 [Microsoft Foundry 포털](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **로 이동합니다** .
1. 사이드바 왼쪽의 **Deployments** 탭을 (클릭하여) 현재 배포된 모델을 확인합니다.
1. 원하는 모델이 배포되지 않았다면 **Deploy model** 을 사용하여 [모델 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. 에서 배포합니다. _텍스트 생성_ 모델이 필요합니다. 위의 수명 주기 점검을 완료한 후 **gpt-6-luna**, 버전을 **2026-09-22**, 사용하세요.
1. 텍스트 임베딩 _모델이 필요합니다. 다음을 권장합니다:_ text-embedding-3-small **이제 환경 변수를 사용된**

배포 이름 _에 맞게 업데이트합니다. 이름을 명시적으로 변경하지 않았다면 보통 모델 이름과 같습니다. 예를 들면 다음과 같습니다:_ 완료되면 .env 파일을 저장하는 것을 잊지 마세요

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**이제 파일을 닫고 노트북 실행 안내로 돌아갈 수 있습니다.**. 파일을 닫고 노트북 실행 안내로 돌아가면 됩니다.

## OpenAI 구성: 프로필 사용

OpenAI API 키는 [OpenAI 계정](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)에서 찾을 수 있습니다. 계정이 없다면 가입한 후 API 키를 만들 수 있습니다. 키를 발급받으면 이를 사용하여 `OPENAI_API_KEY` 변수에 `.env` 파일의 값을 입력할 수 있습니다.

## Hugging Face 구성: 프로필 사용

Hugging Face 토큰은 프로필의 [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)에서 찾을 수 있습니다. 이 토큰을 공개적으로 게시하거나 공유하지 마세요. 대신 이 프로젝트에서 사용할 새 토큰을 만든 다음, 이를 `.env` 변수 아래의 `HUGGING_FACE_API_KEY` 파일에 복사합니다. _참고:_ 엄밀히 말해 API 키는 아니지만 인증에 사용되므로 일관성을 위해 같은 명명 규칙을 유지합니다.

## Microsoft Foundry Models 구성: 포털 사용

> **참고:** Microsoft Foundry Models는 여러 제공업체의 모델 카탈로그를 제공합니다. 사용이 반드시 무료인 것은 아닙니다. 구독 청구, 모델 가격 및 할당량을 확인하세요. 기존 과정 샘플은 리소스의 `/openai/v1/` 엔드포인트를 통해 표준 OpenAI SDK를 사용합니다.

1. 다음으로 이동합니다: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) 에서 Foundry 프로젝트를 (만들거나) 엽니다.
1. 다음에서 [모델 카탈로그를](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 살펴보고 `gpt-6-luna` 버전을 `2026-09-22` 지원되는 지역 및 배포 유형으로 배포합니다.
1. 다음을 복사합니다: **리소스 기본 URL** 에서 `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, `/models` 또는 `/api/projects/...`.
1. 키 기반 샘플을 사용하려면 조직에서 로컬/키 인증을 허용하는 경우에만 리소스 키를 가져와 다음을 설정합니다: `AZURE_INFERENCE_CREDENTIAL`. 키가 비활성화되어 있으면 리소스의 보안 설정을 변경하지 말고 아래의 키 없는 샘플을 사용하세요. 샘플은 `/openai/v1/`을 추가합니다. 각 모델에는 여전히 자체 배포 및 호환성 확인이 필요합니다.

### Lesson 06: 키 없는 텍스트 생성

독립형 레시피 샘플은 [을](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
지원합니다 **Microsoft Entra ID를**, 사용하며, 저장된 모델 키 대신 로그인한 ID를 사용합니다. 따라서 키가 비활성화된 리소스에서도 레시피 실습을 그대로 진행할 수 있습니다. 다른
샘플은 여전히 문서에 명시된 키가 필요합니다.
이 전환으로 샘플이 자동으로 이전되지는 않습니다. `githubmodels-*` 다음과 같이 모델을 호출할 권한이 있는 ID를 사용합니다:
적절한 리소스 범위의

Cognitive Services **OpenAI User
역할을 사용하고** 키 없는 요청 예제를
[따릅니다.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
필요한 경우 `az login` 로 로그인하고 구독을 선택합니다. 누락된 액세스 권한은 관리자가
처리해야 합니다. 이 샘플은 역할, 리소스 또는
배포를 생성하지 않습니다.

저장소에서 무시되는 `.env`파일에 다음을 설정합니다:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

첫 번째 값은 인증을 선택합니다. 두 번째 값은 프로젝트 주소가 아니라 리소스 주소입니다. 세 번째 값은
기존 배포 이름으로, **카탈로그 모델 이름과 다를 수 있습니다.**, Entra 모드에서는 무시됩니다.
로컬 설정 안내에 설명된 별도의 Lesson 06 Python 환경을 만든 다음 저장소 루트에서 다음 명령을 실행합니다: `AZURE_INFERENCE_CREDENTIAL` 샘플은

및 갱신 가능한 토큰 제공자를 사용하여
범위를 지정합니다. 이 샘플은 출력 예산이 제한된 과금 대상

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Responses 요청을 한 번 실행합니다. 기존의 허용된 키 설정을 사용하는 경우 키 기반 기본값을 유지하세요. 인증 선택이 잘못되면 다른 ID로 대체하지 않고 `AzureCliCredential` 명시적으로 오류가 발생합니다.
`https://cognitiveservices.azure.com/.default` Lesson 17: 키 없는 에이전트 설정
Lesson 17
에서는 위의 리소스 기본 URL이 아니라
프로젝트

### 엔드포인트를 사용합니다. Python 3.12 이상

[또는 .NET 8](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) SDK **와 모델 배포, 그리고
Foundry User**, 역할이 있는 Entra ID가 필요합니다. 이 역할은 이전에 (적절한 범위에서
Azure AI User)였습니다. 리소스 **배포를 만들려면 추가 권한이 필요합니다.** 다음 안내를 따릅니다:
(Foundry 리소스 빠른 시작 **다음을 실행하고**) 구독을 선택한 후 Lesson 17의
을 복사하여/해당 lesson 디렉터리의
에 넣습니다: [Agent Framework를 과정 전체 환경에 추가하지 말고 lesson에 고정된 요구 사항을 설치하세요. 예제는 Python에서](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

을, .NET에서 `az login`을 사용합니다. 배포된 애플리케이션의 경우 관리형
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ID를 명시적으로 구성하세요. 모델 API 키나 GitHub 자격 증명은 필요하지 않습니다. `.env` 오프라인

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

로컬 제공자
온디바이스 추론은 프롬프트를 클라우드 리소스로 보내지 않고 컴퓨터에서 처리한다는 뜻입니다. 소형 언어 모델을 살펴보는 데 유용할 수 있지만, 로컬 런타임을 설치한다고 해서 과정의 모든 `AzureCliCredential` 과제가 호환되는 것은 아닙니다.
`DefaultAzureCredential` 먼저 기본 컴퓨터에서
Lesson 19 텍스트 진단

## 을 실행합니다. Foundry Local은 초기 모델 및 실행 제공자 다운로드를 위해 인터넷 접속이 필요합니다. / CLI

와
REST API
는 아직 프리뷰 상태이며, 6개월 지원 기간도 확정되지 않았습니다.
과정 목표

이번 검토에서의 Foundry Local 상태 [기본 텍스트 생성 및 간단한 프롬프트](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
캐시된 Phi 텍스트 진단을 CLI 및 OpenAI Chat Completions를 통해 통과했습니다. 선택적 프리뷰 경로로만 사용할 수 있습니다.
lesson 04의 온도 비교 [로컬 응답 하나만으로는 비교 실습이나 모델 품질 검증을 할 수 없습니다. 클라우드 GPT-6 샘플링 경로는 별도로 유지됩니다.](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
lesson 07의 임베딩 및 RAG [로컬에서 검증되지 않았습니다. 실제 임베딩 모델을 확인하고 저장된 모든 벡터를 다시 생성하세요. 텍스트 생성 지원만으로는 충분하지 않습니다.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
이미지 생성

| lesson 09의 편집 | 동등한 로컬 이미지 생성 실습은 검증되지 않았습니다. 비전 모델의 이미지 입력은 이미지 출력과 다릅니다. |
| --- | --- |
| lesson 11의 함수 도구 및 호스팅 에이전트 | 로컬에서 검증되지 않았습니다. 카탈로그의 |
| 플래그가 있다고 해서 도구 호출이 작동한다는 뜻은 아닙니다. 이번 검토에서/06 | 에는 해당 플래그가 있었지만, 요청에 함수 도구를 포함했을 때 Foundry Local이 서버 오류를 반환했습니다. 로컬 도구 루프, 호스팅 서비스 또는 상태 관리 테스트 중 통과한 것은 없습니다. |
| lesson 18의 SFT/08/15/20 | 로컬 텍스트 진단에는 제공되지 않습니다. 학습을 추론으로 대체하지 마세요. |
| lesson 20의 Mistral 생성/다운로드한 | 변형은 |
| 약 7GB이며/17 | 짧은 프롬프트 하나와 스페인어 번역 하나에 응답했습니다. 함수 도구 요청은 실패했습니다. 이러한 확인만으로 Large `supportsToolCalling` Small 비교 또는 RAG 실습을 검증할 수는 없습니다. `mistral-nemo-12b-instruct-generic-cpu:1` Meta 도구 |
| lesson 21의 비전 | 확인한 로컬 카탈로그에는 Meta |
| Llama 항목이 없었습니다. Foundry Local 대체 옵션이 있다고 주장하지 않습니다. | Ollama `mistral-nemo-12b-instruct-generic-cpu:1` 는 Lesson 19에서 다루는 별도의 로컬 (런타임입니다. 해당 모델 지원과 수명 주기는 별도로) 확인해야 합니다. Foundry 실습이 차단된 경우 자동으로 승인된 대체 옵션이 아닙니다./다음으로 |
| 이동합니다/다음 | 입니다/사용됩니다 |

[자세한 내용은](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 참조하세요
로컬
점검

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->