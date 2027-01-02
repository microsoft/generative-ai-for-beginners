# 검색 애플리케이션 구축하기

[![생성형 AI 및 대규모 언어 모델 소개](../../../translated_images/ko/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _위 이미지를 클릭하여 이 강의 동영상 보기_

LLM은 챗봇과 텍스트 생성만을 위한 것이 아닙니다. 임베딩을 사용해 검색 애플리케이션을 구축하는 것도 가능합니다. 임베딩은 벡터라고도 하는 데이터의 수치 표현이며, 데이터의 시맨틱 검색에 사용할 수 있습니다.

이 강의에서는 교육 스타트업을 위한 검색 애플리케이션을 구축합니다. 저희 스타트업은 개발도상국 학생들에게 무료 교육을 제공하는 비영리 단체입니다. 저희 스타트업에는 학생들이 AI를 배우는 데 활용할 수 있는 수많은 YouTube 동영상이 있습니다. 저희 스타트업은 학생들이 질문을 입력해 YouTube 동영상을 검색할 수 있는 애플리케이션을 구축하고자 합니다.

예를 들어, 학생이 'Jupyter Notebooks란 무엇인가요?' 또는 'Azure ML이란 무엇인가요?'라고 입력하면 검색 애플리케이션은 질문과 관련 있는 YouTube 동영상 목록을 반환합니다. 더 나아가, 질문에 대한 답이 있는 동영상 속 위치의 링크도 반환합니다.

## 소개

이 강의에서는 다음 내용을 다룹니다.

- 시맨틱 검색과 키워드 검색.
- 텍스트 임베딩이란 무엇인지.
- 텍스트 임베딩 인덱스 만들기.
- 텍스트 임베딩 인덱스 검색하기.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- 시맨틱 검색과 키워드 검색의 차이점 설명하기.
- 텍스트 임베딩이 무엇인지 설명하기.
- 임베딩을 사용해 데이터를 검색하는 애플리케이션 만들기.

## 검색 애플리케이션을 구축해야 하는 이유

검색 애플리케이션을 만들면 임베딩을 사용해 데이터를 검색하는 방법을 이해하는 데 도움이 됩니다. 또한 학생들이 정보를 빠르게 찾는 데 사용할 수 있는 검색 애플리케이션을 구축하는 방법도 배웁니다.

이 강의에는 Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube 채널의 YouTube 자막을 임베딩한 인덱스가 포함되어 있습니다. AI Show는 AI와 머신 러닝을 가르치는 YouTube 채널입니다. 임베딩 인덱스에는 2023년 10월까지의 각 YouTube 자막에 대한 임베딩이 포함되어 있습니다. 이 임베딩 인덱스를 사용해 저희 스타트업을 위한 검색 애플리케이션을 구축합니다. 검색 애플리케이션은 질문에 대한 답이 있는 동영상 속 위치의 링크를 반환합니다. 학생들이 필요한 정보를 빠르게 찾을 수 있는 좋은 방법입니다.

다음은 'azure ml에서 rstudio를 사용할 수 있나요?'라는 질문의 시맨틱 검색 예시입니다. YouTube URL을 확인해 보세요. 질문에 대한 답이 있는 동영상 속 위치로 이동하는 타임스탬프가 URL에 포함되어 있습니다.

![“azure ml에서 rstudio를 사용할 수 있나요?”라는 질문에 대한 시맨틱 검색](../../../translated_images/ko/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## 시맨틱 검색이란?

이제 시맨틱 검색이 무엇인지 궁금할 수 있습니다. 시맨틱 검색은 쿼리의 단어가 가진 의미, 즉 시맨틱을 사용해 관련 결과를 반환하는 검색 기법입니다.

다음은 시맨틱 검색의 예입니다. 자동차를 사려고 한다고 가정해 보겠습니다. '내 드림카'를 검색할 수도 있습니다. 시맨틱 검색은 자동차에 대한 `dreaming` 것이 아니라, `ideal` 자동차를 사고 싶어 한다는 점을 이해합니다. 시맨틱 검색은 사용자의 의도를 파악해 관련 결과를 반환합니다. 다른 방법은 `keyword search`이며, 이 방법은 문자 그대로 자동차에 대한 꿈을 검색하므로 관련 없는 결과를 반환하는 경우가 많습니다.

## 텍스트 임베딩이란?

[텍스트 임베딩](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst)은 [자연어 처리](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst)에서 사용하는 텍스트 표현 기법입니다. 텍스트 임베딩은 텍스트를 의미에 기반한 수치로 표현한 것입니다. 임베딩은 기계가 쉽게 이해할 수 있는 방식으로 데이터를 표현하는 데 사용됩니다. 텍스트 임베딩을 만드는 모델은 다양합니다. 이 강의에서는 OpenAI 임베딩 모델을 사용해 임베딩을 생성하는 데 중점을 둡니다.

예를 들어, 다음 텍스트가 AI Show YouTube 채널의 에피소드 중 하나의 자막에 있다고 상상해 보세요.

```text
Today we are going to learn about Azure Machine Learning.
```

이 텍스트를 OpenAI Embedding API에 전달하면 1536개의 숫자, 즉 벡터로 구성된 다음 임베딩이 반환됩니다. 벡터의 각 숫자는 텍스트의 서로 다른 측면을 나타냅니다. 간결하게 보여드리기 위해 벡터의 처음 10개 숫자를 소개합니다.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## 임베딩 인덱스는 어떻게 만들어질까요?

이 강의의 임베딩 인덱스는 일련의 Python 스크립트로 만들었습니다. 스크립트와 실행 지침은 이 강의의 'scripts` 폴더에 있는 [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst)에서 확인할 수 있습니다. 임베딩 인덱스가 제공되므로 이 강의를 완료하기 위해 스크립트를 실행할 필요는 없습니다.

스크립트는 다음 작업을 수행합니다.

1. [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) 재생 목록에 있는 각 YouTube 동영상의 자막을 다운로드합니다.
2. [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)를 사용해 YouTube 자막의 처음 3분에서 발표자 이름을 추출합니다. 각 동영상의 발표자 이름은 `embedding_index_3m.json`이라는 임베딩 인덱스에 저장됩니다.
3. 그런 다음 자막 텍스트를 <strong>3분 분량의 텍스트 세그먼트</strong>로 나눕니다. 다음 세그먼트의 약 20개 단어를 겹치게 포함해 세그먼트의 임베딩이 잘리지 않도록 하고 검색 컨텍스트를 개선합니다.
4. 그런 다음 각 텍스트 세그먼트를 OpenAI Chat API에 전달해 60단어로 요약합니다. 요약도 임베딩 인덱스 `embedding_index_3m.json`에 저장됩니다.
5. 마지막으로 세그먼트 텍스트를 OpenAI Embedding API에 전달합니다. Embedding API는 세그먼트의 의미를 나타내는 1536개의 숫자로 된 벡터를 반환합니다. 세그먼트는 OpenAI 임베딩 벡터와 함께 임베딩 인덱스 `embedding_index_3m.json`에 저장됩니다.

### 벡터 데이터베이스

강의를 간단하게 진행하기 위해 임베딩 인덱스는 `embedding_index_3m.json`이라는 JSON 파일에 저장한 후 Pandas DataFrame에 로드합니다. 하지만 실제 환경에서는 임베딩 인덱스를 [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst)와 같은 벡터 데이터베이스에 저장할 수 있습니다.

## 코사인 유사도 이해하기

텍스트 임베딩에 대해 배웠으니, 다음 단계는 텍스트 임베딩을 사용해 데이터를 검색하고 특히 코사인 유사도를 사용해 주어진 쿼리와 가장 유사한 임베딩을 찾는 방법을 배우는 것입니다.

### 코사인 유사도란?

코사인 유사도는 두 벡터 간 유사도를 측정하는 값이며, `nearest neighbor search`이라고도 합니다. 코사인 유사도 검색을 수행하려면 OpenAI Embedding API를 사용해 _쿼리_ 텍스트를 _벡터화_해야 합니다. 그런 다음 쿼리 벡터와 임베딩 인덱스의 각 벡터 사이의 _코사인 유사도_를 계산합니다. 임베딩 인덱스에는 각 YouTube 자막 텍스트 세그먼트에 대한 벡터가 있다는 점을 기억하세요. 마지막으로 코사인 유사도를 기준으로 결과를 정렬하면 코사인 유사도가 가장 높은 텍스트 세그먼트가 쿼리와 가장 유사한 결과가 됩니다.

수학적 관점에서 코사인 유사도는 다차원 공간에 투영된 두 벡터 사이의 각도에 대한 코사인을 측정합니다. 이 측정값은 유용합니다. 크기 차이로 인해 두 문서 사이의 유클리드 거리가 멀더라도 두 문서 사이의 각도는 더 작을 수 있으며, 따라서 코사인 유사도는 더 높을 수 있기 때문입니다. 코사인 유사도 방정식에 대한 자세한 내용은 [코사인 유사도](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst)를 참조하세요.

## 첫 번째 검색 애플리케이션 구축하기

다음으로, 임베딩을 사용해 검색 애플리케이션을 구축하는 방법을 알아보겠습니다. 이 검색 애플리케이션을 사용하면 학생들이 질문을 입력해 동영상을 검색할 수 있습니다. 검색 애플리케이션은 질문과 관련 있는 동영상 목록을 반환합니다. 또한 질문에 대한 답이 있는 동영상 속 위치의 링크도 반환합니다.

이 솔루션에는 Python 3.12 이상을 사용하세요. 새 환경에는 Python 3.14.11을 권장합니다. 다음의 [로컬 설정 가이드](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) 를 Windows, macOS 또는 Linux에서 따르고, 이 강의의 요구 사항을 별도의 환경에 설치하세요.

## 과제 - 학생들이 사용할 검색 애플리케이션 구축하기

이 강의의 시작 부분에서 저희 스타트업을 소개했습니다. 이제 학생들이 평가에 사용할 검색 애플리케이션을 구축할 수 있도록 지원할 차례입니다.

이 과제에서는 검색 애플리케이션을 구축하는 데 사용할 Azure OpenAI Services를 만듭니다. 다음 Azure OpenAI Services를 만들게 됩니다. 이 과제를 완료하려면 Azure 구독이 필요합니다.

### Azure Cloud Shell 시작

1. [Azure 포털](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst)에 로그인합니다.
2. Azure 포털의 오른쪽 위 모서리에 있는 Cloud Shell 아이콘을 선택합니다.
3. 환경 유형으로 <strong>Bash</strong>를 선택합니다.

#### 리소스 그룹 만들기

> 이 지침에서는 미국 동부에 있는 "semantic-video-search"라는 리소스 그룹을 사용합니다.
> 리소스 그룹의 이름을 변경할 수 있지만, 리소스 위치를 변경할 때는
> [모델 가용성 표](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst)를 확인하세요.

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Service 리소스 만들기

Azure Cloud Shell에서 다음 명령을 실행해 Azure OpenAI Service 리소스를 만듭니다.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### 이 애플리케이션에서 사용할 엔드포인트와 키 가져오기

Azure Cloud Shell에서 다음 명령을 실행해 Azure OpenAI Service 리소스의 엔드포인트와 키를 가져옵니다.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI Embedding 모델 배포

Azure Cloud Shell에서 다음 명령을 실행해 OpenAI Embedding 모델을 배포합니다.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## 솔루션

GitHub Codespaces에서 [솔루션 노트북](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst)을 열고 Jupyter Notebook의 지침을 따릅니다.

노트북을 실행하면 쿼리를 입력하라는 메시지가 표시됩니다. 입력 상자는 다음과 같습니다.

![사용자가 쿼리를 입력하는 입력 상자](../../../translated_images/ko/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## 잘하셨습니다! 계속 학습하기

이 강의를 마친 후 [생성형 AI 학습 모음](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)을 확인하여 생성형 AI 지식을 계속 쌓아 보세요!

9강으로 이동해 [이미지 생성 애플리케이션 구축하기](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)를 살펴보세요!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->