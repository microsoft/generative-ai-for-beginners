# Änderungsprotokoll

Alle nennenswerten Änderungen am Curriculum „Generative AI for Beginners“ werden in dieser Datei dokumentiert.

Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Da es sich um ein
Lerncurriculum und nicht um ein versioniertes Softwarepaket handelt, sind die Einträge nach Datum gruppiert.

## [2026-12-04] — Lektion 17 zur Entwicklung von Agenten aktualisiert

### Geändert

- Das Microsoft Agent Framework zum primären Framework für Lektion 17 gemacht und die veralteten
  Tutorials zu Executor und Forschungsprojekten durch Foundry Models, verwaltete Agenten-
  Lebenszyklen, Toolberechtigungen, Observability und einen Workflow für ein Bildungs-Startup ersetzt.
- Beispiele mit festgelegter Python-Version 3.11+ und eine .NET-Entsprechung mit Entra ID, typisierten Tools
  und gespeicherten Sitzungen hinzugefügt; gemeinsame Setup-Anleitungen und Bild-Alternativtexte aktualisiert.
- Generierte Übersetzungen und Bildmetadaten zur Neuerstellung durch den Workflow vorgemerkt;
  übersetzte Dateien bleiben unverändert.

## [2026-11-03] — Migration weg vom eingestellten Azure AI Inference SDK

### Geändert

