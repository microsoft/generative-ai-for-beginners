# Plan działania dotyczący rozszerzonych funkcji i ulepszeń

Ten dokument przedstawia zalecane rozszerzenia i ulepszenia programu nauczania Generative AI for Beginners, opracowane na podstawie kompleksowego przeglądu kodu i analizy najlepszych praktyk branżowych.

## Streszczenie

Baza kodu została przeanalizowana pod kątem bezpieczeństwa, jakości kodu i skuteczności edukacyjnej. Ten dokument zawiera zalecenia dotyczące natychmiastowych poprawek, ulepszeń krótkoterminowych i przyszłych rozszerzeń.

---

## 1. Ulepszenia w zakresie bezpieczeństwa (priorytet: krytyczny)

### 1.1 Natychmiastowe poprawki (ukończone)

| Problem | Dotknięte pliki | Stan |
|-------|----------------|--------|
| Zakodowany na stałe SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Naprawiono |
| Brak walidacji zmiennych środowiskowych | Wiele plików JS/TS | Naprawiono |
| Niebezpieczne wywołania funkcji | `11-integrating-with-function-calling/js-githubmodels/app.js` | Naprawiono |
| Wycieki uchwytów plików | `08-building-search-applications/scripts/` | Naprawiono |
| Brak limitów czasu żądań | `09-building-image-applications/python/` | Naprawiono |

### 1.2 Zalecane dodatkowe funkcje bezpieczeństwa

1. **Przykłady ograniczania liczby żądań**
   - Dodaj przykładowy kod pokazujący, jak ograniczać liczbę wywołań API
   - Pokaż wzorce wykładniczego zwiększania odstępów między próbami

2. **Rotacja kluczy API**
   - Dodaj dokumentację dotyczącą najlepszych praktyk rotacji kluczy API
   - Uwzględnij przykłady korzystania z Azure Key Vault lub podobnych usług

3. **Integracja z funkcjami bezpieczeństwa treści**
   - Dodaj przykłady korzystania z Azure Content Safety API
   - Pokaż wzorce moderowania danych wejściowych i wyjściowych

---

## 2. Ulepszenia jakości kodu

### 2.1 Dodane pliki konfiguracyjne

| Plik | Zastosowanie |
|------|---------|
| `.eslintrc.json` | Reguły lintowania JavaScript/TypeScript |
| `.prettierrc` | Standardy formatowania kodu |
| `pyproject.toml` | Konfiguracja narzędzi Python (Black, Ruff, mypy) |

### 2.2 Utworzone współdzielone narzędzia

Nowy moduł `shared/python/` zawiera:
- `env_utils.py` - Obsługa zmiennych środowiskowych
- `input_validation.py` - Walidacja i oczyszczanie danych wejściowych
- `api_utils.py` - Bezpieczne opakowania żądań API

### 2.3 Zalecane ulepszenia kodu

1. **Zakres stosowania adnotacji typów**
   - Dodaj adnotacje typów do wszystkich plików Python
   - Włącz tryb ścisły TypeScript we wszystkich projektach TS

2. **Standardy dokumentacji**
   - Dodaj docstringi do wszystkich funkcji Python
   - Dodaj komentarze JSDoc do wszystkich funkcji JavaScript/TypeScript

3. **Platforma testowa**
   - Dodaj konfigurację pytest i przykładowe testy _(zrobione: konfiguracja pytest w `pyproject.toml`; przykładowe testy współdzielonych narzędzi w [`tests/`](../../../tests) są uruchamiane w CI)_
   - Dodaj konfigurację Jest dla JavaScript/TypeScript

---

## 3. Ulepszenia edukacyjne

### 3.1 Nowe tematy lekcji

1. **Bezpieczeństwo aplikacji AI** (proponowana lekcja 22)
   - Ataki typu prompt injection i metody obrony
   - Zarządzanie kluczami API
   - Moderowanie treści
   - Ograniczanie liczby żądań i zapobieganie nadużyciom

2. **Wdrażanie produkcyjne** (proponowana lekcja 23)
   - Konteneryzacja za pomocą Docker
   - Potoki CI/CD
   - Monitorowanie i rejestrowanie
   - Zarządzanie kosztami

3. **Zaawansowane techniki RAG** (proponowana lekcja 24)
   - Wyszukiwanie hybrydowe (słowa kluczowe + wyszukiwanie semantyczne)
   - Strategie ponownego ustalania rankingu
   - Wielomodalny RAG
   - Metryki ewaluacji

