# Plan rozwoju: ulepszone funkcje i usprawnienia

Ten dokument przedstawia zalecane rozszerzenia i usprawnienia programu nauczania Generative AI for Beginners na podstawie kompleksowego przeglądu kodu oraz analizy najlepszych praktyk branżowych.

## Podsumowanie dla kierownictwa

Przeanalizowano bazę kodu pod kątem bezpieczeństwa, jakości kodu i skuteczności edukacyjnej. Dokument zawiera zalecenia dotyczące natychmiastowych poprawek, usprawnień w najbliższym czasie oraz przyszłych rozszerzeń.

---

## 1. Usprawnienia w zakresie bezpieczeństwa (Priorytet: krytyczny)

### 1.1 Natychmiastowe poprawki (Ukończono)

| Problem | Dotknięte pliki | Stan |
|-------|----------------|--------|
| Zakodowany na stałe SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Naprawiono |
| Brak walidacji zmiennych środowiskowych | Wiele plików JS/i TS | Naprawiono |
| Niebezpieczne wywołania funkcji | `11-integrating-with-function-calling/js-githubmodels/app.js` | Naprawiono |
| Wycieki uchwytów do plików | `08-building-search-applications/scripts/` | Naprawiono |
| Brak limitów czasu żądań | `09-building-image-applications/python/` | Naprawiono |

### 1.2 Zalecane dodatkowe funkcje bezpieczeństwa

1. **Przykłady ograniczania liczby żądań**
   - Dodaj przykładowy kod pokazujący, jak ograniczać liczbę wywołań API
   - Pokaż wzorce wykładniczego zwiększania odstępów między ponowieniami

2. **Rotacja kluczy API**
   - Dodaj dokumentację najlepszych praktyk dotyczących rotacji kluczy API
   - Uwzględnij przykłady korzystania z Azure Key Vault lub podobnych usług

3. **Integracja z mechanizmami bezpieczeństwa treści**
   - Dodaj przykłady korzystania z interfejsu Azure Content Safety API
   - Pokaż wzorce moderowania danych wejściowych/i wyjściowych

---

## 2. Usprawnienia jakości kodu

### 2.1 Dodane pliki konfiguracyjne

| Plik | Przeznaczenie |
|------|---------|
| `.eslintrc.json` | Reguły lintowania JavaScript/i TypeScript |
| `.prettierrc` | Standardy formatowania kodu |
| `pyproject.toml` | Konfiguracja narzędzi dla Pythona (Black, Ruff, mypy) |

### 2.2 Utworzone współdzielone narzędzia

Nowy `shared/python/` moduł zawierający:
- `env_utils.py` - Obsługę zmiennych środowiskowych
- `input_validation.py` - Walidację i oczyszczanie danych wejściowych
- `api_utils.py` - Bezpieczne opakowania żądań API

### 2.3 Zalecane usprawnienia kodu

1. **Pokrycie adnotacjami typów**
   - Dodaj adnotacje typów do wszystkich plików Pythona
   - Włącz tryb ścisły TypeScript we wszystkich projektach TS

2. **Standardy dokumentacji**
   - Dodaj docstringi do wszystkich funkcji Pythona
   - Dodaj komentarze JSDoc do wszystkich funkcji JavaScript/i TypeScript

3. **Platforma testowa**
   - Dodaj konfigurację pytest i przykładowe testy _(gotowe: konfiguracja pytest w `pyproject.toml`; przykładowe testy współdzielonych narzędzi w [`tests/`](../../../tests) uruchamiane w CI)_
   - Dodaj konfigurację Jest dla JavaScript/i TypeScript

---

## 3. Ulepszenia edukacyjne

### 3.1 Nowe tematy lekcji

1. **Bezpieczeństwo w aplikacjach AI** (Proponowana lekcja 22)
   - Ataki typu prompt injection i sposoby obrony
   - Zarządzanie kluczami API
   - Moderowanie treści
   - Ograniczanie liczby żądań i zapobieganie nadużyciom

2. **Wdrażanie produkcyjne** (Proponowana lekcja 23)
   - Konteneryzacja za pomocą Dockera
   - Potoki CI/CD
   - Monitorowanie i rejestrowanie
   - Zarządzanie kosztami

3. **Zaawansowane techniki RAG** (Proponowana lekcja 24)
   - Wyszukiwanie hybrydowe (słowa kluczowe + wyszukiwanie semantyczne)
   - Strategie ponownego rankingowania
   - Wielomodalny RAG
   - Metryki ewaluacyjne

