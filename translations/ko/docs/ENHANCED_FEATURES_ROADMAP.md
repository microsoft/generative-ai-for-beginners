# 기능 및 개선 로드맵

이 문서는 종합적인 코드 검토와 업계 모범 사례 분석을 바탕으로 Generative AI for Beginners 커리큘럼에 권장되는 기능 및 개선 사항을 설명합니다.

## 요약

코드베이스의 보안, 코드 품질 및 교육 효과를 분석했습니다. 이 문서에서는 즉시 수정할 사항, 단기 개선 사항 및 향후 개선 사항을 권장합니다.

---

## 1. 보안 강화 (우선순위: 매우 중요)

### 1.1 즉시 수정 사항 (완료)

| 문제 | 영향을 받는 파일 | 상태 |
|-------|----------------|--------|
| 하드코딩된 SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | 수정 완료 |
| 환경 변수 검증 누락 | 여러 JS/TS 파일 | 수정 완료 |
| 안전하지 않은 함수 호출 | `11-integrating-with-function-calling/js-githubmodels/app.js` | 수정 완료 |
| 파일 핸들 누수 | `08-building-search-applications/scripts/` | 수정 완료 |
| 요청 시간 제한 누락 | `09-building-image-applications/python/` | 수정 완료 |

### 1.2 추가 권장 보안 기능

1. **요청 제한 예제**
   - API 호출에 요청 제한을 구현하는 방법을 보여 주는 예제 코드 추가
   - 지수 백오프 패턴 시연

2. **API 키 순환**
   - API 키 순환 모범 사례 문서 추가
   - Azure Key Vault 또는 유사한 서비스를 사용하는 예제 포함

3. **콘텐츠 안전성 통합**
   - Azure Content Safety API를 사용하는 예제 추가
   - 입력 및/출력 조정 패턴 시연

---

## 2. 코드 품질 개선

### 2.1 추가된 구성 파일

| 파일 | 용도 |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript 린팅 규칙 |
| `.prettierrc` | 코드 서식 표준 |
| `pyproject.toml` | Python 도구 구성 (Black, Ruff, mypy) |

### 2.2 생성된 공유 유틸리티

새 `shared/python/` 모듈에 포함된 기능:
- `env_utils.py` 환경 변수 처리
- `input_validation.py` 입력 검증 및 정제
- `api_utils.py` 안전한 API 요청 래퍼

### 2.3 권장 코드 개선 사항

1. **타입 힌트 적용 범위**
   - 모든 Python 파일에 타입 힌트 추가
   - 모든 TS 프로젝트에서 엄격한 TypeScript 모드 활성화

2. **문서화 표준**
   - 모든 Python 함수에 독스트링 추가
   - 모든 JavaScript/TypeScript 함수에 JSDoc 주석 추가

3. **테스트 프레임워크**
   - pytest 구성 및 예제 테스트 추가 _(완료: pytest 구성은 `pyproject.toml`에 있음; 공유 유틸리티의 예제 테스트는 [`tests/`](../../../tests) CI에서 실행)_
   - JavaScript용 Jest 구성 추가/TypeScript

---

## 3. 교육적 개선

### 3.1 새로운 강의 주제

1. **AI 애플리케이션 보안** (제안 강의 22)
   - 프롬프트 인젝션 공격 및 방어
   - API 키 관리
   - 콘텐츠 조정
   - 요청 제한 및 악용 방지

2. **프로덕션 배포** (제안 강의 23)
   - Docker를 사용한 컨테이너화
   - CI/CD 파이프라인
   - 모니터링 및 로깅
   - 비용 관리

3. **고급 RAG 기법** (제안 강의 24)
   - 하이브리드 검색 (키워드 + 시맨틱)
   - 재순위 지정 전략
   - 멀티모달 RAG
   - 평가 지표

### 3.2 기존 강의 개선

