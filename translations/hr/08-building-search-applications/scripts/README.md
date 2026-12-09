# Priprema podataka za transkripciju

Skripte za pripremu podataka za transkripciju preuzimaju transkripte YouTube videozapisa i pripremaju ih za upotrebu s primjerom semantičkog pretraživanja pomoću OpenAI ugrađivanja i funkcija.

Skripte za pripremu podataka za transkripciju testirane su na najnovijim izdanjima sustava Windows 11, macOS Ventura i Ubuntu 22.04 (i novijim).

## Stvaranje potrebnih resursa Azure OpenAI Service

> [!IMPORTANT]
> Predlažemo da ažurirate Azure CLI na najnoviju verziju kako biste osigurali kompatibilnost s OpenAI-jem
> Pogledajte [dokumentaciju](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Stvorite grupu resursa

> [!NOTE]
> U ovim se uputama koristi grupa resursa pod nazivom "semantic-video-search" u regiji East US.
> Možete promijeniti naziv grupe resursa, ali kad mijenjate lokaciju resursa, 
> provjerite [tablicu dostupnosti modela](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Stvorite resurs Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Dohvatite krajnju točku i ključeve za upotrebu u ovoj aplikaciji

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Implementirajte sljedeće modele:
   - `text-embedding-3-small` verzija `1`, pod nazivom `text-embedding-3-small`
   - `gpt-5-mini` pod nazivom `gpt-5-mini`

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

## Potreban softver

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ili noviji

## Varijable okruženja

Za pokretanje skripti za pripremu podataka transkripcije za YouTube potrebne su sljedeće varijable okruženja.

### U sustavu Windows

Preporučujemo da varijable dodate u varijable okruženja `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` za [KORISNIKA] > `New`.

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

### U sustavima Linux i macOS

Preporučujemo da sljedeće naredbe export dodate u datoteku `~/.bashrc` ili `~/.zshrc`.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Instalacija potrebnih biblioteka za Python

1. Instalirajte [git klijent](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) ako još nije instaliran.
1. U prozoru `Terminal` klonirajte primjer u željenu mapu repozitorija.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Dođite do mape `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Stvorite virtualno okruženje za Python.

    U sustavu Windows:

    ```powershell
    python -m venv .venv
    ```

    U sustavima macOS i Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Aktivirajte virtualno okruženje za Python.

   U sustavu Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   U sustavima macOS i Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Instalirajte potrebne biblioteke.

   U sustavu Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   U sustavima macOS i Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Pokretanje skripti za pripremu podataka transkripcije za YouTube

### U sustavu Windows

```powershell
.\transcripts_prepare.ps1
```

### U sustavima macOS i Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->