### 3.2 Ulepszenia istniejących lekcji

| Lekcja | Zalecane usprawnienie |
|--------|------------------------|
| 06 — Generowanie tekstu | Dodaj przykłady strumieniowania odpowiedzi |
| 07 — Aplikacje czatu | Dodaj wzorce pamięci konwersacji |
| 08 — Aplikacje wyszukiwania | Dodaj porównanie wektorowych baz danych |
| 09 — Generowanie obrazów | Dodaj przykłady edycji/i wariantowania obrazów |
| 11 — Wywoływanie funkcji | Dodaj równoległe wywoływanie funkcji |
| 15 — RAG | Dodaj porównanie strategii dzielenia na fragmenty |
| 17 — Agenci AI | Dodaj orkiestrację wielu agentów |

---

## 4. Modernizacja API

### 4.1 Przestarzałe wzorce API (Migracja ukończona)

Wszystkie przykłady w Pythonie i TypeScript **chat** zostały przeniesione z interfejsu Chat Completions API do **interfejsu Responses API** (`client.responses.create(...)` → `response.output_text`).

| Stary wzorzec | Nowy wzorzec | Stan |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Ukończono |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Ukończono |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` pakiet `client.responses.create()` → `response.output_text` | Ukończono |
| `df.append()` (pandas) | `pd.concat()` | Ukończono |

> **Uwaga:** Wersja beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) została wycofana 2026-08-26. Przykłady Microsoft Foundry Models korzystają teraz z `openai` SDK z punktem końcowym Foundry `/openai/v1/` : `client.responses.create()` dla modeli OpenAI, takich jak `gpt-5-mini`, oraz `client.chat.completions.create()` dla modeli innych niż OpenAI (np. Llama) i `temperature` demonstracji. `AzureOpenAI()` zostało celowo zachowane tam, gdzie nadal jest prawidłowe (osadzania i generowania obrazów).

### 4.2 Nowe funkcje API do omówienia

1. **Ustrukturyzowane dane wyjściowe** (OpenAI)
   - Tryb JSON
   - Wywoływanie funkcji ze ścisłymi schematami

2. **Możliwości obsługi wizji**
   - Analiza obrazów za pomocą GPT-4o (vision)
   - Wielomodalne prompty

3. **Wbudowane narzędzia Responses API** (zastępuje starsze Assistants API)
   - Interpreter kodu
   - Wyszukiwanie plików
   - Wyszukiwanie w sieci i narzędzia niestandardowe

---

## 5. Usprawnienia infrastruktury

### 5.1 CI/Usprawnienia CD

Wdrożono w [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lintowanie Pythona/formatowanie (Ruff + Black) jest **wymagane** w utrzymywanym `shared/` module narzędziowym i uruchamiane **w trybie doradczym** w pozostałej części programu nauczania, a także doradczy przebieg ESLint dla JavaScript/i TypeScript. Przykładowa konfiguracja bazowa:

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

### 5.2 Skanowanie bezpieczeństwa

Wdrożono w [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): analiza CodeQL dla Pythona i JavaScript/i TypeScript (przy wypchnięciu zmian, żądaniu ściągnięcia i według tygodniowego harmonogramu) oraz przegląd zależności dla żądań ściągnięcia. Przykładowa konfiguracja bazowa:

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

## 6. Usprawnienia doświadczenia programistów

### 6.1 Ulepszenia DevContainer

Wdrożono w [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) i [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kontener zawiera teraz rozszerzenia Pylance, Black formatter, Ruff, ESLint, Prettier i Copilot, włącza formatowanie przy zapisie skonfigurowane z użyciem konfiguracji Black/i Prettier repozytorium oraz instaluje narzędzia programistyczne (`ruff`, `black`, `mypy`, `pytest`) dzięki czemu [proces zapewniania jakości kodu](../../../.github/workflows/code-quality.yml) można odtworzyć lokalnie. Obraz `mcr.microsoft.com/devcontainers/universal` bazowy zawiera już Pythona i Node, więc nie są potrzebne dodatkowe funkcje. Przykładowa konfiguracja bazowa:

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

### 6.2 Interaktywny plac zabaw

Rozważ dodanie:
- notatników Jupyter z wstępnie uzupełnionymi kluczami API (za pośrednictwem zmiennych środowiskowych)
- demonstracji Gradio/i Streamlit dla osób uczących się wizualnie
- Interaktywnych quizów sprawdzających wiedzę

---

## 7. Obsługa wielu języków programowania

### 7.1 Obecne pokrycie języków

| Technologia | Omówione lekcje | Stan |
|------------|-----------------|--------|
| Python | Wszystkie | Ukończono |
| TypeScript | 06-09, 11 | Częściowo |
| JavaScript | 06-08, 11 | Częściowo |
| .NET/C# | Niektóre | Częściowo |

### 7.2 Zalecane rozszerzenia

1. **Go** - Coraz więcej narzędzi AI/i ML
2. **Rust** - Aplikacje wymagające wysokiej wydajności
3. **Java/Kotlin** - Aplikacje korporacyjne

---

## 8. Optymalizacje wydajności

### 8.1 Optymalizacje na poziomie kodu

1. **Wzorce/async/await**
   - Dodaj przykłady asynchroniczne do przetwarzania wsadowego
   - Pokaż współbieżne wywołania API

2. **Strategie buforowania**
   - Dodaj przykłady buforowania osadzeń
   - Pokaż wzorce buforowania odpowiedzi

3. **Optymalizacja tokenów**
   - Dodaj przykłady użycia tiktoken
   - Pokaż techniki kompresji promptów

### 8.2 Przykłady optymalizacji kosztów

Dodaj przykłady pokazujące:
- Dobór modelu na podstawie złożoności zadania
- Projektowanie promptów z myślą o efektywnym wykorzystaniu tokenów
- Przetwarzanie wsadowe operacji masowych

---

## 9. Dostępność i umiędzynarodowienie

### 9.1 Obecny stan tłumaczeń

Wszystkie tłumaczenia są **ukończone** i generowane automatycznie przez [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), który tworzy i synchronizuje ponad 50 wersji językowych programu nauczania z angielskim źródłem. Przetłumaczone treści znajdują się w `translations/` a zlokalizowane obrazy w `translated_images/`; pełna lista dostępnych języków jest opublikowana na początku pliku README repozytorium.

| Aspekt | Stan |
|--------|--------|
| Zakres tłumaczeń | Ukończono — ponad 50 języków, wszystkie lekcje |
| Metoda tłumaczenia | Automatycznie za pomocą [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Synchronizowane z angielskim źródłem | Tak — automatycznie generowane ponownie |

### 9.2 Usprawnienia dostępności

1. Dodaj tekst alternatywny do wszystkich obrazów
2. Zadbaj o prawidłowe podświetlanie składni w przykładach kodu
3. Dodaj transkrypcje do wszystkich materiałów wideo
4. Zadbaj o zgodność kontrastu kolorów z wytycznymi WCAG

---

## 10. Priorytety wdrożenia

### Faza 1: Natychmiastowe działania (Tydzień 1–2)
- [x] Napraw krytyczne problemy z bezpieczeństwem
- [x] Dodaj konfigurację jakości kodu
- [x] Utwórz współdzielone narzędzia
- [x] Udokumentuj wytyczne dotyczące bezpieczeństwa

### Faza 2: Krótkoterminowe działania (Tydzień 3–4)
- [x] Zaktualizuj przestarzałe wzorce API (Chat Completions → Responses API, Python + TypeScript)
- [ ] Dodaj adnotacje typów do wszystkich plików Pythona (gotowe w utrzymywanym `shared/` module; przykłady w lekcjach pozostają proste)
- [x] Dodaj przepływy pracy CI/i CD na potrzeby jakości kodu
- [x] Utwórz przepływ pracy skanowania bezpieczeństwa

### Faza 3: Średnioterminowe działania (Miesiąc 2–3)
- [ ] Dodaj nową lekcję poświęconą bezpieczeństwu
- [ ] Dodaj lekcję poświęconą wdrażaniu produkcyjnemu
- [x] Ulepsz konfigurację DevContainer
- [ ] Dodaj interaktywne demonstracje

### Faza 4: Długoterminowe działania (Miesiąc 4+)
- [ ] Dodaj zaawansowaną lekcję RAG
- [ ] Rozszerz obsługę języków
- [ ] Dodaj kompleksowy zestaw testów
- [ ] Utwórz program certyfikacyjny

---

## Podsumowanie

Ten plan rozwoju przedstawia uporządkowany sposób ulepszania programu nauczania Generative AI for Beginners. Dzięki rozwiązaniu problemów związanych z bezpieczeństwem, modernizacji interfejsów API i dodaniu treści edukacyjnych kurs lepiej przygotuje studentów do tworzenia rzeczywistych aplikacji AI.

W razie pytań lub chęci wniesienia wkładu utwórz zgłoszenie w repozytorium GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->