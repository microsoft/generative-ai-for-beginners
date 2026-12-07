# Dziennik zmian

Wszystkie istotne zmiany w programie nauczania Generative AI for Beginners są dokumentowane w tym pliku.

Format opiera się na [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Ponieważ jest to
program nauczania, a nie wersjonowany pakiet oprogramowania, wpisy są pogrupowane według dat.

## [2026-12-04] — Odświeżenie lekcji 17 dotyczącej tworzenia agentów

### Zmieniono

- Uczyniono Microsoft Agent Framework głównym frameworkiem lekcji 17, zastępując przestarzałe
  samouczki dotyczące executor i projektu badawczego materiałami o Foundry Models, zarządzanym
  cyklu życia agentów, uprawnieniach narzędzi, obserwowalności i procesie pracy dla startupu edukacyjnego.
- Dodano przypięte przykłady dla Python 3.11+ oraz odpowiednik .NET z użyciem Entra ID, typowanych narzędzi
  i utrwalonych sesji; zaktualizowano wspólne wskazówki konfiguracji oraz tekst alternatywny obrazów.
- Oznaczono wygenerowane tłumaczenia i metadane obrazów do ponownego wygenerowania w ramach procesu;
  przetłumaczone pliki pozostają bez zmian.

## [2026-11-03] — Migracja z wycofanego Azure AI Inference SDK

### Zmieniono

- Wersja beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK została wycofana
  [26.08.2026](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Przykłady Microsoft Foundry Models w lekcjach 04, 06, 07, 08, 11 i 21 (`githubmodels-*` oraz
  `js-githubmodels`) korzystają teraz ze stabilnego `openai` SDK z użyciem punktu końcowego Foundry: `/openai/v1/` dla
  `client.responses.create()` i `gpt-5-mini`, a `client.chat.completions.create()` dla
  Llama `temperature` demonstracji i modeli Llama z lekcji 21. Przykład wywoływania narzędzi w JS z lekcji 11 korzysta teraz z
  elementów interfejsu Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` jest teraz podstawowym adresem URL zasobu Foundry
  (`https://<resource-name>.services.ai.azure.com`, bez `/models` sufiksu); przykłady dopisują `/openai/v1/`.
- Usunięto `azure-ai-inference` z `requirements.txt`, `pyproject.toml`, a także ze środowiska
  i `@azure-rest/ai-inference` / `@azure/core-auth` z katalogu głównego oraz
  `js-githubmodels` `package.json` plików `openai` Minimalną wersję Pythona podniesiono do `>=1.66.0` (Responses API).

## [2026-07-16] — Walidacja treści + zasoby graficzne do lekcji 09

### Zmieniono

- **Lekcja 10 (aplikacje AI low-code):** zaktualizowano dwa nieaktualne `docs.microsoft.com/powerapps/...` Dataverse
  odnośniki do aktualnych, `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (zweryfikowanych i działających).
- **Lekcja 17 (agenci AI):** zmodernizowano nieaktualny przykład modelu (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) i zastępczą nazwę wdrożenia w przykładzie Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **W katalogu głównym `README.md`:** dodano brakujący `?WT.mc_id=academic-105485-koreyst` identyfikator śledzenia do odnośnika
  *Microsoft for Startups* .
- **Zasoby graficzne do lekcji 09** wygenerowano ponownie z użyciem `gpt-image` modelu: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, a
  `images/startup.png` (parę przed i po z przykładu edycji utworzono za pomocą rzeczywistego/wywołania
  `client.images.edit` z wygenerowaną maską).

### Zweryfikowano

- Skontrolowano pliki README dla lekcji 01, 03, 05, 12, 14 i 16 — wszystkie zawierają aktualne (prawidłowe nazewnictwo Microsoft Foundry
  i odnośniki); nie były wymagane żadne zmiany.
- Przeprowadzono pełną walidację Markdown we wszystkich 41 plikach Markdown w repozytorium (z wyłączeniem tłumaczeń) pod kątem
  przestarzałych ścieżek dokumentacji, `/en-us/` regionalnych wersji produktów Microsoft, nieaktualnych/nazw modeli, brakujących identyfikatorów śledzenia
  i błędnych odnośników względnych do/obrazów. Tylko jeden brakujący identyfikator śledzenia dla *Microsoft for Startups* wymagał działania; wszystkie pozostałe alerty okazały się fałszywymi alarmami
  możliwymi do podjęcia działań; pozostałe alerty okazały się fałszywymi alarmami (dotyczącymi automatycznie generowanych odnośników do tłumaczeń,
  zakomentowanych przykładów zastępczych i zewnętrznych `/en/` strukturalnych adresów URL).

## [2026-07-15] — Lekcja 09 (Zastosowania obrazów) Przepisanie z użyciem modeli GPT Image

### Zmieniono

- **Przepisano lekcję 09 „Tworzenie aplikacji do generowania obrazów"** w oparciu o aktualną **`gpt-image`**
  rodzinę modeli (domyślnie **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` również ogólnie dostępny), zastępując
  treści dotyczące starszych modeli DALL·E 2/i 3. Najważniejsze poprawki:
  - `gpt-image` modele zwracają obraz w postaci **base64 (`b64_json`)**, , a nie adresu URL. Zaktualizowano wszystkie przykłady, aby używały
    `base64.b64decode(...)` zamiast pobierania `url` za pomocą `requests`.
  - Zaktualizowano wersję API obrazów do `2025-04-01-preview`.
  - Zastąpiono zmyśloną sekcję dotyczącą parametru „temperature” (modele obrazów nie przyjmują `temperature`) oraz sekcję dotyczącą
    obrazów, dostępną wyłącznie dla DALL·E 2, **wariantów** sekcją dotyczącą **edycji obrazów** (maski/i uzupełniania jej zawartości) .
  - Zaktualizowano `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, oba
    notatniki z ćwiczeniami (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), a także notatnik .NET `.dib` .

### Usunięto

- Usunięto przestarzałe `python/aoai-app-variation.py` i `python/oai-app-variation.py` przykłady
  (`images.create_variation` dotyczący wyłącznie DALL·E 2, który nie jest obsługiwany przez `gpt-image`).
- Usunięto 4 nieużywane zasoby graficzne powiązane z usuniętą sekcją porównującą parametr „temperature”
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Usunięto zbędną `requests` zależność z przykładów Pythona i pliku requirements dla tej lekcji.

### Zweryfikowano

- Przeprowadzono test `aoai-app.py` od początku do końca z wdrożonym `gpt-image-1.5` modelem i potwierdzono, że dekodowanie base64
  i zapis/dają w wyniku plik PNG. Potwierdzono, że notatniki zawierają prawidłowy kod JSON.

## [2026-07-14] — Aktualizacja modelu domyślnego + wskazówki dotyczące modeli rozumujących

### Zmieniono

- **Domyślny model czatu `gpt-4o-mini` → `gpt-5-mini`** w działających przykładach w całym programie nauczania,
  dokumentacji i konfiguracji. Wynikało to ze statusu cyklu życia modeli: w Microsoft Foundry,
  `gpt-4o-mini` (wycofywany 2026-10-01) a cała `gpt-4.1` rodzina (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, wycofywana 2026-10-14) są **wycofywane**, podczas gdy **rodzina GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) jest ogólnie dostępna** (wycofywana 2027-02-06). Zaktualizowano:
  - `.env.copy`, `00-course-setup/03-providers.md` (zalecane wdrożenie i `az cognitiveservices`
    polecenia wdrażania), a także pliki README dla lekcji 04, 06, 07 i 15.
  - przykłady w Pythonie z lekcji 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) oraz skrypty z lekcji 08.
  - TypeScript / przykłady w JavaScript z lekcji 06, 07 i 11 oraz `.dib` notatniki .NET dla
    lekcji 06 i 07.
  - notatniki z zadaniami z lekcji 04, 06, 07 i 11 (komórki kodu), a także `shared/python/api_utils.py`
    przykłady w docstringach.
- **Wskazówki dotyczące parametrów modeli rozumujących (nowe).** `gpt-5-mini` jest *rozumującym* modelem, który **nie**
  obsługuje `temperature`/`top_p`, a korzysta z `max_completion_tokens` (uzupełnień czatu) /
  `max_output_tokens` (interfejsu Responses API) zamiast `max_tokens`. W związku z tym:
  - Usunięto `temperature`/`top_p`/`max_tokens` z przykładów, które teraz domyślnie korzystają z `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, a także z pliku README RAG z lekcji 15).
  - Dodano **"Modele rozumujące nie używają `temperature`"** notatkę do lekcji 06, wyjaśniającą, że
    modelami rozumującymi steruje się za pomocą **inżynierii promptów + mechanizmów kontroli rozumowania** zamiast
    parametrów próbkowania, które `temperature`/`top_p` pozostają poprawne w przypadku modeli nierozumujących
    (GPT-4.x, Mistral, Llama, Phi, modele otwarte).
