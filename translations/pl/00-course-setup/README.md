# Pierwsze kroki z kursem

Bardzo się cieszymy, że rozpoczynasz ten kurs i zobaczymy, co zainspiruje Cię do zbudowania przy użyciu generatywnej AI!

Aby zapewnić Ci sukces, na tej stronie znajdziesz opis konfiguracji, wymagania techniczne oraz informacje, gdzie uzyskać pomoc w razie potrzeby.

## Kroki konfiguracji

Aby rozpocząć ten kurs, musisz wykonać następujące kroki.

### 1. Utwórz własny fork tego repozytorium

[Utwórz fork całego repozytorium](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) na swoim koncie GitHub, aby móc zmieniać kod i wykonywać zadania. Możesz także [dodać to repozytorium do ulubionych (🌟)](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst), aby łatwiej je znaleźć, podobnie jak powiązane repozytoria.

### 2. Utwórz codespace

Aby uniknąć problemów z zależnościami podczas uruchamiania kodu, zalecamy pracę z tym kursem w środowisku [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

W swoim forku: **Code -> Codespaces -> New on main**

![Okno dialogowe z przyciskami do utworzenia codespace](../../../translated_images/pl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodaj sekret na potrzeby przykładów OpenAI

1. ⚙️ Ikona koła zębatego -> Command Palette-> Codespaces : Manage user secret -> Add a new secret.
2. Wpisz nazwę OPENAI_API_KEY, wklej swój klucz i kliknij Save.

W przypadku [Lekcji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) pomiń ten krok dotyczący klucza API. Jej przykłady w Pythonie i .NET korzystają z logowania Microsoft Entra ID w projekcie Foundry. Wykonaj instrukcje dotyczące zależności i konfiguracji środowiska podane w samej lekcji, w tym zainstaluj Python 3.11+ lub .NET 8 SDK albo nowszą wersję.

### 3. Co dalej?

| Chcę…                 | Przejdź do…                                                              |
|---------------------|-------------------------------------------------------------------------|
| Rozpocząć Lekcję 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracować offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Skonfigurować dostawcę LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Poznać innych uczestników | [Dołącz do naszego Discorda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Rozwiązywanie problemów


| Objaw                                     | Rozwiązanie                                                     |
|-------------------------------------------|-----------------------------------------------------------------|
| Kompilowanie kontenera trwa ponad 10 min            | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | Terminal nie został podłączony; kliknij **+** ➜ *bash*                    |
| `401 Unauthorized` z OpenAI            | Nieprawidłowy / wygasły `OPENAI_API_KEY`                                |
| W VS Code wyświetla się „Dev container mounting…”   | Odśwież kartę przeglądarki — czasami Codespaces traci połączenie   |
| Brak jądra notebooka                   | Menu notebooka ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Systemy oparte na Uniksie:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edytuj plik `.env`**: Otwórz plik `.env` w edytorze tekstu (np. VS Code, Notepad++ lub dowolnym innym edytorze). Dodaj do pliku następujące wiersze, zastępując symbole zastępcze rzeczywistym punktem końcowym i kluczem Microsoft Foundry Models (informacje o tym, jak je uzyskać, znajdziesz w sekcji [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)):

   > **Uwaga:** W przypadku hostowanych modeli użyj [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Lekcja 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) korzysta z Microsoft Entra ID zamiast kluczy API modeli; postępuj zgodnie z instrukcjami konfiguracji zawartymi w tej lekcji.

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

I to wszystko! Utworzono plik `.env`, dodano dane logowania do Microsoft Foundry Models i załadowano je do aplikacji Python.

## Uruchamianie lokalnie na komputerze

Aby uruchamiać lokalnie przykłady w Pythonie, [zainstaluj Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) i sprawdź wymagania dotyczące swojej lekcji. Lekcja 17 wymaga Pythona 3.11+ i własnych zależności; jej alternatywna wersja w .NET wymaga .NET 8 SDK albo nowszej wersji.

Aby korzystać z repozytorium, musisz je sklonować:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Gdy wszystko będzie gotowe, możesz zaczynać!

## Kroki opcjonalne

### Instalowanie Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) to lekki instalator umożliwiający zainstalowanie [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i kilku pakietów.
Conda to menedżer pakietów, który ułatwia konfigurowanie różnych [**środowisk wirtualnych**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Pythona, przełączanie się między nimi oraz zarządzanie pakietami. Przydaje się również do instalowania pakietów, które nie są dostępne za pośrednictwem `pip`.

Aby skonfigurować Miniconda, skorzystaj z [przewodnika instalacji MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst).

Po zainstalowaniu Miniconda sklonuj [repozytorium](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jeśli jeszcze tego nie zrobiono)

Następnie utwórz środowisko wirtualne. Aby zrobić to za pomocą Conda, utwórz nowy plik środowiska (_environment.yml_). Jeśli korzystasz z Codespaces, utwórz go w katalogu `.devcontainer`, czyli `.devcontainer/environment.yml`.

Wypełnij plik środowiska poniższym fragmentem:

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

Jeśli podczas korzystania z conda wystąpią błędy, możesz ręcznie zainstalować biblioteki Microsoft AI, używając w terminalu następującego polecenia.

```
conda install -c microsoft azure-ai-ml
```

Plik środowiska określa potrzebne zależności. `<environment-name>` to nazwa, której chcesz używać dla środowiska Conda, a `<python-version>` to wersja Pythona, z której chcesz korzystać. W przypadku Lekcji 17 wybierz `3.11` lub nowszą wersję i zainstaluj zależności określone w tej lekcji — nie polegaj wyłącznie na tym ogólnym środowisku.

Po wykonaniu tych czynności utwórz środowisko Conda, uruchamiając poniższe polecenia w wierszu poleceń/terminalu

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Jeśli napotkasz problemy, zajrzyj do [przewodnika po środowiskach Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Korzystanie z Visual Studio Code z rozszerzeniem obsługującym Python

W tym kursie zalecamy korzystanie z edytora [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) z zainstalowanym [rozszerzeniem obsługującym Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst). Jest to jednak tylko zalecenie, a nie bezwzględny wymóg

> **Uwaga**: Po otwarciu repozytorium kursu w VS Code możesz skonfigurować projekt w kontenerze. Jest to możliwe dzięki [specjalnemu katalogowi `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst), który znajduje się w repozytorium kursu. Więcej na ten temat później.

> **Uwaga**: Po sklonowaniu i otwarciu katalogu w VS Code program automatycznie zasugeruje zainstalowanie rozszerzenia obsługującego Python.

> **Uwaga**: Jeśli VS Code zasugeruje ponowne otwarcie repozytorium w kontenerze, odrzuć tę propozycję, aby korzystać z lokalnie zainstalowanej wersji Pythona.

### Korzystanie z Jupyter w przeglądarce

Możesz także pracować nad projektem w [środowisku Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) bezpośrednio w przeglądarce. Zarówno klasyczny Jupyter, jak i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) zapewniają wygodne środowisko programistyczne z funkcjami takimi jak autouzupełnianie, podświetlanie kodu itp.

Aby uruchomić Jupyter lokalnie, otwórz terminal/wiersz poleceń, przejdź do katalogu kursu i wykonaj:

```bash
jupyter notebook
```

lub

```bash
jupyterhub
```

Spowoduje to uruchomienie instancji Jupyter, a adres URL umożliwiający dostęp do niej zostanie wyświetlony w oknie wiersza poleceń.

Po otwarciu adresu URL zobaczysz konspekt kursu i będzie można przejść do dowolnego pliku `*.ipynb`. Na przykład `08-building-search-applications/python/oai-solution.ipynb`.

### Uruchamianie w kontenerze

Alternatywą dla konfigurowania wszystkiego na komputerze lub w Codespace jest użycie [kontenera](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Specjalny folder `.devcontainer` w repozytorium kursu umożliwia VS Code skonfigurowanie projektu w kontenerze. Poza Codespaces wymaga to zainstalowania Dockera. Szczerze mówiąc, wymaga to trochę pracy, dlatego tę metodę polecamy tylko osobom mającym doświadczenie w pracy z kontenerami.

Jednym z najlepszych sposobów zabezpieczenia kluczy API w GitHub Codespaces jest użycie sekretów Codespaces. Więcej informacji znajdziesz w przewodniku [zarządzania sekretami w Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst).


## Lekcje i wymagania techniczne

Kurs obejmuje lekcje „Learn”, wyjaśniające zagadnienia związane z generatywną AI, oraz lekcje „Build” z praktycznymi przykładami kodu w językach **Python** i **TypeScript**, jeśli to możliwe.

Na lekcjach programowania korzystamy z Azure OpenAI w Microsoft Foundry. Potrzebujesz subskrypcji Azure i klucza API. Dostęp jest otwarty — nie trzeba składać wniosku — możesz więc [utworzyć zasób Microsoft Foundry i wdrożyć model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst), aby uzyskać punkt końcowy i klucz.

Każda lekcja programowania zawiera również plik `README.md`, w którym można przejrzeć kod i wyniki bez uruchamiania czegokolwiek.

## Pierwsze użycie usługi Azure OpenAI

Jeśli po raz pierwszy korzystasz z usługi Azure OpenAI, skorzystaj z tego przewodnika, aby [utworzyć i wdrożyć zasób usługi Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Pierwsze użycie interfejsu API OpenAI

Jeśli po raz pierwszy korzystasz z interfejsu API OpenAI, zapoznaj się z przewodnikiem dotyczącym [tworzenia i korzystania z interfejsu.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Poznaj innych uczestników

Na naszym oficjalnym [serwerze Discord społeczności AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) utworzyliśmy kanały, na których możesz poznać innych uczestników. To świetny sposób na nawiązanie kontaktów z podobnie myślącymi przedsiębiorcami, twórcami, studentami i wszystkimi, którzy chcą rozwijać swoje umiejętności w dziedzinie generatywnej AI.

[![Dołącz do kanału Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Zespół projektowy również będzie dostępny na tym serwerze Discord, aby pomagać uczestnikom.

## Współtworzenie

Ten kurs jest inicjatywą open source. Jeśli zauważysz obszary wymagające poprawy lub problemy, utwórz [pull request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) lub zgłoś [problem w GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Zespół projektowy będzie śledzić wszystkie wkłady. Współtworzenie projektów open source to doskonały sposób na rozwijanie kariery w dziedzinie generatywnej AI.

Większość wkładów wymaga zaakceptowania umowy licencyjnej współtwórcy (CLA), w której oświadczasz, że masz prawo do udzielenia nam licencji na korzystanie z Twojego wkładu i faktycznie jej udzielasz. Szczegóły znajdziesz na stronie [CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Ważne: podczas tłumaczenia tekstu w tym repozytorium nie korzystaj z tłumaczenia maszynowego. Tłumaczenia będą weryfikowane przez społeczność, dlatego zgłaszaj się do tłumaczenia tylko na języki, którymi biegle władasz.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz dostarczyć umowę CLA, i odpowiednio oznaczy pull request (np. etykietą lub komentarzem). Wystarczy postępować zgodnie z instrukcjami bota. Wystarczy zrobić to tylko raz we wszystkich repozytoriach korzystających z naszej umowy CLA.

W tym projekcie obowiązuje [Kodeks postępowania Open Source firmy Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Więcej informacji znajdziesz w sekcji FAQ Kodeksu postępowania. W razie dodatkowych pytań lub uwag skontaktuj się z nami pod adresem [Email opencode](mailto:opencode@microsoft.com).

## Zaczynajmy

Teraz, gdy wykonano niezbędne kroki, aby ukończyć ten kurs, zacznijmy od [wprowadzenia do generatywnej AI i LLM-ów](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->