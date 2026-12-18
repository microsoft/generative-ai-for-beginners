# Einen LLM-Anbieter auswählen und konfigurieren 🔑

Aufgaben **können** ebenfalls für eine oder mehrere Large Language Model (LLM) Bereitstellungen über einen unterstützten Dienstanbieter wie OpenAI, Azure oder Hugging Face eingerichtet werden. Diese stellen einen _gehosteten Endpunkt_ (API) bereit, auf den wir mit den richtigen Anmeldedaten programmgesteuert zugreifen können (API-Schlüssel oder Token). In diesem Kurs besprechen wir folgende Anbieter:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) mit einer Vielzahl von Modellen, darunter die zentrale GPT-Reihe.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) für OpenAI-Modelle mit Fokus auf Enterprise-Einsatzbereitschaft
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) für Modelle von OpenAI, Meta, Mistral, Cohere, Microsoft und weiteren Anbietern; je nach Unterstützung durch den Endpunkt mit Microsoft Entra ID oder einem Ressourcen-API-Schlüssel authentifiziert
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) für Open-Source-Modelle und Inferenzserver
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) oder [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) für die Inferenz auf dem Gerät nach dem ersten Herunterladen, mit separaten Prüfungen der Modell/Laufzeitunterstützung

**Für diese Übungen benötigen Sie eigene Konten**. Die Aufgaben sind optional. Sie können also je nach Interesse einen, alle oder keinen der Anbieter einrichten. Einige Hinweise zur Registrierung:

