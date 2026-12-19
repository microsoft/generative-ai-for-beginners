# 초보자를 위한 생성형 AI 소형 언어 모델 소개
생성형 AI는 새로운 콘텐츠를 생성할 수 있는 시스템을 만드는 데 초점을 둔 매력적인 인공지능 분야입니다. 생성되는 콘텐츠는 텍스트와 이미지에서 음악, 심지어 가상 환경 전체에 이르기까지 다양합니다. 생성형 AI의 가장 흥미로운 응용 분야 중 하나는 언어 모델입니다.

## 소형 언어 모델이란?

소형 언어 모델 (SLM) 은 대규모 언어 모델을 축소한 형태로, (LLM)의 여러 아키텍처 원칙과 기법을 활용하면서도 계산 리소스 사용량은 크게 줄인 모델입니다. 

SLM은 사람과 유사한 텍스트를 생성하도록 설계된 언어 모델의 하위 집합입니다. GPT-4와 같은 대규모 모델과 달리 SLM은 더 작고 효율적이므로 계산 리소스가 제한된 애플리케이션에 적합합니다. 크기는 더 작지만 여전히 다양한 작업을 수행할 수 있습니다. 일반적으로 SLM은 LLM을 압축하거나 증류해 만들며, 원래 모델의 기능과 언어 처리 능력을 상당 부분 유지하는 것을 목표로 합니다. 모델 크기가 줄어들면 전체 복잡도가 낮아져 메모리 사용량과 계산 요구량 측면에서 효율성이 높아집니다. 이러한 최적화에도 불구하고 SLM은 여전히 광범위한 자연어 처리 (NLP) 작업을 수행할 수 있습니다.

- 텍스트 생성: 일관성 있고 문맥에 맞는 문장이나 단락을 만듭니다.
- 텍스트 완성: 주어진 프롬프트를 바탕으로 문장을 예측하고 완성합니다.
- 번역: 한 언어의 텍스트를 다른 언어로 변환합니다.
- 요약: 긴 텍스트를 더 짧고 이해하기 쉬운 요약으로 압축합니다.

다만 더 큰 모델에 비해 성능이나 이해의 깊이에서 어느 정도 절충이 따릅니다. 

## 소형 언어 모델은 어떻게 작동할까요?
SLM은 방대한 양의 텍스트 데이터로 학습됩니다. 학습 과정에서 언어의 패턴과 구조를 익혀 문법적으로 정확하고 문맥에 적절한 텍스트를 생성할 수 있습니다. 학습 과정은 다음과 같습니다.

- 데이터 수집: 다양한 출처에서 대규모 텍스트 데이터 세트를 수집합니다.
- 전처리: 학습에 적합하도록 데이터를 정리하고 구성합니다.
- 학습: 머신러닝 알고리즘을 사용해 모델이 텍스트를 이해하고 생성하는 방법을 학습시킵니다.
- 미세 조정: 특정 작업에서 성능을 향상하도록 모델을 조정합니다.

SLM의 개발은 모바일 기기나 엣지 컴퓨팅 플랫폼처럼 리소스가 제한된 환경에 배포할 수 있는 모델에 대한 수요 증가와 맞닿아 있습니다. 이러한 환경에서는 리소스 요구량이 큰 전체 규모의 LLM을 사용하기 어려울 수 있습니다. 효율성에 중점을 둔 SLM은 성능과 접근성 사이의 균형을 맞춰 다양한 분야에서 더 폭넓게 활용할 수 있습니다.

