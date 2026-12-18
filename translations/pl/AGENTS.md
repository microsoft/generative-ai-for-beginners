# AGENTS.md

## Przegląd projektu

To repozytorium zawiera kompleksowy program składający się z 21 lekcji, które uczą podstaw generatywnej AI i tworzenia aplikacji. Kurs jest przeznaczony dla początkujących i obejmuje wszystko — od podstawowych pojęć po tworzenie aplikacji gotowych do wdrożenia produkcyjnego.

**Kluczowe technologie:**
- Python 3.12+ (zalecany Python 3.14.11) z bibliotekami: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript z Node.js i bibliotekami: `openai` (Azure OpenAI i Microsoft Foundry Models, oba za pośrednictwem `/openai/v1/` punktu końcowego)
- Wersja beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK wycofano 2026-08-26; nie używaj go — zamiast tego użyj `openai` SDK z usługą Foundry `/openai/v1/` zamiast tego
- Azure OpenAI Service, OpenAI API i Microsoft Foundry Models (GitHub Models wycofano pod koniec lipca 2026 r.)
- Notatniki Jupyter do nauki interaktywnej
- Dev Containers zapewniające spójne środowisko programistyczne

**Struktura repozytorium:**
- 21 ponumerowanych katalogów lekcji (00-21) zawierających pliki README, przykłady kodu i zadania
- Wiele implementacji: przykłady w językach Python, TypeScript, a czasem także .NET
- Katalog tłumaczeń z wersjami w ponad 40 językach
- Scentralizowana konfiguracja za pomocą `.env` pliku (użyj `.env.copy` jako szablonu)

## Polecenia konfiguracji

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

Używaj Pythona 3.14.11 w nowych środowiskach. Python 3.12 to minimalna obsługiwana wersja.
Utwórz osobne środowisko dla lekcji z własnym plikiem wymagań.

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

Repozytorium zawiera `.devcontainer` konfigurację dla GitHub Codespaces lub VS Code z rozszerzeniem Dev Containers:

1. Otwórz repozytorium w GitHub Codespaces lub VS Code z rozszerzeniem Dev Containers
2. Dev Container automatycznie:
   - Zainstaluje zależności Python z `requirements.txt`
   - Uruchomi skrypt post-create (`.devcontainer/post-create.sh`)
   - Skonfiguruje jądro Jupyter

## Przepływ pracy programistycznej

### Zmienne środowiskowe

Wszystkie lekcje wymagające dostępu do API korzystają ze zmiennych środowiskowych zdefiniowanych w `.env`:

- `OPENAI_API_KEY` - Dla OpenAI API
- `AZURE_OPENAI_API_KEY` - Dla Azure OpenAI w Microsoft Foundry (Usługa Azure OpenAI jest teraz częścią Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Adres URL punktu końcowego Azure OpenAI (Punkt końcowy zasobu Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Nazwa wdrożenia modelu do uzupełniania czatu (domyślnie w kursie: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Nazwa wdrożenia modelu osadzeń (domyślnie w kursie: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Wersja API (domyślnie: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Dla modeli Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - Podstawowy adres URL zasobu Microsoft Foundry (np. `https://<resource-name>.services.ai.azure.com`, bez `/models` sufiksu) dla katalogu modeli obejmującego wielu dostawców; przykłady dodają `/openai/v1/` i używają `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Klucz API Microsoft Foundry Models (zastępuje wycofany `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Model nierozumujący (np. `Llama-3.3-70B-Instruct`) używany przez `temperature` przykłady, ponieważ modele rozumujące nie obsługują parametrów sterujących próbkowaniem

### Konwencje dotyczące modeli (ważne)

- **Domyślnym modelem czatu jest `gpt-5-mini`** - aktualny, niewycofany **model rozumujący** model. W 2026 r. starsze modele „mini”, które obsługują parametr temperature, (`gpt-4o-mini`, `gpt-4.1-mini`) są *wycofywane*, dlatego program nauczania ujednolicono, opierając go na rodzinie GPT-5.
- **Modele rozumujące odrzucają `temperature` i `top_p`**, i używają `max_output_tokens` (interfejsu Responses API) / `max_completion_tokens` (uzupełnień czatu) zamiast `max_tokens`. Nie **dodawaj** do `temperature`/`top_p`/`max_tokens` próbek korzystających z `gpt-5-mini`.
- **Aby zademonstrować `temperature`**, przykłady wykorzystują **Llama** model (`Llama-3.3-70B-Instruct`) za pośrednictwem punktu końcowego Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Modele rozumujące należy ukierunkowywać za pomocą inżynierii promptów i mechanizmów kontroli rozumowania, a nie parametrów próbkowania.
- **Dostrajanie (lekcja 18)** zachowuje `gpt-4.1-mini`: GPT-5 obsługuje wyłącznie dostrajanie przez uczenie ze wzmocnieniem (RFT), a nie nadzorowane dostrajanie (SFT) pokazane w tej lekcji.
- Lekcje 20 (Mistral) i 21 (Meta) zachowują `temperature`/`max_tokens` ponieważ dotyczą modeli Mistral/i Llama, które je obsługują.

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

### Uruchamianie notesów Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Praca z różnymi typami lekcji

- **"Lekcje „Learn”**: koncentrują się na dokumentacji README.md i zagadnieniach
- **"Lekcje „Build”**: zawierają działające przykłady kodu w Pythonie i TypeScript
- Każda lekcja zawiera plik README.md z teorią, omówieniem kodu i linkami do materiałów wideo

## Wytyczne dotyczące stylu kodu

### Python

- Używaj `python-dotenv` do zarządzania zmiennymi środowiskowymi
- Importuj `openai` bibliotekę do interakcji z API
- Używaj `pylint` do lintowania (niektóre przykłady zawierają `# pylint: disable=all` dla uproszczenia)
- Przestrzegaj konwencji nazewnictwa PEP 8
- Przechowuj dane uwierzytelniające API w pliku `.env` , nigdy w kodzie

### TypeScript

- Użyj `dotenv` pakietu do obsługi zmiennych środowiskowych
- Konfiguracja TypeScript w `tsconfig.json` dla każdej aplikacji
- Użyj pakietu `openai` zarówno dla Azure OpenAI, jak i Microsoft Foundry Models (skonfiguruj klienta, aby korzystał z `/openai/v1/` punktu końcowego). Wywołaj `client.responses.create` dla modeli OpenAI, takich jak `gpt-5-mini`; użyj `client.chat.completions.create` w przypadku modeli innych niż OpenAI (np. Llama, Mistral) oraz w przypadku `temperature` demonstracji
- Użyj `nodemon` do programowania z automatycznym ponownym ładowaniem
- Zbuduj przed uruchomieniem: `npm run build` następnie `npm start`

### Ogólne konwencje

- Przykłady kodu powinny być proste i mieć charakter edukacyjny
- Dodawaj komentarze wyjaśniające najważniejsze zagadnienia
- Kod każdej lekcji powinien być samodzielny i możliwy do uruchomienia
- Stosuj spójne nazewnictwo: `aoai-` prefiks dla Azure OpenAI, `oai-` dla OpenAI API, `githubmodels-` dla Microsoft Foundry Models (prefiks zachowany ze starszej epoki GitHub Models)

## Wytyczne dotyczące dokumentacji

### Styl Markdown

- Używaj opisowych linków Markdown, umieszczając tekst linku w nawiasach kwadratowych, a URL w nawiasach okrągłych
- Linki względne muszą zaczynać się od `./` lub `../`
- Wszystkie linki do domen Microsoft muszą zawierać identyfikator śledzenia: `?WT.mc_id=academic-105485-koreyst`
- Linki prowadzące do wygenerowanego `translations/` katalogu nie wymagają identyfikatorów śledzenia; ich pliki docelowe nadal muszą istnieć
- Nie umieszczaj w adresach URL lokalizacji specyficznych dla danego kraju (unikaj `/en-us/`)
- Obrazy przechowywane w `./images` folderze, używając opisowych nazw
- W nazwach plików używaj znaków alfabetu angielskiego, cyfr i myślników

### Obsługa tłumaczeń

- Repozytorium obsługuje ponad 40 języków za pośrednictwem zautomatyzowanych GitHub Actions
- Tłumaczenia przechowuj w katalogu `translations/` katalog
- Nie przesyłaj niekompletnych tłumaczeń
- Tłumaczenia maszynowe nie są akceptowane
- Przetłumaczone obrazy przechowuj w katalogu `translated_images/` katalog

## Testowanie i walidacja

### Kontrole przed przesłaniem

To repozytorium używa GitHub Actions do walidacji. Przed przesłaniem PR-ów:

1. **Sprawdź linki w Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Testowanie ręczne**:
   - Przetestuj przykłady w Pythonie: aktywuj środowisko wirtualne i uruchom skrypty
   - Przetestuj przykłady TypeScript: `npm install`, `npm run build`, `npm start`
   - Sprawdź, czy zmienne środowiskowe są poprawnie skonfigurowane
   - Sprawdź, czy klucze API działają z przykładami kodu

3. **Przykłady kodu**:
   - Upewnij się, że cały kod działa bez błędów
   - W stosownych przypadkach przetestuj zarówno interfejs API Azure OpenAI, jak i OpenAI
   - Sprawdź, czy przykłady działają z modelami Microsoft Foundry Models tam, gdzie są obsługiwane

### Testy automatyczne

Uruchom testy współdzielonych funkcji pomocniczych oraz kontrolę regresji próbek naukowych z katalogu głównego repozytorium:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Testy naukowe uruchamiają kod notatnika z rzeczywistymi bibliotekami numerycznymi i syntetycznymi
odpowiedziami dostawców. Nie weryfikują dostępności modeli na żywo, danych uwierzytelniających ani
działania usługi. Testy dostawców na żywo przeprowadzaj osobno i nigdy nie umieszczaj ich sekretów w repozytorium.

## Wytyczne dotyczące pull requestów

### Przed przesłaniem

1. W stosownych przypadkach przetestuj zmiany w kodzie zarówno w Pythonie, jak i TypeScript
2. Uruchom walidację Markdown (jest automatycznie uruchamiana przy PR)
3. Upewnij się, że identyfikatory śledzenia znajdują się we wszystkich adresach URL Microsoft
4. Sprawdź, czy linki względne są prawidłowe
5. Sprawdź, czy obrazy są poprawnie przywołane

### Format tytułu PR

- Używaj opisowych tytułów: `[Lesson 06] Fix Python example typo` lub `Update README for lesson 08`
- W stosownych przypadkach podawaj numery zgłoszeń: `Fixes #123`

### Opis PR

- Wyjaśnij, co i dlaczego zostało zmienione
- Dodaj linki do powiązanych zgłoszeń
- W przypadku zmian w kodzie określ, które przykłady zostały przetestowane
- W przypadku PR-ów z tłumaczeniami dołącz wszystkie pliki, aby zapewnić kompletne tłumaczenie

### Wymagania dotyczące współtworzenia

- Podpisz Microsoft CLA (automatycznie przy pierwszym PR)
- Przed wprowadzeniem zmian utwórz fork repozytorium na swoim koncie
- Jeden PR na logiczną zmianę (nie łącz niezwiązanych poprawek)
- W miarę możliwości skupiaj się na niewielkim zakresie zmian w PR-ach

## Typowe przepływy pracy

### Dodawanie nowego przykładu kodu

1. Przejdź do odpowiedniego katalogu lekcji
2. Utwórz przykład w podkatalogu `python/` lub `typescript/`
3. Stosuj konwencję nazewnictwa: `{provider}-{example-name}.{py|ts|js}`
4. Przetestuj przy użyciu rzeczywistych poświadczeń API
5. Udokumentuj wszelkie nowe zmienne środowiskowe w pliku README lekcji

### Aktualizowanie dokumentacji

1. Edytuj README.md w katalogu lekcji
2. Stosuj się do wytycznych dotyczących Markdown (identyfikatory śledzenia, linki względne)
3. Aktualizacją tłumaczeń zajmują się GitHub Actions (nie edytuj ich ręcznie)
4. Sprawdź, czy wszystkie linki są prawidłowe

### Praca z kontenerami deweloperskimi

1. Repozytorium zawiera `.devcontainer/devcontainer.json`
2. Skrypt post-create automatycznie instaluje zależności Pythona
3. Rozszerzenia dla Pythona i Jupytera są wstępnie skonfigurowane
4. Środowisko jest oparte na `mcr.microsoft.com/devcontainers/universal:2.13`, z Pythonem 3.14.11 wybranym przez funkcję Python

## Wdrażanie i publikowanie

To repozytorium edukacyjne — nie ma procesu wdrażania. Program nauczania jest dostępny za pośrednictwem:

1. **Repozytorium GitHub**: bezpośredni dostęp do kodu i dokumentacji
2. **GitHub Codespaces**: natychmiastowe środowisko deweloperskie z wstępnie skonfigurowanym środowiskiem
3. **Microsoft Learn**: treści mogą być rozpowszechniane na oficjalnej platformie edukacyjnej
4. **docsify**: witryna dokumentacji utworzona na podstawie Markdown (zobacz `docsifytopdf.js` i `package.json`)

### Tworzenie witryny dokumentacji

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Rozwiązywanie problemów

### Typowe problemy

**Błędy importu w Pythonie**:
- Upewnij się, że środowisko wirtualne jest aktywowane
- Uruchom `pip install -r requirements.txt`
- Sprawdź, czy wersja Pythona to 3.12 lub nowsza (zalecana wersja 3.14.11)

**Błędy kompilacji TypeScript**:
- Uruchom `npm install` w katalogu danej aplikacji
- Sprawdź, czy wersja Node.js jest zgodna
- W razie potrzeby wyczyść `node_modules` i zainstaluj ponownie

**Błędy uwierzytelniania API**:
- Sprawdź, czy plik `.env` istnieje i zawiera prawidłowe wartości
- Sprawdź, czy klucze API są prawidłowe i nie wygasły
- Upewnij się, że adresy URL punktów końcowych są prawidłowe dla danego regionu

**Brakujące zmienne środowiskowe**:
- Skopiuj `.env.copy` do `.env`
- Uzupełnij wszystkie wymagane wartości dla lekcji, nad którą pracujesz
- Uruchom ponownie aplikację po zaktualizowaniu `.env`

## Dodatkowe zasoby

- [Przewodnik konfiguracji kursu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Wytyczne dotyczące współtworzenia](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Kodeks postępowania](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Zasady bezpieczeństwa](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Zbiór zaawansowanych przykładów kodu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Uwagi dotyczące konkretnego projektu

- To **repozytorium edukacyjne** skupia się na nauce, a nie na kodzie produkcyjnym
- Przykłady są celowo proste i skupiają się na nauczaniu koncepcji
- Jakość kodu jest równoważona z przejrzystością edukacyjną
- Każdą lekcję można wykonać niezależnie; nie zależy ona od pozostałych
- Repozytorium obsługuje wielu dostawców API: Azure OpenAI, OpenAI, Microsoft Foundry Models oraz dostawców działających offline, takich jak Foundry Local i Ollama
- Treści są wielojęzyczne, a ich tłumaczenie odbywa się za pomocą zautomatyzowanych przepływów pracy
- Aktywna społeczność na Discordzie służy pomocą i odpowiada na pytania

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->