# Frameworks für neuronale Netze

Wie wir bereits gelernt haben, müssen wir zwei Dinge tun, um neuronale Netze effizient trainieren zu können:

* Operationen auf Tensoren ausführen, z. B. multiplizieren, addieren und Funktionen wie Sigmoid oder Softmax berechnen
* Die Gradienten aller Ausdrücke berechnen, um eine Optimierung mittels Gradientenabstieg durchzuführen



Während die `numpy` Bibliothek den ersten Teil übernehmen kann, brauchen wir einen Mechanismus zur Berechnung von Gradienten. In unserem Framework, das wir im vorherigen Abschnitt entwickelt haben, mussten wir alle Ableitungsfunktionen manuell in der `backward` Methode programmieren, die die Backpropagation durchführt. Im Idealfall sollte ein Framework uns die Möglichkeit geben, Gradienten von *beliebigen Ausdrücken* zu berechnen, die wir definieren können.

Ein weiterer wichtiger Punkt ist, Berechnungen auf einer GPU oder anderen spezialisierten Recheneinheiten wie einer TPU ausführen zu können. Das Training tiefer neuronaler Netze erfordert *sehr viele* Berechnungen, und es ist sehr wichtig, diese Berechnungen auf GPUs parallelisieren zu können.

> ✅ Der Begriff „parallelisieren“ bedeutet, Berechnungen auf mehrere Geräte zu verteilen.

Die beiden derzeit beliebtesten Frameworks für neuronale Netze sind TensorFlow und PyTorch. Beide bieten eine Low-Level-API für Operationen mit Tensoren auf CPU und GPU. Zusätzlich zur Low-Level-API gibt es auch eine High-Level-API, die entsprechend Keras und PyTorch Lightning heißt.

Low-Level-API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
High-Level-API| Keras| PyTorch

**Low-Level-APIs** ermöglichen es in beiden Frameworks, sogenannte **Berechnungsgraphen**. Dieser Graph legt fest, wie die Ausgabe berechnet wird (in der Regel die Verlustfunktion) für die gegebenen Eingabeparameter. Wenn eine GPU verfügbar ist, kann die Berechnung auf ihr ausgeführt werden. Es gibt Funktionen, mit denen sich dieser Berechnungsgraph ableiten und Gradienten berechnen lassen, die dann zur Optimierung der Modellparameter verwendet werden können.

**High-Level-APIs** betrachten neuronale Netze weitgehend als **Folge von Schichten**, und erleichtern den Aufbau der meisten neuronalen Netze erheblich. Um das Modell zu trainieren, müssen normalerweise die Daten vorbereitet und anschließend eine `fit` Funktion aufgerufen werden, die diese Aufgabe übernimmt.

Mit der High-Level-API lassen sich typische neuronale Netze sehr schnell erstellen, ohne sich um viele Details kümmern zu müssen. Gleichzeitig bietet die Low-Level-API deutlich mehr Kontrolle über den Trainingsprozess und wird deshalb häufig in der Forschung eingesetzt, wenn mit neuen Architekturen für neuronale Netze gearbeitet wird.

Wichtig ist auch zu verstehen, dass beide APIs gemeinsam verwendet werden können. So kann man beispielsweise mithilfe der Low-Level-API eine eigene Architektur für eine Netzwerkschicht entwickeln und sie anschließend in einem größeren Netzwerk verwenden, das mit der High-Level-API erstellt und trainiert wurde. Oder man kann ein Netzwerk mithilfe der High-Level-API als Folge von Schichten definieren und dann eine eigene Trainingsschleife auf niedriger Ebene verwenden, um die Optimierung durchzuführen. Beide APIs basieren auf denselben grundlegenden Konzepten und sind so konzipiert, dass sie gut zusammenarbeiten.

## Lernen

In diesem Kurs bieten wir die meisten Inhalte sowohl für PyTorch als auch für TensorFlow an. Du kannst dein bevorzugtes Framework auswählen und nur die entsprechenden Notebooks durcharbeiten. Wenn du dir nicht sicher bist, für welches Framework du dich entscheiden sollst, lies einige Diskussionen im Internet über **PyTorch vs. TensorFlow**. Du kannst dir auch beide Frameworks ansehen, um ein besseres Verständnis zu bekommen.

Wo immer möglich, verwenden wir der Einfachheit halber High-Level-APIs. Wir glauben jedoch, dass es wichtig ist, zu verstehen, wie neuronale Netze von Grund auf funktionieren. Deshalb beginnen wir zunächst mit der Low-Level-API und Tensoren. Wenn du aber schnell loslegen möchtest und nicht viel Zeit mit dem Erlernen dieser Details verbringen willst, kannst du diese Abschnitte überspringen und direkt mit den Notebooks zur High-Level-API beginnen.

## ✍️ Übungen: Frameworks

Setze dein Lernen mit den folgenden Notebooks fort:

Low-Level-API | TensorFlow+Keras-Notebook | PyTorch
--------------|-------------------------------------|--------------------------------
High-Level-API| Keras | *PyTorch Lightning*

Nachdem wir uns mit den Frameworks vertraut gemacht haben, wollen wir den Begriff der Überanpassung noch einmal wiederholen.

# Überanpassung

Überanpassung ist ein äußerst wichtiges Konzept im maschinellen Lernen, und es ist sehr wichtig, es richtig zu verstehen!

Betrachten wir das folgende Problem, fünf Punkte anzunähern (dargestellt durch `x` in den folgenden Diagrammen):

!linear | überangepasst
-------------------------|--------------------------
**Lineares Modell, 2 Parameter** | **Nichtlineares Modell, 7 Parameter**
Trainingsfehler = 5,3 | Trainingsfehler = 0
Validierungsfehler = 5,1 | Validierungsfehler = 20

* Links sehen wir eine gute Annäherung durch eine gerade Linie. Da die Anzahl der Parameter angemessen ist, erfasst das Modell die Verteilung der Punkte richtig.
* Rechts ist das Modell zu leistungsfähig. Da wir nur 5 Punkte haben und das Modell über 7 Parameter verfügt, kann es so angepasst werden, dass es durch alle Punkte verläuft und der Trainingsfehler somit 0 beträgt. Dadurch kann das Modell jedoch das richtige Muster in den Daten nicht erkennen, weshalb der Validierungsfehler sehr hoch ist.

Es ist sehr wichtig, ein ausgewogenes Verhältnis zwischen der Komplexität des Modells (der Anzahl der Parameter) und der Anzahl der Trainingsbeispiele zu finden.

## Warum Überanpassung auftritt

  * Zu wenige Trainingsdaten
  * Zu leistungsfähiges Modell
  * Zu viel Rauschen in den Eingabedaten

## Überanpassung erkennen

Wie du dem obigen Diagramm entnehmen kannst, lässt sich eine Überanpassung an einem sehr niedrigen Trainingsfehler und einem hohen Validierungsfehler erkennen. Normalerweise beginnen während des Trainings sowohl der Trainings- als auch der Validierungsfehler zu sinken. Ab einem bestimmten Punkt kann der Validierungsfehler jedoch aufhören zu sinken und wieder ansteigen. Das ist ein Anzeichen für eine Überanpassung und ein Hinweis darauf, dass wir das Training an diesem Punkt wahrscheinlich beenden sollten (oder zumindest einen Snapshot des Modells erstellen sollten).

Überanpassung

## Überanpassung verhindern

Wenn du feststellst, dass eine Überanpassung auftritt, kannst du Folgendes tun:

 * Die Menge der Trainingsdaten erhöhen
 * Die Komplexität des Modells verringern
 * Eine Regularisierungstechnik wie Dropout verwenden, die wir später behandeln werden.

## Überanpassung und Bias-Varianz-Abwägung

Überanpassung ist eigentlich ein Sonderfall eines allgemeineren statistischen Problems, der sogenannten Bias-Varianz-Abwägung. Betrachtet man die möglichen Fehlerquellen in unserem Modell, lassen sich zwei Fehlertypen unterscheiden:

* **Bias-Fehler** entstehen, wenn unser Algorithmus den Zusammenhang zwischen den Trainingsdaten nicht richtig erfassen kann. Das kann daran liegen, dass unser Modell nicht leistungsfähig genug ist (**Unteranpassung**).
* **Varianzfehler**, entstehen, wenn das Modell das Rauschen in den Eingabedaten anstelle sinnvoller Zusammenhänge approximiert (**Überanpassung**).

Während des Trainings nimmt der Bias-Fehler ab (während unser Modell lernt, die Daten zu approximieren), und der Varianzfehler nimmt zu. Es ist wichtig, das Training zu beenden – entweder manuell (wenn wir eine Überanpassung erkennen) oder automatisch (durch Einführung von Regularisierung) – um eine Überanpassung zu verhindern.

## Zusammenfassung

In dieser Lektion hast du die Unterschiede zwischen den verschiedenen APIs der beiden beliebtesten KI-Frameworks, TensorFlow und PyTorch, kennengelernt. Außerdem hast du ein sehr wichtiges Thema behandelt: die Überanpassung.

## 🚀 Herausforderung

In den zugehörigen Notebooks findest du am Ende „Aufgaben“. Arbeite die Notebooks durch und erledige die Aufgaben.

## Wiederholung und Selbststudium

Recherchiere zu den folgenden Themen:

- TensorFlow
- PyTorch
- Überanpassung

Stelle dir die folgenden Fragen:

- Was ist der Unterschied zwischen TensorFlow und PyTorch?
- Was ist der Unterschied zwischen Überanpassung und Unteranpassung?

## Aufgabe

In diesem Labor sollst du zwei Klassifikationsprobleme mit vollständig verbundenen Netzwerken mit einer oder mehreren Schichten lösen und dabei PyTorch oder TensorFlow verwenden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->