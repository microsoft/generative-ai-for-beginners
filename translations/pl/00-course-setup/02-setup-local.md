# Konfiguracja lokalna 🖥️

**Skorzystaj z tego przewodnika, jeśli wolisz uruchamiać wszystko na własnym laptopie.**   
Masz dwie możliwości: **(A) natywny Python + środowisko wirtualne** lub **(B) kontener deweloperski VS Code z Dockerem**.  
Wybierz opcję, która wydaje Ci się łatwiejsza — obie prowadzą do tych samych lekcji.

**Kod lokalny i lokalne wnioskowanie to różne rzeczy.** Poniższe opcje instalują narzędzia kursu
na Twoim komputerze; przykłady w chmurze nadal wymagają odpowiedniego dostawcy. Do wnioskowania na urządzeniu
użyj natywnego środowiska i diagnostyki [Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces nie może uzyskać dostępu do adresu loopback laptopa, a w kontenerze
`localhost` odnosi się do tego kontenera, a nie do komputera hosta.

## 1. Wymagania wstępne

| Narzędzie               | Wersja / Uwagi                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) zalecany; minimum to Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) do przykładów w TypeScript z lekcji 6–9 i 11 |
| **Git**            | Najnowsza (dostarczany z Xcode / Git dla Windows / menedżer pakietów Linuksa)                   |
| **VS Code**        | Opcjonalny, ale zalecany <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Tylko* w przypadku opcji B. Bezpłatna instalacja: <https://docs.docker.com/desktop/>                |

> 💡 **Wskazówka** – Sprawdź narzędzia w terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

W przypadku przykładów w TypeScript sprawdź `node --version` przed zainstalowaniem zależności. W katalogu każdego przykładu uruchom `npm ci`, `npm run build`, a następnie `npm start`. Zachowaj dołączony kompilator TypeScript 5: przykłady używają `ts-node`, które wymaga API kompilatora niedostępnego w TypeScript 7.

