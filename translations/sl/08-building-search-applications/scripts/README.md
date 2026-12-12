# Priprava podatkov za transkripcijo

Skripti za pripravo podatkov za transkripcijo prenesejo prepise videoposnetkov YouTube in jih pripravijo za uporabo z vzorcem semantičnega iskanja z vdelavami in funkcijami OpenAI.

Skripti za pripravo podatkov za transkripcijo so bili preizkušeni v najnovejših izdajah sistemov Windows 11, macOS Ventura in Ubuntu 22.04 (in novejših).

## Ustvarjanje zahtevanih virov Azure OpenAI Service

> [!IMPORTANT]
> Priporočamo, da Azure CLI posodobite na najnovejšo različico, da zagotovite združljivost z OpenAI.
> Glejte [dokumentacijo](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Ustvarite skupino virov

> [!NOTE]
> V teh navodilih uporabljamo skupino virov z imenom »semantic-video-search« v regiji East US.
> Ime skupine virov lahko spremenite, vendar pri spreminjanju lokacije virov 
> preverite [tabelo razpoložljivosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Ustvarite vir Azure OpenAI Service.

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

1. Namestite te modele:
   - `text-embedding-3-small` različica `1`, z imenom `text-embedding-3-small`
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

- [Python 3.12 ali novejši](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); za novo okolje priporočamo Python 3.14.11.

## Spremenljivke okolja

Za izvajanje skriptov za pripravo podatkov za prepise videoposnetkov YouTube so potrebne te spremenljivke okolja.

### V sistemu Windows

Priporočamo, da spremenljivke dodate med svoje `user` spremenljivke okolja.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` za [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### V sistemih Linux in macOS

Priporočamo, da v svojo datoteko dodate naslednje ukaze za izvoz `~/.bashrc` ali `~/.zshrc` datoteko.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Namestite zahtevane knjižnice Python

Skripti za pripravo podatkov so vključeni v to skladišče, zato vam ni treba klonirati ločenega vzorčnega skladišča. V korenski mapi skladišča odprite mapo scripts in ustvarite navidezno okolje.

V sistemu Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemih macOS in Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Zaženite skripte za pripravo podatkov za prepise videoposnetkov YouTube

Zaženite ukaz za svoj operacijski sistem iz mape `08-building-search-applications/scripts` . Skripti kličejo YouTube Data API in Azure OpenAI, kar lahko povzroči stroške.

### V sistemu Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### V sistemih macOS in Linux

```bash
./prepare_transcripts_ai_show.sh
```

Iskalni indeks za triminutni posnetek se zapiše v `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->