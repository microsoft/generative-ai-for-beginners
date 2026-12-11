# Transkriptionsdaten vorbereiten

Die Skripte zur Vorbereitung der Transkriptionsdaten laden YouTube-Videotranskripte herunter und bereiten sie für die Verwendung mit dem Beispiel „Semantische Suche mit OpenAI-Embeddings und -Funktionen“ vor.

Die Skripte zur Vorbereitung der Transkriptionsdaten wurden mit den neuesten Versionen von Windows 11, macOS Ventura und Ubuntu 22.04 (und höher getestet).

## Erforderliche Azure OpenAI Service-Ressourcen erstellen

> [!IMPORTANT]
> Wir empfehlen, die Azure CLI auf die neueste Version zu aktualisieren, um die Kompatibilität mit OpenAI sicherzustellen.
> Weitere Informationen finden Sie in der [Dokumentation](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Eine Ressourcengruppe erstellen

> [!NOTE]
> Für diese Anleitung verwenden wir die Ressourcengruppe „semantic-video-search“ in East US.
> Sie können den Namen der Ressourcengruppe ändern. Wenn Sie jedoch den Standort der Ressourcen ändern, 
> prüfen Sie die [Tabelle zur Modellverfügbarkeit](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Eine Azure OpenAI Service-Ressource erstellen.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Endpunkt und Schlüssel für die Verwendung in dieser Anwendung abrufen

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Stellen Sie die folgenden Modelle bereit:
   - `text-embedding-3-small` Version `1`, mit dem Namen `text-embedding-3-small`
   - `gpt-5-mini` mit dem Namen `gpt-5-mini`

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## Erforderliche Software

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) oder höher

## Umgebungsvariablen

Die folgenden Umgebungsvariablen sind erforderlich, um die Skripte zur Vorbereitung der YouTube-Transkriptionsdaten auszuführen.

### Unter Windows

Es wird empfohlen, die Variablen zu Ihren `user` Umgebungsvariablen hinzuzufügen.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` für [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Unter Linux und macOS

Es wird empfohlen, die folgenden Export-Anweisungen zu Ihrer `~/.bashrc` oder `~/.zshrc` Datei hinzuzufügen.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Erforderliche Python-Bibliotheken installieren

Die Skripte zur Datenvorbereitung sind in diesem Repository enthalten; Sie müssen kein separates Beispiel-Repository klonen. Wechseln Sie vom Stammverzeichnis des Repositorys in den Ordner „scripts“ und erstellen Sie eine virtuelle Umgebung.

Unter Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS und Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Die Skripte zur Vorbereitung der YouTube-Transkriptionsdaten ausführen

Führen Sie den Befehl für Ihr Betriebssystem aus dem `08-building-search-applications/scripts` Ordner aus. Die Skripte rufen die YouTube Data API und Azure OpenAI auf, wodurch Kosten entstehen können.

### Unter Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Unter macOS und Linux

```bash
./prepare_transcripts_ai_show.sh
```

Der Suchindex für die dreiminütige Suche wird geschrieben nach `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->