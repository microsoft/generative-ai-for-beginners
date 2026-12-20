# 로컬 설정 🖥️

**모든 것을 자신의 노트북에서 실행하려면 이 가이드를 사용하세요.**   
두 가지 방법이 있습니다: **(A) 네이티브 Python + 가상 환경** 또는 **(B) Docker를 사용하는 VS Code Dev Container**.  
더 편한 방법을 선택하세요. 두 방법 모두 같은 강의로 이어집니다.

**로컬 코드와 로컬 추론은 서로 다릅니다.** 아래 옵션은 강의
도구를 컴퓨터에 설치합니다. 클라우드 예제에는 여전히 해당 공급자가 필요합니다. 기기 내
추론을 하려면 네이티브 환경과 [Foundry Local 진단](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
을 사용하세요. Codespaces에서는 노트북의 루프백 주소에 접근할 수 없으며 컨테이너의
`localhost` 은 호스트 머신이 아니라 해당 컨테이너를 가리킵니다.

## 1. 필수 조건

| 도구               | 버전 / 참고                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) 권장 버전; 최소 Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 강의 6~9 및 11의 TypeScript 샘플용 |
| **Git**            | 최신 버전 (Xcode에 포함됨 / Git for Windows / Linux 패키지 관리자)                   |
| **VS Code**        | 선택 사항이지만 권장 <https://code.visualstudio.com>                             |
| **Docker Desktop** | <em>오직</em> 옵션 B에만 필요합니다. 무료 설치: <https://docs.docker.com/desktop/>                |

> 💡 <strong>팁</strong> – 터미널에서 도구를 확인하세요:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript 샘플의 경우, 종속성을 설치하기 전에 `node --version` 을 확인하세요. 각 샘플 디렉터리에서 `npm ci`, `npm run build`을 실행하고 `npm start`을 실행하세요. 포함된 TypeScript 5 컴파일러를 그대로 사용하세요. 샘플에서 사용하는 `ts-node`에는 TypeScript 7에서 제공하지 않는 컴파일러 API가 필요합니다.