- Das Beta-SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) wurde
  [am 26.08.2026 eingestellt](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Die Microsoft Foundry Models-Beispiele in den Lektionen 04, 06, 07, 08, 11 und 21 (`githubmodels-*` sowie
  `js-githubmodels`) verwenden jetzt das stabile `openai` SDK mit dem Foundry-Endpunkt: `/openai/v1/` für
  `client.responses.create()` , und `gpt-5-mini`für die `client.chat.completions.create()` Llama
  Demos und die Llama-Modelle in Lektion 21. Das JS-Beispiel zum Tool-Aufruf in Lektion 11 verwendet jetzt `temperature` die
  Responses API `function_call` / `function_call_output` Elemente.
- `AZURE_INFERENCE_ENDPOINT` ist jetzt die Basis-URL der Foundry-Ressource
  (`https://<resource-name>.services.ai.azure.com`, ohne `/models` Suffix); die Beispiele fügen `/openai/v1/`.
- Entfernt `azure-ai-inference` aus der `requirements.txt`, `pyproject.toml`und aus dem Dev-Container
  Umgebung sowie `@azure-rest/ai-inference` / `@azure/core-auth` aus den Stamm- und
  `js-githubmodels` `package.json` Dateien. Die Python-Mindestversion angehoben auf `openai` Responses API `>=1.66.0` (als Mindestversion).

## [2026-07-16] — Inhaltsvalidierung und Bildressourcen für Lektion 09

### Geändert

- **Lektion 10 (KI-Apps mit Low-Code):** zwei veraltete `docs.microsoft.com/powerapps/...` Dataverse
  Links durch aktuelle `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (verifizierte, erreichbare).
- **Lektion 17 (KI-Agenten):** ein veraltetes Modellbeispiel (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) und einen Platzhalternamen für die Bereitstellung im Agent-Framework-Beispiel aktualisiert
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Stammverzeichnis `README.md`:** die fehlende `?WT.mc_id=academic-105485-koreyst` Tracking-ID zum
  *Microsoft for Startups* Link hinzugefügt.
- **Bildressourcen für Lektion 09** mit dem `gpt-image` Modell neu generiert: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`und
  `images/startup.png` (das Vorher-Nachher-Paar des Bearbeitungsbeispiels wurde durch einen echten/Aufruf
  `client.images.edit` mit einer generierten Maske erstellt).

### Validiert

- Die READMEs für die Lektionen 01, 03, 05, 12, 14 und 16 geprüft – alle aktuell (mit korrekter Microsoft-Foundry-
  Benennung und aktuellen Links); keine Änderungen erforderlich.
- Eine vollständige Markdown-Validierung für alle 41 Markdown-Dateien im Repository ausgeführt (Übersetzungen ausgeschlossen) auf
  veraltete Dokumentationspfade, `/en-us/` Microsoft-Gebietsschemas, veraltete Produkt- und/Modellnamen, fehlende Tracking-
  IDs und fehlerhafte relative Links zu/Bildern. Nur die einzelne Lücke bei der *Microsoft for Startups* Tracking-ID erforderte Maßnahmen;
  alle anderen Meldungen erwiesen sich als Fehlalarme (durch automatisch generierte Übersetzungslinks,
  auskommentierte Platzhalter und strukturelle URLs von Drittanbietern `/en/` .).

## [2026-07-15] — Lektion 09 (Bildanwendungen) Neufassung für GPT-Bildmodelle

### Geändert

- **Lektion 09 „Anwendungen zur Bildgenerierung erstellen“"** auf Basis der aktuellen **`gpt-image`**
  Modellfamilie (standardmäßig **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ebenfalls allgemein verfügbar)neu geschrieben und die
  Inhalte zu DALL·E 2/3 ersetzt. Wichtige Korrekturen:
  - `gpt-image` Modelle geben das Bild als **Base64 (`b64_json`)**, zurück, nicht als URL. Alle Beispiele aktualisiert, sodass sie
    `base64.b64decode(...)` verwenden, anstatt ein `url` herunterzuladen `requests`.
  - Die Version der Bild-API auf `2025-04-01-preview`.
  - angehoben (Der erfundene Abschnitt „Temperatur“ wurde ersetzt `temperature`) und der nur für
    DALL·E 2 geltende Bildabschnitt zu **Variationen** durch einen Abschnitt zur **Bildbearbeitung** (mit Maske/und Inpainting) ersetzt.
  - Aktualisiert `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, beide
    Aufgaben-Notebooks (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)sowie das .NET- `.dib` Notebook.

### Entfernt

- Die veralteten `python/aoai-app-variation.py` und `python/oai-app-variation.py` Beispiele gelöscht
  (`images.create_variation` ist nur für DALL·E 2 verfügbar und wird von `gpt-image`).
- Vier verwaiste Bilddateien gelöscht, die zum entfernten Abschnitt über Temperaturvergleiche gehörten
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Die unnötige `requests` Abhängigkeit aus den Python-Beispielen und den Requirements der Lektion entfernt.

### Validiert

- Ausgeführt `aoai-app.py` Ende-zu-Ende mit einem bereitgestellten `gpt-image-1.5` Modell; bestätigt, dass der Base64-
  Dekodier- und/Speicherablauf eine PNG-Datei erzeugt. Die Notebooks wurden als gültiges JSON bestätigt.

## [2026-07-14] — Standardmodell aktualisiert und Hinweise zu Reasoning-Modellen ergänzt

### Geändert

- **Standardmäßiges Chatmodell `gpt-4o-mini` → `gpt-5-mini`** in den ausführbaren Beispielen des Curriculums,
  der Dokumentation und der Konfiguration. Grund dafür war der Lebenszyklusstatus der Modelle: In Microsoft Foundry
  `gpt-4o-mini` (wird am 01.10.2026 eingestellt) und die gesamte `gpt-4.1` Familie (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`werden am 14.10.2026 eingestellt) und sind **veraltet**, , während die **GPT-5-Familie
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) allgemein verfügbar ist** (wird am 06.02.2027 eingestellt). Aktualisiert:
  - `.env.copy`, `00-course-setup/03-providers.md` (empfohlene Bereitstellung und `az cognitiveservices`
    Bereitstellungsbefehle)sowie die READMEs für die Lektionen 04, 06, 07 und 15.
  - Python-Beispiele in Lektion 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) und Skripte in Lektion 08.
  - TypeScript- / JavaScript-Beispiele in den Lektionen 06, 07 und 11 sowie die `.dib` .NET-Notebooks für
    die Lektionen 06 und 07.
  - Aufgaben-Notebooks in den Lektionen 04, 06, 07 und 11 (Codezellen)sowie `shared/python/api_utils.py`
    Docstring-Beispiele.
- **Hinweise zu Parametern von Reasoning-Modellen (Das neue).** `gpt-5-mini` ist ein *Reasoning-* Modell: Es **unterstützt**
  nicht `temperature`/`top_p`und verwendet `max_completion_tokens` (Chat Completions) /
  `max_output_tokens` (stattdessen die) Responses API `max_tokens`. Entsprechend:
  - Entfernt `temperature`/`top_p`/`max_tokens` aus Beispielen, die nun standardmäßig `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`verwenden, sowie aus der RAG-README für Lektion 15).
  - Eine **"Reasoning-Modelle verwenden keine `temperature`"** Notiz zu Lektion 06 hinzugefügt, in der erklärt wird, dass
    Reasoning-Modelle durch **Prompt Engineering und Reasoning-Steuerung** statt durch
    Sampling-Parameter gesteuert werden, während `temperature`/`top_p` für Nicht-Reasoning-Modelle weiterhin gültig bleiben
    (GPT-4.x, Mistral, Llama, Phi und offene Modelle).
