# 이미지 생성 응용 프로그램 구축

[![Building Image Generation Applications](../../../translated_images/ko/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM은 텍스트 생성 이상의 기능을 갖추고 있습니다. 텍스트 설명에서 이미지를 생성할 수도 있습니다. 이미지 모달리티는 의료기술, 건축, 관광, 게임 개발, 마케팅 등 다양한 분야에서 유용합니다. 이 강의에서는 오늘날의 **GPT 이미지** 모델을 살펴보고 이미지 생성 앱을 만들어봅니다.

## 소개

이미지 생성은 자연어 프롬프트로부터 그림을 만들어내는 기능입니다. 이 강의에서는 OpenAI의 **`gpt-image`** 모델 패밀리를 사용합니다. 이는 **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)**와 OpenAI 플랫폼에서 사용할 수 있는 최신 이미지 모델 세대입니다. 이 모델들은 이전의 DALL·E 모델들(DALL·E 2/3은 구식)을 대체합니다.

강의 전반에 걸쳐 학습 도구를 만드는 가상의 스타트업, **Edu4All** 팀을 예시로 사용합니다. 이 팀은 과제와 학습 자료용 일러스트를 생성하고자 합니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- 이미지 생성이 무엇이며 어디에 유용한지 설명할 수 있습니다.
- `gpt-image` 모델 패밀리를 이해하고 구식 DALL·E 모델과의 차이를 알 수 있습니다.
- Python(및 TypeScript / .NET)으로 이미지 생성 앱을 만들 수 있습니다.
- 이미지 편집과 메타프롬프트를 사용한 안전 가드레일 적용 방법을 배웁니다.

## 이미지 생성이란?

이미지 생성 모델은 텍스트 프롬프트로부터 이미지를 만듭니다. `gpt-image`와 같은 최신 모델은 트랜스포머 + 확산(diffusion) 기법을 기반으로 합니다. 모델은 학습 시 텍스트와 이미지 간 관계를 익히고, 주어진 프롬프트에 대해 무작위 노이즈를 반복적으로 "노이즈 제거"하여 설명에 맞는 이미지를 생성합니다.

잘 알려진 두 가지 이미지 모델 패밀리는 다음과 같습니다:

- **`gpt-image` (OpenAI)** - 본 강의에서 사용하는 최신 세대 모델. 텍스트-이미지 생성과 이미지 편집(마스크를 활용한 인페인팅)을 지원합니다.
- **Midjourney** - 독자적인 서비스와 디스코드 기반 워크플로우를 갖춘 인기 서드파티 모델입니다.

> 이전 OpenAI 이미지 모델인 <strong>DALL·E 2</strong>와 <strong>DALL·E 3</strong>는 구식입니다. DALL·E 3는 새 배포에 더 이상 제공되지 않으며, `create_variation` 같은 기능은 DALL·E 2에만 있었습니다. 새 애플리케이션에는 `gpt-image` 모델을 사용하세요.

### 어떤 `gpt-image` 모델을 사용해야 하나요?

**수명 주기 검토, 2026년 12월 11일:** Python 및 TypeScript 샘플은 이제 **`gpt-image-2.5-flare`**, 을 사용하며, 아래에 설명된 생성 및 편집 요청 형식을 따릅니다. Flare는 빠르고 일상적으로 사용하기 좋은 이미지 옵션입니다. 더 비싼 최대 설정 대신 중간 품질을 사용합니다. 이 마이그레이션은 직접 OpenAI `gpt-image-2` 종료를 없애지만, 그렇다고 **2027년 6월 11일까지 지원 중단이 없음을 보장하지는 않습니다**. Azure와 직접 OpenAI는 일정이 다릅니다.

| 모델 | 참고 |
| --- | --- |
| **`gpt-image-2.5-flare`** | 새 샘플 선택. Azure의 일반 일정에는 버전 `2026-09-09`, GA, 은퇴 날짜가 2027년 9월 9일로 나와 있습니다. Images API 참조에는 스냅샷 `2026-09-08`가 나와 있습니다. 해당 날짜를 서로 바꿔 적용할 수 있는 것으로 여기지 말고 정확한 배포 버전과 SKU를 확인하세요. 직접 OpenAI에서는 스냅샷 `gpt-image-2.5-flare-2026-09-08`을 사용하며, 확인한 일정에는 종료일이 발표되지 않았습니다. 그렇다고 6개월간 보장된다는 뜻은 아닙니다. |
| `gpt-image-2` | 이전 샘플 선택. Azure 버전 `2026-04-21` 은 2027년 10월 21일에 은퇴합니다. 직접 OpenAI에서는 해당 버전을 더 이상 사용하지 않으며 2027년 2월 10일에 종료합니다. |
| `gpt-image-2.5-sunburst` | 일정에 포함된 또 다른 Azure GA 옵션입니다. 이 연습에는 필요하지 않습니다. 전환하기 전에 비용과 품질을 평가하세요. |
| `gpt-image-1.5` | Azure 은퇴일인 2027년 6월 16일은 기준일보다 불과 5일 뒤이므로, 비권장 상태가 아니라는 보장이 되지 않습니다. 직접 OpenAI에서는 2026년 12월 1일에 종료했습니다. |
| `gpt-image-1-mini` | Azure에서는 2027년 4월 7일에 은퇴하고, 직접 OpenAI에서는 2026년 12월 1일에 종료했습니다. 이 기간에 사용할 대체 옵션은 아닙니다. |
| `gpt-image-1` | Azure 프리뷰 제공은 2026년 10월 28일에 종료되었습니다. 배포하지 마세요. |

Azure는 v1 [생성 엔드포인트](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) 및 [편집 엔드포인트](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). 둘 다 `1024x1024`, `quality="medium"` 및 `output_format="png"` 및 `response_format` 를 허용하고 base64 이미지 데이터를 반환합니다. 레거시 [OpenAI 모델 카드](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) 는 직접 OpenAI 스냅샷에서 생성, 편집 및 인페인팅을 지원함을 확인합니다.

프로비저닝 전에 다음을 완료하세요 [공급자 수명 주기 검토](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), 여기에는 신규 고객 대상 지원 중단 날짜, 지역별 제공 여부 및 비용이 포함됩니다. API 형식은 실제 이미지 배포가 아니라 문서와 오프라인 테스트를 기준으로 확인했습니다.

**이 검토 기간에는 라이브 실습이 여전히 차단되어 있습니다.** Flare 항목은
확인한 테스트 리소스의 지역 카탈로그에서 반환되지 않았으며, 이미지 모델도
배포되지 않았습니다. OpenAI의 이미지 정책은 최소 3개월의 서비스 종료
공지를 규정하며, 6개월은 아닙니다. 아래 지침은 생성 및
편집 연습을 별도로 승인된 배포를 위해 보존합니다. 모의 PNG 바이트도
Foundry Local 텍스트 생성도 이 이미지 실습을 검증하지 않습니다.

> **중요:** `gpt-image` 모델은 생성된 이미지를 URL이 아닌 **base64** (`b64_json`) 형식으로 반환합니다. 코드는 base64 문자열을 바이트로 디코딩해 저장해야 하며, 다운로드 가능한 이미지 URL은 없습니다.

## 설정

샘플은 **Microsoft Foundry의 Azure OpenAI**(`aoai-*` 샘플) 또는 **OpenAI 플랫폼**(`oai-*` 샘플)에서 실행할 수 있습니다.

### 1. 모델 생성 및 배포

Azure의 경우, 다음 `gpt-image-2.5-flare` 배포를 위에서 정확한 버전, 지역 및 수명 주기를 확인한 후 선택하세요. 호환되는 리소스가 아직 없다면 다음을 사용하세요 [리소스 만들기 가이드](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 호환되는 리소스가 아직 없다면. 직접 OpenAI의 경우, 액세스 권한을 확인하세요 `gpt-image-2.5-flare-2026-09-08`. 이미지 요청에는 요금이 부과됩니다. 직접 OpenAI 스크립트는 생성 요청 1회와 편집 요청 1회를 수행합니다.

### 2. `.env` 설정

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

리소스의 <strong>배포</strong> 페이지에서 다음 값을 찾으세요( [Foundry 포털](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)). 이미지 배포를 `AZURE_OPENAI_DEPLOYMENT`와 분리해 두세요. 이 변수는 다른 강의에서 텍스트용으로 사용됩니다. 독립 실행형 Azure 스크립트와 TypeScript 앱은 기존 이미지 전용 구성에서 이전 변수도 대체 변수로 계속 허용합니다.

직접 OpenAI를 사용하는 경우에는 다음을 설정하세요 `OPENAI_API_KEY`. 스크립트는 날짜가 지정된 Flare 스냅샷을 기본값으로 사용합니다. 다음을 설정하세요 `OPENAI_IMAGE_MODEL` 다른 호환 가능하고 수명 주기 검토를 거친 이미지 모델을 의도적으로 선택하는 경우에만.

### 3. 라이브러리 설치

`requirements.txt`를 만드세요:

```text
python-dotenv
openai
pillow
```

가상 환경을 만들고 활성화한 다음 설치하세요:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 앱 빌드

다음 코드로 `app.py`를 만듭니다. 이미지를 생성하여 PNG로 저장합니다.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

`python app.py`로 실행하면 `images/` 폴더에 PNG가 저장됩니다.

> `images.generate`를 호출할 때마다 동일한 프롬프트에 대해 다른 이미지가 생성됩니다 - 이미지 모델은 텍스트 생성에 쓰이는 `temperature` 파라미터를 받지 않습니다. 다양한 결과를 원하면 API를 반복 호출하세요; 결과 다양성을 줄이려면 프롬프트를 더 구체적으로 만드세요.

## 이미지 편집

`gpt-image` 모델은 **편집할 수 있습니다:** 기존 이미지의 경우 이미지를 제공하고 선택적으로 <strong>마스크</strong> (변경할 영역을 표시하는), 그리고 변경 내용을 설명하는 프롬프트를 제공하세요. 생성과 마찬가지로 편집 결과는 base64로 반환됩니다. 마스크는 4MB 미만의 PNG여야 하며, 입력 이미지와 크기가 같고 변경할 영역에 투명 픽셀을 사용해야 합니다.

라운지 이미지와 이에 맞는 마스크를 사용하려면 강의 디렉터리에서 이 예제를 실행하세요 `images/`. 생성 예제와 동일한 클라이언트 및 배포를 사용합니다. 다음을 사용하세요 `images.edit`, 폐기된 DALL-E가 아니라 `images.create_variation` 작업.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/ko/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ko/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ko/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## 메타프롬프트로 경계 설정하기

이미지를 생성할 수 있게 되면, 앱에서 안전하지 않거나 브랜드에 맞지 않는 콘텐츠가 생성되지 않도록 가드레일이 필요합니다. <strong>메타프롬프트</strong>는 사용자 프롬프트 앞에 붙여 모델 출력 범위를 제약하는 텍스트입니다.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt`를 client.images.generate(...)에 전달하세요
```

모든 이미지는 이제 메타프롬프트가 설정한 경계 내에서 생성됩니다. 이를 Microsoft Foundry 내장 콘텐츠 필터와 결합하여 다중 방어 체계를 구축하세요.

## 과제 - 학생들을 위한 이미지 생성 활성화

Edu4All 학생들은 평가용 이미지가 필요합니다. 다양한 창의적 맥락에 배치된 <strong>기념물</strong> 이미지를 생성하는 앱을 만드세요(어떤 기념물인지는 자유롭게 선택). 예를 들어, 해질녘 유명 랜드마크와 그 옆에 서 있는 아이 이미지 등을 생성할 수 있습니다.

직접 시도해보고 참고용 솔루션과 비교해보세요:

- **Python (Azure) 솔루션:** 작업을 다음과 비교해 보세요: [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) 앱:** 전체 생성 예제: [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) 앱:** 직접 OpenAI 예제: [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) 앱:** 살펴보기: [이미지 생성 프로젝트](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) 노트북:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) 기존 SDK 경로를 유지합니다. Flare 요청 계약과 런타임은 여전히 검증이 필요합니다. 이 마이그레이션에는 Python 또는 TypeScript v1 예제를 사용하세요.

안내된 실습을 위해 노트북을 따라 해 보려면 [Python 폴더](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure용 또는 `oai-assignment.ipynb` OpenAI용.

## 훌륭합니다! 학습을 계속하세요

이 강의를 완료한 후에는 [Generative AI Learning 컬렉션](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)을 확인해 생성 AI 지식을 더욱 향상시키세요!

계속해서 10강으로 학습을 이어가세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->