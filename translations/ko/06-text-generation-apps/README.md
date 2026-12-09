# 텍스트 생성 애플리케이션 구축

[![텍스트 생성 애플리케이션 구축](../../../translated_images/ko/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(위 이미지를 클릭하여 이 강의의 동영상을 시청하세요)_

지금까지 이 교육 과정을 통해 프롬프트와 같은 핵심 개념과 "프롬프트 엔지니어링"이라는 별도의 분야가 있다는 것을 살펴보았습니다. ChatGPT, Office 365, Microsoft Power Platform 등 여러 도구에서는 프롬프트를 사용해 원하는 작업을 수행할 수 있습니다.

이러한 경험을 앱에 추가하려면 프롬프트와 완성 응답 같은 개념을 이해하고 사용할 라이브러리를 선택해야 합니다. 이 장에서는 바로 그 내용을 배웁니다.

## 소개

이 장에서는 다음을 수행합니다.

- openai 라이브러리와 그 핵심 개념을 알아봅니다.
- openai를 사용해 텍스트 생성 앱을 구축합니다.
- 프롬프트, 온도, 토큰 등의 개념을 사용해 텍스트 생성 앱을 구축하는 방법을 이해합니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- 텍스트 생성 앱이 무엇인지 설명합니다.
- openai를 사용해 텍스트 생성 앱을 구축합니다.
- 앱에서 사용하는 토큰 수와 온도를 조정하여 다양한 출력을 생성하도록 구성합니다.

## 텍스트 생성 앱이란?

일반적으로 앱을 만들면 다음과 같은 인터페이스가 있습니다.

- 명령 기반. 콘솔 앱은 명령을 입력하면 작업을 수행하는 대표적인 앱입니다. 예를 들어, `git` 은 명령 기반 앱입니다.
- 사용자 인터페이스 (UI). 일부 앱에는 그래픽 사용자 인터페이스 (GUI) 가 있어 버튼을 클릭하고, 텍스트를 입력하고, 옵션을 선택하는 등의 작업을 할 수 있습니다.

### 콘솔 및 UI 앱의 한계

명령을 입력하는 명령 기반 앱과 비교해 보겠습니다.

- <strong>제한적입니다</strong>. 아무 명령이나 입력할 수 없으며 앱이 지원하는 명령만 사용할 수 있습니다.
- **언어에 종속됩니다**. 일부 앱은 여러 언어를 지원하지만, 추가 언어 지원이 가능하더라도 기본적으로 특정 언어를 위해 만들어집니다.

### 텍스트 생성 앱의 이점

그렇다면 텍스트 생성 앱은 어떻게 다를까요?

텍스트 생성 앱은 더 유연하며 정해진 명령 집합이나 특정 입력 언어에 제한되지 않습니다. 대신 자연어를 사용해 앱과 상호 작용할 수 있습니다. 또 다른 이점은 방대한 정보로 학습된 데이터 원본과 상호 작용한다는 것입니다. 반면 기존 앱은 데이터베이스에 있는 내용으로 제한될 수 있습니다.

### 텍스트 생성 앱으로 무엇을 만들 수 있나요?

다양한 것을 만들 수 있습니다. 예를 들면 다음과 같습니다.

- <strong>챗봇</strong>. 회사와 제품 같은 주제에 관한 질문에 답하는 챗봇이 좋은 예입니다.
- <strong>도우미</strong>. LLM은 텍스트 요약, 텍스트에서 인사이트 도출, 이력서 같은 글 작성 등에 탁월합니다.
- **코드 도우미**. 사용하는 언어 모델에 따라 코드 작성을 돕는 코드 도우미를 만들 수 있습니다. 예를 들어 GitHub Copilot이나 ChatGPT 같은 제품을 사용해 코드 작성에 도움을 받을 수 있습니다.

## 어떻게 시작하나요?

먼저 LLM과 연동할 방법을 찾아야 합니다. 일반적으로 다음 두 가지 접근 방식이 있습니다.

- API 사용. 프롬프트를 포함한 웹 요청을 만들고 생성된 텍스트를 응답으로 받습니다.
- 라이브러리 사용. 라이브러리는 API 호출을 캡슐화하여 더 쉽게 사용할 수 있도록 도와줍니다.

## 라이브러리/SDK

LLM을 다루는 데 사용되는 잘 알려진 라이브러리는 다음과 같습니다.

- **openai**: 모델에 쉽게 연결하고 프롬프트를 보낼 수 있게 해주는 라이브러리입니다.

그 외에도 다음과 같이 더 높은 수준에서 작동하는 라이브러리가 있습니다.

- **Langchain**. Langchain은 널리 알려져 있으며 Python을 지원합니다.
- **Semantic Kernel**. Semantic Kernel은 Microsoft에서 만든 라이브러리로 C#, Python, Java 언어를 지원합니다.

## openai를 사용한 첫 번째 앱

첫 번째 앱을 만드는 방법과 필요한 라이브러리, 필요한 작업량 등을 살펴보겠습니다.

### openai 설치

OpenAI 또는 Azure OpenAI와 상호 작용하는 데 사용할 수 있는 라이브러리는 많습니다. C#, Python, JavaScript, Java 등 다양한 프로그래밍 언어도 사용할 수 있습니다. 여기서는 `openai` Python 라이브러리를 선택했으므로 `pip` 을 사용해 설치합니다.

```bash
pip install openai
```

### 리소스 만들기

다음 단계를 수행해야 합니다.

- Azure에서 계정을 만듭니다 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI에 대한 액세스 권한을 얻습니다. 다음으로 이동하여 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) 액세스를 요청합니다.

  > [!NOTE]
  > 이 글을 작성하는 시점에는 Azure OpenAI에 대한 액세스를 신청해야 합니다.

- Python을 설치합니다 <https://www.python.org/>
- Azure OpenAI Service 리소스를 만들어야 합니다. 방법은 다음 가이드를 참조하세요. [리소스 만들기](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API 키와 엔드포인트 찾기

이제 `openai` 라이브러리에 사용할 API 키를 알려줘야 합니다. API 키를 찾으려면 Azure OpenAI 리소스의 "Keys and Endpoint" 섹션으로 이동하여 "Key 1" 값을 복사합니다.

![Azure Portal의 Keys and Endpoint 리소스 블레이드](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

이 정보를 복사했으므로 이제 라이브러리가 이를 사용하도록 설정하겠습니다.

> [!NOTE]
> API 키를 코드와 분리하는 것이 좋습니다. 환경 변수를 사용하면 됩니다.
>
> - 환경 변수 `OPENAI_API_KEY` 를 API 키로 설정합니다.
>   `export OPENAI_API_KEY='sk-...'`

### Azure 구성 설정

Azure OpenAI를 사용하는 경우 (현재 Microsoft Foundry의 일부), 다음과 같이 구성을 설정합니다. 표준 `OpenAI` 클라이언트가 Azure OpenAI의 `/openai/v1/` 엔드포인트를 가리키도록 사용합니다. 이 방식은 Responses API와 호환되며 다음이 필요하지 않습니다. `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

위에서 설정한 항목은 다음과 같습니다.

- `api_key`: Azure Portal 또는 Microsoft Foundry 포털에서 찾은 API 키입니다.
- `base_url`: Foundry 리소스 엔드포인트 뒤에 `/openai/v1/` 을 추가한 것입니다. 안정적인 v1 엔드포인트는 OpenAI와 Azure OpenAI 모두에서 작동하며 별도의 `api_version` 관리가 필요하지 않습니다.

> [!NOTE] > `os.environ` 는 환경 변수를 읽습니다. 이를 사용해 다음과 같은 환경 변수를 읽을 수 있습니다. `AZURE_OPENAI_API_KEY` 및 `AZURE_OPENAI_ENDPOINT`. 터미널에서 이러한 환경 변수를 설정하거나 다음과 같은 라이브러리를 사용하세요. `dotenv`.

## 텍스트 생성

텍스트를 생성하려면 Responses API를 `responses.create` 메서드를 통해 사용합니다. 예제는 다음과 같습니다.

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

위 코드에서는 응답을 생성하면서 사용할 모델과 프롬프트를 전달합니다. 그런 다음 생성된 텍스트를 다음을 통해 출력합니다. `response.output_text`.

### 다중 턴 대화

Responses API는 단일 턴 텍스트 생성과 다중 턴 챗봇 모두에 적합합니다. 대화를 구성하려면 다음에 메시지 목록을 제공합니다. `input` :

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

이 기능은 이후 장에서 자세히 다룹니다.

## 실습 - 첫 번째 텍스트 생성 앱

이제 openai를 설정하고 구성하는 방법을 배웠으니 첫 번째 텍스트 생성 앱을 만들 차례입니다. 다음 단계를 따르세요.

1. 가상 환경을 만들고 openai를 설치합니다.

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Windows를 사용하는 경우 다음 대신 `venv\Scripts\activate` 을 입력하세요. `source venv/bin/activate`.

   > [!NOTE]
   > Azure OpenAI 키를 찾으려면 다음으로 이동하여 [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 을 검색하고 `Open AI` 을 선택한 다음 `Open AI resource` 을 선택하고 `Keys and Endpoint` 을 복사합니다. `Key 1` 값입니다.

1. 다음 파일을 만들고 _app.py_ 아래 코드를 입력합니다.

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
   > 일반 OpenAI를 사용하는 경우 (Azure가 아닌), 다음을 사용하고 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (사용하지 않음: `base_url`) 배포 이름 대신 다음과 같은 모델 이름을 전달합니다. `gpt-5-mini` .

   다음과 비슷한 출력이 표시됩니다.

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 목적에 따른 다양한 유형의 프롬프트

이제 프롬프트를 사용해 텍스트를 생성하는 방법을 살펴보았습니다. 다양한 유형의 텍스트를 생성하도록 수정하고 변경할 수 있는 프로그램도 실행했습니다.

프롬프트는 다양한 작업에 사용할 수 있습니다. 예를 들면 다음과 같습니다.

- **특정 유형의 텍스트 생성**. 예를 들어 시나 퀴즈 문제 등을 생성할 수 있습니다.
- **정보 검색**. 프롬프트를 사용해 '웹 개발에서 CORS는 무엇을 의미하나요?'와 같은 질문으로 정보를 찾을 수 있습니다.
- **코드 생성**. 프롬프트를 사용해 이메일을 검증하는 정규식과 같은 코드를 생성할 수 있습니다. 웹 앱처럼 전체 프로그램을 생성할 수도 있습니다.

## 더 실용적인 활용 사례: 레시피 생성기

집에 있는 재료로 요리하고 싶다고 가정해 봅시다. 그러려면 레시피가 필요합니다. 검색 엔진이나 LLM을 사용해 레시피를 찾을 수 있습니다.

다음과 같이 프롬프트를 작성할 수 있습니다.

> "다음 재료를 사용하는 요리 레시피 5개를 알려주세요: 닭고기, 감자, 당근. 각 레시피에 사용되는 모든 재료를 나열해 주세요."

위 프롬프트를 입력하면 다음과 비슷한 응답을 받을 수 있습니다.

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

훌륭한 결과입니다. 무엇을 요리할지 알게 되었습니다. 이제 다음과 같은 개선을 하면 유용할 수 있습니다.

- 좋아하지 않거나 알레르기가 있는 재료를 제외합니다.
- 집에 재료가 모두 없는 경우를 대비해 쇼핑 목록을 만듭니다.

위 사례를 위해 추가 프롬프트를 작성해 보겠습니다.

> "마늘 알레르기가 있으므로 마늘이 들어간 레시피를 제외하고 다른 레시피로 대체해 주세요. 또한 집에 닭고기, 감자, 당근이 이미 있다는 점을 고려해 레시피에 필요한 쇼핑 목록을 만들어 주세요."

이제 다음과 같은 새로운 결과를 얻습니다.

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

마늘이 들어가지 않은 레시피 5개와 집에 이미 있는 재료를 고려한 쇼핑 목록을 얻었습니다.

## 실습 - 레시피 생성기 만들기

시나리오를 살펴보았으니 이제 해당 시나리오에 맞는 코드를 작성해 보겠습니다. 다음 단계를 따르세요.

1. 기존 _app.py_ 파일을 시작점으로 사용합니다.
1. 다음 변수를 찾아 `prompt` 코드를 아래와 같이 변경합니다.

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   이제 코드를 실행하면 다음과 비슷한 출력이 표시됩니다.

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 참고: LLM은 비결정적이므로 프로그램을 실행할 때마다 다른 결과가 나올 수 있습니다.

   좋습니다. 이제 개선할 방법을 살펴보겠습니다. 재료와 레시피 개수를 조정하고 변경할 수 있도록 코드를 유연하게 만들고자 합니다.

1. 다음과 같이 코드를 변경해 보겠습니다.

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   코드를 시험 실행하면 다음과 같은 결과가 나올 수 있습니다.

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 필터와 쇼핑 목록을 추가하여 개선하기

이제 레시피를 생성하는 앱이 작동합니다. 레시피 개수와 사용할 재료를 모두 사용자로부터 입력받으므로 유연하게 사용할 수 있습니다.

더 개선하기 위해 다음 기능을 추가하겠습니다.

- **재료 제외**. 좋아하지 않거나 알레르기가 있는 재료를 제외할 수 있도록 합니다. 이를 위해 기존 프롬프트를 수정하고 끝에 다음과 같이 필터 조건을 추가할 수 있습니다.

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  위에서는 `{filter}` 을 프롬프트 끝에 추가하고 사용자로부터 필터 값도 입력받습니다.

  이제 프로그램 실행 시 입력 예시는 다음과 같습니다.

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

  보시다시피 우유가 들어간 레시피가 모두 제외되었습니다. 하지만 유당 불내증이 있다면 치즈가 들어간 레시피도 제외하고 싶을 수 있으므로 명확하게 지정해야 합니다.

- **쇼핑 목록 생성**. 집에 이미 있는 재료를 고려하여 쇼핑 목록을 만듭니다.

  이 기능은 하나의 프롬프트로 모두 해결하거나 두 개의 프롬프트로 나눌 수 있습니다. 후자의 접근 방식을 시도해 보겠습니다. 추가 프롬프트를 사용하려면 첫 번째 프롬프트의 결과를 두 번째 프롬프트에 컨텍스트로 제공해야 합니다.

  코드에서 첫 번째 프롬프트의 결과를 출력하는 부분을 찾아 그 아래에 다음 코드를 추가합니다.

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  다음 사항에 유의하세요.

  1. 첫 번째 프롬프트의 결과를 새 프롬프트에 추가하여 새로운 프롬프트를 구성합니다.

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 새 요청을 만들 때 첫 번째 프롬프트에서 요청한 토큰 수도 고려하므로, 이번에는 `max_output_tokens` 을 1200으로 설정합니다.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     이 코드를 실행하면 다음과 같은 출력이 표시됩니다.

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

- **비밀 정보를 코드에서 분리하기**: API 키와 같은 비밀 정보는 코드에 포함하지 말고 안전한 위치에 저장해야 합니다. 비밀 정보를 코드에서 분리하려면 환경 변수와 다음과 같은 라이브러리를 사용하여 `python-dotenv` 파일에서 불러올 수 있습니다. 코드로 작성하면 다음과 같습니다:

  1. 다음 내용으로 `.env` 파일을 만듭니다:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > 참고: Microsoft Foundry의 Azure OpenAI를 사용하는 경우에는 대신 다음 환경 변수를 설정해야 합니다:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     코드에서는 다음과 같이 환경 변수를 불러옵니다:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **토큰 길이에 관한 참고 사항**. 원하는 텍스트를 생성하는 데 필요한 토큰 수를 고려해야 합니다. 토큰에는 비용이 들기 때문에 가능하면 사용하는 토큰 수를 아껴야 합니다. 예를 들어, 토큰을 더 적게 사용하도록 프롬프트를 바꿀 수 있을까요?

  사용할 토큰 수를 변경하려면 다음 `max_output_tokens` 매개 변수를 사용하면 됩니다. 예를 들어 토큰 100개를 사용하려면 다음과 같이 합니다:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **temperature 실험하기**. temperature는 지금까지 언급하지 않았지만 프로그램의 동작에 영향을 주는 중요한 요소입니다. temperature 값이 높을수록 출력이 더 무작위적이 됩니다. 반대로 값이 낮을수록 출력을 더 쉽게 예측할 수 있습니다. 출력에 다양성을 원하는지 생각해 보세요.

  temperature를 변경하려면 다음 `temperature` 매개 변수를 사용하면 됩니다. 예를 들어 temperature를 0.5로 설정하려면 다음과 같이 합니다:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > 참고: 값이 1.0에 가까울수록 출력이 더 다양해집니다.

- **추론 모델은 다음을 사용하지 않습니다: `temperature`**. 이는 2026년의 중요한 변화입니다. Microsoft Foundry에서 현재 사용 가능한, 지원 중단 예정이 아닌 모델은 **추론 모델** (GPT-5 제품군, o-series) 이며, 이 모델은 **다음을 지원하지 않습니다: `temperature` 또는 `top_p`** (다음도 지원하지 않으며 `max_tokens`; 대신 다음을 사용합니다: `max_output_tokens`). `temperature` 을 다음 모델에 전송하면 `gpt-5-mini` "지원되지 않는 매개 변수" 오류가 발생합니다. 따라서 위의 temperature 예제를 시도하려면 샘플링 제어를 여전히 지원하는 모델을 지정하세요. 예를 들어 **Llama** 오픈 모델 중 `Llama-3.3-70B-Instruct` 와 같은 모델을 [Microsoft Foundry 모델 카탈로그](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)에서 찾아 Foundry Models의 / Azure AI Inference 엔드포인트를 통해 호출할 수 있습니다 (다음 `githubmodels-*` 샘플과 같은 방식). GPT-5와 같은 추론 모델에서는 다른 방식으로 출력을 제어합니다:
  - **프롬프트 엔지니어링** - 명확한 지시, 예제, 구조화된 출력이 (다음 단원 참조: [04 - 프롬프트 엔지니어링](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 기존에 샘플링 조정값이 하던 역할을 합니다.
  - **추론 제어** - reasoning effort/verbosity와 같은 매개 변수로 추론 깊이와 지연 시간 및 비용 사이의 균형을 조절합니다.

  요약하면, `temperature`/`top_p` 은 여전히 많은 모델에서 유효하지만 (Llama, Mistral, Phi 및 GPT-4.x 제품군. 단, GPT-4.x는 지원 중단 예정), GPT-5와 같은 추론 모델에서는 프롬프트 엔지니어링과 추론 제어를 사용하는 방향으로 나아가고 있습니다.

## 과제

이번 과제에서는 만들고 싶은 것을 자유롭게 선택할 수 있습니다.

다음은 몇 가지 제안입니다:

- 레시피 생성기 앱을 조정하여 더 개선해 보세요. temperature 값과 프롬프트를 다양하게 바꾸면서 어떤 결과가 나오는지 살펴보세요.
- "학습 도우미"를 만들어 보세요. 이 앱은 예를 들어 Python과 같은 주제에 관한 질문에 답할 수 있어야 합니다. "Python의 특정 주제는 무엇인가요?"와 같은 프롬프트를 사용하거나 특정 주제에 관한 코드를 보여 달라는 프롬프트를 사용할 수 있습니다.
- 역사 봇을 만들어 역사에 생동감을 불어넣어 보세요. 봇에게 특정 역사적 인물의 역할을 맡기고 그 인물의 삶과 시대에 관해 질문해 보세요.

## 해결 방법

### 학습 도우미

아래는 시작하는 데 도움이 되는 프롬프트입니다. 이를 어떻게 활용하고 원하는 대로 조정할 수 있을지 살펴보세요.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 역사 봇

다음은 사용할 수 있는 프롬프트의 예입니다:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 지식 확인

temperature는 어떤 역할을 하나요?

1. 출력의 무작위성을 조절합니다.
1. 응답의 크기를 조절합니다.
1. 사용되는 토큰 수를 조절합니다.

## 🚀 도전 과제

과제를 수행할 때 temperature를 0, 0.5, 1로 설정하며 다양하게 실험해 보세요. 0은 출력이 가장 덜 다양하고 1은 가장 다양하다는 점을 기억하세요. 앱에 가장 적합한 값은 무엇인가요?

## 수고하셨습니다! 학습을 계속하세요

이 단원을 마친 후에는 [생성형 AI 학습 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 을 확인하고 생성형 AI 지식을 더욱 쌓아 보세요!

7단원으로 이동하여 다음 방법을 알아보세요: [채팅 애플리케이션 구축하기](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->