# Mitwirken

Dieses Projekt begrüßt Beiträge und Vorschläge. Für die meisten Beiträge musst du
einer Contributor License Agreement (CLA) zustimmen, in der du erklärst, dass du das Recht hast,
uns die Rechte zur Nutzung deines Beitrags einzuräumen, und dies auch tatsächlich tust. Weitere Informationen findest du unter
<https://cla.microsoft.com>.

> Wichtig: Bitte verwende beim Übersetzen von Texten in diesem Repository keine maschinelle Übersetzung. Wir überprüfen Übersetzungen gemeinsam mit der Community. Bitte hilf daher nur bei Übersetzungen in Sprachen mit, die du gut beherrschst.

Wenn du einen Pull Request einreichst, ermittelt ein CLA-Bot automatisch, ob du
eine CLA bereitstellen musst, und versieht den PR entsprechend (z. B. mit einem Label oder Kommentar). Folge einfach den
Anweisungen des Bots. Dies musst du nur einmal für alle Repositories tun, die unsere CLA verwenden.

## Verhaltenskodex

Dieses Projekt hat den [Microsoft Open Source-Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst) übernommen.
Weitere Informationen findest du in den [FAQ zum Verhaltenskodex](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst). Bei weiteren Fragen oder Anmerkungen kannst du dich an [opencode@microsoft.com](mailto:opencode@microsoft.com) wenden.

## Fragen oder Probleme?

Bitte erstelle keine GitHub-Issues für allgemeine Supportfragen, da die GitHub-Issue-Liste für Funktionsanfragen und Fehlermeldungen vorgesehen ist. So können wir tatsächliche Probleme oder Fehler im Code einfacher nachverfolgen und die allgemeine Diskussion von der Diskussion über den Code getrennt halten.

## Tippfehler, Probleme, Fehler und Beiträge

Wenn du Änderungen am Repository Generative AI for Beginners einreichst, halte dich bitte an die folgenden Empfehlungen.

* Forke das Repository immer in dein eigenes Konto, bevor du Änderungen daran vornimmst
* Fasse nicht mehrere Änderungen in einem Pull Request zusammen. Reiche beispielsweise Fehlerbehebungen und Dokumentationsaktualisierungen in separaten PRs ein
* Wenn dein Pull Request Merge-Konflikte aufweist, aktualisiere dein lokales main vor deinen Änderungen so, dass es dem main im Hauptrepository entspricht
* Wenn du eine Übersetzung einreichst, erstelle bitte einen PR für alle übersetzten Dateien, da wir keine unvollständigen Übersetzungen der Inhalte akzeptieren
* Wenn du einen Tippfehler oder ein Dokumentationsproblem behebst, kannst du geeignete Änderungen in einem einzigen PR zusammenfassen

## Redaktioneller Umfang und Produkte von Drittanbietern

Dieser Lehrplan konzentriert sich auf Microsoft-Technologien und herstellerneutrale offene Standards. Beiträge sollten einem klaren Bildungszweck dienen und dürfen nicht in erster Linie dazu gedacht sein, ein kommerzielles Produkt eines Drittanbieters, einen gehosteten Dienst, einen Modell-Router, ein SDK, einen MCP-Server oder ein anderes herstellerspezifisches Angebot einzuführen oder zu bewerben.

Open-Source-Software und Abhängigkeiten von Drittanbietern können erwähnt werden, wenn sie notwendig sind, um einen offenen Standard oder ein Interoperabilitätsszenario zu erklären, neutral dargestellt werden und sich nicht auf das Produkt oder den gehosteten Endpunkt eines Anbieters konzentrieren. Wenn dein vorgeschlagener Beitrag ein herstellerspezifisches Produkt oder einen herstellerspezifischen Dienst enthält, erstelle ein Issue und hole die Genehmigung der Maintainer ein, bevor du einen Pull Request einreichst.

Beitragende müssen alle relevanten Beschäftigungsverhältnisse, Eigentumsverhältnisse, Sponsorings oder sonstigen Verbindungen zu einem Produkt oder Dienst offenlegen, auf das bzw. den in ihrem Beitrag verwiesen wird. Füge keine unbelegten Aussagen zu Preisen, Leistung, Sicherheit, Datenschutz oder Vergleichen hinzu. Ausführbare Beispiele dürfen standardmäßig keine Lernerdaten übermitteln und keine öffentlichen Aktionen über einen externen Dienst eines Drittanbieters ausführen.