- **`gpt-5-mini` wird nicht für das Tutorial zum Fine-Tuning verwendet (Lektion 18).** GPT-5 unterstützt nur
  Reinforcement Fine-Tuning (RFT); der Abschnitt zum überwachten Fine-Tuning in Lektion 18 (SFT) behält
  `gpt-4.1-mini`bei, das SFT unterstützt/und DPO.
- **Die Temperatur-Demos verwenden ein Llama-Modell.** Damit weiterhin gezeigt werden kann, `temperature` (welche Reasoning-Modelle
  ablehnen), wird ein `Llama-3.3-70B-Instruct` Modell über den Foundry-Models-Endpunkt verwendet. Eine neue
  `AZURE_INFERENCE_CHAT_MODEL` Variable hinzugefügt für `.env.copy`; die Notebooks in Lektion 04 und/06 `githubmodels` das Beispiel
  lesen sie aus `06` `js-githubmodels` und greifen (auf `Llama-3.3-70B-Instruct`) zurück und behalten ihre
  `temperature`/`top_p`/`max_tokens` Demos.
- **JS- / .NET-Beispiele für GPT-5 aktualisiert.** Entfernt `temperature`/`top_p`/`max_tokens` aus den GPT-5-
  Beispielen (`06` `recipe-app` TypeScript- und `06` `.dib` .NET-Beispiele – damit wird auch `MaxOutputTokenCount`
  angehoben, damit die Reasoning-Ausgabe nicht abgeschnitten wird). Das `06` `js-githubmodels` Beispiel verwendet jetzt Llama, damit seine
  Temperatur-Demo erhalten bleibt. Die `.dib` Notizen erklären, dass `Azure.AI.Inference` zusammen mit einem Llama-Modell die Möglichkeit bietet,
  in .NET zu demonstrieren `Temperature` .
- Beibehalten `gpt-4o-mini` / `gpt-5-mini` wo sie weiterhin zutreffend sind: `tiktoken` Token-Encoding-
  Verweise, Verfügbarkeitslisten des Modellkatalogs und Sprachmodelle in Lektion 02 (`gpt-4o-transcribe`).
- Die (Mistral-Beispiele in Lektion 20) und (Meta-Beispiele in Lektion 21) behalten `temperature`/`max_tokens` bei, weil sie auf
  Mistral-/und Llama-Modelle abzielen, die diese Parameter unterstützen.

## [2026-07-06] — Aktualisierung und Modernisierung der Inhalte

Eine umfassende Aktualisierung, damit das Curriculum auch 2026 korrekt bleibt: moderne APIs, aktuelle Produkt- und
Modellnamen, aktualisierte Anbieterhinweise und neue Tools für die Entwicklererfahrung.

### Hinzugefügt

