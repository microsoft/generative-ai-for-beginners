# Einführung in Small Language Models für generative KI für Einsteiger
Generative KI ist ein faszinierendes Gebiet der künstlichen Intelligenz, das sich auf die Entwicklung von Systemen konzentriert, die neue Inhalte erzeugen können. Diese Inhalte reichen von Texten und Bildern über Musik bis hin zu ganzen virtuellen Umgebungen. Eine der spannendsten Anwendungen generativer KI sind Sprachmodelle.

## Was sind Small Language Models?

Ein Small Language Model (SLM) ist eine verkleinerte Variante eines großen Sprachmodells (LLM), bei der viele Architekturprinzipien und Techniken von LLMs zum Einsatz kommen, der Rechenaufwand jedoch deutlich geringer ist. 

SLMs sind eine Untergruppe von Sprachmodellen, die menschenähnliche Texte erzeugen sollen. Anders als ihre größeren Pendants wie GPT-4 sind SLMs kompakter und effizienter und eignen sich daher ideal für Anwendungen mit begrenzten Rechenressourcen. Trotz ihrer geringeren Größe können sie weiterhin verschiedene Aufgaben ausführen. SLMs werden in der Regel durch Komprimieren oder Destillieren von LLMs erstellt, um einen wesentlichen Teil der Funktionalität und Sprachfähigkeiten des ursprünglichen Modells beizubehalten. Durch die geringere Modellgröße sinkt die Gesamtkomplexität, wodurch SLMs sowohl hinsichtlich des Speicherbedarfs als auch des Rechenaufwands effizienter sind. Trotz dieser Optimierungen können SLMs weiterhin ein breites Spektrum an Aufgaben der Verarbeitung natürlicher Sprache (NLP) ausführen:

- Textgenerierung: Erzeugen zusammenhängender und kontextbezogener Sätze oder Absätze.
- Textvervollständigung: Vorhersagen und Vervollständigen von Sätzen anhand einer vorgegebenen Eingabe.
- Übersetzung: Übertragen von Text aus einer Sprache in eine andere.
- Zusammenfassung: Verdichten längerer Texte zu kürzeren, leichter verständlichen Zusammenfassungen.

Dies geht im Vergleich zu größeren Pendants mit gewissen Abstrichen bei der Leistung oder der Tiefe des Verständnisses einher. 

## Wie funktionieren Small Language Models?
SLMs werden mit riesigen Mengen an Textdaten trainiert. Während des Trainings lernen sie Sprachmuster und -strukturen und können so Texte erzeugen, die sowohl grammatikalisch korrekt als auch kontextuell passend sind. Der Trainingsprozess umfasst:

- Datensammlung: Zusammenstellen großer Textdatensätze aus verschiedenen Quellen.
- Vorverarbeitung: Bereinigen und Organisieren der Daten, damit sie sich für das Training eignen.
- Training: Einsatz von Algorithmen des maschinellen Lernens, um dem Modell das Verstehen und Erzeugen von Text beizubringen.
- Feinabstimmung: Anpassen des Modells, um seine Leistung bei bestimmten Aufgaben zu verbessern.

Die Entwicklung von SLMs entspricht dem steigenden Bedarf an Modellen, die in Umgebungen mit begrenzten Ressourcen eingesetzt werden können, etwa auf Mobilgeräten oder Edge-Computing-Plattformen, wo LLMs in voller Größe aufgrund ihres hohen Ressourcenbedarfs möglicherweise ungeeignet sind. Indem SLMs auf Effizienz ausgerichtet werden, schaffen sie ein Gleichgewicht zwischen Leistung und Zugänglichkeit und ermöglichen so den breiteren Einsatz in verschiedenen Bereichen.

