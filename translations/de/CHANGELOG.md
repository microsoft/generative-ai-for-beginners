# Änderungsprotokoll

Alle bemerkenswerten Änderungen am Lehrplan „Generative AI for Beginners“ werden in dieser Datei dokumentiert.

Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Da es sich um einen
Lernlehrplan und nicht um ein Softwarepaket mit Versionsnummern handelt, sind die Einträge nach Datum gruppiert.

## [2026-12-04] — Aktualisierung von Lektion 17 zur Agentenentwicklung

### Geändert

- Das Microsoft Agent Framework wurde zum primären Framework für Lektion 17; die veralteten
  Executor- und Research-Projekt-Tutorials wurden durch Foundry Models, verwaltete Agenten-
  Lebenszyklen, Toolberechtigungen, Observability und einen Workflow für ein Bildungs-Start-up ersetzt.
- Beispiele mit festgelegter Python-Version 3.11+ und ein .NET-Äquivalent mit Entra ID, typisierten Tools
  und gespeicherten Sitzungen hinzugefügt; gemeinsame Einrichtungsanleitungen und Alternativtexte für Bilder aktualisiert.
- Generierte Übersetzungen und Bildmetadaten zur Neuerstellung im Workflow markiert;
  übersetzte Dateien bleiben unverändert.

## [2026-11-03] — Umstellung vom eingestellten Azure AI Inference SDK

### Geändert

