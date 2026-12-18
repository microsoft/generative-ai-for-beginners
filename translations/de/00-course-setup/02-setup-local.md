# Lokale Einrichtung 🖥️

**Verwenden Sie diese Anleitung, wenn Sie alles lieber auf Ihrem eigenen Laptop ausführen möchten.**   
Es gibt zwei Möglichkeiten: **(A) natives Python + virtuelle Umgebung** oder **(B) VS Code-Dev-Container mit Docker**.  
Wählen Sie die Variante, die Ihnen einfacher erscheint – beide führen zu denselben Lektionen.

## 1. Voraussetzungen

| Tool               | Version / Hinweise                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) empfohlen; mindestens Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) für die TypeScript-Beispiele in den Lektionen 6–9 und 11 |
| **Git**            | Neueste Version (wird mit Xcode installiert / Git für Windows / Linux-Paketmanager)                   |
| **VS Code**        | Optional, aber empfohlen <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Nur* für Option B. Kostenloser Download: <https://docs.docker.com/desktop/>                |

> 💡 **Tipp** – Überprüfen Sie die Tools in einem Terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Prüfen Sie bei den TypeScript-Beispielen `node --version` bevor Sie Abhängigkeiten installieren. Führen Sie in jedem Beispielverzeichnis `npm ci`, `npm run build`aus und `npm start`. Behalten Sie den mitgelieferten TypeScript-5-Compiler bei: Die Beispiele verwenden `ts-node`, wofür eine Compiler-API erforderlich ist, die TypeScript 7 nicht bietet.