| 강의 | 권장 개선 사항 |
|--------|------------------------|
| 06 - 텍스트 생성 | 스트리밍 응답 예제 추가 |
| 07 - 채팅 애플리케이션 | 대화 메모리 패턴 추가 |
| 08 - 검색 애플리케이션 | 벡터 데이터베이스 비교 추가 |
| 09 - 이미지 생성 | 이미지 편집 및/변형 예제 추가 |
| 11 - 함수 호출 | 병렬 함수 호출 추가 |
| 15 - RAG | 청킹 전략 비교 추가 |
| 17 - AI 에이전트 | 멀티 에이전트 오케스트레이션 추가 |

---

## 4. API 현대화

### 4.1 더 이상 사용되지 않는 API 패턴 (마이그레이션 완료)

모든 Python 및 TypeScript <strong>채팅</strong> 샘플을 Chat Completions API에서 **Responses API로 마이그레이션했습니다.** (`client.responses.create(...)` → `response.output_text`).

| 이전 패턴 | 새 패턴 | 상태 |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (채팅) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | 완료 |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | 완료 |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` 패키지 `client.responses.create()` → `response.output_text` | 완료 |
| `df.append()` (pandas) | `pd.concat()` | 완료 |

> **참고:** 베타 `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) 는 2026-08-26에 지원 종료되었습니다. 이제 Microsoft Foundry Models 샘플은 Foundry 엔드포인트에서 `openai` SDK를 사용합니다. `/openai/v1/` 엔드포인트: `client.responses.create()` 등 OpenAI 모델의 경우 `gpt-5-mini`및 `client.chat.completions.create()` 비 OpenAI 모델의 경우 (예: Llama) 그리고 `temperature` 데모. `AzureOpenAI()` 유효한 경우에는 의도적으로 유지됩니다 (임베딩 및 이미지 생성).

### 4.2 시연할 새로운 API 기능

1. **구조화된 출력** (OpenAI)
   - JSON 모드
   - 엄격한 스키마를 사용하는 함수 호출

2. **비전 기능**
   - GPT-4o를 사용한 이미지 분석 (비전)
   - 멀티모달 프롬프트

3. **Responses API 기본 제공 도구** (기존 Assistants API를 대체합니다)
   - 코드 인터프리터
   - 파일 검색
   - 웹 검색 및 사용자 지정 도구

---

## 5. 인프라 개선

### 5.1 CI/CD 개선