| Registrierung | Kosten | API-Schlüssel | Playground | Kommentare |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Preise](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektbasiert](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [No-Code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Mehrere Modelle verfügbar |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Preise](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK-Schnellstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio-Schnellstart](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Zugriff muss im Voraus beantragt werden](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Preise](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekteinrichtung](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-Abonnement erforderlich; prüfen Sie die Modell/Tool-Gebühren, Testberechtigung und Kontingente |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Preise](https://huggingface.co/pricing) | [Zugriffstoken](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat bietet nur eine begrenzte Modellauswahl](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Wird auf Ihrem Gerät ausgeführt; Hardware/Speicherplatz erforderlich | Nicht erforderlich | [Lokale CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Vorschau; Offline-Inferenz nach dem Herunterladen, keine Gleichwertigkeit mit Cloud-APIs |
| | | | | |

Folgen Sie den nachstehenden Anweisungen, um _dieses Repository für die Verwendung mit verschiedenen Anbietern zu_ konfigurieren. Aufgaben, die einen bestimmten Anbieter voraussetzen, sind im Dateinamen mit einem dieser Tags gekennzeichnet:

- `aoai` - erfordert Azure OpenAI-Endpunkt und -Schlüssel
- `oai` - erfordert OpenAI-Endpunkt und -Schlüssel
- `hf` - erfordert Hugging Face-Token
- `githubmodels` - veraltetes Dateinamenspräfix; diese Beispiele verwenden Microsoft Foundry Models. Für die meisten ist ein Schlüssel erforderlich; das eigenständige Python-Rezeptskript aus Lesson 06 unterstützt auch Entra ID.

Sie können einen, keinen oder alle Anbieter konfigurieren. Zugehörige Aufgaben schlagen einfach fehl, wenn Anmeldedaten fehlen.

## Überprüfung des Modelllebenszyklus

Prüfen Sie vor der Bereitstellung, ob Ihr ausgewähltes Modell für den benötigten Zeitraum verfügbar bleibt. **Die Einstellung** kann neue Lernende daran hindern, ein Modell bereitzustellen, selbst wenn vorhandene Bereitstellungen weiterhin funktionieren; bei der **Außerbetriebnahme** wird die Inferenz eingestellt. Diese Überprüfung wurde am **11. Dezember 2026** für einen Lernzeitraum bis zum **11. Juni 2027**.

Die nachstehenden Entscheidungen beruhen auf derzeit veröffentlichten Informationen und sind keine Zusicherung, dass Anbieter keine neuen Ankündigungen machen werden. Azure und OpenAI direkt haben unterschiedliche Zeitpläne. Prüfen Sie die genaue Modell **version**, Hostingdienst, Region und Bereitstellungstyp (also die Art und Weise, wie Azure Ihr Modell bereitstellt und abrechnet), statt sich allein auf einen Modellnamen zu verlassen.

| Beispielpfad | Auswahl oder bestehende Einschränkung | Ergebnis der Überprüfung |
| --- | --- | --- |
| Azure/Foundry-Text, Responses API | `gpt-6-luna`, Version `2026-09-22` | **Lebenszykluszeitraum gemäß Standardrichtlinie unterstützt; begrenzte Live-Textprüfungen bestanden.** Der verifizierte GA-Start am **22. September 2026** und die zwölfmonatige Azure-Richtlinie ergeben eine **aus der Richtlinie abgeleitete Grenze für die Einstellung am 22. September 2027**. Die separate geplante Außerbetriebnahme ist am **11. März 2028**, und wird durch den Zeitplan und die Models API bestätigt. Beide Termine liegen nach dem Stichtag der Überprüfung; Lebenszyklusdaten bestätigen nicht die Eignung eines vollständigen Labs. Siehe den Umfang der Smoke-Tests weiter unten. |
| Temperaturübungen, Lessons 04/06 | `gpt-6-luna` über Chat Completions | Legen Sie `reasoning_effort="none"` fest und verwenden Sie `max_completion_tokens`. Sampling-Steuerungen bleiben Teil der Übung; dies ist keine allgemeingültige Regel für alle Reasoning-Modelle. |
| Direkter OpenAI-Text, Responses API | `gpt-6-luna` | Aktiv, ohne angekündigte Abschaltung im geprüften Zeitplan; dies allein **bestätigt keine sechs Monate ohne Einstellung**. OpenAI direkt `gpt-5-mini` wird am **11. Dezember 2026**, abgeschaltet, anders als laut Azure-Zeitplan. |
| Azure-Embeddings, einschließlich Lesson 20 | `text-embedding-3-small`, Version `1` | Derzeit GA; geplante Außerbetriebnahme am **9. Februar 2028** unterstützt den Inferenzzeitraum für Abonnements, die das Modell bereitstellen, solange sie dazu berechtigt sind. **Die Verfügbarkeit für neue Abonnements während des gesamten Lernzeitraums ist nicht verifiziert.** Ein späterer Termin für die Außerbetriebnahme verlängert den Zugriff für Neukunden nicht. Verwenden Sie eine Bereitstellung und übereinstimmende Dimensionen für Dokumente und Abfragen; erstellen Sie bei einem Modellwechsel alle gespeicherten Vektoren und Indizes neu. |
| Bildgenerierung, Lesson 09 | Python/TypeScript: `gpt-image-2.5-flare` über die v1 Images API | **Für den strikten Lebenszykluszeitraum nicht geeignet; nur Offline-Migration.** Im Azure-Zeitplan ist Version `2026-09-09` mit der Außerbetriebnahme am **9. September 2027**, aufgeführt, während die API-Referenz den Snapshot `2026-09-08`angibt; diese Angaben sind nicht austauschbar. Im geprüften regionalen Katalog der Ressource wurde kein Flare-Eintrag gefunden. OpenAI direkt führt den Snapshot `gpt-image-2.5-flare-2026-09-08` ohne angekündigte Abschaltung auf, aber für Bildmodelle gilt lediglich eine Mindestankündigungsfrist von drei Monaten für die Außerbetriebnahme. Der .NET-SDK-Pfad ist weiterhin nicht validiert. |
| SFT-Training, Lesson 18 | Vorhandene `gpt-4.1-mini` Übung | **Nicht geeignet.** Das Fine-Tuning im Self-Service-Angebot von OpenAI direkt wird am **15. Dezember 2026**. Azure gibt an, dass das Training frühestens am **14. April 2027** (für bestehende Kunden) und die Außerbetriebnahme feinabgestimmter Bereitstellungen am **14. Oktober 2027**; eingestellt wird; das sind unterschiedliche Zusicherungen. Ein reines Inferenzmodell ist kein Ersatz für SFT. |
| Mistral-Generierung, Lesson 20 | Vorhandene Übungen mit Mistral Small/und Large | **Nicht geeignet.** `mistral-small-2503` ist veraltet und wird am **15. Februar 2027**. `Mistral-Large-3` außer Betrieb genommen; es befindet sich in der Vorschau und hat kein veröffentlichtes Datum für die Außerbetriebnahme. Der vorgeschlagene Ersatz Small verwendet verwaltete Compute-Ressourcen und ist kein verifizierter direkter Ersatz. |
| Gehostete Meta-Inferenz, Lesson 21 | Vorhandene Angebote für Llama 3.3/4 | **Nicht geeignet.** Diese gehosteten Angebote werden am **3. Februar 2027**. außer Betrieb genommen. Meta durch einen anderen Herausgeber zu ersetzen, würde das Ziel der Lektion verändern. |
| Weitere Beispiele aus dem gehosteten Katalog | Phi-4-Familie; Cohere-v3-Embeddings | **Keine Alternativen für diesen Zeitraum.** Gehostete Phi-4-Angebote werden am **17. Januar 2027**; Cohere-v3-Embedding-Angebote werden am **15. Februar 2027**. außer Betrieb genommen. Diese Daten gelten nicht für lokal heruntergeladene Gewichte. |
| Heruntergeladene Modelle/Tokenizers, Lesson 19 und lokale Teile von Lesson 20/21 | Lokale Gewichte und Tokenizer-Dateien | Die Außerbetriebnahme eines gehosteten Angebots **nimmt** diese Downloads nicht außer Betrieb. Prüfen Sie Lizenz, Hardware und lokale Laufzeitumgebung separat; die fortgesetzte Verfügbarkeit der Downloads wird hier nicht bestätigt. |
| Foundry Local, Diagnose aus Lesson 19 | CLI `0.14.0`, zwischengespeicherte `Phi-4-mini-instruct-generic-cpu:5` | CLI- und OpenAI-SDK-Textanfragen lieferten nichtleere Antworten. **Eine Freigabe für sechs Monate Support ist weiterhin nicht möglich:** Die CLI/REST API befindet sich in der Vorschau, und laut Dokumentation sind Breaking Changes ohne Vorankündigung möglich. Dies belegt den heutigen Textpfad, ist aber keine Zusicherung zum Lebenszyklus und keine Validierung der gesamten Lektion. |

Zum Vergleich: Azure `gpt-5-mini` Version `2025-08-07` ist derzeit GA; die
geplante Außerbetriebnahme der Inferenz ist am **13. Juli 2027**. Dieses Datum liegt nach dem Stichtag,
legt aber nicht fest, wann die Einstellung für Neukunden beginnt. OpenAI direkt
hat die Einstellung von `gpt-5-mini` / `gpt-5-mini-2025-08-07` am **11. Juni 2026**
angekündigt und führt die Abschaltung am **11. Dezember 2026**. auf. Keiner der beiden Zeitpläne kann
den anderen ersetzen. Für aktive Allzweckmodelle von OpenAI gilt eine Mindestankündigungsfrist von sechs Monaten für die
Außerbetriebnahme, vorbehaltlich Ausnahmen aufgrund von Sicherheits- und/Compliance-Anforderungen; dies ist keine Zusicherung,
dass keine Einstellung angekündigt wird.

Bei der ersten schreibgeschützten Prüfung wurden keine Modellbereitstellungen gefunden. Nach separater Genehmigung bestanden
**7 Text- und 4 Embedding-Anfragen** begrenzte Live-Prüfungen mit temporären
Azure- `gpt-6-luna` und `text-embedding-3-small` Bereitstellungen. Eine **Smoke-Prüfung** ist ein
kleiner, zeitlich begrenzter Test ausgewählter Verhaltensweisen und kein vollständiger Durchlauf einer Lektion. Beide
temporären Bereitstellungen wurden nach dem Test gelöscht.

Bei diesen Prüfungen kamen das schlüssellose Rezept aus Lesson 06, ausgewählte Hilfsfunktionen aus Lesson 04
und der Embedding-Vergleich aus Lesson 08 sowie kleine Chat/Funktions-API-Sonden zum Einsatz.
Sie **validieren** nicht alle Pfade eines Beispiels, vollständige Notebooks, TypeScript
Beispiele oder den gesamten Kurs. Bei den Prüfungen der Notebook-Hilfsfunktionen wurde ein vom Test-Runner bereitgestellter Entra-ID-Client verwendet, nicht die schlüsselbasierten Einrichtungsschritte in den Zellen. Schlüsselbasierte Einrichtungen
bleiben mit Ressourcen, bei denen API-Schlüssel deaktiviert sind, inkompatibel, sofern sie nicht separat
angepasst werden. Halten Sie echte Konto-, Ressourcen- und Endpunktdetails privat, wenn Sie
Ergebnisse
weitergeben.

Verwenden Sie gemeinsam den [Außerbetriebnahmezeitplan von Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [und die Lebenszyklusrichtlinie](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), sowie die [Einstellungen bei OpenAI direkt](https://developers.openai.com/api/docs/deprecations) . Die Standardrichtlinie von Azure sieht den Beginn der Einstellung nach 12 Monaten und die Außerbetriebnahme nach 18 Monaten vor, vorbehaltlich anbieterspezifischer Ausnahmen. Berechnen Sie kein genaues Einstellungsdatum aus einer Modellversionszeichenfolge und nehmen Sie nicht an, dass ein späterer Termin für die Außerbetriebnahme den Zugriff für Neukunden verlängert.

Für Azure Luna bestätigt die [offizielle Ankündigung des GA-Starts](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) den **22. September 2026** unabhängig von der Versionszeichenfolge. Zwölf Monate gemäß der Richtlinie ergeben den **22. September 2027**. Dies ist eine aus der Richtlinie abgeleitete Grenze und kein separat veröffentlichtes, modellspezifisches Einstellungsdatum. Lassen Sie das geplante Datum der Außerbetriebnahme am **11. März 2028** separat stehen, statt es neu zu berechnen. Zusicherungen gemäß der Standardrichtlinie reichen für die Planung dieser Überprüfung aus; regionale Kapazitätsbeschränkungen oder außergewöhnliche, sicherheitsbedingte Außerbetriebnahmen schließen sie nicht aus.

Azure definiert einen Bestandskunden auf der Ebene des **Abonnements und der exakten Modellversion** : Dieses Abonnement muss die Version bereits bereitgestellt haben. Ein neues Abonnement im selben Mandanten erhält keinen Zugriff aufgrund des bestehenden Abonnements. Das ist bei Embeddings wichtig: Die Bereitstellung der derzeit zugelassenen Version ermöglicht ihre weitere Nutzung bis zur geplanten Außerbetriebnahme, legt aber nicht fest, ab wann ein neues Abonnement zukünftiger Lernender die Version erstmals bereitstellen kann.

• **Überprüfen Sie Ihre Bereitstellung**: Prüfen Sie `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` und die SKU jedes `deprecationDate` in der [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). Die [API-Zuordnung in der vollständigen Lebenszyklusrichtlinie](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) definiert ausdrücklich `GenerallyAvailable` als GA, `Deprecating` als veraltet, aber weiterhin für bestehende Kunden verfügbar, und `Deprecated` als außer Betrieb genommen. Lesen Sie Status und Daten gemeinsam: `deprecation.inference` ist die Grenze für die Außerbetriebnahme der Inferenz, nicht der Beginn der Einstellung für Neukunden. Vergleichen Sie die Angaben mit dem aktuellen Zeitplan und unterscheiden Sie zwischen veröffentlichten Daten, aus der Richtlinie abgeleiteten Grenzen und ungeklärten Terminen.
• **Prüfen Sie die Anfrage**: Bestätigen Sie [die Unterstützung von Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [für Reasoning- und Sampling-Parameter](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)sowie die [Migrationshinweise zu GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). In unseren kurzen Beispielen mit begrenztem Token-Budget ist Reasoning deaktiviert, damit das kleine Budget sichtbaren Text erzeugen kann. Ersetzen Sie `max_tokens` nicht durch `max_output_tokens`.
• **Probieren Sie ein kleines Beispiel aus**: Testen Sie repräsentative Prompts, Funktionsaufrufe, Embeddings und Bildausgaben mit Ihrer eigenen Bereitstellung, bevor Sie eine ganze Lektion ausführen. Lokale Syntax- oder Mock-Anfragetests können weder die Dienstverfügbarkeit noch die Antwortqualität oder Kosten belegen. Die [GPT-6-Luna-Modellkarte](https://developers.openai.com/api/docs/models/gpt-6-luna) beschreibt das Modell als kosteneffiziente Option; prüfen Sie die tatsächlichen Preise und Kontingente Ihres Anbieters.
• **Halten Sie Konfigurationen privat**: Legen Sie echte Schlüssel und Endpunkte nur in Ihrer ignorierten `.env`ab. Verwenden Sie Platzhalter in Quellcode, Screenshots und Notebook-Ausgaben. Überprüfen Sie die Lebenszyklusdaten vor jedem Kursdurchlauf erneut und beachten Sie die Mitteilungen des Anbieters.

## Erstellen Sie die `.env` Datei

Wir gehen davon aus, dass Sie die obigen Hinweise bereits gelesen, sich beim entsprechenden Anbieter registriert und die erforderlichen Authentifizierungsdaten (API_KEY oder das Token)erhalten haben. Für Azure OpenAI gehen wir außerdem davon aus, dass Sie über eine gültige Bereitstellung eines Azure OpenAI Service (Endpunkts) mit mindestens einem für Chatvervollständigungen bereitgestellten GPT-Modell verfügen.

Als Nächstes konfigurieren Sie Ihre **lokalen Umgebungsvariablen** wie folgt:

1. Suchen Sie im Stammverzeichnis nach einer `.env.copy` Datei, deren Inhalt etwa so aussieht:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Kopieren Sie diese Datei mit dem folgenden Befehl nach `.env` Diese Datei ist _in .gitignore aufgeführt und_, schützt Geheimnisse.

   ```bash
   cp .env.copy .env
   ```

3. Tragen Sie die Werte ein, indem Sie die Platzhalter auf der rechten Seite von (ersetzen `=`) wie im nächsten Abschnitt beschrieben.

4. (Option) Wenn Sie GitHub Codespaces verwenden, können Sie Umgebungsvariablen als _Codespaces-Secrets_ speichern, die diesem Repository zugeordnet sind. In diesem Fall müssen Sie keine lokale .env-Datei einrichten. **Beachten Sie jedoch, dass diese Option nur funktioniert, wenn Sie GitHub Codespaces verwenden..** Wenn Sie stattdessen Docker Desktop verwenden, müssen Sie weiterhin die .env-Datei einrichten.

## Füllen Sie die `.env` Datei aus

Werfen wir einen kurzen Blick auf die Variablennamen, um zu verstehen, wofür sie stehen:

| Variable  | Beschreibung  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Dies ist das Benutzerzugriffstoken, das Sie in Ihrem Profil eingerichtet haben. |
| OPENAI_API_KEY | Dies ist der Autorisierungsschlüssel für die Nutzung des Dienstes mit Nicht-Azure-OpenAI-Endpunkten. |
| OPENAI_IMAGE_MODEL | Optionaler Überschreibungswert für den Bild-Snapshot im direkten OpenAI-Skript; prüfen Sie dessen Lebenszyklus getrennt von Azure. |
| AZURE_OPENAI_API_KEY | Dies ist der Autorisierungsschlüssel für die Nutzung dieses Dienstes. |
| AZURE_OPENAI_ENDPOINT | Dies ist der bereitgestellte Endpunkt für eine Azure-OpenAI-Ressource. |
| AZURE_OPENAI_DEPLOYMENT | Dies ist der _Textgenerierungs-_ Modellbereitstellungsendpunkt. |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Dies ist der _Texteinbettungs-_ Modellbereitstellungsendpunkt. |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Dies ist der separate _Bildgenerierungs-_ Bereitstellungsname, der von Lektion 09 verwendet wird. |
| AZURE_INFERENCE_ENDPOINT | Dies ist der Basisendpunkt Ihrer Microsoft-Foundry-Ressource. (z. B. `https://<resource-name>.services.ai.azure.com`), wird für Microsoft Foundry Models verwendet. Die Beispiele hängen `/openai/v1/` daran an |
| AZURE_INFERENCE_CREDENTIAL | Ressourcen-API-Schlüssel für schlüsselbasierte Microsoft-Foundry-Beispiele, nur sofern zulässig |
| AZURE_INFERENCE_AUTH | Nur das eigenständige Python-Beispiel aus Lektion 06 liest diese optionale Einstellung: `key` (Standard) oder `entra`. Sie wirkt sich nicht auf andere Notebooks oder Apps aus. |
| AZURE_INFERENCE_CHAT_MODEL | Bereitstellungsname für die Temperaturübungen und das eigenständige Rezeptskript aus Lektion 06, das `gpt-6-luna` ohne aktiviertes Reasoning verwendet |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Bereitstellungsname für Einbettungen in Lektion 20; verwenden Sie dasselbe Modell für Dokumente und Abfragen. |
| | |

Hinweis: Die Azure-OpenAI-Bereitstellungsvariablen halten Text-, Einbettungs- und Bildmodelle getrennt. Befolgen Sie beim Festlegen die Vorgaben der jeweiligen Aufgabe zu Modell und Lebenszyklus; eine Textbereitstellung kann keine Bilder generieren.

## Azure OpenAI konfigurieren: über das Portal

> **Hinweis:** Azure OpenAI Service ist jetzt Teil von [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Ressourcen und Bereitstellungen werden weiterhin im Azure-Portal angezeigt, aber die tägliche Modellverwaltung – (Bereitstellungen, Playground und Überwachung –) findet jetzt im Foundry-Portal statt und nicht mehr im früheren eigenständigen „Azure OpenAI Studio“.

Die Azure-OpenAI-Endpunkt- und Schlüsselwerte finden Sie im [Azure-Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) , beginnen wir also dort.

1. Rufen Sie das [Azure-Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. auf. Klicken Sie auf die Option **Schlüssel und Endpunkt** in der Seitenleiste (im linken).
1. Klicken Sie auf **Schlüssel anzeigen** – Folgendes sollte angezeigt werden: KEY 1, KEY 2 und Endpoint.
1. Verwenden Sie den Wert KEY 1 für AZURE_OPENAI_API_KEY
1. Verwenden Sie den Wert Endpoint für AZURE_OPENAI_ENDPOINT

Als Nächstes benötigen wir die Endpunkte für die bereitgestellten spezifischen Modelle.

1. Klicken Sie auf die Option **Modellbereitstellungen** im linken (Seitenmenü) der Azure-OpenAI-Ressource.
1. Klicken Sie auf der Zielseite auf **Zum Microsoft-Foundry-Portal wechseln** (oder **Bereitstellungen verwalten**, je nach Ressourcentyp.)

Dadurch gelangen Sie zum Microsoft-Foundry-Portal, wo wir die übrigen unten beschriebenen Werte finden.

## Azure OpenAI konfigurieren: über das Microsoft-Foundry-Portal

1. Navigieren Sie zum [Microsoft-Foundry-Portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **über Ihre Ressource,** wie oben beschrieben.
1. Klicken Sie auf die Registerkarte **Bereitstellungen** in der (linken Seitenleiste,) um die derzeit bereitgestellten Modelle anzuzeigen.
1. Wenn das gewünschte Modell nicht bereitgestellt ist, verwenden Sie **Modell bereitstellen** und stellen Sie es aus dem [Modellkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. bereit. Sie benötigen ein _Textgenerierungs-_ Modell. Verwenden Sie **gpt-6-luna**, in der Version **2026-09-22**, nachdem Sie die obigen Lebenszyklusprüfungen abgeschlossen haben.
1. Sie benötigen ein _Texteinbettungs-_ Modell. Wir empfehlen **text-embedding-3-small**

Aktualisieren Sie nun die Umgebungsvariablen entsprechend dem verwendeten _Bereitstellungsnamen_ . Dieser entspricht normalerweise dem Modellnamen, sofern Sie ihn nicht ausdrücklich geändert haben. Beispielsweise könnte der Eintrag so aussehen:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Vergessen Sie nicht, die .env-Datei anschließend zu speichern.**. Sie können die Datei nun schließen und zu den Anweisungen zum Ausführen des Notebooks zurückkehren.

## OpenAI konfigurieren: über das Profil

Ihren OpenAI-API-Schlüssel finden Sie in Ihrem [OpenAI-Konto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Falls Sie noch keines haben, können Sie ein Konto erstellen und einen API-Schlüssel anlegen. Sobald Sie den Schlüssel haben, können Sie damit die `OPENAI_API_KEY` Variable in der `.env` Datei befüllen.

## Hugging Face konfigurieren: über das Profil

Ihr Hugging-Face-Token finden Sie in Ihrem Profil unter [Zugriffstoken](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Veröffentlichen oder teilen Sie diese nicht. Erstellen Sie stattdessen ein neues Token für dieses Projekt und kopieren Sie es in die `.env` Datei unter der `HUGGING_FACE_API_KEY` Variable. _Hinweis:_ Technisch gesehen ist dies kein API-Schlüssel, sondern wird zur Authentifizierung verwendet. Aus Gründen der Einheitlichkeit behalten wir jedoch diese Benennung bei.

## Microsoft Foundry Models konfigurieren: über das Portal

> **Hinweis:** Microsoft Foundry Models bietet einen katalog mit Modellen verschiedener Anbieter. Die Nutzung ist nicht unbedingt kostenlos: Prüfen Sie Abrechnungsbedingungen, Modellpreise und Kontingente. Die vorhandenen Kursbeispiele verwenden das standardmäßige OpenAI-SDK über den `/openai/v1/` Endpunkt einer Ressource.

1. Rufen Sie [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) auf und erstellen Sie (ein neues oder öffnen Sie) ein Foundry-Projekt.
1. Durchsuchen Sie den [Modellkatalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) und stellen Sie `gpt-6-luna` die Version `2026-09-22` in einer unterstützten Region und mit einem unterstützten Bereitstellungstyp bereit.
1. Kopieren Sie die **Basis-URL der Ressource** für `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, ohne `/models` oder `/api/projects/...`.
1. Für ein schlüsselbasiertes Beispiel beschaffen Sie den Ressourcenschlüssel nur, wenn Ihre Organisation die lokale/Schlüsselauthentifizierung zulässt, und legen Sie `AZURE_INFERENCE_CREDENTIAL`fest. Wenn Schlüssel deaktiviert sind, verwenden Sie stattdessen das unten aufgeführte schlüssellose Beispiel, anstatt die Sicherheitseinstellungen der Ressource zu ändern. Die Beispiele hängen `/openai/v1/`an; jedes Modell benötigt weiterhin eine eigene Bereitstellung und eine Kompatibilitätsprüfung.

### Lektion 06: schlüssellose Textgenerierung

Das [eigenständige Rezeptbeispiel](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
unterstützt **Microsoft Entra ID,**, das Ihre angemeldete Identität statt eines
gespeicherten Modellschlüssels verwendet. So bleibt die Rezeptübung auch bei einer Ressource nutzbar, bei der Schlüssel
deaktiviert sind. Andere `githubmodels-*` Beispiele benötigen weiterhin die dokumentierten Schlüssel;
diese Einstellung migriert sie nicht automatisch.

Verwenden Sie eine Identität mit der Berechtigung, das Modell aufzurufen, zum Beispiel **Cognitive Services
OpenAI User** auf der passenden Ressourcenebene, und befolgen Sie das
[Beispiel für eine schlüssellose Anfrage](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Melden Sie sich bei Bedarf mit `az login` an und wählen Sie Ihr Abonnement aus. Ein Administrator
muss fehlende Zugriffsrechte verwalten; dieses Beispiel erstellt keine Rollen, Ressourcen oder
Bereitstellungen.

Legen Sie in der ignorierten `.env`Datei des Repositorys Folgendes fest:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Der erste Wert legt die Authentifizierungsmethode fest. Der zweite ist die Ressourcenadresse, nicht
die Projektadresse. Der dritte ist ein **Name einer vorhandenen Bereitstellung,**, der vom
Modellnamen im Katalog abweichen kann. `AZURE_INFERENCE_CREDENTIAL` wird im Entra-Modus ignoriert.

Richten Sie die separate Python-Umgebung für Lektion 06 gemäß der Anleitung zur lokalen Einrichtung ein
und führen Sie diese Befehle anschließend im Stammverzeichnis des Repositorys aus:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Das Beispiel verwendet `AzureCliCredential` sowie einen Anbieter für erneuerbare Token für den
`https://cognitiveservices.azure.com/.default` Gültigkeitsbereich. Es führt eine kostenpflichtige
Responses-Anfrage mit begrenztem Ausgabebudget aus. Behalten Sie den schlüsselbasierten Standard bei, wenn
Sie eine vorhandene, zulässige Schlüsselk Konfiguration verwenden. Ungültige Authentifizierungsmethoden führen
explizit zu einem Fehler, statt auf eine andere Identität zurückzugreifen.

### Lektion 17: schlüssellose Agenteneinrichtung

[Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) verwendet den **Projekt-
Endpunkt**, und nicht die oben genannte Basis-URL der Ressource. Erfordert Python 3.12 oder höher (oder das .NET-8-
SDK), eine Modellbereitstellung und eine Entra-Identität mit der Rolle **Foundry User** . Zuvor war
(die Rolle **Azure AI User**) im
entsprechenden Bereich erforderlich. Das Erstellen von Ressourcen und/Bereitstellungen erfordert zusätzliche Berechtigungen.
Befolgen Sie den [Schnellstart für Foundry-Ressourcen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Führen Sie `az login`aus, wählen Sie Ihr Abonnement aus und kopieren Sie anschließend den Wert für Lektion 17 von
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) nach `.env` im Verzeichnis dieser Lektion:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Installieren Sie die festgelegten Abhängigkeiten der Lektion, anstatt Agent Framework zur
kursweiten Umgebung hinzuzufügen. Die Beispiele verwenden `AzureCliCredential` in Python und
`DefaultAzureCredential` in .NET. Konfigurieren Sie für bereitgestellte Anwendungen ausdrücklich eine verwaltete
Identität. Ein Modell-API-Schlüssel oder GitHub-Zugangsdaten sind nicht erforderlich.

## Offline / Lokale Anbieter

Bei der geräteinternen Inferenz verarbeitet das Modell die Eingabeaufforderung auf Ihrem Computer, anstatt sie an eine Cloudressource zu senden.
Das kann beim Erkunden kleiner Sprachmodelle nützlich sein, doch durch die Installation einer lokalen Laufzeit werden nicht automatisch alle Kursaufgaben
damit kompatibel.
Beginnen Sie mit der

Textdiagnose aus Lektion 19 [auf Ihrem eigenen Rechner. Foundry Local benötigt Internetzugriff, um Modelle und Ausführungsanbieter erstmals herunterzuladen. Die](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
Downloads für Modell- und Ausführungsanbieter erfordern Internetzugriff. Die
Befehlszeilenschnittstelle [und](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
die [REST-API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sind weiterhin als Vorschau verfügbar; eine sechsmonatige Supportdauer wurde nicht zugesichert.

| Kursziel | Status von Foundry Local bei dieser Überprüfung |
| --- | --- |
| Einfache Textgenerierung und eine einfache Eingabeaufforderung | Die zwischengespeicherte Phi-Textdiagnose wurde über CLI und OpenAI Chat Completions erfolgreich ausgeführt; der optionale Vorschaupfad ist nur als Zusatz verfügbar. |
| Temperaturvergleiche in Lektion 04/06 | Eine einzelne lokale Antwort ist weder eine Vergleichsübung noch eine Validierung der Modellqualität. Der Cloud-GPT-6-Samplingpfad bleibt davon getrennt. |
| Einbettungen und RAG in Lektion 07/08/15/20 | Lokal nicht validiert. Prüfen Sie ein tatsächliches Einbettungsmodell und erstellen Sie alle gespeicherten Vektoren neu; Unterstützung für Textgenerierung reicht nicht aus. |
| Bildgenerierung und/-bearbeitung in Lektion 09 | Kein entsprechendes lokales Bildgenerierungslabor validiert. Bildeingabe bei einem Vision-Modell ist keine Bildausgabe. |
| Funktionstools und gehostete Agents in Lektion 11/17 | Lokal nicht validiert. Ein Katalog- `supportsToolCalling` Flag weist nicht nach, dass Toolaufrufe funktionieren. Bei dieser Überprüfung `mistral-nemo-12b-instruct-generic-cpu:1` war dieses Flag gesetzt, doch Foundry Local gab einen Serverfehler zurück, als die Anfrage ein Funktionstool enthielt. Weder eine lokale Tool-Schleife noch ein gehosteter Dienst oder ein Test der Zustandsverwaltung war erfolgreich. |
| SFT in Lektion 18 | Wird von der lokalen Textdiagnose nicht bereitgestellt; ersetzen Sie Training nicht durch Inferenz. |
| Mistral-Generierung in Lektion 20 | Die heruntergeladene `mistral-nemo-12b-instruct-generic-cpu:1` Variante (mit etwa 7 GB) beantwortete eine kurze Eingabeaufforderung und eine spanische Übersetzungsanfrage. Ihre Anfrage mit Funktionstool schlug fehl. Diese Prüfungen können weder den Large-/Small-Vergleich noch die RAG-Übung zertifizieren. |
| Meta-Tools und/Vision in Lektion 21 | Kein Meta-/Llama-Eintrag wurde im geprüften lokalen Katalog gefunden. Es wird kein Ersatz durch Foundry Local beansprucht. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ist eine separate lokale
Laufzeit, die in Lektion 19 besprochen wird. Ihre Modellunterstützung und ihr Lebenszyklus müssen separat
geprüft werden; sie ist kein automatisch zugelassener Ersatz, wenn Foundry-Labs blockiert sind.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->