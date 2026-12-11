# Repository-Tools

## Das Curriculum als PDF exportieren

Verwende Node.js 22 oder höher. Führe im Stammverzeichnis des Repositorys Folgendes aus:

```shell
npm ci
npm run pdf:install
npm run convert
```

Unter Linux benötigt Playwright möglicherweise auch Browser-Systemabhängigkeiten. Installiere sie
mit `npx playwright install --with-deps chromium`.

Der Konverter liest die Markdown-Kapitellinks in `docs/_sidebar.md`, der Reihe nach,
und schreibt `pdf/readme.pdf`. Bearbeite `docsifytopdf.js` um die Inhaltsdateien,
den Ausgabepfad, die Druckränder oder den Medienmodus zu ändern. Relative Kapitelbilder werden aus
ihren ursprünglichen Verzeichnissen aufgelöst. Temporäre HTML-Dateien werden immer entfernt, auch bei einem Fehler.

Der Export verwendet Markdown-it und Playwrights Chromium anstelle der eingestellten
docsify-to-pdf-Toolchain. JavaScript im gerenderten Dokument ist deaktiviert.

## Abhängigkeiten der TypeScript-Lektionen

Die TypeScript-Lektions-Apps erfordern Node.js 20 oder 22 und höher. Sie überschreiben vorübergehend
nur nodemons minimatch-Abhängigkeit mit Version 11, da nodemon 3.1.14 weiterhin Version 10 anfordert.
Lass jede gesperrte minimatch-Kopie auf Version 11.0.10 oder
höher, einschließlich der transitiven Abhängigkeit von glob, die von der nodemon-Überschreibung nicht
abgedeckt wird. Versionen 11.0.6 bis 11.0.9 sind betroffen durch
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Entferne die Überschreibung, sobald nodemon upstream eine gepatchte minimatch-Version unterstützt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->