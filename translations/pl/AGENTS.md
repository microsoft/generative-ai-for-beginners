# AGENTS.md

## Przegląd projektu

To repozytorium zawiera kompleksowy program nauczania obejmujący 21 lekcji, który uczy podstaw generatywnej AI i tworzenia aplikacji. Kurs jest przeznaczony dla początkujących i obejmuje wszystko — od podstawowych pojęć po tworzenie aplikacji gotowych do wdrożenia produkcyjnego.

**Kluczowe technologie:**
- Python 3.12+ (zalecany Python 3.14.11) z bibliotekami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript z Node.js i bibliotekami: `openai` (Azure OpenAI i modele Microsoft Foundry, oba za pośrednictwem `/openai/v1/` punktu końcowego)
- Wersja beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK zostało wycofane 2026-08-26; nie używaj go — zamiast tego użyj `openai` SDK z punktem końcowym Foundry `/openai/v1/` zamiast tego
- Azure OpenAI Service, OpenAI API i modele Microsoft Foundry (GitHub Models zostało wycofane z końcem lipca 2026 r.)
- Notatniki Jupyter do interaktywnej nauki
- Dev Containers zapewniające spójne środowisko programistyczne

**Struktura repozytorium:**
- 21 ponumerowanych katalogów lekcji (00-21) zawierających pliki README, przykłady kodu i zadania
- Wiele implementacji: przykłady w Pythonie, TypeScript, a czasem także .NET
- Katalog z tłumaczeniami na ponad 40 języków
- Scentralizowana konfiguracja za pomocą pliku `.env` plik (użyj `.env.copy` jako szablonu)

## Polecenia konfiguracyjne

### Początkowa konfiguracja repozytorium

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Konfiguracja środowiska Python

W nowych środowiskach używaj Pythona 3.14.11. Minimalna obsługiwana wersja Pythona to 3.12.
Utwórz osobne środowisko dla lekcji, które mają własny plik wymagań.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Konfiguracja TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Konfiguracja Dev Container (Zalecane)

Repozytorium zawiera `.devcontainer` konfigurację dla GitHub Codespaces lub VS Code Dev Containers:

1. Otwórz repozytorium w GitHub Codespaces lub VS Code z rozszerzeniem Dev Containers
2. Dev Container automatycznie:
   - Zainstaluje zależności Pythona z `requirements.txt`
   - Uruchomi skrypt po utworzeniu kontenera (`.devcontainer/post-create.sh`)
   - Skonfiguruje jądro Jupyter

## Proces tworzenia oprogramowania

### Zmienne środowiskowe

Wszystkie lekcje wymagające dostępu do API korzystają ze zmiennych środowiskowych zdefiniowanych w `.env`:

