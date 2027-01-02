# Transkriptsiooniandmete ettevalmistamine

Transkriptsiooniandmete ettevalmistamise skriptid laadivad alla YouTube’i videote transkriptsioonid ja valmistavad need ette kasutamiseks näites „Semantiline otsing OpenAI manustega ja funktsioonidega“.

Transkriptsiooniandmete ettevalmistamise skripte on testitud Windows 11, macOS Ventura ja Ubuntu 22.04 (ja uuemates versioonides).

## Nõutavate Azure OpenAI Service’i ressursside loomine

> [!IMPORTANT]
> Soovitame Azure CLI-d uusimale versioonile värskendada, et tagada ühilduvus OpenAI-ga
> Vaadake [dokumentatsiooni](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Looge ressursirühm

> [!NOTE]
> Nendes juhistes kasutame USA idaosas asuvat ressursirühma nimega „semantic-video-search“.
> Ressursirühma nime saate muuta, kuid ressursside asukoha muutmisel 
> kontrollige [mudelite saadavuse tabelit](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Looge Azure OpenAI Service’i ressurss.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Hankige selle rakenduse kasutamiseks lõpp-punkt ja võtmed

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Juurutage järgmised mudelid:
   - `text-embedding-3-small` versioon `1`nimega `text-embedding-3-small`
   - `gpt-6-luna` versioon `2026-09-22`nimega `gpt-6-luna`; kontrollige esmalt [teenusepakkuja elutsükli ülevaadet](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ja piirkondlikku saadavust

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

## Vajalik tarkvara

- [Python 3.12 või uuem](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); uue keskkonna jaoks on soovitatav Python 3.14.11.

## Keskkonnamuutujad

YouTube’i transkriptsiooniandmete ettevalmistamise skriptide käivitamiseks on vaja järgmisi keskkonnamuutujaid.

### Windowsis

Soovitame lisada muutujad teie `user` keskkonnamuutujate hulka.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` jaoks [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linuxis ja macOS-is

Soovitame lisada järgmised ekspordikäsud faili `~/.bashrc` või `~/.zshrc` faili.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Nõutavate Pythoni teekide installimine

Andmete ettevalmistamise skriptid sisalduvad selles hoidlas; eraldi näidishoidlat pole vaja kloonida. Liikuge hoidla juurkaustast skriptide kausta ja looge virtuaalkeskkond.

Windowsis:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is ja Linuxis:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube’i transkriptsiooniandmete ettevalmistamise skriptide käivitamine

Käivitage oma operatsioonisüsteemile vastav käsk kaustast `08-building-search-applications/scripts` . Skriptid kasutavad YouTube Data API-t ja Azure OpenAI-t, millega võivad kaasneda tasud.

### Windowsis

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS-is ja Linuxis

```bash
./prepare_transcripts_ai_show.sh
```

Kolmeminutiline otsinguindeks kirjutatakse asukohta `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->