Python 3.14 erhält vom Python-Projekt Fehlerbehebungen und Sicherheitsupdates. Python
3.12 und 3.13 erhalten weiterhin Sicherheitsupdates, werden aber nicht als Ausgangspunkt für eine neue Umgebung empfohlen. Prüfen Sie den
Status der Python-Versionen [bei der Wahl eines Interpreters.](https://devguide.python.org/versions/)
Wählen Sie zunächst die empfohlene Version, statt davon auszugehen, dass es für eine neuere Python-Version

Pakete für jede Lektion gibt. Insbesondere benötigt die in Lektion 20 verwendete FAISS-Bibliothek
einen Build für Ihre Python-Version und Ihr Betriebssystem.
2. Option A – Natives Python

## (am schnellsten) (am schnellsten)

### Schritt 1: Dieses Repository klonen

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Schritt 2: Virtuelle Umgebung erstellen und aktivieren

Führen Sie zuerst `python --version` aus, um zu prüfen, welchen Interpreter Ihr Terminal verwendet.
Wenn Sie eine vorhandene Umgebung aktualisieren, erstellen Sie eine neue mit der neueren
Python-Installation, statt die alte Umgebung zu kopieren. Eine virtuelle Umgebung
hält die Pakete dieses Kurses von denen anderer Projekte getrennt.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Die Eingabeaufforderung sollte jetzt mit (.venv)beginnen – das bedeutet, dass Sie sich in der Umgebung befinden.

### Schritt 3: Abhängigkeiten installieren

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Wenn eine Lektion eine eigene `requirements.txt`Datei hat, erstellen Sie dafür eine separate virtuelle Umgebung
und installieren Sie stattdessen diese Datei. So bleiben die SDK-Versionen zusammen;
Lektion 17 verwendet beispielsweise einen separat festgelegten Agent-Framework-Stack.

Überspringen Sie Abschnitt 3 zu [API-Schlüsseln](#3-add-your-api-keys)

## 2. Option B – VS Code-Dev-Container (Docker)

Wir haben dieses Repository und den Kurs mit einem [Entwicklungscontainer](https://containers.dev?WT.mc_id=academic-105485-koreyst) eingerichtet, der die .NET-, Node.js- und Java-Tools des Universal-Images enthält und Python 3.14.11 auswählt. Die Konfiguration befindet sich in `.devcontainer/devcontainer.json`. Wählen Sie beim Öffnen eines Notebooks den **Python (GenAI-Kurs)** Kernel aus.

>**Warum diese Option wählen?**
>Identische Umgebung wie in Codespaces; keine abweichenden Abhängigkeiten.

### Schritt 0: Zusätzliche Komponenten installieren

Prüfen Sie, ob Docker Desktop ```docker --version``` funktioniert.
VS Code-Erweiterung „Remote – Containers“ (ID: ms-vscode-remote.remote-containers).

### Schritt 1: Repository in VS Code öffnen

Datei ▸ Ordner öffnen… → generative-ai-for-beginners

VS Code erkennt .devcontainer/ und zeigt eine Aufforderung an.

### Schritt 2: Im Container erneut öffnen

Klicken Sie auf „Im Container erneut öffnen“. Der erste Build kann einige Minuten dauern, während Python und die Kurspakete installiert werden.
Wenn die Terminal-Eingabeaufforderung erscheint, befinden Sie sich im Container.

## 2. Option C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ist ein schlankes Installationsprogramm zum Installieren von [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python und einigen Paketen.
Conda selbst ist ein Paketmanager, mit dem sich verschiedene Python-Umgebungen einfach einrichten und wechseln lassen [**virtuelle Umgebungen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) und Pakete. Außerdem ist es praktisch, um Pakete zu installieren, die nicht verfügbar sind über `pip`.

### Schritt 0: Miniconda installieren

Folgen Sie der [Miniconda-Installationsanleitung](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) , um es einzurichten.

```bash
conda --version
```

### Schritt 1: Virtuelle Umgebung erstellen

Verwenden Sie die bereitgestellte `.devcontainer/environment.yml` Datei im Stammverzeichnis des Repositorys.

### Schritt 2: Umgebungsdatei befüllen

Die Datei wählt den neuesten verfügbaren Python-3.14-Patch in Condas `defaults`
Channel aus. Conda-Pakete können später als eine Python.org-Version verfügbar werden. Verwenden Sie Option A,
wenn Sie sofort genau den Python-3.14.11-Interpreter benötigen.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Schritt 3: Conda-Umgebung erstellen

Führen Sie die folgenden Befehle in Ihrem/Terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

aus. Informationen zur Fehlerbehebung finden Sie im [Handbuch zu Conda-Umgebungen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. Option D – Klassisches Jupyter / Jupyter Lab (im Browser)

> **Für wen ist das gedacht?**  
> Für alle, die die klassische Jupyter-Oberfläche mögen oder Notebooks ohne VS Code ausführen möchten.  

### Schritt 1: Sicherstellen, dass Jupyter installiert ist

Um Jupyter lokal zu starten, öffnen Sie das Terminal/, wechseln Sie in das Kursverzeichnis und führen Sie Folgendes aus:

```bash
jupyter notebook
```

oder

```bash
jupyterhub
```

Dadurch wird eine Jupyter-Instanz gestartet. Die URL für den Zugriff wird im Terminalfenster angezeigt.

Wenn Sie die URL aufrufen, sollten Sie die Kursübersicht sehen und zu jeder `*.ipynb` Datei navigieren können. Zum Beispiel: `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API-Schlüssel hinzufügen

Beim Entwickeln jeder Art von Anwendung ist es wichtig, Ihre API-Schlüssel sicher aufzubewahren. Wir empfehlen, API-Schlüssel nicht direkt in Ihrem Code zu speichern. Wenn Sie solche Angaben in einem öffentlichen Repository veröffentlichen, kann dies zu Sicherheitsproblemen und sogar zu unerwünschten Kosten führen, falls sie von einer böswilligen Person verwendet werden.
Hier finden Sie eine Schritt-für-Schritt-Anleitung zum Erstellen einer `.env` Datei für Python und zum Hinzufügen Ihrer Zugangsdaten für Microsoft Foundry Models:

> **Hinweis:** In dieser Anleitung wird [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [verwendet. In Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) werden dieselbe Python-Mindestversion und die Microsoft Entra ID-Authentifizierung statt Modell-API-Schlüsseln verwendet; folgen Sie der lokalen Einrichtung in der Lektion. Möchten Sie lieber vollständig offline arbeiten? Siehe [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Zum Projektverzeichnis wechseln**: Öffnen Sie Ihr Terminal oder Ihre Eingabeaufforderung und wechseln Sie in das Stammverzeichnis des Projekts, in dem Sie die `.env` Datei erstellen möchten.

   ```bash
   cd path/to/your/project
   ```

2. **Die `.env` Datei erstellen**: Erstellen Sie mit Ihrem bevorzugten Texteditor eine neue Datei mit dem Namen `.env`. Wenn Sie die Befehlszeile verwenden, können Sie `touch` (auf Unix-basierten Systemen) oder `echo` (unter Windows):

   verwenden:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Die `.env` Datei bearbeiten**: Öffnen Sie die `.env` Datei in einem Texteditor ((z. B. VS Code, Notepad++ oder einem anderen Editor)). Fügen Sie der Datei die folgenden Zeilen hinzu und ersetzen Sie die Platzhalter durch den Endpunkt Ihres Microsoft-Foundry-Projekts und Ihren API-Schlüssel:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Datei speichern**: Speichern Sie die Änderungen und schließen Sie den Texteditor.

5. **Installieren `python-dotenv`**: Falls Sie es noch nicht getan haben, müssen Sie das Paket `python-dotenv` installieren, um Umgebungsvariablen aus der `.env` Datei in Ihre Python-Anwendung zu laden. Sie können es wie folgt installieren: `pip`:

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

Das war's!! Sie haben erfolgreich eine `.env` Datei erstellt, Ihre Zugangsdaten für Microsoft Foundry Models hinzugefügt und in Ihre Python-Anwendung geladen.

🔐 Übernehmen Sie .env niemals in das Repository – die Datei ist bereits in .gitignore aufgeführt.
Die vollständigen Anleitungen der Anbieter finden Sie unter [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Wie geht es weiter?

| Ich möchte …          | Weiter zu …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lektion 1 starten      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Einen LLM-Anbieter einrichten | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Andere Lernende kennenlernen | [Unserem Discord beitreten](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Fehlerbehebung

| Symptom                                   | Lösung                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Fügen Sie Python zum PATH hinzu oder öffnen Sie das Terminal nach der Installation erneut            |
| `pip` Wheels können nicht erstellt werden (Windows)       | `pip install --upgrade pip setuptools wheel` und versuchen Sie es dann erneut.        |
| `ModuleNotFoundError: dotenv`             | Führen Sie `pip install -r requirements.txt` (aus, wenn die Umgebung nicht installiert wurde).   |
| Docker-Build schlägt fehl *Kein Speicherplatz mehr*        | Docker Desktop ▸ *Einstellungen* ▸ *Ressourcen* → erhöhen Sie die Festplattengröße. |
| VS Code fordert immer wieder zum erneuten Öffnen auf         | Möglicherweise sind beide Optionen aktiv; wählen Sie entweder eine (virtuelle Umgebung **oder einen** Container)|
| OpenAI 401- / und 429-Fehler                   | Prüfen Sie den `OPENAI_API_KEY` Wert und die / Anfragelimits.             |
| Conda findet die angeforderte Python-Version nicht    | Prüfen Sie, welche Versionen im ausgewählten Channel verfügbar sind, oder verwenden Sie Option A für die Python.org-Version. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->