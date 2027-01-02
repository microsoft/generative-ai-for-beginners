# Mistral 모델로 빌드하기 

## 소개 

이 강의에서 다룰 내용: 
- 다양한 Mistral 모델 살펴보기 
- 각 모델의 사용 사례와 시나리오 이해하기 
- 각 모델의 고유한 기능을 보여 주는 코드 샘플 살펴보기 

## Mistral 모델 

이 강의에서는 서로 다른 Mistral 모델 3가지를 살펴봅니다: 
**Mistral Large**, **Mistral Small** 및 **Mistral Nemo**. 

아래의 호스팅된 Mistral 연습을 6개월 검토 기간 내내 사용할 수 있으려면 수명 주기 업데이트가 필요합니다. 2026년 12월 11일 기준 확인 결과, **2026년 12월 11일**, `Mistral-Large-3` 은(는) 미리 보기 상태이며 공개된 사용 중단 날짜가 없고, `mistral-small-2503` 은(는) 이미 사용 중단되었으며 다음 날짜에 서비스가 종료됩니다: **2027년 2월 15일**. 배포하기 전에 [공급자 수명 주기 검토](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) 를 참조하세요.

호환되는 Mistral 대체 모델이 검증될 때까지 생성 모델 선택은 변경되지 않습니다. 권장되는 Small 대체 모델인 `mistralai-mistral-small-4-119b-2603`,은(는) 관리형 컴퓨팅을 사용합니다. 이 [관리형 컴퓨팅 가이드](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) 에는 동일한 `/openai/v1/` 요청 형식이 나와 있지만, 요청에는 카탈로그 모델 ID가 아니라 **배포 이름**, 을(를) 사용해야 합니다. API 형식이 같다는 사실만으로 이 특정 모델의 샘플링 동작이나 다음 날짜까지의 지원이 확인되는 것은 아닙니다: **2027년 6월 11일**.

호스팅된 연습을 진행할 수 있게 하려면 유지 관리자가 승인된 Mistral 모델/버전과 런타임 템플릿, 관리형 컴퓨팅 가속기 할당량, 추론 예산, 해당 호스팅 경로의 수명 주기 근거를 확보해야 합니다. 관리형 컴퓨팅은 할당된 가속기 비용을 청구하며 현재 호스팅 서비스와는 콘텐츠 필터링 책임도 다릅니다. 기존 모델 이름을 작동시키기 위해서만 프로비저닝하지 마세요. `mistral-large-4-latest` 도 확인된 일정에서 미리 보기 상태이므로, 문서화된 6개월 대안이 아닙니다. 로컬 NeMo/Large 토크나이저 연습은 별개입니다. 호스팅 서비스가 종료되어도 다운로드한 토크나이저 파일이 종료되는 것은 아닙니다.

