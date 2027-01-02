# Einführung in Small Language Models für generative KI für Einsteiger
Generative KI ist ein faszinierendes Gebiet der künstlichen Intelligenz, das sich auf die Entwicklung von Systemen konzentriert, die neue Inhalte generieren können. Diese Inhalte reichen von Texten und Bildern über Musik bis hin zu ganzen virtuellen Umgebungen. Eine der spannendsten Anwendungen generativer KI sind Sprachmodelle.

## Was sind Small Language Models?

Ein Small Language Model (SLM) ist eine verkleinerte Variante eines großen Sprachmodells (LLM), das viele der Architekturprinzipien und Techniken von LLMs nutzt und zugleich einen deutlich geringeren Rechenaufwand aufweist. 

SLMs sind eine Untergruppe von Sprachmodellen, die darauf ausgelegt sind, menschenähnliche Texte zu generieren. Im Gegensatz zu ihren größeren Pendants, wie GPT-4, sind SLMs kompakter und effizienter und eignen sich daher ideal für Anwendungen mit begrenzten Rechenressourcen. Trotz ihrer geringeren Größe können sie weiterhin eine Vielzahl von Aufgaben ausführen. SLMs werden typischerweise durch Komprimierung oder Destillation von LLMs erstellt, wobei ein beträchtlicher Teil der Funktionen und Sprachfähigkeiten des ursprünglichen Modells erhalten bleiben soll. Durch diese Verkleinerung des Modells sinkt dessen Gesamtkomplexität, wodurch SLMs sowohl beim Speicherbedarf als auch beim Rechenaufwand effizienter sind. Trotz dieser Optimierungen können SLMs weiterhin eine Vielzahl von Aufgaben der Verarbeitung natürlicher Sprache ausführen (NLP) Aufgaben:

- Textgenerierung: Erstellen zusammenhängender und kontextuell relevanter Sätze oder Absätze.
- Textvervollständigung: Vorhersagen und Vervollständigen von Sätzen auf Grundlage einer vorgegebenen Eingabeaufforderung.
- Übersetzung: Übertragen von Text aus einer Sprache in eine andere.
- Zusammenfassung: Verdichten langer Texte zu kürzeren, leichter verständlichen Zusammenfassungen.

Allerdings sind dabei im Vergleich zu größeren Pendants gewisse Abstriche bei Leistung und Verständnis möglich. 

## Wie funktionieren Small Language Models?
SLMs werden mit riesigen Textdatenmengen trainiert. Während des Trainings lernen sie Sprachmuster und -strukturen und können dadurch Texte generieren, die sowohl grammatikalisch korrekt als auch kontextuell angemessen sind. Der Trainingsprozess umfasst:

- Datensammlung: Zusammenstellen großer Textdatensätze aus verschiedenen Quellen.
- Vorverarbeitung: Bereinigen und Organisieren der Daten, um sie für das Training vorzubereiten.
- Training: Verwenden von Algorithmen des maschinellen Lernens, um dem Modell das Verstehen und Generieren von Text beizubringen.
- Feinabstimmung: Anpassen des Modells, um seine Leistung bei bestimmten Aufgaben zu verbessern.

Die Entwicklung von SLMs entspricht dem steigenden Bedarf an Modellen, die in Umgebungen mit begrenzten Ressourcen eingesetzt werden können, etwa auf Mobilgeräten oder Edge-Computing-Plattformen, auf denen vollwertige LLMs aufgrund ihres hohen Ressourcenbedarfs möglicherweise nicht praktikabel sind. Indem sie auf Effizienz ausgerichtet sind, schaffen SLMs ein Gleichgewicht zwischen Leistung und Zugänglichkeit und ermöglichen so den breiteren Einsatz in verschiedenen Bereichen.

