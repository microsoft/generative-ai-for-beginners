# Mitwirken

Dieses Projekt freut sich über Beiträge und Vorschläge. Für die meisten Beiträge müssen Sie
einer Contributor License Agreement zustimmen (CLA) und damit erklären,
dass Sie das Recht haben und uns tatsächlich die Rechte zur Nutzung Ihres Beitrags gewähren. Einzelheiten finden Sie unter
<https://cla.microsoft.com>.

> Wichtig: Wenn Sie Texte in diesem Repository übersetzen, verwenden Sie bitte keine maschinelle Übersetzung. Wir überprüfen die Übersetzungen gemeinsam mit der Community. Bitte übernehmen Sie daher nur Übersetzungen in Sprachen, die Sie gut beherrschen.

Wenn Sie einen Pull Request einreichen, stellt ein CLA-Bot automatisch fest, ob Sie
ein CLA einreichen müssen, und versieht den PR entsprechend (z. B. mit einem Label oder Kommentar). Folgen Sie einfach den
Anweisungen des Bots. Dies müssen Sie nur einmal für alle Repositorys erledigen, die unser CLA verwenden.

## Verhaltenskodex

Dieses Projekt hat den [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Weitere Informationen finden Sie in den [FAQ zum Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) oder wenden Sie sich an [opencode@microsoft.com](mailto:opencode@microsoft.com) wenn Sie weitere Fragen oder Anmerkungen haben.

## Frage oder Problem?

Bitte eröffnen Sie keine GitHub-Issues für allgemeine Supportfragen. Die GitHub-Issue-Liste ist für Funktionswünsche und Fehlerberichte vorgesehen. So können wir tatsächliche Probleme oder Fehler im Code leichter nachverfolgen und allgemeine Diskussionen von der eigentlichen Arbeit am Code trennen.

## Tippfehler, Probleme, Fehler und Beiträge

Wenn Sie Änderungen am Repository „Generative AI for Beginners“ einreichen, beachten Sie bitte die folgenden Empfehlungen.

* Erstellen Sie immer zuerst einen Fork des Repositorys in Ihrem eigenen Konto, bevor Sie Änderungen vornehmen.
* Fassen Sie nicht mehrere Änderungen in einem Pull Request zusammen. Reichen Sie beispielsweise Fehlerbehebungen und Dokumentationsaktualisierungen in separaten PRs ein.
* Wenn Ihr Pull Request Merge-Konflikte aufweist, aktualisieren Sie vor Ihren Änderungen unbedingt Ihren lokalen main-Branch, sodass er dem main-Branch des Hauptrepositorys entspricht.
* Wenn Sie eine Übersetzung einreichen, erstellen Sie bitte einen PR mit allen übersetzten Dateien, da wir keine unvollständigen Übersetzungen der Inhalte akzeptieren.
* Wenn Sie einen Tippfehler oder einen Dokumentationsfehler korrigieren, können Sie passende Änderungen in einem einzigen PR zusammenfassen.

## Redaktioneller Umfang und Produkte von Drittanbietern

Dieser Lehrplan konzentriert sich auf Microsoft-Technologien und herstellerneutrale offene Standards. Beiträge sollten einem klaren Bildungszweck dienen und dürfen nicht in erster Linie darauf abzielen, ein kommerzielles Produkt, einen gehosteten Dienst, einen Modell-Router, ein SDK, einen MCP-Server oder ein anderes herstellerspezifisches Angebot eines Drittanbieters einzuführen oder zu bewerben.

Open-Source-Software und Abhängigkeiten von Drittanbietern können erwähnt werden, wenn dies zur Erläuterung eines offenen Standards oder eines Interoperabilitätsszenarios erforderlich ist, sie neutral dargestellt werden und kein Produkt oder gehosteter Endpunkt eines Anbieters im Mittelpunkt steht. Wenn Ihr vorgeschlagener Beitrag ein herstellerspezifisches Produkt oder einen solchen Dienst enthält, eröffnen Sie ein Issue und holen Sie vor dem Einreichen eines Pull Requests die Zustimmung der Maintainer ein.

Mitwirkende müssen alle relevanten Beschäftigungsverhältnisse, Eigentumsverhältnisse, Sponsorings oder sonstigen Verbindungen zu einem in ihrem Beitrag erwähnten Produkt oder Dienst offenlegen. Machen Sie keine unbelegten Angaben zu Preisen, Leistung, Sicherheit, Datenschutz oder Vergleichen. Ausführbare Beispiele dürfen standardmäßig weder Daten von Lernenden übertragen noch über einen externen Dienst eines Drittanbieters öffentliche Aktionen ausführen.

## Allgemeine Hinweise zum Schreiben

- Achten Sie darauf, alle URLs in eckige Klammern zu setzen, gefolgt von einer öffnenden Klammer, und weder darum noch darin zusätzliche Leerzeichen einzufügen `[]()`.
- Achten Sie darauf, dass jeder relative Link (d. h. Links zu anderen Dateien und Ordnern im Repository) mit `./` für eine Datei oder einen Ordner im aktuellen Arbeitsverzeichnis oder mit `../` für eine Datei oder einen Ordner in einem übergeordneten Arbeitsverzeichnis beginnt.
- Achten Sie darauf, dass jeder relative Link (d. h. Links zu anderen Dateien und Ordnern im Repository) eine Tracking-ID enthält (z. B. `?` oder `&` dann `wt.mc_id=` oder `WT.mc_id=`) am Ende hat. Links in das generierte `translations/` Verzeichnis benötigen keine Tracking-IDs, müssen aber weiterhin auf vorhandene Dateien verweisen.
- Achten Sie darauf, dass jede URL aus den folgenden Domains _github.com, microsoft.com, visualstudio.com, aka.ms und azure.com_ eine Tracking-ID enthält (z. B. `?` oder `&` dann `wt.mc_id=` oder `WT.mc_id=`) am Ende hat.
- Achten Sie darauf, dass Ihre Links keine länderspezifischen Gebietsschemata enthalten (z. B. `/en-us/` oder `/en/`).
- Achten Sie darauf, dass alle Bilder im `./images` Ordner gespeichert sind.
- Achten Sie darauf, dass die Bilddateien aussagekräftige Namen mit englischen Buchstaben, Zahlen und Bindestrichen haben.

## GitHub-Workflows

Informationen zur Einrichtung des PDF-Exports und zur Pflege der TypeScript-Abhängigkeiten finden Sie unter
[Repository-Tools](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Wenn Sie einen Pull Request einreichen, werden vier verschiedene Workflows ausgelöst, um die Einhaltung der oben genannten Regeln zu überprüfen.
Befolgen Sie einfach die hier aufgeführten Anweisungen, um die Workflow-Prüfungen zu bestehen.

- [Auf defekte relative Pfade prüfen](#check-broken-relative-paths)
- [Prüfen, ob Pfade Tracking-IDs enthalten](#check-paths-have-tracking)
- [Prüfen, ob URLs Tracking-IDs enthalten](#check-urls-have-tracking)
- [Prüfen, ob URLs Gebietsschemata enthalten](#check-urls-dont-have-locale)

### Auf defekte relative Pfade prüfen

Dieser Workflow stellt sicher, dass alle relativen Pfade in Ihren Dateien funktionieren.
Dieses Repository wird auf GitHub Pages bereitgestellt. Achten Sie daher beim Eingeben der Links, die alles miteinander verbinden, besonders darauf, niemanden an die falsche Stelle zu leiten.

Verwenden Sie einfach VS Code, um zu überprüfen, ob Ihre Links richtig funktionieren.

Wenn Sie beispielsweise in Ihren Dateien auf einen Link zeigen, werden Sie aufgefordert, ihm zu folgen, indem Sie **Strg + Klicken**

![Screenshot: Link in VS Code folgen](../../translated_images/de/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Wenn Sie auf einen Link klicken und er lokal nicht funktioniert, wird der Workflow mit Sicherheit ausgelöst und der Link wird auch auf GitHub nicht funktionieren.

Um dieses Problem zu beheben, geben Sie den Link mithilfe von VS Code ein.

Wenn Sie `./` oder `../` eingeben, fordert VS Code Sie auf, aus den verfügbaren Optionen die passende auszuwählen.

![Screenshot: Relativen Pfad in VS Code auswählen](../../translated_images/de/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Folgen Sie dem Pfad, indem Sie auf die gewünschte Datei oder den gewünschten Ordner klicken. So können Sie sicher sein, dass Ihr Pfad gültig ist.

Sobald Sie den richtigen relativen Pfad hinzugefügt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, ist alles in Ordnung.

### Prüfen, ob Pfade Tracking-IDs enthalten

Dieser Workflow stellt sicher, dass relative Pfade Tracking-IDs enthalten, ausgenommen Links in das generierte `translations/` Verzeichnis. Die Prüfung auf defekte Pfade validiert diese Übersetzungsziele weiterhin.
Dieses Repository wird auf GitHub Pages bereitgestellt. Deshalb müssen wir die Navigation zwischen den verschiedenen Dateien und Ordnern nachverfolgen.

Um zu überprüfen, ob Ihre relativen Pfade Tracking-Informationen enthalten, achten Sie einfach auf den folgenden Text `?wt.mc_id=` am Ende des Pfads.
Wenn er an Ihre relativen Pfade angehängt ist, bestehen Sie diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot: GitHub-Kommentar zu fehlenden Tracking-Informationen in Pfaden](../../translated_images/de/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Um dieses Problem zu beheben, öffnen Sie den vom Workflow markierten Dateipfad und fügen Sie die Tracking-ID am Ende der relativen Pfade hinzu.

Sobald Sie die Tracking-ID hinzugefügt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, ist alles in Ordnung.

### Prüfen, ob URLs Tracking-IDs enthalten

Dieser Workflow stellt sicher, dass alle Web-URLs Tracking-Informationen enthalten.
Dieses Repository ist für alle zugänglich. Daher müssen Sie den Zugriff nachverfolgen, um festzustellen, woher der Traffic kommt.

Um zu überprüfen, ob Ihre URLs Tracking-Informationen enthalten, achten Sie einfach auf den folgenden Text `?wt.mc_id=` am Ende der URL.
Wenn er an Ihre URLs angehängt ist, bestehen Sie diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot: GitHub-Kommentar zu fehlenden Tracking-Informationen in URLs](../../translated_images/de/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Um dieses Problem zu beheben, öffnen Sie den vom Workflow markierten Dateipfad und fügen Sie die Tracking-ID am Ende der URLs hinzu.

Sobald Sie die Tracking-ID hinzugefügt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, ist alles in Ordnung.

### Prüfen, ob URLs Gebietsschemata enthalten

Dieser Workflow stellt sicher, dass keine Web-URL ein länderspezifisches Gebietsschema enthält.
Dieses Repository ist weltweit zugänglich. Achten Sie daher darauf, kein Gebietsschema Ihres Landes in URLs aufzunehmen.

Um zu überprüfen, ob Ihre URLs kein länderspezifisches Gebietsschema enthalten, achten Sie einfach auf den folgenden Text `/en-us/` oder `/en/` oder ein anderes Sprachgebietsschema an einer beliebigen Stelle in der URL.
Wenn keines davon in Ihren URLs vorkommt, bestehen Sie diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot: GitHub-Kommentar zu einem hinzugefügten Ländergebietsschema in URLs](../../translated_images/de/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Um dieses Problem zu beheben, öffnen Sie den vom Workflow markierten Dateipfad und entfernen Sie das Ländergebietsschema aus den URLs.

Sobald Sie das Ländergebietsschema entfernt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, ist alles in Ordnung.

Glückwunsch! Wir melden uns so bald wie möglich mit Rückmeldungen zu Ihrem Beitrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->