![slm](../../../translated_images/de/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Lernziele

In dieser Lektion möchten wir Wissen über SLMs vermitteln und dieses anhand von Microsoft Phi-3 auf verschiedene Szenarien mit Textinhalten, Vision und MoE anwenden.

Am Ende dieser Lektion sollten Sie die folgenden Fragen beantworten können:

- Was ist ein SLM?
- Worin unterscheiden sich SLMs und LLMs?
- Was ist die Microsoft-Phi-3/3.5-Familie?
- Wie führt man Inferenz mit der Microsoft-Phi-3/3.5-Familie aus?

Bereit? Dann legen wir los.

## Die Unterschiede zwischen großen Sprachmodellen (LLMs) und Small Language Models (SLMs)

Sowohl LLMs als auch SLMs beruhen auf grundlegenden Prinzipien des probabilistischen maschinellen Lernens und folgen ähnlichen Ansätzen bei Architekturentwurf, Trainingsmethoden, Datengenerierung und Modellbewertung. Dennoch unterscheiden sich diese beiden Modelltypen in mehreren wesentlichen Punkten.

## Anwendungen von Small Language Models

SLMs können in vielen Bereichen eingesetzt werden, darunter:

- Chatbots: Bereitstellen von Kundensupport und dialogorientierte Interaktion mit Nutzern.
- Inhaltserstellung: Unterstützung von Autoren durch das Generieren von Ideen oder sogar das Verfassen ganzer Artikel.
- Bildung: Unterstützung von Schülern bei Schreibaufgaben oder beim Erlernen neuer Sprachen.
- Barrierefreiheit: Entwicklung von Hilfsmitteln für Menschen mit Behinderungen, etwa Text-zu-Sprache-Systeme.

**Größe**
  
Ein wesentlicher Unterschied zwischen LLMs und SLMs liegt in der Größe der Modelle. LLMs wie ChatGPT (GPT-4)können schätzungsweise 1,76 Billionen Parameter umfassen, während Open-Source-SLMs wie Mistral 7B mit deutlich weniger Parametern – etwa 7 Milliarden – entwickelt wurden. Dieser Unterschied ist vor allem auf Abweichungen in der Modellarchitektur und den Trainingsprozessen zurückzuführen. ChatGPT verwendet beispielsweise einen Self-Attention-Mechanismus in einem Encoder-Decoder-Framework, während Mistral 7B Sliding-Window-Attention nutzt, die ein effizienteres Training in einem reinen Decoder-Modell ermöglicht. Diese architektonischen Unterschiede haben erhebliche Auswirkungen auf die Komplexität und Leistung der Modelle.

**Verständnis**

SLMs werden in der Regel für bestimmte Fachbereiche optimiert. Dadurch sind sie hoch spezialisiert, können aber nur eingeschränkt ein umfassendes kontextuelles Verständnis über verschiedene Wissensgebiete hinweg bieten. LLMs hingegen zielen darauf ab, menschliche Intelligenz umfassender nachzubilden. Sie werden mit umfangreichen, vielfältigen Datensätzen trainiert und sind darauf ausgelegt, in unterschiedlichsten Bereichen gute Leistungen zu erbringen. Dadurch sind sie vielseitiger und anpassungsfähiger. Folglich eignen sich LLMs besser für ein breiteres Spektrum nachgelagerter Aufgaben, etwa der Verarbeitung natürlicher Sprache und der Programmierung.

**Rechenleistung**

Training und Bereitstellung von LLMs sind ressourcenintensive Prozesse, die oft eine umfangreiche Recheninfrastruktur erfordern, darunter große GPU-Cluster. Um ein Modell wie ChatGPT von Grund auf zu trainieren, wären beispielsweise über längere Zeiträume Tausende von GPUs nötig. SLMs sind aufgrund ihrer geringeren Parameterzahl leichter zugänglich, was die benötigten Rechenressourcen betrifft. Modelle wie Mistral 7B lassen sich auf lokalen Rechnern mit mittelstarker GPU-Ausstattung trainieren und ausführen, auch wenn das Training auf mehreren GPUs noch immer mehrere Stunden in Anspruch nimmt.

**Voreingenommenheit**

Voreingenommenheit ist ein bekanntes Problem bei LLMs, das hauptsächlich auf die verwendeten Trainingsdaten zurückzuführen ist. Diese Modelle stützen sich häufig auf unverarbeitete, frei verfügbare Daten aus dem Internet, in denen bestimmte Gruppen möglicherweise unterrepräsentiert oder falsch dargestellt werden. Außerdem können fehlerhafte Kennzeichnungen vorkommen oder sprachliche Verzerrungen einfließen, die durch Dialekte, regionale Unterschiede und Grammatikregeln geprägt sind. Die Komplexität der LLM-Architekturen kann Voreingenommenheit zudem unbeabsichtigt verstärken, wenn sie nicht durch sorgfältige Feinabstimmung erkannt wird. SLMs werden dagegen mit stärker eingegrenzten, fachspezifischen Datensätzen trainiert und sind daher grundsätzlich weniger anfällig für solche Verzerrungen, auch wenn sie nicht vollständig davor geschützt sind.

**Inferenz**

Die geringere Größe von SLMs bietet ihnen bei der Inferenz einen erheblichen Geschwindigkeitsvorteil: Sie können Ausgaben effizient auf lokaler Hardware erzeugen, ohne dass umfangreiche parallele Verarbeitung erforderlich ist. LLMs hingegen benötigen aufgrund ihrer Größe und Komplexität oft beträchtliche parallele Rechenressourcen, um akzeptable Inferenzzeiten zu erreichen. Bei mehreren gleichzeitigen Nutzern verlängern sich die Antwortzeiten von LLMs zusätzlich, insbesondere bei groß angelegten Bereitstellungen.

Zusammenfassend lässt sich sagen: Obwohl LLMs und SLMs beide auf den Grundlagen des maschinellen Lernens beruhen, unterscheiden sie sich deutlich hinsichtlich Modellgröße, Ressourcenbedarf, kontextuellem Verständnis, Anfälligkeit für Voreingenommenheit und Inferenzgeschwindigkeit. Diese Unterschiede machen sie für verschiedene Anwendungsfälle geeignet: LLMs sind vielseitiger, benötigen aber mehr Ressourcen, während SLMs fachspezifische Effizienz bei geringerem Rechenaufwand bieten.

***Hinweis: In dieser Lektion stellen wir SLMs anhand von Microsoft Phi-3 / 3.5 vor.***

## Vorstellung der Phi-3 / 3.5-Familie

Die Phi-3 / 3.5-Familie ist vor allem auf Text, Vision und Agenten (MoE) szenarien ausgerichtet:

### Phi-3 / 3.5 Instruct

Vor allem für Textgenerierung, Chatvervollständigung und die Extraktion von Informationen aus Inhalten usw.

**Phi-3-mini**

Das Sprachmodell mit 3,8B Parametern ist über Microsoft Foundry, Hugging Face und Ollama verfügbar. Phi-3-Modelle übertreffen Sprachmodelle ähnlicher und größerer Größe bei wichtigen Benchmarks deutlich (Benchmarkwerte siehe unten; höhere Werte sind besser). Phi-3-mini übertrifft Modelle mit der doppelten Größe, während Phi-3-small und Phi-3-medium größere Modelle, darunter GPT-3.5, übertreffen.

**Phi-3-small und medium**

Mit nur 7B Parametern übertrifft Phi-3-small GPT-3.5T bei einer Vielzahl von Benchmarks für Sprache, Schlussfolgerungen, Programmierung und Mathematik.

Phi-3-medium setzt diesen Trend mit 14B Parametern fort und übertrifft Gemini 1.0 Pro.

**Phi-3.5-mini**

Man kann es als Weiterentwicklung von Phi-3-mini betrachten. Die Parameterzahl bleibt unverändert, aber die Unterstützung mehrerer Sprachen wurde verbessert (Unterstützung für mehr als 20 Sprachen: Arabisch, Chinesisch, Tschechisch, Dänisch, Niederländisch, Englisch, Finnisch, Französisch, Deutsch, Hebräisch, Ungarisch, Italienisch, Japanisch, Koreanisch, Norwegisch, Polnisch, Portugiesisch, Russisch, Spanisch, Schwedisch, Thai, Türkisch und Ukrainisch) ​​und die Unterstützung für lange Kontextfenster wurde verbessert.

Phi-3.5-mini mit 3,8B Parametern übertrifft Sprachmodelle derselben Größe und erreicht ein ähnliches Niveau wie Modelle mit der doppelten Größe.

### Phi-3 / 3.5 Vision

Man kann das Instruct-Modell von Phi-3/3.5 als Fähigkeit von Phi verstehen, Inhalte zu erfassen, während Vision Phi Augen verleiht, um die Welt zu verstehen.


**Phi-3-Vision**

Phi-3-vision setzt diesen Trend mit nur 4,2B Parametern fort und übertrifft größere Modelle wie Claude-3 Haiku und Gemini 1.0 Pro V bei allgemeinen visuellen Schlussfolgerungsaufgaben, OCR sowie dem Verständnis von Tabellen und Diagrammen.


**Phi-3.5-Vision**

Phi-3.5-Vision ist ebenfalls eine Weiterentwicklung von Phi-3-Vision und bietet zusätzlich Unterstützung für mehrere Bilder. Man kann es als Verbesserung der visuellen Fähigkeiten verstehen: Das Modell kann nicht nur Bilder, sondern auch Videos sehen.

Phi-3.5-vision übertrifft bei Aufgaben zu OCR sowie zum Verständnis von Tabellen und Diagrammen größere Modelle wie Claude-3.5 Sonnet und Gemini 1.5 Flash und liegt bei allgemeinen Aufgaben zum visuellen Schlussfolgern auf Augenhöhe. Es unterstützt die Eingabe mehrerer Einzelbilder, sodass Schlussfolgerungen anhand mehrerer Eingabebilder gezogen werden können.


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** ermöglicht es, Modelle mit deutlich geringerem Rechenaufwand vorzutrainieren. Das bedeutet, dass sich die Größe des Modells oder des Datensatzes bei gleichem Rechenbudget wie für ein dichtes Modell erheblich steigern lässt. Insbesondere sollte ein MoE-Modell während des Vortrainings wesentlich schneller dieselbe Qualität wie sein dichtes Gegenstück erreichen.

Phi-3.5-MoE umfasst 16 Expertenmodule mit jeweils 3,8B Parametern. Mit nur 6,6B aktiven Parametern erreicht Phi-3.5-MoE bei Schlussfolgerungen, Sprachverständnis und Mathematik ein ähnliches Niveau wie deutlich größere Modelle.

Wir können das Phi-3/3.5-Familienmodell für verschiedene Szenarien verwenden. Anders als ein LLM können Sie Phi-3/3.5-mini oder Phi-3/3.5-Vision auf Edge-Geräten bereitstellen.


## So verwenden Sie die Phi-3/3.5-Familienmodelle

Wir möchten Phi-3/3.5 in verschiedenen Szenarien einsetzen. Als Nächstes verwenden wir Phi-3/3.5 für unterschiedliche Szenarien.

![phi3](../../../translated_images/de/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferenz über Cloud-APIs

**Microsoft Foundry Models**

> **Hinweis:** GitHub Models wurde Ende Juli 2026 eingestellt. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ist der direkte Ersatz.

> **Hinweis:** Die gesamte Phi-3/3.5-Familie (Instruct-, Vision- und MoE-Varianten) wurde am 30.08.2025 aus dem Katalog von Microsoft Foundry Models entfernt. Verwenden Sie `Phi-4` (Instruct) oder `Phi-4-mini-instruct` stattdessen — die folgenden Beispiele für Phi-3/3.5 funktionieren weiterhin über Hugging Face, Ollama, ONNX Runtime und NVIDIA NIM.

Microsoft Foundry Models bietet jetzt die Nachfolgemodelle Phi-4. Verwenden Sie `Phi-4` oder `Phi-4-mini-instruct` anstelle der eingestellten Phi-3/3.5-Modelle, wenn Sie den Beispielen für Cloud-APIs folgen.

- Demo: Vergleich der Ergebnisse von Phi-3-mini und Phi-3.5-mini in chinesischen Anwendungsszenarien

![phi3](../../../translated_images/de/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/de/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Wenn Sie Vision- (multimodale) Modelle in der Cloud verwenden möchten, nutzen Sie die derzeit verfügbaren `Phi-4-multimodal-instruct` über Microsoft Foundry anstelle der eingestellten Phi-3/3.5-Vision-Modelle. Für Textaufgaben verwenden Sie `Phi-4` oder `Phi-4-mini-instruct`. Das Phi-3.5-MoE-Modell wurde aus Microsoft Foundry entfernt. Verwenden Sie daher die anderen in dieser Lektion beschriebenen Möglichkeiten (zum Beispiel Hugging Face) wenn Sie damit experimentieren möchten. Weitere Informationen dazu, wie Phi-Modelle über Microsoft Foundry aufgerufen werden, finden Sie im Phi Cookbook [Klicken Sie auf diesen Link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Zusätzlich zum cloudbasierten Katalog von Microsoft Foundry Models können Sie auch [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) für entsprechende Aufrufe verwenden. Auf NVIDIA NIM können Sie die API-Aufrufe für die Phi-3/3.5-Familie ausführen. NVIDIA NIM (NVIDIA Inference Microservices) ist eine Sammlung beschleunigter Inferenz-Microservices, mit denen Entwickler KI-Modelle effizient in verschiedenen Umgebungen bereitstellen können, darunter Clouds, Rechenzentren und Workstations.

Hier sind einige wichtige Funktionen von NVIDIA NIM:

- **Einfache Bereitstellung:** Mit NIM lassen sich KI-Modelle mit einem einzigen Befehl bereitstellen. Dadurch können sie problemlos in bestehende Workflows integriert werden.
- **Optimierte Leistung:** NIM nutzt voroptimierte Inferenz-Engines von NVIDIA wie TensorRT und TensorRT-LLM, um niedrige Latenz und hohen Durchsatz sicherzustellen.
- **Skalierbarkeit:** NIM unterstützt Autoscaling auf Kubernetes und kann dadurch unterschiedliche Workloads effektiv bewältigen.
- **Sicherheit und Kontrolle:** Unternehmen können die Kontrolle über ihre Daten und Anwendungen behalten, indem sie NIM-Microservices auf ihrer eigenen verwalteten Infrastruktur selbst hosten.
- **Standard-APIs:** NIM bietet branchenübliche APIs, mit denen sich KI-Anwendungen wie Chatbots, KI-Assistenten und mehr einfach erstellen und integrieren lassen.

NIM ist Teil von NVIDIA AI Enterprise, dessen Ziel es ist, die Bereitstellung und den operativen Einsatz von KI-Modellen zu vereinfachen und sicherzustellen, dass sie effizient auf NVIDIA-GPUs ausgeführt werden.

- Demo: NVIDIA NIM zum Aufruf von Phi-3.5-Vision-API verwenden  [[Diesen Link anklicken](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5 lokal ausführen
Inferenz bezeichnet bei Phi-3 oder einem anderen Sprachmodell wie GPT-3 den Vorgang, Antworten oder Vorhersagen anhand der Eingabe zu generieren. Wenn Sie Phi-3 eine Eingabeaufforderung oder Frage geben, verwendet das Modell sein trainiertes neuronales Netzwerk, um durch die Analyse von Mustern und Zusammenhängen in den Trainingsdaten die wahrscheinlichste und relevanteste Antwort abzuleiten.

**Hugging Face Transformer**
Hugging Face Transformers ist eine leistungsstarke Bibliothek für die Verarbeitung natürlicher Sprache (NLP) und weitere Aufgaben des maschinellen Lernens. Hier einige wichtige Punkte dazu:

1. **Vortrainierte Modelle**: Die Bibliothek bietet Tausende vortrainierte Modelle für verschiedene Aufgaben wie Textklassifizierung, Erkennung benannter Entitäten, Beantwortung von Fragen, Zusammenfassung, Übersetzung und Textgenerierung.

2. **Interoperabilität zwischen Frameworks**: Die Bibliothek unterstützt mehrere Deep-Learning-Frameworks, darunter PyTorch, TensorFlow und JAX. So können Sie ein Modell in einem Framework trainieren und in einem anderen verwenden.

3. **Multimodale Funktionen**: Neben NLP unterstützt Hugging Face Transformers auch Aufgaben im Bereich Computer Vision (z. B. Bildklassifizierung, Objekterkennung) und Audioverarbeitung (z. B. Spracherkennung, Audioklassifizierung).

4. **Einfache Nutzung**: Die Bibliothek bietet APIs und Tools zum einfachen Herunterladen und Feinabstimmen von Modellen und ist damit sowohl für Anfänger als auch für Experten zugänglich.

5. **Community und Ressourcen**: Hugging Face verfügt über eine lebendige Community sowie umfangreiche Dokumentationen, Tutorials und Anleitungen, die Nutzerinnen und Nutzern den Einstieg erleichtern und dabei helfen, die Bibliothek optimal zu nutzen.
[offizielle Dokumentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) oder ihr [GitHub-Repository](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dies ist die am häufigsten verwendete Methode, erfordert aber auch GPU-Beschleunigung. Schließlich erfordern Szenarien wie Vision und MoE zahlreiche Berechnungen, die auf einer CPU sehr langsam ausgeführt werden, wenn die Modelle nicht quantisiert sind.


- Demo: Transformer zum Aufruf von Phi-3.5-Instruct verwenden [Diesen Link anklicken](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Transformer zum Aufruf von Phi-3.5-Vision verwenden [Diesen Link anklicken](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Transformer zum Aufruf von Phi-3.5-MoE verwenden [Diesen Link anklicken](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ist eine Plattform, die das lokale Ausführen großer Sprachmodelle (LLMs) auf Ihrem Computer erleichtert. Sie unterstützt verschiedene Modelle wie Llama 3.1, Phi 3, Mistral und Gemma 2. Die Plattform vereinfacht den Prozess, indem sie Modellgewichte, Konfiguration und Daten in einem einzigen Paket bündelt. So können Nutzerinnen und Nutzer ihre eigenen Modelle einfacher anpassen und erstellen. Ollama ist für macOS, Linux und Windows verfügbar. Es ist ein großartiges Tool, wenn Sie mit LLMs experimentieren oder sie bereitstellen möchten, ohne auf Cloud-Dienste angewiesen zu sein. Ollama ist der direkteste Weg: Sie müssen nur den folgenden Befehl ausführen.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ist Microsofts Offline-Laufzeitumgebung für die Ausführung von Modellen wie Phi direkt auf Ihrer eigenen Hardware – ohne Azure-Abonnement, API-Schlüssel oder Netzwerkverbindung. Sie wählt automatisch den besten verfügbaren Ausführungsanbieter (NPU, GPU oder CPU) aus und stellt einen OpenAI-kompatiblen Endpunkt bereit. Dadurch kann vorhandener Code für das `openai`/Azure AI Inference SDK mit minimalen Änderungen darauf zugreifen. In der [Foundry Local-Dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) erfahren Sie, wie Sie loslegen.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Oder verwenden Sie das SDK direkt in Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime für GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) ist ein plattformübergreifender Beschleuniger für Inferenz und Training im maschinellen Lernen. ONNX Runtime für generative KI (GENAI) ist ein leistungsstarkes Tool, mit dem sich generative KI-Modelle effizient auf verschiedenen Plattformen ausführen lassen. 

## Was ist ONNX Runtime?
ONNX Runtime ist ein Open-Source-Projekt, das leistungsstarke Inferenz für Modelle des maschinellen Lernens ermöglicht. Es unterstützt Modelle im Format Open Neural Network Exchange (ONNX), einem Standard zur Darstellung von Modellen des maschinellen Lernens. Die Inferenz mit ONNX Runtime ermöglicht schnellere Kundenerlebnisse und geringere Kosten. Unterstützt werden Modelle aus Deep-Learning-Frameworks wie PyTorch und TensorFlow/Keras sowie aus klassischen Bibliotheken für maschinelles Lernen wie scikit-learn, LightGBM, XGBoost usw. ONNX Runtime ist mit verschiedenen Hardwarekomponenten, Treibern und Betriebssystemen kompatibel und bietet optimale Leistung, indem es gegebenenfalls Hardwarebeschleuniger zusammen mit Graphoptimierungen und -transformationen nutzt.

## Was ist generative KI?
Generative KI bezeichnet KI-Systeme, die auf Grundlage ihrer Trainingsdaten neue Inhalte wie Texte, Bilder oder Musik erzeugen können. Beispiele sind Sprachmodelle wie GPT-3 und Bildgenerierungsmodelle wie Stable Diffusion. Die ONNX Runtime for GenAI-Bibliothek stellt die Generative-KI-Schleife für ONNX-Modelle bereit, einschließlich Inferenz mit ONNX Runtime, Logits-Verarbeitung, Suche und Sampling sowie Verwaltung des KV-Caches.

## ONNX Runtime für GENAI
ONNX Runtime für GENAI erweitert die Funktionen von ONNX Runtime, um generative KI-Modelle zu unterstützen. Hier sind einige wichtige Funktionen:

- **Umfangreiche Plattformunterstützung:** Die Software funktioniert auf verschiedenen Plattformen, darunter Windows, Linux, macOS, Android und iOS.
- **Modellunterstützung:** Sie unterstützt viele beliebte generative KI-Modelle wie LLaMA, GPT-Neo, BLOOM und mehr.
- **Leistungsoptimierung:** Sie umfasst Optimierungen für verschiedene Hardwarebeschleuniger wie NVIDIA-GPUs, AMD-GPUs und mehr2.
- **Einfache Nutzung:** Sie bietet APIs zur einfachen Integration in Anwendungen, mit denen Sie mit minimalem Code Texte, Bilder und andere Inhalte generieren können
- Nutzerinnen und Nutzer können eine hochrangige Methode generate() aufrufen oder jede Modelliteration in einer Schleife ausführen, dabei jeweils ein Token generieren und optional die Generierungsparameter innerhalb der Schleife aktualisieren.
- ONNX Runtime unterstützt außerdem Greedy-/Beam Search sowie TopP- und TopK-Sampling zur Generierung von Token-Sequenzen und eine integrierte Logits-Verarbeitung wie Wiederholungsstrafen. Auch benutzerdefinierte Bewertungen lassen sich einfach hinzufügen.

## Erste Schritte
Führen Sie die folgenden Schritte aus, um mit ONNX Runtime für GENAI zu beginnen:

### ONNX Runtime installieren:
```Python
pip install onnxruntime
```
### Die Erweiterungen für generative KI installieren:
```Python
pip install onnxruntime-genai
```

### Ein Modell ausführen: Hier ein einfaches Beispiel in Python:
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
### Demo: ONNX Runtime GenAI zum Aufruf von Phi-3.5-Vision verwenden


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


**Weitere**

Zusätzlich zu den Referenzmethoden von ONNX Runtime, Ollama und Foundry Local können wir auch auf Grundlage der von verschiedenen Herstellern bereitgestellten Modellreferenzmethoden die Referenzimplementierung quantisierter Modelle abschließen. Dazu gehören beispielsweise das Apple-MLX-Framework mit Apple Metal, Qualcomm QNN mit NPU, Intel OpenVINO mit CPU/GPU usw. Weitere Inhalte finden Sie im [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mehr

Wir haben die Grundlagen der Phi-3/3.5-Familie kennengelernt. Um mehr über SLM zu erfahren, benötigen wir jedoch weitere Kenntnisse. Die Antworten finden Sie im Phi-3 Cookbook. Wenn Sie mehr erfahren möchten, besuchen Sie das [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->