Python 3.14 otrzymuje poprawki błędów i zabezpieczeń od zespołu Python. Wersje Python
3.12 i 3.13 nadal otrzymują poprawki zabezpieczeń, ale nie są zalecanym
punktem wyjścia dla nowego środowiska. Sprawdź [status wersji Pythona](https://devguide.python.org/versions/)
przy wyborze interpretera.

Zacznij od zalecanej wersji, zamiast zakładać, że nowsze wydanie Pythona
ma pakiety do każdej lekcji. W szczególności biblioteka FAISS używana w lekcji 20
wymaga kompilacji odpowiedniej dla Twojej wersji Pythona i systemu operacyjnego.

## 2. Opcja A – natywny Python (najszybsza)

### Krok 1. Sklonuj to repozytorium

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2. Utwórz i aktywuj środowisko wirtualne

Najpierw uruchom `python --version` aby sprawdzić, którego interpretera używa terminal.
Jeśli aktualizujesz istniejące środowisko, utwórz nowe, korzystając z nowszej
instalacji Pythona, zamiast kopiować stare środowisko. Środowisko wirtualne
oddziela pakiety tego kursu od innych projektów.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Wiersz polecenia powinien teraz zaczynać się od (.venv)— oznacza to, że jesteś wewnątrz środowiska.

### Krok 3. Zainstaluj zależności

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Jeśli lekcja ma własny `requirements.txt`, utwórz dla niej osobne środowisko wirtualne
i zainstaluj zamiast tego ten plik. Dzięki temu wersje pakietów SDK pozostaną zgodne;
na przykład lekcja 17 korzysta z osobnego, przypiętego zestawu Agent Framework.

Przejdź do sekcji 3, dotyczącej [kluczy API](#3-add-your-api-keys)

## 2. Opcja B – kontener deweloperski VS Code (Docker)

Skonfigurowaliśmy to repozytorium i kurs z użyciem [kontenera deweloperskiego](https://containers.dev?WT.mc_id=academic-105485-koreyst) który zawiera narzędzia .NET, Node.js i Java z obrazu Universal oraz wybiera Python 3.14.11. Konfiguracja znajduje się w pliku `.devcontainer/devcontainer.json`. Podczas otwierania notesu wybierz jądro **Python (kursu GenAI)** .

>**Dlaczego warto wybrać tę opcję?**
>Środowisko identyczne jak w Codespaces; bez rozbieżności w zależnościach.

### Krok 0. Zainstaluj dodatki

Docker Desktop — sprawdź, czy ```docker --version``` działa.
rozszerzenie VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Krok 1. Otwórz repozytorium w VS Code

Plik ▸ Otwórz folder… → generative-ai-for-beginners

VS Code wykryje .devcontainer/ i wyświetli monit.

### Krok 2. Otwórz ponownie w kontenerze

Kliknij „Otwórz ponownie w kontenerze”. Pierwsza kompilacja może potrwać kilka minut, ponieważ instalowane są Python i pakiety kursu.
Gdy pojawi się wiersz polecenia terminala, będziesz już w kontenerze.

## 2. Opcja C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) to lekki instalator służący do instalowania [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona oraz kilku pakietów.
Conda to menedżer pakietów, który ułatwia konfigurowanie i przełączanie się między różnymi środowiskami [**wirtualnymi**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) oraz pakietami. Przydaje się też do instalowania pakietów niedostępnych za pośrednictwem `pip`.

### Krok 0. Zainstaluj Minicondę

Postępuj zgodnie z [przewodnikiem instalacji MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) aby ją skonfigurować.

```bash
conda --version
```

### Krok 1. Utwórz środowisko wirtualne

Użyj udostępnionego `.devcontainer/environment.yml` pliku z katalogu głównego repozytorium.

### Krok 2. Wypełnij plik środowiska

Plik wybiera najnowszą poprawkową wersję Pythona 3.14 dostępną w kanale Conda `defaults`
. Pakiety Conda mogą pojawić się później niż wydanie Python.org; użyj opcji A,
jeśli potrzebujesz od razu dokładnie interpretera Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Krok 3. Utwórz środowisko Conda

Uruchom poniższe polecenia w terminalu/wiersza polecenia

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jeśli napotkasz problemy, zapoznaj się z [przewodnikiem po środowiskach Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. Opcja D – klasyczny Jupyter / Jupyter Lab (w przeglądarce)

> **Dla kogo jest ta opcja?**  
> Dla każdego, kto lubi klasyczny interfejs Jupyter lub chce uruchamiać notesy bez VS Code.  

### Krok 1. Upewnij się, że Jupyter jest zainstalowany

Aby uruchomić Jupyter lokalnie, otwórz terminal/wiersza polecenia, przejdź do katalogu kursu i wykonaj:

```bash
jupyter notebook
```

lub

```bash
jupyterhub
```

Spowoduje to uruchomienie instancji Jupyter, a adres URL umożliwiający dostęp do niej zostanie wyświetlony w oknie wiersza polecenia.

Po otwarciu adresu URL zobaczysz spis treści kursu i będziesz móc przejść do dowolnego `*.ipynb` pliku. Na przykład `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodaj klucze API

Podczas tworzenia dowolnego rodzaju aplikacji ważne jest bezpieczne przechowywanie kluczy API. Zalecamy, aby nie umieszczać żadnych kluczy API bezpośrednio w kodzie. Zatwierdzenie takich danych w publicznym repozytorium może prowadzić do problemów z bezpieczeństwem, a nawet niepożądanych kosztów, jeśli wykorzysta je osoba o złych zamiarach.
Oto przewodnik krok po kroku, jak utworzyć plik `.env` dla Pythona i dodać dane uwierzytelniające Microsoft Foundry Models:

> **Uwaga:** W tej sekcji skonfigurujesz przykłady [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) korzystające z klucza. Jeśli zasób nie zezwala na klucze API, nie włączaj ich na potrzeby kursu: skorzystaj z konfiguracji bezkluczowej dla [lekcji 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) lub [lekcji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local nie wymaga klucza do chmury, ale początkowe pobranie modeli/wymaga połączenia sieciowego, a okres wsparcia wersji zapoznawczej nie został jeszcze potwierdzony.

1. **Przejdź do katalogu projektu**: Otwórz terminal lub wiersz polecenia i przejdź do katalogu głównego projektu, w którym chcesz utworzyć plik `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Utwórz `.env` plik**: Użyj wybranego edytora tekstu, aby utworzyć nowy plik o nazwie `.env`. Jeśli używasz wiersza polecenia, możesz skorzystać z `touch` (w systemach Unix) lub `echo` (w systemie Windows):

   Systemy Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edytuj `.env` plik**: Otwórz plik `.env` w edytorze tekstu (np. VS Code, Notepad++ lub innym edytorze). Dodaj do pliku poniższe wiersze, zastępując symbole zastępcze właściwym punktem końcowym projektu Microsoft Foundry i kluczem API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Zapisz plik**: Zapisz zmiany i zamknij edytor tekstu.

5. **Zainstaluj `python-dotenv`**: Jeśli jeszcze tego nie zrobiono, trzeba zainstalować pakiet `python-dotenv` do wczytywania zmiennych środowiskowych z pliku `.env` do aplikacji Python. Możesz go zainstalować za pomocą `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Wczytaj zmienne środowiskowe w skrypcie Python**: W skrypcie Python użyj pakietu `python-dotenv` do wczytania zmiennych środowiskowych z pliku `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

To wszystko! Udało Ci się utworzyć plik `.env` , dodać dane uwierzytelniające Microsoft Foundry Models i wczytać je do aplikacji Python.

🔐 Nigdy nie zatwierdzaj pliku .env — jest już ujęty w .gitignore.
Pełne instrukcje dotyczące dostawców znajdziesz w [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Co dalej?

| Chcę…          | Przejdź do…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Rozpocząć lekcję 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Skonfigurować dostawcę LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Poznać innych uczestników | [Dołącz do naszego Discorda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Rozwiązywanie problemów

| Objaw                                   | Rozwiązanie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodaj Pythona do PATH lub otwórz ponownie terminal po instalacji            |
| `pip` nie można zbudować pakietów wheel (Windows)       | `pip install --upgrade pip setuptools wheel` i spróbuj ponownie.        |
| `ModuleNotFoundError: dotenv`             | Uruchom `pip install -r requirements.txt` (środowisko nie zostało zainstalowane).   |
| Kompilacja Dockera kończy się niepowodzeniem *Brak miejsca*        | Docker Desktop ▸ *Ustawienia* ▸ *Zasoby* → zwiększ rozmiar dysku. |
| VS Code wciąż prosi o ponowne otwarcie         | Możliwe, że aktywne są obie opcje; wybierz jedną (venv **lub** kontener)|
| Błąd OpenAI 401 / błędy 429                   | Sprawdź `OPENAI_API_KEY` wartość / limity szybkości żądań.             |
| Conda nie może znaleźć żądanej wersji Pythona    | Sprawdź dostępne wersje w wybranym kanale albo użyj opcji A, aby zainstalować wydanie z Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->