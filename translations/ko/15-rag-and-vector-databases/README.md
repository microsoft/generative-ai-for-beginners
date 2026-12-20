# 검색 증강 생성 (RAG) 및 벡터 데이터베이스

[![검색 증강 생성 (RAG) 및 벡터 데이터베이스](../../../translated_images/ko/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

검색 애플리케이션 강의에서는 자체 데이터를 대규모 언어 모델에 통합하는 방법을 간략히 살펴보았습니다 (LLM). 이번 강의에서는 LLM 애플리케이션에서 데이터에 근거를 두는 개념과 그 과정의 작동 방식, 임베딩과 텍스트를 비롯한 데이터 저장 방법을 더 자세히 살펴보겠습니다.

> **동영상 준비 중**

## 소개

이번 강의에서는 다음 내용을 다룹니다.

- RAG 소개: RAG가 무엇이며 AI에서 왜 사용하는지 (인공지능).

- 벡터 데이터베이스의 개념을 이해하고 애플리케이션용 데이터베이스를 만들기

- 애플리케이션에 RAG를 통합하는 실습 예제

## 학습 목표

이번 강의를 마치면 다음을 할 수 있습니다.

- 데이터 검색 및 처리에서 RAG가 중요한 이유를 설명합니다.

- RAG 애플리케이션을 설정하고 자체 데이터로 LLM의 근거를 마련합니다

- LLM 애플리케이션에 RAG와 벡터 데이터베이스를 효과적으로 통합합니다.

## 시나리오: 자체 데이터로 LLM 개선하기

이번 강의에서는 교육 스타트업에 자체 노트를 추가하여 챗봇이 다양한 주제에 관한 정보를 더 많이 제공할 수 있도록 하겠습니다. 학습자는 노트를 활용해 더 효과적으로 공부하고 다양한 주제를 이해하여 시험 복습을 쉽게 할 수 있습니다. 이 시나리오를 만들기 위해 다음을 사용합니다.

- `Azure OpenAI:` 챗봇을 만드는 데 사용할 LLM

- `AI for beginners' lesson on Neural Networks`: LLM의 근거로 사용할 데이터

- `Azure AI Search` 및 `Azure Cosmos DB:` 데이터를 저장하고 검색 인덱스를 만드는 벡터 데이터베이스

사용자는 노트에서 연습 퀴즈와 복습용 플래시카드를 만들고, 노트를 간결한 개요로 요약할 수 있습니다. 먼저 RAG가 무엇이고 어떻게 작동하는지 살펴보겠습니다.

## 검색 증강 생성 (RAG)

LLM 기반 챗봇은 사용자 프롬프트를 처리하여 응답을 생성합니다. 대화형으로 설계되어 다양한 주제에 대해 사용자와 소통합니다. 그러나 응답은 제공된 맥락과 기반 학습 데이터에 한정됩니다. 예를 들어 GPT-4의 지식 기준일은 2021년 9월이므로 그 이후에 발생한 사건은 알지 못합니다. 또한 LLM 학습에 사용되는 데이터에는 개인 노트나 회사 제품 매뉴얼과 같은 기밀 정보가 포함되지 않습니다.

### RAG의 (검색 증강 생성) 작동 방식

![RAG 작동 방식을 보여 주는 그림](../../../translated_images/ko/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

노트에서 퀴즈를 만드는 챗봇을 배포하려면 지식 베이스에 연결해야 합니다. 이럴 때 RAG가 도움이 됩니다. RAG의 작동 방식은 다음과 같습니다.

- **지식 베이스:** 검색하기 전에 문서를 수집하고 전처리해야 합니다. 일반적으로 대형 문서를 더 작은 청크로 나누고, 텍스트를 임베딩으로 변환한 다음 데이터베이스에 저장합니다.

- **사용자 쿼리:** 사용자가 질문합니다

- **검색:** 사용자가 질문하면 임베딩 모델이 지식 베이스에서 관련 정보를 검색하여 맥락을 보충하고, 이를 프롬프트에 포함합니다.

- **증강 생성:** LLM은 검색된 데이터를 바탕으로 응답을 보완합니다. 따라서 응답은 사전 학습 데이터뿐 아니라 추가된 맥락에서 얻은 관련 정보도 바탕으로 생성됩니다. 검색된 데이터는 LLM의 응답을 보강하는 데 사용됩니다. 그런 다음 LLM은 사용자의 질문에 답합니다.

![RAG 아키텍처를 보여 주는 다이어그램](../../../translated_images/ko/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG는 검색기와 생성기를 결합합니다. 쿼리를 벡터로 변환하고 문서 인덱스와 대조해 관련 텍스트 청크를 찾은 다음, 해당 청크를 LLM에 맥락으로 전달하여 응답을 생성합니다. 검색기와 생성기는 서로 다른 모델을 사용할 수 있으며, RAG에 인코더-디코더 트랜스포머가 반드시 필요한 것은 아닙니다.

제안된 논문에 따르면 RAG 구현에는 다음 두 가지 접근 방식이 있습니다. [지식 집약적 NLP를 위한 검색 증강 생성 (자연어 처리 소프트웨어) 작업](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) 은 다음과 같습니다.

- **_RAG-Sequence_** 검색된 문서를 사용하여 사용자 쿼리에 가장 적합한 답변을 예측

- **RAG-Token** 문서를 사용해 다음 토큰을 생성한 다음, 문서를 검색하여 사용자 쿼리에 답변

### RAG를 사용하는 이유 

- **풍부한 정보:** 텍스트 응답을 최신 상태로 유지합니다. 따라서 내부 지식 베이스에 접근하여 도메인별 작업의 성능을 향상합니다.

- 다음을 활용해 환각을 줄입니다. **검증 가능한 데이터** 를 지식 베이스에서 가져와 사용자 쿼리에 맥락을 제공합니다.

- 비용 효율적 <strong>입니다</strong> LLM을 미세 조정하는 것보다 비용이 적게 들기 때문입니다.

## 지식 베이스 만들기

애플리케이션은 자체 데이터를 기반으로 합니다. 즉, AI for Beginners 교육과정의 신경망 강의 자료를 사용합니다.

### 벡터 데이터베이스

기존 데이터베이스와 달리 벡터 데이터베이스는 임베딩된 벡터를 저장, 관리 및 검색하도록 설계된 특수 데이터베이스입니다. 문서의 숫자 표현을 저장합니다. 데이터를 숫자 임베딩으로 변환하면 AI 시스템이 데이터를 더 쉽게 이해하고 처리할 수 있습니다.

LLM에는 입력 토큰 수 제한이 있으므로 임베딩하기 전에 문서를 청크로 나눕니다. 사용자가 질문하면 쿼리와 가장 유사한 임베딩을 통해 관련 텍스트 청크를 찾아 프롬프트와 함께 반환합니다. 청크 분할은 LLM에 전달되는 토큰 수를 줄여 비용을 절감할 수도 있습니다.

널리 사용되는 벡터 데이터베이스로는 Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant 및 DeepLake 등이 있습니다. 다음 명령을 사용하면 Azure CLI로 Azure Cosmos DB 모델을 만들 수 있습니다.

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 텍스트에서 임베딩으로

데이터를 저장하기 전에 벡터 임베딩으로 변환해야 합니다. 대형 문서나 긴 텍스트를 다루는 경우 예상되는 쿼리를 기준으로 청크를 나눌 수 있습니다. 청크는 문장 단위나 문단 단위로 나눌 수 있습니다. 청크의 의미는 주변 단어에서 도출되므로, 문서 제목을 추가하거나 청크 앞뒤에 텍스트를 포함하는 등 맥락을 더할 수 있습니다. 데이터는 다음과 같이 청크로 나눌 수 있습니다.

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

청크로 나눈 다음 여러 임베딩 모델을 사용해 텍스트를 임베딩할 수 있습니다. 사용할 수 있는 모델로는 word2vec, OpenAI의 ada-002, Azure Computer Vision 등이 있습니다. 사용할 모델은 사용 언어, 인코딩할 콘텐츠 유형 (텍스트/이미지/오디오)그리고 인코딩 가능한 입력 크기와 임베딩 출력 길이에 따라 달라집니다.

OpenAI의 `text-embedding-ada-002` 모델을 사용해 임베딩한 텍스트의 예는 다음과 같습니다.
![cat이라는 단어의 임베딩](../../../translated_images/ko/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## 검색 및 벡터 검색

사용자가 질문하면 검색기가 쿼리 인코더를 사용해 이를 벡터로 변환한 다음, 문서 검색 인덱스에서 입력과 관련된 벡터를 찾습니다. 검색이 끝나면 입력 벡터와 문서 벡터를 텍스트로 변환하여 LLM에 전달합니다.

### 검색

검색은 시스템이 검색 조건에 부합하는 문서를 인덱스에서 빠르게 찾으려 할 때 이루어집니다. 검색기의 목표는 맥락을 제공하고 자체 데이터를 바탕으로 LLM의 근거를 마련하는 데 사용할 문서를 찾는 것입니다.

데이터베이스에서 검색을 수행하는 방법은 여러 가지가 있습니다.

- **키워드 검색** - 텍스트 검색에 사용

- **벡터 검색** - 임베딩 모델을 사용해 텍스트 문서를 벡터 표현으로 변환하여 **의미 검색** 을 수행합니다. 단어의 의미를 활용해 사용자 질문과 벡터 표현이 가장 가까운 문서를 조회합니다.

- **하이브리드 검색** - 키워드 검색과 벡터 검색을 결합한 방식

데이터베이스에 쿼리와 유사한 응답이 없으면 검색에 문제가 생길 수 있습니다. 이 경우 시스템은 찾을 수 있는 가장 적합한 정보를 반환합니다. 관련성의 최대 거리를 설정하거나 키워드 검색과 벡터 검색을 결합한 하이브리드 검색을 사용하는 등의 방법을 적용할 수 있습니다. 이번 강의에서는 벡터 검색과 키워드 검색을 결합한 하이브리드 검색을 사용합니다. 청크와 임베딩을 포함하는 열이 있는 데이터프레임에 데이터를 저장하겠습니다.

### 벡터 유사도

검색기는 지식 데이터베이스에서 서로 가까운 임베딩, 즉 최근접 이웃을 찾습니다. 이들은 유사한 텍스트를 나타냅니다. 이 시나리오에서는 사용자가 쿼리를 제출하면 먼저 이를 임베딩한 다음 유사한 임베딩과 대조합니다. 벡터 유사도를 비교할 때 가장 흔히 사용하는 측정 방법은 두 벡터 사이의 각도를 기반으로 하는 코사인 유사도입니다.

유사도를 측정하는 다른 지표로는 벡터 끝점 사이의 직선 거리인 유클리드 거리와 두 벡터의 대응 요소 곱의 합을 측정하는 내적이 있습니다.

### 검색 인덱스

검색을 수행하기 전에 지식 베이스의 검색 인덱스를 만들어야 합니다. 인덱스는 임베딩을 저장하므로 대규모 데이터베이스에서도 가장 유사한 청크를 빠르게 검색할 수 있습니다. 다음을 사용해 로컬에서 인덱스를 만들 수 있습니다.

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### 재순위 지정

데이터베이스를 조회한 후 결과를 관련성이 높은 순으로 정렬해야 할 수 있습니다. 재순위 지정 LLM은 머신 러닝을 사용해 검색 결과를 관련성이 높은 순으로 정렬하여 관련성을 높입니다. Azure AI Search를 사용하면 시맨틱 재순위 지정기를 통해 재순위 지정이 자동으로 수행됩니다. 최근접 이웃을 사용한 재순위 지정의 작동 예는 다음과 같습니다.

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### 선택 연습: 근거가 되는 구절이 없는 질문 거부하기

위 인덱스는 기본 유클리드 거리를 사용합니다. **거리가 짧을수록 좋습니다**. `kneighbors` 질문에 답하는 구절이 없더라도 가장 가까운 구절을 반환합니다. 구절을 사용하기 전에 최대 거리를 설정해 보세요.

1. 강의 자료로 답할 수 있는 질문(예: "퍼셉트론은 어떤 종류의 분류를 수행하나요?", "어떤 신경망 프레임워크를 다루나요?")과 근거가 없는 질문(예: "일본의 수도는 어디인가요?", "사워도우 빵은 어떻게 굽나요?")을 여러 개 포함하는 레이블이 지정된 보정 데이터 세트를 만드세요. 출처 구절을 확인하여 레이블이 올바른지 검증합니다.
2. 각 질문을 다음을 사용해 임베딩하세요: `create_embeddings`, 쿼리 `nbrs.kneighbors([query_vector])`, 가장 가까운 거리 기록 (`distances[0][0]`) 과 레이블을 함께 저장합니다. 거리를 비교해 레이블이 지정된 예시에서 최대 거리를 선택하세요. 서로 겹치는 부분이 있을 수 있으므로, 근거가 있는 질문이 거부되는 경우와 근거가 없는 질문이 허용되는 경우를 모두 고려하세요.
3. 보정에 사용하지 않은 별도의 근거 있는 질문과 근거 없는 질문으로 선택한 최대 거리를 테스트하세요. 검색된 구절을 확인하고 결과를 레이블과 비교합니다. 결과가 좋지 않으면 보정 데이터 세트를 다시 검토하고 새로운 보류 질문으로 재평가하세요.
4. 아래 챗봇을 확장하여 반환된 거리와 인덱스를 짝지은 다음, 거리가 다음 조건을 만족하는 청크만 포함하세요. **작거나 같은** 최대 거리를 설정합니다. 조건을 만족하는 청크가 없다면 모델을 호출하기 전에 "제공된 문서에는 이 질문에 답할 충분한 근거가 없습니다."와 같은 메시지를 반환합니다. 그렇지 않으면 조건을 만족하는 청크만 맥락으로 사용합니다.

거리는 휴리스틱일 뿐, 구절이 질문에 답한다는 증거는 아닙니다. 말뭉치나 임베딩이 바뀌면 최대 거리를 다시 보정하세요. 다른 거리 또는 유사도 지표에서 사용한 임계값을 그대로 적용하지 마세요.

## 모두 종합하기

마지막 단계는 자체 데이터를 근거로 응답할 수 있도록 LLM을 추가하는 것입니다. 다음과 같이 구현할 수 있습니다.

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
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## 애플리케이션 평가

### 평가 지표

- 제공된 응답이 자연스럽고 유창하며 사람다운 표현인지 평가

- 데이터의 근거성: 응답이 제공된 문서에 근거하는지 평가

- 관련성: 응답이 질문에 부합하고 관련이 있는지 평가

- 유창성: 응답의 문법이 올바르고 자연스러운지 평가

## RAG 사용 사례 (검색 증강 생성) 및 벡터 데이터베이스

RAG를 통해 애플리케이션을 개선할 수 있는 사용 사례는 다양합니다.

- 질의응답: 회사 데이터를 챗봇에 연결하여 직원들이 질문하는 데 활용할 수 있습니다.

- 추천 시스템: 영화나 레스토랑 등을 예로 들어 가장 유사한 값을 찾아 짝지어 주는 시스템을 만들 수 있습니다.

- 챗봇 서비스: 채팅 기록을 저장하고 사용자 데이터를 바탕으로 대화를 개인화할 수 있습니다.

- 벡터 임베딩을 기반으로 이미지를 검색할 수 있으며, 이미지 인식 및 이상 탐지에 유용합니다.

## 요약

이번 강의에서는 애플리케이션에 데이터를 추가하는 단계부터 쿼리를 처리하고 응답을 생성하는 단계까지 RAG의 기본 사항을 다루었습니다. Semantic Kernel 및 LangChain과 같은 프레임워크는 검색 파이프라인을 구성하는 데 도움이 됩니다. 애플리케이션에 정보를 검색하거나 다른 도구를 호출할 시점을 선택하는 에이전트가 필요하다면 다음 강의로 이어서 진행하세요. [17강: AI 에이전트 만들기](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). 이 강의에서는 Microsoft Agent Framework와 Microsoft Foundry를 사용합니다.

## 과제

검색 증강 생성에 대한 학습을 이어가려면 (RAG) 다음과 같은 작업을 해 볼 수 있습니다.

- 원하는 프레임워크를 사용해 애플리케이션의 프런트엔드를 만드세요.

- LangChain 또는 Semantic Kernel 프레임워크를 활용해 애플리케이션을 다시 만들어 보세요.

강의를 완료하신 것을 축하합니다 👏.

## 배움은 여기서 끝나지 않습니다. 여정을 계속 이어가세요

이번 강의를 마친 후 다음 자료를 확인해 보세요. [생성형 AI 학습 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 생성형 AI 지식을 계속 확장해 보세요!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->