- Das Beta-SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) wurde
  [am 26.08.2026 eingestellt](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Die Microsoft Foundry Models-Beispiele in den Lektionen 04, 06, 07, 08, 11 und 21 (`githubmodels-*` sowie
  `js-githubmodels`) verwenden jetzt das stabile `openai` SDK mit dem Foundry- `/openai/v1/` Endpunkt:
  `client.responses.create()` für `gpt-5-mini`und `client.chat.completions.create()` für die
  Llama- `temperature` Demos und die Llama-Modelle aus Lektion 21. Das JS-Beispiel für Tool-Aufrufe in Lektion 11 verwendet jetzt die
  Responses-API- `function_call` / `function_call_output` Elemente.
- `AZURE_INFERENCE_ENDPOINT` ist jetzt die Basis-URL der Foundry-Ressource
  (`https://<resource-name>.services.ai.azure.com`, ohne `/models` Suffix); die Beispiele ergänzen `/openai/v1/`.
- Entfernt `azure-ai-inference` aus `requirements.txt`, `pyproject.toml`und dem Dev-Container-
  Umgebung sowie `@azure-rest/ai-inference` / `@azure/core-auth` aus den Dateien im Stammverzeichnis und den
  `js-githubmodels` `package.json` Dateien. Die Python-Mindestversion wurde auf `openai` angehoben `>=1.66.0` (Responses-API).

## [2026-07-16] — Inhaltsvalidierung und Bildressourcen für Lektion 09

### Geändert

- **Lektion 10 (Low-Code-KI-Apps):** zwei veraltete `docs.microsoft.com/powerapps/...` Dataverse-
  Links auf die aktuellen `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (nachweislich gültigen Live-Links aktualisiert).
- **Lektion 17 (KI-Agenten):** ein veraltetes Modellbeispiel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) und einen Platzhalternamen für die Bereitstellung im Agent Framework-Beispiel modernisiert
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Stammverzeichnis `README.md`:** die fehlende `?WT.mc_id=academic-105485-koreyst` Tracking-ID zum
  *Microsoft for Startups-* Link hinzugefügt.
- **Bildressourcen für Lektion 09** mit dem `gpt-image` Modell neu generiert: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`und
  `images/startup.png` (das Vorher-Nachher-Paar des Bearbeitungsbeispiels wurde mit einem echten/Aufruf und einer generierten Maske erstellt
  `client.images.edit` Aufruf mit einer generierten Maske).

### Validiert

- Die READMEs der Lektionen 01, 03, 05, 12, 14 und 16 geprüft – alle verwenden die aktuellen (korrekte Microsoft Foundry-
  Bezeichnungen und Links); keine Änderungen erforderlich.
- Eine vollständige Markdown-Validierung aller 41 Markdown-Dateien im Repository durchgeführt (Übersetzungen ausgenommen) auf
  veraltete Dokumentationspfade, `/en-us/` Microsoft-Gebietsschemas, veraltete Produkt-/Modellnamen, fehlende Tracking-
  IDs und fehlerhafte relative Links zu/Bildern. Nur die einzelne Lücke bei der *Tracking-ID von Microsoft for Startups* war relevant; alle anderen Warnungen erwiesen sich als falsch positive Ergebnisse
  alle anderen Warnungen erwiesen sich als falsch positive Ergebnisse (automatisch generierte Übersetzungslinks,
  auskommentierte Platzhalter und strukturelle URLs von Drittanbietern `/en/` strukturelle URLs von Drittanbietern).

## [2026-07-15] — Lektion 09 (Bildanwendungen) Neufassung für GPT Image-Modelle

### Geändert

- **Lektion 09 „Anwendungen zur Bildgenerierung erstellen“ wurde neu geschrieben"** mit der aktuellen **`gpt-image`**
  Modellfamilie (Standard **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ebenfalls allgemein verfügbar)und ersetzt damit die Inhalte zu
  DALL·E 2 und/3. Wichtige Korrekturen:
  - `gpt-image` Modelle geben das Bild als **Base64 (`b64_json`)**, und nicht als URL zurück. Alle Beispiele wurden aktualisiert, sodass sie
    `base64.b64decode(...)` anstatt ein Bild herunterzuladen `url` mit `requests`.
  - Die Version der Bild-API wurde angehoben auf `2025-04-01-preview`.
  - Der erfundene Abschnitt zu „temperature“ wurde ersetzt (Bildmodelle akzeptieren keinen `temperature`) und der
    nur für DALL·E 2 geltende Abschnitt zu Bild- **variationen** durch einen Abschnitt zur **Bildbearbeitung** (mit Maske/und Inpainting) ersetzt.
  - Aktualisiert `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`sowohl
    Aufgaben-Notebooks (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)als auch das .NET- `.dib` Notebook.

### Entfernt

- Die veralteten `python/aoai-app-variation.py` und `python/oai-app-variation.py` Beispiele wurden gelöscht
  (`images.create_variation` ist nur für DALL·E 2 geeignet und wird von `gpt-image`).
- 4 verwaiste Bildressourcen gelöscht, die mit dem entfernten Abschnitt zum Temperaturvergleich verknüpft waren
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Die unnötige `requests` Abhängigkeit aus den Python-Beispielen und den Requirements der Lektion entfernt.

### Validiert

- End-to-End-Tests `aoai-app.py` mit einem bereitgestellten `gpt-image-1.5` Modell durchgeführt und bestätigt, dass der Base64-
  Dekodierungs-/und Speichervorgang eine PNG-Datei erzeugt. Die Notebooks wurden als gültiges JSON bestätigt.

## [2026-07-14] — Aktualisierung des Standardmodells und Hinweise zu Reasoning-Modellen

### Geändert

- **Standard-Chatmodell `gpt-4o-mini` → `gpt-5-mini`** in den ausführbaren Beispielen des gesamten Lehrplans,
  der Dokumentation und der Konfiguration. Anlass war der Lebenszyklusstatus der Modelle: In Microsoft Foundry wird
  `gpt-4o-mini` (am 01.10.2026 eingestellt) und die gesamte `gpt-4.1` Familie (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`am 14.10.2026 eingestellt) und sind **veraltet**, während die **GPT-5-Familie
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) allgemein verfügbar ist** (wird am 06.02.2027 eingestellt). Aktualisiert wurden:
  - `.env.copy`, `00-course-setup/03-providers.md` (die empfohlenen Bereitstellungs- und `az cognitiveservices`
    Bereitstellungsbefehle)sowie die READMEs der Lektionen 04, 06, 07 und 15.
  - Python-Beispiele in Lektion 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) und Skripte in Lektion 08.
  - TypeScript- / JavaScript-Beispiele in den Lektionen 06, 07 und 11 sowie die `.dib` .NET-Notebooks für
    die Lektionen 06 und 07.
  - Aufgaben-Notebooks in den Lektionen 04, 06, 07 und 11 (Codezellen)sowie `shared/python/api_utils.py`
    Docstring-Beispiele.
- **Hinweise zu Parametern für Reasoning-Modelle (neu).** `gpt-5-mini` ist ein *Reasoning-* Modell: Es **unterstützt**
  nicht `temperature`/`top_p`und verwendet `max_completion_tokens` (Chat Completions) /
  `max_output_tokens` (stattdessen die) Responses API `max_tokens`. Entsprechend:
  - Entfernt `temperature`/`top_p`/`max_tokens` aus Beispielen, die jetzt standardmäßig `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`verwenden, sowie aus der RAG-README für Lektion 15).
  - Ein Hinweis **"Reasoning-Modelle verwenden kein `temperature`"** wurde zu Lektion 06 hinzugefügt. Darin wird erklärt, dass
    Reasoning-Modelle mit **Prompt Engineering und Reasoning-Steuerelementen** statt mit
    Sampling-Parametern gesteuert werden, während `temperature`/`top_p` für Modelle ohne Reasoning weiterhin gültig bleiben
    (GPT-4.x, Mistral, Llama, Phi und offene Modelle).
- **`gpt-5-mini` wird im Tutorial zur Feinabstimmung nicht verwendet (Lektion 18).** GPT-5 unterstützt nur
  Reinforcement Fine-Tuning (RFT); der Leitfaden zum überwachten Fine-Tuning in Lektion 18 (SFT) verwendet weiterhin
  `gpt-4.1-mini`, das SFT unterstützt/DPO.
- **Für Temperatur-Demos wird ein Llama-Modell verwendet.** Um weiterhin zu vermitteln, `temperature` (welche Reasoning-Modelle
  ablehnen), wird ein `Llama-3.3-70B-Instruct` Modell über den Foundry Models-Endpunkt verwendet. Eine neue
  `AZURE_INFERENCE_CHAT_MODEL` Variable wurde hinzugefügt zu `.env.copy`; die Notebooks in Lektion 04 und/06 `githubmodels` die
  Beispiele lesen sie aus `06` `js-githubmodels` und greifen andernfalls auf (zurück. Ihre `Llama-3.3-70B-Instruct`) Demos bleiben erhalten.
  `temperature`/`top_p`/`max_tokens` Demos.
- **JS- und / .NET-Beispiele für GPT-5 aktualisiert.** Entfernt `temperature`/`top_p`/`max_tokens` aus den GPT-5-
  Beispielen (`06` `recipe-app` TypeScript- und `06` `.dib` .NET-Beispielen – außerdem wird dadurch `MaxOutputTokenCount`
  angehoben, damit die Reasoning-Ausgabe nicht abgeschnitten wird). Das `06` `js-githubmodels` Beispiel verwendet jetzt Llama, um seine
  Temperatur-Demo beizubehalten. Die `.dib` Hinweise erläutern, dass `Azure.AI.Inference` und ein Llama-Modell die geeignete Methode sind, um
  in .NET zu demonstrieren `Temperature` in .NET zu demonstrieren.
- Beibehalten `gpt-4o-mini` / `gpt-5-mini` an Stellen, an denen sie weiterhin zutreffen: `tiktoken` Verweise auf Tokenkodierung
  Verfügbarkeitslisten des Modellkatalogs und Sprachmodelle in Lektion 02 (`gpt-4o-transcribe`).
- Die Beispiele in Lektion 20 mit (Mistral) und Lektion 21 mit (Meta) verwenden weiterhin `temperature`/`max_tokens` da sie auf
  Mistral-/und Llama-Modelle abzielen, die diese Parameter unterstützen.

## [2026-07-06] — Aktualisierung zur Modernisierung der Inhalte

Eine umfassende Aktualisierung, damit der Lehrplan für 2026 korrekt bleibt: moderne APIs, aktuelle Produkt- und
Modellnamen, aktualisierte Empfehlungen für Anbieter und neue Tools für die Entwicklererfahrung.

### Hinzugefügt

- **Abschnitt zum Microsoft Agent Framework** in Lektion `17-ai-agents` mit Themen zu einzelnen Chat-Agenten,
  Tools,/Funktionsaufrufen, Azure OpenAI, (Microsoft Foundry-) Konfiguration und Orchestrierung von Multi-Agenten-
  Workflows (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** als Offline- / und Geräteanbieter dokumentiert (neben Ollama) in
  `00-course-setup/03-providers.md` und Lektion `19-slm`.
- **Workflows für kontinuierliche Integration**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (für das gepflegte `shared/`
    Modul vorgeschrieben, für den Rest des Lehrplans empfohlen), ein unverbindlicher ESLint-Durchlauf und ein pytest-Auftrag.
  - `.github/workflows/security.yml` — CodeQL-Analyse (für Python und JavaScript,/TypeScript) sowie
    Abhängigkeitsprüfung bei Pull Requests.
- **Testsuite** unter `tests/` — 41 pytest-Tests für das gemeinsame Utility-Modul.
- **Migrations-Skill für Azure OpenAI → Responses API** unter
  `.github/skills/azure-openai-to-responses/` wurde verwendet, um die API-Migration zu unterstützen.

### Geändert

- **Umstellung von der Chat Completions API auf die Responses API** in allen Python- und TypeScript-Chat-Beispielen
  (`client.responses.create(...)` → `response.output_text`), einschließlich der Lektionen 04, 06, 07, 11,
  15 und 18 sowie der zugehörigen READMEs.
- **GitHub Models → Microsoft Foundry Models** im gesamten Fließtext, in Links und Beispielen. GitHub Models
  wird Ende Juli 2026 eingestellt; Beispiele verweisen nun auf den Microsoft Foundry-Modellkatalog und verwenden
  die `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` Umgebungsvariablen.
- **`.env.copy`, `AGENTS.md`, und die Anbieter-Dokumentation** aktualisiert, um widerzuspiegeln, dass Azure OpenAI nun Teil
  von Microsoft Foundry ist und die standardmäßige API-Version auf `2024-10-21`.
- **TypeScript-Beispiele** (Lektionen 06, 07, 08, 11) wurden von der veralteten `@azure/openai`
  Beta-SDK auf das `openai` Paket umgestellt (Chat-Apps verwenden die Responses API; die Such-App verwendet den
  Embeddings-Client).
- **.NET-Notebooks** (`dotnet/*.dib`) standardisiert auf `Azure.AI.OpenAI` **2.1.0**: Lektionen 06 und 07
  verwenden die `ChatClient` API, Lektion 08 verwendet `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), und
  Lektion 09 verwendet `ImageClient` (`GenerateImage`) mit `gpt-image-1`, anstelle der veralteten
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` von `1.0.0-beta.9`.
- **Modernisierung der Produktnamen**: "Azure AI Studio“ / „Azure AI Foundry“ → **Microsoft Foundry**
  (Lektionen 14, 16, 17) und „Bing“ → **Microsoft Copilot** (Lektion 12), wo sich diese auf die
  aktuellen Produkte bezogen.
- **DevContainer** (`.devcontainer/`) liefert jetzt Pylance, Black, Ruff, ESLint, Prettier und Copilot
  Erweiterungen, aktiviert die Formatierung beim Speichern und installiert `ruff`, `black`, `mypy`, und `pytest` damit lassen sich die CI
  Prüfungen lokal nachvollziehen.
- **Bildgenerierung** (Lektion 09) empfiehlt `gpt-image-1` für Azure (der Azure-Katalog enthält nicht mehr
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aktualisiert, um abgeschlossene Arbeiten widerzuspiegeln (API-Migration, CI,
  DevContainer, Tests) und aktuelle Fakten (Übersetzungen werden automatisch vom
  Azure Co-op Translator erstellt; die Assistants API wurde durch die Responses API abgelöst).

### Behoben

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` gibt jetzt eine
  leere Zeichenfolge für Eingaben zurück, die nur aus Leerraum bestehen, statt einen Fehler „zu kurz“ auszulösen (entsprechend dem
  `None` Fall). Wurde gefunden und durch die neue Testsuite abgedeckt.
- **Bildbeispiele aus Lektion 09** — tatsächliche Fehler behoben: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  und eine Variable, die das `openai` Modul überschrieb.
- **RAG-Notebook aus Lektion 15** — Client-Einrichtung repariert, das entfernte `DataFrame.append`
  durch `pd.concat`ersetzt und die veraltete SDK-Nutzung modernisiert.
- Veraltete / eingestellte Modellnamen (`gpt-3.5-turbo`, `gpt-35-turbo`) ersetzt durch `gpt-4o-mini`
  in aktiven Beispielen; historische Fine-Tuning-Ergebnisse aus Lektion 18 wurden beibehalten und kommentiert
  statt umgeschrieben zu werden.

### Veraltete / Hinweise

- **Beispiele für Microsoft Foundry Models** die das `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK verwenden (`client.complete()`) — die `githubmodels-*` und `js-githubmodels` Beispiele und Lektionen 19, 20,
  und 21 — verwenden weiterhin die Model Inference API, die die **nicht** unterstützt. Diese wurden
  absichtlich bei diesem SDK belassen.
- `AzureOpenAI()` wird weiterhin verwendet, wo dies noch angemessen ist (Embeddings und Bildgenerierung),
  da diese Arbeitsabläufe nicht Teil der Migration zur Responses API sind.
- `text-embedding-ada-002` Verweise bleiben erhalten, wenn ein vorab berechneter Embedding-Index davon abhängt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->