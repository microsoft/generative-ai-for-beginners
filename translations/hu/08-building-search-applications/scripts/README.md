# Átiratadatok előkészítése

Az átiratadatok előkészítésére szolgáló szkriptek letöltik a YouTube-videók átiratait, és előkészítik őket a Semantic Search with OpenAI Embeddings and Functions-minta használatához.

Az átiratadatok előkészítésére szolgáló szkripteket a Windows 11, a macOS Ventura és az Ubuntu 22.04 legújabb kiadásain tesztelték (és újabb verziókon).

## A szükséges Azure OpenAI Service-erőforrások létrehozása

> [!IMPORTANT]
> A kompatibilitás biztosítása érdekében javasoljuk, hogy frissítse az Azure CLI-t a legújabb verzióra.
> Lásd a [dokumentációt](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Erőforráscsoport létrehozása

> [!NOTE]
> Ezekben az útmutatásokban az „semantic-video-search” nevű, USA keleti régiójában található erőforráscsoportot használjuk.
> Megváltoztathatja az erőforráscsoport nevét, de ha módosítja az erőforrások helyét, 
> ellenőrizze a [modell-elérhetőségi táblázatot](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Hozzon létre egy Azure OpenAI Service-erőforrást.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Kérje le az alkalmazásban való használathoz szükséges végpontot és kulcsokat

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Telepítse a következő modelleket:
   - `text-embedding-3-small` verziójú `1`néven `text-embedding-3-small`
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

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) vagy újabb

## Környezeti változók

A YouTube-átiratok adatainak előkészítésére szolgáló szkriptek futtatásához a következő környezeti változók szükségesek.

### Windows rendszeren

Javasoljuk, hogy adja hozzá a változókat a `user` környezeti változókhoz.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` számára [USER] > `New`.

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

### Linuxon és macOS-en

Javasoljuk, hogy adja hozzá a következő exportálási utasításokat a `~/.bashrc` vagy `~/.zshrc` fájlhoz.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## A szükséges Python-könyvtárak telepítése

1. Telepítse a [git-klienst](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) ha még nincs telepítve.
1. Egy `Terminal` terminálablakban klónozza a mintát az Ön által választott adattármappába.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Lépjen a `data_prep` mappába.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Hozzon létre egy Python virtuális környezetet.

    Windows rendszeren:

    ```powershell
    python -m venv .venv
    ```

    macOS-en és Linuxon:

    ```bash
    python3 -m venv .venv
    ```

1. Aktiválja a Python virtuális környezetet.

   Windows rendszeren:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS-en és Linuxon:

   ```bash
   source .venv/bin/activate
   ```

1. Telepítse a szükséges könyvtárakat.

   Windows rendszeren:

   ```powershell
   pip install -r requirements.txt
   ```

   macOS-en és Linuxon:

   ```bash
   pip3 install -r requirements.txt
   ```

## A YouTube-átiratok adatainak előkészítésére szolgáló szkriptek futtatása

### Windows rendszeren

```powershell
.\transcripts_prepare.ps1
```

### macOS-en és Linuxon

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->