# 변경 로그

초보자를 위한 생성형 AI 교육 과정의 주요 변경 사항은 모두 이 파일에 기록됩니다.

형식은 다음을 따릅니다: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). 이 자료는 버전이 지정된 소프트웨어 패키지가 아닌
학습 교육 과정이므로 항목을 날짜별로 묶었습니다.

## [2026-12-04] — 레슨 17 에이전트 개발 내용 갱신

### 변경됨

- Microsoft Agent Framework를 레슨 17의 주요 프레임워크로 지정하고 기존
  실행기 및 연구 프로젝트 튜토리얼을 Foundry Models, 관리형 에이전트
  수명 주기, 도구 권한, 관측 가능성 및 교육 스타트업 워크플로로 대체했습니다.
- Entra ID, 형식화된 도구를 사용하는 버전 고정 Python 3.11+ 샘플과 동등한 .NET 샘플을 추가하고
  세션을 유지하도록 했으며, 공통 설정 가이드와 이미지 대체 텍스트를 업데이트했습니다.
- 생성된 번역 및 이미지 메타데이터를 워크플로 재생성 대상으로 표시했습니다.
  번역된 파일은 변경하지 않았습니다.

## [2026-11-03] — 지원이 종료된 Azure AI Inference SDK에서 마이그레이션

### 변경됨

- 베타 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK는
  [2026-08-26에 지원이 종료되었습니다](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  레슨 04, 06, 07, 08, 11, 21의 Microsoft Foundry Models 샘플은 (`githubmodels-*` 및
  `js-githubmodels`) 이제 안정 버전 `openai` SDK를 Foundry `/openai/v1/` 엔드포인트와 함께 사용합니다:
  `client.responses.create()` 대상: `gpt-5-mini`, 그리고 `client.chat.completions.create()` 다음 대상:
  Llama `temperature` 데모 및 레슨 21의 Llama 모델. 레슨 11의 JS 도구 호출 샘플은 이제
  Responses API `function_call` / `function_call_output` 항목을 사용합니다.
- `AZURE_INFERENCE_ENDPOINT` 는 이제 Foundry 리소스의 기본 URL입니다
  (`https://<resource-name>.services.ai.azure.com`, 다음 `/models` 접미사 없음); 샘플에서 다음을 덧붙입니다: `/openai/v1/`.
- 다음을 제거했습니다: `azure-ai-inference` 제거 대상: `requirements.txt`, `pyproject.toml`및 개발 컨테이너의
  환경, 그리고 다음을 `@azure-rest/ai-inference` / `@azure/core-auth` 루트와
  `js-githubmodels` `package.json` 파일에서 제거했습니다. Python `openai` 최소 버전을 다음으로 올렸습니다: `>=1.66.0` (Responses API).

## [2026-07-16] — 콘텐츠 검증 및 레슨 09 이미지 자산

### 변경됨

- **레슨 10 (로코드 AI 앱):** 지원이 종료된 두 `docs.microsoft.com/powerapps/...` Dataverse
  링크를 현재 링크로 업데이트했습니다: `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (실제 작동 확인됨).
- **레슨 17 (AI 에이전트):** 오래된 모델 예제를 최신화했습니다 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) 및 Agent Framework 샘플의 플레이스홀더 배포 이름
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **루트 `README.md`:** 누락된 `?WT.mc_id=academic-105485-koreyst` 추적 ID를 다음에 추가했습니다:
  *Microsoft for Startups* 링크.
- **레슨 09 이미지 자산** 다음 `gpt-image` 모델로 재생성했습니다: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, 그리고
  `images/startup.png` (편집 예제의 편집 전/후 이미지 쌍은 실제
  `client.images.edit` 호출과 생성된 마스크를 사용해 만들었습니다).

### 검증됨

- 레슨 01, 03, 05, 12, 14, 16의 README를 점검한 결과 모두 최신 상태였습니다 (올바른 Microsoft Foundry
  명칭 및 링크); 변경이 필요하지 않았습니다.
- 저장소 내 Markdown 파일 41개 전체에 대해 Markdown 검증을 수행했습니다 (번역 제외) 검사 대상:
  사용되지 않는 문서 경로, `/en-us/` Microsoft 로캘, 오래된 제품/모델 이름, 누락된 추적
  ID 및 끊어진 상대 링크/이미지. 유일한 *Microsoft for Startups* 추적 ID 누락만
  조치가 필요했으며 다른 모든 표시는 오탐으로 확인되었습니다 (자동 생성된 번역 링크,
  주석 처리된 플레이스홀더 및 타사의 `/en/` 구조적 URL).

## [2026-07-15] — 레슨 09 (이미지 애플리케이션) GPT 이미지 모델에 맞춰 다시 작성

### 변경됨

- **레슨 09 "이미지 생성 애플리케이션 구축"을 다시 작성했습니다** 현재의 **`gpt-image`**
  모델 계열을 중심으로 (기본값 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 역시 정식 출시됨), 기존
  DALL·E 2/3 콘텐츠를 대체했습니다. 주요 수정 사항:
  - `gpt-image` 모델은 이미지를 다음 형식으로 반환합니다: **base64 (`b64_json`)**, URL이 아닙니다. 모든 샘플을 다음을 사용하도록 업데이트했습니다:
    `base64.b64decode(...)` 다음을 다운로드하는 대신 `url` 사용 방식: `requests`.
  - 이미지 API 버전을 다음으로 올렸습니다: `2025-04-01-preview`.
  - 사실과 다른 "temperature" 섹션을 대체했습니다 (이미지 모델은 다음을 사용하지 않음: `temperature`) 그리고
    DALL·E 2 전용 이미지 <strong>변형</strong> 콘텐츠를 다음으로 대체했습니다: **이미지 편집** (마스크/인페인팅) 섹션.
  - 다음을 업데이트했습니다: `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, 두
    과제 노트북 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), 그리고 .NET `.dib` 노트북.

