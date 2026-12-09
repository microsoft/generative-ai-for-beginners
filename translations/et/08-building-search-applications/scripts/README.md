# Transkriptsiooniandmete ettevalmistus

Transkriptsiooniandmete ettevalmistamise skriptid laadivad alla YouTube'i video transkriptsioonid ja valmistavad need ette kasutamiseks näites „Sisemõisteline otsing OpenAI siseste ja funktsioonidega“.

Transkriptsiooniandmete ettevalmistamise skripte on testitud Windows 11, macOS Ventura ja Ubuntu 22.04 (ja uuemad) uusimate versioonidega.

## Vajalikud Azure OpenAI teenuse ressursid loomine

> [!IMPORTANT]
> Soovitame teil Azure CLI uuendada uusimale versioonile, et tagada OpenAI-ga ühilduvus
> Vaata [dokumentatsiooni](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Loo ressursigrupp

> [!NOTE]
> Nendes juhistes kasutame ressursigruppi nimega "semantic-video-search" Ida-Ameerika Ühendriikides.
> Ressursigrupi nime saab muuta, kuid kui muudate ressursi asukohta,
> kontrollige [mudeli saadavuse tabelit](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Loo Azure OpenAI teenuse ressurss.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Hankige lõpp-punkt ja võtmed selle rakenduse kasutamiseks

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Paigaldage järgmised mudelid:
   - `text-embedding-3-small` versioon `1`, nimega `text-embedding-3-small`
   - `gpt-5-mini` nimega `gpt-5-mini`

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

## Nõutav tarkvara

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) või uuem

## Keskkonnamuutujad

Järgmised keskkonnamuutujad on vajalikud YouTube'i transkriptsiooniandmete ettevalmistamise skriptide käivitamiseks.

### Windowsis

Soovitame lisada muutujad oma `user` keskkonnamuutujatesse.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` kasutajale [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- Võite lisada keskkonnamuutujad oma PowerShelli profiilile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<teie Azure OpenAI teenuse API võti>"
$env:AZURE_OPENAI_ENDPOINT = "<teie Azure OpenAI teenuse lõpp-punkt>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<teie Azure OpenAI teenuse mudeli paigalduse nimi>"
$env:GOOGLE_DEVELOPER_API_KEY = "<teie Google arendaja API võti>"
``` -->

### Linuxis ja macOS-is

Soovitame lisada järgmised ekspordid oma `~/.bashrc` või `~/.zshrc` faili.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Installige nõutud Python'i teegid

1. Paigaldage [git klient](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst), kui see pole juba paigaldatud.
1. Kloni näide oma eelistatud hoidla kausta `Terminal` aknast.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Liikuge kausta `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Looge Python'i virtuaalne keskkond.

    Windowsis:

    ```powershell
    python -m venv .venv
    ```

    macOS-is ja Linuxis:

    ```bash
    python3 -m venv .venv
    ```

1. Aktiveerige Python'i virtuaalne keskkond.

   Windowsis:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS-is ja Linuxis:

   ```bash
   source .venv/bin/activate
   ```

1. Installige nõutavad teegid.

   Windowsis:

   ```powershell
   pip install -r requirements.txt
   ```

   macOS-is ja Linuxis:

   ```bash
   pip3 install -r requirements.txt
   ```

## Käivitage YouTube'i transkriptsiooniandmete ettevalmistamise skriptid

### Windowsis

```powershell
.\transcripts_prepare.ps1
```

### macOS-is ja Linuxis

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->