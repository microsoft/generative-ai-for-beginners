# A transzkripciós adatok előkészítése

A transzkripciós adatok előkészítésére szolgáló szkriptek letöltik a YouTube-videók átiratait, és előkészítik őket a Semantic Search with OpenAI Embeddings and Functions mintával való használatra.

A transzkripciós adatok előkészítésére szolgáló szkripteket a Windows 11, a macOS Ventura és az Ubuntu 22.04 legújabb kiadásain (és újabb verzióin).

## A szükséges Azure OpenAI Service-erőforrások létrehozása

> [!IMPORTANT]
> A kompatibilitás biztosítása érdekében javasoljuk, hogy frissítse az Azure CLI-t a legújabb verzióra.
> Lásd a [dokumentációt](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Hozzon létre egy erőforráscsoportot

> [!NOTE]
> Ezekben az útmutatásokban az „semantic-video-search” nevű erőforráscsoportot használjuk az East US régióban.
> Az erőforráscsoport nevét módosíthatja, de ha módosítja az erőforrások helyét, 
> ellenőrizze a [modell-elérhetőségi táblázatot](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Hozzon létre egy Azure OpenAI Service-erőforrást.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Kérje le az alkalmazásban való használathoz szükséges végpontot és kulcsokat.

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Telepítse a következő modelleket:
   - `text-embedding-3-small` verziójú `1`, a következő néven: `text-embedding-3-small`
   - `gpt-5-mini` néven `gpt-5-mini`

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

## Szükséges szoftverek

- [Python 3.12 vagy újabb verzió](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); új környezethez a Python 3.14.11 használata ajánlott.

## Környezeti változók

A YouTube-átiratok adatainak előkészítésére szolgáló szkriptek futtatásához a következő környezeti változók szükségesek.

### Windows rendszeren

Javasoljuk, hogy a változókat adja hozzá a következőhöz: `user` környezeti változók.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` számára [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linuxon és macOS-en

Javasoljuk, hogy adja hozzá a következő exportutasításokat a következőhöz: `~/.bashrc` vagy `~/.zshrc` fájlhoz.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## A szükséges Python-könyvtárak telepítése

Az adat-előkészítő szkriptek ebben a tárházban találhatók; nem kell külön mintatárházat klónoznia. A tárház gyökeréből lépjen be a scripts mappába, és hozzon létre egy virtuális környezetet.

Windows rendszeren:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en és Linuxon:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## A YouTube-átiratok adatainak előkészítésére szolgáló szkriptek futtatása

Futtassa az operációs rendszerének megfelelő parancsot a `08-building-search-applications/scripts` mappából. A szkriptek a YouTube Data API-t és az Azure OpenAI-t hívják meg, ami díjköteles lehet.

### Windows rendszeren

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS-en és Linuxon

```bash
./prepare_transcripts_ai_show.sh
```

A háromperces keresési index ide kerül `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->