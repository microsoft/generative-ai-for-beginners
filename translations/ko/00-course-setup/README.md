# 이 과정 시작하기

이 과정을 시작하고, 생성형 AI로 무엇을 만들고 싶은지 영감을 얻으시길 기대합니다!

성공적으로 진행할 수 있도록 이 페이지에서 설정 단계와 기술 요구 사항, 그리고 필요한 경우 도움을 받을 수 있는 곳을 안내합니다.

## 설정 단계

이 과정을 시작하려면 다음 단계를 완료해야 합니다.

### 1. 이 저장소 포크하기

[저장소 전체를 포크하여](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) 자신의 GitHub 계정에서 코드를 변경하고 과제를 완료할 수 있습니다. 또한 [별표를 눌러 (🌟) 이 저장소에 표시를 해 두면](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) 이 저장소와 관련 저장소를 더 쉽게 찾을 수 있습니다.

### 2. codespace 만들기

코드를 실행할 때 종속성 문제를 방지하려면 이 과정을 [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

포크한 저장소에서: **Code -> Codespaces -> main에서 새로 만들기**

![codespace를 만드는 버튼이 표시된 대화 상자](../../../translated_images/ko/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI 예제용 시크릿 추가하기

1. ⚙️ 톱니바퀴 아이콘 -> 명령 팔레트-> Codespaces : 사용자 시크릿 관리 -> 새 시크릿 추가.
2. 이름 OPENAI_API_KEY, 키를 붙여넣고 저장합니다.

의 경우 [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), 이 API 키 단계는 건너뛰세요. 해당 Python 및 .NET 샘플은 Foundry 프로젝트에서 Microsoft Entra ID 로그인을 사용합니다. Python 3.12 이상을 포함하여 해당 강의 자체의 종속성 및 환경 설정을 따르세요 (3.14.11 권장) 또는 .NET 8 SDK 이상을 사용하세요.

### 3. 다음 단계

| 원하는 작업…          | 이동할 곳…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1 시작      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| 오프라인으로 작업        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM 공급자 설정 | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| 다른 학습자 만나기 | [Discord에 참여하기](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 문제 해결


| 증상                                   | 해결 방법                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| 컨테이너 빌드가 멈춤 > 10분            | **Codespaces ➜ “컨테이너 다시 빌드”**                            |
| `python: command not found`               | 터미널이 연결되지 않음; 클릭 **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI에서            | 잘못되었거나 / 만료됨 `OPENAI_API_KEY`                                |
| VS Code에 “Dev container mounting…”이 표시됨   | 브라우저 탭을 새로 고침하세요—Codespaces의 연결이 끊기는 경우가 있습니다   |
| 노트북 커널이 없음                   | 노트북 메뉴 ➜ **커널 ▸ 커널 선택 ▸ Python 3**           |

   Unix 기반 시스템:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **을 편집합니다 `.env` 파일**: 을 엽니다 `.env` 텍스트 편집기에서 파일을 (예: VS Code, Notepad++ 또는 다른 편집기). 실제 Microsoft Foundry Models 엔드포인트와 키로 자리 표시자를 바꾸어 다음 줄을 파일에 추가합니다 (확인 [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) 이 정보를 얻는 방법은 다음을 참고하세요):

   > **참고:** 사용 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 호스팅 모델에 사용합니다. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) 은 모델 API 키 대신 Microsoft Entra ID를 사용합니다. 강의 내 설정 안내를 따르세요.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **파일 저장**: 변경 사항을 저장하고 텍스트 편집기를 닫습니다.

5. **설치 `python-dotenv`**: 아직 설치하지 않았다면 다음을 설치해야 합니다 `python-dotenv` 환경 변수를 `.env` 파일에서 Python 애플리케이션으로 불러오는 패키지입니다. 다음 방법으로 설치할 수 있습니다 `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python 스크립트에서 환경 변수 불러오기**: Python 스크립트에서 `python-dotenv` 패키지를 사용하여 환경 변수를 `.env` 파일에서 불러옵니다:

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

이제 끝났습니다! 성공적으로 `.env` 파일을 만들고, Microsoft Foundry Models 자격 증명을 추가한 다음 Python 애플리케이션으로 불러왔습니다.

## 컴퓨터에서 로컬로 실행하는 방법

Python 예제를 로컬에서 실행하려면 [Python 3.14.11을 설치하고](https://www.python.org/downloads/release/python-31411/) 로컬 설정 가이드를 [따르세요](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). 과정에서 필요한 최소 버전은 Python 3.12입니다. Lesson 17에는 자체 종속성이 있으며, .NET 대안은 .NET 8 SDK 이상이 필요합니다.

그런 다음 저장소를 사용하려면 저장소를 복제해야 합니다:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

필요한 파일을 모두 체크아웃했으면 시작할 수 있습니다!

## 선택 단계

### Miniconda 설치

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) 는 다음을 설치하기 위한 경량 설치 프로그램입니다 [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python 및 몇 가지 패키지를 설치합니다.
Conda는 그 자체로 패키지 관리자이며, 여러 Python [**가상 환경**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) 과 패키지를 쉽게 설정하고 전환할 수 있게 해줍니다. 또한 다음을 통해 제공되지 않는 패키지를 설치할 때도 유용합니다 `pip`.

다음 안내를 따라 [MiniConda 설치 가이드](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) 를 참고하여 설정할 수 있습니다.

Miniconda를 설치했다면 다음을 복제해야 합니다 [저장소](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (아직 복제하지 않은 경우)

제공된 `.devcontainer/environment.yml` 파일을 사용하세요. 이 파일은 Conda의
채널에서 사용할 수 있는 최신 Python `defaults` 3.14 패치 버전을 선택합니다:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda 릴리스는 Python.org보다 늦게 제공될 수 있습니다. 정확한 Python 3.14.11 릴리스를 사용하려면
의 기본 Python 옵션을 따르세요 [로컬 설정 가이드](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
자체 요구 사항 파일이 있는 강의의 경우 별도의 환경을 만들고
SDK 스택을 섞지 말고 해당 요구 사항을 설치하세요.

이제 명령줄에서 아래 명령을 실행하여 Conda 환경을 만들 수 있습니다/터미널

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

문제가 발생하면 다음을 참고하세요 [Conda 환경 가이드](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Python 지원 확장과 함께 Visual Studio Code 사용하기

다음 사용을 권장합니다 [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) 편집기와 [Python 지원 확장](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 이 과정을 위해 설치하세요. 다만 이는 권장 사항일 뿐 필수 요구 사항은 아닙니다

> <strong>참고</strong>: VS Code에서 과정 저장소를 열면 컨테이너 내에서 프로젝트를 설정하는 옵션이 제공됩니다. 이는 과정 저장소에 [특수 `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) 디렉터리가 있기 때문입니다. 자세한 내용은 뒤에서 다룹니다.

> <strong>참고</strong>: 저장소를 복제한 후 VS Code에서 열면 Python 지원 확장을 설치하라는 메시지가 자동으로 표시됩니다.

> <strong>참고</strong>: VS Code에서 저장소를 컨테이너로 다시 열도록 제안하면 로컬에 설치된 Python 버전을 사용하기 위해 이 요청을 거부하세요.

### 브라우저에서 Jupyter 사용하기

프로젝트 작업은 다음을 사용하여 수행할 수도 있습니다 [Jupyter 환경](https://jupyter.org?WT.mc_id=academic-105485-koreyst) 브라우저에서 바로 이용할 수 있습니다. 클래식 Jupyter와 [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) 는 자동 완성, 코드 강조 표시 등의 기능을 갖춘 매우 편리한 개발 환경을 제공합니다.

로컬에서 Jupyter를 시작하려면 터미널/명령줄에서 과정 디렉터리로 이동한 다음 다음 명령을 실행하세요:

```bash
jupyter notebook
```

또는

```bash
jupyterhub
```

그러면 Jupyter 인스턴스가 시작되고, 접속할 URL이 명령줄 창에 표시됩니다.

URL에 접속하면 과정 개요가 표시되고 원하는 `*.ipynb` 파일로 이동할 수 있습니다. 예를 들어, `08-building-search-applications/python/oai-solution.ipynb`.

### 컨테이너에서 실행하기

컴퓨터나 Codespace에서 모든 것을 설정하는 대신 [컨테이너](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)를 사용할 수도 있습니다. 과정 저장소의 특수 `.devcontainer` 폴더를 사용하면 VS Code에서 컨테이너 내에 프로젝트를 설정할 수 있습니다. Codespaces 외부에서 사용하려면 Docker를 설치해야 하며, 솔직히 설정에 다소 노력이 들기 때문에 컨테이너 사용 경험이 있는 분들에게만 권장합니다.

GitHub Codespaces를 사용할 때 API 키를 안전하게 보관하는 가장 좋은 방법 중 하나는 Codespace Secrets를 사용하는 것입니다. 자세한 내용은 다음 [Codespaces 시크릿 관리](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) 가이드를 참고하세요.


## 강의 및 기술 요구 사항

이 과정에는 생성형 AI 개념을 설명하는 “Learn” 강의와 실습 코드 예제가 포함된 “Build” 강의가 있으며, 가능한 경우 **Python** 과 **TypeScript** 를 모두 사용합니다.

코딩 강의에서는 Microsoft Foundry의 Azure OpenAI를 사용합니다. Azure 구독과 API 키가 필요합니다. 신청 없이 바로 이용할 수 있으므로 다음을 수행할 수 있습니다 [Microsoft Foundry 리소스를 만들고 모델을 배포하여](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 엔드포인트와 키를 받으세요.

각 코딩 강의에는 다음도 포함되어 있습니다 `README.md` 실행하지 않고도 코드와 출력을 확인할 수 있는 파일입니다.

## Azure OpenAI Service를 처음 사용하는 경우

Azure OpenAI Service를 처음 사용한다면 다음 가이드를 따라 [Azure OpenAI Service 리소스를 만들고 배포하세요.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API를 처음 사용하는 경우

OpenAI API를 처음 사용한다면 다음 가이드를 따라 [인터페이스를 만들고 사용하세요.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## 다른 학습자 만나기

공식 [AI Community Discord 서버에 채널을 만들었습니다](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) 다른 학습자들과 만날 수 있습니다. 비슷한 생각을 가진 기업가, 빌더, 학생 및 생성형 AI 역량을 키우려는 사람들과 교류하기에 좋습니다.

[![Discord 채널 참여하기](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

프로젝트 팀도 이 Discord 서버에서 학습자들을 도와드립니다.

## 기여하기

이 과정은 오픈 소스 프로젝트입니다. 개선할 부분이나 문제가 있으면 다음을 작성해 주세요 [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) 또는 [GitHub 이슈를 등록해 주세요](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

프로젝트 팀은 모든 기여를 확인합니다. 오픈 소스에 기여하는 것은 생성형 AI 분야에서 경력을 쌓는 훌륭한 방법입니다.

대부분의 기여를 위해서는 Contributor License Agreement에 동의해야 합니다 (CLA) 이는 기여물을 사용할 권리가 자신에게 있으며, 실제로 해당 권리를 당사에 부여한다는 내용입니다. 자세한 내용은 다음을 방문하세요 [CLA, Contributor License Agreement 웹사이트](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

중요: 이 저장소의 텍스트를 번역할 때 기계 번역을 사용하지 마세요. 커뮤니티에서 번역을 검토할 예정이므로, 능숙한 언어에 한해서만 번역에 자원해 주세요.

Pull Request를 제출하면 CLA-bot이 자동으로 CLA 제공이 필요한지 판단하고 PR에 적절한 표시를 추가합니다 (예: 레이블, 댓글). 봇이 제공하는 안내를 따르기만 하면 됩니다. CLA는 당사의 모든 저장소를 통틀어 한 번만 제출하면 됩니다.

이 프로젝트는 다음을 채택했습니다 [Microsoft 오픈 소스 행동 강령](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). 자세한 내용은 행동 강령 FAQ를 읽거나 다음으로 문의하세요 [opencode 이메일](mailto:opencode@microsoft.com) 추가 질문이나 의견이 있는 경우.

## 시작하기

이 과정을 완료하는 데 필요한 단계를 마쳤으니, 이제 다음 주제로 시작해 보겠습니다 [생성형 AI와 LLM 소개](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->