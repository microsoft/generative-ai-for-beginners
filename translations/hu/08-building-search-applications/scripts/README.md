# Átirat-adatok előkészítése

Az átirat-adatok előkészítésére szolgáló parancsfájlok letöltik a YouTube-videók átiratait, és előkészítik őket a Semantic Search with OpenAI Embeddings and Functions mintával való használatra.

Az átirat-adatok előkészítésére szolgáló parancsfájlokat a Windows 11, a macOS Ventura és az Ubuntu 22.04 legújabb kiadásain teszteltük (és újabb verziókon).

## A szükséges Azure OpenAI Service-erőforrások létrehozása

> [!IMPORTANT]
> Javasoljuk az Azure CLI legújabb verzióra való frissítését az OpenAI-kompatibilitás biztosítása érdekében.
> Lásd [a dokumentációt](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Hozz létre egy erőforráscsoportot

> [!NOTE]
> Ezekben az utasításokban az „semantic-video-search” nevű erőforráscsoportot használjuk az USA keleti régiójában.
> Megváltoztathatod az erőforráscsoport nevét, de az erőforrások helyének módosításakor 
> ellenőrizd a [modell-elérhetőségi táblázatot](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Hozz létre egy Azure OpenAI Service-erőforrást.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Szerezd be az alkalmazásban való használathoz szükséges végpontot és kulcsokat.

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Telepítsd a következő modelleket:
   - `text-embedding-3-small` verziójú `1`, a következő néven: `text-embedding-3-small`
   - `gpt-6-luna` verziójú `2026-09-22`, a következő néven: `gpt-6-luna`; először ellenőrizd a [szolgáltatói életciklus áttekintését](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) és a regionális elérhetőséget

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

## Szükséges szoftverek

- [Python 3.12 vagy újabb](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); új környezet létrehozásához a Python 3.14.11 használatát javasoljuk.

## Környezeti változók

A YouTube-átiratok előkészítésére szolgáló parancsfájlok futtatásához a következő környezeti változók szükségesek.

### Windows rendszeren

Javasoljuk, hogy a változókat adja hozzá a `user` környezeti változókhoz.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` esetén [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux és macOS rendszeren

Javasoljuk, hogy a következő exportutasításokat adja hozzá a `~/.bashrc` vagy a `~/.zshrc` fájlhoz.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## A szükséges Python-könyvtárak telepítése

Az adat-előkészítő parancsfájlok megtalálhatók ebben a tárolóban; nem kell külön mintatárolót klónoznod. A tároló gyökeréből lépj be a scripts mappába, és hozz létre egy virtuális környezetet.

Windows rendszeren:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS és Linux rendszeren:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## A YouTube-átiratok előkészítésére szolgáló parancsfájlok futtatása

Futtasd az operációs rendszeredhez tartozó parancsot a `08-building-search-applications/scripts` mappából. A parancsfájlok a YouTube Data API-t és az Azure OpenAI-t hívják meg, ami költségekkel járhat.

### Windows rendszeren

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS és Linux rendszeren

```bash
./prepare_transcripts_ai_show.sh
```

A háromperces keresési index ide kerül: `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->