![slm](../../../translated_images/ko/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## 학습 목표

이 강의에서는 SLM에 대한 지식을 소개하고 Microsoft Phi-3와 결합해 텍스트 콘텐츠, 비전, MoE 분야의 다양한 시나리오를 살펴봅니다.

이 강의를 마치면 다음 질문에 답할 수 있어야 합니다.

- SLM이란 무엇인가요?
- SLM과 LLM은 어떻게 다른가요?
- Microsoft Phi-3/3.5 제품군이란 무엇인가요?
- Microsoft Phi-3/3.5 제품군으로 추론을 실행하려면 어떻게 해야 하나요?

준비되셨나요? 시작해 보겠습니다. 아래의 Phi-3/3.5 비교는 강의의 학습 목표로 남아 있습니다.
Foundry Local 텍스트 진단은 별도로 캐시된 Phi 모델을 [Foundry Local 텍스트 진단](#foundry-local-text-diagnostic)
확인하는 것으로, 비전이나
전문가 혼합 연습을 완료하지는 않습니다.

## 대규모 언어 모델 (LLM) 과 소형 언어 모델 (SLM)

LLM과 SLM은 모두 확률적 머신러닝의 기본 원칙을 바탕으로 하며, 아키텍처 설계, 학습 방법론, 데이터 생성 과정, 모델 평가 기법에서 비슷한 접근 방식을 따릅니다. 하지만 두 모델 유형은 몇 가지 핵심 요소에서 차이를 보입니다.

## 소형 언어 모델의 활용 분야

SLM은 다음과 같이 다양한 분야에서 활용됩니다.

- 챗봇: 고객 지원을 제공하고 사용자와 대화형으로 소통합니다.
- 콘텐츠 제작: 아이디어를 생성하거나 기사 전체의 초안을 작성해 작가를 돕습니다.
- 교육: 학생들의 글쓰기 과제나 새로운 언어 학습을 돕습니다.
- 접근성: 텍스트 음성 변환 시스템처럼 장애가 있는 사람들을 위한 도구를 만듭니다.

<strong>크기</strong>
  
LLM과 SLM을 구분하는 주요 차이점은 모델의 규모입니다. ChatGPT와 같은 LLM은 (GPT-4)의 경우 약 1조 7,600억 개의 매개변수를 포함할 수 있지만, Mistral 7B와 같은 오픈 소스 SLM은 이보다 훨씬 적은 약 70억 개의 매개변수로 설계되었습니다. 이러한 차이는 주로 모델 아키텍처와 학습 과정의 차이에서 비롯됩니다. 예를 들어 ChatGPT는 인코더-디코더 프레임워크에서 셀프 어텐션 메커니즘을 사용하는 반면, Mistral 7B는 디코더 전용 모델에서 더 효율적인 학습을 가능하게 하는 슬라이딩 윈도우 어텐션을 사용합니다. 이러한 아키텍처 차이는 모델의 복잡성과 성능에 큰 영향을 미칩니다.

<strong>이해력</strong>

SLM은 일반적으로 특정 분야에서 성능을 발휘하도록 최적화되어 전문성이 높지만, 여러 지식 분야에 걸친 폭넓은 문맥 이해 능력은 제한적일 수 있습니다. 반면 LLM은 더욱 포괄적인 수준에서 인간과 유사한 지능을 구현하는 것을 목표로 합니다. 방대하고 다양한 데이터 세트로 학습되는 LLM은 여러 분야에서 우수한 성능을 발휘하도록 설계되어 더 높은 범용성과 적응성을 제공합니다. 따라서 LLM은 자연어 처리나 프로그래밍 같은 더 폭넓은 다운스트림 작업에 적합합니다.

<strong>컴퓨팅</strong>

LLM의 학습과 배포에는 리소스가 많이 들며, 대규모 GPU 클러스터를 포함한 상당한 계산 인프라가 필요한 경우가 많습니다. 예를 들어 ChatGPT와 같은 모델을 처음부터 학습시키려면 장기간에 걸쳐 수천 개의 GPU가 필요할 수 있습니다. 반면 매개변수 수가 더 적은 SLM은 계산 리소스 측면에서 더 쉽게 이용할 수 있습니다. Mistral 7B와 같은 모델은 적절한 GPU 성능을 갖춘 로컬 머신에서 학습하고 실행할 수 있지만, 학습에는 여전히 여러 GPU를 사용해 몇 시간이 걸립니다.

<strong>편향</strong>

편향은 LLM에서 잘 알려진 문제로, 주로 학습 데이터의 특성에서 비롯됩니다. 이러한 모델은 인터넷에서 원시 상태로 공개된 데이터를 사용하는 경우가 많으며, 해당 데이터는 특정 집단을 충분히 반영하지 못하거나 잘못 묘사하고, 잘못된 라벨을 포함하거나, 방언과 지역적 차이 및 문법 규칙의 영향을 받은 언어적 편향을 드러낼 수 있습니다. 또한 LLM 아키텍처의 복잡성은 신중하게 미세 조정하지 않으면 의도치 않게 편향을 심화할 수 있습니다. 반면 SLM은 범위가 제한된 도메인별 데이터 세트로 학습되므로 본질적으로 이러한 편향에 덜 취약하지만, 편향에서 완전히 자유로운 것은 아닙니다.

<strong>추론</strong>

SLM은 크기가 작아 추론 속도에서 상당한 이점이 있으므로, 대규모 병렬 처리 없이도 로컬 하드웨어에서 효율적으로 출력을 생성할 수 있습니다. 반면 크고 복잡한 LLM은 적절한 추론 시간을 확보하기 위해 상당한 병렬 계산 리소스가 필요한 경우가 많습니다. 동시에 사용하는 사용자가 많아지면 특히 대규모로 배포된 LLM의 응답 속도는 더욱 느려집니다.

요약하면 LLM과 SLM은 모두 머신러닝의 기본 원리에 기반하지만 모델 크기, 리소스 요구량, 문맥 이해력, 편향 취약성, 추론 속도에서 상당한 차이가 있습니다. 이러한 차이는 각각의 모델이 서로 다른 사용 사례에 적합한 이유를 보여 줍니다. LLM은 범용성이 더 높지만 리소스를 많이 사용하는 반면, SLM은 계산 요구량을 줄이고 특정 도메인에서 효율성을 제공합니다.

***참고: 이 강의에서는 Microsoft Phi-3 / 3.5를 예로 들어 SLM을 소개합니다..***

## Phi-3 / Phi-3.5 제품군 소개

Phi-3 / 3.5 제품군은 주로 텍스트, 비전, 에이전트 (MoE) 애플리케이션 시나리오를 대상으로 합니다.

### Phi-3 / 3.5 Instruct

주로 텍스트 생성, 채팅 완성, 콘텐츠 정보 추출 등에 사용됩니다.

**Phi-3-mini**

3.8B 언어 모델은 Microsoft Foundry에서 제공되었고 Hugging Face와 Ollama를 통해 배포되었습니다. Microsoft 호스팅 제공은 현재 종료되었으며, 다운로드 가능한 가중치와 로컬 런타임은 별도로 확인해야 합니다. Phi-3 모델은 주요 벤치마크에서 크기가 같거나 더 큰 언어 모델보다 훨씬 뛰어난 성능을 보입니다. (아래 벤치마크 수치를 참고하세요. 수치가 높을수록 좋습니다.). Phi-3-mini는 크기가 두 배인 모델보다 뛰어난 성능을 보이며, Phi-3-small과 Phi-3-medium은 GPT-3.5를 포함한 더 큰 모델보다 뛰어난 성능을 보입니다.

**Phi-3-small 및 medium**

매개변수가 7B에 불과한 Phi-3-small은 다양한 언어, 추론, 코딩, 수학 벤치마크에서 GPT-3.5T를 능가합니다.

매개변수가 14B인 Phi-3-medium도 이러한 추세를 이어 Gemini 1.0 Pro보다 뛰어난 성능을 보입니다.

**Phi-3.5-mini**

Phi-3-mini의 업그레이드 버전으로 볼 수 있습니다. 매개변수 수는 그대로지만 여러 언어를 지원하는 능력이 향상되었습니다. (20개 이상의 언어 지원: 아랍어, 중국어, 체코어, 덴마크어, 네덜란드어, 영어, 핀란드어, 프랑스어, 독일어, 히브리어, 헝가리어, 이탈리아어, 일본어, 한국어, 노르웨이어, 폴란드어, 포르투갈어, 러시아어, 스페인어, 스웨덴어, 태국어, 터키어, 우크라이나어) 또한 긴 문맥에 대한 지원도 강화되었습니다.

매개변수가 3.8B인 Phi-3.5-mini는 같은 크기의 언어 모델보다 뛰어나며, 크기가 두 배인 모델과 대등한 성능을 보입니다.

### Phi-3 / 3.5 Vision

Phi-3/3.5의 Instruct 모델을 Phi의 이해 능력이라고 한다면, Vision은 Phi가 세상을 이해할 수 있도록 눈을 달아 주는 모델이라고 볼 수 있습니다.


**Phi-3-Vision**

매개변수가 4.2B에 불과한 Phi-3-vision은 이러한 추세를 이어 가며 일반 시각 추론, OCR, 표 및 다이어그램 이해 작업에서 Claude-3 Haiku와 Gemini 1.0 Pro V 같은 더 큰 모델보다 뛰어난 성능을 보입니다.


**Phi-3.5-Vision**

Phi-3.5-Vision도 Phi-3-Vision의 업그레이드 버전으로, 여러 이미지에 대한 지원이 추가되었습니다. 비전 기능을 개선한 것으로 볼 수 있습니다. 사진을 보는 데 그치지 않고 동영상도 볼 수 있습니다.

Phi-3.5-vision은 OCR, 표 및 차트 이해 작업에서 Claude-3.5 Sonnet과 Gemini 1.5 Flash 같은 더 큰 모델보다 뛰어나며, 일반 시각 지식 추론 작업에서는 대등한 성능을 보입니다. 여러 프레임 입력을 지원하므로 여러 입력 이미지를 바탕으로 추론할 수 있습니다.


### Phi-3.5-MoE

***전문가 혼합(MoE)*** 를 사용하면 훨씬 적은 계산 리소스로 모델을 사전 학습할 수 있습니다. 즉, 밀집 모델과 동일한 계산 예산으로 모델이나 데이터 세트의 크기를 크게 늘릴 수 있습니다. 특히 MoE 모델은 사전 학습 단계에서 밀집 모델과 동일한 품질을 훨씬 빠르게 달성할 수 있습니다.

Phi-3.5-MoE는 16개의 3.8B 전문가 모듈로 구성됩니다. 활성 매개변수가 6.6B에 불과한 Phi-3.5-MoE는 훨씬 더 큰 모델과 비슷한 수준의 추론, 언어 이해, 수학 능력을 달성합니다.

서로 다른 시나리오에 맞춰 Phi-3/3.5 제품군 모델을 사용할 수 있습니다. LLM과 달리 Phi-3/3.5-mini 또는 Phi-3/3.5-Vision을 엣지 디바이스에 배포할 수 있습니다.


## Phi-3/3.5 제품군 모델 사용 방법

Phi-3/3.5를 다양한 시나리오에서 사용해 보겠습니다. 다음으로 각 시나리오에 맞춰 Phi-3/3.5를 사용해 보겠습니다.

![phi3](../../../translated_images/ko/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### 클라우드 API를 통한 추론

**Microsoft Foundry Models**

> **참고:** GitHub Models는 2026년 7월 말에 서비스가 종료되었습니다. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) 가 직접적인 대체 서비스입니다.

> **수명 주기 차단 요인 (2026년 12월 11일 확인):** Phi-3/3.5 호스팅 제공은 Microsoft Foundry에서 종료되었습니다. 후속 모델인 Phi-4의 호스팅 제공도 **2027년 1월 17일**, 에 종료되므로 강의의 **2027년 6월 11일** 검토 마감일을 충족하지 못합니다. 이를 6개월 대체 서비스로 프로비저닝하지 마세요. 자세한 내용은 [공급자 수명 주기 검토](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

아래 비교는 원래 강의에서 다룬 시나리오이며, 현재의
배포 권장 사항은 아닙니다. 다운로드 가능한 가중치, 로컬 런타임, 제3자
호스팅에는 각각 별도의 라이선스와 지원 정책이 적용됩니다. 이 가운데 어느 것도 Microsoft 호스팅 제공의
서비스 종료일로 인증된 것은 없습니다.

- 데모: 중국어 시나리오에서 Phi-3-mini와 Phi-3.5-mini의 효과 비교

![phi3](../../../translated_images/ko/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/ko/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

필요한 학습 기간 동안 지원되는 Phi 호스팅 경로가 확인될 때까지 클라우드 기반 텍스트, 비전, MoE 연습은 진행할 수 없습니다. 텍스트 전용 모델은
비전 모델을 대체할 수 없으며, 밀집 모델 추론으로는
MoE를 입증할 수 없습니다.
다음 자료인 [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
은 구현에 관한 배경 정보를 제공하지만, 예제도 위의 수명 주기 및 기능
확인 절차를 거쳐야 합니다.


**NVIDIA NIM**

클라우드 기반 Microsoft Foundry Models 카탈로그 외에도 [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) 을 사용해 관련 API 호출을 수행할 수 있습니다. NVIDIA NIM에서 Phi-3/3.5 제품군의 API 호출을 수행할 수 있습니다. NVIDIA NIM ((NVIDIA Inference Microservices)) 은 클라우드, 데이터 센터, 워크스테이션을 포함한 다양한 환경에서 개발자가 AI 모델을 효율적으로 배포할 수 있도록 설계된 가속 추론 마이크로서비스 모음입니다.

NVIDIA NIM의 주요 기능은 다음과 같습니다.

- **간편한 배포:** NIM을 사용하면 단일 명령으로 AI 모델을 배포할 수 있어 기존 워크플로에 쉽게 통합할 수 있습니다.
- **최적화된 성능:** TensorRT 및 TensorRT-LLM과 같은 NVIDIA의 사전 최적화된 추론 엔진을 활용해 짧은 지연 시간과 높은 처리량을 보장합니다.
- **확장성:** NIM은 Kubernetes에서 자동 확장을 지원하므로 다양한 워크로드를 효과적으로 처리할 수 있습니다.
- **보안 및 제어:** 조직은 자체 관리 인프라에서 NIM 마이크로서비스를 자체 호스팅하여 데이터와 애플리케이션에 대한 제어권을 유지할 수 있습니다.
- **표준 API:** NIM은 업계 표준 API를 제공하므로 챗봇, AI 어시스턴트 등의 AI 애플리케이션을 쉽게 구축하고 통합할 수 있습니다.

NIM은 AI 모델의 배포와 운영을 간소화하고 NVIDIA GPU에서 효율적으로 실행되도록 하는 NVIDIA AI Enterprise의 일부입니다.

- 데모: NVIDIA NIM을 사용하여 Phi-3.5-Vision-API 호출하기  [[이 링크를 클릭하세요](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5 로컬 실행
Phi-3나 GPT-3와 같은 언어 모델에서 추론이란 입력을 바탕으로 응답이나 예측을 생성하는 과정을 말합니다. Phi-3에 프롬프트나 질문을 입력하면, 학습 데이터의 패턴과 관계를 분석하여 가장 가능성이 높고 관련성 있는 응답을 추론하도록 학습된 신경망을 사용합니다.

**Hugging Face Transformer**
Hugging Face Transformers는 자연어 처리용으로 설계된 강력한 라이브러리입니다 (NLP) 및 기타 머신러닝 작업도 지원합니다. 주요 사항은 다음과 같습니다.

1. **사전 학습된 모델**: 텍스트 분류, 개체명 인식, 질의응답, 요약, 번역, 텍스트 생성 등 다양한 작업에 사용할 수 있는 수천 개의 사전 학습된 모델을 제공합니다.

2. **프레임워크 상호 운용성**: 이 라이브러리는 PyTorch, TensorFlow, JAX 등 여러 딥러닝 프레임워크를 지원합니다. 따라서 한 프레임워크에서 모델을 학습한 뒤 다른 프레임워크에서 사용할 수 있습니다.

3. **멀티모달 기능**: Hugging Face Transformers는 NLP뿐 아니라 컴퓨터 비전 (예: 이미지 분류, 객체 감지) 및 오디오 처리 작업도 지원합니다 (예: 음성 인식, 오디오 분류).

4. **사용 편의성**: 이 라이브러리는 모델을 쉽게 다운로드하고 미세 조정할 수 있는 API와 도구를 제공하므로 초보자와 전문가 모두 쉽게 사용할 수 있습니다.

5. **커뮤니티 및 자료**: Hugging Face에는 활발한 커뮤니티와 방대한 문서, 튜토리얼, 가이드가 있어 사용자가 시작하고 라이브러리를 최대한 활용하는 데 도움이 됩니다.
[공식 문서](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) 또는 해당 [GitHub 저장소](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

가장 일반적으로 사용되는 방법이지만 GPU 가속도 필요합니다. 결국 Vision 및 MoE와 같은 작업은 계산량이 많아 양자화하지 않으면 CPU에서 매우 느리게 실행됩니다.


- 데모: Transformer를 사용하여 Phi-3.5-Instruct 호출하기 [이 링크를 클릭하세요](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 데모: Transformer를 사용하여 Phi-3.5-Vision 호출하기 [이 링크를 클릭하세요](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- 데모: Transformer를 사용하여 Phi-3.5-MoE 호출하기 [이 링크를 클릭하세요](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) 대규모 언어 모델을 더 쉽게 실행하도록 설계된 플랫폼입니다 (LLM) 을 로컬 컴퓨터에서 실행할 수 있습니다. Llama 3.1, Phi 3, Mistral, Gemma 2 등 다양한 모델을 지원합니다. 이 플랫폼은 모델 가중치, 구성, 데이터를 하나의 패키지로 묶어 프로세스를 간소화하므로 사용자가 모델을 맞춤 설정하고 직접 만들기 쉽습니다. Ollama는 macOS, Linux, Windows에서 사용할 수 있습니다. 클라우드 서비스에 의존하지 않고 LLM을 실험하거나 배포하려는 경우 유용한 도구입니다. Ollama를 사용하는 가장 간단한 방법은 다음 명령을 실행하는 것입니다.


```bash

ollama run phi3.5

```

### Foundry Local 텍스트 진단

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) 은
클라우드 구독이나 모델 API 키 없이 자체 하드웨어에서 추론을 실행합니다.
초기 설치, 모델 다운로드 및 실행 공급자 다운로드에는
네트워크 연결과 충분한 디스크 공간이 필요합니다. **실행 공급자** 는 모델을 실행하는
CPU, GPU 또는 NPU용 런타임 구성 요소입니다.

이 선택적 진단은 CLI **0.14.0** 와 캐시된 CPU
변형을 사용하여 확인했습니다. **`Phi-4-mini-instruct-generic-cpu:5`**. CLI와 OpenAI SDK 요청 모두
텍스트를 반환했습니다. [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
와 [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
는 미리보기 버전이므로 설명서에 따라 사전 공지 없이 호환성을 깨는 변경이 있을 수 있습니다.
**6개월의 지원 기간은 확인되지 않았습니다.** 이를 현재의 텍스트
진단으로 간주하세요. 이 강의를 완료한 것으로 보거나 클라우드 실습을 대체하는 것으로 여기지 마세요.

런타임을 설치하려면 [Foundry Local 설정 가이드](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
를 따르세요. Codespaces나 개발
컨테이너가 아니라 기본 컴퓨터에서 다음을 실행하세요. CLI 0.14.0에서 기존 서버와 선택된 모델을 확인합니다.

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

실행 중인 서버가 없다면 다음 명령으로 시작하세요 `foundry server start`. 선택된
모델이 캐시되어 있지 않다면 먼저 라이선스, 다운로드 크기 및 지원되는 하드웨어를 확인하세요. 다운로드는 별도의 명시적 작업입니다.
다음과 같이 실행하세요.

```shell
foundry model download phi-4-mini
```

모델이 캐시되면 짧은 요청을 하나 시도해 보세요. 이는 생성 기능을 확인하는 것이지
모델의 정확도나 지원 기간을 확인하는 것은 아닙니다.

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

그런 다음 `openai` 패키지가 설치된 강의용 Python 환경을 사용하세요.
저장소 루트에서 다음을 실행하세요 [Python 진단 스크립트](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

이 스크립트는 서버의 현재 루프백 주소와 CLI에서 실제로 선택한 모델 ID를 읽습니다.
모델을 다운로드하거나 서버를 시작하지 않으며 클라우드 자격 증명도 사용하지 않습니다.
포트는 실행할 때마다 바뀔 수 있으므로 이전 주소를 복사하지 마세요.
선택된 모델이 캐시되지 않았거나 서버가 준비되지 않은 경우,
설명과 함께 중단됩니다.

Foundry Local은 여기서 `/v1/chat/completions` 클라우드 경로가 아닌 방식을 사용합니다.
`/openai/v1/responses` 자리표시자 키는 OpenAI
클라이언트 인터페이스에만 필요하며 Azure 비밀 키가 아닙니다. 엔드포인트만 바꾸는 것으로는 강의의 Responses 기록, 임베딩, 이미지, 호스팅 에이전트 또는
미세 조정 실습을 포팅할 수 없습니다. 이
진단에서는 로컬 비전, MoE 또는 도구 실행 실습을
검증하지 않았습니다.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) 은 크로스 플랫폼 추론 및 학습용 머신러닝 가속기입니다. ONNX Runtime for Generative AI (GENAI) 는 다양한 플랫폼에서 생성형 AI 모델을 효율적으로 실행할 수 있도록 지원하는 강력한 도구입니다. 

## ONNX Runtime이란?
ONNX Runtime은 머신러닝 모델의 고성능 추론을 지원하는 오픈 소스 프로젝트입니다. 이 프로젝트는 Open Neural Network Exchange (ONNX) 형식의 모델을 지원합니다. 이 형식은 머신러닝 모델을 표현하는 표준입니다. ONNX Runtime 추론을 통해 고객 경험을 개선하고 비용을 절감할 수 있으며, PyTorch 및 TensorFlow와 같은 딥러닝 프레임워크의 모델은 물론/Keras와 scikit-learn, LightGBM, XGBoost 등의 기존 머신러닝 라이브러리도 지원합니다. ONNX Runtime은 다양한 하드웨어, 드라이버 및 운영 체제와 호환되며, 그래프 최적화와 변환을 비롯해 적용 가능한 하드웨어 가속기를 활용하여 최적의 성능을 제공합니다.

## 생성형 AI란?
생성형 AI는 학습 데이터에 기반하여 텍스트, 이미지, 음악과 같은 새로운 콘텐츠를 생성할 수 있는 AI 시스템을 말합니다. GPT-3와 같은 언어 모델과 Stable Diffusion과 같은 이미지 생성 모델이 그 예입니다. ONNX Runtime for GenAI 라이브러리는 ONNX Runtime을 사용한 추론, 로짓 처리, 검색 및 샘플링, KV 캐시 관리 등 ONNX 모델을 위한 생성형 AI 루프를 제공합니다.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI는 생성형 AI 모델을 지원하도록 ONNX Runtime의 기능을 확장합니다. 주요 기능은 다음과 같습니다.

- **폭넓은 플랫폼 지원:** Windows, Linux, macOS, Android, iOS 등 다양한 플랫폼에서 작동합니다.
- **모델 지원:** LLaMA, GPT-Neo, BLOOM 등 널리 사용되는 여러 생성형 AI 모델을 지원합니다.
- **성능 최적화:** NVIDIA GPU, AMD GPU 등 다양한 하드웨어 가속기를 위한 최적화 기능이 포함되어 있습니다.
- **사용 편의성:** 애플리케이션에 쉽게 통합할 수 있는 API를 제공하므로 최소한의 코드로 텍스트, 이미지 및 기타 콘텐츠를 생성할 수 있습니다.
- 사용자는 상위 수준의 generate() 메서드를 호출하거나 모델을 반복문에서 매번 실행하여 토큰을 하나씩 생성할 수 있으며, 선택적으로 반복문 안에서 생성 매개변수를 업데이트할 수도 있습니다.
- ONNX Runtime은 그리디/빔 서치와 TopP, TopK 샘플링을 지원하여 토큰 시퀀스를 생성하며, 반복 페널티와 같은 로짓 처리 기능도 내장되어 있습니다. 사용자 지정 점수 계산도 쉽게 추가할 수 있습니다.

## 시작하기
ONNX Runtime for GENAI를 시작하려면 다음 단계를 따르세요.

### ONNX Runtime 설치:
```Python
pip install onnxruntime
```
### Generative AI Extensions 설치:
```Python
pip install onnxruntime-genai
```

### 모델 실행: 다음은 간단한 Python 예제입니다.
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### 데모: ONNX Runtime GenAI를 사용하여 Phi-3.5-Vision 호출하기


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


<strong>기타</strong>

ONNX Runtime, Ollama, Foundry Local의 참조 방법 외에도 제조업체별로 제공되는 모델 참조 방법을 바탕으로 양자화 모델을 참조할 수 있습니다. 예를 들어 Apple Metal을 사용하는 Apple MLX 프레임워크, NPU를 사용하는 Qualcomm QNN, CPU를 사용하는 Intel OpenVINO 등이 있습니다./GPU 등도 사용할 수 있습니다. 더 많은 내용은 [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## 추가 정보

Phi-3의 기본 사항을 살펴보았습니다/Phi-3.5 제품군을 살펴보았지만 SLM을 더 깊이 이해하려면 추가 지식이 필요합니다. Phi-3 Cookbook에서 답을 찾을 수 있습니다. 더 알아보려면 다음을 방문하세요. [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->