- **`gpt-5-mini` nie jest używany w samouczku dotyczącym dostrajania (lekcja 18).** GPT-5 obsługuje wyłącznie
  dostrajanie przez uczenie ze wzmocnieniem (RFT); instruktaż dotyczący nadzorowanego dostrajania z lekcji 18 (SFT) zachowuje
  `gpt-4.1-mini`, które obsługuje SFT/DPO.
- **Prezentacje parametru temperature korzystają z modelu Llama.** Aby nadal uczyć `temperature` (które modele rozumujące
  odrzucają), używany jest `Llama-3.3-70B-Instruct` zmienna
  `AZURE_INFERENCE_CHAT_MODEL` do `.env.copy`notatniki/06 `githubmodels` i
  przykład `06` `js-githubmodels` odczytuje ją (z wartością domyślną `Llama-3.3-70B-Instruct`) prezentacje
  `temperature`/`top_p`/`max_tokens` .
- **JS / zaktualizowano przykłady .NET, aby korzystały z GPT-5.** Usunięto `temperature`/`top_p`/`max_tokens` z przykładów GPT-5
  przykłady (`06` `recipe-app` TypeScript, `06` `.dib` .NET — co również zwiększa `MaxOutputTokenCount`
  aby wynik rozumowania nie był obcinany). `06` `js-githubmodels` Przykład
  prezentację parametru temperature. Plik `.dib` wyjaśnia, że `Azure.AI.Inference` + model Llama to sposób na
  zaprezentowanie `Temperature` w .NET.
