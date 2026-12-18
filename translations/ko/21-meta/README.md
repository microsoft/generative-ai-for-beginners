# Meta 제품군 모델로 빌드하기 

## 소개 

이 강의에서는 다음 내용을 다룹니다. 

- Llama 3.1 및 Llama 3.2라는 두 가지 주요 Meta 제품군 모델과 코드 예제에서 사용되는 현재 이용 가능한 대안을 살펴봅니다 (Llama 3.3 및 Llama 4) 
- 각 모델의 사용 사례와 시나리오 이해하기 
- 각 모델의 고유한 기능을 보여 주는 코드 예제 


## Meta 제품군 모델 

이 강의에서는 Meta 제품군, 즉 “Llama Herd”의 모델 두 가지인 Llama 3.1과 Llama 3.2를 살펴봅니다. 기존 코드 예제에서는 호스팅된 Llama 3.3 및 Llama 4 모델을 사용하지만, 아래에 설명된 6개월 학습 기간 동안에는 계속 차단된 상태입니다.

이 모델은 다양한 변형으로 제공되며 다음에서 이용할 수 있습니다. [Microsoft Foundry Models 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **참고:** GitHub Models는 2026년 7월 말에 서비스가 종료되었습니다. 다음을 사용하여 AI 모델의 프로토타입을 만드는 방법에 대한 자세한 내용은 [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) 을 참조하세요.

> **수명 주기 차단 문제 (2026년 12월 11일 확인):** 호스팅된 `Llama-3.3-70B-Instruct` 및 `Llama-4-Scout-17B-16E-Instruct` 아래에서 사용하는 모델 제공 항목은 2027년 2월 3일에 서비스가 종료되며, **2027년 2월 3일**, 이는 **2027년 6월 11일** 기한보다 앞섭니다. 필요한 기간까지 지원되는 호환 가능한 Meta 대체 모델이 검증되지 않았으므로 생성 옵션은 변경하지 않았습니다. 자세한 내용은 [공급자 수명 주기 검토](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)를 참조하세요. 이로 인해 다운로드 가능한 Llama 가중치가 서비스 종료되는 것은 아니며, 다른 게시자의 모델이 이 Meta 강의에 동등한 대체 모델이라는 뜻도 아닙니다.

호스팅 실습을 차단 해제하려면 관리자가 문서화된 수명 주기를 갖춘 동일 게시자의 호스팅 경로를 선택해야 합니다. 승인된 관리형 컴퓨팅 배포 또는 별도로 지원되는 로컬 런타임이 이에 해당합니다. 코드를 변경하기 전에 Llama 라이선스, 가속기 또는 로컬 하드웨어 요구 사항, 비용, 그리고 아래에서 사용하는 도구 호출 및 이미지 입력 동작을 확인하세요. 확인된 일정에는 이 호스팅 모델 제공 항목의 대체 모델이 없습니다. 다른 게시자의 모델로 전환하거나 가중치를 다운로드하면 호스팅 실습이 계속 작동한다고 가정하지 마세요.

Meta/Llama 항목은 이
검토를 위해 확인한 Foundry Local 카탈로그에서 반환되지 않았습니다. Foundry Local 대체 항목이나 작동하는 로컬 도구/및 비전 실습 환경이 있다고 주장하지 않습니다.
다음을 참조하세요: [로컬 호환성 매트릭스](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

모델 변형 (이 강의에서 원래 다룬 모델): 
- Llama 3.1 - 70B Instruct (서비스 종료) 
- Llama 3.1 - 405B Instruct (서비스 종료) 
- Llama 3.2 - 11B Vision Instruct (서비스 종료) 
- Llama 3.2 - 90B Vision Instruct (서비스 종료) 

코드 예제에서 사용하는 현재 이용 가능한 대안: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*참고: 위에서 설명한 Llama 3 변형은 역사적 맥락을 위해 남겨 둔 것으로, Microsoft Foundry Models에서 더 이상 이용할 수 없습니다..*

## Llama 3.1 

4050억 개의 매개변수를 갖춘 Llama 3.1은 오픈 소스 LLM 범주에 속합니다. 

이 모델은 이전 버전인 Llama 3에서 다음과 같은 점이 개선되었습니다. 

- 더 큰 컨텍스트 창 - 128k 토큰 대 8k 토큰 
- 더 많은 최대 출력 토큰 - 4096 대 2048 
- 학습 토큰 증가에 따른 더 나은 다국어 지원 

이러한 개선을 통해 Llama 3.1은 다음을 포함하여 GenAI 애플리케이션을 구축할 때 더 복잡한 사용 사례를 처리할 수 있습니다. 
- 네이티브 함수 호출 - LLM 워크플로 외부의 외부 도구 및 함수를 호출하는 기능
- 더 나은 RAG 성능 - 더 큰 컨텍스트 창을 바탕으로 함 
- 합성 데이터 생성 - 미세 조정과 같은 작업에 효과적인 데이터를 만드는 기능 

### 네이티브 함수 호출 

Llama 3.1은 함수 또는 도구 호출을 더 효과적으로 수행하도록 미세 조정되었습니다. 또한 모델이 사용자 프롬프트를 바탕으로 사용이 필요하다고 판단할 수 있는 기본 제공 도구 두 가지가 있습니다. 다음과 같습니다. 

- **Brave Search** - 웹 검색을 수행하여 날씨와 같은 최신 정보를 얻는 데 사용할 수 있습니다. 
- **Wolfram Alpha** - 직접 함수를 작성하지 않고도 더 복잡한 수학 계산을 수행하는 데 사용할 수 있습니다. 

LLM이 호출할 수 있는 사용자 지정 도구를 직접 만들 수도 있습니다. 

아래 코드 예제에서는 다음을 수행합니다. 

- 사용 가능한 도구를 정의합니다 (brave_search, wolfram_alpha) 시스템 프롬프트에서. 
- 특정 도시의 날씨를 묻는 사용자 프롬프트를 보냅니다. 
- LLM은 다음과 같은 형태로 Brave Search 도구를 호출하는 응답을 반환합니다. `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*참고: 이 예제는 도구 호출만 수행합니다. 결과를 얻으려면 Brave API 페이지에서 무료 계정을 만들고 함수 자체를 정의해야 합니다.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

LLM임에도 Llama 3.1의 한계 중 하나는 멀티모달 기능이 없다는 점입니다. 즉, 이미지와 같은 다양한 유형의 입력을 프롬프트로 사용하고 응답을 제공할 수 없습니다. 이 기능은 Llama 3.2의 주요 특징 중 하나입니다. 그 밖의 특징은 다음과 같습니다. 

- 멀티모달 기능 - 텍스트 프롬프트와 이미지 프롬프트를 모두 평가할 수 있습니다. 
- 소형부터 중형까지 다양한 크기 (11B 및 90B) - 유연한 배포 옵션을 제공합니다. 
- 텍스트 전용 변형 (1B 및 3B) - 모델을 엣지 기기에 배포할 수 있으며 / 모바일 기기에서도 낮은 지연 시간을 제공합니다. 

멀티모달 지원은 오픈 소스 모델 세계에서 큰 진전을 의미합니다. 아래 코드 예제에서는 이미지와 텍스트 프롬프트를 모두 사용해 이미지를 분석합니다. Llama 3.2 90B Vision Instruct는 서비스가 종료되었으므로, 이 예제에서는 `Llama-4-Scout-17B-16E-Instruct`현재 이용 가능한 네이티브 멀티모달 대안을 사용합니다. 


### 멀티모달 지원 (Llama 3.2 개념; 예제에서는 `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## 여기서 학습을 멈추지 말고 계속 나아가세요

이 강의를 마친 후에는 다음을 살펴보세요. [생성형 AI 학습 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 에서 생성형 AI 지식을 계속 키워 보세요!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->