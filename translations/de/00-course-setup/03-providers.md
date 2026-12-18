# Auswählen und Konfigurieren eines LLM-Anbieters 🔑

Aufgaben **können** auch so eingerichtet werden, dass sie mit einer oder mehreren Bereitstellungen großer Sprachmodelle (LLM) über einen unterstützten Dienstanbieter wie OpenAI, Azure oder Hugging Face funktionieren. Diese stellen einen _gehosteten Endpunkt_ (API) bereit, auf den wir programmgesteuert mit den passenden Zugangsdaten zugreifen können (API-Schlüssel oder Token). In diesem Kurs behandeln wir diese Anbieter:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) mit verschiedenen Modellen, darunter die GPT-Kernreihe.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) für OpenAI-Modelle mit Fokus auf Unternehmensanforderungen
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) für Modelle von OpenAI, Meta, Mistral, Cohere, Microsoft und anderen, mit Microsoft Entra ID oder Ressourcenauthentifizierung per API-Schlüssel, sofern vom Endpunkt unterstützt
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) für Open-Source-Modelle und Inferenzserver
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) oder [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) wenn Sie Modelle lieber vollständig offline auf Ihrem eigenen Gerät ausführen möchten, ohne Cloud-Abonnement

**Für diese Übungen benötigen Sie eigene Konten**. Die Aufgaben sind optional. Sie können also je nach Interesse einen, alle oder keinen der Anbieter einrichten. Einige Hinweise zur Registrierung:

