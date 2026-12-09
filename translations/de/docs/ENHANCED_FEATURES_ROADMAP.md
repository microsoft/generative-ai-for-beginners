# Roadmap für erweiterte Funktionen und Verbesserungen

Dieses Dokument beschreibt empfohlene Erweiterungen und Verbesserungen für den Lehrplan „Generative KI für Einsteiger“, basierend auf einer umfassenden Codeüberprüfung und einer Analyse bewährter Branchenpraktiken.

## Zusammenfassung

Die Codebasis wurde im Hinblick auf Sicherheit, Codequalität und pädagogische Wirksamkeit analysiert. Dieses Dokument enthält Empfehlungen für sofortige Fehlerbehebungen, kurzfristige Verbesserungen und künftige Erweiterungen.

---

## 1. Sicherheitsverbesserungen (Priorität: Kritisch)

### 1.1 Sofortige Fehlerbehebungen (Abgeschlossen)

| Problem | Betroffene Dateien | Status |
|-------|----------------|--------|
| Fest codierter SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Behoben |
| Fehlende Validierung von Umgebungsvariablen | Mehrere JS-/TS-Dateien | Behoben |
| Unsichere Funktionsaufrufe | `11-integrating-with-function-calling/js-githubmodels/app.js` | Behoben |
| Nicht freigegebene Datei-Handles | `08-building-search-applications/scripts/` | Behoben |
| Fehlende Timeouts für Anfragen | `09-building-image-applications/python/` | Behoben |

### 1.2 Empfohlene zusätzliche Sicherheitsfunktionen

1. **Beispiele zur Ratenbegrenzung**
   - Beispielcode zur Implementierung einer Ratenbegrenzung für API-Aufrufe hinzufügen
   - Muster für exponentielles Backoff veranschaulichen

2. **Rotation von API-Schlüsseln**
   - Dokumentation zu bewährten Verfahren für die Rotation von API-Schlüsseln hinzufügen
   - Beispiele für die Verwendung von Azure Key Vault oder ähnlichen Diensten einfügen

3. **Integration von Inhaltssicherheitsfunktionen**
   - Beispiele zur Verwendung der Azure Content Safety API hinzufügen
   - Muster für die Moderation von Eingaben/und Ausgaben veranschaulichen

---

## 2. Verbesserungen der Codequalität

### 2.1 Hinzugefügte Konfigurationsdateien

| Datei | Zweck |
|------|---------|
| `.eslintrc.json` | Linting-Regeln für JavaScript/und TypeScript |
| `.prettierrc` | Standards zur Codeformatierung |
| `pyproject.toml` | Konfiguration der Python-Tools (Black, Ruff, mypy) |

### 2.2 Erstellte gemeinsam genutzte Hilfsprogramme

Neues `shared/python/` Modul mit:
- `env_utils.py` - Verarbeitung von Umgebungsvariablen
- `input_validation.py` - Validierung und Bereinigung von Eingaben
- `api_utils.py` - Sichere Wrapper für API-Anfragen

### 2.3 Empfohlene Codeverbesserungen

1. **Abdeckung mit Typannotationen**
   - Allen Python-Dateien Typannotationen hinzufügen
   - Den strikten TypeScript-Modus in allen TS-Projekten aktivieren

2. **Dokumentationsstandards**
   - Allen Python-Funktionen Docstrings hinzufügen
   - Allen JavaScript-/und TypeScript-Funktionen JSDoc-Kommentare hinzufügen

3. **Test-Framework**
   - pytest-Konfiguration und Beispieltests hinzufügen _(Erledigt: pytest-Konfiguration in `pyproject.toml`; Beispieltests für die gemeinsam genutzten Hilfsprogramme in [`tests/`](../../../tests) in CI ausführen)_
   - Jest-Konfiguration für JavaScript/und TypeScript hinzufügen

---

## 3. Pädagogische Erweiterungen

### 3.1 Neue Unterrichtsthemen

1. **Sicherheit in KI-Anwendungen** (Vorgeschlagene Lektion 22)
   - Prompt-Injection-Angriffe und Abwehrmaßnahmen
   - Verwaltung von API-Schlüsseln
   - Inhaltsmoderation
   - Ratenbegrenzung und Missbrauchsprävention

2. **Bereitstellung in der Produktion** (Vorgeschlagene Lektion 23)
   - Containerisierung mit Docker
   - CI-/CD-Pipelines
   - Überwachung und Protokollierung
   - Kostenverwaltung

3. **Fortgeschrittene RAG-Techniken** (Vorgeschlagene Lektion 24)
   - Hybride Suche (Stichwortsuche + semantische Suche)
   - Strategien für das Re-Ranking
   - Multimodale RAG
   - Evaluierungsmetriken

