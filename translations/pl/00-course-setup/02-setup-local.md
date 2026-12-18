# Konfiguracja lokalna 🖥️

**Skorzystaj z tego przewodnika, jeśli wolisz uruchamiać wszystko na własnym laptopie.**   
Masz dwie możliwości: **(A) natywny Python + środowisko wirtualne** lub **(B) kontener deweloperski VS Code z Dockerem**.  
Wybierz łatwiejszą opcję — obie prowadzą do tych samych lekcji.

## 1.  Wymagania wstępne

| Narzędzie               | Wersja / Uwagi                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) zalecany; minimum to Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) do przykładów TypeScript w lekcjach 6–9 i 11 |
| **Git**            | Najnowsza (dołączony do Xcode / Git for Windows / menedżer pakietów systemu Linux)                   |
| **VS Code**        | Opcjonalny, ale zalecany <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Tylko* w przypadku opcji B. Bezpłatna instalacja: <https://docs.docker.com/desktop/>                |

> 💡 **Wskazówka** – Sprawdź narzędzia w terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

W przypadku przykładów TypeScript sprawdź `node --version` przed instalacją zależności. W każdym katalogu z przykładem uruchom `npm ci`, `npm run build`, a następnie `npm start`. Zachowaj dołączony kompilator TypeScript 5: przykłady korzystają z `ts-node`, które wymaga interfejsu API kompilatora niedostępnego w TypeScript 7.

