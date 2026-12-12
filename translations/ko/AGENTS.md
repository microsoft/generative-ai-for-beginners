# AGENTS.md

## 프로젝트 개요

이 저장소에는 생성형 AI의 기초와 애플리케이션 개발을 가르치는 총 21개 강의의 종합 교육과정이 포함되어 있습니다. 초보자를 위한 과정으로, 기본 개념부터 프로덕션에 사용할 수 있는 애플리케이션 구축까지 다룹니다.

**주요 기술:**
- Python 3.12+ (Python 3.14.11 권장) 다음 라이브러리 포함: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js 및 라이브러리를 사용하는 JavaScript: `openai` (Azure OpenAI와 Microsoft Foundry Models 모두 다음을 통해 사용: `/openai/v1/` 엔드포인트)
- 베타 `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK는 2026-08-26에 지원 종료되었습니다. 사용하지 말고 다음을 사용하세요: `openai` Foundry `/openai/v1/` 엔드포인트
- Azure OpenAI Service, OpenAI API 및 Microsoft Foundry Models (GitHub Models는 2026년 7월 말에 지원 종료되었습니다)
- 대화형 학습을 위한 Jupyter Notebooks
- 일관된 개발 환경을 위한 Dev Containers

**저장소 구조:**
- 번호가 매겨진 21개 강의 디렉터리 (00-21) 각 디렉터리에 README, 코드 예제 및 과제 포함
- 다양한 구현: Python, TypeScript 및 일부 .NET 예제
- 40개 이상의 언어 버전이 있는 번역 디렉터리
- 다음을 통한 중앙 집중식 구성: `.env` 파일 (다음 파일을 `.env.copy` 템플릿으로 사용)

## 설정 명령

### 저장소 초기 설정

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python 환경 설정

새 환경에는 Python 3.14.11을 사용하세요. 지원되는 최소 버전은 Python 3.12입니다.
레슨용으로 별도의 환경을 만들고 자체 requirements 파일을 사용하세요.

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

저장소에는 다음이 포함되어 있습니다: `.devcontainer` GitHub Codespaces 또는 VS Code Dev Containers용 구성:

1. GitHub Codespaces 또는 Dev Containers 확장이 설치된 VS Code에서 저장소를 엽니다
2. Dev Container가 자동으로 수행하는 작업:
   - 다음에서 Python 종속성 설치: `requirements.txt`
   - 생성 후 스크립트 실행 (`.devcontainer/post-create.sh`)
   - Jupyter 커널 설정

## 개발 워크플로

### 환경 변수

API 접근이 필요한 모든 강의는 다음에 정의된 환경 변수를 사용합니다: `.env`:

- `OPENAI_API_KEY` - OpenAI API용
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry의 Azure OpenAI용 (Azure OpenAI Service는 이제 Microsoft Foundry의 일부입니다: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI 엔드포인트 URL (Foundry 리소스 엔드포인트)
- `AZURE_OPENAI_DEPLOYMENT` - 채팅 완성 모델 배포 이름 (과정 기본값: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - 임베딩 모델 배포 이름 (과정 기본값: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API 버전 (기본값: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face 모델용
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry 리소스 기본 URL (예: `https://<resource-name>.services.ai.azure.com`, 접미사 없이 `/models` 접미사) 다중 공급자 모델 카탈로그용이며, 샘플에서는 `/openai/v1/` 를 사용하고 `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API 키 ((사용 중단된 `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - 비추론 모델 (예: `Llama-3.3-70B-Instruct`) 에서 사용하는 `temperature` 예제에 사용됩니다. 추론 모델은 샘플링 제어를 지원하지 않기 때문입니다.

### 모델 관련 규칙 (중요)