![SLM](../../../translated_images/de/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Lernziele

In dieser Lektion möchten wir grundlegendes Wissen über SLMs vermitteln und es mit Microsoft Phi-3 verbinden, um verschiedene Szenarien für Textinhalte, Vision und MoE kennenzulernen.

Am Ende dieser Lektion sollten Sie die folgenden Fragen beantworten können:

- Was ist ein SLM?
- Worin unterscheiden sich SLMs und LLMs?
- Was ist die Microsoft-Phi-3/3.5-Familie?
- Wie führt man Inferenz mit der Microsoft-Phi-3/3.5-Familie aus?

Bereit? Dann legen wir los. Die Phi-3/3.5-Vergleiche weiter unten bleiben Lernziele dieser Lektion.
Lernziele. Die [Textdiagnose mit Foundry Local](#foundry-local-text-diagnostic)
prüft ein separates, zwischengespeichertes Phi-Modell; sie umfasst nicht die Vision- oder
Mixture-of-Experts-Übungen.

## Die Unterschiede zwischen Large Language Models (LLMs) und Small Language Models (SLMs)

Sowohl LLMs als auch SLMs beruhen auf den grundlegenden Prinzipien des probabilistischen maschinellen Lernens und folgen ähnlichen Ansätzen bei ihrem Architekturdesign, den Trainingsmethoden, den Datengenerierungsprozessen und den Modellbewertungstechniken. Dennoch unterscheiden sich diese beiden Modelltypen in einigen wichtigen Punkten.

## Anwendungen von Small Language Models

SLMs bieten zahlreiche Anwendungsmöglichkeiten, darunter:

- Chatbots: Bereitstellen von Kundensupport und interaktive Gespräche mit Nutzern.
- Inhaltserstellung: Unterstützung von Autoren durch das Generieren von Ideen oder sogar das Verfassen ganzer Artikelentwürfe.
- Bildung: Unterstützung von Schülern und Studierenden bei Schreibaufgaben oder beim Erlernen neuer Sprachen.
- Barrierefreiheit: Erstellen von Hilfsmitteln für Menschen mit Behinderungen, etwa Text-to-Speech-Systemen.

**Größe**
  
Ein wesentlicher Unterschied zwischen LLMs und SLMs liegt im Umfang der Modelle. LLMs wie ChatGPT (GPT-4)können schätzungsweise 1,76 Billionen Parameter umfassen, während Open-Source-SLMs wie Mistral 7B mit deutlich weniger Parametern – etwa 7 Milliarden – entwickelt werden. Dieser Unterschied ist hauptsächlich auf die Modellarchitektur und die Trainingsprozesse zurückzuführen. ChatGPT verwendet beispielsweise einen Self-Attention-Mechanismus innerhalb eines Encoder-Decoder-Frameworks, während Mistral 7B Sliding-Window-Attention einsetzt, die ein effizienteres Training in einem reinen Decoder-Modell ermöglicht. Diese architektonischen Unterschiede wirken sich maßgeblich auf die Komplexität und Leistung der Modelle aus.

**Verständnis**

SLMs werden typischerweise für den Einsatz in bestimmten Fachgebieten optimiert. Dadurch sind sie hoch spezialisiert, aber möglicherweise nur eingeschränkt in der Lage, ein breites kontextuelles Verständnis über mehrere Wissensbereiche hinweg zu bieten. LLMs hingegen zielen darauf ab, menschliche Intelligenz umfassender nachzubilden. Sie werden mit riesigen, vielfältigen Datensätzen trainiert und sollen sich in verschiedensten Bereichen bewähren, wodurch sie vielseitiger und anpassungsfähiger sind. Folglich eignen sich LLMs besser für ein breiteres Spektrum nachgelagerter Aufgaben, etwa in der Verarbeitung natürlicher Sprache und beim Programmieren.

**Rechenaufwand**

Das Training und die Bereitstellung von LLMs sind ressourcenintensiv und erfordern häufig eine erhebliche Recheninfrastruktur, darunter große GPU-Cluster. Für das Training eines Modells wie ChatGPT von Grund auf können beispielsweise Tausende GPUs über längere Zeiträume erforderlich sein. SLMs sind aufgrund ihrer geringeren Parameterzahl hinsichtlich der benötigten Rechenressourcen zugänglicher. Modelle wie Mistral 7B können auf lokalen Rechnern mit mittelstarken GPUs trainiert und ausgeführt werden, auch wenn das Training weiterhin mehrere Stunden auf mehreren GPUs beansprucht.

**Verzerrungen**

Verzerrungen sind ein bekanntes Problem bei LLMs, das vor allem auf die Trainingsdaten zurückzuführen ist. Diese Modelle nutzen häufig unverarbeitete, frei verfügbare Internetdaten, in denen bestimmte Gruppen möglicherweise unterrepräsentiert oder falsch dargestellt werden. Außerdem können fehlerhafte Kennzeichnungen entstehen oder sprachliche Verzerrungen durch Dialekte, regionale Unterschiede und Grammatikregeln widergespiegelt werden. Darüber hinaus kann die Komplexität der LLM-Architekturen Verzerrungen unbeabsichtigt verstärken, die ohne sorgfältige Feinabstimmung unbemerkt bleiben können. SLMs hingegen werden mit stärker eingegrenzten, domänenspezifischen Datensätzen trainiert und sind daher von Natur aus weniger anfällig für solche Verzerrungen, auch wenn sie nicht vollständig davor geschützt sind.

**Inferenz**

Die geringere Größe von SLMs bietet ihnen einen erheblichen Vorteil bei der Inferenzgeschwindigkeit: Sie können Ausgaben effizient auf lokaler Hardware generieren, ohne umfangreiche parallele Verarbeitung zu benötigen. LLMs erfordern aufgrund ihrer Größe und Komplexität hingegen häufig erhebliche parallele Rechenressourcen, um akzeptable Inferenzzeiten zu erreichen. Mehrere gleichzeitige Nutzer verlangsamen die Antwortzeiten von LLMs zusätzlich, insbesondere bei der Bereitstellung im großen Maßstab.

Zusammenfassend lässt sich sagen: Obwohl LLMs und SLMs beide auf den Grundlagen des maschinellen Lernens beruhen, unterscheiden sie sich erheblich hinsichtlich Modellgröße, Ressourcenbedarf, kontextuellem Verständnis, Anfälligkeit für Verzerrungen und Inferenzgeschwindigkeit. Diese Unterschiede spiegeln ihre jeweilige Eignung für unterschiedliche Anwendungsfälle wider: LLMs sind vielseitiger, benötigen aber viele Ressourcen, während SLMs domänenspezifische Effizienz bei geringerem Rechenaufwand bieten.

***Hinweis: In dieser Lektion stellen wir SLMs anhand von Microsoft Phi-3 / 3.5 als Beispiel vor.***

## Einführung in die Phi-3 / Phi-3.5-Familie

Die Phi-3 / 3.5-Familie konzentriert sich vor allem auf Text-, Vision- und Agenten- (MoE-) Anwendungsszenarien:

### Phi-3 / 3.5 Instruct

Vor allem für Textgenerierung, Chatvervollständigung und die Extraktion von Informationen aus Inhalten usw.

**Phi-3-mini**

Das Sprachmodell mit 3,8B Parametern wurde über Microsoft Foundry angeboten und über Hugging Face und Ollama verbreitet. Das von Microsoft gehostete Angebot wurde inzwischen eingestellt; herunterladbare Gewichte und lokale Laufzeitumgebungen müssen gesondert geprüft werden. Phi-3-Modelle übertreffen Sprachmodelle gleicher und größerer Größe bei wichtigen Benchmarks deutlich (siehe Benchmarkwerte weiter unten; höhere Werte sind besser). Phi-3-mini übertrifft Modelle, die doppelt so groß sind, während Phi-3-small und Phi-3-medium größere Modelle, darunter GPT-3.5, übertreffen.

**Phi-3-small und Phi-3-medium**

Mit nur 7B Parametern übertrifft Phi-3-small GPT-3.5T bei einer Reihe von Sprach-, Schlussfolgerungs-, Programmier- und Mathematik-Benchmarks.

Phi-3-medium setzt diesen Trend mit 14B Parametern fort und übertrifft Gemini 1.0 Pro.

**Phi-3.5-mini**

Man kann es als eine Weiterentwicklung von Phi-3-mini betrachten. Die Anzahl der Parameter bleibt unverändert, aber die Unterstützung mehrerer Sprachen wurde verbessert (unterstützt mehr als 20 Sprachen: Arabisch, Chinesisch, Tschechisch, Dänisch, Niederländisch, Englisch, Finnisch, Französisch, Deutsch, Hebräisch, Ungarisch, Italienisch, Japanisch, Koreanisch, Norwegisch, Polnisch, Portugiesisch, Russisch, Spanisch, Schwedisch, Thai, Türkisch, Ukrainisch) ​​und die Unterstützung für lange Kontexte wurde verbessert.

Phi-3.5-mini mit 3,8B Parametern übertrifft Sprachmodelle gleicher Größe und kann mit Modellen konkurrieren, die doppelt so groß sind.

### Phi-3 / 3.5 Vision

Man kann das Instruct-Modell von Phi-3/3.5 als Phis Fähigkeit zum Verstehen betrachten; Vision gibt Phi Augen, um die Welt zu verstehen.


**Phi-3-Vision**

Phi-3-vision setzt diesen Trend mit nur 4,2B Parametern fort und übertrifft größere Modelle wie Claude-3 Haiku und Gemini 1.0 Pro V bei allgemeinen Aufgaben zum visuellen Schlussfolgern, OCR sowie beim Verstehen von Tabellen und Diagrammen.


**Phi-3.5-Vision**

Phi-3.5-Vision ist ebenfalls eine Weiterentwicklung von Phi-3-Vision und unterstützt zusätzlich mehrere Bilder. Man kann es als Verbesserung der visuellen Fähigkeiten betrachten: Das Modell kann nicht nur Bilder, sondern auch Videos verarbeiten.

Phi-3.5-vision übertrifft größere Modelle wie Claude-3.5 Sonnet und Gemini 1.5 Flash bei Aufgaben rund um OCR sowie dem Verständnis von Tabellen und Diagrammen und liegt bei allgemeinen Aufgaben zum Schlussfolgern über visuelles Wissen gleichauf. Es unterstützt die Eingabe mehrerer Frames, d. h. Schlussfolgerungen auf Grundlage mehrerer Eingabebilder.


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** ermöglicht das Vortraining von Modellen mit deutlich weniger Rechenaufwand. Dadurch lassen sich Modell- oder Datensatzgröße bei gleichem Rechenbudget wie bei einem dichten Modell erheblich steigern. Insbesondere sollte ein MoE-Modell beim Vortraining dieselbe Qualität wie sein dichtes Gegenstück deutlich schneller erreichen.

Phi-3.5-MoE besteht aus 16 Expert-Modulen mit jeweils 3,8B Parametern. Mit nur 6,6B aktiven Parametern erreicht Phi-3.5-MoE ein ähnliches Niveau bei Schlussfolgerungen, Sprachverständnis und Mathematik wie wesentlich größere Modelle.

Wir können das Phi-3/3.5-Familienmodell je nach Szenario verwenden. Anders als LLMs lässt sich Phi-3/3.5-mini oder Phi-3/3.5-Vision auf Edge-Geräten bereitstellen.


## So verwenden Sie Phi-3/3.5-Familienmodelle

Wir möchten Phi-3/3.5 in verschiedenen Szenarien einsetzen. Als Nächstes verwenden wir Phi-3/3.5 für unterschiedliche Szenarien.

![phi3](../../../translated_images/de/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferenz über Cloud-APIs

**Microsoft-Foundry-Modelle**

> **Hinweis:** GitHub Models wurde Ende Juli 2026 eingestellt. [Microsoft-Foundry-Modelle](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ist der direkte Ersatz.

> **Lebenszyklus-Blocker (geprüft am 11. Dezember 2026):** Die gehosteten Angebote für Phi-3/3.5 wurden aus Microsoft Foundry zurückgezogen. Die gehosteten Nachfolgemodelle Phi-4 werden am **17. Januar 2027**, eingestellt und erfüllen daher nicht den Überprüfungsstichtag des Kurses am **11. Juni 2027** . Stellen Sie sie nicht als Ersatz für sechs Monate bereit. Weitere Informationen finden Sie in der [Überprüfung des Anbieterlebenszyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Die folgenden Vergleiche zeigen die ursprünglichen Lehrszenarien und sind keine aktuelle
Bereitstellungsempfehlung. Für herunterladbare Gewichte, lokale Laufzeitumgebungen und das Hosting durch Dritte gelten separate Lizenzen und Supportbedingungen; keiner dieser Ansätze ist durch das
Einstellungsdatum eines von Microsoft gehosteten Angebots
zertifiziert.

- Demo: Vergleich der Auswirkungen von Phi-3-mini und Phi-3.5-mini in chinesischen Szenarien

![phi3](../../../translated_images/de/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/de/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Die Cloud-Übungen zu Text, Vision und MoE bleiben blockiert, bis ein unterstützter Phi
Hostingpfad für den erforderlichen Lernzeitraum bestätigt wurde. Ein reines Textmodell
kann kein Vision-Modell ersetzen, und Inferenz mit einem dichten Modell ist kein Nachweis für
MoE. Das [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
bietet Hintergrundinformationen zur Implementierung, doch auch seine Beispiele müssen anhand der oben genannten Prüfungen zum Lebenszyklus
und zu den Fähigkeiten überprüft werden.


**NVIDIA NIM**

Zusätzlich zum cloudbasierten Katalog der Microsoft-Foundry-Modelle können Sie auch [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) für entsprechende Aufrufe verwenden. Über NVIDIA NIM können Sie die API-Aufrufe der Phi-3/3.5-Familie ausführen. NVIDIA NIM (NVIDIA Inference Microservices) ist eine Reihe beschleunigter Inferenz-Microservices, die Entwicklern helfen, KI-Modelle effizient in verschiedenen Umgebungen bereitzustellen, darunter Clouds, Rechenzentren und Workstations.

Hier sind einige wichtige Funktionen von NVIDIA NIM:

- **Einfache Bereitstellung:** NIM ermöglicht die Bereitstellung von KI-Modellen mit einem einzigen Befehl, sodass sie sich unkompliziert in bestehende Workflows integrieren lassen.
- **Optimierte Leistung:** Es nutzt voroptimierte Inferenz-Engines von NVIDIA wie TensorRT und TensorRT-LLM, um niedrige Latenz und hohen Durchsatz sicherzustellen.
- **Skalierbarkeit:** NIM unterstützt die automatische Skalierung auf Kubernetes und kann dadurch unterschiedliche Workloads effektiv bewältigen.
- **Sicherheit und Kontrolle:** Unternehmen können die Kontrolle über ihre Daten und Anwendungen behalten, indem sie NIM-Microservices auf ihrer eigenen verwalteten Infrastruktur selbst hosten.
- **Standard-APIs:** NIM bietet branchenübliche APIs, mit denen sich KI-Anwendungen wie Chatbots, KI-Assistenten und mehr einfach erstellen und integrieren lassen.

NIM ist Teil von NVIDIA AI Enterprise, dessen Ziel es ist, die Bereitstellung und den operativen Einsatz von KI-Modellen zu vereinfachen und sicherzustellen, dass sie effizient auf NVIDIA-GPUs ausgeführt werden.

- Demo: Phi-3.5-Vision-API mit NVIDIA NIM aufrufen  [[Klicken Sie auf diesen Link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5 lokal ausführen
Inferenz bezeichnet bei Phi-3 oder einem anderen Sprachmodell wie GPT-3 den Vorgang, Antworten oder Vorhersagen auf Grundlage der empfangenen Eingabe zu generieren. Wenn Sie Phi-3 eine Eingabeaufforderung oder Frage stellen, nutzt es sein trainiertes neuronales Netzwerk, um durch die Analyse von Mustern und Beziehungen in den Trainingsdaten die wahrscheinlichste und relevanteste Antwort abzuleiten.

**Hugging Face Transformers**
Hugging Face Transformers ist eine leistungsstarke Bibliothek für die Verarbeitung natürlicher Sprache (NLP) und andere Aufgaben des maschinellen Lernens. Hier sind einige wichtige Punkte dazu:

1. **Vortrainierte Modelle**: Sie bietet Tausende vortrainierter Modelle, die für verschiedene Aufgaben wie Textklassifizierung, Erkennung benannter Entitäten, Beantwortung von Fragen, Zusammenfassung, Übersetzung und Textgenerierung verwendet werden können.

2. **Interoperabilität von Frameworks**: Die Bibliothek unterstützt mehrere Deep-Learning-Frameworks, darunter PyTorch, TensorFlow und JAX. So können Sie ein Modell in einem Framework trainieren und in einem anderen verwenden.

3. **Multimodale Funktionen**: Neben NLP unterstützt Hugging Face Transformers auch Aufgaben im Bereich Computer Vision (z. B. Bildklassifizierung, Objekterkennung) und Audioverarbeitung (z. B. Spracherkennung, Audioklassifizierung).

4. **Benutzerfreundlichkeit**: Die Bibliothek bietet APIs und Tools zum einfachen Herunterladen und Feinabstimmen von Modellen und ist damit sowohl für Anfänger als auch für Experten zugänglich.

5. **Community und Ressourcen**: Hugging Face verfügt über eine lebendige Community und eine umfangreiche Dokumentation, Tutorials und Anleitungen, die Nutzern den Einstieg und die optimale Nutzung der Bibliothek erleichtern.
[offizielle Dokumentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) oder ihr [GitHub-Repository](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dies ist die am häufigsten verwendete Methode, erfordert jedoch auch GPU-Beschleunigung. Schließlich sind für Szenarien wie Vision und MoE viele Berechnungen erforderlich, die auf einer CPU sehr langsam wären, wenn sie nicht quantisiert würden.


- Demo: Phi-3.5-Instruct mit Transformer aufrufen [Klicken Sie auf diesen Link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-Vision mit Transformer aufrufen [Klicken Sie auf diesen Link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Phi-3.5-MoE mit Transformer aufrufen [Klicken Sie auf diesen Link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ist eine Plattform, die das Ausführen großer Sprachmodelle erleichtern soll (LLMs) lokal auf Ihrem Rechner. Sie unterstützt verschiedene Modelle wie Llama 3.1, Phi 3, Mistral und Gemma 2. Die Plattform vereinfacht den Prozess, indem sie Modellgewichte, Konfiguration und Daten in einem einzigen Paket bündelt. So können Nutzer einfacher eigene Modelle anpassen und erstellen. Ollama ist für macOS, Linux und Windows verfügbar. Es ist ein hervorragendes Tool, wenn Sie LLMs ausprobieren oder bereitstellen möchten, ohne auf Cloud-Dienste angewiesen zu sein. Ollama ist der direkteste Weg; Sie müssen lediglich den folgenden Befehl ausführen.


```bash

ollama run phi3.5

```

### Foundry Local-Textdiagnose

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) führt
Inferenz auf Ihrer eigenen Hardware aus, ohne Cloud-Abonnement oder Modell-API-Schlüssel.
Die Erstinstallation, das Herunterladen von Modellen und das Herunterladen von Execution Providern erfordern
eine Netzwerkverbindung und genügend Speicherplatz. Ein **Execution Provider** ist die
Laufzeitkomponente, die das Modell auf einer CPU, GPU oder NPU ausführt.

Diese optionale Diagnose wurde mit CLI **0.14.0** und der zwischengespeicherten CPU
Variante **`Phi-4-mini-instruct-generic-cpu:5`**. Sowohl CLI- als auch OpenAI-SDK-Anfragen
lieferten Text. Die [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
und [REST-API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
befinden sich in der Vorschau: Ihre Dokumentation erlaubt unangekündigte, inkompatible Änderungen.
**Ein Supportzeitraum von sechs Monaten ist nicht verifiziert.** Betrachten Sie dies als aktuelle Text-
Diagnose, nicht als Abschluss dieser Lektion oder Ersatz für Cloud-Labs.

Installieren Sie die Laufzeit mithilfe des [Foundry Local-Einrichtungsleitfadens](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Führen Sie Folgendes auf Ihrem nativen Rechner aus, nicht in Codespaces oder einem Dev-
Container. In CLI 0.14.0 prüfen Sie den vorhandenen Server und das ausgewählte Modell:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Wenn kein Server läuft, starten Sie ihn mit `foundry server start`. Wenn das ausgewählte
Modell nicht zwischengespeichert ist, prüfen Sie zunächst dessen Lizenz, Downloadgröße und unterstützte
Hardware. Das Herunterladen ist ein separater, ausdrücklich auszuführender Vorgang:

```shell
foundry model download phi-4-mini
```

Sobald das Modell zwischengespeichert ist, testen Sie eine kurze Anfrage. Damit wird die Generierung geprüft, nicht die
Genauigkeit oder Supportdauer des Modells:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Verwenden Sie anschließend die Python-Umgebung des Kurses mit dem installierten `openai` Paket.
Führen Sie im Stammverzeichnis des Repositorys die [Python-Diagnose](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Das Skript liest die aktuelle Loopback-Adresse des Servers und die tatsächliche, von der CLI
ausgewählte Modell-ID aus. Es lädt kein Modell herunter, startet keinen Server und verwendet keine Cloud-
Zugangsdaten. Der Port kann sich zwischen Ausführungen ändern; kopieren Sie daher keine alte Adresse.
Wenn das ausgewählte Modell nicht zwischengespeichert oder der Server nicht bereit ist, wird der Vorgang mit einer
Erklärung abgebrochen.

Foundry Local verwendet `/v1/chat/completions` hier, nicht den Cloud-
`/openai/v1/responses` Weg. Der Platzhalter-Schlüssel ist nur für die OpenAI-
Client-Schnittstelle erforderlich; es handelt sich nicht um ein Azure-Geheimnis. Ein bloßer Austausch des Endpunkts
kann die Responses-Verlaufs-, Embeddings-, Bild-, gehosteten Agenten- oder
Feinabstimmungsübungen des Kurses nicht portieren. In dieser Diagnose wurde keine lokale Vision-, MoE- oder Toolausführungsübung
validiert.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) ist ein plattformübergreifender Beschleuniger für Inferenz und Training im maschinellen Lernen. ONNX Runtime for Generative AI (GENAI) ist ein leistungsstarkes Tool, mit dem generative KI-Modelle effizient auf verschiedenen Plattformen ausgeführt werden können. 

## Was ist ONNX Runtime?
ONNX Runtime ist ein Open-Source-Projekt, das eine leistungsstarke Inferenz von Machine-Learning-Modellen ermöglicht. Es unterstützt Modelle im Open Neural Network Exchange (ONNX) -Format, einem Standard zur Darstellung von Machine-Learning-Modellen. ONNX Runtime kann schnellere Kundenerlebnisse und geringere Kosten ermöglichen und unterstützt Modelle aus Deep-Learning-Frameworks wie PyTorch und TensorFlow/Keras sowie aus klassischen Machine-Learning-Bibliotheken wie scikit-learn, LightGBM, XGBoost usw. ONNX Runtime ist mit verschiedenen Hardwarekomponenten, Treibern und Betriebssystemen kompatibel und bietet optimale Leistung, indem es, sofern verfügbar, neben Graphoptimierungen und -transformationen auch Hardwarebeschleuniger nutzt.

## Was ist generative KI?
Generative KI bezeichnet KI-Systeme, die auf Grundlage ihrer Trainingsdaten neue Inhalte wie Texte, Bilder oder Musik erzeugen können. Beispiele sind Sprachmodelle wie GPT-3 und Bildgenerierungsmodelle wie Stable Diffusion. Die ONNX Runtime for GenAI-Bibliothek stellt die generative KI-Schleife für ONNX-Modelle bereit, einschließlich Inferenz mit ONNX Runtime, Logits-Verarbeitung, Suche und Sampling sowie Verwaltung des KV-Caches.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI erweitert die Funktionen von ONNX Runtime um die Unterstützung generativer KI-Modelle. Hier sind einige wichtige Funktionen:

- **Breite Plattformunterstützung:** Es funktioniert auf verschiedenen Plattformen, darunter Windows, Linux, macOS, Android und iOS.
- **Modellunterstützung:** Es unterstützt viele beliebte generative KI-Modelle, etwa LLaMA, GPT-Neo, BLOOM und weitere.
- **Leistungsoptimierung:** Es umfasst Optimierungen für verschiedene Hardwarebeschleuniger wie NVIDIA-GPUs, AMD-GPUs und mehr2.
- **Benutzerfreundlichkeit:** Es bietet APIs zur einfachen Integration in Anwendungen, mit denen sich mit minimalem Code Texte, Bilder und andere Inhalte generieren lassen
- Benutzer können eine hochstufige generate() Methode aufrufen oder jede Iteration des Modells in einer Schleife ausführen, wobei jeweils ein Token generiert und optional die Generierungsparameter innerhalb der Schleife aktualisiert werden.
- ONNX Runtime unterstützt außerdem Greedy-/Beam Search sowie TopP- und TopK-Sampling zur Generierung von Token-Sequenzen und eine integrierte Logits-Verarbeitung wie Wiederholungsstrafen. Benutzerdefinierte Bewertungsfunktionen lassen sich ebenfalls einfach hinzufügen.

## Erste Schritte
Führen Sie die folgenden Schritte aus, um mit ONNX Runtime for GENAI zu beginnen:

### ONNX Runtime installieren:
```Python
pip install onnxruntime
```
### Die Generative AI Extensions installieren:
```Python
pip install onnxruntime-genai
```

### Ein Modell ausführen: Hier ist ein einfaches Beispiel in Python:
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
### Demo: ONNX Runtime GenAI zum Aufrufen von Phi-3.5-Vision verwenden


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


**Sonstiges**

Zusätzlich zu den Referenzmethoden ONNX Runtime, Ollama und Foundry Local können wir auch Referenzimplementierungen für quantisierte Modelle anhand der von verschiedenen Herstellern bereitgestellten Modellreferenzmethoden erstellen. Dazu gehören etwa das Apple-MLX-Framework mit Apple Metal, Qualcomm QNN mit NPU und Intel OpenVINO mit CPU/GPU usw. Weitere Inhalte finden Sie auch im [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mehr

Wir haben die Grundlagen der Phi-3-/3.5-Familie kennengelernt, doch um mehr über SLM zu erfahren, benötigen wir weiteres Wissen. Antworten finden Sie im Phi-3 Cookbook. Wenn Sie mehr erfahren möchten, besuchen Sie bitte das [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->