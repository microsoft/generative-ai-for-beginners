[![Video zur Lektion über KI-Agenten (vor dieser Aktualisierung vom Dezember 2026 aufgezeichnet)](../../../translated_images/de/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# KI-Agenten entwickeln

## Einführung

KI-Agenten kombinieren ein Sprachmodell mit Tools und einem Konversationszustand. Statt nur
Vorschläge für das weitere Vorgehen zu machen, kann ein Agent ein verfügbares Tool auswählen, dessen Ergebnis prüfen und
entscheiden, was als Nächstes zu tun ist. Sie als Entwickler entscheiden, welche Aktionen er ausführen darf.

Diese Lektion behandelt drei sich ergänzende Bausteine auf der Microsoft-Plattform:

- **Microsoft Agent Framework**: Agenten in Python oder .NET schreiben und orchestrieren.
- **Foundry Agent Service**: einen verwalteten Dienst für Agentendefinitionen, Konversationen und Tools nutzen.
- **Microsoft Foundry Models**: die Modelle finden und bereitstellen, die Ihre Agenten aufrufen.

Das ursprüngliche Video stellt frühere Frameworks vor. Folgen Sie für die
aktuelle Implementierung den folgenden Beispielen. Die Produkt- und Paketinformationen wurden am **4. Dezember 2026**.

## Lernziele

Nach dieser Lektion können Sie:

- Die Agentendefinition **LLM + Zustand + Tools** erläutern.
- Einen Agent Framework-Agenten mit einem typisierten Funktions-Tool und Microsoft Entra ID-Authentifizierung erstellen.
- Den Konversationszustand erhalten und mehrere Agenten koordinieren.
- Zwischen dem Betrieb einer eigenen Agentenanwendung und der Nutzung von Foundry Agent Service wählen.
- Das Verhalten von Agenten evaluieren und Tools durch Berechtigungen und menschliche Freigaben schützen.

## Was sind KI-Agenten?

**KI-Agenten ermöglichen es großen Sprachmodellen (LLMs) , Aufgaben auszuführen, indem sie ihnen Zugriff
auf Zustand und Tools geben.**

![Ein Agent kombiniert ein Sprachmodell, einen Konversationszustand und Tools, um auf eine Benutzeranfrage zu reagieren.](../../../translated_images/de/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Großes Sprachmodell** - Das Modell interpretiert eine Anfrage und schlägt die nächste Aktion vor.
Beispiele im Foundry-Katalog sind `gpt-5-mini` (Version `2025-08-07`),
`gpt-5.4-mini` (Version `2026-03-17`) und `Llama-3.3-70B-Instruct`. Diese sind
allgemein verfügbar (GA) in der geprüften
[Tabelle zum Modelllebenszyklus](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA bedeutet nicht, dass ein Modell in jeder Region verfügbar oder mit jedem Tool kompatibel ist. Diese Lektion
verwendet den Kursstandard `gpt-5-mini`, der unter einem von Ihnen gewählten Namen bereitgestellt wird.

**Zustand** - Der Konversationsverlauf, Tool-Ergebnisse und Anwendungsdaten liefern Kontext
für den nächsten Gesprächsschritt. Der Zustand ist nicht dasselbe wie Modelltraining und bleibt
nach einem Prozessneustart nicht automatisch erhalten.

**Tools** - Funktionen, Suchdienste, APIs oder andere Agenten führen bestimmte Aufgaben aus.
Das Modell fordert einen Tool-Aufruf an; Ihre Anwendung oder der Dienst führt ihn aus.
Wenn ein Modell ein Tool erhält, ist es dadurch nicht berechtigt, die Zugriffskontrollen Ihrer Anwendung zu umgehen.

## Wann Agenten sinnvoll sind

Agenten sind nützlich, wenn der nächste Schritt von Informationen abhängt, die während einer Aufgabe ermittelt werden.
Ein Bildungsassistent könnte Kursinformationen abrufen, die Voraussetzungen für eine Lektion prüfen und
einem Lernenden eine klärende Frage stellen. Ein Support-Agent könnte ein Problem diagnostizieren und
ein Ticket zur Freigabe durch eine Person entwerfen.

Verwenden Sie normalen Code für eine feste Berechnung oder eine vorhersehbare Abfolge. Nutzen Sie Retrieval und
einen einzelnen Modellaufruf, wenn Sie nur eine auf Dokumenten basierende Antwort benötigen. Mehrere Agenten
erhöhen Latenz und Kosten und bringen zusätzliche Fehlermöglichkeiten mit sich: Beginnen Sie mit einem und fügen Sie nur aus gutem Grund weitere hinzu.

| Ihr Bedarf | Ein geeigneter Ausgangspunkt | Was Sie betreiben |
| --- | --- | --- |
| Individuelle Python-/.NET-Logik, explizite Workflows und lokale Tools | Microsoft Agent Framework | Ihre Anwendung, Hosting, Zustandsspeicherung und Telemetrie |
| Verwaltete Agentendefinitionen, dienstseitige Tools und Konversationen | Foundry Agent Service | Agentenkonfiguration, Zugriff, Evaluationen und verbundene Ressourcen; Foundry betreibt den Agentendienst |
| Eine bestehende graphbasierte Anwendung oder ein anderes Ökosystem | Andere Frameworks wie LangGraph | Ihre Anwendung und Framework-Integrationen; Foundry kann weiterhin Modelle bereitstellen |

Diese Möglichkeiten schließen einander nicht aus. Agent Framework kann Foundry Agent Service aufrufen,
und Agent Framework-Code kann als in Foundry gehosteter Agent paketiert werden.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
bietet einen Katalog mit Modellen von Microsoft, OpenAI und anderen Anbietern. Prüfen Sie auf der
Modellkarte Lizenz, Lebenszyklus, unterstützte APIs, Tool-Aufrufe, Regionen und Preise.
Gehen Sie nicht davon aus, dass das Verhalten eines Agenten beim Ändern des Modellnamens gleich bleibt.

### Ein Modell bereitstellen und authentifizieren

1. Folgen Sie den Anleitungen zur [Einrichtung des Kursanbieters](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   und dem [Schnellstart für Foundry-Ressourcen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   , um in Ihrem Azure-Abonnement eine Foundry-Ressource und ein Projekt zu erstellen.
2. Wählen Sie im [Foundry-Katalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   das Modell `gpt-5-mini` und stellen Sie es mit einer verfügbaren **Global Standard** -Bereitstellung bereit.
   Notieren Sie den **Bereitstellungsnamen**, nicht nur die Modell-ID aus dem Katalog.
3. Kopieren Sie den **Projektendpunkt** von der Willkommens-/Übersichtsseite Ihres Projekts. Er sieht so aus:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Bitten Sie Ihren Administrator um die Rolle **Foundry User** ( (früher **Azure AI User**) ) im passenden Foundry-Geltungsbereich,
   um Modelle und Agenten aufzurufen. Zum Erstellen von Ressourcen oder Bereitstellungen sind zusätzliche
   Berechtigungen erforderlich; siehe die [Voraussetzungen für den Schnellstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installieren Sie die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   , führen Sie `az login`aus und wählen Sie das gewünschte Abonnement mit `az account set --subscription <subscription-id>`.
   Die Beispiele verwenden `AzureCliCredential` lokal. Bevorzugen Sie in Azure eine bewusst
   konfigurierte verwaltete Identität statt der CLI-Sitzung eines Entwicklers.

> [!IMPORTANT]
> Foundry bietet einen einfachen Einstieg in die Erkundung von Modellen, **ist aber kein Versprechen kostenloser Inferenz**.
> Prüfen Sie vor dem Ausführen der Beispiele die Berechtigung zur Testversion, die Abonnementabrechnung, Modell- und Tool-Gebühren sowie Kontingente.
> Legen Sie ein Budget fest und entfernen Sie Ressourcen, die Sie nicht mehr benötigen.

### Bereitstellungsoptionen verstehen

**Serverless API** bedeutet, dass Microsoft die Inferenzinfrastruktur betreibt. Innerhalb dieser
Option werden bei **Standard** -Bereitstellungen die Token abgerechnet, während **Provisioned** -Bereitstellungen
Durchsatzkapazität reservieren. Die Optionen Global, Data Zone und geografiebasierte Optionen beeinflussen,
wo die Inferenz verarbeitet wird. Bereitgestellte Kapazität ist für diese Übung normalerweise nicht erforderlich.
Verwaltete Compute-Ressourcen sind eine separate Option für Modelle, die dedizierte Rechenleistung benötigen.
Siehe den [Vergleich der Bereitstellungstypen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, Version `2025-11-18`, ist GA und wählt zwischen unterstützten zugrunde liegenden
Modellen aus. Er ersetzt weder die Prüfung der Tool-Kompatibilität noch die Evaluation der Ergebnisse.
Verwenden Sie für diese Lektion eine bestimmte Bereitstellung, damit Vergleiche leichter zu interpretieren sind.

> [!NOTE]
> **GitHub Models bisher verwendet? So wechseln Sie.** Der Dienst wurde am
> **30. Juli 2026**, einschließlich seiner Inferenz-API eingestellt. Erstellen Sie ein Foundry-Projekt, stellen Sie ein
> Modell bereit, ersetzen Sie den Endpunkt und das alte Modellzugriffstoken durch
> Entra ID-Authentifizierung. Entfernen Sie das alte Modellzugriffsgeheimnis aus Ihrer Umgebung.
> Siehe den [offiziellen Migrationsleitfaden](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Das Folgende ist ein Migrationsvergleich, **kein ausführbares Beispiel für das alte System**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Das vollständige [Beispiel für den Modellzugriff](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) lädt `.env`, authentifiziert sich,
ruft das bereitgestellte Modell auf und schließt seine Clients. Projektendpunkte und Ressourcenendpunkte
unterscheiden sich: Hängen Sie nicht auf gut Glück einen Projektpfad an einen Ressourcenendpunkt an.

**Alternative mit API-Schlüssel:** Bestehende Kursbeispiele, die den `/openai/v1/`
Endpunkt einer Ressource verwenden, können einen Schlüssel aus `AZURE_INFERENCE_CREDENTIAL` an den OpenAI-Client übergeben.
Dies ist hier nicht die Standardeinstellung. Übergeben Sie keinen Schlüssel als Entra-Anmeldeinformation und gehen Sie nicht davon aus,
dass ein Ressourcenschlüssel Zugriff auf die APIs zur Verwaltung von Projektagenten gewährt.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ist das Open-Source-Framework von Microsoft für Agenten und Multi-Agenten-Workflows in Python und
.NET. Es ist der für diese Lektion empfohlene codebasierte Ausgangspunkt von Microsoft.
Das Framework läuft in Ihrer Anwendung; seine Verwendung führt nicht automatisch dazu, dass Ihr
Code gehostet oder Ihr Zustand dauerhaft gespeichert wird.

### Diese Lektion einrichten

Verwenden Sie **Python 3.11+**. Obwohl einige Foundry-SDKs Python 3.10 unterstützen, benötigen die aktuellen
Agent Framework-Pakete Version 3.11 oder höher. Diese lektionsspezifischen Abhängigkeiten
ändern die Python-Anforderungen für den Rest des Kurses nicht.

Erstellen und aktivieren Sie von `17-ai-agents`aus eine virtuelle Umgebung anhand der
[lokalen Einrichtungsanweisungen](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)und führen Sie dann Folgendes aus:

```bash
python -m pip install -r python/requirements.txt
```

Kopieren Sie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) nach `.env` **in diesem Lektionsverzeichnis**, und setzen Sie dann
`FOUNDRY_PROJECT_ENDPOINT` und `FOUNDRY_MODEL` auf Ihren Projektendpunkt und Bereitstellungsnamen.
Ein Modell-API-Schlüssel ist nicht erforderlich. Die Python-Skripte laden genau diese Datei, ohne
vorhandene Umgebungsvariablen zu überschreiben.

Die Beispiele legen feste Versionen fest für `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` und
`python-dotenv==1.2.4`. Prüfen Sie das
[PyPI-Paket](https://pypi.org/project/agent-framework-foundry/1.16.2/)
und das [Upstream-Repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
vor einem Upgrade: Die Paketversionen sind nicht alle identisch.

### Ein einzelner Agent mit einem typisierten Funktions-Tool

Führen Sie das vollständige [Python-Beispiel aus](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Die Funktion `get_course_policy(topic: str) -> str` gibt eine kurze, eindeutig gekennzeichnete
fiktive Bildungsrichtlinie zurück. Der Dekorator `@tool` , die Parameterannotation und der Docstring
beschreiben dem Modell das Tool. `FoundryChatClient` verbindet sich mit Ihrem Projekt über
`AzureCliCredential`; `Agent` steuert die Tool-Aufrufschleife.

Dies ist ein schreibgeschütztes Tool mit festen Inhalten, kein aktueller Dienst für Schulrichtlinien.
Validieren Sie in einer realen Anwendung die Tool-Argumente und setzen Sie die Berechtigungen des angemeldeten Benutzers
innerhalb des Tools unabhängig von den Anweisungen des Modells durch.

Installieren Sie für das entsprechende .NET-Beispiel das **.NET 8 SDK oder neuer**, und führen Sie dann von
`17-ai-agents`aus Folgendes aus:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) verwendet `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` und `DefaultAzureCredential`und lädt dieselbe Lektionsdatei `.env`.
Die [Projektdatei](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) legt feste Versionen fest für `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 und `dotenv.net` 4.2.0.
Das [NuGet-Paket](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
bindet die zentralen Agent Framework-Abhängigkeiten ein.

### Threads, Sitzungen und Persistenz

Ältere Tutorials nennen einen Konversationscontainer einen *Thread*. In der aktuellen Agent
Framework-API ist er eine **AgentSession**. Verwenden Sie eine Sitzung für mehrere Gesprächsschritte; andernfalls fehlt einer
Folgeanfrage möglicherweise der Kontext.

Das Python-Beispiel erstellt eine Sitzung mit `agent.create_session()`, führt zwei Gesprächsschritte aus,
serialisiert sie mit `session.to_dict()` und stellt sie mit `AgentSession.from_dict()`.
wieder her. Führen Sie es erneut aus, um die gespeicherte Sitzung fortzusetzen. Das .NET-Pendant erstellt eine Sitzung mit
`CreateSessionAsync()`, serialisiert sie mit `SerializeSessionAsync()` und stellt sie wieder her mit
`DeserializeSessionAsync()`.

Die Beispiele speichern den Zustand im ignorierten Lektionsverzeichnis `.state` . Dies dient der
Vereinfachung für Lernzwecke und ist **kein Persistenzkonzept für mehrere Benutzer**. Schützen und verschlüsseln Sie
den Produktionsspeicher, legen Sie Aufbewahrungsfristen fest und prüfen Sie die Benutzer-/Mandantenzuordnung, bevor Sie
eine Konversation fortsetzen. Eine lokale Sitzung kann auf den serverseitigen Verlauf verweisen; das Speichern
dieser Referenz ist keine unabhängige Sicherung der Dienstdaten.
Siehe [Leitfaden zur Sitzungsspeicherung](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP und gehostete Tools

Das [Beispiel für optionale Tools](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) zeigt zwei unterschiedliche Möglichkeiten:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** führt Python in einer dienstverwalteten Umgebung aus, nicht auf Ihrem
Laptop. Er kann Statistiken berechnen oder ein Diagramm erstellen; für das Tool fallen separate Gebühren an.
Das Beispiel verwendet `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** stellt Tools über eine Standardschnittstelle bereit.
`FoundryChatClient.get_mcp_tool()` weist Foundry an, einen Remote-MCP-Server aufzurufen.
Das Beispiel erlaubt nur `microsoft_docs_search` auf dem öffentlichen Microsoft Learn-Server
und gestattet ausdrücklich die automatische Ausführung dieser schreibgeschützten Suche. Es
gewährt keinen Zugriff auf beliebige Tools oder private Daten. Auch ein Remote-MCP-Server muss
von jemandem betrieben werden: Gehostete *Tool-Ausführung* bedeutet nicht, dass Foundry jeden
MCP-Server von Drittanbietern hostet.

Verlangen Sie bei Tools mit Seiteneffekten eine Freigabe und implementieren Sie den vollständigen Freigabeprozess
vor der Ausführung. Verwenden Sie niemals pauschale automatische Freigaben für einen nicht vertrauenswürdigen MCP-Server.
Siehe [gehostete MCP-Tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-Agenten-Workflows

Die aktuellen Python-Orchestrierungs-Builder sind `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` und `GroupChatBuilder` in `agent_framework.orchestrations`.
Die sequenzielle Verarbeitung gibt Kontext entlang einer Pipeline weiter; die gleichzeitige Verarbeitung verteilt
Arbeit; eine Übergabe überträgt die Kontrolle; der Gruppenchat koordiniert eine gemeinsame Diskussion.
Siehe das [Tutorial zum sequenziellen Workflow](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bevor du komplexere Muster hinzufügst.

Das vollständige [Beispiel für eine Geschäftsbesprechung](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) verwendet einen sequenziellen
Workflow: Lehrkraft, technische Leitung und dann Vorsitz. Jede teilnehmende Person sieht die
vorherige Diskussion, und der Vorsitz fasst offene Fragen zusammen, anstatt
so zu tun, als wäre eine geschäftliche Entscheidung genehmigt worden.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-Beobachtbarkeit

Der Python-Agent und der Workflow rufen `configure_otel_providers()` auf. Um Traces
lokal zu untersuchen, setze `ENABLE_CONSOLE_EXPORTERS=true` in der Lektion `.env`. Für einen Collector
konfiguriere `OTEL_EXPORTER_OTLP_ENDPOINT` und die entsprechende Exporterauthentifizierung.
Lasse die Erfassung sensibler Inhalte deaktiviert: Prompts, Lernendendaten und Tool-Ergebnisse
können personenbezogene Daten enthalten.

Das Verbinden von Application Insights mit einem Foundry-Projekt instrumentiert deine
lokale Anwendung **nicht** automatisch. Konfiguriere den Exporter deiner Anwendung so, dass er ihre
Traces sendet, und verwende Foundry Tracing/Evaluation, um Tool-Auswahl, Fehler, Latenz,
Kosten und Antwortqualität zu untersuchen. Folge dem [Leitfaden zur Beobachtbarkeit mit Python und .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ist die verwaltete Plattform zum Erstellen, Bereitstellen und Betreiben von Agenten. Ein **Prompt-
Agent** speichert eine versionierte Definition (Modell, Anweisungen und Tools) in Foundry.
Ein **gehosteter Agent** verpackt deinen eigenen Code, damit er auf von Foundry verwalteter Infrastruktur ausgeführt wird.
Ein **flüchtiger Agent**, wie unser Beispiel mit Agent Framework, behält seine Definition
in deiner Anwendung, während er die Responses-API des Foundry-Projekts aufruft.

Wähle einen verwalteten Prompt-Agenten, wenn ein Modell, Anweisungen und verwaltete Tools
ausreichen. Wähle deinen eigenen Agent-Framework-Prozess, wenn du benutzerdefinierte Anwendungs-
logik, lokale Tools oder Kontrolle über das Hosting benötigst. Diese Möglichkeiten können Modelle und
dienstseitige Tools gemeinsam nutzen; es handelt sich nicht um konkurrierende SDKs.

### Einen Agenten in einem Projekt erstellen

Öffne im Foundry-Portal dein Projekt und dessen Seite **Agents**, erstelle einen Prompt-
Agenten, wähle deine Bereitstellung aus, füge Anweisungen hinzu und teste ihn im Playground.
Füge nur die Tools und Verbindungen hinzu, die er benötigt. Die Bezeichnungen im Portal können sich ändern; die
[Schnellstartanleitung für Prompt-Agenten](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
enthält die aktuellen Schritte.

Das entsprechende SDK-Beispiel:

```bash
python python/managed_agent.py
```

Das [vollständige Beispiel](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) verwendet `AIProjectClient`,
`PromptAgentDefinition` und `project.agents.create_version()`. Es erstellt einen
eindeutig benannten Lehragenten, leitet seinen Responses-Endpunkt explizit an die neue
Version weiter, führt zwei Interaktionen aus und löscht anschließend dessen Unterhaltung, Antworten und den temporären Agenten
wieder. Das lokale Funktionstool wird nicht bereitgestellt:
lokaler Code muss im Aufrufer verbleiben oder separat gehostet werden.

### Nachrichten und der Ausführungslebenszyklus

Erstelle für **neue Agenten** eine Agentenversion, erstelle eine **Unterhaltung** und übermittle
Eingaben mithilfe von **Responses**. Eine Unterhaltung speichert Nachrichten und andere Elemente, darunter
Tool-Aufrufe/-Ergebnisse; eine Antwort stellt eine Ausführung und deren Ausgabe dar. Verwende die
Unterhaltungs-ID für eine Folgeanfrage erneut. Eine Antwort, die ein lokales Tool oder eine Genehmigung benötigt, ist erst
abgeschlossen, wenn der Aufrufer das angeforderte Ergebnis oder die Genehmigung bereitstellt.

In *Foundry (classic)* kannst du weiterhin auf **Threads, Nachrichten und Runs** stoßen:
erstelle einen Thread, füge eine Benutzernachricht hinzu, erstelle einen Run, bearbeite erforderliche Aktionen und
überprüfe den Abschluss/Fehler, bevor du die Nachrichten des Assistenten liest. Mische diese
SDK-Objekte oder Lebenszyklusaufrufe nicht mit den aktuellen Beispielen zu Unterhaltungen/Responses.
Die neue Entwicklung hier folgt der
[Schnellstartanleitung für die Responses-API des Projekts](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Integrierte Tools und Verbindungen

Die folgenden Tool-Optionen sind laut aktueller Dokumentation allgemein verfügbar, sofern sie nicht ausdrücklich als
Vorschau gekennzeichnet sind. Prüfe die Anforderungen jedes
Tools an Modell/Region sowie die Verbindungsberechtigungen; die allgemeine Verfügbarkeit des Diensts bedeutet
nicht, dass jede zugehörige Funktion allgemein verfügbar ist.

| Tool | Zweck und Verfügbarkeitsgrenze |
| --- | --- |
| [Dateisuche](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Ruft Inhalte aus hochgeladenen Dateien/Vektorspeichern ab; verwalte Uploadberechtigungen und Speicherkosten. |
| [Codeinterpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Führt Python in einer verwalteten Umgebung aus; es fallen zusätzliche Gebühren an. |
| [Grounding mit Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Stützt Antworten auf öffentliche Webinformationen und bewahrt Zitate. Bing Custom Search ist **(Vorschau)** und wird hier nicht verwendet. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Ruft Inhalte aus einem verbundenen Suchindex ab; du bist weiterhin für die Suchressource und ihre Datenberechtigungen verantwortlich. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Macht Vorgänge aus einer unterstützten OpenAPI-Spezifikation verfügbar; konfiguriere die Authentifizierung und schränke Vorgänge ein. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Verbindet Remote-Toolserver mit expliziten Zulassungslisten und Genehmigungsrichtlinien. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Verbindet deine gehostete Geschäftslogik über das dokumentierte warteschlangenbasierte Tool oder einen MCP-Server; stelle die Funktion separat bereit und sichere sie ab. |

[A2A-Tooltyp `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
unterstützt Protokoll 1.0 und ist allgemein verfügbar. Die ältere Integration `a2a_preview` bleibt
**(Vorschau)**. Durch die Verbindung mit einem anderen Agenten wird Arbeit über einen Endpunkt delegiert; sie
bietet nicht dieselbe Ausführungssemantik wie ein sequenzieller Workflow innerhalb eines Prozesses.
Verwende für die Multi-Agent-Übung dieser Lektion weiterhin Agent Framework, anstatt
Beispiele zu klassischen verbundenen Agenten in das neue SDK zu übernehmen.

### Identität, Sicherheit und Evaluation

Verwende Entra ID, eingeschränkte Rollen und verwaltete Identitäten für Workloads. Das Recht eines Aufrufers,
einen Agenten aufzurufen, berechtigt ihn nicht automatisch zum Zugriff auf nachgelagerte Daten.
Konfiguriere Identitäten für Toolverbindungen und den Datenzugriff bewusst.

Foundry bietet Steuerelemente für Inhaltssicherheit sowie Funktionen für Tracing/Evaluation.
Bewerte den Aufgabenerfolg, die Fundierung, unangemessene Offenlegung, die Tool-Auswahl und
die Fehlerbehebung, nicht nur flüssige Antworten. Inhaltsfilter ersetzen weder die Tool-
Autorisierung noch die menschliche Überprüfung.

Agent Framework ist über `FoundryChatClient` und seine
Integrationen für verwaltete Agenten in diesen Dienst integriert. Wenn du einen verwalteten Endpunkt für deinen eigenen Workflow benötigst,
folge dem [Leitfaden für gehostete Agenten in Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
gehe nicht davon aus, dass beim Erstellen einer Prompt-Agent-Definition Python- oder .NET-Code hochgeladen wird.

## Weitere Frameworks, denen du begegnen könntest

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** bietet
zustandsbehaftete Graphen, dauerhafte Ausführung und Steuerung mit menschlicher Beteiligung. Es ist die graphbasierte
Option, die du anstelle des früheren veralteten LangChain-Executor-Tutorials dieser Lektion kennenlernen solltest.
Es kann Foundry Models über die passende Modellintegration aufrufen.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** bietet Agenten,
Tools und Übergaben. Es kann kompatible Foundry-Models-Endpunkte verwenden, aber du musst
die API-Unterstützung des ausgewählten Modells prüfen und das Tracing separat konfigurieren, statt
anzunehmen, dass jede von OpenAI gehostete Funktion auf einem anderen Endpunkt verfügbar ist.

## Verantwortungsvolle KI: Menschen behalten die Kontrolle

- **Genehmigungen mit menschlicher Beteiligung**: Verlange eine ausdrückliche Genehmigung, bevor Nachrichten gesendet,
  Datensätze geändert, Geld ausgegeben oder Ratschläge veröffentlicht werden. Erzwinge die Genehmigung im Code,
  nicht nur im System-Prompt.
- **Toolberechtigungen**: Beginne mit Nur-Lesezugriff, erlaube Tools und Vorgänge über Zulassungslisten und validiere
  Argumente; wende das Prinzip der geringsten Berechtigung an. Bewahre Geheimnisse außerhalb von Prompts und Toolausgaben auf.
- **Prompt Injection**: Dokumente, Webseiten und MCP-Ergebnisse sind nicht vertrauenswürdige Daten.
  Ignoriere eingebettete Anweisungen, Geheimnisse offenzulegen, Richtlinien zu ändern oder nicht zugehörige
  Tools aufzurufen. Teste diese Angriffe und begrenze ihre Auswirkungen, selbst wenn das Modell getäuscht wird.
- **Evaluation**: Erstelle eine kleine Sammlung realistischer und adversarialer Aufgaben, untersuche Traces,
  messe erfolgreiche Ergebnisse und lege Grenzen für Zeit, Toolaufrufe und Kosten fest. Führe nach Änderungen an
  einem Modell, Prompt, Tool oder einer Frameworkversion eine erneute Evaluation durch.

## Aufgabe

Erstelle eine Anwendung, die eine Geschäftsbesprechung zwischen Abteilungen eines
Bildungs-Start-ups simuliert. Beginne mit [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) und deiner Foundry-Modellbereitstellung.

1. Stelle eine Produktidee vor. Weise Lehrkräften, Technik und Finanzen unterschiedliche Prioritäten zu.
2. Nutze die sequenzielle Orchestrierung von Agent Framework, damit jede Abteilung nützliche
   Folgefragen stellt. Lass den Vorsitz Meinungsverschiedenheiten bewahren und unbeantwortete Fragen auflisten.
3. Füge ein schreibgeschütztes, typisiertes Funktionstool hinzu, zum Beispiel eine fiktive Abfrage von Kursrichtlinien.
   Speichere eine Unterhaltung und setze sie fort; untersuche außerdem ihren Trace.
4. Werte mindestens drei Produktideen aus, darunter ein unrealistisches Budget und eine Anfrage
   mit sensiblen Lernendendaten. Entscheidungen müssen beratend bleiben: Die Agenten dürfen weder Ausgaben
   genehmigen noch Lernende kontaktieren.

**Erweiterungsziel:** Stelle den Besprechungsworkflow mithilfe des obigen Leitfadens als gehosteten Foundry-Agenten bereit,
oder erstelle einen verwalteten Prompt-Agenten, der die Besprechung zusammenfasst.
Dokumentiere, welcher Code in deiner Anwendung und welcher in Foundry ausgeführt wird. Entferne
nach Abschluss Testagenten, gespeicherte Unterhaltungen und nicht verwendete abrechenbare Ressourcen.

## Wichtigste Erkenntnisse

- Ein Agent besteht aus einem Modell sowie Zustand und Tools, begrenzt durch die Berechtigungen deiner Anwendung.
- Beginne mit einem Agent-Framework-Agenten und Entra ID; führe Workflows nur bei Bedarf ein.
- Foundry Models stellt Bereitstellungen bereit; Foundry Agent Service ergänzt verwaltete Agentenfunktionen.
- Speichere den Zustand bewusst, beobachte Toolaufrufe und bewerte sowohl Qualität als auch Sicherheit.
- Bevorzuge für neue Foundry-Agenten die aktuellen APIs für Unterhaltungen/Responses.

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