- `OPENAI_API_KEY` - Dla OpenAI API
- `OPENAI_IMAGE_MODEL` - Opcjonalne bezpośrednie nadpisanie migawki obrazu OpenAI (domyślnie: `gpt-image-2.5-flare-2026-09-08`; bramka cyklu życia pozostaje otwarta)
- `AZURE_OPENAI_API_KEY` - Dla Azure OpenAI w Microsoft Foundry (Azure OpenAI Service jest teraz częścią Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Adres URL punktu końcowego Azure OpenAI (Punkt końcowy zasobu Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nazwa wdrożenia modelu tekstowego (kandydat dla kursu: `gpt-6-luna`, wersja Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nazwa wdrożenia modelu osadzającego (wartość domyślna dla kursu: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Osobne wdrożenie obrazu dla lekcji 09; nigdy nie używaj wdrożenia tekstowego
- `AZURE_OPENAI_API_VERSION` - Wersja API (domyślnie: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Dla modeli Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Bazowy adres URL zasobu Microsoft Foundry (np. `https://<resource-name>.services.ai.azure.com`, bez `/models` sufiksu) dla katalogu modeli obsługującego wielu dostawców; przykłady dołączają `/openai/v1/` i używają zestawu SDK `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Klucz API Microsoft Foundry Models (zastępuje wycofany `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Wyłącznie samodzielny przykładowy przepis w Pythonie z lekcji 06: `key` (domyślnie) lub `entra` z użyciem poświadczeń Azure CLI. Inne przykłady oparte na kluczach nie odczytują tego przełącznika.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` wdrożenie używane przez samodzielny przepis z lekcji 06 oraz `temperature` przykłady z wyłączonym rozumowaniem
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` wdrożenie używane zarówno dla osadzeń dokumentów, jak i zapytań w lekcji 20

### Konwencje dotyczące modeli (ważne)

- **Osobno sprawdzaj wycofanie z użycia i zakończenie obsługi.** Przegląd z dnia **2026-12-11** obejmuje **2027-06-11**. Zapisz dostawcę, ścieżkę hostingu, dokładną wersję, typ wdrożenia, etap cyklu życia i daty. Oznaczenie GA ani brak daty nie gwarantują wsparcia. Zobacz [listę kontrolną cyklu życia dostawcy](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Kandydatem do migracji tekstowej jest `gpt-6-luna`**, wykorzystujący Responses API. Jego potwierdzone uruchomienie Azure w wersji GA nastąpiło `2026-09-22` a wraz ze standardową polityką dwunastu miesięcy daje to wynikającą z polityki graniczną datę wycofania z użycia `2027-09-22`; zaplanowane zakończenie obsługi jest podane osobno `2028-03-11`. To uzasadnia okres przeglądu, a nie ukończenie ćwiczeń laboratoryjnych na żywo. Nie wyciągaj wniosków o datach wyłącznie na podstawie ciągów wersji. Data zakończenia obsługi wersji 1 modelu osadzającego nie potwierdza jego dostępności dla nowych subskrypcji przez cały ten okres. OpenAI bezpośrednie podlega osobnemu cyklowi życia.
- **Obsługa próbkowania zależy od modelu.** Ćwiczenia z lekcji 04/06 korzystają z `gpt-6-luna` przez Chat Completions z użyciem `reasoning_effort="none"`, `temperature`/`top_p` i `max_completion_tokens`. Nie wysyłaj `max_tokens` ani nie zakładaj, że inne modele rozumujące akceptują te ustawienia.
- **Utrzymuj użyteczność małych limitów generowania.** Proste ćwiczenia tekstowe z niskimi limitami tokenów wyłączają rozumowanie (`reasoning={"effort": "none"}` dla Responses). W ćwiczeniach wymagających rozumowania uwzględnij w budżecie zarówno tokeny rozumowania, jak i widoczne dane wyjściowe. Zwracając wyniki funkcji, zachowuj wszystkie elementy odpowiedzi.
- **Zachowaj zablokowane cele.** Ćwiczenie SFT z lekcji 18 oraz lekcje 20 i/21, dotyczące Mistral/i generowania Meta, pozostają zablokowane na czas przeglądu. Obsługa wnioskowania ani RFT nie zastępują SFT; inny wydawca nie jest równoważnym laboratorium Mistral/Meta. Lekcja 20 ponownie generuje wszystkie wektory dokumentów i zapytań/oraz indeks FAISS przy użyciu tego samego wdrożenia modelu osadzającego.
- **Obrazy wymagają osobnego wdrożenia i API.** Kandydat migracji w Pythonie dla lekcji 09 i/TypeScript wykorzystuje `gpt-image-2.5-flare` z interfejsem Images API w wersji 1, średnią jakością i wyjściem PNG/w formacie base64, bez datowanej wersji API ani starszego `response_format`. Dokładny cykl życia i walidacja obrazów na żywo pozostają zablokowane; ścieżka .NET nie została zweryfikowana.
- **Foundry Local nie jest bezpośrednim zamiennikiem chmurowego punktu końcowego.** Zweryfikowana diagnostyka tekstowa CLI 0.14.0 używa `/v1/chat/completions`, a nie chmurowego `/openai/v1/responses`. Okres obsługi wersji zapoznawczej nie został ustalony. Zapisana w pamięci podręcznej odpowiedź tekstowa Phi nie potwierdza poprawności osadzeń, obrazów, hostowanych agentów, SFT, Mistral ani Meta. Nigdy nie stosuj dat zakończenia obsługi hostowanej na Azure do pobranych wag modeli.
- **Ogranicz zakres lokalnej diagnostyki.** `19-slm/python/foundrylocal-chat.py` wykrywa dynamiczny port istniejącego serwera i identyfikator modelu z pamięci podręcznej, nie uruchamiając serwera ani nie pobierając modeli. Używaj hosta natywnego, a nie interfejsu loopback Codespace'a lub kontenera.

### Uruchamianie przykładów w Pythonie

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Uruchamianie przykładów w TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Uruchamianie notatników Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Praca z różnymi typami lekcji

- **"kursy typu Learn”**: Skup się na dokumentacji README.md i omawianych pojęciach
- **"kursy typu Build”**: Dołącz działające przykłady kodu w Pythonie i TypeScript
- Każda lekcja zawiera plik README.md z teorią, omówieniem kodu i odnośnikami do materiałów wideo

## Wytyczne dotyczące stylu kodu

### Python

- Używaj `python-dotenv` do zarządzania zmiennymi środowiskowymi
- Importuj bibliotekę `openai` do interakcji z API
- Używaj `pylint` do lintowania (niektóre przykłady zawierają `# pylint: disable=all` dla uproszczenia)
- Przestrzegaj konwencji nazewnictwa PEP 8
- Przechowuj poświadczenia API w pliku `.env` nigdy w kodzie

### TypeScript

- Używaj pakietu `dotenv` do obsługi zmiennych środowiskowych
- Konfigurację TypeScript umieszczaj w `tsconfig.json` dla każdej aplikacji
- Używaj pakietu `openai` dla Azure OpenAI i Microsoft Foundry Models (kieruj klienta do punktu końcowego `/openai/v1/` punkt końcowy). Wywołuj `client.responses.create` w przykładach tekstowych i wywoływania funkcji z użyciem `gpt-6-luna`; używaj `client.chat.completions.create` dla modeli właściwych dla dostawcy i demonstracji jawnie skonfigurowanej temperatury
- Używaj `nodemon` do programowania z automatycznym ponownym ładowaniem
- Przed uruchomieniem zbuduj projekt: `npm run build` następnie `npm start`

### Ogólne konwencje

- Dbaj o prostotę i edukacyjny charakter przykładów kodu
- Dodawaj komentarze wyjaśniające kluczowe pojęcia
- Kod każdej lekcji powinien być samodzielny i możliwy do uruchomienia
- Stosuj spójne nazewnictwo: `aoai-` prefiks dla Azure OpenAI, `oai-` dla OpenAI API, `githubmodels-` dla Microsoft Foundry Models (starszy prefiks zachowany z czasów GitHub Models)

## Wytyczne dotyczące dokumentacji

### Styl Markdown

- Używaj opisowych linków Markdown: tekst linku umieszczaj w nawiasach kwadratowych, a adres URL w nawiasach okrągłych
- Linki względne muszą zaczynać się od `./` lub `../`
- Wszystkie linki do domen Microsoft muszą zawierać identyfikator śledzenia: `?WT.mc_id=academic-105485-koreyst`
- Linki do wygenerowanego katalogu `translations/` nie wymagają identyfikatorów śledzenia; pliki docelowe muszą jednak istnieć
- Nie używaj w adresach URL lokalizacji specyficznych dla danego kraju (unikaj `/en-us/`)
- Obrazy przechowuj w folderze `./images` i nadawaj im opisowe nazwy
- W nazwach plików używaj znaków angielskich, cyfr i łączników

### Obsługa tłumaczeń

- Repozytorium obsługuje ponad 40 języków za pośrednictwem zautomatyzowanych GitHub Actions
- Tłumaczenia przechowywane są w katalogu `translations/` katalog
- Nie przesyłaj niekompletnych tłumaczeń
- Tłumaczenia maszynowe nie są akceptowane
- Przetłumaczone obrazy przechowuj w katalogu `translated_images/` katalog

## Testowanie i walidacja

### Kontrola przed przesłaniem

To repozytorium używa GitHub Actions do walidacji. Przed przesłaniem PR:

1. **Sprawdź linki w plikach Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Testowanie ręczne**:
   - Przetestuj przykłady w Pythonie: aktywuj venv i uruchom skrypty
   - Przetestuj przykłady w TypeScript: `npm install`, `npm run build`, `npm start`
   - Sprawdź, czy zmienne środowiskowe są poprawnie skonfigurowane
   - Sprawdź, czy klucze API działają z przykładami kodu

3. **Przykłady kodu**:
   - Upewnij się, że cały kod działa bez błędów
   - W stosownych przypadkach przetestuj zarówno z Azure OpenAI, jak i OpenAI API
   - Sprawdź, czy przykłady działają z obsługiwanymi modelami Microsoft Foundry

### Testy automatyczne

Uruchom testy współdzielonych narzędzi i testy regresyjne przykładów naukowych z katalogu głównego repozytorium:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Testy naukowe uruchamiają kod z notatników przy użyciu rzeczywistych bibliotek numerycznych i syntetycznych odpowiedzi
dostawców. Nie sprawdzają dostępności modeli na żywo, poświadczeń ani
działania usług. Testy z aktywnymi dostawcami przeprowadzaj osobno i nigdy nie zapisuj ich sekretów w repozytorium.
Testy żądań do modeli korzystają z rzeczywistego zestawu SDK OpenAI dla Pythona i atrapowego transportu HTTP;
sprawdzają serializację żądań i obsługę odpowiedzi, a nie wnioskowanie w hostowanej usłudze.

## Wytyczne dotyczące pull requestów

### Przed przesłaniem

1. W stosownych przypadkach przetestuj zmiany kodu zarówno w Pythonie, jak i TypeScript
2. Uruchom walidację Markdown (uruchamianą automatycznie przy PR)
3. Upewnij się, że wszystkie adresy URL Microsoft zawierają identyfikatory śledzenia
4. Sprawdź poprawność linków względnych
5. Sprawdź, czy odnośniki do obrazów są prawidłowe

### Format tytułu PR

- Używaj opisowych tytułów: `[Lesson 06] Fix Python example typo` lub `Update README for lesson 08`
- W stosownych przypadkach odwołaj się do numerów zgłoszeń: `Fixes #123`

### Opis PR

- Wyjaśnij, co zostało zmienione i dlaczego
- Dodaj linki do powiązanych zgłoszeń
- W przypadku zmian kodu wskaż przetestowane przykłady
- W przypadku PR z tłumaczeniem dołącz wszystkie pliki, aby tłumaczenie było kompletne

### Wymagania dotyczące współtworzenia

- Podpisz umowę Microsoft CLA (automatycznie przy pierwszym PR)
- Przed wprowadzeniem zmian utwórz fork repozytorium na swoim koncie
- Jeden PR na logiczną zmianę (nie łącz niepowiązanych poprawek)
- W miarę możliwości ograniczaj zakres PR i dbaj o ich niewielki rozmiar

## Typowe procesy pracy

### Dodawanie nowego przykładu kodu

1. Przejdź do katalogu odpowiedniej lekcji
2. Utwórz przykład w `python/` lub `typescript/` podkatalogu
3. Przestrzegaj konwencji nazewnictwa: `{provider}-{example-name}.{py|ts|js}`
4. Przetestuj przy użyciu rzeczywistych poświadczeń API
5. Udokumentuj wszystkie nowe zmienne środowiskowe w pliku README lekcji

### Aktualizowanie dokumentacji

1. Edytuj plik README.md w katalogu lekcji
2. Przestrzegaj wytycznych dotyczących Markdown (identyfikatory śledzenia i linki względne)
3. Aktualizacje tłumaczeń są obsługiwane przez GitHub Actions (nie edytuj ich ręcznie)
4. Sprawdź poprawność wszystkich linków

### Praca z Dev Containers

1. Repozytorium zawiera `.devcontainer/devcontainer.json`
2. Skrypt po utworzeniu kontenera automatycznie instaluje zależności Pythona
3. Rozszerzenia Python i Jupyter są wstępnie skonfigurowane
4. Środowisko bazuje na `mcr.microsoft.com/devcontainers/universal:2.13`, a funkcja Python wybiera wersję 3.14.11

## Wdrażanie i publikowanie

To repozytorium służy do nauki — nie ma procesu wdrażania. Z programu nauczania można korzystać za pośrednictwem:

1. **Repozytorium GitHub**: Bezpośredni dostęp do kodu i dokumentacji
2. **GitHub Codespaces**: Natychmiastowe środowisko programistyczne z gotową konfiguracją
3. **Microsoft Learn**: Treści mogą być publikowane na oficjalnej platformie edukacyjnej
4. **docsify**: Witryna dokumentacji zbudowana z plików Markdown (zobacz `docsifytopdf.js` oraz `package.json`)

### Tworzenie witryny dokumentacji

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Rozwiązywanie problemów

### Typowe problemy

**Błędy importu w Pythonie**:
- Upewnij się, że środowisko wirtualne jest aktywne
- Uruchom `pip install -r requirements.txt`
- Sprawdź, czy używana wersja Pythona to 3.12 lub nowsza (zalecana wersja 3.14.11)

**Błędy kompilacji TypeScript**:
- Uruchom `npm install` w katalogu konkretnej aplikacji
- Sprawdź, czy wersja Node.js jest zgodna
- Wyczyść `node_modules` i w razie potrzeby zainstaluj ponownie

**Błędy uwierzytelniania API**:
- Sprawdź, czy `.env` plik istnieje i zawiera prawidłowe wartości
- Sprawdź, czy klucze API są prawidłowe i nie wygasły
- Upewnij się, że adresy URL punktów końcowych są prawidłowe dla Twojego regionu

**Brakujące zmienne środowiskowe**:
- Skopiuj `.env.copy` do `.env`
- Uzupełnij wszystkie wymagane wartości dla lekcji, nad którą pracujesz
- Po aktualizacji uruchom ponownie aplikację `.env`

## Dodatkowe materiały

- [Przewodnik konfiguracji kursu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Wytyczne dotyczące współtworzenia](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodeks postępowania](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Zasady bezpieczeństwa](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbiór zaawansowanych przykładów kodu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Uwagi dotyczące konkretnego projektu

- To jest **repozytorium edukacyjne** skoncentrowane na nauce, a nie na kodzie produkcyjnym
- Przykłady są celowo proste i skupiają się na nauczaniu koncepcji
- Jakość kodu jest równoważona z jego przejrzystością edukacyjną
- Każda lekcja jest samodzielna i można ją ukończyć niezależnie
- Repozytorium obsługuje wielu dostawców API: Azure OpenAI, OpenAI, Microsoft Foundry Models oraz dostawców działających offline, takich jak Foundry Local i Ollama
- Treści są wielojęzyczne, a procesy tłumaczenia są zautomatyzowane
- Aktywna społeczność na Discordzie, gdzie można zadawać pytania i uzyskać pomoc

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->