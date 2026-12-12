# 로컬 설정 🖥️

**모든 것을 자신의 노트북에서 실행하고 싶다면 이 가이드를 사용하세요.**   
두 가지 방법이 있습니다: **(A) 네이티브 Python + 가상 환경** 또는 **(B) Docker를 사용하는 VS Code Dev Container**.  
더 편한 방법을 선택하세요. 두 방법 모두 같은 학습 과정으로 이어집니다.

## 1. 사전 요구 사항

| 도구               | 버전 / 참고 사항                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 권장 버전; 최소 Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 6~9과 11강의 TypeScript 샘플용 |
| **Git**            | 최신 버전 (Xcode에 포함 / Git for Windows / Linux 패키지 관리자)                   |
| **VS Code**        | 선택 사항이지만 권장 <https://code.visualstudio.com>                             |
| **Docker Desktop** | <em>오직</em> 옵션 B에만 필요합니다. 무료 설치: <https://docs.docker.com/desktop/>                |

> 💡 <strong>팁</strong> – 터미널에서 도구를 확인하세요:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript 샘플의 경우, 다음을 확인하세요 `node --version` 의존성을 설치하기 전에 확인하세요. 각 샘플 디렉터리에서 실행하세요 `npm ci`, `npm run build`를 실행하고 `npm start`를 실행하세요. 포함된 TypeScript 5 컴파일러를 그대로 사용하세요. 샘플에서 사용하는 `ts-node`은 TypeScript 7에서 제공하지 않는 컴파일러 API가 필요합니다.