### 제거됨

- 더 이상 사용되지 않는 `python/aoai-app-variation.py` 및 `python/oai-app-variation.py` 샘플을 삭제했습니다
  (`images.create_variation` 는 DALL·E 2 전용이며 다음에서 지원되지 않음: `gpt-image`).
- 제거된 temperature 비교 섹션과 관련된 고아 이미지 자산 4개를 삭제했습니다
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 불필요한 `requests` 종속성을 레슨의 Python 샘플과 요구 사항에서 제거했습니다.

### 검증됨

- 다음을 실행했습니다: `aoai-app.py` 배포된 다음 모델을 대상으로 엔드투엔드 실행: `gpt-image-1.5` 모델. base64
  디코딩/저장 흐름이 PNG를 생성하는지 확인했습니다. 노트북이 유효한 JSON임을 확인했습니다.

## [2026-07-14] — 기본 모델 업데이트 및 추론 모델 가이드

### 변경됨

- **기본 채팅 모델 `gpt-4o-mini` → `gpt-5-mini`** 교육 과정의 실행 가능한 샘플 전반과
  문서 및 구성에서 변경했습니다. 이는 모델 수명 주기 상태에 따른 것입니다. Microsoft Foundry에서
  `gpt-4o-mini` (2026-10-01에 지원 종료) 및 전체 `gpt-4.1` 계열 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14에 지원 종료) 은 <strong>지원 중단 예정</strong>이며, 반면 **GPT-5 계열
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 은 정식 출시 상태입니다** (2027-02-06에 지원 종료). 업데이트한 항목:
  - `.env.copy`, `00-course-setup/03-providers.md` (권장 배포 및 `az cognitiveservices`
    배포 명령), 그리고 레슨 04, 06, 07, 15의 README.
  - 레슨 06의 Python 샘플 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 및 레슨 08 스크립트.
  - TypeScript / 레슨 06, 07, 11의 JavaScript 샘플 및 `.dib` .NET 노트북 대상:
    레슨 06 및 07.
  - 레슨 04, 06, 07, 11의 과제 노트북 (코드 셀), 그리고 `shared/python/api_utils.py`
    docstring 예제.
- **추론 모델 매개 변수 가이드 (신규).** `gpt-5-mini` 은 <em>추론</em> 모델입니다. 다음을 **지원하지 않습니다**
  지원 대상: `temperature`/`top_p`, 그리고 다음을 사용합니다: `max_completion_tokens` (채팅 완성) /
  `max_output_tokens` (Responses API) 대신: `max_tokens`. 이에 따라:
  - 다음을 제거했습니다: `temperature`/`top_p`/`max_tokens` 이제 기본값으로 다음을 사용하는 샘플에서 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, 레슨 15 RAG README).
  - 다음 **"추론 모델은 다음을 사용하지 않음: `temperature`"** 참고 사항을 레슨 06에 추가하여
    추론 모델은 다음으로 제어한다는 점을 설명했습니다: **프롬프트 엔지니어링 + 추론 제어** 다음 대신:
    샘플링 설정. 한편 `temperature`/`top_p` 은 추론 모델이 아닌 모델에서 계속 유효합니다
    (GPT-4.x, Mistral, Llama, Phi, 개방형 모델).
