# Lokale Einrichtung 🖥️

**Verwenden Sie diese Anleitung, wenn Sie alles lieber auf Ihrem eigenen Laptop ausführen möchten.**   
Sie haben zwei Möglichkeiten: **(A) natives Python + virtuelle Umgebung** oder **(B) VS Code-Entwicklungscontainer mit Docker**.  
Wählen Sie die für Sie einfachere Variante – beide führen zu denselben Lektionen.

**Lokaler Code und lokale Inferenz sind unterschiedlich.** Mit den folgenden Optionen installieren Sie die Kurs-
werkzeuge auf Ihrem Rechner; Cloud-Beispiele erfordern weiterhin den jeweiligen Anbieter. Für geräteinterne
Inferenz verwenden Sie die native Umgebung und die [Foundry Local-Diagnose](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces können nicht auf die Loopback-Adresse Ihres Laptops zugreifen, und ein Container
`localhost` bezieht sich auf diesen Container, nicht auf den Hostcomputer.

## 1. Voraussetzungen

| Werkzeug               | Version / Hinweise                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) empfohlen; mindestens Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) für die TypeScript-Beispiele in den Lektionen 6–9 und 11 |
| **Git**            | Neueste Version (wird mit Xcode geliefert / Git für Windows / Linux-Paketmanager)                   |
| **VS Code**        | Optional, aber empfohlen <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Nur* für Option B. Kostenlose Installation: <https://docs.docker.com/desktop/>                |

> 💡 **Tipp** – Überprüfen Sie die Werkzeuge in einem Terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Prüfen Sie für die TypeScript-Beispiele `node --version` bevor Sie Abhängigkeiten installieren. Führen Sie in jedem Beispielverzeichnis `npm ci`, `npm run build`aus und `npm start`. Behalten Sie den mitgelieferten TypeScript-5-Compiler bei: Die Beispiele verwenden `ts-node`, wofür eine Compiler-API erforderlich ist, die TypeScript 7 nicht bereitstellt.