### 3.2 Verbesserungen vorhandener Lektionen

| Lektion | Empfohlene Verbesserung |
|--------|------------------------|
| 06 – Textgenerierung | Beispiele für Streaming-Antworten hinzufügen |
| 07 – Chat-Anwendungen | Muster für den Gesprächsspeicher hinzufügen |
| 08 – Suchanwendungen | Vergleich von Vektordatenbanken hinzufügen |
| 09 – Bildgenerierung | Beispiele für die Bildbearbeitung/und Bildvariationen hinzufügen |
| 11 – Funktionsaufrufe | Parallele Funktionsaufrufe hinzufügen |
| 15 – RAG | Vergleich von Chunking-Strategien hinzufügen |
| 17 – KI-Agenten | Orchestrierung mehrerer Agenten hinzufügen |

---

## 4. Modernisierung der APIs

### 4.1 Veraltete API-Muster (Migration abgeschlossen)

Alle Python- und TypeScript- **Chat** Beispiele wurden von der Chat Completions API zur **Responses API migriert** (`client.responses.create(...)` → `response.output_text`).

| Altes Muster | Neues Muster | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (Chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Abgeschlossen |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Abgeschlossen |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` Paket `client.responses.create()` → `response.output_text` | Abgeschlossen |
| `df.append()` (pandas) | `pd.concat()` | Abgeschlossen |

> **Hinweis:** Das Beta- `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) wurde am 26.08.2026 eingestellt. Die Beispiele für Microsoft Foundry Models verwenden jetzt das `openai` SDK mit dem Foundry `/openai/v1/` Endpunkt: `client.responses.create()` für OpenAI-Modelle wie `gpt-5-mini`sowie `client.chat.completions.create()` für Nicht-OpenAI-Modelle (z. B. Llama) und die `temperature` Demos. `AzureOpenAI()` wird absichtlich beibehalten, sofern es weiterhin gültig ist (Einbettungen und Bildgenerierung).

### 4.2 Neue API-Funktionen zur Demonstration

1. **Strukturierte Ausgaben** (OpenAI)
   - JSON-Modus
   - Funktionsaufrufe mit strikten Schemas

2. **Vision-Funktionen**
   - Bildanalyse mit GPT-4o (Vision)
   - Multimodale Prompts

3. **Integrierte Tools der Responses API** (ersetzt die veraltete Assistants API)
   - Code-Interpreter
   - Dateisuche
   - Websuche und benutzerdefinierte Tools

---

## 5. Verbesserungen der Infrastruktur

### 5.1 CI-/CD-Verbesserungen

