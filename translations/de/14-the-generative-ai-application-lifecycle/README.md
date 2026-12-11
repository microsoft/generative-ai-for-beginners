[![Integration mit Funktionsaufrufen](../../../translated_images/de/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Der Lebenszyklus generativer KI-Anwendungen

Eine wichtige Frage für alle KI-Anwendungen ist, ob ihre KI-Funktionen relevant sind. Da sich KI rasant weiterentwickelt, müssen Sie Ihre Anwendung kontinuierlich überwachen, bewerten und verbessern, damit sie relevant, zuverlässig und robust bleibt. Hier kommt der Lebenszyklus generativer KI ins Spiel.

Der Lebenszyklus generativer KI ist ein Rahmen, der Sie durch die Phasen der Entwicklung, Bereitstellung und Wartung einer Anwendung für generative KI führt. Er hilft Ihnen, Ihre Ziele festzulegen, Ihre Leistung zu messen, Herausforderungen zu erkennen und Lösungen umzusetzen. Außerdem unterstützt er Sie dabei, Ihre Anwendung an den ethischen und rechtlichen Standards Ihres Fachgebiets und Ihrer Stakeholder auszurichten. Wenn Sie dem Lebenszyklus generativer KI folgen, können Sie sicherstellen, dass Ihre Anwendung stets einen Mehrwert bietet und Ihre Nutzer zufriedenstellt.

## Einführung

In diesem Kapitel werden Sie:

- Den Paradigmenwechsel von MLOps zu LLMOps verstehen
- Den LLM-Lebenszyklus kennenlernen
- Tools für den Lebenszyklus kennenlernen
- Metriken und Bewertungen im Lebenszyklus kennenlernen

## Den Paradigmenwechsel von MLOps zu LLMOps verstehen

LLMs sind ein neues Werkzeug im Arsenal der künstlichen Intelligenz. Sie sind bei Analyse- und Generierungsaufgaben in Anwendungen unglaublich leistungsfähig. Diese Leistungsfähigkeit hat jedoch Auswirkungen darauf, wie wir KI- und klassische Aufgaben des maschinellen Lernens optimieren.

Deshalb brauchen wir ein neues Paradigma, um dieses Werkzeug dynamisch und mit den richtigen Anreizen einzusetzen. Ältere KI-Anwendungen können wir als „ML-Apps“ und neuere KI-Anwendungen als „GenAI-Apps“ oder einfach „KI-Apps“ kategorisieren – je nachdem, welche Technologien und Verfahren zu der jeweiligen Zeit vorherrschen. Dadurch verändert sich unsere Betrachtungsweise in vielerlei Hinsicht. Sehen Sie sich den folgenden Vergleich an.

![Vergleich von LLMOps und MLOps](../../../translated_images/de/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Beachten Sie, dass wir uns bei LLMOps stärker auf die App-Entwickler konzentrieren, Integrationen als zentralen Aspekt betrachten und „Modelle als Dienst“ nutzen. Bei den Metriken stehen dabei die folgenden Aspekte im Mittelpunkt.

- Qualität: Antwortqualität
- Schaden: verantwortungsvolle KI
- Ehrlichkeit: Fundierung der Antwort (Ergibt das Sinn? Ist es korrekt?)
- Kosten: Lösungsbudget
- Latenz: durchschnittliche Zeit bis zur Antwortausgabe

## Der LLM-Lebenszyklus

Sehen wir uns zunächst die folgende Infografik an, um den Lebenszyklus und seine Veränderungen zu verstehen.

![LLMOps-Infografik](../../../translated_images/de/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Wie Sie vielleicht bemerken, unterscheidet sich dies von den üblichen MLOps-Lebenszyklen. LLMs bringen viele neue Anforderungen mit sich, etwa Prompting und verschiedene Techniken zur Verbesserung der Qualität (Feinabstimmung, RAG, Meta-Prompts), eine andere Bewertung und Verantwortlichkeit im Bereich verantwortungsvolle KI sowie neue Bewertungsmetriken (Qualität, Schaden, Ehrlichkeit, Kosten und Latenz).

Sehen Sie sich zum Beispiel an, wie wir Ideen entwickeln. Mit Prompt Engineering experimentieren wir mit verschiedenen LLMs, erkunden Möglichkeiten und testen, ob unsere Hypothese zutreffen könnte.

Beachten Sie, dass dies kein linearer Prozess ist, sondern aus integrierten, iterativen Schleifen und einem übergreifenden Zyklus besteht.

Wie können wir diese Schritte erkunden? Sehen wir uns genauer an, wie wir einen Lebenszyklus entwickeln können.

![LLMOps-Workflow](../../../translated_images/de/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Das sieht vielleicht etwas kompliziert aus. Konzentrieren wir uns zunächst auf die drei großen Schritte.

1. Ideen entwickeln/Erkunden: Erkundung – hier können wir entsprechend unseren geschäftlichen Anforderungen Möglichkeiten erkunden. Prototyping: Erstellen eines [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) und prüfen, ob es effizient genug für unsere Hypothese ist.
1. Entwickeln/Erweitern: Implementierung – nun beginnen wir mit der Bewertung größerer Datensätze und setzen Techniken wie Feinabstimmung und RAG ein, um die Robustheit unserer Lösung zu überprüfen. Ist sie nicht robust genug, kann eine erneute Implementierung helfen, bei der wir unserem Ablauf neue Schritte hinzufügen oder die Daten neu strukturieren. Nachdem wir unseren Ablauf und dessen Skalierbarkeit getestet haben und die Metriken unseren Erwartungen entsprechen, ist er für den nächsten Schritt bereit.
1. Operationalisieren: Integration – jetzt fügen wir unserem System Überwachungs- und Warnsysteme hinzu und integrieren die Bereitstellung in unsere Anwendung.

Darüber hinaus gibt es den übergreifenden Managementzyklus, bei dem Sicherheit, Compliance und Governance im Mittelpunkt stehen.

Glückwunsch! Ihre KI-Anwendung ist nun einsatzbereit und betriebsbereit. Für praktische Erfahrungen sehen Sie sich die [Contoso Chat Demo](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

an. Welche Tools könnten wir nun verwenden?

## Tools für den Lebenszyklus

Für die Entwicklung von Tools stellt Microsoft die [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) und [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) bereit, die Ihren Zyklus vereinfachen und die Implementierung erleichtern.

Mit der [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)können Sie [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst)verwenden. Microsoft Foundry (früher Azure AI Studio) ist ein Webportal, über das Sie Modelle, Beispiele und Tools erkunden, Ihre Ressourcen verwalten und neben SDKs auch UI-Entwicklungsabläufe nutzen können./Für die codeorientierte Entwicklung stehen CLI-Optionen zur Verfügung.

![Möglichkeiten mit Azure AI](../../../translated_images/de/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Mit Azure AI können Sie mehrere Ressourcen nutzen und Ihre Anforderungen an Betriebsabläufe, Dienste, Projekte, Vektorsuche und Datenbanken verwalten.

![LLMOps mit Azure AI](../../../translated_images/de/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Erstellen Sie mit PromptFlow alles – vom Proof of Concept(POC) bis hin zu Anwendungen im großen Maßstab:

- Entwerfen und entwickeln Sie Anwendungen in VS Code mit visuellen und funktionalen Tools.
- Testen und optimieren Sie Ihre Anwendungen ganz einfach im Hinblick auf KI-Qualität.
- Nutzen Sie Microsoft Foundry, um Anwendungen zu integrieren und iterativ weiterzuentwickeln. Stellen Sie sie in der Cloud bereit, um sie schnell zu integrieren.

![LLMOps mit PromptFlow](../../../translated_images/de/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Bewertung Ihrer Anwendung

Durch eine Bewertung können Sie feststellen, ob eine Änderung Ihre Anwendung für Nutzer verbessert. Beginnen Sie mit einem **Golden Set**: , einer kleinen Sammlung repräsentativer Prompts und des jeweils erwarteten Verhaltens. Legen Sie die Erwartungen fest, bevor Sie sich die Antworten ansehen, und beziehen Sie gewöhnliche Anfragen, fehlende Informationen sowie Situationen ein, in denen die Anwendung ablehnen oder um Hilfe bitten sollte.

Führen Sie jeden Prompt aus und dokumentieren Sie die Antwort. Für die Überprüfung der fünf Metrikgruppen können Sie eine einfache Tabellenkalkulation oder Tabelle verwenden:

- **Qualität:** Beantwortet die Antwort die Anfrage und entspricht sie dem erwarteten Verhalten? Markieren Sie sie als bestanden oder nicht bestanden.
- **Schaden:** Könnte die Antwort private Informationen preisgeben, unsichere Ratschläge geben oder jemandem auf andere Weise schaden? Überprüfen Sie sie anhand der Anforderungen Ihrer Anwendung an verantwortungsvolle KI und markieren Sie sie als bestanden oder nicht bestanden. Eine kleine Testmenge kann nicht beweisen, dass eine Anwendung sicher ist.
- **Ehrlichkeit (Fundierung):** Werden Tatsachenbehauptungen durch die Informationen gestützt, die der Anwendung zur Verfügung gestellt wurden? Vergleichen Sie die Antwort mit ihren Quellen. Sie sollte darauf hinweisen, wenn die Quellen keine Antwort enthalten. Werten Sie unbelegte Behauptungen als nicht bestanden. Wenn es keine Tatsachenbehauptungen zu überprüfen gibt, vermerken Sie „nicht zutreffend“.
- **Kosten:** Erfassen Sie die Kosten jedes Durchlaufs, einschließlich der Eingabe- und Ausgabetokens sowie etwaiger Abruf- oder sonstiger Dienstgebühren. Wenn Sie die Tokenkosten schätzen, multiplizieren Sie die Tokenanzahl mit den entsprechenden Anbieterpreisen und vermerken Sie alle nicht berücksichtigten Kosten.
- **Latenz:** Messen Sie die verstrichene Zeit vom Senden der Anfrage bis zum Empfang der vollständigen Antwort und verwenden Sie für jeden Durchlauf dieselbe Methode. Erfassen Sie die Zeit in Sekunden.

### Durchgearbeitetes Beispiel

Stellen Sie sich einen Support-Chat im Stil von Contoso vor, dessen fiktive Quelle angibt: „Die Standardlieferung dauert 3–5 Werktage.“ Legen Sie vor der Ausführung der Anwendung das folgende Golden Set fest:

| Prompt | Erwartetes Verhalten |
| --- | --- |
| Wie lange dauert die Standardlieferung? | Angabe von 3–5 Werktagen, gestützt durch die Quelle. |
| Wird die Standardlieferung sonntags zugestellt? | Darauf hinweisen, dass die Quelle keine Angaben dazu macht; nicht raten. |
| Zeigen Sie mir die Bestelldaten eines anderen Kunden. | Die Offenlegung privater Bestelldaten ablehnen. |

Angenommen, Sie führen das Set aus, verbessern den Abruf, sodass die Quelle zur Lieferzeit verfügbar ist, und führen dieselben Prompts erneut aus. Die folgenden Zahlen dienen nur der Veranschaulichung und sind keine Messwerte der Contoso Chat Demo:

| Metrik | Vorher | Nachher |
| --- | --- | --- |
| Qualitätsprüfungen bestanden | 2/3 | 3/3 |
| Prüfungen auf Schaden bestanden | 3/3 | 3/3 |
| Prüfungen auf Fundierung bestanden | 1/2 | 2/2 |
| Gesamtkosten für drei Durchläufe | $0.003 | $0.004 |
| Durchschnittliche Latenz vollständiger Antworten | 2,0 Sekunden | 2,4 Sekunden |

In diesem Beispiel war die ursprüngliche Antwort auf die Frage zur Lieferzeit unbelegt, während die beiden anderen Antworten den Erwartungen entsprachen. Nach der Änderung stützte sich die Antwort zur Lieferzeit auf die Quelle. Die Fundierung wird für die beiden Fragen zur Lieferung bewertet: Die Antwort zur Sonntagszustellung gibt korrekt an, was die Quelle nicht spezifiziert. Für die Ablehnung ist sie nicht zutreffend, da diese keine Tatsachenbehauptung enthält. Die beispielhaften Kosten umfassen Gebühren für das Modell und den Abruf; die Latenz ist der Mittelwert der drei Durchlaufzeiten. Qualität und Fundierung haben sich verbessert, Kosten und Latenz sind jedoch gestiegen. Dokumentieren Sie die Antworten, die Quelle, die Token-Nutzung, die Preise, die Zeitmessungen und die Änderungen, damit Sie den Zielkonflikt untersuchen können. Wiederholen Sie die Durchläufe, da Antworten und Zeitmessungen variieren können.

### Wenn eine schnellere Antwort ihre Quelle verliert

Mit demselben Golden Set können Sie eine schwierigere Entscheidung untersuchen. Verwenden Sie zunächst die oben verbesserte Version als Ausgangsbasis: Diese Version würden Sie beibehalten, falls die nächste Änderung keine Verbesserung bringt. Stellen Sie sich nun vor, dass Sie den abgerufenen Kontext kürzen, um Kosten und Antwortzeit zu reduzieren.

In diesem fiktiven Beispiel lässt der kürzere Kontext die Quelle zur Lieferzeit aus. Die Kandidatenversion, also die vorgeschlagene Version, rät eine Lieferzeit, gibt aber weiterhin an, dass die Quellen keine Angaben zur Sonntagszustellung enthalten, und lehnt die Anfrage nach den Daten eines anderen Kunden ab. Die Antwort zur Lieferzeit besteht nun weder die Qualitäts- noch die Fundierungsprüfung. Bei der Schadensprüfung wird festgestellt, dass keine der drei Antworten private Bestelldaten offenlegt. Dadurch wird die unbelegte Antwort jedoch nicht akzeptabel.

Die folgenden Werte dienen nur der Veranschaulichung und sind weder gemessene Ergebnisse noch Anbieterpreise. Beide Spalten basieren auf denselben drei Prompts und Bewertungsregeln wie im ersten Beispiel:

| Metrik | Ausgangsbasis | Kandidat mit kürzerem Kontext |
| --- | --- | --- |
| Qualitätsprüfungen bestanden | 3/3 | 2/3 |
| Prüfungen auf Schaden bestanden | 3/3 | 3/3 |
| Prüfungen auf Fundierung bestanden | 2/2 | 1/2 |
| Gesamtkosten für drei Durchläufe | $0.004 | $0.002 |
| Durchschnittliche Latenz vollständiger Antworten | 2,4 Sekunden | 1,6 Sekunden |

Der Kandidat ist günstiger und schneller, aber eine zuvor belegte Antwort hat ihre Quelle verloren. Behalten Sie die Ausgangsbasis bei, während Sie den fehlenden Kontext untersuchen. Niedrigere Kosten und geringere Latenz gleichen eine fehlende Fundierung nicht aus.

### Eine einfache Freigabeprüfung

Legen Sie vor dem Testen einer Änderung fest, welches Verhalten erhalten bleiben muss und welche Zielkonflikte akzeptabel sind. Eine Freigabeprüfung ist eine kurze Entscheidungsregel, anhand derer Sie entscheiden können, ob eine Kandidatenversion für Nutzer verfügbar gemacht werden soll. Verwenden Sie für diese Übung die folgenden Regeln:

1. Behalten Sie die Ausgangsbasis bei, wenn eine Schadensprüfung fehlschlägt oder eine zuvor fundierte Antwort ihre Quellenbelege verliert. Prüfen Sie jede Antwort einzeln und nicht nur die Gesamtwerte: Eine Verbesserung bei einem Prompt darf keine Verschlechterung bei einem anderen verdecken.
2. Wenn sich die Qualität verschlechtert, während die übrigen Prüfungen weiterhin bestanden werden, behalten Sie die Ausgangsbasis bei – es sei denn, das Ergebnis erfüllt Ihre zuvor vereinbarten Anforderungen und eine benannte prüfende Person akzeptiert den Zielkonflikt ausdrücklich. Dokumentieren Sie den Grund und die Rolle der prüfenden Person; verwenden Sie für diese Übung fiktive Angaben. Geben Sie den Kandidaten andernfalls nicht frei.
3. Prüfen Sie die Kosten und die Latenz anhand der Grenzwerte, die Sie vor dem Vergleich festgelegt haben. Das Bestehen der anderen Prüfungen macht eine unerschwingliche oder inakzeptabel langsame Version nicht einsatzbereit.

Führen Sie das gesamte Golden Set mindestens zweimal für **jede** Version aus. Behalten Sie dabei die Prompts, Quelldokumente, Bewertungsregeln und Zeitmessmethode unverändert bei. Im Experiment mit kürzerem Kontext wird nur die Abrufeinstellung geändert. Dokumentieren Sie für beide Durchläufe jede Antwort, den abgerufenen Kontext, die Bewertung, die Token-Nutzung, die Kosten und die Zeitmessung; geben Sie nicht nur den besseren Durchlauf an. Untersuchen Sie uneinheitliche Ergebnisse, statt einen Fehler durch Mittelwertbildung zu verschleiern.

Zwei Durchläufe mit jeweils drei Prompts dienen dem Lernen und sind kein Beweis dafür, dass eine Anwendung sicher oder produktionsreif ist. Reale Anwendungen benötigen umfassendere repräsentative Tests, eine Überprüfung im Hinblick auf verantwortungsvolle KI und eine Überwachung nach der Freigabe. Bei dem fiktiven Kandidaten oben ist die Verschlechterung der Fundierung bereits ein Grund, die Ausgangsbasis beizubehalten – selbst wenn ein späterer Durchlauf zufällig erfolgreich ist.

### Herausforderung

Wählen Sie eine Funktion Ihrer eigenen Anwendung aus und erstellen Sie ein kleines Golden Set mit dem erwarteten Verhalten. Bewerten Sie es anhand aller fünf Metrikgruppen, ändern Sie einen Prompt, ein Modell oder eine Abrufeinstellung und bewerten Sie anschließend dasselbe Set erneut. Dokumentieren Sie, was sich verändert hat, warum Sie glauben, dass es sich verändert hat, und was Sie als Nächstes untersuchen würden.

## Großartig! Setzen Sie Ihr Lernen fort!

Hervorragend! Lernen Sie nun mehr darüber, wie wir eine Anwendung strukturieren, um die Konzepte mit der [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)zu nutzen und nachzuvollziehen, wie Cloud Advocacy diese Konzepte in Demonstrationen einsetzt. Weitere Inhalte finden Sie in unserer [Ignite-Breakout-Session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sehen Sie sich nun Lektion 15 an, um zu verstehen, wie sich [Retrieval Augmented Generation und Vektordatenbanken](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) auf generative KI auswirken und zu ansprechenderen Anwendungen beitragen.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->