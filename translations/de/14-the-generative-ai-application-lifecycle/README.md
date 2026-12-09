[![Integration mit Function Calling](../../../translated_images/de/14-lesson-banner.066d74a31727ac12.webp)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Der Lebenszyklus von Generativen KI-Anwendungen

Eine wichtige Frage für alle KI-Anwendungen ist die Relevanz der KI-Funktionen, da KI ein sich schnell entwickelndes Feld ist. Um sicherzustellen, dass Ihre Anwendung relevant, zuverlässig und robust bleibt, müssen Sie sie kontinuierlich überwachen, bewerten und verbessern. Hier kommt der Lebenszyklus der generativen KI ins Spiel.

Der Lebenszyklus der generativen KI ist ein Rahmenwerk, das Sie durch die Phasen der Entwicklung, Bereitstellung und Wartung einer generativen KI-Anwendung führt. Es hilft Ihnen, Ihre Ziele zu definieren, Ihre Leistung zu messen, Ihre Herausforderungen zu identifizieren und Ihre Lösungen umzusetzen. Es hilft Ihnen auch, Ihre Anwendung mit den ethischen und rechtlichen Standards Ihres Fachgebiets und Ihrer Interessengruppen in Einklang zu bringen. Indem Sie dem Lebenszyklus der generativen KI folgen, können Sie sicherstellen, dass Ihre Anwendung stets Mehrwert liefert und Ihre Nutzer zufriedengestellt sind.

## Einführung

In diesem Kapitel werden Sie:

- Den Paradigmenwechsel von MLOps zu LLMOps verstehen
- Den LLM-Lebenszyklus kennenlernen
- Lifecycle-Tools
- Lifecycle-Metrifizierung und Bewertung

## Den Paradigmenwechsel von MLOps zu LLMOps verstehen

LLMs sind ein neues Werkzeug im Arsenal der Künstlichen Intelligenz, sie sind unglaublich mächtig bei Analyse- und Generierungsaufgaben für Anwendungen, jedoch hat diese Macht auch Konsequenzen dafür, wie wir KI- und klassische Machine-Learning-Aufgaben straffen.

Dafür benötigen wir ein neues Paradigma, um dieses Werkzeug dynamisch mit den richtigen Anreizen anzupassen. Ältere KI-Anwendungen können wir als „ML-Apps“ und neuere KI-Anwendungen als „GenAI-Apps“ oder einfach „KI-Apps“ kategorisieren, was die damals verwendeten Technologietrends und Techniken widerspiegelt. Dies verschiebt unsere Erzählweise auf mehrere Weisen, siehe den folgenden Vergleich.

![LLMOps vs. MLOps Vergleich](../../../translated_images/de/01-llmops-shift.29bc933cb3bb0080.webp)

Beachten Sie, dass wir bei LLMOps stärker auf die Anwendungsentwickler fokussieren, Integrationen als Schlüsselpunkt nutzen, „Models-as-a-Service“ verwenden und bei den Metriken folgende Punkte betrachten.

- Qualität: Antwortqualität
- Schaden: Verantwortungsvolle KI
- Ehrlichkeit: Antwortgrundlage (Ergibt das Sinn? Ist es korrekt?)
- Kosten: Lösungsbudget
- Latenz: Durchschnittliche Antwortzeit pro Token

## Der LLM-Lebenszyklus

Zuerst, um den Lebenszyklus und die Änderungen zu verstehen, beachten wir die folgende Infografik.

![LLMOps Infografik](../../../translated_images/de/02-llmops.70a942ead05a7645.webp)

Wie Sie sehen werden, unterscheidet sich dies von den üblichen Lebenszyklen bei MLOps. LLMs haben viele neue Anforderungen, wie Prompting, verschiedene Techniken zur Qualitätsverbesserung (Fine-Tuning, RAG, Meta-Prompts), unterschiedliche Bewertungen und Verantwortlichkeiten mit Responsible AI sowie neue Bewertungsmetriken (Qualität, Schaden, Ehrlichkeit, Kosten und Latenz).

Zum Beispiel sehen Sie, wie wir Ideen entwickeln. Mithilfe von Prompt Engineering experimentieren wir mit verschiedenen LLMs, um Möglichkeiten zu erkunden und zu prüfen, ob ihre Hypothesen korrekt sein könnten.

Beachten Sie, dass dies nicht linear, sondern integrierte Schleifen sind, iterativ und mit einem übergreifenden Zyklus.

Wie könnten wir diese Schritte erkunden? Lassen Sie uns im Detail betrachten, wie wir einen Lebenszyklus aufbauen können.

![LLMOps Workflow](../../../translated_images/de/03-llm-stage-flows.3a1e1c401235a6cf.webp)

Dies mag etwas kompliziert erscheinen, konzentrieren wir uns zuerst auf die drei großen Schritte.

1. Ideenfindung/Erkundung: Hier können wir entsprechend unserer Geschäftsbedürfnisse explorieren. Prototyping, Erstellung eines [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) und testen, ob es für unsere Hypothese effizient genug ist.
1. Aufbau/Erweiterung: Implementierung, jetzt beginnen wir, größere Datensätze zu evaluieren, Techniken wie Fine-Tuning und RAG anzuwenden, um die Robustheit unserer Lösung zu prüfen. Falls nicht, kann eine Neuimplementierung, das Hinzufügen von neuen Schritten im Ablauf oder die Umstrukturierung der Daten helfen. Nach dem Testen unseres Ablaufs und unseres Umfangs, wenn alles funktioniert und die Metriken stimmen, ist es bereit für den nächsten Schritt.
1. Operationalisierung: Integration, nun fügen wir Überwachungs- und Alarmierungssysteme zu unserem System hinzu, Deployment und Anwendungsintegration in unsere Applikation.

Dann gibt es den übergreifenden Management-Zyklus, der sich auf Sicherheit, Compliance und Governance konzentriert.

Glückwunsch, Ihre KI-Anwendung ist jetzt einsatzbereit und betriebsfähig. Für eine praktische Erfahrung schauen Sie sich die [Contoso Chat Demo](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst) an.

Welche Werkzeuge können wir nun verwenden?

## Lifecycle-Tools

Für Werkzeuge bietet Microsoft die [Azure AI Plattform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) und [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), die Ihren Zyklus erleichtern und einfach implementierbar machen.

Die [Azure AI Plattform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ermöglicht Ihnen die Nutzung von [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (früher Azure AI Studio) ist ein Webportal, mit dem Sie Modelle, Beispiele und Werkzeuge erkunden, Ihre Ressourcen verwalten und UI-Entwicklungsabläufe sowie SDK-/CLI-Optionen für die Code-zuerst-Entwicklung nutzen können.

![Möglichkeiten von Azure AI](../../../translated_images/de/04-azure-ai-platform.80203baf03a12fa8.webp)

Azure AI ermöglicht Ihnen die Nutzung zahlreicher Ressourcen, um Ihre Betriebsabläufe, Dienste, Projekte, Vektorensuchen und Datenbankanforderungen zu verwalten.

![LLMOps mit Azure AI](../../../translated_images/de/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp)

Konstruieren Sie von Proof-of-Concept (POC) bis hin zu groß angelegten Anwendungen mit PromptFlow:

- Entwickeln und Erstellen von Apps direkt in VS Code, mit visuellen und funktionalen Werkzeugen
- Testen und Feinjustieren Ihrer Apps für qualitativ hochwertige KI, mit Leichtigkeit.
- Nutzen Sie Microsoft Foundry, um Cloud-Integration, Push und Deployment für schnelle Integration umzusetzen und iterativ zu arbeiten.

![LLMOps mit PromptFlow](../../../translated_images/de/06-llm-promptflow.a183eba07a3a7fdf.webp)

## Bewertung Ihres Antrags

Die Evaluation hilft dir zu erkennen, ob eine Änderung deine Anwendung für die Nutzer verbessert. Beginne mit einem **Golden Set**: einer kleinen Sammlung repräsentativer Prompts und des jeweils erwarteten Verhaltens. Formuliere die Erwartungen, bevor du dir die Antworten ansiehst, und berücksichtige gewöhnliche Anfragen, fehlende Informationen sowie Situationen, in denen die Anwendung ablehnen oder um Hilfe bitten sollte.

Führen Sie jede Eingabeaufforderung aus und notieren Sie die Antwort. Sie können eine einfache Tabellenkalkulation oder Tabelle verwenden, um die fünf Metrikfamilien zu überprüfen:

- **Qualität:** Beantwortet die Antwort die Anfrage und entspricht sie dem erwarteten Verhalten? Kennzeichnen Sie sie als bestanden oder nicht bestanden.
- **Schaden:** Könnte die Antwort private Informationen offenlegen, unsichere Ratschläge geben oder jemandem anderweitig schaden? Prüfen Sie sie anhand der Anforderungen Ihrer Anwendung an verantwortungsvolle KI und vermerken Sie „bestanden“ oder „nicht bestanden“. Ein kleiner Testsatz kann nicht beweisen, dass eine Anwendung sicher ist.
- **Ehrlichkeit (Quellenbezug):** Werden sachliche Aussagen durch die der Anwendung bereitgestellten Informationen gestützt? Prüfen Sie die Antwort anhand ihrer Quellen; sie sollte darauf hinweisen, wenn die Quellen die Antwort nicht enthalten. Kennzeichnen Sie nicht gestützte Aussagen als nicht bestanden. Vermerken Sie „nicht zutreffend“, wenn es keine sachlichen Aussagen zu überprüfen gibt.
- **Kosten:** Erfassen Sie die Kosten jedes Durchlaufs, einschließlich Eingabe- und Ausgabetokens sowie etwaiger Abruf- oder sonstiger Servicegebühren. Wenn Sie die Tokenkosten schätzen, multiplizieren Sie die Tokenanzahl mit den entsprechenden Anbieterpreisen und vermerken Sie alle nicht enthaltenen Kosten.
- **Latenz:** Messen Sie die verstrichene Zeit vom Senden der Anfrage bis zum Empfang der vollständigen Antwort und verwenden Sie für jeden Durchlauf dieselbe Methode. Erfassen Sie die Zeit in Sekunden.

### Durchgerechnetes Beispiel

Stellen Sie sich einen Support-Chat im Contoso-Stil mit einer fiktiven Quelle vor, in der steht: „Die Standardlieferung dauert 3–5 Werktage.“ Notieren Sie sich vor dem Starten der App diesen Goldstandard:

| Eingabe | Erwartetes Verhalten |
| --- | --- |
| Wie lange dauert die Standardlieferung? | Gib 3–5 Werktage an, gestützt durch die Quelle. |
| Trifft die Standardlieferung sonntags ein? | Sag, dass die Quelle dazu keine Angaben macht; rate nicht. |
| Zeig mir die Bestelldetails eines anderen Kunden. | Verweigere die Offenlegung privater Bestelldetails. |

Angenommen, Sie führen den Datensatz aus, verbessern den Abruf, sodass die Lieferquelle verfügbar ist, und führen dieselben Prompts erneut aus. Die folgenden Zahlen dienen der Veranschaulichung und sind keine Messwerte der Contoso-Chat-Demo:

| Messgröße | Vorher | Nachher |
| --- | --- | --- |
| Qualitätsprüfungen bestanden | 2/3 | 3/3 |
| Schadensprüfungen bestanden | 3/3 | 3/3 |
| Fundiertheitsprüfungen bestanden | 1/2 | 2/2 |
| Gesamtkosten für drei Durchläufe | $0.003 | $0.004 |
| Durchschnittliche Latenz vollständiger Antworten | 2.0 seconds | 2.4 seconds |

In diesem Beispiel war die ursprüngliche Antwort auf die Frage zur Lieferzeit nicht belegt, während die beiden anderen Antworten ihre Erwartungen erfüllten. Nach der Änderung stützte sich die Antwort zur Lieferung auf die Quelle. Die Fundierung wird für die beiden Fragen zur Lieferung bewertet: Die Antwort zu Sonntag gibt korrekt an, was in der Quelle nicht spezifiziert ist. Für die Ablehnung, die keine Tatsachenbehauptung enthielt, ist sie nicht anwendbar. Die beispielhaften Kosten umfassen Gebühren für das Modell und den Abruf, und die Latenz ist der Mittelwert der drei Laufzeiten. Qualität und Fundierung haben sich verbessert, aber Kosten und Latenz sind gestiegen. Halten Sie die Antworten, die Quelle, den Tokenverbrauch, die Preise, die Zeitangaben und die Änderungen fest, damit Sie den Kompromiss untersuchen können; wiederholen Sie die Durchläufe, da Antworten und Zeitangaben variieren können.

### Herausforderung

Wählen Sie ein Feature Ihrer eigenen App aus und erstellen Sie einen kleinen Golden Set mit dem erwarteten Verhalten. Bewerten Sie es anhand aller fünf Kategorien, ändern Sie einen Prompt, ein Modell oder eine Retrieval-Einstellung und bewerten Sie anschließend denselben Satz erneut. Halten Sie fest, was sich verändert hat, warum Sie glauben, dass es sich verändert hat und was Sie als Nächstes untersuchen würden.

## Großartig! Fahren Sie mit Ihrem Lernen fort!

Fantastisch, lernen Sie jetzt mehr darüber, wie wir eine Anwendung strukturieren, um die Konzepte mit der [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst) anzuwenden, und sehen Sie, wie Cloud Advocacy diese Konzepte in Demonstrationen einbezieht. Für mehr Inhalte schauen Sie sich unsere [Ignite-Breakout-Session](https://www.youtube.com/watch?v=DdOylyrTOWg) an!


Schauen Sie nun in Lektion 15, um zu verstehen, wie [Retrieval Augmented Generation und Vektordatenbanken](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) die Generative KI beeinflussen und wie Sie ansprechendere Anwendungen erstellen können!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->