# Erste Schritte mit diesem Kurs

Wir freuen uns sehr, dass du mit diesem Kurs beginnst, und sind gespannt, wozu dich generative KI inspirieren wird!

Damit du erfolgreich bist, findest du auf dieser Seite die Einrichtungsschritte, technischen Anforderungen und Hinweise, wo du bei Bedarf Hilfe erhältst.

## Einrichtungsschritte

Um mit diesem Kurs zu beginnen, musst du die folgenden Schritte ausführen.

### 1. Dieses Repo forken

[Forke das gesamte Repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) in dein eigenes GitHub-Konto, damit du den Code ändern und die Aufgaben lösen kannst. Du kannst dieses Repo auch [mit einem Stern markieren (🌟) und so leichter wiederfinden und verwandte Repos entdecken](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) .

### 2. Einen Codespace erstellen

Um Abhängigkeitsprobleme beim Ausführen des Codes zu vermeiden, empfehlen wir, diesen Kurs in einem [GitHub Codespace](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

In deinem Fork: **Code –> Codespaces –> Neu auf main**

![Dialog mit Schaltflächen zum Erstellen eines Codespace](../../../translated_images/de/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Ein Secret für OpenAI-Beispiele hinzufügen

1. ⚙️ Zahnradsymbol –> Befehlspalette –> Codespaces: Benutzer-Secrets verwalten –> Ein neues Secret hinzufügen.
2. Name OPENAI_API_KEY, füge deinen Schlüssel ein und klicke auf „Speichern“.

Für [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)überspringe diesen Schritt mit dem API-Schlüssel. Die Python- und .NET-Beispiele verwenden die Anmeldung mit Microsoft Entra ID und einem Foundry-Projekt. Folge der in der Lektion beschriebenen Einrichtung der Abhängigkeiten und Umgebung, einschließlich Python 3.12+ (3.14.11 empfohlen) oder dem .NET 8 SDK oder höher.

### 3. Wie geht es weiter?

| Ich möchte …          | Gehe zu …                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lektion 1 beginnen      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Offline arbeiten        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Einen LLM-Anbieter einrichten | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Andere Lernende kennenlernen | [Unserem Discord beitreten](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Fehlerbehebung


| Symptom                                   | Lösung                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Container-Build hängt > 10 Min.            | **Codespaces ➜ „Container neu erstellen”**                            |
| `python: command not found`               | Terminal wurde nicht verbunden; klicke auf **+** ➜ *bash*                    |
| `401 Unauthorized` von OpenAI            | Falscher / abgelaufen `OPENAI_API_KEY`                                |
| VS Code zeigt „Dev-Container wird eingebunden …“   | Aktualisiere den Browser-Tab – Codespaces verliert manchmal die Verbindung   |
| Notebook-Kernel fehlt                   | Notebook-Menü ➜ **Kernel ▸ Kernel auswählen ▸ Python 3**           |

   Unix-basierte Systeme:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bearbeite die `.env` Datei**: Öffne die `.env` Datei in einem Texteditor (z. B. VS Code, Notepad++ oder einem anderen Editor). Füge die folgenden Zeilen zur Datei hinzu und ersetze die Platzhalter durch deinen tatsächlichen Microsoft Foundry Models-Endpunkt und -Schlüssel (siehe [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) Anleitung zum Abrufen):

   > **Hinweis:** Verwende [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) für gehostete Modelle. [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) verwendet Microsoft Entra ID statt Modell-API-Schlüsseln; folge der in der Lektion beschriebenen Einrichtung.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Datei speichern**: Speichere die Änderungen und schließe den Texteditor.

5. **Installieren `python-dotenv`**: Falls du es noch nicht getan hast, musst du das `python-dotenv` Paket installieren, um Umgebungsvariablen aus der `.env` Datei in deine Python-Anwendung zu laden. Du kannst es installieren mit `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Umgebungsvariablen in deinem Python-Skript laden**: Verwende in deinem Python-Skript das `python-dotenv` Paket, um die Umgebungsvariablen aus der `.env` Datei zu laden:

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

Das war's! Du hast erfolgreich eine `.env` Datei erstellt, deine Microsoft Foundry Models-Anmeldedaten hinzugefügt und sie in deine Python-Anwendung geladen.

## Lokal auf deinem Computer ausführen

Um Python-Beispiele lokal auszuführen, [installiere Python 3.14.11](https://www.python.org/downloads/release/python-31411/) und folge der [Anleitung zur lokalen Einrichtung](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ist die Mindestversion für den Kurs. Lektion 17 hat eigene Abhängigkeiten; für die .NET-Alternative ist das .NET 8 SDK oder höher erforderlich.

Um das Repository anschließend zu verwenden, musst du es klonen:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Sobald du alles ausgecheckt hast, kannst du loslegen!

## Optionale Schritte

### Miniconda installieren

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ist ein leichtgewichtiges Installationsprogramm zur Installation von [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python sowie einigen Paketen.
Conda ist selbst ein Paketmanager, mit dem sich verschiedene Python-Umgebungen [**virtuelle Umgebungen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) und Pakete ganz einfach einrichten und wechseln lassen. Außerdem ist es praktisch, um Pakete zu installieren, die nicht über `pip`.

Du kannst der [Miniconda-Installationsanleitung](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) folgen, um es einzurichten.

Wenn Miniconda installiert ist, musst du das [Repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (klonen, falls du dies noch nicht getan hast)

Verwende die bereitgestellte `.devcontainer/environment.yml` Datei. Sie wählt die neueste verfügbare Python-Version
3.14-Patchversion im Conda- `defaults` Kanal aus:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-Veröffentlichungen können hinter Python.org zurückliegen. Um exakt Python 3.14.11 zu verwenden,
folge der nativen Python-Option in der [Anleitung zur lokalen Einrichtung](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Erstelle für eine Lektion mit einer eigenen Requirements-Datei eine separate Umgebung und
installiere diese Anforderungen, anstatt verschiedene SDK-Stacks zu vermischen.

Sobald dies erledigt ist, kannst du deine Conda-Umgebung erstellen, indem du die folgenden Befehle in deinem/Terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Sieh dir bei Problemen die Anleitung zu [Conda-Umgebungen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) an.

### Visual Studio Code mit der Python-Unterstützungserweiterung verwenden

Wir empfehlen für diesen Kurs die Verwendung des Editors [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) mit installierter [Python-Unterstützungserweiterung](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Dies ist jedoch lediglich eine Empfehlung und keine zwingende Voraussetzung

> **Hinweis**: Wenn du das Kurs-Repository in VS Code öffnest, kannst du das Projekt in einem Container einrichten. Das ist möglich dank des [speziellen `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) Verzeichnisses im Kurs-Repository. Mehr dazu später.

> **Hinweis**: Nachdem du das Verzeichnis geklont und in VS Code geöffnet hast, wird dir automatisch vorgeschlagen, eine Python-Unterstützungserweiterung zu installieren.

> **Hinweis**: Falls VS Code vorschlägt, das Repository erneut in einem Container zu öffnen, lehne die Anfrage ab, damit du die lokal installierte Python-Version verwenden kannst.

### Jupyter im Browser verwenden

Du kannst auch mit dem Projekt in der [Jupyter-Umgebung](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkt in deinem Browser arbeiten. Sowohl das klassische Jupyter als auch [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) bieten eine angenehme Entwicklungsumgebung mit Funktionen wie Autovervollständigung, Codehervorhebung usw.

Um Jupyter lokal zu starten, öffne das Terminal/bzw. die Befehlszeile, wechsle in das Kursverzeichnis und führe folgenden Befehl aus:

```bash
jupyter notebook
```

oder

```bash
jupyterhub
```

Dadurch wird eine Jupyter-Instanz gestartet und die URL für den Zugriff darauf wird im Befehlszeilenfenster angezeigt.

Wenn du die URL aufrufst, solltest du die Kursübersicht sehen und zu jeder `*.ipynb` Datei navigieren können. Zum Beispiel: `08-building-search-applications/python/oai-solution.ipynb`.

### In einem Container ausführen

Eine Alternative dazu, alles auf deinem Computer oder in einem Codespace einzurichten, ist die Verwendung eines [Containers](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Der spezielle `.devcontainer` Ordner im Kurs-Repository ermöglicht es VS Code, das Projekt in einem Container einzurichten. Außerhalb von Codespaces muss dafür Docker installiert werden. Ehrlich gesagt ist damit ein gewisser Aufwand verbunden, daher empfehlen wir diese Option nur Personen mit Erfahrung im Umgang mit Containern.

Eine der besten Möglichkeiten, deine API-Schlüssel bei der Verwendung von GitHub Codespaces zu schützen, ist die Nutzung von Codespace-Secrets. Folge der [Anleitung zur Verwaltung von Codespaces-Secrets](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) , um mehr darüber zu erfahren.


## Lektionen und technische Anforderungen

Der Kurs umfasst „Learn“-Lektionen, in denen Konzepte der generativen KI erklärt werden, sowie „Build“-Lektionen mit praktischen Codebeispielen, soweit möglich sowohl in **Python** als auch in **TypeScript** .

Für die Programmierlektionen verwenden wir Azure OpenAI in Microsoft Foundry. Du benötigst ein Azure-Abonnement und einen API-Schlüssel. Der Zugriff ist offen – ein Antrag ist nicht erforderlich –, du kannst also [eine Microsoft Foundry-Ressource erstellen und ein Modell bereitstellen](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) und so deinen Endpunkt und Schlüssel erhalten.

Jede Programmierlektion enthält außerdem eine `README.md` Datei, in der du den Code und die Ausgaben ansehen kannst, ohne etwas auszuführen.

## Azure OpenAI Service zum ersten Mal verwenden

Wenn du zum ersten Mal mit dem Azure OpenAI Service arbeitest, folge bitte dieser Anleitung, um zu erfahren, wie du [eine Azure OpenAI Service-Ressource erstellst und bereitstellst.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI-API zum ersten Mal verwenden

Wenn du zum ersten Mal mit der OpenAI-API arbeitest, folge bitte der Anleitung, um zu erfahren, wie du [die Schnittstelle erstellst und verwendest.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Andere Lernende kennenlernen

Wir haben Kanäle auf unserem offiziellen [AI Community Discord-Server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) eingerichtet, um andere Lernende kennenzulernen. So kannst du dich hervorragend mit Unternehmern, Entwicklern, Studierenden und allen anderen vernetzen, die ihre Kenntnisse im Bereich generative KI erweitern möchten.

[![Dem Discord-Kanal beitreten](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Auch das Projektteam ist auf diesem Discord-Server und unterstützt dort Lernende.

## Mitwirken

Dieser Kurs ist ein Open-Source-Projekt. Wenn dir Verbesserungsmöglichkeiten oder Probleme auffallen, erstelle bitte einen [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) oder melde ein [GitHub-Issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Das Projektteam wird alle Beiträge verfolgen. Beiträge zu Open Source sind eine hervorragende Möglichkeit, deine Karriere im Bereich generative KI aufzubauen.

Für die meisten Beiträge musst du einer Contributor License Agreement zustimmen (CLA) und darin erklären, dass du berechtigt bist, uns die Rechte zur Nutzung deines Beitrags einzuräumen, und dies tatsächlich tust. Einzelheiten findest du auf der Website [CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Wichtig: Verwende beim Übersetzen von Texten in diesem Repository bitte keine maschinelle Übersetzung. Wir überprüfen die Übersetzungen gemeinsam mit der Community. Melde dich daher bitte nur für Übersetzungen in Sprachen, die du sicher beherrschst.

Wenn du einen Pull Request einreichst, prüft ein CLA-Bot automatisch, ob du eine CLA abgeben musst, und kennzeichnet den PR entsprechend (z. B. mit einem Label oder Kommentar). Folge einfach den Anweisungen des Bots. Dies musst du nur einmal für alle Repositories erledigen, die unsere CLA verwenden.

Dieses Projekt hat den [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)übernommen. Weitere Informationen findest du in den FAQ zum Code of Conduct. Bei Fragen kannst du dich an [opencode per E-Mail kontaktieren](mailto:opencode@microsoft.com) oder zusätzliche Fragen und Kommentare senden.

## Los geht's

Nachdem du die erforderlichen Schritte für diesen Kurs abgeschlossen hast, legen wir jetzt los mit einer [Einführung in generative KI und LLMs.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->