Python 3.14 erhält Fehlerbehebungen und Sicherheitsupdates vom Python-Projekt. Python
3.12 und 3.13 erhalten weiterhin Sicherheitsupdates, werden jedoch nicht als Ausgangspunkt für eine neue Umgebung empfohlen. Prüfen Sie den
Status der Python-Versionen [bei der Auswahl eines Interpreters.](https://devguide.python.org/versions/)
Beginnen Sie mit der empfohlenen Version, statt davon auszugehen, dass für eine neuere Python-Version

Pakete für jede Lektion verfügbar sind. Insbesondere benötigt die in Lektion 20 verwendete FAISS-Bibliothek
einen Build für Ihre Python-Version und Ihr Betriebssystem.
Beginnen Sie mit der empfohlenen Version, statt davon auszugehen, dass eine neuere Python-Version

## 2. Option A – Natives Python (am schnellsten)

### Schritt 1 Repository klonen

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Schritt 2 Virtuelle Umgebung erstellen und aktivieren

Führen Sie zunächst `python --version` aus, um zu prüfen, welchen Interpreter Ihr Terminal verwendet.
Wenn Sie eine vorhandene Umgebung aktualisieren, erstellen Sie mit der neueren
Python-Installation eine neue Umgebung, statt die alte zu kopieren. Eine virtuelle Umgebung
hält die Pakete dieses Kurses von denen anderer Projekte getrennt.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Die Eingabeaufforderung sollte jetzt mit (.venv)beginnen – das bedeutet, dass Sie sich in der virtuellen Umgebung befinden.

### Schritt 3 Abhängigkeiten installieren

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Wenn eine Lektion eine eigene `requirements.txt`Datei hat, erstellen Sie eine separate virtuelle Umgebung
für diese Lektion und installieren Sie stattdessen diese Datei. So bleiben die SDK-Versionen zusammen;
Lektion 17 verwendet zum Beispiel einen separat festgelegten Agent-Framework-Stack.

Fahren Sie mit Abschnitt 3 zu [API-Schlüsseln](#3-add-your-api-keys)

## 2. Option B – VS Code-Entwicklungscontainer (Docker)

Wir haben dieses Repository und den Kurs mit einem [Entwicklungscontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) eingerichtet, der die .NET-, Node.js- und Java-Werkzeuge des Universal-Images enthält und Python 3.14.11 auswählt. Die Konfiguration befindet sich in `.devcontainer/devcontainer.json`. Wählen Sie beim Öffnen eines Notebooks den **Python- (GenAI-Kurs-)** Kernel aus.

>**Warum diese Option wählen?**
>Identische Umgebung wie in Codespaces; keine Abweichungen bei Abhängigkeiten.

### Schritt 0 Zusätzliche Komponenten installieren

Docker Desktop – bestätigen Sie, dass ```docker --version``` funktioniert.
VS Code-Erweiterung „Remote – Containers“ (ID: ms-vscode-remote.remote-containers).

### Schritt 1 Repository in VS Code öffnen

Datei ▸ Ordner öffnen… → generative-ai-for-beginners

VS Code erkennt .devcontainer/ und zeigt eine Eingabeaufforderung an.

### Schritt 2 Im Container erneut öffnen

Klicken Sie auf „Im Container erneut öffnen“. Der erste Build kann einige Minuten dauern, während Python und die Kurspakete installiert werden.
Wenn die Terminal-Eingabeaufforderung erscheint, befinden Sie sich im Container.

## 2. Option C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ist ein schlankes Installationsprogramm zum Installieren von [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python und einigen Paketen.
Conda selbst ist ein Paketmanager, mit dem sich verschiedene Python- [**virtuelle Umgebungen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) und Pakete ganz einfach einrichten und wechseln lassen. Außerdem ist es praktisch, um Pakete zu installieren, die nicht über `pip`.

### Schritt 0 Miniconda installieren

Folgen Sie der [Miniconda-Installationsanleitung](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) für die Einrichtung.

```bash
conda --version
```

### Schritt 1 Virtuelle Umgebung erstellen

Verwenden Sie die bereitgestellte `.devcontainer/environment.yml` Datei aus dem Stammverzeichnis des Repositorys.

### Schritt 2 Umgebungsdatei ergänzen

Die Datei wählt den neuesten verfügbaren Python-3.14-Patch aus dem Conda- `defaults`
Channel aus. Conda-Pakete können später als eine Python.org-Version verfügbar werden. Verwenden Sie Option A,
wenn Sie sofort genau den Python-Interpreter 3.14.11 benötigen.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Schritt 3 Conda-Umgebung erstellen

Führen Sie die folgenden Befehle in Ihrem/Terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

aus. Bei Problemen hilft Ihnen der Leitfaden zu [Conda-Umgebungen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. Option D – Klassisches Jupyter / Jupyter Lab (in Ihrem Browser)

> **Für wen ist diese Option gedacht?**  
> Für alle, die die klassische Jupyter-Oberfläche mögen oder Notebooks ohne VS Code ausführen möchten.  

### Schritt 1 Sicherstellen, dass Jupyter installiert ist

Um Jupyter lokal zu starten, öffnen Sie das Terminal/bzw. die Befehlszeile, wechseln Sie in das Kursverzeichnis und führen Sie Folgendes aus:

```bash
jupyter notebook
```

oder

```bash
jupyterhub
```

Dadurch wird eine Jupyter-Instanz gestartet. Die URL für den Zugriff wird im Befehlszeilenfenster angezeigt.

Wenn Sie die URL öffnen, sollten Sie die Kursübersicht sehen und zu jeder `*.ipynb` Datei navigieren können. Zum Beispiel `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API-Schlüssel hinzufügen

Beim Entwickeln jeder Art von Anwendung ist es wichtig, Ihre API-Schlüssel sicher aufzubewahren. Wir empfehlen, API-Schlüssel nicht direkt im Code zu speichern. Werden diese Angaben in ein öffentliches Repository übertragen, kann dies zu Sicherheitsproblemen und sogar zu unerwünschten Kosten führen, wenn sie von einer böswilligen Person verwendet werden.
Hier finden Sie eine Schritt-für-Schritt-Anleitung zum Erstellen einer `.env` Datei für Python und zum Hinzufügen Ihrer Anmeldedaten für Microsoft Foundry Models:

> **Hinweis:** In diesem Abschnitt werden die Beispiele für [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) konfiguriert, die API-Schlüssel verwenden. Wenn Ihre Ressource API-Schlüssel deaktiviert, aktivieren Sie sie nicht nur für diesen Kurs: Verwenden Sie stattdessen die [schlüssellose Einrichtung in Lektion 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) oder [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Für Foundry Local ist kein Cloud-Schlüssel erforderlich, aber für den anfänglichen Download des Modell-/Runtimes ist eine Netzwerkverbindung erforderlich; außerdem ist der Supportzeitraum der Vorschau noch nicht bestätigt.

1. **Zum Projektverzeichnis navigieren**: Öffnen Sie Ihr Terminal oder die Eingabeaufforderung und navigieren Sie zum Stammverzeichnis Ihres Projekts, in dem Sie die `.env` Datei erstellen möchten.

   ```bash
   cd path/to/your/project
   ```

2. **Erstellen Sie die `.env` Datei**: Erstellen Sie mit Ihrem bevorzugten Texteditor eine neue Datei mit dem Namen `.env`. Wenn Sie die Befehlszeile verwenden, können Sie `touch` (auf Unix-basierten Systemen) oder `echo` (unter Windows):

   verwenden:

   ```bash
   touch .env
   ```

   Unix-basierte Systeme:

   ```cmd
   echo . > .env
   ```

3. **Bearbeiten Sie die `.env` Datei**: Öffnen Sie die `.env` Datei in einem Texteditor (z. B. VS Code, Notepad++ oder einem anderen Editor). Fügen Sie der Datei die folgenden Zeilen hinzu und ersetzen Sie die Platzhalter durch den tatsächlichen Microsoft Foundry-Projektendpunkt und API-Schlüssel:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Datei speichern**: Speichern Sie die Änderungen und schließen Sie den Texteditor.

5. **Installieren `python-dotenv`**: Falls noch nicht geschehen, müssen Sie das `python-dotenv` Paket installieren, um Umgebungsvariablen aus der `.env` Datei in Ihre Python-Anwendung zu laden. Sie können es mit folgendem Befehl installieren: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Umgebungsvariablen in Ihrem Python-Skript laden**: Verwenden Sie in Ihrem Python-Skript das `python-dotenv` Paket, um die Umgebungsvariablen aus der `.env` Datei zu laden:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Das war’s!! Sie haben erfolgreich eine `.env` Datei erstellt, Ihre Anmeldedaten für Microsoft Foundry Models hinzugefügt und sie in Ihre Python-Anwendung geladen.

🔐 Übertragen Sie .env niemals in ein Repository – die Datei ist bereits in .gitignore aufgeführt.
Ausführliche Anleitungen der Anbieter finden Sie unter [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Wie geht es weiter?

| Ich möchte …          | Weiter zu …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lektion 1 beginnen      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Einen LLM-Anbieter einrichten | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Andere Lernende kennenlernen | [Unserem Discord beitreten](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Fehlerbehebung

| Symptom                                   | Lösung                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Fügen Sie Python zu PATH hinzu oder öffnen Sie das Terminal nach der Installation erneut            |
| `pip` Wheels können nicht erstellt werden (Windows)       | `pip install --upgrade pip setuptools wheel` und versuchen Sie es erneut.        |
| `ModuleNotFoundError: dotenv`             | Führen Sie `pip install -r requirements.txt` (aus, wenn die Umgebung nicht installiert wurde).   |
| Docker-Build schlägt fehl *Kein Speicherplatz mehr*        | Docker Desktop ▸ *Einstellungen* ▸ *Ressourcen* → erhöhen Sie die Speichergröße. |
| VS Code fordert immer wieder zum erneuten Öffnen auf         | Möglicherweise sind beide Optionen aktiv; wählen Sie entweder (virtuelle Umgebung **oder** Container)|
| OpenAI-Fehler 401 / 429-Fehler                   | Prüfen Sie den `OPENAI_API_KEY` Wert / und die Anforderungsratenbegrenzungen.             |
| Conda findet die angeforderte Python-Version nicht    | Prüfen Sie die verfügbaren Versionen im ausgewählten Channel oder verwenden Sie Option A für die Python.org-Version. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->