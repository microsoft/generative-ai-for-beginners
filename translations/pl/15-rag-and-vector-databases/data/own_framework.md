# Wprowadzenie do sieci neuronowych. Perceptron wielowarstwowy

W poprzedniej sekcji poznaliśmy najprostszy model sieci neuronowej — perceptron jednowarstwowy, czyli liniowy model klasyfikacji dwóch klas.

W tej sekcji rozszerzymy ten model, tworząc bardziej elastyczne rozwiązanie, które pozwoli nam:

* przeprowadzać **klasyfikację wieloklasową** oprócz klasyfikacji dwóch klas
* rozwiązywać **problemy regresji** oprócz problemów klasyfikacji
* rozdzielać klasy, które nie są liniowo separowalne

Opracujemy również własny modułowy framework w Pythonie, który pozwoli nam tworzyć różne architektury sieci neuronowych.

## Formalizacja problemu uczenia maszynowego

Zacznijmy od sformalizowania problemu uczenia maszynowego. Załóżmy, że mamy zbiór danych treningowych **X** z etykietami **Y**, i musimy zbudować model *f* który będzie dokonywać jak najdokładniejszych predykcji. Jakość predykcji mierzy **funkcja straty** &lagran;. Często stosuje się następujące funkcje straty:

* W przypadku problemu regresji, gdy chcemy przewidzieć liczbę, możemy użyć **błędu bezwzględnego** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|lub **błędu kwadratowego** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* W przypadku klasyfikacji używamy **straty 0-1** (która jest zasadniczo tym samym co **dokładność** modelu)lub **straty logistycznej**.

W przypadku perceptronu jednowarstwowego funkcja *f* była zdefiniowana jako funkcja liniowa *f(x)=wx+b* (gdzie *w* jest macierzą wag, *x* jest wektorem cech wejściowych, a *b* jest wektorem biasów). W przypadku różnych architektur sieci neuronowych funkcja ta może przyjmować bardziej złożoną postać.

> W przypadku klasyfikacji często chcemy, aby wyjściem sieci były prawdopodobieństwa odpowiadające poszczególnym klasom. Aby przekształcić dowolne liczby w prawdopodobieństwa (np. znormalizować wyjście), często używamy funkcji **softmax** funkcji &sigma;, a funkcja *f* przyjmuje postać *f(x)=&sigma;(wx+b)*

W definicji *f* powyżej *w* i *b* nazywamy **parametrami** &theta;=⟨*w,b*⟩. Dysponując zbiorem danych ⟨**X**,**Y**⟩, możemy obliczyć łączny błąd dla całego zbioru danych jako funkcję parametrów &theta;.

> ✅ **Celem trenowania sieci neuronowej jest zminimalizowanie błędu przez zmianę parametrów &theta;**

## Optymalizacja metodą spadku gradientu

Istnieje dobrze znana metoda optymalizacji funkcji, nazywana **spadkiem gradientu**. Polega ona na obliczeniu pochodnej (w przypadku wielowymiarowym nazywanej **gradientem**) funkcji straty względem parametrów, a następnie na zmianie parametrów w taki sposób, aby błąd malał. Można to sformalizować następująco:

* Zainicjalizuj parametry losowymi wartościami w<sup>(0)</sup>, b<sup>(0)</sup>
* Wielokrotnie powtarzaj następujący krok:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Podczas trenowania kroki optymalizacji powinny być obliczane z uwzględnieniem całego zbioru danych (pamiętaj, że strata jest obliczana jako suma po wszystkich próbkach treningowych). W praktyce jednak korzystamy z małych części zbioru danych, nazywanych **minipaczkami**, i obliczamy gradienty na podstawie podzbioru danych. Ponieważ za każdym razem podzbiór jest wybierany losowo, metodę tę nazywamy **stochastycznym spadkiem gradientu** (SGD).

## Perceptrony wielowarstwowe i propagacja wsteczna

Jak widzieliśmy powyżej, sieć jednowarstwowa potrafi klasyfikować klasy liniowo separowalne. Aby zbudować bardziej rozbudowany model, możemy połączyć kilka warstw sieci. Matematycznie oznacza to, że funkcja *f* będzie miała bardziej złożoną postać i będzie obliczana w kilku krokach:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tutaj &alpha; jest **nieliniową funkcją aktywacji**, &sigma; jest funkcją softmax, a parametrami są &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algorytm spadku gradientu pozostaje taki sam, ale obliczanie gradientów jest trudniejsze. Korzystając z reguły różniczkowania funkcji złożonej, możemy obliczyć pochodne w następujący sposób:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Reguła różniczkowania funkcji złożonej służy do obliczania pochodnych funkcji straty względem parametrów.

Zauważ, że najbardziej wysunięta w lewo część wszystkich tych wyrażeń jest taka sama, dzięki czemu możemy efektywnie obliczać pochodne, zaczynając od funkcji straty i przechodząc „wstecz” przez graf obliczeniowy. Dlatego metodę trenowania perceptronu wielowarstwowego nazywamy **propagacją wsteczną**, lub „backprop”.



> TODO: źródło ilustracji

> ✅ Omówimy propagację wsteczną znacznie dokładniej na przykładzie w naszym notatniku.  

## Podsumowanie

W tej lekcji stworzyliśmy własną bibliotekę sieci neuronowych i wykorzystaliśmy ją do prostego zadania klasyfikacji dwuwymiarowej.

## 🚀 Wyzwanie

W dołączonym notatniku zaimplementujesz własny framework do tworzenia i trenowania perceptronów wielowarstwowych. Będziesz mieć okazję szczegółowo zobaczyć, jak działają współczesne sieci neuronowe.

Przejdź do notatnika OwnFramework i wykonaj zawarte w nim ćwiczenia.



## Powtórka i samodzielna nauka

Propagacja wsteczna to powszechnie stosowany algorytm w dziedzinach AI i ML, który warto dokładniej poznać

## Zadanie

W tym laboratorium masz użyć frameworka utworzonego w tej lekcji do rozwiązania zadania klasyfikacji odręcznie zapisanych cyfr MNIST.

* Instrukcje
* Notatnik

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->