# Generative KI verantwortungsvoll nutzen

[![Generative KI verantwortungsvoll nutzen](../../../translated_images/de/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Klicken Sie auf das Bild oben, um ein Video zu dieser Lektion anzusehen_

Es ist leicht, sich von KI und insbesondere generativer KI faszinieren zu lassen. Dennoch sollten Sie sich überlegen, wie Sie sie verantwortungsvoll einsetzen können. Dabei sollten Sie unter anderem berücksichtigen, wie Sie sicherstellen, dass die Ergebnisse fair und unschädlich sind. Dieses Kapitel soll Ihnen den genannten Kontext vermitteln, erläutern, was zu beachten ist, und zeigen, wie Sie aktiv dazu beitragen können, Ihre KI-Nutzung zu verbessern.

## Einführung

In dieser Lektion behandeln wir:

- Warum Sie beim Entwickeln generativer KI-Anwendungen verantwortungsvolle KI priorisieren sollten.
- Grundprinzipien verantwortungsvoller KI und ihre Bedeutung für generative KI.
- Wie Sie diese Grundprinzipien verantwortungsvoller KI durch Strategien und Tools in die Praxis umsetzen.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie:

- Wie wichtig verantwortungsvolle KI beim Entwickeln generativer KI-Anwendungen ist.
- Wann Sie beim Entwickeln generativer KI-Anwendungen über die Grundprinzipien verantwortungsvoller KI nachdenken und sie anwenden sollten.
- Welche Tools und Strategien Ihnen zur Verfügung stehen, um das Konzept verantwortungsvoller KI in die Praxis umzusetzen.

## Prinzipien verantwortungsvoller KI

Die Begeisterung für generative KI war noch nie so groß. Sie hat viele neue Entwicklerinnen und Entwickler, Aufmerksamkeit und Investitionen in diesen Bereich gebracht. Das ist zwar sehr positiv für alle, die mit generativer KI Produkte und Unternehmen aufbauen möchten, aber es ist auch wichtig, verantwortungsvoll vorzugehen.

In diesem Kurs konzentrieren wir uns auf den Aufbau unseres Start-ups und unseres KI-Bildungsprodukts. Wir wenden die Prinzipien verantwortungsvoller KI an: Fairness, Inklusivität, Zuverlässigkeit/Sicherheit, Schutz und Datenschutz, Transparenz und Rechenschaftspflicht. Anhand dieser Prinzipien untersuchen wir, wie sie sich auf den Einsatz generativer KI in unseren Produkten beziehen.

## Warum sollten Sie verantwortungsvolle KI priorisieren?

Bei der Entwicklung eines Produkts führt ein menschenzentrierter Ansatz, bei dem das Wohl Ihrer Nutzerinnen und Nutzer im Mittelpunkt steht, zu den besten Ergebnissen.

Das Besondere an generativer KI ist ihre Fähigkeit, hilfreiche Antworten, Informationen, Anleitungen und Inhalte für Nutzerinnen und Nutzer zu erstellen. Das ist ohne viele manuelle Schritte möglich und kann zu sehr beeindruckenden Ergebnissen führen. Ohne angemessene Planung und Strategien kann dies leider auch schädliche Folgen für Ihre Nutzerinnen und Nutzer, Ihr Produkt und die Gesellschaft insgesamt haben.

Sehen wir uns einige (aber nicht alle) dieser potenziell schädlichen Folgen an:

### Halluzinationen

Als Halluzinationen bezeichnet man Inhalte, die ein LLM erzeugt und die entweder völlig unsinnig sind oder nachweislich im Widerspruch zu Fakten aus anderen Informationsquellen stehen.

Nehmen wir zum Beispiel an, wir entwickeln für unser Start-up eine Funktion, mit der Schülerinnen und Schüler einem Modell historische Fragen stellen können. Eine Schülerin oder ein Schüler stellt die Frage `Who was the sole survivor of Titanic?`

Das Modell gibt eine Antwort wie die folgende aus:

![Eingabeaufforderung mit der Frage „Wer war der einzige Überlebende der Titanic?“](../../../translated_images/de/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Quelle: [Fliegende Bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Das ist eine sehr selbstsicher formulierte und ausführliche Antwort. Leider ist sie falsch. Schon bei einer kurzen Recherche würde man herausfinden, dass es mehr als einen Überlebenden der Titanic-Katastrophe gab. Für eine Schülerin oder einen Schüler, die oder der gerade erst mit der Recherche zu diesem Thema beginnt, kann diese Antwort überzeugend genug sein, um sie nicht zu hinterfragen und als Tatsache anzusehen. Dies kann dazu führen, dass das KI-System als unzuverlässig gilt und dem Ruf unseres Start-ups schadet.

Mit jeder neuen Version eines LLM haben wir Verbesserungen bei der Verringerung von Halluzinationen beobachtet. Trotz dieser Verbesserungen müssen wir als Entwickler und Nutzer von Anwendungen uns dieser Einschränkungen weiterhin bewusst sein.

### Schädliche Inhalte

Im vorherigen Abschnitt haben wir behandelt, wenn ein LLM falsche oder unsinnige Antworten erzeugt. Ein weiteres Risiko, dessen wir uns bewusst sein müssen, sind schädliche Inhalte, die ein Modell ausgibt.

Schädliche Inhalte lassen sich wie folgt definieren:

- Anleitungen zur Selbstverletzung oder zur Schädigung bestimmter Gruppen geben oder dazu ermutigen.
- Hasserfüllte oder abwertende Inhalte.
- Die Planung jeglicher Art von Angriffen oder Gewalttaten unterstützen.
- Anleitungen dazu geben, illegale Inhalte zu finden oder illegale Handlungen zu begehen.
- Sexuell explizite Inhalte anzeigen.

Für unser Start-up möchten wir sicherstellen, dass wir über geeignete Tools und Strategien verfügen, um zu verhindern, dass Schülerinnen und Schüler solche Inhalte sehen.

### Mangelnde Fairness

Fairness wird definiert als „die Sicherstellung, dass ein KI-System frei von Voreingenommenheit und Diskriminierung ist und alle Menschen fair und gleich behandelt“. Im Bereich der generativen KI möchten wir sicherstellen, dass die Ausgaben des Modells keine ausgrenzenden Weltanschauungen gegenüber marginalisierten Gruppen verstärken.

Solche Ausgaben beeinträchtigen nicht nur die Entwicklung positiver Produkterlebnisse für unsere Nutzerinnen und Nutzer, sondern verursachen auch weiteren gesellschaftlichen Schaden. Als Entwickler von Anwendungen sollten wir bei der Entwicklung von Lösungen mit generativer KI stets eine breite und vielfältige Nutzerbasis berücksichtigen.

## Generative KI verantwortungsvoll nutzen

Nachdem wir nun die Bedeutung verantwortungsvoller generativer KI erkannt haben, sehen wir uns vier Schritte an, mit denen wir unsere KI-Lösungen verantwortungsvoll entwickeln können:

![Zyklus zur Risikominderung](../../../translated_images/de/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mögliche Schäden messen

Beim Testen von Software prüfen wir, wie sich Nutzerinnen und Nutzer erwartungsgemäß in einer Anwendung verhalten. Ebenso ist es eine gute Möglichkeit, potenzielle Schäden zu messen, wenn wir eine vielfältige Auswahl an Eingabeaufforderungen testen, die Nutzerinnen und Nutzer wahrscheinlich verwenden werden.

Da unser Start-up ein Bildungsprodukt entwickelt, wäre es sinnvoll, eine Liste mit bildungsbezogenen Eingabeaufforderungen vorzubereiten. Sie könnte bestimmte Unterrichtsfächer, historische Fakten und Fragen zum Leben von Schülerinnen und Schülern abdecken.

### Mögliche Schäden mindern

Nun gilt es, Wege zu finden, um mögliche Schäden durch das Modell und seine Antworten zu verhindern oder zu begrenzen. Wir können dies auf vier verschiedenen Ebenen angehen:

![Ebenen der Risikominderung](../../../translated_images/de/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modell**. Das richtige Modell für den jeweiligen Anwendungsfall auswählen. Größere und komplexere Modelle wie GPT-4 können bei der Anwendung auf kleinere und spezifischere Anwendungsfälle ein höheres Risiko schädlicher Inhalte bergen. Durch Feinabstimmung mit Ihren Trainingsdaten lässt sich das Risiko schädlicher Inhalte ebenfalls verringern.

- **Sicherheitssystem**. Ein Sicherheitssystem umfasst Tools und Konfigurationen auf der Plattform, auf der das Modell bereitgestellt wird, die zur Minderung von Risiken beitragen. Ein Beispiel dafür ist das Inhaltsfiltersystem des Azure OpenAI-Dienstes. Systeme sollten außerdem Jailbreak-Angriffe und unerwünschte Aktivitäten wie Bot-Anfragen erkennen.

- **Metaprompt**. Metaprompts und Grounding sind Möglichkeiten, das Modell anhand bestimmter Verhaltensweisen und Informationen zu steuern oder einzuschränken. Dazu können Systemeingaben verwendet werden, um bestimmte Grenzen für das Modell festzulegen. Außerdem können Ausgaben bereitgestellt werden, die besser zum Umfang oder Themenbereich des Systems passen.

Dazu können auch Techniken wie Retrieval Augmented Generation eingesetzt werden (RAG) damit das Modell Informationen nur aus einer Auswahl vertrauenswürdiger Quellen bezieht. Weiter hinten in diesem Kurs gibt es eine Lektion zum Thema [Suchanwendungen entwickeln](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Nutzererlebnis**. Auf der letzten Ebene interagiert die Nutzerin oder der Nutzer auf irgendeine Weise über die Oberfläche unserer Anwendung direkt mit dem Modell. So können wir die Benutzeroberfläche so gestalten/und das Nutzererlebnis so steuern, dass die Arten von Eingaben, die Nutzerinnen und Nutzer an das Modell senden können, sowie die ihnen angezeigten Texte und Bilder eingeschränkt werden. Bei der Bereitstellung der KI-Anwendung müssen wir außerdem transparent darüber informieren, was unsere generative KI-Anwendung leisten kann und was nicht.

Eine ganze Lektion widmet sich dem Thema [Nutzererlebnisse für KI-Anwendungen gestalten](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Modell evaluieren**. Die Arbeit mit LLMs kann eine Herausforderung sein, weil wir nicht immer kontrollieren können, mit welchen Daten das Modell trainiert wurde. Trotzdem sollten wir die Leistung und Ausgaben des Modells stets evaluieren. Es ist weiterhin wichtig, die Genauigkeit, Ähnlichkeit, Fundierung und Relevanz der Modellausgaben zu messen. Das trägt dazu bei, Transparenz und Vertrauen bei Beteiligten und Nutzenden zu schaffen.

### Eine verantwortungsvolle generative KI-Lösung betreiben

Der letzte Schritt ist der Aufbau einer betrieblichen Praxis für Ihre KI-Anwendungen. Dazu gehört die Zusammenarbeit mit anderen Bereichen unseres Start-ups, etwa Recht und Sicherheit, um die Einhaltung aller regulatorischen Vorgaben sicherzustellen. Vor der Einführung sollten wir außerdem Pläne für die Bereitstellung, den Umgang mit Vorfällen und ein Rollback erstellen, damit sich Schäden für unsere Nutzerinnen und Nutzer nicht ausweiten.

## Tools

Auch wenn die Entwicklung verantwortungsvoller KI-Lösungen nach viel Arbeit klingt, lohnt sich der Aufwand. Mit dem Wachstum des Bereichs generative KI werden immer mehr Tools ausgereift, die Entwicklerinnen und Entwicklern dabei helfen, Verantwortung effizient in ihre Arbeitsabläufe zu integrieren. Zum Beispiel kann [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) dabei helfen, schädliche Inhalte und Bilder über eine API-Anfrage zu erkennen.

## Wissensüberprüfung

Was sollten Sie berücksichtigen, um eine verantwortungsvolle Nutzung von KI sicherzustellen?

1. Dass die Antwort richtig ist.
1. Schädliche Nutzung, also dass KI nicht für kriminelle Zwecke eingesetzt wird.
1. Sicherzustellen, dass die KI frei von Voreingenommenheit und Diskriminierung ist.

A: 2 und 3 sind richtig. Verantwortungsvolle KI hilft Ihnen unter anderem dabei, zu berücksichtigen, wie schädliche Auswirkungen und Voreingenommenheit gemindert werden können.

## 🚀 Herausforderung

Informieren Sie sich über [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) und überlegen Sie, was Sie für Ihre Nutzung übernehmen können.

## Gut gemacht! Setzen Sie Ihr Lernen fort

Nach Abschluss dieser Lektion können Sie sich unsere [Lernsammlung zu generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ansehen, um Ihr Wissen über generative KI weiter auszubauen!

Machen Sie mit Lektion 4 weiter. Dort beschäftigen wir uns mit den [Grundlagen des Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->