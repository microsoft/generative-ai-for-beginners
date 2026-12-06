# 이 과정 시작하기

이 과정을 시작하고 생성형 AI로 어떤 영감을 얻어 무엇을 만들어낼지 확인하게 되어 매우 기쁩니다!

성공적으로 진행할 수 있도록 이 페이지에서 설정 단계, 기술 요구 사항, 필요한 경우 도움을 받을 수 있는 곳을 안내합니다.

## 설정 단계

이 과정을 시작하려면 다음 단계를 완료해야 합니다.

### 1. 이 저장소 포크하기

[저장소 전체 포크하기](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 코드를 변경하고 과제를 완료할 수 있도록 자신의 GitHub 계정으로 포크하세요. 또한 [별표를 눌러 (🌟) 이 저장소](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) 와 관련 저장소를 쉽게 찾을 수 있습니다.

### 2. Codespace 만들기

코드 실행 시 종속성 문제를 방지하려면 이 과정을 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

포크한 저장소에서: **Code -> Codespaces -> New on main**

![Codespace를 만드는 버튼이 표시된 대화 상자](../../../translated_images/ko/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI 예제용 비밀 추가하기

1. ⚙️ 톱니바퀴 아이콘 -> 명령 팔레트 -> Codespaces: 사용자 비밀 관리 -> 새 비밀 추가.
2. 이름은 OPENAI_API_KEY로 지정하고 키를 붙여 넣은 뒤 저장하세요.

Lesson [17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)의 경우 이 API 키 단계를 건너뛰세요. Python 및 .NET 샘플은 Foundry 프로젝트에서 Microsoft Entra ID 로그인을 사용합니다. Python 3.11+ 또는 .NET 8 SDK 이상을 포함하여 해당 강의 자체의 종속성 및 환경 설정을 따르세요.

### 3. 다음 단계는?

| 원하는 작업…          | 이동…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 시작하기      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 오프라인으로 작업하기        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM 공급자 설정하기 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 다른 학습자 만나기 | [Discord에 참여하기](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 문제 해결


| 증상                                   | 해결 방법                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 컨테이너 빌드가 멈춤 > 10분            | **Codespaces ➜ “컨테이너 다시 빌드”**                            |
| `python: command not found`               | 터미널이 연결되지 않음; 클릭 **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI 사용 시            | 잘못됨 / 만료됨 `OPENAI_API_KEY`                                |
| VS Code에 “개발 컨테이너를 탑재하는 중…”이 표시됨   | 브라우저 탭을 새로 고치세요. Codespaces 연결이 끊기는 경우가 있습니다.   |
| 노트북 커널이 없음                   | 노트북 메뉴 ➜ **커널 ▸ 커널 선택 ▸ Python 3**           |

   Unix 기반 시스템:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **편집 `.env` 파일**: 다음을 엽니다 `.env` 텍스트 편집기에서 파일을 엽니다 (예: VS Code, Notepad++ 또는 다른 편집기). 다음 줄을 파일에 추가하고, 자리 표시자를 실제 Microsoft Foundry Models 엔드포인트와 키로 바꾸세요 (확인하세요 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 이를 얻는 방법은):

   > **참고:** 사용 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 호스팅 모델에 사용하세요. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 은 모델 API 키 대신 Microsoft Entra ID를 사용합니다. 해당 강의의 자체 설정을 따르세요.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **파일 저장**: 변경 사항을 저장하고 텍스트 편집기를 닫으세요.

5. **설치 `python-dotenv`**: 아직 설치하지 않았다면 다음을 설치해야 합니다 `python-dotenv` 환경 변수를 `.env` 파일에서 Python 애플리케이션으로 불러오는 패키지입니다. 다음 명령을 사용해 설치할 수 있습니다 `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python 스크립트에서 환경 변수 불러오기**: Python 스크립트에서 다음 `python-dotenv` 패키지를 사용해 환경 변수를 `.env` 파일에서 불러오세요:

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

## 컴퓨터에서 로컬로 실행하는 방법

Python 예제를 로컬에서 실행하려면 [Python을 설치하고](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) 해당 강의의 요구 사항을 확인하세요. Lesson 17에는 Python 3.11 이상과 자체 종속성이 필요하며, .NET 대안을 사용하려면 .NET 8 SDK 이상이 필요합니다.

그런 다음 저장소를 사용하려면 저장소를 복제해야 합니다:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

필요한 파일을 모두 확인했으면 시작할 수 있습니다!

## 선택 단계

### Miniconda 설치하기

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 는 다음을 설치하기 위한 경량 설치 프로그램입니다 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python 및 몇 가지 패키지.
Conda는 패키지 관리자입니다. 여러 Python 간편하게 설정하고 전환할 수 있습니다 [**가상 환경**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 및 패키지를 관리할 수 있습니다. 또한 다음을 통해 제공되지 않는 패키지를 설치할 때도 유용합니다 `pip`.

다음 [MiniConda 설치 가이드](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 를 따라 설정할 수 있습니다.

Miniconda를 설치한 뒤에는 [저장소를](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (아직 복제하지 않았다면 복제해야 합니다)

다음으로 가상 환경을 만들어야 합니다. Conda에서 가상 환경을 만들려면 새 환경 파일을 만드세요 (_environment.yml_). Codespaces를 사용하는 경우 이 파일을 다음 안에 만드세요 `.devcontainer` 디렉터리 `.devcontainer/environment.yml`.

아래 예제 내용으로 환경 파일을 채우세요:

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

conda 사용 중 오류가 발생하면 터미널에서 다음 명령을 실행해 Microsoft AI 라이브러리를 수동으로 설치할 수 있습니다.

```
conda install -c microsoft azure-ai-ml
```

환경 파일은 필요한 종속성을 지정합니다. `<environment-name>` 는 Conda 환경에 사용할 이름이고, `<python-version>` 는 사용할 Python 버전입니다. Lesson 17에서는 `3.11` 이상 버전을 선택하고 일반 환경에만 의존하지 말고 해당 강의 자체의 요구 사항을 설치하세요.

이제 명령줄에서 아래 명령을 실행하여 Conda 환경을 만들 수 있습니다/터미널

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

문제가 발생하면 [Conda 환경 가이드](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) 를 참고하세요.

### Python 지원 확장 프로그램과 함께 Visual Studio Code 사용하기

다음 편집기 사용을 권장합니다 [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 에 [Python 지원 확장 프로그램을](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 설치하여 이 과정을 진행하세요. 다만 이는 권장 사항일 뿐 필수 요건은 아닙니다

> <strong>참고</strong>: VS Code에서 과정 저장소를 열면 컨테이너 내에서 프로젝트를 설정할 수 있습니다. 이는 저장소에 [특수 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 디렉터리가 있기 때문입니다. 자세한 내용은 뒤에서 설명합니다.

> <strong>참고</strong>: 저장소를 복제한 뒤 VS Code에서 열면 Python 지원 확장 프로그램 설치를 자동으로 권장합니다.

> <strong>참고</strong>: VS Code에서 저장소를 컨테이너에서 다시 열라는 메시지가 표시되면 로컬에 설치된 Python을 사용하기 위해 거절하세요.

### 브라우저에서 Jupyter 사용하기

다음 환경을 사용해 프로젝트를 진행할 수도 있습니다 [Jupyter 환경](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 브라우저에서 바로 사용할 수 있습니다. 클래식 Jupyter와 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 모두 자동 완성, 코드 강조 표시 등의 기능을 갖춘 쾌적한 개발 환경을 제공합니다.

Jupyter를 로컬에서 시작하려면 터미널을 엽니다/명령줄에서 과정 디렉터리로 이동한 다음 다음 명령을 실행하세요:

```bash
jupyter notebook
```

또는

```bash
jupyterhub
```

그러면 Jupyter 인스턴스가 시작되고 접속 URL이 명령줄 창에 표시됩니다.

URL에 접속하면 과정 개요가 표시되고 원하는 `*.ipynb` 파일로 이동할 수 있습니다. 예를 들어, `08-building-search-applications/python/oai-solution.ipynb`.

### 컨테이너에서 실행하기

컴퓨터나 Codespace에 모든 것을 설정하는 대신 사용할 수 있는 방법은 [컨테이너](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)입니다. 저장소의 특수 `.devcontainer` 폴더를 사용하면 VS Code에서 컨테이너 내에 프로젝트를 설정할 수 있습니다. Codespaces 외부에서 이 방법을 사용하려면 Docker를 설치해야 하며, 솔직히 설정 과정이 다소 번거롭습니다. 따라서 컨테이너 사용 경험이 있는 분에게만 권장합니다.

GitHub Codespaces에서 API 키를 안전하게 보관하는 가장 좋은 방법 중 하나는 Codespace 비밀을 사용하는 것입니다. 자세한 내용은 [Codespaces 비밀 관리](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 가이드를 참고하세요.


## 강의 및 기술 요구 사항

이 과정에는 생성형 AI 개념을 설명하는 “Learn” 강의와 실제 코드 예제를 다루는 “Build” 강의가 포함되어 있으며, 가능한 경우 **Python** 및 **TypeScript** 를 모두 사용합니다.

코딩 강의에서는 Microsoft Foundry의 Azure OpenAI를 사용합니다. Azure 구독과 API 키가 필요합니다. 신청 절차 없이 누구나 이용할 수 있으므로 다음을 통해 [Microsoft Foundry 리소스를 만들고 모델을 배포하여](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 엔드포인트와 키를 발급받을 수 있습니다.

각 코딩 강의에는 다음 파일도 포함되어 있습니다 `README.md` 실행하지 않고도 코드와 출력을 확인할 수 있는 파일입니다.

## Azure OpenAI 서비스를 처음 사용하는 경우

Azure OpenAI 서비스를 처음 사용한다면 다음 가이드를 따라 [Azure OpenAI 서비스 리소스를 만들고 배포하세요.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API를 처음 사용하는 경우

OpenAI API를 처음 사용한다면 다음 가이드를 따라 [인터페이스를 만들고 사용하세요.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 다른 학습자 만나기

공식 [AI Community Discord 서버](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 에 다른 학습자를 만날 수 있는 채널을 만들었습니다. 생성형 AI 분야에서 함께 성장하고자 하는 기업가, 제작자, 학생 및 모든 사람과 교류하기에 좋은 곳입니다.

[![Discord 채널 참여하기](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

프로젝트 팀도 이 Discord 서버에서 학습자를 도와드립니다.

## 기여하기

이 과정은 오픈 소스 프로젝트입니다. 개선할 점이나 문제가 있으면 다음을 만들어 주세요 [풀 리퀘스트](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 또는 [GitHub 이슈를 등록하세요](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

프로젝트 팀은 모든 기여 사항을 확인합니다. 오픈 소스에 기여하는 것은 생성형 AI 분야에서 경력을 쌓는 훌륭한 방법입니다.

대부분의 기여에는 기여자 라이선스 계약 ((CLA)) 에 동의해야 합니다. 이 계약은 기여물을 사용할 권리가 귀하에게 있으며, 실제로 해당 권리를 우리에게 부여한다는 내용을 담고 있습니다. 자세한 내용은 다음을 방문하세요 [기여자 라이선스 계약(CLA) 웹사이트](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

중요: 이 저장소의 텍스트를 번역할 때 기계 번역을 사용하지 마세요. 커뮤니티에서 번역을 검토할 예정이므로, 능숙한 언어의 번역에만 자원해 주세요.

풀 리퀘스트를 제출하면 CLA 봇이 CLA 제출이 필요한지 자동으로 확인하고 PR에 적절한 표시를 추가합니다 (예: 라벨, 댓글). 봇이 제공하는 안내를 따르세요. CLA는 이 CLA를 사용하는 모든 저장소에서 한 번만 제출하면 됩니다.

이 프로젝트는 다음을 채택했습니다 [Microsoft 오픈 소스 행동 강령](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). 자세한 내용은 행동 강령 FAQ를 읽거나 다음으로 문의하세요 [opencode 이메일](mailto:opencode@microsoft.com) 추가 질문이나 의견이 있는 경우.

## 시작하기

이 과정을 완료하는 데 필요한 단계를 모두 마쳤으니, 이제 다음 내용을 살펴보며 시작해 봅시다 [생성형 AI와 LLM 소개](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->