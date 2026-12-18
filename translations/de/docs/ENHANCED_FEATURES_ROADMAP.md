# Roadmap für erweiterte Funktionen und Verbesserungen

Dieses Dokument beschreibt empfohlene Erweiterungen und Verbesserungen für den Lehrplan „Generative AI for Beginners“, basierend auf einer umfassenden Codeprüfung und einer Analyse bewährter Branchenpraktiken.

## Zusammenfassung

Die Codebasis wurde im Hinblick auf Sicherheit, Codequalität und pädagogische Wirksamkeit analysiert. Dieses Dokument enthält Empfehlungen für sofortige Korrekturen, kurzfristige Verbesserungen und zukünftige Erweiterungen.

---

## 1. Sicherheitsverbesserungen (Priorität: Kritisch)

### 1.1 Sofortige Korrekturen (Abgeschlossen)

| Problem | Betroffene Dateien | Status |
|-------|----------------|--------|
| Hartcodierter SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Behoben |
| Fehlende Validierung der Umgebungsvariablen | Mehrere JS-/TS-Dateien | Behoben |
| Unsichere Funktionsaufrufe | `11-integrating-with-function-calling/js-githubmodels/app.js` | Behoben |
| Nicht freigegebene Dateihandles | `08-building-search-applications/scripts/` | Behoben |
| Fehlende Zeitlimits für Anfragen | `09-building-image-applications/python/` | Behoben |

### 1.2 Empfohlene zusätzliche Sicherheitsfunktionen

1. **Beispiele zur Ratenbegrenzung**
   - Beispielcode zur Implementierung einer Ratenbegrenzung für API-Aufrufe hinzufügen
   - Muster für exponentielles Backoff veranschaulichen

2. **API-Schlüsselrotation**
   - Dokumentation zu bewährten Verfahren für die Rotation von API-Schlüsseln hinzufügen
   - Beispiele für die Verwendung von Azure Key Vault oder ähnlichen Diensten einfügen

3. **Integration von Inhaltssicherheit**
   - Beispiele zur Verwendung der Azure Content Safety API hinzufügen
   - Muster für die Moderation von Eingaben/und Ausgaben veranschaulichen

---

## 2. Verbesserungen der Codequalität

### 2.1 Hinzugefügte Konfigurationsdateien

| Datei | Zweck |
|------|---------|
| `.eslintrc.json` | JavaScript-/Linting-Regeln für TypeScript |
| `.prettierrc` | Standards für die Codeformatierung |
| `pyproject.toml` | Konfiguration der Python-Tools (Black, Ruff, mypy) |

### 2.2 Gemeinsame Hilfsfunktionen erstellt

Neues `shared/python/` Modul mit:
- `env_utils.py` - Umgang mit Umgebungsvariablen
- `input_validation.py` - Validierung und Bereinigung von Eingaben
- `api_utils.py` - Sichere Wrapper für API-Anfragen

### 2.3 Empfohlene Codeverbesserungen

1. **Abdeckung mit Typannotationen**
   - Typannotationen zu allen Python-Dateien hinzufügen
   - Den strikten TypeScript-Modus in allen TS-Projekten aktivieren

2. **Dokumentationsstandards**
   - Docstrings zu allen Python-Funktionen hinzufügen
   - JSDoc-Kommentare zu allen JavaScript-/und TypeScript-Funktionen hinzufügen

3. **Test-Framework**
   - pytest-Konfiguration und Beispieltests hinzufügen _(bereits eingerichtet: pytest-Konfiguration in `pyproject.toml`; Beispieltests für die gemeinsamen Hilfsfunktionen in [`tests/`](../../../tests) werden in CI ausgeführt)_
   - Jest-Konfiguration für JavaScript hinzufügen/und TypeScript

---

## 3. Pädagogische Verbesserungen

### 3.1 Neue Unterrichtsthemen

1. **Sicherheit in KI-Anwendungen** (Vorgeschlagene Lektion 22)
   - Prompt-Injection-Angriffe und Abwehrmaßnahmen
   - Verwaltung von API-Schlüsseln
   - Inhaltsmoderation
   - Ratenbegrenzung und Missbrauchsprävention

2. **Produktionsbereitstellung** (Vorgeschlagene Lektion 23)
   - Containerisierung mit Docker
   - CI-/CD-Pipelines
   - Überwachung und Protokollierung
   - Kostenverwaltung

3. **Fortgeschrittene RAG-Techniken** (Vorgeschlagene Lektion 24)
   - Hybride Suche (Schlüsselwort + semantisch)
   - Strategien für das Re-Ranking
   - Multimodales RAG
   - Evaluierungsmetriken

