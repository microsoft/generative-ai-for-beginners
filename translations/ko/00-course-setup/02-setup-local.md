# 로컬 설정 🖥️

**모든 항목을 자신의 노트북에서 실행하려면 이 가이드를 따르세요.**   
두 가지 방법이 있습니다: **(A) 기본 Python + 가상 환경** 또는 **(B) Docker를 사용하는 VS Code 개발 컨테이너**.  
더 쉬운 방법을 선택하세요. 어느 쪽이든 같은 수업을 진행할 수 있습니다.

## 1. 사전 요구 사항

| 도구               | 버전 / 참고 사항                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (다운로드: <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 6~9과 및 11과의 TypeScript 샘플용 |
| **Git**            | 최신 버전 (Xcode에 포함 / Git for Windows / Linux 패키지 관리자)                   |
| **VS Code**        | 선택 사항이지만 권장 <https://code.visualstudio.com>                             |
| **Docker Desktop** | *옵션 B에서만* 필요합니다. 무료 설치: <https://docs.docker.com/desktop/>                |

> 💡 <strong>팁</strong> – 터미널에서 도구를 확인하세요:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript 샘플의 경우 의존성을 설치하기 전에 다음을 확인하세요: `node --version` 각 샘플 디렉터리에서 다음을 실행하세요: `npm ci`, `npm run build`및 `npm start`. 함께 제공되는 TypeScript 5 컴파일러를 유지하세요. 샘플에서 사용하는 `ts-node`에는 TypeScript 7에서 제공하지 않는 컴파일러 API가 필요합니다.

## 2. 옵션 A – 기본 Python (가장 빠름)

### 1단계 이 저장소 복제

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2단계 가상 환경 생성 및 활성화

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ 이제 프롬프트가 다음으로 시작해야 합니다: (.venv)—이는 가상 환경에 들어왔다는 뜻입니다.

### 3단계 의존성 설치

```bash
pip install -r requirements.txt
```

3절로 건너뛰세요: [API 키](#3-add-your-api-keys)

## 2. 옵션 B – VS Code 개발 컨테이너 (Docker)

이 저장소와 과정은 다음을 사용하도록 설정되어 있습니다: [개발 컨테이너](https://containers.dev?WT.mc_id=academic-105485-koreyst) 이 컨테이너에는 Python3, .NET, Node.js, Java 개발을 지원하는 Universal 런타임이 있습니다. 관련 구성은 다음 파일에 정의되어 있습니다: `devcontainer.json` 이 파일은 이 저장소의 루트에 있는 다음 폴더에 있습니다: `.devcontainer/` 폴더.

>**이 방법을 선택하는 이유는?**
>Codespaces와 동일한 환경을 사용하므로 의존성 차이가 발생하지 않습니다.

### 0단계 추가 도구 설치

Docker Desktop – 다음이 ```docker --version``` 작동하는지 확인하세요.
VS Code Remote – Containers 확장 (ID: ms-vscode-remote.remote-containers).

### 1단계 VS Code에서 저장소 열기

파일 ▸ 폴더 열기… → generative-ai-for-beginners

VS Code가 .devcontainer를 감지하고/ 안내 메시지를 표시합니다.

### 2단계 컨테이너에서 다시 열기

“Reopen in Container”를 클릭하세요. Docker가 이미지를 빌드합니다 (처음에는 약 3분 소요).
터미널 프롬프트가 나타나면 컨테이너에 들어온 것입니다.

## 2. 옵션 C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 는 다음을 설치하기 위한 경량 설치 프로그램입니다: [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python 및 몇 가지 패키지.
Conda 자체는 다양한 Python [**가상 환경**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 과 패키지를 쉽게 설정하고 전환할 수 있게 해 주는 패키지 관리자입니다. 다음을 통해 사용할 수 없는 패키지를 설치할 때도 유용합니다: `pip`.

### 0단계 Miniconda 설치

다음 [MiniConda 설치 가이드](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 를 따라 설정하세요.

```bash
conda --version
```

### 1단계 가상 환경 생성

새 환경 파일을 만드세요 (*environment.yml*). Codespaces를 사용해 따라 하고 있다면 다음 `.devcontainer` 디렉터리에 만드세요. 즉, `.devcontainer/environment.yml`.

### 2단계 환경 파일 내용 작성

다음 스니펫을 추가하세요:  `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### 3단계 Conda 환경 생성

명령줄에서 아래 명령을 실행하세요/터미널

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

문제가 발생하면 다음 [Conda 환경 가이드](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 를 참조하세요.

## 2 옵션 D – 클래식 Jupyter / Jupyter Lab (브라우저에서 사용)

> **누구에게 적합한가요?**  
> 클래식 Jupyter 인터페이스를 좋아하거나 VS Code 없이 노트북을 실행하려는 모든 사용자.  

### 1단계 Jupyter 설치 확인

Jupyter를 로컬에서 시작하려면 터미널/명령줄로 이동하여 과정 디렉터리로 이동한 다음 실행하세요:

```bash
jupyter notebook
```

또는

```bash
jupyterhub
```

그러면 Jupyter 인스턴스가 시작되고 접속할 URL이 명령줄 창에 표시됩니다.

URL에 접속하면 과정 개요가 표시되며 원하는 `*.ipynb` 파일로 이동할 수 있습니다. 예를 들면, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API 키 추가

어떤 유형의 애플리케이션을 개발하든 API 키를 안전하게 보호하는 것이 중요합니다. API 키를 코드에 직접 저장하지 않는 것이 좋습니다. 이러한 정보를 공개 저장소에 커밋하면 보안 문제가 발생할 수 있으며, 악의적인 사용자가 이를 이용할 경우 원치 않는 비용까지 발생할 수 있습니다.
다음은 Python용 `.env` 파일을 만들고 Microsoft Foundry Models 자격 증명을 추가하는 단계별 가이드입니다:

> **참고:** 이 가이드는 다음을 사용합니다: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [17과](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 는 Python 3.11 이상이 필요하며 모델 API 키 대신 Microsoft Entra ID 인증을 사용합니다. 해당 수업의 설정 지침을 따르세요. 완전히 오프라인으로 작업하고 싶다면 다음을 참조하세요: [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **프로젝트 디렉터리로 이동**: 터미널이나 명령 프롬프트를 열고 다음 파일을 만들 프로젝트의 루트 디렉터리로 이동하세요: `.env` 파일.

   ```bash
   cd path/to/your/project
   ```

2. **다음 `.env` 파일 생성**: 원하는 텍스트 편집기를 사용하여 다음 이름의 새 파일을 만드세요: `.env`. 명령줄을 사용한다면 다음을 사용할 수 있습니다: `touch` (Unix 기반 시스템에서) 또는 `echo` (Windows에서):

   Unix 기반 시스템:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **다음 `.env` 파일 편집**: 다음 `.env` 파일을 텍스트 편집기로 여세요 (예: VS Code, Notepad++ 또는 다른 편집기). 파일에 다음 줄을 추가하고 자리 표시자를 실제 Microsoft Foundry 프로젝트 엔드포인트와 API 키로 바꾸세요:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **파일 저장**: 변경 사항을 저장하고 텍스트 편집기를 닫으세요.

5. **설치: `python-dotenv`**: 아직 설치하지 않았다면 다음 패키지를 설치해야 합니다: `python-dotenv` 이 패키지는 다음 파일의 환경 변수를 `.env` Python 애플리케이션에 로드합니다. 다음 명령으로 설치할 수 있습니다: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python 스크립트에서 환경 변수 로드**: Python 스크립트에서 다음 `python-dotenv` 패키지를 사용하여 다음 파일의 환경 변수를 로드하세요: `.env` 파일:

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

완료되었습니다! 다음 파일을 만들고 `.env` Microsoft Foundry Models 자격 증명을 추가한 후 Python 애플리케이션에 로드했습니다.

🔐 .env는 절대 커밋하지 마세요. 이미 .gitignore에 포함되어 있습니다.
제공자별 전체 지침은 다음에 있습니다: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. 다음 단계는?

| 원하는 작업          | 이동할 곳                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 1과 시작      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM 제공자 설정 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| 다른 학습자 만나기 | [Discord 참여](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. 문제 해결

| 증상                                   | 해결 방법                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python을 PATH에 추가하거나 설치 후 터미널을 다시 여세요.            |
| `pip` wheel을 빌드할 수 없음 (Windows)       | `pip install --upgrade pip setuptools wheel` 실행 후 다시 시도하세요.        |
| `ModuleNotFoundError: dotenv`             | 다음 명령을 실행하세요: `pip install -r requirements.txt` (가상 환경이 설치되지 않음).   |
| Docker 빌드 실패 *남은 공간 없음*        | Docker Desktop ▸ *Settings* ▸ *Resources* → 디스크 크기를 늘리세요. |
| VS Code가 계속 다시 열라는 메시지를 표시함         | 두 옵션이 모두 활성화되어 있을 수 있습니다. 하나를 선택하세요 (venv <strong>또는</strong> 컨테이너)|
| OpenAI 401 / 429 오류                   | 다음을 확인하세요: `OPENAI_API_KEY` 값 / 요청 속도 제한.             |
| Conda 사용 중 오류                        | 다음을 사용하여 Microsoft AI 라이브러리를 설치하세요: `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->