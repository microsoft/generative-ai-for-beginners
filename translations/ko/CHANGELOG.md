# 변경 기록

Generative AI for Beginners 교육 과정의 주목할 만한 모든 변경 사항을 이 파일에 기록합니다.

형식은 [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)의 형식을 따릅니다. 이 과정은
버전이 지정된 소프트웨어 패키지가 아니라 학습 과정이므로 항목을 날짜별로 그룹화했습니다.

## [2026-12-04] — Lesson 17 에이전트 개발 새로 고침

### 변경 사항

- 기존
  executor 및 연구 프로젝트 튜토리얼을 Foundry Models, 관리형 에이전트
  수명 주기, 도구 권한, 관찰 가능성 및 교육 스타트업 워크플로로 대체하고 Microsoft Agent Framework를 Lesson 17의 기본 프레임워크로 지정했습니다.
- Entra ID, 형식화된 도구
  및 유지되는 세션을 사용하는 Python 3.11+ 샘플과 동등한 .NET 샘플을 추가하고, 공통 설정 안내와 이미지 대체 텍스트를 업데이트했습니다.
- 워크플로 재생성을 위해 생성된 번역과 이미지 메타데이터에 플래그를 지정했습니다.
  번역된 파일은 변경하지 않았습니다.

## [2026-11-03] — 사용 중단된 Azure AI Inference SDK에서 이전

### 변경 사항

