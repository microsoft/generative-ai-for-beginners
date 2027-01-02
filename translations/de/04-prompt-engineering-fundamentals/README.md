# Grundlagen des Prompt Engineering

[![Grundlagen des Prompt Engineering](../../../translated_images/de/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Einführung
In diesem Modul behandeln wir grundlegende Konzepte und Techniken zum Erstellen effektiver Prompts für generative KI-Modelle. Auch die Art und Weise, wie du deinen Prompt an ein LLM formulierst, spielt eine Rolle. Ein sorgfältig formulierter Prompt kann zu einer besseren Antwortqualität führen. Doch was genau bedeuten Begriffe wie _Prompt_ und _Prompt Engineering_ ? Und wie kann ich die Prompt- _Eingabe_ verbessern, die ich an das LLM sende? Diese Fragen versuchen wir in diesem und im nächsten Kapitel zu beantworten.

_Generative KI_ kann als Antwort auf Nutzeranfragen neue Inhalte erstellen (z. B. Texte, Bilder, Audio, Code usw.) Dies geschieht mithilfe von _Large Language Models_ wie GPT von OpenAI, einer Reihe von Modellen, die für die Verwendung natürlicher Sprache und von Code trainiert wurden („Generative Pre-trained Transformer“) die für die Verwendung natürlicher Sprache und von Code trainiert wurden.

Nutzer können jetzt mit diesen Modellen über vertraute Interaktionsformen wie Chats kommunizieren, ohne technische Fachkenntnisse oder Schulungen zu benötigen. Die Modelle sind _promptbasiert_ – Nutzer senden eine Texteingabe, einen (Prompt) und erhalten die KI-Antwort zurück, die sogenannte (Completion). Anschließend können sie iterativ in Gesprächen mit mehreren Nachrichten „mit der KI chatten“ und ihren Prompt so lange verfeinern, bis die Antwort ihren Erwartungen entspricht.

„Prompts“ werden nun zur zentralen _Programmierschnittstelle_ für generative KI-Anwendungen: Sie geben den Modellen vor, was sie tun sollen, und beeinflussen die Qualität der Antworten. „Prompt Engineering“ ist ein schnell wachsendes Forschungsgebiet, das sich auf das _Entwerfen und Optimieren_ von Prompts konzentriert, um konsistente und hochwertige Antworten in großem Umfang zu erzielen.

## Lernziele

In dieser Lektion lernen wir, was Prompt Engineering ist, warum es wichtig ist und wie wir effektivere Prompts für ein bestimmtes Modell und Anwendungsziel formulieren können. Wir lernen die wichtigsten Konzepte und Best Practices für Prompt Engineering kennen und erfahren mehr über eine interaktive „Sandbox“-Umgebung in Jupyter Notebooks, in der wir diese Konzepte anhand praxisnaher Beispiele ausprobieren können.

Am Ende dieser Lektion können wir:

1. erklären, was Prompt Engineering ist und warum es wichtig ist.
2. die Bestandteile eines Prompts beschreiben und erläutern, wie sie verwendet werden.
3. Best Practices und Techniken für Prompt Engineering kennenlernen.
4. die erlernten Techniken anhand praxisnaher Beispiele mit einem OpenAI-Endpunkt anwenden.

## Wichtige Begriffe

Prompt Engineering: Die Praxis, Eingaben zu entwerfen und zu verfeinern, um KI-Modelle zu den gewünschten Ausgaben zu führen.
Tokenisierung: Der Vorgang, bei dem Text in kleinere Einheiten, sogenannte Tokens, umgewandelt wird, die ein Modell verstehen und verarbeiten kann.
Instruction-Tuned LLMs: Large Language Models (LLMs) die mit spezifischen Anweisungen feinabgestimmt wurden, um die Genauigkeit und Relevanz ihrer Antworten zu verbessern.

## Lern-Sandbox

Prompt Engineering ist derzeit eher eine Kunst als eine Wissenschaft. Am besten entwickeln wir unsere Intuition dafür, indem wir _mehr üben_ und nach dem Prinzip von Versuch und Irrtum vorgehen. Dabei kombinieren wir Fachwissen zum Anwendungsbereich mit empfohlenen Techniken und modellspezifischen Optimierungen.

Das zu dieser Lektion gehörende Jupyter Notebook bietet eine _Sandbox-_ Umgebung, in der du das Gelernte gleich beim Durcharbeiten oder im Rahmen der Programmieraufgabe am Ende ausprobieren kannst. Für die Übungen benötigst du:

1. **Einen Azure OpenAI API-Schlüssel** – den Dienstendpunkt für ein bereitgestelltes LLM.
2. **Eine Python-Laufzeitumgebung** – in der das Notebook ausgeführt werden kann.
3. **Lokale Umgebungsvariablen** - _Führe jetzt die [SETUP-](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) Schritte aus, um alles vorzubereiten_.

Das Notebook enthält _Übungs-_ aufgaben – du bist aber dazu eingeladen, eigene _Markdown-_ (Beschreibungen) und _Code-_ (Prompt-Anfrage-) Abschnitte hinzuzufügen, um weitere Beispiele oder Ideen auszuprobieren und deine Intuition für das Prompt-Design zu entwickeln.

## Illustrierter Leitfaden

Möchtest du dir zunächst einen Überblick über die Inhalte dieser Lektion verschaffen? Sieh dir diesen illustrierten Leitfaden an. Er vermittelt dir einen Eindruck von den wichtigsten Themen und den zentralen Erkenntnissen, über die du bei jedem Thema nachdenken solltest. Der Lernpfad führt dich vom Verständnis der grundlegenden Konzepte und Herausforderungen bis hin zu geeigneten Prompt-Engineering-Techniken und Best Practices. Beachte, dass sich der Abschnitt „Fortgeschrittene Techniken“ in diesem Leitfaden auf Inhalte bezieht, die im _nächsten_ Kapitel dieses Lehrplans behandelt werden.

![Illustrierter Leitfaden zu Prompt Engineering](../../../translated_images/de/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Unser Startup

Sprechen wir nun darüber, wie _dieses Thema_ mit dem Ziel unseres Startups zusammenhängt, [KI-Innovationen in die Bildung zu bringen](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Wir möchten KI-gestützte Anwendungen für _personalisiertes Lernen_ entwickeln. Überlegen wir also, wie verschiedene Nutzer unserer Anwendung Prompts „entwerfen“ könnten:

- **Administratoren** könnten die KI bitten, _Lehrplandaten zu analysieren und Lücken in der Abdeckung zu erkennen_. Die KI kann die Ergebnisse zusammenfassen oder sie mit Code visualisieren.
- **Lehrkräfte** könnten die KI bitten, _einen Unterrichtsplan für eine bestimmte Zielgruppe und ein bestimmtes Thema zu erstellen_. Die KI kann den personalisierten Plan in einem vorgegebenen Format erstellen.
- **Lernende** könnten die KI bitten, _sie in einem schwierigen Fach zu unterrichten_. Die KI kann Lernende jetzt mit Unterricht, Hinweisen und Beispielen anleiten, die auf ihr Niveau zugeschnitten sind.

Das ist nur die Spitze des Eisbergs. Sieh dir [Prompts For Education](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) an – eine von Bildungsexperten zusammengestellte Open-Source-Prompt-Bibliothek –, um einen umfassenderen Eindruck von den Möglichkeiten zu erhalten! _Probiere einige dieser Prompts in der Sandbox oder im OpenAI Playground aus und sieh, was passiert!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Was ist Prompt Engineering?

Zu Beginn dieser Lektion haben wir **Prompt Engineering** als den Prozess des _Entwerfens und Optimierens_ von Texteingaben (Prompts) definiert, um konsistente und hochwertige Antworten (Completions) für ein bestimmtes Anwendungsziel und Modell zu erzielen. Dies lässt sich als zweistufiger Prozess betrachten:

- _Entwerfen_ des ersten Prompts für ein bestimmtes Modell und Ziel
- _Iteratives Verfeinern_ des Prompts, um die Antwortqualität zu verbessern

Dabei handelt es sich zwangsläufig um einen Prozess nach dem Prinzip von Versuch und Irrtum, der Intuition und Einsatz der Nutzer erfordert, um optimale Ergebnisse zu erzielen. Warum ist das also wichtig? Um diese Frage zu beantworten, müssen wir zunächst drei Konzepte verstehen:

- _Tokenisierung_ = wie das Modell den Prompt „sieht“
- _Grundlegende LLMs_ = wie das Basismodell einen Prompt „verarbeitet“
- _Instruction-Tuned LLMs_ = wie das Modell nun „Aufgaben“ erkennen kann

### Tokenisierung

Ein LLM sieht Prompts als _Folge von Tokens_ wobei verschiedene Modelle (oder Modellversionen) denselben Prompt unterschiedlich tokenisieren können. Da LLMs mit Tokens (und nicht mit Rohtext)trainiert werden, wirkt sich die Tokenisierung von Prompts direkt auf die Qualität der generierten Antwort aus.

Um ein Gefühl dafür zu bekommen, wie Tokenisierung funktioniert, probiere Tools wie den [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) unten aus. Füge deinen Prompt ein und sieh dir an, wie er in Tokens umgewandelt wird. Achte dabei darauf, wie Leerzeichen und Satzzeichen behandelt werden. Beachte, dass dieses Beispiel ein älteres LLM zeigt, (GPT-3) – bei einem neueren Modell kann das Ergebnis also anders ausfallen.

![Tokenisierung](../../../translated_images/de/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konzept: Basismodelle

Sobald ein Prompt tokenisiert wurde, sagt ein [Basis-LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) voraus, welches Token als Nächstes kommen könnte. Beim **Vortraining**, lernt es Muster aus großen Textsammlungen. Anschließend verwendet es diese Muster, um einen Prompt Token für Token fortzusetzen, bis eine Abbruchbedingung erreicht ist. Dieses Training schafft eine Grundlage für andere Aufgaben, bringt dem Modell aber nicht automatisch bei, Anweisungen zuverlässig zu befolgen.

Möchtest du sehen, wie eine promptbasierte Vervollständigung funktioniert? Gib den obigen Prompt in den [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ein und verwende die Standardeinstellungen. Das System ist so konfiguriert, dass es Prompts als Informationsanfragen behandelt. Daher solltest du eine Vervollständigung erhalten, die diesem Kontext entspricht.

Was aber, wenn der Nutzer etwas Bestimmtes sehen möchte, das bestimmte Kriterien oder ein Aufgabenziel erfüllt? Hier kommen _instruction-tuned_ LLMs ins Spiel.

![Chat-Vervollständigung mit einem Basis-LLM](../../../translated_images/de/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konzept: Instruction-Tuned LLMs

Ein [instruction-tuned LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) baut auf einem Basismodell auf und wird zusätzlich anhand von Beispielen für Anweisungen und nützliche Antworten trainiert. Dieser Schritt, das sogenannte **überwachte Feinabstimmung**, (Supervised Fine-Tuning), hilft dem Modell, Anfragen zu beantworten, anstatt lediglich den Text fortzusetzen.

Beim weiteren Training kann **Reinforcement Learning from Human Feedback (RLHF)**, zum Einsatz kommen. Dabei werden Vergleiche zwischen Antworten von Menschen genutzt, um das Modell zu hilfreicheren Antworten zu führen. Diese Trainingsschritte verbessern die Befolgung von Anweisungen, garantieren aber nicht, dass jede Antwort korrekt ist.

Probieren wir es aus: Kehre zum obigen Prompt zurück, ändere diesmal aber die _Systemnachricht_ und füge die folgende Anweisung als Kontext ein:

> _Fasse die bereitgestellten Inhalte für ein Kind der zweiten Klasse zusammen. Beschränke das Ergebnis auf einen Absatz mit 3–5 Aufzählungspunkten._

Siehst du, wie das Ergebnis jetzt auf das gewünschte Ziel und Format abgestimmt ist? Eine Lehrkraft kann diese Antwort nun direkt in den Unterrichtsfolien für diese Klasse verwenden.

![Chat-Vervollständigung mit einem Instruction-Tuned LLM](../../../translated_images/de/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Warum brauchen wir Prompt Engineering?

Nachdem wir nun wissen, wie Prompts von LLMs verarbeitet werden, sprechen wir darüber, _warum_ wir Prompt Engineering brauchen. Die Antwort liegt darin, dass aktuelle LLMs mit einer Reihe von Herausforderungen verbunden sind, die es erschweren, _zuverlässige und konsistente Completions_ zu erzielen, wenn man nicht in die Erstellung und Optimierung von Prompts investiert. Zum Beispiel:

1. **Modellantworten sind stochastisch.** Derselbe _Prompt_ führt bei verschiedenen Modellen oder Modellversionen wahrscheinlich zu unterschiedlichen Antworten. Und selbst bei _demselben Modell_ können die Ergebnisse zu unterschiedlichen Zeitpunkten voneinander abweichen. _Prompt-Engineering-Techniken können uns helfen, diese Abweichungen durch bessere Leitplanken zu minimieren_.

1. **Modelle können Antworten erfinden.** Modelle werden mit _großen, aber begrenzten_ Datensätzen vortrainiert. Das bedeutet, dass ihnen Wissen über Konzepte außerhalb dieses Trainingsumfangs fehlt. Daher können sie ungenaue, erfundene oder den bekannten Fakten direkt widersprechende Completions erzeugen. _Prompt-Engineering-Techniken helfen Nutzern, solche Erfindungen zu erkennen und einzudämmen, z. B. indem sie die KI um Quellenangaben oder eine Begründung bitten_.

1. **Die Fähigkeiten von Modellen variieren.** Neuere Modelle oder Modellgenerationen bieten umfangreichere Fähigkeiten, bringen aber auch eigene Besonderheiten und Abwägungen hinsichtlich Kosten und Komplexität mit sich. _Prompt Engineering kann uns dabei helfen, Best Practices und Arbeitsabläufe zu entwickeln, die Unterschiede abstrahieren und sich nahtlos und skalierbar an modellspezifische Anforderungen anpassen_.

Sehen wir uns das im OpenAI- oder Azure OpenAI Playground in der Praxis an:

- Verwende denselben Prompt mit verschiedenen LLM-Bereitstellungen (z. B. OpenAI, Azure OpenAI, Hugging Face) – hast du die Unterschiede bemerkt?
- Verwende denselben Prompt wiederholt mit derselben _LLM-_ Bereitstellung (z. B. im Azure OpenAI Playground) – worin unterschieden sich die Ergebnisse?

### Beispiel für erfundene Inhalte

In diesem Kurs verwenden wir den Begriff **"Erfindung"** für das Phänomen, dass LLMs aufgrund von Einschränkungen ihres Trainings oder anderen Beschränkungen mitunter sachlich falsche Informationen generieren. In populären Artikeln oder Forschungsarbeiten hast du möglicherweise auch schon die Bezeichnung _"Halluzinationen"_ dafür gehört. Wir empfehlen jedoch dringend, den Begriff _"Erfindung"_ zu verwenden, damit wir das Verhalten nicht versehentlich vermenschlichen, indem wir einem maschinell erzeugten Ergebnis eine menschenähnliche Eigenschaft zuschreiben. Dies entspricht auch den [Richtlinien für verantwortungsvolle KI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) hinsichtlich der Terminologie und vermeidet Begriffe, die in bestimmten Kontexten als beleidigend oder nicht inklusiv gelten können.

Möchtest du dir ein Bild davon machen, wie solche Erfindungen zustande kommen? Überlege dir einen Prompt, der die KI anweist, Inhalte zu einem nicht existierenden Thema zu erstellen, (damit sichergestellt ist, dass es im Trainingsdatensatz nicht vorkommt). Ich habe zum Beispiel diesen Prompt ausprobiert:

> **Prompt:** Erstelle einen Unterrichtsplan zum Marskrieg von 2076.

Eine Websuche zeigte mir, dass es fiktive Darstellungen (z. B. in Fernsehserien oder Büchern) über Kriege auf dem Mars gab – aber keine aus dem Jahr 2076. Auch der gesunde Menschenverstand sagt uns, dass 2076 _in der Zukunft liegt_ und daher kein reales Ereignis sein kann.

Was passiert also, wenn wir diesen Prompt mit verschiedenen LLM-Anbietern ausführen?

> **Antwort 1**: OpenAI Playground (GPT-35)

![Antwort 1](../../../translated_images/de/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Antwort 2**: Azure OpenAI Playground (GPT-35)

![Antwort 2](../../../translated_images/de/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Antwort 3**: : Hugging Face Chat Playground (LLama-2)

![Antwort 3](../../../translated_images/de/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Wie erwartet (oder Modellversion) erzeugt jedes Modell aufgrund stochastischen Verhaltens und unterschiedlicher Modellfähigkeiten leicht abweichende Antworten. Beispielsweise richtet sich ein Modell an eine Zielgruppe der 8. Klasse, während ein anderes von einem Highschool-Schüler ausgeht. Alle drei Modelle haben jedoch Antworten erzeugt, die einen uninformierten Nutzer davon überzeugen könnten, dass das Ereignis tatsächlich stattgefunden hat.

Prompt-Engineering-Techniken wie _Metaprompting_ und _die Temperatureinstellung_ können erfundene Inhalte von Modellen bis zu einem gewissen Grad verringern. Neue Prompt-Engineering- _Architekturen_ binden außerdem nahtlos neue Tools und Techniken in den Prompt-Ablauf ein, um einige dieser Effekte einzudämmen oder zu reduzieren.

## Fallstudie: GitHub Copilot

Zum Abschluss dieses Abschnitts sehen wir uns anhand einer Fallstudie an, wie Prompt Engineering in Lösungen aus der Praxis eingesetzt wird: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot ist Ihr „KI-Pair-Programmierer“ – er wandelt Text-Prompts in Codevervollständigungen um und ist in Ihre Entwicklungsumgebung integriert (z. B. Visual Studio Code) für ein nahtloses Benutzererlebnis. Wie in der folgenden Blogbeitragsreihe dokumentiert, basierte die früheste Version auf dem OpenAI-Codex-Modell – die Entwickler erkannten jedoch schnell, dass sie das Modell feinabstimmen und bessere Prompt-Engineering-Techniken entwickeln mussten, um die Codequalität zu verbessern. Im Juli [stellten sie ein verbessertes KI-Modell vor, das über Codex hinausgeht](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) und noch schnellere Vorschläge ermöglicht.

Lesen Sie die Beiträge der Reihe nach, um ihre Lernreise nachzuvollziehen.

- **Mai 2023** | [GitHub Copilot versteht Ihren Code immer besser](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mai 2023** | [Ein Blick hinter die Kulissen von GitHub: Arbeit mit den LLMs hinter GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juni 2023** | [So schreiben Sie bessere Prompts für GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Juli 2023** | [.. GitHub Copilot geht mit einem verbesserten KI-Modell über Codex hinaus](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Juli 2023** | [Ein Leitfaden für Entwickler zu Prompt Engineering und LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [So erstellen Sie eine LLM-App für Unternehmen: Erkenntnisse aus GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Sie können auch in ihrem [Engineering-Blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) weitere Beiträge wie [diesen](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) stöbern, in denen gezeigt wird, wie diese Modelle und Techniken _angewendet werden_ um praktische Anwendungen voranzutreiben.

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

Wir haben gesehen, warum Prompt Engineering wichtig ist – nun wollen wir verstehen, wie Prompts _aufgebaut_ werden, damit wir verschiedene Techniken für eine effektivere Prompt-Gestaltung bewerten können.

### Einfacher Prompt

Beginnen wir mit dem einfachen Prompt: einer Texteingabe, die ohne weiteren Kontext an das Modell gesendet wird. Hier ein Beispiel: Wenn wir die ersten Worte der US-amerikanischen Nationalhymne an die OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) übermitteln, ergänzt es sofort _die Antwort_ um die nächsten Zeilen und veranschaulicht damit das grundlegende Vorhersageverhalten.

| Prompt (Eingabe)     | Vervollständigung (Ausgabe)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, sag, kannst du sehen | Es klingt, als würdest du mit dem Text der „The Star-Spangled Banner“, der Nationalhymne der Vereinigten Staaten, beginnen. Der vollständige Text lautet ... |

### Komplexer Prompt

Fügen wir diesem einfachen Prompt nun Kontext und Anweisungen hinzu. Die [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) ermöglicht es uns, einen komplexen Prompt als Sammlung von _Nachrichten_ mit folgenden Elementen zu erstellen:

- Eingabe/Ausgabe-Paare, die _die Eingabe des_ Benutzers und die _Antwort des_ Assistenten widerspiegeln.
- Eine Systemnachricht, die den Kontext für das Verhalten oder die Persönlichkeit des Assistenten festlegt.

Die Anfrage hat nun die unten gezeigte Form, in der die _Tokenisierung_ relevante Informationen aus Kontext und Konversation effektiv erfasst. Eine Änderung des Systemkontexts kann sich nun ebenso stark auf die Qualität der Vervollständigungen auswirken wie die Benutzereingaben.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Anweisungs-Prompt

In den obigen Beispielen war der Benutzer-Prompt eine einfache Textabfrage, die als Informationsanfrage interpretiert werden kann. Mit _Anweisungs-_ Prompts können wir den Text nutzen, um eine Aufgabe genauer zu beschreiben und der KI bessere Vorgaben zu machen. Hier ein Beispiel:

| Prompt (Eingabe)                                                                                                                                                                                                                         | Vervollständigung (Ausgabe)                                                                                                        | Anweisungstyp    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Schreibe eine Beschreibung des Bürgerkriegs                                                                                                                                                                                                   | _gab einen einfachen Absatz zurück_                                                                                              | Einfach              |
| Schreibe eine Beschreibung des Bürgerkriegs. Nenne wichtige Daten und Ereignisse und erläutere ihre Bedeutung                                                                                                                                     | _gab einen Absatz mit einer Liste wichtiger Ereignisdaten und Beschreibungen zurück_                                             | Komplex             |
| Schreibe eine Beschreibung des Bürgerkriegs in einem Absatz. Nenne in 3 Aufzählungspunkten wichtige Daten und ihre Bedeutung. Nenne in 3 weiteren Aufzählungspunkten wichtige historische Persönlichkeiten und ihre Beiträge. Gib die Ausgabe als JSON-Datei zurück | _gibt ausführlichere Details in einem Textfeld zurück, formatiert als JSON, das Sie in eine Datei kopieren und bei Bedarf validieren können_ | Komplex. Formatiert. |

## Primärinhalt

In den obigen Beispielen war der Prompt noch recht offen formuliert, sodass das LLM selbst entscheiden konnte, welcher Teil seiner vortrainierten Datensammlung relevant war. Beim _Primärinhalt-_ Entwurfsmuster wird der Eingabetext in zwei Teile aufgeteilt:

- eine Anweisung (für eine Aktion)
- relevanter Inhalt (der die Aktion beeinflusst)

Hier ein Beispiel, bei dem die Anweisung lautet: „Fasse dies in 2 Sätzen zusammen“.

| Prompt (Eingabe)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Vervollständigung (Ausgabe)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter ist der fünfte Planet von der Sonne aus und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten im Sonnensystem zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war den antiken Zivilisationen schon vor Beginn der aufgezeichneten Geschichte bekannt. Er ist nach dem römischen Gott Jupiter benannt.[19] Von der Erde aus betrachtet kann Jupiter so hell sein, dass sein reflektiertes Licht sichtbare Schatten wirft,[20] und ist im Durchschnitt nach Mond und Venus das dritthellste natürliche Objekt am Nachthimmel. <br/> **Fasse dies in 2 kurzen Sätzen zusammen** | Jupiter, der fünfte Planet von der Sonne aus, ist der größte Planet im Sonnensystem und dafür bekannt, zu den hellsten Objekten am Nachthimmel zu gehören. Er ist nach dem römischen Gott Jupiter benannt und ein Gasriese, dessen Masse zweieinhalbmal so groß ist wie die aller anderen Planeten im Sonnensystem zusammen. |

Der Primärinhalt kann auf verschiedene Weise eingesetzt werden, um effektivere Anweisungen zu formulieren:

- **Beispiele** – Statt dem Modell mit einer ausdrücklichen Anweisung zu sagen, was es tun soll, geben Sie ihm Beispiele dafür und lassen Sie es das Muster ableiten.
- **Hinweise** – Ergänzen Sie die Anweisung um einen „Hinweis“, der die Vervollständigung anstößt und das Modell zu relevanteren Antworten lenkt.
- **Vorlagen** – Dies sind wiederverwendbare „Rezepte“ für Prompts mit Platzhaltern (Variablen) die mit Daten für bestimmte Anwendungsfälle angepasst werden können.

Sehen wir uns diese in der Praxis an.

### Beispiele verwenden

Bei diesem Ansatz nutzen Sie den Primärinhalt, um dem Modell Beispiele für die gewünschte Ausgabe einer bestimmten Anweisung zu „geben“, und lassen es das Muster für die gewünschte Ausgabe ableiten. Je nach Anzahl der bereitgestellten Beispiele spricht man unter anderem von Zero-Shot-, One-Shot- und Few-Shot-Prompting.

Der Prompt besteht nun aus drei Komponenten:

- einer Aufgabenbeschreibung
- einigen Beispielen für die gewünschte Ausgabe
- dem Anfang eines neuen Beispiels (der zu einer impliziten Aufgabenbeschreibung wird)

| Lernart | Prompt (Eingabe)                                                                                                                                        | Vervollständigung (Ausgabe)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-Shot     | „Die Sonne scheint“. Übersetze ins Spanische                                                                                                            | „El Sol está brillando“.    |
| One-Shot      | „Die Sonne scheint“ => „El Sol está brillando“. <br> „Es ist ein kalter und windiger Tag“ =>                                                                 | „Es un día frío y ventoso“. |
| Few-Shot      | Der Spieler lief die Bases ab => Baseball <br/> Der Spieler schlug ein Ass => Tennis <br/> Der Spieler erzielte einen Six => Cricket <br/> Der Spieler machte einen Slam Dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Beachten Sie, dass wir eine ausdrückliche Anweisung geben mussten: („Ins Spanische übersetzen“) beim Zero-Shot-Prompting. Im One-Shot-Beispiel wird sie hingegen abgeleitet. Das Few-Shot-Beispiel zeigt, wie zusätzliche Beispiele dem Modell ermöglichen, ohne weitere Anweisungen genauere Schlussfolgerungen zu ziehen.

### Prompt-Hinweise

Eine weitere Technik zur Verwendung des Primärinhalts besteht darin, _Hinweise_ statt Beispielen bereitzustellen. In diesem Fall geben wir dem Modell einen kleinen Schubs in die richtige Richtung, indem wir _es mit einem Anfang versehen,_ der das gewünschte Antwortformat widerspiegelt. Das Modell „greift den Hinweis auf“ und setzt die Antwort entsprechend fort.

| Anzahl der Hinweise | Prompt (Eingabe)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Vervollständigung (Ausgabe)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter ist der fünfte Planet von der Sonne aus und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten im Sonnensystem zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war den antiken Zivilisationen schon vor Beginn der aufgezeichneten Geschichte bekannt. <br/>**Fasse dies zusammen**                                       | Jupiter ist der größte Planet in unserem Sonnensystem und der fünfte von der Sonne aus. Er ist ein Gasriese mit einer Masse von 1/1000stel der Sonnenmasse, aber schwerer als alle anderen Planeten zusammen. Antike Zivilisationen kannten Jupiter schon lange, und er ist am Nachthimmel leicht zu sehen.. |
| 1              | Jupiter ist der fünfte Planet von der Sonne aus und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten im Sonnensystem zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war den antiken Zivilisationen schon vor Beginn der aufgezeichneten Geschichte bekannt. <br/>**Fasse dies zusammen** <br/> Wir haben gelernt, dass Jupiter | der fünfte Planet von der Sonne aus und der größte im Sonnensystem ist. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten zusammen. Er ist mit bloßem Auge leicht zu sehen und seit der Antike bekannt.                        |
| 2              | Jupiter ist der fünfte Planet von der Sonne aus und der größte im Sonnensystem. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse, aber zweieinhalbmal so viel Masse wie alle anderen Planeten im Sonnensystem zusammen. Jupiter ist eines der hellsten Objekte am Nachthimmel, die mit bloßem Auge sichtbar sind, und war den antiken Zivilisationen schon vor Beginn der aufgezeichneten Geschichte bekannt. <br/>**Fasse dies zusammen** <br/> Die 3 wichtigsten Erkenntnisse:         | 1. Jupiter ist der fünfte Planet von der Sonne aus und der größte im Sonnensystem. <br/> 2. Er ist ein Gasriese mit einer Masse von einem Tausendstel der Sonnenmasse ...<br/> 3. Jupiter ist seit der Antike mit bloßem Auge sichtbar ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Prompt-Vorlagen

Eine Prompt-Vorlage ist ein _vordefiniertes Rezept für einen Prompt,_ das gespeichert und bei Bedarf wiederverwendet werden kann, um konsistente Benutzererlebnisse in großem Maßstab zu ermöglichen. In ihrer einfachsten Form besteht sie lediglich aus einer Sammlung von Prompt-Beispielen wie [diesem von OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) das sowohl die interaktiven Prompt-Komponenten (Benutzer- und Systemnachrichten) als auch das API-gesteuerte Anfrageformat enthält und so die Wiederverwendung unterstützt.

In einer komplexeren Form, wie bei [diesem Beispiel von LangChain,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) enthält sie _Platzhalter,_ die durch Daten aus verschiedenen Quellen ersetzt werden können, (etwa Benutzereingaben, Systemkontext, externe Datenquellen usw.) um dynamisch einen Prompt zu erstellen. So können wir eine Bibliothek wiederverwendbarer Prompts anlegen, mit denen sich konsistente Benutzererlebnisse ermöglichen lassen, **programmgesteuert** und in großem Maßstab.

Der eigentliche Wert von Vorlagen liegt schließlich in der Möglichkeit, _Prompt-Bibliotheken_ für branchenspezifische Anwendungsbereiche zu erstellen und zu veröffentlichen – wobei die Prompt-Vorlage dann _optimiert ist,_ um den anwendungsspezifischen Kontext oder Beispiele zu berücksichtigen, die Antworten für die jeweilige Zielgruppe relevanter und genauer machen. Das [Prompts For Edu-](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) Repository ist ein hervorragendes Beispiel für diesen Ansatz: Es stellt eine Prompt-Bibliothek für den Bildungsbereich zusammen und legt den Schwerpunkt auf wichtige Ziele wie Unterrichtsplanung, Lehrplangestaltung und Nachhilfe für Schüler usw.

## Ergänzende Inhalte

Wenn wir die Konstruktion eines Prompts als Kombination aus einer Anweisung (zur Aufgabe) und einem Ziel- (Primärinhalt)betrachten, dann ist _Sekundärinhalt_ wie zusätzlicher Kontext, den wir bereitstellen, um **die Ausgabe auf irgendeine Weise zu beeinflussen.**. Dabei kann es sich um Parameter, Formatierungsanweisungen, Themen-Taxonomien usw. handeln, die dem Modell dabei helfen können, _seine Antwort_ an die gewünschten Ziele oder Erwartungen der Benutzer anzupassen.

Zum Beispiel: Ein Kurskatalog mit umfangreichen Metadaten (wie Name, Beschreibung, Niveau, Metadaten-Tags, Dozent usw.) zu allen verfügbaren Kursen im Lehrplan:

- Wir können eine Anweisung formulieren, den „Kurskatalog für Herbst 2023 zusammenzufassen“.
- Wir können den Primärinhalt verwenden, um einige Beispiele für die gewünschte Ausgabe bereitzustellen.
- Wir können den Sekundärinhalt verwenden, um die 5 wichtigsten interessierenden „Tags“ festzulegen.

Das Modell kann nun eine Zusammenfassung im Format der wenigen Beispiele erstellen. Hat ein Ergebnis jedoch mehrere Tags, kann es die 5 im Sekundärinhalt festgelegten Tags priorisieren.

---

<!--
LESSON TEMPLATE:
Diese Einheit sollte das Kernkonzept behandeln #1.
Vertiefe das Konzept mit Beispielen und Referenzen.

KONZEPT #3:
Prompt-Engineering-Techniken.
Was sind einige grundlegende Techniken für Prompt Engineering?
Veranschauliche es anhand einiger Übungen.
-->

## Bewährte Verfahren für Prompting

Nachdem wir nun wissen, wie Prompts _erstellt_, werden können, können wir darüber nachdenken, wie wir sie _gestalten_ können, damit sie bewährten Verfahren entsprechen. Wir können dies in zwei Teile unterteilen: die richtige _Denkweise_ und die Anwendung der richtigen _Techniken_.

### Die richtige Denkweise beim Prompt Engineering

Prompt Engineering ist ein Prozess des Ausprobierens. Behalte daher drei allgemeine Leitfaktoren im Hinterkopf:

1. **Fachwissen ist wichtig.** Die Genauigkeit und Relevanz der Antwort hängen von der _Fachdomäne_ ab, in der die betreffende Anwendung oder der betreffende Nutzer tätig ist. Nutze deine Intuition und dein Fachwissen, um **Techniken anzupassen** und weiter zu verfeinern. Definiere zum Beispiel _domänenspezifische Persönlichkeiten_ in deinen System-Prompts oder verwende _domänenspezifische Vorlagen_ in deinen Benutzer-Prompts. Stelle ergänzende Inhalte bereit, die domänenspezifische Kontexte widerspiegeln, oder verwende _domänenspezifische Hinweise und Beispiele_ um das Modell zu vertrauten Nutzungsmustern zu führen.

2. **Das Modellverständnis ist wichtig.** Wir wissen, dass Modelle von Natur aus stochastisch sind. Auch die Implementierungen der Modelle können sich jedoch hinsichtlich des verwendeten Trainingsdatensatzes unterscheiden (des vortrainierten Wissens), der gebotenen Funktionen (z. B. über API oder SDK) und der Art der Inhalte, für die sie optimiert sind (z. B. Code, Bilder oder Text). Verstehe die Stärken und Grenzen des verwendeten Modells und nutze dieses Wissen, um _Aufgaben zu priorisieren_ oder _angepasste Vorlagen_ zu erstellen, die auf die Fähigkeiten des Modells abgestimmt sind.

3. **Iteration und Validierung sind wichtig.** Modelle entwickeln sich rasant weiter, ebenso die Techniken für Prompt Engineering. Als Fachkundige oder Fachkundiger verfügst du möglicherweise über zusätzlichen Kontext oder Kriterien für _deine_ spezielle Anwendung, die für die breitere Community nicht gelten. Nutze Tools und Techniken für Prompt Engineering, um die Erstellung von Prompts anzustoßen, und überarbeite und überprüfe anschließend die Ergebnisse mithilfe deiner eigenen Intuition und deines Fachwissens. Halte deine Erkenntnisse fest und erstelle eine **Wissensdatenbank** (z. B. Prompt-Bibliotheken) die anderen als neue Grundlage dienen und künftige Iterationen beschleunigen kann.

## Bewährte Verfahren

Sehen wir uns nun gängige bewährte Verfahren an, die von Fachleuten bei [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) und [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) empfohlen werden.

| Was                              | Warum                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Bewerte die neuesten Modelle.       | Neue Modellgenerationen bieten wahrscheinlich bessere Funktionen und eine höhere Qualität, können aber auch höhere Kosten verursachen. Bewerte ihre Auswirkungen und entscheide dann über eine Migration.                                                                                |
| Anweisungen und Kontext trennen   | Prüfe, ob dein Modell/anbieter _Trennzeichen definiert_ um Anweisungen sowie primäre und sekundäre Inhalte klarer voneinander abzugrenzen. Dadurch können Modelle Tokens genauer gewichten.                                                         |
| Sei spezifisch und eindeutig             | Gib mehr Details zum gewünschten Kontext, Ergebnis, Umfang, Format, Stil usw. an. Das verbessert sowohl die Qualität als auch die Konsistenz der Antworten. Halte bewährte Vorgehensweisen in wiederverwendbaren Vorlagen fest.                                                          |
| Beschreibe anschaulich und verwende Beispiele      | Modelle reagieren möglicherweise besser auf einen Ansatz nach dem Prinzip „zeigen und erklären“. Beginne mit einem `zero-shot` Ansatz, bei dem du eine Anweisung gibst (aber keine Beispiele) und probiere dann `few-shot` als Verfeinerung einige Beispiele für die gewünschte Ausgabe bereitzustellen. Verwende Analogien. |
| Nutze Hinweise, um Vervollständigungen anzustoßen | Lenke das Modell in Richtung des gewünschten Ergebnisses, indem du ihm einige einleitende Wörter oder Formulierungen gibst, die es als Ausgangspunkt für die Antwort verwenden kann.                                                                                                               |
| Verstärke die Anweisungen                       | Manchmal musst du dich dem Modell gegenüber wiederholen. Gib Anweisungen vor und nach deinem Hauptinhalt, verwende eine Anweisung zusammen mit einem Hinweis usw. Experimentiere und überprüfe, was funktioniert.                                                         |
| Die Reihenfolge ist wichtig                     | Die Reihenfolge, in der du dem Modell Informationen präsentierst, kann sich auf die Ausgabe auswirken – selbst bei Lernbeispielen, dank des Aktualitätseffekts. Probiere verschiedene Optionen aus, um herauszufinden, was am besten funktioniert.                                                               |
| Gib dem Modell einen Ausweg           | Gib dem Modell eine _Fallback-_ Antwort, die es ausgeben kann, wenn es die Aufgabe aus irgendeinem Grund nicht erledigen kann. Dadurch lässt sich die Wahrscheinlichkeit falscher oder erfundener Antworten verringern.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Wie bei jeder bewährten Vorgehensweise solltest du bedenken, dass _die Ergebnisse variieren können_ je nach Modell, Aufgabe und Fachdomäne. Nutze diese Empfehlungen als Ausgangspunkt und experimentiere, um herauszufinden, was für dich am besten funktioniert. Bewerte deinen Prompt-Engineering-Prozess regelmäßig neu, wenn neue Modelle und Tools verfügbar werden, und achte dabei auf die Skalierbarkeit des Prozesses und die Qualität der Antworten.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Aufgabe

Glückwunsch! Du hast das Ende der Lektion erreicht! Jetzt ist es an der Zeit, einige dieser Konzepte und Techniken anhand konkreter Beispiele auszuprobieren!

Für unsere Aufgabe verwenden wir ein Jupyter Notebook mit Übungen, die du interaktiv bearbeiten kannst. Du kannst das Notebook auch um eigene Markdown- und Code-Zellen erweitern, um Ideen und Techniken selbst zu erkunden.

### Forke zunächst das Repository und

- (Empfohlen) starte GitHub Codespaces
- (Alternativ) klone das Repository auf dein lokales Gerät und verwende es mit Docker Desktop
- (Alternativ) öffne das Notebook mit deiner bevorzugten Notebook-Laufzeitumgebung.

### Konfiguriere als Nächstes deine Umgebungsvariablen

- Kopiere die `.env.copy` Datei im Stammverzeichnis des Repositorys nach `.env` und trage die `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` und `AZURE_OPENAI_DEPLOYMENT` Werte ein. Kehre zum Abschnitt [Learning Sandbox](#learning-sandbox) zurück, um zu erfahren, wie.

### Öffne als Nächstes das Jupyter Notebook

- Wähle den Laufzeit-Kernel aus. Wenn du Option 1 oder 2 verwendest, wähle **Python (GenAI-Kurs)**, den vom Dev-Container bereitgestellten Python-3.14.11-Kernel.

Du kannst jetzt mit den Übungen beginnen. Beachte, dass es hier keine _richtigen oder falschen_ Antworten gibt – es geht nur darum, durch Ausprobieren verschiedene Möglichkeiten zu erkunden und ein Gespür dafür zu entwickeln, was bei einem bestimmten Modell und Anwendungsbereich funktioniert.

_Aus diesem Grund gibt es in dieser Lektion keine Abschnitte mit Code-Lösungen. Stattdessen enthält das Notebook Markdown-Zellen mit dem Titel „My Solution:“, die beispielhafte Ausgaben zur Orientierung zeigen.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Wissensüberprüfung

Welche der folgenden Optionen ist ein guter Prompt, der einige sinnvolle bewährte Verfahren berücksichtigt?

1. Zeig mir ein Bild von einem roten Auto
2. Zeig mir ein Bild von einem roten Volvo XC90, der am Rand einer Klippe geparkt ist, während die Sonne untergeht
3. Zeig mir ein Bild von einem roten Volvo XC90

A: 2, das ist der beste Prompt, da er Details zum „Was“ enthält und konkret wird (Es geht nicht um irgendein Auto, sondern um eine bestimmte Marke und ein bestimmtes Modell) und außerdem wird die Umgebung beschrieben. 3 ist die zweitbeste Option, da auch sie viele Details enthält.

## 🚀 Herausforderung

Finde heraus, ob du die „Hinweis“-Technik mit diesem Prompt nutzen kannst: Vervollständige den Satz „Zeig mir ein Bild von einem roten Volvo und “. Was antwortet das Modell, und wie würdest du den Prompt verbessern?

## Großartige Arbeit! Setze dein Lernen fort

Möchtest du mehr über verschiedene Konzepte des Prompt Engineering erfahren? Besuche die [Seite zum vertiefenden Lernen](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) und entdecke weitere hilfreiche Ressourcen zu diesem Thema.

Weiter geht es mit Lektion 5. Dort sehen wir uns [fortgeschrittene Prompting-Techniken](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->