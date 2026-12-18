# Příprava transkripčních dat

Skripty pro přípravu transkripčních dat stahují přepisy videí z YouTube a připravují je k použití ve vzorové aplikaci Sémantické vyhledávání pomocí embeddingů a funkcí OpenAI.

Skripty pro přípravu transkripčních dat byly testovány v nejnovějších verzích systémů Windows 11, macOS Ventura a Ubuntu 22.04 (a novějších).

## Vytvoření požadovaných prostředků služby Azure OpenAI

> [!IMPORTANT]
> Doporučujeme aktualizovat Azure CLI na nejnovější verzi, abyste zajistili kompatibilitu s OpenAI.
> Viz [dokumentaci](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Vytvořte skupinu prostředků

> [!NOTE]
> V tomto návodu používáme skupinu prostředků s názvem „semantic-video-search“ v oblasti East US.
> Název skupiny prostředků můžete změnit, ale pokud měníte umístění prostředků, 
> zkontrolujte [tabulku dostupnosti modelů](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Vytvořte prostředek služby Azure OpenAI.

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
   - `text-embedding-3-small` verze `1`, s názvem `text-embedding-3-small`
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

- [Python 3.12 nebo novější](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); pro nové prostředí se doporučuje Python 3.14.11.

## Proměnné prostředí

Ke spuštění skriptů pro přípravu transkripčních dat z YouTube jsou potřeba následující proměnné prostředí.

### V systému Windows

Doporučujeme přidat proměnné do `user` proměnných prostředí.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` pro [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### V systému Linux a macOS

Doporučujeme přidat následující příkazy export do souboru `~/.bashrc` nebo `~/.zshrc` .

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instalace požadovaných knihoven Pythonu

Skripty pro přípravu dat jsou součástí tohoto úložiště; nemusíte klonovat samostatné ukázkové úložiště. V kořenové složce úložiště přejděte do složky se skripty a vytvořte virtuální prostředí.

V systému Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS a Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Spuštění skriptů pro přípravu transkripčních dat z YouTube

Spusťte příkaz pro svůj operační systém ze složky `08-building-search-applications/scripts` . Skripty volají rozhraní YouTube Data API a Azure OpenAI, což může být zpoplatněno.

### V systému Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### V systému macOS a Linux

```bash
./prepare_transcripts_ai_show.sh
```

Tříminutový vyhledávací index se zapisuje do `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->