# Dziennik zmian

Wszystkie istotne zmiany w programie nauczania Generative AI for Beginners są dokumentowane w tym pliku.

Format opiera się na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Ponieważ jest to
program nauczania, a nie wersjonowany pakiet oprogramowania, wpisy są grupowane według dat.

## [2026-12-04] — Odświeżenie lekcji 17 dotyczącej tworzenia agentów

### Zmieniono

- Uczyniono Microsoft Agent Framework głównym frameworkiem lekcji 17, zastępując przestarzałe samouczki dotyczące
  executor i projektu badawczego samouczkami dotyczącymi Foundry Models, zarządzania cyklem życia
  agentów, uprawnień narzędzi, obserwowalności i przepływu pracy dla startupu edukacyjnego.
- Dodano przypięte przykłady w Pythonie 3.11+ i odpowiednik w .NET z użyciem Entra ID, typowanych narzędzi
  i utrwalanych sesji; zaktualizowano wspólne wskazówki dotyczące konfiguracji i teksty alternatywne obrazów.
- Oznaczono wygenerowane tłumaczenia i metadane obrazów do ponownego wygenerowania w ramach przepływu pracy;
  przetłumaczone pliki pozostawiono bez zmian.

## [2026-11-03] — Migracja z wycofanego pakietu Azure AI Inference SDK

### Zmieniono

