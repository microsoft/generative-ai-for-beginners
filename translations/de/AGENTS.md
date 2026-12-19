# AGENTS.md

## Projektübersicht

Dieses Repository enthält einen umfassenden Lehrplan mit 21 Lektionen zu den Grundlagen generativer KI und zur Anwendungsentwicklung. Der Kurs richtet sich an Einsteiger und behandelt alles – von grundlegenden Konzepten bis zum Erstellen produktionsreifer Anwendungen.

**Wichtige Technologien:**
- Python 3.12+ (Python 3.14.11 empfohlen) mit Bibliotheken: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript mit Node.js und Bibliotheken: `openai` (Azure OpenAI und Microsoft Foundry Models, beide über den `/openai/v1/` Endpunkt)
- Das Beta- `azure-ai-inference` (Python-) / `@azure-rest/ai-inference` (JS-) SDK wurde am 2026-08-26 eingestellt; nicht verwenden – stattdessen das `openai` SDK mit dem Foundry- `/openai/v1/` Endpunkt verwenden
- Azure OpenAI Service, OpenAI API und Microsoft Foundry Models (GitHub Models wurde Ende Juli 2026 eingestellt)
- Jupyter Notebooks zum interaktiven Lernen
- Dev Containers für eine einheitliche Entwicklungsumgebung

**Repository-Struktur:**
- 21 nummerierte Verzeichnisse für Lektionen (00-21) mit READMEs, Codebeispielen und Aufgaben
- Mehrere Implementierungen: Beispiele in Python, TypeScript und gelegentlich .NET
- Übersetzungsverzeichnis mit mehr als 40 Sprachversionen
- Zentralisierte Konfiguration über die `.env` Datei (verwenden `.env.copy` als Vorlage)

## Einrichtungsbefehle

### Ersteinrichtung des Repositorys

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Einrichtung der Python-Umgebung

Verwenden Sie Python 3.14.11 für neue Umgebungen. Python 3.12 ist die mindestens unterstützte Version.
Erstellen Sie für Lektionen mit eigener Anforderungsdatei eine separate Umgebung.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Einrichtung von TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Einrichtung des Dev Containers (Empfohlen)

Das Repository enthält eine `.devcontainer` Konfiguration für GitHub Codespaces oder VS Code Dev Containers:

1. Öffnen Sie das Repository in GitHub Codespaces oder in VS Code mit der Dev Containers-Erweiterung
2. Der Dev Container führt automatisch Folgendes aus:
   - Python-Abhängigkeiten aus `requirements.txt`
   - Führt das Skript nach der Erstellung aus (`.devcontainer/post-create.sh`)
   - Richtet einen Jupyter-Kernel ein

## Entwicklungsworkflow

### Umgebungsvariablen

Alle Lektionen, die API-Zugriff erfordern, verwenden in `.env`:

- `OPENAI_API_KEY` - Für die OpenAI API
- `OPENAI_IMAGE_MODEL` - Optionale direkte Überschreibung des OpenAI-Image-Snapshots (Standard: `gpt-image-2.5-flare-2026-09-08`; das Lifecycle-Gate bleibt offen)
- `AZURE_OPENAI_API_KEY` - Für Azure OpenAI in Microsoft Foundry (Azure OpenAI Service ist jetzt Teil von Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI-Endpunkt-URL (Foundry-Ressourcenendpunkt)
- `AZURE_OPENAI_DEPLOYMENT` - Bereitstellungsname des Textmodells (Kurskandidat: `gpt-6-luna`, Azure-Version `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Bereitstellungsname des Embeddings-Modells (Kursstandard: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Separate Image-Bereitstellung für Lektion 09; niemals die Textbereitstellung verwenden
- `AZURE_OPENAI_API_VERSION` - API-Version (Standard: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Für Hugging-Face-Modelle
- `AZURE_INFERENCE_ENDPOINT` - Basis-URL der Microsoft Foundry-Ressource (z. B. `https://<resource-name>.services.ai.azure.com`, kein `/models` Suffix) für den Multi-Provider-Modellkatalog; Beispiele fügen `/openai/v1/` hinzu und verwenden das `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - API-Schlüssel für Microsoft Foundry Models (ersetzt das eingestellte `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Nur für das eigenständige Python-Rezeptbeispiel in Lektion 06: `key` (Standard) oder `entra` unter Verwendung von Azure-CLI-Anmeldedaten. Andere Beispiele mit schlüsselbasierter Authentifizierung berücksichtigen diese Option nicht.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` Bereitstellung, die vom eigenständigen Rezept in Lektion 06 verwendet wird, und `temperature` Beispiele mit deaktiviertem Reasoning
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` Bereitstellung für Dokument- und Suchanfrage-Embeddings in Lektion 20

### Modellkonventionen (wichtig)

- **Einstellung und Auslaufen getrennt prüfen.** Die Prüfung vom **2026-12-11** zielt auf **2027-06-11**. Dokumentieren Sie Anbieter, Hosting-Pfad, genaue Version, Bereitstellungstyp, Lifecycle-Phase und Termine. Eine GA-Kennzeichnung oder ein fehlendes Datum ist keine Supportgarantie. Siehe [die Lifecycle-Checkliste des Anbieters](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Der Kandidat für die Textmigration ist `gpt-6-luna`**, unter Verwendung der Responses API. Der bestätigte GA-Start auf Azure am `2026-09-22` ergibt zusammen mit der üblichen Zwölfmonatsrichtlinie eine richtlinienbasierte Grenze für die Einstellung am `2027-09-22`; das geplante Auslaufen ist davon getrennt `2028-03-11`. Dies stützt den Prüfzeitraum, nicht den Abschluss der Live-Labs. Leiten Sie Termine nicht allein aus Versionszeichenfolgen ab. Das Auslaufdatum von Embedding Version 1 belegt nicht, dass das Modell während des gesamten Zeitraums für neue Abonnements verfügbar ist. Für OpenAI direkt gilt ein separater Lifecycle.
- **Die Sampling-Unterstützung ist modellspezifisch.** Die Lektionen 04/und 06 verwenden `gpt-6-luna` über Chat Completions mit `reasoning_effort="none"`, `temperature`/`top_p` und `max_completion_tokens`. Verwenden Sie nicht `max_tokens` und nehmen Sie nicht an, dass andere Reasoning-Modelle diese Einstellungen akzeptieren.
- **Kleine Ausgabebudgets nutzbar halten.** Einfache Textübungen mit knappen Token-Limits deaktivieren Reasoning (`reasoning={"effort": "none"}` für Responses). Planen Sie bei Übungen, die Reasoning erfordern, sowohl Reasoning-Tokens als auch die sichtbare Ausgabe ein. Bewahren Sie alle Antwort-Elemente auf, wenn Sie Funktionsergebnisse zurückgeben.
- **Gesperrte Lernziele beibehalten.** Die SFT-Übung in Lektion 18 und die Lektionen 20/und 21 mit Mistral-/Meta-Generierung bleiben während des Prüfzeitraums gesperrt. Inferenzunterstützung oder RFT ist kein Ersatz für SFT; ein anderer Herausgeber ergibt kein gleichwertiges Mistral-/Meta-Lab. In Lektion 20 werden alle Dokument-/und Abfragevektoren sowie der FAISS-Index mit derselben Embedding-Bereitstellung neu generiert.
- **Bilder verwenden eine separate Bereitstellung und API.** Der Kandidat für Python in Lektion 09/Die TypeScript-Migration verwendet `gpt-image-2.5-flare` mit der Images API v1, mittlerer Qualität und PNG-/Base64-Ausgabe, ohne datierte API-Version oder veraltetes `response_format`. Der genaue Lifecycle und die Live-Bildvalidierung bleiben gesperrt; der .NET-Pfad ist nicht validiert.
- **Foundry Local ist kein direkt austauschbarer Cloud-Endpunkt.** Die verifizierte Textdiagnose mit CLI 0.14.0 verwendet `/v1/chat/completions`, nicht die Cloud- `/openai/v1/responses`. Der Supportzeitraum der Vorschau ist ungeklärt. Eine zwischengespeicherte Phi-Textantwort validiert weder Embeddings noch Bilder, gehostete Agents, SFT, Mistral oder Meta. Wenden Sie Auslaufdaten für Azure-gehostete Dienste niemals auf heruntergeladene Gewichte an.
- **Lokale Diagnosen begrenzen.** `19-slm/python/foundrylocal-chat.py` ermittelt den dynamischen Port des vorhandenen Servers und eine zwischengespeicherte Modell-ID, ohne einen Server zu starten oder Modelle herunterzuladen. Verwenden Sie den nativen Host, nicht die Loopback-Schnittstelle eines Codespace oder Containers.

### Python-Beispiele ausführen

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript-Beispiele ausführen

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks ausführen

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Mit verschiedenen Lektionstypen arbeiten

- **"Learn-Lektionen**: Konzentrieren Sie sich auf die Dokumentation und Konzepte in README.md
- **"Build-Lektionen**: Fügen Sie funktionierende Codebeispiele in Python und TypeScript hinzu
- Jede Lektion enthält eine README.md mit Theorie, Erläuterungen zum Code und Links zu Videoinhalten

## Richtlinien zum Code-Stil

### Python

- Verwenden Sie `python-dotenv` zur Verwaltung von Umgebungsvariablen
- Importieren Sie die `openai` Bibliothek für API-Interaktionen
- Verwenden Sie `pylint` für die Lint-Prüfung (einige Beispiele enthalten `# pylint: disable=all` der Einfachheit halber)
- Befolgen Sie die Benennungskonventionen von PEP 8
- Speichern Sie API-Anmeldedaten in der `.env` Datei, niemals im Code

### TypeScript

- Verwenden Sie das `dotenv` Paket für Umgebungsvariablen
- TypeScript-Konfiguration in `tsconfig.json` für jede App
- Verwenden Sie das `openai` Paket für Azure OpenAI und Microsoft Foundry Models (richten Sie den Client auf den `/openai/v1/` Endpunkt). Verwenden Sie `client.responses.create` für Text- und Function-Calling-Beispiele mit `gpt-6-luna`; verwenden Sie `client.chat.completions.create` für anbieterspezifische Modelle und die Demos mit explizit konfigurierter Temperatur
- Verwenden Sie `nodemon` für die Entwicklung mit automatischem Neuladen
- Vor dem Ausführen erstellen: `npm run build` dann `npm start`

### Allgemeine Konventionen

- Halten Sie Codebeispiele einfach und lehrreich
- Fügen Sie Kommentare hinzu, die wichtige Konzepte erläutern
- Der Code jeder Lektion sollte in sich abgeschlossen und ausführbar sein
- Verwenden Sie einheitliche Namen: `aoai-` Präfix für Azure OpenAI, `oai-` für die OpenAI API, `githubmodels-` für Microsoft Foundry Models (Altpräfix aus der Zeit von GitHub Models, das beibehalten wurde)

## Richtlinien zur Dokumentation

### Markdown-Stil

- Verwenden Sie aussagekräftige Markdown-Links mit Linktext in eckigen Klammern und URL in runden Klammern
- Relative Links müssen mit `./` oder `../`
- Alle Links zu Microsoft-Domains müssen die Tracking-ID enthalten: `?WT.mc_id=academic-105485-koreyst`
- Links in das generierte `translations/` Verzeichnis benötigen keine Tracking-IDs; die Zieldateien müssen dennoch vorhanden sein
- Keine länderspezifischen Gebietsschemas in URLs (vermeiden `/en-us/`)
- Bilder werden im `./images` Ordner unter aussagekräftigen Namen gespeichert
- Verwenden Sie englische Buchstaben, Zahlen und Bindestriche in Dateinamen

### Unterstützung für Übersetzungen

- Das Repository unterstützt über 40 Sprachen durch automatisierte GitHub Actions
- Übersetzungen werden im `translations/` Verzeichnis gespeichert
- Reichen Sie keine unvollständigen Übersetzungen ein
- Maschinelle Übersetzungen werden nicht akzeptiert
- Übersetzte Bilder werden im `translated_images/` Verzeichnis gespeichert

## Tests und Validierung

### Prüfungen vor der Einreichung

Dieses Repository verwendet GitHub Actions zur Validierung. Vor dem Einreichen von PRs:

1. **Markdown-Links prüfen**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Manuelle Tests**:
   - Python-Beispiele testen: venv aktivieren und Skripte ausführen
   - TypeScript-Beispiele testen: `npm install`, `npm run build`, `npm start`
   - Überprüfen, ob Umgebungsvariablen korrekt konfiguriert sind
   - Prüfen, ob API-Schlüssel mit den Codebeispielen funktionieren

3. **Codebeispiele**:
   - Sicherstellen, dass der gesamte Code fehlerfrei ausgeführt wird
   - Wenn zutreffend, mit Azure OpenAI und OpenAI API testen
   - Überprüfen, ob Beispiele mit Microsoft Foundry Models funktionieren, sofern unterstützt

### Automatisierte Tests

Führen Sie die Tests der gemeinsam genutzten Hilfsprogramme und die Regressionstests der wissenschaftlichen Beispiele im Stammverzeichnis des Repositorys aus:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Bei den wissenschaftlichen Prüfungen wird Notebook-Code mit echten numerischen Bibliotheken und synthetischen
Antworten von Anbietern ausgeführt. Sie validieren weder die Verfügbarkeit von Live-Modellen noch Anmeldedaten oder
das Verhalten des Dienstes. Führen Sie Prüfungen mit Live-Anbietern getrennt aus und committen Sie niemals deren Geheimnisse.
Die Modellanforderungstests verwenden das echte Python-OpenAI-SDK mit einem Mock-HTTP-Transport;
sie validieren die Serialisierung von Anforderungen und die Verarbeitung von Antworten, nicht die gehostete Inferenz.

## Richtlinien für Pull Requests

### Vor dem Einreichen

1. Änderungen am Code gegebenenfalls sowohl in Python als auch in TypeScript testen
2. Markdown-Validierung ausführen (wird bei PRs automatisch ausgelöst)
3. Sicherstellen, dass alle Microsoft-URLs Tracking-IDs enthalten
4. Prüfen, ob relative Links gültig sind
5. Überprüfen, ob Bilder korrekt referenziert sind

### Format für PR-Titel

- Verwenden Sie aussagekräftige Titel: `[Lesson 06] Fix Python example typo` oder `Update README for lesson 08`
- Gegebenenfalls Issue-Nummern angeben: `Fixes #123`

### PR-Beschreibung

- Erläutern, was geändert wurde und warum
- Auf verwandte Issues verweisen
- Bei Codeänderungen angeben, welche Beispiele getestet wurden
- Bei Übersetzungs-PRs alle Dateien für eine vollständige Übersetzung einreichen

### Voraussetzungen für Beiträge

- Microsoft CLA unterzeichnen (erfolgt automatisch beim ersten PR)
- Das Repository auf Ihr Konto forken, bevor Sie Änderungen vornehmen
- Ein PR pro zusammengehöriger Änderung (Keine nicht zusammenhängenden Fehlerbehebungen kombinieren)
- PRs nach Möglichkeit gezielt und klein halten

## Häufige Arbeitsabläufe

### Ein neues Codebeispiel hinzufügen

1. Zum passenden Lektionverzeichnis navigieren
2. Ein Beispiel im Unterverzeichnis `python/` oder `typescript/` erstellen
3. Benennungskonvention befolgen: `{provider}-{example-name}.{py|ts|js}`
4. Mit tatsächlichen API-Anmeldedaten testen
5. Neue Umgebungsvariablen in der README der Lektion dokumentieren

### Dokumentation aktualisieren

1. README.md im Lektionverzeichnis bearbeiten
2. Markdown-Richtlinien befolgen (Tracking-IDs, relative Links)
3. Aktualisierungen von Übersetzungen werden durch GitHub Actions durchgeführt (nicht manuell bearbeiten)
4. Prüfen, ob alle Links gültig sind

### Mit Dev Containers arbeiten

1. Das Repository enthält `.devcontainer/devcontainer.json`
2. Das Skript nach der Erstellung installiert Python-Abhängigkeiten automatisch
3. Erweiterungen für Python und Jupyter sind vorkonfiguriert
4. Die Umgebung basiert auf `mcr.microsoft.com/devcontainers/universal:2.13`, wobei Python 3.14.11 durch das Python-Feature ausgewählt wird

## Bereitstellung und Veröffentlichung

Dies ist ein Lern-Repository – es gibt keinen Bereitstellungsprozess. Der Lehrplan wird genutzt über:

1. **GitHub-Repository**: Direkter Zugriff auf Code und Dokumentation
2. **GitHub Codespaces**: Sofort einsatzbereite Entwicklungsumgebung mit vorkonfigurierter Einrichtung
3. **Microsoft Learn**: Inhalte können auf der offiziellen Lernplattform veröffentlicht werden
4. **docsify**: Dokumentationswebsite auf Basis von Markdown (siehe `docsifytopdf.js` und `package.json`)

### Dokumentationswebsite erstellen

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Fehlerbehebung

### Häufige Probleme

**Python-Importfehler**:
- Stellen Sie sicher, dass die virtuelle Umgebung aktiviert ist
- Führen Sie aus `pip install -r requirements.txt`
- Prüfen Sie, ob Python-Version 3.12 oder höher installiert ist (3.14.11 empfohlen)

**TypeScript-Buildfehler**:
- Führen Sie aus `npm install` im jeweiligen App-Verzeichnis
- Prüfen Sie, ob die Node.js-Version kompatibel ist
- Löschen Sie `node_modules` und installieren Sie es bei Bedarf neu

**API-Authentifizierungsfehler**:
- Prüfen Sie, ob die Datei `.env` vorhanden ist und die richtigen Werte enthält
- Prüfen Sie, ob die API-Schlüssel gültig und nicht abgelaufen sind
- Stellen Sie sicher, dass die Endpunkt-URLs für Ihre Region korrekt sind

**Fehlende Umgebungsvariablen**:
- Kopieren Sie `.env.copy` nach `.env`
- Tragen Sie alle erforderlichen Werte für die Lektion ein, an der Sie arbeiten
- Starten Sie Ihre Anwendung nach der Aktualisierung neu `.env`

## Weitere Ressourcen

- [Einrichtungsleitfaden für den Kurs](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Richtlinien für Beiträge](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Verhaltenskodex](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Sicherheitsrichtlinie](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI auf Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Sammlung fortgeschrittener Codebeispiele](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projektspezifische Hinweise

- Dies ist ein **Lernrepository** mit Schwerpunkt auf dem Lernen, nicht auf produktionsreifem Code
- Die Beispiele sind bewusst einfach gehalten und konzentrieren sich auf die Vermittlung von Konzepten
- Codequalität und didaktische Klarheit werden gegeneinander abgewogen
- Jede Lektion ist in sich abgeschlossen und kann unabhängig bearbeitet werden
- Das Repository unterstützt mehrere API-Anbieter: Azure OpenAI, OpenAI, Microsoft Foundry Models sowie Offline-Anbieter wie Foundry Local und Ollama
- Die Inhalte sind mehrsprachig und werden mit automatisierten Übersetzungsworkflows gepflegt
- Aktive Community auf Discord für Fragen und Unterstützung

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->