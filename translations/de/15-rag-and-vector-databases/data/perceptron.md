# Einführung in neuronale Netze: Perzeptron

Einer der ersten Versuche, etwas Ähnliches wie ein modernes neuronales Netz zu implementieren, wurde 1957 von Frank Rosenblatt am Cornell Aeronautical Laboratory unternommen. Es handelte sich um eine Hardware-Implementierung namens „Mark-1“, die primitive geometrische Formen wie Dreiecke, Quadrate und Kreise erkennen sollte.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/de/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/de/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Bilder von Wikipedia

Ein Eingabebild wurde durch ein Fotozellenraster von 20 × 20 dargestellt, sodass das neuronale Netz 400 Eingaben und eine binäre Ausgabe hatte. Ein einfaches Netz enthielt ein Neuron, auch als eine **Schwellwert-Logikeinheit**. Die Gewichte des neuronalen Netzes wirkten wie Potentiometer, die während der Trainingsphase manuell eingestellt werden mussten.

> ✅ Ein Potentiometer ist ein Gerät, mit dem der Benutzer den Widerstand eines Stromkreises einstellen kann.

> Die New York Times schrieb damals über das Perzeptron: *den Embryo eines elektronischen Computers, von dem [the Navy] die Marine erwartet, dass er laufen, sprechen, sehen, schreiben, sich fortpflanzen und sich seiner Existenz bewusst sein kann.*

## Perzeptronmodell

Nehmen wir an, unser Modell hat N Merkmale. In diesem Fall wäre der Eingabevektor ein Vektor der Größe N. Ein Perzeptron ist ein **binäres Klassifikations** modell, d. h. es kann zwischen zwei Klassen von Eingabedaten unterscheiden. Wir nehmen an, dass die Ausgabe unseres Perzeptrons für jeden Eingabevektor x je nach Klasse entweder +1 oder -1 ist. Die Ausgabe wird mit der folgenden Formel berechnet:

y(x) = f(w<sup>T</sup>x)

wobei f eine stufenförmige Aktivierungsfunktion ist

## Das Perzeptron trainieren

Um ein Perzeptron zu trainieren, müssen wir einen Gewichtsvektor w finden, der die meisten Werte korrekt klassifiziert, d. h. das kleinste **Fehler**. Dieser Fehler wird durch das **Perzeptron-Kriterium** folgendermaßen definiert:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

wobei:

* die Summe über diejenigen Trainingsdatenpunkte i gebildet wird, die falsch klassifiziert werden
* x<sub>i</sub> sind die Eingabedaten und t<sub>i</sub> ist für negative bzw. positive Beispiele entweder -1 oder +1.

Dieses Kriterium wird als Funktion der Gewichte w betrachtet und muss minimiert werden. Häufig wird dazu eine Methode namens **Gradientenabstieg** verwendet. Dabei beginnen wir mit einigen Anfangsgewichten w<sup>(0)</sup>und aktualisieren die Gewichte dann bei jedem Schritt gemäß der Formel:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Hier &eta; ist die sogenannte **Lernrate**, und &nabla;E(w) bezeichnet den **Gradienten** von E. Nachdem wir den Gradienten berechnet haben, erhalten wir

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Der Algorithmus in Python sieht folgendermaßen aus:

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

## Fazit

In dieser Lektion hast du das Perzeptron kennengelernt, ein binäres Klassifikationsmodell, und erfahren, wie man es mithilfe eines Gewichtsvektors trainiert.

## 🚀 Herausforderung

Wenn du versuchen möchtest, dein eigenes Perzeptron zu erstellen, probiere dieses Lab auf Microsoft Learn aus, in dem der Azure ML-Designer verwendet wird.


## Rückblick und Selbststudium

Um zu sehen, wie wir das Perzeptron sowohl zur Lösung eines einfachen als auch eines realen Problems einsetzen können, und um weiterzulernen, gehe zum Perzeptron-Notizbuch.

Hier ist außerdem ein interessanter Artikel über Perzeptronen.

## Aufgabe

In dieser Lektion haben wir ein Perzeptron für eine binäre Klassifikationsaufgabe implementiert und damit zwei handgeschriebene Ziffern voneinander unterschieden. In diesem Lab sollst du das Problem der Ziffernklassifikation vollständig lösen, d. h. bestimmen, welche Ziffer am wahrscheinlichsten zu einem gegebenen Bild gehört.

* Anleitung
* Notizbuch

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->