- Wersja beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) pakietu SDK została
  [wycofana 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Przykłady Microsoft Foundry Models w lekcjach 04, 06, 07, 08, 11 i 21 (`githubmodels-*` oraz
  `js-githubmodels`) korzystają teraz ze stabilnego `openai` pakietu SDK z punktem końcowym Foundry `/openai/v1/` :
  `client.responses.create()` dla `gpt-5-mini`, a `client.chat.completions.create()` dla
  Llama `temperature` demonstracji i modeli Llama z lekcji 21. Przykład wywoływania narzędzi w JS z lekcji 11 korzysta teraz z elementów
  Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` jest teraz podstawowym adresem URL zasobu Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez `/models` przyrostka); przykłady dodają `/openai/v1/`.
- Usunięto `azure-ai-inference` z `requirements.txt`, `pyproject.toml`, a także ze środowiska deweloperskiego kontenera
  środowiska oraz `@azure-rest/ai-inference` / `@azure/core-auth` z głównych plików i
  `js-githubmodels` `package.json` plików. Podniesiono minimalną wersję Pythona `openai` do `>=1.66.0` (Responses API).

## [2026-07-16] — Walidacja treści + zasoby graficzne lekcji 09

### Zmieniono

- **Lekcja 10 (aplikacje AI low-code):** zaktualizowano dwa nieaktualne łącza do `docs.microsoft.com/powerapps/...` Dataverse
  na obecne, `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (zweryfikowane i działające).
- **Lekcja 17 (agenci AI):** zmodernizowano przestarzały przykład modelu (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) oraz zastępczą nazwę wdrożenia w przykładzie Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Katalog główny `README.md`:** dodano brakujący `?WT.mc_id=academic-105485-koreyst` identyfikator śledzenia do łącza
  *Microsoft for Startups* .
- **Zasoby graficzne lekcji 09** wygenerowano ponownie przy użyciu `gpt-image` modelu: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, a
  `images/startup.png` (przykład edycji, czyli parę przed i po, utworzono za pomocą rzeczywistego/wywołania
  `client.images.edit` z wygenerowaną maską).

### Zweryfikowano

- Przeprowadzono audyt plików README dla lekcji 01, 03, 05, 12, 14 i 16 — wszystkie są aktualne (poprawne nazewnictwo Microsoft Foundry
  i łącza); nie były wymagane żadne zmiany.
- Przeprowadzono pełną walidację Markdown we wszystkich 41 plikach Markdown w repozytorium (z wyłączeniem tłumaczeń) pod kątem
  przestarzałych ścieżek dokumentacji, `/en-us/` ustawień regionalnych Microsoft, nieaktualnych nazw/modeli produktów, brakujących identyfikatorów śledzenia
  i nieprawidłowych względnych łączy do/obrazów. Jedynym problemem wymagającym działania był brakujący identyfikator śledzenia *Microsoft for Startups* ,
  wszystkie pozostałe ostrzeżenia okazały się fałszywymi alarmami: (automatycznie wygenerowanymi łączami do tłumaczeń,
  zakomentowanymi symbolami zastępczymi i strukturalnymi adresami URL stron trzecich `/en/` strukturalnymi adresami URL).

## [2026-07-15] — Lekcja 09 (Aplikacje do przetwarzania obrazów) Przepisanie z użyciem modeli GPT Image

### Zmieniono

- **Przepisano lekcję 09 „Tworzenie aplikacji do generowania obrazów"** z wykorzystaniem obecnej **`gpt-image`**
  rodziny modeli (domyślny **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` jest również ogólnie dostępny)), zastępując
  treści dotyczące przestarzałych modeli DALL·E 2/i 3. Najważniejsze poprawki:
  - `gpt-image` modele zwracają obraz jako **base64 (`b64_json`)**, a nie adres URL. We wszystkich przykładach zamiast pobierania
    `base64.b64decode(...)` użyto `url` z `requests`.
  - Zaktualizowano wersję interfejsu API obrazów na `2025-04-01-preview`.
  - Zastąpiono wymyśloną sekcję „temperatura” (modele obrazów nie obsługują `temperature`) oraz
    dotyczącą wyłącznie DALL·E-2 zawartość o **wariantach obrazów** sekcją dotyczącą **edycji obrazów** (maską/i wypełnianiem) .
  - Zaktualizowano `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, oba
    notatniki z zadaniami (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)oraz notatnik .NET `.dib` .

### Usunięto

- Usunięto przestarzałe przykłady `python/aoai-app-variation.py` i `python/oai-app-variation.py` przykłady
  (`images.create_variation` są przeznaczone wyłącznie dla DALL·E-2 i nie są obsługiwane przez `gpt-image`).
- Usunięto 4 nieużywane zasoby graficzne powiązane z usuniętą sekcją porównującą temperaturę
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Usunięto zbędną `requests` zależność z przykładów w Pythonie i pliku requirements tej lekcji.

### Zweryfikowano

- Przeprowadzono testy `aoai-app.py` od początku do końca z wdrożonym `gpt-image-1.5` modelem i potwierdzono, że dekodowanie wartości base64
  i zapis/tworzą plik PNG. Potwierdzono, że notatniki są prawidłowymi plikami JSON.

## [2026-07-14] — Aktualizacja modelu domyślnego + wskazówki dotyczące modeli rozumujących

### Zmieniono

- **Domyślny model czatu `gpt-4o-mini` → `gpt-5-mini`** we wszystkich uruchamialnych przykładach programu nauczania,
  dokumentacji i konfiguracji. Zmianę uzasadniał status cyklu życia modeli: w Microsoft Foundry
  `gpt-4o-mini` (zostanie wycofany 2026-10-01) a cała rodzina `gpt-4.1` modeli (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, zostanie wycofana 2026-10-14) są **wycofywane**, natomiast **rodzina GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) jest ogólnie dostępna** (zostanie wycofana 2027-02-06). Zaktualizowano:
  - `.env.copy`, `00-course-setup/03-providers.md` (zalecane wdrożenie i `az cognitiveservices`
    polecenia wdrożenia), a także pliki README dla lekcji 04, 06, 07 i 15.
  - Przykłady w Pythonie z lekcji 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) oraz skrypty z lekcji 08.
  - TypeScript / przykłady w JavaScript z lekcji 06, 07 i 11 oraz `.dib` notatniki .NET dla
    lekcji 06 i 07.
  - Notatniki z zadaniami w lekcjach 04, 06, 07 i 11 (komórki kodu), a także `shared/python/api_utils.py`
    przykłady w docstringach.
- **Wskazówki dotyczące parametrów modeli rozumujących (nowy).** `gpt-5-mini` to model *rozumujący* : nie **obsługuje**
  i korzysta z `temperature`/`top_p`, a także używa `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) zamiast `max_tokens`. W związku z tym:
  - Usunięto `temperature`/`top_p`/`max_tokens` z przykładów, które domyślnie korzystają teraz z `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, a także z pliku README RAG z lekcji 15).
  - Dodano **"Modele rozumujące nie używają `temperature`"** notatkę do lekcji 06, wyjaśniającą, że
    steruje się nimi za pomocą **inżynierii promptów i mechanizmów sterowania rozumowaniem** zamiast
    parametrów próbkowania, które nadal są obsługiwane przez `temperature`/`top_p` modele nierozumujące
    (GPT-4.x, Mistral, Llama, Phi i modele otwarte).
