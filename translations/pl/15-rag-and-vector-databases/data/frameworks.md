# Frameworki sieci neuronowych

Jak już się dowiedzieliśmy, aby efektywnie trenować sieci neuronowe, musimy zrobić dwie rzeczy:

* Wykonywać operacje na tensorach, np. mnożyć je, dodawać i obliczać wartości funkcji, takich jak sigmoid lub softmax
* Obliczać gradienty wszystkich wyrażeń, aby przeprowadzać optymalizację metodą spadku gradientowego



Chociaż `numpy` biblioteka może wykonać pierwszą część, potrzebujemy mechanizmu do obliczania gradientów. W naszym frameworku, który opracowaliśmy w poprzedniej sekcji, musieliśmy ręcznie zaprogramować wszystkie funkcje pochodnych wewnątrz metody `backward` obliczać gradienty *dowolnego wyrażenia* które możemy zdefiniować.

Kolejną ważną kwestią jest możliwość wykonywania obliczeń na GPU lub innych wyspecjalizowanych jednostkach obliczeniowych, takich jak TPU. Trenowanie głębokich sieci neuronowych wymaga *wielu* obliczeń, dlatego możliwość ich zrównoleglenia na GPU jest bardzo ważna.

> ✅ Termin „zrównoleglić” oznacza rozdzielenie obliczeń między wiele urządzeń.

Obecnie dwa najpopularniejsze frameworki sieci neuronowych to TensorFlow i PyTorch. Oba udostępniają niskopoziomowe API do operowania na tensorach zarówno na CPU, jak i na GPU. Oprócz niskopoziomowego API dostępne jest także API wyższego poziomu, nazywane odpowiednio Keras i PyTorch Lightning.

Niskopoziomowe API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API wysokiego poziomu| Keras| PyTorch

**Niskopoziomowe API** w obu frameworkach pozwalają tworzyć tak zwane **grafy obliczeniowe**. Graf ten określa sposób obliczania wyniku (zazwyczaj funkcji straty) dla podanych parametrów wejściowych; jeśli GPU jest dostępne, obliczenia można na nim wykonać. Dostępne są funkcje różniczkujące ten graf obliczeniowy i obliczające gradienty, które można następnie wykorzystać do optymalizacji parametrów modelu.

**API wysokiego poziomu** w dużej mierze traktują sieci neuronowe jako **sekwencję warstw**, i znacznie ułatwiają konstruowanie większości sieci neuronowych. Trenowanie modelu zwykle wymaga przygotowania danych, a następnie wywołania `fit` funkcji, która wykona to zadanie.

API wysokiego poziomu umożliwia bardzo szybkie konstruowanie typowych sieci neuronowych bez martwienia się o wiele szczegółów. Jednocześnie niskopoziomowe API zapewnia znacznie większą kontrolę nad procesem trenowania, dlatego jest często wykorzystywane w badaniach, podczas pracy nad nowymi architekturami sieci neuronowych.

Ważne jest również, aby zrozumieć, że można korzystać z obu API jednocześnie. Można na przykład opracować własną architekturę warstwy sieci, korzystając z niskopoziomowego API, a następnie użyć jej w większej sieci skonstruowanej i wytrenowanej za pomocą API wysokiego poziomu. Można też zdefiniować sieć jako sekwencję warstw za pomocą API wysokiego poziomu, a następnie użyć własnej niskopoziomowej pętli trenowania do przeprowadzenia optymalizacji. Oba API opierają się na tych samych podstawowych koncepcjach i zaprojektowano je tak, aby dobrze ze sobą współpracowały.

## Nauka

W tym kursie większość materiałów udostępniamy zarówno dla PyTorch, jak i TensorFlow. Możesz wybrać preferowany framework i przerobić tylko odpowiadające mu notatniki. Jeśli nie masz pewności, który framework wybrać, przeczytaj w internecie dyskusje na temat **PyTorch i TensorFlow**. Możesz też zapoznać się z oboma frameworkami, aby lepiej je zrozumieć.

Tam, gdzie to możliwe, dla uproszczenia będziemy korzystać z API wysokiego poziomu. Uważamy jednak, że ważne jest zrozumienie działania sieci neuronowych od podstaw, dlatego na początku będziemy pracować z niskopoziomowym API i tensorami. Jeśli jednak chcesz szybko przejść do działania i nie chcesz poświęcać dużo czasu na poznawanie tych szczegółów, możesz pominąć te materiały i od razu przejść do notatników dotyczących API wysokiego poziomu.

## ✍️ Ćwiczenia: frameworki

Kontynuuj naukę w następujących notatnikach:

