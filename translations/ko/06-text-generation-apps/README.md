# 텍스트 생성 애플리케이션 구축

[![텍스트 생성 애플리케이션 구축](../../../translated_images/ko/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(위 이미지를 클릭하면 이 강의의 동영상을 볼 수 있습니다)_

지금까지 이 교육 과정을 통해 프롬프트와 같은 핵심 개념과 '프롬프트 엔지니어링'이라는 분야까지 살펴봤습니다. ChatGPT, Office 365, Microsoft Power Platform 등 상호작용할 수 있는 여러 도구는 프롬프트를 사용해 작업을 수행할 수 있도록 지원합니다.

앱에 이러한 경험을 추가하려면 프롬프트, 완성 결과와 같은 개념을 이해하고 사용할 라이브러리를 선택해야 합니다. 바로 이 장에서 배울 내용입니다.

## 소개

이 장에서는 다음을 학습합니다.

- openai 라이브러리와 핵심 개념에 대해 알아봅니다.
- openai를 사용해 텍스트 생성 앱을 만듭니다.
- 프롬프트, 온도, 토큰과 같은 개념을 사용해 텍스트 생성 앱을 만드는 방법을 이해합니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- 텍스트 생성 앱이 무엇인지 설명합니다.
- openai를 사용해 텍스트 생성 앱을 만듭니다.
- 앱이 사용하는 토큰 수를 늘리거나 줄이고, 다양한 출력을 위해 온도를 변경하도록 구성합니다.

## 텍스트 생성 앱이란?

일반적으로 앱을 만들면 다음과 같은 인터페이스가 있습니다.

- 명령 기반. 콘솔 앱은 명령을 입력하면 작업을 수행하는 대표적인 앱입니다. 예를 들어, `git` 는 명령 기반 앱입니다.
- 사용자 인터페이스 (UI). 일부 앱에는 그래픽 사용자 인터페이스가 있습니다 (GUI) 여기서는 버튼을 클릭하고, 텍스트를 입력하고, 옵션을 선택하는 등의 작업을 할 수 있습니다.

### 콘솔 앱과 UI 앱의 한계

명령을 입력하는 명령 기반 앱과 비교해 보세요.

- <strong>제한적입니다</strong>. 아무 명령이나 입력할 수 있는 것이 아니라 앱에서 지원하는 명령만 입력할 수 있습니다.
- **특정 언어에 종속됨**. 일부 앱은 여러 언어를 지원하지만, 다른 언어 지원을 추가할 수 있더라도 기본적으로 특정 언어를 대상으로 만들어집니다.

### 텍스트 생성 앱의 장점

그렇다면 텍스트 생성 앱은 어떤 점이 다를까요?

텍스트 생성 앱에서는 명령 집합이나 특정 입력 언어에 제한되지 않아 더 유연하게 사용할 수 있습니다. 대신 자연어로 앱과 상호작용할 수 있습니다. 또 다른 장점은 방대한 정보 자료를 학습한 데이터 원본과 이미 상호작용하고 있다는 점입니다. 반면 기존 앱은 데이터베이스에 있는 내용으로 제한될 수 있습니다.

### 텍스트 생성 앱으로 무엇을 만들 수 있을까요?

만들 수 있는 것은 다양합니다. 예를 들면 다음과 같습니다.

- <strong>챗봇</strong>. 회사와 제품 등 여러 주제에 관한 질문에 답하는 챗봇이 적합할 수 있습니다.
- <strong>도우미</strong>. LLM은 텍스트 요약, 텍스트에서 인사이트 도출, 이력서와 같은 텍스트 작성 등에 탁월합니다.
- **코드 도우미**. 사용하는 언어 모델에 따라 코드 작성을 돕는 코드 도우미를 만들 수 있습니다. 예를 들어 GitHub Copilot과 같은 제품은 물론 ChatGPT를 사용해 코드 작성을 도울 수 있습니다.

## 어떻게 시작하면 될까요?

먼저 LLM과 통합할 방법을 찾아야 합니다. 일반적으로 다음 두 가지 접근 방식이 있습니다.

- API를 사용합니다. 여기서는 프롬프트를 포함한 웹 요청을 구성하고 생성된 텍스트를 응답으로 받습니다.
- 라이브러리를 사용합니다. 라이브러리는 API 호출을 캡슐화해 더 쉽게 사용할 수 있도록 도와줍니다.

Microsoft Foundry를 사용하는 경우 배포 전에 다음을 따르세요: [공급자 및 수명 주기 설정](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
다음은 [독립 실행형 Python 레시피 샘플](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
허용된 리소스 키 또는 다음을 지원합니다: [키 없는 Microsoft Entra ID 인증](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
이 인증 방식 전환은 이 스크립트에만 적용됩니다. 노트북과
TypeScript 예제는 문서에 설명된 키 기반 설정을 그대로 사용합니다.

## 라이브러리/SDK

LLM 작업에 널리 알려진 라이브러리로는 다음과 같은 것들이 있습니다:

- **openai**, 이 라이브러리를 사용하면 모델에 쉽게 연결하고 프롬프트를 보낼 수 있습니다.

그보다 더 높은 수준에서 작동하는 라이브러리로는 다음과 같은 것들이 있습니다:

- **Langchain**. Langchain은 널리 알려져 있으며 Python을 지원합니다.
- **Semantic Kernel**. Semantic Kernel은 C#, Python, Java를 지원하는 Microsoft의 라이브러리입니다.

## openai를 사용하는 첫 번째 앱

첫 번째 앱을 빌드하는 방법, 필요한 라이브러리와 작업량 등을 살펴보겠습니다.

### openai 설치

OpenAI 또는 Azure OpenAI와 상호 작용할 수 있는 라이브러리는 많습니다. C#, Python, JavaScript, Java 등 다양한 프로그래밍 언어도 사용할 수 있습니다. 여기서는 `openai` Python 라이브러리를 사용하기로 했으므로, `pip` 을 사용하여 설치합니다.

```bash
pip install openai
```

### 리소스 만들기

다음 단계를 수행해야 합니다:

- Azure에서 계정을 만듭니다 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI에 대한 액세스 권한을 얻습니다. 다음으로 이동하여 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) 액세스를 요청합니다.

  > [!NOTE]
  > 이 글을 작성하는 시점에는 Azure OpenAI에 대한 액세스를 신청해야 합니다.

- Python 설치 <https://www.python.org/>
- Azure OpenAI Service 리소스를 만들어야 합니다. 다음 가이드에서 방법을 확인하세요: [리소스 만들기](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API 키 및 엔드포인트 찾기

이제 `openai` 라이브러리에 사용할 API 키를 알려줘야 합니다. API 키를 찾으려면 Azure OpenAI 리소스의 "Keys and Endpoint" 섹션으로 이동하여 "Key 1" 값을 복사하세요.

![Azure Portal의 Keys and Endpoint 리소스 블레이드](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

이 정보를 복사했으므로 라이브러리에서 사용하도록 설정해 보겠습니다.

> [!NOTE]
> API 키를 코드와 분리하는 것이 좋습니다. 환경 변수를 사용하면 됩니다.
>
> - 환경 변수 `OPENAI_API_KEY` 에 API 키를 설정합니다.
>   `export OPENAI_API_KEY='sk-...'`

### Azure 구성 설정

Azure OpenAI (현재 Microsoft Foundry의 일부)를 사용하는 경우 구성 설정 방법은 다음과 같습니다. 표준 `OpenAI` 클라이언트가 Azure OpenAI의 `/openai/v1/` 엔드포인트를 가리키도록 설정합니다. Responses API와 호환되며 필요하지 않은 항목은 `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

위에서는 다음을 설정합니다:

- `api_key`: Azure Portal 또는 Microsoft Foundry 포털에서 확인할 수 있는 API 키입니다.
- `base_url`, 이것은 Foundry 리소스 엔드포인트이며 `/openai/v1/` 가 추가됩니다. 안정적인 v1 엔드포인트는 OpenAI와 Azure OpenAI 모두에서 작동하며, 별도의 `api_version` 관리도 필요하지 않습니다.

> [!NOTE] > `os.environ` 환경 변수를 읽습니다. 이를 사용하면 다음과 같은 환경 변수를 읽을 수 있습니다 `AZURE_OPENAI_API_KEY` 및 `AZURE_OPENAI_ENDPOINT`와 같은 환경 변수를 읽을 수 있습니다. 터미널에서 이 환경 변수를 설정하거나 `dotenv`.

## 텍스트 생성

텍스트를 생성하려면 Responses API의 `responses.create` 메서드를 사용합니다. 예를 들면 다음과 같습니다.

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

위 코드에서는 응답을 생성하고 사용할 모델과 프롬프트를 전달합니다. 그런 다음 생성된 텍스트를 출력합니다 `response.output_text`.

### 여러 차례에 걸친 대화

Responses API는 단일 요청 텍스트 생성과 여러 차례에 걸친 챗봇 대화 모두에 적합합니다. 대화를 구성하려면 메시지 목록을 `input` 에 전달합니다.

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

이 기능에 대한 자세한 내용은 다음 장에서 다룹니다.

## 실습 - 첫 번째 텍스트 생성 앱

이제 openai를 설정하고 구성하는 방법을 배웠으니 첫 번째 텍스트 생성 앱을 만들어 보겠습니다. 다음 단계에 따라 앱을 만드세요:

1. 가상 환경을 만들고 openai를 설치합니다:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Windows를 사용한다면 다음을 입력하세요 `venv\Scripts\activate` 대신 `source venv/bin/activate`.

   > [!NOTE]
   > 다음으로 이동해 Azure OpenAI 키를 찾습니다 [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 그리고 다음을 검색합니다 `Open AI` 그런 다음 다음을 선택합니다 `Open AI resource` 그런 다음 다음을 선택합니다 `Keys and Endpoint` 그리고 다음 값을 복사합니다 `Key 1` 값.

1. 다음 파일을 만듭니다 _app.py_ 파일에 다음 코드를 작성합니다:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Azure가 아닌 일반 OpenAI를 사용하는 경우 (Azure가 아닌)다음을 사용합니다 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (아니요 `base_url`) 배포 이름 대신 다음과 같은 모델 이름을 전달합니다 `gpt-6-luna` 의 [공급자별 수명 주기 검토를 확인하세요](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Azure와 직접 OpenAI는 일정이 다릅니다.

   다음과 같은 출력이 표시됩니다:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 목적에 따라 다양한 프롬프트 사용하기

이제 프롬프트를 사용해 텍스트를 생성하는 방법을 살펴보았습니다. 다양한 유형의 텍스트를 생성하도록 수정하고 바꿔 쓸 수 있는 프로그램도 실행해 보았습니다.

프롬프트는 온갖 작업에 사용할 수 있습니다. 예를 들면 다음과 같습니다:

- **특정 유형의 텍스트 생성**. 예를 들어 시나 퀴즈 문제 등을 생성할 수 있습니다.
- **정보 조회**. 다음 예시인 '웹 개발에서 CORS는 무엇을 의미하나요?'와 같은 정보를 프롬프트로 찾아볼 수 있습니다.
- **코드 생성**. 이메일을 검증하는 정규 표현식을 만들거나 웹 앱과 같은 전체 프로그램을 생성하는 등 프롬프트로 코드를 생성할 수 있습니다.

## 더 실용적인 활용 사례: 레시피 생성기

집에 재료가 있고 무언가 요리하고 싶다고 상상해 보세요. 그러려면 레시피가 필요합니다. 검색 엔진을 사용해 레시피를 찾을 수도 있고 LLM을 사용할 수도 있습니다.

다음과 같은 프롬프트를 작성할 수 있습니다:

> "다음 재료로 만들 수 있는 요리 레시피 5개를 알려 주세요: 닭고기, 감자, 당근. 각 레시피에 사용되는 재료를 모두 나열해 주세요."

위 프롬프트를 입력하면 다음과 비슷한 응답을 받을 수 있습니다:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

결과가 훌륭해서 무엇을 요리할지 알게 되었습니다. 이 시점에서 유용하게 개선할 수 있는 점은 다음과 같습니다:

- 싫어하거나 알레르기가 있는 재료 제외하기.
- 집에 모든 재료가 없는 경우를 대비해 장보기 목록 만들기.

위 사례를 위해 프롬프트를 하나 더 추가해 보겠습니다:

> "마늘 알레르기가 있으니 마늘이 들어간 레시피는 제외하고 다른 재료로 대체해 주세요. 또한 집에 닭고기, 감자, 당근은 이미 있다고 고려하여 레시피에 필요한 장보기 목록을 만들어 주세요."

이제 새로운 결과를 얻었습니다. 즉,

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

이렇게 마늘이 언급되지 않은 레시피 다섯 개와 집에 이미 있는 재료를 고려한 장보기 목록을 얻었습니다.

## 실습 - 레시피 생성기 만들기

이제 예시 시나리오를 살펴보았으니, 이에 맞는 코드를 작성해 보겠습니다. 다음 단계를 따르세요:

1. 기존 _app.py_ 파일을 시작점으로 사용합니다
1. 다음 `prompt` 변수를 찾아 코드를 다음과 같이 변경합니다:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   이제 코드를 실행하면 다음과 비슷한 출력이 표시됩니다:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 참고: LLM은 비결정적이므로 프로그램을 실행할 때마다 다른 결과가 나올 수 있습니다.

   좋습니다. 이제 어떻게 개선할 수 있는지 살펴보겠습니다. 재료와 레시피 수를 쉽게 조정하고 변경할 수 있도록 코드를 유연하게 만들고자 합니다.

1. 다음과 같이 코드를 변경합니다:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   테스트 실행을 위해 코드를 사용하면 다음과 같이 표시될 수 있습니다:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 필터와 장보기 목록을 추가해 개선하기

이제 레시피를 만들 수 있고, 레시피 수와 사용할 재료를 모두 사용자 입력에 따라 조정할 수 있는 유연한 앱이 완성되었습니다.

더 개선하기 위해 다음 기능을 추가하려고 합니다:

- **재료 필터링**. 싫어하거나 알레르기가 있는 재료를 제외할 수 있어야 합니다. 이를 위해 기존 프롬프트를 수정하고 다음과 같이 끝에 필터 조건을 추가하면 됩니다:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  위에서는 다음을 추가합니다 `{filter}` 를 프롬프트 끝에 추가하고 사용자에게 필터 값을 입력받습니다.

  이제 프로그램을 실행할 때의 입력 예시는 다음과 같을 수 있습니다:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  보시다시피 우유가 들어간 레시피는 모두 제외되었습니다. 하지만 유당불내증이 있다면 치즈가 들어간 레시피도 제외하고 싶을 수 있으므로 명확하게 지정해야 합니다.

- **장보기 목록 만들기**. 집에 이미 있는 재료를 고려해 장보기 목록을 만들고자 합니다.

  이 기능을 위해 하나의 프롬프트로 모든 문제를 해결하거나 두 개의 프롬프트로 나눌 수 있습니다. 후자의 접근 방식을 시도해 보겠습니다. 여기서는 프롬프트를 하나 더 추가할 것을 제안하지만, 제대로 작동하게 하려면 앞선 프롬프트의 결과를 다음 프롬프트의 맥락으로 추가해야 합니다.

  코드에서 첫 번째 프롬프트의 결과를 출력하는 부분을 찾아 아래에 다음 코드를 추가합니다:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  다음 사항에 유의하세요:

  1. 첫 번째 프롬프트의 결과를 새 프롬프트에 추가해 새 프롬프트를 구성합니다:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 새 요청을 만들되, 첫 번째 프롬프트에서 요청한 토큰 수를 고려해 이번에는 다음과 같이 지정합니다 `max_output_tokens` 는 1200입니다.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     이 코드를 실행해 보면 다음과 같은 출력이 나옵니다:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## 설정 개선하기

지금까지 작성한 코드는 작동하지만, 더 개선하기 위해 몇 가지 조정이 필요합니다. 다음과 같은 작업을 할 수 있습니다:

- **비밀 정보를 코드와 분리하기**, 예를 들어 API 키가 있습니다. 비밀 정보는 코드에 포함하지 말고 안전한 위치에 저장해야 합니다. 비밀 정보를 코드와 분리하려면 환경 변수와 다음과 같은 라이브러리를 사용해 `python-dotenv` 파일에서 비밀 정보를 불러올 수 있습니다. 코드는 다음과 같이 작성할 수 있습니다:

  1. 다음 내용이 담긴 `.env` 파일을 만듭니다:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > 참고로 Microsoft Foundry의 Azure OpenAI를 사용하는 경우 다음 환경 변수를 설정해야 합니다:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     코드에서 환경 변수를 다음과 같이 불러옵니다:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **토큰 길이에 관한 이야기**. 원하는 텍스트를 생성하는 데 필요한 토큰 수를 고려해야 합니다. 토큰에는 비용이 들기 때문에 가능한 한 사용하는 토큰 수를 절약해야 합니다. 예를 들어, 더 적은 토큰을 사용하도록 프롬프트를 바꿔 쓸 수 있을까요?

  사용할 토큰 수를 변경하려면 `max_output_tokens` 매개변수를 사용할 수 있습니다. 예를 들어 토큰 100개를 사용하려면 다음과 같이 작성합니다:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **온도 값 실험하기**. 지금까지 언급하지 않았지만, 프로그램의 작동 방식에 중요한 영향을 주는 설정이 바로 온도입니다. 온도 값이 높을수록 출력이 더 무작위로 생성됩니다. 반대로 온도 값이 낮을수록 출력의 예측 가능성이 높아집니다. 출력에 변화를 주고 싶은지 생각해 보세요.

  온도 값을 변경하려면 `temperature` 매개변수를 사용할 수 있습니다. 예를 들어 온도를 0.5로 설정하려면 다음과 같이 작성합니다:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > 참고로 값이 1.0에 가까울수록 출력이 더 다양해집니다.

- **샘플링은 모델과 추론 설정에 따라 달라집니다**. 이 예제에서는 `gpt-6-luna` 추론을 비활성화한 상태로 사용합니다. 온도 관련 `githubmodels-*` 노트북과 JavaScript 샘플은 Chat Completions를 사용하므로 다음을 설정합니다 `reasoning_effort="none"` 와 `max_completion_tokens` 대신 사용합니다. 온도를 비교할 때는 이 설정을 유지하세요. 이전 `gpt-5-mini` 샘플은 이러한 샘플링 제어 기능을 지원하지 않았으며, 이전에 호스팅 환경에서 선택할 수 있었던 Llama는 검토 마감일 전에 지원이 종료됩니다. 추론이 활성화된 모델을 실행할 때는 다음을 사용하세요:
  - **프롬프트 엔지니어링** - 명확한 지침, 예시, 구조화된 출력 (강의 참조: [04 - 프롬프트 엔지니어링](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 이전에 샘플링 조절 매개변수가 하던 역할을 합니다.
  - **추론 제어** - 추론 강도와 같은 매개변수와/응답의 상세도는 추론의 깊이와 지연 시간 및 비용 사이의 균형을 조정합니다.

  모델을 변경하기 전에 [GPT-6 매개변수 지침](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) 및 [Azure 추론 지원](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) 을 확인하세요. 추론 기능이 있는 모델이라고 해서 샘플링 제어 기능을 반드시 지원하는 것은 아닙니다. 토큰 한도가 낮으면 추론 토큰도 그 한도에 포함되므로, 이 짧은 연습에서는 화면에 출력되는 내용을 확보하기 위해 추론을 비활성화합니다.

## 과제

이 과제에서는 만들고 싶은 것을 선택할 수 있습니다.

다음과 같은 아이디어를 참고하세요:

- 레시피 생성기 앱을 더 개선해 보세요. 온도 값과 프롬프트를 다양하게 바꿔 가며 어떤 결과를 얻을 수 있는지 살펴보세요.
- '스터디 버디'를 만들어 보세요. 이 앱은 Python 같은 주제에 관한 질문에 답할 수 있어야 합니다. 예를 들어, 'Python의 특정 주제란 무엇인가요?'라고 묻거나 특정 주제에 관한 코드를 보여 달라고 요청하는 프롬프트를 사용할 수 있습니다.
- 역사 봇을 만들어 역사를 생생하게 경험해 보세요. 봇이 특정 역사적 인물 역할을 하도록 지시하고, 그 인물의 삶과 시대에 관해 질문해 보세요.

## 해답

### 스터디 버디

아래는 시작용 프롬프트입니다. 이를 사용하고 원하는 대로 조정해 보세요.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 역사 봇

사용할 수 있는 프롬프트의 예는 다음과 같습니다:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 지식 점검

온도 개념은 어떤 역할을 하나요?

1. 출력이 얼마나 무작위적인지 조절합니다.
1. 응답의 길이를 조절합니다.
1. 사용되는 토큰 수를 조절합니다.

## 🚀 도전 과제

과제를 수행할 때 온도 값을 다양하게 바꿔 보세요. 0, 0.5, 1로 설정해 보세요. 0은 변화가 가장 적고 1은 가장 많다는 점을 기억하세요. 앱에 가장 적합한 값은 무엇인가요?

## 잘했습니다! 계속 학습하기

이 강의를 마친 후에는 다음을 확인해 보세요: [생성형 AI 학습 모음](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 생성형 AI에 관한 지식을 계속 쌓아 보세요!

7강으로 이동해 다음 내용을 살펴보세요: [채팅 애플리케이션 만들기](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->