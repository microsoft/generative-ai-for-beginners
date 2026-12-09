# Mistral 모델로 빌드하기 

## 소개 

이 강의에서는 다음 내용을 다룹니다: 
- 다양한 Mistral 모델 살펴보기 
- 각 모델의 사용 사례와 시나리오 이해하기 
- 각 모델의 고유한 기능을 보여 주는 코드 샘플 살펴보기 

## Mistral 모델 

이 강의에서는 서로 다른 Mistral 모델 3가지를 살펴봅니다: 
**Mistral Large**, **Mistral Small** 및 **Mistral Nemo**. 

Mistral Large와 Mistral Small은 다음에서 사용할 수 있으며 [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) Azure 구독에 사용량 기반으로 요금이 청구됩니다. Mistral NeMo는 더 이상 Foundry에서 제공되지 않으므로, 이 강의에서는 API 호출 없이 로컬에서 실행되는 토크나이저만 사용합니다.

> **참고:** GitHub Models는 2026년 7월 말에 서비스가 종료되었으므로, 이 강의에서는 Microsoft Foundry Models를 사용합니다. AI 모델을 사용해 프로토타입을 만드는 방법에 대한 자세한 내용은 다음을 참조하세요. [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 을 사용해 AI 모델로 프로토타입을 만들어 보세요. 


## Mistral Large 3
Mistral Large 3는 현재 Mistral의 주력 모델이며 엔터프라이즈용으로 설계되었습니다. Microsoft Foundry에서 이 모델은 다음 모델 ID로 사용할 수 있습니다 `Mistral-Large-3`.

> **참고:** 이전 버전의 이 강의에서는 Mistral Large 2를 사용했습니다 (`Mistral-large-2407`). 해당 모델과 후속 모델은 `Mistral-large-2411` Microsoft Foundry에서 서비스가 종료되었으므로, 이제 샘플에서는 Mistral Large 3를 사용합니다.

이전 Mistral Large 버전과 비교해 이 모델은 다음과 같은 기능을 제공합니다:
-  더 큰 컨텍스트 창 - 최대 256k 토큰
-  희소 전문가 혼합(Mixture-of-Experts) 방식을 사용하는 Apache 2.0 라이선스의 오픈 웨이트 (MoE) 아키텍처
-  뛰어난 다국어 성능 - 지원 언어: 영어, 프랑스어, 독일어, 스페인어, 이탈리아어, 포르투갈어, 네덜란드어, 러시아어, 중국어, 일본어, 한국어, 아랍어, 힌디어.

이러한 기능을 바탕으로 Mistral Large는 다음 작업에 적합합니다: 
- *검색 증강 생성 (RAG)* - 더 큰 컨텍스트 창을 제공하기 때문입니다
- *함수 호출* - 이 모델은 외부 도구 및 API와 통합할 수 있는 네이티브 함수 호출 기능을 제공합니다. 이러한 호출은 병렬로 수행하거나 순차적으로 하나씩 수행할 수 있습니다. 
- *코드 생성* - 이 모델은 Python, Java, TypeScript 및 C++ 코드 생성에 뛰어납니다. 

### Mistral Large 3를 사용한 RAG 예제 

이 예제에서는 Mistral Large 3를 사용해 텍스트 문서에 RAG 패턴을 적용합니다. 질문은 한국어로 작성되었으며, 대학에 진학하기 전 저자가 어떤 활동을 했는지 묻습니다. 

Cohere Embed v4 모델을 사용해 (`embed-v-4-0`) 텍스트 문서와 질문을 임베딩으로 변환합니다. 이 샘플에서는 벡터 저장소로 faiss Python 패키지를 사용합니다. 

샘플에서는 다음을 사용해 Microsoft Foundry Models를 호출합니다: `openai` Python 패키지 (`pip install openai`) Foundry 리소스의 OpenAI 호환 `/openai/v1/` 엔드포인트를 통해 

Mistral 모델에 전달되는 프롬프트에는 질문과 질문과 유사한 검색된 청크가 모두 포함됩니다. 그런 다음 모델이 자연어로 답변을 제공합니다. 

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Mistral Small은 프리미어/엔터프라이즈 범주에 속하는 또 다른 Mistral 계열 모델입니다. 이름에서 알 수 있듯이 이 모델은 소형 언어 모델 (SLM)입니다. Mistral Small을 사용하면 다음과 같은 이점이 있습니다: 
- Mistral Large 및 NeMo와 같은 Mistral LLM에 비해 비용 절감 - 가격이 80% 낮음
- 낮은 지연 시간 - Mistral의 LLM보다 빠른 응답
- 유연성 - 필요한 리소스에 대한 제약이 적어 다양한 환경에 배포 가능 


Mistral Small은 다음 작업에 적합합니다: 
- 요약, 감정 분석, 번역과 같은 텍스트 기반 작업 
- 비용 효율성이 뛰어나 요청이 자주 발생하는 애플리케이션 
- 검토 및 코드 제안과 같이 지연 시간이 짧아야 하는 코드 작업 

> **참고:** 원래 `Mistral-small` 모델은 Microsoft Foundry에서 서비스가 종료되었습니다. 샘플에서는 `mistral-small-2503` (Mistral Small 3.1)을 사용합니다. 모델은 시간이 지나면 서비스가 종료되므로 [Foundry 모델 서비스 종료 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) 을 확인하고, 이 모델의 서비스가 종료된 경우 Foundry 카탈로그에서 제공되는 최신 Mistral Small을 사용하세요.

## Mistral Small과 Mistral Large 비교 

Mistral Small과 Large의 지연 시간 차이를 확인하려면 아래 셀을 실행하세요. 

응답 시간에서 3~5초 정도의 차이를 확인할 수 있습니다. 같은 프롬프트에 대한 응답 길이와 스타일도 살펴보세요.  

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

Mistral NeMo는 Apache 2.0 라이선스로 배포되는 오픈 모델입니다. 

이 모델은 Mistral의 이전 오픈 소스 LLM인 Mistral 7B를 개선한 모델로 여겨집니다. 

NeMo 모델의 다른 기능은 다음과 같습니다: 

- *더 효율적인 토큰화:* 이 모델은 널리 사용되는 tiktoken 대신 Tekken 토크나이저를 사용합니다. 이를 통해 더 많은 언어와 코드에서 성능을 높일 수 있습니다. 

- *파인튜닝:* 기본 모델을 파인튜닝할 수 있습니다. 따라서 파인튜닝이 필요한 사용 사례에 더욱 유연하게 활용할 수 있습니다. 

- *네이티브 함수 호출* - Mistral Large와 마찬가지로 이 모델도 함수 호출을 학습했습니다. 따라서 함수 호출을 지원하는 최초의 오픈 소스 모델 중 하나라는 점에서 독특합니다. 


### 토크나이저 비교 

이 샘플에서는 Mistral NeMo가 Mistral Large와 비교해 토큰화를 어떻게 처리하는지 살펴봅니다. 

두 샘플에는 같은 프롬프트를 사용합니다. Mistral NeMo에는 Tekken 토크나이저가 도입되어, 이전 Mistral Large 버전에서 사용하던 구형 SentencePiece 토크나이저보다 적은 토큰을 사용합니다. Mistral Large 3도 이제 Tekken을 사용하므로 두 샘플에서 같은 수의 토큰이 반환될 것입니다. 

> **참고:** Mistral NeMo는 더 이상 Microsoft Foundry 모델 카탈로그에서 제공되지 않습니다. 아래 토크나이저 샘플은 로컬에서 다음 패키지를 사용해 실행되며, `mistral-common` 이 패키지는 Hugging Face에서 각 모델의 토크나이저 파일을 다운로드하므로 모델 배포나 API 키가 필요하지 않습니다.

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

## 학습은 여기서 끝나지 않습니다. 계속해서 배워 보세요

이 강의를 마친 후에는 다음 자료를 확인해 보세요: [Generative AI Learning 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 생성형 AI 지식을 계속 쌓아 보세요!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->