- 베타 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK는
  [2026-08-26에 사용 중단되었습니다](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  lessons 04, 06, 07, 08, 11 및 21의 Microsoft Foundry Models 샘플은 (`githubmodels-*` 및
  `js-githubmodels`) 이제 안정 버전 `openai` SDK를 Foundry `/openai/v1/` 엔드포인트에서 사용합니다:
  `client.responses.create()` 의 `gpt-5-mini`및 `client.chat.completions.create()` 의
  Llama `temperature` 데모와 Lesson 21의 Llama 모델. Lesson 11의 JS 도구 호출 샘플은 이제
  Responses API `function_call` / `function_call_output` 항목을 사용합니다.
- `AZURE_INFERENCE_ENDPOINT` 이제 Foundry 리소스 기본 URL입니다
  (`https://<resource-name>.services.ai.azure.com`접미사 없이 `/models` 접미사를)하고, 샘플에서 추가합니다 `/openai/v1/`.
- 제거했습니다 `azure-ai-inference` 에서 `requirements.txt`, `pyproject.toml`및 개발 컨테이너
  환경, 그리고 `@azure-rest/ai-inference` / `@azure/core-auth` 루트 및
  `js-githubmodels` `package.json` 파일에서 제거했습니다. Python 최소 버전을 `openai` 로 높였습니다 `>=1.66.0` (Responses API).

## [2026-07-16] — 콘텐츠 검증 + Lesson 09 이미지 에셋

### 변경 사항

- **Lesson 10 (로우코드 AI 앱):** 에서 더 이상 사용되지 않는 링크 두 개를 업데이트했습니다 `docs.microsoft.com/powerapps/...` Dataverse
  현재 유효한 `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (실제로 확인된).
- **Lesson 17 (AI 에이전트):** 에서 오래된 모델 예제와 (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) Agent Framework 샘플의 플레이스홀더 배포 이름을 현대화했습니다
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **루트 `README.md`:** 에서 누락된 `?WT.mc_id=academic-105485-koreyst` 추적 ID를
  *Microsoft for Startups* 링크에 추가했습니다.
- **Lesson 09 이미지 에셋** 을 다음 모델을 사용해 다시 생성했습니다 `gpt-image` 모델: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`그리고
  `images/startup.png` (편집 예제의 원본/및 결과 이미지 쌍은 실제
  `client.images.edit` 생성 마스크를 사용한 호출로 만들었습니다).

### 검증

- lessons 01, 03, 05, 12, 14 및 16의 README를 감사했으며 모두 최신 상태입니다 (올바른 Microsoft Foundry
  명명 규칙 및 링크를 사용합니다)필요한 변경 사항은 없습니다.
- 저장소 내 Markdown 파일 41개 전체를 검증했습니다 (번역 제외) 대상으로
  사용 중단된 문서 경로, `/en-us/` Microsoft 로캘, 오래된 제품/모델 이름, 누락된 추적
  ID 및 잘못된 상대 링크를 확인했습니다/이미지. 유일하게 *Microsoft for Startups* 추적 ID 누락은 조치가 필요했고
  나머지 플래그는 모두 오탐으로 확인했습니다 (자동 생성된 번역 링크,
  주석 처리된 플레이스홀더 및 타사 `/en/` 구조 URL).

## [2026-07-15] — Lesson 09 (이미지 애플리케이션) GPT 이미지 모델로 다시 작성

### 변경 사항

- **Lesson 09 「이미지 생성 애플리케이션 빌드」를"** 현재 **`gpt-image`**
  모델 제품군을 중심으로 (기본값으로 **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` 도 GA 상태임)에 따라 다시 작성하여
  기존 DALL·E 2/및 3 콘텐츠를 대체했습니다. 주요 수정 사항:
  - `gpt-image` 모델은 이미지를 **base64로 (`b64_json`)**, 반환하며 URL로 반환하지 않습니다. 모든 샘플을 다음을 사용하도록 업데이트했습니다
    `base64.b64decode(...)` 을 다운로드하는 대신 `url` 을 사용하도록 `requests`.
  - 이미지 API 버전을 높였습니다 `2025-04-01-preview`.
  - 사실과 다른 「temperature」 섹션을 (이미지 모델은 사용하지 않으므로 `temperature`) 및
    DALL·E-2 전용 이미지 <strong>변형</strong> 콘텐츠를 **이미지 편집** (마스크/인페인팅) 섹션으로 대체했습니다.
  - 업데이트했습니다 `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`모두
    과제용 노트북 (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)및 .NET `.dib` 노트북을

### 제거

- 더 이상 사용되지 않는 `python/aoai-app-variation.py` 및 `python/oai-app-variation.py` 샘플을 삭제했습니다
  (`images.create_variation` 은 DALL·E-2 전용이며 지원되지 않습니다 `gpt-image`).
- 제거된 temperature 비교 섹션과 관련된 고립된 이미지 에셋 4개를 삭제했습니다
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- 불필요한 `requests` Lesson의 Python 샘플 및 requirements에서 종속성을 제거했습니다.

### 검증

- 실행했습니다 `aoai-app.py` 배포된 `gpt-image-1.5` 모델에서 엔드 투 엔드로 테스트하고 base64
  디코딩/및 저장 흐름이 PNG를 생성함을 확인했습니다. 노트북이 유효한 JSON임을 확인했습니다.

## [2026-07-14] — 기본 모델 업데이트 + 추론 모델 안내

### 변경 사항

- **기본 채팅 모델 `gpt-4o-mini` → `gpt-5-mini`** 과정의 실행 가능한 샘플 전반에서
  문서 및 구성을 업데이트했습니다. 이는 모델 수명 주기 상태에 따른 것입니다. Microsoft Foundry에서
  `gpt-4o-mini` (은 2026-10-01에 사용 중단되고) 전체 `gpt-4.1` 제품군은 (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`2026-10-14에 사용 중단되지만) 반면 **사용 중단 예정이며**, 은 **GPT-5 제품군
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) 정식 출시되었습니다** (은 2027-02-06에 사용 중단됩니다)업데이트 항목:
  - `.env.copy`, `00-course-setup/03-providers.md` (권장 배포 및 `az cognitiveservices`
    배포 명령)및 lessons 04, 06, 07, 15의 README.
  - Lesson 06의 Python 샘플 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) 및 Lesson 08 스크립트.
  - TypeScript / lessons 06, 07, 11의 JavaScript 샘플 및 `.dib` 다음 .NET 노트북
    lessons 06 및 07.
  - lessons 04, 06, 07 및 11의 과제 노트북 (코드 셀)및 `shared/python/api_utils.py`
    독스트링 예제.
- **추론 모델 매개변수 안내 (새).** `gpt-5-mini` 은 <em>추론</em> 모델이므로 <strong>을</strong>
  지원하지 않으며 `temperature`/`top_p`을 사용하고 `max_completion_tokens` (채팅 완성) /
  `max_output_tokens` (Responses API) 대신 `max_tokens`을 사용합니다. 이에 따라:
  - 제거했습니다 `temperature`/`top_p`/`max_tokens` 이제 기본값으로 `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`을 사용하는 샘플 및 Lesson 15 RAG README에서).
  - 추가했습니다 **"추론 모델은 `temperature`"** 이라는 안내를 Lesson 06에 추가하여 다음을 설명합니다
    추론 모델은 다음을 사용해 제어합니다 **프롬프트 엔지니어링 + 추론 제어** 를 사용하며
    샘플링 설정은 사용하지 않습니다. 한편 `temperature`/`top_p` 은 비추론 모델에서 계속 유효합니다
    (GPT-4.x, Mistral, Llama, Phi, 오픈 모델).