Foundry Local 카탈로그에는 `mistral-nemo-12b-instruct`이(가) 포함되어 있습니다. 2026년 12월 11일에
CPU 변형을 다운로드하고, `mistral-nemo-12b-instruct-generic-cpu:1` (약
7GB)인 것을 확인한 뒤 Foundry Local CLI 0.14.0 및 런타임 패키지 2.4.1로 테스트했습니다. 짧은 프롬프트에 답했고 문구를 스페인어로 번역했습니다. 모델에 함수 도구를
제공한 요청은 서버 오류로 실패했으므로, 해당 릴리스의 이 변형에서 로컬 도구 호출에 의존하지 마세요. 이러한 짧은 점검으로는
Large와
Small의 비교 또는 전체 검색 증강 연습을 검증할 수 없습니다. 이
Large와/Small 비교 또는 전체 검색 증강 연습을 검증할 수 없습니다. 이
[로컬 호환성 매트릭스](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
에는 이러한 기능 및 수명 주기 제한이 별도로 정리되어 있습니다.

> **참고:** GitHub Models는 2026년 7월 말에 서비스가 종료되었으므로, 이 강의에서는 Microsoft Foundry Models를 사용합니다. AI 모델로 프로토타입을 만드는 데 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 를 사용하는 방법에 대한 자세한 내용은 다음과 같습니다. 


## Mistral Large 3
Mistral Large 3는 현재 Mistral의 주력 모델이며 엔터프라이즈용으로 설계되었습니다. Microsoft Foundry에서는 모델 ID `Mistral-Large-3`.

> **참고:** 이전 버전의 이 강의에서는 Mistral Large 2를 사용했습니다 (`Mistral-large-2407`). 해당 모델과 후속 모델은 `Mistral-large-2411` Microsoft Foundry에서 서비스가 종료되어 이제 샘플에서 Mistral Large 3를 사용합니다.

이전 Mistral Large 버전과 비교했을 때 이 모델은 다음과 같은 기능을 제공합니다:
-  더 큰 컨텍스트 창 - 최대 256k 토큰
-  희소 혼합 전문가(Mixture-of-Experts)를 사용하며 Apache 2.0 라이선스에 따라 공개된 가중치 (MoE) 아키텍처
-  뛰어난 다국어 성능 - 지원 언어: 영어, 프랑스어, 독일어, 스페인어, 이탈리아어, 포르투갈어, 네덜란드어, 러시아어, 중국어, 일본어, 한국어, 아랍어 및 힌디어.

이러한 기능을 바탕으로 Mistral Large는 다음 작업에 특히 적합합니다: 
- *검색 증강 생성 (RAG)* - 더 큰 컨텍스트 창을 제공하기 때문입니다
- *함수 호출* - 이 모델은 외부 도구 및 API와 통합할 수 있는 네이티브 함수 호출 기능을 제공합니다. 이러한 호출은 병렬로 또는 순차적으로 하나씩 실행할 수 있습니다. 
- *코드 생성* - 이 모델은 Python, Java, TypeScript 및 C++ 코드 생성에 뛰어납니다. 

### Mistral Large 3를 사용한 RAG 예제 

이 예제에서는 Mistral Large 3를 사용해 텍스트 문서에 RAG 패턴을 적용합니다. 질문은 한국어로 작성되어 있으며, 대학에 진학하기 전 저자의 활동에 대해 묻습니다. 

이 예제에서는 `text-embedding-3-small` (Azure 버전 `1`) 을 사용해 문서와 질문 모두의 임베딩을 생성합니다. 여기서 <strong>임베딩</strong> 은 텍스트의 의미를 나타내는 숫자 목록입니다. FAISS는 이 목록에서 유사한 구절을 검색합니다. 이 과정에서는 수명이 종료되는 호스팅 Cohere `embed-v-4-0` 서비스를 대체합니다 **2027년 6월 1일**, 에 종료되며, Mistral 생성 연습은 변경되지 않습니다.

동일한 Foundry 리소스에 임베딩 모델을 배포하고 `AZURE_INFERENCE_EMBEDDINGS_MODEL` 을(를) 배포 이름으로 설정합니다. 검색 셀 전체를 다시 실행해 <strong>모든</strong> 문서 및 쿼리 벡터를 다시 생성하고 인덱스를 재구축하세요. 두 모델이 같은 개수의 값을 생성하더라도 해당 벡터를 서로 바꿔 사용할 수는 없습니다. 이 임베딩 변경으로 Mistral 생성의 수명 주기 장애 요인이 해결되는 것은 아닙니다.

샘플에서는 Microsoft Foundry Models를 `openai` Python 패키지 (`pip install openai`) 와 Foundry 리소스의 OpenAI 호환 `/openai/v1/` 엔드포인트를 통해 호출합니다. 

Mistral 모델에 전송되는 프롬프트에는 질문과 질문과 유사한 검색 결과 청크가 모두 포함됩니다. 그러면 모델이 자연어로 답변을 제공합니다. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small은 프리미엄/엔터프라이즈 범주에 속하는 또 다른 Mistral 계열 모델입니다. 이름에서 알 수 있듯이 이 모델은 소형 언어 모델 (SLM)입니다. Mistral Small을 사용하면 다음과 같은 이점이 있습니다: 
- Mistral Large 및 NeMo와 같은 Mistral LLM에 비해 비용 절감 - 가격 80% 인하
- 낮은 지연 시간 - Mistral LLM보다 빠른 응답
- 유연성 - 필요한 리소스에 대한 제약이 적어 여러 환경에 배포할 수 있습니다. 


Mistral Small은 다음 작업에 적합합니다: 
- 요약, 감정 분석 및 번역과 같은 텍스트 기반 작업 
- 비용 효율성 덕분에 요청이 자주 발생하는 애플리케이션 
- 검토 및 코드 제안과 같이 지연 시간이 짧아야 하는 코드 작업 

> **수명 주기 장애 요인:** `mistral-small-2503` 은(는) 다음 날짜에 사용 중단되었습니다: **2026년 10월 9일** 에 서비스가 종료됩니다: **2027년 2월 15일**. 이 연습을 위해 새 배포를 시작하지 마세요. 다음을 확인하세요: [Foundry 모델 서비스 종료 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); 대체 모델은 이 비교에서 다루는 Mistral의 목적을 충족하고 검증된 API 계약이 있어야 합니다.

## Mistral Small과 Mistral Large 비교 

Mistral Small과 Large의 지연 시간 차이를 확인하려면 아래 셀을 실행하세요. 

응답 시간은 3~5초 차이가 날 것입니다. 동일한 프롬프트에서 응답 길이와 스타일도 확인하세요.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo는 Apache 2.0 라이선스에 따라 공개된 오픈 모델입니다. 

Mistral의 이전 오픈 소스 LLM인 Mistral 7B를 개선한 모델로 여겨집니다. 

NeMo 모델의 다른 기능은 다음과 같습니다: 

- *더 효율적인 토큰화:* 이 모델은 더 널리 사용되는 tiktoken 대신 Tekken 토크나이저를 사용합니다. 이를 통해 더 많은 언어와 코드에서 성능을 개선할 수 있습니다. 

- *파인튜닝:* 기본 모델은 파인튜닝에 사용할 수 있습니다. 따라서 파인튜닝이 필요한 사용 사례에 더 유연하게 대응할 수 있습니다. 

- *함수 호출:* Mistral은 NeMo를 함수 호출에 맞게 학습시켰습니다. 즉, 모델이 코드에 도구 실행을 요청할 수 있습니다. 런타임도 도구 호출을 지원해야 합니다. 이번 검토에서 Foundry Local은 NeMo CPU 변형에 대한 함수 도구 요청을 거부했으므로, 먼저 자체 설정을 테스트하세요.


### 토크나이저 비교 

이 샘플에서는 Mistral NeMo의 토큰화 방식을 Mistral Large와 비교해 살펴봅니다. 

두 샘플 모두 동일한 프롬프트를 사용합니다. Mistral NeMo에 도입된 Tekken 토크나이저는 이전 Mistral Large 버전에서 사용한 구형 SentencePiece 토크나이저보다 적은 토큰을 사용합니다. 이제 Mistral Large 3도 Tekken을 사용하므로 두 샘플에서 동일한 토큰 수가 반환되어야 합니다. 

> **참고:** Mistral NeMo는 더 이상 Microsoft Foundry 모델 카탈로그에서 제공되지 않습니다. 아래 토크나이저 샘플은 로컬에서 실행되며, `mistral-common` 패키지는 Hugging Face에서 각 모델의 토크나이저 파일을 다운로드하므로 모델 배포나 API 키가 필요하지 않습니다.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## 배움은 여기서 끝나지 않습니다. 계속 여정을 이어 가세요

이 강의를 마친 후 다음을 살펴보세요: [생성형 AI 학습 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 에서 생성형 AI 지식을 계속 넓혀 보세요!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->