- Pozostawiono `gpt-4o-mini` / `gpt-5-mini` tam, gdzie nadal są poprawne: `tiktoken` kodowanie tokenów
  odwołania, listy dostępności modeli w katalogu oraz modele mowy z lekcji 02 (`gpt-4o-transcribe`).
- Przykłady z lekcji 20 (Mistral) i 21 (Meta) zachowują `temperature`/`max_tokens` ponieważ są przeznaczone dla modeli
  Mistral/Llama, które obsługują te parametry.

## [2026-07-06] — Odświeżenie modernizacji treści

Szeroko zakrojone odświeżenie, które zapewnia aktualność programu nauczania w 2026 roku: nowoczesne interfejsy API, aktualne nazwy produktów i
modeli, zaktualizowane wskazówki dotyczące dostawców oraz nowe narzędzia usprawniające pracę programistów.

### Dodano

- **sekcję Microsoft Agent Framework** w lekcji `17-ai-agents` obejmującą pojedynczych agentów czatu,
  narzędzia/wywoływanie funkcji, Azure OpenAI (Microsoft Foundry) konfigurację oraz orkiestrację przepływów pracy z udziałem wielu agentów
  przepływu pracy (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** opisano jako działającego offline / dostawcę działającego na urządzeniu (obok Ollama) w
  `00-course-setup/03-providers.md` i lekcji `19-slm`.
- **Przepływy pracy ciągłej integracji**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (wymuszane w utrzymywanym `shared/`
    module, zalecane w pozostałej części programu nauczania), kontrolne uruchomienie ESLint oraz zadanie pytest.
  - `.github/workflows/security.yml` — analiza CodeQL (Python + JavaScript/TypeScript) oraz
    weryfikacja zależności w pull requestach.
- **Zestaw testów** oparty `tests/` na 41 testach pytest obejmujących współdzielony moduł narzędziowy.
- **Umiejętność migracji z Azure OpenAI do Responses API** w
  `.github/skills/azure-openai-to-responses/` wykorzystywana do wspomagania migracji interfejsu API.

### Zmieniono

- **interfejs Chat Completions API na Responses API** we wszystkich przykładach czatu w Pythonie i TypeScript
  (`client.responses.create(...)` → `response.output_text`), w tym w lekcjach 04, 06, 07, 11,
  15 i 18, a także w powiązanych z nimi plikach README.
- **GitHub Models → Microsoft Foundry Models** w całym tekście, linkach i przykładach. GitHub Models
  zostanie wycofany pod koniec lipca 2026 r.; przykłady wskazują teraz katalog modeli Microsoft Foundry i używają
  zmiennych środowiskowych `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` do konfiguracji.
- **`.env.copy`, `AGENTS.md`, oraz dokumentacja dostawcy** zaktualizowano, aby odzwierciedlić fakt, że Azure OpenAI jest teraz częścią
  Microsoft Foundry, a domyślną wersję API podniesiono do `2024-10-21`.
- **Przykłady TypeScript** (lekcje 06, 07, 08, 11) przeniesiono z przestarzałego `@azure/openai`
  zestawu SDK beta do pakietu `openai` — (aplikacje czatowe używają Responses API; aplikacja wyszukiwania używa
  klienta osadzeń).
- **.NET — notesy** (`dotnet/*.dib`) ujednolicono do `Azure.AI.OpenAI` **2.1.0**: lekcje 06 i 07
  używają interfejsu `ChatClient` API, lekcja 08 używa `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), a
  lekcja 09 używa `ImageClient` (`GenerateImage`) z `gpt-image-1`, zastępując starsze
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` z `1.0.0-beta.9`.
- **Modernizacja nazw produktów**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (lekcje 14, 16, 17) oraz "Bing" → **Microsoft Copilot** (lekcja 12), tam gdzie nazwy te odnosiły się do
  obecnych produktów.
- **DevContainer** (`.devcontainer/`) zawiera teraz rozszerzenia Pylance, Black, Ruff, ESLint, Prettier i Copilot,
  włącza formatowanie przy zapisie oraz instaluje `ruff`, `black`, `mypy`, oraz `pytest` dzięki czemu kontrole CI
  można odtworzyć lokalnie.
- **Generowanie obrazów** (lekcja 09) zaleca `gpt-image-1` dla Azure (z katalogu Azure usunięto
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** zaktualizowano, aby uwzględnić ukończone prace (migrację API, CI,
  DevContainer, testy) oraz aktualne fakty (tłumaczenia są generowane automatycznie przez
  Azure Co-op Translator; Responses API zastępuje Assistants API).

### Poprawki

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` zwraca teraz
  pusty ciąg dla danych wejściowych zawierających wyłącznie białe znaki zamiast zgłaszać błąd "too short" (zgodnie z przypadkiem
  `None` —). Wykryto to i objęto nowym zestawem testów.
- **Przykłady obrazów w lekcji 09** — poprawiono rzeczywiste błędy: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  oraz zmienną przesłaniającą moduł `openai` —.
- **Notes RAG w lekcji 15** — naprawiono konfigurację klienta, zastąpiono usunięte `DataFrame.append`
  przez `pd.concat`i zmodernizowano użycie starszego SDK.
- Przestarzałe / wycofane nazwy modeli (`gpt-3.5-turbo`, `gpt-35-turbo`) zastąpiono przez `gpt-4o-mini`
  w aktualnych przykładach; historyczne wyniki dostrajania w lekcji 18 zachowano i opatrzono adnotacjami
  zamiast je przepisywać.

### Elementy przestarzałe / Uwagi

- **Przykłady Microsoft Foundry Models** korzystające z pakietu `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — przykłady `githubmodels-*` i `js-githubmodels` oraz lekcje 19, 20
  i 21 — nadal korzystają z Model Inference API, które **nie** obsługuje Responses API. Celowo
  pozostawiono je przy tym pakiecie SDK.
- `AzureOpenAI()` celowo zachowano tam, gdzie nadal jest to właściwe (osadzenia i generowanie obrazów),
  ponieważ te procesy nie są częścią migracji do Responses API.
- `text-embedding-ada-002` — odwołania zachowano tam, gdzie zależy od nich wcześniej obliczony indeks osadzeń.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->