- **기본 채팅 모델: `gpt-5-mini`** - 현재 사용 가능하며 사용 중단 예정이 아닌 <strong>추론</strong> 모델입니다. 2026년 현재 온도 설정이 가능한 이전의 "mini" 모델 (`gpt-4o-mini`, `gpt-4.1-mini`) 은 <em>사용 중단 예정</em>이므로 이 교육과정은 GPT-5 계열을 표준으로 사용합니다.
- **추론 모델은 다음을 거부합니다: `temperature` 및 `top_p`**. 또한 다음을 사용합니다: `max_output_tokens` (Responses API) / `max_completion_tokens` (채팅 완성) 다음 대신: `max_tokens`. 다음에는 **추가하지 마세요** 다음 항목을 `temperature`/`top_p`/`max_tokens` 다음을 호출하는 예제에: `gpt-5-mini`.
- **다음 기능을 시연하기 위해: `temperature`**, 예제에서는 **Llama** 모델을 사용합니다 (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models 엔드포인트를 통해 (`AZURE_INFERENCE_CHAT_MODEL`). 추론 모델은 샘플링 설정 대신 프롬프트 엔지니어링과 추론 제어로 조정하세요.
- **파인튜닝 (18강)** 에서는 다음을 유지합니다: `gpt-4.1-mini`: GPT-5는 강화 파인튜닝만 지원하며 (RFT), 해당 강의에서 보여 주는 지도 파인튜닝은 지원하지 (SFT) 않습니다.
- 20강 (Mistral) 과 21강 (Meta) 에서는 다음을 유지합니다: `temperature`/`max_tokens` 해당 강의는 이를 지원하는 Mistral/Llama 모델을 대상으로 하기 때문입니다.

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

### 다양한 강의 유형 활용

- **"Learn" 강의**: README.md 문서와 개념에 중점을 둡니다
- **"Build" 강의**: 실행 가능한 Python 및 TypeScript 코드 예제를 포함합니다
- 각 강의에는 이론, 코드 설명 및 동영상 콘텐츠 링크가 담긴 README.md가 있습니다

## 코드 스타일 지침

### Python

- 다음 사용: `python-dotenv` 환경 변수 관리용
- 다음 가져오기: `openai` API 상호작용용 라이브러리
- 다음 사용: `pylint` 린팅용 (일부 예제에서는 다음을 포함합니다: `# pylint: disable=all` 간결성을 위해)
- PEP 8 명명 규칙을 따릅니다
- API 자격 증명은 다음에 저장합니다: `.env` 파일에 저장하고 코드에는 절대 저장하지 않습니다

### TypeScript

- 사용하세요 `dotenv` 환경 변수용 패키지
- 각 앱의 TypeScript 구성은 `tsconfig.json` 에 있습니다
- 다음 `openai` Azure OpenAI와 Microsoft Foundry Models 모두에 사용할 패키지 (클라이언트를 `/openai/v1/` 엔드포인트로). 호출하세요 `client.responses.create` 은 다음과 같은 OpenAI 모델에 사용합니다 `gpt-5-mini`; 사용하세요 `client.chat.completions.create` 은 비-OpenAI 모델에 (예: Llama, Mistral) 및 `temperature` 데모
- 사용하세요 `nodemon` 자동 다시 로드 기능을 지원하는 개발용
- 실행하기 전에 빌드하세요: `npm run build` 그런 다음 `npm start`

### 일반 규칙

- 코드 예제는 간단하고 교육적인 내용으로 유지합니다
- 주요 개념을 설명하는 주석을 포함합니다
- 각 강의의 코드는 독립적으로 실행할 수 있어야 합니다
- 일관된 명명 규칙 사용: `aoai-` Azure OpenAI용 접두사, `oai-` OpenAI API용, `githubmodels-` Microsoft Foundry Models용 (GitHub Models 시절의 기존 접두사를 유지)

## 문서화 지침

### Markdown 스타일

- 설명적인 Markdown 링크를 사용하고, 링크 텍스트는 대괄호로, URL은 괄호로 묶으세요
- 상대 링크는 다음으로 시작해야 합니다 `./` 또는 `../`
- Microsoft 도메인으로 연결되는 모든 링크에는 추적 ID를 포함해야 합니다: `?WT.mc_id=academic-105485-koreyst`
- 생성된 디렉터리로 연결되는 링크에는 `translations/` 추적 ID가 필요하지 않습니다. 단, 대상 파일은 실제로 존재해야 합니다
- URL에 국가별 로캘을 사용하지 마세요 (피하세요 `/en-us/`)
- 다음 폴더에 저장된 이미지에는 `./images` 설명적인 이름을 사용하세요
- 파일 이름에는 영문자, 숫자, 하이픈을 사용하세요

### 번역 지원

- 저장소는 자동화된 GitHub Actions를 통해 40개 이상의 언어를 지원합니다
- 번역 저장 위치: `translations/` 디렉터리
- 부분 번역을 제출하지 마세요
- 기계 번역은 허용되지 않습니다
- 번역된 이미지 저장 위치: `translated_images/` 디렉터리

## 테스트 및 검증

### 제출 전 확인 사항

이 저장소는 GitHub Actions를 사용하여 검증합니다. PR을 제출하기 전에 다음을 수행하세요:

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
   - 해당하는 경우 Azure OpenAI와 OpenAI API를 모두 사용하여 테스트합니다
   - 지원되는 경우 예제가 Microsoft Foundry Models에서 작동하는지 확인합니다

### 자동화된 테스트

저장소 루트에서 공용 유틸리티 테스트와 과학 샘플 회귀 검사를 실행하세요:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

과학적 검사는 실제 수치 라이브러리와 합성된
공급자 응답을 사용해 노트북 코드를 실행합니다. 실제 모델의 사용 가능 여부, 자격 증명 또는
서비스 동작은 검증하지 않습니다. 실제 공급자 검사는 별도로 수행하고 비밀 정보는 절대 커밋하지 마세요.

## Pull Request 지침

### 제출 전

1. 해당하는 경우 Python과 TypeScript 모두에서 코드 변경 사항을 테스트합니다
2. Markdown 검증 실행 (PR에서 자동으로 시작됨)
3. 모든 Microsoft URL에 추적 ID가 있는지 확인합니다
4. 상대 링크가 유효한지 확인합니다
5. 이미지가 올바르게 참조되는지 확인합니다

### PR 제목 형식

- 내용을 알 수 있는 제목 사용: `[Lesson 06] Fix Python example typo` 또는 `Update README for lesson 08`
- 해당하는 경우 이슈 번호를 참조합니다: `Fixes #123`

### PR 설명

- 무엇을 변경했는지와 그 이유를 설명합니다
- 관련 이슈에 링크합니다
- 코드 변경의 경우 테스트한 예제를 명시합니다
- 번역 PR에는 완전한 번역에 필요한 모든 파일을 포함합니다

### 기여 요건

- Microsoft CLA에 서명합니다 (첫 PR에서 자동으로 진행)
- 변경하기 전에 저장소를 자신의 계정으로 포크합니다
- 논리적으로 구분되는 변경마다 PR을 하나씩 제출합니다 (관련 없는 수정 사항을 결합하지 마세요)
- 가능하면 PR을 작고 명확한 범위로 유지합니다

## 일반적인 워크플로

### 새 코드 예제 추가

1. 해당 강의 디렉터리로 이동합니다
2. 다음 위치에 예제를 만듭니다: `python/` 또는 `typescript/` 하위 디렉터리
3. 명명 규칙을 따릅니다: `{provider}-{example-name}.{py|ts|js}`
4. 실제 API 자격 증명으로 테스트합니다
5. 새 환경 변수를 강의 README에 문서화합니다

### 문서 업데이트

1. 강의 디렉터리에서 README.md를 편집합니다
2. Markdown 지침을 따릅니다 (추적 ID, 상대 링크)
3. 번역 업데이트는 GitHub Actions에서 처리합니다 (수동으로 편집하지 마세요)
4. 모든 링크가 유효한지 테스트합니다

### Dev Containers 사용

1. 저장소에 포함된 항목 `.devcontainer/devcontainer.json`
2. 생성 후 스크립트가 Python 종속성을 자동으로 설치합니다
3. Python 및 Jupyter용 확장 프로그램이 사전 구성되어 있습니다
4. 환경은 `mcr.microsoft.com/devcontainers/universal:2.13`, Python 기능에서 선택한 Python 3.14.11을 사용합니다

## 배포 및 게시

이 저장소는 학습용이므로 배포 프로세스가 없습니다. 교육과정은 다음을 통해 이용할 수 있습니다:

1. **GitHub 저장소**: 코드와 문서에 직접 접근
2. **GitHub Codespaces**: 사전 구성된 설정으로 즉시 사용할 수 있는 개발 환경
3. **Microsoft Learn**: 공식 학습 플랫폼에 콘텐츠가 제공될 수 있음
4. **docsify**: Markdown으로 구축된 문서 사이트 (참고: `docsifytopdf.js` 및 `package.json`)

### 문서 사이트 빌드

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## 문제 해결

### 일반적인 문제

**Python 가져오기 오류**:
- 가상 환경이 활성화되어 있는지 확인
- 실행 `pip install -r requirements.txt`
- Python 버전이 3.12 이상인지 확인 (3.14.11 권장)

**TypeScript 빌드 오류**:
- 다음을 실행합니다: `npm install` 해당 앱 디렉터리에서
- Node.js 버전이 호환되는지 확인합니다
- 다음 항목을 삭제합니다: `node_modules` 필요한 경우 다시 설치합니다

**API 인증 오류**:
- 다음 항목을 확인합니다: `.env` 파일이 존재하고 올바른 값이 들어 있는지 확인합니다
- API 키가 유효하고 만료되지 않았는지 확인합니다
- 엔드포인트 URL이 해당 지역에 맞는지 확인합니다

**환경 변수 누락**:
- 다음 파일을 복사합니다: `.env.copy` 대상: `.env`
- 작업 중인 강의에 필요한 모든 값을 입력합니다
- 다음 항목을 업데이트한 후 애플리케이션을 다시 시작합니다: `.env`

## 추가 자료

- [코스 설정 가이드](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [기여 가이드라인](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [행동 강령](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [보안 정책](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI 디스코드](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [고급 코드 샘플 모음](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## 프로젝트별 참고 사항

- 이 저장소는 **교육용 저장소** 로, 프로덕션 코드가 아닌 학습에 중점을 둡니다
- 예제는 의도적으로 간단하게 작성되었으며 개념 교육에 중점을 둡니다
- 코드 품질과 교육적 명확성 사이의 균형을 유지합니다
- 각 강의는 독립적으로 구성되어 따로 완료할 수 있습니다
- 이 저장소는 Azure OpenAI, OpenAI, Microsoft Foundry Models와 Foundry Local 및 Ollama 같은 오프라인 공급자를 포함한 여러 API 공급자를 지원합니다
- 콘텐츠는 다국어로 제공되며 자동화된 번역 워크플로를 사용합니다
- 질문과 지원을 위한 활발한 Discord 커뮤니티가 있습니다

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->