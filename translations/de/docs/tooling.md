# Werkzeuge im Repository

## Lehrplan als PDF exportieren

Verwenden Sie Node.js 22 oder höher. Führen Sie im Stammverzeichnis des Repositorys Folgendes aus:

```shell
npm ci
npm run pdf:install
npm run convert
```

Unter Linux benötigt Playwright möglicherweise auch Browser-Systemabhängigkeiten. Installieren Sie diese
mit `npx playwright install --with-deps chromium`.

Der Konverter liest der Reihe nach die Markdown-Kapitellinks in `docs/_sidebar.md`
und schreibt `pdf/readme.pdf`. Bearbeiten Sie `docsifytopdf.js`, um die Inhaltsdateien,
den Ausgabepfad, Druckränder oder den Medienmodus zu ändern. Relative Kapitelbilder werden aus
ihren ursprünglichen Verzeichnissen aufgelöst. Temporäres HTML wird immer entfernt, auch im Fehlerfall.

Der Export verwendet Markdown-it und Playwrights Chromium statt der eingestellten
docsify-to-pdf-Toolchain. JavaScript im gerenderten Dokument ist deaktiviert.

## Abhängigkeiten der TypeScript-Lektionen

Die TypeScript-Lektions-Apps benötigen Node.js 20 oder 22 und höher. Sie setzen vorübergehend
ausschließlich nodemons minimatch-Abhängigkeit auf Version 11.0.8 oder höher, weil
nodemon 3.1.14 weiterhin die anfällige Version 10 anfordert. Entfernen Sie die Überschreibung, sobald
nodemon upstream eine gepatchte minimatch-Version unterstützt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->