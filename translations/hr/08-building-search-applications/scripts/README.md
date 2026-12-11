# Priprema podataka za transkripciju

Skripte za pripremu podataka za transkripciju preuzimaju transkripte videozapisa s YouTubea i pripremaju ih za upotrebu s primjerom semantičkog pretraživanja uz OpenAI ugrađivanja i funkcije.

Skripte za pripremu podataka za transkripciju testirane su na najnovijim izdanjima sustava Windows 11, macOS Ventura i Ubuntu 22.04 (i novijima).

## Stvaranje potrebnih resursa servisa Azure OpenAI

> [!IMPORTANT]
> Preporučujemo da Azure CLI ažurirate na najnoviju verziju kako biste osigurali kompatibilnost s OpenAI-jem
> Pogledajte [dokumentaciju](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Stvorite grupu resursa

> [!NOTE]
> U ovim uputama koristimo grupu resursa naziva „semantic-video-search” u regiji East US.
> Možete promijeniti naziv grupe resursa, no ako mijenjate lokaciju resursa, 
> provjerite [tablicu dostupnosti modela](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Stvorite resurs servisa Azure OpenAI.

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
   - `text-embedding-3-small` verzije `1`, naziva `text-embedding-3-small`
   - `gpt-5-mini` naziva `gpt-5-mini`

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

Za pokretanje skripti za pripremu podataka za transkripciju s YouTubea potrebne su sljedeće varijable okruženja.

### U sustavu Windows

Preporučujemo da varijable dodate u svoje `user` varijable okruženja.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` za [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### U sustavima Linux i macOS

Preporučujemo da sljedeće naredbe export dodate u svoju `~/.bashrc` ili `~/.zshrc` datoteku.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instalirajte potrebne biblioteke Pythona

Skripte za pripremu podataka nalaze se u ovom repozitoriju; ne morate klonirati zaseban ogledni repozitorij. U korijenskoj mapi repozitorija otvorite mapu skripti i stvorite virtualno okruženje.

U sustavu Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

U sustavima macOS i Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Pokrenite skripte za pripremu podataka za transkripciju s YouTubea

Pokrenite naredbu za svoj operacijski sustav iz mape `08-building-search-applications/scripts` . Skripte pozivaju YouTube Data API i Azure OpenAI, što može uzrokovati troškove.

### U sustavu Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### U sustavima macOS i Linux

```bash
./prepare_transcripts_ai_show.sh
```

Indeks pretraživanja za razdoblje od tri minute zapisuje se u `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->