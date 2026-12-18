# Einführung in neuronale Netze. Mehrschichtiges Perzeptron

Im vorherigen Abschnitt haben Sie das einfachste neuronale Netzwerkmodell kennengelernt – das einschichtige Perzeptron, ein lineares Zwei-Klassen-Klassifikationsmodell.

In diesem Abschnitt erweitern wir dieses Modell zu einem flexibleren Rahmen, der uns Folgendes ermöglicht:

* durchführen **Mehrklassenklassifikation** zusätzlich zur Zweiklassenklassifikation
* lösen **Regressionsprobleme** zusätzlich zur Klassifikation
* Klassen trennen, die nicht linear separierbar sind

Außerdem entwickeln wir ein eigenes modulares Framework in Python, mit dem wir verschiedene neuronale Netzwerkarchitekturen erstellen können.

## Formalisierung des maschinellen Lernens

Beginnen wir mit der Formalisierung des Problems des maschinellen Lernens. Angenommen, wir haben einen Trainingsdatensatz **X** mit Bezeichnungen **Y**, und müssen ein Modell *f* erstellen, das möglichst genaue Vorhersagen trifft. Die Qualität der Vorhersagen wird anhand der **Verlustfunktion** &lagran;. Die folgenden Verlustfunktionen werden häufig verwendet:

* Bei einem Regressionsproblem, bei dem wir eine Zahl vorhersagen müssen, können wir den **absoluten Fehler** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|oder den **quadrierten Fehler** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Bei der Klassifikation verwenden wir **den 0-1-Verlust** (der im Wesentlichen dasselbe ist wie die **Genauigkeit** des Modells), oder den **logistischen Verlust**.

Beim einschichtigen Perzeptron war die Funktion *f* als lineare Funktion definiert *f(x)=wx+b* (wobei *w* die Gewichtungsmatrix ist, *x* der Vektor der Eingabemerkmale ist und *b* der Bias-Vektor ist). Bei verschiedenen neuronalen Netzwerkarchitekturen kann diese Funktion eine komplexere Form annehmen.

> Bei Klassifikationsproblemen ist es oft wünschenswert, als Netzwerkausgabe die Wahrscheinlichkeiten der entsprechenden Klassen zu erhalten. Um beliebige Zahlen in Wahrscheinlichkeiten umzuwandeln (z. B. um die Ausgabe zu normalisieren)verwenden wir häufig die **Softmax-** Funktion &sigma;und die Funktion *f* wird zu *f(x)=&sigma;(wx+b)*

In der Definition von *f* oben *w* und *b* werden **Parameter** &theta;=⟨*w,b*⟩. Mit dem Datensatz ⟨**X**,**Y**⟩, können wir den Gesamtfehler über den gesamten Datensatz als Funktion der Parameter berechnen &theta;.

> ✅ **Ziel des Trainings eines neuronalen Netzes ist es, den Fehler durch Variation der Parameter zu minimieren &theta;**

## Gradientenabstiegsoptimierung

Es gibt ein bekanntes Verfahren zur Funktionsoptimierung namens **Gradientenabstieg**. Die Idee ist, dass wir eine Ableitung berechnen können (die im mehrdimensionalen Fall als **Gradient**) der Verlustfunktion bezüglich der Parameter bezeichnet wird, und die Parameter so variieren können, dass der Fehler abnimmt. Dies lässt sich wie folgt formalisieren:

* Initialisiere die Parameter mit einigen Zufallswerten w<sup>(0)</sup>, b<sup>(0)</sup>
* Wiederhole den folgenden Schritt viele Male:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Während des Trainings sollten die Optimierungsschritte unter Berücksichtigung des gesamten Datensatzes berechnet werden (beachte, dass der Verlust als Summe über alle Trainingsbeispiele berechnet wird). Im wirklichen Leben verwenden wir jedoch kleine Teile des Datensatzes, sogenannte **Minibatches**, und berechnen Gradienten anhand einer Teilmenge der Daten. Da die Teilmenge jedes Mal zufällig ausgewählt wird, wird diese Methode **stochastischer Gradientenabstieg genannt** (SGD).

## Mehrschichtige Perzeptronen und Backpropagation

Das einschichtige Netzwerk kann, wie oben gezeigt, linear separierbare Klassen klassifizieren. Um ein leistungsfähigeres Modell zu erstellen, können wir mehrere Netzwerkschichten kombinieren. Mathematisch bedeutet das, dass die Funktion *f* eine komplexere Form hätte und in mehreren Schritten berechnet würde:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Dabei &alpha; ist eine **nichtlineare Aktivierungsfunktion**, &sigma; ist eine Softmax-Funktion, und die Parameter &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Der Gradientenabstiegsalgorithmus bleibt derselbe, aber die Berechnung der Gradienten wird schwieriger. Mithilfe der Kettenregel können wir die Ableitungen wie folgt berechnen:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Die Kettenregel wird verwendet, um die Ableitungen der Verlustfunktion bezüglich der Parameter zu berechnen.

Beachten Sie, dass der linkeste Teil all dieser Ausdrücke derselbe ist. Daher können wir die Ableitungen effizient berechnen, indem wir bei der Verlustfunktion beginnen und rückwärts durch den Berechnungsgraphen gehen. Deshalb wird die Trainingsmethode für ein mehrschichtiges Perzeptron **Backpropagation**, oder „Backprop“ genannt.



> TODO: Bildnachweis

> ✅ In unserem Notebook-Beispiel behandeln wir Backprop noch ausführlicher.  

## Fazit

In dieser Lektion haben wir unsere eigene Bibliothek für neuronale Netze erstellt und sie für eine einfache zweidimensionale Klassifikationsaufgabe verwendet.

## 🚀 Herausforderung

Im zugehörigen Notebook implementieren Sie Ihr eigenes Framework zum Erstellen und Trainieren mehrschichtiger Perzeptronen. Sie können sich im Detail ansehen, wie moderne neuronale Netze funktionieren.

Öffnen Sie das Notebook OwnFramework und bearbeiten Sie es.



## Wiederholung und Selbststudium

Backpropagation ist ein gängiger Algorithmus in KI und maschinellem Lernen, den es sich lohnt, genauer zu studieren

## Aufgabe

In diesem Praktikum sollen Sie das in dieser Lektion erstellte Framework verwenden, um die Klassifikation handgeschriebener Ziffern im MNIST-Datensatz zu lösen.

* Anleitung
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->