Implementiert in [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python-Linting,/Formatierung (Ruff + Black) wird **verbindlich durchgesetzt** für das gepflegte `shared/` Hilfsmodul verwendet und ausgeführt **unverbindlich** im gesamten restlichen Lehrplan sowie ein unverbindlicher ESLint-Durchlauf für JavaScript und/TypeScript. Die beispielhafte Basiskonfiguration lautete:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Sicherheitsüberprüfungen

Implementiert in [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-Analyse für Python und JavaScript/und TypeScript (bei Pushes, Pull Requests und nach einem wöchentlichen Zeitplan) sowie eine Abhängigkeitsprüfung bei Pull Requests. Die beispielhafte Basiskonfiguration lautete:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Verbesserungen der Entwicklererfahrung

### 6.1 Verbesserungen am DevContainer

Implementiert in [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) und [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): Der Container enthält jetzt die Erweiterungen Pylance, Black Formatter, Ruff, ESLint, Prettier und Copilot, aktiviert die Formatierung beim Speichern gemäß der Black-/und Prettier-Konfiguration des Repos und installiert die Entwicklerwerkzeuge (`ruff`, `black`, `mypy`, `pytest`) damit der [Workflow zur Codequalität](../../../.github/workflows/code-quality.yml) lokal reproduziert werden `mcr.microsoft.com/devcontainers/universal` kann. Das Basis-Image enthält bereits Python und Node, daher sind keine zusätzlichen Funktionen erforderlich. Die beispielhafte Basiskonfiguration lautete:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Interaktiver Playground

Erwägen Sie, Folgendes hinzuzufügen:
- Jupyter-Notebooks mit vorausgefüllten API-Schlüsseln (über die Umgebung)
- Gradio-/und Streamlit-Demos für visuell Lernende
- Interaktive Quizze zur Wissensüberprüfung

---

## 7. Mehrsprachige Unterstützung

### 7.1 Aktuelle Sprachabdeckung

| Technologie | Abgedeckte Lektionen | Status |
|------------|-----------------|--------|
| Python | Alle | Abgeschlossen |
| TypeScript | 06-09, 11 | Teilweise |
| JavaScript | 06-08, 11 | Teilweise |
| .NET/C## | Einige | Teilweise |

### 7.2 Empfohlene Ergänzungen

1. **Go** – Wachsende Zahl an Tools für KI/und maschinelles Lernen
2. **Rust** – Leistungskritische Anwendungen
3. **Java/und Kotlin** – Unternehmensanwendungen

---

## 8. Leistungsoptimierungen

### 8.1 Optimierungen auf Codeebene

1. **Asynchrone/Await-Muster**
   - Asynchrone Beispiele für die Stapelverarbeitung hinzufügen
   - Gleichzeitige API-Aufrufe veranschaulichen

2. **Caching-Strategien**
   - Beispiele für das Zwischenspeichern von Einbettungen hinzufügen
   - Muster für das Zwischenspeichern von Antworten veranschaulichen

3. **Token-Optimierung**
   - Beispiele zur Verwendung von tiktoken hinzufügen
   - Techniken zur Prompt-Komprimierung veranschaulichen

### 8.2 Beispiele zur Kostenoptimierung

Beispiele hinzufügen, die Folgendes veranschaulichen:
- Modellauswahl basierend auf der Aufgabenkomplexität
- Prompt Engineering für effiziente Token-Nutzung
- Stapelverarbeitung für Massenoperationen

---

## 9. Barrierefreiheit und Internationalisierung

### 9.1 Aktueller Übersetzungsstatus

Alle Übersetzungen sind **vollständig** und werden automatisch vom [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)erstellt. Dieser erzeugt mehr als 50 Sprachversionen des Lehrplans und hält sie mit der englischen Originalversion synchron. Übersetzte Inhalte befinden sich unter `translations/` und lokalisierte Bilder unter `translated_images/`; die vollständige Liste der verfügbaren Sprachen ist oben in der README des Repositorys veröffentlicht.

| Aspekt | Status |
|--------|--------|
| Übersetzungsabdeckung | Vollständig – mehr als 50 Sprachen, alle Lektionen |
| Übersetzungsmethode | Automatisiert mit [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Mit der englischen Originalversion synchronisiert | Ja – wird automatisch neu generiert |

### 9.2 Verbesserungen der Barrierefreiheit

1. Alternativtexte zu allen Bildern hinzufügen
2. Sicherstellen, dass Codebeispiele korrekt syntaxhervorgehoben werden
3. Transkripte für alle Videoinhalte hinzufügen
4. Sicherstellen, dass der Farbkontrast den WCAG-Richtlinien entspricht

---

## 10. Umsetzungsprioritäten

### Phase 1: Sofort (Woche 1–2)
- [x] Kritische Sicherheitsprobleme beheben
- [x] Konfiguration zur Codequalität hinzufügen
- [x] Gemeinsam genutzte Hilfsprogramme erstellen
- [x] Sicherheitsrichtlinien dokumentieren

### Phase 2: Kurzfristig (Woche 3–4)
- [x] Veraltete API-Muster aktualisieren (Chat Completions → Responses API, Python + TypeScript)
- [ ] Allen Python-Dateien Typannotationen hinzufügen (Für das gepflegte `shared/` Modul erledigt; die Beispiele in den Lektionen bleiben einfach gehalten)
- [x] CI-/CD-Workflows zur Codequalität hinzufügen
- [x] Workflow zur Sicherheitsüberprüfung erstellen

### Phase 3: Mittelfristig (Monat 2–3)
- [ ] Neue Sicherheitslektion hinzufügen
- [ ] Lektion zur Bereitstellung in der Produktion hinzufügen
- [x] DevContainer-Konfiguration verbessern
- [ ] Interaktive Demos hinzufügen

### Phase 4: Langfristig (Ab Monat 4)
- [ ] Fortgeschrittene RAG-Lektion hinzufügen
- [ ] Sprachabdeckung erweitern
- [ ] Umfassende Testsuite hinzufügen
- [ ] Zertifizierungsprogramm erstellen

---

## Fazit

Diese Roadmap bietet einen strukturierten Ansatz zur Verbesserung des Lehrplans „Generative KI für Einsteiger“. Durch die Berücksichtigung von Sicherheitsaspekten, die Modernisierung von APIs und das Hinzufügen pädagogischer Inhalte bereitet der Kurs die Lernenden besser auf die Entwicklung realer KI-Anwendungen vor.

Bei Fragen oder Beiträgen erstellen Sie bitte ein Issue im GitHub-Repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->