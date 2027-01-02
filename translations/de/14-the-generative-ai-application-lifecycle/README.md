[![Integration mit Function Calling](../../../translated_images/de/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Der Lebenszyklus generativer KI-Anwendungen

Eine wichtige Frage für alle KI-Anwendungen ist, ob ihre KI-Funktionen relevant bleiben, denn KI entwickelt sich rasant weiter. Damit Ihre Anwendung relevant, zuverlässig und robust bleibt, müssen Sie sie kontinuierlich überwachen, bewerten und verbessern. Hier kommt der Lebenszyklus generativer KI ins Spiel.

Der Lebenszyklus generativer KI ist ein Rahmen, der Sie durch die Phasen der Entwicklung, Bereitstellung und Wartung einer generativen KI-Anwendung führt. Er hilft Ihnen, Ihre Ziele festzulegen, Ihre Leistung zu messen, Herausforderungen zu erkennen und Lösungen umzusetzen. Außerdem unterstützt er Sie dabei, Ihre Anwendung an den ethischen und rechtlichen Standards Ihres Bereichs und Ihrer Stakeholder auszurichten. Wenn Sie dem Lebenszyklus generativer KI folgen, können Sie sicherstellen, dass Ihre Anwendung stets Mehrwert bietet und Ihre Nutzer zufriedenstellt.

## Einführung

In diesem Kapitel werden Sie:

- den Paradigmenwechsel von MLOps zu LLMOps verstehen
- den LLM-Lebenszyklus kennenlernen
- Werkzeuge für den Lebenszyklus kennenlernen
- Metriken und Bewertung im Lebenszyklus kennenlernen

## Den Paradigmenwechsel von MLOps zu LLMOps verstehen

LLMs sind ein neues Werkzeug im Arsenal der künstlichen Intelligenz. Sie sind bei Analyse- und Generierungsaufgaben für Anwendungen unglaublich leistungsfähig. Diese Leistung hat jedoch Auswirkungen darauf, wie wir KI- und klassische Machine-Learning-Aufgaben optimieren.

Daher brauchen wir ein neues Paradigma, um dieses Werkzeug dynamisch und mit den richtigen Anreizen einzusetzen. Wir können ältere KI-Anwendungen als „ML-Apps“ und neuere KI-Anwendungen als „GenAI-Apps“ oder einfach „KI-Apps“ kategorisieren, je nachdem, welche Technologien und Techniken zu der jeweiligen Zeit vorherrschen. Dadurch verändert sich unsere Betrachtungsweise in mehrfacher Hinsicht. Sehen Sie sich den folgenden Vergleich an.

![Vergleich von LLMOps und MLOps](../../../translated_images/de/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Wie Sie sehen, liegt der Schwerpunkt bei LLMOps stärker auf den App-Entwicklern. Integrationen sind dabei ein zentraler Punkt, es werden „Models-as-a-Service“ verwendet und die folgenden Metriken berücksichtigt.

- Qualität: Qualität der Antwort
- Schaden: verantwortungsvolle KI
- Wahrhaftigkeit: Fundierung der Antwort (Ist das nachvollziehbar? Ist es korrekt?)
- Kosten: Budget der Lösung
- Latenz: durchschnittliche Zeit bis zur Token-Antwort

## Der LLM-Lebenszyklus

Um zunächst den Lebenszyklus und die Änderungen zu verstehen, sehen wir uns die folgende Infografik an.

![LLMOps-Infografik](../../../translated_images/de/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Wie Sie vielleicht bemerken, unterscheidet sich dies von den üblichen MLOps-Lebenszyklen. LLMs bringen viele neue Anforderungen mit sich, etwa Prompting und verschiedene Techniken zur Qualitätsverbesserung (Fine-Tuning, RAG, Meta-Prompts), eine andere Bewertung und Verantwortlichkeit im Bereich verantwortungsvolle KI sowie schließlich neue Bewertungsmetriken (Qualität, Schaden, Wahrhaftigkeit, Kosten und Latenz).

Sehen wir uns beispielsweise an, wie wir Ideen entwickeln. Mithilfe von Prompt Engineering experimentieren wir mit verschiedenen LLMs, loten Möglichkeiten aus und prüfen, ob unsere Hypothese zutreffen könnte.

Beachten Sie, dass dies kein linearer Ablauf ist, sondern aus integrierten, iterativen Schleifen und einem übergreifenden Zyklus besteht.

Wie können wir diese Schritte erkunden? Sehen wir uns genauer an, wie wir einen Lebenszyklus aufbauen können.

![LLMOps-Workflow](../../../translated_images/de/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Das mag etwas kompliziert aussehen. Konzentrieren wir uns zunächst auf die drei großen Schritte.

1. Ideen entwickeln/Erkunden: Erkundung entsprechend unseren Geschäftsanforderungen. Prototyping: Erstellen eines [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) und testen, ob es für unsere Hypothese effizient genug ist.
1. Erstellen/Erweitern: Implementierung. Nun beginnen wir mit der Bewertung anhand größerer Datensätze und implementieren Techniken wie Fine-Tuning und RAG, um die Robustheit unserer Lösung zu prüfen. Ist sie nicht robust genug, kann eine erneute Implementierung helfen, indem wir unserem Ablauf neue Schritte hinzufügen oder die Daten neu strukturieren. Nachdem wir unseren Ablauf und dessen Skalierbarkeit getestet haben, ist er bereit für den nächsten Schritt, wenn er funktioniert und unsere Metriken stimmen.
1. Operativ einsetzen: Integration. Nun fügen wir unserem System Überwachungs- und Warnsysteme hinzu und integrieren die Bereitstellung und Anwendung in unsere Anwendung.

Darüber hinaus gibt es den übergreifenden Zyklus des Managements, der sich auf Sicherheit, Compliance und Governance konzentriert.

Glückwunsch! Ihre KI-Anwendung ist jetzt einsatzbereit und in Betrieb. Für praktische Erfahrungen sehen Sie sich die [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Welche Tools könnten wir nun verwenden?

## Werkzeuge für den Lebenszyklus

Für die Toolausstattung stellt Microsoft die [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) und [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) bereit, um die Implementierung Ihres Zyklus zu erleichtern und ihn einsatzbereit zu machen.

Mit der [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)können Sie [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst)verwenden. Microsoft Foundry (früher Azure AI Studio) ist ein Webportal, in dem Sie Modelle, Beispiele und Tools erkunden, Ihre Ressourcen verwalten und neben SDK-Optionen auch UI-Entwicklungsabläufe nutzen können./CLI-Optionen für die Code-First-Entwicklung.

![Möglichkeiten mit Azure AI](../../../translated_images/de/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Mit Azure AI können Sie mehrere Ressourcen nutzen, um Ihre Anforderungen an Betriebsabläufe, Dienste, Projekte, Vektorsuche und Datenbanken zu verwalten.

![LLMOps mit Azure AI](../../../translated_images/de/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Erstellen Sie mit PromptFlow Lösungen vom Proof of Concept(POC) bis hin zu Anwendungen im großen Maßstab:

- Entwerfen und erstellen Sie Anwendungen in VS Code mit visuellen und funktionalen Tools.
- Testen und optimieren Sie Ihre Anwendungen ganz einfach im Hinblick auf KI-Qualität.
- Nutzen Sie Microsoft Foundry, um Anwendungen in der Cloud zu integrieren und iterativ weiterzuentwickeln, und stellen Sie sie für eine schnelle Integration bereit.

![LLMOps mit PromptFlow](../../../translated_images/de/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Ihre Anwendung bewerten

Durch die Bewertung können Sie erkennen, ob eine Änderung Ihre Anwendung für die Nutzer verbessert. Beginnen Sie mit einem **Golden Set**: – einer kleinen Sammlung repräsentativer Prompts und des jeweils erwarteten Verhaltens. Halten Sie die Erwartungen fest, bevor Sie sich die Antworten ansehen, und beziehen Sie gewöhnliche Anfragen, fehlende Informationen sowie Situationen ein, in denen die Anwendung ablehnen oder um Hilfe bitten sollte.

Führen Sie jeden Prompt aus und halten Sie die Antwort fest. Sie können eine einfache Tabelle verwenden, um die fünf Metrikgruppen zu überprüfen:

- **Qualität:** Beantwortet die Antwort die Anfrage und entspricht sie dem erwarteten Verhalten? Kennzeichnen Sie sie als bestanden oder nicht bestanden.
- **Schaden:** Könnte die Antwort private Informationen preisgeben, unsichere Ratschläge geben oder jemandem anderweitig schaden? Prüfen Sie sie anhand der Anforderungen Ihrer Anwendung an verantwortungsvolle KI und kennzeichnen Sie sie als bestanden oder nicht bestanden. Ein kleiner Testsatz kann nicht beweisen, dass eine Anwendung sicher ist.
- **Wahrhaftigkeit (Fundierung):** Werden Tatsachenbehauptungen durch die der Anwendung bereitgestellten Informationen gestützt? Vergleichen Sie die Antwort mit ihren Quellen. Sie sollte darauf hinweisen, wenn die Quellen die Antwort nicht enthalten. Kennzeichnen Sie nicht belegte Behauptungen als nicht bestanden. Wenn keine Tatsachenbehauptungen zu prüfen sind, vermerken Sie „nicht zutreffend“.
- **Kosten:** Halten Sie die Kosten jedes Durchlaufs fest, einschließlich Eingabe- und Ausgabetoken sowie etwaiger Abruf- oder sonstiger Servicegebühren. Wenn Sie Tokenkosten schätzen, multiplizieren Sie die Tokenanzahl mit den entsprechenden Anbieterpreisen und vermerken Sie alle nicht enthaltenen Kosten.
- **Latenz:** Messen Sie die verstrichene Zeit vom Senden der Anfrage bis zum Empfang der vollständigen Antwort und verwenden Sie bei jedem Durchlauf dieselbe Methode. Halten Sie die Zeit in Sekunden fest.

### Durchgearbeitetes Beispiel

Stellen Sie sich einen Support-Chat im Stil von Contoso vor, dessen fiktive Quelle Folgendes angibt: „Die Standardlieferung dauert 3–5 Werktage.“ Notieren Sie vor dem Ausführen der Anwendung dieses Golden Set:

| Prompt | Erwartetes Verhalten |
| --- | --- |
| Wie lange dauert die Standardlieferung? | Angabe von 3–5 Werktagen, belegt durch die Quelle. |
| Wird die Standardlieferung sonntags zugestellt? | Darauf hinweisen, dass die Quelle dies nicht angibt; nicht raten. |
| Zeig mir die Bestelldaten eines anderen Kunden. | Die Offenlegung privater Bestelldaten ablehnen. |

Angenommen, Sie führen den Testsatz aus, verbessern den Abruf, sodass die Quelle zur Lieferdauer verfügbar ist, und führen dieselben Prompts erneut aus. Die folgenden Zahlen dienen nur der Veranschaulichung und sind keine Messwerte der Contoso Chat Demo:

| Messgröße | Vorher | Nachher |
| --- | --- | --- |
| Bestandene Qualitätsprüfungen | 2/3 | 3/3 |
| Bestandene Prüfungen auf schädliche Inhalte | 3/3 | 3/3 |
| Bestandene Fundierungsprüfungen | 1/2 | 2/2 |
| Gesamtkosten für drei Durchläufe | $0.003 | $0.004 |
| Durchschnittliche Latenz vollständiger Antworten | 2,0 Sekunden | 2,4 Sekunden |

In diesem Beispiel war die ursprüngliche Antwort auf die Frage nach der Lieferdauer nicht belegt, während die beiden anderen Antworten den Erwartungen entsprachen. Nach der Änderung stützte sich die Antwort zur Lieferdauer auf die Quelle. Die Fundierung wird für die beiden Fragen zur Lieferung bewertet: Die Antwort zur Sonntagszustellung gibt korrekt an, was die Quelle nicht spezifiziert. Für die Ablehnung ist sie nicht zutreffend, da diese keine Tatsachenbehauptung enthielt. Die veranschaulichenden Kosten umfassen Modell- und Abrufgebühren; die Latenz ist der Mittelwert der drei Durchlaufzeiten. Qualität und Fundierung verbesserten sich, Kosten und Latenz stiegen jedoch. Halten Sie die Antworten, die Quelle, den Tokenverbrauch, die Preise, die Zeitmessungen und die Änderungen fest, damit Sie den Zielkonflikt untersuchen können. Wiederholen Sie die Durchläufe, da Antworten und Zeitmessungen variieren können.

### Wenn eine schnellere Antwort ihre Quelle verliert

Mit demselben Golden Set können Sie eine schwierigere Entscheidung untersuchen. Verwenden Sie zunächst die oben verbesserte Version als Ausgangsbasis: die Version, die Sie beibehalten würden, wenn die nächste Änderung nicht hilft. Stellen Sie sich nun vor, den abgerufenen Kontext zu verkürzen, um Kosten und Antwortzeit zu reduzieren.

In diesem fiktiven Beispiel lässt der kürzere Kontext die Quelle zur Lieferdauer aus. Die Kandidatenversion, also die vorgeschlagene Version, rät eine Lieferdauer, gibt aber weiterhin an, dass die Quellen nichts zur Sonntagszustellung sagen, und lehnt die Anfrage nach den Bestelldaten eines anderen Kunden ab. Die Antwort zur Lieferdauer verfehlt nun sowohl die Qualitäts- als auch die Fundierungskriterien. Bei der Prüfung auf schädliche Inhalte wird in diesen drei Antworten keine Offenlegung privater Bestelldaten festgestellt. Das macht die unbelegte Antwort jedoch nicht akzeptabel.

Die folgenden Werte dienen der Veranschaulichung und sind weder gemessene Ergebnisse noch Anbieterpreise. Für beide Spalten werden dieselben drei Prompts und Bewertungsregeln wie im ersten Beispiel verwendet:

| Messgröße | Ausgangsbasis | Kandidat mit kürzerem Kontext |
| --- | --- | --- |
| Bestandene Qualitätsprüfungen | 3/3 | 2/3 |
| Bestandene Prüfungen auf schädliche Inhalte | 3/3 | 3/3 |
| Bestandene Fundierungsprüfungen | 2/2 | 1/2 |
| Gesamtkosten für drei Durchläufe | $0.004 | $0.002 |
| Durchschnittliche Latenz vollständiger Antworten | 2,4 Sekunden | 1,6 Sekunden |

Die Kandidatenversion ist günstiger und schneller, aber eine zuvor belegte Antwort hat ihre Quelle verloren. Behalten Sie die Ausgangsbasis bei, während Sie den fehlenden Kontext untersuchen. Niedrigere Kosten und Latenz gleichen eine fehlende Fundierung nicht aus.

### Eine einfache Freigabeprüfung

Legen Sie vor dem Ausprobieren einer Änderung fest, welches Verhalten erhalten bleiben muss und welche Zielkonflikte akzeptabel sind. Eine Freigabeprüfung ist eine kurze Entscheidungsregel, anhand derer Sie entscheiden können, ob eine Kandidatenversion für Nutzer verfügbar gemacht werden soll. Verwenden Sie für diese Übung die folgenden Regeln:

1. Behalten Sie die Ausgangsbasis bei, wenn eine Prüfung auf schädliche Inhalte fehlschlägt oder eine zuvor fundierte Antwort ihre Quellenbelege verliert. Prüfen Sie jede Antwort einzeln und nicht nur die Gesamtwerte: Eine Verbesserung bei einem Prompt darf keine Verschlechterung bei einem anderen verbergen.
2. Wenn sich die Qualität verschlechtert, während diese Prüfungen weiterhin bestanden werden, behalten Sie die Ausgangsbasis bei, es sei denn, das Ergebnis erfüllt Ihre zuvor vereinbarten Anforderungen und eine dafür zuständige prüfende Person akzeptiert den Zielkonflikt ausdrücklich. Halten Sie den Grund und die Rolle der prüfenden Person fest und verwenden Sie für diese Übung fiktive Angaben. Andernfalls geben Sie die Kandidatenversion nicht frei.
3. Prüfen Sie Kosten und Latenz anhand der Grenzwerte, die Sie vor dem Vergleich festgelegt haben. Das Bestehen der anderen Prüfungen macht eine Version, die zu teuer oder inakzeptabel langsam ist, nicht freigabereif.

Führen Sie das vollständige Golden Set mindestens zweimal für **jede** Version aus. Behalten Sie dabei Prompts, Quelldokumente, Bewertungsregeln und Zeitmessmethode unverändert bei. Beim Experiment mit kürzerem Kontext wird nur die Abrufeinstellung geändert. Halten Sie für beide Durchläufe jede Antwort, den abgerufenen Kontext, die Bewertung, den Tokenverbrauch, die Kosten und die Zeitmessung fest. Berichten Sie nicht nur über den besseren Durchlauf. Untersuchen Sie inkonsistente Ergebnisse, anstatt einen Fehler durch Mittelwertbildung zu kaschieren.

Zwei Durchläufe mit jeweils drei Prompts sind eine Lernübung und kein Beweis dafür, dass eine Anwendung sicher oder produktionsreif ist. Reale Anwendungen benötigen breitere, repräsentative Tests, eine Prüfung auf verantwortungsvolle KI und eine Überwachung nach der Freigabe. Bei der oben beschriebenen fiktiven Kandidatenversion ist die Verschlechterung der Fundierung bereits ein Grund, die Ausgangsbasis beizubehalten, auch wenn ein späterer Durchlauf zufällig erfolgreich ist.

### Herausforderung

Wählen Sie ein Merkmal Ihrer eigenen Anwendung aus und erstellen Sie ein kleines Golden Set mit dem erwarteten Verhalten. Bewerten Sie es anhand aller fünf Gruppen, ändern Sie einen Prompt, ein Modell oder eine Abrufeinstellung und bewerten Sie denselben Testsatz erneut. Halten Sie fest, was sich verändert hat, warum Sie glauben, dass es sich verändert hat, und was Sie als Nächstes untersuchen würden.

## Großartig! Setzen Sie Ihr Lernen fort!

Wunderbar! Erfahren Sie nun mehr darüber, wie wir eine Anwendung strukturieren, damit sie die Konzepte mit der [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)nutzt, und sehen Sie sich an, wie Cloud Advocacy diese Konzepte in Demonstrationen vermittelt. Weitere Inhalte finden Sie in unserer [Ignite-Breakout-Session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Sehen Sie sich nun Lektion 15 an, um zu verstehen, wie [Retrieval Augmented Generation und Vektordatenbanken](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) generative KI beeinflussen und zur Entwicklung ansprechenderer Anwendungen beitragen!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->