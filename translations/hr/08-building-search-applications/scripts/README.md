# Priprema podataka za transkripciju

Skripte za pripremu podataka za transkripciju preuzimaju transkripte YouTube videozapisa i pripremaju ih za upotrebu u primjeru semantičkog pretraživanja s ugradnjama i funkcijama OpenAI-ja.

Skripte za pripremu podataka za transkripciju testirane su na najnovijim izdanjima sustava Windows 11, macOS Ventura i Ubuntu 22.04 (i novijima).

## Stvaranje potrebnih resursa Azure OpenAI Service

> [!IMPORTANT]
> Predlažemo da ažurirate Azure CLI na najnoviju verziju kako biste osigurali kompatibilnost s OpenAI-jem
> Pogledajte [dokumentaciju](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Stvorite grupu resursa

> [!NOTE]
> U ovim uputama koristimo grupu resursa naziva „semantic-video-search” u regiji East US.
> Možete promijeniti naziv grupe resursa, ali pri promjeni lokacije resursa 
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
   - `text-embedding-3-small` verzije `1`, naziva `text-embedding-3-small`
   - `gpt-6-luna` verzije `2026-09-22`, naziva `gpt-6-luna`; najprije provjerite [pregled životnog ciklusa davatelja usluge](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) i regionalnu dostupnost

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

## Potreban softver

- [Python 3.12 ili noviji](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 preporučuje se za novo okruženje.

## Varijable okruženja

Za pokretanje skripti za pripremu podataka za transkripciju YouTubea potrebne su sljedeće varijable okruženja.

### U sustavu Windows

Preporučujemo da varijable dodate u svoje `user` varijable okruženja.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` za [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### U sustavima Linux i macOS

Preporučujemo dodavanje sljedećih naredbi export u svoju `~/.bashrc` ili `~/.zshrc` datoteku.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instaliranje potrebnih Python biblioteka

Skripte za pripremu podataka uključene su u ovo spremište; ne morate klonirati zasebno ogledno spremište. U korijenskoj mapi spremišta otvorite mapu sa skriptama i stvorite virtualno okruženje.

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

## Pokretanje skripti za pripremu podataka za transkripciju YouTubea

Pokrenite naredbu za svoj operacijski sustav iz `08-building-search-applications/scripts` mape. Skripte pozivaju YouTube Data API i Azure OpenAI, što može uzrokovati troškove.

### U sustavu Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### U sustavima macOS i Linux

```bash
./prepare_transcripts_ai_show.sh
```

Indeks pretraživanja za trominutni isječak zapisuje se u `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->