- **`gpt-5-mini` nie jest używany w samouczku dotyczącym dostrajania (lekcja 18).** GPT-5 obsługuje wyłącznie
  dostrajanie ze wzmocnieniem (RFT); samouczek dotyczący nadzorowanego dostrajania w lekcji 18 (SFT) nadal korzysta z
  `gpt-4.1-mini`, który obsługuje SFT/i DPO.
- **Demonstracje temperatury korzystają z modelu Llama.** Aby nadal uczyć `temperature` (które modele rozumujące
  odrzucają), używany jest model `Llama-3.3-70B-Instruct` za pośrednictwem punktu końcowego Foundry Models. Dodano nową
  `AZURE_INFERENCE_CHAT_MODEL` zmienną do `.env.copy`; notatniki z lekcji 04/06 `githubmodels` i
  przykład `06` `js-githubmodels` odczytują ją (z wartością domyślną `Llama-3.3-70B-Instruct`) i zachowują swoje
  `temperature`/`top_p`/`max_tokens` demonstracje.
- **Przykłady JS / i .NET zaktualizowano pod kątem GPT-5.** Usunięto `temperature`/`top_p`/`max_tokens` z przykładów GPT-5
  przykładów (`06` `recipe-app` TypeScript `06` `.dib` i .NET — podniesiono również `MaxOutputTokenCount`
  aby dane wyjściowe rozumowania nie były obcinane). Przykład `06` `js-githubmodels` korzysta teraz z modelu Llama, aby zachować demonstrację
  temperatury. W `.dib` notatkach wskazano, że `Azure.AI.Inference` + model Llama to sposób na
  zademonstrowanie `Temperature` w .NET.
- Pozostawiono `gpt-4o-mini` / `gpt-5-mini` tam, gdzie nadal są poprawne: `tiktoken` odwołania do kodowania tokenów
  listy dostępności modeli w katalogu oraz modele mowy z lekcji 02 (`gpt-4o-transcribe`).
- Przykłady z lekcji 20 (Mistral) i 21 (Meta) nadal korzystają z `temperature`/`max_tokens` , ponieważ dotyczą modeli
  Mistral/i Llama, które obsługują te parametry.

## [2026-07-06] — Odświeżenie i modernizacja treści

Szerokie odświeżenie, które zapewnia aktualność programu nauczania na rok 2026: nowoczesne interfejsy API, aktualne nazwy produktów i
modeli, zaktualizowane wskazówki dotyczące dostawców oraz nowe narzędzia usprawniające pracę programistów.

### Dodano