Python 3.14는 Python 프로젝트에서 버그 수정 및 보안 수정을 제공합니다. Python
3.12와 3.13은 보안 수정 지원을 계속 받지만, 새 환경을 시작할 때 권장되는
버전은 아닙니다. 인터프리터를 선택할 때는 [Python 버전 상태](https://devguide.python.org/versions/)
를 확인하세요.

더 최신 Python 릴리스에 모든 강의용 패키지가 있다고 가정하지 말고 권장 버전부터 시작하세요.
특히 강의 20에서 사용하는 FAISS 라이브러리는 Python 버전 및 운영 체제에 맞는
빌드가 필요합니다.

## 2. 옵션 A – 네이티브 Python (가장 빠른 방법)

### 1단계: 저장소 복제

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2단계: 가상 환경 생성 및 활성화

먼저 `python --version` 을 실행하여 터미널에서 어떤 인터프리터를 사용하는지 확인하세요.
기존 환경을 업그레이드하는 경우, 이전 환경을 복사하는 대신 새 Python
설치본으로 새 환경을 만드세요. 가상 환경을 사용하면 이 강의의 패키지를
다른 프로젝트와 분리할 수 있습니다.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ 이제 프롬프트가 다음으로 시작해야 합니다 (.venv)— 이는 가상 환경 안에 있다는 뜻입니다.

### 3단계: 종속성 설치

```bash
python -m pip install -r requirements.txt
python -m pip check
```

강의에 자체 `requirements.txt`가 있다면, 해당 강의용으로 별도의 가상 환경을 만들고
대신 그 파일을 설치하세요. 이렇게 하면 SDK 버전을 함께 관리할 수 있습니다.
예를 들어 강의 17에서는 별도로 버전이 고정된 Agent Framework 스택을 사용합니다.

API 키에 관한 [섹션 3으로 건너뛰기](#3-add-your-api-keys)

## 2. 옵션 B – VS Code Dev Container (Docker)

이 저장소와 강의는 [개발 컨테이너](https://containers.dev?WT.mc_id=academic-105485-koreyst) 를 사용하도록 설정했습니다. 이 컨테이너는 Universal 이미지의 .NET, Node.js, Java 도구를 유지하며 Python 3.14.11을 선택합니다. 구성은 `.devcontainer/devcontainer.json`에 있습니다. 노트북을 열 때 **Python (GenAI course)** 커널을 선택하세요.

>**이 방법을 선택하는 이유?**
>Codespaces와 동일한 환경이며 종속성이 변하지 않습니다.

### 0단계: 추가 항목 설치

Docker Desktop에서 ```docker --version``` 작동하는지 확인하세요.
VS Code Remote – Containers 확장 (ID: ms-vscode-remote.remote-containers).

### 1단계: VS Code에서 저장소 열기

파일 ▸ 폴더 열기… → generative-ai-for-beginners

VS Code가 .devcontainer를 감지하고/ 메시지를 표시합니다.

### 2단계: 컨테이너에서 다시 열기

“컨테이너에서 다시 열기”를 클릭하세요. 첫 빌드에서는 Python과 강의 패키지를 설치하느라 몇 분 정도 걸릴 수 있습니다.
터미널 프롬프트가 나타나면 컨테이너 안에 있는 것입니다.

## 2. 옵션 C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 는 설치를 위한 경량 설치 프로그램입니다 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python 및 몇 가지 패키지를 설치할 수 있습니다.
Conda는 패키지 관리자이며, 다양한 Python [**가상 환경**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 및 패키지 사이를 쉽게 설정하고 전환할 수 있도록 해 줍니다. 또한 다음을 통해 사용할 수 없는 패키지를 설치할 때도 유용합니다 `pip`.

### 0단계: Miniconda 설치

다음 안내를 따르세요 [MiniConda 설치 가이드](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 에 따라 설정하세요.

```bash
conda --version
```

### 1단계: 가상 환경 생성

제공된 `.devcontainer/environment.yml` 파일을 저장소 루트에서 사용하세요.

### 2단계: 환경 파일 채우기

이 파일은 Conda의 `defaults`
채널에서 사용할 수 있는 최신 Python 3.14 패치 버전을 선택합니다. Conda 패키지는 Python.org 릴리스보다 늦게 제공될 수 있습니다. 정확한 Python 3.14.11 인터프리터가 바로 필요하다면 옵션 A를 사용하세요.
를 사용하세요.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3단계: Conda 환경 생성

아래 명령을 명령줄/터미널에서

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

실행하세요. 문제가 발생하면 [Conda 환경 가이드](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 를 참고하세요.

## 2. 옵션 D – 기존 Jupyter / Jupyter Lab (브라우저에서)

> **이 방법은 누구에게 적합한가요?**  
> 기존 Jupyter 인터페이스를 좋아하거나 VS Code 없이 노트북을 실행하려는 분에게 적합합니다.  

### 1단계: Jupyter 설치 확인

Jupyter를 로컬에서 시작하려면 터미널/명령줄에서 강의 디렉터리로 이동한 후 다음을 실행하세요:

```bash
jupyter notebook
```

또는

```bash
jupyterhub
```

그러면 Jupyter 인스턴스가 시작되고, 접속할 URL이 명령줄 창에 표시됩니다.

URL에 접속하면 강의 개요를 보고 원하는 `*.ipynb` 파일로 이동할 수 있습니다. 예를 들어 `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API 키 추가

모든 종류의 애플리케이션을 만들 때 API 키를 안전하게 보호하는 것은 중요합니다. API 키를 코드에 직접 저장하지 않는 것을 권장합니다. 이러한 정보를 공개 저장소에 커밋하면 보안 문제가 발생하거나 악의적인 사용자가 이용해 원치 않는 비용이 발생할 수도 있습니다.
다음은 `.env` 파일을 만들고 Microsoft Foundry Models 자격 증명을 추가하는 단계별 안내입니다:

> **참고:** 이 섹션에서는 키 기반 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 예제를 설정합니다. 리소스에서 API 키를 비활성화한 경우 강의만을 위해 키를 활성화하지 마세요. 대신 [키가 필요 없는 강의 06 설정](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) 또는 [강의 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)을 사용하세요. Foundry Local에는 클라우드 키가 필요하지 않지만, 초기 모델/런타임 다운로드에는 네트워크 연결이 필요하며 프리뷰 지원 기간은 아직 확인되지 않았습니다.

1. **프로젝트 디렉터리로 이동**: 터미널 또는 명령 프롬프트를 열고 `.env` 파일을 만들 프로젝트의 루트 디렉터리로 이동하세요.

   ```bash
   cd path/to/your/project
   ```

2. **파일 `.env` 만들기**: 선호하는 텍스트 편집기를 사용해 다음 이름의 새 파일을 만드세요 `.env`. 명령줄을 사용하는 경우 `touch` (Unix 기반 시스템에서는) 또는 `echo` (Windows에서는):

   을 사용할 수 있습니다.

   ```bash
   touch .env
   ```

   Unix 기반 시스템:

   ```cmd
   echo . > .env
   ```

3. **파일 `.env` 편집**: 파일을 `.env` 텍스트 편집기에서 여세요 ((예: VS Code, Notepad++ 또는 다른 편집기)). 다음 줄을 파일에 추가하고 자리 표시자를 실제 Microsoft Foundry 프로젝트 엔드포인트와 API 키로 바꾸세요:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **파일 저장**: 변경 내용을 저장하고 텍스트 편집기를 닫으세요.

5. **설치 `python-dotenv`**: 아직 설치하지 않았다면 `python-dotenv` 패키지를 설치해야 합니다. 이 패키지는 환경 변수를 `.env` 파일에서 Python 애플리케이션으로 불러옵니다. 다음을 사용해 설치할 수 있습니다 `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python 스크립트에서 환경 변수 불러오기**: Python 스크립트에서 `python-dotenv` 패키지를 사용해 `.env` 파일의 환경 변수를 불러오세요:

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

이제 완료되었습니다! 성공적으로 `.env` 파일을 만들고 Microsoft Foundry Models 자격 증명을 추가한 다음 Python 애플리케이션으로 불러왔습니다.

🔐 .env를 커밋하지 마세요. 이미 .gitignore에 포함되어 있습니다.
전체 공급자별 안내는 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 다음 단계

| 원하는 작업…          | 이동할 위치…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 강의 1 시작      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM 공급자 설정 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 다른 학습자 만나기 | [Discord 참여](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. 문제 해결

| 증상                                   | 해결 방법                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python을 PATH에 추가하거나 설치 후 터미널을 다시 여세요            |
| `pip` 휠을 빌드할 수 없음 (Windows)       | `pip install --upgrade pip setuptools wheel` 에서        |
| `ModuleNotFoundError: dotenv`             | 을 실행한 다음 다시 시도하세요. `pip install -r requirements.txt` (환경이 설치되지 않음).   |
| Docker 빌드 실패 *디스크 공간 부족*        | Docker Desktop ▸ <em>설정</em> ▸ <em>리소스</em> → 디스크 크기를 늘리세요. |
| VS Code에서 계속 다시 열라는 메시지가 표시됨         | 두 옵션을 모두 활성화했을 수 있습니다. 다음 중 하나를 선택하세요 (가상 환경 <strong>또는</strong> 컨테이너)|
| OpenAI 401 / 429 오류                   | 확인 `OPENAI_API_KEY` 값 / 요청 속도 제한을 확인하세요.             |
| Conda에서 요청한 Python을 찾을 수 없음    | 선택한 채널에서 사용할 수 있는 버전을 확인하거나, Python.org 릴리스의 경우 옵션 A를 사용하세요. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->