### 3.2 Verbesserungen bestehender Lektionen

| Lektion | Empfohlene Verbesserung |
|--------|------------------------|
| 06 – Textgenerierung | Beispiele für Streaming-Antworten hinzufügen |
| 07 – Chat-Anwendungen | Muster für den Gesprächsspeicher hinzufügen |
| 08 – Suchanwendungen | Vergleich von Vektordatenbanken hinzufügen |
| 09 – Bildgenerierung | Beispiele zur Bildbearbeitung/und Bildvariation hinzufügen |
| 11 – Funktionsaufrufe | Parallele Funktionsaufrufe hinzufügen |
| 15 – RAG | Vergleich von Chunking-Strategien hinzufügen |
| 17 – KI-Agenten | Orchestrierung mehrerer Agenten hinzufügen |

---

## 4. API-Modernisierung

### 4.1 Veraltete API-Muster (Migration abgeschlossen)

Alle Python- und TypeScript- **Chat-** Beispiele wurden von der Chat Completions API zur **Responses API migriert** (`client.responses.create(...)` → `response.output_text`).

| Altes Muster | Neues Muster | Status |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (Chat-) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Abgeschlossen |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Abgeschlossen |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript-) | `openai` Paket `client.responses.create()` → `response.output_text` | Abgeschlossen |
| `df.append()` (pandas) | `pd.concat()` | Abgeschlossen |