다음에서 구현됨 [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python 린팅/서식 지정 (Ruff + Black) 은 **유지 관리되는** 유틸리티 모듈에서 적용되며 `shared/` 실행됩니다 **권고 사항으로** 나머지 커리큘럼 전체에 적용되며, JavaScript/TypeScript에는 권고 사항으로 ESLint 검사를 수행합니다. 예시 기준은 다음과 같습니다:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 보안 검사

다음에서 구현됨 [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): Python 및 JavaScript용 CodeQL 분석/TypeScript (푸시, 풀 리퀘스트 및 주간 일정에 따라 실행) 그리고 풀 리퀘스트에서 종속성 검토를 수행합니다. 예시 기준은 다음과 같습니다:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. 개발자 경험 개선

### 6.1 DevContainer 개선

다음에서 구현됨 [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) 및 [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): 컨테이너에 이제 Pylance, Black 포매터, Ruff, ESLint, Prettier 및 Copilot 확장이 포함됩니다. 저장 시 서식을 지정하도록 저장소의 Black/Prettier 구성에 연결하고 개발자 도구를 설치합니다 (`ruff`, `black`, `mypy`, `pytest`) 따라서 [코드 품질 워크플로](../../../.github/workflows/code-quality.yml) 를 로컬에서 재현할 수 있습니다. `mcr.microsoft.com/devcontainers/universal` 기본 이미지에 Python과 Node가 이미 포함되어 있으므로 추가 기능은 필요하지 않습니다. 예시 기준은 다음과 같습니다:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 대화형 플레이그라운드

다음 추가를 고려하세요:
- API 키가 미리 입력된 Jupyter 노트북 (환경 변수를 통해)
- Gradio/시각적 학습자를 위한 Streamlit 데모
- 지식 평가를 위한 대화형 퀴즈

---

## 7. 다국어 지원

### 7.1 현재 언어 지원 범위

| 기술 | 적용된 강의 | 상태 |
|------------|-----------------|--------|
| Python | 전체 | 완료 |
| TypeScript | 06-09, 11 | 일부 |
| JavaScript | 06-08, 11 | 일부 |
| .NET/C# | 일부 | 일부 |

### 7.2 권장 추가 사항

1. **Go** - AI 분야에서 성장 중인/ML 도구
2. **Rust** - 성능이 중요한 애플리케이션
3. **Java/Kotlin** - 엔터프라이즈 애플리케이션

---

## 8. 성능 최적화

### 8.1 코드 수준 최적화

1. **비동기/Await 패턴**
   - 일괄 처리를 위한 비동기 예제 추가
   - 동시 API 호출 시연

2. **캐싱 전략**
   - 임베딩 캐싱 예제 추가
   - 응답 캐싱 패턴 시연

3. **토큰 최적화**
   - tiktoken 사용 예제 추가
   - 프롬프트 압축 기법 시연

### 8.2 비용 최적화 예제

다음을 보여 주는 예제 추가:
- 작업 복잡도에 따른 모델 선택
- 토큰 효율을 위한 프롬프트 엔지니어링
- 대량 작업을 위한 일괄 처리

---

## 9. 접근성 및 국제화

### 9.1 현재 번역 상태

모든 번역은 <strong>완료되었으며</strong> 다음 도구를 통해 자동으로 생성됩니다: [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst). 이 도구는 커리큘럼의 50개 이상의 언어 버전을 생성하고 영어 원문과 동기화된 상태로 유지합니다. 번역된 콘텐츠는 `translations/` 에, 현지화된 이미지는 `translated_images/`에 저장됩니다. 지원되는 언어의 전체 목록은 저장소 README 상단에 게시되어 있습니다.

| 항목 | 상태 |
|--------|--------|
| 번역 범위 | 완료 — 50개 이상의 언어, 모든 강의 |
| 번역 방식 | 자동화: [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| 영어 원문과 동기화 유지 | 예 — 자동으로 다시 생성 |

### 9.2 접근성 개선

1. 모든 이미지에 대체 텍스트 추가
2. 코드 샘플에 적절한 구문 강조 표시 적용
3. 모든 동영상 콘텐츠에 자막 추가
4. 색상 대비가 WCAG 지침을 충족하는지 확인

---

## 10. 구현 우선순위

### 1단계: 즉시 (1~2주차)
- [x] 중요한 보안 문제 수정
- [x] 코드 품질 구성 추가
- [x] 공유 유틸리티 생성
- [x] 보안 지침 문서화

### 2단계: 단기 (3~4주차)
- [x] 더 이상 사용되지 않는 API 패턴 업데이트 (Chat Completions → Responses API, Python + TypeScript)
- [ ] 모든 Python 파일에 타입 힌트 추가 (유지 관리되는 `shared/` 모듈에는 완료되어 있으며, 강의 샘플은 간단하게 유지)
- [x] CI/코드 품질을 위한 CD 워크플로 추가
- [x] 보안 검사 워크플로 생성

### 3단계: 중기 (2~3개월차)
- [ ] 새 보안 강의 추가
- [ ] 프로덕션 배포 강의 추가
- [x] DevContainer 설정 개선
- [ ] 대화형 데모 추가

### 4단계: 장기 (4개월 차 이상)
- [ ] 고급 RAG 강의 추가
- [ ] 언어 지원 범위 확대
- [ ] 종합 테스트 스위트 추가
- [ ] 인증 프로그램 생성

---

## 결론

이 로드맵은 Generative AI for Beginners 커리큘럼을 개선하기 위한 체계적인 접근 방식을 제공합니다. 보안 문제를 해결하고, API를 현대화하며, 교육 콘텐츠를 추가하면 이 과정을 통해 학생들이 실제 AI 애플리케이션 개발을 더욱 잘 준비할 수 있습니다.

질문이나 기여 사항이 있으면 GitHub 저장소에 이슈를 등록해 주세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->