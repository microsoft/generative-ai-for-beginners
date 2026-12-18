# Pierwsze kroki z tym kursem

Bardzo się cieszymy, że rozpoczynasz ten kurs i zobaczymy, co zainspiruje Cię do zbudowania z użyciem generatywnej AI!

Aby zapewnić Ci sukces, na tej stronie opisano kroki konfiguracji, wymagania techniczne oraz miejsca, w których możesz uzyskać pomoc w razie potrzeby.

## Kroki konfiguracji

Aby rozpocząć ten kurs, wykonaj poniższe czynności.

Najpierw wybierz, gdzie będzie działać Twój **model** będzie działać. Samo uruchomienie Pythona na laptopie nie
oznacza automatycznie, że lekcja działa offline: przykłady w chmurze nadal wysyłają żądania do
skonfigurowanego dla nich dostawcy. Zapoznaj się z [przewodnikiem po dostawcach i cyklu życia](./03-providers.md?WT.mc_id=academic-105485-koreyst)
zanim wybierzesz model lub zapłacisz za wdrożenie.

| Twój cel | Punkt wyjścia |
| --- | --- |
| Użyj modeli w chmurze Microsoft Foundry | Postępuj zgodnie z [konfiguracją dostawcy usług w chmurze](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Każdy model wymaga wdrożenia, dozwolonej metody uwierzytelniania oraz sprawdzenia cyklu życia. |
| Użyj zasobu Foundry z wyłączonymi kluczami API | Użyj [przykładu w Pythonie z Lekcji 06, który nie wymaga klucza](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) lub własnej konfiguracji z Lekcji 17. Pozostałe przykłady korzystające z kluczy wymagają dostosowania; samo zalogowanie się w interfejsie wiersza poleceń nie zmienia sposobu uwierzytelniania. |
| Sprawdź pobrany model na swoim urządzeniu | Postępuj zgodnie z [diagnostyką tekstową Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). To opcjonalne sprawdzenie w wersji zapoznawczej, a nie zatwierdzony na sześć miesięcy zamiennik laboratoriów w chmurze. Uruchom je lokalnie, poza Codespaces. |

### 1. Utwórz fork tego repozytorium

[Utwórz fork całego repozytorium](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) na własnym koncie GitHub, aby móc zmieniać dowolny kod i wykonywać zadania. Możesz też [dać gwiazdkę (🌟) temu repozytorium](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) , aby łatwiej je znaleźć wraz z powiązanymi repozytoriami.

### 2. Utwórz codespace

Aby uniknąć problemów z zależnościami podczas uruchamiania kodu, zalecamy korzystanie z tego kursu w [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

W swoim forku wybierz: **Code -> Codespaces -> New on main**

![Okno dialogowe z przyciskami do utworzenia codespace](../../../translated_images/pl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodaj sekret do przykładów OpenAI

1. ⚙️ Ikona koła zębatego -> Paleta poleceń -> Codespaces : Manage user secret -> Dodaj nowy sekret.
2. Nazwa OPENAI_API_KEY, wklej swój klucz i kliknij Save.

W przypadku [Lekcji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), pomiń ten krok dotyczący klucza API. W przykładach w Pythonie i .NET używane jest logowanie Microsoft Entra ID z projektem Foundry. Postępuj zgodnie z własnymi instrukcjami lekcji dotyczącymi zależności i konfiguracji środowiska, w tym Pythonem 3.12+ (zalecana wersja 3.14.11) lub zestawem .NET 8 SDK albo nowszym.

### 3. Co dalej?

| Chcę…          | Przejdź do…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Rozpocząć Lekcję 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracować offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Skonfigurować dostawcę LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Poznać innych uczestników | [Dołącz do naszego Discorda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Rozwiązywanie problemów


| Objaw                                   | Rozwiązanie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Kompilowanie kontenera utknęło > 10 min            | **Codespaces ➜ „Rebuild Container””**                            |
| `python: command not found`               | Terminal się nie połączył; kliknij **+** ➜ *bash*                    |
| `401 Unauthorized` od OpenAI            | Nieprawidłowy / wygasły `OPENAI_API_KEY`                                |
| W VS Code wyświetla się komunikat „Dev container mounting…”   | Odśwież kartę przeglądarki — Codespaces czasami traci połączenie   |
| Brakuje jądra notebooka                   | Menu notebooka ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Systemy uniksopodobne:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edytuj `.env` plik**: Otwórz `.env` plik w edytorze tekstu (np. VS Code, Notepad++ lub innym edytorze). Dodaj do pliku poniższe wiersze, zastępując symbole zastępcze rzeczywistym punktem końcowym i kluczem Microsoft Foundry Models (zobacz [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) jak je uzyskać):

   > **Uwaga:** Użyj [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dla modeli hostowanych. [Lekcja 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) korzysta z Microsoft Entra ID zamiast kluczy API modeli; postępuj zgodnie z instrukcjami konfiguracji zawartymi w tej lekcji.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Zapisz plik**: Zapisz zmiany i zamknij edytor tekstu.

5. **Zainstaluj `python-dotenv`**: Jeśli jeszcze tego nie zrobiono, trzeba zainstalować `python-dotenv` pakiet, aby załadować zmienne środowiskowe z pliku `.env` do aplikacji Python. Można go zainstalować za pomocą `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Załaduj zmienne środowiskowe w skrypcie Python**: W skrypcie Python użyj pakietu `python-dotenv` do załadowania zmiennych środowiskowych z pliku `.env` :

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

I to wszystko! Udało Ci się utworzyć plik `.env` , dodać dane uwierzytelniające Microsoft Foundry Models i załadować je do aplikacji Python.

## Jak uruchomić lokalnie na komputerze

Aby uruchamiać przykłady w Pythonie lokalnie, [zainstaluj Python 3.14.11](https://www.python.org/downloads/release/python-31411/) i postępuj zgodnie z [lokalnym przewodnikiem konfiguracji](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimalna wymagana wersja Pythona w tym kursie to 3.12. Lekcja 17 ma własne zależności; jej alternatywa w .NET wymaga zestawu .NET 8 SDK lub nowszego.

Aby korzystać z repozytorium, należy je sklonować:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Po sklonowaniu wszystkiego możesz rozpocząć!

## Kroki opcjonalne

### Instalowanie Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) to lekki instalator służący do instalowania [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona i kilku pakietów.
Conda to menedżer pakietów, który ułatwia konfigurowanie i przełączanie się między różnymi środowiskami [**wirtualnymi**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) oraz pakietami. Ułatwia też instalowanie pakietów, które nie są dostępne przez `pip`.

Możesz skorzystać z [przewodnika instalacji MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) , aby ją skonfigurować.

Po zainstalowaniu Miniconda należy sklonować [repozytorium](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (, jeśli jeszcze tego nie zrobiono)

Użyj dostarczonego pliku `.devcontainer/environment.yml` . Wybiera on najnowszą wersję Pythona
3.14 dostępną w kanale `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Wydania Conda mogą pojawiać się z opóźnieniem względem Python.org. Aby użyć dokładnie wersji Python 3.14.11,
postępuj zgodnie z natywną opcją instalacji Pythona w [lokalnym przewodniku konfiguracji](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
W przypadku lekcji z własnym plikiem wymagań utwórz osobne środowisko i
zainstaluj te wymagania, zamiast łączyć różne stosy SDK.

Po wykonaniu tych czynności możesz utworzyć środowisko Conda, uruchamiając poniższe polecenia w/terminalu

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jeśli napotkasz problemy, zapoznaj się z [przewodnikiem po środowiskach Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Korzystanie z Visual Studio Code z rozszerzeniem obsługującym Python

Zalecamy korzystanie z edytora [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) z zainstalowanym [rozszerzeniem obsługującym Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Jest to jednak jedynie zalecenie, a nie bezwzględny wymóg

> **Uwaga**: Otwierając repozytorium kursu w VS Code, możesz skonfigurować projekt w kontenerze. Jest to możliwe dzięki [specjalnemu `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) katalogowi w repozytorium kursu. Więcej informacji na ten temat znajdziesz dalej.

> **Uwaga**: Po sklonowaniu i otwarciu katalogu w VS Code automatycznie pojawi się sugestia zainstalowania rozszerzenia obsługującego Python.

> **Uwaga**: Jeśli VS Code zasugeruje ponowne otwarcie repozytorium w kontenerze, odrzuć tę prośbę, aby korzystać z lokalnie zainstalowanej wersji Pythona.

### Korzystanie z Jupyter w przeglądarce

Możesz również pracować nad projektem w środowisku [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) bezpośrednio w przeglądarce. Zarówno klasyczny Jupyter, jak i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) oferują całkiem wygodne środowisko programistyczne z funkcjami takimi jak autouzupełnianie, podświetlanie kodu itp.

Aby uruchomić Jupyter lokalnie, otwórz terminal/, przejdź do katalogu kursu i uruchom:

```bash
jupyter notebook
```

lub

```bash
jupyterhub
```

Spowoduje to uruchomienie instancji Jupyter, a adres URL umożliwiający dostęp do niej zostanie wyświetlony w oknie wiersza poleceń.

Po otwarciu adresu URL zobaczysz zarys kursu i będziesz mieć możliwość przejścia do dowolnego `*.ipynb` pliku. Na przykład, `08-building-search-applications/python/oai-solution.ipynb`.

### Uruchamianie w kontenerze

Alternatywą dla konfigurowania wszystkiego na komputerze lub w Codespace jest użycie [kontenera](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Specjalny `.devcontainer` folder w repozytorium kursu umożliwia VS Code skonfigurowanie projektu w kontenerze. Poza Codespaces wymaga to instalacji Dockera, a szczerze mówiąc, wiąże się z pewnym nakładem pracy, dlatego zalecamy tę opcję tylko osobom mającym doświadczenie w pracy z kontenerami.

Jednym z najlepszych sposobów zabezpieczenia kluczy API podczas korzystania z GitHub Codespaces jest używanie sekretów Codespaces. Więcej informacji znajdziesz w [przewodniku zarządzania sekretami Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekcje i wymagania techniczne

Kurs zawiera lekcje „Learn”, które wyjaśniają pojęcia związane z generatywną AI, oraz lekcje „Build” z praktycznymi przykładami kodu w językach **Python** i **TypeScript** tam, gdzie to możliwe.

W wielu lekcjach programowania używana jest usługa Azure OpenAI w Microsoft Foundry. Potrzebujesz subskrypcji platformy Azure
, wdrożenia kwalifikującego się modelu oraz obsługiwanej przez dany przykład metody uwierzytelniania
. Dostęp do modeli, region, limit przydziału i cykl życia mogą się różnić. Postępuj zgodnie z
[instrukcjami konfiguracji dostawcy](./03-providers.md?WT.mc_id=academic-105485-koreyst) , zamiast
zakładać, że każdy zasób pozwala używać kluczy API lub że można wdrożyć każdy model z katalogu.

Każda lekcja programowania zawiera również plik `README.md` , w którym można przeglądać kod i wyniki bez uruchamiania czegokolwiek.

## Pierwsze użycie usługi Azure OpenAI

Jeśli po raz pierwszy korzystasz z usługi Azure OpenAI, postępuj zgodnie z tym przewodnikiem, który wyjaśnia, jak [utworzyć i wdrożyć zasób usługi Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Pierwsze użycie interfejsu API OpenAI

Jeśli po raz pierwszy korzystasz z interfejsu API OpenAI, postępuj zgodnie z przewodnikiem, który wyjaśnia, jak [utworzyć i używać interfejsu.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Poznaj innych uczestników

Utworzyliśmy kanały na naszym oficjalnym serwerze [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) , aby umożliwić poznawanie innych uczestników. To świetny sposób na nawiązanie kontaktów z przedsiębiorcami, twórcami, studentami i wszystkimi osobami, które chcą rozwijać swoje umiejętności w dziedzinie generatywnej AI.

[![Dołącz do kanału na Discordzie](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Zespół projektu również będzie na tym serwerze Discord, aby pomagać uczestnikom kursu.

## Współtworzenie

Ten kurs jest projektem typu open source. Jeśli zauważysz obszary wymagające poprawy lub problemy, utwórz [pull request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) lub zgłoś [problem w GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Zespół projektu będzie śledził wszystkie zgłoszenia. Współtworzenie projektów open source to doskonały sposób na rozwój kariery w dziedzinie generatywnej AI.

W przypadku większości wkładów wymagane jest zaakceptowanie umowy licencyjnej współtwórcy (CLA) , w której oświadczasz, że masz prawo przyznać nam i faktycznie przyznajesz nam prawa do wykorzystania swojego wkładu. Szczegóły znajdziesz na stronie [CLA — witrynie umowy licencyjnej współtwórcy](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Ważne: podczas tłumaczenia tekstów w tym repozytorium nie korzystaj z tłumaczenia maszynowego. Tłumaczenia będą weryfikowane przez społeczność, dlatego zgłaszaj się do tłumaczeń tylko na języki, którymi biegle władasz.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz zaakceptować umowę CLA, i odpowiednio oznaczy PR (np. etykietą lub komentarzem). Wystarczy postępować zgodnie z instrukcjami bota. Wystarczy zrobić to raz we wszystkich repozytoriach korzystających z naszej umowy CLA.

W projekcie przyjęto [Kodeks postępowania Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Więcej informacji znajdziesz w sekcji FAQ dotyczącej Kodeksu postępowania lub uzyskasz, kontaktując się z [adresem e-mail opencode](mailto:opencode@microsoft.com) w razie dodatkowych pytań lub uwag.

## Zaczynajmy

Teraz, gdy wykonano wszystkie niezbędne kroki, aby ukończyć ten kurs, zacznijmy od [wprowadzenia do generatywnej sztucznej inteligencji i modeli LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->