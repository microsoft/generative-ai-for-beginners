# Transkripcijos duomenų paruošimas

Transkripcijos duomenų paruošimo scenarijai atsisiunčia „YouTube“ vaizdo įrašų transkriptus ir paruošia juos naudoti pavyzdyje „Semantinė paieška naudojant „OpenAI“ įterpinius ir funkcijas“.

Transkripcijos duomenų paruošimo scenarijai išbandyti su naujausiomis „Windows 11“, „macOS Ventura“ ir „Ubuntu 22.04“ versijomis (ir naujesnėmis).

## Reikiamų „Azure OpenAI Service“ išteklių kūrimas

> [!IMPORTANT]
> Kad būtų užtikrintas suderinamumas su „OpenAI“, rekomenduojame atnaujinti „Azure CLI“ į naujausią versiją
> Žr. [dokumentaciją](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Sukurkite išteklių grupę

> [!NOTE]
> Šiose instrukcijose naudojame išteklių grupę „semantic-video-search“, esančią „East US“ regione.
> Galite pakeisti išteklių grupės pavadinimą, tačiau keisdami išteklių vietą, 
> patikrinkite [modelių prieinamumo lentelę](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Sukurkite „Azure OpenAI Service“ išteklių.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Gaukite šiai programai naudoti skirtą galinį punktą ir raktus

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Įdiekite šiuos modelius:
   - `text-embedding-3-small` versijos `1`, pavadinimu `text-embedding-3-small`
   - `gpt-6-luna` versijos `2026-09-22`, pavadinimu `gpt-6-luna`; pirmiausia patikrinkite [teikėjo gyvavimo ciklo apžvalgą](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ir prieinamumą regione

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

## Reikalinga programinė įranga

- [Python 3.12 arba naujesnė versija](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); naujai aplinkai rekomenduojama Python 3.14.11 versija.

## Aplinkos kintamieji

Norint paleisti „YouTube“ transkripcijos duomenų paruošimo scenarijus, būtini šie aplinkos kintamieji.

### „Windows“ sistemoje

Rekomenduojame įtraukti kintamuosius į jūsų `user` aplinkos kintamuosius.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` skirta [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### „Linux“ ir „macOS“ sistemose

Rekomenduojame įtraukti toliau pateiktas eksportavimo komandas į jūsų `~/.bashrc` arba `~/.zshrc` failą.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Įdiekite reikiamas „Python“ bibliotekas

Duomenų paruošimo scenarijai įtraukti į šią saugyklą, todėl nereikia klonuoti atskiros pavyzdinės saugyklos. Saugyklos šakniniame aplanke pereikite į scenarijų aplanką ir sukurkite virtualiąją aplinką.

„Windows“ sistemoje:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

„macOS“ ir „Linux“ sistemose:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Paleiskite „YouTube“ transkripcijos duomenų paruošimo scenarijus

Savo operacinei sistemai skirtą komandą paleiskite iš `08-building-search-applications/scripts` aplanko. Scenarijai naudoja „YouTube Data API“ ir „Azure OpenAI“, už kuriuos gali būti taikomi mokesčiai.

### „Windows“ sistemoje

```powershell
.\prepare_transcripts_ai_show.ps1
```

### „macOS“ ir „Linux“ sistemose

```bash
./prepare_transcripts_ai_show.sh
```

Trijų minučių paieškos indeksas įrašomas į `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->