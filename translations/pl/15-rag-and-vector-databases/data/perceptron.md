# Wprowadzenie do sieci neuronowych: perceptron

Jedną z pierwszych prób wdrożenia czegoś przypominającego współczesną sieć neuronową podjął w 1957 roku Frank Rosenblatt z Cornell Aeronautical Laboratory. Była to sprzętowa implementacja o nazwie „Mark-1”, zaprojektowana do rozpoznawania podstawowych figur geometrycznych, takich jak trójkąty, kwadraty i okręgi.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/pl/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/pl/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Obrazy z Wikipedii

Obraz wejściowy był reprezentowany przez układ 20 × 20 fotokomórek, dlatego sieć neuronowa miała 400 wejść i jedno wyjście binarne. Prosta sieć zawierała jeden neuron, zwany także **jednostką logiczną progową**. Wagi sieci neuronowej działały jak potencjometry, które wymagały ręcznej regulacji podczas fazy uczenia.

> ✅ Potencjometr to urządzenie, które umożliwia użytkownikowi regulowanie oporu w obwodzie.

> W tamtym czasie „The New York Times” napisał o perceptronie: *zarodek komputera elektronicznego, który [the Navy] spodziewa się, że będzie w stanie chodzić, mówić, widzieć, pisać, rozmnażać się i być świadomy swojego istnienia.*

## Model perceptronu

Załóżmy, że nasz model ma N cech — w takim przypadku wektor wejściowy będzie wektorem o rozmiarze N. Perceptron to **model klasyfikacji binarnej** , czyli model, który potrafi rozróżniać dwie klasy danych wejściowych. Przyjmiemy, że dla każdego wektora wejściowego x wyjście naszego perceptronu będzie wynosić +1 albo -1, w zależności od klasy. Wyjście oblicza się za pomocą wzoru:

y(x) = f(w<sup>T</sup>x)

gdzie f jest skokową funkcją aktywacji

## Uczenie perceptronu

Aby wytrenować perceptron, musimy znaleźć wektor wag w, który poprawnie klasyfikuje większość wartości, czyli daje najmniejszy **błąd**. Ten błąd definiuje **kryterium perceptronu** w następujący sposób:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

gdzie:

* suma obejmuje te punkty danych treningowych i, które zostały błędnie sklasyfikowane
* x<sub>i</sub> to dane wejściowe, a t<sub>i</sub> wynosi -1 lub +1 odpowiednio dla przykładów negatywnych i pozytywnych.

To kryterium traktujemy jako funkcję wag w i musimy je zminimalizować. Często stosuje się metodę zwaną **spadkiem gradientowym** , w której zaczynamy od pewnych początkowych wag w<sup>(0)</sup>, a następnie w każdym kroku aktualizujemy wagi zgodnie ze wzorem:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tutaj &eta; η to tak zwana **szybkość uczenia**, a &nabla;E(w) oznacza **gradient** funkcji E. Po obliczeniu gradientu otrzymujemy

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algorytm w Pythonie wygląda następująco:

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

## Podsumowanie

W tej lekcji poznano perceptron, czyli model klasyfikacji binarnej, oraz sposób jego trenowania za pomocą wektora wag.

## 🚀 Wyzwanie

Jeśli chcesz spróbować zbudować własny perceptron, wykonaj to laboratorium w Microsoft Learn, które korzysta z projektanta Azure ML


## Powtórka i samodzielna nauka

Aby zobaczyć, jak możemy użyć perceptronu do rozwiązania prostego, a także rzeczywistego problemu, i kontynuować naukę, przejdź do notatnika Perceptron.

Oto również ciekawy artykuł o perceptronach.

## Zadanie

W tej lekcji zaimplementowaliśmy perceptron do zadania klasyfikacji binarnej i użyliśmy go do rozróżniania dwóch odręcznie zapisanych cyfr. W tym laboratorium masz rozwiązać cały problem klasyfikacji cyfr, czyli określić, która cyfra najprawdopodobniej odpowiada danemu obrazowi.

* Instrukcje
* Notatnik

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->