Python 3.14는 Python 프로젝트에서 버그 수정과 보안 수정을 제공합니다. Python
3.12와 3.13은 보안 수정이 계속 지원되지만, 새 환경을 시작할 때 권장되는
버전은 아닙니다. 인터프리터를 선택할 때는 [Python 버전 지원 현황](https://devguide.python.org/versions/)
을 확인하세요.

최신 Python 릴리스가 모든 강의에 필요한 패키지를 제공한다고 가정하지 말고
권장 버전으로 시작하세요. 특히 20강에서 사용하는 FAISS 라이브러리는
사용 중인 Python 버전과 운영 체제에 맞는 빌드가 필요합니다.

## 2. 옵션 A – 네이티브 Python (가장 빠른 방법)

### 1단계 저장소 복제

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2단계 가상 환경 생성 및 활성화

먼저 다음을 실행하여 `python --version` 터미널에서 어떤 인터프리터를 사용하는지 확인하세요.
기존 환경을 업그레이드하는 경우, 기존 환경을 복사하지 말고 최신
Python 설치본을 사용해 새 환경을 만드세요. 가상 환경은 이 과정의 패키지를
다른 프로젝트와 분리해 줍니다.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ 이제 프롬프트가 다음으로 시작해야 합니다 (.venv)— 가상 환경 안에 있다는 뜻입니다.

### 3단계 종속성 설치

```bash
python -m pip install -r requirements.txt
python -m pip check
```

강의에 자체 `requirements.txt`파일이 있는 경우 해당 강의용으로 별도의 가상 환경을 만들고
그 파일을 대신 설치하세요. 이렇게 하면 SDK 버전을 함께 관리할 수 있습니다.
예를 들어 17강에서는 별도로 버전을 고정한 Agent Framework 스택을 사용합니다.

API 키에 대해서는 3절로 [건너뛰세요](#3-add-your-api-keys)

## 2. 옵션 B – VS Code Dev Container (Docker)

이 저장소와 과정을 다음과 같이 설정했습니다: [개발 컨테이너](https://containers.dev?WT.mc_id=academic-105485-koreyst) Universal 이미지의 .NET, Node.js, Java 도구를 포함하고 Python 3.14.11을 선택합니다. 설정은 `.devcontainer/devcontainer.json`에 있습니다. 노트북을 열 때는 **Python (GenAI 과정)** 커널을 선택하세요.

>**이 방법을 선택하는 이유?**
>Codespaces와 동일한 환경이며, 종속성이 달라지지 않습니다.

### 0단계 추가 구성 요소 설치

Docker Desktop이 ```docker --version``` 작동하는지 확인하세요.
VS Code Remote – Containers 확장 (ID: ms-vscode-remote.remote-containers).

### 1단계 VS Code에서 저장소 열기

File ▸ Open Folder… → generative-ai-for-beginners

VS Code가 .devcontainer를 감지하고/ 안내 메시지를 표시합니다.

### 2단계 컨테이너에서 다시 열기

“Reopen in Container”를 클릭하세요. 첫 빌드에서는 Python과 과정 패키지를 설치하는 동안 몇 분 정도 걸릴 수 있습니다.
터미널 프롬프트가 나타나면 컨테이너 안에 들어온 것입니다.

## 2. 옵션 C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 는 다음을 설치하기 위한 가벼운 설치 프로그램입니다: [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)와 Python, 그리고 몇 가지 패키지.
Conda 자체는 패키지 관리자이며, 여러 Python 가상 환경을 쉽게 설정하고 [**전환할 수 있게 해 줍니다**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) . 또한 다음을 통해 사용할 수 없는 패키지를 설치할 때도 유용합니다: `pip`.

### 0단계 Miniconda 설치

다음 안내를 따르세요: [MiniConda 설치 가이드](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 를 참고해 설정하세요.

```bash
conda --version
```

### 1단계 가상 환경 생성

제공된 `.devcontainer/environment.yml` 파일을 저장소 루트에서 사용하세요.

### 2단계 환경 파일 채우기

이 파일은 Conda의 `defaults`
채널에서 사용할 수 있는 최신 Python 3.14 패치 버전을 선택합니다. Conda 패키지는 Python.org 릴리스보다 늦게 제공될 수 있으므로, 정확한 Python 3.14.11 인터프리터가 당장 필요하다면 옵션 A를 사용하세요.
않을 수도 있습니다. 정확한 Python 3.14.11 인터프리터가 즉시 필요하다면 옵션 A를 사용하세요.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3단계 Conda 환경 생성

아래 명령을 명령줄/터미널에서

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

실행하세요. [Conda 환경 가이드](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 에서 문제 해결 방법을 확인하세요.

## 2. 옵션 D – 클래식 Jupyter / Jupyter Lab (브라우저에서)

> **이 방법은 누구에게 적합한가요?**  
> 클래식 Jupyter 인터페이스를 좋아하거나 VS Code 없이 노트북을 실행하고 싶은 분이라면 누구나 사용할 수 있습니다.  

### 1단계 Jupyter가 설치되어 있는지 확인

Jupyter를 로컬에서 시작하려면 터미널을 열고/명령줄에서 과정 디렉터리로 이동한 다음 다음을 실행하세요:

```bash
jupyter notebook
```

또는

```bash
jupyterhub
```

그러면 Jupyter 인스턴스가 시작되며, 접속 URL이 명령줄 창에 표시됩니다.

URL에 접속하면 과정 개요가 표시되고 원하는 `*.ipynb` 파일로 이동할 수 있습니다. 예를 들면 `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API 키 추가

모든 종류의 애플리케이션을 만들 때 API 키를 안전하게 관리하는 것이 중요합니다. API 키를 코드에 직접 저장하지 않는 것을 권장합니다. 해당 정보가 공개 저장소에 커밋되면 보안 문제가 발생할 수 있으며, 악의적인 사용자가 악용할 경우 원치 않는 비용이 발생할 수도 있습니다.
다음은 Python용 `.env` 파일을 만들고 Microsoft Foundry Models 자격 증명을 추가하는 단계별 안내입니다:

> **참고:** 이 안내에서는 다음을 사용합니다: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [17강에서는](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 동일한 Python 최소 버전과 모델 API 키 대신 Microsoft Entra ID 인증을 사용합니다. 해당 강의의 자체 설정 안내를 따르세요. 완전히 오프라인으로 작업하고 싶으신가요? 다음을 참고하세요: [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **프로젝트 디렉터리로 이동**: 터미널 또는 명령 프롬프트를 열고 `.env` 파일을 만들 프로젝트의 루트 디렉터리로 이동하세요.

   ```bash
   cd path/to/your/project
   ```

2. **파일 `.env` 만들기**: 원하는 텍스트 편집기를 사용해 이름이 다음과 같은 새 파일을 만드세요: `.env`. 명령줄을 사용하는 경우 다음 명령을 사용할 수 있습니다: `touch` (Unix 기반 시스템에서는) 또는 `echo` (Windows에서는):

   Unix 기반 시스템:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **파일 `.env` 편집**: 파일을 `.env` 텍스트 편집기에서 여세요 (예: VS Code, Notepad++ 또는 다른 편집기). 파일에 다음 줄을 추가하고 자리 표시자를 실제 Microsoft Foundry 프로젝트 엔드포인트와 API 키로 바꾸세요:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **파일 저장**: 변경 사항을 저장하고 텍스트 편집기를 닫으세요.

5. **설치 `python-dotenv`**: 아직 설치하지 않았다면 다음 패키지를 설치해야 합니다: `python-dotenv` Python 애플리케이션에서 환경 변수를 불러오는 `.env` 파일입니다. 다음 명령으로 설치할 수 있습니다: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python 스크립트에서 환경 변수 불러오기**: Python 스크립트에서 `python-dotenv` 파일의 환경 변수를 불러오려면 다음 패키지를 사용하세요: `.env` 파일에서 환경 변수를 불러옵니다:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

이제 끝입니다! 성공적으로 `.env` 파일을 만들고 Microsoft Foundry Models 자격 증명을 추가한 다음 Python 애플리케이션으로 불러왔습니다.

🔐 .env를 절대 커밋하지 마세요. 이미 .gitignore에 포함되어 있습니다.
전체 공급자별 안내는 다음에서 확인할 수 있습니다: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 다음 단계

| 원하는 작업…          | 이동…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 1강 시작      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM 공급자 설정 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 다른 학습자 만나기 | [Discord에 참여](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. 문제 해결

| 증상                                   | 해결 방법                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python을 PATH에 추가하거나 설치 후 터미널을 다시 여세요            |
| `pip` 휠을 빌드할 수 없음 (Windows)       | `pip install --upgrade pip setuptools wheel` 그런 다음 다시 시도하세요.        |
| `ModuleNotFoundError: dotenv`             | 실행 `pip install -r requirements.txt` (환경이 설치되지 않음).   |
| Docker 빌드 실패 *디스크 공간 부족*        | Docker Desktop ▸ *Settings* ▸ *Resources* → 디스크 크기를 늘리세요. |
| VS Code에서 계속 다시 열라는 메시지가 표시됨         | 두 옵션을 모두 활성화했을 수 있습니다. 하나를 선택하세요: (가상 환경 <strong>또는</strong> 컨테이너)|
| OpenAI 401 / 429 오류                   | 확인하세요: `OPENAI_API_KEY` 값 / 요청 속도 제한.             |
| Conda에서 요청한 Python 버전을 찾을 수 없음    | 선택한 채널에서 사용 가능한 버전을 확인하거나, Python.org 릴리스를 사용하려면 옵션 A를 선택하세요. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->