### 3.2 Ulepszenia istniejących lekcji

| Lekcja | Zalecane ulepszenie |
|--------|------------------------|
| 06 - Generowanie tekstu | Dodaj przykłady odpowiedzi przesyłanych strumieniowo |
| 07 - Aplikacje czatu | Dodaj wzorce przechowywania historii konwersacji |
| 08 - Aplikacje wyszukiwania | Dodaj porównanie baz danych wektorowych |
| 09 - Generowanie obrazów | Dodaj przykłady edycji i wariantów obrazów |
| 11 - Wywoływanie funkcji | Dodaj równoległe wywoływanie funkcji |
| 15 - RAG | Dodaj porównanie strategii dzielenia na fragmenty |
| 17 - Agenci AI | Dodaj orkiestrację wielu agentów |

---

## 4. Modernizacja API

### 4.1 Przestarzałe wzorce API (migracja ukończona)

Wszystkie przykłady **czatu** w Python i TypeScript zostały zmigrowane z Chat Completions API do **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Stary wzorzec | Nowy wzorzec | Stan |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (czat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Ukończono |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Ukończono |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | pakiet `openai` `client.responses.create()` → `response.output_text` | Ukończono |
| `df.append()` (pandas) | `pd.concat()` | Ukończono |

> **Uwaga:** Pakiet SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) został wycofany 2026-08-26. Przykłady Microsoft Foundry Models używają teraz pakietu SDK `openai` z punktem końcowym Foundry `/openai/v1/`: `client.responses.create()` dla modeli OpenAI, takich jak `gpt-5-mini`, oraz `client.chat.completions.create()` dla modeli innych niż OpenAI (np. Llama) i prezentacji `temperature`. `AzureOpenAI()` jest celowo zachowane tam, gdzie nadal jest prawidłowe (osadzanie i generowanie obrazów).

### 4.2 Nowe funkcje API do zaprezentowania

1. **Ustrukturyzowane wyniki** (OpenAI)
   - Tryb JSON
   - Wywoływanie funkcji ze ścisłymi schematami

2. **Możliwości przetwarzania obrazu**
   - Analiza obrazów za pomocą GPT-4o (vision)
   - Promptów wielomodalnych

3. **Wbudowane narzędzia Responses API** (zastępują starsze Assistants API)
   - Interpreter kodu
   - Wyszukiwanie plików
   - Wyszukiwanie w sieci i narzędzia niestandardowe

---

## 5. Ulepszenia infrastruktury

### 5.1 Ulepszenia CI/CD