- **`gpt-5-mini` 은 미세 조정 튜토리얼에서 사용되지 않습니다 (Lesson 18).** GPT-5는
  강화 미세 조정 (RFT)만 지원합니다. Lesson 18의 지도 미세 조정 (SFT) 워크스루에서는 계속
  `gpt-4.1-mini`을 사용하며, 이는 SFT를 지원합니다/DPO.
- **temperature 데모는 Llama 모델을 사용합니다.** 추론 모델이 `temperature` (어떤
  을 거부하는지)가르치는 내용을 유지하기 위해 `Llama-3.3-70B-Instruct` Foundry Models 엔드포인트를 통해 모델을 사용합니다. 새 변수를 추가했습니다
  `AZURE_INFERENCE_CHAT_MODEL` 에 `.env.copy`Lesson 04의/06 `githubmodels` 노트북 및
  의 `06` `js-githubmodels` 샘플은 해당 값을 읽고 (값이 없으면 `Llama-3.3-70B-Instruct`) 을 사용하며 데모를
  `temperature`/`top_p`/`max_tokens` 유지합니다.
- **JS / 및 .NET 샘플을 GPT-5에 맞게 업데이트했습니다.** 제거했습니다 `temperature`/`top_p`/`max_tokens` GPT-5
  샘플에서 (`06` `recipe-app` TypeScript, `06` `.dib` .NET에서는 추론 출력이 잘리지 않도록 `MaxOutputTokenCount`
  를 늘렸습니다). `06` `js-githubmodels` 샘플에서는 Llama를 사용해
  temperature 데모를 유지합니다. .NET의 `.dib` 노트에는 다음과 같이 설명합니다 `Azure.AI.Inference` + Llama 모델이
  을 보여 주는 방법입니다 `Temperature` .
- 유지했습니다 `gpt-4o-mini` / `gpt-5-mini` 정확하게 유효한 경우: `tiktoken` 토큰 인코딩
  참조, 모델 카탈로그 가용성 목록 및 Lesson 02의 음성 모델 (`gpt-4o-transcribe`).
- Lesson 20의 (Mistral) 및 21의 (Meta) 샘플은 `temperature`/`max_tokens` 을 유지합니다. 해당 샘플은
  Mistral/및 해당 매개변수를 지원하는 Llama 모델을 대상으로 하기 때문입니다.

## [2026-07-06] — 콘텐츠 현대화 새로 고침

2026년 기준에 맞춰 과정의 정확성을 유지하기 위한 광범위한 업데이트: 최신 API, 현재 제품명 및
모델명, 업데이트된 공급자 안내 및 새로운 개발자 경험 도구.

### 추가