- **`gpt-5-mini` 은 파인 튜닝 튜토리얼에서 사용하지 않음 (레슨 18).** GPT-5는 다음만 지원합니다:
  강화 파인 튜닝 (RFT); 레슨 18의 지도 파인 튜닝 (SFT) 실습에서는 다음을 유지합니다:
  `gpt-4.1-mini`, SFT 지원/DPO.
- **Temperature 데모는 Llama 모델을 사용합니다.** 다음을 계속 가르치기 위해 `temperature` (추론 모델이
  거부하는 매개 변수), `Llama-3.3-70B-Instruct` 모델을 Foundry Models 엔드포인트를 통해 사용합니다. 새
  `AZURE_INFERENCE_CHAT_MODEL` 변수를 다음에 추가했습니다: `.env.copy`; 레슨 04의/06 `githubmodels` 노트북과
  다음 `06` `js-githubmodels` 샘플이 이를 읽고 (대체값: `Llama-3.3-70B-Instruct`) 기존의 다음
  `temperature`/`top_p`/`max_tokens` 데모를 유지합니다.
- **JS / GPT-5용으로 업데이트된 .NET 샘플.** 다음을 제거했습니다: `temperature`/`top_p`/`max_tokens` GPT-5
  샘플에서 (`06` `recipe-app` TypeScript, `06` `.dib` .NET - 다음도 올림: `MaxOutputTokenCount`
  추론 출력이 잘리지 않도록). `06` `js-githubmodels` 샘플은 이제 다음을 유지하기 위해 Llama를 사용합니다:
  temperature 데모. `.dib` 에는 다음 설명이 있습니다: `Azure.AI.Inference` + Llama 모델을 사용하면 다음을
  시연할 수 있음: `Temperature` .NET에서.
- 다음을 유지했습니다: `gpt-4o-mini` / `gpt-5-mini` 여전히 정확한 경우: `tiktoken` 토큰 인코딩
  참조, 모델 카탈로그 가용성 목록 및 레슨 02 음성 모델 (`gpt-4o-transcribe`).
- 레슨 20 (Mistral) 및 21 (Meta) 샘플은 다음을 유지합니다: `temperature`/`max_tokens` 대상 모델이 다음이기 때문입니다:
  Mistral/Llama 모델은 해당 매개 변수를 지원합니다.

## [2026-07-06] — 콘텐츠 최신화

2026년에도 교육 과정의 정확성을 유지하기 위한 전반적인 갱신: 최신 API, 현재 제품 이름 및
모델 이름, 업데이트된 공급자 가이드, 새로운 개발자 경험 도구.

### 추가됨

- **Microsoft Agent Framework** 섹션을 다음 레슨에 추가했습니다: `17-ai-agents` 단일 채팅 에이전트,
  도구/함수 호출, Azure OpenAI (Microsoft Foundry) 구성 및 다중 에이전트
  워크플로 오케스트레이션을 다룹니다 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 오프라인 / 온디바이스 공급자로 문서화했습니다 (Ollama와 함께) 위치:
  `00-course-setup/03-providers.md` 및 레슨 `19-slm`.
- **지속적 통합 워크플로**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (유지 관리 중인 다음에 필수 적용: `shared/`
    모듈, 나머지 교육 과정에는 권고 수준으로 적용), 권고 수준의 ESLint 검사 및 pytest 작업.
  - `.github/workflows/security.yml` — CodeQL 분석 (Python + JavaScript/TypeScript) 및
    끌어오기 요청에 대한 종속성 검토.
- **테스트 스위트** 위치: `tests/` — 공유 유틸리티 모듈을 다루는 pytest 테스트 41개.
- **Azure OpenAI → Responses API 마이그레이션 스킬** 위치:
  `.github/skills/azure-openai-to-responses/` API 마이그레이션 지침으로 사용됩니다.

### 변경됨

