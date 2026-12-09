# Konfiguracja lokalna 🖥️

**Skorzystaj z tego przewodnika, jeśli wolisz uruchamiać wszystko na własnym laptopie.**   
Masz dwie możliwości: **(A) natywny Python + środowisko wirtualne** lub **(B) kontener deweloperski VS Code z Dockerem**.  
Wybierz tę, która wydaje Ci się łatwiejsza — obie pozwalają przerobić te same lekcje.

## 1.  Wymagania wstępne

| Narzędzie          | Wersja / uwagi                                                                       |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (pobierz z <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) dla przykładów TypeScript w lekcjach 6–9 i 11 |
| **Git**            | Najnowsza wersja (dostępna z Xcode / Git for Windows / menedżerem pakietów Linuxa)    |
| **VS Code**        | Opcjonalny, ale zalecany <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Tylko* dla opcji B. Bezpłatna instalacja: <https://docs.docker.com/desktop/>                |

> 💡 **Wskazówka** – Sprawdź narzędzia w terminalu:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

W przypadku przykładów TypeScript sprawdź `node --version` przed zainstalowaniem zależności. W każdym katalogu z przykładami uruchom `npm ci`, `npm run build` i `npm start`. Pozostaw dołączony kompilator TypeScript 5: przykłady korzystają z `ts-node`, które wymaga API kompilatora niedostępnego w TypeScript 7.

## 2.  Opcja A – natywny Python (najszybsza)

### Krok 1  Sklonuj to repozytorium

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Krok 2 Utwórz i aktywuj środowisko wirtualne

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Wiersz polecenia powinien teraz zaczynać się od (.venv) — oznacza to, że jesteś w środowisku.

### Krok 3 Zainstaluj zależności

```bash
pip install -r requirements.txt
```

