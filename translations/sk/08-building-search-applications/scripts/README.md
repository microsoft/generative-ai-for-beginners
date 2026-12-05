# Príprava dát pre prepis

Skripty na prípravu dát pre prepis sťahujú prepisy videí z YouTube a pripravujú ich na použitie s príkladom Semantické vyhľadávanie s OpenAI embeddings a funkciami.

Skripty na prípravu dát pre prepis boli testované na najnovších vydaniach Windows 11, macOS Ventura a Ubuntu 22.04 (a vyšších).

## Vytvorenie požadovaných zdrojov Azure OpenAI Service

> [!IMPORTANT]
> Odporúčame aktualizovať Azure CLI na najnovšiu verziu, aby bola zaistená kompatibilita s OpenAI
> Pozrite si [Dokumentáciu](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Vytvorte skupinu zdrojov

> [!NOTE]
> Pre tieto pokyny používame skupinu zdrojov s názvom "semantic-video-search" v regióne East US.
> Názov skupiny zdrojov môžete zmeniť, ale pri zmene umiestnenia zdrojov,
> skontrolujte [tabuľku dostupnosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Vytvorte zdroj Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Získajte endpoint a kľúče na použitie v tejto aplikácii

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Deploynite nasledujúce modely:
   - `text-embedding-3-small` verzia `1`, pomenovaný `text-embedding-3-small`
   - `gpt-5-mini` pomenovaný `gpt-5-mini`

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

## Požadovaný softvér

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) alebo novší

## Premenné prostredia

Na spustenie skriptov na prípravu dát prepisu z YouTube sú potrebné nasledujúce premenné prostredia.

### Na Windows

Odporúčame pridať premenné do systémových premenných prostredia `user`.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` pre [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- Premenné prostredia môžete pridať do vášho PowerShell profilu.

```powershell
$env:AZURE_OPENAI_API_KEY = "<váš API kľúč služby Azure OpenAI>"
$env:AZURE_OPENAI_ENDPOINT = "<váš endpoint služby Azure OpenAI>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<názov nasadenia modelu služby Azure OpenAI>"
$env:GOOGLE_DEVELOPER_API_KEY = "<váš Google developer API kľúč>"
``` -->

### Na Linux a macOS

Odporúčame pridať nasledujúce exporty do vášho súboru `~/.bashrc` alebo `~/.zshrc`.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Inštalácia požadovaných Python knižníc

1. Nainštalujte [git klienta](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst), ak nie je už nainštalovaný.
1. V okne `Terminal` skopírujte príklad do preferovaného priečinka repozitára.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Prejdite do priečinka `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Vytvorte Python virtuálne prostredie.

    Na Windows:

    ```powershell
    python -m venv .venv
    ```

    Na macOS a Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Aktivujte Python virtuálne prostredie.

   Na Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   Na macOS a Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Nainštalujte požadované knižnice.

   Na Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   Na macOS a Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Spustite skripty na prípravu dát prepisu z YouTube

### Na Windows

```powershell
.\transcripts_prepare.ps1
```

### Na macOS a Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->