- **Chat Completions API → Responses API** 모든 Python 및 TypeScript 채팅 샘플에 적용했습니다
  (`client.responses.create(...)` → `response.output_text`), 레슨 04, 06, 07, 11,
  15, 18 및 해당 README 포함.
- **GitHub Models → Microsoft Foundry Models** 문장, 링크, 샘플 전반에서 GitHub Models
  은 2026년 7월 말에 서비스 종료 예정이며, 이제 샘플은 Microsoft Foundry 모델 카탈로그를 가리키고
  해당 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 환경 변수를 사용합니다.
- **`.env.copy`, `AGENTS.md`및 공급자 문서는** Azure OpenAI가 이제 Microsoft Foundry의 일부임을 반영하도록 업데이트되었으며, 기본 API 버전도 상향되었습니다
  Microsoft Foundry의 `2024-10-21`.
- **TypeScript 샘플** (강의 06, 07, 08, 11) 더 이상 사용되지 않는 `@azure/openai`
  베타 SDK에서 `openai` 패키지로 마이그레이션되었습니다 (채팅 앱은 Responses API를 사용하고 검색 앱은
  임베딩 클라이언트를 사용합니다).
- **.NET 노트북** (`dotnet/*.dib`) 을 표준화했습니다 `Azure.AI.OpenAI` **2.1.0**: 강의 06과 07
  은 다음을 사용하고 `ChatClient` API를 사용하며, 강의 08은 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)을,
  강의 09는 `ImageClient` (`GenerateImage`) 을 사용하며 `gpt-image-1`기존
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` 을 대체합니다 `1.0.0-beta.9`.
- **제품명 현대화**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (강의 14, 16, 17) 및 "Bing" → **Microsoft Copilot** (강의 12)에서 이 명칭은 다음을 가리켰습니다
  현재 제품
- **DevContainer** (`.devcontainer/`) 에 이제 Pylance, Black, Ruff, ESLint, Prettier 및 Copilot
  확장 기능이 포함되며, 저장 시 서식 지정 기능을 활성화하고 `ruff`, `black`, `mypy`을 설치하므로 `pytest` CI
  검사를 로컬에서 재현할 수 있습니다.
- **이미지 생성** (강의 09) 에서는 Azure용 `gpt-image-1` 을 권장합니다 (Azure 카탈로그에서 제외된
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 완료된 작업을 반영하도록 업데이트되었습니다 (API 마이그레이션, CI,
  DevContainer, 테스트) 및 최신 정보 (번역은 자동으로 다음에 의해 생성됩니다
  Azure Co-op Translator입니다. Assistants API는 Responses API로 대체되었습니다).

### 수정 사항

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 이제 다음을 반환합니다
  공백만 포함된 입력에 대해 "너무 짧음" 오류를 발생시키는 대신 빈 문자열을 반환합니다 (와 일치합니다
  `None` 경우). 새 테스트 스위트에서 확인하고 테스트를 추가했습니다.
- **강의 09 이미지 샘플** — 실제 버그 수정: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  및 다음을 가렸던 변수 `openai` 모듈
- **강의 15 RAG 노트북** — 클라이언트 설정을 수정하고, 제거된 `DataFrame.append`
  를 다음으로 대체했으며 `pd.concat`기존 SDK 사용 방식을 현대화했습니다.
- 더 이상 사용되지 않는 / 서비스 종료된 모델 이름 (`gpt-3.5-turbo`, `gpt-35-turbo`) 으로 대체했습니다 `gpt-4o-mini`
  활성 샘플에서 사용되는 이름으로 대체했습니다. 강의 18의 과거 미세 조정 결과는 그대로 보존하고 주석을 추가했습니다
  다시 작성하지 않았습니다

### 더 이상 사용되지 않는 / 참고 사항

- **Microsoft Foundry Models 샘플** 을 사용하는 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` 그리고 `js-githubmodels` 샘플과 강의 19, 20,
  및 21은 Responses API를 **지원하지 않는 Model Inference API를 계속 사용합니다** 지원합니다. 이들은
  의도적으로 해당 SDK를 계속 사용합니다.
- `AzureOpenAI()` 여전히 적절한 경우에는 의도적으로 유지됩니다 (임베딩 및 이미지 생성),
  해당 워크플로는 Responses API 마이그레이션에 포함되지 않기 때문입니다.
- `text-embedding-ada-002` 미리 계산된 임베딩 인덱스가 참조하는 경우에는 해당 참조를 유지합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->