- **Abschnitt zum Microsoft Agent Framework** in Lektion `17-ai-agents` mit Einzel-Chat-Agenten,
  Tools,/Funktionsaufrufen, Azure OpenAI- (und Microsoft-Foundry-) Konfiguration sowie der Orchestrierung von Workflows mit mehreren Agenten.
  Orchestrierung von Workflows (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** als Offline- / und geräteinterner Anbieter (neben Ollama) in
  `00-course-setup/03-providers.md` und Lektion `19-slm`.
- **Workflows für kontinuierliche Integration**:
  - `.github/workflows/code-quality.yml` — Ruff und Black (werden im gepflegten `shared/`
    Modul erzwungen und sind im übrigen Curriculum nur empfohlen); außerdem ein nur empfehlender ESLint-Durchlauf und ein pytest-Job.
  - `.github/workflows/security.yml` — CodeQL-Analyse (für Python und JavaScript/sowie TypeScript) und
    Dependency Review für Pull Requests.
- **Testsuite** unter `tests/` — 41 pytest-Tests für das gemeinsame Hilfsmodul.
- **Migrations-Skill für Azure OpenAI → Responses API** unter
  `.github/skills/azure-openai-to-responses/` zur Unterstützung der API-Migration verwendet.

### Geändert

- **Chat Completions API → Responses API migriert** in allen Python- und TypeScript-Chatbeispielen
  (`client.responses.create(...)` → `response.output_text`), darunter in den Lektionen 04, 06, 07, 11,
  15 und 18 sowie in den zugehörigen READMEs.
- **GitHub Models → Microsoft Foundry Models** im Fließtext, in Links und Beispielen. GitHub Models
  wird Ende Juli 2026 eingestellt; Beispiele verweisen jetzt auf den Modellkatalog von Microsoft Foundry und verwenden
  die `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` Umgebungsvariablen.
- **`.env.copy`, `AGENTS.md`, und die Dokumentation zum Anbieter** aktualisiert, um widerzuspiegeln, dass Azure OpenAI jetzt Teil von
  Microsoft Foundry ist und die standardmäßige API-Version auf `2024-10-21`.
- **TypeScript-Beispiele** (Lektionen 06, 07, 08, 11) wurden vom veralteten `@azure/openai`
  Beta-SDK auf das `openai` Paket migriert (Chat-Apps verwenden die Responses API; die Such-App verwendet den
  Embeddings-Client).
- **.NET-Notebooks** (`dotnet/*.dib`) vereinheitlicht auf `Azure.AI.OpenAI` **2.1.0**: Lektionen 06 und 07
  verwenden die `ChatClient` API, Lektion 08 verwendet `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), und
  Lektion 09 verwendet `ImageClient` (`GenerateImage`) mit `gpt-image-1`, womit das veraltete
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` aus `1.0.0-beta.9`.
- **Modernisierung der Produktnamen**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (Lektionen 14, 16, 17) und „Bing“ → **Microsoft Copilot** (Lektion 12), wo damit die
  aktuellen Produkte gemeint waren.
- **DevContainer** (`.devcontainer/`) wird jetzt mit Pylance, Black, Ruff, ESLint, Prettier und Copilot ausgeliefert
  Erweiterungen, aktiviert das Formatieren beim Speichern und installiert `ruff`, `black`, `mypy`, und `pytest` sodass die CI
  überprüfungen lokal reproduziert werden können.
- **Bildgenerierung** (Lektion 09) empfiehlt `gpt-image-1` für Azure (der Azure-Katalog entfernt hat
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** aktualisiert, um abgeschlossene Arbeiten widerzuspiegeln (API-Migration, CI,
  DevContainer, Tests) und aktuelle Fakten (Übersetzungen werden automatisch erstellt vom
  Azure Co-op Translator; die Assistants API wird durch die Responses API abgelöst).

### Behoben

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` gibt jetzt eine
  leere Zeichenfolge für Eingaben zurück, die nur aus Leerzeichen bestehen, anstatt einen Fehler wegen zu kurzer Eingabe auszulösen (entsprechend dem
  `None` Fall). Durch die neue Testsuite gefunden und abgedeckt.
- **Bildbeispiele in Lektion 09** — echte Fehler korrigiert: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  und eine Variable, die das `openai` Modul überschattete.
- **RAG-Notebook in Lektion 15** — die Client-Einrichtung repariert, das entfernte `DataFrame.append`
  durch `pd.concat`ersetzt und die veraltete SDK-Nutzung modernisiert.
- Veraltete / eingestellte Modellnamen (`gpt-3.5-turbo`, `gpt-35-turbo`) in aktiven Beispielen ersetzt durch `gpt-4o-mini`
  ; historische Fine-Tuning-Ausgaben in Lektion 18 wurden beibehalten und kommentiert
  anstatt umgeschrieben zu werden.

### Veraltete / Hinweise

- **Beispiele für Microsoft Foundry Models** die das `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — die `githubmodels-*` und `js-githubmodels` Beispiele sowie die Lektionen 19, 20,
  und 21 — verwenden weiterhin die Model Inference API, die **nicht** die Responses API unterstützt. Diese Beispiele wurden
  absichtlich bei diesem SDK belassen.
- `AzureOpenAI()` wird bewusst beibehalten, wo es weiterhin angemessen ist (Embeddings und Bildgenerierung),
  da diese Arbeitsabläufe nicht Teil der Migration zur Responses API sind.
- `text-embedding-ada-002` Verweise bleiben erhalten, wenn ein vorab berechneter Embedding-Index davon abhängt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->