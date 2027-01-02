# AGENTS.md

## 프로젝트 개요

이 저장소에는 생성형 AI의 기초와 애플리케이션 개발을 가르치는 21개 강의로 구성된 포괄적인 교육 과정이 있습니다. 초보자를 대상으로 하며 기본 개념부터 프로덕션 환경에 바로 사용할 수 있는 애플리케이션 구축까지 다룹니다.

**주요 기술:**
- Python 3.12 이상 (Python 3.14.11 권장) 라이브러리 포함: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js 및 라이브러리를 사용하는 JavaScript: `openai` (Azure OpenAI 및 Microsoft Foundry Models(모두 다음을 통해 사용) `/openai/v1/` 엔드포인트)
- 베타 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK는 2026-08-26에 지원이 종료되었으므로 사용하지 마세요. Foundry `openai` 엔드포인트를 대상으로 하는 SDK를 사용하세요 `/openai/v1/` 대신
- Azure OpenAI Service, OpenAI API 및 Microsoft Foundry Models (GitHub Models는 2026년 7월 말에 지원이 종료되었습니다)
- 대화형 학습을 위한 Jupyter Notebooks
- 일관된 개발 환경을 위한 Dev Containers

**저장소 구조:**
- 번호가 매겨진 21개의 강의 디렉터리 (00-21) 각각 README, 코드 예제 및 과제가 포함되어 있음
- 여러 구현: Python, TypeScript, 그리고 경우에 따라 .NET 예제
- 40개 이상의 언어 버전이 있는 번역 디렉터리
- 중앙 집중식 구성 `.env` 파일 (을 `.env.copy` 템플릿으로 사용)

## 설정 명령

### 초기 저장소 설정

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python 환경 설정

새 환경에는 Python 3.14.11을 사용하세요. 최소 지원 버전은 Python 3.12입니다.
각자 별도의 requirements 파일이 있는 강의는 각각 별도의 환경을 만드세요.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript 설정

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container 설정 (권장)

저장소에는 다음 구성이 포함되어 있습니다 `.devcontainer` GitHub Codespaces 또는 VS Code Dev Containers용 구성:

1. GitHub Codespaces에서 저장소를 열거나 Dev Containers 확장 프로그램을 사용해 VS Code에서 여세요
2. Dev Container가 자동으로 다음 작업을 수행합니다:
   - 다음에서 Python 종속성 설치 `requirements.txt`
   - 생성 후 스크립트 실행 (`.devcontainer/post-create.sh`)
   - Jupyter 커널 설정

## 개발 워크플로

### 환경 변수

API 액세스가 필요한 모든 강의에서는 다음에 정의된 환경 변수를 사용합니다 `.env`:

- `OPENAI_API_KEY` - OpenAI API용
- `OPENAI_IMAGE_MODEL` - 선택 사항인 OpenAI 이미지 스냅샷 직접 재정의 (기본값: `gpt-image-2.5-flare-2026-09-08`; 수명 주기 게이트는 계속 열려 있음)
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry의 Azure OpenAI용 (Azure OpenAI Service는 이제 Microsoft Foundry의 일부입니다: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI 엔드포인트 URL (Foundry 리소스 엔드포인트)
- `AZURE_OPENAI_DEPLOYMENT` - 텍스트 모델 배포 이름 (과정 후보: `gpt-6-luna`, Azure 버전 `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - 임베딩 모델 배포 이름 (과정 기본값: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - 강의 09용 별도 이미지 배포. 텍스트 배포는 절대 사용하지 마세요
- `AZURE_OPENAI_API_VERSION` - API 버전 (기본값: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face 모델용
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry 리소스 기본 URL (예: `https://<resource-name>.services.ai.azure.com`, `/models` 접미사 없이) 다중 공급자 모델 카탈로그에 사용. 샘플에서는 다음을 추가합니다 `/openai/v1/` 그리고 `openai` SDK를 사용합니다
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API 키 (지원이 종료된 항목을 대체합니다 `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - 독립형 강의 06 Python 레시피 샘플에서만 사용: `key` (기본값) 또는 `entra` Azure CLI 자격 증명을 사용합니다. 다른 키 기반 샘플에서는 이 스위치를 읽지 않습니다.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` 독립형 강의 06 레시피에서 사용되는 배포 `temperature` 추론 기능을 비활성화한 예제
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` 강의 20에서 문서 임베딩과 쿼리 임베딩 모두에 사용되는 배포

### 모델 관련 규칙 (중요)

- **사용 중단과 지원 종료를 별도로 검토하세요.** 검토 날짜 **2026-12-11** 대상 **2027-06-11**. 공급자, 호스팅 경로, 정확한 버전, 배포 유형, 수명 주기 단계와 날짜를 기록하세요. GA 표시가 있거나 날짜가 없다고 해서 지원이 보장되는 것은 아닙니다. 다음을 참조하세요 [공급자 수명 주기 체크리스트](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **텍스트 마이그레이션 후보는 `gpt-6-luna`**, Responses API를 사용합니다. 검증된 Azure GA 출시일인 `2026-09-22` 에 일반적인 12개월 정책을 적용하면 정책에 따른 사용 중단 경계는 `2027-09-22`이며, 예정된 지원 종료일은 별도로 `2028-03-11`입니다. 이는 검토 기간을 뒷받침할 뿐, 실제 실습의 완료를 의미하지는 않습니다. 버전 문자열만으로 날짜를 추론하지 마세요. 임베딩 버전 1의 지원 종료일은 해당 기간 내내 신규 구독에서 사용할 수 있음을 입증하지 않습니다. OpenAI 직접 사용에는 별도의 수명 주기가 적용됩니다.
- **샘플링 지원 여부는 모델별로 다릅니다.** 강의 04/강의 06 연습에서는 `gpt-6-luna` Chat Completions를 통해 사용하며 `reasoning_effort="none"`, `temperature`/`top_p` 및 `max_completion_tokens`을 전송하거나 `max_tokens` 다른 추론 모델에서도 이러한 설정을 사용할 수 있다고 가정하지 마세요.
- **작은 출력 예산도 활용할 수 있게 유지하세요.** 토큰 한도가 낮은 간단한 텍스트 연습에서는 Responses의 추론을 비활성화합니다 (`reasoning={"effort": "none"}` Responses에서)을 사용합니다. 추론이 필요한 연습에서는 화면에 보이는 출력뿐 아니라 추론 토큰도 예산에 포함하세요. 함수 결과를 반환할 때는 모든 응답 출력 항목을 보존하세요.
- **차단된 학습 목표를 그대로 유지하세요.** 강의 18의 SFT 연습과 강의 20 및/21의 Mistral/Meta 생성은 검토 기간 동안 계속 차단됩니다. 추론 지원이나 RFT는 SFT를 대체할 수 없으며, 다른 게시자의 모델도 동등한 Mistral/Meta 실습이 아닙니다. 강의 20에서는 모든 문서 및/쿼리 벡터와 FAISS 인덱스를 동일한 임베딩 배포로 다시 생성합니다.
- **이미지에는 별도의 배포 및 API를 사용합니다.** 강의 09의 후보 Python/TypeScript 마이그레이션은 `gpt-image-2.5-flare` v1 Images API를 사용하며, 품질은 medium, 출력은 PNG/base64 형식으로 설정하고 날짜가 지정된 API 버전이나 레거시 `response_format`는 사용하지 않습니다. 정확한 수명 주기와 실제 이미지 검증은 아직 차단된 상태이며, .NET 경로는 검증되지 않았습니다.
- **Foundry Local은 클라우드 엔드포인트를 그대로 대체할 수 없습니다.** 검증된 CLI 0.14.0 텍스트 진단은 `/v1/chat/completions`을 사용하며, 클라우드 `/openai/v1/responses`를 사용하지 않습니다. 미리 보기 지원 기간은 아직 확정되지 않았습니다. 캐시된 Phi 텍스트 응답만으로 임베딩, 이미지, 호스팅 에이전트, SFT, Mistral 또는 Meta를 검증할 수 없습니다. Azure 호스팅 모델의 지원 종료일을 다운로드한 가중치에 적용하지 마세요.
- **로컬 진단의 범위를 제한하세요.** `19-slm/python/foundrylocal-chat.py` 서버를 시작하거나 모델을 다운로드하지 않고 기존 서버의 동적 포트와 캐시된 모델 ID를 검색합니다. Codespace나 컨테이너의 루프백 인터페이스가 아닌 네이티브 호스트를 사용하세요.

### Python 예제 실행

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript 예제 실행

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks 실행

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### 다양한 강의 유형 다루기

- **"Learn" 강의**: README.md 문서와 개념에 중점을 둡니다
- **"Build" 강의**: Python 및 TypeScript의 작동하는 코드 예제를 포함합니다
- 각 강의에는 이론, 코드 설명 및 동영상 콘텐츠 링크가 포함된 README.md가 있습니다

## 코드 스타일 지침

### Python

- 사용 `python-dotenv` 환경 변수 관리용
- 가져오기 `openai` API 상호 작용용 라이브러리
- 사용 `pylint` 린팅용 (일부 예제에는 `# pylint: disable=all` 간결성을 위해 포함되어 있습니다)
- PEP 8 명명 규칙을 따르세요
- API 자격 증명을 다음에 저장하세요 `.env` 파일에 저장하고 코드에는 절대 입력하지 마세요

### TypeScript

- 사용 `dotenv` 환경 변수용 패키지
- TypeScript 구성은 다음에서 설정합니다 `tsconfig.json` 각 앱마다
- 사용 `openai` Azure OpenAI 및 Microsoft Foundry Models용 패키지 (클라이언트가 다음을 가리키도록 설정합니다 `/openai/v1/` 엔드포인트). 텍스트 및 함수 호출 샘플에는 `client.responses.create` 을 사용하고 `gpt-6-luna`을 사용합니다. 공급자별 모델과 명시적으로 구성된 온도 데모에는 `client.chat.completions.create` 를 사용합니다
- 사용 `nodemon` 자동 다시 로드 기능을 사용한 개발용
- 실행하기 전에 빌드하세요: `npm run build` 그런 다음 `npm start`

### 일반 규칙

- 코드 예제는 간결하고 교육적으로 작성하세요
- 핵심 개념을 설명하는 주석을 포함하세요
- 각 강의의 코드는 독립적으로 실행할 수 있어야 합니다
- 일관된 명명 규칙을 사용하세요: `aoai-` Azure OpenAI용 접두사, `oai-` OpenAI API용 접두사, `githubmodels-` Microsoft Foundry Models용 접두사 (GitHub Models 시절부터 유지된 레거시 접두사)

## 문서 작성 지침

### Markdown 스타일

- 대괄호 안에 링크 텍스트를, 괄호 안에 URL을 넣어 설명적인 Markdown 링크를 사용하세요
- 상대 링크는 다음으로 시작해야 합니다 `./` 또는 `../`
- Microsoft 도메인으로 연결되는 모든 링크에는 추적 ID가 있어야 합니다: `?WT.mc_id=academic-105485-koreyst`
- 생성된 디렉터리로 연결되는 링크에는 `translations/` 추적 ID가 필요하지 않지만 대상 파일은 실제로 존재해야 합니다
- URL에 국가별 로캘을 사용하지 마세요 (사용하지 마세요 `/en-us/`)
- 이미지는 다음에 저장하세요 `./images` 설명적인 이름을 사용해 폴더에 저장
- 파일 이름에는 영문자, 숫자 및 대시를 사용하세요

### 번역 지원

- 저장소는 자동화된 GitHub Actions를 통해 40개 이상의 언어를 지원합니다
- 번역 파일은 다음에 저장됩니다 `translations/` 디렉터리
- 불완전한 번역을 제출하지 마세요
- 기계 번역은 허용되지 않습니다
- 번역된 이미지는 다음에 저장됩니다 `translated_images/` 디렉터리

## 테스트 및 검증

### 제출 전 확인 사항

이 저장소에서는 검증에 GitHub Actions를 사용합니다. PR을 제출하기 전에 다음을 수행하세요:

1. **Markdown 링크 확인**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **수동 테스트**:
   - Python 예제 테스트: venv를 활성화하고 스크립트를 실행합니다
   - TypeScript 예제 테스트: `npm install`, `npm run build`, `npm start`
   - 환경 변수가 올바르게 구성되었는지 확인합니다
   - API 키가 코드 예제에서 작동하는지 확인합니다

3. **코드 예제**:
   - 모든 코드가 오류 없이 실행되는지 확인합니다
   - 해당하는 경우 Azure OpenAI와 OpenAI API 모두에서 테스트합니다
   - 지원되는 경우 Microsoft Foundry Models에서 예제가 작동하는지 확인합니다

### 자동화된 테스트

저장소 루트에서 공통 유틸리티 테스트와 과학 샘플 회귀 검사를 실행하세요:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

과학 관련 검사는 실제 수치 연산 라이브러리와 합성된 공급자
응답을 사용하여 노트북 코드를 실행합니다. 이 검사는 실시간 모델 사용 가능성, 자격 증명 또는
서비스 동작을 검증하지 않습니다. 실시간 공급자 검사는 별도로 수행하고 비밀 정보를 커밋하지 마세요.
모델 요청 테스트는 실제 Python OpenAI SDK와 모의 HTTP 전송 방식을 사용합니다.
이 테스트는 요청 직렬화와 응답 처리를 검증하며 호스팅 추론은 검증하지 않습니다.

## Pull Request 지침

### 제출 전

1. 해당하는 경우 Python과 TypeScript 모두에서 코드 변경 사항을 테스트합니다
2. Markdown 검증을 실행합니다 (PR에서 자동으로 실행됨)
3. 모든 Microsoft URL에 추적 ID가 있는지 확인합니다
4. 상대 링크가 유효한지 확인합니다
5. 이미지가 올바르게 참조되었는지 확인합니다

### PR 제목 형식

- 설명적인 제목을 사용하세요: `[Lesson 06] Fix Python example typo` 또는 `Update README for lesson 08`
- 해당하는 경우 이슈 번호를 참조하세요: `Fixes #123`

### PR 설명

- 변경 내용과 이유를 설명하세요
- 관련 이슈에 링크하세요
- 코드를 변경한 경우 테스트한 예제를 명시하세요
- 번역 PR에는 번역을 완료하는 데 필요한 모든 파일을 포함하세요

### 기여 요건

- Microsoft CLA에 서명하세요 (첫 PR에서 자동으로 진행됨)
- 변경하기 전에 저장소를 계정으로 포크하세요
- 논리적으로 하나의 변경 사항만 PR 하나에 포함하세요 (관련 없는 수정 사항을 함께 포함하지 마세요)
- 가능한 경우 PR의 범위를 명확히 하고 작게 유지하세요

## 일반적인 워크플로

### 새 코드 예제 추가

1. 적절한 강의 디렉터리로 이동합니다
2. 다음에 예제를 만듭니다 `python/` 또는 `typescript/` 하위 디렉터리
3. 명명 규칙을 따릅니다: `{provider}-{example-name}.{py|ts|js}`
4. 실제 API 자격 증명으로 테스트합니다
5. 새 환경 변수를 강의 README에 문서화합니다

### 문서 업데이트

1. 강의 디렉터리의 README.md를 편집합니다
2. Markdown 지침을 따릅니다 (추적 ID 및 상대 링크)
3. 번역 업데이트는 GitHub Actions에서 처리합니다 (수동으로 편집하지 마세요)
4. 모든 링크가 유효한지 테스트합니다

### Dev Containers 사용

1. 저장소에 다음이 포함되어 있습니다 `.devcontainer/devcontainer.json`
2. 생성 후 스크립트가 Python 종속성을 자동으로 설치합니다
3. Python 및 Jupyter 확장 프로그램이 미리 구성되어 있습니다
4. 환경은 다음을 기반으로 합니다 `mcr.microsoft.com/devcontainers/universal:2.13`. Python 기능에서 Python 3.14.11을 선택했습니다

## 배포 및 게시

이 저장소는 학습용이며 배포 프로세스가 없습니다. 교육 과정은 다음과 같은 방식으로 이용합니다:

1. **GitHub 저장소**: 코드와 문서에 직접 액세스
2. **GitHub Codespaces**: 사전 구성된 설정을 갖춘 즉시 사용 가능한 개발 환경
3. **Microsoft Learn**: 공식 학습 플랫폼에 콘텐츠가 신디케이트될 수 있습니다
4. **docsify**: Markdown으로 구축된 문서 사이트 (다음을 참조하세요: `docsifytopdf.js` 및 `package.json`)

### 문서 사이트 구축

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## 문제 해결

### 일반적인 문제

**Python 가져오기 오류**:
- 가상 환경이 활성화되어 있는지 확인하세요
- 실행 `pip install -r requirements.txt`
- Python 버전이 3.12 이상인지 확인하세요 (3.14.11 권장)

**TypeScript 빌드 오류**:
- 실행 `npm install` 해당 앱 디렉터리에서
- Node.js 버전이 호환되는지 확인하세요
- 지우고 `node_modules` 필요한 경우 다시 설치하세요

**API 인증 오류**:
- 다음을 확인하세요: `.env` 파일이 존재하고 올바른 값이 설정되어 있는지 확인하세요
- API 키가 유효하고 만료되지 않았는지 확인하세요
- 해당 지역에 맞는 엔드포인트 URL인지 확인하세요

**환경 변수 누락**:
- 복사 `.env.copy` 에 `.env`
- 작업 중인 레슨에 필요한 값을 모두 입력하세요
- 업데이트한 후 애플리케이션을 다시 시작하세요 `.env`

## 추가 리소스

- [과정 설정 가이드](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [기여 가이드라인](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [행동 강령](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [보안 정책](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [고급 코드 샘플 모음](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## 프로젝트별 참고 사항

- 이 저장소는 **교육용 저장소이며** 프로덕션 코드가 아닌 학습에 중점을 둡니다
- 예제는 개념을 가르치는 데 집중하도록 의도적으로 단순하게 구성되어 있습니다
- 코드 품질과 교육적 명확성 사이의 균형을 맞췄습니다
- 각 레슨은 독립적으로 구성되어 있어 개별적으로 완료할 수 있습니다
- 이 저장소는 Azure OpenAI, OpenAI, Microsoft Foundry Models와 Foundry Local 및 Ollama 같은 오프라인 공급자를 비롯한 여러 API 공급자를 지원합니다
- 콘텐츠는 자동 번역 워크플로를 통해 여러 언어로 제공됩니다
- 질문과 지원을 위한 Discord의 활발한 커뮤니티

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->