## Allgemeine Hinweise zum Schreiben

- Stelle sicher, dass alle URLs in eckigen Klammern stehen, gefolgt von runden Klammern ohne zusätzliche Leerzeichen darum oder darin `[]()`.
- Stelle sicher, dass jeder relative Link (d. h. Links zu anderen Dateien und Ordnern im Repository) mit einem `./` beginnt, das auf eine Datei oder einen Ordner im aktuellen Arbeitsverzeichnis verweist, oder mit einem `../`, das auf eine Datei oder einen Ordner in einem übergeordneten Arbeitsverzeichnis verweist.
- Stelle sicher, dass jeder relative Link (d. h. Links zu anderen Dateien und Ordnern im Repository) am Ende eine Tracking-ID enthält (d. h. `?` oder `&`, gefolgt von `wt.mc_id=` oder `WT.mc_id=`).
- Stelle sicher, dass jede URL aus den folgenden Domains _github.com, microsoft.com, visualstudio.com, aka.ms und azure.com_ am Ende eine Tracking-ID enthält (d. h. `?` oder `&`, gefolgt von `wt.mc_id=` oder `WT.mc_id=`).
- Stelle sicher, dass deine Links keine länderspezifische Sprachvariante enthalten (d. h. `/en-us/` oder `/en/`).
- Stelle sicher, dass alle Bilder im Ordner `./images` gespeichert sind.
- Stelle sicher, dass die Bilder aussagekräftige Namen haben, die englische Buchstaben, Zahlen und Bindestriche enthalten.

## GitHub-Workflows

