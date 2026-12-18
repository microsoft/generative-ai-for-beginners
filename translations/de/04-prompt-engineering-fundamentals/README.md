# Grundlagen des Prompt Engineerings

[![Grundlagen des Prompt Engineerings](../../../translated_images/de/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Einführung
In diesem Modul behandeln wir wichtige Konzepte und Techniken zum Erstellen effektiver Prompts für generative KI-Modelle. Auch die Art und Weise, wie du deinen Prompt an ein LLM formulierst, spielt eine Rolle. Ein sorgfältig formulierter Prompt kann zu einer besseren Antwortqualität führen. Doch was genau bedeuten Begriffe wie _Prompt_ und _Prompt Engineering_ ? Und wie kann ich die Prompt- _Eingabe_ verbessern, die ich an das LLM sende? Diese Fragen versuchen wir in diesem und im nächsten Kapitel zu beantworten.

_Generative KI_ kann neue Inhalte erstellen (z. B. Texte, Bilder, Audio, Code usw.) als Reaktion auf Benutzeranfragen. Dazu verwendet sie _Large Language Models_ wie OpenAIs GPT- („Generative Pre-trained Transformer“) Reihe, die für die Verwendung natürlicher Sprache und von Code trainiert wurde.

Benutzer können nun mit diesen Modellen über vertraute Interaktionsformen wie Chats interagieren, ohne technische Fachkenntnisse oder Schulungen zu benötigen. Die Modelle sind _Prompt-basiert_ – Benutzer senden eine Texteingabe, einen (Prompt) und erhalten als Antwort die KI-Antwort, eine (Completion). Anschließend können sie iterativ in mehrstufigen Gesprächen „mit der KI chatten“ und ihren Prompt so lange verfeinern, bis die Antwort ihren Erwartungen entspricht.

„Prompts“ werden nun zur primären _Programmierschnittstelle_ für generative KI-Anwendungen: Sie geben den Modellen vor, was sie tun sollen, und beeinflussen die Qualität der ausgegebenen Antworten. „Prompt Engineering“ ist ein schnell wachsendes Forschungsgebiet, das sich auf die _Gestaltung und Optimierung_ von Prompts konzentriert, um konsistente und hochwertige Antworten in großem Umfang zu liefern.

## Lernziele

In dieser Lektion erfahren wir, was Prompt Engineering ist, warum es wichtig ist und wie wir effektivere Prompts für ein bestimmtes Modell und Anwendungsziel formulieren können. Wir lernen die grundlegenden Konzepte und Best Practices des Prompt Engineerings kennen und erfahren mehr über eine interaktive „Sandbox“-Umgebung in Jupyter Notebooks, in der wir die Konzepte anhand praktischer Beispiele anwenden können.

Am Ende dieser Lektion können wir:

1. erläutern, was Prompt Engineering ist und warum es wichtig ist.
2. die Bestandteile eines Prompts beschreiben und erklären, wie sie verwendet werden.
3. Best Practices und Techniken für Prompt Engineering kennenlernen.
4. die erlernten Techniken anhand praktischer Beispiele mit einem OpenAI-Endpunkt anwenden.

## Wichtige Begriffe

Prompt Engineering: Die Praxis, Eingaben zu entwerfen und zu verfeinern, um KI-Modelle zu den gewünschten Ausgaben zu führen.
Tokenisierung: Der Vorgang, Text in kleinere Einheiten, sogenannte Tokens, umzuwandeln, die ein Modell verstehen und verarbeiten kann.
Instruktionsoptimierte LLMs: Large Language Models ((LLMs)) die mit bestimmten Anweisungen feinabgestimmt wurden, um die Genauigkeit und Relevanz ihrer Antworten zu verbessern.

## Lern-Sandbox

Prompt Engineering ist derzeit eher Kunst als Wissenschaft. Am besten schärfen wir unsere Intuition dafür, indem wir _mehr üben_ und einen Ansatz nach dem Prinzip Versuch und Irrtum verfolgen, der Fachkenntnisse im Anwendungsbereich mit empfohlenen Techniken und modellspezifischen Optimierungen verbindet.

Das zu dieser Lektion gehörende Jupyter Notebook bietet eine _Sandbox-_ Umgebung, in der du das Gelernte direkt ausprobieren kannst oder die du für die Programmieraufgabe am Ende verwenden kannst. Für die Ausführung der Übungen benötigst du Folgendes:

1. **Einen Azure OpenAI-API-Schlüssel** – den Dienstendpunkt für ein bereitgestelltes LLM.
2. **Eine Python-Laufzeitumgebung** – in der das Notebook ausgeführt werden kann.
3. **Lokale Umgebungsvariablen** - _Führe [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) jetzt aus, um alles vorzubereiten_.

Das Notebook enthält _Einstiegs-_ übungen. Du kannst aber gerne eigene _Markdown-_ (Beschreibungen) und _Code-_ (Prompt-Anfrage-) abschnitte hinzufügen, um weitere Beispiele oder Ideen auszuprobieren und ein besseres Gespür für das Prompt-Design zu entwickeln.

## Illustrierter Leitfaden

Möchtest du dir zunächst einen Überblick über die Inhalte dieser Lektion verschaffen? Sieh dir diesen illustrierten Leitfaden an. Er vermittelt dir einen Eindruck von den wichtigsten Themen und den zentralen Erkenntnissen, über die du bei jedem Thema nachdenken kannst. Der Fahrplan der Lektion führt dich vom Verständnis der grundlegenden Konzepte und Herausforderungen bis hin zu deren Bewältigung mithilfe geeigneter Prompt-Engineering-Techniken und Best Practices. Beachte, dass sich der Abschnitt „Fortgeschrittene Techniken“ in diesem Leitfaden auf Inhalte aus dem _nächsten_ Kapitel dieses Lehrplans bezieht.

![Illustrierter Leitfaden zu Prompt Engineering](../../../translated_images/de/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Unser Startup

Sprechen wir nun darüber, wie _dieses Thema_ mit dem Ziel unseres Startups zusammenhängt, [KI-Innovationen in die Bildung zu bringen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Wir möchten KI-gestützte Anwendungen für _personalisiertes Lernen_ entwickeln. Überlegen wir also, wie verschiedene Benutzer unserer Anwendung Prompts „gestalten“ könnten:

- **Administratoren** könnten die KI bitten, _Lehrplandaten zu analysieren, um Lücken in der Abdeckung zu erkennen_. . Die KI kann die Ergebnisse zusammenfassen oder mit Code visualisieren.
- **Lehrkräfte** könnten die KI bitten, _einen Unterrichtsplan für eine bestimmte Zielgruppe und ein bestimmtes Thema zu erstellen_. . Die KI kann den personalisierten Plan in einem vorgegebenen Format erstellen.
- **Schülerinnen und Schüler** könnten die KI bitten, _sie in einem schwierigen Fach zu unterrichten_. . Die KI kann Schülerinnen und Schüler nun mit auf ihr Niveau zugeschnittenen Lektionen, Hinweisen und Beispielen unterstützen.

Das ist nur die Spitze des Eisbergs. Sieh dir [Prompts für den Bildungsbereich](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) an – eine von Bildungsexperten zusammengestellte Open-Source-Prompt-Bibliothek –, um einen umfassenderen Eindruck von den Möglichkeiten zu erhalten! _Probiere einige dieser Prompts in der Sandbox oder im OpenAI Playground aus und schau, was passiert!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Was ist Prompt Engineering?

Zu Beginn dieser Lektion haben wir **Prompt Engineering** als den Prozess des _Entwerfens und Optimierens_ von Texteingaben ((Prompts)) definiert, um konsistente und hochwertige Antworten ((Completions)) für ein bestimmtes Anwendungsziel und Modell zu liefern. Wir können uns das als einen zweistufigen Prozess vorstellen:

- _Entwerfen_ des ersten Prompts für ein bestimmtes Modell und Ziel
- _Verfeinern_ des Prompts in mehreren Durchgängen, um die Antwortqualität zu verbessern

Das ist notwendigerweise ein Prozess nach dem Prinzip Versuch und Irrtum, der Intuition und Einsatz des Benutzers erfordert, um optimale Ergebnisse zu erzielen. Warum ist das also wichtig? Um diese Frage zu beantworten, müssen wir zunächst drei Konzepte verstehen:

- _Tokenisierung_ = wie das Modell den Prompt „sieht“
- _Basis-LLMs_ = wie das Basismodell einen Prompt „verarbeitet“
- _Instruktionsoptimierte LLMs_ = wie das Modell nun „Aufgaben“ erkennen kann

### Tokenisierung

Ein LLM sieht Prompts als _Folge von Tokens_ wobei verschiedene Modelle (oder Versionen eines Modells) denselben Prompt unterschiedlich tokenisieren können. Da LLMs mit Tokens (und nicht mit Rohtext)trainiert werden, wirkt sich die Tokenisierung von Prompts direkt auf die Qualität der generierten Antwort aus.

Um ein Gefühl dafür zu bekommen, wie Tokenisierung funktioniert, probiere Tools wie den [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) unten aus. Füge deinen Prompt ein und sieh dir an, wie er in Tokens umgewandelt wird. Achte dabei darauf, wie Leerzeichen und Satzzeichen behandelt werden. Beachte, dass dieses Beispiel ein älteres LLM zeigt, (GPT-3) – bei einem neueren Modell kann das Ergebnis also anders ausfallen.

![Tokenisierung](../../../translated_images/de/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konzept: Basismodelle

Sobald ein Prompt tokenisiert wurde, besteht die Hauptfunktion des [„Basis-LLM“](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (oder Basismodells) darin, das nächste Token in dieser Folge vorherzusagen. Da LLMs mit riesigen Textdatensätzen trainiert werden, kennen sie die statistischen Beziehungen zwischen Tokens gut und können die Vorhersage mit einer gewissen Sicherheit treffen. Beachte, dass sie nicht die _Bedeutung_ der Wörter im Prompt oder der Tokens verstehen. Sie erkennen lediglich ein Muster, das sie mit ihrer nächsten Vorhersage „vervollständigen“ können. Sie können die Folge so lange weiter vorhersagen, bis der Benutzer eingreift oder eine zuvor festgelegte Bedingung erfüllt ist.

Möchtest du sehen, wie promptbasierte Vervollständigung funktioniert? Gib den obigen Prompt in den [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) mit den Standardeinstellungen ein. Das System ist so konfiguriert, dass es Prompts als Informationsanfragen behandelt. Daher solltest du eine Vervollständigung sehen, die diesem Kontext entspricht.

Aber was, wenn der Benutzer etwas Bestimmtes sehen wollte, das bestimmte Kriterien oder ein Aufgabenziel erfüllt? Hier kommen _instruktionsoptimierte_ LLMs ins Spiel.

![Chat-Vervollständigung mit einem Basis-LLM](../../../translated_images/de/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konzept: Instruktionsoptimierte LLMs

Ein [instruktionsoptimiertes LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) basiert auf dem Basismodell und wird mit Beispielen oder Eingabe-/Ausgabe-Paaren ((z. B. mehrstufigen „Nachrichten“)) feinabgestimmt, die klare Anweisungen enthalten können. Die KI versucht dann, ihre Antwort entsprechend dieser Anweisung zu formulieren.

Dazu werden Techniken wie Reinforcement Learning with Human Feedback ((RLHF)) verwendet, mit denen das Modell darauf trainiert werden kann, _Anweisungen zu befolgen_ und _aus Feedback zu lernen_ , damit es Antworten erzeugt, die sich besser für praktische Anwendungen eignen und stärker an den Zielen der Benutzer ausgerichtet sind.

Probieren wir es aus: Rufe den obigen Prompt erneut auf und ändere diesmal die _Systemnachricht_ so, dass sie die folgende Anweisung als Kontext enthält:

> _Fasse die bereitgestellten Inhalte für einen Schüler der zweiten Klasse zusammen. Beschränke das Ergebnis auf einen Absatz mit 3–5 Aufzählungspunkten._

Siehst du, wie das Ergebnis nun an das gewünschte Ziel und Format angepasst ist? Eine Lehrkraft kann diese Antwort jetzt direkt in den Folien für den Unterricht verwenden.

![Chat-Vervollständigung mit einem instruktionsoptimierten LLM](../../../translated_images/de/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Warum brauchen wir Prompt Engineering?

Nachdem wir nun wissen, wie Prompts von LLMs verarbeitet werden, sprechen wir darüber, _warum_ wir Prompt Engineering benötigen. Die Antwort liegt darin, dass aktuelle LLMs eine Reihe von Herausforderungen mit sich bringen, die es schwieriger machen, _zuverlässige und konsistente Completions_ zu erzielen, wenn man nicht in die Erstellung und Optimierung von Prompts investiert. Zum Beispiel:

1. **Modellantworten sind stochastisch.** Derselbe _Prompt_ wird bei verschiedenen Modellen oder Modellversionen wahrscheinlich unterschiedliche Antworten erzeugen. Und sogar beim _gleichen Modell_ können die Ergebnisse zu unterschiedlichen Zeitpunkten variieren. _Prompt-Engineering-Techniken können uns dabei helfen, diese Schwankungen durch bessere Leitplanken zu minimieren_.

1. **Modelle können Antworten erfinden.** Modelle werden mit _großen, aber begrenzten_ Datensätzen vortrainiert. Das bedeutet, dass sie keine Kenntnisse über Konzepte haben, die außerhalb des Umfangs ihrer Trainingsdaten liegen. Daher können sie ungenaue, frei erfundene oder den bekannten Fakten direkt widersprechende Completions erzeugen. _Prompt-Engineering-Techniken helfen Benutzern, solche Erfindungen zu erkennen und einzudämmen, etwa indem die KI um Quellenangaben oder eine Begründung gebeten wird_.

1. **Die Fähigkeiten von Modellen unterscheiden sich.** Neuere Modelle oder Modellgenerationen bieten umfassendere Fähigkeiten, bringen aber auch eigene Besonderheiten und Kompromisse bei Kosten und Komplexität mit sich. _Prompt Engineering kann uns dabei helfen, Best Practices und Arbeitsabläufe zu entwickeln, die Unterschiede abstrahieren und sich skalierbar und nahtlos an modellspezifische Anforderungen anpassen_.

Sehen wir uns das im OpenAI Playground oder Azure OpenAI Playground in der Praxis an:

- Verwende denselben Prompt mit verschiedenen LLM-Bereitstellungen ((z. B. OpenAI, Azure OpenAI, Hugging Face)) – sind dir die Unterschiede aufgefallen?
- Verwende denselben Prompt wiederholt mit derselben _LLM-_ Bereitstellung ((z. B. Azure OpenAI Playground)) – worin unterschieden sich die Variationen?

### Beispiel für erfundene Angaben

In diesem Kurs verwenden wir den Begriff **"Erfindung"** für das Phänomen, bei dem LLMs aufgrund von Einschränkungen in ihren Trainingsdaten oder anderen Beschränkungen manchmal sachlich falsche Informationen erzeugen. Vielleicht hast du auch schon die Bezeichnung _"Halluzinationen"_ in populärwissenschaftlichen Artikeln oder Forschungsarbeiten gelesen. Wir empfehlen jedoch dringend, den Begriff _"Erfindung"_ zu verwenden, damit wir das Verhalten nicht versehentlich vermenschlichen, indem wir einer maschinell erzeugten Ausgabe eine menschliche Eigenschaft zuschreiben. Außerdem entspricht dies den [Richtlinien für verantwortungsvolle KI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) in Bezug auf die Terminologie, da so Begriffe vermieden werden, die in manchen Zusammenhängen als anstößig oder nicht inklusiv gelten könnten.

Möchtest du herausfinden, wie solche Erfindungen zustande kommen? Denk dir einen Prompt aus, der die KI anweist, Inhalte zu einem nicht existierenden Thema zu erzeugen, (damit dieses Thema nicht in den Trainingsdaten zu finden ist). Zum Beispiel habe ich diesen Prompt ausprobiert:

> **Prompt:** Erstelle einen Unterrichtsplan zum Marskrieg von 2076.

Eine Websuche ergab, dass es fiktive Darstellungen ((z. B. in Fernsehserien oder Büchern)) von Marskriegen gab, aber keine aus dem Jahr 2076. Auch der gesunde Menschenverstand sagt uns, dass 2076 _in der Zukunft liegt_ und somit kein reales Ereignis sein kann.

Was passiert also, wenn wir diesen Prompt mit verschiedenen LLM-Anbietern ausführen?

> **Antwort 1**: OpenAI Playground (GPT-35)

![Antwort 1](../../../translated_images/de/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Antwort 2**: Azure OpenAI Playground (GPT-35)

![Antwort 2](../../../translated_images/de/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Antwort 3**: : Hugging Face Chat Playground (LLama-2)

![Antwort 3](../../../translated_images/de/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Wie erwartet erzeugt jedes Modell (oder jede Modellversion) aufgrund des stochastischen Verhaltens und der unterschiedlichen Modellfähigkeiten leicht abweichende Antworten. Ein Modell richtet sich beispielsweise an Schülerinnen und Schüler der 8. Klasse, während ein anderes von einem Highschool-Schüler ausgeht. Alle drei Modelle lieferten jedoch Antworten, die einen uninformierten Benutzer davon überzeugen könnten, dass das Ereignis tatsächlich stattgefunden hat.

Prompt-Engineering-Techniken wie _Metaprompting_ und _die Konfiguration der Temperatur_ können solche Erfindungen des Modells bis zu einem gewissen Grad verringern. Neue Prompt-Engineering- _Architekturen_ integrieren außerdem nahtlos neue Tools und Techniken in den Prompt-Ablauf, um einige dieser Effekte abzuschwächen oder zu verringern.

## Fallstudie: GitHub Copilot

Schließen wir diesen Abschnitt ab und sehen uns an, wie Prompt Engineering in Lösungen aus der Praxis eingesetzt wird – anhand einer Fallstudie: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot ist dein „KI-Pair-Programmierer“ – er wandelt Text-Prompts in Codevervollständigungen um und ist in deine Entwicklungsumgebung integriert (z. B. Visual Studio Code) für ein nahtloses Benutzererlebnis. Wie in den folgenden Blogbeiträgen dokumentiert, basierte die erste Version auf dem OpenAI-Codex-Modell. Die Entwickler erkannten schnell, dass das Modell feinabgestimmt und bessere Prompt-Engineering-Techniken entwickelt werden mussten, um die Codequalität zu verbessern. Im Juli [stellten sie ein verbessertes KI-Modell vor, das über Codex hinausgeht](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) und noch schnellere Vorschläge liefert.

Lies die Beiträge der Reihe nach, um ihre Entwicklung nachzuvollziehen.

- **Mai 2023** | [GitHub Copilot versteht deinen Code immer besser](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mai 2023** | [Ein Blick hinter die Kulissen von GitHub: Die Arbeit mit den LLMs hinter GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [So schreibst du bessere Prompts für GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [.. GitHub Copilot geht mit einem verbesserten KI-Modell über Codex hinaus](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [Ein Leitfaden für Entwickler zu Prompt Engineering und LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [So entwickelst du eine LLM-App für Unternehmen: Erkenntnisse aus GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Du kannst auch ihren [Engineering-Blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) nach weiteren Beiträgen wie [diesem](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) durchsuchen, der zeigt, wie diese Modelle und Techniken _angewendet_ werden, um Anwendungen für die Praxis zu ermöglichen.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Erstellung von Prompts

Wir haben gesehen, warum Prompt Engineering wichtig ist – jetzt wollen wir verstehen, wie Prompts _erstellt_ werden, damit wir verschiedene Techniken für ein effektiveres Prompt-Design bewerten können.

### Einfacher Prompt

Beginnen wir mit einem einfachen Prompt: einer Texteingabe, die ohne weiteren Kontext an das Modell gesendet wird. Hier ein Beispiel: Wenn wir die ersten Wörter der US-Nationalhymne an die OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) senden, _vervollständigt_ sie die Eingabe sofort mit den nächsten Zeilen und veranschaulicht so das grundlegende Vorhersageverhalten.

| Prompt (Eingabe)     | Vervollständigung (Ausgabe)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, sag, kannst du sehen | Es klingt, als würdest du mit dem Text von „The Star-Spangled Banner“, der Nationalhymne der Vereinigten Staaten, beginnen. Der vollständige Text lautet ... |

### Komplexer Prompt

Fügen wir dem einfachen Prompt nun Kontext und Anweisungen hinzu. Die [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) ermöglicht es uns, einen komplexen Prompt als Sammlung von _Nachrichten_ mit folgenden Elementen zu erstellen:

- Eingabe-/Ausgabe-Paare, die eine _Benutzer-_ Eingabe und eine _Assistenten-_ Antwort wiedergeben.
- Eine Systemnachricht, die den Kontext für das Verhalten oder die Persönlichkeit des Assistenten festlegt.

Die Anfrage hat nun die unten gezeigte Form, in der die _Tokenisierung_ relevante Informationen aus dem Kontext und dem Gespräch effektiv erfasst. Eine Änderung des Systemkontexts kann sich also ebenso stark auf die Qualität der Vervollständigungen auswirken wie die Benutzereingaben.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Anweisungs-Prompt

In den obigen Beispielen war der Benutzer-Prompt eine einfache Textanfrage, die als Bitte um Informationen interpretiert werden kann. Mit _Anweisungs-_ Prompts können wir mithilfe dieses Textes eine Aufgabe genauer festlegen und der KI so bessere Anweisungen geben. Hier ein Beispiel:

| Prompt (Eingabe)                                                                                                                                                                                                                         | Vervollständigung (Ausgabe)                                                                                                        | Anweisungstyp    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Schreibe eine Beschreibung des Amerikanischen Bürgerkriegs                                                                                                                                                                                                   | _gab einen einfachen Absatz zurück_                                                                                              | Einfach              |
| Schreibe eine Beschreibung des Amerikanischen Bürgerkriegs. Nenne wichtige Daten und Ereignisse und erläutere ihre Bedeutung                                                                                                                                     | _gab einen Absatz zurück, gefolgt von einer Liste wichtiger Ereignisse mit Datum und Beschreibung_                                             | Komplex             |
| Schreibe eine Beschreibung des Amerikanischen Bürgerkriegs in einem Absatz. Nenne in 3 Aufzählungspunkten wichtige Daten und ihre Bedeutung. Nenne in 3 weiteren Aufzählungspunkten wichtige historische Persönlichkeiten und ihre Beiträge. Gib die Ausgabe als JSON-Datei zurück | _gibt ausführlichere Details in einem Textfeld zurück, als JSON formatiert, das du in eine Datei kopieren und bei Bedarf validieren kannst_ | Komplex. Formatiert. |

## Hauptinhalt

In den obigen Beispielen war der Prompt noch recht offen formuliert, sodass das LLM selbst entscheiden konnte, welcher Teil seiner vortrainierten Daten relevant war. Beim _Muster des Hauptinhalts_ wird der Eingabetext in zwei Teile aufgeteilt:

- eine Anweisung (zur Handlung)
- relevanter Inhalt (als Grundlage für die Handlung)

Hier ein Beispiel, bei dem die Anweisung lautet: „Fasse dies in 2 Sätzen zusammen“.

| Prompt (Eingabe)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Vervollständigung (Ausgabe)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter ist der fünfte Planet von der Sonne und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten des Sonnensystems zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war antiken Zivilisationen schon vor Beginn der Geschichtsschreibung bekannt. Er ist nach dem römischen Gott Jupiter benannt.[19] Von der Erde aus betrachtet kann Jupiter so hell sein, dass sein reflektiertes Licht sichtbare Schatten wirft,[20] und ist im Durchschnitt nach Mond und Venus das dritthellste natürliche Objekt am Nachthimmel. <br/> **Fasse dies in 2 kurzen Sätzen zusammen** | Jupiter, der fünfte Planet von der Sonne, ist der größte Planet im Sonnensystem und dafür bekannt, eines der hellsten Objekte am Nachthimmel zu sein. Der nach dem römischen Gott Jupiter benannte Gasriese hat zweieinhalbmal so viel Masse wie alle anderen Planeten des Sonnensystems zusammen. |

Der Abschnitt mit dem Hauptinhalt lässt sich auf verschiedene Weise nutzen, um wirksamere Anweisungen zu geben:

- **Beispiele** – Statt dem Modell mit einer ausdrücklichen Anweisung zu sagen, was es tun soll, zeigst du ihm Beispiele und lässt es das Muster ableiten.
- **Hinweise** – Ergänze die Anweisung um einen „Hinweis“, der die Vervollständigung vorbereitet und das Modell zu relevanteren Antworten lenkt.
- **Vorlagen** – Dabei handelt es sich um wiederverwendbare „Rezepte“ für Prompts mit Platzhaltern (Variablen) die für bestimmte Anwendungsfälle mit Daten angepasst werden können.

Sehen wir uns diese Ansätze in der Praxis an.

### Beispiele verwenden

Bei diesem Ansatz nutzt du den Hauptinhalt, um dem Modell Beispiele für die gewünschte Ausgabe zu einer bestimmten Anweisung zu geben. Das Modell leitet daraus das Muster für die gewünschte Ausgabe ab. Je nach Anzahl der Beispiele spricht man von Zero-Shot-, One-Shot-, Few-Shot-Prompting usw.

Der Prompt besteht nun aus drei Komponenten:

- einer Aufgabenbeschreibung
- einigen Beispielen für die gewünschte Ausgabe
- dem Anfang eines neuen Beispiels, (der als implizite Aufgabenbeschreibung dient)

| Lernart | Prompt (Eingabe)                                                                                                                                        | Vervollständigung (Ausgabe)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-Shot     | „The Sun is Shining“. Übersetze ins Spanische                                                                                                            | „El Sol está brillando“.    |
| One-Shot      | „The Sun is Shining“ => „El Sol está brillando“. <br> „It's a Cold and Windy Day“ =>                                                                 | „Es un día frío y ventoso“. |
| Few-Shot      | Der Spieler lief die Bases ab => Baseball <br/> Der Spieler schlug ein Ass => Tennis <br/> Der Spieler schlug einen Six => Cricket <br/> Der Spieler machte einen Slam Dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Beachte, dass wir eine ausdrückliche Anweisung („Ins Spanische übersetzen“) beim Zero-Shot-Prompting geben mussten, während sie im One-Shot-Prompting-Beispiel abgeleitet wird. Das Few-Shot-Beispiel zeigt, wie zusätzliche Beispiele den Modellen ermöglichen, ohne weitere Anweisungen genauere Schlussfolgerungen zu ziehen.

### Prompt-Hinweise

Eine weitere Technik, den Hauptinhalt zu nutzen, besteht darin, _Hinweise_ statt Beispiele bereitzustellen. In diesem Fall geben wir dem Modell einen Schubs in die richtige Richtung, indem wir _es beginnen lassen_ mit einem Textausschnitt, der das gewünschte Antwortformat veranschaulicht. Das Modell „greift den Hinweis auf“ und fährt in diesem Stil fort.

| Anzahl der Hinweise | Prompt (Eingabe)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Vervollständigung (Ausgabe)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter ist der fünfte Planet von der Sonne und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten des Sonnensystems zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war antiken Zivilisationen schon vor Beginn der Geschichtsschreibung bekannt. <br/>**Fasse dies zusammen**                                       | Jupiter ist der größte Planet unseres Sonnensystems und der fünfte von der Sonne aus. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse,/aber schwerer als alle anderen Planeten zusammen. Antike Zivilisationen kannten Jupiter schon lange, und er ist am Nachthimmel leicht zu sehen. |
| 1              | Jupiter ist der fünfte Planet von der Sonne und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten des Sonnensystems zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war antiken Zivilisationen schon vor Beginn der Geschichtsschreibung bekannt. <br/>**Fasse dies zusammen** <br/> Wir haben gelernt, dass Jupiter | der fünfte Planet von der Sonne und der größte im Sonnensystem ist. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse und zweieinhalbmal so viel Masse wie alle anderen Planeten zusammen. Er ist mit bloßem Auge gut sichtbar und seit der Antike bekannt.                        |
| 2              | Jupiter ist der fünfte Planet von der Sonne und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten des Sonnensystems zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war antiken Zivilisationen schon vor Beginn der Geschichtsschreibung bekannt. <br/>**Fasse dies zusammen** <br/> Die 3 wichtigsten Erkenntnisse:         | 1. Jupiter ist der fünfte Planet von der Sonne und der größte im Sonnensystem. <br/> 2. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse ...<br/> 3. Jupiter ist seit der Antike mit bloßem Auge sichtbar ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Prompt-Vorlagen

Eine Prompt-Vorlage ist ein _vordefiniertes Rezept für einen Prompt,_ das gespeichert und bei Bedarf wiederverwendet werden kann, um einheitlichere Benutzererlebnisse in großem Maßstab zu ermöglichen. In ihrer einfachsten Form ist sie eine Sammlung von Prompt-Beispielen, wie [dieses Beispiel von OpenAI,](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) das sowohl die interaktiven Prompt-Komponenten (Benutzer- und Systemnachrichten) als auch das API-gesteuerte Anfrageformat enthält – und so die Wiederverwendung unterstützt.

In einer komplexeren Form, wie bei [diesem Beispiel von LangChain,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) enthält sie _Platzhalter,_ die durch Daten aus verschiedenen Quellen ersetzt werden können, (etwa durch Benutzereingaben, Systemkontext oder externe Datenquellen,) um einen Prompt dynamisch zu generieren. So können wir eine Bibliothek wiederverwendbarer Prompts erstellen, mit denen sich einheitliche Benutzererlebnisse **programmatisch** in großem Maßstab ermöglichen lassen.

Letztlich liegt der wahre Wert von Vorlagen in der Möglichkeit, _Prompt-Bibliotheken_ für vertikale Anwendungsbereiche zu erstellen und zu veröffentlichen – dabei wird die Prompt-Vorlage _optimiert,_ um anwendungsspezifischen Kontext oder Beispiele widerzuspiegeln, die Antworten für die jeweilige Zielgruppe relevanter und genauer machen. Das [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) Repository ist ein hervorragendes Beispiel für diesen Ansatz: Es stellt eine Bibliothek von Prompts für den Bildungsbereich zusammen, die wichtige Ziele wie Unterrichtsplanung, Lehrplangestaltung und Nachhilfe für Lernende in den Mittelpunkt stellt.

## Unterstützender Inhalt

Wenn wir die Erstellung eines Prompts als Kombination aus einer Anweisung für eine (Aufgabe) und einem (Hauptinhalt)betrachten, dann ist _sekundärer Inhalt_ zusätzlicher Kontext, den wir bereitstellen, um **die Ausgabe auf irgendeine Weise zu beeinflussen.**. Dazu können Optimierungsparameter, Formatierungsanweisungen, Themen-Taxonomien usw. gehören, die dem Modell helfen können, _seine Antwort_ so anzupassen, dass sie den Zielen oder Erwartungen der Benutzer entspricht.

Ein Beispiel: Ein Kurskatalog mit umfangreichen Metadaten (wie Name, Beschreibung, Niveau, Metadaten-Tags, Dozent usw.) zu allen verfügbaren Kursen im Lehrplan:

- Wir können die Anweisung festlegen: „Fasse den Kurskatalog für Herbst 2023 zusammen“.
- Wir können den Hauptinhalt nutzen, um einige Beispiele für die gewünschte Ausgabe bereitzustellen.
- Wir können den sekundären Inhalt nutzen, um die 5 wichtigsten relevanten „Tags“ zu bestimmen.

Jetzt kann das Modell eine Zusammenfassung im Format der wenigen Beispiele erstellen – wenn ein Ergebnis jedoch mehrere Tags enthält, kann es die fünf Tags priorisieren, die im sekundären Inhalt identifiziert wurden.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Bewährte Verfahren für Prompting

Nachdem wir nun wissen, wie Prompts _konstruiert_, werden, können wir darüber nachdenken, wie wir sie _gestalten_ , damit sie bewährte Verfahren widerspiegeln. Wir können dies in zwei Teile unterteilen: die richtige _Haltung_ und die Anwendung der richtigen _Techniken_.

### Die richtige Haltung beim Prompt-Engineering

Prompt-Engineering ist ein Prozess des Ausprobierens. Behalten Sie daher drei allgemeine Leitfaktoren im Blick:

1. **Kenntnis der Domäne ist wichtig.** Die Genauigkeit und Relevanz der Antwort hängen von der _Domäne_ ab, in der die Anwendung oder der Nutzer agiert. Nutzen Sie Ihre Intuition und Ihr Fachwissen über die Domäne, um **Techniken weiter anzupassen** . Definieren Sie beispielsweise _domänenspezifische Personas_ in Ihren System-Prompts oder verwenden Sie _domänenspezifische Vorlagen_ in Ihren Nutzer-Prompts. Stellen Sie sekundäre Inhalte bereit, die domänenspezifische Kontexte widerspiegeln, oder verwenden Sie _domänenspezifische Hinweise und Beispiele_ , um das Modell zu vertrauten Verwendungsmustern zu führen.

2. **Kenntnis des Modells ist wichtig.** Wir wissen, dass Modelle von Natur aus stochastisch sind. Ihre Implementierungen können sich jedoch auch hinsichtlich des verwendeten Trainingsdatensatzes unterscheiden (vortrainiertes Wissen), der bereitgestellten Funktionen (z. B. über API oder SDK) und der Art von Inhalten, für die sie optimiert sind (z. B. Code, Bilder oder Text). Machen Sie sich mit den Stärken und Grenzen des verwendeten Modells vertraut und nutzen Sie dieses Wissen, um _Aufgaben zu priorisieren_ oder _angepasste Vorlagen_ zu erstellen, die auf die Fähigkeiten des Modells abgestimmt sind.

3. **Iteration und Validierung sind wichtig.** Modelle entwickeln sich rasant weiter, ebenso die Techniken des Prompt-Engineerings. Als Domänenexperte verfügen Sie möglicherweise über zusätzlichen Kontext oder Kriterien für _Ihre_ spezifische Anwendung, die für die breitere Gemeinschaft nicht gelten. Nutzen Sie Tools und Techniken des Prompt-Engineerings, um die Erstellung von Prompts anzustoßen, und iterieren und validieren Sie anschließend die Ergebnisse mithilfe Ihrer eigenen Intuition und Ihres Fachwissens. Halten Sie Ihre Erkenntnisse fest und erstellen Sie eine **Wissensdatenbank** (z. B. Prompt-Bibliotheken) , die anderen als neue Ausgangsbasis dienen und künftige Iterationen beschleunigen kann.

## Bewährte Verfahren

Sehen wir uns nun gängige bewährte Verfahren an, die von Fachleuten bei [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) und [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) empfohlen werden.

| Was                              | Warum                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Bewerten Sie die neuesten Modelle.       | Neuere Modellgenerationen bieten wahrscheinlich verbesserte Funktionen und Qualität, können aber auch höhere Kosten verursachen. Bewerten Sie ihre Auswirkungen und entscheiden Sie anschließend über eine Migration.                                                                                |
| Anweisungen und Kontext trennen   | Prüfen Sie, ob Ihr Modell/anbieter _Begrenzungszeichen_ definiert, um Anweisungen sowie primäre und sekundäre Inhalte deutlicher voneinander abzugrenzen. Dies kann Modellen helfen, Tokens präziser zu gewichten.                                                         |
| Seien Sie spezifisch und klar             | Geben Sie mehr Details zum gewünschten Kontext, Ergebnis, Umfang, Format, Stil usw. an. Das verbessert sowohl die Qualität als auch die Konsistenz der Antworten. Halten Sie bewährte Vorgehensweisen in wiederverwendbaren Vorlagen fest.                                                          |
| Beschreiben Sie ausführlich und verwenden Sie Beispiele      | Modelle reagieren möglicherweise besser auf einen Ansatz, bei dem Sie etwas zeigen und erklären. Beginnen Sie mit einem `zero-shot` Vorgehen, bei dem Sie eine Anweisung geben (aber keine Beispiele) und versuchen Sie anschließend `few-shot` als Verfeinerung einige Beispiele für die gewünschte Ausgabe bereitzustellen. Verwenden Sie Analogien. |
| Nutzen Sie Hinweise, um die Vervollständigung anzustoßen | Lenken Sie das Modell zum gewünschten Ergebnis, indem Sie ihm einleitende Wörter oder Formulierungen geben, die es als Ausgangspunkt für die Antwort verwenden kann.                                                                                                               |
| Betonen Sie es nachdrücklich                       | Manchmal müssen Sie sich gegenüber dem Modell wiederholen. Geben Sie Anweisungen vor und nach dem primären Inhalt, kombinieren Sie eine Anweisung mit einem Hinweis usw. Iterieren und validieren Sie, um herauszufinden, was funktioniert.                                                         |
| Die Reihenfolge ist wichtig                     | Die Reihenfolge, in der Sie dem Modell Informationen präsentieren, kann die Ausgabe beeinflussen – selbst bei Beispielen im Kontext, und zwar aufgrund des Aktualitätseffekts. Probieren Sie verschiedene Varianten aus, um herauszufinden, was am besten funktioniert.                                                               |
| Geben Sie dem Modell einen Ausweg           | Geben Sie dem Modell eine _Ausweich-_ Antwort, die es ausgeben kann, wenn es die Aufgabe aus irgendeinem Grund nicht erledigen kann. Dadurch sinkt die Wahrscheinlichkeit, dass Modelle falsche oder erfundene Antworten generieren.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Wie bei jeder bewährten Vorgehensweise sollten Sie daran denken, dass _Ihre Ergebnisse variieren können_ – je nach Modell, Aufgabe und Domäne. Nutzen Sie diese Hinweise als Ausgangspunkt und iterieren Sie, um herauszufinden, was für Sie am besten funktioniert. Bewerten Sie Ihren Prompt-Engineering-Prozess regelmäßig neu, wenn neue Modelle und Tools verfügbar werden, und achten Sie dabei auf die Skalierbarkeit des Prozesses und die Qualität der Antworten.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Aufgabe

Glückwunsch! Sie haben das Ende der Lektion erreicht! Zeit, einige dieser Konzepte und Techniken anhand realer Beispiele auszuprobieren!

Für unsere Aufgabe verwenden wir ein Jupyter Notebook mit Übungen, die Sie interaktiv bearbeiten können. Sie können das Notebook auch um eigene Markdown- und Code-Zellen ergänzen, um Ideen und Techniken selbstständig zu erkunden.

### Klonen Sie zunächst das Repo und

- (Empfohlen) starten Sie GitHub Codespaces
- (Alternativ) klonen Sie das Repo auf Ihr lokales Gerät und verwenden Sie es mit Docker Desktop
- (Alternativ) öffnen Sie das Notebook in Ihrer bevorzugten Notebook-Laufzeitumgebung.

### Konfigurieren Sie als Nächstes Ihre Umgebungsvariablen

- Kopieren Sie die `.env.copy` Datei im Stammverzeichnis des Repos nach `.env` und tragen Sie die `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` und `AZURE_OPENAI_DEPLOYMENT` Werte ein. Kehren Sie zum Abschnitt [Learning Sandbox](#learning-sandbox) zurück, um zu erfahren, wie das geht.

### Öffnen Sie als Nächstes das Jupyter Notebook

- Wählen Sie den Laufzeitkernel aus. Wenn Sie Option 1 oder 2 verwenden, wählen Sie **Python (GenAI-Kurs)**, den vom Dev-Container bereitgestellten Python-3.14.11-Kernel.

Nun können Sie die Übungen ausführen. Beachten Sie, dass es hier keine _richtigen oder falschen_ Antworten gibt – es geht lediglich darum, Möglichkeiten durch Ausprobieren zu erkunden und ein Gefühl dafür zu entwickeln, was bei einem bestimmten Modell und Anwendungsbereich funktioniert.

_Aus diesem Grund gibt es in dieser Lektion keine Code-Lösungsabschnitte. Stattdessen enthält das Notebook Markdown-Zellen mit dem Titel „Meine Lösung:“, die als Referenz eine beispielhafte Ausgabe zeigen._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Wissensüberprüfung

Welche der folgenden Prompts hält sich an einige sinnvolle bewährte Verfahren?

1. Zeige mir ein Bild eines roten Autos
2. Zeige mir ein Bild eines roten Volvo XC90, der an einer Klippe geparkt ist, während die Sonne untergeht
3. Zeige mir ein Bild eines roten Volvo XC90

A: 2 – das ist der beste Prompt, da er Details zum „Was“ enthält und konkret ist (nicht irgendein Auto, sondern eine bestimmte Marke und ein bestimmtes Modell) Außerdem beschreibt er die gesamte Umgebung. An zweiter Stelle steht 3, da auch dieser Prompt viele Beschreibungen enthält.

## 🚀 Herausforderung

Versuchen Sie, die „Hinweis“-Technik mit dem Prompt zu nutzen: Vervollständigen Sie den Satz „Zeige mir ein Bild eines roten Volvo, Modell XC90, und “. Was antwortet das Modell, und wie würden Sie den Prompt verbessern?

## Großartige Arbeit! Lernen Sie weiter

Möchten Sie mehr über verschiedene Konzepte des Prompt-Engineerings erfahren? Besuchen Sie die Seite zum [weiterführenden Lernen](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , um weitere hilfreiche Ressourcen zu diesem Thema zu finden.

Machen Sie mit Lektion 5 weiter. Dort sehen wir uns [fortgeschrittene Prompting-Techniken an](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->