# Erste Schritte mit diesem Kurs

Wir freuen uns sehr, dass du mit diesem Kurs beginnst und sehen kannst, wozu dich Generative AI inspiriert!

Damit du erfolgreich bist, werden auf dieser Seite die Einrichtungsschritte, technischen Anforderungen und Anlaufstellen für Hilfe beschrieben.

## Einrichtungsschritte

Um mit diesem Kurs zu beginnen, musst du die folgenden Schritte ausführen.

Wähle zuerst aus, wo dein **Modell** ausgeführt wird. Python auf deinem Laptop auszuführen bedeutet nicht
automatisch, dass eine Lektion offline funktioniert: Cloud-Beispiele senden weiterhin Anfragen an
den konfigurierten Anbieter. Lies den [Leitfaden zu Anbietern und Lebenszyklus](./03-providers.md?WT.mc_id=academic-105485-koreyst)
bevor du ein Modell auswählst oder für eine Bereitstellung bezahlst.

| Dein Ziel | Erster Schritt |
| --- | --- |
| Microsoft Foundry-Cloudmodelle verwenden | Folge der Anleitung zur [Einrichtung des Cloudanbieters](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Für jedes Modell sind eine Bereitstellung, eine zulässige Authentifizierungsmethode und eine Prüfung des Lebenszyklus erforderlich. |
| Eine Foundry-Ressource verwenden, bei der API-Schlüssel deaktiviert sind | Verwende das [schlüssellose Python-Beispiel aus Lektion 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) oder die eigene Einrichtung von Lektion 17. Andere Beispiele, die Schlüssel verwenden, müssen angepasst werden; eine CLI-Anmeldung allein ändert nichts an ihrer Authentifizierung. |
| Ein heruntergeladenes Modell auf deinem eigenen Gerät untersuchen | Folge der Anleitung zur [Textdiagnose von Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Sie ist eine optionale Vorschauprüfung und kein Ersatz für die Cloud-Labs, der für sechs Monate freigegeben ist. Führe sie nativ und außerhalb von Codespaces aus. |

### 1. Dieses Repository forken

[Forke das gesamte Repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) in dein eigenes GitHub-Konto, damit du den Code ändern und die Aufgaben lösen kannst. Du kannst diesem Repository auch einen [Stern geben (🌟) geben](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) , damit du es und verwandte Repositories leichter findest.

### 2. Einen Codespace erstellen

Um Abhängigkeitsprobleme beim Ausführen des Codes zu vermeiden, empfehlen wir, diesen Kurs in [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Erstelle in deinem Fork: **Code –> Codespaces –> Neu auf main**

![Dialogfeld mit Schaltflächen zum Erstellen eines Codespace](../../../translated_images/de/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Ein Geheimnis für OpenAI-Beispiele hinzufügen

1. ⚙️ Zahnradsymbol –> Befehlspalette –> Codespaces: Benutzergeheimnis verwalten –> Ein neues Geheimnis hinzufügen.
2. Name OPENAI_API_KEY, füge deinen Schlüssel ein und klicke auf „Save“.

Für [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)kannst du diesen Schritt mit dem API-Schlüssel überspringen. Die Python- und .NET-Beispiele verwenden für die Anmeldung eine Microsoft Entra ID mit einem Foundry-Projekt. Folge den eigenen Anweisungen der Lektion zur Einrichtung von Abhängigkeiten und Umgebung, einschließlich Python 3.12 oder höher (Empfohlen wird 3.14.11) oder dem .NET 8 SDK oder höher.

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
| Containererstellung hängt > 10 Min.            | **Codespaces ➜ „Container neu erstellen“”**                            |
| `python: command not found`               | Terminal wurde nicht verbunden; klicke auf **+** ➜ *bash*                    |
| `401 Unauthorized` von OpenAI            | Falsch / abgelaufen `OPENAI_API_KEY`                                |
| VS Code zeigt „Dev-Container wird eingebunden …“ an   | Aktualisiere den Browser-Tab – Codespaces verliert manchmal die Verbindung   |
| Notebook-Kernel fehlt                   | Notebook-Menü ➜ **Kernel ▸ Kernel auswählen ▸ Python 3**           |

   Unix-basierte Systeme:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Bearbeite die `.env` Datei**: Öffne die `.env` Datei in einem Texteditor (z. B. VS Code, Notepad++ oder einem anderen Editor). Füge die folgenden Zeilen zur Datei hinzu und ersetze die Platzhalter durch deinen tatsächlichen Microsoft Foundry Models-Endpunkt und -Schlüssel (siehe [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) Informationen dazu, wie du diese erhältst):

   > **Hinweis:** Verwende [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) für gehostete Modelle. [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) verwendet Microsoft Entra ID statt Modell-API-Schlüsseln. Folge den lokalen Einrichtungsanweisungen der Lektion.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Datei speichern**: Speichere die Änderungen und schließe den Texteditor.

5. **Installieren `python-dotenv`**: Falls du es noch nicht getan hast, musst du das `python-dotenv` Paket installieren, um Umgebungsvariablen aus der `.env` Datei in deine Python-Anwendung zu laden. Du kannst es mit folgendem Befehl installieren: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Umgebungsvariablen im Python-Skript laden**: Verwende in deinem Python-Skript das `python-dotenv` Paket, um die Umgebungsvariablen aus der `.env` Datei zu laden:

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

Das war’s! Du hast erfolgreich eine `.env` Datei erstellt, deine Microsoft Foundry Models-Anmeldedaten hinzugefügt und sie in deine Python-Anwendung geladen.

## So führst du den Kurs lokal auf deinem Computer aus

Um Python-Beispiele lokal auszuführen, [installiere Python 3.14.11](https://www.python.org/downloads/release/python-31411/) und folge der [Anleitung zur lokalen Einrichtung](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ist die Mindestversion für den Kurs. Lektion 17 hat eigene Abhängigkeiten; die .NET-Alternative erfordert das .NET 8 SDK oder höher.

Um anschließend das Repository zu verwenden, musst du es klonen:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Sobald alles ausgecheckt ist, kannst du loslegen!

## Optionale Schritte

### Miniconda installieren

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ist ein schlankes Installationsprogramm zur Installation von [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python sowie einigen Paketen.
Conda ist selbst ein Paketmanager, mit dem sich verschiedene Python- [**virtuelle Umgebungen**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) und Pakete ganz einfach einrichten und wechseln lassen. Außerdem ist es praktisch, um Pakete zu installieren, die nicht über `pip`.

verfügbar sind. Du kannst der [Miniconda-Installationsanleitung](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) folgen, um es einzurichten.

Nachdem du Miniconda installiert hast, musst du das [Repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (klonen, falls du das noch nicht getan hast.)

Verwende die bereitgestellte `.devcontainer/environment.yml` Datei. Sie wählt die neueste in Condas
Kanal verfügbare Python-Version `defaults` 3.14 aus:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-Versionen erscheinen möglicherweise später als auf Python.org. Wenn du genau die Version Python 3.14.11 verwenden möchtest,
folge der nativen Python-Option in der [Anleitung zur lokalen Einrichtung](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Erstelle für eine Lektion mit einer eigenen Anforderungsdatei eine separate Umgebung und
installiere diese Abhängigkeiten, statt SDK-Stacks miteinander zu vermischen.

Damit kannst du deine Conda-Umgebung erstellen, indem du die folgenden Befehle in deinem/Terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ausführst. Lies die Anleitung zu [Conda-Umgebungen](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) , falls Probleme auftreten.

### Visual Studio Code mit der Python-Unterstützungserweiterung verwenden

Wir empfehlen, für diesen Kurs den Editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) mit installierter [Python-Unterstützungserweiterung](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) zu verwenden. Dies ist jedoch lediglich eine Empfehlung und keine zwingende Voraussetzung.

> **Hinweis**: Wenn du das Kurs-Repository in VS Code öffnest, kannst du das Projekt in einem Container einrichten. Das liegt am [speziellen `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) Verzeichnis im Kurs-Repository. Dazu später mehr.

> **Hinweis**: Nachdem du das Verzeichnis geklont und in VS Code geöffnet hast, wird dir automatisch vorgeschlagen, eine Python-Unterstützungserweiterung zu installieren.

> **Hinweis**: Wenn VS Code vorschlägt, das Repository erneut in einem Container zu öffnen, lehne diese Aufforderung ab, damit du die lokal installierte Python-Version verwenden kannst.

### Jupyter im Browser verwenden

Du kannst auch mit dem Projekt arbeiten, indem du die [Jupyter-Umgebung](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkt in deinem Browser verwendest. Sowohl das klassische Jupyter als auch [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) bieten eine angenehme Entwicklungsumgebung mit Funktionen wie Autovervollständigung, Codehervorhebung usw.

Um Jupyter lokal zu starten, öffne das Terminal/bzw. die Befehlszeile, navigiere zum Kursverzeichnis und führe Folgendes aus:

```bash
jupyter notebook
```

oder

```bash
jupyterhub
```

Dadurch wird eine Jupyter-Instanz gestartet und die URL für den Zugriff wird im Befehlszeilenfenster angezeigt.

Wenn du die URL aufrufst, solltest du die Kursübersicht sehen und zu jeder `*.ipynb` Datei navigieren können. Zum Beispiel: `08-building-search-applications/python/oai-solution.ipynb`.

### In einem Container ausführen

Eine Alternative dazu, alles auf deinem Computer oder in Codespace einzurichten, ist die Verwendung eines [Containers](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Der spezielle `.devcontainer` Ordner im Kurs-Repository ermöglicht es VS Code, das Projekt in einem Container einzurichten. Außerhalb von Codespaces musst du dafür Docker installieren. Das ist, ehrlich gesagt, mit etwas Aufwand verbunden. Daher empfehlen wir diese Option nur, wenn du Erfahrung mit Containern hast.

Eine der besten Möglichkeiten, deine API-Schlüssel bei der Verwendung von GitHub Codespaces sicher aufzubewahren, ist die Nutzung von Codespace-Secrets. Weitere Informationen findest du in der Anleitung zur [Verwaltung von Codespaces-Secrets](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lektionen und technische Anforderungen

Der Kurs umfasst „Learn“-Lektionen, die Konzepte der Generative AI erklären, und „Build“-Lektionen mit praktischen Codebeispielen in **Python** und **TypeScript** , sofern möglich.

In vielen Programmierlektionen wird Azure OpenAI in Microsoft Foundry verwendet. Du benötigst ein Azure-
Abonnement, eine geeignete Modellbereitstellung und die von diesem Beispiel unterstützte Authentifizierungsmethode. Der Zugriff auf Modelle, die Region, Kontingente und der Lebenszyklus können variieren. Folge der Anleitung zur
Einrichtung des Anbieters
[statt](./03-providers.md?WT.mc_id=academic-105485-koreyst) davon auszugehen, dass jede Ressource API-Schlüssel zulässt oder jedes Katalogmodell bereitgestellt werden kann.
Jede Programmierlektion enthält außerdem eine

Datei, in der du den Code und die Ausgaben ansehen kannst, ohne etwas auszuführen. `README.md` Azure OpenAI Service zum ersten Mal verwenden

## Wenn du Azure OpenAI Service zum ersten Mal verwendest, folge bitte dieser Anleitung, um eine Azure OpenAI Service-Ressource zu

erstellen und bereitzustellen. [OpenAI API zum ersten Mal verwenden](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Wenn du die OpenAI API zum ersten Mal verwendest, folge der Anleitung, um die Schnittstelle zu

erstellen und zu verwenden. [Andere Lernende kennenlernen](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Wir haben Kanäle auf unserem offiziellen

AI Community Discord-Server [eingerichtet, um andere Lernende kennenzulernen. Dies ist eine großartige Möglichkeit, sich mit gleichgesinnten Unternehmern, Entwicklern, Studierenden und allen zu vernetzen, die sich im Bereich Generative AI weiterentwickeln möchten.](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) Dem Discord-Kanal beitreten

[![Das Projektteam ist ebenfalls auf diesem Discord-Server vertreten und hilft Lernenden gerne weiter.](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Mitwirken

## Dieser Kurs ist ein Open-Source-Projekt. Wenn dir Verbesserungsmöglichkeiten oder Probleme auffallen, erstelle bitte einen

Pull Request [oder melde ein](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) GitHub-Issue [. Das Projektteam wird alle Beiträge verfolgen. Beiträge zu Open Source sind eine hervorragende Möglichkeit, deine Karriere im Bereich Generative AI aufzubauen.](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Für die meisten Beiträge musst du einer Contributor License Agreement zustimmen

CLA (, in der du erklärst, dass du berechtigt bist und uns tatsächlich die Rechte zur Nutzung deines Beitrags einräumst. Weitere Informationen findest du auf der) Website zur CLA (Contributor License Agreement) [.](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Wichtig: Wenn du Texte in diesem Repository übersetzt, verwende bitte keine maschinelle Übersetzung. Wir werden die Übersetzungen von der Community überprüfen lassen. Bitte übernimm daher nur Übersetzungen in Sprachen, die du sicher beherrschst.

Wenn du einen Pull Request einreichst, stellt ein CLA-Bot automatisch fest, ob du eine CLA bereitstellen musst, und versieht den PR entsprechend mit Hinweisen (z. B. einem Label oder Kommentar). Folge einfach den Anweisungen des Bots. Dies musst du nur einmal für alle Repositories tun, die unsere CLA verwenden.

Dieses Projekt hat den [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)übernommen. Weitere Informationen findest du in den FAQ zum Verhaltenskodex oder erhältst du über [E-Mail an opencode](mailto:opencode@microsoft.com) . Bei weiteren Fragen oder Anmerkungen kannst du dich gerne melden.

## Jetzt geht’s los

Nachdem du die erforderlichen Schritte zum Abschluss dieses Kurses erledigt hast, beginnen wir mit einer [Einführung in generative KI und LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->