- **Microsoft Agent Framework** sekcję w lekcji `17-ai-agents` obejmującą pojedyncze agentowe czaty,
  narzędzia/wywoływanie funkcji, Azure OpenAI (Microsoft Foundry) konfigurację oraz orkiestrację przepływów pracy
  wielu agentów (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** opisano jako dostawcę działającego offline / na urządzeniu (obok Ollama) w
  `00-course-setup/03-providers.md` i lekcji `19-slm`.
- **Przepływy pracy ciągłej integracji**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (obowiązkowe w utrzymywanym `shared/`
    module, a zalecane w pozostałej części programu nauczania), zalecane sprawdzanie ESLint oraz zadanie pytest.
  - `.github/workflows/security.yml` — analiza CodeQL (Python + JavaScript/TypeScript) oraz
    przegląd zależności przy żądaniach ściągnięcia.
- **Zestaw testów** w ramach `tests/` — 41 testów pytest obejmujących współdzielony moduł narzędziowy.
- **Umiejętność migracji Azure OpenAI → Responses API** w ramach
  `.github/skills/azure-openai-to-responses/` wykorzystano do wsparcia migracji interfejsu API.

### Zmieniono

- **Chat Completions API → Responses API** we wszystkich przykładach czatu w Pythonie i TypeScript
  (`client.responses.create(...)` → `response.output_text`), w tym w lekcjach 04, 06, 07, 11,
  15 i 18 oraz w powiązanych z nimi plikach README.
- **GitHub Models → Microsoft Foundry Models** w całym tekście, linkach i przykładach. GitHub Models
  zostanie wycofany z końcem lipca 2026 r.; przykłady wskazują teraz na katalog modeli Microsoft Foundry i używają
  zmiennych `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` środowiskowych.
- **`.env.copy`, `AGENTS.md`, a dokumentację dostawcy** zaktualizowano, aby odzwierciedlić, że Azure OpenAI jest teraz częścią
  Microsoft Foundry, a domyślną wersję API podniesiono do `2024-10-21`.
- **Przykłady TypeScript** (lekcje 06, 07, 08, 11) przeniesiono z przestarzałego `@azure/openai`
  pakietu SDK beta do `openai` pakietu (aplikacje czatowe korzystają z Responses API; aplikacja wyszukiwania używa klienta
  embeddings).
- **.NET — notatniki** (`dotnet/*.dib`) ujednolicono, korzystając z `Azure.AI.OpenAI` **2.1.0**: lekcje 06 i 07
  korzystają z `ChatClient` API, lekcja 08 korzysta z `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), a
  lekcja 09 korzysta z `ImageClient` (`GenerateImage`) z `gpt-image-1`, zastępując przestarzałe
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` z `1.0.0-beta.9`.
- **Modernizacja nazw produktów**: "Azure AI Studio” / „Azure AI Foundry” → **Microsoft Foundry**
  (lekcje 14, 16, 17) i „Bing” → **Microsoft Copilot** (lekcja 12), w których te nazwy odnosiły się do
  obecnych produktów.
- **DevContainer** (`.devcontainer/`) zawiera teraz Pylance, Black, Ruff, ESLint, Prettier oraz rozszerzenia Copilot
  włącza formatowanie przy zapisie i instaluje `ruff`, `black`, `mypy`, a także `pytest` dzięki czemu kontrole CI
  można odtworzyć lokalnie.
- **Generowanie obrazów** (lekcja 09) zaleca `gpt-image-1` dla Azure (katalog Azure nie zawiera już
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** zaktualizowano, aby odzwierciedlić wykonane prace (migrację API, CI,
  DevContainer, testy) i aktualne informacje (tłumaczenia są generowane automatycznie przez
  Azure Co-op Translator; Assistants API zostało zastąpione przez Responses API).

### Naprawiono

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` zwraca teraz
  pusty ciąg dla danych wejściowych zawierających wyłącznie białe znaki zamiast zgłaszać błąd „zbyt krótkie” (zgodnie z
  `None` przypadkiem). Znaleziono ten błąd i uwzględniono go w nowym zestawie testów.
- **Przykłady obrazów z lekcji 09** — poprawiono rzeczywiste błędy: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  oraz zmienną, która przesłaniała `openai` moduł.
- **Notatnik RAG z lekcji 15** — naprawiono konfigurację klienta i zastąpiono usunięty `DataFrame.append`
  na rzecz `pd.concat`, a także zmodernizowano użycie przestarzałego SDK.
- Przestarzałe / wycofane nazwy modeli (`gpt-3.5-turbo`, `gpt-35-turbo`) zastąpiono `gpt-4o-mini`
  w aktywnych przykładach; historyczne wyniki dostrajania z lekcji 18 zachowano i opisano
  zamiast je przepisywać.

### Przestarzałe / uwagi

- **Przykłady Microsoft Foundry Models** korzystające z `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — te `githubmodels-*` i `js-githubmodels` przykłady oraz lekcje 19, 20,
  i 21 — nadal korzystają z Model Inference API, które **nie** obsługuje Responses API. Te przykłady
  celowo pozostają przy tym SDK.
- `AzureOpenAI()` jest celowo zachowywane tam, gdzie nadal jest to właściwe (embeddings i generowanie obrazów),
  ponieważ te procesy nie są objęte migracją do Responses API.
- `text-embedding-ada-002` odwołania są zachowywane, gdy opiera się na nich wstępnie obliczony indeks embeddingów.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->