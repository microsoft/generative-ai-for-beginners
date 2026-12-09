# Příprava dat přepisů

Skripty pro přípravu dat přepisů stahují přepisy videí z YouTube a připravují je k použití ve vzorové aplikaci Sémantické vyhledávání s OpenAI Embeddings a Functions.

Skripty pro přípravu dat přepisů byly testovány v nejnovějších vydáních Windows 11, macOS Ventura a Ubuntu 22.04 (a novějších).

## Vytvoření požadovaných prostředků Azure OpenAI Service

> [!IMPORTANT]
> Doporučujeme aktualizovat Azure CLI na nejnovější verzi, abyste zajistili kompatibilitu s OpenAI
> Viz [dokumentace](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Vytvořte skupinu prostředků

> [!NOTE]
> V tomto návodu používáme skupinu prostředků s názvem „semantic-video-search“ ve východních USA.
> Název skupiny prostředků můžete změnit, ale při změně umístění prostředků
> zkontrolujte [tabulku dostupnosti modelů](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Vytvořte prostředek Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Získejte koncový bod a klíče pro použití v této aplikaci

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Nasaďte následující modely:
   - `text-embedding-3-small` verze `1` s názvem `text-embedding-3-small`
   - `gpt-5-mini` s názvem `gpt-5-mini`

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
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## Požadovaný software

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) nebo novější

## Proměnné prostředí

Ke spuštění skriptů pro přípravu dat přepisů YouTube jsou potřeba následující proměnné prostředí.

### V systému Windows

Doporučujeme přidat proměnné do proměnných prostředí `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` pro [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### V systému Linux a macOS

Doporučujeme přidat následující příkazy export do souboru `~/.bashrc` nebo `~/.zshrc`.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Instalace požadovaných knihoven Pythonu

1. Nainstalujte [klienta git](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst), pokud ještě není nainstalován.
1. V okně `Terminal` naklonujte vzorový projekt do požadované složky úložiště.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Přejděte do složky `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Vytvořte virtuální prostředí Pythonu.

    V systému Windows:

    ```powershell
    python -m venv .venv
    ```

    V systému macOS a Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Aktivujte virtuální prostředí Pythonu.

   V systému Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   V systému macOS a Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Nainstalujte požadované knihovny.

   V systému Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   V systému macOS a Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Spuštění skriptů pro přípravu dat přepisů YouTube

### V systému Windows

```powershell
.\transcripts_prepare.ps1
```

### V systému macOS a Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->