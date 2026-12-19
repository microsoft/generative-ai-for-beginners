# 기능 호출과 통합하기

[![기능 호출과 통합하기](../../../translated_images/ko/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

이전 강의에서 지금까지 꽤 많은 내용을 배웠습니다. 하지만 더 개선할 수 있습니다. 응답을 후속 처리하기 쉽도록 응답 형식을 일관되게 만드는 방법 등 몇 가지 문제를 해결할 수 있습니다. 또한 애플리케이션을 더욱 풍부하게 만들기 위해 다른 소스의 데이터를 추가하고 싶을 수도 있습니다.

이 장에서는 위에서 언급한 문제를 해결하는 방법을 살펴봅니다.

## 소개

이 강의에서는 다음 내용을 다룹니다.

- 기능 호출이 무엇이며 어떤 경우에 사용하는지 설명합니다.
- Azure OpenAI를 사용하여 기능 호출을 만듭니다.
- 기능 호출을 애플리케이션에 통합하는 방법을 살펴봅니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- 기능 호출을 사용하는 목적을 설명합니다.
- Azure OpenAI Service를 사용하여 기능 호출을 설정합니다.
- 애플리케이션의 사용 사례에 효과적인 기능 호출을 설계합니다.

## 시나리오: 기능으로 챗봇 개선하기

이 강의에서는 교육 스타트업을 위한 기능을 구축하려고 합니다. 이 기능을 통해 사용자는 챗봇을 사용하여 기술 과정을 찾을 수 있습니다. 사용자의 기술 수준, 현재 역할, 관심 기술에 맞는 과정을 추천합니다.

이 시나리오를 완료하기 위해 다음을 조합하여 사용합니다.

- `Azure OpenAI` 사용자에게 채팅 경험을 제공하기 위해
- `Microsoft Learn Catalog API` 사용자의 요청을 바탕으로 사용자가 과정을 찾도록 돕기 위해
- `Function Calling` 사용자의 질문을 받아 API 요청을 수행하는 함수로 전달하기 위해

먼저 기능 호출을 사용하려는 이유부터 살펴보겠습니다.

## 기능 호출이 필요한 이유

기능 호출이 도입되기 전에는 LLM의 응답이 구조화되지 않았고 일관성도 없었습니다. 개발자는 각기 다른 응답 형식을 처리할 수 있도록 복잡한 유효성 검사 코드를 작성해야 했습니다. 또한 사용자는 "스톡홀름의 현재 날씨는 어때?"와 같은 질문에 답을 얻을 수 없었습니다. 모델이 학습된 데이터의 시점까지만 알고 있었기 때문입니다.

Azure OpenAI Service의 기능 호출은 다음과 같은 제한을 해결하는 기능입니다.

- **일관된 응답 형식**. 응답 형식을 더 잘 제어할 수 있다면, 응답을 다른 시스템에서 후속 처리하도록 더 쉽게 통합할 수 있습니다.
- **외부 데이터**. 채팅 맥락에서 애플리케이션의 다른 데이터 소스를 사용할 수 있습니다.

## 시나리오를 통해 문제 살펴보기

> 다음 시나리오를 실행해 보려면 [포함된 노트북](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) 을 사용하는 것이 좋습니다. 아래 시나리오를 읽기만 해도 됩니다. 여기서는 함수가 문제 해결에 어떻게 도움이 되는지 보여 주려고 합니다.

응답 형식 문제를 보여 주는 예를 살펴보겠습니다.

학생 데이터를 데이터베이스에 저장하여 학생에게 적합한 과정을 추천한다고 가정해 보겠습니다. 아래에는 포함된 데이터가 매우 유사한 학생 설명 두 가지가 있습니다.

1. Azure OpenAI 리소스에 연결합니다.

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   아래는 Azure OpenAI 연결을 구성하는 Python 코드입니다. v1 엔드포인트를 사용하므로 다음만 설정하면 됩니다. `api_key` 그리고 `base_url` (필요하지 않습니다 `api_version` 는 필수입니다).

1. 변수를 사용하여 학생 설명 두 개 만들기 `student_1_description` 그리고 `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   위의 학생 설명을 LLM에 보내 데이터를 분석하도록 하겠습니다. 이 데이터는 나중에 애플리케이션에서 사용하거나 API로 전송하거나 데이터베이스에 저장할 수 있습니다.

1. 관심 있는 정보를 LLM에 지시하는 동일한 프롬프트 두 개를 만들어 보겠습니다.

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   위 프롬프트는 LLM에 정보를 추출하고 응답을 JSON 형식으로 반환하도록 지시합니다.

1. 프롬프트와 Azure OpenAI 연결을 설정한 뒤, 이제 다음을 사용하여 LLM에 프롬프트를 보내겠습니다. `client.responses.create`프롬프트를 다음에 저장합니다. `input` 변수에 저장하고 역할을 다음과 같이 지정합니다. `user`이는 사용자가 챗봇에 메시지를 입력하는 상황을 흉내 내기 위한 것입니다.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

이제 두 요청을 모두 LLM에 보내고 다음과 같이 응답을 찾아 확인할 수 있습니다. `openai_response1.output_text`.

1. 마지막으로 다음을 호출하여 응답을 JSON 형식으로 변환할 수 있습니다. `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   응답 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   응답 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   프롬프트는 같고 설명도 비슷하지만, 다음 속성의 값 형식이 서로 다르게 지정된 것을 볼 수 있습니다. `Grades` 때로는 다음 형식으로 반환되기도 하고 `3.7` 또는 `3.7 GPA` 예를 들어 다음과 같은 형식으로 반환되기도 합니다.

   이러한 결과가 나타나는 이유는 LLM이 작성된 프롬프트 형태의 비구조화 데이터를 입력받고 비구조화된 데이터로 응답하기 때문입니다. 데이터를 저장하거나 사용할 때 예상할 수 있도록 구조화된 형식이 필요합니다.

그렇다면 형식 문제를 어떻게 해결할 수 있을까요? 기능 호출을 사용하면 구조화된 데이터를 받을 수 있습니다. 기능 호출을 사용할 때 LLM은 실제로 함수를 호출하거나 실행하지 않습니다. 대신 LLM이 응답할 때 따를 구조를 만듭니다. 그런 다음 구조화된 응답을 사용하여 애플리케이션에서 실행할 함수를 결정합니다.

![기능 흐름](../../../translated_images/ko/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

그런 다음 함수가 반환한 내용을 LLM에 다시 보낼 수 있습니다. 그러면 LLM은 자연어로 사용자의 질문에 답합니다.

## 기능 호출의 사용 사례

기능 호출은 다음과 같이 다양한 사용 사례에서 앱을 개선할 수 있습니다.

- **외부 도구 호출**. 챗봇은 사용자의 질문에 답하는 데 매우 유용합니다. 기능 호출을 사용하면 챗봇은 사용자의 메시지를 활용하여 특정 작업을 수행할 수 있습니다. 예를 들어 학생이 챗봇에 "이 과목에서 더 많은 도움이 필요하다고 강사님께 이메일을 보내 주세요"라고 요청할 수 있습니다. 그러면 다음을 호출하는 기능을 실행할 수 있습니다. `send_email(to: string, body: string)`

- **API 또는 데이터베이스 쿼리 만들기**. 사용자는 자연어로 정보를 찾을 수 있으며, 이 내용은 형식이 지정된 쿼리나 API 요청으로 변환됩니다. 예를 들어 교사가 "지난 과제를 완료한 학생은 누구인가요?"라고 요청하면 다음이라는 함수가 호출될 수 있습니다. `get_completed(student_name: string, assignment: int, current_status: string)`

- **구조화된 데이터 만들기**. 사용자는 텍스트나 CSV 블록을 제공하고 LLM을 사용하여 중요한 정보를 추출할 수 있습니다. 예를 들어 학생은 평화 협정에 관한 Wikipedia 문서를 AI 플래시 카드로 만들 수 있습니다. 이는 다음이라는 함수를 사용하여 수행할 수 있습니다. `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 첫 번째 기능 호출 만들기

기능 호출을 만드는 과정에는 다음 세 가지 주요 단계가 포함됩니다.

1. <strong>호출하기</strong> 함수 목록을 Responses API에 전달합니다 (도구) 와 사용자 메시지를 함께 전달합니다.
2. <strong>읽기</strong> 모델의 응답을 읽고 함수 또는 API 호출 실행 등의 작업을 수행합니다.
3. **다시 호출하기** 함수의 응답을 포함하여 Responses API를 다시 호출하고, 해당 정보를 사용해 사용자에게 응답을 생성합니다.

![LLM 흐름](../../../translated_images/ko/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1단계 - 메시지 만들기

첫 번째 단계는 사용자 메시지를 만드는 것입니다. 텍스트 입력값을 사용하여 동적으로 지정하거나 여기에 값을 직접 지정할 수 있습니다. Responses API를 처음 사용하는 경우 다음을 정의해야 합니다. `role` 그리고 다음을 정의해야 합니다. `content` 메시지의 내용입니다.

역할은 `role` 다음 중 하나일 수 있습니다. `system` (규칙을 설정하는), `assistant` (모델) 또는 `user` (최종 사용자입니다). 기능 호출에서는 이를 다음으로 지정합니다. `user` 그리고 예시 질문을 지정합니다.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

서로 다른 역할을 할당하면 LLM은 시스템이 말하는 내용인지 사용자가 말하는 내용인지 명확히 구분할 수 있습니다. 이를 통해 LLM이 이어서 대화할 수 있는 대화 기록을 구성할 수 있습니다.

### 2단계 - 함수 만들기

다음으로 함수와 해당 함수의 매개 변수를 정의합니다. 여기서는 다음이라는 함수 하나만 사용하지만 `search_courses` 함수를 여러 개 만들 수도 있습니다.

> <strong>중요</strong> : 함수는 LLM에 전달되는 시스템 메시지에 포함되며, 사용 가능한 토큰 수에도 반영됩니다.

아래에서는 함수를 항목 배열로 만듭니다. 각 항목은 다음 속성을 가진 평면형 Responses API 형식의 도구입니다. `type`, `name`, `description` 및 `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

아래에서 각 함수 인스턴스를 자세히 살펴보겠습니다.

- `name` 호출하려는 함수의 이름입니다.
- `description` 함수의 작동 방식에 대한 설명입니다. 이 설명은 구체적이고 명확하게 작성하는 것이 중요합니다.
- `parameters` 모델이 응답으로 생성하기를 원하는 값 및 형식의 목록입니다. 매개 변수 배열은 여러 항목으로 구성되며, 각 항목에는 다음 속성이 있습니다.
  1.  `type` 속성에 저장할 데이터 형식입니다.
  1.  `properties` 모델이 응답에 사용할 구체적인 값의 목록입니다.
      1. `name` 키는 모델이 형식이 지정된 응답에 사용할 속성의 이름입니다. 예를 들면 다음과 같습니다. `product`.
      1. `type` 이 속성의 데이터 형식입니다. 예를 들면 다음과 같습니다. `string`.
      1. `description` 특정 속성에 대한 설명입니다.

선택적 속성도 있습니다. `required` - 함수 호출을 완료하는 데 필요한 속성입니다.

### 3단계 - 함수 호출하기

함수를 정의한 후에는 이를 Responses API 호출에 포함해야 합니다. 요청에 다음을 추가하면 됩니다. `tools` 이 경우 `tools=functions`.

다음과 같이 설정하는 옵션도 있습니다. `tool_choice` 을 `auto`로 설정합니다. 이렇게 하면 직접 지정하는 대신 사용자 메시지를 바탕으로 LLM이 호출할 함수를 선택합니다.

다음은 호출하는 코드입니다. `client.responses.create`을 다음으로 설정하고 `tools=functions` 및 `tool_choice="auto"` 를 지정하여 LLM이 제공된 함수를 호출할 시점을 선택하도록 합니다.

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

이제 반환되는 응답에는 다음 항목이 포함됩니다. `function_call` 항목이 `response.output` 에 다음과 같이 표시됩니다.

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

여기에서 다음 함수가 호출된 것을 확인할 수 있습니다. `search_courses` 또한 어떤 인수가 전달되었는지는 JSON 응답의 다음 속성에 나열되어 있습니다. `arguments` 속성입니다.

LLM은 다음에 제공된 값에서 정보를 추출하면서 함수 인수에 맞는 데이터를 찾은 것으로 보입니다. `input` Responses API 호출의 매개 변수입니다. 아래에서 값을 다시 확인해 보겠습니다. `messages` 값:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

보시다시피, `student`, `Azure` 그리고 `beginner` 에서 추출되어 `messages` 함수의 입력값으로 설정되었습니다. 이처럼 함수를 사용하면 프롬프트에서 정보를 추출할 수 있을 뿐만 아니라, LLM에 구조를 제공하고 재사용 가능한 기능을 만들 수 있습니다.

다음으로 이 기능을 앱에서 사용하는 방법을 살펴보겠습니다.

## 기능 호출을 애플리케이션에 통합하기

LLM의 형식이 지정된 응답을 테스트한 후에는 이를 애플리케이션에 통합할 수 있습니다.

### 흐름 관리

이를 애플리케이션에 통합하려면 다음 단계를 따르겠습니다.

1. 먼저 OpenAI 서비스에 호출을 보내고 응답에서 기능 호출 항목을 추출합니다. `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 이제 Microsoft Learn API를 호출하여 과정 목록을 가져오는 함수를 정의하겠습니다.

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   이제 다음에 도입한 함수 이름에 대응하는 실제 Python 함수를 만드는 점에 유의하세요. `functions` 변수입니다. 필요한 데이터를 가져오기 위해 실제 외부 API도 호출합니다. 이 경우 Microsoft Learn API에서 교육 모듈을 검색합니다.

좋습니다. 이제 `functions` 변수와 그에 대응하는 Python 함수를 만들었습니다. Python 함수가 호출되도록 두 항목의 연결 방법을 LLM에 어떻게 알릴 수 있을까요?

1. Python 함수를 호출해야 하는지 확인하려면 LLM 응답을 살펴보고 다음이 있는지 확인해야 합니다. `function_call` 항목이 있으면 지정된 함수를 호출합니다. 아래와 같이 앞서 언급한 확인을 수행할 수 있습니다.

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   이 세 줄은 함수 이름과 인수를 추출하고 함수를 호출합니다.

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   아래는 코드를 실행한 결과입니다.

   <strong>출력</strong>

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. 이제 업데이트된 메시지인 `messages` 를 LLM에 보내 API JSON 형식의 응답이 아닌 자연어 응답을 받겠습니다.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   <strong>출력</strong>

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## 과제

Azure OpenAI 함수 호출에 대해 계속 학습하려면 다음을 만들어 볼 수 있습니다:

- 학습자가 더 많은 강좌를 찾는 데 도움이 될 수 있는 함수의 추가 매개변수
- 모국어와 같은 학습자 정보를 더 많이 받는 또 다른 함수 호출 만들기
- 함수 호출 및/또는 API 호출이 적절한 강좌를 반환하지 않을 때의 오류 처리 만들기

힌트: [Learn API 참조 문서](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) 페이지를 따라 이 데이터를 어디서 어떻게 확인할 수 있는지 살펴보세요.

## 잘하셨습니다! 여정을 계속하세요

이 강의를 완료한 후, 다음을 확인해 [생성형 AI 학습 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 생성형 AI 지식을 계속 쌓아 보세요!

12강으로 이동하여 [AI 애플리케이션을 위한 UX를 설계하는 방법을 살펴보세요](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->