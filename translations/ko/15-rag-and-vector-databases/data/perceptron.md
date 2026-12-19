# 신경망 소개: 퍼셉트론

현대적인 신경망과 비슷한 것을 구현하려는 초기 시도 중 하나는 1957년 코넬 항공 연구소의 프랭크 로젠블랫이 수행했습니다. 이는 "Mark-1"이라는 하드웨어 구현으로, 삼각형, 사각형, 원과 같은 기본적인 기하 도형을 인식하도록 설계되었습니다.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/ko/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/ko/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> 위키백디아의 이미지

입력 이미지는 20x20 광전지 배열로 표현되었으므로, 신경망에는 입력이 400개, 이진 출력이 하나 있었습니다. 단순한 네트워크에는 뉴런 하나가 포함되어 있었으며, 이는 **임계 논리 유닛**. 신경망의 가중치는 훈련 단계에서 수동으로 조정해야 하는 전위차계처럼 작동했습니다.

> ✅ 전위차계는 사용자가 회로의 저항을 조정할 수 있게 해 주는 장치입니다.

> 당시 뉴욕 타임스는 퍼셉트론에 대해 다음과 같이 썼습니다: *전자 컴퓨터의 초기 형태로, [the Navy] 걷고, 말하고, 보고, 쓰고, 스스로 복제하며 자신의 존재를 의식할 수 있을 것으로 기대되는.*

## 퍼셉트론 모델

모델에 특성이 N개 있다고 가정하면, 입력 벡터의 크기는 N입니다. 퍼셉트론은 **이진 분류** 모델입니다. 즉, 입력 데이터의 두 클래스를 구분할 수 있습니다. 각 입력 벡터 x에 대해 퍼셉트론의 출력은 클래스에 따라 +1 또는 -1이라고 가정하겠습니다. 출력은 다음 공식을 사용해 계산합니다:

y(x) = f(w<sup>T</sup>x)

여기서 f는 계단 활성화 함수입니다

## 퍼셉트론 훈련

퍼셉트론을 훈련하려면 대부분의 값을 올바르게 분류하는 가중치 벡터 w, 즉 가장 작은 <strong>오차</strong>. 이 오차는 다음과 같은 **퍼셉트론 기준에 따라** 정의됩니다:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

여기서:

* 합은 잘못 분류된 훈련 데이터 포인트 i에 대해서만 계산합니다
* x<sub>i</sub> 는 입력 데이터이고, t<sub>i</sub> 는 음성 예시와 양성 예시에 따라 각각 -1 또는 +1입니다.

이 기준은 가중치 w의 함수로 간주되므로 최소화해야 합니다. 흔히 **경사 하강법** 을 사용하며, 먼저 초기 가중치 w<sup>(0)</sup>로 시작한 다음 각 단계에서 다음 공식에 따라 가중치를 업데이트합니다:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

여기서 &eta; 는 이른바 <strong>학습률</strong>, 이고, &nabla;E(w) 는 <strong>기울기</strong> 를 나타냅니다. 기울기를 계산한 뒤에는 다음을 얻게 됩니다:

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

알고리즘은 Python으로 다음과 같이 작성할 수 있습니다:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## 결론

이번 강의에서는 이진 분류 모델인 퍼셉트론과 가중치 벡터를 사용해 이를 훈련하는 방법을 배웠습니다.

## 🚀 도전 과제

직접 퍼셉트론을 만들어 보고 싶다면 Azure ML 디자이너를 사용하는 Microsoft Learn 실습을 시도해 보세요


## 복습 및 자기 학습

퍼셉트론으로 간단한 문제와 실제 문제를 해결하는 방법을 확인하고 학습을 이어가려면 Perceptron 노트북을 참고하세요.

퍼셉트론에 관한 흥미로운 글도 있습니다.

## 과제

이번 강의에서는 이진 분류 작업을 위한 퍼셉트론을 구현하고, 이를 사용해 손으로 쓴 두 숫자를 분류했습니다. 이 실습에서는 숫자 분류 문제 전체를 해결해야 합니다. 즉, 주어진 이미지가 어떤 숫자에 해당할 가능성이 가장 높은지 판단해야 합니다.

* 지침
* 노트북

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->