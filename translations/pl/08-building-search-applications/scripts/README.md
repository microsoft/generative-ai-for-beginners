# Przygotowanie danych transkrypcji

Skrypty przygotowujące dane transkrypcji pobierają transkrypcje filmów z YouTube i przygotowują je do użycia w przykładzie Semantic Search with OpenAI Embeddings and Functions.

Skrypty przygotowujące dane transkrypcji przetestowano w najnowszych wersjach systemów Windows 11, macOS Ventura i Ubuntu 22.04 (i nowszych).

## Tworzenie wymaganych zasobów Azure OpenAI Service

> [!IMPORTANT]
> Zalecamy zaktualizowanie interfejsu wiersza polecenia Azure CLI do najnowszej wersji, aby zapewnić zgodność z OpenAI
> Zobacz [dokumentację](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Utwórz grupę zasobów

> [!NOTE]
> W tych instrukcjach używamy grupy zasobów o nazwie „semantic-video-search” w regionie East US.
> Możesz zmienić nazwę grupy zasobów, ale przy zmianie lokalizacji zasobów 
> sprawdź [tabelę dostępności modeli](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Utwórz zasób Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Pobierz punkt końcowy i klucze, aby używać ich w tej aplikacji

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Wdróż następujące modele:
   - `text-embedding-3-small` wersja `1`o nazwie `text-embedding-3-small`
   - `gpt-6-luna` wersja `2026-09-22`o nazwie `gpt-6-luna`; najpierw sprawdź [przegląd cyklu życia dostawcy](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) i dostępność w regionie

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## Wymagane oprogramowanie

- [Python 3.12 lub nowszy](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); w przypadku nowego środowiska zalecamy Python 3.14.11.

## Zmienne środowiskowe

Do uruchomienia skryptów przygotowujących dane transkrypcji YouTube wymagane są następujące zmienne środowiskowe.

### W systemie Windows

Zalecamy dodanie zmiennych do `user` zmiennych środowiskowych.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` dla [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### W systemach Linux i macOS

Zalecamy dodanie następujących poleceń export do pliku `~/.bashrc` lub `~/.zshrc` .

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instalowanie wymaganych bibliotek Pythona

Skrypty do przygotowywania danych znajdują się w tym repozytorium; nie trzeba klonować osobnego repozytorium z przykładem. W katalogu głównym repozytorium przejdź do folderu scripts i utwórz środowisko wirtualne.

W systemie Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemach macOS i Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Uruchamianie skryptów przygotowujących dane transkrypcji YouTube

Uruchom polecenie odpowiednie dla swojego systemu operacyjnego z folderu `08-building-search-applications/scripts` folderu. Skrypty korzystają z YouTube Data API i Azure OpenAI, co może wiązać się z opłatami.

### W systemie Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### W systemach macOS i Linux

```bash
./prepare_transcripts_ai_show.sh
```

Indeks wyszukiwania dla trzech minut jest zapisywany w `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->