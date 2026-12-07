# 함수 호출과 통합하기

[![함수 호출과 통합하기](../../../translated_images/ko/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

지금까지 이전 강의에서 많은 것을 배웠습니다. 하지만 더 개선할 수 있습니다. 예를 들어 응답 형식을 더 일관되게 만들어 후속 처리에서 응답을 쉽게 활용할 수 있습니다. 또한 다른 소스의 데이터를 추가해 애플리케이션을 더욱 풍부하게 만들 수도 있습니다.

이 장에서는 위에서 언급한 문제를 해결하고자 합니다.

## 소개

이 강의에서는 다음 내용을 다룹니다:

- 함수 호출이 무엇이며 어떤 용도로 사용되는지 설명합니다.
- Azure OpenAI를 사용해 함수 호출을 생성합니다.
- 함수 호출을 애플리케이션에 통합하는 방법을 알아봅니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- 함수 호출을 사용하는 목적을 설명합니다.
- Azure OpenAI Service를 사용해 함수 호출을 설정합니다.
- 애플리케이션의 사용 사례에 적합한 효과적인 함수 호출을 설계합니다.

## 시나리오: 함수로 챗봇 개선하기

이 강의에서는 교육 스타트업을 위해 사용자가 챗봇으로 기술 강좌를 찾을 수 있는 기능을 만들고자 합니다. 사용자의 숙련도, 현재 직무, 관심 기술에 맞는 강좌를 추천할 것입니다.

이 시나리오를 완성하기 위해 다음을 조합해 사용합니다:

- `Azure OpenAI` 사용자에게 채팅 경험을 제공합니다.
- `Microsoft Learn Catalog API` 사용자의 요청에 따라 강좌를 찾도록 돕습니다.
- `Function Calling` 사용자의 질의를 받아 API 요청을 수행하는 함수로 전달합니다.

시작하기에 앞서, 애초에 함수 호출을 사용하려는 이유부터 살펴보겠습니다:

## 함수 호출을 사용하는 이유

함수 호출이 도입되기 전에는 LLM의 응답이 비구조적이고 일관되지 않았습니다. 개발자는 다양한 응답을 모두 처리할 수 있도록 복잡한 검증 코드를 작성해야 했습니다. 사용자는 "현재 스톡홀름의 날씨는 어떤가요?"와 같은 질문에 답을 얻을 수 없었습니다. 모델이 학습 데이터가 수집된 시점의 정보로 제한되었기 때문입니다.

함수 호출은 다음과 같은 한계를 극복하기 위한 Azure OpenAI Service의 기능입니다:

- **일관된 응답 형식**. 응답 형식을 더 잘 제어하면 후속 처리에서 응답을 다른 시스템과 더 쉽게 통합할 수 있습니다.
- **외부 데이터**. 채팅 맥락에서 애플리케이션의 다른 소스에 있는 데이터를 사용할 수 있습니다.

## 시나리오로 문제 살펴보기

> 아래 시나리오를 실행하려면 다음을 사용하는 것이 좋습니다: [제공된 노트북](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) 함수가 해결하는 데 도움이 되는 문제를 설명하려는 것이므로 읽기만 해도 됩니다.

응답 형식 문제를 보여 주는 예제를 살펴보겠습니다:

학생에게 적합한 강좌를 추천하기 위해 학생 데이터베이스를 만들고 싶다고 가정해 보겠습니다. 아래에는 포함된 데이터가 매우 유사한 두 학생에 대한 설명이 있습니다.

1. Azure OpenAI 리소스에 연결을 만듭니다:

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

   아래는 Azure OpenAI 연결을 구성하는 Python 코드입니다. v1 엔드포인트를 사용하므로 다음 두 가지만 설정하면 됩니다: `api_key` 및 `base_url` (다음은 필요하지 않습니다: `api_version` 항목).

1. 변수를 사용해 두 학생에 대한 설명을 만듭니다: `student_1_description` 및 `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   위 학생 설명을 LLM에 보내 데이터를 파싱하려고 합니다. 이 데이터는 나중에 애플리케이션에서 사용하거나 API로 전송하거나 데이터베이스에 저장할 수 있습니다.

1. 관심 있는 정보가 무엇인지 LLM에 지시하는 동일한 프롬프트 두 개를 만들어 보겠습니다:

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

1. 프롬프트와 Azure OpenAI 연결을 설정한 후, 이제 다음을 사용해 프롬프트를 LLM에 보냅니다: `client.responses.create`. 프롬프트를 다음 변수에 저장하고 `input` 역할을 다음으로 지정합니다: `user`. 이는 사용자가 챗봇에 메시지를 작성하는 상황을 모방하기 위한 것입니다.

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

이제 두 요청을 모두 LLM에 보내고 다음과 같이 찾아서 받은 응답을 살펴볼 수 있습니다: `openai_response1.output_text`.

1. 마지막으로 다음을 호출해 응답을 JSON 형식으로 변환할 수 있습니다: `json.loads`:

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

   프롬프트가 같고 설명이 유사한데도 다음 속성의 값이 서로 다른 형식으로 표시됩니다: `Grades` 예를 들어 다음 형식으로 나올 때도 있고 `3.7` 다음 형식으로 나올 때도 있습니다: `3.7 GPA` 와 같은 형식입니다.

   이러한 결과는 LLM이 작성된 프롬프트 형태의 비구조적 데이터를 받아 역시 비구조적 데이터를 반환하기 때문에 발생합니다. 이 데이터를 저장하거나 사용할 때 어떤 결과가 나올지 알 수 있도록 구조화된 형식이 필요합니다.

그렇다면 형식 문제는 어떻게 해결할까요? 함수 호출을 사용하면 구조화된 데이터를 반환받도록 할 수 있습니다. 함수 호출을 사용할 때 LLM이 실제로 함수를 호출하거나 실행하지는 않습니다. 대신 LLM이 응답할 때 따를 구조를 만듭니다. 그런 다음 구조화된 응답을 이용해 애플리케이션에서 어떤 함수를 실행할지 결정합니다.

![함수 흐름](../../../translated_images/ko/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

그런 다음 함수에서 반환된 값을 LLM에 다시 전달할 수 있습니다. 그러면 LLM은 자연어로 사용자의 질의에 답변합니다.

## 함수 호출 사용 사례

함수 호출로 앱을 개선할 수 있는 다양한 사용 사례가 있습니다:

- **외부 도구 호출**. 챗봇은 사용자의 질문에 답하는 데 유용합니다. 함수 호출을 사용하면 챗봇이 사용자 메시지를 활용해 특정 작업을 수행할 수 있습니다. 예를 들어 학생이 챗봇에 "이 주제에 관해 추가 도움이 필요하다고 강사님께 이메일을 보내 줘"라고 요청할 수 있습니다. 이때 다음 함수를 호출할 수 있습니다: `send_email(to: string, body: string)`

- **API 또는 데이터베이스 쿼리 생성**. 사용자는 자연어로 정보를 찾을 수 있으며, 이 자연어는 형식화된 쿼리나 API 요청으로 변환됩니다. 예를 들어 교사가 "지난 과제를 완료한 학생은 누구인가요?"라고 요청하면 다음 이름의 함수를 호출할 수 있습니다: `get_completed(student_name: string, assignment: int, current_status: string)`

- **구조화된 데이터 생성**. 사용자는 텍스트나 CSV를 LLM에 전달해 중요한 정보를 추출할 수 있습니다. 예를 들어 학생이 평화 협정에 관한 Wikipedia 문서를 변환해 AI 플래시카드를 만들 수 있습니다. 이는 다음 이름의 함수를 사용해 수행할 수 있습니다: `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## 첫 번째 함수 호출 만들기

함수 호출을 만드는 과정은 세 가지 주요 단계로 구성됩니다:

1. <strong>호출</strong> 함수 목록 (도구) 과 사용자 메시지를 사용해 Responses API를 호출합니다.
2. <strong>읽기</strong> 모델의 응답을 읽고 함수 실행이나 API 호출과 같은 작업을 수행합니다.
3. <strong>수행</strong> 함수의 응답을 포함해 Responses API를 다시 호출하고, 해당 정보를 사용해 사용자에게 보낼 응답을 생성합니다.

![LLM 흐름](../../../translated_images/ko/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1단계 - 메시지 만들기

첫 번째 단계는 사용자 메시지를 만드는 것입니다. 텍스트 입력값을 받아 동적으로 할당하거나 여기에서 값을 직접 할당할 수 있습니다. Responses API를 처음 사용한다면 메시지의 다음 항목을 정의해야 합니다: `role` 그리고 `content` 항목입니다.

다음 항목은 `role` 다음 중 하나일 수 있습니다: `system` (규칙 생성), `assistant` (모델) 또는 `user` (최종 사용자). 함수 호출에서는 이를 다음 값으로 지정하고 `user` 예시 질문을 지정합니다.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

서로 다른 역할을 지정하면 시스템과 사용자 중 누가 말하는지 LLM에 명확히 전달되어, LLM이 활용할 수 있는 대화 기록을 구성하는 데 도움이 됩니다.

### 2단계 - 함수 만들기

다음으로 함수와 해당 함수의 매개변수를 정의합니다. 여기서는 다음 이름의 함수 하나만 사용하지만 `search_courses` 여러 함수를 만들 수도 있습니다.

> <strong>중요</strong> : 함수는 LLM에 전달되는 시스템 메시지에 포함되며 사용 가능한 토큰을 차지합니다.

아래에서는 함수를 항목 배열로 만듭니다. 각 항목은 평면적인 Responses API 형식의 도구이며 다음 속성을 가집니다: `type`, `name`, `description` 그리고 `parameters`:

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

아래에서 각 함수 인스턴스를 좀 더 자세히 설명하겠습니다:

- `name` - 호출하려는 함수의 이름입니다.
- `description` - 함수의 작동 방식에 대한 설명입니다. 여기서는 구체적이고 명확하게 작성하는 것이 중요합니다.
- `parameters` - 모델이 응답에서 생성할 값과 형식의 목록입니다. 매개변수 배열은 다음 속성을 가진 항목들로 구성됩니다:
  1.  `type` - 속성의 데이터 형식입니다.
  1.  `properties` - 모델이 응답에 사용할 구체적인 값의 목록입니다.
      1. `name` - 키는 모델이 형식화된 응답에서 사용할 속성의 이름입니다. 예를 들면 다음과 같습니다: `product`.
      1. `type` - 이 속성의 데이터 형식입니다. 예를 들면 다음과 같습니다: `string`.
      1. `description` - 특정 속성에 대한 설명입니다.

다음과 같은 선택적 속성도 있습니다: `required` - 함수 호출을 완료하는 데 필요한 필수 속성입니다.

### 3단계 - 함수 호출하기

함수를 정의한 후에는 Responses API 호출에 함수를 포함해야 합니다. 이를 위해 다음 항목을 추가합니다: `tools` 요청에 추가합니다. 이 경우 다음과 같습니다: `tools=functions`.

또한 다음 항목을 설정하는 옵션도 있습니다: `tool_choice` 다음 값으로 설정합니다: `auto`. 이렇게 하면 함수를 직접 지정하는 대신 사용자 메시지를 바탕으로 어떤 함수를 호출할지 LLM이 결정하도록 합니다.

아래 코드는 다음을 호출합니다: `client.responses.create`. 다음 항목을 설정하는 방식을 확인하세요: `tools=functions` 그리고 `tool_choice="auto"` 이렇게 하면 제공된 함수를 언제 호출할지 LLM이 선택할 수 있습니다:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

이제 반환되는 응답에는 다음 항목이 포함됩니다: `function_call` 다음 위치에 있으며 `response.output` 모습은 다음과 같습니다:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

여기서 다음 함수가 `search_courses` 어떤 인수로 호출되었는지 확인할 수 있습니다. 인수는 JSON 응답의 다음 속성에 나열되어 있습니다: `arguments` 속성입니다.

결과적으로 LLM은 Responses API 호출에서 다음 매개변수에 제공된 값으로부터 정보를 추출해 함수의 인수에 맞는 데이터를 찾아냈습니다: `input` 아래는 해당 값입니다: `messages` 값입니다:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

보시다시피 다음 항목들과 `student`, `Azure` 그리고 `beginner` 항목은 다음에서 추출되어 `messages` 함수의 입력으로 설정되었습니다. 이처럼 함수를 사용하면 프롬프트에서 정보를 추출할 수 있을 뿐 아니라 LLM에 구조를 제공하고 기능을 재사용할 수 있습니다.

다음으로 이를 앱에서 어떻게 사용할 수 있는지 살펴보겠습니다.

## 함수 호출을 애플리케이션에 통합하기

LLM의 형식화된 응답을 테스트했으므로 이제 이를 애플리케이션에 통합할 수 있습니다.

### 흐름 관리

이를 애플리케이션에 통합하기 위해 다음 단계를 수행해 보겠습니다:

1. 먼저 OpenAI 서비스를 호출하고 응답에서 함수 호출 항목을 추출합니다: `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. 이제 Microsoft Learn API를 호출해 강좌 목록을 가져오는 함수를 정의합니다:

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

   이제 다음 변수에 정의된 함수 이름에 대응하는 실제 Python 함수를 만드는 점에 주목하세요: `functions` 또한 필요한 데이터를 가져오기 위해 실제 외부 API를 호출합니다. 이 경우 학습 모듈을 검색하기 위해 Microsoft Learn API를 호출합니다.

이제 다음 변수들을 만들었습니다: `functions` 그리고 이에 대응하는 Python 함수도 만들었습니다. Python 함수가 호출되도록 이 둘을 어떻게 연결할지 LLM에 알려 주려면 어떻게 해야 할까요?

1. Python 함수를 호출해야 하는지 확인하려면 LLM 응답을 살펴보고 다음 항목이 `function_call` 포함되어 있는지 확인한 다음 지정된 함수를 호출해야 합니다. 아래는 이를 확인하는 방법입니다:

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

   이 세 줄은 함수 이름과 인수를 추출하고 함수를 호출합니다:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   아래는 코드를 실행한 결과입니다:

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

1. 이제 업데이트된 메시지인 다음 항목을 `messages` LLM에 보내 API의 JSON 형식 응답 대신 자연어 응답을 받습니다.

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

Azure OpenAI 함수 호출 학습을 계속하기 위해 다음을 만들 수 있습니다.

- 학습자가 더 많은 과정을 찾는 데 도움이 될 수 있는 함수 매개변수를 추가합니다.
- 학습자의 모국어와 같은 더 많은 정보를 가져오는 또 다른 함수 호출을 만듭니다.
- 함수 호출 및/또는 API 호출에서 적합한 과정이 반환되지 않는 경우 오류 처리를 만듭니다.

힌트: 이 데이터를 어디서 어떻게 이용할 수 있는지 알아보려면 [Learn API 참조 문서](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) 페이지를 확인하세요.

## 잘하셨습니다! 여정을 계속하세요

이 강의를 마친 후, 생성형 AI 지식을 계속 키우려면 [생성형 AI 학습 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)을 확인하세요!

12과로 이동하여 [AI 애플리케이션을 위한 UX 설계](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) 방법을 살펴보세요!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->