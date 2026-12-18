# Príprava údajov na prepis

Skripty na prípravu údajov na prepis sťahujú prepisy videí YouTube a pripravujú ich na použitie vo vzorovej ukážke Sémantické vyhľadávanie s vloženiami a funkciami OpenAI.

Skripty na prípravu údajov na prepis boli testované v najnovších vydaniach systémov Windows 11, macOS Ventura a Ubuntu 22.04 (a novších).

## Vytvorenie požadovaných prostriedkov služby Azure OpenAI

> [!IMPORTANT]
> Odporúčame aktualizovať Azure CLI na najnovšiu verziu, aby sa zaistila kompatibilita s OpenAI
> Pozrite si [dokumentáciu](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Vytvorte skupinu prostriedkov

> [!NOTE]
> V týchto pokynoch používame skupinu prostriedkov s názvom "semantic-video-search" v oblasti East US.
> Názov skupiny prostriedkov môžete zmeniť, no pri zmene umiestnenia prostriedkov 
> skontrolujte [tabuľku dostupnosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Vytvorte prostriedok služby Azure OpenAI.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Získajte koncový bod a kľúče na použitie v tejto aplikácii

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Nasaďte nasledujúce modely:
   - `text-embedding-3-small` verzia `1`, s názvom `text-embedding-3-small`
   - `gpt-6-luna` verzia `2026-09-22`, s názvom `gpt-6-luna`; najprv skontrolujte [prehľad životného cyklu poskytovateľa](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) a regionálnu dostupnosť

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

## Požadovaný softvér

- [Python 3.12 alebo novší](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 sa odporúča pre nové prostredie.

## Premenné prostredia

Na spustenie skriptov na prípravu údajov prepisov YouTube sú potrebné tieto premenné prostredia.

### V systéme Windows

Odporúčame pridať premenné do vašich `user` premenných prostredia.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` pre [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### V systémoch Linux a macOS

Odporúčame pridať nasledujúce príkazy export do súboru `~/.bashrc` alebo `~/.zshrc` súboru.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Inštalácia požadovaných knižníc Pythonu

Skripty na prípravu údajov sú súčasťou tohto úložiska; nemusíte klonovať samostatné vzorové úložisko. V koreňovom priečinku úložiska prejdite do priečinka skriptov a vytvorte virtuálne prostredie.

V systéme Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systémoch macOS a Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Spustenie skriptov na prípravu údajov prepisov YouTube

Spustite príkaz pre svoj operačný systém z priečinka `08-building-search-applications/scripts` . Skripty volajú rozhranie YouTube Data API a Azure OpenAI, čo môže byť spoplatnené.

### V systéme Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### V systémoch macOS a Linux

```bash
./prepare_transcripts_ai_show.sh
```

Trojminútový vyhľadávací index sa zapisuje do `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->