- **Microsoft Agent Framework** 섹션을 Lesson `17-ai-agents` 에 추가하여 단일 채팅 에이전트,
  도구/함수 호출, Azure OpenAI (Microsoft Foundry) 구성 및 다중 에이전트
  워크플로 오케스트레이션을 다룹니다 (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** 오프라인 / 온디바이스 공급자로 문서화했습니다 (Ollama와 함께) 및 Lesson
  `00-course-setup/03-providers.md` 에 추가했습니다 `19-slm`.
- **지속적 통합 워크플로**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (유지 관리되는 `shared/`
    모듈에 적용하고, 과정의 나머지 부분에는 권고 사항으로 적용했습니다). 권고 ESLint 검사 및 pytest 작업도 추가했습니다.
  - `.github/workflows/security.yml` — CodeQL 분석 (Python + JavaScript/TypeScript) 및
    풀 리퀘스트의 종속성 검토.
- **테스트 모음** 아래의 `tests/` — 공유 유틸리티 모듈을 대상으로 pytest 테스트 41개를 작성했습니다.
- **Azure OpenAI → Responses API 마이그레이션 기술** 아래의
  `.github/skills/azure-openai-to-responses/` API 마이그레이션 안내에 사용했습니다.

### 변경 사항

- **Chat Completions API → Responses API** 모든 Python 및 TypeScript 채팅 샘플에 적용했습니다
  (`client.responses.create(...)` → `response.output_text`)lessons 04, 06, 07, 11을 포함하여
  15 및 18과 해당 README에도 적용했습니다.
- **GitHub Models → Microsoft Foundry Models** 본문, 링크 및 샘플 전반에서
  GitHub Models는 2026년 7월 말에 서비스가 종료됩니다. 샘플은 이제 Microsoft Foundry 모델 카탈로그를 가리키며
  다음 `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` 환경 변수.
- **`.env.copy`, `AGENTS.md`, 공급자 문서도** Azure OpenAI가 이제 Microsoft Foundry의 일부임을 반영하도록 업데이트되었으며
  기본 API 버전이 다음으로 변경되었습니다 `2024-10-21`.
- **TypeScript 샘플** (레슨 06, 07, 08, 11) 더 이상 사용되지 않는 SDK에서 마이그레이션되었습니다 `@azure/openai`
  베타 SDK에서 `openai` 패키지로 (채팅 앱은 Responses API를 사용하고 검색 앱은 다음을 사용합니다
  임베딩 클라이언트).
- **..NET 노트북** (`dotnet/*.dib`) 다음을 표준으로 사용하도록 통일되었습니다 `Azure.AI.OpenAI` **2.1.0**: 레슨 06과 07
  다음을 사용합니다 `ChatClient` API를 사용하고, 레슨 08은 다음을 사용하며 `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), 그리고
  레슨 09는 다음을 사용합니다 `ImageClient` (`GenerateImage`) 다음을 사용하여 `gpt-image-1`기존의 다음을 대체합니다
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` 에서 `1.0.0-beta.9`.
- **제품명 현대화**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (레슨 14, 16, 17) 및 "Bing" → **Microsoft Copilot** (레슨 12)에서 해당 제품을 가리켰던 경우
  현재 제품명으로 업데이트했습니다.
- **DevContainer** (`.devcontainer/`) 이제 Pylance, Black, Ruff, ESLint, Prettier 및 Copilot을 포함합니다
  확장 프로그램을 설치하고, 저장 시 서식 지정을 활성화하며 `ruff`, `black`, `mypy`, 그리고 `pytest` CI
  검사를 로컬에서 재현할 수 있습니다.
- **이미지 생성** (레슨 09) Azure용으로 권장합니다 `gpt-image-1` Azure용 (Azure 카탈로그에서 제거된
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** 완료된 작업을 반영하도록 업데이트되었습니다 (API 마이그레이션, CI,
  DevContainer, 테스트) 및 최신 정보 (번역은 다음을 사용해 자동으로 생성됩니다
  Azure Co-op Translator. Assistants API는 Responses API로 대체되었습니다).

### 수정 사항

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` 이제 다음을 반환합니다
  공백만 있는 입력에 대해 "너무 짧음" 오류를 발생시키는 대신 빈 문자열을 반환합니다 (다음과 일치합니다
  `None` 경우). 새 테스트 모음에서 발견하고 테스트를 추가했습니다.
- **레슨 09 이미지 샘플** — 실제 버그를 수정했습니다: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  그리고 다음을 가리던 변수 `openai` 모듈.
- **레슨 15 RAG 노트북** — 클라이언트 설정을 수정하고, 제거된 항목을 다음으로 교체했습니다 `DataFrame.append`
  다음으로 `pd.concat`레거시 SDK 사용 방식도 현대화했습니다.
- 사용 중단된 / 지원 종료된 모델 이름은 (`gpt-3.5-turbo`, `gpt-35-turbo`) 다음으로 교체했습니다 `gpt-4o-mini`
  활성 샘플에서 사용되는 모델 이름으로 교체했습니다. 레슨 18의 과거 파인 튜닝 결과는 보존하고 주석을 추가했습니다
  다시 작성하지 않고 보존했습니다.

### 사용 중단된 / 참고 사항

- **Microsoft Foundry Models 샘플** 다음을 사용하는 `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` 그리고 `js-githubmodels` 샘플과 레슨 19, 20,
  및 21은 Model Inference API를 계속 사용합니다. 이 API는 <strong>지원하지</strong> 않습니다. 이 샘플들은
  의도적으로 해당 SDK를 계속 사용합니다.
- `AzureOpenAI()` 여전히 적절한 경우 의도적으로 유지됩니다 (임베딩 및 이미지 생성),
  이러한 워크플로는 Responses API 마이그레이션에 포함되지 않기 때문입니다.
- `text-embedding-ada-002` 미리 계산된 임베딩 인덱스가 해당 항목에 의존하는 경우 참조를 유지합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->