Przejdź do sekcji 3 dotyczącej [kluczy API](#3-add-your-api-keys)

## 2. Opcja B – kontener deweloperski VS Code (Docker)

To repozytorium i kurs skonfigurowaliśmy z użyciem [kontenera deweloperskiego](https://containers.dev?WT.mc_id=academic-105485-koreyst), który zawiera uniwersalne środowisko uruchomieniowe obsługujące programowanie w Python3, .NET, Node.js i Java. Powiązana konfiguracja jest zdefiniowana w pliku `devcontainer.json`, znajdującym się w folderze `.devcontainer/` w katalogu głównym tego repozytorium.

>**Dlaczego warto wybrać tę opcję?**
>Środowisko identyczne z Codespaces; brak rozbieżności w zależnościach.

### Krok 0 Zainstaluj dodatkowe elementy

Docker Desktop – sprawdź, czy ```docker --version``` działa.
Rozszerzenie VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Krok 1 Otwórz repozytorium w VS Code

Plik ▸ Otwórz folder…  → generative-ai-for-beginners

VS Code wykryje .devcontainer/ i wyświetli monit.

### Krok 2 Otwórz ponownie w kontenerze

Kliknij „Otwórz ponownie w kontenerze”. Docker zbuduje obraz (za pierwszym razem zajmuje to około 3 min).
Gdy pojawi się wiersz polecenia terminala, będziesz już w kontenerze.

## 2.  Opcja C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) to lekki instalator służący do instalacji [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona oraz kilku pakietów.
Sama Conda to menedżer pakietów, który ułatwia konfigurację i przełączanie się między różnymi [**środowiskami wirtualnymi**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Pythona i pakietami. Przydaje się też do instalowania pakietów niedostępnych za pośrednictwem `pip`.

### Krok 0  Zainstaluj Minicondę

Skorzystaj z [przewodnika instalacji MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst), aby ją skonfigurować.

```bash
conda --version
```

### Krok 1 Utwórz środowisko wirtualne

Utwórz nowy plik środowiska (*environment.yml*). Jeśli korzystasz z Codespaces, utwórz go w katalogu `.devcontainer`, czyli `.devcontainer/environment.yml`.

### Krok 2  Wypełnij plik środowiska

Dodaj poniższy fragment do pliku  `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### Krok 3 Utwórz środowisko Conda

Uruchom poniższe polecenia w wierszu polecenia/terminalu

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

W razie problemów zapoznaj się z [przewodnikiem po środowiskach Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

## 2  Opcja D – klasyczny Jupyter / Jupyter Lab (w przeglądarce)

> **Dla kogo jest ta opcja?**  
> Dla osób, które lubią klasyczny interfejs Jupyter lub chcą uruchamiać notesy bez VS Code.  

### Krok 1  Upewnij się, że Jupyter jest zainstalowany

Aby uruchomić Jupyter lokalnie, otwórz terminal/wiersz polecenia, przejdź do katalogu kursu i wykonaj:

```bash
jupyter notebook
```

lub

```bash
jupyterhub
```

Spowoduje to uruchomienie instancji Jupyter, a adres URL umożliwiający dostęp do niej zostanie wyświetlony w oknie wiersza polecenia.

Po otwarciu adresu URL zobaczysz konspekt kursu i będziesz mieć możliwość przejścia do dowolnego pliku `*.ipynb`. Na przykład `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Dodaj klucze API

Podczas tworzenia dowolnego rodzaju aplikacji ważne jest bezpieczne przechowywanie kluczy API. Zalecamy, aby nie umieszczać kluczy API bezpośrednio w kodzie. Przekazanie tych danych do publicznego repozytorium może doprowadzić do problemów z bezpieczeństwem, a nawet niepożądanych kosztów, jeśli wykorzysta je osoba o złych zamiarach.
Oto przewodnik krok po kroku, jak utworzyć plik `.env` dla Pythona i dodać dane uwierzytelniające Microsoft Foundry Models:

> **Uwaga:** Ten przewodnik korzysta z [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcja 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) wymaga Pythona 3.11+ i używa uwierzytelniania Microsoft Entra ID zamiast kluczy API modeli; postępuj zgodnie z instrukcjami konfiguracji w tej lekcji. Wolisz pracować całkowicie offline? Zobacz [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Przejdź do katalogu projektu**: Otwórz terminal lub wiersz polecenia i przejdź do katalogu głównego projektu, w którym chcesz utworzyć plik `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Utwórz plik `.env`**: Użyj preferowanego edytora tekstu, aby utworzyć nowy plik o nazwie `.env`. Jeśli korzystasz z wiersza polecenia, możesz użyć `touch` (w systemach Unix) lub `echo` (w systemie Windows):

   Systemy Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edytuj plik `.env`**: Otwórz plik `.env` w edytorze tekstu (np. VS Code, Notepad++ lub innym edytorze). Dodaj do pliku poniższe wiersze, zastępując symbole zastępcze rzeczywistym punktem końcowym projektu Microsoft Foundry i kluczem API:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Zapisz plik**: Zapisz zmiany i zamknij edytor tekstu.

5. **Zainstaluj `python-dotenv`**: Jeśli jeszcze tego nie zrobiono, zainstaluj pakiet `python-dotenv`, aby załadować zmienne środowiskowe z pliku `.env` do aplikacji Python. Możesz go zainstalować za pomocą `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Załaduj zmienne środowiskowe w skrypcie Python**: W skrypcie Python użyj pakietu `python-dotenv`, aby załadować zmienne środowiskowe z pliku `.env`:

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

To wszystko! Plik `.env` został utworzony, dane uwierzytelniające Microsoft Foundry Models dodane, a następnie załadowane do aplikacji Python.

🔐 Nigdy nie zatwierdzaj pliku .env — jest już uwzględniony w .gitignore.
Pełne instrukcje dotyczące dostawców znajdziesz w [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Co dalej?

| Chcę…                 | Przejdź do…                                                             |
|---------------------|-------------------------------------------------------------------------|
| Rozpocząć lekcję 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Skonfigurować dostawcę LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Poznać innych uczestników | [Dołącz do naszego Discorda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Rozwiązywanie problemów

| Objaw                                     | Rozwiązanie                                                     |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Dodaj Pythona do PATH lub otwórz ponownie terminal po instalacji |
| `pip` nie może zbudować kół (Windows)       | `pip install --upgrade pip setuptools wheel`, a następnie ponów próbę.        |
| `ModuleNotFoundError: dotenv`             | Uruchom `pip install -r requirements.txt` (środowisko nie zostało zainstalowane).   |
| Kompilacja Dockera kończy się błędem *No space left* | Docker Desktop ▸ *Ustawienia* ▸ *Zasoby* → zwiększ rozmiar dysku. |
| VS Code ciągle prosi o ponowne otwarcie         | Możliwe, że aktywne są obie opcje; wybierz jedną (venv **lub** kontener)|
| Błędy OpenAI 401 / 429                   | Sprawdź wartość `OPENAI_API_KEY` / limity częstotliwości żądań.             |
| Błędy podczas korzystania z Conda                        | Zainstaluj biblioteki Microsoft AI za pomocą `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->