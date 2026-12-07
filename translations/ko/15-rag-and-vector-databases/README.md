# 검색 증강 생성(RAG) 및 벡터 데이터베이스

[![검색 증강 생성(RAG) 및 벡터 데이터베이스](../../../translated_images/ko/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

검색 애플리케이션 강의에서는 자체 데이터를 대규모 언어 모델(LLM)에 통합하는 방법을 간략하게 배웠습니다. 이 강의에서는 LLM 애플리케이션에서 데이터를 기반으로 답변을 생성하는 개념, 그 과정의 작동 방식, 임베딩과 텍스트를 포함한 데이터 저장 방법을 더 자세히 살펴보겠습니다.

> **동영상 준비 중**

## 소개

이 강의에서는 다음 내용을 다룹니다:

- RAG의 소개, RAG가 무엇이며 인공지능(AI)에서 사용되는 이유

- 벡터 데이터베이스가 무엇인지 이해하고 애플리케이션용으로 생성하기

- RAG를 애플리케이션에 통합하는 방법을 보여 주는 실습 예제

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- 데이터 검색 및 처리에서 RAG가 갖는 중요성을 설명합니다.

- RAG 애플리케이션을 설정하고 자체 데이터로 LLM의 응답을 기반화합니다

- LLM 애플리케이션에 RAG와 벡터 데이터베이스를 효과적으로 통합합니다.

## 시나리오: 자체 데이터로 LLM 향상하기

이 강의에서는 교육 스타트업에 자체 노트를 추가하여 챗봇이 여러 과목에 관한 더 많은 정보를 제공할 수 있게 하려고 합니다. 학습자는 보유한 노트를 활용해 더 효과적으로 공부하고 다양한 주제를 이해할 수 있으며, 시험 대비 복습도 더 쉽게 할 수 있습니다. 시나리오를 만들기 위해 다음을 사용합니다:

- `Azure OpenAI:` 챗봇을 만드는 데 사용할 LLM

- `AI for beginners' lesson on Neural Networks`: LLM의 응답을 기반화할 데이터

- `Azure AI Search` 및 `Azure Cosmos DB:` 벡터 데이터베이스: 데이터를 저장하고 검색 인덱스를 생성하는 데 사용

사용자는 노트로 연습 퀴즈와 복습용 플래시 카드를 만들고, 노트를 간결하게 요약할 수 있습니다. 시작하기 위해 RAG가 무엇이고 어떻게 작동하는지 살펴보겠습니다:

## 검색 증강 생성(RAG)

LLM 기반 챗봇은 사용자 프롬프트를 처리해 응답을 생성합니다. 챗봇은 대화형으로 설계되어 있으며 다양한 주제에 관해 사용자와 소통합니다. 하지만 응답은 제공된 컨텍스트와 기본 학습 데이터의 범위에 제한됩니다. 예를 들어 GPT-4의 지식 기준일은 2021년 9월이므로, 그 이후에 발생한 사건에 대한 지식이 없습니다. 또한 LLM 학습에 사용되는 데이터에는 개인 노트나 회사 제품 설명서와 같은 기밀 정보가 포함되지 않습니다.

### RAG(검색 증강 생성)의 작동 방식

![RAG의 작동 방식을 보여 주는 그림](../../../translated_images/ko/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

노트에서 퀴즈를 만드는 챗봇을 배포하려 한다고 가정해 보겠습니다. 이 경우 지식 베이스에 연결해야 합니다. 이때 RAG가 도움이 됩니다. RAG는 다음과 같이 작동합니다:

- **지식 베이스:** 검색을 수행하기 전에 문서를 수집하고 전처리해야 합니다. 일반적으로 긴 문서를 더 작은 청크로 나누고, 텍스트 임베딩으로 변환한 다음 데이터베이스에 저장합니다.

- **사용자 쿼리:** 사용자가 질문을 합니다

- **검색:** 사용자가 질문하면 임베딩 모델이 지식 베이스에서 관련 정보를 검색하여 프롬프트에 포함할 추가 컨텍스트를 제공합니다.

- **증강 생성:** LLM은 검색한 데이터를 바탕으로 응답을 개선합니다. 따라서 생성된 응답은 사전 학습 데이터뿐 아니라 추가된 컨텍스트의 관련 정보도 기반으로 할 수 있습니다. 검색된 데이터는 LLM의 응답을 증강하는 데 사용됩니다. 그런 다음 LLM은 사용자의 질문에 대한 답변을 반환합니다.

![RAG 아키텍처를 보여 주는 다이어그램](../../../translated_images/ko/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG는 검색기와 생성기를 결합합니다. 쿼리를 벡터로 변환하고 문서 인덱스와 비교해 관련 텍스트 청크를 찾은 다음, 해당 청크를 LLM에 컨텍스트로 제공합니다. LLM은 이를 바탕으로 응답을 생성합니다. 검색기와 생성기는 서로 다른 모델을 사용할 수 있으며, RAG에는 인코더-디코더 트랜스포머가 필요하지 않습니다.

제안된 논문 [지식 집약적 NLP(자연어 처리 소프트웨어) 작업을 위한 검색 증강 생성](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst)에 따르면, RAG를 구현하는 방식은 다음 두 가지입니다:

- **_RAG-Sequence_** 검색된 문서를 사용해 사용자 쿼리에 대한 최선의 답변을 예측합니다

- **RAG-Token** 문서를 사용해 다음 토큰을 생성한 다음, 문서를 검색해 사용자의 쿼리에 답변합니다

### RAG를 사용하는 이유는 무엇인가요? 

- **풍부한 정보:** 텍스트 응답이 최신 상태를 유지하도록 합니다. 따라서 내부 지식 베이스에 접근해 특정 도메인 작업의 성능을 향상합니다.

- 지식 베이스의 <strong>검증 가능한 데이터</strong>를 활용해 사용자 쿼리에 컨텍스트를 제공함으로써 허위 정보 생성을 줄입니다.

- LLM 미세 조정보다 경제적이므로 <strong>비용 효율적</strong>입니다

## 지식 베이스 만들기

애플리케이션은 개인 데이터, 즉 AI for Beginners 커리큘럼의 신경망 강의를 기반으로 합니다.

### 벡터 데이터베이스

기존 데이터베이스와 달리 벡터 데이터베이스는 임베딩 벡터를 저장하고 관리하며 검색하도록 설계된 특수 데이터베이스입니다. 문서의 수치 표현을 저장합니다. 데이터를 수치 임베딩으로 변환하면 AI 시스템이 데이터를 더 쉽게 이해하고 처리할 수 있습니다.

LLM은 입력 토큰 수에 제한이 있으므로 문서를 임베딩하기 전에 청크로 나눕니다. 사용자가 질문하면 쿼리와 가장 유사한 임베딩을 찾아 관련 텍스트 청크를 프롬프트와 함께 반환합니다. 청크 분할은 LLM에 전달되는 토큰 수를 줄여 비용을 절감할 수도 있습니다.

인기 있는 벡터 데이터베이스로는 Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant, DeepLake 등이 있습니다. 다음 명령을 사용해 Azure CLI로 Azure Cosmos DB 모델을 만들 수 있습니다:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 텍스트에서 임베딩으로

데이터를 저장하기 전에 벡터 임베딩으로 변환해야 합니다. 대용량 문서나 긴 텍스트를 다룬다면 예상되는 쿼리를 기준으로 청크를 나눌 수 있습니다. 청크는 문장 수준이나 단락 수준으로 나눌 수 있습니다. 청크의 의미는 주변 단어에서 도출되므로, 문서 제목을 추가하거나 청크 앞뒤의 텍스트를 포함하는 등 청크에 다른 컨텍스트를 더할 수도 있습니다. 다음과 같이 데이터를 청크로 나눌 수 있습니다:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

청크로 나눈 후에는 다양한 임베딩 모델을 사용해 텍스트를 임베딩할 수 있습니다. 사용할 수 있는 모델로는 word2vec, OpenAI의 ada-002, Azure Computer Vision 등이 있습니다. 사용할 모델은 사용하는 언어, 인코딩할 콘텐츠 유형(텍스트/이미지/오디오), 인코딩 가능한 입력 크기, 임베딩 출력 길이에 따라 달라집니다.

OpenAI의 `text-embedding-ada-002` 모델을 사용해 텍스트를 임베딩한 예는 다음과 같습니다:
![cat 단어의 임베딩](../../../translated_images/ko/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## 검색 및 벡터 검색

사용자가 질문하면 검색기는 쿼리 인코더를 사용해 이를 벡터로 변환한 다음, 문서 검색 인덱스에서 입력과 관련된 문서 벡터를 찾습니다. 검색이 끝나면 입력 벡터와 문서 벡터를 모두 텍스트로 변환해 LLM에 전달합니다.

### 검색

검색은 시스템이 검색 기준에 맞는 문서를 인덱스에서 빠르게 찾으려 할 때 이루어집니다. 검색기의 목적은 컨텍스트를 제공하고 LLM의 응답을 사용자 데이터에 기반화하는 데 사용할 문서를 찾는 것입니다.

데이터베이스 내에서 검색을 수행하는 방법은 다음과 같이 여러 가지가 있습니다:

- **키워드 검색** - 텍스트 검색에 사용

- **벡터 검색** - 임베딩 모델을 사용해 문서를 텍스트에서 벡터 표현으로 변환하며, 단어의 의미를 이용한 <strong>시맨틱 검색</strong>을 지원합니다. 사용자 질문과 벡터 표현이 가장 가까운 문서를 쿼리하여 검색합니다.

- <strong>하이브리드</strong> - 키워드 검색과 벡터 검색을 결합합니다.

데이터베이스에 쿼리와 비슷한 응답이 없으면 검색에 어려움이 생깁니다. 이 경우 시스템은 찾을 수 있는 가장 적절한 정보를 반환하지만, 관련성을 위한 최대 거리를 설정하거나 키워드 검색과 벡터 검색을 결합한 하이브리드 검색을 사용하는 방법도 있습니다. 이 강의에서는 벡터 검색과 키워드 검색을 결합한 하이브리드 검색을 사용합니다. 청크와 임베딩이 들어 있는 열을 갖춘 데이터프레임에 데이터를 저장합니다.

### 벡터 유사도

검색기는 지식 데이터베이스에서 서로 가까운 임베딩, 즉 최근접 이웃을 찾습니다. 이 임베딩은 유사한 텍스트를 나타냅니다. 이 시나리오에서는 사용자가 쿼리를 제출하면 먼저 이를 임베딩한 다음 유사한 임베딩과 매칭합니다. 벡터 유사도를 비교하는 데 가장 널리 사용되는 측정 방법은 두 벡터 사이의 각도를 기준으로 하는 코사인 유사도입니다.

유사도를 측정하는 다른 지표로는 벡터 끝점 사이의 직선 거리인 유클리드 거리와, 두 벡터에서 대응하는 요소의 곱을 합산하는 내적이 있습니다.

### 검색 인덱스

검색을 수행하기 전에 지식 베이스의 검색 인덱스를 만들어야 합니다. 인덱스는 임베딩을 저장하며, 대규모 데이터베이스에서도 가장 유사한 청크를 빠르게 검색할 수 있습니다. 다음을 사용해 로컬에서 인덱스를 만들 수 있습니다:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### 재순위 지정

데이터베이스를 쿼리한 후에는 관련성이 높은 순서대로 결과를 정렬해야 할 수 있습니다. 재순위 지정 LLM은 머신 러닝을 활용해 검색 결과를 관련성이 높은 순서대로 정렬함으로써 관련성을 높입니다. Azure AI Search에서는 시맨틱 재순위 지정기를 사용해 재순위 지정이 자동으로 수행됩니다. 최근접 이웃을 사용한 재순위 지정의 작동 방식은 다음과 같습니다:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### 선택 과제: 근거가 되는 구절이 없는 질문 거부하기

위 인덱스는 기본 유클리드 거리를 사용합니다. **거리가 짧을수록 더 좋습니다**. `kneighbors`는 질문에 답하는 구절이 하나도 없더라도 가장 가까운 구절을 반환합니다. 해당 구절을 사용하기 전에 최대 거리를 설정해 보세요:

1. 강의 데이터로 답할 수 있는 질문(예: "퍼셉트론은 어떤 종류의 분류를 수행하나요?", "어떤 신경망 프레임워크가 언급되나요?")과 의도적으로 답할 수 없는 질문(예: "일본의 수도는 어디인가요?", "사워도우 빵은 어떻게 굽나요?")을 각각 여러 개 포함하는 레이블이 지정된 보정 세트를 만듭니다. 원본 구절을 확인해 레이블이 맞는지 검증합니다.
2. 각 질문을 `create_embeddings`로 임베딩하고 `nbrs.kneighbors([query_vector])`를 쿼리한 다음, 레이블과 함께 가장 가까운 거리(`distances[0][0]`)를 기록합니다. 거리를 비교해 이러한 레이블이 지정된 예제에서 최대 거리를 선택합니다. 두 범위가 겹칠 수 있으므로 답할 수 있는 질문이 거부되는 경우와 답할 수 없는 질문이 허용되는 경우를 모두 고려합니다.
3. 보정에 사용하지 않은 별도의 답변 가능 질문과 답변 불가 질문에 선택한 최대 거리를 테스트합니다. 검색된 구절을 살펴보고 판단 결과를 레이블과 비교합니다. 결과가 좋지 않으면 보정 세트를 다시 검토하고 새로운 홀드아웃 질문으로 다시 평가합니다.
4. 아래 챗봇을 확장해 반환된 각 거리를 해당 인덱스와 짝지은 다음, 거리가 지정한 최댓값 <strong>이하인</strong> 청크만 포함합니다. 통과하는 청크가 없으면 모델을 호출하기 전에 "제공된 문서에 이 질문에 답하기 위한 근거가 충분하지 않습니다."와 같은 메시지를 반환합니다. 그렇지 않으면 통과한 청크만 컨텍스트로 사용합니다.

거리는 휴리스틱일 뿐, 구절이 질문에 답한다는 증거는 아닙니다. 말뭉치나 임베딩이 변경되면 최대 거리를 다시 보정하세요. 다른 거리 또는 유사도 지표에서 사용한 임계값을 재사용하지 마세요.

## 모두 합치기

마지막 단계는 데이터를 기반으로 한 응답을 얻을 수 있도록 LLM을 통합하는 것입니다. 다음과 같이 구현할 수 있습니다:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## 애플리케이션 평가

### 평가 지표

- 자연스럽고 유창하며 사람다운 응답 품질

- 데이터의 근거성: 제공된 문서에서 나온 응답인지 평가

- 관련성: 응답이 질문에 부합하고 관련이 있는지 평가

- 유창성 - 응답의 문법이 올바르고 자연스러운지 평가

## RAG(검색 증강 생성) 및 벡터 데이터베이스 사용 사례

RAG로 애플리케이션을 개선할 수 있는 사용 사례는 다양합니다:

- 질의응답: 회사 데이터를 채팅에 기반화하여 직원들이 질문할 때 사용할 수 있습니다.

- 추천 시스템: 영화, 레스토랑 등 가장 유사한 항목을 매칭하는 시스템을 만들 수 있습니다.

- 챗봇 서비스: 채팅 기록을 저장하고 사용자 데이터를 바탕으로 대화를 개인화할 수 있습니다.

- 벡터 임베딩을 기반으로 한 이미지 검색: 이미지 인식과 이상 탐지에 유용합니다.

## 요약

이 강의에서는 애플리케이션에 데이터를 추가하는 단계부터 쿼리를 처리하고 응답을 생성하는 단계까지 RAG의 기본 사항을 다뤘습니다. Semantic Kernel 및 LangChain과 같은 프레임워크는 검색 파이프라인을 구성하는 데 도움이 됩니다. 애플리케이션에서 정보를 검색하거나 다른 도구를 호출할 시점을 에이전트가 선택해야 한다면 Microsoft Agent Framework와 Microsoft Foundry를 사용하는 [강의 17: AI 에이전트 구축](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)으로 계속 진행하세요.

## 과제

검색 증강 생성(RAG)에 대한 학습을 계속하려면 다음을 만들 수 있습니다:

- 원하는 프레임워크를 사용해 애플리케이션의 프런트 엔드를 구축합니다

- LangChain 또는 Semantic Kernel 프레임워크를 활용해 애플리케이션을 다시 만듭니다.

강의를 완료하신 것을 축하합니다 👏.

## 학습은 여기서 끝나지 않습니다. 여정을 계속하세요

이 강의를 마친 후에는 [생성형 AI 학습 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)을 살펴보고 생성형 AI 지식을 계속 쌓아 보세요!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->