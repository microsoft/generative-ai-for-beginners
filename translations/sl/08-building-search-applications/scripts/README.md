# Priprava podatkov za transkripcijo

Skripti za pripravo podatkov za transkripcijo prenesejo prepise videoposnetkov YouTube in jih pripravijo za uporabo z vzorcem semantičnega iskanja z vdelavami in funkcijami OpenAI.

Skripti za pripravo podatkov za transkripcijo so bili preizkušeni v najnovejših izdajah sistemov Windows 11, macOS Ventura in Ubuntu 22.04 (ter novejših).

## Ustvarite zahtevane vire storitve Azure OpenAI

> [!IMPORTANT]
> Predlagamo, da Azure CLI posodobite na najnovejšo različico, da zagotovite združljivost z OpenAI
> Glejte [dokumentacijo](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Ustvarite skupino virov

> [!NOTE]
> V teh navodilih uporabljamo skupino virov z imenom »semantic-video-search« v regiji East US.
> Ime skupine virov lahko spremenite, vendar pri spreminjanju lokacije virov
> preverite [tabelo razpoložljivosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Ustvarite vir storitve Azure OpenAI.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Pridobite končno točko in ključe za uporabo v tej aplikaciji

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Razmestite te modele:
   - `text-embedding-3-small` različice `1` z imenom `text-embedding-3-small`
   - `gpt-5-mini` z imenom `gpt-5-mini`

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

## Zahtevana programska oprema

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ali novejši

## Spremenljivke okolja

Za zagon skriptov za pripravo podatkov za prepisovanje videoposnetkov YouTube so potrebne te spremenljivke okolja.

### V sistemu Windows

Priporočamo, da spremenljivke dodate med spremenljivke okolja `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` za [USER] > `New`.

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

### V sistemih Linux in macOS

Priporočamo, da naslednje ukaze export dodate v datoteko `~/.bashrc` ali `~/.zshrc`.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Namestite zahtevane knjižnice Python

1. Namestite [odjemalca git](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst), če še ni nameščen.
1. V oknu `Terminal` klonirajte vzorec v želeno mapo repozitorija.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Pomaknite se v mapo `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Ustvarite navidezno okolje Python.

    V sistemu Windows:

    ```powershell
    python -m venv .venv
    ```

    V sistemih macOS in Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Aktivirajte navidezno okolje Python.

   V sistemu Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   V sistemih macOS in Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Namestite zahtevane knjižnice.

   V sistemu Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   V sistemih macOS in Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Zaženite skripte za pripravo podatkov za prepisovanje videoposnetkov YouTube

### V sistemu Windows

```powershell
.\transcripts_prepare.ps1
```

### V sistemih macOS in Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->