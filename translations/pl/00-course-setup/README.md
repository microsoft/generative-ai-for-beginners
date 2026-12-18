# Pierwsze kroki z tym kursem

Bardzo się cieszymy, że zaczynasz ten kurs. Mamy nadzieję, że zainspiruje Cię do tworzenia projektów z wykorzystaniem generatywnej AI!

Aby ułatwić Ci pomyślne ukończenie kursu, na tej stronie znajdziesz instrukcje konfiguracji, wymagania techniczne oraz informacje, gdzie uzyskać pomoc w razie potrzeby.

## Etapy konfiguracji

Aby rozpocząć kurs, wykonaj poniższe czynności.

### 1. Utwórz fork tego repozytorium

[Utwórz fork całego repozytorium](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) na swoim koncie GitHub, aby móc zmieniać dowolny kod i wykonywać zadania. Możesz też [dodać gwiazdkę (🌟) temu repozytorium](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) aby łatwiej je znaleźć, podobnie jak powiązane repozytoria.

### 2. Utwórz codespace

Aby uniknąć problemów z zależnościami podczas uruchamiania kodu, zalecamy realizowanie tego kursu w [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

W swoim forku: **Code —> Codespaces —> New on main**

![Okno dialogowe z przyciskami do utworzenia codespace](../../../translated_images/pl/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Dodaj wpis tajny dla przykładów OpenAI

1. ⚙️ Ikona koła zębatego —> Paleta poleceń —> Codespaces: Zarządzaj wpisami tajnymi użytkownika —> Dodaj nowy wpis tajny.
2. Nazwa OPENAI_API_KEY, wklej swój klucz i kliknij Save.

W przypadku [Lekcji 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)pomiń ten etap z kluczem API. Przykłady w Pythonie i .NET używają logowania Microsoft Entra ID z projektem Foundry. Postępuj zgodnie z instrukcjami konfiguracji zależności i środowiska w samej lekcji, w tym z wymaganiem Python 3.12 lub nowszego (zalecana wersja 3.14.11) albo zestawem SDK .NET 8 lub nowszym.

### 3. Co dalej?

| Chcę…          | Przejdź do…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Rozpocznij lekcję 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Pracuj offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Skonfiguruj dostawcę LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Poznaj innych uczestników | [Dołącz do naszego Discorda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Rozwiązywanie problemów


| Objaw                                   | Rozwiązanie                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Kompilowanie kontenera utknęło > 10 min            | **Codespaces ➜ „Rebuild Container””**                            |
| `python: command not found`               | Nie udało się podłączyć terminala; kliknij **+** ➜ *bash*                    |
| `401 Unauthorized` z OpenAI            | Nieprawidłowy / wygasły `OPENAI_API_KEY`                                |
| W VS Code wyświetla się komunikat „Dev container mounting…”   | Odśwież kartę przeglądarki — czasami Codespaces traci połączenie   |
| Brak jądra notebooka                   | Menu notebooka ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Systemy oparte na Unixie:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edytuj `.env` plik**: Otwórz `.env` plik w edytorze tekstu (np. VS Code, Notepad++ lub dowolnym innym edytorze). Dodaj do pliku poniższe wiersze, zastępując symbole zastępcze adresem endpointu Microsoft Foundry Models i kluczem (zobacz [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) jak je uzyskać):

   > **Uwaga:** Użyj [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) w przypadku modeli hostowanych. [Lekcja 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) korzysta z Microsoft Entra ID zamiast kluczy API modeli; postępuj zgodnie z instrukcjami konfiguracji zawartymi w tej lekcji.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Zapisz plik**: Zapisz zmiany i zamknij edytor tekstu.

5. **Zainstaluj `python-dotenv`**: Jeśli jeszcze tego nie zrobiono, zainstaluj pakiet `python-dotenv` umożliwiający wczytywanie zmiennych środowiskowych z pliku `.env` do aplikacji w Pythonie. Możesz go zainstalować za pomocą `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Wczytywanie zmiennych środowiskowych w skrypcie Pythona**: W skrypcie Pythona użyj pakietu `python-dotenv` do wczytania zmiennych środowiskowych z pliku `.env` :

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

To wszystko! Utworzono już `.env` plik, dodano do niego dane uwierzytelniające Microsoft Foundry Models i wczytano je do aplikacji w Pythonie.

## Jak uruchomić kurs lokalnie na komputerze

Aby uruchamiać przykłady w Pythonie lokalnie, [zainstaluj Python 3.14.11](https://www.python.org/downloads/release/python-31411/) i skorzystaj z [instrukcji konfiguracji lokalnej](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimalna wymagana wersja Pythona w kursie to 3.12. Lekcja 17 ma własne zależności; jej alternatywa w .NET wymaga zestawu SDK .NET 8 lub nowszego.

Aby następnie korzystać z repozytorium, musisz je sklonować:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Po pobraniu wszystkich plików możesz rozpocząć!

## Kroki opcjonalne

### Instalowanie Minicondy

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) to lekki instalator umożliwiający instalację [Condy](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythona oraz kilku pakietów.
Conda to menedżer pakietów, który ułatwia konfigurowanie i przełączanie się między różnymi [**środowiskami wirtualnymi**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Pythona i pakietami. Przydaje się również do instalowania pakietów niedostępnych przez `pip`.

Możesz skorzystać z [instrukcji instalacji Minicondy](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) aby ją skonfigurować.

Po zainstalowaniu Minicondy sklonuj [repozytorium](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jeśli jeszcze tego nie zrobiono)

Użyj dostarczonego pliku `.devcontainer/environment.yml` . Wybiera on najnowszą wersję Pythona
3.14, która jest dostępna w kanale `defaults` Condy:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Wydania Condy mogą być opóźnione względem Python.org. Aby użyć dokładnie wersji Python 3.14.11,
skorzystaj z opcji instalacji natywnego Pythona opisanej w [instrukcji konfiguracji lokalnej](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
W przypadku lekcji z własnym plikiem wymagań utwórz osobne środowisko i
zainstaluj te wymagania, zamiast łączyć różne stosy SDK.

Po wykonaniu tych czynności możesz utworzyć środowisko Conda, uruchamiając poniższe polecenia w/terminalu

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

W razie problemów zapoznaj się z [instrukcją obsługi środowisk Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Korzystanie z Visual Studio Code z rozszerzeniem obsługującym Pythona

Zalecamy korzystanie z edytora [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) z zainstalowanym rozszerzeniem [obsługującym Pythona](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) na potrzeby tego kursu. Jest to jednak tylko zalecenie, a nie bezwzględny wymóg

> **Uwaga**: Po otwarciu repozytorium kursu w VS Code możesz skonfigurować projekt w kontenerze. Jest to możliwe dzięki [specjalnemu `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) katalogowi w repozytorium kursu. Więcej informacji na ten temat znajdziesz w dalszej części.

> **Uwaga**: Po sklonowaniu i otwarciu katalogu w VS Code program automatycznie zasugeruje instalację rozszerzenia obsługującego Pythona.

> **Uwaga**: Jeśli VS Code zasugeruje ponowne otwarcie repozytorium w kontenerze, odrzuć tę propozycję, aby korzystać z lokalnie zainstalowanej wersji Pythona.

### Korzystanie z Jupyter w przeglądarce

Możesz również pracować nad projektem w środowisku [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) bezpośrednio w przeglądarce. Zarówno klasyczny Jupyter, jak i [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) zapewniają całkiem wygodne środowisko programistyczne z funkcjami takimi jak autouzupełnianie, kolorowanie składni itp.

Aby uruchomić Jupyter lokalnie, przejdź do terminala/wiersza poleceń, przejdź do katalogu kursu i uruchom:

```bash
jupyter notebook
```

lub

```bash
jupyterhub
```

Spowoduje to uruchomienie instancji Jupyter. Adres URL umożliwiający dostęp do niej zostanie wyświetlony w oknie wiersza poleceń.

Po otwarciu adresu URL powinien być widoczny konspekt kursu, z którego można przejść do dowolnego `*.ipynb` pliku. Na przykład, `08-building-search-applications/python/oai-solution.ipynb`.

### Uruchamianie w kontenerze

Zamiast konfigurować wszystko na komputerze lub w Codespace, możesz skorzystać z [kontenera](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Specjalny `.devcontainer` katalog w repozytorium kursu umożliwia programowi VS Code skonfigurowanie projektu w kontenerze. Poza Codespaces wymaga to zainstalowania Dockera, a szczerze mówiąc, wiąże się z pewnym nakładem pracy, dlatego zalecamy tę opcję tylko osobom mającym doświadczenie w pracy z kontenerami.

Jednym z najlepszych sposobów zabezpieczenia kluczy API w GitHub Codespaces jest korzystanie z wpisów tajnych Codespaces. Więcej informacji znajdziesz w [instrukcji zarządzania wpisami tajnymi w Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) .


## Lekcje i wymagania techniczne

Kurs zawiera lekcje „Learn”, które wyjaśniają pojęcia związane z generatywną AI, oraz lekcje „Build” z praktycznymi przykładami kodu w językach **Python** i **TypeScript** tam, gdzie to możliwe.

W lekcjach programowania korzystamy z Azure OpenAI w Microsoft Foundry. Potrzebujesz subskrypcji Azure i klucza API. Dostęp jest otwarty — nie trzeba składać wniosku — możesz więc [utworzyć zasób Microsoft Foundry i wdrożyć model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) aby uzyskać adres endpointu i klucz.

Każda lekcja programowania zawiera również `README.md` plik, w którym możesz przejrzeć kod i wyniki bez uruchamiania czegokolwiek.

## Pierwsze użycie usługi Azure OpenAI

Jeśli po raz pierwszy korzystasz z usługi Azure OpenAI, zapoznaj się z instrukcją wyjaśniającą, jak [utworzyć i wdrożyć zasób usługi Azure OpenAI.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Pierwsze użycie interfejsu API OpenAI

Jeśli po raz pierwszy korzystasz z interfejsu API OpenAI, zapoznaj się z instrukcją wyjaśniającą, jak [utworzyć i używać interfejsu.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Poznaj innych uczestników

Utworzyliśmy kanały na naszym oficjalnym serwerze [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) służące do poznawania innych uczestników. To świetny sposób na nawiązanie kontaktów z przedsiębiorcami, twórcami, studentami i wszystkimi, którzy chcą rozwijać swoje umiejętności w dziedzinie generatywnej AI.

[![Dołącz do kanału na Discordzie](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Zespół projektowy również będzie dostępny na tym serwerze Discord, aby pomagać uczestnikom kursu.

## Współtworzenie projektu

Ten kurs jest inicjatywą open source. Jeśli zauważysz obszary wymagające ulepszeń lub problemy, utwórz [pull request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) albo zgłoś [zgłoszenie w GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Zespół projektowy będzie śledzić wszystkie kontrybucje. Udział w projektach open source to świetny sposób na rozwijanie kariery w dziedzinie generatywnej AI.

Większość kontrybucji wymaga zaakceptowania umowy licencyjnej współtwórcy (CLA) potwierdzającej, że masz prawo przyznać nam prawa do wykorzystania swojej kontrybucji i faktycznie je przyznajesz. Szczegóły znajdziesz na stronie [CLA — strona umowy licencyjnej współtwórcy](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Ważne: tłumacząc tekst w tym repozytorium, nie używaj tłumaczenia maszynowego. Tłumaczenia będą weryfikowane przez społeczność, dlatego zgłaszaj się do tłumaczenia tylko na języki, którymi biegle władasz.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz zaakceptować CLA, i odpowiednio oznaczy PR (np. etykietą lub komentarzem). Wystarczy postępować zgodnie z instrukcjami bota. Należy to zrobić tylko raz we wszystkich repozytoriach korzystających z naszego CLA.

W tym projekcie przyjęto [Kodeks postępowania dotyczący oprogramowania open source firmy Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Więcej informacji można znaleźć w sekcji FAQ dotyczącej kodeksu postępowania lub uzyskać, kontaktując się z [zespołem opencode przez e-mail](mailto:opencode@microsoft.com) w razie dodatkowych pytań lub uwag.

## Zaczynamy

Po wykonaniu czynności wymaganych do ukończenia kursu możemy zaczynać. Na początek zapoznaj się z [wprowadzeniem do generatywnej AI i LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->