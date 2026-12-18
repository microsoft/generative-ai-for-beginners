[![Video zur Lektion über KI-Agenten (vor diesem Update vom Dezember 2026 aufgezeichnet)](../../../translated_images/de/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# KI-Agenten entwickeln

## Einführung

KI-Agenten kombinieren ein Sprachmodell mit Tools und Gesprächsstatus. Statt nur
vorzuschlagen, was zu tun ist, kann ein Agent ein verfügbares Tool auswählen, dessen Ergebnis prüfen und
entscheiden, was als Nächstes zu tun ist. Sie als Entwickler entscheiden, welche Aktionen er ausführen darf.

Diese Lektion behandelt drei sich ergänzende Bausteine auf der Microsoft-Plattform:

- **Microsoft Agent Framework**: zum Erstellen und Orchestrieren von Agenten in Python oder .NET.
- **Foundry Agent Service**: ein verwalteter Dienst für Agentendefinitionen, Unterhaltungen und Tools.
- **Microsoft Foundry Models**: zum Entdecken und Bereitstellen der von Ihren Agenten aufgerufenen Modelle.

Das ursprüngliche Video stellt frühere Frameworks vor. Folgen Sie den nachstehenden Beispielen für die
aktuelle Implementierung. Produkt- und Paketinformationen wurden am **4. Dezember 2026**.

## Lernziele

Nach dieser Lektion können Sie:

- die **LLM + Status + Tools** Definition eines Agenten erläutern.
- einen Agenten mit Agent Framework und einem typisierten Funktionstool sowie Microsoft Entra-ID-Authentifizierung erstellen.
- den Gesprächsstatus beibehalten und mehrere Agenten koordinieren.
- zwischen dem Ausführen einer eigenen Agentenanwendung und der Verwendung von Foundry Agent Service wählen.
- das Verhalten von Agenten bewerten und Tools mit Berechtigungen und menschlicher Genehmigung schützen.

## Was sind KI-Agenten?

**KI-Agenten ermöglichen es großen Sprachmodellen (LLMs) Aufgaben auszuführen, indem sie ihnen Zugriff
auf Status und Tools geben.**

![Ein Agent kombiniert ein Sprachmodell, den Gesprächsstatus und Tools, um auf eine Anfrage eines Benutzers zu reagieren.](../../../translated_images/de/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Großes Sprachmodell** – Das Modell interpretiert eine Anfrage und schlägt die nächste Aktion vor.
Der Standardtext des Kurses verwendet `gpt-6-luna` (Azure-Version `2026-09-22`), bereitgestellt unter
einem Namen Ihrer Wahl. Die veröffentlichte Einstellung des Supports ist für den **11. März 2028**. Eine GA-Kennzeichnung
belegt weder die Verfügbarkeit in jeder Region noch die Kompatibilität mit Tools oder eine sechsmonatige Garantie.
Beachten Sie die [Überprüfung des Anbieter-Lebenszyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
und überprüfen Sie anschließend die Agententools und den Gesprächsstatus dieser Lektion mit Ihrer Bereitstellung.
Verwenden Sie Responses für Schlussfolgerungen mit Tools; Funktionsaufrufe über Chat Completions erfordern
`reasoning_effort="none"` für dieses Modell.

**Status** – Der Gesprächsverlauf, Tool-Ergebnisse und Anwendungsdaten liefern Kontext
für den nächsten Gesprächsschritt. Status ist nicht dasselbe wie Modelltraining und bleibt
nach einem Neustart des Prozesses nicht automatisch erhalten.

**Tools** – Funktionen, Suchdienste, APIs oder andere Agenten führen bestimmte Aufgaben aus.
Das Modell fordert einen Tool-Aufruf an; Ihre Anwendung oder der Dienst führt ihn aus.
Wenn Sie einem Modell ein Tool zur Verfügung stellen, erhält es dadurch nicht die Berechtigung, die Zugriffskontrollen Ihrer Anwendung zu umgehen.

## Wann sollten Agenten verwendet werden?

Agenten sind nützlich, wenn der nächste Schritt von Informationen abhängt, die während einer Aufgabe ermittelt werden.
Ein Lernassistent könnte Kursinformationen abrufen, Voraussetzungen für eine Lektion prüfen und
einem Lernenden eine klärende Frage stellen. Ein Support-Agent könnte ein Problem diagnostizieren und
ein Ticket entwerfen, das eine Person genehmigen kann.

Verwenden Sie normalen Code für eine feste Berechnung oder eine vorhersehbare Abfolge. Verwenden Sie Abruf und einen
einzigen Modellaufruf, wenn Sie nur eine auf Dokumenten basierende Antwort benötigen. Mehrere Agenten
erhöhen Latenz, Kosten und Fehleranfälligkeit: Beginnen Sie mit einem und fügen Sie nur bei einem klaren Grund weitere hinzu.

| Ihr Bedarf | Ein geeigneter Ausgangspunkt | Was Sie betreiben |
| --- | --- | --- |
| Benutzerdefinierte Python-//.NET-Logik, explizite Workflows und lokale Tools | Microsoft Agent Framework | Ihre Anwendung, Hosting, Statusspeicherung und Telemetrie |
| Verwaltete Agentendefinitionen, dienstseitige Tools und Unterhaltungen | Foundry Agent Service | Agentenkonfiguration, Zugriff, Auswertungen und verbundene Ressourcen; Foundry betreibt den Agentendienst |
| Eine vorhandene graphbasierte Anwendung oder ein anderes Ökosystem | Andere Frameworks, z. B. LangGraph | Ihre Anwendung und Framework-Integrationen; Foundry kann weiterhin Modelle bereitstellen |

Diese Optionen schließen einander nicht aus. Agent Framework kann Foundry Agent Service aufrufen,
und Agent-Framework-Code kann als von Foundry gehosteter Agent paketiert werden.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
bietet einen Modellkatalog von Microsoft, OpenAI und anderen Anbietern. Prüfen Sie die
Modellkarte auf Lizenz, Lebenszyklus, unterstützte APIs, Tool-Aufrufe, Regionen und Preise.
Gehen Sie nicht davon aus, dass ein Wechsel des Modellnamens das Agentenverhalten unverändert lässt.

### Ein Modell bereitstellen und authentifizieren

1. Folgen Sie der [Einrichtung des Kursanbieters](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   und dem [Foundry-Ressourcen-Schnellstart](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   um in Ihrem Azure-Abonnement eine Foundry-Ressource und ein Projekt zu erstellen.
2. Wählen Sie im [Foundry-Katalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   die `gpt-6-luna` Version `2026-09-22` aus und stellen Sie sie mit einer verfügbaren **Global Standard-** Bereitstellung bereit.
   Notieren Sie den **Bereitstellungsnamen**, und nicht nur die Modell-ID aus dem Katalog.
3. Kopieren Sie den **Projektendpunkt** von der Übersichtsseite/Ihres Projekts. Er sieht etwa so aus:
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Bitten Sie Ihren Administrator um die Zuweisung der Rolle **Foundry User** (Foundry-Benutzer) (früher **Azure AI User**) (Azure-AI-Benutzer)
   auf der entsprechenden Foundry-Ebene, um Modelle und Agenten aufzurufen. Zum Erstellen von Ressourcen oder Bereitstellungen sind zusätzliche
   Berechtigungen erforderlich; siehe die [Voraussetzungen des Schnellstarts](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Installieren Sie die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   und führen Sie `az login`aus. Wählen Sie anschließend mit `az account set --subscription <subscription-id>`.
   ausdrücklich das gewünschte Abonnement aus. `AzureCliCredential` Die Beispiele verwenden
   lokal. Bevorzugen Sie in Azure eine gezielt konfigurierte verwaltete Identität statt einer Entwicklersitzung der CLI.

> [!IMPORTANT]
> Foundry ist eine einfache Möglichkeit, Modelle auszuprobieren, **aber keine Zusage für kostenlose Inferenz**.
> Prüfen Sie vor dem Ausführen der Beispiele die Berechtigung für Testangebote, die Abrechnung des Abonnements, Modell- und Toolkosten sowie Kontingente.
> Legen Sie ein Budget fest und entfernen Sie nicht mehr benötigte Ressourcen.

### Bereitstellungsoptionen verstehen

**Serverless API** bedeutet, dass Microsoft die Inferenzinfrastruktur betreibt. Innerhalb dieser
Option berechnen **Standard-** Bereitstellungen die Kosten pro Token, während **Provisioned-** Bereitstellungen
Durchsatzkapazität reservieren. Globale, Datenzonen- und geografische Optionen beeinflussen,
wo die Inferenz verarbeitet wird. Für diese Übung ist bereitgestellte Kapazität normalerweise nicht erforderlich.
Verwaltete Computeressourcen sind eine separate Option für Modelle, die dedizierte Rechenressourcen benötigen.
Siehe den [Vergleich der Bereitstellungstypen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Die Version des Modellrouters**, Version `2025-11-18`ist allgemein verfügbar und wählt aus unterstützten zugrunde liegenden
Modellen aus. Sie ersetzt nicht die Prüfung der Tool-Kompatibilität oder die Bewertung der Ergebnisse.
Verwenden Sie für diese Lektion eine bestimmte Bereitstellung, damit Vergleiche leichter zu interpretieren sind.

> [!NOTE]
> **Bisher GitHub Models verwendet? So wechseln Sie.** Der Dienst wurde am
> **30. Juli 2026**, einschließlich seiner Inferenz-API eingestellt. Erstellen Sie ein Foundry-Projekt, stellen Sie ein
> Modell bereit, ersetzen Sie den Endpunkt und tauschen Sie das alte Modellzugriffstoken gegen eine Entra-ID-
> Authentifizierung aus. Entfernen Sie das alte Modellzugriffsgeheimnis aus Ihrer Umgebung.
> Siehe den [offiziellen Migrationsleitfaden](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Der folgende Abschnitt ist ein Migrationsvergleich, **kein ausführbares Beispiel für das alte Verfahren**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Das vollständige Beispiel für den [Modellzugriff](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) lädt `.env`und authentifiziert sich,
ruft das bereitgestellte Modell auf und schließt seine Clients. Projektendpunkte und Ressourcenendpunkte
sind unterschiedlich: Hängen Sie nicht einfach einen Projektpfad an einen Ressourcenendpunkt an.

**Alternative mit API-Schlüssel:** Vorhandene Kursbeispiele, die den Endpunkt einer Ressource verwenden, `/openai/v1/`
können einen Schlüssel aus `AZURE_INFERENCE_CREDENTIAL` an den OpenAI-Client übergeben.
Dies ist hier nicht die Standardeinstellung. Übergeben Sie keinen Schlüssel als Entra-Anmeldeinformation und gehen Sie nicht davon aus, dass ein
Ressourcenschlüssel Zugriff auf die Agentenverwaltungs-APIs des Projekts gewährt.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ist das Open-Source-Framework von Microsoft für Agenten und Multi-Agenten-Workflows in Python und
.NET. Es ist der empfohlene codeorientierte Einstiegspunkt von Microsoft für diese Lektion.
Das Framework wird in Ihrer Anwendung ausgeführt; durch seine Wahl werden weder Ihr
Code automatisch gehostet noch Ihr Status dauerhaft gespeichert.

### Diese Lektion einrichten

Verwenden Sie für eine neue Umgebung **Python 3.14.11** ; **Python 3.12** ist die Mindestversion des Kurses.
Installieren Sie die in dieser Lektion festgelegten Agent-Framework-Pakete in einer separaten virtuellen
Umgebung, statt sie mit den Abhängigkeiten des Kursstammverzeichnisses zu mischen.

Erstellen Sie unter `17-ai-agents`eine virtuelle Umgebung und aktivieren Sie sie gemäß den
[lokalen Einrichtungsanweisungen](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), führen Sie dann Folgendes aus:

```bash
python -m pip install -r python/requirements.txt
```

Kopieren Sie [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) nach `.env` **in das Verzeichnis dieser Lektion**, und legen Sie dann
`FOUNDRY_PROJECT_ENDPOINT` und `FOUNDRY_MODEL` auf den Projektendpunkt und den Bereitstellungsnamen fest
. Ein Modell-API-Schlüssel ist nicht erforderlich. Die Python-Skripte laden genau diese Datei, ohne
bereits vorhandene Umgebungsvariablen zu überschreiben.

Die Beispiele legen die Versionen von `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` und
`python-dotenv==1.2.4`fest. Prüfen Sie vor einem Upgrade das
[PyPI-Paket](https://pypi.org/project/agent-framework-foundry/1.16.2/)
und das [Upstream-Repository](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
; die Paketversionen sind nicht alle identisch.

### Ein einzelner Agent mit einem typisierten Funktionstool

Führen Sie das vollständige [Python-Beispiel](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

aus. Die `get_course_policy(topic: str) -> str` Funktion gibt eine kleine, deutlich gekennzeichnete
fiktive Bildungsrichtlinie zurück. Der `@tool` Dekorator, die Parameterannotation und der Docstring
beschreiben das Tool für das Modell. `FoundryChatClient` stellt über
`AzureCliCredential`; `Agent` eine Verbindung zu Ihrem Projekt her und verarbeitet die Tool-Aufruf-Schleife.

Dies ist ein schreibgeschütztes Tool mit festem Inhalt, kein aktueller Dienst für Schulrichtlinien.
Validieren Sie in einer echten Anwendung die Toolargumente und erzwingen Sie die Berechtigungen des angemeldeten Benutzers
innerhalb des Tools unabhängig von den Anweisungen des Modells.

Installieren Sie für das entsprechende .NET-Beispiel das **.NET 8 SDK oder höher**, und führen Sie dann im Verzeichnis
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

Ältere Tutorials nennen einen Gesprächscontainer *Thread*. In der aktuellen API von Agent
Framework ist es ein **AgentSession**. Verwenden Sie dieselbe Sitzung für mehrere Gesprächsschritte wieder; andernfalls hat eine
Rückfrage möglicherweise keinen Kontext.

Das Python-Beispiel erstellt mit `agent.create_session()`eine Sitzung und führt zwei Gesprächsschritte aus,
serialisiert sie mit `session.to_dict()` und stellt sie mit `AgentSession.from_dict()`.
wieder her. Führen Sie es erneut aus, um die gespeicherte Sitzung fortzusetzen. Das entsprechende .NET-Beispiel erstellt mit
`CreateSessionAsync()`eine Sitzung, serialisiert sie mit `SerializeSessionAsync()` und stellt sie mit
`DeserializeSessionAsync()`.

wieder her. Die Beispiele speichern den Status im ignorierten `.state` Verzeichnis der Lektion. Das ist eine
praktische Vereinfachung für den Unterricht, **kein Persistenzkonzept für mehrere Benutzer**. Schützen und verschlüsseln Sie
den Speicher für den Produktivbetrieb, legen Sie Aufbewahrungsfristen fest und prüfen Sie die Zugehörigkeit zum/Mandanten des Benutzers, bevor Sie
eine Unterhaltung fortsetzen. Eine lokale Sitzung verweist möglicherweise auf einen serverseitigen Verlauf; das Speichern
dieser Referenz ist keine unabhängige Sicherung der Dienstdaten.
Siehe die [Anleitung zur Sitzungsspeicherung](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP und gehostete Tools

Das [optionale Tool-Beispiel](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) zeigt zwei verschiedene Optionen:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code Interpreter** führt Python in einer vom Dienst verwalteten Umgebung aus, nicht auf Ihrem
Laptop. Damit lassen sich Statistiken berechnen oder Diagramme erstellen; für Tools fallen separate Kosten an.
Das Beispiel verwendet `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** stellt Tools über eine Standardschnittstelle bereit.
`FoundryChatClient.get_mcp_tool()` weist Foundry an, einen Remoteserver für MCP aufzurufen.
Das Beispiel erlaubt nur `microsoft_docs_search` auf dem öffentlichen Microsoft Learn-Server
und gestattet ausdrücklich die automatische Ausführung dieser schreibgeschützten Suche. Es
gewährt keinen Zugriff auf beliebige Tools oder private Daten. Ein Remoteserver für MCP muss weiterhin von
jemandem betrieben werden: Die Ausführung gehosteter *Tools* bedeutet nicht, dass Foundry jeden
MCP-Server eines Drittanbieters hostet.

Verlangen Sie bei Tools mit Nebenwirkungen eine Genehmigung und implementieren Sie vor der Ausführung den Genehmigungsablauf.
Verwenden Sie niemals eine pauschale automatische Genehmigung für einen nicht vertrauenswürdigen MCP-Server.
Siehe [gehostete MCP-Tools](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Multi-Agenten-Workflows

Die aktuellen Orchestrierungs-Builder für Python sind `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` und `GroupChatBuilder` in `agent_framework.orchestrations`.
Bei der sequenziellen Verarbeitung wird der Kontext entlang einer Pipeline weitergegeben; bei der gleichzeitigen Verarbeitung wird die Arbeit aufgeteilt
Arbeit; eine Übergabe überträgt die Kontrolle; ein Gruppenchat dient der gemeinsamen Diskussion.
Siehe das [Tutorial zum sequenziellen Workflow](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
bevor Sie komplexere Muster hinzufügen.

Das vollständige [Beispiel für eine Geschäftssitzung](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) verwendet einen sequenziellen
Workflow: zuerst die Leitung der Lehre, dann die technische Leitung und schließlich der Vorsitz. Alle Beteiligten sehen die
vorherige Diskussion, und der Vorsitz fasst offene Fragen zusammen, statt
so zu tun, als sei eine geschäftliche Entscheidung genehmigt worden.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### OpenTelemetry-Observability

Der Python-Agent und der Workflow rufen `configure_otel_providers()`auf. Um Traces zu untersuchen
setzen Sie lokal `ENABLE_CONSOLE_EXPORTERS=true` in der Lektion `.env`. Für einen Collector
konfigurieren Sie `OTEL_EXPORTER_OTLP_ENDPOINT` und die entsprechende Authentifizierung des Exporters.
Lassen Sie die Erfassung sensibler Inhalte deaktiviert: Prompts, Lerndaten und Tool-Ergebnisse
können personenbezogene Informationen enthalten.

Das Verbinden von Application Insights mit einem Foundry-Projekt **instrumentiert** Ihre
lokale Anwendung nicht automatisch. Konfigurieren Sie den Exporter Ihrer Anwendung so, dass er ihre
Traces sendet, und verwenden Sie die Foundry-Tracing-/Auswertung, um Tool-Auswahl, Fehler, Latenz,
Kosten und Antwortqualität zu untersuchen. Folgen Sie dem Leitfaden zur Observability für [Python und .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ist die verwaltete Plattform zum Erstellen, Bereitstellen und Betreiben von Agents. Ein **Prompt-
Agent** speichert eine versionierte Definition (aus Modell, Anweisungen und Tools) in Foundry.
Ein **gehosteter Agent** verpackt Ihren eigenen Code zur Ausführung auf von Foundry verwalteter Infrastruktur.
Ein **ephemerer Agent**, wie unser Beispiel mit Agent Framework behält seine Definition
in Ihrer Anwendung und ruft dabei die Responses-API des Foundry-Projekts auf.

Wählen Sie einen verwalteten Prompt-Agent, wenn ein Modell, Anweisungen und verwaltete Tools
ausreichen. Wählen Sie Ihren eigenen Agent-Framework-Prozess, wenn Sie benutzerdefinierte Anwendungs
logik, lokale Tools oder Kontrolle über das Hosting benötigen. Diese Wege können Modelle und
serverseitige Tools gemeinsam nutzen; es handelt sich nicht um konkurrierende SDKs.

### Einen Agent in einem Projekt erstellen

Öffnen Sie im Foundry-Portal Ihr Projekt und dessen Seite **Agents** , erstellen Sie einen Prompt-
Agent, wählen Sie Ihre Bereitstellung aus, fügen Sie Anweisungen hinzu und testen Sie ihn im Playground.
Fügen Sie nur die benötigten Tools und Verbindungen hinzu. Die Bezeichnungen im Portal können sich ändern; der
[Schnellstart für Prompt-Agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
enthält die aktuellen Schritte.

Das entsprechende SDK-Beispiel:

```bash
python python/managed_agent.py
```

Das [vollständige Beispiel](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) verwendet `AIProjectClient`,
`PromptAgentDefinition` sowie `project.agents.create_version()`. Es erstellt einen
eindeutig benannten Agent für die Lehre, leitet seinen Responses-Endpunkt ausdrücklich an die neue
Version weiter, führt zwei Gesprächsrunden aus und löscht anschließend die Unterhaltung, die Antworten und den temporären Agent
danach. Es stellt Ihr lokales Funktionstool nicht bereit:
lokaler Code muss beim Aufrufer verbleiben oder separat gehostet werden.

### Nachrichten und der Ausführungslebenszyklus

Für **neue Agents**, erstellen Sie eine Agent-Version, erstellen eine **Unterhaltung**, und übermitteln
Eingaben mit **Responses**. Eine Unterhaltung speichert Nachrichten und andere Elemente, einschließlich
Tool-Aufrufen/und Ergebnissen; eine Antwort stellt eine Ausführung und deren Ausgabe dar. Verwenden Sie die
Unterhaltungs-ID für eine Folgeaktion erneut. Eine Antwort, für die ein lokales Tool oder eine Genehmigung erforderlich ist, ist erst
vollständig, wenn der Aufrufer das angeforderte Ergebnis oder die Genehmigung bereitstellt.

Möglicherweise begegnen Ihnen weiterhin **Threads, Nachrichten und Runs** in *Foundry (Classic)*:
Erstellen Sie einen Thread, fügen Sie eine Nutzernachricht hinzu, erstellen Sie einen Run, behandeln Sie erforderliche Aktionen und
prüfen Sie den Abschluss/oder Fehler, bevor Sie die Nachrichten des Agents lesen. Mischen Sie diese
SDK-Objekte oder Aufrufe des Lebenszyklus nicht mit den aktuellen Beispielen für/Conversations und Responses.
Neue Entwicklungen folgen hier dem
[Schnellstart für die Responses-API des Projekts](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Integrierte Tools und Verbindungen

Die folgenden Tool-Varianten sind laut aktueller Dokumentation allgemein verfügbar (GA), sofern sie nicht ausdrücklich als
Vorschau gekennzeichnet sind. Prüfen Sie für jedes Tool die
Modell-/und Regionsanforderungen sowie die Berechtigungen für Verbindungen; dass der Dienst allgemein verfügbar ist,
bedeutet nicht, dass jede zugehörige Funktion allgemein verfügbar ist.

| Tool | Zweck und Verfügbarkeitsgrenze |
| --- | --- |
| [Dateisuche](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Informationen aus hochgeladenen Dateien/und Vektorspeichern abrufen; Uploadberechtigungen und Speicherkosten verwalten. |
| [Code Interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Python in einer verwalteten Umgebung ausführen; es fallen zusätzliche Gebühren an. |
| [Grounding with Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Antworten auf öffentliche Webinformationen stützen und Quellenangaben beibehalten. Bing Custom Search ist eine **(Vorschau)** und wird hier nicht verwendet. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Informationen aus einem verbundenen Suchindex abrufen; für die Suchressource und deren Datenberechtigungen sind weiterhin Sie verantwortlich. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Operationen aus einer unterstützten OpenAPI-Spezifikation bereitstellen; Authentifizierung konfigurieren und Operationen einschränken. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Remote-Toolserver mit expliziten Zulassungslisten und Genehmigungsrichtlinien verbinden. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Ihre gehostete Geschäftslogik über das dokumentierte warteschlangenbasierte Tool oder einen MCP-Server verbinden; die Funktion separat bereitstellen und absichern. |

[A2A-Tooltyp `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
unterstützt Protokoll 1.0 und ist allgemein verfügbar (GA). Die ältere `a2a_preview` Integration bleibt
**(eine Vorschau)**. Das Verbinden eines weiteren Agents delegiert Arbeit über einen Endpunkt hinweg; es
bietet nicht dieselbe Ausführungssemantik wie ein sequenzieller Workflow innerhalb eines Prozesses.
Führen Sie die Multi-Agent-Übung dieser Lektion in Agent Framework durch, anstatt
Beispiele für klassische verbundene Agents in das neue SDK zu übernehmen.

### Identität, Sicherheit und Auswertung

Verwenden Sie Entra ID, rollenbezogene Berechtigungen und verwaltete Identitäten für Workloads. Das Recht eines Aufrufers,
einen Agent aufzurufen, berechtigt nicht automatisch zum Zugriff auf nachgelagerte Daten.
Konfigurieren Sie die Identitäten der Tool-Verbindungen und den Datenzugriff bewusst.

Foundry bietet Inhaltsicherheitskontrollen, Tracing- und/Auswertungsfunktionen.
Bewerten Sie den Aufgabenerfolg, die Fundierung, unangemessene Offenlegung, die Tool-Auswahl und die
Fehlerbehebung, nicht nur flüssige Antworten. Inhaltsfilter ersetzen weder die Tool-
Autorisierung noch die menschliche Prüfung.

Agent Framework lässt sich über `FoundryChatClient` und seine
Integrationen für verwaltete Agents in diesen Dienst einbinden. Wenn Sie einen verwalteten Endpunkt für Ihren eigenen Workflow benötigen,
folgen Sie dem [Leitfaden für gehostete Agents in Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
und nehmen Sie nicht an, dass beim Erstellen einer Prompt-Agent-Definition Python- oder .NET-Code hochgeladen wird.

## Weitere Frameworks, denen Sie begegnen könnten

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** bietet
zustandsbehaftete Graphen, dauerhafte Ausführung und Kontrolle mit menschlicher Beteiligung. Es ist die graphbasierte
Alternative, die Sie anstelle des früheren Legacy-Tutorials zum LangChain-Executor dieser Lektion kennenlernen können.
Es kann Foundry Models über die entsprechende Modellintegration aufrufen.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** bietet Agents,
Tools und Übergaben. Es kann kompatible Foundry-Models-Endpunkte verwenden, aber Sie müssen
die API-Unterstützung des ausgewählten Modells prüfen und das Tracing separat konfigurieren, statt
davon auszugehen, dass jede von OpenAI gehostete Funktion auf einem anderen Endpunkt verfügbar ist.

## Verantwortungsvolle KI: Menschen behalten die Kontrolle

- **Genehmigungen mit menschlicher Beteiligung**: erfordern eine ausdrückliche Genehmigung, bevor Nachrichten gesendet,
  Datensätze geändert, Geld ausgegeben oder Ratschläge veröffentlicht werden. Setzen Sie die Genehmigung im Code durch,
  nicht nur im System-Prompt.
- **Tool-Berechtigungen**: sollten zunächst schreibgeschützt sein; erstellen Sie Zulassungslisten für Tools und Operationen, validieren Sie
  Argumente und wenden Sie das Prinzip der geringsten Berechtigung an. Bewahren Sie Geheimnisse außerhalb von Prompts und Tool-Ausgaben auf.
- **Prompt Injection**: Dokumente, Webseiten und MCP-Ergebnisse sind nicht vertrauenswürdige Daten.
  Ignorieren Sie eingebettete Anweisungen, Geheimnisse offenzulegen, Richtlinien zu ändern oder sachfremde
  Tools aufzurufen. Testen Sie diese Angriffe und begrenzen Sie ihre Auswirkungen, selbst wenn das Modell getäuscht wird.
- **Auswertung**: Erstellen Sie eine kleine Sammlung realistischer und adversarialer Aufgaben, untersuchen Sie Traces,
  messen Sie erfolgreiche Ergebnisse und legen Sie Zeit-/Tool-Aufruf-/und Kostenlimits fest. Bewerten Sie erneut, nachdem Sie
  ein Modell, einen Prompt, ein Tool oder eine Framework-Version geändert haben.

## Aufgabe

Erstellen Sie eine Anwendung, die eine Geschäftssitzung zwischen Abteilungen eines
Bildungs-Start-ups simuliert. Beginnen Sie mit [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) und Ihrer Foundry-Modellbereitstellung.

1. Stellen Sie eine Produktidee vor. Geben Sie den Bereichen Lehre, Technik und Finanzen unterschiedliche Prioritäten.
2. Verwenden Sie die sequenzielle Orchestrierung von Agent Framework, damit jede Abteilung nützliche
   Rückfragen stellt. Lassen Sie den Vorsitz Meinungsverschiedenheiten festhalten und offene Fragen auflisten.
3. Fügen Sie ein schreibgeschütztes, typisiertes Funktionstool hinzu, zum Beispiel eine fiktive Abfrage zu Kursrichtlinien.
   Speichern Sie eine Unterhaltung, setzen Sie sie fort und untersuchen Sie ihren Trace.
4. Bewerten Sie mindestens drei Vorschläge, darunter ein unrealistisches Budget und eine Anfrage
   mit sensiblen Lerndaten. Die Entscheidungen müssen beratenden Charakter behalten: Die Agents dürfen weder
   Ausgaben genehmigen noch Lernende kontaktieren.

**Zusatzaufgabe:** Stellen Sie den Sitzungsworkflow als gehosteten Agent in Foundry bereit, indem Sie den
obigen Hosting-Leitfaden verwenden, oder erstellen Sie einen verwalteten Prompt-Agent, der die Sitzung zusammenfasst.
Dokumentieren Sie, welcher Code in Ihrer Anwendung und welcher in Foundry ausgeführt wird. Entfernen Sie
nach Abschluss Test-Agents, gespeicherte Unterhaltungen und nicht verwendete kostenpflichtige Ressourcen.

## Wichtigste Erkenntnisse

- Ein Agent besteht aus einem Modell, Zustand und Tools und wird durch die Berechtigungen Ihrer Anwendung begrenzt.
- Beginnen Sie mit einem einzelnen Agent Framework-Agent und Entra ID; führen Sie Workflows erst bei Bedarf ein.
- Foundry Models stellt Bereitstellungen bereit; Foundry Agent Service ergänzt verwaltete Agent-Funktionen.
- Speichern Sie den Zustand bewusst, beobachten Sie Tool-Aufrufe und bewerten Sie sowohl Qualität als auch Sicherheit.
- Bevorzugen Sie die aktuellen/Conversations- und Responses-APIs für neue Foundry-Agents.

## Weiterlernen

- [KI-Agents für Einsteiger](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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