Python 3.14 otrzymuje poprawki błędów i zabezpieczeń od zespołu Python. Python
3.12 i 3.13 nadal otrzymują poprawki zabezpieczeń, ale nie są zalecanym
punktem wyjścia dla nowego środowiska. Sprawdź [stan wersji Pythona](https://devguide.python.org/versions/)
przy wyborze interpretera.

Zacznij od zalecanej wersji, zamiast zakładać, że nowsze wydanie Pythona
ma pakiety do każdej lekcji. W szczególności biblioteka FAISS używana w lekcji 20
wymaga kompilacji dla używanej wersji Pythona i systemu operacyjnego.

## 2.  Opcja A – natywny Python (najszybsza)

### Krok 1  Sklonuj to repozytorium

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2 Utwórz i aktywuj środowisko wirtualne

Najpierw uruchom `python --version` aby sprawdzić, którego interpretera używa terminal.
Jeśli aktualizujesz istniejące środowisko, utwórz nowe przy użyciu nowszej
instalacji Pythona, zamiast kopiować stare środowisko. Środowisko wirtualne
oddziela pakiety tego kursu od pakietów innych projektów.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Wiersz polecenia powinien teraz zaczynać się od (.venv)— oznacza to, że jesteś w środowisku.

### Krok 3 Zainstaluj zależności

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Jeśli lekcja ma własny plik `requirements.txt`, utwórz osobne środowisko wirtualne
dla tej lekcji i zainstaluj właśnie ten plik. Dzięki temu wersje jej zestawu SDK pozostaną spójne;
na przykład lekcja 17 korzysta z osobnego, przypiętego zestawu Agent Framework.

Przejdź do sekcji 3 dotyczącej [kluczy API](#3-add-your-api-keys)

## 2. Opcja B – kontener deweloperski VS Code (Docker)

Skonfigurowaliśmy to repozytorium i kurs z użyciem [kontenera deweloperskiego](https://containers.dev?WT.mc_id=academic-105485-koreyst) który zapewnia narzędzia .NET, Node.js i Java z obrazu Universal oraz wybiera Python 3.14.11. Konfiguracja znajduje się w `.devcontainer/devcontainer.json`. Otwierając notes, wybierz jądro **Python (kursu GenAI)** .

>**Dlaczego warto wybrać tę opcję?**
>Środowisko identyczne z Codespaces; brak rozbieżności między zależnościami.

### Krok 0 Zainstaluj dodatki

Docker Desktop – upewnij się, że ```docker --version``` działa.
Rozszerzenie VS Code Remote – Containers (Identyfikator: ms-vscode-remote.remote-containers).

### Krok 1 Otwórz repozytorium w VS Code

Plik ▸ Otwórz folder… → generative-ai-for-beginners

VS Code wykryje .devcontainer/ i wyświetli monit.

### Krok 2 Otwórz ponownie w kontenerze

Kliknij „Otwórz ponownie w kontenerze”. Pierwsza kompilacja może potrwać kilka minut, podczas gdy instalowane są Python i pakiety kursu.
Gdy pojawi się wiersz polecenia terminala, będziesz już w kontenerze.

## 2.  Opcja C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) to lekki instalator służący do instalowania [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona, a także kilku pakietów.
Conda to menedżer pakietów, który ułatwia konfigurowanie różnych środowisk [**wirtualnych**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) i przełączanie się między nimi oraz pakietami. Przydaje się też do instalowania pakietów niedostępnych za pośrednictwem `pip`.

### Krok 0  Zainstaluj Minicondę

Postępuj zgodnie z [przewodnikiem instalacji MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) , aby ją skonfigurować.

```bash
conda --version
```

### Krok 1 Utwórz środowisko wirtualne

Użyj dostarczonego pliku `.devcontainer/environment.yml` z katalogu głównego repozytorium.

### Krok 2  Wypełnij plik środowiska

Plik wybiera najnowszą poprawkową wersję Pythona 3.14 dostępną w kanale `defaults`
. Pakiety Conda mogą pojawić się później niż wydanie na Python.org; użyj opcji A,
jeśli potrzebujesz od razu dokładnie interpretera Python 3.14.11.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Krok 3 Utwórz środowisko Conda

Uruchom poniższe polecenia w/terminalu

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jeśli napotkasz problemy, skorzystaj z [przewodnika po środowiskach Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2  Opcja D – klasyczny Jupyter / Jupyter Lab (w przeglądarce)

> **Dla kogo jest ta opcja?**  
> Dla osób, które lubią klasyczny interfejs Jupyter lub chcą uruchamiać notesy bez VS Code.  

### Krok 1  Upewnij się, że Jupyter jest zainstalowany

Aby uruchomić Jupyter lokalnie, otwórz/wiersz polecenia terminala, przejdź do katalogu kursu i wykonaj:

```bash
jupyter notebook
```

lub

```bash
jupyterhub
```

Uruchomi to instancję Jupyter, a adres URL umożliwiający dostęp pojawi się w oknie wiersza polecenia.

Po otwarciu adresu URL zobaczysz spis treści kursu i będziesz móc przejść do dowolnego `*.ipynb` pliku. Na przykład `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodaj klucze API

Podczas tworzenia dowolnej aplikacji ważne jest bezpieczne przechowywanie kluczy API. Zalecamy, aby nie umieszczać kluczy API bezpośrednio w kodzie. Zatwierdzenie tych danych w publicznym repozytorium może powodować problemy z bezpieczeństwem, a nawet niechciane koszty, jeśli wykorzysta je osoba o złych zamiarach.
Oto instrukcja krok po kroku, jak utworzyć plik `.env` dla Pythona i dodać dane uwierzytelniające Microsoft Foundry Models:

> **Uwaga:** W tym przewodniku używamy [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcja 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) korzysta z tego samego minimalnego wymagania dotyczącego Pythona i uwierzytelniania Microsoft Entra ID zamiast kluczy API modelu; postępuj zgodnie z instrukcjami konfiguracji dla tej lekcji. Wolisz pracować całkowicie offline? Zobacz [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Przejdź do katalogu projektu**: Otwórz terminal lub wiersz polecenia i przejdź do katalogu głównego projektu, w którym chcesz utworzyć plik `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Utwórz plik `.env` Plik**: Użyj wybranego edytora tekstu, aby utworzyć nowy plik o nazwie `.env`. Jeśli korzystasz z wiersza polecenia, możesz użyć `touch` (w systemach Unix) lub `echo` (w systemie Windows):

   Systemy Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edytuj plik `.env` Plik**: Otwórz plik `.env` w edytorze tekstu (np. VS Code, Notepad++ lub dowolnym innym edytorze). Dodaj do pliku poniższe wiersze, zastępując symbole zastępcze adresem endpointu projektu Microsoft Foundry i kluczem API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Zapisz plik**: Zapisz zmiany i zamknij edytor tekstu.

5. **Zainstaluj `python-dotenv`**: Jeśli jeszcze tego nie zrobiono, zainstaluj pakiet `python-dotenv` do wczytywania zmiennych środowiskowych z pliku `.env` do aplikacji Python. Możesz go zainstalować za pomocą `pip`:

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

🔐 Nigdy nie zatwierdzaj pliku .env — jest już uwzględniony w .gitignore.
Pełne instrukcje dotyczące dostawców znajdziesz w [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Co dalej?

| Chcę…          | Przejdź do…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Rozpocznij lekcję 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Skonfiguruj dostawcę LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Poznaj innych uczestników | [Dołącz do naszego Discorda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Rozwiązywanie problemów

| Objaw                                   | Rozwiązanie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodaj Pythona do PATH lub ponownie otwórz terminal po instalacji            |
| `pip` nie można zbudować kół (Windows)       | `pip install --upgrade pip setuptools wheel` a następnie spróbuj ponownie.        |
| `ModuleNotFoundError: dotenv`             | Uruchom `pip install -r requirements.txt` (nie zainstalowano środowiska).   |
| Kompilacja Dockera kończy się niepowodzeniem *Brak miejsca na dysku*        | Docker Desktop ▸ *Ustawienia* ▸ *Zasoby* → zwiększ rozmiar dysku. |
| VS Code ciągle prosi o ponowne otwarcie         | Możliwe, że masz aktywne obie opcje; wybierz jedną (venv **lub** kontener)|
| Błąd 401 OpenAI / błędy 429                   | Sprawdź `OPENAI_API_KEY` wartość / i limity szybkości żądań.             |
| Conda nie może znaleźć żądanej wersji Pythona    | Sprawdź dostępne wersje w wybranym kanale lub użyj opcji A, aby zainstalować wydanie z Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->