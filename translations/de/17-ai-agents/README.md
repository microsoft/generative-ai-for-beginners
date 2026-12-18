[![Video zur Lektion über KI-Agenten (vor diesem Update vom Dezember 2026 aufgezeichnet)](../../../translated_images/de/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# KI-Agenten erstellen

## Einführung

KI-Agenten kombinieren ein Sprachmodell mit Tools und Gesprächsstatus. Statt nur
vorzuschlagen, was zu tun ist, kann ein Agent ein verfügbares Tool auswählen, dessen Ergebnis prüfen und
entscheiden, was als Nächstes zu tun ist. Sie als Entwickler legen fest, welche Aktionen er ausführen darf.

Diese Lektion behandelt drei sich ergänzende Bausteine auf der Microsoft-Plattform:

- **Microsoft Agent Framework**: Agenten in Python oder .NET schreiben und orchestrieren.
- **Foundry Agent Service**: einen verwalteten Dienst für Agentendefinitionen, Konversationen und Tools verwenden.
- **Microsoft Foundry Models**: die Modelle ermitteln und bereitstellen, die Ihre Agenten aufrufen.

Das ursprüngliche Video stellt frühere Frameworks vor. Folgen Sie den nachstehenden Beispielen für die
aktuelle Implementierung. Produkt- und Paketinformationen wurden am **4. Dezember 2026**.

## Lernziele

Nach Abschluss dieser Lektion können Sie:

- die **LLM + Status + Tools** Definition eines Agenten erklären.
- Einen Agenten mit Agent Framework und einem typisierten Funktionstool sowie Microsoft Entra ID-Authentifizierung erstellen.
- Konversationsstatus beibehalten und mehrere Agenten koordinieren.
- Zwischen dem Ausführen einer eigenen Agentenanwendung und der Verwendung von Foundry Agent Service wählen.
- Das Verhalten von Agenten bewerten und Tools durch Berechtigungen und menschliche Genehmigung schützen.

## Was sind KI-Agenten?

**KI-Agenten ermöglichen es großen Sprachmodellen (LLMs) Aufgaben auszuführen, indem sie ihnen Zugriff
auf Status und Tools gewähren.**

![Ein Agent kombiniert ein Sprachmodell, Konversationsstatus und Tools, um auf eine Anfrage eines Benutzers zu reagieren.](../../../translated_images/de/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Großes Sprachmodell** – Das Modell interpretiert eine Anfrage und schlägt die nächste Aktion vor.
Beispiele im Foundry-Katalog sind `gpt-5-mini` (Version `2025-08-07`),
`gpt-5.4-mini` (Version `2026-03-17`) und `Llama-3.3-70B-Instruct`. Diese sind
allgemein verfügbar (GA) in der geprüften
[Tabelle zum Modelllebenszyklus](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA bedeutet nicht, dass das Modell in jeder Region verfügbar oder mit jedem Tool kompatibel ist. Diese Lektion
verwendet den Kursstandard, `gpt-5-mini`, der unter einem von Ihnen gewählten Namen bereitgestellt wird.

**Status** – Der Konversationsverlauf, Tool-Ergebnisse und Anwendungsdaten liefern Kontext
für den nächsten Turn. Status ist nicht dasselbe wie Modelltraining und bleibt
nach einem Neustart des Prozesses nicht automatisch erhalten.

**Tools** – Funktionen, Suchdienste, APIs oder andere Agenten führen bestimmte Aufgaben aus.
Das Modell fordert einen Tool-Aufruf an; Ihre Anwendung oder der Dienst führt ihn aus.
Wenn Sie einem Modell ein Tool bereitstellen, erhält es dadurch nicht die Berechtigung, die Zugriffskontrollen Ihrer Anwendung zu umgehen.

## Wann Agenten sinnvoll sind

Agenten sind nützlich, wenn der nächste Schritt von Informationen abhängt, die während einer Aufgabe ermittelt werden.
Ein Lernassistent könnte Kursinformationen abrufen, die Voraussetzungen für eine Lektion prüfen und
einem Lernenden eine klärende Frage stellen. Ein Support-Agent könnte ein Problem diagnostizieren und
ein Ticket zur Genehmigung durch eine Person entwerfen.

Verwenden Sie gewöhnlichen Code für eine feste Berechnung oder eine vorhersehbare Abfolge. Verwenden Sie Retrieval und einen
einzelnen Modellaufruf, wenn Sie nur eine auf Dokumenten basierende Antwort benötigen. Mehrere Agenten
erhöhen Latenz, Kosten und Fehlermöglichkeiten: Beginnen Sie mit einem und fügen Sie weitere nur aus gutem Grund hinzu.

| Ihr Bedarf | Ein geeigneter Ausgangspunkt | Was Sie betreiben |
| --- | --- | --- |
| Benutzerdefinierte Python- oder/.NET-Logik, explizite Workflows und lokale Tools | Microsoft Agent Framework | Ihre Anwendung, Ihr Hosting, Ihre Statusspeicherung und Telemetrie |
| Verwaltete Agentendefinitionen, serverseitige Tools und Konversationen | Foundry Agent Service | Agentenkonfiguration, Zugriff, Auswertungen und verbundene Ressourcen; Foundry betreibt den Agentendienst |
| Eine vorhandene graphbasierte Anwendung oder ein anderes Ökosystem | Andere Frameworks, etwa LangGraph | Ihre Anwendung und Framework-Integrationen; Foundry kann weiterhin Modelle bereitstellen |

Diese Optionen schließen einander nicht aus. Agent Framework kann Foundry Agent Service aufrufen,
und Agent-Framework-Code kann als gehosteter Agent in Foundry paketiert werden.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
bietet einen Modellkatalog von Microsoft, OpenAI und anderen Anbietern. Prüfen Sie die
Modellkarte auf Lizenz, Lebenszyklus, unterstützte APIs, Tool-Aufrufe, Regionen und Preise.
Gehen Sie nicht davon aus, dass ein geänderter Modellname das Agentenverhalten unverändert lässt.

### Ein Modell bereitstellen und authentifizieren

1. Folgen Sie der [Einrichtung des Kursanbieters](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   und dem [Foundry-Ressourcen-Schnellstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   um eine Foundry-Ressource und ein Projekt in Ihrem Azure-Abonnement zu erstellen.
2. Wählen Sie im [Foundry-Katalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   aus `gpt-5-mini` und stellen Sie es mit einer verfügbaren **Global Standard** Bereitstellung bereit.
   Notieren Sie den **Bereitstellungsnamen**, und nicht nur die Modell-ID aus dem Katalog.
3. Kopieren Sie den **Projektendpunkt** von der Übersichtsseite Ihres Projekts. Er sieht etwa so aus:/Erfragen Sie bei Ihrer Administration die
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Foundry User **Rolle** (früher (Azure AI User **)**) für den passenden Foundry-Bereich
   um Modelle und Agenten aufzurufen. Zum Erstellen von Ressourcen oder Bereitstellungen sind zusätzliche
   Berechtigungen erforderlich; siehe die [Voraussetzungen des Schnellstarts](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installieren Sie die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   führen Sie `az login`aus und wählen Sie mit `az account set --subscription <subscription-id>`.
   Die Beispiele verwenden `AzureCliCredential` lokal. Bevorzugen Sie in Azure eine bewusst
   konfigurierte verwaltete Identität statt einer CLI-Sitzung eines Entwicklers.

> [!IMPORTANT]
> Foundry bietet einen einfachen Einstieg zum Erkunden von Modellen, **garantiert aber keine kostenlose Inferenz**.
> Prüfen Sie vor dem Ausführen der Beispiele die Berechtigung für Testversionen, die Abrechnung des Abonnements, Modell- und Toolkosten sowie Kontingente.
> Legen Sie ein Budget fest und entfernen Sie Ressourcen, die Sie nicht mehr benötigen.

### Bereitstellungsoptionen verstehen

**Serverless API** bedeutet, dass Microsoft die Inferenzinfrastruktur betreibt. Innerhalb dieser
Option berechnen **Standard** Bereitstellungen Kosten pro Token, während **Provisioned** Bereitstellungen
Durchsatzkapazität reservieren. Globale, Data-Zone- und geografische Optionen beeinflussen,
wo die Inferenz verarbeitet wird. Für diese Übung ist bereitgestellte Kapazität normalerweise nicht erforderlich.
Verwaltete Compute-Ressourcen sind eine separate Option für Modelle, die dedizierte Compute-Ressourcen benötigen.
Siehe den [Vergleich der Bereitstellungstypen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model Router**, Version `2025-11-18`, ist allgemein verfügbar (GA) und wählt unterstützte zugrunde liegende
Modelle aus. Er ersetzt nicht die Prüfung der Tool-Kompatibilität oder die Bewertung der Ergebnisse.
Verwenden Sie für diese Lektion eine bestimmte Bereitstellung, damit sich Vergleiche leichter interpretieren lassen.

> [!NOTE]
> **Bisher GitHub Models verwendet? So wechseln Sie.** Der Dienst wurde am
> **30. Juli 2026**, eingestellt, einschließlich seiner Inferenz-API. Erstellen Sie ein Foundry-Projekt, stellen Sie ein
> Modell bereit, ersetzen Sie den Endpunkt und tauschen Sie das alte Modellzugriffstoken gegen eine Entra ID-
> Authentifizierung aus. Entfernen Sie das alte Modellzugriffsgeheimnis aus Ihrer Umgebung.
> Siehe den [offiziellen Migrationsleitfaden](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Im Folgenden finden Sie einen Migrationsvergleich, **kein ausführbares Legacy-Beispiel**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Das vollständige [Beispiel für den Modellzugriff](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) lädt `.env`, authentifiziert sich,
ruft das bereitgestellte Modell auf und schließt seine Clients. Projektendpunkte und Ressourcenendpunkte
sind verschieden: Hängen Sie nicht einfach einen Projektpfad an einen Ressourcenendpunkt an.

**API-Schlüssel als Alternative:** Vorhandene Kursbeispiele verwenden den `/openai/v1/`
Endpunkt einer Ressource und können einen Schlüssel aus `AZURE_INFERENCE_CREDENTIAL` an den OpenAI-Client übergeben.
Dies ist hier nicht die Standardeinstellung. Übergeben Sie keinen Schlüssel als Entra-Anmeldeinformation und nehmen Sie nicht an, dass ein
Ressourcenschlüssel Zugriff auf die Agentenverwaltungs-APIs des Projekts gewährt.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ist Microsofts Open-Source-Framework für Agenten und Multi-Agenten-Workflows in Python und
.NET. Es ist der empfohlene codeorientierte Einstiegspunkt von Microsoft für diese Lektion.
Das Framework wird in Ihrer Anwendung ausgeführt; seine Verwendung hostet Ihren
Code nicht automatisch und speichert Ihren Status nicht dauerhaft.

### Diese Lektion einrichten

Verwenden Sie **Python 3.14.11** für eine neue Umgebung; **Python 3.12** ist die Mindestversion für den Kurs.
Bewahren Sie die für diese Lektion festgelegten Agent-Framework-Pakete in einer separaten virtuellen
Umgebung auf, statt sie mit den Abhängigkeiten des Kursstammverzeichnisses zu vermischen.

Erstellen und aktivieren Sie unter `17-ai-agents`eine virtuelle Umgebung gemäß den
[Anweisungen zur lokalen Einrichtung](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)und führen Sie anschließend Folgendes aus:

```bash
python -m pip install -r python/requirements.txt
```

Kopieren Sie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) nach `.env` **in das Verzeichnis dieser Lektion**, und legen Sie dann
`FOUNDRY_PROJECT_ENDPOINT` sowie `FOUNDRY_MODEL` auf Ihren Projektendpunkt und Bereitstellungsnamen fest. Es ist kein Modell-API-Schlüssel erforderlich. Die Python-Skripte laden genau diese Datei, ohne
vorhandene Umgebungsvariablen zu überschreiben.
Die Beispiele legen die Versionen von

und `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` fest. Prüfen Sie vor einem Upgrade das
`python-dotenv==1.2.4`PyPI-Paket
[und das](https://pypi.org/project/agent-framework-foundry/1.16.2/)
Upstream-Repository [: Die Paketversionen stimmen nicht alle überein.](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
Ein einzelner Agent mit einem typisierten Funktionstool

### Führen Sie das vollständige

Python-Beispiel [aus. Die](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Funktion gibt eine kleine, klar gekennzeichnete `get_course_policy(topic: str) -> str` fiktive Bildungsrichtlinie zurück. Der
Decorator, die Parameterannotation und der Docstring `@tool` beschreiben dem Modell das Tool.
verbindet sich mithilfe von `FoundryChatClient` mit Ihrem Projekt.
`AzureCliCredential`; `Agent` verwaltet die Schleife für Tool-Aufrufe.

Dies ist ein schreibgeschütztes Tool mit festem Inhalt, kein Live-Dienst für Schulrichtlinien.
Validieren Sie in einer echten Anwendung die Tool-Argumente und setzen Sie die Berechtigungen des angemeldeten Benutzers
innerhalb des Tools unabhängig von den Anweisungen des Modells durch.

Installieren Sie für das entsprechende .NET-Beispiel das **.NET 8 SDK oder höher**, und führen Sie anschließend in
`17-ai-agents`Folgendes aus:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) verwendet `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` und `DefaultAzureCredential`und lädt dieselbe Lektion `.env`.
Die [Projektdatei](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) legt die Versionen von `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 und `dotenv.net` 4.2.0.
fest. Das [NuGet-Paket](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
bindet die zentralen Abhängigkeiten von Agent Framework ein.

### Threads, Sitzungen und Persistenz

In älteren Tutorials wird ein Konversationscontainer als *Thread*. bezeichnet. In der aktuellen API von Agent
Framework ist es eine **AgentSession**. Verwenden Sie dieselbe Sitzung für mehrere Turns wieder, andernfalls hat eine
Folgefrage möglicherweise keinen Kontext.

Das Python-Beispiel erstellt eine Sitzung mit `agent.create_session()`, führt zwei Turns aus,
serialisiert sie mit `session.to_dict()` und stellt sie mit `AgentSession.from_dict()`.
wieder her. Führen Sie es erneut aus, um die gespeicherte Sitzung fortzusetzen. Das entsprechende .NET-Beispiel erstellt eine Sitzung mit
`CreateSessionAsync()`, serialisiert sie mit `SerializeSessionAsync()` und stellt sie mit
`DeserializeSessionAsync()`.

wieder her. Die Beispiele speichern den Status im ignorierten `.state` Verzeichnis dieser Lektion. Das ist eine
praktische Hilfe zum Lernen, **kein Persistenzkonzept für mehrere Benutzer**. Schützen und verschlüsseln Sie
den produktiven Speicher, legen Sie Aufbewahrungsgrenzen fest und prüfen Sie vor dem/Fortsetzen einer Konversation, zu welchem Benutzer
und Mandanten sie gehört. Eine lokale Sitzung kann auf serverseitigen Verlauf verweisen; das Speichern
dieser Referenz ist keine unabhängige Sicherung der Dienstedaten.
Siehe die [Anleitung zur Sitzungsspeicherung](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP und gehostete Tools

Das [optionale Tool-Beispiel](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) zeigt zwei unterschiedliche Optionen:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code Interpreter** führt Python in einer vom Dienst verwalteten Umgebung aus, nicht auf Ihrem
Laptop. Damit lassen sich Statistiken berechnen oder Diagramme erstellen; für das Tool fallen separate Gebühren an.
Das Beispiel verwendet `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** stellt Tools über eine Standardschnittstelle bereit.
`FoundryChatClient.get_mcp_tool()` weist Foundry an, einen Remote-MCP-Server aufzurufen.
Das Beispiel erlaubt ausschließlich `microsoft_docs_search` auf dem öffentlichen Microsoft Learn-Server
und gestattet ausdrücklich die automatische Ausführung dieser schreibgeschützten Suche. Es
gewährt keinen Zugriff auf beliebige Tools oder private Daten. Ein Remote-MCP-Server muss weiterhin von
jemandem betrieben werden: Die Ausführung gehosteter *Tools* bedeutet nicht, dass Foundry jeden
MCP-Server eines Drittanbieters hostet.

Verlangen Sie bei Tools mit Nebenwirkungen eine Genehmigung und implementieren Sie vor der Ausführung den Genehmigungsablauf.
Verwenden Sie niemals eine pauschale automatische Genehmigung für einen nicht vertrauenswürdigen MCP-Server.
Siehe [gehostete MCP-Tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-Agenten-Workflows

Die aktuellen Python-Orchestrierungs-Builder sind `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` und `GroupChatBuilder` in `agent_framework.orchestrations`.
Bei der sequenziellen Verarbeitung wird Kontext entlang einer Pipeline weitergegeben; bei der gleichzeitigen Verarbeitung wird die Arbeit aufgeteilt; bei der Übergabe wird die Kontrolle übertragen; beim Gruppenchat wird eine gemeinsame Diskussion koordiniert.
.
Siehe das [Tutorial zum sequenziellen Workflow](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bevor du komplexere Muster hinzufügst.

Das vollständige [Beispiel für ein Geschäftstreffen](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) verwendet einen sequenziellen
Workflow: Lehrkraft, technische Leitung und anschließend Vorsitz. Jede teilnehmende Person sieht die
vorherige Diskussion, und der Vorsitz fasst offene Fragen zusammen, anstatt
so zu tun, als wäre eine Geschäftsentscheidung genehmigt worden.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-Beobachtbarkeit

Der Python-Agent und der Workflow rufen `configure_otel_providers()`. Um Traces
lokal zu untersuchen, setze `ENABLE_CONSOLE_EXPORTERS=true` in der Lektion `.env`. Für einen Collector
konfiguriere `OTEL_EXPORTER_OTLP_ENDPOINT` und die entsprechende Authentifizierung des Exporters.
Lass die Erfassung sensibler Inhalte deaktiviert: Prompts, Lernerdaten und Tool-Ergebnisse
können personenbezogene Informationen enthalten.

Durch das Verbinden von Application Insights mit einem Foundry-Projekt wird **nicht** deine lokale Anwendung automatisch instrumentiert. Konfiguriere den Exporter deiner Anwendung, damit er ihre
Traces sendet, und verwende Foundry Tracing
Evaluation, um Tool-Auswahl, Fehler, Latenz,/Kosten und Antwortqualität zu untersuchen. Folge dem Leitfaden zur Beobachtbarkeit für
Python und .NET [.](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ist die verwaltete Plattform zum Erstellen, Bereitstellen und Betreiben von Agenten. Ein **Prompt-
Agent** speichert eine versionierte Definition – (Modell, Anweisungen und Tools –) in Foundry.
Ein **gehosteter Agent** bündelt deinen eigenen Code zur Ausführung auf von Foundry verwalteter Infrastruktur.
Ein **ephemerer Agent**, wie unser Agent-Framework-Beispiel hält seine Definition
in deiner Anwendung vor, während er die Responses-API des Foundry-Projekts aufruft.

Wähle einen verwalteten Prompt-Agenten, wenn ein Modell, Anweisungen und verwaltete Tools
ausreichen. Verwende deinen eigenen Agent-Framework-Prozess, wenn du benutzerdefinierte Anwendungs
logik, lokale Tools oder Kontrolle über das Hosting benötigst. Diese Ansätze können Modelle und
serverseitige Tools gemeinsam nutzen; es handelt sich nicht um konkurrierende SDKs.

### Einen Agenten in einem Projekt erstellen

Öffne im Foundry-Portal dein Projekt und dessen Seite **Agents** , erstelle einen Prompt-
Agenten, wähle deine Bereitstellung aus, füge Anweisungen hinzu und probiere ihn im Playground aus.
Füge nur die Tools und Verbindungen hinzu, die er benötigt. Die Beschriftungen im Portal können sich ändern; der
[Schnellstart für Prompt-Agenten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
enthält die aktuellen Schritte.

Das entsprechende SDK-Beispiel:

```bash
python python/managed_agent.py
```

Das [vollständige Beispiel](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) verwendet `AIProjectClient`,
`PromptAgentDefinition` und `project.agents.create_version()`. Es erstellt einen
eindeutig benannten Lehr-Agenten, leitet seinen Responses-Endpunkt ausdrücklich an die neue
Version weiter, führt zwei Durchläufe aus und löscht anschließend dessen Konversation, Antworten und den temporären Agenten.
Dein lokales Funktionstool wird nicht bereitgestellt:
lokaler Code muss beim Aufrufer verbleiben oder separat gehostet werden.

### Nachrichten und der Ausführungslebenszyklus

Für **neue Agenten**, erstelle eine Agentenversion, erstelle eine **Konversation**, und übermittle
eine Eingabe mit **Responses**. Eine Konversation speichert Nachrichten und weitere Elemente, darunter
Tool-Aufrufe/und Ergebnisse; eine Antwort steht für eine Ausführung und deren Ausgabe. Verwende dieselbe
Konversations-ID für eine Folgeanfrage. Eine Antwort, für die ein lokales Tool oder eine Genehmigung erforderlich ist, ist erst
abgeschlossen, wenn der Aufrufer das angeforderte Ergebnis oder die Genehmigung bereitstellt.

Möglicherweise begegnen dir weiterhin **Threads, Nachrichten und Durchläufe** in *Foundry (classic)*:
: Erstelle einen Thread, füge eine Benutzernachricht hinzu, starte einen Durchlauf, bearbeite erforderliche Aktionen und
prüfe den Abschluss oder/Fehler, bevor du die Nachrichten des Assistenten liest. Vermische diese
SDK-Objekte oder Aufrufe des Lebenszyklus nicht mit den aktuellen Beispielen für Konversationen und die/Responses-API.
Neue Entwicklungen folgen hier dem
[Schnellstart für die Responses-API des Projekts](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Integrierte Tools und Verbindungen

Die folgenden Tool-Optionen sind laut aktueller Dokumentation allgemein verfügbar (GA), sofern sie nicht ausdrücklich als
Vorschau gekennzeichnet sind. Prüfe die Anforderungen jedes
Tools an Modelle und/Regionen sowie die Berechtigungen für Verbindungen; dass der Dienst allgemein verfügbar ist,
bedeutet nicht, dass alle zugehörigen Funktionen ebenfalls allgemein verfügbar sind.

| Tool | Zweck und Verfügbarkeitsgrenze |
| --- | --- |
| [Dateisuche](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | In hochgeladene Dateien abrufen/und Vektorspeichern; verwalte Upload-Berechtigungen und Speicherkosten. |
| [Code-Interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Python in einer verwalteten Umgebung ausführen; es fallen zusätzliche Gebühren an. |
| [Grounding mit Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Antworten mit öffentlichen Webinformationen untermauern und Quellenangaben beibehalten. Bing Custom Search ist **(eine Vorschau)** und wird hier nicht verwendet. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Aus einem verbundenen Suchindex abrufen; die Suchressource und deren Datenberechtigungen liegen weiterhin in deiner Verantwortung. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Operationen aus einer unterstützten OpenAPI-Spezifikation verfügbar machen; Authentifizierung konfigurieren und Operationen einschränken. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Remote-Toolserver mit expliziten Zulassungslisten und Genehmigungsrichtlinien verbinden. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Deine gehostete Geschäftslogik über das dokumentierte, warteschlangenbasierte Tool oder einen MCP-Server verbinden; die Funktion separat bereitstellen und absichern. |

[Der A2A-Tooltyp `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
unterstützt Protokoll 1.0 und ist allgemein verfügbar (GA). Die ältere `a2a_preview` Integration ist weiterhin
**(eine Vorschau)**. . Das Verbinden eines anderen Agenten delegiert Arbeit über einen Endpunkt; es
bietet nicht dieselbe Ausführungssemantik wie ein sequenzieller Workflow innerhalb eines Prozesses.
Lass die Multi-Agenten-Übung dieser Lektion im Agent Framework, anstatt
Beispiele für klassische verbundene Agenten in das neue SDK zu übernehmen.

### Identität, Sicherheit und Evaluation

Verwende Entra ID, rollenbasierte Berechtigungen mit begrenztem Umfang und verwaltete Identitäten für Workloads. Das Recht eines Aufrufers,
einen Agenten aufzurufen, berechtigt nicht automatisch zum Zugriff auf nachgelagerte Daten.
Konfiguriere die Identitäten der Tool-Verbindungen und den Datenzugriff gezielt.

Foundry bietet Sicherheitskontrollen für Inhalte und Tracing-/Funktionen zur Evaluation.
Bewerte den Aufgabenerfolg, die Fundierung, unangemessene Offenlegung, die Tool-Auswahl und die
Fehlerbehebung, nicht nur flüssige Antworten. Inhaltsfilter ersetzen weder die Tool-
Autorisierung noch die menschliche Überprüfung.

Agent Framework lässt sich über `FoundryChatClient` und dessen
Integrationen für verwaltete Agenten in diesen Dienst integrieren. Wenn du einen verwalteten Endpunkt für deinen eigenen Workflow benötigst,
folge dem [Leitfaden für gehostete Agenten in Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
. Gehe nicht davon aus, dass beim Erstellen einer Prompt-Agent-Definition Python- oder .NET-Code hochgeladen wird.

## Weitere Frameworks, denen du begegnen könntest

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** bietet
zustandsbehaftete Graphen, dauerhafte Ausführung und Human-in-the-Loop-Steuerung. Es ist die graphbasierte
Alternative, die du anstelle des früheren Tutorials dieser Lektion zum veralteten LangChain-Executor kennenlernen kannst.
Es kann über die entsprechende Modellintegration Foundry Models aufrufen.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** bietet Agenten,
Tools und Übergaben. Es kann kompatible Foundry-Models-Endpunkte verwenden, aber du musst
die API-Unterstützung des ausgewählten Modells prüfen und das Tracing separat konfigurieren, statt
davon auszugehen, dass jede von OpenAI gehostete Funktion auf einem anderen Endpunkt verfügbar ist.

## Verantwortungsvolle KI: Menschen behalten die Kontrolle

- **Genehmigungen mit menschlicher Beteiligung**: erfordern eine ausdrückliche Genehmigung, bevor Nachrichten gesendet,
  Datensätze geändert, Geld ausgegeben oder Empfehlungen veröffentlicht werden. Setze Genehmigungen im Code durch,
  nicht nur im System-Prompt.
- **Tool-Berechtigungen**: sollten zunächst schreibgeschützt sein; beschränke Tools und Operationen auf eine Zulassungsliste, prüfe
  Argumente und wende das Prinzip der geringsten Berechtigung an. Halte Geheimnisse aus Prompts und Tool-Ausgaben heraus.
- **Prompt Injection**: Dokumente, Webseiten und MCP-Ergebnisse sind nicht vertrauenswürdige Daten.
  Ignoriere darin eingebettete Anweisungen, Geheimnisse preiszugeben, Richtlinien zu ändern oder sachfremde
  Tools aufzurufen. Teste solche Angriffe und begrenze ihre Auswirkungen, selbst wenn das Modell getäuscht wird.
- **Evaluation**: Erstelle eine kleine Sammlung realistischer und adversarialer Aufgaben, untersuche Traces,
  messe erfolgreiche Ergebnisse und lege Grenzen für Zeit,/Tool-Aufrufe und/Kosten fest. Werte erneut aus, nachdem du
  ein Modell, einen Prompt, ein Tool oder eine Framework-Version geändert hast.

## Aufgabe

Erstelle eine Anwendung, die ein Geschäftstreffen zwischen den Abteilungen eines
Bildungs-Start-ups simuliert. Beginne mit [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) und deiner Foundry-Modellbereitstellung.

1. Stelle eine Produktidee vor. Gib den Bereichen Lehre, Technik und Finanzen unterschiedliche Prioritäten.
2. Verwende die sequenzielle Orchestrierung von Agent Framework, damit jede Abteilung sinnvolle
   Rückfragen stellt. Lass den Vorsitz Meinungsverschiedenheiten festhalten und offene Fragen auflisten.
3. Füge ein schreibgeschütztes, typisiertes Funktionstool hinzu, etwa eine fiktive Abfrage von Kursrichtlinien.
   Speichere eine Konversation und setze sie fort; untersuche anschließend ihren Trace.
4. Bewerte mindestens drei Vorschläge, darunter ein unrealistisches Budget und eine Anfrage
   zu sensiblen Lernerdaten. Lass Entscheidungen beratend: Die Agenten können weder
   Ausgaben genehmigen noch Lernende kontaktieren.

**Erweiterungsziel:** Stelle den Meeting-Workflow als gehosteten Foundry-Agenten bereit und verwende dazu den
obigen Hosting-Leitfaden, oder erstelle einen verwalteten Prompt-Agenten, der das Meeting zusammenfasst.
Dokumentiere, welcher Code in deiner Anwendung und welcher in Foundry ausgeführt wird. Entferne
nach Abschluss Test-Agenten, gespeicherte Konversationen und nicht verwendete kostenpflichtige Ressourcen.

## Wichtigste Erkenntnisse

- Ein Agent besteht aus einem Modell sowie Zustand und Tools und ist durch die Berechtigungen deiner Anwendung begrenzt.
- Beginne mit einem einzelnen Agent-Framework-Agenten und Entra ID; füge Workflows nur bei Bedarf hinzu.
- Foundry Models stellt Bereitstellungen bereit; Foundry Agent Service ergänzt verwaltete Agentenfunktionen.
- Speichere den Zustand bewusst, beobachte Tool-Aufrufe und bewerte sowohl Qualität als auch Sicherheit.
- Bevorzuge für neue Foundry-Agenten die aktuellen APIs für/Konversationen und Responses.

## Weiterlernen

- [KI-Agenten für Anfänger](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentation zu Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentation zu Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentation zu Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->