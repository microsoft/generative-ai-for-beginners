# Mitwirken

Dieses Projekt begrüßt Beiträge und Vorschläge. Für die meisten Beiträge müssen Sie
einer Contributor License Agreement zustimmen (CLA) und erklären, dass Sie dazu berechtigt sind,
und uns tatsächlich die Rechte zur Nutzung Ihres Beitrags einräumen. Einzelheiten finden Sie unter
<https://cla.microsoft.com>.

> Wichtig: Übersetzen Sie Texte in diesem Repository bitte nicht maschinell. Wir überprüfen Übersetzungen gemeinsam mit der Community. Melden Sie sich daher nur für Übersetzungen in Sprachen, die Sie sicher beherrschen.

Wenn Sie einen Pull Request einreichen, ermittelt ein CLA-Bot automatisch, ob Sie
eine CLA einreichen müssen, und kennzeichnet den PR entsprechend (z. B. mit einem Label oder Kommentar). Folgen Sie einfach den
Anweisungen des Bots. Dies müssen Sie nur einmal für alle Repositories tun, die unsere CLA verwenden.

## Verhaltenskodex

Dieses Projekt hat den [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Weitere Informationen finden Sie in den [FAQ zum Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) oder wenden Sie sich an [opencode@microsoft.com](mailto:opencode@microsoft.com) wenn Sie weitere Fragen oder Kommentare haben.

## Frage oder Problem?

Bitte erstellen Sie keine GitHub-Issues für allgemeine Supportfragen. Die GitHub-Issue-Liste sollte für Feature-Anfragen und Fehlerberichte verwendet werden. So können wir tatsächliche Probleme oder Fehler im Code einfacher nachverfolgen und allgemeine Diskussionen von den eigentlichen Themen im Code getrennt halten.

## Tippfehler, Probleme, Fehler und Beiträge

Wenn Sie Änderungen am Repository Generative AI for Beginners einreichen, beachten Sie bitte die folgenden Empfehlungen.

* Forken Sie das Repository immer in Ihr eigenes Konto, bevor Sie Änderungen vornehmen.
* Fassen Sie nicht mehrere Änderungen in einem Pull Request zusammen. Reichen Sie beispielsweise Fehlerbehebungen und Dokumentationsaktualisierungen in separaten PRs ein.
* Wenn Ihr Pull Request Merge-Konflikte aufweist, aktualisieren Sie Ihren lokalen main-Zweig vor Ihren Änderungen so, dass er dem main-Zweig des Hauptrepositorys entspricht.
* Wenn Sie eine Übersetzung einreichen, erstellen Sie bitte einen PR für alle übersetzten Dateien, da wir keine Teilübersetzungen der Inhalte akzeptieren.
* Wenn Sie einen Tippfehler oder einen Dokumentationsfehler korrigieren, können Sie passende Änderungen in einem einzigen PR zusammenfassen.

## Redaktioneller Umfang und Produkte von Drittanbietern

Dieser Lehrplan konzentriert sich auf Microsoft-Technologien und herstellerneutrale offene Standards. Beiträge sollten einem klaren Bildungszweck dienen und dürfen nicht hauptsächlich darauf abzielen, ein kommerzielles Produkt, einen gehosteten Dienst, einen Modellrouter, ein SDK, einen MCP-Server oder ein anderes herstellerspezifisches Angebot eines Drittanbieters einzuführen oder zu bewerben.

Open-Source-Software und Abhängigkeiten von Drittanbietern können erwähnt werden, wenn sie erforderlich sind, um einen offenen Standard oder ein Interoperabilitätsszenario zu erklären, neutral dargestellt werden und nicht im Mittelpunkt ein Produkt oder ein gehosteter Endpunkt eines Anbieters steht. Wenn Ihr vorgeschlagener Beitrag ein herstellerspezifisches Produkt oder einen entsprechenden Dienst umfasst, erstellen Sie ein Issue und holen Sie vor dem Einreichen eines Pull Requests die Genehmigung der Maintainer ein.

Mitwirkende müssen alle relevanten Beschäftigungsverhältnisse, Beteiligungen, Sponsorings oder sonstigen Verbindungen zu einem Produkt oder Dienst offenlegen, der in ihrem Beitrag erwähnt wird. Stellen Sie keine unbelegten Angaben zu Preisen, Leistung, Sicherheit, Datenschutz oder Vergleichen auf. Ausführbare Beispiele dürfen standardmäßig keine Lernerdaten übermitteln oder über einen externen Dienst eines Drittanbieters öffentliche Aktionen ausführen.

## Allgemeine Schreibrichtlinien

- Achten Sie darauf, dass alle URLs in eckige Klammern gesetzt werden, gefolgt von einer runden Klammer, und dass weder außen noch innen zusätzliche Leerzeichen stehen. `[]()`.
- Achten Sie darauf, dass jeder relative Link (also ein Link zu anderen Dateien und Ordnern im Repository) mit einem `./` das auf eine Datei oder einen Ordner im aktuellen Arbeitsverzeichnis verweist, oder einem `../` das auf eine Datei oder einen Ordner in einem übergeordneten Arbeitsverzeichnis verweist, beginnt.
- Achten Sie darauf, dass jeder relative Link (also ein Link zu anderen Dateien und Ordnern im Repository) eine Tracking-ID (d. h. `?` oder `&` dann `wt.mc_id=` oder `WT.mc_id=`) am Ende enthält. Links in das generierte `translations/` Verzeichnis benötigen keine Tracking-IDs, müssen aber weiterhin auf vorhandene Dateien verweisen.
- Achten Sie darauf, dass jede URL aus den folgenden Domains _github.com, microsoft.com, visualstudio.com, aka.ms und azure.com_ eine Tracking-ID (d. h. `?` oder `&` dann `wt.mc_id=` oder `WT.mc_id=`) am Ende enthält.
- Achten Sie darauf, dass Ihre Links keine länderspezifischen Sprachregionen enthalten (d. h. `/en-us/` oder `/en/`).
- Achten Sie darauf, dass alle Bilder im `./images` Ordner gespeichert sind.
- Achten Sie darauf, dass die Bildnamen aussagekräftig sind und englische Buchstaben, Ziffern und Bindestriche enthalten.

## GitHub-Workflows

Informationen zur Einrichtung des PDF-Exports und zur Wartung der TypeScript-Abhängigkeiten finden Sie unter
[Repository-Tools](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Wenn Sie einen Pull Request einreichen, werden vier verschiedene Workflows ausgelöst, um die Einhaltung der oben genannten Regeln zu überprüfen.
Befolgen Sie einfach die hier aufgeführten Anweisungen, um die Workflow-Prüfungen zu bestehen.

- [Fehlerhafte relative Pfade überprüfen](#check-broken-relative-paths)
- [Tracking für Pfade überprüfen](#check-paths-have-tracking)
- [Tracking für URLs überprüfen](#check-urls-have-tracking)
- [URLs auf Sprachregionen überprüfen](#check-urls-dont-have-locale)

### Fehlerhafte relative Pfade überprüfen

Dieser Workflow stellt sicher, dass alle relativen Pfade in Ihren Dateien funktionieren.
Dieses Repository wird auf GitHub Pages bereitgestellt. Achten Sie daher beim Eingeben der Links, die alles miteinander verbinden, besonders darauf, niemanden an die falsche Stelle zu leiten.

Um sicherzustellen, dass Ihre Links richtig funktionieren, können Sie sie einfach in VS Code überprüfen.

Wenn Sie beispielsweise den Mauszeiger über einen Link in Ihren Dateien bewegen, werden Sie aufgefordert, dem Link zu folgen, indem Sie **Strg + klicken**

![Screenshot: Links in VS Code folgen](../../translated_images/de/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Wenn Sie auf einen Link klicken und er lokal nicht funktioniert, wird der Workflow mit Sicherheit fehlschlagen und der Link wird auch auf GitHub nicht funktionieren.

Um dieses Problem zu beheben, geben Sie den Link mithilfe von VS Code ein.

Wenn Sie `./` oder `../` eingeben, schlägt VS Code passende Optionen vor, aus denen Sie entsprechend Ihrer Eingabe auswählen können.

![Screenshot: relativen Pfad in VS Code auswählen](../../translated_images/de/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Folgen Sie dem Pfad, indem Sie auf die gewünschte Datei oder den gewünschten Ordner klicken. So können Sie sicher sein, dass Ihr Pfad korrekt ist.

Sobald Sie den richtigen relativen Pfad hinzugefügt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, sind Sie fertig.

### Tracking für Pfade überprüfen

Dieser Workflow stellt sicher, dass relative Pfade Tracking-IDs enthalten, mit Ausnahme von Links in das generierte `translations/` Verzeichnis. Die Prüfung auf fehlerhafte Pfade überprüft weiterhin diese Übersetzungsziele.
Dieses Repository wird auf GitHub Pages bereitgestellt. Daher müssen wir die Änderungen zwischen den verschiedenen Dateien und Ordnern nachverfolgen.

Um sicherzustellen, dass Ihre relativen Pfade Tracking-Informationen enthalten, überprüfen Sie einfach, ob der folgende Text `?wt.mc_id=` am Ende des Pfads steht.
Wenn er an Ihre relativen Pfade angehängt ist, bestehen Sie diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot: GitHub-Kommentar zu fehlendem Tracking in Pfaden](../../translated_images/de/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Um dieses Problem zu beheben, öffnen Sie den vom Workflow hervorgehobenen Dateipfad und fügen Sie die Tracking-ID am Ende der relativen Pfade hinzu.

Sobald Sie die Tracking-ID hinzugefügt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, sind Sie fertig.

### Tracking für URLs überprüfen

Dieser Workflow stellt sicher, dass alle Web-URLs Tracking-Informationen enthalten.
Dieses Repository ist für alle zugänglich. Daher müssen Sie den Zugriff nachverfolgen, um zu wissen, woher der Datenverkehr stammt.

Um sicherzustellen, dass Ihre URLs Tracking-Informationen enthalten, überprüfen Sie einfach, ob der folgende Text `?wt.mc_id=` am Ende der URL steht.
Wenn er an Ihre URLs angehängt ist, bestehen Sie diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot: GitHub-Kommentar zu fehlendem Tracking in URLs](../../translated_images/de/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Um dieses Problem zu beheben, öffnen Sie den vom Workflow hervorgehobenen Dateipfad und fügen Sie die Tracking-ID am Ende der URLs hinzu.

Sobald Sie die Tracking-ID hinzugefügt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, sind Sie fertig.

### URLs auf Sprachregionen überprüfen

Dieser Workflow stellt sicher, dass Web-URLs keine länderspezifischen Sprachregionen enthalten.
Dieses Repository ist weltweit für alle zugänglich. Achten Sie daher darauf, die Sprachregion Ihres Landes nicht in URLs aufzunehmen.

Um sicherzustellen, dass Ihre URLs keine länderspezifischen Sprachregionen enthalten, überprüfen Sie einfach, ob der folgende Text `/en-us/` oder `/en/` oder eine andere Sprachregion irgendwo in der URL vorkommt.
Wenn der Text in Ihren URLs nicht vorkommt, bestehen Sie diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot: GitHub-Kommentar zu hinzugefügter Ländersprache in URLs](../../translated_images/de/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Um dieses Problem zu beheben, öffnen Sie den vom Workflow hervorgehobenen Dateipfad und entfernen Sie die Ländersprache aus den URLs.

Sobald Sie die Ländersprache entfernt haben, speichern und übertragen Sie Ihre Änderungen. Der Workflow wird dann erneut ausgelöst, um sie zu überprüfen.
Wenn Sie die Prüfung bestehen, sind Sie fertig.

Herzlichen Glückwunsch! Wir melden uns so bald wie möglich mit Rückmeldungen zu Ihrem Beitrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->