> **Hinweis:** Das Beta- `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) wurde am 26.08.2026 eingestellt. Die Beispiele für Microsoft Foundry Models verwenden jetzt das `openai` SDK mit dem Foundry- `/openai/v1/` Endpunkt: `client.responses.create()` für OpenAI-Modelle wie `gpt-5-mini`und `client.chat.completions.create()` für Nicht-OpenAI-Modelle (z. B. Llama) sowie die `temperature` Demos. `AzureOpenAI()` wird bewusst beibehalten, sofern es weiterhin gültig ist (Einbettungen und Bildgenerierung).

### 4.2 Neue API-Funktionen zur Demonstration

1. **Strukturierte Ausgaben** (OpenAI)
   - JSON-Modus
   - Funktionsaufrufe mit strikten Schemas

2. **Bildverarbeitungsfunktionen**
   - Bildanalyse mit GPT-4o (Vision)
   - Multimodale Prompts

3. **Integrierte Tools der Responses API** (ersetzt die ältere Assistants API)
   - Code-Interpreter
   - Dateisuche
   - Websuche und benutzerdefinierte Tools

---

## 5. Verbesserungen der Infrastruktur

### 5.1 CI-/CD-Verbesserungen

Implementiert in [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python-Linting/und -Formatierung (Ruff + Black) wird **durchgesetzt** für das gewartete `shared/` Hilfsmodul und wird **empfehlend** im übrigen Lehrplan ausgeführt, zusätzlich zu einem empfehlenden ESLint-Lauf für JavaScript/und TypeScript. Die beispielhafte Ausgangskonfiguration war:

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

### 5.2 Sicherheitsüberprüfung

Implementiert in [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): CodeQL-Analyse für Python und JavaScript/und TypeScript (bei Pushes, Pull Requests und nach einem wöchentlichen Zeitplan) sowie eine Abhängigkeitsprüfung bei Pull Requests. Die beispielhafte Ausgangskonfiguration war:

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

### 6.1 Verbesserungen des DevContainers

Implementiert in [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) und [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): Der Container enthält jetzt die Erweiterungen Pylance, den Black-Formatter, Ruff, ESLint, Prettier und Copilot, aktiviert die Formatierung beim Speichern gemäß der Black-/und Prettier-Konfiguration des Repositorys und installiert die Entwicklertools (`ruff`, `black`, `mypy`, `pytest`) damit der [Workflow zur Codequalität](../../../.github/workflows/code-quality.yml) lokal reproduziert werden kann. Das `mcr.microsoft.com/devcontainers/universal` Basisimage enthält bereits Python und Node, daher sind keine zusätzlichen Funktionen erforderlich. Die beispielhafte Ausgangskonfiguration war:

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

### 6.2 Interaktive Lernumgebung

Erwägen Sie, Folgendes hinzuzufügen:
- Jupyter-Notebooks mit vorausgefüllten API-Schlüsseln (über die Umgebung)
- Gradio-/und Streamlit-Demos für visuell Lernende
- Interaktive Quizze zur Wissensüberprüfung

---

## 7. Mehrsprachige Unterstützung

### 7.1 Aktuelle Sprachabdeckung

| Technologie | Abgedeckte Lektionen | Status |
|------------|-----------------|--------|
| Python | Alle | Vollständig |
| TypeScript | 06-09, 11 | Teilweise |
| JavaScript | 06-08, 11 | Teilweise |
| .NET-/C## | Einige | Teilweise |

### 7.2 Empfohlene Ergänzungen

1. **Go** – Wachsende Auswahl an KI-/und ML-Tools
2. **Rust** – Für leistungskritische Anwendungen
3. **Java/und Kotlin** – Für Unternehmensanwendungen

---

## 8. Leistungsoptimierungen

### 8.1 Optimierungen auf Codeebene

1. **Async-/Await-Muster**
   - Asynchrone Beispiele für die Stapelverarbeitung hinzufügen
   - Gleichzeitige API-Aufrufe veranschaulichen

2. **Caching-Strategien**
   - Beispiele für das Caching von Einbettungen hinzufügen
   - Muster für das Caching von Antworten veranschaulichen

3. **Tokenoptimierung**
   - Beispiele zur Verwendung von tiktoken hinzufügen
   - Techniken zur Prompt-Komprimierung veranschaulichen

### 8.2 Beispiele zur Kostenoptimierung

Beispiele hinzufügen, die Folgendes veranschaulichen:
- Modellauswahl anhand der Aufgabenkomplexität
- Prompt Engineering für effiziente Token-Nutzung
- Stapelverarbeitung für Massenoperationen

---

## 9. Barrierefreiheit und Internationalisierung

### 9.1 Aktueller Übersetzungsstatus

Alle Übersetzungen sind **vollständig** und werden automatisch vom [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)erstellt. Dieser erzeugt mehr als 50 Sprachversionen des Lehrplans und hält sie mit der englischen Quelle synchron. Übersetzte Inhalte befinden sich unter `translations/` und lokalisierte Bilder unter `translated_images/`; die vollständige Liste der verfügbaren Sprachen ist am Anfang der README des Repositorys veröffentlicht.

| Aspekt | Status |
|--------|--------|
| Übersetzungsabdeckung | Vollständig – mehr als 50 Sprachen, alle Lektionen |
| Übersetzungsmethode | Automatisiert mit [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Mit der englischen Quelle synchron gehalten | Ja – wird automatisch neu generiert |

### 9.2 Verbesserungen der Barrierefreiheit

1. Alternativtexte zu allen Bildern hinzufügen
2. Sicherstellen, dass Codebeispiele korrekt hervorgehoben werden
3. Transkripte für alle Videoinhalte hinzufügen
4. Sicherstellen, dass der Farbkontrast den WCAG-Richtlinien entspricht

---

## 10. Priorisierung der Umsetzung

### Phase 1: Sofort (Woche 1–2)
- [x] Kritische Sicherheitsprobleme beheben
- [x] Konfiguration zur Codequalität hinzufügen
- [x] Gemeinsame Hilfsfunktionen erstellen
- [x] Sicherheitsrichtlinien dokumentieren

### Phase 2: Kurzfristig (Woche 3–4)
- [x] Veraltete API-Muster aktualisieren (Chat Completions → Responses API, Python + TypeScript)
- [ ] Typannotationen zu allen Python-Dateien hinzufügen (bereits umgesetzt für das gewartete `shared/` Modul; Beispiele in den Lektionen bleiben einfach)
- [x] CI-/CD-Workflows zur Codequalität hinzufügen
- [x] Workflow zur Sicherheitsüberprüfung erstellen

### Phase 3: Mittelfristig (Monat 2–3)
- [ ] Neue Sicherheitslektion hinzufügen
- [ ] Lektion zur Produktionsbereitstellung hinzufügen
- [x] DevContainer-Konfiguration verbessern
- [ ] Interaktive Demos hinzufügen

### Phase 4: Langfristig (Ab Monat 4)
- [ ] Fortgeschrittene RAG-Lektion hinzufügen
- [ ] Sprachabdeckung erweitern
- [ ] Umfassende Testsuite hinzufügen
- [ ] Zertifizierungsprogramm erstellen

---

## Fazit

Diese Roadmap bietet einen strukturierten Ansatz zur Verbesserung des Lehrplans „Generative AI for Beginners“. Durch die Berücksichtigung von Sicherheitsaspekten, die Modernisierung von APIs und die Ergänzung von Lehrinhalten bereitet der Kurs Lernende besser auf die Entwicklung realer KI-Anwendungen vor.

Bei Fragen oder Beiträgen erstellen Sie bitte ein Issue im GitHub-Repository.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->