Zaimplementowano w [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintowanie i formatowanie Python (Ruff + Black) są **wymuszane** w utrzymywanym module narzędzi `shared/` i działają w trybie **doradczym** w pozostałej części programu nauczania; dodatkowo doradczo uruchamiany jest ESLint dla JavaScript/TypeScript. Przykładowa konfiguracja bazowa wyglądała następująco:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Skanowanie zabezpieczeń

Zaimplementowano w [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analizę CodeQL dla Python i JavaScript/TypeScript (przy wypchnięciu zmian, żądaniu ściągnięcia i według cotygodniowego harmonogramu) oraz przegląd zależności w żądaniach ściągnięcia. Przykładowa konfiguracja bazowa wyglądała następująco:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Ulepszenia komfortu pracy programistów

### 6.1 Ulepszenia DevContainer

Zaimplementowano w [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) i [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontener zawiera teraz rozszerzenia Pylance, formatter Black, Ruff, ESLint, Prettier i Copilot, włącza formatowanie przy zapisie skonfigurowane zgodnie z konfiguracją Black/Prettier w repozytorium oraz instaluje narzędzia programistyczne (`ruff`, `black`, `mypy`, `pytest`), dzięki czemu [przepływ pracy dotyczący jakości kodu](../../../.github/workflows/code-quality.yml) można odtworzyć lokalnie. Obraz bazowy `mcr.microsoft.com/devcontainers/universal` zawiera już Python i Node, więc nie są potrzebne żadne dodatkowe funkcje. Przykładowa konfiguracja bazowa wyglądała następująco:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Interaktywne środowisko testowe

Rozważ dodanie:
- Notatników Jupyter z wstępnie uzupełnionymi kluczami API (przez środowisko)
- Prezentacji Gradio/Streamlit dla osób uczących się wzrokowo
- Interaktywnych quizów sprawdzających wiedzę

---

## 7. Obsługa wielu języków

### 7.1 Obecne pokrycie języków

| Technologia | Uwzględnione lekcje | Stan |
|------------|-----------------|--------|
| Python | Wszystkie | Ukończono |
| TypeScript | 06-09, 11 | Częściowo |
| JavaScript | 06-08, 11 | Częściowo |
| .NET/C# | Niektóre | Częściowo |

### 7.2 Zalecane dodatki

1. **Go** - Coraz częściej wykorzystywany w narzędziach AI/ML
2. **Rust** - Aplikacje wymagające wysokiej wydajności
3. **Java/Kotlin** - Aplikacje korporacyjne

---

## 8. Optymalizacja wydajności

### 8.1 Optymalizacje na poziomie kodu

1. **Wzorce Async/Await**
   - Dodaj przykłady asynchronicznego przetwarzania wsadowego
   - Pokaż współbieżne wywołania API

2. **Strategie buforowania**
   - Dodaj przykłady buforowania osadzeń
   - Pokaż wzorce buforowania odpowiedzi

3. **Optymalizacja tokenów**
   - Dodaj przykłady użycia tiktoken
   - Pokaż techniki kompresji promptów

### 8.2 Przykłady optymalizacji kosztów

Dodaj przykłady pokazujące:
- Wybór modelu na podstawie złożoności zadania
- Inżynierię promptów zwiększającą efektywność wykorzystania tokenów
- Przetwarzanie wsadowe operacji zbiorczych

---

## 9. Dostępność i internacjonalizacja

### 9.1 Obecny stan tłumaczeń

Wszystkie tłumaczenia są **ukończone** i generowane automatycznie przez [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), który tworzy ponad 50 wersji językowych programu nauczania i dba o ich zgodność z angielskim źródłem. Przetłumaczone treści znajdują się w `translations/`, a zlokalizowane obrazy w `translated_images/`; pełna lista dostępnych języków jest opublikowana na początku pliku README repozytorium.

| Aspekt | Stan |
|--------|--------|
| Zakres tłumaczeń | Ukończono — ponad 50 języków, wszystkie lekcje |
| Metoda tłumaczenia | Automatyczna, za pomocą [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Zgodność z angielskim źródłem | Tak — automatycznie generowane ponownie |

### 9.2 Ulepszenia dostępności

1. Dodaj tekst alternatywny do wszystkich obrazów
2. Zadbaj o prawidłowe podświetlanie składni w przykładach kodu
3. Dodaj transkrypcje do wszystkich materiałów wideo
4. Zadbaj o zgodność kontrastu kolorów z wytycznymi WCAG

---

## 10. Priorytety wdrożenia

### Faza 1: Natychmiast (tydzień 1–2)
- [x] Napraw krytyczne problemy z bezpieczeństwem
- [x] Dodaj konfigurację jakości kodu
- [x] Utwórz współdzielone narzędzia
- [x] Udokumentuj wytyczne dotyczące bezpieczeństwa

### Faza 2: Krótkoterminowo (tydzień 3–4)
- [x] Zaktualizuj przestarzałe wzorce API (Chat Completions → Responses API, Python + TypeScript)
- [ ] Dodaj adnotacje typów do wszystkich plików Python (zrobione w utrzymywanym module `shared/`; przykłady w lekcjach pozostawiono proste)
- [x] Dodaj przepływy pracy CI/CD dotyczące jakości kodu
- [x] Utwórz przepływ pracy skanowania zabezpieczeń

### Faza 3: Średnioterminowo (miesiąc 2–3)
- [ ] Dodaj nową lekcję dotyczącą bezpieczeństwa
- [ ] Dodaj lekcję dotyczącą wdrażania produkcyjnego
- [x] Ulepsz konfigurację DevContainer
- [ ] Dodaj interaktywne prezentacje

### Faza 4: Długoterminowo (miesiąc 4+)
- [ ] Dodaj zaawansowaną lekcję RAG
- [ ] Rozszerz obsługę języków
- [ ] Dodaj kompleksowy zestaw testów
- [ ] Utwórz program certyfikacji

---

## Podsumowanie

Ten plan działania przedstawia uporządkowane podejście do ulepszania programu nauczania Generative AI for Beginners. Dzięki rozwiązaniu problemów związanych z bezpieczeństwem, modernizacji API i dodaniu treści edukacyjnych kurs lepiej przygotuje uczniów do tworzenia aplikacji AI w rzeczywistych warunkach.

W razie pytań lub chęci wniesienia wkładu otwórz zgłoszenie w repozytorium GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->