# ట్రాన్స్‌క్రిప్షన్ డేటా సిద్ధీకరణ

ట్రాన్స్‌క్రిప్షన్ డేటా సిద్ధీకరణ స్క్రిప్ట్‌లు YouTube వీడియోల ట్రాన్స్‌క్రిప్ట్‌లను డౌన్‌లోడ్ చేసి, Semantic Search with OpenAI Embeddings and Functions నమూనాలో ఉపయోగించడానికి సిద్ధం చేస్తాయి.

ట్రాన్స్‌క్రిప్షన్ డేటా సిద్ధీకరణ స్క్రిప్ట్‌లు Windows 11, macOS Ventura మరియు Ubuntu 22.04 యొక్క తాజా విడుదలల్లో పరీక్షించబడ్డాయి (మరియు ఆ తర్వాతి సంచికల్లో).

## అవసరమైన Azure OpenAI Service వనరులను సృష్టించండి

> [!IMPORTANT]
> OpenAIతో అనుకూలతను నిర్ధారించడానికి Azure CLIని తాజా సంచికకు నవీకరించాలని మేము సూచిస్తున్నాము
> చూడండి [డాక్యుమెంటేషన్](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ఒక రిసోర్స్ గ్రూప్‌ను సృష్టించండి

> [!NOTE]
> ఈ సూచనల కోసం, మేము East USలో "semantic-video-search" అనే రిసోర్స్ గ్రూప్‌ను ఉపయోగిస్తున్నాము.
> మీరు రిసోర్స్ గ్రూప్ పేరును మార్చవచ్చు, అయితే వనరుల స్థానాన్ని మార్చేటప్పుడు, 
> పరిశీలించండి [మోడల్ లభ్యత పట్టికను](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service వనరును సృష్టించండి.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. ఈ అప్లికేషన్‌లో ఉపయోగించడానికి ఎండ్‌పాయింట్ మరియు కీలను పొందండి

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. కింది మోడళ్లను డిప్లాయ్ చేయండి:
   - `text-embedding-3-small` సంచిక `1`, పేరుతో `text-embedding-3-small`
   - `gpt-6-luna` సంచిక `2026-09-22`, పేరుతో `gpt-6-luna`; ముందుగా పరిశీలించండి [ప్రొవైడర్ జీవితచక్ర సమీక్షను](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) మరియు ప్రాంతీయ లభ్యతను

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

## అవసరమైన సాఫ్ట్‌వేర్

- [Python 3.12 లేదా తదుపరిది](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)కొత్త ఎన్విరాన్‌మెంట్ కోసం Python 3.14.11ను సిఫార్సు చేస్తున్నాము.

## ఎన్విరాన్‌మెంట్ వేరియబుల్స్

YouTube ట్రాన్స్‌క్రిప్షన్ డేటా సిద్ధీకరణ స్క్రిప్ట్‌లను అమలు చేయడానికి కింది ఎన్విరాన్‌మెంట్ వేరియబుల్స్ అవసరం.

### Windowsలో

వేరియబుల్స్‌ను మీ `user` ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌లో జోడించాలని సిఫార్సు చేస్తున్నాము.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` కోసం [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux మరియు macOSలో

కింది export ఆదేశాలను మీ `~/.bashrc` లేదా `~/.zshrc` ఫైల్‌లో జోడించాలని సిఫార్సు చేస్తున్నాము.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## అవసరమైన Python లైబ్రరీలను ఇన్‌స్టాల్ చేయండి

డేటా సిద్ధీకరణ స్క్రిప్ట్‌లు ఈ రిపోజిటరీలోనే ఉన్నాయి; ప్రత్యేక నమూనా రిపోజిటరీని clone చేయాల్సిన అవసరం లేదు. రిపోజిటరీ రూట్ నుంచి scripts ఫోల్డర్‌లోకి వెళ్లి, వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించండి.

Windowsలో:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS మరియు Linuxలో:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ట్రాన్స్‌క్రిప్షన్ డేటా సిద్ధీకరణ స్క్రిప్ట్‌లను అమలు చేయండి

మీ ఆపరేటింగ్ సిస్టమ్‌కు సంబంధించిన ఆదేశాన్ని `08-building-search-applications/scripts` ఫోల్డర్ నుంచి అమలు చేయండి. స్క్రిప్ట్‌లు YouTube Data API మరియు Azure OpenAIని పిలుస్తాయి, దీనికి ఛార్జీలు వర్తించవచ్చు.

### Windowsలో

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS మరియు Linuxలో

```bash
./prepare_transcripts_ai_show.sh
```

మూడు నిమిషాల శోధన సూచిక ఇక్కడ వ్రాయబడుతుంది `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->