Informationen zur Einrichtung des PDF-Exports und zur Wartung der TypeScript-Abhängigkeiten findest du unter
[Repository-Tools](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Wenn du einen Pull Request einreichst, werden vier verschiedene Workflows ausgelöst, um die Einhaltung der vorherigen Regeln zu überprüfen.
Folge einfach den hier aufgeführten Anweisungen, um die Workflow-Prüfungen zu bestehen.

- [Auf fehlerhafte relative Pfade prüfen](#check-broken-relative-paths)
- [Prüfen, ob Pfade Tracking enthalten](#check-paths-have-tracking)
- [Prüfen, ob URLs Tracking enthalten](#check-urls-have-tracking)
- [Prüfen, ob URLs keine Sprachvariante enthalten](#check-urls-dont-have-locale)

### Auf fehlerhafte relative Pfade prüfen

Dieser Workflow stellt sicher, dass alle relativen Pfade in deinen Dateien funktionieren.
Dieses Repository wird auf GitHub Pages bereitgestellt. Achte daher besonders darauf, beim Eingeben der Links, die alles miteinander verbinden, niemanden an die falsche Stelle zu leiten.

Um sicherzustellen, dass deine Links richtig funktionieren, kannst du sie einfach mit VS Code überprüfen.

Wenn du beispielsweise auf einen Link in deinen Dateien zeigst, wirst du aufgefordert, ihm mit **Strg + Klick** zu folgen

![Screenshot: Links in VS Code folgen](../../translated_images/de/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot der Aufforderung in VS Code, einem Link zu folgen, wenn du darauf zeigst.")

Wenn du auf einen Link klickst und er lokal nicht funktioniert, wird der Workflow mit Sicherheit ausgelöst und der Link wird auch auf GitHub nicht funktionieren.

Um dieses Problem zu beheben, gib den Link mithilfe von VS Code ein.

Wenn du `./` oder `../` eingibst, zeigt VS Code je nach deiner Eingabe eine Auswahl der verfügbaren Optionen an.

![Screenshot: Relativen Pfad in VS Code auswählen](../../translated_images/de/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot der Aufforderung in VS Code, einen relativen Pfad aus einer Popup-Liste auszuwählen.")

Folge dem Pfad, indem du auf die gewünschte Datei oder den gewünschten Ordner klickst. So kannst du sicher sein, dass dein Pfad nicht fehlerhaft ist.

Sobald du den richtigen relativen Pfad hinzugefügt, gespeichert und deine Änderungen übertragen hast, wird der Workflow erneut ausgelöst, um deine Änderungen zu überprüfen.
Wenn du die Prüfung bestehst, bist du startklar.

### Prüfen, ob Pfade Tracking enthalten

Dieser Workflow stellt sicher, dass jeder relative Pfad Tracking enthält.
Dieses Repository wird auf GitHub Pages bereitgestellt. Daher müssen wir die Navigation zwischen den verschiedenen Dateien und Ordnern nachverfolgen.

Um sicherzustellen, dass deine relativen Pfade Tracking enthalten, prüfe einfach, ob am Ende des Pfads der folgende Text steht: `?wt.mc_id=`.
Wenn er an deine relativen Pfade angehängt ist, bestehst du diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot eines GitHub-Kommentars zur Prüfung fehlenden Trackings in Pfaden](../../translated_images/de/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot eines GitHub-Kommentars, der fehlendes Tracking in relativen Pfaden anzeigt")

Um dieses Problem zu beheben, öffne den Dateipfad, auf den der Workflow hingewiesen hat, und füge die Tracking-ID am Ende der relativen Pfade hinzu.

Sobald du die Tracking-ID hinzugefügt, gespeichert und deine Änderungen übertragen hast, wird der Workflow erneut ausgelöst, um deine Änderungen zu überprüfen.
Wenn du die Prüfung bestehst, bist du startklar.

### Prüfen, ob URLs Tracking enthalten

Dieser Workflow stellt sicher, dass jede Web-URL Tracking enthält.
Dieses Repository ist für alle verfügbar. Daher musst du den Zugriff nachverfolgen, um zu wissen, woher der Datenverkehr kommt.

Um sicherzustellen, dass deine URLs Tracking enthalten, prüfe einfach, ob am Ende der URL der folgende Text steht: `?wt.mc_id=`.
Wenn er an deine URLs angehängt ist, bestehst du diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot eines GitHub-Kommentars zur Prüfung fehlenden Trackings in URLs](../../translated_images/de/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot eines GitHub-Kommentars, der fehlendes Tracking in URLs anzeigt")

Um dieses Problem zu beheben, öffne den Dateipfad, auf den der Workflow hingewiesen hat, und füge die Tracking-ID am Ende der URLs hinzu.

Sobald du die Tracking-ID hinzugefügt, gespeichert und deine Änderungen übertragen hast, wird der Workflow erneut ausgelöst, um deine Änderungen zu überprüfen.
Wenn du die Prüfung bestehst, bist du startklar.

### Prüfen, ob URLs keine Sprachvariante enthalten

Dieser Workflow stellt sicher, dass Web-URLs keine länderspezifische Sprachvariante enthalten.
Dieses Repository ist weltweit für alle verfügbar. Achte daher darauf, in URLs keine Sprachvariante deines Landes einzufügen.

Um sicherzustellen, dass deine URLs keine länderspezifische Sprachvariante enthalten, prüfe einfach, ob der folgende Text `/en-us/` oder `/en/` oder eine andere Sprachvariante irgendwo in der URL vorkommt.
Wenn sie in deinen URLs nicht vorkommt, bestehst du diese Prüfung.

Andernfalls wird möglicherweise der folgende Fehler angezeigt.

![Screenshot eines GitHub-Kommentars zur Prüfung der länderspezifischen Sprachvariante](../../translated_images/de/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot eines GitHub-Kommentars, der eine in URLs eingefügte länderspezifische Sprachvariante anzeigt")

Um dieses Problem zu beheben, öffne den Dateipfad, auf den der Workflow hingewiesen hat, und entferne die länderspezifische Sprachvariante aus den URLs.

Sobald du die länderspezifische Sprachvariante entfernt, gespeichert und deine Änderungen übertragen hast, wird der Workflow erneut ausgelöst, um deine Änderungen zu überprüfen.
Wenn du die Prüfung bestehst, bist du startklar.

Vielen Dank! Wir melden uns so bald wie möglich mit Rückmeldungen zu deinem Beitrag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->