| Registrierung | Kosten | API-Schlüssel | Playground | Kommentare |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Preise](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektbasiert](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Ohne Code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Mehrere Modelle verfügbar |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Preise](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK-Schnellstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio-Schnellstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Zugriff muss vorab beantragt werden](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Preise](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekteinrichtung](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-Abonnement erforderlich; Modell-/Toolgebühren, Testberechtigung und Kontingente prüfen |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Preise](https://huggingface.co/pricing) | [Zugriffstoken](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat bietet eine begrenzte Modellauswahl](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Kostenlos (läuft auf Ihrem Gerät) | Nicht erforderlich | [Lokale CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Vollständig offline, OpenAI-kompatibler Endpunkt |
| | | | | |

Folgen Sie den nachstehenden Anweisungen, um _dieses Repository für die Verwendung mit verschiedenen Anbietern_ zu konfigurieren. Aufgaben, für die ein bestimmter Anbieter erforderlich ist, tragen einen dieser Tags im Dateinamen:

- `aoai` - erfordert Azure OpenAI-Endpunkt und -Schlüssel
- `oai` - erfordert OpenAI-Endpunkt und -Schlüssel
- `hf` - erfordert Hugging-Face-Token
- `githubmodels` - veraltetes Dateinamenspräfix; diese migrierten Beispiele erfordern einen Microsoft-Foundry-Models-Endpunkt und -Schlüssel

Sie können einen, keinen oder alle Anbieter konfigurieren. Zugehörige Aufgaben schlagen einfach fehl, wenn Zugangsdaten fehlen.

## Datei erstellen `.env` Datei

Wir gehen davon aus, dass Sie die obigen Hinweise bereits gelesen, sich beim entsprechenden Anbieter registriert und die erforderlichen Authentifizierungsdaten erhalten haben (API_KEY oder ein Token). Bei Azure OpenAI gehen wir außerdem davon aus, dass Sie über eine gültige Bereitstellung eines Azure-OpenAI-Dienstes verfügen (Endpunkt) mit mindestens einem für Chatvervollständigungen bereitgestellten GPT-Modell.

Als Nächstes konfigurieren Sie Ihre **lokalen Umgebungsvariablen** wie folgt:

1. Suchen Sie im Stammordner nach einer `.env.copy` Datei, deren Inhalt etwa so aussehen sollte:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Kopieren Sie diese Datei nach `.env` mit dem folgenden Befehl. Diese Datei ist durch _gitignore ausgeschlossen_, und schützt so Geheimnisse.

   ```bash
   cp .env.copy .env
   ```

3. Tragen Sie die Werte ein (ersetzen Sie die Platzhalter auf der rechten Seite von `=`) wie im nächsten Abschnitt beschrieben.

4. (Option) Wenn Sie GitHub Codespaces verwenden, können Sie Umgebungsvariablen als _Codespaces-Geheimnisse_ speichern, die diesem Repository zugeordnet sind. In diesem Fall müssen Sie keine lokale .env-Datei einrichten. **Beachten Sie jedoch, dass diese Option nur mit GitHub Codespaces funktioniert.** Wenn Sie stattdessen Docker Desktop verwenden, müssen Sie weiterhin die .env-Datei einrichten.

## Datei befüllen `.env` Datei

Sehen wir uns kurz die Variablennamen an, um zu verstehen, wofür sie stehen:

| Variable  | Beschreibung  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dies ist das Benutzerzugriffstoken, das Sie in Ihrem Profil eingerichtet haben |
| OPENAI_API_KEY | Dies ist der Autorisierungsschlüssel für die Nutzung des Dienstes bei Nicht-Azure-OpenAI-Endpunkten |
| AZURE_OPENAI_API_KEY | Dies ist der Autorisierungsschlüssel für die Nutzung dieses Dienstes |
| AZURE_OPENAI_ENDPOINT | Dies ist der bereitgestellte Endpunkt einer Azure-OpenAI-Ressource |
| AZURE_OPENAI_DEPLOYMENT | Dies ist der _Textgenerierungs-_ Modellbereitstellungsendpunkt |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dies ist der _Texteinbettungs-_ Modellbereitstellungsendpunkt |
| AZURE_INFERENCE_ENDPOINT | Dies ist der Basisendpunkt Ihrer Microsoft-Foundry-Ressource (z. B. `https://<resource-name>.services.ai.azure.com`), verwendet für Microsoft Foundry Models. Die Beispiele hängen `/openai/v1/` daran an |
| AZURE_INFERENCE_CREDENTIAL | Dies ist der API-Schlüssel für Ihr Microsoft-Foundry-Projekt |
| | |

Hinweis: Die letzten beiden Azure-OpenAI-Variablen geben ein Standardmodell für Chatvervollständigung (Textgenerierung) und Vektorsuche (Einbettungen) an. Anweisungen zu ihrer Einrichtung finden Sie in den entsprechenden Aufgaben.

## Azure OpenAI konfigurieren: über das Portal

> **Hinweis:** Azure OpenAI Service ist jetzt Teil von [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressourcen und Bereitstellungen sind weiterhin im Azure-Portal zu finden, aber die tägliche Modellverwaltung (Bereitstellungen, Playground und Überwachung) erfolgt jetzt im Foundry-Portal statt im früheren eigenständigen „Azure OpenAI Studio“.

Die Werte für den Azure-OpenAI-Endpunkt und -Schlüssel finden Sie im [Azure-Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) – beginnen wir also dort.

1. Rufen Sie das [Azure-Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. auf und klicken Sie auf **Schlüssel und Endpunkt** in der Seitenleiste (im Menü links).
1. Klicken Sie auf **Schlüssel anzeigen** – Sie sollten Folgendes sehen: KEY 1, KEY 2 und Endpoint.
1. Verwenden Sie den Wert KEY 1 für AZURE_OPENAI_API_KEY
1. Verwenden Sie den Wert Endpoint für AZURE_OPENAI_ENDPOINT

Als Nächstes benötigen wir die Endpunkte der bereitgestellten spezifischen Modelle.

1. Klicken Sie auf **Modellbereitstellungen** in der Seitenleiste (im Menü links) für die Azure-OpenAI-Ressource.
1. Klicken Sie auf der Zielseite auf **Zum Microsoft-Foundry-Portal wechseln** (oder **Bereitstellungen verwalten**, je nach Ressourcentyp)

Dadurch gelangen Sie zum Microsoft-Foundry-Portal, wo wir die weiteren unten beschriebenen Werte finden.

## Azure OpenAI konfigurieren: über das Microsoft-Foundry-Portal

1. Navigieren Sie zum [Microsoft-Foundry-Portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **über Ihre Ressource** wie oben beschrieben.
1. Klicken Sie auf die Registerkarte **Bereitstellungen** Registerkarte (in der linken Seitenleiste) um die derzeit bereitgestellten Modelle anzuzeigen.
1. Falls das gewünschte Modell nicht bereitgestellt ist, verwenden Sie **Modell bereitstellen** um es aus dem [Modellkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Sie benötigen ein _Textgenerierungs-_ Modell – wir empfehlen: **gpt-5-mini**
1. Sie benötigen ein _Texteinbettungs-_ Modell – wir empfehlen **text-embedding-3-small**

Aktualisieren Sie nun die Umgebungsvariablen entsprechend dem verwendeten _Bereitstellungsnamen_ . Dieser entspricht normalerweise dem Modellnamen, sofern Sie ihn nicht ausdrücklich geändert haben. Sie könnten also beispielsweise Folgendes haben:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Vergessen Sie nicht, die .env-Datei anschließend zu speichern**. Sie können die Datei jetzt schließen und zu den Anweisungen zum Ausführen des Notebooks zurückkehren.

## OpenAI konfigurieren: über das Profil

Ihren OpenAI-API-Schlüssel finden Sie in Ihrem [OpenAI-Konto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Falls Sie noch keines haben, können Sie ein Konto erstellen und einen API-Schlüssel anlegen. Sobald Sie den Schlüssel haben, können Sie damit die Variable `OPENAI_API_KEY` in der `.env` Datei befüllen.

## Hugging Face konfigurieren: über das Profil

Ihr Hugging-Face-Token finden Sie in Ihrem Profil unter [Zugriffstoken](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Veröffentlichen oder teilen Sie diese nicht. Erstellen Sie stattdessen ein neues Token für dieses Projekt und kopieren Sie es in die `.env` Datei unter der `HUGGING_FACE_API_KEY` Variable. _Hinweis:_ Technisch gesehen handelt es sich nicht um einen API-Schlüssel, sondern um einen Authentifizierungsschlüssel. Aus Gründen der Einheitlichkeit behalten wir jedoch diese Benennung bei.

## Microsoft Foundry Models konfigurieren: über das Portal

> **Hinweis:** Microsoft Foundry Models bietet einen Modellkatalog mit mehreren Anbietern. Die Nutzung ist nicht unbedingt kostenlos: Prüfen Sie Abrechnung, Modellpreise und Kontingente Ihres Abonnements. Die vorhandenen Kursbeispiele verwenden das standardmäßige OpenAI-SDK über den `/openai/v1/` Endpunkt einer Ressource.

1. Rufen Sie [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) auf und erstellen Sie (oder öffnen Sie) ein Foundry-Projekt.
1. Durchsuchen Sie den [Modellkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) und stellen Sie ein Modell bereit, zum Beispiel `gpt-5-mini`.
1. Kopieren Sie auf der **Übersicht** des Projekts den **Endpunkt** und den **API-Schlüssel**.
1. Verwenden Sie den Schlüsselwert für `AZURE_INFERENCE_CREDENTIAL` und die Basis-URL der Ressource für `AZURE_INFERENCE_ENDPOINT` in Ihrer `.env` Datei – und zwar `https://<resource-name>.services.ai.azure.com`ohne `/models` oder `/api/projects/...` Suffix. Die Beispiele hängen `/openai/v1/` daran an und verwenden das `openai` SDK. Derselbe Endpunkt funktioniert daher für OpenAI-Modelle (z. B. `gpt-5-mini`) und andere Modelle im Katalog (z. B. `Llama-3.3-70B-Instruct`).

### Lektion 17: Agenteneinrichtung ohne Schlüssel

[Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) verwendet den **Projekt-
Endpunkt**, und nicht die oben genannte Ressourcenbasis-URL. Erfordert Python 3.12+ (oder das .NET-8-
SDK), eine Modellbereitstellung und eine Entra-Identität mit der Rolle **Foundry User** Rolle
(früher **Azure AI User**) im
entsprechenden Bereich. Das Erstellen von Ressourcen und Bereitstellungen/erfordert zusätzliche Berechtigungen.
Folgen Sie dem [Schnellstart für Foundry-Ressourcen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Führen Sie `az login`aus, wählen Sie Ihr Abonnement aus und kopieren Sie dann den
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) von Lektion 17 nach `.env` in das Verzeichnis dieser Lektion:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Installieren Sie die für die Lektion festgelegten Anforderungen, statt Agent Framework zur
kursweiten Umgebung hinzuzufügen. Die Beispiele verwenden `AzureCliCredential` in Python und
`DefaultAzureCredential` in .NET. Konfigurieren Sie für bereitgestellte Anwendungen ausdrücklich eine verwaltete
Identität. Ein Modell-API-Schlüssel oder GitHub-Zugangsdaten sind nicht erforderlich.

## Offline / Lokale Anbieter

Wenn Sie lieber ganz ohne Cloud-Abonnement auskommen möchten, können Sie kompatible offene Modelle direkt auf Ihrem eigenen Gerät ausführen:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – Microsofts Laufzeitumgebung auf dem Gerät. Sie wählt automatisch den besten Ausführungsanbieter (NPU, GPU oder CPU) aus und stellt einen OpenAI-kompatiblen Endpunkt bereit, sodass Sie den Großteil des Beispielcodes in diesem Kurs mit minimalen Änderungen wiederverwenden können. Weitere Informationen finden Sie in der [Dokumentation zu Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) für den Einstieg, oder installieren Sie es mit `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – eine beliebte Alternative, um offene Modelle wie Llama, Phi, Mistral und Gemma lokal auszuführen.

Siehe [Lektion 19: Entwicklung mit SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) für praktische Beispiele mit beiden Optionen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->