Niskopoziomowe API | Notatnik TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API wysokiego poziomu| Keras | *PyTorch Lightning*

Po opanowaniu frameworków przypomnijmy sobie pojęcie przeuczenia.

# Przeuczenie

Przeuczenie to niezwykle ważne pojęcie w uczeniu maszynowym i bardzo ważne jest, aby dobrze je zrozumieć!

Rozważmy następujący problem aproksymacji 5 punktów (reprezentowanych przez `x` na poniższych wykresach:):

!liniowy | przeuczenie
-------------------------|--------------------------
**Model liniowy, 2 parametry** | **Model nieliniowy, 7 parametrów**
Błąd na zbiorze treningowym = 5,3 | Błąd na zbiorze treningowym = 0
Błąd walidacyjny = 5,1 | Błąd walidacyjny = 20

* Po lewej stronie widzimy dobre przybliżenie w postaci prostej. Ponieważ liczba parametrów jest odpowiednia, model prawidłowo uchwycił rozkład punktów.
* Po prawej stronie model jest zbyt złożony. Mamy tylko 5 punktów, a model ma 7 parametrów, więc może dopasować się tak, by przechodzić przez wszystkie punkty, uzyskując błąd na zbiorze treningowym równy 0. Uniemożliwia to jednak modelowi uchwycenie prawidłowego wzorca w danych, dlatego błąd walidacyjny jest bardzo wysoki.

Bardzo ważne jest znalezienie właściwej równowagi między złożonością modelu ((liczbą parametrów)) a liczbą próbek treningowych.

## Dlaczego dochodzi do przeuczenia

  * Za mało danych treningowych
  * Zbyt złożony model
  * Za dużo szumu w danych wejściowych

## Jak wykrywać przeuczenie

Jak widać na powyższym wykresie, przeuczenie można wykryć na podstawie bardzo małego błędu treningowego i dużego błędu walidacyjnego. Zwykle podczas trenowania zarówno błąd treningowy, jak i walidacyjny zaczynają maleć, ale w pewnym momencie błąd walidacyjny może przestać maleć i zacząć rosnąć. Będzie to oznaką przeuczenia i sygnałem, że prawdopodobnie należy w tym momencie przerwać trenowanie (lub przynajmniej zapisać migawkę modelu).

przeuczenie

## Jak zapobiegać przeuczeniu

Jeśli zauważysz, że dochodzi do przeuczenia, możesz wykonać jedną z następujących czynności:

 * Zwiększyć ilość danych treningowych
 * Zmniejszyć złożoność modelu
 * Zastosować technikę regularyzacji, taką jak Dropout, którą omówimy później.

## Przeuczenie a kompromis między obciążeniem a wariancją

Przeuczenie jest w istocie przypadkiem bardziej ogólnego problemu statystycznego, nazywanego kompromisem między obciążeniem a wariancją. Jeśli rozważymy możliwe źródła błędu w naszym modelu, możemy wyróżnić dwa rodzaje błędów:

* **Błędy obciążenia** wynikają z tego, że algorytm nie potrafi prawidłowo uchwycić zależności między danymi treningowymi. Mogą wynikać z tego, że nasz model nie jest wystarczająco złożony (**niedouczenie**).
* **Błędy wariancji**, wynikają z tego, że model dopasowuje się do szumu w danych wejściowych zamiast do istotnej zależności (**przeuczenie**).

Podczas trenowania błąd obciążenia maleje (w miarę jak nasz model uczy się aproksymować dane), a błąd wariancji rośnie. Ważne jest, aby przerwać trenowanie — ręcznie (gdy wykryjemy przeuczenie) lub automatycznie (wprowadzając regularyzację) — aby zapobiec przeuczeniu.

## Podsumowanie

W tej lekcji poznano różnice między różnymi API dwóch najpopularniejszych frameworków AI: TensorFlow i PyTorch. Ponadto omówiono bardzo ważny temat przeuczenia.

## 🚀 Wyzwanie

W dołączonych notatnikach na końcu znajdziesz „zadania”; przerób notatniki i wykonaj te zadania.

## Powtórka i samodzielna nauka

Poszukaj informacji na następujące tematy:

- TensorFlow
- PyTorch
- Przeuczenie

Zadaj sobie następujące pytania:

- Czym różnią się TensorFlow i PyTorch?
- Czym różnią się przeuczenie i niedouczenie?

## Zadanie

W tym laboratorium masz rozwiązać dwa problemy klasyfikacji, korzystając z jedno- i wielowarstwowych, w pełni połączonych sieci w PyTorch lub TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->